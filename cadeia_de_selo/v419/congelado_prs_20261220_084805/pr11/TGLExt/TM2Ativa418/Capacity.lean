import TGLExt.TM2Ativa418.Cells
import TGLExt.TM2Ativa418.MassBound
set_option autoImplicit false
set_option maxHeartbeats 5000000
namespace Active418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

open Slot

def kind (ps : List Lit) (i : ℕ) : Slot :=
  if (i,true) ∈ ps then (if (i,false) ∈ ps then lo else pos)
  else if (i,false) ∈ ps then neg else blank

theorem kind_cons (p : Lit) (ps : List Lit) (i : ℕ) :
    kind (p::ps) i = if i = p.1 then mark (kind ps i) p.2 else kind ps i := by
  rcases p with ⟨j,s⟩
  by_cases h : i=j
  · subst j
    cases s <;> by_cases a : (i,true) ∈ ps <;> by_cases b : (i,false) ∈ ps <;>
      simp [kind,mark,a,b]
  · simp [kind,h]

theorem get_adjust (d : List Slot) (p : Lit) (i : ℕ) :
    (adjust d p)[i]? = if i = p.1 then d[i]?.map (fun z => mark z p.2) else d[i]? := by
  induction d generalizing p i with
  | nil => simp [adjust]
  | cons a d ih =>
    rcases p with ⟨_ | j,b⟩ <;> cases i <;> simp [adjust,ih]

theorem table_at (F : Raw) (i : ℕ) (h : i < (codificaSoFormula F).length) :
    (table F)[i]? = some (kind F.flatten i) := by
  unfold table
  induction F.flatten with
  | nil => simp [h,kind]
  | cons p ps ih =>
    rw [List.foldr_cons,get_adjust,ih,kind_cons]
    split <;> rfl

theorem no_high (F : Raw) : hi ∉ table F := by
  intro h
  obtain ⟨i,he⟩ := List.mem_iff_getElem?.mp h
  have hl := List.getElem?_eq_some_iff.mp he
  have bound := hl.choose
  rw [table_length] at bound
  rw [table_at F i bound] at he
  unfold kind at he
  split_ifs at he <;> contradiction

theorem ready (d : List Slot) (h : hi ∉ d) : d.map reset = d ∧ rank d = 0 := by
  induction d with
  | nil => exact ⟨rfl,rfl⟩
  | cons a d ih =>
    simp only [List.mem_cons,not_or] at h
    obtain ⟨m,r⟩ := ih h.2
    cases a <;> simp_all [reset,rank]

def fillOne (a : Slot) (b : Bool) : Slot := if a = lo ∧ b then hi else a

def fill : List Slot → List Bool → List Slot
  | [], _ => []
  | d, [] => d
  | a::d, b::bs => fillOne a b :: fill d bs

theorem fill_reset (d : List Slot) (bs : List Bool) :
    (fill d bs).map reset = d.map reset := by
  induction d generalizing bs with
  | nil => rfl
  | cons a d ih =>
    cases bs with
    | nil => rfl
    | cons b bs =>
      have h : reset (fillOne a b) = reset a := by cases a <;> cases b <;> rfl
      simp [fill,h,ih]

theorem fill_at (d : List Slot) (bs : List Bool) (i : ℕ) (a : Slot) (b : Bool)
    (hd : d[i]? = some a) (hx : bs[i]? = some b) :
    (fill d bs)[i]? = some (fillOne a b) := by
  induction d generalizing bs i with
  | nil => simp at hd
  | cons c t ih =>
    cases bs with
    | nil => simp at hx
    | cons v vs =>
      cases i with
      | zero =>
        simp at hd hx
        subst c
        subst v
        rfl
      | succ i => exact ih vs i hd hx

theorem pure_preserves (ps : List Lit) (i : ℕ) (b : Bool) (h : (i,b) ∈ ps) :
    value (fillOne (kind ps i) b) = b := by
  cases b
  · by_cases a : (i,true) ∈ ps <;> simp [kind,a,h,fillOne,value]
  · by_cases a : (i,false) ∈ ps <;> simp [kind,a,h,fillOne,value]

