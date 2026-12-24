# -*- coding: utf-8 -*-
# GERADO por bancada_vinculo_12out\R3_7\gerar_R3_7.py a partir de R3_6\sincronizar_bancada.py (sha256 bf5ad5c99d05fa574a8ba51ec41926a0f3e1af6b79910ff836924d839bea0433); nao editar a mao: as diferencas estao em DIFERENCAS_R3_6_R3_7.json.
"""sincronizar_bancada.py -- o elo B(n) da cadeia de selo: vincula a Bancada Um ao um.py selado.  REVISAO R3.7 (26/11/2026).

R3.7 (26/11/2026): um conserto pedido pela gerencia c1 antes do B(n) pos-selo da v415 (B21-v413 -> B22-v415), que a R3.6 recusaria na N1l: `_check_damming.lean` (226 B, cinco linhas de #print axioms, de 31/08/2026) esta no
formal_files_sha256 do manifesto do kernel pinado pelo selo v413 (1941 arquivos) e nao no pinado pelo selo v415 (2027): um residuo solto em Nos\\tgl_kernel\\ que a v413 contava no hash formal e que, pela regra selada desde a v414
(registros_v414.arquivo_unico_v414.verdict com FORMAL_HASH_COUNTS_ONLY_THE_EMBEDDED: o hash formal conta so o que o programa embute), deixou de ser contado; nunca foi embutido no um.py nem importado por arquivo embutido (fatos
medidos em cadeia_de_selo\\v415\\RESIDUO_FORA_DO_MANIFESTO_v415.json). A R3.7 acrescenta UM contrato novo, explicito e separado: KERNEL_RECIBO_R3_7, o do RESIDUO FORA DO MANIFESTO, que exige tudo o que o KERNEL_RECIBO_R3_4
exige e mais a chave `residuo_fora_do_manifesto` = {declaracao: {path, sha256}, arquivos: {caminho: sha256 no ANTES}}; na N1l os removidos tem de ser EXATAMENTE os declarados, e cada um e conferido pelo PROPRIO esboco
(conferir_residuo_fora_do_manifesto), sem confiar na declaracao: fora de TGL/ e TGLExt/ (nem a raiz, nem TGL.lean, nem o Audit); o sha do ANTES == o declarado; nenhum .lean do manifesto novo, lido na arvore so-fontes do recibo,
o importa; o selo lido do Nos traz a regra do arquivo unico; no disco do Nos ele nao existe ou tem o sha do ANTES; e a declaracao (o sha dado, JSON estrito, esquema iald.residuo_fora_do_manifesto/v1, a do manifesto do kernel que
o selo pina e a do um.py do Nos, os mesmos caminhos, nunca embutidos na v413 nem na v415, sem importador embutido). R3_7 sem removido e recusado (o contrato certo e o R3_4). O contrato novo nao afrouxa nenhum controle: nos
contratos R3_2, R3_4 e R3_6 qualquer removido segue recusado como na R3.6, e a chave `residuo_fora_do_manifesto` num deles e recusada; a regra das pedras e todo o resto ficam como estao. O detalhe do T17 e o pino do recibo
dizem RESIDUO FORA DO MANIFESTO (R3.7): <caminhos>. A conferencia do recibo pre-selo nao muda (por identidade e por pino, nunca pelo hash do esboco): o recibo pre-selo gerado pela R3.6 segue valendo. O resto e a R3.6,
byte a byte (diferencas em R3_7\\DIFERENCAS_R3_6_R3_7.json e R3_7\\DIFF_R3_6_R3_7.patch, geradas por R3_7\\gerar_R3_7.py).

R3.6 (13/11/2026): um conserto pedido pela gerencia c1 depois que o ensaio do B(n) da v411 (RECIBO_SINCRONIZACAO_v411_20261113_023032.json) deu 12 PASSA, 1 NAO_EXECUTADO e 1 FALHA (T17_LEAN_KERNEL: «recibo do kernel: sem os campos
['nos_kernel_impressao', 'formal_files_antes']»; nada foi gravado na Bancada). A causa e' mais funda que os dois campos: a v411 e' a PRIMEIRA versao sem modulo Lean novo desde que o B(n) existe (v392 a v410 tiveram pelo
menos uma pedra), o kernel dela e' o da v410 byte a byte, e a R3.5 nao tem caminho para isso: (1) recusa `pedras` vazias; (2) exige no log do build a linha de job do lake (Built/Replayed) da raiz TGLExt, que o lake nao
imprime quando nada foi compilado; (3) exige o ANTES do kernel (formal_files_antes, nos_kernel_impressao) que o recibo gerado sem build nao trazia. A R3.6 acrescenta UM contrato novo, explicito e separado: KERNEL_RECIBO_R3_6,
o do recibo da VERSAO SEM PEDRA NOVA, que declara `versao_sem_pedra_nova: true` e so' vale com `pedras` VAZIA, sem `modulos_de_auditoria`, raiz e Audit com sha antes == depois, o job do lake so' do TGL.Audit (a raiz nao foi
compilada) e a afirmacao POSITIVA de que a impressao do manifesto do kernel que o selo pina e' a do kernel anterior (formal_files_antes == formal_files_sha256, arquivo a arquivo). O contrato novo nao afrouxa nenhum controle:
os recibos KERNEL_RECIBO_R3_2 e KERNEL_RECIBO_R3_4 seguem exatamente como na R3.5 (a chave `versao_sem_pedra_nova` num deles e' recusada), com a mesma recusa `pedras vazias`. Nenhuma outra funcao muda (a comparacao por AST
esta em R3_6/CONTROLES_R3_6.json). O resto e a R3.5, byte a byte.

R3.5 (19/10/2026): um conserto pedido pela revisao independente de 19/10 (EXAME_DELTA_E_R3_4.md, B-M), antes do B(n) da v394: o filtro dos MODULOS DE AUDITORIA da R3.4 era lista de PROIBICAO e deixava passar
`Lean.addDecl`, `Lean.modifyEnv` e `Lean.Meta.evalExpr` qualificados, `open IO.FS in` + `writeFile` e `open IO in` + `Process.output`. Agora e lista de PERMISSAO ESTRITA (auditar_fonte_de_auditoria):
comandos de topo = (so) `import` de Lean/TGLExt/TGL, `open` de Lean, #print axioms e run_cmd; no corpo do run_cmd, um vocabulario FECHADO (palavras, locais, funcoes, metodos, nomes) -- o das fontes reais
NetworkProofAuditR3/R7/R8 da v394; o que nao esta na lista e recusado, qualificado ou nao. O resto e a R3.4, byte a byte: os contratos (CADEIA_DE_SELOS_R3_4, SALTO_R3_4, KERNEL_RECIBO_R3_4, BATERIA_R3_4),
a conferencia do recibo pre_selo e o formato dos recibos nao mudam, e o recibo pre_selo da R3.4 (gerado antes da instalacao da v394) segue valendo (conferido por controle).

R3.4 (19/10/2026): tres consertos pedidos pela gerencia c1 (F0.6) depois que a cadeia da v394 mediu que a Bancada de producao ficou pinada na v392 (o elo da
v393 nunca rodou), que a bateria R2 pina o um.py v391 (T12/T13/T14) e que tres modulos de auditoria do kernel v394 nao tem declaracoes:
  S  SALTO (recuperacao de atraso): em --fase pre_selo, se a Bancada pina uma versao anterior a do Nos (N-k), o esboco EXIGE --cadeia-de-selos
     (contrato CADEIA_DE_SELOS_R3_4, pinada por --cadeia-de-selos-sha256) e a verifica POR HASH: um elo por versao, de N-k ate a do Nos, consecutivas;
     cada elo traz copias de bytes pinadas (um.py, selo, manifesto do kernel; selo pina o um.py e o manifesto; UM_VERSION confere) e cada elo, menos o
     ultimo, o registro do instalador (APLICADO_AO_CANONICO) com os backups de bytes do que foi substituido; o INICIO da cadeia e a Bancada (versao, um.py,
     selo, manifesto do kernel registrado) e o FIM e o Nos (pre_selo) ou o recibo pre-selo pinado (pos_selo). O recibo declara o salto e as versoes puladas
     (veredito REPINADA_B<n>__SALTO_<de>_<ate>__ENSAIO...); o pos_selo aceita esse recibo no lugar do JA_SINCRONIZADA e grava o salto no manifesto novo.
     Sem cadeia verificavel: recusa (BANCADA_ATRASADA_SEM_CADEIA_DE_SELOS, CADEIA_DE_SELOS_*).
  P  BATERIA POR VERSAO: a bateria declara pinos_da_versao {versao, um_py_sha256, um_py_bytes, selo_sha256} (gerada por script em cada versao a partir dos
     pinos da cadeia) e os testes que pinam o um.py trazem pina_o_um_py=true; o esboco confere os pinos contra o Nos que leu (BATERIA_COM_PINO_VELHO,
     BATERIA_SEM_PINOS_DA_VERSAO) e passa o um.py medido ao teste pelos marcadores {um_py_path} {um_py_sha256} {um_py_bytes}. Bateria sem teste marcado
     (a R2) segue aceita como antes.
  M  MODULOS DE AUDITORIA: contrato KERNEL_RECIBO_R3_4 (a R3_2 segue admitida): um modulo sem declaracoes so passa se estiver em `modulos_de_auditoria` do recibo E a
     fonte, conferida por script, tiver so comandos de auditoria (import, open, #print axioms, run_cmd); a N1k vale para todo o resto.
O resto e a R3.3, byte a byte (diff em DIFF_R3_3_R3_4.patch).

R3.3 (13/10/2026): a reauditoria final da R3.2 (AUDITORIA_F0_6_C1_a70d70d5.md, APROVA_COM_RESSALVAS) achou duas falhas BAIXAS, fechadas aqui
(F0.6, gerencia c1): R32-A -- a guarda do interpretador recusa tambem -i (sys.flags.inspect/interactive; com -i o PYTHONSTARTUP herdado executaria
depois do main() e o processo ficaria preso no REPL; na recusa por -i o processo sai por os._exit, porque SystemExit ainda entraria no REPL) e o
recibo grava sys.orig_argv; R32-B -- no caminho ROLLBACK_DIVERGE o contrato gravado sai, a sonda do servico pos_rollback roda e o recibo grava o
sha do manifesto em disco. O resto e a R3.2, byte a byte.

R3.2 (13/10/2026): a reauditoria curta da R3.1 (AUDITORIA_F0_6_C1_a721b706.md, APROVA_COM_RESSALVAS) apontou R31-1 (MEDIA) e R31-2 a
R31-6 (BAIXA); a gerencia decidiu [INPUT] fechar todos nesta rodada, cada um com controle negativo que reproduz o caso EXATO do auditor
e uma variante (R3_2/CONTROLES_NEGATIVOS_R3_2.json, prefixo R32_). Consertos:
  R31-1 o esboco EXIGE `python -I -B -X utf8`: a guarda vem na 1a linha de codigo, antes de qualquer import alem de sys (um json.py ao
        lado do esboco nao chega a ser importado); sem -I (isolated, e com ele -E -P -s), -B ou -X utf8: INTERPRETADOR_NAO_ISOLADO, rc 2,
        nada gravado; main() confere de novo (chamada em processo).
  R31-2 depois do os.replace e da ultima sonda, os bytes do manifesto no disco sao relidos e comparados com os novos ANTES de gravar o
        recibo em estado/sincronizacao, e de novo DEPOIS; se divergem: os bytes estranhos ficam em --saida (sha no recibo), o recibo em
        estado sai, rollback, e a sonda do servico depois do rollback (APLICACAO_REVERTIDA: MANIFESTO_MUDOU_APOS_A_TROCA...).
  R31-3 o manifesto do kernel do recibo pre-selo e cruzado com o pino que o SELO ANTERIOR grava, fonte externa ao recibo: --selo-anterior
        (o selo da versao anterior, da custodia; sha == o selo pinado no manifesto vigente da Bancada) e --kernel-manifesto-anterior (sha ==
        o pino desse selo); raiz, Audit e impressao formal do recibo sao RECALCULADOS desse manifesto. Nunca campo do proprio recibo.
  R31-4 o build log tem de trazer as linhas do lake de cada pedra listada, da raiz (TGLExt) e do Audit (TGL.Audit) e a linha final
        `Build completed successfully` (LOG_DE_BUILD_IMPLAUSIVEL); o log do Audit cobre os #print axioms do Audit.lean pinado por NOME de
        declaracao distinto (linhas repetidas nao contam duas vezes; todo nome impresso no Audit.lean aparece no log).
  R31-5 antes de procurar sorry, o texto e lido tambem com todo branco colapsado (quebra entre `declaration` e `uses` inclusive) e com os
        escapes JSON decodificados (\\uXXXX, \\n, \\"); sorryAx e procurado nas tres formas e nas listas de axiomas.
  R31-6 CRITERIOS (e o recibo do kernel) com chave duplicada sao recusados (object_pairs_hook); a X19 e cruzada com as pedras do recibo
        (x19 = sim <=> uma pedra LightNetStandardWedgeDataBGL.lean).
  12-ter item 3 (plano): o recibo do kernel (contrato KERNEL_RECIBO_R3_2) traz varredura_tokens {recursiva, arquivos_lean,
        arquivos_lean_em_TGLExt_O16}, e o B(n) reconta os .lean da arvore RECURSIVAMENTE (sem seguir juncao) e confere.
A R3.1 (a85be74ffd7a1dee) fica como registro em R3_1/. Segue o cabecalho da R3.1, valido no que nao foi emendado acima.

R3.1 (13/10/2026): a reauditoria curta da R3 (AUDITORIA_F0_6_C1_a61fad96.md, APROVA_COM_RESSALVAS, com a condicao: so derivar o
B(n) depois de uma R3.1) pediu A1-A3 (MEDIA) e, de preferencia, N4b, N2c, N1k/l/m, A4 (residuo) e N3a. Consertos, cada um com
controle negativo NOVO no formato REAL (R3_1/CONTROLES_NEGATIVOS_R3_1.json):
  A1  RE_LOG_SORRY pega o aviso REAL do Lean 4.31 (declaration uses `sorry`, com crases) e o de aspas simples; o contrato e o
      controle antigo (que usavam aspas simples e se confirmavam a si mesmos) foram corrigidos.
  A1b o log e NORMALIZADO antes de contar: BOM UTF-16/UTF-8 decodificado, UTF-8 estrito, CR sozinho vira quebra, sequencias ANSI e
      caracteres de formato removidos; log que nao decodifica ou que traz caractere de controle (o NUL de UTF-16 sem BOM) e recusado.
  A2  build log vazio e recusado; o log do Audit tem de ter pelo menos tantas linhas de axiomas quantos #print axioms tem o
      Audit.lean pinado (sha == formal_files_sha256 do manifesto pinado pelo selo, re-hasheado na arvore).
  A3  os ESPERADOS da secao 4 item 6 do plano vem de CRITERIOS_vNNN.json pinado pela cadeia (--criterios, --criterios-sha256;
      contrato CRITERIOS_R3_1, preenchido, com a decisao X19); o recibo do kernel traz so o MEDIDO; esperado no recibo e recusado.
  N1k cada pedra lista as suas declaracoes; cada uma tem entrada no axiom_report, linha no log do Audit e nome na fonte da pedra.
  N1l o recibo traz formal_files_antes (a impressao dele == o ANTES cruzado com o recibo pre-selo): as pedras do recibo sao
      EXATAMENTE os arquivos formais novos ou mudados do manifesto pinado pelo selo (fora a raiz e o Audit); arquivo removido, ou
      mudado fora de TGLExt/, e recusado.
  N1m a toolchain e obrigatoria como LISTA nao vazia de texto nos dois lados (manifesto pinado pelo selo e recibo), igual.
  N2c o recibo pre-selo e cruzado com o selo pinado no manifesto anterior da Bancada, e o kernel dele com o pino do selo dele.
  N4b aplicar: sonda -> compara bytes com os do passo 3 -> os.replace (a comparacao vem DEPOIS da sonda de ate 1,5 s).
  N3a rollback com o servico no ar = SERVICO_NO_AR_APOS_ROLLBACK__REINICIO_OBRIGATORIO; o recibo documenta a RAM do servico.
  A4  [residuo] os testes rodam com -E -P -s por um lancador pinado (sha no recibo); APPDATA numa pasta vazia nova por teste;
      PYTHONNOUSERSITE=1 para os netos; o site do usuario (achado pela pasta conhecida do Windows, nao pelo APPDATA herdado) entra
      so como CAMINHO (sem .pth, sem usercustomize); os .pth e customize do site do SISTEMA, que ainda executam, ficam no recibo
      com sha256. O codigo dos pacotes do site do usuario (numpy, scipy, torch) segue importavel e nao pinado: residuo declarado.
A R3 (8894b74cb1e6d5a0) fica como registro em R3/. Segue o cabecalho da R3, valido no que nao foi emendado acima.

R3 (13/10/2026) -- o cabecalho anterior:

R3 (13/10/2026): a re-auditoria da R2 (AUDITORIA_F0_6_C1_a645d974.md, achados N1-N16) APROVOU COM RESSALVAS e pediu uma R3 curta.
Consertos, cada um com controle negativo proprio (R3\\CONTROLES_NEGATIVOS_R3.json):
  N1  o T17 deixa de ser autodeclarado: o recibo do kernel (contrato KERNEL_RECIBO_R3, R3\\CONTRATO_KERNEL_RECIBO.md) e conferido
      por sha (--kernel-recibo-sha256), os logs sao LIDOS (sha, contagem de sorry/erros por script, axiomas do Audit), rc/sorry/erros
      int estritos, e os sha da raiz, do Audit e de cada pedra sao cruzados com o tgl_kernel_proof_manifest.json que o selo pina
      (formal_files_sha256, axiom_report, statuses, toolchain) e re-hasheados na arvore; o ANTES e cruzado com o recibo pre-selo;
      um_py_sha256 e campo PROIBIDO (a etapa 2 roda antes do candidato).
  N2  --recibo-pre-selo-sha256 (lido de vNNN_pins pela cadeia): obrigatorio em --producao e em aplicar fora do sandbox.
  N3  o servico e sondado de novo imediatamente antes de CADA gravacao do aplicar; se voltou, recusa (e desfaz o que for novo).
  N4  o aplicar compara o manifesto com os bytes lidos no passo 3 (anterior['_raw']): MANIFESTO_MUDOU_DESDE_A_LEITURA.
  N5  a bateria roda com o interpretador em -E -P (ambiente PYTHON* ignorado; a pasta do script fora do sys.path), ambiente sem
      PYTHON*, cwd numa pasta vazia nova, e recusa modulo-sombra (.py/.pyc/.pyd/pacote) ao lado de fonte pinada. -I/-S nao: numpy,
      scipy e torch vivem no site do USUARIO (medido 13/10), que -I/-s/-S cortam; o limite fica declarado.
  N6  [INPUT da gerencia] --evento-hash <hash16>: o hash do elo na cadeia confere; a autoria segue CONVENCAO, nao autenticacao.
  N8  [INPUT da gerencia] raizes de --saida estreitas; nunca na pasta das fontes da bateria nem na do esboco.
  N15 [INPUT da gerencia] mesma versao, mesmo um.py, selo diferente: SEAL_CHANGED_SAME_VERSION salvo --reparo-de-pino.
  N9-N14, N16: nomes reservados; recibo do aplicar sem juncao; filtro de negacao e guarda de palavra normalizados (NFKC/NFD, chaves
      e valores; chaves fechadas); hardlink do Nos; Volume{GUID}/GLOBALROOT recusados por regra; log guardado antes de gravar;
      gramatica fechada do comando (-c, -m, zip, pasta: recusados).
A R2 (8c055a45362fe733) fica como registro em R2\\. Segue o cabecalho da R2, valido no que nao foi emendado acima.

ESBOCO FUNCIONAL R2 do desenho da gerencia c1 (12/10/2026), por ordem do operador de 12/10 (verbatim em
work\\cunhagens_12out\\OPERADOR_12out_ordem_memoria_remote_rank_qg_bancada_verbatim.txt, sha256 lido por script no recibo).
A R1 (d9927a8fdc5cfc62) foi REPROVADA pela auditoria independente (AUDITORIA_VINCULO_BANCADA_C1.md, 13/10) com os achados A1-A13;
a R2 conserta um a um, cada conserto com teste negativo proprio (R2\\CONTROLES_NEGATIVOS_R2.json). A R1 fica como registro em
R2\\originais_R1\\. NAO ESTA INSTALADO. Roda em sandbox contra COPIAS da Bancada em raiz curta (T16). A instalacao na cadeia (passo
B(n)) e a primeira re-pinagem da producao (B3, depois do selo da v392) sao atos que o desenho reserva a gerencia e ao operador.

O que faz, nesta ordem, e tudo fail-closed (qualquer divergencia = recusa visivel, codigo 2; bateria reprovada = codigo 3):
  0. GUARDAS DE CAMINHO (A2, A5): a identidade de toda pasta e por os.path.samefile (st_dev+st_ino), depois de normalizar o prefixo
     \\\\?\\, o UNC local (\\\\127.0.0.1\\C$, \\\\localhost\\C$, \\\\<host>\\C$), juncao, nome 8.3 e caixa; UNC nao local e recusado.
     --saida so dentro das raizes permitidas (a pasta de trabalho da cadeia ou a raiz curta do sandbox) e nunca sob a producao,
     o Nos ou a propria --bancada.
  1. LE O SELO do Nos (um_absoluto_selo.json) e o um.py: a versao (UM_VERSION, linha UNICA na coluna 0 -- A11), o sha256 do um.py
     que o selo pina, a linha UNICA de ALPHA_FINE_CODATA_2018 (nenhuma reatribuicao, nem indentada -- A11) e beta = alpha*sqrt(e)
     EM RUNTIME (nunca literal), conferido contra o beta do core (um_absoluto.json) com tolerancia NOMEADA.
  2. VERIFICA O EVENTO c1 (A4) pela cadeia de hash do eventos.jsonl (anterior == hash do elo anterior; hash recalculado), exigindo
     tipo SINCRONIZACAO_BANCADA, quem claude-c1, e os campos nomeados por JSON (versao, bancada por identidade, um_py e selo por
     sha256, acao), sem texto que negue a gravacao, sem seq duplicado.
  3. LE O MANIFESTO VIGENTE da Bancada e o estado do contrato instalado; recusa --sandbox se o manifesto pinar o Nos real (A2);
     recusa re-pino com a mesma versao e hash diferente do um.py (SELO_PROGRAMA_DIVERGE -- A8) salvo --reparo-de-pino com evento
     que o diga; confere o recibo pre-selo por identidade (versao anterior, um.py antes pinado, mesma Bancada) e encadeia o seu
     hash no manifesto novo (A6).
  4. REGENERA O MANIFESTO (mesmos pinos de codigo e de fontes; pinos novos do um.py e do selo; geracao B(n); evento c1; contrato),
     recusando caminho com '..', absoluto ou fora da raiz em code[].path e copias[].para (A10).
  5. RE-PINA numa COPIA de ensaio e confere com o canonical.py instalado (ok, versao, sha, beta bit a bit).
  6. RODA A BATERIA pinada (A7: sha256 do BATERIA_VINCULO.json por --bateria-sha256 e sha256 canonico de cada teste; conjunto minimo
     obrigatorio em aplicar) a partir dos caminhos PINADOS em fontes[] (A3: {fonte:N}; sha256 conferido ANTES de cada teste; todo
     .py executado tem de ser fonte pinada ou copia conferida; {vinculo} e proibido). T17 le o recibo do build do kernel por hash,
     sem subprocesso (A1). Nenhum __pycache__ nasce na Bancada (A9: sys.dont_write_bytecode e PYTHONDONTWRITEBYTECODE).
  7. GRAVA O RECIBO; so em --modo aplicar, com evento verificado, servico parado e bateria passada, grava o manifesto novo na
     Bancada (backup de bytes, temporario -> conferir -> os.replace, reconferencia pelo canonical.py instalado, rollback se falhar).
Nada aqui le dado observado para veredito, nada move o gate, nada e leitura fisica. NOT_FALSIFIED nunca e creditacao.
"""
import sys


def _flags_do_interpretador():
    """R31-1: as flags do interpretador corrente (funcao, para que os controles em processo possam simular outro interpretador)."""
    return sys.flags


def _flags_que_faltam(fl=None):
    """R31-1 (R3.2): o esboco grava a producao; o interpretador tem de ser `python -I -B -X utf8`. -I liga isolated, ignore_environment
    (-E), safe_path (-P: a pasta do esboco fora do sys.path) e no_user_site (-s). Devolve a lista do que falta (vazia = admitido)."""
    fl = _flags_do_interpretador() if fl is None else fl
    falta = []
    for attr, nome in (("isolated", "-I"), ("ignore_environment", "-E (implicito em -I)"), ("safe_path", "-P (implicito em -I)"),
                       ("no_user_site", "-s (implicito em -I)"), ("dont_write_bytecode", "-B"), ("utf8_mode", "-X utf8")):
        if not getattr(fl, attr, 0):
            falta.append(nome)
    # R32-A (R3.3): -i (inspect/interactive) ligado = recusa (o PYTHONSTARTUP executaria depois do main() e o processo ficaria no REPL)
    for attr, nome in (("inspect", "sem -i (inspect ligado)"), ("interactive", "sem -i (interactive ligado)")):
        if getattr(fl, attr, 0):
            falta.append(nome)
    return falta


if __name__ == "__main__":
    # R31-1: a guarda vem ANTES de qualquer outro import (sys e embutido e nao se sombreia): um json.py, argparse.py... ao lado do
    # esboco nao chega a ser importado. A saida e montada sem o modulo json (que poderia ser o sombreado).
    _falta = _flags_que_faltam()
    if _falta:
        sys.stdout.write('{"veredito": "RECUSADA", "recusa": "INTERPRETADOR_NAO_ISOLADO: o esboco grava a producao e exige python -I -B -X utf8; '
                         'faltam: %s (R31-1); nada importado alem de sys, nada gravado", "recibo": null, "nota": "recusa anterior a qualquer import"}\n'
                         % ", ".join(_falta))
        sys.stdout.flush()
        if sys.flags.inspect or sys.flags.interactive:
            # R32-A (R3.3): com -i, SystemExit ainda entra no REPL (e roda o PYTHONSTARTUP): sai pelo os ja carregado pelo proprio interpretador
            _os_ja_carregado = sys.modules.get("os")
            if _os_ja_carregado is not None and hasattr(_os_ja_carregado, "_exit"):
                _os_ja_carregado._exit(2)
        raise SystemExit(2)
sys.dont_write_bytecode = True   # A9: nenhum .pyc nasce na Bancada alvo quando o canonical.py instalado e importado
import argparse
import datetime
import hashlib
import importlib.util
import json
import math
import os
import re
import socket
import subprocess
import time
import unicodedata
import importlib.machinery
import pkgutil
import site
from pathlib import Path
from unittest.mock import patch

if sys.flags.optimize:
    raise SystemExit("RECUSO: rodar sem -O / PYTHONOPTIMIZE (asserts sao guardas)")

REVISAO = "R3.8 candidata v419 - leitura isolada"
AQUI = Path(__file__).resolve().parent
PRODUCAO = Path("C:/IALD/Bancada_Um")
NOS_PADRAO = Path("C:/IALD/Artigo/Haja_Luz/A Ponte e o Um/N\u00f3s")
TUNEL_PADRAO = Path("C:/IALD/Central de Patentes/Chatgpt/TUNEL/DO_CHATGPT/ORDEM_019")
EVENTOS_QUADRO = Path("C:/IALD/PROGRAMA_IALD/eventos.jsonl")
WORK = Path("C:/IALD/Central de Patentes/work")
# N8 [INPUT da gerencia, 13/10]: --saida so dentro destas raizes ESTREITAS: a pasta do vinculo; work/cadeia_de_selo/<alvo>;
# work/<alvo>_bateria (alvo = a versao que esta sendo selada: --versao em pos_selo, a seguinte em pre_selo); e o sandbox C:/t/vb* (T16). Nunca a pasta das fontes da bateria nem a do proprio esboco.
RAIZ_SANDBOX = Path("C:/t")
RE_SANDBOX_DIR = re.compile(r"^vb[0-9A-Za-z_-]*$")


def versao_alvo_da_saida(versao, fase="pos_selo"):
    """N8: a pasta de trabalho da cadeia e a da versao que esta sendo SELADA: na fase pos_selo e a propria --versao; na pre_selo (os testes
    finais contra a versao ainda canonica, ex. --versao v391) e a SEGUINTE (v392): o plano grava a etapa 1 em work/v392_bateria."""
    if fase == "pre_selo":
        return "v%03d" % (int(str(versao)[1:]) + 1)
    return str(versao)


def raizes_saida(versao, fase="pos_selo"):
    alvo = versao_alvo_da_saida(versao, fase)
    return (WORK / "bancada_vinculo_12out", WORK / "cadeia_de_selo" / alvo, WORK / ("%s_bateria" % alvo))


