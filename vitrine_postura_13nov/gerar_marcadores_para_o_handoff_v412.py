# -*- coding: utf-8 -*-
"""Gera, para a gerência c1, o bloco PRONTO dos marcadores que a G1 passa a exigir do handoff com o H0DN aberto (h0dn.TODOS), com os textos
do arquivo ratificado da v411 (os mesmos que estão no ar depois da errata da vitrine de 13/11). A c1 cola no handoff da v412 e ajusta o que
a v412 mudar. Só leitura das fontes; grava um .md nesta pasta. 13/11/2026, claude-site-custodia."""
import hashlib, json, re, sys
from pathlib import Path

CEN = Path(r"C:\IALD\Central de Patentes")
NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós")
sys.path.insert(0, str(CEN / "tools"))
from custodia_g1 import h0dn  # noqa: E402

V = sys.argv[1] if len(sys.argv) > 1 else "v412"
rat = json.loads((CEN / "work" / "custodia_G1" / "decisoes" / "VITRINE_RATIFICADA_v411.json").read_text(encoding="utf-8"))
T = {k: v["texto"] for k, v in rat["textos"].items()}
ho = (NOS / "HANDOFF_v411_CUSTODIA.md").read_text(encoding="utf-8")
M = {n: c for n, c in re.findall(r"<!-- INICIO_([A-Z0-9_]+)_v411 -->\n?(.*?)\n?<!-- FIM_\1_v411 -->", ho, flags=re.S)}
L = ["# Marcadores que a G1 exige do handoff com o H0DN aberto — bloco pronto para a %s" % V, "",
     "Gerado por script (`gerar_marcadores_para_o_handoff_v412.py`) do arquivo ratificado da v411 (`VITRINE_RATIFICADA_v411.json`, sha16 `%s`)."
     % hashlib.sha256((CEN / "work" / "custodia_G1" / "decisoes" / "VITRINE_RATIFICADA_v411.json").read_bytes()).hexdigest()[:16],
     "São os %d marcadores de `h0dn.TODOS`: NOTA_EN (da custódia), %d README_*, %d ESTATUTO_* e %d da vitrine. Os textos abaixo são os que estão no ar desde a errata de 13/11;"
     % (len(h0dn.TODOS), len(h0dn.MARCADORES_README), len(h0dn.MARCADORES_ESTATUTO), len(h0dn.MARCADORES_VITRINE)),
     "os de origem «handoff de 12/11» não foram tocados pela errata. Com um arquivo `VITRINE_RATIFICADA_vNNN.json` de versão ANTERIOR presente em",
     "`work\\custodia_G1\\decisoes\\`, a G1 PARA: o arquivo da v411 sai por ato dito antes da custódia da %s." % V, ""]
for mk in h0dn.TODOS:
    if mk in T:
        txt, org = T[mk], "arquivo ratificado da v411"
    elif mk in M:
        txt, org = M[mk].strip("\n"), "handoff de 12/11 (não tocado pela errata)"
    else:
        txt, org = "(SEM TEXTO: a gerência escreve)", "ausente"
    L += ["<!-- origem: %s -->" % org, "<!-- INICIO_%s_%s -->" % (mk, V), txt, "<!-- FIM_%s_%s -->" % (mk, V), ""]
out = Path(__file__).resolve().parent / ("MARCADORES_PARA_O_HANDOFF_%s.md" % V)
b = ("\n".join(L)).encode("utf-8")
out.write_bytes(b)
print("%s: %d marcadores, %d B, sha16 %s | sem texto: %s" % (out.name, len(h0dn.TODOS), len(b), hashlib.sha256(b).hexdigest()[:16], [mk for mk in h0dn.TODOS if mk not in T and mk not in M]))
