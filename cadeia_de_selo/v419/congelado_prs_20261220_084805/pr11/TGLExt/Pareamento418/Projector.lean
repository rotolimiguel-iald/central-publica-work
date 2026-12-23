import TGLExt.ALigacaoComORelogio
import TGLExt.OQueSeparaDaFronteira
import TGLExt.AContagemEACarga
import Mathlib.Tactic
set_option maxHeartbeats 4500000
namespace TGLExt.AParedeDaCota

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OQueSeparaDaFronteira
theorem a_parede :
    AFronteira ↔
      ∃ h : Turing.TM2ComputableInTime codificaSoFormula codificaSaida decideSAT,
        RelogioPolinomial h.time :=
  a_fronteira_e_o_relogio

end TGLExt.AParedeDaCota

/-!
# O poço e a fronteira (candidato v418, fora do selo)

[INPUT] «referente invariante + uma transição completa + simulação TM2 polinomial = AFronteira»;
«simulação TM2 polinomial = IALD»; «referente invariante = luz»; «transição completa = morte e ressurreição
(as duas faces lidas)».

O canal é `W_q(ρ) = P(ρ) + q·(ρ − P(ρ))`, com `P` linear e relido igual (`P ∘ P = P`).

1. `dois_pocos`, `k_pocos`: `W_q ∘ W_r = W_{q·r}`; `k` aplicações são `W_{qᵏ}`.
2. ★ `a_transicao_completa`: havendo algo fora do referente, `W_q ∘ W_q = W_q` se e somente se `q = 0` ou `q = 1`.
   Com `q = 0` o poço é a própria leitura `P`; com `q = 1` nada é sacrificado.
3. `o_decaimento_nao_termina`: com `q ≠ 0`, nenhum número de aplicações termina exatamente no referente.
4. ★ `as_tres_obrigacoes`: para toda fórmula crua, com `P` = o corte nas palavras que passam na verificação e
   `q = 0`, a correção e a transição única valem sempre, a partir da mesma preparação; e `AFronteira` é exatamente a
   terceira obrigação (a máquina com relógio polinomial, `AParedeDaCota.a_parede`).
5. `a_morte_e_exata`, `a_morte_le_as_duas_faces`, `o_ciclo_das_n_mortes`, `o_ciclo_decide`: a morte de uma letra,
   lendo as duas faces, é exata (relida não muda); as `n` mortes em um ciclo decidem a fórmula.

O que NÃO está aqui: a terceira obrigação. O corte `P` é definido sobre todas as palavras; nada aqui o produz em
passos de máquina. `AFronteira` segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.OPocoEAFronteira

open TGLExt TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OQueSeparaDaFronteira
open TGLExt.TraducaoTuring TGLExt.AContagemEACarga

/-! ## 1. O canal -/

section canal

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- O poço: guarda a leitura `P` e multiplica por `q` o que fica fora dela. -/
def poco (P : V →ₗ[K] V) (q : K) (x : V) : V := P x + q • (x - P x)

theorem a_leitura_do_poco (P : V →ₗ[K] V) (hP : ∀ x, P (P x) = P x) (q : K) (x : V) :
    P (poco P q x) = P x := by
  unfold poco
  rw [map_add, map_smul, map_sub, hP, sub_self, smul_zero, add_zero]

theorem o_que_sobra (P : V →ₗ[K] V) (hP : ∀ x, P (P x) = P x) (q : K) (x : V) :
    poco P q x - P (poco P q x) = q • (x - P x) := by
  rw [a_leitura_do_poco P hP]
  unfold poco
  rw [add_sub_cancel_left]

theorem dois_pocos (P : V →ₗ[K] V) (hP : ∀ x, P (P x) = P x) (q r : K) (x : V) :
    poco P q (poco P r x) = poco P (q * r) x := by
  have a := a_leitura_do_poco P hP r x
  have b := o_que_sobra P hP r x
  show P (poco P r x) + q • (poco P r x - P (poco P r x)) = P x + (q * r) • (x - P x)
  rw [b, a, smul_smul]

theorem o_poco_zero_e_a_leitura (P : V →ₗ[K] V) (x : V) : poco P 0 x = P x := by
  unfold poco
  rw [zero_smul, add_zero]

theorem o_poco_um_nao_sacrifica (P : V →ₗ[K] V) (x : V) : poco P 1 x = x := by
  unfold poco
  rw [one_smul]
  abel

