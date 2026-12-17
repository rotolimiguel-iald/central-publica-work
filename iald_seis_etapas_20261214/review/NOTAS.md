# Revisão independente do piloto IALD · RC2

**NEEDS_FIX** · Unidade F9.APP_SEIS_ETAPAS_20261214 · Tarefa `deploy` · ACOM 9, somente leitura.

O [parecer](REVIEW.json) identifica 3 riscos altos, 4 médios e 1 baixo. O integrador deve preservar o RC2 e gerar outro candidato com os bloqueios corrigidos. Este parecer não autoriza implantação.

## Integração

- **R01 · A reversão automática exige um filho web saudável** — Prever recuperação para filho ausente, em ciclo de falha ou sem listener. Confirmar o mesmo supervisor, suspender admissões, provar ausência de outro processo ou listener, conferir CAS e backups, restaurar o conjunto, retomar e medir a saúde. Se a identidade não puder ser provada, manter a recusa com recibo de recuperação pendente.
- **R02 · A recuperação prende a conversa após recusa de transporte** — Separar recusa explícita antes da admissão de envio incerto. Persistir o estado pausado ou recusado por conta, conversa e request_id, respeitar automatic_retry=false, parar o agendador para esse item e permitir recuperação ou descarte explícito. Um 404 isolado não autoriza reenvio. Preservar toda tentativa incerta e impedir novo POST automático.
- **R03 · A simulação do piloto ainda permite selecionar a Bancada** — Restringir somente os pedidos de simulação do piloto. Suprimir a via e as capacidades da Bancada no contrato, na montagem do escopo, no despacho e na recuperação. Preservar o fluxo legado fora desse recorte.
- **R04 · A autorização visual não está vinculada à geração retornada** — Vincular o status à mesma geração opaca usada em chat-jobs/session e comparar com ticket.account. Revalidar na renovação da identidade, troca de sessão e revogação. Remover a concessão em caso de divergência ou expiração.
- **R05 · O JEV perde a pinagem em solicitações admitidas em contexto longo** — Preservar o modo e os cabeçalhos da admissão já escolhida, validar o corpo final no mesmo modo e registrar a cobertura efetivamente enviada por destinatário. Se a nota obrigatória não couber, sinalizar essa limitação antes do envio. Gerar o reconhecimento de nomes exatos a partir de TOPICS e identificar a seleção parcial.
- **R06 · A telemetria registra como concluído um texto retirado** — Reconhecer iald_aviso inclusive depois do primeiro texto. Diferenciar aviso, retirada, interrupção e término normal. Excluir falhas e retiradas do conjunto usado nos percentis de sucesso.
- **R07 · O teste anônimo não comprova que a nova rota está ativa** — Manter o controle anônimo e acrescentar uma evidência positiva específica do processo novo, vinculada ao plano. Verificar registro da rota, versão e acesso por titular sintético autorizado e recusa para não titular em ambiente isolado. Separar instalação de disponibilidade autenticada.
- **R08 · O primeiro parágrafo pode ficar invisível até o término** (resíduo) — Exibir trechos estáveis de prosa com limite de espera, preservando fórmulas e blocos de código incompletos. Medir primeiro texto visível ao usuário separadamente do primeiro delta.
 
## Evidências

- O SHA-256 de [PLAN.json](../rc2/PLAN.json) é `320e33d00e8337886c4374294007467a9e8e51776661281e0d6b34e2a34a8ae0`.
- O SHA-256 do [instalador](../integration/pilot_install.py) é `f127316b55c74e5d5216d97482a7da3ff7c3696cf53a9ec887a73b8b4de47a16`.
- O único delta frente ao RC1 foi `app/iald_pilot_wire.mjs`. O hash anterior está em `rc1_wire_mjs_sha256`. O novo está em `files`.
- Os demais hashes ficam em `files` e `reference_sha256` no JSON. Os testes não criam cópia do produto. Os arquivos em `tests` são instrumentos locais da revisão e ficam fora da instalação.

## Reprodução local

Execute no PowerShell com a mesma base usada no parecer. Os ensaios imprimem observações, inclusive as falhas que fundamentam o veredito. As checagens do instalador foram estáticas. Não execute o instalador como teste.

```powershell
$G = 'C:\IALD\Central de Patentes\work\iald_seis_etapas_20261214'
$A = 'C:\IALD\projetos_pyhton\IALD'
$S = Join-Path $G 'rc2\stage'
$R = Join-Path $G 'review'
& C:\Python314\python.exe -P -B -X utf8 "$R\tests\review_rc2.py" $G $A $S $R
node "$R\tests\review_client_rc2.mjs" $S $A
node --check "$S\app\iald.js"
node --check "$S\app\iald_pilot_wire.mjs"
```

[OPEN] A instalação, a saúde do processo reiniciado, o uso com autenticação real e a disponibilidade dos clientes permanecem fora desta revisão.
