from pathlib import Path
from collections import Counter
import hashlib, json
root=Path(__file__).resolve().parent
def read(path):
    return json.loads(path.read_bytes())
def pin(path):
    return dict(path=str(path),sha256=hashlib.sha256(path.read_bytes()).hexdigest())
official=read(root/"bateria/RESULTADO.json")
case=read(root/"RESULTADO_PROPOSTA.json")
suite_file=Path(official["battery"]["path"])
assert pin(suite_file)["sha256"]==official["battery"]["sha256"]
suite=read(suite_file)["testes"]
rows=official["result"]["testes"]
assert [t["id"] for t in rows]==[t["id"] for t in suite]
counts=Counter(t["resultado"] for t in rows)
assert counts=={"PASSA":12,"NAO_EXECUTADO":2}
skipped={t["id"] for t in rows if t["resultado"]=="NAO_EXECUTADO"}
assert skipped=={"T17_LEAN_KERNEL","T12_T13_T14_ATRATOR"}
assert official["stale_control"]["codigo"]=="PIN_CHANGED"
assert len(case["controls"])==10 and case["previous_flags"]+case["flags_checked"]==case["all_flags"]
decision=dict(regime="CANDIDATO_EM_COPIA_PARA_REVISAO_C1",bateria_oficial=dict(contagem=dict(counts),fora_da_fase="T12_T13_T14_ATRATOR",t17="NAO_EXECUTADO_SEM_RECIBO_ADMISSIVEL",controle_B22="PIN_CHANGED"),
 criterio_paralelo=dict(status="SATISFEITO_EM_COPIA",transformacoes=case["dependencies"],modulos_da_casa=case["house_files"],bandeiras_anteriores=case["previous_flags"],bandeiras_novas=case["flags_checked"],bandeiras_totais=case["all_flags"],registros=case["records"],controles=case["controls"]),
 limites=["A rodada da bateria conserva os 14 grupos e as fases oficiais. O critério R3 foi executado em paralelo como verificação documental adicional.","T17 integral continua dependente das demais guardas do gerador e verificador oficiais e de recibo admitido. A ausência de pré-selo continua registrada.","A revisão anterior verificou a R2. A R3 aguarda revisão própria."],
 decisao_c1="Deliberar sobre admissão da regra de dependências com reconstrução direta, igualdade por módulo e registro e manutenção dos controles restantes de T17. Vincular quaisquer mudanças de contrato a revisão independente e a novo ensaio integral. Tratar a recuperação do pré-selo e o evento de ativação em ato próprio.",
 evidencias=[pin(p) for p in [root/"bateria/RESULTADO.json",root/"RESULTADO_PROPOSTA.json",root/"criterio.py",root/"bateria.py",suite_file,root.parent/"T17_REVISAO/REVISAO.json",root.parent/"T17_R2/recusa.json"]])
with (root/"DECISAO_C1.json").open("x",encoding="utf-8") as out:
    json.dump(decision,out,ensure_ascii=False,indent=2)
assert read(root/"DECISAO_C1.json")==decision
print(dict(counts),case["records"],len(case["controls"]))
