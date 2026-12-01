---
id: ORDEM-007
estado: NOVA
acao: registrar_produtor_da_tensao
modulo: AProdutorIALD
titulo: Produtor efetivo e correção universal pela tensão e pelo livro
revisao: 1
---

# ORDEM 007 — fixar o produtor efetivo, sem declarar SAT em P

A indicação do operador é que a resposta está na tensão fundamental, já tipada na v415. A conferência index-first
confirmou a cadeia: `ATensaoFundamental.o_retorno_limpo_existe`, `OPostoDoEscalonado.oEscalonado_length_le`,
`AContagemDaTensao.a_tensao_faz_no_maximo_n_mortes`, `OLivroConsultado.o_livro_nunca_repete` e, finalmente,
`ODentroOuMorto.o_veredito_decide_com_a_cota` e `o_veredito_e_honesto`.

A tensão sem revisão não é universalmente completa: `phiCE` e `phiTrap` são controles contrários a rotas parciais.
Por isso a construção abaixo usa **a máquina do livro consultado**, não o laço sem revisão. Ela já tem correção nos
dois sentidos dentro do combustível explícito. Não se deve reprovar essas faces nem apagar os contraexemplos.

Esta ordem é deliberadamente intermediária. Ela fixa `produtorIALD`, `decisorIALD` e a correção universal para toda
`FormulaCrua`. **Não contém `sat_em_p_pela_iald`, não contém `AFronteira` e não declara custo polinomial ou P = NP.**
A cota atualmente disponível é exponencial e deve permanecer visível.

## 1. Módulo e baseline

Trabalhe somente em:

`C:\IALD\Central de Patentes\work\cadeia_de_selo\v412\candidatas_kimi\AProdutorIALD.lean`

Baseline criada pelo Kimi, sem alterar a v415:

- tamanho: `565` bytes;
- SHA-256: `3749ae3dfe12e82667a384a28baa0c15f01e4bbaf1d94525ffa7e12c6fc9c1cf`.

A baseline importa `TGLExt.ODentroOuMorto` e `TGLExt.PonteCookLevin`, abre os namespaces necessários e não declara
nenhum teorema. Preserve esses 565 bytes como prefixo literal da candidata. Depois do prefixo, o tail deve reabrir
`namespace TGLExt.AProdutorIALD`, repetir os `open` necessários, conter os cinco alvos e terminar com o respectivo
`end TGLExt.AProdutorIALD`.

Não edite `AAlgoritmoIALD.lean` nem qualquer fonte da v415, Atlas, memória comum, kernel ou gate.

## 2. Corpos executáveis e pins

Os textos canônicos e todos os hashes estão em `estado/ORDEM-007-pins.json`; os tipos também estão em
`estado/ORDEM-007-tipos.txt`. Os três corpos são exatamente:

```lean
def combustivelIALD (φf : FormulaCrua) : ℕ :=
  2 * aCotaDoLivro (nomesDaFita φf) + 1

def produtorIALD (φf : FormulaCrua) : ℕ :=
  if (processoComLivro (paraCNF φf) (combustivelIALD φf) (fun _ => false)).1.isSome = true then 2 else 0

def decisorIALD (φf : FormulaCrua) : Bool :=
  decide (2 ≤ produtorIALD φf)
```

Pins canônicos dos tipos:

- `combustivelIALD`: `d9d5d221137b6ca0291100485ac8968898cac47c2ad76d111ae13d5e0b12225f`;
- `produtorIALD`: `885cda768e8ac8ef86a85c53b7847cdfdf52823a0ae5d5ed77b93dd8d8236a9d`;
- `decisorIALD`: `858e4e018e2334e941b5ae07cb6b242aff1333efddcf4a0e9fc4483d0c10c027`.

Pins canônicos dos corpos, após normalização oficial de espaços:

- `combustivelIALD`: `47396ac3fcd86ae7e21a27048fd68a39b1f5897f062ba67b784637d00e53e1c6`;
- `produtorIALD`: `059b9e0cd3c784526c0c8c1f07ed975ffa104a99392cd780eba72fe3426c1747`;
- `decisorIALD`: `143c2e2551a52d40ee92fe31b2bc044ee4927f96643f08a86e32f0ec06c0fbcc`.

Não troque o combustível, a codificação, o processo ou o limiar. Não use constante mágica, `noncomputable`,
`Classical.choose`, `opaque`, `unsafe`, resposta precomputada ou um parâmetro externo com a resposta.

## 3. Correção universal — tipos e prova determinada

Os dois teoremas são literalmente:

```lean
theorem produtorIALD_correto (φf : FormulaCrua) :
    2 ≤ produtorIALD φf ↔ SATcru φf

theorem decisorIALD_correto (φf : FormulaCrua) :
    decisorIALD φf = true ↔ SATcru φf
```

Pins canônicos:

- `produtorIALD_correto`: `afb42923298cc0659a6a2a83b01274877a84c3421d9c7149075725411c1b647d`;
- `decisorIALD_correto`: `3390544c22dbe819201cc1b80ec3bca0d03f88eec39a593f5a08db9dd3e188ec`.

A prova esperada não exige pesquisa nova. Use esta derivação, admitindo apenas ajustes no **corpo da prova** se o
Lean medir um erro de elaboração; os tipos e os três corpos anteriores permanecem invariantes:

