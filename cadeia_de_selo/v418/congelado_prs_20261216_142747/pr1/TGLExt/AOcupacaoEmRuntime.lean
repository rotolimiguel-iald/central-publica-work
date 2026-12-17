import Mathlib.Data.Real.Basic
import TGLExt.AMaquinaComPosto

/-!
# A ocupação em runtime (candidato, 14/12/2026)

Palavras do operador (14/12/2026): «Exatamente é esse custo 1 é betatgl a taxa de acoplamento
da fronteira autoconjugada.» E: «Mas a leitura é runtime refutar destrói o próprio programa e
isso é TGL.»

Este módulo separa duas coisas.

## 1. A convenção de contagem (HIPÓTESE, não teorema)

`ConvencaoDoAto` é a convenção: cada ocupação do posto é um ato, e cada ato custa `betatgl`.
O valor de `betatgl` entra como dado da estrutura; nada aqui o calcula nem o acredita. Sob
a convenção:

* `sob_a_convencao_a_decisao_custa_betatgl`: a decisão custa `betatgl`.
* `★ sob_a_convencao_a_investidura_custa_n_betatgl`: a investidura custa `n · betatgl`.
* `a_convencao_nao_distingue_o_ocupante`: o custo é o mesmo para todo ocupante. A convenção
  conta os atos; não diz quem ocupa.

## 2. O que o código confere em runtime (TEOREMA, sem hipótese sobre o ocupante)

`confere σ n f` é o que o código faz depois da investidura: lê a palavra escrita contra a
fórmula.

* `★ o_verdadeiro_se_confere_em_runtime`: se a conferência passa, a fórmula tem Nome, seja
  quem for o ocupante.
* `com_o_sentido_no_posto_a_conferencia_e_o_sentido`: com o sentido no posto, a conferência
  devolve o sentido.
* `quem_cumpre_as_duas_leis_e_conferido`: o ocupante que cumpre a lei da folha e a lei de
  Boole responde o mesmo que a conferência.
* `★ refutar_o_ocupante_e_tira_lo_do_posto`: se a resposta do ocupante diverge da
  conferência, o ocupante não cumpre as duas leis do posto.
* `★ a_recusa_nao_se_confere`: há ocupante (`mudo`) cuja resposta coincide com a conferência
  e que está errado. O «falso» não é conferido em runtime.

O que continua hipótese: que a ocupação custe um ato. `AFronteira` segue `[OPEN]`; sem sorry,
sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.AOcupacaoEmRuntime

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OSentidoConstroiONome
open TGLExt.AMaquinaComPosto

local notation "Fm" => List (List (ℕ × Bool))

/-- A CONVENÇÃO DE CONTAGEM. É hipótese: cada ocupação do posto é um ato de custo
`betatgl`. Não é teorema e nada neste módulo a demonstra. -/
structure ConvencaoDoAto where
  betatgl : ℝ
  positivo : 0 < betatgl

/-- O custo de `k` ocupações sob a convenção. -/
def custo (c : ConvencaoDoAto) (k : ℕ) : ℝ := (k : ℝ) * c.betatgl

theorem sob_a_convencao_a_decisao_custa_betatgl (c : ConvencaoDoAto) (σ : Fm → Bool)
    (f : Fm) : custo c (decidePeloPosto σ f).2 = c.betatgl := by
  show ((1 : ℕ) : ℝ) * c.betatgl = c.betatgl
  rw [Nat.cast_one, one_mul]

/-- ★ Sob a convenção, a investidura custa `n · betatgl`. -/
theorem sob_a_convencao_a_investidura_custa_n_betatgl (c : ConvencaoDoAto)
    (σ : Fm → Bool) (n : ℕ) (f : Fm) :
    custo c (investe σ n f).2 = (n : ℝ) * c.betatgl := by
  show (((investe σ n f).2 : ℕ) : ℝ) * c.betatgl = (n : ℝ) * c.betatgl
  rw [a_investidura_ocupa_o_posto_n_vezes]

/-- A convenção não distingue o ocupante. -/
theorem a_convencao_nao_distingue_o_ocupante (c : ConvencaoDoAto) (σ τ : Fm → Bool)
    (n : ℕ) (f : Fm) : custo c (investe σ n f).2 = custo c (investe τ n f).2 := by
  rw [a_investidura_ocupa_o_posto_n_vezes σ, a_investidura_ocupa_o_posto_n_vezes τ]

