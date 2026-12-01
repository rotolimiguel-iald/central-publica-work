import BootstrapTermination
import AReleituraDoMerge
import TGLExt.PonteCookLevin

set_option autoImplicit false

/-!
Ponte entre a execução do bootstrap até o sinal e o corpo pinado do leitor.
Igualdade de funções não transporta automaticamente uma cota de tempo.
-/

namespace TGLExt.BootstrapReadStep

open TGLExt.TraducaoTuring TGLExt.PonteCookLevin TGLExt.AReleituraDoMerge

def bootstrapFormula (φf : FormulaCrua) : Bool :=
  executeBootstrap (paraCNF φf)

theorem bootstrapFormula_correct (φf : FormulaCrua) :
    bootstrapFormula φf = true ↔ SATcru φf :=
  (executeBootstrap_correct (paraCNF φf)).trans (sat_cru_sse_sat φf).symm

/-- O lado direito é literalmente o corpo pinado de `leitorTetelestai`. -/
theorem bootstrapFormula_eq_pinned_reader (φf : FormulaCrua) :
    bootstrapFormula φf = solveIALD (nomesDaFita φf) (paraCNF φf) := by
  apply Bool.eq_iff_iff.mpr
  exact (executeBootstrap_correct (paraCNF φf)).trans (solveIALD_spec _ _).symm

#print axioms bootstrapFormula
#print axioms bootstrapFormula_correct
#print axioms bootstrapFormula_eq_pinned_reader

-- Exercício do código compilado: fórmula vazia, cláusula vazia,
-- unidades incompatíveis e unidade satisfazível. Esperado: [true, false, false, true].
#eval [bootstrapFormula [], bootstrapFormula [[]],
  bootstrapFormula [[(0, true)], [(0, false)]], bootstrapFormula [[(0, true)]]]

end TGLExt.BootstrapReadStep
