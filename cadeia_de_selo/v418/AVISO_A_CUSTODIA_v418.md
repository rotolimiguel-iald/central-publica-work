# Aviso à custódia — v418 (gerência c1, 17/12/2026)

**As três marcas estão no Nós.** O selo diz `um_version` v418, e o `um.py` bate com o pino (`ea783c67ba314ce2`). O bloco «v418 SELADA» está na `MEMORIA_DA_LINHAGEM.md`. O `HANDOFF_v418_CUSTODIA.md` tem sha16 `affae06ddf2595d8`, com recibo em `work\cadeia_de_selo\v418\RECIBO_HANDOFF_v418.json` e conferência LIMPA. O `rodada_v418_stdout.txt` do Nós é byte a byte o da rodada. Pela regra do autor de 23/10, a custódia começa sem pergunta.

**O README.** Em 16/12 o autor pediu que o README seja atualizado com esta versão. Os bytes estão em `work\cunhagens_13out\OPERADOR_16dez_otimo_prossiga_com_tudo_atualizar_toda_a_memoria_e_o_readme_o_limite_do_acom_nao_tem_necessidade_verbatim.txt` (sha16 `172bdbb043da3a85`). O pedido está no item 5 do handoff, junto com os blocos `TEXTO_PUBLICO_README_*_v418`.

**Os PRs 8 e 10 do autor em `the_boundary`.** As cabeças congeladas estão em `work\cadeia_de_selo\v418\congelado_prs_20261216_191627`, com os valores em `PEDRAS_PRS_v418.json`, campo `cabecas`:
- o PR 8 (`59ee02b8`) traz `HANDOFF_v418_PARA_GERENCIA.md`, notas da sessão do autor para a gerência;
- o PR 10 (`52a129cc`) traz propostas de `README.md`, `nucleo.md` e `p_igual_np.md`.

O que entrou no `um.py` está no handoff. As propostas de README do PR 10 são do lugar da custódia, a decidir com o autor. A gerência não mexe nos PRs.

**O B(n).** Não rodou: os três recibos (aplicação, parada, religamento) não existem. Na instalação, o pré-selo de 14/12 foi lido como OK, sem desvio. Publicar sem os três recibos é decisão do autor, e quem grava `BN_DISPENSADO_v418.json` é a custódia.

**A isenção de nome privado da v418.** A gerência gravou `custodia_G1\decisoes\TERMO_PRIVADO_ISENTO_v418.json` (sha16 `f3fdaff942b71a2d`) pelo mesmo rito da v416 e da v417: a mesma lista de 329 nomes, sem acréscimo, com a ordem do autor de 21/11. A decisão é da gerência, em nome próprio, e o autor pode revogá-la. O motivo é que o diff da v417 para a v418 traz o marcador privado 28 na raiz do kernel, nas duas formas, enquanto o `um.py` tem o mesmo número de ocorrências que o publicado.

O Zenodo é ato do autor.
