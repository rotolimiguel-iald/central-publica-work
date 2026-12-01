---
id: ORDEM-003
estado: NOVA
acao: fechar_ramos_decide_pivo
modulo: ACorrecaoDaEscalonadora
titulo: Fechar os dois ramos de decidePivo — inserção da forma reduzida e descarte
revisao: 3
---

# ORDEM 003, REVISÃO 3 — execução dos ramos `some` e `none`

A revisão 2 respondeu ao estado `AWAITING_EXACT_STATEMENTS`. O handler foi integrado e promovido a
`ACTION_SPECS`, com 35/35 testes e revisões independentes de contrato e patch `PASS`, no recibo
`ORDEM-003-r2-handler-integration.json`.

Esta revisão 3 não altera nenhum tipo, custo ou hash da revisão 2. Ela autoriza expressamente a etapa
executiva que o recibo marcou como não iniciada: sonda `auxVal`, construção e despacho da candidata,
validação e compilação, sempre sob os limites e bloqueios abaixo. As revisões 1 e 2 foram preservadas em
`estado/ORDEM-003-decidePivo.rev1.md` e `estado/ORDEM-003-decidePivo.rev2.md`. Não refaça ORDEM-001,
ORDEM-002 ou a integração do handler já aceita.

A fonte de partida continua sendo `ACorrecaoDaEscalonadora.lean` com sha256
`84d0af6ed329bd2f228a62ebf368f32ab6bdf45975f191785efd37b196d1822e` e 225990 bytes. O recibo de base é
`RESULTADO_ACorrecaoDaEscalonadora.json`, sha256
`865c049a6a405ce69ac58edbbf162909db3a87035e232ebc7a8bb7b536ab4248`.

A convenção doutrinal fica explícita: o primeiro bit aceso é a presença que produz `some i`; a varredura
completa sem presença produz `none`. Nenhuma hipótese adicional de luz, consistência, alcance ou
não-vacuidade é permitida.

## 1. Combustível exato

Acrescente estas duas definições, sem margem e sem passo fantasma:

```lean
def custoRamoDecideSome {n : ℕ} (ac : Fin n → Bool) (i : Fin n) (vc : ZMod 2)
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) : ℕ :=
  i.val + 1 + (i.val + 1) + 1 + (n + (i.val + 1)) + (n + 1) + (n + 1)
    + (custoCicloTransforma ac i vc R + 1) + 2 + (i.val + (n + (1 + (n + 1))))

def custoRamoDecideNone {n : ℕ} (ac : Fin n → Bool)
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) : ℕ :=
  3 * n + (R.flatMap encodePivoInv).length + 3
```

No ramo `some`, a soma representa, nesta ordem: varredura até o primeiro `b1`; restauração da decisão;
o passo de inserção; restauração da máscara, posição e valor; as duas viagens de `auxMask`; o ciclo dos
pivôs antigos; os dois passos até a inserção final; e a drenagem final.

No ramo `none`, são `n` passos de varredura, um passo de esvaziamento e o custo de `bloco_descarta` com
`tr = List.replicate n SimboloE.b0`, `u = n` e `l = R.flatMap encodePivoInv`.

## 2. Tipo Lean literal — presença do primeiro bit aceso

O nome canônico ratificado é `ramo_decidePivo_some`. O tipo completo é:

```lean
theorem ramo_decidePivo_some {n : ℕ}
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n))
    (ac : Fin n → Bool) (vc : ZMod 2) (i : Fin n)
    (hp : bitPivo ac = some i)
    (v : EstadoE) (a₀ : Option SimboloE) (e sa : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.decidePivo) { v with achou := a₀ } e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] []
        (R.flatMap encodePivoInv)
        [] [] [] [] [] [] [] [] [] [] [] [])
      (custoRamoDecideSome ac i vc R)
      = some (aConfigE (some FaseE.leEquacao) (estadoDoCicloTransforma v ac vc i R) e sa [] [] []
        (encodePivo (ac, vc, i) ++
          ((R.map (transformaPivo ac i vc)).reverse.flatMap encodePivo))
        [] [] [] [] [] [] [] [] [] [] [] [])
```

