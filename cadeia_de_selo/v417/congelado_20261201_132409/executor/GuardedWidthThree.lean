import GuardedUnit

set_option autoImplicit false

namespace GuardedWidthThree

open ClauseContinuation GuardedUnit TGLExt.PonteCookLevin TGLExt.APonteAoTM2
open TGLExt.AFronteiraNaLinguaClassica

abbrev Lit := Nat × Bool

def old (l : Lit) : Lit := (4*l.1+1,l.2)
def proxy (l : Lit) : Nat := 4*l.1 + (if l.2 then 2 else 3)

def block : Clause → FormulaCrua
  | [] => [[guardLit]]
  | l :: ls => [((proxy l,true) :: ls.map old),[(proxy l,false),old l,guardLit]]

def transform (p : FormulaCrua) : FormulaCrua := p.flatMap block

private theorem holds_cons (x : Assignment) (l : Lit) (ls : Clause) :
    holds x (l :: ls) ↔ x l.1 = l.2 ∨ holds x ls := by
  simp [holds]

private theorem holds_old (x : Assignment) (ls : Clause) :
    holds x (ls.map old) ↔ holds (fun i => x (4*i+1)) ls := by
  constructor
  · rintro ⟨l, hl, h⟩
    obtain ⟨k, hk, rfl⟩ := List.mem_map.mp hl
    exact ⟨k, hk, h⟩
  · rintro ⟨l, hl, h⟩
    exact ⟨old l, List.mem_map.mpr ⟨l, hl, rfl⟩, h⟩

private theorem models_transform (x : Assignment) (p : FormulaCrua) :
    models x (transform p) ↔ ∀ c ∈ p, models x (block c) := by
  constructor
  · intro h c hc d hd
    exact h d (List.mem_flatMap.mpr ⟨c, hc, hd⟩)
  · intro h d hd
    obtain ⟨c, hc, hd'⟩ := List.mem_flatMap.mp hd
    exact h c hc d hd'

theorem all_true (p : FormulaCrua) : models (fun _ => true) (transform p) := by
  apply (models_transform _ _).2
  intro c _
  cases c with
  | nil => simp [block, models, holds, guardLit]
  | cons l ls => simp [block, models, holds, guardLit]

theorem width_three (p : FormulaCrua) (hp : ∀ c ∈ p, c.length ≤ 3) :
    ∀ c ∈ transform p, c.length ≤ 3 := by
  intro c hc
  obtain ⟨d,hd,hc'⟩ := List.mem_flatMap.mp hc
  have hw := hp d hd
  cases d with
  | nil =>
    simp [block] at hc'
    subst c
    decide
  | cons l ls =>
    simp [block] at hc'
    rcases hc' with rfl | rfl
    · simpa using hw
    · simp

private def extension (x : Assignment) : Assignment := fun i =>
  if i%4 = 1 ∨ i%4 = 2 then x (i/4)
  else if i%4 = 3 then !x (i/4) else false

private theorem ext_old (x : Assignment) (i : Nat) : extension x (4*i+1) = x i := by
  have hm : (4*i+1)%4 = 1 := by omega
  have hd : (4*i+1)/4 = i := by omega
  simp [extension, hm, hd]

private theorem ext_proxy (x : Assignment) (l : Lit) :
    extension x (proxy l) = decide (x l.1 = l.2) := by
  rcases l with ⟨i,b⟩
  have h₂ : (4*i+2)%4 = 2 := by omega
  have h₃ : (4*i+3)%4 = 3 := by omega
  have d₂ : (4*i+2)/4 = i := by omega
  have d₃ : (4*i+3)/4 = i := by omega
  cases b <;> cases hx : x i <;> simp [proxy, extension, h₂,h₃,d₂,d₃,hx]

private theorem recovers (b : Assignment) (hz : b 0 = false) (c : Clause)
    (hb : models b (block c)) : holds (fun i => b (4*i+1)) c := by
  cases c with
  | nil =>
    have hall := hb [guardLit] (by simp [block])
    simp [holds, guardLit, hz] at hall
  | cons l ls =>
    have left := hb ((proxy l,true) :: ls.map old) (by simp [block])
    have right := hb [(proxy l,false),old l,guardLit] (by simp [block])
    rw [holds_cons, holds_old] at left
    apply (holds_cons _ _ _).2
    rcases left with hp | htail
    · left
      simpa [holds, old, guardLit, hz, hp] using right 
    · exact Or.inr htail

