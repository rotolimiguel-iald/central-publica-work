import TGLExt.FinTM2Base

namespace TGLExt

/-- Pilhas de `FinTM2_Verificador`. -/
inductive VerifK : Type
  | entrada
  | saida
  deriving DecidableEq

instance : Fintype VerifK :=
  ⟨⟨[.entrada, .saida], by decide⟩, by intro x; cases x <;> decide⟩

/-- Alfabeto da fita de entrada: literais pareados à testemunha `w` + fim de cláusula. -/
inductive TokVerif : Type
  | litTrue
  | litFalse
  | fimClaus
  deriving DecidableEq

instance : Fintype TokVerif :=
  ⟨⟨[.litTrue, .litFalse, .fimClaus], by decide⟩, by intro x; cases x <;> decide⟩

/-- Alfabeto por pilha. -/
def VerifΓ : VerifK → Type
  | .entrada => TokVerif
  | .saida   => Bool

/-- Rótulos de controle da máquina. -/
inductive VerifΛ : Type
  | scan
  | emit
  deriving DecidableEq

instance : Fintype VerifΛ :=
  ⟨⟨[.scan, .emit], by decide⟩, by intro x; cases x <;> decide⟩

/-- Estado interno finito do verificador. -/
structure Verifσ : Type where
  clauseSat : Bool
  allSat    : Bool
  eof       : Bool
  deriving DecidableEq

def verifσEquiv : Verifσ ≃ Bool × Bool × Bool where
  toFun s := (s.clauseSat, s.allSat, s.eof)
  invFun p := ⟨p.1, p.2.1, p.2.2⟩
  left_inv s := by cases s; rfl
  right_inv _ := rfl

instance : Fintype Verifσ := Fintype.ofEquiv _ verifσEquiv.symm

def verifInit : Verifσ := ⟨false, true, false⟩

def verifUpdate (s : Verifσ) : Option TokVerif → Verifσ
  | some .litTrue  => { s with clauseSat := true }
  | some .litFalse => s
  | some .fimClaus => { clauseSat := false, allSat := s.allSat && s.clauseSat, eof := false }
  | none           => { s with eof := true }

/-- Programa real `TM2.Stmt` de `FinTM2_Verificador`. -/
def verifM : VerifΛ → Turing.TM2.Stmt VerifΓ VerifΛ Verifσ
  | .scan =>
      Turing.TM2.Stmt.pop .entrada verifUpdate
        (Turing.TM2.Stmt.branch (fun s => s.eof)
          (Turing.TM2.Stmt.goto (fun _ => .emit))
          (Turing.TM2.Stmt.goto (fun _ => .scan)))
  | .emit =>
      Turing.TM2.Stmt.push .saida (fun s => s.allSat) Turing.TM2.Stmt.halt

/-- Instância real de `Turing.FinTM2` do Mathlib para o Verificador. -/
def finTM2_Verificador : Turing.FinTM2 where
  K := VerifK
  k₀ := .entrada
  k₁ := .saida
  Γ := VerifΓ
  Λ := VerifΛ
  main := .scan
  σ := Verifσ
  initialState := verifInit
  M := verifM

/-- Construção explícita das duas pilhas. -/
def verifStk (xs : List TokVerif) (out : List Bool) : ∀ k : VerifK, List (VerifΓ k)
  | .entrada => xs
  | .saida   => out

