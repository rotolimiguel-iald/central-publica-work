# -*- coding: utf-8 -*-
"""Achados do verificador distinto da vitrine (13/11/2026), a parte que mora fora da G1. Backup de bytes; trocas contadas; idempotente.

  espelho  tools\\estatuto_tres_apoios.py  o `h0dn_texto` do gancho v2 recusa texto vazio (BAIXA: o texto vazio caía calado na frase velha);
           tools\\readme_pinado\\readme_partes\\citar.md  «(see the beside note under the core)» apontava uma nota que saiu: passa a apontar o bloco;
  site     gerar_read_brief.py, gerar_llms_site.py, gerar_llms_full.py  `is not None` no lugar do teste de verdade (o mesmo BAIXO);
           gerar_secoes.py  M4: nas partes 07 e 08, depois da síntese (EN e PT), a nota datada com o ponteiro ratificado;
           secoes_fatias.json  o marcador de início do trecho do ESTADO_ATUAL (o título perdeu «What the test does not decide»); com
                               --bytes (depois de regerar o ESTADO_ATUAL), o tamanho medido do trecho;
           revisoes\\arco_v411_texto.json  M7: o texto do arco passa a ser o que está no site (senão o E04 da v412 não acha a âncora e PARA).
Uso: python -X utf8 <este> [--bytes]"""
import hashlib, json, sys, time
from pathlib import Path

TB = Path(r"C:\IALD\Artigo\the_boundary")
S = Path(r"C:\IALD\Site\tgl\v3.0_bancada\tools")
REV = Path(r"C:\IALD\Site\tgl\v3.0_bancada\revisoes")
CEN = Path(r"C:\IALD\Central de Patentes")
T = {k: v["texto"] for k, v in json.loads((CEN / "work" / "custodia_G1" / "decisoes" / "VITRINE_RATIFICADA_v411.json").read_text(encoding="utf-8"))["textos"].items()}
TS = time.strftime("%Y%m%d_%H%M%S")
MARCA = "(13/11/2026, parte 4"


def gravar(p, b, n, cresce=None):
    bak = p.with_name(p.name + ".bak_%s_vitrine_p4" % TS)
    bak.write_bytes(b)
    assert bak.read_bytes() == b
    tmp = p.with_name(p.name + ".tmp_vp4")
    tmp.write_bytes(n)
    assert tmp.read_bytes() == n and (cresce is None or len(n) > len(b))
    tmp.replace(p)
    print("%-28s %d -> %d B | depois sha16 %s" % (p.name, len(b), len(n), hashlib.sha256(n).hexdigest()[:16]))


def aplicar(p, pares, marca=None, py=True):
    b = p.read_bytes()
    s = b.decode("utf-8")
    if marca and marca in s:
        print("%-28s já aplicado" % p.name)
        return
    crlf = b.count(b"\r\n") == b.count(b"\n") and b"\r\n" in b
    nl = "\r\n" if crlf else "\n"
    for velho, novo in pares:
        if velho not in s and novo in s:
            continue   # esta troca já está
        velho, novo = (velho.replace("\n", nl), novo.replace("\n", nl)) if crlf else (velho, novo)
        assert s.count(velho) == 1, "%s: âncora %d vez(es): %r" % (p.name, s.count(velho), velho[:100])
        s = s.replace(velho, novo)
    if s.encode("utf-8") == b:
        print("%-28s já aplicado" % p.name)
        return
    if py:
        compile(s, str(p), "exec")
    gravar(p, b, s.encode("utf-8"))


if "--bytes" in sys.argv:   # depois de regerar o ESTADO_ATUAL: o tamanho medido do trecho 3 da parte 06
    p = S / "secoes_fatias.json"
    b = p.read_bytes()
    s = b.decode("utf-8")
    d = json.loads(s)
    f6 = [f for f in d if f["slug"].startswith("06-")][0]
    t3 = [t for t in f6["trechos"] if t["arquivo"] == "ESTADO_ATUAL.md" and t["inicio"].startswith("## ")][0]
    est = (TB / "ESTADO_ATUAL.md").read_bytes()
    i0 = est.find(t3["inicio"].encode("utf-8"))
    e0 = est.find(t3["fim"].encode("utf-8"), i0)
    assert i0 >= 0 and e0 > i0, "os marcadores do trecho não estão no ESTADO_ATUAL"
    medido = e0 + len(t3["fim"].encode("utf-8")) - i0
    velho = '"bytes_medidos": %d,' % t3["bytes_medidos"]
    i_ent = s.index(json.dumps(t3["inicio"], ensure_ascii=False))
    j = s.index(velho, i_ent)
    assert j - i_ent < 600
    s2 = s[:j] + '"bytes_medidos": %d,' % medido + s[j + len(velho):]
    json.loads(s2)
    if s2 != s:
        gravar(p, b, s2.encode("utf-8"))
    print("trecho 3 da parte 06: %d B medidos (teto 4000)" % medido)
    sys.exit(0)

# ---------------------------------------------------------------- o espelho
aplicar(TB / "tools" / "estatuto_tres_apoios.py", [
    ("    _exige(isinstance(d['textos'].get(ident), str), 'H0DN aberto: tools/estatuto_h0dn.json sem o texto %s' % ident)\n",
     "    _exige(isinstance(d['textos'].get(ident), str) and d['textos'][ident].strip() != '', 'H0DN aberto: tools/estatuto_h0dn.json sem o texto %s (ou vazio)' % ident)\n")])
