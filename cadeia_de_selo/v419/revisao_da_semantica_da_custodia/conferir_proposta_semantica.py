# -*- coding: utf-8 -*-
"""conferir_proposta_semantica.py <proposta.json> <core_v418.json> <core_v419.json> <rev0_no_cofre.json>
Read only. Checks what the custody's proposal of the semantics rev1 states, against the two cores:
  1. each segment of verdict_deve_conter is a whole segment of the verdict of its block in the v419 core;
  2. each item of nao_se_afirma_extra is, verbatim, an item of the negations of its block in the v419 core, and how many items of
     the core the proposal leaves out;
  3. the segments said to be only in one version are exactly the set difference of the two verdicts of the changed record;
  4. the keys of the changed record that differ between the two cores;
  5. the rev0 hash the proposal names is the hash of the file given."""
import hashlib
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
prop = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
c18 = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
c19 = json.loads(Path(sys.argv[3]).read_text(encoding="utf-8"))
k18 = c18.get("core") if isinstance(c18.get("core"), dict) else c18
k19 = c19.get("core") if isinstance(c19.get("core"), dict) else c19
ok = True

print("1. verdict_deve_conter")
for bloco, d in prop["blocos"].items():
    r = k19.get(bloco)
    if not isinstance(r, dict):
        print("   %s: AUSENTE no core da v419" % bloco)
        ok = False
        continue
    segs = str(r.get("verdict") or "").split("__")
    falta = [s for s in d["verdict_deve_conter"] if s not in segs]
    print("   %s: %d segmentos pedidos, %d no veredito do core (%d segmentos ao todo); fora: %s | all_verified: %s"
          % (bloco, len(d["verdict_deve_conter"]), len(d["verdict_deve_conter"]) - len(falta), len(segs), falta, r.get("all_verified")))
    ok = ok and not falta
    if d.get("verdict_nao_deve_conter") or d.get("campos"):
        print("      (tem verdict_nao_deve_conter ou campos: ler)")

print("2. nao_se_afirma_extra")
por_bloco = {}
for item in prop["nao_se_afirma_extra"]:
    assert item.startswith("(v419, "), item[:40]
    bloco, texto = item[len("(v419, "):].split(") ", 1)
    por_bloco.setdefault(bloco, []).append(texto)
for bloco, textos in por_bloco.items():
    r = k19.get(bloco) or {}
    chave = next((k for k in ("nao_diz", "does_not_say", "nao_se_afirma") if isinstance(r.get(k), list)), None)
    neg = [str(x) for x in (r.get(chave) or [])]
    fora = [t for t in textos if t not in neg]
    sobra = [n for n in neg if n not in textos]
    print("   %s: chave do core '%s' com %d itens; a proposta traz %d; fora do core: %d; do core fora da proposta: %d"
          % (bloco, chave, len(neg), len(textos), len(fora), len(sobra)))
    for t in fora:
        print("      FORA DO CORE: %s" % t[:160])
    for n in sobra:
        print("      so' no core: %s" % n[:160])
    ok = ok and not fora

print("3. e 4. o registro mudado")
for m in prop["mudados_permitidos"]:
    nome = m["nome"]
    a, b = k18.get(nome) or {}, k19.get(nome) or {}
    sa, sb = str(a.get("verdict") or "").split("__"), str(b.get("verdict") or "").split("__")
    so18 = [s for s in sa if s not in sb]
    so19 = [s for s in sb if s not in sa]
    chave18 = next(k for k in m if k.startswith("segmentos_so_na_v418"))
    chave19 = next(k for k in m if k.startswith("segmentos_so_na_v419"))
    print("   %s: so' na v418 %s (proposta igual: %s); so' na v419 %s (proposta igual: %s)" % (nome, so18, so18 == m[chave18], so19, so19 == m[chave19]))
    dif = sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))
    print("   chaves que diferem: %s | a proposta nomeia, fora o veredito: %s" % (dif, m.get("outras_chaves_do_registro_mudadas")))
    print("   tem diz/limites/checks? v418 %s | v419 %s" % ([k for k in ("diz", "limites", "checks") if k in a], [k for k in ("diz", "limites", "checks") if k in b]))
    ok = ok and so18 == m[chave18] and so19 == m[chave19] and sorted(set(dif) - {"verdict"}) == sorted(m.get("outras_chaves_do_registro_mudadas") or [])

print("5. rev0")
h = hashlib.sha256(Path(sys.argv[4]).read_bytes()).hexdigest()
print("   %s | a proposta diz %s | igual: %s" % (h, prop.get("rev0_sha256"), h == prop.get("rev0_sha256")))
ok = ok and h == prop.get("rev0_sha256")

print("6. registros com veredito que diferem entre os dois cores, fora digitos (para ver se so' um mudou)")
import re
norm = lambda s: re.sub(r"[0-9a-f]{16,64}", "#", re.sub(r"\d+", "#", str(s)))   # noqa: E731
mud = []
for nome in sorted(set(k18) & set(k19)):
    a, b = k18[nome], k19[nome]
    if isinstance(a, dict) and isinstance(b, dict) and "verdict" in a and "verdict" in b and norm(a["verdict"]) != norm(b["verdict"]):
        mud.append(nome)
print("   %d: %s" % (len(mud), mud[:12]))
print("RESULTADO:", "CONFERE" if ok else "NAO CONFERE")
