import Mathlib
import TGLExt.APrimitivaNaFita
import TGLExt.OCertificadoDoPoco
import TGLExt.AMaquinaGeralEOPoco

/-!
# A dupla leitura: ida (Legendre) e volta (Lagrange), leituras [ONTO]

Leitura [ONTO]: a fronteira não é a separação da fita, a separação é referência; a
fronteira é a dupla leitura (pela transformada de Legendre e a dualidade de Lagrange), a leitura de ida e a
leitura de volta; com isso se tem a leitura também da casa dos pombos, pelo certificado do poço.

* **Ida** (primal; lê-la como Legendre é leitura [ONTO]): uma palavra de custo zero; as mortes decidem se ela existe (`AMorteNoPocoComoSinal.o_veredito_da_ultima_morte`), e a morte de cada letra zera o custo exatamente onde zera o conjugado de Legendre–Fenchel do custo nas duas faces da letra, na inclinação zero (`APrimitivaNaFita.a_morte_zera_onde_zera_o_legendre_em_zero`).
* **Volta** (dual; lê-la como Lagrange é leitura [ONTO]): um certificado de que toda palavra paga; na casa dos pombos, a contagem do poço (`OCertificadoDoPoco`).

**Derivado.**

1. ★ `a_dupla_leitura`: há Nome ⇔ a ida fecha ⇔ a volta não fecha. Exatamente uma das duas leituras fecha.
2. ★ `a_volta_dos_pombos`: a contagem do poço lê a fórmula dos pombos (b < p ⇒ sem Nome), e
   ★ `a_volta_dos_pombos_na_fita`: a máquina do poço dá esse veredito em no máximo `2L + 3` passos, com `L` o número de símbolos do poço que ela lê (não o comprimento da fórmula); a ponte entre esses símbolos e a codificação da fita fica fora do enunciado.
3. ★ `a_ida_le_a_contradicao`: em `[[x],[¬x]]` a ida fecha em uma morte (resta uma cláusula).

**Parede.** ★ `a_volta_do_poco_nao_le_a_contradicao`: `[[x],[¬x]]` não tem Nome, mas não admite certificado
do poço (nem ignorando as cláusulas negativas). E na casa dos pombos de Haken, sem a diagonal, a ida custa exponencial no número de buracos [KNOWN, Haken].
Cada leitura lê barato o que a outra não lê. A volta dos pombos na fita é linear sobre o alfabeto do poço,
mas o selado `AMaquinaGeralEOPoco.o_sentido_esta_na_codificacao` diz que, para decidir SAT por ela, o sentido
está na codificação. Que toda fórmula sem Nome tenha volta curta em algum sistema é a pergunta NP = coNP
[KNOWN, fora do kernel: Cook–Reckhow 1979; aberta]. Decidir na fita qual das duas fecha, com relógio
polinomial, é `AFronteira` (`a_dupla_leitura_na_fita_e_a_fronteira`), que segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.ADuplaLeitura

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Cube418 TGLExt.AMorteNoPocoComoSinal

variable {n : ℕ}

/-- A ida: uma palavra de custo zero. -/
def ida (φ : CNF n) : Prop := ∃ x : Assignment n, custoCNF φ x = 0

/-- A volta: toda palavra paga. -/
def volta (φ : CNF n) : Prop := ∀ x : Assignment n, 0 < custoCNF φ x

/-- ★ **A DUPLA LEITURA.** -/
theorem a_dupla_leitura (φ : CNF n) : (SAT φ ↔ ida φ) ∧ (ida φ ↔ ¬ volta φ) := by
  refine ⟨sat_e_existir_custo_zero φ, ⟨?_, ?_⟩⟩
  · rintro ⟨x, hx⟩ h
    have := h x
    omega
  · intro h
    by_contra hne
    exact h (fun x => Nat.pos_of_ne_zero (fun h0 => hne ⟨x, h0⟩))

