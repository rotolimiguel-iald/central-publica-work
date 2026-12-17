"""Control the public entry point, using a fresh hash for each deliberately invalid local input."""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from generate import load, verify, INPUT, SCRIPT
from references import HERE, S, read, dump, pin, require

v = load()
info = v.ler_nos(S, "v417")
results = {}


def test(label, obj, reason):
    path = HERE / ("NEG_" + label + ".json")
    dump(path.name, obj)
    ok, detail, _ = verify(v, info, path)
    require(ok is False and reason in detail, (label, detail))
    results[label] = dict(rejeitado=True, motivo=detail, sha256=pin(path))
    print(label, detail[:150], flush=True)


k = read(INPUT)
k.pop("terceiros")
k["contrato"] = v.KERNEL_CONTRATO
test("downgrade", k, "T17_CONTRATO")
k = read(INPUT)
k.pop("terceiros")
test("missing", k, "T17_CONTRATO")
k = read(INPUT)
k["terceiros"]["n_declaracoes"] -= 1
test("count", k, "T17_CLAIM")
k = read(INPUT)
stone = next(p for p in k["pedras"] if p["declaracoes"])
stone["declaracoes"] = []
test("house", k, "exige declaracoes")
dump("ENTRADA_PUBLICA.json", dict(escopo="Ensaio local de verificar_kernel_recibo em sandbox",
     script=pin(SCRIPT), candidato=pin(INPUT), casos=results))
