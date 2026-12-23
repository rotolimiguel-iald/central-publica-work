import Mathlib
import TGLExt.ALarguraInduzida

/-!
# A máquina das mortes, sobre a sombra (passo 2, primeira etapa)

O algoritmo que a máquina na fita vai executar: as mortes feitas diretamente sobre a sombra (conjuntos de
faces, sem repetição), com a contagem das operações.

`morteS i S`: as cláusulas da sombra sem a letra `i`, mais, para cada par (uma que só afirma `i`, uma que só a
nega), a união das duas sem a letra `i`.

**Derivado.**

1. ★ `a_sombra_comuta_com_a_morte`: `sombra (morte i φ) = morteS i (sombra φ)`. Matar e depois projetar é
   projetar e depois matar: a máquina pode trabalhar só na sombra, sem repetição.
2. ★ `as_sombras_comutam` e ★ `o_algoritmo_decide`: há Nome ⇔ depois das `n` mortes na sombra resta `∅`.
3. ★ `as_operacoes_pela_largura`: cada morte na sombra `S` custa `|S| + |S|²` operações sobre conjuntos de no
   máximo `2n` faces; com largura induzida `w`, o total é no máximo `n·(M + M²)`, `M = n·4^(w+1)`.
   ★ `com_largura_logaritmica_as_operacoes_sao_polinomiais`: se `2^(w+1) ≤ n^c`, no máximo
   `n·(M' + M'²)`, `M' = n·n^(2c)`.

Falta (segunda etapa): escrever este algoritmo como `Turing.FinTM2` e cotar os passos de fita de cada
operação (polinomial em `n`).
-/

set_option autoImplicit false

namespace TGLExt.AMaquinaDasMortes

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Cube418 TGLExt.AMorteNoPocoComoSinal
open TGLExt.OLimiteComoSombra TGLExt.ALarguraEAResolucao TGLExt.ALarguraInduzida

variable {n : ℕ}

theorem afirma_eq (i : Fin n) (C : Clausula n) : afirma i C = decide ((i, true) ∈ marca C) := by
  unfold afirma marca
  by_cases h : (i, true) ∈ (C.map fun l => (l.var, l.pos)).toFinset
  · rw [decide_eq_true h]
    obtain ⟨l, hl, he⟩ := List.mem_map.mp (List.mem_toFinset.mp h)
    simp only [Prod.mk.injEq] at he
    exact List.any_eq_true.mpr ⟨l, hl, by simp [he.1, he.2]⟩
  · rw [decide_eq_false h]
    apply Bool.eq_false_iff.mpr
    intro ha
    obtain ⟨l, hl, hv⟩ := List.any_eq_true.mp ha
    simp at hv
    exact h (List.mem_toFinset.mpr (List.mem_map.mpr ⟨l, hl, by rw [hv.1, hv.2]⟩))

theorem nega_eq (i : Fin n) (C : Clausula n) : nega i C = decide ((i, false) ∈ marca C) := by
  unfold nega marca
  by_cases h : (i, false) ∈ (C.map fun l => (l.var, l.pos)).toFinset
  · rw [decide_eq_true h]
    obtain ⟨l, hl, he⟩ := List.mem_map.mp (List.mem_toFinset.mp h)
    simp only [Prod.mk.injEq] at he
    exact List.any_eq_true.mpr ⟨l, hl, by simp [he.1, he.2]⟩
  · rw [decide_eq_false h]
    apply Bool.eq_false_iff.mpr
    intro ha
    obtain ⟨l, hl, hv⟩ := List.any_eq_true.mp ha
    simp at hv
    exact h (List.mem_toFinset.mpr (List.mem_map.mpr ⟨l, hl, by rw [hv.1, hv.2]⟩))

theorem marca_tira (i : Fin n) (C D : Clausula n) :
    marca (tira i C ++ tira i D) = (marca C ∪ marca D).filter (fun p => p.1 ≠ i) := by
  ext p
  simp only [marca, tira, Finset.mem_filter, Finset.mem_union, List.mem_toFinset, List.mem_map,
    List.mem_append, List.mem_filter]
  constructor
  · rintro ⟨l, (⟨hl, hv⟩ | ⟨hl, hv⟩), rfl⟩
    · exact ⟨Or.inl ⟨l, hl, rfl⟩, by simpa using hv⟩
    · exact ⟨Or.inr ⟨l, hl, rfl⟩, by simpa using hv⟩
  · rintro ⟨(⟨l, hl, rfl⟩ | ⟨l, hl, rfl⟩), hv⟩
    · exact ⟨l, Or.inl ⟨hl, by simpa using hv⟩, rfl⟩
    · exact ⟨l, Or.inr ⟨hl, by simpa using hv⟩, rfl⟩

