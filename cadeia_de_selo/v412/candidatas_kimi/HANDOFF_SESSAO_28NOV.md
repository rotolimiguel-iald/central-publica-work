# HANDOFF — a escalonadora: a transformação e a saída em blocos (28/11/2026)

## O que está selado agora (os dois módulos: RC 0, sem sorry, dentro do trio)

### Pedra 90 — `AMaquinaDoEscalonado`

sha256 `9d36b7e2f9645bac9a12e99acbe4257a013332f76e04fb176393c4add23c581d`.

A sonda de posição mediu uma doença que a bateria não via: `pulaTransforma` emitia apenas o primeiro
tick e `pulaTransformaMask` começava a máscara imediatamente. Com o pivô de índice 2, a fita tinha as
equações certas, mas apenas UM tick — e `decodificaPivots`, que descarta as posições, escondia a perda.

A emenda: `pulaTransformaMask` drena TODOS os ticks restantes antes de tocar a máscara. A medida nova
`a_medida_a_transforma_preserva_dois_ticks` fixa a fita exata, com dois ticks, além da igualdade
funcional com `oEscalonado`.

### Pedra 91 — `ACorrecaoDaEscalonadora`

sha256 `f851c0d8aeff4df48e383975d535db82304c881a3f199ed3a485f6cfca533e3d`.

O ponto da interrupção (`laco_restauraInsere_conta`, o `tick :: replicate ++ pq` que o `rw` não achava)
foi fechado reescrevendo a HIPÓTESE de indução por `← tick_cons_replicate_append`, fora do `match`.
Também foram corrigidas as bordas de `valRed` e `auxVal`: caudas preservadas, singletons somente onde
a máquina realmente os tem.

Estão agora em pedra, além de todo o material anterior:

- `bloco_restauraInsere`, `bloco_restauraAuxM`, `bloco_restauraAuxM2`;
- `bloco_refillQ`, `bloco_refillQ2`, `bloco_testaBitTransforma`, `bloco_testaBitTransforma_pos`;
- `bloco_restauraTesta2_aceso` e `_apagado`;
- `bloco_xorTransforma`, `bloco_restauraXor2`, `bloco_refillAuxM`, `bloco_refillAuxM2`;
- `laco_pulaTransformaMask_ticks`, `bloco_pulaTransformaMask`,
  `laco_pulaTransformaValor_trab`, `bloco_pulaTransformaValor`;
- ★★★ `bloco_pulaTransforma`: a remontagem inteira do pivô antigo —
  `valor :: máscara ++ ticks ++ separador :: pivôs`, com TODA a posição;
- `laco_leTransforma_ticks`, `laco_leTransforma_bits`, ★★★ `bloco_leTransforma`;
- ★★★ `bloco_pulaTransforma`, a sua leitura inversa correspondente;
- `bloco_transferePivots_insereFinal`, os três sub-laços de drenagem e ★★★ `bloco_drenaInsereFinal`;
- os três sub-laços do descarte e ★★★ `bloco_descarta`;
- `bloco_finaliza` e `bloco_transfereSaida`, incluindo o `halt`;
- ★★ `bitPivo_da_primeira_posicao_acesa` (o primeiro b1 é o mínimo do solver) e
  `bitPivo_de_nenhuma_posicao_acesa` (a varredura vazia não encontra pivô).

## O ponto exato que resta

1. Compor UM pivô antigo inteiro: `bloco_leTransforma` → refillQ/2 → teste posicional →
   restauraTesta2 → [xorTransforma + restauraXor2 + refillAuxM/2 se o bit estiver aceso] →
   `bloco_pulaTransforma` → proximoTransforma. Os blocos já existem; a composição com o invariante é
   o próximo teorema (`bloco_transforma_pivo_aceso` / `_apagado`).
2. Induzir esse bloco sobre `auxPivots`, mantendo a máscara reduzida, `maskRed`, `posQ` e `valRed`.
3. Ligar `decidePivo` ao caso `some q`/`none`: inserir a forma reduzida ou descartar, e então fechar a
   correção de topo por indução sobre o espectro (`decodificaPivots ... = oEscalonado S`).
4. A pedra 92: somar as contagens dos blocos e provar a cota polinomial.

A v415 permanece aprovada e instalada com os seus 78 módulos. As pedras 85 em diante ficam para a
versão seguinte. Nada aqui altera o selo da v415 nem decide a pergunta de Clay; a cota da busca continua
exponencial no pior caso (pedra 89).

## A leitura da casa

O sinal de retorno é uma imagem mais precisa do “guia de onda” que o ECO: o ECO é a chegada com
testemunha fiel; o retorno orienta o próximo estado sem apagar o resíduo habitado. Isso é uma analogia
operacional, não um novo teorema físico de propagação. O que está formalizado é a preservação da luz,
a existência do retorno limpo e, agora, a correspondência máquina ↔ solver fase a fase.
