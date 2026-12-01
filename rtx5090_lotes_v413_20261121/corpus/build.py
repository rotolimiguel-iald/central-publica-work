"""Build or reproduce the frozen CPU batch without executing um.py or Lean."""
import ast
from collections import Counter
from functools import cache
import hashlib
import itertools
import json
import math
from pathlib import Path
import re
import subprocess
from xml.etree import ElementTree as ET

import oracle


HERE = oracle.HERE
REPO = Path("C:/IALD/Artigo/the_boundary")
PUBLIC = "Um (absoluto) — Grande Atrator/"
LEAN = PUBLIC + "Lean/tgl_kernel/TGLExt/"
GIT = ["git", "-c", "safe.directory="+REPO.as_posix(), "-C", str(REPO)]
COMMIT = json.loads((oracle.OLD/"CPU_REFERENCE.json").read_bytes())["sources"]["commit"]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def git(*args):
    return subprocess.check_output(GIT + list(args))


@cache
def blob(path):
    return git("cat-file","blob",COMMIT+":"+path)


def source(module, first, last, decl):
    path = LEAN+module+".lean"
    return dict(commit=COMMIT, path=path, sha256=hashlib.sha256(blob(path)).hexdigest(),
                lines=[first,last], declaration=decl)


def declarations():
    # Literal lists only. Retain duplicate clauses, variable domains and ordering.
    pattern = r"^def (\w+)\s*:\s*CNF\s+(\d+)\s*:=\s*"
    paths = git("grep","-lz","-E",r"^def [^ ]+ *: CNF [0-9]+",COMMIT,
                "--",LEAN+"*.lean").decode().rstrip("\0").split("\0")
    cases, skipped = [], []
    lit = re.compile(r"⟨\s*(\d+)\s*,\s*(true|false)\s*⟩")
    for item in paths:
        path = item.split(":",1)[1]
        module = Path(path).stem
        s = blob(path).decode()
        for m in re.finditer(pattern,s,re.M):
            name, n = m[1], int(m[2])
            body = re.match(r"\[(?:\s|\[|\]|,|⟨\s*\d+\s*,\s*(?:true|false)\s*⟩)*\]",s[m.end():])
            first = s.count("\n",0,m.start())+1
            if not body:
                skipped.append(dict(module=module,declaration=name,line=first,reason="constructed expression"))
                continue
            end = m.end()+body.end()
            def signed(match):
                v = int(match[1])+1
                require(v<=n, name)
                return str(v if match[2]=="true" else -v)
            cs = ast.literal_eval(lit.sub(signed,body[0]))
            require(all(isinstance(c,list) and all(type(x) is int for x in c) for c in cs),name)
            src = source(module, first, s.count("\n",0,end)+1, name)
            cases.append(dict(id=module+"."+name, family="kernel_literal", n=n,timed=False,
                              clauses=cs,source=dict(origin="REAL",kind="KERNEL_LITERAL",references=[src])))
    return cases, skipped


def recipe(module, first_def, last_def):
    lines = blob(LEAN+module+".lean").decode().splitlines()
    start = next(i for i,s in enumerate(lines) if s.startswith("def "+first_def+" "))
    end = next(i for i,s in enumerate(lines[start:],start) if s.startswith("def "+last_def+" "))
    while end+1 < len(lines) and lines[end+1].startswith("  "):
        end+=1
    return source(module,start+1,end+1,first_def+" … "+last_def)


