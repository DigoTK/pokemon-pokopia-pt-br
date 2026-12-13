"""Package catalogs, translated graphics and integrity metadata only."""
import hashlib
import json
import sys
import zipfile
from pathlib import Path

from patch_data import ORIGINAL, ROOT, translate


def build(romfs, output):
    resources = ROOT / "3.0.0"
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED) as patch:
        for member in ("pt-BR.json", "golpes.json"):
            patch.write(resources / member, member)
        with zipfile.ZipFile(resources / "imagens-pt-BR.zip") as graphics:
            for member in ("imagens.patch", "posicoes.json"):
                patch.writestr(member, graphics.read(member))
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
        build(Path(sys.argv[1]), staging)
        staging.replace(path)
    finally:
        staging.unlink(missing_ok=True)
