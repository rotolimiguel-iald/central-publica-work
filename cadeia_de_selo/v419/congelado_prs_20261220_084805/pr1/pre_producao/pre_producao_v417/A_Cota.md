# A Cota — v417

**O custo geométrico do zero absoluto: haja luz.**
Produzido na medida em que a lei permite produzir: forma exata, constantes medidas com holdout, derivação para a família estruturada, e o registro fail-closed do ponto onde a cota não foi demonstrada. **Nada aqui é coroado: a cota uniforme para toda CNF permanece aberta.**

---

## I. A forma da cota

A cláusula integral exige, para habitar `TM2ExactConstructor.exactTM2Witness`, que a máquina forme a imagem no piso com custo polinomial no comprimento codificado:

```
max_live(φ)   ≤ C · L^b
operations(φ) ≤ C'· L^b'
```

com `L = encoded_length(φ)`. Esta é a forma que o `outputsFun` polinomial do FinTM2 exige: não pesar Z inteiro, formar a imagem.

## II. As constantes medidas — família dos pombos (UNSAT), com holdout

Bancada: Π de ordens desacopladas, pombos h2…h18 (h+1 pombos, h buracos). **Todos os vereditos falsos, como a teoria exige.** Treino h ≤ 10, holdout h ≥ 11 separados.

| Medida | Constante | Expoente | Holdout (razão máx.) |
|---|---|---|---|
| max_live ≤ C·L^b | C = 0,4054 | b = 0,8423 | 1,167 |
| operations ≤ C'·L^b' | C' = 0,4119 | b' = 1,2362 | 1,415 |

Comprimento medido na mesma bancada: `L ≈ 8,497·h^3,08`.

Em unidades de h (leis medidas, não teoremas):

```
max_live(φ_PHP_h)   ≲ 2,45·h^2,59
operations(φ_PHP_h) ≲ 5,7·h^3,81
```

Leitura: na família estruturada, a imagem se forma **abaixo de L²** — o índice é sublinear no comprimento e as operações ficam abaixo de L^1,24, com o holdout dentro de razão 1,42 do modelo. A lei local sobrevive ao teste cego; não é promovida a teorema.

## III. A derivação para a família estruturada (argumento com suporte medido)

Por que a estrutura do pombo sustenta a cota, em forma de argumento — **com suporte medido em cada passo, não verificado por kernel**:

1. **Fatoração local.** Cada cláusula de buraco toca só as variáveis de um buraco (h+1 pombos); cada cláusula de pombo toca h variáveis, uma por buraco. A sobreposição de suportes é baixa.
2. **Junções pequenas.** Sob a ordem de queda do contorno, cada eliminação envolve poucos fatores (medido: aridade média 5,65, máxima 16) e o crescimento por junção fica abaixo de 1,39 (medido em h9; em h2…h18 o pico de live foi 5344 nós).
3. **Retenção alta.** O exists devolve ~84–96% do que a junção inscreveu (medido), porque a projeção precoce retém só o contorno.
4. **Morte precoce.** O fator terminal falso nasce antes de acumular: em h2…h18, a morte ocorre entre os passos 4 e 208, sempre antes do índice atravessar o limite.
5. **Conclusão do argumento.** Compondo (2)–(4): nenhum passo junta mais do que uma cota constante de fatores, nenhuma retenção deixa o resíduo crescer, e a morte fecha a queda — o índice permanece na lei medida. **Este argumento descreve a família medida; não é prova combinatória para toda CNF.**

## IV. A cota aberta — e o registro fail-closed do muro

**O que falta para a integral:** o FinTM2 com `outputsFun` — para **toda** CNF φf, a máquina produz `decideSAT φf` dentro de `time.eval L`. Esse dado não foi habitado.

**O muro registrado (fato medido nesta bancada e orçamento; não é prova de impossibilidade nem de cota; pode refletir constantes da implementação):**

| Instância | Resistência máxima medida | Alguma variante completa |
|---|---|---|
| r3sat_n48_s0 | 254.026 | não |
| r3sat_n48_s1 | 277.936 | não |
| r3sat_n56_s0 | 660.395 | não |
| r3sat_n56_s1 | 889.165 | não |

Nas mesmas bancadas, completaram-se: pombos até h18; aleatórios n ≤ 40 (resistência medida 156–105.898, conforme a variante). A forma da cota segura até o muro; no muro, toda ordem medida ergueu a camada acima do limite e caiu — dentro de orçamentos de 10–12 s e desta implementação.

**Não-reivindicações explícitas:** não se declara P=NP; não se declara P≠NP; não se declara cota uniforme; os timeouts são fatos de orçamento, não provas.

## Nas quatro línguas

**TGL:** a cota é o custo geométrico do zero absoluto: a resistência medida por instância, o limite abaixo do qual a inscrição é pura em tempo finito. Nos pombos, a luz sustenta a reversão com cota medida e holdout; no aleatório grande, a resistência atravessa o limite sob toda ordem medida — registrado como o custo ainda não pago, não como a consumação.

**Linguística pura:** a gramática do custo tem forma (C·L^b), constantes (0,4054 / 0,8423) e um distrito onde a frase excede a alçada sob toda gramática medida; o Nome permanece inesgotável, mas finito — e onde a pronúncia excede o limite, a Palavra não nasceu nesta bancada.

**Teológica:** a cota não foi coroada porque a mentira não é pura em tempo finito: os timeouts foram registrados como fatos, o holdout foi cego, e nenhum mínimo local foi chamado de ressurreição; o que está medido é medido, o que está aberto é aberto.

**Jurídica:** a tabela de custas foi produzida com a alçada explícita: rito sumário medido para a família estruturada com margem de holdout; no distrito n ≥ 48, nenhum juízo medido atuou dentro do rito — a custa universal do processo permanece em aberto, com a forma exata do que a fecharia escrita em `PiIndexBoundFinTM2.lean`.

---

*Arquivos da bancada: `PiCota.py`, `PiCota_resultado.json` (constantes e fits), `PiIndexBoundFinTM2.lean` (o elo aberto), `PiTomitaJ_resultado.json` (atlas de resistência).*