def derived(literals):
    lookup = {c["id"]:c for c in literals}
    seven,eight = (lookup["Trinity."+name] for name in ("sete","oito"))
    pos = lookup["ACurvaEAEstado.prefixoPos"]
    two = lookup["Trinity.dois"]
    lift = recipe("CadeiasDeBolsas","raiseLit","raiseCNF")
    pairs = recipe("CaudaDisjunta","left","disjointCNF")
    equal = recipe("CorrelacoesDistintas","implication","equalCNF")
    def move(case,offset):
        return [[(1 if x>0 else -1)*(abs(x)+offset) for x in c] for c in case["clauses"]]
    result = []
    for n in (20,22,24):
        def add(family, clauses, refs, construction, multiplicity, **params):
            src = dict(origin="DERIVED",kind="KERNEL_INSTANCE",references=refs,
                       construction=construction,multiplicity=multiplicity,parameters=params)
            result.append(dict(id=f"{family}_{n}",family=family,n=n,timed=not family.startswith("free_"),
                               clauses=clauses,source=src))
        for c in (seven,eight):
            add("free_"+c["id"].split(".")[1],c["clauses"],c["source"]["references"]+[lift],
                "raiseCNF; preserve ordered clauses; fresh variables absent",
                "H_target[c] = 2^(n-3) H_base[c]",free_variables=list(range(4,n+1)))
        m=n//2
        add("disjoint_pairs",[[i,i+m] for i in range(1,m+1)],[pairs],
            "CaudaDisjunta.disjointCNF(m); left half then right half","H(z)=(3+z)^m",m=m)
        cs=[[-i,i+m] for i in range(1,m+1)]+[[i,-(i+m)] for i in range(1,m+1)]
        add("equal_pairs",cs,[equal],"CorrelacoesDistintas.equalCNF(m); positive implications then reverse",
            "H(z)=(2+2z)^m",m=m)
        q,r=divmod(n,3)
        rem = pos if r==1 else two if r==2 else None
        comps = [move(seven,3*i) for i in range(q)]
        tail = move(rem,3*q) if rem else []
        base = [cl for block in comps for cl in block]+tail
        refs = seven["source"]["references"] + (rem["source"]["references"] if rem else [])
        tail_poly = ("1","1+z","2+2z")[r]
        add("sete_blocks",base,refs,"Disjoint translated copies of sete, then prefixoPos or dois for remainder",
            f"H(z)=(1+7z)^q * ({tail_poly})",q=q,remainder=r)
        # Append precisely one oito on the LAST three-variable block. It contributes
        # one false clause per assignment, leaving the other cost differences intact.
        add("sete_blocks_oito",base+move(eight,3*(q-1)),refs+eight["source"]["references"],
            "Same sete blocks and remainder; append ordered oito on last sete block",
            f"H(z)=z * (1+7z)^q * ({tail_poly})",q=q,remainder=r)
    return result


def multiply(a,b):
    result=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            result[i+j]+=x*y
    return result


def component_hist(n, clauses):
    # Disjoint components have independent assignments and additive clause costs.
    adjacent={i:set() for i in range(1,n+1)}
    used=set()
    for c in clauses:
        vs={abs(x) for x in c}
        used.update(vs)
        for v in vs:
            adjacent[v].update(vs)
    free=sorted(set(adjacent)-used)
    empty=sum(not c for c in clauses)
    hist=[0]*empty+[1<<len(free)]
    unseen=used.copy()
    components=[]
    cost_active=[]
    while unseen:
        stack=[min(unseen)]
        vs=set()
        while stack:
            v=stack.pop()
            if v in vs:
                continue
            vs.add(v)
            stack.extend(adjacent[v]-vs)
        unseen-=vs
        ids=sorted(vs)
        indices=[i for i,c in enumerate(clauses) if c and abs(c[0]) in vs]
        counts=[0]*(len(indices)+1)
        costs=[]
        for bits in range(1<<len(ids)):
            values={v: bool(bits & (1<<i)) for i,v in enumerate(ids)}
            c=sum(not any(values[abs(x)]==(x>0) for x in clauses[i]) for i in indices)
            costs.append(c)
            counts[c]+=1
        cost_active.extend(v for i,v in enumerate(ids) if
                           any(costs[b]!=costs[b^(1<<i)] for b in range(len(costs))))
        components.append(dict(variables=ids,clause_indices_0based=indices,histogram=counts))
        hist=multiply(hist,counts)
    require(len(hist)==len(clauses)+1 and sum(hist)==1<<n,"histogram normalization")
    return hist,components,free,sorted(cost_active)


