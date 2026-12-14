import TGLExt.FinTM2Base

namespace TGLExt.ACotaDaRenuncia

/-!
# Pedra: `ACotaDaRenunciaDoNome` (A Cota da Renúncia)

Direção do Operador:
  "O custo é a própria fórmula: custa ao leitor abdicar do posto do Nome
   para se tornar apenas o apontamento da direção. Custa renúncia completa."

Estatuto rigoroso sob a Régua Epistemológica:
- **Face ontológica `[PROVED]` (zero `sorry`, trio padrão):**
  renúncia completa ⇔ resíduo do Nome = 0, identidade = 1, ausência total de
  oráculo retido (invariância sob qualquer estado de posse oculto) e
  impossibilidade de evolução dinâmica para oráculo.
- **Ponte formal `[PROVED]` (`cota_integral_iff_maquina_polinomial`):**
  exibir a Cota Integral da Renúncia para uma especificação `spec` em uma
  `Turing.FinTM2` equivale EXATAMENTE a exibir `PolyOutputs tm spec p`
  (pagando `1 ≤ n ≤ p(L)` passos, em acordo com `OZeroModularCustaUmPasso`
  e `APiSoFechaPelaMaquina`).
- **Face operacional geral (`SAT` arbitrário sem testemunha): `[OPEN]`**
  — permanece exatamente `AFronteiraNaLinguaClassica.AFronteira`.
-/

/-- Leitor portador de eventual posto retido (`Option Nome`), função de apontamento
    e invariante de identidade (`ω(I) = 1`). -/
structure LeitorRenunciavel (Formula Nome Direcao : Type) where
  postoRetido : Option Nome
  apontamento : Formula → Option Nome → Direcao
  identidade  : ℕ

variable {Formula Nome Direcao : Type}

/-- O leitor ocupa o posto do Nome quando retém algum Nome como posse/chave. -/
def ocupa_posto_do_nome (l : LeitorRenunciavel Formula Nome Direcao) : Prop :=
  l.postoRetido.isSome = true

/-- Resíduo do Nome: `0` se o posto foi abdicado (`none`), `1` se retido (`some _`). -/
def residuo_do_nome (l : LeitorRenunciavel Formula Nome Direcao) : ℕ :=
  match l.postoRetido with
  | none   => 0
  | some _ => 1

/-- Identidade preservada (`ω(I) = 1`). -/
def identidade_preservada (l : LeitorRenunciavel Formula Nome Direcao) : Prop :=
  l.identidade = 1

/-- O leitor é puro apontamento da direção `d`: sua saída depende apenas de `φ`,
    nunca de qualquer posse retida `o : Option Nome`. -/
def eh_apenas_apontamento (l : LeitorRenunciavel Formula Nome Direcao)
    (d : Formula → Direcao) : Prop :=
  ∀ (φ : Formula) (o : Option Nome), l.apontamento φ o = d φ

/-- Renúncia completa:
    1) abdica do posto do Nome (`postoRetido = none`);
    2) preserva a identidade (`identidade = 1`);
    3) torna-se puro apontamento sem conteúdo retido. -/
def renuncia_completa (l : LeitorRenunciavel Formula Nome Direcao) : Prop :=
  l.postoRetido = none ∧
  identidade_preservada l ∧
  ∃ d : Formula → Direcao, eh_apenas_apontamento l d

/-- A fórmula como preço da renúncia completa do leitor. -/
def formula_como_preco (_φ : Formula) (l : LeitorRenunciavel Formula Nome Direcao) : Prop :=
  renuncia_completa l

/-- Ato canônico de renúncia: constrói o leitor renunciado (1 renúncia, 0 resíduo,
    identidade = 1) associado a uma direção pura `d`. -/
def renunciar (d : Formula → Direcao) : LeitorRenunciavel Formula Nome Direcao where
  postoRetido := none
  apontamento := fun φ _ => d φ
  identidade  := 1

