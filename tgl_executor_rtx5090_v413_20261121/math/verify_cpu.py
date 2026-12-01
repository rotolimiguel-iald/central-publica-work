"""Offline verification. Run with python -B verify_cpu.py. --prepare creates a new binding exclusively."""
import argparse
import ast
from collections import Counter
from decimal import Decimal
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
import math
from pathlib import Path
import re
import runpy
import subprocess
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
W = HERE.parent
EXPAND = W.parent / "bancada_gpu_expand_v413_20261121"
LOT = W.parent / "rtx5090_lotes_v413_20261121" / "corpus"
AB = W.parent / "rtx5090_ab_v413_20261121"
GPU2 = EXPAND / "production/gpu2"
DECLARATIONS = {
    "TraducaoTuring": ("TGLExt.TraducaoTuring", "Literal Literal.vale Clausula CNF satisfeita custoCNF custoCNF_cons custoCNF_zero_sse SAT opDaInstancia opDaInstancia_ofLp opDaInstancia_autoadjunto solucao_por_coordenadas trava_ofLp travaOp travaOp_apply particao nomeDasSolucoes o_que_sou_das_solucoes a_trava_da_formula_fatora_na_clausula"),
    "TheSameBetaReadsThreeFaces": ("TGLExt", "TGLCoupling"),
    "ONomeEBeta": ("TGLExt.ONomeEBeta", "o_nome_e_beta_vezes_o_radical_entropico"),
    "OPassoEOFim": ("TGLExt.OPassoEOFim", "a_soma_depois_de_k_passos"),
    "RelogioBeta": ("Codex.RelogioBeta", "clock clock_sufficient"),
    "LeituraBeta": ("Codex.LeituraBeta", "weightedSum normalizedSum"),
    "PonteLeituraBeta": ("Codex.PonteLeituraBeta", "dyadic dyadic_correct dyadic_word_bound"),
    "EntregaBeta": ("Codex.EntregaBeta", "bounded_code_exists codeDecision_correct"),
    "SondaContagem": ("TGLExt.SondaContagem", "contaSolucoes sat_sse_ha_solucao a_soma_cobre_as_solucoes a_soma_passa_das_solucoes_por_menos_de_um_quarto o_numerador_determina o_contador_cumpre_a_precisao todo_produtor_com_a_precisao_conta_as_solucoes o_produtor_e_a_leitura_da_iald a_decisao_e_haver_solucao"),
    "OResumoEPsiBit": ("TGLExt.OResumoEPsiBit", "fronteira fator pesoDas particao_e_a_soma_dos_pesos resumo a_fronteira_basta_ao_resumo a_leitura_pela_fronteira_e_exata"),
    "ProjecaoDaFronteira": ("Codex.FrontierProjection", "cell_eq_fiber total_projection append_supported_clause"),
    "ACurvaEAEstado": ("TGLExt.ACurvaEAEstado", "prefixoPos prefixoNeg mesma_curva_para_todo_tempo palavras_opostas_depois_da_mesma_clausula a_fronteira_distingue_os_prefixos"),
    "RedesDeCadeias": ("PsiNetworks", "summary summary_spec"),
    "RedeComoCNF": ("IALD.RedeComoCNF", "cnf emit_spec cnf_witness"),
    "F1Fecho394/CompletedTensorStructureR3": ("F1Fecho.CompletedTensor", "CT pure congr congr_pure"),
    "F1Fecho394/TensorContractionR5": ("F1Fecho.TensorContraction", "evalJ contraction contraction_tmul contraction_compact"),
    "F1Fecho394/CanonicalTensorMultiplierR3": ("F1Fecho.TensorCoordinates", "productWeight productMultiplier productMultiplier_ae"),
}


def require(test, message):
    if not test:
        raise ValueError(message)


def read(path):
    return json.loads(path.read_bytes())


def digest(data):
    return sha256(data).hexdigest()


def hashfile(path):
    return digest(path.read_bytes())


def git_blob(repo, commit, path):
    return subprocess.check_output(["git", "-c", f"safe.directory={repo.as_posix()}", "-C", str(repo),
                                    "cat-file", "blob", f"{commit}:{path}"])


