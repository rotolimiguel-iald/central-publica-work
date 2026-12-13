import SharedResidualBudget
import TGLExt.SimCompleta

set_option autoImplicit false

namespace GoalPNP.SharedDispatchTM2

open GoalPNP.SharedResidualBudget TGLExt.PonteCookLevin TGLExt.APonteAoTM2
open TGLExt.TraducaoTuring TGLExt.AFronteiraNaLinguaClassica
open TGLExt.AMaquinaTM2DaVerificacao TGLExt.SimTM2
open IALD.LeitorDaFormula
open IALD.RotulosCompartilhados (emit)

private def extend {d : ℕ} (a : Fin d → Bool) : Fin (d+1) → Bool := Fin.snoc a false

/-- Full raw-index witness for one assignment to the occurring names. -/
def witness (p : FormulaCrua) (a : Fin (names p).card → Bool) : List Bool :=
  List.ofFn (fun i : Fin (nomesDaFita p) => extend a (slot (names p) i.val))

private theorem read_witness (p : FormulaCrua) (a : Fin (names p).card → Bool)
    {l : ℕ × Bool} {c : List (ℕ × Bool)} (hc : c ∈ p) (hl : l ∈ c) :
    (witness p a)[l.1]? = some (extend a (slot (names p) l.1)) := by
  simp only [witness, List.getElem?_ofFn, dif_pos (indice_na_fita p hc hl)]

/-- The original unary formula is reused on the verifier input at every leaf. -/
theorem leaf_bit (p : FormulaCrua) (a : Fin (names p).card → Bool) :
    verificaNaFita p (witness p a) =
      (IALD.RotulosCompartilhados.run (emit (dense (names p) p)) (Fin.snoc a false)).1 := by
  rw [IALD.RotulosCompartilhados.witness_reading]
  apply Bool.eq_iff_iff.mpr
  simp only [verificaNaFita, passes, dense, List.all_map, Function.comp_def, satisfeita,
    List.any_map, Literal.vale, List.all_eq_true, List.any_eq_true, beq_iff_eq]
  apply forall_congr' ; intro c
  apply forall_congr' ; intro hc
  apply exists_congr ; intro l
  apply and_congr_right ; intro hl
  rw [read_witness p a hc hl, Option.some.injEq]
  rfl

private theorem safe_suffix (c : List (ℕ × Bool)) (tail : Word) :
    (codificaClausula c ++ tail).head? ≠ some .tick := by
  cases c with
  | nil => simp [codificaClausula]
  | cons l c => rcases l with ⟨i,b⟩; cases b <;> simp [codificaClausula, codificaLiteral]

/-- One emitted test, from either clause-entry label. On success the physical jump goes to the
next clause. On failure it stays at the next literal. Both scratch stacks return empty. -/
theorem test_dispatch (l : ℕ × Bool) (c : List (ℕ × Bool)) (tail : Word) (bits : List Bool)
    (s : Estado) (entry : Rotulo) (he : entry = .lerClausula ∨ entry = .proximoLiteralCheck) :
    let remainder := codificaClausula c ++ tail
    let success := bits[l.1]? == some l.2
    ∃ t, Runs (4*l.1 + 10 + if success then (codificaClausula c).length else 0)
      (cfg entry s (codificaBits bits) (codificaLiteral l ++ remainder) [] [])
      (if success then cfg .lerClausula t (codificaBits bits) tail [] []
       else cfg .proximoLiteralCheck t (codificaBits bits) remainder [] []) := by
  dsimp only
  let st : Estado := (s.1,false,s.2.2)
  have first : Runs 1
      (cfg entry s (codificaBits bits) (codificaLiteral l ++ (codificaClausula c ++ tail)) [] [])
      (cfg .lerLiteral st (codificaBits bits) (codificaLiteral l ++ (codificaClausula c ++ tail)) [] []) := by
    apply Runs.one
    rcases l with ⟨i,b⟩
    rcases he with rfl | rfl <;> cases b <;> simp only [st, codificaLiteral, Bool.false_eq_true,
      ↓reduceIte, List.cons_append] <;> tmstep
  obtain ⟨t, read⟩ := literal_run l bits (codificaClausula c ++ tail) (safe_suffix c tail) st
  cases h : (bits[l.1]? == some l.2) with
  | false =>
    simp only [h, Bool.false_eq_true, ↓reduceIte] at read ⊢
    exact ⟨t, (first.trans read).mono (by omega)⟩
  | true =>
    simp only [h, ↓reduceIte] at read ⊢
    obtain ⟨u, jump⟩ := skip_run c tail (codificaBits bits) t
    exact ⟨u, ((first.trans read).trans jump).mono (by omega)⟩

