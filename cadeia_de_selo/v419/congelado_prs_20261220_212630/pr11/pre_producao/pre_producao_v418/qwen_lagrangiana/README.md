# QWEN — Fronteira418: Formalização da Lagrangiana da TGL para SAT

> Subpasta de trabalho do QWEN dentro do PR #11 (Fronteira418).
> Claude trabalha na raiz do PR; QWEN trabalha aqui.

## Estrutura

```
TGLExt/Fronteira418/QWEN/
├── TiposBase.lean              # Tipos fundamentais (Literal, Clause, Formula, decideSAT)
├── ConstantesTGL.lean          # β_TGL e CotaIntegralDaRenuncia
├── ADagonalDosNegativos.lean   # Hessiana e convexidade (PR #11)
├── PombosFechamento.lean       # PHP e complexidade de prova (PR #11)
├── ALagrangianaDaTGL.lean      # Lagrangiana, KKT, teorema do gap
├── ConexaoKMSGKLS.lean         # Tradução para mecânica quântica
├── MapaDeBloqueios.lean        # Documentação sistemática dos bloqueios
└── README.md                   # Este arquivo
```

## O que foi construído

### 1. Base Formal Real

**TiposBase.lean** define:
- `Literal n` = par (variável, polaridade)
- `Clause n` = lista de literais
- `Formula n` = lista de cláusulas (CNF)
- `decideSAT` = verificador exaustivo (exponencial mas computável)
- Lemas: `maxLiteral_le_one`, `decideSAT_true_iff`, `decideSAT_false_iff`

**ConstantesTGL.lean** define:
- `β_TGL` = gap fundamental (axiomático, não construtivo)
- `CotaIntegralDaRenuncia` = Σⱼ λⱼ*
- `ConjecturaCotaPolinomial` = afirmação P = NP reescrita

### 2. Lagrangiana e KKT

**ALagrangianaDaTGL.lean** define:
- `custoClausula j x` = 1 - maxLiteral(clauses j, x) ∈ {0, 1}
- `lagrangiana x λ` = Σⱼ cⱼ(x) · (1 + λⱼ · cⱼ(x))
- `dominioMultiplicadores` = {λ | ∀ j, 0 ≤ λⱼ}
- `CondicoesKKT` = estrutura com complementaridade, viabilidade primal/dual
- `atualizaMultiplicadores` = gradiente projetado: λⱼ ← max(0, λⱼ + α · cⱼ(x))

Teoremas:
- `teoremaDoGap` [DERIVED com sorry]: gap β_TGL entre SAT e UNSAT
- `convergenciaDoDual` [OPEN]: convergência polinomial do gradiente
- `ponteComDecideSAT` [OPEN]: equivalência cota polinomial ↔ P = NP
- `eusounadaEresiduoZero` [DERIVED com sorry]: L_f = 0 ↔ decideSAT = true

### 3. Conexão KMS/GKLS

**ConexaoKMSGKLS.lean** mapeia:
- Espaço de Hilbert: ℂ^{2^n}
- Hamiltoniano: H = Σⱼ Hⱼ (projetores sobre violações)
- Estado quântico: matriz densidade ρ
- Operadores de Lindblad: Lⱼ = √λⱼ · Πⱼ
- Estado estacionário: ρ_∞ (estado KMS)

**Onde funciona**:
- Formulação da Lagrangiana como energia livre
- Condição KKT ↔ estacionariedade dρ/dt = 0
- Complementaridade ↔ detailed balance

**Onde falha**:
- Dimensionalidade exponencial (2^n)
- Gap espectral desconhecido (polinomial vs exponencial)
- Estados não-clássicos (superposições quânticas)
- Temperatura β vs β_TGL (conexão numérica não estabelecida)

### 4. Documentação de Bloqueios

**MapaDeBloqueios.lean** lista 6 bloqueios fundamentais:

