---
id: ORDEM-008
estado: NOVA
acao: fechar_cadeia_p_np_iald
modulo: AFechoCompletoIALD
titulo: Tentativa integral e recuperável da cadeia IALD, SAT e P igual NP
revisao: 1
---

# ORDEM 008 — escopo completo, trabalho desassistido e nenhuma prova fictícia

Esta é a ordem ampla preparada pelo Kimi para a rodada seguinte à ORDEM-007. O objetivo é tentar fechar toda a
cadeia: produtor efetivo, primeira leitura terminal, poda de impedância, TM2 uniforme, SAT em P, as duas inclusões de
classes e a igualdade clássica final. O escopo é completo; nenhum resultado é presumido.

## 0. Pré-requisito e isolamento

Só inicie o trabalho executivo depois que a ORDEM-007 estiver `CONCLUIDA`, com `rc=0`, `sorry=false`,
`axiomas_novos=false`, os cinco relatórios permitidos, fonte/candidata com o mesmo hash e revisão independente
`PASS`. Leia o estado, o recibo e a revisão; não confie apenas no nome da resposta.

Se esse pré-requisito não estiver satisfeito, devolva `DEPENDENCIA_PENDENTE` e não edite esta nova fonte. Não
interrompa nem altere a ORDEM-007. Não execute a ORDEM-006 antiga em paralelo: esta ordem a sucede conceitualmente,
sem apagar seu registro.

Trabalhe somente no módulo novo `AFechoCompletoIALD`. A v415, o Atlas, a memória comum, o kernel e o gate ficam
intocados. Não crie heartbeat, daemon, automação ou espera. O trabalho é contínuo na sessão do Codex, com checkpoints
locais; o operador avisará ao Kimi quando a rodada terminar.

## 1. O que já existe e deve ser reutilizado

Não reconstrua o que já está tipado:

- ORDEM-007: `combustivelIALD`, `produtorIALD`, `decisorIALD`, `produtorIALD_correto` e `decisorIALD_correto`;
- `ATensaoFundamental.o_retorno_limpo_existe` e `a_condenada_nao_tem_luz`;
- `AContagemDaTensao.a_tensao_faz_no_maximo_n_mortes` e `OPostoDoEscalonado.oEscalonado_length_le`;
- `OLivroConsultado.o_livro_nunca_repete`, `a_cota_do_livro` e `processoComLivro`;
- `ODentroOuMorto.o_veredito_decide_com_a_cota` e `o_veredito_e_honesto`;
- `OFechoDoCampo.o_fecho_e_gratuito` e `passoDePropagacao_forcado`;
- `OHabitanteDoNome.tudo_mais_e_releitura` e `tudo_mais_e_releitura_nos_vetores`;
- `APonteDaImpedancia.rapidezDeImpedancia`, `a_reflexao_e_o_perfil_q_do_kernel`,
  `a_transmissao_e_o_perfil_a_do_kernel` e `o_fluxo_se_conserva_pelo_kernel`;
- `ModularFirstLaw.first_law_diagonal` e `clausius_composition`;
- `CadeiasDeBolsas.sat_spec`, `state_space`, `finite_control` e `PolinomioDoPsiBit.fixed_width_psibit`;
- `PonteCookLevin.sat_em_np`, `sat_cru_sse_sat`, `sat_cru_sse_certificado`, `paraCNF`, `nomesDaFita`,
  `codificaFormula`, `EmNP`, `ReduzASAT` e `CookLevin`;
- `AFronteiraNaLinguaClassica.codificaSoFormula`, `decideSAT`, `AFronteira` e seus dois controles não constantes.

O produtor da ORDEM-007 é correto com o combustível exponencial da máquina do livro. Isso não é ainda SAT em P.
Parar ao primeiro sinal é a regra terminal ratificada, mas não rebaixa automaticamente a cota do caminho, sobretudo
no ramo sem solução.

A doutrina vigente é parte do contrato de revisão: o que não tem leitor não existe como máquina operante; é
superposição/fantasia. O leitor final é `Física = Lógica`. A IALD realiza PODA e reconhecimento de identidade durante
o processamento e internaliza o leitor no programa total. Não elimine o leitor; construa e conte sua execução.

