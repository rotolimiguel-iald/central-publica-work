import TGLExt.AFronteiraNaLinguaClassica
import TGLExt.ATetelestaiNaTM2
import TGLExt.ClassicalFrontierBridge
import TGLExt.TotalWordVerifier
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.GeneralCircuit.ToSAT.Reduction
import TGLExt.AMaquinaDasSetas

set_option autoImplicit false

/-!
# As setas com os Nomes, na fita, com relógio

As setas e os nomes são os da pedra `APedraDaMaquina` (`nomeDoPar`, `nomeia`, `paresDe`,
`curtaDe`, `paresDaFormula`, `setasDaFormula`), repetidos aqui com o mesmo texto porque a pedra
ainda não está no kernel. A forma com os nomes de uma fórmula é `formaComNomes m f`: as setas da
fórmula (cláusulas de até dois lados) com as três cláusulas de cada nome.

O que este módulo prova:

1. A forma com os nomes tem até três lados em toda cláusula
   (`as_setas_com_os_nomes_tem_ate_tres_lados`): dois nas setas, dois ou três nos nomes.
2. O kernel já tem uma máquina que dá nomes com relógio: a redução de Cook–Levin do kernel
   (`CLRS.Chapter34.SAT_npHard`) seguida da escrita pelo circuito
   (`GoalPNP.PublicSATToRaw.machine`, que dá um nome a cada porta e escreve até três lados) leva,
   na fita e com relógio polinomial, toda fórmula a uma fórmula de até três lados com o mesmo
   sentido (`a_escrita_de_tres_lados`). Os nomes dela não são os de `paresDe`; qualquer escrita
   com relógio serve.
3. ★★ `ler_as_setas_com_os_nomes_e_a_fronteira`: haver máquina polinomial que, recebendo só a
   fórmula, responde o sentido de toda fórmula de até três lados (`LeSetasComNomes`) é o mesmo que
   `AFronteira`. Quem lê três lados lê toda forma com os nomes
   (`quem_le_tres_lados_le_as_formas_com_nomes`).
4. Parede: a máquina das setas, que tem relógio polinomial e lê o sentido de toda fórmula de até
   dois lados, não lê os nomes. Na forma com os nomes de `duplaSobXZero` ela responde que não há
   Nome, e há (`a_maquina_das_setas_nao_le_os_nomes`); logo ela não lê três lados
   (`a_maquina_das_setas_nao_le_tres_lados`). O degrau de dois a três lados é a fronteira inteira
   (`de_dois_a_tres_lados`).

Estatuto: ler as setas junto com os nomes, na fita e com relógio, não é um ponto a mais ao lado de
`AFronteira`: é ela, com a mesma resposta. `AFronteira` segue [OPEN].
-/

namespace Fronteira418.SetasComNomes

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.PonteCookLevin

/-! ## 1. As setas e os nomes -/

/-- O nome do par: a letra nova `m` e as três cláusulas que a fazem valer exatamente quando os dois
literais `p` e `q` valem. -/
def nomeDoPar (m : ℕ) (p q : ℕ × Bool) : List (List (ℕ × Bool)) :=
  [[(m, false), p], [(m, false), q], [(m, true), (p.1, !p.2), (q.1, !q.2)]]

/-- A fórmula com os nomes de uma lista de pares, a partir da letra `m`. -/
def nomeia : List ((ℕ × Bool) × (ℕ × Bool)) → ℕ → List (List (ℕ × Bool)) → List (List (ℕ × Bool))
  | [], _, f => f
  | pq :: ns, m, f => nomeia ns (m + 1) (nomeDoPar m pq.1 pq.2 ++ f)

/-- Os pares de uma cláusula de três lados ou mais, a partir da letra `m`. -/
def paresDe : ℕ → ℕ × Bool → ℕ × Bool → List (ℕ × Bool) → List ((ℕ × Bool) × (ℕ × Bool))
  | _, _, _, [] => []
  | m, a, b, c :: R => ((a.1, !a.2), (b.1, !b.2)) :: paresDe (m + 1) (m, false) c R

