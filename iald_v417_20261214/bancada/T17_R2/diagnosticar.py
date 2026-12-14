from pathlib import Path
import importlib.util
import json
import hashlib
import sys
from collections import Counter, defaultdict

OUT = Path(__file__).resolve().parent
BENCH = OUT.parent
V = Path(r"C:/IALD/Central de Patentes/work/cadeia_de_selo/v417")
OLD = V.parent.parent / "iald_v416_20261201/bancada/R2/insumos"
ROUND = BENCH / "insumos/rodada"
def long(p):
    return "\\\\?\\" + str(p.resolve())
def read(p):
    return json.loads(p.read_bytes())
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def save(name, data):
    with (OUT/name).open("x", encoding="utf-8") as f:
        json.dump(data,f,indent=2,ensure_ascii=False)
def main():
    g=V.parent/"v415/bancada/gerar_kernel_recibo_e_criterios_v415.py"
    spec=importlib.util.spec_from_file_location("generator",g)
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    args=["--rodada",long(ROUND),"--versao","v417","--anterior-dir",str(OLD/"v416"),
          "--audit-anterior",str(OLD/"rodada/tgl_kernel/TGL/Audit.lean"),"--candidato-json",str(V/"CANDIDATO_v417.json"),"--saida-dir",long(OUT/"oficial")]
    try:
        mod.main(args)
    except mod.Recusa as exc:
        tb=exc.__traceback__
        while tb.tb_next:
            tb=tb.tb_next
        state=tb.tb_frame.f_locals
        save("recusa.json",dict(generator=digest(g),reason=str(exc),args=args,rejected=state["ainda"],criteria_source=digest(V/"CANDIDATO_v417.json")))
        by_file=defaultdict(list)
        for name,path in state["prov"].items():
            by_file[path].append(name)
        report={}
        for path in state["ainda"]:
            names=by_file[path]
            report[path]=dict(provenance=names,private=[n for n in names if n.startswith("_private.")],
                in_manifest=[n for n in names if n in state["ar_n"]],
                in_normalized_log=[n for n in names if n in state["decl_log"]],
                excluded_normalization=state["omitidas"].get(path,[]),
                audit_classifier=state["S"].auditar_fonte_de_auditoria((ROUND/"tgl_kernel"/path).read_text(encoding="utf-8-sig")))
        save("testemunhos_n1k.json",report)
        print("Recusa",len(report))
    else:
        save("oficial_passou.json",dict(args=args))
if __name__=="__main__":
    main()
