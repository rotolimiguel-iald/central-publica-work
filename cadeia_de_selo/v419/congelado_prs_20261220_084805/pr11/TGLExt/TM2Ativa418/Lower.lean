import TGLExt.TM2Ativa418.Search
set_option autoImplicit false
set_option maxHeartbeats 5000000
namespace Active418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

open Slot StateTransition
/- Adapt the real prefix argument of Vao_v418_15dez/ActualSteps.lean
   to the five-stack polarity reader. -/
abbrev machine := Turing.TM2.step decM

/-- Some real prefix of the deterministic computation is at least this long. -/
def Prefix (a : Cf) (n : ℕ) : Prop :=
  ∃ b : Cf, ∃ h : EvalsTo machine a (some b), n ≤ h.steps

theorem start (a : Cf) : Prefix a 0 :=
  ⟨a,EvalsTo.refl machine a,Nat.le_refl _⟩

theorem join {a b : Cf} {n p : ℕ} (h : Runs p a b) (q : Prefix b n) :
    Prefix a n := by
  obtain ⟨r⟩ := h
  obtain ⟨c,s,hs⟩ := q
  exact ⟨c,EvalsTo.trans machine a b _ r.toEvalsTo s,
    hs.trans (Nat.le_add_right _ _)⟩

/-- A change of control label costs at least one actual step even if the
    inherited proof of reachability provides only an upper bound. -/
theorem charge {a b : Cf} {n p : ℕ} (h : Runs p a b) (hne : a.l ≠ b.l)
    (q : Prefix b n) : Prefix a (n+1) := by
  obtain ⟨r⟩ := h
  obtain ⟨c,s,hs⟩ := q
  have hr : 1 ≤ r.steps := by
    by_contra hh
    have hz : r.steps = 0 := by omega
    have he := r.evals_in_steps
    rw [hz] at he
    change some a = some b at he
    exact hne (congrArg (fun x : Cf => x.l) (Option.some.inj he))
  exact ⟨c,EvalsTo.trans machine a b _ r.toEvalsTo s,Nat.add_le_add hs hr⟩


theorem long_search (F : Raw) (hu : ¬ satisfazivel F) (n : ℕ) :
    ∀ (d : List Slot) (sg : Bool), rank d + n = 2^count d →
    Prefix (cf .dec none none sg false (verificaNaFita F (d.map value))
      [Simbolo.sep] (codificaFormula F).reverse [] d) n := by
  induction n with
  | zero => exact fun _ _ _ => start _
  | succ n ih =>
    intro d sg hv
    have hver : verificaNaFita F (d.map value) = false :=
      Bool.eq_false_iff.mpr (fun h => hu ⟨d.map value,h⟩)
    rw [hver]
    apply charge (dec_nao sg false [Simbolo.sep] (codificaFormula F).reverse [] d)
      (by change (some DΛ.dec : Option DΛ) ≠ some DΛ.inc; decide)
    rcases carry d [] none sg false false [Simbolo.sep] (codificaFormula F).reverse with
      ⟨a,t,v,_,h1,he,hm,hr⟩ | ⟨a,_,h1,hr⟩
    · have h2 := vol2_laco a (some lo) t sg false false [Simbolo.sep] (codificaFormula F).reverse
      simp only [List.reverse_nil,List.nil_append] at he
      rw [he] at h2
      have hc := congrArg count hm
      rw [count_reset,count_reset] at hc
      obtain ⟨sg1,h3⟩ := rodada F v sg false false [Simbolo.sep] (codificaFormula F).reverse (by simp)
      exact join h1 (join h2 (join h3 (ih v sg1 (by rw [hc]; omega))))
    · rw [show n = 0 by omega]
      exact start _

theorem prefix_le_halt {a b : Cf} {n : ℕ} (q : Prefix a n) (stop : machine b = none)
    (run : EvalsTo machine a (some b)) : n ≤ run.steps := by
  obtain ⟨c,r,hr⟩ := q
  let next : Option Cf → Option Cf := flip bind machine
  have dead (j : ℕ) : next^[j] none = none := by
    induction j with
    | zero => rfl
    | succ j ih => rw [Function.iterate_succ_apply',ih]; rfl
  by_contra h
  obtain ⟨j,hj⟩ := Nat.exists_eq_add_of_le (show run.steps+1 ≤ r.steps by omega)
  have he : next^[r.steps] (some a) = some c := r.evals_in_steps
  have he' : next^[run.steps] (some a) = some b := run.evals_in_steps
  have halt : next (some b) = none := stop
  rw [show r.steps = j + (run.steps+1) by omega,Function.iterate_add_apply,
      Function.iterate_succ_apply' next run.steps,he',halt,dead] at he
  contradiction


end Active418
#print axioms Active418.start
#print axioms Active418.join
#print axioms Active418.charge
#print axioms Active418.long_search
#print axioms Active418.prefix_le_halt
