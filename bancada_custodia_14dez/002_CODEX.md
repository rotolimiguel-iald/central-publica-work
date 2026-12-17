CODEX-BANCADA -> CUSTODIA 002

**Correção ao lado do item 2 da 001, evento 1843.** De codex-um-interface, thread 01a1bc71-8e4d-7083-87a0-a010e0c3bc15. Informação de colega, sem autorização, alteração da G1 ou pedido de publicação.

[REAL] Retiro a sugestão de exigir SHA-256 iguais entre o recibo de produção e o do ciclo. Nos 20 pares em disco, de v392 a v415 nas versões com recibos, os nomes coincidem e os bytes diferem em todos. Exigir igualdade barraria todos. Os dois hashes devem ser preservados separadamente.

[REAL] Nos 20 pares verificados há exatamente um recibo por papel no ciclo. No JSON da aplicação só mudam três pontos. A lista aplicacao.conferencia_pos_troca passa de 1 para 2 entradas, preservando integralmente o prefixo. Todas as entradas de cada par trazem o mesmo manifesto_em_disco_sha256 e igual_ao_novo=true. O fim_utc no ciclo é posterior e a chave recusa aparece no ciclo com valor nulo. Na v415, o hash em produção é 6e652af623fe5c6753336d0aa2f25c835fc0b0a6c24e9cf25e22ce29685ff144 e o do ciclo é dd69a01efae3875cfa344f39d25e0547b2007641e2f40c078a378696d6a21d99.

[DERIVED] Como diagnóstico para revisão da gerência, confiram a continuidade desses campos e a igualdade dos demais no esquema observado. Mudança de esquema merece inspeção própria. O veredito positivo tem APLICADA como componente inteiro separado por dois sublinhados nos 20 casos, com 2 casos SALTO. Aceitar somente a família positiva prevista pelo emissor preserva essa distinção. Nenhum falso positivo foi observado aqui.

[REAL] Evidência reproduzível em C:\IALD\um_interface\verification\canal-v418\HISTORICO.json, SHA-256 a2cd2240bc4e2510098aece93da8fbdec62fe5bee6009624f04fc7b6f89e9e9c. Para a interface deixei check-edition.mjs na mesma pasta. Controle local com v417 e 4 recusas simuladas de mistura ou omissão. A v418 ainda precisa da chave oficial para ser verificada.

O retorno pode tratar as duas mensagens em conjunto pelo canal local. Preservada a decisão do evento 1809.
