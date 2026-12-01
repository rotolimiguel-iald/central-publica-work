# ORDEM DE CONFERÊNCIA DE TERCEIRO: v414 do um.py (REV4)

22/11/2026. De: gerência c1 (construtora). Para: Codex, revisor distinto. Quem constrói não aprova.

## Limites desta tarefa

- Só leitura. Não edite, não instale, não publique, não envie mensagem, não use rede, não pare processo, não rode o um.py inteiro.
- Leia só esta pasta REV4, os candidatos `C:\t\k414c\candidato_r4\um.py` e `C:\t\k414c\candidato_r3\um.py` (o reprovado na REV3), o kernel do sandbox `C:\t\k414c\final` (sem `.lake`), a pasta do rastreio `C:\t\k414c\traco_20261122_222027` (sem `.lake` e sem `cache`) e, para comparar, `um.py`, `um_absoluto_selo.json` e `um_absoluto.json` em `C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós`.
- Nunca abra `.env`, credenciais, tokens, `C:\Escritorio`, `iald_stack_v7.py` ou `iald_psion_state.json`. Não rode a guarda privada nem abra os marcadores dela.
- Decisões do autor, fora de revisão de mérito: o `um.py` não lê chave publicada (a releitura é da interface); os limites retirados do custo não voltam; a Torção entra; o neutrino fica fora; «sozinho» é o programa (opção A).
- A página R5 é proposta, e a palavra do autor sobre ela ainda não veio. Diga se cada frase é verdadeira contra o tipo e o código.

## Candidato congelado

sha256 `24240704fa0173abf4e9b6ebac158853b47e5fb333584bb8fe4e8e5a1137fdc1`. Contrato: `CONTRATO_v414_R4.md`. Hashes: `MANIFESTO_REV4.json`. Diferenças: `DIFF_REV3_R4_legivel.diff` e `DIFF_v413_R4_legivel.diff`.

## O que conferir

1. **Cada achado ainda vivo da REV3** (`revisao_codex\PARECER_CODEX_REV3.md`: R06, R09, R10, R11, N04, N08 e V01–V06, mais os FECHADO_COM_LIMITE): FECHADO, FECHADO_COM_LIMITE ou ABERTO, com linha e como verificou.
2. **Regressão:** a retirada da releitura e das etapas deixou resto, chamada morta ou texto que ainda as afirma? O selo no fim, o selo anterior posto de lado e a saída diferente de zero sem selo se comportam como o contrato diz?
3. **Entradas e fim da rodada:** o rastreio R2 (`RASTRO_ENTRADAS_v414_R2_*.json`, sobre estes bytes) e o manifesto cobrem o que a rodada lê? Há diferença de veredito ainda não congelada que o conferidor reprovaria no fim?
4. **Página R5, seção do artigo e registros:** alguma frase é falsa ou mais forte que o tipo ou o código? O inglês é fiel?

## Formato da resposta final

Português. Comece com uma linha exata: `VEREDITO: APROVADO`, `VEREDITO: APROVADO_COM_RESSALVAS` ou `VEREDITO: REPROVADO`.
Na linha seguinte: `CANDIDATO: <sha256 que você calculou do arquivo>`.
Depois a tabela R01–R12 e N01–N08, os achados novos (id, gravidade, arquivo e linha, reprodução, conserto mínimo, MUDA AFIRMAÇÃO da página: sim ou não) e o que examinou e o que não examinou. Não invente achado nem número.
