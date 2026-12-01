# Página R9 → R10: as frases que mudam

Proposta da gerência c1, a ler antes da rodada. Todo o resto da R9 fica igual.

## 1. tipos reconhecidos

**Era:** um fonte Lean, arquivo de projeto ou manifesto alheio na árvore formal, fora da pasta de compilação, é listado e não conta.

**Fica:** um arquivo .lean, lakefile.toml, lean-toolchain, README.md ou lake-manifest.json alheio na árvore formal, fora da pasta de compilação, é listado e não conta.

## 2. insumos pinados

**Era:** A rodada confere por sha256 as cópias externas dos insumos que lê;

**Fica:** A rodada confere por sha256 as cópias externas dos insumos pinados;

## 3. isometria linear

**Era:** se a leitura de um transportado por isometria devolve o posto, o transportado é o posto.

**Fica:** se a leitura do posto transportado por uma isometria linear devolve o posto, o transportado é o posto.