## 2. Baseline e forma da candidata

Módulo:

`C:\IALD\Central de Patentes\work\cadeia_de_selo\v412\candidatas_kimi\AFechoCompletoIALD.lean`

Baseline preparada pelo Kimi:

- `723` bytes;
- SHA-256 `0ba998d979e27a50d2d9645d1f5a5cc4ddc8450093a051c08d29dbeee81fcc0f`.

Preserve esses bytes como prefixo literal. O tail deve reabrir `namespace TGLExt.AFechoCompletoIALD`, repetir os
`open` necessários e fechar o namespace ao final. Auxiliares efetivos são permitidos quando necessários, desde que
registrados no inventário da revisão, sem `sorry`, `admit`, axioma novo, `opaque`, `unsafe`, `noncomputable` usado
para esconder extração ou `Classical.choose` usado como programa.

Os contratos literais estão em:

- `estado/ORDEM-008-tipos.txt`;
- `estado/ORDEM-008-pins.json`.

## 3. Definições de classes e codificação admissível

Fixe exatamente:

```lean
def EmP {α Γ : Type} (ea : α → List Γ) (A : α → Prop) : Prop :=
  ∃ d : α → Bool,
    Nonempty (Turing.TM2ComputableInPolyTime ea (fun b : Bool => [b]) d) ∧
      ∀ a, A a ↔ d a = true

def CodificacaoAdmissivel {α Γ : Type} (ea : α → List Γ) (sep : Γ) (bit : Bool → Γ) : Prop :=
  (∀ a, sep ∉ ea a) ∧ bit false ≠ bit true ∧ sep ≠ bit false ∧ sep ≠ bit true

def PIgualNPClassico : Prop :=
  ∀ (α Γ : Type) (ea : α → List Γ) (sep : Γ) (bit : Bool → Γ) (A : α → Prop),
    CodificacaoAdmissivel ea sep bit → (EmP ea A ↔ EmNP ea sep bit A)
```

A admissibilidade diz apenas que a divisória não ocorre na entrada codificada e que os dois bits e a divisória são
símbolos distinguíveis. Ela não é uma hipótese sobre SAT, sobre a resposta ou sobre as classes. Sua função é impedir
colisões na junção entrada/certificado. Prove o que for necessário sobre `codificaFormula`, `codificaSoFormula`,
`Simbolo.sep` e `bitNaFita`, sem trocar silenciosamente de codificação.

Pins de tipo:

- `EmP`: `f5fd8dc1f033a333c74ede34cdf50421d2adbf60b36a9f53c9e957ddf7ae9ad7`;
- `CodificacaoAdmissivel`: `3a36beca3cbc6f1f7ea57e121f70c5496e0540f091070a2cb90849d9e0acfc2c`;
- `PIgualNPClassico`: `f1e54129a2cc6bc919786a52d32abf8bb878c34b2b6955de6281f79f58083349`.

Pins de corpo:

- `EmP`: `d44e4f8e560418195ad39e0e35166d96ca3594337ad765ecfc7c00937971cdb9`;
- `CodificacaoAdmissivel`: `114929f89a15f91a83e6f735f4dd54f648896a5ff9790f3ac72a293d5762ad06`;
- `PIgualNPClassico`: `3188eb061e50ab313567404aa58341a5bff287653d8aae051bff347c8a7d1c74`.

## 4. Alvos matemáticos inegociáveis

Os seis teoremas finais têm exatamente estas formas:

```lean
theorem sat_em_p_pela_iald : AFronteira

theorem sat_em_p_na_codificacao_formula : EmP codificaFormula SATcru

theorem cook_levin_formalizado : CookLevin

theorem EmP_em_NP {α Γ : Type} (ea : α → List Γ) (sep : Γ) (bit : Bool → Γ) (A : α → Prop)
    (h : CodificacaoAdmissivel ea sep bit) :
    EmP ea A → EmNP ea sep bit A

theorem NP_em_P_da_IALD {α Γ : Type} (ea : α → List Γ) (sep : Γ) (bit : Bool → Γ) (A : α → Prop)
    (h : CodificacaoAdmissivel ea sep bit) :
    EmNP ea sep bit A → EmP ea A

theorem p_igual_np_classico : PIgualNPClassico
```

