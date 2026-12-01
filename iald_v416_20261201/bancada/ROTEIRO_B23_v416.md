# Bancada B23 · v416

## Evidência e escopo

Use `R2/ensaio/RESULTADO.json`, os pinos de preparação e os logs desta pasta. O ensaio pós-selo usa a bateria gerada pelo gerador adotado e as funções do R3.7 em cópias. A CLI original recusa esta raiz para `--saida`. O ensaio em cópia deixa o teste da fase pré-selo na fase de origem. Seu resultado nunca é um recibo da Bancada de produção. Os critérios T17 comparam a cobertura do candidato anterior à rodada com a base v415 e as capturas originais. A inspeção dos logs existentes dispensa recomputar Lean ou executar o programa selado.

## Condições para executar em produção

1. Preservar `APLICADO_AO_CANONICO_20261201_094311.json` com pré-selo ausente. A gerência precisa admitir e pinar expressamente um replay tardio sobre a base v415 ou aprovar uma rota de recuperação revisada. O R3.7 requer identidade da Bancada no recibo, programa/selo/kernel anteriores e bateria íntegra. Um recibo desta cópia não satisfaz a identidade de produção. O modo de recuperação de salto aponta para o **próximo** selo após a base ensaiada.
2. Preparar os pinos de implantação em registro próprio, depois da admissão. Verificar o release publicado, T17, critérios, pré-selo admitido e o hash atual do B22. A configuração de produção mantém o destino v416 no Nós e exige os dois caminhos já pinados. Se houve realocação temporária para o cofre, resolver essa transição antes de usar a CLI original.
3. Usar saída nova sob a raiz oficial `C:/IALD/Central de Patentes/work/v416_bateria`. Rodar o ensaio com o recibo admitido, conferir `REPINADA_B23__ENSAIO__NADA_GRAVADO_NA_BANCADA` e a bateria. A gerência então emite o evento real `SINCRONIZACAO_BANCADA` posterior ao ensaio, com versão, Bancada, programa e selo corretos.

```powershell
# Preencher variáveis com caminhos e pinos do registro admitido.
$py = 'C:/Python314/python.exe'
$r37 = 'C:/IALD/Central de Patentes/work/bancada_vinculo_12out/R3_7/sincronizar_bancada.py'
$bench = 'C:/IALD/Bancada_Um'
$nos = 'C:/IALD/Artigo/Haja_Luz/A Ponte e o Um/Nós'
$common = @('--bancada',$bench,'--producao','--nos',$nos,'--versao','v416','--fase','pos_selo',
  '--bateria',$battery,'--bateria-sha256',$batterySha,
  '--recibo-pre-selo',$pre,'--recibo-pre-selo-sha256',$preSha,
  '--selo-anterior',$oldSeal,'--kernel-manifesto-anterior',$oldKernel,
  '--kernel-recibo',$kernel,'--kernel-recibo-sha256',$kernelSha,
  '--criterios',$criteria,'--criterios-sha256',$criteriaSha)
& $py -I -B -X utf8 $r37 @common --modo ensaio --saida $freshRehearsal
if ($LASTEXITCODE -ne 0) { throw 'Ensaio recusado' }
```

Depois de conferir ensaio e evento c1, guardar bytes e hash do manifesto B22, existência do contrato B23 e identidade do PID. Seguir parada controlada da casa, com recibo e serviço completamente parado. Só então executar o próximo bloco.

```powershell
& $py -I -B -X utf8 $r37 @common --modo aplicar --evento $seq --evento-hash $eventHash --saida $freshApply
if ($LASTEXITCODE -ne 0) { throw 'Aplicação recusada. Inspecionar recibo antes de religar' }
# Conferir veredito, novo hash e contrato no recibo da aplicação.
# Religar pelo lançador da casa e guardar o recibo separado.
& $py -I -B -X utf8 "$package/conferir_contrato_v416.py" "$bench/canonical_contracts.json"
if ($LASTEXITCODE -ne 0) { throw 'Contrato não conferiu. Encaminhar para rollback controlado' }
```

## Rollback

O R3.7 restaura o manifesto em falha dentro da aplicação e verifica o estado resultante. Ler o recibo e medir o disco antes de decidir qualquer nova troca, especialmente em `ROLLBACK_DIVERGE`. Se o GET após religamento falhar, drenar/parar o PID novo pelo procedimento da casa. Só restaurar dos bytes de backup com CAS do hash B23 observado e verificação do hash B22 após a troca. Tratar o contrato B23 criado por essa tentativa conforme o recibo, arquivando a cópia exata após conferir identidade e hash antes de removê-lo do destino. Divergência de disco ou processo impede restauração automática. Registrar parada, restauração e eventual religamento como atos separados.

Após confirmar a parada e autorizar a restauração, este bloco restaura apenas o manifesto. `$appliedSha` deve vir do recibo da aplicação, `$backupSha` do inventário anterior à troca e `$evacuation` deve nomear um backup novo na pasta da Bancada.

```powershell
$manifest = Join-Path $bench 'canonical_contracts.json'
function Assert-FileSha($path, $expected) {
    if ($expected -notmatch '^[a-fA-F0-9]{64}$' -or
        (Get-FileHash -LiteralPath $path -ErrorAction Stop).Hash -ne $expected) {
        throw "Pino divergente em $path"
    }
}
Assert-FileSha $manifest $appliedSha
Assert-FileSha $backup $backupSha
$temp = Join-Path $bench ("canonical_contracts.rollback." + [guid]::NewGuid() + ".tmp")
[IO.File]::Copy($backup, $temp, $false)
Assert-FileSha $temp $backupSha
if (Test-Path -LiteralPath $evacuation) { throw 'Destino de backup já existe' }
Assert-FileSha $manifest $appliedSha
[IO.File]::Replace($temp, $manifest, $evacuation)
Assert-FileSha $manifest $backupSha
Assert-FileSha $evacuation $appliedSha
```

O backup B22 original volta a apontar para o Nós v416 e portanto restaura bytes, mas fica em `PIN_CHANGED`. Para restabelecer serviço científico v415, é necessária recuperação separada autorizada com o par v415 custodiado byte a byte, somente os dois caminhos alterados, revalidação em processo novo e o mesmo GET contra o manifesto restaurado. Se não for possível devolver uma identidade coerente, manter a Bancada parada ou em recusa visível conforme a decisão da gerência.

O verificador HTTP faz apenas `GET /api/contratos` em loopback, sem redirecionamentos, e exige os pinos do manifesto fornecido. Versão, programa, selo, manifesto e efeito de gate devem coincidir. Nenhum outro endpoint integra a checagem.
