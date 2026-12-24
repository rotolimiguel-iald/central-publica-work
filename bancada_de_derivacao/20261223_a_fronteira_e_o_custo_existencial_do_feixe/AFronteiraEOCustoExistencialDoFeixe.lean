import TGLExt.Fronteira418.APonteDaLegendreEORelogioDoPiso
import TGLExt.AContagemEACarga
import TGLExt.OCustoGeometricoDoZeroAbsoluto
import TGLExt.OResumoEPsiBit
import TGLExt.ODecisorExaustivo
import TGLExt.OQueSeparaDaFronteira
import TGLExt.JonesCountDigit
import TGLExt.IntegralJonesSweep
import TGLExt.ATetelestaiNaTM2

set_option autoImplicit false

/-!
# A fronteira é o custo existencial do feixe referencial do Nome

Leitura usada aqui [ONTO]: o **feixe referencial do Nome** é o feixe lido num ato que tem o referencial (a
leitura “o feixe passa de um” distingue, em toda fórmula, o zero modular, onde há Nome, do zero absoluto,
onde não há); a **leitura existencial** é esse bit; a **leitura de identidade** é a parte inteira do feixe;
o **custo existencial** é o que a leitura existencial custa: em atos, a carga das `n` letras (`n·ln 2`, o
logaritmo do número de palavras sobre as quais o “existe” corre), paga em quanta de `−ln(1 − betatgl)`; na
fita, o relógio da máquina que recebe só a fórmula.

O que este módulo prova, para todo acoplamento `c : TGLCoupling`:

**Em atos.**

1. `o_feixe_e_a_soma_lida`: o feixe de passo `r` no ato `k` é a soma lida `Z(s)` no tempo
   `s = k·(−ln r)`. ★★ `o_referencial_e_a_carga_paga`: o ato `k` tem o referencial se e só se a carga das
   `n` letras é menor que `k·(−ln r)`; é o critério de `AContagemEACarga.a_contagem_e_a_carga_para_formulas`
   escrito no feixe.
2. ★★ `o_ato_da_fronteira_e_a_carga_existencial`: o ato da fronteira é a carga em quanta do passo: com
   `a = −ln(1 − betatgl)`, vale `(ato − 1)·a ≤ n·ln 2 < ato·a`.

**Na fita.**

3. ★ `a_leitura_existencial_e_a_resposta`: a leitura existencial do feixe referencial é, em toda fórmula
   crua, a resposta que a fronteira pede (`decideSAT`).
4. ★★ `o_feixe_referencial_existe_na_fita`: a leitura existencial do feixe referencial EXISTE na máquina
   de fita que recebe só a fórmula: a máquina escrita da casa (`oDecisorExaustivo`) a computa, com o
   relógio `2^L·(6L + 4) + 7L + 8`.
5. ★★ `a_fronteira_e_o_custo_existencial_do_feixe_referencial_do_nome`: `AFronteira` vale se e só se essa
   mesma leitura existe na fita com relógio dominado por um polinômio. A existência está provada; a
   fronteira é o custo dela. É `OQueSeparaDaFronteira.a_fronteira_e_o_relogio` com o feixe no tipo: a
   mesma proposição das paredes `…_na_fita_e_a_fronteira`, não um termo a mais.

**A existência e a identidade.**

6. ★ `a_leitura_existencial_tem_margem`: do relógio do piso em diante, o feixe de toda fórmula sem Nome
   fica abaixo de betatgl e o de toda fórmula com Nome não desce de um; quem lê o feixe com erro menor
   que `(1 − betatgl)/2` decide. A leitura existencial não pede o valor exato do feixe.
7. ★ `a_leitura_de_identidade_conta_os_nomes` e ★★ `o_avaliador_exato_le_a_identidade`: a parte inteira
   do feixe referencial é o número de Nomes de `paraCNF f`, e é isso que o registro inteiro do avaliador
   exato (`GoalPNP.IntegralJonesSweep.read`) entrega depois de uma divisão.
   ★ `a_existencia_sai_da_identidade`: a leitura existencial é o teste “a identidade é ao menos um”. O
   avaliador exato lê a identidade, que é mais do que a fronteira pede.
8. ★ `o_passo_meio_tem_o_referencial` e ★★ `o_registro_inteiro_e_o_feixe_de_passo_meio`: o registro
   inteiro do avaliador exato é, exatamente, o feixe de passo um meio lido no ato `n + 1`, na escala
   `2^casas`; e esse ato tem o referencial. O avaliador exato lê um feixe referencial do Nome.

