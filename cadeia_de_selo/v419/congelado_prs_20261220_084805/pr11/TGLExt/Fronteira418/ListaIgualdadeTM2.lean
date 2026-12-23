import TGLExt.Fronteira418.PocoContratoTM2

/-!
# Igualdade de duas listas em TM2 polinomial

A entrada é `xs.map some ++ [none] ++ ys.map some`. As duas cargas revertem as
listas; a comparação paralela decide a igualdade e as drenagens garantem a
configuração final canônica também em toda resposta negativa.
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open TGLExt
open Turing Turing.TM2.Stmt

variable (Γ : Type) [Fintype Γ] [DecidableEq Γ]

inductive ListEqK : Type
  | entrada | esquerda | direita | saida
  deriving DecidableEq, Fintype

inductive ListEqΛ (Γ : Type) : Type
  | carregaEsq | carregaDir
  | guardaEsq (x : Γ) | guardaDir (x : Γ)
  | comparaEsq | comparaDir
  | limpaEsq | limpaDir | emite
  deriving DecidableEq, Fintype

structure ListEqσ (Γ : Type) : Type where
  esq : Option Γ
  dir : Option Γ
  veredito : Bool
  deriving DecidableEq, Fintype

def listEqInit : ListEqσ Γ := ⟨none, none, true⟩

@[reducible] def ListEqΓ (Γ : Type) : ListEqK → Type
  | .entrada => Option Γ
  | .esquerda | .direita => Γ
  | .saida => Bool

def listEqStk (input : List (Option Γ)) (esq dir : List Γ) (out : List Bool) :
    ∀ k, List (ListEqΓ Γ k)
  | .entrada => input
  | .esquerda => esq
  | .direita => dir
  | .saida => out

/-- Marcador único entre as duas palavras. -/
def parListas (xs ys : List Γ) : List (Option Γ) :=
  xs.map some ++ [none] ++ ys.map some

def listEqM : ListEqΛ Γ → Turing.TM2.Stmt (ListEqΓ Γ) (ListEqΛ Γ) (ListEqσ Γ)
  | .carregaEsq =>
      .pop .entrada (fun s o => { s with esq := o.join })
        (.goto fun s => match s.esq with
          | some x => .guardaEsq x
          | none => .carregaDir)
  | .guardaEsq x => .push .esquerda (fun _ => x) (.goto fun _ => .carregaEsq)
  | .carregaDir =>
      .pop .entrada (fun s o => { s with dir := o.join })
        (.goto fun s => match s.dir with
          | some x => .guardaDir x
          | none => .comparaEsq)
  | .guardaDir x => .push .direita (fun _ => x) (.goto fun _ => .carregaDir)
  | .comparaEsq =>
      .pop .esquerda (fun s o => { s with esq := o }) (.goto fun _ => .comparaDir)
  | .comparaDir =>
      .pop .direita (fun s o => { s with dir := o })
        (.branch (fun s => decide (s.esq = s.dir))
          (.branch (fun s => s.esq.isSome)
            (.goto fun _ => .comparaEsq)
            (.load (fun s => { s with veredito := true }) (.goto fun _ => .emite)))
          (.load (fun s => { s with veredito := false }) (.goto fun _ => .limpaEsq)))
  | .limpaEsq =>
      .pop .esquerda (fun s o => { s with esq := o })
        (.branch (fun s => s.esq.isSome)
          (.goto fun _ => .limpaEsq) (.goto fun _ => .limpaDir))
  | .limpaDir =>
      .pop .direita (fun s o => { s with dir := o })
        (.branch (fun s => s.dir.isSome)
          (.goto fun _ => .limpaDir) (.goto fun _ => .emite))
  | .emite =>
      .push .saida (fun s => s.veredito)
        (.load (fun _ => listEqInit Γ) .halt)

@[reducible] def finTM2_ListEq : Turing.FinTM2 where
  K := ListEqK
  k₀ := .entrada
  k₁ := .saida
  Γ := ListEqΓ Γ
  Λ := ListEqΛ Γ
  main := .carregaEsq
  σ := ListEqσ Γ
  initialState := listEqInit Γ
  m := listEqM Γ
  Γk₀Fin := inferInstanceAs (Fintype (Option Γ))

