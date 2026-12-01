# Página R5 → R6: as frases que mudam

Proposta da gerência c1, a ler antes da rodada. Todo o resto da R5 fica igual.

## 1. entradas e selo

**Era:** As entradas que o rastreio do caminho principal achou, com o Lean e a GPU dublados, são conferidas por sha256 antes do cálculo, e o selo diz, de cada uma, se era a mesma e se é dado, resultado relido ou saída. O selo só aparece com o autoteste aprovado, cada artefato do contrato produzido nesta rodada e as duas testemunhas conferidas nos bytes da própria rodada.

**Fica:** O rastreio do caminho principal, com o Lean e a GPU substituídos por dublês, achou 696 leituras de fora da pasta. São conferidas por sha256 antes do cálculo 695 delas, com o dado do cache e o que fica ao lado do programa; a exceção é o cache de fontes do sistema gráfico, que não é entrada da teoria. O selo diz, de cada entrada, se era a mesma e se é dado, resultado relido ou saída. As saídas de uma rodada anterior são postas de lado antes do cálculo, e o selo só aparece com o autoteste aprovado, os artefatos do contrato produzidos nesta rodada e as duas testemunhas conferidas nos bytes da própria rodada.

## 2. TorcaoNaOndaPlana

**Era:** a onda chata tem o tensor de Einstein da onda curva sem torção de perfil (a′, c′) se, e só se, a′ + c′ = 2λ².

**Fica:** a onda chata tem o tensor de Einstein da onda sem torção de perfil (a′, c′) se, e só se, a′ + c′ = 2λ².
