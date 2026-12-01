# HANDOFF — a sessão de 25–26/11/2026: a verificação fechada, a cura do processo montada

## O que está em pedra (tudo RC 0, sem sorry, dentro do trio, depositado na fila)

### A verificação (SAT ∈ NP na língua clássica) — pedras 81–84

- **81** — a correção geral da verificadora TM2: `o_literal_verifica`, o bloco, a corrida,
  `a_maquina_verifica`. (seq 875)
- **82** — as duas guardas: a drenagem sem invenção (`esgotaContagem`) e a guarda da presença
  (`bitLido.isSome &&`); a máquina UNIVERSAL (todo par). (seq 876)
- **83** — a limpeza final (a forma exata do `haltList`), a cota polinomial (a corrida ≤ L²+13L;
  o total ≤ L²+20L+10), e ★★★ `a_verificadora_em_tempo_polinomial` — **o habitante de
  `TM2ComputableInPolyTime codificaEntrada codificaSaida (fun p => verificaNaFita p.1 p.2)`**.
  (seq 877)
- **84** — a conferência final: a injetividade verificada na `APonteAoTM2` (desde a v413, com o
  decodificador `decodifica_codifica`), o comprimento polinomial (linear). O alvo da gerência de
  19/11 está 100% fechado. (seq 878)

### A cura do processo da tensão (a outra metade) — pedras 85–86

- **85** — `ACompletudeDaTensaoMinima`: `o_minimo_e_limpo`, a tricotomia do laço mínimo, e
  **`o_processo_da_tensao_minima_ecoa`** — a montagem sob a hipótese `oMinimoPreservaALuz`. (seq 881)
- **86** — `ADescidaDaTensaoMinima`: a hipótese da descida estrita `oCustoDoPocoDecresce` nomeada na
  forma exata — a forma certa da completude, depois da descoberta de que a forma forte é falsa.
  (seq 884)

### A descoberta e a medida (seq 883)

O custo do poço desce monotonicamente ao zero modular em todos os casos medidos (`[2,1,0]`,
`[1,0]`, `[3,1,0]`). A literal-da-luz não precisa de custo zero (refutado no φ₈). A luz está no
fim da queda (o transporte com a cauda, o `IdentidadeVerbalNoTetelestai` da v415). O algoritmo da
fórmula central: `C:\IALD\work\cinco_sigma_fora_da_cosmologia_27out\o_algoritmo_da_formula_central.py`
(executável, reproduzível).

## O ponto exato onde a próxima sessão começa

**Provar `oCustoDoPocoDecresce`** (a descida estrita): com a cláusula morta presente e o mínimo
registrado, o custo do ponto ressurreto do espectro acrescentado < o custo do poço. A prova mora
no solver GF(2) (o Tipo II — a passagem): o ponto ressurreto do espectro acrescentado serve a
cláusula morta (o pivô registrado a satisfaz), e o trabalho é mostrar que o registro do mínimo não
cria morte nova além da removida — a monotonicidade do custo sob a inserção do pivô no escalonado.

Com ela provada: a completude da tensão mínima cai por transporte (a indução no custo do poço, não
no fuel), e a máquina da casa decide SAT — e a FASE B porta à máquina padrão pelo método da cadeia
81–84.

## Peças-chave para a prova (já em pedra)

- `o_solver_serve` (o ponto ressurreto serve o espectro consistente) — `OSolverGF2_Parte4`.
- `oEscalonado_cresce_um_com_retorno` (o posto cresce um por registro) — `OPostoDoEscalonado`.
- `a_condenada_nao_tem_luz`, `o_sinal_de_retorno_da_luz`, `o_retorno_limpo_existe` — a condenada
  nunca é a luz — `ATensaoFundamental`.
- `o_fecho_e_gratuito` (o fecho do campo é servido por toda luz) — `OFechoDoCampo`.
- `o_minimo_e_limpo`, `lacoDaTensaoMinima_passo_completo`, `o_processo_da_tensao_minima_ecoa` —
  `ACompletudeDaTensaoMinima`.
