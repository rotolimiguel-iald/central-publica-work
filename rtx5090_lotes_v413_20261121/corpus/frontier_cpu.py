"""Exact CPU frontier controls. Run python -B frontier_cpu.py to verify or publish.

The full certificate and the reproducible small-case audit are in
FRONTIER_CONTROLS_REFERENCE.json. No benchmark or accelerator dependencies.
"""
import hashlib
import itertools
import json
import math
import os
from pathlib import Path
import random
import subprocess
import sys
from tempfile import NamedTemporaryFile

sys.dont_write_bytecode = True
import oracle
from build import dpll


HERE = Path(__file__).resolve().parent
SEED = 413112102
ZERO, ONE, Z = (0,), (1,), (0, 1)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False)+"\n").encode()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def add(a, b):
    return tuple(x+y for x,y in itertools.zip_longest(a,b,fillvalue=0))


def mul(a, b):
    if a == ZERO or b == ZERO:
        return ZERO
    if len(b)==1:
        return tuple(x*b[0] for x in a)
    if len(a)==1:
        return tuple(x*a[0] for x in b)
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return tuple(c)


class Table:
    """Reduced ordered decision diagram with exact polynomial leaves.

    A node is a decision on one frontier variable. Identical children share a
    value, even when the represented variable still has two possible assignments.
    """
    def __init__(self, variables):
        self.rank={v:i for i,v in enumerate(variables)}
        self.end=len(variables)
        self.nodes=[]
        self.unique={}
        self.applications={}
        self.sums={}

    def intern(self, node):
        if node not in self.unique:
            self.unique[node]=len(self.nodes)
            self.nodes.append(node)
        return self.unique[node]

    def leaf(self, polynomial):
        return self.intern((self.end,polynomial,None))

    def node(self, rank, low, high):
        return low if low==high else self.intern((rank,low,high))

    def apply(self, op, a, b):
        key=(op,min(a,b),max(a,b))
        if key in self.applications:
            return self.applications[key]
        ra,al,ah=self.nodes[a]
        rb,bl,bh=self.nodes[b]
        first=min(ra,rb)
        if first==self.end:
            result=self.leaf(op(al,bl))
        else:
            if ra!=first:
                al=ah=a
            if rb!=first:
                bl=bh=b
            result=self.node(first,self.apply(op,al,bl),self.apply(op,ah,bh))
        self.applications[key]=result
        return result

    def forget(self, root, rank):
        key=(root,rank)
        if key in self.sums:
            return self.sums[key]
        top,low,high=self.nodes[root]
        if top>rank:
            # Both values of an irrelevant but seen variable give this same row.
            result=self.apply(add,root,root)
        elif top==rank:
            result=self.apply(add,low,high)
        else:
            result=self.node(top,self.forget(low,rank),self.forget(high,rank))
        self.sums[key]=result
        return result

    def weight(self, clause):
        one=self.leaf(ONE)
        literals=set(clause)
        if any(-x in literals for x in literals):
            return one
        root=self.leaf(Z)
        for lit in sorted(literals,key=lambda x:self.rank[abs(x)],reverse=True):
            low,high=(root,one) if lit>0 else (one,root)
            root=self.node(self.rank[abs(lit)],low,high)
        return root

    def value(self, root, assignment):
        while True:
            rank,low,high=self.nodes[root]
            if rank==self.end:
                return low
            root=high if assignment[rank] else low


def frontier(n, clauses, audit=None):
    """Multiply the next clause, sum out last occurrences; never branch on unseen bits."""
    variables=list(dict.fromkeys(abs(x) for c in clauses for x in c))
    require(all(1<=x<=n for x in variables),"variable outside declared domain")
    table=Table(variables)
    last={abs(x):i for i,c in enumerate(clauses) for x in c}
    seen=set()
    active=set()
    root=table.leaf(ONE)
    widths=[0]
    if audit:
        audit(0,seen,active,table,root)
    for i,c in enumerate(clauses):
        vs={abs(x) for x in c}
        seen.update(vs)
        active.update(vs)
        root=table.apply(mul,root,table.weight(c))
        for x in sorted(vs,key=table.rank.get):
            if last[x]==i:
                root=table.forget(root,table.rank[x])
                active.remove(x)
        widths.append(len(active))
        if audit:
            audit(i+1,seen,active,table,root)
    raw=table.value(root,{})
    counts=mul(raw,(1<<(n-len(seen)),))
    hist=list(counts)+(len(clauses)+1-len(counts))*[0]
    require(sum(hist)==1<<n and not active,"wrong total mass")
    return hist,widths


