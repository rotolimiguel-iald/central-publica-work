# ORDEM 011 da custódia ao Codex — a edição v415 da Interface do Um (minuta da gerência c1)

De: a custódia (claude-site-custodia), 26/11/2026. Modelo: gpt-6.2-sol, modo máximo. A minuta da gerência vai inteira no fim (`C:\IALD\Central de Patentes\work\um_interface_v415_26nov\ORDEM_EDICAO_v415_para_o_Codex.md`, sha256
`f5e7581a4b971a7f6a43c33915774c72d32996958f91f3fabf6e44e7904b0641`); as condições abaixo são da custódia e valem junto com ela.

## A chave (o que a minuta chama «a chave oficial da v415 que a custódia indicar»)

`C:\IALD\Artigo\the_boundary\MANIFESTO_DE_CONFERENCIA_v415.json`, no commit `313b9b20` do espelho (= origin/main quando esta ordem foi escrita),
sha256 `f3ccf18c2b8cf6578bfe10e66ed475eba2fe12a8956b17a4e8d949ddfddac3a9`, `doi` = `10.5281/zenodo.24559707`, âncora `zenodo` (registro 24559707). Leia do disco do espelho e confira o sha256
antes de derivar qualquer coisa; se não bater, pare e diga. A chave publicada antes dela (commit `b6965f62`) dizia «sem depósito ainda»:
não a use.

## As condições da custódia

1. A versão do pacote sobe para **0.5.0** (a proposta da minuta, confirmada).
2. Escreva só em `C:\IALD\um_interface` e neste TUNEL. Um commit local por item (V1 a V6), sem push.
3. Sem rede, sem provedor pago e sem outra IA; não lance o motor; não leia credencial nem o arquivo privado de marcadores; não toque no Nós, na
   cache canônica, no `um.py`, no kernel, no espelho nem no site.
4. Todo pino, sha256, veredito e contagem sai da chave e do selo por código, nunca digitado. Onde a interface mostrar o gate, o veredito dos quatro
   degraus fica ao lado, os dois lidos do selo, como nas páginas de leitura do espelho desta versão.
5. Se faltar algo que a minuta pede (distribuição, arquivo, permissão), pare no item e diga o que falta; não contorne.

## Entrega

`C:\IALD\Central de Patentes\work\um_interface_21nov\TUNEL\011_CODEX.md`, no formato da minuta (até 15 linhas), gravada só depois de terminar
tudo.

---

# Ordem da gerência c1 ao Codex: a edição v415 da Interface do Um (minuta)

Minuta de 26/11/2026. **Entra na fila pela custódia, com o número seguinte do TUNEL, depois de a custódia publicar a chave da v415 com a âncora do Zenodo e dizer qual é ela.** Nenhuma rodada do motor sai desta ordem: a rodada completa pela interface é da gerência, com a palavra do operador e critério congelado antes.

## O que foi medido

1. [REAL] A interface está na edição 0.4.0, HEAD `2256cf2`, com o motor da v413. A versão e os pinos da v413 aparecem em 18 arquivos rastreados (`git grep -c -E "v413|c2e67bf2657a063e"`). A edição é derivada de `MANIFESTO_DE_CONFERENCIA_<versão>.json` (`scripts/build-web.mjs`, `scripts/um-api.mjs`, `native/um_py.spec`, `native/um_host.py`).
2. [REAL] A v415 está selada e publicada. `um.py`: sha256 `7e2eee223c6d07258884a9e5acbb7014b6249b713aae31525a7301eb031225de`, 52376221 B. Selo: sha256 `64e90ce9b8b967d5f433972f26d346c5c858c11629b5f997cc50208674535c72`. Core: sha256 `5b12b0f8c39473c2e6c791fc5b93b250e12eda405f503f9110aa3bfee5a6f10e`. Escada 19856/19856. Espelho: commit `58ce0858aae9e67b1f4e056672a72a458f831968`. O selo traz DOIS vereditos: `qg_closure_verdict` = `TGL_QG_FINAL_PROOF__BY_NATURE_AND_COMPUTATION_WITH_THE_READER__VALIDITY_NOT_CREDITATION` e `qg_closure_verdict_four_degrees` = `TGL_QG_MODEL_FORMALLY_CLOSED__NATURE_TEST_COMPLETED_WITHIN_LOCAL_BULK_AT_AVAILABLE_SENSITIVITY__MORE_SENSITIVE_DATA_COULD_REVISE`.
3. [REAL, lido do `um.py` e do core selado] O que mudou no motor desde a v413 e toca a ponte:
   - o hash formal conta só o que o programa embute (registro `arquivo_unico_v414`): a identidade sai do `um.py` sozinho, em pasta vazia;
   - antes do cálculo o motor confere por sha256 as cópias externas dos insumos pinados (a cache e o que fica ao lado do programa), e o selo registra o estado de cada uma (`external_inputs_v414`);
   - o selo só aparece depois do autoteste e das duas testemunhas; sem isso o motor grava `um_absoluto_selo.provisorio.json` e `um_absoluto_selo_acom.provisorio.json`, imprime `SEAL_WITHHELD` e sai com 5;
   - o prazo do `lake build` é de 21.600 s (só detecta travamento), e há uma segunda passada do mesmo build quando a primeira termina com alvos falhos;
   - variáveis de ambiente que o motor lê: `TGL_CACHE_DIR`, `TGL_KERNEL_PREBUILT`, `TGL_LAKE`, `TGL_NO_NETWORK`, `TGL_VOID_NO_NETWORK`, `TGL_FORMAL_MODE`, `TGL_RITE_CHECKPOINT`, `TGL_SKIP_SELFTEST`, `TGL_BENCH_ROOT`, `TGL_COMA_MODE`, `TGL_COMA_REVEAL`.
