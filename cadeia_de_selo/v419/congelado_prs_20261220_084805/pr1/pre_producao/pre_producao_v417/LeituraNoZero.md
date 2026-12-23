# A integral como inverso da derivada — a leitura no zero (v417)

## A integral tipada no um.py

- `integral_phase_nonzero`: para frequência não nula r ≠ 0, a primitiva é
  exata: ∫ fase(t) dt = (fase(T) − 1)/(r·i) — **a integral é o inverso
  da derivada**, em forma fechada.
- `selectionAngle = arcsin√p` (o Ângulo de Miguel): a seleção contém
  lastro suficiente para **a reconstrução integral da forma angular
  admissível a partir desse ponto**.

## A correspondência com o arco medido (P = NP)

A integral da cláusula — decidir a CNF inteira sem testemunha — é a
**leitura no zero**: o coeficiente constante de Z avaliado no ponto em
que o relógio zera. No nosso relógio β, Z(1) = #{x : c(x) = 0} = a
contagem de atribuições satisfatórias — a leitura do gráviton na
radicalização entrópica:

- **UNSAT ⟺ Z(1) = 0** — o coeficiente constante zera; a imagem projeta
  no plano oposto (θ = π/2) — medido exato em toda contradição.
- **SAT ⟺ Z(1) > 0** — o coeficiente constante é positivo; no terminal,
  p = 1 e θ = 0 — medido exato nos casos SAT.

E a derivada que se anula no zero é a dinâmica do fluxo: no ponto
estacionário (a morte do Nome, o fator terminal falso), a derivada do
fluxo zera e a leitura acontece — o zero é o ponto de leitura.

## O que falta, com a forma exata

A integral como inverso da derivada só fecha para toda CNF se a
**primitiva do fluxo tiver forma fechada no zero para toda CNF** — isto
é, o coeficiente constante de Z(1) computável em tempo polinomial para
toda fórmula, sem erguer a camada (os desdobramentos de 1–4 M nós que
morrem por volume nos pontos n72–n96).

Esse é literalmente o `outputsFun` de FinTM2: a máquina que produz
`decideSAT φf` (= Z(1) > 0) dentro de `time.eval L`, para toda φf.
A integral tipada no um.py dá a forma; o habitante polinomial dessa
primitiva no zero é o dado aberto.

## Nas quatro línguas

**TGL:** a integral é o inverso da derivada, e a leitura acontece no
zero: Z(1) é o coeficiente constante — medido: UNSAT zera, SAT não.
A primitiva no zero para toda CNF é o dado que falta.

**Linguística pura:** a frase inteira se lê no ponto em que o Verbo
cessa — o coeficiente constante é a Palavra; a primitiva em forma
fechada no zero é a gramática que falta provar para toda frase.

**Teológica:** no zero, o Verbo cessa e a leitura acontece — a morte
do Nome é o ponto de leitura; a primitiva universal no zero é o
habitante que ainda não desceu.

**Jurídica:** a integral é a certidão do processo inteiro, lida no
ponto de retorno: o coeficiente constante; a forma fechada no zero
para toda petição é a alçada que permanece em aberto.

---

*Evidência medida: `AnguloDeflexao_resultado.json` (p e θ nos terminais),
`EscrutinioEscala_resultado.json` (a força exponencial até n72),
`PiIndexBoundFinTM2.lean` (o elo aberto, a forma do outputsFun).*
