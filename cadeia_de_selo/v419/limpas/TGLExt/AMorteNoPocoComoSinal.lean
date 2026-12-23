import Mathlib
import TGLExt.OBootstrapDoBrilho
import TGLExt.OPesoEOGradienteNegativo

/-!
# A morte no poço, para que se torne sinal

Leitura [ONTO]: «a realização é a morte no poço para que se torne sinal».

`morte i φ`: a letra `i` morre; ficam as cláusulas sem ela e entram as setas (resolventes) entre as que só a
afirmam e as que só a negam (as que a têm nas duas faces valem sempre e saem). Tem a forma da morte de `OPesoEOGradienteNegativo.morre`, aqui em `CNF n`, sem ser a mesma: aqui a cláusula com as duas faces da letra sai; lá ela entra nas setas, e o resolvente tira os repetidos. Nenhum termo liga as duas.

**Derivado.**

1. ★ `a_morte_guarda_o_nome` e ★ `a_letra_morta_se_reergue`: a morte guarda o Nome nos dois sentidos (a
   recíproca que faltava: de uma palavra que passa depois da morte, reerguendo a letra, sai uma que passa
   antes). `a_morte_e_fiel`: há Nome antes se e só se há depois.
2. `a_morte_apaga_a_letra`, `a_morte_nao_traz_letra`, `depois_de_todas_as_mortes_nao_resta_letra`: depois de
   `n` mortes (uma por letra) toda cláusula que resta está vazia.
3. ★ `o_veredito_da_ultima_morte`: há Nome se e só se, depois das `n` mortes, não resta cláusula. A morte
   letra a letra realiza o bit do bootstrap (`OBootstrapDoBrilho`) em `n` mortes.

4. ★ `a_morte_e_a_projecao` e ★ `o_custo_morto_zera_onde_zera_o_minimo`: uma palavra passa depois da morte se e só se alguma das duas faces da letra passa antes, e o custo morto em `x` é zero se e só se o mínimo do custo sobre as duas faces da letra é zero (os valores podem diferir: só os zeros coincidem). Ler essa eliminação pelo mínimo como a operação da transformada de Legendre–Fenchel e do dual de Lagrange, aqui na versão booleana, é leitura [ONTO]; o conjugado de Legendre–Fenchel do custo da letra nas duas faces, e a sua ligação ao custo morto, estão em `APrimitivaNaFita` (`legendreDaLetra`, `a_morte_zera_onde_zera_o_legendre_em_zero`).

**Onde custa.** ★ `o_tamanho_da_morte`: o número de cláusulas depois de uma morte é o das que não têm a letra
mais o PRODUTO das que só a afirmam pelas que só a negam. O relógio conta `n` mortes; o preço de cada morte é
o tamanho que ela herda, e o produto pode compor-se de morte em morte. `toda_morte_pode_subir_o_peso` (selado): como tipado, o enunciado vale também sem nenhuma morte (`m = 0`); o exemplo com Nome em que as 12 mortes `morre` sobem o peso é `sem_descida_tem_nome`, com `em_sem_descida_toda_morte_sobe_o_peso`, no módulo `Escolha418.Relay` (selados). Cota polinomial do tamanho ao longo das `n`
mortes não está provada; para a casa dos pombos de Haken, sem a diagonal (`n + 1` pombos em `n` buracos), ela é falsa [KNOWN, fora do kernel: Haken 1985, Davis–Putnam exponencial]. Realizar o bit na fita com relógio polinomial é `AFronteira`, que segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.AMorteNoPocoComoSinal

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Cube418

variable {n : ℕ}

/-- A cláusula afirma a letra. -/
def afirma (i : Fin n) (C : Clausula n) : Bool := C.any fun l => l.var == i && l.pos
/-- A cláusula nega a letra. -/
def nega (i : Fin n) (C : Clausula n) : Bool := C.any fun l => l.var == i && !l.pos
/-- Tira a letra da cláusula. -/
def tira (i : Fin n) (C : Clausula n) : Clausula n := C.filter fun l => l.var != i