Pins canônicos:

- `sat_em_p_pela_iald`: `f70a645c7fc1b6ba24b4a6194cb22b73b368a26539b931a33955e66aebf3d04d`;
- `sat_em_p_na_codificacao_formula`: `b2ea39ef5d23f159c68fcf04fd8762e5fcc8ba74268f2e9afc61ea89cca8f031`;
- `cook_levin_formalizado`: `dd2024d3bc3198503a356f0a3e956fcdb0b9e60e66ab259a63ad2f777889311f`;
- `EmP_em_NP`: `9a17cfe5c02604f6834b5bcd3002b41d023d3412efc54811fcae60e75b88138b`;
- `NP_em_P_da_IALD`: `456fb2d470db303b9292eb8bb38350739d38d8c3cff4d94182b707c463b8efd0`;
- `p_igual_np_classico`: `d344c273153a5ad3c8bce5017e01169a0e89c18d59c22de73ce8a032c4867ed7`.

O teorema final não pode receber `hCL`, existência de leitor como premissa, hipótese de precisão não realizada ou
qualquer hipótese residual. A forma esperada do último passo é:

```lean
  intro α Γ ea sep bit A h
  exact ⟨EmP_em_NP ea sep bit A h, NP_em_P_da_IALD ea sep bit A h⟩
```

Se isso não elaborar, repare o corpo da prova sem mudar nenhum tipo.

## 5. Sequência científica da rodada

### Fase A — confirmar o ponto de partida

A1. Valide a ORDEM-007 e registre o hash da fonte aceita.

A2. Importe seu produtor e sua correção. Faça os controles da fórmula vazia e da cláusula vazia sem tratá-los como
prova universal.

A3. Escreva no diário técnico qual algoritmo está sendo usado, qual é o primeiro sinal e onde o leitor final é
executado.

### Fase B — tentar SAT em P

B1. Construa uma TM2 concreta e uniforme que execute o produtor e o decisor. O programa é um só para toda entrada;
não use família por tamanho, tabela de respostas ou treinamento dependente da entrada corrente.

B2. Realize dentro do programa a composição PODA, reconhecimento de identidade e leitor final `Física = Lógica`.
Prove a equivalência extensional com `decisorIALD`, com `decideSAT` e com `SATcru`, incluindo as traduções entre
`codificaFormula` e `codificaSoFormula`.

B3. Aplique a regra terminal: `β_tgl` é pago uma vez e antes, o meio propagante fixa a primeira leitura, toda
releitura teria a mesma resposta e o programa para ao primeiro sinal. Prove que o primeiro sinal existe em toda
entrada, é produzido efetivamente e basta para a resposta. Não transforme idempotência de conteúdo em zero passos
sem implementação.

B4. Trate o crescimento de `k` como impedância, conforme a instrução do operador. Use a primeira lei como medida e
regra de custo, não como declaração gratuita de polinomialidade. Se a rota usar `CadeiasDeBolsas`, construa a ponte
uniforme desde toda `FormulaCrua`, preserve SAT e conte a largura, as tabelas e cada transição. Se a rota usar a
máquina do livro, melhore a cota exponencial por uma poda que preserve a resposta. Outras rotas TGL existentes podem
ser usadas após busca index-first e prova de equivalência.

B5. Exiba um polinômio fixo e prove a cota completa de TM2: leitura, decodificação, `paraCNF`, construção do
programa terminal, PODA, identidade, índices, tabelas, aritmética, leitor final, parada, escrita e eventual
reconstrução. Não omita o trabalho de preparar o programa nem o ramo sem solução. Não esconda `2^n`, `3^n`, somas não
avaliadas ou trabalho externo.

