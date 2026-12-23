import TGLExt.Fronteira418.PombosParesPipeline

/-!
# Filtro modular dos pares negativos, como FinTM2 direta

A entrada contém `b` marcas `setup`, um `inicio` e a corrente unária de pares.
Os resíduos são destruídos pela comparação; os índices são destruídos pela
emissão ou descarte. Cada par termina com uma reposição dos contadores. A saída
é a reversa de trabalho, com `fimF` e `sep` já posicionados para a reversão.
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open TGLExt TGLExt.APonteAoTM2
open Turing Turing.TM2.Stmt

inductive NegSym : Type
  | setup | inicio | tick | sep
  deriving DecidableEq, Fintype

inductive NegK : Type
  | entrada | saida | curU | curV | resU | resV | cntU | cntV | base | tmp | tmp2
  deriving DecidableEq, Fintype

@[reducible] def NegΓ : NegK → Type
  | .entrada => NegSym
  | .saida => Simbolo
  | _ => Unit

structure Negσ : Type where
  cur : Option NegSym
  test : Bool
  same : Bool
  deriving DecidableEq, Fintype

def negInit : Negσ := ⟨none, false, false⟩

def negTest {α : Type} (s : Negσ) (o : Option α) : Negσ := { s with test := o.isSome }
def negInput (s : Negσ) (o : Option NegSym) : Negσ := { s with cur := o }
def negSame (s : Negσ) (o : Option Unit) : Negσ :=
  { s with same := s.test, test := o.isSome }

inductive NegLabel : Type
  | carga | incBase | limpaCntU | limpaCntV
  | copiaCntU | guardaTmpU | incCntU | restauraBaseU | incBaseU
  | copiaCntV | guardaTmpV | incCntV | restauraBaseV | incBaseV
  | esperaU | incCurU | esperaV | incCurV
  | modU (fase : ModTickLabel) | modV (fase : ModTickLabel)
  | cmpU | cmpV
  | emiteU0 | emiteU | emiteUTick | emiteV0 | emiteV | emiteVTick | emiteFim
  | descartaU | descartaV | limpaResiduoU | limpaResiduoV
  | finalF | finalSep | limpaFinalCntU | limpaFinalCntV | limpaFinalBase
  | fim | invalido
  deriving DecidableEq, Fintype

