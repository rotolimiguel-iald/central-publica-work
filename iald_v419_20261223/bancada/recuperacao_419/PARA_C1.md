# Bancada Um · R3.8 candidata para decisão da c1

**[REAL] Perfil voluntário B22_V415_V419_DOCUMENTARY_SANDBOX_R38, desligado por padrão.** Só lê a cópia fechada desta pasta. Para o integrador, encaminhar ENTREGA.json, DERIVACAO.json, o diff integral, TESTES.json e esta nota. Conferir o SHA-256 da entrega por canal independente. Os pinos vinculam bytes e não autenticam pessoas.

## Contrato e reprodução

Na pasta recuperacao_419, em PowerShell, a primeira linha reproduz a derivação no local de preparo e recusa divergência de bytes. A segunda é a única invocação admitida pelo leitor. É possível levar apenas o leitor, LOCK.json e fixture para outra pasta isolada e usar só a segunda linha.

```powershell
& C:\Python314\python.exe -I -B -X utf8 .\derive.py
& C:\Python314\python.exe -I -B -X utf8 .\sincronizar_bancada.py --ensaio-tardio-v419 --sandbox --modo ensaio
```

[REAL] derive.py confere a R3.7 contra o plano e a derivação anterior, reutiliza o transformador T17 da R3_8, exige âncoras únicas, preserva chaves de topo desconhecidas e substitui a interface. Nove entradas de escrita, execução e serviço recusam uso. O diff compara texto UTF-8 com fins de linha normalizados. DERIVACAO.json fixa também os bytes de origem. A derivação usa a árvore original pinada. Não refazer a coleta nem regenerar o índice para admitir divergências.

[REAL] Resultado 0 com EVIDENCE_CONSISTENT_REVIEW_ONLY indica consistência documental da cópia. Recusa 2 significa argumento, ambiente, integridade ou vínculo incompatível. Ausência de argumento, outro salto, recibo fornecido, evento, produção e aplicação são recusados. A saída é JSON em stdout, sem emissão de recibo B(n). O isolamento é do perfil de leitura e da cópia, sem garantia de isolamento do sistema operacional contra código externo.

## Evidência e limites

- [REAL] LOCK.json fixa 72 entradas locais. O leitor confere o conjunto, bytes e hashes de todas e ignora caminhos históricos para acesso. Confere B22-v415 e preservação dos contratos, fontes e campos da cópia. A identidade B23 é da simulação. O bloco extensions ausente na base continua a cargo do dono.
- [REAL] Os cinco elos v415 a v419 são ordenados. Cada transição remete à instalação canônica, aos bytes anteriores, à dispensa de publicação e à ordem correspondente. Faltam pré-selos v416, v417 e v419. O recibo sobre a v417 com próxima versão v418 vale exclusivamente para a v418. O campo preseal_v419 permanece nulo. A ausência diz respeito aos registros conferidos.
- [REAL] A cópia pós-selo já existente conserva 13 PASSA e T12–14 NAO_EXECUTADO. A retrospectiva na v418 tem três comparações sem diferenças e conserva A6.verdict FALHA. Nenhuma delas ocupa o lugar do pré-selo. O leitor não repete bateria, retrospectiva, T17, um.py ou Lean.
- [REAL] T17 usa recibo e critérios, manifestos, delta e logs existentes. A leitura confere o índice selado herdado, os 689 arquivos de terceiros sem mudança de hash e 45.313 declarações no exame de axiomas. Não há exceção nova. A reprodução de blobs Git, a transformação de cada fonte e a execução integral das guardas N1k/N1l não foram refeitas neste perfil. Uma troca de kernel, conjunto ou acervo exige nova avaliação.
- [REAL] TESTES.json registra 59 controles do leitor no preparo. Inclui a leitura positiva, recusas de interface e funções, mutações semânticas em memória e desvio de bytes simulado. O arquivo é preservado com data própria. test_reader.py é a fonte do ensaio de desenvolvimento, sem sobrescrita do resultado. Os pinos da regressão antiga e dos controles T17 estão separados em ENTREGA.json. Os resultados históricos, inclusive a ressalva do mutante 02, pertencem aos binários então examinados.

## Decisão reservada

[INPUT] A regra do evento SINCRONIZACAO_BANCADA está no §3 de cadeia_de_selo/v417/bancada/DELIBERACAO_DA_GERENCIA_BANCADA_v417.md, copiado em fixture/chain_policy.md. A sequência exige ordem do operador por bytes nomeando a Bancada, revisão da R3.8 pela gerência e ensaio oficial aprovado em saída nova sem gravação na Bancada. O aceite atual e o pedido 1973 não emitem esse evento.

[OPEN] O §2 descreve um salto específico da v415 à v417. Cabe à c1 decidir a admissibilidade e os requisitos do salto até a v419 sem pré-selo 419, examinar o diff e as evidências de terceiros, definir a validação das baterias anteriores integrais e dos dez negativos e revisar a candidata antes de qualquer ensaio oficial. A interface restrita não executa essas baterias nem o ensaio oficial. Este pacote não reivindica conformidade integral com o §1, revisão independente ou autorização. A passagem oficial e a produção permanecem bloqueadas. Não houve intervenção na instalação.
