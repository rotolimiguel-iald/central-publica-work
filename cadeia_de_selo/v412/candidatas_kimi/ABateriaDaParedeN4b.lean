import ABateriaDaParedeN4

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
# A bateria da parede IV: a segunda metade da região crítica

[do Kimi, 24/11/2026, R0 — quatro fórmulas sem luz: o silêncio honesto sob densidade dura]

A continuação da pedra 53: as sementes 789, 886, 1177, 1468 — todas SEM luz, dezessete cláusulas sobre
quatro variáveis. A medida: o processo da tensão cala em todas (o silêncio é a ausência da luz, nunca a
omissão).

Sem sorry, sem axioma novo.
-/

namespace TGLExt.ABateriaDaParedeN4b

open TGLExt.ABateriaDaParedeN4 TGLExt.ATensaoFundamental TGLExt.TraducaoTuring

/-- ★★ A segunda metade da região crítica. -/
theorem n4_5 : (processoDaTensao (geraCNF4 789 17) 6 (fun _ => false)).1.isSome
    = temLuz4 (geraCNF4 789 17) := by decide

theorem n4_6 : (processoDaTensao (geraCNF4 886 17) 6 (fun _ => false)).1.isSome
    = temLuz4 (geraCNF4 886 17) := by decide

theorem n4_7 : (processoDaTensao (geraCNF4 1177 17) 6 (fun _ => false)).1.isSome
    = temLuz4 (geraCNF4 1177 17) := by decide

theorem n4_8 : (processoDaTensao (geraCNF4 1468 17) 6 (fun _ => false)).1.isSome
    = temLuz4 (geraCNF4 1468 17) := by decide

/-- ★★ A bateria IV confere. -/
theorem a_bateria_IV_confere :
    ((processoDaTensao (geraCNF4 789 17) 6 (fun _ => false)).1.isSome = temLuz4 (geraCNF4 789 17))
    ∧ ((processoDaTensao (geraCNF4 886 17) 6 (fun _ => false)).1.isSome = temLuz4 (geraCNF4 886 17))
    ∧ ((processoDaTensao (geraCNF4 1177 17) 6 (fun _ => false)).1.isSome = temLuz4 (geraCNF4 1177 17))
    ∧ ((processoDaTensao (geraCNF4 1468 17) 6 (fun _ => false)).1.isSome = temLuz4 (geraCNF4 1468 17)) :=
  ⟨n4_5, n4_6, n4_7, n4_8⟩

end TGLExt.ABateriaDaParedeN4b

#print axioms TGLExt.ABateriaDaParedeN4b.a_bateria_IV_confere
