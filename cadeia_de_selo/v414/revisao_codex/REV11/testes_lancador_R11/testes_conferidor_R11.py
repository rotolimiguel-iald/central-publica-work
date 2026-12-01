# -*- coding: utf-8 -*-
"""c1: rehearsal block R4 (all contract artifacts, stale artifact) and the launcher/checker tests on the new receipt (byte backups)."""
import contextlib
import datetime
import hashlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import types

sys.stdout.reconfigure(encoding="utf-8")
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
V = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v414"
STAMP = datetime.datetime.now().strftime("%Y%m%d_%H%M%S_%f")


def rd(p):
    with open(p, "rb") as f:
        return f.read()


def once(t, a, b):
    assert t.count(a) == 1, (a[:90], t.count(a))
    return t.replace(a, b)



# ---------------- checker tests
CK = rd(os.path.join(V, "conferir_pos_rodada_v414.py")).decode("utf-8").replace("\r\n", "\n")
PF = "TGL_QUANTUM_PILLAR_V1__FIVE_JUMP_GKLS__"


def ck(core_run, core_base, verify_ok=True, trailer="ok\nRITO_RC=0\nLANCADOR_RC=0\n", rc_final=0, recs=True):
    w = tempfile.mkdtemp(prefix="conf4_", dir=HERE)
    run, nos = os.path.join(w, "run"), os.path.join(w, "nos")
    os.makedirs(run)
    os.makedirs(nos)
    sh = lambda b: hashlib.sha256(b).hexdigest()
    me = ("_V414_SEAL_OBJECTS = ('um_absoluto_selo.json', 'um_absoluto.json')\n_EMBEDDED_KERNEL_FILES = {}\nverificar = None\nUM_VERSION = 'v414'\n"
          "def _v414_verify_local(me, objs, folder, emb, ver, version, t0=None):\n"
          "    return [] if (%r and objs['um_absoluto.json'].endswith(b'}')) else ['X']\n" % verify_ok).encode()
    open(os.path.join(run, "um.py"), "wb").write(me)
    open(os.path.join(nos, "um.py"), "wb").write(b"base")
    open(os.path.join(run, "rodada_v414_stdout.txt"), "w", newline="\n").write(trailer)
    json.dump({"sha256": sh(me), "hash_formal_previsto": "f", "escada": [18498, 18742], "entradas_do_hash": 0, "registros": [],
               "base_sha256": sh(b"base")}, open(os.path.join(w, "CANDIDATO_v414.json"), "w"))
    json.dump({"arquivos": [], "ao_lado": []}, open(os.path.join(w, "MANIFESTO_DADO_DA_RODADA_v414.json"), "w"))
    base_core = json.dumps({"core": core_base}).encode()
    open(os.path.join(nos, "um_absoluto.json"), "wb").write(base_core)
    json.dump({"um_version": "v413", "sha256": {"um.py": sh(b"base"), "um_absoluto.json": sh(base_core)}},
              open(os.path.join(nos, "um_absoluto_selo.json"), "w"))
    run_core = json.dumps({"core": core_run}).replace("@ME@", sh(me)[:16]).replace("@BASE@", sh(b"base")[:16])
    open(os.path.join(run, "um_absoluto.json"), "w").write(run_core)
    json.dump({"sha256": {"um.py": sh(me), "um_absoluto.json": "x"}, "external_inputs_v414": {"before": {"all_same": True, "rows": []}, "cache": []}},
              open(os.path.join(run, "um_absoluto_selo.json"), "w"))
    if recs:
        json.dump({"candidato_sha256": "antigo", "rc_final_do_lancador": 0, "falha_terminal": []}, open(os.path.join(w, "RODADA_v414_20261101_000000.json"), "w"))
        json.dump({"candidato_sha256": sh(me), "rc_final_do_lancador": rc_final, "falha_terminal": [] if rc_final == 0 else ["x"]},
                  open(os.path.join(w, "RODADA_v414_20261201_000000.json"), "w"))
    lines = CK.split("\n")
    for i, ln in enumerate(lines):
        if ln.startswith("RUN = "):
            lines[i] = "RUN = %r" % run
        elif ln.startswith("NOS = "):
            lines[i] = "NOS = %r" % nos
    open(os.path.join(w, "chk.py"), "w", encoding="utf-8").write("\n".join(lines))
    subprocess.run([sys.executable, "-B", "-X", "utf8", os.path.join(w, "chk.py")], capture_output=True, timeout=60)
    rep = [f for f in os.listdir(w) if f.startswith("CONFERENCIA")][0]
    return {c["checagem"]: c["ok"] for c in json.load(open(os.path.join(w, rep), encoding="utf-8"))["checagens"]}


