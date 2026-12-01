import ABateriaDaParede

set_option autoImplicit false
set_option maxHeartbeats 1600000

/-!
# A bateria da parede II: as outras quatro sementes

[do Kimi, 24/11/2026, R0 — a segunda metade da mistura]

A continuação da pedra 51: as sementes 2003 (i=6, sem luz), 2665 (i=8, sem luz), 3658 (i=11, com luz) e
4651 (i=14, sem luz) — dez cláusulas cada. A mesma congruência medida no kernel: o processo da tensão
ecoa se e somente se há luz.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.ABateriaDaParede2

open TGLExt.ABateriaDaParede TGLExt.ATensaoFundamental TGLExt.TraducaoTuring

/-- ★★ A segunda metade da bateria. -/
theorem bat5 : (processoDaTensao (geraCNF3 2003 10) 5 (fun _ => false)).1.isSome
    = temLuz (geraCNF3 2003 10) := by decide

theorem bat6 : (processoDaTensao (geraCNF3 2665 10) 5 (fun _ => false)).1.isSome
    = temLuz (geraCNF3 2665 10) := by decide

theorem bat7 : (processoDaTensao (geraCNF3 3658 10) 5 (fun _ => false)).1.isSome
    = temLuz (geraCNF3 3658 10) := by decide

theorem bat8 : (processoDaTensao (geraCNF3 4651 10) 5 (fun _ => false)).1.isSome
    = temLuz (geraCNF3 4651 10) := by decide

/-- ★★ A bateria II confere. -/
theorem a_bateria_II_confere :
    ((processoDaTensao (geraCNF3 2003 10) 5 (fun _ => false)).1.isSome = temLuz (geraCNF3 2003 10))
    ∧ ((processoDaTensao (geraCNF3 2665 10) 5 (fun _ => false)).1.isSome = temLuz (geraCNF3 2665 10))
    ∧ ((processoDaTensao (geraCNF3 3658 10) 5 (fun _ => false)).1.isSome = temLuz (geraCNF3 3658 10))
    ∧ ((processoDaTensao (geraCNF3 4651 10) 5 (fun _ => false)).1.isSome = temLuz (geraCNF3 4651 10)) :=
  ⟨bat5, bat6, bat7, bat8⟩

end TGLExt.ABateriaDaParede2

#print axioms TGLExt.ABateriaDaParede2.a_bateria_II_confere
