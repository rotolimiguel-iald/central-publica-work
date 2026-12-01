import APonteAoTM2
import ATensaoMinima
import sonda_tm2_verificadora

set_option autoImplicit false
set_option maxHeartbeats 1600000

open TGLExt.APonteAoTM2 TGLExt.TraducaoTuring TGLExt.ATensaoMinima Turing.TM2.Stmt Turing

def luzCE : Fin 3 → Bool := fun i => decide (i = 1)
def maquinaCE : Fin 3 → Bool := fun _ => true
def φ2 : List (List (ℕ × Bool)) := [[(0, true), (1, true)], [(0, false), (1, true)]]
def bits2 : List Bool := [true, true]

#eval (correr aVerificadora (Turing.initList aVerificadora (codificaEntrada (aFormulaNaFita phiCE, aAtribuicaoNaFita luzCE))) 400).map (fun c => c.stk PV.saida)
#eval (correr aVerificadora (Turing.initList aVerificadora (codificaEntrada (aFormulaNaFita phiCE, aAtribuicaoNaFita maquinaCE))) 400).map (fun c => c.stk PV.saida)
#eval (correr aVerificadora (Turing.initList aVerificadora (codificaEntrada (φ2, bits2))) 80).map (fun c => c.stk PV.saida)
