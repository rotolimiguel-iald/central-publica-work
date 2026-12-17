import ctypes, inspect, datetime, json, sys, hashlib, importlib.util
from pathlib import Path
H=Path(__file__).resolve().parent
def read(p):return json.loads(p.read_bytes())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def short(p):
    b=ctypes.create_unicode_buffer(32768)
    n=ctypes.windll.kernel32.GetShortPathNameW(str(p),b,len(b))
    if not 0<n<len(b) or not Path(b.value).samefile(p):raise ValueError("identidade curta diverge")
    return b.value
def module(p,name):
    spec=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
def main():
    base=Path(sys.argv[1]).resolve()
    assert base.parent==H and base.name.startswith("replay_")
    out=H/("verificacao_"+datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%S%f"));out.mkdir()
    bench=H.parent
    p=bench/"T17_R3/criterio.py"
    assert sha(p)==read(bench/"T17_REVISAO/R3_REPLAY/REVISAO.json")["criterion_sha256"]
    r=module(p,"proposta");r.OUT=out;r.main()
    allowed={d["path"]:d["sealed_sha256"] for d in read(out/"RESULTADO_PROPOSTA.json")["details"] if d["flag_count"]==0}
    assert set(allowed)==set(read(bench/"T17_R2/recusa.json")["rejected"])
    path=base/"teste/kernel/CANDIDATO_LOCAL_v417.json"; k=read(path);label="CANDIDATO_LOCAL_T17_V417_SEM_PRE_SELO"
    assert k["contrato"]==label
    def relocate(s):
        assert s.startswith("//?/C:/")
        local=Path(s[4:]);assert local.is_relative_to(base)
        return short(local)
    for role in ["build_full_log","audit_log"]:k[role]["path"]=relocate(k[role]["path"])
    k["arvore"]=relocate(k["arvore"])
    candidate=out/"CANDIDATO_LOCAL.json";candidate.write_text(json.dumps(k),encoding="utf-8")
    ref=read(bench/"T17_R2/recusa.json");gen=r.V.parent/"v415/bancada/gerar_kernel_recibo_e_criterios_v415.py"
    assert sha(gen)==ref["generator"]
    g=module(gen,"generator");v,tool=g.esboco()
    source=inspect.getsource(v.verificar_kernel_recibo);marker='        if p["path"] in aud_set:'
    assert source.count(marker)==1
    source=source.replace(marker,'        if dl == [] and p["path"] in allowed and p["sha256"] == allowed[p["path"]]:\n            continue\n'+marker)
    ctx=dict(vars(v),KERNEL_CONTRATOS_ADMITIDOS=(label,),allowed=allowed)
    exec(compile(source,tool["path"],"exec"),ctx)
    info=v.ler_nos(bench/"insumos/v417","v417")
    crit=base/"teste/vinculo/CRITERIOS_v417.json"
    criteria=v.carregar_criterios(crit,sha(crit),"v417")
    try:
        ok,detail,evidence=ctx["verificar_kernel_recibo"](candidate,"v417",info,sha(candidate),None,True,criteria)
    except Exception as exc:
        ok,detail,evidence=False,str(exc),{}
    result=dict(aceite_c1=False,ambito="ensaio candidato em copia",passou=ok,detalhe=detail,pre_selo=None,pinos=dict(programa_ensaio=sha(Path(__file__)),criterio_revisado=sha(p),origem=sha(path),candidato=sha(candidate),criterios=sha(crit),verificador=tool["sha256"]),evidencia=evidence)
    (out/"RESULTADO.json").write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8")
    print(out,ok,str(detail)[:900])
    return int(not ok)
if __name__=="__main__":sys.exit(main())
