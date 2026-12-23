# Piloto v418 e R2 para a manutenção do app

[REAL] Preparado na unidade F9.APP_V418_20261217, tarefa update. Somente staging. A ativação e a revisão independente pertencem ao integrador e ao revisor. O recibo DELIVERY.json vincula os arquivos, a referência desta missão, o plano científico, o plano R2, as fontes, os testes e os hashes. O primeiro ensaio de transação encontrou erro no caminho de backup. A versão anterior e o recibo NEGATIVE estão preservados. Vale o plano vinculado ao RESULTS.json final.

## Integração

1. Usar a entrega científica do atualizador contínuo, com a release imutável e seu único ponteiro mutável. O plano do piloto exige a identidade, o histórico e os bytes de next_catalog.json da mesma candidata. Não acrescentar módulos a install_plan.json. Não executar o instalador separado de R2.
2. Antes da troca do piloto, usar Python 3.14 com `-I -B -X utf8`. O comando `install.py check` faz a verificação pública, inclusive das 26 preservações e do estado de partida do piloto. O instalador do piloto fica em W/pilot. A revisão independente em W deve ser um JSON com `status` ou `verdict` igual a `PASS`, `reviewer` preenchido, `plan_sha256` integral e nenhuma pendência em `blocking`. Se constar `installer_sha256`, o valor precisa coincidir. Usar o caminho absoluto do parecer.
3. Só o integrador, após o GO, a ativação científica e a verificação da identidade dessa etapa, pode executar o comando abaixo. Obter os hashes dos respectivos arquivos revisados. O último é o SHA-256 de next_catalog.json, igual a PLAN.json no campo science_sha256. Usar uma única execução.

```text
C:\Python314\python.exe -I -B -X utf8 install.py apply --go <sha256_PLAN> --review "<parecer_absoluto>" --review-sha256 <sha256_parecer> --science-sha256 <sha256_next_catalog>
```

4. Conferir INSTALLED.json e, pelo procedimento do integrador, a cadeia de PID entre o restart da entrega científica e o filho web do piloto, o carregamento da release, os blocos residentes em RAM e a correspondência do programa. O registro R4 verifica sete pinos e as duas rotas, com GET anônimo 401 e login 200. A integridade dos demais destinos e das preservações é conferida em disco. Nenhuma chamada de inferência integra o instalador.

## Escopo e proteção

- Cinco origens públicas em rows. Catálogo comprimido novo por conteúdo, iald_pilot.py e iald_pilot_catalog.py a partir dos bytes em uso, iald_motores.py e iald_r2_pins.json dos arquivos do integrador. O aviso de consentimento R2 permanece vinculado à versão. A serialização dos pinos R2 escolhida pelo integrador difere da do construtor e os objetos são iguais.
- A sexta mudança é calculada na aplicação. owner_patch contém os dois metadados públicos e o pino anterior vindo de RC14. A troca em memória exige o hash anterior e modifica só os bytes de catalog. Mantém habilitação, titular, geração, flags e todas as outras chaves intactas. Nenhum conteúdo privado ou cópia do cadastro entra no staging. O hash posterior, verificado no registro R4, fica em owner_after no recibo. O PR arquivado continua candidato sem ratificação ou execução. O índice de símbolos é lexical.
- O instalador usa a biblioteca pinada da entrega JEV RAM, a manutenção existente e a guarda financeira de leitura da entrega anterior, exclusivamente durante aplicação pelo integrador. Compara a carteira e as reservas em repouso, recusa atividade e alteração externa, suspende apenas a supervisão web necessária e preserva o supervisor. Não altera permissões, regras de carteira, modo pensar, textos de ciência, cliente, pesos ou Bancada.
- Em falha, conferir INSTALL_INTENT, ABORTED, ROLLBACK ou RECOVERY_PENDING antes de qualquer intervenção. Backups imediatos dos cinco arquivos preexistentes ficam ao lado dos respectivos destinos. Em reversão, o novo catálogo é isolado por renomeação. A restauração só ocorre se os hashes forem compatíveis e a janela estiver protegida. Não reaplicar com intenção existente. A reversão é restrita ao piloto e R2. O integrador precisa reconciliar o ponteiro científico se a manutenção for revertida. Não declarar v417 funcional com ciência v418.
- [REAL] 23 testes locais com `C:\Python314\python.exe -I -B -X utf8 tests\test_offline.py`. A transação exercitou cópias sintéticas, controle de concorrência, prova R4, falha sem listener e restauração. Há bloqueio de rede, SQLite, subprocessos e leitura do cadastro real durante os testes. Os testes devem rodar antes da alteração dos arquivos do piloto.
- [OPEN] O teste simulado não mede a partida real, o tempo de carga residente, o vínculo real, o saldo nem o funcionamento dos aparelhos. O aviso e o consentimento R2 seguem a versão nova. O verificador de registro e o hash do cadastro são verificados ao aplicar.
