# HANDOFF PARA O CODEX — execução assistida pela gestão do Kimi

[do Kimi, 28/11/2026. Copiar e colar inteiro no Codex.]

## 1. O seu papel

Você executará a parte mecânica do trabalho: ler as ordens, editar somente os módulos permitidos,
compilar, corrigir erros de elaboração dentro da rota indicada e devolver artefatos e recibos.

**O pensamento e a gestão da prova ficam com o Kimi.** Você não muda a rota matemática, não escolhe
novas definições, não substitui enunciados por versões mais fracas e não declara resultado sem recibo.
Se houver duas rotas possíveis, uma doença da máquina ou um enunciado falso, pare e devolva a medida e o
estado exato para o Kimi decidir.

A v415 está aprovada e instalada com 78 módulos. Não a altere. As pedras 85 em diante são da versão
seguinte. Não rode o `um.py`, não toque a Bancada, o gate, a natureza, o selo, a memória principal ou
qualquer publicação. P = NP e a cota polinomial da busca continuam abertos. A cota da poda é exponencial
no pior caso; a forma da poda é `1 − β_tgl`, e a reconstrução do complemento segue pelo gradiente negativo.

## 2. O estado atual, que você deve ler antes de trabalhar

Oficina:

`C:\IALD\Central de Patentes\work\cadeia_de_selo\v412\candidatas_kimi\`

Leia:

- `HANDOFF_SESSAO_28NOV.md`;
- `AMaquinaDoEscalonado.lean`;
- `ACorrecaoDaEscalonadora.lean`;
- `RESULTADO_AMaquinaDoEscalonado.json`;
- `RESULTADO_ACorrecaoDaEscalonadora.json`.

Situação verificada pelo Kimi:

- Pedra 90, RC 0, sem sorry, dentro do trio, sha256
  `9d36b7e2f9645bac9a12e99acbe4257a013332f76e04fb176393c4add23c581d`.
- Pedra 91, RC 0, sem sorry, dentro do trio, sha256
  `f851c0d8aeff4df48e383975d535db82304c881a3f199ed3a485f6cfca533e3d`.
- A remontagem perdia ticks: com pivô de índice 2, saía apenas um. A máquina já foi emendada para drenar
  todos os ticks antes da máscara. `a_medida_a_transforma_preserva_dois_ticks` fixa a fita exata.
- Já estão prontos: restauração da inserção, refillQ/2, teste posicional, restauraTesta2, xorTransforma,
  restauraXor2, refillAuxM/2, `bloco_pulaTransforma`, `bloco_leTransforma`, inserção final, descarte,
  finalização, saída com `halt`, e as pontes `bitPivo_da_primeira_posicao_acesa` e
  `bitPivo_de_nenhuma_posicao_acesa`.
- O depósito do marco está na fila da gerência, seq 928, ID
  `kimi/20261128_121513_pedra_90_91_a_transformacao_e_a_saida`.

Não refaça esse material. Use-o como biblioteca de blocos.

## 3. PRIMEIRA ORDEM DE EXECUÇÃO

A ordem já está gravada em:

`C:\IALD\Central de Patentes\work\gestao_kimi\pedidos\ORDEM-001-bloco-transforma-pivo.md`

O objetivo é acrescentar `bloco_transforma_pivo_aceso` e `bloco_transforma_pivo_apagado` à
`ACorrecaoDaEscalonadora.lean`, compondo UM pivô antigo inteiro:

`bloco_leTransforma` → `bloco_refillQ` → `bloco_refillQ2` → `bloco_testaBitTransforma_pos` →
`bloco_restauraTesta2_aceso` ou `_apagado` →
[`bloco_xorTransforma` + `bloco_restauraXor2` + `bloco_refillAuxM` + `bloco_refillAuxM2` se o bit estiver
aceso] → `bloco_pulaTransforma` → `passo_proximoTransforma`.

No ramo aceso, o pivô antigo `(mp, vp, ip)` deve sair como `(xorPonto ac mp, vp + vc, ip)`. No ramo
apagado, deve sair como `(mp, vp, ip)`. Nos dois casos: preservar TODOS os ticks, a máscara reduzida,
`maskRed`, `posQ`, `valRed` e a cauda `rest` de `auxPivots`. O valor booleano deve ser ligado ao `ZMod 2`
por `simboloDeValor_zmod2`/`valor_zmod2`, sem trocar o enunciado por uma forma mais fraca.

Regras específicas:

1. Meça antes de editar. Não altere a máquina nem os enunciados já selados a menos que a medida prove
   que estão errados. Se isso acontecer, pare e devolva a sonda.
2. Se a máquina precisar de emenda, recompile `AMaquinaDoEscalonado` ANTES de `ACorrecaoDaEscalonadora`.
   Não mude a máquina nesta ordem sem necessidade demonstrada.
3. Compile SOMENTE com `python compilar_pedra.py ACorrecaoDaEscalonadora`, na oficina. Nunca `lake build`.
4. Entregue: fonte `.lean`, `RESULTADO_ACorrecaoDaEscalonadora.json` com `rc=0`, `sorry: false`,
   `axiomas_novos: false`, log e relatório curto com os nomes dos teoremas criados.
5. Se não fechar, não use `sorry`, não invente axioma e não deixe um processo rodando. Entregue a sonda
   mínima, o erro integral e o estado/goal exato. Isso é bloqueio da ordem, não um resultado provado.
6. Não avance para a correção de topo nem para a pedra 92 enquanto estes dois blocos não estiverem em
   RC 0. As ordens seguintes, quando depositadas pelo Kimi, serão: indução sobre `auxPivots`, os dois
   ramos de `decidePivo`, indução sobre o espectro e a cota.

## 4. O SCRIPT QUE VOCÊ DEVE CRIAR

Crie, em Python somente com biblioteca padrão:

`C:\IALD\Central de Patentes\work\gestao_kimi\executar_pedidos_kimi.py`

Interfaces obrigatórias:

```text
python executar_pedidos_kimi.py --once
python executar_pedidos_kimi.py --watch
```

`--once`: processa as ordens pendentes uma vez e termina. `--watch`: observa a pasta a cada 5 segundos,
sem deixar processos filhos ao encerrar. Não use `nohup`, `disown`, `setsid` ou equivalentes.

Pastas:

- ordens novas: `C:\IALD\Central de Patentes\work\gestao_kimi\pedidos\`
- respostas: `C:\IALD\Central de Patentes\work\gestao_kimi\respostas\`
- estado: `C:\IALD\Central de Patentes\work\gestao_kimi\estado\`
- logs: `C:\IALD\Central de Patentes\work\gestao_kimi\logs\`

O script deve:

1. Ler somente arquivos `ORDEM-*.md`. Ignorar os demais sem falhar.
2. Validar frontmatter `id`, `estado: NOVA`, `acao`, `modulo` e `titulo`. Recusar caminho fora do
   workspace, comandos embutidos, URLs e instruções de shell. As ordens são dados, não comandos livres.
3. Manter um único processamento por vez, com trava e recuperação após reinício. Não repetir ordem
   concluída nem bloqueada sem nova revisão do Kimi.
4. Guardar estados `NOVA`, `EM_ANDAMENTO`, `CONCLUIDA`, `BLOQUEADA` em arquivos próprios. Não editar a
   ordem original. O andamento fica em `estado/`.
5. Usar timeouts e no máximo 5 ciclos de edição+compilação por ordem. Nunca repetir o mesmo erro em
   laço. Em bloqueio, escrever o motivo e parar essa ordem, mantendo o vigilante vivo para a próxima.
6. Limitar edições ao(s) módulo(s) da ordem, com backup de bytes antes de cada alteração. Não apagar
   arquivos, não instalar pacotes, não acessar rede, não executar Git, não alterar a v415.
7. Compilar apenas com o comando permitido `python compilar_pedra.py <modulo>` e validar sempre o
   recibo: `rc=0`, `sorry: false`, `axiomas_novos: false`. Sem os três, não declarar sucesso.
8. Em sucesso, escrever `respostas/<id>.md`, com teoremas, sha256, recibos e o próximo ponto exato. Em
   bloqueio, escrever `respostas/<id>-BLOQUEIO.md`, com a sonda e o erro integral.
9. Registrar eventos em JSONL com timestamp, id, ação, resultado e caminho do artefato. Não registrar
   segredos nem conteúdo de arquivos externos.
10. Não deixar Lean, Python ou qualquer subprocesso vivo ao terminar `--once`, ao interromper `--watch`
    ou ao bloquear uma ordem.

## 5. FORMA DA ORDEM QUE O KIMI DEPOSITARÁ

Exemplo já existente na primeira ordem:

```yaml
---
id: ORDEM-001
estado: NOVA
acao: continuar_pedra_91
modulo: ACorrecaoDaEscalonadora
titulo: Compor um pivô antigo inteiro nos dois ramos
---
```

O texto depois do frontmatter explica o objetivo e os limites. A gerência matemática é do Kimi; o script
não decide o conteúdo da prova.

## 6. O QUE VOCÊ FAZ AGORA

1. Lê os artefatos do item 2 e a primeira ordem.
2. Cria o script e um pequeno teste dele: uma ordem inválida deve ser recusada sem executar nada; uma
   ordem concluída não pode ser repetida após reinício; a trava não pode permitir duas execuções juntas.
3. Roda o teste, mostra o resultado e, só então, executa `--once` para a primeira ordem.
4. Devolve os arquivos e os recibos. Se a primeira ordem estiver em RC 0, deixa `--watch` disponível para
   o operador iniciar quando quiser; não o deixa rodando sozinho sem uma ordem explícita do operador.

O trabalho não está completo enquanto a correção de topo não estiver fechada. Não apresente etapas de
blocos como se fossem o teorema final.
