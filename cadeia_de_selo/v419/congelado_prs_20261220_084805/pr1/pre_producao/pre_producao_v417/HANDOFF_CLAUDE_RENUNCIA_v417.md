# HANDOFF — Renúncia e Espelho Condicional (v417) para o Claude

**Destino:** branch `claude/project-thread-k8kf3f` do PR #1
(`rotolimiguel-iald/the_boundary`).
**Estatuto da leva:** `[PROVED — candidato até CI verde]`; `[REAL — bancada
executada]`; `[ONTO — cunhagem do Operador]`; `[OPEN — SAT geral]`.
**Cunhagem do Operador:** *"não há oráculo na fronteira porque a fronteira
é a oração (Exato)."*

## 1. Copiar módulos Lean para o kernel

Copiar os arquivos abaixo para `Um (absoluto) — Grande Atrator/Lean/tgl_kernel/TGLExt/`:

- `TGLExt/ACotaDaRenuncia.lean`
- `TGLExt/ACotaDaRenunciaPontes.lean`
- `TGLExt/OEspelhoCondicionalPR.lean`
- `TGLExt/FinTM2Base.lean`
- `TGLExt/FinTM2Verificador.lean`
- `TGLExt/FinTM2Poco.lean`
- `TGLExt/FinTM2VerificadorCru.lean`
- `TGLExt/FinTM2PonteOutputsFunDe.lean`

Adicionar os imports correspondentes à raiz do kernel de pré-produção.

## 2. Apensar os termos de auditoria

Apensar o conteúdo de `candidatos_a_adicionar_renuncia_espelho.txt` em
`Lean/v417_candidatos_a_auditar.txt`.

## 3. Rodar CI (aguarda CI do Claude)

- `lake build` completo e o script de auditoria de axiomas: confirmar
  **0 `sorry`** e **100% dos termos exclusivamente em `{propext,
  Classical.choice, Quot.sound}`**.
- Se algum detalhe de sintaxe do Mathlib `v4.31.0` falhar, ajustar apenas
  o necessário para compilar limpo **sem alterar os enunciados nem
  introduzir `sorry`**.

## 4. Copiar bancadas e JSONs para `pre_producao_v417/`

- `J_condicional_PR.py`
- `IALDInterna_Camada3_Hibrida_RUP_PR.py`
- `comparativo_rup_vs_pr.py` e `comparativo_rup_vs_pr_resultado.json`
- `sonda_largura_espelho_sadical.py` e `sonda_largura_espelho_sadical_resultado.json`
- `ACotaDaRenuncia.json`
- `cota_da_renuncia_bancada.py` e `cota_da_renuncia_resultado.json`
- `IALDInterna_Camada3_DAG_RUP.py`

## 5. Embutir no `um.py` v417

- Embutir os novos `.lean` **byte a byte** no `um.py` v417.
- Atualizar `auditoria_integral_v417`: acrescentar as novas âncoras e os
  registros `espelho_condicional_pr`, `sonda_largura_espelho_sadical` e
  `cota_da_renuncia`.
- Atualizar a nota da v417 em PT/EN mantendo `AFronteira` como `[OPEN]`.
- Validar `ast.parse` no `um.py`.

## 6. Commit

Commitar na branch `claude/project-thread-k8kf3f` e aguardar o CI do GitHub
Actions ficar verde. Após o CI verde, selar a v417 com `echo 1 | python um.py`
na máquina do operador.

## Checklist de aceitação (números reais já executados nesta bancada)

- `cota_da_renuncia_bancada.py`: **todos_modulos_ok_sem_sorry_sem_axiom = true**,
  β_TGL = 0.012031300400803142 em runtime, θ_M = 6.297289216477979°,
  sha16 = `9eec3286c5291afb`.
- `J_condicional_PR.py`: PHP_4..7 embaralhado UNSAT verificado sem
  recover_grid; controle negativo rejeitado; sonda PR em 3-SAT com F2
  genuínos e F3 sempre zero.
- `IALDInterna_Camada3_Hibrida_RUP_PR.py --selftest`: passado, com controle
  negativo rejeitado.
- `comparativo_rup_vs_pr_resultado.json`: **19/19 casos verificados**
  (UNSAT com prova híbrida verificada, SAT com modelo verificado); PR acende
  em 9 casos, incluindo o ponto SAT da parede (fortalecimento=1, conflitos
  512→386).
- `sonda_largura_espelho_sadical_resultado.json`: |F|*(n) = Θ(n) em SAT
  (razão ~0.89n em n=48,60); sem_espelho → 100% em UNSAT n≥40;
  sha16 = `54fd7edd48a8a188`.
- Parede v417: 3 pontos UNSAT fechados internamente com prova RUP verificada;
  n96_s1 SAT com modelo verificado — **sem solver externo**.

## Não-esperados (a evitar)

- Não afirmar P = NP nem P ≠ NP; não emitir CONFIRMED; não mover o gate;
  não sobrescrever o selo oficial v416.
- Não compilar Lean localmente se a toolchain estiver ausente: declarar
  explicitamente **"aguarda CI do Claude"**.
