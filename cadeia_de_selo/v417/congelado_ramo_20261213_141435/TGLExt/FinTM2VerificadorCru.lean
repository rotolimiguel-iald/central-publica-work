import TGLExt.FinTM2Base

namespace TGLExt

/-!
## Auxiliar de composição de passos para `Turing.FinTM2`
-/

/-- Sequência de exatamente `n` passos de `Turing.TM2.step tm.m` entre configurações. -/
inductive StepsN (tm : Turing.FinTM2) :
    Turing.TM2.Cfg tm.Γ tm.Λ tm.σ → Turing.TM2.Cfg tm.Γ tm.Λ tm.σ → ℕ → Prop
  | refl (c : Turing.TM2.Cfg tm.Γ tm.Λ tm.σ) : StepsN tm c c 0
  | step {c c' c'' : Turing.TM2.Cfg tm.Γ tm.Λ tm.σ} {n : ℕ}
      (hstep : Turing.TM2.step tm.m c = some c')
      (hrest : StepsN tm c' c'' n) :
      StepsN tm c c'' (n + 1)

lemma StepsN.trans {tm : Turing.FinTM2}
    {c₁ c₂ c₃ : Turing.TM2.Cfg tm.Γ tm.Λ tm.σ} {m n : ℕ}
    (h₁ : StepsN tm c₁ c₂ m) (h₂ : StepsN tm c₂ c₃ n) :
    StepsN tm c₁ c₃ (m + n) := by
  induction h₁ with
  | refl _ => simpa using h₂
  | step hs _ ih =>
    rw [Nat.succ_add]
    exact StepsN.step hs (ih h₂)

lemma StepsN.trans_halts {tm : Turing.FinTM2}
    {c₁ c₂ c_end : Turing.TM2.Cfg tm.Γ tm.Λ tm.σ} {m n : ℕ}
    (h₁ : StepsN tm c₁ c₂ m) (h₂ : HaltsInSteps tm c₂ c_end n) :
    HaltsInSteps tm c₁ c_end (m + n) := by
  induction h₁ with
  | refl _ => simpa using h₂
  | step hs _ ih =>
    rw [Nat.succ_add]
    exact HaltsInSteps.step hs (ih h₂)

/-!
## 1. Arquitetura de `FinTM2_VerificadorCru` (5 pilhas, índices unários)
-/

/-- Pilhas de `FinTM2_VerificadorCru`. -/
inductive CruK : Type
  | entrada
  | saida
  | wit
  | witRev
  | idx
  deriving DecidableEq, Fintype

/-- Alfabeto da fita de entrada para `(w, φ)` cru com índices unários. -/
inductive TokCru : Type
  | wBitF
  | wBitT
  | sep
  | tick
  | litPos
  | litNeg
  | fimClaus
  deriving DecidableEq, Fintype

def TokCru.ofBool (b : Bool) : TokCru :=
  if b then .wBitT else .wBitF

/-- Alfabeto por pilha. -/
@[reducible] def CruΓ : CruK → Type
  | .entrada => TokCru
  | .saida   => Bool
  | .wit     => Bool
  | .witRev  => Bool
  | .idx     => Unit

/-- Rótulos de controle da máquina (`.restore` serve tanto para reverter `w` inicial quanto para restaurar após lookup). -/
inductive CruΛ : Type
  | loadW
  | restore
  | scan
  | lookup
  | emit
  deriving DecidableEq, Fintype

/-- Estado interno finito de `FinTM2_VerificadorCru`. -/
structure Cruσ : Type where
  clauseSat : Bool
  allSat    : Bool
  wantPol   : Bool
  hasIdx    : Bool
  curBit    : Option Bool
  curTok    : Option TokCru
  deriving DecidableEq

def cruσEquiv :
    Cruσ ≃ Bool × Bool × Bool × Bool × Option Bool × Option TokCru where
  toFun s := (s.clauseSat, s.allSat, s.wantPol, s.hasIdx, s.curBit, s.curTok)
  invFun p := ⟨p.1, p.2.1, p.2.2.1, p.2.2.2.1, p.2.2.2.2.1, p.2.2.2.2.2⟩
  left_inv s := by cases s; rfl
  right_inv _ := rfl

instance : Fintype Cruσ := Fintype.ofEquiv _ cruσEquiv.symm

def cruInit : Cruσ := ⟨false, true, false, false, none, none⟩

/-- Programa real `TM2.Stmt` de `FinTM2_VerificadorCru`. -/
def cruM : CruΛ → Turing.TM2.Stmt CruΓ CruΛ Cruσ
  | .loadW =>
      Turing.TM2.Stmt.pop .entrada (fun s o => { s with curTok := o })
        (Turing.TM2.Stmt.branch (fun s => decide (s.curTok = some .wBitF))
          (Turing.TM2.Stmt.push .witRev (fun _ => false) (Turing.TM2.Stmt.goto (fun _ => .loadW)))
          (Turing.TM2.Stmt.branch (fun s => decide (s.curTok = some .wBitT))
            (Turing.TM2.Stmt.push .witRev (fun _ => true) (Turing.TM2.Stmt.goto (fun _ => .loadW)))
            (Turing.TM2.Stmt.branch (fun s => decide (s.curTok = some .sep))
              (Turing.TM2.Stmt.goto (fun _ => .restore))
              (Turing.TM2.Stmt.load (fun s => { s with allSat := false })
                (Turing.TM2.Stmt.goto (fun _ => .emit))))))
  | .restore =>
      Turing.TM2.Stmt.pop .witRev (fun s o => { s with curBit := o })
        (Turing.TM2.Stmt.branch (fun s => s.curBit.isSome)
          (Turing.TM2.Stmt.push .wit (fun s => s.curBit.getD false)
            (Turing.TM2.Stmt.goto (fun _ => .restore)))
          (Turing.TM2.Stmt.goto (fun _ => .scan)))
  | .scan =>
      Turing.TM2.Stmt.pop .entrada (fun s o => { s with curTok := o })
        (Turing.TM2.Stmt.branch (fun s => decide (s.curTok = some .tick))
          (Turing.TM2.Stmt.push .idx (fun _ => ()) (Turing.TM2.Stmt.goto (fun _ => .scan)))
          (Turing.TM2.Stmt.branch (fun s => decide (s.curTok = some .litPos))
            (Turing.TM2.Stmt.load (fun s => { s with wantPol := true })
              (Turing.TM2.Stmt.goto (fun _ => .lookup)))
            (Turing.TM2.Stmt.branch (fun s => decide (s.curTok = some .litNeg))
              (Turing.TM2.Stmt.load (fun s => { s with wantPol := false })
                (Turing.TM2.Stmt.goto (fun _ => .lookup)))
              (Turing.TM2.Stmt.branch (fun s => decide (s.curTok = some .fimClaus))
                (Turing.TM2.Stmt.load
                  (fun s => { s with clauseSat := false, allSat := s.allSat && s.clauseSat })
                  (Turing.TM2.Stmt.goto (fun _ => .scan)))
                (Turing.TM2.Stmt.branch (fun s => decide (s.curTok = none))
                  (Turing.TM2.Stmt.goto (fun _ => .emit))
                  (Turing.TM2.Stmt.load (fun s => { s with allSat := false })
                    (Turing.TM2.Stmt.goto (fun _ => .emit))))))))
  | .lookup =>
      Turing.TM2.Stmt.pop .idx (fun s o => { s with hasIdx := o.isSome })
        (Turing.TM2.Stmt.branch (fun s => s.hasIdx)
          (Turing.TM2.Stmt.pop .wit (fun s o => { s with curBit := o })
            (Turing.TM2.Stmt.branch (fun s => s.curBit.isSome)
              (Turing.TM2.Stmt.push .witRev (fun s => s.curBit.getD false)
                (Turing.TM2.Stmt.goto (fun _ => .lookup)))
              (Turing.TM2.Stmt.goto (fun _ => .lookup))))
          (Turing.TM2.Stmt.pop .wit
            (fun s o => match o with
              | some b => { s with curBit := some b, clauseSat := s.clauseSat || (b == s.wantPol) }
              | none   => { s with curBit := none, allSat := false })
            (Turing.TM2.Stmt.branch (fun s => s.curBit.isSome)
              (Turing.TM2.Stmt.push .witRev (fun s => s.curBit.getD false)
                (Turing.TM2.Stmt.goto (fun _ => .restore)))
              (Turing.TM2.Stmt.goto (fun _ => .restore)))))
  | .emit =>
      Turing.TM2.Stmt.push .saida (fun s => s.allSat) Turing.TM2.Stmt.halt

/-- Instância real de `Turing.FinTM2` do Mathlib para o Verificador Cru `(w, φ)`. -/
@[reducible] def finTM2_VerificadorCru : Turing.FinTM2 where
  K := CruK
  k₀ := .entrada
  k₁ := .saida
  Γ := CruΓ
  Λ := CruΛ
  main := .loadW
  σ := Cruσ
  initialState := cruInit
  m := cruM
  Γk₀Fin := inferInstanceAs (Fintype TokCru)

/-!
## 2. Construtor de pilhas e lemas de atualização
-/

def cruStk (xs : List TokCru) (out w wr : List Bool) (u : List Unit) :
    ∀ k : CruK, List (CruΓ k)
  | .entrada => xs
  | .saida   => out
  | .wit     => w
  | .witRev  => wr
  | .idx     => u

private lemma update_cruStk_entrada (xs xs' : List TokCru) (out w wr : List Bool) (u : List Unit) :
    Function.update (cruStk xs out w wr u) .entrada xs' = cruStk xs' out w wr u := by
  funext k; cases k <;> rfl

private lemma update_cruStk_saida (xs : List TokCru) (out out' w wr : List Bool) (u : List Unit) :
    Function.update (cruStk xs out w wr u) .saida out' = cruStk xs out' w wr u := by
  funext k; cases k <;> rfl

private lemma update_cruStk_wit (xs : List TokCru) (out w w' wr : List Bool) (u : List Unit) :
    Function.update (cruStk xs out w wr u) .wit w' = cruStk xs out w' wr u := by
  funext k; cases k <;> rfl

private lemma update_cruStk_witRev (xs : List TokCru) (out w wr wr' : List Bool) (u : List Unit) :
    Function.update (cruStk xs out w wr u) .witRev wr' = cruStk xs out w wr' u := by
  funext k; cases k <;> rfl

private lemma update_cruStk_idx (xs : List TokCru) (out w wr : List Bool) (u u' : List Unit) :
    Function.update (cruStk xs out w wr u) .idx u' = cruStk xs out w wr u' := by
  funext k; cases k <;> rfl

private lemma initCfg_verificadorCru (xs : List TokCru) :
    initCfg finTM2_VerificadorCru xs = ⟨some .loadW, cruInit, cruStk xs [] [] [] []⟩ := by
  simp only [initCfg, finTM2_VerificadorCru]
  congr 1
  funext k
  cases k <;> rfl

/-!
## 3. Especificação funcional total sobre `List TokCru`
-/

/-- Atualização de `(clauseSat, allSat)` ao consultar `w[k]?` contra `pol`. -/
def evalLitUpdate (w : List Bool) (k : ℕ) (pol c a : Bool) : Bool × Bool :=
  match w[k]? with
  | some b => (c || (b == pol), a)
  | none   => (c, false)

/-- Especificação da fase `.scan`. -/
def cruScanSpec (w : List Bool) (idxLen : ℕ) (c a : Bool) : List TokCru → Bool
  | [] => a
  | .tick :: ts => cruScanSpec w (idxLen + 1) c a ts
  | .litPos :: ts =>
      let p := evalLitUpdate w idxLen true c a
      cruScanSpec w 0 p.1 p.2 ts
  | .litNeg :: ts =>
      let p := evalLitUpdate w idxLen false c a
      cruScanSpec w 0 p.1 p.2 ts
  | .fimClaus :: ts => cruScanSpec w idxLen false (a && c) ts
  | .wBitF :: _ => false
  | .wBitT :: _ => false
  | .sep :: _ => false

/-- Especificação da fase `.loadW`: acumula `w` até `.sep`, depois executa `cruScanSpec`. -/
def cruLoadSpec (wr : List Bool) : List TokCru → Bool
  | .wBitF :: ts => cruLoadSpec (false :: wr) ts
  | .wBitT :: ts => cruLoadSpec (true :: wr) ts
  | .sep :: ts => cruScanSpec wr.reverse 0 false true ts
  | _ => false

def cruSpec (xs : List TokCru) : List Bool := [cruLoadSpec [] xs]

/-!
## 4. Provas de execução e cota polinomial `O(L²)` (zero `sorry`)
-/

private lemma cru_emit_halts (xs : List TokCru) (w wr : List Bool) (u : List Unit) (s : Cruσ) :
    HaltsInSteps finTM2_VerificadorCru
      ⟨some .emit, s, cruStk xs [] w wr u⟩
      ⟨none, s, cruStk xs [s.allSat] w wr u⟩ 1 := by
  have h1 : Turing.TM2.step finTM2_VerificadorCru.m ⟨some .emit, s, cruStk xs [] w wr u⟩ =
      some ⟨none, s, cruStk xs [s.allSat] w wr u⟩ := by
    simp [finTM2_VerificadorCru, cruM, Turing.TM2.step, Turing.TM2.stepAux,
          cruStk, update_cruStk_saida] <;> rfl
  exact HaltsInSteps.step h1 (HaltsInSteps.halted _ rfl)

/-- Fase `.restore`: transfere `wr` sobre `w` em exatamente `wr.length + 1` passos, chegando a `.scan`. -/
lemma cru_restore_reaches_scan (wr w : List Bool) (xs : List TokCru) (u : List Unit) (s : Cruσ) :
    ∃ s_end : Cruσ,
      StepsN finTM2_VerificadorCru
        ⟨some .restore, s, cruStk xs [] w wr u⟩
        ⟨some .scan, s_end, cruStk xs [] (wr.reverseAux w) [] u⟩
        (wr.length + 1) ∧
      s_end.clauseSat = s.clauseSat ∧
      s_end.allSat = s.allSat := by
  induction wr generalizing w s with
  | nil =>
    let s1 : Cruσ := { s with curBit := none }
    have h1 : Turing.TM2.step finTM2_VerificadorCru.m ⟨some .restore, s, cruStk xs [] w [] u⟩ =
        some ⟨some .scan, s1, cruStk xs [] w [] u⟩ := by
      simp [finTM2_VerificadorCru, cruM, Turing.TM2.step, Turing.TM2.stepAux,
            cruStk, update_cruStk_witRev, s1] <;> rfl
    exact ⟨s1, StepsN.step h1 (StepsN.refl _), rfl, rfl⟩
  | cons b wr' ih =>
    let s1 : Cruσ := { s with curBit := some b }
    have h1 : Turing.TM2.step finTM2_VerificadorCru.m
        ⟨some .restore, s, cruStk xs [] w (b :: wr') u⟩ =
        some ⟨some .restore, s1, cruStk xs [] (b :: w) wr' u⟩ := by
      simp [finTM2_VerificadorCru, cruM, Turing.TM2.step, Turing.TM2.stepAux,
            cruStk, update_cruStk_witRev, update_cruStk_wit, s1] <;> rfl
    rcases ih (b :: w) s1 with ⟨s_end, hrest, hc, ha⟩
    refine ⟨s_end, ?_, hc, ha⟩
    simpa [List.length_cons, List.reverseAux] using StepsN.step h1 hrest

/-- Fase `.lookup`: consome `u` em exatamente `u.length + 1` passos, avalia `w[u.length]?` e preserva `wr.reverseAux w`. -/
lemma cru_lookup_reaches_restore (u : List Unit) (w wr : List Bool) (xs : List TokCru) (s : Cruσ) :
    ∃ s_end w_end wr_end,
      StepsN finTM2_VerificadorCru
        ⟨some .lookup, s, cruStk xs [] w wr u⟩
        ⟨some .restore, s_end, cruStk xs [] w_end wr_end []⟩
        (u.length + 1) ∧
      wr_end.reverseAux w_end = wr.reverseAux w ∧
      wr_end.length ≤ wr.length + w.length ∧
      (s_end.clauseSat, s_end.allSat) = evalLitUpdate w u.length s.wantPol s.clauseSat s.allSat := by
  induction u generalizing w wr s with
  | nil =>
    cases w with
    | nil =>
      let s1 : Cruσ := { s with hasIdx := false, curBit := none, allSat := false }
      have h1 : Turing.TM2.step finTM2_VerificadorCru.m ⟨some .lookup, s, cruStk xs [] [] wr []⟩ =
          some ⟨some .restore, s1, cruStk xs [] [] wr []⟩ := by
        simp [finTM2_VerificadorCru, cruM, Turing.TM2.step, Turing.TM2.stepAux,
              cruStk, update_cruStk_idx, update_cruStk_wit, s1] <;> rfl
      exact ⟨s1, [], wr, StepsN.step h1 (StepsN.refl _), rfl, by simp, by simp [evalLitUpdate, s1]⟩
    | cons b w' =>
      let s1 : Cruσ :=
        { s with hasIdx := false, curBit := some b, clauseSat := s.clauseSat || (b == s.wantPol) }
      have h1 : Turing.TM2.step finTM2_VerificadorCru.m
          ⟨some .lookup, s, cruStk xs [] (b :: w') wr []⟩ =
          some ⟨some .restore, s1, cruStk xs [] w' (b :: wr) []⟩ := by
        simp [finTM2_VerificadorCru, cruM, Turing.TM2.step, Turing.TM2.stepAux,
              cruStk, update_cruStk_idx, update_cruStk_wit, update_cruStk_witRev, s1] <;> rfl
      exact ⟨s1, w', b :: wr, StepsN.step h1 (StepsN.refl _), rfl,
        by simp [List.length_cons] <;> omega, by simp [evalLitUpdate, s1]⟩
  | cons _ u' ih =>
    cases w with
    | nil =>
      let s1 : Cruσ := { s with hasIdx := true, curBit := none }
      have h1 : Turing.TM2.step finTM2_VerificadorCru.m
          ⟨some .lookup, s, cruStk xs [] [] wr (() :: u')⟩ =
          some ⟨some .lookup, s1, cruStk xs [] [] wr u'⟩ := by
        simp [finTM2_VerificadorCru, cruM, Turing.TM2.step, Turing.TM2.stepAux,
              cruStk, update_cruStk_idx, update_cruStk_wit, s1] <;> rfl
      rcases ih [] wr s1 with ⟨s_end, w_end, wr_end, hrest, hrev, hlen, heval⟩
      refine ⟨s_end, w_end, wr_end, ?_, hrev, hlen, ?_⟩
      · simpa [List.length_cons] using StepsN.step h1 hrest
      · simpa [evalLitUpdate, s1] using heval
    | cons b w' =>
      let s1 : Cruσ := { s with hasIdx := true, curBit := some b }
      have h1 : Turing.TM2.step finTM2_VerificadorCru.m
          ⟨some .lookup, s, cruStk xs [] (b :: w') wr (() :: u')⟩ =
          some ⟨some .lookup, s1, cruStk xs [] w' (b :: wr) u'⟩ := by
        simp [finTM2_VerificadorCru, cruM, Turing.TM2.step, Turing.TM2.stepAux,
              cruStk, update_cruStk_idx, update_cruStk_wit, update_cruStk_witRev, s1] <;> rfl
      rcases ih w' (b :: wr) s1 with ⟨s_end, w_end, wr_end, hrest, hrev, hlen, heval⟩
      refine ⟨s_end, w_end, wr_end, ?_, ?_, ?_, ?_⟩
      · simpa [List.length_cons] using StepsN.step h1 hrest
      · simpa [List.reverseAux] using hrev
      · simp only [List.length_cons] at hlen ⊢
        omega
      · simpa [evalLitUpdate, List.length_cons, s1] using heval

/-- Fase `.scan`: avalia toda a fórmula e para em `1 ≤ n ≤ u.length + xs.length * (w.length + 3) + 2`. -/
lemma cru_scan_halts (xs : List TokCru) (w : List Bool) (u : List Unit) (s : Cruσ) :
    ∃ n c_end,
      HaltsInSteps finTM2_VerificadorCru ⟨some .scan, s, cruStk xs [] w [] u⟩ c_end n ∧
      c_end.stk .saida = [cruScanSpec w u.length s.clauseSat s.allSat xs] ∧
      1 ≤ n ∧
      n ≤ u.length + xs.length * (w.length + 3) + 2 := by
  induction xs generalizing u s with
  | nil =>
    let s1 : Cruσ := { s with curTok := none }
    have h1 : Turing.TM2.step finTM2_VerificadorCru.m ⟨some .scan, s, cruStk [] [] w [] u⟩ =
        some ⟨some .emit, s1, cruStk [] [] w [] u⟩ := by
      simp [finTM2_VerificadorCru, cruM, Turing.TM2.step, Turing.TM2.stepAux,
            cruStk, update_cruStk_entrada, s1] <;> rfl
    exact ⟨2, ⟨none, s1, cruStk [] [s1.allSat] w [] u⟩,
      HaltsInSteps.step h1 (cru_emit_halts [] w [] u s1),
      by simp [cruStk, cruScanSpec, s1], by omega, by omega⟩
  | cons t ts ih =>
    have hmul : (ts.length + 1) * (w.length + 3) = ts.length * (w.length + 3) + (w.length + 3) :=
      Nat.succ_mul _ _
    cases t with
    | tick =>
      let s1 : Cruσ := { s with curTok := some .tick }
      have h1 : Turing.TM2.step finTM2_VerificadorCru.m
          ⟨some .scan, s, cruStk (.tick :: ts) [] w [] u⟩ =
          some ⟨some .scan, s1, cruStk ts [] w [] (() :: u)⟩ := by
        simp [finTM2_VerificadorCru, cruM, Turing.TM2.step, Turing.TM2.stepAux,
              cruStk, update_cruStk_entrada, update_cruStk_idx, s1] <;> rfl
      rcases ih (() :: u) s1 with ⟨n, c_end, hrest, hout, _, hle⟩
      refine ⟨n + 1, c_end, HaltsInSteps.step h1 hrest, ?_, by omega, ?_⟩
      · simpa [cruScanSpec, List.length_cons, s1] using hout
      · simp only [List.length_cons] at hle ⊢
        omega
    | litPos =>
      let s1 : Cruσ := { s with curTok := some .litPos, wantPol := true }
      have h1 : Turing.TM2.step finTM2_VerificadorCru.m
          ⟨some .scan, s, cruStk (.litPos :: ts) [] w [] u⟩ =
          some ⟨some .lookup, s1, cruStk ts [] w [] u⟩ := by
        simp [finTM2_VerificadorCru, cruM, Turing.TM2.step, Turing.TM2.stepAux,
              cruStk, update_cruStk_entrada, s1] <;> rfl
      rcases cru_lookup_reaches_restore u w [] ts s1 with
        ⟨s2, w2, wr2, hlook, hrev, hlen, heval⟩
      rcases cru_restore_reaches_scan wr2 w2 ts [] s2 with
        ⟨s3, hrest_w, hc3, ha3⟩
      have hw_eq : wr2.reverseAux w2 = w := by simpa [List.reverseAux] using hrev
      rw [hw_eq] at hrest_w
      rcases ih [] s3 with ⟨n, c_end, hscan, hout, _, hle⟩
      have htotal : HaltsInSteps finTM2_VerificadorCru
          ⟨some .scan, s, cruStk (.litPos :: ts) [] w [] u⟩ c_end
          (((u.length + 1) + (wr2.length + 1) + n) + 1) := by
        have hcomp := (hlook.trans hrest_w).trans_halts hscan
        exact HaltsInSteps.step h1 hcomp
      refine ⟨((u.length + 1) + (wr2.length + 1) + n) + 1, c_end, htotal, ?_, by omega, ?_⟩
      · have hpair : (s3.clauseSat, s3.allSat) = evalLitUpdate w u.length true s.clauseSat s.allSat := by
          rw [hc3, ha3]; simpa [s1] using heval
        have hc3' : s3.clauseSat = (evalLitUpdate w u.length true s.clauseSat s.allSat).1 :=
          congrArg Prod.fst hpair
        have ha3' : s3.allSat = (evalLitUpdate w u.length true s.clauseSat s.allSat).2 :=
          congrArg Prod.snd hpair
        simpa [cruScanSpec, hc3', ha3'] using hout
      · simp only [List.length_nil, Nat.zero_add, List.length_cons] at hlen hle ⊢
        omega
    | litNeg =>
      let s1 : Cruσ := { s with curTok := some .litNeg, wantPol := false }
      have h1 : Turing.TM2.step finTM2_VerificadorCru.m
          ⟨some .scan, s, cruStk (.litNeg :: ts) [] w [] u⟩ =
          some ⟨some .lookup, s1, cruStk ts [] w [] u⟩ := by
        simp [finTM2_VerificadorCru, cruM, Turing.TM2.step, Turing.TM2.stepAux,
              cruStk, update_cruStk_entrada, s1] <;> rfl
      rcases cru_lookup_reaches_restore u w [] ts s1 with
        ⟨s2, w2, wr2, hlook, hrev, hlen, heval⟩
      rcases cru_restore_reaches_scan wr2 w2 ts [] s2 with
        ⟨s3, hrest_w, hc3, ha3⟩
      have hw_eq : wr2.reverseAux w2 = w := by simpa [List.reverseAux] using hrev
      rw [hw_eq] at hrest_w
      rcases ih [] s3 with ⟨n, c_end, hscan, hout, _, hle⟩
      have htotal : HaltsInSteps finTM2_VerificadorCru
          ⟨some .scan, s, cruStk (.litNeg :: ts) [] w [] u⟩ c_end
          (((u.length + 1) + (wr2.length + 1) + n) + 1) := by
        have hcomp := (hlook.trans hrest_w).trans_halts hscan
        exact HaltsInSteps.step h1 hcomp
      refine ⟨((u.length + 1) + (wr2.length + 1) + n) + 1, c_end, htotal, ?_, by omega, ?_⟩
      · have hpair : (s3.clauseSat, s3.allSat) = evalLitUpdate w u.length false s.clauseSat s.allSat := by
          rw [hc3, ha3]; simpa [s1] using heval
        have hc3' : s3.clauseSat = (evalLitUpdate w u.length false s.clauseSat s.allSat).1 :=
          congrArg Prod.fst hpair
        have ha3' : s3.allSat = (evalLitUpdate w u.length false s.clauseSat s.allSat).2 :=
          congrArg Prod.snd hpair
        simpa [cruScanSpec, hc3', ha3'] using hout
      · simp only [List.length_nil, Nat.zero_add, List.length_cons] at hlen hle ⊢
        omega
    | fimClaus =>
      let s1 : Cruσ :=
        { s with curTok := some .fimClaus, clauseSat := false, allSat := s.allSat && s.clauseSat }
      have h1 : Turing.TM2.step finTM2_VerificadorCru.m
          ⟨some .scan, s, cruStk (.fimClaus :: ts) [] w [] u⟩ =
          some ⟨some .scan, s1, cruStk ts [] w [] u⟩ := by
        simp [finTM2_VerificadorCru, cruM, Turing.TM2.step, Turing.TM2.stepAux,
              cruStk, update_cruStk_entrada, s1] <;> rfl
      rcases ih u s1 with ⟨n, c_end, hrest, hout, _, hle⟩
      refine ⟨n + 1, c_end, HaltsInSteps.step h1 hrest, ?_, by omega, ?_⟩
      · simpa [cruScanSpec, s1] using hout
      · simp only [List.length_cons]
        omega
    | wBitF =>
      let s1 : Cruσ := { s with curTok := some .wBitF, allSat := false }
      have h1 : Turing.TM2.step finTM2_VerificadorCru.m
          ⟨some .scan, s, cruStk (.wBitF :: ts) [] w [] u⟩ =
          some ⟨some .emit, s1, cruStk ts [] w [] u⟩ := by
        simp [finTM2_VerificadorCru, cruM, Turing.TM2.step, Turing.TM2.stepAux,
              cruStk, update_cruStk_entrada, s1] <;> rfl
      exact ⟨2, ⟨none, s1, cruStk ts [false] w [] u⟩,
        HaltsInSteps.step h1 (cru_emit_halts ts w [] u s1),
        by simp [cruStk, cruScanSpec], by omega, by simp [List.length_cons] <;> omega⟩
    | wBitT =>
      let s1 : Cruσ := { s with curTok := some .wBitT, allSat := false }
      have h1 : Turing.TM2.step finTM2_VerificadorCru.m
          ⟨some .scan, s, cruStk (.wBitT :: ts) [] w [] u⟩ =
          some ⟨some .emit, s1, cruStk ts [] w [] u⟩ := by
        simp [finTM2_VerificadorCru, cruM, Turing.TM2.step, Turing.TM2.stepAux,
              cruStk, update_cruStk_entrada, s1] <;> rfl
      exact ⟨2, ⟨none, s1, cruStk ts [false] w [] u⟩,
        HaltsInSteps.step h1 (cru_emit_halts ts w [] u s1),
        by simp [cruStk, cruScanSpec], by omega, by simp [List.length_cons] <;> omega⟩
    | sep =>
      let s1 : Cruσ := { s with curTok := some .sep, allSat := false }
      have h1 : Turing.TM2.step finTM2_VerificadorCru.m
          ⟨some .scan, s, cruStk (.sep :: ts) [] w [] u⟩ =
          some ⟨some .emit, s1, cruStk ts [] w [] u⟩ := by
        simp [finTM2_VerificadorCru, cruM, Turing.TM2.step, Turing.TM2.stepAux,
              cruStk, update_cruStk_entrada, s1] <;> rfl
      exact ⟨2, ⟨none, s1, cruStk ts [false] w [] u⟩,
        HaltsInSteps.step h1 (cru_emit_halts ts w [] u s1),
        by simp [cruStk, cruScanSpec], by omega, by simp [List.length_cons] <;> omega⟩

/-- Fase `.loadW` + `.restore` + `.scan`: execução integral em `O(L²)`. -/
lemma cru_loadW_halts (xs : List TokCru) (wr : List Bool) (s : Cruσ)
    (hc : s.clauseSat = false) (ha : s.allSat = true) :
    ∃ n c_end,
      HaltsInSteps finTM2_VerificadorCru ⟨some .loadW, s, cruStk xs [] [] wr []⟩ c_end n ∧
      c_end.stk .saida = [cruLoadSpec wr xs] ∧
      1 ≤ n ∧
      n ≤ xs.length * (xs.length + wr.length + 4) + wr.length + 4 := by
  induction xs generalizing wr s with
  | nil =>
    let s1 : Cruσ := { s with curTok := none, allSat := false }
    have h1 : Turing.TM2.step finTM2_VerificadorCru.m ⟨some .loadW, s, cruStk [] [] [] wr []⟩ =
        some ⟨some .emit, s1, cruStk [] [] [] wr []⟩ := by
      simp [finTM2_VerificadorCru, cruM, Turing.TM2.step, Turing.TM2.stepAux,
            cruStk, update_cruStk_entrada, s1] <;> rfl
    exact ⟨2, ⟨none, s1, cruStk [] [false] [] wr []⟩,
      HaltsInSteps.step h1 (cru_emit_halts [] [] wr [] s1),
      by simp [cruStk, cruLoadSpec], by omega, by omega⟩
  | cons t ts ih =>
    cases t with
    | wBitF =>
      let s1 : Cruσ := { s with curTok := some .wBitF }
      have h1 : Turing.TM2.step finTM2_VerificadorCru.m
          ⟨some .loadW, s, cruStk (.wBitF :: ts) [] [] wr []⟩ =
          some ⟨some .loadW, s1, cruStk ts [] [] (false :: wr) []⟩ := by
        simp [finTM2_VerificadorCru, cruM, Turing.TM2.step, Turing.TM2.stepAux,
              cruStk, update_cruStk_entrada, update_cruStk_witRev, s1] <;> rfl
      rcases ih (false :: wr) s1 hc ha with ⟨n, c_end, hrest, hout, _, hle⟩
      refine ⟨n + 1, c_end, HaltsInSteps.step h1 hrest, ?_, by omega, ?_⟩
      · simpa [cruLoadSpec] using hout
      · simp only [List.length_cons] at hle ⊢
        have hsum : ts.length + (wr.length + 1) + 4 = (ts.length + 1) + wr.length + 4 := by omega
        rw [hsum] at hle
        have hmul : (ts.length + 1) * ((ts.length + 1) + wr.length + 4) =
            ts.length * ((ts.length + 1) + wr.length + 4) + ((ts.length + 1) + wr.length + 4) :=
          Nat.succ_mul _ _
        omega
    | wBitT =>
      let s1 : Cruσ := { s with curTok := some .wBitT }
      have h1 : Turing.TM2.step finTM2_VerificadorCru.m
          ⟨some .loadW, s, cruStk (.wBitT :: ts) [] [] wr []⟩ =
          some ⟨some .loadW, s1, cruStk ts [] [] (true :: wr) []⟩ := by
        simp [finTM2_VerificadorCru, cruM, Turing.TM2.step, Turing.TM2.stepAux,
              cruStk, update_cruStk_entrada, update_cruStk_witRev, s1] <;> rfl
      rcases ih (true :: wr) s1 hc ha with ⟨n, c_end, hrest, hout, _, hle⟩
      refine ⟨n + 1, c_end, HaltsInSteps.step h1 hrest, ?_, by omega, ?_⟩
      · simpa [cruLoadSpec] using hout
      · simp only [List.length_cons] at hle ⊢
        have hsum : ts.length + (wr.length + 1) + 4 = (ts.length + 1) + wr.length + 4 := by omega
        rw [hsum] at hle
        have hmul : (ts.length + 1) * ((ts.length + 1) + wr.length + 4) =
            ts.length * ((ts.length + 1) + wr.length + 4) + ((ts.length + 1) + wr.length + 4) :=
          Nat.succ_mul _ _
        omega
    | sep =>
      let s1 : Cruσ := { s with curTok := some .sep }
      have h1 : Turing.TM2.step finTM2_VerificadorCru.m
          ⟨some .loadW, s, cruStk (.sep :: ts) [] [] wr []⟩ =
          some ⟨some .restore, s1, cruStk ts [] [] wr []⟩ := by
        simp [finTM2_VerificadorCru, cruM, Turing.TM2.step, Turing.TM2.stepAux,
              cruStk, update_cruStk_entrada, s1] <;> rfl
      rcases cru_restore_reaches_scan wr [] ts [] s1 with ⟨s2, hrev, hc2, ha2⟩
      have hrev_eq : wr.reverseAux [] = wr.reverse := rfl
      rw [hrev_eq] at hrev
      rcases cru_scan_halts ts wr.reverse [] s2 with ⟨n, c_end, hscan, hout, _, hle⟩
      refine ⟨(wr.length + 1 + n) + 1, c_end,
              HaltsInSteps.step h1 (hrev.trans_halts hscan), ?_, by omega, ?_⟩
      · have hc2' : s2.clauseSat = false := hc2.trans hc
        have ha2' : s2.allSat = true := ha2.trans ha
        simpa [cruLoadSpec, hc2', ha2'] using hout
      · simp only [List.length_nil, Nat.zero_add, List.length_reverse, List.length_cons] at hle ⊢
        have hprod : ts.length * (wr.length + 3) ≤
            (ts.length + 1) * ((ts.length + 1) + wr.length + 4) :=
          Nat.mul_le_mul (by omega) (by omega)
        omega
    | tick =>
      let s1 : Cruσ := { s with curTok := some .tick, allSat := false }
      have h1 : Turing.TM2.step finTM2_VerificadorCru.m
          ⟨some .loadW, s, cruStk (.tick :: ts) [] [] wr []⟩ =
          some ⟨some .emit, s1, cruStk ts [] [] wr []⟩ := by
        simp [finTM2_VerificadorCru, cruM, Turing.TM2.step, Turing.TM2.stepAux,
              cruStk, update_cruStk_entrada, s1] <;> rfl
      exact ⟨2, ⟨none, s1, cruStk ts [false] [] wr []⟩,
        HaltsInSteps.step h1 (cru_emit_halts ts [] wr [] s1),
        by simp [cruStk, cruLoadSpec], by omega, by omega⟩
    | litPos =>
      let s1 : Cruσ := { s with curTok := some .litPos, allSat := false }
      have h1 : Turing.TM2.step finTM2_VerificadorCru.m
          ⟨some .loadW, s, cruStk (.litPos :: ts) [] [] wr []⟩ =
          some ⟨some .emit, s1, cruStk ts [] [] wr []⟩ := by
        simp [finTM2_VerificadorCru, cruM, Turing.TM2.step, Turing.TM2.stepAux,
              cruStk, update_cruStk_entrada, s1] <;> rfl
      exact ⟨2, ⟨none, s1, cruStk ts [false] [] wr []⟩,
        HaltsInSteps.step h1 (cru_emit_halts ts [] wr [] s1),
        by simp [cruStk, cruLoadSpec], by omega, by omega⟩
    | litNeg =>
      let s1 : Cruσ := { s with curTok := some .litNeg, allSat := false }
      have h1 : Turing.TM2.step finTM2_VerificadorCru.m
          ⟨some .loadW, s, cruStk (.litNeg :: ts) [] [] wr []⟩ =
          some ⟨some .emit, s1, cruStk ts [] [] wr []⟩ := by
        simp [finTM2_VerificadorCru, cruM, Turing.TM2.step, Turing.TM2.stepAux,
              cruStk, update_cruStk_entrada, s1] <;> rfl
      exact ⟨2, ⟨none, s1, cruStk ts [false] [] wr []⟩,
        HaltsInSteps.step h1 (cru_emit_halts ts [] wr [] s1),
        by simp [cruStk, cruLoadSpec], by omega, by omega⟩
    | fimClaus =>
      let s1 : Cruσ := { s with curTok := some .fimClaus, allSat := false }
      have h1 : Turing.TM2.step finTM2_VerificadorCru.m
          ⟨some .loadW, s, cruStk (.fimClaus :: ts) [] [] wr []⟩ =
          some ⟨some .emit, s1, cruStk ts [] [] wr []⟩ := by
        simp [finTM2_VerificadorCru, cruM, Turing.TM2.step, Turing.TM2.stepAux,
              cruStk, update_cruStk_entrada, s1] <;> rfl
      exact ⟨2, ⟨none, s1, cruStk ts [false] [] wr []⟩,
        HaltsInSteps.step h1 (cru_emit_halts ts [] wr [] s1),
        by simp [cruStk, cruLoadSpec], by omega, by omega⟩

/-- Polinômio de tempo de `FinTM2_VerificadorCru`: `p(X) = X² + 4X + 4` (nunca 0). -/
noncomputable def cruPoly : Polynomial ℕ :=
  Polynomial.X ^ 2 + Polynomial.C 4 * Polynomial.X + Polynomial.C 4

/-- Teorema do Degrau 2: `finTM2_VerificadorCru` decide `(w, φ)` cru em `1 ≤ n ≤ L² + 4L + 4`. -/
theorem finTM2_VerificadorCru_polyOutputs :
    PolyOutputs finTM2_VerificadorCru cruSpec cruPoly := by
  intro xs
  rcases cru_loadW_halts xs [] cruInit rfl rfl with ⟨n, c_end, hhalts, hout, hpos, hle⟩
  refine ⟨n, c_end, ?_, hout, hpos, ?_⟩
  · rw [initCfg_verificadorCru]; exact hhalts
  · simp only [cruPoly, Polynomial.eval_add, Polynomial.eval_pow, Polynomial.eval_mul,
               Polynomial.eval_C, Polynomial.eval_X, List.length_nil, Nat.add_zero] at hle ⊢
    have hsq : xs.length * (xs.length + 4) = xs.length ^ 2 + 4 * xs.length := by
      rw [Nat.mul_add, sq, Nat.mul_comm xs.length 4]
    omega

/-!
## 5. Correção semântica sobre `(w, φ)` cru e teoremas de consistência de `w`
-/

abbrev RawLit := ℕ × Bool
abbrev RawClause := List RawLit
abbrev RawCNF := List RawClause

def evalRawLit (w : List Bool) (lit : RawLit) : Bool :=
  match w[lit.1]? with
  | some b => b == lit.2
  | none   => false

def allVarsInBounds (w : List Bool) (φ : RawCNF) : Bool :=
  φ.all (fun cl => cl.all (fun lit => decide (lit.1 < w.length)))

def evalRawCNF (w : List Bool) (φ : RawCNF) : Bool :=
  allVarsInBounds w φ && φ.all (fun cl => cl.any (evalRawLit w))

def encodeRawLit (lit : RawLit) : List TokCru :=
  List.replicate lit.1 .tick ++ [if lit.2 then .litPos else .litNeg]

def encodeRawClause (cl : RawClause) : List TokCru :=
  cl.flatMap encodeRawLit ++ [.fimClaus]

def encodeRawCNF (φ : RawCNF) : List TokCru :=
  φ.flatMap encodeRawClause

def encodeRawInput (w : List Bool) (φ : RawCNF) : List TokCru :=
  w.map TokCru.ofBool ++ [.sep] ++ encodeRawCNF φ

private lemma getElem?_isSome_iff_lt (w : List Bool) (k : ℕ) :
    (w[k]?).isSome = decide (k < w.length) := by
  induction w generalizing k with
  | nil => simp
  | cons b bs ih =>
    cases k with
    | zero => simp
    | succ k' => simpa using ih k'

private lemma cruLoadSpec_wBits (w wr : List Bool) (rest : List TokCru) :
    cruLoadSpec wr (w.map TokCru.ofBool ++ rest) = cruLoadSpec (w.reverseAux wr) rest := by
  induction w generalizing wr with
  | nil => rfl
  | cons b bs ih =>
    have h := ih (b :: wr)
    cases b <;> simpa [TokCru.ofBool, cruLoadSpec, List.reverseAux] using h

private lemma cruScanSpec_ticks (w : List Bool) (k idxLen : ℕ) (c a : Bool) (rest : List TokCru) :
    cruScanSpec w idxLen c a (List.replicate k .tick ++ rest) =
      cruScanSpec w (idxLen + k) c a rest := by
  induction k generalizing idxLen with
  | zero => simp
  | succ k ih =>
    simp only [List.replicate_succ, List.cons_append, cruScanSpec]
    rw [ih (idxLen + 1)]
    congr 1; omega

private lemma cruScanSpec_lit (w : List Bool) (lit : RawLit) (c a : Bool) (rest : List TokCru) :
    cruScanSpec w 0 c a (encodeRawLit lit ++ rest) =
      cruScanSpec w 0 (c || evalRawLit w lit) (a && decide (lit.1 < w.length)) rest := by
  rcases lit with ⟨k, pol⟩
  have e : encodeRawLit (k, pol) ++ rest =
      List.replicate k TokCru.tick ++ ((if pol then TokCru.litPos else TokCru.litNeg) :: rest) := by
    simp [encodeRawLit]
  have key : ∀ p : Bool,
      cruScanSpec w k c a ((if p then TokCru.litPos else TokCru.litNeg) :: rest) =
        cruScanSpec w 0 (evalLitUpdate w k p c a).1 (evalLitUpdate w k p c a).2 rest := by
    intro p; cases p <;> rfl
  rw [e, cruScanSpec_ticks, Nat.zero_add, key]
  have hlt := getElem?_isSome_iff_lt w k
  cases h : w[k]? with
  | none =>
    have h1 : evalLitUpdate w k pol c a = (c, false) := by simp [evalLitUpdate, h]
    have h2 : evalRawLit w (k, pol) = false := by simp [evalRawLit, h]
    have h3 : decide (k < w.length) = false := by rw [← hlt, h] <;> rfl
    rw [h1, h2, h3]; simp
  | some b =>
    have h1 : evalLitUpdate w k pol c a = (c || (b == pol), a) := by simp [evalLitUpdate, h]
    have h2 : evalRawLit w (k, pol) = (b == pol) := by simp [evalRawLit, h]
    have h3 : decide (k < w.length) = true := by rw [← hlt, h] <;> rfl
    rw [h1, h2, h3]; simp

private lemma cruScanSpec_clause_lits (w : List Bool) (cl : RawClause)
    (c a : Bool) (rest : List TokCru) :
    cruScanSpec w 0 c a (cl.flatMap encodeRawLit ++ rest) =
      cruScanSpec w 0 (c || cl.any (evalRawLit w))
        (a && cl.all (fun lit => decide (lit.1 < w.length))) rest := by
  induction cl generalizing c a with
  | nil => simp
  | cons lit lits ih =>
    simp only [List.flatMap_cons, List.append_assoc, cruScanSpec_lit]
    rw [ih]
    simp [Bool.or_assoc, Bool.and_assoc]

private lemma cruScanSpec_clause (w : List Bool) (cl : RawClause)
    (a : Bool) (rest : List TokCru) :
    cruScanSpec w 0 false a (encodeRawClause cl ++ rest) =
      cruScanSpec w 0 false
        (a && cl.all (fun lit => decide (lit.1 < w.length)) && cl.any (evalRawLit w)) rest := by
  simp only [encodeRawClause, List.append_assoc, cruScanSpec_clause_lits,
             List.cons_append, List.nil_append, cruScanSpec, Bool.false_or]

private lemma cruScanSpec_cnf (w : List Bool) (φ : RawCNF) (a : Bool) :
    cruScanSpec w 0 false a (encodeRawCNF φ) =
      (a && allVarsInBounds w φ && φ.all (fun cl => cl.any (evalRawLit w))) := by
  induction φ generalizing a with
  | nil => simp [encodeRawCNF, cruScanSpec, allVarsInBounds]
  | cons cl cls ih =>
    have e : encodeRawCNF (cl :: cls) = encodeRawClause cl ++ encodeRawCNF cls := by
      simp [encodeRawCNF]
    rw [e, cruScanSpec_clause, ih]
    simp only [allVarsInBounds, List.all_cons]
    generalize cl.all (fun lit => decide (lit.1 < w.length)) = b1
    generalize cl.any (evalRawLit w) = b2
    generalize cls.all (fun c => c.all (fun lit => decide (lit.1 < w.length))) = b3
    generalize cls.all (fun c => c.any (evalRawLit w)) = b4
    cases a <;> cases b1 <;> cases b2 <;> cases b3 <;> cases b4 <;> rfl

/-- Correção semântica completa: a saída de `finTM2_VerificadorCru` em `(w, φ)` cru é `[evalRawCNF w φ]`. -/
theorem cruSpec_encodeRawInput (w : List Bool) (φ : RawCNF) :
    cruSpec (encodeRawInput w φ) = [evalRawCNF w φ] := by
  unfold cruSpec encodeRawInput
  rw [List.append_assoc, cruLoadSpec_wBits]
  simp only [List.cons_append, List.nil_append, cruLoadSpec]
  have hrev : (w.reverseAux []).reverse = w := by
    change w.reverse.reverse = w
    exact List.reverse_reverse w
  rw [hrev, cruScanSpec_cnf]
  simp [evalRawCNF]

/-- Consistência estrutural da testemunha: nenhuma testemunha `w` satisfaz simultaneamente `x_i` e `¬x_i`. -/
theorem verificadorCru_rejeita_contradicao_variavel (w : List Bool) (i : ℕ) :
    cruSpec (encodeRawInput w [[(i, true)], [(i, false)]]) = [false] := by
  rw [cruSpec_encodeRawInput]
  simp only [evalRawCNF, allVarsInBounds, List.all_cons, List.all_nil, List.any_cons,
             List.any_nil, evalRawLit, Bool.or_false, Bool.and_true]
  cases w[i]? with
  | none => simp
  | some b => cases b <;> simp

/-- Consistência de domínio: se qualquer cláusula referencia `i ≥ w.length`, o verificador rejeita. -/
theorem verificadorCru_rejeita_indice_fora_do_dominio (w : List Bool) (φ : RawCNF)
    (cl : RawClause) (hcl : cl ∈ φ) (lit : RawLit) (hlit : lit ∈ cl) (hoob : w.length ≤ lit.1) :
    cruSpec (encodeRawInput w φ) = [false] := by
  rw [cruSpec_encodeRawInput]
  have hfalse : allVarsInBounds w φ = false := by
    rw [Bool.eq_false_iff]
    intro htrue
    unfold allVarsInBounds at htrue
    rw [List.all_eq_true] at htrue
    have hcl_true := htrue cl hcl
    rw [List.all_eq_true] at hcl_true
    have hlit_true := hcl_true lit hlit
    simp at hlit_true
    omega
  simp [evalRawCNF, hfalse]

end TGLExt

