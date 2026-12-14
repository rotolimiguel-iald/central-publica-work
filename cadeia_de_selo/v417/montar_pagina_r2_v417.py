# -*- coding: utf-8 -*-
"""montar_pagina_r2_v417.py -- the R2 drafts of the v417 page (pt and en): the R1 drafts with the sections 9 to 13 of R1 renumbered
after the new ones (headings and every cross-reference «seção N» / «section N»), the new sections inserted, one more item in sections 7
and 8, more items in the open list, and one more sentence in the summary, in the gate section and in «what this text does not say». The
new text comes from SECOES_NOVAS_v417_{pt,en}.md (blocks marked @@NAME). The bench numbers are placeholders {B:<id>} or {B:<id>:<digits>}
in the new text, filled here from bancadas\\BANCADAS_v417.json (each number read from a committed result file), never typed.
Also updates TEXTO_DO_REGISTRO_v417.json (backup of bytes first): the sections whose items the register says, the section of the
readings, the section of the benches, the verdict suffix, the limits and what it does not say.
Then checks: every house module of PEDRAS_v417.json is named in a list «(módulo(s) ...)» of the pt draft and «(module(s) ...)» of the
en draft, and every name in such a list is a house module; every name in backticks in the NEW text is a declaration found in the clean
sources of the house; the two languages cite the same names and the same bench numbers.
usage: python -I -B -X utf8 montar_pagina_r2_v417.py"""
import datetime
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "o_que_fica_claro_v417")
rd = lambda p: open(p, "rb").read().decode("utf-8").replace("\r\n", "\n")
sha = lambda b: hashlib.sha256(b).hexdigest()
P = json.load(open(os.path.join(HERE, "PEDRAS_v417.json"), encoding="utf-8"))
CASA = [s["modulo"] for s in P["pedras"]]
BP = os.path.join(HERE, "bancadas", "BANCADAS_v417.json")
BAN = json.load(open(BP, encoding="utf-8"))
USADOS = {}


def numero(lg, m):
    """{B:id} or {B:id:digits}: the value of the digest, written for the language (decimal comma in pt)."""
    k, dig = m.group(1), m.group(2)
    assert k in BAN["numeros"], ("bench number not in the digest", k)
    v = BAN["numeros"][k]["valor"]
    if isinstance(v, bool) or isinstance(v, (list, dict)):
        raise AssertionError(("bench value is not a number or a short text", k, v))
    if isinstance(v, str):
        assert dig is None and re.fullmatch(r"[0-9/ ]+", v), (k, v)
        s = v
    elif dig is not None:
        s = "%.*f" % (int(dig), float(v))
        if lg == "pt":
            s = s.replace(".", ",")
    else:
        assert isinstance(v, int), ("a non-integer bench value needs the number of digits", k, v)
        s = str(v)
    USADOS.setdefault(lg, {})[m.group(0)] = s
    return s


def blocos(t):
    out, k = {}, None
    for ln in t.split("\n"):
        if ln.startswith("@@"):
            k = ln[2:].strip(); out[k] = []
        elif k is not None:
            out[k].append(ln)
    return {k: "\n".join(v).strip("\n") for k, v in out.items()}


