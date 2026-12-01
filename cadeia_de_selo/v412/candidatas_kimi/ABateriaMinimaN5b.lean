import ABateriaMinimaN5

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
# A bateria da parede VI: n = 5, a segunda metade — as sem luz

[do Kimi, 24/11/2026, R0 — o silêncio honesto sob estresse em n = 5]

A continuação da pedra 62: as sementes 207, 401, 498, 595 — todas SEM luz, na densidade crítica de n = 5.
A medida: o processo da tensão mínima cala em todas.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.ABateriaMinimaN5b

open TGLExt.ABateriaDaParedeN4 TGLExt.ABateriaMinimaN5 TGLExt.ATensaoMinima TGLExt.TraducaoTuring

/-- ★★ A região crítica em n = 5, segunda metade (sementes 207, 401, 498, 595: todas sem luz). -/
theorem n5_5 : (processoDaTensaoMinima (geraCNF5 207 21) 7 (fun _ => false)).1.isSome
    = temLuz5 (geraCNF5 207 21) := by decide

theorem n5_6 : (processoDaTensaoMinima (geraCNF5 401 21) 7 (fun _ => false)).1.isSome
    = temLuz5 (geraCNF5 401 21) := by decide

theorem n5_7 : (processoDaTensaoMinima (geraCNF5 498 21) 7 (fun _ => false)).1.isSome
    = temLuz5 (geraCNF5 498 21) := by decide

theorem n5_8 : (processoDaTensaoMinima (geraCNF5 595 21) 7 (fun _ => false)).1.isSome
    = temLuz5 (geraCNF5 595 21) := by decide

/-- ★★ A bateria VI confere. **A regra corrigida sob estresse: 25/25** (a bateria toda 16 + o
contraexemplo + as 8 de n = 5). -/
theorem a_bateria_VI_confere :
    ((processoDaTensaoMinima (geraCNF5 207 21) 7 (fun _ => false)).1.isSome = temLuz5 (geraCNF5 207 21))
    ∧ ((processoDaTensaoMinima (geraCNF5 401 21) 7 (fun _ => false)).1.isSome = temLuz5 (geraCNF5 401 21))
    ∧ ((processoDaTensaoMinima (geraCNF5 498 21) 7 (fun _ => false)).1.isSome = temLuz5 (geraCNF5 498 21))
    ∧ ((processoDaTensaoMinima (geraCNF5 595 21) 7 (fun _ => false)).1.isSome
        = temLuz5 (geraCNF5 595 21)) :=
  ⟨n5_5, n5_6, n5_7, n5_8⟩

end TGLExt.ABateriaMinimaN5b

#print axioms TGLExt.ABateriaMinimaN5b.a_bateria_VI_confere
