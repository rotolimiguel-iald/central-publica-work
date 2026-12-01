# Ordem da gerência c1 ao Codex: a ponte do modo completo não consegue rodar na máquina que selou a v413

Minuta de 22/11/2026. **Entra na fila pela custódia, com o número seguinte do TUNEL, depois da subida da edição web.** Nenhuma rodada inteira sai desta ordem: a rodada é da gerência, com o desenho que o operador escolher (`PREFLIGHT_E_CRITERIO.md`, nesta pasta).

## O que foi medido

1. [REAL] A sonda real (`scripts/capacity.mjs` + `capabilities.py`), nesta máquina e com o doador do kernel configurado, devolve `simplified`, motivos `python` e `gpu`.
2. [REAL] `C:\Python314\python.exe`, o interpretador do rito, tem numpy, scipy, torch e matplotlib na pasta do usuário. A ponte põe `PYTHONNOUSERSITE=1` e a sonda usa `-E -s`: os quatro somem.
3. [REAL] O seletor exige `h5py`. Ele não está instalado nesse interpretador, e o `um.py` v413 só o cita dentro de um texto, sem importar. O requisito recusa a máquina que selou.
4. [REAL, lido do código] Sem `TGL_CACHE_DIR`, a cache da rodada nasce vazia em `runs\<id>\cache`. A cache canônica tem cerca de 25 GB e o motor escreve nela (`CHAIN_OF_CUSTODY.json`, checkpoints).
5. [REAL, lido do código] O motor faz `mklink /J` para os pacotes do doador, e o Lake pode escrever através da junção. O doador `C:\t\k413c\final` já aponta, ele mesmo, para `C:\t\k404c\final`.
6. [REAL, lido do código] `completed` só confere o selo novo consigo mesmo, sem comparar com a identidade publicada.

## O que fazer (um commit por item, sem afrouxar piso)

- **M1, dependências.** Derivar por AST, do motor selado e dos trabalhadores embutidos, as dependências obrigatórias e as opcionais (há pelo menos numpy, scipy, matplotlib, mpmath, torch; confira emcee, camb, planck_lite_py). O seletor exige só as obrigatórias e mostra qual faltou. `h5py` sai, salvo prova de importação.
- **M2, interpretador.** Sonda e filho usam o mesmo ambiente. Para esta máquina, um ambiente isolado e declarado que enxergue as mesmas versões do rito, sem instalar nem atualizar pacote global e sem reabrir a pasta do usuário para o visitante.
- **M3, isolamento.** A rodada recusa cache, doador ou saída que resolvam, por caminho real, para dentro de `C:\IALD\Artigo\Haja_Luz`. O doador é cópia física, sem junção.
- **M4, identidade.** Ao fechar, comparar com o selo publicado: sha256 do um.py, `result_hash`, `um_version`, `qg_closure_verdict` e `n_theorems_clean`/`n_theorems_expected`. Divergiu: sem selo, com o campo divergente na tela. Core, selo, PDFs e manifesto levam carimbo de tempo, e a igualdade de bytes deles não é critério.
- **M5, telemetria.** Pico da árvore da rodada em RAM e disco, pico global da placa menos a linha de base e duração, gravados em JSON na pasta da rodada. Amostragem sem criar contexto CUDA.
- **M6, correção ao lado.** Em `src/pnp/INTEGRACAO.md`, «5.500 fórmulas» é erro meu de redação: o teste mede 5.497 (4.000 + 1.497).

## O que não fazer

Não lançar o motor. Não mudar os pisos de RAM, disco ou GPU. Não parar nem iniciar serviço. Não tocar no Nós, na cache canônica, no um.py ou no kernel. Sem push, sem publicação, sem rede.

## Entrega

`NNN_CODEX.md` no TUNEL, em até 15 linhas, com a decisão do seletor antes e depois nesta máquina e os testes de recusa (junção para o Nós, hash divergente, módulo ausente).