PORTA_BANCADA = 18777
EVENTO_TIPO = "SINCRONIZACAO_BANCADA"
EVENTO_AUTOR = "claude-c1"
# a MESMA regex do canonical.py instalado (l.73-74): coluna 0, sem indentacao
RE_VERSAO = re.compile(r'^UM_VERSION\s*=\s*["\x27]([^"\x27]+)', re.M)
RE_ALPHA = re.compile(r'^ALPHA_FINE_CODATA_2018\s*=\s*([0-9.eE+-]+)', re.M)
# A11: unicidade da linha de coluna 0 (alpha e UM_VERSION) E nenhuma reatribuicao indentada (medido no um.py v391 8e7b9927: zero)
RE_ALPHA_LINHAS = re.compile(r'^ALPHA_FINE_CODATA_2018[ \t]*=(?!=)', re.M)
RE_VERSAO_LINHAS = re.compile(r'^UM_VERSION[ \t]*=(?!=)', re.M)
RE_ALPHA_INDENTADA = re.compile(r'^[ \t]+ALPHA_FINE_CODATA_2018[ \t]*=(?!=)', re.M)
RE_VERSAO_INDENTADA = re.compile(r'^[ \t]+UM_VERSION[ \t]*=(?!=)', re.M)
RE_GERACAO = re.compile(r'^B(\d+)-')
RE_SHA256 = re.compile(r'^[0-9a-f]{64}$')
# A4/N11: texto que NEGA a gravacao (o evento autoriza; nao pode conter negacao, veto ou recusa em nenhuma chave nem valor). R3: o texto
# e NORMALIZADO antes (NFKC; NFD sem marcas combinantes nem caracteres de formato; caixa dobrada; separadores, inclusive '_', viram espaco)
RE_NEGACAO = re.compile(r"\b(nao|nunca|jamais|proib\w*|vet(a|o|ar|ado|ada|ados|adas)|recus\w*|cancel\w*|suspend\w*|revog\w*|impedid\w*|bloque\w*)\b")
# N11: o conjunto FECHADO de chaves de dados de um evento SINCRONIZACAO_BANCADA (chave fora dele = recusa)
CHAVES_EVENTO = frozenset(("versao", "bancada", "acao", "um_py", "selo", "reparo", "gravacoes", "unidade", "nota"))
ESPERADOS_POS_SELO = ("PIN_CHANGED", "CANONICAL_VERSION_CHANGED", "SEAL_PROGRAM_MISMATCH")
# a guarda da regua (a mesma do um.py e do iald.py), montada em pedacos para que o token nunca exista neste arquivo
GUARDA = re.compile("(?<!NOT_)(?<!UN)" + "CONF" + "IRMED|(?<!AP)PRO" + "VED_BY|TGL_PRO" + "VED")
BETA_TOLERANCIA_REL = 1e-11   # medido em 12/10 (H_BANCADA): |beta_core - beta_runtime|/beta = 5.43e-13; a tolerancia e nomeada, nao escondida
BATERIA_MINIMA = ("T01_IDENTIDADE", "T15_SONDAS")          # A7: sem estes dois nao ha bateria em aplicar
BATERIA_MINIMA_POS_SELO = ("T17_LEAN_KERNEL",)             # A7/A1: em aplicar pos_selo o kernel selado entra pelo recibo do build
HOSTS_LOCAIS = {"localhost", "127.0.0.1", "::1", ".", socket.gethostname().lower()}
try:
    HOSTS_LOCAIS.add(socket.getfqdn().lower())
except OSError:
    pass
# N9: nomes reservados do Windows (por componente, sem extensao, com os digitos sobrescritos que o Win32 tambem reserva)
RESERVADOS = frozenset(["CON", "PRN", "AUX", "NUL", "CONIN$", "CONOUT$"] + ["COM%s" % d for d in "0123456789¹²³"]
                       + ["LPT%s" % d for d in "0123456789¹²³"])
# N1: o contrato do recibo do kernel (R3\CONTRATO_KERNEL_RECIBO.md)
KERNEL_CONTRATO = "KERNEL_RECIBO_R3_4"   # R3.4: + modulos_de_auditoria (a R3_2 segue admitida); R3.2: + varredura_tokens recursiva (12-ter item 3); R3.1: toolchain em lista, pedras com declaracoes, formal_files_antes, criterios so com o medido
KERNEL_CONTRATO_R3_2 = "KERNEL_RECIBO_R3_2"
KERNEL_CONTRATO_R3_6 = "KERNEL_RECIBO_R3_6"   # R3.6: o recibo da VERSAO SEM PEDRA NOVA (versao_sem_pedra_nova: true, pedras vazias, kernel == o anterior); so existe neste contrato
KERNEL_CONTRATO_R3_7 = "KERNEL_RECIBO_R3_7"   # R3.7: o recibo do RESIDUO FORA DO MANIFESTO (o R3_4 inteiro + residuo_fora_do_manifesto); a chave so existe neste contrato
KERNEL_CONTRATO_R3_8 = "KERNEL_RECIBO_R3_8"
KERNEL_CONTRATOS_ADMITIDOS = (KERNEL_CONTRATO_R3_2, KERNEL_CONTRATO, KERNEL_CONTRATO_R3_6, KERNEL_CONTRATO_R3_7, KERNEL_CONTRATO_R3_8)
RESIDUO_ESQUEMA = "iald.residuo_fora_do_manifesto/v1"         # R3.7: o esquema da declaracao do residuo
RESIDUO_REGRA_SELADA = "FORMAL_HASH_COUNTS_ONLY_THE_EMBEDDED"   # R3.7: o que registros_v414.arquivo_unico_v414.verdict do selo lido tem de conter
RESIDUO_NUNCA = ("TGLExt.lean", "TGL.lean", "TGL/Audit.lean")   # R3.7: as raizes e o Audit nunca sao residuo (nem nada sob TGL/ ou TGLExt/)
CRITERIOS_CONTRATO = "CRITERIOS_R3_1"     # A3: o arquivo dos ESPERADOS, pinado pela cadeia (R3_1/CRITERIOS_V392.json e o modelo)
CRITERIOS_X19 = ("sim", "nao")
AXIOMAS_TRIO = frozenset(("propext", "Classical.choice", "Quot.sound"))
KERNEL_CAMPOS_PROIBIDOS = ("um_py_sha256", "tgl_kernel_proof_manifest_sha256", "selo_sha256")   # a etapa 2 roda ANTES do candidato e do rito
KERNEL_CRITERIOS_EXIGIDOS = ("j1_declaracoes", "j1_teoremas", "j1_fora_do_trio", "audit_entradas_antigas_identicas",
                             "tokens_proibidos", "r1_ausente", "declaracoes_novas_no_trio")
# os statuses do manifesto do kernel que TEM de ser true (unconditional_type_III1_corner_proved=false e honesto por desenho; nao se exige)
KERNEL_STATUSES_EXIGIDOS = ("lake_build_ok", "sorryAx_absent", "trustCompiler_absent", "custom_TGL_axioms_absent",
                            "source_forbidden_tokens_absent", "sentinels_present", "all_unconditional_targets_verified",
                            "all_conditional_implications_verified", "formal_release_ready")
# A1 (R3.1): o aviso REAL do Lean 4.31 e ``declaration uses `sorry` `` (crases; medido nos logs do Nos); o de aspas simples tambem conta
RE_LOG_SORRY = re.compile(r"declaration\s+uses\s*[`'\u2018\u2019\"]sorry[`'\u2018\u2019\"]|\bsorryAx\b")   # R31-5: qualquer branco entre as palavras
# A1b (R3.1): normalizacao do log antes de contar
RE_ANSI = re.compile(r"\x1b\[[0-?]*[ -/]*[@-~]|\x1b\][^\x07\x1b]*(?:\x07|\x1b\\)|\x1b[@-Z\\-_]")
RE_CONTROLE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")
# A2 (R3.1): as linhas #print axioms do Audit.lean pinado; N1k: o nome que o Lean imprime no log do Audit
RE_PRINT_AXIOMS = re.compile(r"(?m)^[ \t]*#print[ \t]+axioms[ \t]+\S")
RE_LOG_DECL = re.compile(r"(?m)^'(.+?)' (?:depends on axioms:|does not depend on any axioms)")
RE_LOG_ERRO = re.compile(r"(?m)(^|:\d+:\d+:\s)error\b|^error:")
RE_LOG_AXIOMAS = re.compile(r"depends on axioms:\s*\[([^\]]*)\]")
# R31-4 (R3.2): as linhas de job do lake (Lean 4.31: "<marca> [n/m] Built <Modulo> (<t>)", ou "Replayed") e a linha final. Medido no build
# real da v390 (rodadas/tgl_kernel_build_capture.txt, custodia): os 3 arquivos formais mudados (TGLExt, TGL.Audit, TGLExt.Fundacao) sairam como Built
RE_LAKE_JOB = re.compile(r"(?m)^[^\[\n]*\[\d+/\d+\][ \t]+(?:Built|Replayed)[ \t]+([^\s(]+)")
RE_LAKE_FIM = re.compile(r"(?m)^[ \t]*Build completed successfully\b")
RE_PRINT_AXIOMS_NOME = re.compile(r"(?m)^[ \t]*#print[ \t]+axioms[ \t]+(\S+)")
# R31-5 (R3.2): escapes JSON (a saida do Lean em JSON traz a crase como \u0060); decodificados so numa COPIA do texto, para a busca
RE_ESCAPE_U = re.compile(r"\\u([0-9a-fA-F]{4})")
RE_ESCAPE_SIMPLES = re.compile(r"\\([nrtbf\"/\\])")
RE_BRANCO = re.compile(r"\s+")
# R31-6 (R3.2): a pedra da decisao X19 do operador (PLANO_V392 l.147: `LightNetStandardWedgeDataBGL.lean`, so se a X19 for "sim")
X19_PEDRA = "LightNetStandardWedgeDataBGL.lean"
# R3.4 (S): o salto -- a cadeia de selos entre a versao que a Bancada pina (N-k) e a do Nos (N-1); contrato, chaves fechadas, tamanho maximo
CADEIA_CONTRATO = "CADEIA_DE_SELOS_R3_4"
SALTO_CONTRATO = "SALTO_R3_4"
RE_VNNN = re.compile(r"^v(\d{3,4})$")
CADEIA_RAIZ_CHAVES = frozenset(("contrato", "elos", "nota", "gerada_por", "gerada_em_utc"))
CADEIA_ELO_CHAVES = frozenset(("versao", "um_py", "selo", "kernel_manifesto", "substituido_na_instalacao_por"))
CADEIA_ARQ_CHAVES = frozenset(("path", "sha256", "bytes"))
CADEIA_INSTALACAO_CHAVES = frozenset(("versao", "registro", "backup_um_py", "backup_selo"))
CADEIA_MAX_ELOS = 64
# R3.4 (P): a bateria por versao -- o bloco pinos_da_versao e o marcador pina_o_um_py dos testes
BATERIA_PINOS_CHAVES = frozenset(("versao", "um_py_sha256", "um_py_bytes", "selo_sha256", "fonte_dos_pinos"))
# R3.5 (M): a LISTA DE PERMISSAO ESTRITA do modulo de auditoria. A R3.4 recusava por LISTA DE PROIBICAO (palavras proibidas no corpo do run_cmd, com um lookbehind que excluia o ponto): passavam
# `Lean.addDecl`, `Lean.modifyEnv` e `Lean.Meta.evalExpr` qualificados, `open IO.FS in` + `writeFile` e `open IO in` + `Process.output` (achado B-M da revisao independente de 19/10/2026).
# Agora so passa o que esta EXPLICITAMENTE listado aqui: os comandos de topo (import so de Lean/TGLExt/TGL, open so de Lean, #print axioms, run_cmd) e, no corpo do run_cmd (codigo EXECUTADO na
# compilacao), um vocabulario FECHADO de palavras, locais, funcoes, metodos e nomes -- o das fontes reais NetworkProofAuditR7/R8 da v394 e o da fixture sintetica do sandbox. Fora da lista = recusa,
# qualificado ou nao, aberto por `open` ou nao. O script confere a FORMA; nao prova a inocuidade semantica do corpo (residuo declarado).
RE_AUD_IMPORT = re.compile(r"^import[ \t]+(?:Lean|(?:TGLExt|TGL)(?:\.[A-Za-z_][A-Za-z0-9_']*)+)[ \t]*$")
AUD_OPEN_PERMITIDOS = frozenset(("Lean",))
RE_AUD_OPEN = re.compile(r"^open(?:[ \t]+[A-Za-z_][A-Za-z0-9_.']*)+[ \t]*$")
RE_AUD_PRINT = re.compile(r"^#print[ \t]+axioms[ \t]+[^\W\d][\w.']*[ \t]*$")
RE_AUD_RUNCMD = re.compile(r"^run_cmd(?:[ \t]+do)?[ \t]*$")
AUD_CORPO_PALAVRAS = frozenset(("let", "mut", "for", "in", "do", "if", "then", "else", "unless", "match", "with", "fun", "some", "pure", "_"))
AUD_CORPO_LOCAIS = frozenset(("env", "count", "n", "ci", "idx", "mod", "axs", "a", "c", "i", "m"))
AUD_CORPO_GLOBAIS = frozenset(("Elab.Command.liftCoreM", "getEnv", "collectAxioms", "throwError", "IO.println", "toString", "String.intercalate", "Name.toString"))
AUD_CORPO_METODOS = frozenset(("toList", "getModuleIdxFor?", "header", "moduleNames", "constants", "toString", "map", "all", "isPrefixOf", "axiomInfo"))
AUD_CORPO_NOMES = frozenset(("propext", "Classical.choice", "Quot.sound"))
AUD_CORPO_PREFIXOS_DE_NOME = ("TGLExt", "TGL")
AUD_CORPO_PONTUACAO = ("←", ":=", "=>", "==", "||", "++", "(", ")", "[", "]", ",", "|", "+", "!")
RE_AUD_TOK_NOME = re.compile(r"`[A-Za-z_][A-Za-z0-9_']*(?:\.[A-Za-z_][A-Za-z0-9_']*)*")
RE_AUD_TOK_ID = re.compile(r"[A-Za-z_][A-Za-z0-9_']*(?:\.[A-Za-z_][A-Za-z0-9_']*)*\??")
RE_AUD_TOK_CAMPO = re.compile(r"\.[A-Za-z_][A-Za-z0-9_']*\??")
RE_AUD_TOK_NUM = re.compile(r"[0-9]+")
# N5/N16: a gramatica FECHADA do comando de um teste: {py} [-B] [-X utf8] <script .py pinado> [args]; o esboco poe -E -P na frente
OPCOES_PY_ADMITIDAS = ("-B",)
OPCOES_PY_COM_VALOR = {"-X": ("utf8",)}
FLAGS_ISOLAMENTO = ("-E", "-P", "-s")   # A4 (R3.1): -s nos filhos; o site do usuario so entra como caminho, pelo lancador
LANCADOR_NOME = "_lancador_isolado_r3_1.py"
LANCADOR_FONTE = ("# -*- coding: utf-8 -*-\n"
                  "# lancador do sincronizar_bancada.py R3.1 (A4): roda o script pinado com o site do usuario como CAMINHO\n"
                  "# (nenhum .pth, nenhum usercustomize executa); o filho ja roda com -E -P -s\n"
                  "import runpy\n"
                  "import sys\n"
                  "\n"
                  "\n"
                  "def _principal():\n"
                  "    site_usuario, script = sys.argv[1], sys.argv[2]\n"
                  "    sys.argv = [script] + sys.argv[3:]\n"
                  "    if site_usuario != '-':\n"
                  "        sys.path.append(site_usuario)\n"
                  "    runpy.run_path(script, run_name='__main__')\n"
                  "\n"
                  "\n"
                  "_principal()\n")
LANCADOR_SHA256 = hashlib.sha256(LANCADOR_FONTE.encode("utf-8")).hexdigest()
N3A_NOTA = ("N3a (R3.1): o esboco nao trava o arquivo nem a porta. Um um_bancada.py que suba no instante do os.replace le o manifesto NOVO e o "
            "guarda em RAM; se depois houver rollback, o disco volta ao ANTERIOR e a RAM nao. Por isso: (1) depois do rollback o B(n) sonda o "
            "servico e, se ele responde, recusa com SERVICO_NO_AR_APOS_ROLLBACK__REINICIO_OBRIGATORIO; (2) depois de QUALQUER rollback o servico "
            "tem de ser reiniciado com recibo de identidade (10-ter) antes de outro B(n); (3) depois da ultima sonda nada e visivel ao esboco: "
            "o 10-ter confere a identidade do servico religado.")
# N1 do servico (porta), N3: lida na hora da chamada, nunca ligada na definicao
SUFIXOS_IMPORTAVEIS = tuple(sorted(set(importlib.machinery.all_suffixes()), key=len, reverse=True))


def sha256(b):
    return hashlib.sha256(b).hexdigest()


def agora():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


class ChaveDuplicada(ValueError):
    """R31-6 (R3.2): um objeto JSON com a mesma chave duas vezes (o json.loads ficaria com a ULTIMA; um leitor humano le a primeira)."""


def _sem_duplicatas(pares):
    vistas = {}
    for k, v in pares:
        if k in vistas:
            raise ChaveDuplicada("chave duplicada %r no mesmo objeto JSON" % (k,))
        vistas[k] = v
    return vistas


def json_estrito(raw):
    """R31-6 (R3.2): json.loads que recusa chave duplicada em qualquer objeto (ChaveDuplicada, subclasse de ValueError)."""
    return json.loads(raw, object_pairs_hook=_sem_duplicatas)


def pin(p):
    b = Path(p).read_bytes()
    return dict(path=str(p), bytes=len(b), sha256=sha256(b))


class Recusa(Exception):
    """Recusa fail-closed: o codigo e a primeira palavra; o resto e o motivo."""


# ---------------------------------------------------------------- 0. identidade de caminhos (A2, A5, A10)
def caminho_canonico(p):
    """Normaliza a FORMA do caminho antes de resolver: tira o prefixo \\\\?\\ (e \\\\?\\UNC\\, \\\\.\\), traduz UNC LOCAL (\\\\host\\X$\\...)
    para X:\\..., recusa UNC nao local; depois Path.resolve() (juncao, symlink, nome 8.3, '..', caixa do disco)."""
    s = os.fspath(p)
    if s.startswith("//"):
        s = "\\\\" + s[2:]
    if s[:8].upper() in ("\\\\?\\UNC\\", "\\\\.\\UNC\\"):
        s = "\\\\" + s[8:]
    elif s.startswith("\\\\?\\") or s.startswith("\\\\.\\") or s.startswith("\\??\\"):
        s = s[4:]
        # N13: depois do prefixo de dispositivo so se admite LETRA DE DISCO; Volume{GUID}, GLOBALROOT, HarddiskVolumeN, pipe etc.
        # sao recusados por regra explicita (na R2 a recusa vinha por acidente: sobrava um relativo inexistente)
        if re.match(r"(?i)^volume\{", s):
            raise Recusa("CAMINHO_VOLUME_GUID_NAO_ADMITIDO: " + os.fspath(p))
        if not re.match(r"^[A-Za-z]:([\\/]|$)", s):
            raise Recusa("CAMINHO_DISPOSITIVO_NAO_ADMITIDO: " + os.fspath(p))
    m = re.match(r"^\\\\([^\\/]+)[\\/]([A-Za-z])\$(?:[\\/](.*))?$", s)
    if m:
        if m.group(1).lower() not in HOSTS_LOCAIS:
            raise Recusa("CAMINHO_UNC_NAO_LOCAL: " + s)
        s = m.group(2).upper() + ":\\" + (m.group(3) or "")
    if s.startswith("\\\\") or s.startswith("//"):
        raise Recusa("CAMINHO_UNC_NAO_ADMITIDO: " + s)
    return Path(s).resolve()


def mesmo_no(a, b):
    """Identidade por st_dev+st_ino (os.path.samefile) quando os dois existem; senao, o caminho canonico sem caixa."""
    a, b = caminho_canonico(a), caminho_canonico(b)
    try:
        return os.path.samefile(a, b)
    except OSError:
        return os.path.normcase(str(a)) == os.path.normcase(str(b))


def dentro_de(filho, pai):
    """filho == pai ou filho esta sob pai, por caminho canonico (a existencia do filho nao e exigida)."""
    f, p = caminho_canonico(filho), caminho_canonico(pai)
    if mesmo_no(f, p):
        return True
    fs, ps = os.path.normcase(str(f)), os.path.normcase(str(p)).rstrip("\\")
    return fs.startswith(ps + "\\")


def relativo_seguro(rel, raiz):
    """A10: um caminho relativo do manifesto ou da bateria so pode descer dentro da raiz: sem '..', sem absoluto, sem drive, e o
    destino resolvido tem de ficar sob a raiz."""
    s = str(rel)
    p = Path(s.replace("/", "\\"))
    if p.is_absolute() or p.drive or p.anchor or ".." in p.parts or s.startswith(("\\", "/")) or ":" in s:
        raise Recusa("CAMINHO_RELATIVO_INVALIDO: %r" % s)
    # N9: cada componente e conferido: nada de nome reservado (CON, AUX, PRN, NUL, COMn, LPTn, com ou sem extensao) nem de cauda
    # '.'/espaco (o Win32 corta a cauda e o nome vira apelido de outro arquivo)
    for parte in s.replace("/", "\\").split("\\"):
        if parte in ("", "."):
            continue
        if parte.endswith((".", " ")):
            raise Recusa("CAMINHO_CAUDA_INVALIDA: %r" % s)
        if parte.split(".")[0].rstrip(" ").upper() in RESERVADOS:
            raise Recusa("CAMINHO_NOME_RESERVADO: %r" % s)
        if any(ord(c) < 32 or c in '<>"|?*' for c in parte):
            raise Recusa("CAMINHO_CARACTERE_INVALIDO: %r" % s)
    dst = (Path(raiz) / p).resolve()
    if not dentro_de(dst, raiz):
        raise Recusa("CAMINHO_FORA_DA_RAIZ: %r" % s)
    return dst


def sem_juncao(rel, raiz):
    """N10: o destino relativo `rel` sob `raiz`: passa por relativo_seguro e, alem disso, nenhum componente EXISTENTE do caminho
    LEXICO (raiz canonica + partes de rel) pode ser juncao ou link -- nem para fora (relativo_seguro ja pega) nem para dentro."""
    dst = relativo_seguro(rel, raiz)
    atual = caminho_canonico(raiz)
    for parte in Path(str(rel).replace("/", "\\")).parts:
        atual = atual / parte
        if os.path.lexists(atual) and (atual.is_symlink() or atual.is_junction()):
            raise Recusa("CAMINHO_COM_JUNCAO: %s" % atual)
    return dst


def gravar_novo(*args, **kwargs):
    raise Recusa("READ_ONLY_PROFILE")


def _formas(s):
    """N11/N14: as formas de um texto que as guardas olham: o texto, o NFKC, e o NFKC decomposto sem marcas combinantes (Mn) nem
    caracteres de formato (Cf, ex.: espaco de largura zero)."""
    s = str(s)
    n = unicodedata.normalize("NFKC", s)
    d = "".join(c for c in unicodedata.normalize("NFD", n) if unicodedata.category(c) not in ("Mn", "Cf"))
    return (s, n, d)


def contem_palavra(s):
    return any(GUARDA.search(f) for f in _formas(s))


def limpar(s):
    """texto que vai a recibo/stdout: se contem a palavra guardada (em qualquer forma), sai suprimido, com o sha do original."""
    s = str(s)
    if contem_palavra(s):
        return "<TEXTO_SUPRIMIDO: palavra guardada; sha256 %s>" % sha256(s.encode("utf-8"))[:16]
    return s


def json_bytes(obj):
    # json.dumps com ensure_ascii=False ja traz CHAVES e VALORES decodificados (\uXXXX vira o caractere): a guarda ve as duas coisas
    s = json.dumps(obj, ensure_ascii=False, indent=2, allow_nan=False, default=str)
    if contem_palavra(s):
        raise Recusa("PALAVRA_PROIBIDA_NA_SAIDA")
    return (s + "\n").encode("utf-8")


def carregar_canonical(*args, **kwargs):
    raise Recusa("READ_ONLY_PROFILE")