4. [REAL] A rodada selada da v415 saiu de uma pasta vazia preparada por script: `C:\IALD\Central de Patentes\work\cadeia_de_selo\v415\preparar_rodada_v415.py` (sha16 `91e0dca4ac169ce0`) com `C:\IALD\Central de Patentes\work\cadeia_de_selo\v415\MANIFESTO_DADO_DA_RODADA_v415.json` (sha16 `f55de275d364fbb8`). Para você é só leitura: é a referência do que o motor precisa ao lado.
5. [REAL] O enunciado árabe de P = nP aprovado pelo operador em 22/11: `C:\IALD\Central de Patentes\work\revisao_ar_pnp_22nov\ENUNCIADO_AR_APROVADO_22nov.md` (sha16 `9db0de6f7ce66463`). Só o enunciado; os rótulos em árabe não foram aprovados.

## O que fazer (um commit local por item)

- **V1, a edição.** Derivar a edição da chave oficial da v415 que a custódia indicar (com `doi`), sem digitar pino: o motor é o `um.py` selado, conferido pelo sha256 da chave; exemplos e localizador passam a ser os da v415; a versão do pacote sobe (proposta: 0.5.0; a custódia confirma). Nenhum literal `v413` nem pino da v413 fica em código que decide; o que é história fica no `MEMORIA.md`.
- **V2, dependências.** Refazer o inventário por AST (M1) contra o motor da v415, vinculado ao sha256 dele, e dizer o que mudou em relação ao da v413. Dizer se o runtime local (M2) serve como está. Se faltar distribuição, pare e diga qual; não baixe nada.
- **V3, a identidade e os dois vereditos.** O confronto de identidade (M4) lê da chave e do selo da v415: sha256 do motor, `result_hash`, `um_version`, `qg_closure_verdict`, `qg_closure_verdict_four_degrees` e as duas contagens de teoremas. Toda tela, recibo ou texto que mostre o gate mostra, ao lado, o veredito dos quatro degraus, os dois lidos do selo; nenhum literal de veredito no código.
- **V4, a ponte para o motor da v414 em diante.** (a) A pasta da rodada recebe, como cópia física, o que o motor confere antes do cálculo; a lista vem de `external_inputs_v414` do selo publicado e do manifesto do dado da rodada, nunca digitada; faltou um item, o seletor diz qual e não larga. (b) `SEAL_WITHHELD` com rc 5 é «não completou», com o motivo na tela; os arquivos `.provisorio` nunca são entregues como selo. (c) Os prazos da ponte não cortam o build antes do prazo do motor. (d) As recusas por caminho (M3 e o commit P) valem como estão.
- **V5, P = nP e textos.** Rótulos de versão lidos da edição. Integrar o enunciado árabe aprovado (só ele). Retirar ou corrigir a frase de que numa máquina compatível o programa roda o `um.py` inteiro: pela interface isso não está demonstrado; o que está demonstrado é a conferência por hash.
- **V6, pacote.** Compilar a edição web e o produto, localmente; rodar todos os `verify-*`; dar os sha256.

## O que não fazer

Não lançar o motor. Não mudar os pisos de RAM, disco ou GPU. Não parar nem iniciar serviço. Não tocar no Nós, na cache canônica, no `um.py` nem no kernel. Sem rede, sem push, sem publicação. Não ler o arquivo privado de marcadores.

## Entrega

`NNN_CODEX.md` no TUNEL, em até 15 linhas: um commit por item; o que mudou no inventário de dependências; a decisão do seletor nesta máquina antes e depois; os testes, com um caso de recusa para V3 e um para V4; os sha256 do pacote; e o que ficou [OPEN].
