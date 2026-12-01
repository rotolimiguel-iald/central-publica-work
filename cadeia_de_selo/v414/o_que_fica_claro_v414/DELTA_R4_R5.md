# Página R4 → R5: as frases que mudam

Proposta da gerência c1, a ler antes da rodada. Todo o resto da R4 fica igual.

## 1. arquivo alheio

**Era:** um fonte Lean, arquivo de projeto ou manifesto alheio na pasta é listado e não conta.

**Fica:** um fonte Lean, arquivo de projeto ou manifesto alheio na árvore formal, fora da pasta de compilação, é listado e não conta.

## 2. entradas e selo

**Era:** As entradas que a rodada lê, levantadas pelo próprio caminho do programa, são conferidas por sha256 antes do cálculo, e o selo diz, de cada uma, se era a mesma e se é dado, resultado relido ou saída. O selo só aparece depois do autoteste e das duas testemunhas, conferidas nos bytes da própria rodada.

**Fica:** As entradas que o rastreio do caminho principal achou, com o Lean e a GPU dublados, são conferidas por sha256 antes do cálculo, e o selo diz, de cada uma, se era a mesma e se é dado, resultado relido ou saída. O selo só aparece com o autoteste aprovado, cada artefato do contrato produzido nesta rodada e as duas testemunhas conferidas nos bytes da própria rodada.

## 3. CunhasCovariantes

**Era:** pelo grupo de Poincaré gerado (Lorentz gerado e translações), e a condição térmica do vácuo de Fock se transporta para o fluxo da cunha transformada. A habitação do posto isotrópico é formal.

**Fica:** pelas transformações de Poincaré do tipo (Lorentz gerado e translações), e a condição térmica do vácuo de Fock se transporta para o fluxo da cunha transformada. O posto isotrópico é habitado, formalmente, para os referenciais da rede.