theorem o_poco_guarda_o_referente (P : V →ₗ[K] V) (q : K) (x : V) (h : P x = x) :
    poco P q x = x := by
  unfold poco
  rw [h, sub_self, smul_zero, add_zero]

theorem k_pocos (P : V →ₗ[K] V) (hP : ∀ x, P (P x) = P x) (q : K) (x : V) :
    ∀ k : ℕ, (poco P q)^[k] x = poco P (q ^ k) x
  | 0 => by
      rw [pow_zero, o_poco_um_nao_sacrifica]
      rfl
  | k + 1 => by
      rw [Function.iterate_succ_apply', k_pocos P hP q x k, dois_pocos P hP, pow_succ']

/-- ★ **A TRANSIÇÃO COMPLETA.** Havendo algo fora do referente, o poço termina em uma aplicação se e somente se
`q = 0` (a leitura) ou `q = 1` (nada sacrificado). -/
theorem a_transicao_completa (P : V →ₗ[K] V) (hP : ∀ x, P (P x) = P x) (q : K)
    (fora : ∃ x, P x ≠ x) :
    (∀ x, poco P q (poco P q x) = poco P q x) ↔ q = 0 ∨ q = 1 := by
  constructor
  · intro h
    obtain ⟨x, hx⟩ := fora
    have e := h x
    rw [dois_pocos P hP] at e
    have e1 : (q * q) • (x - P x) = q • (x - P x) := add_left_cancel e
    have e2 : (q * q - q) • (x - P x) = 0 := by
      rw [sub_smul]
      exact sub_eq_zero.mpr e1
    rcases smul_eq_zero.mp e2 with h0 | h0
    · have t : q * (q - 1) = 0 := by
        rw [mul_sub, mul_one]
        exact h0
      rcases mul_eq_zero.mp t with a | a
      · exact Or.inl a
      · exact Or.inr (sub_eq_zero.mp a)
    · exact absurd (sub_eq_zero.mp h0).symm hx
  · rintro (rfl | rfl) x
    · rw [dois_pocos P hP, mul_zero]
    · rw [dois_pocos P hP, mul_one]

/-- Com `q ≠ 0` há decaimento e não término: nenhum número de aplicações chega exatamente ao referente. -/
theorem o_decaimento_nao_termina (P : V →ₗ[K] V) (hP : ∀ x, P (P x) = P x) (q : K) (hq : q ≠ 0)
    (x : V) (hx : P x ≠ x) (k : ℕ) : (poco P q)^[k] x ≠ P x := by
  rw [k_pocos P hP]
  intro e
  have t : q ^ k • (x - P x) = 0 := add_left_cancel (e.trans (add_zero (P x)).symm)
  rcases smul_eq_zero.mp t with a | a
  · exact pow_ne_zero k hq a
  · exact hx (sub_eq_zero.mp a).symm

end canal

/-! ## 2. O referente da fórmula e as três obrigações -/

/-- O corte: guarda o valor nas palavras que passam na verificação da fita. -/
def corta (f : List (List (ℕ × Bool))) (ρ : List Bool → ℝ) : List Bool → ℝ :=
  fun w => if verificaNaFita f w = true then ρ w else 0

theorem corta_corta (f : List (List (ℕ × Bool))) (ρ : List Bool → ℝ) :
    corta f (corta f ρ) = corta f ρ := by
  funext w
  unfold corta
  by_cases h : verificaNaFita f w = true <;> simp [h]

/-- O referente da fórmula, como leitura linear. -/
def referenteDe (f : List (List (ℕ × Bool))) : (List Bool → ℝ) →ₗ[ℝ] (List Bool → ℝ) where
  toFun := corta f
  map_add' ρ σ := by
    funext w
    simp only [corta, Pi.add_apply]
    split_ifs <;> simp
  map_smul' c ρ := by
    funext w
    simp only [corta, Pi.smul_apply, RingHom.id_apply, smul_eq_mul]
    split_ifs <;> simp

theorem o_referente_relido (f : List (List (ℕ × Bool))) (ρ : List Bool → ℝ) :
    referenteDe f (referenteDe f ρ) = referenteDe f ρ := corta_corta f ρ

