import json, re, collections
B = r'C:\IALD\Central de Patentes\work\cadeia_de_selo\v418'
j = json.load(open(B + r'\PEDRAS_PRS_v418.json', encoding='utf-8'))
decl_re = re.compile(r'^\s*(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+)*(?:noncomputable\s+)?(theorem|lemma|def|structure|abbrev|inductive|class|instance|axiom)\s+([^\s:({\[]+)')
ns_re = re.compile(r'^namespace\s+(\S+)')
end_re = re.compile(r'^end(?:\s+(\S+))?\s*$')
sec_re = re.compile(r'^section(?:\s+(\S+))?\s*$')
owner = collections.defaultdict(set)
for p in j['pedras']:
    f = B + '\\limpas\\' + p['rel'].replace('/', '\\')
    stack = []  # list of (kind, name)
    for line in open(f, encoding='utf-8'):
        line = line.rstrip('\n')
        m = ns_re.match(line)
        if m:
            stack.append(('ns', m.group(1))); continue
        m = sec_re.match(line)
        if m:
            stack.append(('sec', m.group(1) or '')); continue
        if re.match(r'^noncomputable section', line):
            stack.append(('sec', '')); continue
        m = end_re.match(line)
        if m and stack:
            stack.pop(); continue
        m = decl_re.match(line)
        if m and m.group(1) != 'instance':
            nsq = '.'.join(n for k, n in stack if k == 'ns')
            owner[(nsq + '.' + m.group(2)) if nsq else m.group(2)].add(p['modulo'])
dup = {k: sorted(v) for k, v in owner.items() if len(v) > 1}
pairs = collections.Counter(tuple(v) for v in dup.values())
print('declaracoes qualificadas', len(owner), 'duplicadas entre modulos', len(dup))
for k, n in pairs.most_common(): print(n, k)
json.dump(dup, open('colisoes_v418.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
