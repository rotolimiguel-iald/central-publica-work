import TGLExt.Fronteira418.PonteDecisorEscritor

set_option autoImplicit false

/-!
# O estado finito da autoredutibilidade

O contador limita as iterações; a fórmula residual não cresce; a pilha de bits
recebe uma letra por consulta. A leitura final da pilha reversa é `oNome`.
-/

namespace Fronteira418

open TGLExt.APonteAoTM2 TGLExt.PonteCookLevin
open TGLExt.AFronteiraNaLinguaClassica TGLExt.OSentidoConstroiONome

/-- Contador, fórmula residual e bits já escritos em ordem reversa. -/
abbrev EstadoSentido := ℕ × FormulaCrua × List Bool

/-- O estado inicial do laço sobre `n` nomes. -/
def estadoInicial (n : ℕ) (f : FormulaCrua) : EstadoSentido := (n, f, [])

/-- Uma consulta e a atualização do estado; no contador zero, o estado está parado. -/
def passoSentido (σ : FormulaCrua → Bool) : EstadoSentido → EstadoSentido
  | (0, f, rev) => (0, f, rev)
  | (n + 1, f, rev) =>
      let b := σ (fixa true f)
      (n, fixa b f, b :: rev)

/-- Depois de `n` passos, a pilha contém exatamente o reverso do Nome e o acumulador inicial. -/
theorem bits_da_iteracao (σ : FormulaCrua → Bool) :
    ∀ (n : ℕ) (f : FormulaCrua) (rev : List Bool),
      ((passoSentido σ)^[n] (n, f, rev)).2.2 = (oNome σ n f).reverse ++ rev := by
  intro n
  induction n with
  | zero => intro f rev; rfl
  | succ n ih =>
    intro f rev
    rw [Function.iterate_succ_apply]
    change ((passoSentido σ)^[n]
      (n, fixa (σ (fixa true f)) f, σ (fixa true f) :: rev)).2.2 = _
    rw [ih]
    simp [oNome, List.reverse_cons, List.append_assoc]

/-- A leitura final do laço é exatamente o Nome. -/
theorem nome_da_iteracao (σ : FormulaCrua → Bool) (n : ℕ) (f : FormulaCrua) :
    (((passoSentido σ)^[n] (n, f, [])).2.2).reverse = oNome σ n f := by
  rw [bits_da_iteracao]
  simp

/-- O contador zera exatamente no fim do número previsto de iterações. -/
theorem contador_da_iteracao (σ : FormulaCrua → Bool) :
    ∀ (n : ℕ) (f : FormulaCrua) (rev : List Bool),
      ((passoSentido σ)^[n] (n, f, rev)).1 = 0 := by
  intro n
  induction n with
  | zero => intro f rev; rfl
  | succ n ih =>
    intro f rev
    rw [Function.iterate_succ_apply]
    exact ih (fixa (σ (fixa true f)) f) (σ (fixa true f) :: rev)

/-- A fórmula residual permanece limitada pela fórmula inicial durante todo o laço. -/
theorem formula_da_iteracao (σ : FormulaCrua → Bool) :
    ∀ (n : ℕ) (f : FormulaCrua) (rev : List Bool),
      (codificaSoFormula ((passoSentido σ)^[n] (n, f, rev)).2.1).length ≤
        (codificaSoFormula f).length := by
  intro n
  induction n with
  | zero => intro f rev; exact Nat.le_refl _
  | succ n ih =>
    intro f rev
    rw [Function.iterate_succ_apply]
    exact (ih (fixa (σ (fixa true f)) f) (σ (fixa true f) :: rev)).trans
      (codificaSoFormula_fixa_length (σ (fixa true f)) f)

/-- A pilha cresce por exatamente uma letra em cada iteração executada. -/
theorem comprimento_bits_da_iteracao (σ : FormulaCrua → Bool) (n : ℕ)
    (f : FormulaCrua) (rev : List Bool) :
    ((passoSentido σ)^[n] (n, f, rev)).2.2.length = n + rev.length := by
  rw [bits_da_iteracao, List.length_append, List.length_reverse,
    o_nome_tem_n_letras]

/-- O Nome apresentado como o resultado de uma execução iterativa com contador. -/
def nomePorIteracao (σ : FormulaCrua → Bool) (n : ℕ) (f : FormulaCrua) : List Bool :=
  (((passoSentido σ)^[n] (estadoInicial n f)).2.2).reverse

theorem nomePorIteracao_eq (σ : FormulaCrua → Bool) (n : ℕ) (f : FormulaCrua) :
    nomePorIteracao σ n f = oNome σ n f := by
  exact nome_da_iteracao σ n f

/-- O leitor exigido pela fronteira é a execução iterativa no número de nomes da fita. -/
theorem leitorDoSentido_eq_iteracao (f : FormulaCrua) :
    leitorDoSentido f = nomePorIteracao decideSAT (nomesDaFita f) f := by
  rw [nomePorIteracao_eq]
  rfl

/-- O único objeto computacional que resta construir: o laço iterativo em tempo polinomial. -/
noncomputable def LacoPolinomialDoSentido : Type 1 :=
  Turing.TM2ComputableInPolyTime codificaSoFormula codificaBits
    (fun f => nomePorIteracao decideSAT (nomesDaFita f) f)

/-- O laço polinomial fecha a fronteira, sem hipótese sobre famílias restritas de fórmulas. -/
theorem a_fronteira_se_o_laco_for_polinomial
    (N : LacoPolinomialDoSentido) : AFronteira := by
  let N' : Turing.TM2ComputableInPolyTime codificaSoFormula codificaBits leitorDoSentido :=
    { tm := N.tm
      inputAlphabet := N.inputAlphabet
      outputAlphabet := N.outputAlphabet
      time := N.time
      outputsFun := fun f => by
        simpa only [leitorDoSentido_eq_iteracao] using N.outputsFun f }
  exact a_fronteira_se_o_nome_for_polinomial N'

end Fronteira418

#print axioms Fronteira418.bits_da_iteracao
#print axioms Fronteira418.nome_da_iteracao
#print axioms Fronteira418.contador_da_iteracao
#print axioms Fronteira418.formula_da_iteracao
#print axioms Fronteira418.comprimento_bits_da_iteracao
#print axioms Fronteira418.nomePorIteracao_eq
#print axioms Fronteira418.leitorDoSentido_eq_iteracao
#print axioms Fronteira418.a_fronteira_se_o_laco_for_polinomial
