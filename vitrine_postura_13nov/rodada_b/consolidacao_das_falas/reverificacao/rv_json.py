import json, sys
P = r"C:\IALD\Central de Patentes\work\vitrine_postura_13nov\rodada_b\consolidacao_das_falas\RESULTADO_CONSOLIDACAO_DAS_FALAS_16nov.json"
d = json.load(open(P, encoding="utf-8"))
def keys(o, pre="", depth=0):
    if depth > 3: return
    if isinstance(o, dict):
        for k, v in o.items():
            t = type(v).__name__
            ln = len(v) if isinstance(v, (str, list, dict)) else ""
            print("  " * depth + f"{pre}{k}: {t} {ln}")
            keys(v, "", depth + 1)
    elif isinstance(o, list) and o:
        print("  " * depth + f"[0] of {len(o)}")
        keys(o[0], "", depth + 1)
mode = sys.argv[1] if len(sys.argv) > 1 else "keys"
if mode == "keys":
    keys(d)
elif mode == "ver":
    v = d["result"]["vereditos"]
    out = json.dumps(v, ensure_ascii=False, indent=1)
    open(r"C:\IALD\Central de Patentes\work\vitrine_postura_13nov\rodada_b\consolidacao_das_falas\reverificacao\vereditos.txt", "w", encoding="utf-8").write(out)
    print(len(out))
