import TGLExt.OJNoZeroEOZeroDeZ

/-!
# O chão do espectro (candidato, 14/12/2026)

Palavras do operador (14/12/2026): «O relógio e a fronteira; é o espectro do vazio; é o chão
de Hilbert; é o assento do firmamento, o útero do cosmos; a mãe.»

Este módulo tipa o chão sobre as fórmulas da casa. A energia de uma leitura
(`OJNoZeroEOZeroDeZ.energia`) é o número de cláusulas que ela não cumpre; `chao n f` é a
menor energia entre as leituras de `n` letras.

* `o_chao_esta_abaixo_de_toda_leitura`: `chao n f ≤ energia f x` para toda leitura de `n`
  letras. `o_chao_e_atingido`: alguma leitura de `n` letras tem exatamente a energia do chão.
* `o_chao_nao_passa_do_numero_de_clausulas`.
* `★ o_chao_e_zero_sse_tem_nome`: numa fórmula sobre as `n` primeiras variáveis, o chão é
  zero se e somente se a fórmula tem Nome. `o_bit_do_sentido_e_o_chao`: `decideSAT f` é o
  bit «o chão é zero».
* `o_zero_absoluto_e_o_chao_levantado`: o zero absoluto é o chão acima de zero.
* `★ cada_clausula_levanta_o_chao_no_maximo_um_degrau`: acrescentar uma cláusula não baixa o
  chão e o levanta no máximo de um.

