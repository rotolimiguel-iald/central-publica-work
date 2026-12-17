import Mathlib
import TGLExt.AFronteiraNaLinguaClassica

/-!
# O separador do grafo é uma operação (candidato, 14/12/2026)

Palavras do operador (14/12/2026): «isso é uma operação, não é ontologia, porque é o
separador do grafo».

A fórmula `A ++ B` é um grafo de cláusulas e variáveis. O separador é o conjunto das
variáveis que os dois lados partilham. Este módulo tipa a operação sobre as fórmulas da
fronteira, sem axioma novo:

* `usa A i`: a variável `i` aparece em `A`.
* `cola A x y`: a palavra que lê `x` onde `A` usa a variável e `y` fora.
* `★ o_separador_reparte_o_sentido`: se toda variável partilhada está no separador `sep`,
  então `A ++ B` é satisfazível se e somente se há uma leitura `x` de `A` e uma leitura `y`
  de `B` que concordam no separador.
* `sem_separador_o_sentido_e_produto`: quando o separador é vazio (nada é partilhado),
  `A ++ B` é satisfazível se e somente se `A` e `B` o são, cada um por si.
* `o_bit_do_sentido_e_o_produto`: nesse caso `decideSAT (A ++ B) = (decideSAT A && decideSAT B)`.

O que NÃO está aqui: cota de passos, nem máquina. A operação custa uma leitura por palavra
do separador: com `k` variáveis no separador são `2^k` concordâncias a conferir. Ela é
polinomial quando o separador cresce como logaritmo do tamanho, e não se prova aqui (nem é
verdade em geral) que toda fórmula tenha separador pequeno. `AFronteira` segue `[OPEN]`.
-/

set_option autoImplicit false

namespace TGLExt.OSeparadorDoGrafo

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

/-- A variável `i` aparece na fórmula `A`. -/
def usa (A : List (List (ℕ × Bool))) (i : ℕ) : Bool :=
  A.any fun C => C.any fun p => p.1 == i

theorem usa_de_literal (A : List (List (ℕ × Bool))) (C : List (ℕ × Bool)) (hC : C ∈ A)
    (p : ℕ × Bool) (hp : p ∈ C) : usa A p.1 = true := by
  unfold usa
  exact List.any_eq_true.mpr ⟨C, hC, List.any_eq_true.mpr ⟨p, hp, beq_self_eq_true _⟩⟩

theorem verifica_append (A B : List (List (ℕ × Bool))) (bs : List Bool) :
    verificaNaFita (A ++ B) bs = (verificaNaFita A bs && verificaNaFita B bs) := by
  unfold verificaNaFita
  rw [List.all_append]

/-- Quem lê mais, cumpre mais: se toda letra lida por `u` é lida igual por `v`, o que `u`
cumpre `v` cumpre. -/
theorem verifica_mono (X : List (List (ℕ × Bool))) (u v : List Bool)
    (hlit : ∀ C ∈ X, ∀ p ∈ C, u[p.1]? = some p.2 → v[p.1]? = some p.2)
    (h : verificaNaFita X u = true) : verificaNaFita X v = true := by
  unfold verificaNaFita at h ⊢
  rw [List.all_eq_true] at h ⊢
  intro C hC
  have hc := h C hC
  rw [List.any_eq_true] at hc ⊢
  obtain ⟨p, hp, hpu⟩ := hc
  exact ⟨p, hp, beq_iff_eq.mpr (hlit C hC p hp (beq_iff_eq.mp hpu))⟩

/-- A palavra colada: `x` onde `A` usa a variável, `y` fora. -/
def cola (A : List (List (ℕ × Bool))) (x y : List Bool) : List Bool :=
  (List.range (max x.length y.length)).map fun i =>
    if usa A i = true then x.getD i false else y.getD i false

theorem cola_get (A : List (List (ℕ × Bool))) (x y : List Bool) (i : ℕ)
    (hi : i < max x.length y.length) :
    (cola A x y)[i]? = some (if usa A i = true then x.getD i false else y.getD i false) := by
  unfold cola
  rw [List.getElem?_map, List.getElem?_range hi]
  rfl

theorem lido_esta_na_fita (x : List Bool) (i : ℕ) (b : Bool) (h : x[i]? = some b) :
    i < x.length := by
  by_contra hn
  rw [List.getElem?_eq_none (Nat.le_of_not_lt hn)] at h
  cases h

