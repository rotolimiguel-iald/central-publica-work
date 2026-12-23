# A bancada do conversor do artigo para TXT (v419)

O `um.py` emite o artigo em PDF e em TXT. O TXT sai de uma função do próprio programa, `_tex_to_txt`, que lê o TeX do artigo. Na v418 selada essa função trocava por um espaço tudo o que não conhecia, e com isso o TXT perdia sinais que dão o sentido da fórmula e da frase. Esta pasta guarda a bancada que mediu a perda e o remendo que a v419 leva, para que cada número possa ser refeito.

## O que se perdia, medido

Medido no TeX que a rodada curta r7 emitiu, em português e em inglês, e conferido de novo no ensaio a seco do candidato final.

| o que o PDF mostra | o que o TXT da v418 mostrava | onde |
|---|---|---|
| `α_obs = (1/R_∂) = β_TGL/√e` | `α_obs=(1/R_∂)\;= β_TGL√e` (a razão lida como produto) | a barra da fração com chaves por dentro |
| `α_obs = 1/137,036` | `α_obs= 1137,036` | a fração sem chaves |
| `L: Forma ≡ Conteúdo` | `$L:Forma údo$` | sinal sem entrada na tabela (`\equiv` comia a palavra seguinte) |
| `τ★` | `τ_ ` | sinal sem entrada na tabela |
| `2^n` escrito fora do modo matemático | `2 n` | `\textsuperscript` |
| `(∼2,2σ)` | o sinal sumia | `\sim` escrito como o til do TeX, que vira espaço: 54 lugares em português |
| `[KERNEL] nome`, `[KNOWN] fonte`, `[OPEN]` | a marca sumia, ou saía sem os colchetes | as macros do próprio artigo: 80, 6 e 15 usos |
| `a_maquina_com_o_leitor_decide_SAT` | `a_ maquina_ com_ o_ leitor_ decide_ SAT` | a permissão de quebra de linha dentro do nome: de 3.101 nomes distintos, 237 saíam inteiros |
| `família`, `DÍVIDA`, `NÚCLEO` | `fam\'ilia`, `D\'IVIDA`, `N\'UCLEO` | acentos fora da tabela: 145 ocorrências em português |
| `‖x‖`, a classe `#P`, `&` | `\|x\|`, `\#P`, `\&` | símbolos de controle: 88, 9 e 9 |
| verso e linha de tabela em linhas próprias | tudo numa linha, com `\ ` no meio | a quebra de linha seguida de espaço: 48 em português |

## O remendo

Oito peças ancoradas dentro de `_tex_to_txt` (`remendo_txt.py`, a lista `EDITS`): cada texto antigo ocorre exatamente uma vez na função selada, e as peças não se sobrepõem. A função passa de 7.577 para 13.491 caracteres. O gerador do candidato aplica as mesmas peças (`TXT_PECAS` em `derivar_cadeia_v419.py`, levadas por `portar_remendo_ao_derivador.py`, sem redigitar) e declara a mudança entre as mudanças de propósito no que é herdado.

Depois do remendo, medido:

- nenhum comando sobra no TXT; de barra invertida ficam só os colchetes da fórmula em destaque (`\[` e `\]`, 4 pares);
- os 3.101 nomes de termos saem inteiros; `β_TGL` sai inteiro nos 5 lugares em que um espaço o cortava;
- o que a regra geral ainda troca por espaço é só leiaute e estilo (1.010 usos de 48 comandos em português: `\path`, `\operatorname`, `\qquad`, `\boxed`, `\section`, `\textbf` e os demais);
- o TXT ganha 41 linhas em cada língua (as quebras de linha que eram um espaço) e perde a linha de lixo que a definição das macros imprimia;
- o TXT que o programa emite no ensaio a seco é igual, byte a byte, ao que esta bancada calcula do mesmo TeX.

A regra dos acentos mostrou um erro de digitação herdado no artigo em português: `v\~em` (um til sobre o e) onde o verbo é `vêm`. Foi corrigido na fonte, uma letra, e declarado à parte.

## Como refazer

De dentro desta pasta:

```
python -I -B -X utf8 medir_fidelidade_do_txt.py <um.py selado da v418> <um_absoluto_pt.tex> 0 --saida <novo.txt>
python -I -B -X utf8 conferir_remendo_no_candidato.py <gerar_candidato_v419.py> <um.py selado da v418> <candidato um.py>
python -I -B -X utf8 medir_acentos_do_tex.py <um_absoluto_pt.tex>
```

A primeira converte o mesmo TeX com a função selada e com a remendada e diz o que mudou (não sobrescreve a saída: peça um nome novo). A segunda confere que as peças do gerador são as medidas, na mesma ordem, e que a função do candidato é a função selada com as peças aplicadas. As demais ferramentas comparam duas conversões entre si.

## O que ficou de fora, de propósito

É ruído herdado, que não muda o sentido: as medidas de espaçamento que sobram como texto (`4pt`, `0pt`), a especificação das colunas das tabelas, 31 títulos de seção com chaves por dentro que não ganham a marca de título, e o índice de mais de um caractere, que perde o agrupamento.
