# -*- coding: utf-8 -*-
"""Transição ACOM da custódia v419 (claude-site-custodia, 23/12/2026): as fontes do README aplicadas depois da revisão da gerência c1, e a
conferência dela do estado aplicado, sem ajuste novo; espera a palavra do operador sobre o B(n). Revisão esperada lida do get; handles preservados.
Hashes e tamanhos lidos dos arquivos. Sem --aplicar: só mostra."""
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
ACOM_CLI = Path(r"C:\IALD\MEMORIA_IALD\session_memory.py")
REF = CEN / "work" / "custodia_v413_preparo_20nov" / "SESSION_REFERENCE_claude-site-custodia.json"
ATOR = "claude-site-custodia"
EVENTO = "custodia-v419-readme-fontes-aplicadas-23dez"
STAMP = "20261223_131828"
F = {
    "ordem": CEN / "work" / "cunhagens_13out" / "OPERADOR_23dez_daqui_a_pouco_chegara_o_handoff_da_v419_atualize_tudo_verbatim.txt",
    "pedido_20dez": CEN / "work" / "cunhagens_13out" / "OPERADOR_20dez_v419_o_fechamento_de_p_np_fronteira_igual_linguagem_incorporar_tudo_e_a_constante_da_luz_no_readme_verbatim.txt",
    "revisao_c1": W / "REVISAO_C1_README_v419_23dez.txt",
    "conferencia_c1": W / "CONFERENCIA_C1_README_APLICADO_v419_23dez.txt",
    "parte": TB / "tools" / "readme_pinado" / "readme_partes" / "luz_e_lorentz.md",
    "decisao": CEN / "work" / "custodia_G1" / "decisoes" / "TETO_README_v3_23dez.json",
    "readme_pinado": CEN / "tools" / "custodia_g1" / "readme_pinado.py",
    "espelho": CEN / "tools" / "custodia_g1" / "espelho.py",
    "espelho_bak": CEN / "tools" / "custodia_g1" / ("espelho.py.bak_%s_readme_v419" % STAMP),
    "template": TB / "tools" / "readme_pinado" / "readme_template.md",
    "p_igual_np": TB / "tools" / "readme_pinado" / "readme_partes" / "p_igual_np.md",
    "diff_fontes": W / "DIFF_FONTES_README_v419.diff",
    "aplicar": W / "aplicar_readme_v419.py",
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
    n = {k: p.stat().st_size for k, p in F.items()}
    esp = F["espelho"].read_bytes()
    if b"TETO_README = 98304" not in esp or esp.count(b"\r\n") != esp.count(b"\n"):
        raise SystemExit("PARAR: o espelho.py não está com TETO_README = 98304 em CRLF inteiro")
    if b"TETO = 98304" not in F["readme_pinado"].read_bytes():
        raise SystemExit("PARAR: o readme_pinado.py não está com TETO = 98304")
    if b"{{parte:luz_e_lorentz}}" not in F["template"].read_bytes():
        raise SystemExit("PARAR: o template não tem a parte luz_e_lorentz")
    conf = F["conferencia_c1"].read_text(encoding="utf-8")
    if not conf.startswith("Gerência c1: conferi o estado aplicado das fontes do README e está certo; não há ajuste novo"):
        raise SystemExit("PARAR: a conferência da c1 não é a esperada")
    if "revisao_do_readme_da_custodia (6 arquivos" not in conf or "revisao_da_semantica_da_custodia (7 arquivos)" not in conf:
        raise SystemExit("PARAR: a conferência da c1 não nomeia as duas pastas do complemento")
    art = lambda *ks: [{"kind": "artifact", "ref": str(F[k]), "sha256": h[k]} for k in ks]
    records = [
        {"id": "v419_readme_fontes_aplicadas_23dez", "kind": "fact", "statute": "REAL",
         "text": ("Custódia v419, 23/12/2026: as fontes do README foram aplicadas depois da revisão da gerência c1 (de acordo, com três ajustes; "
                  "sha16 %s). A c1 conferiu o estado aplicado e não pediu ajuste novo (sha16 %s). A parte nova luz_e_lorentz.md (%s B, sha16 %s) "
                  "é verbatim do handoff: a seção da constante da luz e da assinatura de Lorentz, que o operador pediu em 20/12 (sha16 %s). O teto do "
                  "README passou de 81.920 para 98.304 bytes em readme_pinado.py (sha16 %s) e espelho.py (sha16 %s); a decisão é "
                  "TETO_README_v3_23dez.json (sha16 %s). O template ganhou a parte (sha16 %s), e p_igual_np.md passou a nomear AFronteira "
                  "(sha16 %s); o diff das fontes tem sha16 %s. Incidente: a primeira aplicação regravou o espelho.py, que é todo CRLF, em LF. "
                  "O arquivo foi refeito nos bytes CRLF, com as duas trocas, e conferido contra o backup (sha16 %s); o script de aplicação recebeu "
                  "um AO LADO (sha16 %s). O README real só se mede depois do E03.")
                 % (h["revisao_c1"][:16], h["conferencia_c1"][:16], format(n["parte"], ",").replace(",", "."), h["parte"][:16], h["pedido_20dez"][:16], h["readme_pinado"][:16],
                    h["espelho"][:16], h["decisao"][:16], h["template"][:16], h["p_igual_np"][:16], h["diff_fontes"][:16], h["espelho_bak"][:16],
                    h["aplicar"][:16]),
         "sources": art("revisao_c1", "conferencia_c1", "pedido_20dez", "parte", "decisao", "readme_pinado", "espelho", "espelho_bak", "template",
                        "p_igual_np", "diff_fontes", "aplicar")},
        {"id": "v419_pendencias_23dez_r2", "kind": "pending", "statute": "OPEN",
         "text": ("Ao lado de v419_pendencias_23dez, cujo item 2 (a revisão do README) foi feito. Pendente: (1) a palavra do operador sobre publicar "
                  "a v419 sem o B(n), perguntada em 23/12 às 11h16 e às 12h50; sem ela, o E03 não roda. (2) Depois do E03 ao E09 locais, o diff do "
                  "README renderizado (v418 → v419) vai à gerência c1 antes do push. Se o README passar de 98.304 bytes, a medida vai à c1, sem "
                  "tirar o resumo nem subir o teto. (3) O complemento do cofre, quando a c1 mandar o tamanho e o sha16 das NOTAS: as "
                  "NOTAS_DA_MONTAGEM_v419.md finais e as pastas revisao_da_semantica_da_custodia (7 arquivos) e revisao_do_readme_da_custodia "
                  "(6 arquivos). (4) O Zenodo, ato do operador. (5) O aviso 006 ao Codex. (6) Os filmes do Um, só com a palavra direta do operador."),
         "sources": art("ordem", "conferencia_c1")},
    ]
    ref = str(REF)
    cur = acom({"operation": "get", "reference": ref})
    rev = cur.get("revision")
    flow0 = cur["p"]
    handles = list(flow0["handles"])
    if not handles:
        raise SystemExit("PARAR: handles vazios (não se apaga handle)")
    novo = {"id": "aplicar-readme-v419-%s" % STAMP,
            "cmd": "work\\custodia_v419_23dez\\aplicar_readme_v419.py --aplicar",
            "recibo": str(F["decisao"]), "recibo_sha256": h["decisao"],
            "resultado": ("fontes do README aplicadas: TETO 98304 nas duas ferramentas, a parte luz_e_lorentz.md e AFronteira no espelho; o espelho.py "
                          "refeito em CRLF à parte; conferido pela gerência c1"),
            "started": "2026-12-23T13:18:28-03:00", "status": "returned", "no_repeat": True}
    if not any(x.get("id") == novo["id"] for x in handles):
        handles.append(novo)
    flow = {"phase": "custodia_v419_readme_aplicado_aguarda_bn",
            "next_action": ("com a palavra do operador sobre o B(n): gravar_bn_dispensado_v419.py (seco, depois --gravar, com o alcance da resposta), "
                            "rodar o E03 ao E09 localmente, medir o README real e mandar à gerência c1 o diff renderizado (v418 → v419); depois da "
                            "leitura dela, executar --publicar; o complemento das NOTAS no cofre quando a c1 mandar o tamanho e o sha16; filmes do Um "
                            "só com a palavra direta do operador"),
            "handles": handles}
    changes = {"records": records, "flow": flow}
    print("ACOM: revisão %s; fase atual %r; %d handles (+%d)" % (rev, flow0.get("phase"), len(handles), len(handles) - len(flow0["handles"])))
    if "--aplicar" not in sys.argv:
        print(json.dumps(records, ensure_ascii=False)[:2600])
        print("MODO SECO: nada gravado (use --aplicar)")
        return 0
    ch_p = W / "acom_readme_aplicado_v419_changes.json"
    ch_p.write_text(json.dumps(changes, ensure_ascii=False), encoding="utf-8")
    res = acom({"operation": "transition", "reference": ref, "expected_revision": rev, "event_id": EVENTO,
                "actor": {"id": ATOR, "kind": "agent"}, "changes_file": str(ch_p), "changes_sha256": sha(ch_p)})
    print("ACOM: revisão %s -> %s" % (rev, res.get("revision") or (res.get("receipt") or {}).get("revision")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
