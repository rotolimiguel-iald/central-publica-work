import TGLExt.OQueSeparaDaFronteira
import TGLExt.ADerivadaEOPolinomio
import TGLExt.ARegraDeBooleNoPsibit
import TGLExt.ACaudaContaOsFalsos

/-!
# A parede da cota (candidato, 14/12/2026)

Palavras do operador (14/12/2026): «eu não quero colocar medida, quero colocar cota, ou é
uma cota (teorema) ou não vale ser mencionado. […] consegue resolver com o que temos ou
desenhar a parede».

Este módulo não fecha a cota. Ele desenha a parede só com teoremas.

**1. A hipótese que falta, isolada.** `a_parede`: `AFronteira` vale se e somente se existe
uma máquina `TM2` que computa `decideSAT` nas codificações da casa com relógio dominado por
um polinômio. É o termo selado `a_fronteira_e_o_relogio`, repetido aqui como o desenho.

**2. O que cada regra tipada dá, e o que ela custa, em teorema.**
* A regra de Boole no psibit é correta para toda fórmula; na forma literal tem `2^n − 1`
  apagamentos (`a_regra_de_boole_le_o_sentido`, `apagamentos_eq`).
* A derivada é bijeção para toda função (`a_derivada_e_a_integral_sao_a_mesma_bijecao`), e
  `★ o_polinomio_da_clausula_cheia`: a fórmula de UMA cláusula com `n` literais tem
  polinômio com `2^n − 1` monômios. Escrever o polinômio é exponencial já numa fórmula de
  tamanho `n`, em qualquer ordem (há uma cláusula só).
* A cauda em `s = 0` conta os falsos e pode valer `2^n` (`a_cauda_no_zero_pode_ser_o_todo`).
* O J é o mesmo para toda fórmula e não distingue sentidos (`o_J_nao_le_o_sentido`).

`★ a_parede_desenhada` junta esses enunciados num termo só.