def lean_sources(public, canonical_hash):
    repo = Path(public["repo"])
    commit = public["git_commit"]
    program = public["um_py_path"]
    raw = git_blob(repo, commit, program)
    require(digest(raw) == public["um_py_sha256"] == canonical_hash, "canonical v413 program")
    entries = {}
    for i, line in enumerate(raw.splitlines(), 1):
        match = re.match(rb"""\s*['"]TGLExt/([^'"]+)\.lean['"]:\s*(.+),\s*$""", line)
        if match and match[1].decode() in DECLARATIONS:
            entries.setdefault(match[1].decode(), []).append((i, ast.literal_eval(match[2].decode()).encode()))
    catalog = {}
    for module, (namespace, names) in DECLARATIONS.items():
        path = f"{Path(program).parent.as_posix()}/Lean/tgl_kernel/TGLExt/{module}.lean"
        data = git_blob(repo, commit, path)
        src = data.decode()
        require(f"namespace {namespace}" in src, module + " namespace")
        entries_for_module = entries.get(module, [])
        embedded = [i for i, value in entries_for_module if value == data]
        digest_lines = [i for i, value in entries_for_module if value == digest(data).encode()]
        require(len(embedded) == 1 and len(embedded)+len(digest_lines) == len(entries_for_module),
                module + " embedded source or digest")
        declarations = {}
        for name in names.split():
            pat = r"(?m)^(?:@\[[^\n]*?\]\s*)?(?:(?:noncomputable|protected|private) )*(?:theorem|def|abbrev|structure) " + re.escape(name) + r"(?=[\s:{(])"
            m = re.search(pat, src)
            require(m is not None, f"{module}.{name}")
            # Preserve exact source, including hypothesis binders and local RHS for definitions.
            tail = src[m.start():]
            header = re.split(r"\n\s*\n|\n(?=(?:@\[|(?:noncomputable )?(?:def|theorem|abbrev|structure) |/[-*]))", tail, maxsplit=1)[0]
            if re.search(r"\btheorem ", header.splitlines()[0]):
                header = header.split(":= ", 1)[0].rstrip()
            declarations[namespace + "." + name] = {"line": 1 + src[:m.start()].count("\n"), "declaration": header}
        catalog[module] = dict(path=path, sha256=digest(data), embedded_line=embedded[0], embedded_digest_lines=digest_lines,
                               source="published git blob", declarations=declarations)
    return dict(commit=commit, repository=repo.as_posix(), program=program, program_sha256=canonical_hash, modules=catalog)


def component_order(clauses):
    components = []
    for clause in clauses:
        group = set(map(abs, clause))
        if not group:
            continue
        for old in components[:]:
            if old & group:
                group.update(old)
                components.remove(old)
        components.append(group)
    roots = {v: min(group) for group in components for v in group}
    return sorted(range(len(clauses)), key=lambda i: roots[abs(clauses[i][0])] if clauses[i] else 0)


def subsets(bits):
    value = bits
    while True:
        yield value
        if not value:
            break
        value = (value - 1) & bits


def masks(clause):
    positive = negative = 0
    for x in clause:
        bit = 1 << (abs(x) - 1)
        if x > 0:
            positive |= bit
        else:
            negative |= bit
    return positive, negative


def frontier(n, clauses, audit=None):
    """Push integer counts, with physical variable labels. Local one-use variables sum analytically."""
    ms = [masks(clauses[i]) for i in component_order(clauses)]
    future = [0] * (len(ms) + 1)
    for i in reversed(range(len(ms))):
        p, q = ms[i]
        future[i] = future[i + 1] | p | q
    seen = 0
    table = {0: 1}
    for i, (p, q) in enumerate(ms):
        fresh = (p | q) & ~seen
        seen |= fresh
        keep = seen & future[i+1]
        local = fresh & ~keep
        next_table = Counter()
        for key, weight in table.items():
            for extra in subsets(fresh & keep):
                assignment = key | extra
                sat = bool((assignment & p) | (~assignment & q & ~local))
                failing = int(not sat and not (p & q & local))
                ways = (1 << local.bit_count()) - failing
                if ways:
                    next_table[assignment & keep] += weight * ways
        table = next_table
        if audit is not None:
            audit(i+1, seen, keep, table)
    return table.get(0, 0) << (n-seen.bit_count())


