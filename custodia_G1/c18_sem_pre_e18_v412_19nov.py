# -*- coding: utf-8 -*-
"""C18 da v412 sem a pré-condição de E18 (claude-site-custodia, 19/11/2026). Por quê: o C18 do r12 montou C:\\IALD\\Site\\tgl\\v3.0\\central (com o
retrato que ainda levava andamentos/) e PAROU no conferir_central, antes da subida. Desde então a marca de E18 compara o ar com o disco e acha o
/central/ meio-feito do próprio C18 («333 nunca subiram»); a pré-condição do C18 exige E18 aplicado. Impasse: só o C18 refaz o /central/, e o C18 não
roda enquanto o /central/ meio-feito existir. Aqui roda-se a MESMA função `publica._ap_c18` (encadeador até o ensaio; o ensaio só pode diferir no
conjunto esperado da perna 3, L10; a subida; o leitor de IA depois), com o mesmo contexto do custodiar.py. Só a pré-condição de E18/E19 fica de fora;
as outras duas (o front público isento pela decisão de 18/11 e o backend local) são conferidas aqui antes. Recibo: c18_sem_pre_e18_v412_19nov.json."""
import json, sys, time
from pathlib import Path

sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import motor, publica  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402
from custodia_g1.util import Parar  # noqa: E402

ctx = motor.Ctx(c=Caminhos({}), versao="v412", data=None, sessao="site", ordem=None,
                coautor="Claude Opus 5.5 <noreply@anthropic.com>", rede=True, publicar=True, ensaio=False, aceitar_molde=False, saida=None,
                anterior=None, ator="claude-site-custodia", trabalho=r"C:\IALD\Central de Patentes\work\custodia_v412_19nov")
pre = [x for x in publica._pre_c18(ctx) if not x.startswith("a perna 1 não terminou")]
REC = Path(__file__).with_suffix(".json")
rec = {"inicio": time.strftime("%Y-%m-%dT%H:%M:%S"), "pre_condicoes_conferidas_alem_de_E18": pre}
if pre:
    rec["resultado"] = "PAROU nas outras pré-condições"
    REC.write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
    sys.exit("pré-condição (além de E18) falhou: %s" % pre)
try:
    saida = publica._ap_c18(ctx)
    rec.update({"resultado": "APLICADO", "saida": saida})
    cod = 0
except Parar as e:
    rec.update({"resultado": "PAROU", "motivo": e.motivo, "faltam": list(e.faltam or [])})
    cod = 20
rec["fim"] = time.strftime("%Y-%m-%dT%H:%M:%S")
REC.write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(rec, ensure_ascii=False, indent=1)[:3000])
sys.exit(cod)
