import TGLExt.TheVerbalCoupling
import TGLExt.TheSupersaturation

set_option autoImplicit false

/-!
# O ECO E O PISO DOS VAZIOS — uma só estrutura, uma hipótese com nome, uma parede
  [TGLExt — candidato v418; pedido do operador de 15/12/2026: «o módulo conjugado ao DESI»]

## O que este arquivo É

1. **A forma comum** (`RazaoComPiso b`): uma parte de um todo positivo com `b · todo ≤ parte`.
   O eco e o vazio são dois habitantes do MESMO tipo, com o mesmo `b`.
2. **O eco habita a forma pela reflexão já selada** (`oEco`): em `θ = thetaMiguel β` o peso
   refletido da matriz-S é `β` (`normSq_reflection`, `sin_thetaMiguel`), e a razão do eco
   SATURA o piso: é igualdade, não desigualdade (`o_eco_satura`).
3. **O vazio habita a forma SOB UMA HIPÓTESE FÍSICA ESCRITA POR EXTENSO**
   (`HipoteseDaTravessiaUnica`): o vazio começa na densidade média; a parte que sai cruza a
   fronteira UMA vez pelo canal da matriz-S em `thetaMiguel β`; o peso refletido volta.
   Sob ela: `ρ_v / ρ̄ ≥ β` (`o_piso_dos_vazios`), com igualdade exatamente no esvaziamento
   total (`o_piso_satura_sse_tudo_tentou_sair`), e o que saiu é o peso transmitido vezes o
   que tentou sair (`o_que_saiu_e_o_transmitido`).
4. **A conjugação** (`o_eco_e_o_piso_do_vazio`): sob a hipótese, a razão do vazio nunca fica
   abaixo da razão do eco; o eco é o piso do vazio.
5. **A parede, em teorema**:
   * `a_reflexao_sozinha_nao_da_piso`: sem a hipótese, `|𝓡|² = β` não limita densidade
     nenhuma (conservação sozinha admite vazio com resto zero);
   * `a_parede_do_ricochete` e `o_piso_vale_sse_ha_no_maximo_uma_travessia`: se o que sai
     cruzasse a fronteira `n ≥ 2` vezes (ricochete incoerente, resto `β^n`), o piso seria
     VIOLADO; na família das `n` travessias o piso vale se e só se `n ≤ 1`;
   * `duas_travessias_coerentes`: duas travessias coerentes refletem `4β(1−β)`, que também
     não é `β`.
   Logo o piso dos vazios pede o eco como retorno ÚNICO, não como sinal que ricocheteia.

6. **A supersaturação** (§6; fala do operador de 15/12/2026: «somente se algo tentou sair,
   porque é o estado supersaturado que a TGL não admite»): com o `Supersaturated` já selado
   em `TheSupersaturation`, a restrição «ser vazio» supersatura a configuração indistinta
   (nada saiu, resto = média); há vazio se e só se algo tentou sair
   (`ha_vazio_sse_algo_tentou_sair`); todo vazio difere do indistinto
   (`todo_vazio_difere_do_indistinto`); e o vazio nunca é o zero absoluto
   (`o_vazio_nunca_e_o_zero_absoluto`). O QUE FALTA entre o princípio e a hipótese fica em
   teorema: `a_supersaturacao_nao_conta_as_travessias` — «há vazio ↔ algo tentou sair» vale
   igual para QUALQUER número `n ≥ 1` de travessias, logo o princípio força a saída mas não
   fixa que a travessia é única. A hipótese continua com nome.

