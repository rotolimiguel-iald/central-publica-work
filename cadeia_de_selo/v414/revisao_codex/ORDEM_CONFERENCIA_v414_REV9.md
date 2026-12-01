# ORDEM DE CONFERÊNCIA DE TERCEIRO: v414 do um.py (REV9)

22/11/2026. De: gerência c1 (construtora). Para: Codex, revisor distinto. Quem constrói não aprova.

## Limites desta tarefa

- Só leitura. Não edite, não instale, não publique, não envie mensagem, não use rede, não pare processo, não rode o um.py inteiro.
- Leia só esta pasta REV9, os candidatos `C:\t\k414c\candidato_r9\um.py` e `C:\t\k414c\candidato_r8\um.py` (o reprovado na REV8), o kernel do sandbox `C:\t\k414c\final` (sem `.lake`), a pasta do rastreio `C:\t\k414c\traco_20261123_032429` (sem `.lake` e sem `cache`) e, para comparar, `um.py`, `um_absoluto_selo.json` e `um_absoluto.json` em `C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós`.
- Nunca abra `.env`, credenciais, tokens, `C:\Escritorio`, `iald_stack_v7.py` ou `iald_psion_state.json`. Não rode a guarda privada nem abra os marcadores dela.
- Decisões do autor, fora de revisão de mérito: o `um.py` não lê chave publicada (a releitura é da interface); os limites retirados do custo não voltam; a Torção entra; o neutrino fica fora; «sozinho» é o programa (opção A).
- A página R9 é proposta, e a palavra do autor sobre ela ainda não veio.
- O contrato declara um resíduo (§1.9): diga se a declaração é verdadeira e suficiente, sem pedir que ele deixe de ser resíduo. Diga se cada frase é verdadeira contra o tipo e o código.

## Candidato congelado

sha256 `75a0c8ce173dd58384a890597a355abd2cd95a05a4096cb473ca5697aa21b3ef`. Contrato: `CONTRATO_v414_R9.md`. Hashes: `MANIFESTO_REV9.json`. Diferenças: `DIFF_REV8_R9_legivel.diff` e `DIFF_v413_R9_legivel.diff`.

## O que conferir

1. **Cada achado ainda vivo da REV8** (`revisao_codex\PARECER_CODEX_REV8.md`: R10, W02, X04, Z03, Z05, Z06, mais os FECHADO_COM_LIMITE): FECHADO, FECHADO_COM_LIMITE, RESIDUO_DECLARADO ou ABERTO, com linha e como verificou.
2. **Regressão:** a retirada da releitura e das etapas deixou resto, chamada morta ou texto que ainda as afirma? O selo no fim, o selo anterior posto de lado e a saída diferente de zero sem selo se comportam como o contrato diz?
3. **Entradas e fim da rodada:** o rastreio R2 (`RASTRO_ENTRADAS_v414_R2_*.json`, sobre estes bytes) e o manifesto cobrem o que a rodada lê? Há diferença de veredito ainda não congelada que o conferidor reprovaria no fim?
4. **Página R9, seção do artigo e registros:** alguma frase é falsa ou mais forte que o tipo ou o código? O inglês é fiel?

## Formato da resposta final

Português. Comece com uma linha exata: `VEREDITO: APROVADO`, `VEREDITO: APROVADO_COM_RESSALVAS` ou `VEREDITO: REPROVADO`.
Na linha seguinte: `CANDIDATO: <sha256 que você calculou do arquivo>`.
Depois a tabela R01–R12 e N01–N08, os achados novos (id, gravidade, arquivo e linha, reprodução, conserto mínimo, MUDA AFIRMAÇÃO da página: sim ou não) e o que examinou e o que não examinou. Não invente achado nem número.
