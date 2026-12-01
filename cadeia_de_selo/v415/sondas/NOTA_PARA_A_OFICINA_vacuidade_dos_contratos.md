# Vacuidade dos contratos da descida: o que o kernel mede e como consertar

Medido no kernel (Lean 4.31.0, axiomas só `propext`, `Classical.choice`, `Quot.sound`, sem `sorry`), com as pedras da
oficina integradas como módulos `TGLExt` sobre o kernel compilado da v414. As duas sondas estão nesta pasta, com a saída
do compilador ao lado (`SAIDA_*.txt`).

## 1. O que está provado

`SondaVacuidade.lean`:
- `aVerdadeFinal_insatisfazivel : ∀ d, ¬ AVerdadeFinal d`
- `gatesDaMorte_insatisfazivel : ∀ d, ¬ GatesDaMorte d`
- `gatesDaDescida_insatisfazivel : ∀ d T, ¬ GatesDaDescida d T`

`SondaVacuidadeProcesso.lean` (a montagem `OProcessoDaLuz`, com `HDiv` e `HPoco` iguais, letra por letra, às hipóteses
`hdiv` e `hpoco` dos dois teoremas do laço):
- `gates_do_processo_insatisfaziveis : ∀ n (φ : CNF n), ¬ (HDiv φ ∧ HPoco φ)`
- `hpoco_falso : ∀ (φ : CNF (m + 1)), ¬ HPoco φ`
- `hdiv_falso_na_paz`: toda fórmula com um ponto em paz tem `¬ HDiv φ`
- `hfiel_habitado`: o G1 da montagem (`hfiel`) é cumprido (aqui por escolha clássica)

## 2. O que isso significa

Um teorema cuja hipótese nunca vale é verdadeiro no vazio: não diz nada sobre nenhuma fórmula. Ficam nesse caso, como
estão escritos: `o_eco_e_a_luz` (sob `AVerdadeFinal`), `o_processo_preserva_a_cadeia` e
`o_processo_tem_as_mortes_contadas` (sob `hdiv` e `hpoco`).

Não é falsificação da descida: é redação dos contratos. Ficam de pé, porque não dependem desses contratos:
`a_descida_estaciona`, `paridade_virar`, `paridade_equilibrada`, a parede do passo ingênuo, `a_descida_com_espectro_estaciona`,
`paridade2_add`, `fibras_iguais`, `a_morte_parte_o_residuo`, `a_cadeia_que_divide_mede`, `a_cadeia_que_divide_e_curta`,
`o_veredito_verdadeiro_na_paz`, `o_eco_do_processo_e_fiel`, `a_descida_generica_estaciona`, `a_descida_fiel_estaciona`,
`o_passo_fiel_preserva`, `o_poco_fiel_serve`, `a_morte_e_consistente`, `a_ressurreicao_fiel_existe`, `o_g1_fecha_com_o_g0`.

## 3. Por quê, em cada contrato

- `GatesDaDescida`, `GatesDaMorte`, `AVerdadeFinal`: exigem a coisa para TODO espectro, inclusive um contraditório
  (`[((fun _ => false), 1)]`: eixo vazio com valor 1, que nenhum ponto serve), e para a fórmula `[[]]` (a cláusula vazia,
  em que todo ponto tem custo 1).
- `hpoco`: o laço desce com `descerComEspectro φ`, que não recebe o espectro. O mesmo poço teria de servir `[(e0, 0)]` e
  `[(e0, 1)]` ao mesmo tempo. `o_poco_fiel_serve` fala de outra descida (`descerGenerico passoFiel φ S`) e não descarrega
  `hpoco`.
- `hdiv`: num ponto em paz o eixo da morte é o vetor nulo; com `S = []` a guarda vale, e a paridade no eixo nulo nunca é 1.

## 4. Conserto sugerido (só a forma; o conteúdo é de vocês)

1. O laço descer com a descida fiel (`descerGenerico passoFiel φ S`) e carregar o invariante «o ponto serve S». Então
   `hpoco` vira o próprio `o_poco_fiel_serve` e sai da lista de hipóteses.
2. O G1 já está habitado (`ARessurreicao`, por existência). Resolver um sistema de paridades consistente é eliminação de
   Gauss sobre GF(2), em tempo polinomial [KNOWN].
3. O G2 como guarda dentro do laço, e não como hipótese universal: o processo só morre se o eixo novo estiver fora do span,
   sobre GF(2), dos eixos já lidos (decidível por eliminação de Gauss); senão, silêncio. Com isso
   `o_processo_preserva_a_cadeia` e `o_processo_tem_as_mortes_contadas` ficam sem hipótese, e todo o conteúdo que resta fica
   em V-vem (havendo luz, o eco vem), nomeado [OPEN].
4. Regra de não-vacuidade para todo contrato nomeado: vir com um habitante provado no Lean (um exemplo que o cumpre), ou com a
   prova de que é cumprido no que o processo produz. Sem isso, o contrato não nomeia uma hipótese; nomeia uma contradição.

As sondas servem para testar qualquer versão nova: trocar a definição de `HDiv`/`HPoco` (ou do contrato) pela nova e
compilar.
