import Mathlib

/-!
# A máquina lê o próprio código

Dois teoremas conhecidos da computabilidade (Kleene, 1938; Rogers), tomados da Mathlib e
escritos com o nome da casa:

* `★ a_maquina_le_o_proprio_codigo`: para toda função parcial computável `f` que recebe um
  código e uma entrada, existe um código `c` cuja execução é `f` aplicada ao próprio `c`.
* `todo_transformador_de_codigo_tem_ponto_fixo`: toda transformação computável de códigos tem
  um código que ela não muda no que ele calcula.

O que NÃO está aqui: nenhuma contagem de passos. `AFronteira` segue `[OPEN]`.
-/

set_option autoImplicit false

namespace TGLExt.AMaquinaLeOProprioCodigo

open Nat.Partrec

/-- ★ A máquina lê o próprio código: existe um código cuja execução é `f` aplicada a ele mesmo. -/
theorem a_maquina_le_o_proprio_codigo {f : Code → ℕ →. ℕ} (hf : Partrec₂ f) :
    ∃ c : Code, Code.eval c = f c :=
  Code.fixed_point₂ hf

/-- Toda transformação computável de códigos tem um ponto fixo no que o código calcula. -/
theorem todo_transformador_de_codigo_tem_ponto_fixo {f : Code → Code} (hf : Computable f) :
    ∃ c : Code, Code.eval (f c) = Code.eval c :=
  Code.fixed_point hf

end TGLExt.AMaquinaLeOProprioCodigo
