import TGLExt.ONomeProprioEAPlacaAjustada
import TGLExt.BootstrapVariableRenaming
import TGLExt.OPrecoDoReconhecimento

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
literais. A placa existe por contagem, e o teorema não dá a máquina que a constrói; ela é uma por tamanho e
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