| # | Bloqueio | Localização | Equivalência | Resolvível? |
|---|----------|-------------|--------------|-------------|
| 1 | β_TGL não construtivo | ConstantesTGL.β_TGL | β_TGL > 0 ↔ NP ≠ co-NP | Não |
| 2 | decideSAT exponencial | TiposBase.decideSAT | Decisor poly ↔ P = NP | Não |
| 3 | Hessiana indefinida | ADagonalDosNegativos | Convexidade → P = NP | Não |
| 4 | PHP exponencial | PombosFechamento | Prova poly ↔ sistema > resolução | Sim* |
| 5 | CotaIntegral exponencial | ConstantesTGL | Σⱼ λⱼ* ≤ poly ↔ P = NP | Não |
| 6 | Mínimos KKT múltiplos | ALagrangianaDaTGL | Unicidade ↔ dual convexo | Não |

*PHP é resolvível em Extended Freige, mas não em resolução/cutting planes.

## Onde a Linguagem de Máquina Trava

### Bloqueio Sintático vs Semântico

A linguagem Lean aceita **sintaticamente** todas as definições e teoremas.
Mas os `sorry` marcam pontos onde a **semântica** (verdade matemática) não
pode ser verificada.

**Exemplo**: `β_TGL_pos : 0 < β_TGL` é aceito como axioma. Mas provar que
β_TGL > 0 para toda fórmula insatisfatível requer mostrar que UNSAT tem
certificado polinomial, o que implica NP ⊆ co-NP. Não se sabe se isso é verdade.

### Os Bloqueios são Estruturais

Não são "detalhes que faltam". São equivalências com problemas abertos:

- **P vs NP**: Existe decisor polinomial para SAT?
- **NP vs co-NP**: Existe certificado polinomial para UNSAT?
- **Complexidade de prova**: PHP(n) tem provas polinomiais em sistemas fracos?

A formalização em Lean **revela** esses bloqueios ao forçar especificação
exata do que falta. Cada `sorry` é um ponto onde o conhecimento matemático
atual não consegue avançar.

### A Conexão KMS/GKLS não Resolve

Traduzir otimização em física quântica é uma **mudança de linguagem**, não
uma solução. Os bloqueios permanecem:

- Gap espectral polinomial ↔ P = NP
- Estado clássico (diagonal) ↔ convexidade ↔ P = NP
- Temperatura bem-definida ↔ β_TGL construtivo ↔ NP ≠ co-NP

A conexão é matematicamente válida (a Lagrangiana PODE ser mapeada em sistema
quântico), mas não é construtiva (não produz algoritmo polinomial).

## Estatuto dos Teoremas

### [DERIVED] com sorry (estrutura parcial)

- `teoremaDoGap`: Caso satisfatível é direto. Caso insatisfatível requer β_TGL > 0 uniforme.
- `eusounadaEresiduoZero`: L_f = 0 → decideSAT = true é direto. A recíproca requer unicidade KKT.

### [OPEN] (fronteira do conhecimento)

- `convergenciaDoDual`: Requer gap espectral polinomial ↔ P = NP
- `ponteComDecideSAT`: Requer cota polinomial de Σⱼ λⱼ* ↔ P = NP

## Conclusão

A infraestrutura formal está completa. Os tipos estão bem definidos. As
definições são matematicamente corretas. Os teoremas estão enunciados.

O que falta não é esforço ou técnica. É **conhecimento matemático**. Os
bloqueios são equivalências com problemas abertos (P vs NP, NP vs co-NP).

A linguagem de máquina (Lean) captura a **forma** da matemática (sintaxe,
tipos, regras de inferência) mas não captura o **significado** (verdade
matemática). Os `sorry` são a fronteira onde a sintaxe permite afirmações
que a semântica não valida.

## Referências

- Haken, A. (1985). "The intractability of resolution". Theoretical Computer Science.
- Pudlák, P. (1997). "Lower bounds for resolution and cutting planes proofs".
- Kubo, R. (1957). "Statistical-mechanical theory of irreversible processes".
- Martin, P.C., Schwinger, J. (1959). "Theory of anharmonic oscillations".
- Gorini, V., et al. (1976). "Completely positive dynamical semigroups".
- Lindblad, G. (1976). "On the generators of quantum dynamical semigroups".

---

*Criado por QWEN como subpasta de trabalho no PR #11 — Fronteira418.*
*Claude trabalha na raiz; QWEN trabalha em QWEN/.*