theorem getD_do_lido (x : List Bool) (i : ℕ) (b : Bool) (h : x[i]? = some b) :
    x.getD i false = b := by
  rw [List.getD_eq_getElem?_getD, h]
  rfl

theorem cola_esq (A : List (List (ℕ × Bool))) (x y : List Bool) (i : ℕ) (b : Bool)
    (hu : usa A i = true) (h : x[i]? = some b) : (cola A x y)[i]? = some b := by
  have hi : i < max x.length y.length :=
    lt_of_lt_of_le (lido_esta_na_fita x i b h) (le_max_left _ _)
  rw [cola_get A x y i hi, if_pos hu, getD_do_lido x i b h]

theorem cola_dir (A : List (List (ℕ × Bool))) (x y : List Bool) (i : ℕ) (b : Bool)
    (hu : usa A i = false) (h : y[i]? = some b) : (cola A x y)[i]? = some b := by
  have hi : i < max x.length y.length :=
    lt_of_lt_of_le (lido_esta_na_fita y i b h) (le_max_right _ _)
  have hne : ¬ (usa A i = true) := by
    rw [hu]
    exact Bool.false_ne_true
  rw [cola_get A x y i hi, if_neg hne, getD_do_lido y i b h]

/-- ★ O separador reparte o sentido: `A ++ B` é satisfazível se e somente se os dois lados
têm leituras que concordam no separador. -/
theorem o_separador_reparte_o_sentido (A B : List (List (ℕ × Bool))) (sep : ℕ → Bool)
    (hsep : ∀ C ∈ B, ∀ p ∈ C, usa A p.1 = true → sep p.1 = true) :
    satisfazivel (A ++ B) ↔
      ∃ x y : List Bool, (∀ i, sep i = true → x[i]? = y[i]?) ∧
        verificaNaFita A x = true ∧ verificaNaFita B y = true := by
  constructor
  · rintro ⟨bs, h⟩
    rw [verifica_append, Bool.and_eq_true] at h
    exact ⟨bs, bs, fun _ _ => rfl, h.1, h.2⟩
  · rintro ⟨x, y, hconc, hA, hB⟩
    refine ⟨cola A x y, ?_⟩
    rw [verifica_append, Bool.and_eq_true]
    constructor
    · exact verifica_mono A x (cola A x y)
        (fun C hC p hp h => cola_esq A x y p.1 p.2 (usa_de_literal A C hC p hp) h) hA
    · refine verifica_mono B y (cola A x y) (fun C hC p hp h => ?_) hB
      cases hu : usa A p.1 with
      | false => exact cola_dir A x y p.1 p.2 hu h
      | true =>
          have hx : x[p.1]? = some p.2 := by
            rw [hconc p.1 (hsep C hC p hp hu)]
            exact h
          exact cola_esq A x y p.1 p.2 hu hx

/-- Sem separador (nada é partilhado), o sentido do todo é o produto dos sentidos. -/
theorem sem_separador_o_sentido_e_produto (A B : List (List (ℕ × Bool)))
    (hdisj : ∀ C ∈ B, ∀ p ∈ C, usa A p.1 = false) :
    satisfazivel (A ++ B) ↔ satisfazivel A ∧ satisfazivel B := by
  have hsep : ∀ C ∈ B, ∀ p ∈ C, usa A p.1 = true → (fun _ : ℕ => false) p.1 = true := by
    intro C hC p hp hu
    rw [hdisj C hC p hp] at hu
    exact absurd hu Bool.false_ne_true
  rw [o_separador_reparte_o_sentido A B (fun _ => false) hsep]
  constructor
  · rintro ⟨x, y, _, ha, hb⟩
    exact ⟨⟨x, ha⟩, ⟨y, hb⟩⟩
  · rintro ⟨⟨x, ha⟩, ⟨y, hb⟩⟩
    exact ⟨x, y, fun i hi => absurd hi Bool.false_ne_true, ha, hb⟩

/-- O bit do sentido, sem separador, é o produto dos bits. -/
theorem o_bit_do_sentido_e_o_produto (A B : List (List (ℕ × Bool)))
    (hdisj : ∀ C ∈ B, ∀ p ∈ C, usa A p.1 = false) :
    decideSAT (A ++ B) = (decideSAT A && decideSAT B) := by
  have h := sem_separador_o_sentido_e_produto A B hdisj
  by_cases hA : satisfazivel A <;> by_cases hB : satisfazivel B <;>
    simp [decideSAT, h, hA, hB]

end TGLExt.OSeparadorDoGrafo
