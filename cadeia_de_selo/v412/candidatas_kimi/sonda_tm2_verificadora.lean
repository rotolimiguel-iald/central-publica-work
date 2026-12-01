import APonteAoTM2

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

open TGLExt.APonteAoTM2 TGLExt.TraducaoTuring Turing.TM2.Stmt Turing

/-- As pilhas da verificadora. -/
inductive PV where
  | entrada | saida | formula | testemunha | contagem | restaura
  deriving DecidableEq, Fintype

/-- As fases da verificadora. -/
inductive Fase where
  | copiaEntrada | colheTestemunha | inicioClausula | leMarcador
  | contaTicks | procuraBit | restauraTestemunha | saltaLiterais
  | escreveVerdade | escreveMentira | parada
  deriving DecidableEq, Fintype

/-- O estado interno: a fase, a falha da cláusula, a polaridade do marcador, o último símbolo lido, o
bit lido na procura. -/
structure EstadoV where
  fase : Fase
  falha : Bool
  marcador : Bool
  lido : Option Simbolo
  bitLido : Option Simbolo
  deriving DecidableEq, Fintype

/-- [DEF] **A VERIFICADORA** (TM2): a máquina da casa na língua padrão — lê a entrada codificada e
escreve o veredito da testemunha. -/
def aVerificadora : Turing.FinTM2 where
  K := PV
  k₀ := PV.entrada
  k₁ := PV.saida
  Γ := fun k => match k with
    | PV.saida => Bool
    | _ => Simbolo
  Λ := Fase
  main := Fase.copiaEntrada
  σ := EstadoV
  initialState := ⟨Fase.copiaEntrada, false, false, none, none⟩
  m := fun l =>
    match l with
    | Fase.copiaEntrada =>
      pop PV.entrada (fun s b => { s with lido := b })
        (branch (fun s => s.lido.isSome)
          (push PV.formula (fun s => s.lido.getD Simbolo.zero) (goto fun _ => Fase.copiaEntrada))
          (goto fun _ => Fase.colheTestemunha))
    | Fase.colheTestemunha =>
      peek PV.formula (fun s b => { s with lido := b })
        (branch (fun s => s.lido == some Simbolo.sep)
          (pop PV.formula (fun s _ => s) (goto fun _ => Fase.inicioClausula))
          (branch (fun s => s.lido.isSome)
            (pop PV.formula (fun s _ => s)
              (push PV.testemunha (fun s => s.lido.getD Simbolo.zero)
                (goto fun _ => Fase.colheTestemunha)))
            (goto fun _ => Fase.inicioClausula)))
    | Fase.inicioClausula =>
      peek PV.formula (fun s b => { s with lido := b })
        (branch (fun s => s.lido == some Simbolo.fimF)
          (pop PV.formula (fun s _ => s) (goto fun _ => Fase.inicioClausula))
          (branch (fun s => s.lido == some Simbolo.fimC)
            (pop PV.formula (fun s _ => { s with falha := true })
              (goto fun _ => Fase.leMarcador))
            (branch (fun s => s.lido.isSome)
              (goto fun _ => Fase.leMarcador)
              (goto fun _ => Fase.escreveVerdade))))
    | Fase.leMarcador =>
      peek PV.formula (fun s b => { s with lido := b })
        (branch (fun s => s.lido == some Simbolo.tick)
          (pop PV.formula (fun s _ => s)
            (push PV.contagem (fun _ => Simbolo.tick) (goto fun _ => Fase.leMarcador)))
          (branch (fun s => s.lido == some Simbolo.litT)
            (pop PV.formula (fun s _ => ⟨Fase.procuraBit, s.falha, true, s.lido, s.bitLido⟩)
              (goto fun _ => Fase.procuraBit))
            (branch (fun s => s.lido == some Simbolo.litF)
              (pop PV.formula (fun s _ => ⟨Fase.procuraBit, s.falha, false, s.lido, s.bitLido⟩)
                (goto fun _ => Fase.procuraBit))
              (branch (fun s => s.lido == some Simbolo.fimC)
                (branch (fun s => s.falha)
                  (goto fun _ => Fase.escreveMentira)
                  (pop PV.formula (fun s _ => s) (goto fun _ => Fase.inicioClausula)))
                (branch (fun s => s.falha)
                  (goto fun _ => Fase.escreveMentira)
                  (goto fun _ => Fase.escreveVerdade))))))
    | Fase.contaTicks => goto fun _ => Fase.leMarcador
    | Fase.procuraBit =>
      peek PV.contagem (fun s b => { s with lido := b })
        (branch (fun s => s.lido.isSome)
          (pop PV.contagem (fun s _ => s)
            (pop PV.testemunha (fun s b => { s with lido := b })
              (push PV.restaura (fun s => s.lido.getD Simbolo.zero)
                (goto fun _ => Fase.procuraBit))))
          (peek PV.testemunha (fun s b => { s with bitLido := b })
            (goto fun _ => Fase.restauraTestemunha)))
    | Fase.restauraTestemunha =>
      peek PV.restaura (fun s b => { s with lido := b })
        (branch (fun s => s.lido.isSome)
          (pop PV.restaura (fun s _ => s)
            (push PV.testemunha (fun s => s.lido.getD Simbolo.zero)
              (goto fun _ => Fase.restauraTestemunha)))
          (branch (fun s => (s.bitLido == some Simbolo.um) == s.marcador)
            (load (fun s => { s with falha := false }) (goto fun _ => Fase.saltaLiterais))
            (goto fun _ => Fase.leMarcador)))
    | Fase.saltaLiterais =>
      peek PV.formula (fun s b => { s with lido := b })
        (branch (fun s => s.lido == some Simbolo.fimC)
          (goto fun _ => Fase.inicioClausula)
          (branch (fun s => s.lido.isSome)
            (pop PV.formula (fun s _ => s) (goto fun _ => Fase.saltaLiterais))
            (goto fun _ => Fase.escreveVerdade)))
    | Fase.escreveVerdade =>
      push PV.saida (fun _ => true) (goto fun _ => Fase.parada)
    | Fase.escreveMentira =>
      push PV.saida (fun _ => false) (goto fun _ => Fase.parada)
    | Fase.parada => halt

/-- O corredor: itera o passo até parar, devolvendo a configuração parada. -/
def correr (tm : Turing.FinTM2) : tm.Cfg → ℕ → Option tm.Cfg
  | cfg, 0 => some cfg
  | cfg, k + 1 => match Turing.FinTM2.step tm cfg with
    | none => some cfg
    | some c' => correr tm c' k

-- A medida mínima: φ = [[x₀]] com testemunha verdadeira → [verdade]; com falsa → [falso]
def entrada1 : List Simbolo := codificaEntrada ([[(0, true)]], [true])
def entrada2 : List Simbolo := codificaEntrada ([[(0, true)]], [false])

#eval correr aVerificadora (Turing.initList aVerificadora entrada1) 60 |>.map (fun c => c.stk PV.saida)
#eval correr aVerificadora (Turing.initList aVerificadora entrada2) 60 |>.map (fun c => c.stk PV.saida)
