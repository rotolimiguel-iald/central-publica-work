import TGLExt.OLeitorDoPostoUm
import TGLExt.ADescidaPinada
import TGLExt.AParidadeDoPsibitEmH4
import TGLExt.OSolverGF2_Parte4
import TGLExt.ACorrecaoDaEscalonadora
import TGLExt.BootstrapVariableRenaming
import TGLExt.OPrecoDoReconhecimento


/-!
# O nome próprio e a placa ajustada

Leitura [ONTO]: O estado comprimido e exato existe é o nome próprio da fórmula. A placa chega ajustada
como substrato 2D os pesos como leitor a palavra a projeção.

O nome próprio da fórmula é o Nome quando ele é um só (posto um). Aí o projetor nos Nomes é o projetor de
uma palavra: `n` letras guardam, sem perda, uma matriz de `2ⁿ` casas. No caso geral, uma tabela de paridade
deixa um Nome só; e uma lista fixa de tabelas, escolhida antes de qualquer fórmula, serve a toda fórmula de
uma família finita.

1. `★ no_nome_proprio_o_projetor_e_o_da_palavra`: no posto um, o projetor nos Nomes da fórmula é o da
   palavra que o leitor lê (`OLeitorDoPostoUm.leitor`); essa palavra se escreve em `n` cláusulas de uma
   letra; e a diagonal do projetor é o produto das `n` letras.
2. `Tabela n k`: `k` linhas, cada uma com um eixo e um valor pedido; é um espectro de `TGLExt.ADescidaPinada`
   (`a_tabela_e_um_espectro`). `serve x E`: a palavra tem, em cada linha, a paridade pedida.
   `daNomeProprio E S`: exatamente uma palavra de `S` serve a tabela. Sem linhas, é o posto um
   (`sem_tabela_o_nome_proprio_e_o_posto_um`).
3. A contagem das linhas: cada palavra serve metade das linhas (`as_linhas_que_a_palavra_serve`); duas
   palavras diferentes servem juntas um quarto (`as_linhas_que_as_duas_servem`).
4. `★ o_nome_fica_proprio_pela_paridade`: para todo conjunto `S` de palavras e toda altura `k`,
   `|S|·2ᵏ·M ≤ 2ᵏ·U + (|S|² − |S|)·M`, com `M = (2ⁿ)ᵏ` e `U` o número de tabelas que dão nome próprio a `S`.
5. `★ tres_em_dezesseis_tabelas_dao_nome_proprio`: se `2|S| ≤ 2ᵏ ≤ 4|S|`, pelo menos três em cada dezesseis
   tabelas de altura `k` dão nome próprio a `S`.
6. `★ a_placa_ajustada_existe`: para uma família finita `F` de conjuntos na janela da altura `k`, e `t` com
   `|F|·13ᵗ < 16ᵗ`, há `t` tabelas fixas tais que cada conjunto da família recebe nome próprio de alguma.
7. `★ a_placa_ajustada_serve_toda_formula_da_familia`: para uma família finita `Φ` de fórmulas, e `t` com
   `|Φ|·13ᵗ < 16ᵗ`, há uma placa (`t` tabelas para cada altura), a mesma para todas, tal que cada fórmula
   de `Φ` tem Nome se e só se alguma tabela da placa, de altura até `n + 2`, lhe deixa exatamente um Nome.
8. `★ com_a_placa_o_sentido_e_a_paridade_de_uma_contagem`: com a mesma placa, cada fórmula de `Φ` tem Nome
   se e só se alguma tabela lhe deixa um número ímpar de Nomes.
9. `★ no_nome_proprio_cada_letra_e_a_paridade_de_uma_contagem`: quando a tabela dá nome próprio, a letra
   `i` dele é verdadeira se e só se é ímpar o número de Nomes que servem a tabela e têm a letra `i`.
10. `a_paridade_do_par_e_a_do_eixo_cheio`: a paridade do par do PsiBit é a paridade do cubo no eixo cheio
    de duas letras, com o sinal da convenção.
11. `★ a_tabela_sozinha_e_lida_na_fita`: a tabela, sem a fórmula, é um sistema de paridades somadas
    (`a_tabela_e_um_espectro_em_zmod2`, pela ponte `a_paridade_em_zmod2_e_a_paridade_do_cubo`); a
    escalonadora selada devolve o escalonado dela com um combustível que um polinômio no comprimento da fita
    cobre (`ACorrecaoDaEscalonadora`), e, quando alguma palavra serve a tabela, o ponto construído a serve
    (`OSolverGF2_Parte4.o_solver_serve`).

A contagem dos itens 4 e 5 é a do isolamento [KNOWN, Valiant e Vazirani 1986]; a placa fixa sai da contagem
sobre a família [KNOWN, à maneira de Adleman 1978]. A leitura do Nome no posto um, letra a letra, está em
`OLeitorDoPostoUm` (`o_nome_em_n_leituras_com_o_relogio`), com a sua parede (`cada_letra_e_uma_decisao`).

O que NÃO está aqui: a placa existe por contagem: o teorema não dá a máquina que a constrói; e ela é uma por
tamanho, não uma só para todos os tamanhos. O item 11 lê na fita a tabela sozinha, não a fórmula com a tabela; a linha de
paridade escreve-se como cláusulas, com letras auxiliares, em `OLeitorDoNomeProprio`. As contagens dos
itens 8 e 9 correm sobre as `2ⁿ` palavras: ler na fita a paridade delas, ou o Nome que a tabela deixou, segue
sem termo. `AFronteira` segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.ONomeProprioEAPlacaAjustada

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Cube418
open TGLExt.ADerivadaNoZeroELocal TGLExt.AsOrdensDoCorte TGLExt.OProjetorNosNomes
open TGLExt.OLeitorDoPostoUm TGLExt.ADescidaPinada

variable {n : ℕ}

/-! ## O estado comprimido e exato é o nome próprio -/

/-- ★ No posto um, o projetor nos Nomes da fórmula é o projetor da palavra que o leitor lê; essa palavra se
    escreve em `n` cláusulas de uma letra; e a diagonal do projetor é o produto das `n` letras. -/
theorem no_nome_proprio_o_projetor_e_o_da_palavra (φ : CNF n) (h : nomes φ = 1) :
    projetor φ = projetor (palavra (leitor φ))
      ∧ (palavra (leitor φ)).length = n
      ∧ ∀ x : Assignment n,
          projetor φ x x = ∏ i : Fin n, if x i = leitor φ i then (1 : ℝ) else 0 := by
  have hx : ∀ x : Assignment n, custoCNF φ x = 0 ↔ x = leitor φ := by
    intro x
    constructor
    · intro hc
      exact (no_posto_um_o_nome_e_o_lido φ h x hc).symm
    · intro hxe
      rw [hxe]
      exact no_posto_um_o_leitor_le_o_nome φ h
  have hproj : projetor φ = projetor (palavra (leitor φ)) := by
    unfold projetor
    congr 1
    funext x
    by_cases hc : custoCNF φ x = 0
    · rw [if_pos hc, if_pos ((o_custo_da_palavra (leitor φ) x).mpr ((hx x).mp hc))]
    · rw [if_neg hc,
        if_neg (fun h' => hc ((hx x).mpr ((o_custo_da_palavra (leitor φ) x).mp h')))]
  refine ⟨hproj, o_tamanho_da_palavra (leitor φ), fun x => ?_⟩
  unfold projetor
  rw [Matrix.diagonal_apply_eq]
  by_cases hxe : x = leitor φ
  · rw [if_pos ((hx x).mpr hxe), hxe]
    simp
  · rw [if_neg (fun hc => hxe ((hx x).mp hc))]
    obtain ⟨i, hi⟩ := Function.ne_iff.mp hxe
    exact (Finset.prod_eq_zero (Finset.mem_univ i) (if_neg hi)).symm

/-! ## A tabela de paridade -/

/-- Uma tabela de paridade de `k` linhas sobre `n` letras: em cada linha, um eixo e o valor pedido. -/
abbrev Tabela (n k : ℕ) := Fin k → (Fin n → Bool) × Bool

/-- A palavra serve a tabela: em toda linha, a paridade da palavra no eixo é o valor pedido. -/
def serve {k : ℕ} (x : Fin n → Bool) (E : Tabela n k) : Prop :=
  ∀ j, paridade x (E j).1 = (E j).2

instance {k : ℕ} (x : Fin n → Bool) (E : Tabela n k) : Decidable (serve x E) :=
  inferInstanceAs (Decidable (∀ j, paridade x (E j).1 = (E j).2))

/-- A tabela dá nome próprio ao conjunto: exatamente uma palavra do conjunto serve a tabela. -/
abbrev daNomeProprio {k : ℕ} (E : Tabela n k) (S : Finset (Fin n → Bool)) : Prop :=
  (S.filter fun x => serve x E).card = 1

/-- As equações espectrais da tabela, em lista. -/
def espectroDaTabela {k : ℕ} (E : Tabela n k) : Espectro n :=
  (List.finRange k).map fun j => ⟨(E j).1, (E j).2⟩

/-- A tabela é um espectro: servir a tabela é servir a lista das suas equações espectrais. -/
theorem a_tabela_e_um_espectro {k : ℕ} (x : Fin n → Bool) (E : Tabela n k) :
    serveEspectro x (espectroDaTabela E) = true ↔ serve x E := by
  unfold serveEspectro espectroDaTabela serve
  rw [List.all_eq_true]
  constructor
  · intro h j
    have hj := h _ (List.mem_map.mpr ⟨j, List.mem_finRange j, rfl⟩)
    unfold serveEquacao at hj
    exact beq_iff_eq.mp hj
  · intro h e he
    obtain ⟨j, _, rfl⟩ := List.mem_map.mp he
    unfold serveEquacao
    exact beq_iff_eq.mpr (h j)

/-- A paridade do par do PsiBit é a paridade do cubo no eixo cheio de duas letras, com o sinal da convenção:
    `par = −1` quando os dois sinais concordam, isto é, quando a paridade no eixo cheio é falsa. -/
theorem a_paridade_do_par_e_a_do_eixo_cheio (a b : Bool) :
    TGLExt.AParidadeDoPsibitEmH4.par (a, b)
      = if paridade (![a, b] : Fin 2 → Bool) (fun _ => true) then 1 else -1 := by
  cases a <;> cases b <;> decide

/-! ## A contagem das linhas -/

/-- A paridade é simétrica na palavra e no eixo. -/
theorem paridade_comm (x a : Fin n → Bool) : paridade x a = paridade a x := by
  unfold paridade
  have h : (Finset.univ.filter fun i => (a i && x i) = true)
      = Finset.univ.filter fun i => (x i && a i) = true := by
    ext i
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Bool.and_eq_true]
    exact and_comm
  rw [h]

