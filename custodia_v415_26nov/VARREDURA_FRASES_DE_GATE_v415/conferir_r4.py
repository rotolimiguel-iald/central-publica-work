# -*- coding: utf-8 -*-
import json, re, sys
from pathlib import Path
sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import gate_movido, util
FR = util.ascii_sem_acento(gate_movido.FRASES["pt"][1])
CEN = Path(r"C:\IALD\Central de Patentes")
R = CEN / "fronteira_tgl" / "results"
def walk(o, path=""):
    if isinstance(o, dict):
        for k, v in o.items():
            yield from walk(v, path + "/" + str(k))
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from walk(v, path + "[%d]" % i)
    else:
        yield path, o
velho = dict(walk(json.loads((R / "fronteira_2026-11-26T19-39-03.json").read_text(encoding="utf-8"))))
novo_d = json.loads((R / "fronteira_2026-11-26T20-29-27.json").read_text(encoding="utf-8"))
gemeo = json.loads((R / "fronteira_2026-11-26T20-28-45.json").read_text(encoding="utf-8"))
novo = dict(walk(novo_d))
falhas = []
mud = sorted(k for k in novo if k in velho and novo[k] != velho[k])
print("caminhos mudados (19-39-03 -> 20-29-27):", len(mud), "| novos:", [k for k in novo if k not in velho], "| sumidos:", [k for k in velho if k not in novo])
for k in mud:
    print("   ", k, "|", str(velho[k])[:90], "=>", str(novo[k])[:200])
esperado = {
    "/the_station/arco_v358_v368/d1_camb_v3_real_v366/leitura": "TENSAO no limiar, nao falsificacao; cosmologia jamais vira prova matematica; este rito nao move o gate",
    "/the_station/revisao_geral_v357/registro_de_vereditos_no_artigo/esperado": ">= 242 (v357); os 242 nomes da v357 presentes no registro, conferidos pela pedra arco_v358_v368 (os que mudaram de valor ficam em mudados_desde_v357, no arco)",
    "/the_station/custodia_v415/nao_se_afirma[3]": "qualquer veredito fisico (physical_verdict_allowed=False); esta pedra nao move o gate: " + FR,
}
for k, v in esperado.items():
    ok = novo.get(k) == v
    print("JSON", "ok " if ok else "FALHA", k)
    if not ok:
        falhas.append(k)
permitidos = set(esperado) | {"/result_hash", "/timestamp_utc"}
fora = [k for k in mud if k not in permitidos and not re.search(r"(timestamp|result_hash|segundos|elapsed)", k)]
print("mudanças fora das previstas:", fora)
falhas += fora
# o gêmeo igual ao novo, salvo carimbo e hash
g = dict(walk(gemeo)); dif = [k for k in novo if g.get(k) != novo[k] and not re.search(r"(timestamp|result_hash)", k)]
print("gêmeo 20-28-45 igual (salvo carimbo e hash):", not dif, dif[:5])
falhas += dif
fal = lambda d: sorted(k for k, v in walk(d) if v is False and re.search(r"(pass|passou|ok|all_verified|aprovad)", k.split("/")[-1], re.I))
print("falsos (pass/ok):", fal(novo_d))
# o stdout
W = CEN / "work" / "custodia_v415_26nov"
for nome in ("runner_v415_r1.txt", "runner_v415_r2.txt"):
    t = (W / nome).read_text(encoding="utf-8", errors="replace")
    checks = {
        "R4-3": "gate lido = pino do mesmo selo (autocomparacao)=True; esta pedra nao move o gate: o gate do selo esta no degrau da prova final, com os quatro degraus ao lado; validade, nao creditacao; CRUZADO com o CUSTODY_MANIFEST=",
        "R4-4": "NOT_FALSIFIED != CONFIRMED; does_not_gate_core; esta pedra nao move o gate: o gate do selo esta no degrau da prova final, com os quatro degraus ao lado (SEAL_UNMOVED); NAO e QG confirmada.",
        "R4-5": "GATE: o texto MUDOU e " + FR + " (a raiz v134 e prefixo EXATO dos quatro degraus ao lado =True; do gate lido =False).",
        "R4-6": "REGUA (v198): na v198 o gate nao se moveu, passou a DECLARAR O PROPRIO ALCANCE (o teste da natureza foi completado DENTRO do bulk local, NA SENSIBILIDADE DISPONIVEL; dado mais sensivel PODE REVISAR); hoje " + FR + ". NOT_FALSIFIED != CONFIRMED;",
    }
    for r, frase in checks.items():
        ok = t.count(frase) == 1
        print("STDOUT", nome, r, "ok " if ok else "FALHA (%d)" % t.count(frase))
        if not ok:
            falhas.append(nome + ":" + r)
    for velha in ("gate INALTERADO=True; CRUZADO", "o gate NAO se moveu -- a raiz v134 segue prefixo EXATO", "REGUA (v198): o gate NAO se moveu"):
        if velha in t:
            print("STDOUT", nome, "FRASE VELHA AINDA:", velha); falhas.append(nome + ":velha")
# o render
rd = json.loads((CEN / "fronteira_tgl" / "render3d.json").read_text(encoding="utf-8"))
nos = {n.get("id"): n for n in rd.get("nodes", [])}
qg = nos["qg_gate"]["desc"]; ic = nos["internal_closure"]["desc"]
verd = "TGL_QG_FINAL_PROOF__BY_NATURE_AND_COMPUTATION_WITH_THE_READER__VALIDITY_NOT_CREDITATION"
e7 = verd + ": " + FR + ". Ao lado, sem mudanca, os QUATRO degraus legitimos, que a maquina escala SOZINHA, fail-closed: As 6 flags formais (a cunhagem v132)"
ea = "descricao PROVADA da natureza. OS QUATRO DEGRAUS NAO MUDAM (seguem FORMALLY_CLOSED__NATURE_TEST_COMPLETED; teste unilateral, nao-falsificado != confirmado); o gate do selo esta no degrau da prova final, ao lado; validade, nao creditacao. FICA FORA, nomeado: "
print("RENDER qg_gate:", "ok " if qg.startswith(e7) else "FALHA", "| internal_closure:", "ok " if ea in ic else "FALHA", "| 'O GATE NAO MUDA' no render:", json.dumps(rd, ensure_ascii=False).count("O GATE NAO MUDA"))
if not qg.startswith(e7):
    falhas.append("render qg_gate"); print("   qg:", qg[:400])
if ea not in ic:
    falhas.append("render internal_closure"); print("   ic:", ic[:600])
print("FALHAS:", falhas or "nenhuma")
sys.exit(1 if falhas else 0)
