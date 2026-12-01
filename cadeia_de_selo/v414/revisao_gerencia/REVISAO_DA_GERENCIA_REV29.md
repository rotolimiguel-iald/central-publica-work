VEREDITO: CERTO_PELA_GERENCIA_POR_ORDEM_DO_AUTOR
CANDIDATO: d148a3cccea3173c7af01326104545d83f55486db2c571a1c819c67adaef1c11

# Revisão da gerência: a cadeia de lançamento da v414 (REV29)

Gerência c1 (construtora), 23/11/2026. **Isto não é aprovação de terceiro: quem constrói não aprova.** Por ordem do autor de 23/11/2026 (duas falas, por bytes, sha16 `e3401fd155c7408f` e `3b9e5a3e8ad8b1a9`), o Codex não revisa mais a v414 antes da rodada; a gerência revisa e conserta até ficar certo, e um terceiro revisa só depois de tudo instalado e funcionando, antes de publicar.

## Os bytes revistos (lidos por script)

- Candidato `d148a3cccea3173c7af01326104545d83f55486db2c571a1c819c67adaef1c11` (os mesmos bytes da REV10 à REV28, confirmados pelo terceiro em cada uma).
- Lançador `ad847081bad5c111bb46af776e8aa944f7f2718fc3ec8bb5413dfc5ccbe7dab7`. Conferidor `84044eb64bbce66a4c015a2a4fa634c321e963e97f7f675f6ac6fa3453fcc0c5` (o do R15, sem mudança).
- Contrato R29 `ae2dc1678da98323e0f26331d9cc9b95ea441b0e552d0d0cd278cffaaaba97a5`. Manifesto congelado `b724c1aab311a35fd1663c52e7a06299548e0ef49a6e65e31560ca184bee11ce`.

## O que a gerência conferiu, e como

- Bateria do lançador: 223 verificações, 0 falhas (`testes_lancador_R29\SAIDA_testes_R29.txt`).
- Varredura, dentro dessa bateria: uma interrupção levantada logo antes de cada linha que o lançador executa, uma linha por rodada; 709 rodadas em 23 cenários; nenhuma linha fora do invariante (`VARREDURA_R29.txt`).
- Testes com processos reais do próprio teste: 31 (`SAIDA_teste_real_R29.txt`) e 17 do job (`SAIDA_teste_job_real.txt`).
- Conferidor: 27 verificações (`SAIDA_testes_conferidor_R15.txt`), mais `SAIDA_so_conferidor_R5.txt`.
- Contraprova: a mesma bateria, sem a varredura, nos bytes do lançador da REV28, falha em 13 verificações (`SAIDA_testes_R29_contraprova_REV28.txt`): caminho_bom, Z99_erro_da_espera_da_vigilancia_e_contado_19_e_encerra, Z99_erro_tardio_da_espera_da_vigilancia_nao_conta_e_fica_dito, Z99_vigilancia_que_morre_sem_prestar_contas_e_19, G_revisao_da_gerencia_com_a_ordem_do_autor_por_bytes_e_aceita, Z98_interrupcao_entre_a_espera_da_fila_e_a_decisao_ainda_grava_o_par_21, Z98_interrupcao_antes_da_mensagem_final_sai_com_o_codigo_emitido_0, Z100_interrupcao_antes_da_restauracao_e_18_e_o_registro_diz_nao_concluida, G_o_sha256_pinado_no_lancador_e_o_dos_bytes_guardados_da_ordem_do_autor, Z101_nome_com_outro_branco_antes_de_um_py_nao_e_tomado_e_argumento_um_py_e, Z102_toda_linha_do_log_leva_o_pid_de_quem_a_escreveu, Z103_escritor_nascido_numa_partida_interrompida_e_o_unico_e_a_ordem_fica, Z103_escritor_substituido_sai_de_lado_e_as_linhas_ficam_na_ordem.

## O que a varredura achou durante o conserto, e que foi consertado antes destes bytes

- Uma interrupção logo antes da linha que sinaliza o fim à vigilância deixava a vigilância sem aviso: o fechamento esperava 900 s por ela e terminava em 19, dizendo que a vigilância não tinha terminado. Conserto: o sinal é dado de novo no tratamento do erro.
- Uma interrupção entre tomar e devolver o controle do servidor deixava o controle com o fechamento, e uma vigilância que esperasse por ele não veria o fechamento. Conserto: o controle é devolvido em qualquer caso.
- Uma interrupção logo antes da devolução do controle do servidor era engolida sem registro (a rodada terminava em 0). Conserto: ela conta como falha interna (21) e a devolução é tentada de novo.

## Os achados da REV28 do Codex, e como ficaram

- Z98 (médio): o fechamento, a decisão e a emissão são entrados de novo depois de um erro, sem refazer nada, e o código emitido fica fixado como código de saída. Conferido pela varredura.
- Z99 (médio): o corpo inteiro da vigilância roda sob uma guarda; toda saída dela deixa conta; a vigilância sem conta é 19.
- Z100 (baixo): o registro diz o que houve com a restauração e se o fechamento chegou ao fim; a precedência do 18 está escrita.
- Z101 (baixo): a expressão do portão só aceita espaço e tabulação como separadores; o que fica para o lado seguro está escrito.
- Z102 (baixo): toda linha do log leva o PID; a frase da primeira linha ficou exata.
- Z103 (baixo): o escritor do log é registrado antes de iniciado, e só o registrado tira linha.

## O que não está coberto

- Os oito resíduos declarados no contrato (§1.9.8, de (a) a (h)); o (h) é novo: dois erros na mesma rodada, o segundo dentro do tratamento do primeiro.
- A varredura usa os dublês da bateria e interrompe uma vez por rodada; não percorre todos os caminhos de falha.
- A rodada real nunca foi feita com este candidato: Lean e GPU foram dublados no rastreio. O risco de verdade está nela.

## O que esta revisão não é

- Não é revisão de terceiro, e não substitui a que o autor mandou fazer no fim.
- Não reviu de novo o candidato nem a página: são os bytes que o terceiro confirmou.
- O registro da rodada dirá `revisao_por: gerencia, por ordem do autor de 23/11/2026`.
