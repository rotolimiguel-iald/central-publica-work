"""Mutate one observation at a time in memory. A wrong refusal reason fails the run."""
import copy
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from references import B, S, V, HERE, read, require, dump, pin
from generate import INPUT, SCRIPT, load
from build_t17 import transform

v = load()
info = v.ler_nos(S, "v417")
seal, core, index, table, records = v._t17_sealed(info)
kf = core["kernel_formalization"]
files = kf["formal_files_sha256"]
ext, expected = v._t17_index(seal, core, index, files)
k = read(INPUT)
seen = {r["path"] for r in k["pedras"]}
home = v._t17_partition(k, ext, seen, set())
logs = {key: Path(k[key]["path"]).read_bytes() for key in ("build_full_log", "audit_log")}
audit = v._t17_stdout(logs["audit_log"], kf["audit_stdout_sha256"], "audit")
sources, totals = v._t17_audit(audit, kf, ext, expected)
blobs = v._t17_git(index)
rows = {r[0]: r for r in index["files"]}
root = Path(k["arvore"])
baseline = read(HERE / "ENSAIO.json")
require(baseline["T17_ensaio"] and pin(SCRIPT) == baseline["pinos"][SCRIPT.name]
        and pin(INPUT) == baseline["pinos"][INPUT.name], "different verifier or input")
prior = read(B / "T17_REVISAO/R3_REPLAY/REVISAO.json")
samples = read(B / "T17_REVISAO/REVISAO.json")["extra_controls"]
flags = read(V / "kernel/FLAGS_v417.json")["flags"]
key, decl, module, _ = flags[0]
removed = samples["flag_removed_same_module_coverage"]
hrel = samples["changed_header_accepted_by_inverse"]
irel = samples["one_import_left_unrelocated_accepted_by_inverse"]
row = rows[hrel]
header = (root / hrel).read_bytes()
body = (root / irel).read_bytes()
proofs = {}


def control(label, reason, operation):
    require(label not in proofs, label)
    try:
        operation()
    except v.Recusa as exc:
        code = str(exc).split()[0]
        require(code == "T17_" + reason, (label, code, reason))
        proofs[label] = dict(rejeitado=True, motivo=code)
    else:
        raise AssertionError(label)


def check_flags(c=core, t=table, s=records, p=sources):
    return v._t17_flags(seal, c, t, s, p, home, ext)


def check_index(i=index, c=core, seal_value=seal):
    return v._t17_index(seal_value, c, i, files)


def data_check(rel, raw):
    r = rows[rel]
    v._t17_bytes(raw, blobs[r[3]], index, r, files[rel])


def changed_row(pos, value):
    clone = row.copy()
    clone[pos] = value
    require(clone != row, "ineffective mutation")
    return dict(index, files=[clone if r[0] == hrel else r for r in index["files"]])


def change_source(name, source):
    return dict(sources, **{name: source})


def edited_flags():
    specs = copy.deepcopy(records)
    lookup = {s["nome"]: s["kernel_flags"] for s in specs}
    lookup["pedras_v417"].remove(removed)
    lookup["bancadas_v417"].append(removed)
    return specs


def audit_check(text, changed=kf, claim=expected):
    return v._t17_audit(text, changed, ext, claim)


# First establish the unmodified fixtures. No acceptance is inferred from exceptions.
check_flags()
data_check(hrel, header)
data_check(irel, body)
require(sources[decl] == module.replace(".", "/") + ".lean", decl)
other = next(r for r in flags if r[2] != module)
new_header = header.replace(b"Third-party source", b"Third-party SOURCE", 1)
unmoved = re.sub(rb"(?m)^(.*?\bimport\s+(?:all\s+)?)TGLExt\.(CLRSLean\b)", rb"\1\2", body, count=1)
require(new_header != header and unmoved != body, "fixture unchanged")
reduced = {key: val for key, val in table.items() if key != removed}
require({sources[n] for key, n in reduced.items() if sources[n] in home} == home and
        len(reduced) == len(table) - 1, "suppression must preserve all modules")
fake_index = changed_row(0, sorted(home)[0])
wrong_blob = changed_row(3, "0" * 40)
wrong_report = dict(kf["axiom_report"])
wrong_report[decl] = wrong_report[decl] + ["extra"]
control("corpo externo alterado", "FORWARD_BYTES", lambda: data_check(hrel, header + b"\n"))
control("módulo da casa apresentado como dependência", "INDEX_PATH", lambda: check_index(fake_index))
control("origem Git divergente", "GIT_TREE_BLOB", lambda: v._t17_git(wrong_blob))
control("bandeira retirada", "FALSE_FLAG",
        lambda: check_flags(c=dict(core, kernel_formalization=dict(kf, **{key: False}))))
control("proveniência trocada", "MODULE_FLAGS", lambda: check_flags(p=change_source(decl, sources[other[1]])))
control("axioma extra", "AXIOM_SIGNATURE", lambda: audit_check(audit, dict(kf, axiom_report=wrong_report)))
control("cabeçalho alterado", "FORWARD_BYTES", lambda: data_check(hrel, new_header))
control("import sem realocação", "FORWARD_BYTES", lambda: data_check(irel, unmoved))
control("linha suprimida com módulo presente", "MODULE_FLAGS", lambda: check_flags(t=reduced))
control("bandeira transferida entre registros", "FLAG_COUNT", lambda: check_flags(s=edited_flags()))
require(proofs.keys() == prior["controls"].keys() and len(proofs) == 10, "R3 coverage")
ten = dict(proofs)
proofs.clear()
swapped = dict(table)
swapped[key], swapped[other[0]] = swapped[other[0]], swapped[key]
control("pares trocados com totais preservados", "MODULE_FLAGS", lambda: check_flags(t=swapped))
new_keys = {r[0] for r in flags}
old_key = next(a for a in table if a not in new_keys)
control("bandeira da v416 perdida", "PREVIOUS_FLAGS",
        lambda: check_flags(t={a: n for a, n in table.items() if a != old_key}))