def brute(n, cs, records):
    """Independent truth table of the entire domain at every cut, including unseen bits."""
    answer=None
    comparisons=0
    for j in range(len(cs)+1):
        seen={abs(x) for c in cs[:j] for x in c}
        future={abs(x) for c in cs[j:] for x in c}
        boundary=sorted(seen & future)
        actual_seen,actual_active,table,root=records[j]
        require(actual_seen==seen and actual_active==set(boundary),"prefix domain")
        bins={}
        for bits in itertools.product((False,True),repeat=n):
            cell=tuple(bits[v-1] for v in boundary)
            h=bins.setdefault(cell,[0]*(j+1))
            cost=sum(not any(bits[abs(x)-1]==(x>0) for x in clause) for clause in cs[:j])
            h[cost]+=1
        for key,expected in bins.items():
            lookup={table.rank[v]:b for v,b in zip(boundary,key)}
            local=table.value(root,lookup)
            full=list(mul(local,(1<<(n-len(seen)),)))
            require(full+[0]*(j+1-len(full))==expected,"conditional coefficient disagreement")
            comparisons+=1
        answer=bins
    return answer[()],comparisons


def small_audit():
    rng=random.Random(SEED)
    trials=[(0,[]),(0,[[],[]]),(5,[]),(5,[[]]),(4,[[1,-1],[1,1],[1,1]]),
            (3,[[1],[-1]]),(5,[[-1,2],[-2,3],[3,-3]]),(1,[[1],[1]]),
            (4,[[1,3],[2,4],[-1,-3],[-2,-4]])]
    fixtures=len(trials)
    random_cases=160
    for i in range(random_cases):
        n=1+i%7
        cs=[[rng.choice((-1,1))*rng.randint(1,n) for _ in range(rng.randrange(1,5))]
            for _ in range(1+rng.randrange(8))]
        if i%9==0:
            cs.append([])
        if i%4==0:
            cs.append(list(cs[0]))
        trials.append((n,cs))
    cells=cuts=0
    for n,cs in trials:
        expected=None
        for order in (cs,list(reversed(cs))):
            snapshots=[]
            def collect(j,seen,active,table,root):
                snapshots.append((seen.copy(),active.copy(),table,root))
            h,_=frontier(n,order,collect)
            direct,count=brute(n,order,snapshots)
            require(direct==h and (expected is None or h==expected),"order or histogram mismatch")
            require(dpll(n,order)==h[0],"small DPLL")
            expected=h
            cells+=count
            cuts+=len(order)+1
    return dict(status="PASS",seed=SEED,random_cases=random_cases,
                distinct_random_ordered_inputs=len({(n,tuple(map(tuple,cs))) for n,cs in trials[fixtures:]}),
                explicit_fixtures=fixtures,orders_per_input=2,truth_table_n_max=7,prefixes=cuts,
                conditional_histograms_checked=cells,fixtures_and_prng_draws_sha256=digest(encoded(trials)))


def sources(handoff):
    pub=handoff["publicacao"]
    commit=pub["git_commit"]
    repo=pub["repo"]
    def blob(path):
        return subprocess.check_output(["git","-c","safe.directory="+repo,"-C",repo,"cat-file","blob",commit+":"+path])
    modbase=handoff["catalogo"]["Trinity"]["lean_path"].rsplit("/",1)[0]
    result={}
    def cite(key,module,identifier,first_source_line):
        path=f"{modbase}/{module}.lean"
        raw=blob(path)
        text=raw.decode().splitlines()
        start=next(i for i,l in enumerate(text) if l.startswith(("def "+identifier+" ","theorem "+identifier+" ")))
        end=next(i for i in range(start,len(text)) if first_source_line in text[i])
        result[key]=dict(commit=commit,path=path,sha256=digest(raw),declaration=identifier,lines=[start+1,end+1])
    cite("horn_clause","ImplicacoesCruzadas","asClause","r.head.toList.map")
    cite("four_variable_example","Trinity","cadeia","[⟨3, false⟩, ⟨0, false⟩]")
    cite("implication","CorrelacoesDistintas","implication","Fin.natAdd n i, b")
    cite("equality","CorrelacoesDistintas","equalCNF","implication i false")
    cite("wall","OResumoEPsiBit","a_parede_de_todas_as_variaveis","= 2 ^ n")
    cite("frontier","OResumoEPsiBit","fronteira","varsDas (φ.drop j)")
    cite("prefix_scalar","ACurvaEAEstado","mesma_curva_para_todo_tempo","particao (custoCNF prefixoNeg)")
    cite("prefix_continuation","ACurvaEAEstado","palavras_opostas_depois_da_mesma_clausula","continuacaoNeg")
    probe=Path(handoff["handoff"]["path"]).parent/"sonda_cadeia_caminho.lean"
    text=probe.read_text("utf-8-sig").splitlines()
    result["path_lemma"]=dict(path=str(probe),sha256=oracle.sha(probe),
        theorem_lines={x:next(i for i,l in enumerate(text,1) if l.startswith("theorem "+x+" "))
                       for x in ("cadeia_refl","cadeia_trans","ligadas_sim","cadeia_sim")},
        role="Propriedades da relação de caminho. A CNF da cadeia de implicações é uma instância derivada.")
    return result


