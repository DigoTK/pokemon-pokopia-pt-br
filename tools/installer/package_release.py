"""Create the public Windows bundle using only the three listed files."""
import json
import re
import sys
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[2]


def windows_text(text):
    return text.replace("\r\n", "\n").replace("\n", "\r\n").encode("utf-8-sig")


def package(exe):
    readme = (ROOT / "LEIA-ME.txt").read_text(encoding="utf-8-sig")
    if exe.name not in readme or not exe.name.startswith("Pokemon-Pokopia-PT-BR-Installer-v"):
        raise ValueError("Confira a versão do instalador no LEIA-ME.")
    glossary = json.loads((ROOT / "3.0.0/glossario-golpes.json").read_text(encoding="utf-8"))
    doc = (ROOT / "docs/golpes-3.0.0.md").read_text(encoding="utf-8")
    lines = ["Pokémon Pokopia PT-BR • Golpes e ações", "",
             "As referências indicam a origem de cada escolha da comunidade.", ""]
    found = {}
    for line in doc.splitlines():
        match = re.fullmatch(r"\| (.+?) \| (.+?) \| \[(.+?)\]\((https://.+)\) \|", line)
        if match:
            en, pt, label, url = match.groups()
            found[en] = pt
            lines.extend([f"{en} → {pt}", label, url, ""])
    if found != glossary:
        raise ValueError("O glossário e as referências não coincidem.")
    dest = exe.with_name(exe.stem.replace("-Installer-", "-DigoTK-") + ".zip")
    with ZipFile(dest, "w", compression=ZIP_DEFLATED) as archive:
        archive.writestr("LEIA-ME.txt", windows_text(readme))
        archive.writestr("GOLPES.txt", windows_text("\n".join(lines)))
        archive.write(exe, exe.name)
    with ZipFile(dest) as archive:
        if archive.testzip() or archive.read(exe.name) != exe.read_bytes():
            raise ValueError("Falha na verificação do pacote.")
    print(dest, len(found))


if __name__ == "__main__":
    package(Path(sys.argv[1]))
