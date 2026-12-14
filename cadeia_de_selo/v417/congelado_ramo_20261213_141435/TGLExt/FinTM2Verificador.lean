import TGLExt.FinTM2Base

namespace TGLExt

/-- Pilhas de `FinTM2_Verificador`. -/
inductive VerifK : Type
  | entrada
  | saida
  deriving DecidableEq, Fintype

/-- Alfabeto da fita de entrada: literais pareados à testemunha `w` + fim de cláusula. -/
inductive TokVerif : Type
  | litTrue
  | litFalse
  | fimClaus
  deriving DecidableEq, Fintype

/-- Alfabeto por pilha. -/
@[reducible] def VerifΓ : VerifK → Type
  | .entrada => TokVerif
  | .saida   => Bool

/-- Rótulos de controle da máquina. -/
inductive VerifΛ : Type
  | scan
  | emit
  deriving DecidableEq, Fintype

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
@[reducible] def finTM2_Verificador : Turing.FinTM2 where
  K := VerifK
  k₀ := .entrada
  k₁ := .saida
  Γ := VerifΓ
  Λ := VerifΛ
  main := .scan
  σ := Verifσ
  initialState := verifInit
  m := verifM
  Γk₀Fin := inferInstanceAs (Fintype TokVerif)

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

/-- Um passo de `scan` sobre um token: consome o token e volta a `scan`. -/
private lemma verif_step_scan_cons (t : TokVerif) (ts : List TokVerif) (s : Verifσ)
    (heof : (verifUpdate s (some t)).eof = false) :
    Turing.TM2.step verifM
        (⟨some VerifΛ.scan, s, verifStk (t :: ts) []⟩ : Turing.TM2.Cfg VerifΓ VerifΛ Verifσ) =
      some ⟨some VerifΛ.scan, verifUpdate s (some t), verifStk ts []⟩ := by
  have h0 : Turing.TM2.step verifM
        (⟨some VerifΛ.scan, s, verifStk (t :: ts) []⟩ : Turing.TM2.Cfg VerifΓ VerifΛ Verifσ) =
      some (cond (verifUpdate s (some t)).eof
        ⟨some VerifΛ.emit, verifUpdate s (some t),
          Function.update (verifStk (t :: ts) []) VerifK.entrada ts⟩
        ⟨some VerifΛ.scan, verifUpdate s (some t),
          Function.update (verifStk (t :: ts) []) VerifK.entrada ts⟩) := rfl
  rw [heof, update_verifStk_entrada] at h0
  exact h0

/-- Um passo de `scan` sobre a fita vazia: marca o fim e vai a `emit`. -/
private lemma verif_step_scan_nil (s : Verifσ) :
    Turing.TM2.step verifM
        (⟨some VerifΛ.scan, s, verifStk [] []⟩ : Turing.TM2.Cfg VerifΓ VerifΛ Verifσ) =
      some ⟨some VerifΛ.emit, { s with eof := true }, verifStk [] []⟩ := by
  have h0 : Turing.TM2.step verifM
        (⟨some VerifΛ.scan, s, verifStk [] []⟩ : Turing.TM2.Cfg VerifΓ VerifΛ Verifσ) =
      some ⟨some VerifΛ.emit, { s with eof := true },
        Function.update (verifStk [] []) VerifK.entrada []⟩ := rfl
  rw [update_verifStk_entrada] at h0
  exact h0

/-- O passo de `emit`: escreve o veredito e para. -/
private lemma verif_step_emit (s : Verifσ) :
    Turing.TM2.step verifM
        (⟨some VerifΛ.emit, s, verifStk [] []⟩ : Turing.TM2.Cfg VerifΓ VerifΛ Verifσ) =
      some ⟨none, s, verifStk [] [s.allSat]⟩ := by
  have h0 : Turing.TM2.step verifM
        (⟨some VerifΛ.emit, s, verifStk [] []⟩ : Turing.TM2.Cfg VerifΓ VerifΛ Verifσ) =
      some ⟨none, s, Function.update (verifStk [] []) VerifK.saida [s.allSat]⟩ := rfl
  rw [update_verifStk_saida] at h0
  exact h0

/-- Lema central de execução: `scan` consome `xs` e para em `xs.length + 2` passos exatos. -/
lemma verificador_scan_halts (xs : List TokVerif) (s : Verifσ) (hs : s.eof = false) :
    HaltsInSteps finTM2_Verificador
      (⟨some VerifΛ.scan, s, verifStk xs []⟩ : Turing.TM2.Cfg VerifΓ VerifΛ Verifσ)
      (⟨none, { verifFold s xs with eof := true }, verifStk [] [(verifFold s xs).allSat]⟩ :
        Turing.TM2.Cfg VerifΓ VerifΛ Verifσ)
      (xs.length + 2) := by
  induction xs generalizing s with
  | nil =>
    have h3 : Turing.TM2.step verifM
        (⟨none, { s with eof := true }, verifStk [] [s.allSat]⟩ :
          Turing.TM2.Cfg VerifΓ VerifΛ Verifσ) = none := rfl
    exact HaltsInSteps.step (verif_step_scan_nil s)
      (HaltsInSteps.step (verif_step_emit { s with eof := true }) (HaltsInSteps.halted _ h3))
  | cons t ts ih =>
    have heof : (verifUpdate s (some t)).eof = false := by
      cases t
      · exact hs
      · exact hs
      · rfl
    exact HaltsInSteps.step (verif_step_scan_cons t ts s heof) (ih (verifUpdate s (some t)) heof)

/-- Polinômio de tempo do Verificador: `p(X) = X + 2` (nunca 0). -/
noncomputable def verifPoly : Polynomial ℕ := Polynomial.X + Polynomial.C 2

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
    have e : encodePairedCNF (cl :: cls) =
        (cl.map (fun b => if b then TokVerif.litTrue else TokVerif.litFalse) ++ [TokVerif.fimClaus])
          ++ encodePairedCNF cls := by
      simp [encodePairedCNF]
    have e2 : verifFold (⟨false || cl.any id, a, false⟩ : Verifσ) [TokVerif.fimClaus] =
        ⟨false, a && (false || cl.any id), false⟩ := rfl
    rw [e, verifFold_append, verifFold_append, verifFold_clause, e2, ih]
    simp [Bool.and_assoc]

/-- Correção semântica: a saída de `finTM2_Verificador` coincide com a avaliação da CNF. -/
theorem verifSpec_encodePairedCNF (φ : List (List Bool)) :
    verifSpec (encodePairedCNF φ) = [φ.all (fun cl => cl.any id)] := by
  simp [verifSpec, verifInit, verifFold_encodePairedCNF]

end TGLExt

