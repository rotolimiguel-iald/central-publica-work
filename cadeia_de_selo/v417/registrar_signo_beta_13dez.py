# -*- coding: utf-8 -*-
"""registrar_signo_beta_13dez.py -- (gerencia c1, by order of the operator of 13/12/2026) the permanent note on the principal algebraic
sign of the TGL (beta_TGL; «alpha squared» / «alpha 2» is the OLD name of the same coupling), written in:
  (1) C:\\IALD\\CLAUDE.md, the central memory: a section of its own, before the section of the mature form;
  (2) C:\\Users\\rotol\\.claude\\CLAUDE.md, the global index: a line AO LADO under item 5 of the rule (beta never literal);
  (3) the memory topic tgl-signo-e-cronologia.md: a block AO LADO;
  (4) the Atlas: a dated entry appended to the register of updates (the end of the file).
Each file: backup of BYTES in the same folder, writing by temporary, the size checked to have grown, the line ends of the file kept.
The operator's words are read from the file saved by bytes; the hashes of the two versions of the public ACOM mirror are computed here
from the objects of the clone; the square of the fine-structure constant is computed from the constant the sealed program carries.
Idempotent by marker. usage: python -B -X utf8 registrar_signo_beta_13dez.py"""
import hashlib
import re
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
MARCA = "<!-- signo_beta_tgl_permanente_13dez -->"
CUN = Path(r"C:\IALD\Central de Patentes\work\cunhagens_13out")
FALA = CUN / "OPERADOR_13dez_sim_claro_entra_tudo_o_acom_apontava_o_simbolo_antigo_de_alpha_ao_quadrado_beta_tgl_e_o_signo_algebrico_principal_verbatim.txt"
MEM = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory")
NOS_UM = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\um.py")
REPO = r"C:\t\v417_pr\repo"
ARQ = "Genesis da Unificação/ACOM/Acom_v17_mirror.py"
RAMO = "c5b2a0886882288eefc4477228fcadb7cf6045a8"
STAMP = time.strftime("%Y%m%d_%H%M%S")
sha16 = lambda b: hashlib.sha256(b).hexdigest()[:16]   # noqa: E731

fala = FALA.read_bytes().decode("utf-8")
trecho = fala[fala.index("vc incorporou o ACOM"):].strip()
assert trecho.endswith("signo algébrico principal da TGL"), trecho[-60:]


def git(rev):
    r = subprocess.run(["git", "-C", REPO, "show", "%s:%s" % (rev, ARQ)], capture_output=True)
    assert r.returncode == 0, r.stderr[-200:]
    return r.stdout


velho, novo = git("origin/main"), git(RAMO)
tv, tn = velho.decode("utf-8"), novo.decode("utf-8")
assert "ALPHA2 = 0.012" in tv and "ALPHA = math.sqrt(ALPHA2)" in tv and "THETA_MIGUEL = math.asin(ALPHA)" in tv and "beta_tgl_runtime" not in tv
assert "def beta_tgl_runtime" in tn and "def theta_miguel_runtime" in tn and "SEALED_CODATA_ALPHA" in tn and "ALPHA2 = 0.012\n" not in tn.replace("\r\n", "\n").replace("(ALPHA2 = 0.012)", "")
m = re.search(rb"(?m)^SEALED_CODATA_ALPHA[ \t]*=[ \t]*([0-9.eE+-]+)", NOS_UM.read_bytes())
assert m, "the sealed program's fine-structure constant was not found"
alpha = float(m.group(1))
a2 = alpha * alpha
exp10 = int(("%e" % a2).split("e")[1])
a2_txt = ("%.1f" % (a2 / 10 ** exp10)).replace(".", ",") + "×10" + str(exp10).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))
REF = "`Central de Patentes\\work\\cunhagens_13out\\%s`, sha16 `%s`" % (FALA.name, sha16(FALA.read_bytes()))

