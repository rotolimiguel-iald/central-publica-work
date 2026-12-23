import TGLExt.PombosNaFita418.Fechamento

/-!
# A parede da família: o que o reconhecimento na fita fecha, e o que não fecha (19/12/2026)

A cadeia dos pombos fecha a cota de uma maneira: um reconhecedor `R` na fita, polinomial,
que só diz `true` em fórmula sem Nome (`ReconhecedorSeguro`). A família PHP é o primeiro
exemplo (`reconhecePHP_naFita`). Aqui, em teorema geral, até onde essa maneira vai:

* ★ `a_parede_das_familias`: existe um reconhecedor na fita, seguro e **completo** (diz
  `true` em toda fórmula sem Nome) se e somente se vale `AFronteira`. Cobrir por
  reconhecimento todas as fórmulas sem Nome é a própria fronteira, nem mais nem menos.
* `o_reconhecedor_PHP_e_seguro`: o PHP está na fita e é seguro.
* Parede do PHP: `a_escrita_exata_nao_e_fechada_por_permutacao` (para todo `b < p` com
  `b ≥ 1`, trocar a ordem dos dois grupos de cláusulas dá uma fórmula sem Nome, permutação
  da PHP, que o reconhecedor não vê) e `o_reconhecedor_PHP_nao_e_completo`.

Leitura franca: o reconhecimento pela escrita exata não generaliza sozinho; o passo
seguinte por esta via é reconhecer famílias maiores (por exemplo, a PHP a menos de ordem
e de nomes), e qualquer família que cubra todas as fórmulas sem Nome é `AFronteira`
[OPEN].
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2
open TGLExt.AFronteiraNaLinguaClassica

/-! ## A regra geral -/

/-- Um reconhecedor seguro: só diz `true` em fórmula sem Nome. -/
def ReconhecedorSeguro (R : List (List (ℕ × Bool)) → Bool) : Prop :=
  ∀ f, R f = true → decideSAT f = false

/-- Um reconhecedor completo: diz `true` em toda fórmula sem Nome. -/
def ReconhecedorCompleto (R : List (List (ℕ × Bool)) → Bool) : Prop :=
  ∀ f, decideSAT f = false → R f = true

/-- O reconhecedor está na fita, no contrato polinomial do Mathlib. -/
def ReconhecedorNaFita (R : List (List (ℕ × Bool)) → Bool) : Prop :=
  Nonempty (Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida R)

/-- Seguro e completo é exatamente o complemento do bit. -/
theorem seguro_e_completo_e_o_complemento {R : List (List (ℕ × Bool)) → Bool}
    (hs : ReconhecedorSeguro R) (hc : ReconhecedorCompleto R) :
    ∀ f, R f = !decideSAT f := by
  intro f
  cases hD : decideSAT f
  · exact hc f hD
  · cases hR : R f
    · rfl
    · exact absurd ((hs f hR).symm.trans hD) (by decide)

/-- ★ A parede das famílias: um reconhecedor na fita, seguro e completo, existe se e
somente se vale `AFronteira`. -/
theorem a_parede_das_familias :
    (∃ R, ReconhecedorNaFita R ∧ ReconhecedorSeguro R ∧ ReconhecedorCompleto R) ↔
      AFronteira := by
  constructor
  · rintro ⟨R, ⟨M⟩, hs, hc⟩
    have hR := seguro_e_completo_e_o_complemento hs hc
    have hfun : ∀ f, (Bool.not ∘ R) f = decideSAT f := by
      intro f
      simp [Function.comp_def, hR f]
    let M' : Turing.TM2ComputableInPolyTime codificaSoFormula Turing.TM2Comp.boolEncoding R :=
      { tm := M.tm
        inputAlphabet := M.inputAlphabet
        outputAlphabet := M.outputAlphabet
        time := M.time
        outputsFun := M.outputsFun }
    let N := Classical.choice (Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch M'
      Turing.TM2Comp.notComputableInPolyTime)
    exact ⟨{ tm := N.tm
             inputAlphabet := N.inputAlphabet
             outputAlphabet := N.outputAlphabet
             time := N.time
             outputsFun := fun f => by
               have h := N.outputsFun f
               rw [hfun f] at h
               exact h }⟩
  · rintro ⟨M⟩
    let M' : Turing.TM2ComputableInPolyTime codificaSoFormula Turing.TM2Comp.boolEncoding
        decideSAT :=
      { tm := M.tm
        inputAlphabet := M.inputAlphabet
        outputAlphabet := M.outputAlphabet
        time := M.time
        outputsFun := M.outputsFun }
    let N := Classical.choice (Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch M'
      Turing.TM2Comp.notComputableInPolyTime)
    let K : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida
        (Bool.not ∘ decideSAT) :=
      { tm := N.tm
        inputAlphabet := N.inputAlphabet
        outputAlphabet := N.outputAlphabet
        time := N.time
        outputsFun := N.outputsFun }
    refine ⟨Bool.not ∘ decideSAT, ⟨K⟩, ?_, ?_⟩
    · intro f h
      simpa [Function.comp_def] using h
    · intro f h
      simp [Function.comp_def, h]

/-- O reconhecedor PHP está na fita e é seguro. -/
theorem o_reconhecedor_PHP_e_seguro :
    ReconhecedorNaFita reconhecePHP ∧ ReconhecedorSeguro reconhecePHP :=
  ⟨⟨reconhecePHP_naFita⟩, decideSAT_de_reconhecePHP⟩

/-! ## A parede do PHP: a escrita exata não é fechada por permutação -/

