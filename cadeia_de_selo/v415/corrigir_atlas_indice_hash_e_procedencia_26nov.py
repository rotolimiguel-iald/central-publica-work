# -*- coding: utf-8 -*-
"""c1, 26/11/2026: two more corrections to the index tool (..\\atlas_indice.py), found when the regenerated index was read against HEAD:
  (1) the hash of each version is read from the seal header of the diary, but the three patterns only accepted the v3xx series: every
      row from v400 on showed no hash, and v412 lost the one it had when it stopped being the current version;
  (2) the provenance column fell back to the word 'bancada' whenever the module header named no one; since the headers say only what is
      proved, that fallback was a default, not a reading: it now prints a dash when the header does not say.
Anchored replacements (each old string must occur the stated number of times); byte backup; compile check before replacing.
usage: corrigir_atlas_indice_hash_e_procedencia_26nov.py"""
import datetime
import hashlib
import os
import py_compile

TOOL = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\atlas_indice.py"
STAMP = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
b0 = open(TOOL, "rb").read()
t = b0.decode("utf-8")
troca = [
    (r"\*\*(v3\d\d) SELADA", r"\*\*(v[34]\d\d) SELADA", 1),
    (r"\*\*A (v3\d\d)\*\* \(", r"\*\*A (v[34]\d\d)\*\* \(", 1),
    (r"re.finditer(r'(v3\d\d)[^\n]{0,200}?", r"re.finditer(r'(v[34]\d\d)[^\n]{0,200}?", 1),
    ("    return 'GERENCIA' if 'GERENCIA' in h else 'bancada'",
     "    return 'GERENCIA' if 'GERENCIA' in h else ('bancada' if re.search(r'bancada|BANCADA|ChatGPT|Chatgpt', h) else '—')   # 26/11/2026: sem palavra de molde quando o cabecalho nao diz", 1),
    ("(ver a errata de 04/10/2026 no §7).', '',",
     "(ver a errata de 04/10/2026 no §7). A procedência é lida do cabeçalho do módulo (ENTREGA_nnn, GERENCIA, bancada); «—» quando o cabeçalho não diz.', '',", 1),
]
for old, new, n in troca:
    assert t.count(old) == n, "ancora: %r aparece %d vez(es), esperado %d" % (old[:60], t.count(old), n)
    t = t.replace(old, new)
b1 = t.encode("utf-8")
bak = TOOL + ".bak_" + STAMP
assert not os.path.exists(bak)
with open(bak, "wb") as fh:
    fh.write(b0)
with open(TOOL + ".tmp", "wb") as fh:
    fh.write(b1)
py_compile.compile(TOOL + ".tmp", doraise=True)
os.replace(TOOL + ".tmp", TOOL)
print("atlas_indice.py: %d trocas ancoradas; %d -> %d B; compila; sha16 %s; backup %s" % (len(troca), len(b0), len(b1), hashlib.sha256(b1).hexdigest()[:16], os.path.basename(bak)))
