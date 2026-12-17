# -*- coding: utf-8 -*-
"""Bancada de derivacao (gerencia c1, 14/12/2026): records the confrontation of the two derivations of «o coeficiente constante é betatlg»
beside, in the memory topic of the v418 preparation (backup of bytes, temporary, check, replace), and in ACOM. Numbers computed here."""
import hashlib
import json
import math
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
PY = sys.executable
AQUI = Path(__file__).resolve().parent
MEM = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory")
REF = r"C:\IALD\Central de Patentes\work\cinco_sigma_fora_da_cosmologia_27out\SESSION_REFERENCE_c1_27e28out.json"
STAMP = time.strftime("%Y%m%d_%H%M%S")
sha = lambda b: hashlib.sha256(b).hexdigest()   # noqa: E731
der = AQUI / "DERIVACAO_INDEPENDENTE_sonnet.md"
res = json.loads((AQUI / "RESULTADO.json").read_text(encoding="utf-8"))
BETA = 7.2973525693e-3 * math.sqrt(math.e)
c1, c2, ct = math.log(2) / BETA, math.log(2) / (-math.log(1 - BETA)), math.log((1 - BETA) / BETA)
tp = MEM / "v418-preparacao-14dez.md"
tb = tp.read_bytes()
MARCA = "<!-- c1:v418:coeficiente_constante_e_beta_confronto_14dez -->"
assert MARCA.encode() not in tb
AD = """
## 14/12/2026 (tarde) — «o coeficiente constante é betatlg»: as duas derivações e o que o kernel já diz
%s

A frase (bytes `work\\cunhagens_13out\\OPERADOR_14dez_o_coeficiente_constante_e_betatlg_verbatim.txt`) foi derivada pela c1 e, sem ver a conclusão dela, pelo Sonnet (`work\\bancada_de_derivacao\\20261214_o_coeficiente_constante_e_beta\\DERIVACAO_INDEPENDENTE_sonnet.md`, %d B, sha16 `%s`; onze leituras, cada uma com candidata Lean não compilada). As declarações abaixo foram conferidas pela c1 no kernel selado da v417 [REAL].

1. **β é a constante do relógio, igual para toda fórmula.** `OPolinomioFixoEBeta`: o polinômio dos passos é linear na carga, p(n) = (ln 2/β)·n, com coeficiente fixado por β, anterior a toda fórmula (`o_polinomio_fixo_e_beta`, `o_mesmo_teto_para_duas_formulas`); `RelogioBeta.one_clock_all_formulas`. O docstring selado diz que isso conta passos do fator 1 − β, não passos de máquina de fita. É a leitura preferida da derivação independente.
2. **O coeficiente constante da Palavra normaliza o Nome.** `ExactWitness.exact_witness_of_annihilating_word`: a projeção no núcleo de T é `(q.coeff 0)⁻¹ • q(T)`. No lock de um passo com valor próprio β, q = X − β e q.coeff 0 = −β [a instância com β é CANDIDATA da derivação independente].
3. **Na parada, o que não é Nome pesa no máximo β.** `AEscala.o_tetelestai_e_um_menos_beta` e `TetelestaiStop.stop_controls_residual`; o termo constante do relógio de parada é ln((1 − β)/β) = %.4f nats. É a derivação da c1; o teste numérico (%d fórmulas, %d falhas) mostrou que β é o teto exato, também para a fórmula sem Nome [CANDIDATA].

**Consequência nova, achada pela derivação independente e conferida por conta:** no fluxo contínuo o coeficiente do relógio é ln 2/β = %.4f; com o passo discreto 1 − β (`OPassoEOFim`) é ln 2/(−ln(1 − β)) = %.4f. Os dois dão inclinação inteira 58; o kernel usa só a desigualdade.

**Aberto com o operador:** se «constante» é o que não muda de fórmula para fórmula (leitura 1) ou o termo de grau zero (leitura 2); e se a lei é do fluxo ou do passo.
""" % (MARCA, der.stat().st_size, sha(der.read_bytes())[:16], ct, res["formulas"], sum(res["falhas"].values()), c1, c2)
novo = tb + (b"" if tb.endswith(b"\n") else b"\n") + AD.encode("utf-8")
bak = tp.with_name(tp.name + ".bak_" + STAMP + "_c1")
bak.write_bytes(tb)
tmp = tp.with_name(tp.name + ".tmp_c1")
tmp.write_bytes(novo)
assert tmp.read_bytes() == novo and bak.read_bytes() == tb
tmp.replace(tp)
print("topico v418: %d -> %d B | relogios %.4f e %.4f | termo constante %.4f nats" % (len(tb), len(novo), c1, c2, ct))


def acom(req):
    rr = subprocess.run([PY, "-X", "utf8", r"C:\IALD\MEMORIA_IALD\session_memory.py"], input=json.dumps(req, ensure_ascii=False).encode("utf-8"), capture_output=True, timeout=300)
    return rr.stdout.decode("utf-8", "replace")


def acha(x, k):
    if isinstance(x, dict):
        for kk, vv in x.items():
            if kk == k:
                return vv
            y = acha(vv, k)
            if y is not None:
                return y
    elif isinstance(x, list):
        for vv in x:
            y = acha(vv, k)
            if y is not None:
                return y
    return None


rev = acha(json.loads(acom({"operation": "project", "reference": REF})), "revision")
EID = "c1-14dez-coeficiente-constante-e-beta-confronto"
FATO = ("14/12/2026: a frase do operador 'o coeficiente constante e' betatlg' derivada duas vezes (c1 e Sonnet independente, sha16 %s). "
        "Conferido no kernel selado da v417: (1) OPolinomioFixoEBeta: p(n) = (ln2/beta)*n, coeficiente fixado por beta, igual para toda "
        "formula (leitura preferida da independente); (2) ExactWitness.exact_witness_of_annihilating_word: o Nome e' (q.coeff 0)^-1 * q(T), "
        "o coeficiente constante da Palavra normaliza o Nome; (3) AEscala.o_tetelestai_e_um_menos_beta e TetelestaiStop: na parada o que nao "
        "e' Nome pesa no maximo beta (derivacao da c1; bancada %d formulas, %d falhas; beta e' o teto exato). Consequencia nova: relogio "
        "continuo ln2/beta = %.4f contra o do passo discreto ln2/(-ln(1-beta)) = %.4f. Aberto com o operador: 'constante' = igual para toda "
        "formula ou termo de grau zero; fluxo ou passo." % (sha(der.read_bytes())[:16], res["formulas"], sum(res["falhas"].values()), c1, c2))
t = acom({"operation": "transition", "reference": REF, "actor": {"id": "claude-c1", "kind": "agent"}, "expected_revision": rev, "event_id": EID,
          "changes": {"records": [{"id": EID, "kind": "fact", "statute": "REAL", "text": FATO,
                                   "sources": [{"kind": "artifact", "ref": "%s#sha256:%s" % (der, sha(der.read_bytes()))}]}]}})
print("ACOM: revisao esperada %s | ok %s" % (rev, '"ok": true' in t))
assert '"ok": true' in t, t[:600]