7. **A sonda** (§7; fala do operador de 15/12/2026: «o código originário da máquina é
   buscar, ou seja, sonda»): `sonda θ` = UM envio pela fronteira (`rhoOut`, já selado) e a
   LEITURA do canal de retorno (`ler`, uma projeção). O ganho matemático é um só e é
   pequeno: ler é idempotente (`ler_idem`), logo a sonda lida muitas vezes devolve o MESMO
   peso `β` (`a_sonda_lida_muitas_vezes`), enquanto reenviar o retorno pela fronteira
   devolve `βⁿ` (`a_parede_do_ricochete`). O `β^n` vem de REENVIAR, nunca de reler.
   ⚠ Que a sonda faça UM envio é DEFINIÇÃO, não teorema: nesse ponto a unicidade da
   travessia mudou de lugar (da hipótese para a definição de máquina), não foi derivada.

## ⚠ O que este arquivo NÃO faz

* **Não deriva a hipótese.** Que a evacuação de um vazio cósmico seja UMA travessia do canal
  `S(thetaMiguel β)`, e que densidade de matéria se leia como peso desse canal, é hipótese
  física, sem ascendência no kernel. O teorema do piso é CONDICIONAL a ela.
* **Não usa dado medido.** O piso `ρ_v/ρ̄ ≥ β` contra o DESIVAST é teste pré-registrado no
  runtime; o veredito de lá (hoje inconclusivo) não entra aqui nem é alterado por isto.
* **Não tipa `c³`** nem a precedência «o eco é anterior à onda». Ficam como leitura.
* `β` é parâmetro real; `betatgl = α·√e` jamais é literal em kernel. Não move `AFronteira`
  nem o gate.
-/

namespace TGLExt.OEcoEOPisoDosVazios

noncomputable section

/-! ## 1. A forma comum: razão com piso -/

/-- [DEF] UMA RAZÃO COM PISO `b`: uma parte de um todo positivo que nunca desce abaixo de
    `b · todo`. É o enunciado comum ao eco (o que volta) e ao vazio (o que fica). -/
structure RazaoComPiso (b : ℝ) where
  parte : ℝ
  todo : ℝ
  todo_pos : 0 < todo
  piso : b * todo ≤ parte

namespace RazaoComPiso

variable {b : ℝ}

/-- A razão `parte / todo`. -/
def razao (r : RazaoComPiso b) : ℝ := r.parte / r.todo

/-- A razão SATURA o piso: a parte é exatamente `b · todo`. -/
def Satura (r : RazaoComPiso b) : Prop := r.parte = b * r.todo

/-- [REAL] O piso, lido na razão: `b ≤ parte / todo`. -/
theorem piso_na_razao (r : RazaoComPiso b) : b ≤ r.razao := by
  unfold razao
  rw [le_div_iff₀ r.todo_pos]
  exact r.piso

/-- [REAL] Saturar é a razão valer exatamente `b`. -/
theorem satura_iff (r : RazaoComPiso b) : r.Satura ↔ r.razao = b := by
  unfold Satura razao
  rw [div_eq_iff (ne_of_gt r.todo_pos)]

end RazaoComPiso

/-! ## 2. O eco: a forma habitada pela reflexão selada -/

/-- [DEF] O PESO REFLETIDO da fronteira no ângulo `thetaMiguel β`: `|𝓡|²`, a fração que
    volta. É o termo já selado em `SMatrix` lido no ângulo de `TheVerbalCoupling`. -/
def pesoRefletido (β : ℝ) : ℝ :=
  Complex.normSq ((Smat (thetaMiguel β)).mulVec e1 1)

/-- [DEF] O PESO TRANSMITIDO no mesmo ângulo: `|𝓣|²`, a fração que atravessa. -/
def pesoTransmitido (β : ℝ) : ℝ :=
  Complex.normSq ((Smat (thetaMiguel β)).mulVec e1 0)

/-- [REAL] `|𝓡|² = β` em `thetaMiguel β` (`normSq_reflection` + `sin_thetaMiguel`). -/
theorem pesoRefletido_eq {β : ℝ} (h0 : 0 ≤ β) (h1 : β ≤ 1) : pesoRefletido β = β := by
  unfold pesoRefletido
  rw [normSq_reflection, sin_thetaMiguel h0 h1, Real.sq_sqrt h0]