private lemma update_verifStk_entrada (xs xs' : List TokVerif) (out : List Bool) :
    Function.update (verifStk xs out) .entrada xs' = verifStk xs' out := by
  funext k; cases k <;> rfl

private lemma update_verifStk_saida (xs : List TokVerif) (out out' : List Bool) :
    Function.update (verifStk xs out) .saida out' = verifStk xs out' := by
  funext k; cases k <;> rfl

private lemma initCfg_verificador (xs : List TokVerif) :
    initCfg finTM2_Verificador xs = ⟨some .scan, verifInit, verifStk xs []⟩ := by
  simp only [initCfg, finTM2_Verificador]
  congr 1
  funext k
  cases k <;> rfl

/-- Especificação funcional do dobramento de tokens. -/
def verifFold (s : Verifσ) : List TokVerif → Verifσ
  | []      => s
  | t :: ts => verifFold (verifUpdate s (some t)) ts

def verifSpec (xs : List TokVerif) : List Bool :=
  [(verifFold verifInit xs).allSat]

/-- Lema central de execução: `scan` consome `xs` e para em `xs.length + 2` passos exatos. -/
lemma verificador_scan_halts (xs : List TokVerif) (s : Verifσ) (hs : s.eof = false) :
    HaltsInSteps finTM2_Verificador
      ⟨some .scan, s, verifStk xs []⟩
      ⟨none, { verifFold s xs with eof := true }, verifStk [] [(verifFold s xs).allSat]⟩
      (xs.length + 2) := by
  induction xs generalizing s with
  | nil =>
    have h1 : Turing.TM2.step finTM2_Verificador.M ⟨some .scan, s, verifStk [] []⟩ =
        some ⟨some .emit, { s with eof := true }, verifStk [] []⟩ := by
      simp [finTM2_Verificador, verifM, Turing.TM2.step, Turing.TM2.stepAux,
            verifUpdate, verifStk, update_verifStk_entrada]
    have h2 : Turing.TM2.step finTM2_Verificador.M
        ⟨some .emit, { s with eof := true }, verifStk [] []⟩ =
        some ⟨none, { s with eof := true }, verifStk [] [s.allSat]⟩ := by
      simp [finTM2_Verificador, verifM, Turing.TM2.step, Turing.TM2.stepAux,
            verifStk, update_verifStk_saida]
    have h3 : Turing.TM2.step finTM2_Verificador.M
        ⟨none, { s with eof := true }, verifStk [] [s.allSat]⟩ = none := rfl
    exact HaltsInSteps.step h1 (HaltsInSteps.step h2 (HaltsInSteps.halted _ h3))
  | cons t ts ih =>
    have heof : (verifUpdate s (some t)).eof = false := by
      cases t <;> simp [verifUpdate, hs]
    have h1 : Turing.TM2.step finTM2_Verificador.M ⟨some .scan, s, verifStk (t :: ts) []⟩ =
        some ⟨some .scan, verifUpdate s (some t), verifStk ts []⟩ := by
      cases t <;>
        simp [finTM2_Verificador, verifM, Turing.TM2.step, Turing.TM2.stepAux,
              verifUpdate, verifStk, update_verifStk_entrada, hs]
    have hrest := ih (verifUpdate s (some t)) heof
    simpa [verifFold, List.length_cons, Nat.add_assoc, Nat.add_comm, Nat.add_left_comm] using
      HaltsInSteps.step h1 hrest

/-- Polinômio de tempo do Verificador: `p(X) = X + 2` (nunca 0). -/
def verifPoly : Polynomial ℕ := Polynomial.X + Polynomial.C 2

/-- Teorema do Degrau 1A: `finTM2_Verificador` decide em tempo polinomial `L + 2 ≥ 1`. -/
theorem finTM2_Verificador_polyOutputs :
    PolyOutputs finTM2_Verificador verifSpec verifPoly := by
  intro xs
  refine ⟨xs.length + 2,
          ⟨none, { verifFold verifInit xs with eof := true }, verifStk [] [(verifFold verifInit xs).allSat]⟩,
          ?_, rfl, by omega, ?_⟩
  · rw [initCfg_verificador]
    exact verificador_scan_halts xs verifInit rfl
  · simp [verifPoly, Polynomial.eval_add, Polynomial.eval_X, Polynomial.eval_C]

/-- Codificação de uma CNF já pareada com a testemunha (`List (List Bool)`). -/
def encodePairedCNF (φ : List (List Bool)) : List TokVerif :=
  φ.flatMap (fun cl => cl.map (fun b => if b then .litTrue else .litFalse) ++ [.fimClaus])

private lemma verifFold_append (s : Verifσ) (xs ys : List TokVerif) :
    verifFold s (xs ++ ys) = verifFold (verifFold s xs) ys := by
  induction xs generalizing s with
  | nil => rfl
  | cons t ts ih => exact ih (verifUpdate s (some t))

private lemma verifFold_clause (c a : Bool) (cl : List Bool) :
    verifFold ⟨c, a, false⟩ (cl.map (fun b => if b then .litTrue else .litFalse)) =
      ⟨c || cl.any id, a, false⟩ := by
  induction cl generalizing c with
  | nil => simp [verifFold]
  | cons b bs ih =>
    cases b <;> simp [verifFold, verifUpdate, ih]

private lemma verifFold_encodePairedCNF (a : Bool) (φ : List (List Bool)) :
    verifFold ⟨false, a, false⟩ (encodePairedCNF φ) =
      ⟨false, a && φ.all (fun cl => cl.any id), false⟩ := by
  induction φ generalizing a with
  | nil => simp [encodePairedCNF, verifFold]
  | cons cl cls ih =>
    simp only [encodePairedCNF, List.flatMap_cons, verifFold_append, verifFold_clause]
    simp only [Bool.false_or, verifFold, verifUpdate]
    rw [ih (a && cl.any id)]
    simp [Bool.and_assoc]

/-- Correção semântica: a saída de `finTM2_Verificador` coincide com a avaliação da CNF. -/
theorem verifSpec_encodePairedCNF (φ : List (List Bool)) :
    verifSpec (encodePairedCNF φ) = [φ.all (fun cl => cl.any id)] := by
  simp [verifSpec, verifInit, verifFold_encodePairedCNF]

end TGLExt

