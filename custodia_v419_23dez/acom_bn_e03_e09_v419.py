# -*- coding: utf-8 -*-
"""Transição ACOM da custódia v419 (claude-site-custodia, 23/12/2026): a palavra do operador sobre o B(n) (dada na sessão da gerência c1,
conferida por script na transcrição dela), a dispensa gravada, o E03 ao E09 locais (com as fontes do README em espera durante o E03 e os dois
marcadores das fatias do site ajustados), o README real medido e o diff renderizado entregue à c1 para leitura. Revisão esperada lida do get;
handles preservados. Hashes e tamanhos lidos dos arquivos. Sem --aplicar: só mostra."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
PY = r"C:\Python314\python.exe"
CEN = Path(r"C:\IALD\Central de Patentes")
TB = Path(r"C:\IALD\Artigo\the_boundary")
W = CEN / "work" / "custodia_v419_23dez"
RUNS = CEN / "work" / "custodia_G1" / "runs"
ACOM_CLI = Path(r"C:\IALD\MEMORIA_IALD\session_memory.py")
REF = CEN / "work" / "custodia_v413_preparo_20nov" / "SESSION_REFERENCE_claude-site-custodia.json"
ATOR = "claude-site-custodia"
EVENTO = "custodia-v419-bn-dispensado-e03-e09-locais-23dez"
F = {
    "fala": CEN / "work" / "cunhagens_13out" / "OPERADOR_23dez_publicar_agora_tudo_depois_eu_envio_a_bancada_a_atualiza_verbatim.txt",
    "relato_c1": CEN / "work" / "cadeia_de_selo" / "v419" / "RELATO_DA_GERENCIA_AO_OPERADOR_SOBRE_O_BN_23dez.txt",
    "bn": CEN / "work" / "custodia_G1" / "decisoes" / "BN_DISPENSADO_v419.json",
    "gravar_bn": W / "gravar_bn_dispensado_v419.py",
    "espera_manifesto": W / "fontes_readme_em_espera" / "MANIFESTO.json",
    "espera_script": W / "fontes_readme_em_espera_v419.py",
    "secoes_cfg": Path(r"C:\IALD\Site\tgl\v3.0_bancada\tools\secoes_fatias.json"),
    "secoes_bak": Path(r"C:\IALD\Site\tgl\v3.0_bancada\tools\secoes_fatias.json.bak_20261223_145953_marcadores_v419"),
    "ajustar": W / "ajustar_marcadores_secoes_v419.py",
    "run_e03": RUNS / "v419_20261223_144755" / "RELATORIO.json",
    "run_e08_parou": RUNS / "v419_20261223_145702" / "RELATORIO.json",
    "run_e09": RUNS / "v419_20261223_150000" / "RELATORIO.json",
    "readme": W / "README_RENDERIZADO_v419.md",
    "diff": W / "DIFF_README_RENDERIZADO_v418_v419.diff",
    "medir": W / "medir_readme_renderizado_v419.py",
    "ordem": CEN / "work" / "cunhagens_13out" / "OPERADOR_23dez_daqui_a_pouco_chegara_o_handoff_da_v419_atualize_tudo_verbatim.txt",
}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def acom(req):
    r = subprocess.run([PY, "-X", "utf8", str(ACOM_CLI)], input=json.dumps(req, ensure_ascii=False).encode("utf-8"), capture_output=True, timeout=300)
    d = json.loads(r.stdout.decode("utf-8"))
    if d.get("ok") is not True:
        raise SystemExit("ACOM %s falhou: %s %s" % (req["operation"], d.get("error"), str(d.get("message"))[:300]))
    return d["result"]


def pt(n):
    return format(n, ",").replace(",", ".")


def main():
    for k, p in F.items():
        if not p.is_file():
            raise SystemExit("PARAR: fonte ausente %s (%s)" % (k, p))
    h = {k: sha(p) for k, p in F.items()}
    n = {k: p.stat().st_size for k, p in F.items()}
    bn = json.loads(F["bn"].read_text(encoding="utf-8"))
    if bn.get("versao") != "v419" or bn.get("ordem_sha256") != h["fala"]:
        raise SystemExit("PARAR: o BN_DISPENSADO_v419.json não cita a fala por sha256")
    if F["fala"].read_bytes() != "Publicar agora tudo, depois eu envio a bancada a atualiza".encode("utf-8"):
        raise SystemExit("PARAR: a fala não é a esperada")
    rel = {k: json.loads(F[k].read_text(encoding="utf-8")) for k in ("run_e03", "run_e08_parou", "run_e09")}
    rd = F["readme"].read_bytes()
    if len(rd) > 98304:
        raise SystemExit("PARAR: o README medido passa do teto")
    if (TB / "README.md").read_bytes() != rd:
        raise SystemExit("PARAR: o README do espelho mudou desde a medida")
    art = lambda *ks: [{"kind": "artifact", "ref": str(F[k]), "sha256": h[k]} for k in ks]
    records = [
        {"id": "v419_bn_dispensado_23dez", "kind": "decision", "statute": "INPUT",
         "text": ("Custódia v419, 23/12/2026: o operador decidiu publicar a v419 sem o B(n). Fala por bytes: «Publicar agora tudo, depois eu envio a "
                  "bancada a atualiza» (%s B, sha16 %s). Ele a digitou na sessão da gerência c1, às 14h37, em resposta à leitura da partitura que a "
                  "c1 lhe fez às 13h26 (relato por bytes, sha16 %s), depois das quatro perguntas da custódia nesta sessão (11h16, 12h50, 13h13 e "
                  "13h25). A custódia conferiu por script, na transcrição da c1, que o registro é humano (type user, origin human, linha 315731, "
                  "carimbo 2026-12-23T17:37:02.161Z) e que o texto é igual ao arquivo, byte a byte. Decisão gravada: BN_DISPENSADO_v419.json "
                  "(%s B, sha16 %s), alcance só a v419. Pela fala, a Bancada vem depois da publicação, e é ele quem a envia; a custódia não liga, "
                  "não para e não aplica nada na Bancada, nem aciona o Codex.")
                 % (n["fala"], h["fala"][:16], h["relato_c1"][:16], pt(n["bn"]), h["bn"][:16]),
         "sources": art("fala", "relato_c1", "bn", "gravar_bn")},
        {"id": "v419_e03_e09_locais_23dez", "kind": "fact", "statute": "REAL",
         "text": ("Custódia v419, 23/12/2026: E03 ao E09 rodados localmente, sem --publicar. A pré-condição do E03 exige a árvore do espelho "
                  "limpa. As três fontes do README conferidas pela c1 saíram dele, com os bytes guardados e conferidos (manifesto sha16 %s), e "
                  "voltaram depois do E03 com os mesmos sha16. O E03 copiou (519,9 s; recibo sha16 %s). O E08 parou em gerar_secoes.py: dois "
                  "marcadores literais das fatias secoes/ tinham outra forma no um_absoluto_pt.txt da v419. O parágrafo é o mesmo: no 02/4 o "
                  "extrator tirou o \\; e pôs parênteses nas raízes; no 04/3 o fim virou [OPEN]. secoes_fatias.json foi ajustado só nesses dois "
                  "campos (de sha16 %s para sha16 %s; backup ao lado; script sha16 %s). Recibo da parada: sha16 %s. Depois do ajuste, o E08 "
                  "passou, o E08B saiu NA e o E09 passou (recibo sha16 %s). README real: %s B, sha16 %s, dentro do teto de 98.304 B; resumo "
                  "e dedicatória presentes; a parte luz_e_lorentz inteira, byte a byte. O diff renderizado v418 → v419 (%s B, sha16 %s) foi à "
                  "gerência c1 para leitura antes do push.")
                 % (h["espera_manifesto"][:16], h["run_e03"][:16], h["secoes_bak"][:16], h["secoes_cfg"][:16], h["ajustar"][:16],
                    h["run_e08_parou"][:16], h["run_e09"][:16], pt(n["readme"]), h["readme"][:16], pt(n["diff"]), h["diff"][:16]),
         "sources": art("espera_manifesto", "espera_script", "run_e03", "run_e08_parou", "secoes_bak", "secoes_cfg", "ajustar", "run_e09",
                        "readme", "diff", "medir")},
        {"id": "v419_pendencias_23dez_r3", "kind": "pending", "statute": "OPEN",
         "text": ("Ao lado de v419_pendencias_23dez_r2. Os itens 1 (a palavra do operador sobre o B(n)) e 2 (o E03 ao E09 e o diff à c1) foram "
                  "feitos. Pendente: (1) a leitura da gerência c1 do diff do README renderizado; depois dela, executar --publicar; se ela pedir "
                  "ajuste, aplicar e remedir antes. (2) O complemento do cofre, quando a c1 mandar o tamanho e o sha16: as NOTAS finais e as "
                  "pastas revisao_da_semantica_da_custodia (7) e revisao_do_readme_da_custodia (6). (3) O Zenodo, ato do operador. (4) O aviso "
                  "006 ao Codex. (5) O commit «ferramentas» dos ajustes de ferramenta (readme_pinado.py, espelho.py) e o registro do ajuste de "
                  "secoes_fatias.json, que fica fora do git. (6) A rota custodia.v419, o depósito na fila e a transição de fechamento. (7) Os "
                  "filmes do Um, só com a palavra direta do operador."),
         "sources": art("ordem", "diff")},
    ]
    ref = str(REF)
    cur = acom({"operation": "get", "reference": ref})
    rev = cur.get("revision")
    flow0 = cur["p"]
    handles = list(flow0["handles"])
    if not handles:
        raise SystemExit("PARAR: handles vazios (não se apaga handle)")
    g1 = ('tools\\custodiar.py executar --versao v419 --sessao "site da Central" --ator claude-site-custodia %s')
    novos = [
        {"id": "gravar-bn-dispensado-v419-20261223_1446", "cmd": "work\\custodia_v419_23dez\\gravar_bn_dispensado_v419.py --alcance so_v419 --gravar",
         "recibo": str(F["bn"]), "recibo_sha256": h["bn"], "resultado": "BN_DISPENSADO_v419.json gravado; a fala, gravada pela c1, não foi regravada",
         "started": "2026-12-23T14:46:00-03:00", "status": "returned", "no_repeat": True},
        {"id": "fontes-readme-em-espera-v419-20261223_1447", "cmd": "work\\custodia_v419_23dez\\fontes_readme_em_espera_v419.py guardar|repor --fazer",
         "recibo": str(F["espera_manifesto"]), "recibo_sha256": h["espera_manifesto"],
         "resultado": "três fontes guardadas antes do E03 e repostas depois, com os sha16 conferidos pela c1", "started": "2026-12-23T14:47:00-03:00",
         "status": "returned", "no_repeat": True},
        {"id": "g1-executar-v419-E03-20261223_144755", "cmd": g1 % "--so E03", "log": str(W / "g1_executar_E03.log"),
         "recibo": str(F["run_e03"]), "recibo_sha256": h["run_e03"], "resultado": "código 5: E03 ok (519,9 s); só decisões do operador abertas",
         "started": "2026-12-23T14:47:55-03:00", "status": "returned", "no_repeat": False},
        {"id": "g1-executar-v419-ate-E09-20261223_145702", "cmd": g1 % "--ate E09", "log": str(W / "g1_executar_E04_E09.log"),
         "recibo": str(F["run_e08_parou"]), "recibo_sha256": h["run_e08_parou"],
         "resultado": "código 20: E04, E05 e E06 ok; E08 parou em gerar_secoes.py (marcador 02/4 ausente)", "started": "2026-12-23T14:57:02-03:00",
         "status": "returned", "no_repeat": False},
        {"id": "ajustar-marcadores-secoes-v419-20261223_145953", "cmd": "work\\custodia_v419_23dez\\ajustar_marcadores_secoes_v419.py --aplicar",
         "recibo": str(F["secoes_cfg"]), "recibo_sha256": h["secoes_cfg"], "resultado": "dois marcadores ajustados (02/4 início, 04/3 fim); backup ao lado",
         "started": "2026-12-23T14:59:53-03:00", "status": "returned", "no_repeat": True},
        {"id": "g1-executar-v419-ate-E09-20261223_150000", "cmd": g1 % "--ate E09", "log": str(W / "g1_executar_E04_E09_r2.log"),
         "recibo": str(F["run_e09"]), "recibo_sha256": h["run_e09"], "resultado": "código 5: E08 ok (106,4 s), E08B NA, E09 ok; só decisões do operador abertas",
         "started": "2026-12-23T15:00:00-03:00", "status": "returned", "no_repeat": False},
    ]
    ids = {x.get("id") for x in handles}
    for x in novos:
        if x["id"] not in ids:
            handles.append(x)
    flow = {"phase": "custodia_v419_e09_ok_aguarda_leitura_c1",
            "next_action": ("depois da leitura da gerência c1 do diff do README renderizado (DIFF_README_RENDERIZADO_v418_v419.diff, sha16 %s): "
                            "executar --publicar (commit e push do espelho, site, Central e o resto do plano); se ela pedir ajuste no README, "
                            "aplicar e remedir antes; o complemento das NOTAS no cofre quando a c1 mandar o tamanho e o sha16; depois, o Zenodo "
                            "(ato do operador), o aviso 006 ao Codex, o commit «ferramentas», a rota custodia.v419, o depósito na fila e a "
                            "transição de fechamento; filmes do Um só com a palavra direta do operador") % h["diff"][:16],
            "handles": handles}
    changes = {"records": records, "flow": flow}
    print("ACOM: revisão %s; fase atual %r; %d handles (+%d)" % (rev, flow0.get("phase"), len(handles), len(handles) - len(flow0["handles"])))
    print("relatórios:", {k: (v.get("codigo") if isinstance(v, dict) else None) for k, v in rel.items()})
    if "--aplicar" not in sys.argv:
        print(json.dumps(records, ensure_ascii=False)[:3200])
        print("MODO SECO: nada gravado (use --aplicar)")
        return 0
    ch_p = W / "acom_bn_e03_e09_v419_changes.json"
    ch_p.write_text(json.dumps(changes, ensure_ascii=False), encoding="utf-8")
    res = acom({"operation": "transition", "reference": ref, "expected_revision": rev, "event_id": EVENTO,
                "actor": {"id": ATOR, "kind": "agent"}, "changes_file": str(ch_p), "changes_sha256": sha(ch_p)})
    print("ACOM: revisão %s -> %s" % (rev, res.get("revision") or (res.get("receipt") or {}).get("revision")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
