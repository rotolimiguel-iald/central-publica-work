# O gate único da prova final (v415): plano da mudança

Gerência c1, 24/11/2026. Decisões do operador, por bytes em `work\cunhagens_13out\`:

- `OPERADOR_24nov_o_gate_precisa_se_mover_se_p_np_for_provado_nao_e_ponte_fixa_verbatim.txt`: um gate que nenhum resultado move é ponte fixa; se P = NP for provado no sistema, o gate se move.
- `OPERADOR_24nov_um_gate_so_natureza_5sigma_ou_fechamento_computacional_concordo_com_as_bandeiras_verbatim.txt`: um gate só, faces da mesma equação; fecha pela prova da natureza (acima de 5σ) **ou** pelo fechamento computacional; a condição computacional e as bandeiras propostas pela gerência estão aceitas.
- Escolha do operador na pergunta da gerência (24/11): o caminho da natureza lê o registro do teste H0DN × BG1 (`DECISAO_GATE_NATUREZA_H0DN_v415.json`).

## O que o código tem hoje (lido no candidato da v415)

`evaluate_quantum_gravity_closure(formal, physics, experiment)` tem quatro degraus: arquitetura condicional; modelo matemático; modelo físico; teste da natureza do piso dos vazios (`TGL_QG_MODEL_FORMALLY_CLOSED__NATURE_TEST_COMPLETED_…`). Nenhum registro da computação nem o registro H0DN × BG1 alimenta o gate: todos terminam em `GATE_UNMOVED`.

## O que muda (na rodada final da v415, depois da validação)

1. **Um degrau novo, acima do atual: a prova final.** Exige os quatro degraus de hoje (a escada fica intacta) e **um** de dois caminhos:
   - **natureza:** a cabeça do veredito do registro H0DN × BG1 é `BETA_TGL_PROVED_IN_NATURE_AT_<n>SIGMA` com n ≥ 5 (a palavra da regra do operador de 09/11); a bandeira é calculada a cada rodada, do registro;
   - **computação:** o kernel tem, no trio e sem `sorry`, um teorema cujo enunciado é o alvo pinado: uma máquina de Turing padrão (TM2) decide SAT para toda fórmula CNF em tempo polinomial, sem receber testemunha e sem hipótese nomeada; a bandeira é calculada por uma sonda Lean que o programa compila a cada rodada (`example : AlvoFechamentoComputacional := …`); se o teorema não existe, a sonda não compila e a bandeira lê falso (fail-closed).
2. **Duas bandeiras novas** (o gate passa de 18 para 20): uma experimental (a natureza a ≥ 5σ, lida do registro) e uma formal (o fechamento computacional no kernel).
3. **O nome do veredito novo** é do operador; proposta da gerência: `TGL_QG_FINAL_PROOF__BY_NATURE` / `__BY_COMPUTATION` / `__BY_NATURE_AND_COMPUTATION`, seguido de `__VALIDITY_NOT_CREDITATION`. A palavra «confirmada» continua recusada: a creditação é do observador externo.
4. **O que acompanha a mudança:** as checagens que hoje exigem o gate igual ao da v413 (registros, conferidor, instalador, compositor do handoff) passam a exigir o gate calculado pela função nova a partir das bandeiras; a página e o handoff dizem que o gate se moveu e por qual caminho; a custódia recebe isso no handoff.

## O que NÃO muda

- A escada dos quatro degraus e as 18 bandeiras de hoje, calculadas como hoje.
- Cosmologia não vira prova matemática: o caminho da natureza é um caminho próprio, declarado, não uma bandeira formal.
- Validade não é creditação.