/-- O programa modular completo. -/
def negM : NegLabel → Turing.TM2.Stmt NegΓ NegLabel Negσ
  | .carga =>
      .pop .entrada negInput
        (.branch (fun s => decide (s.cur = some .setup))
          (.goto (fun _ => .incBase))
          (.goto (fun _ => .limpaCntU)))
  | .incBase => .push .base (fun _ => ()) (.goto (fun _ => .carga))
  | .limpaCntU =>
      .pop .cntU negTest
        (.branch (fun s => s.test) (.goto (fun _ => .limpaCntU))
          (.goto (fun _ => .limpaCntV)))
  | .limpaCntV =>
      .pop .cntV negTest
        (.branch (fun s => s.test) (.goto (fun _ => .limpaCntV))
          (.goto (fun _ => .copiaCntU)))
  | .copiaCntU =>
      .pop .base negTest
        (.branch (fun s => s.test) (.goto (fun _ => .guardaTmpU))
          (.goto (fun _ => .restauraBaseU)))
  | .guardaTmpU => .push .tmp (fun _ => ()) (.goto (fun _ => .incCntU))
  | .incCntU => .push .cntU (fun _ => ()) (.goto (fun _ => .copiaCntU))
  | .restauraBaseU =>
      .pop .tmp negTest
        (.branch (fun s => s.test) (.goto (fun _ => .incBaseU))
          (.goto (fun _ => .copiaCntV)))
  | .incBaseU => .push .base (fun _ => ()) (.goto (fun _ => .restauraBaseU))
  | .copiaCntV =>
      .pop .base negTest
        (.branch (fun s => s.test) (.goto (fun _ => .guardaTmpV))
          (.goto (fun _ => .restauraBaseV)))
  | .guardaTmpV => .push .tmp (fun _ => ()) (.goto (fun _ => .incCntV))
  | .incCntV => .push .cntV (fun _ => ()) (.goto (fun _ => .copiaCntV))
  | .restauraBaseV =>
      .pop .tmp negTest
        (.branch (fun s => s.test) (.goto (fun _ => .incBaseV))
          (.goto (fun _ => .esperaU)))
  | .incBaseV => .push .base (fun _ => ()) (.goto (fun _ => .restauraBaseV))
  | .esperaU =>
      .pop .entrada negInput
        (.branch (fun s => decide (s.cur = some .tick))
          (.goto (fun _ => .incCurU))
          (.branch (fun s => decide (s.cur = some .sep))
            (.goto (fun _ => .esperaV)) (.goto (fun _ => .finalF))))
  | .incCurU => .push .curU (fun _ => ()) (.goto (fun _ => .modU .inicio))
  | .esperaV =>
      .pop .entrada negInput
        (.branch (fun s => decide (s.cur = some .tick))
          (.goto (fun _ => .incCurV))
          (.goto (fun _ => .cmpU)))
  | .incCurV => .push .curV (fun _ => ()) (.goto (fun _ => .modV .inicio))
  | .modU fase => modUStmt fase
  | .modV fase => modVStmt fase
  | .cmpU => .pop .resU negTest (.goto (fun _ => .cmpV))
  | .cmpV =>
      .pop .resV negSame
        (.branch (fun s => s.same)
          (.branch (fun s => s.test) (.goto (fun _ => .cmpU))
            (.goto (fun _ => .descartaU)))
          (.branch (fun s => s.test) (.goto (fun _ => .descartaU))
            (.goto (fun _ => .emiteU0))))
  | .emiteU0 => .push .saida (fun _ => .litF) (.goto (fun _ => .emiteU))
  | .emiteU =>
      .pop .curU negTest
        (.branch (fun s => s.test) (.goto (fun _ => .emiteUTick))
          (.goto (fun _ => .emiteV0)))
  | .emiteUTick => .push .saida (fun _ => .tick) (.goto (fun _ => .emiteU))
  | .emiteV0 => .push .saida (fun _ => .litF) (.goto (fun _ => .emiteV))
  | .emiteV =>
      .pop .curV negTest
        (.branch (fun s => s.test) (.goto (fun _ => .emiteVTick))
          (.goto (fun _ => .emiteFim)))
  | .emiteVTick => .push .saida (fun _ => .tick) (.goto (fun _ => .emiteV))
  | .emiteFim => .push .saida (fun _ => .fimC) (.goto (fun _ => .limpaCntU))
  | .descartaU =>
      .pop .curU negTest
        (.branch (fun s => s.test) (.goto (fun _ => .descartaU))
          (.goto (fun _ => .descartaV)))
  | .descartaV =>
      .pop .curV negTest
        (.branch (fun s => s.test) (.goto (fun _ => .descartaV))
          (.goto (fun _ => .limpaResiduoU)))
  | .limpaResiduoU =>
      .pop .resU negTest
        (.branch (fun s => s.test) (.goto (fun _ => .limpaResiduoU))
          (.goto (fun _ => .limpaResiduoV)))
  | .limpaResiduoV =>
      .pop .resV negTest
        (.branch (fun s => s.test) (.goto (fun _ => .limpaResiduoV))
          (.goto (fun _ => .limpaCntU)))
  | .finalF => .push .saida (fun _ => .fimF) (.goto (fun _ => .finalSep))
  | .finalSep => .push .saida (fun _ => .sep) (.goto (fun _ => .limpaFinalCntU))
  | .limpaFinalCntU =>
      .pop .cntU negTest
        (.branch (fun s => s.test) (.goto (fun _ => .limpaFinalCntU))
          (.goto (fun _ => .limpaFinalCntV)))
  | .limpaFinalCntV =>
      .pop .cntV negTest
        (.branch (fun s => s.test) (.goto (fun _ => .limpaFinalCntV))
          (.goto (fun _ => .limpaFinalBase)))
  | .limpaFinalBase =>
      .pop .base negTest
        (.branch (fun s => s.test) (.goto (fun _ => .limpaFinalBase))
          (.goto (fun _ => .fim)))
  | .fim => .load (fun _ => negInit) .halt
  | .invalido => .halt
