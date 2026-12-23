import Mathlib
import TGLExt.OJDeTomitaNoVetorDeBell
import TGLExt.OProjetorNosNomes
import TGLExt.OLeitorDoPostoUm

/-!
# Candidatas da derivação independente (sonnet, 21/12/2026): «o próprio código sendo a máquina de leitura, porque não existe código sem leitor»

Rascunho de bancada, só para compilar no auxiliar; não instalado. Sem `sorry`, sem `axiom`.
Nada aqui habita `AFronteira`: nenhum enunciado conta passos de fita de SAT; nenhuma «máquina sem leitor» é nomeada.

* Parte A (computabilidade, Mathlib/Kleene/Rogers): o leitor do código é código; nenhuma negação computável do código;
  o código que devolve a si; o traço não traz o sentido (o sentido é do par traço-leitor).
* Parte B (a leitura em `feixe`): sem leitura todas as fórmulas são o mesmo traço (dispersão); com leitura suficiente,
  o traço separa Nome de ausência de Nome.
* Parte C (o par em `H4`, no vetor de Bell): os dois fatores leem o mesmo peso, indexam o espaço inteiro, não
  coincidem, cada um sozinho é mistura, e o vetor é fixo por J.
-/

set_option autoImplicit false

namespace TGLExt.Candidata21dez

/-! ## A. O código e o leitor -/
section ParteA
open Nat.Partrec Nat.Partrec.Code Encodable

theorem o_leitor_do_codigo_e_codigo :
    ∃ u : Code, ∀ (c : Code) (n : ℕ), eval u (Nat.pair (encode c) n) = eval c n := by
  let f : ℕ →. ℕ := fun m => eval (Denumerable.ofNat Code m.unpair.1) m.unpair.2
  have hf : Partrec f := by
    have h1 : Computable (fun m : ℕ => Denumerable.ofNat Code m.unpair.1) :=
      (Computable.ofNat Code).comp (Computable.fst.comp Computable.unpair)
    exact Code.eval_part.comp h1 (Computable.snd.comp Computable.unpair)
  obtain ⟨u, hu⟩ := Code.exists_code.1 (Partrec.nat_iff.1 hf)
  refine ⟨u, fun c n => ?_⟩
  rw [hu]
  simp [f]

theorem nenhuma_negacao_computavel_do_codigo :
    ¬ ∃ f : Code → Code, Computable f ∧ ∀ c, eval (f c) ≠ eval c := by
  rintro ⟨f, hf, hne⟩
  obtain ⟨c, hc⟩ := Code.fixed_point hf
  exact hne c hc

theorem o_codigo_que_devolve_a_si : ∃ c : Code, ∀ n : ℕ, eval c n = Part.some (encode c) := by
  have h : Partrec₂ (fun (c : Code) (_ : ℕ) => (Part.some (encode c) : Part ℕ)) :=
    (Computable.encode.comp Computable.fst).to₂.partrec₂
  obtain ⟨c, hc⟩ := Code.fixed_point₂ h
  exact ⟨c, fun n => by rw [hc]⟩

