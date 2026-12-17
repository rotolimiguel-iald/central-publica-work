# IALD · Duas referências novas no piloto

[REAL] O app permanece na v417. O catálogo do titular recebeu duas fontes candidatas do [PR nº 1](https://github.com/rotolimiguel-iald/the_boundary/pull/1), fixado no [commit 58960e44](https://github.com/rotolimiguel-iald/the_boundary/commit/58960e44b92a744c2c2c47b2e907441a2563b063). O instalador verificou as 3.152 entradas anteriores e acrescentou 20 localizações. São 3.154 fontes e 39.524 localizações textuais. Novas mudanças no GitHub exigem uma conferência própria.

## Como testar pelo chat

Envie primeiro esta pergunta no modo automático.

```text
Explique o_chao_e_zero_sse_tem_nome no PR e mostre um exemplo.
CNF 3: [[1,-2],[3]]
```

A referência fica em `OChaoDoEspectro.lean`, linha 106. O enunciado pressupõe índices das variáveis menores que n. No chat os índices começam em 1. O exemplo tem três soluções. A primeira testemunha que o simulador produziu foi 001.

Depois use a pergunta seguinte.

```text
Explique meio_nat_por_letra_nao_fecha e compare a cauda de custo constante 1 com a escala conservadora para 18 variáveis.
```

A referência fica em `OMeioNatPorLetra.lean`, linha 56. O JEV seleciona até cinco referências por pedido, com uma localização por arquivo. O JEV recebe metadados de origem e evidências da simulação quando aplicável. As fontes integrais ficam no catálogo local. O material candidato é lido como dado. A localização não certifica que o Lean aceitou a prova.

## Conferência finita independente da execução do PR

[REAL] O ensaio enumerou as 512 fórmulas formadas por subconjuntos de nove cláusulas de duas variáveis, incluindo a cláusula vazia. Cada variável pode estar ausente, positiva ou negada em cada cláusula. A enumeração das quatro atribuições em cada fórmula coincidiu com o histograma calculado pelo simulador. Das 512 fórmulas, 95 têm solução e 417 são insatisfatíveis. Acrescentar uma cláusula em todas as 2.304 possibilidades manteve o custo mínimo em 1.312 e o elevou em uma unidade em 992.

[DERIVED] Com a única cláusula vazia, cada atribuição custa 1. Assim, a cauda é `2^n × exp(−s)`. Em n = 18, usar s = n/2 deixa a cauda em 32,3511. A escolha conservadora em uso, s = (n + 1) ln 2, dá 1/2 no mesmo caso. Isso exibe um contraexemplo à suficiência universal da meia-nat por letra. O teste não estabelece uma cota de tempo polinomial para um leitor geral.

[REAL] A atualização foi feita por troca de referência com backup, mantendo os arquivos anteriores e o mesmo processo web. O recibo de partida corresponde à configuração anterior. O controle posterior releu os dados em processo novo. O ensaio separado em um único processo alternou quatro vezes entre os catálogos, conferiu a contagem, recusou uma cópia truncada e manteve a restrição de conta. A verificação da resposta real na conta depende de sessão autenticada. Os executáveis, o código dos clientes, a Bancada, a memória científica e as permissões permanecem intactos. A Bancada aguarda a v418 e o rito da c1.

[Guia das seis etapas](../PILOTO.md) · [Catálogo anterior](../SIMBOLOS.md) · [Ensaio reproduzível](tests/SPECTRUM.py) · [Resultados](tests/SPECTRUM.json) · [Instalação](POSTINSTALL.json)
