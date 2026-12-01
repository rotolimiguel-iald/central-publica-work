import ADescidaPinadaEmMemoria

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

open TGLExt.TraducaoTuring TGLExt.ADescidaPinadaEmMemoria

/-- Cadeia forçada sob a porta d=x₀: sob d=T, x₁ forçado; sob d,x₁: contradição por x₂ condenada.
A luz mora em d=F (com x₃=T). SAT. -/
def phiCadeiaEscura : CNF 4 :=
  [ [⟨0, true⟩, ⟨3, true⟩],              -- D₀: d ∨ x₃
    [⟨0, false⟩, ⟨1, true⟩],             -- A₀: ¬d ∨ x₁
    [⟨0, false⟩, ⟨1, false⟩, ⟨2, true⟩], -- A₁: ¬d ∨ ¬x₁ ∨ x₂
    [⟨0, false⟩, ⟨1, false⟩, ⟨2, false⟩] -- A₂: ¬d ∨ ¬x₁ ∨ ¬x₂
  ]

-- o traço: o livro e o espectro final em combustíveis crescentes
#eval oLivroAoFim phiCadeiaEscura 6
#eval oLivroAoFim phiCadeiaEscura 12
#eval oLivroAoFim phiCadeiaEscura 24
#eval oLivroAoFim phiCadeiaEscura 48
#eval (processoComPodaM phiCadeiaEscura 48 (fun _ => false)).1.isSome
#eval (processoComPodaM phiCadeiaEscura 200 (fun _ => false)).1.isSome
