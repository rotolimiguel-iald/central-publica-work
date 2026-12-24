# -*- coding: utf-8 -*-
r"""Transição ACOM (claude-site-custodia, 24/12/2026, manhã): a ordem do operador para a custódia da v420, a decisão do B(n) da v420
que dela decorre, a espera das quatro marcas da v420 no Nós e as pendências da v420. Ao lado de v419_pendencias_23dez_r6 e de
g1_remendo_c19_r3_codigo_do_medir_23dez. Hashes lidos dos arquivos; revisão esperada lida do get; handles preservados. Sem --aplicar: só mostra."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
PY = r"C:\Python314\python.exe"
CEN = Path(r"C:\IALD\Central de Patentes")
W = CEN / "work" / "custodia_v420_24dez"
ACOM_CLI = Path(r"C:\IALD\MEMORIA_IALD\session_memory.py")
REF = CEN / "work" / "custodia_v413_preparo_20nov" / "SESSION_REFERENCE_claude-site-custodia.json"
ATOR = "claude-site-custodia"
EVENTO = "custodia-v420-ordem-bn-dispensado-espera-24dez"
F = {
    "ordem": CEN / "work" / "cunhagens_13out" / ("OPERADOR_24dez_logo_logo_chegara_a_versao_completa_420_publique_tudo_atualize_tudo_"
                                                  "depois_eu_mando_o_zenodo_e_a_bancada_e_o_app_ficam_com_o_chatgpt_codex_verbatim.txt"),
    "bn": CEN / "work" / "custodia_G1" / "decisoes" / "BN_DISPENSADO_v420.json",
    "gravador": W / "gravar_ordem_e_decisao_v420.py",
    "achar_fala": W / "achar_fala_v420.py",
    "espera": W / "esperar_marcas_v420.py",
    "quadro": CEN / "tools" / "custodia_g1" / "quadro.py",
    "msg_commit": W / "MENSAGEM_COMMIT_FERRAMENTAS_C19_v420.txt",
    "commit_script": W / "commit_ferramentas_c19_v420.py",
    "diff_r3": CEN / "work" / "custodia_v419_23dez" / "DIFF_C19_TORRE_JEV_quadro_py_r3.patch",
}
LOG_ESPERA = W / "esperar_marcas_v420.log"


def git(*a):
    r = subprocess.run(["git", *a], cwd=str(CEN), capture_output=True)
    if r.returncode != 0:
        raise SystemExit("PARAR: git %s falhou: %s" % (" ".join(a), r.stderr.decode("utf-8", "replace")[:300]))
    return r.stdout.decode("utf-8").strip()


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
    n = {k: p.stat().st_size for k, p in F.items()}
    bn = json.loads(F["bn"].read_text(encoding="utf-8"))
    fala = F["ordem"].read_bytes().decode("utf-8")
    if bn.get("versao") != "v420" or bn.get("ordem_sha256") != h["ordem"]:
        raise SystemExit("PARAR: a decisão do B(n) não confere com a ordem")
    if h["quadro"][:16] != "bf8fe40ac9cf1c5f":
        raise SystemExit("PARAR: o quadro.py não é o do r3 do remendo do C19")
    if not LOG_ESPERA.is_file() or not LOG_ESPERA.read_text(encoding="utf-8").strip():
        raise SystemExit("PARAR: a espera das marcas ainda não escreveu a primeira linha")
    primeira = LOG_ESPERA.read_text(encoding="utf-8").splitlines()[0]
    commit = git("log", "-1", "--format=%H", "--", "tools/custodia_g1/quadro.py")
    remoto = git("ls-remote", "origin", "refs/heads/main").split()[0]
    no_commit = git("rev-parse", "%s:tools/custodia_g1/quadro.py" % commit)
    if no_commit != git("hash-object", "tools/custodia_g1/quadro.py") or not no_commit.startswith("8434e97e8"):
        raise SystemExit("PARAR: o quadro.py do commit não é o blob lido pela c1")
    if remoto != commit:
        raise SystemExit("PARAR: o commit do remendo não é o main do remoto")
    art = lambda *ks: [{"kind": "artifact", "ref": str(F[k]), "sha256": h[k]} for k in ks]
    records = [
        {"id": "v420_ordem_e_bn_dispensado_24dez", "kind": "decision", "statute": "INPUT",
         "text": ("Custódia v420, 24/12/2026: a ordem do operador, por bytes: «%s» (%d B, sha16 %s). Ele a digitou nesta sessão, às 06h50 de "
                  "Brasília, antes do selo da v420; não foi resposta a uma pergunta da custódia. A custódia gravou o arquivo a partir do registro "
                  "humano da própria transcrição (type user, origin human, linha 126281, carimbo 2026-12-24T09:50:20.194Z) e conferiu os bytes por "
                  "script. Decisão gravada pela fala: BN_DISPENSADO_v420.json (%d B, sha16 %s), alcance só a v420; a conferência do G1 "
                  "(_bn_dispensado) passa. Pela fala: publicar e atualizar tudo sem esperar o B(n); a Bancada e o app da v420 ficam com o Codex "
                  "(o ChatGPT); o Zenodo vem depois, enviado por ele. A custódia não liga, não para e não aplica nada na Bancada nem no app. A "
                  "gerência c1 foi avisada por mensagem entre sessões, sem pedido de resposta.")
                 % (fala, n["ordem"], h["ordem"][:16], n["bn"], h["bn"][:16]),
         "sources": art("ordem", "bn", "gravador", "achar_fala")},
        {"id": "g1_remendo_c19_commit_24dez", "kind": "fact", "statute": "REAL",
         "text": ("Ao lado de g1_remendo_c19_pendente_commit_23dez e de g1_remendo_c19_pendente_commit_23dez_r2, que este registro fecha. Em "
                  "24/12/2026, a gerência c1 leu o diff inteiro do r3 (DIFF_C19_TORRE_JEV_quadro_py_r3.patch, sha16 %s; blob %s) e não teve "
                  "achado que bloqueie; disse que o commit é da custódia. Antes do commit: o git diff de agora é igual, byte a byte, ao patch "
                  "do r3; os 10 casos do teste passam no pacote real. Commit %s, só tools/custodia_g1/quadro.py (+61 -3), mensagem em "
                  "MENSAGEM_COMMIT_FERRAMENTAS_C19_v420.txt (sha16 %s); push para origin main, e o main do remoto é o commit. O C19 da v420 é "
                  "o primeiro uso real do remendo.") % (h["diff_r3"][:16], no_commit[:9], commit[:9], h["msg_commit"][:16]),
         "sources": art("quadro", "diff_r3", "msg_commit", "commit_script")},
        {"id": "v420_pendencias_24dez", "kind": "pending", "statute": "OPEN",
         "text": ("Ao lado de v419_pendencias_23dez_r6. Da custódia da v420: (1) as quatro marcas no Nós (o selo em v420, “v420 SELADA” na "
                  "linhagem, HANDOFF_v420_CUSTODIA.md e rodada_v420_stdout.txt); a espera está armada, e a primeira leitura foi: %s; (2) "
                  "custodiar.py planejar e executar --publicar com a ordem de 24/12; (3) o C19 e o C17C, depois que as pernas do Codex da v420 "
                  "(app, fila e JEV) estiverem prontas; o C19 usa pela primeira vez o remendo da Torre/JEV (commit %s, quadro.py sha16 %s); "
                  "(4) o rito do Zenodo quando o operador mandar o depósito. Seguem da v419 as decisões dele: a leitura da página na forma "
                  "final, os três 404 do iald.ia.br e os filmes do Um.") % (primeira, commit[:9], h["quadro"][:16]),
         "sources": art("espera", "quadro", "ordem")},
    ]
    ref = str(REF)
    cur = acom({"operation": "get", "reference": ref})
    rev = cur.get("revision")
    flow0 = cur["p"]
    handles = [dict(x) for x in flow0["handles"]]
    if not handles:
        raise SystemExit("PARAR: handles vazios")
    novo = {"id": "esperar-marcas-v420-20261224", "cmd": "work\\custodia_v420_24dez\\esperar_marcas_v420.py (tarefa de fundo blpmu0t0l)",
            "log": str(LOG_ESPERA), "recibo": str(F["espera"]), "recibo_sha256": h["espera"],
            "resultado": "em espera; primeira leitura: %s" % primeira, "started": "2026-12-24T%s-03:00" % primeira.split()[1],
            "status": "running", "no_repeat": True}
    commit_h = {"id": "commit-ferramentas-c19-v420-20261224", "cmd": "work\\custodia_v420_24dez\\commit_ferramentas_c19_v420.py --aplicar",
                "recibo": str(F["msg_commit"]), "recibo_sha256": h["msg_commit"],
                "resultado": "commit %s (só tools/custodia_g1/quadro.py) e push; o main do remoto é o commit" % commit[:9],
                "started": git("log", "-1", "--format=%cI", commit), "status": "returned", "no_repeat": True}
    for x in (novo, commit_h):
        if x["id"] not in {y.get("id") for y in handles}:
            handles.append(x)
    flow = {"phase": "custodia_v420_aguardando_handoff",
            "next_action": ("quando a espera das quatro marcas da v420 sair: custodiar.py planejar --versao v420 e executar --publicar com a ordem "
                            "de 24/12; depois o C19 e o C17C com as pernas do Codex; o Zenodo quando o operador mandar"),
            "handles": handles}
    changes = {"records": records, "flow": flow}
    print("ACOM: revisão %s; fase %r -> %r; %d handles (+%d)" % (rev, flow0.get("phase"), flow["phase"], len(handles), len(handles) - len(flow0["handles"])))
    if "--aplicar" not in sys.argv:
        print(json.dumps(records, ensure_ascii=False, indent=1)[:4000])
        print("MODO SECO: nada gravado (use --aplicar)")
        return 0
    ch_p = W / "acom_ordem_v420_changes.json"
    if ch_p.exists():
        raise SystemExit("PARAR: %s já existe" % ch_p)
    ch_p.write_text(json.dumps(changes, ensure_ascii=False), encoding="utf-8")
    res = acom({"operation": "transition", "reference": ref, "expected_revision": rev, "event_id": EVENTO,
                "actor": {"id": ATOR, "kind": "agent"}, "changes_file": str(ch_p), "changes_sha256": sha(ch_p)})
    print("ACOM: revisão %s -> %s" % (rev, res.get("revision") or (res.get("receipt") or {}).get("revision")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
