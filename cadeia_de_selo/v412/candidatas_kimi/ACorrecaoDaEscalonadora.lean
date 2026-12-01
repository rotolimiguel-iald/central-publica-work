import AMaquinaDoEscalonado

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
# A correção da escalonadora — a saída é o escalonado, para toda entrada (pedra 91)

[do Kimi, 27/11/2026, R0 — a segunda pedra da campanha da passagem: as lemas de passo]

## A arquitetura da prova

O padrão da verificadora da cadeia 81–84: a configuração por nome (`aConfigE` sobre o `stkDeE` das 18
pilhas), as lemas de passo abrindo o `Turing.FinTM2.step` por `simp`, e a composição pelo `correr_add`.
A forma da correção, por fases: cada fase leva a sua lema de passo, e o laço de cada fase fecha na fase
seguinte com o conteúdo transformado.

## O que fica provado nesta pedra

1. `stkDeE`, `aConfigE` — a configuração da escalonadora por nome.
2. As lemas de passo das fases, em blocos por fase.
3. Os laços das fases (cada um fecha na fase seguinte com o conteúdo transformado).

Sem sorry, sem axioma novo.
-/

namespace TGLExt.ACorrecaoDaEscalonadora

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2 TGLExt.ATensaoMinima Turing.TM2.Stmt Turing
open TGLExt.OSolverGF2 TGLExt.AVerificadoraTM2 TGLExt.AMorteEARessurreicao TGLExt.AMaquinaDoEscalonado

/-- [DEF] As pilhas da escalonadora por nome: a `stkDeE` das 18 pilhas. -/
def stkDeE (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    PVE → List SimboloE
  | PVE.entrada => e
  | PVE.saida => sa
  | PVE.trabalho => tr
  | PVE.auxMask => am
  | PVE.auxVal => av
  | PVE.pivots => pi
  | PVE.auxPivots => ap
  | PVE.conta => c
  | PVE.auxQ => q
  | PVE.posQ => pq
  | PVE.auxQ2 => q2
  | PVE.ticksBuf => tb
  | PVE.pivM => pm
  | PVE.pivV => pv
  | PVE.auxPivM => apm
  | PVE.maskRed => mr
  | PVE.auxM2 => am2
  | PVE.valRed => vr

/-- [DEF] A configuração da escalonadora por nome: a fase, o estado interno, as pilhas. -/
def aConfigE (l : Option FaseE) (v : EstadoE)
    (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    aEscalonadora.Cfg :=
  ⟨l, v, stkDeE e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr⟩

/-- O passo abre a máquina: o simp-set da casa. -/
theorem passo_leEquacao_b0 (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora (aConfigE (some FaseE.leEquacao) v (SimboloE.b0 :: e) sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.leEquacao) { v with achou := some SimboloE.b0 } e sa (SimboloE.b0 :: tr) am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  have h1 : (SimboloE.b0 == SimboloE.fim) = false := rfl
  have h2 : (SimboloE.b0 == SimboloE.sep) = false := rfl
  rw [h1, h2, cond_false, cond_false]
  congr
  try (funext k; cases k <;> rfl)
  try rfl


/-- ★ O PASSO DO FIM: com o terminador na entrada, a leEquacao finaliza. -/
theorem passo_leEquacao_fim (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora (aConfigE (some FaseE.leEquacao) v (SimboloE.fim :: e) sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.finaliza) { v with achou := some SimboloE.fim } e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO SEPARADOR: com o separador na entrada, a leEquacao fecha a equação e restaura o
trabalho. -/
theorem passo_leEquacao_sep (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora (aConfigE (some FaseE.leEquacao) v (SimboloE.sep :: e) sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraTrab) { v with achou := some SimboloE.sep } e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  have h1 : (SimboloE.sep == SimboloE.fim) = false := rfl
  rw [h1, cond_false]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO VALOR NA RESTAURAÇÃO: o símbolo do valor no trabalho desce ao auxVal. -/
theorem passo_restauraTrab_valor (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (b : Bool) :
    Turing.FinTM2.step aEscalonadora (aConfigE (some FaseE.restauraTrab) v e sa (simboloDeValor b :: tr) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraTrab) { v with achou := some (simboloDeValor b) } e sa tr am (simboloDeValor b :: av) pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  cases b
  · simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
      simboloDeValor]
    congr
    try (funext k; cases k <;> rfl)
    try rfl
  · simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
      simboloDeValor]
    congr
    try (funext k; cases k <;> rfl)
    try rfl

/-- ★ O PASSO DO BIT NA RESTAURAÇÃO: o bit da máscara no trabalho desce ao auxMask. -/
theorem passo_restauraTrab_bit (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (b : Bool) :
    Turing.FinTM2.step aEscalonadora (aConfigE (some FaseE.restauraTrab) v e sa (simboloDeBit b :: tr) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraTrab) { v with achou := some (simboloDeBit b) } e sa tr (simboloDeBit b :: am) av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  cases b
  · simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
      simboloDeBit]
    have h1 : (SimboloE.b0 == SimboloE.v1) = false := by decide
    have h2 : (SimboloE.b0 == SimboloE.v0) = false := by decide
    rw [h1, Bool.false_or, h2, cond_false]
    congr
    try (funext k; cases k <;> rfl)
    try rfl
  · simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
      simboloDeBit]
    have h1 : (SimboloE.b1 == SimboloE.v1) = false := by decide
    have h2 : (SimboloE.b1 == SimboloE.v0) = false := by decide
    rw [h1, Bool.false_or, h2, cond_false]
    congr
    try (funext k; cases k <;> rfl)
    try rfl

/-- ★ O PASSO DO ESVAZIO NA RESTAURAÇÃO: o trabalho vazio passa à leitura do pivô. -/
theorem passo_restauraTrab_vazio (v : EstadoE) (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora (aConfigE (some FaseE.restauraTrab) v e sa [] am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.lePivo) { v with achou := none } e sa [] am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl


/-- ★ O PASSO DO VALOR DO PIVÔ: a leitura do pivô começa pelo valor. -/
theorem passo_lePivo_valor (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (b : Bool) :
    Turing.FinTM2.step aEscalonadora (aConfigE (some FaseE.lePivo) v e sa tr am av (simboloDeValor b :: pi) ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.lePivo) { v with achou := some (simboloDeValor b) } e sa tr am av pi ap c q pq q2 tb pm (simboloDeValor b :: pv) apm mr am2 vr) := by
  cases b
  · simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
      simboloDeValor]
    have h1 : (SimboloE.v0 == SimboloE.sep) = false := by decide
    have h2 : (SimboloE.v0 == SimboloE.tick) = false := by decide
    rw [h1, cond_false, h2, cond_false]
    congr
    try (funext k; cases k <;> rfl)
    try rfl
  · simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
      simboloDeValor]
    have h1 : (SimboloE.v1 == SimboloE.sep) = false := by decide
    have h2 : (SimboloE.v1 == SimboloE.tick) = false := by decide
    rw [h1, cond_false, h2, cond_false]
    congr
    try (funext k; cases k <;> rfl)
    try rfl

/-- ★ O PASSO DO BIT DO PIVÔ: os bits da máscara do pivô descem ao pivM. -/
theorem passo_lePivo_bit (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (b : Bool) :
    Turing.FinTM2.step aEscalonadora (aConfigE (some FaseE.lePivo) v e sa tr am av (simboloDeBit b :: pi) ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.lePivo) { v with achou := some (simboloDeBit b) } e sa tr am av pi ap c q pq q2 tb (simboloDeBit b :: pm) pv apm mr am2 vr) := by
  cases b
  · simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
      simboloDeBit]
    have h1 : (SimboloE.b0 == SimboloE.sep) = false := by decide
    have h2 : (SimboloE.b0 == SimboloE.tick) = false := by decide
    have h3 : (SimboloE.b0 == SimboloE.v1) = false := by decide
    have h4 : (SimboloE.b0 == SimboloE.v0) = false := by decide
    rw [h1, cond_false, h2, cond_false, h3, Bool.false_or, h4, cond_false]
    congr
    try (funext k; cases k <;> rfl)
    try rfl
  · simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
      simboloDeBit]
    have h1 : (SimboloE.b1 == SimboloE.sep) = false := by decide
    have h2 : (SimboloE.b1 == SimboloE.tick) = false := by decide
    have h3 : (SimboloE.b1 == SimboloE.v1) = false := by decide
    have h4 : (SimboloE.b1 == SimboloE.v0) = false := by decide
    rw [h1, cond_false, h2, cond_false, h3, Bool.false_or, h4, cond_false]
    congr
    try (funext k; cases k <;> rfl)
    try rfl

/-- ★ O PASSO DO TICK DO PIVÔ: a posição anotada desce à conta (e à cópia). -/
theorem passo_lePivo_tick (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora (aConfigE (some FaseE.lePivo) v e sa tr am av (SimboloE.tick :: pi) ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.lePivo) { v with achou := some SimboloE.tick } e sa tr am av pi ap (SimboloE.tick :: c) q pq q2 (SimboloE.tick :: tb) pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  have h1 : (SimboloE.tick == SimboloE.sep) = false := by decide
  rw [h1, cond_false]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO SEPARADOR DO PIVÔ: fechado o pivô, à restauração da máscara. -/
theorem passo_lePivo_sep (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora (aConfigE (some FaseE.lePivo) v e sa tr am av (SimboloE.sep :: pi) ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraPivM) { v with achou := some SimboloE.sep } e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO ESVAZIO DO PIVÔ: a pilha dos pivôs vazia passa à decisão. -/
theorem passo_lePivo_vazio (v : EstadoE) (e sa tr am av ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora (aConfigE (some FaseE.lePivo) v e sa tr am av [] ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.decidePivo) { v with achou := none } e sa tr am av [] ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DA RESTAURAÇÃO DO PIVM: a máscara lida volta à ordem original no auxPivM. -/
theorem passo_restauraPivM (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (b : Bool) :
    Turing.FinTM2.step aEscalonadora (aConfigE (some FaseE.restauraPivM) v e sa tr am av pi ap c q pq q2 tb (simboloDeBit b :: pm) pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraPivM) { v with achou := some (simboloDeBit b) } e sa tr am av pi ap c q pq q2 tb pm pv (simboloDeBit b :: apm) mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
    simboloDeBit]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO ESVAZIO DA RESTAURAÇÃO DO PIVM: à decisão do bit. -/
theorem passo_restauraPivM_vazio (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora (aConfigE (some FaseE.restauraPivM) v e sa tr am av pi ap c q pq q2 tb [] pv apm mr am2 vr)
      = some (aConfigE (some FaseE.testaBit) { v with achou := none } e sa tr am av pi ap c q pq q2 tb [] pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl


/-- ★ O PASSO DO TICK NO TESTE DO BIT: a posição decrementa e o bit da máscara vai ao gravador. -/
theorem passo_testaBit_tick (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (b : Bool) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.testaBit) v e sa tr (simboloDeBit b :: am) av pi ap (SimboloE.tick :: c) q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.testaBit) { v with achou := some (simboloDeBit b) } e sa (simboloDeBit b :: tr) am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
    simboloDeBit]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO FIM DO TESTE DO BIT: esgotada a posição, o bit na cabeça da máscara é lido. -/
theorem passo_testaBit_fim (v : EstadoE) (e sa tr am av pi ap q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (b : Bool) (am : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.testaBit) v e sa tr (simboloDeBit b :: am) av pi ap [] q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraTesta)
          { v with achou := some (simboloDeBit b), bitT := ((simboloDeBit b == SimboloE.b1)) } e sa tr (simboloDeBit b :: am) av pi ap [] q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
    simboloDeBit]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DA RESTAURAÇÃO DO TESTE: o gravador volta à máscara. -/
theorem passo_restauraTesta (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (b : Bool) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraTesta) v e sa (simboloDeBit b :: tr) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraTesta) { v with achou := some (simboloDeBit b) } e sa tr (simboloDeBit b :: am) av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
    simboloDeBit]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO FIM DA RESTAURAÇÃO DO TESTE, COM O BIT ACESO: ao xor. -/
theorem passo_restauraTesta_fim_aceso (v : EstadoE) (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (h : v.bitT = true) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraTesta) v e sa [] am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.xorMascara) { v with xored := true, achou := none } e sa [] am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  rw [show v.bitT = true from h]
  simp only [cond_true]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO XOR DA MÁSCARA: o par alinhado vai ao gravador, e a cópia do pivô. -/
theorem passo_xorMascara_par (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (b b' : Bool) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.xorMascara) v e sa tr (simboloDeBit b :: am) av pi ap c q pq q2 tb pm pv (simboloDeBit b' :: apm) mr am2 vr)
      = some (aConfigE (some FaseE.xorMascara)
          { v with achou := some (simboloDeBit b), bitT := (simboloDeBit b' == SimboloE.b1) } e sa
          (simboloDeBit (b != b') :: tr) am av pi ap c q pq q2 tb (simboloDeBit b' :: pm) pv apm mr am2 vr) := by
  cases b
  · cases b'
    · simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
        simboloDeBit]
      congr
      try (funext k; cases k <;> rfl)
      try rfl
    · simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
        simboloDeBit]
      congr
      try (funext k; cases k <;> rfl)
      try rfl
  · cases b'
    · simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
        simboloDeBit]
      congr
      try (funext k; cases k <;> rfl)
      try rfl
    · simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
        simboloDeBit]
      congr
      try (funext k; cases k <;> rfl)
      try rfl

/-- ★ O PASSO DO FIM DO XOR DA MÁSCARA: à restauração dos valores. -/
theorem passo_xorMascara_fim (v : EstadoE) (e sa tr av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.xorMascara) v e sa tr [] av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraXor) { v with achou := none } e sa tr [] av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DA RESTAURAÇÃO DO XOR: o gravador volta à máscara. -/
theorem passo_restauraXor (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (b : Bool) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraXor) v e sa (simboloDeBit b :: tr) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraXor) { v with achou := some (simboloDeBit b) } e sa tr (simboloDeBit b :: am) av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
    simboloDeBit]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO VALOR NO XOR: o valor da equação xora o valor do pivô. -/
theorem passo_restauraXor_valor (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (b : Bool) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraXor) v e sa [] am (simboloDeValor b :: av) pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.pulaPivo)
          ⟨v.fase, some (simboloDeValor b),
            (pv.head? == some SimboloE.v1), v.xored⟩ e sa [] am
          (simboloDeValor (((some (simboloDeValor b)) == some SimboloE.v1) !=
              (pv.head? == some SimboloE.v1)) :: av) pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  cases b
  · simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
      simboloDeValor]
    congr
    try (funext k; cases k <;> rfl)
    try rfl
  · simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
      simboloDeValor]
    congr
    try (funext k; cases k <;> rfl)
    try rfl

/-- ★ O PASSO DO PULO DO PIVÔ (O VALOR): o valor do pivô desce à remontagem no auxPivots. -/
theorem passo_pulaPivo_pivV (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.pulaPivo) v e sa tr am av pi ap c q pq q2 tb pm (s :: pv) apm mr am2 vr)
      = some (aConfigE (some FaseE.pulaPivo) { v with achou := some s } e sa tr am av pi (s :: ap) c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO PULO COM XOR (A MÁSCARA): com o xor feito, a cópia em pivM restaura no auxPivM. -/
theorem passo_pulaPivo_xor_pivM (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm apm mr am2 vr : List SimboloE)
    (h : v.xored = true) (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.pulaPivo) v e sa tr am av pi ap c q pq q2 tb (s :: pm) [] apm mr am2 vr)
      = some (aConfigE (some FaseE.pulaPivo) { v with achou := some s } e sa tr am av pi ap c q pq q2 tb pm [] (s :: apm) mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  rw [show v.xored = true from h]
  simp only [cond_true]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO PULO COM XOR (A RESTAURADA): a máscara restaurada desce à remontagem. -/
theorem passo_pulaPivo_xor_auxPivM (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb apm mr am2 vr : List SimboloE)
    (h : v.xored = true) (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.pulaPivo) v e sa tr am av pi ap c q pq q2 tb [] [] (s :: apm) mr am2 vr)
      = some (aConfigE (some FaseE.pulaPivo) { v with achou := some s } e sa tr am av pi (s :: ap) c q pq q2 tb [] [] apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
    show v.xored = true from h]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO PULO COM XOR (O TICK): a posição anotada desce à remontagem. -/
theorem passo_pulaPivo_xor_tick (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb mr am2 vr : List SimboloE)
    (h : v.xored = true) (t : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.pulaPivo) v e sa tr am av pi ap c q pq q2 (t :: tb) [] [] [] mr am2 vr)
      = some (aConfigE (some FaseE.pulaPivo) { v with achou := some t } e sa tr am av pi (SimboloE.tick :: ap) c q pq q2 tb [] [] [] mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
    show v.xored = true from h]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO PULO COM XOR (O FIM): fechada a entrada remontada, o separador e ao próximo pivô. -/
theorem passo_pulaPivo_xor_fim (v : EstadoE) (e sa tr am av pi ap c q pq q2 mr am2 vr : List SimboloE)
    (h : v.xored = true) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.pulaPivo) v e sa tr am av pi ap c q pq q2 [] [] [] [] mr am2 vr)
      = some (aConfigE (some FaseE.proximoPivo) { v with achou := none } e sa tr am av pi (SimboloE.sep :: ap) c q pq q2 [] [] [] [] mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
    show v.xored = true from h]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO PULO SEM XOR (A MÁSCARA RESTAURADA): sem o xor, a máscara do pivô está no auxPivM
(restaurada pelo restauraPivM) e vai direto à remontagem — a inversão vem da pilha. [Emenda de 27/11.] -/
theorem passo_pulaPivo_semxor_auxPivM (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb apm mr am2 vr : List SimboloE)
    (h : v.xored = false) (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.pulaPivo) v e sa tr am av pi ap c q pq q2 tb [] [] (s :: apm) mr am2 vr)
      = some (aConfigE (some FaseE.pulaPivo) { v with achou := some s } e sa tr am av pi (s :: ap) c q pq q2 tb [] [] apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
    show v.xored = false from h]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO PULO SEM XOR (O TICK): a posição anotada desce à remontagem. -/
theorem passo_pulaPivo_semxor_tick (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb mr am2 vr : List SimboloE)
    (h : v.xored = false) (t : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.pulaPivo) v e sa tr am av pi ap c q pq q2 (t :: tb) [] [] [] mr am2 vr)
      = some (aConfigE (some FaseE.pulaPivo) { v with achou := some t } e sa tr am av pi (SimboloE.tick :: ap) c q pq q2 tb [] [] [] mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
    show v.xored = false from h]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO PULO SEM XOR (O FIM): o separador e ao próximo pivô. -/
theorem passo_pulaPivo_semxor_fim (v : EstadoE) (e sa tr am av pi ap c q pq q2 mr am2 vr : List SimboloE)
    (h : v.xored = false) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.pulaPivo) v e sa tr am av pi ap c q pq q2 [] [] [] [] mr am2 vr)
      = some (aConfigE (some FaseE.proximoPivo) { v with achou := none } e sa tr am av pi (SimboloE.sep :: ap) c q pq q2 [] [] [] [] mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
    show v.xored = false from h]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO PRÓXIMO PIVÔ: ao ciclo da leitura do pivô. -/
theorem passo_proximoPivo (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.proximoPivo) v e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.lePivo) v e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DA DECISÃO DO PIVÔ (BIT ACESO): o primeiro b1 fixa a posição — à restauração. -/
theorem passo_decidePivo_b1 (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.decidePivo) v e sa tr (SimboloE.b1 :: am) av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraDecide) { v with achou := some SimboloE.b1 } e sa tr (SimboloE.b1 :: am) av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DA DECISÃO DO PIVÔ (BIT APAGADO): o b0 desce ao trabalho e a posição cresce. -/
theorem passo_decidePivo_b0 (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.decidePivo) v e sa tr (SimboloE.b0 :: am) av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.decidePivo) { v with achou := some SimboloE.b0 } e sa (SimboloE.b0 :: tr) am av pi ap (SimboloE.tick :: c) q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  have h1 : (SimboloE.b0 == SimboloE.b1) = false := by decide
  rw [h1, cond_false]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DA DECISÃO DO PIVÔ (O ESVAZIO): a máscara anulou — ao descarte. -/
theorem passo_decidePivo_vazio (v : EstadoE) (e sa tr av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.decidePivo) v e sa tr [] av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.descarta) { v with achou := none } e sa tr [] av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DA RESTAURAÇÃO DA DECISÃO: o trabalho volta à máscara. -/
theorem passo_restauraDecide (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraDecide) v e sa (s :: tr) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraDecide) { v with achou := some s } e sa tr (s :: am) av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO FIM DA RESTAURAÇÃO DA DECISÃO: à inserção do pivô. -/
theorem passo_restauraDecide_vazio (v : EstadoE) (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraDecide) v e sa [] am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.inserePivo) { v with achou := none } e sa [] am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DA INSERÇÃO DO PIVÔ: à restauração da inserção. -/
theorem passo_inserePivo (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.inserePivo) v e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraInsere) v e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DA RESTAURAÇÃO DA INSERÇÃO (A MÁSCARA): a máscara reduzida desce ao maskRed. -/
theorem passo_restauraInsere_mask (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraInsere) v e sa tr (s :: am) av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraInsere) { v with achou := some s } e sa tr am av pi ap c q pq q2 tb pm pv apm (s :: mr) am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DA RESTAURAÇÃO DA INSERÇÃO (A POSIÇÃO): a conta desce ao posQ em ticks. -/
theorem passo_restauraInsere_conta (v : EstadoE) (e sa tr av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (t : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraInsere) v e sa tr [] av pi ap (t :: c) q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraInsere) { v with achou := some t } e sa tr [] av pi ap c q (SimboloE.tick :: pq) q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DA RESTAURAÇÃO DA INSERÇÃO (O VALOR): o valor desce ao valRed e à restauração da máscara. -/
theorem passo_restauraInsere_valor (v : EstadoE) (e sa tr av pi ap q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraInsere) v e sa tr [] (s :: av) pi ap [] q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraAuxM) { v with achou := some s } e sa tr [] av pi ap [] q pq q2 tb pm pv apm mr am2 (s :: vr)) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DA RESTAURAÇÃO DA INSERÇÃO (O ESVAZIO): sem valor, à restauração da máscara. -/
theorem passo_restauraInsere_vazio (v : EstadoE) (e sa tr pi ap q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraInsere) v e sa tr [] [] pi ap [] q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraAuxM) { v with achou := none } e sa tr [] [] pi ap [] q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DA RESTAURAÇÃO DA MÁSCARA (IDA): o maskRed desce ao auxMask com a cópia no auxM2. -/
theorem passo_restauraAuxM (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraAuxM) v e sa tr am av pi ap c q pq q2 tb pm pv apm (s :: mr) am2 vr)
      = some (aConfigE (some FaseE.restauraAuxM) { v with achou := some s } e sa tr (s :: am) av pi ap c q pq q2 tb pm pv apm mr (s :: am2) vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DA RESTAURAÇÃO DA MÁSCARA (FIM DA IDA): à viagem de volta. -/
theorem passo_restauraAuxM_vazio (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraAuxM) v e sa tr am av pi ap c q pq q2 tb pm pv apm [] am2 vr)
      = some (aConfigE (some FaseE.restauraAuxM2) { v with achou := none } e sa tr am av pi ap c q pq q2 tb pm pv apm [] am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DA RESTAURAÇÃO DA MÁSCARA (VOLTA): a cópia no auxM2 sobe ao maskRed na ordem original. -/
theorem passo_restauraAuxM2 (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraAuxM2) v e sa tr am av pi ap c q pq q2 tb pm pv apm mr (s :: am2) vr)
      = some (aConfigE (some FaseE.restauraAuxM2) { v with achou := some s } e sa tr am av pi ap c q pq q2 tb pm pv apm (s :: mr) am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DA RESTAURAÇÃO DA MÁSCARA (FIM DA VOLTA): à leitura da transformação. -/
theorem passo_restauraAuxM2_vazio (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraAuxM2) v e sa tr am av pi ap c q pq q2 tb pm pv apm mr [] vr)
      = some (aConfigE (some FaseE.leTransforma) { v with achou := none } e sa tr am av pi ap c q pq q2 tb pm pv apm mr [] vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DA LEITURA DA TRANSFORMAÇÃO (O SEPARADOR): o sep do layout invertido é consumido. -/
theorem passo_leTransforma_sep (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.leTransforma) v e sa tr am av pi (SimboloE.sep :: ap) c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.leTransforma) { v with achou := some SimboloE.sep } e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DA LEITURA DA TRANSFORMAÇÃO (O TICK): a posição anotada sobe ao ticksBuf. -/
theorem passo_leTransforma_tick (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.leTransforma) v e sa tr am av pi (SimboloE.tick :: ap) c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.leTransforma) { v with achou := some SimboloE.tick } e sa tr am av pi ap c q pq q2 (SimboloE.tick :: tb) pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  have h1 : (SimboloE.tick == SimboloE.sep) = false := by decide
  rw [h1, cond_false]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DA LEITURA DA TRANSFORMAÇÃO (O BIT): os bits da máscara do pivô antigo descem ao pivM. -/
theorem passo_leTransforma_bit (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (b : Bool) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.leTransforma) v e sa tr am av pi (simboloDeBit b :: ap) c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.leTransforma) { v with achou := some (simboloDeBit b) } e sa tr am av pi ap c q pq q2 tb (simboloDeBit b :: pm) pv apm mr am2 vr) := by
  cases b
  · simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
      simboloDeBit]
    have h1 : (SimboloE.b0 == SimboloE.sep) = false := by decide
    have h2 : (SimboloE.b0 == SimboloE.tick) = false := by decide
    rw [h1, cond_false, h2, cond_false]
    congr
    try (funext k; cases k <;> rfl)
    try rfl
  · simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
      simboloDeBit]
    have h1 : (SimboloE.b1 == SimboloE.sep) = false := by decide
    have h2 : (SimboloE.b1 == SimboloE.tick) = false := by decide
    rw [h1, cond_false, h2, cond_false]
    congr
    try (funext k; cases k <;> rfl)
    try rfl

/-- ★ O PASSO DA LEITURA DA TRANSFORMAÇÃO (O VALOR): fechado o pivô antigo, ao refill da cópia de q. -/
theorem passo_leTransforma_valor (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (b : Bool) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.leTransforma) v e sa tr am av pi (simboloDeValor b :: ap) c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.refillQ) { v with achou := some (simboloDeValor b) } e sa tr am av pi ap c q pq q2 tb pm (simboloDeValor b :: pv) apm mr am2 vr) := by
  cases b
  · simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
      simboloDeValor]
    have h1 : (SimboloE.v0 == SimboloE.sep) = false := by decide
    have h2 : (SimboloE.v0 == SimboloE.tick) = false := by decide
    have h3 : (SimboloE.v0 == SimboloE.b1) = false := by decide
    have h4 : (SimboloE.v0 == SimboloE.b0) = false := by decide
    rw [h1, cond_false, h2, cond_false, h3, Bool.false_or, h4, cond_false]
    congr
    try (funext k; cases k <;> rfl)
    try rfl
  · simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
      simboloDeValor]
    have h1 : (SimboloE.v1 == SimboloE.sep) = false := by decide
    have h2 : (SimboloE.v1 == SimboloE.tick) = false := by decide
    have h3 : (SimboloE.v1 == SimboloE.b1) = false := by decide
    have h4 : (SimboloE.v1 == SimboloE.b0) = false := by decide
    rw [h1, cond_false, h2, cond_false, h3, Bool.false_or, h4, cond_false]
    congr
    try (funext k; cases k <;> rfl)
    try rfl

/-- ★ O PASSO DA LEITURA DA TRANSFORMAÇÃO (O ESVAZIO): esgotados os pivôs antigos, à transferência. -/
theorem passo_leTransforma_vazio (v : EstadoE) (e sa tr am av pi c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.leTransforma) v e sa tr am av pi [] c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.transferePivots) { v with achou := none } e sa tr am av pi [] c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO REFILL DE Q (IDA): o posQ desce à cópia auxQ com o registro no auxQ2. -/
theorem passo_refillQ (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (t : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.refillQ) v e sa tr am av pi ap c q (t :: pq) q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.refillQ) { v with achou := some t } e sa tr am av pi ap c (SimboloE.tick :: q) pq (SimboloE.tick :: q2) tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO REFILL DE Q (FIM DA IDA): à viagem de volta. -/
theorem passo_refillQ_vazio (v : EstadoE) (e sa tr am av pi ap c q q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.refillQ) v e sa tr am av pi ap c q [] q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.refillQ2) { v with achou := none } e sa tr am av pi ap c q [] q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO REFILL DE Q (VOLTA): o registro no auxQ2 restaura o posQ. -/
theorem passo_refillQ2 (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (t : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.refillQ2) v e sa tr am av pi ap c q pq (t :: q2) tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.refillQ2) { v with achou := some t } e sa tr am av pi ap c q (SimboloE.tick :: pq) q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO REFILL DE Q (FIM DA VOLTA): ao teste do bit da transformação. -/
theorem passo_refillQ2_vazio (v : EstadoE) (e sa tr am av pi ap c q pq tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.refillQ2) v e sa tr am av pi ap c q pq [] tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.testaBitTransforma) { v with achou := none } e sa tr am av pi ap c q pq [] tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO TESTE DO BIT DA TRANSFORMAÇÃO (O TICK): a posição decrementa e o bit vai ao trabalho. -/
theorem passo_testaBitTransforma_tick (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (t s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.testaBitTransforma) v e sa tr am av pi ap c (t :: q) pq q2 tb (s :: pm) pv apm mr am2 vr)
      = some (aConfigE (some FaseE.testaBitTransforma) { v with achou := some s } e sa (s :: tr) am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO TESTE DO BIT DA TRANSFORMAÇÃO (O FIM): esgotada a posição, o bit na cabeça é lido. -/
theorem passo_testaBitTransforma_fim (v : EstadoE) (e sa tr am av pi ap c pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.testaBitTransforma) v e sa tr am av pi ap c [] pq q2 tb (s :: pm) pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraTesta2)
          { v with achou := some s, bitT := (s == SimboloE.b1) } e sa tr am av pi ap c [] pq q2 tb (s :: pm) pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DA RESTAURAÇÃO DO TESTE 2: o trabalho volta à máscara do pivô antigo. -/
theorem passo_restauraTesta2 (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraTesta2) v e sa (s :: tr) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraTesta2) { v with achou := some s } e sa tr am av pi ap c q pq q2 tb (s :: pm) pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO FIM DA RESTAURAÇÃO DO TESTE 2, COM O BIT ACESO: ao xor da transformação. -/
theorem passo_restauraTesta2_fim_aceso (v : EstadoE) (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (h : v.bitT = true) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraTesta2) v e sa [] am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.xorTransforma) { v with achou := none } e sa [] am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
    show v.bitT = true from h]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO FIM DA RESTAURAÇÃO DO TESTE 2, COM O BIT APAGADO: ao pulo da transformação. -/
theorem passo_restauraTesta2_fim_apagado (v : EstadoE) (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (h : v.bitT = false) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraTesta2) v e sa [] am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.pulaTransforma) { v with achou := none } e sa [] am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
    show v.bitT = false from h]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO XOR DA TRANSFORMAÇÃO: o par alinhado (pivô antigo, máscara reduzida) vai ao trabalho. -/
theorem passo_xorTransforma_par (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (b b' : Bool) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.xorTransforma) v e sa tr (simboloDeBit b' :: am) av pi ap c q pq q2 tb (simboloDeBit b :: pm) pv apm mr am2 vr)
      = some (aConfigE (some FaseE.xorTransforma)
          { v with achou := some (simboloDeBit b), bitT := (simboloDeBit b' == SimboloE.b1) } e sa
          (simboloDeBit (b != b') :: tr) am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  cases b
  · cases b'
    · simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
        simboloDeBit]
      congr
      try (funext k; cases k <;> rfl)
      try rfl
    · simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
        simboloDeBit]
      congr
      try (funext k; cases k <;> rfl)
      try rfl
  · cases b'
    · simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
        simboloDeBit]
      congr
      try (funext k; cases k <;> rfl)
      try rfl
    · simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
        simboloDeBit]
      congr
      try (funext k; cases k <;> rfl)
      try rfl

/-- ★ O PASSO DO FIM DO XOR DA TRANSFORMAÇÃO: à restauração do xor 2. -/
theorem passo_xorTransforma_fim (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.xorTransforma) v e sa tr am av pi ap c q pq q2 tb [] pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraXor2) { v with achou := none } e sa tr am av pi ap c q pq q2 tb [] pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DA RESTAURAÇÃO DO XOR 2: o trabalho volta à máscara do pivô antigo. -/
theorem passo_restauraXor2 (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraXor2) v e sa (s :: tr) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraXor2) { v with achou := some s } e sa tr am av pi ap c q pq q2 tb (s :: pm) pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO VALOR NO XOR 2: o valor do pivô antigo xora o valor reduzido. -/
theorem passo_restauraXor2_valor (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (b b' : Bool) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraXor2) v e sa [] am av pi ap c q pq q2 tb pm (simboloDeValor b :: pv) apm mr am2 (simboloDeValor b' :: vr))
      = some (aConfigE (some FaseE.refillAuxM)
          ⟨v.fase, some (simboloDeValor b),
            ((some (simboloDeValor b')) == some SimboloE.v1), v.xored⟩ e sa [] am av pi ap c q pq q2 tb pm
          (simboloDeValor (((some (simboloDeValor b)) == some SimboloE.v1) !=
              ((some (simboloDeValor b')) == some SimboloE.v1)) :: pv) apm mr am2 (simboloDeValor b' :: vr)) := by
  cases b
  · cases b'
    · simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
        simboloDeValor]
      congr
      try (funext k; cases k <;> rfl)
      try rfl
    · simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
        simboloDeValor]
      congr
      try (funext k; cases k <;> rfl)
      try rfl
  · cases b'
    · simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
        simboloDeValor]
      congr
      try (funext k; cases k <;> rfl)
      try rfl
    · simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
        simboloDeValor]
      congr
      try (funext k; cases k <;> rfl)
      try rfl

/-- ★ O PASSO DO REFILL DA MÁSCARA (IDA): o maskRed desce ao auxMask com a cópia no auxM2. -/
theorem passo_refillAuxM (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.refillAuxM) v e sa tr am av pi ap c q pq q2 tb pm pv apm (s :: mr) am2 vr)
      = some (aConfigE (some FaseE.refillAuxM) { v with achou := some s } e sa tr (s :: am) av pi ap c q pq q2 tb pm pv apm mr (s :: am2) vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO REFILL DA MÁSCARA (FIM DA IDA): à viagem de volta. -/
theorem passo_refillAuxM_vazio (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.refillAuxM) v e sa tr am av pi ap c q pq q2 tb pm pv apm [] am2 vr)
      = some (aConfigE (some FaseE.refillAuxM2) { v with achou := none } e sa tr am av pi ap c q pq q2 tb pm pv apm [] am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO REFILL DA MÁSCARA (VOLTA): a cópia no auxM2 sobe ao maskRed na ordem original. -/
theorem passo_refillAuxM2 (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.refillAuxM2) v e sa tr am av pi ap c q pq q2 tb pm pv apm mr (s :: am2) vr)
      = some (aConfigE (some FaseE.refillAuxM2) { v with achou := some s } e sa tr am av pi ap c q pq q2 tb pm pv apm (s :: mr) am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO REFILL DA MÁSCARA (FIM DA VOLTA): ao pulo da transformação. -/
theorem passo_refillAuxM2_vazio (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.refillAuxM2) v e sa tr am av pi ap c q pq q2 tb pm pv apm mr [] vr)
      = some (aConfigE (some FaseE.pulaTransforma) { v with achou := none } e sa tr am av pi ap c q pq q2 tb pm pv apm mr [] vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO PULO DA TRANSFORMAÇÃO (O TICK): o separador sobe, e a posição anotada desce. -/
theorem passo_pulaTransforma_tick (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (t : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.pulaTransforma) v e sa tr am av pi ap c q pq q2 (t :: tb) pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.pulaTransformaMask) { v with achou := some t } e sa tr am av (SimboloE.tick :: SimboloE.sep :: pi) ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO PULO DA TRANSFORMAÇÃO (SEM TICKS): só o separador sobe. -/
theorem passo_pulaTransforma_vazio (v : EstadoE) (e sa tr am av pi ap c q pq q2 pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.pulaTransforma) v e sa tr am av pi ap c q pq q2 [] pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.pulaTransformaMask) { v with achou := none } e sa tr am av (SimboloE.sep :: pi) ap c q pq q2 [] pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO TICK RESTANTE DA REMONTAGEM: antes da máscara, a posição inteira sobe aos pivôs. -/
theorem passo_pulaTransformaMask_tick (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (t : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.pulaTransformaMask) v e sa tr am av pi ap c q pq q2 (t :: tb) pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.pulaTransformaMask) { v with achou := some t } e sa tr am av
        (SimboloE.tick :: pi) ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DA MÁSCARA DO PULO DA TRANSFORMAÇÃO: esgotados os ticks, a máscara desce ao trabalho. -/
theorem passo_pulaTransformaMask (v : EstadoE) (e sa tr am av pi ap c q pq q2 pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.pulaTransformaMask) v e sa tr am av pi ap c q pq q2 [] (s :: pm) pv apm mr am2 vr)
      = some (aConfigE (some FaseE.pulaTransformaMask) { v with achou := some s } e sa (s :: tr) am av pi ap c q pq q2 [] pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DA MÁSCARA DO PULO DA TRANSFORMAÇÃO (O ESVAZIO): sem ticks nem máscara, ao valor. -/
theorem passo_pulaTransformaMask_vazio (v : EstadoE) (e sa tr am av pi ap c q pq q2 pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.pulaTransformaMask) v e sa tr am av pi ap c q pq q2 [] [] pv apm mr am2 vr)
      = some (aConfigE (some FaseE.pulaTransformaValor) { v with achou := none } e sa tr am av pi ap c q pq q2 [] [] pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO VALOR DO PULO DA TRANSFORMAÇÃO (O TRABALHO): a máscara invertida sobe aos pivôs. -/
theorem passo_pulaTransformaValor_trab (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.pulaTransformaValor) v e sa (s :: tr) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.pulaTransformaValor) { v with achou := some s } e sa tr am av (s :: pi) ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO VALOR DO PULO DA TRANSFORMAÇÃO (O PIVV): o valor transformado sobe aos pivôs. -/
theorem passo_pulaTransformaValor_pivV (v : EstadoE) (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.pulaTransformaValor) v e sa [] am av pi ap c q pq q2 tb pm (s :: pv) apm mr am2 vr)
      = some (aConfigE (some FaseE.pulaTransformaValor) { v with achou := some s } e sa [] am av (s :: pi) ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO VALOR DO PULO DA TRANSFORMAÇÃO (O ESVAZIO): ao próximo pivô antigo. -/
theorem passo_pulaTransformaValor_vazio (v : EstadoE) (e sa am av pi ap c q pq q2 tb pm apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.pulaTransformaValor) v e sa [] am av pi ap c q pq q2 tb pm [] apm mr am2 vr)
      = some (aConfigE (some FaseE.proximoTransforma) { v with achou := none } e sa [] am av pi ap c q pq q2 tb pm [] apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO PRÓXIMO TRANSFORMA: ao ciclo da leitura da transformação. -/
theorem passo_proximoTransforma (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.proximoTransforma) v e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.leTransforma) v e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DA TRANSFERÊNCIA DOS PIVÔS: à inserção final. -/
theorem passo_transferePivots (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.transferePivots) v e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.insereFinal) v e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DA INSERÇÃO FINAL: o separador da entrada nova sobe aos pivôs. -/
theorem passo_insereFinal (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.insereFinal) v e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.drenaInsereFinal) v e sa tr am av (SimboloE.sep :: pi) ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO DRENO DA INSERÇÃO FINAL (A POSIÇÃO): os ticks do posQ sobem aos pivôs. -/
theorem passo_drenaInsereFinal_posQ (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (t : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.drenaInsereFinal) v e sa tr am av pi ap c q (t :: pq) q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.drenaInsereFinal) { v with achou := some t } e sa tr am av (SimboloE.tick :: pi) ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO DRENO DA INSERÇÃO FINAL (A MÁSCARA): o maskRed sobe aos pivôs. -/
theorem passo_drenaInsereFinal_mask (v : EstadoE) (e sa tr am av pi ap c q q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.drenaInsereFinal) v e sa tr am av pi ap c q [] q2 tb pm pv apm (s :: mr) am2 vr)
      = some (aConfigE (some FaseE.drenaInsereFinal) { v with achou := some s } e sa tr am av (s :: pi) ap c q [] q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO DRENO DA INSERÇÃO FINAL (O VALOR): o valRed sobe aos pivôs. -/
theorem passo_drenaInsereFinal_valor (v : EstadoE) (e sa tr am av pi ap c q q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.drenaInsereFinal) v e sa tr am av pi ap c q [] q2 tb pm pv apm [] am2 (s :: vr))
      = some (aConfigE (some FaseE.drenaInsereFinal) { v with achou := some s } e sa tr am av (s :: pi) ap c q [] q2 tb pm pv apm [] am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO DRENO DA INSERÇÃO FINAL (A LIMPEZA): o restante do auxMask é drenado. -/
theorem passo_drenaInsereFinal_auxMask (v : EstadoE) (e sa tr am av pi ap c q q2 tb pm pv apm am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.drenaInsereFinal) v e sa tr (s :: am) av pi ap c q [] q2 tb pm pv apm [] am2 [])
      = some (aConfigE (some FaseE.drenaInsereFinal) { v with achou := some s } e sa tr am av pi ap c q [] q2 tb pm pv apm [] am2 []) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO DRENO DA INSERÇÃO FINAL (O ESVAZIO): ao ciclo da leitura da equação. -/
