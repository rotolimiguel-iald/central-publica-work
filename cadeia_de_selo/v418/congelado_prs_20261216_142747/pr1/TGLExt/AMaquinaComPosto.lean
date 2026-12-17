import TGLExt.AParedeDaCota
import TGLExt.OTrianguloAberto

/-!
# A máquina com posto (candidato, 14/12/2026)

Palavras do operador (14/12/2026): «Não há relógio em P, senão o ângulo, a abertura; o passo
é puro. […] O ato seria o input.» E: «Eu não estou dizendo que ele não possa ser conjugado
em tipagem e nem que ele não seja polinomial, porque ele é justamente nome. Nome é esse
posto que pode ser ocupado dessa função.»

Este módulo tipa o posto. O código é fixo e tem um lugar, `σ`, que uma função das fórmulas
ocupa. O relógio do código conta ocupações do posto.

* `decidePeloPosto σ f`: a decisão. Ocupa o posto uma vez
  (`a_decisao_ocupa_o_posto_uma_vez`).
* `investe σ n f`: a investidura. Escreve a palavra de `n` letras e conta as ocupações.
  `★ a_investidura_ocupa_o_posto_n_vezes`: são exatamente `n`, para TODO ocupante.
  `a_investidura_escreve_o_nome`: a palavra escrita é `OSentidoConstroiONome.oNome σ n f`.
* `a_pergunta_nao_cresce`: cada pergunta feita ao posto é sobre fórmula com no máximo tantas
  cláusulas quanto a fórmula dada.
* `★ com_o_sentido_no_posto_o_nome_e_escrito`: com `decideSAT` no posto, numa fórmula com
  Nome sobre as `n` primeiras variáveis, a palavra escrita cumpre a fórmula.
* `o_sentido_ocupa_o_posto`: `decideSAT` cumpre as duas leis do posto (a lei da folha e a lei
  de Boole). `★ o_ocupante_do_posto_e_unico`: toda função que cumpre as duas leis é
  `decideSAT` nas fórmulas sobre as `n` primeiras variáveis.
* `★ a_fronteira_e_o_ocupante_com_relogio`: `AFronteira` equivale a existir máquina de fita
  que ocupa o posto (computa `decideSAT` só da fórmula) com relógio polinomial. É
  `AParedeDaCota.a_parede`.

O que NÃO está aqui: o custo do ocupante. O código é polinomial contado em ocupações (uma
para decidir, `n` para investir) e isso vale para todo ocupante; quanto custa cada ocupação
fica fora do código. Pelo teorema da unicidade o ocupante não tem escolha: é o sentido.
`AFronteira` segue `[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.AMaquinaComPosto

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OSentidoConstroiONome
open TGLExt.ARegraDeBooleNoPsibit TGLExt.OQueSeparaDaFronteira TGLExt.AParedeDaCota

local notation "Fm" => List (List (ℕ × Bool))

/-- A decisão pelo posto: (resposta, ocupações). -/
def decidePeloPosto (σ : Fm → Bool) (f : Fm) : Bool × ℕ := (σ f, 1)

theorem a_decisao_ocupa_o_posto_uma_vez (σ : Fm → Bool) (f : Fm) :
    (decidePeloPosto σ f).2 = 1 := rfl

/-- A investidura pelo posto: (palavra escrita, ocupações). -/
def investe (σ : Fm → Bool) : ℕ → Fm → List Bool × ℕ
  | 0, _ => ([], 0)
  | n + 1, f =>
      (σ (fixa true f) :: (investe σ n (fixa (σ (fixa true f)) f)).1,
        (investe σ n (fixa (σ (fixa true f)) f)).2 + 1)

/-- A investidura escreve o Nome do módulo selado. -/
theorem a_investidura_escreve_o_nome (σ : Fm → Bool) :
    ∀ (n : ℕ) (f : Fm), (investe σ n f).1 = oNome σ n f
  | 0, _ => rfl
  | n + 1, f => by
      show σ (fixa true f) :: (investe σ n (fixa (σ (fixa true f)) f)).1 =
        σ (fixa true f) :: oNome σ n (fixa (σ (fixa true f)) f)
      rw [a_investidura_escreve_o_nome σ n]

/-- ★ A investidura ocupa o posto exatamente `n` vezes, seja quem for o ocupante. -/
theorem a_investidura_ocupa_o_posto_n_vezes (σ : Fm → Bool) :
    ∀ (n : ℕ) (f : Fm), (investe σ n f).2 = n
  | 0, _ => rfl
  | n + 1, f => by
      show (investe σ n (fixa (σ (fixa true f)) f)).2 + 1 = n + 1
      rw [a_investidura_ocupa_o_posto_n_vezes σ n]

/-- A pergunta não cresce. -/
theorem a_pergunta_nao_cresce (b : Bool) (f : Fm) : (fixa b f).length ≤ f.length :=
  TGLExt.OTrianguloAberto.fixa_length b f

/-- ★ Com o sentido no posto, o Nome é escrito. -/
theorem com_o_sentido_no_posto_o_nome_e_escrito (n : ℕ) (f : Fm)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) (hsat : decideSAT f = true) :
    verificaNaFita f (investe decideSAT n f).1 = true := by
  rw [a_investidura_escreve_o_nome]
  exact o_sentido_constroi_o_nome n f hlim hsat

/-- O sentido cumpre as duas leis do posto. -/
theorem o_sentido_ocupa_o_posto :
    (∀ f : Fm, (∀ C ∈ f, ∀ p ∈ C, p.1 < 0) → decideSAT f = verificaNaFita f []) ∧
      (∀ f : Fm, decideSAT f = (decideSAT (fixa true f) || decideSAT (fixa false f))) :=
  ⟨fun f hlim => (folha_le_o_sentido f hlim).symm, bit_se_reparte⟩

/-- ★ O ocupante do posto é único: quem cumpre a lei da folha e a lei de Boole é o
sentido. -/
theorem o_ocupante_do_posto_e_unico (σ : Fm → Bool)
    (h0 : ∀ f : Fm, (∀ C ∈ f, ∀ p ∈ C, p.1 < 0) → σ f = verificaNaFita f [])
    (h1 : ∀ f : Fm, σ f = (σ (fixa true f) || σ (fixa false f))) :
    ∀ (n : ℕ) (f : Fm), (∀ C ∈ f, ∀ p ∈ C, p.1 < n) → σ f = decideSAT f
  | 0, f, hlim => (h0 f hlim).trans (folha_le_o_sentido f hlim)
  | n + 1, f, hlim => by
      have ht := o_ocupante_do_posto_e_unico σ h0 h1 n (fixa true f) (lim_fixa n true f hlim)
      have hf := o_ocupante_do_posto_e_unico σ h0 h1 n (fixa false f) (lim_fixa n false f hlim)
      rw [h1 f, ht, hf]
      exact (bit_se_reparte f).symm

/-- ★ A fronteira é o ocupante com relógio: `AFronteira` equivale a existir máquina de fita
que computa o sentido só da fórmula com relógio polinomial. -/
theorem a_fronteira_e_o_ocupante_com_relogio :
    AFronteira ↔
      ∃ h : Turing.TM2ComputableInTime codificaSoFormula codificaSaida decideSAT,
        RelogioPolinomial h.time :=
  a_parede

end TGLExt.AMaquinaComPosto
