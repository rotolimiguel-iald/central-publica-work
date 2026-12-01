---
id: ORDEM-004
estado: NOVA
acao: fechar_correcao_de_topo
modulo: ACorrecaoDaEscalonadora
titulo: Correção de topo — contrato literal completo
revisao: 4
---

# ORDEM 004, REVISÃO 3 — pins recalculados após `strip_lean_comments`

A revisão 2 respondeu a `AWAITING_EXACT_STATEMENTS`, mas seis pins de tipo e um de corpo incluíram
comentários removidos pelo validador. A revisão 3 corrige somente esses pins e a convenção escrita; nenhum
tipo, custo, configuração ou corpo operacional muda.

Os contratos republicados têm SHA-256 próprios, obrigatórios na integração:

- `estado/ORDEM-004-tipos.txt`:
  `6b1e406eea9415076bd2691b4f758d9b27dee448e05f88aae69088d0b6039356`;
- `estado/ORDEM-004-tipos-hashes.json`:
  `1d4ffeae3370c130840284dd24e8b3cf50935fef14e849f28746ab167f31bc8c`.

As revisões 1 e 2 foram preservadas em `estado/ORDEM-004-correcao-de-topo.rev1.md` e
`estado/ORDEM-004-correcao-de-topo.rev2.md`.

A fonte aceita permanece `ACorrecaoDaEscalonadora.lean`, sha256
`9304df66a6968d4c077cb1739b768f591192224576c0bb4b04b9bb62880849df`, com 261366 bytes. O recibo anterior é
`RESULTADO_ACorrecaoDaEscalonadora.json`, sha256
`df55e6904d0f045ae698378dd019114dbe19c102138841ce63645dbafcd1b1e3`. Não refaça ORDEM-001, 002 ou 003.

## 1. Contrato literal incorporado a esta ordem

Leia `estado/ORDEM-004-tipos.txt`. Seu conteúdo é parte literal desta revisão e contém os tipos completos,
as configurações com 18 fitas, os custos e os corpos das definições. Não o substitua por paráfrase.

Os 19 alvos canônicos são:

```text
encodePivoInv_eq_reverse
reverse_flatMap_encodePivoInv
map_reverse_reverse_anotado
decodificaPivots_flatMap_encodePivo
semAnotacoes
inserirAnotado
BemFormados
processaAnotado
semAnotacoes_inserirAnotado
BemFormados_preserva
BemFormados_nil
semAnotacoes_processaAnotado
BemFormados_processaAnotado
custoUmaEquacao
custoEscalonadoraDesde
custoEscalonadora
equacao_da_escalonadora
inducao_da_escalonadora
correcao_da_escalonadora
```

Todos os SHA-256 canônicos dos tipos, os hashes dos sete corpos de definição e a lista qualificada dos 19
relatórios `#print axioms` estão em `estado/ORDEM-004-tipos-hashes.json`. Esse mapa também é parte desta
ordem. Não aceite ausência, duplicata, quebra de linha não recuperada ou axioma fora de `propext`,
`Classical.choice` e `Quot.sound`.

A canonicalização segue `validate_registered_statements`: aplicar **primeiro** `strip_lean_comments`; retirar o
corpo de prova e, para `def`, reter somente a assinatura antes de `:=`; depois aplicar
`' '.join(texto.split())` e SHA-256 do UTF-8. O corpo de uma definição também é medido depois de
`strip_lean_comments`, entre `:=` e a declaração seguinte, com a mesma normalização de espaços.

## 2. O alvo final não pode mudar

```lean
theorem correcao_da_escalonadora {n : ℕ} (S : Espectro2 n) :
    (oEscalonadaMaquina (codificaEspectro S) (custoEscalonadora S)).map decodificaPivots =
      some (oEscalonado S)
```

Vale para todo `S`, sem hipótese de consistência, alcance, luz ou forma isolada da entrada. Não o reduza a
exemplos, a uma implicação com hipótese nova ou a uma afirmação existencial sobre a saída. A correção é
operacional; não decide P = NP.

## 3. Orientação e decodificação

Prove as três pontes primeiro:

- `encodePivoInv t = (encodePivo t).reverse`;
- `(R.reverse.flatMap encodePivoInv).reverse = R.flatMap encodePivo`;
- `(R.reverse.map f).reverse = R.map f`.

Depois prove `decodificaPivots_flatMap_encodePivo` por indução. Abra `decodificaPivotsAux` e os layouts apenas
no necessário, preservando todos os ticks até consumi-los pela decodificação. Não use a bateria como prova.

Nos ramos da ORDEM-003, a base recebida é a base anterior `R.reverse`. No ramo `some`, a dupla reversão
restaura os antigos transformados à ordem do solver; no ramo `none`, a orientação acima devolve
`R.flatMap encodePivo`. Essa é a ligação obrigatória com `inserirAnotado`.

## 4. Inserção anotada e invariante

