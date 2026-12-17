import TGLExt.AEstrela

/-!
# O nome próprio: NOME = NOME cai; Nome = quem ocupa o posto fica (candidato, 14/12/2026)

Palavras do operador (14/12/2026): «Quando NOME=NOME isto é = (1=0=F). Quando Nome=quem
ocupa o posto? (1=1=V).»

Este módulo tipa duas regras gerais sobre a primeira letra das fórmulas da casa.

* `★ o_nome_que_so_diz_nome_sai`: a cláusula que traz a letra e a sua negação (a letra
  apoiada só em si mesma) sai da fórmula sem mudar o sentido.
* `★ a_letra_sem_oposto_e_lida_de_graca`: se nenhuma cláusula traz o oposto de `b` na
  primeira letra, o sentido da fórmula é o sentido da leitura `b`. O posto é ocupado sem
  custo.
* `em_oito_nenhuma_das_duas_regras_fala`: nos oito triângulos de `OTrianguloAberto.oito`,
  nenhuma cláusula traz a letra e a sua negação, e a primeira letra aparece dos dois lados.
  As duas regras param aí, e `oito` não tem Nome (`OTrianguloAberto.oito_nao_tem_nome`).

A leitura «Nome = quem ocupa o posto» como operação já está selada: é `fixa`, com
`OSentidoConstroiONome.formula_fixada`.

O que NÃO está aqui: cota. As duas regras são corretas em toda fórmula e são locais (olham
só as cláusulas), mas não são completas. `AFronteira` segue `[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.ONomeProprio

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OSentidoConstroiONome
open TGLExt.OSeparadorDoGrafo TGLExt.OTrianguloAberto

/-- ★ O nome que só diz nome sai: a cláusula com a letra e a sua negação não muda o
sentido. -/
theorem o_nome_que_so_diz_nome_sai (C : List (ℕ × Bool)) (f : List (List (ℕ × Bool)))
    (hT : (0, true) ∈ C) (hF : (0, false) ∈ C) :
    satisfazivel (C :: f) ↔ satisfazivel f := by
  have ht : (C.any fun p => p.1 == 0 && p.2 == true) = true :=
    List.any_eq_true.mpr ⟨(0, true), hT, rfl⟩
  have hf : (C.any fun p => p.1 == 0 && p.2 == false) = true :=
    List.any_eq_true.mpr ⟨(0, false), hF, rfl⟩
  have et : fixa true (C :: f) = fixa true f := by simp only [fixa, if_pos ht]
  have ef : fixa false (C :: f) = fixa false f := by simp only [fixa, if_pos hf]
  have h1 := sentido_se_reparte (C :: f)
  rw [et, ef] at h1
  exact h1.trans (sentido_se_reparte f).symm

/-- ★ A letra sem oposto é lida de graça: se nenhuma cláusula traz `(0, !b)`, o sentido da
fórmula é o sentido da leitura `b`. -/
theorem a_letra_sem_oposto_e_lida_de_graca (b : Bool) (f : List (List (ℕ × Bool)))
    (hp : ∀ C ∈ f, (0, !b) ∉ C) :
    satisfazivel f ↔ satisfazivel (fixa b f) := by
  constructor
  · rintro ⟨bs, h⟩
    cases bs with
    | nil =>
        have hf := palavra_vazia_so_le_formula_vazia f h
        rw [hf]
        exact ⟨[], rfl⟩
    | cons c t =>
        have hlit : ∀ C ∈ f, ∀ p ∈ C, (c :: t)[p.1]? = some p.2 → (b :: t)[p.1]? = some p.2 := by
          intro C hC p hpC hu
          obtain ⟨k, s⟩ := p
          cases k with
          | zero =>
              have hs : c = s := Option.some.inj hu
              by_cases hcb : c = b
              · rw [← hs, hcb]
                rfl
              · have hc : c = !b := by
                  cases c <;> cases b <;> simp at hcb ⊢
                rw [← hs, hc] at hpC
                exact absurd hpC (hp C hC)
          | succ k => exact hu
        have h2 := verifica_mono f (c :: t) (b :: t) hlit h
        rw [formula_fixada] at h2
        exact ⟨t, h2⟩
  · rintro ⟨bs, h⟩
    exact ⟨b :: bs, by rw [formula_fixada]; exact h⟩

/-- Em `oito` nenhuma das duas regras fala: não há cláusula com a letra e a sua negação, e a
primeira letra aparece dos dois lados. -/
theorem em_oito_nenhuma_das_duas_regras_fala :
    (∀ C ∈ oito, ¬ ((0, true) ∈ C ∧ (0, false) ∈ C)) ∧
      (∃ C ∈ oito, (0, true) ∈ C) ∧ (∃ C ∈ oito, (0, false) ∈ C) := by
  decide

end TGLExt.ONomeProprio
