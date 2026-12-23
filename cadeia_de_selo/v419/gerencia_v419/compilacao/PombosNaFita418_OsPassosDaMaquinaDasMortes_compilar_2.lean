import TGLExt.AMaquinaDasMortesDecide
import TGLExt.Fronteira418.QWEN.PombosFechamento
import TGLExt.Pareamento418.Pay
import Mathlib.Algebra.Polynomial.Eval.Degree


/-!
# A parede da máquina das mortes na casa dos pombos

A máquina das mortes (`AMaquinaDasMortesNaFita.mortesTM`) escreve `decideSAT f` para toda fórmula
(`AMaquinaDasMortesDecide.a_ponte`), e o seu prazo é polinomial na entrada e na maior rodada
(`a_saida_com`, `tempo_poli`). Aqui a maior rodada é medida, em teorema, na casa dos pombos
verdadeira (`phpVerdadeira (b + 1) b`, pares `u ≠ v`, sem a diagonal):

* `invariante_dos_pombos`: matando as letras `0, …, k − 1` do primeiro pombo, na ordem da máquina,
  a sombra contém, para toda escolha `t` de um outro pombo em cada buraco já morto, a face
  `{x₀ⱼ : k ≤ j < b} ∪ {¬x_{t(j), j} : j < k}`.
* `a_sombra_cresce`: depois das `b` primeiras mortes a sombra tem ao menos `q^b` faces
  (`q` = número de outros pombos).
* ★ `a_rodada_dos_pombos`: a rodada `b` da máquina, na entrada da casa dos pombos com `b + 1`
  pombos e `b` buracos, tem ao menos `b^b` vetores.
* `o_comprimento_dos_pombos`: essa entrada tem comprimento `L ≤ 8 (b + 1)^7`.
* ★★ `a_maior_rodada_nao_e_polinomial`: para todo `c` há `b` com `L^c` menor que a rodada `b`.
  Nenhuma potência do comprimento da entrada cota a maior rodada desta máquina.

Limite: é a parede desta máquina, nesta ordem das letras. Não é a cota de Haken (resolução em
geral, [KNOWN], fora do kernel), não é cota inferior de passos de TM, e não diz nada sobre outras
máquinas. A rota do relógio pela maior rodada não dá prazo polinomial em toda fórmula;
`AFronteira` segue [OPEN].

Sem sorry, sem axioma novo.
-/

set_option autoImplicit false

namespace ParedeDasMortes418

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

/-! ## As letras e as faces -/

/-- A letra `v` entre as `n` letras da sombra (a mesma redução da máquina, `v % n`). -/
def aLetraDaSombra {n : ℕ} (hn : 0 < n) (v : ℕ) : Fin n := ⟨v % n, Nat.mod_lt _ hn⟩

theorem aLetraDaSombra_val {n : ℕ} (hn : 0 < n) {v : ℕ} (hv : v < n) :
    (aLetraDaSombra hn v).val = v :=
  Nat.mod_eq_of_lt hv

theorem aLetraDaSombra_inj {n : ℕ} (hn : 0 < n) {v w : ℕ} (hv : v < n) (hw : w < n)
    (h : aLetraDaSombra hn v = aLetraDaSombra hn w) : v = w := by
  have e := congrArg Fin.val h
  rwa [aLetraDaSombra_val hn hv, aLetraDaSombra_val hn hw] at e

/-- A letra do pombo `o + 1` no buraco `j` (o pombo `0` tem as letras `0, …, b − 1`). -/
def aLetraDoOutro (b o j : ℕ) : ℕ := j + b * (o + 1)

theorem aLetraDoOutro_ge (b o j : ℕ) : b ≤ aLetraDoOutro b o j := by
  unfold aLetraDoOutro
  have h : b * 1 ≤ b * (o + 1) := Nat.mul_le_mul (le_refl b) (by omega)
  omega