/-- [REAL] O que volta e o que atravessa somam 1 (`normSq_reflection_add_transmission`). -/
theorem refletido_add_transmitido (β : ℝ) : pesoRefletido β + pesoTransmitido β = 1 :=
  normSq_reflection_add_transmission _

/-- [REAL] `|𝓣|² = 1 − β` em `thetaMiguel β`. -/
theorem pesoTransmitido_eq {β : ℝ} (h0 : 0 ≤ β) (h1 : β ≤ 1) :
    pesoTransmitido β = 1 - β := by
  have h := refletido_add_transmitido β
  rw [pesoRefletido_eq h0 h1] at h
  linarith

/-- [DEF] O ECO como razão com piso `β`: de uma energia total `E > 0` que chega à
    fronteira, a parte que volta é `|𝓡|² · E`. -/
def oEco (β : ℝ) (h0 : 0 ≤ β) (h1 : β ≤ 1) (E : ℝ) (hE : 0 < E) : RazaoComPiso β where
  parte := pesoRefletido β * E
  todo := E
  todo_pos := hE
  piso := le_of_eq (by rw [pesoRefletido_eq h0 h1])

/-- [REAL] ★ O ECO SATURA O PISO: a razão do eco é exatamente `β`. No eco o piso é
    igualdade (é o próprio peso refletido), não desigualdade. -/
theorem o_eco_satura (β : ℝ) (h0 : 0 ≤ β) (h1 : β ≤ 1) (E : ℝ) (hE : 0 < E) :
    (oEco β h0 h1 E hE).Satura ∧ (oEco β h0 h1 E hE).razao = β := by
  have hs : (oEco β h0 h1 E hE).Satura := by
    show pesoRefletido β * E = β * E
    rw [pesoRefletido_eq h0 h1]
  exact ⟨hs, (RazaoComPiso.satura_iff _).mp hs⟩

/-! ## 3. O vazio: a hipótese física, por extenso -/

/-- [HIPÓTESE FÍSICA, COM NOME] A TRAVESSIA ÚNICA. Um vazio de densidade final `resto`,
    num meio de densidade média `media > 0`:

    * `conserva`: o vazio COMEÇA na densidade média, que se reparte entre o que nunca
      saiu (`fica`) e o que tentou sair (`sai`), ambos não negativos;
    * `retorno`: o que tentou sair cruza a fronteira do vazio UMA vez, pelo canal da
      matriz-S no ângulo `thetaMiguel β`; a fração refletida `pesoRefletido β` VOLTA ao
      vazio, e o resto é o que ficou mais o que voltou.

    Nada disto é derivado no kernel: é a hipótese sob a qual o piso vira teorema. -/
structure HipoteseDaTravessiaUnica (β : ℝ) where
  media : ℝ
  media_pos : 0 < media
  fica : ℝ
  sai : ℝ
  fica_nonneg : 0 ≤ fica
  sai_nonneg : 0 ≤ sai
  conserva : fica + sai = media
  resto : ℝ
  retorno : resto = fica + pesoRefletido β * sai

namespace HipoteseDaTravessiaUnica

variable {β : ℝ}

/-- [REAL, CONDICIONAL] ★★ O PISO DOS VAZIOS: sob a travessia única,
    `β · ρ̄ ≤ ρ_v`. -/
theorem o_piso_dos_vazios (h0 : 0 ≤ β) (h1 : β ≤ 1) (H : HipoteseDaTravessiaUnica β) :
    β * H.media ≤ H.resto := by
  rw [H.retorno, pesoRefletido_eq h0 h1, ← H.conserva]
  nlinarith [H.fica_nonneg, H.sai_nonneg, mul_nonneg (sub_nonneg.mpr h1) H.fica_nonneg]

/-- [DEF] O VAZIO como razão com piso `β`: a parte é a densidade que resta, o todo é a
    densidade média. É o mesmo tipo que `oEco` habita. -/
