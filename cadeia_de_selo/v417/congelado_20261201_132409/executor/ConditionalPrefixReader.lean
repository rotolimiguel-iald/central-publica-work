import SharedResidualBudget
import PairRewriteTM2
import TGLExt.SimCompleta

set_option autoImplicit false

namespace GoalPNP.ConditionalPrefixReader

open TGLExt.PonteCookLevin TGLExt.APonteAoTM2 TGLExt.AMaquinaTM2DaVerificacao
open TGLExt.AFronteiraNaLinguaClassica (codificaSoFormula)
open GoalPNP.SharedResidualBudget (frontier_length)

def allowed : Option Bool → Bool → Bool
  | none, _ => true
  | some v, b => v == b

def viable (p : FormulaCrua) (bits : List Bool) : Bool :=
  p.all fun c => c.any fun l => allowed bits[l.1]? l.2

private theorem denied (v : Option Bool) (b : Bool) :
    allowed v b = false ↔ v = some (!b) := by
  cases v with
  | none => cases b <;> decide
  | some v => cases v <;> cases b <;> decide

theorem refused_iff (p : FormulaCrua) (bits : List Bool) :
    viable p bits = false ↔ ∃ c ∈ p, ∀ l ∈ c, bits[l.1]? = some (!l.2) := by
  simp only [viable, List.all_eq_false, Bool.not_eq_true, List.any_eq_false, denied]

private theorem allowed_prefix {bits ext : List Bool} {i : ℕ} {b : Bool}
    (ok : allowed ((bits ++ ext)[i]?) b = true) : allowed (bits[i]?) b = true := by
  by_cases hi : i < bits.length
  · simpa only [List.getElem?_append_left hi] using ok
  · rw [List.getElem?_eq_none (by omega : bits.length ≤ i)]
    rfl

theorem viable_prefix (p : FormulaCrua) (bits ext : List Bool) :
    viable p (bits ++ ext) = true → viable p bits = true := by
  simp only [viable, List.all_eq_true, List.any_eq_true]
  intro h c hc
  obtain ⟨l,hl,ok⟩ := h c hc
  exact ⟨l,hl,allowed_prefix ok⟩

private theorem full_read (p : FormulaCrua) (bits : List Bool) (full : nomesDaFita p ≤ bits.length) :
    viable p bits = verificaNaFita p bits := by
  apply Bool.eq_iff_iff.mpr
  simp only [viable, verificaNaFita, List.all_eq_true, List.any_eq_true]
  apply forall_congr' ; intro c
  apply forall_congr' ; intro hc
  apply exists_congr ; intro l
  apply and_congr_right ; intro hl
  have bound := (indice_na_fita p hc hl).trans_le full
  simp [List.getElem?_eq_getElem bound, allowed]

/-- Positive-only encoding. Both rails are on when the variable is still free.
The encoded formula is independent of the current branch. -/
def rail (l : ℕ × Bool) : ℕ × Bool := (2*l.1 + (if l.2 then 1 else 0), true)

def railFormula (p : FormulaCrua) : FormulaCrua := p.map (List.map rail)

def firstMark : Simbolo → Simbolo
  | .litF => .litT
  | s => s

def extraMark : Simbolo → Option Simbolo
  | .tick | .litT => some .tick
  | _ => none

private abbrev image := Ordem011.PairRewrite.image firstMark extraMark

private theorem double_ticks (k : ℕ) :
    (List.replicate k Simbolo.tick).flatMap image = List.replicate (2*k) Simbolo.tick := by
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [show 2*(k+1) = (2*k+1)+1 by omega]
    simp [List.replicate_succ, ih, image, Ordem011.PairRewrite.image, firstMark, extraMark]

private theorem encode_literal (l : ℕ × Bool) :
    (codificaLiteral l).flatMap image = codificaLiteral (rail l) := by
  rcases l with ⟨i,b⟩
  cases b <;> simp [codificaLiteral,rail,double_ticks,List.replicate_succ,
    image,Ordem011.PairRewrite.image,firstMark,extraMark]

private theorem encode_clause (c : List (ℕ × Bool)) :
    (codificaClausula c).flatMap image = codificaClausula (c.map rail) := by
  have lits : (c.flatMap codificaLiteral).flatMap image = (c.map rail).flatMap codificaLiteral := by
    induction c with
    | nil => rfl
    | cons l c ih => simp only [List.flatMap_cons, List.flatMap_append, encode_literal, ih, List.map_cons]
  simp [codificaClausula,List.flatMap_append,lits,image,Ordem011.PairRewrite.image,firstMark,extraMark]

