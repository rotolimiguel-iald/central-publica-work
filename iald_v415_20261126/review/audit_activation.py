"""Revisão estática do acionador e teste isolado da guarda R2. Sem conexão ou deploy."""
from pathlib import Path
from types import SimpleNamespace
import ast
from audit_custody import ACTOR, REVIEW, m, require


def audit():
    wrapper = m.W / "activate_reviewed.py"
    updater = m.R / "canonical_releases/v410_608b7108977e/continuous_update"
    config = m.read(updater / "config.json")
    transaction = Path(config["tools"]["deploy"]["path"])
    maintenance = Path(config["maintenance"]["path"])
    require(m.sha(transaction) == config["tools"]["deploy"]["sha256"] and
            m.sha(maintenance) == config["maintenance"]["sha256"], "Implementação da transação")
    main, = [n for n in ast.parse(wrapper.read_bytes()).body if isinstance(n, ast.FunctionDef) and n.name == "main"]
    calls = sorted((node.lineno, ast.unparse(node.func)) for node in ast.walk(main) if isinstance(node, ast.Call))
    order = ["m.check","adapter.verify_package","adapter.review","adapter.authorize","adapter.active","adapter.quiet",
             "adapter.deploy","adapter.reconcile"]
    positions = [next(line for line, name in calls if name == key) for key in order]
    require(positions == sorted(positions), "Ordem de preflight, troca e reconciliação")
    r2 = m.R / "iald_r2_chat.py"
    nodes = [node for node in ast.parse(r2.read_bytes()).body if isinstance(node,(ast.ClassDef,ast.FunctionDef))
             and node.name in {"science_context","Refusal"}]
    ns = {"PINS": m.read(m.R / "iald_r2_pins.json")}
    exec(compile(ast.Module(body=nodes, type_ignores=[]),str(r2),"exec"), ns)
    ident = m.read(REVIEW / "PUBLIC_SOURCE_REVIEW.json")["identity"]
    try:
        ns["science_context"](SimpleNamespace(check=lambda:ident), [{"role":"user","content":"versão"}], "")
    except ns["Refusal"] as exc:
        require(exc.status == 503, "Código da recusa R2")
        refused = {"status":exc.status,"message":str(exc)}
    else:
        raise ValueError("A guarda mudou; rever o comportamento no caminho normal.")
    return dict(reviewer=ACTOR, wrapper=m.evidence(wrapper), updater=m.evidence(transaction), maintenance=m.evidence(maintenance),
                adapter=m.evidence(updater / "continuous_update_adapter.py"),
                runtime_guard=m.evidence(r2), r2_pins=m.evidence(m.R/"iald_r2_pins.json"), r2=refused,
                wrapper_order=dict(zip(order,positions)), method="Leitura estática da ativação. Guarda science_context original, isolada com identidade real do candidato.",
                assessment="O wrapper faz preflight do lease deploy, verifica a custódia, revisão e autorização, baseline e ociosidade. A transação repete revisão, autorização, CAS e plano na janela congelada. Copia os destinos imutáveis antes do único ponteiro mutável. A conferência dos hashes e o loader antecedem a retomada do supervisor.",
                constraints=["Executar com verificações Python habilitadas: o wrapper usa assert para verificações da custódia, baseline e reconciliação. A transação usa guardas explícitas para o aceite, CAS e destinos.",
                             "Uma falha enquanto o ponteiro está sob manutenção permite restaurar os bytes anteriores se o ponteiro ainda corresponder ao valor instalado. Arquivos imutáveis já copiados podem permanecer.",
                             "Timeout de await_restart ou falha do loader após liberar o supervisor pode deixar INSTALLED e ponteiro novo. Reconciliar o diário e os hashes antes de outra ação.",
                             "O certificado do modelo local v4 não cobre o ensaio privado R2 PUB011. No código examinado a guarda de release/manifesto recusa a v415 antes da inferência.",
                             "O campo canonical_at_delivery do SAT é histórico da política entregue. Uma consulta B22 de contratos correntes sozinha não exercita a rota SAT."],
                scope="A execução da ativação, saúde do processo e hashes instalados serão verificáveis na revisão posterior.")


if __name__ == "__main__":
    r = audit()
    m.write_new(REVIEW / "ACTIVATION_AND_RUNTIME_REVIEW.json",r)
    print(r["r2"], r["wrapper_order"])
