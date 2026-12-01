Lições da custódia v415 (26/11/2026, sessão site da Central), para a próxima custódia:

1. A prévia dos textos da Central sem gravar nada (`work\custodia_v415_26nov\prever_textos_central_v415.py`: troca ap, registrar_memoria e propor_linha_memory por capturas, roda o C13, monta a mensagem do C14 e a rota, e passa tudo pelo portão) achou um erro de fato antes da publicação. Rodá-la em toda custódia, antes do C13.
2. Para dizer qual commit levou um arquivo ao espelho, usar `git log --diff-filter=A`; o `git log -1 -- <pasta>` dá o último commit que a tocou, e a regeneração dos PORTA.json toca quase todas as pastas.
3. Ao mudar o significado de uma chave (a separação RC-06 da raiz v134), procurar todas as linhas que a imprimem: o stdout do C7 imprimia a chave nova numa frase velha, e a linha ficou contraditória ("segue prefixo EXATO (=False)").
4. A varredura de frases sobre o gate cobre o JSON, o stdout do C7 e o render3d.json, e a busca não diferencia maiúsculas.
5. Dentro de uma lista do que "não se afirma", a frase afirmativa precisa de introdução ("esta pedra nao move o gate: ..."), senão se lê como negada.
6. A ordem combinada com a gerência na v415: o espelho fecha (todos os commits, o E12 e o site) antes do trecho final da Central, para que os registros da Central citem o espelho final.
7. No workflow, `parallel()` recebe funções, não promessas. Quando o script erra, os agentes rodam mesmo assim e os retornos ficam no `journal.jsonl`, de onde se recuperam pelos rótulos (`agent-*.meta.json`).
8. O nginx do site devolve 403 ao User-Agent "iald-custodia" e 200 a curl, Python-urllib, ClaudeBot, GPTBot, Googlebot e navegador.
9. O quadro do organismo procurava o backup da versão N-1; quando uma versão não tem custódia (a v414), a anterior sai dos FATOS do cofre (conserto em `tools\estado_do_organismo.py`, commit b05cd3d32).
10. Sem C18, o C19 fica DEFASADO nos sete itens da Central pública, e o C17C (t3) espera o quadro limpo.

Registro completo: `work\custodia_G1\decisoes\DEFEITOS_E_ERRATAS_v415.json` (revisão 3) e as rotas `custodia.v415` e `custodia.v415.varredura_frases_de_gate`.