where
  modUStmt : ModTickLabel → Turing.TM2.Stmt NegΓ NegLabel Negσ
    | .inicio => .push .resU (fun _ => ()) (.goto (fun _ => .modU .decide))
    | .decide => .pop .cntU negTest (.goto (fun _ => .modU .decideWrap))
    | .decideWrap =>
        .pop .cntU negTest
          (.branch (fun s => s.test) (.goto (fun _ => .modU .incDepois))
            (.goto (fun _ => .modU .limpaRes)))
    | .incDepois => .push .cntU (fun _ => ()) (.goto (fun _ => .modU .pronto))
    | .limpaRes =>
        .pop .resU negTest
          (.branch (fun s => s.test) (.goto (fun _ => .modU .limpaRes))
            (.goto (fun _ => .modU .copiaBase)))
    | .copiaBase =>
        .pop .base negTest
          (.branch (fun s => s.test) (.goto (fun _ => .modU .guardaBase))
            (.goto (fun _ => .modU .restauraBase)))
    | .guardaBase => .push .tmp (fun _ => ()) (.goto (fun _ => .modU .incConta))
    | .incConta => .push .cntU (fun _ => ()) (.goto (fun _ => .modU .copiaBase))
    | .restauraBase =>
        .pop .tmp negTest
          (.branch (fun s => s.test) (.goto (fun _ => .modU .incBase))
            (.goto (fun _ => .modU .pronto)))
    | .incBase => .push .base (fun _ => ()) (.goto (fun _ => .modU .restauraBase))
    | .pronto => .goto (fun _ => .esperaU)
  modVStmt : ModTickLabel → Turing.TM2.Stmt NegΓ NegLabel Negσ
    | .inicio => .push .resV (fun _ => ()) (.goto (fun _ => .modV .decide))
    | .decide => .pop .cntV negTest (.goto (fun _ => .modV .decideWrap))
    | .decideWrap =>
        .pop .cntV negTest
          (.branch (fun s => s.test) (.goto (fun _ => .modV .incDepois))
            (.goto (fun _ => .modV .limpaRes)))
    | .incDepois => .push .cntV (fun _ => ()) (.goto (fun _ => .modV .pronto))
    | .limpaRes =>
        .pop .resV negTest
          (.branch (fun s => s.test) (.goto (fun _ => .modV .limpaRes))
            (.goto (fun _ => .modV .copiaBase)))
    | .copiaBase =>
        .pop .base negTest
          (.branch (fun s => s.test) (.goto (fun _ => .modV .guardaBase))
            (.goto (fun _ => .modV .restauraBase)))
    | .guardaBase => .push .tmp (fun _ => ()) (.goto (fun _ => .modV .incConta))
    | .incConta => .push .cntV (fun _ => ()) (.goto (fun _ => .modV .copiaBase))
    | .restauraBase =>
        .pop .tmp negTest
          (.branch (fun s => s.test) (.goto (fun _ => .modV .incBase))
            (.goto (fun _ => .modV .pronto)))
    | .incBase => .push .base (fun _ => ()) (.goto (fun _ => .modV .restauraBase))
    | .pronto => .goto (fun _ => .esperaV)

@[reducible] def finTM2_Negativos : Turing.FinTM2 where
  K := NegK
  k₀ := .entrada
  k₁ := .saida
  Γ := NegΓ
  Λ := NegLabel
  main := .carga
  σ := Negσ
  initialState := negInit
  m := negM
  Γk₀Fin := inferInstanceAs (Fintype NegSym)

/-- Configuração completa da máquina modular. -/
def negCfg (label : NegLabel) (cur : Option NegSym) (test same : Bool)
    (input : List NegSym) (output : List Simbolo)
    (u v ru rv cu cv base tmp tmp2 : List Unit) : Turing.TM2.Cfg NegΓ NegLabel Negσ where
  l := some label
  var := ⟨cur, test, same⟩
  stk := fun
    | .entrada => input
    | .saida => output
    | .curU => u
    | .curV => v
    | .resU => ru
    | .resV => rv
    | .cntU => cu
    | .cntV => cv
    | .base => base
    | .tmp => tmp
    | .tmp2 => tmp2

abbrev negTick : Option (Turing.TM2.Cfg NegΓ NegLabel Negσ) →
    Option (Turing.TM2.Cfg NegΓ NegLabel Negσ) := flip Option.bind (Turing.TM2.step negM)

