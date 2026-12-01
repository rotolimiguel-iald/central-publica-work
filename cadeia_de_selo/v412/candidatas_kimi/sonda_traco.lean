import ADescidaPinadaEmMemoria

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

open TGLExt.TraducaoTuring TGLExt.ADescidaPinadaEmMemoria TGLExt.APodaFechaOContorno TGLExt.OSolverGF2
open TGLExt.OFechoDoCampo TGLExt.OPassoFiel TGLExt.AparedeDoPassoIngenuo TGLExt.AMorteEARessurreicao
open TGLExt.ATensaoMinima TGLExt.ATensaoFundamental

def phiCE2 : CNF 4 :=
  [ [⟨0, true⟩, ⟨3, true⟩],
    [⟨0, false⟩, ⟨1, true⟩],
    [⟨0, false⟩, ⟨1, false⟩, ⟨2, true⟩],
    [⟨0, false⟩, ⟨1, false⟩, ⟨2, false⟩]
  ]

def bits (x : Fin 4 → Bool) : List Bool := [x 0, x 1, x 2, x 3]

-- o fecho do campo no início
#eval fechoDoCampo phiCE2 6 []
-- o ponto da ressurreição no fecho
#eval bits (ressurreicaoConstrutiva (fechoDoCampo phiCE2 6 []))
-- o poço da descida fiel
#eval bits ((descerGenerico passoFiel phiCE2 (fechoDoCampo phiCE2 6 []) phiCE2.length
  ([], ressurreicaoConstrutiva (fechoDoCampo phiCE2 6 []))).2)
-- o custo no poço
#eval custoCNF phiCE2 ((descerGenerico passoFiel phiCE2 (fechoDoCampo phiCE2 6 []) phiCE2.length
  ([], ressurreicaoConstrutiva (fechoDoCampo phiCE2 6 []))).2)
