# -*- coding: utf-8 -*-
"""CITATION.cff do espelho, o resumo (abstract), 13/11/2026, claude-site-custodia; ordem e ratificação do operador de 13/11; de acordo da c1.
As frases do teste escritas em 12/11 («…free Cepheids 4.38 sigma, below 5. Retrodiction without fit, amended after the guard; not blind.»)
dão lugar ao texto ratificado ESTATUTO_CURTO_EN (ASCII; as duas linhas, o termo com autor e data, o caminho das sete ressalvas, o elo
fechado), lido do arquivo ratificado. O resto do resumo não muda. O bloco é redobrado em linhas de até 110 colunas (escalar dobrado do YAML:
a quebra de linha vale um espaço). Sem --gravar só mostra. Backup de bytes; idempotente pelo texto novo."""
import hashlib, json, re, sys, textwrap, time
from pathlib import Path

CEN = Path(r"C:\IALD\Central de Patentes")
P = Path(r"C:\IALD\Artigo\the_boundary") / "CITATION.cff"
sys.path.insert(0, str(CEN / "tools"))
from custodia_g1 import h0dn  # noqa: E402

NOVO = json.loads((CEN / "work" / "custodia_G1" / "decisoes" / "VITRINE_RATIFICADA_v411.json").read_text(encoding="utf-8"))["textos"]["ESTATUTO_CURTO_EN"]["texto"]
assert NOVO.isascii()
b = P.read_bytes()
assert b"\r\n" not in b
t = b.decode("utf-8")
m = re.search(r"(?ms)^abstract: >\n(.*)\Z", t)
assert m, "o resumo não é o último bloco do CITATION.cff - PARAR"
linhas = m.group(1).rstrip("\n").split("\n")
assert all(x.startswith("  ") and not x.startswith("   ") for x in linhas), "o resumo não está com dois espaços de recuo em toda linha - PARAR"
um = " ".join(x.strip() for x in linhas)
if NOVO in um:
    print("CITATION.cff: o resumo já traz o texto ratificado")
    sys.exit(0)
INI, FIM = "Hubble-ratio test H0DN x BG1 (pre-registered;", "amended after the guard; not blind."
assert um.count(INI) == 1 and um.count(FIM) == 1 and um.index(INI) < um.index(FIM)
velho = um[um.index(INI): um.index(FIM) + len(FIM)]
novo_um = um.replace(velho, NOVO)
for deve in ("confirmation by outside observers (creditation) is refused. " + NOVO[:40], NOVO[-40:] + " Read with the whole record: 11 pre-registered charges, none falsified."):
    assert deve in novo_um, deve
viol = h0dn.f67(novo_um)
assert not viol, "a F67 reprova o resumo novo: %s" % viol[:3]
assert h0dn.guarda_do_elo({"CITATION.cff": novo_um}) == [], h0dn.guarda_do_elo({"CITATION.cff": novo_um})
dobrado = textwrap.wrap(novo_um, width=108, break_long_words=False, break_on_hyphens=False)
assert " ".join(dobrado) == novo_um, "a redobra mudou o texto - PARAR"
novo_t = t[:m.start(1)] + "".join("  " + x + "\n" for x in dobrado)
n = novo_t.encode("utf-8")
print("sai  (%d B): %s" % (len(velho), velho))
print("entra (%d B): %s" % (len(NOVO), NOVO))
print("CITATION.cff: %d -> %d B; %d linhas no resumo (a mais longa, %d colunas)" % (len(b), len(n), len(dobrado), max(len(x) for x in dobrado) + 2))
if "--gravar" in sys.argv:
    bak = P.with_name(P.name + ".bak_%s_vitrine" % time.strftime("%Y%m%d_%H%M%S"))
    bak.write_bytes(b)
    assert bak.read_bytes() == b
    tmp = P.with_name(P.name + ".tmp_vit")
    tmp.write_bytes(n)
    assert tmp.read_bytes() == n
    tmp.replace(P)
    print("gravado: antes sha16 %s | depois sha16 %s | backup %s" % (hashlib.sha256(b).hexdigest()[:16], hashlib.sha256(n).hexdigest()[:16], bak.name))
else:
    print("(sem --gravar: nada foi escrito)")