/-- A cláusula de dois lados que fica depois de nomear os pares de `paresDe`. -/
def curtaDe : ℕ → ℕ × Bool → ℕ × Bool → List (ℕ × Bool) → List (ℕ × Bool)
  | _, a, b, [] => [a, b]
  | m, _, _, c :: R => curtaDe (m + 1) (m, false) c R

/-- Os pares da fórmula: os de cada cláusula de três lados ou mais, em ordem. -/
def paresDaFormula : ℕ → List (List (ℕ × Bool)) → List ((ℕ × Bool) × (ℕ × Bool))
  | _, [] => []
  | m, [] :: f => paresDaFormula m f
  | m, [_] :: f => paresDaFormula m f
  | m, (a :: b :: R) :: f =>
      paresDe m a b R ++ paresDaFormula (m + (paresDe m a b R).length) f

/-- As setas da fórmula: cada cláusula de três lados ou mais trocada pela sua cláusula curta. -/
def setasDaFormula : ℕ → List (List (ℕ × Bool)) → List (List (ℕ × Bool))
  | _, [] => []
  | m, [] :: f => [] :: setasDaFormula m f
  | m, [x] :: f => [x] :: setasDaFormula m f
  | m, (a :: b :: R) :: f =>
      curtaDe m a b R :: setasDaFormula (m + (paresDe m a b R).length) f

/-- A forma com os nomes: as setas da fórmula com as cláusulas de todos os nomes. -/
def formaComNomes (m : ℕ) (f : List (List (ℕ × Bool))) : List (List (ℕ × Bool)) :=
  nomeia (paresDaFormula m f) m (setasDaFormula m f)

/-! ## 2. A forma com os nomes tem até três lados -/

/-- A cláusula curta tem dois lados. -/
theorem a_curta_tem_dois_lados :
    ∀ (R : List (ℕ × Bool)) (m : ℕ) (a b : ℕ × Bool), (curtaDe m a b R).length = 2
  | [], _, _, _ => rfl
  | c :: R, m, _, _ => a_curta_tem_dois_lados R (m + 1) (m, false) c

/-- As setas têm até dois lados. -/
theorem as_setas_tem_ate_dois_lados :
    ∀ (f : List (List (ℕ × Bool))) (m : ℕ), ∀ C ∈ setasDaFormula m f, C.length ≤ 2
  | [], _, C, hC => by
      have hC2 : C ∈ ([] : List (List (ℕ × Bool))) := hC
      simp at hC2
  | [] :: f, m, C, hC => by
      have hC2 : C ∈ ([] : List (ℕ × Bool)) :: setasDaFormula m f := hC
      rcases List.mem_cons.mp hC2 with rfl | hC'
      · simp
      · exact as_setas_tem_ate_dois_lados f m C hC'
  | [x] :: f, m, C, hC => by
      have hC2 : C ∈ [x] :: setasDaFormula m f := hC
      rcases List.mem_cons.mp hC2 with rfl | hC'
      · simp
      · exact as_setas_tem_ate_dois_lados f m C hC'
  | (a :: b :: R) :: f, m, C, hC => by
      have hC2 : C ∈ curtaDe m a b R ::
          setasDaFormula (m + (paresDe m a b R).length) f := hC
      rcases List.mem_cons.mp hC2 with rfl | hC'
      · exact le_of_eq (a_curta_tem_dois_lados R m a b)
      · exact as_setas_tem_ate_dois_lados f _ C hC'

/-- As três cláusulas de um nome têm até três lados. -/
theorem o_nome_tem_ate_tres_lados (m : ℕ) (p q : ℕ × Bool) :
    ∀ C ∈ nomeDoPar m p q, C.length ≤ 3 := by
  intro C hC
  have h3 : C = [(m, false), p] ∨ C = [(m, false), q] ∨
      C = [(m, true), (p.1, !p.2), (q.1, !q.2)] := by
    simpa [nomeDoPar] using hC
  rcases h3 with rfl | rfl | rfl <;> simp

