import TGLExt.Pareamento418.Pairing
set_option autoImplicit false
set_option maxHeartbeats 4000000
namespace Pair418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OTetoDoCorte TGLExt.OSentidoConstroiONome TGLExt.OTrianguloAberto
open PaidCut418 Factored418

def keepLive (l : List Fm) := l.filter fun g => decide (g ≠ [[]])
def pack (l : List Fm) : List Fm := if [] ∈ l then [[]] else keepLive l

def pruneStep (l : List Fm) : List Fm :=
  if l = [] then [] else if [] ∈ l then [[]] else pack (passo l)

def runLive (f : Fm) (k : ℕ) := pruneStep^[k] (pack [norm f])

theorem keep_mem (g : Fm) (l : List Fm) :
    g ∈ keepLive l ↔ g ∈ l ∧ g ≠ [[]] := by simp [keepLive]

theorem gone (l : List Fm) :
    keepLive l = [] ↔ l.all (fun g => g == [[]]) = true := by
  simp [keepLive,List.filter_eq_nil_iff]

theorem trim_dedup (l : List Fm) : keepLive l.dedup = (keepLive l).dedup := by
  induction l with
  | nil => rfl
  | cons g l ih =>
    by_cases eq : g = [[]]
    · subst g
      by_cases h : ([[]] : Fm) ∈ l
      · rw [List.dedup_cons_of_mem h]
        simpa [keepLive] using ih
      · rw [List.dedup_cons_of_notMem h]
        simpa [keepLive] using ih
    · have kc : ∀ s, keepLive (g::s) = g::keepLive s := by intro s; simp [keepLive,eq]
      rw [kc l]
      by_cases h : g ∈ l
      · rw [List.dedup_cons_of_mem h,List.dedup_cons_of_mem ((keep_mem g l).mpr ⟨h,eq⟩),ih]
      · rw [List.dedup_cons_of_notMem h,List.dedup_cons_of_notMem
          (show g ∉ keepLive l by simp [keep_mem,h]),kc,ih]

theorem skip_dead (l : List Fm) : keepLive (passo (keepLive l)) = keepLive (passo l) := by
  unfold passo
  rw [trim_dedup,trim_dedup]
  apply congrArg List.dedup
  induction l with
  | nil => rfl
  | cons g l ih =>
    by_cases eq : g = [[]]
    · subst g
      have e : keepLive (([[]] : Fm)::l) = keepLive l := by simp [keepLive]
      rw [e, List.flatMap_cons]
      have a : norm (fixa true ([[]] : Fm)) = [[]] := rfl
      have b : norm (fixa false ([[]] : Fm)) = [[]] := rfl
      rw [a,b]
      simpa [keepLive] using ih
    · have e : keepLive (g::l) = g::keepLive l := by simp [keepLive,eq]
      rw [e,List.flatMap_cons,List.flatMap_cons]
      unfold keepLive at *
      rw [List.filter_append,List.filter_append,ih]

theorem pack_advance (l : List Fm) : pack (passo (keepLive l)) = pack (passo l) := by
  have e : ([] : Fm) ∈ passo (keepLive l) ↔ [] ∈ passo l := by
    have m (s : List Fm) : ([] : Fm) ∈ keepLive s ↔ [] ∈ s := by simp [keep_mem]
    rw [← m,skip_dead,m]
  unfold pack
  simp only [e,skip_dead]

theorem intertwine (l : List Fm) : pruneStep (pack l) = pack (tick l) := by
  by_cases a : ([] : Fm) ∈ l
  · simp [tick,verdict,pack,a,pruneStep]
  have b : ([] : Fm) ∉ keepLive l := by simp [keep_mem,a]
  have k : pack l = keepLive l := if_neg a
  by_cases c : keepLive l = []
  · have d := (gone _).mp c
    simp [pruneStep,k,c,tick,verdict,a,d]
  · have d := mt (gone l).mpr c
    rw [k,pruneStep,if_neg c,if_neg b,pack_advance]
    simp [tick,verdict,a,d,(advance_paid l).1]

theorem live_trace (f : Fm) (k : ℕ) : runLive f k = pack (tick^[k] [norm f]) := by
  unfold runLive
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [Function.iterate_succ_apply',Function.iterate_succ_apply' tick,ih,intertwine]

def readLive (l : List Fm) : Option Bool :=
  if l = [] then some false else if [] ∈ l then some true else none

theorem read_pack (l : List Fm) : readLive (pack l) = verdict l := by
  by_cases a : ([] : Fm) ∈ l
  · simp [readLive,pack,verdict,a]
  · have b : ([] : Fm) ∉ keepLive l := by simp [keep_mem,a]
    simp [readLive,pack,verdict,a,b,gone]

theorem settled (f : Fm) (k : ℕ) (h : hit f ≤ k) :
    runLive f k = if decideSAT f then [[]] else [] := by
  rw [live_trace]
  have a := rerun f k
  rw [if_pos h] at a
  generalize tick^[k] [norm f] = l at a ⊢
  unfold verdict at a
  unfold pack
  split_ifs at a ⊢ <;> simp_all [gone] <;> assumption

theorem live_fixed (f : Fm) (k : ℕ) :
    pruneStep (runLive f k) = runLive f k ↔ hit f ≤ k := by
  constructor
  · intro fix
    by_contra! h
    obtain ⟨j,hj⟩ := Nat.exists_eq_add_of_le h.le
    have e : runLive f (hit f) = runLive f k := by
      rw [hj,Nat.add_comm,runLive,Function.iterate_add_apply]
      exact Function.iterate_fixed fix j
    have r := congrArg readLive e
    rw [live_trace,live_trace,read_pack,read_pack,rerun,rerun,if_pos le_rfl,
      if_neg (Nat.not_le.mpr h)] at r
    contradiction
  · intro h
    rw [settled f k h]
    cases decideSAT f <;> rfl

theorem live_count (f : Fm) (k : ℕ) (h : k < hit f) :
    (camada f k).length ≤ (runLive f k).length+1 := by
  have hv := before f k h
  have a : ([] : Fm) ∉ camada f k := by
    intro e
    simp [verdict,e] at hv
  rw [live_trace,walk,min_eq_left h.le,pack,if_neg a]
  have s : ∀ g ∈ camada f k, g ∈ ([[]] : Fm)::keepLive (camada f k) := by
    intro g hg
    by_cases b : g = [[]] <;> simp [keep_mem,b,hg]
  exact ((camada_nodup f k).subperm s).length_le

end Pair418
#print axioms Pair418.keep_mem
#print axioms Pair418.gone
#print axioms Pair418.trim_dedup
#print axioms Pair418.skip_dead
#print axioms Pair418.pack_advance
#print axioms Pair418.intertwine
#print axioms Pair418.live_trace
#print axioms Pair418.read_pack
#print axioms Pair418.settled
#print axioms Pair418.live_fixed
#print axioms Pair418.live_count