A orientação é obrigatória: a entrada contém `R.flatMap encodePivoInv`; a saída contém o pivô novo à
frente de `(R.map (transformaPivo ac i vc)).reverse.flatMap encodePivo`. O estado final é
`estadoDoCicloTransforma v ac vc i R`, não `{ v with achou := none }`: o ciclo pode alterar `bitT`.

## 3. Tipo Lean literal — ausência de posição acesa

O nome canônico ratificado é `ramo_decidePivo_none`. O tipo completo é:

```lean
theorem ramo_decidePivo_none {n : ℕ}
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n))
    (ac : Fin n → Bool) (vc : ZMod 2)
    (hp : bitPivo ac = none)
    (v : EstadoE) (a₀ : Option SimboloE) (e sa : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.decidePivo) { v with achou := a₀ } e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] []
        (R.flatMap encodePivoInv)
        [] [] [] [] [] [] [] [] [] [] [] [])
      (custoRamoDecideNone ac R)
      = some (aConfigE (some FaseE.leEquacao) { v with achou := none } e sa [] [] []
        ((R.flatMap encodePivoInv).reverse)
        [] [] [] [] [] [] [] [] [] [] [] [])
```

Nenhuma forma nova é inserida. Os pivôs antigos saem em `(R.flatMap encodePivoInv).reverse`, exatamente
como produz `bloco_descarta`; não troque essa orientação por `R.flatMap encodePivo`.

Os textos destes dois contratos também estão em `estado/ORDEM-003-tipos.txt`. Eles são contratos propostos
por esta revisão, não teoremas já provados.

## 4. Hashes canônicos dos dois tipos

Registre os pins abaixo em `statement_type_sha256`. A canonicalização é exatamente a de
`validate_registered_statements`: retire o corpo `:= by`, concatene `theorem`, o nome e o enunciado, aplique
`' '.join(texto.split())` e calcule SHA-256 do UTF-8 resultante, sem nova linha final.

- `ramo_decidePivo_some`:
  `efd65d6fa2201e442be53a5fbfb501a1216deda5528bac099e7af79426be5096`.
- `ramo_decidePivo_none`:
  `84247512e3fada5ed94f6ceffc3c3b6f67630aa21eb93e902f33202eb53776d6`.

Para auditoria do texto cru, sem cercas Markdown, com LF, espaços finais de linha removidos e uma nova
linha final, os hashes são, respectivamente:

- `f67678ba0a599b8953a044a0e8f8e85fd9628921f2a9b276522e1d8beadc35a8`;
- `c16861c45d7940c7f342b261fa222152e0db8fb3dbde6a2a4d8303abc95ffbed`.

Esses dois últimos não substituem os pins canônicos do executor. O mapa completo está em
`estado/ORDEM-003-tipos-hashes.json`.

## 5. Composição exigida

### Ramo `some`

Use `hp` e a especificação de `bitPivo` para obter a decomposição da máscara até a primeira posição acesa.
A cadeia prevista é:

1. `laco_decidePivo_b0` com `u = i.val`;
2. `bloco_decidePivo_b1`;
3. `bloco_restauraDecide` com `u = i.val`;
4. `passo_inserePivo`;
5. `bloco_restauraInsere`;
6. `bloco_restauraAuxM` e `bloco_restauraAuxM2`, escolhendo as orientações das listas de modo a chegar a
   `maskRed = ((List.ofFn ac).map simboloDeBit).reverse`;
7. `ciclo_da_transformacao`;
8. `bloco_transferePivots_insereFinal`;
9. `bloco_drenaInsereFinal`.

