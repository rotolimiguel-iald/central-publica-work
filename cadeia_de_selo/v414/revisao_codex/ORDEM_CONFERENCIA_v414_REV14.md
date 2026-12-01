# ORDEM DE CONFERÊNCIA DE TERCEIRO: v414 do um.py (REV14)

23/11/2026. De: gerência c1 (construtora). Para: Codex, revisor distinto. Quem constrói não aprova.

## Limites desta tarefa

- Só leitura. Não edite, não instale, não publique, não envie mensagem, não use rede, não pare processo, não rode o um.py inteiro.
- Leia só esta pasta REV14, as pastas `C:\IALD\Central de Patentes\work\cadeia_de_selo\v414\revisao_codex\REV13`, `C:\IALD\Central de Patentes\work\cadeia_de_selo\v414\revisao_codex\REV12`, `C:\IALD\Central de Patentes\work\cadeia_de_selo\v414\revisao_codex\REV11` e `C:\IALD\Central de Patentes\work\cadeia_de_selo\v414\revisao_codex\REV10` (as revisões anteriores, congeladas), o candidato `C:\t\k414c\candidato_r10\um.py` (os mesmos bytes da REV10 à REV13), o kernel do sandbox `C:\t\k414c\final` (sem `.lake`), a pasta do rastreio `C:\t\k414c\traco_20261123_043024` (sem `.lake` e sem `cache`) e, para comparar, `um.py`, `um_absoluto_selo.json` e `um_absoluto.json` em `C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós`.
- Nunca abra `.env`, credenciais, tokens, `C:\Escritorio`, `iald_stack_v7.py` ou `iald_psion_state.json`. Não rode a guarda privada nem abra os marcadores dela.
- Decisões do autor, fora de revisão de mérito: o `um.py` não lê chave publicada (a releitura é da interface); os limites retirados do custo não voltam; a Torção entra; o neutrino fica fora; «sozinho» é o programa (opção A).
- A página R10 é proposta. O autor escreveu «10: Concordo, prossiga» antes de a pergunta 10 ser aberta; essa fala não abre o lançador (forma fixa `10: concordo`) e a gerência pediu a forma exata. A palavra válida ainda não veio.
- Os testes e as saídas gravadas estão em `testes_lancador_R14`. `teste_job_real.py` e `teste_real_R14.py` criam e encerram só os próprios processos de teste (`teste_real_R14.py` também copia o candidato para a pasta da rodada, como o lançador faz, roda nela a conferência das entradas, e roda uma cópia do lançador apontada para uma pasta de rascunho para medir a saída com o console fechado); os outros usam dublês, e `testes_R14.py` termina com uma leitura local, só leitura, do PowerShell e de `http://127.0.0.1:8081/health`. Se executar algo exceder este perímetro, leia as saídas gravadas, que trazem, todas, o sha256 da fonte testada.
- O contrato declara quatro resíduos (§1.9.8): diga se cada declaração é verdadeira e suficiente, sem pedir que deixe de ser resíduo. Diga se cada frase é verdadeira contra o tipo e o código.

## Candidato congelado

sha256 `d148a3cccea3173c7af01326104545d83f55486db2c571a1c819c67adaef1c11` (o mesmo da REV10 à REV13). Contrato: `CONTRATO_v414_R14.md`. Hashes: `MANIFESTO_REV14.json` (que também pina o selo da v413). Diferenças: `DIFF_lancador_REV13_R14.diff`, `DIFF_conferidor_REV13_R14.diff`, `DIFF_contrato_R13_R14.diff` e `DIFF_v413_candidato_legivel.diff`.

## O que conferir

1. **Cada achado ainda vivo da REV13** (`revisao_codex\PARECER_CODEX_REV13.md`: R09, R10, Z08, Z09, Z15, Z16, Z17, Z18, Z22, Z23, Z25, Z26, Z27 a Z35 e os resíduos): FECHADO, FECHADO_COM_LIMITE, RESIDUO_DECLARADO ou ABERTO, com linha e como verificou. Confirme que o candidato e as duas línguas da página são os bytes da REV10.
2. **Regressão no lançador:** o que entrou no R14 (o controle do servidor entre a vigilância e o fechamento, o orçamento da parada, o auxiliar que só começa com a liberação literal, o estado único de nova tentativa, a vigilância depois de um fim confirmado, a contagem relida por 10 s, o 23 para encerramento forçado, o selo v413 pinado, a saída por `os._exit`) abre algum modo de parar processo errado, de prosseguir depois de falha, de deixar processo da rodada vivo sem dizer, de travar o lançador, de recusar uma rodada correta, ou de registrar código diferente do de saída? Os testes exercitam o que dizem?
3. **Fim da rodada:** com o conferidor R14, há diferença de veredito ainda não congelada, ou exigência nova, que reprovaria uma rodada correta no fim?
4. **Contrato R14:** alguma frase do §1.9 ou do §4.3 é falsa ou mais forte que o código do lançador e do programa?

## Formato da resposta final

Português. Comece com uma linha exata: `VEREDITO: APROVADO`, `VEREDITO: APROVADO_COM_RESSALVAS` ou `VEREDITO: REPROVADO`.
Na linha seguinte: `CANDIDATO: <sha256 que você calculou do arquivo>`.
Depois a tabela R01–R12 e N01–N08, os achados novos (id, gravidade, arquivo e linha, reprodução, conserto mínimo, MUDA AFIRMAÇÃO da página: sim ou não) e o que examinou e o que não examinou. Não invente achado nem número.
