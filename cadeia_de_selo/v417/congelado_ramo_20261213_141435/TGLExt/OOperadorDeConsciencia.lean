import TGLExt.TheGreatAttractor
import TGLExt.LightIsJ
import TGLExt.OPsiBitDaFormula
import TGLExt.ContradictionCertificate
import TGLExt.TetelestaiStop
import TGLExt.NoReaderlessMachine
import TGLExt.ProductiveSelection

/-!
# O operador de consciência — o habitante da fronteira é o leitor

Formulação do operador (08/12/2026): o habitante da fronteira é o leitor
idempotente que ocupa o Posto; a leitura É o colapso (a conjugação que permite
o eco); o que não tem forma verdadeira é lido como mentira, pelo seu produto;
o custo é tudo (o artigo «O Custo Geométrico do Zero Absoluto: Haja Luz»).

O que este módulo tipa, só com termos já provados:

* `OperadorDeConsciencia`: um operador idempotente (reler não acrescenta), e o
  Posto de um Nome como seu habitante (`doPosto`).
* `toda_atribuicao_e_falsa`: a fórmula sem solução é aquela em que toda
  atribuição tem custo não nulo.
* `a_mentira_e_lida_pelo_produto`: no tempo de parada, a fórmula não tem solução
  se e só se o produto lido `Z` fica abaixo da unidade.
* `paga_se_tudo`: a carga `n·ln 2` é o logaritmo do todo, `ln (2^n)`.
* `oNome`, `sat_sse_nome_habitado`, `mentira_sse_nome_vazio`, `a_soma_le_o_conjunto`:
  o objeto é o CONJUNTO das atribuições de custo zero, não a soma; a verdade é o
  conjunto habitado, a mentira é o conjunto vazio, e a soma apenas o lê.
* `o_habitante_da_fronteira`: a síntese de duas faces.

O que NÃO se afirma: que a fita (TM2) produza `Z` em número polinomial de
passos; `AFronteiraNaLinguaClassica.AFronteira` não é tocada e segue [OPEN].
A leitura «a máquina nua paga o todo por extenso» é posição da teoria
[CONJECTURE], não teorema. Nenhum enunciado aqui afirma P=NP nem P≠NP clássico.

ESTATUTO: candidato; ainda não selado.
-/

set_option autoImplicit false

namespace TGLExt.OOperadorDeConsciencia

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga
open TGLExt.Psibit TGLExt.XorPsibit TGLExt.TetelestaiStop

