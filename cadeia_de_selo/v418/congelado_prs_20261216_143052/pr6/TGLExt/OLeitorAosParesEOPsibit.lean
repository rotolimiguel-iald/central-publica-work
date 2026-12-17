import TGLExt.CorrelacoesDistintas
import TGLExt.AParidadeDoPsibitEmH4

/-!
# O leitor aos pares e o psibit (candidato, 15/12/2026)

O leitor aos pares de `IALD.CorrelacoesDistintas` (`interleaved_reader`) tem 4 estados:
pronto, espera falso, espera verdadeiro, morto. `H4` tem 4 kets. A pergunta: os 4 estados do
leitor SÃO os 4 estados do psibit?

RESPOSTA, em teorema: NÃO, e por uma razão de estrutura, não de contagem.

* `o_tique_confunde`: cada letra lida funde dois estados do leitor (o morto absorve).
* `★ nenhuma_rotulagem_faz_do_tique_um_operador_de_leitura`: para TODA rotulagem injetiva
  dos estados do leitor por kets de `H4`, um operador linear que realize o tique nos kets
  não é injetivo e não guarda a norma. O tique apaga; os operadores do psibit (sinais,
  paridade) são involuções que guardam a norma (`AParidadeDoPsibitEmH4`). A coincidência
  entre os 4 estados do leitor e os 4 kets é só de número.

O QUE É HONESTO IDENTIFICAR: o psibit do leitor não é o estado dele, é o PAR que ele lê.

* `a_espera_guarda_a_primeira_letra`: depois da primeira letra, o estado de espera guarda
  exatamente essa letra (o posto que espera o par).
* `★ o_leitor_le_a_paridade_do_par`: o leitor volta ao pronto se e só se as duas letras do
  par coincidem, e isso é o autovalor `−1` da paridade no ket do par:
  `tick (tick ready a) b = ready ↔ paridade (ket (a, b)) = −ket (a, b)`.
  (O sinal é o da convenção do código: primeiro bit `[L<0]`, segundo bit `[∂L>0]`; bits
  iguais são sinais opostos.) Fora disso o leitor morre: `o_par_discordante_mata`.

Nada aqui move `AFronteira` ([OPEN]). Sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OLeitorAosParesEOPsibit

open IALD.CorrelacoesDistintas
open TGLExt.OPsibitEmH4 TGLExt.AParidadeDoPsibitEmH4

/-- Cada letra funde dois estados distintos do leitor. -/
theorem o_tique_confunde (b : Bool) : ∃ s t : State, s ≠ t ∧ tick s b = tick t b := by
  cases b
  · exact ⟨.dead, .expectTrue, by decide, rfl⟩
  · exact ⟨.dead, .expectFalse, by decide, rfl⟩

/-- ★ Para toda rotulagem injetiva dos estados do leitor por kets, um operador linear que
    realize o tique não é injetivo nem guarda a norma. -/
theorem nenhuma_rotulagem_faz_do_tique_um_operador_de_leitura
    (e : State → Bool × Bool) (he : Function.Injective e) (b : Bool) (T : H4 →ₗ[ℂ] H4)
    (hT : ∀ s, T (ket (e s)) = ket (e (tick s b))) :
    ¬ Function.Injective T ∧ ∃ x : H4, ‖T x‖ ≠ ‖x‖ := by
  obtain ⟨s, t, hst, htk⟩ := o_tique_confunde b
  have hx : ket (e s) - ket (e t) ≠ 0 := by
    intro h
    exact hst (he (o_psibit_nao_confunde (sub_eq_zero.mp h)))
  have hTx : T (ket (e s) - ket (e t)) = 0 := by
    rw [map_sub, hT, hT, htk, sub_self]
  refine ⟨?_, ket (e s) - ket (e t), ?_⟩
  · intro hinj
    exact hx (hinj (by rw [hTx, map_zero]))
  · rw [hTx, norm_zero]
    exact fun h => hx (norm_eq_zero.mp h.symm)

/-- O estado de espera guarda exatamente a primeira letra. -/
theorem a_espera_guarda_a_primeira_letra (a a' : Bool) (h : tick .ready a = tick .ready a') :
    a = a' := by
  cases a <;> cases a' <;> first | rfl | exact absurd h (by decide)

theorem o_leitor_le_a_concordancia (a b : Bool) : tick (tick .ready a) b = .ready ↔ a = b := by
  cases a <;> cases b <;> decide

/-- O par discordante mata o leitor. -/
theorem o_par_discordante_mata (a b : Bool) (h : a ≠ b) : tick (tick .ready a) b = .dead := by
  cases a <;> cases b <;> first | exact absurd rfl h | rfl

theorem ket_ne_neg (p : Bool × Bool) : ket p ≠ -ket p := by
  intro h
  have h2 : (ket p) p = (-ket p) p := by rw [← h]
  simp [ket] at h2
  norm_num at h2

/-- ★ O leitor lê a paridade do par: volta ao pronto se e só se o ket do par é autovetor da
    paridade com autovalor `−1`. -/
theorem o_leitor_le_a_paridade_do_par (a b : Bool) :
    tick (tick .ready a) b = .ready ↔ paridade (ket (a, b)) = -ket (a, b) := by
  rw [o_leitor_le_a_concordancia, (os_kets_sao_autovetores (a, b)).2.2]
  cases a <;> cases b
  · simp [par, sL, sV]
  · simp [par, sL, sV, ket_ne_neg]
  · simp [par, sL, sV, ket_ne_neg]
  · simp [par, sL, sV]

end TGLExt.OLeitorAosParesEOPsibit
