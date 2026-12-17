import TGLExt.OPrazoDoFecho

/-!
# A dobra como condição de leitura (candidato, 15/12/2026)

A dobra de uma letra é a presença das suas duas faces na inscrição: uma cláusula que a
afirma e outra que a nega.

* `toda_seta_nasce_de_uma_dobra`: toda seta do `OFechoTruncado` vem de uma letra dobrada.
* `sem_dobra_nao_ha_seta`, `sem_dobra_a_sucessao_e_a_inscricao`: sem dobra a sucessão não
  inscreve nada (`sucK k n t f = f`).
* `nomeDaDobra`: a palavra que põe em cada posto a face afirmada. `★ sem_dobra_ha_nome`: sem
  dobra e sem cláusula vazia, essa palavra é Nome (escrita em `n` postos, sem busca).
* `sem_nome_ha_dobra`: se não há Nome e a cláusula vazia não está inscrita, alguma letra está
  dobrada.

O que NÃO está aqui: que a dobra na base (os `2n+1` literais) baste para toda fórmula. Onde
a largura cresce, a dobra sobe ao expoente (`OTerceiroLadoNaoFecha`). `AFronteira` segue
`[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.ADobraComoCondicaoDeLeitura

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OFechoComoProjecao
open TGLExt.OFechoTruncado TGLExt.OFechoCompleto TGLExt.OPrazoDoFecho

local notation "Cl" => List (ℕ × Bool)
local notation "Fm" => List (List (ℕ × Bool))

/-- A letra `i` está dobrada em `f`: uma cláusula a afirma e outra a nega. -/
def dobrada (f : Fm) (i : ℕ) : Prop :=
  ∃ C, C ∈ f ∧ (i, true) ∈ C ∧ ∃ D, D ∈ f ∧ (i, false) ∈ D

/-- Nenhuma letra dobrada. -/
def semDobra (f : Fm) : Prop := ∀ i : ℕ, ¬ dobrada f i

/-- Toda seta nasce de uma dobra. -/
theorem toda_seta_nasce_de_uma_dobra (n : ℕ) (f : Fm) (E : Cl) (hE : E ∈ resolventes n f) :
    ∃ i, i < n ∧ dobrada f i := by
  obtain ⟨i, hi, C, hC, hCi, _, D, hD, hDi, _, _⟩ := mem_res_n n f E hE
  exact ⟨i, hi, C, hC, hCi, D, hD, hDi⟩

theorem sem_dobra_nao_ha_seta (n : ℕ) (f : Fm) (h : semDobra f) : resolventes n f = [] := by
  apply List.eq_nil_iff_forall_not_mem.mpr
  intro E hE
  obtain ⟨i, _, hd⟩ := toda_seta_nasce_de_uma_dobra n f E hE
  exact h i hd

theorem sem_dobra_o_passo_para (k n : ℕ) (f : Fm) (h : semDobra f) : passoK k n f = f := by
  show f ++ (resolventes n f).filter (fun C => decide (C.length ≤ k)) = f
  rw [sem_dobra_nao_ha_seta n f h]
  simp

/-- Sem dobra a sucessão é a própria inscrição. -/
theorem sem_dobra_a_sucessao_e_a_inscricao (k n : ℕ) (f : Fm) (h : semDobra f) :
    ∀ t : ℕ, sucK k n t f = f
  | 0 => rfl
  | t + 1 => by
      show passoK k n (sucK k n t f) = f
      rw [sem_dobra_a_sucessao_e_a_inscricao k n f h t, sem_dobra_o_passo_para k n f h]

/-- A face afirmada da letra `i`. -/
def face (f : Fm) (i : ℕ) : Bool := f.any fun C => decide ((i, true) ∈ C)

/-- A palavra que põe em cada posto a face afirmada. -/
def nomeDaDobra (n : ℕ) (f : Fm) : List Bool := (List.range n).map (face f)

theorem nome_le (n : ℕ) (f : Fm) (i : ℕ) (hi : i < n) :
    (nomeDaDobra n f)[i]? = some (face f i) := by
  simp [nomeDaDobra, List.getElem?_map, hi]

/-- ★ Sem dobra e sem cláusula vazia há Nome, e ele se escreve sem busca. -/
theorem sem_dobra_o_nome_esta_escrito (n : ℕ) (f : Fm)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) (hsd : semDobra f) (hv : ([] : Cl) ∉ f) :
    verificaNaFita f (nomeDaDobra n f) = true := by
  refine (ver_sse f _).mpr ?_
  intro C hC
  cases C with
  | nil => exact absurd hC hv
  | cons p T =>
      obtain ⟨i, b⟩ := p
      have hpm : (i, b) ∈ (i, b) :: T := List.mem_cons_self
      have hi : i < n := hlim _ hC (i, b) hpm
      apply cumpre_de_letra _ _ (i, b) hpm
      show (nomeDaDobra n f)[i]? = some b
      rw [nome_le n f i hi]
      congr 1
      cases b with
      | true => exact List.any_eq_true.mpr ⟨_, hC, decide_eq_true hpm⟩
      | false =>
          cases hfa : face f i with
          | false => rfl
          | true =>
              obtain ⟨D, hD, hDi⟩ := List.any_eq_true.mp hfa
              exact absurd ⟨D, hD, of_decide_eq_true hDi, _, hC, hpm⟩ (hsd i)

theorem sem_dobra_ha_nome (n : ℕ) (f : Fm)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) (hsd : semDobra f) (hv : ([] : Cl) ∉ f) :
    satisfazivel f :=
  ⟨nomeDaDobra n f, sem_dobra_o_nome_esta_escrito n f hlim hsd hv⟩

/-- Se não há Nome e a vazia não está inscrita, alguma letra está dobrada. -/
theorem sem_nome_ha_dobra (n : ℕ) (f : Fm)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) (hv : ([] : Cl) ∉ f) (hns : ¬ satisfazivel f) :
    ∃ i, dobrada f i := by
  by_contra h
  exact hns (sem_dobra_ha_nome n f hlim (fun i hi => h ⟨i, hi⟩) hv)

end TGLExt.ADobraComoCondicaoDeLeitura