control("fonte de terceiro recebe bandeira", "FLAG_ORIGIN", lambda: check_flags(p=change_source(decl, hrel)))
control("colisão com auditoria", "OVERLAP", lambda: v._t17_partition(k, ext, seen, {hrel}))
control("externo ausente do delta", "EXTERNAL_DELTA", lambda: v._t17_partition(k, ext, seen - {hrel}, set()))
control("casa omitida", "HOUSE_DELTA", lambda: v._t17_partition(k, ext, seen - {sources[decl]}, set()))
control("troca de baseline", "BASE_V416", lambda: v._t17_partition(dict(k, formal_files_antes={}), ext, seen, set()))
control("programa alterado", "SEALED_BYTES", lambda: v._t17_sealed(dict(info, _raw=info["_raw"] + b"\n")))
control("core com pino divergente", "SEALED_BYTES",
        lambda: v._t17_sealed(dict(info, core=dict(info["core"], sha256="0" * 64))))
control("selo divergente", "SEAL", lambda: v._t17_sealed(dict(info, _selo_raw=info["_selo_raw"] + b" ")))
control("manifesto em memória divergente", "CACHED_MANIFEST", lambda: v._t17_sealed(dict(info, _kernel_man={})))
control("índice duplicado", "INDEX_PATH", lambda: check_index(dict(index, files=index["files"] + [row])))
control("índice incompleto", "INDEX_COVERAGE", lambda: check_index(dict(index, files=index["files"][1:])))
control("commit divergente", "CORE_IDENTITY", lambda: check_index(dict(index, commit="0" * 40)))
record = core["biblioteca_de_terceiros_v417"]
control("registro sem verificação", "CORE_RECORD",
        lambda: check_index(c=dict(core, biblioteca_de_terceiros_v417=dict(record, all_verified=False))))
control("total externo difere do selo", "SEAL_RECORD",
        lambda: check_index(seal_value=dict(seal, third_party_v417=dict(seal["third_party_v417"], n_declarations=1))))
control("sha256 da origem", "ORIGINAL_SHA256", lambda: v._t17_forward(blobs[row[3]] + b" ", index, row))
control("pino de integração", "INTEGRATED_SHA256",
        lambda: v._t17_bytes(header, blobs[row[3]], index, row, "0" * 64))
control("pino do audit", "STDOUT", lambda: v._t17_stdout(
        logs["audit_log"].replace(b"TGL_DECL_SOURCE", b"TGL_DECL_sOURCE", 1), kf["audit_stdout_sha256"], "audit"))
control("pino do build", "STDOUT", lambda: v._t17_stdout(logs["build_full_log"], "0"*64, "build"))
ext_name = next(n for n in sources if sources[n] in ext)
source_line = next(line for line in audit.splitlines() if line.startswith("TGL_DECL_SOURCE\t" + ext_name + "\t"))
control("fonte externa omitida", "SOURCE_MAP", lambda: audit_check(audit.replace(source_line + "\n", "", 1)))
control("fonte externa duplicada", "DUPLICATE_SOURCE", lambda: audit_check(audit + "\n" + source_line + "\n"))
missing = audit.replace("\n'" + ext_name + "' ", "\nREMOVED ")
require(missing != audit, "missing declaration not exercised")
control("declaração externa omitida", "INCOMPLETE_AUDIT", lambda: audit_check(missing))
control("segunda leitura externa contraditória", "AXIOM_SIGNATURE",
        lambda: audit_check(audit + "\n'" + ext_name + "' depends on axioms: [extra]\n"))
control("contagem de terceiros falsa", "EXTERNAL_COUNT",
        lambda: audit_check(audit, claim=dict(expected, n_declaracoes=0)))
control("total fora do trio falso", "COVERAGE",
        lambda: audit_check(audit.replace("fora_do_trio=0", "fora_do_trio=1")))
control("literal com chave duplicada", "DUPLICATE_KEY", lambda: v._t17_literal("X = {'a':1, 'a':2}\n", "X"))
control("dois índices", "ASSIGNMENT", lambda: v._t17_literal("X = []\nX = []\n", "X"))
try:
    transform(SCRIPT.read_text(encoding="utf-8"))
except ValueError as exc:
    require("pinned R3.7" in str(exc), "base")
else:
    raise AssertionError("double application")
dump("CONTROLES.json", dict(escopo="[REAL] Funções do verificador gerado em cópia. Controles locais em memória.",
     pinos={p.name: pin(p) for p in (SCRIPT, INPUT, HERE / "controls.py", HERE / "ENSAIO.json")},
     r3_revisado=prior["criterion_sha256"], dez_originais=ten, adicionais=proofs,
     mutacoes_base_recusadas=1, positivos=totals, amostras=samples, declaracao_externa=ext_name))
print("R3", len(ten), "adicionais", len(proofs), "base", 1)
