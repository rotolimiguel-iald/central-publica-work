# -*- coding: utf-8 -*-
"""Teste da errata D196 (a forma negada « never CONFIRMED» na FORMULAS do portão), 13/11/2026, claude-site-custodia. Só leitura.
O «antes» é a FORMULAS do backup (lida por ast) aplicada ao mesmo portão: assim o controle compara só a lista.
  A. a lista: a nova é a do backup + (« never CONFIRMED»,) e nada mais;
  B. lado que PASSA agora (e reprovava antes): o trecho 3b da seção 06 do site, o trecho 3 da v410 publicada, frases negadas;
  C. lado que SEGUE REPROVANDO (antes e depois): afirmações, a armadilha «whenever CONFIRMED», a segunda ocorrência, começo de linha, hífen;
  D. regressão: nas superfícies publicadas, a única diferença antes/depois é a regra do CONFIRMED sumir onde o texto, sem as fórmulas
     novas e velhas, não tem mais CONFIRMED algum.
Uso: python -X utf8 <este> <textos.py.bak_*_d196>"""
import ast, json, subprocess, sys
from pathlib import Path

CEN = Path(r"C:\IALD\Central de Patentes")
TB = Path(r"C:\IALD\Artigo\the_boundary")
SITE_T = Path(r"C:\IALD\Site\tgl\v3.0_bancada\tools")
sys.path.insert(0, str(CEN / "tools"))
from custodia_g1 import textos  # noqa: E402

BAK = Path(sys.argv[1])
NOVA = textos.FORMULAS
tree = ast.parse(BAK.read_text(encoding="utf-8"))
VELHA = [ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign) and any(getattr(t, "id", "") == "FORMULAS" for t in n.targets)]
ok = fal = 0


def caso(n, c, d=""):
    global ok, fal
    ok, fal = (ok + 1, fal) if c else (ok, fal + 1)
    if not c:
        print("  FALHA:", n, d)


def conf(texto, formulas):
    """só as violações da regra 1 (CONFIRMED/CONFIRMADA), com a lista dada"""
    orig = textos.FORMULAS
    textos.FORMULAS = formulas
    try:
        return [x for x in textos.portao(texto, set(), rotulo="t") if "CONFIRM" in x]
    finally:
        textos.FORMULAS = orig


# A
caso("o backup tem UMA atribuição FORMULAS", len(VELHA) == 1, str(len(VELHA)))
VELHA = VELHA[0]
caso("a nova = a do backup + (' never CONFIRMED',)", NOVA == VELHA + (" never CONFIRMED",), repr(NOVA[len(VELHA):]))
caso("a fórmula nova começa com espaço", NOVA[-1].startswith(" never"))

# B: passa agora, reprovava antes
fa = [x for x in json.loads((SITE_T / "secoes_fatias.json").read_text(encoding="utf-8")) if x["slug"].startswith("06-")][0]
ant = sorted(SITE_T.glob("secoes_fatias.json.bak_*_trecho3"))[0]
fa0 = [x for x in json.loads(ant.read_text(encoding="utf-8")) if x["slug"].startswith("06-")][0]


def trecho(b, t):
    ini, fim = t["inicio"].encode("utf-8"), t["fim"].encode("utf-8")
    s0 = b.find(ini); e0 = b.find(fim, s0 + len(ini))
    assert s0 >= 0 and e0 >= 0, "trecho não achado"
    return b[s0:e0 + len(fim)].decode("utf-8")


t3b = trecho((TB / "ESTADO_ATUAL.md").read_bytes(), fa["trechos"][3])
r = subprocess.run(["git", "-C", str(TB), "show", "608b7108:ESTADO_ATUAL.md"], capture_output=True)
assert r.returncode == 0
import hashlib  # noqa: E402
caso("o ESTADO_ATUAL da v410 publicada (608b7108) é o do recibo D196 (sha256 eec82a38…)", hashlib.sha256(r.stdout).hexdigest().startswith("eec82a38d31bbbe5"))
t3_v410 = trecho(r.stdout, fa0["trechos"][2])
POS = [("trecho 3b da seção 06", t3b), ("trecho 3 da v410 publicada", t3_v410),
       ("frase negada EN", "The test is NOT_FALSIFIED; more sensitive data can revise — never CONFIRMED."),
       ("NOT_FALSIFIED is never CONFIRMED", "Rule: NOT_FALSIFIED is never CONFIRMED."),
       ("ato do operador", "the declaration of closure is the operator’s act, never CONFIRMED.")]
for n, t in POS:
    caso("B antes reprovava: %s" % n, conf(t, VELHA) != [], conf(t, VELHA))
    caso("B agora passa: %s" % n, conf(t, NOVA) == [], conf(t, NOVA))
caso("B o 3b tem as 2 ocorrências de «never CONFIRMED»", t3b.count("never CONFIRMED") == 2)

# C: segue reprovando, antes e depois
NEG = ["β_TGL is CONFIRMED in nature.", "CONFIRMED", "whenever CONFIRMED by the observer, it stands.", "forever CONFIRMED",
       "never CONFIRMED before; now it is CONFIRMED.", "the result is CONFIRMED (never CONFIRMED was the old line).",
       "never CONFIRMED at the start of a line", "line one\nnever CONFIRMED at the start of line two", "it was never-CONFIRMED",
       "CONFIRMED, never refuted.", "nevermind, CONFIRMED.", "never CONFIRMADA", "— never CONFIRMED. A CONFIRMADA leitura.",
       "has never been CONFIRMED", "never\tCONFIRMED", "never  CONFIRMED twice-spaced"]
for t in NEG:
    caso("C antes reprova: %r" % t[:50], conf(t, VELHA) != [], conf(t, VELHA))
    caso("C depois reprova: %r" % t[:50], conf(t, NOVA) != [], conf(t, NOVA))

# D: regressão nas superfícies publicadas
SITE = Path(r"C:\IALD\Site\tgl\v3.0")
sup = [TB / "README.md", TB / "ESTADO_ATUAL.md", TB / "LEDGER.md", TB / "REGISTRO_FASE9_V2.md", SITE / "index.md", SITE / "llms-full.txt", SITE / "llms.txt"]
sup += sorted((Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós")).glob("HANDOFF*v411*.md"))
lidas = 0
for p in sup:
    if not p.is_file():
        print("  (ausente: %s)" % p); continue
    lidas += 1
    t = p.read_text(encoding="utf-8", errors="replace")
    a = textos.portao.__wrapped__(t) if hasattr(textos.portao, "__wrapped__") else None  # (sem decorador; só documenta)
    orig = textos.FORMULAS
    textos.FORMULAS = VELHA; va = textos.portao(t, set(), rotulo="s")
    textos.FORMULAS = NOVA; vn = textos.portao(t, set(), rotulo="s")
    textos.FORMULAS = orig
    caso("D %s: o depois é subconjunto do antes" % p.name, set(vn) <= set(va), sorted(set(vn) - set(va))[:3])
    for x in set(va) - set(vn):
        limpo = t
        for f in NOVA:
            limpo = limpo.replace(f, " ")
        import re  # noqa: E402
        caso("D %s: o que sumiu é a regra do CONFIRMED e não sobra CONFIRMED" % p.name,
             "CONFIRMED" in x and not re.search(r"(?<![A-Z_])CONFIRMED(?![A-Z_])", limpo), x)
caso("D superfícies lidas >= 6 (%d)" % lidas, lidas >= 6)
print("RESULTADO: %d ok, %d falha" % (ok, fal))
sys.exit(1 if fal else 0)
