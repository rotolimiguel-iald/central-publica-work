"""Generate an integer polynomial identity from the measured degree-4 proof."""
from pathlib import Path
import json
from collections import Counter
from itertools import product

r=json.loads(Path(__file__).with_name('degree4.json').read_text(encoding='utf8'))['controls'][1]
f=r['formula']
labels=r['result']['proof']
def row(c):
    return '['+', '.join(f'({abs(x)-1}, {str(x>0).lower()})' for x in c)+']'
def var(v):
    return 'x '+str(v-1)
def multiplier(v):
    return var(v)+' * ' if v else ''
def monomial(s):
    return ' * '.join(map(var,s)) or '1'
def emit():
    coeff=Counter()
    terms=[]
    for i,v in labels:
        c=f[i]
        assert len(set(map(abs,c)))==len(c) and v not in map(abs,c)
        terms.append(multiplier(v)+'bad x '+row(c))
        for seq in product(*([(0,1),(x,-1)] if x>0 else [(-x,1)] for x in c)):
            sign=1
            vs=[v] if v else []
            for y,s in seq:
                sign*=s
                if y:
                    vs.append(y)
            coeff[tuple(sorted(vs))]+=sign
    coeff[()]-=1
    assert all(w%2==0 for w in coeff.values())
    out=["""import TGLExt.AFronteiraNaLinguaClassica
import Mathlib.Tactic.Ring
set_option autoImplicit false
set_option maxHeartbeats 5000000
set_option maxRecDepth 6000
namespace Residual418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

def bitValue (w : List Bool) (i : ℕ) : ℤ := if w[i]? = some true then 1 else 0
def bad (x : ℕ → ℤ) : List (ℕ × Bool) → ℤ
  | [] => 1
  | (i,true) :: c => (1 - x i) * bad x c
  | (i,false) :: c => x i * bad x c

theorem vanish (w : List Bool) (c : List (ℕ × Bool))
    (h : c.any (fun p => w[p.1]? == some p.2) = true) : bad (bitValue w) c = 0 := by
  induction c with
  | nil => contradiction
  | cons p c ih =>
    rcases p with ⟨i,b⟩
    rw [List.any_cons,Bool.or_eq_true] at h
    rcases h with he | he
    · simp only [beq_iff_eq] at he
      cases b <;> simp [bad,bitValue,he]
    · cases b <;> simp [bad,ih he]

def control : List (List (ℕ × Bool)) := ["""+',\n  '.join(map(row,f))+']']
    out+=['def correction (x : ℕ → ℤ) : ℤ :=\n  '+' +\n  '.join(
        f'({w//2}) * '+monomial(s) for s,w in sorted(coeff.items()) if w)]
    out+=['theorem odd_sum (x : ℕ → ℤ) :\n    '+' +\n    '.join(terms)+
          ' =\n    1 + 2 * correction x := by\n  simp only [bad, correction]\n  ring']
    out+=["""theorem impossible_control : decideSAT control = false := by
  classical
  apply Bool.eq_false_iff.mpr
  rw [Ne,decideSAT, decide_eq_true_eq]
  rintro ⟨w,hw⟩
  rw [verificaNaFita,List.all_eq_true] at hw
  have hh := odd_sum (bitValue w)"""]
    idx=sorted(set(i for i,v in labels))
    for i in idx:
        out.append('  have h'+str(i)+' := vanish w '+row(f[i])+' (hw _ (by decide))')
    out+=['  simp only ['+', '.join(f'h{i}' for i in idx)+', mul_zero, add_zero] at hh',
          '  omega','end Residual418','']
    return '\n'.join(out)
if __name__=='__main__':
    print(emit(),end='')
