import ABateriaDaParedeN4b
import ABateriaMinima

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
# A bateria com a regra corrigida II: n = 4, a região crítica

[do Kimi, 24/11/2026, R0 — as oito fórmulas da bateria III–IV sob a tensão mínima]

A mesma congruência, na região crítica do limiar (n = 4, 17 cláusulas): o processo da tensão mínima ecoa
se e somente se há luz. Primeira metade: sementes 13, 110, 207, 304.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.ABateriaMinima2

open TGLExt.ABateriaDaParedeN4 TGLExt.ATensaoMinima TGLExt.TraducaoTuring

/-- ★★ A região crítica sob a regra mínima, primeira metade. -/
theorem bm5 : (processoDaTensaoMinima (geraCNF4 13 17) 6 (fun _ => false)).1.isSome
    = temLuz4 (geraCNF4 13 17) := by decide

theorem bm6 : (processoDaTensaoMinima (geraCNF4 110 17) 6 (fun _ => false)).1.isSome
    = temLuz4 (geraCNF4 110 17) := by decide

theorem bm7 : (processoDaTensaoMinima (geraCNF4 207 17) 6 (fun _ => false)).1.isSome
    = temLuz4 (geraCNF4 207 17) := by decide

theorem bm8 : (processoDaTensaoMinima (geraCNF4 304 17) 6 (fun _ => false)).1.isSome
    = temLuz4 (geraCNF4 304 17) := by decide

/-- ★★ A bateria mínima II confere (primeira metade). -/
theorem a_bateria_minima_II_confere :
    ((processoDaTensaoMinima (geraCNF4 13 17) 6 (fun _ => false)).1.isSome = temLuz4 (geraCNF4 13 17))
    ∧ ((processoDaTensaoMinima (geraCNF4 110 17) 6 (fun _ => false)).1.isSome = temLuz4 (geraCNF4 110 17))
    ∧ ((processoDaTensaoMinima (geraCNF4 207 17) 6 (fun _ => false)).1.isSome = temLuz4 (geraCNF4 207 17))
    ∧ ((processoDaTensaoMinima (geraCNF4 304 17) 6 (fun _ => false)).1.isSome
        = temLuz4 (geraCNF4 304 17)) :=
  ⟨bm5, bm6, bm7, bm8⟩

end TGLExt.ABateriaMinima2

#print axioms TGLExt.ABateriaMinima2.a_bateria_minima_II_confere
