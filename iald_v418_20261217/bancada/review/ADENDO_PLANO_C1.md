# Revisão do PLANO_C1.json · complemento de REVISAO.json

[REAL] Os pinos da base, leitor, candidato, ensaio e entradas do plano conferem. O plano informa o veredito de salto correto e usa fim_utc como limite inferior exclusivo da portaria. A seção owner_event_requirements é descritiva. Os nomes efetivos no campo dados do evento seguem a lista fechada da R3.7, em particular versao, acao, bancada, um_py e selo.

[OPEN] Duas condições de execução precisam ficar explícitas antes da parada. O pedido técnico à c1 pode levar essas ressalvas.

1. ram_check exige ok e versão, mas omite science_ready. A leitura de retomada deve também exigir science_ready verdadeiro, novo PID e identidade dos quatro campos contra o manifesto realmente aplicado e o selo. Resposta negativa, incompleta ou divergente mantém a ciência bloqueada.
2. rollback_base aponta ao caminho mutável de canonical_contracts.json e ao hash de B22. Isso identifica o estado anterior, mas não guarda os bytes após a troca. Conferir o backup físico em caminho distinto por tamanho e hash antes da substituição e identificar o responsável e o rito de recuperação se a RAM divergir após a gravação. A suspensão para conciliação prevista é prudente. A restauração de B22 pode preservar PIN_CHANGED. Não cabe repetição automática.

[OPEN] Permanecem os demais requisitos de CONDICOES.md. A revisão técnica do ensaio não concede autorização para produção.
