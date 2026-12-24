# -*- coding: utf-8 -*-
"""Transição ACOM da custódia v419 (claude-site-custodia, 23/12/2026): a publicação (run G1 v419_20261223_151737: espelho, site, Central,
Central pública), o complemento do cofre que entrou no commit da Central, a parada do C19 pelas pernas de fora (o app e a linha do MEMORY.md
da gerência) e as pendências. Revisão esperada lida do get; handles preservados; hashes e tamanhos lidos dos arquivos; commits lidos do git.
Sem --aplicar: só mostra."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
PY = r"C:\Python314\python.exe"
CEN = Path(r"C:\IALD\Central de Patentes")
TB = Path(r"C:\IALD\Artigo\the_boundary")
PUB = Path(r"C:\IALD\Central_publica")
W = CEN / "work" / "custodia_v419_23dez"
RUN = CEN / "work" / "custodia_G1" / "runs" / "v419_20261223_151737"
ACOM_CLI = Path(r"C:\IALD\MEMORIA_IALD\session_memory.py")
REF = CEN / "work" / "custodia_v413_preparo_20nov" / "SESSION_REFERENCE_claude-site-custodia.json"
ATOR = "claude-site-custodia"
EVENTO = "custodia-v419-publicada-c19-aguarda-app-e-c1-23dez"
F = {
    "relatorio": RUN / "RELATORIO.json",
    "log": W / "g1_executar_publicar.log",
    "recibos": W / "RECIBOS_PUBLICACAO_v419_20261223_151737.json",
    "ler_recibos": W / "ler_recibos_publicacao_v419.py",
    "c15": W / "CONFERENCIA_FINAL_v419.json",
    "rota": W / "rota_custodia_v419.json",
    "pedido_app": W / "app" / "PEDIDO_APP_v419.md",
    "organismo": CEN / "organismo" / "ESTADO_DO_ORGANISMO.json",
    "torre": Path(r"C:\IALD\TORRE_IALD\MEDIDA_ULTIMA.json"),
    "complemento": CEN / "vault" / "originals_copy" / "complemento_v419" / "MANIFESTO_COMPLEMENTO_v419.json",
    "complemento_script": W / "complemento_cofre_v419.py",
    "recibo_marcadores": W / "RECIBO_MARCADORES_SECOES_v419.json",
    "recibo_marcadores_script": W / "recibo_marcadores_secoes_v419.py",
    "msg_ferramentas": W / "commit_ferramentas_v419.txt",
    "script_ferramentas": W / "commit_ferramentas_v419.py",
    "rascunho_006": W / "RASCUNHO_006_CUSTODIA_v419.txt",
    "script_006": CEN / "work" / "bancada_custodia_14dez" / "avisar_006_v419_publicada.py",
    "planejar": W / "g1_planejar_antes_de_publicar.log",
    "ordem": CEN / "work" / "cunhagens_13out" / "OPERADOR_23dez_daqui_a_pouco_chegara_o_handoff_da_v419_atualize_tudo_verbatim.txt",
}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def git(repo, *a):
    r = subprocess.run(["git", "--no-optional-locks", "-C", str(repo), *a], capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        raise SystemExit("PARAR: git %s falhou em %s" % (" ".join(a), repo))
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
    rel = json.loads(F["relatorio"].read_text(encoding="utf-8"))
    if rel.get("codigo") != 20 or "DEFASADOS" not in rel.get("parou", {}).get("motivo", ""):
        raise SystemExit("PARAR: o relatório não é o da parada do C19")
    passos = {p.get("id"): p for p in json.loads(F["recibos"].read_text(encoding="utf-8"))["passos"]}
    for pid in ("E10", "E11", "E12B", "E13", "E14", "E15", "E16", "E17", "E18", "E19", "A1", "C2", "C13", "C17A", "C14", "C15", "C16", "C17B", "C18"):
        if passos.get(pid, {}).get("resultado") != "APLICADO":
            raise SystemExit("PARAR: o passo %s não está APLICADO no resumo dos recibos" % pid)
    # commits lidos do git (HEAD = upstream em todos)
    repos = {"espelho": TB, "central": CEN, "central-publica": PUB / "central-publica", "central-publica-work": PUB / "central-publica-work",
             "central-publica-bancada": PUB / "central-publica-bancada"}
    heads = {}
    for nome, rp in repos.items():
        hd = git(rp, "rev-parse", "HEAD")
        if hd != git(rp, "rev-parse", "@{u}"):
            raise SystemExit("PARAR: %s com HEAD diferente do upstream" % nome)
        heads[nome] = hd
    esp_cust = git(TB, "log", "-1", "--format=%h", "--abbrev=8", "--grep=^custodia(v419)")
    esp_man = git(TB, "log", "-1", "--format=%h", "--abbrev=8", "--grep=^conferencia(v419)")
    cen_cust = git(CEN, "log", "-1", "--format=%h", "--abbrev=9", "--grep=^custodia(v419)")
    if not (esp_cust and esp_man and cen_cust):
        raise SystemExit("PARAR: commits da v419 não achados")
    comp_git = [l for l in git(CEN, "ls-files", "--", "vault/originals_copy/complemento_v419").splitlines() if l.strip()]
    if len(comp_git) != 20:
        raise SystemExit("PARAR: o complemento do cofre no git tem %d arquivos (esperado 20)" % len(comp_git))
    org = json.loads(F["organismo"].read_text(encoding="utf-8"))
    res_org = org["resumo"]
    defas = [i for i in org["itens"] if i.get("estado") == "DEFASADO"]
    if len(defas) != 6:
        raise SystemExit("PARAR: o quadro tem %d DEFASADOS (esperado 6)" % len(defas))
    torre = json.loads(F["torre"].read_text(encoding="utf-8"))
    torre_def = [i for i in torre["itens"] if i.get("estado") in ("DEFASADO", "FALHA")]
    if len(torre_def) != 1 or "jev_control_v419" not in torre_def[0]["item"]:
        raise SystemExit("PARAR: o DEFASADO da Torre não é o contrato do JEV")
    e18 = passos["E18"]["saida"]
    c14 = passos["C14"]["saida"]
    art = lambda *ks: [{"kind": "artifact", "ref": str(F[k]), "sha256": h[k]} for k in ks]
    records = [
        {"id": "v419_publicada_23dez", "kind": "fact", "statute": "REAL",
         "text": ("Custódia v419, 23/12/2026: PUBLICADA pela G1 com --publicar, run v419_20261223_151737 (%s → %s; relatório sha16 %s; "
                  "resumo dos recibos sha16 %s). Espelho: %s custodia(v419), %s manifesto de conferência da Interface (12 artefatos, sem DOI); "
                  "HEAD = upstream %s; o raw serve o pino. Site: E13 a E16 ok; E18 %s; E19 R1 passa. A1: o pedido da release v419 ao dono do "
                  "app foi ao quadro (evento 1967). Central: %s custodia(v419), enviado, com o complemento do cofre complemento_v419 (20 "
                  "arquivos no git; manifesto sha16 %s); fora_da_custodia %s. C15: conferência final 13/13 (sha16 %s). C16: PUBLICADA e rota "
                  "custodia.v419 (sha16 %s). C2/C17A/C17B: ACOM da custódia custodia_v419_fd574ddc.json até a revisão 2. C18: Central "
                  "pública, central-publica %s, central-publica-work %s, central-publica-bancada %s (HEAD = upstream nos três), /central/ "
                  "subida pela guarda.")
                 % (rel.get("inicio"), rel.get("fim"), h["relatorio"][:16], h["recibos"][:16], esp_cust, esp_man, heads["espelho"][:12],
                    e18.get("veredito"), cen_cust, h["complemento"][:16], c14.get("fora_da_custodia"), h["c15"][:16], h["rota"][:16],
                    heads["central-publica"][:8], heads["central-publica-work"][:8], heads["central-publica-bancada"][:8]),
         "sources": art("relatorio", "log", "recibos", "c15", "rota", "complemento", "pedido_app")},
        {"id": "v419_c19_parou_23dez", "kind": "fact", "statute": "REAL",
         "text": ("Custódia v419, 23/12/2026: o C19 parou (código 20) no quadro do organismo de %s (%s). Os 6 DEFASADOS não são atos da "
                  "custódia: (1) a linha do HANDOFF v419 no MEMORY.md sem CUSTODIADO/PUBLICADA — a troca foi depositada na fila pelo C13 e pelo "
                  "C16, e a promoção é da gerência c1 (a G1 avisou: a troca levaria o MEMORY.md a 99%% do teto de 24 KB); (2) a fila científica "
                  "sem DELIVERY_*R1 da v419, (3) o ACTIVE.json da memória canônica na v418, (4) a release instalada no app na v418, (5) a Torre "
                  "com 1 DEFASADO e (6) o contrato jev_control_v419.json AUSENTE (o DEFASADO da Torre é esse; há v416, v417, v418) — os cinco "
                  "esperam a release v419 do dono do app (pedido no evento 1967). Faltam C19, C20 e C17C, como da v410 à v413.")
                 % (org.get("medido_em"), json.dumps(res_org, ensure_ascii=False)),
         "sources": art("organismo", "torre", "relatorio")},
        {"id": "v419_pendencias_23dez_r4", "kind": "pending", "statute": "OPEN",
         "text": ("Ao lado de v419_pendencias_23dez_r3. Feitos: a leitura da c1 do README renderizado (DE ACORDO), o complemento do cofre e a "
                  "publicação (executar --publicar). Pendente: (1) com o DE ACORDO da c1 (pedido de leitura enviado): o commit «ferramentas(23/12)» "
                  "(mensagem sha16 %s; só readme_pinado.py e espelho.py) e o aviso 006 ao Codex da Interface (rascunho sha16 %s); o ajuste do "
                  "secoes_fatias.json fica fora do git, com recibo (sha16 %s). (2) O depósito das lições pela fila (memoria.py depositar). (3) "
                  "Quando a release v419 do app chegar e a c1 promover a linha do MEMORY.md: executar --publicar para C19, C20 e C17C. (4) O "
                  "Zenodo, ato do operador, e depois o rito do Zenodo. (5) Os filmes do Um, só com a palavra direta do operador.")
                 % (h["msg_ferramentas"][:16], h["rascunho_006"][:16], h["recibo_marcadores"][:16]),
         "sources": art("ordem", "msg_ferramentas", "rascunho_006", "recibo_marcadores")},
    ]
    ref = str(REF)
    cur = acom({"operation": "get", "reference": ref})
    rev = cur.get("revision")
    flow0 = cur["p"]
    handles = list(flow0["handles"])
    if not handles:
        raise SystemExit("PARAR: handles vazios (não se apaga handle)")
    novos = [
        {"id": "complemento-cofre-v419-20261223_1516", "cmd": "work\\custodia_v419_23dez\\complemento_cofre_v419.py (aplicado)",
         "recibo": str(F["complemento"]), "recibo_sha256": h["complemento"],
         "resultado": "19 arquivos da lista da c1 no cofre, com manifesto; entraram no commit da Central (C14)", "started": "2026-12-23T15:16:00-03:00",
         "status": "returned", "no_repeat": True},
        {"id": "g1-planejar-v419-antes-de-publicar-20261223_1517", "cmd": "tools\\custodiar.py planejar --seco --versao v419",
         "log": str(F["planejar"]), "log_sha256": h["planejar"], "resultado": "código 1: 23 passos pendentes, nenhum BLOQ",
         "started": "2026-12-23T15:17:00-03:00", "status": "returned", "no_repeat": False},
        {"id": "g1-executar-publicar-v419-20261223_151737", "cmd": "tools\\custodiar.py executar --publicar --versao v419 --sessao \"site da Central\" --ator claude-site-custodia",
         "log": str(F["log"]), "recibo": str(F["relatorio"]), "recibo_sha256": h["relatorio"],
         "resultado": "código 20: E10 a C18 aplicados (espelho, site, Central, Central pública); C19 parou em 6 DEFASADOS das pernas de fora",
         "started": "2026-12-23T15:17:37-03:00", "status": "returned", "no_repeat": False},
        {"id": "ler-recibos-publicacao-v419-20261223_1704", "cmd": "work\\custodia_v419_23dez\\ler_recibos_publicacao_v419.py v419_20261223_151737 --gravar",
         "recibo": str(F["recibos"]), "recibo_sha256": h["recibos"], "resultado": "resumo dos recibos gravado", "started": "2026-12-23T17:04:00-03:00",
         "status": "returned", "no_repeat": True},
        {"id": "relato-final-publicacao-a-c1-20261223", "cmd": "SendMessage à gerência c1 (msg_id bb2b46d7-9356-407b-bc00-81760ed71fdf)",
         "resultado": "relato final da publicação entregue à caixa da c1", "started": "2026-12-23T17:10:00-03:00", "status": "returned", "no_repeat": True},
        {"id": "recibo-marcadores-secoes-v419-20261223", "cmd": "work\\custodia_v419_23dez\\recibo_marcadores_secoes_v419.py --gravar",
         "recibo": str(F["recibo_marcadores"]), "recibo_sha256": h["recibo_marcadores"],
         "resultado": "recibo do ajuste fora do git: só os dois campos mudaram; trechos de 622 B e 1361 B; artigo selado", "started": "2026-12-23T17:20:00-03:00",
         "status": "returned", "no_repeat": True},
        {"id": "pedido-leitura-c1-ferramentas-e-006-20261223", "cmd": "SendMessage à gerência c1 (msg_id 27256769-ad46-45ef-972f-38677191cd58)",
         "resultado": "aguarda o DE ACORDO da c1 para commit_ferramentas_v419.py --aplicar e avisar_006_v419_publicada.py --aplicar",
         "started": "2026-12-23T17:30:00-03:00", "status": "awaiting_reply", "no_repeat": True},
    ]
    ids = {x.get("id") for x in handles}
    for x in novos:
        if x["id"] not in ids:
            handles.append(x)
    flow = {"phase": "custodia_v419_publicada_c19_aguarda_app_e_c1",
            "next_action": ("com o DE ACORDO da c1: commit_ferramentas_v419.py --aplicar e depois avisar_006_v419_publicada.py --aplicar; depositar as "
                            "lições pela fila (memoria.py depositar); quando a release v419 do app chegar (iald_nucleo_fixo.json v419 com o pino; "
                            "ACTIVE.json v419; jev_control_v419.json) e a c1 promover a linha do MEMORY.md: custodiar.py executar --publicar para "
                            "C19, C20 e C17C; o Zenodo quando o operador depositar; filmes do Um só com a palavra direta do operador"),
            "handles": handles}
    changes = {"records": records, "flow": flow}
    print("ACOM: revisão %s; fase atual %r; %d handles (+%d)" % (rev, flow0.get("phase"), len(handles), len(handles) - len(flow0["handles"])))
    print("heads:", {k: v[:12] for k, v in heads.items()})
    if "--aplicar" not in sys.argv:
        print(json.dumps(records, ensure_ascii=False, indent=1)[:5000])
        print("MODO SECO: nada gravado (use --aplicar)")
        return 0
    ch_p = W / "acom_publicada_v419_changes.json"
    if ch_p.exists():
        raise SystemExit("PARAR: %s já existe" % ch_p)
    ch_p.write_text(json.dumps(changes, ensure_ascii=False), encoding="utf-8")
    res = acom({"operation": "transition", "reference": ref, "expected_revision": rev, "event_id": EVENTO,
                "actor": {"id": ATOR, "kind": "agent"}, "changes_file": str(ch_p), "changes_sha256": sha(ch_p)})
    print("ACOM: revisão %s -> %s" % (rev, res.get("revision") or (res.get("receipt") or {}).get("revision")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
