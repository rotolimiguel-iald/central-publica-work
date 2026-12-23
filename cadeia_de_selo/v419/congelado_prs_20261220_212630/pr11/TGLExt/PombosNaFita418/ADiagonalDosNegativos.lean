import TGLExt.PombosNaFita418.AParedeDaFamilia

/-!
# A diagonal dos negativos (20/12/2026)

A parte negativa de `phpCNF p b` (e portanto a saída da máquina dos negativos,
`negativosComFinal`) percorre **todos** os pares `(u, v)` com o mesmo buraco, inclusive
`u = v`. O par diagonal `[(u, false), (u, false)]` é a cláusula `¬u ∨ ¬u = ¬u`: cada
variável, em conflito só consigo mesma, é devolvida como falsa.

* `a_diagonal_esta_nos_negativos`: para todo `u < p·b`, o par diagonal está nos negativos.
* ★ `php_sem_nome_para_todo_b`: com `p ≥ 1`, a fórmula é sem Nome para **todo** `b`,
  inclusive `b ≥ p` (há buracos de sobra): basta o primeiro bloco e a diagonal.
* `um_pombo_num_buraco`: `phpCNF 1 1` é `[[x₀], [¬x₀, ¬x₀]]`, sem Nome, enquanto
  `sem_a_diagonal_um_pombo_cabe` (`[[x₀]]`) tem Nome.

Leitura franca: a família tipada não é a casa dos pombos de Haken; é refutada já pelas
cláusulas unitárias da diagonal. A parede de resolução (Haken [KNOWN]) vale para a PHP
sem a diagonal (pares `u ≠ v`). O reconhecimento e a parede de `AParedeDaFamilia` não
mudam; `AFronteira` segue [OPEN].
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2
open TGLExt.AFronteiraNaLinguaClassica

/-- Para todo `u < p·b`, o par diagonal `¬u ∨ ¬u` está nos negativos. -/
theorem a_diagonal_esta_nos_negativos (p b u : ℕ) (hu : u < p * b) :
    [(u, false), (u, false)] ∈ negativosPHPSerial p b := by
  rw [negativosPHPSerial_eq]
  simp only [paresNegativosSerial, List.mem_filterMap]
  refine ⟨(u, u), ?_, ?_⟩
  · rw [List.mem_product]
    exact ⟨List.mem_range.mpr hu, List.mem_range.mpr hu⟩
  · simp

/-- O bloco do primeiro pombo está na fórmula. -/
theorem o_primeiro_bloco_esta_na_formula (p b : ℕ) (hp : 1 ≤ p) :
    blocoPHPSerial b 0 ∈ aFormulaNaFita (phpCNF p b) := by
  rw [phpCNF_serial]
  obtain ⟨q, rfl⟩ : ∃ q, p = q + 1 := ⟨p - 1, by omega⟩
  have hpos : positivosPHPSerial (q + 1) b =
      blocoPHPSerial b 0 :: (List.range q).map (fun i => blocoPHPSerial b (b * (i + 1))) := by
    simp [positivosPHPSerial, List.range_succ_eq_map]
  rw [hpos]
  simp

/-- ★ Com pelo menos um pombo, a fórmula é sem Nome para todo número de buracos. -/
theorem php_sem_nome_para_todo_b (p b : ℕ) (hp : 1 ≤ p) :
    decideSAT (aFormulaNaFita (phpCNF p b)) = false := by
  unfold decideSAT
  simp only [decide_eq_false_iff_not]
  rintro ⟨bs, hbs⟩
  unfold verificaNaFita at hbs
  rw [List.all_eq_true] at hbs
  have h0 := hbs _ (o_primeiro_bloco_esta_na_formula p b hp)
  rw [List.any_eq_true] at h0
  obtain ⟨l, hl, hv⟩ := h0
  simp only [blocoPHPSerial, List.mem_map, List.mem_range] at hl
  obtain ⟨j, hj, rfl⟩ := hl
  have hb2 : 1 * b ≤ p * b := Nat.mul_le_mul hp (le_refl b)
  have hu : 0 + j < p * b := by omega
  have hd := hbs [(0 + j, false), (0 + j, false)] (by
    rw [phpCNF_serial]
    exact List.mem_append.mpr (Or.inr (a_diagonal_esta_nos_negativos p b (0 + j) hu)))
  simp at hv hd
  rw [hv] at hd
  simp at hd

/-- Um pombo e um buraco: a fórmula tipada é `[[x₀], [¬x₀, ¬x₀]]`. -/
theorem um_pombo_num_buraco_forma :
    aFormulaNaFita (phpCNF 1 1) = [[(0, true)], [(0, false), (0, false)]] := by
  rw [phpCNF_serial, negativosPHPSerial_eq]
  rfl

/-- …e ela é sem Nome, embora um pombo caiba num buraco. -/
theorem um_pombo_num_buraco : decideSAT (aFormulaNaFita (phpCNF 1 1)) = false :=
  php_sem_nome_para_todo_b 1 1 le_rfl

/-- Sem a diagonal, `[[x₀]]` tem Nome. -/
theorem sem_a_diagonal_um_pombo_cabe : decideSAT [[(0, true)]] = true := by
  unfold decideSAT
  simp only [decide_eq_true_eq]
  exact ⟨[true], rfl⟩

end Fronteira418

#print axioms Fronteira418.a_diagonal_esta_nos_negativos
#print axioms Fronteira418.o_primeiro_bloco_esta_na_formula
#print axioms Fronteira418.php_sem_nome_para_todo_b
#print axioms Fronteira418.um_pombo_num_buraco_forma
#print axioms Fronteira418.um_pombo_num_buraco
#print axioms Fronteira418.sem_a_diagonal_um_pombo_cabe
