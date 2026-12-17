"""Generate local inputs and call the public verifier in sandbox mode. No pre-seal."""
import sys
sys.dont_write_bytecode = True
import difflib
import importlib.util
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from references import (HERE, B, BASE, S, CRITERIA, ADMISSION, reference, put, dump,
                        require, read, pin)
from build_t17 import transform

SCRIPT = HERE / "verificador_ensaio.py"
INPUT = HERE / "CANDIDATO_LOCAL.json"
CP = HERE / "CRITERIOS_v417.json"


def generate():
    require(reference() == read(HERE / "references.json"), "comparison pins")
    old = BASE.read_text(encoding="utf-8")
    new = transform(old)
    put(SCRIPT.name, new.encode())
    patch = difflib.unified_diff(old.splitlines(True), new.splitlines(True),
                                 fromfile="R3_7/sincronizar_bancada.py", tofile="t17/verificador_ensaio.py")
    put("T17.diff", "".join(patch).encode())
    return load()


def load():
    spec = importlib.util.spec_from_file_location("verificador_ensaio", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def prepare(v, info):
    pins = read(ADMISSION / "RESULTADO.json")["pinos"]
    path = ADMISSION / "CANDIDATO_LOCAL.json"
    require(pin(path) == pins["candidato"] and pin(CRITERIA) == pins["criterios"], "local input pins")
    k = read(path)
    for item in (k["arvore"], k["build_full_log"]["path"], k["audit_log"]["path"]):
        require(Path(item).resolve(strict=True).is_relative_to(B / "ADMISSAO"), "use existing copies only")
    # Classification in the generator is independent of the verifier. The latter repeats
    # it from the sealed data, with an exact check of all original source and proof pins.
    seal, core, index, _, _ = v._t17_sealed(info)
    external = {r[0] for r in index["files"]}
    previous_rejections = {p["path"] for p in k["pedras"] if not p["declaracoes"]}
    require(previous_rejections == set(read(B / "T17_R2/testemunhos_n1k.json"))
            and previous_rejections <= external, "recover R2")
    stats = core["biblioteca_de_terceiros_v417"]["extras"]
    k["terceiros"] = dict(stats, fora_do_trio=seal["third_party_v417"]["n_outside_the_trio"])
    k["contrato"] = v.KERNEL_CONTRATO_R3_8
    k["nota"] = ("[DECLARADO] Candidato de ensaio v417 com base formal v416. "
                 "Logs e arvore da copia local. Sem pre-selo, aceite ou efeito de producao.")
    for p in k["pedras"]:
        if p["path"] in external:
            p["declaracoes"] = []
    dump(INPUT.name, k)
    put(CP.name, CRITERIA.read_bytes())
    return len(previous_rejections)


def verify(v, info, path=INPUT):
    criteria = v.carregar_criterios(CP, pin(CP), "v417")
    return v.verificar_kernel_recibo(path, "v417", info, sha_esperado=pin(path),
                                     recibo_pre_selo=None, sandbox=True, criterios=criteria)


if __name__ == "__main__":
    v = generate()
    info = v.ler_nos(S, "v417")
    recovered = prepare(v, info)
    print("Candidato local", INPUT, flush=True)
    ok, message, details = verify(v, info)
    print(ok, message[:1200], flush=True)
    evidence = {"escopo": "[REAL] Ensaio T17 em cópia, sandbox. Sem grupo pré-selo, sem aprovação e sem ativação.",
                "T17_ensaio": ok, "T17_oficial": "NAO_EXECUTADO", "negativos_R2_reclassificados": recovered,
                "pinos": {p.name: pin(p) for p in (BASE, SCRIPT, HERE / "T17.diff", HERE / "references.json",
                          HERE / "build_t17.py", HERE / "generate.py", INPUT, CP)}, "detalhe": message, "medidas": details}
    dump("ENSAIO.json" if ok else "FALHA_ENSAIO_" + pin(SCRIPT)[:12] + ".json", evidence)
    require(ok, message)
