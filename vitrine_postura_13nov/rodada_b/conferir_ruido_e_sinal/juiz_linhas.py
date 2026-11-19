# Juiz (so leitura): imprime linhas numeradas de arquivos (bytes -> utf-8), com sha16.
# Uso: python juiz_linhas.py <arquivo> <l1,l2,...|a-b> [<arquivo> <linhas> ...]
import sys, hashlib

args = sys.argv[1:]
for i in range(0, len(args), 2):
    p, spec = args[i], args[i + 1]
    try:
        b = open(p, "rb").read()
    except Exception as e:
        print("FALHA_LEITURA", p, e)
        continue
    lines = b.decode("utf-8", errors="replace").splitlines()
    print("=" * 80)
    print(p, "sha16", hashlib.sha256(b).hexdigest()[:16], "linhas", len(lines))
    want = []
    for part in spec.split(","):
        if "-" in part:
            a, z = part.split("-")
            want.extend(range(int(a), int(z) + 1))
        else:
            want.append(int(part))
    for n in want:
        if 1 <= n <= len(lines):
            print(f"{n}: {lines[n-1][:700]}")