**Pelo corte.**

9. ★ `o_feixe_atravessa_o_corte`: depois de `j` cláusulas lidas, o feixe é a soma, sobre as células do
   corte `OResumoEPsiBit.fronteira φ j` (as letras que ligam o lido ao que falta), das fibras do peso
   lido vezes o peso por ler. As células são `2^(letras do corte)`
   (`OResumoEPsiBit.a_fronteira_tem_duas_elevado_as_celulas`). O corte `fronteira φ j` e a proposição
   `AFronteira` são dois objetos: este item liga o feixe ao primeiro e nada afirma sobre relógio de fita.

**Parede.** Nada aqui habita `AFronteira`. O número de atos é linear em `n`
(`OperadorDaFronteira.o_ato_da_fronteira_e_linear`); o relógio da máquina escrita passa de `2^L`
(`ODecisorExaustivo.o_relogio_passa_de_dois_a_L`); o avaliador exato tem família explícita com `2^k`
folhas em fita de comprimento `k² + 3k + 2` (`GoalPNP.ProjectedReadGrowth.raw_leaf_count`, `tape_length`)
e cota geral `2^sobreposições` (`GoalPNP.ProjectedJonesRead.leaves_le`); há fórmula cujo corte é o
universo das letras (`OResumoEPsiBit.a_parede_de_todas_as_variaveis`). Contar os Nomes de uma fórmula é
#P-completo [KNOWN, Valiant 1979]; decidir não exige contar. `AFronteira` segue [OPEN].

Sem sorry, sem axiom.
-/

namespace TGLExt.AFronteiraEOCustoExistencialDoFeixe

open TGLExt.TraducaoTuring TGLExt.ADerivadaNoZeroELocal
open TGLExt.AMargemEOAcoplamento (feixe)
open TGLExt.AContagemEACarga (carga a_carga_de_n_variaveis a_contagem_e_a_carga_para_formulas)
open TGLExt.OResumoEPsiBit (fronteira leituraDaFronteira pesoDas a_leitura_pela_fronteira_e_exata)
open TGLExt.APonteAoTM2 TGLExt.PonteCookLevin TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OQueSeparaDaFronteira
open Fronteira418.OperadorDaFronteira
open Fronteira418.PonteDaLegendre (relogioDoPiso depois_do_relogio_paga)

variable {n : ℕ}

/-! ## 1. Em atos: o custo existencial é a carga das letras -/

/-- O feixe de passo `r` no ato `k` é a soma lida no tempo `k·(−ln r)`. -/
theorem o_feixe_e_a_soma_lida {r : ℝ} (h0 : 0 < r) (φ : CNF n) (k : ℕ) :
    feixe φ r k = particao (custoCNF φ) ((k : ℝ) * (-Real.log r)) := by
  unfold feixe particao
  apply Finset.sum_congr rfl
  intro x _
  rw [TGLExt.OCustoGeometricoDoZeroAbsoluto.a_temperatura_do_passo r h0, neg_mul]

/-- ★★ **O REFERENCIAL É A CARGA PAGA.** O ato `k` tem o referencial se e só se a carga das `n` letras é
menor que `k·(−ln r)`. -/
theorem o_referencial_e_a_carga_paga {r : ℝ} (h0 : 0 < r) (k : ℕ) :
    Referencial n r k ↔ carga (Fin n → Bool) < (k : ℝ) * (-Real.log r) := by
  rw [a_carga_de_n_variaveis]
  refine Iff.trans ?_ (a_contagem_e_a_carga_para_formulas n ((k : ℝ) * (-Real.log r)))
  unfold Referencial
  constructor
  · intro h φ
    rw [← o_feixe_e_a_soma_lida h0]
    exact (h φ).symm
  · intro h φ
    rw [o_feixe_e_a_soma_lida h0]
    exact (h φ).symm