# ---------------------------------------------------------------- 1. o selo e o um.py
def impressao_formal(ff):
    """a impressao digital do kernel (contrato KERNEL_RECIBO_R3): sha256 do JSON canonico (chaves ordenadas, sem espacos, UTF-8) do
    mapa formal_files_sha256 {caminho relativo: sha256}."""
    return sha256(json.dumps(ff, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8"))


def ler_nos(nos, versao):
    nos = caminho_canonico(nos)   # o manifesto pina caminhos ABSOLUTOS: um caminho relativo seria resolvido contra a raiz da Bancada (PIN_UNREADABLE)
    um_p, selo_p, core_p = nos / "um.py", nos / "um_absoluto_selo.json", nos / "um_absoluto.json"
    for p in (um_p, selo_p):
        if not p.is_file():
            raise Recusa("NOS_INCOMPLETO: " + str(p))
    raw = um_p.read_bytes()
    selo_raw = selo_p.read_bytes()
    try:
        selo = json.loads(selo_raw)
    except ValueError as exc:
        raise Recusa("SELO_ILEGIVEL: " + str(exc))
    if selo.get("um_version") != versao:
        raise Recusa("SELO_VERSAO_DIFERENTE: selo=%r alvo=%r" % (selo.get("um_version"), versao))
    pinado = (selo.get("sha256") or {}).get("um.py")
    if pinado != sha256(raw):
        raise Recusa("SELO_NAO_PINA_O_UM_PY_DO_DISCO: selo=%s disco=%s" % (str(pinado)[:16], sha256(raw)[:16]))
    texto = raw.decode("utf-8-sig")
    v, a = RE_VERSAO.search(texto), RE_ALPHA.search(texto)
    if v is None or a is None:
        raise Recusa("CANONICAL_DECLARATION_MISSING")
    if v.group(1) != versao:
        raise Recusa("UM_VERSION_DIFERENTE_DO_ALVO: %r" % v.group(1))
    # A11: UM_VERSION e ALPHA sao declaracoes UNICAS: uma linha na coluna 0 e nenhuma reatribuicao indentada.
    # O Python executaria a ULTIMA atribuicao; o canonical.py le a PRIMEIRA: a unica leitura segura e quando so ha uma.
    # Medido no um.py v391 (8e7b9927ceae64b8): 1 linha de cada na coluna 0, 0 indentadas -- a regra nao custa nada ao canonico.
    n_alpha = len(RE_ALPHA_LINHAS.findall(texto))
    if n_alpha != 1:
        raise Recusa("ALPHA_LINHA_NAO_UNICA: %d linhas nao indentadas" % n_alpha)
    n_alpha_ind = len(RE_ALPHA_INDENTADA.findall(texto))
    if n_alpha_ind:
        raise Recusa("ALPHA_REATRIBUIDA_INDENTADA: %d atribuicoes indentadas (o Python executaria a ultima; o contrato le a unica)" % n_alpha_ind)
    n_versao = len(RE_VERSAO_LINHAS.findall(texto))
    if n_versao != 1:
        raise Recusa("UM_VERSION_LINHA_NAO_UNICA: %d linhas nao indentadas" % n_versao)
    n_versao_ind = len(RE_VERSAO_INDENTADA.findall(texto))
    if n_versao_ind:
        raise Recusa("UM_VERSION_REATRIBUIDA_INDENTADA: %d atribuicoes indentadas" % n_versao_ind)
    alpha = float(a.group(1))
    if not (math.isfinite(alpha) and 0 < alpha < 1):
        raise Recusa("ALPHA_OUTSIDE_CONTRACT")
    linha_alpha = texto[:a.start()].count("\n") + 1
    beta = alpha * math.sqrt(math.e)          # EM RUNTIME, nunca literal
    if not core_p.is_file():
        raise Recusa("CORE_AUSENTE: " + str(core_p))
    core_raw = core_p.read_bytes()
    pin_core = (selo.get("sha256") or {}).get("um_absoluto.json")
    if pin_core is not None and pin_core != sha256(core_raw):
        raise Recusa("SELO_NAO_PINA_O_CORE_DO_DISCO")
    core = json.loads(core_raw).get("core") or {}
    beta_core = core.get("beta")
    if not isinstance(beta_core, (int, float)) or isinstance(beta_core, bool):
        raise Recusa("CORE_SEM_BETA")
    rel = abs(beta - float(beta_core)) / beta
    if rel > BETA_TOLERANCIA_REL:
        raise Recusa("BETA_CORE_DIVERGE_DO_RUNTIME: rel=%.3e" % rel)
    core_info = dict(path=str(core_p), bytes=len(core_raw), sha256=sha256(core_raw), beta_core=repr(float(beta_core)),
                     beta_rel_diff=rel, tolerancia_rel=BETA_TOLERANCIA_REL, qg_closure_verdict=core.get("qg_closure_verdict"))
    # N1: o manifesto do kernel que o selo pina (tgl_kernel_proof_manifest.json), lido e conferido por sha; o recibo do B(n) guarda o
    # sha da raiz e do Audit e a impressao formal (sha256 do JSON canonico de formal_files_sha256): e o ANTES que o recibo do kernel
    # da versao seguinte tem de citar (cruzado com o recibo pre-selo)
    kernel_info, kernel_man = None, None
    pin_k = (selo.get("sha256") or {}).get("tgl_kernel_proof_manifest.json")
    if pin_k is not None:
        km_p = nos / "tgl_kernel_proof_manifest.json"
        if not km_p.is_file():
            raise Recusa("NOS_INCOMPLETO: " + str(km_p))
        km_raw = km_p.read_bytes()
        if sha256(km_raw) != pin_k:
            raise Recusa("SELO_NAO_PINA_O_MANIFESTO_DO_KERNEL_DO_DISCO: selo=%s disco=%s" % (str(pin_k)[:16], sha256(km_raw)[:16]))
        try:
            kernel_man = json.loads(km_raw)
        except ValueError as exc:
            raise Recusa("MANIFESTO_DO_KERNEL_ILEGIVEL: " + str(exc))
        ff = kernel_man.get("formal_files_sha256") if isinstance(kernel_man, dict) else None
        if not isinstance(ff, dict):
            raise Recusa("MANIFESTO_DO_KERNEL_SEM_FORMAL_FILES")
        kernel_info = dict(manifest=str(km_p), sha256=sha256(km_raw), bytes=len(km_raw), raiz_sha256=ff.get("TGLExt.lean"),
                           audit_sha256=ff.get("TGL/Audit.lean"), n_formal_files=len(ff), impressao_formal=impressao_formal(ff),
                           lean_version=kernel_man.get("lean_version"), lake_version=kernel_man.get("lake_version"))   # N1m: como veio (lista)
    return dict(dir=str(nos), um_py=dict(path=str(um_p), bytes=len(raw), sha256=sha256(raw)), kernel=kernel_info, _kernel_man=kernel_man,
                selo=dict(path=str(selo_p), bytes=len(selo_raw), sha256=sha256(selo_raw), um_version=selo.get("um_version"),
                          qg_closure_verdict=selo.get("qg_closure_verdict"),
                          tgl_kernel_proof_manifest_sha256=(selo.get("sha256") or {}).get("tgl_kernel_proof_manifest.json")),
                core=core_info, UM_VERSION=v.group(1),
                alpha=dict(valor=alpha, linha=linha_alpha, n_linhas_nao_indentadas=n_alpha, n_reatribuicoes_indentadas=n_alpha_ind),
                um_version_linhas=dict(nao_indentadas=n_versao, indentadas=n_versao_ind),
                beta_runtime=repr(beta), _beta=beta, _raw=raw, _selo_raw=selo_raw)


# ---------------------------------------------------------------- 2. o evento c1 (A4)
def _hash_evento(e):
    return hashlib.sha256(json.dumps({k: v for k, v in e.items() if k != "hash"}, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()


def _textos(o):
    """N11: CHAVES e valores (a R2 so olhava valores: «nao_gravar»/«PROIBIDO» numa chave passavam)."""
    if isinstance(o, str):
        yield o
    elif isinstance(o, dict):
        for k, v in o.items():
            yield str(k)
            yield from _textos(v)
    elif isinstance(o, list):
        for v in o:
            yield from _textos(v)


def _norm_negacao(t):
    """N11: NFKC -> NFD sem marcas combinantes (Mn) nem formato (Cf) -> caixa dobrada -> tudo que nao e letra/digito vira espaco
    ('_' inclusive, para que «nao_gravar» exponha «nao»)."""
    d = _formas(t)[2].casefold()
    return re.sub(r"[^0-9a-z]+", " ", d)


def negacao_em(o):
    for t in _textos(o):
        m = RE_NEGACAO.search(_norm_negacao(t))
        if m:
            return m.group(0)
    return None


def verificar_evento(evento, versao, bancada, sandbox, nos_info, reparo=False, eventos_path=None, evento_hash=None):
    """A4: o evento que autoriza a gravacao e lido do livro de eventos pela CADEIA DE HASH (a mesma regra de iald.py verificar():
    anterior == hash do elo anterior e hash == sha256 do proprio elo sem o campo hash), do primeiro elo ate o evento citado; os
    campos sao conferidos por JSON, nao por substring; texto que negue a gravacao e recusado.
    R3 (N6, [INPUT da gerencia]): o hash do elo (>= 16 hex, --evento-hash) tem de conferir com o elo achado na cadeia; as chaves de
    dados sao um conjunto FECHADO; a negacao e procurada em chaves e valores normalizados (N11). A autoria (quem == claude-c1) e
    CONVENCAO do quadro, nao autenticacao: iald.py anotar aceita --quem livre; a cadeia prova integridade e ordem, nao quem escreveu."""
    if evento is None or not str(evento).strip():
        raise Recusa("EVENTO_C1_AUSENTE: nenhuma gravacao na Bancada sem evento c1 nomeado")
    ev = str(evento).strip()
    eventos_path = Path(eventos_path) if eventos_path else EVENTOS_QUADRO
    if ev.startswith("SANDBOX:"):
        if not sandbox:
            raise Recusa("EVENTO_SANDBOX_FORA_DO_SANDBOX")
        return dict(evento=ev, verificado=False, nota="sandbox: evento literal, nao conferido no quadro")
    if not ev.isdigit():
        raise Recusa("EVENTO_C1_INVALIDO: %r (seq numerico de eventos.jsonl ou, so em --sandbox, SANDBOX:<texto>)" % ev)
    if not eventos_path.is_file():
        raise Recusa("EVENTOS_JSONL_AUSENTE: " + str(eventos_path))
    seq = int(ev)
    ant, achado, n, seqs = "0" * 64, None, 0, set()
    for linha in eventos_path.read_text(encoding="utf-8").splitlines():
        if not linha.strip():
            continue
        try:
            e = json.loads(linha)
        except ValueError as exc:
            raise Recusa("EVENTOS_JSONL_ILEGIVEL: linha %d: %s" % (n + 1, exc))
        n += 1
        if e.get("anterior") != ant or e.get("hash") != _hash_evento(e):
            raise Recusa("EVENTOS_CADEIA_QUEBRADA: no evento seq %r (elo %d)" % (e.get("seq"), n))
        ant = e["hash"]
        if e.get("seq") in seqs:
            raise Recusa("EVENTO_SEQ_DUPLICADO: %r" % e.get("seq"))
        seqs.add(e.get("seq"))
        if e.get("seq") == seq:
            achado = e
    if achado is None:
        raise Recusa("EVENTO_NAO_ENCONTRADO: seq %d (cadeia integra ate o elo %d)" % (seq, n))
    e = achado
    if e.get("quem") != EVENTO_AUTOR:
        raise Recusa("EVENTO_NAO_E_DA_C1: seq %d por %r" % (seq, e.get("quem")))
    if e.get("tipo") != EVENTO_TIPO:
        raise Recusa("EVENTO_TIPO_INVALIDO: seq %d tipo %r (exigido %s)" % (seq, e.get("tipo"), EVENTO_TIPO))
    d = e.get("dados")
    if not isinstance(d, dict):
        raise Recusa("EVENTO_SEM_DADOS_JSON: seq %d" % seq)
    neg = negacao_em(d)
    if neg:
        raise Recusa("EVENTO_COM_NEGACAO: seq %d contem %r (forma normalizada) -- um evento que nega nao autoriza" % (seq, neg))
    fora = sorted(str(k) for k in d if k not in CHAVES_EVENTO)
    if fora:
        raise Recusa("EVENTO_CHAVE_NAO_ADMITIDA: seq %d chaves %s fora do conjunto fechado %s" % (seq, fora, sorted(CHAVES_EVENTO)))
    if d.get("versao") != versao:
        raise Recusa("EVENTO_NAO_NOMEIA_A_VERSAO: seq %d versao=%r alvo=%r" % (seq, d.get("versao"), versao))
    if d.get("acao") != "sincronizacao":
        raise Recusa("EVENTO_NAO_NOMEIA_A_SINCRONIZACAO: seq %d acao=%r" % (seq, d.get("acao")))
    if not isinstance(d.get("bancada"), str) or not mesmo_no(d["bancada"], bancada):
        raise Recusa("EVENTO_NAO_NOMEIA_ESTA_BANCADA: seq %d bancada=%r alvo=%s" % (seq, d.get("bancada"), bancada))
    for campo, chave in (("um_py", "um_py"), ("selo", "selo")):
        val = d.get(campo)
        esperado = nos_info[chave]["sha256"]
        if not isinstance(val, str) or len(val) < 16 or not esperado.startswith(val.lower()):
            raise Recusa("EVENTO_NAO_NOMEIA_O_PROGRAMA: seq %d %s=%r nao e prefixo (>=16 hex) de %s" % (seq, campo, val, esperado[:16]))
    if reparo and d.get("reparo") is not True:
        raise Recusa("EVENTO_NAO_AUTORIZA_REPARO: seq %d sem dados.reparo=true" % seq)
    if "reparo" in d and not isinstance(d.get("reparo"), bool):
        raise Recusa("EVENTO_REPARO_NAO_BOOLEANO: seq %d" % seq)
    # N6: o hash do elo, passado pela cadeia (lido do retorno de iald.py anotar), tem de ser o do elo achado
    if evento_hash is None or not str(evento_hash).strip():
        raise Recusa("EVENTO_HASH_AUSENTE: seq %d -- a cadeia passa --evento-hash <hash16> do elo que ela anotou" % seq)
    eh = str(evento_hash).strip().lower()
    if not re.match(r"^[0-9a-f]{16,64}$", eh):
        raise Recusa("EVENTO_HASH_INVALIDO: %r (16 a 64 hex)" % evento_hash)
    if not str(e.get("hash") or "").startswith(eh):
        raise Recusa("EVENTO_HASH_DIVERGE: seq %d hash %s != esperado %s" % (seq, str(e.get("hash"))[:16], eh[:16]))
    return dict(evento=seq, verificado=True, hash_conferido=eh, autoria="convencao (quem=claude-c1), nao autenticacao", quando=e.get("quando"), tipo=e.get("tipo"), hash=e.get("hash"), anterior=e.get("anterior"),
                cadeia_conferida_ate=n, fonte=str(eventos_path), fonte_e_o_quadro=mesmo_no(eventos_path, EVENTOS_QUADRO) if EVENTOS_QUADRO.exists() else False,
                dados=dict(versao=d.get("versao"), bancada=d.get("bancada"), um_py=d.get("um_py"), selo=d.get("selo"), reparo=d.get("reparo"),
                           gravacoes=d.get("gravacoes"), unidade=d.get("unidade")))


# ---------------------------------------------------------------- 3. o manifesto vigente e o estado do contrato
def estado_anterior(bancada, canonical_mod):
    bancada = Path(bancada)
    man_p = bancada / "canonical_contracts.json"
    if not man_p.is_file():
        raise Recusa("MANIFESTO_AUSENTE: " + str(man_p))
    raw = man_p.read_bytes()
    man = json.loads(raw)
    if man.get("schema") != 1:
        raise Recusa("CANONICAL_SCHEMA_UNSUPPORTED")
    estado, recibo = "OK", None
    try:
        reg = canonical_mod.CanonicalRegistry(bancada)
        recibo = reg.check("pre_sincronizacao")
    except canonical_mod.CanonicalError as exc:
        estado = str(exc).split(":")[0]
    return dict(path=str(man_p), bytes=len(raw), sha256=sha256(raw), deployment_id=man.get("deployment_id"),
                version=(man.get("canonical") or {}).get("version"),
                um_py_pinado=((man.get("canonical") or {}).get("script") or {}).get("sha256"),
                script_path_pinado=((man.get("canonical") or {}).get("script") or {}).get("path"),
                seal_path_pinado=((man.get("canonical") or {}).get("seal") or {}).get("path"),
                seal_sha_pinado=((man.get("canonical") or {}).get("seal") or {}).get("sha256"),
                n_code=len(man.get("code") or []), n_sources=len(man.get("sources") or []),
                estado_do_contrato_instalado=estado,
                recibo=({k: recibo[k] for k in ("ok", "canonical_version", "um_py_sha256", "beta_tgl", "deployment_id")} if recibo else None),
                _man=man, _raw=raw)


def sonda_pos_selo_em_ram(bancada, canonical_mod, anterior, nos_info):
    """Quando o Nos alvo NAO mora no caminho pinado (so em --sandbox): prova em RAM que, se os bytes do caminho pinado fossem os do
    Nos alvo (o que o selo faz em producao), o canonical.py INSTALADO recusaria. Nada e escrito."""
    script_p = Path(anterior["script_path_pinado"]).resolve()
    seal_p = Path(anterior["seal_path_pinado"]).resolve()
    orig = Path.read_bytes

    def leitor(path):
        p = Path(path).resolve()
        if p == script_p:
            return nos_info["_raw"]
        if p == seal_p:
            return nos_info["_selo_raw"]
        return orig(path)
    with patch.object(Path, "read_bytes", leitor):
        try:
            canonical_mod.CanonicalRegistry(Path(bancada))
            return dict(recusou=False, codigo="ACEITO (inesperado)")
        except canonical_mod.CanonicalError as exc:
            return dict(recusou=True, codigo=str(exc).split(":")[0])


def kernel_do_selo_anterior(selo_anterior, kernel_manifesto_anterior, ref_selo, ref_versao):
    """R31-3 (R3.2): o pino do manifesto do kernel que o SELO ANTERIOR grava, lido de fonte EXTERNA ao recibo pre-selo:
      --selo-anterior: o selo da versao anterior (copia de custodia; o do Nos ja e o novo depois do selo), cujo sha256 tem de ser o selo
        pinado no manifesto vigente da Bancada (canonical.seal.sha256; na re-execucao, sincronizacao.anterior.seal_sha_pinado);
      --kernel-manifesto-anterior: o manifesto do kernel dessa versao, cujo sha256 tem de ser o que esse selo pina
        (sha256["tgl_kernel_proof_manifest.json"]); dele se RECALCULAM a raiz, o Audit e a impressao formal.
    Devolve dict(pin, raiz_sha256, audit_sha256, impressao_formal, ...). Nenhum campo do proprio recibo entra aqui."""
    if not selo_anterior or not kernel_manifesto_anterior:
        raise Recusa("SELO_ANTERIOR_AUSENTE: o recibo pre-selo exige --selo-anterior (o selo da versao anterior, da custodia) e --kernel-manifesto-anterior "
                     "(o manifesto do kernel que esse selo pina): o ANTES do T17 nao se cruza com campo do proprio recibo (R31-3)")
    sp, kp = Path(selo_anterior), Path(kernel_manifesto_anterior)
    if not sp.is_file():
        raise Recusa("SELO_ANTERIOR_AUSENTE: " + str(sp))
    if not kp.is_file():
        raise Recusa("SELO_ANTERIOR_AUSENTE: manifesto do kernel anterior inexistente: " + str(kp))
    sraw = sp.read_bytes()
    if not ref_selo or sha256(sraw) != str(ref_selo).lower():
        raise Recusa("SELO_ANTERIOR_NAO_E_O_PINADO: --selo-anterior %s != o selo pinado no manifesto vigente da Bancada %s (R31-3)" % (sha256(sraw)[:16], str(ref_selo)[:16]))
    try:
        selo = json_estrito(sraw)
    except ValueError as exc:
        raise Recusa("SELO_ANTERIOR_ILEGIVEL: %s" % exc)
    if not isinstance(selo, dict) or selo.get("um_version") != ref_versao:
        raise Recusa("SELO_ANTERIOR_NAO_E_O_PINADO: um_version=%r, versao anterior da Bancada %r (R31-3)" % (selo.get("um_version") if isinstance(selo, dict) else None, ref_versao))
    pin_k = str((selo.get("sha256") or {}).get("tgl_kernel_proof_manifest.json") or "").lower()
    if not _hex64(pin_k):
        raise Recusa("SELO_ANTERIOR_SEM_PINO_DO_KERNEL: o selo anterior nao pina tgl_kernel_proof_manifest.json (R31-3)")
    kraw = kp.read_bytes()
    if sha256(kraw) != pin_k:
        raise Recusa("KERNEL_MANIFESTO_ANTERIOR_NAO_E_O_DO_SELO: --kernel-manifesto-anterior %s != o pino do selo anterior %s (R31-3)" % (sha256(kraw)[:16], pin_k[:16]))
    try:
        kman = json_estrito(kraw)
    except ValueError as exc:
        raise Recusa("KERNEL_MANIFESTO_ANTERIOR_ILEGIVEL: %s" % exc)
    ff = kman.get("formal_files_sha256") if isinstance(kman, dict) else None
    if not isinstance(ff, dict) or not _hex64(ff.get("TGLExt.lean")) or not _hex64(ff.get("TGL/Audit.lean")):
        raise Recusa("KERNEL_MANIFESTO_ANTERIOR_SEM_FORMAL_FILES (R31-3)")
    return dict(selo_anterior=dict(path=str(sp), sha256=sha256(sraw), um_version=selo.get("um_version")),
                kernel_manifesto_anterior=dict(path=str(kp), sha256=pin_k), pin=pin_k, raiz_sha256=ff["TGLExt.lean"].lower(),
                audit_sha256=ff["TGL/Audit.lean"].lower(), impressao_formal=impressao_formal(ff))


# ---------------------------------------------------------------- 3b. R3.4 (S): o salto -- a cadeia de selos entre a versao que a Bancada pina e a do Nos
def versao_numero(v):
    """vNNN -> NNN (inteiro); qualquer outra forma e recusa."""
    m = RE_VNNN.match(str(v))
    if not m:
        raise Recusa("VERSAO_INVALIDA: %r (vNNN)" % (v,))
    return int(m.group(1))


def versao_seguinte(v):
    """a versao que se sela depois de `v`, com a mesma largura de digitos (v393 -> v394)."""
    m = RE_VNNN.match(str(v))
    if not m:
        raise Recusa("VERSAO_INVALIDA: %r (vNNN)" % (v,))
    return "v%0*d" % (len(m.group(1)), int(m.group(1)) + 1)


def _arquivo_da_cadeia(d, rotulo):
    """um arquivo pinado da cadeia {path absoluto, sha256, bytes}: lido de verdade e conferido por tamanho e sha256; nunca juncao/link. Devolve (dict, bytes)."""
    if not isinstance(d, dict) or set(d) != CADEIA_ARQ_CHAVES:
        raise Recusa("CADEIA_DE_SELOS_ARQUIVO_INVALIDO: %s exige exatamente {path, sha256, bytes}: %r" % (rotulo, d))
    p, h, n = d["path"], d["sha256"], d["bytes"]
    if not isinstance(p, str) or not p or not isinstance(h, str) or not _hex64(h) or h != h.lower() or type(n) is not int or n < 0:
        raise Recusa("CADEIA_DE_SELOS_ARQUIVO_INVALIDO: %s: path texto, sha256 minusculo de 64 hex e bytes int >= 0" % rotulo)
    if not Path(p).is_absolute():
        raise Recusa("CADEIA_DE_SELOS_CAMINHO_NAO_ABSOLUTO: %s: %s" % (rotulo, p))
    pc = caminho_canonico(p)
    if not pc.is_file() or Path(p).is_symlink():
        raise Recusa("CADEIA_DE_SELOS_COPIA_AUSENTE: %s: %s (arquivo regular; link nao vale)" % (rotulo, p))
    b = pc.read_bytes()
    if len(b) != n or sha256(b) != h:
        raise Recusa("CADEIA_DE_SELOS_COPIA_DIVERGE: %s: o arquivo em disco (%d B, %s) nao e o pinado (%d B, %s)" % (rotulo, len(b), sha256(b)[:16], n, h[:16]))
    return dict(path=str(p), sha256=h, bytes=n), b


def _ler_elo_da_cadeia(e, i):
    """um elo: versao vNNN; copias de bytes do um.py, do selo e do manifesto do kernel; o selo diz a versao do elo e pina o um.py e o manifesto do kernel DESSE elo;
    UM_VERSION e ALPHA do um.py sao linhas unicas (as regras da ler_nos). `substituido_na_instalacao_por` e conferido na ligacao com o elo seguinte."""
    if not isinstance(e, dict) or not set(e) <= CADEIA_ELO_CHAVES or not {"versao", "um_py", "selo", "kernel_manifesto"} <= set(e):
        raise Recusa("CADEIA_DE_SELOS_ELO_INVALIDO: elo %d: chaves %s (admitidas %s; obrigatorias versao, um_py, selo, kernel_manifesto)"
                     % (i, sorted(e) if isinstance(e, dict) else type(e).__name__, sorted(CADEIA_ELO_CHAVES)))
    v = e["versao"]
    n = versao_numero(v)
    um, um_b = _arquivo_da_cadeia(e["um_py"], "%s.um_py" % v)
    selo, selo_b = _arquivo_da_cadeia(e["selo"], "%s.selo" % v)
    km, km_b = _arquivo_da_cadeia(e["kernel_manifesto"], "%s.kernel_manifesto" % v)
    try:
        texto = um_b.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise Recusa("CADEIA_DE_SELOS_UM_PY_ILEGIVEL: %s: %s" % (v, exc))
    mv = RE_VERSAO.search(texto)
    if mv is None or mv.group(1) != v:
        raise Recusa("CADEIA_DE_SELOS_UM_PY_DE_OUTRA_VERSAO: o um.py do elo %s declara UM_VERSION=%r" % (v, mv.group(1) if mv else None))
    if len(RE_VERSAO_LINHAS.findall(texto)) != 1 or RE_VERSAO_INDENTADA.search(texto) or len(RE_ALPHA_LINHAS.findall(texto)) != 1 or RE_ALPHA_INDENTADA.search(texto):
        raise Recusa("CADEIA_DE_SELOS_UM_PY_COM_DECLARACAO_NAO_UNICA: o um.py do elo %s nao tem UM_VERSION e ALPHA como linhas unicas na coluna 0" % v)
    try:
        sj = json_estrito(selo_b)
    except ValueError as exc:
        raise Recusa("CADEIA_DE_SELOS_SELO_ILEGIVEL: %s: %s" % (v, exc))
    if not isinstance(sj, dict) or sj.get("um_version") != v:
        raise Recusa("CADEIA_DE_SELOS_SELO_DE_OUTRA_VERSAO: o selo do elo %s diz um_version=%r" % (v, sj.get("um_version") if isinstance(sj, dict) else None))
    pinos = sj.get("sha256")
    if not isinstance(pinos, dict) or str(pinos.get("um.py") or "").lower() != um["sha256"]:
        raise Recusa("CADEIA_DE_SELOS_SELO_NAO_PINA_O_UM_PY: o selo do elo %s pina um.py %s e a copia do elo e %s"
                     % (v, str((pinos or {}).get("um.py"))[:16], um["sha256"][:16]))
    if str(pinos.get("tgl_kernel_proof_manifest.json") or "").lower() != km["sha256"]:
        raise Recusa("CADEIA_DE_SELOS_SELO_NAO_PINA_O_KERNEL: o selo do elo %s pina o manifesto do kernel %s e a copia do elo e %s"
                     % (v, str(pinos.get("tgl_kernel_proof_manifest.json"))[:16], km["sha256"][:16]))
    return dict(versao=v, n=n, um_py=um, selo=selo, kernel_manifesto=km, instalacao=e.get("substituido_na_instalacao_por"))


def _conferir_ligacao_da_cadeia(a, b):
    """a -> b: o registro do instalador (APLICADO_AO_CANONICO) que SUBSTITUIU a por b diz, por sha16, o que fez backup (um.py e selo de `a`) e o que instalou
    (o um.py de `b`); os backups de BYTES do instalador (.bak_) tem de ser, byte a byte, as copias do elo `a`. Nenhum campo do selo e usado como pino do anterior:
    o selo nao pina o selo anterior (medido na v393); a ligacao vem do instalador, que gravou o backup antes de trocar."""
    inst = a["instalacao"]
    if not isinstance(inst, dict) or set(inst) != CADEIA_INSTALACAO_CHAVES:
        raise Recusa("CADEIA_DE_SELOS_ELO_QUEBRADO: o elo %s nao traz exatamente substituido_na_instalacao_por {%s}" % (a["versao"], ", ".join(sorted(CADEIA_INSTALACAO_CHAVES))))
    if inst["versao"] != b["versao"]:
        raise Recusa("CADEIA_DE_SELOS_ELO_QUEBRADO: o elo %s diz ter sido substituido por %r e o elo seguinte e %s" % (a["versao"], inst["versao"], b["versao"]))
    reg, reg_b = _arquivo_da_cadeia(inst["registro"], "%s.registro_do_instalador" % a["versao"])
    bk_um, _ = _arquivo_da_cadeia(inst["backup_um_py"], "%s.backup_um_py" % a["versao"])
    bk_selo, _ = _arquivo_da_cadeia(inst["backup_selo"], "%s.backup_selo" % a["versao"])
    for rot, bk, copia in (("um.py", bk_um, a["um_py"]), ("selo", bk_selo, a["selo"])):
        if bk["sha256"] != copia["sha256"] or bk["bytes"] != copia["bytes"]:
            raise Recusa("CADEIA_DE_SELOS_ELO_QUEBRADO: o backup de bytes do instalador (%s) do %s de %s (%s) nao e a copia do elo (%s)"
                         % (Path(bk["path"]).name, rot, a["versao"], bk["sha256"][:16], copia["sha256"][:16]))
    try:
        rj = json_estrito(reg_b)
    except ValueError as exc:
        raise Recusa("CADEIA_DE_SELOS_REGISTRO_ILEGIVEL: %s: %s" % (a["versao"], exc))
    bks, novo = (rj.get("backups") if isinstance(rj, dict) else None), (rj.get("um_py_novo") if isinstance(rj, dict) else None)
    if not isinstance(bks, dict) or not isinstance(novo, dict):
        raise Recusa("CADEIA_DE_SELOS_REGISTRO_ILEGIVEL: o registro do instalador de %s nao traz backups e um_py_novo" % a["versao"])
    for rot, nome, bk, copia in (("um.py", "um.py", bk_um, a["um_py"]), ("selo", "um_absoluto_selo.json", bk_selo, a["selo"])):
        d = bks.get(nome)
        if (not isinstance(d, dict) or str(d.get("sha16") or "").lower() != copia["sha256"][:16] or d.get("bytes") != copia["bytes"]
                or not isinstance(d.get("backup"), str) or not mesmo_no(d["backup"], bk["path"])):
            raise Recusa("CADEIA_DE_SELOS_ELO_QUEBRADO: o registro do instalador (%s) nao diz que fez o backup %s do %s de %s (sha16 %s, %s bytes, o arquivo da cadeia)"
                         % (Path(reg["path"]).name, Path(bk["path"]).name, rot, a["versao"], copia["sha256"][:16], copia["bytes"]))
    if str(novo.get("sha16") or "").lower() != b["um_py"]["sha256"][:16] or novo.get("bytes") != b["um_py"]["bytes"]:
        raise Recusa("CADEIA_DE_SELOS_ELO_QUEBRADO: o registro do instalador (%s) instalou o um.py %s (%s B) e o elo seguinte %s tem %s (%d B)"
                     % (Path(reg["path"]).name, str(novo.get("sha16"))[:16], novo.get("bytes"), b["versao"], b["um_py"]["sha256"][:16], b["um_py"]["bytes"]))
    return dict(de=a["versao"], para=b["versao"], registro_sha256=reg["sha256"], backup_um_py_sha256=bk_um["sha256"], backup_selo_sha256=bk_selo["sha256"])


def carregar_cadeia_de_selos(cp, sha_esperado):
    """R3.4 (S): o arquivo da cadeia (contrato CADEIA_DE_SELOS_R3_4), pinado por sha256 (--cadeia-de-selos-sha256, lido de vNNN_pins), sem chave duplicada, com chaves
    fechadas. Um elo por versao, consecutivas e crescentes (nenhuma versao pulada sem elo); copias de bytes conferidas (um.py, selo, manifesto do kernel; o selo
    pina o um.py e o manifesto do kernel do proprio elo); cada elo menos o ultimo traz o registro do instalador que o substituiu e os backups de bytes dele."""
    if not sha_esperado:
        raise Recusa("CADEIA_DE_SELOS_SHA_AUSENTE: a cadeia passa --cadeia-de-selos-sha256 (lido de vNNN_pins); um arquivo de cadeia sem pino nao vale")
    cp = Path(cp)
    if not cp.is_file():
        raise Recusa("CADEIA_DE_SELOS_AUSENTE: " + str(cp))
    raw = cp.read_bytes()
    if str(sha_esperado).lower() != sha256(raw):
        raise Recusa("CADEIA_DE_SELOS_SHA_DIVERGE: arquivo %s != esperado %s" % (sha256(raw)[:16], str(sha_esperado)[:16]))
    try:
        c = json_estrito(raw)
    except ChaveDuplicada as exc:
        raise Recusa("CADEIA_DE_SELOS_CHAVE_DUPLICADA: %s" % exc)
    except ValueError as exc:
        raise Recusa("CADEIA_DE_SELOS_ILEGIVEL: %s" % exc)
    if not isinstance(c, dict) or not set(c) <= CADEIA_RAIZ_CHAVES:
        raise Recusa("CADEIA_DE_SELOS_ILEGIVEL: chaves fora do conjunto fechado %s: %s" % (sorted(CADEIA_RAIZ_CHAVES), sorted(c) if isinstance(c, dict) else type(c).__name__))
    if c.get("contrato") != CADEIA_CONTRATO:
        raise Recusa("CADEIA_DE_SELOS_CONTRATO_INVALIDO: %r (exigido %s)" % (c.get("contrato"), CADEIA_CONTRATO))
    elos = c.get("elos")
    if not isinstance(elos, list) or not (2 <= len(elos) <= CADEIA_MAX_ELOS):
        raise Recusa("CADEIA_DE_SELOS_ILEGIVEL: elos exige uma lista de 2 a %d elos (a Bancada e o Nos: um salto tem ao menos dois)" % CADEIA_MAX_ELOS)
    lidos = [_ler_elo_da_cadeia(e, i) for i, e in enumerate(elos)]
    for x, y in zip(lidos, lidos[1:]):
        if y["n"] != x["n"] + 1:
            raise Recusa("CADEIA_DE_SELOS_NAO_CONSECUTIVA: depois do elo %s vem %s (nenhuma versao pode ficar sem elo, nem repetida, nem fora de ordem)" % (x["versao"], y["versao"]))
    if lidos[-1]["instalacao"] is not None:
        raise Recusa("CADEIA_DE_SELOS_ELO_FINAL_COM_INSTALACAO: o ultimo elo (%s) ainda nao foi substituido; substituido_na_instalacao_por nao se admite nele" % lidos[-1]["versao"])
    ligacoes = [_conferir_ligacao_da_cadeia(x, y) for x, y in zip(lidos, lidos[1:])]
    return dict(path=str(cp), sha256=sha256(raw), bytes=len(raw), contrato=CADEIA_CONTRATO, n_elos=len(lidos), versoes=[e["versao"] for e in lidos], elos=lidos, ligacoes=ligacoes)


def conferir_cadeia_com_a_bancada(cad, anterior):
    """o INICIO da cadeia e o que a Bancada pina agora: versao, um.py, selo e (quando o manifesto o registra, B4 em diante) o manifesto do kernel."""
    e0 = cad["elos"][0]
    for nome, val, esp in (("versao", e0["versao"], anterior["version"]), ("um.py", e0["um_py"]["sha256"], anterior["um_py_pinado"]),
                           ("selo", e0["selo"]["sha256"], anterior["seal_sha_pinado"])):
        if str(val) != str(esp):
            raise Recusa("CADEIA_DE_SELOS_NAO_PARTE_DA_BANCADA: o primeiro elo (%s) tem %s %s e a Bancada pina %s" % (e0["versao"], nome, str(val)[:16], str(esp)[:16]))
    reg = (anterior["_man"].get("sincronizacao") or {}).get("kernel_manifesto_sha256")
    if reg is not None and str(reg).lower() != e0["kernel_manifesto"]["sha256"]:
        raise Recusa("CADEIA_DE_SELOS_NAO_PARTE_DA_BANCADA: o manifesto da Bancada registra o manifesto do kernel %s e o primeiro elo (%s) traz %s"
                     % (str(reg)[:16], e0["versao"], e0["kernel_manifesto"]["sha256"][:16]))


def conferir_cadeia_com_o_fim(cad, versao, um_sha, selo_sha, km_sha, quem):
    """o FIM da cadeia e a versao que o Nos tem (pre_selo: o Nos lido agora; pos_selo: o que o recibo pre-selo pinado diz do Nos)."""
    e = cad["elos"][-1]
    for nome, val, esp in (("versao", e["versao"], versao), ("um.py", e["um_py"]["sha256"], um_sha), ("selo", e["selo"]["sha256"], selo_sha),
                           ("manifesto do kernel", e["kernel_manifesto"]["sha256"], km_sha)):
        if str(val) != str(esp):
            raise Recusa("CADEIA_DE_SELOS_NAO_CHEGA_AO_NOS: o ultimo elo (%s) tem %s %s e %s tem %s" % (e["versao"], nome, str(val)[:16], quem, str(esp)[:16]))


def montar_salto(cad, anterior):
    """o bloco que o recibo declara (e o manifesto novo registra): de onde a Bancada sai, onde o Nos esta, as versoes puladas (nenhuma teve elo B(n)) e a cadeia."""
    e0, eN = cad["elos"][0], cad["elos"][-1]
    return dict(contrato=SALTO_CONTRATO, declarado=True,
                de=dict(versao=e0["versao"], um_py_sha256=e0["um_py"]["sha256"], selo_sha256=e0["selo"]["sha256"], kernel_manifesto_sha256=e0["kernel_manifesto"]["sha256"],
                        manifesto_da_bancada_sha256=anterior["sha256"], deployment_id=anterior["deployment_id"]),
                ate=dict(versao=eN["versao"], um_py_sha256=eN["um_py"]["sha256"], selo_sha256=eN["selo"]["sha256"], kernel_manifesto_sha256=eN["kernel_manifesto"]["sha256"]),
                versoes_puladas=[e["versao"] for e in cad["elos"][1:]], proxima_a_selar=versao_seguinte(eN["versao"]),
                cadeia=dict(sha256=cad["sha256"], n_elos=cad["n_elos"], versoes=list(cad["versoes"]),
                            ligacoes=[dict(de=l["de"], para=l["para"], registro_sha256=l["registro_sha256"]) for l in cad["ligacoes"]]))


def cadeia_para_recibo(cad):
    """o que do carregamento vai ao recibo (sem os bytes): caminhos, pinos e os pinos dos elos."""
    return dict(path=cad["path"], sha256=cad["sha256"], bytes=cad["bytes"], contrato=cad["contrato"], n_elos=cad["n_elos"], versoes=list(cad["versoes"]),
                elos=[dict(versao=e["versao"], um_py=e["um_py"], selo=e["selo"], kernel_manifesto=e["kernel_manifesto"]) for e in cad["elos"]], ligacoes=cad["ligacoes"])


def conferir_recibo_pre_selo(rp, anterior, bancada, ja_sincronizada=False, sha_esperado=None, selo_anterior=None, kernel_manifesto_anterior=None, cadeia=None):
    """A6: o recibo pre-selo e conferido por identidade, nao so por fase e veredito: a versao alvo dele e a versao ANTERIOR da
    Bancada (a que estava canonica antes do selo), o um.py que ele leu e o um.py antes pinado, a Bancada e a mesma por identidade.
    Se a Bancada JA pina a versao alvo (re-execucao idempotente), a referencia e a geracao anterior registrada no bloco
    sincronizacao.anterior do manifesto vigente (o B(n) que a gravou); sem esse bloco, nao ha referencia e a conferencia recusa."""
    ref_versao, ref_um_py, ref_selo = anterior["version"], anterior["um_py_pinado"], anterior["seal_sha_pinado"]
    if ja_sincronizada:
        ant = ((anterior["_man"].get("sincronizacao") or {}).get("anterior") or {})
        ref_versao, ref_um_py, ref_selo = ant.get("version"), ant.get("um_py_pinado"), ant.get("seal_sha_pinado")
        if not ref_versao or not ref_um_py:
            raise Recusa("RECIBO_PRE_SELO_SEM_REFERENCIA: a Bancada ja pina a versao alvo e o manifesto nao registra a geracao anterior")
        if not ref_selo:
            raise Recusa("RECIBO_PRE_SELO_SEM_REFERENCIA: o manifesto vigente nao registra o selo da geracao anterior (seal_sha_pinado, R3.1)")
    rp = Path(rp)
    if not rp.is_file():
        raise Recusa("RECIBO_PRE_SELO_AUSENTE: " + str(rp))
    raw = rp.read_bytes()
    # N2: o recibo pre-selo e conferido por PINO (o sha que vNNN_pins guardou), alem do conteudo: um JSON escrito a mao nao passa
    if sha_esperado is not None and str(sha_esperado).lower() != sha256(raw):
        raise Recusa("RECIBO_PRE_SELO_SHA_DIVERGE: arquivo %s != esperado %s" % (sha256(raw)[:16], str(sha_esperado)[:16]))
    try:
        rj = json.loads(raw)
    except ValueError as exc:
        raise Recusa("RECIBO_PRE_SELO_ILEGIVEL: " + str(exc))
    if not isinstance(rj, dict):
        raise Recusa("RECIBO_PRE_SELO_ILEGIVEL: nao e objeto JSON")
    # R3.4 (S): o recibo pre-selo de um SALTO (a Bancada pinava uma versao anterior a do Nos) declara `salto`; a referencia deixa de ser a versao que a Bancada
    # pinava e passa a ser o FIM da cadeia de selos (a versao do Nos naquele momento), com a cadeia conferida por hash contra a Bancada e contra o recibo.
    salto_rj = rj.get("salto")
    salto_man = (anterior["_man"].get("sincronizacao") or {}).get("salto") if ja_sincronizada else None
    esp_salto, ref_kman_salto = None, None
    if salto_rj is not None or salto_man is not None:
        if salto_rj is None:
            raise Recusa("RECIBO_PRE_SELO_NAO_CORRESPONDE: o manifesto da Bancada foi gravado por um salto (sincronizacao.salto) e o recibo pre-selo nao declara salto (R3.4)")
        if not isinstance(salto_rj, dict) or salto_rj.get("contrato") != SALTO_CONTRATO:
            raise Recusa("RECIBO_PRE_SELO_NAO_CORRESPONDE: o salto do recibo nao traz o contrato %s (R3.4)" % SALTO_CONTRATO)
        if ja_sincronizada:
            if not isinstance(salto_man, dict):
                raise Recusa("RECIBO_PRE_SELO_NAO_CORRESPONDE: o recibo pre-selo declara salto e o manifesto da Bancada (ja sincronizada) nao registra sincronizacao.salto (R3.4)")
            esp_salto = salto_man
            if cadeia is not None and cadeia["sha256"] != str((salto_man.get("cadeia") or {}).get("sha256")):
                raise Recusa("CADEIA_DE_SELOS_NAO_E_A_DO_SALTO_REGISTRADO: a cadeia dada (%s) nao e a que o manifesto da Bancada registra (%s) (R3.4)"
                             % (cadeia["sha256"][:16], str((salto_man.get("cadeia") or {}).get("sha256"))[:16]))
        else:
            if cadeia is None:
                raise Recusa("RECIBO_PRE_SELO_SALTO_SEM_CADEIA: o recibo pre-selo declara salto; a cadeia de selos (--cadeia-de-selos e --cadeia-de-selos-sha256) e obrigatoria para conferi-lo (R3.4)")
            conferir_cadeia_com_a_bancada(cadeia, anterior)
            esp_salto = montar_salto(cadeia, anterior)
        if json.dumps(salto_rj, sort_keys=True) != json.dumps(esp_salto, sort_keys=True):
            raise Recusa("RECIBO_PRE_SELO_NAO_CORRESPONDE: o salto que o recibo declara nao e o que a cadeia de selos %s e a Bancada dizem (de %s, ate %s, puladas %s) (R3.4)"
                         % (esp_salto["cadeia"]["sha256"][:16], esp_salto["de"]["versao"], esp_salto["ate"]["versao"], esp_salto["versoes_puladas"]))
        ref_versao, ref_um_py, ref_selo = esp_salto["ate"]["versao"], esp_salto["ate"]["um_py_sha256"], esp_salto["ate"]["selo_sha256"]
        ref_kman_salto = esp_salto["ate"]["kernel_manifesto_sha256"]
    elif cadeia is not None:
        raise Recusa("CADEIA_DE_SELOS_SEM_SALTO: --cadeia-de-selos so serve ao recibo pre-selo de um salto (o recibo dado nao declara salto) (R3.4)")
    bat = rj.get("bateria_resultado") or {}
    if rj.get("fase") != "pre_selo" or bat.get("veredito") != "BATERIA_PASSA":
        raise Recusa("RECIBO_PRE_SELO_INVALIDO: fase=%r bateria=%r" % (rj.get("fase"), bat.get("veredito")))
    if esp_salto is None:
        if not str(rj.get("veredito") or "").startswith("JA_SINCRONIZADA__ENSAIO"):
            raise Recusa("RECIBO_PRE_SELO_NAO_CORRESPONDE: veredito=%r (exigido JA_SINCRONIZADA__ENSAIO...)" % rj.get("veredito"))
    else:
        mv_ = re.match(r"^REPINADA_B(\d+)__SALTO_(v\d{3,4})_(v\d{3,4})__ENSAIO(?:__|$)", str(rj.get("veredito") or ""))
        gm_ = RE_GERACAO.match(str(anterior["_man"].get("deployment_id") or ""))
        n_esp = (int(gm_.group(1)) + (0 if ja_sincronizada else 1)) if gm_ else None
        if not mv_ or mv_.group(2) != esp_salto["de"]["versao"] or mv_.group(3) != esp_salto["ate"]["versao"] or n_esp is None or int(mv_.group(1)) != n_esp:
            raise Recusa("RECIBO_PRE_SELO_NAO_CORRESPONDE: veredito=%r (exigido REPINADA_B%s__SALTO_%s_%s__ENSAIO...) (R3.4)"
                         % (rj.get("veredito"), n_esp, esp_salto["de"]["versao"], esp_salto["ate"]["versao"]))
    if rj.get("versao_alvo") != ref_versao:
        raise Recusa("RECIBO_PRE_SELO_NAO_CORRESPONDE: versao_alvo=%r != versao anterior da Bancada %r" % (rj.get("versao_alvo"), ref_versao))
    um_sha = ((rj.get("nos") or {}).get("um_py") or {}).get("sha256")
    if um_sha != ref_um_py:
        raise Recusa("RECIBO_PRE_SELO_NAO_CORRESPONDE: um.py do recibo %s != um.py antes pinado %s" % (str(um_sha)[:16], str(ref_um_py)[:16]))
    rdir = (rj.get("bancada") or {}).get("dir")
    if not isinstance(rdir, str) or not mesmo_no(rdir, bancada):
        raise Recusa("RECIBO_PRE_SELO_NAO_CORRESPONDE: bancada do recibo %r nao e esta Bancada por identidade" % rdir)
    ids = {t.get("id"): t.get("resultado") for t in bat.get("testes") or []}
    for tid in BATERIA_MINIMA:
        if ids.get(tid) != "PASSA":
            raise Recusa("RECIBO_PRE_SELO_NAO_CORRESPONDE: %s=%r na bateria pre-selo (exigido PASSA)" % (tid, ids.get(tid)))
    # N1: o recibo pre-selo R3 traz o kernel da versao anterior (sha da raiz e do Audit; impressao formal), lido do manifesto do
    # kernel pinado pelo selo anterior: e o ANTES que o recibo do kernel da etapa 2 tem de citar
    kern = (rj.get("nos") or {}).get("kernel")
    if not isinstance(kern, dict) or not all(RE_SHA256.match(str(kern.get(c) or "")) for c in ("raiz_sha256", "audit_sha256", "impressao_formal")):
        raise Recusa("RECIBO_PRE_SELO_SEM_KERNEL: o recibo pre-selo R3 traz nos.kernel {raiz_sha256, audit_sha256, impressao_formal}")
    # N2c (R3.1): o selo que o recibo pre-selo leu e o selo pinado no manifesto anterior da Bancada; e o manifesto do kernel que ele leu e
    # o que esse selo pina. Sem isto, um pino forjado em vNNN_pins faria o ANTES do T17 ser o que o forjador quisesse.
    selo_r = (rj.get("nos") or {}).get("selo") or {}
    if not isinstance(selo_r, dict) or str(selo_r.get("sha256") or "").lower() != str(ref_selo or "").lower() or not ref_selo:
        raise Recusa("RECIBO_PRE_SELO_NAO_CORRESPONDE: selo do recibo %s != selo pinado no manifesto anterior da Bancada %s (N2c)"
                     % (str(selo_r.get("sha256") if isinstance(selo_r, dict) else selo_r)[:16], str(ref_selo)[:16]))
    if not _hex64(kern.get("sha256")) or str(kern.get("sha256")).lower() != str(selo_r.get("tgl_kernel_proof_manifest_sha256") or "").lower():
        raise Recusa("RECIBO_PRE_SELO_NAO_CORRESPONDE: o manifesto do kernel do recibo %s nao e o que o selo dele pina %s (N2c)"
                     % (str(kern.get("sha256"))[:16], str(selo_r.get("tgl_kernel_proof_manifest_sha256"))[:16]))
    # R31-3 (R3.2): o que esta acima compara o recibo consigo mesmo (a R3.1-5 exagerava). Agora o pino do manifesto do kernel e o que o SELO
    # ANTERIOR grava, lido de --selo-anterior (sha == o selo pinado no manifesto da Bancada) e --kernel-manifesto-anterior (sha == esse pino);
    # raiz, Audit e impressao formal do recibo sao comparados com os RECALCULADOS desse manifesto.
    ext = kernel_do_selo_anterior(selo_anterior, kernel_manifesto_anterior, ref_selo, ref_versao)
    for nome, val, esp in (("nos.kernel.sha256", kern.get("sha256"), ext["pin"]),
                           ("nos.selo.tgl_kernel_proof_manifest_sha256", selo_r.get("tgl_kernel_proof_manifest_sha256"), ext["pin"]),
                           ("nos.kernel.raiz_sha256", kern.get("raiz_sha256"), ext["raiz_sha256"]),
                           ("nos.kernel.audit_sha256", kern.get("audit_sha256"), ext["audit_sha256"]),
                           ("nos.kernel.impressao_formal", kern.get("impressao_formal"), ext["impressao_formal"])):
        if str(val or "").lower() != str(esp).lower():
            raise Recusa("RECIBO_PRE_SELO_NAO_CORRESPONDE: %s do recibo %s != o do manifesto do kernel que o SELO ANTERIOR pina %s (N2c/R31-3: fonte externa ao recibo)"
                         % (nome, str(val)[:16], str(esp)[:16]))
    # e, quando o manifesto da Bancada foi gravado por um B(n) R3.2 (B4 em diante), o pino que ELE registrou tambem confere
    if esp_salto is not None:
        # R3.4 (S): num salto o selo anterior e o do FIM da cadeia; o pino do kernel dele e o do ultimo elo (o do primeiro foi conferido com a Bancada)
        ref_kman = ref_kman_salto
        if ext["pin"] != str(ref_kman).lower():
            raise Recusa("RECIBO_PRE_SELO_NAO_CORRESPONDE: o selo anterior pina o manifesto do kernel %s e o ultimo elo da cadeia (%s) traz %s (R3.4)"
                         % (ext["pin"][:16], esp_salto["ate"]["versao"], str(ref_kman)[:16]))
    elif ja_sincronizada:
        ref_kman = ((anterior["_man"].get("sincronizacao") or {}).get("anterior") or {}).get("kernel_manifesto_sha256")
    else:
        ref_kman = (anterior["_man"].get("sincronizacao") or {}).get("kernel_manifesto_sha256")
    if ref_kman is not None and str(ref_kman).lower() != ext["pin"]:
        raise Recusa("RECIBO_PRE_SELO_NAO_CORRESPONDE: o manifesto da Bancada registra o manifesto do kernel %s e o selo anterior pina %s (R31-3)"
                     % (str(ref_kman)[:16], ext["pin"][:16]))
    return dict(path=str(rp), sha256=sha256(raw), bytes=len(raw), sha256_esperado=sha_esperado, versao=rj.get("versao_alvo"), veredito=rj.get("veredito"),
                um_py_sha256=um_sha, bancada_dir=rdir, bateria=dict(n=bat.get("n"), passa=bat.get("passa"), falha=bat.get("falha")),
                selo_sha256=selo_r.get("sha256"), selo_cruzado_com_o_manifesto_anterior=True,
                kernel_cruzado_com_o_selo_anterior=dict(selo_anterior=ext["selo_anterior"], kernel_manifesto_anterior=ext["kernel_manifesto_anterior"],
                                                        registrado_no_manifesto_da_bancada=ref_kman),
                kernel_manifesto_anterior_sha256=ext["pin"],
                kernel_anterior=dict(raiz_sha256=kern["raiz_sha256"], audit_sha256=kern["audit_sha256"], impressao_formal=kern["impressao_formal"]),
                salto=esp_salto)   # R3.4 (S): None quando o recibo e o de uma Bancada em dia


# ---------------------------------------------------------------- 4. o manifesto regenerado
def contrato_md(n, versao, nos_info, anterior, evento, stamp, recibo_pre_selo, salto=None):
    base = ("# Contrato de fidelidade da Bancada Um -- B%d / %s (sincronizacao)\n\n"
            "[REAL] Gerado por sincronizar_bancada.py %s em %s UTC, no passo B(%d) da cadeia de selo da %s, sob o evento c1 %s.\n\n"
            "## Identidade pinada\n\n"
            "- um.py %s: sha256 %s (%d B), linha de alpha %d (unica, coluna 0, sem reatribuicao); beta = alpha*sqrt(e) em runtime = %s.\n"
            "- selo: sha256 %s.\n"
            "- manifesto anterior: %s (sha256 %s).\n"
            "- recibo pre-selo (testes finais contra a versao anterior): sha256 %s.\n\n"
            "## A regra\n\n"
            "Uma versao nova do um.py invalida o contrato instalado: o canonical.py recusa toda operacao cientifica (PIN_CHANGED) ate que\n"
            "o passo B(n) da cadeia regenere o manifesto, re-pine, rode a bateria sintetica e grave o recibo. Codigo e fontes NAO mudam numa\n"
            "sincronizacao: mudar codigo ou fonte e implantacao B, com plano, testes e evento proprios. Nunca atualizar so o hash: a mesma versao\n"
            "com outro hash do um.py e SELO_PROGRAMA_DIVERGE, recusado salvo reparo nomeado em evento. Nada se grava na Bancada sem evento c1\n"
            "nomeado e verificado pela cadeia de hash do quadro. Custodia de fonte nao e admissao pelo operador. NOT_FALSIFIED nao e creditacao;\n"
            "nenhum rito move o gate.\n"
            % (n, versao, REVISAO, stamp, n, versao, evento, versao, nos_info["um_py"]["sha256"], nos_info["um_py"]["bytes"], nos_info["alpha"]["linha"],
               nos_info["beta_runtime"], nos_info["selo"]["sha256"], anterior["deployment_id"], anterior["sha256"],
               (recibo_pre_selo or {}).get("sha256") or "(ausente: so em --sandbox)"))
    if salto:
        # R3.4 (S): so quando ha salto; sem salto o texto do contrato e, byte a byte, o da R3.3
        base += ("\n## Salto (R3.4)\n\n"
                 "A Bancada pinava %s e foi levada a %s sem passar pelas versoes puladas %s (nenhuma delas teve elo B(n)). A cadeia de selos (sha256 %s, %d elos) liga,\n"
                 "por hash, o que a Bancada pinava ao Nos que o recibo pre-selo testou (%s): copias de bytes de cada versao, o selo de cada uma pinando o seu um.py e o\n"
                 "seu manifesto do kernel, e o registro do instalador de cada troca com os backups de bytes. Sem cadeia verificavel o salto e recusado.\n"
                 % (salto["de"]["versao"], versao, ", ".join(salto["versoes_puladas"]) or "(nenhuma)", salto["cadeia"]["sha256"], salto["cadeia"]["n_elos"], salto["ate"]["versao"]))
    return base.encode("utf-8")


def regenerar(bancada, anterior, nos_info, versao, evento, script_sha, bateria_sha, modo, forcar, stamp, recibo_pre_selo, reparo, salto=None):
    bancada = Path(bancada)
    man = anterior["_man"]
    m = RE_GERACAO.match(str(man.get("deployment_id") or ""))
    if not m:
        raise Recusa("DEPLOYMENT_ID_SEM_GERACAO: %r" % man.get("deployment_id"))
    n = int(m.group(1)) + 1
    code, sources = [], []
    for e in man["code"]:
        p = relativo_seguro(e["path"], bancada)          # A10: code[].path nunca sai da Bancada
        if not p.is_file():
            raise Recusa("PIN_UNREADABLE: " + str(p))
        b = p.read_bytes()
        if len(b) != e["bytes"] or sha256(b) != e["sha256"]:
            raise Recusa("CODE_DRIFT_NAO_E_SINCRONIZACAO: " + e["path"])
        code.append(dict(path=e["path"], bytes=len(b), sha256=sha256(b)))
    for e in man["sources"]:
        p = Path(e["path"])
        p = p if p.is_absolute() else relativo_seguro(e["path"], bancada)
        if not p.is_file():
            raise Recusa("PIN_UNREADABLE: " + str(p))
        b = p.read_bytes()
        if len(b) != e["bytes"] or sha256(b) != e["sha256"]:
            raise Recusa("SOURCE_DRIFT_NAO_E_SINCRONIZACAO: " + e["path"])
        sources.append(dict(e, bytes=len(b), sha256=sha256(b)))
    rotulo = "CONTRATO_CANONICO_B%d.md" % n
    if any(c["path"] == rotulo for c in code):
        raise Recusa("CONTRATO_B%d_JA_PINADO" % n)
    md = contrato_md(n, versao, nos_info, anterior, evento, stamp, recibo_pre_selo, salto)
    code.append(dict(path=rotulo, bytes=len(md), sha256=sha256(md)))
    code.sort(key=lambda c: c["path"])
    novo = dict(schema=1,
                deployment_id="B%d-%s-%s-R1" % (n, versao, stamp[:8]),
                created_utc=agora(),
                canonical=dict(version=versao,
                               script=dict(path=nos_info["um_py"]["path"], bytes=nos_info["um_py"]["bytes"], sha256=nos_info["um_py"]["sha256"]),
                               seal=dict(path=nos_info["selo"]["path"], bytes=nos_info["selo"]["bytes"], sha256=nos_info["selo"]["sha256"])),
                code=code, sources=sources,
                contracts=dict(man.get("contracts") or {},
                               sync_policy="B(n) a cada versao selada por sincronizar_bancada.py: pino velho recusa (PIN_CHANGED); evento c1 nomeado e "
                                           "verificado pela cadeia de hash; bateria pinada antes de gravar; mesma versao com outro hash = SELO_PROGRAMA_DIVERGE; "
                                           "codigo e fontes so mudam por implantacao B com plano proprio"),
                sincronizacao=dict(passo="B%d" % n, versao=versao, modo=modo, forcada=bool(forcar), reparo_de_pino=bool(reparo), revisao_do_esboco=REVISAO,
                                   anterior=dict(deployment_id=anterior["deployment_id"], manifest_sha256=anterior["sha256"],
                                                 version=anterior["version"], um_py_pinado=anterior["um_py_pinado"],
                                                 seal_sha_pinado=anterior["seal_sha_pinado"],
                                                 kernel_manifesto_sha256=(salto["de"]["kernel_manifesto_sha256"] if salto else (recibo_pre_selo or {}).get("kernel_manifesto_anterior_sha256")),   # R31-3 (R3.2); R3.4: no salto, o da Bancada que sai
                                                 estado_do_contrato_instalado=anterior["estado_do_contrato_instalado"]),
                                   evento_c1=evento, selo_sha256=nos_info["selo"]["sha256"], um_py_sha256=nos_info["um_py"]["sha256"],
                                   core_sha256=nos_info["core"]["sha256"], alpha_linha=nos_info["alpha"]["linha"],
                                   beta_runtime=nos_info["beta_runtime"], beta_core=nos_info["core"]["beta_core"],
                                   recibo_pre_selo_sha256=(recibo_pre_selo or {}).get("sha256"),   # A6: o hash do recibo pre-selo fica encadeado no manifesto
                                   gerado_por=dict(script_sha256=script_sha, bateria_sha256=bateria_sha), quando_utc=agora(),
                                   scope="IDENTITY_RE_PIN_ONLY; NOT_A_PHYSICAL_READING", gate_effect="NONE"))
    if salto:
        novo["sincronizacao"]["salto"] = salto   # R3.4 (S): de onde a Bancada saiu, as versoes puladas e a cadeia de selos que as liga (por hash)
    for key, value in man.items():
        if key not in novo:
            novo[key] = value
    return novo, md, rotulo, n


# ---------------------------------------------------------------- 5. a copia de ensaio (staging) e a re-pinagem
def montar_staging(*args, **kwargs):
    raise Recusa("READ_ONLY_PROFILE")


def conferir_repinagem(canonical_mod, raiz_bancada, nos_info, versao, operacao):
    reg = canonical_mod.CanonicalRegistry(Path(raiz_bancada))
    rc = reg.check(operacao)
    falhas = []
    if not rc.get("ok"):
        falhas.append("ok=false")
    if rc.get("canonical_version") != versao:
        falhas.append("versao %r" % rc.get("canonical_version"))
    if rc.get("um_py_sha256") != nos_info["um_py"]["sha256"]:
        falhas.append("um.py sha")
    if rc.get("seal_sha256") != nos_info["selo"]["sha256"]:
        falhas.append("selo sha")
    if rc.get("beta_tgl") != nos_info["_beta"]:
        falhas.append("beta nao e bit a bit igual: %r vs %r" % (rc.get("beta_tgl"), nos_info["_beta"]))
    if falhas:
        raise Recusa("REPINAGEM_DIVERGE: " + "; ".join(falhas))
    return {k: rc[k] for k in ("ok", "canonical_version", "um_py_sha256", "seal_sha256", "canonical_manifest_sha256", "alpha", "beta_tgl",
                               "deployment_id", "mu_do_rito", "scope", "gate_effect")}


# ---------------------------------------------------------------- 6. a bateria (A1, A3, A7)
def sha_teste(t):
    """sha256 canonico de UM teste da bateria (JSON ordenado), para o pino por teste (A7)."""
    return sha256(json.dumps(t, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8"))


def carregar_bateria(bateria_p, bateria_sha_esperado, modo, fase, sandbox):
    """A7: a bateria e pinada pelo sha256 do arquivo (--bateria-sha256, lido pela cadeia de vNNN_pins) e pelo sha256 canonico de
    cada teste (testes_sha256); em aplicar o conjunto minimo e obrigatorio; cada teste (salvo o do kernel) tem fontes pinadas."""
    raw = bateria_p.read_bytes()
    sha_arq = sha256(raw)
    if modo == "aplicar":
        if not bateria_sha_esperado:
            raise Recusa("BATERIA_SHA_AUSENTE: em --modo aplicar a cadeia passa --bateria-sha256 (lido de vNNN_pins)")
    if bateria_sha_esperado and bateria_sha_esperado.lower() != sha_arq:
        raise Recusa("BATERIA_SHA_DIVERGE: arquivo %s != esperado %s" % (sha_arq[:16], str(bateria_sha_esperado)[:16]))
    try:
        bateria = json.loads(raw)
    except ValueError as exc:
        raise Recusa("BATERIA_ILEGIVEL: " + str(exc))
    testes = bateria.get("testes")
    if not isinstance(testes, list) or not testes:
        raise Recusa("BATERIA_SEM_TESTES")
    pinos = bateria.get("testes_sha256")
    if not isinstance(pinos, dict):
        raise Recusa("BATERIA_SEM_PINOS_POR_TESTE: a bateria R2 traz testes_sha256 {id: sha256 canonico}")
    ids = []
    for t in testes:
        tid = t.get("id")
        if not tid or tid in ids:
            raise Recusa("BATERIA_TESTE_SEM_ID_OU_DUPLICADO: %r" % tid)
        ids.append(tid)
        if pinos.get(tid) != sha_teste(t):
            raise Recusa("BATERIA_TESTE_SHA_DIVERGE: %s (%s != %s)" % (tid, sha_teste(t)[:16], str(pinos.get(tid))[:16]))
        if (t.get("verificacao") or {}).get("tipo") != "kernel_recibo" and not t.get("fontes"):
            raise Recusa("BATERIA_TESTE_SEM_FONTE_PINADA: " + tid)
        if "pina_o_um_py" in t and type(t["pina_o_um_py"]) is not bool:
            raise Recusa("BATERIA_TESTE_PINA_O_UM_PY_NAO_BOOLEANO: %s (R3.4: true ou false)" % tid)
        if any("{vinculo}" in str(x) for x in (t.get("comando") or [])) or "{vinculo}" in str(t.get("cwd", "")):
            raise Recusa("MARCADOR_VINCULO_PROIBIDO: %s executa da pasta do esboco, nao da fonte pinada (A3)" % tid)
    if set(pinos) != set(ids):
        raise Recusa("BATERIA_PINOS_NAO_CORRESPONDEM_AOS_TESTES")
    if modo == "aplicar":
        exigidos = set(BATERIA_MINIMA) | (set(BATERIA_MINIMA_POS_SELO) if fase == "pos_selo" else set())
        faltam = sorted(exigidos - set(ids))
        if faltam:
            raise Recusa("BATERIA_MINIMA_AUSENTE: em aplicar faltam %s" % ", ".join(faltam))
    return bateria, raw, sha_arq


def copiar_testes(*args, **kwargs):
    raise Recusa("READ_ONLY_PROFILE")


def conferir_pinos_da_versao(bateria, nos_info, versao):
    """R3.4 (P): a bateria por versao. Os testes que pinam o um.py (T12/T13/T14 e afins) trazem pina_o_um_py=true e a bateria declara pinos_da_versao {versao,
    um_py_sha256, um_py_bytes, selo_sha256} (gerada por script em cada versao, a partir dos pinos da cadeia); o esboco confere o bloco contra o Nos que ELE leu
    (ler_nos: selo pina o um.py, UM_VERSION confere): pino velho = BATERIA_COM_PINO_VELHO; teste marcado sem bloco = BATERIA_SEM_PINOS_DA_VERSAO. Bateria sem
    teste marcado e sem bloco (a R2) segue aceita como antes; com bloco, o bloco vale. Nunca um sha fixo de uma versao antiga."""
    marcados = [t["id"] for t in bateria["testes"] if t.get("pina_o_um_py") is True]
    pv = bateria.get("pinos_da_versao")
    if pv is None:
        if marcados:
            raise Recusa("BATERIA_SEM_PINOS_DA_VERSAO: os testes %s pinam o um.py (pina_o_um_py) e a bateria nao declara pinos_da_versao (R3.4)" % marcados)
        return dict(declarados=False, testes_que_pinam_o_um_py=[])
    obrig = {"versao", "um_py_sha256", "um_py_bytes", "selo_sha256"}
    if (not isinstance(pv, dict) or not obrig <= set(pv) or not set(pv) <= BATERIA_PINOS_CHAVES or not isinstance(pv["versao"], str) or not RE_VNNN.match(pv["versao"])
            or not isinstance(pv["um_py_sha256"], str) or not _hex64(pv["um_py_sha256"]) or not isinstance(pv["selo_sha256"], str) or not _hex64(pv["selo_sha256"])
            or type(pv["um_py_bytes"]) is not int or pv["um_py_bytes"] <= 0 or ("fonte_dos_pinos" in pv and not isinstance(pv["fonte_dos_pinos"], dict))):
        raise Recusa("BATERIA_PINOS_DA_VERSAO_INVALIDOS: pinos_da_versao exige {versao vNNN, um_py_sha256, um_py_bytes int, selo_sha256} e, opcional, fonte_dos_pinos (objeto): %r" % (pv,))
    esperado = dict(versao=versao, um_py_sha256=nos_info["um_py"]["sha256"], um_py_bytes=nos_info["um_py"]["bytes"], selo_sha256=nos_info["selo"]["sha256"])
    difs = [k for k in esperado if pv[k] != esperado[k]]
    if difs:
        raise Recusa("BATERIA_COM_PINO_VELHO: a bateria foi gerada para %s (um.py %s, %s B, selo %s) e o Nos que o esboco leu e %s (um.py %s, %d B, selo %s): campos %s; "
                     "regenere a bateria para esta versao (gerar_bateria_r3_4.py) e repine (R3.4)"
                     % (pv["versao"], pv["um_py_sha256"][:16], pv["um_py_bytes"], pv["selo_sha256"][:16], esperado["versao"], esperado["um_py_sha256"][:16],
                        esperado["um_py_bytes"], esperado["selo_sha256"][:16], difs))
    return dict(declarados=True, conferidos_contra_o_nos_lido=True, versao=pv["versao"], um_py_sha256=pv["um_py_sha256"], um_py_bytes=pv["um_py_bytes"],
                selo_sha256=pv["selo_sha256"], testes_que_pinam_o_um_py=marcados, fonte_dos_pinos=pv.get("fonte_dos_pinos"))


RE_FONTE = re.compile(r"\{fonte:(\d+)\}")


def _subst(x, ctx, fontes=None):
    if isinstance(x, str):
        if fontes is not None:
            def _f(m):
                i = int(m.group(1))
                if i >= len(fontes):
                    raise Recusa("MARCADOR_FONTE_FORA_DA_LISTA: {fonte:%d}" % i)
                return fontes[i]["path"]
            x = RE_FONTE.sub(_f, x)
        for k, v in ctx.items():
            x = x.replace("{" + k + "}", str(v))
        return x
    if isinstance(x, list):
        return [_subst(i, ctx, fontes) for i in x]
    if isinstance(x, dict):
        return {k: _subst(v, ctx, fontes) for k, v in x.items()}
    return x


VOLATEIS_PADRAO = {"started_utc", "finished_utc", "elapsed_seconds", "environment", "began_utc", "ended_utc", "seconds", "created_utc",
                   "python", "platform", "numpy", "path", "source_snapshot_before", "source_snapshot_after"}


def _strip(o, vol):
    if isinstance(o, dict):
        return {k: _strip(v, vol) for k, v in o.items() if k not in vol}
    if isinstance(o, list):
        return [_strip(x, vol) for x in o]
    return o


def _diff(a, b, path="", acc=None):
    acc = acc if acc is not None else {"max_abs": 0.0, "mismatch": []}
    if isinstance(a, dict) and isinstance(b, dict):
        for k in set(a) | set(b):
            if k not in a or k not in b:
                acc["mismatch"].append(path + "." + k + " (missing)")
                continue
            _diff(a[k], b[k], path + "." + k, acc)
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            acc["mismatch"].append(path + " (len)")
            return acc
        for i, (x, y) in enumerate(zip(a, b)):
            _diff(x, y, path + "[%d]" % i, acc)
    elif isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool) and not isinstance(b, bool):
        d = abs(float(a) - float(b))
        acc["max_abs"] = max(acc["max_abs"], d)
        if d != 0.0:
            acc["mismatch"].append(path + " (num %.3e)" % d)
    elif a != b:
        acc["mismatch"].append(path + " (value)")
    return acc


def verificar(ver, saida_texto, exit_code, ctx):
    """Devolve (passa, detalhe) para as verificacoes que dependem de um subprocesso."""
    t = ver.get("tipo", "exit0")
    if exit_code != 0:
        return False, "exit=%d" % exit_code
    if t == "exit0":
        return True, "exit 0"
    if t == "stdout_regex":
        ok = re.search(ver["regex"], saida_texto) is not None
        return ok, ("regex %r %s" % (ver["regex"], "casou" if ok else "NAO casou"))
    if t == "json_igual":
        p = Path(_subst(ver["arquivo"], ctx))
        if not p.is_file():
            return False, "arquivo ausente: " + str(p)
        d = json.loads(p.read_bytes())
        for campo, valor in ver["campos"].items():
            v = d
            for parte in campo.split("."):
                v = v.get(parte) if isinstance(v, dict) else None
            if v != valor:
                return False, "%s=%r esperado %r" % (campo, v, valor)
        return True, "campos conferem: " + ", ".join("%s=%r" % kv for kv in ver["campos"].items())
    if t == "comparar_json":
        novo, arq = Path(_subst(ver["novo"], ctx)), Path(_subst(ver["arquivado"], ctx))
        if not novo.is_file() or not arq.is_file():
            return False, "arquivo ausente para comparar"
        vol = set(ver.get("volateis") or VOLATEIS_PADRAO)
        d = _diff(_strip(json.loads(novo.read_bytes()), vol), _strip(json.loads(arq.read_bytes()), vol))
        ok = len(d["mismatch"]) == 0
        return ok, "max_abs=%.3e mismatch=%d %s" % (d["max_abs"], len(d["mismatch"]), d["mismatch"][:5])
    return False, "tipo de verificacao desconhecido: " + t


def _hex64(x):
    return isinstance(x, str) and RE_SHA256.match(x.lower()) is not None


def normalizar_log(b):
    """A1b (R3.1): o texto em que sorry, erros e axiomas sao contados. BOM UTF-16 (LE/BE) ou UTF-8 decodificado; sem BOM, UTF-8
    ESTRITO; CRLF e CR sozinho viram LF; sequencias ANSI (CSI, OSC, escapes de 2 caracteres) saem; caractere de controle que
    sobre (o NUL de um UTF-16 sem BOM, um ESC solto) recusa; NFKC e sem caracteres de formato (Cf, ex.: largura zero).
    Devolve (texto, codificacao); recusa com LOG_NAO_DECODIFICA ou LOG_COM_CARACTERE_DE_CONTROLE."""
    if b.startswith(b"\xff\xfe") or b.startswith(b"\xfe\xff"):
        cod = "utf-16"
    elif b.startswith(b"\xef\xbb\xbf"):
        cod = "utf-8-sig"
    else:
        cod = "utf-8"
    try:
        t = b.decode(cod)
    except UnicodeDecodeError as exc:
        raise Recusa("LOG_NAO_DECODIFICA: %s estrito falhou (%s)" % (cod, exc))
    t = t.replace("\r\n", "\n").replace("\r", "\n")
    t = RE_ANSI.sub("", t)
    m = RE_CONTROLE.search(t)
    if m:
        raise Recusa("LOG_COM_CARACTERE_DE_CONTROLE: U+%04X na posicao %d (UTF-16 sem BOM, binario ou escape nao reconhecido)" % (ord(m.group(0)), m.start()))
    t = unicodedata.normalize("NFKC", t)
    t = "".join(c for c in t if unicodedata.category(c) != "Cf")
    return t, cod


def _limpar_forma(t):
    t = unicodedata.normalize("NFKC", t)
    return "".join(c for c in t if unicodedata.category(c) != "Cf")


def formas_de_busca(t):
    """R31-5 (R3.2): as formas do texto normalizado em que sorry e sorryAx sao procurados:
      (1) o texto normalizado (linhas preservadas; e nele que erros e declaracoes do Audit sao contados);
      (2) o mesmo com TODO branco colapsado num espaco (uma quebra entre `declaration` e `uses`, ou entre `uses` e a crase, nao esconde);
      (3) uma copia com os escapes JSON decodificados (\\uXXXX, \\n, \\t, \\", \\\\: a saida do Lean em JSON), normalizada de novo (NFKC,
          sem Cf) e com o branco colapsado. A contagem de sorry e o MAIOR numero de ocorrencias entre as tres."""
    colapsado = RE_BRANCO.sub(" ", t)
    dec = RE_ESCAPE_U.sub(lambda m: chr(int(m.group(1), 16)), t)
    dec = RE_ESCAPE_SIMPLES.sub(lambda m: {"n": " ", "r": " ", "t": " ", "b": " ", "f": " "}.get(m.group(1), m.group(1)), dec)
    dec = RE_BRANCO.sub(" ", _limpar_forma(dec))
    return (t, colapsado, dec)


def contar_sorry(t):
    """R31-5 (R3.2): o maior numero de ocorrencias de RE_LOG_SORRY entre as formas de busca (devolve (n, por_forma))."""
    por = [len(RE_LOG_SORRY.findall(f)) for f in formas_de_busca(t)]
    return max(por), por


def contar_lean_recursivo(arvore):
    """12-ter item 3 (R3.2): os .lean da arvore do build, RECURSIVAMENTE (os.scandir, sem seguir juncao nem link). Devolve
    (n_total, n_em_TGLExt_O16, juncoes_ou_links). Uma juncao ou link dentro da arvore e devolvido para recusa (nunca seguido)."""
    arvore = Path(arvore)
    n, n_o16, links = 0, 0, []
    pilha = [arvore]
    while pilha:
        d = pilha.pop()
        with os.scandir(d) as it:
            for e in it:
                if e.is_junction() or e.is_symlink():
                    links.append(os.path.relpath(e.path, arvore))
                elif e.is_dir(follow_symlinks=False):
                    pilha.append(Path(e.path))
                elif e.is_file(follow_symlinks=False) and e.name.lower().endswith(".lean"):
                    n += 1
                    rel = Path(os.path.relpath(e.path, arvore)).as_posix()
                    if rel.startswith("TGLExt/O16/"):
                        n_o16 += 1
    return n, n_o16, sorted(links)


def _aud_texto(linha, p):
    """R3.5 (M): o literal de texto que comeca em linha[p] == '"'. Escapes admitidos: barra-t, barra-n, barra-barra e barra-aspas. Interpolacao `{x}` so de um LOCAL da lista (o throwError
    interpola `{...}` com termos). Devolve (posicao depois do fecho, motivo|None)."""
    q = p + 1
    barra = chr(92)
    while q < len(linha):
        ch = linha[q]
        if ch == barra:
            if q + 1 >= len(linha) or linha[q + 1] not in ("t", "n", barra, '"'):
                return q, "escape fora da lista no literal de texto"
            q += 2
        elif ch == '"':
            return q + 1, None
        elif ch == "{":
            r = linha.find("}", q)
            if r < 0 or linha[q + 1:r] not in AUD_CORPO_LOCAIS:
                return q, "interpolacao {...} que nao e um local da lista"
            q = r + 1
        elif ch == "}":
            return q, "chave solta no literal de texto"
        else:
            q += 1
    return q, "literal de texto sem fechamento na linha"


def _aud_corpo(linha):
    """R3.5 (M): confere UMA linha do corpo de um run_cmd contra a lista de permissao estrita: palavra, local, funcao global, campo/metodo, nome com crase, numero, literal de texto ou sinal da lista;
    qualquer outra coisa (identificador qualificado fora da lista, `Lean.addDecl`, `writeFile`, `;`, `$`, comentario na linha, caractere nao ASCII fora de texto...) e recusa. Devolve (motivo|None, n_tokens)."""
    p, n, tam = 0, 0, len(linha)
    while p < tam:
        ch = linha[p]
        if ch in " \t":
            p += 1
            continue
        if ch == '"':
            q, mot = _aud_texto(linha, p)
            if mot:
                return "%s (col %d)" % (mot, p + 1), n
            p, n = q, n + 1
            continue
        if ch == "`":
            m = RE_AUD_TOK_NOME.match(linha, p)
            if not m:
                return "nome com crase mal formado (col %d)" % (p + 1), n
            nome = m.group(0)[1:]
            if nome not in AUD_CORPO_NOMES and nome.split(".")[0] not in AUD_CORPO_PREFIXOS_DE_NOME:
                return "nome com crase fora da lista: %r (col %d)" % (nome, p + 1), n
            p, n = m.end(), n + 1
            continue
        m = RE_AUD_TOK_NUM.match(linha, p)
        if m:
            p, n = m.end(), n + 1
            continue
        m = RE_AUD_TOK_ID.match(linha, p)
        if m:
            tok = m.group(0)
            partes = tok.split(".")
            if tok in AUD_CORPO_PALAVRAS or tok in AUD_CORPO_GLOBAIS or (partes[0] in AUD_CORPO_LOCAIS and all(x in AUD_CORPO_METODOS for x in partes[1:])):
                p, n = m.end(), n + 1
                continue
            return "identificador fora da lista de permissao: %r (col %d)" % (tok, p + 1), n
        m = RE_AUD_TOK_CAMPO.match(linha, p)
        if m:
            if m.group(0)[1:] in AUD_CORPO_METODOS:
                p, n = m.end(), n + 1
                continue
            return "campo fora da lista de permissao: %r (col %d)" % (m.group(0), p + 1), n
        for sinal in AUD_CORPO_PONTUACAO:
            if linha.startswith(sinal, p):
                p, n = p + len(sinal), n + 1
                break
        else:
            return "caractere fora da lista de permissao: %r (col %d)" % (ch, p + 1), n
    return None, n


def auditar_fonte_de_auditoria(texto):
    """R3.5 (M): a fonte de um modulo de auditoria (listado em modulos_de_auditoria do recibo do kernel) so pode ter comandos de auditoria, por LISTA DE PERMISSAO ESTRITA: `import` so de Lean/TGLExt/TGL,
    `open` so de Lean, `#print axioms X`, `run_cmd` (com o corpo indentado, conferido token a token contra o vocabulario fechado AUD_CORPO_*). Linha de topo de outra forma, indentada fora de um corpo de
    run_cmd, comentario de bloco, caractere de controle ou de formato, ou, no corpo, qualquer token fora da lista (qualificado ou nao): recusa. Exige ao menos um #print ou run_cmd (um modulo listado que
    nao audita nada e recusado). Devolve dict(ok, motivo, contagem). O corpo do run_cmd e codigo executado na compilacao: este script confere a FORMA (comandos de topo e vocabulario fechado); NAO prova a
    inocuidade semantica do corpo (residuo declarado)."""
    cont = dict(import_=0, open_=0, print_axioms=0, run_cmd=0, corpo=0, comentario=0, branco=0, tokens=0)
    for ch in texto:
        cat = unicodedata.category(ch)
        if (cat == "Cc" and ch not in "\n\r\t") or cat == "Cf":
            return dict(ok=False, motivo="caractere de controle ou de formato U+%04X" % ord(ch), contagem=cont)
    if "/-" in texto:
        return dict(ok=False, motivo="comentario de bloco (/-) nao se admite", contagem=cont)
    corpo = False
    for i, linha in enumerate(texto.replace("\r\n", "\n").replace("\r", "\n").split("\n"), 1):
        l_ = linha.rstrip(" \t")
        if not l_.strip():
            cont["branco"] += 1
            continue
        if l_.lstrip().startswith("--"):
            cont["comentario"] += 1
            continue
        if l_[0] in " \t":
            if not corpo:
                return dict(ok=False, motivo="l.%d: linha indentada fora de um corpo de run_cmd: %r" % (i, l_[:60]), contagem=cont)
            mot, nt = _aud_corpo(l_)
            if mot:
                return dict(ok=False, motivo="l.%d: palavra proibida no corpo do run_cmd (fora da lista de permissao estrita, R3.5): %s" % (i, mot), contagem=cont)
            cont["corpo"] += 1
            cont["tokens"] += nt
            continue
        corpo = False
        if RE_AUD_IMPORT.match(l_):
            cont["import_"] += 1
        elif RE_AUD_OPEN.match(l_):
            nomes = l_.split()[1:]
            if nomes and nomes[-1] == "in":
                nomes = nomes[:-1]
            if not nomes or any(x not in AUD_OPEN_PERMITIDOS for x in nomes):
                return dict(ok=False, motivo="l.%d: open fora da lista de permissao estrita (so %s): %r" % (i, ", ".join(sorted(AUD_OPEN_PERMITIDOS)), l_[:60]), contagem=cont)
            cont["open_"] += 1
        elif RE_AUD_PRINT.match(l_):
            cont["print_axioms"] += 1
        elif RE_AUD_RUNCMD.match(l_):
            cont["run_cmd"] += 1
            corpo = True
        else:
            return dict(ok=False, motivo="l.%d: comando de topo fora da lista (import de Lean/TGLExt/TGL, open de Lean, #print axioms, run_cmd): %r" % (i, l_[:60]), contagem=cont)
    if cont["print_axioms"] + cont["run_cmd"] == 0:
        return dict(ok=False, motivo="nenhum #print axioms nem run_cmd: o modulo listado nao audita nada", contagem=cont)
    return dict(ok=True, motivo=None, contagem=cont)


CRITERIOS_TIPOS = dict(j1_declaracoes=int, j1_teoremas=int, j1_fora_do_trio=int, audit_entradas_antigas_identicas=int, tokens_proibidos=int,
                       r1_ausente=bool, declaracoes_novas_no_trio=bool)


def carregar_criterios(cp, sha_esperado, versao):
    """A3 (R3.1): os ESPERADOS dos criterios da secao 4 item 6 do plano NAO vem do recibo do kernel: vem de CRITERIOS_vNNN.json
    (contrato CRITERIOS_R3_1), escrito pela gerencia na derivacao [INPUT da gerencia], condicionado a decisao X19 do operador, e
    PINADO pela cadeia (--criterios-sha256, lido de vNNN_pins). O modelo (preenchido=false, x19=null, esperados nulos) e recusado."""
    cp = Path(cp)
    if not cp.is_file():
        raise Recusa("CRITERIOS_AUSENTES: " + str(cp))
    raw = cp.read_bytes()
    if not sha_esperado:
        raise Recusa("CRITERIOS_SHA_AUSENTE: a cadeia passa --criterios-sha256 (lido de vNNN_pins); um arquivo de criterios sem pino nao vale")
    if str(sha_esperado).lower() != sha256(raw):
        raise Recusa("CRITERIOS_SHA_DIVERGE: arquivo %s != esperado %s" % (sha256(raw)[:16], str(sha_esperado)[:16]))
    try:
        c = json_estrito(raw)
    except ChaveDuplicada as exc:
        # R31-6 (R3.2): o json.loads ficaria com o ULTIMO valor; um revisor humano do arquivo pinado le o primeiro
        raise Recusa("CRITERIOS_CHAVE_DUPLICADA: %s (R31-6: o arquivo pinado nao pode dizer duas coisas)" % exc)
    except ValueError as exc:
        raise Recusa("CRITERIOS_ILEGIVEIS: " + str(exc))
    if not isinstance(c, dict):
        raise Recusa("CRITERIOS_ILEGIVEIS: nao e objeto JSON")
    if c.get("contrato") != CRITERIOS_CONTRATO:
        raise Recusa("CRITERIOS_CONTRATO_INVALIDO: %r (exigido %s)" % (c.get("contrato"), CRITERIOS_CONTRATO))
    if c.get("versao") != versao:
        raise Recusa("CRITERIOS_DE_OUTRA_VERSAO: %r, alvo %r" % (c.get("versao"), versao))
    if c.get("preenchido") is not True:
        raise Recusa("CRITERIOS_NAO_PREENCHIDOS: preenchido=%r (o modelo nao vale; a gerencia preenche na derivacao)" % (c.get("preenchido"),))
    if c.get("x19") not in CRITERIOS_X19:
        raise Recusa("CRITERIOS_SEM_DECISAO_X19: x19=%r (exigido 'sim' ou 'nao': a X19 muda os numeros J1)" % (c.get("x19"),))
    esp = c.get("esperados")
    if not isinstance(esp, dict):
        raise Recusa("CRITERIOS_SEM_ESPERADOS")
    if set(esp) != set(KERNEL_CRITERIOS_EXIGIDOS):
        raise Recusa("CRITERIOS_CHAVES_DIVERGEM: faltam %s; sobram %s" % (sorted(set(KERNEL_CRITERIOS_EXIGIDOS) - set(esp)), sorted(set(esp) - set(KERNEL_CRITERIOS_EXIGIDOS))))
    for nome in KERNEL_CRITERIOS_EXIGIDOS:
        v, tipo = esp[nome], CRITERIOS_TIPOS[nome]
        if type(v) is not tipo or (tipo is int and v < 0):
            raise Recusa("CRITERIOS_ESPERADO_INVALIDO: %s=%r (exigido %s%s; nulo, float e texto nao valem)" % (nome, v, tipo.__name__, " >= 0" if tipo is int else ""))
    return dict(path=str(cp), sha256=sha256(raw), bytes=len(raw), contrato=CRITERIOS_CONTRATO, versao=versao, x19=c["x19"], esperados=dict(esp))


def _modulos_importados(texto):
    """R3.7: os modulos que as linhas `import` de uma fonte Lean nomeiam: varios por linha, com ou sem os guillemets, depois de public/private/meta e de
    `all`. Conservador: toda linha que comeca por import conta, ate dentro de comentario de bloco (pode recusar a mais, nunca a menos)."""
    mods = set()
    for linha in texto.splitlines():
        s = linha.split("--", 1)[0].split()
        while s and s[0] in ("public", "private", "meta"):
            s = s[1:]
        if not s or s[0] != "import":
            continue
        s = s[1:]
        if s and s[0] == "all":
            s = s[1:]
        mods.update(t.replace("\u00ab", "").replace("\u00bb", "") for t in s)
    return mods


def conferir_residuo_fora_do_manifesto(r, removidos, fa, ff, arvore, nos_info):
    """R3.7: o RESIDUO FORA DO MANIFESTO (contrato KERNEL_RECIBO_R3_7). `removidos` = os arquivos formais do ANTES (formal_files_antes, `fa`) que o manifesto do
    kernel pinado pelo selo (`ff`) nao lista. So passam declarados em residuo_fora_do_manifesto = {declaracao: {path, sha256}, arquivos: {caminho: sha256 no ANTES}},
    com `arquivos` == os removidos, EXATAMENTE; e o PROPRIO esboco confere cada um, sem confiar na declaracao:
      (1) nao esta sob TGL/ nem TGLExt/ (barras normalizadas, sem caixa) e nao e a raiz TGLExt.lean, nem TGL.lean, nem TGL/Audit.lean;
      (2) o sha256 no ANTES (fa) == o declarado em `arquivos`;
      (3) nenhum .lean do manifesto pinado pelo selo, lido na arvore so-fontes do recibo, tem linha import do modulo (caminho sem .lean, / -> .; com ou sem guillemets);
      (4) o selo do Nos que o esboco leu (nos_info._selo_raw) traz registros_v414.arquivo_unico_v414.verdict com FORMAL_HASH_COUNTS_ONLY_THE_EMBEDDED;
      (5) no disco, <Nos>\\tgl_kernel\\<caminho> nao existe ou tem o sha256 do ANTES;
      (6) a declaracao existe, tem o sha256 dado, e JSON estrito, esquema iald.residuo_fora_do_manifesto/v1, novo.manifesto_do_kernel_sha256 == o manifesto do kernel
          que o selo pina, novo.um_py_sha256 == o um.py do Nos, e o conjunto sairam_do_manifesto[*].caminho == os removidos, cada item com embutido_no_um_py_v413 == false,
          embutido_no_um_py_v415 == false e arquivos_embutidos_na_v415_que_o_importam == [].
    Sem removido: recusa (o contrato certo e o R3_4). Devolve o dicionario do pino; qualquer falha = Recusa."""
    removidos = sorted(removidos)
    if not removidos:
        raise Recusa("RESIDUO_SEM_REMOVIDO: nenhum arquivo formal do ANTES saiu do manifesto pinado pelo selo; o contrato %s so serve ao residuo fora do manifesto "
                     "(sem removido, o contrato e o %s)" % (KERNEL_CONTRATO_R3_7, KERNEL_CONTRATO))
    if not isinstance(r, dict) or set(r) != {"declaracao", "arquivos"}:
        raise Recusa("RESIDUO_MAL_FORMADO: residuo_fora_do_manifesto exige exatamente {declaracao, arquivos} (veio %r)" % (sorted(r) if isinstance(r, dict) else type(r).__name__,))
    dec, arq = r["declaracao"], r["arquivos"]
    if not isinstance(dec, dict) or set(dec) != {"path", "sha256"} or not isinstance(dec.get("path"), str) or not _hex64(dec.get("sha256")):
        raise Recusa("RESIDUO_MAL_FORMADO: declaracao exige exatamente {path, sha256} (sha256 de 64 hex)")
    if not isinstance(arq, dict) or not arq or not all(isinstance(c, str) and _hex64(v) for c, v in arq.items()):
        raise Recusa("RESIDUO_MAL_FORMADO: arquivos exige o mapa NAO vazio {caminho relativo: sha256 no ANTES}")
    if sorted(arq) != removidos:
        raise Recusa("RESIDUO_NAO_E_O_REMOVIDO: os arquivos declarados %s != os removidos do manifesto pinado pelo selo %s (exigidos exatamente os mesmos)"
                     % (sorted(arq)[:5], removidos[:5]))
    # (3) uma passada: quem importa o que, entre os .lean do manifesto pinado pelo selo, lidos na arvore so-fontes do recibo
    importadores, n_lidos = {}, 0
    for rel in sorted(ff):
        if not str(rel).lower().endswith(".lean"):
            continue
        try:
            fp = relativo_seguro(rel, arvore)
        except Recusa as exc:
            raise Recusa("RESIDUO_IMPORT_NAO_CONFERIVEL: %s: %s" % (rel, exc))
        if not fp.is_file():
            raise Recusa("RESIDUO_IMPORT_NAO_CONFERIVEL: %s (do manifesto pinado pelo selo) ausente na arvore %s" % (rel, arvore))
        try:
            texto = fp.read_bytes().decode("utf-8-sig")
        except UnicodeDecodeError as exc:
            raise Recusa("RESIDUO_IMPORT_NAO_CONFERIVEL: %s nao e UTF-8 (%s)" % (rel, exc))
        n_lidos += 1
        for m_ in _modulos_importados(texto):
            importadores.setdefault(m_, []).append(rel)
    nunca = {x.casefold() for x in RESIDUO_NUNCA}
    modulos = {}
    for c in removidos:
        n_ = c.replace("\\", "/")
        if n_.casefold().startswith(("tgl/", "tglext/")) or n_.casefold() in nunca:
            raise Recusa("RESIDUO_NA_BIBLIOTECA: %s esta sob TGL/ ou TGLExt/, ou e a raiz, TGL.lean ou o Audit: isso nao e residuo, e remocao nao e pedra (N1l)" % c)
        if str(fa.get(c) or "").lower() != arq[c].lower():
            raise Recusa("RESIDUO_SHA_DIVERGE: %s: o sha256 no ANTES (formal_files_antes) %s != o declarado %s" % (c, str(fa.get(c))[:16], arq[c][:16]))
        mod = n_[:-len(".lean")].replace("/", ".") if n_.lower().endswith(".lean") else None
        if mod is not None and importadores.get(mod):
            raise Recusa("RESIDUO_IMPORTADO: %s (modulo %s) e importado por %d arquivo(s) do manifesto pinado pelo selo, lidos na arvore %s: %s"
                         % (c, mod, len(importadores[mod]), arvore, importadores[mod][:5]))
        modulos[c] = mod
    # (4) a regra selada, no selo que o esboco leu do Nos
    selo_raw = nos_info.get("_selo_raw")
    if not isinstance(selo_raw, bytes):
        raise Recusa("RESIDUO_SEM_A_REGRA_SELADA: o selo do Nos nao foi lido pelo esboco (a regra do arquivo unico nao e conferivel)")
    try:
        selo = json_estrito(selo_raw)
    except ValueError as exc:
        raise Recusa("RESIDUO_SEM_A_REGRA_SELADA: o selo lido nao e JSON estrito: %s" % exc)
    reg_ = selo.get("registros_v414") if isinstance(selo, dict) else None
    au = reg_.get("arquivo_unico_v414") if isinstance(reg_, dict) else None
    verdict = au.get("verdict") if isinstance(au, dict) else None
    if not isinstance(verdict, str) or RESIDUO_REGRA_SELADA not in verdict:
        raise Recusa("RESIDUO_SEM_A_REGRA_SELADA: o selo lido nao traz registros_v414.arquivo_unico_v414.verdict com %s (veio %r)" % (RESIDUO_REGRA_SELADA, str(verdict)[:80]))
    # (5) o disco do Nos
    nos_dir = nos_info.get("dir")
    if not isinstance(nos_dir, str) or not nos_dir:
        raise Recusa("RESIDUO_NO_DISCO_NAO_CONFERIVEL: o esboco nao tem a pasta do Nos")
    nk = Path(nos_dir) / "tgl_kernel"
    disco = {}
    for c in removidos:
        try:
            dp_ = relativo_seguro(c.replace("\\", "/"), nk)
        except Recusa as exc:
            raise Recusa("RESIDUO_CAMINHO_INVALIDO: %s: %s" % (c, exc))
        if os.path.lexists(dp_):
            if not dp_.is_file():
                raise Recusa("RESIDUO_NO_DISCO_NAO_E_ARQUIVO: %s" % dp_)
            h_ = sha256(dp_.read_bytes())
            if h_ != str(fa[c]).lower():
                raise Recusa("RESIDUO_NO_DISCO_DIVERGE: %s no disco do Nos (%s) nao e o do ANTES (%s)" % (dp_, h_[:16], str(fa[c])[:16]))
            disco[c] = "presente_com_o_sha_do_antes"
        else:
            disco[c] = "ausente"
    # (6) a declaracao
    dp = Path(dec["path"])
    if not dp.is_absolute() or not dp.is_file():
        raise Recusa("RESIDUO_DECLARACAO_AUSENTE: %s (exigido o caminho absoluto de um arquivo)" % dp)
    db = dp.read_bytes()
    if sha256(db) != dec["sha256"].lower():
        raise Recusa("RESIDUO_DECLARACAO_SHA_DIVERGE: %s tem sha256 %s e o recibo da %s" % (dp, sha256(db)[:16], dec["sha256"][:16]))
    try:
        d = json_estrito(db)
    except ValueError as exc:
        raise Recusa("RESIDUO_DECLARACAO_ILEGIVEL: %s (JSON estrito): %s" % (dp, exc))
    if not isinstance(d, dict) or d.get("esquema") != RESIDUO_ESQUEMA:
        raise Recusa("RESIDUO_DECLARACAO_ESQUEMA: esquema %r (exigido %s)" % (d.get("esquema") if isinstance(d, dict) else None, RESIDUO_ESQUEMA))
    novo = d.get("novo") if isinstance(d.get("novo"), dict) else {}
    km_sha = str((nos_info.get("kernel") or {}).get("sha256") or "").lower()
    um_sha = str((nos_info.get("um_py") or {}).get("sha256") or "").lower()
    if not _hex64(km_sha) or str(novo.get("manifesto_do_kernel_sha256") or "").lower() != km_sha:
        raise Recusa("RESIDUO_DECLARACAO_DE_OUTRO_KERNEL: novo.manifesto_do_kernel_sha256 %s != o manifesto do kernel que o selo pina %s"
                     % (str(novo.get("manifesto_do_kernel_sha256"))[:16], km_sha[:16]))
    if not _hex64(um_sha) or str(novo.get("um_py_sha256") or "").lower() != um_sha:
        raise Recusa("RESIDUO_DECLARACAO_DE_OUTRO_UM_PY: novo.um_py_sha256 %s != o um.py do Nos %s" % (str(novo.get("um_py_sha256"))[:16], um_sha[:16]))
    sairam = d.get("sairam_do_manifesto")
    if not isinstance(sairam, list) or not all(isinstance(i, dict) and isinstance(i.get("caminho"), str) for i in sairam):
        raise Recusa("RESIDUO_DECLARACAO_SEM_SAIDAS: sairam_do_manifesto exige uma lista de objetos com caminho")
    caminhos = [i["caminho"] for i in sairam]
    if len(set(caminhos)) != len(caminhos) or sorted(caminhos) != removidos:
        raise Recusa("RESIDUO_DECLARACAO_OUTROS_CAMINHOS: sairam_do_manifesto %s != os removidos %s" % (sorted(caminhos)[:5], removidos[:5]))
    for i in sairam:
        if i.get("embutido_no_um_py_v413") is not False or i.get("embutido_no_um_py_v415") is not False or i.get("arquivos_embutidos_na_v415_que_o_importam") != []:
            raise Recusa("RESIDUO_DECLARACAO_EMBUTIDO_OU_IMPORTADO: %s: embutido_no_um_py_v413=%r, embutido_no_um_py_v415=%r, arquivos_embutidos_na_v415_que_o_importam=%r "
                         "(exigidos false, false e [])" % (i["caminho"], i.get("embutido_no_um_py_v413"), i.get("embutido_no_um_py_v415"), i.get("arquivos_embutidos_na_v415_que_o_importam")))
    frase = "RESIDUO FORA DO MANIFESTO (R3.7): %s" % ", ".join(removidos)
    return dict(frase=frase, arquivos={c: arq[c].lower() for c in removidos}, modulos=modulos, importado_por=dict((c, []) for c in removidos),
                arquivos_lean_do_manifesto_novo_lidos_na_arvore=n_lidos, no_disco_do_nos=disco,
                regra_selada=dict(onde="registros_v414.arquivo_unico_v414.verdict do selo lido do Nos", contem=RESIDUO_REGRA_SELADA, verdict_sha256=sha256(verdict.encode("utf-8"))),
                declaracao=dict(path=str(dp), sha256=sha256(db), esquema=RESIDUO_ESQUEMA, novo_manifesto_do_kernel_sha256=km_sha, novo_um_py_sha256=um_sha),
                frase_longa=("%s (declarado em %s, sha16 %s; conferido pelo esboco: fora de TGL/ e TGLExt/, nem raiz nem Audit; o sha do ANTES == o declarado; nenhum dos %d .lean "
                             "do manifesto pinado pelo selo, lidos na arvore, o importa; o selo lido traz %s; no disco do Nos: %s; a declaracao e a do manifesto do kernel %s e do um.py "
                             "%s, os mesmos caminhos, nunca embutidos nem importados)" % (frase, dp.name, sha256(db)[:16], n_lidos, RESIDUO_REGRA_SELADA,
                                                                                           ", ".join("%s %s" % (c, disco[c]) for c in removidos), km_sha[:16], um_sha[:16])),
                nota="R3.7: o arquivo deixou de ser CONTADO pelo hash formal (a regra selada do arquivo unico); nao e pedra, nada foi apagado; nao move selo nem gate")


# T17 v417. Independent comparison hashes, never a source of file membership.

_T17_REF = {'anchor_names': 'fe7f414f0c3e404fc52c0c9837c6d8b0ef118aedeac8020837c97e7d947998c0',
 'anchors': '09e7c177c5760d62f5fd5022608b1f70ae80bcd880fda5da358b9c16e7d46f8d',
 'base': 'a6f3daed816be38e06290c767e07617fbc1905be921ddb30773fa43d03a67a20',
 'crosscheck': '238b2c00e689dcba7726df4dec0703c4d2ccc3c751f5875f95fefe87cee3fd13',
 'flags': 'c321b6c94cafbbdf3a356997094ec76a22d3d3be29c95dfbcbec1e4fea633f84',
 'house': '4ed8a4cc31adc147882fad81e71cb66473aa44bdf1d30375fcfc62c7e9b14524',
 'identity': ['CLRS-Lean',
              'https://github.com/TankTechnology/CLRS-Lean.git',
              '9352a92ba9b1d44ad1349f9e57ac31c858ec81b8'],
 'new_count': 3003,
 'previous_axioms': 50229,
 'previous_count': 22083,
 'previous_files': 'e50685fe9108631665ff6a1a0ea8bae53cf6f5e899c9c49f17a51ae0052c792f',
 'previous_flags': '3dcc307aa117e83231553a21155a5a2757da1af4891a46be81ac96107aa06cf8',
 'r3': 'fb390e227886957322216b16c8d2de6d2989d45b4a1ec9d4f6e638e2dc48270b',
 'records': ['bancadas_v417',
             'biblioteca_de_terceiros_v417',
             'clausula_integral_v417',
             'kh_n1_cobertura_v417',
             'pedras_v417'],
 'seals': {'v416': '2a37171a27d27e8592ee66b0683bd11b6fec7881daa4d15dd27d33c3e0851e44',
           'v417': '10aedc217a947fe715a32d691817aa0eea21dff9d1ed853abb1011830c4ef24e'},
 'sources': {'CANDIDATO_v417.json': '02b44be1113032d760222a257b3c997a48a83fb8c29b5bcb2470a7e05ba4b427',
             'MANIFESTO_FONTES_v417.json': '1ef0e06d26f9f930822005458ce0f5f040c605d4a241d3a3d2a8bdd63bae4c67',
             'PEDRAS_v417.json': '03968560ed3ca188981ffec93ce1da623579e777c2aa02964abe444d226c8110',
             'kernel/FLAGS_v417.json': 'b550f1f5b04029a18b242a1fff57b1397867f4684bee58d207191851e3b8fde0',
             'montar_fontes_v417.py': '073bd94f28f9b347f03e65ec36d0914f5d7ec5c8367c1d90ea2c41fca5e7d3c4'}}

# T17 R3.8. Objects are read from an offline object database, never a checkout.
_T17_GIT = Path("C:/IALD/Artigo/.iald_session/goal_p_np_deps/clrs_reference")


def _t17_check(ok, code, detail=""):
    if not ok:
        raise Recusa("T17_" + code + (" " + str(detail) if detail else ""))


def _t17_objects(kind, ids):
    import io
    ids = sorted(set(ids))
    _t17_check(ids and all(re.fullmatch("[0-9a-f]{40}", oid) for oid in ids), "GIT_ID")
    env = {k: v for k, v in os.environ.items() if not k.upper().startswith("GIT_")}
    env.update(GIT_ALLOW_PROTOCOL="", GIT_NO_LAZY_FETCH="1", GIT_TERMINAL_PROMPT="0",
               GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull, GIT_OPTIONAL_LOCKS="0")
    gitdir = _T17_GIT / ".git"
    _t17_check(gitdir.is_dir(), "GIT_LOCAL")
    proc = subprocess.run(["git", "--no-lazy-fetch", "--no-replace-objects",
                           "--git-dir=" + str(gitdir), "cat-file", "--batch"],
                          input="".join(i + "\n" for i in ids).encode("ascii"),
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120, env=env)
    _t17_check(proc.returncode == 0, "GIT_READ", kind)
    stream, result = io.BytesIO(proc.stdout), {}
    for oid in ids:
        header = stream.readline().decode("ascii").split()
        _t17_check(len(header) == 3 and header[:2] == [oid, kind], "GIT_MISSING", oid)
        size = int(header[2])
        data = stream.read(size)
        _t17_check(size == len(data) and stream.read(1) == b"\n", "GIT_SIZE", oid)
        prefix = ("%s %d\0" % (kind, size)).encode("ascii")
        _t17_check(hashlib.sha1(prefix + data).hexdigest() == oid, "GIT_OBJECT", oid)
        result[oid] = data
    _t17_check(not stream.read(), "GIT_TRAILING")
    return result


def _t17_git(index):
    # Check every edge from commit to path to blob, including intermediate tree hashes.
    commit = index["commit"]
    raw = _t17_objects("commit", [commit])[commit]
    root = re.fullmatch(rb"tree ([0-9a-f]{40})", raw.split(b"\n", 1)[0])
    _t17_check(root, "GIT_COMMIT")
    todo = {root[1].decode(): [(row[1].encode().split(b"/"), row[3]) for row in index["files"]]}
    while todo:
        objects = _t17_objects("tree", todo)
        pending = {}
        for oid, lookups in todo.items():
            tree, entries, pos = objects[oid], {}, 0
            while pos < len(tree):
                stop = tree.index(b"\0", pos)
                mode, name = tree[pos:stop].split(b" ", 1)
                _t17_check(name and name not in entries and stop + 21 <= len(tree), "GIT_TREE_FORMAT")
                entries[name] = (mode, tree[stop+1:stop+21].hex())
                pos = stop + 21
            for parts, expected in lookups:
                mode, target = entries.get(parts[0], (None, None))
                if len(parts) > 1:
                    _t17_check(mode == b"40000", "GIT_SUBTREE", parts[0])
                    pending.setdefault(target, []).append((parts[1:], expected))
                else:
                    _t17_check(mode in (b"100644", b"100755") and target == expected,
                               "GIT_TREE_BLOB", parts[0])
        todo = pending
    return _t17_objects("blob", [row[3] for row in index["files"]])


def _t17_forward(raw, index, row):
    # montar_fontes_v417.py, cabecalho + terceiro. No newline normalization.
    rel, source, original, blob, integrated, count = row
    _t17_check(sha256(raw) == original, "ORIGINAL_SHA256", source)
    _t17_check(hashlib.sha1(b"blob %d\0" % len(raw) + raw).hexdigest() == blob, "BLOB", source)
    text = raw.decode("utf-8")
    nl = "\r\n" if "\r\n" in text else "\n"
    lines, changes = [], 0
    for line in text.split(nl):
        m = re.fullmatch(r"((?:public[ \t]+|private[ \t]+)?(?:meta[ \t]+)?import[ \t]+(?:all[ \t]+)?)CLRSLean((?:\.[A-Za-z0-9_.«»']+)?)([ \t]*)", line)
        if m:
            line = m[1] + "TGLExt.CLRSLean" + m[2] + m[3]
            changes += 1
        lines.append(line)
    _t17_check(changes == count, "IMPORT_COUNT", rel)
    header = ["/-",
              "Third-party source, included with attribution. Library: %s (%s), commit %s." %
              (index["library"], index["repository"], index["commit"]),
              "Original file: %s (sha256 %s; git blob %s)." % (source, original, blob),
              "Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), %d line(s). Nothing else." % changes,
              "-/"]
    return nl.join(header + lines).encode("utf-8")


def _t17_bytes(data, raw, index, row, pinned):
    computed = _t17_forward(raw, index, row)
    _t17_check(data == computed, "FORWARD_BYTES", row[0])
    _t17_check(sha256(data) == row[4] == pinned, "INTEGRATED_SHA256", row[0])

def _t17_compact(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode())


def _t17_literal(program, key):
    # Read only the isolated assignment, never execute or import um.py.
    import ast
    import tokenize
    starts = list(re.finditer(r"(?m)^" + re.escape(key) + r"[ \t]*=[ \t]*(?![=])", program))
    _t17_check(len(starts) == 1, "ASSIGNMENT", key)
    start = cursor = starts[0].end()
    def line():
        nonlocal cursor
        end = program.find("\n", cursor)
        prev, cursor = cursor, len(program) if end < 0 else end + 1
        return program[prev:cursor]
    try:
        for token in tokenize.generate_tokens(line):
            if token.type == tokenize.NEWLINE:
                break
    except tokenize.TokenError as exc:
        raise Recusa("T17_TOKEN " + key) from exc
    node = ast.parse(program[start:cursor].strip(), mode="eval").body
    for child in ast.walk(node):
        if isinstance(child, ast.Dict):
            keys = [ast.literal_eval(k) for k in child.keys]
            _t17_check(len(keys) == len(set(keys)), "DUPLICATE_KEY", key)
    return ast.literal_eval(node)


def _t17_sealed(info):
    raw = info["_selo_raw"]
    _t17_check(sha256(raw) == info["selo"]["sha256"] == _T17_REF["seals"]["v417"], "SEAL")
    seal = json_estrito(raw)
    program = info["_raw"]
    core = Path(info["core"]["path"]).read_bytes()
    manifest = Path(info["kernel"]["manifest"]).read_bytes()
    for name, data, field in (("um.py", program, "um_py"), ("um_absoluto.json", core, "core"),
                              ("tgl_kernel_proof_manifest.json", manifest, "kernel")):
        _t17_check(sha256(data) == seal["sha256"][name] == info[field]["sha256"], "SEALED_BYTES", name)
    man = json_estrito(manifest)
    _t17_check(man == info["_kernel_man"], "CACHED_MANIFEST")
    core = json_estrito(core)["core"]
    kf = core["kernel_formalization"]
    for field in ("axiom_report", "formal_files_sha256", "audit_stdout_sha256", "build_stdout_sha256"):
        _t17_check(kf[field] == man[field], "CORE_MANIFEST", field)
    program = program.decode("utf-8-sig")
    _t17_check(_t17_literal(program, "_V417_THIRD_PARTY_ROOT") == "TGLExt.CLRSLean", "ROOT")
    return (seal, core, _t17_literal(program, "_V417_THIRD_PARTY"),
            _t17_literal(program, "_LEAN_THEOREM_FLAGS"), _t17_literal(program, "_V417_SPECS"))


def _t17_index(seal, core, index, ff):
    # External membership is derived only from the sealed program and verified record.
    rows = index["files"]
    _t17_check(index["root_in_the_repository"] == "src/" and rows, "INDEX_ROOT")
    external = set()
    for row in rows:
        rel, src, original, blob, integrated, count = row
        _t17_check(re.fullmatch(r"src/CLRSLean/(?:[A-Za-z0-9_]+/)*[A-Za-z0-9_]+\.lean", src)
                   and rel == "TGLExt/" + src[4:] and rel not in external, "INDEX_PATH", rel)
        _t17_check(_hex64(original) and re.fullmatch("[0-9a-f]{40}", blob)
                   and _hex64(integrated) and ff.get(rel) == integrated
                   and type(count) is int and count >= 0, "INDEX_PIN", rel)
        external.add(rel)
    _t17_check(external == {p for p in ff if p.startswith("TGLExt/CLRSLean/")}, "INDEX_COVERAGE")
    summary = core["third_party_v417"]
    record = core["biblioteca_de_terceiros_v417"]
    identity = [index[k] for k in ("library", "repository", "commit")]
    _t17_check(identity == [summary[k] for k in ("library", "repository", "commit")]
               and re.fullmatch("[0-9a-f]{40}", index["commit"]), "CORE_IDENTITY")
    expected = dict(biblioteca=identity[0], repositorio=identity[1], commit=identity[2],
                    n_arquivos=len(rows), n_declaracoes=summary["n_declarations"])
    _t17_check(record["registro"] == "biblioteca_de_terceiros_v417" and record["all_verified"] is True
               and record["extras"] == expected and record["does_not_gate_core"] is True
               and summary["n_files_in_the_index"] == summary["n_files_in_the_kernel"] == len(rows)
               and summary["all_files_pinned"] is True and summary["all_headers_name_the_commit"] is True
               and summary["n_flags_on_third_party"] == 0 and summary["does_not_gate_core"] is True,
               "CORE_RECORD")
    _t17_check(seal["third_party_v417"] == {k: summary[k] for k in
               ("library", "repository", "commit", "n_files_in_the_kernel", "n_declarations",
                "n_outside_the_trio", "all_files_pinned")}, "SEAL_RECORD")
    _t17_check(identity == _T17_REF["identity"] and _t17_compact(sorted(rows)) == _T17_REF["crosscheck"],
               "CATALOG_CROSSCHECK")
    return external, dict(expected, fora_do_trio=summary["n_outside_the_trio"])


def _t17_partition(k, external, seen, audit):
    _t17_check(not (external & audit), "OVERLAP")
    _t17_check(external <= seen, "EXTERNAL_DELTA")
    house = seen - external - audit
    _t17_check(_t17_compact(sorted(house)) == _T17_REF["house"], "HOUSE_DELTA")
    _t17_check(_t17_compact(k["formal_files_antes"]) == _T17_REF["previous_files"], "BASE_V416")
    return house


def _t17_stdout(raw, expected, kind):
    data = raw.replace(b"\r\n", b"\n")
    start, end = b"--- STDOUT ---\n", b"\n--- STDERR ---"
    _t17_check(data.count(start) == data.count(end) == 1, "CAPTURE", kind)
    stdout = data.split(start, 1)[1].rsplit(end, 1)[0]
    _t17_check(sha256(stdout) == expected, "STDOUT", kind)
    return stdout.decode("utf-8")


def _t17_audit(text, kf, external, expected):
    report = kf["axiom_report"]
    sources = {}
    for name, module in re.findall(r"(?m)^TGL_DECL_SOURCE\t([^\t\n]+)\t([^\t\n]+)$", text):
        _t17_check(name not in sources, "DUPLICATE_SOURCE", name)
        sources[name] = module.replace(".", "/") + ".lean"
    _t17_check(sources == kf["declaration_sources_v394"] and report.keys() == sources.keys()
               and set(sources.values()) <= kf["formal_files_sha256"].keys(), "SOURCE_MAP")
    names, readings = set(), 0
    # Repeated prints are legal. Every occurrence must agree with the sealed signature.
    regex = r"(?m)^'([^\n]+)' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)"
    for entry in re.finditer(regex, text):
        name = entry[1]
        axes = [item.strip() for item in entry[2].split(",")] if entry[2] else []
        _t17_check(name in report and sorted(axes) == sorted(report[name]), "AXIOM_SIGNATURE", name)
        names.add(name)
        readings += 1
    _t17_check(names == report.keys(), "INCOMPLETE_AUDIT")
    outside = {n for n, axes in report.items() if not set(axes) <= AXIOMAS_TRIO}
    imported = {n for n in names if sources[n] in external}
    _t17_check(len(imported) == expected["n_declaracoes"], "EXTERNAL_COUNT")
    _t17_check(len(imported & outside) == expected["fora_do_trio"] == 0, "EXTERNAL_AXIOMS")
    coverage = kf["axiom_coverage_v392"]
    totals = re.findall(r"(?m)^TGL_AXIOM_COVERAGE_TOTAL decl=(\d+) thm=(\d+) fora_do_trio=(\d+)", text)
    _t17_check(coverage["ok"] is True and len(totals) == 1
               and tuple(map(int, totals[0])) == (coverage["decl"], coverage["thm"], coverage["fora_do_trio"])
               and len(names) == coverage["decl"] and len(outside) == coverage["fora_do_trio"] == 0,
               "COVERAGE")
    return sources, dict(declaracoes=len(names), teoremas=coverage["thm"], leituras=readings,
                         fora_do_trio=len(outside), declaracoes_de_terceiros=len(imported))

def _t17_flags(seal, core, table, specs, sources, house, external):
    kf = core["kernel_formalization"]
    records = {s["nome"]: s for s in specs}
    _t17_check(len(records) == len(specs) and sorted(records) == _T17_REF["records"]
               and records.keys() == seal["registros_v417"].keys(), "RECORDS")
    chosen = records["pedras_v417"]["kernel_flags"]
    keys = set(chosen)
    _t17_check(len(keys) == len(chosen) == _T17_REF["new_count"], "FLAG_COUNT")
    previous = {k: d for k, d in table.items() if k not in keys}
    _t17_check(_t17_compact(previous) == _T17_REF["previous_flags"], "PREVIOUS_FLAGS")
    rows = []
    for key, name in table.items():
        _t17_check(kf.get(key) is True, "FALSE_FLAG", key)
        _t17_check(name in sources and sources[name] not in external, "FLAG_ORIGIN", name)
        if key in keys:
            _t17_check(sources[name] in house, "HOUSE_SOURCE", name)
            rows.append([key, name, sources[name][:-5].replace("/", ".")])
    # Exact triples include the declaring module, even if a dropped flag leaves coverage unchanged.
    _t17_check(_t17_compact(sorted(rows)) == _T17_REF["flags"], "MODULE_FLAGS")
    _t17_check({sources[d] for _, d, _ in rows} == house, "MODULE_COVERAGE")
    anchors = sorted(set(core["clausula_integral_v417"]["extras"]["ancoras"].values()))
    _t17_check(_t17_compact(anchors) == _T17_REF["anchor_names"], "CLAUSE")
    for name, spec in records.items():
        rec = core[name]
        _t17_check(rec["registro"] == name and rec["all_verified"] is True
                   and seal["registros_v417"][name] == dict(verdict=rec["verdict"], all_verified=True),
                   "RECORD_SEAL", name)
        expected_keys = sorted(keys) if name == "pedras_v417" else []
        declarations = (sorted(d for _, d, _ in rows) if name == "pedras_v417" else
                        anchors if name == "clausula_integral_v417" else [])
        _t17_check(sorted(spec["kernel_flags"]) == expected_keys
                   and sorted(spec["kernel_decls"]) == declarations
                   and all(d in sources and sources[d] not in external for d in declarations)
                   and rec["kernel"]["bandeiras"] == [len(expected_keys)] * 2
                   and rec["kernel"]["declaracoes_no_trio"] == [len(declarations)] * 2,
                   "RECORD_FLAGS", name)
    return dict(anteriores=len(previous), novas=len(rows), total=len(table), registros=len(records))


def _t17_verify(info, k, files, raw_sources, captures, seen, audit):
    seal, core, index, table, specs = _t17_sealed(info)
    external, expected = _t17_index(seal, core, index, files)
    _t17_check(_t17_compact(k["terceiros"]) == _t17_compact(expected), "CLAIM")
    house = _t17_partition(k, external, seen, audit)
    kf = core["kernel_formalization"]
    _t17_stdout(captures["build_full_log"], kf["build_stdout_sha256"], "build")
    text = _t17_stdout(captures["audit_log"], kf["audit_stdout_sha256"], "audit")
    sources, totals = _t17_audit(text, kf, external, expected)
    flags = _t17_flags(seal, core, table, specs, sources, house, external)
    blobs = _t17_git(index)
    for row in index["files"]:
        _t17_bytes(raw_sources[row[0]], blobs[row[3]], index, row, files[row[0]])
    return external, sources, dict(expected, auditoria_integral=totals, bandeiras=flags,
                                   arquivos_da_casa=len(house), arquivos_de_auditoria=len(audit),
                                   linhas_de_import_relocadas=sum(row[5] for row in index["files"]),
                                   indice_sha256=_t17_compact(index), arvore_git_conferida=True,
                                   reproducao_byte_a_byte=True, selo_sha256=info["selo"]["sha256"])


def verificar_kernel_recibo(kp, versao, nos_info, sha_esperado=None, recibo_pre_selo=None, sandbox=False, criterios=None):
    """N1 (R3) + R3.1: o recibo do kernel da etapa 2 (contrato KERNEL_RECIBO_R3_1, R3_1/CONTRATO_KERNEL_RECIBO_R3_1.md) e lido por hash,
    SEM subprocesso, e VINCULADO:
      (a) o sha do recibo == --kernel-recibo-sha256 (o pino de vNNN_pins); sem a flag so em --sandbox;
      (b) campos proibidos (um_py_sha256 etc.): a etapa 2 roda antes do candidato e do rito, nao pode conhece-los;
      (c) rc, sorry e erros sao int estritos e 0; os dois logs (build e Audit) sao LIDOS e NORMALIZADOS (A1b): sha confere, sorry
          (crase e aspas, A1) e erros recontados por script e iguais ao declarado; build log vazio recusa (A2); os axiomas que o log do
          Audit imprime estao no trio {propext, Classical.choice, Quot.sound};
      (d) o manifesto do kernel que o SELO pina (lido em ler_nos): toolchain como LISTA igual (N1m); statuses exigidos true; todo o
          axiom_report no trio; o sha DEPOIS da raiz, do Audit e de cada pedra == formal_files_sha256, e re-hasheado na arvore; o log do
          Audit tem pelo menos tantas linhas de axiomas quantos #print axioms tem o Audit.lean pinado (A2); cada declaracao de cada pedra
          tem entrada no axiom_report, linha no log do Audit e nome na fonte da pedra (N1k);
      (e) o ANTES (raiz, Audit, impressao formal do kernel do Nos) == o kernel anterior registrado no recibo pre-selo; antes == depois
          da impressao; a impressao de formal_files_antes == o ANTES, e as pedras do recibo sao EXATAMENTE os arquivos formais novos ou
          mudados do manifesto pinado pelo selo, fora a raiz e o Audit (N1l);
      (f) os criterios da secao 4 item 6 do plano: o MEDIDO do recibo == o ESPERADO do CRITERIOS_vNNN.json pinado pela cadeia (A3);
          esperado no recibo e recusado;
      (g) R3.6: o contrato KERNEL_RECIBO_R3_6 e o da VERSAO SEM PEDRA NOVA (sem_pedra): exige versao_sem_pedra_nova=true, pedras VAZIA, sem
          modulos_de_auditoria, raiz e Audit com antes == depois, so o job do lake do TGL.Audit no build log e a afirmacao positiva de que a impressao
          do manifesto pinado pelo selo == a do kernel anterior (formal_files_antes); a chave versao_sem_pedra_nova so existe neste contrato;
          os contratos R3_2 e R3_4 seguem como na R3.5.
      (h) R3.7: o contrato KERNEL_RECIBO_R3_7 e o do RESIDUO FORA DO MANIFESTO: o R3_4 inteiro e mais residuo_fora_do_manifesto; na N1l os removidos tem de ser
          EXATAMENTE os declarados, e cada um e conferido pelo proprio esboco (conferir_residuo_fora_do_manifesto); sem removido, recusa; nos contratos R3_2, R3_4 e
          R3_6 qualquer removido segue recusado e a chave residuo_fora_do_manifesto e recusada.
    Devolve (passa, detalhe, pino)."""
    kp = Path(kp)
    if not kp.is_file():
        return False, "recibo do kernel ausente: " + str(kp), None
    raw = kp.read_bytes()
    pino = dict(path=str(kp), sha256=sha256(raw), bytes=len(raw), sha256_esperado=sha_esperado)

    def falha(msg):
        return False, "recibo do kernel: " + msg, pino

    def lista_de_texto(x):
        return isinstance(x, list) and len(x) > 0 and all(isinstance(s, str) and s.strip() for s in x)
    if sha_esperado is None and not sandbox:
        return falha("sem --kernel-recibo-sha256 (o sha pinado em vNNN_pins); so --sandbox dispensa")
    if sha_esperado is not None and str(sha_esperado).lower() != pino["sha256"]:
        return falha("sha %s != esperado %s (KERNEL_RECIBO_SHA_DIVERGE)" % (pino["sha256"][:16], str(sha_esperado)[:16]))
    try:
        k = json_estrito(raw)
    except ChaveDuplicada as exc:
        return falha("KERNEL_RECIBO_CHAVE_DUPLICADA: %s (R31-6)" % exc)
    except ValueError as exc:
        return falha("ilegivel: %s" % exc)
    if not isinstance(k, dict):
        return falha("nao e um objeto JSON")
    t17_v417 = k.get("contrato") == KERNEL_CONTRATO_R3_8
    if t17_v417 != (versao == "v417") or t17_v417 != ("terceiros" in k):
        return falha("T17_CONTRATO: v417 exige KERNEL_RECIBO_R3_8 com terceiros, exclusivo da v417")
    if k.get("contrato") not in KERNEL_CONTRATOS_ADMITIDOS:
        return falha("contrato=%r (exigido %s; a %s segue admitida)" % (k.get("contrato"), KERNEL_CONTRATO, KERNEL_CONTRATO_R3_2))
    # R3.6: o recibo da versao SEM pedra nova tem contrato proprio; a chave que o declara so existe nele
    sem_pedra = (k.get("contrato") == KERNEL_CONTRATO_R3_6)
    if not sem_pedra and "versao_sem_pedra_nova" in k:
        return falha("a chave versao_sem_pedra_nova so existe no contrato %s (o recibo e %r) (R3.6)" % (KERNEL_CONTRATO_R3_6, k.get("contrato")))
    if sem_pedra and k.get("versao_sem_pedra_nova") is not True:
        return falha("o contrato %s e o da versao SEM pedra nova e exige versao_sem_pedra_nova=true (veio %r) (R3.6)" % (KERNEL_CONTRATO_R3_6, k.get("versao_sem_pedra_nova")))
    # R3.7: o recibo do RESIDUO FORA DO MANIFESTO tem contrato proprio; a chave que o declara so existe nele, e nele e obrigatoria
    residuo = (k.get("contrato") == KERNEL_CONTRATO_R3_7)
    if not residuo and "residuo_fora_do_manifesto" in k:
        return falha("a chave residuo_fora_do_manifesto so existe no contrato %s (o recibo e %r) (R3.7)" % (KERNEL_CONTRATO_R3_7, k.get("contrato")))
    if residuo and "residuo_fora_do_manifesto" not in k:
        return falha("o contrato %s e o do residuo fora do manifesto e exige a chave residuo_fora_do_manifesto (R3.7)" % KERNEL_CONTRATO_R3_7)
    proibidos = [c for c in KERNEL_CAMPOS_PROIBIDOS if c in k]
    if proibidos:
        return falha("campos PROIBIDOS %s: a etapa 2 roda antes do candidato e do rito e nao pode conhece-los" % proibidos)
    exigidos = ("versao", "rc", "sorry", "erros", "build_full_log", "audit_log", "toolchain", "arvore", "raiz", "audit", "pedras", "axiomas",
                "criterios", "nos_kernel_impressao", "formal_files_antes", "varredura_tokens")
    faltas = [c for c in exigidos if c not in k]
    if faltas:
        return falha("sem os campos %s" % faltas)
    if k["versao"] != versao:
        return falha("e da versao %r, alvo %r" % (k["versao"], versao))
    for c in ("rc", "sorry", "erros"):
        if type(k[c]) is not int or k[c] != 0:
            return falha("%s=%r (exigido int 0; float, bool e texto nao valem)" % (c, k[c]))
    if not isinstance(criterios, dict) or not isinstance(criterios.get("esperados"), dict):
        return falha("sem criterios pinados pela cadeia (--criterios CRITERIOS_vNNN.json + --criterios-sha256): os ESPERADOS da secao 4 item 6 "
                     "nao vem do recibo (A3, CRITERIOS_AUSENTES)")
    # (c) os logs, LIDOS e NORMALIZADOS (A1b)
    logs, codif = {}, {}
    t17_captures, t17_raw = {}, {}
    for campo in ("build_full_log", "audit_log"):
        L = k[campo]
        if not isinstance(L, dict) or not isinstance(L.get("path"), str) or not _hex64(L.get("sha256")):
            return falha("%s exige {path, sha256}" % campo)
        lp = Path(L["path"])
        if not lp.is_absolute():
            return falha("%s.path nao e absoluto" % campo)
        if not lp.is_file():
            return falha("%s ausente em disco: %s" % (campo, lp))
        b = lp.read_bytes()
        if sha256(b) != L["sha256"].lower():
            return falha("%s: o arquivo em disco (%s) nao bate com o sha declarado (%s)" % (campo, sha256(b)[:16], L["sha256"][:16]))
        try:
            logs[campo], codif[campo] = normalizar_log(b)
            if t17_v417:
                t17_captures[campo] = b
        except Recusa as exc:
            return falha("%s: %s" % (campo, exc))
    if mesmo_no(k["build_full_log"]["path"], k["audit_log"]["path"]):
        return falha("build_full_log e audit_log sao o mesmo arquivo")
    if not logs["build_full_log"].strip():
        return falha("build_full_log vazio (A2: LOG_DE_BUILD_VAZIO; um lake build sempre escreve)")
    # R31-5 (R3.2): sorry contado no texto normalizado, no texto com o branco colapsado e na copia com os escapes JSON decodificados
    sorry_por_log = {campo: contar_sorry(t) for campo, t in logs.items()}
    n_sorry = sum(n for n, _ in sorry_por_log.values())
    n_erros = sum(len(RE_LOG_ERRO.findall(t)) for t in logs.values())
    if n_sorry != k["sorry"]:
        return falha("os logs tem %d ocorrencia(s) de sorry (contadas por script, crase e aspas, tambem com o branco colapsado e os escapes JSON "
                     "decodificados: %s) e o recibo declara %d" % (n_sorry, {c: p for c, (_, p) in sorry_por_log.items()}, k["sorry"]))
    if n_erros != k["erros"]:
        return falha("os logs tem %d linha(s) de erro (contadas por script) e o recibo declara %d" % (n_erros, k["erros"]))
    ax_log, n_ax = set(), 0
    for m in RE_LOG_AXIOMAS.finditer(logs["audit_log"]):
        n_ax += 1
        ax_log |= {a.strip() for a in m.group(1).split(",") if a.strip()}
    # R31-5 (R3.2): as listas de axiomas tambem nas outras formas (escape JSON, quebras): sorryAx ou axioma proprio ali tambem recusa
    for forma in formas_de_busca(logs["audit_log"])[1:]:
        for m in RE_LOG_AXIOMAS.finditer(forma):
            ax_log |= {a.strip() for a in m.group(1).split(",") if a.strip()}
    n_sem_ax = logs["audit_log"].count("does not depend on any axioms")
    if n_ax + n_sem_ax == 0:
        return falha("o log do Audit nao tem nenhuma linha de #print axioms")
    if not ax_log <= AXIOMAS_TRIO:
        return falha("o log do Audit imprime axiomas fora do trio: %s" % sorted(ax_log - AXIOMAS_TRIO))
    ax = k["axiomas"]
    if not isinstance(ax, list) or not all(isinstance(a, str) for a in ax) or not set(ax) <= AXIOMAS_TRIO:
        return falha("axiomas declarados fora do trio: %r" % (ax,))
    if not ax_log <= set(ax):
        return falha("o log do Audit tem axiomas %s que o recibo nao declara" % sorted(ax_log - set(ax)))
    decl_log = {m.group(1) for m in RE_LOG_DECL.finditer(logs["audit_log"])}
    # (d) o manifesto do kernel que o selo pina
    man, kinfo = nos_info.get("_kernel_man"), nos_info.get("kernel")
    if man is None or kinfo is None:
        return falha("o selo nao pina tgl_kernel_proof_manifest.json: nao ha ancora para o T17")
    mlv, mkv = kinfo.get("lean_version"), kinfo.get("lake_version")
    if not lista_de_texto(mlv) or not lista_de_texto(mkv) or mlv != man.get("lean_version") or mkv != man.get("lake_version"):
        return falha("toolchain do manifesto do kernel pinado pelo selo nao e LISTA nao vazia de texto (lean_version=%r, lake_version=%r) (N1m)" % (mlv, mkv))
    tc = k["toolchain"]
    if not isinstance(tc, dict) or not lista_de_texto(tc.get("lean_version")) or not lista_de_texto(tc.get("lake_version")):
        return falha("toolchain do recibo exige {lean_version: [..], lake_version: [..]} como LISTA nao vazia de texto (N1m): %r" % (tc,))
    if tc["lean_version"] != mlv or tc["lake_version"] != mkv:
        return falha("toolchain do build %r != a do manifesto pinado pelo selo (%r, %r)" % (tc, mlv, mkv))
    st = man.get("statuses") or {}
    falsos = [s for s in KERNEL_STATUSES_EXIGIDOS if st.get(s) is not True]
    if falsos:
        return falha("statuses do manifesto do kernel nao verdadeiros: %s" % falsos)
    ar = man.get("axiom_report")
    if not isinstance(ar, dict) or not ar:
        return falha("manifesto do kernel sem axiom_report")
    fora_trio = [nome for nome, lst in ar.items() if not isinstance(lst, list) or not set(lst) <= AXIOMAS_TRIO]
    if fora_trio:
        return falha("%d entrada(s) do axiom_report fora do trio (ex.: %s)" % (len(fora_trio), fora_trio[0]))
    ff = man.get("formal_files_sha256") or {}
    arvore = Path(str(k["arvore"]))
    if not arvore.is_absolute() or not arvore.is_dir():
        return falha("arvore do build ausente ou nao absoluta: %s" % arvore)
    itens = []
    for campo, rel_esp in (("raiz", "TGLExt.lean"), ("audit", "TGL/Audit.lean")):
        r = k[campo]
        if not isinstance(r, dict) or r.get("path") != rel_esp or not _hex64(r.get("sha256_antes")) or not _hex64(r.get("sha256_depois")):
            return falha("%s exige {path=%r, sha256_antes, sha256_depois}" % (campo, rel_esp))
        itens.append((campo, rel_esp, r["sha256_depois"].lower()))
    pedras = k["pedras"]
    if sem_pedra:
        if not isinstance(pedras, list) or pedras:
            return falha("o contrato %s e o da versao SEM pedra nova: pedras tem de ser a lista VAZIA (veio %r); versao com pedra usa %s ou %s (R3.6)"
                         % (KERNEL_CONTRATO_R3_6, pedras, KERNEL_CONTRATO_R3_2, KERNEL_CONTRATO))
        if "modulos_de_auditoria" in k:
            return falha("o contrato %s nao tem modulos_de_auditoria (sem pedra nao ha modulo a auditar); a chave esta presente (R3.6)" % KERNEL_CONTRATO_R3_6)
        for campo in ("raiz", "audit"):
            if k[campo]["sha256_antes"].lower() != k[campo]["sha256_depois"].lower():
                return falha("versao sem pedra nova: %s.sha256_antes %s != sha256_depois %s (a raiz e o Audit nao mudaram) (R3.6)"
                             % (campo, k[campo]["sha256_antes"][:16], k[campo]["sha256_depois"][:16]))
    elif not isinstance(pedras, list) or not pedras:
        return falha("pedras vazias")
    vistos = set()
    for p in pedras:
        if not isinstance(p, dict) or not isinstance(p.get("path"), str) or not _hex64(p.get("sha256")):
            return falha("pedra exige {path, sha256, declaracoes}: %r" % (p,))
        if not (p["path"].startswith("TGLExt/") and p["path"].endswith(".lean")) or p["path"] in vistos:
            return falha("pedra com caminho invalido ou repetido: %r" % p["path"])
        vistos.add(p["path"])
        itens.append(("pedra", p["path"], p["sha256"].lower()))
    # R3.4 (M): os modulos de auditoria (so run_cmd/#print/import) sao listados pelo recibo, no contrato R3_4, e tem de ser pedras do recibo
    aud = k.get("modulos_de_auditoria")
    aud_set, auditorias = set(), {}
    if aud is not None:
        if k["contrato"] not in (KERNEL_CONTRATO, KERNEL_CONTRATO_R3_7, KERNEL_CONTRATO_R3_8):
            return falha("modulos_de_auditoria so existe no contrato %s e no %s, que o herda (o recibo e %s) (R3.4; R3.7)" % (KERNEL_CONTRATO, KERNEL_CONTRATO_R3_7, k["contrato"]))
        if not lista_de_texto(aud) or len(set(aud)) != len(aud):
            return falha("MODULOS_DE_AUDITORIA_INVALIDOS: modulos_de_auditoria exige lista nao vazia de caminhos de pedras, sem repeticao (R3.4)")
        fora_das_pedras = sorted(set(aud) - vistos)
        if fora_das_pedras:
            return falha("MODULO_DE_AUDITORIA_FORA_DAS_PEDRAS: %s nao e pedra do recibo (R3.4)" % fora_das_pedras[:3])
        aud_set = set(aud)
    # R31-6 (R3.2): a decisao X19 do CRITERIOS pinado cruzada com as pedras do recibo: "sim" <=> a pedra LightNetStandardWedgeDataBGL.lean
    x19 = criterios.get("x19")
    tem_x19 = sorted(c for c in vistos if Path(c).name == X19_PEDRA)
    if x19 not in CRITERIOS_X19:
        return falha("X19_NAO_CONFERE_COM_AS_PEDRAS: x19=%r no CRITERIOS (exigido 'sim' ou 'nao')" % (x19,))
    if x19 == "sim" and not tem_x19:
        return falha("X19_NAO_CONFERE_COM_AS_PEDRAS: o CRITERIOS pinado diz x19='sim' e nenhuma pedra do recibo e %s (R31-6)" % X19_PEDRA)
    if x19 == "nao" and tem_x19:
        return falha("X19_NAO_CONFERE_COM_AS_PEDRAS: o CRITERIOS pinado diz x19='nao' e o recibo traz a pedra %s (R31-6)" % tem_x19)
    fontes = {}
    for campo, rel, sha in itens:
        if str(ff.get(rel) or "").lower() != sha:
            return falha("%s %s: recibo %s != formal_files_sha256 do manifesto pinado pelo selo %s" % (campo, rel, sha[:16], str(ff.get(rel))[:16]))
        try:
            fp = relativo_seguro(rel, arvore)
        except Recusa as exc:
            return falha("%s %s: %s" % (campo, rel, exc))
        if not fp.is_file():
            return falha("%s %s ausente na arvore %s" % (campo, rel, arvore))
        fb = fp.read_bytes()
        if sha256(fb) != sha:
            return falha("%s %s: o arquivo na arvore mudou depois do recibo" % (campo, rel))
        try:
            fontes[rel] = fb.decode("utf-8-sig")
            if t17_v417:
                t17_raw[rel] = fb
        except UnicodeDecodeError as exc:
            return falha("%s %s: a fonte nao e UTF-8 (%s)" % (campo, rel, exc))
    # R31-4 (R3.2): o build log tem de ser o de um lake build que compilou as pedras: uma linha de job do lake (Built/Replayed) para cada pedra
    # listada, para a raiz (TGLExt) e para o Audit (TGL.Audit), e a linha final "Build completed successfully"
    jobs = set(RE_LAKE_JOB.findall(logs["build_full_log"]))
    exig_mod = ["TGLExt", "TGL.Audit"] + [p["path"][:-len(".lean")].replace("/", ".") for p in pedras]
    if sem_pedra:
        # R3.6: nada foi compilado, o lake nao imprime linha de job para a raiz reproduzida sem saida: so o job do TGL.Audit (que roda o #print axioms) e a linha final
        exig_mod = ["TGL.Audit"]
    sem_job = [m_ for m_ in exig_mod if m_ not in jobs]
    if sem_job:
        return falha("LOG_DE_BUILD_IMPLAUSIVEL: o build log nao tem a linha de job do lake (Built/Replayed) de %s (R31-4: exigida para cada pedra, a raiz e o Audit; "
                     "%d linha(s) de job no log)" % (sem_job[:5], len(jobs)))
    if not RE_LAKE_FIM.search(logs["build_full_log"]):
        return falha("LOG_DE_BUILD_IMPLAUSIVEL: o build log nao tem a linha final 'Build completed successfully' do lake (R31-4)")
    # 12-ter item 3 (R3.2): a varredura de tokens proibidos foi RECURSIVA (inclui TGLExt/O16): o recibo diz quantos .lean varreu e o B(n) reconta
    vt = k["varredura_tokens"]
    if not isinstance(vt, dict) or vt.get("recursiva") is not True or type(vt.get("arquivos_lean")) is not int or type(vt.get("arquivos_lean_em_TGLExt_O16")) is not int:
        return falha("TOKENS_VARREDURA_NAO_RECURSIVA: varredura_tokens exige {recursiva: true, arquivos_lean: int, arquivos_lean_em_TGLExt_O16: int} (plano 12-ter item 3): %r" % (vt,))
    n_lean, n_o16, links = contar_lean_recursivo(arvore)
    if links:
        return falha("ARVORE_COM_JUNCAO_OU_LINK: %s (a arvore do build nao pode ter juncao nem link: a varredura nao os segue)" % links[:5])
    if vt["arquivos_lean"] != n_lean or vt["arquivos_lean_em_TGLExt_O16"] != n_o16:
        return falha("TOKENS_VARREDURA_NAO_RECURSIVA: o recibo diz %d .lean (%d em TGLExt/O16) e a arvore tem %d (%d em TGLExt/O16), contados recursivamente pelo B(n) "
                     "(plano 12-ter item 3)" % (vt["arquivos_lean"], vt["arquivos_lean_em_TGLExt_O16"], n_lean, n_o16))
    # A2 (R3.1) + R31-4 (R3.2): o log do Audit tem de cobrir os #print axioms do Audit.lean PINADO (o sha ja conferido acima) por NOME de declaracao
    # distinto: linhas repetidas nao contam duas vezes, e todo nome impresso pelo Audit.lean aparece no log
    n_print = len(RE_PRINT_AXIOMS.findall(fontes["TGL/Audit.lean"]))
    if n_print == 0:
        return falha("o Audit.lean pinado nao tem nenhum #print axioms")
    nomes_print = {x.lstrip("@") for x in RE_PRINT_AXIOMS_NOME.findall(fontes["TGL/Audit.lean"])}
    decl_log_n = {x.lstrip("@") for x in decl_log}
    if len(decl_log_n) < len(nomes_print):
        return falha("o log do Audit tem %d declaracao(oes) DISTINTA(S) (%d linha(s) de axiomas) e o Audit.lean pinado tem %d #print axioms distintos (A2/R31-4: "
                     "LOG_DO_AUDIT_CURTO; truncado, repetido ou de outro Audit)" % (len(decl_log_n), n_ax + n_sem_ax, len(nomes_print)))
    faltam_no_log = sorted(nomes_print - decl_log_n)
    if faltam_no_log:
        return falha("LOG_DO_AUDIT_CURTO: %d declaracao(oes) do #print axioms do Audit.lean pinado nao aparece(m) no log do Audit (ex.: %s) (R31-4)"
                     % (len(faltam_no_log), faltam_no_log[:3]))
    # N1k (R3.1): cada declaracao de cada pedra tem entrada no axiom_report, linha no log do Audit e nome na fonte da pedra
    t17_external = set()
    if t17_v417:
        try:
            t17_external, t17_sources, t17_summary = _t17_verify(
                nos_info, k, ff, t17_raw, t17_captures, vistos, aud_set)
        except (Recusa, OSError, ValueError, TypeError, KeyError, IndexError, SyntaxError,
                AttributeError, OverflowError, RecursionError, subprocess.SubprocessError) as exc:
            return falha("T17_R3_8: %s" % exc)
    n_decl = 0
    for p in pedras:
        dl = p.get("declaracoes")
        if p["path"] in t17_external:
            if dl != []:
                return falha("T17_EXTERNAL_CLAIM: " + p["path"])
            continue
        if p["path"] in aud_set:
            # R3.4 (M): o modulo de auditoria nao tem declaracoes (se as tivesse, seria pedra comum: ambiguidade recusada); a fonte so tem comandos de auditoria
            if dl not in (None, []):
                return falha("MODULO_DE_AUDITORIA_COM_DECLARACOES: %s esta em modulos_de_auditoria e traz declaracoes %s; um modulo de auditoria nao declara nada (R3.4)" % (p["path"], dl))
            av = auditar_fonte_de_auditoria(fontes[p["path"]])
            if not av["ok"]:
                return falha("MODULO_DE_AUDITORIA_FORA_DA_LISTA_DE_COMANDOS: %s: %s (R3.4)" % (p["path"], av["motivo"]))
            auditorias[p["path"]] = av["contagem"]
            continue
        if not lista_de_texto(dl) or len(set(dl)) != len(dl):
            return falha("pedra %s exige declaracoes: lista nao vazia e sem repeticao dos nomes que o Audit imprime (N1k)" % p["path"])
        for d in dl:
            if t17_v417 and t17_sources.get(d) != p["path"]:
                return falha("T17_HOUSE_SOURCE: " + d)
            if d not in ar:
                return falha("pedra %s: a declaracao %s nao tem entrada no axiom_report do manifesto pinado pelo selo (N1k)" % (p["path"], d))
            if d not in decl_log:
                return falha("pedra %s: a declaracao %s nao foi impressa no log do Audit (N1k)" % (p["path"], d))
            curto = d.split(".")[-1].strip("\u00ab\u00bb")
            if not curto or not re.search(r"(?<![\w'.])" + re.escape(curto) + r"(?![\w'])", fontes[p["path"]]):
                return falha("pedra %s: a declaracao %s nao e nomeada na fonte da pedra (N1k)" % (p["path"], d))
            n_decl += 1
    # (e) o ANTES e a impressao do kernel do Nos
    imp = k["nos_kernel_impressao"]
    if not isinstance(imp, dict) or not _hex64(imp.get("antes")) or not _hex64(imp.get("depois")):
        return falha("nos_kernel_impressao exige {antes, depois} sha256")
    if imp["antes"].lower() != imp["depois"].lower():
        return falha("a impressao do kernel do Nos mudou durante a etapa 2 (antes %s, depois %s)" % (imp["antes"][:16], imp["depois"][:16]))
    nota_antes = None
    if recibo_pre_selo:
        ka = recibo_pre_selo.get("kernel_anterior") or {}
        for nome, val, esp in (("raiz.sha256_antes", k["raiz"]["sha256_antes"], ka.get("raiz_sha256")),
                               ("audit.sha256_antes", k["audit"]["sha256_antes"], ka.get("audit_sha256")),
                               ("nos_kernel_impressao.antes", imp["antes"], ka.get("impressao_formal"))):
            if str(val).lower() != str(esp).lower():
                return falha("%s %s != o kernel anterior do recibo pre-selo %s" % (nome, str(val)[:16], str(esp)[:16]))
    elif not sandbox:
        return falha("sem recibo pre-selo o ANTES nao e conferivel")
    else:
        nota_antes = "ANTES nao cruzado com recibo pre-selo (sandbox); a impressao de formal_files_antes foi cruzada com nos_kernel_impressao.antes"
    # N1l (R3.1): o conjunto de pedras do recibo cobre EXATAMENTE os arquivos formais novos ou mudados do manifesto pinado pelo selo
    fa = k["formal_files_antes"]
    if not isinstance(fa, dict) or not fa or not all(isinstance(c, str) and _hex64(v) for c, v in fa.items()):
        return falha("formal_files_antes exige o mapa {caminho relativo: sha256} do kernel ANTES (N1l)")
    if impressao_formal(fa) != imp["antes"].lower():
        return falha("a impressao de formal_files_antes %s != nos_kernel_impressao.antes %s (N1l)" % (impressao_formal(fa)[:16], imp["antes"][:16]))
    if str(fa.get("TGLExt.lean") or "").lower() != k["raiz"]["sha256_antes"].lower() or str(fa.get("TGL/Audit.lean") or "").lower() != k["audit"]["sha256_antes"].lower():
        return falha("formal_files_antes nao traz a raiz e o Audit do ANTES declarado (N1l)")
    removidos = sorted(set(fa) - set(ff))
    if removidos and not residuo:
        return falha("%d arquivo(s) formal(is) do ANTES ausente(s) no manifesto pinado pelo selo (ex.: %s): remocao nao e pedra (N1l)" % (len(removidos), removidos[0]))
    # R3.7: no contrato do residuo os removidos sao EXATAMENTE os declarados, e cada um e conferido aqui (nada da declaracao passa sem conferencia)
    residuo_info = None
    if residuo:
        try:
            residuo_info = conferir_residuo_fora_do_manifesto(k["residuo_fora_do_manifesto"], removidos, fa, ff, arvore, nos_info)
        except Recusa as exc:
            return falha("%s (N1l, R3.7)" % exc)
    mudados = {c for c in ff if str(ff[c]).lower() != str(fa.get(c) or "").lower()} - {"TGLExt.lean", "TGL/Audit.lean"}
    fora_tglext = sorted(c for c in mudados if not (c.startswith("TGLExt/") and c.endswith(".lean")))
    if fora_tglext:
        return falha("arquivo(s) formal(is) novo(s) ou mudado(s) fora de TGLExt/ no manifesto pinado pelo selo: %s (N1l)" % fora_tglext[:5])
    nao_listadas = sorted(mudados - vistos)
    if nao_listadas:
        return falha("pedra(s) selada(s) nova(s) ou mudada(s) NAO listada(s) no recibo: %s (N1l)" % nao_listadas[:5])
    nao_novas = sorted(vistos - mudados)
    if nao_novas:
        return falha("pedra(s) do recibo que nao sao novas nem mudadas no manifesto pinado pelo selo: %s (N1l)" % nao_novas[:5])
    # R3.6: na versao sem pedra nova, a afirmacao POSITIVA: o manifesto do kernel que o selo pina E o kernel anterior, arquivo a arquivo (a impressao e a mesma)
    if sem_pedra and impressao_formal(ff) != imp["depois"].lower():
        return falha("versao sem pedra nova: a impressao do manifesto do kernel pinado pelo selo %s != nos_kernel_impressao.depois %s: o kernel NAO e o anterior (N1l, R3.6)"
                     % (impressao_formal(ff)[:16], imp["depois"][:16]))
    # (f) os criterios: MEDIDO do recibo contra o ESPERADO pinado (A3)
    cr = k["criterios"]
    if not isinstance(cr, dict):
        return falha("criterios nao e objeto")
    for nome in KERNEL_CRITERIOS_EXIGIDOS:
        c = cr.get(nome)
        if not isinstance(c, dict) or "medido" not in c:
            return falha("criterio %s ausente ou sem {medido}" % nome)
        if "esperado" in c:
            return falha("criterio %s: o recibo traz esperado PROPRIO (%r); os esperados vem do CRITERIOS pinado pela cadeia (A3: CRITERIO_AUTODECLARADO)" % (nome, c["esperado"]))
        if set(c) != {"medido"}:
            return falha("criterio %s: chaves %s (so 'medido' e admitida)" % (nome, sorted(c)))
        esp = criterios["esperados"][nome]
        if type(c["medido"]) is not type(esp) or c["medido"] != esp:
            return falha("criterio %s: medido %r != esperado %r do CRITERIOS pinado %s" % (nome, c["medido"], esp, str(criterios.get("sha256"))[:16]))
    sobra = sorted(set(cr) - set(KERNEL_CRITERIOS_EXIGIDOS))
    if sobra:
        return falha("criterios fora do contrato: %s" % sobra)
    pino.update(contrato=k["contrato"], logs=dict(sorry_contados=n_sorry, erros_contados=n_erros, linhas_de_axiomas=n_ax + n_sem_ax,
                                                     print_axioms_no_audit_pinado=n_print, axiomas_no_log=sorted(ax_log), codificacao=codif,
                                                     print_axioms_distintos_no_audit_pinado=len(nomes_print), declaracoes_distintas_no_log=len(decl_log_n),
                                                     sorry_por_forma={c: p_ for c, (_, p_) in sorry_por_log.items()},
                                                     formas_de_busca="normalizado; branco colapsado; escapes JSON decodificados (R31-5)",
                                                     jobs_do_lake_no_build_log=len(jobs), modulos_exigidos_no_build_log=exig_mod,
                                                     normalizacao="BOM UTF-16/UTF-8; UTF-8 estrito; CR -> LF; sem ANSI; sem controle; NFKC; sem Cf"),
                varredura_tokens=dict(recursiva=True, arquivos_lean=n_lean, arquivos_lean_em_TGLExt_O16=n_o16, recontado_pelo_bn=True),
                manifesto_do_kernel=dict(sha256=kinfo.get("sha256"), statuses_exigidos=list(KERNEL_STATUSES_EXIGIDOS), toolchain=dict(lean_version=mlv, lake_version=mkv)),
                n_pedras=len(pedras), n_declaracoes_das_pedras=n_decl, pedras_cobrem_o_diff_formal=True,
                modulos_de_auditoria=dict(lista=sorted(aud_set), n=len(aud_set), fontes_conferidas_por_script=True, contagem_de_comandos=auditorias,
                                          limite="o corpo do run_cmd e codigo executado na compilacao: o script confere os comandos de topo e um vocabulario FECHADO de permissao no corpo (R3.5); nao prova a inocuidade semantica do corpo"),
                criterios=dict(path=criterios.get("path"), sha256=criterios.get("sha256"), x19=criterios.get("x19")),
                antes=nota_antes or "cruzado com o recibo pre-selo", versao_sem_pedra_nova=sem_pedra)
    if t17_v417:
        pino["terceiros"] = t17_summary
    if residuo_info is not None:
        pino.update(residuo_fora_do_manifesto=residuo_info)
    if sem_pedra:
        pino.update(kernel_igual_ao_anterior=dict(impressao_formal=impressao_formal(ff), n_arquivos_formais=len(ff), nos_kernel_impressao_depois=imp["depois"].lower(),
                                                  formal_files_antes_igual_ao_manifesto_pinado=True))
        return True, "recibo do kernel %s (%s): versao=%s rc=0 sorry=0 erros=0 (recontados nos logs normalizados); VERSAO SEM PEDRA NOVA (R3.6): pedras vazias, sem modulos de auditoria, raiz e Audit com antes == depois; o kernel e o ANTERIOR: a impressao formal do manifesto %s pinado pelo selo (%s, %d arquivos formais) == nos_kernel_impressao == formal_files_antes, e raiz e Audit == o manifesto e re-hasheados na arvore; build log com o job do lake do TGL.Audit e a linha final (a raiz nao foi compilada: sem job exigido); log do Audit cobre os %d #print axioms distintos por nome; varredura de tokens recursiva (%d .lean, %d em TGLExt/O16) recontada; criterios == CRITERIOS %s (x19=%s); statuses e axiomas no trio; %s" % (
            pino["sha256"][:16], k["contrato"], versao, str(kinfo.get("sha256"))[:16], impressao_formal(ff)[:16], len(ff), len(nomes_print), n_lean, n_o16, str(criterios.get("sha256"))[:16],
            criterios.get("x19"), pino["antes"]), pino
    return True, "recibo do kernel %s (%s): versao=%s rc=0 sorry=0 erros=0 (recontados nos logs normalizados); %d pedras (%d declaracoes no axiom_report, no log e na fonte; %d modulo(s) de auditoria sem declaracoes, fonte conferida por script) + raiz + Audit == manifesto do kernel %s pinado pelo selo e re-hasheados; pedras == diff formal; build log com os jobs do lake das pedras, da raiz e do Audit; log do Audit cobre os %d #print axioms distintos por nome; varredura de tokens recursiva (%d .lean, %d em TGLExt/O16) recontada; criterios == CRITERIOS %s (x19=%s, cruzada com as pedras); statuses e axiomas no trio; %s" % (
        pino["sha256"][:16], k["contrato"], versao, len(pedras) - len(aud_set), n_decl, len(aud_set), str(kinfo.get("sha256"))[:16], len(nomes_print), n_lean, n_o16, str(criterios.get("sha256"))[:16],
        criterios.get("x19"), pino["antes"]) + ("; %s" % residuo_info["frase_longa"] if residuo_info is not None else ""), pino


def _arquivo_executado_e_pinado(arg, fontes_ok, candidate, copias_dst):
    """A3: todo .py que o comando executa ou passa como script tem de ser (a) uma fonte pinada deste teste (mesmo arquivo por
    identidade) ou (b) um arquivo da copia de ensaio (candidate, conferido pino a pino) ou uma copia conferida da bateria.
    R3: argumento relativo nao e admitido (o cwd e uma pasta vazia nova)."""
    p = Path(arg)
    if not p.is_absolute():
        return False
    try:
        pc = caminho_canonico(p)
    except Recusa:
        return False
    for f in fontes_ok:
        if mesmo_no(pc, f["path"]):
            return True
    if dentro_de(pc, candidate):
        return True
    for d in copias_dst:
        if mesmo_no(pc, d):
            return True
    return False


def montar_comando(cmd_bat, ctx, fontes, copias_dst):
    """N16: a gramatica FECHADA: ["{py}", opcoes de OPCOES_PY_ADMITIDAS/OPCOES_PY_COM_VALOR, <script .py absoluto e pinado>, args...].
    -c, -m, -I, -S, zip, pasta com __main__ e .py relativo sao recusados. N5: o esboco poe FLAGS_ISOLAMENTO (-E -P) logo depois do
    interpretador. Devolve (comando da bateria substituido, comando executado, script)."""
    if not isinstance(cmd_bat, list) or not cmd_bat or cmd_bat[0] != "{py}":
        raise Recusa("COMANDO_FORMA_NAO_ADMITIDA: o comando tem de comecar por {py}")
    sub = [str(x) for x in _subst(cmd_bat, ctx, fontes)]
    i, opts = 1, []
    while i < len(sub) and sub[i].startswith("-"):
        o = sub[i]
        if o in OPCOES_PY_ADMITIDAS:
            opts.append(o)
            i += 1
        elif o in OPCOES_PY_COM_VALOR and i + 1 < len(sub) and sub[i + 1] in OPCOES_PY_COM_VALOR[o]:
            opts += [o, sub[i + 1]]
            i += 2
        else:
            raise Recusa("COMANDO_FORMA_NAO_ADMITIDA: opcao %r (so -B e -X utf8; -c, -m, -I, -S e as demais sao recusadas)" % o)
    if i >= len(sub):
        raise Recusa("COMANDO_FORMA_NAO_ADMITIDA: sem script")
    script = sub[i]
    if not script.lower().endswith(".py"):
        raise Recusa("COMANDO_FORMA_NAO_ADMITIDA: o alvo %r nao e um .py (zip, pasta com __main__ e modulo sao recusados)" % script)
    sp = Path(script)
    if not sp.is_absolute() or not sp.is_file():
        raise Recusa("COMANDO_EXECUTA_ARQUIVO_NAO_PINADO: %r nao e arquivo absoluto existente" % script)
    nao_pinados = [a for a in [script] + [x for x in sub[i + 1:] if x.lower().endswith(".py")]
                   if _arquivo_executado_e_pinado(a, fontes, ctx["candidate"], copias_dst) is not True]
    if nao_pinados:
        raise Recusa("COMANDO_EXECUTA_ARQUIVO_NAO_PINADO: %s" % nao_pinados)
    # A4 (R3.1): o filho roda o LANCADOR pinado (sha no recibo), que poe o site do usuario como caminho e executa o script pinado
    if not ctx.get("_lancador"):
        raise Recusa("LANCADOR_AUSENTE: o isolamento A4 nao foi preparado")
    final = [sys.executable, *FLAGS_ISOLAMENTO, *opts, str(ctx["_lancador"]), str(ctx.get("_site_usuario") or "-"), script, *sub[i + 1:]]
    return sub, final, sp


_SOMBREAVEIS = None


def sombreaveis():
    """N5: os nomes de modulo que um arquivo ao lado de uma fonte pinada SOMBREARIA: a biblioteca padrao, os embutidos,
    sitecustomize/usercustomize e os modulos de topo dos site-packages (sistema e usuario), listados SEM importar nada."""
    global _SOMBREAVEIS
    if _SOMBREAVEIS is None:
        nomes = set(sys.stdlib_module_names) | set(sys.builtin_module_names) | {"sitecustomize", "usercustomize", "__main__"}
        dirs = list(site.getsitepackages()) if hasattr(site, "getsitepackages") else []
        # R3.2: sob -I o site.ENABLE_USER_SITE e False no processo do esboco, mas os testes RECEBEM o site do usuario (pelo lancador, como
        # caminho): os modulos dele continuam sombreaveis. Entram o site achado pela pasta conhecida do Windows e o do APPDATA herdado.
        # (Achado pelo controle N5_modulo_sombra_ao_lado_da_fonte na 1a rodada da R3.2: o numpy.py ao lado da fonte deixara de ser visto.)
        try:
            su_real = site_do_usuario_real()
            if su_real:
                dirs.append(su_real)
        except Exception:
            pass
        try:
            dirs.append(site.getusersitepackages())
        except Exception:
            pass
        for d in dirs:
            if os.path.isdir(d):
                nomes |= {m.name for m in pkgutil.iter_modules([d])}
        _SOMBREAVEIS = frozenset(nomes)
    return _SOMBREAVEIS


def _nome_de_modulo(entry):
    nome = entry.name
    try:
        if entry.is_symlink() or entry.is_junction():
            return nome.split(".")[0]
        if entry.is_dir(follow_symlinks=False):
            return nome if any(os.path.exists(os.path.join(entry.path, "__init__" + s)) for s in SUFIXOS_IMPORTAVEIS) else None
    except OSError:
        return nome.split(".")[0]
    for s in SUFIXOS_IMPORTAVEIS:
        if nome.lower().endswith(s.lower()):
            return nome[:-len(s)].split(".")[0]
    return None


def modulos_sombra(dirs, admitidos):
    """N5: arquivos ou pacotes ao lado de fonte pinada (ou do script executado) cujo nome de modulo sombreia a biblioteca padrao ou
    um site-packages, e que nao sao eles mesmos fonte pinada nem copia conferida."""
    achados, nomes = [], sombreaveis()
    for d in sorted({str(x) for x in dirs}):
        if not os.path.isdir(d):
            continue
        with os.scandir(d) as it:
            for e in it:
                mod = _nome_de_modulo(e)
                if mod and mod in nomes and not any(mesmo_no(e.path, a) for a in admitidos):
                    achados.append(e.path)
    return achados


def ambiente_limpo(appdata=None, site_usuario=None):
    """N5: o ambiente dos testes sem NENHUMA variavel PYTHON* herdada (PYTHONPATH, PYTHONHOME, PYTHONSTARTUP, PYTHONUSERBASE...);
    -E ja as ignora no filho, e a limpeza protege os netos (testes que chamam sys.executable).
    A4 (R3.1): APPDATA aponta uma pasta VAZIA nova do sandbox (o site do usuario de quem herdasse o APPDATA nao existe); os netos
    recebem PYTHONNOUSERSITE=1 (o -s deles) e, como unico PYTHON* posto pelo esboco alem dos dois de sempre, PYTHONPATH = o site do
    usuario achado pela pasta conhecida do Windows: entra como CAMINHO, sem .pth e sem usercustomize."""
    env = {k: v for k, v in os.environ.items() if not k.upper().startswith("PYTHON")}
    env.update(PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8")
    if appdata is not None:
        env["APPDATA"] = str(appdata)
        env["PYTHONNOUSERSITE"] = "1"
        if site_usuario:
            env["PYTHONPATH"] = str(site_usuario)
    return env


def pasta_appdata_conhecida():
    """A4 (R3.1): a pasta Roaming do perfil pela API de pastas conhecidas do Windows (SHGetKnownFolderPath, FOLDERID_RoamingAppData),
    NAO pela variavel APPDATA herdada (que um atacante pode apontar para um site com .pth e usercustomize). None fora do Windows."""
    if os.name != "nt":
        return None
    import ctypes
    import uuid
    from ctypes import wintypes

    class _GUID(ctypes.Structure):
        _fields_ = [("Data1", wintypes.DWORD), ("Data2", wintypes.WORD), ("Data3", wintypes.WORD), ("Data4", ctypes.c_ubyte * 8)]
    u = uuid.UUID("{3EB685DB-65F9-4CF6-A03A-E3EF65729F3D}")
    g = _GUID(u.fields[0], u.fields[1], u.fields[2], (ctypes.c_ubyte * 8).from_buffer_copy(u.bytes[8:]))
    p = ctypes.c_wchar_p()
    hr = ctypes.windll.shell32.SHGetKnownFolderPath(ctypes.byref(g), 0, None, ctypes.byref(p))
    try:
        return p.value if hr == 0 else None
    finally:
        ctypes.windll.ole32.CoTaskMemFree(p)


def site_do_usuario_real():
    base = pasta_appdata_conhecida()
    if not base:
        return None
    ver = sys.winver.replace(".", "") if hasattr(sys, "winver") else "%d%d" % sys.version_info[:2]
    return os.path.join(base, "Python", "Python" + ver, "site-packages")


def _pin_arquivo(p):
    b = Path(p).read_bytes()
    return dict(path=str(p), bytes=len(b), sha256=sha256(b))


def preparar_isolamento(*args, **kwargs):
    raise Recusa("READ_ONLY_PROFILE")


def rodar_bateria(*args, **kwargs):
    raise Recusa("READ_ONLY_PROFILE")


# ---------------------------------------------------------------- 7. servico, aplicacao
def servico_responde(*args, **kwargs):
    raise Recusa("READ_ONLY_PROFILE")


def reverter_aplicacao(*args, **kwargs):
    raise Recusa("READ_ONLY_PROFILE")


def aplicar_na_bancada(*args, **kwargs):
    raise Recusa("READ_ONLY_PROFILE")


VARIAVEIS_INJETAVEIS = ("PYTHONPATH", "PYTHONHOME", "PYTHONSTARTUP", "PYTHONUSERBASE", "PYTHONPLATLIBDIR", "PYTHONEXECUTABLE", "PYTHONINSPECT")


def guardar_saida(saida, bancada, nos_dir, versao, bateria_p, fase="pos_selo"):
    """A5/N8: --saida so sob as raizes ESTREITAS (raizes_saida(versao) e C:/t/vb*), nunca sob a producao, o Nos, a propria Bancada,
    a pasta do esboco ou a pasta de qualquer fonte/copia da bateria. So le; nada grava. Devolve o nome da raiz admitida."""
    if PRODUCAO.exists() and dentro_de(saida, PRODUCAO):
        raise Recusa("SAIDA_NA_PRODUCAO: " + str(saida))
    if NOS_PADRAO.exists() and dentro_de(saida, NOS_PADRAO):
        raise Recusa("SAIDA_NO_NOS: " + str(saida))
    if dentro_de(saida, bancada):
        raise Recusa("SAIDA_DENTRO_DA_BANCADA: " + str(saida))
    if nos_dir.exists() and dentro_de(saida, nos_dir):
        raise Recusa("SAIDA_NO_NOS: " + str(saida))
    proibidas = {AQUI, Path(bateria_p).parent}
    try:
        bj = json.loads(Path(bateria_p).read_bytes())
        for t in bj.get("testes") or []:
            for f in t.get("fontes") or []:
                if Path(str(f.get("path"))).is_absolute():
                    proibidas.add(Path(f["path"]).parent)
        for c in bj.get("copias") or []:
            if Path(str(c.get("de"))).is_absolute():
                proibidas.add(Path(c["de"]).parent)
    except (OSError, ValueError, AttributeError, TypeError):
        pass   # a bateria ilegivel e recusada na carga, com recibo; aqui so se protegem as pastas que se consegue ler
    for d in sorted(proibidas, key=str):
        if d.exists() and dentro_de(saida, d):
            raise Recusa("SAIDA_NA_PASTA_DE_FONTES: %s esta sob %s (pasta do esboco ou de fonte/copia pinada da bateria)" % (saida, d))
    for r in raizes_saida(versao, fase):    # a raiz pode ainda nao existir (a cadeia cria work/vNNN_bateria): a comparacao e por caminho canonico
        if dentro_de(saida, r):
            return str(r)
    sc = caminho_canonico(saida)
    rs = caminho_canonico(RAIZ_SANDBOX) if RAIZ_SANDBOX.exists() else None
    if rs is not None and dentro_de(sc, rs) and not mesmo_no(sc, rs):
        primeiro = Path(os.path.relpath(sc, rs)).parts[0]
        if RE_SANDBOX_DIR.match(primeiro):
            return str(rs / primeiro)
    raise Recusa("SAIDA_FORA_DAS_RAIZES_PERMITIDAS: %s (permitidas: %s; e C:/t/vb*)" % (saida, "; ".join(str(r) for r in raizes_saida(versao, fase))))


# ---------------------------------------------------------------- main

# R3.8 review profile. Fixed evidence only. No service, battery or production path.
_LOCK419 = "3a2306a9a86a4898483ef01409e38f3ba380acc5f7e5c353a530ee5adc758004"
_PROFILE419 = "B22_V415_V419_DOCUMENTARY_SANDBOX_R38"
_GROUP = "T12_T13_T14_ATRATOR"

def require419(condition, reason):
    if not condition:
        raise Recusa(reason)

def policy419(argv):
    required = ["--ensaio-tardio-v419", "--sandbox", "--modo", "ensaio"]
    require419(list(argv)==required, "OFF_BY_DEFAULT_OR_UNSUPPORTED_ARGUMENTS")

def files419():
    root=Path(__file__).resolve().parent
    def raw(p):
        require419(p.resolve()==p and not p.is_symlink() and p.stat().st_nlink==1, "ALIAS")
        return p.read_bytes()
    lock=raw(root/"LOCK.json")
    require419(sha256(lock)==_LOCK419, "INDEX_HASH")
    pins=json_estrito(lock)
    data={}
    folder=root/"fixture"
    require419(folder.resolve()==folder and {p.name for p in folder.iterdir()}==set(pins),"FIXTURE_SET")
    for name,pin in pins.items():
        require419(Path(name).name==name and name not in (".",".."),"NAME")
        buf=raw(folder/name)
        require419(len(buf)==pin["bytes"] and sha256(buf)==pin["sha256"],"INPUT_HASH "+name)
        data[name]=buf
    return data

def documents419(data):
    return {k:json_estrito(v) for k,v in data.items() if k.endswith((".json","_selo","_kernel_manifesto","_core","_archive","_copy"))}

def validate419(doc, data):
    # Never trust historical filesystem paths as instructions to open files.
    h=lambda name:sha256(data[name])
    def test(value,label):require419(value,label)
    base=doc["BASE_B22_BYTES.json"]
    B=base["canonical"]
    test(base["deployment_id"]=="B22-v415-20261126-R1" and B["version"]=="v415"
         and B["script"]["sha256"]==h("v415_um_py") and B["seal"]["sha256"]==h("v415_selo")
         and base["sincronizacao"]["kernel_manifesto_sha256"]==h("v415_kernel_manifesto"),"B22")
    sim=doc["base_copy.json"]
    candidate=doc["candidate.json"]
    test(set(base)==set(candidate)==set(sim) and base["contracts"]==sim["contracts"]==candidate["contracts"]
         and base["code"]==sim["code"] and len(candidate["code"])==len(base["code"])+1
         and all(x in candidate["code"] for x in base["code"])
         and len(sim["sources"])==len(base["sources"]) and sim["sources"]==candidate["sources"]
         and all(dict(x,path=y["path"])==y for x,y in zip(base["sources"],sim["sources"])),"B22_PRESERVATION")
    test(all(candidate[k]==base[k] for k in base if k not in {"deployment_id","created_utc","canonical","code","sources","sincronizacao"}),"TOP_KEYS")
    versions=["v415","v416","v417","v418","v419"]
    chain=doc["CADEIA_V415_V419.json"]
    links=chain["elos"]
    test(chain["contrato"]=="CADEIA_DE_SELOS_R3_4" and [e["versao"] for e in links]==versions and "substituido_na_instalacao_por" not in links[-1],"CHAIN_ORDER")
    for count,name in [(3,"pre418_chain.json"),(4,"CADEIA_V415_V418.json")]:
        prefix=links[:count]
        prefix[-1]={k:v for k,v in prefix[-1].items() if k!="substituido_na_instalacao_por"}
        test(doc[name]==dict(contrato=chain["contrato"],elos=prefix),"CHAIN_PREFIX")
    history=doc["HISTORICO.json"]
    test(history["chain"]["sha256"]==h("CADEIA_V415_V419.json") and history["versions"]==versions and len(history["history"])==4,"CHAIN_RECORD")
    for i,v in enumerate(versions):
        seal=doc[v+"_selo"]
        test(seal["um_version"]==v,"SEAL_VERSION")
        for field,f in [("um_py","um.py"),("kernel_manifesto","tgl_kernel_proof_manifest.json"),("selo",None)]:
            key=v+"_"+field
            test(links[i][field]["sha256"]==h(key) and links[i][field]["bytes"]==len(data[key])
                 and (not f or seal["sha256"][f]==h(key)),"SEALED_BYTES")
        if not i:continue
        before=versions[i-1]
        link=links[i-1]["substituido_na_instalacao_por"]
        record=doc[v+"_install.json"]
        hist=history["history"][i-1]
        test(link["versao"]==v==record["versao"]==hist["target"] and record["base"]==before
             and record["estado"]=="APLICADO" and record["ensaio"] is False
             and link["registro"]["sha256"]==h(v+"_install.json")==hist["installation"]["sha256"]
             and record["rodada"]["selo_sha256"]==h(v+"_selo") and record["candidato"]["um_py_sha256"]==h(v+"_um_py"),"INSTALL")
        for key,f in [("um_py","um.py"),("selo","um_absoluto_selo.json"),("kernel_manifesto","tgl_kernel_proof_manifest.json")]:
            bk=record["backups"][f]
            test(bk["sha256"]==h(before+"_"+key) and bk["bytes"]==len(data[before+"_"+key]),"OLD_BYTES")
            if key!="kernel_manifesto":
                test(link["backup_"+key]==dict(path=bk["backup"],bytes=bk["bytes"],sha256=bk["sha256"]),"BACKUP_BINDING")
        waiver=doc[v+"_waiver.json"]
        test(waiver["versao"]==v and waiver["schema"]=="iald.custodia.bn_dispensado/v1"
             and waiver["ordem_sha256"]==h(v+"_order.txt") and hist["publication_decision"]["sha256"]==h(v+"_waiver.json"),"WAIVER")
        p=record["pino_recibo_pre_selo"]
        test(p["ok"] is (v=="v418") and hist["pre"] is p["ok"],"PRE_HISTORY")
        if v!="v418":
            test(set(p)=={"path","ok","desvio_declarado"} and all(p["desvio_declarado"][k] for k in ("motivo","efeito")),"MISSING_DECLARATION")
        else:
            test(p["sha256"]==h("pre418_pin.json") and p["utilizavel"] is True,"PRE_PIN")
    pre=doc["pre418.json"]
    pp=doc["pre418_pin.json"]
    jump=pre["salto"]
    test(pp["sha256"]==h("pre418.json") and pp["utilizavel_como_recibo_pre_selo_do_B_n"] is True
         and pp["salto"]==jump and jump["proxima_a_selar"]=="v418"
         and jump["de"]["manifesto_da_bancada_sha256"]==h("BASE_B22_BYTES.json")
         and jump["cadeia"]["sha256"]==h("pre418_chain.json") and jump["ate"]["versao"]=="v417"
         and pre["versao_alvo"]=="v417" and pre["fase"]=="pre_selo" and pre["modo"]=="ensaio"
         and pre["sandbox"] is False and pre["producao"] is True and pre["recusa"] is None
         and pre["bateria_resultado"]["veredito"]=="BATERIA_PASSA"
         and [x["resultado"] for x in pre["bateria_resultado"]["testes"] if x["id"]==_GROUP]==["PASSA"],"PRE418_ONLY")
    pins=doc["PINOS_BN_v419.json"]
    test(pins["recibo_pre_selo"] is None and pins["evento_c1"] is None and pins["production_authorized"] is False
         and history["missing_pre_v419"]==doc["v419_install.json"]["pino_recibo_pre_selo"]
         and history["previous_eligible_for"]=="v418" and doc["PLANO_C1.json"]["preseal_for_v419"] is None,"NO_PRE419")
    for v in ("v418","v419"):
        test(doc[v+"_selo"]["sha256"]["um_absoluto.json"]==h(v+"_core"),"CORE")
    post=doc["post.json"]
    meta=candidate["sincronizacao"]
    test(post["sandbox"] is True and post["production"] is False and post["event"] is post["pre_seal_receipt"] is None
         and post["identity"]["canonical_manifest_sha256"]==h("candidate.json")
         and post["identity"]["ok"] is True and post["identity"]["canonical_version"]=="v419"
         and post["identity"]["deployment_id"]==candidate["deployment_id"] and candidate["deployment_id"].startswith("B23-v419-")
         and meta["recibo_pre_selo_sha256"] is meta["evento_c1"] is None and meta["modo"]=="ensaio"
         and meta["um_py_sha256"]==h("v419_um_py") and meta["selo_sha256"]==h("v419_selo")
         and doc["START.json"]["battery"]["sha256"]==h("suite.json") and doc["END.json"]["result"]["sha256"]==h("post.json"),"COPY_ONLY")
    suite=doc["suite.json"]
    tests=post["result"]["testes"]
    outcomes={x["id"]:x for x in tests}
    test(len(tests)==len(outcomes)==14 and post["result"]["veredito"]=="BATERIA_PASSA"
         and {x["id"]:x["sha256_do_teste"] for x in tests}==suite["testes_sha256"]=={x["id"]:sha_teste(x) for x in suite["testes"]}
         and all(x["resultado"]==("NAO_EXECUTADO" if x["id"]==_GROUP else "PASSA") for x in tests)
         and not outcomes[_GROUP].get("comando_executado"),"POST_GROUPS")
    kernel=doc["t17.json"]
    proof=doc["v419_kernel_manifesto"]
    old=doc["v418_kernel_manifesto"]["formal_files_sha256"]
    new=proof["formal_files_sha256"]
    t=outcomes["T17_LEAN_KERNEL"]["kernel_recibo"]
    test(t["sha256"]==h("t17.json")==pins["kernel_recibo"]["sha256"] and t["criterios"]["sha256"]==h("criteria.json")
         and t["manifesto_do_kernel"]["sha256"]==h("v419_kernel_manifesto")
         and t["pedras_cobrem_o_diff_formal"] is True and kernel["versao"]=="v419"
         and kernel["formal_files_antes"]==old and kernel["nos_kernel_impressao"]["antes"]==impressao_formal(old)==kernel["nos_kernel_impressao"]["depois"]
         and kernel["rc"]==kernel["sorry"]==kernel["erros"]==0 and all(kernel["criterios"][key]["medido"]==val for key,val in doc["criteria.json"]["esperados"].items()),"T17")
    added=set(new)-set(old)
    test(not set(old)-set(new) and {f for f in old if old[f]!=new[f]}=={"TGLExt.lean"} and len(added)==len(kernel["pedras"])==310
         and {x["path"]:x["sha256"] for x in kernel["pedras"]}=={p:new[p] for p in added},"DELTA")
    for k in ("audit_log","build_full_log"):test(kernel[k]["sha256"]==h(k),"LOG")
    retro=doc["retro.json"]
    comparison=doc["comparison.json"]
    test(retro["base"]=="v418" and retro["recibo_historico_pre_selo"] is False and retro["autorizacao_b23"] is False
         and retro["registro_pos_selo"]=="NAO_EXECUTADO" and retro["passou"] is True and retro["codigo_saida"]==0
         and retro["driver"]["sha256"]==h("driver.py.txt") and retro["pino_base"]["sha256"]==h("v418_pin.json")
         and retro["bateria_base"]["sha256"]==h("v418_suite.json") and doc["v418_pin.json"]["um_py"]["sha256"]==h("v418_um_py")
         and retro["resultado_driver"]["sha256"]==h("comparison.json")==doc["retro_end.json"]["result"]["sha256"]
         and comparison["um_py_medido"]["sha256"]==h("v418_um_py") and comparison["veredito"]=="PASSA" and len(comparison["runs"])==3,"RETRO_ONLY")
    for i,name in enumerate(("T12_optical_r3","T13_adendo1_r1","T14_controle_afim"),12):
        x=comparison["runs"][name]
        test(x["passa"] is True and x["exit"]==x["n_mismatch"]==x["max_abs_diff"]==0 and x["result_archived_sha256"]==h(str(i)+"_archive")
             and x["result_new_sha256"]==h(str(i)+"_copy") and x["log_sha256"]==h(str(i)+"_log"),"RETRO_RESULTS")
    test(doc["13_archive"]["A6"]["verdict"]==doc["13_copy"]["A6"]["verdict"]=="FALHA","A6_PRESERVED")
    delta=doc["DELTA.json"]
    test(delta["status"]=="PASS" and not delta["exception_used"] and not delta["third_party_delta"]
         and delta["audit"]["declaracoes_de_terceiros"]==delta["provenance"]["n_declaracoes"]==45313
         and delta["provenance"]["n_arquivos"]==689 and delta["audit"]["fora_do_trio"]==0,"THIRD_PARTY")
    return True

def provenance419(doc,data):
    new=doc["v419_kernel_manifesto"]
    files=new["formal_files_sha256"]
    old=doc["v418_kernel_manifesto"]["formal_files_sha256"]
    core=doc["v419_core"]["core"]
    idx=_t17_literal(data["v419_um_py"].decode("utf8"),"_V417_THIRD_PARTY")
    require419(idx==_t17_literal(data["v418_um_py"].decode("utf8"),"_V417_THIRD_PARTY"),"INHERITANCE")
    external,expected=_t17_index(doc["v419_selo"],core,idx,files)
    require419(expected==doc["DELTA.json"]["provenance"] and all(files[p]==old[p] for p in external),"PROVENANCE")
    _t17_stdout(data["build_full_log"],new["build_stdout_sha256"],"build")
    text=_t17_stdout(data["audit_log"],new["audit_stdout_sha256"],"audit")
    _,totals=_t17_audit(text,core["kernel_formalization"],external,expected)
    require419(totals==doc["DELTA.json"]["audit"],"EXTERNAL_AUDIT")
    return totals

def main(argv=None):
    try:
        policy419(sys.argv[1:] if argv is None else argv)
        require419(sys.flags.isolated and sys.dont_write_bytecode and sys.flags.utf8_mode and not sys.flags.optimize,"FLAGS")
        data=files419()
        doc=documents419(data)
        validate419(doc,data)
        totals=provenance419(doc,data)
        print(json.dumps(dict(profile=_PROFILE419,status="EVIDENCE_CONSISTENT_REVIEW_ONLY",index=_LOCK419,audit=totals,preseal_v419=None,retro_base="v418",official_rehearsal=False,production=False,authority=False,gate_effect="NONE")))
        return 0
    except Exception as error:
        print(json.dumps(dict(status="REFUSED",reason=str(error)[:170] if isinstance(error,Recusa) else type(error).__name__,authority=False)))
        return 2

if __name__=="__main__":
    sys.exit(main())