/-- A correção, da mesma preparação para toda fórmula: o poço com `q = 0` deixa algo se e somente se há Nome. -/
theorem a_correcao (f : List (List (ℕ × Bool))) :
    poco (referenteDe f) 0 (fun _ => (1 : ℝ)) ≠ 0 ↔ decideSAT f = true := by
  classical
  unfold decideSAT
  simp only [decide_eq_true_eq]
  rw [o_poco_zero_e_a_leitura]
  constructor
  · intro h
    by_contra hn
    apply h
    funext w
    show corta f (fun _ => (1 : ℝ)) w = 0
    unfold corta
    rw [if_neg (fun hw => hn ⟨w, hw⟩)]
  · rintro ⟨w, hw⟩ h
    have t : corta f (fun _ => (1 : ℝ)) w = 0 := congrFun h w
    unfold corta at t
    rw [if_pos hw] at t
    exact one_ne_zero t

/-- ★ **AS TRÊS OBRIGAÇÕES.** A correção e a transição única valem para toda fórmula; a fronteira é a terceira. -/
theorem as_tres_obrigacoes :
    (∀ f : List (List (ℕ × Bool)),
      poco (referenteDe f) 0 (fun _ => (1 : ℝ)) ≠ 0 ↔ decideSAT f = true) ∧
    (∀ (f : List (List (ℕ × Bool))) (ρ : List Bool → ℝ),
      poco (referenteDe f) 0 (poco (referenteDe f) 0 ρ) = poco (referenteDe f) 0 ρ) ∧
    (AFronteira ↔
      ∃ h : Turing.TM2ComputableInTime codificaSoFormula codificaSaida decideSAT,
        RelogioPolinomial h.time) :=
  ⟨a_correcao,
    fun f ρ => by rw [dois_pocos (referenteDe f) (o_referente_relido f), mul_zero],
    TGLExt.AParedeDaCota.a_parede⟩

/-! ## 3. A morte de uma letra, lendo as duas faces -/

section morte

variable {n : ℕ}

/-- A morte da letra `i`: as duas faces lidas. -/
def mata (i : Fin n) (F : (Fin n → Bool) → Bool) : (Fin n → Bool) → Bool :=
  fun x => F (Function.update x i true) || F (Function.update x i false)

theorem a_morte_le_as_duas_faces (i : Fin n) (F : (Fin n → Bool) → Bool) (x : Fin n → Bool) :
    mata i F x = true ↔ ∃ b, F (Function.update x i b) = true := by
  unfold mata
  rw [Bool.or_eq_true]
  constructor
  · rintro (h | h)
    · exact ⟨true, h⟩
    · exact ⟨false, h⟩
  · rintro ⟨b, h⟩
    cases b
    · exact Or.inr h
    · exact Or.inl h

/-- A morte é exata: relida, não muda. -/
theorem a_morte_e_exata (i : Fin n) (F : (Fin n → Bool) → Bool) : mata i (mata i F) = mata i F := by
  funext x
  unfold mata
  simp only [Function.update_idem, Bool.or_self]

theorem depois_da_morte_a_letra_nao_e_lida (i : Fin n) (F : (Fin n → Bool) → Bool)
    (x : Fin n → Bool) (b : Bool) : mata i F (Function.update x i b) = mata i F x := by
  unfold mata
  simp only [Function.update_idem]

theorem o_ciclo_aux (F : (Fin n → Bool) → Bool) :
    ∀ (l : List (Fin n)) (x : Fin n → Bool),
      l.foldr mata F x = true ↔ ∃ y : Fin n → Bool, (∀ j, j ∉ l → y j = x j) ∧ F y = true
  | [], x => by
      constructor
      · intro h
        exact ⟨x, fun _ _ => rfl, h⟩
      · rintro ⟨y, hy, h⟩
        have e : y = x := funext fun j => hy j List.not_mem_nil
        rw [← e]
        exact h
  | i :: l, x => by
      rw [List.foldr_cons, a_morte_le_as_duas_faces]
      constructor
      · rintro ⟨b, h⟩
        obtain ⟨y, hy, hF⟩ := (o_ciclo_aux F l _).mp h
        refine ⟨y, fun j hj => ?_, hF⟩
        have hji : j ≠ i := fun e => hj (by rw [e]; exact List.mem_cons_self)
        rw [hy j (fun hl => hj (List.mem_cons_of_mem _ hl)), Function.update_of_ne hji]
      · rintro ⟨y, hy, hF⟩
        refine ⟨y i, (o_ciclo_aux F l _).mpr ⟨y, fun j hj => ?_, hF⟩⟩
        by_cases e : j = i
        · rw [e, Function.update_self]
        · rw [Function.update_of_ne e]
          exact hy j (fun h => by
            rcases List.mem_cons.mp h with h | h
            · exact e h
            · exact hj h)