private theorem extends_model (a : Assignment) (c : Clause) (h : holds a c) :
    models (extension a) (block c) := by
  cases c with
  | nil => simp [holds] at h
  | cons l ls =>
    rw [holds_cons] at h
    intro d hd
    simp [block] at hd
    rcases hd with rfl | rfl
    · rw [holds_cons, holds_old]
      simpa [ext_proxy, ext_old] using h
    · by_cases ha : a l.1 = l.2
      · exact ⟨old l, by simp, (ext_old a l.1).trans ha⟩
      · exact ⟨(proxy l,false), List.mem_cons_self, by simp [ext_proxy, ha]⟩

theorem veto_exact (p : FormulaCrua) :
    SATcru (transform p ++ veto [guardLit]) ↔ SATcru p := by
  rw [sat_append_veto]
  constructor
  · rintro ⟨b,hb,hv⟩
    have hn : b 0 ≠ true := fun h => hv ⟨guardLit,List.mem_cons_self,h⟩
    have hf : b 0 = false := Bool.eq_false_iff.mpr hn
    exact ⟨fun i => b (4*i+1), fun c hc => recovers b hf c ((models_transform b p).mp hb c hc)⟩
  · rintro ⟨a,ha⟩
    refine ⟨extension a, (models_transform _ _).mpr (fun c hc => extends_model a c (ha c hc)), ?_⟩
    simp [holds, guardLit, extension]

theorem probe_decides (p : FormulaCrua) :
    redundant (transform p) [guardLit] = false ↔ SATcru p := by
  have h := (redundant_correct (transform p) [guardLit]).trans (not_congr (veto_exact p))
  cases hb : redundant (transform p) [guardLit] <;> simp_all

private def literalCost (c : Clause) := (c.flatMap codificaLiteral).length

private theorem cons_cost (l : Lit) (c : Clause) :
    literalCost (l::c) = l.1 + 1 + literalCost c := by
  simp [literalCost, codificaLiteral, Nat.add_comm, Nat.add_left_comm]
  omega

private theorem old_cost (c : Clause) : literalCost (c.map old) ≤ 4 * literalCost c := by
  induction c with
  | nil => simp [literalCost]
  | cons l ls ih => simp only [List.map_cons, cons_cost, old]; omega

private theorem block_cost (c : Clause) :
    ((block c).flatMap codificaClausula).length ≤ 12 * (codificaClausula c).length := by
  have clauseCost (d : Clause) : (codificaClausula d).length = literalCost d + 1 := by
    simp [literalCost, codificaClausula]
  cases c with
  | nil => decide
  | cons l ls =>
    have hm := old_cost ls
    have hp : proxy l ≤ 4*l.1 + 3 := by unfold proxy; split <;> omega
    simp only [block, List.flatMap_cons, List.flatMap_nil, List.append_nil, List.length_append,
      clauseCost, cons_cost, old, guardLit]
    have hz : literalCost [] = 0 := rfl
    omega

theorem output_length (p : FormulaCrua) :
    (codificaSoFormula (transform p)).length ≤ 12 * (codificaSoFormula p).length := by
  have bound : ((transform p).flatMap codificaClausula).length ≤
      12 * (p.flatMap codificaClausula).length := by
    induction p with
    | nil => decide
    | cons c cs ih =>
      change (((block c ++ transform cs).flatMap codificaClausula).length) ≤ _
      rw [List.flatMap_append, List.flatMap_cons, List.length_append, List.length_append]
      have hm := block_cost c
      omega
  simp [codificaSoFormula,codificaEntrada,codificaFormula,codificaBits] at *
  omega

end GuardedWidthThree

#print axioms GuardedWidthThree.probe_decides
#print axioms GuardedWidthThree.width_three
#print axioms GuardedWidthThree.all_true
#print axioms GuardedWidthThree.output_length