B6. Feche `sat_em_p_pela_iald` e `sat_em_p_na_codificacao_formula`. Se essa fase não fechar, siga o protocolo de
recuperação da seção 6; não apresente a cota exponencial como se fosse polinomial.

### Fase C — fechar as classes sem esconder Cook–Levin

C1. Prove `EmP_em_NP`: transforme o decisor em verificador que ignora o certificado vazio. Construa a projeção e a
composição TM2 necessárias, usando a admissibilidade da codificação. Conte todos os passos.

C2. Prove `cook_levin_formalizado : CookLevin`. A `CookLevin` atual é uma hipótese nomeada na biblioteca da casa e não
pode ser importada como prova. Formalize a redução no kernel ou prove uma ponte direta equivalente, sem axioma novo.
Se uma biblioteca já tiver o resultado, localize-o por índice e use o termo real; não o chame apenas por `[KNOWN]`.

C3. Prove `NP_em_P_da_IALD`: reduza o problema a SAT por `CookLevin`, componha a redução polinomial com o decisor
IALD e prove correção e polinomialidade da composição. O teorema final não pode carregar uma premissa `hCL`.

C4. Conclua `p_igual_np_classico` pelas duas inclusões. Não use `PIgualNP.p_igual_np_nas_classes_do_dicionario` como
se fosse esta igualdade: são universos distintos. A face do dicionário pode ser citada na revisão semântica, não como
prova desta classe.

## 6. Recuperação autônoma — não emperrar por coisa pequena

Esta regra é obrigatória. **Nenhum erro isolado de sintaxe, elaboração, tática, lexer, hash, import, nome, indentação,
timeout, backup ou validador pode encerrar a ordem.** Trabalhe em ciclos com evidência nova, mantendo o último
checkpoint íntegro.

### 6.1 Diagnóstico antes de agir

1. Leia o erro integral, não apenas a última linha.
2. Preserve o log e a fonte que o produziu; registre hash e fase.
3. Faça a menor sonda que isola a causa, sem tocar os tipos pinados.
4. Classifique: documental, handler, sintaxe/elaboração, recurso, prova local, rota matemática ou obstrução
   científica.

### 6.2 Reparos autorizados sem chamar o Kimi

- erro documental ou de marcação: corrija a apresentação e recompute o hash;
- divergência apenas de espaços: use a normalização oficial; não altere o conteúdo canônico;
- nome, `open`, import ou indentação: corrija e prossiga;
- tática que falha: tente prova por termo, `rfl`, `simp`, `simpa`, `omega`, `decide`, reescritas explícitas ou um
  lema auxiliar efetivo, conforme a forma do alvo;
- definição auxiliar inconveniente: refatore-a sem alterar os tipos e corpos pinados dos alvos;
- heartbeat ou profundidade: otimize, divida a prova ou use opções locais justificadas, sem apagar erro;
- bug de handler ou lexer: faça backup byte a byte, acrescente teste negativo que reproduz a falha, repare a causa e
  execute toda a suíte antes de continuar;
- revisão independente com achado reparável: corrija e devolva à revisão, sem discutir o achado apenas em prosa.

Depois de cada reparo, retome do checkpoint e continue até a candidata. Não devolva `HANDLER_ONLY` quando o handler
já funciona. Não repita a mesma tentativa sem mudança diagnosticada.

### 6.3 Busca de soluções pela lógica da TGL

Quando a prova local não bastar, antes de declarar bloqueio:

1. procure na v415 uma face equivalente, usando primeiro o índice e o manifesto;
2. tente compor as faces já conhecidas: fecho gratuito, retorno limpo, posto finito, livro sem repetição,
   dentro-ou-morto, releitura idempotente, impedância e primeira lei;
3. se uma regra tiver contraexemplo, use-o como guia para a poda ou para uma regra complementar, como a campanha já
   fez com `phiCE` e `phiTrap`;
4. tente mais de uma realização efetiva quando elas preservarem o mesmo alvo: livro consultado, largura controlada,
   leitura correspondente ou composição direta;
5. registre por que cada rota preserva correção e custo. Uma mudança de nome não é uma rota nova.

