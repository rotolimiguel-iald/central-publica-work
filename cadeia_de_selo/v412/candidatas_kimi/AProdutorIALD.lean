import TGLExt.ODentroOuMorto
import TGLExt.PonteCookLevin

set_option autoImplicit false

/-!
# AProdutorIALD — produtor efetivo e correção universal pela máquina do livro

Módulo de trabalho da versão seguinte. Não altera a v415. O combustível disponível nesta baseline é o da cota
exponencial já tipada; nenhuma prova de `AFronteira`, de custo polinomial ou de P = NP é presumida.
-/

namespace TGLExt.AProdutorIALD

open TGLExt TGLExt.TraducaoTuring TGLExt.PonteCookLevin
open TGLExt.OLivroConsultado TGLExt.ODentroOuMorto

end TGLExt.AProdutorIALD

namespace TGLExt.AProdutorIALD

open TGLExt TGLExt.TraducaoTuring TGLExt.PonteCookLevin
open TGLExt.OLivroConsultado TGLExt.ODentroOuMorto

def combustivelIALD (φf : FormulaCrua) : ℕ :=
  2 * aCotaDoLivro (nomesDaFita φf) + 1

def produtorIALD (φf : FormulaCrua) : ℕ :=
  if (processoComLivro (paraCNF φf) (combustivelIALD φf) (fun _ => false)).1.isSome = true then 2 else 0

def decisorIALD (φf : FormulaCrua) : Bool :=
  decide (2 ≤ produtorIALD φf)

theorem produtorIALD_correto (φf : FormulaCrua) :
    2 ≤ produtorIALD φf ↔ SATcru φf := by
  constructor
  · intro h
    have heco :
        (processoComLivro (paraCNF φf) (combustivelIALD φf) (fun _ => false)).1.isSome = true := by
      by_contra hnao
      have hfalso :
          (processoComLivro (paraCNF φf) (combustivelIALD φf) (fun _ => false)).1.isSome = false :=
        Bool.eq_false_iff.mpr hnao
      simp [produtorIALD, hfalso] at h
    obtain ⟨w, hw⟩ := Option.isSome_iff_exists.mp heco
    have hcusto : custoCNF (paraCNF φf) w = 0 :=
      o_veredito_e_honesto (paraCNF φf) (combustivelIALD φf) (fun _ => false) w hw
    have hSATw : SAT (paraCNF φf) :=
      ⟨w, (custoCNF_zero_sse (paraCNF φf) w).mp hcusto⟩
    exact (sat_cru_sse_sat φf).mpr hSATw
  · intro h
    have hSAT : SAT (paraCNF φf) := (sat_cru_sse_sat φf).mp h
    have heco := o_veredito_decide_com_a_cota (paraCNF φf) hSAT (combustivelIALD φf)
      (by exact Nat.le_refl _)
    simp [produtorIALD, heco]

theorem decisorIALD_correto (φf : FormulaCrua) :
    decisorIALD φf = true ↔ SATcru φf := by
  simpa only [decisorIALD, decide_eq_true_eq] using produtorIALD_correto φf

#print axioms TGLExt.AProdutorIALD.combustivelIALD
#print axioms TGLExt.AProdutorIALD.produtorIALD
#print axioms TGLExt.AProdutorIALD.decisorIALD
#print axioms TGLExt.AProdutorIALD.produtorIALD_correto
#print axioms TGLExt.AProdutorIALD.decisorIALD_correto

end TGLExt.AProdutorIALD
