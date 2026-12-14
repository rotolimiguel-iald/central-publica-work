import ClauseCoverDP

set_option autoImplicit false
namespace GoalPNP.ClauseCoverWidth

open TGLExt.PonteCookLevin TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open ClauseContinuation ClauseCoverDP

/-- One positive and one negative unit clause per variable, numbered from one. -/
def units (r : ℕ) : FormulaCrua := List.ofFn fun j : Fin (r+r) =>
  if j.val < r then [(j.val+1,true)] else [(j.val-r+1,false)]

private def extension {r : ℕ} (x : Fin r → Bool) (v : ℕ) : Bool :=
  if h : v-1 < r then x ⟨v-1,h⟩ else false

private noncomputable def failed {r : ℕ} (x : Fin r → Bool) : Mask (r+r) := by
  classical
  exact Finset.univ.filter fun j => ¬ holds (extension x) (row (units r) j)

private theorem positive_mem {r : ℕ} (x : Fin r → Bool) (i : Fin r) :
    (⟨i.val,by omega⟩ : Fin (r+r)) ∈ failed x ↔ x i = false := by
  classical
  simp [failed,units,row,extension,holds,i.isLt]

private theorem negative_mem {r : ℕ} (x : Fin r → Bool) (i : Fin r) :
    (⟨r+i.val,by omega⟩ : Fin (r+r)) ∈ failed x ↔ x i = true := by
  classical
  have upper : ¬ r + i.val < r := by omega
  simp [failed,units,row,extension,holds,upper,i.isLt]

private theorem subset_rigid {r : ℕ} (x y : Fin r → Bool) (h : failed x ⊆ failed y) :
    x = y := by
  funext i
  cases hx : x i with
  | false => exact ((positive_mem y i).mp (h ((positive_mem x i).mpr hx))).symm
  | true => exact ((negative_mem y i).mp (h ((negative_mem x i).mpr hx))).symm

private theorem failed_injective (r : ℕ) : Function.Injective (@failed r) := by
  intro x y equality
  exact subset_rigid x y equality.subset

private theorem failed_outcome {r : ℕ} (x : Fin r → Bool) :
    Outcome (units r) (initial (r+r) (units r)) (failed x) := by
  classical
  refine ⟨present (r+r) (units r), by simp [initial],extension x,fun j => ?_⟩
  simp [failed,present,units]

private theorem every_outcome {r : ℕ} (z : Mask (r+r))
    (hz : Outcome (units r) (initial (r+r) (units r)) z) :
    ∃ x : Fin r → Bool, failed x = z := by
  classical
  obtain ⟨s,hs,a,tests⟩ := hz
  obtain rfl : s = present (r+r) (units r) := Finset.mem_singleton.mp hs
  let x : Fin r → Bool := fun i => a (i.val+1)
  refine ⟨x,?_⟩
  ext j
  have hrow : holds (extension x) (row (units r) j) ↔ holds a (row (units r) j) := by
    by_cases low : j.val < r
    · simp [units,row,holds,low,extension,x]
    · have high : j.val-r < r := by omega
      simp [units,row,holds,low,high,extension,x]
  rw [tests j]
  simpa [failed,present,units,j.isLt] using not_congr hrow

/-- Every full assignment leaves a different exact mask of failed clauses. -/
theorem attainable_width (r : ℕ) (f : Frontier (r+r))
    (complete : ∀ z, z ∈ f ↔ Outcome (units r) (initial (r+r) (units r)) z) :
    2^r ≤ f.card := by
  classical
  have member (x : Fin r → Bool) : failed x ∈ f := (complete _).mpr (failed_outcome x)
  let embed (x : Fin r → Bool) : ↥f := ⟨failed x,member x⟩
  have inj : Function.Injective embed := fun _ _ eq => failed_injective r (congrArg Subtype.val eq)
  simpa using Fintype.card_le_of_injective embed inj

/-- The attained masks form a full antichain. No additional attainable mask can dominate one. -/
theorem attainable_antichain (r : ℕ) (f : Frontier (r+r))
    (complete : ∀ z, z ∈ f ↔ Outcome (units r) (initial (r+r) (units r)) z) :
    ∃ e : (Fin r → Bool) ≃ ↥f, ∀ x y, (e x).val ⊆ (e y).val → x = y := by
  classical
  let embed (x : Fin r → Bool) : ↥f := ⟨failed x,(complete _).mpr (failed_outcome x)⟩
  have inj : Function.Injective embed := fun _ _ eq => failed_injective r (congrArg Subtype.val eq)
  have surj : Function.Surjective embed := by
    rintro ⟨z,hz⟩
    obtain ⟨x,hx⟩ := every_outcome z ((complete z).mp hz)
    exact ⟨x,Subtype.ext hx⟩
  exact ⟨Equiv.ofBijective embed ⟨inj,surj⟩, subset_rigid⟩

/-- Both signs use at most r unary ticks, plus a sign and a clause separator. -/
theorem tape_bound (r : ℕ) :
    (codificaSoFormula (units r)).length ≤ (r+r)*(r+2)+2 := by
  have each (c : Clause) (hc : c ∈ units r) : (codificaClausula c).length ≤ r+2 := by
    obtain ⟨j,rfl⟩ := List.mem_ofFn.mp hc
    split <;> simp [codificaClausula,codificaLiteral] <;> omega
  have rows (p : FormulaCrua) (h : ∀ c ∈ p, (codificaClausula c).length ≤ r+2) :
      (p.flatMap codificaClausula).length ≤ p.length*(r+2) := by
    induction p with
    | nil => simp
    | cons c tail ih =>
      have head := h c (List.mem_cons_self ..)
      have rem := ih (fun d hd => h d (List.mem_cons_of_mem c hd))
      simp only [List.flatMap_cons,List.length_append,List.length_cons,Nat.succ_mul]
      omega
  have total := rows (units r) each
  have n : (units r).length = r+r := by simp [units]
  rw [n] at total
  simp only [codificaSoFormula,codificaEntrada,codificaFormula,codificaBits,List.map_nil,
    List.append_nil,List.length_append,List.length_cons,List.length_nil]
  omega

end GoalPNP.ClauseCoverWidth

#print axioms GoalPNP.ClauseCoverWidth.attainable_width
#print axioms GoalPNP.ClauseCoverWidth.attainable_antichain
#print axioms GoalPNP.ClauseCoverWidth.tape_bound
