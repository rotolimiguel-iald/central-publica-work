# -*- coding: utf-8 -*-
"""Grava work\\custodia_G1\\decisoes\\NOTA_AO_LADO_ESTADO_v416.json (01/12/2026, claude-site-custodia): a nota AO LADO do parágrafo do status do
handoff (bloco NOTA_EN_v416, verbatim, intocado), que termina com «The Zenodo deposit holds v415 (10.5281/zenodo.24559707).» — verdade na hora
do handoff; o operador depositou a v416 depois, antes do commit da custódia. O texto é o da nota da v415 (texto da gerência c1, pinado em
decisoes\\NOTA_AO_LADO_ESTADO_v415.json) com as constantes da v416, por trocas exatas e contadas; os valores novos vêm do registro público
guardado (API_RECORD_24718254.json) e do CITATION.cff do espelho, nunca digitados. Não sobrescreve."""
import hashlib, json, os, re, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
W = Path(__file__).resolve().parent
DEC = Path(r"C:\IALD\Central de Patentes\work\custodia_G1\decisoes")
TB = Path(r"C:\IALD\Artigo\the_boundary")
ant = json.loads((DEC / "NOTA_AO_LADO_ESTADO_v415.json").read_text(encoding="utf-8"))
assert hashlib.sha256(ant["texto"].encode("utf-8")).hexdigest() == ant["texto_sha256"]
rec = json.loads((W / "API_RECORD_24718254.json").read_text(encoding="utf-8"))
doi, data = rec["doi"], rec["metadata"]["publication_date"]
assert rec["metadata"]["version"] == "416"
cff = (TB / "CITATION.cff").read_text(encoding="utf-8")
m = re.search(r'value: "(10\.5281/zenodo\.\d+)"\n    description: "the previous Zenodo version: (v\d+),', cff)
assert m and m.group(2) == "v415", m and m.groups()
doi_ant = m.group(1)
dd, mm, aa = data[8:10], data[5:7], data[0:4]
t = ant["texto"]
for a, b in (("(beside, 26/11/2026)", "(beside, %s/%s/%s)" % (dd, mm, aa)),
             ("Since 2026-11-26 the Zenodo deposit holds v415 ([10.5281/zenodo.24559707](https://doi.org/10.5281/zenodo.24559707);",
              "Since %s the Zenodo deposit holds v416 ([%s](https://doi.org/%s);" % (data, doi, doi)),
             ("the previous deposit holds v413 (10.5281/zenodo.24417552).", "the previous deposit holds v415 (%s)." % doi_ant)):
    assert t.count(a) == 1, (a, t.count(a))
    t = t.replace(a, b)
assert "v413" not in t and "24417552" not in t and "26/11" not in t
handoff = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\HANDOFF_v416_CUSTODIA.md").read_text(encoding="utf-8")
assert "The Zenodo deposit holds v415 (%s)." % doi_ant in handoff, "o bloco NOTA_EN_v416 não termina como esperado"
d = {"schema": "iald.custodia.nota_ao_lado_estado/v1", "versao": "v416", "quando": data,
     "de": ("custódia (claude-site-custodia), 01/12/2026: o texto é o da nota da v415, que é da gerência c1 (decisoes\\NOTA_AO_LADO_ESTADO_v415.json, "
            "texto_sha256 %s), com as constantes da v416 trocadas por script (a data, a versão e o DOI do depósito, lidos do registro público; "
            "a versão e o DOI do depósito anterior, lidos do CITATION.cff)" % ant["texto_sha256"]),
     "onde": "ESTADO_ATUAL.md, logo abaixo do parágrafo «Status that goes with v416 (not to be cut)» (bloco NOTA_EN_v416 do handoff, verbatim, intocado)",
     "por_que": ("o parágrafo do handoff termina com «The Zenodo deposit holds v415 (%s).», verdade na hora do handoff; o operador depositou a v416 "
                 "depois, antes do commit da custódia. A nota fica ao lado; o bloco verbatim não se mexe." % doi_ant),
     "texto": t, "texto_sha256": hashlib.sha256(t.encode("utf-8")).hexdigest()}
P = DEC / "NOTA_AO_LADO_ESTADO_v416.json"
if P.exists():
    sys.exit("PARAR: já existe %s" % P)
b = (json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
tmp = P.with_name(P.name + ".tmp_grava")
tmp.write_bytes(b)
assert tmp.stat().st_size == len(b)
os.replace(tmp, P)
print("gravado:", P.name, "| sha256", hashlib.sha256(P.read_bytes()).hexdigest())
print("texto:", t)