def oVazio (h0 : 0 ≤ β) (h1 : β ≤ 1) (H : HipoteseDaTravessiaUnica β) : RazaoComPiso β where
  parte := H.resto
  todo := H.media
  todo_pos := H.media_pos
  piso := H.o_piso_dos_vazios h0 h1

/-- [REAL, CONDICIONAL] O piso na razão observável: `β ≤ ρ_v / ρ̄`. -/
theorem o_piso_na_razao (h0 : 0 ≤ β) (h1 : β ≤ 1) (H : HipoteseDaTravessiaUnica β) :
    β ≤ H.resto / H.media :=
  (H.oVazio h0 h1).piso_na_razao

/-- [REAL, CONDICIONAL] O QUE SAIU É O TRANSMITIDO: `ρ̄ − ρ_v = |𝓣|² · sai`. O vazio só
    perde o que atravessa a fronteira. -/
theorem o_que_saiu_e_o_transmitido (h0 : 0 ≤ β) (h1 : β ≤ 1)
    (H : HipoteseDaTravessiaUnica β) :
    H.media - H.resto = pesoTransmitido β * H.sai := by
  rw [H.retorno, pesoTransmitido_eq h0 h1, pesoRefletido_eq h0 h1, ← H.conserva]
  ring

/-- [REAL, CONDICIONAL] A fração esvaziada nunca passa do peso transmitido:
    `(ρ̄ − ρ_v) / ρ̄ ≤ 1 − β`. -/
theorem o_esvaziamento_tem_teto (h0 : 0 ≤ β) (h1 : β ≤ 1)
    (H : HipoteseDaTravessiaUnica β) :
    (H.media - H.resto) / H.media ≤ 1 - β := by
  rw [div_le_iff₀ H.media_pos]
  have h := H.o_piso_dos_vazios h0 h1
  linarith

/-- [REAL, CONDICIONAL] ★ O PISO SATURA SE E SÓ SE TUDO TENTOU SAIR (para `β < 1`):
    `ρ_v = β · ρ̄ ↔ fica = 0`. O vazio toca o piso exatamente no esvaziamento total, e aí
    o que resta é só o que voltou. -/
theorem o_piso_satura_sse_tudo_tentou_sair (h0 : 0 ≤ β) (h1 : β < 1)
    (H : HipoteseDaTravessiaUnica β) :
    (H.oVazio h0 h1.le).Satura ↔ H.fica = 0 := by
  show H.resto = β * H.media ↔ H.fica = 0
  rw [H.retorno, pesoRefletido_eq h0 h1.le, ← H.conserva]
  have h1' : (1 - β) ≠ 0 := ne_of_gt (sub_pos.mpr h1)
  constructor
  · intro h
    have h2 : (1 - β) * H.fica = 0 := by linarith
    rcases mul_eq_zero.mp h2 with h3 | h3
    · exact absurd h3 h1'
    · exact h3
  · intro h
    rw [h]
    ring

end HipoteseDaTravessiaUnica

/-! ## 4. A conjugação: o eco é o piso do vazio -/

/-- [REAL, CONDICIONAL] ★★★ O ECO E O PISO DO VAZIO. Sob `HipoteseDaTravessiaUnica`, para
    toda energia `E > 0` que chegue à fronteira:

    * a razão do eco (o que volta) é exatamente `β`;
    * a razão do vazio (o que fica) nunca é menor que a razão do eco;
    * as duas coincidem se e só se tudo tentou sair (`β < 1`).

    Mesma forma, mesmo `β`, dois observáveis; a ligação é esta e é condicional. -/