/-- A face só afirma / só nega / não tem a letra. -/
def soAfirma (i : Fin n) (c : Finset (Fin n × Bool)) : Bool :=
  decide ((i, true) ∈ c) && !decide ((i, false) ∈ c)
def soNega (i : Fin n) (c : Finset (Fin n × Bool)) : Bool :=
  decide ((i, false) ∈ c) && !decide ((i, true) ∈ c)
def semLetra (i : Fin n) (c : Finset (Fin n × Bool)) : Bool :=
  !decide ((i, true) ∈ c) && !decide ((i, false) ∈ c)

/-- A morte sobre a sombra. -/
def morteS (i : Fin n) (S : Finset (Finset (Fin n × Bool))) : Finset (Finset (Fin n × Bool)) :=
  S.filter (fun c => semLetra i c = true) ∪
    ((S.filter fun c => soAfirma i c = true) ×ˢ (S.filter fun d => soNega i d = true)).image
      (fun cd => (cd.1 ∪ cd.2).filter (fun p => p.1 ≠ i))

/-- As mortes sobre a sombra. -/
def mortesS : List (Fin n) → Finset (Finset (Fin n × Bool)) → Finset (Finset (Fin n × Bool))
  | [], S => S
  | i :: l, S => mortesS l (morteS i S)

theorem sombra_append (A B : CNF n) : sombra (A ++ B) = sombra A ∪ sombra B := by
  unfold sombra
  rw [List.map_append, List.toFinset_append]

theorem filtro_comuta (φ : CNF n) (Q : Finset (Fin n × Bool) → Bool) :
    sombra (φ.filter fun C => Q (marca C)) = (sombra φ).filter (fun c => Q c = true) := by
  ext s
  unfold sombra
  rw [List.mem_toFinset, Finset.mem_filter, List.mem_toFinset, List.mem_map, List.mem_map]
  constructor
  · rintro ⟨C, hC, rfl⟩
    exact ⟨⟨C, (List.mem_filter.mp hC).1, rfl⟩, (List.mem_filter.mp hC).2⟩
  · rintro ⟨⟨C, hC, rfl⟩, hq⟩
    exact ⟨C, List.mem_filter.mpr ⟨hC, hq⟩, rfl⟩

theorem produto_comuta (i : Fin n) (A B : CNF n) :
    sombra (A.flatMap fun C => B.map fun D => tira i C ++ tira i D) =
      ((sombra A ×ˢ sombra B).image fun cd => (cd.1 ∪ cd.2).filter (fun p => p.1 ≠ i)) := by
  ext s
  unfold sombra
  rw [List.mem_toFinset, List.mem_map, Finset.mem_image]
  constructor
  · rintro ⟨E, hE, rfl⟩
    obtain ⟨C, hC, hE⟩ := List.mem_flatMap.mp hE
    obtain ⟨D, hD, rfl⟩ := List.mem_map.mp hE
    exact ⟨(marca C, marca D), Finset.mem_product.mpr
      ⟨List.mem_toFinset.mpr (List.mem_map.mpr ⟨C, hC, rfl⟩),
        List.mem_toFinset.mpr (List.mem_map.mpr ⟨D, hD, rfl⟩)⟩, (marca_tira i C D).symm⟩
  · rintro ⟨⟨c, d⟩, hcd, rfl⟩
    obtain ⟨hc, hd⟩ := Finset.mem_product.mp hcd
    obtain ⟨C, hC, rfl⟩ := List.mem_map.mp (List.mem_toFinset.mp hc)
    obtain ⟨D, hD, rfl⟩ := List.mem_map.mp (List.mem_toFinset.mp hd)
    exact ⟨tira i C ++ tira i D,
      List.mem_flatMap.mpr ⟨C, hC, List.mem_map.mpr ⟨D, hD, rfl⟩⟩, marca_tira i C D⟩

/-- ★ **A SOMBRA COMUTA COM A MORTE.** -/
theorem a_sombra_comuta_com_a_morte (i : Fin n) (φ : CNF n) :
    sombra (morte i φ) = morteS i (sombra φ) := by
  have e1 : (fun C : Clausula n => !afirma i C && !nega i C) = fun C => semLetra i (marca C) := by
    funext C; rw [afirma_eq, nega_eq]; rfl
  have e2 : (fun C : Clausula n => afirma i C && !nega i C) = fun C => soAfirma i (marca C) := by
    funext C; rw [afirma_eq, nega_eq]; rfl
  have e3 : (fun D : Clausula n => nega i D && !afirma i D) = fun D => soNega i (marca D) := by
    funext D; rw [afirma_eq, nega_eq]; rfl
  unfold morte
  rw [e1, e2, e3, sombra_append, filtro_comuta φ (semLetra i), produto_comuta,
    filtro_comuta φ (soAfirma i), filtro_comuta φ (soNega i)]
  rfl

