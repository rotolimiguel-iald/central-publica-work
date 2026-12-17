import json, re, os, sys, hashlib, collections, time

B = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v418"
OUT = B + r"\o_que_fica_claro_v418"
KSEL = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel"
PT = OUT + r"\RASCUNHO_O_QUE_FICA_CLARO_v418_R1.md"
EN = OUT + r"\RASCUNHO_O_QUE_FICA_CLARO_v418_R1_en.md"
SAIDA = OUT + r"\CONFERENCIA_R1.json"

J = json.load(open(B + r"\PEDRAS_PRS_v418.json", encoding="utf-8"))
MODS = [p["modulo"] for p in J["pedras"]]
MODSET = set(MODS)

decl_re = re.compile(r"^\s*(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+|noncomputable\s+|partial\s+|unsafe\s+)*(theorem|lemma|def|structure|abbrev|inductive|class|instance|axiom|opaque)\s+([^\s:({\[]+)")
word_re = re.compile(r"[A-Za-z_\u0370-\u03FF\u00C0-\u00FF][A-Za-z0-9_'\u0370-\u03FF\u00C0-\u00FF\u2080-\u2089\u2090-\u209C]*")

DECL = {}   # modulo -> set de nomes declarados (completos e ultimo componente)
WORDS = {}  # modulo -> set de palavras que ocorrem
for p in J["pedras"]:
    f = B + "\\limpas\\" + p["rel"].replace("/", "\\")
    src = open(f, encoding="utf-8").read()
    ds = set()
    for line in src.split("\n"):
        m = decl_re.match(line)
        if m:
            n = m.group(2)
            ds.add(n)
            ds.add(n.split(".")[-1])
    DECL[p["modulo"]] = ds
    WORDS[p["modulo"]] = set(word_re.findall(src))

ident_re = re.compile(r"^[A-Za-z_\u0370-\u03FF\u00C0-\u00FF][A-Za-z0-9_'.\u0370-\u03FF\u00C0-\u00FF\u2080-\u2089\u2090-\u209C]*$")
tick_re = re.compile(r"`([^`\n]+)`")
paren_re = re.compile(r"\((?:módulos?|modules?) ([^)]+)\)")
sec_re = re.compile(r"^## (\d+)\. ", re.M)


def parse(path):
    txt = open(path, "rb").read().decode("utf-8")
    linhas = txt.split("\n")
    secoes = []  # (num, titulo, [itens], prosa)
    cur = None
    for ln in linhas:
        m = re.match(r"^## (\d+)\. (.*)$", ln)
        if m:
            cur = {"num": int(m.group(1)), "titulo": m.group(2), "itens": [], "linhas": []}
            secoes.append(cur)
            continue
        if cur is None:
            continue
        cur["linhas"].append(ln)
        if ln.startswith("- **"):
            mt = re.match(r"^- \*\*(.*?)\*\*", ln)
            titulo = mt.group(1) if mt else ""
            mp = paren_re.search(ln)
            mods = []
            if mp:
                mods = [x for x in re.split(r",\s*|\s+e\s+|\s+and\s+", mp.group(1).strip()) if x]
            ticks = [t.strip() for t in tick_re.findall(ln)]
            cur["itens"].append({"titulo": titulo, "modulos": mods, "tem_paren": bool(mp), "ticks": ticks, "texto": ln})
    return txt, secoes


def idents(ticks):
    out = []
    for t in ticks:
        if len(t) <= 2:
            continue
        if ident_re.match(t):
            out.append(t)
    return out


def fora_de_crases(s):
    return tick_re.sub(" ", s)


