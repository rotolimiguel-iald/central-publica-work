import TGLExt.Escolha418.Chain
/- Project the selector family with the PR operations themselves.
   A lower bound for the sum of row counts, even after subsumption. -/
set_option autoImplicit false
set_option maxHeartbeats 3500000
namespace Relay418
open Exist418 Basin418 Word418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OFechoComoProjecao
open TGLExt.OFechoTruncado TGLExt.OFechoCompleto TGLExt.OPesoEOGradienteNegativo
open TGLExt.OTransporteDoDesenho

theorem branch (f : Formula) (i : Nat) (x : Word) (b : Bool) (a : freshRows f)
    (m : model f (put x i b)) : model (retire i f) x := by
  let w := spell (unary f) (put x i b)
  have ok : verificaNaFita f w = true := spelling _ _ _ (bound_index f) m
  have g : model (retire i f) (readBits w) :=
    (cleaned _ _).mpr (as_model _ _ (a_morte_guarda_o_sinal i f w ok))
  intro c hc
  obtain ⟨p,hp,v⟩ := List.any_eq_true.mp (g c hc)
  obtain ⟨ne,d,hd,s⟩ := decreases_support f i a c hc p hp
  have u := bound_index f d hd p s
  have eq : readBits w p.1 = x p.1 := by
    unfold readBits
    rw [List.getElem?_eq_getElem (by simp [w,spell,u])]
    simp [w,spell,put,ne]
  exact List.any_eq_true.mpr ⟨p,hp,by rw [eq] at v; exact v⟩

theorem local_exact (f : Formula) (i : Nat) (x : Word) (a : freshRows f) :
    model (retire i f) x ↔ model f (put x i false) ∨ model f (put x i true) :=
  ⟨fun t => one_viable i f x ((cleaned _ _).mp t),
   fun t => t.elim (branch f i x false a) (branch f i x true a)⟩

theorem strict_drop (j : Nat) (f : Formula) (a : freshRows f) (h : below (j+1) f) :
    below j (retire j f) := by
  intro c hc p hp
  obtain ⟨ne,d,hd,s⟩ := decreases_support f j a c hc p hp
  have t := h d hd p s
  omega

def high (n : Nat) : Nat → List Nat
  | 0 => []
  | k+1 => (2*n+k)::high n k

theorem high_projection (n k : Nat) (f : Formula) (a : freshRows f)
    (h : below (2*n+k) f) (x : Word) :
    model (finish (high n k) f) x ↔ ∃ y, model f (combine n x y) := by
  induction k generalizing f with
  | zero =>
    exact ⟨fun v => ⟨blank,(outside n f h x _).mpr v⟩,fun ⟨y,t⟩ => (outside n f h x y).mp t⟩
  | succ k ih =>
    rw [high,finish,ih (retire (2*n+k) f) (after_clean _) (strict_drop (2*n+k) f a h)]
    constructor
    · rintro ⟨y,t⟩
      rw [local_exact _ _ _ a,shift_bit,shift_bit] at t
      exact t.elim (fun q => ⟨_,q⟩) (fun q => ⟨_,q⟩)
    · rintro ⟨y,t⟩
      refine ⟨y,?_⟩
      rw [local_exact _ _ _ a,shift_bit,shift_bit]
      have self : put y k (y k) = y := by
        funext i
        by_cases r : i = k <;> simp [put,r]
      cases e : y k
      · exact Or.inl (by rw [← e,self]; exact t)
      · exact Or.inr (by rw [← e,self]; exact t)

theorem large_cut (n : Nat) :
    2^n ≤ (residual (high n n) (selectors n)).length := by
  have h : below (2*n+n) (enxuga (selectors n)) :=
    fun c hc => legal_selectors n c (survivor _ c hc).1
  apply projection_lower
  intro x
  rw [residual,high_projection _ _ _ (after_clean _) h]
  exact exists_congr (fun _ => cleaned _ _)

theorem pay_at_cut (s t : List Nat) (f : Formula) :
    (finish s f).length ≤ relogio (drawings (s++t) f) := by
  induction s generalizing f with
  | nil =>
    cases t <;> simp [finish,drawings,relogio]
  | cons i s ih =>
    change (finish s (retire i f)).length ≤ f.length + relogio (drawings (s++t) (retire i f))
    exact Nat.le_trans (ih _) (Nat.le_add_left _ _)

theorem original_clock_lower (n : Nat) (t : List Nat) :
    2^n ≤ relogio (drawings (high n n ++ t) (enxuga (selectors n))) :=
  Nat.le_trans (large_cut n) (pay_at_cut _ _ _)

theorem growing_bill (n : Nat) :
    unary (selectors n) ≤ 2*n+1+5*n*(2*n+n) ∧
    2^n ≤ relogio (drawings (high n n ++ List.range (2*n)) (enxuga (selectors n))) ∧
    (∀ x, model (selectors n) (combine n x (probe n x)) ↔ accepts n x) :=
  ⟨small_source n,original_clock_lower _ _,restore_selectors n⟩

def peaks (s : List Nat) (f : Formula) :=
  (drawings s (enxuga f)).map List.length

def concreteOrder : List Nat := [3,4,6,1,7,0,2,5,8,9]

#eval peaks concreteOrder semDescida
#eval relogio (drawings concreteOrder (enxuga semDescida))
#eval verificaNaFita semDescida ((relay concreteOrder semDescida).ergue [])
#eval (List.range 7).map fun n =>
  (n,(residual (high n n) (selectors n)).length,
    relogio (drawings (high n n ++ List.range (2*n)) (enxuga (selectors n))),
    relogio (drawings (List.range (3*n)) (enxuga (selectors n))))
end Relay418
#print axioms Relay418.branch
#print axioms Relay418.local_exact
#print axioms Relay418.strict_drop
#print axioms Relay418.high_projection
#print axioms Relay418.large_cut
#print axioms Relay418.pay_at_cut
#print axioms Relay418.original_clock_lower
#print axioms Relay418.growing_bill