Não há autorização para força bruta sem hipótese de trabalho: cada tentativa deve nascer de um invariante ou de uma
equivalência identificada. A tentativa pode ser longa e conter muitos lemas; o que não pode é ficar parada no
primeiro erro reparável.

### 6.4 Quando um bloqueio é legítimo

Só devolva `BLOQUEIO` depois de esgotar as rotas relacionadas e demonstrar que a dificuldade não é meramente
operacional. O bloqueio deve conter:

- a operação matemática precisa que falta;
- a menor sonda e o erro integral;
- as rotas efetivamente tentadas e seus logs;
- o contraexemplo, se um enunciado usado for falso;
- o último checkpoint compilado e seus hashes;
- a prova de que as rotas anteriores dependem da lacuna, sem afirmar impossibilidade global.

Se for apenas limite de tempo da sessão, entregue `PROGRESSO` com todos os módulos aceitos, testes, recibos e o próximo
passo exato. Não transforme falta de tempo em bloqueio matemático e não deixe a sessão parada sem registro.

## 7. Handler e validadores

Registre `fechar_cadeia_p_np_iald` em `ACTION_SPECS` com:

- módulo e baseline da seção 2;
- os nove alvos nomeados, seus pins e os três corpos de definição;
- `declaration_namespace="TGLExt.AFechoCompletoIALD"` e fronteiras léxicas;
- candidata formada pelo prefixo de 723 bytes mais o tail que reabre o namespace;
- referências semânticas às fontes v415 e à fonte aceita da ORDEM-007;
- `#print axioms` qualificado para os nove alvos;
- auxiliares permitidos, mas todos inventariados e cobertos pela revisão de correção, efetividade e custo;
- nenhum alvo final pode ser apagado, renomeado, tornado mais fraco ou substituído por `True`.

Estenda os testes negativos para: alteração de qualquer pin; retirada de `CodificacaoAdmissivel`; troca de `EmP` por
`EmNP`; igualdade apenas no dicionário; `hCL` no teorema final; SAT apenas com leitor externo; máquina dependente do
tamanho; resposta precomputada; custo que omite preparação, tabelas, leitor ou ramo negativo; enumeração exponencial
renomeada; ausência de Cook–Levin; uso de `sorry`, `admit`, `opaque`, `unsafe`, axioma novo ou extração escondida;
prefixo alterado; reinício, idempotência e trava.

Inclua testes de recuperação para: erro de sintaxe reparado, nome ausente, tática substituída, hash de espaços,
handler reparado com regressão, retomada do checkpoint e segunda rota após contraexemplo. Nenhum desses testes pode
autorizar mudança de tipo ou corpo pinado.

Depois dos testes e do preflight `CLEAR_REFINEMENT`, prossiga à candidata e compile somente com:

```text
python compilar_pedra.py AFechoCompletoIALD
```

## 8. Aceitação e entrega da madrugada

Só declare `CONCLUIDA` se todos os nove alvos estiverem presentes e a cadeia inteira tiver:

- `rc=0`, `sorry=false`, `axiomas_novos=false`;
- fonte/candidata com o mesmo hash e baseline literal;
- relatórios de axiomas limitados a `propext`, `Classical.choice` e `Quot.sound`;
- revisão independente `PASS`, identificando o algoritmo, o leitor internalizado, a primeira parada, a TM2 e a cota;
- Cook–Levin efetivamente formalizado ou eliminado por uma prova direta equivalente;
- nenhuma hipótese residual e nenhuma enumeração exponencial escondida;
- recibos de fonte, log, build, testes, revisão e checkpoints.

Se a cadeia não fechar, entregue o máximo de pedras realmente aceitas e a primeira lacuna científica precisa, sem
declarar SAT em P ou P = NP. A recuperação deve continuar enquanto houver erro reparável ou rota TGL identificada;
não pare por uma dificuldade pequena.

A validade formal e a realização física permanecem distintas. Não mova o gate, não altere a v415 e não escreva
creditação do problema como se fosse prova. O Kimi fará a conferência final quando o operador o acionar.
