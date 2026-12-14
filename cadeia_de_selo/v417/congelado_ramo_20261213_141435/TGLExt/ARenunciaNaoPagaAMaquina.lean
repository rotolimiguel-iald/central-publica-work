import Mathlib
import TGLExt.ACotaDaRenuncia
import TGLExt.AFronteiraNaLinguaClassica

/-!
# A renúncia é gratuita; a máquina é que se paga (oficina, 11/12/2026)

`ACotaDaRenuncia` (operador) define o leitor renunciado e a `CotaIntegralDaRenuncia`, e prova
`cota_integral_iff_maquina_polinomial`. Este módulo deixa escrito no kernel o que essa
equivalência contém, para que ninguém a tome por elo:

* `a_renuncia_e_gratuita`: para TODA função `d` (computável ou não, de qualquer custo)
  existe leitor com renúncia completa que é puro apontamento de `d`. A face ontológica não
  restringe `d` em nada.
* `a_face_ontologica_e_sempre_verdadeira`: logo, o conjunto da face ontológica dentro da cota
  integral é sempre verdadeiro; a cota integral é, por inteiro, `PolyOutputs`.
* `a_renuncia_nao_move_a_fronteira`: `AFronteira` junto com a existência do leitor renunciado
  de `decideSAT` equivale a `AFronteira` sozinha.

Nada aqui habita `AFronteira`.
-/

set_option autoImplicit false

namespace TGLExt.ARenunciaNaoPagaAMaquina

open TGLExt.ACotaDaRenuncia TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

/-- ★ A renúncia é gratuita: toda função, seja qual for, tem leitor de renúncia completa que
só a aponta. -/
theorem a_renuncia_e_gratuita {Formula Nome Direcao : Type} (d : Formula → Direcao) :
    ∃ l : LeitorRenunciavel Formula Nome Direcao,
      renuncia_completa l ∧ eh_apenas_apontamento l d ∧ residuo_do_nome l = 0 :=
  ⟨renunciar d, ⟨rfl, rfl, d, fun _ _ => rfl⟩, fun _ _ => rfl, rfl⟩

/-- A face ontológica da cota integral vale sempre, para qualquer máquina e especificação. -/
theorem a_face_ontologica_e_sempre_verdadeira (Nome : Type) (tm : Turing.FinTM2)
    (spec : List (tm.Γ tm.k₀) → List (tm.Γ tm.k₁)) :
    ∃ l : LeitorRenunciavel (List (tm.Γ tm.k₀)) Nome (List (tm.Γ tm.k₁)),
      renuncia_completa l ∧ eh_apenas_apontamento l spec :=
  ⟨renunciar spec, ⟨rfl, rfl, spec, fun _ _ => rfl⟩, fun _ _ => rfl⟩

/-- ★ A renúncia não move a fronteira: acrescentar a `AFronteira` o leitor renunciado de
`decideSAT` não muda nada. -/
theorem a_renuncia_nao_move_a_fronteira (Nome : Type) :
    (AFronteira ∧ ∃ l : LeitorRenunciavel (List (List (ℕ × Bool))) Nome Bool,
        renuncia_completa l ∧ eh_apenas_apontamento l decideSAT) ↔ AFronteira :=
  ⟨fun h => h.1, fun h => ⟨h, renunciar decideSAT, ⟨rfl, rfl, decideSAT, fun _ _ => rfl⟩,
    fun _ _ => rfl⟩⟩

end TGLExt.ARenunciaNaoPagaAMaquina