def dpll(n, clauses):
    @cache
    def count(left, cs):
        if not cs:
            return 1<<left
        shortest=min(cs,key=len)
        if not shortest:
            return 0
        p=shortest[0]
        def branch(lit):
            residual=tuple(tuple(x for x in c if x != -lit) for c in cs if lit not in c)
            return count(left-1,residual)
        return branch(p) if len(shortest)==1 else branch(p)+branch(-p)
    return count(n,tuple(map(tuple,clauses)))


def analytic(c):
    name,n=c["family"],c["n"]
    if name=="kernel_literal":
        return None
    p=c["source"]["parameters"]
    if name.startswith("free_"):
        a=1<<(n-3)
        return [a,7*a] if name=="free_sete" else [0,8*a]
    if name in ("equal_pairs","disjoint_pairs"):
        m=p["m"]
        return [math.comb(m,i)*(2**m if name=="equal_pairs" else 3**(m-i)) for i in range(m+1)]
    q,r=p["q"],p["remainder"]
    h=multiply([math.comb(q,i)*7**i for i in range(q+1)],([1],[1,1],[2,2])[r])
    return [0]+h if name=="sete_blocks_oito" else h


def reference(c):
    n,cs=c["n"],c["clauses"]
    h,parts,free,active=component_hist(n,cs)
    expected=analytic(c)
    if expected is not None:
        require(h == expected+[0]*(len(h)-len(expected)),c["id"]+": analytic polynomial")
    K=dpll(n,cs)
    require(K==h[0],c["id"]+": DPLL")
    if c["timed"]:
        require(len(active)==n,c["id"]+": insensitive variable")
    if n<=20:
        bitmap,first=oracle.previous.bitmap_histogram(n,cs)
        require(bitmap==h,c["id"]+": bitmap mismatch")
    for digits in (80,160,320):
        try:
            out=oracle.previous.weighted_certificate(n,h,digits)
            break
        except ArithmeticError:
            if digits==320:
                raise
    for j in (out["j_A"],out["j_B"]):
        require(oracle.previous.evaluate(out,j) and not oracle.previous.evaluate(out,j+4),c["id"])
    out.update(case_id=c["id"],clause_count=len(cs),K_dpll=K,bitmap_checked=n<=20,
               free_variables=free,cost_sensitive_variables=active,components=parts)
    return out


def save(name,data):
    path=HERE/name
    if path.exists():
        require(path.read_bytes()==data,"frozen artifact differs: "+name)
        return
    temp=path.with_suffix(path.suffix+".tmp")
    with temp.open("xb") as f:
        f.write(data)
    temp.rename(path)


def chart(cases,rows):
    # Zero is white. Powers of two use a continuous common log2 scale in every row.
    large=[c for c in cases if c["n"]>=20]
    max_cost=max(max(i for i,v in enumerate(rows[c["id"]]["histogram"]) if v) for c in large)
    step=46
    width=max(830,280+(max_cost+1)*step)
    root=ET.Element("svg",xmlns="http://www.w3.org/2000/svg",width=str(width),height=str(130+len(large)*25))
    def tag(name,**kwargs):
        return ET.SubElement(root,name,{k:str(v) for k,v in kwargs.items()})
    def label(x,y,s,size=13):
        tag("text",x=x,y=y,style=f"font: {size}px sans-serif; fill:#102740").text=s
    tag("rect",width="100%",height="100%",fill="white")
    label(12,25,"Distribuição exata de atribuições por número de cláusulas falsas",20)
    label(12,48,"Branco = zero. Azul cresce com log₂(H + 1). Cada célula mostra a contagem exata ao passar o cursor.")
    label(12,72,"Caso (n no sufixo)")
    for i in range(max_cost+1):
        label(224+i*step,72,str(i))
    for row,c in enumerate(large):
        y=80+row*25
        label(12,y+16,c["id"]+(" *" if not c["timed"] else ""))
        h=rows[c["id"]]["histogram"]
        for i in range(max_cost+1):
            value=h[i] if i<len(h) else 0
            t=math.log2(1+value)/25
            color=("#%02x%02x%02x"%tuple(int(a+(b-a)*t) for a,b in
                   ((203,13),(226,57),(245,113)))) if value else "#fff"
            cell=tag("rect",x=218+i*step,y=y,width=step-2,height=22,fill=color,stroke="#d4dce4")
            ET.SubElement(cell,"title").text=f"{c['id']}, custo {i}: {value}"
    label(12,109+len(large)*25,"* Controle com variáveis livres. A coluna 0 contém K. Valores integrais no JSON de referência.")
    return ET.tostring(root,encoding="utf-8",xml_declaration=True)


