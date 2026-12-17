import json, sys
d = json.load(open(r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v418\o_que_fica_claro_v418\CONFERENCIA_R1.json", encoding="utf-8"))
lado = sys.argv[1] if len(sys.argv) > 1 else "pagina_pt"
r = d[lado]
for k in sys.argv[2:]:
    v = r.get(k)
    print("==", k, "(", len(v) if hasattr(v, "__len__") else v, ")")
    if isinstance(v, list):
        for x in v:
            print("  ", json.dumps(x, ensure_ascii=False)[:420])
    elif isinstance(v, dict):
        for kk, vv in v.items():
            print("  ", kk, "->", vv)
    else:
        print("  ", v)
