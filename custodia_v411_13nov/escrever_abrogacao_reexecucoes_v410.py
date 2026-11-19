# -*- coding: utf-8 -*-
"""Ab-rogação das reexecuções da v410 na G1 (C19, C20, C21, C17C), por decisão da gerência c1 de 13/11/2026 e pela regra do operador de
04/11/2026 (ordem cumprida ou sem objeto é ab-rogada). Grava o registro em work\\custodia_G1\\decisoes\\ (o quadro de vigência das decisões
da G1), com a razão; o que a G1 não gravou da v410 fica como história e não se reescreve. Tudo lido do disco. Arquivo novo ('xb').
13/11/2026, claude-site-custodia. Uso: python -X utf8 <este>"""
import hashlib, json, time
from pathlib import Path

CEN = Path(r"C:\IALD\Central de Patentes")
OUT = CEN / "work" / "custodia_G1" / "decisoes" / "AB_ROGACAO_REEXECUCOES_v410_13nov.json"
ABROG = CEN / "work" / "abrogacao_04nov" / "OPERADOR_04nov_abrogacao_verbatim.txt"
RUN = CEN / "work" / "custodia_G1" / "runs" / "v410_20261111_051935" / "RELATORIO.json"
RES012 = Path(r"C:\IALD\TUNEL_CLAUDE_APP\RESULTADOS\012_RESULTADO.json")
SELO = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\um_absoluto_selo.json")
RUN411 = CEN / "work" / "custodia_G1" / "runs" / "v411_20261113_051453" / "RELATORIO.json"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


rel = json.loads(RUN.read_text(encoding="utf-8"))
assert rel["versao"] == "v410" and rel["codigo"] == 20, "o último run da v410 não é o parado com código 20 - PARAR"
selo = json.loads(SELO.read_text(encoding="utf-8"))
assert selo["um_version"] == "v411", "o selo corrente não é a v411: a razão «sem objeto» não vale - PARAR"
r012 = json.loads(RES012.read_text(encoding="utf-8"))
assert r012["estado"] == "cumprida" and r012["app"]["release_instalada"] == "v410"
rec = {
    "schema": "iald.custodia.ab_rogacao/v1",
    "quando": time.strftime("%Y-%m-%dT%H:%M:%S"),
    "por": "claude-site-custodia, por decisão da gerência c1 (13/11/2026, mensagem entre sessões: «Ab-rogar as reexecuções da v410 (C19, C20, C21, C17C): SIM»)",
    "regra_do_operador": {"arquivo": str(ABROG), "sha256": sha(ABROG), "data": "04/11/2026"},
    "versao": "v410",
    "passos_ab_rogados": ["C19", "C20", "C21", "C17C"],
    "estado": "ab-rogados (sem objeto)",
    "razao": ("a G1 mede o selo corrente; desde a custódia da v411 (13/11/2026) o selo corrente é a v411 (pino %s), e C19 (o quadro do organismo), "
              "C20 (as pernas do selo), C21 (a release do app) e C17C (a transição t3 da ACOM) medidos agora leriam a v411, não a v410. "
              "A release v410 do app foi instalada e verificada pela ORDEM 012 (RESULTADOS\\012_RESULTADO.json, estado cumprida, %s); "
              "a G1 não gravou essa conferência da v410, e isso fica como história: não se reescreve." % (selo["sha256"]["um.py"][:16], r012.get("hora", "")[:19])),
    "evidencias": {
        "ultimo_run_v410": {"arquivo": str(RUN), "sha256": sha(RUN), "codigo": rel["codigo"], "fim": rel["fim"]},
        "resultado_ordem_012": {"arquivo": str(RES012), "sha256": sha(RES012)},
        "selo_corrente": {"arquivo": str(SELO), "um_version": selo["um_version"], "um_py_sha256": selo["sha256"]["um.py"]},
        "run_v411": {"arquivo": str(RUN411), "sha256": sha(RUN411)},
    },
    "o_que_nao_muda": "nenhum recibo, run ou registro da v410 é reescrito; os passos da v411 seguem o próprio plano (C19, C20, C17C esperam a ORDEM 013; C21 é do operador)",
}
blob = (json.dumps(rec, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
with OUT.open("xb") as f:
    f.write(blob)
assert OUT.read_bytes() == blob
print("ok:", OUT, "sha16", hashlib.sha256(blob).hexdigest()[:16])