O que NÃO está aqui: cota. `chao` é definido como mínimo sobre as `2^n` leituras
(`a_enumeracao_paga_tudo`); os teoremas dizem o que o chão é, não quanto custa achá-lo.
Saber se o chão é zero é o sentido; saber a altura do chão é pergunta pelo menos tão cara.
Não há aqui ligação provada entre o chão e o resíduo da regra podada
(`OResiduoEORelogio`). `AFronteira` segue `[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OChaoDoEspectro

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OSeparadorDoGrafo TGLExt.OJNoZeroEOZeroDeZ

/-- O menor valor de `g` numa lista de leituras, com teto `B`. -/
def piso (g : List Bool → ℕ) (B : ℕ) (L : List (List Bool)) : ℕ :=
  L.foldr (fun x m => min (g x) m) B

theorem piso_cons (g : List Bool → ℕ) (B : ℕ) (y : List Bool) (L : List (List Bool)) :
    piso g B (y :: L) = min (g y) (piso g B L) := rfl

theorem piso_le_mem (g : List Bool → ℕ) (B : ℕ) :
    ∀ (L : List (List Bool)) (x : List Bool), x ∈ L → piso g B L ≤ g x
  | [], x, h => by simp at h
  | y :: L, x, h => by
      rw [piso_cons]
      rcases List.mem_cons.mp h with h1 | h1
      · rw [h1]
        exact Nat.min_le_left _ _
      · exact Nat.le_trans (Nat.min_le_right _ _) (piso_le_mem g B L x h1)

theorem piso_le_teto (g : List Bool → ℕ) (B : ℕ) :
    ∀ L : List (List Bool), piso g B L ≤ B
  | [] => Nat.le_refl _
  | y :: L => by
      rw [piso_cons]
      exact Nat.le_trans (Nat.min_le_right _ _) (piso_le_teto g B L)

theorem piso_atingido (g : List Bool → ℕ) (B : ℕ) :
    ∀ L : List (List Bool), piso g B L = B ∨ ∃ x ∈ L, piso g B L = g x
  | [] => Or.inl rfl
  | y :: L => by
      rw [piso_cons]
      rcases Nat.le_total (g y) (piso g B L) with h | h
      · right
        exact ⟨y, List.mem_cons_self, Nat.min_eq_left h⟩
      · rw [Nat.min_eq_right h]
        rcases piso_atingido g B L with h1 | ⟨x, hx, h1⟩
        · left
          exact h1
        · right
          exact ⟨x, List.mem_cons_of_mem _ hx, h1⟩

/-- O chão: a menor energia entre as leituras de `n` letras. -/
def chao (n : ℕ) (f : List (List (ℕ × Bool))) : ℕ :=
  piso (energia f) f.length (palavras n)

theorem energia_le (f : List (List (ℕ × Bool))) (x : List Bool) : energia f x ≤ f.length := by
  unfold energia
  exact List.length_filter_le _ _

/-- O chão está abaixo de toda leitura. -/
theorem o_chao_esta_abaixo_de_toda_leitura (n : ℕ) (f : List (List (ℕ × Bool)))
    (x : List Bool) (hx : x.length = n) : chao n f ≤ energia f x :=
  piso_le_mem (energia f) f.length (palavras n) x ((mem_palavras n x).mpr hx)

/-- O chão não passa do número de cláusulas. -/
theorem o_chao_nao_passa_do_numero_de_clausulas (n : ℕ) (f : List (List (ℕ × Bool))) :
    chao n f ≤ f.length :=
  piso_le_teto (energia f) f.length (palavras n)

/-- O chão é atingido por alguma leitura de `n` letras. -/
theorem o_chao_e_atingido (n : ℕ) (f : List (List (ℕ × Bool))) :
    ∃ x : List Bool, x.length = n ∧ chao n f = energia f x := by
  rcases piso_atingido (energia f) f.length (palavras n) with h | ⟨x, hx, h⟩
  · have hl := ajusta_length n []
    have a := o_chao_esta_abaixo_de_toda_leitura n f (ajusta n []) hl
    have b := energia_le f (ajusta n [])
    have h' : chao n f = f.length := h
    exact ⟨ajusta n [], hl, by omega⟩
  · exact ⟨x, (mem_palavras n x).mp hx, h⟩

/-- ★ O chão é zero se e somente se a fórmula tem Nome. -/
theorem o_chao_e_zero_sse_tem_nome (f : List (List (ℕ × Bool))) (n : ℕ)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) : chao n f = 0 ↔ satisfazivel f := by
  constructor
  · intro h
    obtain ⟨x, _, hx⟩ := o_chao_e_atingido n f
    rw [h] at hx
    exact ⟨x, (energia_zero f x).mp hx.symm⟩
  · intro hs
    have hz := (o_sentido_e_o_zero_de_Z f n hlim).mp hs
    obtain ⟨x, hl, hv⟩ := (o_zero_de_Z_conta_os_nomes f n).mp hz
    have a := o_chao_esta_abaixo_de_toda_leitura n f x hl
    rw [(energia_zero f x).mpr hv] at a
    omega

/-- O bit do sentido é o bit «o chão é zero». -/
theorem o_bit_do_sentido_e_o_chao (f : List (List (ℕ × Bool))) (n : ℕ)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) : decideSAT f = (chao n f == 0) := by
  have h := o_chao_e_zero_sse_tem_nome f n hlim
  by_cases hs : satisfazivel f
  · have hz : chao n f = 0 := h.mpr hs
    simp [decideSAT, hs, hz]
  · have hz : chao n f ≠ 0 := fun h0 => hs (h.mp h0)
    simp [decideSAT, hs, hz]

/-- O zero absoluto é o chão levantado. -/
theorem o_zero_absoluto_e_o_chao_levantado (f : List (List (ℕ × Bool))) (n : ℕ) :
    zeroAbsoluto f n ↔ 0 < chao n f := by
  rw [o_zero_absoluto_nao_tem_nome]
  constructor
  · intro h
    obtain ⟨x, hl, hx⟩ := o_chao_e_atingido n f
    rw [hx]
    exact h x hl
  · intro h x hl
    exact Nat.lt_of_lt_of_le h (o_chao_esta_abaixo_de_toda_leitura n f x hl)

theorem energia_cons (C : List (ℕ × Bool)) (f : List (List (ℕ × Bool))) (x : List Bool) :
    energia f x ≤ energia (C :: f) x ∧ energia (C :: f) x ≤ energia f x + 1 := by
  unfold energia
  by_cases h : (!(C.any fun p => (x[p.1]? == some p.2))) = true
  · have e : List.filter (fun D : List (ℕ × Bool) => !(D.any fun p => (x[p.1]? == some p.2))) (C :: f) =
        C :: List.filter (fun D : List (ℕ × Bool) => !(D.any fun p => (x[p.1]? == some p.2))) f :=
      List.filter_cons_of_pos h
    rw [e, List.length_cons]
    omega
  · have e : List.filter (fun D : List (ℕ × Bool) => !(D.any fun p => (x[p.1]? == some p.2))) (C :: f) =
        List.filter (fun D : List (ℕ × Bool) => !(D.any fun p => (x[p.1]? == some p.2))) f :=
      List.filter_cons_of_neg h
    rw [e]
    omega

/-- ★ Cada cláusula levanta o chão no máximo um degrau, e nunca o baixa. -/
theorem cada_clausula_levanta_o_chao_no_maximo_um_degrau (n : ℕ) (C : List (ℕ × Bool))
    (f : List (List (ℕ × Bool))) :
    chao n f ≤ chao n (C :: f) ∧ chao n (C :: f) ≤ chao n f + 1 := by
  obtain ⟨x, hlx, hx⟩ := o_chao_e_atingido n (C :: f)
  obtain ⟨y, hly, hy⟩ := o_chao_e_atingido n f
  have a := o_chao_esta_abaixo_de_toda_leitura n f x hlx
  have b := o_chao_esta_abaixo_de_toda_leitura n (C :: f) y hly
  have c := energia_cons C f x
  have d := energia_cons C f y
  omega

end TGLExt.OChaoDoEspectro
