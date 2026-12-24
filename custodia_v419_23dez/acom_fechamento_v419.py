# -*- coding: utf-8 -*-
r"""Transição ACOM de fechamento da custódia v419 (claude-site-custodia, 23/12/2026, noite): a release v419 do app chegou (a espera passiva
saiu PRONTO às 22:15:04), a rodada da G1 das 22:16:38 parou no C19 pela Torre (contrato da v419 gerado às 17:00:47, antes do JEV), a Torre
foi regenerada (recibo), e a rodada das 22:20:52 saiu com código 5 (C19 e C17C aplicados; só decisões do operador). Inclui, ao lado, a
correção da contagem da lição 2 (“34 marcadores” -> 8 fatias e 33 trechos). Revisão esperada lida do get; handles preservados; hashes lidos
dos arquivos; números lidos dos relatórios. Sem --aplicar: só mostra."""
import glob
import hashlib
import json
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
PY = r"C:\Python314\python.exe"
CEN = Path(r"C:\IALD\Central de Patentes")
W = CEN / "work" / "custodia_v419_23dez"
RUNS = CEN / "work" / "custodia_G1" / "runs"
MEM = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory")
APP = Path(r"C:\IALD\projetos_pyhton\IALD")
ACOM_CLI = Path(r"C:\IALD\MEMORIA_IALD\session_memory.py")
REF = CEN / "work" / "custodia_v413_preparo_20nov" / "SESSION_REFERENCE_claude-site-custodia.json"
ATOR = "claude-site-custodia"
EVENTO = "custodia-v419-fechada-organismo-medido-23dez"
F = {
    "plano": RUNS / "PLANO_v419_20261223_221626.json",
    "run_parou": RUNS / "v419_20261223_221638" / "RELATORIO.json",
    "run_fechou": RUNS / "v419_20261223_222052" / "RELATORIO.json",
    "quadro": CEN / "organismo" / "ESTADO_DO_ORGANISMO.json",
    "recibo_torre": W / "RECIBO_TORRE_REGENERADA_v419.json",
    "torre_novo": Path(r"C:\IALD\TORRE_IALD\TORRE_v419.json"),
    "app_nucleo": APP / "iald_nucleo_fixo.json",
    "active": CEN / "Chatgpt" / "IALD_ORQUESTRACAO_20260923" / "state" / "canonical_memory" / "ACTIVE.json",
    "fatias": Path(r"C:\IALD\Site\tgl\v3.0_bancada\tools\secoes_fatias.json"),
    "licoes_local": W / "LICOES_CUSTODIA_v419.md",
    "licoes_deposito": MEM / "fila" / "depositos" / "claude-site" / "20261223_171836_licoes_custodia_v419.md",
    "licoes_topico": MEM / "licoes-custodia-v419-23dez.md",
    "script_espera": W / "esperar_release_app_v419.py",
    "ordem": CEN / "work" / "cunhagens_13out" / "OPERADOR_23dez_daqui_a_pouco_chegara_o_handoff_da_v419_atualize_tudo_verbatim.txt",
}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def lj(p):
    return json.loads(Path(p).read_bytes().decode("utf-8"))


def acom(req):
    r = subprocess.run([PY, "-X", "utf8", str(ACOM_CLI)], input=json.dumps(req, ensure_ascii=False).encode("utf-8"), capture_output=True, timeout=300)
    d = json.loads(r.stdout.decode("utf-8"))
    if d.get("ok") is not True:
        raise SystemExit("ACOM %s falhou: %s %s" % (req["operation"], d.get("error"), str(d.get("message"))[:300]))
    return d["result"]


def passo(rel, pid):
    for x in rel["passos"]:
        if x.get("id") == pid:
            return x
    return None