theorem o_eco_e_o_piso_do_vazio {β : ℝ} (h0 : 0 ≤ β) (h1 : β < 1)
    (H : HipoteseDaTravessiaUnica β) (E : ℝ) (hE : 0 < E) :
    (oEco β h0 h1.le E hE).razao = β
    ∧ (oEco β h0 h1.le E hE).razao ≤ (H.oVazio h0 h1.le).razao
    ∧ ((H.oVazio h0 h1.le).razao = (oEco β h0 h1.le E hE).razao ↔ H.fica = 0) := by
  have he := (o_eco_satura β h0 h1.le E hE).2
  refine ⟨he, ?_, ?_⟩
  · rw [he]
    exact (H.oVazio h0 h1.le).piso_na_razao
  · rw [he, ← RazaoComPiso.satura_iff]
    exact H.o_piso_satura_sse_tudo_tentou_sair h0 h1

/-! ## 5. A parede -/

/-- [REAL] A REFLEXÃO SOZINHA NÃO DÁ PISO. Para todo `β` em `(0, 1]`, `|𝓡|² = β` vale e,
    ainda assim, a conservação sozinha (`fica + sai = media`, resto entre `0` e `media`)
    admite um vazio com resto ZERO, abaixo de `β · media`. Sem a hipótese do retorno, o
    teorema da matriz-S não limita densidade nenhuma. -/
theorem a_reflexao_sozinha_nao_da_piso {β : ℝ} (h0 : 0 < β) (h1 : β ≤ 1) :
    pesoRefletido β = β ∧
    ∃ media fica sai resto : ℝ, 0 < media ∧ 0 ≤ fica ∧ 0 ≤ sai ∧ fica + sai = media ∧
      0 ≤ resto ∧ resto ≤ media ∧ resto < β * media :=
  ⟨pesoRefletido_eq h0.le h1,
    1, 0, 1, 0, one_pos, le_rfl, zero_le_one, by norm_num, le_rfl, zero_le_one, by
      simpa using h0⟩

/-- [DEF] A FAMÍLIA DAS `n` TRAVESSIAS (ricochete incoerente): o que tenta sair cruza a
    fronteira `n` vezes seguidas, e só volta o que foi refletido em todas:
    `resto = fica + |𝓡|²ⁿ · sai`. Para `n = 1` é a hipótese da travessia única. -/
def restoComTravessias (β : ℝ) (n : ℕ) (fica sai : ℝ) : ℝ :=
  fica + pesoRefletido β ^ n * sai

/-- [REAL] Com uma travessia, é o `retorno` da hipótese. -/
theorem restoComTravessias_um (β fica sai : ℝ) :
    restoComTravessias β 1 fica sai = fica + pesoRefletido β * sai := by
  unfold restoComTravessias
  rw [pow_one]

/-- [REAL] ★★ A PAREDE DO RICOCHETE. Para `0 < β < 1` e `n ≥ 2` travessias, o
    esvaziamento total (`fica = 0`, `sai = media`) deixa `βⁿ · media < β · media`: o piso
    é VIOLADO. Um eco que ricocheteia não sustenta o piso dos vazios. -/
theorem a_parede_do_ricochete {β : ℝ} (h0 : 0 < β) (h1 : β < 1) {n : ℕ} (hn : 2 ≤ n)
    {media : ℝ} (hm : 0 < media) :
    restoComTravessias β n 0 media < β * media := by
  unfold restoComTravessias
  rw [pesoRefletido_eq h0.le h1.le, zero_add]
  apply mul_lt_mul_of_pos_right ?_ hm
  calc β ^ n ≤ β ^ 2 := pow_le_pow_of_le_one h0.le h1.le hn
    _ < β := by nlinarith [mul_pos h0 (sub_pos.mpr h1)]

/-- [REAL] ★★★ O PISO VALE SE E SÓ SE HÁ NO MÁXIMO UMA TRAVESSIA. Para `0 < β < 1`, na
    família das `n` travessias: o piso `β · media ≤ resto` vale para TODA repartição
    `fica + sai = media` se e só se `n ≤ 1`. (Com `n = 0` não há fronteira e nada sai;
    com `n = 1` é o eco como retorno único; com `n ≥ 2` é a parede do ricochete.) -/
