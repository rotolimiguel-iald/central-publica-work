# -*- coding: utf-8 -*-
"""montar_trocas_do_artigo_v418.py -- (gerencia c1) writes TROCAS_DO_ARTIGO_v418.json: the sentences of the abstract of the inherited article
that the kernel of the v418 makes false, each with the new sentence, the reason and the kernel declarations that sustain it. The generator
of the candidate applies them (and refuses a row whose declarations are not of the kernel). Read only on the sealed um.py of Nós.

The four rows are one fact, in the two languages and in the two paragraphs of the abstract that state it: the abstract of the v417 says the
Lorentz family of wedges remains open. For the free Maxwell net in flat Minkowski space it is a theorem (the covariance of the wedges and
the KMS property of the vacuum on every transformed wedge were already in the sealed kernel; the flow of the Tomita realization of every
wedge, in the predicate of the kernel, enters with this version). What remains open is the curved case and a global solution.
The paragraph of the computation is not touched here.
usage: python -I -B -X utf8 montar_trocas_do_artigo_v418.py"""
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
UM = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\um.py"
ONDE = "_v415_resumo_tex"
NL = "\"\n            r\""          # the end of one piece of the literal and the start of the next, as the function writes them
SUSTENTA = ["TGLExt.CunhasCovariantes.cunha_covariante", "TGLExt.CunhasCovariantes.kms_da_cunha_transformada",
            "TGLExt.OFluxoModularEOImpulso.bisognano_wichmann_em_toda_cunha", "TGLExt.OFluxoModularEOImpulso.o_fluxo_depende_so_da_regiao"]
PORQUE = ("para a rede de Maxwell livre no espaço de Minkowski plano, a covariância das cunhas, o vácuo KMS em cada cunha transformada e o fluxo "
          "da realização de Tomita de cada cunha são teoremas do kernel; aberto fica o caso curvo e a solução global")
ROWS = [
    (r"posto positivo. A família de " + NL + r"Lorentz de cunhas e uma solução global seguem \textsf{[OPEN]}.",
     r"posto positivo. Para a rede de Maxwell livre no espaço de " + NL
     + r"Minkowski plano, a órbita da cunha direita pelo grupo de Poincaré é covariante, o vácuo é KMS para o fluxo de cada cunha da família, e o " + NL
     + r"fluxo da realização de Tomita de cada cunha, no predicado do kernel, é o impulso dela e depende só da região \textsf{[REAL]}. O caso " + NL
     + r"curvo, com as cunhas das direções nulas de um atlas, e uma solução global da lei de campo seguem \textsf{[OPEN]}."),
    (r"em segundos; a família de Lorentz de cunhas e uma solução global da lei de campo \textsf{[OPEN]}. ",
     r"em segundos; as cunhas de um atlas curvo e uma solução global da lei de campo \textsf{[OPEN]}. "),
    (r"there is no positive post. The Lorentz family of wedges and a global solution remain \textsf{[OPEN]}.",
     r"there is no positive post. For the free Maxwell net in flat " + NL
     + r"Minkowski space, the orbit of the right wedge under the Poincaré group is covariant, the vacuum is KMS for the flow of each wedge of " + NL
     + r"the family, and the flow of the Tomita realization of each wedge, in the predicate of the kernel, is its boost and depends only on " + NL
     + r"the region \textsf{[REAL]}. The curved case, with the wedges of the null directions of an atlas, and a global solution of the field " + NL
     + r"law remain \textsf{[OPEN]}."),
    (r"in seconds; the Lorentz family of wedges and a global solution of the field law ",
     r"in seconds; the wedges of a curved atlas and a global solution of the field law "),
]
b = open(UM, "rb").read()
t = b.decode("utf-8").replace("\r\n", "\n")          # the generator reads the base this way
m = re.search(r"(?m)^def %s\(.*?(?=^\S)" % ONDE, t, re.S)
assert m, "the function of the abstract was not found"
corpo = m.group(0)
trocas = []
for velho, novo in ROWS:
    assert t.count(velho) == 1 and corpo.count(velho) == 1, ("the old sentence is not exactly once in the abstract", velho[:60], t.count(velho), corpo.count(velho))
    assert novo.count('"') % 2 == velho.count('"') % 2, "the pieces of the literal do not close"
    trocas.append({"onde": ONDE, "velho": velho, "novo": novo, "porque": PORQUE, "sustenta": SUSTENTA, "vezes": 1})
out = {"base_um_py_sha256": hashlib.sha256(b).hexdigest(), "trocas": trocas}
raw = (json.dumps(out, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
dst = os.path.join(HERE, "TROCAS_DO_ARTIGO_v418.json")
open(dst + ".tmp", "wb").write(raw)
assert os.path.getsize(dst + ".tmp") == len(raw)
os.replace(dst + ".tmp", dst)
print("TROCAS_DO_ARTIGO_v418.json", len(trocas), "trocas; base", out["base_um_py_sha256"][:16], "; sha16", hashlib.sha256(raw).hexdigest()[:16])
