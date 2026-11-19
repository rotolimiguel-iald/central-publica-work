# Juiz (so leitura): imprime janelas de contexto em torno de padroes em arquivos dados.
# Uso: python juiz_contexto.py <largura> <padrao> <arquivo1> [<arquivo2> ...]
import sys, re, hashlib

w = int(sys.argv[1])
pat = sys.argv[2]
for p in sys.argv[3:]:
    try:
        b = open(p, "rb").read()
    except Exception as e:
        print("FALHA_LEITURA", p, e)
        continue
    t = b.decode("utf-8", errors="replace")
    print("=" * 80)
    print(p, "sha16", hashlib.sha256(b).hexdigest()[:16], "bytes", len(b))
    for m in re.finditer(pat, t):
        a = max(0, m.start() - w)
        z = min(len(t), m.end() + w)
        ln = t.count("\n", 0, m.start()) + 1
        print("--- linha", ln, "pos", m.start())
        print(t[a:z].replace("\n", " / "))