theorem passo_drenaInsereFinal_vazio (v : EstadoE) (e sa tr av pi ap c q q2 tb pm pv apm am2 : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.drenaInsereFinal) v e sa tr [] av pi ap c q [] q2 tb pm pv apm [] am2 [])
      = some (aConfigE (some FaseE.leEquacao) { v with achou := none } e sa tr [] av pi ap c q [] q2 tb pm pv apm [] am2 []) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO DESCARTE (O TRABALHO): o trabalho é drenado. -/
theorem passo_descarta_trab (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.descarta) v e sa (s :: tr) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.descarta) { v with achou := some s } e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO DESCARTE (A CONTA): a conta é drenada. -/
theorem passo_descarta_conta (v : EstadoE) (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (t : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.descarta) v e sa [] am av pi ap (t :: c) q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.descarta) { v with achou := some t } e sa [] am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO DESCARTE (O AUXVAL): o valor é drenado. -/
theorem passo_descarta_auxVal (v : EstadoE) (e sa am av pi ap q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.descarta) v e sa [] am (s :: av) pi ap [] q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.descarta) { v with achou := some s } e sa [] am av pi ap [] q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO DESCARTE (OS PIVÔS): os pivôs de auxPivots sobem aos pivôs. -/
theorem passo_descarta_auxPivots (v : EstadoE) (e sa am pi ap q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.descarta) v e sa [] am [] pi (s :: ap) [] q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.descarta) { v with achou := some s } e sa [] am [] (s :: pi) ap [] q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DO DESCARTE (O ESVAZIO): limpo tudo, ao ciclo da leitura da equação. -/
theorem passo_descarta_vazio (v : EstadoE) (e sa am pi q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.descarta) v e sa [] am [] pi [] [] q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.leEquacao) { v with achou := none } e sa [] am [] pi [] [] q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DA FINALIZAÇÃO: os pivôs descem ao trabalho (a primeira passagem da drenagem). -/
theorem passo_finaliza (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.finaliza) v e sa tr am av (s :: pi) ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.finaliza) { v with achou := some s } e sa (s :: tr) am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DA FINALIZAÇÃO (O ESVAZIO): à transferência da saída. -/
theorem passo_finaliza_vazio (v : EstadoE) (e sa tr am av ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.finaliza) v e sa tr am av [] ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.transfereSaida) { v with achou := none } e sa tr am av [] ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★ O PASSO DA TRANSFERÊNCIA DA SAÍDA: o trabalho sobe à saída (a segunda passagem da drenagem). -/
theorem passo_transfereSaida (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.transfereSaida) v e sa (s :: tr) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.transfereSaida) { v with achou := some s } e (s :: sa) tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★★ O PASSO DA PARADA: esgotado o trabalho, o halt apaga o rótulo — a máquina está parada. -/
theorem passo_transfereSaida_para (v : EstadoE) (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.transfereSaida) v e sa [] am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE none { v with achou := none } e sa [] am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★★ O PASSO PARADO: com o rótulo apagado, a máquina não anda — o `none` do Instituto. -/
theorem passo_paradaE_halt (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE none v e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr) = none := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aConfigE]
  rfl

/-- ★ **O CORREDOR DA ESCALONADORA DECOMPÕE O COMBUSTÍVEL**: correr a+b é correr a e depois b do ponto
alcançado. (O espelho do `correr_add` da verificadora.) -/
theorem correrE_add (tm : Turing.FinTM2) (c : tm.Cfg) :
    ∀ (a b : ℕ), correrE tm c (a + b) = (correrE tm c a).bind (correrE tm · b) := by
  intro a
  induction a generalizing c with
  | zero =>
    intro b
    rw [Nat.zero_add]
    rfl
  | succ a ih =>
    intro b
    have h : a + 1 + b = (a + b) + 1 := by omega
    rw [h, correrE]
    show (match Turing.FinTM2.step tm c with
      | none => some c
      | some c' => correrE tm c' (a + b)) = _
    cases hstep : Turing.FinTM2.step tm c with
    | none =>
      show some c = (correrE tm c (a + 1)).bind (correrE tm · b)
      have h1 : ∀ n : ℕ, correrE tm c n = some c := by
        intro n
        induction n with
        | zero => rfl
        | succ n _ => rw [correrE, hstep]
      simp only [h1, Option.bind_some]
    | some c' =>
      show correrE tm c' (a + b) = (correrE tm c (a + 1)).bind (correrE tm · b)
      have h2 : correrE tm c (a + 1) = correrE tm c' a := by
        rw [correrE, hstep]
      rw [h2]
      exact ih c' b

/-- ★ O PASSO DO SÍMBOLO NA LEITURA DA EQUAÇÃO: qualquer símbolo que não o fim nem o separador desce ao
trabalho. -/
theorem passo_leEquacao_simbolo (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) (hf : s ≠ SimboloE.fim) (hs : s ≠ SimboloE.sep) :
    Turing.FinTM2.step aEscalonadora (aConfigE (some FaseE.leEquacao) v (s :: e) sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.leEquacao) { v with achou := some s } e sa (s :: tr) am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  have h1 : (s == SimboloE.fim) = false := by
    cases s <;> first | rfl | (exact absurd rfl hf)
  have h2 : (s == SimboloE.sep) = false := by
    cases s <;> first | rfl | (exact absurd rfl hs)
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE]
  rw [h1, cond_false, h2, cond_false]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- [DEF] O achou ao fim de um dreno: o último símbolo processado, ou o que estava (a forma que deixa a
indução dos dreno-laços compor sem dor). -/
def achouApos (w : List SimboloE) (a₀ : Option SimboloE) : Option SimboloE :=
  (w.getLast?).elim a₀ some

