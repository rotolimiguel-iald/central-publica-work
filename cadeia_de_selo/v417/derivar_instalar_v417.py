# -*- coding: utf-8 -*-
"""derivar_instalar_v417.py -- derives instalar_v417.py (the installation of the sealed v417 run in Nos) from v416\\instalar_v416.py:
v416 -> v417 (the installed version, the run folder, the names) and v415 -> v416 (the sealed base Nos still holds). The names the
program itself gives keep their version (the probes and the register of the degree of the final proof are the v415 ones). What changes
besides the names, by exact replacement, each count asserted:
  * the lock of the kind of run: the v417 is sealed by an INTERMEDIATE run (the author's order of 01/12/2026). The installer asks for
    what that run must be: the switch of the checkpoints on, NO rite reused (the launcher puts the rite checkpoints aside before the run
    that seals), the pillar reused by its key and verified, and the selftest INHERITED with the base seal that is in Nos named in the seal;
  * the record of the launcher: the intermediate launcher (no job object), never the rehearsal folder;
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
INHERITED = "FAIL_CLOSED_SELFTEST_INHERITED_FROM_SEALED_V416"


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
rep("  * a v417, como a v416, rodou em\n", "  * a v417, como a v416, rodou em\n")
rep("rodada e' o esperado no CANDIDATO (o degrau da prova final, com o seu registro verificado) e a rodada foi completa;",
    "rodada e' o esperado no CANDIDATO (o degrau da prova final, com o seu registro verificado) e a rodada foi a INTERMEDIARIA que a v417 pede: a chave\n"
    "    dos pontos de controle ligada, NENHUM rito reaproveitado, o pilar reaproveitado pela chave e verificado, e o autoteste HERDADO da rodada completa\n"
    "    selada da v416, com o selo-base que esta' no Nos nomeado no selo;")
rep("  * o registro do lancador: RODADA_v417_<id>.json e' deste candidato, codigo 0 (ou 18 com o servidor nativo nao religado), sem falha, e pina o",
    "  * o registro do lancador: RODADA_v417_<id>.json e' deste candidato, da rodada intermediaria (nunca do ensaio), codigo 0, sem falha, e pina o")
# the record of the intermediate launcher
rep('assert m_l and prev == b"RITO_RC=0" and m_l.group(1) in (b"0", b"18"), ("o stdout da rodada nao fecha com RITO_RC=0 e LANCADOR_RC=0/18", prev[:40], last_b[:80])',
    'assert m_l and prev == b"RITO_RC=0" and m_l.group(1) == b"0", ("o stdout da rodada nao fecha com RITO_RC=0 e LANCADOR_RC=0", prev[:40], last_b[:80])')
rep('    and (rc_f == 0 or (rc_f == 18 and RR.get("servidor_religado") is False)) and is0(RR.get("rc")) and RR.get("falha_terminal") == [] \\\n'
    '    and RR.get("falha_interna") == [] and RR.get("encerramentos_forcados") == [] and is0(RR.get("processos_vivos_no_job_ao_fim_do_programa")) \\\n',
    '    and rc_f == 0 and is0(RR.get("rc")) and RR.get("falha_terminal") == [] and RR.get("modo") == "INTERMEDIARIA" \\\n'
    '    and (ENSAIO or (RR.get("ensaio") is False and os.path.normcase(str(RR.get("pasta"))) == os.path.normcase(RUN_REAL))) \\\n'
    '    and RR.get("falha_interna") == [] and RR.get("encerramentos_forcados") == [] \\\n')
# the kind of run
rep('_rcp = S.get("rite_checkpoints") or {}\n'
    'assert _rcp.get("reused") == 0 and _rcp.get("switch_on") is False, ("a rodada nao foi completa (rito reaproveitado)", _rcp)\n'
    'assert S.get("fail_closed_selftest") == "FAIL_CLOSED_SELFTEST_PASSED", "o autoteste fail-closed nao passou"\n',
    '_rcp = S.get("rite_checkpoints") or {}\n'
    'assert _rcp.get("switch_on") is True and _rcp.get("reused") == 0 and type(_rcp.get("computed_and_saved")) is int and _rcp["computed_and_saved"] == len(_rcp.get("log") or []) > 0, \\\n'
    '    ("a rodada intermediaria reaproveitou algum rito, ou nao registrou os ritos calculados -- nao instalo", {k_: _rcp.get(k_) for k_ in ("switch_on", "reused", "computed_and_saved")})\n'
    '_inh = S.get("selftest_inheritance_v417") or {}\n'
    'assert S.get("fail_closed_selftest") == "%s" and _inh.get("state") == "INHERITED" and _inh.get("base_um_py_sha256") == CM["base_sha256"] \\\n'
    '    and _inh.get("audit_source_sha256") == CM["heranca_do_autoteste"]["base"]["audit_source_sha256"], \\\n'
    '    ("o autoteste nao e\' o herdado da rodada completa selada da base, com a auditoria do candidato -- nao instalo", S.get("fail_closed_selftest"), _inh.get("state"))\n'
    '_qp = (jl(os.path.join(RUN, "um_absoluto.json")).get("core") or {}).get("quantum_pillar_v384") or {}\n'
    'assert _qp.get("mode") == "REUSE" and _qp.get("all_verified") is True, ("o pilar nao e\' o reaproveitado pela chave e verificado -- nao instalo", _qp.get("mode"))\n' % INHERITED)
# the base seal named in the seal is the one in Nos, and it is of a complete run
rep('assert isinstance(RR.get("selo_v416_sha256"), str) and h256(seal0_b) == RR["selo_v416_sha256"], "o selo do Nos nao e\' o selo-base pinado no lancamento"\n',
    'assert isinstance(RR.get("selo_v416_sha256"), str) and h256(seal0_b) == RR["selo_v416_sha256"], "o selo do Nos nao e\' o selo-base pinado no lancamento"\n'
    'assert _inh.get("base_seal_sha256") == h256(seal0_b) and selo0.get("fail_closed_selftest") == "FAIL_CLOSED_SELFTEST_PASSED" \\\n'
    '    and (selo0.get("rite_checkpoints") or {}).get("switch_on") is False and (selo0.get("rite_checkpoints") or {}).get("reused") == 0, \\\n'
    '    "o selo-base nomeado no selo da rodada nao e\' o do Nos, ou o selo do Nos nao e\' de rodada completa com o autoteste aprovado -- nao instalo"\n')
# the record keeps what kind of run was installed
rep('rec["acompanhantes"] = ACOMP\n',
    'rec["acompanhantes"] = ACOMP\n'
    'rec["rodada_intermediaria"] = {"rite_checkpoints": {k_: _rcp.get(k_) for k_ in ("switch_on", "reused", "computed_and_saved", "reading")},\n'
    '                               "pilar": {"mode": _qp.get("mode"), "all_verified": _qp.get("all_verified")},\n'
    '                               "autoteste": S.get("fail_closed_selftest"), "heranca": _inh}\n')
# a short temporary name
rep('    tmp = p + ".tmp_instalar_%s_%s" % (V, ts)\n', '    tmp = p + ".t%s" % ts[-6:]\n')
assert "v415" in t and "k416" not in t
compile(t, OUT, "exec")
b = t.replace("\n", nl).encode("utf-8")
open(OUT + ".tmp", "wb").write(b)
assert os.path.getsize(OUT + ".tmp") == len(b)
os.replace(OUT + ".tmp", OUT)
print(os.path.basename(OUT), len(b), hashlib.sha256(b).hexdigest()[:16], "| base", hashlib.sha256(raw).hexdigest()[:16], "| v416->v417", n416, "| v415->v416", n415)