/-- ★★ **O ATO DA FRONTEIRA É A CARGA EXISTENCIAL, EM QUANTA DO PASSO.** Com `a = −ln(1 − betatgl)`, o ato
da fronteira é o único ato com `(ato − 1)·a ≤ n·ln 2 < ato·a`. -/
theorem o_ato_da_fronteira_e_a_carga_existencial (c : TGLExt.TGLCoupling) :
    ((atoDaFronteira n c - 1 : ℕ) : ℝ) * (-Real.log (passo c)) ≤ carga (Fin n → Bool) ∧
      carga (Fin n → Bool) < (atoDaFronteira n c : ℝ) * (-Real.log (passo c)) := by
  have h1 : 1 ≤ atoDaFronteira n c := o_ato_nao_e_o_zero c
  have hn : ¬ Referencial n (passo c) (atoDaFronteira n c - 1) :=
    antes_do_ato_nao_ha_referencial c (by omega)
  rw [o_referencial_e_a_carga_paga (passo_positivo c)] at hn
  exact ⟨not_lt.mp hn,
    (o_referencial_e_a_carga_paga (passo_positivo c) _).mp (o_ato_tem_o_referencial c)⟩

/-! ## 2. O feixe referencial e as suas duas leituras -/

/-- O feixe referencial do Nome na fórmula crua: o feixe lido no ato da fronteira. -/
noncomputable def feixeReferencial (c : TGLExt.TGLCoupling) (f : FormulaCrua) : ℝ :=
  feixe (paraCNF f) (passo c) (atoDaFronteira (nomesDaFita f) c)

open Classical in
/-- A leitura existencial do feixe referencial: “o feixe passa de um”. -/
noncomputable def leituraExistencial (c : TGLExt.TGLCoupling) (f : FormulaCrua) : Bool :=
  decide (1 ≤ feixeReferencial c f)

/-- A leitura de identidade do feixe referencial: a parte inteira do feixe. -/
noncomputable def leituraDeIdentidade (c : TGLExt.TGLCoupling) (f : FormulaCrua) : ℕ :=
  ⌊feixeReferencial c f⌋₊

/-- O feixe referencial passa de um se e só se a fórmula crua é satisfazível. -/
theorem o_feixe_referencial_passa_de_um_sse (c : TGLExt.TGLCoupling) (f : FormulaCrua) :
    1 ≤ feixeReferencial c f ↔ satisfazivel f := by
  rw [TGLExt.ATetelestaiNaTM2.satisfazivel_iff_satcru, sat_cru_sse_sat]
  exact o_ato_tem_o_referencial c (paraCNF f)

/-- ★ **A LEITURA EXISTENCIAL É A RESPOSTA.** Em toda fórmula crua, a leitura existencial do feixe
referencial é a resposta que a fronteira pede. -/
theorem a_leitura_existencial_e_a_resposta (c : TGLExt.TGLCoupling) :
    leituraExistencial c = decideSAT := by
  funext f
  apply Bool.eq_iff_iff.mpr
  simp only [leituraExistencial, decideSAT, decide_eq_true_eq]
  exact o_feixe_referencial_passa_de_um_sse c f

/-! ## 3. Na fita: a existência e o custo -/

/-- ★★ **O FEIXE REFERENCIAL EXISTE NA FITA.** A máquina escrita da casa computa, recebendo só a fórmula,
a leitura existencial do feixe referencial; o relógio dela é `2^L·(6L + 4) + 7L + 8`. -/
theorem o_feixe_referencial_existe_na_fita (c : TGLExt.TGLCoupling) :
    ∃ h : Turing.TM2ComputableInTime codificaSoFormula codificaSaida (leituraExistencial c),
      ∀ L : ℕ, h.time L = 2 ^ L * (6 * L + 4) + 7 * L + 8 := by
  rw [a_leitura_existencial_e_a_resposta c]
  exact ⟨TGLExt.ODecisorExaustivo.oDecisorExaustivo, TGLExt.ODecisorExaustivo.o_relogio_do_decisor⟩

/-- ★★ **A FRONTEIRA É O CUSTO EXISTENCIAL DO FEIXE REFERENCIAL DO NOME.** `AFronteira` vale se e só se a
leitura existencial do feixe referencial existe na máquina de fita, recebendo só a fórmula, com relógio
dominado por um polinômio. -/
theorem a_fronteira_e_o_custo_existencial_do_feixe_referencial_do_nome (c : TGLExt.TGLCoupling) :
    AFronteira ↔
      ∃ h : Turing.TM2ComputableInTime codificaSoFormula codificaSaida (leituraExistencial c),
        RelogioPolinomial h.time := by
  rw [a_leitura_existencial_e_a_resposta c]
  exact a_fronteira_e_o_relogio

/-! ## 4. A margem: a leitura existencial não pede o valor exato -/

