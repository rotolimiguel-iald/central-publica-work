import TGLExt.FinTM2Base

namespace TGLExt

/-- Pilhas de `FinTM2_Poco`. -/
inductive PocoK : Type
  | entrada
  | saida
  | pombos
  | buracos
  deriving DecidableEq, Fintype

/-- Alfabeto da fita do contorno de `J` para o certificado do poço. -/
inductive TokPoco : Type
  | blocoPombo
  | cliqueBuraco
  | foraForma
  deriving DecidableEq, Fintype

@[reducible] def PocoΓ : PocoK → Type
  | .entrada => TokPoco
  | .saida   => Bool
  | .pombos  => Unit
  | .buracos => Unit

/-- Rótulos de controle da máquina do poço. -/
inductive PocoΛ : Type
  | scan
  | compare
  | emit
  deriving DecidableEq, Fintype

inductive ScanTag : Type
  | pombo
  | buraco
  | fora
  | fim
  deriving DecidableEq, Fintype

structure Pocoσ : Type where
  valid     : Bool
  hasPombo  : Bool
  hasBuraco : Bool
  verdict   : Bool
  tag       : ScanTag
  deriving DecidableEq

def pocoσEquiv : Pocoσ ≃ Bool × Bool × Bool × Bool × ScanTag where
  toFun s := (s.valid, s.hasPombo, s.hasBuraco, s.verdict, s.tag)
  invFun p := ⟨p.1, p.2.1, p.2.2.1, p.2.2.2.1, p.2.2.2.2⟩
  left_inv s := by cases s; rfl
  right_inv _ := rfl

instance : Fintype Pocoσ := Fintype.ofEquiv _ pocoσEquiv.symm

def pocoInit : Pocoσ := ⟨true, false, false, true, .fim⟩

/-- Programa real `TM2.Stmt` de `FinTM2_Poco`. -/
def pocoM : PocoΛ → Turing.TM2.Stmt PocoΓ PocoΛ Pocoσ
  | .scan =>
      Turing.TM2.Stmt.pop .entrada
        (fun s o => match o with
          | some .blocoPombo   => { s with tag := .pombo }
          | some .cliqueBuraco => { s with tag := .buraco }
          | some .foraForma    => { s with valid := false, tag := .fora }
          | none               => { s with tag := .fim })
        (Turing.TM2.Stmt.branch (fun s => decide (s.tag = .pombo))
          (Turing.TM2.Stmt.push .pombos (fun _ => ()) (Turing.TM2.Stmt.goto (fun _ => .scan)))
          (Turing.TM2.Stmt.branch (fun s => decide (s.tag = .buraco))
            (Turing.TM2.Stmt.push .buracos (fun _ => ()) (Turing.TM2.Stmt.goto (fun _ => .scan)))
            (Turing.TM2.Stmt.branch (fun s => decide (s.tag = .fora))
              (Turing.TM2.Stmt.goto (fun _ => .scan))
              (Turing.TM2.Stmt.branch (fun s => s.valid)
                (Turing.TM2.Stmt.goto (fun _ => .compare))
                (Turing.TM2.Stmt.load (fun s => { s with verdict := true })
                  (Turing.TM2.Stmt.goto (fun _ => .emit)))))))
  | .compare =>
      Turing.TM2.Stmt.pop .pombos (fun s o => { s with hasPombo := o.isSome })
        (Turing.TM2.Stmt.pop .buracos (fun s o => { s with hasBuraco := o.isSome })
          (Turing.TM2.Stmt.branch (fun s => s.hasPombo && !s.hasBuraco)
            (Turing.TM2.Stmt.load (fun s => { s with verdict := false })
              (Turing.TM2.Stmt.goto (fun _ => .emit)))
            (Turing.TM2.Stmt.branch (fun s => !s.hasPombo)
              (Turing.TM2.Stmt.load (fun s => { s with verdict := true })
                (Turing.TM2.Stmt.goto (fun _ => .emit)))
              (Turing.TM2.Stmt.goto (fun _ => .compare)))))
  | .emit =>
      Turing.TM2.Stmt.push .saida (fun s => s.verdict) Turing.TM2.Stmt.halt

/-- Instância real de `Turing.FinTM2` do Mathlib para o Certificado do Poço. -/
@[reducible] def finTM2_Poco : Turing.FinTM2 where
  K := PocoK
  k₀ := .entrada
  k₁ := .saida
  Γ := PocoΓ
  Λ := PocoΛ
  main := .scan
  σ := Pocoσ
  initialState := pocoInit
  m := pocoM
  Γk₀Fin := inferInstanceAs (Fintype TokPoco)

def pocoStk (xs : List TokPoco) (out : List Bool) (ps bs : List Unit) :
    ∀ k : PocoK, List (PocoΓ k)
  | .entrada => xs
  | .saida   => out
  | .pombos  => ps
  | .buracos => bs

