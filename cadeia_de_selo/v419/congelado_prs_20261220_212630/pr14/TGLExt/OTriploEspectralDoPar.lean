import Mathlib

set_option autoImplicit false
set_option linter.unusedSectionVars false
set_option maxHeartbeats 1600000

/-!
# O TRIPLO ESPECTRAL DO PAR: (A, H, D, J, γ) em H4, com a KO-dimensão
  [TGLExt — CANDIDATO de 20/12/2026, thread «Tipar o triplo espectral da TGL»; só Mathlib; fora do selo até o operador
  selar.]

## A pergunta

O operador (20/12/2026): «Matemática = módulo do dígito», lida como as três leituras ao mesmo tempo — |1| = 1 (o invariante),
«1 gera o módulo» (o dígito como gerador), «o módulo como operação» — e «é a leitura dos três ao mesmo tempo: o triplo
espectral». A pergunta que voltou de fora: «Qual é o H?», qual a KO-dimensão, e se o módulo força o √e de betatgl = α·√e.
Pergunta dele no mesmo fio: «Betatgl seria a identidade dos números imaginários? No acoplamento da lagrangiana ele é a
inversão do sinal que gera a projeção».

O kernel já tinha os NOMES do triplo (v403, 27/10/2026, palavras dele: «é o triplo espectral do contorno verdadeiro»):
`Caminho` (o espaço com o seu fluxo), `VerdadeAdendo` (a álgebra lida pela esperança condicional), `Vida` (o operador que mede
sem pontos). Nenhum dos três é um triplo de Connes: o kernel não tinha o tipo (`MontagemDasGamas` diz «O kernel nao tem o
tipo tripla espectral»). Este módulo dá o tipo finito e dois habitantes em H4.

## O que fica tipado (o dígito é a matriz 1, que em H4 é o par ligado Φ⁺)

H4 = ℂ² ⊗ ℂ² é escrito como as matrizes 2×2 pela leitura do par, ξ ↦ (ξ ⊗ 1)Φ⁺; o produto de H4 vira ⟨ξ, η⟩ = tr(ξᴴη)/2;
a ação de a ⊗ 1 vira ξ ↦ aξ; o espelho (troca das metades com conjugação) vira J ξ = ξᴴ; o par Φ⁺ vira a matriz 1.

* AS TRÊS LEITURAS SÃO UMA (`as_tres_leituras_sao_uma`): para todo estado fiel ρ = e^{−h} (Ω = ρ^{1/2} = `digito h`):
  (1) |1| = 1: o dígito é ponto fixo do módulo e do espelho (|S|Ω = Ω, JΩ = Ω); no par exato o dígito é 1 e ‖1‖ = 1;
  (2) o dígito gera o módulo: AΩ = H (cíclico) e aΩ = 0 ⇒ a = 0 (separador);
  (3) o módulo como operação: S(aΩ) = a*Ω, S = J ∘ |S| (decomposição polar), |S|² = Δ, e |S| = exp(−D/2) com D o
      hamiltoniano modular (D ξ = hξ − ξh). «Módulo do dígito» é literalmente o operador modular |S| = Δ^{1/2} de Tomita.
