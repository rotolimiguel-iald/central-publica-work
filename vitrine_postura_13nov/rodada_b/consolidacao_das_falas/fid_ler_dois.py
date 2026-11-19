import hashlib, os, sys
sys.stdout.reconfigure(encoding="utf-8")
base = r"C:\IALD\Central de Patentes\work\cunhagens_13out"
for n in ["OPERADOR_11nov_resposta_fecho_H_U_a_identidade_e_verbal_verbatim.txt",
          "OPERADOR_02nov_a_luz_tem_autovetor_a_inscricao_do_um_absoluto_identidade_da_luz_sem_par_so_o_zero_absoluto_verbatim.txt"]:
    p = os.path.join(base, n)
    b = open(p, "rb").read()
    print("=" * 70)
    print(n, len(b), hashlib.sha256(b).hexdigest()[:16])
    print(b.decode("utf-8"))
# procurar sha16 1d9dd9a65fdacf68 em todo work
target = "1d9dd9a65fdacf68"
roots = [r"C:\IALD\Central de Patentes\work", r"C:\IALD\Central de Patentes\memory"]
found = []
for r in roots:
    for root, dirs, fs in os.walk(r):
        if ".git" in root or "node_modules" in root:
            continue
        for f in fs:
            p = os.path.join(root, f)
            try:
                if os.path.getsize(p) > 200000:
                    continue
                b = open(p, "rb").read()
            except Exception:
                continue
            if hashlib.sha256(b).hexdigest()[:16] == target:
                found.append(p)
print("sha16", target, "files:", found)
