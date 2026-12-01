"""Gather the measured release state into one delivery for the operator."""
from pathlib import Path
import mission as m


def main():
    m.check("deploy")
    runtime = m.W / "runtime"
    live = m.read(runtime / "LIVE_VERIFIED.json")
    science = m.read(m.W / "INSTALLED_VERIFICATION.json")
    queue = m.read(m.W / "review/QUEUE_ACTIVE.json")
    src = m.read(m.W / "review/QUEUE_RECONSTRUCTION.json")
    assert live["status"] == science["status"] == queue["status"] == "PASS"
    assert live["science"] == science["identity"]
    assert queue["generation"] == src["generation"]
    report = m.W / "ROTEIRO_GPU.md"
    files = [m.W / name for name in ("ORIGINAL.txt","deployment.json","INSTALLED_VERIFICATION.json",
             "LIVE_BACKEND.json","review/PARECER_PACKAGE.json","review/QUEUE_ACTIVE.json",
             "review/QUEUE_RECONSTRUCTION.json","review/GPU_REVIEW.json","ROTEIRO_GPU.md",
             "runtime/PLAN.json","runtime/REVIEW.json","runtime/INSTALLED.json",
             "runtime/RESTART.json","runtime/LIVE_VERIFIED.json","runtime/TESTS.json",
             "native/CONTRACT_TEST.json","native/LIVE_TWO_TURNS.json")]
    files.append(m.W.parent / "iald_v412_20261119/bench/PINO_RECIBOS_B21_v413.json")
    result = dict(status="INSTALLED_VERIFIED", identity=science["identity"],
                  scientific_files=science["files"], documents=len(science["documents_recovered"]),
                  units=science["units"], queue=dict(generation=queue["generation"],
                  documents=src["complete_documents"], passages=src["chunks_verified"]),
                  bench=live["bench"], bench_probe=live["bench_probe"], native_r2=live["r2_model"], runtime_files=live["runtime_files_verified"],
                  holder_selection=live["owner_selection"], manual_owner_only=live["manual_owner_only"],
                  gpu_plan=m.evidence(report), sources=[m.evidence(p) for p in files],
                  availability=dict(web="Servidor do chat com ciência v413 e seletor por conta.",
                  ios="Backend compartilhado e menu dinâmico das builds existentes, sem distribuição nova.",
                  android="Backend compartilhado e menu dinâmico das builds existentes, sem distribuição nova."),
                  limits=["A R2 usa recuperação parcial na janela textual de 4096 tokens.",
                          "Teste OpenAI gratuito de contexto longo recusado nas duas versões, v412 e v413.",
                          "Sem validação física nesta entrega. O ensaio de desempenho da GPU aguarda decisão."])
    delivery = m.W / "FINAL_DELIVERY.json"
    m.write_new(delivery,result)
    submitted = m.submit("deploy", [delivery, runtime / "LIVE_VERIFIED.json", m.W / "review/QUEUE_ACTIVE.json"])
    m.write_new(m.W / "DEPLOY_SUBMISSION.json", submitted)
    print(result["status"], submitted["receipt"]["revision"])


if __name__ == "__main__":
    main()