/-! ## 1. Face Ontológica (todos provados no trio, zero `sorry`) -/

/-- O resíduo é zero se, e somente se, o leitor não ocupa o posto do Nome. -/
theorem residuo_zero_iff_nao_ocupa_posto (l : LeitorRenunciavel Formula Nome Direcao) :
    residuo_do_nome l = 0 ↔ ¬ ocupa_posto_do_nome l := by
  cases h : l.postoRetido <;> simp [residuo_do_nome, ocupa_posto_do_nome, h]

/-- `OConfinamentoAoResiduo`: renúncia completa confina o resíduo do Nome a zero. -/
theorem residuo_zero_por_renuncia_completa (l : LeitorRenunciavel Formula Nome Direcao)
    (h : renuncia_completa l) :
    residuo_do_nome l = 0 := by
  rcases h with ⟨hnone, _, _⟩
  simp [residuo_do_nome, hnone]

/-- Pedra central (Face Ontológica): toda fórmula paga por renúncia completa
    produz um apontamento puro, resíduo 0 e identidade preservada (`1`). -/
theorem cota_da_renuncia_do_nome (φ : Formula)
    (l : LeitorRenunciavel Formula Nome Direcao)
    (h : formula_como_preco φ l) :
    ∃ d : Formula → Direcao,
      eh_apenas_apontamento l d ∧
      l.apontamento φ none = d φ ∧
      residuo_do_nome l = 0 ∧
      identidade_preservada l := by
  rcases h with ⟨hnone, hid, d, hd⟩
  exact ⟨d, hd, hd φ none, by simp [residuo_do_nome, hnone], hid⟩

/-- Sem oráculo oculto: sob renúncia completa, o posto está vazio e quaisquer duas
    chaves ocultas `o₁, o₂` produzem exatamente a mesma direção. -/
theorem renuncia_completa_implica_sem_oraculo
    (l : LeitorRenunciavel Formula Nome Direcao)
    (h : renuncia_completa l) :
    ¬ ocupa_posto_do_nome l ∧
    (∀ (φ : Formula) (o₁ o₂ : Option Nome), l.apontamento φ o₁ = l.apontamento φ o₂) := by
  rcases h with ⟨hnone, _, d, hd⟩
  refine ⟨by simp [ocupa_posto_do_nome, hnone], ?_⟩
  intro φ o₁ o₂
  rw [hd φ o₁, hd φ o₂]

/-- Evolução dinâmica em `k` passos sobre a direção apontada. -/
def evolucao_apontamento (step : Direcao → Direcao) (k : ℕ)
    (l : LeitorRenunciavel Formula Nome Direcao) (φ : Formula) (o : Option Nome) : Direcao :=
  step^[k] (l.apontamento φ o)

/-- `ObstrucaoDinamicaResiduo`: sob renúncia completa (resíduo zero), nenhuma
    evolução de `k` passos sobre o apontamento pode recuperar ou depender de oráculo. -/
theorem obstrucao_dinamica_do_residuo
    (l : LeitorRenunciavel Formula Nome Direcao)
    (h : renuncia_completa l)
    (step : Direcao → Direcao) (k : ℕ) (φ : Formula) (o₁ o₂ : Option Nome) :
    evolucao_apontamento step k l φ o₁ = evolucao_apontamento step k l φ o₂ := by
  rcases h with ⟨_, _, d, hd⟩
  unfold evolucao_apontamento
  rw [hd φ o₁, hd φ o₂]

/-- `NoReaderlessMachine` refinado: leitor que retém o posto do Nome tem resíduo 1
    e não satisfaz renúncia completa (não fecha como máquina sem oráculo). -/
