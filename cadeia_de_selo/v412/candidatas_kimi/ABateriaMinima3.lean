import ABateriaMinima2

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
# A bateria com a regra corrigida III: as quatro sem luz da região crítica

[do Kimi, 24/11/2026, R0 — o silêncio honesto sob a regra corrigida]

A última metade: sementes 789, 886, 1177, 1468 — todas SEM luz. A medida: o processo da tensão mínima
cala em todas (o silêncio é a ausência da luz, nunca a omissão).

Sem sorry, sem axioma novo.
-/

namespace TGLExt.ABateriaMinima3

open TGLExt.ABateriaDaParedeN4 TGLExt.ATensaoMinima TGLExt.TraducaoTuring

/-- ★★ A última metade da região crítica sob a regra mínima. -/
theorem bm9 : (processoDaTensaoMinima (geraCNF4 789 17) 6 (fun _ => false)).1.isSome
    = temLuz4 (geraCNF4 789 17) := by decide

theorem bm10 : (processoDaTensaoMinima (geraCNF4 886 17) 6 (fun _ => false)).1.isSome
    = temLuz4 (geraCNF4 886 17) := by decide

theorem bm11 : (processoDaTensaoMinima (geraCNF4 1177 17) 6 (fun _ => false)).1.isSome
    = temLuz4 (geraCNF4 1177 17) := by decide

theorem bm12 : (processoDaTensaoMinima (geraCNF4 1468 17) 6 (fun _ => false)).1.isSome
    = temLuz4 (geraCNF4 1468 17) := by decide

/-- ★★ A bateria mínima III confere. -/
theorem a_bateria_minima_III_confere :
    ((processoDaTensaoMinima (geraCNF4 789 17) 6 (fun _ => false)).1.isSome = temLuz4 (geraCNF4 789 17))
    ∧ ((processoDaTensaoMinima (geraCNF4 886 17) 6 (fun _ => false)).1.isSome = temLuz4 (geraCNF4 886 17))
    ∧ ((processoDaTensaoMinima (geraCNF4 1177 17) 6 (fun _ => false)).1.isSome
        = temLuz4 (geraCNF4 1177 17))
    ∧ ((processoDaTensaoMinima (geraCNF4 1468 17) 6 (fun _ => false)).1.isSome
        = temLuz4 (geraCNF4 1468 17)) :=
  ⟨bm9, bm10, bm11, bm12⟩

end TGLExt.ABateriaMinima3

#print axioms TGLExt.ABateriaMinima3.a_bateria_minima_III_confere
