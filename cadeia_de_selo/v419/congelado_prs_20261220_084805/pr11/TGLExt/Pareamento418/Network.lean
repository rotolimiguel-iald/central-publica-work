import TGLExt.Fatoracao418.Dense
import TGLExt.Cota418.RelogioPago
set_option autoImplicit false
set_option maxHeartbeats 4000000
namespace Pair418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OTetoDoCorte TGLExt.OSentidoConstroiONome TGLExt.OTrianguloAberto
open PaidCut418 Factored418

def tag (n i j : ℕ) := n + i*n+j

def edge (n i j : ℕ) : Fm :=
  [[(tag n i j,true),(i,true),(j,false)],[(tag n i j,true),(i,false),(j,true)]]

def network (n : ℕ) : Fm :=
  (List.range n).flatMap fun i => (List.range n).flatMap fun j => edge n i j

end Pair418
