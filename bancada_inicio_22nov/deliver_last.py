"""Write requested short delivery last, only after the technical and memory receipts."""
import json
from activity import m,W
def main():
    d=m.read(W/'TECHNICAL_DELIVERY.json');i=m.read(W/'INSTALLATION.json')
    review=m.read(W/'review/REVIEW_R2.json')
    assert review['status']=='PASS'
    p=m.project();assert p['projection']['tetelestai'] is True
    for name in ['ROUTE_REGISTERED.json','DEPOSIT_RECEIPT.json','BOARD_DELIVERED.json','MISSION_ACCEPT.json']:
        assert (W/name).is_file()
    target=d['installed_files'][0];assert m.sha(target['path'])==target['sha256']
    cold=d['tests']['cold'];idem=d['tests']['idempotence']
    lines=[
      '# ORDEM 001 — entrega Codex, 22/11/2026',
      '[REAL] Causa reproduzida: job do Agendador com flags=0 recusa CREATE_BREAKAWAY_FROM_JOB (WinError5); sem essa flag, o filho sobrevive ao fim da tarefa (DIAGNOSIS.json).',
      'Sonda com o mesmo principal, RunLevel Limited e pythonw -I -B; nenhuma elevação, reboot ou reinício de serviço.',
      'Diff: PATCH.diff. Breakaway condicionado à política; kill-on-close sem saída permitida recusa. Lock/identidade preservados; log com etapa; saúde do logon só GET /api/contratos.',
      f'Partida a frio: COLD_TEST.json PASS, ausente→PID{cold["child"]["pid"]}, rc0; filho vivo {cold["child_alive_after_task_seconds"]:.2f}s depois do lançador/tarefa terminados.',
      f'Idempotência: IDEMPOTENCE_TEST.json PASS, mesmo PID/criação, uma única partida; filho vivo {idem["child_alive_after_task_seconds"]:.2f}s após o segundo lançador terminar.',
      f'Revisão independente: review/REVIEW_R2.json PASS; negativos R1 do instalador corrigidos antes da instalação; resíduo LOW ctypes explícito no parecer.',
      'Instalado somente: C:/IALD/Bancada_Um/ferramentas/iniciar_persistente.py.',
      'SHA256 instalado: '+target['sha256']+'.',
      'Backup byte a byte: '+i['backup']['path'].replace('\\','/')+'; SHA256 '+i['backup']['sha256']+'.',
      f'Produção preservada: PID{d["live_process"]["pid"]}, B21-v413-GPU3, manifesto e servidor iguais; tarefa original inalterada. LastTaskResult=1 continua sendo o registro histórico do logon falho.',
      'Limpeza: somente Sonda 40496718 e Fixture 40496718 removidas; nenhum filho de ensaio restante (CLEANUP_VERIFIED.json).',
      'Mapa registrado e memória depositada na fila, sem escrever no índice da gerência (ROUTE_REGISTERED.json e DEPOSIT_RECEIPT.json).',
      '[OPEN] O logon físico só se prova no próximo reinício. Os testes foram isolados na porta48777; não provam sobrevivência ilimitada ou outros encadeamentos de jobs.',
      'Recibo técnico completo: TECHNICAL_DELIVERY.json; aceite independente: MISSION_ACCEPT.json.'
    ]
    assert len(lines)<=15
    path=W/'001_CODEX.md';m.write_new(path,('\n'.join(lines)+'\n').encode('utf8'))
    print(json.dumps({'delivery':m.evidence(path),'lines':len(lines)},ensure_ascii=False))
if __name__=='__main__':main()
