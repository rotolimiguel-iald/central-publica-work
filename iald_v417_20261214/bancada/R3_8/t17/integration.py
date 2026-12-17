"""Consolidate local measurements only. Observe (never run or edit) the parent's derivative."""
import ast
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from references import HERE, read, require, pin, dump, BASE, digest
from generate import INPUT, CP, SCRIPT
from build_t17 import transform


def signatures(source):
    tree = ast.parse(source)
    helpers = {n.name: ast.dump(n) for n in tree.body if isinstance(n, ast.FunctionDef)
               and n.name.startswith("_t17_")}
    entries = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "verificar_kernel_recibo"]
    require(len(entries) == 1, "entry")
    entry = ast.get_source_segment(source, entries[0])
    for key in (" = _t17_verify(", "T17_CONTRATO", "T17_EXTERNAL_CLAIM", "T17_HOUSE_SOURCE",
                'pino["terceiros"]', 't17_raw[rel] = fb', 't17_captures[campo] = b'):
        require(entry.count(key) == 1, key)
    ref = [ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign)
           and any(isinstance(k, ast.Name) and k.id == "_T17_REF" for k in n.targets)]
    require(ref == [read(HERE / "references.json")], "comparison table")
    return helpers


def summarize():
    parent = HERE.parent / "sincronizar_bancada.py"
    observed = parent.read_bytes()
    local = SCRIPT.read_text(encoding="utf-8")
    require(transform(BASE.read_text(encoding="utf-8")) == local, "reproducible transform")
    functions = signatures(local)
    require(functions and signatures(observed.decode("utf-8-sig")) == functions, "parent T17")
    rehearsal = read(HERE / "ENSAIO.json")
    tests = read(HERE / "CONTROLES.json")
    entry = read(HERE / "ENTRADA_PUBLICA.json")
    for proof in (rehearsal, tests):
        for name, value in proof["pinos"].items():
            require(pin(BASE if name == BASE.name else HERE / name) == value, name)
    require(entry["script"] == pin(SCRIPT) and entry["candidato"] == pin(INPUT), "public controls")
    for name, case in entry["casos"].items():
        require(case["sha256"] == pin(HERE / ("NEG_" + name + ".json")), name)
    groups = (tests["dez_originais"], tests["adicionais"], entry["casos"])
    require(rehearsal["T17_ensaio"] and all(r["rejeitado"] for g in groups for r in g.values()), "outcome")
    require(len(groups[0]) == 10 and tests["mutacoes_base_recusadas"] == 1, "tests")
    paths = [INPUT, CP, SCRIPT, BASE, HERE / "T17.diff", HERE / "CONTROLES.json", HERE / "ENSAIO.json",
             HERE / "ENTRADA_PUBLICA.json", HERE / "references.json", HERE / "references.py",
             HERE / "build_t17.py", HERE / "generate.py", HERE / "controls.py", HERE / "public_controls.py",
             HERE / "upstream.inc", HERE / "sealed.inc", HERE / "flags.inc", HERE / "integration.py"]
    return dict(alcance="[REAL] T17 R3.8 em sandbox sobre cópia v417 com delta formal desde v416.",
        estado="ENSAIO_LOCAL_PASSOU", insumo_kernel=str(INPUT), criterios=str(CP),
        pinos={str(p): pin(p) for p in paths},
        integracao=dict(candidata_observada=str(parent), sha256=digest(observed),
                        funcoes_t17_identicas_por_ast=len(functions), chamadas_e_referencias_conferidas=True,
                        escopo="Leitura estática. Execução da derivação completa e passagem tardia a cargo da coordenação."),
        controles=dict(r3=len(groups[0]), adicionais=len(groups[1]), entrada_publica=len(groups[2]),
                       reaplicacao_recusada=tests["mutacoes_base_recusadas"]),
        medidas=rehearsal["medidas"]["terceiros"],
        testemunhos_casa=rehearsal["medidas"]["n_declaracoes_das_pedras"],
        referencias="Classificação pelo índice embutido e registro do core selados. Catálogos independentes usados para comparação.",
        requisitos="Objetos Git locais de clrs_reference e cópias da árvore e das capturas indicadas no candidato. Não há busca remota.",
        reproducao=["references.py", "generate.py", "controls.py", "public_controls.py", "integration.py"],
        limites=["Sem recompilação Lean. Capturas da rodada revalidadas por hash e conteúdo.",
                 "T17 oficial e passagem tardia não executados nesta subpasta. Sem pré-selo, aceite ou mudança de produção.",
                 "A revisão da gerência e as decisões do operador permanecem próprias."])


if __name__ == "__main__":
    report = summarize()
    output = "INTEGRACAO.json"
    dump(output, report)
    require(read(HERE / output) == report, "reread")
    print(report["integracao"], report["controles"])
    print("kernel", pin(INPUT), "criteria", pin(CP), "report", pin(HERE / output))
