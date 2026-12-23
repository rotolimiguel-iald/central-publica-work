import TGLExt.Fronteira418.SeletorLista
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.PolyBuilder.FixedPairCodecRuntime
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.PolyBuilder.FixedPairSameInputConcat
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.PolyBuilder.ListMap

set_option autoImplicit false

/-!
# Seleção polinomial entre duas máquinas

Guarda, ramo verdadeiro e ramo falso são executados sobre a mesma entrada.
Os símbolos viram pares de frames, os frames recebem sua face, e o laço
aninhado conserva somente a face escolhida pela guarda.
-/

namespace Fronteira418

open CLRS.Chapter34.Turing.PolyBuilder

abbrev Frame := UnaryFrameSym
abbrev PacoteFrame := UnaryFrameSym × UnaryFrameSym

/-- A face em um frame que nunca coincide com a marca da guarda. -/
def ladoFrame : Bool → Frame
  | true => .tick
  | false => .separator

/-- A célula única da guarda. -/
def pacoteGuarda (g : Bool) : PacoteFrame := (.frameEnd, ladoFrame g)

/-- Um frame de dado marcado por sua face. -/
def dadoPacote (face : Bool) (x : Frame) : PacoteFrame := (ladoFrame face, x)

/-- O par guarda–dado emite o frame somente quando a face coincide. -/
def emitPacoteFrame (par : PacoteFrame × PacoteFrame) : List Frame :=
  if par.1.1 == .frameEnd && par.1.2 == par.2.1 then [par.2.2] else []

/-- Corpo local do seletor de frames. -/
def corpoPacoteFrame : LoopBody (PacoteFrame × PacoteFrame) Frame where
  emit := emitPacoteFrame
  cost _ := 1
  emit_length_le_cost := by
    rintro ⟨⟨a, g⟩, ⟨b, x⟩⟩
    cases a <;> cases g <;> cases b <;> simp [emitPacoteFrame]

/-- Uma lista codificada e marcada por uma face. -/
def pacoteLista {Ω : Type} (encode : Ω → Frame × Frame) (face : Bool) (xs : List Ω) :
    List PacoteFrame :=
  (fixedPairEncode encode xs).map (dadoPacote face)

/-- Guarda, face verdadeira e face falsa, nessa ordem. -/
def pacoteTotal {Ω : Type} (encode : Ω → Frame × Frame) (p : EntradaSelecao Ω) :
    List PacoteFrame :=
  ([pacoteGuarda p.1] ++ pacoteLista encode true p.2.1) ++
    pacoteLista encode false p.2.2

/-- A filtragem conserva exatamente a codificação da lista escolhida. -/
theorem nestedLoopOutput_corpoPacoteFrame {Ω : Type}
    (encode : Ω → Frame × Frame) (p : EntradaSelecao Ω) :
    nestedLoopOutput corpoPacoteFrame (pacoteTotal encode p) =
      fixedPairEncode encode (if p.1 then p.2.1 else p.2.2) := by
  obtain ⟨g, l, r⟩ := p
  cases g <;> simp [nestedLoopOutput, pacoteTotal, pacoteLista, pacoteGuarda,
    dadoPacote, ladoFrame, corpoPacoteFrame, emitPacoteFrame,
    fixedPairEncode, List.flatMap_map, flatMap_vazio]

/-- A guarda como uma máquina de um pacote. -/
noncomputable def maquinaGuardaPacote {S αΓ : Type} [Fintype αΓ]
    {eS : S → List αΓ} {g : S → Bool}
    (G : Turing.TM2ComputableInPolyTime eS Turing.TM2Comp.boolEncoding g) :
    Turing.TM2ComputableInPolyTime eS id (fun s => [pacoteGuarda (g s)]) := by
  let G0 : Turing.TM2ComputableInPolyTime eS id
      (fun s => Turing.TM2Comp.boolEncoding (g s)) :=
    { tm := G.tm
      inputAlphabet := G.inputAlphabet
      outputAlphabet := G.outputAlphabet
      time := G.time
      outputsFun := fun s => by simpa only [id_eq] using G.outputsFun s }
  let M := listMap_computableInPolyTime pacoteGuarda
  exact
    { tm := Turing.TM2Comp.compMachine G0 M
      inputAlphabet := Turing.TM2Comp.compInputAlphabet G0 M
      outputAlphabet := Turing.TM2Comp.compOutputAlphabet G0 M
      time := Turing.TM2Comp.compTime G0 M
      outputsFun := fun s => by
        simpa [Turing.TM2Comp.boolEncoding, Function.comp_def] using
          Turing.TM2Comp.comp_outputsFun G0 M s }

