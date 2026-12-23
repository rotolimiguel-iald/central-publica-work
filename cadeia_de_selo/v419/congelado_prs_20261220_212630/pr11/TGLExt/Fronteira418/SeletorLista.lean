import TGLExt.Fronteira418.SeletorBool
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.PolyBuilder.Macros

set_option autoImplicit false

/-! Seleção de uma lista por uma guarda, usando somente um laço local verificado. -/

namespace Fronteira418

open CLRS.Chapter34.Turing.PolyBuilder

/-- Guarda, face à qual a célula pertence e valor transportado. -/
abbrev CelulaSelecao (Ω : Type) := Bool × Bool × Ω

/-- Guarda, lista da face verdadeira e lista da face falsa. -/
abbrev EntradaSelecao (Ω : Type) := Bool × List Ω × List Ω

/-- Cada célula traz sua guarda; o tamanho da entrada é apenas linear nas duas listas. -/
def codificaSelecao {Ω : Type} (p : EntradaSelecao Ω) : List (CelulaSelecao Ω) :=
  p.2.1.map (fun x => (p.1, true, x)) ++ p.2.2.map (fun x => (p.1, false, x))

/-- Emite somente as células cuja face coincide com a guarda. -/
def emitSelecao {Ω : Type} (c : CelulaSelecao Ω) : List Ω :=
  if c.1 == c.2.1 then [c.2.2] else []

/-- O corpo local da seleção tem custo unitário por célula. -/
def corpoSelecao (Ω : Type) : LoopBody (CelulaSelecao Ω) Ω where
  emit := emitSelecao
  cost _ := 1
  emit_length_le_cost := by
    rintro ⟨g, face, x⟩
    cases g <;> cases face <;> simp [emitSelecao]

/-- A filtragem local seleciona exatamente uma das duas listas. -/
theorem flatMap_emitSelecao {Ω : Type} (p : EntradaSelecao Ω) :
    (codificaSelecao p).flatMap emitSelecao = if p.1 then p.2.1 else p.2.2 := by
  obtain ⟨g, l, r⟩ := p
  cases g <;> simp [codificaSelecao, emitSelecao, List.flatMap_map]

/-- A codificação não esconde crescimento superlinear. -/
theorem codificaSelecao_length {Ω : Type} (p : EntradaSelecao Ω) :
    (codificaSelecao p).length = p.2.1.length + p.2.2.length := by
  simp [codificaSelecao]

/-- O seletor de listas é computado pelo laço polinomial verificado. -/
noncomputable def seletorListaComputableInPolyTime {Ω : Type} [Fintype Ω] :
    Turing.TM2ComputableInPolyTime (codificaSelecao (Ω := Ω)) id
      (fun (p : EntradaSelecao Ω) => if p.1 then p.2.1 else p.2.2) := by
  let B := boundedLoop_computableInPolyTime (corpoSelecao Ω)
  exact
    { tm := B.tm
      inputAlphabet := B.inputAlphabet
      outputAlphabet := B.outputAlphabet
      time := B.time
      outputsFun := fun p => by
        simpa only [corpoSelecao, flatMap_emitSelecao, id_eq] using
          B.outputsFun (codificaSelecao p) }

/-- Uma célula de guarda `(g, none)` ou de dados `(face, some x)`. -/
abbrev PacoteSelecao (Ω : Type) := Bool × Option Ω

/-- A guarda aparece uma única vez; cada dado traz apenas sua própria face. -/
def codificaPacote {Ω : Type} (p : EntradaSelecao Ω) : List (PacoteSelecao Ω) :=
  [(p.1, none)] ++ p.2.1.map (fun x => (true, some x)) ++
    p.2.2.map (fun x => (false, some x))

/-- Apenas o par guarda–dado pode emitir, e somente quando a face coincide. -/
def emitPacote {Ω : Type} (par : PacoteSelecao Ω × PacoteSelecao Ω) : List Ω :=
  match par.1.2, par.2.2 with
  | none, some x => if par.1.1 == par.2.1 then [x] else []
  | _, _ => []

/-- O corpo do laço aninhado também tem custo no máximo unitário. -/
def corpoPacote (Ω : Type) : LoopBody (PacoteSelecao Ω × PacoteSelecao Ω) Ω where
  emit := emitPacote
  cost _ := 1
  emit_length_le_cost := by
    rintro ⟨⟨g, go⟩, ⟨face, x⟩⟩
    cases go <;> cases x <;> cases g <;> cases face <;> simp [emitPacote]

theorem flatMap_vazio {α Ω : Type} (l : List α) :
    (l.flatMap fun _ => ([] : List Ω)) = [] := by
  induction l <;> simp_all

/-- O laço aninhado seleciona exatamente uma lista, sem repetir a guarda nos dados. -/
theorem nestedLoopOutput_corpoPacote {Ω : Type} (p : EntradaSelecao Ω) :
    nestedLoopOutput (corpoPacote Ω) (codificaPacote p) = if p.1 then p.2.1 else p.2.2 := by
  obtain ⟨g, l, r⟩ := p
  cases g <;> simp [nestedLoopOutput, codificaPacote, corpoPacote, emitPacote,
    List.flatMap_map, flatMap_vazio]

/-- O pacote tem uma célula a mais que a soma das duas listas. -/
theorem codificaPacote_length {Ω : Type} (p : EntradaSelecao Ω) :
    (codificaPacote p).length = 1 + p.2.1.length + p.2.2.length := by
  simp [codificaPacote]
  omega

/-- Seleção por pares guarda–dado, com relógio polinomial verificado. -/
noncomputable def seletorPacoteComputableInPolyTime {Ω : Type} [Fintype Ω] :
    Turing.TM2ComputableInPolyTime (codificaPacote (Ω := Ω)) id
      (fun (p : EntradaSelecao Ω) => if p.1 then p.2.1 else p.2.2) := by
  let B := nestedLoop_computableInPolyTime (corpoPacote Ω)
  exact
    { tm := B.tm
      inputAlphabet := B.inputAlphabet
      outputAlphabet := B.outputAlphabet
      time := B.time
      outputsFun := fun p => by
        simpa only [nestedLoopOutput_corpoPacote, id_eq] using
          B.outputsFun (codificaPacote p) }

end Fronteira418

#print axioms Fronteira418.seletorListaComputableInPolyTime
#print axioms Fronteira418.seletorPacoteComputableInPolyTime
