# -*- coding: utf-8 -*-
"""Controle dos DOIS lados pedido pela gerência c1 (13/11/2026) antes do commit do registro do Zenodo da v411: a F67 tem de DISPARAR sobre a
forma ASCII do painel posta no resumo do CITATION.cff. Só leitura. Mede, no arquivo como está no disco (linhas dobradas do YAML) e no resumo
desdobrado: (1) o GATILHO casa e o texto é ligado ao teste; (2) com tudo no lugar, 0 violações; (3) sem a linha das Cefeidas livres, REPROVA
(cefeidas_livres_com_o_numero); (4) sem cada uma das outras quatro marcas, REPROVA com a regra certa; (5) «sigma» por extenso não tira o
gatilho (o gatilho deste texto é «proved in nature», não o Z). Grava o recibo ao lado. Uso: python -X utf8 <este>"""
import hashlib, json, re, sys, time
from pathlib import Path

sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import h0dn  # noqa: E402

CFF = Path(r"C:\IALD\Artigo\the_boundary\CITATION.cff")
OUT = Path(r"C:\IALD\Central de Patentes\work\zenodo_v411_13nov\CONTROLE_F67_RESUMO_CITATION_13nov.json")
t = CFF.read_text(encoding="utf-8")
m = re.search(r"^abstract: >\n((?:  [^\n]*\n)+)", t, re.M)
bruto = m.group(1)                                            # como está no arquivo (linhas dobradas)
plano = " ".join(x.strip() for x in bruto.splitlines())       # como o YAML o entrega
res, ok = {"quando": time.strftime("%Y-%m-%dT%H:%M:%S"), "cff_sha256": hashlib.sha256(CFF.read_bytes()).hexdigest(), "casos": []}, True


def caso(nome, cond, det=""):
    global ok
    ok &= bool(cond)
    res["casos"].append({"caso": nome, "ok": bool(cond), "detalhe": str(det)[:300]})
    print("  %s %s %s" % ("ok   " if cond else "FALHA", nome, ("| " + str(det)[:200]) if det and not cond else ""))


for rot, txt in (("arquivo (linhas dobradas)", bruto), ("resumo desdobrado", plano), ("o CITATION.cff inteiro", t)):
    blocos_com_gatilho = [b for b in h0dn.blocos(txt) if re.search(h0dn._GATILHO, b, re.I) and re.search(h0dn._LIGADO, b, re.I)]
    caso("%s: o gatilho da F67 casa e o bloco é ligado ao teste (%d bloco)" % (rot, len(blocos_com_gatilho)), len(blocos_com_gatilho) >= 1)
    g = re.search(h0dn._GATILHO, txt, re.I)
    caso("%s: o que casou no gatilho é «proved in nature»" % rot, g and re.sub(r"\s+", " ", g.group(0)).lower() == "proved in nature", g and g.group(0))
    caso("%s: com tudo no lugar, 0 violações" % rot, h0dn.f67(txt) == [], h0dn.f67(txt))
CORTES = [
    ("sem a linha das Cefeidas livres", r"\s*Beside\s+it:\s+free\s+Cepheids\s+4\.38\s+sigma,\s+below\s+5\.", "cefeidas_livres_com_o_numero"),
    ("sem «under the published error model»", r",\s+under\s+the\s+published\s+error\s+model", "modelo_publicado"),
    ("sem «validity, not creditation»", r"\s*\(validity,\s+not\s+creditation\)", "validade_nao_creditacao"),
    ("sem «Retrodiction»", r"Retrodiction\s+without\s+fit,\s+amended\s+after\s+the\s+guard;\s+", "retrodicao"),
    ("sem «not blind»", r"not\s+blind\.", "nao_cego"),
]
for rot, txt in (("arquivo", bruto), ("desdobrado", plano)):
    for nome, rx, regra in CORTES:
        cortado, n = re.subn(rx, " ", txt, count=1)
        v = [r for r, _ in h0dn.f67(cortado)]
        caso("%s, %s: cortou 1 vez e REPROVA com «%s»" % (rot, nome, regra), n == 1 and len(v) == 1 and regra in v[0].split(":", 1)[1].split(","), (n, v))
# «sigma» por extenso: o Z com cifrão/sigma não é o gatilho deste texto; tirar «proved in nature» tira o gatilho (controle do limite, dito)
sem_gat = re.sub(r"beta_TGL\s+proved\s+in\s+nature\s+at\s+6\s+sigma", "beta_TGL read at 6 sigma", plano)
caso("limite dito: sem «proved in nature» este texto NÃO dispara a F67 (o gatilho não lê «6.11 sigma against ratio 1»)", h0dn.f67(re.sub(r"\s*Beside\s+it:[^.]*\.", "", sem_gat)) == [])
res["ok"] = ok
res["nota"] = ("o painel ratificado dispara a F67 pela frase «proved in nature»; a forma «N sigma against ratio 1» sozinha não é gatilho "
               "(mesma classe do «$Z$» de 12/11): fica dito para a lista da v412 da gerência")
OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("RESULTADO:", "ok" if ok else "FALHA", "| recibo", OUT.name, hashlib.sha256(OUT.read_bytes()).hexdigest()[:16])
sys.exit(0 if ok else 1)