def confere_pagina(path, lang):
    txt, secoes = parse(path)
    res = {"bytes": len(txt.encode("utf-8")), "sha256": hashlib.sha256(txt.encode("utf-8")).hexdigest(),
           "secoes": len(secoes), "itens": sum(len(s["itens"]) for s in secoes)}
    # modulos
    onde = collections.defaultdict(list)
    fora_da_lista = []
    sem_paren = []
    for s in secoes:
        for it in s["itens"]:
            if not it["tem_paren"]:
                sem_paren.append({"secao": s["num"], "item": it["titulo"]})
            for m in it["modulos"]:
                if m in MODSET:
                    onde[m].append(s["num"])
                else:
                    fora_da_lista.append({"secao": s["num"], "item": it["titulo"], "modulo": m})
    res["modulos_sem_frase"] = [m for m in MODS if m not in onde]
    res["modulos_citados_fora_da_lista"] = fora_da_lista
    res["itens_sem_parenteses_de_modulos"] = sem_paren
    res["modulo_por_secao"] = {m: sorted(set(onde[m])) for m in MODS if m in onde}
    # nomes
    nao_achados, outro_modulo, so_ocorre, externos_pend = [], [], [], []
    ok = 0
    pend = {}
    for s in secoes:
        for it in s["itens"]:
            mods_do_item = [m for m in it["modulos"] if m in MODSET]
            for t in idents(it["ticks"]):
                last = t.split(".")[-1]
                if any((t in DECL[m]) or (last in DECL[m]) for m in mods_do_item):
                    ok += 1
                    continue
                if any((t in WORDS[m]) or (last in WORDS[m]) for m in mods_do_item):
                    so_ocorre.append({"secao": s["num"], "item": it["titulo"], "nome": t})
                    continue
                donos = [m for m in MODS if (t in DECL[m]) or (last in DECL[m])]
                if donos:
                    outro_modulo.append({"secao": s["num"], "item": it["titulo"], "nome": t, "declarado_em": donos[:4]})
                    continue
                donos = [m for m in MODS if (t in WORDS[m]) or (last in WORDS[m])]
                if donos:
                    outro_modulo.append({"secao": s["num"], "item": it["titulo"], "nome": t, "ocorre_em": donos[:4]})
                    continue
                externos_pend.append({"secao": s["num"], "item": it["titulo"], "nome": t})
                pend[last] = None
    # prosa fora de itens: nomes em crases nas linhas que nao sao itens (introducoes, paragrafos)
    for s in secoes:
        for ln in s["linhas"]:
            if ln.startswith("- **"):
                continue
            for t in idents([x.strip() for x in tick_re.findall(ln)]):
                last = t.split(".")[-1]
                if any((t in DECL[m]) or (last in DECL[m]) or (t in WORDS[m]) or (last in WORDS[m]) for m in MODS):
                    continue
                externos_pend.append({"secao": s["num"], "item": "(prosa da secao)", "nome": t})
                pend[last] = None
    # kernel selado
    achados = {}
    if pend:
        t0 = time.time()
        faltam = set(pend)
        for raiz, dirs, files in os.walk(KSEL):
            dirs[:] = [d for d in dirs if d not in (".lake", "build", ".git")]
            for fn in files:
                if not fn.endswith(".lean"):
                    continue
                fp = os.path.join(raiz, fn)
                try:
                    src = open(fp, encoding="utf-8", errors="replace").read()
                except Exception:
                    continue
                ws = set(word_re.findall(src))
                for n in list(faltam):
                    if n in ws:
                        achados[n] = os.path.relpath(fp, KSEL)
                        faltam.discard(n)
                if not faltam:
                    break
            if not faltam:
                break
        res["_tempo_kernel_selado_s"] = round(time.time() - t0, 1)
    externos_achados, nomes_nao_achados = {}, []
    for e in externos_pend:
        last = e["nome"].split(".")[-1]
        if last in achados:
            externos_achados[e["nome"]] = achados[last]
        else:
            nomes_nao_achados.append(e)
    res["nomes_conferidos_no_modulo_do_item"] = ok
    res["nomes_nao_achados"] = nomes_nao_achados
    res["nomes_so_ocorrem_no_modulo_sem_declaracao"] = so_ocorre
    res["nomes_de_outro_modulo_da_lista"] = outro_modulo
    res["nomes_externos_achados_no_kernel_selado"] = externos_achados
    # modulos-like citados em crases, fora da lista
    mod_like = collections.OrderedDict()
    for s in secoes:
        for ln in s["linhas"]:
            for t in tick_re.findall(ln):
                t = t.strip()
                if re.match(r"^(?:A|O|As|Os)[A-Z][A-Za-z0-9]+$", t) and t not in MODSET:
                    mod_like[t] = True
    res["nomes_com_cara_de_modulo_em_crases_fora_da_lista"] = list(mod_like)
    # beta
    bsec = []
    for s in secoes:
        corpo = fora_de_crases("\n".join(s["linhas"]))
        i_tgl = corpo.find("β_TGL")
        mm = re.search(r"β(?!_TGL)", corpo)
        i_b = mm.start() if mm else -1
        if i_b >= 0 and (i_tgl < 0 or i_b < i_tgl):
            bsec.append({"secao": s["num"], "problema": "β antes de β_TGL" if i_tgl >= 0 else "β sem β_TGL na secao"})
    res["beta_problemas"] = bsec
    # palavras proibidas (fora de crases)
    if lang == "pt":
        proib = [r"\bPR\b", r"rodada", r"oficina", r"bancada", r"candidat", r"handoff", r"commit", r"gerência", r"gerencia",
                 r"\bdisse\b", r"\bpediu\b", r"\bcorrigiu\b", r"\bmandou\b", r"\bhoje\b", r"\bsessão\b", r"\bsessao\b", r"custódia",
                 r"pinad", r"toolchain", r"recibo", r"\bautor\b", r"\bautora\b", r"coordenador", r"\bClaude\b", r"\bCodex\b", r"\bKimi\b",
                 r"GPT", r"DeepSeek", r"MiMo", r"Qwen", r"Gemini", r"\bLuiz\b", r"Rotoli", r"Miguel", r"\bmaio\b", r"janeiro", r"fevereiro", r"março",
                 r"\babril\b", r"junho", r"julho", r"agosto", r"setembro", r"outubro", r"novembro", r"dezembro", r"α²", r"alpha_?2", r"confirmad",
                 r"máquina sem leitor", r"maquina sem leitor", r"do operador", r"o operador (?:disse|pediu|corrigiu|mandou|ratificou)",
                 r"\b\d{1,2}/\d{1,2}(?:/\d{2,4})?\b", r"\b20\d\d\b", r"0[,.]012", r"versão-base", r"\brodad", r"\bPR\d"]
    else:
        proib = [r"\bPR\b", r"\bround\b", r"\brounds\b", r"workshop", r"\bbench\b", r"candidate", r"handoff", r"commit", r"management",
                 r"\bsaid\b", r"\basked\b", r"\bcorrected\b", r"\btoday\b", r"\bsession\b", r"custody", r"receipt", r"\bauthor", r"coordinator",
                 r"\bClaude\b", r"\bCodex\b", r"\bKimi\b", r"GPT", r"DeepSeek", r"MiMo", r"Qwen", r"Gemini", r"\bLuiz\b", r"Rotoli", r"Miguel",
                 r"\bMay\b", r"January", r"February", r"March", r"\bApril\b", r"\bJune\b", r"\bJuly\b", r"August", r"September", r"October",
                 r"November", r"December", r"α²", r"alpha_?2", r"confirmed", r"machine without (?:a )?reader", r"readerless", r"the operator",
                 r"\b\d{1,2}/\d{1,2}(?:/\d{2,4})?\b", r"\b20\d\d\b", r"0[.,]012", r"base version", r"\bPR\d"]
    achados_p = []
    todo = fora_de_crases(txt)
    for pat in proib:
        for m in re.finditer(pat, todo, re.I if pat not in (r"\bPR\b", r"\bMay\b", r"\bPR\d", r"GPT") else 0):
            a = max(0, m.start() - 50)
            achados_p.append({"padrao": pat, "contexto": todo[a:m.end() + 50].replace("\n", " ")})
    res["palavras_proibidas"] = achados_p
    for ch in "«»":
        if ch in txt:
            res.setdefault("aspas_angulares", []).append(ch)
    # nomes em crases com cara de data/processo
    res["crases_com_maio"] = sorted(set(t for s in secoes for ln in s["linhas"] for t in tick_re.findall(ln) if "maio" in t.lower()))
    res["marcas_presentes"] = {k: (k in txt) for k in ("{N_CASA}", "{ESCADA0}", "{ESCADA1}")}
    return res, secoes


