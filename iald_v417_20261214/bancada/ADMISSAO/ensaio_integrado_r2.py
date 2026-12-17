"""Replay v417 under a candidate contract in a new mission-local directory."""
import contextlib, datetime, hashlib, importlib.util, io, json, sys
from pathlib import Path

HERE=Path(__file__).resolve().parent
BENCH=HERE.parent
VERSION="v417"
LABEL="CANDIDATO_LOCAL_T17_V417_SEM_PRE_SELO"
def read(p):
    return json.loads(p.read_bytes())
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def module(p,name):
    spec=importlib.util.spec_from_file_location(name,p)
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m
def replace_once(text,old,new):
    if text.count(old)!=1:
        raise ValueError("Trecho da ferramenta divergiu")
    return text.replace(old,new)
def execute():
    stamp=datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%S%f")
    out=HERE/("replay_"+stamp)
    out.mkdir()
    audit=read(BENCH/"T17_REVISAO/R3_REPLAY/REVISAO.json")
    criterion=BENCH/"T17_R3/criterio.py"
    assert sha(criterion)==audit["criterion_sha256"]
    r=module(criterion,"criterio_local"); r.OUT=out
    r.main()
    report=read(out/"RESULTADO_PROPOSTA.json")
    assert report["controls"]==audit["controls"]
    allowed={row["path"]:row["sealed_sha256"] for row in report["details"] if row["flag_count"]==0}
    assert len(allowed)==19
    generator=r.V.parent/"v415/bancada/gerar_kernel_recibo_e_criterios_v415.py"
    baseline=read(BENCH/"T17_R2/recusa.json")
    assert sha(generator)==baseline["generator"] and set(allowed)==set(baseline["rejected"])
    g=module(generator,"gerador_local")
    verifier,pin=g.esboco()
    ver=Path(pin["path"])
    # Only compile the verification function. No installation or CLI entrypoint.
    import inspect
    vsrc=inspect.getsource(verifier.verificar_kernel_recibo)
    marker='        if p["path"] in aud_set:'
    vsrc=replace_once(vsrc,marker,
        '        if dl == [] and p["path"] in allowed and p["sha256"] == allowed[p["path"]]:\n            continue\n'+marker)
    vctx=dict(vars(verifier),allowed=allowed,KERNEL_CONTRATOS_ADMITIDOS=(LABEL,))
    exec(compile(vsrc,str(ver),"exec"),vctx)
    verifier.verificar_kernel_recibo=vctx["verificar_kernel_recibo"]
    gsrc=inspect.getsource(g.main)
    gsrc=replace_once(gsrc,"if ainda:","if set(ainda) != set(allowed) or any(ff_n[p] != allowed[p] for p in ainda):")
    gsrc=replace_once(gsrc,'recibo = {"contrato": contrato','recibo = {"contrato": LABEL')
    gsrc=replace_once(gsrc,'pre_sim = {"kernel_anterior": {"raiz_sha256": ff_a[RAIZ_REL], "audit_sha256": ff_a[AUDIT_REL], "impressao_formal": imp}}','pre_sim = None')
    gsrc=replace_once(gsrc,"pre_sim, False, crit_carregado","pre_sim, True, crit_carregado")
    gsrc=gsrc.replace('"KERNEL_RECIBO_%s.json"','"CANDIDATO_LOCAL_%s.json"')
    ctx=dict(vars(g),LABEL=LABEL,allowed=allowed,esboco=lambda:(verifier,pin))
    exec(compile(gsrc,str(generator),"exec"),ctx)
    prev=r.PREV
    import ctypes
    def long(p):
        if not p.exists():
            assert p.parent==out
            p.mkdir()
        b=ctypes.create_unicode_buffer(32768)
        n=ctypes.windll.kernel32.GetShortPathNameW(str(p.resolve()),b,len(b))
        if not 0<n<len(b) or not Path(b.value).samefile(p):
            raise ValueError("Falha na identidade do caminho local curto")
        return b.value
    args=["--rodada",long(r.ROUND),"--versao",VERSION,"--anterior-dir",str(prev),"--audit-anterior",str(prev.parent/"rodada/tgl_kernel/TGL/Audit.lean"),"--candidato-json",str(r.V/"CANDIDATO_v417.json"),"--saida-dir",long(out/"teste")]
    status="RECUSADO"
    reason=""
    with (out/"execucao.log").open("x",encoding="utf-8") as f,contextlib.redirect_stdout(f):
        try:
            rc=ctx["main"](args)
            if rc==0:status="PASSOU_EM_COPIA"
        except Exception as exc:
            reason=type(exc).__name__+": "+str(exc)
    receipt=dict(regime=LABEL,status=status,motivo=reason,pre_selo=None,criterio=sha(criterion),gerador_oficial=sha(generator),verificador_oficial=sha(ver),gerador_candidato=hashlib.sha256(gsrc.encode()).hexdigest(),verificador_candidato=hashlib.sha256(vsrc.encode()).hexdigest(),resultado_r3=sha(out/"RESULTADO_PROPOSTA.json"),argumentos=args)
    (out/"RESULTADO.json").write_text(json.dumps(receipt,indent=2,ensure_ascii=False),encoding="utf-8")
    print(out,status,reason[:500])
    return int(status!="PASSOU_EM_COPIA")
if __name__=="__main__":
    sys.exit(execute())