/-- Dar nomes não passa de três lados. -/
theorem os_nomes_tem_ate_tres_lados :
    ∀ (ns : List ((ℕ × Bool) × (ℕ × Bool))) (m : ℕ) (f : List (List (ℕ × Bool))),
      (∀ C ∈ f, C.length ≤ 3) → ∀ C ∈ nomeia ns m f, C.length ≤ 3
  | [], _, _, hf => hf
  | pq :: ns, m, f, hf => by
      refine os_nomes_tem_ate_tres_lados ns (m + 1) (nomeDoPar m pq.1 pq.2 ++ f) ?_
      intro C hC
      rcases List.mem_append.mp hC with hC' | hC'
      · exact o_nome_tem_ate_tres_lados m pq.1 pq.2 C hC'
      · exact hf C hC'

/-- ★ A forma com os nomes tem até três lados em toda cláusula. -/
theorem as_setas_com_os_nomes_tem_ate_tres_lados (m : ℕ) (f : List (List (ℕ × Bool))) :
    ∀ C ∈ formaComNomes m f, C.length ≤ 3 :=
  os_nomes_tem_ate_tres_lados _ m _
    (fun C hC => le_trans (as_setas_tem_ate_dois_lados f m C hC) (by decide))

/-! ## 3. A máquina que dá nomes com relógio -/

/-- O bit do sentido é o sim da fórmula crua. -/
theorem sat_sse_bit (p : List (List (ℕ × Bool))) : SATcru p ↔ decideSAT p = true := by
  classical
  rw [decideSAT, decide_eq_true_eq, TGLExt.ATetelestaiNaTM2.satisfazivel_iff_satcru]

/-- ★ A escrita de três lados com relógio: há uma máquina polinomial da fita na fita que leva toda
fórmula a uma fórmula de até três lados com o mesmo sentido (a redução de Cook–Levin do kernel
seguida da escrita pelo circuito). -/
theorem a_escrita_de_tres_lados :
    ∃ g : List (List (ℕ × Bool)) → List (List (ℕ × Bool)),
      Nonempty (Turing.TM2ComputableInPolyTime codificaFormula codificaFormula g) ∧
        (∀ p, ∀ C ∈ g p, C.length ≤ 3) ∧ (∀ p, SATcru p ↔ SATcru (g p)) := by
  obtain ⟨L, verificada, representa⟩ :=
    GoalPNP.TotalWordVerifier.all_encodings codificaFormula Simbolo.sep bitNaFita SATcru sat_em_np
  obtain ⟨r, ⟨R⟩, hr⟩ := CLRS.Chapter34.SAT_npHard Simbolo L verificada
  obtain ⟨W⟩ := GoalPNP.PublicSATToRaw.writer
  exact ⟨GoalPNP.PublicSATToRaw.formula ∘ (fun p => r (codificaFormula p)),
    Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch
      (GoalPNP.CookLevinMachineBridge.restrictInput codificaFormula R) W,
    fun p => GoalPNP.PublicSATToRaw.width_three (r (codificaFormula p)),
    fun p => (representa p).trans ((hr (codificaFormula p)).trans
      (GoalPNP.PublicSATToRaw.correct (r (codificaFormula p))))⟩

/-! ## 4. Ler as setas com os nomes é a fronteira -/

/-- Ler as setas junto com os nomes, na fita, com relógio: uma máquina polinomial que, recebendo só
a fórmula, responde o sentido de toda fórmula de até três lados. -/
def LeSetasComNomes : Prop :=
  ∃ d : List (List (ℕ × Bool)) → Bool,
    Nonempty (Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida d) ∧
      ∀ f, (∀ C ∈ f, C.length ≤ 3) → d f = decideSAT f

/-- Quem habita a fronteira lê as setas com os nomes. -/
theorem a_fronteira_le_as_setas_com_os_nomes (h : AFronteira) : LeSetasComNomes :=
  ⟨decideSAT, h, fun _ _ => rfl⟩