private lemma update_pocoStk_entrada (xs xs' : List TokPoco) (out : List Bool) (ps bs : List Unit) :
    Function.update (pocoStk xs out ps bs) .entrada xs' = pocoStk xs' out ps bs := by
  funext k; cases k <;> rfl

private lemma update_pocoStk_saida (xs : List TokPoco) (out out' : List Bool) (ps bs : List Unit) :
    Function.update (pocoStk xs out ps bs) .saida out' = pocoStk xs out' ps bs := by
  funext k; cases k <;> rfl

private lemma update_pocoStk_pombos (xs : List TokPoco) (out : List Bool) (ps ps' bs : List Unit) :
    Function.update (pocoStk xs out ps bs) .pombos ps' = pocoStk xs out ps' bs := by
  funext k; cases k <;> rfl

private lemma update_pocoStk_buracos (xs : List TokPoco) (out : List Bool) (ps bs bs' : List Unit) :
    Function.update (pocoStk xs out ps bs) .buracos bs' = pocoStk xs out ps bs' := by
  funext k; cases k <;> rfl

private lemma initCfg_poco (xs : List TokPoco) :
    initCfg finTM2_Poco xs = ⟨some .scan, pocoInit, pocoStk xs [] [] []⟩ := by
  simp only [initCfg, finTM2_Poco]
  congr 1
  funext k
  cases k <;> rfl

/-- Contadores estruturais puros da especificação do poço. -/
def pocoCountP : List TokPoco → ℕ
  | [] => 0
  | .blocoPombo :: ts => pocoCountP ts + 1
  | _ :: ts => pocoCountP ts

def pocoCountH : List TokPoco → ℕ
  | [] => 0
  | .cliqueBuraco :: ts => pocoCountH ts + 1
  | _ :: ts => pocoCountH ts

def pocoAllValid : List TokPoco → Bool
  | [] => true
  | .foraForma :: _ => false
  | _ :: ts => pocoAllValid ts

/-- `false` = `UNSAT` certificado pelo poço (`valid ∧ H < P`); `true` = fora do poço / aberto. -/
def pocoSpecBool (xs : List TokPoco) : Bool :=
  !(pocoAllValid xs && decide (pocoCountH xs < pocoCountP xs))

def pocoSpec (xs : List TokPoco) : List Bool := [pocoSpecBool xs]

private lemma pocoCountP_le_length (xs : List TokPoco) : pocoCountP xs ≤ xs.length := by
  induction xs with
  | nil => simp [pocoCountP]
  | cons t ts ih => cases t <;> simp [pocoCountP] <;> omega

private lemma poco_emit_halts (s : Pocoσ) (ps bs : List Unit) :
    HaltsInSteps finTM2_Poco
      ⟨some .emit, s, pocoStk [] [] ps bs⟩
      ⟨none, s, pocoStk [] [s.verdict] ps bs⟩ 1 := by
  have h1 : Turing.TM2.step finTM2_Poco.m ⟨some .emit, s, pocoStk [] [] ps bs⟩ =
      some ⟨none, s, pocoStk [] [s.verdict] ps bs⟩ := by
    simp [finTM2_Poco, pocoM, Turing.TM2.step, Turing.TM2.stepAux,
          pocoStk, update_pocoStk_saida] <;> rfl
  exact HaltsInSteps.step h1 (HaltsInSteps.halted _ rfl)

/-- Fase 2 (`compare`): decide `H < P` em exatamente `min P H + 2` passos. -/
lemma poco_compare_halts (ps bs : List Unit) (s : Pocoσ) :
    ∃ c_end,
      HaltsInSteps finTM2_Poco ⟨some .compare, s, pocoStk [] [] ps bs⟩ c_end
        (min ps.length bs.length + 2) ∧
      c_end.stk .saida = [!(decide (bs.length < ps.length))] := by
  induction ps generalizing bs s with
  | nil =>
    let s1 : Pocoσ := { s with hasPombo := false, hasBuraco := bs.head?.isSome, verdict := true }
    have h1 : Turing.TM2.step finTM2_Poco.m ⟨some .compare, s, pocoStk [] [] [] bs⟩ =
        some ⟨some .emit, s1, pocoStk [] [] [] bs.tail⟩ := by
      simp [finTM2_Poco, pocoM, Turing.TM2.step, Turing.TM2.stepAux,
            pocoStk, update_pocoStk_pombos, update_pocoStk_buracos, s1] <;> rfl
    refine ⟨⟨none, s1, pocoStk [] [true] [] bs.tail⟩, ?_, rfl⟩
    simpa [Nat.zero_min] using HaltsInSteps.step h1 (poco_emit_halts s1 [] bs.tail)
  | cons p ps' ih =>
    cases bs with
    | nil =>
      let s1 : Pocoσ := { s with hasPombo := true, hasBuraco := false, verdict := false }
      have h1 : Turing.TM2.step finTM2_Poco.m ⟨some .compare, s, pocoStk [] [] (p :: ps') []⟩ =
          some ⟨some .emit, s1, pocoStk [] [] ps' []⟩ := by
        simp [finTM2_Poco, pocoM, Turing.TM2.step, Turing.TM2.stepAux,
              pocoStk, update_pocoStk_pombos, update_pocoStk_buracos, s1] <;> rfl
      refine ⟨⟨none, s1, pocoStk [] [false] ps' []⟩, ?_, by simp [pocoStk]⟩
      simpa [Nat.min_zero] using HaltsInSteps.step h1 (poco_emit_halts s1 ps' [])
    | cons b bs' =>
      let s1 : Pocoσ := { s with hasPombo := true, hasBuraco := true }
      have h1 : Turing.TM2.step finTM2_Poco.m
          ⟨some .compare, s, pocoStk [] [] (p :: ps') (b :: bs')⟩ =
          some ⟨some .compare, s1, pocoStk [] [] ps' bs'⟩ := by
        simp [finTM2_Poco, pocoM, Turing.TM2.step, Turing.TM2.stepAux,
              pocoStk, update_pocoStk_pombos, update_pocoStk_buracos, s1] <;> rfl
      rcases ih bs' s1 with ⟨c_end, hrest, hout⟩
      refine ⟨c_end, ?_, ?_⟩
      · have hmin : min (ps'.length + 1) (bs'.length + 1) + 2 = (min ps'.length bs'.length + 2) + 1 := by
          omega
        rw [List.length_cons, List.length_cons, hmin]
        exact HaltsInSteps.step h1 hrest
      · simpa [List.length_cons, Nat.succ_lt_succ_iff] using hout

/-- Fase 1 (`scan`) + Fase 2 (`compare`): execução integral de `finTM2_Poco`. -/
lemma poco_scan_halts (xs : List TokPoco) (ps bs : List Unit) (s : Pocoσ) :
    ∃ n c_end,
      HaltsInSteps finTM2_Poco ⟨some .scan, s, pocoStk xs [] ps bs⟩ c_end n ∧
      c_end.stk .saida =
        [!((s.valid && pocoAllValid xs) &&
           decide (bs.length + pocoCountH xs < ps.length + pocoCountP xs))] ∧
      1 ≤ n ∧
      n ≤ xs.length + min (ps.length + pocoCountP xs) (bs.length + pocoCountH xs) + 3 := by
  induction xs generalizing ps bs s with
  | nil =>
    cases hv : s.valid with
    | false =>
      let s1 : Pocoσ := { s with tag := .fim, verdict := true }
      have h1 : Turing.TM2.step finTM2_Poco.m ⟨some .scan, s, pocoStk [] [] ps bs⟩ =
          some ⟨some .emit, s1, pocoStk [] [] ps bs⟩ := by
        simp [finTM2_Poco, pocoM, Turing.TM2.step, Turing.TM2.stepAux,
              pocoStk, update_pocoStk_entrada, hv, s1] <;> rfl
      refine ⟨2, ⟨none, s1, pocoStk [] [true] ps bs⟩,
              HaltsInSteps.step h1 (poco_emit_halts s1 ps bs),
              by simp [pocoStk, pocoAllValid], by omega, by omega⟩
    | true =>
      let s1 : Pocoσ := { s with tag := .fim }
      have h1 : Turing.TM2.step finTM2_Poco.m ⟨some .scan, s, pocoStk [] [] ps bs⟩ =
          some ⟨some .compare, s1, pocoStk [] [] ps bs⟩ := by
        simp [finTM2_Poco, pocoM, Turing.TM2.step, Turing.TM2.stepAux,
              pocoStk, update_pocoStk_entrada, hv, s1] <;> rfl
      rcases poco_compare_halts ps bs s1 with ⟨c_end, hcomp, hout⟩
      refine ⟨min ps.length bs.length + 3, c_end,
              HaltsInSteps.step h1 hcomp,
              by simpa [pocoAllValid, pocoCountP, pocoCountH] using hout,
              by omega, by simp [pocoCountP, pocoCountH]⟩
  | cons t ts ih =>
    cases t with
    | blocoPombo =>
      let s1 : Pocoσ := { s with tag := .pombo }
      have h1 : Turing.TM2.step finTM2_Poco.m ⟨some .scan, s, pocoStk (.blocoPombo :: ts) [] ps bs⟩ =
          some ⟨some .scan, s1, pocoStk ts [] (() :: ps) bs⟩ := by
        simp [finTM2_Poco, pocoM, Turing.TM2.step, Turing.TM2.stepAux,
              pocoStk, update_pocoStk_entrada, update_pocoStk_pombos, s1] <;> rfl
      rcases ih (() :: ps) bs s1 with ⟨n, c_end, hrest, hout, _, hle⟩
      refine ⟨n + 1, c_end, HaltsInSteps.step h1 hrest, ?_, by omega, ?_⟩
      · simpa [s1, pocoAllValid, pocoCountP, pocoCountH, List.length_cons,
               Nat.add_assoc, Nat.add_comm, Nat.add_left_comm] using hout
      · simp only [List.length_cons, pocoCountP, pocoCountH] at hle ⊢
        omega
    | cliqueBuraco =>
      let s1 : Pocoσ := { s with tag := .buraco }
      have h1 : Turing.TM2.step finTM2_Poco.m ⟨some .scan, s, pocoStk (.cliqueBuraco :: ts) [] ps bs⟩ =
          some ⟨some .scan, s1, pocoStk ts [] ps (() :: bs)⟩ := by
        simp [finTM2_Poco, pocoM, Turing.TM2.step, Turing.TM2.stepAux,
              pocoStk, update_pocoStk_entrada, update_pocoStk_buracos, s1] <;> rfl
      rcases ih ps (() :: bs) s1 with ⟨n, c_end, hrest, hout, _, hle⟩
      refine ⟨n + 1, c_end, HaltsInSteps.step h1 hrest, ?_, by omega, ?_⟩
      · simpa [s1, pocoAllValid, pocoCountP, pocoCountH, List.length_cons,
               Nat.add_assoc, Nat.add_comm, Nat.add_left_comm] using hout
      · simp only [List.length_cons, pocoCountP, pocoCountH] at hle ⊢
        omega
    | foraForma =>
      let s1 : Pocoσ := { s with valid := false, tag := .fora }
      have h1 : Turing.TM2.step finTM2_Poco.m ⟨some .scan, s, pocoStk (.foraForma :: ts) [] ps bs⟩ =
          some ⟨some .scan, s1, pocoStk ts [] ps bs⟩ := by
        simp [finTM2_Poco, pocoM, Turing.TM2.step, Turing.TM2.stepAux,
              pocoStk, update_pocoStk_entrada, s1] <;> rfl
      rcases ih ps bs s1 with ⟨n, c_end, hrest, hout, _, hle⟩
      refine ⟨n + 1, c_end, HaltsInSteps.step h1 hrest, ?_, by omega, ?_⟩
      · simpa [s1, pocoAllValid, pocoCountP, pocoCountH] using hout
      · simp only [List.length_cons, pocoCountP, pocoCountH] at hle ⊢
        omega

/-- Polinômio de tempo de `FinTM2_Poco`: `p(X) = 2X + 3` (nunca 0). -/
noncomputable def pocoPoly : Polynomial ℕ := Polynomial.C 2 * Polynomial.X + Polynomial.C 3

/-- Teorema do Degrau 1B: `finTM2_Poco` decide o certificado do poço em `1 ≤ n ≤ 2L + 3`. -/
theorem finTM2_Poco_polyOutputs :
    PolyOutputs finTM2_Poco pocoSpec pocoPoly := by
  intro xs
  rcases poco_scan_halts xs [] [] pocoInit with ⟨n, c_end, hhalts, hout, hpos, hle⟩
  refine ⟨n, c_end, ?_, ?_, hpos, ?_⟩
  · rw [initCfg_poco]; exact hhalts
  · simpa [pocoSpec, pocoSpecBool, pocoInit] using hout
  · have hp : pocoCountP xs ≤ xs.length := pocoCountP_le_length xs
    simp only [pocoPoly, Polynomial.eval_add, Polynomial.eval_mul,
               Polynomial.eval_C, Polynomial.eval_X]
    simp only [List.length_nil, Nat.zero_add] at hle
    omega

/-- Correção matemática (ponte com `OCertificadoDoPoco`):
    sempre que `finTM2_Poco` emite `false`, não existe injeção dos pombos nos buracos (`UNSAT`). -/
theorem poco_verdict_false_implies_unsat (xs : List TokPoco)
    (h : pocoSpecBool xs = false) :
    pocoAllValid xs = true ∧
    ¬ ∃ f : Fin (pocoCountP xs) → Fin (pocoCountH xs), Function.Injective f := by
  unfold pocoSpecBool at h
  have h1 : pocoAllValid xs = true := by
    cases hv : pocoAllValid xs <;> simp [hv] at h ⊢
  have h2 : pocoCountH xs < pocoCountP xs := by
    simp [h1] at h
    exact h
  refine ⟨h1, ?_⟩
  rintro ⟨f, hf⟩
  have hle : Fintype.card (Fin (pocoCountP xs)) ≤ Fintype.card (Fin (pocoCountH xs)) :=
    Fintype.card_le_of_injective f hf
  simp only [Fintype.card_fin] at hle
  omega

end TGLExt

