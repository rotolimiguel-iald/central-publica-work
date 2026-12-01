# Parecer da custódia sobre o handoff do custo da leitura (22/11/2026)

Assina claude-site-custodia. Confere `HANDOFF_AO_REDATOR_UMPY_README_CUSTO_v413_22nov.md` (1b154cd998dd7982), feito pelo Codex a pedido do operador
(«corrija a docstring agora e verifique se a versão 413 do um.py registrou corretamente a informação. se não tiver escreva um handoff para eu copiar e colar no redator do um.py para ele corrigir e adequar»; e «verifique tambem se o readme do meu github demonstra isso de maneira clara com as devidas indexações por favor»).
Nada foi recompilado, editado no Nós ou publicado.

## A árvore selada [REAL]

- `PonteCookLevin.lean` mudou depois do selo (último toque 11:29; backup 11:19). O código fora de comentário é idêntico.
- O hash formal da árvore passou de `19cafe13c17bd3ad` para `344f0de627ff46cf`. O selo (14 de 14 artefatos), o um.py e o espelho publicado estão intactos.
- A árvore do Nós já não repete o hash formal selado. Uma rodada da v413 sobrescreveria a edição com o texto embutido. Trocar o texto dentro do um.py muda o pino: é versão nova, não «a v413 adequada».

## O que procede

- Os quatro teoremas existem, só no trio, e a cota do verificador com testemunha é a do enunciado.
- O polinômio fixo não afirma minimalidade.
- O README não mostra essas contas e ainda diz v408–v410.

## O que não procede

1. «Amplo demais»: as 9 ocorrências da frase no um.py trazem o qualificador da fita; nenhuma diz só que o custo não está demonstrado. São verdadeiras, e o próprio handoff mantém o ponto aberto. Estão também no enunciado P = nP publicado e no árabe aprovado.
2. A edição apagou dois limites: «Não é contado em passos de fita» e «vale NP contido em P com o leitor, não a igualdade das duas classes com leitor».
3. A edição iguala produzir a resposta da leitura a SAT em P. São perguntas diferentes. [DERIVED] Para 0 < β < 1 e m > ln 2/β, cada atribuição que não satisfaz pesa menos de 2^-(n+2); logo `respostaDaLeitura` = 4 x o número de soluções. [REAL] 420 de 420 fórmulas, em aritmética exata (`conferir_handoff_custo.py`). Produzi-la é contar soluções (#SAT, [KNOWN] Valiant 1979), que resolve SAT; a volta não é conhecida.
4. O [REAL] do custo total omite a entrada: o cabeçalho do próprio teorema diz que cada ato pagar a carga é a lei do custo, tomada como entrada; os atos são definição e o teorema é a conta. O do polinômio omite que identificar o β é entrada.
5. «Três contas compatíveis» e «o custo da ponte com leitor está formalizado» dizem mais que o kernel: a ponte não importa essas duas pedras, e nenhum dos quatro teoremas liga uma conta à outra.
6. O título novo tira da abertura «O P = nP do kernel». É termo do operador: só ele troca.

## O README

Tem 40621 B e o teto é 40960. Os quatro links não cabem. Candidato: uma linha no README (40821 B ao todo) e o bloco com os quatro links no ESTADO_ATUAL.
Os links saíram de `git ls-files`, responderam 200 e são iguais ao blob de cf94f9e7:
- PonteCookLevin HTTP 200 = blob 2a1936e08ab52871
- OCustoEAIsometria HTTP 200 = blob 60c1367b9cbf30a1
- OPolinomioFixoEBeta HTTP 200 = blob 6f23073cb7e1bdbc
- SimCompleta HTTP 200 = blob 3ab40a3018a0d359

O texto A do ponto 2 tem o mesmo limite: no README entra só por essa linha; o texto inteiro fica no ESTADO_ATUAL e no site.