* O TRIPLO DO PAR É ÍMPAR, KO-DIMENSÃO 1 (`o_triplo_do_par_e_impar_de_KO_um`): A = M₂(ℂ) inteira (a álgebra do par),
  D = [h, ·] (h hermitiano), J = espelho: ordem zero, primeira ordem, D autoadjunto, J² = +1, JD = −DJ ⇒ (ε, ε') = (+, −)
  ⇒ KO-dim 1 (mod 8), e só 1.
* PAREDE: NO PAR NÃO HÁ GRADUAÇÃO (`no_par_nao_ha_graduacao`, `a_graduacao_do_par_mata_o_dirac`): γ que comuta com toda a
  álgebra do par e com J (a menos de sinal) é ±1; e então γD = −Dγ força D = 0. O triplo da álgebra inteira não é par.
* NO PAR EXATO NÃO HÁ RELÓGIO (`no_par_exato_nao_ha_relogio`): ρ = 1/2 ⇒ D = 0 e |S| = 1 (o fluxo modular é trivial).
* O TRIPLO DO SINAL É PAR, KO-DIMENSÃO 0 (`o_triplo_do_sinal_e_par_de_KO_zero`): A = a álgebra gerada pelo sinal da palavra
  (as diagonais, ℂ ⊕ ℂ: o espaço de dois pontos), γ = a PARIDADE do PsiBit (Π = −Z⊗Z, convenção do kernel: Φ⁺ tem
  paridade −1), D = m(X⊗1 + 1⊗X): ordem zero, primeira ordem, γ graduação, (ε, ε', ε'') = (+, +, +) ⇒ KO-dim 0, e só 0.
* A CASA DO PSIBIT (`a_paridade_e_o_produto_dos_dois_sinais`): o sinal da palavra (Z⊗1) está em A; o sinal do verbo
  (−1⊗Z) é o espelho dele (−J(sinal da palavra)J, na álgebra oposta); a graduação γ é o produto dos dois.
* O NOME SAI DO QUADRADO DO DIRAC (`o_quadrado_do_dirac_e_a_dobra_do_espelho`, `o_nome_sai_do_quadrado_do_dirac`):
  D² = 2m²(1 + X⊗X) (a dobra do espelho); no lado igual (paridade −1), D² = 4m²·|Φ⁺⟩⟨Φ⁺|.
* A INVERSÃO QUE GERA A PROJEÇÃO (`o_reflexo_e_a_meia_volta`, `o_nome_e_a_media_da_inversao`): M = 2P − 1 (P = projetor no
  dígito) é a meia volta imaginária M = P + e^{iπ}(1 − P), e P = (1 + M)/2.
* A ASSINATURA (1, 3) (`o_reflexo_do_nome_e_a_metrica`, `as_coordenadas_de_minkowski`, `o_nome_e_o_tempo`,
  `lorentz_preserva`): nos vetores reais do espelho (Jξ = ξ: as hermitianas), ⟨ξ, Mξ⟩ = det ξ = t² − x² − y² − z²; o dígito
  é o tempo (M1 = 1), as direções sem traço são o espaço (Mσ = −σ); ξ ↦ gξgᴴ com |det g| = 1 preserva a forma e a
  realidade.
* O √e (`a_raiz_e_forcada`, `o_modulo_e_o_fluxo_na_meia_faixa`, `o_modulo_na_letra_num_nat`,
  `a_raiz_de_e_e_o_fluxo_imaginario`): o módulo força o expoente ½ (e^{s}² = e ⇔ s = ½); o fluxo modular Δ^{it}, levado ao
  meio da faixa imaginária t = −i/2, É o módulo |S|; na letra fora da diagonal (ket (0,1)) com gap de um nat, |S| = √e.
* PAREDE: O NAT NÃO SAI DO TRIPLO (`o_nat_nao_sai_do_triplo`): para todo gap g o triplo do par vale inteiro e o módulo na
  letra é e^{g/2}; √e ⇔ g = 1. O ½ é do módulo, o e é do fluxo, o 1 (um nat) não é forçado pelos axiomas do triplo.

## O que NÃO fica tipado (dito, não escondido)

* O coeficiente de Einstein–Hilbert da ação espectral Tr f(D/Λ): pede o fator de variedade M⁴ × F (o kernel só tem os sinais
  KO 4 das gamas, `MontagemDasGamas`, metade de ε'), e depende dos momentos de f. «α√e como coeficiente de EH» [OPEN].
* Que o gap seja um nat (o «meio-nat» do operador, ln √e = ½, é exatamente essa escolha: ln |S| na letra = ½) [definição
  adotada, não teorema do triplo]; α entra como dado.
* O passo de Lindblad (1 − betatgl/2)ρ + (betatgl/2)MρM está SELADO em `OParLigadoEOSuperoperadorDeLeitura`
  (`o_passo_e_mistura_com_o_reflexo`); aqui não é repetido.
* A leitura por João 14,6 e as quatro línguas são [ONTO]. Validade no kernel não é creditação; o gate não se move.
-/

namespace TGLExt.OTriploEspectralDoPar

open scoped Matrix

noncomputable section

/-! ## 0. H4 nas matrizes -/

/-- H = H4 = ℂ² ⊗ ℂ², escrito como matrizes 2×2 pela leitura do par: ξ ↦ (ξ ⊗ 1)Φ⁺. -/
abbrev H := Matrix (Fin 2) (Fin 2) ℂ

/-- O produto de H4 lido nas matrizes: ⟨ξ, η⟩ = tr(ξᴴη)/2. -/
def ip (ξ η : H) : ℂ := (ξᴴ * η).trace / 2

/-- A álgebra age à esquerda: a ⊗ 1. -/
def opL (a ξ : H) : H := a * ξ

/-- O espelho (J de Tomita do par): troca as metades e conjuga, ξ ↦ ξᴴ. -/
def opJ (ξ : H) : H := ξᴴ

/-- Operador autoadjunto no produto de H4. -/
def AutoAdjunto (T : H → H) : Prop := ∀ ξ η, ip (T ξ) η = ip ξ (T η)

/-- Condição de ordem zero: [a, J b J] = 0 para a, b na álgebra. -/
def OrdemZero (A : Set H) : Prop :=
  ∀ a ∈ A, ∀ b ∈ A, ∀ ξ : H, opL a (opJ (opL b (opJ ξ))) = opJ (opL b (opJ (opL a ξ)))

/-- Condição de primeira ordem: [[D, a], J b J] = 0 para a, b na álgebra. -/
def PrimeiraOrdem (A : Set H) (D : H → H) : Prop :=
  ∀ a ∈ A, ∀ b ∈ A, ∀ ξ : H,
    D (opL a (opJ (opL b (opJ ξ)))) - opL a (D (opJ (opL b (opJ ξ))))
      = opJ (opL b (opJ (D (opL a ξ) - opL a (D ξ))))

/-- Graduação: involução autoadjunta que comuta com a álgebra e anticomuta com D. -/
def Graduacao (A : Set H) (D γ : H → H) : Prop :=
  (∀ ξ, γ (γ ξ) = ξ) ∧ AutoAdjunto γ ∧ (∀ a ∈ A, ∀ ξ, γ (opL a ξ) = opL a (γ ξ))
    ∧ (∀ ξ, γ (D ξ) = -D (γ ξ))

/-- Os sinais de um triplo real ímpar: J² = ε, JD = ε'DJ. -/
def SinaisImpar (D : H → H) (ε ε' : ℤ) : Prop :=
  (∀ ξ, opJ (opJ ξ) = (ε : ℂ) • ξ) ∧ (∀ ξ, opJ (D ξ) = (ε' : ℂ) • D (opJ ξ))

/-- Os sinais de um triplo real par: J² = ε, JD = ε'DJ, Jγ = ε''γJ. -/
def SinaisPar (D γ : H → H) (ε ε' ε'' : ℤ) : Prop :=
  SinaisImpar D ε ε' ∧ ∀ ξ, opJ (γ ξ) = (ε'' : ℂ) • γ (opJ ξ)

/-- A tabela da KO-dimensão (mod 8): ε. -/
def tabEps : Fin 8 → ℤ := ![1, 1, -1, -1, -1, -1, 1, 1]
/-- A tabela da KO-dimensão (mod 8): ε'. -/
def tabEps' : Fin 8 → ℤ := ![1, -1, 1, 1, 1, -1, 1, 1]
/-- A tabela da KO-dimensão (mod 8): ε'' (0 = dimensão ímpar, sem graduação). -/
def tabEps'' : Fin 8 → ℤ := ![1, 0, -1, 0, 1, 0, -1, 0]

/-- Os sinais (ε, ε', ε'') são os da KO-dimensão n. -/
def KODim (n : Fin 8) (ε ε' ε'' : ℤ) : Prop := tabEps n = ε ∧ tabEps' n = ε' ∧ tabEps'' n = ε''

/-- ★ (+, −) sem graduação é a KO-dimensão 1, e só ela. -/
theorem ko_um_unico : ∀ n : Fin 8, KODim n 1 (-1) 0 ↔ n = 1 := by
  unfold KODim tabEps tabEps' tabEps''
  decide

/-- ★ (+, +, +) é a KO-dimensão 0, e só ela. -/
theorem ko_zero_unico : ∀ n : Fin 8, KODim n 1 1 1 ↔ n = 0 := by
  unfold KODim tabEps tabEps' tabEps''
  decide

/-! ## 1. As duas condições que valem para toda álgebra e todo D de dois lados -/

/-- ★ Ordem zero: J b J é a ação à direita por bᴴ, e comuta com toda ação à esquerda. -/
theorem ordem_zero (A : Set H) : OrdemZero A := by
  intro a _ b _ ξ
  simp only [opL, opJ, Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose, Matrix.mul_assoc]

/-- O espelho é antiunitário: ⟨Jξ, Jη⟩ = ⟨η, ξ⟩. -/
theorem opJ_antiunitario (ξ η : H) : ip (opJ ξ) (opJ η) = ip η ξ := by
  simp only [ip, opJ, Matrix.conjTranspose_conjTranspose]
  rw [Matrix.trace_mul_comm]

/-- O espelho é involução. -/
theorem opJ_involucao (ξ : H) : opJ (opJ ξ) = ξ := by
  simp [opJ]

/-! ## 2. O dígito, o módulo e o espelho (Tomita no par) -/

/-- O hamiltoniano diagonal h = diag(h₀, h₁). -/
def hamDiag (h : Fin 2 → ℝ) : H := Matrix.diagonal (fun i => ((h i : ℝ) : ℂ))

/-- O dígito Ω = ρ^{1/2} do estado fiel ρ = e^{−h}. -/
def digito (h : Fin 2 → ℝ) : H := Matrix.diagonal (fun i => ((Real.exp (-(h i) / 2) : ℝ) : ℂ))

/-- O inverso do dígito. -/
def digitoInv (h : Fin 2 → ℝ) : H := Matrix.diagonal (fun i => ((Real.exp (h i / 2) : ℝ) : ℂ))

/-- O MÓDULO |S| = Δ^{1/2}: ξ ↦ Ω ξ Ω⁻¹. -/
def moduloDe (h : Fin 2 → ℝ) (ξ : H) : H := digito h * ξ * digitoInv h

/-- O operador modular Δ: ξ ↦ ρ ξ ρ⁻¹. -/
def deltaDe (h : Fin 2 → ℝ) (ξ : H) : H := (digito h * digito h) * ξ * (digitoInv h * digitoInv h)

/-- O operador de Tomita S: aΩ ↦ a*Ω (escrito para todo ξ = (ξΩ⁻¹)Ω). -/
def tomitaS (h : Fin 2 → ℝ) (ξ : H) : H := (ξ * digitoInv h)ᴴ * digito h

/-- O Dirac de dois lados D = [h, ·]. -/
def diracD (h : H) (ξ : H) : H := h * ξ - ξ * h

/-- O fluxo modular Δ^{it} (t complexo), entrada por entrada. -/
def fluxo (h : Fin 2 → ℝ) (t : ℂ) (ξ : H) : H :=
  Matrix.of fun i j => Complex.exp (-(Complex.I * t * ((h i - h j : ℝ) : ℂ))) * ξ i j

/-- A letra fora da diagonal: o ket (0, 1). -/
def letra : H := !![0, 1; 0, 0]

theorem digito_mul_inv (h : Fin 2 → ℝ) : digito h * digitoInv h = 1 := by
  rw [digito, digitoInv, Matrix.diagonal_mul_diagonal, ← Matrix.diagonal_one]
  congr 1
  funext i
  rw [← Complex.ofReal_mul, ← Real.exp_add]
  have : -(h i) / 2 + h i / 2 = 0 := by ring
  rw [this, Real.exp_zero, Complex.ofReal_one]

theorem digitoInv_mul (h : Fin 2 → ℝ) : digitoInv h * digito h = 1 := by
  rw [digito, digitoInv, Matrix.diagonal_mul_diagonal, ← Matrix.diagonal_one]
  congr 1
  funext i
  rw [← Complex.ofReal_mul, ← Real.exp_add]
  have : h i / 2 + -(h i) / 2 = 0 := by ring
  rw [this, Real.exp_zero, Complex.ofReal_one]

theorem digito_herm (h : Fin 2 → ℝ) : (digito h)ᴴ = digito h := by
  rw [digito, Matrix.diagonal_conjTranspose]
  congr 1
  funext i
  simp only [Pi.star_apply, Complex.star_def, Complex.conj_ofReal]

theorem digitoInv_herm (h : Fin 2 → ℝ) : (digitoInv h)ᴴ = digitoInv h := by
  rw [digitoInv, Matrix.diagonal_conjTranspose]
  congr 1
  funext i
  simp only [Pi.star_apply, Complex.star_def, Complex.conj_ofReal]

theorem hamDiag_herm (h : Fin 2 → ℝ) : (hamDiag h)ᴴ = hamDiag h := by
  rw [hamDiag, Matrix.diagonal_conjTranspose]
  congr 1
  funext i
  simp only [Pi.star_apply, Complex.star_def, Complex.conj_ofReal]

/-- O módulo entrada por entrada: (|S| ξ)ᵢⱼ = e^{−(hᵢ − hⱼ)/2} ξᵢⱼ. -/
theorem moduloDe_apply (h : Fin 2 → ℝ) (ξ : H) (i j : Fin 2) :
    moduloDe h ξ i j = ((Real.exp (-(h i - h j) / 2) : ℝ) : ℂ) * ξ i j := by
  simp only [moduloDe, digito, digitoInv, Matrix.mul_diagonal, Matrix.diagonal_mul]
  have e : Real.exp (-(h i - h j) / 2) = Real.exp (-(h i) / 2) * Real.exp (h j / 2) := by
    rw [← Real.exp_add]
    congr 1
    ring
  rw [e, Complex.ofReal_mul]
  ring

/-- O Dirac diagonal entrada por entrada: (D ξ)ᵢⱼ = (hᵢ − hⱼ) ξᵢⱼ. -/
theorem diracD_diag_apply (h : Fin 2 → ℝ) (ξ : H) (i j : Fin 2) :
    diracD (hamDiag h) ξ i j = ((h i - h j : ℝ) : ℂ) * ξ i j := by
  simp only [diracD, hamDiag, Matrix.sub_apply, Matrix.diagonal_mul, Matrix.mul_diagonal]
  push_cast
  ring

/-- ★ (1) |1| = 1: o dígito é ponto fixo do módulo. -/
theorem o_modulo_fixa_o_digito (h : Fin 2 → ℝ) : moduloDe h (digito h) = digito h := by
  rw [moduloDe, Matrix.mul_assoc, digito_mul_inv, Matrix.mul_one]

/-- ★ (1) |1| = 1: o dígito é ponto fixo do espelho. -/
theorem o_espelho_fixa_o_digito (h : Fin 2 → ℝ) : opJ (digito h) = digito h :=
  digito_herm h

/-- ★ (1) No par exato (h = 0) o dígito é a matriz 1 e tem módulo um: ‖1‖² = 1. -/
theorem o_digito_do_par_exato : digito (fun _ => 0) = 1 ∧ ip 1 1 = 1 := by
  refine ⟨?_, ?_⟩
  · rw [digito, ← Matrix.diagonal_one]
    congr 1
    funext i
    simp
  · norm_num [ip, Matrix.trace_fin_two]

/-- ★ (2) O dígito gera o módulo: todo vetor é aΩ (Ω cíclico). -/
theorem o_digito_gera_o_modulo (h : Fin 2 → ℝ) (ξ : H) : ∃ a : H, a * digito h = ξ :=
  ⟨ξ * digitoInv h, by rw [Matrix.mul_assoc, digitoInv_mul, Matrix.mul_one]⟩

/-- ★ (2) O dígito separa: aΩ = 0 ⇒ a = 0. -/
theorem o_digito_separa (h : Fin 2 → ℝ) (a : H) (ha : a * digito h = 0) : a = 0 := by
  have : a * digito h * digitoInv h = a := by rw [Matrix.mul_assoc, digito_mul_inv, Matrix.mul_one]
  rw [← this, ha, Matrix.zero_mul]

/-- ★★ (3) A decomposição polar: S(aΩ) = J(|S|(aΩ)) = a*Ω. -/
theorem a_polar (h : Fin 2 → ℝ) (a : H) :
    tomitaS h (a * digito h) = opJ (moduloDe h (a * digito h))
    ∧ tomitaS h (a * digito h) = aᴴ * digito h := by
  have e1 : tomitaS h (a * digito h) = aᴴ * digito h := by
    rw [tomitaS, Matrix.mul_assoc, digito_mul_inv, Matrix.mul_one]
  refine ⟨?_, e1⟩
  rw [e1, opJ, moduloDe, Matrix.mul_assoc, Matrix.mul_assoc, digito_mul_inv, Matrix.mul_one,
    Matrix.conjTranspose_mul, digito_herm]

/-- (3) |S|² = Δ. -/
theorem o_quadrado_do_modulo_e_delta (h : Fin 2 → ℝ) (ξ : H) :
    moduloDe h (moduloDe h ξ) = deltaDe h ξ := by
  simp only [moduloDe, deltaDe, Matrix.mul_assoc]

/-- (3) O módulo é autoadjunto. -/
theorem o_modulo_e_auto_adjunto (h : Fin 2 → ℝ) : AutoAdjunto (moduloDe h) := by
  intro ξ η
  have e1 : (moduloDe h ξ)ᴴ * η = digitoInv h * (ξᴴ * (digito h * η)) := by
    simp only [moduloDe, Matrix.conjTranspose_mul, digito_herm, digitoInv_herm, Matrix.mul_assoc]
  have e2 : ξᴴ * moduloDe h η = (ξᴴ * (digito h * η)) * digitoInv h := by
    simp only [moduloDe, Matrix.mul_assoc]
  rw [ip, ip, e1, e2, Matrix.trace_mul_comm (digitoInv h)]

/-- ★ (3) ‖S(aΩ)‖² = ⟨aΩ, Δ aΩ⟩: o módulo é a raiz do fluxo. -/
theorem a_norma_de_S (h : Fin 2 → ℝ) (a : H) :
    ip (tomitaS h (a * digito h)) (tomitaS h (a * digito h))
      = ip (a * digito h) (deltaDe h (a * digito h)) := by
  rw [(a_polar h a).1, opJ_antiunitario, o_modulo_e_auto_adjunto h _ _, o_quadrado_do_modulo_e_delta]

/-- ★★★ AS TRÊS LEITURAS SÃO UMA. Para todo estado fiel ρ = e^{−h}, com o dígito Ω = ρ^{1/2}:
    (1) |1| = 1: |S|Ω = Ω e JΩ = Ω; (2) o dígito gera o módulo (cíclico) e separa; (3) o módulo como operação:
    S(aΩ) = J|S|(aΩ) = a*Ω, |S|² = Δ, e |S| = exp(−D/2) em cada entrada, com D = [h, ·] o hamiltoniano modular. -/
theorem as_tres_leituras_sao_uma (h : Fin 2 → ℝ) :
    (moduloDe h (digito h) = digito h ∧ opJ (digito h) = digito h)
    ∧ ((∀ ξ : H, ∃ a : H, a * digito h = ξ) ∧ (∀ a : H, a * digito h = 0 → a = 0))
    ∧ (∀ a : H, tomitaS h (a * digito h) = opJ (moduloDe h (a * digito h))
                ∧ tomitaS h (a * digito h) = aᴴ * digito h)
    ∧ (∀ ξ : H, moduloDe h (moduloDe h ξ) = deltaDe h ξ)
    ∧ (∀ (ξ : H) (i j : Fin 2),
        moduloDe h ξ i j = ((Real.exp (-(h i - h j) / 2) : ℝ) : ℂ) * ξ i j
        ∧ diracD (hamDiag h) ξ i j = ((h i - h j : ℝ) : ℂ) * ξ i j) :=
  ⟨⟨o_modulo_fixa_o_digito h, o_espelho_fixa_o_digito h⟩,
   ⟨o_digito_gera_o_modulo h, o_digito_separa h⟩,
   a_polar h,
   o_quadrado_do_modulo_e_delta h,
   fun ξ i j => ⟨moduloDe_apply h ξ i j, diracD_diag_apply h ξ i j⟩⟩

/-! ## 3. O triplo do par: ímpar, KO-dimensão 1 -/

/-- Primeira ordem para o Dirac de dois lados D = [h, ·], em qualquer álgebra. -/
theorem primeira_ordem_diracD (A : Set H) (h : H) : PrimeiraOrdem A (diracD h) := by
  intro a _ b _ ξ
  simp only [diracD, opL, opJ, Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose]
  noncomm_ring

theorem diracD_auto_adjunto (h : H) (hh : hᴴ = h) : AutoAdjunto (diracD h) := by
  intro ξ η
  have e : (diracD h ξ)ᴴ = ξᴴ * h - h * ξᴴ := by
    rw [diracD, Matrix.conjTranspose_sub, Matrix.conjTranspose_mul, Matrix.conjTranspose_mul, hh]
  rw [ip, ip, e, diracD]
  simp only [Matrix.trace_fin_two, Matrix.mul_apply, Fin.sum_univ_two, Matrix.sub_apply]
  ring

theorem sinais_do_par (h : H) (hh : hᴴ = h) : SinaisImpar (diracD h) 1 (-1) := by
  refine ⟨fun ξ => by simp [opJ], fun ξ => ?_⟩
  simp only [opJ, diracD, Matrix.conjTranspose_sub, Matrix.conjTranspose_mul, hh]
  simp

/-- ★★ O TRIPLO DO PAR (A = M₂(ℂ) inteira, H = H4, D = [h, ·], J = espelho) é real, ímpar, de KO-dimensão 1, e só 1. -/
theorem o_triplo_do_par_e_impar_de_KO_um (h : H) (hh : hᴴ = h) :
    OrdemZero Set.univ ∧ PrimeiraOrdem Set.univ (diracD h) ∧ AutoAdjunto (diracD h)
    ∧ SinaisImpar (diracD h) 1 (-1) ∧ (∀ n : Fin 8, KODim n 1 (-1) 0 ↔ n = 1) :=
  ⟨ordem_zero _, primeira_ordem_diracD _ h, diracD_auto_adjunto h hh, sinais_do_par h hh, ko_um_unico⟩

/-- ★★ PAREDE: NO PAR NÃO HÁ GRADUAÇÃO. Se γ comuta com toda a álgebra do par, é involução e Jγ = ±γJ, então γ = ±1. -/
theorem no_par_nao_ha_graduacao (γ : H → H) (e : ℤ) (he : e = 1 ∨ e = -1)
    (hc : ∀ a ξ : H, γ (a * ξ) = a * γ ξ) (hinv : ∀ ξ, γ (γ ξ) = ξ)
    (hJ : ∀ ξ, opJ (γ ξ) = (e : ℂ) • γ (opJ ξ)) :
    (∀ ξ, γ ξ = ξ) ∨ (∀ ξ, γ ξ = -ξ) := by
  have hγ : ∀ ξ, γ ξ = ξ * γ 1 := by
    intro ξ
    have := hc ξ 1
    rw [Matrix.mul_one] at this
    exact this
  have he0 : (e : ℂ) ≠ 0 := by
    rcases he with rfl | rfl <;> norm_num
  have h1 : (γ 1)ᴴ = (e : ℂ) • γ 1 := by
    have := hJ 1
    simpa [opJ] using this
  have hcomm : ∀ η : H, γ 1 * η = η * γ 1 := by
    intro η
    have h2 := hJ ηᴴ
    simp only [opJ, Matrix.conjTranspose_conjTranspose] at h2
    rw [hγ ηᴴ, hγ η, Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose, h1,
      Matrix.smul_mul] at h2
    exact smul_right_injective H he0 h2
  have c1 : γ 1 0 0 = γ 1 1 1 := by
    have := congrFun (congrFun (hcomm !![0, 1; 0, 0]) 0) 1
    simp [Matrix.mul_apply, Fin.sum_univ_two] at this
    first | exact this | exact this.symm
  have c2 : γ 1 1 0 = 0 := by
    have := congrFun (congrFun (hcomm !![0, 1; 0, 0]) 0) 0
    simp [Matrix.mul_apply, Fin.sum_univ_two] at this
    first | exact this | exact this.symm
  have c3 : γ 1 0 1 = 0 := by
    have := congrFun (congrFun (hcomm !![0, 0; 1, 0]) 0) 0
    simp [Matrix.mul_apply, Fin.sum_univ_two] at this
    first | exact this | exact this.symm
  have hscal0 : γ 1 = (γ 1 0 0) • (1 : H) := by
    ext i j
    fin_cases i <;> fin_cases j <;> simp [c1, c2, c3]
  obtain ⟨c, hscal⟩ : ∃ c : ℂ, γ 1 = c • (1 : H) := ⟨γ 1 0 0, hscal0⟩
  have hγc : ∀ ξ, γ ξ = c • ξ := by
    intro ξ
    rw [hγ ξ, hscal, Matrix.mul_smul, Matrix.mul_one]
  have h11 : c • (c • (1 : H)) = 1 := by
    have e1 := hinv 1
    rw [hγc (γ 1), hγc 1] at e1
    exact e1
  have hcc : c * c = 1 := by
    have := congrFun (congrFun h11 0) 0
    simpa using this
  rcases mul_self_eq_one_iff.mp hcc with h | h
  · left
    intro ξ
    rw [hγc, h, one_smul]
  · right
    intro ξ
    rw [hγc, h, neg_one_smul]

/-- ★★ PAREDE: a graduação do par mata o Dirac. Com a álgebra inteira do par, γ graduação compatível com J força D = 0. -/
theorem a_graduacao_do_par_mata_o_dirac (D γ : H → H) (e : ℤ) (he : e = 1 ∨ e = -1)
    (hg : Graduacao Set.univ D γ) (hJ : ∀ ξ, opJ (γ ξ) = (e : ℂ) • γ (opJ ξ))
    (hD : ∀ ξ, D (-ξ) = -D ξ) : ∀ ξ, D ξ = 0 := by
  obtain ⟨hinv, _, hcom, hanti⟩ := hg
  have hc : ∀ a ξ : H, γ (a * ξ) = a * γ ξ := fun a ξ => hcom a (Set.mem_univ a) ξ
  have zero_of : ∀ x : H, x = -x → x = 0 := by
    intro x hx
    have h2 : (2 : ℂ) • x = 0 := by
      rw [two_smul]
      exact (eq_neg_iff_add_eq_zero.mp hx)
    rcases smul_eq_zero.mp h2 with h | h
    · norm_num at h
    · exact h
  intro ξ
  rcases no_par_nao_ha_graduacao γ e he hc hinv hJ with hid | hneg
  · apply zero_of
    have := hanti ξ
    rw [hid, hid] at this
    exact this
  · apply zero_of
    have := hanti ξ
    rw [hneg, hneg, hD, neg_neg] at this
    exact neg_eq_iff_eq_neg.mp this

/-- ★ NO PAR EXATO NÃO HÁ RELÓGIO: com h₀ = h₁ (ρ = 1/2, o dígito é Φ⁺) o Dirac modular é zero e o módulo é a identidade. -/
theorem no_par_exato_nao_ha_relogio (h : Fin 2 → ℝ) (h01 : h 0 = h 1) :
    (∀ ξ, diracD (hamDiag h) ξ = 0) ∧ (∀ ξ, moduloDe h ξ = ξ) := by
  refine ⟨fun ξ => ?_, fun ξ => ?_⟩
  · ext i j
    rw [diracD_diag_apply]
    fin_cases i <;> fin_cases j <;> simp [h01]
  · ext i j
    rw [moduloDe_apply]
    fin_cases i <;> fin_cases j <;> simp [h01]

/-! ## 4. O triplo do sinal: par, KO-dimensão 0, γ = a paridade do PsiBit -/

/-- Z (o sinal de uma letra). -/
def matZ : H := !![1, 0; 0, -1]

/-- X (a troca de uma letra). -/
def matX : H := !![0, 1; 1, 0]

@[simp] theorem matZ_00 : matZ 0 0 = 1 := by simp [matZ]
@[simp] theorem matZ_01 : matZ 0 1 = 0 := by simp [matZ]
@[simp] theorem matZ_10 : matZ 1 0 = 0 := by simp [matZ]
@[simp] theorem matZ_11 : matZ 1 1 = -1 := by simp [matZ]
@[simp] theorem matX_00 : matX 0 0 = 0 := by simp [matX]
@[simp] theorem matX_01 : matX 0 1 = 1 := by simp [matX]
@[simp] theorem matX_10 : matX 1 0 = 1 := by simp [matX]
@[simp] theorem matX_11 : matX 1 1 = 0 := by simp [matX]

@[simp] theorem matZ_herm : matZᴴ = matZ := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [matZ]

@[simp] theorem matX_herm : matXᴴ = matX := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [matX]

/-- A álgebra gerada pelo sinal da palavra: as diagonais (ℂ ⊕ ℂ, o espaço de dois pontos). -/
def algSinal : Set H := {a | a 0 1 = 0 ∧ a 1 0 = 0}

/-- A paridade do PsiBit Π = −Z⊗Z (convenção do kernel: o par Φ⁺ tem paridade −1). -/
def paridade (ξ : H) : H := -(matZ * ξ * matZ)

/-- O sinal da palavra, Z⊗1. -/
def sinalPalavra (ξ : H) : H := matZ * ξ

/-- O sinal do verbo, −1⊗Z. -/
def sinalVerbo (ξ : H) : H := -(ξ * matZ)

/-- O Dirac do sinal: D = m(X⊗1 + 1⊗X). -/
def diracSinal (m : ℝ) (ξ : H) : H := (m : ℂ) • (matX * ξ + ξ * matX)

/-- O espelho X⊗X. -/
def espelho (ξ : H) : H := matX * ξ * matX

/-- O lado igual: (1 − Π)/2 (as letras iguais, paridade −1). -/
def ladoIgual (ξ : H) : H := (1 / 2 : ℂ) • (ξ - paridade ξ)

/-- O projetor no dígito (no Nome, |Φ⁺⟩⟨Φ⁺|): ξ ↦ ⟨1, ξ⟩·1. -/
def projNome (ξ : H) : H := (ξ.trace / 2) • (1 : H)

/-- O reflexo do Nome M = 2P − 1. -/
def reflexoNome (ξ : H) : H := (2 : ℂ) • projNome ξ - ξ

theorem paridade_involucao (ξ : H) : paridade (paridade ξ) = ξ := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [paridade, Matrix.mul_apply, Fin.sum_univ_two, -mul_eq_mul_left_iff, -mul_eq_mul_right_iff] <;> ring

theorem paridade_auto_adjunta : AutoAdjunto paridade := by
  intro ξ η
  simp [ip, paridade, Matrix.trace_fin_two, Matrix.mul_apply, Fin.sum_univ_two, -mul_eq_mul_left_iff, -mul_eq_mul_right_iff] <;> ring

theorem paridade_comuta_com_o_sinal (a : H) (ha : a ∈ algSinal) (ξ : H) :
    paridade (opL a ξ) = opL a (paridade ξ) := by
  obtain ⟨h01, h10⟩ := ha
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [paridade, opL, Matrix.mul_apply, Fin.sum_univ_two, h01, h10, -mul_eq_mul_left_iff, -mul_eq_mul_right_iff] <;> ring

theorem paridade_anticomuta_com_o_dirac (m : ℝ) (ξ : H) :
    paridade (diracSinal m ξ) = -diracSinal m (paridade ξ) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [paridade, diracSinal, Matrix.mul_apply, Fin.sum_univ_two, -mul_eq_mul_left_iff, -mul_eq_mul_right_iff] <;> ring

theorem diracSinal_auto_adjunto (m : ℝ) : AutoAdjunto (diracSinal m) := by
  intro ξ η
  simp [ip, diracSinal, Matrix.trace_fin_two, Matrix.mul_apply, Fin.sum_univ_two, -mul_eq_mul_left_iff, -mul_eq_mul_right_iff] <;> ring

theorem primeira_ordem_diracSinal (A : Set H) (m : ℝ) : PrimeiraOrdem A (diracSinal m) := by
  intro a _ b _ ξ
  simp only [diracSinal, opL, opJ, Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose]
  simp only [smul_add, smul_sub, Matrix.mul_add, Matrix.add_mul, Matrix.mul_sub, Matrix.sub_mul,
    Matrix.mul_smul, Matrix.smul_mul, Matrix.mul_assoc]
  abel

theorem sinais_do_sinal (m : ℝ) : SinaisPar (diracSinal m) paridade 1 1 1 := by
  refine ⟨⟨fun ξ => by simp [opJ], fun ξ => ?_⟩, fun ξ => ?_⟩
  · ext i j
    fin_cases i <;> fin_cases j <;>
      simp [opJ, diracSinal, Matrix.mul_apply, Fin.sum_univ_two, -mul_eq_mul_left_iff, -mul_eq_mul_right_iff] <;> ring
  · ext i j
    fin_cases i <;> fin_cases j <;>
      simp [opJ, paridade, Matrix.mul_apply, Fin.sum_univ_two, -mul_eq_mul_left_iff, -mul_eq_mul_right_iff] <;> ring

/-- ★★ O TRIPLO DO SINAL (A = diagonais, H = H4, D = m(X⊗1 + 1⊗X), J = espelho, γ = paridade do PsiBit) é real, par,
    de KO-dimensão 0, e só 0. -/
theorem o_triplo_do_sinal_e_par_de_KO_zero (m : ℝ) :
    OrdemZero algSinal ∧ PrimeiraOrdem algSinal (diracSinal m) ∧ AutoAdjunto (diracSinal m)
    ∧ Graduacao algSinal (diracSinal m) paridade
    ∧ SinaisPar (diracSinal m) paridade 1 1 1 ∧ (∀ n : Fin 8, KODim n 1 1 1 ↔ n = 0) :=
  ⟨ordem_zero _, primeira_ordem_diracSinal _ m, diracSinal_auto_adjunto m,
   ⟨paridade_involucao, paridade_auto_adjunta, paridade_comuta_com_o_sinal,
    paridade_anticomuta_com_o_dirac m⟩,
   sinais_do_sinal m, ko_zero_unico⟩

/-- ★★ A CASA DO PSIBIT: o sinal da palavra está na álgebra; o sinal do verbo é o espelho dele (−J(Z⊗1)J, na álgebra
    oposta); a graduação γ = Π é o produto dos dois sinais. -/
theorem a_paridade_e_o_produto_dos_dois_sinais :
    matZ ∈ algSinal
    ∧ (∀ ξ, sinalVerbo ξ = -opJ (sinalPalavra (opJ ξ)))
    ∧ (∀ ξ, paridade ξ = sinalPalavra (sinalVerbo ξ)) := by
  refine ⟨by simp [algSinal, matZ], fun ξ => ?_, fun ξ => ?_⟩
  · simp only [sinalVerbo, sinalPalavra, opJ, Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose,
      matZ_herm]
  · simp only [paridade, sinalPalavra, sinalVerbo, Matrix.mul_neg, Matrix.mul_assoc]

/-- ★ O QUADRADO DO DIRAC É A DOBRA DO ESPELHO: D² = 2m²(1 + X⊗X). -/
theorem o_quadrado_do_dirac_e_a_dobra_do_espelho (m : ℝ) (ξ : H) :
    diracSinal m (diracSinal m ξ) = ((2 * m ^ 2 : ℝ) : ℂ) • (ξ + espelho ξ) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [diracSinal, espelho, Matrix.mul_apply, Fin.sum_univ_two, -mul_eq_mul_left_iff, -mul_eq_mul_right_iff] <;> ring

/-- ★★ O NOME SAI DO QUADRADO DO DIRAC: no lado igual (paridade −1), D² = 4m²·|Φ⁺⟩⟨Φ⁺|. -/
theorem o_nome_sai_do_quadrado_do_dirac (m : ℝ) (ξ : H) :
    diracSinal m (diracSinal m (ladoIgual ξ)) = ((4 * m ^ 2 : ℝ) : ℂ) • projNome ξ := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [diracSinal, ladoIgual, paridade, projNome, Matrix.trace_fin_two,
      Matrix.mul_apply, Fin.sum_univ_two, -mul_eq_mul_left_iff, -mul_eq_mul_right_iff] <;> ring

/-! ## 5. A inversão que gera a projeção, e a assinatura (1, 3) -/

/-- O projetor no dígito é ⟨1, ·⟩·1, é idempotente e fixa o dígito. -/
theorem projNome_e_o_projetor_no_digito (ξ : H) :
    projNome ξ = ip 1 ξ • (1 : H) ∧ projNome (projNome ξ) = projNome ξ ∧ projNome 1 = 1 := by
  refine ⟨by simp [projNome, ip], ?_, ?_⟩
  · ext i j
    fin_cases i <;> fin_cases j <;> simp [projNome, Matrix.trace_fin_two] <;> ring
  · ext i j
    fin_cases i <;> fin_cases j <;> simp [projNome, Matrix.trace_fin_two] <;> norm_num

/-- ★★ A INVERSÃO É A MEIA VOLTA IMAGINÁRIA: M = P + e^{iπ}(1 − P). -/
theorem o_reflexo_e_a_meia_volta (ξ : H) :
    reflexoNome ξ = projNome ξ + Complex.exp (↑Real.pi * Complex.I) • (ξ - projNome ξ) := by
  rw [Complex.exp_pi_mul_I, neg_one_smul, reflexoNome, two_smul]
  abel

/-- ★★ A INVERSÃO GERA A PROJEÇÃO: P = (1 + M)/2. -/
theorem o_nome_e_a_media_da_inversao (ξ : H) :
    projNome ξ = (1 / 2 : ℂ) • (ξ + reflexoNome ξ) := by
  have e : ξ + reflexoNome ξ = (2 : ℂ) • projNome ξ := by
    rw [reflexoNome]
    abel
  rw [e, smul_smul]
  norm_num

/-- ★★★ O REFLEXO DO NOME É A MÉTRICA: nos vetores reais do espelho (Jξ = ξ), ⟨ξ, Mξ⟩ = det ξ. -/
theorem o_reflexo_do_nome_e_a_metrica (ξ : H) (hξ : ξᴴ = ξ) : ip ξ (reflexoNome ξ) = ξ.det := by
  rw [ip, hξ]
  simp [reflexoNome, projNome, Matrix.trace_fin_two, Matrix.det_fin_two, Matrix.mul_apply,
    Fin.sum_univ_two] <;> ring

/-- O vetor real de coordenadas (t, x, y, z). -/
def minkowski (t x y z : ℝ) : H :=
  !![((t + z : ℝ) : ℂ), (x : ℂ) - (y : ℂ) * Complex.I; (x : ℂ) + (y : ℂ) * Complex.I, ((t - z : ℝ) : ℂ)]

/-- ★★ AS COORDENADAS DE MINKOWSKI: o vetor (t, x, y, z) é real para o espelho e det = t² − x² − y² − z². -/
theorem as_coordenadas_de_minkowski (t x y z : ℝ) :
    (minkowski t x y z)ᴴ = minkowski t x y z
    ∧ (minkowski t x y z).det = ((t ^ 2 - x ^ 2 - y ^ 2 - z ^ 2 : ℝ) : ℂ) := by
  refine ⟨?_, ?_⟩
  · ext i j
    fin_cases i <;> fin_cases j <;> simp [minkowski] <;> ring
  · rw [minkowski, Matrix.det_fin_two_of]
    push_cast
    linear_combination (y : ℂ) ^ 2 * Complex.I_mul_I

/-- ★ O DÍGITO É O TEMPO: M1 = 1; as direções sem traço são o espaço: Mσ = −σ. -/
theorem o_nome_e_o_tempo :
    reflexoNome 1 = 1 ∧ ∀ σ : H, σ.trace = 0 → reflexoNome σ = -σ := by
  refine ⟨?_, fun σ hσ => ?_⟩
  · ext i j
    fin_cases i <;> fin_cases j <;> simp [reflexoNome, projNome, Matrix.trace_fin_two] <;> norm_num
  · simp [reflexoNome, projNome, hσ]

/-- ★ LORENTZ: ξ ↦ gξgᴴ com |det g| = 1 guarda a realidade do espelho e a forma det. -/
theorem lorentz_preserva (g ξ : H) (hg : g.det * star g.det = 1) (hξ : ξᴴ = ξ) :
    (g * ξ * gᴴ)ᴴ = g * ξ * gᴴ ∧ (g * ξ * gᴴ).det = ξ.det := by
  refine ⟨?_, ?_⟩
  · rw [Matrix.conjTranspose_mul, Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose, hξ,
      Matrix.mul_assoc]
  · rw [Matrix.det_mul, Matrix.det_mul, Matrix.det_conjTranspose]
    linear_combination ξ.det * hg

/-! ## 6. O √e: o ½ é do módulo, o e é do fluxo, o nat é dado -/

/-- √e = e^{1/2}. -/
theorem raiz_de_e : Real.sqrt (Real.exp 1) = Real.exp (1 / 2) := by
  have hprod : Real.exp (1 / 2) * Real.exp (1 / 2) = Real.exp 1 := by
    rw [← Real.exp_add]; norm_num
  rw [← hprod, Real.sqrt_mul_self (Real.exp_pos _).le]

/-- ★ O MÓDULO FORÇA O ½: o fator positivo cujo quadrado é e é e^{1/2}, e só ele. -/
theorem a_raiz_e_forcada (s : ℝ) : Real.exp s ^ 2 = Real.exp 1 ↔ s = 1 / 2 := by
  rw [sq, ← Real.exp_add, Real.exp_eq_exp]
  constructor <;> intro hs <;> linarith

/-- O módulo na letra: |S| ket(0,1) = e^{(h₁ − h₀)/2} ket(0,1). -/
theorem o_modulo_na_letra (h : Fin 2 → ℝ) :
    moduloDe h letra = ((Real.exp ((h 1 - h 0) / 2) : ℝ) : ℂ) • letra := by
  ext i j
  rw [moduloDe_apply]
  fin_cases i <;> fin_cases j <;> simp [letra, neg_sub]

/-- ★★ NUM NAT, O MÓDULO NA LETRA É √e. -/
theorem o_modulo_na_letra_num_nat (h : Fin 2 → ℝ) (hg : h 1 - h 0 = 1) :
    moduloDe h letra = ((Real.sqrt (Real.exp 1) : ℝ) : ℂ) • letra := by
  rw [o_modulo_na_letra, hg, raiz_de_e]

/-- ★★★ O MÓDULO É O FLUXO NA MEIA FAIXA IMAGINÁRIA: Δ^{it} em t = −i/2 é |S| = Δ^{1/2}. -/
theorem o_modulo_e_o_fluxo_na_meia_faixa (h : Fin 2 → ℝ) (ξ : H) :
    fluxo h (-(Complex.I / 2)) ξ = moduloDe h ξ := by
  ext i j
  rw [moduloDe_apply]
  simp only [fluxo, Matrix.of_apply]
  congr 1
  rw [Complex.ofReal_exp]
  congr 1
  push_cast
  linear_combination (((h i : ℂ) - (h j : ℂ)) / 2) * Complex.I_mul_I

/-- ★★★ A IDENTIDADE DOS IMAGINÁRIOS NO √e: num nat, o fluxo modular levado a t = −i/2 dá √e na letra. -/
theorem a_raiz_de_e_e_o_fluxo_imaginario (h : Fin 2 → ℝ) (hg : h 1 - h 0 = 1) :
    fluxo h (-(Complex.I / 2)) letra = ((Real.sqrt (Real.exp 1) : ℝ) : ℂ) • letra := by
  rw [o_modulo_e_o_fluxo_na_meia_faixa, o_modulo_na_letra_num_nat h hg]

/-- ★★ PAREDE: O NAT NÃO SAI DO TRIPLO. Para todo gap g, o triplo do par com h = (0, g) vale inteiro (ordem zero, primeira
    ordem, D autoadjunto, sinais (+, −)), o módulo na letra é e^{g/2}, e ele é √e se e só se g = 1. -/
theorem o_nat_nao_sai_do_triplo (g : ℝ) :
    OrdemZero Set.univ ∧ PrimeiraOrdem Set.univ (diracD (hamDiag ![0, g]))
    ∧ AutoAdjunto (diracD (hamDiag ![0, g])) ∧ SinaisImpar (diracD (hamDiag ![0, g])) 1 (-1)
    ∧ moduloDe ![0, g] letra = ((Real.exp (g / 2) : ℝ) : ℂ) • letra
    ∧ (Real.exp (g / 2) = Real.sqrt (Real.exp 1) ↔ g = 1) := by
  have hh := hamDiag_herm ![0, g]
  refine ⟨ordem_zero _, primeira_ordem_diracD _ _, diracD_auto_adjunto _ hh, sinais_do_par _ hh, ?_, ?_⟩
  · rw [o_modulo_na_letra]
    simp
  · rw [raiz_de_e, Real.exp_eq_exp]
    constructor <;> intro hx <;> linarith

end

end TGLExt.OTriploEspectralDoPar

#print axioms TGLExt.OTriploEspectralDoPar.ko_um_unico
#print axioms TGLExt.OTriploEspectralDoPar.ko_zero_unico
#print axioms TGLExt.OTriploEspectralDoPar.ordem_zero
#print axioms TGLExt.OTriploEspectralDoPar.opJ_antiunitario
#print axioms TGLExt.OTriploEspectralDoPar.opJ_involucao
#print axioms TGLExt.OTriploEspectralDoPar.digito_mul_inv
#print axioms TGLExt.OTriploEspectralDoPar.digitoInv_mul
#print axioms TGLExt.OTriploEspectralDoPar.digito_herm
#print axioms TGLExt.OTriploEspectralDoPar.digitoInv_herm
#print axioms TGLExt.OTriploEspectralDoPar.hamDiag_herm
#print axioms TGLExt.OTriploEspectralDoPar.moduloDe_apply
#print axioms TGLExt.OTriploEspectralDoPar.diracD_diag_apply
#print axioms TGLExt.OTriploEspectralDoPar.o_modulo_fixa_o_digito
#print axioms TGLExt.OTriploEspectralDoPar.o_espelho_fixa_o_digito
#print axioms TGLExt.OTriploEspectralDoPar.o_digito_do_par_exato
#print axioms TGLExt.OTriploEspectralDoPar.o_digito_gera_o_modulo
#print axioms TGLExt.OTriploEspectralDoPar.o_digito_separa
#print axioms TGLExt.OTriploEspectralDoPar.a_polar
#print axioms TGLExt.OTriploEspectralDoPar.o_quadrado_do_modulo_e_delta
#print axioms TGLExt.OTriploEspectralDoPar.o_modulo_e_auto_adjunto
#print axioms TGLExt.OTriploEspectralDoPar.a_norma_de_S
#print axioms TGLExt.OTriploEspectralDoPar.as_tres_leituras_sao_uma
#print axioms TGLExt.OTriploEspectralDoPar.primeira_ordem_diracD
#print axioms TGLExt.OTriploEspectralDoPar.diracD_auto_adjunto
#print axioms TGLExt.OTriploEspectralDoPar.sinais_do_par
#print axioms TGLExt.OTriploEspectralDoPar.o_triplo_do_par_e_impar_de_KO_um
#print axioms TGLExt.OTriploEspectralDoPar.no_par_nao_ha_graduacao
#print axioms TGLExt.OTriploEspectralDoPar.a_graduacao_do_par_mata_o_dirac
#print axioms TGLExt.OTriploEspectralDoPar.no_par_exato_nao_ha_relogio
#print axioms TGLExt.OTriploEspectralDoPar.paridade_involucao
#print axioms TGLExt.OTriploEspectralDoPar.paridade_auto_adjunta
#print axioms TGLExt.OTriploEspectralDoPar.paridade_comuta_com_o_sinal
#print axioms TGLExt.OTriploEspectralDoPar.paridade_anticomuta_com_o_dirac
#print axioms TGLExt.OTriploEspectralDoPar.diracSinal_auto_adjunto
#print axioms TGLExt.OTriploEspectralDoPar.primeira_ordem_diracSinal
#print axioms TGLExt.OTriploEspectralDoPar.sinais_do_sinal
#print axioms TGLExt.OTriploEspectralDoPar.o_triplo_do_sinal_e_par_de_KO_zero
#print axioms TGLExt.OTriploEspectralDoPar.a_paridade_e_o_produto_dos_dois_sinais
#print axioms TGLExt.OTriploEspectralDoPar.o_quadrado_do_dirac_e_a_dobra_do_espelho
#print axioms TGLExt.OTriploEspectralDoPar.o_nome_sai_do_quadrado_do_dirac
#print axioms TGLExt.OTriploEspectralDoPar.projNome_e_o_projetor_no_digito
#print axioms TGLExt.OTriploEspectralDoPar.o_reflexo_e_a_meia_volta
#print axioms TGLExt.OTriploEspectralDoPar.o_nome_e_a_media_da_inversao
#print axioms TGLExt.OTriploEspectralDoPar.o_reflexo_do_nome_e_a_metrica
#print axioms TGLExt.OTriploEspectralDoPar.as_coordenadas_de_minkowski
#print axioms TGLExt.OTriploEspectralDoPar.o_nome_e_o_tempo
#print axioms TGLExt.OTriploEspectralDoPar.lorentz_preserva
#print axioms TGLExt.OTriploEspectralDoPar.raiz_de_e
#print axioms TGLExt.OTriploEspectralDoPar.a_raiz_e_forcada
#print axioms TGLExt.OTriploEspectralDoPar.o_modulo_na_letra
#print axioms TGLExt.OTriploEspectralDoPar.o_modulo_na_letra_num_nat
#print axioms TGLExt.OTriploEspectralDoPar.o_modulo_e_o_fluxo_na_meia_faixa
#print axioms TGLExt.OTriploEspectralDoPar.a_raiz_de_e_e_o_fluxo_imaginario
#print axioms TGLExt.OTriploEspectralDoPar.o_nat_nao_sai_do_triplo