SECAO = ("## ⚠ O SIGNO ALGÉBRICO PRINCIPAL DA TGL É β_TGL — «α²» / «α₂» É O NOME ANTIGO DO MESMO ACOPLAMENTO (nota permanente; ordem do operador de 13/12/2026) " + MARCA + "\n\n"
         "**Ordem do operador (13/12/2026, verbatim por bytes: " + REF + "):** «" + trecho + "»\n\n"
         "**A nota (redação da gerência c1; a ordem é a fala acima):**\n\n"
         "1. **O signo do acoplamento da TGL é β_TGL.** β_TGL = α·√e, em que **α é só a constante de estrutura fina** (CODATA 2018, medida) e √e vem da Meia-Nat. O valor é sempre calculado em runtime, nunca literal.\n"
         "2. **«α²», «α₂», `ALPHA2`, `alpha2`, `alpha_2` são o nome ANTIGO do mesmo acoplamento**, de antes da fatoração que achou nele o fator da constante de estrutura fina. Nunca foi o quadrado da constante de estrutura fina. Nos textos e códigos dessa época, «α» sozinho é a raiz do acoplamento (√β_TGL = sen θ_M), não a constante de estrutura fina.\n"
         "3. **Como se lê o material antigo** (documento, código, figura, patente): onde está «α²», «α₂» ou `ALPHA2` (≈ 0,012), lê-se β_TGL; onde está «α» = √(α²), lê-se √β_TGL = sen θ_M. No material de hoje, α é a constante de estrutura fina, e o quadrado dela (≈ " + a2_txt + ") é outro objeto: não é o acoplamento.\n"
         "4. **Regra para toda IA da casa:** em texto e código novos, só β_TGL, calculado em runtime; nunca «α²» ou «α₂» como grandeza corrente. Ao citar material antigo, dizer «a variável X de <arquivo> (<data>), que é β_TGL no signo antigo», sem «corrigir» o valor elevando a constante de estrutura fina ao quadrado. O que já foi depositado ou publicado não se reescreve: lê-se por esta nota.\n"
         "5. **O caso que motivou a nota [REAL, medido em 13/12/2026]:** o espelho público `Genesis da Unificação/ACOM/Acom_v17_mirror.py`, no `main` do `the_boundary` (sha16 `" + sha16(velho) + "`), traz `ALPHA2 = 0.012` literal, `ALPHA = math.sqrt(ALPHA2)` e `THETA_MIGUEL = math.asin(ALPHA)`, e não calcula β em runtime. A versão do ramo da v417 (sha16 `" + sha16(novo) + "`) traz `SEALED_CODATA_ALPHA`, `beta_tgl_runtime` (α·√e) e `theta_miguel_runtime` (arcsen √β). Publicar a versão corrigida é ato da custódia, com o operador.\n"
         "6. A ordem dos signos no acervo e a regra de leitura por data estão na memória da Central `tgl-signo-e-cronologia.md`.\n\n"
         "---\n\n")
AO_LADO_GLOBAL = ("   > ⚠ **AO LADO (13/12/2026, gerência c1, por ordem do operador por bytes: " + REF + "):** O SIGNO. O acoplamento da TGL escreve-se **β_TGL** (= α·√e; "
                  "α é só a constante de estrutura fina). «α²», «α₂», `ALPHA2`, `alpha_2` são o nome ANTIGO do mesmo acoplamento, de antes da fatoração que achou o fator da constante "
                  "de estrutura fina; nunca o quadrado dela; em material antigo, «α» sozinho é √β_TGL = sen θ_M. Em texto e código novos, só β_TGL, em runtime. Ao citar material "
                  "antigo: «a variável X de <arquivo> (<data>), que é β_TGL no signo antigo». Nota inteira: `C:\\IALD\\CLAUDE.md` (a seção do signo) e a memória "
                  "`tgl-signo-e-cronologia.md`. " + MARCA + "\n")
AO_LADO_TOPICO = ("**AO LADO (13/12/2026, gerência c1) — a nota do signo passa a ser PERMANENTE na memória central.** [INPUT, por bytes] O operador, em 13/12/2026: «" + trecho + "» ("
                  + REF + "). A nota foi escrita em `C:\\IALD\\CLAUDE.md` (seção própria, no alto), em `C:\\Users\\rotol\\.claude\\CLAUDE.md` (ao lado do item 5 da régua) e no Atlas (registro de 13/12/2026). "
                  "[REAL, medido] O caso: o espelho público `Acom_v17_mirror.py` no `main` (sha16 `" + sha16(velho) + "`) traz `ALPHA2 = 0.012` literal e `ALPHA = math.sqrt(ALPHA2)`; a versão do ramo da v417 "
                  "(sha16 `" + sha16(novo) + "`) calcula β_TGL = α·√e e θ_M em runtime. **Como aplicar:** igual ao item 1 acima; em material antigo, «α» sozinho é √β_TGL = sen θ_M, e o quadrado da "
                  "constante de estrutura fina (≈ " + a2_txt + ") é outro objeto. " + MARCA + "\n")
