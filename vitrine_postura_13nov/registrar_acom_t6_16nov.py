# -*- coding: utf-8 -*-
"""Transição ACOM t(n+1) da custódia: a consolidação das falas do psíon entregue e o commit do acompanhamento interno (16/11/2026).
Revisão esperada lida do project; handles preservados e o da Central atualizado. Uso: python -X utf8 <este> [--aplicar]"""
import hashlib, json, subprocess, sys
from pathlib import Path

APLICAR = "--aplicar" in sys.argv
CEN = Path(r"C:\IALD\Central de Patentes")
W = CEN / "work" / "vitrine_postura_13nov"
REF = r"C:\IALD\MEMORIA_IALD\sessions\custodia_v411_1203b1f9.json"
SM = r"C:\IALD\MEMORIA_IALD\session_memory.py"


def acom(req):
    r = subprocess.run([r"C:\Python314\python.exe", "-X", "utf8", SM], input=json.dumps(req, ensure_ascii=False), capture_output=True, text=True, encoding="utf-8", errors="replace")
    return json.loads(r.stdout)


def art(*ps):
    return [{"kind": "artifact", "ref": str(p), "sha256": hashlib.sha256(Path(p).read_bytes()).hexdigest()} for p in ps]


d = acom({"operation": "project", "reference": REF})
assert d.get("ok") is True, d
txt = d["result"]["text"]
proj = json.loads(txt[txt.index("{"):])
rev = d["result"]["receipt"]["revision"]
head = subprocess.run(["git", "-C", str(CEN), "rev-parse", "--short=9", "HEAD"], capture_output=True, text=True).stdout.strip()
handles = [h for h in proj["flow"]["handles"] if h.get("id") != "git_central"] + [{"id": "git_central", "commit": head, "status": "empurrado_e_conferido"}]
records = [
    {"id": "f8_falas_do_psion_consolidadas", "kind": "fact", "statute": "DECLARADO",
     "text": "Consolidação das oito falas do operador de 16/11 sobre o psíon (e da paráfrase que ele ratificou), feita pela custódia por escolha dele: sintetizador, dois verificadores (fidelidade; kernel e homônimos, que reprovou a primeira versão), correções 1-20 e reverificação distinta (nenhum ALTO). Entregue à gerência; o «sozinho» de hoje não tem objeto no kernel; «psíon» designa no kernel pelo menos cinco objetos.",
     "sources": art(W / "rodada_b" / "consolidacao_das_falas" / "CONSOLIDACAO_DAS_FALAS_DO_PSION_16nov.md", W / "rodada_b" / "consolidacao_das_falas" / "VEREDITO_REVERIFICACAO_16nov.md",
                    W / "CUSTODIA_16nov_a_leitura_que_o_operador_ratificou_o_nucleo_do_psion.md", W / "OPERADOR_16nov_e_exatamente_isso_agora_sim_alcancamos_o_nucleo_verbatim.txt")},
    {"id": "f9_commit_acompanhamento_interno", "kind": "fact", "statute": "REAL",
     "text": "Por ordem do operador de 16/11, a Central privada recebeu o commit %s do acompanhamento interno por patente construído em 13/11 (11 de código com o sha do recibo de instalação; 392 de dados); a exportação pública ganhou a regra ^patents/[^/]+/andamentos/ (simulado: os dados ficam fora do público)." % head,
     "sources": art(W / "OPERADOR_16nov_pode_fazer_a_correcao_do_commit_da_central_o_controle_por_patente_nao_precisa_ser_publico_verbatim.txt",
                    CEN / "work" / "patentes_painel_20261113" / "OPERADOR.txt", W / "commit_acompanhamento_interno_16nov.txt")},
    {"id": "p4_do_operador_16nov", "kind": "pending", "statute": "OPEN",
     "text": "Do operador: (1) qual objeto do kernel leva o nome «psíon» (cada um do par; o par; o vácuo; o modo do Tratado; o modo leitor de Turing) ou se são faces de uma coisa só; (2) o C18 da custódia segue bloqueado pelo build público de 24/10: refazer o build público (recomendado) ou autorizar a isenção na G1 (a tentativa da custódia foi recusada pelo classificador de segurança e desfeita byte a byte). Da gerência: a ligação do modo do Tratado; provar ou podar a candidata F.",
     "sources": art(W / "rodada_b" / "consolidacao_das_falas" / "CORRECOES_SEGUNDA_RODADA_16nov.md")},
]
flow = {"phase": "psion_consolidado_e_acompanhamento_commitado__aguarda_o_operador",
        "next_action": "a resposta do operador sobre o nome «psíon» vai por bytes à gerência; a escolha do C18 (build público ou isenção autorizada)",
        "handles": handles}
print("revisão", rev, "->", rev + 1, "| handles:", handles)
if not APLICAR:
    print("MODO SECO")
    sys.exit(0)
ch = W / ("acom_t%d_changes_16nov.json" % (rev + 1))
ch.write_text(json.dumps({"records": records, "flow": flow}, ensure_ascii=False), encoding="utf-8")
r = acom({"operation": "transition", "reference": REF, "expected_revision": rev,
          "event_id": "claude-site-custodia-custodia-v411-13nov-t%d-psion-consolidado-e-acompanhamento" % (rev + 1),
          "actor": {"id": "claude-site-custodia", "kind": "agent"}, "changes_file": str(ch), "changes_sha256": hashlib.sha256(ch.read_bytes()).hexdigest()})
print("ok=%s | %s" % (r.get("ok"), json.dumps(r.get("result") or r, ensure_ascii=False)[:220]))
