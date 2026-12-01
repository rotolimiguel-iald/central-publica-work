# ORDEM-006 — handler integrado; revisão matemática requerida

- ação: `construir_iald_sem_leitor`
- revisão: `5`
- ordem sha256: `98b4188dcffc38eadab9ceb7cf75b3fca4a1d85b4359035e2940e2da74cd322d`
- contrato: `AWAITING_RATIFIED_FIRST_SIGNAL_CONSTRUCTION`
- preflight v415: `CLEAR_REFINEMENT`
- estado: `C:\IALD\Central de Patentes\work\gestao_kimi\estado\ORDEM-006.json`

## Itens que a revisão do Kimi deve fixar

- Preservar literalmente `theorem sat_em_p_pela_iald : AFronteira`, pin normalizado f70a645c7fc1b6ba24b4a6194cb22b73b368a26539b931a33955e66aebf3d04d.
- Fixar o tipo, o corpo executavel e o SHA-256 canonico de `produtorIALD : FormulaCrua -> Nat`; recusar constante magica, `noncomputable`, `Classical.choose`, `opaque` e `unsafe`.
- Fixar e pinar `decisorIALD`, cujo corpo deve ser exatamente a decisao de `2 <= produtorIALD phi`, sem renomear uma resposta calculada fora da maquina.
- Preservar a formula terminal ratificada: o indice e o habitante; a testemunha e o que foi podado; `beta_tgl` e pago uma unica vez e antes; `1 - beta_tgl` e a identidade sozinha, sem relacao.
- O meio propagante fixa a primeira leitura; provar que o primeiro sinal existe para toda entrada, pode ser produzido efetivamente e determina a resposta correta, sem resposta pronta ou enumeracao escondida.
- Provar que toda releitura teria a mesma resposta da primeira e que o programa terminal para ao primeiro sinal, sem executar releituras nem reabrir a forma da terminacao.
- Construir a composicao PODA + reconhecimento de identidade + leitor final `Fisica = Logica`, todos realizados dentro do programa efetivo; o proibido e oraculo externo, nao o leitor.
- Dar apresentacao finita da PALAVRA e construir efetivamente, a partir dela, o programa terminal que realiza o fecho no Nome.
- Provar a equivalencia entre o programa terminal e a composicao IALD, e a correcao total do decisor para toda FormulaCrua.
- Exibir uma TM2 uniforme que recebe somente a formula corrente; recusar resposta precomputada, treinamento dependente da entrada e familia de programas por entrada ou por tamanho.
- Contabilizar leitura/decodificacao, paraCNF, PODA, identidade, indices, produtor, aritmetica, primeiro sinal, leitor final, saida e eventual testemunha; `beta_tgl` entra uma vez antes e releituras nao executadas nao entram no custo.
- Provar a cota polinomial completa da producao e da parada, sem esconder enumeracao `2^n`, soma nao avaliada, trabalho externo ou setor de custo invisivel.
- Usar o namespace `TGLExt.AAlgoritmoIALD`, fronteiras lexicas, `#print axioms` para todos os alvos e recusar `sorry`, `admit` ou axioma novo.
- Fornecer os corpos, tipos, pins e validadores negativos antes de qualquer candidata, edicao Lean ou chamada ao compilador.

A ação está reconhecida localmente, mas não pertence a ACTION_SPECS até receber tipos literais e hashes canônicos. Nenhuma candidata é lida, nenhuma fonte Lean é editada e o compilador não é chamado neste estado.