res_pt, sec_pt = confere_pagina(PT, "pt")
saida = {"pagina_pt": res_pt, "lista": {"modulos_na_lista": len(MODS),
         "fora_do_candidato": list(J.get("fora_do_candidato", {}).keys())}}
if os.path.exists(EN):
    res_en, sec_en = confere_pagina(EN, "en")
    saida["pagina_en"] = res_en
    par = []
    if len(sec_pt) != len(sec_en):
        par.append("numero de secoes diferente: %d x %d" % (len(sec_pt), len(sec_en)))
    for a, b in zip(sec_pt, sec_en):
        if len(a["itens"]) != len(b["itens"]):
            par.append("secao %d: itens %d x %d" % (a["num"], len(a["itens"]), len(b["itens"])))
            continue
        for ia, ib in zip(a["itens"], b["itens"]):
            if ia["modulos"] != ib["modulos"]:
                par.append("secao %d item '%s': modulos diferentes" % (a["num"], ia["titulo"][:40]))
            ta, tb = idents(ia["ticks"]), idents(ib["ticks"])
            if ta != tb:
                sa, sb = collections.Counter(ta), collections.Counter(tb)
                par.append("secao %d item '%s': nomes em crases diferentes: so_pt=%s so_en=%s" % (
                    a["num"], ia["titulo"][:40], list((sa - sb).elements())[:8], list((sb - sa).elements())[:8]))
        la = sum(1 for _ in a["linhas"] if _.strip())
        lb = sum(1 for _ in b["linhas"] if _.strip())
        if la != lb:
            par.append("secao %d: linhas nao vazias %d x %d" % (a["num"], la, lb))
    saida["paridade_en_pt"] = par
json.dump(saida, open(SAIDA, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
# resumo na tela
for k in ("pagina_pt", "pagina_en"):
    if k in saida:
        r = saida[k]
        print(k, "| bytes", r["bytes"], "| secoes", r["secoes"], "| itens", r["itens"], "| modulos sem frase", len(r["modulos_sem_frase"]),
              "| fora da lista", len(r["modulos_citados_fora_da_lista"]), "| itens sem parenteses", len(r["itens_sem_parenteses_de_modulos"]))
        print("   nomes ok no modulo do item:", r["nomes_conferidos_no_modulo_do_item"], "| so ocorrem:", len(r["nomes_so_ocorrem_no_modulo_sem_declaracao"]),
              "| de outro modulo:", len(r["nomes_de_outro_modulo_da_lista"]), "| externos achados:", len(r["nomes_externos_achados_no_kernel_selado"]),
              "| NAO ACHADOS:", len(r["nomes_nao_achados"]))
        print("   beta:", r["beta_problemas"], "| proibidas:", len(r["palavras_proibidas"]), "| aspas angulares:", r.get("aspas_angulares"))
if "paridade_en_pt" in saida:
    print("paridade:", len(saida["paridade_en_pt"]), "diferencas")