theorem complete (F : Raw) (sat : satisfazivel F) :
    ∃ d : List Slot, d.map reset = table F ∧ verificaNaFita F (d.map value) = true := by
  obtain ⟨bs,ok⟩ := sat
  refine ⟨fill (table F) bs,(fill_reset _ _).trans (ready _ (no_high F)).1,?_⟩
  rw [verificaNaFita,List.all_eq_true] at ok ⊢
  intro C hc
  obtain ⟨⟨i,b⟩,hp,hit⟩ := List.any_eq_true.mp (ok C hc)
  have hx : bs[i]? = some b := by simpa using hit
  have bounded : i < (codificaSoFormula F).length := by
    have l := TGLExt.ODecisorExaustivo.cl_no_comp F C hc (i,b) hp
    change i < _ at l
    rw [List.length_flatMap] at l
    simp [codificaSoFormula,codificaEntrada,codificaFormula,codificaBits]
    omega
  have e := fill_at _ _ i _ b (table_at F i bounded) hx
  have mem : (i,b) ∈ F.flatten := List.mem_flatten.mpr ⟨C,hc,hp⟩
  exact List.any_eq_true.mpr ⟨(i,b),hp,by
    simp [List.getElem?_map,e,pure_preserves _ _ _ mem]⟩

theorem count_at (d : List Slot) (start : ℕ) (s : Finset ℕ)
    (hs : ∀ j ∈ s, start ≤ j)
    (h : ∀ i, start+i ∈ s ↔ d[i]? = some lo ∨ d[i]? = some hi) :
    count d = s.card := by
  induction d generalizing start s with
  | nil =>
    have he : s = ∅ := by
      apply Finset.eq_empty_iff_forall_notMem.mpr
      intro j hj
      have e := h (j-start)
      rw [Nat.add_sub_of_le (hs j hj)] at e
      simpa using e.mp hj
    rw [he]; rfl
  | cons b d ih =>
    have tail : count d = (s.erase start).card := by
      apply ih (start+1)
      · intro j hj
        obtain ⟨hne,hj⟩ := Finset.mem_erase.mp hj
        have := hs j hj
        omega
      · intro i
        rw [Finset.mem_erase,and_iff_right (by omega),show start+1+i = start+(i+1) by omega,h]
        simp
    have head := h 0
    simp only [Nat.add_zero,List.getElem?_cons_zero,Option.some.injEq] at head
    by_cases ht : start ∈ s
    · have hc := Finset.card_erase_add_one ht
      rcases head.mp ht with rfl | rfl <;> simp only [count] <;> omega
    · rw [Finset.erase_eq_of_notMem ht] at tail
      have hn := mt head.mpr ht
      cases b <;> simp_all [count]

theorem mixed_bound (F : Raw) (i : ℕ) (h : i ∈ mixedSet F) :
    i < (codificaSoFormula F).length := by
  obtain ⟨C,hc,hp⟩ := List.mem_flatten.mp ((mem_mixed F i).mp h).1
  have l := TGLExt.ODecisorExaustivo.cl_no_comp F C hc (i,true) hp
  change i < _ at l
  rw [List.length_flatMap] at l
  simp [codificaSoFormula,codificaEntrada,codificaFormula,codificaBits]
  omega

theorem count_eq (F : Raw) : count (table F) = (mixedSet F).card := by
  apply count_at _ 0 _ (fun _ _ => Nat.zero_le _)
  intro i
  rw [Nat.zero_add]
  by_cases h : i < (codificaSoFormula F).length
  · rw [table_at F i h,mem_mixed]
    by_cases a : (i,true) ∈ F.flatten <;> by_cases b : (i,false) ∈ F.flatten <;>
      simp [kind,a,b]
  · have hm := mt (mixed_bound F i) h
    have hl : (table F).length ≤ i := by rw [table_length];omega
    simp [hm,List.getElem?_eq_none hl]

theorem capacity (F : Raw) : (mixedSet F).card ≤ Nat.sqrt (codificaSoFormula F).length := by
  have h := mixed_weight F
  apply Nat.le_sqrt.mpr
  nlinarith

end Active418

#print axioms Active418.kind_cons
#print axioms Active418.get_adjust
#print axioms Active418.table_at
#print axioms Active418.no_high
#print axioms Active418.ready
#print axioms Active418.fill_reset
#print axioms Active418.fill_at
#print axioms Active418.pure_preserves
#print axioms Active418.complete
#print axioms Active418.count_at
#print axioms Active418.mixed_bound
#print axioms Active418.count_eq
#print axioms Active418.capacity
