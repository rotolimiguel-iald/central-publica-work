"""Rebuild the independent comparisons. Only the sealed index classifies external files."""
import ast
import hashlib
import json
import os
import tokenize
from pathlib import Path

HERE = Path(__file__).resolve().parent
B = HERE.parents[1]
WORK = B.parents[1]
V = WORK / "cadeia_de_selo/v417"
PREV = WORK / "iald_v416_20261201/bancada/R2/insumos/v416"
S = B / "insumos/v417"
ADMISSION = B / "ADMISSAO/verificacao_20261214T111233917877"
BASE = WORK / "bancada_vinculo_12out/R3_7/sincronizar_bancada.py"
CRITERIA = B / "ADMISSAO/replay_20261214T111002550042/teste/vinculo/CRITERIOS_v417.json"


def require(ok, name):
    if not ok:
        raise ValueError(name)


def unique(pairs):
    result = dict(pairs)
    require(len(pairs) == len(result), "duplicate key")
    return result


def read(path):
    return json.loads(path.read_bytes(), object_pairs_hook=unique)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def pin(path):
    return digest(path.read_bytes())


def compact(value):
    return digest(json.dumps(value, sort_keys=True, separators=(",", ":")).encode())


def put(name, raw):
    dest = HERE / name
    require(dest.parent == HERE, name)
    if dest.exists():
        require(dest.read_bytes() == raw, "preserve previous output: " + name)
        return
    tmp = dest.with_suffix(dest.suffix + ".tmp-" + str(os.getpid()))
    with tmp.open("xb") as f:
        f.write(raw)
    require(raw and tmp.read_bytes() == raw, name)
    tmp.rename(dest)
    require(dest.read_bytes() == raw, name)


def dump(name, obj):
    put(name, (json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode())


def old_table():
    # Equivalent to the reviewed literal reader, without executing the scientific program.
    with (PREV / "um.py").open(encoding="utf-8") as f:
        for line in f:
            if line.startswith("_LEAN_THEOREM_FLAGS = "):
                rows = [line.split(" = ", 1)[1]]
                def more():
                    rows.append(f.readline())
                    return rows[-1]
                start = iter(rows.copy())
                depth = 0
                for t in tokenize.generate_tokens(lambda: next(start, None) or more()):
                    if t.type == tokenize.OP:
                        depth += int(t.string in "{[(") - int(t.string in ")]}")
                        if not depth:
                            node = ast.parse("".join(rows).strip(), mode="eval").body
                            result = ast.literal_eval(node)
                            require(len(result) == len(node.keys), "v416 duplicate")
                            return result
    raise ValueError("v416 flags absent")


def reference():
    review = read(B / "T17_REVISAO/REVISAO.json")
    r3 = read(B / "T17_REVISAO/R3_REPLAY/REVISAO.json")
    require(pin(B / "T17_R3/criterio.py") == r3["criterion_sha256"], "R3")
    pins = read(ADMISSION / "RESULTADO.json")["pinos"]
    require(pin(BASE) == pins["verificador"], "R3.7")
    checked = {}
    for name in ("PEDRAS_v417.json", "MANIFESTO_FONTES_v417.json", "CANDIDATO_v417.json",
                 "kernel/FLAGS_v417.json", "montar_fontes_v417.py"):
        checked[name] = pin(V / name)
        require(checked[name] == review["sources"][str(V / name)], name)
    seals = {}
    for folder in (PREV, S):
        path = folder / "um_absoluto_selo.json"
        seals[folder.name] = pin(path)
        for f in ("um.py", "um_absoluto.json", "tgl_kernel_proof_manifest.json"):
            require(read(path)["sha256"][f] == pin(folder / f), f)
    cat = read(V / "PEDRAS_v417.json")
    src = read(V / "MANIFESTO_FONTES_v417.json")["biblioteca"]
    cand = read(V / "CANDIDATO_v417.json")
    require(cand["sha256"] == pin(S / "um.py"), "candidate vs seal")
    require(cand["pedras_v417_sha256"] == checked["PEDRAS_v417.json"], "catalog")
    require(cat["manifesto_fontes_sha256"] == checked["MANIFESTO_FONTES_v417.json"], "sources")
    before = read(PREV / "tgl_kernel_proof_manifest.json")
    after = read(S / "tgl_kernel_proof_manifest.json")
    require(all(set(after["axiom_report"][n]) == set(ax) for n, ax in before["axiom_report"].items()),
            "v416 axiom signatures")
    files = after["formal_files_sha256"]
    delta = {p for p in files if files[p] != before["formal_files_sha256"].get(p)} - {"TGL/Audit.lean", "TGLExt.lean"}
    require(set(before["formal_files_sha256"]) <= files.keys(), "removal")
    require(all(files[r["rel"]] == r["sha256_limpa"] for r in cat["pedras"] + cat["terceiros"]), "catalog hashes")
    house = [r["rel"] for r in cat["pedras"]]
    rows = [[r[k] for k in ("rel", "original", "sha256_original", "git_blob", "sha256_limpa", "imports_trocados")]
            for r in cat["terceiros"]]
    require(sorted(delta) == sorted(house + [r[0] for r in rows]), "delta")
    require(sorted(r[1:4] for r in rows) == sorted([m["caminho_no_repositorio"], m["sha256"], m["git_blob"]]
            for m in src["modulos"]), "independent source index")
    old = old_table()
    flags = [r[:3] for r in read(V / "kernel/FLAGS_v417.json")["flags"]]
    require(len({r[0] for r in flags} | old.keys()) == len(flags) + len(old), "flag keys")
    require({r[2].replace(".", "/") + ".lean" for r in flags} == set(house), "flag modules")
    records = cand["registros_v417"]
    require(len(set(records)) == len(records), "records")
    anchor = V / "ANCORAS_DA_CLAUSULA_INTEGRAL_v417.json"
    names = sorted(set(read(anchor)["ancoras"].values()))
    return dict(base=pins["verificador"], seals=seals, sources=checked, anchors=pin(anchor),
                anchor_names=compact(names), records=sorted(records), flags=compact(sorted(flags)),
                previous_flags=compact(old), previous_count=len(old), new_count=len(flags),
                previous_axioms=len(before["axiom_report"]), previous_files=compact(before["formal_files_sha256"]),
                crosscheck=compact(sorted(rows)), identity=[src[k] for k in ("nome", "repositorio", "commit")],
                house=compact(sorted(house)), r3=r3["criterion_sha256"])


if __name__ == "__main__":
    ref = reference()
    dump("references.json", ref)
    print(ref["previous_count"], ref["new_count"], ref["previous_axioms"])