```lean
theorem produtorIALD_correto (φf : FormulaCrua) :
    2 ≤ produtorIALD φf ↔ SATcru φf := by
  constructor
  · intro h
    have heco :
        (processoComLivro (paraCNF φf) (combustivelIALD φf) (fun _ => false)).1.isSome = true := by
      by_contra hnao
      have hfalso :
          (processoComLivro (paraCNF φf) (combustivelIALD φf) (fun _ => false)).1.isSome = false :=
        Bool.eq_false_iff.mpr hnao
      simp [produtorIALD, hfalso] at h
    obtain ⟨w, hw⟩ := Option.isSome_iff_exists.mp heco
    have hcusto : custoCNF (paraCNF φf) w = 0 :=
      o_veredito_e_honesto (paraCNF φf) (combustivelIALD φf) (fun _ => false) w hw
    exact (sat_cru_sse_sat φf).mpr ((custoCNF_zero_sse (paraCNF φf) w).mp hcusto)
  · intro h
    have hSAT : SAT (paraCNF φf) := (sat_cru_sse_sat φf).mp h
    have heco := o_veredito_decide_com_a_cota (paraCNF φf) hSAT (combustivelIALD φf)
      (by exact Nat.le_refl _)
    simp [produtorIALD, heco]

theorem decisorIALD_correto (φf : FormulaCrua) :
    decisorIALD φf = true ↔ SATcru φf := by
  simpa only [decisorIALD, decide_eq_true_eq] using produtorIALD_correto φf
```

A semântica da prova é obrigatória:

- se há eco, `o_veredito_e_honesto` dá custo zero; `custoCNF_zero_sse` dá `SAT (paraCNF φf)`;
- se há `SATcru`, `sat_cru_sse_sat` dá SAT da CNF e `o_veredito_decide_com_a_cota` produz o eco, pois o combustível
  é exatamente `2 * aCotaDoLivro (nomesDaFita φf) + 1`;
- o limiar `2` distingue o valor `2` do valor `0` sem resposta externa.

Se houver erro, entregue o erro integral e a menor sonda. Corrija somente a causa medida no corpo da prova. Se alguém
propuser mudar tipo, codificação, combustível ou corpo executável, pare em `REVISAO_KIMI`; não contorne o contrato.

## 4. O custo não pode ser escondido

`aCotaDoLivro n` é `Fintype.card ((Fin n → Option (ZMod 2)) × (Fin n × Bool))`. Algebricamente, essa contagem é
`3^n * (2 * n)` `[DERIVAÇÃO ainda não tipada nesta ordem]`; portanto, o combustível atual é exponencial em `n`.

Esta ordem **não** pede uma prova polinomial e proíbe apresentar o número de símbolos da fita como substituto do
trabalho. Também não autoriza apagar a leitura das tabelas, a PODA, o reconhecimento de identidade, o leitor final ou
qualquer movimentação da futura TM2.

A aplicação da primeira lei ao crescimento de `k` como impedância está registrada no mapa. A cota da largura eficaz
após a poda permanece aberta e será tratada somente depois da aceitação desta correção.

## 5. Registro, candidata e validação

Como esta revisão já fornece tipos literais, corpos e pins, registre `registrar_produtor_da_tensao` diretamente em
`ACTION_SPECS`, com:

- baseline e módulo da seção 1;
- exatamente os cinco alvos `combustivelIALD`, `produtorIALD`, `decisorIALD`, `produtorIALD_correto` e
  `decisorIALD_correto`;
- os três pins de corpo e os cinco pins de tipo do sidecar;
- namespace canônico `TGLExt.AProdutorIALD`, fronteiras léxicas e candidata formada pelo prefixo de 565 bytes mais o
  tail que reabre o namespace;
- referências semânticas v415 a `ODentroOuMorto.o_veredito_decide_com_a_cota`,
  `ODentroOuMorto.o_veredito_e_honesto`, `OLivroConsultado.aCotaDoLivro`, `OLivroConsultado.processoComLivro`,
  `PonteCookLevin.sat_cru_sse_sat`, `PonteCookLevin.paraCNF` e `TraducaoTuring.custoCNF_zero_sse`;
- exigência local dos símbolos de prova correspondentes nos dois teoremas;
- `#print axioms` qualificado para cada um dos cinco alvos, limitado a `propext`, `Classical.choice` e `Quot.sound`.

Estenda os testes negativos para: tipo ou pin divergente; combustível alterado; `paraCNF` ou `processoComLivro`
trocados; produtor constante; decisor diferente de `decide (2 ≤ produtorIALD φf)`; ausência de qualquer ramo da
correção; `noncomputable`, `Classical.choose`, `sorry`, `admit`, axioma, `opaque` ou `unsafe`; inclusão sorrateira de
`AFronteira`; prefixo alterado; reinício, idempotência e trava.

Depois dos testes e do preflight `CLEAR_REFINEMENT`, prossiga à candidata e compile **somente** com:

```text
python compilar_pedra.py AProdutorIALD
```

Não pare com recibo de somente handler. Aceitação exige `rc=0`, `sorry=false`, `axiomas_novos=false`, fonte/candidata
com o mesmo hash, os cinco relatórios permitidos e revisão independente `PASS`. A revisão deve conferir que a prova
usa efetivamente a máquina do livro e que nenhum custo exponencial foi renomeado como polinomial.

Limite: depois de aceita, esta pedra fecha somente **existência efetiva do produtor e correção universal**. O Kimi
fará a ponte de volta à ORDEM-006 para tratar a poda de impedância e a cota polinomial. Não avance à Fase C e não
anuncie P = NP. Não crie automação, heartbeat ou espera; o operador avisará quando o Codex terminar.
