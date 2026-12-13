"""Offline checks of both PT-BR variants. No game data required."""
import json
import re
from pathlib import Path

CATALOG = Path(__file__).resolve().parents[2] / "3.0.0"
TOKEN = re.compile(r"<[^>]*>")
SEPARATOR = {"br", "slide", "clear"}
DYNAMIC = re.compile(
    r"^(?:acqpname|pname|nowner|stfrevp|aireactp|nquest\w+|apfquizpk|gevcmainpk|"
    r"cnt\w+|evcp\w*|noweating|rctbname|asnbname|shoppk|nlqueitem|pksrchtar|"
    r"blsspwkpk|cdirbname|collitem|crstlktar|curasnbname|getmptname|lastfrpk|"
    r"natdacsry|nhomestg|nlpairpk|nname|nnowpairpk|npkname|offeritem|pdcitem|"
    r"illuminance|evcleftdnum|gevcleftdnum|collnum|moneyint|pkmetnum|pkrmetnum|usingp|"
    r"qtargetpk|relicitem|sizecmppk|srchtarhmst|stainchbld|storychspk|storyhintpk|"
    r"weightcmppk|wndhmownerpk|wowner|"
    r"ref\w+|dgt\d+|\$(?:\w*name\w*|\w*full\w*|tonepk|pkcry|etpkcry\w*))$"
)
RESIDUE = re.compile(
    r"\b(?:babaca|ree+a+l+y+|ya+y+|sty-l-ish|e+p|e+k|whoa|ohmygosh|welp|heyyy|gussied|knickknacks|pontoduh|trendset|"
    r"deets|goober|gonna|wanna|sickening|besties|aquieu|yoo+|yo|huh|dolloped-up)\b"
    r"|sob o tempo|uma grande muitos|por real\?|para ao vivo|encontrá-los em TODOS",
    re.I,
)


def display(text, plural=False, sample=False, feminine=False):
    def replace(match):
        tag = match.group()[1:-1]
        kind = re.split(r"[;(]", tag, maxsplit=1)[0]
        if kind in SEPARATOR:
            return " "
        if kind in {"qty", "genqty"}:
            forms = tag.split("(", 1)[1][:-1].split(",")
            if kind == "genqty":
                return forms[2 * int(plural) + int(feminine)]
            return forms[int(plural)]
        if sample and kind == "acqpname":
            return "Lia"
        if sample and tag == "$spwfull(36)":
            return "transformar"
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
        variants = [(False, False)]
        if "<qty;" in text or "<genqty;" in text:
            variants.append((True, False))
        if "<genqty;" in text:
            variants.extend([(False, True), (True, True)])
        for plural, feminine in variants:
            line = display(text, plural, feminine=feminine)
            if re.search(r"[^\W\d_]§|§[^\W\d_]|[!?][^\W\d_]", line) or RESIDUE.search(line):
                issues.append((key, line[:100]))
    if issues:
        raise ValueError(f"{len(issues)} ocorrências a conferir. {issues[:12]}")
    for key, text in catalog.items():
        if re.search(r"\w<\$keyicon\(\d+\)>|<\$keyicon\(\d+\)>\w", text):
            raise ValueError(f"Botão colado a uma palavra em {key}")
    for key, text in catalog.items():
        if re.search(r"<(?:gen)?qty;[^>]*\b(?:days?|points?|levels?)\b", text, re.I):
            raise ValueError(f"Unidade em inglês em {key}")
    for plural, suffix, unit, duration in [(False, "ponto", "nível restante", "dia restante"),
                                           (True, "pontos", "níveis restantes", "dias restantes")]:
        for key in ("2872:1:0", "2872:3:0"):
            assert f"§ {suffix} de floração" in display(catalog[key], plural)
        for key in ("4879:558:0", "4879:573:0"):
            assert unit in display(catalog[key], plural)
        assert duration in display(catalog["4879:175:0"], plural)
    for key, text in catalog.items():
        if re.search(r"(<slide>(?:<br>)? *){2,}", text):
            raise ValueError(f"Avanços de texto consecutivos em {key}")
    for feminine, forms in [(False, ("ficou pronto", "ficaram prontos")),
                            (True, ("ficou pronta", "ficaram prontas"))]:
        for plural, phrase in enumerate(forms):
            assert phrase in display(catalog["2089:585:0"], bool(plural), feminine=feminine)
    walk = display(catalog["5455:32:0"])
    assert walk == "Incline ◆ para andar. Para correr, aperte ◆ ou mantenha ◆ pressionado."
    assert "desmaiar" in display(catalog["5455:94:0"])
    assert "à beira da água" in display(catalog["5473:65:0"])
    assert "coma à vontade" in display(catalog["5473:124:0"])
    assert "se transformar em mim" in display(catalog["2773:1:0"], sample=True)
    assert "Digo, você lembra de Lia" in display(catalog["2089:805:0"], sample=True)
    for bank in range(2071, 2216, 9):
        assert "impressões" not in display(catalog[f"{bank}:855:0"])
    crown = display(catalog["3862:70:0"], sample=True)
    assert "Já decidiu quem vai usar a Coroa de flores?" in crown and "Digo!" in crown
    assert "Digo criou habitats" in display(catalog["3862:32:0"], sample=True)
    assert "Treinadora" in display(catalog["5167:439:0"])
    assert catalog["5176:439:0"] == "Forma de Gala"
    print(f"OK — {len(catalog)} campos verificados")


if __name__ == "__main__":
    base, moves = [json.loads((CATALOG / name).read_text(encoding="utf-8"))
                   for name in ("pt-BR.json", "golpes.json")]
    assert "Rain Dance" in base["5455:96:0"]
    assert "Dança da Chuva" in moves["5455:96:0"]
    assert "Future Sight" in base["3457:139:0"]
    assert "Visão do Futuro" in moves["3457:139:0"]
    assert "esconder atrás de mim" in base["3457:214:0"].replace("<br>", " ")
    validate(base)
    validate(base | moves)