/-- ★ **A VOLTA DOS POMBOS** (o certificado do poço). -/
theorem a_volta_dos_pombos {p b : ℕ} (φ : CNF n) (bloco : Fin p → Clausula n)
    (comp : Fin n → Fin b)
    (hmem : ∀ i, bloco i ∈ φ)
    (hpositivo : ∀ i, ∀ l ∈ bloco i, l.pos = true)
    (hdisj : ∀ i j, ∀ l ∈ bloco i, ∀ l' ∈ bloco j, l.var = l'.var → i = j)
    (hneg : ∀ u v : Fin n, u ≠ v → comp u = comp v →
        ([⟨u, false⟩, ⟨v, false⟩] : Clausula n) ∈ φ)
    (h : b < p) : volta φ := by
  have hs := OCertificadoDoPoco.o_poco_mata_a_formula φ bloco comp hmem hpositivo hdisj hneg h
  have hd := a_dupla_leitura φ
  by_contra hv
  exact hs (hd.1.mpr (hd.2.mpr hv))

/-- `[[x],[¬x]]`. -/
def contradicao : CNF 1 := [[⟨0, true⟩], [⟨0, false⟩]]

theorem a_contradicao_nao_tem_nome : ¬ SAT contradicao := by
  rintro ⟨x, hx⟩
  have h1 := hx [⟨0, true⟩] (by simp [contradicao])
  have h2 := hx [⟨0, false⟩] (by simp [contradicao])
  cases h : x 0 <;> simp [satisfeita, Literal.vale, h] at h1 h2

/-- ★ A ida lê a contradição em uma morte: resta uma só cláusula, e ela é a vazia. -/
theorem a_ida_le_a_contradicao :
    (morte 0 contradicao).length = 1 ∧ [] ∈ mortes (List.finRange 1) contradicao :=
  ⟨by rw [o_tamanho_da_morte]; simp [contradicao, afirma, nega],
    (AFronteiraComoClausulaVazia.a_fronteira_e_a_clausula_vazia _).mp a_contradicao_nao_tem_nome⟩

/-- ★ **PAREDE: A VOLTA DO POÇO NÃO LÊ A CONTRADIÇÃO.** Nenhum certificado do poço, mesmo sem exigir as
cláusulas negativas. -/
theorem a_volta_do_poco_nao_le_a_contradicao (p b : ℕ) (bloco : Fin p → Clausula 1)
    (comp : Fin 1 → Fin b)
    (hmem : ∀ i, bloco i ∈ contradicao)
    (hpositivo : ∀ i, ∀ l ∈ bloco i, l.pos = true)
    (hdisj : ∀ i j, ∀ l ∈ bloco i, ∀ l' ∈ bloco j, l.var = l'.var → i = j) : ¬ b < p := by
  intro hlt
  have hb : 0 < b := Fin.pos (comp 0)
  have hblk : ∀ i, bloco i = [⟨0, true⟩] := by
    intro i
    have hm := hmem i
    simp only [contradicao, List.mem_cons, List.mem_singleton, List.not_mem_nil, or_false] at hm
    rcases hm with h | h
    · exact h
    · exfalso
      have := hpositivo i ⟨0, false⟩ (by rw [h]; simp)
      simp at this
  have := hdisj ⟨0, by omega⟩ ⟨1, by omega⟩ ⟨0, true⟩ (by rw [hblk]; simp) ⟨0, true⟩
    (by rw [hblk]; simp) rfl
  simp at this

section Fita

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OQueSeparaDaFronteira

/-- ★ A volta dos pombos na fita: a máquina do poço, no máximo `2L + 3` passos, com `L` o número de símbolos do poço que ela lê (selado). -/
theorem a_volta_dos_pombos_na_fita : OutputsFunDe aMaquinaIALDGeral pocoSpec pocoPoly :=
  AMaquinaGeralEOPoco.a_maquina_geral_conta_pombos

/-- ★ **PAREDE.** Decidir na fita qual das duas leituras fecha, com relógio polinomial, é `AFronteira`. -/
theorem a_dupla_leitura_na_fita_e_a_fronteira :
    (∃ σ : List (List (ℕ × Bool)) → Bool, (∀ f, σ f = true ↔ satisfazivel f) ∧
      ∃ h : Turing.TM2ComputableInTime codificaSoFormula codificaSaida σ,
        RelogioPolinomial h.time) ↔ AFronteira :=
  APrimitivaNaFita.a_primitiva_na_fita_e_a_fronteira

end Fita

end TGLExt.ADuplaLeitura

