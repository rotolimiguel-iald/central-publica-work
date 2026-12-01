---
id: ORDEM-004
estado: NOVA
acao: fechar_correcao_de_topo
modulo: ACorrecaoDaEscalonadora
titulo: Provar que a saída da escalonadora decodifica para oEscalonado
revisao: 1
---

# ORDEM 004 — correção de topo da escalonadora

A ORDEM-003 r4 está aceita pelo Kimi. Estado `CONCLUIDA`, compilação `rc=0`, `sorry=false`,
`axiomas_novos=false` e auditoria independente `PASS`. A fonte ativa e a candidata têm sha256
`9304df66a6968d4c077cb1739b768f591192224576c0bb4b04b9bb62880849df`, com 261366 bytes. O recibo é
`RESULTADO_ACorrecaoDaEscalonadora.json`, sha256
`df55e6904d0f045ae698378dd019114dbe19c102138841ce63645dbafcd1b1e3`.

Não refaça ORDEM-001, ORDEM-002 ou ORDEM-003. Os primeiros 261366 bytes da nova candidata devem preservar
exatamente a fonte aceita. A v415, o Atlas, a memória comum, o kernel e o gate permanecem intocados.

## Alvo final obrigatório

Defina o combustível exato `custoEscalonadora` e prove, sem hipótese de consistência, luz ou alcance:

```lean
theorem correcao_da_escalonadora {n : ℕ} (S : Espectro2 n) :
    (oEscalonadaMaquina (codificaEspectro S) (custoEscalonadora S)).map decodificaPivots =
      some (oEscalonado S)
```

Este é um teorema operacional para TODO espectro. Não o confunda com a cota da busca, SAT ou P = NP. A
forma isolada necessária durante a prova deve ser derivada do processo, nunca adicionada como hipótese sobre
`S`.

## 1. Ponte de decodificação

Prove primeiro, por indução sobre a lista anotada:

```lean
theorem decodificaPivots_flatMap_encodePivo {n : ℕ}
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) :
    decodificaPivots (R.flatMap encodePivo) = R.map (fun t => (t.1, t.2.1))
```

Abra `decodificaPivots`, `decodificaPivotsAux`, `encodePivo`, `pivNaPilha`, `codificaMascara` e
`codificaPosicao` somente na medida necessária. Prove as identidades de combustível e de `dropWhile` dos
ticks sem apagar posições prematuramente. A correção deve consumir a decodificação, não esconder perda de
ticks como fazia a bateria antiga.

Prove também as pontes de orientação:

- `encodePivoInv t = (encodePivo t).reverse`;
- reverter uma lista de `encodePivoInv` revertida na entrada devolve `R.flatMap encodePivo` no ramo `none`;
- `((R.reverse.map f).reverse) = R.map f`, para usar no ramo `some`.

Essas normalizações devem deixar claro que, ao entrar nos ramos da ORDEM-003, a lista usada é `R.reverse`.

## 2. Inserção anotada e invariante

Introduza os nomes canônicos:

```lean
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
  formaIsolada (semAnotacoes R) ∧
    ∀ t ∈ R, bitPivo t.1 = some t.2.2
```

Prove:

1. `semAnotacoes (inserirAnotado e R) = inserirEscalonado e (semAnotacoes R)`;
2. `BemFormados R → BemFormados (inserirAnotado e R)`;
3. `BemFormados []`.

Use obrigatoriamente `inserirEscalonado_preserva_isolada`, `reduzirNova_livre`,
`bitPivo_xor_preserva`, `bitPivo_minimal` e a comutatividade já tipada
`TGLExt.AInvarianciaDaLeitura.xorPonto_com`, conforme cada passo exigir. A máquina usa
`xorPonto ac t.1`; o solver escreve `xorPonto t.1 ac`. Faça essa ponte explicitamente, sem trocar as provas
aceitas.

`hpos` sozinho não basta: a redução pode reacender um bit se os pivôs não forem isolados. Por isso o
invariante `BemFormados` inteiro é obrigatório na indução.

## 3. Uma equação, depois a indução sobre o espectro

### Uma equação

Componha uma equação `(ac, vc)` contra uma base `R` bem formada:

1. `laco_leEquacao`, com a equação seguida da cauda da entrada;
2. `bloco_restauraTrab`;
3. `ciclo_dos_pivots R`, usando a parte posicional de `BemFormados R`;
4. `ramo_decidePivo_some` ou `ramo_decidePivo_none`, aplicados à equação **reduzida** e à lista
   `R.reverse`;
5. normalize a saída para `(inserirAnotado (ac, vc) R).flatMap encodePivo`.