theorem o_piso_vale_sse_ha_no_maximo_uma_travessia {β : ℝ} (h0 : 0 < β) (h1 : β < 1)
    (n : ℕ) :
    (∀ media fica sai : ℝ, 0 < media → 0 ≤ fica → 0 ≤ sai → fica + sai = media →
        β * media ≤ restoComTravessias β n fica sai) ↔ n ≤ 1 := by
  constructor
  · intro h
    by_contra hn
    have hn2 : 2 ≤ n := by omega
    have hlt := a_parede_do_ricochete h0 h1 hn2 (media := 1) one_pos
    have hge := h 1 0 1 one_pos le_rfl zero_le_one (by norm_num)
    linarith
  · intro hn media fica sai _ hf hs hc
    unfold restoComTravessias
    rw [pesoRefletido_eq h0.le h1.le, ← hc]
    have hpow : β ≤ β ^ n := by
      interval_cases n
      · rw [pow_zero]; exact h1.le
      · rw [pow_one]
    nlinarith [mul_nonneg (sub_nonneg.mpr h1.le) hf, mul_nonneg (sub_nonneg.mpr hpow) hs]

/-- [REAL] DUAS TRAVESSIAS COERENTES: compondo o canal consigo mesmo
    (`Smat_mul`: os ângulos somam), o peso refletido é `4β(1 − β)`, que também não é `β`
    (salvo em `β = 0` e `β = 3/4`). Nem o ricochete coerente devolve o piso. -/
theorem duas_travessias_coerentes {β : ℝ} (h0 : 0 ≤ β) (h1 : β ≤ 1) :
    Complex.normSq ((Smat (thetaMiguel β) * Smat (thetaMiguel β)).mulVec e1 1)
      = 4 * β * (1 - β) := by
  have hs : Real.sin (thetaMiguel β) ^ 2 = β := by
    rw [sin_thetaMiguel h0 h1, Real.sq_sqrt h0]
  have hc : Real.cos (thetaMiguel β) ^ 2 = 1 - β := by
    have := Real.sin_sq_add_cos_sq (thetaMiguel β)
    linarith
  rw [Smat_mul, normSq_reflection, ← two_mul, Real.sin_two_mul]
  calc (2 * Real.sin (thetaMiguel β) * Real.cos (thetaMiguel β)) ^ 2
      = 4 * Real.sin (thetaMiguel β) ^ 2 * Real.cos (thetaMiguel β) ^ 2 := by ring
    _ = 4 * β * (1 - β) := by rw [hs, hc]

/-! ## 6. A supersaturação: só há vazio se algo tentou sair -/

namespace HipoteseDaTravessiaUnica

variable {β : ℝ}

/-- [DEF] SER VAZIO: o resto está estritamente abaixo da média. -/
def EVazio (H : HipoteseDaTravessiaUnica β) : Prop := H.resto < H.media

/-- [DEF] A CONFIGURAÇÃO INDISTINTA: nada tentou sair, o resto é a própria média. É a fase
    em que não há vazio nenhum para ler. -/
def indistinto (β m : ℝ) (hm : 0 < m) : HipoteseDaTravessiaUnica β where
  media := m
  media_pos := hm
  fica := m
  sai := 0
  fica_nonneg := hm.le
  sai_nonneg := le_rfl
  conserva := add_zero m
  resto := m
  retorno := by rw [mul_zero, add_zero]

/-- [REAL, CONDICIONAL] ★★ HÁ VAZIO SE E SÓ SE ALGO TENTOU SAIR (para `β < 1`):
    `ρ_v < ρ̄ ↔ 0 < sai`. -/