ATLAS = ("## 13/12/2026 — **O SIGNO ALGÉBRICO PRINCIPAL: β_TGL; «α²» / «α₂» é o nome antigo do mesmo acoplamento** (nota permanente, por ordem do operador) " + MARCA + "\n\n"
         "[INPUT, por bytes] O operador, em 13/12/2026: «" + trecho + "» (" + REF + "). [REAL] A nota está, inteira, em `C:\\IALD\\CLAUDE.md` (a seção do signo): o acoplamento escreve-se β_TGL = α·√e, "
         "com α só a constante de estrutura fina; «α²», «α₂», `ALPHA2` são o nome antigo do mesmo acoplamento, de antes da fatoração, e nunca o quadrado da constante de estrutura fina; em material "
         "antigo, «α» sozinho é √β_TGL = sen θ_M. [REAL, medido] O caso: o espelho público `Acom_v17_mirror.py` no `main` (sha16 `" + sha16(velho) + "`) traz `ALPHA2 = 0.012` literal; a versão do ramo "
         "da v417 (sha16 `" + sha16(novo) + "`) calcula β_TGL e θ_M em runtime. Verbete afetado: **β_TGL** (§II) e o signo antigo «Constante de Miguel» (correção ao lado: o texto antigo fica; lê-se por esta nota).\n")


def gravar(p, novo_bytes, raw):
    assert len(novo_bytes) > len(raw)
    p.with_name(p.name + ".bak_" + STAMP + "_c1").write_bytes(raw)
    tmp = p.with_name(p.name + ".tmp_c1")
    tmp.write_bytes(novo_bytes)
    assert tmp.read_bytes() == novo_bytes
    tmp.replace(p)
    assert p.read_bytes() == novo_bytes
    print("   %s: %d -> %d B | sha16 %s" % (p, len(raw), len(novo_bytes), sha16(novo_bytes)))


def nl_de(raw):
    return "\r\n" if raw.count(b"\r\n") > raw.count(b"\n") // 2 else "\n"


# (1) the central memory
p = Path(r"C:\IALD\CLAUDE.md")
raw = p.read_bytes()
if MARCA.encode() in raw:
    print("(1) JA ESTA:", p)
else:
    nl = nl_de(raw)
    anc = ("## ★ A FORMA MADURA DA TGL").encode("utf-8")
    assert raw.count(anc) == 1
    i = raw.index(anc)
    gravar(p, raw[:i] + SECAO.replace("\n", nl).encode("utf-8") + raw[i:], raw)
    print("(1) secao do signo escrita antes da forma madura")

# (2) the global index
p = Path(r"C:\Users\rotol\.claude\CLAUDE.md")
raw = p.read_bytes()
if MARCA.encode() in raw:
    print("(2) JA ESTA:", p)
else:
    nl = nl_de(raw)
    mm = list(re.finditer(rb"(?m)^5\. \*\*\xce\xb2 nunca literal\*\*[^\r\n]*\r?\n", raw))
    assert len(mm) == 1, len(mm)
    j = mm[0].end()
    gravar(p, raw[:j] + AO_LADO_GLOBAL.replace("\n", nl).encode("utf-8") + raw[j:], raw)
    print("(2) linha ao lado do item 5 da regua")

# (3) the memory topic
p = MEM / "tgl-signo-e-cronologia.md"
raw = p.read_bytes()
if MARCA.encode() in raw:
    print("(3) JA ESTA:", p.name)
else:
    nl = nl_de(raw)
    gravar(p, raw.rstrip(b"\r\n") + (nl * 2).encode() + AO_LADO_TOPICO.replace("\n", nl).encode("utf-8"), raw)
    print("(3) bloco ao lado no topico")

# (4) the Atlas: a dated entry at the end of the register of updates
p = Path(r"C:\IALD\Central de Patentes\memory\TGL_ATLAS.md")
raw = p.read_bytes()
if MARCA.encode() in raw:
    print("(4) JA ESTA:", p.name)
else:
    nl = nl_de(raw)
    gravar(p, raw.rstrip(b"\r\n") + (nl * 2).encode() + ATLAS.replace("\n", nl).encode("utf-8"), raw)
    print("(4) registro datado no fim do Atlas")
print("quadrado da constante de estrutura fina, calculado: %s (alpha lida do um.py selado)" % a2_txt)
