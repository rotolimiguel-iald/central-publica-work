import TGLExt.PombosNaFita418.AParedeDaMaquinaDasMortes

/-!
# A casa dos pombos sem a diagonal não mora no balde logarítmico

`TGLExt.AMaquinaDasMortesDecide.a_largura_logaritmica_esta_em_P` decide `decideSAT` na fita, com
relógio polinomial, nas fórmulas que têm largura induzida `w` com `2^(w+1) ≤ L^c`
(`LarguraLogaritmica c`, `L` o comprimento da entrada). A pergunta aqui é se a casa dos pombos
verdadeira (pares `u ≠ v`, sem a diagonal; `ParedeDasMortes418.aEntradaDosPombos b`, com `b + 1`
pombos e `b` buracos) mora nesse balde para algum `c` fixo.

* `os_buracos_cabem`: `b ≤ L` na entrada da casa.
* ★★ `a_casa_nao_mora_no_balde_logaritmico`: para todo `c` há `b` tal que a casa não tem
  largura induzida `w` nenhuma com `2^(w+1) ≤ L^c`.
* ★ `a_casa_fora_do_balde`: para todo `c` há uma casa que não é fórmula de `LarguraLogaritmica c`.
  Nenhum balde logarítmico fixo guarda a família inteira.

A prova junta duas peças já fechadas: a cota das rodadas pela largura
(`AMaquinaDasMortesDecide.a_sombra_da_maquina_pela_largura`: toda rodada tem no máximo
`L·4^(w+1) + 1` vetores) e a parede das rodadas na casa
(`ParedeDasMortes418.a_maior_rodada_nao_e_polinomial`).

Limite: é a largura na ordem das letras desta máquina. Não é a cota de Haken (resolução em geral,
[KNOWN], fora do kernel). Na família, o bit é `p ≤ b` e se decide por outra via; isso não toca
`AFronteira`, que segue [OPEN].

Sem sorry, sem axioma novo.
-/

set_option autoImplicit false

namespace ParedeDasMortes418

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

/-- O número de buracos não passa do comprimento da entrada da casa. -/
theorem os_buracos_cabem (b : ℕ) : b ≤ (codificaSoFormula (aEntradaDosPombos b)).length := by
  have hf := (AMaquinaDasMortesNaFita.indices (aEntradaDosPombos b)).1
  rcases Nat.eq_zero_or_pos b with h | h
  · omega
  · have h1 : aLetraDoOutro b 0 0 < (codificaSoFormula (aEntradaDosPombos b)).length :=
      hf _ (oParCru_na_entrada b 0 0 h h) (aLetraDoOutro b 0 0, false) (by simp [oParCru])
    have h2 := aLetraDoOutro_ge b 0 0
    omega

/-- ★★ **A CASA NÃO MORA NO BALDE LOGARÍTMICO.** Para todo expoente `c` há uma casa dos pombos
verdadeira (`b + 1` pombos, `b` buracos, sem a diagonal) sem largura induzida `w` com
`2^(w+1) ≤ L^c`. -/
theorem a_casa_nao_mora_no_balde_logaritmico (c : ℕ) :
    ∃ b, ¬ ∃ w, ALarguraInduzida.LarguraInduzida (AMaquinaDasMortesDecide.cnf (aEntradaDosPombos b)) w ∧
      2 ^ (w + 1) ≤ (codificaSoFormula (aEntradaDosPombos b)).length ^ c := by
  obtain ⟨b, hb⟩ := a_maior_rodada_nao_e_polinomial (2 * c + 2)
  refine ⟨b, ?_⟩
  rintro ⟨w, hw, hlog⟩
  have hr := AMaquinaDasMortesDecide.a_sombra_da_maquina_pela_largura (aEntradaDosPombos b) w hw b
    (os_buracos_cabem b)
  have hL2 : 2 ≤ (codificaSoFormula (aEntradaDosPombos b)).length := by
    rw [AMaquinaDasMortesNaFita.sem_formula]; simp
  set L := (codificaSoFormula (aEntradaDosPombos b)).length
  have h4 : 4 ^ (w + 1) ≤ L ^ (2 * c) := by
    rw [show (4 : ℕ) = 2 ^ 2 by norm_num, ← pow_mul, mul_comm 2 (w + 1), pow_mul, mul_comm 2 c,
      pow_mul]
    exact Nat.pow_le_pow_left hlog 2
  have hM : L * 4 ^ (w + 1) + 1 ≤ L * L ^ (2 * c) + 1 := by
    have := Nat.mul_le_mul_left L h4
    omega
  have hX : 1 ≤ L ^ (2 * c) := Nat.one_le_pow _ _ (by omega)
  have hA : 2 * (L * L ^ (2 * c)) ≤ L * (L * L ^ (2 * c)) := Nat.mul_le_mul_right _ hL2
  have hB : 0 < L * L ^ (2 * c) := Nat.mul_pos (by omega) hX
  have hfin : L * L ^ (2 * c) + 1 ≤ L ^ (2 * c + 2) := by
    have hpow : L ^ (2 * c + 2) = L * (L * L ^ (2 * c)) := by ring
    rw [hpow]
    omega
  exact absurd (lt_of_lt_of_le hb (hr.trans (hM.trans hfin))) (lt_irrefl _)

/-- ★ **A CASA FORA DO BALDE.** Para todo `c` há uma casa dos pombos verdadeira que não é fórmula de
`AMaquinaDasMortesDecide.LarguraLogaritmica c`. -/
theorem a_casa_fora_do_balde (c : ℕ) :
    ∃ b, ∀ F : AMaquinaDasMortesDecide.LarguraLogaritmica c, F.1 ≠ aEntradaDosPombos b := by
  obtain ⟨b, hb⟩ := a_casa_nao_mora_no_balde_logaritmico c
  refine ⟨b, fun F hF => hb ?_⟩
  obtain ⟨w, hw, hlog⟩ := F.2
  refine ⟨w, ?_, ?_⟩
  · rw [← hF]
    exact hw
  · rw [← hF]
    exact hlog

end ParedeDasMortes418

#print axioms ParedeDasMortes418.os_buracos_cabem
#print axioms ParedeDasMortes418.a_casa_nao_mora_no_balde_logaritmico
#print axioms ParedeDasMortes418.a_casa_fora_do_balde
