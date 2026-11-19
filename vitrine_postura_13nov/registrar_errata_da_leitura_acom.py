# -*- coding: utf-8 -*-
"""Transição ACOM depois da errata da LEITURA do ½ (13/11/2026, claude-site-custodia). A revisão esperada é lida do project; os handles
vêm do get/project atual e são preservados. Sem --aplicar: mostra. Uso: python -X utf8 <este> [--aplicar]"""
import hashlib, json, subprocess, sys
from pathlib import Path

APLICAR = "--aplicar" in sys.argv
W = Path(r"C:\IALD\Central de Patentes\work\vitrine_postura_13nov")
REF = r"C:\IALD\MEMORIA_IALD\sessions\custodia_v411_1203b1f9.json"
SM = r"C:\IALD\MEMORIA_IALD\session_memory.py"


def acom(req):
    r = subprocess.run([r"C:\Python314\python.exe", "-X", "utf8", SM], input=json.dumps(req, ensure_ascii=False), capture_output=True, text=True, encoding="utf-8", errors="replace")
    try:
        return json.loads(r.stdout)
    except ValueError:
        sys.exit("o CLI do ACOM não devolveu JSON: %s" % (r.stdout + r.stderr)[-300:])


def art(*ps):
    return [{"kind": "artifact", "ref": str(p), "sha256": hashlib.sha256(Path(p).read_bytes()).hexdigest()} for p in ps]


d = acom({"operation": "project", "reference": REF})
assert d.get("ok") is True, d
txt = d["result"]["text"]
proj = json.loads(txt[txt.index("{"):])
rev = d["result"]["receipt"]["revision"]
handles = proj["flow"]["handles"]
print("revisão atual:", rev, "| fase:", proj["flow"]["phase"], "| handles:", handles)
records = [
    {"id": "e1_errata_da_leitura_do_meio", "kind": "fact", "statute": "REAL",
     "text": "ERRATA ao lado do registro p2 (em nome próprio da custódia): o verificador distinto mostrou que o 2ξR ESTÁ no cânone vigente (a dispersão do psíon ω² = m₀² + 2ξR com ξ = β, [INPUT, Tratado §3], em TGLExt/PontoZeroDoPsion e no artigo do um.py; esse 2 dá os 8,5074 meV pela segunda rota) e que o tema já estava no DESENHO (R82 [OPEN] Ψ escalar × Ψ_μ; R89). A classificação «a régua de Ψ não está fixada no cânone» não vale. A contagem de fatores vale.",
     "sources": art(W / "auditoria" / "VEREDITO_VERIFICADOR_LEITURA_DO_MEIO_13nov.md", W / "rodada_b" / "ERRATA_DA_LEITURA_DO_MEIO_13nov.md")},
    {"id": "p3_o_meio_depois_da_errata", "kind": "pending", "statute": "OPEN",
     "text": "Substitui o que o p2 pedia ao operador: NÃO escrever o ½ na vitrine; nenhuma errata do Artigo A agora (as duas minutas ficam como registro, não vão à assinatura); do operador, só se quiser, ratificar a nota datada do box (variante N1). Da gerência (v412): a forma do campo (R82; a cunhagem «dual … vetor cinético»; a lagrangiana fundadora) e a convivência das duas equações (Artigo A: ξ = 1/6, coeficiente 1; psíon: 2ξR com ξ = β).",
     "sources": art(W / "rodada_b" / "NOTA_DO_BOX_RASCUNHO_13nov.md", W / "rodada_b" / "LEIA_PRIMEIRO.md")},
]
flow = {"phase": "vitrine_rodada_a_publicada__o_meio_nao_sai__nota_do_box_aguarda_o_autor",
        "next_action": "se o operador ratificar a nota do box (N1): aplicar em index.html e i18n.js, verificador distinto, subir o site; quando o recibo do X diário existir, custodiar.py executar fecha o C19",
        "handles": handles}
ch = W / ("acom_t%d_changes_errata_da_leitura.json" % (rev + 1))
print(json.dumps({"records": [r["id"] for r in records], "flow": flow}, ensure_ascii=False)[:600])
if not APLICAR:
    print("MODO SECO")
    sys.exit(0)
ch.write_text(json.dumps({"records": records, "flow": flow}, ensure_ascii=False), encoding="utf-8")
req = {"operation": "transition", "reference": REF, "expected_revision": rev,
       "event_id": "claude-site-custodia-custodia-v411-13nov-t%d-errata-da-leitura-do-meio" % (rev + 1),
       "actor": {"id": "claude-site-custodia", "kind": "agent"}, "changes_file": str(ch), "changes_sha256": hashlib.sha256(ch.read_bytes()).hexdigest()}
d = acom(req)
print("ACOM transition: ok=%s | %s" % (d.get("ok"), json.dumps(d.get("result") or d, ensure_ascii=False)[:260]))
if d.get("ok") is not True:
    sys.exit("a transição ACOM falhou (falha visível)")
