import BootstrapReadStep
import TGLExt.MinimoFuncionalDeEnergia

set_option autoImplicit false

/-!
Ligação semântica exigida pela ORDEM-011 r2. O código operacional continua
lendo `custoCNF`; a prova identifica essa leitura com a energia da penalidade
no vetor de base correspondente ao ponto efetivamente visitado. Não constrói
a matriz de dimensão 2^n nem atribui à leitura um custo TM2 não demonstrado.
-/

namespace TGLExt.BootstrapReadStep

open TGLExt.TraducaoTuring TGLExt.OPassoFiel TGLExt.ODentroOuMorto
open TGLExt.EquationOfTruth TGLExt.MinimoFuncionalDeEnergia
open scoped InnerProductSpace

/-- A representação esparsa do ponto tem energia exatamente igual ao custo inteiro lido. -/
theorem penalty_read_on_basis {n : ℕ} (φ : CNF n) (w : Fin n → Bool) :
    ⟪EuclideanSpace.single w (1 : ℂ),
      penalty (fun j : Fin φ.length => opDaInstancia (custoDaOcorrencia φ j))
        (EuclideanSpace.single w (1 : ℂ))⟫_ℂ = (custoCNF φ w : ℂ) := by
  rw [← o_operador_do_custo_da_formula_e_a_penalidade_das_clausulas,
    opDaInstancia_single, inner_smul_right]
  simp [EuclideanSpace.inner_single_left]

/-- O teste efetivo do bootstrap é o teste de energia zero no ponto após a descida. -/
theorem readStep_true_iff_penalty_zero {n : ℕ} (φ : CNF n) (c : Config n) :
    let w := (descerGenerico passoFiel φ c.esp φ.length ([], c.ponto)).2
    readStep φ c = .inr true ↔
      RCLike.re ⟪EuclideanSpace.single w (1 : ℂ),
        penalty (fun j : Fin φ.length => opDaInstancia (custoDaOcorrencia φ j))
          (EuclideanSpace.single w (1 : ℂ))⟫_ℂ = 0 := by
  dsimp only
  rw [readStep_true_iff_zero, penalty_read_on_basis]
  simp

/-- O mesmo teste chega ao Nome pelos núcleos dos vínculos já tipados na v415. -/
theorem readStep_true_iff_in_name {n : ℕ} (φ : CNF n) (c : Config n) :
    let w := (descerGenerico passoFiel φ c.esp φ.length ([], c.ponto)).2
    readStep φ c = .inr true ↔
      EuclideanSpace.single w (1 : ℂ) ∈
        ⨅ j : Fin φ.length, (opDaInstancia (custoDaOcorrencia φ j)).ker := by
  dsimp only
  rw [← o_nome_da_formula_e_a_intersecao_dos_nucleos,
    ← a_energia_e_zero_exatamente_no_nome]
  rw [o_operador_do_custo_da_formula_e_a_penalidade_das_clausulas]
  exact readStep_true_iff_penalty_zero φ c

#print axioms penalty_read_on_basis
#print axioms readStep_true_iff_penalty_zero
#print axioms readStep_true_iff_in_name

end TGLExt.BootstrapReadStep