def montar(lg):
    sec, Sec = ("seção", "Seção") if lg == "pt" else ("section", "Section")
    r1 = rd(os.path.join(D, "RASCUNHO_O_QUE_FICA_CLARO_v417_R1%s.md" % ("" if lg == "pt" else "_en")))
    bruto = rd(os.path.join(D, "SECOES_NOVAS_v417_%s.md" % lg))
    B = blocos(re.sub(r"\{B:([A-Za-z0-9_.]+)(?::(\d))?\}", lambda m: numero(lg, m), bruto))
    assert set(B) == {"RESUMO", "BULLET_7", "BULLET_8", "SECOES", "ABERTO", "NAO_DIZ", "GATE"}, sorted(B)
    novas = [int(x) for x in re.findall(r"(?m)^## (\d+)\.", B["SECOES"])]
    assert novas == list(range(9, 9 + len(novas))) and novas, novas
    desloca = len(novas)
    # renumber the old sections 9..13 and every reference to them
    n_ref = [0]

    def ref(m):
        n = int(m.group(2))
        if 9 <= n <= 13:
            n_ref[0] += 1
            return "%s %d" % (m.group(1), n + desloca)
        return m.group(0)

    t = re.sub(r"\b(%s|%s) (\d+)\b" % (sec, Sec), ref, r1)
    n_head = [0]

    def head(m):
        n = int(m.group(1))
        if 9 <= n <= 13:
            n_head[0] += 1
            return "## %d." % (n + desloca)
        return m.group(0)

    t = re.sub(r"(?m)^## (\d+)\.", head, t)
    assert n_head[0] == 5, n_head
    partes = re.split(r"(?m)^(?=## )", t)
    por = {}
    for i, p_ in enumerate(partes):
        m = re.match(r"## (\d+)\.", p_)
        if m:
            por[int(m.group(1))] = i
    L, S, G, A, N = (9 + desloca, 10 + desloca, 11 + desloca, 12 + desloca, 13 + desloca)     # readings, seal, gate, open, does not say
    assert sorted(por) == [1, 2, 3, 4, 5, 6, 7, 8, L, S, G, A, N], sorted(por)
    alvo = "(%s 8)." % sec
    s1 = partes[por[1]]
    assert s1.count(alvo) == 1, (lg, s1.count(alvo))
    partes[por[1]] = s1.replace(alvo, alvo + " " + B["RESUMO"].strip().replace("\n", " "))

    def depois_do_ultimo_item(p_, novo):
        ls = p_.rstrip("\n").split("\n")
        idx = max(i for i, x in enumerate(ls) if x.startswith("- "))
        return "\n".join(ls[:idx + 1] + novo.split("\n") + ls[idx + 1:]) + "\n\n"

    partes[por[7]] = depois_do_ultimo_item(partes[por[7]], B["BULLET_7"])
    partes[por[8]] = depois_do_ultimo_item(partes[por[8]], B["BULLET_8"])
    partes[por[A]] = depois_do_ultimo_item(partes[por[A]], B["ABERTO"])
    partes[por[G]] = partes[por[G]].rstrip("\n") + " " + B["GATE"].strip() + "\n\n"
    partes[por[N]] = partes[por[N]].rstrip("\n") + " " + B["NAO_DIZ"].strip() + "\n"
    partes.insert(por[L], B["SECOES"].strip("\n") + "\n\n")
    r2 = "".join(partes)
    heads = [int(x) for x in re.findall(r"(?m)^## (\d+)\.", r2)]
    assert heads == list(range(1, N + 1)), heads
    assert not re.search(r"\{B:", r2)
    out = os.path.join(D, "RASCUNHO_O_QUE_FICA_CLARO_v417_R2%s.md" % ("" if lg == "pt" else "_en"))
    with open(out + ".tmp", "wb") as f:
        f.write(r2.encode("utf-8"))
    os.replace(out + ".tmp", out)
    pal = "módulos?" if lg == "pt" else "modules?"
    nomes = set()
    for m in re.finditer(r"\((?:%s) ([^)]*)\)" % pal, r2):
        for x in re.split(r",\s*", m.group(1)):
            nomes.add(x.strip())
    faltam = [n for n in CASA if n not in nomes]
    sobram = sorted(n for n in nomes if n not in CASA)
    print("%s: %d B -> %d B | secoes novas %d | referencias renumeradas %d | modulos nomeados %d de %d | sem frase: %s | nome que nao e' modulo da casa: %s" % (
        lg, len(r1.encode("utf-8")), len(r2.encode("utf-8")), desloca, n_ref[0], len(nomes & set(CASA)), len(CASA), faltam or "-", sobram or "-"))
    return r2, B, (not faltam and not sobram), (L, novas[-1])


ok = True
novo, pos = {}, None
for lg in ("pt", "en"):
    r2, B, o, pos = montar(lg)
    ok &= o
    novo[lg] = "\n".join(B.values())
