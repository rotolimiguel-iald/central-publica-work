# -*- coding: utf-8 -*-
"""derivar_instalar_v417.py -- derives instalar_v417.py (the installation of the sealed v417 run in Nos) from v416\\instalar_v416.py:
v416 -> v417 (the installed version, the run folder, the names) and v415 -> v416 (the sealed base Nos still holds). The names the
program itself gives keep their version (the probes and the register of the degree of the final proof are the v415 ones). What changes
besides the names, by exact replacement, each count asserted:
  * the kind of run: by the author's order of 13/12/2026 the v417 is sealed by the COMPLETE run (the earlier derivation, for an
    intermediate run, is kept beside as derivar_instalar_v417.py.bak_20261213_intermediaria). The installer keeps what the installer of the
    v416 asks of a complete run (no rite reused, the switch of the checkpoints off, the selftest passed) and asks two things more, read
    from this version's seal and record: the seal says that no inheritance of the selftest was asked, and the record of the launcher
    says the run was the complete one, in the folder of the run that seals;
  * the temporary name of each file is short (the longest path of the kernel, with the third-party library, is close to the Windows limit).
usage: python -I -B -X utf8 derivar_instalar_v417.py"""
import hashlib
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), "v416", "instalar_v416.py")
OUT = os.path.join(HERE, "instalar_v417.py")
raw = open(SRC, "rb").read()
t = raw.decode("utf-8")
nl = "\r\n" if "\r\n" in t else "\n"
t = t.replace(nl, "\n")
n416, n415 = t.count("v416"), t.count("v415")
assert "\x00" not in t and "k416" in t and "v414" not in t
t = t.replace("v416", "\x00").replace("v415", "v416").replace("\x00", "v417")
t = t.replace("k416", "k417").replace("V416_ENSAIO_DIR", "V417_ENSAIO_DIR")


def rep(velho, novo, n=1):
    global t
    assert t.count(velho) == n, (velho[:70], t.count(velho), n)
    t = t.replace(velho, novo)


# the names the program gives (the degree of the final proof entered the program in the v415)
rep("tgl_v416_final_probe_", "tgl_v415_final_probe_", 2)
rep('_pf = S.get("final_proof_v416") or {}', '_pf = S.get("final_proof_v415") or {}')
rep("# v417: the probes of the final degree", "# the probes of the final degree")
rep('"""instalar_v417.py -- (derivado do instalador da v416 por gerar_instalar_v417.py; ato da gerencia c1 depois do TUDO_BATE).',
    '"""instalar_v417.py -- (derivado do instalador da v416 por derivar_instalar_v417.py; ato da gerencia c1 depois do TUDO_BATE).')
# the record of the complete launcher says the kind of run and the folder
rep('    and (rc_f == 0 or (rc_f == 18 and RR.get("servidor_religado") is False)) and is0(RR.get("rc")) and RR.get("falha_terminal") == [] \\\n',
    '    and (rc_f == 0 or (rc_f == 18 and RR.get("servidor_religado") is False)) and is0(RR.get("rc")) and RR.get("falha_terminal") == [] \\\n'
    '    and RR.get("modo") == "COMPLETA" and (ENSAIO or os.path.normcase(str(RR.get("pasta"))) == os.path.normcase(RUN_REAL)) \\\n')
# the kind of run: complete, and the seal says that no inheritance of the selftest was asked
rep('assert S.get("fail_closed_selftest") == "FAIL_CLOSED_SELFTEST_PASSED", "o autoteste fail-closed nao passou"\n',
    'assert S.get("fail_closed_selftest") == "FAIL_CLOSED_SELFTEST_PASSED", "o autoteste fail-closed nao passou"\n'
    '_inh = S.get("selftest_inheritance_v417")     # 14/12: the program writes this block only when the selftest is inherited; a complete run has none\n'
    'assert _inh is None, ("o selo traz o bloco da heranca do autoteste: a rodada nao e a completa -- nao instalo", _inh)\n'
    '_qp = (jl(os.path.join(RUN, "um_absoluto.json")).get("core") or {}).get("quantum_pillar_v384") or {}\n'
    'assert _qp.get("mode") == "COMPUTE" and _qp.get("all_verified") is True, ("o pilar nao foi calculado e verificado nesta rodada -- nao instalo", _qp.get("mode"))\n')
# the record keeps what kind of run was installed
rep('rec["acompanhantes"] = ACOMP\n',
    'rec["acompanhantes"] = ACOMP\n'
    'rec["rodada_completa"] = {"rite_checkpoints": {k_: _rcp.get(k_) for k_ in ("switch_on", "reused", "computed_and_saved", "reading")},\n'
    '                          "pilar": {"mode": _qp.get("mode"), "all_verified": _qp.get("all_verified")},\n'
    '                          "autoteste": S.get("fail_closed_selftest"), "heranca": _inh}\n')
# a short temporary name
rep('    tmp = p + ".tmp_instalar_%s_%s" % (V, ts)\n', '    tmp = p + ".t%s" % ts[-6:]\n')
assert "v415" in t and "k416" not in t
compile(t, OUT, "exec")
b = t.replace("\n", nl).encode("utf-8")
open(OUT + ".tmp", "wb").write(b)
assert os.path.getsize(OUT + ".tmp") == len(b)
os.replace(OUT + ".tmp", OUT)
print(os.path.basename(OUT), len(b), hashlib.sha256(b).hexdigest()[:16], "| base", hashlib.sha256(raw).hexdigest()[:16], "| v416->v417", n416, "| v415->v416", n415)
