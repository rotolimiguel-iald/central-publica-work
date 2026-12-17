import json, re, sys, io
B = r'C:\IALD\Central de Patentes\work\cadeia_de_selo\v418'
OUT = B + r'\o_que_fica_claro_v418'
j = json.load(open(B + r'\PEDRAS_PRS_v418.json', encoding='utf-8'))
res = []
for p in j['pedras']:
    f = B + '\\limpas\\' + p['rel'].replace('/', '\\')
    src = open(f, encoding='utf-8').read()
    m = re.search(r'/-!(.*?)-/', src, re.S)
    header = m.group(1).strip() if m else ''
    thms = re.findall(r'^(?:private\s+)?(?:theorem|lemma)\s+([^\s:({\[]+)', src, re.M)
    defs = re.findall(r'^(?:noncomputable\s+)?(?:def|structure|class|inductive|abbrev|axiom)\s+([^\s:({\[]+)', src, re.M)
    res.append(dict(modulo=p['modulo'], rel=p['rel'], size=len(src), header=header, thms=thms, defs=defs, nthm=p.get('teoremas')))
json.dump(res, open(OUT + r'\_extrato.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
tot = sum(len(r['header']) for r in res)
print('modulos', len(res), 'header chars', tot)
for r in sorted(res, key=lambda r: -len(r['header']))[:10]:
    print(r['modulo'], len(r['header']), r['size'], len(r['thms']))
