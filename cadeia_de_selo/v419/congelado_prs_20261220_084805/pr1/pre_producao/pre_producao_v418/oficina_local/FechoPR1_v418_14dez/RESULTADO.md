# PR 1 · O que a sucessão lê na largura três

**[REAL · Lean local]** A consulta do PR identificou dois operadores. A projeção semântica conserva todos os modelos e é idempotente. A sucessão concreta produz consequências corretas por resolução. No exemplo abaixo, a cláusula vazia pertence ao fecho semântico e fica ausente de **todas** as sucessões concretas de largura três. A diferença está formalizada em [LocalPR418.exact_gap](v2/Tetra.lean).

## A evolução conferida

O [primeiro recorte](PR.json) usa concatenação de listas no resolvente. O [segundo recorte](v2/PR.json) introduz a remoção de literais repetidos por `List.dedup`. Os dois arquivos JSON apontam aos fontes exatos no GitHub. O segundo recorte é o que se usa abaixo. O diretório raiz guarda os controles anteriores.

Em [OFechoComoProjecao](v2/OFechoComoProjecao.lean), `a_resposta_esta_no_ponto_fixo` estabelece a equivalência entre a ausência de Nome e a presença da cláusula vazia no fecho definido sobre todos os modelos. Em [OFechoTruncado](v2/OFechoTruncado.lean), `o_fecho_truncado_e_correto` estabelece que encontrar a vazia em qualquer rodada prova ausência de Nome. A recíproca ficou explicitamente aberta no PR. O exemplo preserva os dois resultados e exclui essa recíproca para k=3.

## Um tetraedro, seis letras, dezesseis cláusulas

Cada aresta tem um bit. As quatro equações nos vértices são

    a ⊕ b ⊕ c = p
    a ⊕ d ⊕ e = 0
    b ⊕ d ⊕ f = 0
    c ⊕ e ⊕ f = 0

Em cada vértice, proibimos as quatro palavras de paridade errada com uma cláusula de três literais por palavra. Somando as quatro equações módulo dois, cada letra aparece duas vezes. Resta 0 = p. Se p=1 a fórmula é impossível. Se p=0 há oito soluções. Os bits a, b e d são livres e os outros três ficam determinados.

**[REAL · Lean local]** `tetra_unsat` prova a impossibilidade inclusive para o verificador de listas de tamanho arbitrário usado no PR. `tetra_sat` fornece uma testemunha para o controle. A contagem de oito foi conferida por enumeração independente em Python. A prova `invariant` mostra por indução que toda linha gerada no caso impossível contém uma das cláusulas de entrada ou é tautológica. Nenhuma dessas alternativas admite a vazia.

**[DERIVED]** A razão estrutural é que dois vértices diferentes compartilham apenas a aresta pivô. Resolvê-los de verdade exige quatro letras restantes. No mesmo vértice, dois padrões proibidos que diferem no pivô diferem em pelo menos mais uma letra. O resolvente é tautológico. Quando falta o pivô de um dos lados, uma das cláusulas inteiras sobrevive. A prova formal cobre as rodadas seguintes, inclusive as tautologias que o código mantém.

## Medições e cota

| Carga p | Modelos | Linhas brutas na primeira rodada | Cláusulas ordenadas distintas por rodada | Vazia na largura 4 com normalização |
|---|---:|---:|---|---|
| 0 | 8 | 160 | 16, 80, 238, 408, 444, 444 | Ausente |
| 1 | 0 | 160 | 16, 80, 265, 388, 418, 418 | Presente |

**[REAL · Python]** [Resultados atuais](v2/check.json). A coluna de cláusulas distintas elimina só a multiplicidade de linhas completas, preservando sua ordem interna e as tautologias. É lícito calcular assim o suporte, pois a existência de um par de pais depende apenas da presença de ambos. A comparação com largura 4 usa outra implementação de resolução, com conjuntos de literais, pivôs opostos e remoção de tautologias. O valor 418 é a cardinalidade desse suporte no exemplo, sem relação matemática com o número da versão.

**[DERIVED]** Para k ≥ 3 o mesmo argumento de resolução normalizada funciona no grafo completo de k+1 vértices, cada qual com uma equação de k letras. Entre vértices sobram 2k−2 > k letras. A [bancada](v2/check.py) verificou os casos k=3,4,5. Isso exclui a regra de sempre truncar na largura da própria entrada nessa família. Não dá um limite inferior para todos os algoritmos de SAT.

**[DERIVED]** A cota de (2n+1)^k + 1 sucessões do PR conta conjuntos de palavras em k posições. O código `passoK` anexa uma lista. Com n=k=1 e entrada [[x]], cada par devolve [x]. A lista cresce por m' = m + m², mesmo com a remoção de literais repetidos. As quatro primeiras rodadas dão 2, 6, 42 e 1.806 linhas, para uma única cláusula distinta. O controle materializou até essa quarta rodada.

Uma implementação que guarda cada linha uma vez e agenda cada par ordenado apenas quando o último dos dois pais chega precisa testar no máximo nQ² combinações de pivô e par, onde Q = m + (2n+1)^k e os literais usam as n letras. Incluem-se as m entradas eventualmente longas. É preciso cobrar a construção, a comparação e a inserção. Varreduras diretas sobre esse catálogo ainda custam tempo polinomial para k fixo. Essa é uma proposta de implementação e contagem em texto. A completude continua independente desse ganho.

## Implicação para a bancada

A contradição sai imediatamente por cancelamento de paridade. A continuação concreta é manter as equações afins reconhecidas ao lado das cláusulas, permitindo deduções de paridade com custo declarado. A extração de blocos afins, o tratamento da parte restante e o custo da decisão para toda CNF ainda requerem prova. A [análise da quarta entrada](../Fatoracao_v418_14dez/RESULTADO.md) explica o risco de supor que uma projeção semântica já esteja disponível.

**[OPEN]** P versus NP permanece em aberto. A verificação não altera o PR, o kernel canônico nem o gate.

## Reprodução local

Em cada uma das duas pastas, `combine.py` confere os hashes e reúne os dois módulos, substituindo o segundo import local pela presença do primeiro corpo no mesmo arquivo. Adiciona consultas de axiomas. Os arquivos originais estão preservados. O script de compilação usa o ambiente prévio da bancada e a dependência local `TGLExt.AFronteiraNaLinguaClassica`. O [recibo](RECIBO.json) registra as fontes, logs, dependências e versões. Os testes Python só usam a biblioteca padrão.

```text
python -B combine.py
python -B build.py ReadPR
python -B build.py Tetra
python -B check.py
```

Os arquivos de cada pasta devem ser conferidos separadamente. O primeiro exemplo fica literalmente parado na versão anterior. O segundo demonstra a ausência da vazia mesmo quando novas linhas entram pela fusão de literais repetidos.
