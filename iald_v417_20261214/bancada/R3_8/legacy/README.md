# Regressão da Bancada em cópias

Execute no PowerShell para testar a candidata de `R3_8\sincronizar_bancada.py`. Acrescente `--base` para ensaiar a R3.7 pinada.
```powershell
& 'C:\Python314\python.exe' -I -B -X utf8 'C:\IALD\Central de Patentes\work\iald_v417_20261214\bancada\R3_8\legacy\run_legacy.py'
```

O executor cria uma pasta temporária em `legacy`, compara cada caso com o histórico de 26/11 em `cases.json` e conserva os resultados e hashes em `results`. Saída zero exige 15 casos de pinos/P00, 28 de executor e 145 herméticos, sem violação detectada de E/S nem alteração do alvo durante o ensaio.
A origem das três baterias é `cadeia_de_selo\v415\bancada\ensaio_hermetico`, conforme `REVISAO_DA_GERENCIA_R3_7_v415.md`. A bateria de 596 controles da R3.5, os novos controles T17 e a passagem tardia têm escopos próprios.
O executor histórico usa um sincronizador simulado. O P00 carrega a cópia do alvo e a bateria hermética exercita o verificador no contrato v415, inclusive com mutações. Na R3.8 o pino de destino no cenário é o hash da cópia. A derivação real é conferida separadamente.
A rodada v415 fica separada do Nós simulado. O resíduo vem de `v394\delta_19out\falso_nos`, com SHA256 conferido no manifesto v413. Nome da máquina, porta, processo, serviço e quadro são simulados. Nenhum serviço real é chamado.
Falhas delimitam a engenharia ou a montagem do ensaio. As saídas são evidências locais de teste, sem valor de recibo oficial, autorização ou aceite.
