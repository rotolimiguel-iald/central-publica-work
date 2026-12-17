import TGLExt.OPrazoDoFecho

/-!
# O triângulo aberto em prazo contado (candidato, 15/12/2026)

A hipótese «o truncamento não corta» de `OPrazoDoFecho` é provada aqui para as cláusulas de
dois lados: a seta entre duas cláusulas de largura até 2 tem largura até 2.

* `tira_curta`: tirar da cláusula uma letra que ela traz encurta a cláusula.
* `a_seta_de_dois_lados_tem_dois_lados`: o resolvente de duas cláusulas de largura até 2,
  numa letra que uma afirma e a outra nega, tem largura até 2.
* `no_triangulo_aberto_o_truncamento_nao_corta`.
* `★ o_triangulo_aberto_em_prazo_contado`: para toda fórmula de cláusulas de largura até 2
  sobre `n` postos, a cláusula vazia está na sucessão de número `|f| + (2n + 1)² + 1` do
  fecho de largura 2 se e somente se a fórmula não tem Nome. Sem outra hipótese.

O que NÃO está aqui: o triângulo fechado. Com três lados a seta pode ter quatro
(`OTrianguloAberto.o_quadrilatero_acontece`), e a hipótese deixa de valer. O prazo conta
sucessões, não passos de fita. `AFronteira` segue `[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.ODoisLadosEmPrazo

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OFechoComoProjecao
open TGLExt.OFechoTruncado TGLExt.OFechoCompleto TGLExt.OFechoInteiro TGLExt.OPrazoDoFecho

local notation "Cl" => List (ℕ × Bool)
local notation "Fm" => List (List (ℕ × Bool))

theorem tira_cons_le (i : ℕ) (b : Bool) (p : ℕ × Bool) (C : Cl) :
    (tira i b (p :: C)).length ≤ (tira i b C).length + 1 := by
  unfold tira
  rw [List.filter_cons]
  split
  · simp
  · omega

theorem tira_cons_self (i : ℕ) (b : Bool) (C : Cl) :
    tira i b ((i, b) :: C) = tira i b C := by
  simp [tira, List.filter_cons]

theorem tira_le (i : ℕ) (b : Bool) (C : Cl) : (tira i b C).length ≤ C.length :=
  List.length_filter_le _ C

theorem tira_curta (i : ℕ) (b : Bool) :
    ∀ C : Cl, (i, b) ∈ C → (tira i b C).length + 1 ≤ C.length
  | [], h => by simp at h
  | p :: C, h => by
      by_cases hp : p = (i, b)
      · have e := tira_le i b C
        rw [hp, tira_cons_self, List.length_cons]
        omega
      · have hin : (i, b) ∈ C := by
          rcases List.mem_cons.mp h with h1 | h1
          · exact absurd h1.symm hp
          · exact h1
        have ih := tira_curta i b C hin
        have h2 := tira_cons_le i b p C
        rw [List.length_cons]
        omega

theorem a_seta_de_dois_lados_tem_dois_lados (i : ℕ) (C D : Cl) (hC : C.length ≤ 2)
    (hD : D.length ≤ 2) (hCi : (i, true) ∈ C) (hDi : (i, false) ∈ D) :
    (resolvente i C D).length ≤ 2 := by
  have h1 := tira_curta i true C hCi
  have h2 := tira_curta i false D hDi
  have h3 : (resolvente i C D).length ≤ (tira i true C ++ tira i false D).length :=
    (List.dedup_sublist _).length_le
  rw [List.length_append] at h3
  omega

theorem dois_lados_na_sucessao (n : ℕ) (f : Fm) (hw : ∀ C ∈ f, C.length ≤ 2) :
    ∀ t : ℕ, ∀ C ∈ sucK 2 n t f, C.length ≤ 2
  | 0 => hw
  | t + 1 => by
      intro C hC
      have hC' : C ∈ sucK 2 n t f ++
          (resolventes n (sucK 2 n t f)).filter (fun C => decide (C.length ≤ 2)) := hC
      rcases List.mem_append.mp hC' with h1 | h1
      · exact dois_lados_na_sucessao n f hw t C h1
      · exact of_decide_eq_true (List.mem_filter.mp h1).2

theorem no_triangulo_aberto_o_truncamento_nao_corta (n : ℕ) (f : Fm)
    (hw : ∀ C ∈ f, C.length ≤ 2) :
    ∀ t : ℕ, ∀ E ∈ resolventes n (sucK 2 n t f), E.length ≤ 2 := by
  intro t E hE
  obtain ⟨i, _, C, hC, hCi, _, D, hD, hDi, _, e⟩ := mem_res_n n (sucK 2 n t f) E hE
  have hl := dois_lados_na_sucessao n f hw t
  rw [e]
  exact a_seta_de_dois_lados_tem_dois_lados i C D (hl C hC) (hl D hD) hCi hDi

/-- ★ O triângulo aberto em prazo contado. -/
theorem o_triangulo_aberto_em_prazo_contado (n : ℕ) (f : Fm)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) (hw : ∀ C ∈ f, C.length ≤ 2) :
    ([] : Cl) ∈ sucK 2 n (f.length + (2 * n + 1) ^ 2 + 1) f ↔ ¬ satisfazivel f :=
  a_resposta_em_prazo_contado 2 n f hlim
    (no_triangulo_aberto_o_truncamento_nao_corta n f hw)

end TGLExt.ODoisLadosEmPrazo
