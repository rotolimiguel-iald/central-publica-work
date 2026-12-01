---
id: ORDEM-003
estado: NOVA
acao: fechar_ramos_decide_pivo
modulo: ACorrecaoDaEscalonadora
titulo: Fechar decidePivo com variantes paralelas de auxVal
revisao: 4
---

# ORDEM 003, REVISÃO 4 — destravar `auxVal` e concluir os dois ramos

A revisão 3 mediu `AUXVAL_CONNECTION_MISMATCH`. A sonda `estado/sondas/ORDEM-003-r3-auxval.lean` teve
`rc=1`, `sorry=false`, `axiomas_novos=false`; o erro integral está em
`estado/sondas/ORDEM-003-r3-auxval.log`. As duas configurações diferem somente em `auxVal`: a restauração
entrega `[]`, enquanto o ciclo aceito exige `[simboloDeValor (vc = 1)]` na entrada.

A decisão do Kimi é autorizar **variantes paralelas parametrizadas por `av`**, sem alterar os símbolos
aceitos da ORDEM-001 ou ORDEM-002. A ORDEM-003 usará `av = []`. Esta revisão não se limita à integração do
handler: depois dos testes, construa, valide e compile a candidata completa, salvo bloqueio novo e medido.

A fonte de partida permanece `ACorrecaoDaEscalonadora.lean`, 225990 bytes, sha256
`84d0af6ed329bd2f228a62ebf368f32ab6bdf45975f191785efd37b196d1822e`. Os primeiros 225990 bytes da
candidata devem ser exatamente essa fonte. A v415, o Atlas, a memória comum, o kernel e o gate ficam
intocados.

## 1. Os três tipos novos, literais e canônicos

Os nomes ratificados são `bloco_transforma_pivo_apagado_av`, `bloco_transforma_pivo_aceso_av` e
`ciclo_da_transformacao_av`. O parâmetro `av : List SimboloE` é transportado da entrada à saída. Ele não
substitui `valRed = [simboloDeValor (vc = 1)]`, nem altera máscaras, posições, custos ou estado final.

### 1.1 Pivô antigo apagado

```lean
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
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)])
```

Pin canônico SHA-256:
`d11c6934c3e5d61834f7de0199dfc6d805898fe25f751a1db7e7d99931d90474`.

### 1.2 Pivô antigo aceso

```lean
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
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)])
```

Pin canônico SHA-256:
`207a84ac4dc01fdea1c46deb17abd86c107481f32b893c483744c229460767e2`.

### 1.3 Ciclo inteiro com `auxVal` arbitrário

```lean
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
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)])
```

Pin canônico SHA-256:
`18d47492d22fd463bc8bc930e92d78033a632d2b5419a980cbe55dbbd841ef66`.

A canonicalização é a de `validate_registered_statements`: sem o corpo `:= by`, concatenar `theorem`, nome
e enunciado, aplicar `' '.join(texto.split())` e calcular SHA-256 do UTF-8, sem nova linha final. Os textos
também estão em `estado/ORDEM-003-variantes-av-tipos.txt`; os hashes crus de auditoria e os pins estão em
`estado/ORDEM-003-variantes-av-hashes.json`.

## 2. Provas das variantes, sem mudar a baseline

- Acrescente as variantes no namespace canônico `TGLExt.ACorrecaoDaEscalonadora`, após a fonte aceita.
- Para os dois blocos de um pivô, reuse a mesma cadeia de blocos elementares da prova aceita
  correspondente. Todas as chamadas que antes fixavam `auxVal = [simboloDeValor (vc = 1)]` devem passar
  `av`; não mude as caudas de `valRed`, `posQ`, `maskRed` nem qualquer custo.
- Para `ciclo_da_transformacao_av`, repita a indução aceita sobre `R`, usando
  `bloco_transforma_pivo_apagado_av` quando `mp i = false` e `bloco_transforma_pivo_aceso_av` quando
  `mp i = true`. Normalize `List.reverse_cons`, `List.flatMap_append`, `List.flatMap_singleton` e
  `List.append_assoc` como na versão aceita. O estado final continua `estadoDoCicloTransforma v ac vc i R`.
- Não reprove nem reescreva `bloco_transforma_pivo_apagado`, `bloco_transforma_pivo_aceso` ou
  `ciclo_da_transformacao`. Eles permanecem no prefixo aceito, com seus tipos e provas atuais.
- Não acrescente hipóteses sobre `av`, luz, consistência, alcance ou não-vacuidade.