theorem as_sombras_comutam : ∀ (l : List (Fin n)) (φ : CNF n),
    sombra (mortes l φ) = mortesS l (sombra φ)
  | [], _ => rfl
  | i :: l, φ => by
    show sombra (mortes l (morte i φ)) = mortesS l (morteS i (sombra φ))
    rw [as_sombras_comutam l, a_sombra_comuta_com_a_morte]

/-- ★ **O ALGORITMO DECIDE.** -/
theorem o_algoritmo_decide (φ : CNF n) : SAT φ ↔ mortesS (List.finRange n) (sombra φ) = ∅ := by
  rw [← as_sombras_comutam]
  exact o_veredito_pela_sombra φ

/-- As operações: em cada etapa, uma passada e os pares. -/
def operacoes (φ : CNF n) : ℕ :=
  ((List.range n).map fun k =>
    (sombra (mortes ((List.finRange n).take k) φ)).card +
      (sombra (mortes ((List.finRange n).take k) φ)).card *
        (sombra (mortes ((List.finRange n).take k) φ)).card).sum

/-- ★ **AS OPERAÇÕES PELA LARGURA.** -/
theorem as_operacoes_pela_largura (φ : CNF n) (w : ℕ) (h : LarguraInduzida φ w) :
    operacoes φ ≤ n * (n * 4 ^ (w + 1) + (n * 4 ^ (w + 1)) * (n * 4 ^ (w + 1))) := by
  unfold operacoes
  have hs := List.sum_le_card_nsmul
    ((List.range n).map fun k =>
      (sombra (mortes ((List.finRange n).take k) φ)).card +
        (sombra (mortes ((List.finRange n).take k) φ)).card *
          (sombra (mortes ((List.finRange n).take k) φ)).card)
    (n * 4 ^ (w + 1) + (n * 4 ^ (w + 1)) * (n * 4 ^ (w + 1)))
    (by
      intro a ha
      rw [List.mem_map] at ha
      obtain ⟨k, hk, rfl⟩ := ha
      have hm := o_limite_pela_largura (baldes φ) w (a_largura_dos_baldes φ w h) _
        (os_baldes_contem φ k (List.mem_range.mp hk))
      have hb : (baldes φ).length = n := by simp [baldes]
      rw [hb] at hm
      exact Nat.add_le_add hm (Nat.mul_le_mul hm hm))
  rwa [List.length_map, List.length_range, smul_eq_mul] at hs

/-- ★ **COM LARGURA LOGARÍTMICA AS OPERAÇÕES SÃO POLINOMIAIS.** -/
theorem com_largura_logaritmica_as_operacoes_sao_polinomiais (φ : CNF n) (w c : ℕ)
    (h : LarguraInduzida φ w) (hlog : 2 ^ (w + 1) ≤ n ^ c) :
    operacoes φ ≤ n * (n * n ^ (2 * c) + (n * n ^ (2 * c)) * (n * n ^ (2 * c))) := by
  have h1 := as_operacoes_pela_largura φ w h
  have h4 : 4 ^ (w + 1) ≤ n ^ (2 * c) := by
    rw [show (4 : ℕ) = 2 ^ 2 by norm_num, ← pow_mul, mul_comm 2 (w + 1), pow_mul, mul_comm 2 c,
      pow_mul]
    exact Nat.pow_le_pow_left hlog 2
  have hM : n * 4 ^ (w + 1) ≤ n * n ^ (2 * c) := Nat.mul_le_mul_left n h4
  exact h1.trans (Nat.mul_le_mul_left n (Nat.add_le_add hM (Nat.mul_le_mul hM hM)))

end TGLExt.AMaquinaDasMortes

#print axioms TGLExt.AMaquinaDasMortes.a_sombra_comuta_com_a_morte
#print axioms TGLExt.AMaquinaDasMortes.o_algoritmo_decide
#print axioms TGLExt.AMaquinaDasMortes.as_operacoes_pela_largura
#print axioms TGLExt.AMaquinaDasMortes.com_largura_logaritmica_as_operacoes_sao_polinomiais