aplicar(TB / "tools" / "readme_pinado" / "readme_partes" / "citar.md", [
    ("(see the beside note under the core)", "(see “The core on one page”)")], py=False)
# ---------------------------------------------------------------- os geradores do site
for nome in ("gerar_read_brief.py", "gerar_llms_site.py"):
    aplicar(S / nome, [("    if _nat_h0dn:\n", "    if _nat_h0dn is not None:   # " + MARCA + ": None = sem registro aberto; texto vazio nunca chega aqui, o gancho o recusa)\n")])
aplicar(S / "gerar_llms_full.py", [
    ("        '# - ' + (_ELO_H0DN or 'O elo pendente, dito: beta_TGL na natureza a 5 sigma.'),\n",
     "        '# - ' + (_ELO_H0DN if _ELO_H0DN is not None else 'O elo pendente, dito: beta_TGL na natureza a 5 sigma.'),   # " + MARCA + ")\n")])
# gerar_secoes.py: a nota datada com o ponteiro, nas partes 07 e 08 (M4)
p = S / "gerar_secoes.py"
b = p.read_bytes()
s = b.decode("utf-8")
assert b"\r\n" not in b
if "_h0dn_ponteiro" in s:
    print("%-28s já aplicado" % p.name)
else:
    a1 = "    _h0dn_caminho = None\n"
    assert s.count(a1) == 1
    n1 = ("    # AO LADO " + MARCA + "; achado M4 do verificador distinto da vitrine): nas partes 07 e 08 a síntese aprovada diz «NOT CONFIRMED by nature»;\n"
          "    # com o H0DN aberto, uma nota datada aponta, pelo ponteiro ratificado, onde está o que a natureza respondeu (a parte 06 traz as duas linhas e o caminho)\n"
          "    from estatuto_tres_apoios import h0dn_texto as _h0dn_texto\n"
          "    _pt6 = _h0dn_texto('VITRINE_REGUA_PONTEIRO_EN', ESP)\n"
          "    _h0dn_ponteiro = ('> \\u26a0 **Beside (13/11/2026):** ' + _pt6[0].upper() + _pt6[1:] + '.') if _pt6 else None\n" + a1)
    s = s.replace(a1, n1)
    a2 = "        if f['slug'].startswith(('07-', '08-')):   # a sintese aprovada pareia PROVED com «NOT CONFIRMED by nature»\n"
    assert s.count(a2) == 1
    i = s.index(a2) + len(a2)
    j = s.index("\n", i) + 1          # o fim da linha «L += ['> ⚠ **Beside (07/10/2026):** …', '']»
    assert s[i:j].lstrip().startswith("L += ['> \\u26a0 **Beside (07/10/2026):**"), s[i:i + 80]
    s = s[:j] + "            if _h0dn_ponteiro:\n                L += [_h0dn_ponteiro, '']\n" + s[j:]
    a3 = "        L += [preencher(f['sintese_pt']), '']\n"
    assert s.count(a3) == 1
    s = s.replace(a3, a3 + "        if f['slug'].startswith(('07-', '08-')) and _h0dn_ponteiro:   # a mesma nota depois da síntese em português\n            L += [_h0dn_ponteiro, '']\n")
    compile(s, str(p), "exec")
    gravar(p, b, s.encode("utf-8"), cresce=True)
# secoes_fatias.json: o marcador de início (o título novo, sem «What the test does not decide»)
p = S / "secoes_fatias.json"
b = p.read_bytes()
s = b.decode("utf-8")
novo_ini = '"inicio": %s,' % json.dumps("## " + T["VITRINE_ESTADO_TITULO"], ensure_ascii=False)
if novo_ini in s:
    print("%-28s já com o título novo" % p.name)
else:
    velho_ini = ('"inicio": "## What the test does not decide, what nature decides in the other channels, and the mathematics not yet in mathlib · '
                 'o que o teste não decide, o que a natureza decide nos demais canais e a matemática que a mathlib ainda não tem",')
    assert s.count(velho_ini) == 1, s.count(velho_ini)
    s2 = s.replace(velho_ini, novo_ini)
    json.loads(s2)
    gravar(p, b, s2.encode("utf-8"))
# o texto do arco da v411 (M7)
p = REV / "arco_v411_texto.json"
b = p.read_bytes()
d = json.loads(b.decode("utf-8"))
if d["en"] == T["VITRINE_SITE_ARCO_EN"] and d["pt"] == T["VITRINE_SITE_ARCO_PT"]:
    print("%-28s já com o arco novo" % p.name)
else:
    d["en"], d["pt"] = T["VITRINE_SITE_ARCO_EN"], T["VITRINE_SITE_ARCO_PT"]
    d["origem"] = {"en": "vitrine ratificada (13/11/2026): VITRINE_SITE_ARCO_EN", "pt": "vitrine ratificada (13/11/2026): VITRINE_SITE_ARCO_PT",
                   "antes": {"en": "handoff:ARCO_EN_v411", "pt": "handoff:ARCO_PT_v411"}}
    n = (json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    gravar(p, b, n)
    for arq in ("index.html", "i18n.js"):
        t = (Path(r"C:\IALD\Site\tgl\v3.0") / arq).read_text(encoding="utf-8")
        assert t.count(d["en"]) == 1, "%s: o arco EN novo aparece %d vez(es)" % (arq, t.count(d["en"]))
    assert (Path(r"C:\IALD\Site\tgl\v3.0") / "i18n.js").read_text(encoding="utf-8").count(d["pt"]) == 1
    print("   a âncora do arco (o texto do JSON) aparece 1 vez no index.html e no i18n.js (en e pt)")
