# -*- coding: utf-8 -*-
"""ler_segunda_leitura_v419.py -- read-only: reads the result of the second independent read (workflow wf_3a4b8548-afb, the output file
given as argument 1) and writes a compact digest (argument 2): per batch, the reader's counts, and the CHECKER's standing findings
(veredito != OK) with evidence and proposed wording; the findings the checker refuted are only counted. Writes only argument 2."""
import json
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.dont_write_bytecode = True
src, dst = sys.argv[1], sys.argv[2]
with open(src, "rb") as f:
    data = json.loads(f.read())
res = data["result"]
out = []
tot_stand = 0
for b in res:
    key = b.get("batch")
    le = b.get("leitura") or {}
    co = b.get("conferencia")
    itens = le.get("itens") or []
    novos = le.get("achados_novos") or []
    flagged = [i for i in itens if i.get("veredito") != "OK"]
    out.append("=" * 110)
    out.append("LOTE %s | leitor: %d itens (%d OK, %d marcados), %d achados novos | erro: %s" % (
        key, len(itens), len(itens) - len(flagged), len(flagged), len(novos), b.get("error")))
    out.append("  examinado (leitor): " + (le.get("examinado") or "")[:600])
    if co is None:
        out.append("  conferencia: nenhuma (nada marcado)" if not flagged and not novos else "  conferencia: AUSENTE")
        continue
    citens = co.get("itens") or []
    stand = [i for i in citens if i.get("veredito") != "OK"]
    refuted = [i for i in citens if i.get("veredito") == "OK"]
    tot_stand += len(stand)
    out.append("  conferidor: %d itens; %d MANTIDOS, %d refutados; %d achados novos do conferidor" % (
        len(citens), len(stand), len(refuted), len(co.get("achados_novos") or [])))
    for i in stand:
        out.append("  -- MANTIDO [%s] %s" % (i.get("veredito"), i.get("id")))
        out.append("     texto: " + (i.get("texto_avaliado") or "")[:700])
        out.append("     evidencia: " + (i.get("evidencia") or "")[:900])
        out.append("     proposta: " + (i.get("proposta") or "")[:1400])
    for i in refuted:
        out.append("  -- refutado: %s" % i.get("id"))
    for a in co.get("achados_novos") or []:
        out.append("  -- NOVO DO CONFERIDOR em %s: %s" % (a.get("onde"), (a.get("problema") or "")[:500]))
        out.append("     frase: " + (a.get("frase") or "")[:500])
        out.append("     evidencia: " + (a.get("evidencia") or "")[:700])
        out.append("     proposta: " + (a.get("proposta") or "")[:1000])
out.append("=" * 110)
out.append("TOTAL MANTIDOS PELOS CONFERIDORES: %d" % tot_stand)
with open(dst, "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out) + "\n")
print("ok", dst, "mantidos", tot_stand)
