import json, sys
r = json.load(open('_extrato.json', encoding='utf-8'))
want = sys.argv[1:]
d = {x['modulo']: x for x in r}
for w in want:
    x = d[w]
    print('=' * 8, x['modulo'], '| bytes', x['size'], '| thms', len(x['thms']))
    print(x['header'])
    print('THMS:', ', '.join(x['thms']))
    print('DEFS:', ', '.join(x['defs']))