/-- ★ O achou do dreno do cons: não depende do que estava — é o dreno da cauda com o novo registro. -/
theorem achouApos_cons (b : SimboloE) (w' : List SimboloE) (a₀ : Option SimboloE) :
    achouApos (b :: w') a₀ = achouApos w' (some b) := by
  cases w' with
  | nil => rfl
  | cons c w'' => simp [achouApos, List.getLast?_cons]

/-- ★ A contagem dos ticks: o replicate crescido à esquerda é o replicate com o tick à direita. -/
theorem replicate_tick_append (i : ℕ) (ap : List SimboloE) :
    List.replicate (i + 1) SimboloE.tick ++ ap = List.replicate i SimboloE.tick ++ (SimboloE.tick :: ap) := by
  induction i generalizing ap with
  | zero => rfl
  | succ i ih =>
    rw [List.replicate_succ, List.cons_append, ih, List.replicate_succ, List.cons_append]

/-- ★ **A COMPOSIÇÃO DO CORREDOR**: corridas coladas somam o combustível. -/
theorem correrE_comp (tm : Turing.FinTM2) (n1 n2 : ℕ) (c1 c2 c3 : tm.Cfg)
    (h1 : correrE tm c1 n1 = some c2) (h2 : correrE tm c2 n2 = some c3) :
    correrE tm c1 (n1 + n2) = some c3 := by
  rw [correrE_add, h1, Option.bind_some]; exact h2

/-- ★★ **O LAÇO DA LEITURA DA EQUAÇÃO**: uma equação da entrada desce ao trabalho (invertida pela pilha)
e o separador leva à restauração — em `|w| + 1` passos. O primeiro laço da correção. -/
theorem laco_leEquacao (w : List SimboloE) (hw : ∀ s ∈ w, s ≠ SimboloE.fim ∧ s ≠ SimboloE.sep)
    (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.leEquacao) v (w ++ SimboloE.sep :: e) sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      (w.length + 1)
      = some (aConfigE (some FaseE.restauraTrab) { v with achou := some SimboloE.sep } e sa (w.reverse ++ tr) am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  induction w generalizing v e tr with
  | nil =>
    simp only [List.nil_append, List.reverse_nil, List.length_nil, Nat.zero_add]
    rw [correrE, passo_leEquacao_sep]
    rfl
  | cons s w' ih =>
    obtain ⟨hf, hs⟩ := hw s List.mem_cons_self
    have hw' : ∀ s' ∈ w', s' ≠ SimboloE.fim ∧ s' ≠ SimboloE.sep :=
      fun s' h => hw s' (List.mem_cons_of_mem s h)
    rw [List.length_cons, List.cons_append, correrE,
      passo_leEquacao_simbolo v (w' ++ SimboloE.sep :: e) sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr s hf hs]
    rw [show (s :: w').reverse ++ tr = w'.reverse ++ (s :: tr) from by
      rw [List.reverse_cons, List.append_assoc]; rfl]
    exact ih hw' { v with achou := some s } e (s :: tr)

/-- ★★ O SUB-LAÇO DA RESTAURAÇÃO DO TRABALHO (OS BITS): os bits da máscara descem ao auxMask na ordem
original (a pilha inverte de volta), ficando na fase — em `|m|` passos. -/
theorem laco_restauraTrab_bits (m : List Bool) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.restauraTrab) { v with achou := a₀ } e sa (m.map simboloDeBit) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      (m.length)
      = some (aConfigE (some FaseE.restauraTrab) { v with achou := achouApos (m.map simboloDeBit) a₀ } e sa []
          ((m.map simboloDeBit).reverse ++ am) av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  induction m generalizing a₀ am with
  | nil =>
    simp only [List.map_nil, List.reverse_nil, List.nil_append]
    rfl
  | cons b m' ih =>
    rw [List.map_cons, List.length_cons, correrE,
      passo_restauraTrab_bit { v with achou := a₀ } e sa (m'.map simboloDeBit) am av pi ap c q pq q2 tb pm pv apm mr am2 vr b]
    rw [show (simboloDeBit b :: (m'.map simboloDeBit)).reverse ++ am
        = (m'.map simboloDeBit).reverse ++ (simboloDeBit b :: am) from by
      rw [List.reverse_cons, List.append_assoc]; rfl]
    rw [achouApos_cons]
    exact ih (some (simboloDeBit b)) (simboloDeBit b :: am)

/-- ★★ **O BLOCO DA RESTAURAÇÃO DO TRABALHO** (a forma real do pipeline: o `codificaEquacao` põe a
máscara antes do valor na entrada, e o trabalho recebe o valor no topo): o valor ao auxVal, os bits ao
auxMask na ordem original, e à leitura do pivô — em `1 + (|m| + 1)` passos. -/
theorem bloco_restauraTrab (m : List Bool) (x : Bool)
    (v : EstadoE) (a₀ : Option SimboloE)
    (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.restauraTrab) { v with achou := a₀ } e sa (simboloDeValor x :: (m.map simboloDeBit)) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      (1 + (m.length + 1))
      = some (aConfigE (some FaseE.lePivo) { v with achou := none } e sa []
          ((m.map simboloDeBit).reverse ++ am) (simboloDeValor x :: av) pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  have s1 : correrE aEscalonadora
      (aConfigE (some FaseE.restauraTrab) { v with achou := a₀ } e sa (simboloDeValor x :: (m.map simboloDeBit)) am av pi ap c q pq q2 tb pm pv apm mr am2 vr) 1
      = some (aConfigE (some FaseE.restauraTrab) { v with achou := some (simboloDeValor x) } e sa (m.map simboloDeBit) am
          (simboloDeValor x :: av) pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
    rw [correrE, passo_restauraTrab_valor { v with achou := a₀ } e sa (m.map simboloDeBit) am av pi ap c q pq q2 tb pm pv apm mr am2 vr x]
    rfl
  have s2 := laco_restauraTrab_bits m v (some (simboloDeValor x)) e sa am (simboloDeValor x :: av) pi ap c q pq q2 tb pm pv apm mr am2 vr
  have s3 : correrE aEscalonadora
      (aConfigE (some FaseE.restauraTrab) { v with achou := achouApos (m.map simboloDeBit) (some (simboloDeValor x)) } e sa []
        ((m.map simboloDeBit).reverse ++ am) (simboloDeValor x :: av) pi ap c q pq q2 tb pm pv apm mr am2 vr) 1
      = some (aConfigE (some FaseE.lePivo) { v with achou := none } e sa []
          ((m.map simboloDeBit).reverse ++ am) (simboloDeValor x :: av) pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
    rw [correrE, passo_restauraTrab_vazio { v with achou := achouApos (m.map simboloDeBit) (some (simboloDeValor x)) } e sa
      ((m.map simboloDeBit).reverse ++ am) (simboloDeValor x :: av) pi ap c q pq q2 tb pm pv apm mr am2 vr]
    rfl
  exact correrE_comp aEscalonadora 1 (m.length + 1) _ _ _ s1
    (correrE_comp aEscalonadora m.length 1 _ _ _ s2 s3)

/-- ★★ **O BLOCO DA RESTAURAÇÃO DO PIVM**: a máscara do pivô lida volta à ordem original no auxPivM, e a
máquina passa ao teste do bit, em `|p| + 1` passos. -/
theorem bloco_restauraPivM (p : List Bool)
    (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.restauraPivM) v e sa tr am av pi ap c q pq q2 tb (p.map simboloDeBit) pv apm mr am2 vr)
      (p.length + 1)
      = some (aConfigE (some FaseE.testaBit) { v with achou := none } e sa tr am av pi ap c q pq q2 tb [] pv
          ((p.map simboloDeBit).reverse ++ apm) mr am2 vr) := by
  induction p generalizing v apm with
  | nil =>
    simp only [List.map_nil, List.reverse_nil, List.length_nil, Nat.zero_add, List.nil_append]
    rw [correrE, passo_restauraPivM_vazio v e sa tr am av pi ap c q pq q2 tb pv apm mr am2 vr]
    rfl
  | cons b p' ih =>
    rw [List.map_cons, List.length_cons, correrE,
      passo_restauraPivM v e sa tr am av pi ap c q pq q2 tb (p'.map simboloDeBit) pv apm mr am2 vr b]
    rw [show (simboloDeBit b :: (p'.map simboloDeBit)).reverse ++ apm
        = (p'.map simboloDeBit).reverse ++ (simboloDeBit b :: apm) from by
      rw [List.reverse_cons, List.append_assoc]; rfl]
    exact ih { v with achou := some (simboloDeBit b) } (simboloDeBit b :: apm)

/-- ★ O PASSO DO FIM DA RESTAURAÇÃO DO TESTE, COM O BIT APAGADO: sem xor, ao pulo do pivô. -/
theorem passo_restauraTesta_fim_apagado (v : EstadoE) (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (h : v.bitT = false) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraTesta) v e sa [] am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.pulaPivo) { v with xored := false, achou := none } e sa [] am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, aEscalonadora, Turing.TM2.stepAux, aConfigE, stkDeE,
    show v.bitT = false from h]
  congr
  try (funext k; cases k <;> rfl)
  try rfl

/-- ★★ **O BLOCO DA RESTAURAÇÃO DO TESTE, COM O BIT ACESO**: o gravador volta à máscara e a máquina entra
no xor, com a marca de xor acesa — em `|w| + 1` passos. -/
theorem bloco_restauraTesta_aceso (w : List Bool) (v : EstadoE) (h : v.bitT = true)
    (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.restauraTesta) v e sa (w.map simboloDeBit) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      (w.length + 1)
      = some (aConfigE (some FaseE.xorMascara) { v with xored := true, achou := none } e sa []
          ((w.map simboloDeBit).reverse ++ am) av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  induction w generalizing v am with
  | nil =>
    simp only [List.map_nil, List.reverse_nil, List.length_nil, Nat.zero_add, List.nil_append]
    rw [correrE, passo_restauraTesta_fim_aceso v e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr h]
    rfl
  | cons b w' ih =>
    rw [List.map_cons, List.length_cons, correrE,
      passo_restauraTesta v e sa (w'.map simboloDeBit) am av pi ap c q pq q2 tb pm pv apm mr am2 vr b]
    rw [show (simboloDeBit b :: (w'.map simboloDeBit)).reverse ++ am
        = (w'.map simboloDeBit).reverse ++ (simboloDeBit b :: am) from by
      rw [List.reverse_cons, List.append_assoc]; rfl]
    exact ih { v with achou := some (simboloDeBit b) } h (simboloDeBit b :: am)

/-- ★★ **O BLOCO DA RESTAURAÇÃO DO TESTE, COM O BIT APAGADO**: o gravador volta à máscara e a máquina vai
ao pulo do pivô, com a marca de xor apagada — em `|w| + 1` passos. -/
theorem bloco_restauraTesta_apagado (w : List Bool) (v : EstadoE) (h : v.bitT = false)
    (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.restauraTesta) v e sa (w.map simboloDeBit) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      (w.length + 1)
      = some (aConfigE (some FaseE.pulaPivo) { v with xored := false, achou := none } e sa []
          ((w.map simboloDeBit).reverse ++ am) av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  induction w generalizing v am with
  | nil =>
    simp only [List.map_nil, List.reverse_nil, List.length_nil, Nat.zero_add, List.nil_append]
    rw [correrE, passo_restauraTesta_fim_apagado v e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr h]
    rfl
  | cons b w' ih =>
    rw [List.map_cons, List.length_cons, correrE,
      passo_restauraTesta v e sa (w'.map simboloDeBit) am av pi ap c q pq q2 tb pm pv apm mr am2 vr b]
    rw [show (simboloDeBit b :: (w'.map simboloDeBit)).reverse ++ am
        = (w'.map simboloDeBit).reverse ++ (simboloDeBit b :: am) from by
      rw [List.reverse_cons, List.append_assoc]; rfl]
    exact ih { v with achou := some (simboloDeBit b) } h (simboloDeBit b :: am)

/-- [DEF] O xor alinhado das máscaras (a lista de bits da redução), amigável às provas. -/
def xorBits : List Bool → List Bool → List Bool
  | a :: w, b :: p => (a != b) :: xorBits w p
  | _, _ => []

/-- [DEF] O bitT ao fim do xor da máscara: a comparação do último bit do pivô (a cada passo o xorMascara
reescreve o bitT; o que fica é o do último). -/
def bitDoUltimoPivo (vb : Bool) : List Bool → Bool
  | [] => vb
  | b :: p' => bitDoUltimoPivo (simboloDeBit b == SimboloE.b1) p'

/-- ★★ **O BLOCO DO TESTE DO BIT**: a conta em ticks consome a máscara bit a bit ao trabalho, e no fim o
bit da posição é lido ao bitT — em `|w| + 1` passos. -/
theorem bloco_testaBit (w : List Bool) (b₀ : Bool) (rest' : List SimboloE)
    (v : EstadoE) (e sa tr av pi ap q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.testaBit) v e sa tr ((w.map simboloDeBit) ++ (simboloDeBit b₀ :: rest')) av pi ap
        (List.replicate w.length SimboloE.tick) q pq q2 tb pm pv apm mr am2 vr)
      (w.length + 1)
      = some (aConfigE (some FaseE.restauraTesta)
          { v with achou := some (simboloDeBit b₀), bitT := (simboloDeBit b₀ == SimboloE.b1) } e sa
          ((w.map simboloDeBit).reverse ++ tr) (simboloDeBit b₀ :: rest') av pi ap [] q pq q2 tb pm pv apm mr am2 vr) := by
  induction w generalizing v tr with
  | nil =>
    simp only [List.map_nil, List.nil_append, List.reverse_nil, List.length_nil, Nat.zero_add,
      List.replicate_zero]
    rw [correrE, passo_testaBit_fim v e sa tr (simboloDeBit b₀ :: rest') av pi ap q pq q2 tb pm pv apm mr am2 vr b₀ rest']
    rfl
  | cons b w' ih =>
    rw [List.map_cons, List.cons_append, List.length_cons, List.replicate_succ, correrE,
      passo_testaBit_tick v e sa tr ((w'.map simboloDeBit) ++ (simboloDeBit b₀ :: rest')) av pi ap
        (List.replicate w'.length SimboloE.tick) q pq q2 tb pm pv apm mr am2 vr b]
    rw [show (simboloDeBit b :: (w'.map simboloDeBit)).reverse ++ tr
        = (w'.map simboloDeBit).reverse ++ (simboloDeBit b :: tr) from by
      rw [List.reverse_cons, List.append_assoc]; rfl]
    exact ih { v with achou := some (simboloDeBit b) } (simboloDeBit b :: tr)

/-- ★★ **O BLOCO DO XOR DA MÁSCARA**: o xor alinhado das máscaras (a corrente e a do pivô) desce ao
trabalho, a cópia do pivô refaz o pivM, e a máquina passa à restauração do xor — em `|w| + 1` passos. -/
theorem bloco_xorMascara (w p : List Bool) (hlen : p.length = w.length)
    (v : EstadoE) (e sa tr av pi ap c q pq q2 tb pm pv mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.xorMascara) v e sa tr (w.map simboloDeBit) av pi ap c q pq q2 tb pm pv (p.map simboloDeBit) mr am2 vr)
      (w.length + 1)
      = some (aConfigE (some FaseE.restauraXor) { v with achou := none, bitT := bitDoUltimoPivo v.bitT p } e sa
          (((xorBits w p).map simboloDeBit).reverse ++ tr) [] av pi ap c q pq q2 tb
          ((p.map simboloDeBit).reverse ++ pm) pv [] mr am2 vr) := by
  induction w generalizing v tr pm p with
  | nil =>
    have hp : p = [] := by
      cases p with
      | nil => rfl
      | cons b p' => simp at hlen
    subst hp
    simp only [List.map_nil, List.reverse_nil, List.length_nil, Nat.zero_add, List.nil_append, xorBits]
    rw [correrE, passo_xorMascara_fim v e sa tr av pi ap c q pq q2 tb pm pv [] mr am2 vr]
    rfl
  | cons a w' ih =>
    cases p with
    | nil =>
      simp only [List.length_nil, List.length_cons] at hlen
      omega
    | cons b p' =>
      have hlen' : p'.length = w'.length := by
        simp only [List.length_cons] at hlen
        omega
      rw [List.map_cons, List.map_cons, List.length_cons, correrE,
        passo_xorMascara_par v e sa tr (w'.map simboloDeBit) av pi ap c q pq q2 tb pm pv (p'.map simboloDeBit) mr am2 vr a b]
      rw [show xorBits (a :: w') (b :: p') = (a != b) :: xorBits w' p' from rfl]
      rw [List.map_cons]
      rw [show (simboloDeBit (a != b) :: ((xorBits w' p').map simboloDeBit)).reverse ++ tr
          = ((xorBits w' p').map simboloDeBit).reverse ++ (simboloDeBit (a != b) :: tr) from by
        rw [List.reverse_cons, List.append_assoc]; rfl]
      rw [show (simboloDeBit b :: (p'.map simboloDeBit)).reverse ++ pm
          = (p'.map simboloDeBit).reverse ++ (simboloDeBit b :: pm) from by
        rw [List.reverse_cons, List.append_assoc]; rfl]
      exact ih p' hlen' { v with achou := some (simboloDeBit a), bitT := (simboloDeBit b == SimboloE.b1) }
        (simboloDeBit (a != b) :: tr) (simboloDeBit b :: pm)

/-- ★ O VALOR XORADO NA FORMA LIMPA: a comparação dos valores como símbolos é o xor dos booleanos. -/
theorem valor_xor_normal (x y : Bool) :
    simboloDeValor (((some (simboloDeValor x)) == some SimboloE.v1) != ((some (simboloDeValor y)) == some SimboloE.v1))
      = simboloDeValor (x != y) := by
  cases x <;> cases y <;> rfl

/-- ★★ **O BLOCO DA RESTAURAÇÃO DO XOR**: o gravador (o xor da máscara) volta ao auxMask na ordem
original, o valor da equação xora o valor do pivô, e a máquina vai ao pulo do pivô — em `|w| + 1` passos. -/
theorem bloco_restauraXor (w : List Bool) (x y : Bool)
    (v : EstadoE) (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.restauraXor) v e sa (w.map simboloDeBit) am (simboloDeValor x :: av) pi ap c q pq q2 tb pm (simboloDeValor y :: pv) apm mr am2 vr)
      (w.length + 1)
      = some (aConfigE (some FaseE.pulaPivo)
          ⟨v.fase, some (simboloDeValor x),
            ((some (simboloDeValor y)) == some SimboloE.v1), v.xored⟩ e sa []
          ((w.map simboloDeBit).reverse ++ am) (simboloDeValor (x != y) :: av) pi ap c q pq q2 tb pm (simboloDeValor y :: pv) apm mr am2 vr) := by
  induction w generalizing v am with
  | nil =>
    simp only [List.map_nil, List.reverse_nil, List.length_nil, Nat.zero_add, List.nil_append]
    rw [correrE, passo_restauraXor_valor v e sa [] am av pi ap c q pq q2 tb pm (simboloDeValor y :: pv) apm mr am2 vr x]
    simp only [List.head?_cons]
    rw [valor_xor_normal]
    rfl
  | cons b w' ih =>
    rw [List.map_cons, List.length_cons, correrE,
      passo_restauraXor v e sa (w'.map simboloDeBit) am (simboloDeValor x :: av) pi ap c q pq q2 tb pm (simboloDeValor y :: pv) apm mr am2 vr b]
    rw [show (simboloDeBit b :: (w'.map simboloDeBit)).reverse ++ am
        = (w'.map simboloDeBit).reverse ++ (simboloDeBit b :: am) from by
      rw [List.reverse_cons, List.append_assoc]; rfl]
    exact ih { v with achou := some (simboloDeBit b) } (simboloDeBit b :: am)

/-- ★★ O SUB-LAÇO DO PULO COM XOR (O PIVM): a cópia da máscara do pivô volta ao auxPivM (a ordem
original), ficando na fase — em `|w|` passos. O `achou` entra separado do resto do estado. -/
theorem laco_pulaPivo_xor_pivM (w : List SimboloE) (v : EstadoE) (a₀ : Option SimboloE) (h : v.xored = true)
    (e sa tr am av pi ap c q pq q2 tb apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.pulaPivo) { v with achou := a₀ } e sa tr am av pi ap c q pq q2 tb w [] apm mr am2 vr)
      (w.length)
      = some (aConfigE (some FaseE.pulaPivo) { v with achou := achouApos w a₀ } e sa tr am av pi ap c q pq q2 tb [] [] (w.reverse ++ apm) mr am2 vr) := by
  induction w generalizing a₀ apm with
  | nil =>
    simp only [List.reverse_nil, List.length_nil, List.nil_append]
    rfl
  | cons s w' ih =>
    rw [List.length_cons, correrE,
      passo_pulaPivo_xor_pivM { v with achou := a₀ } e sa tr am av pi ap c q pq q2 tb w' apm mr am2 vr h s]
    rw [show (s :: w').reverse ++ apm = w'.reverse ++ (s :: apm) from by
      rw [List.reverse_cons, List.append_assoc]; rfl]
    rw [achouApos_cons]
    exact ih (some s) (s :: apm)

/-- ★★ O SUB-LAÇO DO PULO COM XOR (O AUXPIVM): a máscara restaurada desce à remontagem (a inversão vem da
pilha), ficando na fase — em `|w|` passos. -/
theorem laco_pulaPivo_xor_auxPivM (w : List SimboloE) (v : EstadoE) (a₀ : Option SimboloE) (h : v.xored = true)
    (e sa tr am av pi ap c q pq q2 tb mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.pulaPivo) { v with achou := a₀ } e sa tr am av pi ap c q pq q2 tb [] [] w mr am2 vr)
      (w.length)
      = some (aConfigE (some FaseE.pulaPivo) { v with achou := achouApos w a₀ } e sa tr am av pi (w.reverse ++ ap) c q pq q2 tb [] [] [] mr am2 vr) := by
  induction w generalizing a₀ ap with
  | nil =>
    simp only [List.reverse_nil, List.length_nil, List.nil_append]
    rfl
  | cons s w' ih =>
    rw [List.length_cons, correrE,
      passo_pulaPivo_xor_auxPivM { v with achou := a₀ } e sa tr am av pi ap c q pq q2 tb w' mr am2 vr h s]
    rw [show (s :: w').reverse ++ ap = w'.reverse ++ (s :: ap) from by
      rw [List.reverse_cons, List.append_assoc]; rfl]
    rw [achouApos_cons]
    exact ih (some s) (s :: ap)

/-- ★★ O SUB-LAÇO DO PULO COM XOR (OS TICKS): a posição anotada desce à remontagem em ticks — em `|u|`
passos. -/
theorem laco_pulaPivo_xor_ticks (u : List SimboloE) (v : EstadoE) (a₀ : Option SimboloE) (h : v.xored = true)
    (e sa tr am av pi ap c q pq q2 mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.pulaPivo) { v with achou := a₀ } e sa tr am av pi ap c q pq q2 u [] [] [] mr am2 vr)
      (u.length)
      = some (aConfigE (some FaseE.pulaPivo) { v with achou := achouApos u a₀ } e sa tr am av pi
          (List.replicate u.length SimboloE.tick ++ ap) c q pq q2 [] [] [] [] mr am2 vr) := by
  induction u generalizing a₀ ap with
  | nil =>
    simp only [List.length_nil, List.replicate_zero, List.nil_append]
    rfl
  | cons t u' ih =>
    rw [List.length_cons, correrE,
      passo_pulaPivo_xor_tick { v with achou := a₀ } e sa tr am av pi ap c q pq q2 u' mr am2 vr h t]
    rw [replicate_tick_append, achouApos_cons]
    exact ih (some t) (SimboloE.tick :: ap)

/-- ★★ O SUB-LAÇO DO PULO SEM XOR (O AUXPIVM): a máscara restaurada vai direto à remontagem — em `|w|`
passos. -/
theorem laco_pulaPivo_semxor_auxPivM (w : List SimboloE) (v : EstadoE) (a₀ : Option SimboloE) (h : v.xored = false)
    (e sa tr am av pi ap c q pq q2 tb mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.pulaPivo) { v with achou := a₀ } e sa tr am av pi ap c q pq q2 tb [] [] w mr am2 vr)
      (w.length)
      = some (aConfigE (some FaseE.pulaPivo) { v with achou := achouApos w a₀ } e sa tr am av pi (w.reverse ++ ap) c q pq q2 tb [] [] [] mr am2 vr) := by
  induction w generalizing a₀ ap with
  | nil =>
    simp only [List.reverse_nil, List.length_nil, List.nil_append]
    rfl
  | cons s w' ih =>
    rw [List.length_cons, correrE,
      passo_pulaPivo_semxor_auxPivM { v with achou := a₀ } e sa tr am av pi ap c q pq q2 tb w' mr am2 vr h s]
    rw [show (s :: w').reverse ++ ap = w'.reverse ++ (s :: ap) from by
      rw [List.reverse_cons, List.append_assoc]; rfl]
    rw [achouApos_cons]
    exact ih (some s) (s :: ap)

/-- ★★ O SUB-LAÇO DO PULO SEM XOR (OS TICKS): a posição anotada desce à remontagem — em `|u|` passos. -/
theorem laco_pulaPivo_semxor_ticks (u : List SimboloE) (v : EstadoE) (a₀ : Option SimboloE) (h : v.xored = false)
    (e sa tr am av pi ap c q pq q2 mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.pulaPivo) { v with achou := a₀ } e sa tr am av pi ap c q pq q2 u [] [] [] mr am2 vr)
      (u.length)
      = some (aConfigE (some FaseE.pulaPivo) { v with achou := achouApos u a₀ } e sa tr am av pi
          (List.replicate u.length SimboloE.tick ++ ap) c q pq q2 [] [] [] [] mr am2 vr) := by
  induction u generalizing a₀ ap with
  | nil =>
    simp only [List.length_nil, List.replicate_zero, List.nil_append]
    rfl
  | cons t u' ih =>
    rw [List.length_cons, correrE,
      passo_pulaPivo_semxor_tick { v with achou := a₀ } e sa tr am av pi ap c q pq q2 u' mr am2 vr h t]
    rw [replicate_tick_append, achouApos_cons]
    exact ih (some t) (SimboloE.tick :: ap)

/-- ★★★ **O BLOCO DO PULO DO PIVÔ COM XOR**: a remontagem inteira do pivô corrente no auxPivots — o
valor, a máscara (via pivM → auxPivM → auxPivots), os ticks, o separador — e ao próximo pivô. -/
theorem bloco_pulaPivo_xor (w u : List SimboloE) (sy : SimboloE)
    (v : EstadoE) (a₀ : Option SimboloE) (h : v.xored = true)
    (e sa tr am av pi ap c q pq q2 mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.pulaPivo) { v with achou := a₀ } e sa tr am av pi ap c q pq q2 u w [sy] [] mr am2 vr)
      (1 + (w.length + (w.length + (u.length + 1))))
      = some (aConfigE (some FaseE.proximoPivo) { v with achou := none } e sa tr am av pi
          (SimboloE.sep :: (List.replicate u.length SimboloE.tick ++ (w ++ (sy :: ap)))) c q pq q2 [] [] [] [] mr am2 vr) := by
  have s1 : correrE aEscalonadora
      (aConfigE (some FaseE.pulaPivo) { v with achou := a₀ } e sa tr am av pi ap c q pq q2 u w [sy] [] mr am2 vr) 1
      = some (aConfigE (some FaseE.pulaPivo) { v with achou := some sy } e sa tr am av pi (sy :: ap) c q pq q2 u w [] [] mr am2 vr) := by
    rw [correrE, passo_pulaPivo_pivV { v with achou := a₀ } e sa tr am av pi ap c q pq q2 u w [] [] mr am2 vr sy]
    rfl
  have s2 := laco_pulaPivo_xor_pivM w v (some sy) h e sa tr am av pi (sy :: ap) c q pq q2 u [] mr am2 vr
  simp only [List.append_nil] at s2
  have s3 := laco_pulaPivo_xor_auxPivM w.reverse v (achouApos w (some sy)) h e sa tr am av pi (sy :: ap) c q pq q2 u mr am2 vr
  have s4 := laco_pulaPivo_xor_ticks u v (achouApos w.reverse (achouApos w (some sy))) h e sa tr am av pi ((w.reverse).reverse ++ (sy :: ap)) c q pq q2 mr am2 vr
  have s5 : correrE aEscalonadora
      (aConfigE (some FaseE.pulaPivo) { v with achou := achouApos u (achouApos w.reverse (achouApos w (some sy))) } e sa tr am av pi
        (List.replicate u.length SimboloE.tick ++ ((w.reverse).reverse ++ (sy :: ap))) c q pq q2 [] [] [] [] mr am2 vr) 1
      = some (aConfigE (some FaseE.proximoPivo) { v with achou := none } e sa tr am av pi
          (SimboloE.sep :: (List.replicate u.length SimboloE.tick ++ ((w.reverse).reverse ++ (sy :: ap)))) c q pq q2 [] [] [] [] mr am2 vr) := by
    rw [correrE, passo_pulaPivo_xor_fim { v with achou := achouApos u (achouApos w.reverse (achouApos w (some sy))) } e sa tr am av pi
      (List.replicate u.length SimboloE.tick ++ ((w.reverse).reverse ++ (sy :: ap))) c q pq q2 mr am2 vr h]
    rfl
  have hchain := correrE_comp aEscalonadora 1 (w.length + ((w.reverse).length + (u.length + 1))) _ _ _ s1
    (correrE_comp aEscalonadora w.length ((w.reverse).length + (u.length + 1)) _ _ _ s2
      (correrE_comp aEscalonadora (w.reverse).length (u.length + 1) _ _ _ s3
        (correrE_comp aEscalonadora u.length 1 _ _ _ s4 s5)))
  simp only [List.length_reverse] at hchain
  rw [show (1 : ℕ) + (w.length + (w.length + (u.length + 1))) = 1 + (w.length + (w.length + (u.length + 1))) from rfl] at *
  simp only [List.reverse_reverse] at hchain
  exact hchain

/-- ★★★ **O BLOCO DO PULO DO PIVÔ SEM XOR**: a remontagem do pivô sem redução — o valor, a máscara
direto do auxPivM, os ticks, o separador — e ao próximo pivô. -/
theorem bloco_pulaPivo_semxor (w u : List SimboloE) (sy : SimboloE)
    (v : EstadoE) (a₀ : Option SimboloE) (h : v.xored = false)
    (e sa tr am av pi ap c q pq q2 mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.pulaPivo) { v with achou := a₀ } e sa tr am av pi ap c q pq q2 u [] [sy] w mr am2 vr)
      (1 + (w.length + (u.length + 1)))
      = some (aConfigE (some FaseE.proximoPivo) { v with achou := none } e sa tr am av pi
          (SimboloE.sep :: (List.replicate u.length SimboloE.tick ++ (w.reverse ++ (sy :: ap)))) c q pq q2 [] [] [] [] mr am2 vr) := by
  have s1 : correrE aEscalonadora
      (aConfigE (some FaseE.pulaPivo) { v with achou := a₀ } e sa tr am av pi ap c q pq q2 u [] [sy] w mr am2 vr) 1
      = some (aConfigE (some FaseE.pulaPivo) { v with achou := some sy } e sa tr am av pi (sy :: ap) c q pq q2 u [] [] w mr am2 vr) := by
    rw [correrE, passo_pulaPivo_pivV { v with achou := a₀ } e sa tr am av pi ap c q pq q2 u [] [] w mr am2 vr sy]
    rfl
  have s2 := laco_pulaPivo_semxor_auxPivM w v (some sy) h e sa tr am av pi (sy :: ap) c q pq q2 u mr am2 vr
  have s3 := laco_pulaPivo_semxor_ticks u v (achouApos w (some sy)) h e sa tr am av pi (w.reverse ++ (sy :: ap)) c q pq q2 mr am2 vr
  have s4 : correrE aEscalonadora
      (aConfigE (some FaseE.pulaPivo) { v with achou := achouApos u (achouApos w (some sy)) } e sa tr am av pi
        (List.replicate u.length SimboloE.tick ++ (w.reverse ++ (sy :: ap))) c q pq q2 [] [] [] [] mr am2 vr) 1
      = some (aConfigE (some FaseE.proximoPivo) { v with achou := none } e sa tr am av pi
          (SimboloE.sep :: (List.replicate u.length SimboloE.tick ++ (w.reverse ++ (sy :: ap)))) c q pq q2 [] [] [] [] mr am2 vr) := by
    rw [correrE, passo_pulaPivo_semxor_fim { v with achou := achouApos u (achouApos w (some sy)) } e sa tr am av pi
      (List.replicate u.length SimboloE.tick ++ (w.reverse ++ (sy :: ap))) c q pq q2 mr am2 vr h]
    rfl
  exact correrE_comp aEscalonadora 1 (w.length + (u.length + 1)) _ _ _ s1
    (correrE_comp aEscalonadora w.length (u.length + 1) _ _ _ s2
      (correrE_comp aEscalonadora u.length 1 _ _ _ s3 s4))

/-- ★★ O SUB-LAÇO DA LEITURA DO PIVÔ (OS BITS): os bits da máscara do pivô descem ao pivM — em `|m|`
passos, ficando na fase. -/
theorem laco_lePivo_bits (m : List Bool) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr am av ap c q pq q2 tb pm pv apm mr am2 vr rest : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.lePivo) { v with achou := a₀ } e sa tr am av ((m.map simboloDeBit) ++ rest) ap c q pq q2 tb pm pv apm mr am2 vr)
      (m.length)
      = some (aConfigE (some FaseE.lePivo) { v with achou := achouApos (m.map simboloDeBit) a₀ } e sa tr am av rest ap c q pq q2 tb
          ((m.map simboloDeBit).reverse ++ pm) pv apm mr am2 vr) := by
  induction m generalizing a₀ pm with
  | nil =>
    simp only [List.map_nil, List.nil_append, List.reverse_nil]
    rfl
  | cons b m' ih =>
    rw [List.map_cons, List.cons_append, List.length_cons, correrE,
      passo_lePivo_bit { v with achou := a₀ } e sa tr am av ((m'.map simboloDeBit) ++ rest) ap c q pq q2 tb pm pv apm mr am2 vr b]
    rw [show (simboloDeBit b :: (m'.map simboloDeBit)).reverse ++ pm
        = (m'.map simboloDeBit).reverse ++ (simboloDeBit b :: pm) from by
      rw [List.reverse_cons, List.append_assoc]; rfl]
    rw [achouApos_cons]
    exact ih (some (simboloDeBit b)) (simboloDeBit b :: pm)

/-- ★ O tick na cabeça do replicate com cauda é o replicate com o tick na cauda. -/
theorem tick_cons_replicate_append (j : ℕ) (c : List SimboloE) :
    SimboloE.tick :: (List.replicate j SimboloE.tick ++ c)
      = List.replicate j SimboloE.tick ++ (SimboloE.tick :: c) := by
  rw [← List.cons_append, ← List.replicate_succ, replicate_tick_append]

/-- ★★ O SUB-LAÇO DA LEITURA DO PIVÔ (OS TICKS): a posição anotada desce à conta e à cópia — em `j`
passos, ficando na fase. -/
theorem laco_lePivo_ticks (j : ℕ) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr am av ap c q pq q2 tb pm pv apm mr am2 vr rest : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.lePivo) { v with achou := a₀ } e sa tr am av (List.replicate j SimboloE.tick ++ rest) ap c q pq q2 tb pm pv apm mr am2 vr)
      (j)
      = some (aConfigE (some FaseE.lePivo) { v with achou := achouApos (List.replicate j SimboloE.tick) a₀ } e sa tr am av rest ap
          (List.replicate j SimboloE.tick ++ c) q pq q2 (List.replicate j SimboloE.tick ++ tb) pm pv apm mr am2 vr) := by
  induction j generalizing a₀ c tb with
  | zero =>
    simp only [List.replicate_zero, List.nil_append]
    rfl
  | succ j' ih =>
    rw [List.replicate_succ, List.cons_append, correrE,
      passo_lePivo_tick { v with achou := a₀ } e sa tr am av (List.replicate j' SimboloE.tick ++ rest) ap c q pq q2 tb pm pv apm mr am2 vr]
    rw [show achouApos (SimboloE.tick :: List.replicate j' SimboloE.tick) a₀
        = achouApos (List.replicate j' SimboloE.tick) (some SimboloE.tick) from achouApos_cons _ _ _]
    rw [← List.replicate_succ]
    rw [replicate_tick_append j' c, replicate_tick_append j' tb]
    exact ih (some SimboloE.tick) (SimboloE.tick :: c) (SimboloE.tick :: tb)

/-- ★★★ **O BLOCO DA LEITURA DO PIVÔ**: um pivô inteiro do layout direto — o valor ao pivV, a máscara ao
pivM, os ticks à conta e à cópia, o separador consumido — e à restauração da máscara do pivô. -/
theorem bloco_lePivo (m : List Bool) (j : ℕ) (y : Bool)
    (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr am av ap c q pq q2 tb pm pv apm mr am2 vr rest : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.lePivo) { v with achou := a₀ } e sa tr am av
        (simboloDeValor y :: ((m.map simboloDeBit) ++ ((List.replicate j SimboloE.tick) ++ (SimboloE.sep :: rest)))) ap c q pq q2 tb pm pv apm mr am2 vr)
      (1 + (m.length + (j + 1)))
      = some (aConfigE (some FaseE.restauraPivM) { v with achou := some SimboloE.sep } e sa tr am av rest ap
          (List.replicate j SimboloE.tick ++ c) q pq q2 (List.replicate j SimboloE.tick ++ tb)
          ((m.map simboloDeBit).reverse ++ pm) (simboloDeValor y :: pv) apm mr am2 vr) := by
  have s1 : correrE aEscalonadora
      (aConfigE (some FaseE.lePivo) { v with achou := a₀ } e sa tr am av
        (simboloDeValor y :: ((m.map simboloDeBit) ++ ((List.replicate j SimboloE.tick) ++ (SimboloE.sep :: rest)))) ap c q pq q2 tb pm pv apm mr am2 vr) 1
      = some (aConfigE (some FaseE.lePivo) { v with achou := some (simboloDeValor y) } e sa tr am av
          ((m.map simboloDeBit) ++ ((List.replicate j SimboloE.tick) ++ (SimboloE.sep :: rest))) ap c q pq q2 tb pm (simboloDeValor y :: pv) apm mr am2 vr) := by
    rw [correrE, passo_lePivo_valor { v with achou := a₀ } e sa tr am av
      ((m.map simboloDeBit) ++ ((List.replicate j SimboloE.tick) ++ (SimboloE.sep :: rest))) ap c q pq q2 tb pm pv apm mr am2 vr y]
    rfl
  have s2 := laco_lePivo_bits m v (some (simboloDeValor y)) e sa tr am av ap c q pq q2 tb pm
    (simboloDeValor y :: pv) apm mr am2 vr ((List.replicate j SimboloE.tick) ++ (SimboloE.sep :: rest))
  have s3 := laco_lePivo_ticks j v (achouApos (m.map simboloDeBit) (some (simboloDeValor y))) e sa tr am av ap c q pq q2 tb
    ((m.map simboloDeBit).reverse ++ pm) (simboloDeValor y :: pv) apm mr am2 vr (SimboloE.sep :: rest)
  have s4 : correrE aEscalonadora
      (aConfigE (some FaseE.lePivo)
        { v with achou := achouApos (List.replicate j SimboloE.tick) (achouApos (m.map simboloDeBit) (some (simboloDeValor y))) }
        e sa tr am av (SimboloE.sep :: rest) ap
        (List.replicate j SimboloE.tick ++ c) q pq q2 (List.replicate j SimboloE.tick ++ tb)
        ((m.map simboloDeBit).reverse ++ pm) (simboloDeValor y :: pv) apm mr am2 vr) 1
      = some (aConfigE (some FaseE.restauraPivM) { v with achou := some SimboloE.sep } e sa tr am av rest ap
          (List.replicate j SimboloE.tick ++ c) q pq q2 (List.replicate j SimboloE.tick ++ tb)
          ((m.map simboloDeBit).reverse ++ pm) (simboloDeValor y :: pv) apm mr am2 vr) := by
    rw [correrE, passo_lePivo_sep
      { v with achou := achouApos (List.replicate j SimboloE.tick) (achouApos (m.map simboloDeBit) (some (simboloDeValor y))) }
      e sa tr am av rest ap (List.replicate j SimboloE.tick ++ c) q pq q2 (List.replicate j SimboloE.tick ++ tb)
      ((m.map simboloDeBit).reverse ++ pm) (simboloDeValor y :: pv) apm mr am2 vr]
    rfl
  exact correrE_comp aEscalonadora 1 (m.length + (j + 1)) _ _ _ s1
    (correrE_comp aEscalonadora m.length (j + 1) _ _ _ s2
      (correrE_comp aEscalonadora j 1 _ _ _ s3 s4))

/-- ★ **A PONTE DA MÁSCARA**: a máscara codificada na fita é a lista de booleanos da função do solver,
símbolo a símbolo. -/
theorem codificaMascara_eq_map_ofFn {n : ℕ} (a : Fin n → Bool) :
    codificaMascara a = (List.ofFn a).map simboloDeBit := by
  unfold codificaMascara simboloDeBit
  rw [List.ofFn_eq_map, List.map_map]
  rfl

/-- ★ **A PONTE DO VALOR**: o xor dos valores como booleanos é a soma em ZMod 2 — a conjugação do valor
na forma limpa. -/
theorem valor_zmod2 (x y : ZMod 2) : (decide (x = 1) != decide (y = 1)) = decide (x + y = 1) := by
  fin_cases x <;> fin_cases y <;> decide

/-- ★ **A PONTE DO VALOR NOS SÍMBOLOS**: o símbolo do valor xorado é o símbolo da soma. -/
theorem simboloDeValor_zmod2 (x y : ZMod 2) :
    simboloDeValor ((x = 1) != (y = 1)) = simboloDeValor (((x + y : ZMod 2) = 1)) := by
  congr 1
  exact valor_zmod2 x y

/-- ★ A contagem do replicate com cauda: o replicate crescido é o replicate com o símbolo na cauda. -/
theorem replicate_append_cons (i : ℕ) (s : SimboloE) (c : List SimboloE) :
    List.replicate (i + 1) s ++ c = List.replicate i s ++ (s :: c) := by
  induction i generalizing c with
  | zero => rfl
  | succ i ih =>
    rw [List.replicate_succ, List.cons_append, ih, List.replicate_succ, List.cons_append]

/-- ★ **A PONTE DA POSIÇÃO NA LISTA**: a lista se parte na posição i — os primeiros i, o bit da posição,
o resto. (A forma que o teste do bit consome.) -/
theorem list_split_at (L : List Bool) (i : ℕ) (hi : i < L.length) :
    L = L.take i ++ L[i] :: L.drop (i + 1) := by
  have h2 : L.drop i = L[i] :: L.drop (i + 1) := List.drop_eq_getElem_cons hi
  conv_lhs => rw [← List.take_append_drop (i := i) (l := L), h2]

/-- ★ **A PONTE DO BIT DA FUNÇÃO**: o bit da máscara do solver na posição i é o i-ésimo da lista. -/
theorem getElem_ofFn_bool {n : ℕ} (a : Fin n → Bool) (i : ℕ) (hi : i < n) :
    (List.ofFn a)[i]'(by simp [hi]) = a ⟨i, hi⟩ := by
  simp only [List.getElem_ofFn]

/-- ★ O xorBits é o zip com o xor: a forma da ponte com o solver. -/
theorem xorBits_eq_zipWith (w p : List Bool) (h : p.length = w.length) :
    xorBits w p = List.zipWith (fun a b => a != b) w p := by
  induction w generalizing p with
  | nil =>
    cases p with
    | nil => rfl
    | cons b p' => simp [List.length_cons] at h
  | cons a w' ih =>
    cases p with
    | nil => simp [List.length_cons] at h
    | cons b p' =>
      have h' : p'.length = w'.length := by
        simp only [List.length_cons] at h
        omega
      rw [xorBits, List.zipWith, ih p' h']

/-- ★ O zip de listas de funções é a lista da aplicação ponto a ponto. -/
theorem zipWith_ofFn {n : ℕ} (f : Bool → Bool → Bool) (a b : Fin n → Bool) :
    List.zipWith f (List.ofFn a) (List.ofFn b) = List.ofFn (fun i => f (a i) (b i)) := by
  induction n with
  | zero => rfl
  | succ n' ih =>
    rw [List.ofFn_succ, List.ofFn_succ, List.ofFn_succ, List.zipWith_cons_cons]
    rw [ih (fun j => a j.succ) (fun j => b j.succ)]

/-- ★★ **A PONTE DO XOR**: o xor alinhado na fita é o xorPonto do solver, bit a bit. -/
theorem xorBits_ofFn {n : ℕ} (a b : Fin n → Bool) :
    xorBits (List.ofFn a) (List.ofFn b) = List.ofFn (xorPonto a b) := by
  rw [xorBits_eq_zipWith (List.ofFn a) (List.ofFn b) (by simp [List.length_ofFn]), zipWith_ofFn]
  unfold xorPonto
  rfl

/-- ★★ **O LAÇO DA DECISÃO DO PIVÔ (OS B0)**: a varredura pula os b0 — ao trabalho, e a conta cresce em
ticks — em `u` passos, ficando na fase. -/
theorem laco_decidePivo_b0 (u : ℕ)
    (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr av pi ap c q pq q2 tb pm pv apm mr am2 vr rest : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.decidePivo) { v with achou := a₀ } e sa tr
        (List.replicate u SimboloE.b0 ++ (SimboloE.b1 :: rest)) av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      (u)
      = some (aConfigE (some FaseE.decidePivo) { v with achou := achouApos (List.replicate u SimboloE.b0) a₀ } e sa
          (List.replicate u SimboloE.b0 ++ tr) (SimboloE.b1 :: rest) av pi ap
          (List.replicate u SimboloE.tick ++ c) q pq q2 tb pm pv apm mr am2 vr) := by
  induction u generalizing a₀ tr c with
  | zero =>
    simp only [List.replicate_zero, List.nil_append, achouApos]
    rfl
  | succ u' ih =>
    rw [List.replicate_succ, List.cons_append, List.cons_append, correrE,
      passo_decidePivo_b0 { v with achou := a₀ } e sa tr (List.replicate u' SimboloE.b0 ++ (SimboloE.b1 :: rest)) av pi ap c q pq q2 tb pm pv apm mr am2 vr]
    rw [show achouApos (SimboloE.b0 :: List.replicate u' SimboloE.b0) a₀
        = achouApos (List.replicate u' SimboloE.b0) (some SimboloE.b0) from achouApos_cons _ _ _]
    rw [show SimboloE.b0 :: (List.replicate u' SimboloE.b0 ++ tr)
        = List.replicate u' SimboloE.b0 ++ (SimboloE.b0 :: tr) from by
      rw [← List.cons_append, ← List.replicate_succ, replicate_append_cons]]
    rw [replicate_append_cons u' SimboloE.tick c]
    exact ih (some SimboloE.b0) (SimboloE.b0 :: tr) (SimboloE.tick :: c)

/-- ★★ **O BLOCO DA DECISÃO DO PIVÔ (O B1)**: encontrado o b1, à restauração da decisão. -/
theorem bloco_decidePivo_b1 (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr av pi ap c q pq q2 tb pm pv apm mr am2 vr rest : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.decidePivo) { v with achou := a₀ } e sa tr (SimboloE.b1 :: rest) av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      (1)
      = some (aConfigE (some FaseE.restauraDecide) { v with achou := some SimboloE.b1 } e sa tr (SimboloE.b1 :: rest) av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  rw [correrE, passo_decidePivo_b1 { v with achou := a₀ } e sa tr rest av pi ap c q pq q2 tb pm pv apm mr am2 vr]
  rfl

/-- ★★ **O BLOCO DA DECISÃO DO PIVÔ (O ESVAZIO)**: a máscara anulou — ao descarte. -/
theorem bloco_decidePivo_vazio (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.decidePivo) { v with achou := a₀ } e sa tr [] av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      (1)
      = some (aConfigE (some FaseE.descarta) { v with achou := none } e sa tr [] av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  rw [correrE, passo_decidePivo_vazio { v with achou := a₀ } e sa tr av pi ap c q pq q2 tb pm pv apm mr am2 vr]
  rfl

/-- ★★ **O BLOCO DA RESTAURAÇÃO DA DECISÃO**: os b0 do trabalho voltam à máscara — em `u + 1` passos, à
inserção do pivô. -/
theorem bloco_restauraDecide (u : ℕ)
    (v : EstadoE) (a₀ : Option SimboloE)
    (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.restauraDecide) { v with achou := a₀ } e sa (List.replicate u SimboloE.b0) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      (u + 1)
      = some (aConfigE (some FaseE.inserePivo) { v with achou := none } e sa [] (List.replicate u SimboloE.b0 ++ am) av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  induction u generalizing a₀ am with
  | zero =>
    simp only [List.replicate_zero, Nat.zero_add, List.nil_append]
    rw [correrE, passo_restauraDecide_vazio { v with achou := a₀ } e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr]
    rfl
  | succ u' ih =>
    rw [List.replicate_succ, correrE,
      passo_restauraDecide { v with achou := a₀ } e sa (List.replicate u' SimboloE.b0) am av pi ap c q pq q2 tb pm pv apm mr am2 vr SimboloE.b0]
    rw [← List.replicate_succ, replicate_append_cons u' SimboloE.b0 am]
    exact ih (some SimboloE.b0) (SimboloE.b0 :: am)

/-- ★★★ **O BLOCO DO TESTE DO BIT NA POSIÇÃO** (a forma da ponte embutida): a máscara do solver na fita,
a conta em ticks da posição — os primeiros `i.val` bits ao trabalho (invertidos), o bit `ac i` lido ao
bitT, e à restauração do teste. -/
theorem bloco_testaBit_pos {n : ℕ} (ac : Fin n → Bool) (i : Fin n)
    (v : EstadoE) (e sa tr av pi ap q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.testaBit) v e sa tr ((List.ofFn ac).map simboloDeBit) av pi ap
        (List.replicate i.val SimboloE.tick) q pq q2 tb pm pv apm mr am2 vr)
      (i.val + 1)
      = some (aConfigE (some FaseE.restauraTesta)
          { v with achou := some (simboloDeBit (ac i)), bitT := (simboloDeBit (ac i) == SimboloE.b1) } e sa
          (((List.take i.val (List.ofFn ac)).map simboloDeBit).reverse ++ tr)
          (simboloDeBit (ac i) :: (((List.ofFn ac).drop (i.val + 1)).map simboloDeBit)) av pi ap [] q pq q2 tb pm pv apm mr am2 vr) := by
  have hi : i.val < (List.ofFn ac).length := by simp [List.length_ofFn, i.isLt]
  have hsplit := list_split_at (List.ofFn ac) i.val hi
  have hmask : (List.ofFn ac).map simboloDeBit
      = ((List.take i.val (List.ofFn ac)).map simboloDeBit) ++
        (simboloDeBit ((List.ofFn ac)[i.val]'hi) ::
          (((List.ofFn ac).drop (i.val + 1)).map simboloDeBit)) := by
    conv_lhs => rw [hsplit]
    rw [List.map_append, List.map_cons]
  have h3 := bloco_testaBit (List.take i.val (List.ofFn ac)) ((List.ofFn ac)[i.val]'hi)
    (((List.ofFn ac).drop (i.val + 1)).map simboloDeBit) v e sa tr av pi ap q pq q2 tb pm pv apm mr am2 vr
  have hlen : (List.take i.val (List.ofFn ac)).length = i.val := by
    rw [List.length_take, List.length_ofFn]
    exact min_eq_left (Nat.le_of_lt i.isLt)
  rw [hlen] at h3
  rw [hmask.symm] at h3
  rw [getElem_ofFn_bool] at h3
  exact h3

/-- ★ **A PONTE DA PARTIÇÃO DO OFN COM O BIT DA FUNÇÃO**: a lista da máscara se parte na posição do pivô
com o bit `ac i` explícito. -/
theorem ofFn_split_bool {n : ℕ} (ac : Fin n → Bool) (i : Fin n) :
    List.ofFn ac = List.take i.val (List.ofFn ac) ++ ac i :: List.drop (i.val + 1) (List.ofFn ac) := by
  have hi : i.val < (List.ofFn ac).length := by simp [List.length_ofFn, i.isLt]
  conv_lhs => rw [list_split_at (List.ofFn ac) i.val hi]
  rw [getElem_ofFn_bool ac i.val i.isLt]

/-- [DEF] O pivô com a posição anotada, na codificação da pilha (o layout direto). -/
def encodePivo {n : ℕ} (t : (Fin n → Bool) × ZMod 2 × Fin n) : List SimboloE :=
  pivNaPilha (t.1, t.2.1) t.2.2

/-- [DEF] O pivô com a posição anotada, na codificação invertida (o layout do auxPivots na remontagem). -/
def encodePivoInv {n : ℕ} (t : (Fin n → Bool) × ZMod 2 × Fin n) : List SimboloE :=
  SimboloE.sep :: ((List.replicate t.2.2.val SimboloE.tick) ++
    (((List.ofFn t.1).map simboloDeBit).reverse ++ [simboloDeValor (t.2.1 = 1)]))

/-- ★ O passo da redução com o bit aceso: a máscara xora o pivô e o valor soma. -/
theorem passoReduzir_bit_aceso {n : ℕ} (m : Fin n → Bool) (v₂ : ZMod 2) (av : (Fin n → Bool) × ZMod 2)
    (i : Fin n) (hp : bitPivo m = some i) (hb : av.1 i = true) :
    TGLExt.OSolverGF2_Parte2.passoReduzir (m, v₂) av = (xorPonto av.1 m, av.2 + v₂) := by
  unfold TGLExt.OSolverGF2_Parte2.passoReduzir
  simp [hp, hb]

/-- ★ O passo da redução com o bit apagado: a equação não muda. -/
theorem passoReduzir_bit_apagado {n : ℕ} (m : Fin n → Bool) (v₂ : ZMod 2) (av : (Fin n → Bool) × ZMod 2)
    (i : Fin n) (hp : bitPivo m = some i) (hb : av.1 i = false) :
    TGLExt.OSolverGF2_Parte2.passoReduzir (m, v₂) av = av := by
  unfold TGLExt.OSolverGF2_Parte2.passoReduzir
  simp [hp, hb]

/-- [DEF] O custo do ciclo de um pivô com o bit apagado. -/
def custoApagado (n i : ℕ) : ℕ :=
  1 + (n + (i + 1)) + ((n + 1) + ((i + 1) + ((i + 1) + ((1 + (n + (i + 1))) + 1))))

/-- [DEF] O custo do ciclo de um pivô com o bit aceso. -/
def custoAceso (n i : ℕ) : ℕ :=
  1 + (n + (i + 1)) + ((n + 1) + ((i + 1) + ((i + 1) + ((n + 1) + ((n + 1) + ((1 + (n + (n + (i + 1)))) + 1))))))

/-- [DEF] O custo do ciclo dos pivôs: por pivô, o custo do seu caso (o bit da posição decide), com a
equação evoluindo pelo passo da redução. -/
def custoCiclo {n : ℕ} (ac : Fin n → Bool) (vc : ZMod 2) :
    List ((Fin n → Bool) × ZMod 2 × Fin n) → ℕ
  | [] => 0
  | (mp, vp, ip) :: R' =>
    cond (ac ip) (custoAceso n ip.val) (custoApagado n ip.val) +
      custoCiclo (cond (ac ip) (xorPonto ac mp) ac) (cond (ac ip) (vc + vp) vc) R'

/-- ★★★ **O BLOCO DO CICLO DE UM PIVÔ (O BIT APAGADO)**: o pivô inteiro processado contra a equação
corrente quando o bit da sua posição está apagado — a leitura, a restauração da máscara, o teste do bit,
a restauração, e a remontagem sem xor — fechando no lePivo seguinte com a equação intacta. O invariante
do `passoReduzir` quando o bit é falso: a equação não muda. As pilhas de trabalho são vazias nas bordas
do ciclo (a forma do invariante). -/
theorem bloco_ciclo_pivo_apagado {n : ℕ} (mp : Fin n → Bool) (vp : ZMod 2) (i : Fin n)
    (ac : Fin n → Bool) (vc : ZMod 2) (hbit : ac i = false)
    (v : EstadoE) (a₀ : Option SimboloE)
    (e sa ap₀ restENC : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.lePivo) { v with achou := a₀ } e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)]
        (simboloDeValor (vp = 1) :: (((List.ofFn mp).map simboloDeBit) ++
          ((List.replicate i.val SimboloE.tick) ++ (SimboloE.sep :: restENC)))) ap₀ [] [] [] [] [] [] [] [] [] [] [])
      (1 + (n + (i.val + 1)) + ((n + 1) + ((i.val + 1) + ((i.val + 1) + ((1 + (n + (i.val + 1))) + 1)))))
      = some (aConfigE (some FaseE.lePivo) { v with achou := none, xored := false, bitT := (simboloDeBit (ac i) == SimboloE.b1) } e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] restENC
        (SimboloE.sep :: ((List.replicate i.val SimboloE.tick) ++
          (((List.ofFn mp).map simboloDeBit).reverse ++ (simboloDeValor (vp = 1) :: ap₀)))) [] [] [] [] [] [] [] [] [] [] []) := by
  have hlen : (List.take i.val (List.ofFn ac)).length = i.val := by
    rw [List.length_take, List.length_ofFn]
    exact min_eq_left (Nat.le_of_lt i.isLt)
  have h1 := bloco_lePivo (List.ofFn mp) i.val (vp = 1) v a₀ e sa []
    ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] ap₀ [] [] [] [] [] [] [] [] [] [] [] restENC
  simp only [List.append_nil, List.length_ofFn] at h1
  have h2 := bloco_restauraPivM ((List.ofFn mp).reverse) { v with achou := some SimboloE.sep } e sa []
    ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] restENC ap₀
    (List.replicate i.val SimboloE.tick) [] [] [] (List.replicate i.val SimboloE.tick)
    [simboloDeValor (vp = 1)] [] [] [] []
  simp only [List.append_nil, List.map_reverse, List.reverse_reverse, List.length_reverse, List.length_ofFn] at h2
  have h3 := bloco_testaBit_pos ac i { v with achou := none } e sa []
    [simboloDeValor (vc = 1)] restENC ap₀ [] [] [] (List.replicate i.val SimboloE.tick) []
    [simboloDeValor (vp = 1)] ((List.ofFn mp).map simboloDeBit) [] [] []
  simp only [List.append_nil, ← List.map_reverse] at h3
  have hb4 : (simboloDeBit (ac i) == SimboloE.b1) = false := by
    rw [hbit]
    rfl
  have h4 := bloco_restauraTesta_apagado ((List.take i.val (List.ofFn ac)).reverse)
    { v with achou := some (simboloDeBit (ac i)), bitT := (simboloDeBit (ac i) == SimboloE.b1) } hb4
    e sa (simboloDeBit (ac i) :: (((List.ofFn ac).drop (i.val + 1)).map simboloDeBit))
    [simboloDeValor (vc = 1)] restENC ap₀ [] [] [] [] (List.replicate i.val SimboloE.tick) []
    [simboloDeValor (vp = 1)] ((List.ofFn mp).map simboloDeBit) [] [] []
  have hmask2 : ((List.take i.val (List.ofFn ac)).map simboloDeBit) ++
      (simboloDeBit (ac i) :: (((List.ofFn ac).drop (i.val + 1)).map simboloDeBit))
      = (List.ofFn ac).map simboloDeBit := by
    rw [← List.map_cons, ← List.map_append, ← ofFn_split_bool]
  have href : (((List.take i.val (List.ofFn ac)).reverse).map simboloDeBit).reverse
      = ((List.take i.val (List.ofFn ac)).map simboloDeBit) := by
    rw [List.map_reverse, List.reverse_reverse]
  simp only [List.length_reverse, hlen] at h4
  rw [href] at h4
  rw [hmask2] at h4
  have h5 := bloco_pulaPivo_semxor ((List.ofFn mp).map simboloDeBit)
    (List.replicate i.val SimboloE.tick) (simboloDeValor (vp = 1))
    { v with achou := none, xored := false, bitT := (simboloDeBit (ac i) == SimboloE.b1) } none (by rfl) e sa []
    ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] restENC ap₀ [] [] [] [] [] [] []
  simp only [List.length_replicate, List.length_map, List.length_ofFn] at h5
  have s6 : correrE aEscalonadora
      (aConfigE (some FaseE.proximoPivo) { v with achou := none, xored := false, bitT := (simboloDeBit (ac i) == SimboloE.b1) } e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] restENC
        (SimboloE.sep :: ((List.replicate i.val SimboloE.tick) ++
          (((List.ofFn mp).map simboloDeBit).reverse ++ (simboloDeValor (vp = 1) :: ap₀)))) [] [] [] [] [] [] [] [] [] [] []) 1
      = some (aConfigE (some FaseE.lePivo) { v with achou := none, xored := false, bitT := (simboloDeBit (ac i) == SimboloE.b1) } e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] restENC
        (SimboloE.sep :: ((List.replicate i.val SimboloE.tick) ++
          (((List.ofFn mp).map simboloDeBit).reverse ++ (simboloDeValor (vp = 1) :: ap₀)))) [] [] [] [] [] [] [] [] [] [] []) := by
    rw [correrE, passo_proximoPivo { v with achou := none, xored := false, bitT := (simboloDeBit (ac i) == SimboloE.b1) } e sa []
      ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] restENC
      (SimboloE.sep :: ((List.replicate i.val SimboloE.tick) ++
        (((List.ofFn mp).map simboloDeBit).reverse ++ (simboloDeValor (vp = 1) :: ap₀)))) [] [] [] [] [] [] [] [] [] [] []]
    rfl
  exact correrE_comp aEscalonadora (1 + (n + (i.val + 1))) ((n + 1) + ((i.val + 1) + ((i.val + 1) + ((1 + (n + (i.val + 1))) + 1)))) _ _ _ h1
    (correrE_comp aEscalonadora (n + 1) ((i.val + 1) + ((i.val + 1) + ((1 + (n + (i.val + 1))) + 1))) _ _ _ h2
      (correrE_comp aEscalonadora (i.val + 1) ((i.val + 1) + ((1 + (n + (i.val + 1))) + 1)) _ _ _ h3
        (correrE_comp aEscalonadora (i.val + 1) ((1 + (n + (i.val + 1))) + 1) _ _ _ h4
          (correrE_comp aEscalonadora (1 + (n + (i.val + 1))) 1 _ _ _ h5 s6))))

/-- ★ O comprimento do xor alinhado: preservado quando as listas têm o mesmo comprimento. -/
theorem xorBits_length (w p : List Bool) (h : p.length = w.length) :
    (xorBits w p).length = w.length := by
  induction w generalizing p with
  | nil =>
    cases p with
    | nil => rfl
    | cons b p' => simp [List.length_cons] at h
  | cons a w' ih =>
    cases p with
    | nil => simp [List.length_cons] at h
    | cons b p' =>
      have h' : p'.length = w'.length := by
        simp only [List.length_cons] at h
        omega
      rw [xorBits, List.length_cons, ih p' h', List.length_cons]

/-- ★★★ **O BLOCO DO CICLO DE UM PIVÔ (O BIT ACESO)**: o pivô inteiro processado contra a equação
corrente quando o bit da sua posição está aceso — a leitura, a restauração da máscara, o teste do bit, o
xor das máscaras (a conjugação), o xor dos valores, e a remontagem com xor — fechando no lePivo seguinte
com a equação xorada. O invariante do `passoReduzir` quando o bit é verdadeiro: a máscara xora o pivô e o
valor soma. -/
theorem bloco_ciclo_pivo_aceso {n : ℕ} (mp : Fin n → Bool) (vp : ZMod 2) (i : Fin n)
    (ac : Fin n → Bool) (vc : ZMod 2) (hbit : ac i = true)
    (v : EstadoE) (a₀ : Option SimboloE)
    (e sa ap₀ restENC : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.lePivo) { v with achou := a₀ } e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)]
        (simboloDeValor (vp = 1) :: (((List.ofFn mp).map simboloDeBit) ++
          ((List.replicate i.val SimboloE.tick) ++ (SimboloE.sep :: restENC)))) ap₀ [] [] [] [] [] [] [] [] [] [] [])
      (1 + (n + (i.val + 1)) + ((n + 1) + ((i.val + 1) + ((i.val + 1) + ((n + 1) + ((n + 1) + ((1 + (n + (n + (i.val + 1)))) + 1)))))))
      = some (aConfigE (some FaseE.lePivo)
          { v with achou := none, xored := true, bitT := ((some (simboloDeValor (vp = 1))) == some SimboloE.v1) } e sa []
        ((List.ofFn (xorPonto ac mp)).map simboloDeBit) [simboloDeValor ((vc + vp : ZMod 2) = 1)] restENC
        (SimboloE.sep :: ((List.replicate i.val SimboloE.tick) ++
          (((List.ofFn mp).map simboloDeBit).reverse ++ (simboloDeValor (vp = 1) :: ap₀)))) [] [] [] [] [] [] [] [] [] [] []) := by
  have hlen : (List.take i.val (List.ofFn ac)).length = i.val := by
    rw [List.length_take, List.length_ofFn]
    exact min_eq_left (Nat.le_of_lt i.isLt)
  have h1 := bloco_lePivo (List.ofFn mp) i.val (vp = 1) v a₀ e sa []
    ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] ap₀ [] [] [] [] [] [] [] [] [] [] [] restENC
  simp only [List.append_nil, List.length_ofFn] at h1
  have h2 := bloco_restauraPivM ((List.ofFn mp).reverse) { v with achou := some SimboloE.sep } e sa []
    ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] restENC ap₀
    (List.replicate i.val SimboloE.tick) [] [] [] (List.replicate i.val SimboloE.tick)
    [simboloDeValor (vp = 1)] [] [] [] []
  simp only [List.append_nil, List.map_reverse, List.reverse_reverse, List.length_reverse,
    List.length_ofFn] at h2
  have h3 := bloco_testaBit_pos ac i { v with achou := none } e sa []
    [simboloDeValor (vc = 1)] restENC ap₀ [] [] [] (List.replicate i.val SimboloE.tick) []
    [simboloDeValor (vp = 1)] ((List.ofFn mp).map simboloDeBit) [] [] []
  simp only [List.append_nil, ← List.map_reverse] at h3
  have hb4 : (simboloDeBit (ac i) == SimboloE.b1) = true := by
    rw [hbit]
    rfl
  have h4 := bloco_restauraTesta_aceso ((List.take i.val (List.ofFn ac)).reverse)
    { v with achou := some (simboloDeBit (ac i)), bitT := (simboloDeBit (ac i) == SimboloE.b1) } hb4
    e sa (simboloDeBit (ac i) :: (((List.ofFn ac).drop (i.val + 1)).map simboloDeBit))
    [simboloDeValor (vc = 1)] restENC ap₀ [] [] [] [] (List.replicate i.val SimboloE.tick) []
    [simboloDeValor (vp = 1)] ((List.ofFn mp).map simboloDeBit) [] [] []
  have hmask2 : ((List.take i.val (List.ofFn ac)).map simboloDeBit) ++
      (simboloDeBit (ac i) :: (((List.ofFn ac).drop (i.val + 1)).map simboloDeBit))
      = (List.ofFn ac).map simboloDeBit := by
    rw [← List.map_cons, ← List.map_append, ← ofFn_split_bool]
  have href : (((List.take i.val (List.ofFn ac)).reverse).map simboloDeBit).reverse
      = ((List.take i.val (List.ofFn ac)).map simboloDeBit) := by
    rw [List.map_reverse, List.reverse_reverse]
  simp only [List.length_reverse, hlen] at h4
  rw [href] at h4
  rw [hmask2] at h4
  have hlenmp : (List.ofFn mp).length = (List.ofFn ac).length := by
    rw [List.length_ofFn, List.length_ofFn]
  have h5 := bloco_xorMascara (List.ofFn ac) (List.ofFn mp) hlenmp
    { v with achou := none, xored := true, bitT := (simboloDeBit (ac i) == SimboloE.b1) } e sa []
    [simboloDeValor (vc = 1)] restENC ap₀ [] [] [] []
    (List.replicate i.val SimboloE.tick) [] [simboloDeValor (vp = 1)] [] [] []
  simp only [List.append_nil, List.length_ofFn] at h5
  rw [xorBits_ofFn] at h5
  have h6 := bloco_restauraXor ((xorBits (List.ofFn ac) (List.ofFn mp)).reverse) (vc = 1) (vp = 1)
    { v with achou := none, xored := true, bitT := bitDoUltimoPivo (simboloDeBit (ac i) == SimboloE.b1) (List.ofFn mp) } e sa []
    [] restENC ap₀ [] [] [] [] (List.replicate i.val SimboloE.tick) (((List.ofFn mp).map simboloDeBit).reverse)
    [] [] [] [] []
  simp only [List.append_nil, List.map_reverse, List.reverse_reverse, List.length_reverse,
    xorBits_length (List.ofFn ac) (List.ofFn mp) hlenmp, List.length_ofFn] at h6
  rw [xorBits_ofFn] at h6
  rw [simboloDeValor_zmod2] at h6
  have h7 := bloco_pulaPivo_xor (((List.ofFn mp).map simboloDeBit).reverse)
    (List.replicate i.val SimboloE.tick) (simboloDeValor (vp = 1))
    { v with achou := some (simboloDeValor (vc = 1)), xored := true, bitT := ((some (simboloDeValor (vp = 1))) == some SimboloE.v1) } none (by rfl) e sa []
    ((List.ofFn (xorPonto ac mp)).map simboloDeBit) [simboloDeValor ((vc + vp : ZMod 2) = 1)] restENC ap₀
    [] [] [] [] [] [] []
  simp only [List.length_replicate, List.length_reverse, List.length_map, List.length_ofFn] at h7
  have s8 : correrE aEscalonadora
      (aConfigE (some FaseE.proximoPivo)
        { v with achou := none, xored := true, bitT := ((some (simboloDeValor (vp = 1))) == some SimboloE.v1) } e sa []
        ((List.ofFn (xorPonto ac mp)).map simboloDeBit) [simboloDeValor ((vc + vp : ZMod 2) = 1)] restENC
        (SimboloE.sep :: ((List.replicate i.val SimboloE.tick) ++
          (((List.ofFn mp).map simboloDeBit).reverse ++ (simboloDeValor (vp = 1) :: ap₀)))) [] [] [] [] [] [] [] [] [] [] []) 1
      = some (aConfigE (some FaseE.lePivo)
        { v with achou := none, xored := true, bitT := ((some (simboloDeValor (vp = 1))) == some SimboloE.v1) } e sa []
        ((List.ofFn (xorPonto ac mp)).map simboloDeBit) [simboloDeValor ((vc + vp : ZMod 2) = 1)] restENC
        (SimboloE.sep :: ((List.replicate i.val SimboloE.tick) ++
          (((List.ofFn mp).map simboloDeBit).reverse ++ (simboloDeValor (vp = 1) :: ap₀)))) [] [] [] [] [] [] [] [] [] [] []) := by
    rw [correrE, passo_proximoPivo
      { v with achou := none, xored := true, bitT := ((some (simboloDeValor (vp = 1))) == some SimboloE.v1) } e sa []
      ((List.ofFn (xorPonto ac mp)).map simboloDeBit) [simboloDeValor ((vc + vp : ZMod 2) = 1)] restENC
      (SimboloE.sep :: ((List.replicate i.val SimboloE.tick) ++
        (((List.ofFn mp).map simboloDeBit).reverse ++ (simboloDeValor (vp = 1) :: ap₀)))) [] [] [] [] [] [] [] [] [] [] []]
    rfl
  exact correrE_comp aEscalonadora (1 + (n + (i.val + 1)))
    ((n + 1) + ((i.val + 1) + ((i.val + 1) + ((n + 1) + ((n + 1) + ((1 + (n + (n + (i.val + 1)))) + 1)))))) _ _ _ h1
    (correrE_comp aEscalonadora (n + 1)
      ((i.val + 1) + ((i.val + 1) + ((n + 1) + ((n + 1) + ((1 + (n + (n + (i.val + 1)))) + 1))))) _ _ _ h2
      (correrE_comp aEscalonadora (i.val + 1)
        ((i.val + 1) + ((n + 1) + ((n + 1) + ((1 + (n + (n + (i.val + 1)))) + 1)))) _ _ _ h3
        (correrE_comp aEscalonadora (i.val + 1)
          ((n + 1) + ((n + 1) + ((1 + (n + (n + (i.val + 1)))) + 1))) _ _ _ h4
          (correrE_comp aEscalonadora (n + 1) ((n + 1) + ((1 + (n + (n + (i.val + 1)))) + 1)) _ _ _ h5
            (correrE_comp aEscalonadora (n + 1) ((1 + (n + (n + (i.val + 1)))) + 1) _ _ _ h6
              (correrE_comp aEscalonadora (1 + (n + (n + (i.val + 1)))) 1 _ _ _ h7 s8))))))
/-- ★ A borda da remontagem: o pivô invertido com a cauda, na forma do bloco do ciclo. -/
theorem encodePivoInv_append {n : ℕ} (t : (Fin n → Bool) × ZMod 2 × Fin n) (ap₀ : List SimboloE) :
    encodePivoInv t ++ ap₀
      = SimboloE.sep :: ((List.replicate t.2.2.val SimboloE.tick) ++
        (((List.ofFn t.1).map simboloDeBit).reverse ++ (simboloDeValor (t.2.1 = 1) :: ap₀))) := by
  simp [encodePivoInv, List.append_assoc]

/-- [DEF] O estado ao fim do ciclo: o achou apagado, e o bitT/xored do último pivô processado (a
equação evoluindo pelo passo da redução). -/
def estadoDoCiclo {n : ℕ} (v : EstadoE) (ac : Fin n → Bool) :
    List ((Fin n → Bool) × ZMod 2 × Fin n) → EstadoE
  | [] => { v with achou := none }
  | (mp, vp, ip) :: R' =>
    estadoDoCiclo
      ⟨v.fase, none,
        cond (ac ip) ((some (simboloDeValor (vp = 1))) == some SimboloE.v1) (simboloDeBit (ac ip) == SimboloE.b1),
        (ac ip)⟩
      (cond (ac ip) (xorPonto ac mp) ac) R'

/-- ★★★ **O CICLO DOS PIVÔS**: o laço inteiro da redução — para cada pivô da lista, a leitura, o teste do
bit da posição, o xor (se aceso) e a remontagem — fechando no decidePivo, com a equação reduzida na
máscara e no valor (o `reduzirNova` do solver, passo a passo na fita) e os pivôs remontados no auxPivots
na codificação invertida. O coração da correção da escalonadora. -/
theorem ciclo_dos_pivots {n : ℕ} (R : List ((Fin n → Bool) × ZMod 2 × Fin n))
    (hpos : ∀ t ∈ R, bitPivo t.1 = some t.2.2)
    (ac : Fin n → Bool) (vc : ZMod 2)
    (v : EstadoE) (a₀ : Option SimboloE)
    (e sa ap₀ : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.lePivo) { v with achou := a₀ } e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)]
        (R.flatMap encodePivo) ap₀ [] [] [] [] [] [] [] [] [] [] [])
      (custoCiclo ac vc R + 1)
      = some (aConfigE (some FaseE.decidePivo) (estadoDoCiclo v ac R) e sa []
        ((List.ofFn (reduzirNova ac vc (R.map fun t => (t.1, t.2.1))).1).map simboloDeBit)
        [simboloDeValor ((reduzirNova ac vc (R.map fun t => (t.1, t.2.1))).2 = 1)]
        [] ((R.reverse).flatMap encodePivoInv ++ ap₀) [] [] [] [] [] [] [] [] [] [] []) := by
  induction R generalizing ac vc ap₀ v a₀ with
  | nil =>
    simp only [List.flatMap_nil, List.map_nil, List.reverse_nil, custoCiclo, reduzirNova]
    rw [correrE, passo_lePivo_vazio { v with achou := a₀ } e sa []
      ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] ap₀ [] [] [] [] [] [] [] [] [] [] []]
    rfl
  | cons t R' ih =>
    obtain ⟨mp, vp, ip⟩ := t
    have hpos' : ∀ t ∈ R', bitPivo t.1 = some t.2.2 :=
      fun t h => hpos t (List.mem_cons_of_mem (mp, vp, ip) h)
    have hp := hpos (mp, vp, ip) List.mem_cons_self
    cases hbit : ac ip with
    | false =>
      have h1 := bloco_ciclo_pivo_apagado mp vp ip ac vc hbit v a₀ e sa ap₀ (R'.flatMap encodePivo)
      rw [show custoCiclo ac vc ((mp, vp, ip) :: R') + 1
          = custoApagado n ip.val + (custoCiclo ac vc R' + 1) from by
        rw [custoCiclo, hbit]
        simp only [cond_false]
        omega]
      rw [List.flatMap_cons]
      rw [show encodePivo (mp, vp, ip) ++ R'.flatMap encodePivo
          = simboloDeValor (vp = 1) :: (((List.ofFn mp).map simboloDeBit) ++
            ((List.replicate ip.val SimboloE.tick) ++ (SimboloE.sep :: R'.flatMap encodePivo))) from by
        simp [encodePivo, pivNaPilha, codificaMascara_eq_map_ofFn, codificaPosicao]]
      rw [correrE_comp aEscalonadora (custoApagado n ip.val) (custoCiclo ac vc R' + 1) _ _ _ h1
        (ih hpos' ac vc { v with achou := none, xored := false, bitT := (simboloDeBit (ac ip) == SimboloE.b1) } none
          (SimboloE.sep :: ((List.replicate ip.val SimboloE.tick) ++
            (((List.ofFn mp).map simboloDeBit).reverse ++ (simboloDeValor (vp = 1) :: ap₀)))))]
      rw [List.reverse_cons, List.flatMap_append, List.flatMap_singleton, List.append_assoc]
      simp only [encodePivoInv_append]
      rw [List.map_cons]
      rw [TGLExt.OSolverGF2_Parte2.reduzirNova_cons]
      rw [passoReduzir_bit_apagado mp vp (ac, vc) ip hp hbit]
      rw [estadoDoCiclo, hbit]
      simp only [cond_false]
    | true =>
      have h1 := bloco_ciclo_pivo_aceso mp vp ip ac vc hbit v a₀ e sa ap₀ (R'.flatMap encodePivo)
      rw [show custoCiclo ac vc ((mp, vp, ip) :: R') + 1
          = custoAceso n ip.val + (custoCiclo (xorPonto ac mp) (vc + vp) R' + 1) from by
        rw [custoCiclo, hbit]
        simp only [cond_true]
        omega]
      rw [List.flatMap_cons]
      rw [show encodePivo (mp, vp, ip) ++ R'.flatMap encodePivo
          = simboloDeValor (vp = 1) :: (((List.ofFn mp).map simboloDeBit) ++
            ((List.replicate ip.val SimboloE.tick) ++ (SimboloE.sep :: R'.flatMap encodePivo))) from by
        simp [encodePivo, pivNaPilha, codificaMascara_eq_map_ofFn, codificaPosicao]]
      rw [correrE_comp aEscalonadora (custoAceso n ip.val) (custoCiclo (xorPonto ac mp) (vc + vp) R' + 1) _ _ _ h1
        (ih hpos' (xorPonto ac mp) (vc + vp)
          { v with achou := none, xored := true, bitT := ((some (simboloDeValor (vp = 1))) == some SimboloE.v1) } none
          (SimboloE.sep :: ((List.replicate ip.val SimboloE.tick) ++
            (((List.ofFn mp).map simboloDeBit).reverse ++ (simboloDeValor (vp = 1) :: ap₀)))))]
      rw [List.reverse_cons, List.flatMap_append, List.flatMap_singleton, List.append_assoc]
      simp only [encodePivoInv_append]
      rw [List.map_cons]
      rw [TGLExt.OSolverGF2_Parte2.reduzirNova_cons]
      rw [passoReduzir_bit_aceso mp vp (ac, vc) ip hp hbit]
      rw [estadoDoCiclo, hbit]
      simp only [cond_true]


/-- ★★ O SUB-LAÇO DA RESTAURAÇÃO DA INSERÇÃO (A MÁSCARA): a máscara reduzida desce ao maskRed — em `|w|`
passos, ficando na fase. -/
theorem laco_restauraInsere_mask (w : List Bool) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr av pi ap c q pq q2 tb pm pv apm mr am2 vr rest : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.restauraInsere) { v with achou := a₀ } e sa tr ((w.map simboloDeBit) ++ rest) av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      (w.length)
      = some (aConfigE (some FaseE.restauraInsere) { v with achou := achouApos (w.map simboloDeBit) a₀ } e sa tr rest av pi ap c q pq q2 tb pm pv apm
          ((w.map simboloDeBit).reverse ++ mr) am2 vr) := by
  induction w generalizing a₀ mr with
  | nil =>
    simp only [List.map_nil, List.nil_append, List.reverse_nil, List.length_nil]
    rfl
  | cons b w' ih =>
    rw [List.map_cons, List.cons_append, List.length_cons, correrE,
      passo_restauraInsere_mask { v with achou := a₀ } e sa tr ((w'.map simboloDeBit) ++ rest) av pi ap c q pq q2 tb pm pv apm mr am2 vr (simboloDeBit b)]
    rw [show (simboloDeBit b :: (w'.map simboloDeBit)).reverse ++ mr
        = (w'.map simboloDeBit).reverse ++ (simboloDeBit b :: mr) from by
      rw [List.reverse_cons, List.append_assoc]; rfl]
    rw [achouApos_cons]
    exact ih (some (simboloDeBit b)) (simboloDeBit b :: mr)

/-- ★★ O SUB-LAÇO DA RESTAURAÇÃO DA INSERÇÃO (A POSIÇÃO): a conta desce ao posQ em ticks — em `u` passos,
ficando na fase. -/
theorem laco_restauraInsere_conta (u : ℕ) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr av pi ap pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.restauraInsere) { v with achou := a₀ } e sa tr [] av pi ap (List.replicate u SimboloE.tick) [] pq q2 tb pm pv apm mr am2 vr)
      (u)
      = some (aConfigE (some FaseE.restauraInsere) { v with achou := achouApos (List.replicate u SimboloE.tick) a₀ } e sa tr [] av pi ap []
        [] (List.replicate u SimboloE.tick ++ pq) q2 tb pm pv apm mr am2 vr) := by
  induction u generalizing a₀ pq with
  | zero =>
    simp only [List.replicate_zero, List.nil_append, achouApos]
    rfl
  | succ u' ih =>
    rw [List.replicate_succ, correrE,
      passo_restauraInsere_conta { v with achou := a₀ } e sa tr av pi ap (List.replicate u' SimboloE.tick) [] pq q2 tb pm pv apm mr am2 vr SimboloE.tick]
    rw [show achouApos (SimboloE.tick :: List.replicate u' SimboloE.tick) a₀
        = achouApos (List.replicate u' SimboloE.tick) (some SimboloE.tick) from achouApos_cons _ _ _]
    have hih := ih (some SimboloE.tick) (SimboloE.tick :: pq)
    rw [← tick_cons_replicate_append u' pq] at hih
    exact hih

/-- ★★ **O BLOCO DA RESTAURAÇÃO DA INSERÇÃO**: a máscara ao maskRed, a posição ao posQ, o valor ao valRed
— e à restauração da máscara pela viagem de ida. -/
theorem bloco_restauraInsere (w : List Bool) (u : ℕ) (x : Bool)
    (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.restauraInsere) { v with achou := a₀ } e sa tr ((w.map simboloDeBit) ++ []) [simboloDeValor x] pi ap
        (List.replicate u SimboloE.tick) [] [] q2 tb pm pv apm mr am2 vr)
      (w.length + (u + 1))
      = some (aConfigE (some FaseE.restauraAuxM) { v with achou := some (simboloDeValor x) } e sa tr [] [] pi ap [] []
        (List.replicate u SimboloE.tick) q2 tb pm pv apm ((w.map simboloDeBit).reverse ++ mr) am2 (simboloDeValor x :: vr)) := by
  have h1 := laco_restauraInsere_mask w v a₀ e sa tr [simboloDeValor x] pi ap (List.replicate u SimboloE.tick) [] [] q2 tb pm pv apm mr am2 vr []
  have h2 := laco_restauraInsere_conta u v (achouApos (w.map simboloDeBit) a₀) e sa tr
    [simboloDeValor x] pi ap [] q2 tb pm pv apm ((w.map simboloDeBit).reverse ++ mr) am2 vr
  simp only [List.append_nil] at h2
  have h3 : correrE aEscalonadora
      (aConfigE (some FaseE.restauraInsere)
        { v with achou := achouApos (List.replicate u SimboloE.tick) (achouApos (w.map simboloDeBit) a₀) } e sa tr []
        (simboloDeValor x :: []) pi ap [] [] (List.replicate u SimboloE.tick) q2 tb pm pv apm
        ((w.map simboloDeBit).reverse ++ mr) am2 vr) 1
      = some (aConfigE (some FaseE.restauraAuxM) { v with achou := some (simboloDeValor x) } e sa tr [] [] pi ap [] []
        (List.replicate u SimboloE.tick) q2 tb pm pv apm ((w.map simboloDeBit).reverse ++ mr) am2
        (simboloDeValor x :: vr)) := by
    rw [correrE, passo_restauraInsere_valor
      { v with achou := achouApos (List.replicate u SimboloE.tick) (achouApos (w.map simboloDeBit) a₀) } e sa tr
      [] pi ap [] (List.replicate u SimboloE.tick) q2 tb pm pv apm
      ((w.map simboloDeBit).reverse ++ mr) am2 vr
      (simboloDeValor x)]
    rfl
  exact correrE_comp aEscalonadora w.length (u + 1) _ _ _ h1
    (correrE_comp aEscalonadora u 1 _ _ _ h2 h3)

/-- ★★ **O BLOCO DA RESTAURAÇÃO DA MÁSCARA (IDA)**: o maskRed desce ao auxMask com a cópia no auxM2 — em
`|w| + 1` passos. -/
theorem bloco_restauraAuxM (w : List Bool)
    (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr am av pi ap c q pq q2 tb pm pv apm am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.restauraAuxM) { v with achou := a₀ } e sa tr am av pi ap c q pq q2 tb pm pv apm (w.map simboloDeBit) am2 vr)
      (w.length + 1)
      = some (aConfigE (some FaseE.restauraAuxM2) { v with achou := none } e sa tr ((w.map simboloDeBit).reverse ++ am) av pi ap c q pq q2 tb pm pv apm []
          ((w.map simboloDeBit).reverse ++ am2) vr) := by
  induction w generalizing a₀ am am2 with
  | nil =>
    simp only [List.map_nil, List.reverse_nil, List.length_nil, Nat.zero_add, List.nil_append]
    rw [correrE, passo_restauraAuxM_vazio { v with achou := a₀ } e sa tr am av pi ap c q pq q2 tb pm pv apm am2 vr]
    rfl
  | cons b w' ih =>
    rw [List.map_cons, List.length_cons, correrE,
      passo_restauraAuxM { v with achou := a₀ } e sa tr am av pi ap c q pq q2 tb pm pv apm (w'.map simboloDeBit) am2 vr (simboloDeBit b)]
    rw [show (simboloDeBit b :: (w'.map simboloDeBit)).reverse ++ am
        = (w'.map simboloDeBit).reverse ++ (simboloDeBit b :: am) from by
      rw [List.reverse_cons, List.append_assoc]; rfl]
    rw [show (simboloDeBit b :: (w'.map simboloDeBit)).reverse ++ am2
        = (w'.map simboloDeBit).reverse ++ (simboloDeBit b :: am2) from by
      rw [List.reverse_cons, List.append_assoc]; rfl]
    exact ih (some (simboloDeBit b)) (simboloDeBit b :: am) (simboloDeBit b :: am2)

/-- ★★ **O BLOCO DA RESTAURAÇÃO DA MÁSCARA (VOLTA)**: a cópia no auxM2 sobe ao maskRed na ordem original
— em `|w| + 1` passos, à leitura da transformação. -/
theorem bloco_restauraAuxM2 (w : List Bool)
    (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr am av pi ap c q pq q2 tb pm pv apm mr vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.restauraAuxM2) { v with achou := a₀ } e sa tr am av pi ap c q pq q2 tb pm pv apm mr (w.map simboloDeBit) vr)
      (w.length + 1)
      = some (aConfigE (some FaseE.leTransforma) { v with achou := none } e sa tr am av pi ap c q pq q2 tb pm pv apm
          ((w.map simboloDeBit).reverse ++ mr) [] vr) := by
  induction w generalizing a₀ mr with
  | nil =>
    simp only [List.map_nil, List.reverse_nil, List.length_nil, Nat.zero_add, List.nil_append]
    rw [correrE, passo_restauraAuxM2_vazio { v with achou := a₀ } e sa tr am av pi ap c q pq q2 tb pm pv apm mr vr]
    rfl
  | cons b w' ih =>
    rw [List.map_cons, List.length_cons, correrE,
      passo_restauraAuxM2 { v with achou := a₀ } e sa tr am av pi ap c q pq q2 tb pm pv apm mr (w'.map simboloDeBit) vr (simboloDeBit b)]
    rw [show (simboloDeBit b :: (w'.map simboloDeBit)).reverse ++ mr
        = (w'.map simboloDeBit).reverse ++ (simboloDeBit b :: mr) from by
      rw [List.reverse_cons, List.append_assoc]; rfl]
    exact ih (some (simboloDeBit b)) (simboloDeBit b :: mr)


end TGLExt.ACorrecaoDaEscalonadora

#print axioms TGLExt.ACorrecaoDaEscalonadora.passo_leEquacao_b0


namespace TGLExt.ACorrecaoDaEscalonadora

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2 TGLExt.ATensaoMinima Turing.TM2.Stmt Turing
open TGLExt.OSolverGF2 TGLExt.AVerificadoraTM2 TGLExt.AMorteEARessurreicao TGLExt.AMaquinaDoEscalonado

/-- ★★ **O BLOCO DO REFILL DE Q (IDA)**: a posição em `posQ` é copiada para `auxQ` e `auxQ2`;
ao esvaziar, a máquina inicia a viagem de volta. -/
theorem bloco_refillQ (u : ℕ) (v : EstadoE)
    (e sa tr am av pi ap c q q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.refillQ) v e sa tr am av pi ap c q (List.replicate u SimboloE.tick) q2 tb pm pv apm mr am2 vr)
      (u + 1)
      = some (aConfigE (some FaseE.refillQ2) { v with achou := none } e sa tr am av pi ap c
          (List.replicate u SimboloE.tick ++ q) [] (List.replicate u SimboloE.tick ++ q2) tb pm pv apm mr am2 vr) := by
  induction u generalizing v q q2 with
  | zero =>
    simp only [List.replicate_zero, Nat.zero_add, List.nil_append]
    rw [correrE, passo_refillQ_vazio v e sa tr am av pi ap c q q2 tb pm pv apm mr am2 vr]
    rfl
  | succ u' ih =>
    rw [List.replicate_succ, correrE,
      passo_refillQ v e sa tr am av pi ap c q (List.replicate u' SimboloE.tick) q2 tb pm pv apm mr am2 vr SimboloE.tick]
    have hih := ih { v with achou := some SimboloE.tick } (SimboloE.tick :: q) (SimboloE.tick :: q2)
    rw [← tick_cons_replicate_append u' q, ← tick_cons_replicate_append u' q2] at hih
    exact hih

/-- ★★ **O BLOCO DO REFILL DE Q (VOLTA)**: `auxQ2` restaura `posQ`, preservando a cauda `pq`,
e a máquina passa ao teste do bit da transformação. -/
theorem bloco_refillQ2 (u : ℕ) (v : EstadoE)
    (e sa tr am av pi ap c q pq tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.refillQ2) v e sa tr am av pi ap c q pq (List.replicate u SimboloE.tick) tb pm pv apm mr am2 vr)
      (u + 1)
      = some (aConfigE (some FaseE.testaBitTransforma) { v with achou := none } e sa tr am av pi ap c q
          (List.replicate u SimboloE.tick ++ pq) [] tb pm pv apm mr am2 vr) := by
  induction u generalizing v pq with
  | zero =>
    simp only [List.replicate_zero, Nat.zero_add, List.nil_append]
    rw [correrE, passo_refillQ2_vazio v e sa tr am av pi ap c q pq tb pm pv apm mr am2 vr]
    rfl
  | succ u' ih =>
    rw [List.replicate_succ, correrE,
      passo_refillQ2 v e sa tr am av pi ap c q pq (List.replicate u' SimboloE.tick) tb pm pv apm mr am2 vr SimboloE.tick]
    have hih := ih { v with achou := some SimboloE.tick } (SimboloE.tick :: pq)
    rw [← tick_cons_replicate_append u' pq] at hih
    exact hih

/-- ★★ **O BLOCO DO TESTE DO BIT DA TRANSFORMAÇÃO**: a cópia da posição consome a máscara do pivô
antigo ao trabalho; no fim, o bit da posição é lido em `bitT`. -/
theorem bloco_testaBitTransforma (w : List Bool) (b₀ : Bool) (rest' : List SimboloE)
    (v : EstadoE) (e sa tr am av pi ap c pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.testaBitTransforma) v e sa tr am av pi ap c
        (List.replicate w.length SimboloE.tick) pq q2 tb ((w.map simboloDeBit) ++ (simboloDeBit b₀ :: rest')) pv apm mr am2 vr)
      (w.length + 1)
      = some (aConfigE (some FaseE.restauraTesta2)
          { v with achou := some (simboloDeBit b₀), bitT := (simboloDeBit b₀ == SimboloE.b1) } e sa
          ((w.map simboloDeBit).reverse ++ tr) am av pi ap c [] pq q2 tb (simboloDeBit b₀ :: rest') pv apm mr am2 vr) := by
  induction w generalizing v tr with
  | nil =>
    simp only [List.map_nil, List.nil_append, List.reverse_nil, List.length_nil, Nat.zero_add,
      List.replicate_zero]
    rw [correrE, passo_testaBitTransforma_fim v e sa tr am av pi ap c pq q2 tb rest' pv apm mr am2 vr
      (simboloDeBit b₀)]
    rfl
  | cons b w' ih =>
    rw [List.map_cons, List.cons_append, List.length_cons, List.replicate_succ, correrE,
      passo_testaBitTransforma_tick v e sa tr am av pi ap c (List.replicate w'.length SimboloE.tick) pq q2 tb
        ((w'.map simboloDeBit) ++ (simboloDeBit b₀ :: rest')) pv apm mr am2 vr SimboloE.tick (simboloDeBit b)]
    rw [show (simboloDeBit b :: (w'.map simboloDeBit)).reverse ++ tr
        = (w'.map simboloDeBit).reverse ++ (simboloDeBit b :: tr) from by
      rw [List.reverse_cons, List.append_assoc]; rfl]
    exact ih { v with achou := some (simboloDeBit b) } (simboloDeBit b :: tr)

/-- ★★ **O BLOCO DA RESTAURAÇÃO DO TESTE 2, COM O BIT ACESO**: o trabalho restaura a máscara do
pivô antigo e a máquina entra no xor da transformação. -/
theorem bloco_restauraTesta2_aceso (w : List Bool) (v : EstadoE) (h : v.bitT = true)
    (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.restauraTesta2) v e sa (w.map simboloDeBit) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      (w.length + 1)
      = some (aConfigE (some FaseE.xorTransforma) { v with achou := none } e sa [] am av pi ap c q pq q2 tb ((w.map simboloDeBit).reverse ++ pm) pv apm mr am2 vr) := by
  induction w generalizing v pm with
  | nil =>
    simp only [List.map_nil, List.reverse_nil, List.length_nil, Nat.zero_add, List.nil_append]
    rw [correrE, passo_restauraTesta2_fim_aceso v e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr h]
    rfl
  | cons b w' ih =>
    rw [List.map_cons, List.length_cons, correrE,
      passo_restauraTesta2 v e sa (w'.map simboloDeBit) am av pi ap c q pq q2 tb pm pv apm mr am2 vr
        (simboloDeBit b)]
    rw [show (simboloDeBit b :: (w'.map simboloDeBit)).reverse ++ pm
        = (w'.map simboloDeBit).reverse ++ (simboloDeBit b :: pm) from by
      rw [List.reverse_cons, List.append_assoc]; rfl]
    exact ih { v with achou := some (simboloDeBit b) } h (simboloDeBit b :: pm)

/-- ★★ **O BLOCO DA RESTAURAÇÃO DO TESTE 2, COM O BIT APAGADO**: sem xor, a máscara restaurada
segue diretamente à remontagem da transformação. -/
theorem bloco_restauraTesta2_apagado (w : List Bool) (v : EstadoE) (h : v.bitT = false)
    (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.restauraTesta2) v e sa (w.map simboloDeBit) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      (w.length + 1)
      = some (aConfigE (some FaseE.pulaTransforma) { v with achou := none } e sa [] am av pi ap c q pq q2 tb ((w.map simboloDeBit).reverse ++ pm) pv apm mr am2 vr) := by
  induction w generalizing v pm with
  | nil =>
    simp only [List.map_nil, List.reverse_nil, List.length_nil, Nat.zero_add, List.nil_append]
    rw [correrE, passo_restauraTesta2_fim_apagado v e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr h]
    rfl
  | cons b w' ih =>
    rw [List.map_cons, List.length_cons, correrE,
      passo_restauraTesta2 v e sa (w'.map simboloDeBit) am av pi ap c q pq q2 tb pm pv apm mr am2 vr
        (simboloDeBit b)]
    rw [show (simboloDeBit b :: (w'.map simboloDeBit)).reverse ++ pm
        = (w'.map simboloDeBit).reverse ++ (simboloDeBit b :: pm) from by
      rw [List.reverse_cons, List.append_assoc]; rfl]
    exact ih { v with achou := some (simboloDeBit b) } h (simboloDeBit b :: pm)

end TGLExt.ACorrecaoDaEscalonadora

#print axioms TGLExt.ACorrecaoDaEscalonadora.bloco_refillQ
#print axioms TGLExt.ACorrecaoDaEscalonadora.bloco_refillQ2
#print axioms TGLExt.ACorrecaoDaEscalonadora.bloco_testaBitTransforma
#print axioms TGLExt.ACorrecaoDaEscalonadora.bloco_restauraTesta2_aceso
#print axioms TGLExt.ACorrecaoDaEscalonadora.bloco_restauraTesta2_apagado


namespace TGLExt.ACorrecaoDaEscalonadora

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2 TGLExt.ATensaoMinima Turing.TM2.Stmt Turing
open TGLExt.OSolverGF2 TGLExt.AVerificadoraTM2 TGLExt.AMorteEARessurreicao TGLExt.AMaquinaDoEscalonado

/-- ★★ **O BLOCO DO XOR DA TRANSFORMAÇÃO**: o pivô antigo e a máscara reduzida são xorados ao
trabalho, sem consumir a cópia em `maskRed`. -/
theorem bloco_xorTransforma (w p : List Bool) (hlen : p.length = w.length)
    (v : EstadoE) (e sa tr av pi ap c q pq q2 tb pm pv mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.xorTransforma) v e sa tr (w.map simboloDeBit) av pi ap c q pq q2 tb
        (p.map simboloDeBit) pv [] mr am2 vr)
      (w.length + 1)
      = some (aConfigE (some FaseE.restauraXor2)
          { v with achou := none, bitT := bitDoUltimoPivo v.bitT w } e sa
          (((xorBits p w).map simboloDeBit).reverse ++ tr) [] av pi ap c q pq q2 tb [] pv [] mr am2 vr) := by
  induction w generalizing v tr p with
  | nil =>
    have hp : p = [] := by
      cases p with
      | nil => rfl
      | cons b p' => simp at hlen
    subst hp
    simp only [List.map_nil, List.reverse_nil, List.length_nil, Nat.zero_add, List.nil_append, xorBits,
      bitDoUltimoPivo]
    rw [correrE, passo_xorTransforma_fim v e sa tr [] av pi ap c q pq q2 tb pv [] mr am2 vr]
    rfl
  | cons a w' ih =>
    cases p with
    | nil =>
      simp only [List.length_nil, List.length_cons] at hlen
      omega
    | cons b p' =>
      have hlen' : p'.length = w'.length := by
        simp only [List.length_cons] at hlen
        omega
      rw [List.map_cons, List.map_cons, List.length_cons, correrE,
        passo_xorTransforma_par v e sa tr (w'.map simboloDeBit) av pi ap c q pq q2 tb
          (p'.map simboloDeBit) pv [] mr am2 vr b a]
      rw [show xorBits (b :: p') (a :: w') = (b != a) :: xorBits p' w' from rfl]
      rw [List.map_cons]
      rw [show (simboloDeBit (b != a) :: ((xorBits p' w').map simboloDeBit)).reverse ++ tr
          = ((xorBits p' w').map simboloDeBit).reverse ++ (simboloDeBit (b != a) :: tr) from by
        rw [List.reverse_cons, List.append_assoc]; rfl]
      exact ih p' hlen'
        { v with achou := some (simboloDeBit b), bitT := (simboloDeBit a == SimboloE.b1) }
        (simboloDeBit (b != a) :: tr)

/-- ★★ **O BLOCO DA RESTAURAÇÃO DO XOR 2**: o xor volta a `pivM`; o valor do pivô antigo
xora o valor reduzido, e a máquina passa à recarga da máscara. -/
theorem bloco_restauraXor2 (w : List Bool) (x y : Bool)
    (v : EstadoE) (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.restauraXor2) v e sa (w.map simboloDeBit) am av pi ap c q pq q2 tb pm
        (simboloDeValor y :: pv) apm mr am2 (simboloDeValor x :: vr))
      (w.length + 1)
      = some (aConfigE (some FaseE.refillAuxM)
          ⟨v.fase, some (simboloDeValor y),
            ((some (simboloDeValor x)) == some SimboloE.v1), v.xored⟩ e sa [] am av pi ap c q pq q2 tb
          ((w.map simboloDeBit).reverse ++ pm) (simboloDeValor (y != x) :: pv) apm mr am2
          (simboloDeValor x :: vr)) := by
  induction w generalizing v pm with
  | nil =>
    simp only [List.map_nil, List.reverse_nil, List.length_nil, Nat.zero_add, List.nil_append]
    rw [correrE, passo_restauraXor2_valor v e sa [] am av pi ap c q pq q2 tb pm
      pv apm mr am2 vr y x]
    simp only [List.head?_cons]
    rw [valor_xor_normal]
    rfl
  | cons b w' ih =>
    rw [List.map_cons, List.length_cons, correrE,
      passo_restauraXor2 v e sa (w'.map simboloDeBit) am av pi ap c q pq q2 tb pm
        (simboloDeValor y :: pv) apm mr am2 (simboloDeValor x :: vr) (simboloDeBit b)]
    rw [show (simboloDeBit b :: (w'.map simboloDeBit)).reverse ++ pm
        = (w'.map simboloDeBit).reverse ++ (simboloDeBit b :: pm) from by
      rw [List.reverse_cons, List.append_assoc]; rfl]
    exact ih { v with achou := some (simboloDeBit b) } (simboloDeBit b :: pm)

/-- ★★ **O BLOCO DA RECARGA DA MÁSCARA (IDA)**: `maskRed` restaura `auxMask` com a cópia em
`auxM2`; esgotada a lista, começa a viagem de volta. -/
theorem bloco_refillAuxM (w : List Bool)
    (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.refillAuxM) v e sa tr am av pi ap c q pq q2 tb pm pv apm
        (w.map simboloDeBit) am2 vr)
      (w.length + 1)
      = some (aConfigE (some FaseE.refillAuxM2) { v with achou := none } e sa tr
          ((w.map simboloDeBit).reverse ++ am) av pi ap c q pq q2 tb pm pv apm []
          ((w.map simboloDeBit).reverse ++ am2) vr) := by
  induction w generalizing v am am2 with
  | nil =>
    simp only [List.map_nil, List.reverse_nil, List.length_nil, Nat.zero_add, List.nil_append]
    rw [correrE, passo_refillAuxM_vazio v e sa tr am av pi ap c q pq q2 tb pm pv apm am2 vr]
    rfl
  | cons b w' ih =>
    rw [List.map_cons, List.length_cons, correrE,
      passo_refillAuxM v e sa tr am av pi ap c q pq q2 tb pm pv apm (w'.map simboloDeBit) am2 vr
        (simboloDeBit b)]
    rw [show (simboloDeBit b :: (w'.map simboloDeBit)).reverse ++ am
        = (w'.map simboloDeBit).reverse ++ (simboloDeBit b :: am) from by
      rw [List.reverse_cons, List.append_assoc]; rfl]
    rw [show (simboloDeBit b :: (w'.map simboloDeBit)).reverse ++ am2
        = (w'.map simboloDeBit).reverse ++ (simboloDeBit b :: am2) from by
      rw [List.reverse_cons, List.append_assoc]; rfl]
    exact ih { v with achou := some (simboloDeBit b) } (simboloDeBit b :: am) (simboloDeBit b :: am2)

/-- ★★ **O BLOCO DA RECARGA DA MÁSCARA (VOLTA)**: `auxM2` restaura `maskRed` na ordem original
e a máquina segue à remontagem da transformação. -/
theorem bloco_refillAuxM2 (w : List Bool)
    (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.refillAuxM2) v e sa tr am av pi ap c q pq q2 tb pm pv apm mr
        (w.map simboloDeBit) vr)
      (w.length + 1)
      = some (aConfigE (some FaseE.pulaTransforma) { v with achou := none } e sa tr am av pi ap c q pq q2 tb pm pv apm
          ((w.map simboloDeBit).reverse ++ mr) [] vr) := by
  induction w generalizing v mr with
  | nil =>
    simp only [List.map_nil, List.reverse_nil, List.length_nil, Nat.zero_add, List.nil_append]
    rw [correrE, passo_refillAuxM2_vazio v e sa tr am av pi ap c q pq q2 tb pm pv apm mr vr]
    rfl
  | cons b w' ih =>
    rw [List.map_cons, List.length_cons, correrE,
      passo_refillAuxM2 v e sa tr am av pi ap c q pq q2 tb pm pv apm mr (w'.map simboloDeBit) vr
        (simboloDeBit b)]
    rw [show (simboloDeBit b :: (w'.map simboloDeBit)).reverse ++ mr
        = (w'.map simboloDeBit).reverse ++ (simboloDeBit b :: mr) from by
      rw [List.reverse_cons, List.append_assoc]; rfl]
    exact ih { v with achou := some (simboloDeBit b) } (simboloDeBit b :: mr)

end TGLExt.ACorrecaoDaEscalonadora

#print axioms TGLExt.ACorrecaoDaEscalonadora.bloco_xorTransforma
#print axioms TGLExt.ACorrecaoDaEscalonadora.bloco_restauraXor2
#print axioms TGLExt.ACorrecaoDaEscalonadora.bloco_refillAuxM
#print axioms TGLExt.ACorrecaoDaEscalonadora.bloco_refillAuxM2


namespace TGLExt.ACorrecaoDaEscalonadora

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2 TGLExt.ATensaoMinima Turing.TM2.Stmt Turing
open TGLExt.OSolverGF2 TGLExt.AVerificadoraTM2 TGLExt.AMorteEARessurreicao TGLExt.AMaquinaDoEscalonado

/-- ★★ O SUB-LAÇO DOS TICKS RESTANTES DA REMONTAGEM: toda a posição sobe aos pivôs antes da
máscara, ficando na fase. -/
theorem laco_pulaTransformaMask_ticks (u : ℕ) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr am av pi ap c q pq q2 pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.pulaTransformaMask) { v with achou := a₀ } e sa tr am av pi ap c q pq q2
        (List.replicate u SimboloE.tick) pm pv apm mr am2 vr)
      (u)
      = some (aConfigE (some FaseE.pulaTransformaMask)
          { v with achou := achouApos (List.replicate u SimboloE.tick) a₀ } e sa tr am av
          (List.replicate u SimboloE.tick ++ pi) ap c q pq q2 [] pm pv apm mr am2 vr) := by
  induction u generalizing a₀ pi with
  | zero =>
    simp only [List.replicate_zero, List.nil_append, achouApos]
    rfl
  | succ u' ih =>
    rw [List.replicate_succ, correrE,
      passo_pulaTransformaMask_tick { v with achou := a₀ } e sa tr am av pi ap c q pq q2
        (List.replicate u' SimboloE.tick) pm pv apm mr am2 vr SimboloE.tick]
    rw [achouApos_cons]
    have hih := ih (some SimboloE.tick) (SimboloE.tick :: pi)
    rw [← tick_cons_replicate_append u' pi] at hih
    exact hih

/-- ★★ **O BLOCO DA MÁSCARA DA REMONTAGEM**: esgotados os ticks, a máscara do pivô antigo desce
ao trabalho e a máquina passa ao valor. -/
theorem bloco_pulaTransformaMask (w : List Bool) (v : EstadoE)
    (e sa tr am av pi ap c q pq q2 pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.pulaTransformaMask) v e sa tr am av pi ap c q pq q2 []
        (w.map simboloDeBit) pv apm mr am2 vr)
      (w.length + 1)
      = some (aConfigE (some FaseE.pulaTransformaValor) { v with achou := none } e sa
          ((w.map simboloDeBit).reverse ++ tr) am av pi ap c q pq q2 [] [] pv apm mr am2 vr) := by
  induction w generalizing v tr with
  | nil =>
    simp only [List.map_nil, List.reverse_nil, List.length_nil, Nat.zero_add, List.nil_append]
    rw [correrE, passo_pulaTransformaMask_vazio v e sa tr am av pi ap c q pq q2 pv apm mr am2 vr]
    rfl
  | cons b w' ih =>
    rw [List.map_cons, List.length_cons, correrE,
      passo_pulaTransformaMask v e sa tr am av pi ap c q pq q2 (w'.map simboloDeBit) pv apm mr am2 vr
        (simboloDeBit b)]
    rw [show (simboloDeBit b :: (w'.map simboloDeBit)).reverse ++ tr
        = (w'.map simboloDeBit).reverse ++ (simboloDeBit b :: tr) from by
      rw [List.reverse_cons, List.append_assoc]; rfl]
    exact ih { v with achou := some (simboloDeBit b) } (simboloDeBit b :: tr)

/-- ★★ O SUB-LAÇO DO VALOR DA REMONTAGEM (O TRABALHO): a máscara sobe aos pivôs na ordem inversa,
ficando na fase de valor. -/
theorem laco_pulaTransformaValor_trab (w : List Bool) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.pulaTransformaValor) { v with achou := a₀ } e sa (w.map simboloDeBit) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      (w.length)
      = some (aConfigE (some FaseE.pulaTransformaValor)
          { v with achou := achouApos (w.map simboloDeBit) a₀ } e sa [] am av
          ((w.map simboloDeBit).reverse ++ pi) ap c q pq q2 tb pm pv apm mr am2 vr) := by
  induction w generalizing a₀ pi with
  | nil =>
    simp only [List.map_nil, List.reverse_nil, List.length_nil, List.nil_append, achouApos]
    rfl
  | cons b w' ih =>
    rw [List.map_cons, List.length_cons, correrE,
      passo_pulaTransformaValor_trab { v with achou := a₀ } e sa (w'.map simboloDeBit) am av pi ap c q pq q2 tb pm pv apm mr am2 vr
        (simboloDeBit b)]
    rw [show (simboloDeBit b :: (w'.map simboloDeBit)).reverse ++ pi
        = (w'.map simboloDeBit).reverse ++ (simboloDeBit b :: pi) from by
      rw [List.reverse_cons, List.append_assoc]; rfl]
    rw [achouApos_cons]
    exact ih (some (simboloDeBit b)) (simboloDeBit b :: pi)

/-- ★★ **O BLOCO DO VALOR DA REMONTAGEM**: depois da máscara, o valor sobe aos pivôs e a máquina
fecha o pivô antigo na fase `proximoTransforma`. -/
theorem bloco_pulaTransformaValor (w : List Bool) (y : Bool) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa am av pi ap c q pq q2 tb pm apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.pulaTransformaValor) { v with achou := a₀ } e sa (w.map simboloDeBit) am av pi ap c q pq q2 tb pm
        [simboloDeValor y] apm mr am2 vr)
      (w.length + 2)
      = some (aConfigE (some FaseE.proximoTransforma) { v with achou := none } e sa [] am av
          (simboloDeValor y :: ((w.map simboloDeBit).reverse ++ pi)) ap c q pq q2 tb pm [] apm mr am2 vr) := by
  have h1 := laco_pulaTransformaValor_trab w v a₀ e sa am av pi ap c q pq q2 tb pm
    [simboloDeValor y] apm mr am2 vr
  have h2 : correrE aEscalonadora
      (aConfigE (some FaseE.pulaTransformaValor)
        { v with achou := achouApos (w.map simboloDeBit) a₀ } e sa [] am av
        ((w.map simboloDeBit).reverse ++ pi) ap c q pq q2 tb pm [simboloDeValor y] apm mr am2 vr) 1
      = some (aConfigE (some FaseE.pulaTransformaValor)
        { v with achou := some (simboloDeValor y) } e sa [] am av
        (simboloDeValor y :: ((w.map simboloDeBit).reverse ++ pi)) ap c q pq q2 tb pm [] apm mr am2 vr) := by
    rw [correrE, passo_pulaTransformaValor_pivV
      { v with achou := achouApos (w.map simboloDeBit) a₀ } e sa am av
      ((w.map simboloDeBit).reverse ++ pi) ap c q pq q2 tb pm [] apm mr am2 vr (simboloDeValor y)]
    rfl
  have h3 : correrE aEscalonadora
      (aConfigE (some FaseE.pulaTransformaValor)
        { v with achou := some (simboloDeValor y) } e sa [] am av
        (simboloDeValor y :: ((w.map simboloDeBit).reverse ++ pi)) ap c q pq q2 tb pm [] apm mr am2 vr) 1
      = some (aConfigE (some FaseE.proximoTransforma) { v with achou := none } e sa [] am av
        (simboloDeValor y :: ((w.map simboloDeBit).reverse ++ pi)) ap c q pq q2 tb pm [] apm mr am2 vr) := by
    rw [correrE, passo_pulaTransformaValor_vazio
      { v with achou := some (simboloDeValor y) } e sa am av
      (simboloDeValor y :: ((w.map simboloDeBit).reverse ++ pi)) ap c q pq q2 tb pm apm mr am2 vr]
    rfl
  exact correrE_comp aEscalonadora w.length 2 _ _ _ h1
    (correrE_comp aEscalonadora 1 1 _ _ _ h2 h3)

end TGLExt.ACorrecaoDaEscalonadora

#print axioms TGLExt.ACorrecaoDaEscalonadora.laco_pulaTransformaMask_ticks
#print axioms TGLExt.ACorrecaoDaEscalonadora.bloco_pulaTransformaMask
#print axioms TGLExt.ACorrecaoDaEscalonadora.laco_pulaTransformaValor_trab
#print axioms TGLExt.ACorrecaoDaEscalonadora.bloco_pulaTransformaValor


namespace TGLExt.ACorrecaoDaEscalonadora

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2 TGLExt.ATensaoMinima Turing.TM2.Stmt Turing
open TGLExt.OSolverGF2 TGLExt.AVerificadoraTM2 TGLExt.AMorteEARessurreicao TGLExt.AMaquinaDoEscalonado

/-- ★★★ **O BLOCO INTEIRO DA REMONTAGEM DA TRANSFORMAÇÃO**: separador, TODA a posição, máscara e
valor. A forma final é o layout direto do pivô antigo, e a fase final é `proximoTransforma`. -/
theorem bloco_pulaTransforma (w : List Bool) (u : ℕ) (y : Bool) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa am av pi ap c q pq q2 apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.pulaTransforma) { v with achou := a₀ } e sa [] am av pi ap c q pq q2
        (List.replicate u SimboloE.tick) (w.map simboloDeBit) [simboloDeValor y] apm mr am2 vr)
      (1 + ((u - 1) + ((w.length + 1) + (w.length + 2))))
      = some (aConfigE (some FaseE.proximoTransforma) { v with achou := none } e sa [] am av
          (simboloDeValor y :: ((w.map simboloDeBit) ++
            (List.replicate u SimboloE.tick ++ (SimboloE.sep :: pi)))) ap c q pq q2 [] [] [] apm mr am2 vr) := by
  cases u with
  | zero =>
    have h1 : correrE aEscalonadora
        (aConfigE (some FaseE.pulaTransforma) { v with achou := a₀ } e sa [] am av pi ap c q pq q2 []
          (w.map simboloDeBit) [simboloDeValor y] apm mr am2 vr) 1
        = some (aConfigE (some FaseE.pulaTransformaMask) { v with achou := none } e sa [] am av
          (SimboloE.sep :: pi) ap c q pq q2 [] (w.map simboloDeBit) [simboloDeValor y] apm mr am2 vr) := by
      rw [correrE, passo_pulaTransforma_vazio { v with achou := a₀ } e sa [] am av pi ap c q pq q2
        (w.map simboloDeBit) [simboloDeValor y] apm mr am2 vr]
      rfl
    have h2 := laco_pulaTransformaMask_ticks 0 v none e sa [] am av (SimboloE.sep :: pi) ap c q pq q2
      (w.map simboloDeBit) [simboloDeValor y] apm mr am2 vr
    simp only [List.replicate_zero, List.nil_append, achouApos] at h2
    have h3 := bloco_pulaTransformaMask w { v with achou := none } e sa [] am av (SimboloE.sep :: pi) ap c q pq q2
      [simboloDeValor y] apm mr am2 vr
    simp only [List.map_reverse, List.append_nil] at h3
    have h4 := bloco_pulaTransformaValor w.reverse y { v with achou := none } none e sa am av
      (SimboloE.sep :: pi) ap c q pq q2 [] [] apm mr am2 vr
    simp only [List.map_reverse, List.reverse_reverse, List.length_reverse, List.replicate_zero, List.nil_append] at h4
    have hchain := correrE_comp aEscalonadora 1 (0 + ((w.length + 1) + (w.length + 2))) _ _ _ h1
      (correrE_comp aEscalonadora 0 ((w.length + 1) + (w.length + 2)) _ _ _ h2
        (correrE_comp aEscalonadora (w.length + 1) (w.length + 2) _ _ _ h3 h4))
    simpa only [Nat.zero_sub, List.replicate_zero, List.nil_append] using hchain
  | succ u' =>
    have h1 : correrE aEscalonadora
        (aConfigE (some FaseE.pulaTransforma) { v with achou := a₀ } e sa [] am av pi ap c q pq q2
          (List.replicate (u' + 1) SimboloE.tick) (w.map simboloDeBit) [simboloDeValor y] apm mr am2 vr) 1
        = some (aConfigE (some FaseE.pulaTransformaMask) { v with achou := some SimboloE.tick } e sa [] am av
          (SimboloE.tick :: SimboloE.sep :: pi) ap c q pq q2 (List.replicate u' SimboloE.tick)
          (w.map simboloDeBit) [simboloDeValor y] apm mr am2 vr) := by
      rw [List.replicate_succ, correrE,
        passo_pulaTransforma_tick { v with achou := a₀ } e sa [] am av pi ap c q pq q2
          (List.replicate u' SimboloE.tick) (w.map simboloDeBit) [simboloDeValor y] apm mr am2 vr SimboloE.tick]
      rfl
    have h2 := laco_pulaTransformaMask_ticks u' v (some SimboloE.tick) e sa [] am av
      (SimboloE.tick :: SimboloE.sep :: pi) ap c q pq q2 (w.map simboloDeBit) [simboloDeValor y] apm mr am2 vr
    rw [← replicate_tick_append u' (SimboloE.sep :: pi)] at h2
    have h3 := bloco_pulaTransformaMask w
      { v with achou := achouApos (List.replicate u' SimboloE.tick) (some SimboloE.tick) } e sa [] am av
      (List.replicate (u' + 1) SimboloE.tick ++ (SimboloE.sep :: pi)) ap c q pq q2
      [simboloDeValor y] apm mr am2 vr
    simp only [List.map_reverse, List.append_nil] at h3
    have h4 := bloco_pulaTransformaValor w.reverse y
      { v with achou := none } none e sa am av
      (List.replicate (u' + 1) SimboloE.tick ++ (SimboloE.sep :: pi)) ap c q pq q2 [] [] apm mr am2 vr
    simp only [List.map_reverse, List.reverse_reverse, List.length_reverse] at h4
    have hchain := correrE_comp aEscalonadora 1 (u' + ((w.length + 1) + (w.length + 2))) _ _ _ h1
      (correrE_comp aEscalonadora u' ((w.length + 1) + (w.length + 2)) _ _ _ h2
        (correrE_comp aEscalonadora (w.length + 1) (w.length + 2) _ _ _ h3 h4))
    simpa only [Nat.add_sub_cancel] using hchain

end TGLExt.ACorrecaoDaEscalonadora

#print axioms TGLExt.ACorrecaoDaEscalonadora.bloco_pulaTransforma


namespace TGLExt.ACorrecaoDaEscalonadora

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2 TGLExt.ATensaoMinima Turing.TM2.Stmt Turing
open TGLExt.OSolverGF2 TGLExt.AVerificadoraTM2 TGLExt.AMorteEARessurreicao TGLExt.AMaquinaDoEscalonado

/-- ★★ O SUB-LAÇO DA LEITURA DA TRANSFORMAÇÃO (OS TICKS): a posição do pivô antigo sobe ao
`ticksBuf`, ficando na fase. -/
theorem laco_leTransforma_ticks (u : ℕ) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr rest : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.leTransforma) { v with achou := a₀ } e sa tr am av pi
        (List.replicate u SimboloE.tick ++ rest) c q pq q2 tb pm pv apm mr am2 vr)
      (u)
      = some (aConfigE (some FaseE.leTransforma)
          { v with achou := achouApos (List.replicate u SimboloE.tick) a₀ } e sa tr am av pi rest c q pq q2
          (List.replicate u SimboloE.tick ++ tb) pm pv apm mr am2 vr) := by
  induction u generalizing a₀ tb with
  | zero =>
    simp only [List.replicate_zero, List.nil_append, achouApos]
    rfl
  | succ u' ih =>
    rw [List.replicate_succ, List.cons_append, correrE,
      passo_leTransforma_tick { v with achou := a₀ } e sa tr am av pi
        (List.replicate u' SimboloE.tick ++ rest) c q pq q2 tb pm pv apm mr am2 vr]
    rw [achouApos_cons]
    have hih := ih (some SimboloE.tick) (SimboloE.tick :: tb)
    rw [← tick_cons_replicate_append u' tb] at hih
    exact hih

/-- ★★ O SUB-LAÇO DA LEITURA DA TRANSFORMAÇÃO (OS BITS): a máscara do pivô antigo desce a `pivM`,
na ordem inversa à da fita, ficando na fase. -/
theorem laco_leTransforma_bits (w : List Bool) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr rest : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.leTransforma) { v with achou := a₀ } e sa tr am av pi
        ((w.map simboloDeBit) ++ rest) c q pq q2 tb pm pv apm mr am2 vr)
      (w.length)
      = some (aConfigE (some FaseE.leTransforma)
          { v with achou := achouApos (w.map simboloDeBit) a₀ } e sa tr am av pi rest c q pq q2 tb
          ((w.map simboloDeBit).reverse ++ pm) pv apm mr am2 vr) := by
  induction w generalizing a₀ pm with
  | nil =>
    simp only [List.map_nil, List.nil_append, List.reverse_nil, achouApos]
    rfl
  | cons b w' ih =>
    rw [List.map_cons, List.cons_append, List.length_cons, correrE,
      passo_leTransforma_bit { v with achou := a₀ } e sa tr am av pi
        ((w'.map simboloDeBit) ++ rest) c q pq q2 tb pm pv apm mr am2 vr b]
    rw [show (simboloDeBit b :: (w'.map simboloDeBit)).reverse ++ pm
        = (w'.map simboloDeBit).reverse ++ (simboloDeBit b :: pm) from by
      rw [List.reverse_cons, List.append_assoc]; rfl]
    rw [achouApos_cons]
    exact ih (some (simboloDeBit b)) (simboloDeBit b :: pm)

/-- ★★★ **O BLOCO DA LEITURA DA TRANSFORMAÇÃO**: um pivô inteiro no layout invertido — separador,
posição, máscara invertida e valor — fecha em `refillQ` com a máscara na ordem original. -/
theorem bloco_leTransforma (w : List Bool) (u : ℕ) (y : Bool) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr rest : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.leTransforma) { v with achou := a₀ } e sa tr am av pi
        (SimboloE.sep :: (List.replicate u SimboloE.tick ++
          (((w.map simboloDeBit).reverse) ++ (simboloDeValor y :: rest)))) c q pq q2 tb pm pv apm mr am2 vr)
      (1 + (u + (w.length + 1)))
      = some (aConfigE (some FaseE.refillQ) { v with achou := some (simboloDeValor y) } e sa tr am av pi rest c q pq q2
          (List.replicate u SimboloE.tick ++ tb) ((w.map simboloDeBit) ++ pm)
          (simboloDeValor y :: pv) apm mr am2 vr) := by
  have h1 : correrE aEscalonadora
      (aConfigE (some FaseE.leTransforma) { v with achou := a₀ } e sa tr am av pi
        (SimboloE.sep :: (List.replicate u SimboloE.tick ++
          (((w.map simboloDeBit).reverse) ++ (simboloDeValor y :: rest)))) c q pq q2 tb pm pv apm mr am2 vr) 1
      = some (aConfigE (some FaseE.leTransforma) { v with achou := some SimboloE.sep } e sa tr am av pi
        (List.replicate u SimboloE.tick ++ (((w.map simboloDeBit).reverse) ++ (simboloDeValor y :: rest)))
        c q pq q2 tb pm pv apm mr am2 vr) := by
    rw [correrE, passo_leTransforma_sep { v with achou := a₀ } e sa tr am av pi
      (List.replicate u SimboloE.tick ++ (((w.map simboloDeBit).reverse) ++ (simboloDeValor y :: rest)))
      c q pq q2 tb pm pv apm mr am2 vr]
    rfl
  have h2 := laco_leTransforma_ticks u v (some SimboloE.sep) e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr
    (((w.map simboloDeBit).reverse) ++ (simboloDeValor y :: rest))
  have h3 := laco_leTransforma_bits w.reverse v
    (achouApos (List.replicate u SimboloE.tick) (some SimboloE.sep)) e sa tr am av pi ap c q pq q2
    (List.replicate u SimboloE.tick ++ tb) pm pv apm mr am2 vr (simboloDeValor y :: rest)
  simp only [List.map_reverse, List.reverse_reverse, List.length_reverse] at h3
  have h4 : correrE aEscalonadora
      (aConfigE (some FaseE.leTransforma)
        ⟨v.fase, achouApos ((w.map simboloDeBit).reverse)
          (achouApos (List.replicate u SimboloE.tick) (some SimboloE.sep)), v.bitT, v.xored⟩ e sa tr am av pi
        (simboloDeValor y :: rest) c q pq q2 (List.replicate u SimboloE.tick ++ tb)
        ((w.map simboloDeBit) ++ pm) pv apm mr am2 vr) 1
      = some (aConfigE (some FaseE.refillQ) { v with achou := some (simboloDeValor y) } e sa tr am av pi rest c q pq q2
        (List.replicate u SimboloE.tick ++ tb) ((w.map simboloDeBit) ++ pm)
        (simboloDeValor y :: pv) apm mr am2 vr) := by
    rw [correrE, passo_leTransforma_valor
      ⟨v.fase, achouApos ((w.map simboloDeBit).reverse)
        (achouApos (List.replicate u SimboloE.tick) (some SimboloE.sep)), v.bitT, v.xored⟩ e sa tr am av pi rest c q pq q2
      (List.replicate u SimboloE.tick ++ tb) ((w.map simboloDeBit) ++ pm) pv apm mr am2 vr y]
    rfl
  have hchain := correrE_comp aEscalonadora 1 (u + (w.length + 1)) _ _ _ h1
    (correrE_comp aEscalonadora u (w.length + 1) _ _ _ h2
      (correrE_comp aEscalonadora w.length 1 _ _ _ h3 h4))
  simpa only [List.map_reverse, List.reverse_reverse, List.length_reverse] using hchain

/-- ★★ **O BLOCO DA FINALIZAÇÃO**: os pivôs descem ao trabalho, na ordem inversa, e a máquina
passa à transferência da saída. -/
theorem bloco_finaliza (l : List SimboloE) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr am av ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.finaliza) { v with achou := a₀ } e sa tr am av l ap c q pq q2 tb pm pv apm mr am2 vr)
      (l.length + 1)
      = some (aConfigE (some FaseE.transfereSaida) { v with achou := none } e sa
          (l.reverse ++ tr) am av [] ap c q pq q2 tb pm pv apm mr am2 vr) := by
  induction l generalizing a₀ tr with
  | nil =>
    simp only [List.reverse_nil, List.length_nil, Nat.zero_add, List.nil_append, achouApos]
    rw [correrE, passo_finaliza_vazio { v with achou := a₀ } e sa tr am av ap c q pq q2 tb pm pv apm mr am2 vr]
    rfl
  | cons s l' ih =>
    rw [List.length_cons, correrE,
      passo_finaliza { v with achou := a₀ } e sa tr am av l' ap c q pq q2 tb pm pv apm mr am2 vr s]
    rw [show (s :: l').reverse ++ tr = l'.reverse ++ (s :: tr) from by
      rw [List.reverse_cons, List.append_assoc]; rfl]
    exact ih (some s) (s :: tr)

/-- ★★ **O BLOCO DA TRANSFERÊNCIA DA SAÍDA**: o trabalho sobe à saída na ordem inversa e o `halt`
apaga o rótulo — a máquina para depois de `|l| + 1` passos. -/
theorem bloco_transfereSaida (l : List SimboloE) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.transfereSaida) { v with achou := a₀ } e sa l am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      (l.length + 1)
      = some (aConfigE none { v with achou := none } e (l.reverse ++ sa) [] am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  induction l generalizing a₀ sa with
  | nil =>
    simp only [List.reverse_nil, List.length_nil, Nat.zero_add, List.nil_append, achouApos]
    rw [correrE, passo_transfereSaida_para { v with achou := a₀ } e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr]
    rfl
  | cons s l' ih =>
    rw [List.length_cons, correrE,
      passo_transfereSaida { v with achou := a₀ } e sa l' am av pi ap c q pq q2 tb pm pv apm mr am2 vr s]
    rw [show (s :: l').reverse ++ sa = l'.reverse ++ (s :: sa) from by
      rw [List.reverse_cons, List.append_assoc]; rfl]
    exact ih (some s) (s :: sa)

end TGLExt.ACorrecaoDaEscalonadora

#print axioms TGLExt.ACorrecaoDaEscalonadora.laco_leTransforma_ticks
#print axioms TGLExt.ACorrecaoDaEscalonadora.laco_leTransforma_bits
#print axioms TGLExt.ACorrecaoDaEscalonadora.bloco_leTransforma
#print axioms TGLExt.ACorrecaoDaEscalonadora.bloco_finaliza
#print axioms TGLExt.ACorrecaoDaEscalonadora.bloco_transfereSaida


namespace TGLExt.ACorrecaoDaEscalonadora

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2 TGLExt.ATensaoMinima Turing.TM2.Stmt Turing
open TGLExt.OSolverGF2 TGLExt.AVerificadoraTM2 TGLExt.AMorteEARessurreicao TGLExt.AMaquinaDoEscalonado

/-- ★★ **O TESTE DO BIT DA TRANSFORMAÇÃO NA POSIÇÃO**: a varredura lê exatamente `ac i`, deixando
os bits anteriores no trabalho e o bit da posição na cabeça da máscara restante. -/
theorem bloco_testaBitTransforma_pos {n : ℕ} (ac : Fin n → Bool) (i : Fin n)
    (v : EstadoE) (e sa tr am av pi ap c pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.testaBitTransforma) v e sa tr am av pi ap c
        (List.replicate i.val SimboloE.tick) pq q2 tb ((List.ofFn ac).map simboloDeBit) pv apm mr am2 vr)
      (i.val + 1)
      = some (aConfigE (some FaseE.restauraTesta2)
          { v with achou := some (simboloDeBit (ac i)), bitT := (simboloDeBit (ac i) == SimboloE.b1) } e sa
          (((List.take i.val (List.ofFn ac)).map simboloDeBit).reverse ++ tr) am av pi ap c [] pq q2 tb
          (simboloDeBit (ac i) :: (((List.ofFn ac).drop (i.val + 1)).map simboloDeBit)) pv apm mr am2 vr) := by
  have hi : i.val < (List.ofFn ac).length := by simp [List.length_ofFn, i.isLt]
  have hsplit := list_split_at (List.ofFn ac) i.val hi
  have hmask : (List.ofFn ac).map simboloDeBit
      = ((List.take i.val (List.ofFn ac)).map simboloDeBit) ++
        (simboloDeBit ((List.ofFn ac)[i.val]'hi) ::
          (((List.ofFn ac).drop (i.val + 1)).map simboloDeBit)) := by
    conv_lhs => rw [hsplit]
    rw [List.map_append, List.map_cons]
  have h3 := bloco_testaBitTransforma (List.take i.val (List.ofFn ac)) ((List.ofFn ac)[i.val]'hi)
    (((List.ofFn ac).drop (i.val + 1)).map simboloDeBit) v e sa tr am av pi ap c pq q2 tb pm pv apm mr am2 vr
  have hlen : (List.take i.val (List.ofFn ac)).length = i.val := by
    rw [List.length_take, List.length_ofFn]
    exact min_eq_left (Nat.le_of_lt i.isLt)
  rw [hlen] at h3
  rw [hmask.symm] at h3
  rw [getElem_ofFn_bool] at h3
  exact h3

/-- ★★ **A PONTE DO PRIMEIRO B1**: se `i` está aceso e todo índice anterior está apagado, então o
primeiro `b1` da varredura é exatamente o `bitPivo` do solver. -/
theorem bitPivo_da_primeira_posicao_acesa {n : ℕ} (a : Fin n → Bool) (i : Fin n)
    (hai : a i = true) (hantes : ∀ j : Fin n, j < i → a j = false) :
    bitPivo a = some i := by
  rw [TGLExt.OSolverGF2_Parte4.bitPivo_iff]
  refine ⟨hai, ?_⟩
  intro j hj
  by_contra hji
  have hlt : j < i := by omega
  have hf := hantes j hlt
  rw [hf] at hj
  simp at hj

/-- ★ **A PONTE DO ESVAZIO**: se nenhuma posição está acesa, a varredura não encontra pivô. -/
theorem bitPivo_de_nenhuma_posicao_acesa {n : ℕ} (a : Fin n → Bool)
    (h : ∀ i : Fin n, a i = false) : bitPivo a = none := by
  cases hp : bitPivo a with
  | none => rfl
  | some i =>
    have hi := bitPivo_spec a i hp
    rw [h i] at hi
    simp at hi

end TGLExt.ACorrecaoDaEscalonadora

#print axioms TGLExt.ACorrecaoDaEscalonadora.bloco_testaBitTransforma_pos
#print axioms TGLExt.ACorrecaoDaEscalonadora.bitPivo_da_primeira_posicao_acesa
#print axioms TGLExt.ACorrecaoDaEscalonadora.bitPivo_de_nenhuma_posicao_acesa


namespace TGLExt.ACorrecaoDaEscalonadora

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2 TGLExt.ATensaoMinima Turing.TM2.Stmt Turing
open TGLExt.OSolverGF2 TGLExt.AVerificadoraTM2 TGLExt.AMorteEARessurreicao TGLExt.AMaquinaDoEscalonado

/-- ★ O passo `transferePivots` seguido de `insereFinal`: começa a inserção da equação reduzida. -/
theorem bloco_transferePivots_insereFinal (v : EstadoE)
    (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.transferePivots) v e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr) 2
      = some (aConfigE (some FaseE.drenaInsereFinal) v e sa tr am av (SimboloE.sep :: pi) ap c q pq q2 tb pm pv apm mr am2 vr) := by
  simp only [show 2 = 1 + 1 from rfl, correrE, passo_transferePivots, passo_insereFinal]

/-- ★★ O SUB-LAÇO DA INSERÇÃO FINAL (A POSIÇÃO): todos os ticks de `posQ` sobem aos pivôs. -/
theorem laco_drenaInsereFinal_posQ (u : ℕ) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.drenaInsereFinal) { v with achou := a₀ } e sa tr am av pi ap c q
        (List.replicate u SimboloE.tick) q2 tb pm pv apm mr am2 vr)
      (u)
      = some (aConfigE (some FaseE.drenaInsereFinal)
          { v with achou := achouApos (List.replicate u SimboloE.tick) a₀ } e sa tr am av
          (List.replicate u SimboloE.tick ++ pi) ap c q [] q2 tb pm pv apm mr am2 vr) := by
  induction u generalizing a₀ pi with
  | zero =>
    simp only [List.replicate_zero, List.nil_append, achouApos]
    rfl
  | succ u' ih =>
    rw [List.replicate_succ, correrE,
      passo_drenaInsereFinal_posQ { v with achou := a₀ } e sa tr am av pi ap c q
        (List.replicate u' SimboloE.tick) q2 tb pm pv apm mr am2 vr SimboloE.tick]
    rw [achouApos_cons]
    have hih := ih (some SimboloE.tick) (SimboloE.tick :: pi)
    rw [← tick_cons_replicate_append u' pi] at hih
    exact hih

/-- ★★ O SUB-LAÇO DA INSERÇÃO FINAL (A MÁSCARA): a máscara reduzida sobe aos pivôs na ordem inversa. -/
theorem laco_drenaInsereFinal_mask (w : List Bool) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr am av pi ap c q q2 tb pm pv apm am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.drenaInsereFinal) { v with achou := a₀ } e sa tr am av pi ap c q [] q2 tb pm pv apm
        (w.map simboloDeBit) am2 vr)
      (w.length)
      = some (aConfigE (some FaseE.drenaInsereFinal)
          { v with achou := achouApos (w.map simboloDeBit) a₀ } e sa tr am av
          ((w.map simboloDeBit).reverse ++ pi) ap c q [] q2 tb pm pv apm [] am2 vr) := by
  induction w generalizing a₀ pi with
  | nil =>
    simp only [List.map_nil, List.reverse_nil, List.length_nil, List.nil_append, achouApos]
    rfl
  | cons b w' ih =>
    rw [List.map_cons, List.length_cons, correrE,
      passo_drenaInsereFinal_mask { v with achou := a₀ } e sa tr am av pi ap c q q2 tb pm pv apm
        (w'.map simboloDeBit) am2 vr (simboloDeBit b)]
    rw [show (simboloDeBit b :: (w'.map simboloDeBit)).reverse ++ pi
        = (w'.map simboloDeBit).reverse ++ (simboloDeBit b :: pi) from by
      rw [List.reverse_cons, List.append_assoc]; rfl]
    rw [achouApos_cons]
    exact ih (some (simboloDeBit b)) (simboloDeBit b :: pi)

/-- ★★ O SUB-LAÇO DA INSERÇÃO FINAL (A LIMPEZA): o restante de `auxMask` é drenado sem alterar os
pivôs já remontados. -/
theorem laco_drenaInsereFinal_auxMask (l : List SimboloE) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr av pi ap c q q2 tb pm pv apm am2 : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.drenaInsereFinal) { v with achou := a₀ } e sa tr l av pi ap c q [] q2 tb pm pv apm [] am2 [])
      (l.length)
      = some (aConfigE (some FaseE.drenaInsereFinal)
          { v with achou := achouApos l a₀ } e sa tr [] av pi ap c q [] q2 tb pm pv apm [] am2 []) := by
  induction l generalizing a₀ with
  | nil =>
    simp only [List.length_nil, achouApos]
    rfl
  | cons s l' ih =>
    rw [List.length_cons, correrE,
      passo_drenaInsereFinal_auxMask { v with achou := a₀ } e sa tr l' av pi ap c q q2 tb pm pv apm am2 [] s]
    rw [achouApos_cons]
    exact ih (some s)

/-- ★★★ **O BLOCO DA INSERÇÃO FINAL**: posição, máscara reduzida e valor sobem aos pivôs; depois a
máquina limpa `auxMask` e volta a `leEquacao`. -/
theorem bloco_drenaInsereFinal (w : List Bool) (u : ℕ) (y : Bool) (l : List SimboloE)
    (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr av pi ap c q q2 tb pm pv apm am2 : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.drenaInsereFinal) { v with achou := a₀ } e sa tr l av pi ap c q
        (List.replicate u SimboloE.tick) q2 tb pm pv apm ((w.map simboloDeBit).reverse) am2 [simboloDeValor y])
      (u + (w.length + (1 + (l.length + 1))))
      = some (aConfigE (some FaseE.leEquacao) { v with achou := none } e sa tr [] av
          (simboloDeValor y :: ((w.map simboloDeBit) ++
            (List.replicate u SimboloE.tick ++ pi))) ap c q [] q2 tb pm pv apm [] am2 []) := by
  have h1 := laco_drenaInsereFinal_posQ u v a₀ e sa tr l av pi ap c q
    (List.replicate u SimboloE.tick) q2 tb pm pv apm ((w.map simboloDeBit).reverse) am2 [simboloDeValor y]
  have h2 := laco_drenaInsereFinal_mask (w := w.reverse)
    (v := v) (a₀ := achouApos (List.replicate u SimboloE.tick) a₀)
    (e := e) (sa := sa) (tr := tr) (am := l) (av := av)
    (pi := List.replicate u SimboloE.tick ++ pi) (ap := ap) (c := c) (q := q) (q2 := q2)
    (tb := tb) (pm := pm) (pv := pv) (apm := apm) (am2 := am2) (vr := [simboloDeValor y])
  simp only [List.map_reverse, List.reverse_reverse, List.length_reverse] at h2
  have h3 : correrE aEscalonadora
      (aConfigE (some FaseE.drenaInsereFinal)
        ⟨v.fase, achouApos ((w.map simboloDeBit).reverse)
          (achouApos (List.replicate u SimboloE.tick) a₀), v.bitT, v.xored⟩ e sa tr l av
        ((w.map simboloDeBit) ++ (List.replicate u SimboloE.tick ++ pi)) ap c q [] q2 tb pm pv apm [] am2
        [simboloDeValor y]) 1
      = some (aConfigE (some FaseE.drenaInsereFinal)
        { v with achou := some (simboloDeValor y) } e sa tr l av
        (simboloDeValor y :: ((w.map simboloDeBit) ++ (List.replicate u SimboloE.tick ++ pi))) ap c q [] q2 tb pm pv apm [] am2 []) := by
    rw [correrE, passo_drenaInsereFinal_valor
      ⟨v.fase, achouApos ((w.map simboloDeBit).reverse)
        (achouApos (List.replicate u SimboloE.tick) a₀), v.bitT, v.xored⟩ e sa tr l av
      ((w.map simboloDeBit) ++ (List.replicate u SimboloE.tick ++ pi)) ap c q q2 tb pm pv apm [] am2 []
      (simboloDeValor y)]
    rfl
  have h4 := laco_drenaInsereFinal_auxMask l v (some (simboloDeValor y)) e sa tr av
    (simboloDeValor y :: ((w.map simboloDeBit) ++ (List.replicate u SimboloE.tick ++ pi))) ap c q q2 tb pm pv apm am2
  have h5 : correrE aEscalonadora
      (aConfigE (some FaseE.drenaInsereFinal)
        { v with achou := achouApos l (some (simboloDeValor y)) } e sa tr [] av
        (simboloDeValor y :: ((w.map simboloDeBit) ++ (List.replicate u SimboloE.tick ++ pi))) ap c q [] q2 tb pm pv apm [] am2 []) 1
      = some (aConfigE (some FaseE.leEquacao) { v with achou := none } e sa tr [] av
        (simboloDeValor y :: ((w.map simboloDeBit) ++ (List.replicate u SimboloE.tick ++ pi))) ap c q [] q2 tb pm pv apm [] am2 []) := by
    rw [correrE, passo_drenaInsereFinal_vazio
      { v with achou := achouApos l (some (simboloDeValor y)) } e sa tr av
      (simboloDeValor y :: ((w.map simboloDeBit) ++ (List.replicate u SimboloE.tick ++ pi))) ap c q q2 tb pm pv apm am2]
    rfl
  exact correrE_comp aEscalonadora u (w.length + (1 + (l.length + 1))) _ _ _ h1
    (correrE_comp aEscalonadora w.length (1 + (l.length + 1)) _ _ _ h2
      (correrE_comp aEscalonadora 1 (l.length + 1) _ _ _ h3
        (correrE_comp aEscalonadora l.length 1 _ _ _ h4 h5)))

/-- ★★ O SUB-LAÇO DO DESCARTE (O TRABALHO): o trabalho é drenado, ficando na fase. -/
theorem laco_descarta_trab (l : List SimboloE) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.descarta) { v with achou := a₀ } e sa l am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      (l.length)
      = some (aConfigE (some FaseE.descarta) { v with achou := achouApos l a₀ } e sa [] am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := by
  induction l generalizing a₀ with
  | nil => simp only [List.length_nil, achouApos]; rfl
  | cons s l' ih =>
    rw [List.length_cons, correrE,
      passo_descarta_trab { v with achou := a₀ } e sa l' am av pi ap c q pq q2 tb pm pv apm mr am2 vr s]
    rw [achouApos_cons]
    exact ih (some s)

/-- ★★ O SUB-LAÇO DO DESCARTE (A CONTA): a conta é drenada, ficando na fase. -/
theorem laco_descarta_conta (u : ℕ) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa am av pi ap q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.descarta) { v with achou := a₀ } e sa [] am av pi ap
        (List.replicate u SimboloE.tick) q pq q2 tb pm pv apm mr am2 vr)
      (u)
      = some (aConfigE (some FaseE.descarta) { v with achou := achouApos (List.replicate u SimboloE.tick) a₀ }
          e sa [] am av pi ap [] q pq q2 tb pm pv apm mr am2 vr) := by
  induction u generalizing a₀ with
  | zero => simp only [List.replicate_zero, achouApos]; rfl
  | succ u' ih =>
    rw [List.replicate_succ, correrE,
      passo_descarta_conta (v := { v with achou := a₀ }) (e := e) (sa := sa) (am := am) (av := av)
        (pi := pi) (ap := ap) (c := List.replicate u' SimboloE.tick) (q := q) (pq := pq) (q2 := q2)
        (tb := tb) (pm := pm) (pv := pv) (apm := apm) (mr := mr) (am2 := am2) (vr := vr)
        (t := SimboloE.tick)]
    rw [achouApos_cons]
    exact ih (some SimboloE.tick)

/-- ★★ O SUB-LAÇO DO DESCARTE (OS PIVÔS): os pivôs preservados sobem de `auxPivots` a `pivots`. -/
theorem laco_descarta_auxPivots (l : List SimboloE) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa am pi q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.descarta) { v with achou := a₀ } e sa [] am [] pi l [] q pq q2 tb pm pv apm mr am2 vr)
      (l.length)
      = some (aConfigE (some FaseE.descarta) { v with achou := achouApos l a₀ } e sa [] am []
          (l.reverse ++ pi) [] [] q pq q2 tb pm pv apm mr am2 vr) := by
  induction l generalizing a₀ pi with
  | nil =>
    simp only [List.reverse_nil, List.length_nil, List.nil_append, achouApos]
    rfl
  | cons s l' ih =>
    rw [List.length_cons, correrE,
      passo_descarta_auxPivots { v with achou := a₀ } e sa am pi l' q pq q2 tb pm pv apm mr am2 vr s]
    rw [show (s :: l').reverse ++ pi = l'.reverse ++ (s :: pi) from by
      rw [List.reverse_cons, List.append_assoc]; rfl]
    rw [achouApos_cons]
    exact ih (some s) (s :: pi)

/-- ★★★ **O BLOCO DO DESCARTE**: a equação redundante é apagada; os pivôs anteriores são preservados
e a máquina volta a `leEquacao`. -/
theorem bloco_descarta (tr : List SimboloE) (u : ℕ) (x : Bool) (l : List SimboloE)
    (v : EstadoE) (a₀ : Option SimboloE)
    (e sa am pi q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.descarta) { v with achou := a₀ } e sa tr am [simboloDeValor x] pi l
        (List.replicate u SimboloE.tick) q pq q2 tb pm pv apm mr am2 vr)
      (tr.length + (u + (1 + (l.length + 1))))
      = some (aConfigE (some FaseE.leEquacao) { v with achou := none } e sa [] am []
          (l.reverse ++ pi) [] [] q pq q2 tb pm pv apm mr am2 vr) := by
  have h1 := laco_descarta_trab tr v a₀ e sa am [simboloDeValor x] pi l
    (List.replicate u SimboloE.tick) q pq q2 tb pm pv apm mr am2 vr
  have h2 := laco_descarta_conta u v (achouApos tr a₀) e sa am [simboloDeValor x] pi l q pq q2 tb pm pv apm mr am2 vr
  have h3 : correrE aEscalonadora
      (aConfigE (some FaseE.descarta)
        { v with achou := achouApos (List.replicate u SimboloE.tick) (achouApos tr a₀) } e sa [] am
        [simboloDeValor x] pi l [] q pq q2 tb pm pv apm mr am2 vr) 1
      = some (aConfigE (some FaseE.descarta) { v with achou := some (simboloDeValor x) } e sa [] am [] pi l [] q pq q2 tb pm pv apm mr am2 vr) := by
    rw [correrE, passo_descarta_auxVal
      { v with achou := achouApos (List.replicate u SimboloE.tick) (achouApos tr a₀) } e sa am
      [] pi l q pq q2 tb pm pv apm mr am2 vr (simboloDeValor x)]
    rfl
  have h4 := laco_descarta_auxPivots l v (some (simboloDeValor x)) e sa am pi q pq q2 tb pm pv apm mr am2 vr
  have h5 : correrE aEscalonadora
      (aConfigE (some FaseE.descarta)
        { v with achou := achouApos l (some (simboloDeValor x)) } e sa [] am []
        (l.reverse ++ pi) [] [] q pq q2 tb pm pv apm mr am2 vr) 1
      = some (aConfigE (some FaseE.leEquacao) { v with achou := none } e sa [] am []
        (l.reverse ++ pi) [] [] q pq q2 tb pm pv apm mr am2 vr) := by
    rw [correrE, passo_descarta_vazio
      (v := { v with achou := achouApos l (some (simboloDeValor x)) })
      (e := e) (sa := sa) (am := am) (pi := l.reverse ++ pi) (q := q) (pq := pq) (q2 := q2)
      (tb := tb) (pm := pm) (pv := pv) (apm := apm) (mr := mr) (am2 := am2) (vr := vr)]
    rfl
  exact correrE_comp aEscalonadora tr.length (u + (1 + (l.length + 1))) _ _ _ h1
    (correrE_comp aEscalonadora u (1 + (l.length + 1)) _ _ _ h2
      (correrE_comp aEscalonadora 1 (l.length + 1) _ _ _ h3
        (correrE_comp aEscalonadora l.length 1 _ _ _ h4 h5)))

end TGLExt.ACorrecaoDaEscalonadora

#print axioms TGLExt.ACorrecaoDaEscalonadora.bloco_transferePivots_insereFinal
#print axioms TGLExt.ACorrecaoDaEscalonadora.laco_drenaInsereFinal_posQ
#print axioms TGLExt.ACorrecaoDaEscalonadora.laco_drenaInsereFinal_mask
#print axioms TGLExt.ACorrecaoDaEscalonadora.laco_drenaInsereFinal_auxMask
#print axioms TGLExt.ACorrecaoDaEscalonadora.bloco_drenaInsereFinal
#print axioms TGLExt.ACorrecaoDaEscalonadora.laco_descarta_trab
#print axioms TGLExt.ACorrecaoDaEscalonadora.laco_descarta_conta
#print axioms TGLExt.ACorrecaoDaEscalonadora.laco_descarta_auxPivots
#print axioms TGLExt.ACorrecaoDaEscalonadora.bloco_descarta


namespace TGLExt.ACorrecaoDaEscalonadora

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2 TGLExt.ATensaoMinima Turing.TM2.Stmt Turing
open TGLExt.OSolverGF2 TGLExt.AVerificadoraTM2 TGLExt.AMorteEARessurreicao TGLExt.AMaquinaDoEscalonado

/-- [DEF] O custo exato de transformar um pivô antigo cujo bit na nova posição está apagado. -/
def custoTransformaPivoApagado (n i ip : ℕ) : ℕ :=
  (1 + (ip + (n + 1))) +
    ((i + 1) + ((i + 1) + ((i + 1) + ((i + 1) +
      ((1 + ((ip - 1) + ((n + 1) + (n + 2)))) + 1)))))

/-- [DEF] O custo exato de transformar um pivô antigo cujo bit na nova posição está aceso. -/
def custoTransformaPivoAceso (n i ip : ℕ) : ℕ :=
  (1 + (ip + (n + 1))) +
    ((i + 1) + ((i + 1) + ((i + 1) + ((i + 1) +
      ((n + 1) + ((n + 1) + ((n + 1) + ((n + 1) +
        ((1 + ((ip - 1) + ((n + 1) + (n + 2)))) + 1)))))))))

/-- ★★★ **UM PIVÔ ANTIGO INTEIRO, BIT APAGADO**: a leitura da transformação, a cópia e
restauração da posição, o teste do bit do pivô antigo e a remontagem fecham novamente em
`leTransforma`. O pivô, a equação reduzida e as três testemunhas `posQ`/`maskRed`/`valRed`
permanecem byte a byte na codificação da máquina. -/
theorem bloco_transforma_pivo_apagado {n : ℕ}
    (mp : Fin n → Bool) (vp : ZMod 2) (ip : Fin n)
    (ac : Fin n → Bool) (vc : ZMod 2) (i : Fin n) (hbit : mp i = false)
    (v : EstadoE) (a₀ : Option SimboloE) (e sa pi rest : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.leTransforma) { v with achou := a₀ } e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] pi
        (SimboloE.sep :: (List.replicate ip.val SimboloE.tick ++
          (((List.ofFn mp).map simboloDeBit).reverse ++ (simboloDeValor (vp = 1) :: rest))))
        [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)])
      (custoTransformaPivoApagado n i.val ip.val)
      = some (aConfigE (some FaseE.leTransforma)
          ⟨v.fase, none, (simboloDeBit (mp i) == SimboloE.b1), v.xored⟩ e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)]
        (simboloDeValor (vp = 1) :: (((List.ofFn mp).map simboloDeBit) ++
          (List.replicate ip.val SimboloE.tick ++ (SimboloE.sep :: pi)))) rest
        [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)]) := by
  have hlen : (List.take i.val (List.ofFn mp)).length = i.val := by
    rw [List.length_take, List.length_ofFn]
    exact min_eq_left (Nat.le_of_lt i.isLt)
  have h1 := bloco_leTransforma (List.ofFn mp) ip.val (vp = 1) v a₀ e sa []
    ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] pi rest [] []
    (List.replicate i.val SimboloE.tick) [] [] [] [] []
    ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)] rest
  simp only [List.append_nil, List.length_ofFn] at h1
  have h2 := bloco_refillQ i.val { v with achou := some (simboloDeValor (vp = 1)) }
    e sa [] ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] pi rest
    [] [] [] (List.replicate ip.val SimboloE.tick) ((List.ofFn mp).map simboloDeBit)
    [simboloDeValor (vp = 1)] [] ((List.ofFn ac).map simboloDeBit).reverse []
    [simboloDeValor (vc = 1)]
  simp only [List.append_nil] at h2
  have h3 := bloco_refillQ2 i.val { v with achou := none }
    e sa [] ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] pi rest
    [] (List.replicate i.val SimboloE.tick) [] (List.replicate ip.val SimboloE.tick)
    ((List.ofFn mp).map simboloDeBit) [simboloDeValor (vp = 1)] []
    ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)]
  simp only [List.append_nil] at h3
  have h4 := bloco_testaBitTransforma_pos mp i { v with achou := none }
    e sa [] ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] pi rest []
    (List.replicate i.val SimboloE.tick) [] (List.replicate ip.val SimboloE.tick) []
    [simboloDeValor (vp = 1)] [] ((List.ofFn ac).map simboloDeBit).reverse []
    [simboloDeValor (vc = 1)]
  simp only [List.append_nil] at h4
  have hb5 : (simboloDeBit (mp i) == SimboloE.b1) = false := by
    rw [hbit]
    rfl
  have h5 := bloco_restauraTesta2_apagado ((List.take i.val (List.ofFn mp)).reverse)
    ⟨v.fase, some (simboloDeBit (mp i)),
      (simboloDeBit (mp i) == SimboloE.b1), v.xored⟩ hb5
    e sa ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] pi rest [] []
    (List.replicate i.val SimboloE.tick) [] (List.replicate ip.val SimboloE.tick)
    (simboloDeBit (mp i) :: (((List.ofFn mp).drop (i.val + 1)).map simboloDeBit))
    [simboloDeValor (vp = 1)] [] ((List.ofFn ac).map simboloDeBit).reverse []
    [simboloDeValor (vc = 1)]
  have hmask : ((List.take i.val (List.ofFn mp)).map simboloDeBit) ++
      (simboloDeBit (mp i) :: (((List.ofFn mp).drop (i.val + 1)).map simboloDeBit))
      = (List.ofFn mp).map simboloDeBit := by
    rw [← List.map_cons, ← List.map_append, ← ofFn_split_bool]
  have href : (((List.take i.val (List.ofFn mp)).reverse).map simboloDeBit).reverse
      = (List.take i.val (List.ofFn mp)).map simboloDeBit := by
    rw [List.map_reverse, List.reverse_reverse]
  simp only [List.length_reverse, hlen, List.append_nil] at h5
  rw [href, hmask] at h5
  rw [List.map_reverse] at h5
  have h6 := bloco_pulaTransforma (List.ofFn mp) ip.val (vp = 1)
    ⟨v.fase, none, (simboloDeBit (mp i) == SimboloE.b1), v.xored⟩ none
    e sa ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] pi rest [] []
    (List.replicate i.val SimboloE.tick) [] [] ((List.ofFn ac).map simboloDeBit).reverse []
    [simboloDeValor (vc = 1)]
  simp only [List.length_ofFn] at h6
  have s7 : correrE aEscalonadora
      (aConfigE (some FaseE.proximoTransforma)
        ⟨v.fase, none, (simboloDeBit (mp i) == SimboloE.b1), v.xored⟩ e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)]
        (simboloDeValor (vp = 1) :: (((List.ofFn mp).map simboloDeBit) ++
          (List.replicate ip.val SimboloE.tick ++ (SimboloE.sep :: pi)))) rest
        [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)]) 1
      = some (aConfigE (some FaseE.leTransforma)
        ⟨v.fase, none, (simboloDeBit (mp i) == SimboloE.b1), v.xored⟩ e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)]
        (simboloDeValor (vp = 1) :: (((List.ofFn mp).map simboloDeBit) ++
          (List.replicate ip.val SimboloE.tick ++ (SimboloE.sep :: pi)))) rest
        [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)]) := by
    rw [correrE, passo_proximoTransforma]
    rfl
  have hchain := correrE_comp aEscalonadora (1 + (ip.val + (n + 1)))
    ((i.val + 1) + ((i.val + 1) + ((i.val + 1) + ((i.val + 1) +
      ((1 + ((ip.val - 1) + ((n + 1) + (n + 2)))) + 1))))) _ _ _ h1
    (correrE_comp aEscalonadora (i.val + 1)
      ((i.val + 1) + ((i.val + 1) + ((i.val + 1) +
        ((1 + ((ip.val - 1) + ((n + 1) + (n + 2)))) + 1)))) _ _ _ h2
      (correrE_comp aEscalonadora (i.val + 1)
        ((i.val + 1) + ((i.val + 1) +
          ((1 + ((ip.val - 1) + ((n + 1) + (n + 2)))) + 1))) _ _ _ h3
        (correrE_comp aEscalonadora (i.val + 1)
          ((i.val + 1) + ((1 + ((ip.val - 1) + ((n + 1) + (n + 2)))) + 1)) _ _ _ h4
          (correrE_comp aEscalonadora (i.val + 1)
            ((1 + ((ip.val - 1) + ((n + 1) + (n + 2)))) + 1) _ _ _ h5
            (correrE_comp aEscalonadora
              (1 + ((ip.val - 1) + ((n + 1) + (n + 2)))) 1 _ _ _ h6 s7)))))
  simpa [custoTransformaPivoApagado] using hchain

/-- ★★★ **UM PIVÔ ANTIGO INTEIRO, BIT ACESO**: a mesma órbita operacional, agora com o xor
da máscara e a soma do valor em `ZMod 2`. A remontagem preserva a posição do pivô antigo, todos
os ticks, a cauda e as três testemunhas da equação nova. -/
theorem bloco_transforma_pivo_aceso {n : ℕ}
    (mp : Fin n → Bool) (vp : ZMod 2) (ip : Fin n)
    (ac : Fin n → Bool) (vc : ZMod 2) (i : Fin n) (hbit : mp i = true)
    (v : EstadoE) (a₀ : Option SimboloE) (e sa pi rest : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.leTransforma) { v with achou := a₀ } e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] pi
        (SimboloE.sep :: (List.replicate ip.val SimboloE.tick ++
          (((List.ofFn mp).map simboloDeBit).reverse ++ (simboloDeValor (vp = 1) :: rest))))
        [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)])
      (custoTransformaPivoAceso n i.val ip.val)
      = some (aConfigE (some FaseE.leTransforma)
          ⟨v.fase, none, ((some (simboloDeValor (vc = 1))) == some SimboloE.v1), v.xored⟩ e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)]
        (simboloDeValor ((vp + vc : ZMod 2) = 1) ::
          (((List.ofFn (xorPonto ac mp)).map simboloDeBit) ++
            (List.replicate ip.val SimboloE.tick ++ (SimboloE.sep :: pi)))) rest
        [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)]) := by
  have hlen : (List.take i.val (List.ofFn mp)).length = i.val := by
    rw [List.length_take, List.length_ofFn]
    exact min_eq_left (Nat.le_of_lt i.isLt)
  have h1 := bloco_leTransforma (List.ofFn mp) ip.val (vp = 1) v a₀ e sa []
    ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] pi rest [] []
    (List.replicate i.val SimboloE.tick) [] [] [] [] []
    ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)] rest
  simp only [List.append_nil, List.length_ofFn] at h1
  have h2 := bloco_refillQ i.val { v with achou := some (simboloDeValor (vp = 1)) }
    e sa [] ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] pi rest
    [] [] [] (List.replicate ip.val SimboloE.tick) ((List.ofFn mp).map simboloDeBit)
    [simboloDeValor (vp = 1)] [] ((List.ofFn ac).map simboloDeBit).reverse []
    [simboloDeValor (vc = 1)]
  simp only [List.append_nil] at h2
  have h3 := bloco_refillQ2 i.val { v with achou := none }
    e sa [] ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] pi rest
    [] (List.replicate i.val SimboloE.tick) [] (List.replicate ip.val SimboloE.tick)
    ((List.ofFn mp).map simboloDeBit) [simboloDeValor (vp = 1)] []
    ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)]
  simp only [List.append_nil] at h3
  have h4 := bloco_testaBitTransforma_pos mp i { v with achou := none }
    e sa [] ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] pi rest []
    (List.replicate i.val SimboloE.tick) [] (List.replicate ip.val SimboloE.tick) []
    [simboloDeValor (vp = 1)] [] ((List.ofFn ac).map simboloDeBit).reverse []
    [simboloDeValor (vc = 1)]
  simp only [List.append_nil] at h4
  have hb5 : (simboloDeBit (mp i) == SimboloE.b1) = true := by
    rw [hbit]
    rfl
  have h5 := bloco_restauraTesta2_aceso ((List.take i.val (List.ofFn mp)).reverse)
    ⟨v.fase, some (simboloDeBit (mp i)),
      (simboloDeBit (mp i) == SimboloE.b1), v.xored⟩ hb5
    e sa ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] pi rest [] []
    (List.replicate i.val SimboloE.tick) [] (List.replicate ip.val SimboloE.tick)
    (simboloDeBit (mp i) :: (((List.ofFn mp).drop (i.val + 1)).map simboloDeBit))
    [simboloDeValor (vp = 1)] [] ((List.ofFn ac).map simboloDeBit).reverse []
    [simboloDeValor (vc = 1)]
  have hmask : ((List.take i.val (List.ofFn mp)).map simboloDeBit) ++
      (simboloDeBit (mp i) :: (((List.ofFn mp).drop (i.val + 1)).map simboloDeBit))
      = (List.ofFn mp).map simboloDeBit := by
    rw [← List.map_cons, ← List.map_append, ← ofFn_split_bool]
  have href : (((List.take i.val (List.ofFn mp)).reverse).map simboloDeBit).reverse
      = (List.take i.val (List.ofFn mp)).map simboloDeBit := by
    rw [List.map_reverse, List.reverse_reverse]
  simp only [List.length_reverse, hlen, List.append_nil] at h5
  rw [href, hmask] at h5
  rw [List.map_reverse] at h5
  have hlenmp : (List.ofFn mp).length = (List.ofFn ac).length := by
    rw [List.length_ofFn, List.length_ofFn]
  have h6 := bloco_xorTransforma (List.ofFn ac) (List.ofFn mp) hlenmp
    ⟨v.fase, none, (simboloDeBit (mp i) == SimboloE.b1), v.xored⟩
    e sa [] [simboloDeValor (vc = 1)] pi rest [] []
    (List.replicate i.val SimboloE.tick) [] (List.replicate ip.val SimboloE.tick) []
    [simboloDeValor (vp = 1)] ((List.ofFn ac).map simboloDeBit).reverse []
    [simboloDeValor (vc = 1)]
  simp only [List.append_nil, List.length_ofFn] at h6
  rw [xorBits_ofFn, TGLExt.AInvarianciaDaLeitura.xorPonto_com mp ac] at h6
  have h7 := bloco_restauraXor2 ((List.ofFn (xorPonto ac mp)).reverse) (vc = 1) (vp = 1)
    ⟨v.fase, none, bitDoUltimoPivo (simboloDeBit (mp i) == SimboloE.b1) (List.ofFn ac), v.xored⟩
    e sa [] [simboloDeValor (vc = 1)] pi rest [] []
    (List.replicate i.val SimboloE.tick) [] (List.replicate ip.val SimboloE.tick) [] [] []
    ((List.ofFn ac).map simboloDeBit).reverse [] []
  simp only [List.map_reverse, List.reverse_reverse, List.length_reverse, List.length_ofFn,
    List.append_nil] at h7
  rw [simboloDeValor_zmod2 vp vc] at h7
  have h8 := bloco_refillAuxM (List.ofFn ac).reverse
    ⟨v.fase, some (simboloDeValor (vp = 1)),
      ((some (simboloDeValor (vc = 1))) == some SimboloE.v1), v.xored⟩
    e sa [] [] [simboloDeValor (vc = 1)] pi rest [] []
    (List.replicate i.val SimboloE.tick) [] (List.replicate ip.val SimboloE.tick)
    ((List.ofFn (xorPonto ac mp)).map simboloDeBit)
    [simboloDeValor ((vp + vc : ZMod 2) = 1)] [] [] [simboloDeValor (vc = 1)]
  simp only [List.map_reverse, List.reverse_reverse, List.length_reverse, List.length_ofFn,
    List.append_nil] at h8
  have h9 := bloco_refillAuxM2 (List.ofFn ac)
    ⟨v.fase, none, ((some (simboloDeValor (vc = 1))) == some SimboloE.v1), v.xored⟩
    e sa [] ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] pi rest [] []
    (List.replicate i.val SimboloE.tick) [] (List.replicate ip.val SimboloE.tick)
    ((List.ofFn (xorPonto ac mp)).map simboloDeBit)
    [simboloDeValor ((vp + vc : ZMod 2) = 1)] [] [] [simboloDeValor (vc = 1)]
  simp only [List.length_ofFn, List.append_nil] at h9
  have h10 := bloco_pulaTransforma (List.ofFn (xorPonto ac mp)) ip.val
    ((vp + vc : ZMod 2) = 1)
    ⟨v.fase, none, ((some (simboloDeValor (vc = 1))) == some SimboloE.v1), v.xored⟩ none
    e sa ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] pi rest [] []
    (List.replicate i.val SimboloE.tick) [] [] ((List.ofFn ac).map simboloDeBit).reverse []
    [simboloDeValor (vc = 1)]
  simp only [List.length_ofFn] at h10
  have s11 : correrE aEscalonadora
      (aConfigE (some FaseE.proximoTransforma)
        ⟨v.fase, none, ((some (simboloDeValor (vc = 1))) == some SimboloE.v1), v.xored⟩ e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)]
        (simboloDeValor ((vp + vc : ZMod 2) = 1) ::
          (((List.ofFn (xorPonto ac mp)).map simboloDeBit) ++
            (List.replicate ip.val SimboloE.tick ++ (SimboloE.sep :: pi)))) rest
        [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)]) 1
      = some (aConfigE (some FaseE.leTransforma)
        ⟨v.fase, none, ((some (simboloDeValor (vc = 1))) == some SimboloE.v1), v.xored⟩ e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)]
        (simboloDeValor ((vp + vc : ZMod 2) = 1) ::
          (((List.ofFn (xorPonto ac mp)).map simboloDeBit) ++
            (List.replicate ip.val SimboloE.tick ++ (SimboloE.sep :: pi)))) rest
        [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)]) := by
    rw [correrE, passo_proximoTransforma]
    rfl
  have hchain := correrE_comp aEscalonadora (1 + (ip.val + (n + 1)))
    ((i.val + 1) + ((i.val + 1) + ((i.val + 1) + ((i.val + 1) +
      ((n + 1) + ((n + 1) + ((n + 1) + ((n + 1) +
        ((1 + ((ip.val - 1) + ((n + 1) + (n + 2)))) + 1))))))))) _ _ _ h1
    (correrE_comp aEscalonadora (i.val + 1)
      ((i.val + 1) + ((i.val + 1) + ((i.val + 1) +
        ((n + 1) + ((n + 1) + ((n + 1) + ((n + 1) +
          ((1 + ((ip.val - 1) + ((n + 1) + (n + 2)))) + 1)))))))) _ _ _ h2
      (correrE_comp aEscalonadora (i.val + 1)
        ((i.val + 1) + ((i.val + 1) +
          ((n + 1) + ((n + 1) + ((n + 1) + ((n + 1) +
            ((1 + ((ip.val - 1) + ((n + 1) + (n + 2)))) + 1))))))) _ _ _ h3
        (correrE_comp aEscalonadora (i.val + 1)
          ((i.val + 1) +
            ((n + 1) + ((n + 1) + ((n + 1) + ((n + 1) +
              ((1 + ((ip.val - 1) + ((n + 1) + (n + 2)))) + 1)))))) _ _ _ h4
          (correrE_comp aEscalonadora (i.val + 1)
            ((n + 1) + ((n + 1) + ((n + 1) + ((n + 1) +
              ((1 + ((ip.val - 1) + ((n + 1) + (n + 2)))) + 1))))) _ _ _ h5
            (correrE_comp aEscalonadora (n + 1)
              ((n + 1) + ((n + 1) + ((n + 1) +
                ((1 + ((ip.val - 1) + ((n + 1) + (n + 2)))) + 1)))) _ _ _ h6
              (correrE_comp aEscalonadora (n + 1)
                ((n + 1) + ((n + 1) +
                  ((1 + ((ip.val - 1) + ((n + 1) + (n + 2)))) + 1))) _ _ _ h7
                (correrE_comp aEscalonadora (n + 1)
                  ((n + 1) + ((1 + ((ip.val - 1) + ((n + 1) + (n + 2)))) + 1)) _ _ _ h8
                  (correrE_comp aEscalonadora (n + 1)
                    ((1 + ((ip.val - 1) + ((n + 1) + (n + 2)))) + 1) _ _ _ h9
                    (correrE_comp aEscalonadora
                      (1 + ((ip.val - 1) + ((n + 1) + (n + 2)))) 1 _ _ _ h10 s11)))))))))
  simpa [custoTransformaPivoAceso] using hchain

end TGLExt.ACorrecaoDaEscalonadora

#print axioms TGLExt.ACorrecaoDaEscalonadora.bloco_transforma_pivo_apagado
#print axioms TGLExt.ACorrecaoDaEscalonadora.bloco_transforma_pivo_aceso
namespace TGLExt.ACorrecaoDaEscalonadora

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2 TGLExt.ATensaoMinima Turing.TM2.Stmt Turing
open TGLExt.OSolverGF2 TGLExt.AVerificadoraTM2 TGLExt.AMorteEARessurreicao TGLExt.AMaquinaDoEscalonado

/-- [DEF] A transformação exata de um pivô antigo pela nova equação, quando o bit novo está aceso. -/
def transformaPivo {n : ℕ} (ac : Fin n → Bool) (i : Fin n) (vc : ZMod 2)
    (t : (Fin n → Bool) × ZMod 2 × Fin n) :
    (Fin n → Bool) × ZMod 2 × Fin n :=
  if t.1 i then (xorPonto ac t.1, t.2.1 + vc, t.2.2) else t

/-- [DEF] O custo exato de transformar toda a lista de pivôs antigos. -/
def custoCicloTransforma {n : ℕ} (ac : Fin n → Bool) (i : Fin n) (vc : ZMod 2)
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) : ℕ :=
  match R with
  | [] => 0
  | (mp, vp, ip) :: R' =>
    (if mp i then custoTransformaPivoAceso n i.val ip.val
      else custoTransformaPivoApagado n i.val ip.val) + custoCicloTransforma ac i vc R'

/-- [DEF] O estado exato depois de transformar toda a lista de pivôs antigos. -/
def estadoDoCicloTransforma {n : ℕ} (v : EstadoE) (ac : Fin n → Bool) (vc : ZMod 2)
    (i : Fin n) (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) : EstadoE :=
  match R with
  | [] => { v with achou := none }
  | (mp, vp, ip) :: R' =>
    estadoDoCicloTransforma
      (if mp i then
        ⟨v.fase, none, (some (simboloDeValor (vc = 1))) == some SimboloE.v1, v.xored⟩
      else
        ⟨v.fase, none, simboloDeBit (mp i) == SimboloE.b1, v.xored⟩)
      ac vc i R'

/-- ★★★ O ciclo inteiro da transformação dos pivôs antigos: cada entrada invertida sai na
codificação direta, transformada exatamente quando seu bit na posição do pivô novo está aceso. -/
theorem ciclo_da_transformacao {n : ℕ}
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n))
    (ac : Fin n → Bool) (vc : ZMod 2) (i : Fin n)
    (v : EstadoE) (a₀ : Option SimboloE)
    (e sa pi₀ : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.leTransforma) { v with achou := a₀ } e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] pi₀
        (R.flatMap encodePivoInv)
        [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)])
      (custoCicloTransforma ac i vc R + 1)
      = some (aConfigE (some FaseE.transferePivots)
        (estadoDoCicloTransforma v ac vc i R) e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)]
        ((R.map (transformaPivo ac i vc)).reverse.flatMap encodePivo ++ pi₀)
        [] [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)]) := by
  induction R generalizing pi₀ v a₀ with
  | nil =>
    simp only [List.flatMap_nil, List.map_nil, List.reverse_nil,
      custoCicloTransforma, estadoDoCicloTransforma, List.append_nil]
    rw [correrE, passo_leTransforma_vazio]
    rfl
  | cons t R' ih =>
    obtain ⟨mp, vp, ip⟩ := t
    cases hbit : mp i with
    | false =>
      have h1 := bloco_transforma_pivo_apagado mp vp ip ac vc i hbit v a₀ e sa pi₀
        (R'.flatMap encodePivoInv)
      have henc :
          encodePivo (transformaPivo ac i vc (mp, vp, ip)) ++ pi₀ =
            simboloDeValor (vp = 1) :: (((List.ofFn mp).map simboloDeBit) ++
              (List.replicate ip.val SimboloE.tick ++ (SimboloE.sep :: pi₀))) := by
        simp [transformaPivo, hbit, encodePivo, pivNaPilha,
          codificaMascara_eq_map_ofFn, codificaPosicao]
      rw [← henc] at h1
      have h2 := ih
        ⟨v.fase, none, simboloDeBit (mp i) == SimboloE.b1, v.xored⟩ none
        (encodePivo (transformaPivo ac i vc (mp, vp, ip)) ++ pi₀)
      rw [show custoCicloTransforma ac i vc ((mp, vp, ip) :: R') + 1
          = custoTransformaPivoApagado n i.val ip.val +
            (custoCicloTransforma ac i vc R' + 1) from by
        simp [custoCicloTransforma, hbit, Nat.add_assoc]]
      rw [List.flatMap_cons, encodePivoInv_append]
      rw [correrE_comp aEscalonadora (custoTransformaPivoApagado n i.val ip.val)
        (custoCicloTransforma ac i vc R' + 1) _ _ _ h1 h2]
      rw [List.map_cons, List.reverse_cons, List.flatMap_append,
        List.flatMap_singleton, List.append_assoc]
      rw [estadoDoCicloTransforma, hbit]
      simp
    | true =>
      have h1 := bloco_transforma_pivo_aceso mp vp ip ac vc i hbit v a₀ e sa pi₀
        (R'.flatMap encodePivoInv)
      have henc :
          encodePivo (transformaPivo ac i vc (mp, vp, ip)) ++ pi₀ =
            simboloDeValor ((vp + vc : ZMod 2) = 1) ::
              (((List.ofFn (xorPonto ac mp)).map simboloDeBit) ++
                (List.replicate ip.val SimboloE.tick ++ (SimboloE.sep :: pi₀))) := by
        simp [transformaPivo, hbit, encodePivo, pivNaPilha,
          codificaMascara_eq_map_ofFn, codificaPosicao]
      rw [← henc] at h1
      have h2 := ih
        ⟨v.fase, none, (some (simboloDeValor (vc = 1))) == some SimboloE.v1, v.xored⟩ none
        (encodePivo (transformaPivo ac i vc (mp, vp, ip)) ++ pi₀)
      rw [show custoCicloTransforma ac i vc ((mp, vp, ip) :: R') + 1
          = custoTransformaPivoAceso n i.val ip.val +
            (custoCicloTransforma ac i vc R' + 1) from by
        simp [custoCicloTransforma, hbit, Nat.add_assoc]]
      rw [List.flatMap_cons, encodePivoInv_append]
      rw [correrE_comp aEscalonadora (custoTransformaPivoAceso n i.val ip.val)
        (custoCicloTransforma ac i vc R' + 1) _ _ _ h1 h2]
      rw [List.map_cons, List.reverse_cons, List.flatMap_append,
        List.flatMap_singleton, List.append_assoc]
      rw [estadoDoCicloTransforma, hbit]
      simp

#print axioms TGLExt.ACorrecaoDaEscalonadora.transformaPivo
#print axioms TGLExt.ACorrecaoDaEscalonadora.custoCicloTransforma
#print axioms TGLExt.ACorrecaoDaEscalonadora.estadoDoCicloTransforma
#print axioms TGLExt.ACorrecaoDaEscalonadora.ciclo_da_transformacao

end TGLExt.ACorrecaoDaEscalonadora
namespace TGLExt.ACorrecaoDaEscalonadora

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2 TGLExt.ATensaoMinima Turing.TM2.Stmt Turing
open TGLExt.OSolverGF2 TGLExt.AVerificadoraTM2 TGLExt.AMorteEARessurreicao TGLExt.AMaquinaDoEscalonado

-- Proposta mecânica: provas aceitas com o campo auxVal generalizado para `av`.

theorem bloco_transforma_pivo_apagado_av {n : ℕ}
    (mp : Fin n → Bool) (vp : ZMod 2) (ip : Fin n)
    (ac : Fin n → Bool) (vc : ZMod 2) (i : Fin n) (hbit : mp i = false)
    (v : EstadoE) (a₀ : Option SimboloE) (av : List SimboloE)
    (e sa pi rest : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.leTransforma) { v with achou := a₀ } e sa []
        ((List.ofFn ac).map simboloDeBit) av pi
        (SimboloE.sep :: (List.replicate ip.val SimboloE.tick ++
          (((List.ofFn mp).map simboloDeBit).reverse ++ (simboloDeValor (vp = 1) :: rest))))
        [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)])
      (custoTransformaPivoApagado n i.val ip.val)
      = some (aConfigE (some FaseE.leTransforma)
          ⟨v.fase, none, (simboloDeBit (mp i) == SimboloE.b1), v.xored⟩ e sa []
        ((List.ofFn ac).map simboloDeBit) av
        (simboloDeValor (vp = 1) :: (((List.ofFn mp).map simboloDeBit) ++
          (List.replicate ip.val SimboloE.tick ++ (SimboloE.sep :: pi)))) rest
        [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)]) := by
  have hlen : (List.take i.val (List.ofFn mp)).length = i.val := by
    rw [List.length_take, List.length_ofFn]
    exact min_eq_left (Nat.le_of_lt i.isLt)
  have h1 := bloco_leTransforma (List.ofFn mp) ip.val (vp = 1) v a₀ e sa []
    ((List.ofFn ac).map simboloDeBit) av pi rest [] []
    (List.replicate i.val SimboloE.tick) [] [] [] [] []
    ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)] rest
  simp only [List.append_nil, List.length_ofFn] at h1
  have h2 := bloco_refillQ i.val { v with achou := some (simboloDeValor (vp = 1)) }
    e sa [] ((List.ofFn ac).map simboloDeBit) av pi rest
    [] [] [] (List.replicate ip.val SimboloE.tick) ((List.ofFn mp).map simboloDeBit)
    [simboloDeValor (vp = 1)] [] ((List.ofFn ac).map simboloDeBit).reverse []
    [simboloDeValor (vc = 1)]
  simp only [List.append_nil] at h2
  have h3 := bloco_refillQ2 i.val { v with achou := none }
    e sa [] ((List.ofFn ac).map simboloDeBit) av pi rest
    [] (List.replicate i.val SimboloE.tick) [] (List.replicate ip.val SimboloE.tick)
    ((List.ofFn mp).map simboloDeBit) [simboloDeValor (vp = 1)] []
    ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)]
  simp only [List.append_nil] at h3
  have h4 := bloco_testaBitTransforma_pos mp i { v with achou := none }
    e sa [] ((List.ofFn ac).map simboloDeBit) av pi rest []
    (List.replicate i.val SimboloE.tick) [] (List.replicate ip.val SimboloE.tick) []
    [simboloDeValor (vp = 1)] [] ((List.ofFn ac).map simboloDeBit).reverse []
    [simboloDeValor (vc = 1)]
  simp only [List.append_nil] at h4
  have hb5 : (simboloDeBit (mp i) == SimboloE.b1) = false := by
    rw [hbit]
    rfl
  have h5 := bloco_restauraTesta2_apagado ((List.take i.val (List.ofFn mp)).reverse)
    ⟨v.fase, some (simboloDeBit (mp i)),
      (simboloDeBit (mp i) == SimboloE.b1), v.xored⟩ hb5
    e sa ((List.ofFn ac).map simboloDeBit) av pi rest [] []
    (List.replicate i.val SimboloE.tick) [] (List.replicate ip.val SimboloE.tick)
    (simboloDeBit (mp i) :: (((List.ofFn mp).drop (i.val + 1)).map simboloDeBit))
    [simboloDeValor (vp = 1)] [] ((List.ofFn ac).map simboloDeBit).reverse []
    [simboloDeValor (vc = 1)]
  have hmask : ((List.take i.val (List.ofFn mp)).map simboloDeBit) ++
      (simboloDeBit (mp i) :: (((List.ofFn mp).drop (i.val + 1)).map simboloDeBit))
      = (List.ofFn mp).map simboloDeBit := by
    rw [← List.map_cons, ← List.map_append, ← ofFn_split_bool]
  have href : (((List.take i.val (List.ofFn mp)).reverse).map simboloDeBit).reverse
      = (List.take i.val (List.ofFn mp)).map simboloDeBit := by
    rw [List.map_reverse, List.reverse_reverse]
  simp only [List.length_reverse, hlen, List.append_nil] at h5
  rw [href, hmask] at h5
  rw [List.map_reverse] at h5
  have h6 := bloco_pulaTransforma (List.ofFn mp) ip.val (vp = 1)
    ⟨v.fase, none, (simboloDeBit (mp i) == SimboloE.b1), v.xored⟩ none
    e sa ((List.ofFn ac).map simboloDeBit) av pi rest [] []
    (List.replicate i.val SimboloE.tick) [] [] ((List.ofFn ac).map simboloDeBit).reverse []
    [simboloDeValor (vc = 1)]
  simp only [List.length_ofFn] at h6
  have s7 : correrE aEscalonadora
      (aConfigE (some FaseE.proximoTransforma)
        ⟨v.fase, none, (simboloDeBit (mp i) == SimboloE.b1), v.xored⟩ e sa []
        ((List.ofFn ac).map simboloDeBit) av
        (simboloDeValor (vp = 1) :: (((List.ofFn mp).map simboloDeBit) ++
          (List.replicate ip.val SimboloE.tick ++ (SimboloE.sep :: pi)))) rest
        [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)]) 1
      = some (aConfigE (some FaseE.leTransforma)
        ⟨v.fase, none, (simboloDeBit (mp i) == SimboloE.b1), v.xored⟩ e sa []
        ((List.ofFn ac).map simboloDeBit) av
        (simboloDeValor (vp = 1) :: (((List.ofFn mp).map simboloDeBit) ++
          (List.replicate ip.val SimboloE.tick ++ (SimboloE.sep :: pi)))) rest
        [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)]) := by
    rw [correrE, passo_proximoTransforma]
    rfl
  have hchain := correrE_comp aEscalonadora (1 + (ip.val + (n + 1)))
    ((i.val + 1) + ((i.val + 1) + ((i.val + 1) + ((i.val + 1) +
      ((1 + ((ip.val - 1) + ((n + 1) + (n + 2)))) + 1))))) _ _ _ h1
    (correrE_comp aEscalonadora (i.val + 1)
      ((i.val + 1) + ((i.val + 1) + ((i.val + 1) +
        ((1 + ((ip.val - 1) + ((n + 1) + (n + 2)))) + 1)))) _ _ _ h2
      (correrE_comp aEscalonadora (i.val + 1)
        ((i.val + 1) + ((i.val + 1) +
          ((1 + ((ip.val - 1) + ((n + 1) + (n + 2)))) + 1))) _ _ _ h3
        (correrE_comp aEscalonadora (i.val + 1)
          ((i.val + 1) + ((1 + ((ip.val - 1) + ((n + 1) + (n + 2)))) + 1)) _ _ _ h4
          (correrE_comp aEscalonadora (i.val + 1)
            ((1 + ((ip.val - 1) + ((n + 1) + (n + 2)))) + 1) _ _ _ h5
            (correrE_comp aEscalonadora
              (1 + ((ip.val - 1) + ((n + 1) + (n + 2)))) 1 _ _ _ h6 s7)))))
  simpa [custoTransformaPivoApagado] using hchain

theorem bloco_transforma_pivo_aceso_av {n : ℕ}
    (mp : Fin n → Bool) (vp : ZMod 2) (ip : Fin n)
    (ac : Fin n → Bool) (vc : ZMod 2) (i : Fin n) (hbit : mp i = true)
    (v : EstadoE) (a₀ : Option SimboloE) (av : List SimboloE)
    (e sa pi rest : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.leTransforma) { v with achou := a₀ } e sa []
        ((List.ofFn ac).map simboloDeBit) av pi
        (SimboloE.sep :: (List.replicate ip.val SimboloE.tick ++
          (((List.ofFn mp).map simboloDeBit).reverse ++ (simboloDeValor (vp = 1) :: rest))))
        [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)])
      (custoTransformaPivoAceso n i.val ip.val)
      = some (aConfigE (some FaseE.leTransforma)
          ⟨v.fase, none, ((some (simboloDeValor (vc = 1))) == some SimboloE.v1), v.xored⟩ e sa []
        ((List.ofFn ac).map simboloDeBit) av
        (simboloDeValor ((vp + vc : ZMod 2) = 1) ::
          (((List.ofFn (xorPonto ac mp)).map simboloDeBit) ++
            (List.replicate ip.val SimboloE.tick ++ (SimboloE.sep :: pi)))) rest
        [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)]) := by
  have hlen : (List.take i.val (List.ofFn mp)).length = i.val := by
    rw [List.length_take, List.length_ofFn]
    exact min_eq_left (Nat.le_of_lt i.isLt)
  have h1 := bloco_leTransforma (List.ofFn mp) ip.val (vp = 1) v a₀ e sa []
    ((List.ofFn ac).map simboloDeBit) av pi rest [] []
    (List.replicate i.val SimboloE.tick) [] [] [] [] []
    ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)] rest
  simp only [List.append_nil, List.length_ofFn] at h1
  have h2 := bloco_refillQ i.val { v with achou := some (simboloDeValor (vp = 1)) }
    e sa [] ((List.ofFn ac).map simboloDeBit) av pi rest
    [] [] [] (List.replicate ip.val SimboloE.tick) ((List.ofFn mp).map simboloDeBit)
    [simboloDeValor (vp = 1)] [] ((List.ofFn ac).map simboloDeBit).reverse []
    [simboloDeValor (vc = 1)]
  simp only [List.append_nil] at h2
  have h3 := bloco_refillQ2 i.val { v with achou := none }
    e sa [] ((List.ofFn ac).map simboloDeBit) av pi rest
    [] (List.replicate i.val SimboloE.tick) [] (List.replicate ip.val SimboloE.tick)
    ((List.ofFn mp).map simboloDeBit) [simboloDeValor (vp = 1)] []
    ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)]
  simp only [List.append_nil] at h3
  have h4 := bloco_testaBitTransforma_pos mp i { v with achou := none }
    e sa [] ((List.ofFn ac).map simboloDeBit) av pi rest []
    (List.replicate i.val SimboloE.tick) [] (List.replicate ip.val SimboloE.tick) []
    [simboloDeValor (vp = 1)] [] ((List.ofFn ac).map simboloDeBit).reverse []
    [simboloDeValor (vc = 1)]
  simp only [List.append_nil] at h4
  have hb5 : (simboloDeBit (mp i) == SimboloE.b1) = true := by
    rw [hbit]
    rfl
  have h5 := bloco_restauraTesta2_aceso ((List.take i.val (List.ofFn mp)).reverse)
    ⟨v.fase, some (simboloDeBit (mp i)),
      (simboloDeBit (mp i) == SimboloE.b1), v.xored⟩ hb5
    e sa ((List.ofFn ac).map simboloDeBit) av pi rest [] []
    (List.replicate i.val SimboloE.tick) [] (List.replicate ip.val SimboloE.tick)
    (simboloDeBit (mp i) :: (((List.ofFn mp).drop (i.val + 1)).map simboloDeBit))
    [simboloDeValor (vp = 1)] [] ((List.ofFn ac).map simboloDeBit).reverse []
    [simboloDeValor (vc = 1)]
  have hmask : ((List.take i.val (List.ofFn mp)).map simboloDeBit) ++
      (simboloDeBit (mp i) :: (((List.ofFn mp).drop (i.val + 1)).map simboloDeBit))
      = (List.ofFn mp).map simboloDeBit := by
    rw [← List.map_cons, ← List.map_append, ← ofFn_split_bool]
  have href : (((List.take i.val (List.ofFn mp)).reverse).map simboloDeBit).reverse
      = (List.take i.val (List.ofFn mp)).map simboloDeBit := by
    rw [List.map_reverse, List.reverse_reverse]
  simp only [List.length_reverse, hlen, List.append_nil] at h5
  rw [href, hmask] at h5
  rw [List.map_reverse] at h5
  have hlenmp : (List.ofFn mp).length = (List.ofFn ac).length := by
    rw [List.length_ofFn, List.length_ofFn]
  have h6 := bloco_xorTransforma (List.ofFn ac) (List.ofFn mp) hlenmp
    ⟨v.fase, none, (simboloDeBit (mp i) == SimboloE.b1), v.xored⟩
    e sa [] av pi rest [] []
    (List.replicate i.val SimboloE.tick) [] (List.replicate ip.val SimboloE.tick) []
    [simboloDeValor (vp = 1)] ((List.ofFn ac).map simboloDeBit).reverse []
    [simboloDeValor (vc = 1)]
  simp only [List.append_nil, List.length_ofFn] at h6
  rw [xorBits_ofFn, TGLExt.AInvarianciaDaLeitura.xorPonto_com mp ac] at h6
  have h7 := bloco_restauraXor2 ((List.ofFn (xorPonto ac mp)).reverse) (vc = 1) (vp = 1)
    ⟨v.fase, none, bitDoUltimoPivo (simboloDeBit (mp i) == SimboloE.b1) (List.ofFn ac), v.xored⟩
    e sa [] av pi rest [] []
    (List.replicate i.val SimboloE.tick) [] (List.replicate ip.val SimboloE.tick) [] [] []
    ((List.ofFn ac).map simboloDeBit).reverse [] []
  simp only [List.map_reverse, List.reverse_reverse, List.length_reverse, List.length_ofFn,
    List.append_nil] at h7
  rw [simboloDeValor_zmod2 vp vc] at h7
  have h8 := bloco_refillAuxM (List.ofFn ac).reverse
    ⟨v.fase, some (simboloDeValor (vp = 1)),
      ((some (simboloDeValor (vc = 1))) == some SimboloE.v1), v.xored⟩
    e sa [] [] av pi rest [] []
    (List.replicate i.val SimboloE.tick) [] (List.replicate ip.val SimboloE.tick)
    ((List.ofFn (xorPonto ac mp)).map simboloDeBit)
    [simboloDeValor ((vp + vc : ZMod 2) = 1)] [] [] [simboloDeValor (vc = 1)]
  simp only [List.map_reverse, List.reverse_reverse, List.length_reverse, List.length_ofFn,
    List.append_nil] at h8
  have h9 := bloco_refillAuxM2 (List.ofFn ac)
    ⟨v.fase, none, ((some (simboloDeValor (vc = 1))) == some SimboloE.v1), v.xored⟩
    e sa [] ((List.ofFn ac).map simboloDeBit) av pi rest [] []
    (List.replicate i.val SimboloE.tick) [] (List.replicate ip.val SimboloE.tick)
    ((List.ofFn (xorPonto ac mp)).map simboloDeBit)
    [simboloDeValor ((vp + vc : ZMod 2) = 1)] [] [] [simboloDeValor (vc = 1)]
  simp only [List.length_ofFn, List.append_nil] at h9
  have h10 := bloco_pulaTransforma (List.ofFn (xorPonto ac mp)) ip.val
    ((vp + vc : ZMod 2) = 1)
    ⟨v.fase, none, ((some (simboloDeValor (vc = 1))) == some SimboloE.v1), v.xored⟩ none
    e sa ((List.ofFn ac).map simboloDeBit) av pi rest [] []
    (List.replicate i.val SimboloE.tick) [] [] ((List.ofFn ac).map simboloDeBit).reverse []
    [simboloDeValor (vc = 1)]
  simp only [List.length_ofFn] at h10
  have s11 : correrE aEscalonadora
      (aConfigE (some FaseE.proximoTransforma)
        ⟨v.fase, none, ((some (simboloDeValor (vc = 1))) == some SimboloE.v1), v.xored⟩ e sa []
        ((List.ofFn ac).map simboloDeBit) av
        (simboloDeValor ((vp + vc : ZMod 2) = 1) ::
          (((List.ofFn (xorPonto ac mp)).map simboloDeBit) ++
            (List.replicate ip.val SimboloE.tick ++ (SimboloE.sep :: pi)))) rest
        [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)]) 1
      = some (aConfigE (some FaseE.leTransforma)
        ⟨v.fase, none, ((some (simboloDeValor (vc = 1))) == some SimboloE.v1), v.xored⟩ e sa []
        ((List.ofFn ac).map simboloDeBit) av
        (simboloDeValor ((vp + vc : ZMod 2) = 1) ::
          (((List.ofFn (xorPonto ac mp)).map simboloDeBit) ++
            (List.replicate ip.val SimboloE.tick ++ (SimboloE.sep :: pi)))) rest
        [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)]) := by
    rw [correrE, passo_proximoTransforma]
    rfl
  have hchain := correrE_comp aEscalonadora (1 + (ip.val + (n + 1)))
    ((i.val + 1) + ((i.val + 1) + ((i.val + 1) + ((i.val + 1) +
      ((n + 1) + ((n + 1) + ((n + 1) + ((n + 1) +
        ((1 + ((ip.val - 1) + ((n + 1) + (n + 2)))) + 1))))))))) _ _ _ h1
    (correrE_comp aEscalonadora (i.val + 1)
      ((i.val + 1) + ((i.val + 1) + ((i.val + 1) +
        ((n + 1) + ((n + 1) + ((n + 1) + ((n + 1) +
          ((1 + ((ip.val - 1) + ((n + 1) + (n + 2)))) + 1)))))))) _ _ _ h2
      (correrE_comp aEscalonadora (i.val + 1)
        ((i.val + 1) + ((i.val + 1) +
          ((n + 1) + ((n + 1) + ((n + 1) + ((n + 1) +
            ((1 + ((ip.val - 1) + ((n + 1) + (n + 2)))) + 1))))))) _ _ _ h3
        (correrE_comp aEscalonadora (i.val + 1)
          ((i.val + 1) +
            ((n + 1) + ((n + 1) + ((n + 1) + ((n + 1) +
              ((1 + ((ip.val - 1) + ((n + 1) + (n + 2)))) + 1)))))) _ _ _ h4
          (correrE_comp aEscalonadora (i.val + 1)
            ((n + 1) + ((n + 1) + ((n + 1) + ((n + 1) +
              ((1 + ((ip.val - 1) + ((n + 1) + (n + 2)))) + 1))))) _ _ _ h5
            (correrE_comp aEscalonadora (n + 1)
              ((n + 1) + ((n + 1) + ((n + 1) +
                ((1 + ((ip.val - 1) + ((n + 1) + (n + 2)))) + 1)))) _ _ _ h6
              (correrE_comp aEscalonadora (n + 1)
                ((n + 1) + ((n + 1) +
                  ((1 + ((ip.val - 1) + ((n + 1) + (n + 2)))) + 1))) _ _ _ h7
                (correrE_comp aEscalonadora (n + 1)
                  ((n + 1) + ((1 + ((ip.val - 1) + ((n + 1) + (n + 2)))) + 1)) _ _ _ h8
                  (correrE_comp aEscalonadora (n + 1)
                    ((1 + ((ip.val - 1) + ((n + 1) + (n + 2)))) + 1) _ _ _ h9
                    (correrE_comp aEscalonadora
                      (1 + ((ip.val - 1) + ((n + 1) + (n + 2)))) 1 _ _ _ h10 s11)))))))))
  simpa [custoTransformaPivoAceso] using hchain

theorem ciclo_da_transformacao_av {n : ℕ}
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n))
    (ac : Fin n → Bool) (vc : ZMod 2) (i : Fin n)
    (v : EstadoE) (a₀ : Option SimboloE) (av : List SimboloE)
    (e sa pi₀ : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.leTransforma) { v with achou := a₀ } e sa []
        ((List.ofFn ac).map simboloDeBit) av pi₀
        (R.flatMap encodePivoInv)
        [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)])
      (custoCicloTransforma ac i vc R + 1)
      = some (aConfigE (some FaseE.transferePivots)
        (estadoDoCicloTransforma v ac vc i R) e sa []
        ((List.ofFn ac).map simboloDeBit) av
        ((R.map (transformaPivo ac i vc)).reverse.flatMap encodePivo ++ pi₀)
        [] [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)]) := by
  induction R generalizing pi₀ v a₀ with
  | nil =>
    simp only [List.flatMap_nil, List.map_nil, List.reverse_nil,
      custoCicloTransforma, estadoDoCicloTransforma, List.append_nil]
    rw [correrE, passo_leTransforma_vazio]
    rfl
  | cons t R' ih =>
    obtain ⟨mp, vp, ip⟩ := t
    cases hbit : mp i with
    | false =>
      have h1 := bloco_transforma_pivo_apagado_av mp vp ip ac vc i hbit v a₀ av e sa pi₀
        (R'.flatMap encodePivoInv)
      have henc :
          encodePivo (transformaPivo ac i vc (mp, vp, ip)) ++ pi₀ =
            simboloDeValor (vp = 1) :: (((List.ofFn mp).map simboloDeBit) ++
              (List.replicate ip.val SimboloE.tick ++ (SimboloE.sep :: pi₀))) := by
        simp [transformaPivo, hbit, encodePivo, pivNaPilha,
          codificaMascara_eq_map_ofFn, codificaPosicao]
      rw [← henc] at h1
      have h2 := ih
        ⟨v.fase, none, simboloDeBit (mp i) == SimboloE.b1, v.xored⟩ none
        (encodePivo (transformaPivo ac i vc (mp, vp, ip)) ++ pi₀)
      rw [show custoCicloTransforma ac i vc ((mp, vp, ip) :: R') + 1
          = custoTransformaPivoApagado n i.val ip.val +
            (custoCicloTransforma ac i vc R' + 1) from by
        simp [custoCicloTransforma, hbit, Nat.add_assoc]]
      rw [List.flatMap_cons, encodePivoInv_append]
      rw [correrE_comp aEscalonadora (custoTransformaPivoApagado n i.val ip.val)
        (custoCicloTransforma ac i vc R' + 1) _ _ _ h1 h2]
      rw [List.map_cons, List.reverse_cons, List.flatMap_append,
        List.flatMap_singleton, List.append_assoc]
      rw [estadoDoCicloTransforma, hbit]
      simp
    | true =>
      have h1 := bloco_transforma_pivo_aceso_av mp vp ip ac vc i hbit v a₀ av e sa pi₀
        (R'.flatMap encodePivoInv)
      have henc :
          encodePivo (transformaPivo ac i vc (mp, vp, ip)) ++ pi₀ =
            simboloDeValor ((vp + vc : ZMod 2) = 1) ::
              (((List.ofFn (xorPonto ac mp)).map simboloDeBit) ++
                (List.replicate ip.val SimboloE.tick ++ (SimboloE.sep :: pi₀))) := by
        simp [transformaPivo, hbit, encodePivo, pivNaPilha,
          codificaMascara_eq_map_ofFn, codificaPosicao]
      rw [← henc] at h1
      have h2 := ih
        ⟨v.fase, none, (some (simboloDeValor (vc = 1))) == some SimboloE.v1, v.xored⟩ none
        (encodePivo (transformaPivo ac i vc (mp, vp, ip)) ++ pi₀)
      rw [show custoCicloTransforma ac i vc ((mp, vp, ip) :: R') + 1
          = custoTransformaPivoAceso n i.val ip.val +
            (custoCicloTransforma ac i vc R' + 1) from by
        simp [custoCicloTransforma, hbit, Nat.add_assoc]]
      rw [List.flatMap_cons, encodePivoInv_append]
      rw [correrE_comp aEscalonadora (custoTransformaPivoAceso n i.val ip.val)
        (custoCicloTransforma ac i vc R' + 1) _ _ _ h1 h2]
      rw [List.map_cons, List.reverse_cons, List.flatMap_append,
        List.flatMap_singleton, List.append_assoc]
      rw [estadoDoCicloTransforma, hbit]
      simp

def custoRamoDecideSome {n : ℕ} (ac : Fin n → Bool) (i : Fin n) (vc : ZMod 2)
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) : ℕ :=
  i.val + 1 + (i.val + 1) + 1 + (n + (i.val + 1)) + (n + 1) + (n + 1)
    + (custoCicloTransforma ac i vc R + 1) + 2 + (i.val + (n + (1 + (n + 1))))

def custoRamoDecideNone {n : ℕ} (ac : Fin n → Bool)
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) : ℕ :=
  3 * n + (R.flatMap encodePivoInv).length + 3

/-- A variante terminal do laço de decisão: consome somente `b0`, até a máscara vazia. -/
theorem laco_decidePivo_b0_ate_vazio (u : ℕ)
    (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.decidePivo) { v with achou := a₀ } e sa tr
        (List.replicate u SimboloE.b0) av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      u
      = some (aConfigE (some FaseE.decidePivo)
          { v with achou := achouApos (List.replicate u SimboloE.b0) a₀ } e sa
          (List.replicate u SimboloE.b0 ++ tr) [] av pi ap
          (List.replicate u SimboloE.tick ++ c) q pq q2 tb pm pv apm mr am2 vr) := by
  induction u generalizing a₀ tr c with
  | zero =>
    simp only [List.replicate_zero, List.nil_append, achouApos]
    rfl
  | succ u' ih =>
    conv_lhs =>
      rw [List.replicate_succ]
    rw [correrE,
      passo_decidePivo_b0 { v with achou := a₀ } e sa tr
        (List.replicate u' SimboloE.b0) av pi ap c q pq q2 tb pm pv apm mr am2 vr]
    simp only
    rw [show achouApos (List.replicate (u' + 1) SimboloE.b0) a₀
        = achouApos (List.replicate u' SimboloE.b0) (some SimboloE.b0) from
      by
        rw [show u' + 1 = Nat.succ u' by omega, List.replicate_succ]
        exact achouApos_cons _ _ _]
    rw [replicate_append_cons u' SimboloE.b0 tr]
    rw [replicate_append_cons u' SimboloE.tick c]
    exact ih (some SimboloE.b0) (SimboloE.b0 :: tr) (SimboloE.tick :: c)

theorem estadoDoCicloTransforma_achou_none {n : ℕ}
    (v : EstadoE) (ac : Fin n → Bool) (vc : ZMod 2) (i : Fin n)
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) :
    (estadoDoCicloTransforma v ac vc i R).achou = none := by
  induction R generalizing v with
  | nil => rfl
  | cons t R' ih =>
    obtain ⟨mp, vp, ip⟩ := t
    simp only [estadoDoCicloTransforma]
    exact ih _

theorem estadoE_update_achou_none_eq_self (v : EstadoE) (h : v.achou = none) :
    { v with achou := none } = v := by
  cases v with
  | mk fase achou bitT xored =>
    simp only [EstadoE.achou] at h
    subst achou
    rfl

theorem ramo_decidePivo_some {n : ℕ}
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n))
    (ac : Fin n → Bool) (vc : ZMod 2) (i : Fin n)
    (hp : bitPivo ac = some i)
    (v : EstadoE) (a₀ : Option SimboloE) (e sa : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.decidePivo) { v with achou := a₀ } e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] []
        (R.flatMap encodePivoInv)
        [] [] [] [] [] [] [] [] [] [] [])
      (custoRamoDecideSome ac i vc R)
      = some (aConfigE (some FaseE.leEquacao) (estadoDoCicloTransforma v ac vc i R) e sa [] [] []
        (encodePivo (ac, vc, i) ++
          ((R.map (transformaPivo ac i vc)).reverse.flatMap encodePivo))
        [] [] [] [] [] [] [] [] [] [] [] []) := by
  obtain ⟨hi, hminimal⟩ :=
    (TGLExt.OSolverGF2_Parte4.bitPivo_iff ac i).mp hp
  have hbefore : ∀ j : Fin n, j < i → ac j = false := by
    intro j hj
    by_contra hfalse
    have hjtrue : ac j = true := by
      cases h : ac j <;> simp_all
    have hle := hminimal j hjtrue
    omega
  have hp_bridge := bitPivo_da_primeira_posicao_acesa ac i hi hbefore
  have hi_bridge :=
    ((TGLExt.OSolverGF2_Parte4.bitPivo_iff ac i).mp hp_bridge).1
  have htake : List.take i.val (List.ofFn ac) = List.replicate i.val false := by
    apply List.ext_get
    · simp [List.length_take, List.length_ofFn, Nat.le_of_lt i.isLt]
    · intro k hk₁ hk₂
      have hk : k < i.val := by
        simpa [List.length_take, List.length_ofFn, Nat.le_of_lt i.isLt] using hk₁
      have hk_n : k < n := Nat.lt_trans hk i.isLt
      simpa only [List.get_eq_getElem, List.getElem_take, List.getElem_ofFn,
        List.getElem_replicate] using (hbefore ⟨k, hk_n⟩ (by exact hk))
  have hmask : (List.ofFn ac).map simboloDeBit =
      List.replicate i.val SimboloE.b0 ++
        (SimboloE.b1 :: ((List.ofFn ac).drop (i.val + 1)).map simboloDeBit) := by
    have hsplit := congrArg (List.map simboloDeBit) (ofFn_split_bool ac i)
    simpa [List.map_append, htake, hi_bridge, simboloDeBit] using hsplit
  have h1 := laco_decidePivo_b0
    (u := i.val) (v := v) (a₀ := a₀) (e := e) (sa := sa) (tr := [])
    (av := [simboloDeValor (vc = 1)]) (pi := []) (ap := R.flatMap encodePivoInv)
    (c := []) (q := []) (pq := []) (q2 := []) (tb := []) (pm := []) (pv := [])
    (apm := []) (mr := []) (am2 := []) (vr := [])
    (rest := ((List.ofFn ac).drop (i.val + 1)).map simboloDeBit)
  rw [← hmask] at h1
  simp only [List.append_nil] at h1
  have h2 := bloco_decidePivo_b1
    (v := v) (a₀ := achouApos (List.replicate i.val SimboloE.b0) a₀)
    (e := e) (sa := sa) (tr := List.replicate i.val SimboloE.b0)
    (av := [simboloDeValor (vc = 1)]) (pi := []) (ap := R.flatMap encodePivoInv)
    (c := List.replicate i.val SimboloE.tick) (q := []) (pq := []) (q2 := [])
    (tb := []) (pm := []) (pv := []) (apm := []) (mr := []) (am2 := []) (vr := [])
    (rest := ((List.ofFn ac).drop (i.val + 1)).map simboloDeBit)
  have h3 := bloco_restauraDecide
    (u := i.val) (v := v) (a₀ := some SimboloE.b1) (e := e) (sa := sa)
    (am := SimboloE.b1 :: ((List.ofFn ac).drop (i.val + 1)).map simboloDeBit)
    (av := [simboloDeValor (vc = 1)]) (pi := []) (ap := R.flatMap encodePivoInv)
    (c := List.replicate i.val SimboloE.tick) (q := []) (pq := []) (q2 := [])
    (tb := []) (pm := []) (pv := []) (apm := []) (mr := []) (am2 := []) (vr := [])
  rw [← hmask] at h3
  have h4 : correrE aEscalonadora
      (aConfigE (some FaseE.inserePivo) { v with achou := none } e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] []
        (R.flatMap encodePivoInv) (List.replicate i.val SimboloE.tick)
        [] [] [] [] [] [] [] [] [] []) 1
      = some (aConfigE (some FaseE.restauraInsere) { v with achou := none } e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] []
        (R.flatMap encodePivoInv) (List.replicate i.val SimboloE.tick)
        [] [] [] [] [] [] [] [] [] []) := by
    rw [correrE, passo_inserePivo
      (v := { v with achou := none }) (e := e) (sa := sa) (tr := [])
      (am := (List.ofFn ac).map simboloDeBit) (av := [simboloDeValor (vc = 1)])
      (pi := []) (ap := R.flatMap encodePivoInv)
      (c := List.replicate i.val SimboloE.tick) (q := []) (pq := []) (q2 := [])
      (tb := []) (pm := []) (pv := []) (apm := []) (mr := []) (am2 := []) (vr := [])]
    rfl
  have h5 := bloco_restauraInsere
    (w := List.ofFn ac) (u := i.val) (x := (vc = 1)) (v := v) (a₀ := none)
    (e := e) (sa := sa) (tr := []) (av := []) (pi := [])
    (ap := R.flatMap encodePivoInv) (c := List.replicate i.val SimboloE.tick)
    (q := []) (pq := []) (q2 := []) (tb := []) (pm := []) (pv := [])
    (apm := []) (mr := []) (am2 := []) (vr := [])
  simp only [List.append_nil, List.length_ofFn] at h5
  have h6 := bloco_restauraAuxM
    (w := (List.ofFn ac).reverse) (v := v)
    (a₀ := some (simboloDeValor (vc = 1))) (e := e) (sa := sa)
    (tr := []) (am := []) (av := []) (pi := []) (ap := R.flatMap encodePivoInv)
    (c := []) (q := []) (pq := List.replicate i.val SimboloE.tick) (q2 := [])
    (tb := []) (pm := []) (pv := []) (apm := []) (am2 := [])
    (vr := [simboloDeValor (vc = 1)])
  simp only [List.map_reverse, List.reverse_reverse, List.length_reverse,
    List.length_ofFn, List.append_nil] at h6
  have h7 := bloco_restauraAuxM2
    (w := List.ofFn ac) (v := v) (a₀ := none) (e := e) (sa := sa)
    (tr := []) (am := (List.ofFn ac).map simboloDeBit) (av := []) (pi := [])
    (ap := R.flatMap encodePivoInv) (c := []) (q := [])
    (pq := List.replicate i.val SimboloE.tick) (q2 := []) (tb := [])
    (pm := []) (pv := []) (apm := []) (mr := [])
    (vr := [simboloDeValor (vc = 1)])
  simp only [List.length_ofFn, List.append_nil] at h7
  have h8 := ciclo_da_transformacao_av
    (R := R) (ac := ac) (vc := vc) (i := i) (v := v) (a₀ := none) (av := [])
    (e := e) (sa := sa) (pi₀ := [])
  simp only [List.append_nil] at h8
  have h9 := bloco_transferePivots_insereFinal
    (v := estadoDoCicloTransforma v ac vc i R) (e := e) (sa := sa) (tr := [])
    (am := (List.ofFn ac).map simboloDeBit) (av := [])
    (pi := (R.map (transformaPivo ac i vc)).reverse.flatMap encodePivo)
    (ap := []) (c := []) (q := []) (pq := List.replicate i.val SimboloE.tick)
    (q2 := []) (tb := []) (pm := []) (pv := []) (apm := [])
    (mr := ((List.ofFn ac).map simboloDeBit).reverse) (am2 := [])
    (vr := [simboloDeValor (vc = 1)])
  have hsachou := estadoDoCicloTransforma_achou_none v ac vc i R
  have hsupdate := estadoE_update_achou_none_eq_self
    (estadoDoCicloTransforma v ac vc i R) hsachou
  have h10 := bloco_drenaInsereFinal
    (w := List.ofFn ac) (u := i.val) (y := (vc = 1))
    (l := (List.ofFn ac).map simboloDeBit)
    (v := estadoDoCicloTransforma v ac vc i R) (a₀ := none)
    (e := e) (sa := sa) (tr := []) (av := [])
    (pi := SimboloE.sep ::
      ((R.map (transformaPivo ac i vc)).reverse.flatMap encodePivo))
    (ap := []) (c := []) (q := []) (q2 := []) (tb := []) (pm := [])
    (pv := []) (apm := []) (am2 := [])
  simp only [List.length_ofFn, List.length_map] at h10
  rw [hsupdate] at h10
  have henc : encodePivo (ac, vc, i) ++
      ((R.map (transformaPivo ac i vc)).reverse.flatMap encodePivo) =
      simboloDeValor (vc = 1) :: (((List.ofFn ac).map simboloDeBit) ++
        (List.replicate i.val SimboloE.tick ++ (SimboloE.sep ::
          ((R.map (transformaPivo ac i vc)).reverse.flatMap encodePivo)))) := by
    simp [encodePivo, pivNaPilha, codificaMascara_eq_map_ofFn, codificaPosicao]
  rw [← henc] at h10
  have h12 := correrE_comp aEscalonadora i.val 1 _ _ _ h1 h2
  have h123 := correrE_comp aEscalonadora (i.val + 1) (i.val + 1) _ _ _ h12 h3
  have h1234 := correrE_comp aEscalonadora
    ((i.val + 1) + (i.val + 1)) 1 _ _ _ h123 h4
  have h12345 := correrE_comp aEscalonadora
    (((i.val + 1) + (i.val + 1)) + 1) (n + (i.val + 1)) _ _ _ h1234 h5
  have h123456 := correrE_comp aEscalonadora
    ((((i.val + 1) + (i.val + 1)) + 1) + (n + (i.val + 1))) (n + 1)
    _ _ _ h12345 h6
  have h1234567 := correrE_comp aEscalonadora
    (((((i.val + 1) + (i.val + 1)) + 1) + (n + (i.val + 1))) + (n + 1))
    (n + 1) _ _ _ h123456 h7
  have h12345678 := correrE_comp aEscalonadora
    ((((((i.val + 1) + (i.val + 1)) + 1) + (n + (i.val + 1))) + (n + 1)) +
      (n + 1)) (custoCicloTransforma ac i vc R + 1) _ _ _ h1234567 h8
  have h123456789 := correrE_comp aEscalonadora
    (((((((i.val + 1) + (i.val + 1)) + 1) + (n + (i.val + 1))) + (n + 1)) +
      (n + 1)) + (custoCicloTransforma ac i vc R + 1)) 2 _ _ _ h12345678 h9
  have hchain := correrE_comp aEscalonadora
    ((((((((i.val + 1) + (i.val + 1)) + 1) + (n + (i.val + 1))) + (n + 1)) +
      (n + 1)) + (custoCicloTransforma ac i vc R + 1)) + 2)
    (i.val + (n + (1 + (n + 1)))) _ _ _ h123456789 h10
  simpa [custoRamoDecideSome, Nat.add_assoc] using hchain

theorem ramo_decidePivo_none {n : ℕ}
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n))
    (ac : Fin n → Bool) (vc : ZMod 2)
    (hp : bitPivo ac = none)
    (v : EstadoE) (a₀ : Option SimboloE) (e sa : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.decidePivo) { v with achou := a₀ } e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] []
        (R.flatMap encodePivoInv)
        [] [] [] [] [] [] [] [] [] [] [])
      (custoRamoDecideNone ac R)
      = some (aConfigE (some FaseE.leEquacao) { v with achou := none } e sa [] [] []
        ((R.flatMap encodePivoInv).reverse)
        [] [] [] [] [] [] [] [] [] [] [] []) := by
  have hall : ∀ j : Fin n, ac j = false := by
    intro j
    cases hj : ac j with
    | false => rfl
    | true =>
      have hne : ((Finset.univ : Finset (Fin n)).filter
          fun k => ac k = true).Nonempty := ⟨j, by simp [hj]⟩
      unfold bitPivo at hp
      rw [dif_pos hne] at hp
      simp at hp
  have hp_bridge : bitPivo ac = none :=
    bitPivo_de_nenhuma_posicao_acesa ac hall
  have hp_agrees : hp = hp_bridge := Subsingleton.elim _ _
  have hp_checked : bitPivo ac = none := hp_bridge
  have hac : ac = fun _ => false := funext hall
  have hmask : (List.ofFn ac).map simboloDeBit =
      List.replicate n SimboloE.b0 := by
    rw [hac]
    simp only [List.ofFn_const, List.map_replicate]
    rfl
  have h1 := laco_decidePivo_b0_ate_vazio
    (u := n) (v := v) (a₀ := a₀) (e := e) (sa := sa) (tr := [])
    (av := [simboloDeValor (vc = 1)]) (pi := []) (ap := R.flatMap encodePivoInv)
    (c := []) (q := []) (pq := []) (q2 := []) (tb := []) (pm := []) (pv := [])
    (apm := []) (mr := []) (am2 := []) (vr := [])
  simp only [List.append_nil] at h1
  have h2 := bloco_decidePivo_vazio
    (v := v) (a₀ := achouApos (List.replicate n SimboloE.b0) a₀)
    (e := e) (sa := sa) (tr := List.replicate n SimboloE.b0)
    (av := [simboloDeValor (vc = 1)]) (pi := []) (ap := R.flatMap encodePivoInv)
    (c := List.replicate n SimboloE.tick) (q := []) (pq := []) (q2 := [])
    (tb := []) (pm := []) (pv := []) (apm := []) (mr := []) (am2 := []) (vr := [])
  have h3 := bloco_descarta
    (tr := List.replicate n SimboloE.b0) (u := n) (x := (vc = 1))
    (l := R.flatMap encodePivoInv) (v := v) (a₀ := none) (e := e) (sa := sa)
    (am := []) (pi := []) (q := []) (pq := []) (q2 := []) (tb := []) (pm := [])
    (pv := []) (apm := []) (mr := []) (am2 := []) (vr := [])
  simp only [List.length_replicate, List.append_nil] at h3
  have h12 := correrE_comp aEscalonadora n 1 _ _ _ h1 h2
  have hchain := correrE_comp aEscalonadora (n + 1)
    (n + (n + (1 + ((R.flatMap encodePivoInv).length + 1)))) _ _ _ h12 h3
  have hcost : custoRamoDecideNone ac R =
      (n + 1) + (n + (n + (1 + ((R.flatMap encodePivoInv).length + 1)))) := by
    unfold custoRamoDecideNone
    omega
  rw [hcost, hmask]
  exact hchain

#print axioms TGLExt.ACorrecaoDaEscalonadora.bloco_transforma_pivo_apagado_av
#print axioms TGLExt.ACorrecaoDaEscalonadora.bloco_transforma_pivo_aceso_av
#print axioms TGLExt.ACorrecaoDaEscalonadora.ciclo_da_transformacao_av
#print axioms TGLExt.ACorrecaoDaEscalonadora.custoRamoDecideSome
#print axioms TGLExt.ACorrecaoDaEscalonadora.custoRamoDecideNone
#print axioms TGLExt.ACorrecaoDaEscalonadora.laco_decidePivo_b0_ate_vazio
#print axioms TGLExt.ACorrecaoDaEscalonadora.ramo_decidePivo_some
#print axioms TGLExt.ACorrecaoDaEscalonadora.ramo_decidePivo_none

end TGLExt.ACorrecaoDaEscalonadora

namespace TGLExt.ACorrecaoDaEscalonadora

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2 TGLExt.ATensaoMinima Turing.TM2.Stmt Turing
open TGLExt.OSolverGF2 TGLExt.AVerificadoraTM2 TGLExt.AMorteEARessurreicao TGLExt.AMaquinaDoEscalonado

theorem encodePivoInv_eq_reverse {n : ℕ}
    (t : (Fin n → Bool) × ZMod 2 × Fin n) :
    encodePivoInv t = (encodePivo t).reverse := by
  simp [encodePivoInv, encodePivo, pivNaPilha, codificaMascara_eq_map_ofFn,
    codificaPosicao, List.reverse_append]

theorem reverse_flatMap_encodePivoInv {n : ℕ}
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) :
    (R.reverse.flatMap encodePivoInv).reverse = R.flatMap encodePivo := by
  induction R with
  | nil => rfl
  | cons t R ih =>
      simp [List.flatMap_append, encodePivoInv_eq_reverse, ih]

theorem map_reverse_reverse_anotado {α β : Type} (R : List α) (f : α → β) :
    (R.reverse.map f).reverse = R.map f := by
  simp

theorem decodificaPivots_flatMap_encodePivo {n : ℕ}
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) :
    decodificaPivots (R.flatMap encodePivo) = R.map (fun t => (t.1, t.2.1)) := by
  have aux : ∀ (Q : List ((Fin n → Bool) × ZMod 2 × Fin n)) (k : ℕ),
      decodificaPivotsAux ((Q.flatMap encodePivo).length + k) (Q.flatMap encodePivo) =
        Q.map (fun t => (t.1, t.2.1)) := by
    intro Q
    induction Q with
    | nil =>
        intro k
        cases k <;> rfl
    | cons t Q ih =>
        intro k
        obtain ⟨mp, vp, ip⟩ := t
        have hmask :
            (fun j : Fin n =>
              decide ((((List.ofFn mp).map simboloDeBit) ++
                (List.replicate ip.val SimboloE.tick ++
                  (SimboloE.sep :: Q.flatMap encodePivo)))[j.val]? = some SimboloE.b1)) = mp := by
          funext j
          rw [List.getElem?_append_left]
          · rw [List.getElem?_map, List.getElem?_ofFn]
            cases h : mp j <;> simp [h, simboloDeBit]
          · simp [j.isLt]
        have hdrop :
            (((((List.ofFn mp).map simboloDeBit) ++
                (List.replicate ip.val SimboloE.tick ++
                  (SimboloE.sep :: Q.flatMap encodePivo))).drop n).dropWhile
                    (fun s => s = SimboloE.tick)).drop 1 = Q.flatMap encodePivo := by
          rw [show (((List.ofFn mp).map simboloDeBit) ++
                (List.replicate ip.val SimboloE.tick ++
                  (SimboloE.sep :: Q.flatMap encodePivo))).drop n =
              List.replicate ip.val SimboloE.tick ++
                (SimboloE.sep :: Q.flatMap encodePivo) from by
            simpa using List.drop_append_length ((List.ofFn mp).map simboloDeBit)
              (List.replicate ip.val SimboloE.tick ++
                (SimboloE.sep :: Q.flatMap encodePivo))]
          simp
        simp only [List.flatMap_cons, encodePivo, pivNaPilha,
          codificaMascara_eq_map_ofFn, codificaPosicao, List.length_append,
          List.length_cons, List.length_map, List.length_ofFn,
          List.length_replicate, List.length_nil]
        rw [show n + 1 + ip.val + (0 + 1) +
              (Q.flatMap encodePivo).length + k =
            ((Q.flatMap encodePivo).length + (k + n + ip.val + 1)) + 1 by omega]
        rw [Nat.add_one]
        simp only [List.cons_append, List.append_assoc, List.singleton_append]
        change decodificaPivotsAux
            ((Q.flatMap encodePivo).length + (k + n + ip.val + 1)).succ
            (simboloDeValor (vp = 1) ::
              (((List.ofFn mp).map simboloDeBit) ++
                (List.replicate ip.val SimboloE.tick ++
                  (SimboloE.sep :: Q.flatMap encodePivo)))) =
          (mp, vp) :: Q.map (fun t => (t.1, t.2.1))
        rw [decodificaPivotsAux.eq_3]
        rw [hmask, hdrop]
        rw [ih (k + n + ip.val + 1)]
        have hv : (if simboloDeValor (vp = 1) = SimboloE.v1 then 1 else 0) = vp := by
          fin_cases vp <;> decide
        rw [hv]
  unfold decodificaPivots
  simpa using aux R 0

def semAnotacoes {n : ℕ}
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) : Espectro2 n :=
  R.map (fun t => (t.1, t.2.1))

def inserirAnotado {n : ℕ} (e : (Fin n → Bool) × ZMod 2)
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) :
    List ((Fin n → Bool) × ZMod 2 × Fin n) :=
  let r := reduzirNova e.1 e.2 (semAnotacoes R)
  match bitPivo r.1 with
  | none => R
  | some i => (r.1, r.2, i) :: R.map (transformaPivo r.1 i r.2)

def BemFormados {n : ℕ}
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) : Prop :=
  TGLExt.OSolverGF2_Parte3.formaIsolada (semAnotacoes R) ∧
    ∀ t ∈ R, bitPivo t.1 = some t.2.2

def processaAnotado {n : ℕ} (S : Espectro2 n)
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) :
    List ((Fin n → Bool) × ZMod 2 × Fin n) :=
  S.foldl (fun r e => inserirAnotado e r) R

theorem semAnotacoes_inserirAnotado {n : ℕ}
    (e : (Fin n → Bool) × ZMod 2)
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) :
    semAnotacoes (inserirAnotado e R) = inserirEscalonado e (semAnotacoes R) := by
  unfold inserirAnotado inserirEscalonado
  dsimp only
  generalize hr : reduzirNova e.1 e.2 (semAnotacoes R) = r
  cases hb : bitPivo r.1 with
  | none => rfl
  | some i =>
    simp only [semAnotacoes, List.map_cons, List.map_map, Prod.fst, Prod.snd]
    congr 1
    apply List.map_congr_left
    intro t ht
    by_cases hti : t.1 i
    · simp [Function.comp_apply, transformaPivo, hti,
        TGLExt.AInvarianciaDaLeitura.xorPonto_com]
    · simp [Function.comp_apply, transformaPivo, hti]

theorem BemFormados_preserva {n : ℕ}
    (e : (Fin n → Bool) × ZMod 2)
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n))
    (hR : BemFormados R) :
    BemFormados (inserirAnotado e R) := by
  constructor
  · rw [semAnotacoes_inserirAnotado]
    exact TGLExt.OSolverGF2_Parte4.inserirEscalonado_preserva_isolada
      (semAnotacoes R) e hR.1
  · intro u hu
    unfold inserirAnotado at hu
    dsimp only at hu
    generalize hr : reduzirNova e.1 e.2 (semAnotacoes R) = r at hu
    cases hb : bitPivo r.1 with
    | none =>
      simp only [hb] at hu
      exact hR.2 u hu
    | some i =>
      simp only [hb, List.mem_cons, List.mem_map] at hu
      rcases hu with (rfl | ⟨t, ht, rfl⟩)
      · exact hb
      · unfold transformaPivo
        split
        next hti =>
          have hpos := hR.2 t ht
          have htsem : (t.1, t.2.1) ∈ semAnotacoes R := by
            unfold semAnotacoes
            exact List.mem_map_of_mem ht
          have hfree : r.1 t.2.2 = false := by
            rw [← hr]
            exact TGLExt.OSolverGF2_Parte4.reduzirNova_livre
              (semAnotacoes R) hR.1 e.1 e.2 t.2.2 ⟨(t.1, t.2.1), htsem, hpos⟩
          have hle : t.2.2 ≤ i := bitPivo_minimal t.1 t.2.2 hpos i hti
          have hne : t.2.2 ≠ i := by
            intro heq
            have hone : r.1 t.2.2 = true := by
              rw [heq]
              exact bitPivo_spec r.1 i hb
            rw [hfree] at hone
            contradiction
          have hlt : t.2.2 < i := lt_of_le_of_ne hle hne
          rw [TGLExt.AInvarianciaDaLeitura.xorPonto_com r.1 t.1]
          exact TGLExt.OSolverGF2_Parte4.bitPivo_xor_preserva
            t.1 r.1 t.2.2 i hpos hb hlt
        next _ =>
          exact hR.2 t ht

theorem BemFormados_nil {n : ℕ} :
    BemFormados ([] : List ((Fin n → Bool) × ZMod 2 × Fin n)) := by
  constructor
  · exact TGLExt.OSolverGF2_Parte3.formaIsolada_nil
  · simp

theorem semAnotacoes_processaAnotado {n : ℕ}
    (S : Espectro2 n)
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) :
    semAnotacoes (processaAnotado S R) =
      S.foldl (fun ps e => inserirEscalonado e ps) (semAnotacoes R) := by
  induction S generalizing R with
  | nil => rfl
  | cons e S ih =>
    change semAnotacoes (processaAnotado S (inserirAnotado e R)) = _
    rw [ih, semAnotacoes_inserirAnotado]
    rfl

theorem BemFormados_processaAnotado {n : ℕ}
    (S : Espectro2 n)
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n))
    (hR : BemFormados R) :
    BemFormados (processaAnotado S R) := by
  induction S generalizing R with
  | nil => exact hR
  | cons e S ih =>
    exact ih (inserirAnotado e R) (BemFormados_preserva e R hR)

def custoUmaEquacao {n : ℕ} (ac : Fin n → Bool) (vc : ZMod 2)
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) : ℕ :=
  let r := reduzirNova ac vc (semAnotacoes R)
  (n + 2) + (n + 2) + (custoCiclo ac vc R + 1) +
    (match bitPivo r.1 with
    | none => custoRamoDecideNone r.1 R.reverse
    | some i => custoRamoDecideSome r.1 i r.2 R.reverse)

def custoEscalonadoraDesde {n : ℕ}
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) (S : Espectro2 n) : ℕ :=
  match S with
  | [] =>
    1 + ((R.flatMap encodePivo).length + 1) + ((R.flatMap encodePivo).length + 1)
  | (ac, vc) :: S' =>
    custoUmaEquacao ac vc R +
      custoEscalonadoraDesde (inserirAnotado (ac, vc) R) S'

def custoEscalonadora {n : ℕ} (S : Espectro2 n) : ℕ :=
  custoEscalonadoraDesde [] S

theorem estadoDoCiclo_achou_none {n : ℕ} (v : EstadoE) (ac : Fin n → Bool)
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) :
    (estadoDoCiclo v ac R).achou = none := by
  induction R generalizing v ac with
  | nil => rfl
  | cons t R ih =>
      rcases t with ⟨m, z, i⟩
      simp only [estadoDoCiclo]
      exact ih _ _

theorem equacao_da_escalonadora {n : ℕ}
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n))
    (hR : BemFormados R)
    (ac : Fin n → Bool) (vc : ZMod 2)
    (v : EstadoE) (a₀ : Option SimboloE) (rest sa : List SimboloE) :
    ∃ vf : EstadoE, vf.achou = none ∧
      correrE aEscalonadora
        (aConfigE (some FaseE.leEquacao) { v with achou := a₀ }
          (codificaEquacao (ac, vc) ++ rest) sa [] [] []
          (R.flatMap encodePivo)
          [] [] [] [] [] [] [] [] [] [] [] [])
        (custoUmaEquacao ac vc R)
      = some (aConfigE (some FaseE.leEquacao) vf rest sa [] [] []
        ((inserirAnotado (ac, vc) R).flatMap encodePivo)
        [] [] [] [] [] [] [] [] [] [] [] []) := by
  let w : List SimboloE := codificaMascara ac ++ [simboloDeValor (vc = 1)]
  have hw : ∀ s ∈ w, s ≠ SimboloE.fim ∧ s ≠ SimboloE.sep := by
    intro s hs
    simp only [w, List.mem_append, List.mem_singleton] at hs
    rcases hs with hs | rfl
    · rw [codificaMascara_eq_map_ofFn] at hs
      obtain ⟨b, -, rfl⟩ := List.mem_map.mp hs
      cases b <;> simp [simboloDeBit]
    · by_cases hv : vc = 1 <;> simp [simboloDeValor, hv]
  have h1 := laco_leEquacao w hw { v with achou := a₀ } (e := rest) (sa := sa)
    (tr := []) (am := []) (av := []) (pi := R.flatMap encodePivo)
    (ap := []) (c := []) (q := []) (pq := []) (q2 := []) (tb := [])
    (pm := []) (pv := []) (apm := []) (mr := []) (am2 := []) (vr := [])
  have h1' : correrE aEscalonadora
      (aConfigE (some FaseE.leEquacao) { v with achou := a₀ }
        (codificaEquacao (ac, vc) ++ rest) sa [] [] [] (R.flatMap encodePivo)
        [] [] [] [] [] [] [] [] [] [] [] []) (n + 2) =
      some (aConfigE (some FaseE.restauraTrab) { v with achou := some SimboloE.sep }
        rest sa (simboloDeValor (vc = 1) ::
          ((List.ofFn ac).reverse.map simboloDeBit)) [] [] (R.flatMap encodePivo)
        [] [] [] [] [] [] [] [] [] [] [] []) := by
    simpa [w, codificaEquacao, codificaMascara_eq_map_ofFn, List.map_reverse,
      List.reverse_append, Nat.add_assoc] using h1
  have h2 := bloco_restauraTrab (List.ofFn ac).reverse (vc = 1) v
    (some SimboloE.sep) (e := rest) (sa := sa) (am := []) (av := [])
    (pi := R.flatMap encodePivo) (ap := []) (c := []) (q := []) (pq := [])
    (q2 := []) (tb := []) (pm := []) (pv := []) (apm := []) (mr := [])
    (am2 := []) (vr := [])
  have h2' : correrE aEscalonadora
      (aConfigE (some FaseE.restauraTrab) { v with achou := some SimboloE.sep }
        rest sa (simboloDeValor (vc = 1) ::
          ((List.ofFn ac).reverse.map simboloDeBit)) [] [] (R.flatMap encodePivo)
        [] [] [] [] [] [] [] [] [] [] [] []) (n + 2) =
      some (aConfigE (some FaseE.lePivo) { v with achou := none } rest sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)]
        (R.flatMap encodePivo) [] [] [] [] [] [] [] [] [] [] [] []) := by
    simpa [List.map_reverse, Nat.add_assoc, Nat.add_comm, Nat.add_left_comm] using h2
  have hpos : ∀ t ∈ R, bitPivo t.1 = some t.2.2 := hR.2
  have h3 := ciclo_dos_pivots R hpos ac vc v none rest sa []
  simp only [List.append_nil] at h3
  let r := reduzirNova ac vc (semAnotacoes R)
  cases hp : bitPivo r.1 with
  | none =>
      have h4 := ramo_decidePivo_none R.reverse r.1 r.2 hp
        (estadoDoCiclo v ac R) none rest sa
      have h4' : correrE aEscalonadora
          (aConfigE (some FaseE.decidePivo) (estadoDoCiclo v ac R) rest sa []
            ((List.ofFn r.1).map simboloDeBit) [simboloDeValor (r.2 = 1)] []
            (R.reverse.flatMap encodePivoInv) [] [] [] [] [] [] [] [] [] [] [])
          (custoRamoDecideNone r.1 R.reverse) =
          some (aConfigE (some FaseE.leEquacao) (estadoDoCiclo v ac R) rest sa [] [] []
            (R.flatMap encodePivo) [] [] [] [] [] [] [] [] [] [] [] []) := by
        have hs := estadoE_update_achou_none_eq_self (estadoDoCiclo v ac R)
          (estadoDoCiclo_achou_none v ac R)
        simpa [reverse_flatMap_encodePivoInv, hs] using h4
      refine ⟨estadoDoCiclo v ac R, estadoDoCiclo_achou_none v ac R, ?_⟩
      have h12 := correrE_comp aEscalonadora (n + 2) (n + 2) _ _ _ h1' h2'
      have h123 := correrE_comp aEscalonadora ((n + 2) + (n + 2))
        (custoCiclo ac vc R + 1) _ _ _ h12 h3
      have h1234 := correrE_comp aEscalonadora
        (((n + 2) + (n + 2)) + (custoCiclo ac vc R + 1))
        (custoRamoDecideNone r.1 R.reverse) _ _ _ h123 h4'
      simpa [custoUmaEquacao, r, hp, inserirAnotado, Nat.add_assoc] using h1234
  | some i =>
      have h4 := ramo_decidePivo_some R.reverse r.1 r.2 i hp
        (estadoDoCiclo v ac R) none rest sa
      let vf := estadoDoCicloTransforma (estadoDoCiclo v ac R) r.1 r.2 i R.reverse
      have hvf : vf.achou = none := estadoDoCicloTransforma_achou_none _ _ _ _ _
      have h4' : correrE aEscalonadora
          (aConfigE (some FaseE.decidePivo) (estadoDoCiclo v ac R) rest sa []
            ((List.ofFn r.1).map simboloDeBit) [simboloDeValor (r.2 = 1)] []
            (R.reverse.flatMap encodePivoInv) [] [] [] [] [] [] [] [] [] [] [])
          (custoRamoDecideSome r.1 i r.2 R.reverse) =
          some (aConfigE (some FaseE.leEquacao) vf rest sa [] [] []
            (encodePivo (r.1, r.2, i) ++
              (R.map (transformaPivo r.1 i r.2)).flatMap encodePivo)
            [] [] [] [] [] [] [] [] [] [] [] []) := by
        have hs := estadoE_update_achou_none_eq_self (estadoDoCiclo v ac R)
          (estadoDoCiclo_achou_none v ac R)
        simpa [vf, map_reverse_reverse_anotado, List.map_reverse, hs] using h4
      refine ⟨vf, hvf, ?_⟩
      have h12 := correrE_comp aEscalonadora (n + 2) (n + 2) _ _ _ h1' h2'
      have h123 := correrE_comp aEscalonadora ((n + 2) + (n + 2))
        (custoCiclo ac vc R + 1) _ _ _ h12 h3
      have h1234 := correrE_comp aEscalonadora
        (((n + 2) + (n + 2)) + (custoCiclo ac vc R + 1))
        (custoRamoDecideSome r.1 i r.2 R.reverse) _ _ _ h123 h4'
      simpa [custoUmaEquacao, r, hp, inserirAnotado, List.flatMap_cons,
        Nat.add_assoc] using h1234

theorem inducao_da_escalonadora {n : ℕ}
    (S : Espectro2 n)
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n))
    (hR : BemFormados R)
    (v : EstadoE) (a₀ : Option SimboloE) (rest sa : List SimboloE) :
    ∃ vf : EstadoE, vf.achou = none ∧
      correrE aEscalonadora
        (aConfigE (some FaseE.leEquacao) { v with achou := a₀ }
          ((S.flatMap codificaEquacao) ++ (SimboloE.fim :: rest)) sa [] [] []
          (R.flatMap encodePivo)
          [] [] [] [] [] [] [] [] [] [] [] [])
        (custoEscalonadoraDesde R S)
      = some (aConfigE none vf rest
        ((processaAnotado S R).flatMap encodePivo ++ sa)
        [] [] [] [] [] [] [] [] [] [] [] [] [] [] [] []) := by
  induction S generalizing R v a₀ sa with
  | nil =>
      have h1 : correrE aEscalonadora
          (aConfigE (some FaseE.leEquacao) { v with achou := a₀ }
            (SimboloE.fim :: rest) sa [] [] [] (R.flatMap encodePivo)
            [] [] [] [] [] [] [] [] [] [] [] []) 1 =
          some (aConfigE (some FaseE.finaliza)
            { v with achou := some SimboloE.fim }
            rest sa [] [] [] (R.flatMap encodePivo)
            [] [] [] [] [] [] [] [] [] [] [] []) := by
        rw [correrE, passo_leEquacao_fim]
        rfl
      have h2 := bloco_finaliza (R.flatMap encodePivo) v
        (some SimboloE.fim) rest sa [] [] [] [] [] [] [] [] [] [] [] [] [] [] []
      simp only [List.append_nil] at h2
      have h3 := bloco_transfereSaida (R.flatMap encodePivo).reverse v none
        rest sa [] [] [] [] [] [] [] [] [] [] [] [] [] [] []
      refine ⟨{ v with achou := none }, rfl, ?_⟩
      have h12 := correrE_comp aEscalonadora 1
        ((R.flatMap encodePivo).length + 1) _ _ _ h1 h2
      have h123 := correrE_comp aEscalonadora
        (1 + ((R.flatMap encodePivo).length + 1))
        (((R.flatMap encodePivo).reverse).length + 1) _ _ _ h12 h3
      simpa [custoEscalonadoraDesde, processaAnotado, Nat.add_assoc] using h123
  | cons e S ih =>
      rcases e with ⟨ac, vc⟩
      obtain ⟨v1, hv1, h1⟩ :=
        equacao_da_escalonadora R hR ac vc v a₀
          (S.flatMap codificaEquacao ++ SimboloE.fim :: rest) sa
      have hR1 : BemFormados (inserirAnotado (ac, vc) R) :=
        BemFormados_preserva (ac, vc) R hR
      obtain ⟨vf, hvf, h2⟩ :=
        ih (inserirAnotado (ac, vc) R) hR1 v1 none sa
      refine ⟨vf, hvf, ?_⟩
      have h2' := h2
      rw [estadoE_update_achou_none_eq_self v1 hv1] at h2'
      have h12 := correrE_comp aEscalonadora
        (custoUmaEquacao ac vc R)
        (custoEscalonadoraDesde (inserirAnotado (ac, vc) R) S)
        _ _ _ h1 h2'
      simpa [custoEscalonadoraDesde, processaAnotado, List.flatMap_cons,
        List.append_assoc] using h12

theorem correcao_da_escalonadora {n : ℕ} (S : Espectro2 n) :
    (oEscalonadaMaquina (codificaEspectro S) (custoEscalonadora S)).map decodificaPivots =
      some (oEscalonado S) := by
  obtain ⟨vf, hvf, hrun⟩ := inducao_da_escalonadora S [] BemFormados_nil
    aEscalonadora.initialState none [] []
  have hinit : Turing.initList aEscalonadora (codificaEspectro S) =
      aConfigE (some FaseE.leEquacao)
        { aEscalonadora.initialState with achou := none }
        (codificaEspectro S) [] [] [] [] []
        [] [] [] [] [] [] [] [] [] [] [] [] := by
    unfold Turing.initList aConfigE
    congr
    funext k
    cases k <;> rfl
  unfold oEscalonadaMaquina custoEscalonadora
  rw [hinit]
  simp only [codificaEspectro]
  simp only [List.flatMap_nil] at hrun
  rw [hrun]
  simp only [Option.map_some, Option.some.injEq, aConfigE, stkDeE,
    List.append_nil]
  rw [decodificaPivots_flatMap_encodePivo]
  change semAnotacoes (processaAnotado S []) = oEscalonado S
  rw [semAnotacoes_processaAnotado]
  rfl

#print axioms TGLExt.ACorrecaoDaEscalonadora.encodePivoInv_eq_reverse
#print axioms TGLExt.ACorrecaoDaEscalonadora.reverse_flatMap_encodePivoInv
#print axioms TGLExt.ACorrecaoDaEscalonadora.map_reverse_reverse_anotado
#print axioms TGLExt.ACorrecaoDaEscalonadora.decodificaPivots_flatMap_encodePivo
#print axioms TGLExt.ACorrecaoDaEscalonadora.semAnotacoes
#print axioms TGLExt.ACorrecaoDaEscalonadora.inserirAnotado
#print axioms TGLExt.ACorrecaoDaEscalonadora.BemFormados
#print axioms TGLExt.ACorrecaoDaEscalonadora.processaAnotado
#print axioms TGLExt.ACorrecaoDaEscalonadora.semAnotacoes_inserirAnotado
#print axioms TGLExt.ACorrecaoDaEscalonadora.BemFormados_preserva
#print axioms TGLExt.ACorrecaoDaEscalonadora.BemFormados_nil
#print axioms TGLExt.ACorrecaoDaEscalonadora.semAnotacoes_processaAnotado
#print axioms TGLExt.ACorrecaoDaEscalonadora.BemFormados_processaAnotado
#print axioms TGLExt.ACorrecaoDaEscalonadora.custoUmaEquacao
#print axioms TGLExt.ACorrecaoDaEscalonadora.custoEscalonadoraDesde
#print axioms TGLExt.ACorrecaoDaEscalonadora.custoEscalonadora
#print axioms TGLExt.ACorrecaoDaEscalonadora.equacao_da_escalonadora
#print axioms TGLExt.ACorrecaoDaEscalonadora.inducao_da_escalonadora
#print axioms TGLExt.ACorrecaoDaEscalonadora.correcao_da_escalonadora

end TGLExt.ACorrecaoDaEscalonadora

namespace TGLExt.ACorrecaoDaEscalonadora

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2 TGLExt.ATensaoMinima Turing.TM2.Stmt Turing
open TGLExt.OSolverGF2 TGLExt.AVerificadoraTM2 TGLExt.AMorteEARessurreicao TGLExt.AMaquinaDoEscalonado

theorem custo_escalonadora_polinomial :
    ∃ p : Polynomial ℕ, ∀ {n : ℕ} (S : Espectro2 n),
      custoEscalonadora S ≤ p.eval (codificaEspectro S).length := by
  classical
  have _h_bf_nil := @BemFormados_nil
  have _h_bf_preserva := @BemFormados_preserva
  have _h_bf_processa := @BemFormados_processaAnotado
  have _h_posto := @TGLExt.OPostoDoEscalonado.oEscalonado_length_le
  have _h_finaliza := @bloco_finaliza
  have _h_transfere := @bloco_transfereSaida
  have h_encodePivo {n : ℕ}
      (t : (Fin n → Bool) × ZMod 2 × Fin n) :
      (encodePivo t).length ≤ 2 * (n + 1) := by
    simp only [encodePivo, pivNaPilha, codificaMascara_eq_map_ofFn,
      codificaPosicao, List.length_append, List.length_cons, List.length_map,
      List.length_ofFn, List.length_replicate, List.length_nil]
    have hi := t.2.2.isLt
    omega
  have h_encodePivoInv {n : ℕ}
      (t : (Fin n → Bool) × ZMod 2 × Fin n) :
      (encodePivoInv t).length ≤ 2 * (n + 1) := by
    simp only [encodePivoInv, List.length_cons, List.length_append,
      List.length_replicate, List.length_reverse, List.length_map,
      List.length_ofFn, List.length_nil]
    have hi := t.2.2.isLt
    omega
  have h_flat_encode {n : ℕ}
      (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) :
      (R.flatMap encodePivo).length ≤ R.length * (2 * (n + 1)) := by
    induction R with
    | nil => simp
    | cons t R ih =>
        rw [List.flatMap_cons, List.length_append, List.length_cons, Nat.add_mul]
        have ht := h_encodePivo t
        omega
  have h_flat_encode_inv {n : ℕ}
      (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) :
      (R.flatMap encodePivoInv).length ≤ R.length * (2 * (n + 1)) := by
    induction R with
    | nil => simp
    | cons t R ih =>
        rw [List.flatMap_cons, List.length_append, List.length_cons, Nat.add_mul]
        have ht := h_encodePivoInv t
        omega
  have h_apagado {n i : ℕ} (hi : i < n) :
      custoApagado n i ≤ 20 * (n + 1) := by
    unfold custoApagado
    omega
  have h_aceso {n i : ℕ} (hi : i < n) :
      custoAceso n i ≤ 20 * (n + 1) := by
    unfold custoAceso
    omega
  have h_ciclo {n : ℕ} (ac : Fin n → Bool) (vc : ZMod 2)
      (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) :
      custoCiclo ac vc R ≤ R.length * (20 * (n + 1)) := by
    induction R generalizing ac vc with
    | nil => simp [custoCiclo]
    | cons t R ih =>
        rcases t with ⟨mp, vp, ip⟩
        by_cases hb : ac ip
        · simp only [custoCiclo, hb, cond_true, List.length_cons, Nat.add_mul]
          have hc := h_aceso ip.isLt
          have hr := ih (xorPonto ac mp) (vc + vp)
          omega
        · simp only [custoCiclo, hb, cond_false, List.length_cons, Nat.add_mul]
          have hc := h_apagado ip.isLt
          have hr := ih ac vc
          omega
  have h_transforma_apagado {n : ℕ} (i ip : Fin n) :
      custoTransformaPivoApagado n i.val ip.val ≤ 20 * (n + 1) := by
    unfold custoTransformaPivoApagado
    omega
  have h_transforma_aceso {n : ℕ} (i ip : Fin n) :
      custoTransformaPivoAceso n i.val ip.val ≤ 20 * (n + 1) := by
    unfold custoTransformaPivoAceso
    omega
  have h_ciclo_transforma {n : ℕ} (ac : Fin n → Bool) (i : Fin n)
      (vc : ZMod 2) (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) :
      custoCicloTransforma ac i vc R ≤ R.length * (20 * (n + 1)) := by
    induction R with
    | nil => simp [custoCicloTransforma]
    | cons t R ih =>
        rcases t with ⟨mp, vp, ip⟩
        by_cases hb : mp i = true
        · simp only [custoCicloTransforma, hb, if_pos, List.length_cons, Nat.add_mul]
          have hc := h_transforma_aceso i ip
          omega
        · simp [custoCicloTransforma, hb, List.length_cons, Nat.add_mul]
          have hc := h_transforma_apagado i ip
          omega
  have h_ramo_some {n : ℕ} (ac : Fin n → Bool) (i : Fin n)
      (vc : ZMod 2) (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) :
      custoRamoDecideSome ac i vc R ≤ 30 * (R.length + 1) * (n + 1) := by
    unfold custoRamoDecideSome
    have hc := h_ciclo_transforma ac i vc R
    nlinarith [i.isLt]
  have h_ramo_none {n : ℕ} (ac : Fin n → Bool)
      (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) :
      custoRamoDecideNone ac R ≤ 30 * (R.length + 1) * (n + 1) := by
    unfold custoRamoDecideNone
    have hf := h_flat_encode_inv R
    nlinarith
  have h_uma {n : ℕ} (ac : Fin n → Bool) (vc : ZMod 2)
      (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) :
      custoUmaEquacao ac vc R ≤ 60 * (R.length + 1) * (n + 1) := by
    unfold custoUmaEquacao
    dsimp only
    have hc := h_ciclo ac vc R
    split
    · have hr := h_ramo_none (reduzirNova ac vc (semAnotacoes R)).1 R.reverse
      simp only [List.length_reverse] at hr
      nlinarith
    · rename_i i hi
      have hr := h_ramo_some (reduzirNova ac vc (semAnotacoes R)).1 i
        (reduzirNova ac vc (semAnotacoes R)).2 R.reverse
      simp only [List.length_reverse] at hr
      nlinarith
  have h_inserir {n : ℕ} (e : (Fin n → Bool) × ZMod 2)
      (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) :
      (inserirAnotado e R).length ≤ R.length + 1 := by
    unfold inserirAnotado
    dsimp only
    split <;> simp
  have h_desde {n : ℕ}
      (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) (S : Espectro2 n) :
      custoEscalonadoraDesde R S ≤
        100 * (S.length + 1) * (n + 1) * (R.length + S.length + 1) := by
    induction S generalizing R with
    | nil =>
        simp only [custoEscalonadoraDesde, List.length_nil, Nat.add_zero]
        have hf := h_flat_encode R
        nlinarith
    | cons e S ih =>
        rcases e with ⟨ac, vc⟩
        simp only [custoEscalonadoraDesde, List.length_cons]
        have hu := h_uma ac vc R
        have hl := h_inserir (ac, vc) R
        have ht := ih (inserirAnotado (ac, vc) R)
        have hbase : (inserirAnotado (ac, vc) R).length + S.length + 1 ≤
            R.length + S.length + 2 := by omega
        have ht' := ht.trans (Nat.mul_le_mul_left
          (100 * (S.length + 1) * (n + 1)) hbase)
        have hu' : custoUmaEquacao ac vc R ≤
            100 * (n + 1) * (R.length + S.length + 2) := by
          nlinarith
        calc
          custoUmaEquacao ac vc R +
              custoEscalonadoraDesde (inserirAnotado (ac, vc) R) S
              ≤ 100 * (n + 1) * (R.length + S.length + 2) +
                100 * (S.length + 1) * (n + 1) *
                  (R.length + S.length + 2) := Nat.add_le_add hu' ht'
          _ = 100 * (S.length + 1 + 1) * (n + 1) *
                (R.length + (S.length + 1) + 1) := by ring
  have h_codifica_equacao {n : ℕ} (e : (Fin n → Bool) × ZMod 2) :
      (codificaEquacao e).length = n + 2 := by
    simp [codificaEquacao, codificaMascara]
  have h_codifica_espectro {n : ℕ} (S : Espectro2 n) :
      (codificaEspectro S).length = S.length * (n + 2) + 1 := by
    rw [codificaEspectro, List.length_append, List.length_flatMap]
    have hsum : (S.map (fun e => (codificaEquacao e).length)).sum =
        S.length * (n + 2) := by
      induction S with
      | nil => simp
      | cons e S ih =>
          simp only [List.map_cons, List.sum_cons, List.length_cons]
          rw [h_codifica_equacao, ih, Nat.add_mul]
          omega
    rw [hsum]
    norm_num
  refine ⟨Polynomial.C 100 * Polynomial.X ^ 3, ?_⟩
  intro n S
  simp only [Polynomial.eval_mul, Polynomial.eval_C, Polynomial.eval_pow,
    Polynomial.eval_X]
  cases S with
  | nil =>
      norm_num [custoEscalonadora, custoEscalonadoraDesde, codificaEspectro]
  | cons e S =>
      have hc := h_desde ([] : List ((Fin n → Bool) × ZMod 2 × Fin n)) (e :: S)
      have hL := h_codifica_espectro (e :: S)
      have hs : (e :: S).length + 1 ≤ (codificaEspectro (e :: S)).length := by
        nlinarith [hL]
      have hk : 1 ≤ (e :: S).length := by simp
      have hmul : n + 2 ≤ (e :: S).length * (n + 2) := by
        simpa using Nat.mul_le_mul_right (n + 2) hk
      have hn : n + 1 ≤ (codificaEspectro (e :: S)).length := by
        omega
      have h12 := Nat.mul_le_mul hs hn
      have h123 := Nat.mul_le_mul h12 hs
      have h100 := Nat.mul_le_mul_left 100 h123
      unfold custoEscalonadora
      exact hc.trans (by
        simpa [pow_three, Nat.mul_assoc] using h100)

#print axioms TGLExt.ACorrecaoDaEscalonadora.custo_escalonadora_polinomial

end TGLExt.ACorrecaoDaEscalonadora
