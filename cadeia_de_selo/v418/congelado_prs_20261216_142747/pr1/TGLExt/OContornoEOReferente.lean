import TGLExt.OFechoCompleto
import Mathlib.Tactic

/-!
# A leitura é do contorno; o peso é referente (candidato, 15/12/2026)

Palavras do operador (15/12/2026): «Mas a leitura não tem que ser do peso, é do contorno, o
peso é referente».

Leitura (minha e do coordenador, dita a ele como leitura): o contorno é a passagem, por uma só
letra, de uma palavra bloqueada a uma palavra livre. O referente é o número de cláusulas que
bloqueiam a palavra; o seu zero é o lado livre.

* `referente u f` e `★ o_zero_do_referente_e_o_lado_livre`: `referente u f = 0` se e somente
  se a palavra `u` lê a fórmula.
* `★ toda_letra_da_clausula_e_uma_saida`: pôr no posto de uma letra da cláusula a face que ela
  pede cumpre a cláusula. O contorno de UMA cláusula se lê do traço: são as suas letras.
* `ponte v u t`: as primeiras `t` letras de `v`, o resto de `u`.
  `a_ponte_muda_uma_letra`: `ponte v u (t+1)` e `ponte v u t` só podem diferir no posto `t`.
* `★ do_bloqueio_ao_nome_atravessa_se_o_contorno`: se `u` está bloqueada e `v` é Nome (mesmo
  comprimento), há um posto `t` em que `ponte v u t` está bloqueada e `ponte v u (t+1)` é
  Nome. Havendo bloqueio, há Nome se e somente se há contorno, e ele fica a no máximo `n`
  letras de qualquer palavra bloqueada.

## A parede, em teorema

* `★ a_descida_local_do_referente_para_sem_nome`: há uma fórmula com Nome (`poco`, 3 letras,
  6 cláusulas) e uma palavra bloqueada (`fundo`) em que virar qualquer letra faz o referente
  subir. A palavra está bloqueada, nenhuma vizinha é Nome, e a descida local para ali.

O que isto não prova: o contorno existe, mas o teorema da travessia parte de um Nome já dado
(`v`); nenhum teorema aqui acha o posto do contorno em relógio polinomial a partir só da
fórmula. `AFronteira` segue [OPEN].
-/

namespace TGLExt.OContornoEOReferente

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OFechoComoProjecao
open TGLExt.OFechoTruncado TGLExt.OFechoCompleto

abbrev Clau := List (ℕ × Bool)
abbrev Form := List Clau

/-- O referente: quantas cláusulas bloqueiam a palavra. -/
def referente (u : List Bool) (f : Form) : ℕ := (f.filter fun C => !cumpre u C).length

theorem referente_nil (u : List Bool) : referente u [] = 0 := rfl

theorem referente_cons (u : List Bool) (C : Clau) (f : Form) :
    referente u (C :: f) = (if cumpre u C = true then 0 else 1) + referente u f := by
  by_cases h : cumpre u C = true
  · have e : (C :: f).filter (fun C => !cumpre u C) = f.filter (fun C => !cumpre u C) :=
      List.filter_cons_of_neg (by simp [h])
    unfold referente
    rw [if_pos h, e, zero_add]
  · have e : (C :: f).filter (fun C => !cumpre u C) = C :: f.filter (fun C => !cumpre u C) :=
      List.filter_cons_of_pos (by simpa using h)
    unfold referente
    rw [if_neg h, e, List.length_cons, Nat.add_comm]

/-- ★ O zero do referente é o lado livre do contorno. -/
theorem o_zero_do_referente_e_o_lado_livre (u : List Bool) (f : Form) :
    referente u f = 0 ↔ verificaNaFita f u = true := by
  rw [ver_sse]
  induction f with
  | nil => simp [referente_nil]
  | cons C f ih =>
    rw [referente_cons]
    by_cases h : cumpre u C = true
    · rw [if_pos h, zero_add, ih]
      constructor
      · intro hf D hD
        rcases List.mem_cons.1 hD with h1 | h1
        · rw [h1]; exact h
        · exact hf D h1
      · intro hf D hD
        exact hf D (List.mem_cons_of_mem _ hD)
    · rw [if_neg h]
      constructor
      · intro h1
        omega
      · intro hf
        exact absurd (hf C (by simp)) h

/-- ★ Toda letra da cláusula é uma saída do bloqueio dela. -/
theorem toda_letra_da_clausula_e_uma_saida (u : List Bool) (C : Clau) (p : ℕ × Bool)
    (hp : p ∈ C) (hl : p.1 < u.length) : cumpre (u.set p.1 p.2) C = true :=
  cumpre_de_letra _ C p hp (by simp [List.getElem?_set, hl])