omit [Fintype Γ] [DecidableEq Γ] in
private lemma update_eq_entrada (input input' : List (Option Γ)) (esq dir : List Γ) (out : List Bool) :
    Function.update (listEqStk Γ input esq dir out) .entrada input' =
      listEqStk Γ input' esq dir out := by
  funext k
  cases k <;> rfl

omit [Fintype Γ] [DecidableEq Γ] in
private lemma update_eq_esquerda (input : List (Option Γ)) (esq esq' dir : List Γ) (out : List Bool) :
    Function.update (listEqStk Γ input esq dir out) .esquerda esq' =
      listEqStk Γ input esq' dir out := by
  funext k
  cases k <;> rfl

omit [Fintype Γ] [DecidableEq Γ] in
private lemma update_eq_direita (input : List (Option Γ)) (esq dir dir' : List Γ) (out : List Bool) :
    Function.update (listEqStk Γ input esq dir out) .direita dir' =
      listEqStk Γ input esq dir' out := by
  funext k
  cases k <;> rfl

omit [Fintype Γ] [DecidableEq Γ] in
private lemma update_eq_saida (input : List (Option Γ)) (esq dir : List Γ) (out out' : List Bool) :
    Function.update (listEqStk Γ input esq dir out) .saida out' =
      listEqStk Γ input esq dir out' := by
  funext k
  cases k <;> rfl

private theorem carregaEsq_steps (rest : List (Option Γ)) :
    ∀ (xs acc : List Γ) (s : ListEqσ Γ),
      StepsN (finTM2_ListEq Γ)
        ⟨some .carregaEsq, s, listEqStk Γ (xs.map some ++ [none] ++ rest) acc [] []⟩
        ⟨some .carregaDir, { s with esq := none }, listEqStk Γ rest (xs.reverse ++ acc) [] []⟩
        (2 * xs.length + 1) := by
  intro xs
  induction xs with
  | nil =>
      intro acc s
      have h1 : Turing.TM2.step (finTM2_ListEq Γ).m
          ⟨some .carregaEsq, s, listEqStk Γ (none :: rest) acc [] []⟩ =
          some ⟨some .carregaDir, { s with esq := none }, listEqStk Γ rest acc [] []⟩ := by
        simp [finTM2_ListEq, listEqM, Turing.TM2.step, Turing.TM2.stepAux,
          listEqStk, update_eq_entrada]
      simpa using StepsN.step h1 (StepsN.refl _)
  | cons x xs ih =>
      intro acc s
      have h1 : Turing.TM2.step (finTM2_ListEq Γ).m
          ⟨some .carregaEsq, s, listEqStk Γ (some x :: (xs.map some ++ [none] ++ rest)) acc [] []⟩ =
          some ⟨some (.guardaEsq x), { s with esq := some x },
            listEqStk Γ (xs.map some ++ [none] ++ rest) acc [] []⟩ := by
        simp [finTM2_ListEq, listEqM, Turing.TM2.step, Turing.TM2.stepAux,
          listEqStk, update_eq_entrada]
      have h2 : Turing.TM2.step (finTM2_ListEq Γ).m
          ⟨some (.guardaEsq x), { s with esq := some x },
            listEqStk Γ (xs.map some ++ [none] ++ rest) acc [] []⟩ =
          some ⟨some .carregaEsq, { s with esq := some x },
            listEqStk Γ (xs.map some ++ [none] ++ rest) (x :: acc) [] []⟩ := by
        simp [finTM2_ListEq, listEqM, Turing.TM2.step, Turing.TM2.stepAux,
          listEqStk, update_eq_esquerda]
      convert StepsN.step h1 (StepsN.step h2 (ih (x :: acc) { s with esq := some x })) using 1 <;>
        simp [List.reverse_cons, List.append_assoc] ; omega

private theorem carregaDir_steps (esq : List Γ) :
    ∀ (ys acc : List Γ) (s : ListEqσ Γ),
      StepsN (finTM2_ListEq Γ)
        ⟨some .carregaDir, s, listEqStk Γ (ys.map some) esq acc []⟩
        ⟨some .comparaEsq, { s with dir := none }, listEqStk Γ [] esq (ys.reverse ++ acc) []⟩
        (2 * ys.length + 1) := by
  intro ys
  induction ys with
  | nil =>
      intro acc s
      have h1 : Turing.TM2.step (finTM2_ListEq Γ).m
          ⟨some .carregaDir, s, listEqStk Γ [] esq acc []⟩ =
          some ⟨some .comparaEsq, { s with dir := none }, listEqStk Γ [] esq acc []⟩ := by
        simp [finTM2_ListEq, listEqM, Turing.TM2.step, Turing.TM2.stepAux,
          listEqStk, update_eq_entrada]
      simpa using StepsN.step h1 (StepsN.refl _)
  | cons y ys ih =>
      intro acc s
      have h1 : Turing.TM2.step (finTM2_ListEq Γ).m
          ⟨some .carregaDir, s, listEqStk Γ (some y :: ys.map some) esq acc []⟩ =
          some ⟨some (.guardaDir y), { s with dir := some y },
            listEqStk Γ (ys.map some) esq acc []⟩ := by
        simp [finTM2_ListEq, listEqM, Turing.TM2.step, Turing.TM2.stepAux,
          listEqStk, update_eq_entrada]
      have h2 : Turing.TM2.step (finTM2_ListEq Γ).m
          ⟨some (.guardaDir y), { s with dir := some y },
            listEqStk Γ (ys.map some) esq acc []⟩ =
          some ⟨some .carregaDir, { s with dir := some y },
            listEqStk Γ (ys.map some) esq (y :: acc) []⟩ := by
        simp [finTM2_ListEq, listEqM, Turing.TM2.step, Turing.TM2.stepAux,
          listEqStk, update_eq_direita]
      convert StepsN.step h1 (StepsN.step h2 (ih (y :: acc) { s with dir := some y })) using 1 <;>
        simp [List.reverse_cons, List.append_assoc] ; omega

private theorem limpaEsq_steps (dir : List Γ) :
    ∀ (esq : List Γ) (s : ListEqσ Γ),
      StepsN (finTM2_ListEq Γ)
        ⟨some .limpaEsq, s, listEqStk Γ [] esq dir []⟩
        ⟨some .limpaDir, { s with esq := none }, listEqStk Γ [] [] dir []⟩
        (esq.length + 1) := by
  intro esq
  induction esq with
  | nil =>
      intro s
      have h1 : Turing.TM2.step (finTM2_ListEq Γ).m
          ⟨some .limpaEsq, s, listEqStk Γ [] [] dir []⟩ =
          some ⟨some .limpaDir, { s with esq := none }, listEqStk Γ [] [] dir []⟩ := by
        simp [finTM2_ListEq, listEqM, Turing.TM2.step, Turing.TM2.stepAux,
          listEqStk, update_eq_esquerda]
      simpa using StepsN.step h1 (StepsN.refl _)
  | cons x xs ih =>
      intro s
      have h1 : Turing.TM2.step (finTM2_ListEq Γ).m
          ⟨some .limpaEsq, s, listEqStk Γ [] (x :: xs) dir []⟩ =
          some ⟨some .limpaEsq, { s with esq := some x }, listEqStk Γ [] xs dir []⟩ := by
        simp [finTM2_ListEq, listEqM, Turing.TM2.step, Turing.TM2.stepAux,
          listEqStk, update_eq_esquerda]
      simpa [List.length_cons, Nat.add_assoc] using StepsN.step h1 (ih { s with esq := some x })

private theorem limpaDir_steps :
    ∀ (dir : List Γ) (s : ListEqσ Γ),
      StepsN (finTM2_ListEq Γ)
        ⟨some .limpaDir, s, listEqStk Γ [] [] dir []⟩
        ⟨some .emite, { s with dir := none }, listEqStk Γ [] [] [] []⟩
        (dir.length + 1) := by
  intro dir
  induction dir with
  | nil =>
      intro s
      have h1 : Turing.TM2.step (finTM2_ListEq Γ).m
          ⟨some .limpaDir, s, listEqStk Γ [] [] [] []⟩ =
          some ⟨some .emite, { s with dir := none }, listEqStk Γ [] [] [] []⟩ := by
        simp [finTM2_ListEq, listEqM, Turing.TM2.step, Turing.TM2.stepAux,
          listEqStk, update_eq_direita]
      simpa using StepsN.step h1 (StepsN.refl _)
  | cons y ys ih =>
      intro s
      have h1 : Turing.TM2.step (finTM2_ListEq Γ).m
          ⟨some .limpaDir, s, listEqStk Γ [] [] (y :: ys) []⟩ =
          some ⟨some .limpaDir, { s with dir := some y }, listEqStk Γ [] [] ys []⟩ := by
        simp [finTM2_ListEq, listEqM, Turing.TM2.step, Turing.TM2.stepAux,
          listEqStk, update_eq_direita]
      simpa [List.length_cons, Nat.add_assoc] using StepsN.step h1 (ih { s with dir := some y })

private theorem listEq_haltList (out : List Bool) :
    Turing.haltList (finTM2_ListEq Γ) out =
      ⟨none, listEqInit Γ, listEqStk Γ [] [] [] out⟩ := by
  unfold Turing.haltList
  congr 1
  funext k
  cases k <;> rfl

private theorem emite_halts (s : ListEqσ Γ) :
    HaltsInSteps (finTM2_ListEq Γ)
      ⟨some .emite, s, listEqStk Γ [] [] [] []⟩
      (Turing.haltList (finTM2_ListEq Γ) [s.veredito]) 1 := by
  rw [listEq_haltList]
  have h1 : Turing.TM2.step (finTM2_ListEq Γ).m
      ⟨some .emite, s, listEqStk Γ [] [] [] []⟩ =
      some ⟨none, listEqInit Γ, listEqStk Γ [] [] [] [s.veredito]⟩ := by
    simp [finTM2_ListEq, listEqM, Turing.TM2.step, Turing.TM2.stepAux,
      listEqStk, update_eq_saida]
  exact HaltsInSteps.step h1 (HaltsInSteps.halted _ rfl)

private theorem limpezaIgualdade (esq dir : List Γ) (s : ListEqσ Γ) :
    HaltsInSteps (finTM2_ListEq Γ)
      ⟨some .limpaEsq, s, listEqStk Γ [] esq dir []⟩
      (Turing.haltList (finTM2_ListEq Γ) [s.veredito])
      (esq.length + 1 + (dir.length + 1) + 1) := by
  have he := limpaEsq_steps Γ dir esq s
  have hd := limpaDir_steps Γ dir { s with esq := none }
  exact (he.trans hd).trans_halts (emite_halts Γ _)

private theorem compara_halts :
    ∀ (esq dir : List Γ) (s : ListEqσ Γ),
      ∃ n : ℕ,
        HaltsInSteps (finTM2_ListEq Γ)
          ⟨some .comparaEsq, s, listEqStk Γ [] esq dir []⟩
          (Turing.haltList (finTM2_ListEq Γ) [decide (esq = dir)]) n ∧
        n ≤ 4 * (esq.length + dir.length) + 10 := by
  intro esq
  induction esq with
  | nil =>
      intro dir s
      cases dir with
      | nil =>
          have h1 : Turing.TM2.step (finTM2_ListEq Γ).m
              ⟨some .comparaEsq, s, listEqStk Γ [] [] [] []⟩ =
              some ⟨some .comparaDir, { s with esq := none }, listEqStk Γ [] [] [] []⟩ := by
            simp [finTM2_ListEq, listEqM, Turing.TM2.step, Turing.TM2.stepAux,
              listEqStk, update_eq_esquerda]
          have h2 : Turing.TM2.step (finTM2_ListEq Γ).m
              ⟨some .comparaDir, { s with esq := none }, listEqStk Γ [] [] [] []⟩ =
              some ⟨some .emite, { s with esq := none, dir := none, veredito := true },
                listEqStk Γ [] [] [] []⟩ := by
            simp [finTM2_ListEq, listEqM, Turing.TM2.step, Turing.TM2.stepAux,
              listEqStk, update_eq_direita]
          have hdois : StepsN (finTM2_ListEq Γ)
              ⟨some .comparaEsq, s, listEqStk Γ [] [] [] []⟩
              ⟨some .emite, { s with esq := none, dir := none, veredito := true },
                listEqStk Γ [] [] [] []⟩ 2 := by
            simpa using StepsN.step h1 (StepsN.step h2 (StepsN.refl _))
          have hall := hdois.trans_halts (emite_halts Γ _)
          exact ⟨3, by simpa using hall, by omega⟩
      | cons y ys =>
          let s1 : ListEqσ Γ := { s with esq := none, dir := some y, veredito := false }
          have h1 : Turing.TM2.step (finTM2_ListEq Γ).m
              ⟨some .comparaEsq, s, listEqStk Γ [] [] (y :: ys) []⟩ =
              some ⟨some .comparaDir, { s with esq := none }, listEqStk Γ [] [] (y :: ys) []⟩ := by
            simp [finTM2_ListEq, listEqM, Turing.TM2.step, Turing.TM2.stepAux,
              listEqStk, update_eq_esquerda]
          have h2 : Turing.TM2.step (finTM2_ListEq Γ).m
              ⟨some .comparaDir, { s with esq := none }, listEqStk Γ [] [] (y :: ys) []⟩ =
              some ⟨some .limpaEsq, s1, listEqStk Γ [] [] ys []⟩ := by
            simp [finTM2_ListEq, listEqM, Turing.TM2.step, Turing.TM2.stepAux,
              listEqStk, update_eq_direita, s1]
          have hdois : StepsN (finTM2_ListEq Γ)
              ⟨some .comparaEsq, s, listEqStk Γ [] [] (y :: ys) []⟩
              ⟨some .limpaEsq, s1, listEqStk Γ [] [] ys []⟩ 2 := by
            simpa using StepsN.step h1 (StepsN.step h2 (StepsN.refl _))
          have hall := hdois.trans_halts (limpezaIgualdade Γ [] ys s1)
          exact ⟨_, by simpa [s1] using hall, by simp; omega⟩
  | cons x xs ih =>
      intro dir s
      cases dir with
      | nil =>
          let s1 : ListEqσ Γ := { s with esq := some x, dir := none, veredito := false }
          have h1 : Turing.TM2.step (finTM2_ListEq Γ).m
              ⟨some .comparaEsq, s, listEqStk Γ [] (x :: xs) [] []⟩ =
              some ⟨some .comparaDir, { s with esq := some x }, listEqStk Γ [] xs [] []⟩ := by
            simp [finTM2_ListEq, listEqM, Turing.TM2.step, Turing.TM2.stepAux,
              listEqStk, update_eq_esquerda]
          have h2 : Turing.TM2.step (finTM2_ListEq Γ).m
              ⟨some .comparaDir, { s with esq := some x }, listEqStk Γ [] xs [] []⟩ =
              some ⟨some .limpaEsq, s1, listEqStk Γ [] xs [] []⟩ := by
            simp [finTM2_ListEq, listEqM, Turing.TM2.step, Turing.TM2.stepAux,
              listEqStk, update_eq_direita, s1]
          have hdois : StepsN (finTM2_ListEq Γ)
              ⟨some .comparaEsq, s, listEqStk Γ [] (x :: xs) [] []⟩
              ⟨some .limpaEsq, s1, listEqStk Γ [] xs [] []⟩ 2 := by
            simpa using StepsN.step h1 (StepsN.step h2 (StepsN.refl _))
          have hall := hdois.trans_halts (limpezaIgualdade Γ xs [] s1)
          exact ⟨_, by simpa [s1] using hall, by simp; omega⟩
      | cons y ys =>
          by_cases hxy : x = y
          · subst y
            let s1 : ListEqσ Γ := { s with esq := some x, dir := some x }
            have h1 : Turing.TM2.step (finTM2_ListEq Γ).m
                ⟨some .comparaEsq, s, listEqStk Γ [] (x :: xs) (x :: ys) []⟩ =
                some ⟨some .comparaDir, { s with esq := some x },
                  listEqStk Γ [] xs (x :: ys) []⟩ := by
              simp [finTM2_ListEq, listEqM, Turing.TM2.step, Turing.TM2.stepAux,
                listEqStk, update_eq_esquerda]
            have h2 : Turing.TM2.step (finTM2_ListEq Γ).m
                ⟨some .comparaDir, { s with esq := some x },
                  listEqStk Γ [] xs (x :: ys) []⟩ =
                some ⟨some .comparaEsq, s1, listEqStk Γ [] xs ys []⟩ := by
              simp [finTM2_ListEq, listEqM, Turing.TM2.step, Turing.TM2.stepAux,
                listEqStk, update_eq_direita, s1]
            have hdois : StepsN (finTM2_ListEq Γ)
                ⟨some .comparaEsq, s, listEqStk Γ [] (x :: xs) (x :: ys) []⟩
                ⟨some .comparaEsq, s1, listEqStk Γ [] xs ys []⟩ 2 := by
              simpa using StepsN.step h1 (StepsN.step h2 (StepsN.refl _))
            obtain ⟨n, hrest, hn⟩ := ih ys s1
            have hall := hdois.trans_halts hrest
            exact ⟨2 + n, by simpa using hall, by simp at hn ⊢; omega⟩
          · let s1 : ListEqσ Γ := { s with esq := some x, dir := some y, veredito := false }
            have h1 : Turing.TM2.step (finTM2_ListEq Γ).m
                ⟨some .comparaEsq, s, listEqStk Γ [] (x :: xs) (y :: ys) []⟩ =
                some ⟨some .comparaDir, { s with esq := some x },
                  listEqStk Γ [] xs (y :: ys) []⟩ := by
              simp [finTM2_ListEq, listEqM, Turing.TM2.step, Turing.TM2.stepAux,
                listEqStk, update_eq_esquerda]
            have h2 : Turing.TM2.step (finTM2_ListEq Γ).m
                ⟨some .comparaDir, { s with esq := some x },
                  listEqStk Γ [] xs (y :: ys) []⟩ =
                some ⟨some .limpaEsq, s1, listEqStk Γ [] xs ys []⟩ := by
              simp [finTM2_ListEq, listEqM, Turing.TM2.step, Turing.TM2.stepAux,
                listEqStk, update_eq_direita, s1, hxy]
            have hdois : StepsN (finTM2_ListEq Γ)
                ⟨some .comparaEsq, s, listEqStk Γ [] (x :: xs) (y :: ys) []⟩
                ⟨some .limpaEsq, s1, listEqStk Γ [] xs ys []⟩ 2 := by
              simpa using StepsN.step h1 (StepsN.step h2 (StepsN.refl _))
            have hall := hdois.trans_halts (limpezaIgualdade Γ xs ys s1)
            exact ⟨_, by simpa [s1, hxy] using hall, by simp; omega⟩

/-- Cota linear suficiente para as duas cargas, comparação e limpeza. -/
noncomputable def listEqPoly : Polynomial ℕ := 6 * Polynomial.X + 12

/-- Execução pública da igualdade de duas listas. -/
theorem listEq_execucao (xs ys : List Γ) :
    ∃ n : ℕ,
      HaltsInSteps (finTM2_ListEq Γ) (initCfg (finTM2_ListEq Γ) (parListas Γ xs ys))
        (Turing.haltList (finTM2_ListEq Γ) [decide (xs = ys)]) n ∧
      1 ≤ n ∧ n ≤ listEqPoly.eval (parListas Γ xs ys).length := by
  have he := carregaEsq_steps Γ (ys.map some) xs [] (listEqInit Γ)
  have hd := carregaDir_steps Γ xs.reverse ys []
    { listEqInit Γ with esq := none }
  obtain ⟨n, hc, hn⟩ := compara_halts Γ xs.reverse ys.reverse
    { listEqInit Γ with esq := none, dir := none }
  simp only [List.append_nil, listEqInit] at he hd hc
  have hinit : initCfg (finTM2_ListEq Γ) (parListas Γ xs ys) =
      ⟨some .carregaEsq, listEqInit Γ, listEqStk Γ (parListas Γ xs ys) [] [] []⟩ := by
    unfold initCfg
    congr 1
    funext k
    by_cases h : k = ListEqK.entrada
    · subst k
      simp [parListas, listEqStk]
    · cases k <;> simp_all [listEqStk]
  rw [hinit]
  have hload := (he.trans hd).trans_halts hc
  have hb : decide (xs.reverse = ys.reverse) = decide (xs = ys) := by simp
  rw [hb] at hload
  refine ⟨_, hload, by omega, ?_⟩
  simp only [listEqPoly, Polynomial.eval_add, Polynomial.eval_mul,
    Polynomial.eval_ofNat, Polynomial.eval_X, parListas, List.length_append,
    List.length_map, List.length_cons, List.length_nil] at hn ⊢
  simp only [List.length_reverse] at hn
  omega

/-- O comparador habita o contrato polinomial de TM2. -/
noncomputable def listEq_computableInPolyTime :
    Turing.TM2ComputableInPolyTime (fun p : List Γ × List Γ => parListas Γ p.1 p.2)
      (fun b : Bool => [b])
      (fun p : List Γ × List Γ => decide (p.1 = p.2)) where
  tm := finTM2_ListEq Γ
  inputAlphabet := Equiv.refl _
  outputAlphabet := Equiv.refl _
  time := listEqPoly
  outputsFun p := by
    let hexec := listEq_execucao Γ p.1 p.2
    let n := Classical.choose hexec
    have hn := Classical.choose_spec hexec
    simpa using Classical.choice (saida_no_contrato_do_mathlib (finTM2_ListEq Γ)
      (parListas Γ p.1 p.2) [decide (p.1 = p.2)] n _ hn.1 hn.2.2)

end Fronteira418

#print axioms Fronteira418.compara_halts
#print axioms Fronteira418.listEq_execucao
#print axioms Fronteira418.listEq_computableInPolyTime