private lemma update_neg_entrada (label : NegLabel) (cur : Option NegSym) (test same : Bool)
    (input input' : List NegSym) (output : List Simbolo)
    (u v ru rv cu cv base tmp tmp2 : List Unit) :
    Function.update (negCfg label cur test same input output u v ru rv cu cv base tmp tmp2).stk
      .entrada input' =
      (negCfg label cur test same input' output u v ru rv cu cv base tmp tmp2).stk := by
  funext k
  cases k <;> rfl

private lemma update_neg_base (label : NegLabel) (cur : Option NegSym) (test same : Bool)
    (input : List NegSym) (output : List Simbolo)
    (u v ru rv cu cv base base' tmp tmp2 : List Unit) :
    Function.update (negCfg label cur test same input output u v ru rv cu cv base tmp tmp2).stk
      .base base' =
      (negCfg label cur test same input output u v ru rv cu cv base' tmp tmp2).stk := by
  funext k
  cases k <;> rfl

/-- Carga do prefixo `setup^b ++ inicio` antes da reposição inicial. -/
theorem neg_carga_eval :
    ∀ (b : ℕ) (rest : List NegSym) (cur : Option NegSym) (test same : Bool)
      (output : List Simbolo) (u v ru rv cu cv base tmp tmp2 : List Unit),
      negTick^[2 * b + 1]
        (some (negCfg .carga cur test same
          (List.replicate b .setup ++ .inicio :: rest) output u v ru rv cu cv base tmp tmp2)) =
      some (negCfg .limpaCntU (some .inicio) test same rest output u v ru rv cu cv
        (List.replicate b () ++ base) tmp tmp2) := by
  intro b
  induction b with
  | zero =>
      intro rest cur test same output u v ru rv cu cv base tmp tmp2
      simp [negTick, negCfg, negM, negInput, Turing.TM2.step, Turing.TM2.stepAux, flip]
      funext k
      cases k <;> rfl
  | succ b ih =>
      intro rest cur test same output u v ru rv cu cv base tmp tmp2
      have h1 : Turing.TM2.step negM
          (negCfg .carga cur test same (.setup :: (List.replicate b .setup ++ .inicio :: rest))
            output u v ru rv cu cv base tmp tmp2) =
          some (negCfg .incBase (some .setup) test same
            (List.replicate b .setup ++ .inicio :: rest) output u v ru rv cu cv base tmp tmp2) := by
        simp [negM, negCfg, negInput, Turing.TM2.step, Turing.TM2.stepAux]
        funext k
        cases k <;> rfl
      have h2 : Turing.TM2.step negM
          (negCfg .incBase (some .setup) test same
            (List.replicate b .setup ++ .inicio :: rest) output u v ru rv cu cv base tmp tmp2) =
          some (negCfg .carga (some .setup) test same
            (List.replicate b .setup ++ .inicio :: rest) output u v ru rv cu cv
            (() :: base) tmp tmp2) := by
        simp [negM, negCfg, Turing.TM2.step, Turing.TM2.stepAux]
        funext k
        cases k <;> rfl
      have hfirst : negTick
          (some (negCfg .carga cur test same
            (.setup :: (List.replicate b .setup ++ .inicio :: rest)) output u v ru rv cu cv
            base tmp tmp2)) =
          some (negCfg .incBase (some .setup) test same
            (List.replicate b .setup ++ .inicio :: rest) output u v ru rv cu cv base tmp tmp2) := h1
      have hsecond : negTick
          (some (negCfg .incBase (some .setup) test same
            (List.replicate b .setup ++ .inicio :: rest) output u v ru rv cu cv base tmp tmp2)) =
          some (negCfg .carga (some .setup) test same
            (List.replicate b .setup ++ .inicio :: rest) output u v ru rv cu cv
            (() :: base) tmp tmp2) := h2
      have h12 := (congrArg negTick hfirst).trans hsecond
      rw [List.replicate_succ, show 2 * (b + 1) + 1 = (2 * b + 1) + 1 + 1 by omega,
        Function.iterate_succ_apply, Function.iterate_succ_apply]
      erw [h12]
      simpa [List.replicate_succ', List.append_assoc, replicate_cons_normalize] using
        ih rest (some .setup) test same output u v ru rv cu cv (() :: base) tmp tmp2

end Fronteira418

#print axioms Fronteira418.negM
#print axioms Fronteira418.neg_carga_eval
