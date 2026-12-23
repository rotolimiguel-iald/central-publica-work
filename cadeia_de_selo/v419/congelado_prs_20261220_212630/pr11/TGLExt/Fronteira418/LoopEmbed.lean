import TGLExt.Fronteira418.ColetaOnTape
import TGLExt.IgnoreCertificateCore

set_option autoImplicit false

/-!
# Imersão de uma rodada em um controlador de laço

A imersão preserva as pilhas externas, incluindo o combustível. O `halt` da
rodada salta para `check`; a parada global só ocorrerá quando o controlador
decidir que o trabalho terminou.
-/

namespace Fronteira418

open Turing Turing.TM2.Stmt
open GoalPNP.IgnoreCertificate (Cell Reg banks banks_right)

/-- As fases externas necessárias ao carregamento e à iteração. -/
inductive LoopPhase where
  | scan | read | check | restart
  deriving DecidableEq, Fintype

abbrev LoopLabel (R : FinTM2) := Sum LoopPhase R.Λ
abbrev LoopConfig (R : FinTM2) (γ : Type) :=
  TM2.Cfg (Cell R γ) (LoopLabel R) (Reg R γ)

/-- Código da rodada, com `halt` redirecionado para a inspeção do combustível. -/
def liftLoop (R : FinTM2) (γ : Type) : R.Stmt →
    TM2.Stmt (Cell R γ) (LoopLabel R) (Reg R γ)
  | .push k f q => push (.inr k) (fun r => f r.2) (liftLoop R γ q)
  | .peek k f q => peek (.inr k) (fun r x => (r.1, f r.2 x)) (liftLoop R γ q)
  | .pop k f q => pop (.inr k) (fun r x => (r.1, f r.2 x)) (liftLoop R γ q)
  | .load f q => load (fun r => (r.1, f r.2)) (liftLoop R γ q)
  | .branch f a b => branch (fun r => f r.2) (liftLoop R γ a) (liftLoop R γ b)
  | .goto f => goto (fun r => .inr (f r.2))
  | .halt => goto (fun _ => .inl .check)

/-- Configuração imersa; uma configuração já parada vira a fase `check`. -/
def loopMap (R : FinTM2) (γ : Type) (raw scratch : List γ) (c : R.Cfg) :
    LoopConfig R γ :=
  ⟨match c.l with
    | none => some (.inl .check)
    | some l => some (.inr l),
    (none, c.var), banks R raw scratch c.stk⟩

/-- Cada passo da rodada é simulado exatamente, com as pilhas externas intactas. -/
theorem stepAux_liftLoop (R : FinTM2) (γ : Type) (q : R.Stmt)
    (v : R.σ) (s : ∀ k, List (R.Γ k)) (raw scratch : List γ) :
    TM2.stepAux (liftLoop R γ q) (none, v) (banks R raw scratch s) =
      loopMap R γ raw scratch (TM2.stepAux q v s) := by
  induction q generalizing v s with
  | push k f q ih =>
    simp only [liftLoop, TM2.stepAux, banks_right]
    apply ih
  | peek k f q ih =>
    simp only [liftLoop, TM2.stepAux]
    apply ih
  | pop k f q ih =>
    simp only [liftLoop, TM2.stepAux, banks_right]
    apply ih
  | load f q ih => exact ih _ _
  | branch f a b ih₁ ih₂ =>
    cases h : f v <;> simp [liftLoop, TM2.stepAux, h, ih₁, ih₂]
  | goto f => rfl
  | halt => rfl

/-- O início da rodada continua sendo seu `main`, agora imerso. -/
theorem loopMap_init (R : FinTM2) (γ : Type) (raw scratch : List γ)
    (w : List (R.Γ R.k₀)) :
    loopMap R γ raw scratch (initList R w) =
      ⟨some (.inr R.main), (none, R.initialState), banks R raw scratch (initList R w).stk⟩ := by
  rfl

/-- O fim da rodada chega a `check`, com a saída preservada. -/
theorem loopMap_halt (R : FinTM2) (γ : Type) (raw scratch : List γ)
    (w : List (R.Γ R.k₁)) :
    loopMap R γ raw scratch (haltList R w) =
      ⟨some (.inl .check), (none, R.initialState), banks R raw scratch (haltList R w).stk⟩ := by
  rfl

end Fronteira418

#print axioms Fronteira418.stepAux_liftLoop
#print axioms Fronteira418.loopMap_init
#print axioms Fronteira418.loopMap_halt