est0 = "E__KERNEL_18498_OF_18498_FLAGS_44676_OF_44676_DECLARATIONS__SELF_HASH_c__"
base = {"quantum_pillar_v384": {"verdict": PF + "A", "all_verified": True}, "external_ladder": {}, "kernel_formalization": {},
        "estatuto_da_prova_v391": {"verdict": est0.replace("SELF_HASH_c", "SELF_HASH_@BASE@"), "all_verified": True}, "n": 3}
good = dict(base, quantum_pillar_v384={"verdict": PF + "A", "all_verified": True, "mode": "COMPUTE"},
            estatuto_da_prova_v391={"verdict": "E__KERNEL_18742_OF_18742_FLAGS_45015_OF_45015_DECLARATIONS__SELF_HASH_@ME@__", "all_verified": True})
# the base core is written as is: replace its placeholder with the base hash
sh = lambda b: hashlib.sha256(b).hexdigest()
base["estatuto_da_prova_v391"]["verdict"] = base["estatuto_da_prova_v391"]["verdict"].replace("@BASE@", sh(b"base")[:16])
V_OK = "nenhum veredito fora das diferencas congeladas"
AV = "all_verified igual ao da base, presenca e valor, nos dois sentidos"
r = ck(good, base)
print("OK   " if r[V_OK] and r["conferencia local dos tres objetos emitidos"] and r["conferencia local: adulteracao recusada"] else "FALHA",
      "conferidor caminho bom, estatuto normalizado, conferencia local")
r = ck(dict(good, quantum_pillar_v384={"verdict": PF + "A", "all_verified": 1, "mode": "COMPUTE"}), base)
print("OK   " if not r[AV] else "FALHA", "conferidor True para 1 recusado")
r = ck(dict(good, n=[3]), base)
print("OK   " if not r["nenhuma chave da base mudou de tipo"] else "FALHA", "conferidor inteiro para lista recusado")
r = ck(dict(good, external_ladder={"verdict": "novo"}), base)
print("OK   " if not r[AV] else "FALHA", "conferidor veredito novo num registro existente recusado")
r = ck(good, base, verify_ok=False)
print("OK   " if not r["conferencia local dos tres objetos emitidos"] else "FALHA", "conferidor objetos que nao conferem")

T = "RITO_RC=0 e LANCADOR_RC=0 nas duas ultimas linhas (o codigo efetivo, depois da vigilancia e da restauracao)"
R = "registro da rodada: este candidato, codigo final 0, sem falha terminal"
r = ck(good, base)
print("OK   " if r[T] and r[R] else "FALHA", "conferidor Z16 trailer e registro com codigo final 0")
r = ck(good, base, trailer="ok\nRITO_RC=0\nLANCADOR_RC=18\n", rc_final=18)
print("OK   " if not r[T] and not r[R] else "FALHA", "conferidor Z16 filho 0 e lancador 18 recusado")
r = ck(good, base, trailer="ok\nRITO_RC=0\nLANCADOR_RC=19\n", rc_final=19)
print("OK   " if not r[T] and not r[R] else "FALHA", "conferidor Z16 filho 0 e lancador 19 recusado")
r = ck(good, base, trailer="ok\nRITO_RC=0\n")
print("OK   " if not r[T] else "FALHA", "conferidor Z16 log sem a linha do lancador recusado")
r = ck(good, base, recs=False)
print("OK   " if not r[R] else "FALHA", "conferidor Z16 sem registro da rodada recusado")
r = ck(good, base, trailer="ok\r\nRITO_RC=0\r\nLANCADOR_RC=0\r\n")
print("OK   " if r[T] else "FALHA", "conferidor Z16 quebras CRLF aceitas")