/-- A morte da letra `i`. -/
def morte (i : Fin n) (φ : CNF n) : CNF n :=
  φ.filter (fun C => !afirma i C && !nega i C) ++
    (φ.filter fun C => afirma i C && !nega i C).flatMap fun C =>
      (φ.filter fun D => nega i D && !afirma i D).map fun D => tira i C ++ tira i D

theorem sat_iff (C : Clausula n) (x : Assignment n) :
    satisfeita C x = true ↔ ∃ l ∈ C, x l.var = l.pos := by
  simp [satisfeita, Literal.vale, List.any_eq_true]

theorem afirma_de (i : Fin n) (C : Clausula n) (l : Literal n) (hl : l ∈ C) (hv : l.var = i)
    (hp : l.pos = true) : afirma i C = true :=
  List.any_eq_true.mpr ⟨l, hl, by simp [hv, hp]⟩

theorem nega_de (i : Fin n) (C : Clausula n) (l : Literal n) (hl : l ∈ C) (hv : l.var = i)
    (hp : l.pos = false) : nega i C = true :=
  List.any_eq_true.mpr ⟨l, hl, by simp [hv, hp]⟩

/-- Numa cláusula sem a letra, nenhum literal é dela. -/
theorem sem_a_letra (i : Fin n) (C : Clausula n) (ha : afirma i C = false) (hn : nega i C = false) :
    ∀ l ∈ C, l.var ≠ i := by
  intro l hl hv
  cases hp : l.pos
  · rw [nega_de i C l hl hv hp] at hn; exact Bool.noConfusion hn
  · rw [afirma_de i C l hl hv hp] at ha; exact Bool.noConfusion ha

theorem tira_sem_a_letra (i : Fin n) (C : Clausula n) : ∀ l ∈ tira i C, l.var ≠ i := by
  intro l hl
  have := (List.mem_filter.mp hl).2
  simpa using this

theorem tira_contida (i : Fin n) (C : Clausula n) : ∀ l ∈ tira i C, l ∈ C :=
  fun l hl => (List.mem_filter.mp hl).1

/-- Onde a letra não está, mudar a letra não muda nada. -/
theorem transfere (i : Fin n) (K : Clausula n) (hK : ∀ l ∈ K, l.var ≠ i) (x : Assignment n) (b : Bool)
    (h : satisfeita K x = true) : satisfeita K (Function.update x i b) = true := by
  obtain ⟨l, hl, hx⟩ := (sat_iff K x).mp h
  exact (sat_iff K _).mpr ⟨l, hl, by rw [Function.update_of_ne (hK l hl)]; exact hx⟩

theorem da_parte (K C : Clausula n) (hKC : ∀ l ∈ K, l ∈ C) (y : Assignment n)
    (h : satisfeita K y = true) : satisfeita C y = true := by
  obtain ⟨l, hl, hy⟩ := (sat_iff K y).mp h
  exact (sat_iff C y).mpr ⟨l, hKC l hl, hy⟩