/-- A travessia: de um lado ao outro, há um passo em que se atravessa. -/
theorem a_travessia (P : ℕ → Prop) : ∀ n, ¬ P 0 → P n → ∃ t, t < n ∧ ¬ P t ∧ P (t + 1)
  | 0, h0, hn => absurd hn h0
  | n + 1, h0, hn => by
      by_cases h : P n
      · obtain ⟨t, ht, a, b⟩ := a_travessia P n h0 h
        exact ⟨t, Nat.lt_succ_of_lt ht, a, b⟩
      · exact ⟨n, Nat.lt_succ_self n, h, hn⟩

/-- As primeiras `t` letras de `v`, o resto de `u`. -/
def ponte (v u : List Bool) (t : ℕ) : List Bool := v.take t ++ u.drop t

theorem ponte_zero (v u : List Bool) : ponte v u 0 = u := by
  simp [ponte]

theorem ponte_fim (v u : List Bool) (h : v.length = u.length) : ponte v u u.length = v := by
  unfold ponte
  rw [← h, List.take_length, List.drop_eq_nil_of_le (show u.length ≤ v.length by omega), List.append_nil]

theorem ponte_get (v u : List Bool) (t j : ℕ) (ht : t ≤ v.length) :
    (ponte v u t)[j]? = if j < t then v[j]? else u[j]? := by
  unfold ponte
  have hl : (v.take t).length = t := by
    rw [List.length_take]
    omega
  by_cases h : j < t
  · rw [if_pos h, List.getElem?_append_left (show j < (v.take t).length by omega)]
    first
      | rw [List.getElem?_take_of_lt h]
      | simp [List.getElem?_take, h]
  · rw [if_neg h, List.getElem?_append_right (show (v.take t).length ≤ j by omega), List.getElem?_drop, hl]
    congr 1
    omega

/-- Um passo da ponte só muda a letra do posto `t`. -/
theorem a_ponte_muda_uma_letra (v u : List Bool) (t j : ℕ) (ht : t < v.length) (hj : j ≠ t) :
    (ponte v u (t + 1))[j]? = (ponte v u t)[j]? := by
  rw [ponte_get v u (t + 1) j (by omega), ponte_get v u t j (by omega)]
  by_cases h : j < t
  · rw [if_pos h, if_pos (show j < t + 1 by omega)]
  · rw [if_neg h, if_neg (show ¬ j < t + 1 by omega)]

/-- ★ Do bloqueio ao Nome atravessa-se o contorno, em um posto. -/
theorem do_bloqueio_ao_nome_atravessa_se_o_contorno (f : Form) (u v : List Bool)
    (hl : v.length = u.length) (hu : verificaNaFita f u = false)
    (hv : verificaNaFita f v = true) :
    ∃ t, t < u.length ∧ verificaNaFita f (ponte v u t) = false ∧
      verificaNaFita f (ponte v u (t + 1)) = true := by
  have h0 : ¬ (verificaNaFita f (ponte v u 0) = true) := by
    rw [ponte_zero, hu]
    simp
  have hn : verificaNaFita f (ponte v u u.length) = true := by
    rw [ponte_fim v u hl]
    exact hv
  obtain ⟨t, ht, a, b⟩ :=
    a_travessia (fun t => verificaNaFita f (ponte v u t) = true) u.length h0 hn
  exact ⟨t, ht, by simpa using a, b⟩

/-- Fórmula com Nome em que a descida local do referente para. -/
def poco : Form :=
  [[(0, true), (2, true)], [(1, true), (2, true)], [(0, false), (2, true)],
   [(0, false), (2, false)], [(0, true), (1, false), (2, true)],
   [(0, false), (1, false), (2, false)]]

/-- A palavra bloqueada onde a descida para. -/
def fundo : List Bool := [true, true, false]

/-- Virar a letra do posto `i`. -/
def vira (i : ℕ) (u : List Bool) : List Bool := u.set i (!(u.getD i false))

theorem o_poco_tem_nome : satisfazivel poco := ⟨[false, false, true], by decide⟩

theorem o_fundo_esta_bloqueado : verificaNaFita poco fundo = false := by decide

theorem no_fundo_toda_virada_sobe :
    ∀ i, i < fundo.length → referente fundo poco < referente (vira i fundo) poco := by
  decide

/-- ★ A parede: a descida local do referente para em palavra bloqueada, havendo Nome. -/
theorem a_descida_local_do_referente_para_sem_nome :
    ∃ (f : Form) (u : List Bool), satisfazivel f ∧ verificaNaFita f u = false ∧
      ∀ i, i < u.length → referente u f < referente (vira i u) f :=
  ⟨poco, fundo, o_poco_tem_nome, o_fundo_esta_bloqueado, no_fundo_toda_virada_sobe⟩

end TGLExt.OContornoEOReferente
