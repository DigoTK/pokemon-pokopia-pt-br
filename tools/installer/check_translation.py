"""Offline checks of both PT-BR variants. No game data required."""
import json
import re
from pathlib import Path

CATALOG = Path(__file__).resolve().parents[2] / "3.0.0"
TOKEN = re.compile(r"<[^>]*>")
SEPARATOR = {"br", "slide", "clear"}
DYNAMIC = re.compile(
    r"^(?:pname|nowner|stfrevp|aireactp|nquest\w+|apfquizpk|gevcmainpk|"
    r"cnt\w+|evcp\w*|noweating|rctbname|asnbname|shoppk|nlqueitem|pksrchtar|"
    r"ref\w+|dgt\d+|\$(?:\w*name\w*|\w*full\w*|tonepk|pkcry|etpkcry\w*))$"
)
RESIDUE = re.compile(
    r"\b(?:ohmygosh|welp|heyyy|gussied|knickknacks|pontoduh|trendset|"
    r"deets|goober|gonna|wanna|sickening|besties|aquieu|yoo+|yo|huh|dolloped-up)\b"
    r"|sob o tempo|uma grande muitos|por real\?|para ao vivo|encontrá-los em TODOS",
    re.I,
)


def display(text, plural=False, sample=False):
    def replace(match):
        tag = match.group()[1:-1]
        kind = re.split(r"[;(]", tag, maxsplit=1)[0]
        if kind in SEPARATOR:
            return " "
        if kind == "qty":
            forms = tag.split("(", 1)[1][:-1].split(",")
            return forms[-1 if plural else 0]
        if sample and kind == "pname":
            return "Digo"
        if sample and tag == "$ifull(1241)":
            return "Coroa de flores"
        if kind in {"$icon", "$keyicon", "$iicon", "$spwicon", "ininameicon"}:
            return "◆"
        return "§" if DYNAMIC.fullmatch(kind) else ""

    return " ".join(TOKEN.sub(replace, text).split())


def validate(catalog):
    issues = []
    for key, text in catalog.items():
        for plural in (False, True) if "<qty;" in text else (False,):
            line = display(text, plural)
            if re.search(r"[^\W\d_]§|§[^\W\d_]|[!?][^\W\d_]", line) or RESIDUE.search(line):
                issues.append((key, line[:100]))
    if issues:
        raise ValueError(f"{len(issues)} ocorrências a conferir. {issues[:12]}")
    crown = display(catalog["3862:70:0"], sample=True)
    assert "Já decidiu quem vai usar a Coroa de flores?" in crown and "Digo!" in crown
    assert "Digo criou habitats" in display(catalog["3862:32:0"], sample=True)
    assert "Treinadora" in display(catalog["5167:439:0"])
    assert catalog["5176:439:0"] == "Forma de Gala"
    print(f"OK — {len(catalog)} campos verificados")


if __name__ == "__main__":
    base, moves = [json.loads((CATALOG / name).read_text(encoding="utf-8"))
                   for name in ("pt-BR.json", "golpes.json")]
    validate(base)
    validate(base | moves)
