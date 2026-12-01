"""Register an independently accepted release in the existing route and activity records."""
from pathlib import Path
import json
import subprocess
import mission as m


def invoke(script, *args):
    result = subprocess.run([m.PY, "-B", "-X", "utf8", str(script), *map(str,args)],
                            capture_output=True, encoding="utf8")
    if result.returncode:
        raise RuntimeError(result.stderr[-500:] or result.stdout[-500:])
    return result.stdout.strip()


def main():
    delivery = m.W / "FINAL_DELIVERY.json"
    d = m.read(delivery)
    assert d["status"] == "INSTALLED_VERIFIED"
    mission = m.project()["projection"]
    assert not mission["active"] and not mission["hold"]
    assert {r["id"] for r in mission["settled"] if r["status"]=="satisfied"} >= {"deploy","gpu","package"}
    e = m.evidence(delivery)
    route = dict(tipo="ROTA",rota_id="app.release.v413",dominio="INFRA_APP_IALD",
        titulo="App e JEV v413, opção manual R2 e roteiro da RTX 5090",
        pergunta="A ciência v413 e a nativa PUB011 estão disponíveis no chat do titular?",
        dados=["Selo e custódia v413", "Matriz de contas e catálogo do chat"],
        metodo="Verificação de hashes, revisão independente, ativação com ociosidade e teste de dois turnos.",
        resultado="1.985 destinos de ciência, 39.032 trechos na fila e 9 opções para o titular. JEV é o padrão.",
        veredito="ATIVOS_VERIFICADOS",estatuto="REAL",status="EXAMINADA_COM_DEFEITO",
        olhou_dados=False,defeito="Permanece o limite de janela da rota gratuita OpenAI para o pedido longo testado.",
        nao_refazer="Reusar os ponteiros instalados e as verificações desta entrega.",
        proximo_passo="Operador decide se executa o ensaio A/B isolado da RTX 5090.",
        onde=str(m.W),artefatos=[str(delivery), str(m.W/"ROTEIRO_GPU.md")],refs=[],
        nota="R2 textual em CPU. Teste em fixture autenticado com o serviço local real. Ganho na GPU em aberto.")
    path = m.W / "ROUTE.json"
    m.write_new(path,route)
    if not (m.W/"ROUTE_RECEIPT.json").exists():
        output=invoke(Path("C:/IALD/MAPA_DE_ROTAS/rotas.py"),"registrar",path,"--quem",m.ACTOR)
        m.write_new(m.W/"ROUTE_RECEIPT.json",{"route":m.evidence(path),"output":output})
    if not (m.W/"FINAL_ACTIVITY.json").exists():
        revision=m.project()["receipt"]["revision"]
        changes=dict(records=[dict(id="release-v413-finished",kind="fact",statute="REAL",
            text="v413, R2 manual e seletor do titular em produção. Roteiro da GPU pronto para decisão.",
            sources=[dict(kind="artifact",ref=e["path"],sha256=e["sha256"])])],
            flow=dict(phase="entregue", next_action="Decisão do operador sobre o ensaio GPU."))
        r=m.call(dict(operation="transition",reference=str(m.REF),actor=dict(id=m.ACTOR,kind="agent"),
                      expected_revision=revision,event_id="v413-runtime-delivered",changes=changes),False)
        m.write_new(m.W/"FINAL_ACTIVITY.json",r)
    if not (m.W/"BOARD_DELIVERY.json").exists():
        out=invoke(Path("C:/IALD/PROGRAMA_IALD/iald.py"),"avancar",m.UNIT,"--quem",m.ACTOR,
                   "--status","ENTREGUE","--evidencia",delivery)
        m.write_new(m.W/"BOARD_DELIVERY.json",{"output":out,"delivery":e})
    v=m.call(dict(operation="verify",reference=str(m.REF)),False)
    m.write_new(m.W/"FINAL_MEMORY_VERIFY.json",v)
    print("App, fila, roteiro e registros de entrega conferidos")


if __name__=="__main__":
    main()
