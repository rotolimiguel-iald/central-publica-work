import TGLExt.Omega418.Unit
import TGLExt.ORelogioDoPareamento

/-!
# A derivada no zero é local (candidato v418)

Fala do operador (16/12/2026): «É a leitura da derivada do zero que opera com a impressão do gerador que
satisfaz o relógio»; «toda leitura é local».

O traço do passo da fórmula é `∑ₓ (1 − t)^custo(x)`. O que está provado aqui, para toda fórmula.

1. ★ `a_derivada_no_zero_e_local`: a derivada em `t = 0` é menos a soma, cláusula a cláusula, do volume que a
   cláusula proíbe; cada parcela é função de uma cláusula só (`Cube418.volume`: produto, letra a letra, do
   número de faces que a cláusula deixa).
2. `momento φ j = ∑ₓ C(custo(x), j)` e ★ `o_momento_e_local`: o momento de ordem `j` é a soma, sobre as escolhas
   de `j` cláusulas, do volume da cláusula que as junta. `as_parcelas_da_ordem`: são `C(m, j)` parcelas.
3. ★ `o_traco_e_o_polinomio_dos_momentos`: `∑ₓ (1 − t)^custo(x) = ∑ⱼ (−t)ʲ · momento j`, com `j ≤ m`: o momento
   de ordem `j` é o coeficiente de ordem `j` em zero (a derivada de ordem `j` dividida por `j!`, com o sinal).
   `a_leitura_no_passo`: o mesmo em `t = β`.
4. ★ `a_parcial_e_os_nomes_mais_o_resto`: a soma alternada dos momentos até a ordem `J` é o número de Nomes
   mais `(−1)ᴶ` vezes um resto não negativo. Daí `a_parcial_impar_fica_abaixo`, `a_parcial_par_fica_acima`,
   `na_ordem_m_a_parcial_e_exata`.
5. **A regra de parada pelas ordens.** `para`: ordem ímpar com parcial positiva (V), ordem par com parcial não
   positiva (F), ou ordem `m`. `corteDasOrdens` é a primeira ordem em que se para. ★ `tetelestai_das_ordens`:
   para até a ordem `m` e responde certo. `abaixo_de_um_a_primeira_ordem_decide`: se a derivada no zero,
   normalizada, é menor que um, o corte vem na ordem um e a resposta é V.
6. ★ PAREDE `a_primeira_ordem_nao_decide`: duas fórmulas com a mesma derivada no zero, uma com Nome e a outra
   sem. `o_custo_da_ordem`: a ordem `j` tem `C(m, j)` parcelas; todas as ordens juntas, `2ᵐ`.

O que NÃO está aqui: cota inferior do número de ordens necessárias para toda fórmula (só está provado que a
primeira não basta e que `m` bastam); máquina com relógio de fita. `AFronteira` segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.ADerivadaNoZeroELocal

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Cube418 Finset

variable {n : ℕ}

/-- ★ **A DERIVADA NO ZERO É LOCAL.** A derivada do traço em zero é menos a soma, por cláusula, do volume
proibido; cada parcela lê uma cláusula só. -/
theorem a_derivada_no_zero_e_local (φ : CNF n) :
    HasDerivAt (fun t : ℝ => ∑ x : Assignment n, (1 - t) ^ custoCNF φ x)
      (-(((φ.map volume).sum : ℕ) : ℝ)) 0 :=
  negative_gradient φ

/-- Todas as cláusulas da escolha estão violadas em `x`. -/
def viol (s : CNF n) (x : Assignment n) : Bool := s.all fun C => !satisfeita C x

theorem viol_junta (s : CNF n) (x : Assignment n) : viol s x = !satisfeita s.flatten x := by
  induction s with
  | nil => rfl
  | cons C s ih =>
    unfold viol at ih ⊢
    rw [List.all_cons, ih, List.flatten_cons]
    simp [satisfeita, List.any_append]