/-- Physical one-time rail compilation on the exact canonical frontier input. -/
def compile_formula (p : FormulaCrua) :
    Turing.TM2OutputsInTime (Ordem011.PairRewrite.machine firstMark extraMark)
      (codificaSoFormula p) (some (codificaSoFormula (railFormula p)))
      (2*(codificaSoFormula p).length + 2) := by
  have clauses : (p.flatMap codificaClausula).flatMap image = (railFormula p).flatMap codificaClausula := by
    induction p with
    | nil => rfl
    | cons c p ih =>
      change ((codificaClausula c ++ p.flatMap codificaClausula).flatMap image) =
        codificaClausula (c.map rail) ++ (railFormula p).flatMap codificaClausula
      rw [List.flatMap_append, encode_clause, ih]
  have encode : Ordem011.PairRewrite.rewriteWord firstMark extraMark (codificaSoFormula p) =
      codificaSoFormula (railFormula p) := by
    change (codificaSoFormula p).flatMap image = _
    simp [codificaSoFormula, codificaEntrada, codificaBits, codificaFormula,
      List.flatMap_append, clauses,image,Ordem011.PairRewrite.image,firstMark,extraMark]
  rw [← encode]
  exact Ordem011.PairRewrite.outputs firstMark extraMark _

def railBits (n : ℕ) (bits : List Bool) : List Bool :=
  List.ofFn (fun j : Fin (2*n) => allowed bits[j.val/2]? (j.val%2 == 1))

private theorem rail_read (n : ℕ) (bits : List Bool) (l : ℕ × Bool) (hl : l.1 < n) :
    ((railBits n bits)[(rail l).1]? == some (rail l).2) = allowed bits[l.1]? l.2 := by
  rcases l with ⟨i,b⟩
  change i < n at hl
  cases b <;> simp only [rail, ↓reduceIte, Bool.false_eq_true, Nat.add_zero, railBits,
    List.getElem?_ofFn, dif_pos (by omega : 2*i < 2*n), dif_pos (by omega : 2*i+1 < 2*n)]
  all_goals
    simp only [show 2*i / 2 = i by omega, show (2*i+1) / 2 = i by omega,
      show 2*i % 2 = 0 by omega, show (2*i+1) % 2 = 1 by omega]
    cases bits[i]? with
    | none => rfl
    | some v => cases v <;> rfl

theorem same_scan (p : FormulaCrua) (bits : List Bool) :
    verificaNaFita (railFormula p) (railBits (nomesDaFita p) bits) = viable p bits := by
  apply Bool.eq_iff_iff.mpr
  simp only [viable, verificaNaFita, railFormula, List.all_map, List.any_map, Function.comp_def,
    List.all_eq_true, List.any_eq_true]
  apply forall_congr' ; intro c
  apply forall_congr' ; intro hc
  apply exists_congr ; intro l
  apply and_congr_right ; intro hl
  rw [rail_read _ _ _ (indice_na_fita p hc hl)]

private theorem literal_size (c : List (ℕ × Bool)) :
    ((c.map rail).flatMap codificaLiteral).length ≤ 2*(c.flatMap codificaLiteral).length := by
  induction c with
  | nil => simp
  | cons l c ih =>
    rcases l with ⟨i,b⟩
    simp only [List.map_cons, List.flatMap_cons, List.length_append]
    cases b <;> simp only [rail, codificaLiteral, Bool.false_eq_true, ↓reduceIte,
      List.length_cons, List.length_replicate] <;> omega

private theorem clauses_size (p : FormulaCrua) :
    ((railFormula p).flatMap codificaClausula).length ≤ 2*(p.flatMap codificaClausula).length := by
  induction p with
  | nil => simp [railFormula]
  | cons c p ih =>
    change (codificaClausula (c.map rail) ++ (railFormula p).flatMap codificaClausula).length ≤ _
    have h := literal_size c
    simp only [List.flatMap_cons, List.length_append, codificaClausula, List.length_singleton]
    omega