theorem aLetraDoOutro_inj {b o o' j j' : ℕ} (hj : j < b) (hj' : j' < b)
    (h : aLetraDoOutro b o j = aLetraDoOutro b o' j') : o = o' ∧ j = j' := by
  unfold aLetraDoOutro at h
  have hb : 0 < b := by omega
  have h1 : (j + b * (o + 1)) % b = (j' + b * (o' + 1)) % b := by rw [h]
  have h2 : (j + b * (o + 1)) / b = (j' + b * (o' + 1)) / b := by rw [h]
  rw [Nat.add_mul_mod_self_left, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hj,
    Nat.mod_eq_of_lt hj'] at h1
  rw [Nat.add_mul_div_left _ _ hb, Nat.add_mul_div_left _ _ hb, Nat.div_eq_of_lt hj,
    Nat.div_eq_of_lt hj'] at h2
  exact ⟨by omega, h1⟩

/-- A face que sobra depois de `k` mortes: as letras vivas do pombo `0` afirmadas, e em cada
buraco morto `j < k` a negação do outro pombo `t j`. -/
def aFaceDoResto {n : ℕ} (hn : 0 < n) (b k : ℕ) (t : ℕ → ℕ) : Finset (Fin n × Bool) :=
  (Finset.Ico k b).image (fun j => (aLetraDaSombra hn j, true)) ∪
    (Finset.range k).image (fun j => (aLetraDaSombra hn (aLetraDoOutro b (t j) j), false))

/-- A face do par: `¬x₀ⱼ ∨ ¬x_{o+1, j}`. -/
def aFaceDoPar {n : ℕ} (hn : 0 < n) (b o j : ℕ) : Finset (Fin n × Bool) :=
  {(aLetraDaSombra hn j, false), (aLetraDaSombra hn (aLetraDoOutro b o j), false)}

theorem mem_aFaceDoResto {n : ℕ} (hn : 0 < n) (b k : ℕ) (t : ℕ → ℕ) (p : Fin n × Bool) :
    p ∈ aFaceDoResto hn b k t ↔
      (∃ j, (k ≤ j ∧ j < b) ∧ (aLetraDaSombra hn j, true) = p) ∨
        (∃ j, j < k ∧ (aLetraDaSombra hn (aLetraDoOutro b (t j) j), false) = p) := by
  unfold aFaceDoResto
  rw [Finset.mem_union]
  apply or_congr
  · rw [Finset.mem_image]
    constructor
    · rintro ⟨j, hj, e⟩
      exact ⟨j, Finset.mem_Ico.mp hj, e⟩
    · rintro ⟨j, hj, e⟩
      exact ⟨j, Finset.mem_Ico.mpr hj, e⟩
  · rw [Finset.mem_image]
    constructor
    · rintro ⟨j, hj, e⟩
      exact ⟨j, Finset.mem_range.mp hj, e⟩
    · rintro ⟨j, hj, e⟩
      exact ⟨j, Finset.mem_range.mpr hj, e⟩

theorem mem_aFaceDoPar {n : ℕ} (hn : 0 < n) (b o j : ℕ) (p : Fin n × Bool) :
    p ∈ aFaceDoPar hn b o j ↔
      p = (aLetraDaSombra hn j, false) ∨ p = (aLetraDaSombra hn (aLetraDoOutro b o j), false) := by
  unfold aFaceDoPar
  rw [Finset.mem_insert, Finset.mem_singleton]

theorem os_sinais_diferem {n : ℕ} {a c : Fin n} (e : (a, true) = (c, false)) : False := by
  have h := congrArg Prod.snd e
  simp at h

/-! ## Uma morte -/

/-- A morte da letra `k` junta a face do resto com a face do par do buraco `k`: sai a face do resto
com `k + 1` buracos mortos. -/
theorem a_morte_da_letra {n : ℕ} (hn : 0 < n) (b q k : ℕ) (hk : k < b) (t : ℕ → ℕ)
    (ht : ∀ j < k + 1, t j < q) (hO : ∀ o < q, ∀ j < b, aLetraDoOutro b o j < n) (hb : b ≤ n)
    (S : Finset (Finset (Fin n × Bool)))
    (hR : aFaceDoResto hn b k t ∈ S) (hP : aFaceDoPar hn b (t k) k ∈ S) :
    aFaceDoResto hn b (k + 1) t ∈ AMaquinaDasMortes.morteS (aLetraDaSombra hn k) S := by
  have hkn : k < n := by omega
  have hR1 : (aLetraDaSombra hn k, true) ∈ aFaceDoResto hn b k t :=
    (mem_aFaceDoResto hn b k t _).mpr (Or.inl ⟨k, ⟨le_refl k, hk⟩, rfl⟩)
  have hR2 : (aLetraDaSombra hn k, false) ∉ aFaceDoResto hn b k t := by
    intro h
    rcases (mem_aFaceDoResto hn b k t _).mp h with ⟨j, _, e⟩ | ⟨j, hj, e⟩
    · exact os_sinais_diferem e
    · have h1 := aLetraDaSombra_inj hn (hO _ (ht j (by omega)) j (by omega)) hkn
        (congrArg Prod.fst e)
      have h2 := aLetraDoOutro_ge b (t j) j
      omega
  have hP1 : (aLetraDaSombra hn k, false) ∈ aFaceDoPar hn b (t k) k :=
    (mem_aFaceDoPar hn b (t k) k _).mpr (Or.inl rfl)
  have hP2 : (aLetraDaSombra hn k, true) ∉ aFaceDoPar hn b (t k) k := by
    intro h
    rcases (mem_aFaceDoPar hn b (t k) k _).mp h with e | e <;> exact os_sinais_diferem e
  unfold AMaquinaDasMortes.morteS
  apply Finset.mem_union_right
  apply Finset.mem_image.mpr
  refine ⟨(aFaceDoResto hn b k t, aFaceDoPar hn b (t k) k), Finset.mem_product.mpr ⟨?_, ?_⟩, ?_⟩
  · apply Finset.mem_filter.mpr
    refine ⟨hR, ?_⟩
    show AMaquinaDasMortes.soAfirma (aLetraDaSombra hn k) (aFaceDoResto hn b k t) = true
    unfold AMaquinaDasMortes.soAfirma
    simp [hR1, hR2]
  · apply Finset.mem_filter.mpr
    refine ⟨hP, ?_⟩
    show AMaquinaDasMortes.soNega (aLetraDaSombra hn k) (aFaceDoPar hn b (t k) k) = true
    unfold AMaquinaDasMortes.soNega
    simp [hP1, hP2]
  · show (aFaceDoResto hn b k t ∪ aFaceDoPar hn b (t k) k).filter
        (fun p => p.1 ≠ aLetraDaSombra hn k) = aFaceDoResto hn b (k + 1) t
    ext p
    rw [Finset.mem_filter, Finset.mem_union, mem_aFaceDoResto hn b k t, mem_aFaceDoPar,
      mem_aFaceDoResto hn b (k + 1) t]
    constructor
    · rintro ⟨(⟨j, ⟨hj1, hj2⟩, e⟩ | ⟨j, hj, e⟩) | (e | e), hy⟩
      · subst e
        have hjk : j ≠ k := fun h => hy (by subst h; rfl)
        exact Or.inl ⟨j, ⟨by omega, hj2⟩, rfl⟩
      · subst e
        exact Or.inr ⟨j, by omega, rfl⟩
      · subst e
        exact (hy rfl).elim
      · subst e
        exact Or.inr ⟨k, by omega, rfl⟩
    · rintro (⟨j, ⟨hj1, hj2⟩, e⟩ | ⟨j, hj, e⟩)
      · subst e
        refine ⟨Or.inl (Or.inl ⟨j, ⟨by omega, hj2⟩, rfl⟩), ?_⟩
        intro h
        have := aLetraDaSombra_inj hn (by omega : j < n) hkn h
        omega
      · subst e
        have hjn := hO (t j) (ht j hj) j (by omega)
        refine ⟨?_, ?_⟩
        · rcases Nat.lt_or_ge j k with h | h
          · exact Or.inl (Or.inr ⟨j, h, rfl⟩)
          · obtain rfl : j = k := by omega
            exact Or.inr (Or.inr rfl)
        · intro h
          have := aLetraDaSombra_inj hn hjn hkn h
          have := aLetraDoOutro_ge b (t j) j
          omega

/-- A face do par de um buraco ainda vivo sobrevive à morte de outra letra do pombo `0`. -/
theorem o_par_sobrevive {n : ℕ} (hn : 0 < n) (b o j k : ℕ) (hjk : j ≠ k) (hk : k < b) (hj : j < b)
    (hb : b ≤ n) (hO : aLetraDoOutro b o j < n) (S : Finset (Finset (Fin n × Bool)))
    (hS : aFaceDoPar hn b o j ∈ S) :
    aFaceDoPar hn b o j ∈ AMaquinaDasMortes.morteS (aLetraDaSombra hn k) S := by
  have h1 : (aLetraDaSombra hn k, true) ∉ aFaceDoPar hn b o j := by
    intro h
    rcases (mem_aFaceDoPar hn b o j _).mp h with e | e <;> exact os_sinais_diferem e
  have h2 : (aLetraDaSombra hn k, false) ∉ aFaceDoPar hn b o j := by
    intro h
    rcases (mem_aFaceDoPar hn b o j _).mp h with e | e
    · have := aLetraDaSombra_inj hn (by omega : k < n) (by omega : j < n) (congrArg Prod.fst e)
      omega
    · have := aLetraDaSombra_inj hn (by omega : k < n) hO (congrArg Prod.fst e)
      have := aLetraDoOutro_ge b o j
      omega
  unfold AMaquinaDasMortes.morteS
  apply Finset.mem_union_left
  apply Finset.mem_filter.mpr
  refine ⟨hS, ?_⟩
  unfold AMaquinaDasMortes.semLetra
  simp [h1, h2]

/-! ## As `k` primeiras mortes -/

/-- O invariante das mortes do pombo `0`: depois de `k` mortes, todas as faces do resto com
buracos mortos escolhidos estão na sombra, e os pares dos buracos vivos também. -/
theorem invariante_dos_pombos {n : ℕ} (hn : 0 < n) (b q : ℕ) (hb : b ≤ n)
    (hO : ∀ o < q, ∀ j < b, aLetraDoOutro b o j < n)
    (S₀ : Finset (Finset (Fin n × Bool)))
    (h0 : ∀ t : ℕ → ℕ, aFaceDoResto hn b 0 t ∈ S₀)
    (hP : ∀ o < q, ∀ j < b, aFaceDoPar hn b o j ∈ S₀) :
    ∀ k, k ≤ b → ∀ t : ℕ → ℕ, (∀ j < k, t j < q) →
      aFaceDoResto hn b k t ∈ AMaquinaDasMortes.mortesS ((List.finRange n).take k) S₀ ∧
        ∀ o < q, ∀ j, k ≤ j → j < b →
          aFaceDoPar hn b o j ∈ AMaquinaDasMortes.mortesS ((List.finRange n).take k) S₀
  | 0, _, t, _ => by
    rw [List.take_zero]
    exact ⟨h0 t, fun o ho j _ hj => hP o ho j hj⟩
  | k + 1, hk, t, ht => by
    obtain ⟨hR, hPk⟩ := invariante_dos_pombos hn b q hb hO S₀ h0 hP k (by omega) t
      (fun j hj => ht j (by omega))
    have hkn : k < n := by omega
    have hi : (⟨k, hkn⟩ : Fin n) = aLetraDaSombra hn k := Fin.ext (aLetraDaSombra_val hn hkn).symm
    rw [AMaquinaDasMortesDecide.take_finRange k hkn, AMaquinaDasMortesDecide.mortesS_append, hi]
    refine ⟨a_morte_da_letra hn b q k (by omega) t ht hO hb _ hR
      (hPk (t k) (ht k (by omega)) k le_rfl (by omega)), ?_⟩
    intro o ho j hj hjb
    exact o_par_sobrevive hn b o j k (by omega) (by omega) hjb hb (hO o ho j hjb) _
      (hPk o ho j (by omega) hjb)

/-- Uma escolha de outro pombo por buraco, estendida a `ℕ`. -/
def aEscolha {b q : ℕ} (g : Fin b → Fin q) (j : ℕ) : ℕ := if h : j < b then (g ⟨j, h⟩).val else 0

theorem aEscolha_val {b q : ℕ} (g : Fin b → Fin q) (j : Fin b) : aEscolha g j.val = (g j).val := by
  simp [aEscolha]

theorem aEscolha_lt {b q : ℕ} (g : Fin b → Fin q) (j : ℕ) (hj : j < b) : aEscolha g j < q := by
  unfold aEscolha
  rw [dif_pos hj]
  exact (g ⟨j, hj⟩).isLt

/-- A face final de uma escolha. -/
def aFaceDaEscolha {n : ℕ} (hn : 0 < n) (b : ℕ) {q : ℕ} (g : Fin b → Fin q) : Finset (Fin n × Bool) :=
  aFaceDoResto hn b b (aEscolha g)

/-- ★ **A SOMBRA CRESCE.** Depois das `b` mortes do pombo `0`, a sombra tem ao menos `q^b` faces:
uma por escolha de outro pombo em cada buraco. -/
theorem a_sombra_cresce {n : ℕ} (hn : 0 < n) (b q : ℕ) (hb : b ≤ n)
    (hO : ∀ o < q, ∀ j < b, aLetraDoOutro b o j < n)
    (S₀ : Finset (Finset (Fin n × Bool)))
    (h0 : ∀ t : ℕ → ℕ, aFaceDoResto hn b 0 t ∈ S₀)
    (hP : ∀ o < q, ∀ j < b, aFaceDoPar hn b o j ∈ S₀) :
    q ^ b ≤ (AMaquinaDasMortes.mortesS ((List.finRange n).take b) S₀).card := by
  have hcard : (Finset.univ : Finset (Fin b → Fin q)).card = q ^ b := by
    rw [Finset.card_univ, Fintype.card_fun, Fintype.card_fin, Fintype.card_fin]
  rw [← hcard]
  apply Finset.card_le_card_of_injOn (aFaceDaEscolha hn b)
  · intro g _
    exact (invariante_dos_pombos hn b q hb hO S₀ h0 hP b le_rfl (aEscolha g)
      (fun j hj => aEscolha_lt g j hj)).1
  · intro g₁ _ g₂ _ e
    funext j
    apply Fin.ext
    have hm : (aLetraDaSombra hn (aLetraDoOutro b (g₁ j).val j.val), false) ∈ aFaceDaEscolha hn b g₁ :=
      (mem_aFaceDoResto hn b b (aEscolha g₁) _).mpr
        (Or.inr ⟨j.val, j.isLt, by rw [aEscolha_val]⟩)
    rw [e] at hm
    rcases (mem_aFaceDoResto hn b b (aEscolha g₂) _).mp hm with ⟨i, ⟨h1, h2⟩, _⟩ | ⟨i, hi, e'⟩
    · omega
    · have hv := aLetraDaSombra_inj hn (hO _ (aEscolha_lt g₂ i hi) i hi)
        (hO _ (g₁ j).isLt j.val j.isLt) (congrArg Prod.fst e')
      obtain ⟨ho, hij⟩ := aLetraDoOutro_inj hi j.isLt hv
      subst hij
      rw [aEscolha_val] at ho
      exact ho.symm

/-! ## A entrada da casa dos pombos verdadeira -/

/-- A entrada crua da casa dos pombos verdadeira com `b + 1` pombos e `b` buracos. -/
def aEntradaDosPombos (b : ℕ) : List (List (ℕ × Bool)) :=
  aFormulaNaFita (Fronteira418.QWEN.phpVerdadeira (b + 1) b)

theorem o_valor_do_pombo {p b : ℕ} (i : Fin p) (j : Fin b) :
    (Fronteira418.varPHP i j).val = j.val + b * i.val :=
  rfl

/-- O bloco do pombo `0`, cru. -/
def oBlocoDoPrimeiro (b : ℕ) : List (ℕ × Bool) :=
  (Fronteira418.blocoPHP (p := b + 1) (b := b) ⟨0, Nat.succ_pos b⟩).map fun l => (l.var.val, l.pos)

theorem mem_oBlocoDoPrimeiro (b v : ℕ) (s : Bool) : (v, s) ∈ oBlocoDoPrimeiro b ↔ s = true ∧ v < b := by
  unfold oBlocoDoPrimeiro Fronteira418.blocoPHP
  rw [List.mem_map]
  constructor
  · rintro ⟨l, hl, e⟩
    obtain ⟨j, rfl⟩ := List.mem_ofFn.mp hl
    have e1 : j.val + b * 0 = v := congrArg Prod.fst e
    have e2 : true = s := congrArg Prod.snd e
    exact ⟨e2.symm, by have := j.isLt; omega⟩
  · rintro ⟨rfl, hv⟩
    refine ⟨⟨Fronteira418.varPHP (p := b + 1) (b := b) ⟨0, Nat.succ_pos b⟩ ⟨v, hv⟩, true⟩,
      List.mem_ofFn.mpr ⟨⟨v, hv⟩, rfl⟩, ?_⟩
    show (v + b * 0, true) = (v, true)
    rw [Nat.mul_zero, Nat.add_zero]

theorem oBlocoDoPrimeiro_na_entrada (b : ℕ) : oBlocoDoPrimeiro b ∈ aEntradaDosPombos b := by
  unfold aEntradaDosPombos aFormulaNaFita
  exact List.mem_map.mpr
    ⟨_, Fronteira418.QWEN.bloco_na_verdadeira (p := b + 1) (b := b) ⟨0, Nat.succ_pos b⟩, rfl⟩

/-- O par cru `¬x₀ⱼ ∨ ¬x_{o+1, j}`. -/
def oParCru (b o j : ℕ) : List (ℕ × Bool) := [(j, false), (aLetraDoOutro b o j, false)]

theorem oParCru_na_entrada (b o j : ℕ) (ho : o < b) (hj : j < b) :
    oParCru b o j ∈ aEntradaDosPombos b := by
  have hu : (Fronteira418.varPHP (p := b + 1) (b := b) ⟨0, Nat.succ_pos b⟩ ⟨j, hj⟩).val = j := by
    simp [o_valor_do_pombo]
  have hv : (Fronteira418.varPHP (p := b + 1) (b := b) ⟨o + 1, by omega⟩ ⟨j, hj⟩).val =
      aLetraDoOutro b o j :=
    rfl
  have hc : Fronteira418.compPHP (Fronteira418.varPHP (p := b + 1) (b := b) ⟨0, Nat.succ_pos b⟩ ⟨j, hj⟩) =
      Fronteira418.compPHP (Fronteira418.varPHP (p := b + 1) (b := b) ⟨o + 1, by omega⟩ ⟨j, hj⟩) := by
    rw [Fronteira418.QWEN.compPHP_varPHP, Fronteira418.QWEN.compPHP_varPHP]
  have hne : Fronteira418.varPHP (p := b + 1) (b := b) ⟨0, Nat.succ_pos b⟩ ⟨j, hj⟩ ≠
      Fronteira418.varPHP (p := b + 1) (b := b) ⟨o + 1, by omega⟩ ⟨j, hj⟩ := by
    intro e
    have h : (0 : ℕ) = o + 1 := congrArg Fin.val (Fronteira418.QWEN.varPHP_injective e).1
    omega
  unfold aEntradaDosPombos aFormulaNaFita
  refine List.mem_map.mpr ⟨_, Fronteira418.QWEN.par_na_verdadeira _ _ hc hne, ?_⟩
  simp only [Fronteira418.parNegativoPHP, List.map_cons, List.map_nil, hu, hv, oParCru]

/-! ## As faces da casa dos pombos estão na sombra da máquina -/

theorem mem_marca_da_sombra {n : ℕ} (hn : 0 < n) (C : List (ℕ × Bool)) (p : Fin n × Bool) :
    p ∈ OLimiteComoSombra.marca (AMaquinaDasMortesDecide.comoC n hn C) ↔
      ∃ q ∈ C, (aLetraDaSombra hn q.1, q.2) = p := by
  unfold OLimiteComoSombra.marca AMaquinaDasMortesDecide.comoC
  constructor
  · intro h
    obtain ⟨l, hl, e⟩ := List.mem_map.mp (List.mem_toFinset.mp h)
    obtain ⟨q, hq, rfl⟩ := List.mem_map.mp hl
    exact ⟨q, hq, e⟩
  · rintro ⟨q, hq, e⟩
    exact List.mem_toFinset.mpr (List.mem_map.mpr ⟨_, List.mem_map.mpr ⟨q, hq, rfl⟩, e⟩)

theorem a_marca_esta_na_sombra {n : ℕ} (hn : 0 < n) (f : List (List (ℕ × Bool)))
    (C : List (ℕ × Bool)) (hC : C ∈ f) :
    OLimiteComoSombra.marca (AMaquinaDasMortesDecide.comoC n hn C) ∈
      OLimiteComoSombra.sombra (AMaquinaDasMortesDecide.comoCNF n hn f) := by
  unfold OLimiteComoSombra.sombra AMaquinaDasMortesDecide.comoCNF
  exact List.mem_toFinset.mpr (List.mem_map.mpr ⟨_, List.mem_map.mpr ⟨C, hC, rfl⟩, rfl⟩)

theorem a_face_do_bloco {n : ℕ} (hn : 0 < n) (b : ℕ) (f : List (List (ℕ × Bool)))
    (hB : oBlocoDoPrimeiro b ∈ f) (t : ℕ → ℕ) :
    aFaceDoResto hn b 0 t ∈ OLimiteComoSombra.sombra (AMaquinaDasMortesDecide.comoCNF n hn f) := by
  have e : aFaceDoResto hn b 0 t =
      OLimiteComoSombra.marca (AMaquinaDasMortesDecide.comoC n hn (oBlocoDoPrimeiro b)) := by
    ext p
    rw [mem_aFaceDoResto, mem_marca_da_sombra]
    constructor
    · rintro (⟨j, ⟨_, hj⟩, rfl⟩ | ⟨j, hj, _⟩)
      · exact ⟨(j, true), (mem_oBlocoDoPrimeiro b j true).mpr ⟨rfl, hj⟩, rfl⟩
      · exact absurd hj (Nat.not_lt_zero j)
    · rintro ⟨⟨v, s⟩, hq, rfl⟩
      obtain ⟨rfl, hv⟩ := (mem_oBlocoDoPrimeiro b v s).mp hq
      exact Or.inl ⟨v, ⟨Nat.zero_le v, hv⟩, rfl⟩
  rw [e]
  exact a_marca_esta_na_sombra hn f _ hB

theorem a_face_do_par {n : ℕ} (hn : 0 < n) (b o j : ℕ) (f : List (List (ℕ × Bool)))
    (hP : oParCru b o j ∈ f) :
    aFaceDoPar hn b o j ∈ OLimiteComoSombra.sombra (AMaquinaDasMortesDecide.comoCNF n hn f) := by
  have e : aFaceDoPar hn b o j =
      OLimiteComoSombra.marca (AMaquinaDasMortesDecide.comoC n hn (oParCru b o j)) := by
    ext p
    rw [mem_aFaceDoPar, mem_marca_da_sombra]
    constructor
    · rintro (rfl | rfl)
      · exact ⟨(j, false), by simp [oParCru], rfl⟩
      · exact ⟨(aLetraDoOutro b o j, false), by simp [oParCru], rfl⟩
    · rintro ⟨q, hq, rfl⟩
      have hq' : q = (j, false) ∨ q = (aLetraDoOutro b o j, false) := by
        simpa [oParCru] using hq
      rcases hq' with rfl | rfl
      · exact Or.inl rfl
      · exact Or.inr rfl
  rw [e]
  exact a_marca_esta_na_sombra hn f _ hP

/-! ## A rodada `b` da máquina na casa dos pombos -/

/-- ★ **A RODADA DOS POMBOS.** Na entrada da casa dos pombos verdadeira com `b + 1` pombos e `b`
buracos, a rodada `b` da máquina das mortes tem ao menos `b^b` vetores. -/
theorem a_rodada_dos_pombos (b : ℕ) :
    b ^ b ≤ (AMaquinaDasMortesNaFita.rodada^[b] (AMaquinaDasMortesNaFita.inicial
      (codificaSoFormula (aEntradaDosPombos b)).length (aEntradaDosPombos b))).length := by
  have hf := (AMaquinaDasMortesNaFita.indices (aEntradaDosPombos b)).1
  have hL := AMaquinaDasMortesDecide.L_pos (aEntradaDosPombos b)
  have hO : ∀ o < b, ∀ j < b, aLetraDoOutro b o j < (codificaSoFormula (aEntradaDosPombos b)).length :=
    fun o ho j hj => hf _ (oParCru_na_entrada b o j ho hj) (aLetraDoOutro b o j, false)
      (by simp [oParCru])
  have hb : b ≤ (codificaSoFormula (aEntradaDosPombos b)).length := by
    rcases Nat.eq_zero_or_pos b with h | h
    · omega
    · have h1 := hO 0 h 0 h
      have h2 := aLetraDoOutro_ge b 0 0
      omega
  rw [AMaquinaDasMortesDecide.o_tamanho_e_a_sombra hL _ hf b hb]
  exact a_sombra_cresce hL b b hb hO _
    (fun t => a_face_do_bloco hL b _ (oBlocoDoPrimeiro_na_entrada b) t)
    (fun o ho j hj => a_face_do_par hL b o j _ (oParCru_na_entrada b o j ho hj))

/-! ## O comprimento da entrada -/

theorem comprimento_flatMap_le {α β : Type} (g : α → List β) (M : ℕ) :
    ∀ l : List α, (∀ a ∈ l, (g a).length ≤ M) → (l.flatMap g).length ≤ l.length * M
  | [], _ => by simp
  | a :: l, h => by
    rw [List.flatMap_cons, List.length_append, List.length_cons, Nat.add_mul, Nat.one_mul]
    have h1 := h a (List.mem_cons.mpr (Or.inl rfl))
    have h2 := comprimento_flatMap_le g M l (fun x hx => h x (List.mem_cons.mpr (Or.inr hx)))
    omega

theorem comprimento_da_entrada (f : List (List (ℕ × Bool))) :
    (codificaSoFormula f).length = (f.flatMap codificaClausula).length + 2 := by
  rw [AMaquinaDasMortesNaFita.sem_formula]
  simp

theorem comprimento_cota (f : List (List (ℕ × Bool))) (W N : ℕ)
    (hW : ∀ C ∈ f, C.length ≤ W) (hN : ∀ C ∈ f, ∀ q ∈ C, q.1 < N) :
    (codificaSoFormula f).length ≤ f.length * (W * N + 1) + 2 := by
  rw [comprimento_da_entrada]
  have hF : (f.flatMap codificaClausula).length ≤ f.length * (W * N + 1) := by
    apply comprimento_flatMap_le
    intro C hC
    have hc : (codificaClausula C).length = (C.flatMap codificaLiteral).length + 1 := by
      simp [codificaClausula]
    have hl : (C.flatMap codificaLiteral).length ≤ C.length * N := by
      apply comprimento_flatMap_le
      intro q hq
      have h1 : (codificaLiteral q).length = q.1 + 1 := by simp [codificaLiteral]
      have h2 := hN C hC q hq
      omega
    have hw : C.length * N ≤ W * N := Nat.mul_le_mul (hW C hC) (le_refl N)
    omega
  omega

theorem indices_da_entrada (b : ℕ) : ∀ C ∈ aEntradaDosPombos b, ∀ q ∈ C, q.1 < (b + 1) * b := by
  intro C hC q hq
  unfold aEntradaDosPombos aFormulaNaFita at hC
  obtain ⟨D, _, rfl⟩ := List.mem_map.mp hC
  obtain ⟨l, _, rfl⟩ := List.mem_map.mp hq
  exact l.var.isLt

theorem clausula_curta (b : ℕ) (hb : 1 ≤ b) : ∀ C ∈ aEntradaDosPombos b, C.length ≤ b + 1 := by
  intro C hC
  unfold aEntradaDosPombos aFormulaNaFita at hC
  obtain ⟨D, hD, rfl⟩ := List.mem_map.mp hC
  rw [List.length_map]
  unfold Fronteira418.QWEN.phpVerdadeira at hD
  rcases List.mem_append.mp hD with h | h
  · obtain ⟨i, hi⟩ := List.mem_ofFn.mp h
    subst hi
    simp only [Fronteira418.blocoPHP, List.length_ofFn]
    omega
  · obtain ⟨uv, _, e⟩ := List.mem_filterMap.mp h
    try dsimp only at e
    split at e
    · cases e
      show 2 ≤ b + 1
      omega
    · cases e

theorem quantas_clausulas (b : ℕ) :
    (aEntradaDosPombos b).length ≤ (b + 1) + ((b + 1) * b) * ((b + 1) * b) := by
  unfold aEntradaDosPombos aFormulaNaFita Fronteira418.QWEN.phpVerdadeira
  rw [List.length_map, List.length_append, List.length_ofFn]
  apply Nat.add_le_add_left
  apply (List.length_filterMap_le _ _).trans
  exact le_of_eq (by rw [List.length_product, List.length_finRange])

/-- O comprimento da entrada da casa dos pombos é polinomial em `b`: `L ≤ 8 (b + 1)^7`. -/
theorem o_comprimento_dos_pombos (b : ℕ) (hb : 1 ≤ b) :
    (codificaSoFormula (aEntradaDosPombos b)).length ≤ 8 * (b + 1) ^ 7 := by
  have h1 := comprimento_cota (aEntradaDosPombos b) (b + 1) ((b + 1) * b)
    (clausula_curta b hb) (indices_da_entrada b)
  have h2 := quantas_clausulas b
  have h3 : (aEntradaDosPombos b).length * ((b + 1) * ((b + 1) * b) + 1) ≤
      ((b + 1) + ((b + 1) * b) * ((b + 1) * b)) * ((b + 1) * ((b + 1) * b) + 1) :=
    Nat.mul_le_mul h2 (le_refl _)
  have h4 : 8 * (b + 1) ^ 7 =
      (((b + 1) + ((b + 1) * b) * ((b + 1) * b)) * ((b + 1) * ((b + 1) * b) + 1) + 2) +
        (7 * b ^ 7 + 52 * b ^ 6 + 162 * b ^ 5 + 274 * b ^ 4 + 274 * b ^ 3 + 164 * b ^ 2 +
          54 * b + 5) := by
    ring
  omega

/-! ## A maior rodada não é polinomial -/

/-- ★★ **A MAIOR RODADA NÃO É POLINOMIAL.** Para todo expoente `c` há uma casa dos pombos
verdadeira cuja rodada `b` na máquina das mortes excede `L^c`, `L` o comprimento da entrada.
É a parede desta máquina (nesta ordem das letras); não é Haken e não é cota de passos de TM. -/
theorem a_maior_rodada_nao_e_polinomial (c : ℕ) :
    ∃ b, (codificaSoFormula (aEntradaDosPombos b)).length ^ c <
      (AMaquinaDasMortesNaFita.rodada^[b] (AMaquinaDasMortesNaFita.inicial
        (codificaSoFormula (aEntradaDosPombos b)).length (aEntradaDosPombos b))).length := by
  refine ⟨20 * c + 2, ?_⟩
  have hb2 : 2 ≤ 20 * c + 2 := by omega
  have hL := o_comprimento_dos_pombos (20 * c + 2) (by omega)
  have h83 : 8 ≤ (20 * c + 2 + 1) ^ 3 :=
    calc 8 = 2 ^ 3 := by norm_num
      _ ≤ (20 * c + 2 + 1) ^ 3 := Nat.pow_le_pow_left (by omega) 3
  have h8 : 8 * (20 * c + 2 + 1) ^ 7 ≤ (20 * c + 2 + 1) ^ 10 :=
    calc 8 * (20 * c + 2 + 1) ^ 7 ≤ (20 * c + 2 + 1) ^ 3 * (20 * c + 2 + 1) ^ 7 :=
          Nat.mul_le_mul h83 (le_refl _)
      _ = (20 * c + 2 + 1) ^ 10 := by ring
  have hA : 20 * c + 2 + 1 ≤ (20 * c + 2) * (20 * c + 2) := by
    have := Nat.mul_le_mul (le_refl (20 * c + 2)) hb2
    omega
  have hA20 : (20 * c + 2 + 1) ^ 10 ≤ (20 * c + 2) ^ 20 :=
    calc (20 * c + 2 + 1) ^ 10 ≤ ((20 * c + 2) * (20 * c + 2)) ^ 10 := Nat.pow_le_pow_left hA 10
      _ = (20 * c + 2) ^ 20 := by ring
  have hc1 : (codificaSoFormula (aEntradaDosPombos (20 * c + 2))).length ^ c ≤
      (20 * c + 2) ^ (20 * c) :=
    calc (codificaSoFormula (aEntradaDosPombos (20 * c + 2))).length ^ c
        ≤ ((20 * c + 2 + 1) ^ 10) ^ c := Nat.pow_le_pow_left (hL.trans h8) c
      _ ≤ ((20 * c + 2) ^ 20) ^ c := Nat.pow_le_pow_left hA20 c
      _ = (20 * c + 2) ^ (20 * c) := (pow_mul (20 * c + 2) 20 c).symm
  have hc2 : (20 * c + 2) ^ (20 * c) < (20 * c + 2) ^ (20 * c + 2) :=
    Nat.pow_lt_pow_right (by omega) (by omega)
  exact lt_of_lt_of_le (lt_of_le_of_lt hc1 hc2) (a_rodada_dos_pombos (20 * c + 2))

/-- Corolário: nenhum expoente `c` cota todas as rodadas da máquina por `L^c` na casa dos pombos. -/
theorem nenhum_polinomio_cota_as_rodadas (c : ℕ) :
    ¬ ∀ b, (AMaquinaDasMortesNaFita.rodada^[b] (AMaquinaDasMortesNaFita.inicial
        (codificaSoFormula (aEntradaDosPombos b)).length (aEntradaDosPombos b))).length ≤
        (codificaSoFormula (aEntradaDosPombos b)).length ^ c := by
  intro h
  obtain ⟨b, hb⟩ := a_maior_rodada_nao_e_polinomial c
  exact absurd (h b) (Nat.not_le.mpr hb)

end ParedeDasMortes418

#print axioms ParedeDasMortes418.aLetraDoOutro_inj
#print axioms ParedeDasMortes418.mem_aFaceDoResto
#print axioms ParedeDasMortes418.a_morte_da_letra
#print axioms ParedeDasMortes418.o_par_sobrevive
#print axioms ParedeDasMortes418.invariante_dos_pombos
#print axioms ParedeDasMortes418.a_sombra_cresce
#print axioms ParedeDasMortes418.mem_oBlocoDoPrimeiro
#print axioms ParedeDasMortes418.oParCru_na_entrada
#print axioms ParedeDasMortes418.a_face_do_bloco
#print axioms ParedeDasMortes418.a_face_do_par
#print axioms ParedeDasMortes418.a_rodada_dos_pombos
#print axioms ParedeDasMortes418.comprimento_cota
#print axioms ParedeDasMortes418.clausula_curta
#print axioms ParedeDasMortes418.quantas_clausulas
#print axioms ParedeDasMortes418.o_comprimento_dos_pombos
#print axioms ParedeDasMortes418.a_maior_rodada_nao_e_polinomial
#print axioms ParedeDasMortes418.nenhum_polinomio_cota_as_rodadas



/-!
# Os passos da máquina das mortes

`AParedeDaMaquinaDasMortes` mede as listas da máquina das mortes na casa dos pombos verdadeira. Aqui a
medida passa das listas para os passos da máquina TM2 do Mathlib, no contrato
`Turing.TM2OutputsInTime`, e da máquina das mortes para toda máquina de fita que guarde a rodada.

O crescimento das pilhas não é provado aqui: vem de `GoalPNP.WordBudget.run_growth` (em `t` passos de
uma máquina `M`, cada pilha cresce no máximo `t · maxPushes M` células) e de `Pair418.tape_growth` (a
soma das pilhas cresce no máximo `t · rate M`).

* `antes_da_parada`: no contrato, uma configuração alcançada em `t` passos e a parada em `s` passos
  dão `t ≤ s`. `a_corrida_cabe_no_relogio`: toda configuração da corrida que escreve a saída em `n`
  passos é alcançada em no máximo `n` passos.
* `a_maquina_das_mortes_empilha_ate_tres`: `maxPushes mortesTM ≤ 3`.
* `a_rodada_e_alcancada`: para toda fórmula e todo `b ≤ L`, a máquina das mortes passa pela
  configuração em que a pilha `S` guarda a rodada `b` (`blocos (rodada^[b] (inicial L f))`).
* ★ `a_rodada_cota_os_passos`: para toda fórmula e todo `b ≤ L`, se a máquina das mortes escreve a
  saída em `n` passos, a rodada `b` tem no máximo `3 n` vetores. `a_maior_sombra_cota_os_passos`:
  `tamanho f ≤ 3 n`. `o_relogio_e_a_maior_sombra`: o relógio da máquina fica entre `tamanho f / 3` e
  `400 (L + 1)³ (tamanho f + 1)³`.
* ★★ `os_passos_dos_pombos`: na casa dos pombos verdadeira com `b + 1` pombos e `b` buracos,
  `b^b ≤ 3 n`. `os_passos_passam_de_toda_potencia`: para todo `c` há `b` com `L^c < n`.
* ★★★ `nenhum_polinomio_e_relogio_da_maquina_das_mortes`: não há polinômio `p` tal que, em toda
  fórmula, a máquina das mortes escreva alguma saída em `p(L)` passos.
  `a_maquina_das_mortes_nao_testemunha_a_fronteira`: nenhum habitante de
  `Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT` é a máquina das mortes
  com os alfabetos idênticos.
* ★★★ `quem_guarda_a_sombra_dos_pombos_passa_de_todo_polinomio`: para toda máquina de fita `M` e todo
  polinômio `p` há `b` tal que, na casa dos pombos verdadeira com `b + 1` pombos e `b` buracos, de
  comprimento `L`, `M` não vai em `p(L)` passos de uma fita com no máximo `L` células a uma fita com
  tantas células quantos são os vetores da rodada `b`. As células contam-se somando todas as pilhas
  (`Pair418.cells`).
  `quem_habita_a_fronteira_nao_guarda_a_sombra`: para todo habitante do tipo de `AFronteira` há `b`
  tal que, na casa dos pombos com `b + 1` pombos e `b` buracos, nenhuma configuração da sua corrida
  tem na fita tantas células quantos são os vetores da rodada `b`.

Limite: a parede dos passos é da máquina das mortes, nesta ordem das letras. A parede de quem guarda é
de quem escreve a rodada inteira na fita, uma célula por vetor ao menos: não diz que não há máquina de
relógio polinomial, não diz como decidir sem guardar, e vale para todo habitante do tipo de
`AFronteira`, haja ou não habitante. Não é a cota de Haken (resolução em geral, [KNOWN], fora do
kernel). `AFronteira` segue [OPEN].

Sem sorry, sem axioma novo.
-/

set_option autoImplicit false

namespace PassosDasMortes418

open TGLExt TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.AMaquinaDasMortesNaFita
open ParedeDasMortes418

/-! ## A parada, no contrato -/

/-- Um passo sobre a configuração; depois da parada, nada. É a função que o contrato
`StateTransition.EvalsTo` itera. -/
def oPasso (M : Turing.FinTM2) : Option M.Cfg → Option M.Cfg := flip bind M.step

theorem oPasso_none (M : Turing.FinTM2) : oPasso M none = none := rfl

theorem oPasso_iter_none (M : Turing.FinTM2) : ∀ j : ℕ, (oPasso M)^[j] none = none
  | 0 => rfl
  | j + 1 => by
    rw [Function.iterate_succ_apply, oPasso_none]
    exact oPasso_iter_none M j

/-- Depois da parada não há configuração. -/
theorem depois_da_parada (M : Turing.FinTM2) {r : Option M.Cfg}
    (hr : ∀ c : M.Cfg, r = some c → c.l = none) (j : ℕ) : (oPasso M)^[j + 1] r = none := by
  have h1 : oPasso M r = none := by
    cases r with
    | none => rfl
    | some c =>
      have hl := hr c rfl
      obtain ⟨l, v, S⟩ := c
      simp only at hl
      subst hl
      rfl
  rw [Function.iterate_succ_apply, h1]
  exact oPasso_iter_none M j

/-- Uma configuração alcançada em `t` passos e a parada em `s` passos: `t ≤ s`. -/
theorem antes_da_parada (M : Turing.FinTM2) {a x : M.Cfg} {r : Option M.Cfg} {t s : ℕ}
    (hx : (oPasso M)^[t] (some a) = some x) (hs : (oPasso M)^[s] (some a) = r)
    (hr : ∀ c : M.Cfg, r = some c → c.l = none) : t ≤ s := by
  by_contra hc
  obtain ⟨j, rfl⟩ : ∃ j, t = (j + 1) + s := ⟨t - s - 1, by omega⟩
  rw [Function.iterate_add_apply, hs, depois_da_parada M hr j] at hx
  cases hx

/-- A configuração da saída é de parada. -/
theorem a_saida_e_parada (M : Turing.FinTM2) (o : Option (List (M.Γ M.k₁))) :
    ∀ c : M.Cfg, Option.map (Turing.haltList M) o = some c → c.l = none := by
  intro c hc
  cases o with
  | none => simp at hc
  | some out =>
    have e : Turing.haltList M out = c := Option.some.inj hc
    subst e
    rfl

/-- Toda configuração da corrida que escreve a saída em `n` passos é alcançada em no máximo `n`
passos. -/
theorem a_corrida_cabe_no_relogio (M : Turing.FinTM2) (w : List (M.Γ M.k₀))
    (o : Option (List (M.Γ M.k₁))) (n : ℕ) (h : Turing.TM2OutputsInTime M w o n) {t : ℕ} {x : M.Cfg}
    (hx : (oPasso M)^[t] (some (Turing.initList M w)) = some x) : t ≤ n :=
  (antes_da_parada M hx h.evals_in_steps (a_saida_e_parada M o)).trans h.steps_le_m

/-! ## A máquina das mortes: três empilhamentos por rótulo -/

/-- Nenhum rótulo do programa da máquina das mortes empilha mais de três vezes. -/
theorem a_maquina_das_mortes_empilha_ate_tres : GoalPNP.WordBudget.maxPushes mortesTM ≤ 3 := by
  unfold GoalPNP.WordBudget.maxPushes
  refine Finset.sup_le (fun l _ => ?_)
  cases l <;> decide

theorem os_passos_de_uma_corrida {n : ℕ} {a b : Cf} (h : Runs n a b) :
    ∃ t, (oPasso mortesTM)^[t] (some a) = some b := by
  obtain ⟨h⟩ := h
  exact ⟨h.steps, h.evals_in_steps⟩

theorem a_pilha_S_comeca_vazia (w : List Simbolo) :
    (Turing.initList mortesTM w).stk (K.w W.S) = [] :=
  (congrArg (fun c : Cf => c.stk (K.w W.S)) (init_eq w)).trans rfl

/-- Na máquina das mortes: uma configuração da corrida que escreve a saída em `n` passos tem, numa
pilha que começa vazia, no máximo `3 n` células. O crescimento é `GoalPNP.WordBudget.run_growth`. -/
theorem a_pilha_cota_o_relogio {w : List Simbolo} {o : Option (List Bool)} {n : ℕ}
    (h : Turing.TM2OutputsInTime mortesTM w o n) {t : ℕ} {x : Cf}
    (hx : (oPasso mortesTM)^[t] (some (Turing.initList mortesTM w)) = some x)
    (k : K) {lx : List (Γ k)} (h0 : (Turing.initList mortesTM w).stk k = [])
    (hxk : x.stk k = lx) : lx.length ≤ 3 * n := by
  subst hxk
  have h1 := GoalPNP.WordBudget.run_growth mortesTM t _ x hx k
  rw [h0] at h1
  have h2 : t * GoalPNP.WordBudget.maxPushes mortesTM ≤ n * 3 :=
    Nat.mul_le_mul (a_corrida_cabe_no_relogio mortesTM w o n h hx)
      a_maquina_das_mortes_empilha_ate_tres
  simp only [List.length_nil] at h1
  omega

/-! ## A rodada `b` na fita -/

/-- As `b` primeiras rodadas: de `j + b` letras por matar, a máquina chega a `j`, com a rodada `b`
na pilha `S`. -/
theorem as_primeiras_rodadas : ∀ (b j : ℕ) (S' : List (List Bool)) (σ : Reg) (e : List Simbolo)
    (p : Pi), (∀ v ∈ S', v.length = 2 * (j + b)) → p.Z = List.replicate (j + b) Cel.z →
    p.S = blocos S' → p.A = [] → p.B = [] → p.C = [] → p.R = [] → p.R2 = [] → p.Sd = [] →
    p.Ad = [] → p.Bd = [] →
    ∃ (t : ℕ) (σ' : Reg), Runs t (cfg .rod σ e p)
      (cfg .rod σ' e { p with Z := List.replicate j Cel.z, S := blocos (rodada^[b] S') })
  | 0, j, S', σ, e, p, _, hZ, hS, _, _, _, _, _, _, _, _ => by
    refine ⟨0, σ, (Runs.refl _).conv rfl (cfg_eq rfl ?_) le_rfl⟩
    apply AMaquinaDasMortesNaFita.Pi.ext <;> simp [hZ, hS]
  | b + 1, j, S', σ, e, p, hlen, hZ, hS, hA, hB, hC, hR, hR2, hSd, hAd, hBd => by
    have hlen' : ∀ v ∈ S', v.length = 2 * (j + b) + 2 := fun v hv => by rw [hlen v hv]; ring
    obtain ⟨σ1, h1⟩ := rodada_maquina (2 * (j + b)) (rodada S').length S' σ e p
      (List.replicate (j + b) Cel.z) hlen' le_rfl
      (by rw [hZ, ← Nat.add_assoc, List.replicate_succ]) hS hA hB hC hR hR2 hSd hAd hBd
    obtain ⟨t2, σ2, h2⟩ := as_primeiras_rodadas b j (rodada S') σ1 e
      { p with Z := List.replicate (j + b) Cel.z, S := blocos (rodada S') }
      (rodada_len (2 * (j + b)) S' hlen') rfl rfl hA hB hC hR hR2 hSd hAd hBd
    refine ⟨_, σ2, (h1.trans h2).conv rfl (cfg_eq rfl ?_) le_rfl⟩
    apply AMaquinaDasMortesNaFita.Pi.ext <;> simp [Function.iterate_succ_apply]

/-- Para toda fórmula e todo `b ≤ L`, a máquina passa pela configuração em que a pilha `S` guarda a
rodada `b`. -/
theorem a_rodada_e_alcancada (f : List (List (ℕ × Bool))) (b : ℕ)
    (hb : b ≤ (codificaSoFormula f).length) :
    ∃ (t : ℕ) (σ' : Reg) (p' : Pi),
      Runs t (Turing.initList mortesTM (codificaSoFormula f)) (cfg .rod σ' [] p') ∧
      p'.S = blocos (rodada^[b] (inicial (codificaSoFormula f).length f)) := by
  set w := codificaSoFormula f with hw
  set L := w.length with hL
  obtain ⟨i1, i2, i3⟩ := indices f
  rw [← hw, ← hL] at i1 i2 i3
  obtain ⟨σ1, h1⟩ := len_laco w r0 vazio
  obtain ⟨σ2, h2⟩ := vol_laco w.reverse σ1 []
    { vazio with E := (w.map Cel.sy).reverse ++ vazio.E, Z := List.replicate w.length Cel.z ++ vazio.Z }
    (by simp [vazio, List.map_reverse])
  have hw' : w.reverse.reverse ++ [] = f.flatMap codificaClausula ++ [Simbolo.fimF, Simbolo.sep] := by
    rw [List.reverse_reverse, List.append_nil, hw, sem_formula]
  rw [hw'] at h2
  obtain ⟨σ3, h3⟩ := clausulas L (inicial L f).length f [] σ2
    { { vazio with E := (w.map Cel.sy).reverse ++ vazio.E, Z := List.replicate w.length Cel.z ++ vazio.Z } with E := [] }
    i1 i2 (by simp) (le_of_eq rfl) (by simp [vazio, hL]) rfl rfl rfl rfl rfl
  have hS0 : ∀ v ∈ inicial L f, v.length = 2 * L := by
    unfold inicial
    exact (fun v hv => by
      have key : ∀ (g : List (List (ℕ × Bool))) (S : List (List Bool)), (∀ v ∈ S, v.length = 2 * L) →
          ∀ v ∈ g.foldl (fun S C => ins S (vetor L C)) S, v.length = 2 * L := by
        intro g
        induction g with
        | nil => intro S hS; simpa using hS
        | cons C g ih => intro S hS; exact ih _ (ins_len (2 * L) S _ hS (vetor_len L C))
      exact key f [] (by simp) v hv)
  obtain ⟨j, hj⟩ : ∃ j, L = j + b := ⟨L - b, by omega⟩
  obtain ⟨t4, σ4, h4⟩ := as_primeiras_rodadas b j (inicial L f) σ3 []
    { { { vazio with E := (w.map Cel.sy).reverse ++ vazio.E, Z := List.replicate w.length Cel.z ++ vazio.Z } with E := [] } with S := blocos (inicial L f) }
    (by rw [← hj]; exact hS0) (by rw [← hj]; simp [vazio, hL]) rfl rfl rfl rfl rfl rfl rfl rfl rfl
  have hchain := ((h1.trans h2).trans (h3.conv rfl rfl le_rfl)).trans h4
  rw [init_eq]
  exact ⟨_, σ4, _, hchain, rfl⟩

/-! ## A sombra cota o relógio -/

/-- ★ **A RODADA COTA OS PASSOS.** Para toda fórmula e todo `b ≤ L`: se a máquina das mortes escreve a
saída em `n` passos, a rodada `b` tem no máximo `3 n` vetores. -/
theorem a_rodada_cota_os_passos (f : List (List (ℕ × Bool))) (b : ℕ)
    (hb : b ≤ (codificaSoFormula f).length) (o : Option (List Bool)) (n : ℕ)
    (h : Turing.TM2OutputsInTime mortesTM (codificaSoFormula f) o n) :
    (rodada^[b] (inicial (codificaSoFormula f).length f)).length ≤ 3 * n := by
  obtain ⟨t, σ', p', hrun, hS⟩ := a_rodada_e_alcancada f b hb
  obtain ⟨t', ht'⟩ := os_passos_de_uma_corrida hrun
  have h4 := a_pilha_cota_o_relogio h ht' (K.w W.S)
    (lx := blocos (rodada^[b] (inicial (codificaSoFormula f).length f)))
    (a_pilha_S_comeca_vazia (codificaSoFormula f)) hS
  have h5 : (rodada^[b] (inicial (codificaSoFormula f).length f)).length ≤
      (blocos (rodada^[b] (inicial (codificaSoFormula f).length f))).length :=
    flat_len (fun v : List Bool => v.map cel ++ [Cel.s]) (fun v => by simp) _
  exact h5.trans h4

/-- A maior sombra cota os passos: `tamanho f ≤ 3 n`. -/
theorem a_maior_sombra_cota_os_passos (f : List (List (ℕ × Bool))) (o : Option (List Bool)) (n : ℕ)
    (h : Turing.TM2OutputsInTime mortesTM (codificaSoFormula f) o n) : tamanho f ≤ 3 * n := by
  unfold tamanho
  refine List.max_le_of_forall_le _ _ (fun a ha => ?_)
  obtain ⟨k, hk, rfl⟩ := List.mem_map.mp ha
  exact a_rodada_cota_os_passos f k (by have := List.mem_range.mp hk; omega) o n h

/-- ★ **O RELÓGIO É A MAIOR SOMBRA, A MENOS DE POLINÔMIO.** A máquina das mortes não escreve a saída
em menos de `tamanho f / 3` passos, e escreve `[decideSAT f]` em `400 (L + 1)³ (tamanho f + 1)³`. -/
theorem o_relogio_e_a_maior_sombra (f : List (List (ℕ × Bool))) :
    (∀ (o : Option (List Bool)) (n : ℕ),
      Turing.TM2OutputsInTime mortesTM (codificaSoFormula f) o n → tamanho f ≤ 3 * n) ∧
    Nonempty (Turing.TM2OutputsInTime mortesTM (codificaSoFormula f)
      (some (codificaSaida (decideSAT f)))
      (400 * ((codificaSoFormula f).length + 1) ^ 3 * (tamanho f + 1) ^ 3)) := by
  refine ⟨fun o n h => a_maior_sombra_cota_os_passos f o n h, ?_⟩
  have h := a_saida f
  rw [AMaquinaDasMortesDecide.a_ponte] at h
  obtain ⟨h⟩ := h
  exact ⟨AMaquinaDasMortesDecide.saida_mono h (tempo_poli _ _)⟩

/-! ## A casa dos pombos, em passos -/

theorem o_buraco_cabe_no_comprimento (b : ℕ) :
    b ≤ (codificaSoFormula (aEntradaDosPombos b)).length := by
  rcases Nat.eq_zero_or_pos b with h | h
  · omega
  · have hf := (indices (aEntradaDosPombos b)).1
    have h1 : aLetraDoOutro b 0 0 < (codificaSoFormula (aEntradaDosPombos b)).length :=
      hf _ (oParCru_na_entrada b 0 0 h h) (aLetraDoOutro b 0 0, false) (by simp [oParCru])
    have h2 := aLetraDoOutro_ge b 0 0
    omega

/-- ★★ **OS PASSOS DOS POMBOS.** Na casa dos pombos verdadeira com `b + 1` pombos e `b` buracos, se a
máquina das mortes escreve a saída em `n` passos, então `b^b ≤ 3 n`. -/
theorem os_passos_dos_pombos (b : ℕ) (o : Option (List Bool)) (n : ℕ)
    (h : Turing.TM2OutputsInTime mortesTM (codificaSoFormula (aEntradaDosPombos b)) o n) :
    b ^ b ≤ 3 * n :=
  (a_rodada_dos_pombos b).trans
    (a_rodada_cota_os_passos (aEntradaDosPombos b) b (o_buraco_cabe_no_comprimento b) o n h)

/-- ★★ **OS PASSOS PASSAM DE TODA POTÊNCIA.** Para todo expoente `c` há `b` tal que, na casa dos
pombos com `b + 1` pombos e `b` buracos, a máquina das mortes não escreve a saída em `L^c` passos. -/
theorem os_passos_passam_de_toda_potencia (c : ℕ) : ∃ b : ℕ, ∀ (o : Option (List Bool)) (n : ℕ),
    Turing.TM2OutputsInTime mortesTM (codificaSoFormula (aEntradaDosPombos b)) o n →
    (codificaSoFormula (aEntradaDosPombos b)).length ^ c < n := by
  obtain ⟨b, hb⟩ := a_maior_rodada_nao_e_polinomial (c + 2)
  refine ⟨b, fun o n h => ?_⟩
  have hk := a_rodada_cota_os_passos (aEntradaDosPombos b) b (o_buraco_cabe_no_comprimento b) o n h
  have hL2 : 2 ≤ (codificaSoFormula (aEntradaDosPombos b)).length := by
    rw [comprimento_da_entrada]
    omega
  have h4 : 2 ^ 2 ≤ (codificaSoFormula (aEntradaDosPombos b)).length ^ 2 :=
    Nat.pow_le_pow_left hL2 2
  have hpow : (codificaSoFormula (aEntradaDosPombos b)).length ^ (c + 2) =
      (codificaSoFormula (aEntradaDosPombos b)).length ^ c *
        (codificaSoFormula (aEntradaDosPombos b)).length ^ 2 := pow_add _ _ _
  have hmul := Nat.mul_le_mul_left ((codificaSoFormula (aEntradaDosPombos b)).length ^ c) h4
  rw [hpow] at hb
  omega

/-! ## Nenhum polinômio é o relógio -/

/-- Um polinômio de coeficientes naturais fica abaixo de uma potência, para todo `x ≥ 2`. -/
theorem o_polinomio_fica_abaixo_de_uma_potencia (p : Polynomial ℕ) :
    ∃ c : ℕ, ∀ x : ℕ, 2 ≤ x → p.eval x ≤ x ^ c := by
  refine ⟨(∑ i ∈ Finset.range (p.natDegree + 1), p.coeff i) + p.natDegree, fun x hx => ?_⟩
  have h1 : p.eval x ≤ (∑ i ∈ Finset.range (p.natDegree + 1), p.coeff i) * x ^ p.natDegree := by
    rw [Polynomial.eval_eq_sum_range, Finset.sum_mul]
    refine Finset.sum_le_sum (fun i hi => ?_)
    have hi' : i ≤ p.natDegree := by
      have := Finset.mem_range.mp hi
      omega
    exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by omega) hi')
  have h2 : (∑ i ∈ Finset.range (p.natDegree + 1), p.coeff i) ≤
      x ^ (∑ i ∈ Finset.range (p.natDegree + 1), p.coeff i) :=
    (Nat.le_of_lt Nat.lt_two_pow_self).trans (Nat.pow_le_pow_left hx _)
  calc p.eval x ≤ (∑ i ∈ Finset.range (p.natDegree + 1), p.coeff i) * x ^ p.natDegree := h1
    _ ≤ x ^ (∑ i ∈ Finset.range (p.natDegree + 1), p.coeff i) * x ^ p.natDegree :=
        Nat.mul_le_mul_right _ h2
    _ = x ^ ((∑ i ∈ Finset.range (p.natDegree + 1), p.coeff i) + p.natDegree) :=
        (pow_add _ _ _).symm

/-- ★★★ **NENHUM POLINÔMIO É RELÓGIO DA MÁQUINA DAS MORTES.** Não há polinômio `p` tal que, em toda
fórmula, a máquina escreva alguma saída em `p(L)` passos. -/
theorem nenhum_polinomio_e_relogio_da_maquina_das_mortes (p : Polynomial ℕ) :
    ¬ ∀ f : List (List (ℕ × Bool)), ∃ o : Option (List Bool),
      Nonempty (Turing.TM2OutputsInTime mortesTM (codificaSoFormula f) o
        (p.eval (codificaSoFormula f).length)) := by
  intro hp
  obtain ⟨c, hc⟩ := o_polinomio_fica_abaixo_de_uma_potencia p
  obtain ⟨b, hb⟩ := os_passos_passam_de_toda_potencia c
  obtain ⟨o, ⟨h⟩⟩ := hp (aEntradaDosPombos b)
  have h1 := hb o _ h
  have h2 := hc (codificaSoFormula (aEntradaDosPombos b)).length
    (by rw [comprimento_da_entrada]; omega)
  exact absurd h1 (Nat.not_lt.mpr h2)

/-- ★★★ **A MÁQUINA DAS MORTES NÃO TESTEMUNHA A FRONTEIRA.** Nenhum habitante do tipo de `AFronteira`
é a máquina das mortes com os alfabetos idênticos. -/
theorem a_maquina_das_mortes_nao_testemunha_a_fronteira
    (T : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT) :
    T.toTM2ComputableAux ≠ ⟨mortesTM, Equiv.refl Simbolo, Equiv.refl Bool⟩ := by
  obtain ⟨⟨tm, ia, oa⟩, time, out⟩ := T
  intro hT
  have hT' : (⟨tm, ia, oa⟩ : Turing.TM2ComputableAux Simbolo Bool) =
      ⟨mortesTM, Equiv.refl Simbolo, Equiv.refl Bool⟩ := hT
  cases hT'
  refine nenhum_polinomio_e_relogio_da_maquina_das_mortes time
    (fun f => ⟨some (codificaSaida (decideSAT f)), ⟨?_⟩⟩)
  have h := out f
  change Turing.TM2OutputsInTime mortesTM (List.map id (codificaSoFormula f))
    (some (List.map id (codificaSaida (decideSAT f)))) _ at h
  rw [List.map_id, List.map_id] at h
  exact h

/-! ## Quem guarda a sombra, em toda máquina de fita -/

/-- ★★★ **QUEM GUARDA A SOMBRA DOS POMBOS PASSA DE TODO POLINÔMIO.** Para toda máquina de fita `M` e
todo polinômio `p` há `b` tal que, na casa dos pombos verdadeira com `b + 1` pombos e `b` buracos, de
comprimento `L`: de uma configuração com no máximo `L` células na fita, somando todas as pilhas, `M`
não chega em `p(L)` passos a uma configuração com ao menos tantas células quantos são os vetores da
rodada `b` da máquina das mortes. O crescimento da fita é `Pair418.tape_growth`. -/
theorem quem_guarda_a_sombra_dos_pombos_passa_de_todo_polinomio (M : Turing.FinTM2)
    (p : Polynomial ℕ) : ∃ b : ℕ, ∀ (i : ℕ) (c d : M.Cfg),
      Pair418.cells M c ≤ (codificaSoFormula (aEntradaDosPombos b)).length →
      (Pair418.outer M)^[i] (some c) = some d →
      (rodada^[b] (inicial (codificaSoFormula (aEntradaDosPombos b)).length
        (aEntradaDosPombos b))).length ≤ Pair418.cells M d →
      p.eval (codificaSoFormula (aEntradaDosPombos b)).length < i := by
  obtain ⟨e, he⟩ := o_polinomio_fica_abaixo_de_uma_potencia
    (Polynomial.X + p * Polynomial.C (Pair418.rate M))
  obtain ⟨b, hb⟩ := a_maior_rodada_nao_e_polinomial e
  refine ⟨b, fun i c d hinit hsteps hsize => ?_⟩
  have h1 := Pair418.tape_growth M i c d hsteps
  have h2 := he (codificaSoFormula (aEntradaDosPombos b)).length
    (by rw [comprimento_da_entrada]; omega)
  rw [Polynomial.eval_add, Polynomial.eval_X, Polynomial.eval_mul, Polynomial.eval_C] at h2
  by_contra hlow
  have h3 := Nat.mul_le_mul_right (Pair418.rate M) (Nat.le_of_not_lt hlow)
  omega

/-- No começo, a fita guarda só a entrada. -/
theorem a_fita_comeca_com_a_entrada (M : Turing.FinTM2) (w : List (M.Γ M.k₀)) :
    Pair418.cells M (Turing.initList M w) = w.length := by
  unfold Pair418.cells
  rw [Finset.sum_eq_single M.k₀]
  · simp [Turing.initList]
  · intro j _ hj
    simp [Turing.initList, hj]
  · intro h
    exact absurd (Finset.mem_univ _) h

/-- ★★★ **QUEM HABITA A FRONTEIRA NÃO GUARDA A SOMBRA.** Para todo habitante `T` do tipo de
`AFronteira` há `b` tal que, na casa dos pombos verdadeira com `b + 1` pombos e `b` buracos, nenhuma
configuração da corrida de `T` tem na fita, somando todas as pilhas, tantas células quantos são os
vetores da rodada `b` da máquina das mortes. -/
theorem quem_habita_a_fronteira_nao_guarda_a_sombra
    (T : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT) :
    ∃ b : ℕ, ∀ (t : ℕ) (x : T.tm.Cfg),
      (oPasso T.tm)^[t] (some (Turing.initList T.tm
        (List.map T.inputAlphabet.invFun (codificaSoFormula (aEntradaDosPombos b))))) = some x →
      Pair418.cells T.tm x < (rodada^[b] (inicial (codificaSoFormula (aEntradaDosPombos b)).length
        (aEntradaDosPombos b))).length := by
  obtain ⟨b, hb⟩ := quem_guarda_a_sombra_dos_pombos_passa_de_todo_polinomio T.tm T.time
  refine ⟨b, fun t x hx => ?_⟩
  by_contra hge
  have htn := a_corrida_cabe_no_relogio T.tm _ _ _ (T.outputsFun (aEntradaDosPombos b)) hx
  have hlt := hb t _ x (by rw [a_fita_comeca_com_a_entrada]; simp) hx (Nat.le_of_not_lt hge)
  exact Nat.lt_irrefl _ (lt_of_lt_of_le hlt htn)

end PassosDasMortes418
#print axioms PassosDasMortes418.oPasso_none
#print axioms PassosDasMortes418.oPasso_iter_none
#print axioms PassosDasMortes418.depois_da_parada
#print axioms PassosDasMortes418.antes_da_parada
#print axioms PassosDasMortes418.a_saida_e_parada
#print axioms PassosDasMortes418.a_corrida_cabe_no_relogio
#print axioms PassosDasMortes418.a_maquina_das_mortes_empilha_ate_tres
#print axioms PassosDasMortes418.os_passos_de_uma_corrida
#print axioms PassosDasMortes418.a_pilha_S_comeca_vazia
#print axioms PassosDasMortes418.a_pilha_cota_o_relogio
#print axioms PassosDasMortes418.as_primeiras_rodadas
#print axioms PassosDasMortes418.a_rodada_e_alcancada
#print axioms PassosDasMortes418.a_rodada_cota_os_passos
#print axioms PassosDasMortes418.a_maior_sombra_cota_os_passos
#print axioms PassosDasMortes418.o_relogio_e_a_maior_sombra
#print axioms PassosDasMortes418.o_buraco_cabe_no_comprimento
#print axioms PassosDasMortes418.os_passos_dos_pombos
#print axioms PassosDasMortes418.os_passos_passam_de_toda_potencia
#print axioms PassosDasMortes418.o_polinomio_fica_abaixo_de_uma_potencia
#print axioms PassosDasMortes418.nenhum_polinomio_e_relogio_da_maquina_das_mortes
#print axioms PassosDasMortes418.a_maquina_das_mortes_nao_testemunha_a_fronteira
#print axioms PassosDasMortes418.quem_guarda_a_sombra_dos_pombos_passa_de_todo_polinomio
#print axioms PassosDasMortes418.a_fita_comeca_com_a_entrada
#print axioms PassosDasMortes418.quem_habita_a_fronteira_nao_guarda_a_sombra