/-- A verificação não depende da ordem das cláusulas. -/
theorem verifica_perm {g h : List (List (ℕ × Bool))} (hp : g.Perm h) (bs : List Bool) :
    verificaNaFita g bs = verificaNaFita h bs := by
  unfold verificaNaFita
  apply Bool.eq_iff_iff.mpr
  rw [List.all_eq_true, List.all_eq_true]
  constructor
  · intro H C hC
    exact H C (hp.mem_iff.mpr hC)
  · intro H C hC
    exact H C (hp.mem_iff.mp hC)

/-- O bit não depende da ordem das cláusulas. -/
theorem decideSAT_perm {g h : List (List (ℕ × Bool))} (hp : g.Perm h) :
    decideSAT g = decideSAT h := by
  unfold decideSAT
  apply decide_eq_decide.mpr
  unfold satisfazivel
  constructor
  · rintro ⟨bs, hb⟩
    exact ⟨bs, (verifica_perm hp bs).symm.trans hb⟩
  · rintro ⟨bs, hb⟩
    exact ⟨bs, (verifica_perm hp bs).trans hb⟩

/-- A PHP com os dois grupos de cláusulas trocados: negativos primeiro. -/
def phpTrocada (p b : ℕ) : List (List (ℕ × Bool)) :=
  negativosPHPSerial p b ++ positivosPHPSerial p b

theorem phpTrocada_perm (p b : ℕ) : (phpTrocada p b).Perm (aFormulaNaFita (phpCNF p b)) := by
  rw [phpTrocada, phpCNF_serial]
  exact List.perm_append_comm

theorem phpTrocada_sem_nome (p b : ℕ) (h : b < p) : decideSAT (phpTrocada p b) = false := by
  rw [decideSAT_perm (phpTrocada_perm p b)]
  exact decideSAT_php p b h

/-- Com um pombo e um buraco, há o par negativo da variável zero. -/
theorem par_zero_nos_negativos (p b : ℕ) (hp : 1 ≤ p) (hb : 1 ≤ b) :
    [((0 : ℕ), false), ((0 : ℕ), false)] ∈ negativosPHPSerial p b := by
  rw [negativosPHPSerial_eq]
  simp only [paresNegativosSerial, List.mem_filterMap]
  refine ⟨(0, 0), ?_, ?_⟩
  · rw [List.mem_product]
    have h0 : 0 < p * b := Nat.mul_pos (by omega) (by omega)
    exact ⟨List.mem_range.mpr h0, List.mem_range.mpr h0⟩
  · simp

/-- O reconhecedor não vê a PHP com os grupos trocados. -/
theorem phpTrocada_escapa (p b : ℕ) (hbp : b < p) (hb : 1 ≤ b) :
    reconhecePHP (phpTrocada p b) = false := by
  cases hr : reconhecePHP (phpTrocada p b) with
  | false => rfl
  | true =>
    exfalso
    obtain ⟨p', b', hb', he⟩ := dados_de_reconhecePHP _ hr
    obtain ⟨q, rfl⟩ : ∃ q, p' = q + 1 := ⟨p' - 1, by omega⟩
    have hmem := par_zero_nos_negativos p b (by omega) hb
    have hpos : positivosPHPSerial (q + 1) b' =
        blocoPHPSerial b' 0 :: (List.range q).map (fun i => blocoPHPSerial b' (b' * (i + 1))) := by
      simp [positivosPHPSerial, List.range_succ_eq_map]
    rw [phpCNF_serial, hpos] at he
    unfold phpTrocada at he
    cases hN : negativosPHPSerial p b with
    | nil =>
      rw [hN] at hmem
      simp at hmem
    | cons C rest =>
      rw [hN] at he
      simp only [List.cons_append, List.cons.injEq] at he
      have hC : C ∈ negativosPHPSerial p b := by
        rw [hN]
        simp
      have h1 := buscaComecaNeg_negativo p b C hC
      rw [← he.1, buscaComecaNeg_bloco] at h1
      exact absurd h1 (by decide)

/-- Parede: para todo `b < p` com `b ≥ 1` há uma permutação das cláusulas da PHP, sem Nome,
que o reconhecedor pela escrita exata não vê. -/
theorem a_escrita_exata_nao_e_fechada_por_permutacao (p b : ℕ) (hbp : b < p) (hb : 1 ≤ b) :
    ∃ g : List (List (ℕ × Bool)), g.Perm (aFormulaNaFita (phpCNF p b)) ∧
      decideSAT g = false ∧ reconhecePHP g = false :=
  ⟨phpTrocada p b, phpTrocada_perm p b, phpTrocada_sem_nome p b hbp,
    phpTrocada_escapa p b hbp hb⟩

/-- Parede: o reconhecedor PHP não é completo. -/
theorem o_reconhecedor_PHP_nao_e_completo : ¬ ReconhecedorCompleto reconhecePHP := by
  intro hc
  have h := hc (phpTrocada 2 1) (phpTrocada_sem_nome 2 1 (by decide))
  rw [phpTrocada_escapa 2 1 (by decide) le_rfl] at h
  exact absurd h (by decide)

end Fronteira418

#print axioms Fronteira418.seguro_e_completo_e_o_complemento
#print axioms Fronteira418.a_parede_das_familias
#print axioms Fronteira418.o_reconhecedor_PHP_e_seguro
#print axioms Fronteira418.verifica_perm
#print axioms Fronteira418.decideSAT_perm
#print axioms Fronteira418.phpTrocada_perm
#print axioms Fronteira418.phpTrocada_sem_nome
#print axioms Fronteira418.par_zero_nos_negativos
#print axioms Fronteira418.phpTrocada_escapa
#print axioms Fronteira418.a_escrita_exata_nao_e_fechada_por_permutacao
#print axioms Fronteira418.o_reconhecedor_PHP_nao_e_completo