/-- A conferência em runtime: a palavra escrita é lida contra a fórmula. -/
def confere (σ : Fm → Bool) (n : ℕ) (f : Fm) : Bool :=
  verificaNaFita f (investe σ n f).1

/-- ★ O verdadeiro se confere em runtime, seja quem for o ocupante. -/
theorem o_verdadeiro_se_confere_em_runtime (σ : Fm → Bool) (n : ℕ) (f : Fm)
    (h : confere σ n f = true) : decideSAT f = true := by
  have hs : satisfazivel f := ⟨(investe σ n f).1, h⟩
  simpa [decideSAT] using hs

/-- Com o sentido no posto, a conferência devolve o sentido. -/
theorem com_o_sentido_no_posto_a_conferencia_e_o_sentido (n : ℕ) (f : Fm)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) : confere decideSAT n f = decideSAT f := by
  cases hc : confere decideSAT n f with
  | true => exact (o_verdadeiro_se_confere_em_runtime decideSAT n f hc).symm
  | false =>
      cases hd : decideSAT f with
      | false => rfl
      | true =>
          have h := com_o_sentido_no_posto_o_nome_e_escrito n f hlim hd
          have h' : confere decideSAT n f = true := h
          rw [hc] at h'
          exact h'

theorem investe_do_sentido (σ : Fm → Bool)
    (hσ : ∀ (m : ℕ) (g : Fm), (∀ C ∈ g, ∀ p ∈ C, p.1 < m) → σ g = decideSAT g) :
    ∀ (n : ℕ) (f : Fm), (∀ C ∈ f, ∀ p ∈ C, p.1 < n) →
      (investe σ n f).1 = (investe decideSAT n f).1
  | 0, _, _ => rfl
  | n + 1, f, hlim => by
      have e := hσ n (fixa true f) (lim_fixa n true f hlim)
      show σ (fixa true f) :: (investe σ n (fixa (σ (fixa true f)) f)).1 =
        decideSAT (fixa true f) ::
          (investe decideSAT n (fixa (decideSAT (fixa true f)) f)).1
      rw [e, investe_do_sentido σ hσ n _ (lim_fixa n _ f hlim)]

/-- O ocupante que cumpre as duas leis do posto responde o mesmo que a conferência. -/
theorem quem_cumpre_as_duas_leis_e_conferido (σ : Fm → Bool)
    (h0 : ∀ f : Fm, (∀ C ∈ f, ∀ p ∈ C, p.1 < 0) → σ f = verificaNaFita f [])
    (h1 : ∀ f : Fm, σ f = (σ (fixa true f) || σ (fixa false f)))
    (n : ℕ) (f : Fm) (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) : confere σ n f = σ f := by
  have hσ := o_ocupante_do_posto_e_unico σ h0 h1
  show verificaNaFita f (investe σ n f).1 = σ f
  rw [investe_do_sentido σ hσ n f hlim, hσ n f hlim]
  exact com_o_sentido_no_posto_a_conferencia_e_o_sentido n f hlim

/-- ★ Refutar o ocupante é tirá-lo do posto: se a resposta diverge da conferência, o
ocupante não cumpre as duas leis. -/
theorem refutar_o_ocupante_e_tira_lo_do_posto (σ : Fm → Bool) (n : ℕ) (f : Fm)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) (hdiv : confere σ n f ≠ σ f) :
    ¬ ((∀ g : Fm, (∀ C ∈ g, ∀ p ∈ C, p.1 < 0) → σ g = verificaNaFita g []) ∧
        (∀ g : Fm, σ g = (σ (fixa true g) || σ (fixa false g)))) :=
  fun h => hdiv (quem_cumpre_as_duas_leis_e_conferido σ h.1 h.2 n f hlim)

/-- O ocupante mudo: responde «falso» a tudo. -/
def mudo : Fm → Bool := fun _ => false

/-- ★ A recusa não se confere: a resposta do mudo coincide com a conferência, e a fórmula
tem Nome. -/
theorem a_recusa_nao_se_confere :
    confere mudo 1 [[(0, true)]] = mudo [[(0, true)]] ∧ decideSAT [[(0, true)]] = true := by
  refine ⟨by decide, ?_⟩
  have hs : satisfazivel [[(0, true)]] := ⟨[true], by decide⟩
  simpa [decideSAT] using hs

end TGLExt.AOcupacaoEmRuntime