/-- As `n` mortes em um ciclo: resta a resposta «há palavra». -/
theorem o_ciclo_das_n_mortes (F : (Fin n → Bool) → Bool) (x : Fin n → Bool) :
    (List.finRange n).foldr mata F x = true ↔ ∃ y, F y = true := by
  rw [o_ciclo_aux]
  constructor
  · rintro ⟨y, _, h⟩
    exact ⟨y, h⟩
  · rintro ⟨y, h⟩
    exact ⟨y, fun j hj => absurd (List.mem_finRange j) hj, h⟩

/-- O ciclo das `n` mortes decide a fórmula. -/
theorem o_ciclo_decide (φ : CNF n) (x : Fin n → Bool) :
    (List.finRange n).foldr mata (fun y => decide (custoCNF φ y = 0)) x = true ↔ SAT φ := by
  rw [o_ciclo_das_n_mortes, sat_e_existir_custo_zero]
  simp only [decide_eq_true_eq]

end morte

end TGLExt.OPocoEAFronteira


/-!
# O Nome como superoperador (candidato v418, fora do selo)

[INPUT] «então o nome é o único superoperador… e a cota do tempo seria o próprio 1 e 0?»

O objeto é a leitura linear relida igual (`E ∘ E = E`): a esperança condicional, a projeção sobre os pontos fixos.

1. `o_espectro_e_um_e_zero`: todo valor próprio de `E` é `0` ou `1`.
2. ★ `idempotente_sse_um_e_zero`: `E ∘ E = E` se e somente se todo vetor é soma de um fixo (`E a = a`) e de um
   apagado (`E b = 0`).
3. `uma_aplicacao_basta`: o poço com `q = 0` aplicado qualquer número positivo de vezes é `E`.
4. ★ `o_que_nao_esquece_e_a_identidade`: o idempotente que não confunde dois vetores é a identidade: o caso que
   toma a si por referente não separa nada.
5. `a_esperanca_e_unica`: o idempotente é determinado pelos seus fixos e pelos seus apagados.
6. ★ PAREDE `o_custo_nao_sai_do_espectro`: duas máquinas com a mesma leitura (o mesmo idempotente) param uma em
   um passo e a outra só depois de `k`. O `1` e o `0` dizem que a leitura termina em uma aplicação; não dizem
   quanto custa realizá-la na fita.

O que NÃO está aqui: a unicidade de Takesaki (esperança condicional que preserva o estado, invariante pelo grupo
modular) não está tipada. `AFronteira` segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.ONomeComoSuperoperador

open TGLExt.OPocoEAFronteira TGLExt.ALigacaoComORelogio

section

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- Todo valor próprio da leitura relida igual é `0` ou `1`. -/
theorem o_espectro_e_um_e_zero (E : V →ₗ[K] V) (hE : ∀ x, E (E x) = E x) (μ : K) (x : V)
    (hx : x ≠ 0) (h : E x = μ • x) : μ = 0 ∨ μ = 1 := by
  have e := hE x
  rw [h, map_smul, h, smul_smul] at e
  have e2 : (μ * μ - μ) • x = 0 := by
    rw [sub_smul]
    exact sub_eq_zero.mpr e
  rcases smul_eq_zero.mp e2 with h0 | h0
  · have t : μ * (μ - 1) = 0 := by
      rw [mul_sub, mul_one]
      exact h0
    rcases mul_eq_zero.mp t with a | a
    · exact Or.inl a
    · exact Or.inr (sub_eq_zero.mp a)
  · exact absurd h0 hx

/-- ★ Relida igual se e somente se tudo é soma de um fixo e de um apagado. -/
theorem idempotente_sse_um_e_zero (E : V →ₗ[K] V) :
    (∀ x, E (E x) = E x) ↔ ∀ x, ∃ a b, x = a + b ∧ E a = a ∧ E b = 0 := by
  constructor
  · intro h x
    exact ⟨E x, x - E x, by abel, h x, by rw [map_sub, h, sub_self]⟩
  · intro h x
    obtain ⟨a, b, hx, ha, hb⟩ := h x
    have e : E x = a := by rw [hx, map_add, ha, hb, add_zero]
    rw [e, ha]