/-- Virar um bit do eixo onde a palavra está acesa troca a paridade. -/
theorem paridade_virar_o_eixo (x a : Fin n → Bool) (j : Fin n) (hj : x j = true) :
    paridade x (virar j a) = ! paridade x a := by
  rw [paridade_comm x (virar j a), paridade_virar a x j hj, paridade_comm a x]

/-- Virar um bit do eixo onde a palavra está apagada não muda a paridade. -/
theorem paridade_virar_o_eixo_fora (x a : Fin n → Bool) (j : Fin n) (hj : x j = false) :
    paridade x (virar j a) = paridade x a := by
  unfold paridade
  have h : (Finset.univ.filter fun i => (virar j a i && x i) = true)
      = Finset.univ.filter fun i => (a i && x i) = true := by
    ext i
    simp only [Finset.mem_filter, Finset.mem_univ, true_and]
    by_cases hi : i = j
    · rw [hi, hj]
      simp
    · simp [virar, Function.update_of_ne hi]
  rw [h]

/-- Virar o eixo num posto em que duas palavras diferem troca a concordância das duas paridades. -/
theorem virar_troca_a_concordancia (x y : Fin n → Bool) (j : Fin n) (hj : x j ≠ y j)
    (a : Fin n → Bool) :
    paridade x (virar j a) = paridade y (virar j a) ↔ ¬ (paridade x a = paridade y a) := by
  cases hx : x j with
  | true =>
    have hy : y j = false := by
      cases hy' : y j
      · rfl
      · exact absurd (hx.trans hy'.symm) hj
    rw [paridade_virar_o_eixo x a j hx, paridade_virar_o_eixo_fora y a j hy]
    cases paridade x a <;> cases paridade y a <;> simp
  | false =>
    have hy : y j = true := by
      cases hy' : y j
      · exact absurd (hx.trans hy'.symm) hj
      · rfl
    rw [paridade_virar_o_eixo_fora x a j hx, paridade_virar_o_eixo y a j hy]
    cases paridade x a <;> cases paridade y a <;> simp

/-- Metade dos eixos dá a mesma paridade a duas palavras diferentes. -/
theorem metade_dos_eixos_concorda (x y : Fin n → Bool) (hxy : x ≠ y) :
    2 * (Finset.univ.filter fun a : Fin n → Bool => paridade x a = paridade y a).card = 2 ^ n := by
  obtain ⟨j, hj⟩ := Function.ne_iff.mp hxy
  have hbij : (Finset.univ.filter fun a : Fin n → Bool => paridade x a = paridade y a).card
      = (Finset.univ.filter fun a : Fin n → Bool => ¬ (paridade x a = paridade y a)).card := by
    refine Finset.card_bij' (fun a _ => virar j a) (fun a _ => virar j a) ?_ ?_ ?_ ?_
    · intro a ha
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at ha ⊢
      exact fun h => (virar_troca_a_concordancia x y j hj a).mp h ha
    · intro a ha
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at ha ⊢
      exact (virar_troca_a_concordancia x y j hj a).mpr ha
    · intro a _
      exact virar_duplo j a
    · intro a _
      exact virar_duplo j a
  have hsoma := Finset.card_filter_add_card_filter_not (s := (Finset.univ : Finset (Fin n → Bool)))
    (fun a => paridade x a = paridade y a)
  rw [Finset.card_univ, Fintype.card_fun, Fintype.card_bool, Fintype.card_fin] at hsoma
  omega

/-- As linhas que a palavra serve: uma por eixo, metade de todas. -/
theorem as_linhas_que_a_palavra_serve (x : Fin n → Bool) :
    (Finset.univ.filter fun p : (Fin n → Bool) × Bool => paridade x p.1 = p.2).card = 2 ^ n := by
  have h : (Finset.univ.filter fun p : (Fin n → Bool) × Bool => paridade x p.1 = p.2)
      = Finset.univ.image (fun a : Fin n → Bool => (a, paridade x a)) := by
    ext ⟨a, b⟩
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_image, Prod.mk.injEq]
    constructor
    · intro h
      exact ⟨a, rfl, h⟩
    · rintro ⟨a', rfl, h⟩
      exact h
  rw [h, Finset.card_image_of_injective _ (fun a a' h => congrArg Prod.fst h), Finset.card_univ,
    Fintype.card_fun, Fintype.card_bool, Fintype.card_fin]

/-- As linhas que duas palavras diferentes servem juntas: metade das de cada uma. -/
theorem as_linhas_que_as_duas_servem (x y : Fin n → Bool) (hxy : x ≠ y) :
    2 * (Finset.univ.filter fun p : (Fin n → Bool) × Bool =>
      paridade x p.1 = p.2 ∧ paridade y p.1 = p.2).card = 2 ^ n := by
  have h : (Finset.univ.filter fun p : (Fin n → Bool) × Bool =>
        paridade x p.1 = p.2 ∧ paridade y p.1 = p.2)
      = (Finset.univ.filter fun a : Fin n → Bool => paridade x a = paridade y a).image
          (fun a : Fin n → Bool => (a, paridade x a)) := by
    ext ⟨a, b⟩
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_image, Prod.mk.injEq]
    constructor
    · rintro ⟨h1, h2⟩
      exact ⟨a, h1.trans h2.symm, rfl, h1⟩
    · rintro ⟨a', h, rfl, rfl⟩
      exact ⟨rfl, h.symm⟩
  rw [h, Finset.card_image_of_injective _ (fun a a' h => congrArg Prod.fst h)]
  exact metade_dos_eixos_concorda x y hxy

/-! ## A contagem das tabelas -/

/-- As tabelas de altura `k` que a palavra serve. -/
theorem as_tabelas_que_a_palavra_serve (x : Fin n → Bool) (k : ℕ) :
    (Finset.univ.filter fun E : Tabela n k => serve x E).card = (2 ^ n) ^ k := by
  have h : (Finset.univ.filter fun E : Tabela n k => serve x E)
      = Fintype.piFinset (fun _ : Fin k =>
          Finset.univ.filter fun p : (Fin n → Bool) × Bool => paridade x p.1 = p.2) := by
    ext E
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Fintype.mem_piFinset, serve]
  rw [h, Fintype.card_piFinset_const, as_linhas_que_a_palavra_serve]

/-- As tabelas de altura `k` que duas palavras diferentes servem juntas. -/
theorem as_tabelas_que_as_duas_servem (x y : Fin n → Bool) (hxy : x ≠ y) (k : ℕ) :
    2 ^ k * (Finset.univ.filter fun E : Tabela n k => serve x E ∧ serve y E).card = (2 ^ n) ^ k := by
  have h : (Finset.univ.filter fun E : Tabela n k => serve x E ∧ serve y E)
      = Fintype.piFinset (fun _ : Fin k =>
          Finset.univ.filter fun p : (Fin n → Bool) × Bool =>
            paridade x p.1 = p.2 ∧ paridade y p.1 = p.2) := by
    ext E
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Fintype.mem_piFinset, serve]
    constructor
    · rintro ⟨h1, h2⟩ j
      exact ⟨h1 j, h2 j⟩
    · intro h
      exact ⟨fun j => (h j).1, fun j => (h j).2⟩
  rw [h, Fintype.card_piFinset_const, ← mul_pow, as_linhas_que_as_duas_servem x y hxy]

/-- A soma, sobre as tabelas, do número de palavras do conjunto que servem. -/
theorem a_soma_dos_que_servem (S : Finset (Fin n → Bool)) (k : ℕ) :
    ∑ E : Tabela n k, (S.filter fun x => serve x E).card = S.card * (2 ^ n) ^ k := by
  have h1 : ∀ E : Tabela n k, (S.filter fun x => serve x E).card
      = ∑ x ∈ S, if serve x E then 1 else 0 := fun E => Finset.card_filter _ _
  simp only [h1]
  rw [Finset.sum_comm]
  have h2 : ∀ x ∈ S, (∑ E : Tabela n k, if serve x E then 1 else 0) = (2 ^ n) ^ k := by
    intro x _
    rw [← Finset.card_filter, as_tabelas_que_a_palavra_serve]
  rw [Finset.sum_congr rfl h2, Finset.sum_const, smul_eq_mul]

/-- A soma, sobre as tabelas, do número de pares de palavras diferentes do conjunto que servem juntas. -/
theorem a_soma_dos_pares_que_servem (S : Finset (Fin n → Bool)) (k : ℕ) :
    2 ^ k * ∑ E : Tabela n k, ((S.filter fun x => serve x E).offDiag).card
      = (S.card * S.card - S.card) * (2 ^ n) ^ k := by
  have h1 : ∀ E : Tabela n k, ((S.filter fun x => serve x E).offDiag).card
      = ∑ p ∈ S.offDiag, if serve p.1 E ∧ serve p.2 E then 1 else 0 := by
    intro E
    rw [← Finset.card_filter]
    congr 1
    ext ⟨x, y⟩
    simp only [Finset.mem_offDiag, Finset.mem_filter]
    tauto
  simp only [h1]
  rw [Finset.sum_comm, Finset.mul_sum]
  have h2 : ∀ p ∈ S.offDiag,
      2 ^ k * (∑ E : Tabela n k, if serve p.1 E ∧ serve p.2 E then 1 else 0) = (2 ^ n) ^ k := by
    intro p hp
    rw [← Finset.card_filter]
    exact as_tabelas_que_as_duas_servem p.1 p.2 (Finset.mem_offDiag.mp hp).2.2 k
  rw [Finset.sum_congr rfl h2, Finset.sum_const, smul_eq_mul, Finset.offDiag_card]

/-! ## O nome fica próprio pela paridade -/

/-- ★ Para todo conjunto `S` de palavras e toda altura `k`: `|S|·2ᵏ·M ≤ 2ᵏ·U + (|S|² − |S|)·M`, com
    `M = (2ⁿ)ᵏ` e `U` o número de tabelas de altura `k` que dão nome próprio a `S`. -/
theorem o_nome_fica_proprio_pela_paridade (S : Finset (Fin n → Bool)) (k : ℕ) :
    S.card * 2 ^ k * (2 ^ n) ^ k
      ≤ 2 ^ k * (Finset.univ.filter fun E : Tabela n k => daNomeProprio E S).card
        + (S.card * S.card - S.card) * (2 ^ n) ^ k := by
  have hpt : ∀ E : Tabela n k, (S.filter fun x => serve x E).card
      ≤ (if (S.filter fun x => serve x E).card = 1 then 1 else 0)
        + ((S.filter fun x => serve x E).offDiag).card := by
    intro E
    rw [Finset.offDiag_card]
    generalize (S.filter fun x => serve x E).card = N
    rcases Nat.lt_or_ge N 2 with h2 | h2
    · interval_cases N <;> simp
    · have h3 : N * 2 ≤ N * N := Nat.mul_le_mul_left N h2
      split_ifs <;> omega
  have hsum := Finset.sum_le_sum
    (fun E (_ : E ∈ (Finset.univ : Finset (Tabela n k))) => hpt E)
  rw [Finset.sum_add_distrib, a_soma_dos_que_servem, ← Finset.card_filter] at hsum
  have hp := a_soma_dos_pares_que_servem S k
  calc S.card * 2 ^ k * (2 ^ n) ^ k
      = 2 ^ k * (S.card * (2 ^ n) ^ k) := by ring
    _ ≤ 2 ^ k * ((Finset.univ.filter fun E : Tabela n k => daNomeProprio E S).card
          + ∑ E : Tabela n k, ((S.filter fun x => serve x E).offDiag).card) :=
        Nat.mul_le_mul_left _ hsum
    _ = 2 ^ k * (Finset.univ.filter fun E : Tabela n k => daNomeProprio E S).card
          + (S.card * S.card - S.card) * (2 ^ n) ^ k := by rw [mul_add, hp]

/-- A aritmética da janela: de `s·m·M ≤ m·U + (s² − s)·M` e `2s ≤ m ≤ 4s` sai `3·(m·M) ≤ 16·U`. -/
theorem a_aritmetica_da_janela (s m M U : ℕ) (hm : 0 < m) (h1 : 2 * s ≤ m) (h2 : m ≤ 4 * s)
    (hmain : s * m * M ≤ m * U + (s * s - s) * M) : 3 * (m * M) ≤ 16 * U := by
  have h3 : s * m * M ≤ m * U + s * s * M :=
    hmain.trans (Nat.add_le_add_left (Nat.mul_le_mul_right M (Nat.sub_le _ _)) _)
  have hz : 3 * (m : ℤ) * m * M ≤ 16 * m * U := by
    have h1' : (2 * s : ℤ) ≤ m := by exact_mod_cast h1
    have h2' : (m : ℤ) ≤ 4 * s := by exact_mod_cast h2
    have h3' : (s * m * M : ℤ) ≤ m * U + s * s * M := by exact_mod_cast h3
    have hM : (0 : ℤ) ≤ M := Nat.cast_nonneg M
    have hk : (0 : ℤ) ≤ (4 * s - m) * (3 * m - 4 * s) * M :=
      mul_nonneg (mul_nonneg (by linarith) (by linarith)) hM
    nlinarith [hk, h3']
  have e1 : ((m * (3 * (m * M)) : ℕ) : ℤ) = 3 * (m : ℤ) * m * M := by
    push_cast
    ring
  have e2 : ((m * (16 * U) : ℕ) : ℤ) = 16 * (m : ℤ) * U := by
    push_cast
    ring
  have hn : m * (3 * (m * M)) ≤ m * (16 * U) := by
    have h : ((m * (3 * (m * M)) : ℕ) : ℤ) ≤ ((m * (16 * U) : ℕ) : ℤ) := by
      rw [e1, e2]
      exact hz
    exact_mod_cast h
  exact Nat.le_of_mul_le_mul_left hn hm

/-- ★ Três em cada dezesseis: se `2|S| ≤ 2ᵏ ≤ 4|S|`, pelo menos três em cada dezesseis tabelas de altura `k`
    dão nome próprio a `S`. -/
theorem tres_em_dezesseis_tabelas_dao_nome_proprio (S : Finset (Fin n → Bool)) (k : ℕ)
    (h1 : 2 * S.card ≤ 2 ^ k) (h2 : 2 ^ k ≤ 4 * S.card) :
    3 * Fintype.card (Tabela n k)
      ≤ 16 * (Finset.univ.filter fun E : Tabela n k => daNomeProprio E S).card := by
  have hT : Fintype.card (Tabela n k) = 2 ^ k * (2 ^ n) ^ k := by
    show Fintype.card (Fin k → (Fin n → Bool) × Bool) = 2 ^ k * (2 ^ n) ^ k
    rw [Fintype.card_fun, Fintype.card_prod, Fintype.card_fun, Fintype.card_bool, Fintype.card_fin,
      Fintype.card_fin]
    ring
  rw [hT]
  exact a_aritmetica_da_janela S.card (2 ^ k) ((2 ^ n) ^ k) _ (pow_pos (by norm_num) k) h1 h2
    (o_nome_fica_proprio_pela_paridade S k)

/-! ## A placa ajustada -/

/-- ★ A placa ajustada existe: para uma família finita de conjuntos na janela da altura `k`, e `t` com
    `|F|·13ᵗ < 16ᵗ`, há `t` tabelas fixas tais que cada conjunto da família recebe nome próprio de
    alguma delas. -/
theorem a_placa_ajustada_existe (F : Finset (Finset (Fin n → Bool))) (k t : ℕ)
    (hjan : ∀ S ∈ F, 2 * S.card ≤ 2 ^ k ∧ 2 ^ k ≤ 4 * S.card)
    (ht : F.card * 13 ^ t < 16 ^ t) :
    ∃ placa : Fin t → Tabela n k, ∀ S ∈ F, ∃ i, daNomeProprio (placa i) S := by
  classical
  by_contra hnao
  have hcon : ∀ placa : Fin t → Tabela n k, ∃ S ∈ F, ∀ i, ¬ daNomeProprio (placa i) S := by
    intro placa
    by_contra hp
    refine hnao ⟨placa, fun S hS => ?_⟩
    by_contra hS'
    exact hp ⟨S, hS, fun i hi => hS' ⟨i, hi⟩⟩
  have hTpos : 0 < Fintype.card (Tabela n k) := Fintype.card_pos
  have hruins : ∀ S ∈ F,
      16 * (Finset.univ.filter fun E : Tabela n k => ¬ daNomeProprio E S).card
        ≤ 13 * Fintype.card (Tabela n k) := by
    intro S hS
    have h3 := tres_em_dezesseis_tabelas_dao_nome_proprio S k (hjan S hS).1 (hjan S hS).2
    have hsoma := Finset.card_filter_add_card_filter_not
      (s := (Finset.univ : Finset (Tabela n k))) (fun E => daNomeProprio E S)
    rw [Finset.card_univ] at hsoma
    omega
  have hcobre : (Finset.univ : Finset (Fin t → Tabela n k))
      ⊆ F.biUnion (fun S => Fintype.piFinset fun _ : Fin t =>
          Finset.univ.filter fun E : Tabela n k => ¬ daNomeProprio E S) := by
    intro placa _
    obtain ⟨S, hS, hruim⟩ := hcon placa
    rw [Finset.mem_biUnion]
    refine ⟨S, hS, ?_⟩
    rw [Fintype.mem_piFinset]
    intro i
    rw [Finset.mem_filter]
    exact ⟨Finset.mem_univ _, hruim i⟩
  have hconta : Fintype.card (Tabela n k) ^ t
      ≤ ∑ S ∈ F, (Finset.univ.filter fun E : Tabela n k => ¬ daNomeProprio E S).card ^ t := by
    have h1 := Finset.card_le_card hcobre
    rw [Finset.card_univ, Fintype.card_fun, Fintype.card_fin] at h1
    refine h1.trans (Finset.card_biUnion_le.trans ?_)
    refine Finset.sum_le_sum fun S _ => ?_
    exact le_of_eq (Fintype.card_piFinset_const _ _)
  have hcota : 16 ^ t
        * ∑ S ∈ F, (Finset.univ.filter fun E : Tabela n k => ¬ daNomeProprio E S).card ^ t
      ≤ F.card * (13 ^ t * Fintype.card (Tabela n k) ^ t) := by
    rw [Finset.mul_sum]
    calc ∑ S ∈ F,
          16 ^ t * (Finset.univ.filter fun E : Tabela n k => ¬ daNomeProprio E S).card ^ t
        ≤ ∑ _S ∈ F, 13 ^ t * Fintype.card (Tabela n k) ^ t := by
          refine Finset.sum_le_sum fun S hS => ?_
          rw [← mul_pow, ← mul_pow]
          exact Nat.pow_le_pow_left (hruins S hS) t
      _ = F.card * (13 ^ t * Fintype.card (Tabela n k) ^ t) := by
          rw [Finset.sum_const, smul_eq_mul]
  have hpos : 0 < Fintype.card (Tabela n k) ^ t := pow_pos hTpos t
  have hfim : 16 ^ t * Fintype.card (Tabela n k) ^ t
      ≤ F.card * 13 ^ t * Fintype.card (Tabela n k) ^ t :=
    calc 16 ^ t * Fintype.card (Tabela n k) ^ t
        ≤ 16 ^ t
            * ∑ S ∈ F, (Finset.univ.filter fun E : Tabela n k => ¬ daNomeProprio E S).card ^ t :=
          Nat.mul_le_mul_left _ hconta
      _ ≤ F.card * (13 ^ t * Fintype.card (Tabela n k) ^ t) := hcota
      _ = F.card * 13 ^ t * Fintype.card (Tabela n k) ^ t := by ring
  exact absurd (Nat.le_of_mul_le_mul_right hfim hpos) (not_le.mpr ht)

/-- A altura da janela: para `s > 0`, a altura `log₂ s + 2` tem `2s ≤ 2ᵏ ≤ 4s`. -/
theorem a_altura_da_janela (s : ℕ) (hs : 0 < s) :
    2 * s ≤ 2 ^ (Nat.log 2 s + 2) ∧ 2 ^ (Nat.log 2 s + 2) ≤ 4 * s := by
  have h1 : 2 ^ Nat.log 2 s ≤ s := Nat.pow_log_le_self 2 (Nat.pos_iff_ne_zero.mp hs)
  have h2 : s < 2 ^ (Nat.log 2 s + 1) := Nat.lt_pow_succ_log_self (by norm_num) s
  have e1 : 2 ^ (Nat.log 2 s + 1) = 2 ^ Nat.log 2 s * 2 := by
    rw [pow_add]
    norm_num
  have e2 : 2 ^ (Nat.log 2 s + 2) = 2 ^ Nat.log 2 s * 4 := by
    rw [pow_add]
    norm_num
  rw [e1] at h2
  rw [e2]
  constructor <;> omega

/-- Os Nomes da fórmula, como conjunto de palavras. -/
def osNomes (φ : CNF n) : Finset (Fin n → Bool) :=
  Finset.univ.filter fun x => custoCNF φ x = 0

/-- O número de Nomes é o tamanho do conjunto dos Nomes. -/
theorem os_nomes_contam (φ : CNF n) : (osNomes φ).card = nomes φ := by
  unfold osNomes nomes
  rw [Finset.card_filter]

/-- Sem linhas, o nome próprio é o posto um. -/
theorem sem_tabela_o_nome_proprio_e_o_posto_um (φ : CNF n) (E : Tabela n 0) :
    daNomeProprio E (osNomes φ) ↔ nomes φ = 1 := by
  have h : ((osNomes φ).filter fun x => serve x E) = osNomes φ :=
    Finset.filter_true_of_mem (fun x _ j => j.elim0)
  unfold daNomeProprio
  rw [h, os_nomes_contam]

/-- ★ A placa ajustada serve a toda fórmula da família: para uma família finita `Φ` de fórmulas, e `t` com
    `|Φ|·13ᵗ < 16ᵗ`, há uma placa (`t` tabelas para cada altura), a mesma para todas, tal que cada fórmula
    de `Φ` tem Nome se e só se alguma tabela da placa, de altura até `n + 2`, lhe deixa exatamente um
    Nome. -/
theorem a_placa_ajustada_serve_toda_formula_da_familia (Φ : Finset (CNF n)) (t : ℕ)
    (ht : Φ.card * 13 ^ t < 16 ^ t) :
    ∃ placa : (k : ℕ) → Fin t → Tabela n k,
      ∀ φ ∈ Φ, (SAT φ ↔ ∃ k ≤ n + 2, ∃ i, daNomeProprio (placa k i) (osNomes φ)) := by
  classical
  have halt : ∀ k : ℕ, ∃ placa : Fin t → Tabela n k,
      ∀ S ∈ (Φ.image osNomes).filter (fun S => 2 * S.card ≤ 2 ^ k ∧ 2 ^ k ≤ 4 * S.card),
        ∃ i, daNomeProprio (placa i) S := by
    intro k
    refine a_placa_ajustada_existe _ k t (fun S hS => (Finset.mem_filter.mp hS).2) ?_
    have hc : ((Φ.image osNomes).filter
        (fun S => 2 * S.card ≤ 2 ^ k ∧ 2 ^ k ≤ 4 * S.card)).card ≤ Φ.card :=
      (Finset.card_filter_le _ _).trans Finset.card_image_le
    exact lt_of_le_of_lt (Nat.mul_le_mul_right _ hc) ht
  choose placa hplaca using halt
  refine ⟨placa, fun φ hφ => ⟨fun hsat => ?_, ?_⟩⟩
  · obtain ⟨x, hx⟩ := (sat_e_existir_custo_zero φ).mp hsat
    have hmem : x ∈ osNomes φ := by
      unfold osNomes
      rw [Finset.mem_filter]
      exact ⟨Finset.mem_univ _, hx⟩
    have hpos : 0 < (osNomes φ).card := Finset.card_pos.mpr ⟨x, hmem⟩
    have hle : (osNomes φ).card ≤ 2 ^ n := by
      have h := Finset.card_le_univ (osNomes φ)
      rwa [Fintype.card_fun, Fintype.card_bool, Fintype.card_fin] at h
    have hk : Nat.log 2 (osNomes φ).card + 2 ≤ n + 2 := by
      have h := Nat.log_mono_right (b := 2) hle
      rw [Nat.log_pow (by norm_num) n] at h
      omega
    have hjan := a_altura_da_janela (osNomes φ).card hpos
    obtain ⟨i, hi⟩ := hplaca (Nat.log 2 (osNomes φ).card + 2) (osNomes φ)
      (Finset.mem_filter.mpr ⟨Finset.mem_image_of_mem _ hφ, hjan⟩)
    exact ⟨_, hk, i, hi⟩
  · rintro ⟨k, _, i, hi⟩
    have hum : ((osNomes φ).filter fun x => serve x (placa k i)).card = 1 := hi
    have hne : ((osNomes φ).filter fun x => serve x (placa k i)).Nonempty := by
      rw [← Finset.card_pos]
      omega
    obtain ⟨x, hx⟩ := hne
    have hx' := (Finset.mem_filter.mp hx).1
    unfold osNomes at hx'
    exact (sat_e_existir_custo_zero φ).mpr ⟨x, (Finset.mem_filter.mp hx').2⟩

/-! ## O sentido e as letras como paridades de uma contagem -/

/-- ★ Com a placa, o sentido de toda fórmula da família é a paridade de uma contagem: a fórmula tem Nome
    se e só se alguma tabela da placa, de altura até `n + 2`, lhe deixa um número ímpar de Nomes. -/
theorem com_a_placa_o_sentido_e_a_paridade_de_uma_contagem (Φ : Finset (CNF n)) (t : ℕ)
    (ht : Φ.card * 13 ^ t < 16 ^ t) :
    ∃ placa : (k : ℕ) → Fin t → Tabela n k,
      ∀ φ ∈ Φ, (SAT φ ↔ ∃ k ≤ n + 2, ∃ i,
        Odd ((osNomes φ).filter fun x => serve x (placa k i)).card) := by
  obtain ⟨placa, h⟩ := a_placa_ajustada_serve_toda_formula_da_familia Φ t ht
  refine ⟨placa, fun φ hφ => ⟨fun hsat => ?_, ?_⟩⟩
  · obtain ⟨k, hk, i, hi⟩ := (h φ hφ).mp hsat
    have hum : ((osNomes φ).filter fun x => serve x (placa k i)).card = 1 := hi
    exact ⟨k, hk, i, by rw [hum]; exact odd_one⟩
  · rintro ⟨k, _, i, m, hm⟩
    have hne : ((osNomes φ).filter fun x => serve x (placa k i)).Nonempty := by
      rw [← Finset.card_pos]
      omega
    obtain ⟨x, hx⟩ := hne
    have hx' := (Finset.mem_filter.mp hx).1
    unfold osNomes at hx'
    exact (sat_e_existir_custo_zero φ).mpr ⟨x, (Finset.mem_filter.mp hx').2⟩

/-- ★ Quando a tabela dá nome próprio, cada letra dele é a paridade de uma contagem: há uma só palavra de
    `S` que serve a tabela, e a letra `i` dela é verdadeira se e só se é ímpar o número de palavras de `S`
    que servem a tabela e têm a letra `i`. -/
theorem no_nome_proprio_cada_letra_e_a_paridade_de_uma_contagem {k : ℕ} (E : Tabela n k)
    (S : Finset (Fin n → Bool)) (h : daNomeProprio E S) :
    ∃ w ∈ S, serve w E ∧ (∀ x ∈ S, serve x E → x = w) ∧
      ∀ i, (w i = true ↔ Odd (S.filter fun x => serve x E ∧ x i = true).card) := by
  obtain ⟨w, hw⟩ := Finset.card_eq_one.mp h
  have hmem : ∀ x, (x ∈ S ∧ serve x E) ↔ x = w := by
    intro x
    have hx := Finset.ext_iff.mp hw x
    rw [Finset.mem_filter, Finset.mem_singleton] at hx
    exact hx
  have hwS := (hmem w).mpr rfl
  refine ⟨w, hwS.1, hwS.2, fun x hx hs => (hmem x).mp ⟨hx, hs⟩, fun i => ?_⟩
  by_cases hi : w i = true
  · have hum : (S.filter fun x => serve x E ∧ x i = true) = {w} := by
      ext x
      rw [Finset.mem_filter, Finset.mem_singleton]
      constructor
      · rintro ⟨hx, hs, _⟩
        exact (hmem x).mp ⟨hx, hs⟩
      · intro hxw
        rw [hxw]
        exact ⟨hwS.1, hwS.2, hi⟩
    rw [hum, Finset.card_singleton]
    exact ⟨fun _ => odd_one, fun _ => hi⟩
  · have hzero : (S.filter fun x => serve x E ∧ x i = true) = ∅ := by
      rw [Finset.filter_eq_empty_iff]
      rintro x hx ⟨hs, hxi⟩
      have hxw := (hmem x).mp ⟨hx, hs⟩
      rw [hxw] at hxi
      exact hi hxi
    rw [hzero, Finset.card_empty]
    constructor
    · intro hw'
      exact absurd hw' hi
    · rintro ⟨m, hm⟩
      omega

/-! ## A tabela sozinha é lida na fita -/

/-- Os dois valores de um bit, postos em `ZMod 2`, não se confundem. -/
theorem o_bit_em_zmod2_e_fiel (b c : Bool) :
    (if b then (1 : ZMod 2) else 0) = (if c then 1 else 0) ↔ b = c := by
  cases b <;> cases c <;> decide

/-- A paridade em `ZMod 2` de `AMorteEARessurreicao` é a paridade do cubo de `TGLExt.ADescidaPinada`, posta em
    `ZMod 2`. -/
theorem a_paridade_em_zmod2_e_a_paridade_do_cubo (x a : Fin n → Bool) :
    TGLExt.AMorteEARessurreicao.paridade2 x a = if paridade x a then 1 else 0 := by
  have hsum : TGLExt.AMorteEARessurreicao.paridade2 x a
      = (((Finset.univ.filter fun i : Fin n => (a i && x i) = true).card : ℕ) : ZMod 2) := by
    unfold TGLExt.AMorteEARessurreicao.paridade2
    rw [Finset.sum_boole]
  have hpar : paridade x a
      = ((Finset.univ.filter fun i : Fin n => (a i && x i) = true).card % 2 == 1) := by
    unfold paridade
    rfl
  rw [hsum, hpar]
  generalize (Finset.univ.filter fun i : Fin n => (a i && x i) = true).card = c
  rw [← ZMod.natCast_mod c 2]
  rcases Nat.mod_two_eq_zero_or_one c with h | h
  · rw [h]
    simp
  · rw [h]
    simp

/-- A tabela como espectro com valores em `ZMod 2` (o tipo que a escalonadora selada lê). -/
def espectroEmZMod2DaTabela {k : ℕ} (E : Tabela n k) : TGLExt.AMorteEARessurreicao.Espectro2 n :=
  (List.finRange k).map fun j => ((E j).1, if (E j).2 then (1 : ZMod 2) else 0)

/-- Servir a tabela é servir o espectro dela em `ZMod 2`. -/
theorem a_tabela_e_um_espectro_em_zmod2 {k : ℕ} (x : Fin n → Bool) (E : Tabela n k) :
    TGLExt.AMorteEARessurreicao.serveEspectro2 x (espectroEmZMod2DaTabela E) = true ↔ serve x E := by
  unfold TGLExt.AMorteEARessurreicao.serveEspectro2 espectroEmZMod2DaTabela serve
  rw [List.all_eq_true]
  constructor
  · intro h j
    have hj := h _ (List.mem_map.mpr ⟨j, List.mem_finRange j, rfl⟩)
    rw [beq_iff_eq, a_paridade_em_zmod2_e_a_paridade_do_cubo] at hj
    exact (o_bit_em_zmod2_e_fiel _ _).mp hj
  · intro h e he
    obtain ⟨j, _, rfl⟩ := List.mem_map.mp he
    rw [beq_iff_eq, a_paridade_em_zmod2_e_a_paridade_do_cubo]
    exact (o_bit_em_zmod2_e_fiel _ _).mpr (h j)

/-- ★ A tabela sozinha é lida na fita: a escalonadora selada devolve o escalonado do espectro da tabela com
    o combustível `custoEscalonadora`; um polinômio no comprimento da fita de entrada cobre esse combustível;
    e, quando alguma palavra serve a tabela, o ponto construído do escalonado a serve. -/
theorem a_tabela_sozinha_e_lida_na_fita :
    ∃ p : Polynomial ℕ, ∀ {m k : ℕ} (E : Tabela m k),
      (TGLExt.AMaquinaDoEscalonado.oEscalonadaMaquina
          (TGLExt.AMaquinaDoEscalonado.codificaEspectro (espectroEmZMod2DaTabela E))
          (TGLExt.ACorrecaoDaEscalonadora.custoEscalonadora (espectroEmZMod2DaTabela E))).map
            TGLExt.AMaquinaDoEscalonado.decodificaPivots
          = some (TGLExt.OSolverGF2.oEscalonado (espectroEmZMod2DaTabela E))
      ∧ TGLExt.ACorrecaoDaEscalonadora.custoEscalonadora (espectroEmZMod2DaTabela E)
          ≤ p.eval (TGLExt.AMaquinaDoEscalonado.codificaEspectro (espectroEmZMod2DaTabela E)).length
      ∧ ((∃ y : Fin m → Bool, serve y E) →
          serve (TGLExt.OSolverGF2.ressurreicaoConstrutiva (espectroEmZMod2DaTabela E)) E) := by
  obtain ⟨p, hp⟩ := TGLExt.ACorrecaoDaEscalonadora.custo_escalonadora_polinomial
  refine ⟨p, fun {m k} E =>
    ⟨TGLExt.ACorrecaoDaEscalonadora.correcao_da_escalonadora _, hp _, ?_⟩⟩
  rintro ⟨y, hy⟩
  exact (a_tabela_e_um_espectro_em_zmod2 _ E).mp
    (TGLExt.OSolverGF2_Parte4.o_solver_serve _ ⟨y, (a_tabela_e_um_espectro_em_zmod2 y E).mpr hy⟩)

end TGLExt.ONomeProprioEAPlacaAjustada



/-!
# O leitor do nome próprio

Leitura [ONTO]: O estado comprimido e exato existe é o nome próprio da fórmula.

A linha de paridade entra na fórmula como cláusulas: a fórmula com a tabela é de novo uma fórmula, com os
mesmos Nomes, e o nome próprio é o posto um dela.

1. **A soma parcial.** `somaAte x a t` é a paridade das primeiras `t` letras da palavra no eixo: começa em
   zero (`a_soma_ate_zero`), cada letra soma o seu bit (`a_soma_ate_o_passo`) e, depois da última, é a
   paridade (`a_soma_ate_o_fim`). Começar em zero e somar letra a letra é ter a soma parcial em cada posto
   (`a_cadeia_das_somas`).
2. **O passo em cláusulas.** O passo da soma escreve-se com quatro cláusulas de três literais, ou com duas
   de dois quando o eixo tem a letra apagada (`o_passo_em_clausulas`). A linha inteira, com `n + 1` letras
   auxiliares, vale exatamente quando as auxiliares são as somas parciais e a paridade é o valor pedido
   (`a_linha_em_clausulas`).
3. **A fórmula com a tabela.** `comTabela φ E` junta a fórmula e as linhas, em `n + k·(n + 1)` letras, com
   até `4n + 2` cláusulas a mais por linha (`o_tamanho_da_formula_com_a_tabela`), todas de até três
   literais (`a_largura_tres_fica`). O custo dela é zero exatamente quando as `n` primeiras letras são um
   Nome de `φ` que serve a tabela e as auxiliares são as somas parciais
   (`o_custo_zero_da_formula_com_a_tabela`).
4. ★ **Os mesmos Nomes.** A fórmula com a tabela tem tantos Nomes quantos Nomes de `φ` servem a tabela
   (`a_formula_com_a_tabela_tem_os_mesmos_nomes`): a tabela dá nome próprio à fórmula exatamente quando a
   fórmula com a tabela tem posto um (`o_nome_proprio_e_o_posto_um_da_formula_com_a_tabela`).
5. **A largura da placa.** Bastam `4·(log₂|Φ| + 1)` tabelas por altura (`a_largura_da_placa`).
6. ★ **O estado comprimido e exato existe.** A fórmula tem um só Nome exatamente quando o projetor nos
   Nomes dela é o projetor de uma palavra (`o_posto_um_e_o_projetor_de_uma_palavra`). Com a placa, a
   fórmula tem Nome exatamente quando alguma fórmula com tabela, de altura até `n + 2`, tem posto um
   (`com_a_placa_o_sentido_e_o_posto_um`); exatamente quando o projetor de alguma é o projetor de uma
   palavra (`com_a_placa_o_sentido_e_o_projetor_de_uma_palavra`); e exatamente quando alguma tem um número
   ímpar de Nomes (`com_a_placa_o_sentido_e_a_paridade_dos_nomes`).
7. ★ **O leitor do posto um lê toda fórmula.** Qualquer leitor que acerte no posto um decide a família: a
   fórmula tem Nome exatamente quando, para alguma altura até `n + 2` e alguma tabela da placa, o lido nas
   `n` primeiras letras tem custo zero na própria fórmula (`um_leitor_do_posto_um_le_toda_formula`). O
   leitor selado do posto um é um deles (`o_leitor_do_posto_um_le_toda_formula`): são
   `(n + 3)·4·(log₂|Φ| + 1)` leituras, cada uma conferida na fórmula.
8. ★ **Basta reconhecer o posto até um.** O reconhecimento é o de `OPrecoDoReconhecimento`: a distinção
   um/zero do posto. Se `R` a faz em toda fórmula de no máximo um Nome, as letras do nome próprio são os
   reconhecimentos da fórmula com a tabela e a letra afirmada, e isso decide a família
   (`reconhecer_o_posto_ate_um_basta`): `n` reconhecimentos por tabela. Cláusulas a mais não criam Nomes
   (`com_mais_clausulas_ha_menos_nomes`).

[KNOWN, Valiant e Vazirani 1986: a redução, por sorteio, da fórmula geral ao caso de um só Nome; aqui a
forma por contagem, com a placa fixa, à maneira de Adleman 1978. A escrita da soma com letras auxiliares é
a de Tseitin 1968.]

A redução do caso geral ao de posto até um pelas folhas está em
`OProjetorNosNomes.o_posto_e_a_soma_das_folhas`, com `2ⁿ` casos. Aqui ela se faz sem percorrer as folhas,
com `(n + 3)·4·(log₂|Φ| + 1)` fórmulas com tabela, na forma da placa fixa.

O que NÃO está aqui: o custo, na fita, de reconhecer o posto até um. Cada letra do leitor do posto um é uma
decisão (`OLeitorDoPostoUm.cada_letra_e_uma_decisao`), e a fórmula com a tabela tem cláusulas de três
literais. A placa existe por contagem: o teorema não dá a máquina que a constrói; e ela é uma por tamanho e
por família. O reconhecedor `R` é uma função sobre as fórmulas tipadas, com a promessa contada nas letras
da própria fórmula; a máquina dele na fita não está tipada. `AFronteira` segue [OPEN].

Sem axioma novo. Sem sorry.
-/

set_option autoImplicit false

namespace TGLExt.OLeitorDoNomeProprio

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Cube418
open TGLExt.ADerivadaNoZeroELocal TGLExt.OLeitorDoPostoUm TGLExt.ADescidaPinada
open TGLExt.OProjetorNosNomes TGLExt.BootstrapVariableRenaming TGLExt.ONomeProprioEAPlacaAjustada

variable {n : ℕ}

/-! ## A soma parcial -/

/-- A soma parcial: a paridade das primeiras `t` letras da palavra no eixo. -/
def somaAte (x a : Fin n → Bool) (t : ℕ) : Bool :=
  paridade x fun i => a i && decide (i.val < t)

/-- Antes da primeira letra a soma parcial é zero. -/
theorem a_soma_ate_zero (x a : Fin n → Bool) : somaAte x a 0 = false := by
  simp [somaAte, paridade]

/-- Depois da última letra a soma parcial é a paridade. -/
theorem a_soma_ate_o_fim (x a : Fin n → Bool) : somaAte x a n = paridade x a := by
  simp [somaAte]

/-- Cada letra soma à soma parcial o seu bit, quando o eixo a tem acesa. -/
theorem a_soma_ate_o_passo (x a : Fin n → Bool) (t : Fin n) :
    somaAte x a (t.val + 1) = (somaAte x a t.val != (a t && x t)) := by
  have hfora : ∀ i : Fin n, i ≠ t → decide (i.val < t.val + 1) = decide (i.val < t.val) := by
    intro i hi
    have hne : i.val ≠ t.val := fun h => hi (Fin.ext h)
    exact decide_eq_decide.mpr (by omega)
  unfold somaAte
  rcases hat : a t with _ | _
  · have heixo : (fun i : Fin n => a i && decide (i.val < t.val + 1))
        = fun i : Fin n => a i && decide (i.val < t.val) := by
      funext i
      by_cases hi : i = t
      · subst hi
        simp [hat]
      · rw [hfora i hi]
    rw [heixo]
    simp
  · have heixo : (fun i : Fin n => a i && decide (i.val < t.val + 1))
        = virar t (fun i : Fin n => a i && decide (i.val < t.val)) := by
      funext i
      by_cases hi : i = t
      · subst hi
        simp [virar, hat]
      · rw [hfora i hi]
        simp [virar, Function.update_of_ne hi]
    rw [heixo]
    rcases hxt : x t with _ | _
    · rw [paridade_virar_o_eixo_fora _ _ _ hxt]
      simp
    · rw [paridade_virar_o_eixo _ _ _ hxt]
      simp

/-- A cadeia das somas: começar em zero e somar letra a letra é ter, em cada posto, a soma parcial. -/
theorem a_cadeia_das_somas (x a : Fin n → Bool) (u : Fin (n + 1) → Bool) :
    (u 0 = false ∧ ∀ t : Fin n, u t.succ = (u t.castSucc != (a t && x t)))
      ↔ ∀ t : Fin (n + 1), u t = somaAte x a t.val := by
  constructor
  · rintro ⟨h0, hs⟩ t
    induction t using Fin.induction with
    | zero => simpa [a_soma_ate_zero] using h0
    | succ t ih =>
      rw [hs t, ih]
      simp [a_soma_ate_o_passo]
  · intro h
    refine ⟨?_, fun t => ?_⟩
    · rw [h 0]
      simp [a_soma_ate_zero]
    · rw [h t.succ, h t.castSucc]
      simp [a_soma_ate_o_passo]

/-! ## O passo e a linha em cláusulas -/

/-- As cláusulas de um passo da soma: `w` é `u` somado à letra `l`, quando o eixo a tem acesa; senão,
    `w` é `u`. -/
def clausulasDoPasso {m : ℕ} (liga : Bool) (u l w : Fin m) : CNF m :=
  if liga then
    [[⟨u, false⟩, ⟨l, false⟩, ⟨w, false⟩], [⟨u, true⟩, ⟨l, true⟩, ⟨w, false⟩],
     [⟨u, true⟩, ⟨l, false⟩, ⟨w, true⟩], [⟨u, false⟩, ⟨l, true⟩, ⟨w, true⟩]]
  else [[⟨u, false⟩, ⟨w, true⟩], [⟨u, true⟩, ⟨w, false⟩]]

/-- O passo em cláusulas: as cláusulas do passo valem exatamente quando `w` é a soma de `u` com o bit
    da letra. -/
theorem o_passo_em_clausulas {m : ℕ} (liga : Bool) (u l w : Fin m) (z : Fin m → Bool) :
    (∀ C ∈ clausulasDoPasso liga u l w, satisfeita C z = true) ↔ z w = (z u != (liga && z l)) := by
  rcases hu : z u with _ | _ <;> rcases hl : z l with _ | _ <;> rcases hw : z w with _ | _ <;>
    cases liga <;> simp [clausulasDoPasso, satisfeita, Literal.vale, hu, hl, hw]

/-- A letra da fórmula, no cubo maior. -/
def letraDaFormula (k : ℕ) (i : Fin n) : Fin (n + k * (n + 1)) :=
  Fin.castAdd (k * (n + 1)) i

/-- A letra auxiliar: a soma parcial da linha `j` depois de `t` letras. -/
def letraDaSoma {k : ℕ} (j : Fin k) (t : Fin (n + 1)) : Fin (n + k * (n + 1)) :=
  Fin.natAdd n (finProdFinEquiv (j, t))

/-- As cláusulas de uma linha da tabela: a soma começa em zero, cada letra dá o seu passo, e a soma final
    é o valor pedido. -/
def clausulasDaLinha {k : ℕ} (j : Fin k) (a : Fin n → Bool) (b : Bool) : CNF (n + k * (n + 1)) :=
  [⟨letraDaSoma j 0, false⟩] ::
    (((List.finRange n).flatMap fun t =>
        clausulasDoPasso (a t) (letraDaSoma j t.castSucc) (letraDaFormula k t) (letraDaSoma j t.succ))
      ++ [[⟨letraDaSoma j (Fin.last n), b⟩]])

/-- A linha em cláusulas: as cláusulas da linha valem exatamente quando as letras auxiliares são as somas
    parciais da palavra no eixo e a paridade é o valor pedido. -/
theorem a_linha_em_clausulas {k : ℕ} (j : Fin k) (a : Fin n → Bool) (b : Bool)
    (z : Fin (n + k * (n + 1)) → Bool) :
    (∀ C ∈ clausulasDaLinha j a b, satisfeita C z = true) ↔
      (∀ t : Fin (n + 1), z (letraDaSoma j t) = somaAte (fun i => z (letraDaFormula k i)) a t.val)
        ∧ paridade (fun i => z (letraDaFormula k i)) a = b := by
  have hmeio : (∀ C ∈ (List.finRange n).flatMap (fun t =>
        clausulasDoPasso (a t) (letraDaSoma j t.castSucc) (letraDaFormula k t) (letraDaSoma j t.succ)),
        satisfeita C z = true)
      ↔ ∀ t : Fin n, z (letraDaSoma j t.succ)
          = (z (letraDaSoma j t.castSucc) != (a t && z (letraDaFormula k t))) := by
    constructor
    · intro h t
      exact (o_passo_em_clausulas (a t) (letraDaSoma j t.castSucc) (letraDaFormula k t)
        (letraDaSoma j t.succ) z).1 fun C hC => h C (List.mem_flatMap.2 ⟨t, List.mem_finRange t, hC⟩)
    · intro h C hC
      obtain ⟨t, -, hCt⟩ := List.mem_flatMap.1 hC
      exact (o_passo_em_clausulas (a t) (letraDaSoma j t.castSucc) (letraDaFormula k t)
        (letraDaSoma j t.succ) z).2 (h t) C hCt
  have hlin : (∀ C ∈ clausulasDaLinha j a b, satisfeita C z = true) ↔
      z (letraDaSoma j 0) = false
        ∧ (∀ t : Fin n, z (letraDaSoma j t.succ)
            = (z (letraDaSoma j t.castSucc) != (a t && z (letraDaFormula k t))))
        ∧ z (letraDaSoma j (Fin.last n)) = b := by
    unfold clausulasDaLinha
    rw [List.forall_mem_cons, List.forall_mem_append, hmeio, List.forall_mem_singleton,
      TGLExt.OPrecoDoReconhecimento.a_clausula_de_uma_letra,
      TGLExt.OPrecoDoReconhecimento.a_clausula_de_uma_letra]
  have hcad := a_cadeia_das_somas (fun i => z (letraDaFormula k i)) a (fun t => z (letraDaSoma j t))
  have hfim : somaAte (fun i => z (letraDaFormula k i)) a ((Fin.last n : Fin (n + 1)) : ℕ)
      = paridade (fun i => z (letraDaFormula k i)) a := by
    rw [Fin.val_last, a_soma_ate_o_fim]
  rw [hlin]
  constructor
  · rintro ⟨h0, hs, hb⟩
    have hsoma : ∀ t : Fin (n + 1),
        z (letraDaSoma j t) = somaAte (fun i => z (letraDaFormula k i)) a t.val := hcad.1 ⟨h0, hs⟩
    exact ⟨hsoma, by rw [← hfim, ← hsoma (Fin.last n), hb]⟩
  · rintro ⟨hsoma, hb⟩
    have hc : z (letraDaSoma j 0) = false ∧ ∀ t : Fin n, z (letraDaSoma j t.succ)
        = (z (letraDaSoma j t.castSucc) != (a t && z (letraDaFormula k t))) := hcad.2 hsoma
    exact ⟨hc.1, hc.2, by rw [hsoma (Fin.last n), hfim, hb]⟩

/-! ## A fórmula com a tabela -/

/-- A fórmula com a tabela: as cláusulas da fórmula, nas mesmas letras, e as cláusulas de cada linha. -/
def comTabela (φ : CNF n) {k : ℕ} (E : Tabela n k) : CNF (n + k * (n + 1)) :=
  renameCNF (letraDaFormula k) φ
    ++ (List.finRange k).flatMap fun j => clausulasDaLinha j (E j).1 (E j).2

/-- O custo da fórmula com a tabela é zero exatamente quando as `n` primeiras letras são um Nome da
    fórmula que serve a tabela e as letras auxiliares são as somas parciais. -/
theorem o_custo_zero_da_formula_com_a_tabela (φ : CNF n) {k : ℕ} (E : Tabela n k)
    (z : Fin (n + k * (n + 1)) → Bool) :
    custoCNF (comTabela φ E) z = 0 ↔
      custoCNF φ (fun i => z (letraDaFormula k i)) = 0
        ∧ serve (fun i => z (letraDaFormula k i)) E
        ∧ ∀ (j : Fin k) (t : Fin (n + 1)),
            z (letraDaSoma j t) = somaAte (fun i => z (letraDaFormula k i)) (E j).1 t.val := by
  have h1 : (∀ C ∈ renameCNF (letraDaFormula k) φ, satisfeita C z = true)
      ↔ custoCNF φ (fun i => z (letraDaFormula k i)) = 0 := by
    rw [custoCNF_zero_sse]
    constructor
    · intro h C hC
      rw [← satisfeita_rename (letraDaFormula k) C (fun i => z (letraDaFormula k i)) z (fun _ => rfl)]
      exact h _ (List.mem_map.2 ⟨C, hC, rfl⟩)
    · intro h C hC
      obtain ⟨D, hD, rfl⟩ := List.mem_map.1 hC
      rw [satisfeita_rename (letraDaFormula k) D (fun i => z (letraDaFormula k i)) z (fun _ => rfl)]
      exact h D hD
  have h2 : (∀ C ∈ (List.finRange k).flatMap (fun j => clausulasDaLinha j (E j).1 (E j).2),
        satisfeita C z = true)
      ↔ ∀ j : Fin k,
          (∀ t : Fin (n + 1),
            z (letraDaSoma j t) = somaAte (fun i => z (letraDaFormula k i)) (E j).1 t.val)
          ∧ paridade (fun i => z (letraDaFormula k i)) (E j).1 = (E j).2 := by
    constructor
    · intro h j
      exact (a_linha_em_clausulas j (E j).1 (E j).2 z).1
        fun C hC => h C (List.mem_flatMap.2 ⟨j, List.mem_finRange j, hC⟩)
    · intro h C hC
      obtain ⟨j, -, hCj⟩ := List.mem_flatMap.1 hC
      exact (a_linha_em_clausulas j (E j).1 (E j).2 z).2 (h j) C hCj
  rw [custoCNF_zero_sse]
  unfold comTabela
  rw [List.forall_mem_append, h1, h2]
  constructor
  · rintro ⟨hφ, hl⟩
    exact ⟨hφ, fun j => (hl j).2, fun j t => (hl j).1 t⟩
  · rintro ⟨hφ, hs, ha⟩
    exact ⟨hφ, fun j => ⟨fun t => ha j t, hs j⟩⟩

/-- A palavra estendida pelas suas somas parciais, linha a linha. -/
def estendida (x : Fin n → Bool) {k : ℕ} (E : Tabela n k) : Fin (n + k * (n + 1)) → Bool :=
  Fin.append x fun r => somaAte x (E (finProdFinEquiv.symm r).1).1 (finProdFinEquiv.symm r).2.val

/-- Nas letras da fórmula a estendida é a palavra. -/
theorem a_estendida_na_letra_da_formula (x : Fin n → Bool) {k : ℕ} (E : Tabela n k) (i : Fin n) :
    estendida x E (letraDaFormula k i) = x i := by
  simp [estendida, letraDaFormula]

/-- Nas letras auxiliares a estendida é a soma parcial. -/
theorem a_estendida_na_letra_da_soma (x : Fin n → Bool) {k : ℕ} (E : Tabela n k) (j : Fin k)
    (t : Fin (n + 1)) : estendida x E (letraDaSoma j t) = somaAte x (E j).1 t.val := by
  simp only [estendida, letraDaSoma, Fin.append_right, Equiv.symm_apply_apply]

/-- ★ Os mesmos Nomes: a fórmula com a tabela tem tantos Nomes quantos Nomes da fórmula servem a
    tabela. -/
theorem a_formula_com_a_tabela_tem_os_mesmos_nomes (φ : CNF n) {k : ℕ} (E : Tabela n k) :
    nomes (comTabela φ E) = ((osNomes φ).filter fun x => serve x E).card := by
  have hrestrita : ∀ x : Fin n → Bool, (fun i => estendida x E (letraDaFormula k i)) = x :=
    fun x => funext fun i => a_estendida_na_letra_da_formula x E i
  rw [← os_nomes_contam]
  refine Finset.card_bij' (fun z _ => fun i => z (letraDaFormula k i)) (fun x _ => estendida x E)
    ?_ ?_ ?_ ?_
  · intro z hz
    have h := (o_custo_zero_da_formula_com_a_tabela φ E z).1 (Finset.mem_filter.mp hz).2
    exact Finset.mem_filter.mpr ⟨Finset.mem_filter.mpr ⟨Finset.mem_univ _, h.1⟩, h.2.1⟩
  · intro x hx
    have hx' := Finset.mem_filter.mp hx
    have hnome : custoCNF φ x = 0 := (Finset.mem_filter.mp hx'.1).2
    refine Finset.mem_filter.mpr ⟨Finset.mem_univ _, ?_⟩
    rw [o_custo_zero_da_formula_com_a_tabela, hrestrita x]
    exact ⟨hnome, hx'.2, fun j t => a_estendida_na_letra_da_soma x E j t⟩
  · intro z hz
    have h := (o_custo_zero_da_formula_com_a_tabela φ E z).1 (Finset.mem_filter.mp hz).2
    show estendida (fun i => z (letraDaFormula k i)) E = z
    funext q
    induction q using Fin.addCases with
    | left i => exact a_estendida_na_letra_da_formula _ E i
    | right r =>
      have hr : letraDaSoma (finProdFinEquiv.symm r).1 (finProdFinEquiv.symm r).2
          = Fin.natAdd n r := by
        simp only [letraDaSoma, Prod.mk.eta, Equiv.apply_symm_apply]
      have hs := h.2.2 (finProdFinEquiv.symm r).1 (finProdFinEquiv.symm r).2
      rw [hr] at hs
      rw [hs]
      simp only [estendida, Fin.append_right]
  · intro x _
    exact hrestrita x

/-- ★ O nome próprio é o posto um: a tabela dá nome próprio à fórmula exatamente quando a fórmula com a
    tabela tem um só Nome. -/
theorem o_nome_proprio_e_o_posto_um_da_formula_com_a_tabela (φ : CNF n) {k : ℕ} (E : Tabela n k) :
    daNomeProprio E (osNomes φ) ↔ nomes (comTabela φ E) = 1 := by
  constructor
  · intro h
    rw [a_formula_com_a_tabela_tem_os_mesmos_nomes]
    exact h
  · intro h
    rw [a_formula_com_a_tabela_tem_os_mesmos_nomes] at h
    exact h

/-! ## O tamanho e a largura -/

/-- Pedaços de comprimento até `c`, juntos, têm comprimento até o número de pedaços vezes `c`. -/
theorem o_comprimento_dos_pedacos {α β : Type} (l : List α) (f : α → List β) (c : ℕ)
    (h : ∀ a ∈ l, (f a).length ≤ c) : (l.flatMap f).length ≤ l.length * c := by
  induction l with
  | nil => simp
  | cons a l ih =>
    have h1 : (f a).length ≤ c := h a (List.mem_cons.mpr (Or.inl rfl))
    have h2 : (l.flatMap f).length ≤ l.length * c :=
      ih fun b hb => h b (List.mem_cons.mpr (Or.inr hb))
    rw [List.flatMap_cons, List.length_append, List.length_cons, add_one_mul]
    omega

/-- O passo tem até quatro cláusulas. -/
theorem o_passo_tem_ate_quatro_clausulas {m : ℕ} (liga : Bool) (u l w : Fin m) :
    (clausulasDoPasso liga u l w).length ≤ 4 := by
  cases liga <;> simp [clausulasDoPasso]

/-- As cláusulas do passo têm até três literais. -/
theorem o_passo_tem_ate_tres_literais {m : ℕ} (liga : Bool) (u l w : Fin m) :
    ∀ C ∈ clausulasDoPasso liga u l w, C.length ≤ 3 := by
  cases liga <;> simp [clausulasDoPasso]

/-- A linha tem até `4n + 2` cláusulas. -/
theorem a_linha_tem_ate_quatro_n_mais_duas_clausulas {k : ℕ} (j : Fin k) (a : Fin n → Bool)
    (b : Bool) : (clausulasDaLinha j a b).length ≤ 4 * n + 2 := by
  have h := o_comprimento_dos_pedacos (List.finRange n)
    (fun t => clausulasDoPasso (a t) (letraDaSoma j t.castSucc) (letraDaFormula k t)
      (letraDaSoma j t.succ)) 4 (fun t _ => o_passo_tem_ate_quatro_clausulas _ _ _ _)
  rw [List.length_finRange] at h
  unfold clausulasDaLinha
  rw [List.length_cons, List.length_append, List.length_singleton]
  omega

/-- A fórmula com a tabela tem até `4n + 2` cláusulas a mais por linha. -/
theorem o_tamanho_da_formula_com_a_tabela (φ : CNF n) {k : ℕ} (E : Tabela n k) :
    (comTabela φ E).length ≤ φ.length + k * (4 * n + 2) := by
  have h := o_comprimento_dos_pedacos (List.finRange k)
    (fun j => clausulasDaLinha j (E j).1 (E j).2) (4 * n + 2)
    (fun j _ => a_linha_tem_ate_quatro_n_mais_duas_clausulas j _ _)
  rw [List.length_finRange] at h
  unfold comTabela
  rw [List.length_append, renameCNF_length]
  omega

/-- A largura três fica: se as cláusulas da fórmula têm até três literais, as da fórmula com a tabela
    também têm. -/
theorem a_largura_tres_fica (φ : CNF n) {k : ℕ} (E : Tabela n k) (h : ∀ C ∈ φ, C.length ≤ 3) :
    ∀ C ∈ comTabela φ E, C.length ≤ 3 := by
  intro C hC
  unfold comTabela at hC
  rcases List.mem_append.1 hC with hC | hC
  · obtain ⟨D, hD, rfl⟩ := List.mem_map.1 hC
    rw [renameClause_length]
    exact h D hD
  · obtain ⟨j, -, hCj⟩ := List.mem_flatMap.1 hC
    unfold clausulasDaLinha at hCj
    rcases List.mem_cons.1 hCj with rfl | hCj
    · simp
    · rcases List.mem_append.1 hCj with hCj | hCj
      · obtain ⟨t, -, hCt⟩ := List.mem_flatMap.1 hCj
        exact o_passo_tem_ate_tres_literais _ _ _ _ C hCt
      · rw [List.mem_singleton.1 hCj]
        simp

/-! ## A placa e o leitor do posto um -/

/-- A largura da placa: `4·(log₂ c + 1)` tabelas bastam para uma família de `c` fórmulas. -/
theorem a_largura_da_placa (c : ℕ) :
    c * 13 ^ (4 * (Nat.log 2 c + 1)) < 16 ^ (4 * (Nat.log 2 c + 1)) := by
  have hc : c < 2 ^ (Nat.log 2 c + 1) := Nat.lt_pow_succ_log_self (by norm_num) c
  have hbase : (13 : ℕ) ^ (4 * (Nat.log 2 c + 1)) * 2 ^ (Nat.log 2 c + 1)
      ≤ 16 ^ (4 * (Nat.log 2 c + 1)) := by
    rw [pow_mul, pow_mul, ← mul_pow]
    exact Nat.pow_le_pow_left (by norm_num) _
  calc c * 13 ^ (4 * (Nat.log 2 c + 1))
      < 2 ^ (Nat.log 2 c + 1) * 13 ^ (4 * (Nat.log 2 c + 1)) :=
        mul_lt_mul_of_pos_right hc (by positivity)
    _ = 13 ^ (4 * (Nat.log 2 c + 1)) * 2 ^ (Nat.log 2 c + 1) := mul_comm _ _
    _ ≤ 16 ^ (4 * (Nat.log 2 c + 1)) := hbase

/-- Com a placa, a fórmula tem Nome exatamente quando alguma fórmula com tabela, de altura até `n + 2`,
    tem posto um. -/
theorem com_a_placa_o_sentido_e_o_posto_um (Φ : Finset (CNF n)) (t : ℕ)
    (ht : Φ.card * 13 ^ t < 16 ^ t) :
    ∃ placa : (k : ℕ) → Fin t → Tabela n k,
      ∀ φ ∈ Φ, (SAT φ ↔ ∃ k ≤ n + 2, ∃ i, nomes (comTabela φ (placa k i)) = 1) := by
  obtain ⟨placa, h⟩ := a_placa_ajustada_serve_toda_formula_da_familia Φ t ht
  refine ⟨placa, fun φ hφ => (h φ hφ).trans ?_⟩
  constructor
  · rintro ⟨k, hk, i, hi⟩
    exact ⟨k, hk, i, (o_nome_proprio_e_o_posto_um_da_formula_com_a_tabela φ (placa k i)).1 hi⟩
  · rintro ⟨k, hk, i, hi⟩
    exact ⟨k, hk, i, (o_nome_proprio_e_o_posto_um_da_formula_com_a_tabela φ (placa k i)).2 hi⟩

/-- O posto um é o estado comprimido e exato: a fórmula tem um só Nome exatamente quando o projetor nos
    Nomes dela é o projetor de uma palavra. -/
theorem o_posto_um_e_o_projetor_de_uma_palavra {m : ℕ} (ψ : CNF m) :
    nomes ψ = 1 ↔ ∃ w : Assignment m, projetor ψ = projetor (palavra w) := by
  constructor
  · intro h
    exact ⟨leitor ψ, (no_nome_proprio_o_projetor_e_o_da_palavra ψ h).1⟩
  · rintro ⟨w, hw⟩
    have htr : (nomes ψ : ℝ) = (nomes (palavra w) : ℝ) := by
      rw [← o_traco_do_projetor, ← o_traco_do_projetor, hw]
    have hnat : nomes ψ = nomes (palavra w) := by exact_mod_cast htr
    rw [hnat, a_palavra_escrita_tem_posto_um]

/-- ★ O estado comprimido e exato existe: com a placa, a fórmula tem Nome exatamente quando, para alguma
    altura até `n + 2` e alguma tabela, o projetor nos Nomes da fórmula com a tabela é o projetor de uma
    palavra. -/
theorem com_a_placa_o_sentido_e_o_projetor_de_uma_palavra (Φ : Finset (CNF n)) (t : ℕ)
    (ht : Φ.card * 13 ^ t < 16 ^ t) :
    ∃ placa : (k : ℕ) → Fin t → Tabela n k,
      ∀ φ ∈ Φ, (SAT φ ↔ ∃ k ≤ n + 2, ∃ i, ∃ w : Assignment (n + k * (n + 1)),
        projetor (comTabela φ (placa k i)) = projetor (palavra w)) := by
  obtain ⟨placa, h⟩ := com_a_placa_o_sentido_e_o_posto_um Φ t ht
  refine ⟨placa, fun φ hφ => (h φ hφ).trans ?_⟩
  constructor
  · rintro ⟨k, hk, i, hi⟩
    exact ⟨k, hk, i, (o_posto_um_e_o_projetor_de_uma_palavra _).1 hi⟩
  · rintro ⟨k, hk, i, hw⟩
    exact ⟨k, hk, i, (o_posto_um_e_o_projetor_de_uma_palavra _).2 hw⟩

/-- Com a placa, o sentido é a paridade do número de Nomes: a fórmula tem Nome exatamente quando alguma
    fórmula com tabela, de altura até `n + 2`, tem um número ímpar de Nomes. -/
theorem com_a_placa_o_sentido_e_a_paridade_dos_nomes (Φ : Finset (CNF n)) (t : ℕ)
    (ht : Φ.card * 13 ^ t < 16 ^ t) :
    ∃ placa : (k : ℕ) → Fin t → Tabela n k,
      ∀ φ ∈ Φ, (SAT φ ↔ ∃ k ≤ n + 2, ∃ i, Odd (nomes (comTabela φ (placa k i)))) := by
  obtain ⟨placa, h⟩ := com_a_placa_o_sentido_e_a_paridade_de_uma_contagem Φ t ht
  refine ⟨placa, fun φ hφ => ?_⟩
  simpa only [a_formula_com_a_tabela_tem_os_mesmos_nomes] using h φ hφ

/-- ★ Um leitor do posto um lê toda fórmula: se `L` devolve um Nome sempre que a fórmula tem um só, então,
    com a placa, cada fórmula da família tem Nome exatamente quando, para alguma altura até `n + 2` e
    alguma tabela, o que `L` lê na fórmula com a tabela tem, nas `n` primeiras letras, custo zero na
    própria fórmula. -/
theorem um_leitor_do_posto_um_le_toda_formula (L : (m : ℕ) → CNF m → Assignment m)
    (hL : ∀ (m : ℕ) (ψ : CNF m), nomes ψ = 1 → custoCNF ψ (L m ψ) = 0)
    (Φ : Finset (CNF n)) (t : ℕ) (ht : Φ.card * 13 ^ t < 16 ^ t) :
    ∃ placa : (k : ℕ) → Fin t → Tabela n k,
      ∀ φ ∈ Φ, (SAT φ ↔ ∃ k ≤ n + 2, ∃ i,
        custoCNF φ (fun l => L _ (comTabela φ (placa k i)) (letraDaFormula k l)) = 0) := by
  obtain ⟨placa, h⟩ := com_a_placa_o_sentido_e_o_posto_um Φ t ht
  refine ⟨placa, fun φ hφ => ⟨fun hsat => ?_, ?_⟩⟩
  · obtain ⟨k, hk, i, hum⟩ := (h φ hφ).1 hsat
    exact ⟨k, hk, i, ((o_custo_zero_da_formula_com_a_tabela φ (placa k i) _).1 (hL _ _ hum)).1⟩
  · rintro ⟨k, -, i, hzero⟩
    exact (sat_e_existir_custo_zero φ).2 ⟨_, hzero⟩

/-- ★ O leitor do posto um lê toda fórmula: com uma placa de `4·(log₂|Φ| + 1)` tabelas por altura, cada
    fórmula da família tem Nome exatamente quando, para alguma altura até `n + 2` e alguma tabela, o que o
    leitor do posto um lê na fórmula com a tabela tem, nas `n` primeiras letras, custo zero na própria
    fórmula. -/
theorem o_leitor_do_posto_um_le_toda_formula (Φ : Finset (CNF n)) :
    ∃ placa : (k : ℕ) → Fin (4 * (Nat.log 2 Φ.card + 1)) → Tabela n k,
      ∀ φ ∈ Φ, (SAT φ ↔ ∃ k ≤ n + 2, ∃ i,
        custoCNF φ (fun l => leitor (comTabela φ (placa k i)) (letraDaFormula k l)) = 0) :=
  um_leitor_do_posto_um_le_toda_formula (fun _ ψ => leitor ψ)
    (fun _ ψ hum => no_posto_um_o_leitor_le_o_nome ψ hum) Φ _ (a_largura_da_placa Φ.card)

/-! ## Basta reconhecer o posto até um -/

/-- Cláusulas a mais não criam Nomes. -/
theorem com_mais_clausulas_ha_menos_nomes {m : ℕ} (φ ψ : CNF m) (h : φ <:+ ψ) :
    nomes ψ ≤ nomes φ := by
  rw [← os_nomes_contam, ← os_nomes_contam]
  refine Finset.card_le_card fun x hx => ?_
  have hψ : custoCNF ψ x = 0 := (Finset.mem_filter.mp hx).2
  refine Finset.mem_filter.mpr ⟨Finset.mem_univ _, ?_⟩
  rw [custoCNF_zero_sse] at hψ ⊢
  exact fun C hC => hψ C (h.subset hC)

/-- ★ Basta reconhecer o posto até um: se `R` distingue zero de um em toda fórmula que tem no máximo um
    Nome, então, com a placa, cada fórmula da família tem Nome exatamente quando, para alguma altura até
    `n + 2` e alguma tabela, a palavra cujas letras são os reconhecimentos da fórmula com a tabela e a
    letra afirmada tem custo zero na própria fórmula. São `n` reconhecimentos por tabela. -/
theorem reconhecer_o_posto_ate_um_basta (R : (m : ℕ) → CNF m → Bool)
    (hR : ∀ (m : ℕ) (ψ : CNF m), nomes ψ ≤ 1 → (R m ψ = true ↔ SAT ψ))
    (Φ : Finset (CNF n)) (t : ℕ) (ht : Φ.card * 13 ^ t < 16 ^ t) :
    ∃ placa : (k : ℕ) → Fin t → Tabela n k,
      ∀ φ ∈ Φ, (SAT φ ↔ ∃ k ≤ n + 2, ∃ i,
        custoCNF φ
          (fun l => R _ ([⟨letraDaFormula k l, true⟩] :: comTabela φ (placa k i))) = 0) := by
  refine um_leitor_do_posto_um_le_toda_formula (fun m ψ => fun j => R m ([⟨j, true⟩] :: ψ)) ?_ Φ t ht
  intro m ψ hum
  have hleitor : (fun j => R m ([⟨j, true⟩] :: ψ)) = leitor ψ := by
    funext j
    have hmenos : nomes ([⟨j, true⟩] :: ψ) ≤ 1 :=
      (com_mais_clausulas_ha_menos_nomes ψ _ (List.suffix_cons _ ψ)).trans hum.le
    exact Bool.eq_iff_iff.2
      (((hR m _ hmenos).trans (ha_nome_sse_nomes _)).trans decide_eq_true_iff.symm)
  rw [hleitor]
  exact no_posto_um_o_leitor_le_o_nome ψ hum

end TGLExt.OLeitorDoNomeProprio
#print axioms TGLExt.OLeitorDoNomeProprio.a_soma_ate_zero
#print axioms TGLExt.OLeitorDoNomeProprio.a_soma_ate_o_fim
#print axioms TGLExt.OLeitorDoNomeProprio.a_soma_ate_o_passo
#print axioms TGLExt.OLeitorDoNomeProprio.a_cadeia_das_somas
#print axioms TGLExt.OLeitorDoNomeProprio.o_passo_em_clausulas
#print axioms TGLExt.OLeitorDoNomeProprio.a_linha_em_clausulas
#print axioms TGLExt.OLeitorDoNomeProprio.o_custo_zero_da_formula_com_a_tabela
#print axioms TGLExt.OLeitorDoNomeProprio.a_estendida_na_letra_da_formula
#print axioms TGLExt.OLeitorDoNomeProprio.a_estendida_na_letra_da_soma
#print axioms TGLExt.OLeitorDoNomeProprio.a_formula_com_a_tabela_tem_os_mesmos_nomes
#print axioms TGLExt.OLeitorDoNomeProprio.o_nome_proprio_e_o_posto_um_da_formula_com_a_tabela
#print axioms TGLExt.OLeitorDoNomeProprio.o_comprimento_dos_pedacos
#print axioms TGLExt.OLeitorDoNomeProprio.o_passo_tem_ate_quatro_clausulas
#print axioms TGLExt.OLeitorDoNomeProprio.o_passo_tem_ate_tres_literais
#print axioms TGLExt.OLeitorDoNomeProprio.a_linha_tem_ate_quatro_n_mais_duas_clausulas
#print axioms TGLExt.OLeitorDoNomeProprio.o_tamanho_da_formula_com_a_tabela
#print axioms TGLExt.OLeitorDoNomeProprio.a_largura_tres_fica
#print axioms TGLExt.OLeitorDoNomeProprio.a_largura_da_placa
#print axioms TGLExt.OLeitorDoNomeProprio.com_a_placa_o_sentido_e_o_posto_um
#print axioms TGLExt.OLeitorDoNomeProprio.o_posto_um_e_o_projetor_de_uma_palavra
#print axioms TGLExt.OLeitorDoNomeProprio.com_a_placa_o_sentido_e_o_projetor_de_uma_palavra
#print axioms TGLExt.OLeitorDoNomeProprio.com_a_placa_o_sentido_e_a_paridade_dos_nomes
#print axioms TGLExt.OLeitorDoNomeProprio.um_leitor_do_posto_um_le_toda_formula
#print axioms TGLExt.OLeitorDoNomeProprio.o_leitor_do_posto_um_le_toda_formula
#print axioms TGLExt.OLeitorDoNomeProprio.com_mais_clausulas_ha_menos_nomes
#print axioms TGLExt.OLeitorDoNomeProprio.reconhecer_o_posto_ate_um_basta