def main():
    literals,skipped=declarations()
    cases=literals+derived(literals)
    rows={c["id"]:reference(c) for c in cases}
    require(len(rows)==len(cases),"duplicate case ids")
    encode=oracle.previous.encoded
    corpus=encode(cases)
    inv=json.loads((HERE/"INVENTARIO_BANCADA.json").read_bytes())
    coverage=dict(bancada_production_instances=0,bancada_index_sha256=oracle.sha(HERE/"INVENTARIO_BANCADA.json"),
            bancada_scope=inv["admitted_by_extension"],excluded_count=len(inv["excluded_by_name"]),
            interpretation="Nenhuma CNF de produção identificada no escopo inspecionado. Marcadores referem-se a cláusulas documentais e saturação de Kubo. Matrizes inteiras d_pick do pilar GKLS são índices de amostra.",
            public_commit=COMMIT,literal_scope="Declarações nomeadas sem argumentos, tipo CNF de aridade numérica e corpo em lista explícita, em TGLExt. A busca não expande expressões dependentes, testemunhas internas ou dados comprimidos.",
            literals=len(literals),literal_n=sorted({c["n"] for c in literals}),
            skipped_named_definitions=skipped,timed_cases=[c["id"] for c in cases if c["timed"]],
            syntax="Literal Lean ⟨i,true⟩ -> i+1; false -> -(i+1). Ordem e repetições preservadas.",
            formulas="Casos parametrizados e composições são DERIVED. Os controles livres têm o fator exato 2^(n-3). Cada variável dos casos cronometráveis altera o custo em pelo menos uma atribuição. O caso UNSAT tem decisão constante.",
            verification="H(z)=2^f z^e produto H_i(z) para f variáveis ausentes, e cláusulas vazias e componentes disjuntos i. Cada H_i enumera a tabela local. DPLL conta K diretamente na CNF inteira. Bitmap revalida todos os custos até n=20. Em n=22/24 há também igualdade coeficiente a coeficiente com o polinômio analítico em source.multiplicity.",
            scope="Etapa CPU. Tempos e energia da GPU dependem do ensaio. O corpus sintético anterior não fornece fórmulas.")
    ref=dict(corpus_sha256=hashlib.sha256(corpus).hexdigest(),cases=rows,oracle_sha256=oracle.sha(HERE/"oracle.py"),
             previous_oracle_sha256=oracle.sha(oracle.OLD/"oracle.py"),clock=oracle.previous.clock_bounds(80)[-1],
             beta_fp64_hex=oracle.beta().hex(),schema="v413-lotes-cpu/v1",build_sha256=oracle.sha(Path(__file__)))
    save("corpus_real.json",encode(literals))
    save("COBERTURA.json",encode(coverage))
    save("histogramas.svg",chart(cases,rows))
    save("corpus.json",corpus)
    save("CPU_REFERENCE.json",encode(ref))
    for c in cases:
        r=rows[c["id"]]
        require(oracle.check(c["id"],r["j_A"]) and not oracle.check(c["id"],r["j_B"]+4),c["id"])
    print("literal, derived, timed, bitmap",len(literals),len(cases)-len(literals),
          sum(c["timed"] for c in cases),sum(r["bitmap_checked"] for r in rows.values()))
    print("corpus_sha256",ref["corpus_sha256"])


if __name__=="__main__":
    main()