def controls(original, refs):
    originals={c["id"]:c for c in original}
    rows=[]
    def emit(family,n,cs,keys,method):
        rows.append(dict(id=f"frontier_{family}_{n}",family=family,n=n,timed=True,clauses=cs,
            source=dict(origin="DERIVED_EVALUATION_INSTANCE",construction=method,
                        references=[refs[k] for k in keys])))
    for n in (20,22,24):
        emit("chain",n,[[-i,i+1] for i in range(1,n)],["horn_clause","four_variable_example","path_lemma"],
             "Rule(body=[i], head=i+1) em cada aresta consecutiva. Trinity.cadeia exibe as três primeiras arestas e tem duas cláusulas adicionais próprias.")
        m=n//2
        forward=[[-i,m+i] for i in range(1,m+1)]
        reverse=[[i,-(m+i)] for i in range(1,m+1)]
        cs=forward+reverse
        require(cs==originals[f"equal_pairs_{n}"]["clauses"],"frozen equalCNF differs")
        emit("equal_split",n,cs,["implication","equality"],"Ordem da fonte equalCNF; todas as idas e depois todas as voltas.")
        paired=[c for pair in zip(forward,reverse) for c in pair]
        emit("equal_adjacent",n,paired,["implication","equality"],"Mesmas ocorrências; volta de cada par imediatamente depois da ida.")
    for n in (12,20):
        wide=list(range(1,n+1))
        emit("wall",n,[wide,wide.copy()],["wall"],"C usa uma vez cada variável com sinal positivo. [C,C] retém ambas as ocorrências.")
    return rows


def analytical(family,n):
    if family=="chain":
        # 0 b1 ... bn 1 has d descents and d+1 ascents iff 2d+1 of n+1 edges change.
        return [math.comb(n+1,2*d+1) if 2*d+1<=n+1 else 0 for d in range(n)]
    if family.startswith("equal_"):
        m=n//2
        return [(1<<m)*math.comb(m,d) for d in range(m+1)]+[0]*m
    require(family=="wall","unknown control")
    return [(1<<n)-1,0,1]


def result(case):
    n,cs,family=case["n"],case["clauses"],case["family"]
    h,widths=frontier(n,cs)
    require(h==analytical(family,n),"analytic polynomial "+case["id"])
    K=dpll(n,cs)
    require(K==h[0],"DPLL "+case["id"])
    width={"chain":1,"equal_split":n,"equal_adjacent":2,"wall":n}[family]
    require(max(widths)==width,"frontier width "+case["id"])
    if n<=20:
        independent,_=oracle.previous.bitmap_histogram(n,cs)
        require(h==independent,"bitmap "+case["id"])
    for precision in (80,160,320):
        try:
            row=oracle.previous.weighted_certificate(n,h,precision)
            break
        except ArithmeticError:
            if precision==320:
                raise
    for j in (row["j_A"],row["j_B"]):
        require(oracle.previous.evaluate(row,j) and not oracle.previous.evaluate(row,j+4),"dyadic check")
    row.update(case_id=case["id"],K_dpll=K,analytic_histogram_match=True,bitmap_checked=n<=20,
               clause_count=len(cs),frontier_width_after_each_prefix=widths,
               max_width=width,logical_cells_at_peak=1<<width)
    return row


def compare_and_publish(targets, expected):
    # No replace. An atomic hard link creates the destination iff absent; a racing
    # publisher must have identical bytes. Reference is the last (commit) artifact.
    def inputs_match():
        for path,sha in expected.items():
            require(oracle.sha(path)==sha,"input changed since snapshot: "+path.name)
    inputs_match()
    for path,data in targets:
        if path.exists():
            require(path.read_bytes()==data,"refusing to replace "+path.name)
    for path,data in targets:
        inputs_match()
        if not path.exists():
            with NamedTemporaryFile(dir=HERE,delete=False) as stream:
                tmp=Path(stream.name)
                stream.write(data)
                stream.flush()
                os.fsync(stream.fileno())
            try:
                require(tmp.read_bytes()==data,"staging bytes changed")
                try:
                    os.link(tmp,path)
                except FileExistsError:
                    pass
            finally:
                tmp.unlink()
        require(path.read_bytes()==data,"concurrent publication differs: "+path.name)
    inputs_match()


