# -*- coding: utf-8 -*-
"""conferir_proposta_readme.py <handoff.md> <parte luz_e_lorentz.md> <TETO...PROPOSTA.json> <pasta work da Central>
Read only. The manager's own check of the custody's README proposal:
  1. every body line of the new part is, verbatim, a line of the right block of the handoff (EN lines in EN blocks, PT in PT);
  2. section 2 comes whole, in both languages;
  3. which items of section 3 come, in both languages, and which sentence of its opening;
  4. the title of the first subsection is the title of the block without its number;
  5. the two speeches named in the ceiling decision are in the named files, byte by byte, and the files have the named sha256;
  6. where the handoff says whose the README text is."""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
hand = Path(sys.argv[1]).read_text(encoding="utf-8")
parte = Path(sys.argv[2]).read_text(encoding="utf-8")
teto = json.loads(Path(sys.argv[3]).read_text(encoding="utf-8"))
work = Path(sys.argv[4])
ok = True


def bloco(nome):
    m = re.search(r"<!-- INICIO_%s -->\n(.*?)\n<!-- FIM_%s -->" % (re.escape(nome), re.escape(nome)), hand, re.S)
    assert m, nome
    return [ln for ln in m.group(1).split("\n") if ln.strip()]


B = {(lg, sec): bloco("TEXTO_PUBLICO_README_%s_%s_v419" % (lg, sec))
     for lg in ("EN", "PT") for sec in ("CONSTANTE_DA_LUZ_CORTE_BETA", "PAR_EM_H4_LORENTZ_TRIPLO")}
for k, v in B.items():
    print("bloco %s %s: %d linhas (titulo, abertura e %d itens)" % (k[0], k[1], len(v), sum(1 for x in v if x.startswith("- "))))

linhas = [ln for ln in parte.split("\n") if ln.strip()]
titulos = [ln for ln in linhas if ln.startswith("#")]
final = [ln for ln in linhas if ln.startswith("*Verbatim from the handoff")]
corpo = [ln for ln in linhas if not ln.startswith("#") and not ln.startswith("*Verbatim from the handoff")]
print("parte: %d linhas nao vazias = %d titulos + %d de corpo + %d linha final" % (len(linhas), len(titulos), len(corpo), len(final)))

# 1. body lines, split by language at the "*PT —* " openings
achados = {k: [] for k in B}
fora = []
lingua = "EN"
sec_ordem = ["CONSTANTE_DA_LUZ_CORTE_BETA", "PAR_EM_H4_LORENTZ_TRIPLO"]
sec_i = -1
for ln in corpo:
    txt = ln
    if ln.startswith("*PT —* "):
        lingua, txt = "PT", ln[len("*PT —* "):]
    elif not ln.startswith("- "):
        lingua, sec_i = "EN", sec_i + 1
    sec = sec_ordem[sec_i]
    blk = B[(lingua, sec)]
    if txt in blk:
        achados[(lingua, sec)].append(blk.index(txt))
    else:
        # an opening may come cut to its first sentence
        ab = blk[1]
        if not txt.startswith("- ") and ab.startswith(txt) and txt.endswith("."):
            achados[(lingua, sec)].append(("abertura cortada", len(txt), len(ab)))
        else:
            fora.append((lingua, sec, txt[:120]))
print("1. linhas de corpo fora do bloco certo do handoff: %d" % len(fora))
for f in fora:
    print("   FORA:", f)
ok = ok and not fora

# 2. and 3.
for k, idx in achados.items():
    blk = B[k]
    itens_bloco = [i for i, x in enumerate(blk) if x.startswith("- ")]
    vieram = [itens_bloco.index(i) + 1 for i in idx if isinstance(i, int) and i in itens_bloco]
    abertura = [i for i in idx if (isinstance(i, int) and i == 1) or isinstance(i, tuple)]
    print("   %s %s: itens que vieram %s de %d; abertura: %s" % (k[0], k[1], vieram, len(itens_bloco), abertura))
    if k[1] == "CONSTANTE_DA_LUZ_CORTE_BETA":
        ok = ok and vieram == list(range(1, len(itens_bloco) + 1)) and abertura == [1]

# 4.
t_en = B[("EN", "CONSTANTE_DA_LUZ_CORTE_BETA")][0]
t_pt = B[("PT", "CONSTANTE_DA_LUZ_CORTE_BETA")][0]
print("4. titulo do bloco EN: %s | PT: %s" % (t_en, t_pt))
print("   titulos da parte:")
for t in titulos:
    print("   ", t[:200])
sem_num = lambda t: re.sub(r"^## \d+\. ", "", t)   # noqa: E731
esperado = "### %s · %s" % (sem_num(t_en), sem_num(t_pt))
print("   o titulo da primeira subsecao e' o do bloco sem o numero: %s" % (esperado in titulos))
ok = ok and esperado in titulos
print("   titulos do bloco da secao 3: EN %s | PT %s" % (B[("EN", "PAR_EM_H4_LORENTZ_TRIPLO")][0], B[("PT", "PAR_EM_H4_LORENTZ_TRIPLO")][0]))
print("   linha final da parte: %d caracteres; cita o sha16 do handoff lido agora (%s): %s"
      % (len(final[0]) if final else 0, hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest()[:16],
         bool(final) and hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest()[:16] in final[0]))

# 5.
for campo_arq, campo_sha, campo_fala in (("ordem", "ordem_sha256", "fala"), ("ordem_anterior", "ordem_anterior_sha256", "fala_anterior")):
    p = work.parent / teto[campo_arq]
    b = p.read_bytes()
    h = hashlib.sha256(b).hexdigest()
    dentro = teto[campo_fala].encode("utf-8") in b
    print("5. %s: %d B, sha256 igual ao nomeado: %s; a fala citada esta' nos bytes: %s" % (p.name[:70], len(b), h == teto[campo_sha], dentro))
    ok = ok and h == teto[campo_sha] and dentro

# 6.
for m in re.finditer(r"[^\n]{0,200}texto do README[^\n]{0,260}", hand):
    print("6. no handoff: ...%s..." % m.group(0))
print("   aspas angulares na decisao do teto (campos, e o que citam):")
for k, v in teto.items():
    if isinstance(v, str) and "«" in v:
        print("   %s: %s" % (k, re.findall(r"«[^»]*»", v)))
print("RESULTADO:", "CONFERE" if ok else "NAO CONFERE")
