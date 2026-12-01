---
id: ORDEM-002
estado: NOVA
acao: induzir_ciclo_transforma_pivos
modulo: ACorrecaoDaEscalonadora
titulo: Fechar o ciclo inteiro da transformação dos pivôs antigos
revisao: 2
---

# ORDEM 002 — o ciclo da transformação, por indução sobre os pivôs antigos

A ORDEM-001 foi aceita por revisão independente (`PASS`). A linha de base da fonte é
sha256 `11e74070c367d007d7cbf71a14180adf3271c0cf57f1df1e4383e54d66bc78b6`, com
`bloco_transforma_pivo_apagado` e `bloco_transforma_pivo_aceso` provados. Não refaça esses blocos.

## Objetivo

Acrescentar à `ACorrecaoDaEscalonadora.lean` a composição de TODA a lista de pivôs antigos, não apenas
um pivô, com os seguintes componentes e o teorema principal `ciclo_da_transformacao`.

### 1. A transformação de uma entrada

Defina, com `i : Fin n` sendo a posição do pivô NOVO:

```lean
def transformaPivo {n : ℕ} (ac : Fin n → Bool) (i : Fin n) (vc : ZMod 2)
    (t : (Fin n → Bool) × ZMod 2 × Fin n) :
    (Fin n → Bool) × ZMod 2 × Fin n :=
  if t.1 i then (xorPonto ac t.1, t.2.1 + vc, t.2.2) else t
```

No ramo aceso, o bloco da ORDEM-001 usa `xorPonto ac t.1`; a forma `xorPonto t.1 ac` do
`inserirEscalonado` será ligada depois por `TGLExt.AInvarianciaDaLeitura.xorPonto_com`. Não troque a
prova já aceita.

### 2. Custo e estado depois de toda a lista

Defina `custoCicloTransforma ac i vc R` como a soma, pivô a pivô, de
`custoTransformaPivoAceso n i.val ip.val` quando `t.1 i = true` e
`custoTransformaPivoApagado n i.val ip.val` quando `t.1 i = false`.

Defina `estadoDoCicloTransforma v ac vc i R` por recursão sobre R, aplicando a forma final exata dos
dois blocos da ORDEM-001:

- apagado: `⟨v.fase, none, simboloDeBit (mp i) == SimboloE.b1, v.xored⟩`;
- aceso: `⟨v.fase, none, (some (simboloDeValor (vc = 1))) == some SimboloE.v1, v.xored⟩`.

### 3. O invariante da corrida

O teorema principal deve ter esta forma, com os mesmos dados e sem hipótese extra:

```lean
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
        [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)])
```

Interpretação: cada pivô entra pela codificação invertida; depois de processado, sai pela codificação
direta, transformado apenas se o bit da posição nova estiver aceso. A ordem reversa é intencional e
corresponde à convenção já usada em `ciclo_dos_pivots`.

### 4. A prova

- Caso vazio: um passo por `passo_leTransforma_vazio`, fechando em `transferePivots`.
- Caso `t :: R'`: separe `t = (mp, vp, ip)`; use `bloco_transforma_pivo_apagado` se `mp i = false` e
  `bloco_transforma_pivo_aceso` se `mp i = true`; depois aplique a hipótese de indução a `R'` com
  `pi := encodePivo (transformaPivo ac i vc (mp, vp, ip)) ++ pi₀` e
  `rest := R'.flatMap encodePivoInv`.
- Normalize `List.reverse_cons`, `List.flatMap_append`, `List.flatMap_singleton` e
  `List.append_assoc`, no padrão já usado em `ciclo_dos_pivots`.
- Não introduza hipóteses de existência de luz, consistência, alcance ou não-vacuidade: nenhuma é
  necessária para esta composição operacional.

## Integração com o executor

Esta ação é nova. Antes de executar, registre `induzir_ciclo_transforma_pivos` em `ACTION_SPECS`, com:

- módulo `ACorrecaoDaEscalonadora`;
- teoremas esperados: `ciclo_da_transformacao`, `transformaPivo`, `custoCicloTransforma`,
  `estadoDoCicloTransforma`;
- referências semânticas: `TGLExt.OSolverGF2.inserirEscalonado`,
  `TGLExt.AInvarianciaDaLeitura.xorPonto_com` e os dois blocos aceitos da ORDEM-001;
- a forma do enunciado acima como requisito, sem enfraquecimento;
- a linha de base sha256 `11e74070c367d007d7cbf71a14180adf3271c0cf57f1df1e4383e54d66bc78b6`.

Estenda os testes para cobrir a ação nova, ordem inválida, não repetição após reinício e trava. Não
execute nada antes de o catálogo reconhecer a ação e o teste passar.

## Recibo e limite

Compile somente com `python compilar_pedra.py ACorrecaoDaEscalonadora`. Entregue fonte, recibo e log com
`rc=0`, `sorry: false`, `axiomas_novos: false`. Se não fechar, entregue a sonda mínima, o erro integral e
o estado exato como BLOQUEIO, sem `sorry` e sem axioma novo.

Não avance automaticamente para `decidePivo`, a correção de topo ou a pedra 92. O próximo passo é ordem
do Kimi depois de aceitar este ciclo.
