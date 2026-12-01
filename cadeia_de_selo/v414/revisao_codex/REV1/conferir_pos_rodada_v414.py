# -*- coding: utf-8 -*-
"""conferir_pos_rodada_v414.py -- the post-run checker (contract R1, section 3: frozen before the run). Exit 0 only if all checks hold."""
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
RUN = r"C:\t\k414c\rodada"
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
FREE = {"quantum_pillar_reuse_v386", "quantum_pillar_reproducibility_v385"}     # frozen in contract R1
rd = lambda p: open(p, "rb").read()
sha = lambda b: hashlib.sha256(b).hexdigest()
C = []


def check(name, ok, detail=None):
    C.append({"checagem": name, "ok": bool(ok), "detalhe": detail})


man = json.loads(rd(os.path.join(HERE, "CANDIDATO_v414.json")))
out = rd(os.path.join(RUN, "rodada_v414_stdout.txt")).decode("utf-8", "replace")
check("RITO_RC=0", out.rstrip().endswith("RITO_RC=0"))
check("nenhum registro ou bloco caiu em AVISO de execucao", not re.search(r"AVISO: .{0,90}(nao rodaram|nao rodou|RUNTIME)", out),
      re.findall(r"AVISO: .{0,160}", out)[:8])
sp = os.path.join(RUN, "um_absoluto_selo.json")
check("selo existe", os.path.exists(sp))
if os.path.exists(sp):
    seal_b = rd(sp)
    S = json.loads(seal_b)
    S0 = json.loads(rd(os.path.join(NOS, "um_absoluto_selo.json")))
    check("a base no Nos ainda e' a v413 selada", S0.get("um_version") == "v413" and sha(rd(os.path.join(NOS, "um.py"))) == S0["sha256"]["um.py"])
    me = rd(os.path.join(RUN, "um.py"))
    check("um.py e' o candidato revisado", sha(me) == man["sha256"] == S["sha256"]["um.py"])
    check("versao v414", S.get("um_version") == "v414")
    for name, h in sorted(S["sha256"].items()):
        p = os.path.join(RUN, name)
        check("selo pina o disco: " + name, os.path.exists(p) and sha(rd(p)) == h)
    check("hash formal previsto", S.get("formal_source_hash") == man["hash_formal_previsto"], S.get("formal_source_hash"))
    check("gate igual", S.get("qg_closure_verdict") == S0.get("qg_closure_verdict"))
    check("autoteste fail-closed", S.get("fail_closed_selftest") == "FAIL_CLOSED_SELFTEST_PASSED")
    check("rodada completa, nenhum rito reaproveitado", (S.get("rite_checkpoints") or {}).get("reused") == 0)
    ext = S.get("external_inputs_v414") or {}
    check("entradas externas listadas", ext.get("verdict") == "EXTERNAL_INPUTS_LISTED__DATA_IS_NOT_INSIDE_THE_SINGLE_FILE")
    check("toda fonte pinada legivel", ext.get("sources") and all(x.get("read_as") == "reread" for x in ext["sources"]))
    pins = {r["rel"]: r["sha256"] for r in json.loads(rd(os.path.join(HERE, "MANIFESTO_DADO_DA_RODADA_v414.json")))["arquivos"]}
    seen = {r.get("cache"): r.get("sha256") for r in ext.get("cache") or []}
    moved = sorted(r for r, h in pins.items() if seen.get(r) != h)
    check("dado externo com os sha256 do manifesto", not moved, moved[:20])

    core = json.loads(rd(os.path.join(RUN, "um_absoluto.json")))["core"]
    core0 = json.loads(rd(os.path.join(NOS, "um_absoluto.json")))["core"]
    lad = core["external_ladder"]
    check("escada", [lad.get("n_theorems_clean"), lad.get("n_theorems_expected")] == [man["escada"][1]] * 2 and lad.get("all_verified") is True)
    kf = core["kernel_formalization"]
    check("kernel verificado", kf.get("all_verified") is True and kf.get("lake_build_ok") is True)
    check("entradas do hash", len(kf.get("formal_files_sha256") or {}) == man["entradas_do_hash"])
    cov = kf.get("axiom_coverage_v392") or {}
    check("cobertura", [cov.get("decl"), cov.get("thm"), cov.get("fora_do_trio")] == [45015, 33617, 0], [cov.get("decl"), cov.get("thm"), cov.get("fora_do_trio")])
    qp = core.get("quantum_pillar_v384") or {}
    check("pilar calculado e selado", qp.get("mode") == "COMPUTE" and qp.get("all_verified") is True
          and str(qp.get("verdict", "")).startswith("TGL_QUANTUM_PILLAR_V1__FIVE_JUMP_GKLS__"), qp.get("verdict"))
    for n in man["registros"]:
        check("registro " + n, (core.get(n) or {}).get("all_verified") is True, (core.get(n) or {}).get("verdict"))
    norm = lambda s: re.sub(r"(?<!\d)18742(?!\d)", "18498", str(s)).replace("TOKEN_SCAN_1926_FILES", "TOKEN_SCAN_1917_FILES")
    lost = sorted(k for k, v in core0.items() if isinstance(v, dict) and v.get("all_verified") is True and k not in FREE
                  and (core.get(k) or {}).get("all_verified") is not True)
    moved_v = sorted(k for k, v in core0.items() if isinstance(v, dict) and v.get("verdict") is not None and k not in FREE
                     and norm((core.get(k) or {}).get("verdict")) != norm(v.get("verdict")))
    check("nada deixou de selar", not lost, lost)
    check("nenhum veredito fora das diferencas congeladas", not moved_v, moved_v)

    # local re-reading with the key just sealed (contract R1, 4.3); the anchor here is the fresh output, never a publication
    spec = importlib.util.spec_from_file_location("um_pos", os.path.join(RUN, "um.py"))
    M = importlib.util.module_from_spec(spec)
    sys.modules["um_pos"] = M
    spec.loader.exec_module(M)
    files = {n: rd(os.path.join(RUN, n)) for n in M._V414_CUSTODY_FILES}
    r = M._v414_reread(me, M._EMBEDDED_KERNEL_FILES, M.verificar, lambda k, n: files[n])
    check("releitura local: mesma chave", r["accepted"] is True, r["reasons"])
    bad = dict(files, **{"um_absoluto.json": files["um_absoluto.json"] + b" "})
    check("releitura local: adulteracao recusada", not M._v414_reread(me, M._EMBEDDED_KERNEL_FILES, M.verificar, lambda k, n: bad[n])["accepted"])

rec = {"quando": datetime.datetime.now().isoformat(timespec="seconds"), "n": len(C), "n_ok": sum(c["ok"] for c in C), "checagens": C}
rec["veredito"] = "TUDO_BATE" if rec["n"] and rec["n_ok"] == rec["n"] else "NAO_BATE"
p = os.path.join(HERE, "CONFERENCIA_POS_RODADA_v414_%s.json" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S"))
with open(p, "w", encoding="utf-8", newline="\n") as f:
    json.dump(rec, f, ensure_ascii=False, indent=1)
for c in C:
    if not c["ok"]:
        print("FALHA", c["checagem"], str(c["detalhe"])[:500])
print(rec["veredito"], rec["n_ok"], "de", rec["n"], p)
sys.exit(0 if rec["veredito"] == "TUDO_BATE" else 2)