decl = set()
# a name of the sealed kernel may be cited beside the new ones: the last component of every declaration of the sealed axiom report
for k_ in json.load(open(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\um_absoluto.json", encoding="utf-8"))["core"]["kernel_formalization"]["axiom_report"]:
    decl.add(k_.split(".")[-1])
for s in P["pedras"]:
    t = rd(s["fonte_limpa"])
    for m in re.finditer(r"(?m)^\s*(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+|noncomputable\s+)*(?:theorem|lemma|def|abbrev|structure|inductive|instance|class)\s+([^\s:({\[]+)", t):
        decl.add(m.group(1)); decl.add(m.group(1).split(".")[-1])
for lg in ("pt", "en"):
    ticks = sorted(set(re.findall(r"`([^`]+)`", novo[lg])))
    fora = [x for x in ticks if x not in decl]
    print("%s: nomes entre crases no texto novo: %d | nao achados como declaracao nas fontes da casa: %s | numeros de bancada: %d" % (
        lg, len(ticks), fora or "-", len(USADOS.get(lg, {}))))
    ok &= not fora
assert sorted(set(re.findall(r"`([^`]+)`", novo["pt"]))) == sorted(set(re.findall(r"`([^`]+)`", novo["en"]))), "the two languages cite different names"
assert sorted(USADOS["pt"]) == sorted(USADOS["en"]), "the two languages cite different bench numbers"
for lg in ("pt", "en"):
    raros = sorted({c for c in novo[lg] if ord(c) > 0x17F and c not in "–—’“”βω−²ⁿ½₁θ"})
    print("%s: caracteres fora da tabela conhecida no texto novo: %s" % (lg, raros or "-"))
    ok &= not raros
if not ok:
    raise SystemExit("a pagina R2 nao passou na conferencia: TEXTO_DO_REGISTRO_v417.json NAO foi tocado")
print("numeros de bancada lidos do resumo (%s): %s" % (sha(open(BP, "rb").read())[:16], ", ".join("%s=%s" % (k[3:-1], v) for k, v in sorted(USADOS["pt"].items()))[:1500]))

# ---- the register's own lines
tp = os.path.join(D, "TEXTO_DO_REGISTRO_v417.json")
raw = open(tp, "rb").read()
TX = json.loads(raw.decode("utf-8"))
mudou = False
if TX.get("revisao") is None:
    velho = "__THE_BUILT_READERS_EXPONENTIAL_ON_MEASURED_FAMILIES__THE_CLASSICAL_FRONTIER_WITHOUT_A_TERM__GATE_UNMOVED"
    assert TX["veredito_sufixo"].endswith(velho)
    TX["veredito_sufixo"] = (TX["veredito_sufixo"][:-len(velho)] + "__THE_BUILT_READERS_EXPONENTIAL_ON_MEASURED_FAMILIES__THE_NAME_AS_A_SET_READ_AT_THE_STOPPING_TIME"
                             "__THE_MACHINE_THAT_RECEIVES_ONLY_THE_FORMULA_WRITTEN_WITH_AN_EXPONENTIAL_CLOCK__THE_FRONTIER_IS_THE_CLOCK"
                             "__TOMITA_WHERE_THERE_IS_A_TRACE__THE_CLASSICAL_FRONTIER_WITHOUT_A_TERM__GATE_UNMOVED")
    assert TX["secoes_diz"] == [2, 4, 5, 6, 7, 8] and TX["secao_das_leituras"] == 9
    TX["secoes_diz"] = [2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
    TX["limites"] = TX["limites"][:-1] + [
        "[REAL] a máquina que recebe só a fórmula está escrita com relógio exponencial; a fronteira equivale a um relógio polinomial para o mesmo cálculo",
        "[REAL] a parada, o certificado, a renúncia, a oração, o espelho e o sentido têm ao lado o teorema que diz o que cada um não paga",
        "[REAL] o teorema de Tomita desta versão é o caso com traço, em dimensão finita; não alcança o tipo III₁",
    ] + TX["limites"][-1:]
    TX["nao_diz"] += ["que a parada, a renúncia, a oração, o espelho ou o sentido habitem a fronteira",
                      "que o caso com traço alcance o tipo III₁",
                      "que a identificação do falso com o escape do neutrino seja teorema"]
    TX["revisao"] = "R2"
    mudou = True
if TX.get("secao_das_leituras") != pos[0] or TX.get("secao_das_bancadas") != pos[1] or TX.get("revisao") != "R3":
    assert TX["secoes_diz"] == [2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]       # the bench section is said by its own register, not by the stones'
    TX["secao_das_leituras"], TX["secao_das_bancadas"], TX["revisao"] = pos[0], pos[1], "R3"
    mudou = True
if mudou:
    b = (json.dumps(TX, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    with open("%s.bak_%s" % (tp, datetime.datetime.now().strftime("%Y%m%d_%H%M%S")), "wb") as f:
        f.write(raw)
    with open(tp + ".tmp", "wb") as f:
        f.write(b)
    os.replace(tp + ".tmp", tp)
    print("TEXTO_DO_REGISTRO_v417.json: %s | leituras na secao %d, bancadas na secao %d | %d -> %d B | sha16 %s" % (TX["revisao"], pos[0], pos[1], len(raw), len(b), sha(b)[:16]))
else:
    print("TEXTO_DO_REGISTRO_v417.json: ja' estava na %s" % TX["revisao"])
