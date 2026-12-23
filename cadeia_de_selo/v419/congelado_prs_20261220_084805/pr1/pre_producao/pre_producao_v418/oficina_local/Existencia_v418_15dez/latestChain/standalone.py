"""Regenerate the independent Std variant from the PR and the direct proof."""
from pathlib import Path
import re,hashlib,json
base=Path(__file__).resolve().parent
pins=json.loads((base.parent/'head'/'sources.json').read_text(encoding='utf8'))['sources']
def get(name):
    data=(base.parent/'head'/name).read_bytes()
    assert hashlib.sha256(data).hexdigest()==pins[name]['sha256']
    return data.decode('utf8')
a=get('OFechoTruncado.lean')
b=get('OFechoCompleto.lean')
core=json.loads(r'''"import Std\n/-! Standalone counterpart of the PR rule, with last-occurrence deduplication.\n    No imports from mathlib; the indexing set is the Boolean n-cube. -/\nset_option autoImplicit false\nset_option maxHeartbeats 2000000\nnamespace ChainCore418\nabbrev Row := List (Nat × Bool)\nabbrev Formula := List Row\nlocal notation \"Cl\" => Row\nlocal notation \"Fm\" => Formula\ndef trim : Row → Row\n | [] => []\n | p :: t => if p ∈ t then trim t else p :: trim t\n\ntheorem trim_len (c : Row) : (trim c).length ≤ c.length := by\n  induction c with\n  | nil => simp [trim]\n  | cons p t ih =>\n    rw [trim]\n    split <;> simp only [List.length_cons] <;> omega\n\ntheorem trim_mem {p : Nat × Bool} {c : Row} : p ∈ trim c ↔ p ∈ c := by\n  induction c with\n  | nil => simp [trim]\n  | cons a t ih =>\n    rw [trim]\n    split\n    · next h =>\n      rw [ih,List.mem_cons]\n      exact ⟨Or.inr,fun e => e.elim (fun e => e.symm ▸ h) id⟩\n    · simp only [List.mem_cons,ih]\n\ndef cumpre (w : List Bool) (c : Row) : Bool :=\n  c.any fun p => (w[p.1]? == some p.2)\ndef verificaNaFita (f : Formula) (w : List Bool) : Bool := f.all (cumpre w)\ndef satisfazivel (f : Formula) : Prop := ∃ w, verificaNaFita f w = true\n\n"''')
s=a[a.index('def tira '):a.index('/-- O fecho truncado em `t`')]
s+=a[a.index('def sucK '):a.index('/-- Depois de `t`')]
s+=b[b.index('theorem cumpre_de_letra '):b.index('theorem letra_de_cumpre ')]
s+=b[b.index('theorem sucK_cresce '):b.index('/-- ★ O fecho é completo')]
s=s.replace('(tira i true C ++ tira i false D).dedup','trim (tira i true C ++ tira i false D)').replace('List.mem_dedup','trim_mem').replace('(List.dedup_sublist _).length_le','trim_len _')
s=s.replace('ℕ','Nat')
x=(base/'Chain.lean').read_text(encoding='utf8')
x=x[x.index('def dim '):x.index('theorem exponential ')]
x=x.replace('List.mem_dedup','trim_mem')
x=x.replace('(hp : (i,true) ∈ c) (hm : (i,false) ∈ d)','(hp : (i,true) ∈ c) (hm : (i,false) ∈ d) (hw0 : c.length + d.length ≤ 2*dim n)')
x=x.replace('a_largura_dois_n_nao_corta _ _ (bounded n) t _ hr','Nat.le_trans (a_largura_do_resolvente i c d) hw0')
x=x.replace('∃ c ∈ stage n t, ∀ p,','∃ c ∈ stage n t, c.length ≤ 1 + 3*t ∧ ∀ p,')
x=x.replace('by simp [stage,sucK,chain], by simp [picks]','by simp [stage,sucK,chain], by simp, by simp [picks]')
x=x.replace('⟨c,hc,eq⟩ := ih','⟨c,hc,hl,eq⟩ := ih').replace('⟨c,hc,eq⟩ := path','⟨c,hc,hl,eq⟩ := path')
x=x.replace('refine ⟨_,resolve_at hi hc edgeIn hp List.mem_cons_self', '''have hlen : (edge n t (choice t)).length = 3 := rfl
    refine ⟨_,resolve_at hi hc edgeIn hp List.mem_cons_self (by unfold dim; omega)''')
x=x.replace('(edge_max ht _),?_⟩','''(edge_max ht _),?_,?_⟩
    · exact Nat.le_trans (a_largura_do_resolvente (x n t) c (edge n t (choice t))) (by omega)''')
x=x.replace('hneg ((eq _).mpr (Or.inl rfl)) List.mem_cons_self','hneg ((eq _).mpr (Or.inl rfl)) List.mem_cons_self (by simp only [dim,List.length_cons,List.length_nil]; omega)')
x=x.replace('ℕ','Nat').replace('le_rfl','(Nat.le_refl _)')
extra="""
theorem injective_prime_family {n : Nat} {book : Formula}
    (h : ∀ c ∈ stage n (n+1), ∃ d ∈ book, d ⊆ c ∧ implicate n d) :
    ∃ key : (Fin n → Bool) → Row,
      (∀ u v, key u = key v → u = v) ∧ (∀ u, key u ∈ book ∧ prime n (key u)) := by
  classical
  have ex : ∀ u : Fin n → Bool, ∃ d ∈ book,
      selects n (extend u) d ∧ implicate n d := by
    intro u
    obtain ⟨c,hc,eq⟩ := final_row n (extend u)
    obtain ⟨d,hd,hs,hi⟩ := h c hc
    have hr := prime_minimal eq hs hi
    refine ⟨d,hd,?_,hi⟩
    intro p
    exact ⟨fun hm => (eq p).mp (hs hm),fun hq => hr ((eq p).mpr hq)⟩
  let key := fun u => Classical.choose (ex u)
  have hk (u : Fin n → Bool) :
     key u ∈ book ∧ selects n (extend u) (key u) ∧ implicate n (key u) :=
    Classical.choose_spec (ex u)
  refine ⟨key,?_,?_⟩
  · intro u v e
    funext j
    have h1 := (hk u).2.1
    rw [e] at h1
    have hv := distinguish h1 (hk v).2.1 j.isLt
    simpa [extend,j.isLt] using hv
  · intro u
    exact ⟨(hk u).1,(hk u).2.2,all_positive (hk u).2.1,fun _ hs hi => prime_minimal (hk u).2.1 hs hi⟩

theorem actual_family (n : Nat) :
    ∃ key : (Fin n → Bool) → Row,
      (∀ u v, key u = key v → u = v) ∧
      (∀ u, key u ∈ stage n (n+1) ∧ prime n (key u)) :=
  injective_prime_family (fun c hc => ⟨c,hc,fun _ e => e,valid hc⟩)

end ChainCore418
"""
body=core+s+x+extra
body+='\n'+'\n'.join('#print axioms ChainCore418.'+name for name in re.findall('^theorem (\\w+)',body,re.M))+'\n'
out=base/'ChainCore.lean'
if out.exists():
    assert out.read_bytes()==body.encode()
else:
    temp=out.with_suffix('.lean.tmp')
    with temp.open('xb') as f:
        f.write(body.encode())
    assert temp.read_bytes()==body.encode()
    temp.rename(out)
