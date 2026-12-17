"""Independent exact rank check. No metric is supplied to the solver."""
from fractions import Fraction as F
from pathlib import Path
import csv, io, json
from itertools import combinations

bases = [(1,0,0),(0,1,0),(0,0,1),(F(3,5),F(4,5),0),(F(3,5),0,F(4,5)),(0,F(3,5),F(4,5))]
rows=[("I", [F(1),F(0),F(0),F(0)], F(1))]
for label,b in zip(('X','Y','Z','XY','XZ','YZ'),bases):
    for phase in [1,-1]:
        rows.append((label+('+' if phase==1 else '-'), [F(1,2)]+[phase*F(u)/2 for u in b], F(0)))

def coeffs(v):
    return [x*x for x in v]+[2*x*y for x,y in combinations(v,2)]

def eliminate(tests):
    arr=[coeffs(v)+[rhs] for _,v,rhs in tests]
    j=0
    for col in range(10):
        k=next((i for i in range(j,len(arr)) if arr[i][col]),None)
        if k is None: continue
        arr[j],arr[k]=arr[k],arr[j]
        arr[j]=[x/arr[j][col] for x in arr[j]]
        for i in range(len(arr)):
            if i!=j:
                arr[i]=[x-arr[i][col]*y for x,y in zip(arr[i],arr[j])]
        j+=1
    assert all(not any(row) for row in arr[j:])
    return j,[str(row[-1]) for row in arr[:j]]

def run():
    selected=[r for r in rows if r[0] not in ('XY-','XZ-','YZ-')]
    rank,sol=eliminate(selected)
    assert eliminate(rows)==(rank,sol) and rank==10
    sub={name:eliminate([r for r in rows if not (r[0][:-1]==name)])[0] for name in ('X','Y','Z','XY','XZ','YZ')}
    result=dict(rank=rank,entries=['00','11','22','33','01','02','03','12','13','23'],solution=sol,
                rank_omitting_one_basis=sub,checks=len(rows),independent=len(selected))
    out=io.StringIO()
    w=csv.writer(out)
    w.writerow(['teste','t','x','y','z','previsao_estrela','usado_na_prova'])
    for row in rows:w.writerow([row[0],*row[1],row[2],int(row in selected)])
    return result,out.getvalue()

if __name__=='__main__':
    result,csv_text=run()
    print(json.dumps(result,indent=2))
    for name,text in [('POSTO.json',json.dumps(result,indent=2)),('SEIS_BASES.csv',csv_text)]:
        dest=Path(__file__).with_name(name)
        if dest.exists():assert dest.read_bytes()==text.encode()
        else:dest.write_bytes(text.encode())
