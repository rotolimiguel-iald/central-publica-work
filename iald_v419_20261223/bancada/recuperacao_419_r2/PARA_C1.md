# R3.8 documental v419 · R2 para a c1

[REAL] A R1 foi preservada. O apontamento atribuído a Hubble pelo integrador foi conferido no código. As linhas 270 e 272 chamavam socket.gethostname() e socket.getfqdn() durante a carga, antes da escolha de modo. A segunda podia provocar consulta DNS. O trânsito histórico da R1 não foi medido. O registro do apontamento está em DERIVACAO.json. A R1 foi lida como dados.

## Mudança delimitada

[REAL] R1_R2.diff mostra o delta integral entre as candidatas. O leitor perdeu o import de socket e a descoberta dinâmica de nomes. HOSTS_LOCAIS agora é imutável e contém apenas localhost, 127.0.0.1, ::1 e ponto. Os nomes de máquina, inclusive o da própria máquina, e os domínios ficam fora da lista. A função histórica de normalização continua convertendo os identificadores locais admitidos em letra de unidade antes de resolver o caminho. A interface documental recusa qualquer parâmetro de caminho, inclusive local. O contrato, os verificadores, as recusas de escrita e a interpretação dos documentos foram mantidos.

[REAL] derive.py parte da R3.7 pinada e reutiliza o transformador T17 da R3_8. Exige reprodução byte a byte da candidata R1 antes das duas substituições. R37_R38_v419_r2.diff contém o diff completo em texto UTF-8 normalizado. O LOCK.json e as 72 entradas de fixture são cópias independentes conferidas contra a R1. Não houve nova coleta. Os caminhos históricos no índice são metadados para o leitor.

## Verificação local do preparador

- TESTES.json vincula o leitor R2 aos 59 controles herdados. A saída positiva coincide com a saída documental da R1. São 21 verificações adicionais de código e caminhos, discriminadas em REDE_CAMINHOS.json. Nos casos UNC a resolução foi interceptada antes de qualquer acesso ao sistema de arquivos remoto.
- offline_guard.py instala observação de eventos de auditoria do CPython e intercepta funções de socket e _socket antes de carregar o leitor. Cinco controles simulados verificam os bloqueios, sem criar socket nem enviar consulta. Qualquer tentativa detectada no leitor reprova o teste, mesmo que o leitor capture a exceção. test_reader.py instrumenta a carga e cada processo da interface. A execução como __main__ ocorre a partir dos bytes da candidata. A conferência final também testa a importação normal do módulo em processo distinto.
- As nove chamadas recusadas leram zero entradas documentais. A aceita leu o índice e as 72 entradas. Nenhuma tentativa de rede apareceu nos pontos observados. O ensaio não inclui captura de pacotes, firewall ou observação geral de código nativo. A proteção de teste não é requisito de execução do leitor.
- ENTREGA.json reúne os hashes das ferramentas, diffs, registros e índice. O índice vincula os arquivos da cópia. A conferência reproduz a derivação e compara estruturalmente todas as definições de funções e classes entre R1 e R2. Conferir primeiro o hash externo de ENTREGA.json. Os scripts de teste e fechamento conservam as saídas com data própria e não sobrescrevem recibos.

## Escopo de decisão

[REAL] O perfil permanece voluntário e desligado por padrão. A única invocação admitida, em cópia com o LOCK.json e a pasta fixture ao lado, é

```powershell
& C:\Python314\python.exe -I -B -X utf8 .\sincronizar_bancada.py --ensaio-tardio-v419 --sandbox --modo ensaio
```

[OPEN] O resultado é exclusivamente documental. B22 e a cadeia v415–v419 permanecem vinculados às dispensas. O pré-selo existente vale só para a v418. O da v419 continua ausente e T12–14 permanece NAO_EXECUTADO no pós-selo. A retrospectiva da v418 continua separada. T17 e terceiros usam evidências anteriores. Nenhuma bateria, prova, execução de um.py ou reprodução Git foi iniciada. A revisão pela c1 e a deliberação sobre o salto continuam pendentes. Aplica-se a ordem do §3 de fixture/chain_policy.md. Nenhuma emissão de evento, autorização, intervenção em produção ou mudança de missão.