theorem o_traco_nao_traz_o_sentido (c c' : Code) :
    ∃ R : Code → (ℕ →. ℕ), Set.range R = Set.range eval ∧ R c = eval c' := by
  classical
  refine ⟨fun x => eval (Equiv.swap c c' x), ?_, by simp⟩
  ext g
  constructor
  · rintro ⟨x, rfl⟩
    exact ⟨_, rfl⟩
  · rintro ⟨x, rfl⟩
    exact ⟨Equiv.swap c c' x, by simp⟩

/-- Síntese da parte A: o leitor é código; o código não tem negação computável de si; há código que devolve a si;
e o sentido de um traço depende do leitor. -/
theorem o_codigo_e_a_maquina_de_leitura :
    (∃ u : Code, ∀ (c : Code) (n : ℕ), eval u (Nat.pair (encode c) n) = eval c n)
    ∧ (¬ ∃ f : Code → Code, Computable f ∧ ∀ c, eval (f c) ≠ eval c)
    ∧ (∃ c : Code, ∀ n : ℕ, eval c n = Part.some (encode c))
    ∧ (∀ c c' : Code, ∃ R : Code → (ℕ →. ℕ), Set.range R = Set.range eval ∧ R c = eval c') :=
  ⟨o_leitor_do_codigo_e_codigo, nenhuma_negacao_computavel_do_codigo, o_codigo_que_devolve_a_si,
    o_traco_nao_traz_o_sentido⟩

end ParteA

/-! ## B. A leitura em `feixe` -/
section ParteB
open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga TGLExt.AMargemEOAcoplamento
open TGLExt.ADerivadaNoZeroELocal TGLExt.OProjetorNosNomes TGLExt.OLeitorDoPostoUm

theorem sem_leitura_todas_as_formulas_sao_o_mesmo_traco {n : ℕ} (φ ψ : CNF n) (r : ℝ) :
    feixe φ r 0 = feixe ψ r 0 := by
  simp [feixe]

theorem com_leitura_ha_sentido {n : ℕ} (r : ℝ) (h0 : 0 ≤ r) (h1 : r < 1) :
    ∃ k : ℕ, ∀ φ : CNF n, (0 < nomes φ ↔ 1 ≤ feixe φ r k) := by
  obtain ⟨k, hk⟩ := exists_pow_lt_of_lt_one (show (0 : ℝ) < 1 / 2 ^ n by positivity) h1
  refine ⟨k, fun φ => o_posto_lido_pelo_passo φ r h0 h1.le k ?_⟩
  have h2 : (0 : ℝ) < 2 ^ n := by positivity
  calc (2 : ℝ) ^ n * r ^ k < 2 ^ n * (1 / 2 ^ n) := by gcongr
    _ = 1 := by field_simp

theorem a_leitura_separa_o_que_o_traco_une (r : ℝ) (h0 : 0 ≤ r) (h1 : r < 1) :
    ∃ (φ ψ : CNF 1), SAT φ ∧ ¬ SAT ψ ∧ feixe φ r 0 = feixe ψ r 0 ∧
      ∃ k : ℕ, 1 ≤ feixe φ r k ∧ feixe ψ r k < 1 := by
  obtain ⟨k, hk⟩ := com_leitura_ha_sentido (n := 1) r h0 h1
  have hφ : SAT ([] : CNF 1) := ⟨fun _ => true, by simp⟩
  have hψ : ¬ SAT ([[]] : CNF 1) := by
    rintro ⟨x, hx⟩
    have := hx [] (by simp)
    simp [satisfeita] at this
  refine ⟨[], [[]], hφ, hψ, sem_leitura_todas_as_formulas_sao_o_mesmo_traco _ _ r, k, ?_, ?_⟩
  · exact (hk []).1 (by rw [ha_nome_sse_nomes] at hφ; exact hφ)
  · by_contra hcon
    have h1' : 1 ≤ feixe ([[]] : CNF 1) r k := not_lt.1 hcon
    have := (hk [[]]).2 h1'
    exact hψ ((ha_nome_sse_nomes _).2 this)

end ParteB

/-! ## C. O par em `H4` -/
section ParteC
open TGLExt.OPsibitEmH4 TGLExt.AParidadeDoPsibitEmH4 TGLExt.ABaseDeBellEmH4
open TGLExt.OJDeTomitaNoVetorDeBell
open scoped InnerProductSpace ComplexConjugate

theorem dir_Omega (b : M2) : dir b Ω = esq b.transpose Ω := by
  ext ⟨i, j⟩
  cases i <;> cases j <;> simp [Omega_apply, Matrix.transpose_apply, mul_comm]

theorem o_outro_fator_tambem_indexa : Function.Bijective (fun b : M2 => dir b Ω) := by
  have h : (fun b : M2 => dir b Ω) = (fun a : M2 => esq a Ω) ∘ Matrix.transpose := by
    funext b; exact dir_Omega b
  rw [h]
  exact a_indexacao_total.comp (Function.Involutive.bijective (fun m : M2 => Matrix.transpose_transpose m))

theorem o_peso_do_lado_esquerdo (a : M2) : ⟪Ω, esq a Ω⟫_ℂ = a.trace / 2 := by
  simp only [PiLp.inner_apply, Fintype.sum_prod_type, Fintype.sum_bool, RCLike.inner_apply,
    esq_Omega, Omega_apply, Matrix.trace, Matrix.diag]
  have := r_mul_r
  simp [conj_r]
  linear_combination (a false false + a true true) * this

theorem o_peso_do_lado_direito (b : M2) : ⟪Ω, dir b Ω⟫_ℂ = b.trace / 2 := by
  rw [dir_Omega, o_peso_do_lado_esquerdo, Matrix.trace_transpose]

theorem os_dois_lados_leem_o_mesmo_peso (a : M2) : ⟪Ω, esq a Ω⟫_ℂ = ⟪Ω, dir a Ω⟫_ℂ := by
  rw [o_peso_do_lado_esquerdo, o_peso_do_lado_direito]

theorem o_projetor_de_posto_um_pesa_meio (P : M2) (_hP : P * P = P) (ht : P.trace = 1) :
    ⟪Ω, esq P Ω⟫_ℂ = 1 / 2 := by
  rw [o_peso_do_lado_esquerdo, ht]

theorem os_dois_fatores_nao_coincidem (a b : M2) (h : esq a = dir b) :
    ∃ c : ℂ, a = c • 1 ∧ b = c • 1 := by
  have key : ∀ x y i j : Bool,
      (∑ k, a x k * (ket (i, j)) (k, y)) = ∑ k, b y k * (ket (i, j)) (x, k) := by
    intro x y i j
    have := congrArg (fun T : H4 →ₗ[ℂ] H4 => T (ket (i, j)) (x, y)) h
    simpa using this
  have e1 := key true false true false
  have e2 := key false true false true
  have e3 := key true false false false
  have e4 := key false false true false
  have e6 := key false false false false
  have e10 := key false true false false
  have e11 := key true false true true
  simp [ket, PiLp.single_apply] at e1 e2 e3 e4 e6 e10 e11
  have hatt : a true true = a false false := e1.trans e6.symm
  refine ⟨a false false, ?_, ?_⟩
  · ext i j
    cases i <;> cases j <;> simp [hatt, e3, e4]
  · ext i j
    cases i <;> cases j <;> simp [← e2, ← e6, ← e10, ← e11]

theorem cada_lado_sozinho_e_mistura :
    ∃ a b : M2, ⟪Ω, esq (a * b) Ω⟫_ℂ ≠ ⟪Ω, esq a Ω⟫_ℂ * ⟪Ω, esq b Ω⟫_ℂ := by
  refine ⟨Matrix.diagonal (fun i : Bool => if i then (1 : ℂ) else 0),
    Matrix.diagonal (fun i : Bool => if i then (0 : ℂ) else 1), ?_⟩
  rw [o_peso_do_lado_esquerdo, o_peso_do_lado_esquerdo, o_peso_do_lado_esquerdo,
    Matrix.diagonal_mul_diagonal]
  simp [Matrix.trace_diagonal]

/-- O par que o psibit lê em `H4`: os dois fatores leem o mesmo peso (igualdade), cada um indexa o espaço inteiro,
não coincidem (só os escalares são comuns), cada um sozinho é mistura (não multiplicativo), e o vetor é fixo por J. -/
theorem iguais_mas_nao_coincidentes :
    (∀ a : M2, ⟪Ω, esq a Ω⟫_ℂ = ⟪Ω, dir a Ω⟫_ℂ)
    ∧ Function.Bijective (fun a : M2 => esq a Ω)
    ∧ Function.Bijective (fun b : M2 => dir b Ω)
    ∧ (∀ a b : M2, esq a = dir b → ∃ c : ℂ, a = c • 1 ∧ b = c • 1)
    ∧ (∃ a b : M2, ⟪Ω, esq (a * b) Ω⟫_ℂ ≠ ⟪Ω, esq a Ω⟫_ℂ * ⟪Ω, esq b Ω⟫_ℂ)
    ∧ J Ω = Ω :=
  ⟨os_dois_lados_leem_o_mesmo_peso, a_indexacao_total, o_outro_fator_tambem_indexa,
    os_dois_fatores_nao_coincidem, cada_lado_sozinho_e_mistura, o_J_fixa_o_vetor⟩

end ParteC

end TGLExt.Candidata21dez

#print axioms TGLExt.Candidata21dez.o_leitor_do_codigo_e_codigo
#print axioms TGLExt.Candidata21dez.nenhuma_negacao_computavel_do_codigo
#print axioms TGLExt.Candidata21dez.o_codigo_que_devolve_a_si
#print axioms TGLExt.Candidata21dez.o_traco_nao_traz_o_sentido
#print axioms TGLExt.Candidata21dez.o_codigo_e_a_maquina_de_leitura
#print axioms TGLExt.Candidata21dez.sem_leitura_todas_as_formulas_sao_o_mesmo_traco
#print axioms TGLExt.Candidata21dez.com_leitura_ha_sentido
#print axioms TGLExt.Candidata21dez.a_leitura_separa_o_que_o_traco_une
#print axioms TGLExt.Candidata21dez.o_outro_fator_tambem_indexa
#print axioms TGLExt.Candidata21dez.o_peso_do_lado_esquerdo
#print axioms TGLExt.Candidata21dez.o_peso_do_lado_direito
#print axioms TGLExt.Candidata21dez.os_dois_lados_leem_o_mesmo_peso
#print axioms TGLExt.Candidata21dez.o_projetor_de_posto_um_pesa_meio
#print axioms TGLExt.Candidata21dez.os_dois_fatores_nao_coincidem
#print axioms TGLExt.Candidata21dez.cada_lado_sozinho_e_mistura
#print axioms TGLExt.Candidata21dez.iguais_mas_nao_coincidentes
