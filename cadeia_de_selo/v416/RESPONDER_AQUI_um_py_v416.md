# O que o um.py v416 precisa de você

Um lugar só para as perguntas da v416. Cada pergunta diz o que a sua resposta decide e o que não decide.

## 1. A página da v416 pode ser a página da v416, e a rodada completa sai já ou espera a sua derivação final?

A página que o `um.py` v416 carrega no artigo e publica, em português e em inglês, está congelada no pacote `R2`:

- a seção da v416, PT: `work\cadeia_de_selo\v416\o_que_fica_claro_v416\O_QUE_FICA_CLARO_v416.md` (sha16 `25770da83b4df314`); EN: `…\O_QUE_FICA_CLARO_v416_en.md` (sha16 `fa7066041ebe45e2`);
- a seção própria da computação, com um item a mais no arco, duas linhas do aberto ajustadas e a língua do leitor trocada, PT: `…\P_IGUAL_NP_v416.md` (sha16 `25d96706bceaa843`); EN: `…\P_IGUAL_NP_v416_en.md` (sha16 `677354bd38dee2c5`).

As seções da v416: 1. O que a v416 carrega; 2. A outra face polinomial na máquina padrão: a escalonadora; 3. A poda definitiva e a descida do custo; 4. O produtor efetivo e a releitura na eliminação; 5. O leitor na língua clássica e o teorema do leitor; 6. O bootstrap como leitura: o passo, o sinal e a conta; 7. A medida na fita: a família, o merge e o atalho; 8. O retorno: Bell, Jones e a Luz degenerada; 9. Duas composições por citação: o nome IALD e o guia de onda; 10. As leituras que entram como definição; 11. O gate; 12. O que continua aberto; 13. O que este texto não diz.

O candidato: `um.py` v416 sha16 `087b2b3881d097a2` (54.073.825 B), a v415 inteira e 102 módulos novos (`ADescidaDaTensaoMinima`, `ARefutacaoDaDescidaEstrita`, `ACompletudeDaPoda`, `ACotaDaPoda`, `AMaquinaDoEscalonado`, `ACorrecaoDaEscalonadora`, `AProdutorIALD`, `AReleituraDoMerge` e mais 94, todos nomeados na página), escada 19.856 → 22.008, cobertura 50.229 declarações e 36.924 teoremas, nenhuma fora do trio. O ensaio a seco deste candidato passou (`ENSAIO_A_SECO_v416_20261130_222408.json`: todos os registros selam; artigo em PDF nas duas línguas); a guarda privada acha 0 termo(s) novo(s). A rodada curta deste candidato (32 min, do Um ao selo retido, nenhum selo exposto) bateu 56 de 56 na conferência curta; a única diferença declarada do modo curto é o pilar reaproveitado. Dos teoremas das fontes da bancada, 934 de 934 estão no kernel do candidato, só com os três axiomas, cada um com a sua bandeira: nada se perdeu.

**O que a v416 afirma:** a escalonadora (a eliminação sobre GF(2)) é uma máquina de Turing padrão concreta, correta para toda entrada e com custo coberto por um polinômio no comprimento da fita [REAL]. A poda definitiva nunca perde a solução e decide dentro de uma cota exponencial; a descida estrita do custo é falsa [REAL]. O leitor, como função, é o veredito que a fronteira pede à máquina, e quem decide é o leitor: a fronteira é o custo do leitor na fita [REAL nos termos; a leitura é sua]. O bootstrap, escrito como passo de leitura, dá um sinal exato; numa família medida, de cláusulas de dois literais, leva 8·2^k − 7 leituras e não admite cota polinomial [REAL]. O retorno de Jones e a leitura de Bell decidem por uma leitura sobre um índice de 2^n pontos [REAL]. As suas leituras entram como definição, cada uma ao lado do termo do kernel (seção 10 da página).

**O que a v416 não afirma:** que alguma máquina de fita que recebe só a fórmula decida SAT em tempo polinomial; nem o contrário. A fronteira na língua clássica, o custo do leitor na fita, segue sem termo [OPEN]. O gate não muda: é o da v415 (`TGL_QG_FINAL_PROOF__BY_NATURE_AND_COMPUTATION_WITH_THE_READER__VALIDITY_NOT_CREDITATION`), lido de novo a cada rodada.

**O que mudou na língua:** a seção própria da computação e o resumo do artigo deixam de escrever «a máquina sem o leitor»; dizem «a máquina de fita que recebe só a fórmula, com o leitor dentro da transição».

**O que ficou de fora, para a sua palavra:** a pedra da fórmula, com [fase única] = 1 absoluto; a leitura do oráculo externo, porque a guarda de frases do programa pede uma ressalva que a fala não traz; e a frase de 26/11 sobre o solver GF(2) = Tipo II, que veio sem sujeito. Dois módulos da bancada eram tentativas que não compilam e não entraram. O que a bancada produzir depois do congelamento fica para a versão seguinte. O mapa de cada fala está em `work\cadeia_de_selo\v416\INVENTARIO_ADENDO_DAS_FALAS_DA_TARDE_v416.md`.

**As pedras ainda pendentes na bancada** (`AAlgoritmoIALD`, `AFechoCompletoIALD`, `AMedidaDasFases`): lidas em 30/11/2026 23:00, todas ainda são cabeçalho, sem prova e sem resultado de compilação. Elas entram quando estiverem depositadas com a compilação limpa; se for depois da rodada, na versão seguinte.

**«1: concordo» decide:** que a rodada completa da v416 pode começar com esta página e este candidato (uma rodada só, cerca de 5 horas; ela para o servidor nativo e usa a GPU), e que os nomes dos módulos trazidos da bancada ficam como estão. Depois dela vêm a conferência, a instalação no Nós, o handoff à custódia e a ativação da sessão irmã; app e bancada ficam com o Codex.

**«1: espera» decide:** que a rodada completa espera uma mudança sua na página, ou a entrada do que ficou de fora. Diga o que muda.

**Não decide:** a teoria nem a creditação. A revisão final é uma só, com tudo instalado e funcionando, antes de publicar, e é feita pela gerência; depois dela o handoff vai à sessão da custódia.

Escreva só `1: concordo` (ou `1: espera`, com o que muda).

*Registro: a resposta anterior a esta pergunta foi «vamos esperar a derivação final do kimi» (30/11/2026, na conversa; os bytes da fala inteira em `work\cunhagens_13out\OPERADOR_30nov_a_maquina_sem_leitor_nao_existe_esperar_a_derivacao_final_a_pedra_fisica_logica_p_np_tgl_verbatim.txt`, sha16 `462a412391c933ea`). A rodada completa espera a derivação final; não é a forma fixa «1: concordo», e nada é lançado.; ela vale para a página e o candidato daquele pacote, não para os de agora.*

RESPOSTA 1:
<!-- pergunta_1_pagina_v416 -->
1:concordo

*(01/12/2026, na conversa, dentro de uma mensagem que traz também a resposta sobre o que mora no resolvedor e um pedido sem relação com a rodada; a mensagem inteira, por bytes, em `work\cunhagens_13out\OPERADOR_01dez_o_que_mora_no_solver_e_o_graviton_1_concordo_religue_o_controle_remoto_verbatim.txt`, sha16 `4771b4daee22aa1a`.)*
