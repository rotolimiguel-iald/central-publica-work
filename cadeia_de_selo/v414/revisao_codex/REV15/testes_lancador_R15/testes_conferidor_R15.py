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
print("fonte testada:", os.path.join(V, "conferir_pos_rodada_v414.py"), "sha256", hashlib.sha256(rd(os.path.join(V, "conferir_pos_rodada_v414.py"))).hexdigest())
PF = "TGL_QUANTUM_PILLAR_V1__FIVE_JUMP_GKLS__"


def ck(core_run, core_base, verify_ok=True, rc_line=0, rid="a" * 32, recs="ok", body="ok\nRITO_RC=0\n", crlf=False, rc_rec=0, prog_rc=0, forced=(), alive=0, religado=True, seal_pin_ok=True):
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
    body_b = (body.replace("\n", "\r\n") if crlf else body).encode()
    last_b = ("LANCADOR_RC=%s RODADA_ID=%s\n" % (rc_line, rid)).encode() if rc_line is not None else b""
    open(os.path.join(run, "rodada_v414_stdout.txt"), "wb").write(body_b + last_b)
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
    forced = list(forced)
    good_rec = {"rodada_id": rid, "candidato_sha256": sh(me), "rc_final_do_lancador": rc_rec, "falha_terminal": [], "falha_interna": [],
                "stdout_sha256_sem_linha_do_lancador": sh(body_b), "rc": prog_rc, "encerramentos_forcados": forced,
                "processos_vivos_no_job_ao_fim_do_programa": alive, "servidor_religado": religado,
                "selo_v413_sha256": sh(open(os.path.join(nos, "um_absoluto_selo.json"), "rb").read()) if seal_pin_ok else "0" * 64}
    if recs == "ok":
        json.dump(good_rec, open(os.path.join(w, "RODADA_v414_%s.json" % rid), "w"))
    elif recs == "later_19_other_run":     # an old record of another run, with a later-sorting name and code 19
        json.dump(good_rec, open(os.path.join(w, "RODADA_v414_%s.json" % rid), "w"))
        json.dump(dict(good_rec, rodada_id="f" * 32, rc_final_do_lancador=19), open(os.path.join(w, "RODADA_v414_%s.json" % ("f" * 32)), "w"))
    elif recs == "only_old_0":            # only another run's record, with 0: it must not satisfy this run
        json.dump(dict(good_rec, rodada_id="b" * 32), open(os.path.join(w, "RODADA_v414_%s.json" % ("b" * 32)), "w"))
    elif recs == "string_rc":
        json.dump(dict(good_rec, rc_final_do_lancador="0"), open(os.path.join(w, "RODADA_v414_%s.json" % rid), "w"))
    elif recs == "bool_rc":
        json.dump(dict(good_rec, rc_final_do_lancador=False), open(os.path.join(w, "RODADA_v414_%s.json" % rid), "w"))
    elif recs == "log_changed":
        json.dump(dict(good_rec, stdout_sha256_sem_linha_do_lancador="0" * 64), open(os.path.join(w, "RODADA_v414_%s.json" % rid), "w"))
    elif recs == "descendants":
        json.dump(dict(good_rec, descendentes_vivos_depois_do_programa=1), open(os.path.join(w, "RODADA_v414_%s.json" % rid), "w"))
    elif recs == "internal":
        json.dump(dict(good_rec, falha_interna=["x"]), open(os.path.join(w, "RODADA_v414_%s.json" % rid), "w"))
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
R = "registro desta rodada (pelo ID do log): este candidato, codigo final inteiro 0, sem falha, e o hash do log sem a linha do lancador"
for name, kw, want_t, want_r in (
        ("Z19 caminho bom", dict(), True, True),
        ("Z19 quebras CRLF no corpo", dict(crlf=True), True, True),
        ("Z19 registro antigo de outra rodada, nome posterior e codigo 19, nao reprova", dict(recs="later_19_other_run"), True, True),
        ("Z19 so' registro de outra rodada com 0 nao satisfaz", dict(recs="only_old_0"), True, False),
        ("Z19 codigo como texto recusado", dict(recs="string_rc"), True, False),
        ("Z19 codigo booleano recusado", dict(recs="bool_rc"), True, False),
        ("Z19 log diferente do pinado recusado", dict(recs="log_changed"), True, False),
        ("Z19 falha interna recusada", dict(recs="internal"), True, False),
        ("Z22 descendente vivo depois do programa recusado", dict(recs="descendants"), True, False),
        ("F4 lancador 18 com servidor nao religado aceito", dict(rc_line=18, rc_rec=18, religado=False), True, True),
        ("F4 lancador 18 com servidor religado recusado", dict(rc_line=18, rc_rec=18, religado=True), True, False),
        ("F4 linha 18 e registro 0 recusado", dict(rc_line=18, rc_rec=0), True, False),
        ("F1 encerramento forcado recusado", dict(forced=[{"motivo": "x", "confirmado": True}]), True, False),
        ("F1 processo vivo ao fim do programa recusado", dict(alive=1), True, False),
        ("F1 codigo do programa 1 no registro recusado", dict(prog_rc=1), True, False),
        ("Z35 codigo do programa False recusado", dict(prog_rc=False), True, False),
        ("Z35 contagem de vivos False recusada", dict(alive=False), True, False),
        ("Z35 contagem de vivos 0.0 recusada", dict(alive=0.0), True, False),
        ("Z42 selo-base diferente do pinado no lancamento recusado", dict(seal_pin_ok=False), True, True),
        ("Z16 lancador 19 recusado (linha e registro tambem divergem)", dict(rc_line=19), False, False),
        ("Z16 sem a linha do lancador recusado", dict(rc_line=None), False, False),
        ("Z16 programa 1 recusado", dict(body="ok\nRITO_RC=1\n"), False, True)):
    r = ck(good, base, **kw)
    r[T] = next(v for k, v in r.items() if k.startswith("RITO_RC=0 e LANCADOR_RC=0"))
    r[R] = next(v for k, v in r.items() if k.startswith("registro desta rodada"))
    SP = next((v for k, v in r.items() if k.startswith("selo-base e' o pinado no lancamento")), None)
    if name.startswith("Z42"):
        print("OK   " if SP is False else "FALHA", "conferidor", name, SP)
        continue
    if SP is not True and kw.get("recs", "ok") != "only_old_0" and kw.get("rc_line", 0) is not None:
        print("FALHA", "conferidor", name, "selo-base", SP)   # with this run's record present, the base seal must check
        continue
    print("OK   " if (r[T] == want_t and r[R] == want_r) else "FALHA", "conferidor", name, (r[T], r[R]))