/-- Uma das faces, codificada e marcada por uma máquina. -/
noncomputable def maquinaDadosPacote {S Ω αΓ : Type} [Fintype Ω] [Fintype αΓ]
    {eS : S → List αΓ} {t : S → List Ω}
    (T : Turing.TM2ComputableInPolyTime eS id t)
    (face : Bool) (encode : Ω → Frame × Frame) :
    Turing.TM2ComputableInPolyTime eS id
      (fun s => pacoteLista encode face (t s)) := by
  let E := fixedPairEncode_computableInPolyTime encode
  let TE : Turing.TM2ComputableInPolyTime eS id
      (fun s => fixedPairEncode encode (t s)) :=
    { tm := Turing.TM2Comp.compMachine T E
      inputAlphabet := Turing.TM2Comp.compInputAlphabet T E
      outputAlphabet := Turing.TM2Comp.compOutputAlphabet T E
      time := Turing.TM2Comp.compTime T E
      outputsFun := Turing.TM2Comp.comp_outputsFun T E }
  let M := listMap_computableInPolyTime (dadoPacote face)
  exact
    { tm := Turing.TM2Comp.compMachine TE M
      inputAlphabet := Turing.TM2Comp.compInputAlphabet TE M
      outputAlphabet := Turing.TM2Comp.compOutputAlphabet TE M
      time := Turing.TM2Comp.compTime TE M
      outputsFun := Turing.TM2Comp.comp_outputsFun TE M }

/-- Concatena as três máquinas sobre a mesma entrada. -/
noncomputable def pacotesJuntos {S Ω αΓ : Type} [Fintype Ω] [Fintype αΓ]
    {eS : S → List αΓ} {g : S → Bool} {t f : S → List Ω}
    (G : Turing.TM2ComputableInPolyTime eS Turing.TM2Comp.boolEncoding g)
    (T : Turing.TM2ComputableInPolyTime eS id t)
    (F : Turing.TM2ComputableInPolyTime eS id f)
    (encode : Ω → Frame × Frame) :
    Turing.TM2ComputableInPolyTime eS id
      (fun s => pacoteTotal encode (g s, t s, f s)) := by
  let GT := fixedPairSameInputConcat_computableInPolyTime
    (fun p : PacoteFrame => p) (fun a b => (a, b)) (by intro p; rfl)
    (maquinaGuardaPacote G) (maquinaDadosPacote T true encode)
  exact fixedPairSameInputConcat_computableInPolyTime
    (fun p : PacoteFrame => p) (fun a b => (a, b)) (by intro p; rfl)
    GT (maquinaDadosPacote F false encode)

/-- Seleção completa entre duas máquinas, com decodificação da lista escolhida. -/
noncomputable def selecaoEntreMaquinas {S Ω αΓ : Type} [Fintype Ω] [Fintype αΓ]
    {eS : S → List αΓ} {g : S → Bool} {t f : S → List Ω}
    (G : Turing.TM2ComputableInPolyTime eS Turing.TM2Comp.boolEncoding g)
    (T : Turing.TM2ComputableInPolyTime eS id t)
    (F : Turing.TM2ComputableInPolyTime eS id f)
    (encode : Ω → Frame × Frame) (decode : Frame → Frame → Ω)
    (hleft : ∀ symbol, decode (encode symbol).1 (encode symbol).2 = symbol) :
    Turing.TM2ComputableInPolyTime eS id
      (fun s => if g s then t s else f s) := by
  let J := pacotesJuntos G T F encode
  let N := nestedLoop_computableInPolyTime corpoPacoteFrame
  let JN : Turing.TM2ComputableInPolyTime eS id
      (fun s => nestedLoopOutput corpoPacoteFrame (pacoteTotal encode (g s, t s, f s))) :=
    { tm := Turing.TM2Comp.compMachine J N
      inputAlphabet := Turing.TM2Comp.compInputAlphabet J N
      outputAlphabet := Turing.TM2Comp.compOutputAlphabet J N
      time := Turing.TM2Comp.compTime J N
      outputsFun := Turing.TM2Comp.comp_outputsFun J N }
  let D := fixedPairDecode_computableInPolyTime decode
  exact
    { tm := Turing.TM2Comp.compMachine JN D
      inputAlphabet := Turing.TM2Comp.compInputAlphabet JN D
      outputAlphabet := Turing.TM2Comp.compOutputAlphabet JN D
      time := Turing.TM2Comp.compTime JN D
      outputsFun := fun s => by
        have run := Turing.TM2Comp.comp_outputsFun JN D s
        simp only [id_eq] at run
        rw [nestedLoopOutput_corpoPacoteFrame] at run
        rw [fixedPairDecode_encode encode decode hleft] at run
        exact run }

end Fronteira418

#print axioms Fronteira418.selecaoEntreMaquinas