def main():
    dl = sorted(glob.glob(str(CEN / "work" / "scientific_memory_sync_*_v419*" / "DELIVERY_*R1.json")))
    jv = sorted(glob.glob(str(APP / "canonical_releases" / "v419_*" / "jev_control_v419.json")))
    if len(dl) != 1 or len(jv) != 1:
        raise SystemExit("PARAR: esperado um DELIVERY e um jev_control da v419 (achados %d e %d)" % (len(dl), len(jv)))
    F["fila_delivery"], F["jev_control"] = Path(dl[0]), Path(jv[0])
    for k, p in F.items():
        if not p.is_file():
            raise SystemExit("PARAR: fonte ausente %s (%s)" % (k, p))
    h = {k: sha(p) for k, p in F.items()}
    # o que se afirma, lido dos arquivos
    selo = lj(Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um") / "N\u00f3s" / "um_absoluto_selo.json")
    pin = selo["sha256"]["um.py"]
    oc = lj(F["app_nucleo"]).get("operational_core") or {}
    if not (selo["um_version"] == "v419" and oc.get("current_release") == "v419" and oc.get("release_source_sha256") == pin):
        raise SystemExit("PARAR: o app não está na v419 com o pino do selo")
    if lj(F["active"]).get("release") != "v419" or lj(F["fila_delivery"]).get("release") != "v419" or lj(F["jev_control"]).get("release") != "v419":
        raise SystemExit("PARAR: ACTIVE, DELIVERY ou jev_control não dizem v419")
    rp, rf = lj(F["run_parou"]), lj(F["run_fechou"])
    c19f, c17c = passo(rf, "C19"), passo(rf, "C17C")
    pr = rp.get("parou") or {}
    faltam_p = pr.get("faltam") or []
    if rp.get("codigo") != 20 or passo(rp, "C19") is not None or len(faltam_p) != 2 or not all(x.startswith("Torre IALD") for x in faltam_p):
        raise SystemExit("PARAR: a rodada das 22:16:38 não é a parada do C19 pela Torre que este registro descreve")
    if rf.get("codigo") != 5 or not c19f or not c17c or c19f.get("resultado") != "APLICADO" or c17c.get("resultado") != "APLICADO":
        raise SystemExit("PARAR: a rodada das 22:20:52 não saiu com código 5 e C19/C17C aplicados")
    q = lj(F["quadro"])
    res = q.get("resumo", {})
    if res.get("DEFASADO") or res.get("FALHA"):
        raise SystemExit("PARAR: o quadro do organismo ainda tem DEFASADO/FALHA: %s" % res)
    rt = lj(F["recibo_torre"])
    if rt["contrato_novo"]["sha256"] != h["torre_novo"] or rt["contrato_do_jev"]["sha256"] != h["jev_control"]:
        raise SystemExit("PARAR: o recibo da Torre não confere com o contrato e o JEV do disco")
    fat = lj(F["fatias"])
    n_fat = len(fat)
    trechos = [t for x in fat for t in (x.get("trechos") or x.get("marcadores") or [])]
    n_ini = sum(1 for t in trechos if isinstance(t, dict) and t.get("inicio"))
    n_fim = sum(1 for t in trechos if isinstance(t, dict) and t.get("fim"))
    if not (n_fat == 8 and len(trechos) == n_ini == n_fim):
        raise SystemExit("PARAR: a contagem das fatias não fecha (fatias %d, trechos %d, inícios %d, fins %d)" % (n_fat, len(trechos), n_ini, n_fim))
    if "34 marcadores" not in F["licoes_deposito"].read_text(encoding="utf-8"):
        raise SystemExit("PARAR: o depósito das lições não traz a frase que a correção cita")
    res_txt = ", ".join("%s %s" % (k, v) for k, v in sorted(res.items()))
    art = lambda *ks: [{"kind": "artifact", "ref": str(F[k]), "sha256": h[k]} for k in ks]
    records = [
        {"id": "v419_custodia_fechada_23dez", "kind": "fact", "statute": "REAL",
         "text": ("Custódia v419, 23/12/2026: FECHADA. A release v419 do dono do app chegou: a espera passiva da custódia, só de leitura, saiu "
                  "PRONTO às 22:15:04 com as cinco pernas do C19 (app iald_nucleo_fixo.json em v419 com o pino %s; ACTIVE.json v419; %s; "
                  "%s em %s; a linha do MEMORY.md, da gerência). A rodada da G1 de 22:16:38 parou no C19 (código 20) por dois itens da Torre: "
                  "o contrato TORRE_v419.json, que o próprio C19 gera quando falta, nasceu às 17:00:47, antes do contrato do JEV da v419 (pasta "
                  "de 22:08), com os pinos do JEV em None. Ensaio torre.py medir às 22:20: DEFASADO 2, só os dois pinos do JEV; torre.py gerar: "
                  "INFO 20 · OK 40, com o backup de bytes do contrato anterior feito pelo torre.py (recibo sha16 %s; contrato novo sha16 %s). "
                  "A rodada de 22:20:52 saiu com código 5: C19 e C17C aplicados; o quadro do organismo de %s tem %s; só restam decisões do "
                  "operador: o Zenodo (v418 depositada), a leitura da página na forma final e os três 404 do iald.ia.br. O B(n) da v419 "
                  "segue dispensado pelo operador.")
                 % (pin[:16], F["fila_delivery"].parent.name, F["jev_control"].name, F["jev_control"].parent.name, h["recibo_torre"][:16],
                    h["torre_novo"][:16], q.get("medido_em"), res_txt),
         "sources": art("run_parou", "run_fechou", "quadro", "recibo_torre", "torre_novo", "app_nucleo", "active", "fila_delivery", "jev_control")},
        {"id": "v419_errata_contagem_licoes_23dez", "kind": "fact", "statute": "REAL",
         "text": ("Ao lado do depósito das lições da custódia v419 (claude-site/20261223_171836_licoes_custodia_v419, seq 1228) e do tópico "
                  "licoes-custodia-v419-23dez.md: a lição 2 diz “34 marcadores”. Medido no secoes_fatias.json (sha16 %s): %d fatias e %d "
                  "trechos, cada um com um marcador de início e um de fim (%d + %d). A gerência c1 pôs a nota ao lado no tópico; a cópia local "
                  "da custódia tem a mesma nota ao lado. O texto depositado fica como registro.")
                 % (h["fatias"][:16], n_fat, len(trechos), n_ini, n_fim),
         "sources": art("fatias", "licoes_deposito", "licoes_topico", "licoes_local")},
        {"id": "v419_pendencias_23dez_r6", "kind": "pending", "statute": "OPEN",
         "text": ("Ao lado de v419_pendencias_23dez_r5. Feitos: a release v419 do app, o C19 (quadro sem DEFASADO nem FALHA), o C20, o C21 e o "
                  "C17C; a custódia da v419 fechou com código 5. Pendente, do operador: (1) o depósito da v419 no Zenodo e, depois, o rito do "
                  "Zenodo pela custódia (molde work\\zenodo_v418_17dez); (2) a leitura da página na forma final (decisão 2 do handoff); (3) os "
                  "três 404 do iald.ia.br (llms.txt, sitemap.xml, robots.txt; upload pelo painel da hospedagem); (4) os filmes do Um, só com a "
                  "palavra direta dele. Sugestões à gerência, fora deste push: a contagem do E03 sem depender do índice do git; os bytes_medidos "
                  "defasados do secoes_fatias.json; e o C19 regenerar o contrato da Torre também quando o contrato da versão tem os pinos do JEV "
                  "em None e o contrato do JEV da versão já existe (hoje só gera quando o arquivo falta)."),
         "sources": art("ordem", "run_fechou", "recibo_torre")},
    ]
    ref = str(REF)
    cur = acom({"operation": "get", "reference": ref})
    rev = cur.get("revision")
    flow0 = cur["p"]
    handles = [dict(x) for x in flow0["handles"]]
    if not handles:
        raise SystemExit("PARAR: handles vazios")
    novos = [
        {"id": "esperar-release-app-v419-20261223_1721", "cmd": "work\\custodia_v419_23dez\\esperar_release_app_v419.py --intervalo 180 --prazo-horas 20",
         "recibo": str(F["script_espera"]), "recibo_sha256": h["script_espera"],
         "resultado": "PRONTO 2026-12-23 22:15:04: as cinco pernas do C19 prontas (app v419 com o pino; ACTIVE v419; DELIVERY da fila; jev_control_v419; linha do MEMORY.md)",
         "started": "2026-12-23T17:21:00-03:00", "status": "returned", "no_repeat": True},
        {"id": "g1-planejar-v419-c19-20261223_2216", "cmd": "tools\\custodiar.py planejar --versao v419", "recibo": str(F["plano"]),
         "recibo_sha256": h["plano"], "resultado": "FALTAM 2: C19, C17C", "started": "2026-12-23T22:16:26-03:00", "status": "returned", "no_repeat": True},
        {"id": "g1-executar-publicar-v419-c19-20261223_221638", "cmd": "tools\\custodiar.py executar --publicar --versao v419",
         "recibo": str(F["run_parou"]), "recibo_sha256": h["run_parou"],
         "resultado": "parou no C19 (código 20): a Torre sem o JEV no contrato das 17:00:47", "started": "2026-12-23T22:16:38-03:00",
         "status": "returned", "no_repeat": True},
        {"id": "torre-medir-gerar-v419-20261223_2220", "cmd": "C:\\IALD\\TORRE_IALD\\torre.py medir; torre.py gerar",
         "recibo": str(F["recibo_torre"]), "recibo_sha256": h["recibo_torre"],
         "resultado": "medir: DEFASADO 2, só os pinos do JEV; gerar: INFO 20 · OK 40", "started": "2026-12-23T22:20:00-03:00",
         "status": "returned", "no_repeat": True},
        {"id": "g1-executar-publicar-v419-c19-c17c-20261223_222052", "cmd": "tools\\custodiar.py executar --publicar --versao v419",
         "recibo": str(F["run_fechou"]), "recibo_sha256": h["run_fechou"],
         "resultado": "código 5: C19 e C17C aplicados; só decisões do operador", "started": "2026-12-23T22:20:52-03:00",
         "status": "returned", "no_repeat": True},
    ]
    ids = {x.get("id") for x in handles}
    for x in novos:
        if x["id"] not in ids:
            handles.append(x)
    flow = {"phase": "custodia_v419_fechada",
            "next_action": ("nada da custódia v419 em aberto; o Zenodo quando o operador depositar a v419 (depois o rito do Zenodo, molde "
                            "work\\zenodo_v418_17dez); filmes do Um só com a palavra direta do operador; a próxima custódia quando o handoff "
                            "da v420 aparecer (em obra no Nós)"),
            "handles": handles}
    changes = {"records": records, "flow": flow}
    print("ACOM: revisão %s; fase atual %r; %d handles (+%d)" % (rev, flow0.get("phase"), len(handles), len(handles) - len(flow0["handles"])))
    if "--aplicar" not in sys.argv:
        print(json.dumps(records, ensure_ascii=False, indent=1)[:6000])
        print("MODO SECO: nada gravado (use --aplicar)")
        return 0
    ch_p = W / "acom_fechamento_v419_changes.json"
    if ch_p.exists():
        raise SystemExit("PARAR: %s já existe" % ch_p)
    ch_p.write_text(json.dumps(changes, ensure_ascii=False), encoding="utf-8")
    res2 = acom({"operation": "transition", "reference": ref, "expected_revision": rev, "event_id": EVENTO,
                 "actor": {"id": ATOR, "kind": "agent"}, "changes_file": str(ch_p), "changes_sha256": sha(ch_p)})
    print("ACOM: revisão %s -> %s" % (rev, res2.get("revision") or (res2.get("receipt") or {}).get("revision")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