/-- Uniform price of any test actually present. The bound uses the full raw frontier input
with its separator, including when the test succeeds and jumps over the entire suffix. -/
theorem dispatch_budget (p : FormulaCrua) (before : List (ℕ × Bool)) (l : ℕ × Bool)
    (after : List (ℕ × Bool)) (hm : before ++ l :: after ∈ p) (hit : Bool) :
    4*l.1 + 10 + (if hit then (codificaClausula after).length else 0) ≤
      5*(codificaSoFormula p).length + 10 := by
  have hi := indice_na_fita p hm (show l ∈ before ++ l :: after by simp)
  unfold nomesDaFita at hi
  have hs : (codificaClausula after).length ≤ (codificaFormula p).length := by
    obtain ⟨pre,post,rfl⟩ := List.mem_iff_append.mp hm
    simp [codificaFormula, codificaClausula, List.flatMap_append]
    omega
  rw [frontier_length]
  cases hit <;> simp only [Bool.false_eq_true, ↓reduceIte] <;> omega

/-- A test in the compact shared program takes the same branch as the physical verifier on
the original formula and supplied leaf witness, within a single uniform movement bound. -/
theorem test_in_leaf (p : FormulaCrua) (a : Fin (names p).card → Bool)
    (before : List (ℕ × Bool)) (l : ℕ × Bool) (after : List (ℕ × Bool))
    (hm : before ++ l :: after ∈ p) (tail : Word) (s : Estado) (entry : Rotulo)
    (he : entry = .lerClausula ∨ entry = .proximoLiteralCheck) :
    let lit : Literal ((names p).card+1) := ⟨slot (names p) l.1, l.2⟩
    let bs := codificaBits (witness p a)
    let rest := codificaClausula after ++ tail
    ∃ t, Runs (5*(codificaSoFormula p).length + 10)
      (cfg entry s bs (codificaLiteral l ++ rest) [] [])
      (if lit.vale (Fin.snoc a false) then cfg .lerClausula t bs tail [] []
       else cfg .proximoLiteralCheck t bs rest [] []) := by
  dsimp only
  have agrees : ((witness p a)[l.1]? == some l.2) =
      (⟨slot (names p) l.1, l.2⟩ : Literal ((names p).card+1)).vale (Fin.snoc a false) := by
    rw [read_witness p a hm (show l ∈ before ++ l :: after by simp)]
    rfl
  obtain ⟨t,ht⟩ := test_dispatch l after tail (witness p a) s entry he
  rw [← agrees]
  exact ⟨t, ht.mono (dispatch_budget p before l after hm _)⟩

/-- Complete physical run of the existing verifier, from its canonical initial configuration
to clean single-bit halt, for one supplied witness. N is the length of the frontier input. -/
theorem leaf_machine (p : FormulaCrua) (a : Fin (names p).card → Bool) :
    Nonempty (Turing.TM2OutputsInTime aMaquinaTM2 (codificaEntrada (p, witness p a))
      (some [(IALD.RotulosCompartilhados.run (emit (dense (names p) p)) (Fin.snoc a false)).1])
      (40 * (codificaSoFormula p).length + 5)) := by
  obtain ⟨h⟩ := simulacao_completa (p, witness p a)
  rw [← leaf_bit]
  refine ⟨⟨h.toEvalsTo, h.steps_le_m.trans ?_⟩⟩
  apply (a_forma_do_custo_e_polinomial (p, witness p a)).trans
  simp only [Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_X, Polynomial.eval_C,
    codificaEntrada, List.length_append, List.length_singleton, codificaBits, List.length_map,
    witness, List.length_ofFn, nomesDaFita]
  rw [frontier_length]
  omega

end GoalPNP.SharedDispatchTM2

#print axioms GoalPNP.SharedDispatchTM2.leaf_bit
#print axioms GoalPNP.SharedDispatchTM2.test_dispatch
#print axioms GoalPNP.SharedDispatchTM2.dispatch_budget
#print axioms GoalPNP.SharedDispatchTM2.test_in_leaf
#print axioms GoalPNP.SharedDispatchTM2.leaf_machine
