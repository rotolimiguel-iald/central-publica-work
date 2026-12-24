# -*- coding: utf-8 -*-
"""Transição ACOM da custódia v419 (claude-site-custodia, 23/12/2026, depois do DE ACORDO da gerência c1 das 17h15): o commit das ferramentas
(com o recibo r2 dos marcadores, ao lado do original), o aviso 006 ao Codex da Interface (título neutro e a linha ao lado do 005), o depósito
das lições na fila e a correção ao lado das aspas do registro r4. Revisão esperada lida do get; handles preservados (o pedido de leitura à c1
passa a returned); hashes lidos dos arquivos; commit lido do git. Sem --aplicar: só mostra."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
PY = r"C:\Python314\python.exe"
CEN = Path(r"C:\IALD\Central de Patentes")
W = CEN / "work" / "custodia_v419_23dez"
CANAL = CEN / "work" / "bancada_custodia_14dez"
MEM = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory")
ACOM_CLI = Path(r"C:\IALD\MEMORIA_IALD\session_memory.py")
REF = CEN / "work" / "custodia_v413_preparo_20nov" / "SESSION_REFERENCE_claude-site-custodia.json"
ATOR = "claude-site-custodia"
EVENTO = "custodia-v419-ferramentas-006-licoes-23dez"
F = {
    "recibo_commit": W / "RECIBO_COMMIT_FERRAMENTAS_v419.json",
    "msg_r2": W / "commit_ferramentas_v419_r2.txt",
    "msg_lida": W / "commit_ferramentas_v419.txt",
    "script_commit": W / "commit_ferramentas_v419.py",
    "recibo_r1": W / "RECIBO_MARCADORES_SECOES_v419.json",
    "recibo_r2": W / "RECIBO_MARCADORES_SECOES_v419_r2.json",
    "script_r2": W / "recibo_marcadores_secoes_v419_r2.py",
    "msg_006": CANAL / "006_CUSTODIA.md",
    "recibo_006": CANAL / "006_RECIBO_QUADRO.json",
    "script_006": CANAL / "avisar_006_v419_publicada.py",
    "licoes": W / "LICOES_CUSTODIA_v419.md",
    "deposito": MEM / "fila" / "depositos" / "claude-site" / "20261223_171836_licoes_custodia_v419.md",
    "ordem": CEN / "work" / "cunhagens_13out" / "OPERADOR_23dez_daqui_a_pouco_chegara_o_handoff_da_v419_atualize_tudo_verbatim.txt",
}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def git(*a):
    r = subprocess.run(["git", "--no-optional-locks", "-C", str(CEN), *a], capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        raise SystemExit("PARAR: git %s falhou" % " ".join(a))
    return r.stdout.strip()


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
    rc = json.loads(F["recibo_commit"].read_text(encoding="utf-8"))
    head, up = git("rev-parse", "HEAD"), git("rev-parse", "@{u}")
    if not (rc["commit"] == head == up):
        raise SystemExit("PARAR: o commit das ferramentas não é o HEAD = upstream da Central")
    if rc["mensagem_sha256"] != h["msg_r2"]:
        raise SystemExit("PARAR: a mensagem do recibo não é a _r2")
    r2 = json.loads(F["recibo_r2"].read_text(encoding="utf-8"))
    if r2["ao_lado_de"]["sha256"] != h["recibo_r1"]:
        raise SystemExit("PARAR: o r2 não cita o r1 pelo sha256")
    r006 = json.loads(F["recibo_006"].read_text(encoding="utf-8"))
    ev006 = json.loads(r006["eventos"][0]["saida"])["evento"]
    if r006["msg_sha256"] != h["msg_006"] or r006["eventos"][0]["rc"] != 0:
        raise SystemExit("PARAR: o recibo do 006 não confere")
    art = lambda *ks: [{"kind": "artifact", "ref": str(F[k]), "sha256": h[k]} for k in ks]
    c9 = rc["commit"][:9]
    records = [
        {"id": "v419_ferramentas_006_licoes_23dez", "kind": "fact", "statute": "REAL",
         "text": ("Custódia v419, 23/12/2026, depois do DE ACORDO da gerência c1 (17h15) na mensagem do commit das ferramentas e no rascunho do "
                  "aviso 006, com duas observações de redação acolhidas antes do ato. (1) Commit %s na Central, enviado (HEAD = upstream), só "
                  "tools/custodia_g1/readme_pinado.py e espelho.py: o teto do README de 81.920 para 98.304 bytes; recibo sha16 %s; a mensagem "
                  "(sha16 %s) cita o recibo r2 dos marcadores (sha16 %s), ao lado do original (sha16 %s, mantido porque esta memória o cita): o "
                  "r2 troca as aspas angulares do campo motivo, que não marcavam fala do operador, por aspas comuns e o símbolo por código; a "
                  "mensagem que a c1 leu (sha16 %s) difere só nessa linha. (2) Aviso 006 ao Codex da Interface (sha16 %s), evento %d do quadro, "
                  "unidade do canal: informativo; título neutro, “O que não é da custódia”; uma linha ao lado do 005, que dizia ao Codex da "
                  "Interface que a Bancada e o app eram dele (pelo quadro, a release da v418 do app foi do codex-app-piloto, evento 1928). (3) "
                  "Lições da custódia v419 depositadas na fila por memoria.py depositar: claude-site/20261223_171836_licoes_custodia_v419 (seq "
                  "1228, PENDENTE; depósito sha16 %s).")
                 % (c9, h["recibo_commit"][:16], h["msg_r2"][:16], h["recibo_r2"][:16], h["recibo_r1"][:16], h["msg_lida"][:16],
                    h["msg_006"][:16], ev006, h["deposito"][:16]),
         "sources": art("recibo_commit", "msg_r2", "msg_lida", "recibo_r1", "recibo_r2", "msg_006", "recibo_006", "deposito")},
        {"id": "v419_errata_aspas_r4_23dez", "kind": "fact", "statute": "REAL",
         "text": ("Ao lado de v419_pendencias_23dez_r4 (revisão 44): ali o assunto do commit das ferramentas veio entre aspas angulares; elas são só "
                  "da fala do operador conferida por bytes. Leia-se “ferramentas(23/12)”, assunto de commit. O texto de r4 fica como registro.")
                 ,
         "sources": art("recibo_commit")},
        {"id": "v419_pendencias_23dez_r5", "kind": "pending", "statute": "OPEN",
         "text": ("Ao lado de v419_pendencias_23dez_r4. Feitos: o commit das ferramentas (%s), o aviso 006 (evento %d) e o depósito das lições. "
                  "Pendente: (1) a gerência c1 promove os depósitos de hoje e troca a linha do HANDOFF v419 no MEMORY.md (ela avisou às 17h15 que "
                  "está fazendo e que avisa ao terminar). (2) A release v419 do dono do app: app, fila científica (DELIVERY_*R1), ACTIVE.json e "
                  "jev_control_v419.json (pedido no evento 1967). (3) Com as duas: custodiar.py executar --publicar para C19, C20 e C17C, e a "
                  "transição de fechamento. (4) O Zenodo, ato do operador, e depois o rito do Zenodo. (5) Os filmes do Um, só com a palavra direta "
                  "do operador. Fora deste push, as sugestões da c1: a contagem do E03 sem depender do índice do git; os bytes_medidos defasados "
                  "do secoes_fatias.json.") % (c9, ev006),
         "sources": art("ordem", "recibo_commit", "recibo_006")},
    ]
    ref = str(REF)
    cur = acom({"operation": "get", "reference": ref})
    rev = cur.get("revision")
    flow0 = cur["p"]
    handles = []
    achou_pedido = False
    for x in flow0["handles"]:
        x = dict(x)
        if x.get("id") == "pedido-leitura-c1-ferramentas-e-006-20261223":
            x["status"] = "returned"
            x["resultado"] = "DE ACORDO da gerência c1 às 17h15, com duas observações de redação acolhidas (recibo r2; título neutro do 006)"
            achou_pedido = True
        handles.append(x)
    if not handles or not achou_pedido:
        raise SystemExit("PARAR: handles vazios ou sem o pedido de leitura à c1")
    novos = [
        {"id": "recibo-marcadores-secoes-v419-r2-20261223_1716", "cmd": "work\\custodia_v419_23dez\\recibo_marcadores_secoes_v419_r2.py --gravar",
         "recibo": str(F["recibo_r2"]), "recibo_sha256": h["recibo_r2"], "resultado": "r2 ao lado do r1: só o campo motivo, em aspas comuns",
         "started": "2026-12-23T17:16:00-03:00", "status": "returned", "no_repeat": True},
        {"id": "commit-ferramentas-v419-20261223_1717", "cmd": "work\\custodia_v419_23dez\\commit_ferramentas_v419.py --aplicar",
         "recibo": str(F["recibo_commit"]), "recibo_sha256": h["recibo_commit"], "resultado": "commit %s enviado; HEAD = upstream; blobs = disco" % c9,
         "started": "2026-12-23T17:17:00-03:00", "status": "returned", "no_repeat": True},
        {"id": "aviso-006-codex-interface-v419-20261223_1717", "cmd": "work\\bancada_custodia_14dez\\avisar_006_v419_publicada.py --aplicar",
         "recibo": str(F["recibo_006"]), "recibo_sha256": h["recibo_006"], "resultado": "006 gravado e anotado no quadro (evento %d)" % ev006,
         "started": "2026-12-23T17:17:58-03:00", "status": "returned", "no_repeat": True},
        {"id": "deposito-licoes-custodia-v419-20261223_1718", "cmd": "memoria.py depositar --quem claude-site --alvo novo:licoes-custodia-v419-23dez",
         "recibo": str(F["deposito"]), "recibo_sha256": h["deposito"], "resultado": "seq 1228, PENDENTE, sem avisos", "started": "2026-12-23T17:18:36-03:00",
         "status": "returned", "no_repeat": True},
    ]
    ids = {x.get("id") for x in handles}
    for x in novos:
        if x["id"] not in ids:
            handles.append(x)
    flow = {"phase": "custodia_v419_publicada_c19_aguarda_app_e_c1",
            "next_action": ("esperar o aviso da gerência c1 (a linha do MEMORY.md promovida) e a release v419 do dono do app (iald_nucleo_fixo.json "
                            "v419 com o pino; ACTIVE.json v419; jev_control_v419.json; DELIVERY_*R1 da fila); então custodiar.py executar --publicar "
                            "para C19, C20 e C17C e a transição de fechamento; o Zenodo quando o operador depositar; filmes do Um só com a palavra "
                            "direta do operador"),
            "handles": handles}
    changes = {"records": records, "flow": flow}
    print("ACOM: revisão %s; fase atual %r; %d handles (+%d)" % (rev, flow0.get("phase"), len(handles), len(handles) - len(flow0["handles"])))
    if "--aplicar" not in sys.argv:
        print(json.dumps(records, ensure_ascii=False, indent=1)[:4500])
        print("MODO SECO: nada gravado (use --aplicar)")
        return 0
    ch_p = W / "acom_ferramentas_006_v419_changes.json"
    if ch_p.exists():
        raise SystemExit("PARAR: %s já existe" % ch_p)
    ch_p.write_text(json.dumps(changes, ensure_ascii=False), encoding="utf-8")
    res = acom({"operation": "transition", "reference": ref, "expected_revision": rev, "event_id": EVENTO,
                "actor": {"id": ATOR, "kind": "agent"}, "changes_file": str(ch_p), "changes_sha256": sha(ch_p)})
    print("ACOM: revisão %s -> %s" % (rev, res.get("revision") or (res.get("receipt") or {}).get("revision")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