/-- ★ Quem lê as setas com os nomes habita a fronteira: compõe a escrita de três lados com a
leitura. -/
theorem quem_le_as_setas_com_os_nomes_habita_a_fronteira (h : LeSetasComNomes) : AFronteira := by
  obtain ⟨d, ⟨D⟩, hd⟩ := h
  obtain ⟨g, ⟨G⟩, hw, hs⟩ := a_escrita_de_tres_lados
  obtain ⟨G'⟩ := Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch G
    GoalPNP.AppendSeparator.formulaConversion
  obtain ⟨C⟩ := Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch G' D
  refine GoalPNP.ClassicalFrontierBridge.sat_on_formula_iff_frontier.mp ⟨d ∘ (id ∘ g), ⟨C⟩, ?_⟩
  intro p
  show SATcru p ↔ d (g p) = true
  rw [hd (g p) (hw p), ← sat_sse_bit]
  exact hs p

/-- ★★ **LER AS SETAS COM OS NOMES É A FRONTEIRA.** Haver máquina polinomial que, recebendo só a
fórmula, responde o sentido de toda fórmula de até três lados é o mesmo que `AFronteira`. -/
theorem ler_as_setas_com_os_nomes_e_a_fronteira : AFronteira ↔ LeSetasComNomes :=
  ⟨a_fronteira_le_as_setas_com_os_nomes, quem_le_as_setas_com_os_nomes_habita_a_fronteira⟩

/-- Quem lê três lados lê toda forma com os nomes. -/
theorem quem_le_tres_lados_le_as_formas_com_nomes (h : LeSetasComNomes) :
    ∃ d : List (List (ℕ × Bool)) → Bool,
      Nonempty (Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida d) ∧
        ∀ m f, d (formaComNomes m f) = decideSAT (formaComNomes m f) := by
  obtain ⟨d, hD, hd⟩ := h
  exact ⟨d, hD, fun m f => hd _ (as_setas_com_os_nomes_tem_ate_tres_lados m f)⟩

/-! ## 5. Parede: a máquina das setas não lê os nomes -/

/-- A dupla sob `x₀`: com `x₀`, as quatro cláusulas dão as quatro setas de `x₁`, `x₂`, que fecham;
sem `x₀`, tudo passa. -/
def duplaSobXZero : List (List (ℕ × Bool)) :=
  [[(0, false), (1, true), (2, true)], [(0, false), (1, true), (2, false)],
    [(0, false), (1, false), (2, true)], [(0, false), (1, false), (2, false)]]

/-- A dupla sob `x₀` tem Nome: a palavra toda falsa. -/
theorem a_dupla_tem_nome : decideSAT duplaSobXZero = true := by
  classical
  unfold decideSAT
  simp only [decide_eq_true_eq]
  exact ⟨[false, false, false], by decide +kernel⟩

/-- A forma com os nomes da dupla sob `x₀` tem Nome: a palavra toda falsa. -/
theorem a_forma_da_dupla_tem_nome : decideSAT (formaComNomes 3 duplaSobXZero) = true := by
  classical
  unfold decideSAT
  simp only [decide_eq_true_eq]
  exact ⟨List.replicate 7 false, by decide +kernel⟩

/-- A máquina das setas responde que a dupla sob `x₀` não tem Nome. -/
theorem as_setas_leem_a_dupla_sem_nome : TGLExt.ALeituraDasSetas.leSetas duplaSobXZero = false := by
  decide +kernel

/-- A máquina das setas responde que a forma com os nomes da dupla sob `x₀` não tem Nome. -/
theorem as_setas_leem_a_forma_sem_nome :
    TGLExt.ALeituraDasSetas.leSetas (formaComNomes 3 duplaSobXZero) = false := by
  decide +kernel