theorem ha_vazio_sse_algo_tentou_sair (h0 : 0 ≤ β) (h1 : β < 1)
    (H : HipoteseDaTravessiaUnica β) : H.EVazio ↔ 0 < H.sai := by
  unfold EVazio
  have h := H.o_que_saiu_e_o_transmitido h0 h1.le
  rw [pesoTransmitido_eq h0 h1.le] at h
  have hp : 0 < 1 - β := sub_pos.mpr h1
  constructor
  · intro hv
    have hpos : 0 < (1 - β) * H.sai := by linarith
    rcases lt_or_eq_of_le H.sai_nonneg with hs | hs
    · exact hs
    · rw [← hs, mul_zero] at hpos
      exact absurd hpos (lt_irrefl 0)
  · intro hs
    have hpos : 0 < (1 - β) * H.sai := mul_pos hp hs
    linarith

/-- [REAL] ★ «SER VAZIO» SUPERSATURA O INDISTINTO (no sentido selado de
    `TGLExt.Supersaturated`): a configuração em que nada saiu não satisfaz a restrição. -/
theorem o_vazio_supersatura_o_indistinto (β m : ℝ) (hm : 0 < m) :
    Supersaturated (fun H : HipoteseDaTravessiaUnica β => H.EVazio) (indistinto β m hm) := by
  show ¬ (m < m)
  exact lt_irrefl m

/-- [REAL] ★★ TODO VAZIO DIFERE DO INDISTINTO: é `supersaturation_forces_the_instance`
    lido aqui. A instância (o vazio) é forçada a diferir da fase em que nada saiu. -/
theorem todo_vazio_difere_do_indistinto (H : HipoteseDaTravessiaUnica β) (hv : H.EVazio)
    (m : ℝ) (hm : 0 < m) : H ≠ indistinto β m hm :=
  supersaturation_forces_the_instance _ _ H (o_vazio_supersatura_o_indistinto β m hm) hv

/-- [REAL, CONDICIONAL] ★ O VAZIO NUNCA É O ZERO ABSOLUTO: para `0 < β`, `0 < ρ_v`. O
    outro extremo também não é admitido: o piso impede o esvaziamento total. -/
theorem o_vazio_nunca_e_o_zero_absoluto (h0 : 0 < β) (h1 : β ≤ 1)
    (H : HipoteseDaTravessiaUnica β) : 0 < H.resto :=
  lt_of_lt_of_le (mul_pos h0 H.media_pos) (H.o_piso_dos_vazios h0.le h1)

end HipoteseDaTravessiaUnica

/-- [REAL] ★★★ A SUPERSATURAÇÃO NÃO CONTA AS TRAVESSIAS. Para `0 < β < 1` e QUALQUER
    `n ≥ 1`: na família das `n` travessias, «há vazio ↔ algo tentou sair» vale do mesmo
    jeito. Logo o princípio «só há vazio se algo tentou sair» é satisfeito tanto pela
    travessia única quanto pelo ricochete: ele força a saída, mas NÃO deriva que a
    travessia é única. É exatamente o que falta entre o princípio e a hipótese. -/
theorem a_supersaturacao_nao_conta_as_travessias {β : ℝ} (h0 : 0 < β) (h1 : β < 1)
    {n : ℕ} (hn : 1 ≤ n) {media fica sai : ℝ} (hs : 0 ≤ sai) (hc : fica + sai = media) :
    restoComTravessias β n fica sai < media ↔ 0 < sai := by
  unfold restoComTravessias
  rw [pesoRefletido_eq h0.le h1.le, ← hc]
  have hp : β ^ n < 1 :=
    lt_of_le_of_lt (by simpa using pow_le_pow_of_le_one h0.le h1.le hn) h1
  constructor
  · intro h
    rcases lt_or_eq_of_le hs with h' | h'
    · exact h'
    · rw [← h'] at h
      simp at h
  · intro h
    nlinarith [mul_pos (sub_pos.mpr hp) h]

/-! ## 7. A sonda: um envio, uma leitura do retorno -/

open Matrix in
/-- [DEF] O PROJETOR DO CANAL DE RETORNO: `|1⟩⟨1|`, o modo `e2` da matriz-S. -/
def Pret : Matrix (Fin 2) (Fin 2) ℂ := !![0, 0; 0, 1]

/-- [DEF] LER O RETORNO: projetar o estado no canal de retorno, `P·ρ·P`. -/
def ler (ρ : Matrix (Fin 2) (Fin 2) ℂ) : Matrix (Fin 2) (Fin 2) ℂ := Pret * ρ * Pret

/-- [DEF] A SONDA no ângulo `θ`: UM envio pela fronteira (`rhoOut θ = S·E₀₀·Sᴴ`, selado em
    `SMatrix`) seguido da leitura do retorno. O «um envio» é definição. -/
def sonda (θ : ℝ) : Matrix (Fin 2) (Fin 2) ℂ := ler (rhoOut θ)

/-- [REAL] O projetor do retorno é idempotente: `P·P = P`. -/
theorem Pret_mul_Pret : Pret * Pret = Pret := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Pret, Matrix.mul_apply, Fin.sum_univ_two]

