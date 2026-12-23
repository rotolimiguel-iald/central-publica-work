# -*- coding: utf-8 -*-
"""Transição ACOM da custódia v419, etapa local (claude-site-custodia, 23/12/2026): C1–C12 feitos, a rev1 da semântica revisada pela gerência c1;
espera a palavra do operador sobre o B(n) e a revisão da gerência da proposta do README. Revisão esperada lida do get; handles preservados.
Sem --aplicar: só mostra."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
PY = r"C:\Python314\python.exe"
CEN = Path(r"C:\IALD\Central de Patentes")
W = CEN / "work" / "custodia_v419_23dez"
ACOM_CLI = Path(r"C:\IALD\MEMORIA_IALD\session_memory.py")
REF = CEN / "work" / "custodia_v413_preparo_20nov" / "SESSION_REFERENCE_claude-site-custodia.json"
ATOR = "claude-site-custodia"
EVENTO = "custodia-v419-local-ate-c12-23dez"
RUN = CEN / "work" / "custodia_G1" / "runs" / "v419_20261223_125821"
F = {
    "handoff": Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\HANDOFF_v419_CUSTODIA.md"),
    "ordem": CEN / "work" / "cunhagens_13out" / "OPERADOR_23dez_daqui_a_pouco_chegara_o_handoff_da_v419_atualize_tudo_verbatim.txt",
    "relatorio_c4_c12": RUN / "RELATORIO.json",
    "log_c4_c12": W / "g1_executar_local_4.log",
    "rev1": CEN / "vault" / "originals_copy" / "um_unificado_v419" / "SEMANTICA_CUSTODIA.rev1.json",
    "revisao_c1": W / "REVISAO_C1_SEMANTICA_rev1_v419_23dez.txt",
    "c3_declaracao": CEN / "work" / "custodia_G1" / "decisoes" / "CADEIA_DE_SELO_FORA_DA_FAIXA_v419.json",
    "c3_exame": W / "exame_c3_cadeia_v419.json",
    "snapshot_log": CEN / "work" / "custodia_G1" / "runs" / "v419_20261223_123838" / "snapshot_v419.txt",
    "diff_readme": W / "DIFF_FONTES_README_v419.diff",
    "parte_readme": W / "proposta_readme" / "luz_e_lorentz.md",
    "teto_proposta": W / "proposta_readme" / "TETO_README_v3_23dez.PROPOSTA.json",
}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def acom(req):
    r = subprocess.run([PY, "-X", "utf8", str(ACOM_CLI)], input=json.dumps(req, ensure_ascii=False).encode("utf-8"), capture_output=True, timeout=300)
    d = json.loads(r.stdout.decode("utf-8"))
    if d.get("ok") is not True:
        raise SystemExit("ACOM %s falhou: %s %s" % (req["operation"], d.get("error"), str(d.get("message"))[:300]))
    return d["result"]


def main():
    for k, p in F.items():
        if not p.is_file():
            raise SystemExit("PARAR: fonte ausente %s (%s)" % (k, p))
    h = {k: sha(p) for k, p in F.items()}
    tail = F["log_c4_c12"].read_text(encoding="utf-8").strip().splitlines()
    if "rc=5" not in tail[-1]:
        raise SystemExit("PARAR: o último run local não terminou com código 5: %s" % tail[-1])
    snap = [l for l in F["snapshot_log"].read_text(encoding="utf-8").splitlines() if l.startswith("snapshot concluído:")]
    if not snap:
        raise SystemExit("PARAR: o snapshot do C5 não diz que concluiu")
    art = lambda *ks: [{"kind": "artifact", "ref": str(F[k]), "sha256": h[k]} for k in ks]
    records = [
        {"id": "v419_local_ate_c12_23dez", "kind": "fact", "statute": "REAL",
         "text": ("Custódia v419, local, 23/12/2026 (ordem do operador de 23/12, sha16 %s; handoff sha16 %s, com as quatro marcas): E01, C1, C3, C4, C5 e "
                  "C6 a C12 feitos; o último run (v419_20261223_125821) terminou com código 5, só decisões do operador. Cofre um_unificado_v419 e "
                  "tgl_kernel_v419; o parcial da primeira tentativa do C3 foi renomeado para .PARCIAL_<data>, não apagado. %s. A semântica rev1 do cofre "
                  "(sha16 %s) foi REVISADA pela gerência c1, com o motivo dela verbatim: permite a mudança deliberada do registro quantum_pillar_reuse_v386.")
                 % (h["ordem"][:16], h["handoff"][:16], snap[0].replace("snapshot concluído: ", "Snapshot do Chatgpt "), h["rev1"][:16]),
         "sources": art("ordem", "handoff", "relatorio_c4_c12", "rev1", "revisao_c1", "snapshot_log")},
        {"id": "v419_c3_cadeia_fora_da_faixa_23dez", "kind": "decision", "statute": "REAL",
         "text": ("A cadeia de selo da v419 entra no cofre com 7.529 arquivos (a v418 tinha 1.692): declaração CADEIA_DE_SELO_FORA_DA_FAIXA_v419.json "
                  "(sha16 %s), com o exame por pasta (sha16 %s). A conta dos 510 arquivos fora da lista fechou com a gerência (estados superados, "
                  "cópias do kernel e o DIFF acima de 5 MB).") % (h["c3_declaracao"][:16], h["c3_exame"][:16]),
         "sources": art("c3_declaracao", "c3_exame")},
        {"id": "v419_pendencias_23dez", "kind": "pending", "statute": "OPEN",
         "text": ("Pendente: (1) a palavra do operador sobre publicar a v419 sem o B(n), pergunta feita a ele em 23/12; sem ela, o E03 não roda; "
                  "(2) a revisão da gerência c1 da proposta do README: a seção da constante da luz e da assinatura de Lorentz, verbatim do handoff; o teto "
                  "de 96 KiB; o nome AFronteira na parte do P = nP (diff sha16 %s). Depois, o diff do README renderizado; (3) o complemento das NOTAS "
                  "da montagem no cofre, quando a gerência avisar; (4) o Zenodo (ato do operador); (5) o aviso 006 ao Codex.") % h["diff_readme"][:16],
         "sources": art("diff_readme", "parte_readme", "teto_proposta")},
    ]
    ref = str(REF)
    cur = acom({"operation": "get", "reference": ref})
    rev = cur.get("revision")
    flow0 = cur["p"]
    handles = list(flow0["handles"])
    if not handles:
        raise SystemExit("PARAR: handles vazios (não se apaga handle)")
    novo = {"id": "g1-executar-v419-local-20261223_125821",
            "cmd": "tools\\custodiar.py executar --versao v419 --sessao \"site da Central\" --ator claude-site-custodia --so C4,C6,C7,C8,C9,C10,C11,C12",
            "log": str(F["log_c4_c12"]), "recibo": str(F["relatorio_c4_c12"]), "recibo_sha256": h["relatorio_c4_c12"],
            "resultado": "código 5: C4 e C6 a C12 ok; só decisões do operador abertas", "started": "2026-12-23T12:58:21-03:00",
            "status": "returned", "no_repeat": False}
    if not any(x.get("id") == novo["id"] for x in handles):
        handles.append(novo)
    flow = {"phase": "custodia_v419_local_ate_C12",
            "next_action": ("com a palavra do operador sobre o B(n): gravar BN_DISPENSADO_v419.json, rodar o E03 ao E09 localmente, mandar à gerência o diff "
                            "do README renderizado e então executar --publicar; com o de acordo da gerência: aplicar_readme_v419.py --aplicar; filmes do Um "
                            "só com a palavra direta do operador"),
            "handles": handles}
    changes = {"records": records, "flow": flow}
    print("ACOM: revisão %s; fase atual %r; %d handles (+%d)" % (rev, flow0.get("phase"), len(handles), len(handles) - len(flow0["handles"])))
    if "--aplicar" not in sys.argv:
        print(json.dumps(records, ensure_ascii=False)[:1500])
        print("MODO SECO: nada gravado (use --aplicar)")
        return 0
    ch_p = W / "acom_etapa_local_v419_changes.json"
    ch_p.write_text(json.dumps(changes, ensure_ascii=False), encoding="utf-8")
    res = acom({"operation": "transition", "reference": ref, "expected_revision": rev, "event_id": EVENTO,
                "actor": {"id": ATOR, "kind": "agent"}, "changes_file": str(ch_p), "changes_sha256": sha(ch_p)})
    print("ACOM: revisão %s -> %s" % (rev, res.get("revision") or (res.get("receipt") or {}).get("revision")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