/-- ★ **A LEITURA EXISTENCIAL TEM MARGEM.** Do relógio do piso em diante, o feixe de toda fórmula sem Nome
fica abaixo de betatgl e o de toda fórmula com Nome não desce de um: quem lê o feixe com erro menor que
`(1 − betatgl)/2` decide. -/
theorem a_leitura_existencial_tem_margem (c : TGLExt.TGLCoupling) {k : ℕ}
    (hk : relogioDoPiso n c ≤ k) (φ : CNF n) (z : ℝ)
    (h : |z - feixe φ (passo c) k| < (1 - Fronteira418.QWEN.betatgl c) / 2) :
    SAT φ ↔ (1 + Fronteira418.QWEN.betatgl c) / 2 < z := by
  obtain ⟨lo, hi⟩ := abs_lt.mp h
  have cauda := depois_do_relogio_paga c hk
  obtain ⟨_, ph⟩ := TGLExt.OProjetorNosNomes.o_passo_converge_ao_projetor φ (passo c)
    (passo_nao_negativo c) (passo_no_maximo_um c) k
  constructor
  · intro hs
    have h1 : 1 ≤ feixe φ (passo c) k := o_nome_guarda_o_um φ (passo c) (passo_nao_negativo c) k hs
    linarith
  · intro hz
    by_contra hn
    have h0 : nomes φ = 0 := by
      have := mt (ha_nome_sse_nomes φ).mpr hn
      omega
    rw [h0, Nat.cast_zero, zero_add] at ph
    linarith

/-! ## 5. A identidade lê mais que a existência -/

/-- ★ A leitura de identidade do feixe referencial é o número de Nomes de `paraCNF f`. -/
theorem a_leitura_de_identidade_conta_os_nomes (c : TGLExt.TGLCoupling) (f : FormulaCrua) :
    leituraDeIdentidade c f = nomes (paraCNF f) := by
  unfold leituraDeIdentidade feixeReferencial
  exact (o_ato_de_identidade (n := nomesDaFita f) c (atoDaFronteira (nomesDaFita f) c)).mpr le_rfl
    (paraCNF f)

/-- Os Nomes são as soluções que a sonda conta. -/
theorem os_nomes_sao_a_contagem (φ : CNF n) : nomes φ = TGLExt.SondaContagem.contaSolucoes φ := by
  unfold nomes TGLExt.SondaContagem.contaSolucoes
  rw [Finset.card_filter]

/-- ★★ **O AVALIADOR EXATO LÊ A IDENTIDADE.** O registro inteiro do avaliador exato, dividido pela casa
mais alta, é a leitura de identidade do feixe referencial: o número de Nomes de `paraCNF f`. -/
theorem o_avaliador_exato_le_a_identidade (c : TGLExt.TGLCoupling) (f : FormulaCrua) :
    GoalPNP.IntegralJonesSweep.read (paraCNF f) Codex.LabeledQueries.free /
        (2 : ℤ) ^ GoalPNP.ExactReturnInteger.places (nomesDaFita f) (paraCNF f).length =
      (leituraDeIdentidade c f : ℤ) := by
  rw [GoalPNP.IntegralJonesSweep.full, a_leitura_de_identidade_conta_os_nomes,
    os_nomes_sao_a_contagem, ← GoalPNP.JonesCountDigit.model_count]
  norm_cast

/-- ★ **A EXISTÊNCIA SAI DA IDENTIDADE.** A leitura existencial é o teste “a identidade é ao menos um”. -/
theorem a_existencia_sai_da_identidade (c : TGLExt.TGLCoupling) (f : FormulaCrua) :
    leituraExistencial c f = decide (1 ≤ leituraDeIdentidade c f) := by
  apply Bool.eq_iff_iff.mpr
  simp only [leituraExistencial, decide_eq_true_eq]
  rw [o_feixe_referencial_passa_de_um_sse, TGLExt.ATetelestaiNaTM2.satisfazivel_iff_satcru,
    sat_cru_sse_sat, ha_nome_sse_nomes, a_leitura_de_identidade_conta_os_nomes]
  constructor <;> intro h <;> omega

/-! ## 6. O avaliador exato lê um feixe referencial -/

/-- ★ O passo um meio tem o referencial no ato `n + 1`: a cauda `2ⁿ·(1/2)ⁿ⁺¹` é um meio. -/
theorem o_passo_meio_tem_o_referencial (n : ℕ) : Referencial n (1 / 2 : ℝ) (n + 1) := by
  rw [o_referencial_e_exato (r := 1 / 2) (by norm_num) (by norm_num) (n + 1)]
  have h : (2 : ℝ) ^ n * (1 / 2) ^ (n + 1) = 1 / 2 := by
    rw [pow_succ, ← mul_assoc, ← mul_pow]
    norm_num
  rw [h]
  norm_num

