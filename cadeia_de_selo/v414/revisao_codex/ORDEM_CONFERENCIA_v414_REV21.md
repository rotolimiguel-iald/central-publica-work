# ORDEM DE CONFERÊNCIA DE TERCEIRO: v414 do um.py (REV21)

23/11/2026. De: gerência c1 (construtora). Para: Codex, revisor distinto. Quem constrói não aprova.

## Limites desta tarefa

- Só leitura. Não edite, não instale, não publique, não envie mensagem, não use rede, não pare processo, não rode o um.py inteiro.
- Leia só esta pasta REV21, as pastas `C:\IALD\Central de Patentes\work\cadeia_de_selo\v414\revisao_codex\REV20`, `C:\IALD\Central de Patentes\work\cadeia_de_selo\v414\revisao_codex\REV19`, `C:\IALD\Central de Patentes\work\cadeia_de_selo\v414\revisao_codex\REV18`, `C:\IALD\Central de Patentes\work\cadeia_de_selo\v414\revisao_codex\REV17`, `C:\IALD\Central de Patentes\work\cadeia_de_selo\v414\revisao_codex\REV16`, `C:\IALD\Central de Patentes\work\cadeia_de_selo\v414\revisao_codex\REV15`, `C:\IALD\Central de Patentes\work\cadeia_de_selo\v414\revisao_codex\REV14`, `C:\IALD\Central de Patentes\work\cadeia_de_selo\v414\revisao_codex\REV13`, `C:\IALD\Central de Patentes\work\cadeia_de_selo\v414\revisao_codex\REV12`, `C:\IALD\Central de Patentes\work\cadeia_de_selo\v414\revisao_codex\REV11` e `C:\IALD\Central de Patentes\work\cadeia_de_selo\v414\revisao_codex\REV10` (as revisões anteriores, congeladas), o candidato `C:\t\k414c\candidato_r10\um.py` (os mesmos bytes da REV10 à REV20), o kernel do sandbox `C:\t\k414c\final` (sem `.lake`), a pasta do rastreio `C:\t\k414c\traco_20261123_043024` (sem `.lake` e sem `cache`) e, para comparar, `um.py`, `um_absoluto_selo.json` e `um_absoluto.json` em `C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós`.
- Nunca abra `.env`, credenciais, tokens, `C:\Escritorio`, `iald_stack_v7.py` ou `iald_psion_state.json`. Não rode a guarda privada nem abra os marcadores dela.
- Decisões do autor, fora de revisão de mérito: o `um.py` não lê chave publicada (a releitura é da interface); os limites retirados do custo não voltam; a Torção entra; o neutrino fica fora; «sozinho» é o programa (opção A).
- A palavra do autor sobre a página R10 veio na forma fixa: «10: concordo» (12 bytes, sha16 `d2d309a7716afc30`), guardada por bytes na casa; o recibo só é montado depois de uma revisão aprovadora. A fala anterior, «10: Concordo, prossiga», segue recusada pela forma fixa.
- Os testes e as saídas gravadas estão em `testes_lancador_R21`. A contraprova `SAIDA_testes_R21_contraprova_REV20.txt` roda a mesma bateria nos bytes do lançador da REV20: falham só Z65, Z66 e Z67. `teste_job_real.py` e `teste_real_R21.py` criam e encerram só os próprios processos de teste (`teste_real_R21.py` também copia o candidato para a pasta da rodada, como o lançador faz, roda nela a conferência das entradas, roda cópias do lançador apontadas para pastas de rascunho para medir a saída com o console fechado e o relançamento desprendido, e confere pelos PIDs que os processos do prazo estourado e do neto saíram); os outros usam dublês, e `testes_R21.py` termina com uma leitura local, só leitura, do PowerShell e de `http://127.0.0.1:8081/health`. O teste de órfãos contra o encerramento da tarefa (`desprender`) foi feito com a ferramenta da sessão e está em registro manual. Se executar algo exceder este perímetro, leia as saídas gravadas, que trazem, todas, o sha256 da fonte testada.
- O contrato declara cinco resíduos (§1.9.8): diga se cada declaração é verdadeira e suficiente, sem pedir que deixe de ser resíduo. Diga se cada frase é verdadeira contra o tipo e o código.

## Candidato congelado

sha256 `d148a3cccea3173c7af01326104545d83f55486db2c571a1c819c67adaef1c11` (o mesmo da REV10 à REV20). Contrato: `CONTRATO_v414_R21.md`. Hashes: `MANIFESTO_REV21.json` (que também pina o selo da v413). Diferenças: `DIFF_lancador_REV20_R21.diff`, `DIFF_conferidor_REV20_R21.diff` (vazio: o conferidor é o do R15), `DIFF_contrato_R20_R21.diff` e `DIFF_v413_candidato_legivel.diff`.

## O que conferir

1. **Cada achado ainda vivo da REV20** (`revisao_codex\PARECER_CODEX_REV20.md`: R10, Z17, Z22, Z28, Z38, Z41, Z43, Z48, Z50, Z53, Z55, Z56, Z59 a Z61, Z65 a Z67, o resíduo (b) e as frases do §1.9.4 e do §1.9.5): FECHADO, FECHADO_COM_LIMITE, RESIDUO_DECLARADO ou ABERTO, com linha e como verificou. Confirme que o candidato e as duas línguas da página são os bytes da REV10.
2. **Regressão no lançador:** o que entrou no R21 (o carimbo do fim da saída tomado e publicado sob a trava da decisão do teto, e a leitura de cada linha sob a mesma trava; o teto conferido outra vez na admissão de uma nova parada, sob o controle do servidor; as pastas excluídas dos auxiliares comparadas pelo caminho real resolvido) abre algum modo de parar processo errado, de prosseguir depois de falha, de deixar processo da rodada vivo sem dizer, de travar o lançador, de recusar uma rodada correta, ou de registrar código diferente do de saída? Os testes exercitam o que dizem?
3. **Fim da rodada:** com o conferidor (o do R15), há diferença de veredito ainda não congelada, ou exigência nova, que reprovaria uma rodada correta no fim?
4. **Contrato R21:** alguma frase do §1.9 ou do §4.3 é falsa ou mais forte que o código do lançador e do programa?

## Formato da resposta final

Português. Comece com uma linha exata: `VEREDITO: APROVADO`, `VEREDITO: APROVADO_COM_RESSALVAS` ou `VEREDITO: REPROVADO`.
Na linha seguinte: `CANDIDATO: <sha256 que você calculou do arquivo>`.
Depois a tabela R01–R12 e N01–N08, os achados novos (id, gravidade, arquivo e linha, reprodução, conserto mínimo, MUDA AFIRMAÇÃO da página: sim ou não) e o que examinou e o que não examinou. Não invente achado nem número.