/-- One prepared guard input, including the complete witness and a clean one-bit output. -/
theorem tm2_guard (p : FormulaCrua) (bits : List Bool) :
    Nonempty (Turing.TM2OutputsInTime aMaquinaTM2
      (codificaEntrada (railFormula p, railBits (nomesDaFita p) bits))
      (some [viable p bits]) (80*(codificaSoFormula p).length + 5)) := by
  obtain ⟨h⟩ := TGLExt.SimTM2.simulacao_completa (railFormula p, railBits (nomesDaFita p) bits)
  rw [← same_scan]
  refine ⟨⟨h.toEvalsTo, h.steps_le_m.trans ?_⟩⟩
  apply (a_forma_do_custo_e_polinomial _).trans
  have size := clauses_size p
  rw [frontier_length]
  simp only [Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_X, Polynomial.eval_C,
    codificaEntrada, codificaBits, codificaFormula, List.length_append, List.length_singleton,
    List.length_map, railBits, List.length_ofFn, nomesDaFita]
  omega

/-- The guard runs before either child. The second component counts every guard invocation,
including the final node. A successful left branch short-circuits the right branch. -/
def walk (p : FormulaCrua) (bits : List Bool) : ℕ → Bool × ℕ
  | 0 => (viable p bits,1)
  | n+1 => if viable p bits then
      let left := walk p (bits ++ [false]) n
      if left.1 then (true,left.2+1) else
        let right := walk p (bits ++ [true]) n
        (right.1,left.2+right.2+1)
    else (false,1)

theorem pruned_at_node (p : FormulaCrua) (bits : List Bool) (n : ℕ)
    (bad : ∃ c ∈ p, ∀ l ∈ c, bits[l.1]? = some (!l.2)) : walk p bits n = (false,1) := by
  have h := (refused_iff p bits).2 bad
  cases n <;> simp [walk,h]

theorem walk_spec (p : FormulaCrua) (bits : List Bool) (n : ℕ) :
    (walk p bits n).1 = true ↔ ∃ t : List Bool, t.length = n ∧ viable p (bits++t) = true := by
  induction n generalizing bits with
  | zero => simp [walk]
  | succ n ih =>
    have split : (∃ t : List Bool, t.length = n+1 ∧ viable p (bits++t) = true) ↔
        (walk p (bits++[false]) n).1 = true ∨ (walk p (bits++[true]) n).1 = true := by
      rw [ih,ih]
      constructor
      · rintro ⟨t,ht,hv⟩
        cases t with
        | nil => simp at ht
        | cons b t =>
          cases b
          · exact Or.inl ⟨t,by simpa using ht,by simpa [List.append_assoc] using hv⟩
          · exact Or.inr ⟨t,by simpa using ht,by simpa [List.append_assoc] using hv⟩
      · rintro (⟨t,ht,hv⟩|⟨t,ht,hv⟩)
        · exact ⟨false::t,by simp [ht],by simpa [List.append_assoc] using hv⟩
        · exact ⟨true::t,by simp [ht],by simpa [List.append_assoc] using hv⟩
    by_cases h : viable p bits = true
    · rw [split]
      cases left : (walk p (bits++[false]) n).1 <;> simp [walk,h,left]
    · simp only [walk, h, ↓reduceIte, Bool.false_eq_true, false_iff]
      rintro ⟨t,ht,hv⟩
      exact h (viable_prefix p bits t hv)

theorem root_exact (p : FormulaCrua) : (walk p [] (nomesDaFita p)).1 = true ↔ SATcru p := by
  rw [walk_spec]
  simp only [List.nil_append]
  constructor
  · rintro ⟨bits,hn,hv⟩
    rw [full_read p bits (by omega)] at hv
    exact (sat_cru_sse_certificado p).2 ⟨bits,hn.le,hv⟩
  · rintro ⟨x,hx⟩
    let bits := List.ofFn (fun i : Fin (nomesDaFita p) => x i.val)
    have sz : bits.length = nomesDaFita p := List.length_ofFn
    refine ⟨bits,sz,?_⟩
    rw [full_read p bits sz.ge]
    simp only [verificaNaFita, List.all_eq_true, List.any_eq_true, beq_iff_eq]
    intro c hc
    obtain ⟨l,hl,h⟩ := hx c hc
    exact ⟨l,hl,by simp [bits,indice_na_fita p hc hl,h]⟩

end GoalPNP.ConditionalPrefixReader

#print axioms GoalPNP.ConditionalPrefixReader.pruned_at_node
#print axioms GoalPNP.ConditionalPrefixReader.compile_formula
#print axioms GoalPNP.ConditionalPrefixReader.tm2_guard
#print axioms GoalPNP.ConditionalPrefixReader.root_exact
