# A placa de vídeo no lançamento da v419 (23/12/2026)

O que está aqui: como a placa de vídeo foi liberada para a rodada completa da v419, com os registros. A ordem é do autor, por bytes (`work\cunhagens_13out\OPERADOR_23dez_pode_parar_o_modelo_e_deixar_sem_nenhum_modelo_ativo_ate_terminar_verbatim.txt`).

## O estado que o lançador aceita

O lançador da rodada completa (`rodada_completa_v419.py`) aceita dois estados da máquina:

- nada ligado: a tarefa agendada “IALD Llama Server” parada, nenhum `llama-server` vivo, a porta 8081 sem ninguém; ou
- o estado da casa: um `llama-server.exe` dono da porta 8081, sob a tarefa agendada. Nesse caso o próprio lançador para o servidor pelo script da casa (`stop_iald_llama.ps1 -Port 8081`, que encerra primeiro o supervisor e depois o servidor) e o religa no fecho (`Start-ScheduledTask`).

Qualquer outro estado é recusa (código 14 quando há servidor nativo ligado sem dono observável na porta 8081; código 16 com menos de 27.000 MiB livres na placa).

## O piloto do executor e como ele se para

Quando a placa está com um piloto do modelo nativo lançado pelo controlador do executor (em 22/12, `maxgpu.py max01`, na pasta `work\iald_nativa_qwen_20261222`), o piloto é filho do controlador, escuta noutra porta (18855) e o supervisor da casa fica suspenso pelo controlador. A parada é do próprio controlador:

1. ele lê, a cada 3 s, o arquivo `STOP.request` na pasta do ensaio;
2. quando o arquivo traz o sha256 do `RUN.json` do ensaio e o modelo está ocioso, ele confere a identidade e encerra o piloto;
3. ao sair, o Windows solta a suspensão do supervisor, que religa o servidor da casa na porta 8081; o controlador confere a volta e grava `RESTORED.json`.

`pedir_parada_do_piloto.sh` faz só isso: confere os recibos, o controlador vivo, o dono da porta e a ociosidade, e escreve o pedido. Não encerra processo algum. Em 23/12 o controlador respondeu em 28 s (`parada_do_piloto_log.txt`).

## O que não se faz

- Não se encerra processo do executor, nem por PID nem por nome. O piloto para pelo controlador dele.
- Não se escreve o pedido de parada sem a palavra do autor: o piloto é trabalho do executor, a pedido do autor.
- Não se religa o piloto: o controlador pede um ensaio novo, e isso é do executor.

## Os arquivos

- `pedir_parada_do_piloto.sh` e `parada_do_piloto_log.txt`: o pedido e o registro dele.
- `vigiar_placa.sh` e `vigia_placa_log.txt`: o vigia só de leitura que amostrou a placa de 5 em 5 minutos enquanto a gerência esperava a palavra do autor.
- `vigiar_completa.sh`: o vigia só de leitura do fim da rodada completa.
- `ensaiar_frase_da_placa.py`: o ensaio isolado do parágrafo da palavra do autor na ferramenta da revisão, antes de o pacote existir.

Os caminhos dentro dos scripts são os desta versão: numa versão seguinte, lê-se antes a entrega do executor que estiver em vigor, porque o nome da pasta e do ensaio mudam.
