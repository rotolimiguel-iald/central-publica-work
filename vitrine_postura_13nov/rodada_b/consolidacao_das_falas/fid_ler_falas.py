import hashlib, os, sys, datetime, glob
sys.stdout.reconfigure(encoding="utf-8")
base = r"C:\IALD\Central de Patentes\work\vitrine_postura_13nov"
files = sorted(glob.glob(os.path.join(base, "OPERADOR_16nov_*")))
files += [os.path.join(base, "CUSTODIA_16nov_a_leitura_que_o_operador_ratificou_o_nucleo_do_psion.md")]
for f in files:
    b = open(f, "rb").read()
    st = os.stat(f)
    print("=" * 80)
    print(os.path.basename(f))
    print("size", len(b), "sha16", hashlib.sha256(b).hexdigest()[:16], "mtime", datetime.datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d %H:%M:%S"))
    t = b.decode("utf-8", errors="replace")
    print("TEXT>>>")
    print(t)
    print("<<<")
    print("REPR:", repr(t))