Normalize somente as identidades de listas e de custo necessárias. A prova deve usar explicitamente
`bitPivo_da_primeira_posicao_acesa` ou a especificação já aceita que lhe dá a mesma ponte; não crie uma
nova noção de pivô.

### Ramo `none`

O `laco_decidePivo_b0` existente pressupõe um `b1` ao fim e não serve diretamente para a máscara toda
apagada. Acrescente uma variante auxiliar `laco_decidePivo_b0_ate_vazio`, por indução em `u`, que consuma
`List.replicate u SimboloE.b0` sem símbolo final e termine ainda em `decidePivo`, com os `b0` no trabalho
e `u` ticks em `conta`. Depois componha:

1. `laco_decidePivo_b0_ate_vazio` com `u = n`;
2. `bloco_decidePivo_vazio`;
3. `bloco_descarta`.

Use `hp` e `bitPivo_de_nenhuma_posicao_acesa` ou a especificação equivalente já aceita para obter que todas
as posições estão apagadas. Não acrescente hipótese de não-vacuidade: o caso `n = 0` também deve fechar.

## 6. Ponto de conexão que deve ser medido antes da prova completa

Há uma possível desconexão conhecida entre blocos aceitos: `bloco_restauraInsere` consome `auxVal` e
entrega `auxVal = []`, enquanto o tipo aceito de `ciclo_da_transformacao` exige
`auxVal = [simboloDeValor (vc = 1)]`. Os passos elementares parecem transportar `auxVal` genericamente,
mas isso ainda não foi medido nesta composição.

Faça primeiro uma sonda mínima dessa conexão, fora da fonte aprovada. Se ela impedir a composição, entregue
`BLOQUEIO` com a sonda, o erro integral, as configurações exatas nos dois lados e a menor generalização
necessária — possivelmente `auxVal` arbitrário. Não altere, generalize ou enfraqueça silenciosamente
ORDEM-001, ORDEM-002 ou qualquer teorema aceito. Não use `sorry` para atravessar a desconexão.

Se a conexão fechar sem alterar o que foi aceito, conclua os dois ramos com os tipos e custos acima.

## 7. Integração, testes e recibo

Promova `fechar_ramos_decide_pivo` de `PENDING_ACTION_SPECS` para `ACTION_SPECS` somente com:

- módulo `ACorrecaoDaEscalonadora`;
- alvos `custoRamoDecideSome`, `custoRamoDecideNone`, `ramo_decidePivo_some` e `ramo_decidePivo_none`;
- os dois enunciados literais e seus pins canônicos acima;
- requisitos de corpo para as duas definições de custo, sem permitir combustível arbitrário;
- referências semânticas já cadastradas, incluindo `ciclo_da_transformacao`, as duas pontes de `bitPivo`,
  `bloco_restauraDecide`, `bloco_drenaInsereFinal`, `bloco_descarta` e
  `TGLExt.OSolverGF2.inserirEscalonado`;
- a linha de base sha256 `84d0af6ed329bd2f228a62ebf368f32ab6bdf45975f191785efd37b196d1822e`.

Estenda os testes para ação válida, tipo divergente, hash divergente, custo alterado, ordem inválida,
não repetição após reinício e trava. Nenhuma candidata pode ser lida ou compilada antes de o catálogo e os
testes reconhecerem este contrato.

Compile somente com `python compilar_pedra.py ACorrecaoDaEscalonadora`. Para aceitar, entregue fonte,
recibo e log com `rc=0`, `sorry=false`, `axiomas_novos=false`, além da revisão independente. Se não fechar,
entregue a sonda mínima, o erro integral e o estado exato como `BLOQUEIO`, sem `sorry`, `admit`, axioma,
`opaque` ou `unsafe` novos.

Limite: não avance por esta ordem para a correção de topo, a cota da escalonadora ou a pedra 92. O próximo
passo depende da aceitação destes dois ramos pelo Kimi.