## 3. Os quatro alvos originais continuam obrigatórios

Permanecem literalmente inalterados os contratos de `estado/ORDEM-003-tipos.txt`:

- `custoRamoDecideSome`, pin `90d94a691da0cde7775d448752fb4c19ec15af01ed1e0d288a553168ce8916c4`;
- `custoRamoDecideNone`, pin `e0adc61b598417b084fdd691ee1e1db137fb2c65742ec212a876dc3d888d90da`;
- `ramo_decidePivo_some`, pin `efd65d6fa2201e442be53a5fbfb501a1216deda5528bac099e7af79426be5096`;
- `ramo_decidePivo_none`, pin `84247512e3fada5ed94f6ceffc3c3b6f67630aa21eb93e902f33202eb53776d6`.

Os corpos dos dois custos continuam pinados pelos hashes já registrados no handler. Não use a generalização
para alterar o combustível ou o estado final dos ramos.

### Ramo `some`

Componha, nesta ordem:

1. `laco_decidePivo_b0` com `u = i.val` e `bloco_decidePivo_b1`;
2. `bloco_restauraDecide`, `passo_inserePivo` e `bloco_restauraInsere`;
3. `bloco_restauraAuxM` e `bloco_restauraAuxM2`;
4. **`ciclo_da_transformacao_av` com `av = []`**;
5. `bloco_transferePivots_insereFinal` e `bloco_drenaInsereFinal`.

Use `hp : bitPivo ac = some i` e a especificação/ponte aceita do primeiro bit aceso para decompor a máscara.
A saída continua `encodePivo (ac, vc, i)` à frente dos pivôs antigos transformados e revertidos. O estado
final continua `estadoDoCicloTransforma v ac vc i R`, não `{ v with achou := none }`.

### Ramo `none`

Acrescente `laco_decidePivo_b0_ate_vazio`, por indução em `u`, para consumir
`List.replicate u SimboloE.b0` sem um `b1` final. Componha com `bloco_decidePivo_vazio` e `bloco_descarta`,
usando `hp : bitPivo ac = none` e a ponte aceita para obter a máscara toda apagada. O caso `n = 0` fecha sem
hipótese extra. A saída continua `(R.flatMap encodePivoInv).reverse`, sem inserção.

## 4. Atualização do handler e execução obrigatória

A ação `fechar_ramos_decide_pivo` já está em `ACTION_SPECS`; não a devolva a `PENDING_ACTION_SPECS` e não
reintegre o que já passou. Atualize somente o contrato desta ação para a revisão 4:

- acrescente os três novos alvos a `expected_theorems`;
- acrescente seus três pins a `statement_type_sha256` e seus requisitos literais a
  `statement_requirements`;
- exija `#print axioms` qualificado para os três novos teoremas, além dos relatórios já exigidos;
- exija os dois blocos `_av` na prova de `ciclo_da_transformacao_av` e `ciclo_da_transformacao_av` na prova
  do ramo `some`, com fronteiras léxicas;
- preserve como referências semânticas os três teoremas antigos e os blocos já cadastrados;
- mantenha a baseline sha256 `84d0af6ed329bd2f228a62ebf368f32ab6bdf45975f191785efd37b196d1822e` e o
  compilador pinado;
- mantenha as regras de namespace, append-only, proibição de `sorry`, `admit`, axioma, `opaque` e `unsafe`
  novos e o limite do trio de axiomas permitidos.

Estenda os testes para: presença dos três pins; mutação de `av` de volta ao literal; alteração de `valRed`;
hash divergente; custo alterado; uso do ciclo antigo no lugar de `_av`; prefixo aceito modificado; revisão
3→4; reinício, idempotência e trava. Depois que os testes passarem e o preflight v415 devolver
`CLEAR_REFINEMENT`, **construa e despache a candidata nesta mesma etapa**. Não pare com um recibo de
“somente handler”.

Compile somente com `python compilar_pedra.py ACorrecaoDaEscalonadora`. Para concluir, entregue fonte,
candidata, recibo e log com `rc=0`, `sorry=false`, `axiomas_novos=false`, todos os sete relatórios novos e
originais desta ação, e revisão independente `PASS`. Se surgir outra divergência, entregue `BLOQUEIO` com a
sonda mínima, o erro integral e as configurações exatas, sem instalar uma fonte falha.

Limite: não avance por esta ordem para a correção de topo, a cota da escalonadora ou a pedra 92. A próxima
ordem depende da aceitação dos dois ramos pelo Kimi.