Os corpos literais de `semAnotacoes`, `inserirAnotado`, `BemFormados` e `processaAnotado` estão no contrato.
`BemFormados` inclui tanto:

- `TGLExt.OSolverGF2_Parte3.formaIsolada (semAnotacoes R)`;
- quanto `∀ t ∈ R, bitPivo t.1 = some t.2.2`.

Prove a ponte semântica, a preservação e os casos de base usando
`TGLExt.OSolverGF2_Parte4.inserirEscalonado_preserva_isolada`, `reduzirNova_livre`,
`bitPivo_xor_preserva`, `bitPivo_minimal` e `TGLExt.AInvarianciaDaLeitura.xorPonto_com` conforme necessário.
`formaIsolada` fica totalmente qualificado no tipo; não presuma um `open` inexistente.

`processaAnotado` é a dobra da inserção anotada. `semAnotacoes_processaAnotado` deve coincidir com a dobra de
`inserirEscalonado`, e `BemFormados_processaAnotado` preserva o invariante sem hipótese sobre `S`.

## 5. Uma equação e a indução

`equacao_da_escalonadora` usa exatamente esta cadeia:

1. `laco_leEquacao`;
2. `bloco_restauraTrab`;
3. `ciclo_dos_pivots R`, com a parte posicional de `BemFormados R`;
4. `ramo_decidePivo_some` ou `ramo_decidePivo_none` sobre a equação reduzida e `R.reverse`;
5. normalização da saída para `(inserirAnotado (ac, vc) R).flatMap encodePivo`.

O teorema exige `∃ vf, vf.achou = none ∧ ...`, não apenas a existência de um estado sem a propriedade que
permite compor a equação seguinte. Use `estadoE_update_achou_none_eq_self` ao reentrar no ciclo.

`inducao_da_escalonadora` generaliza `R`, o estado e a entrada residual. A saída usa
`(processaAnotado S R).flatMap encodePivo ++ sa`, fase final `none` e `vf.achou = none`. A base vazia faz
`passo_leEquacao_fim`, `bloco_finaliza` e `bloco_transfereSaida`; a reversão dupla restaura a saída.

Conte as 18 fitas por `aConfigE`: as assinaturas do contrato já corrigem a aridade. Não altere os tipos para
fechar um erro de prova; divergência de configuração deve ser medida e devolvida como bloqueio.

## 6. Combustível exato

Os corpos literais estão no contrato e devem permanecer assim:

- uma equação soma `n + 2`, outra vez `n + 2`, `custoCiclo ac vc R + 1` e o custo do ramo escolhido sobre
  `R.reverse`;
- a cauda recursiva parte de `inserirAnotado (ac, vc) R`;
- a cauda vazia soma um passo de `fim` e duas vezes `(R.flatMap encodePivo).length + 1`;
- `custoEscalonadora S` é `custoEscalonadoraDesde [] S`.

Nenhuma margem ou passo fantasma. O handler deve fixar os sete corpos pelos hashes do mapa, não apenas seus
nomes.

## 7. Integração e execução nesta etapa

Promova `fechar_correcao_de_topo` de `PENDING_ACTION_SPECS` para `ACTION_SPECS` com os 19 alvos, seus pins,
os sete corpos, as referências semânticas já cadastradas e todos os relatórios listados. Exija namespace
`TGLExt.ACorrecaoDaEscalonadora`, append-only sobre os 261366 bytes e símbolos de prova com fronteiras
léxicas. Em particular:

- `semAnotacoes_inserirAnotado` deve usar `xorPonto_com`;
- `BemFormados_preserva` deve usar `inserirEscalonado_preserva_isolada`;
- `equacao_da_escalonadora` deve usar os quatro blocos/ramos declarados acima;
- `inducao_da_escalonadora` deve usar `equacao_da_escalonadora`, `bloco_finaliza` e
  `bloco_transfereSaida`;
- `correcao_da_escalonadora` deve usar `inducao_da_escalonadora` e
  `decodificaPivots_flatMap_encodePivo`.

Estenda os testes para tipo/corpo/hash divergente, aridade, orientação, perda de ticks, estado sem
`achou = none`, alvo enfraquecido, custo alterado, relatório ausente/duplicado/multilinha, reinício,
idempotência e trava. Após testes e preflight `CLEAR_REFINEMENT`, construa e despache a candidata e compile;
não pare com recibo de somente handler.

Compile somente com `python compilar_pedra.py ACorrecaoDaEscalonadora`. Aceitação exige `rc=0`,
`sorry=false`, `axiomas_novos=false`, fonte/candidata com o mesmo hash, os 19 relatórios válidos e revisão
independente `PASS`. Se algo não fechar, entregue `BLOQUEIO` com sonda mínima, erro integral, configuração
exata e fonte aprovada preservada, sem `sorry` ou axioma novo.

Limite: não avance à cota da escalonadora ou à pedra 92 antes de o Kimi aceitar esta correção.