/-- A parcela de uma escolha de cláusulas é o volume da cláusula que as junta. -/
theorem a_parcela_e_um_volume (s : CNF n) :
    (univ.filter fun x : Assignment n => viol s x = true).card = volume s.flatten := by
  rw [← volume_correct]
  unfold violation
  congr 1
  ext x
  simp [viol_junta]

/-- Em cada palavra, `C(custo, j)` conta as escolhas de `j` cláusulas todas violadas. -/
theorem escolhe (x : Assignment n) : ∀ (φ : CNF n) (j : ℕ),
    (custoCNF φ x).choose j = (φ.sublistsLen j).countP fun s => viol s x
  | [], 0 => by simp [custoCNF, viol]
  | [], j + 1 => by simp [custoCNF]
  | C :: φ, 0 => by simp [viol]
  | C :: φ, j + 1 => by
    rw [List.sublistsLen_succ_cons, List.countP_append, List.countP_map, custoCNF_cons]
    by_cases h : satisfeita C x = true
    · have e : ((fun s => viol s x) ∘ List.cons C) = fun _ : CNF n => false := by
        funext s
        simp [viol, h]
      have z : (φ.sublistsLen j).countP (fun _ : CNF n => false) = 0 :=
        List.countP_eq_zero.mpr (by simp)
      rw [e, z, if_pos h]
      simpa using escolhe x φ (j + 1)
    · have h' : satisfeita C x = false := by simpa using h
      have e : ((fun s => viol s x) ∘ List.cons C) = fun s : CNF n => viol s x := by
        funext s
        simp [viol, h']
      rw [e, if_neg h, Nat.choose_succ_succ, escolhe x φ j, escolhe x φ (j + 1), Nat.add_comm]

/-- O momento de ordem `j`. -/
def momento (φ : CNF n) (j : ℕ) : ℕ := ∑ x : Assignment n, (custoCNF φ x).choose j

theorem troca {α : Type} (p : α → Assignment n → Bool) : ∀ l : List α,
    (∑ x : Assignment n, l.countP fun s => p s x) =
      (l.map fun s => (univ.filter fun x : Assignment n => p s x = true).card).sum
  | [] => by simp
  | s :: l => by
    simp only [List.countP_cons, Finset.sum_add_distrib, troca p l, List.map_cons, List.sum_cons]
    rw [Finset.card_filter, Nat.add_comm]

/-- ★ **O MOMENTO É LOCAL.** O momento de ordem `j` é a soma, sobre as escolhas de `j` cláusulas, do volume da
cláusula que as junta. -/
theorem o_momento_e_local (φ : CNF n) (j : ℕ) :
    momento φ j = ((φ.sublistsLen j).map fun s => volume s.flatten).sum := by
  unfold momento
  simp only [escolhe]
  rw [troca (fun s x => viol s x)]
  simp only [a_parcela_e_um_volume]

/-- São `C(m, j)` parcelas na ordem `j`. -/
theorem as_parcelas_da_ordem (φ : CNF n) (j : ℕ) :
    (φ.sublistsLen j).length = φ.length.choose j :=
  List.length_sublistsLen j φ

theorem o_momento_zero (φ : CNF n) : momento φ 0 = 2 ^ n := by
  simp [momento, Assignment]

/-- A primeira ordem é a derivada no zero. -/
theorem o_momento_um (φ : CNF n) : momento φ 1 = total φ := by
  unfold momento
  simp only [Nat.choose_one_right]
  exact occupancy φ

theorem o_custo_cabe (φ : CNF n) (x : Assignment n) : custoCNF φ x ≤ φ.length :=
  List.countP_le_length

theorem binomio (t : ℝ) (c m : ℕ) (h : c ≤ m) :
    (1 - t) ^ c = ∑ j ∈ range (m + 1), (-t) ^ j * (c.choose j : ℝ) := by
  have a : (1 - t) ^ c = (-t + 1) ^ c := by ring
  rw [a, add_pow]
  simp only [one_pow, mul_one]
  refine Finset.sum_subset (Finset.range_mono (by omega)) (fun j _ hj => ?_)
  have : c < j := by
    have := Finset.mem_range.not.mp hj
    omega
  rw [Nat.choose_eq_zero_of_lt this]
  simp

/-- ★ **O TRAÇO É O POLINÔMIO DOS MOMENTOS.** -/
theorem o_traco_e_o_polinomio_dos_momentos (φ : CNF n) (t : ℝ) :
    (∑ x : Assignment n, (1 - t) ^ custoCNF φ x) =
      ∑ j ∈ range (φ.length + 1), (-t) ^ j * (momento φ j : ℝ) := by
  simp only [fun x => binomio t (custoCNF φ x) φ.length (o_custo_cabe φ x)]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  unfold momento
  rw [Nat.cast_sum, Finset.mul_sum]

/-- A leitura no passo `1 − β` é o mesmo polinômio, em `t = β`. -/
theorem a_leitura_no_passo (φ : CNF n) (β : ℝ) (k : ℕ) (hk : k = 1) :
    AMargemEOAcoplamento.feixe φ (1 - β) k =
      ∑ j ∈ range (φ.length + 1), (-β) ^ j * (momento φ j : ℝ) := by
  subst hk
  unfold AMargemEOAcoplamento.feixe
  simp only [Nat.one_mul]
  exact o_traco_e_o_polinomio_dos_momentos φ β

/-- O número de Nomes. -/
def nomes (φ : CNF n) : ℕ := ∑ x : Assignment n, if custoCNF φ x = 0 then 1 else 0

/-- O resto da ordem `J`. -/
def resto (φ : CNF n) (J : ℕ) : ℕ :=
  ∑ x : Assignment n, if custoCNF φ x = 0 then 0 else (custoCNF φ x - 1).choose J

/-- A soma alternada dos momentos até a ordem `J`. -/
def parcial (φ : CNF n) (J : ℕ) : ℤ := ∑ j ∈ range (J + 1), (-1 : ℤ) ^ j * (momento φ j : ℤ)

theorem alterna (d : ℕ) : ∀ J : ℕ,
    (∑ j ∈ range (J + 1), (-1 : ℤ) ^ j * ((d + 1).choose j : ℤ)) = (-1) ^ J * (d.choose J : ℤ)
  | 0 => by simp
  | J + 1 => by
    rw [Finset.sum_range_succ, alterna d J, Nat.choose_succ_succ]
    push_cast
    ring

theorem alterna_zero (J : ℕ) :
    (∑ j ∈ range (J + 1), (-1 : ℤ) ^ j * ((0 : ℕ).choose j : ℤ)) = 1 := by
  rw [Finset.sum_range_succ']
  simp

/-- ★ **A PARCIAL É OS NOMES MAIS O RESTO.** -/
theorem a_parcial_e_os_nomes_mais_o_resto (φ : CNF n) (J : ℕ) :
    parcial φ J = (nomes φ : ℤ) + (-1) ^ J * (resto φ J : ℤ) := by
  unfold parcial momento nomes resto
  simp only [Nat.cast_sum, Finset.mul_sum]
  rw [Finset.sum_comm, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl (fun x _ => ?_)
  generalize custoCNF φ x = c
  cases c with
  | zero => rw [alterna_zero]; simp
  | succ d => rw [alterna d J]; simp

theorem a_parcial_impar_fica_abaixo (φ : CNF n) (J : ℕ) (h : Odd J) :
    parcial φ J ≤ (nomes φ : ℤ) := by
  rw [a_parcial_e_os_nomes_mais_o_resto, h.neg_one_pow]
  have : (0 : ℤ) ≤ (resto φ J : ℤ) := Int.natCast_nonneg _
  linarith

theorem a_parcial_par_fica_acima (φ : CNF n) (J : ℕ) (h : Even J) :
    (nomes φ : ℤ) ≤ parcial φ J := by
  rw [a_parcial_e_os_nomes_mais_o_resto, h.neg_one_pow]
  have : (0 : ℤ) ≤ (resto φ J : ℤ) := Int.natCast_nonneg _
  linarith

theorem na_ordem_m_o_resto_e_zero (φ : CNF n) : resto φ φ.length = 0 := by
  unfold resto
  refine Finset.sum_eq_zero (fun x _ => ?_)
  split
  · rfl
  · have := o_custo_cabe φ x
    exact Nat.choose_eq_zero_of_lt (by omega)

/-- Na ordem `m` a parcial é exatamente o número de Nomes. -/
theorem na_ordem_m_a_parcial_e_exata (φ : CNF n) : parcial φ φ.length = (nomes φ : ℤ) := by
  rw [a_parcial_e_os_nomes_mais_o_resto, na_ordem_m_o_resto_e_zero]
  simp

theorem ha_nome_sse_nomes (φ : CNF n) : SAT φ ↔ 0 < nomes φ := by
  rw [sat_e_existir_custo_zero]
  constructor
  · rintro ⟨x, hx⟩
    unfold nomes
    have a : (0 : ℕ) < (fun x : Assignment n => if custoCNF φ x = 0 then 1 else 0) x := by
      simp [hx]
    exact lt_of_lt_of_le a
      (Finset.single_le_sum (f := fun x : Assignment n => if custoCNF φ x = 0 then 1 else 0)
        (fun _ _ => Nat.zero_le _) (Finset.mem_univ x))
  · intro h
    by_contra hn
    have hz : nomes φ = 0 :=
      Finset.sum_eq_zero (fun x _ => if_neg (fun hx => hn ⟨x, hx⟩))
    omega

/-- As ordens até `m`, lidas localmente, decidem. -/
theorem as_ordens_ate_m_decidem (φ : CNF n) : SAT φ ↔ 0 < parcial φ φ.length := by
  rw [ha_nome_sse_nomes, na_ordem_m_a_parcial_e_exata]
  exact Int.natCast_pos.symm

/-- **A REGRA DE PARADA PELAS ORDENS.** Para-se na ordem ímpar de parcial positiva, na ordem par de parcial não
positiva, ou na ordem `m`. -/
def para (φ : CNF n) (J : ℕ) : Prop :=
  (Odd J ∧ 0 < parcial φ J) ∨ (Even J ∧ parcial φ J ≤ 0) ∨ J = φ.length

theorem para_em_m (φ : CNF n) : ∃ J, para φ J := ⟨φ.length, Or.inr (Or.inr rfl)⟩

open Classical in
/-- A primeira ordem em que se para. -/
noncomputable def corteDasOrdens (φ : CNF n) : ℕ := Nat.find (para_em_m φ)

open Classical in
theorem o_corte_das_ordens_cabe_em_m (φ : CNF n) : corteDasOrdens φ ≤ φ.length :=
  Nat.find_min' (para_em_m φ) (Or.inr (Or.inr rfl))

/-- Onde a regra para, a resposta é a certa. -/
theorem onde_para_responde_certo (φ : CNF n) (J : ℕ) (h : para φ J) : SAT φ ↔ 0 < parcial φ J := by
  rw [ha_nome_sse_nomes]
  rcases h with ⟨ho, hp⟩ | ⟨he, hp⟩ | rfl
  · have := a_parcial_impar_fica_abaixo φ J ho
    exact ⟨fun _ => hp, fun _ => by omega⟩
  · have := a_parcial_par_fica_acima φ J he
    exact ⟨fun hn => by omega, fun hq => by omega⟩
  · rw [na_ordem_m_a_parcial_e_exata]
    exact Int.natCast_pos.symm

open Classical in
/-- ★ **TETELESTAI DAS ORDENS.** A regra para até a ordem `m` e responde certo para toda fórmula. -/
theorem tetelestai_das_ordens (φ : CNF n) :
    corteDasOrdens φ ≤ φ.length ∧ (SAT φ ↔ 0 < parcial φ (corteDasOrdens φ)) :=
  ⟨o_corte_das_ordens_cabe_em_m φ, onde_para_responde_certo φ _ (Nat.find_spec (para_em_m φ))⟩

theorem a_parcial_um (φ : CNF n) : parcial φ 1 = (2 : ℤ) ^ n - (total φ : ℤ) := by
  unfold parcial
  rw [Finset.sum_range_succ, Finset.sum_range_one, o_momento_zero, o_momento_um]
  push_cast
  ring

open Classical in
/-- Abaixo de um, a primeira ordem decide: o corte vem na ordem um, no máximo, e há Nome. -/
theorem abaixo_de_um_a_primeira_ordem_decide (φ : CNF n) (h : total φ < 2 ^ n) :
    corteDasOrdens φ ≤ 1 ∧ SAT φ := by
  have p : (0 : ℤ) < parcial φ 1 := by
    rw [a_parcial_um]
    have : (total φ : ℤ) < (2 : ℤ) ^ n := by exact_mod_cast h
    linarith
  have q : para φ 1 := Or.inl ⟨odd_one, p⟩
  exact ⟨Nat.find_min' (para_em_m φ) q, (onde_para_responde_certo φ 1 q).mpr p⟩

/-- ★ **PAREDE.** A derivada no zero não decide: duas fórmulas com a mesma derivada no zero (a mesma soma por
cláusula), uma com Nome e a outra sem. -/
theorem a_primeira_ordem_nao_decide :
    total ORelogioDoPareamento.semPar = total ORelogioDoPareamento.comPar ∧
    SAT ORelogioDoPareamento.comPar ∧ ¬ SAT ORelogioDoPareamento.semPar :=
  ⟨by decide +kernel, ORelogioDoPareamento.com_par_tem_nome, ORelogioDoPareamento.sem_par_nao_tem_nome⟩

/-- O custo da ordem `j`, em parcelas: `C(m, j) ≤ mʲ`; todas as ordens juntas, `2ᵐ`. -/
theorem o_custo_da_ordem (φ : CNF n) :
    (∀ j, (φ.sublistsLen j).length ≤ φ.length ^ j) ∧
    (∑ j ∈ range (φ.length + 1), (φ.sublistsLen j).length) = 2 ^ φ.length := by
  refine ⟨fun j => ?_, ?_⟩
  · rw [as_parcelas_da_ordem]
    exact Nat.choose_le_pow φ.length j
  · simp only [as_parcelas_da_ordem]
    exact Nat.sum_range_choose φ.length

end TGLExt.ADerivadaNoZeroELocal

#print axioms TGLExt.ADerivadaNoZeroELocal.a_derivada_no_zero_e_local
#print axioms TGLExt.ADerivadaNoZeroELocal.o_momento_e_local
#print axioms TGLExt.ADerivadaNoZeroELocal.o_traco_e_o_polinomio_dos_momentos
#print axioms TGLExt.ADerivadaNoZeroELocal.a_leitura_no_passo
#print axioms TGLExt.ADerivadaNoZeroELocal.a_parcial_e_os_nomes_mais_o_resto
#print axioms TGLExt.ADerivadaNoZeroELocal.as_ordens_ate_m_decidem
#print axioms TGLExt.ADerivadaNoZeroELocal.tetelestai_das_ordens
#print axioms TGLExt.ADerivadaNoZeroELocal.abaixo_de_um_a_primeira_ordem_decide
#print axioms TGLExt.ADerivadaNoZeroELocal.a_primeira_ordem_nao_decide
#print axioms TGLExt.ADerivadaNoZeroELocal.o_custo_da_ordem