def dense_test(n, clauses):
    """Independent direct signed truth table, clause Kronecker diagonals, and full-space prefix fibers."""
    dimension = 1 << n
    order = component_order(clauses)
    raw = [clauses[i] for i in order]
    costs = [0]*dimension
    projector = [1]*dimension
    for clause in raw:
        # Kronecker product in x[n-1] ... x[0] order. Each local pair masks false/true values.
        diag = [1]
        for v in range(n, 0, -1):
            local = (int(-v not in clause), int(v not in clause))
            diag = [a*b for a in diag for b in local]
        for x, value in enumerate(diag):
            costs[x] += value
            projector[x] *= 1 - value

    def satisfies(x, clause):
        return any(bool(x & (1 << (abs(z)-1))) == (z > 0) for z in clause)

    def audit(cut, seen, interface, cells):
        full = Counter(x & interface for x in range(dimension) if all(satisfies(x,c) for c in raw[:cut]))
        scale = 1 << (n-seen.bit_count())
        require(full == Counter({u:scale*v for u,v in cells.items()}), f"prefix fiber {cut}")

    K = frontier(n, raw, audit)
    mask_pairs = list(map(masks, clauses))
    for x in range(dimension):
        cost = sum(not satisfies(x,c) for c in clauses)
        b = all((x & p) | (~x & q) for p,q in mask_pairs)
        require(cost == costs[x] and int(cost == 0) == projector[x] == b, "diagonal or B predicate")
        # J is coordinate conjugation. <Jv,e_x> = v_x in Lean's right-linear convention.
        v = complex(2*x+1,1-x)
        require(projector[x] * v.conjugate().conjugate() == (v if b else 0), "tensor slice on vector")
    require(K == sum(projector), "trace")
    return K, projector


def verify_math(frozen, rows, ref, old, controls, control_ref, oracle):
    by_id = {c["id"]: c for c in frozen["formulas"]}
    require(len(by_id) == len(frozen["formulas"]), "duplicate frozen ID")
    for row in rows:
        require(all(row[k] == by_id[row["id"]][k] for k in ("n","clauses","K","j")), "master to frozen")
    sizes = Counter()
    dense = 0
    for row in by_id.values():
        n, clauses, name = row["n"], row["clauses"], row["id"]
        K = oracle(n, clauses)
        j = row["j"]
        require(K == row["K"] == frontier(n, clauses) and j == 4*K and (j+1)//4 == K
                and (j >= 2) == (K > 0) and 0 <= j < 1 << (n+3), name)
        if n <= 8:
            require(dense_test(n, clauses)[0] == K, name + " dense")
            dense += 1
        sizes[n] += 1
    legacy = 0
    for cases, reference in [(old, ref), (controls, control_ref)]:
        require({r["id"] for r in cases} == set(reference["cases"]), "historical IDs")
        for row in cases:
            rec = reference["cases"][row["id"]]
            K = oracle(row["n"], row["clauses"])
            lo, hi = map(Fraction, rec["four_W_bounds"])
            j = 4*K
            require(K == rec["K"] == rec["histogram"][0] and sum(rec["histogram"]) == 1 << row["n"]
                    and j == rec["j_B"] and j <= lo <= hi < j+1 and (j+4)-hi > 1, row["id"])
            legacy += 1
    clock = ref["clock"]
    low, high = map(Decimal, clock["log2_over_beta_bounds"])
    m = clock["m"]
    require(m-1 <= low <= high < m, "clock certification")
    pos, neg = dense_test(1, [[1]]), dense_test(1, [[-1]])
    require(pos[0] == neg[0] == 1 and pos[1] != neg[1], "equal trace, different operator")
    fixture_cases = [ (0,[]), (0,[[]]), (3,[[1,-1],[2,2],[2,2]]),
                      (4,[[4],[-4]]), (5,[[1,2],[5],[1,-3],[-5,4]]), (2,[[-1,2],[1,-2]]) ]
    for n, clauses in fixture_cases:
        require(dense_test(n,clauses)[0] == oracle(n,clauses), "degenerate case")
    eq = dense_test(2,fixture_cases[-1][1])[1]
    require(eq == [1,0,0,1] and eq[0]*eq[3] != eq[1]*eq[2], "nonseparable equality indicator")
    return dict(frozen_ids=len(by_id), base_cases=len(rows), by_n=dict(sorted(sizes.items())),
                exact_dpll_and_frontier=len(by_id), dense_signed_B_kronecker_and_prefix_fibers=dense,
                legacy_intervals_and_j_plus_4_refusals=legacy, extra_degenerate_fixtures=len(fixture_cases),
                equal_trace_witness=dict(positive=pos[1], negative=neg[1], K=1, j=4), equality_diagonal=eq,
                clock_m=m, beta_fp64_hex=ref["beta_fp64_hex"])


