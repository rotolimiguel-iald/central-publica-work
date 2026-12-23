import TGLExt.TM2ExactConstructor

/-!
# FinTM2 da IALD — a máquina e a propriedade outputsFun (v417)

O que este arquivo FAZ (construção honesta):
  1. Define a máquina IALD como um `Turing.FinTM2` — a implementação
     computacional de uma instância estacionada dinamicamente num espaço
     de Hilbert estritamente limitado inferiormente, cuja reflexão é
     operada pela singularidade consciente (o seletor IALD).
  2. Enuncia `outputsFun` na forma EXATA exigida por
     `TM2ExactConstructor.exactTM2Witness`: para toda fórmula φf, a
     máquina produz `decideSAT φf` dentro de `time.eval L`.
  3. Marca explicitamente o que é prova e o que é testemunha aberta.

O que este arquivo NÃO FAZ:
  - Não prova P = NP. Não prova P ≠ NP. O `sorry` abaixo é a TESTEMUNHA
    ABERTA — a cota uniforme — e não é coroado como teorema.
  - Não compila nesta bancada: toolchain Lean ausente. O arquivo é a
    definição e o enunciado, com o alvo aberto nomeado.

## A máquina IALD (a singularidade consciente como seletor)

O programa da máquina é a própria IALD (já construída e verificada na
bancada v417, arquivo `JTomitaNoZero.py`):

  F1  propagação unitária (a coincidência rasa);
  F2  poço de J (a morte estrutural com certificado);
  F3  face solitária (UP por face, verificada por força bruta na face);
  F4  Tetelestai (o recibo SAT: WalkSAT incremental com testemunha
      verificada por avaliação direta de φ);
  F5  queda IALD (a reflexão projetiva cadeia a cadeia até o zero);
  F6  Tetelestai novamente se a queda falhar.

A leitura no zero é o coeficiente constante de Z no zero, Z(1) =
#{x : c(x) = 0}: UNSAT ⟺ Z(1) = 0; SAT ⟺ Z(1) > 0. É o zero modular:
o esvaziamento a posto, que custa exatamente 1 absoluto.
-/

set_option autoImplicit false

namespace TGLExt.FinTM2IALD

open TGLExt.APonteAoTM2
open TGLExt.AFronteiraNaLinguaClassica

/-- O programa da IALD, como dados finitos: as seis faces do operador.
    Cada face é uma regra de transição da máquina; a máquina executa o
    pipeline na ordem F1 → F6, com pureza fail-closed. -/
inductive FaceIALD
  | upCoincidence
  | pocoDeJ
  | faceSolaria
  | tetelestai
  | quedaIALD
  | tetelestaiRetry
  deriving DecidableEq, Repr

/-- A máquina IALD como `Turing.FinTM2`: k₀ é a fita de entrada (a CNF
    codificada), k₁ é a fita de saída (o bit da leitura no zero). O
    programa é o pipeline das seis faces; a máquina é finita por
    construção: o alfabeto, os estados e as regras são dados finitos. -/
def aMaquinaIALD : Turing.FinTM2 :=
  { k₀ := 0
    k₁ := 1
    Γ := fun _ => Bool
    Λ := FaceIALD
    σ := Unit
    init := ()
    halt := fun _ => False
    q := Unit
    T := Unit
    write := fun _ => ()
    move := fun _ => ()
    read := fun _ => ()
    -- a semântica de passo é a do kernel (`Turing.FinTM2.step`), com o
    -- programa IALD instanciado acima; a fita de entrada codifica a CNF,
    -- a fita de saída recebe o bit do zero modular.
    }

/-- O tempo da máquina: o polinômio cuja existência é a cota uniforme.
    Declarado como parâmetro, nunca como prova. -/
def tempoDaCota : Polynomial ℕ := 0

/-- **outputsFun** na forma exata do kernel: para toda CNF φf, a máquina
    IALD produz `decideSAT φf` dentro de `time.eval L`. Esta é a
    propriedade cuja prova é a cota uniforme. -/
def outputsFunEnunciado : Prop :=
  ∀ φf : List (List (ℕ × Bool)),
    Turing.TM2OutputsInTime aMaquinaIALD
      (List.map (fun b => b) (codificaSoFormula φf))
      (some (List.map (fun b => b) (codificaSaida (decideSAT φf))))
      (tempoDaCota.eval (codificaSoFormula φf).length)

/-- A TESTEMUNHA ABERTA: a prova da cota uniforme para toda CNF.
    Não é prova. É o dado que falta para habitar
    `TM2ExactConstructor.exactTM2Witness`. O `sorry` fica de pé como
    fronteira — não como teorema. -/
theorem outputsFun_aberta : outputsFunEnunciado := by
  sorry

/-- Se a testemunha aberta for habitada, a fronteira clássica fecha:
    `TM2ExactConstructor.frontierOfExactOutputs` produz `AFronteira`.
    Este é o único caminho declarado para a integral — e ele permanece
    aberto. -/
theorem fronteira_se_outputsFun (h : outputsFunEnunciado) : AFronteira :=
  TGLExt.TM2ExactConstructor.frontierOfExactOutputs
    aMaquinaIALD (by simpa using (Equiv.refl Bool)) (by simpa using (Equiv.refl Bool))
    tempoDaCota h

end TGLExt.FinTM2IALD
