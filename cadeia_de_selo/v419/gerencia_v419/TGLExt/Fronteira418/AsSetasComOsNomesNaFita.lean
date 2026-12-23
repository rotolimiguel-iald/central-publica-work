import TGLExt.Fronteira418.AsSetasComOsNomes

set_option autoImplicit false

/-!
# Regressão na fita: a máquina das setas não lê os Nomes

O módulo `AsSetasComOsNomes` prova a falha da função `leSetas`. Aqui a mesma
falha é observada na execução concreta de `setTM`, com sua saída e seu relógio.
-/

namespace Fronteira418.SetasComNomes

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.AMaquinaDasSetas TGLExt.ALeituraDasSetas

/-- Na forma satisfazível com os Nomes, `setTM` para e escreve `false` dentro
 do relógio polinomial, enquanto `decideSAT` responde `true`. -/
theorem a_parede_dos_nomes_na_fita :
    Nonempty (Turing.TM2OutputsInTime setTM
      (codificaSoFormula (formaComNomes 3 duplaSobXZero))
      (some (codificaSaida false))
      (relogio.eval (codificaSoFormula (formaComNomes 3 duplaSobXZero)).length)) ∧
      decideSAT (formaComNomes 3 duplaSobXZero) = true := by
  have run := setas_saida (formaComNomes 3 duplaSobXZero)
  rw [as_setas_leem_a_forma_sem_nome] at run
  exact ⟨run, a_forma_da_dupla_tem_nome⟩

end Fronteira418.SetasComNomes

#print axioms Fronteira418.SetasComNomes.a_parede_dos_nomes_na_fita