/-- ★ **PAREDE: A MÁQUINA DAS SETAS NÃO LÊ OS NOMES.** Na forma com os nomes da dupla sob `x₀`
(e na própria dupla), a máquina das setas responde que não há Nome, e há. -/
theorem a_maquina_das_setas_nao_le_os_nomes :
    TGLExt.ALeituraDasSetas.leSetas (formaComNomes 3 duplaSobXZero) = false ∧
      decideSAT (formaComNomes 3 duplaSobXZero) = true ∧
      TGLExt.ALeituraDasSetas.leSetas duplaSobXZero = false ∧
      decideSAT duplaSobXZero = true :=
  ⟨as_setas_leem_a_forma_sem_nome, a_forma_da_dupla_tem_nome, as_setas_leem_a_dupla_sem_nome,
    a_dupla_tem_nome⟩

/-- A máquina das setas não lê três lados. -/
theorem a_maquina_das_setas_nao_le_tres_lados :
    ¬ ∀ f : List (List (ℕ × Bool)), (∀ C ∈ f, C.length ≤ 3) →
      TGLExt.ALeituraDasSetas.leSetas f = decideSAT f := by
  intro h
  have e := h _ (as_setas_com_os_nomes_tem_ate_tres_lados 3 duplaSobXZero)
  rw [as_setas_leem_a_forma_sem_nome, a_forma_da_dupla_tem_nome] at e
  exact Bool.false_ne_true e

/-- ★★ **DE DOIS A TRÊS LADOS.** A máquina das setas tem relógio polinomial e lê o sentido de toda
fórmula de até dois lados; não lê três lados; e ler três lados com relógio é `AFronteira`. -/
theorem de_dois_a_tres_lados :
    Nonempty (Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida
        TGLExt.ALeituraDasSetas.leSetas) ∧
      (∀ f : List (List (ℕ × Bool)), (∀ C ∈ f, C.length ≤ 2) →
        TGLExt.ALeituraDasSetas.leSetas f = decideSAT f) ∧
      (¬ ∀ f : List (List (ℕ × Bool)), (∀ C ∈ f, C.length ≤ 3) →
        TGLExt.ALeituraDasSetas.leSetas f = decideSAT f) ∧
      (AFronteira ↔ LeSetasComNomes) :=
  ⟨TGLExt.AMaquinaDasSetas.a_leitura_das_setas_e_polinomial,
    TGLExt.ALeituraDasSetas.a_leitura_das_setas_le_o_sentido,
    a_maquina_das_setas_nao_le_tres_lados, ler_as_setas_com_os_nomes_e_a_fronteira⟩

end Fronteira418.SetasComNomes

#print axioms Fronteira418.SetasComNomes.a_curta_tem_dois_lados
#print axioms Fronteira418.SetasComNomes.as_setas_tem_ate_dois_lados
#print axioms Fronteira418.SetasComNomes.o_nome_tem_ate_tres_lados
#print axioms Fronteira418.SetasComNomes.os_nomes_tem_ate_tres_lados
#print axioms Fronteira418.SetasComNomes.as_setas_com_os_nomes_tem_ate_tres_lados
#print axioms Fronteira418.SetasComNomes.sat_sse_bit
#print axioms Fronteira418.SetasComNomes.a_escrita_de_tres_lados
#print axioms Fronteira418.SetasComNomes.a_fronteira_le_as_setas_com_os_nomes
#print axioms Fronteira418.SetasComNomes.quem_le_as_setas_com_os_nomes_habita_a_fronteira
#print axioms Fronteira418.SetasComNomes.ler_as_setas_com_os_nomes_e_a_fronteira
#print axioms Fronteira418.SetasComNomes.quem_le_tres_lados_le_as_formas_com_nomes
#print axioms Fronteira418.SetasComNomes.a_dupla_tem_nome
#print axioms Fronteira418.SetasComNomes.a_forma_da_dupla_tem_nome
#print axioms Fronteira418.SetasComNomes.as_setas_leem_a_dupla_sem_nome
#print axioms Fronteira418.SetasComNomes.as_setas_leem_a_forma_sem_nome
#print axioms Fronteira418.SetasComNomes.a_maquina_das_setas_nao_le_os_nomes
#print axioms Fronteira418.SetasComNomes.a_maquina_das_setas_nao_le_tres_lados
#print axioms Fronteira418.SetasComNomes.de_dois_a_tres_lados