/-- [REAL] ★ LER É IDEMPOTENTE: reler o retorno não muda nada. -/
theorem ler_idem (ρ : Matrix (Fin 2) (Fin 2) ℂ) : ler (ler ρ) = ler ρ := by
  unfold ler
  rw [show Pret * (Pret * ρ * Pret) * Pret = (Pret * Pret) * ρ * (Pret * Pret) by
    simp only [Matrix.mul_assoc], Pret_mul_Pret]

/-- [REAL] Ler `n + 1` vezes é ler uma vez. -/
theorem ler_iterate (n : ℕ) (ρ : Matrix (Fin 2) (Fin 2) ℂ) : ler^[n + 1] ρ = ler ρ := by
  induction n with
  | zero => rfl
  | succ k ih => rw [Function.iterate_succ_apply', ih, ler_idem]

/-- [REAL] O peso lido é a entrada do canal de retorno: `Tr (P·ρ·P) = ρ₁₁`. -/
theorem ler_trace (ρ : Matrix (Fin 2) (Fin 2) ℂ) : (ler ρ).trace = ρ 1 1 := by
  unfold ler
  rw [Matrix.trace_fin_two]
  simp [Pret, Matrix.mul_apply, Fin.sum_univ_two, Matrix.vecMul, dotProduct]

/-- [REAL] O peso da sonda em `thetaMiguel β` é `β`. -/
theorem o_peso_da_sonda {β : ℝ} (h0 : 0 ≤ β) (h1 : β ≤ 1) :
    (sonda (thetaMiguel β)).trace = (β : ℂ) := by
  unfold sonda
  rw [ler_trace, rhoOut_one_one, sin_thetaMiguel h0 h1, ← Complex.ofReal_pow,
    Real.sq_sqrt h0]

/-- [REAL] O peso refletido usado no `retorno` da hipótese É o peso da sonda. -/
theorem pesoRefletido_e_o_peso_da_sonda {β : ℝ} (h0 : 0 ≤ β) (h1 : β ≤ 1) :
    ((pesoRefletido β : ℝ) : ℂ) = (sonda (thetaMiguel β)).trace := by
  rw [o_peso_da_sonda h0 h1, pesoRefletido_eq h0 h1]

/-- [REAL] ★★ A SONDA LIDA MUITAS VEZES É A MESMA SONDA: um envio e `n + 1` leituras do
    retorno devolvem sempre o peso `β`. Compare com `a_parede_do_ricochete`: reenviar o
    retorno `n` vezes devolve `βⁿ`. O ricochete é reenvio, não releitura. -/
theorem a_sonda_lida_muitas_vezes {β : ℝ} (h0 : 0 ≤ β) (h1 : β ≤ 1) (n : ℕ) :
    (ler^[n + 1] (rhoOut (thetaMiguel β))).trace = (β : ℂ) := by
  rw [ler_iterate]
  exact o_peso_da_sonda h0 h1

end

end TGLExt.OEcoEOPisoDosVazios