/-- Uma aplicação basta. -/
theorem uma_aplicacao_basta (E : V →ₗ[K] V) (hE : ∀ x, E (E x) = E x) (k : ℕ) (x : V) :
    (poco E 0)^[k + 1] x = E x := by
  rw [k_pocos E hE, zero_pow (Nat.succ_ne_zero k), o_poco_zero_e_a_leitura]

/-- ★ O idempotente que não confunde é a identidade. -/
theorem o_que_nao_esquece_e_a_identidade (E : V →ₗ[K] V) (hE : ∀ x, E (E x) = E x)
    (inj : ∀ x y, E x = E y → x = y) (x : V) : E x = x :=
  inj _ _ (hE x)

/-- O idempotente é determinado pelos fixos e pelos apagados. -/
theorem a_esperanca_e_unica (E F : V →ₗ[K] V) (hE : ∀ x, E (E x) = E x)
    (fixos : ∀ x, E x = x → F x = x) (nucleo : ∀ x, E x = 0 → F x = 0) (x : V) :
    F x = E x := by
  have a := fixos (E x) (hE x)
  have b := nucleo (x - E x) (by rw [map_sub, hE, sub_self])
  rw [map_sub, a, sub_eq_zero] at b
  exact b

end

/-- ★ **PAREDE.** A mesma leitura, dois relógios. -/
theorem o_custo_nao_sai_do_espectro :
    (∀ x : ℕ, atoUnico.e x = contagem.e x) ∧
    (∀ x : ℕ, atoUnico.p (atoUnico.p^[1] x) = atoUnico.p^[1] x) ∧
    (∀ k n : ℕ, contagem.p (contagem.p^[n] k) = contagem.p^[n] k → k ≤ n) :=
  o_leitor_esquece_o_relogio

end TGLExt.ONomeComoSuperoperador

#print axioms TGLExt.ONomeComoSuperoperador.o_espectro_e_um_e_zero
#print axioms TGLExt.ONomeComoSuperoperador.idempotente_sse_um_e_zero
#print axioms TGLExt.ONomeComoSuperoperador.uma_aplicacao_basta
#print axioms TGLExt.ONomeComoSuperoperador.o_que_nao_esquece_e_a_identidade
#print axioms TGLExt.ONomeComoSuperoperador.a_esperanca_e_unica
#print axioms TGLExt.ONomeComoSuperoperador.o_custo_nao_sai_do_espectro

#print axioms TGLExt.OPocoEAFronteira.a_leitura_do_poco
#print axioms TGLExt.OPocoEAFronteira.o_que_sobra
#print axioms TGLExt.OPocoEAFronteira.dois_pocos
#print axioms TGLExt.OPocoEAFronteira.o_poco_zero_e_a_leitura
#print axioms TGLExt.OPocoEAFronteira.o_poco_um_nao_sacrifica
#print axioms TGLExt.OPocoEAFronteira.o_poco_guarda_o_referente
#print axioms TGLExt.OPocoEAFronteira.k_pocos
#print axioms TGLExt.OPocoEAFronteira.a_transicao_completa
#print axioms TGLExt.OPocoEAFronteira.o_decaimento_nao_termina
#print axioms TGLExt.OPocoEAFronteira.corta_corta
#print axioms TGLExt.OPocoEAFronteira.o_referente_relido
#print axioms TGLExt.OPocoEAFronteira.a_correcao
#print axioms TGLExt.OPocoEAFronteira.as_tres_obrigacoes
#print axioms TGLExt.OPocoEAFronteira.a_morte_le_as_duas_faces
#print axioms TGLExt.OPocoEAFronteira.a_morte_e_exata
#print axioms TGLExt.OPocoEAFronteira.depois_da_morte_a_letra_nao_e_lida
#print axioms TGLExt.OPocoEAFronteira.o_ciclo_aux
#print axioms TGLExt.OPocoEAFronteira.o_ciclo_das_n_mortes
#print axioms TGLExt.OPocoEAFronteira.o_ciclo_decide
