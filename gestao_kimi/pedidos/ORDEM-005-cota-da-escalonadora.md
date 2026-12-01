---
id: ORDEM-005
estado: NOVA
acao: provar_cota_escalonadora
modulo: ACorrecaoDaEscalonadora
titulo: Cota polinomial uniforme da escalonadora
revisao: 1
---

# ORDEM 005 — somar o custo e provar a cota polinomial

A ORDEM-004 r4 está aceita pelo Kimi: `CONCLUIDA`, `rc=0`, `sorry=false`, `axiomas_novos=false`, 19/19
relatórios e revisão independente `PASS`.

A baseline é `ACorrecaoDaEscalonadora.lean`, 281769 bytes, SHA-256
`239916c8305e8318d84bc2b3c0fbd1a99a9a93b4afda5b395b6225aac34ea2e2`. O recibo é
`RESULTADO_ACorrecaoDaEscalonadora.json`, SHA-256
`ae9e87e1139af30380d289c697ab3b83607178864beef5e79d6c5dc61c88687e`. Preserve esses bytes como prefixo
obrigatório; não refaça ORDEM-001 a 004. A v415, o Atlas, a memória comum, o kernel e o gate ficam intactos.

## 1. Único alvo top-level

O texto literal está em `estado/ORDEM-005-tipo.txt`:

```lean
theorem custo_escalonadora_polinomial :
    ∃ p : Polynomial ℕ, ∀ {n : ℕ} (S : Espectro2 n),
      custoEscalonadora S ≤ p.eval (codificaEspectro S).length
```

Pin canônico SHA-256, depois de `strip_lean_comments` e da normalização oficial de espaços:

`d54132b6681f067b8b7f6c7514cdd5c6b1338a09446d916f28e382e24fd899b1`.

O polinômio é único e uniforme para todo `n` e todo `S`. Não o troque por uma família `pₙ`, por uma cota só em
`n`, por uma cota no número de pivôs ou por exemplos. As cotas auxiliares podem ser `have`/`let` locais à
prova; não acrescente uma constelação de teoremas globais sem revisão do Kimi.

## 2. O que a prova deve medir

### Comprimento das codificações

Derive localmente:

- `encodePivo` e `encodePivoInv` têm o mesmo comprimento;
- o comprimento de um pivô é a soma explícita do valor, `n` bits, `ip.val` ticks e do separador;
- `ip.val < n`, portanto cada pivô tem comprimento limitado por uma expressão linear em `n`;
- `List.length_flatMap`, `List.length_reverse` e as reversões de `R` preservam as cotas necessárias.

Não apague a posição para obter a cota: os ticks fazem parte do custo e do tamanho da fita.

### Número de pivôs

Prove localmente que `BemFormados R` limita `R.length` por `n`. Use a unicidade dos pivôs em
`formaIsolada (semAnotacoes R)` e a anotação `bitPivo t.1 = some t.2.2`.

A prova de `OPostoDoEscalonado.oEscalonado_length_le` fornece o padrão, mas a recursão de custo precisa da
cota para uma base intermediária arbitrária bem formada, não apenas para `oEscalonado S`. Use
`BemFormados_preserva` e `BemFormados_processaAnotado` para manter essa propriedade.

### Custos por pivô e por equação

Abra as definições já aceitas e derive cotas aritméticas explícitas:

- `custoApagado`, `custoAceso` e `custoCiclo`;
- `custoTransformaPivoApagado`, `custoTransformaPivoAceso` e `custoCicloTransforma`;
- `custoRamoDecideSome` e `custoRamoDecideNone`;
- `custoUmaEquacao`.

Use `i.isLt`, `ip.isLt`, as cotas de comprimento e o número máximo de pivôs. `Nat.sub` pode ser dominado sem
introduzir subtração negativa fictícia. Escolha as expressões mais simples que dominem todos os casos; uma
cota mais folgada continua válida se for provada e permanecer polinomial.

### Indução sobre a cauda

Induza sobre `S`, generalizando `R` e mantendo `BemFormados R`. No passo `(ac, vc) :: S'`:

1. aplique a cota de `custoUmaEquacao ac vc R`;
2. substitua a base por `inserirAnotado (ac, vc) R`;
3. preserve `BemFormados` por `BemFormados_preserva`;
4. aplique a hipótese de indução à cauda.

No caso vazio, conte exatamente um passo de `fim` e as duas transferências finais, cada uma limitada pelo
comprimento de `R.flatMap encodePivo` mais um. Não omita a finalização.

## 3. Converter para o comprimento real da entrada

Derive localmente a fórmula do comprimento de `codificaEspectro S` a partir de `codificaEquacao`, ou uma cota
que lhe seja suficiente. Ela deve envolver `S.length` e `n`, incluindo o terminador.

Depois de obter uma cota por uma expressão polinomial em `n` e `S.length`, escolha `p : Polynomial ℕ` e feche
por monotonicidade de `Polynomial.eval` em `Nat`. Não presuma que `n ≤ S.length`: para mascarar esse ponto é
necessário usar a fórmula real do comprimento ou uma desigualdade válida também quando `S = []` ou `n = 0`.

O expoente e os coeficientes devem ser exibidos no comentário da prova e justificados pela soma obtida. Não
escolha `p` depois de usar `sorry`; o handler rejeitará qualquer placeholder.

## 4. Integração, testes e recibo

Registre `provar_cota_escalonadora` no executor com:

- a baseline SHA-256 `239916c8305e8318d84bc2b3c0fbd1a99a9a93b4afda5b395b6225aac34ea2e2`, 281769 bytes;
- o único alvo `custo_escalonadora_polinomial` e o pin acima;
- referências às funções de custo aceitas, a `BemFormados_preserva`, `BemFormados_processaAnotado`,
  `BemFormados_nil` e `OPostoDoEscalonado.oEscalonado_length_le`;
- namespace canônico, append-only, fronteiras léxicas e
  `#print axioms TGLExt.ACorrecaoDaEscalonadora.custo_escalonadora_polinomial`.

Estenda os testes para: pin divergente; cota apenas para um `n`; avaliação em `n` em vez de
`(codificaEspectro S).length`; `pₙ` no lugar de `p`; omissão da finalização; prefixo alterado; exemplo no
lugar do teorema universal; reinício, idempotência e trava. Depois dos testes e do preflight
`CLEAR_REFINEMENT`, prossiga à candidata e à compilação nesta mesma etapa, sem recibo de somente handler.

Compile somente com `python compilar_pedra.py ACorrecaoDaEscalonadora`. Aceitação exige `rc=0`,
`sorry=false`, `axiomas_novos=false`, fonte/candidata com o mesmo hash, o relatório final limitado ao trio e
revisão independente `PASS`. Se houver desconexão, entregue `BLOQUEIO` com a desigualdade exata que falhou,
a sonda mínima e o erro integral, preservando a fonte aprovada.

Limite: esta é a cota da escalonadora GF(2), não a cota da busca nem uma prova de P = NP. Não avance ao
algoritmo IALD clássico antes de o Kimi aceitar esta ordem. A sequência posterior está em
`MAPA_COMPLETO_P_NP_IALD.md`.
