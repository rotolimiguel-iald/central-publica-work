import json, re, sys
B = r'C:\IALD\Central de Patentes\work\cadeia_de_selo\v418'
j = json.load(open(B + r'\PEDRAS_PRS_v418.json', encoding='utf-8'))
rel = {p['modulo']: p['rel'] for p in j['pedras']}
mod = sys.argv[1]
only = set(sys.argv[2].split(',')) if len(sys.argv) > 2 and sys.argv[2] else None
maxc = int(sys.argv[3]) if len(sys.argv) > 3 else 600
src = open(B + '\\limpas\\' + rel[mod].replace('/', '\\'), encoding='utf-8').read()
# strip header
src = re.sub(r'/-!.*?-/', '', src, count=1, flags=re.S)
lines = src.split('\n')
i = 0
out = []
while i < len(lines):
    m = re.match(r'^(?:private\s+)?(?:noncomputable\s+)?(theorem|lemma|def|structure|abbrev|class)\s+([^\s:({\[]+)', lines[i])
    if m:
        name = m.group(2)
        # gather docstring above
        k = i - 1
        doc = []
        while k >= 0 and (lines[k].strip().startswith('--') or lines[k].strip().endswith('-/') or doc and not lines[k].strip().startswith('/--') and lines[k].strip() != '' and False):
            break
        # docstring: find preceding block ending with -/
        if i > 0 and lines[i-1].strip().endswith('-/'):
            k = i - 1
            while k >= 0 and not lines[k].strip().startswith('/--') and not lines[k].strip().startswith('/-'):
                k -= 1
            doc = lines[k:i]
        elif i > 0 and lines[i-1].strip().startswith('--'):
            doc = [lines[i-1]]
        stmt = []
        k = i
        while k < len(lines):
            stmt.append(lines[k])
            if ':=' in lines[k] and not lines[k].strip().startswith('--'):
                break
            k += 1
        s = '\n'.join(stmt)
        s = s.split(':= by')[0].split(':=')[0]
        if only is None or name in only:
            d = ' '.join(x.strip() for x in doc)
            out.append((name, d[:300], re.sub(r'\s+', ' ', s)[:maxc]))
        i = k
    i += 1
for n, d, s in out:
    print('--', n)
    if d: print('   DOC:', d)
    print('   ', s)