/-- ★ **A MORTE GUARDA O NOME.** -/
theorem a_morte_guarda_o_nome (i : Fin n) (φ : CNF n) (x : Assignment n)
    (h : ∀ C ∈ φ, satisfeita C x = true) : ∀ E ∈ morte i φ, satisfeita E x = true := by
  intro E hE
  rcases List.mem_append.mp hE with h1 | h1
  · exact h E (List.mem_filter.mp h1).1
  · obtain ⟨C, hC, h2⟩ := List.mem_flatMap.mp h1
    obtain ⟨D, hD, rfl⟩ := List.mem_map.mp h2
    have hC' := List.mem_filter.mp hC
    have hD' := List.mem_filter.mp hD
    simp only [Bool.and_eq_true, Bool.not_eq_eq_eq_not, Bool.not_true] at hC' hD'
    obtain ⟨l, hl, hlx⟩ := (sat_iff C x).mp (h C hC'.1)
    obtain ⟨l', hl', hlx'⟩ := (sat_iff D x).mp (h D hD'.1)
    rw [sat_iff]
    by_cases hv : l.var = i
    · by_cases hv' : l'.var = i
      · exfalso
        cases hp : l.pos
        · have := nega_de i C l hl hv hp
          rw [hC'.2.2] at this; exact Bool.noConfusion this
        · cases hp' : l'.pos
          · rw [hv] at hlx; rw [hv'] at hlx'; rw [hp] at hlx; rw [hp'] at hlx'
            rw [hlx] at hlx'; exact Bool.noConfusion hlx'
          · have := afirma_de i D l' hl' hv' hp'
            rw [hD'.2.2] at this; exact Bool.noConfusion this
      · exact ⟨l', List.mem_append_right _ (List.mem_filter.mpr ⟨hl', by simpa using hv'⟩), hlx'⟩
    · exact ⟨l, List.mem_append_left _ (List.mem_filter.mpr ⟨hl, by simpa using hv⟩), hlx⟩

/-- ★ **A LETRA MORTA SE REERGUE.** -/
theorem a_letra_morta_se_reergue (i : Fin n) (φ : CNF n) (x : Assignment n)
    (h : ∀ E ∈ morte i φ, satisfeita E x = true) :
    ∃ b : Bool, ∀ C ∈ φ, satisfeita C (Function.update x i b) = true := by
  have fora : ∀ C ∈ φ, afirma i C = false → nega i C = false → ∀ b : Bool,
      satisfeita C (Function.update x i b) = true := by
    intro C hC ha hn b
    refine transfere i C (sem_a_letra i C ha hn) x b (h C (List.mem_append_left _ ?_))
    exact List.mem_filter.mpr ⟨hC, by simp [ha, hn]⟩
  have pela_letra : ∀ C ∈ φ, ∀ b : Bool,
      (b = true → afirma i C = true → satisfeita C (Function.update x i b) = true) ∧
      (b = false → nega i C = true → satisfeita C (Function.update x i b) = true) := by
    intro C _ b
    constructor
    · intro hb ha
      obtain ⟨l, hl, hv⟩ := List.any_eq_true.mp ha
      simp only [Bool.and_eq_true, beq_iff_eq] at hv
      exact (sat_iff C _).mpr ⟨l, hl, by rw [hv.1, Function.update_self, hb, hv.2]⟩
    · intro hb hn
      obtain ⟨l, hl, hv⟩ := List.any_eq_true.mp hn
      simp only [Bool.and_eq_true, beq_iff_eq, Bool.not_eq_eq_eq_not, Bool.not_true] at hv
      exact (sat_iff C _).mpr ⟨l, hl, by rw [hv.1, Function.update_self, hb, hv.2]⟩
  by_cases hall : ∀ D ∈ φ, nega i D = true → afirma i D = false → satisfeita (tira i D) x = true
  · refine ⟨true, fun C hC => ?_⟩
    cases ha : afirma i C
    · cases hn : nega i C
      · exact fora C hC ha hn true
      · exact da_parte _ C (tira_contida i C) _
          (transfere i _ (tira_sem_a_letra i C) x true (hall C hC hn ha))
    · exact (pela_letra C hC true).1 rfl ha
  · push_neg at hall
    obtain ⟨D, hD, hDn, hDa, hDx⟩ := hall
    have hDx' : satisfeita (tira i D) x = false := by simpa using hDx
    refine ⟨false, fun C hC => ?_⟩
    cases hn : nega i C
    · cases ha : afirma i C
      · exact fora C hC ha hn false
      · have hE : tira i C ++ tira i D ∈ morte i φ := by
          refine List.mem_append_right _ (List.mem_flatMap.mpr ⟨C, ?_, List.mem_map.mpr ⟨D, ?_, rfl⟩⟩)
          · exact List.mem_filter.mpr ⟨hC, by simp [ha, hn]⟩
          · exact List.mem_filter.mpr ⟨hD, by simp [hDn, hDa]⟩
        have hs := h _ hE
        have hc : satisfeita (tira i C) x = true := by
          unfold satisfeita at hs hDx' ⊢
          rw [List.any_append, hDx', Bool.or_false] at hs
          exact hs
        exact da_parte _ C (tira_contida i C) _ (transfere i _ (tira_sem_a_letra i C) x false hc)
    · exact (pela_letra C hC false).2 rfl hn

/-- A morte é fiel: há Nome antes se e só se há depois. -/
theorem a_morte_e_fiel (i : Fin n) (φ : CNF n) : SAT φ ↔ SAT (morte i φ) := by
  constructor
  · rintro ⟨x, hx⟩
    exact ⟨x, a_morte_guarda_o_nome i φ x hx⟩
  · rintro ⟨x, hx⟩
    obtain ⟨b, hb⟩ := a_letra_morta_se_reergue i φ x hx
    exact ⟨_, hb⟩

/-- As mortes, uma por letra da lista. -/
def mortes : List (Fin n) → CNF n → CNF n
  | [], φ => φ
  | i :: l, φ => mortes l (morte i φ)

theorem as_mortes_sao_fieis : ∀ (l : List (Fin n)) (φ : CNF n), SAT φ ↔ SAT (mortes l φ)
  | [], _ => Iff.rfl
  | i :: l, φ => (a_morte_e_fiel i φ).trans (as_mortes_sao_fieis l (morte i φ))

theorem a_morte_apaga_a_letra (i : Fin n) (φ : CNF n) : ∀ E ∈ morte i φ, ∀ l ∈ E, l.var ≠ i := by
  intro E hE
  rcases List.mem_append.mp hE with h1 | h1
  · have h1' := (List.mem_filter.mp h1).2
    simp only [Bool.and_eq_true, Bool.not_eq_eq_eq_not, Bool.not_true] at h1'
    exact sem_a_letra i E h1'.1 h1'.2
  · obtain ⟨C, _, h2⟩ := List.mem_flatMap.mp h1
    obtain ⟨D, _, rfl⟩ := List.mem_map.mp h2
    intro l hl
    rcases List.mem_append.mp hl with h3 | h3
    · exact tira_sem_a_letra i C l h3
    · exact tira_sem_a_letra i D l h3

theorem a_morte_nao_traz_letra (i : Fin n) (φ : CNF n) (S : List (Fin n))
    (h : ∀ E ∈ φ, ∀ l ∈ E, l.var ∉ S) : ∀ E ∈ morte i φ, ∀ l ∈ E, l.var ∉ S := by
  intro E hE
  rcases List.mem_append.mp hE with h1 | h1
  · exact h E (List.mem_filter.mp h1).1
  · obtain ⟨C, hC, h2⟩ := List.mem_flatMap.mp h1
    obtain ⟨D, hD, rfl⟩ := List.mem_map.mp h2
    intro l hl
    rcases List.mem_append.mp hl with h3 | h3
    · exact h C (List.mem_filter.mp hC).1 l (tira_contida i C l h3)
    · exact h D (List.mem_filter.mp hD).1 l (tira_contida i D l h3)

theorem as_mortes_apagam : ∀ (l : List (Fin n)) (φ : CNF n) (S : List (Fin n)),
    (∀ E ∈ φ, ∀ a ∈ E, a.var ∉ S) → ∀ E ∈ mortes l φ, ∀ a ∈ E, a.var ∉ S ++ l
  | [], φ, S, h => by simpa [mortes] using h
  | i :: l, φ, S, h => by
      have h' : ∀ E ∈ morte i φ, ∀ a ∈ E, a.var ∉ S ++ [i] := by
        intro E hE a ha hm
        rcases List.mem_append.mp hm with h1 | h1
        · exact a_morte_nao_traz_letra i φ S h E hE a ha h1
        · exact a_morte_apaga_a_letra i φ E hE a ha (List.mem_singleton.mp h1)
      have := as_mortes_apagam l (morte i φ) (S ++ [i]) h'
      simpa [mortes, List.append_assoc] using this

theorem depois_de_todas_as_mortes_nao_resta_letra (φ : CNF n) :
    ∀ E ∈ mortes (List.finRange n) φ, E = [] := by
  intro E hE
  have h := as_mortes_apagam (List.finRange n) φ [] (fun _ _ _ _ h => by simp at h) E hE
  apply List.eq_nil_iff_forall_not_mem.mpr
  intro a ha
  exact h a ha (by simp)

/-- ★ **A MORTE É A PROJEÇÃO POR EXTREMO NA LETRA.** Uma palavra passa depois da morte se e só se alguma das
duas faces da letra passa antes. -/
theorem a_morte_e_a_projecao (i : Fin n) (φ : CNF n) (x : Assignment n) :
    (∀ E ∈ morte i φ, satisfeita E x = true) ↔
      ∃ b : Bool, ∀ C ∈ φ, satisfeita C (Function.update x i b) = true := by
  constructor
  · exact a_letra_morta_se_reergue i φ x
  · rintro ⟨b, hb⟩ E hE
    have t := transfere i E (a_morte_apaga_a_letra i φ E hE) _ (x i) (a_morte_guarda_o_nome i φ _ hb E hE)
    rwa [Function.update_idem, Function.update_eq_self] at t

/-- ★ **O CUSTO MORTO ZERA ONDE ZERA O MÍNIMO NA LETRA**: o custo depois da morte é zero se e só se o
mínimo do custo nas duas faces da letra é zero (os valores podem diferir: só os zeros coincidem; a eliminação da variável por mínimo; lê-la como a transformada
de Legendre–Fenchel e o dual de Lagrange, aqui na versão booleana, é leitura [ONTO]). -/
theorem o_custo_morto_zera_onde_zera_o_minimo (i : Fin n) (φ : CNF n) (x : Assignment n) :
    custoCNF (morte i φ) x = 0 ↔
      min (custoCNF φ (Function.update x i true)) (custoCNF φ (Function.update x i false)) = 0 := by
  rw [custoCNF_zero_sse, a_morte_e_a_projecao, Nat.min_eq_zero_iff, custoCNF_zero_sse,
    custoCNF_zero_sse, Bool.exists_bool]
  exact or_comm

/-- ★ **O VEREDITO DA ÚLTIMA MORTE.** -/
theorem o_veredito_da_ultima_morte (φ : CNF n) : SAT φ ↔ mortes (List.finRange n) φ = [] := by
  rw [as_mortes_sao_fieis (List.finRange n) φ]
  constructor
  · rintro ⟨x, hx⟩
    apply List.eq_nil_iff_forall_not_mem.mpr
    intro E hE
    have e := depois_de_todas_as_mortes_nao_resta_letra φ E hE
    have s := hx E hE
    rw [e] at s
    simp [satisfeita] at s
  · intro h
    exact ⟨fun _ => true, by rw [h]; simp⟩

/-- A morte realiza o bit do bootstrap. -/
theorem a_morte_realiza_o_bit (φ : CNF n) :
    OBootstrapDoBrilho.ilumina φ = decide (mortes (List.finRange n) φ = []) := by
  rw [Bool.eq_iff_iff, OBootstrapDoBrilho.ilumina_e_o_nome, decide_eq_true_eq]
  exact o_veredito_da_ultima_morte φ

/-- ★ **O TAMANHO DA MORTE.** -/
theorem o_tamanho_da_morte (i : Fin n) (φ : CNF n) :
    (morte i φ).length =
      (φ.filter fun C => !afirma i C && !nega i C).length +
        (φ.filter fun C => afirma i C && !nega i C).length *
          (φ.filter fun D => nega i D && !afirma i D).length := by
  simp [morte, List.length_flatMap, List.map_const', List.sum_replicate]

/-- Como tipado, o enunciado vale também sem nenhuma morte (`m = 0`); o exemplo com Nome em que as 12 mortes `morre` sobem o peso é `sem_descida_tem_nome`, com `em_sem_descida_toda_morte_sobe_o_peso`, no módulo `Escolha418.Relay` (selados). -/
theorem toda_morte_pode_subir_o_peso :
    ¬ ∀ (m : ℕ) (f : List (List (ℕ × Bool))),
      (∀ i, i < m → OPesoEOGradienteNegativo.peso f < OPesoEOGradienteNegativo.peso
        (OPesoEOGradienteNegativo.morre i f)) →
      ¬ TGLExt.AFronteiraNaLinguaClassica.satisfazivel f :=
  OPesoEOGradienteNegativo.ha_nome_onde_toda_morte_sobe_o_peso

end TGLExt.AMorteNoPocoComoSinal