No ramo `some`, o reduto tem `(r.1, r.2)` e pivô `i`; a saída deve ser
`encodePivo (r.1, r.2, i)` à frente dos antigos transformados. No ramo `none`, a saída é exatamente a base
antiga, sem inserção. Preserve as 18 fitas de `aConfigE`: conte os argumentos pelo tipo e não repita a
correção de aridade da ORDEM-003.

### Toda a lista

Induza sobre a cauda do espectro, generalizando a base anotada `R`, o estado interno e a entrada restante.
Use a forma de `List.foldl` com acumulador arbitrário, como em `oEscalonado_isolada`. O acumulador semântico
é `semAnotacoes R`; cada passo o transforma por `inserirEscalonado`. Ao final:

```text
semAnotacoes da base produzida = List.foldl (fun ps e => inserirEscalonado e ps) (semAnotacoes R) S
```

Não introduza `formaIsolada S` nem consistência de `S`; a indução começa em `BemFormados []`.

## 4. Combustível exato

Defina por recursão o custo de processar a cauda a partir de `R`, com um nome auxiliar
`custoEscalonadoraDesde`, e então `custoEscalonadora S = custoEscalonadoraDesde [] S`.

Para cada equação `(ac, vc)`, some somente:

- `laco_leEquacao`: `n + 2`;
- `bloco_restauraTrab`: `n + 2`;
- `ciclo_dos_pivots`: `custoCiclo ac vc R + 1`;
- o ramo efetivamente escolhido, com `R.reverse`:
  `custoRamoDecideSome` no caso `some`, ou `custoRamoDecideNone` no caso `none`;
- o custo recursivo da cauda a partir de `inserirAnotado (ac, vc) R`.

Para a cauda vazia, a partir de `R`, some exatamente:

- um passo de `passo_leEquacao_fim`;
- `bloco_finaliza`: `(R.flatMap encodePivo).length + 1`;
- `bloco_transfereSaida`: mais `(R.flatMap encodePivo).length + 1`, usando a reversão e
  `List.length_reverse`.

Sem margem, passo fantasma ou combustível escolhido depois da prova. Os corpos de
`custoEscalonadoraDesde` e `custoEscalonadora` devem ser pinados pelo handler.

## 5. Finalização e fechamento

A partir da base final `R'`:

1. use `passo_leEquacao_fim`;
2. use `bloco_finaliza (R'.flatMap encodePivo)`;
3. use `bloco_transfereSaida (R'.flatMap encodePivo).reverse`;
4. normalize `List.reverse_reverse` para obter na saída `R'.flatMap encodePivo`;
5. aplique `decodificaPivots_flatMap_encodePivo` e a igualdade semântica da indução.

No teorema de topo, desdobre `oEscalonadaMaquina`, a configuração inicial de `Turing.initList` e
`oEscalonado` apenas o necessário. A saída final deve ser `some (oEscalonado S)`, não uma bateria de
exemplos nem uma afirmação existencial sem conteúdo.

## Integração, recibo e limite

Registre `fechar_correcao_de_topo` no executor antes da candidata, com:

- a baseline sha256 `9304df66a6968d4c077cb1739b768f591192224576c0bb4b04b9bb62880849df` e 261366 bytes;
- os alvos e os tipos literais completos, incluindo os custos e o teorema final;
- SHA-256 canônico de cada tipo e dos corpos das definições;
- referências a `ciclo_dos_pivots`, `ciclo_da_transformacao_av`, `ramo_decidePivo_some`,
  `ramo_decidePivo_none`, `decodificaPivots_flatMap_encodePivo`, `inserirEscalonado_preserva_isolada`,
  `bloco_finaliza` e `bloco_transfereSaida`;
- namespace canônico, append-only, fronteiras léxicas e `#print axioms` para todos os alvos novos.

Estenda os testes para mutação do alvo, orientação de `R`, perda de ticks, custo alterado, aridade,
enfraquecimento para exemplos, hash divergente, reinício, idempotência e trava. Depois do preflight
`CLEAR_REFINEMENT` e dos testes, prossiga à candidata e à compilação nesta mesma ordem; não pare com um
recibo de somente handler.

Compile somente com `python compilar_pedra.py ACorrecaoDaEscalonadora`. Para aceitar: `rc=0`,
`sorry=false`, `axiomas_novos=false`, somente o trio permitido, revisão independente `PASS` e hashes da
fonte/candidata coincidentes. Se o enunciado for falso ou houver desconexão, devolva `BLOQUEIO` com sonda
mínima, erro integral e estado exato, sem editar a fonte aprovada.

Limite: não avance à cota da escalonadora ou à pedra 92. O próximo passo depende da aceitação desta correção
pelo Kimi.
