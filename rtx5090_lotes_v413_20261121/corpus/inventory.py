"""Read-only, scoped inventory. Emits structure and provenance, never request bodies."""
from collections import Counter
import ast
import hashlib
import json
from pathlib import Path
import re
import sqlite3


HERE = Path(__file__).resolve().parent
BENCH = Path("C:/IALD/Bancada_Um")
TERMS = re.compile(r"\bcnfs?\b|dimacs|cl[aá]usulas?\b|clauses?\b|\b(?:un)?sat\b|[23][-_ ]sat\b", re.I)
EXCLUDE = re.compile(r"cego|blind|sigilo|privad|escritorio|escritório|secret|credential|token|psion.state|iald_stack_v7|_abrir\b", re.I)


def shape(value):
    return bool(isinstance(value, list) and value and all(
        isinstance(c, list) and all(type(x) is int and x != 0 for x in c) for c in value))


def json_arrays(data, prefix="$"):
    if shape(data):
        yield prefix
    elif isinstance(data, dict):
        for k, v in data.items():
            yield from json_arrays(v, prefix + "." + k)
    elif isinstance(data, list):
        for i, v in enumerate(data):
            if isinstance(v, (list, dict)):
                yield from json_arrays(v, f"{prefix}[{i}]")


def db_structure(p):
    # immutable avoids creating journal/shm files. Refuse a live sidecar snapshot.
    if any(Path(str(p) + s).exists() for s in ("-wal", "-journal")):
        raise RuntimeError("snapshot with WAL/journal needs separate read-only review")
    with sqlite3.connect(p.as_uri()+"?mode=ro&immutable=1", uri=True) as c:
        c.execute("PRAGMA query_only=ON")
        tables = [r[0] for r in c.execute("select name from sqlite_schema where type='table' order by name")]
        if tables != ["consultas"]:
            raise ValueError(f"unreviewed SQLite schema: {tables}")
        columns = [r[1] for r in c.execute("pragma table_info(consultas)")]
        rows, valid = c.execute("select count(*),count(case when json_valid(pedido) then 1 end) from consultas").fetchone()
        if rows != valid:
            raise ValueError("unparsed request shape")
        keys = [r[0] for r in c.execute("select distinct t.key from consultas,json_tree(pedido) t where typeof(t.key)='text' order by t.key")]
        ops = dict(c.execute("select operacao,count(*) from consultas group by operacao"))
        nested = c.execute("""select count(*) from consultas,json_tree(pedido) t
            where t.type='array' and exists(select 1 from json_each(t.value) where type='array')""").fetchone()[0]
        hits = c.execute("""select count(*) from consultas where
            lower(pedido) like '%dimacs%' or lower(pedido) like '%cnf%' or lower(pedido) like '%clause%'
            or lower(pedido) like '%clausula%' or lower(pedido) like '%cláusula%'""").fetchone()[0]
        return dict(tables=tables, columns=columns, rows=rows, operations=ops,
                    request_json_field_names=keys, nested_arrays=nested, marker_rows=hits)


def inventory():
    files, excluded = [], []
    for p in sorted(BENCH.rglob("*")):
        if p.suffix.lower() not in (".py", ".json", ".db", ".sqlite", ".sqlite3", ".dimacs", ".cnf") or not p.is_file():
            continue
        rel = p.relative_to(BENCH).as_posix()
        if EXCLUDE.search(rel) or p.is_symlink() or not p.resolve().is_relative_to(BENCH):
            excluded.append(rel)
            continue
        raw = p.read_bytes()
        row = dict(path=rel, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())
        if p.suffix in (".db", ".sqlite", ".sqlite3"):
            row["sqlite"] = db_structure(p)
            if hashlib.sha256(p.read_bytes()).hexdigest() != row["sha256"]:
                raise RuntimeError("SQLite snapshot changed")
        else:
            s = raw.decode("utf-8-sig")
            row["marker_lines"] = [i for i,line in enumerate(s.splitlines(),1) if TERMS.search(line)]
            if p.suffix == ".json":
                row["unlabelled_integer_matrices"] = list(json_arrays(json.loads(s)))
            if p.suffix == ".py":
                candidates = []
                for node in ast.walk(ast.parse(s)):
                    if isinstance(node, ast.List) and node.elts and all(isinstance(x,ast.List) for x in node.elts):
                        try:
                            if shape(ast.literal_eval(node)):
                                candidates.append(node.lineno)
                        except (ValueError, TypeError):
                            pass
                row["unlabelled_integer_matrices"] = candidates
        files.append(row)
    return dict(root=str(BENCH), admitted_by_extension=dict(Counter(Path(r["path"]).suffix for r in files)),
                excluded_by_name=excluded, files=files,
                scope="Arquivos atuais .py/.json e SQLite no diretório científico, sem seguir links. Nomes cegos/privados excluídos. Busca DIMACS, termos CNF/SAT/cláusulas, matrizes literais e estrutura JSON do livro. Sem HTTP. Ausência limitada às representações verificadas.")


if __name__ == "__main__":
    result = inventory()
    data = (json.dumps(result,ensure_ascii=False,indent=2)+"\n").encode()
    path = HERE / "INVENTARIO_BANCADA.json"
    if not path.exists():
        with path.open("xb") as stream:
            stream.write(data)
    elif path.read_bytes() != data:
        raise RuntimeError("inventory changed since snapshot")
    print(result["admitted_by_extension"], "excluded",len(result["excluded_by_name"]))
    for row in result["files"]:
        if row.get("marker_lines") or row.get("unlabelled_integer_matrices") or row.get("sqlite"):
            print(row["path"], row.get("marker_lines",[])[:6], str(row.get("unlabelled_integer_matrices",[]))[:100], row.get("sqlite",""))