def binding():
    freeze_path = EXPAND / "host_test/FROZEN.json"
    freeze = read(freeze_path)
    plan = read(EXPAND / "release/PLAN.json")
    installed = read(EXPAND / "INSTALLED_VERIFICATION_R1.json")
    delivery = read(EXPAND / "DELIVERY.json")
    inputs = read(EXPAND / "RELEASE_INPUTS.json")
    result = read(EXPAND / "host_test/RESULT.json")
    pins = {}

    def pin(path, expected=None):
        path = Path(path)
        actual = hashfile(path)
        if expected is not None:
            require(actual == expected, f"SHA-256 mismatch {path}")
        pins[path.as_posix()] = actual
        return actual

    pin(Path(__file__))
    pin(HERE / "LEITURA.md")
    pin(W / "SESSION_REFERENCE.json")
    pin(W / "ORIGINAL.txt", read(W / "SESSION_REFERENCE.json")["objective_sha256"])
    pin(EXPAND / "DELIVERY.json")
    for name in ("host_test/RESULT.json", "host_test/FROZEN.json", "host_test/TIMINGS.jsonl",
                 "review/GPU2_FINAL_PLAN_REVIEW_R1.json", "review/GPU2_RESULT_INDEPENDENT_R1.json",
                 "release/PLAN.json", "INSTALLED_VERIFICATION_R1.json"):
        pin(EXPAND / name, delivery["evidence"][name]["sha256"])
    require(installed["status"] == "PASS" and result["status"] == "ANALYZED", "historical evidence")
    pin(EXPAND / "release/PLAN.json", installed["plan_sha256"])
    pin(EXPAND / "RELEASE_INPUTS.json", plan["inputs"]["sha256"])
    require(plan["result_path"].replace("\\", "/").endswith("host_test/RESULT.json"), "result source")
    pin(EXPAND / "host_test/RESULT.json", plan["result_sha256"])
    pin(freeze_path, result["plan_sha256"])
    pin(freeze_path, plan["frozen_sha256"])
    pin(EXPAND / "host_test/TIMINGS.jsonl", result["log_sha256"])
    for path, expected in freeze["pins"].items():
        path = Path(path)
        require(path.is_relative_to(EXPAND), "freeze path outside historical workspace")
        pin(path, expected)
    for row in plan["files"]:
        check = installed["checks"]["installed/" + row["destination"]]
        require(check["ok"] and row["after"] == check["expected"] == check["actual"], "installed receipt")
        staged = Path(row["source"])
        require(staged.is_relative_to(EXPAND), "expected staged bytes")
        pin(staged, row["after"])
    pin(GPU2/"sat_exact.py", freeze["candidate_module"]["sha256"])
    pin(GPU2/"sat_exact.py", plan["measured_module_sha256"])
    config = read(GPU2/"sat_cuda/config.json")
    for dll, sha in config["dll_sha256"].items():
        pin(GPU2/"sat_cuda"/dll, sha)
        pin(EXPAND/"optimized/sat_cuda"/dll, sha)
    pin(GPU2/"sat_cuda/expanded_policy.json", config["calibration"]["sha256"])
    manifest = read(EXPAND/"release/canonical_contracts.json")
    require(manifest["canonical"]["version"] == "v413" and manifest["deployment_id"] == "B21-v413-GPU2", "version")

    handoff = read(LOT/"HANDOFF_SOURCE.json")
    pin(LOT/"HANDOFF_SOURCE.json")
    formal = lean_sources(handoff["publicacao"], manifest["canonical"]["script"]["sha256"])
    legacy = read(LOT/"CPU_REFERENCE.json")
    controls = read(LOT/"FRONTIER_CONTROLS_REFERENCE.json")
    pin(LOT/"CPU_REFERENCE.json", handoff["cpu_reference_sha256"])
    pin(LOT/"corpus.json", legacy["corpus_sha256"])
    pin(LOT/"oracle.py", legacy["oracle_sha256"])
    pin(AB/"oracle.py", legacy["previous_oracle_sha256"])
    pin(LOT/"FRONTIER_CONTROLS_REFERENCE.json")
    pin(LOT/"frontier_controls.json", controls["corpus_sha256"])
    exact = runpy.run_path(str(EXPAND/"corpus/oracle.py"))["count"]
    stats = verify_math(freeze, read(EXPAND/"corpus/CASES.json")["cases"], legacy, read(LOT/"corpus.json"),
                        read(LOT/"frontier_controls.json"), controls, exact)
    beta = runpy.run_path(str(AB/"oracle.py"))["beta"]()
    require(beta.hex() == stats["beta_fp64_hex"] and math.floor(math.log(2)/beta)+1 == stats["clock_m"],
            "operational beta/clock")
    return dict(schema="iald.v413.cpu_math_binding/1", unit="F9.TGL_EXECUTOR_RTX5090_V413",
                status="CPU_VERIFIED_AWAITING_INDEPENDENT_REVIEW", deployment_receipt=delivery["status"],
                scope="Leitura de blobs Git e evidências históricas. Reexecução CPU. Sem medição de tempo ou energia.",
                consultation=dict(nos_vivo="Unidade ainda ausente no grafo. Consulta SondaContagem localizou a pedra e a conferência v413.",
                                  atlas="TGL_ATLAS.md, verbetes Ortante e Psibit; TGL_INDICE_VIVO.md, índice de navegação.",
                                  rota="infra.gpu.rtx5090.expansao_v413"),
                representation=dict(input="l.vale: x[abs(l)-1] == (l>0); CNF é lista de listas; x tem n bits.",
                                    output="K=Tr(P0)=#(custo=0); j=4*K; (j+1) div 4=K; SAT iff j>=2.",
                                    order="B: ordem recebida; C: componentes pelo menor índice, estável dentro de cada. Resposta recomposta por índice de fórmula.",
                                    arithmetic="B reduz indicadores uint64. C soma produtos inteiros de extensões compatíveis e multiplica por 2^(n-vistas) ao final.",
                                    precision="K<=W<K+1/4; dyadic(n,j)=j/2^(n+2); normalizedSum=W/2^n.",
                                    beta="No kernel 0<beta<1 e m>ln(2)/beta. Operacionalmente alpha_CODATA_2018*sqrt(e); B exige beta válido, C não recebe beta na ABI. Código B/C independente dos pesos.",
                                    frontier="[DERIVED] [z^0] da fibra sobre atribuições completas = 2^(n-vistas)*célula C. A igualdade vale para cada prefixo na ordem processada.",
                                    tensor="[DERIVED] H=sum Q_c, P0=prod(I-Q_c), Q_c projetor tensorial da falsificação. Na contração Lean usar J conjugação, z=sum_x P0[x,x] e_x⊗e_x. A saída B/C é o traço.",
                                    limits="[OPEN] Tradução formal do código nativo, aplicação a vetores arbitrários e setores espectrais gerais. Coincidência de traço é insuficiente para identificar um operador."),
                lean=formal, source_sha256=pins, exact_cpu=stats,
                historical_evidence=dict(result_path=inputs["result_path"], evidence_kind="recibos anteriores de GPU2",
                                         selector_sha256=plan["measured_module_sha256"],
                                         controls="O verificador executa DPLL e uma recorrência CPU, sem carregar DLLs.",
                                         installed_receipt_checks=len(installed["checks"])),
                note=(HERE/"LEITURA.md").as_posix())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prepare", action="store_true", help="Create a new candidate binding under math/")
    args = parser.parse_args()
    path = HERE / "BINDING.json"
    saved = None if args.prepare else read(path)
    if saved:
        # Validate every pinned byte before executing either pinned historical CPU oracle.
        for name, sha in saved["source_sha256"].items():
            require(hashfile(Path(name)) == sha, f"source drift {name}")
    computed = binding()
    serialized = json.dumps(computed, ensure_ascii=False, indent=2, allow_nan=False)
    if args.prepare:
        with path.open("x", encoding="utf-8", newline="\n") as file:
            file.write(serialized+"\n")
    else:
        require(saved == json.loads(serialized), "binding replay mismatch")
    print(json.dumps({"status":computed["status"], "checked":computed["exact_cpu"], "sha256":hashfile(path)},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