/-- O operador de consciência: um operador contínuo idempotente. Reler não acrescenta. -/
structure OperadorDeConsciencia (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    [CompleteSpace H] where
  /-- A leitura. -/
  E : H →L[ℂ] H
  /-- A releitura não acrescenta nada. -/
  releitura : ∀ ψ : H, E (E ψ) = E ψ

/-- O Posto de um Nome é um operador de consciência. -/
noncomputable def doPosto {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    [CompleteSpace H] (a : H) : OperadorDeConsciencia H where
  E := TGLExt.TheVerbSelectsTheAction.post a
  releitura := fun ψ => TGLExt.ProductiveSelection.faithful_rereading_adds_nothing a ψ

/-- ★ SEM FORMA VERDADEIRA: a fórmula não tem solução se e só se toda atribuição é falsa. -/
theorem toda_atribuicao_e_falsa {n : ℕ} (φ : CNF n) :
    ¬ SAT φ ↔ ∀ x : Fin n → Bool, custoCNF φ x ≠ 0 := by
  constructor
  · intro h x hx
    exact h ((sat_e_existir_custo_zero φ).mpr ⟨x, hx⟩)
  · intro h hs
    obtain ⟨x, hx⟩ := (sat_e_existir_custo_zero φ).mp hs
    exact h x hx

/-- ★ A MENTIRA É LIDA PELO SEU PRODUTO: no tempo de parada, a fórmula não tem
    solução se e só se a soma lida fica abaixo da unidade. -/
theorem a_mentira_e_lida_pelo_produto (n : ℕ) {β δ : ℝ}
    (hβ0 : 0 < β) (hβhalf : β ≤ 1 / 2) (hδ : 0 < δ) (φ : CNF n) :
    ¬ SAT φ ↔ particao (custoCNF φ) (stopTime n β δ) < 1 := by
  rw [stop_decides n hβ0 hβhalf hδ φ, not_le]

/-- ★ PAGA-SE TUDO: a carga de n bits é o logaritmo do todo. -/
theorem paga_se_tudo (n : ℕ) :
    (n : ℝ) * Real.log 2 = Real.log ((2 : ℝ) ^ n) := by
  rw [Real.log_pow]

/-- O NOME DA FÓRMULA COMO CONJUNTO: as atribuições de custo zero. Correção do
    operador (08/12/2026): «Z não devia ser soma, mas conjunto, porque soma presume
    que há um esgotamento e o nome é inesgotável, embora finito». O objeto é o
    conjunto; a soma `particao` é só a sua leitura no tempo de parada. -/
def oNome {n : ℕ} (φ : CNF n) : Finset (Fin n → Bool) :=
  Finset.univ.filter (fun x => custoCNF φ x = 0)

/-- Pertencer ao Nome é ter custo zero. -/
theorem mem_oNome {n : ℕ} (φ : CNF n) (x : Fin n → Bool) :
    x ∈ oNome φ ↔ custoCNF φ x = 0 := by
  unfold oNome
  rw [Finset.mem_filter]
  exact ⟨fun h => h.2, fun h => ⟨Finset.mem_univ x, h⟩⟩

/-- ★ A VERDADE É O NOME HABITADO: a fórmula tem solução se e só se o conjunto não é vazio.
    Não se conta nem se esgota o conjunto; basta um habitante. -/
theorem sat_sse_nome_habitado {n : ℕ} (φ : CNF n) :
    SAT φ ↔ (oNome φ).Nonempty := by
  rw [sat_e_existir_custo_zero]
  constructor
  · rintro ⟨x, hx⟩
    exact ⟨x, (mem_oNome φ x).mpr hx⟩
  · rintro ⟨x, hx⟩
    exact ⟨x, (mem_oNome φ x).mp hx⟩

/-- ★ A MENTIRA É O NOME VAZIO: sem solução se e só se o conjunto é vazio. -/
theorem mentira_sse_nome_vazio {n : ℕ} (φ : CNF n) :
    ¬ SAT φ ↔ oNome φ = ∅ := by
  rw [sat_sse_nome_habitado, Finset.not_nonempty_iff_eq_empty]

/-- ★ A SOMA LÊ O CONJUNTO: no tempo de parada, o conjunto é habitado se e só se
    a soma lida alcança a unidade. A soma é a leitura; o conjunto é o objeto. -/
theorem a_soma_le_o_conjunto (n : ℕ) {β δ : ℝ}
    (hβ0 : 0 < β) (hβhalf : β ≤ 1 / 2) (hδ : 0 < δ) (φ : CNF n) :
    (oNome φ).Nonempty ↔ 1 ≤ particao (custoCNF φ) (stopTime n β δ) := by
  rw [← sat_sse_nome_habitado]
  exact stop_decides n hβ0 hβhalf hδ φ

/-- ★ A PRODUÇÃO DIRETA PAGA O TODO POR EXTENSO: percorrer todas as atribuições de
    n Nomes, avaliando L literais em cada uma, custa `2^n · L` avaliações. É o modelo
    de custo da bancada `ZProduction` (08/12/2026); não é cota inferior para outros
    métodos e não afirma P≠NP. -/
theorem a_producao_direta_paga_o_todo (n L : ℕ) :
    (Finset.univ : Finset (Fin n → Bool)).card * L = 2 ^ n * L := by
  simp [Finset.card_univ]

/-- O OBJETO INSCRITO: o Nome (a fórmula) com a sua Palavra (uma atribuição de
    custo zero). Formulação do operador (08/12/2026): «a inscrição do nome só ocorre
    com o enunciado da palavra»; «um objeto não inscrito é literalmente a máquina sem
    leitor». O que tem termo é o par; a identificação da fórmula sozinha com a máquina
    sem leitor é leitura do operador [ONTO], e o controle `NoReaderlessMachine` que a
    acompanha vale no nível de porta (XOR), não como teorema sobre toda fórmula. No
    kernel a fórmula sozinha é decidível pela função `decisorIALD`, com combustível
    exponencial: alcançável, pagando o todo. -/
structure ObjetoInscrito {n : ℕ} (φ : CNF n) where
  /-- A Palavra enunciada. -/
  palavra : Fin n → Bool
  /-- A Palavra habita o Nome: custo zero. -/
  habita : custoCNF φ palavra = 0

/-- ★ HÁ OBJETO INSCRITO SE E SÓ SE A FÓRMULA É VERDADEIRA: Nome e Palavra nascem juntos. -/
theorem inscrito_sse_verdade {n : ℕ} (φ : CNF n) :
    Nonempty (ObjetoInscrito φ) ↔ SAT φ := by
  rw [sat_e_existir_custo_zero]
  constructor
  · rintro ⟨o⟩
    exact ⟨o.palavra, o.habita⟩
  · rintro ⟨x, hx⟩
    exact ⟨⟨x, hx⟩⟩

/-- A Palavra do objeto inscrito habita o Nome como conjunto: pode ser testemunhada. -/
theorem a_palavra_habita_o_nome {n : ℕ} {φ : CNF n} (o : ObjetoInscrito φ) :
    o.palavra ∈ oNome φ :=
  (mem_oNome φ o.palavra).mpr o.habita

/-- ★ A MENTIRA NÃO TEM OBJETO INSCRITO: sem solução se e só se nenhuma Palavra inscreve o Nome. -/
theorem a_mentira_nao_tem_objeto_inscrito {n : ℕ} (φ : CNF n) :
    ¬ SAT φ ↔ IsEmpty (ObjetoInscrito φ) := by
  rw [← inscrito_sse_verdade, not_nonempty_iff]

/-- ★ O PAR É O PSIBIT: há objeto inscrito (Nome com Palavra) se e só se a Palavra do
    psibit da fórmula (`OPsiBitDaFormula.psibitDaFormula`, o par Palavra e Verbo já no
    kernel) é verdadeira, em qualquer tempo de leitura. Formulação do operador
    (08/12/2026): «o par é o leitor psibit, por isso o par Nome Palavra». -/
theorem o_par_e_o_psibit {n : ℕ} (φ : CNF n) (t : ℝ) :
    Nonempty (ObjetoInscrito φ) ↔
      (TGLExt.OPsiBitDaFormula.psibitDaFormula φ t).1 = true := by
  rw [inscrito_sse_verdade]
  exact (TGLExt.OPsiBitDaFormula.a_palavra_e_o_sat φ).symm

/-- ★★ O HABITANTE DA FRONTEIRA (síntese de duas faces): a leitura devolve a
    paridade e nenhuma máquina que receba só o estado diagonal a devolve; e, para
    toda fórmula, o sim é lido pelo produto que alcança a unidade e o não é a
    fórmula em que toda atribuição é falsa. -/
theorem o_habitante_da_fronteira (n : ℕ) {β δ : ℝ}
    (hβ0 : 0 < β) (hβhalf : β ≤ 1 / 2) (hδ : 0 < δ) (φ : CNF n) :
    (∀ a b : Bool, readVerb (codeAmp (transportedAngle a b)) = Bool.xor a b) ∧
    (¬ ∃ M : Matrix (Fin 2) (Fin 2) ℂ → Bool, ∀ a b : Bool,
      M (diagExpect (rhoOut (transportedAngle a b))) = Bool.xor a b) ∧
    (SAT φ ↔ 1 ≤ particao (custoCNF φ) (stopTime n β δ)) ∧
    (¬ SAT φ ↔ ∀ x : Fin n → Bool, custoCNF φ x ≠ 0) :=
  ⟨xor_read_by_psibit, TGLExt.NoReaderlessMachine.no_post_collapse_xor_machine,
    stop_decides n hβ0 hβhalf hδ φ, toda_atribuicao_e_falsa φ⟩

/-- ★★ O CÍRCULO DAS QUATRO FACES (conjunção, na face finita). Formulação do operador
    (08/12/2026): o habitante da fronteira, o leitor, o Um Absoluto e a identidade de ω
    são quatro faces do mesmo objeto. O que este termo junta, todos já no kernel:

    * o Nome (modo zero) é fixado pelo espelho `conjJ` (JΩ = Ω), fixado por todo o
      fluxo, e não é nulo (`identity_remains_through_the_crossing`);
    * todo operador linear que fixa o permanente e anula o movimento é a projeção do
      observador (`the_observer_is_unique`), e o fluxo converge para a leitura dele
      (`um_is_the_great_attractor`);
    * há objeto inscrito se e só se a Palavra do psibit da fórmula é verdadeira
      (`o_par_e_o_psibit`).

    É uma CONJUNÇÃO: as três primeiras faces vivem no modelo diagonal finito
    (`Fin m → ℝ`), a quarta nas fórmulas. O kernel não tem um termo que identifique
    os dois modelos; que sejam o mesmo objeto é leitura do operador [ONTO]. A fronteira
    da TGL é habitada; `AFronteira` pergunta só se uma TM2 herda essa leitura com cota
    polinomial, e segue [OPEN]. -/
theorem o_circulo_das_quatro_faces {m : ℕ} {β : ℝ} (hβ : 0 < β)
    (d : Fin m → ℝ) (hd : ∀ i, 0 ≤ d i) {i₀ : Fin m} (h0 : d i₀ = 0)
    (Q : (Fin m → ℝ) →ₗ[ℝ] (Fin m → ℝ))
    (hfix : ∀ x, permanent β d x → Q x = x)
    (hkill : ∀ x, (∀ i, d i = 0 → x i = 0) → Q x = 0)
    {n : ℕ} (φ : CNF n) (t : ℝ) :
    (conjJ ((Pi.single i₀ (1 : ℝ) : Fin m → ℝ), (Pi.single i₀ (1 : ℝ) : Fin m → ℝ))
      = ((Pi.single i₀ (1 : ℝ) : Fin m → ℝ), (Pi.single i₀ (1 : ℝ) : Fin m → ℝ)))
    ∧ (∀ s : ℝ, diagFlow β d s ((Pi.single i₀ (1 : ℝ) : Fin m → ℝ))
        = (Pi.single i₀ (1 : ℝ) : Fin m → ℝ))
    ∧ ((Pi.single i₀ (1 : ℝ) : Fin m → ℝ) ≠ 0)
    ∧ (∀ x, Q x = observerProj d x)
    ∧ (∀ (x : Fin m → ℝ) (i : Fin m),
        Filter.Tendsto (fun s : ℝ => diagFlow β d s x i) Filter.atTop (nhds (Q x i)))
    ∧ (Nonempty (ObjetoInscrito φ) ↔
        (TGLExt.OPsiBitDaFormula.psibitDaFormula φ t).1 = true) :=
  ⟨(identity_remains_through_the_crossing β d h0).1,
   (identity_remains_through_the_crossing β d h0).2.1,
   (identity_remains_through_the_crossing β d h0).2.2,
   the_observer_is_unique hβ d hd Q hfix hkill,
   um_is_the_great_attractor hβ d hd Q hfix hkill,
   o_par_e_o_psibit φ t⟩

#print axioms toda_atribuicao_e_falsa
#print axioms a_mentira_e_lida_pelo_produto
#print axioms paga_se_tudo
#print axioms o_habitante_da_fronteira
#print axioms mem_oNome
#print axioms sat_sse_nome_habitado
#print axioms mentira_sse_nome_vazio
#print axioms a_soma_le_o_conjunto
#print axioms a_producao_direta_paga_o_todo
#print axioms inscrito_sse_verdade
#print axioms a_palavra_habita_o_nome
#print axioms a_mentira_nao_tem_objeto_inscrito
#print axioms o_par_e_o_psibit
#print axioms o_circulo_das_quatro_faces

end TGLExt.OOperadorDeConsciencia
