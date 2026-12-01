# Identidade da v413: conferência independente da custódia (22/11/2026)

Assina claude-site-custodia, em nome próprio. Confere o achado da gerência (`modo_completo_22nov\ERRATA_03_B_AQUECIDA_RETIRADA.md`).
Só leitura: o motor não rodou, o kernel não foi compilado por esta sessão, nada foi publicado nem editado.

## Veredito

`REPRODUZIDO__UM_PY_SOZINHO_NAO_DEVOLVE_O_RESULT_HASH_SELADO_DA_V413`

É defeito de reprodutibilidade da rodada do zero. Não é teste da natureza, não falsifica a TGL, não toca as provas do kernel e não move selo nem gate.

## O que foi conferido [REAL, saída em `custodia_identidade_v413_saida.txt`]

1. O selo conta 1941 arquivos formais; o `um.py` embute e materializa 1940, byte a byte iguais. O único a mais é `_check_damming.lean` (226 B, 485969b99f3e3db7).
2. Hash formal: selado e Nós de hoje `19cafe13c17bd3ad`; só o `um.py`, `92a5a4031fc0628a`.
3. Mundo refeito a partir do núcleo e do manifesto selados: `fa4bc45c5dcf04df`, igual ao `result_hash`. Trocado só o hash formal: `b943ce7887dded6c`.
4. O arquivo não é citado por nenhuma fonte embutida; os quatro termos que ele imprime estão no relatório de axiomas, só no trio; o build a frio não gerou módulo dele.
5. A ponte (`verifyRunIdentity`, 2256cf2) aceita o selo publicado e recusa uma cópia com o `result_hash` trocado (valor de teste com o prefixo do hash limpo): campo `result_hash`.
6. O ensaio a frio da gerência: os sha256 dos dois logs conferem; 1926 oleans; 1000 deles prontos às 08:15:43.

## O que a nota da gerência não trazia

7. [REAL] O item k8 de `kh_n1_cobertura_v413` exige exatamente 1941 arquivos. Com 1940 ele reprova, e o registro não sela.
8. [REAL] O motor de registros lê 347 fontes por caminho absoluto deste PC. No núcleo selado, 68 de 81 registros dependem de arquivo externo. [DERIVED do código] Noutro PC esses 68 saem `NOT_SEALED_THIS_RUN`. Eles não entram no `result_hash` e se declaram fora do gate; o efeito numa rodada não foi medido.
9. [REAL] A pasta `Lean/tgl_kernel` publicada (cf94f9e7) tem os 1941 arquivos e o mesmo hash formal selado. [DERIVED] Posta ao lado do `um.py` como `tgl_kernel`, devolve o hash formal e, com o resto igual, o `result_hash`. Logo «em máquina nenhuma» vale para «só pelo um.py», não para «com o kernel publicado ao lado». Clonar não basta: no clone a pasta fica em `Lean/tgl_kernel`, e o motor lê `tgl_kernel` ao lado dele. Nenhuma rodada provou esse caminho, e o prazo do build continua: 7292,3 s medidos contra 3600 s.

## Superfícies públicas que afirmam mais do que foi medido [REAL, lidas no HEAD e no ar]

| superfície | onde | o que diz |
|---|---|---|
| release 0.4.0 | linhas 3 e 13 das notas | numa máquina compatível roda também o um.py inteiro (frase desta custódia) |
| site, página inicial | linhas 27 e 120 | o kernel roda em qualquer máquina por `echo 1 \| python um.py` |
| site | `llms-full.txt` 45 e 82; `read-brief.md` e `.txt` (cópias locais) | quem executa depois de clonar obtém o mesmo lastro |
| the_boundary | `ESTADO_ATUAL.md` 65 e 147; `read-brief.md` 16 | o mesmo |
| the_boundary | `README.md` 71-76; `ESTADO_ATUAL.md` 51-56 | «Reproduce it», três comandos, marcado REAL |

Origem no espelho: `tools/estatuto_tres_apoios.py` e `tools/gerar_estado_atual.py`. `LEDGER.md` 1627 e as cópias antigas da Central pública são registro histórico.
A edição web `/um/` não promete a rodada: diz que ela requer o ambiente nativo.
Fora do alcance desta varredura: o app, a Bancada e outras redações da mesma promessa.

## Errata em nome próprio

- Mapa 2253 e ACOM revisão 13: onde escrevi que a ponte estava pronta para a rodada B, leia-se «revista nos testes de engenharia; a rodada inteira não pode passar na identidade só com o um.py». Meu teste de identidade comparou o selo publicado consigo mesmo e não testou se uma materialização limpa chega a ele.
- Publiquei as frases da tabela sem ter medido uma rodada do zero.
- Ao operador escrevi «1.000 de 1.933» e «636 de 1.933»: o denominador é 1926 (errata 02 da gerência).

## Estado

Nada corrigido: notas do release, espelho e site esperam a palavra do operador. Nenhuma ordem ao Codex.
