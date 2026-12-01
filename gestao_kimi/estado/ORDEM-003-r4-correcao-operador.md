# ORDEM-003 r4 — correção local de aridade autorizada pelo operador

Estatuto: `[INPUT]` para a autorização humana e `[REAL]` para os hashes medidos.

## Identidade preservada

- ordem: `ORDEM-003`
- revisão: `4`
- ação: `fechar_ramos_decide_pivo`
- módulo: `ACorrecaoDaEscalonadora`
- SHA-256 da ordem original: `07928c0412d35e3d86a5642e65597442d73a0b6645d994f694bdf9e23913d187`
- dispatch: `70a24dc2ac152f711f22aabb6327b349e60c50519bbbeda1a2aa4bd6dd1f276d`

## Autorização e limite

O operador determinou que o bloqueio da ORDEM-003 seja resolvido e a ordem executada até o fim,
sem devolução ao Kimi. Determinou também que qualquer necessidade de tocar o kernel da v415
ou outro documento seja satisfeita trabalhando sobre uma cópia. Portanto, a v415, o kernel, o
Atlas, a memória comum, a ordem original e os contratos originais permanecem somente leitura.

## Correção mínima

A sonda de aridade mediu que `aConfigE` recebe 18 listas depois de `l` e `v`. Os dois enunciados
pinados dos ramos fornecem 19 listas apenas na configuração inicial. A correção local remove
somente o último `[]` excedente imediatamente depois de `(R.flatMap encodePivoInv)` em:

- `ramo_decidePivo_some`;
- `ramo_decidePivo_none`.

Nenhum outro argumento, custo, estado final, símbolo aceito ou enunciado é alterado. O texto
depositado pelo Kimi continua preservado; esta correção é um contrato local ao lado, autorizado
diretamente pelo operador.

## Novos pins canônicos medidos

- `ramo_decidePivo_some`: `91e610dbe6408d62a5c6cf0f107bd8ab327cecec5dad0c42f7040d0ce509975e`
- `ramo_decidePivo_none`: `91e39c9daea510a5ddc64597be4ccd54fcdbec73ddb25e06e9371ea434ed368c`

A canonicalização é a do executor: retirar o corpo, concatenar `theorem`, nome e enunciado,
aplicar `' '.join(texto.split())` e calcular SHA-256 dos bytes UTF-8, sem nova linha final.

## Condições de conclusão

Trabalhar em cópia; promover somente candidato integral com prefixo baseline idêntico, RC 0,
sem `sorry`, `admit`, axioma novo, `opaque` ou `unsafe`, com os oito relatórios de axiomas e
auditoria independente. A correção não move gate e não altera a v415.
