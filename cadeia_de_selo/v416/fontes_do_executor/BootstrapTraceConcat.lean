import BootstrapReadStep

set_option autoImplicit false

/-! Exact composition and first-signal facts for the implemented bootstrap.
These lemmas concatenate actual traces; they impose no time bound or
assumption about termination, satisfiability, or polynomial growth. -/
namespace TGLExt.BootstrapTraceConcat

open TGLExt.TraducaoTuring TGLExt.ODentroOuMorto TGLExt.BootstrapReadStep

variable {n : ℕ}

theorem readRun_one (φ : CNF n) (c : Config n) :
    readRun φ c 1 = readStep φ c := rfl

theorem readRun_add_live (φ : CNF n) (c d : Config n) (a b : ℕ)
    (ha : readRun φ c a = .inl d) :
    readRun φ c (a + b) = readRun φ d b := by
  induction b with
  | zero => simpa only [Nat.add_zero, readRun_zero] using ha
  | succ b ih =>
      rw [Nat.add_succ, readRun_succ, ih, readRun_succ]

theorem readRun_concat (φ : CNF n) (c d e : Config n) (a b : ℕ)
    (ha : readRun φ c a = .inl d) (hb : readRun φ d b = .inl e) :
    readRun φ c (a + b) = .inl e := by
  rw [readRun_add_live φ c d a b ha, hb]

theorem readRun_live_prefix (φ : CNF n) (c d : Config n) (k : ℕ)
    (hk : readRun φ c k = .inl d) (i : ℕ) (hi : i ≤ k) :
    ∃ e : Config n, readRun φ c i = .inl e := by
  cases hr : readRun φ c i with
  | inl e => exact ⟨e, rfl⟩
  | inr b =>
      have ht := terminal_signal_is_stable φ c i b hr (k - i)
      rw [Nat.add_sub_of_le hi, hk] at ht
      cases ht

theorem readRun_first_signal (φ : CNF n) (c d : Config n) (k : ℕ) (b : Bool)
    (hk : readRun φ c k = .inl d) (hs : readStep φ d = .inr b) :
    readRun φ c (k + 1) = .inr b ∧
      ∀ i ≤ k, ∃ e : Config n, readRun φ c i = .inl e := by
  constructor
  · rw [readRun_succ, hk]
    exact hs
  · intro i hi
    exact readRun_live_prefix φ c d k hk i hi

end TGLExt.BootstrapTraceConcat

#print axioms TGLExt.BootstrapTraceConcat.readRun_add_live
#print axioms TGLExt.BootstrapTraceConcat.readRun_concat
#print axioms TGLExt.BootstrapTraceConcat.readRun_live_prefix
#print axioms TGLExt.BootstrapTraceConcat.readRun_first_signal
