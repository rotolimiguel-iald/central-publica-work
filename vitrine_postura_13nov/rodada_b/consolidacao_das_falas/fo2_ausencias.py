import os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
B = r"C:\IALD\Central de Patentes\work\vitrine_postura_13nov"
names = sorted(n for n in os.listdir(B) if n.startswith("OPERADOR_16nov") and n.endswith("_verbatim.txt"))
pats = {"geometria": r"geometri", "fronteira": r"fronteir", "curvatura": r"curvat", "cobra": r"cobr", "R": r"(?<![A-Za-zÀ-ÿ])R(?![A-Za-zÀ-ÿ])",
        "beta": r"β|beta", "credor": r"credor", "inscri": r"inscri", "omega": r"ω|omega", "K_": r"K_|K∂|K_∂", "xi": r"ξ", "2/dois/fator": r"\b2\b|dois|fator",
        "pagamento": r"pagament|pagar|paga", "custo": r"custo"}
for n in names:
    t = open(os.path.join(B, n), "rb").read().decode("utf-8")
    hits = {k: len(re.findall(p, t, flags=re.I if k not in ("R",) else 0)) for k, p in pats.items()}
    print(n[:70], {k: v for k, v in hits.items() if v})
