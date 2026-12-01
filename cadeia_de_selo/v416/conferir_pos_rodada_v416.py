# -*- coding: utf-8 -*-
"""conferir_pos_rodada_v416.py -- the post-run checker (derived from the v415 checker by gerar_conferidor_v416.py) (contract R2, section 3: frozen before the run; R11: the launcher's
effective code). Exit 0 only if all checks hold."""
import datetime
import hashlib
import importlib.util
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
RUN = r"C:\t\k416\rodada"
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
FREE = {"quantum_pillar_reuse_v386", "quantum_pillar_reproducibility_v385"}     # frozen in contract R2
PREFIX_ONLY = {"quantum_pillar_v384"}     # verdict: the contractual prefix; all_verified: equal
OUTPUT_OVER_INPUT = {"coma_blind/coma_dephasing_prediction.json"}     # pinned before, rewritten by the run
NEW_KEYS = {"pedras_v416", "kh_n1_cobertura_v416", "guarda_frases_v416"}     # the only keys v416 may add to the core
PROGRAM_HASH_KEYS = {"estatuto_da_prova_v391"}     # carries the declaration count and the program's own sha16
LADDER_KEYS = ['estatuto_da_prova_v391', 'pedras_v392', 'pedras_v393', 'three_stress_tests_v387']
SCAN_KEYS = ['varredura_e_sorry_v392']
rd = lambda p: open(p, "rb").read()
sha = lambda b: hashlib.sha256(b).hexdigest()
C = []


def check(name, ok, detail=None):
    C.append({"checagem": name, "ok": bool(ok), "detalhe": detail})


man = json.loads(rd(os.path.join(HERE, "CANDIDATO_v416.json")))
out_b = rd(os.path.join(RUN, "rodada_v416_stdout.txt"))
out = out_b.decode("utf-8", "replace")
# the launcher's line is the last one; the record is selected by the run id it carries, and pins the stdout without that line
cut = out_b.rstrip(b"\r\n").rfind(b"\n") + 1
body_b, last_b = out_b[:cut], out_b[cut:].strip(b"\r\n")
m_l = re.fullmatch(rb"LANCADOR_RC=(\d+) RODADA_ID=([0-9a-f]{32})", last_b)
prev = body_b.rstrip(b"\r\n").split(b"\n")[-1].strip(b"\r") if body_b else b""
# 18 is accepted only as «the science ended well, the native server did not come back» (the record says so); it never hides
# a failure, because the record must still show no terminal failure, no internal failure, no forced end and no live process
check("RITO_RC=0 e LANCADOR_RC=0 (ou 18: servidor nativo nao religado) nas duas ultimas linhas",
      prev == b"RITO_RC=0" and bool(m_l) and m_l.group(1) in (b"0", b"18"),
      [prev[:40].decode("utf-8", "replace"), last_b[:80].decode("utf-8", "replace")])
run_id = m_l.group(2).decode() if m_l else None
rp_ = os.path.join(HERE, "RODADA_v416_%s.json" % run_id) if run_id else None
rr = json.loads(rd(rp_)) if rp_ and os.path.isfile(rp_) else {}
rc_f = rr.get("rc_final_do_lancador")
is0 = lambda x: type(x) is int and x == 0          # an exact integer zero: False, 0.0 or "0" are not zero
check("registro desta rodada (pelo ID do log): este candidato, codigo final inteiro igual ao da linha (0, ou 18 com o servidor nao religado), "
      "sem falha, sem encerramento forcado, sem processo vivo ao fim do programa, e o hash do log sem a linha do lancador",
      rr.get("rodada_id") == run_id and rr.get("candidato_sha256") == man["sha256"] and type(rc_f) is int
      and bool(m_l) and rc_f == int(m_l.group(1)) and (rc_f == 0 or (rc_f == 18 and rr.get("servidor_religado") is False))
      and is0(rr.get("rc")) and rr.get("falha_terminal") == [] and rr.get("falha_interna") == []
      and (rr.get("descendentes_vivos_depois_do_programa") is None or is0(rr.get("descendentes_vivos_depois_do_programa")))
      and rr.get("encerramentos_forcados") == [] and is0(rr.get("processos_vivos_no_job_ao_fim_do_programa"))
      and rr.get("stdout_sha256_sem_linha_do_lancador") == sha(body_b),
      {"registro": os.path.basename(rp_) if rp_ else None, "rc_final": rr.get("rc_final_do_lancador")})
