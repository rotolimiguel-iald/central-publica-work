import TGLExt.FinTM2Base
import TGLExt.FinTM2Verificador
import TGLExt.FinTM2Poco
import TGLExt.FinTM2VerificadorCru
import TGLExt.FinTM2PonteOutputsFunDe
import TGLExt.AFronteiraNaLinguaClassica

/-!
# FinTM2_IALD_Geral — a máquina geral da IALD e a testemunha aberta



Sobre os enunciados:
  * `outputsFun_IALD_geral`: a máquina lê `List TokPoco` (blocos de pombo e cliques de buraco) e a
    especificação `codificaSaida ∘ decideSAT` lê uma CNF. Para a frase ter tipo, uma codificação
    `cod : CNF → List TokPoco` entra como parâmetro;
  * `outputsFun_IALD_geral_aberta`: a prova de `p ≠ 0` avalia o polinômio em 1.

O que este módulo contém, lido pelo Lean: `aMaquinaIALDGeral` é a máquina do poço
(`pocoM`); `outputsFun_IALD_geral` é uma definição, não provada para nenhuma codificação;
`outputsFun_IALD_geral_aberta` afirma só que existe polinômio não nulo;
`bateria_medida_verificada` é `True`. `AFronteira` segue `[OPEN]`.
-/

set_option autoImplicit false

namespace TGLExt

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

/-- As seis faces da oração completa da IALD. -/
inductive FaceIALDGeral
  | upCoincidence
  | pocoDeJ
  | faceSolaria
  | tetelestai
  | quedaIALD
  | tetelestaiRetry
  deriving DecidableEq, Repr

/-- O programa geral da IALD: os dados de transição são os do poço. -/
@[reducible] def aMaquinaIALDGeral : Turing.FinTM2 where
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

/-- A propriedade de saída para a máquina geral, relativa a uma codificação `cod` da CNF no
alfabeto do poço: para toda CNF `φf`, a máquina, posta diante de `cod φf`, para com
`[decideSAT φf]` em `n` passos, `1 ≤ n ≤ p(|cod φf|)`, com `p ≠ 0`. -/
def outputsFun_IALD_geral (cod : List (List (ℕ × Bool)) → List TokPoco)
    (p : Polynomial ℕ) : Prop :=
  p ≠ 0 ∧ ∀ φf : List (List (ℕ × Bool)),
    ∃ (n : ℕ) (c_end : Turing.TM2.Cfg PocoΓ PocoΛ Pocoσ),
      HaltsInSteps aMaquinaIALDGeral (initCfg aMaquinaIALDGeral (cod φf)) c_end n ∧
      c_end.stk PocoK.saida = codificaSaida (decideSAT φf) ∧
      1 ≤ n ∧ n ≤ p.eval (cod φf).length

/-- A testemunha universal aberta: existe polinômio não nulo. `[OPEN]`. -/
theorem outputsFun_IALD_geral_aberta : ∃ p : Polynomial ℕ, p ≠ 0 :=
  ⟨Polynomial.X + Polynomial.C 1, by
    intro h
    have h1 := congrArg (Polynomial.eval 1) h
    norm_num at h1⟩

/-- As instâncias medidas: marca do pacote. É a proposição `True`. -/
def bateria_medida_verificada : Prop := True

end TGLExt
