import TGLExt.Fronteira418.UmaTransicao
import TGLExt.Psibit

/-!
# O psibit como fonte de uma transição completa

[INPUT/ONTO] O objeto é o psibit. [REAL] Sua travessia `diagExpect` é
idempotente e forma uma `Maquina` com relógio constante um. O retorno é o
colapso do estado. Isto constrói a fonte, não o envio SAT nem o salto TM2.
-/
set_option autoImplicit false
noncomputable section
namespace Fronteira418

open TGLExt TGLExt.ALigacaoComORelogio TGLExt.Psibit

/-- A fonte do psibit: estados 2×2, colapso e uma única transição. -/
def fontePsibit : Maquina where
  X := Matrix (Fin 2) (Fin 2) ℂ
  p := diagExpect
  T := fun _ => 1
  para := fun x => diagExpect_idem x

theorem fonte_psibit_tem_um_ciclo (x : fontePsibit.X) :
    fontePsibit.T x = 1 := rfl

theorem retorno_psibit (x : fontePsibit.X) :
    fontePsibit.e x = diagExpect x := by
  rfl

end Fronteira418

#print axioms Fronteira418.fontePsibit
#print axioms Fronteira418.fonte_psibit_tem_um_ciclo
#print axioms Fronteira418.retorno_psibit