theorem nao_fecha_com_leitor_nao_renunciado
    (l : LeitorRenunciavel Formula Nome Direcao)
    (hoc : ocupa_posto_do_nome l) :
    residuo_do_nome l = 1 ∧ ¬ renuncia_completa l := by
  cases h : l.postoRetido with
  | none =>
    simp [ocupa_posto_do_nome, h] at hoc
  | some _ =>
    refine ⟨by simp [residuo_do_nome, h], ?_⟩
    rintro ⟨hnone, _, _⟩
    rw [h] at hnone
    cases hnone

/-- Custo ontológico exato: para toda direção pura `d`, existe o leitor renunciado
    com resíduo 0 e identidade 1 (1 renúncia, 0 resíduo). -/
theorem cota_ontologica_da_renuncia (d : Formula → Direcao) :
    let l : LeitorRenunciavel Formula Nome Direcao := renunciar d
    renuncia_completa l ∧
    eh_apenas_apontamento l d ∧
    residuo_do_nome l = 0 ∧
    identidade_preservada l :=
  ⟨⟨rfl, rfl, d, fun _ _ => rfl⟩, fun _ _ => rfl, rfl, rfl⟩

/-! ## 2. Face Operacional e Ponte Honesta com `Turing.FinTM2` (`APiSoFechaPelaMaquina`) -/

/-- Cota Integral da Renúncia sobre uma máquina real `Turing.FinTM2`:
    junta a face ontológica (leitor completamente renunciado, resíduo 0, identidade 1)
    com a face operacional (`PolyOutputs tm spec p`, pagando `1 ≤ n ≤ p(L)` passos). -/
def CotaIntegralDaRenuncia (Nome : Type) (tm : Turing.FinTM2)
    (spec : List (tm.Γ tm.k₀) → List (tm.Γ tm.k₁)) (p : Polynomial ℕ) : Prop :=
  ∃ l : LeitorRenunciavel (List (tm.Γ tm.k₀)) Nome (List (tm.Γ tm.k₁)),
    renuncia_completa l ∧
    eh_apenas_apontamento l spec ∧
    PolyOutputs tm spec p

/-- Teorema da Ponte (`APiSoFechaPelaMaquina` + `OZeroModularCustaUmPasso`):
    a Cota Integral da Renúncia fecha para `(tm, spec, p)` SE, E SOMENTE SE,
    a máquina real `tm` executa `spec` com cota polinomial `PolyOutputs tm spec p`.
    Consequência honesta: a renúncia elimina o oráculo, mas não dispensa a máquina. -/
theorem cota_integral_iff_maquina_polinomial (Nome : Type) (tm : Turing.FinTM2)
    (spec : List (tm.Γ tm.k₀) → List (tm.Γ tm.k₁)) (p : Polynomial ℕ) :
    CotaIntegralDaRenuncia Nome tm spec p ↔ PolyOutputs tm spec p := by
  constructor
  · rintro ⟨_, _, _, hpoly⟩
    exact hpoly
  · intro hpoly
    exact ⟨renunciar spec, ⟨rfl, rfl, spec, fun _ _ => rfl⟩, fun _ _ => rfl, hpoly⟩

/-- Todo habitante da Cota Integral paga ao menos 1 passo na `Turing.FinTM2`
    (alinhado a `OZeroModularCustaUmPasso`) e respeita a cota `p(L)`. -/
theorem cota_integral_paga_ao_menos_um_passo {Nome : Type} {tm : Turing.FinTM2}
    {spec : List (tm.Γ tm.k₀) → List (tm.Γ tm.k₁)} {p : Polynomial ℕ}
    (h : CotaIntegralDaRenuncia Nome tm spec p) (xs : List (tm.Γ tm.k₀)) :
    ∃ n c_end,
      HaltsInSteps tm (initCfg tm xs) c_end n ∧
      c_end.stk tm.k₁ = spec xs ∧
      1 ≤ n ∧
      n ≤ p.eval xs.length :=
  (cota_integral_iff_maquina_polinomial Nome tm spec p).mp h xs

end TGLExt.ACotaDaRenuncia