def main():
    handoff=HERE/"HANDOFF_SOURCE.json"
    ref=HERE/"CPU_REFERENCE.json"
    corpus=HERE/"corpus.json"
    original=json.loads(corpus.read_bytes())
    previous_report=json.loads(handoff.read_bytes())
    expected={corpus:previous_report["corpus_sha256"],ref:previous_report["cpu_reference_sha256"],
              handoff:oracle.sha(handoff),Path(__file__).resolve():oracle.sha(Path(__file__))}
    prior=json.loads(ref.read_bytes())
    expected.update({HERE/"build.py":prior["build_sha256"], HERE/"oracle.py":prior["oracle_sha256"],
                     oracle.OLD/"oracle.py":prior["previous_oracle_sha256"]})
    require(len(original)==34 and digest(corpus.read_bytes())==expected[corpus],"base corpus CAS")
    require(oracle.sha(ref)==expected[ref],"base CPU reference CAS")
    refs=sources(previous_report)
    probe=refs["path_lemma"]
    expected[Path(probe["path"])]=probe["sha256"]
    cases=controls(original,refs)
    tests=small_audit()
    require(tests["distinct_random_ordered_inputs"]>=100,"small case diversity")
    rows={c["id"]:result(c) for c in cases}
    for n in (20,22,24):
        a,b=(rows[f"frontier_equal_{order}_{n}"] for order in ("split","adjacent"))
        require(a["histogram"]==b["histogram"] and a["four_W_bounds"]==b["four_W_bounds"],"reordering")
    curve={}
    for positive in (True,False):
        name="continuacaoPos" if positive else "continuacaoNeg"
        original_case=next(c for c in original if c["id"]=="ACurvaEAEstado."+name)
        def inspect(j,seen,active,table,root):
            if j==1:
                curve[name]={"x=false":table.value(root,{table.rank[1]:False}),
                             "x=true":table.value(root,{table.rank[1]:True})}
        h,_=frontier(1,original_case["clauses"],inspect)
        cells=curve[name]
        cells["prefix_total"]=add(cells["x=false"],cells["x=true"])
        cells.update(final_histogram=h,K=h[0])
    require(curve["continuacaoPos"]["prefix_total"]==curve["continuacaoNeg"]["prefix_total"]==(1,1)
            and [curve[k]["K"] for k in ("continuacaoPos","continuacaoNeg")]==[1,0],"prefix control")
    data=encoded(cases)
    report=dict(schema="v413-frontier-cpu/1",corpus_sha256=digest(data),cases=rows,
        inputs=[dict(path=str(p),sha256=h) for p,h in expected.items()],sources=refs,
        cpu_algorithm="Tabela condicional exata em diagrama de decisão reduzido, ordem da primeira ocorrência. Multiplica por z para cláusula falsa. Ao esquecer um nome, soma os dois ramos; aresta omitida também tem multiplicidade dois. O prefixo só conta variáveis vistas. Para a normalização de resumo no domínio inteiro, multiplicar por 2^(n-|vistas|).",
        coeficiente_zero="H(z)=soma_x z^custo(x); [z^0]H=K conta exatamente as atribuições de custo zero. A soma de todos os coeficientes é 2^n.",
        formulas=dict(chain="H[d]=binom(n+1,2d+1): em 0 x1 … xn 1 há 2d+1 transições com d descidas. K=n+1.",
                      equal_pairs="H(z)=(2+2z)^(n/2) nas duas ordens. Somente um dos dois sentidos falha se os bits diferem.",
                      wall="H(z)=2^n-1+z². Somente a atribuição toda falsa viola as duas ocorrências."),
        curve_prefix=curve,curve_interpretation="O escalar 1+z coincide nos prefixos x e ¬x. Para z fixo ele é a soma das duas células. As células trocam 1 e z de posição; ao acrescentar [x] os totais passam a 1+z² e 2z. Estado condicional importa para a continuação.",
        selftest=tests,scope="Largura e células lógicas por corte. O diagrama pode compartilhar células; não se mediram tempo ou memória de GPU.")
    compare_and_publish([(HERE/"frontier_controls.json",data),
                         (HERE/"FRONTIER_CONTROLS_REFERENCE.json",encoded(report))],expected)
    print(f"{len(cases)} controles; {tests['distinct_random_ordered_inputs']} aleatórios distintos; {tests['conditional_histograms_checked']} histogramas condicionais conferidos.")
    print("corpus SHA256",report["corpus_sha256"])


if __name__=="__main__":
    main()