O que NÃO está aqui: prova de que a máquina de relógio polinomial existe (seria fechar a
cota) nem prova de que não existe (seria a cota inferior geral). As cotas do item 2 são das
regras na forma em que foram tipadas; não são cota inferior para toda máquina. `AFronteira`
segue `[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.AParedeDaCota

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OQueSeparaDaFronteira
open TGLExt.ADerivadaEOPolinomio TGLExt.OJNoZeroEOZeroDeZ

/-! ## 1. A hipótese que falta -/

/-- ★ A parede: a fronteira é exatamente a máquina com relógio polinomial. -/
theorem a_parede :
    AFronteira ↔
      ∃ h : Turing.TM2ComputableInTime codificaSoFormula codificaSaida decideSAT,
        RelogioPolinomial h.time :=
  a_fronteira_e_o_relogio

/-! ## 2. O polinômio de uma cláusula só -/

/-- A leitura «alguma letra é verdadeira». -/
def orF (w : List Bool) : Bool := w.any id

theorem mob_da_constante : ∀ w : List Bool, mob (fun _ => true) w = !(w.any id)
  | [] => by
      rw [mob_nil]
      rfl
  | false :: t => by
      rw [mob_false]
      exact mob_da_constante t
  | true :: t => by
      rw [mob_true]
      exact mob_do_nulo t

theorem mob_da_negacao (a : List Bool → Bool) (w : List Bool) :
    mob (fun v => xor (a v) true) w = xor (mob a w) (!(w.any id)) := by
  have h := mob_e_linear w a (fun _ => true)
  rw [mob_da_constante] at h
  exact h

/-- O polinômio de `orF`: todo monômio não vazio aparece. -/
theorem mob_orF : ∀ w : List Bool, mob orF w = w.any id
  | [] => by
      rw [mob_nil]
      rfl
  | false :: t => by
      rw [mob_false]
      exact mob_orF t
  | true :: t => by
      rw [mob_true]
      have h : (fun u => xor (orF (false :: u)) (orF (true :: u))) =
          fun v => xor (orF v) true := by
        funext u
        rfl
      rw [h, mob_da_negacao, mob_orF t]
      cases t.any id <;> rfl

/-- A derivada só olha as leituras do mesmo comprimento. -/
theorem mob_congr : ∀ (w : List Bool) (a b : List Bool → Bool),
    (∀ u : List Bool, u.length = w.length → a u = b u) → mob a w = mob b w
  | [], a, b, h => by
      rw [mob_nil, mob_nil]
      exact h [] rfl
  | false :: t, a, b, h => by
      rw [mob_false, mob_false]
      apply mob_congr t
      intro u hu
      exact h (false :: u) (by simp [hu])
  | true :: t, a, b, h => by
      rw [mob_true, mob_true]
      apply mob_congr t
      intro u hu
      show xor (a (false :: u)) (a (true :: u)) = xor (b (false :: u)) (b (true :: u))
      rw [h (false :: u) (by simp [hu]), h (true :: u) (by simp [hu])]

theorem conta_cons (b : Bool) (p : List Bool → Bool) : ∀ l : List (List Bool),
    ((l.map (List.cons b)).filter p).length = (l.filter fun t => p (b :: t)).length
  | [] => rfl
  | x :: l => by
      have ih := conta_cons b p l
      by_cases h : p (b :: x) = true <;> simp [List.filter_cons, h, ih]

/-- Quantas leituras de `n` letras têm alguma letra verdadeira. -/
def comLetra (n : ℕ) : ℕ := ((palavras n).filter fun w => w.any id).length

theorem comLetra_succ (n : ℕ) : comLetra (n + 1) = 2 ^ n + comLetra n := by
  unfold comLetra
  show (List.filter (fun w => w.any id)
    ((palavras n).map (List.cons true) ++ (palavras n).map (List.cons false))).length = _
  rw [List.filter_append, List.length_append, conta_cons, conta_cons]
  have h1 : ((palavras n).filter fun t => (true :: t).any id) = palavras n :=
    List.filter_eq_self.mpr (fun t _ => rfl)
  have h2 : (fun t : List Bool => (false :: t).any id) = fun t => t.any id := by
    funext t
    rfl
  rw [h1, h2, a_enumeracao_paga_tudo]

theorem comLetra_eq : ∀ n : ℕ, comLetra n + 1 = 2 ^ n
  | 0 => by
      simp [comLetra, palavras]
  | n + 1 => by
      have ih := comLetra_eq n
      rw [comLetra_succ, pow_succ]
      omega

/-- A cláusula cheia: os `n` primeiros literais, todos positivos. -/
def cheia : ℕ → List (ℕ × Bool)
  | 0 => []
  | n + 1 => (0, true) :: (cheia n).map fun p => (p.1 + 1, p.2)

theorem any_da_cheia : ∀ w : List Bool,
    ((cheia w.length).any fun p => (w[p.1]? == some p.2)) = w.any id
  | [] => rfl
  | b :: t => by
      have ih := any_da_cheia t
      have hc : cheia (b :: t).length =
          (0, true) :: (cheia t.length).map (fun p => (p.1 + 1, p.2)) := rfl
      rw [hc]
      cases b <;> simp [List.any_map, Function.comp_def, ← ih]

/-- A leitura da fórmula de uma cláusula cheia é `orF`. -/
theorem leitura_da_cheia (w : List Bool) : verificaNaFita [cheia w.length] w = orF w := by
  unfold verificaNaFita
  rw [List.all_cons, List.all_nil, Bool.and_true]
  exact any_da_cheia w

/-- ★ O polinômio da fórmula de UMA cláusula com `n` literais tem `2^n − 1` monômios. -/
theorem o_polinomio_da_clausula_cheia (n : ℕ) :
    ((palavras n).filter fun w => mob (verificaNaFita [cheia n]) w).length + 1 = 2 ^ n := by
  have h : ((palavras n).filter fun w => mob (verificaNaFita [cheia n]) w) =
      (palavras n).filter fun w => w.any id := by
    apply List.filter_congr
    intro w hw
    have hl : w.length = n := (mem_palavras n w).mp hw
    rw [← mob_orF w]
    apply mob_congr
    intro u hu
    have hun : u.length = n := hu.trans hl
    rw [← hun]
    exact leitura_da_cheia u
  rw [h]
  exact comLetra_eq n

/-! ## 3. O desenho inteiro -/

/-- ★ A parede desenhada: a hipótese que falta e o que cada regra tipada dá e custa. -/
theorem a_parede_desenhada :
    (AFronteira ↔
      ∃ h : Turing.TM2ComputableInTime codificaSoFormula codificaSaida decideSAT,
        RelogioPolinomial h.time) ∧
    (∀ (n : ℕ) (f : List (List (ℕ × Bool))), (∀ C ∈ f, ∀ p ∈ C, p.1 < n) →
      TGLExt.ARegraDeBooleNoPsibit.arvore n f = decideSAT f) ∧
    (∀ n : ℕ, TGLExt.ARegraDeBooleNoPsibit.apagamentos n + 1 = 2 ^ n) ∧
    (∀ g : List Bool → Bool, mob (mob g) = g) ∧
    (∀ n : ℕ,
      ((palavras n).filter fun w => mob (verificaNaFita [cheia n]) w).length + 1 = 2 ^ n) ∧
    (∀ n : ℕ, TGLExt.OTempoEACauda.cauda (fun _ : Fin n → Bool => 1) 0 = (2 : ℝ) ^ n) ∧
    (∀ n : ℕ, ∃ f g : List (List (ℕ × Bool)),
      jDaCNF n f = jDaCNF n g ∧ decideSAT f = true ∧ decideSAT g = false) :=
  ⟨a_parede, TGLExt.ARegraDeBooleNoPsibit.a_regra_de_boole_le_o_sentido,
    TGLExt.ARegraDeBooleNoPsibit.apagamentos_eq,
    a_derivada_e_a_integral_sao_a_mesma_bijecao, o_polinomio_da_clausula_cheia,
    TGLExt.ACaudaContaOsFalsos.a_cauda_no_zero_pode_ser_o_todo, o_J_nao_le_o_sentido⟩

end TGLExt.AParedeDaCota
