"""Build an offline patch from the verified 3.0.0 RomFS and the repository's PT-BR catalog."""
from collections import defaultdict
from pathlib import Path
import hashlib
import json
import re
import struct
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools/text-editor"))
from app import align, decode_bank, encode_bank

ASSETS = "motor_asset_re/KIDS_PLATFORM_OUNCE/"
BIN, IDX = "LD_C0_R.BIN", "LI_C0_R.IDX"
RDB, FDATA = ASSETS + "root.rdb", ASSETS + "0x4b13d561.fdata"
ORIGINAL = {
    BIN: "bd6ca42dca25e346c79c07550695667128818c86140ab930c15049ec3ee5e5e6",
    IDX: "eca718fc01ded049d49aee399ce21fa3df8b5f9f77fed9040da9132d6817f4ce",
    RDB: "5001a50d6c5eb8275a2a131e97d787898087badadce2df2c7bb277625d05a960",
    FDATA: "61ec376dc272d65c21dc93d8e91502b796d81e6ddcaae564670340485da197da",
}


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def table(raw, slot, edits):
    count, version = struct.unpack_from("<II", raw)
    require(version == 2 or (slot == 3511 and version == 0), slot)
    stride, rem = divmod(struct.unpack_from("<I", raw, 64)[0], count)
    require(rem == 0 and stride in (8, 12, 32), (slot, stride))
    columns = {8: 1, 12: 2, 32: 6}[stride]
    floor = 64 + stride * count
    result = bytearray(raw[:floor])
    seen = set()
    for row in range(count):
        for col in range(columns):
            pos = 64 + stride * row + col * 4
            rel = struct.unpack_from("<I", raw, pos)[0]
            if not rel:
                continue
            require(floor <= pos + rel < len(raw), (slot, pos))
            end = raw.index(b"\0", pos + rel)
            value = raw[pos + rel:end]
            if (row, col) in edits:
                text = edits[row, col]
                require(value and text and "\0" not in text, (slot, row, col))
                value = text.encode("utf-8")
                seen.add((row, col))
            struct.pack_into("<I", result, pos, len(result) - pos)
            result.extend(value + b"\0")
    require(seen == edits.keys(), (slot, edits.keys() - seen))
    result.extend(bytes(-len(result) % 8))
    return bytes(result)


def records(data):
    result = {}
    for match in re.finditer(b"IDRK0000", data):
        start = match.start()
        size = struct.unpack_from("<Q", data, start + 8)[0]
        key = struct.unpack_from("<I", data, start + 36)[0]
        result[key] = start, data[start:start + size]
    return result


def build(romfs, output, moves=False):
    source = {}
    writes = defaultdict(list)
    for name, expected in ORIGINAL.items():
        data = (romfs / name).read_bytes()
        require(hashlib.sha256(data).hexdigest() == expected, f"RomFS 3.0.0 incompatível: {name}")
        source[name] = data
    catalog = json.loads((ROOT / "3.0.0/pt-BR.json").read_text(encoding="utf-8"))
    if moves:
        catalog.update(json.loads((ROOT / "3.0.0/golpes.json").read_text(encoding="utf-8")))
    groups = defaultdict(dict)
    for key, text in catalog.items():
        slot, row, col = map(int, key.split(":"))
        groups[slot][row, col] = text
    binary = source[BIN]
    tail = bytearray()
    for slot, edits in sorted(groups.items()):
        offset, size, stored, flags = struct.unpack_from("<4Q", source[IDX], slot * 32)
        raw = decode_bank(binary, offset, stored)
        require(flags == 1 and size == len(raw), slot)
        updated = table(raw, slot, edits)
        packed = encode_bank(updated, binary, offset)
        require(decode_bank(packed, 0, len(packed)) == updated, slot)
        pos = align(len(binary) + len(tail), 256)
        tail.extend(bytes(pos - len(binary) - len(tail)))
        tail.extend(packed)
        writes[IDX].append((slot * 32, struct.pack("<3Q", pos, len(updated), len(packed))))
    writes[BIN].append((len(binary), tail))

    # Only reuse translated images whose resource metadata matches the new game.
    old = ROOT / "2.0.1/romfs"
    images = (old / FDATA).read_bytes()
    require(images.startswith(source[FDATA]), FDATA)
    previous = records((old / RDB).read_bytes())
    current = records(source[RDB])
    keys = records(images).keys() - records(source[FDATA]).keys()
    require(len(keys) == 40, "Esperava 40 imagens traduzidas")
    for key in sorted(keys):
        entry = previous[key][1]
        offset, original = current[key]
        require(len(entry) == len(original) == 101 and entry[:46] == original[:46]
                and entry[47:-13] == original[47:-13], hex(key))
        position, length = struct.unpack_from("<II", entry, len(entry)-11)
        require(images[position:position+8] == b"IDRK0000"
                and position + length <= len(images)
                and struct.unpack_from("<I", images, position + 36)[0] == key, hex(key))
        writes[RDB].append((offset, entry))
    writes[FDATA].append((len(source[FDATA]), images[len(source[FDATA]):]))

    info = {}
    prefix = "golpes/" if moves else ""
    with zipfile.ZipFile(output, "a" if moves else "w", compression=zipfile.ZIP_DEFLATED) as patch:
        for name, data in source.items():
            changed = bytearray(data)
            ops = []
            for n, (offset, block) in enumerate(writes[name]):
                member = f"{prefix if name in (BIN, IDX) else ''}{name}.{n}"
                if member not in patch.NameToInfo:
                    patch.writestr(member, block)
                changed[offset:offset+len(block)] = block
                ops.append([offset, member])
            info[name] = dict(size=len(data), original=ORIGINAL[name], writes=ops,
                              translated=hashlib.sha256(changed).hexdigest())
            del changed
        patch.writestr(prefix + "manifest.json", json.dumps(info))
    print(f"{len(catalog)} campos, {len(groups)} bancos, {len(keys)} imagens")


if __name__ == "__main__":
    path = Path(sys.argv[2])
    staging = path.with_suffix(".zip.part")
    try:
        build(Path(sys.argv[1]), staging)
        build(Path(sys.argv[1]), staging, moves=True)
        staging.replace(path)
    finally:
        staging.unlink(missing_ok=True)
