"""Bind the independent opinion to final bytes and the correlated CPU trial."""
import json
from pathlib import Path
from datetime import datetime, timezone
from compose import A,D,W,NAMES,pin,sha,write

def read(p):
    return json.loads(p.read_bytes())

def bind():
    native=W/"native"
    plan=D/"PLAN.json"
    digest=pin(plan)
    tests=read(D/"TESTS.json")
    assert tests["status"]=="PASS" and tests["plan_sha256"]==digest
    author=read(native/"DELIVERY.json")
    live=read(native/"LIVE_TWO_TURNS.json")
    page=read(native/"TEST_JOB_PAGE.json")
    sources=read(native/"PLAN.json")["files"]
    assert author["status"]=="STAGING_VERIFIED_TWO_TURNS" and author["files"]==sources
    assert live["status"]=="PASS_STAGING" and live["transport_checks"]==[
        dict(stream=False,history_count=1),dict(stream=True,history_count=3)]
    for row in author["sources"]:
        assert pin(Path(row["path"]))==row["sha256"], row["path"]
    assert page["status"]=="completed" and page["id"]==live["job"]["id"]
    events=[r["data"] for r in page["events"]]
    assert events[-1]=="[DONE]" and events.count("[DONE]")==1
    choices=[c for ev in events[:-1] for c in json.loads(ev).get("choices",[])]
    answer="".join(c["delta"].get("content","") for c in choices)
    assert answer==author["stream"]["delta_text"]=="57" and choices[-1]["finish_reason"]=="stop"
    assert sha(answer.encode())==author["stream"]["text_sha256"] and author["json_answer"]=="56"
    science=read(A/"iald_nucleo_fixo.json")["selected_science_identity"]
    assert live["candidate_identity"]==science and science["release"]=="v413"
    a,b=live["json"]["evidence"],live["job"]["evidence"]
    assert a["context_id"]==b["context_id"] and a["request_id"]!=b["request_id"]
    assert a["identity"]==b["identity"]==science and a["activity"]["revision"]<b["activity"]["revision"]
    rows=read(plan)["files"]
    assert len(rows)==6 and set(sources)==NAMES=={Path(r["path"]).name for r in rows}
    assert {p.name for p in (D/"files").iterdir()}==NAMES
    for r in rows:
        dest,src=Path(r["path"]),Path(r["source"])
        assert src==D/"files"/dest.name and dest.parent==A
        pins=sources[src.name]
        assert pin(native/"staged"/src.name)==pins["staged_sha256"]
        assert pin(dest)==r["before"]==pins["baseline_sha256"]
        assert pin(src)==r["after"]==tests["sources"][src.name]
        expected=author["merged_server_sha256"] if src.name=="iald_web_server.py" else pins["staged_sha256"]
        assert r["after"]==expected
    assert pin(W/"selector/selector.patch")==live["composed_selector_sha256"]
    evidence=[D/"TESTS.json",D/"test_runtime.py",D/"probe_client.cjs",D/"client.py",D/"compose.py",
              native/"DELIVERY.json",native/"PLAN.json",native/"LIVE_TWO_TURNS.json",
              native/"TEST_JOB_PAGE.json",native/"CONTRACT_TEST.json",W/"selector/selector.patch"]
    result=dict(status="PASS",actor="codex-revisor-seletor",time_utc=datetime.now(timezone.utc).isoformat(),
        plan_sha256=digest,file_count=len(rows),scope="Revisão independente da R2 de Leibniz e verificação do hunk do seletor desta sessão. Staging.",
        selector=tests["role_matrix"],options=tests["options"],consent=tests["consent"],
        privacy="JSON e envelope compactado percorrem autenticação e validação de conta. A guarda local devolveu 409 para conversa privada persistente e pedido de escritório do titular antes de criar job ou atividade. Ausência de aceite OpenAI, bloqueio da moderação e indisponibilidade com política bloquear impediram a geração. No ensaio da moderação, o adaptador recebeu apenas perfil e texto da conversa sintética. A geração da R2 é local, e a moderação configurada pode transmitir esses textos à OpenAI com aceite próprio.",
        stream="stop e length válidos. Oito situações de encerramento e cancelamento estão discriminadas no TESTS.json. EOF após texto parcial produziu apenas retirada no armazenamento do job, estado failed e zero reenvios. O leitor saneia campos do upstream. Um stream vazio agora falha.",
        mobile=tests["client"],entry="JS extraído do APK e comparado com www/public do commit iOS. Executados montagem do SYSTEM/perfil, recorte real preservando 420 mensagens com a política nativa, corpo qwen3/fast/4096, geração de request_id e envio por /api/chat-jobs nos dois formatos. O servidor fixa PUB011 e limita a saída a 256.",
        cpu=dict(evidence="Recibos e eventos do ensaio de Leibniz conferidos nesta revisão.",answers=["56",answer],
                 input_tokens=[a["input_tokens"],b["input_tokens"]],stream_text_deltas=author["stream"]["nonempty_deltas"],
                 stream_terminal=events[-1],same_context=True,science_manifest_sha256=science["manifest_sha256"]),
        source_changes="iald_r2_chat.py foi revisado durante a auditoria. Nova vista de atividade e validação de conteúdo e término de stream. A composição final preserva os bytes do hunk e coincide nos seis hashes com a composição exercitada.",
        limits=["Resolução Apple por vínculo sintético e bearer assinado de teste. Sem teste físico, login Apple remoto ou extração de IPA.",
                "A disponibilidade dos oito outros motores foi simulada para a matriz. Nenhum provedor remoto foi invocado na revisão.",
                "Os dois turnos de Leibniz usaram conta sintética, CPU local e reserva de 32 tokens. As fixtures independentes conferiram o trajeto do cliente distribuído com reserva efetiva de 256, sem medir geração real nesse trajeto.",
                "Ciência recuperada parcialmente. Respostas e histórico continuam sujeitos à admissão de cada turno na janela de 4096."],
        evidence=[dict(path=str(p),sha256=pin(p)) for p in evidence])
    assert pin(plan)==digest and not (D/"REVIEW.json").exists()
    write(D/"REVIEW.json",(json.dumps(result,ensure_ascii=False,indent=2)+"\n").encode())
    print(json.dumps({k:read(D/"REVIEW.json")[k] for k in ("status","plan_sha256","file_count")}))

if __name__=="__main__":
    bind()

