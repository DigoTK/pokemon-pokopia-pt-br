"""Package catalogs, translated graphics and integrity metadata only."""
import hashlib
import json
import sys
import zipfile
from pathlib import Path

from patch_data import ORIGINAL, ROOT, translate, records


def title_credit(data, rgba):
    """Compile the localized version label into the mod's title atlas."""
    import ispc_texcomp as codec
    width, height = 584, 40
    key = 0x79C6DD0E
    offset, entry = records(data)[key]
    if len(entry) != 1048716 or entry[120:123] != bytes.fromhex("1066aa"):
        raise ValueError("Formato inesperado do crédito da tradução.")
    if len(rgba) != width * height * 4 or not any(rgba[3::4]):
        raise ValueError("Crédito da tela inicial inválido.")
    blocks = codec.compress_blocks_bc7(codec.RGBASurface(rgba, width, height),
                                      codec.BC7EncSettings.from_profile("alpha_slow"))
    result = bytearray(data)
    # BC7 tiles, x=96..679, y=540..579. Keep the flag and button untouched.
    for row in range(height // 4):
        y = 135 + row
        for col in range(width // 4):
            x = 24 + col
            tile = ((y // 128 * 64 + x // 4) * 512 + y // 8 % 16 * 32
                    + x % 4 // 2 * 16 + y % 8 // 4 * 8 + x % 2 * 4 + y % 4)
            dst = offset + 140 + tile * 16
            src = (row * (width // 4) + col) * 16
            result[dst:dst + 16] = blocks[src:src + 16]
    return bytes(result)


def build(romfs, output, credit):
    resources = ROOT / "3.0.0"
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED) as patch:
        for member in ("pt-BR.json", "golpes.json"):
            patch.write(resources / member, member)
        with zipfile.ZipFile(resources / "imagens-pt-BR.zip") as graphics:
            for member in ("imagens.patch", "posicoes.json"):
                data = graphics.read(member)
                if member == "imagens.patch":
                    data = title_credit(data, credit.read_bytes())
                patch.writestr(member, data)
        for moves in (False, True):
            source = {name: bytearray((romfs / name).read_bytes()) for name in ORIGINAL}
            info = {name: dict(size=len(source[name]), original=sha) for name, sha in ORIGINAL.items()}
            fields, banks, images = translate(source, patch, moves)
            for name, data in source.items():
                info[name]["translated"] = hashlib.sha256(data).hexdigest()
            del source
            prefix = "golpes/" if moves else ""
            patch.writestr(prefix + "manifest.json", json.dumps(info))
            print(f"{fields} campos, {banks} bancos, {images} imagens")


if __name__ == "__main__":
    path = Path(sys.argv[2])
    staging = path.with_suffix(".zip.part")
    try:
        build(Path(sys.argv[1]), staging, Path(sys.argv[3]))
        staging.replace(path)
    finally:
        staging.unlink(missing_ok=True)
