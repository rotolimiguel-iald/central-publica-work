import TGLExt.TM2Ativa418.Early
import TGLExt.TM2Ativa418.Checkpoints
set_option autoImplicit false
set_option maxHeartbeats 5000000
namespace Active418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

open Polynomial Basin418
theorem early_mono (F : Raw) {u v : ℕ} (hu : u ≤ v) (h : early F u) : early F v := by
  rcases h with h | ⟨x,hm,hr,hb⟩
  · exact Or.inl (h.trans hu)
  · exact Or.inr ⟨x,hm,lt_of_lt_of_le hr hu,hb⟩

noncomputable def allowance (p : Polynomial ℕ) := p*(C 6*X+C 4)+C 8*X+C 10

theorem allowance_eq (p : Polynomial ℕ) (L : ℕ) :
    (allowance p).eval L = work L (p.eval L) := by simp [allowance,work]

theorem criterion (domain : Raw → Prop) :
    (∃ q : Polynomial ℕ, ∀ F, domain F →
      0 < q.eval (lengthIn F) ∧ Send418.Jump solver q F 1) ↔
    (∃ p : Polynomial ℕ, ∀ F, domain F → early F (p.eval (lengthIn F))) := by
  constructor
  · rintro ⟨q,h⟩
    refine ⟨q+1,?_⟩
    intro F hf
    obtain ⟨hp,hj⟩ := h F hf
    rw [eval_add,eval_one]
    exact early_mono F (Nat.add_le_add_right ((Send418.second_jump _ _ _ hp).mp hj) 1)
      (early_necessary F)
  · rintro ⟨p,h⟩
    refine ⟨allowance p,?_⟩
    intro F hf
    have hp : 0 < (allowance p).eval (lengthIn F) := by
      rw [allowance_eq,work]
      omega
    refine ⟨hp,(Send418.second_jump _ _ _ hp).mpr ?_⟩
    rw [allowance_eq]
    exact early_upper F _ (h F hf)

theorem first_success (F : Raw)
    (h : verificaNaFita F ((table F).map value) = true) :
    ticks solver F ≤ 14*lengthIn F+14 := by
  have he : early F 1 := Or.inr ⟨table F,(ready _ (no_high F)).1,
    by rw [(ready _ (no_high F)).2]; decide,h⟩
  have hu := early_upper F 1 he
  change ticks solver F ≤ work (lengthIn F) 1 at hu
  unfold work at hu
  omega

end Active418
#print axioms Active418.early_mono
#print axioms Active418.allowance_eq
#print axioms Active418.criterion
#print axioms Active418.first_success
