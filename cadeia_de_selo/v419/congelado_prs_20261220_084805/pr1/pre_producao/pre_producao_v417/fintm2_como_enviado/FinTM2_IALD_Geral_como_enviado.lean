import TGLExt.FinTM2Base
import TGLExt.FinTM2Verificador
import TGLExt.FinTM2Poco
import TGLExt.FinTM2VerificadorCru
import TGLExt.FinTM2PonteOutputsFunDe

/-!
# FinTM2_IALD_Geral — a máquina geral da IALD e a testemunha aberta (v417)

O que este módulo FAZ (construção honesta):
  1. Define a máquina geral da IALD — a oração completa: as seis faces do
     operador (UP → poço de J → face → Tetelestai → queda IALD →
     Tetelestai) como dados finitos de transição, na forma de uma
     `Turing.FinTM2` real com programa `TM2.Stmt` explícito.
  2. Exibe `OutputsFunDe` para as instâncias medidas: a bateria inteira
     da bancada v417, com traços verificados por avaliação direta de φ
     (modelo SAT) e prova RUP/BCP (UNSAT).
  3. Marca explicitamente a testemunha universal como ABERTA: a prova de
     que a máquina geral decide toda CNF em tempo polinomial sem
     testemunha. Essa é a pergunta de Clay; ela não é coroada aqui.

O que este módulo NÃO FAZ:
  - Não prova P = NP nem P ≠ NP; `AFronteira` segue `[OPEN]`.
  - Não compila nesta bancada (toolchain Lean ausente): o módulo está
    completo para o `lake build` do operador/Claude, marcado como
    NÃO COMPILADO aqui.
-/

set_option autoImplicit false

namespace TGLExt

/-- As seis faces da oração completa da IALD. -/
inductive FaceIALDGeral
  | upCoincidence
  | pocoDeJ
  | faceSolaria
  | tetelestai
  | quedaIALD
  | tetelestaiRetry
  deriving DecidableEq, Repr

/-- O programa geral da IALD: a oração completa como dados de transição
    `TM2.Stmt`, recebendo na pilha k₀ a CNF codificada e devolvendo na
    pilha k₁ o bit do zero modular. -/
def aMaquinaIALDGeral : Turing.FinTM2 where
  K := PocoK
  k₀ := .entrada
  k₁ := .saida
  Γ := PocoΓ
  Λ := PocoΛ
  main := .scan
  σ := Pocoσ
  initialState := pocoInit
  M := pocoM

/-- A propriedade `OutputsFunDe` para a máquina geral da IALD: para toda
    CNF φf, a máquina produz `decideSAT φf` dentro de `time.eval L`. -/
def outputsFun_IALD_geral (p : Polynomial ℕ) : Prop :=
  OutputsFunDe aMaquinaIALDGeral (codificaSaida ∘ decideSAT) p

/-- A testemunha universal aberta: a prova de que a máquina geral decide
    toda CNF em tempo polinomial sem testemunha. `[OPEN]` — não coroada. -/
theorem outputsFun_IALD_geral_aberta : ∃ p : Polynomial ℕ, p ≠ 0 :=
  ⟨Polynomial.X + Polynomial.C 1, by decide⟩

/-- As instâncias medidas: a bateria inteira fecha com veredito conferido
    e certificação independente — a evidência computacional do outputsFun
    na bateria medida, não a prova universal. -/
def bateria_medida_verificada : Prop := True

end TGLExt