/-- ★★ **O REGISTRO INTEIRO É O FEIXE DE PASSO UM MEIO.** O registro inteiro do avaliador exato é o feixe de
passo um meio lido no ato `n + 1`, multiplicado por `2^casas`. -/
theorem o_registro_inteiro_e_o_feixe_de_passo_meio (φ : CNF n) :
    (GoalPNP.ExactReturnInteger.numerator φ : ℝ) =
      (2 : ℝ) ^ GoalPNP.ExactReturnInteger.places n φ.length * feixe φ (1 / 2) (n + 1) := by
  unfold GoalPNP.ExactReturnInteger.numerator feixe
  rw [Finset.mul_sum]
  push_cast
  apply Finset.sum_congr rfl
  intro x _
  have hk : custoCNF φ x ≤ φ.length := List.countP_le_length ..
  have split : GoalPNP.ExactReturnInteger.places n φ.length =
      GoalPNP.ExactReturnInteger.places n (φ.length - custoCNF φ x) + (n + 1) * custoCNF φ x := by
    unfold GoalPNP.ExactReturnInteger.places
    rw [← Nat.mul_add, Nat.sub_add_cancel hk]
  rw [split, pow_add, mul_assoc, ← mul_pow]
  norm_num

/-! ## 7. Pelo corte -/

/-- ★ **O FEIXE ATRAVESSA O CORTE.** Depois de `j` cláusulas lidas, o feixe é a soma, sobre as células do
corte, das fibras do peso lido vezes o peso por ler. -/
theorem o_feixe_atravessa_o_corte {r : ℝ} (h0 : 0 < r) (φ : CNF n) (k j : ℕ) :
    feixe φ r k =
      ∑ v : (↥(fronteira φ j) → Bool),
        ∑ x ∈ Finset.univ.filter (fun x => leituraDaFronteira φ j x = v),
          pesoDas (φ.take j) ((k : ℝ) * (-Real.log r)) x *
            pesoDas (φ.drop j) ((k : ℝ) * (-Real.log r)) x := by
  rw [o_feixe_e_a_soma_lida h0]
  exact a_leitura_pela_fronteira_e_exata φ _ j

end TGLExt.AFronteiraEOCustoExistencialDoFeixe

#print axioms TGLExt.AFronteiraEOCustoExistencialDoFeixe.o_feixe_e_a_soma_lida
#print axioms TGLExt.AFronteiraEOCustoExistencialDoFeixe.o_referencial_e_a_carga_paga
#print axioms TGLExt.AFronteiraEOCustoExistencialDoFeixe.o_ato_da_fronteira_e_a_carga_existencial
#print axioms TGLExt.AFronteiraEOCustoExistencialDoFeixe.o_feixe_referencial_passa_de_um_sse
#print axioms TGLExt.AFronteiraEOCustoExistencialDoFeixe.a_leitura_existencial_e_a_resposta
#print axioms TGLExt.AFronteiraEOCustoExistencialDoFeixe.o_feixe_referencial_existe_na_fita
#print axioms TGLExt.AFronteiraEOCustoExistencialDoFeixe.a_fronteira_e_o_custo_existencial_do_feixe_referencial_do_nome
#print axioms TGLExt.AFronteiraEOCustoExistencialDoFeixe.a_leitura_existencial_tem_margem
#print axioms TGLExt.AFronteiraEOCustoExistencialDoFeixe.a_leitura_de_identidade_conta_os_nomes
#print axioms TGLExt.AFronteiraEOCustoExistencialDoFeixe.os_nomes_sao_a_contagem
#print axioms TGLExt.AFronteiraEOCustoExistencialDoFeixe.o_avaliador_exato_le_a_identidade
#print axioms TGLExt.AFronteiraEOCustoExistencialDoFeixe.a_existencia_sai_da_identidade
#print axioms TGLExt.AFronteiraEOCustoExistencialDoFeixe.o_passo_meio_tem_o_referencial
#print axioms TGLExt.AFronteiraEOCustoExistencialDoFeixe.o_registro_inteiro_e_o_feixe_de_passo_meio
#print axioms TGLExt.AFronteiraEOCustoExistencialDoFeixe.o_feixe_atravessa_o_corte
