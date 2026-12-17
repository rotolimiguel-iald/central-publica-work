import TGLExt.OPontoDeContradicao

/-!
# O Nome é a borda das mortas (candidato v418, fora do selo)

[INPUT] «havendo ponto de contradição o nome = eu sou nada; e fórmula com nome sem ponto de contradição, porque o
nome na fórmula é o próprio ponto de contradição, porque essa abstração é não autorreferente por natureza».

`hlim` diz que a palavra `u` cobre todas as letras da fórmula.

1. `inteira_viva_ou_morta`: a palavra inteira ou deixa a fórmula vazia ou está morta. Não há terceiro estado.
2. ★ `o_nome_e_a_palavra_que_nao_morre`: a palavra inteira é Nome se e somente se não está morta.
3. ★ `o_nome_e_a_borda_das_mortas`: a palavra inteira é Nome se e somente se nenhum prefixo dela está morto.
   O Nome é dito só pelas mortas.
4. ★ `todo_traco_tem_borda`: para toda fórmula de `n` letras, ou há ponto de contradição em `n` (e nenhum
   Nome), ou há uma palavra de `n` letras sem prefixo morto (o Nome). `sem_nome_o_ponto_chega_em_n`,
   `as_duas_bordas_se_excluem`.

Isto é caracterização. O prazo que ela dá é o de `OPontoDeContradicao` com `d ≤ n`, isto é, `2ⁿ`: nenhum prazo
novo. `AFronteira` segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.ONomeEABordaDasMortas

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OTetoDoCorte TGLExt.OSentidoConstroiONome TGLExt.OTrianguloAberto TGLExt.OResiduoEORelogio
open PaidCut418 Factored418 TGLExt.OAlvoDaCota TGLExt.OTracoDaAOrdem TGLExt.OPontoDeContradicao

/-- Lidas todas as letras, toda cláusula que resta é a vazia. -/
theorem vazias : ∀ (u : List Bool) (f : Fm), (∀ C ∈ f, ∀ p ∈ C, p.1 < u.length) →
    ∀ D ∈ res f u, D = []
  | [], _, h, D, hD =>
      List.eq_nil_iff_forall_not_mem.mpr fun p hp => Nat.not_lt_zero _ (h D hD p hp)
  | b :: u, f, h, D, hD => vazias u (fixa b f) (lim_fixa u.length b f h) D hD

/-- A palavra inteira ou esvazia a fórmula ou está morta. -/
theorem inteira_viva_ou_morta (f : Fm) (u : List Bool)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < u.length) : norm (res f u) = [] ∨ morta f u := by
  have hv := vazias u f hlim
  unfold morta
  generalize res f u = r at hv
  cases r with
  | nil => exact Or.inl norm_vazio
  | cons D g =>
    have hD : D = [] := hv D List.mem_cons_self
    rw [hD]
    exact Or.inr (norm_com_vazia g)

/-- ★ A palavra inteira é Nome se e somente se não está morta. -/
theorem o_nome_e_a_palavra_que_nao_morre (f : Fm) (u : List Bool)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < u.length) :
    verificaNaFita f u = true ↔ ¬ morta f u := by
  constructor
  · intro h hm
    have a := (PaidCut418.accepts_iff f u).mp h
    unfold morta at hm
    rw [a] at hm
    exact List.cons_ne_nil _ _ hm.symm
  · intro h
    rcases inteira_viva_ou_morta f u hlim with a | a
    · exact (PaidCut418.accepts_iff f u).mpr a
    · exact absurd a h

/-- ★ **O NOME É A BORDA DAS MORTAS.** A palavra inteira é Nome se e somente se nenhum prefixo dela está
morto. -/
theorem o_nome_e_a_borda_das_mortas (f : Fm) (u : List Bool)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < u.length) :
    verificaNaFita f u = true ↔ ∀ k, k ≤ u.length → ¬ morta f (u.take k) := by
  rw [o_nome_e_a_palavra_que_nao_morre f u hlim]
  constructor
  · intro h k _ hm
    have t := a_contradicao_e_definitiva f (u.take k) (u.drop k) hm
    rw [List.take_append_drop] at t
    exact h t
  · intro h hm
    have t := h u.length (Nat.le_refl _)
    rw [List.take_length] at t
    exact t hm

/-- ★ **TODO TRAÇO TEM BORDA.** Ou tudo morre em `n` letras, ou há a palavra que nenhuma morte alcança. -/
theorem todo_traco_tem_borda (f : Fm) (n : ℕ) (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) :
    PontoDeContradicao f n ∨
      ∃ w : List Bool, w.length = n ∧ verificaNaFita f w = true ∧
        ∀ k, k ≤ n → ¬ morta f (w.take k) := by
  by_cases h : PontoDeContradicao f n
  · exact Or.inl h
  · right
    unfold PontoDeContradicao at h
    obtain ⟨u, hu⟩ := Classical.not_forall.mp h
    obtain ⟨hl, hm⟩ := _root_.not_imp.mp hu
    subst hl
    have acc := (o_nome_e_a_palavra_que_nao_morre f u hlim).mpr hm
    exact ⟨u, rfl, acc, (o_nome_e_a_borda_das_mortas f u hlim).mp acc⟩

/-- Sem Nome, o ponto de contradição chega no máximo em `n`. -/
theorem sem_nome_o_ponto_chega_em_n (f : Fm) (n : ℕ) (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n)
    (h : ¬ satisfazivel f) : PontoDeContradicao f n := by
  rcases todo_traco_tem_borda f n hlim with a | ⟨w, _, hw, _⟩
  · exact a
  · exact absurd ⟨w, hw⟩ h

/-- As duas bordas se excluem. -/
theorem as_duas_bordas_se_excluem (f : Fm) (d : ℕ) (h : PontoDeContradicao f d) (w : List Bool) :
    verificaNaFita f w = false := by
  cases hw : verificaNaFita f w with
  | false => rfl
  | true => exact absurd ⟨w, hw⟩ (com_ponto_nao_ha_nome f d h)

end TGLExt.ONomeEABordaDasMortas

#print axioms TGLExt.ONomeEABordaDasMortas.o_nome_e_a_palavra_que_nao_morre
#print axioms TGLExt.ONomeEABordaDasMortas.o_nome_e_a_borda_das_mortas
#print axioms TGLExt.ONomeEABordaDasMortas.todo_traco_tem_borda
#print axioms TGLExt.ONomeEABordaDasMortas.sem_nome_o_ponto_chega_em_n
#print axioms TGLExt.ONomeEABordaDasMortas.as_duas_bordas_se_excluem
