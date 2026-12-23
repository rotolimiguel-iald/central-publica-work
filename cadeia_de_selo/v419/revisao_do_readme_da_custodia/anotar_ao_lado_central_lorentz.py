# -*- coding: utf-8 -*-
"""anotar_ao_lado_central_lorentz.py [--aplicar]
Adds, BESIDE, two notes to the central memory of the house (C:\\IALD\\CLAUDE.md) about the status of the Lorentz signature
sealed in v419. Nothing existing is changed: two lines are inserted, each after the line that carries a named marker.
Rule of the immediate backup: byte backup in the same folder, write to a temporary file, verify, replace, verify again.
Every hash and the sealed sentence are read from the artifacts here; nothing is typed from memory.
Without --aplicar it only says what it would do."""
import hashlib
import os
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
APLICAR = "--aplicar" in sys.argv[1:]
CENTRAL = Path(r"C:\IALD\CLAUDE.md")
NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós")
FALA = Path(r"C:\IALD\Central de Patentes\work\cunhagens_13out"
            r"\OPERADOR_20dez_v419_o_fechamento_de_p_np_fronteira_igual_linguagem_incorporar_tudo_e_a_constante_da_luz_no_readme_verbatim.txt")
ESTADO_ESPERADO = "5b694f00dc1c39e3"          # the state of the central file measured by script before this tool was written
MARCA_V392 = "<!-- errata_v392_selada -->"
MARCA_07OUT = "<!-- errata_releitura_e_palavra_08out -->"   # the last line of the chain of the 07/10 errata, in item 1
MARCA_NOVA = "<!-- estatuto_da_assinatura_de_lorentz_v419_23dez -->"
MARCA_PONTEIRO = "<!-- familia_de_lorentz_v419_23dez -->"

sha = lambda b: hashlib.sha256(b).hexdigest()   # noqa: E731

b0 = CENTRAL.read_bytes()
assert sha(b0)[:16] == ESTADO_ESPERADO, "o arquivo central mudou desde a medida: %s" % sha(b0)[:16]
assert b"\r" not in b0, "o arquivo central tem CR: esta ferramenta so' trata LF"
txt = b0.decode("utf-8")
assert MARCA_NOVA not in txt and MARCA_PONTEIRO not in txt, "a nota ja esta' la'"
linhas = txt.split("\n")

# the operator's request, by bytes
fb = FALA.read_bytes()
PEDIDO = "importantíssimo esclarecer isso no readme e mudar o estatudo da assinatura de Lorentz"
assert PEDIDO.encode("utf-8") in fb, "a fala citada nao esta' nos bytes do arquivo"
fala_sha16 = sha(fb)[:16]

# the sealed sentence, read from the article emitted by the sealed run
art = NOS / "um_absoluto_pt.txt"
ab = art.read_bytes()
cand = [ln for ln in ab.decode("utf-8").split("\n") if ln.startswith("* A família de Lorentz das cunhas está no kernel")]
assert len(cand) == 1, "esperava uma linha do artigo, achei %d" % len(cand)
frase = cand[0][2:].strip()
assert frase.endswith("[OPEN].") and "«" not in frase and "”" not in frase and "“" not in frase
um_sha16 = sha((NOS / "um.py").read_bytes())[:16]
art_sha16 = sha(ab)[:16]

nota = (
    "> ⚠ **AO LADO (23/12/2026, gerência c1; lido do artigo selado da v419 por script; os parágrafos acima ficam como registro):** "
    "O ESTATUTO DA ASSINATURA DE LORENTZ. Onde esta memória diz que a família de Lorentz de cunhas “segue fora do kernel [OPEN]” "
    "(a errata da v392, acima; a errata de 07/10 das rotações homônimas, mais acima; o N0, §4 e §7), lê-se o estado selado na v419 "
    "(`um.py` `%s`; artigo `um_absoluto_pt.txt`, sha16 `%s`, verbatim): “%s” "
    "O autor pediu esse esclarecimento em 20/12/2026: «%s» (bytes em `Central de Patentes\\work\\cunhagens_13out\\%s`, sha16 `%s`). "
    "A H3 em toda tela segue [KNOWN] (Jacobson 1995); validade, não creditação. %s"
    % (um_sha16, art_sha16, frase, PEDIDO, FALA.name, fala_sha16, MARCA_NOVA))
ponteiro = (
    "   ⚠ **AO LADO (23/12/2026, gerência c1; lido do artigo selado da v419 por script):** onde a errata de 07/10 acima "
    "(rotações homônimas) diz que a família de Lorentz de cunhas não está no kernel nem no tipo, lê-se o estado selado na v419: "
    "ela está no kernel para o campo livre de Maxwell no espaço-tempo plano [REAL]; no atlas curvo, a cinemática em cada ponto é "
    "teorema e a dinâmica segue [OPEN]. A nota inteira, com o texto do artigo selado, está ao lado da errata da v392, mais abaixo. %s"
    % MARCA_PONTEIRO)


def unica(marca):
    idx = [i for i, ln in enumerate(linhas) if marca in ln]
    assert len(idx) == 1, "a marca %s aparece %d vezes" % (marca, len(idx))
    return idx[0]


i_v392, i_07 = unica(MARCA_V392), unica(MARCA_07OUT)
assert i_07 < i_v392
assert linhas[i_v392].startswith("> ⚠ **ERRATA AO LADO (13/10/2026, v392"), linhas[i_v392][:60]
assert linhas[i_07].startswith("   ⚠ **AO LADO (08/10/2026"), linhas[i_07][:60]
novas = linhas[:i_07 + 1] + [ponteiro] + linhas[i_07 + 1:i_v392 + 1] + [nota] + linhas[i_v392 + 1:]
b1 = "\n".join(novas).encode("utf-8")
acrescimo = len(ponteiro.encode("utf-8")) + len(nota.encode("utf-8")) + 2
assert len(b1) == len(b0) + acrescimo
# nothing existing changes: removing the two new lines gives back the original bytes
assert "\n".join([ln for ln in novas if ln is not ponteiro and ln is not nota]).encode("utf-8") == b0

print("arquivo central: %d B, sha16 %s; depois: %d B (+%d), sha16 %s" % (len(b0), sha(b0)[:16], len(b1), acrescimo, sha(b1)[:16]))
print("o ponteiro entra depois da linha %d; a nota entra depois da linha %d (linhas contadas de 1, no arquivo de antes)" % (i_07 + 1, i_v392 + 1))
print("--- o ponteiro:\n%s" % ponteiro)
print("--- a nota:\n%s" % nota)
if not APLICAR:
    print("ENSAIO: nada gravado.")
    sys.exit(0)

carimbo = time.strftime("%Y%m%d_%H%M%S")
bak = CENTRAL.with_name(CENTRAL.name + ".bak_%s_c1" % carimbo)
assert not bak.exists()
bak.write_bytes(b0)
assert bak.read_bytes() == b0
tmp = CENTRAL.with_name(CENTRAL.name + ".tmp_c1")
tmp.write_bytes(b1)
assert tmp.stat().st_size == len(b1) and sha(tmp.read_bytes()) == sha(b1)
assert sha(CENTRAL.read_bytes()) == sha(b0), "o arquivo central mudou durante a gravacao"
os.replace(tmp, CENTRAL)
b2 = CENTRAL.read_bytes()
assert b2 == b1 and len(b2) > len(b0)
print("GRAVADO: %s | %d B | sha16 %s | backup de bytes %s (%d B)" % (CENTRAL, len(b2), sha(b2)[:16], bak.name, len(b0)))