check("nenhum registro ou bloco caiu em AVISO de execucao", not re.search(r"AVISO: .{0,90}(nao rodaram|nao rodou|RUNTIME)", out),
      re.findall(r"AVISO: .{0,160}", out)[:8])
sp = os.path.join(RUN, "um_absoluto_selo.json")
check("selo existe", os.path.exists(sp))
if os.path.exists(sp):
    seal_b = rd(sp)
    S = json.loads(seal_b)
    seal0_b = rd(os.path.join(NOS, "um_absoluto_selo.json"))     # the base seal, read once: the one pinned at the launch
    check("selo-base e' o pinado no lancamento (o mesmo do manifesto congelado da revisao)",
          isinstance(rr.get("selo_v415_sha256"), str) and sha(seal0_b) == rr.get("selo_v415_sha256"), sha(seal0_b)[:16])
    S0 = json.loads(seal0_b)
    check("a base no Nos ainda e' a v415 selada", S0.get("um_version") == "v415" and sha(rd(os.path.join(NOS, "um.py"))) == S0["sha256"]["um.py"])
    me = rd(os.path.join(RUN, "um.py"))
    same_me = sha(me) == man["sha256"] == S["sha256"].get("um.py")
    same_base = (S0.get("um_version") == "v415" and sha(rd(os.path.join(NOS, "um.py"))) == S0["sha256"]["um.py"] == man["base_sha256"]
                 and sha(rd(os.path.join(NOS, "um_absoluto.json"))) == S0["sha256"]["um_absoluto.json"])
    check("um.py e' o candidato revisado", same_me)
    check("o selo pina exatamente o conjunto de artefatos da base", set(S["sha256"]) == set(S0["sha256"]),
          sorted(set(S["sha256"]) ^ set(S0["sha256"])))
    check("versao v416", S.get("um_version") == "v416")
    for name, h in sorted(S["sha256"].items()):
        p = os.path.join(RUN, name)
        check("selo pina o disco: " + name, os.path.exists(p) and sha(rd(p)) == h)
    check("hash formal previsto", S.get("formal_source_hash") == man["hash_formal_previsto"], S.get("formal_source_hash"))
    check("gate dos quatro degraus igual ao da v415", S.get("qg_closure_verdict_four_degrees") == S0.get("qg_closure_verdict_four_degrees"),
          S.get("qg_closure_verdict_four_degrees"))
    _pf = S.get("final_proof_v415") or {}
    check("gate da rodada igual ao esperado no candidato e ao da v415 (o degrau da prova final)", S.get("qg_closure_verdict") == man["gate_esperado"] == S0.get("qg_closure_verdict")
          and _pf.get("all_verified") is True and _pf.get("path") == man["gate_caminho_esperado"], [S.get("qg_closure_verdict"), _pf])
    check("autoteste fail-closed", S.get("fail_closed_selftest") == "FAIL_CLOSED_SELFTEST_PASSED")
    check("rodada completa, nenhum rito reaproveitado", (S.get("rite_checkpoints") or {}).get("reused") == 0)
    ext = S.get("external_inputs_v414") or {}
    check("entradas externas listadas", ext.get("verdict") == "EXTERNAL_INPUTS_LISTED__CHECKED_BY_SHA256__SOME_BYTES_ALSO_EMBEDDED")
    check("toda fonte pinada legivel", ext.get("sources") and all(x.get("read_as") == "reread" for x in ext["sources"]))
    pins = {r["rel"]: r["sha256"] for r in json.loads(rd(os.path.join(HERE, "MANIFESTO_DADO_DA_RODADA_v416.json")))["arquivos"]}
    seen = {r.get("cache"): r.get("sha256") for r in ext.get("cache") or []}
    moved = sorted(r for r, h in pins.items() if r not in OUTPUT_OVER_INPUT and seen.get(r) != h)
    side = {r["rel"]: r["sha256"] for r in json.loads(rd(os.path.join(HERE, "MANIFESTO_DADO_DA_RODADA_v416.json"))).get("ao_lado") or []}
    before = ext.get("before") or {}
    had = {r.get("rel"): r.get("sha256") for r in before.get("rows") or []}
    want = dict({"cache/" + r: h for r, h in pins.items()}, **side)
    check("entradas conferidas antes do calculo, todas iguais",
          before.get("all_same") is True and all(had.get(r) == h for r, h in want.items()),
          sorted(r for r, h in want.items() if had.get(r) != h)[:20])
    check("dado externo com os sha256 do manifesto", not moved, moved[:20])

    core = json.loads(rd(os.path.join(RUN, "um_absoluto.json")))["core"]
    core0 = json.loads(rd(os.path.join(NOS, "um_absoluto.json")))["core"]
    lad = core["external_ladder"]
    check("escada", [lad.get("n_theorems_clean"), lad.get("n_theorems_expected")] == [man["escada"][1]] * 2 and lad.get("all_verified") is True)
    kf = core["kernel_formalization"]
    check("kernel verificado", kf.get("all_verified") is True and kf.get("lake_build_ok") is True)
    check("entradas do hash", len(kf.get("formal_files_sha256") or {}) == man["entradas_do_hash"])
    cov = kf.get("axiom_coverage_v392") or {}
    check("cobertura", [cov.get("decl"), cov.get("thm"), cov.get("fora_do_trio")] == [man["cobertura"]["decl"], man["cobertura"]["thm"], 0], [cov.get("decl"), cov.get("thm"), cov.get("fora_do_trio")])
    qp = core.get("quantum_pillar_v384") or {}
    check("pilar calculado e selado", qp.get("mode") == "COMPUTE" and qp.get("all_verified") is True
          and str(qp.get("verdict", "")).startswith("TGL_QUANTUM_PILLAR_V1__FIVE_JUMP_GKLS__"), qp.get("verdict"))
    for n in man["registros"]:
        check("registro " + n, (core.get(n) or {}).get("all_verified") is True, (core.get(n) or {}).get("verdict"))
    N_SCAN0 = int(re.search(r"TOKEN_SCAN_(\d+)_FILES", str((core0.get("varredura_e_sorry_v392") or {}).get("verdict"))).group(1))
    N_DECL0 = int(core0["kernel_formalization"]["axiom_coverage_v392"]["decl"])
    check("a escada da base e' a do candidato", core0["external_ladder"]["n_theorems_expected"] == man["escada"][0])
    def norm(k, v):
        v = str(v)
        if k in LADDER_KEYS:
            v = re.sub(r"(?<!\d)%d(?!\d)" % man["escada"][1], str(man["escada"][0]), v)
        if k in SCAN_KEYS:
            v = v.replace("TOKEN_SCAN_%d_FILES" % (N_SCAN0 + len(man["pedras"])), "TOKEN_SCAN_%d_FILES" % N_SCAN0)
        if k in PROGRAM_HASH_KEYS:
            v = v.replace("%d_OF_%d_DECLARATIONS" % (man["cobertura"]["decl"], man["cobertura"]["decl"]), "%d_OF_%d_DECLARATIONS" % (N_DECL0, N_DECL0)).replace(man["sha256"][:16], S0["sha256"]["um.py"][:16])
        return v

    flag = lambda v: ((("all_verified" in v), type(v.get("all_verified")).__name__, v.get("all_verified"), "verdict" in v)
                      if isinstance(v, dict) else (False, None, None, False))
    lost = sorted(k for k, v in core0.items() if isinstance(v, dict) and k not in FREE and flag(core.get(k)) != flag(v))
    vkind = lambda d: type(d.get("verdict")).__name__ if isinstance(d, dict) else "absent"
    _qg, _qg0 = core.get("qg_closure") or {}, core0.get("qg_closure") or {}
    _qpre = "QG_CLOSURE_GATE_INSTALLED_FAIL_CLOSED__NEGATIVE_PROBES_PASS__CURRENT_STATE_"
    check("qg_closure: o veredito e o que fica ao lado sao os da base (o gate unico, sem mudanca nesta versao)",
          _qg.get("verdict") == _qg0.get("verdict") == _qpre + man["gate_esperado"]
          and isinstance(_qg0.get("verdict_before_final_proof"), str) and _qg.get("verdict_before_final_proof") == _qg0.get("verdict_before_final_proof"),
          [_qg.get("verdict"), _qg.get("verdict_before_final_proof")])
    MOVED_OK = set()
    moved_v = sorted(k for k, v in core0.items() if isinstance(v, dict) and "verdict" in v and k not in FREE | PREFIX_ONLY | MOVED_OK
                     and (vkind(core.get(k)) != vkind(v) or norm(k, (core.get(k) or {}).get("verdict")) != str(v.get("verdict"))))
    check("all_verified igual ao da base, presenca e valor, nos dois sentidos", not lost, lost)
    added_keys = sorted(set(core) - set(core0) - NEW_KEYS)
    check("nenhuma chave nova no nucleo fora das adicoes autorizadas", not added_keys, added_keys[:20])
    gone = sorted(set(core0) - set(core))
    check("nenhuma chave da base sumiu do nucleo", not gone, gone[:20])
    kind = lambda x: "number" if isinstance(x, (int, float)) and not isinstance(x, bool) else type(x).__name__
    retyped = sorted(k for k in set(core) & set(core0) if kind(core[k]) != kind(core0[k]))
    check("nenhuma chave da base mudou de tipo", not retyped, retyped[:20])
    check("nenhum veredito fora das diferencas congeladas", not moved_v, moved_v)

    # local re-reading with the key just sealed (contract R1, 4.3); the anchor here is the fresh output, never a publication
    check("importar so' com os pinos do candidato e da base", same_me and same_base)
    if same_me and same_base:
      try:
        spec = importlib.util.spec_from_file_location("um_pos", os.path.join(RUN, "um.py"))
        M = importlib.util.module_from_spec(spec)
        sys.modules["um_pos"] = M
        spec.loader.exec_module(M)
        objs = {n: rd(os.path.join(RUN, n)) for n in M._V414_SEAL_OBJECTS}
        r = M._v414_verify_local(me, objs, RUN, M._EMBEDDED_KERNEL_FILES, M.verificar, M.UM_VERSION)
        check("conferencia local dos tres objetos emitidos", not r, r[:8])
        bad = dict(objs, **{"um_absoluto.json": objs["um_absoluto.json"] + b" "})
        check("conferencia local: adulteracao recusada", bool(M._v414_verify_local(me, bad, RUN, M._EMBEDDED_KERNEL_FILES, M.verificar, M.UM_VERSION)))
      except Exception as e:
        check("releitura local executou", False, repr(e)[:300])

rec = {"quando": datetime.datetime.now().isoformat(timespec="seconds"), "n": len(C), "n_ok": sum(c["ok"] for c in C), "checagens": C}
rec["veredito"] = "TUDO_BATE" if rec["n"] and rec["n_ok"] == rec["n"] else "NAO_BATE"
p = os.path.join(HERE, "CONFERENCIA_POS_RODADA_v416_%s.json" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S"))
with open(p, "w", encoding="utf-8", newline="\n") as f:
    json.dump(rec, f, ensure_ascii=False, indent=1)
for c in C:
    if not c["ok"]:
        print("FALHA", c["checagem"], str(c["detalhe"])[:500])
print(rec["veredito"], rec["n_ok"], "de", rec["n"], p)
sys.exit(0 if rec["veredito"] == "TUDO_BATE" else 2)
