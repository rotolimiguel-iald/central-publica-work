#!/bin/sh
# [ADAPTADO v412, 19/11/2026, claude-site-custodia (construtor), a servico da gerencia c1] bn_v412.sh -- EXECUTOR NOVO E ENXUTO do elo B(n) da v412: sincroniza a Bancada Um (C:\IALD\Bancada_Um) ao um.py selado da v412, passo SIMPLES v411 -> v412 (alvo B21), sem salto e sem cadeia de selos.
# So' os passos 10 (ENSAIO pos-selo: gera a bateria da versao por script e roda o esboco em modo ensaio; nada e' gravado na Bancada), 10a (confere o recibo da PARADA do servico), 10b (APLICAR: so' com B3_AUTORIZADO=sim, EVENTO=<seq> e EVENTO_HASH=<hash16>) e 10c (confere o recibo do RELIGAMENTO),
# extraidos do molde COM modulo, v410/pos_rito/chain_pos_rito_v410.sh (a v412 tem modulos Lean novos: o recibo do kernel e' o kernel/KERNEL_RECIBO_v412.json, contrato KERNEL_RECIBO_R3_2, como na v410), com o esboco R3.6 do molde v411/pos_rito/chain_pos_rito_v411.sh (pino esboco_R3_6; a R3.6 guarda o caminho da R3.5 para versao COM pedra).
# Mesmos portoes, mesmas variaveis de ambiente e mesmos codigos de saida do molde nesses passos; o passo 0 so' guarda o que os passos 10 a 10c usam. Os passos 1 a 9 e 11 a 14 NAO estao aqui (o pos-rito da v412 foi feito por outro caminho); o chain_pos_rito_v412.sh (subida mecanica de rotulo, nunca rodou) fica intocado.
# Os pinos vem de PINOS_BN_v412.json, LIDOS NA HORA (hash nunca de memoria; o arquivo e' gerado pela gerencia): criterios, esboco_R3_6, gerador_bateria, driver_t12_t14, bateria_base_R2, kernel_recibo, candidato, esperados, pins_do_candidato, recibo_pre_selo, selo_anterior_v411 e kernel_manifesto_anterior_v411; o pino cadeia_de_selos e' recusado.
# Vereditos esperados (lidos do codigo do esboco, nao rodados): ensaio REPINADA_B<n>__ENSAIO__NADA_GRAVADO_NA_BANCADA e aplicar REPINADA_B<n>__APLICADA__SERVICO_DEVE_SER_REINICIADO_COM_RECIBO, sem __SALTO_, com n = a geracao do manifesto que a Bancada pina + 1 (B20 -> n = 21, o rotulo B21; o b3_recibo_v412.py o confere lendo o numero do recibo).
# A parada do servico (10a) e o religamento (10c) sao atos fora deste executor (V412_AUTORIZACAO_OPERADOR nos scripts bancada_B3_servico\recibo_parada_v412.py e recibo_religamento_v412.py; a autorizacao do operador ao ciclo da Bancada e' o evento 1687 do quadro); o executor so' confere os recibos.
# O servico estava fora do ar quando o B(n) da v412 comecou: o recibo da parada tem, alem do modo pelo_pid do molde, o modo ja_fora_do_ar (nada e' parado, e o recibo o diz); o portao do 10a e' o do molde (o recibo existe e a porta 18777 esta fechada) e vale para os dois modos.
# Sequencia: 10 -> (recibo da parada) -> 10a -> (evento c1: bancada_B3_servico\evento_c1_b3_v412.py) -> 10b -> (religar o servico; recibo do religamento) -> 10c. Retomada: CHAIN_DE=<passo> (e CHAIN_ATE=<passo>); o padrao e' de 10 a 10c.
# Ambiente: CHAIN_DE e CHAIN_ATE (passos 10, 10a, 10b, 10c); B3_AUTORIZADO=sim, EVENTO=<seq> e EVENTO_HASH=<hash16> (so o 10b); V412_MEMORIA_DIR (o portao do molde: se aponta para uma COPIA da memoria, os passos 10 a 10c tocariam o real e o executor PARA).
# Sai na primeira reprovacao e NAO restaura nada sozinho (o esboco faz o seu rollback; a decisao de restaurar e' da gerencia). O passo 11 (fechar), que no molde conferia os tres recibos juntos, nao roda na v412: o recibo do religamento confere, ao nascer, a identidade servida contra o recibo do 10-bis.
# Codigos de saida: 0 fim; 1 reprovacao (PARADA); 20 AGUARDA_OPERADOR (parada de proposito, nao e' falha).
PK="/c/IALD/Central de Patentes/work/cadeia_de_selo/v412"; SEL="$PK/pos_rito"
NOS="/c/IALD/Artigo/Haja_Luz/A Ponte e o Um/Nós"
UMEM_PADRAO="/c/Users/rotol/.claude/projects/c--IALD-Central-de-Patentes/memory"
UMEM=$(cygpath -u "${V412_MEMORIA_DIR:-$UMEM_PADRAO}")
PY="python -I -B -X utf8"
unset TGL_RITE_CHECKPOINT TGL_CACHE_DIR
export PYTHONIOENCODING=utf-8
set -e
parar() { echo "PARADA: $*"; echo "(nada foi restaurado: a decisao de restaurar e da gerencia)"; exit 1; }
aguarda() { echo "AGUARDA_OPERADOR: $*"; echo "(a cadeia parou de proposito, nao e' falha; retomar com CHAIN_DE=<passo>)"; exit 20; }
ORDEM="10 10a 10b 10c"
DE="${CHAIN_DE:-10}"; ATE="${CHAIN_ATE:-10c}"
pos() { i=0; for x in $ORDEM; do if [ "$x" = "$1" ]; then echo "$i"; return 0; fi; i=$((i+1)); done; echo "-1"; }
quer() { p=$(pos "$1"); d=$(pos "$DE"); a=$(pos "$ATE"); if [ "$d" -lt 0 ] || [ "$a" -lt 0 ]; then echo "CHAIN_DE/CHAIN_ATE desconhecido (validos: $ORDEM)"; exit 1; fi; [ "$p" -ge "$d" ] && [ "$p" -le "$a" ]; }
sha256f() { $PY -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" "$1"; }
pino() { $PY -c "import json,sys;print(json.load(open(sys.argv[1],encoding='utf-8'))[sys.argv[2]]['sha256'])" "$(cygpath -w "$PK/PINOS_BN_v412.json")" "$1"; }
pinop() { $PY -c "import json,sys;print(json.load(open(sys.argv[1],encoding='utf-8'))[sys.argv[2]]['path'])" "$(cygpath -w "$PK/PINOS_BN_v412.json")" "$1"; }
b3_prepara() {
  # v412: o B(n) e' um PASSO SIMPLES v411 -> v412 (a Bancada de producao pina a v411, B20, e o Nos e' a v412 instalada e selada): SEM salto e SEM cadeia de selos, com o esboco R3.6. Os pinos vem de PINOS_BN_v412.json (lidos na hora;
  # hash nunca de memoria): o esboco R3.6, o recibo pre_selo (sobre a Bancada que pina a v411), o recibo do kernel (KERNEL_RECIBO_v412.json, contrato R3_2: o esboco confere que cada modulo novo tem declaracoes nomeadas), o selo e o manifesto
  # do kernel da v411 (custodia, em base_v411), o driver, o gerador e a base R2 da bateria. A bateria da v412 e' GERADA aqui, por script, depois do selo (bateria por versao).
  for k in criterios esboco_R3_6 gerador_bateria driver_t12_t14 bateria_base_R2 kernel_recibo candidato esperados pins_do_candidato recibo_pre_selo selo_anterior_v411 kernel_manifesto_anterior_v411; do
    tem_pino "$k" || aguarda "o PINO $k nao esta em PINOS_BN_v412.json: o PINOS_BN da v412 nao foi gerado (ato da gerencia: diff_e_pinos_v412.py) e retomar com CHAIN_DE=$1"
    p=$(pinop "$k"); a=$(pino "$k"); b=$(sha256f "$p"); [ "$a" = "$b" ] || parar "o pino $k diverge do arquivo (pino $a != arquivo $b)"
  done
  if tem_pino cadeia_de_selos; then parar "PINOS_BN_v412.json traz o pino cadeia_de_selos: a v412 e' um passo simples (a Bancada pina a v411), sem salto e sem cadeia de selos"; fi
  [ "$(pino candidato)" = "$(sha256f "$(cygpath -w "$NOS/um.py")")" ] || parar "o um.py do Nos nao e o candidato pinado em PINOS_BN (candidato $(pino candidato))"
  CRI=$(pino criterios); RPS=$(pino recibo_pre_selo)
  W_NOS=$(cygpath -w "$NOS"); W_ESB=$(cygpath -w "$(pinop esboco_R3_6)"); W_CRI=$(cygpath -w "$(pinop criterios)"); W_RPS=$(cygpath -w "$(pinop recibo_pre_selo)")
  W_SELO=$(cygpath -w "$(pinop selo_anterior_v411)"); W_KMAN=$(cygpath -w "$(pinop kernel_manifesto_anterior_v411)")
  # o recibo do kernel do pos_selo e' o pino kernel_recibo (o KERNEL_RECIBO_v412.json); o contrato e o numero de pedras sao LIDOS do recibo e so' ditos aqui (quem os confere e' o esboco, no T17)
  W_KR=$(cygpath -w "$(pinop kernel_recibo)"); KRSHA=$(sha256f "$W_KR"); [ "$KRSHA" = "$(pino kernel_recibo)" ] || parar "o recibo do kernel diverge do pino"
  KRC=$($PY -c "import json,sys;d=json.load(open(sys.argv[1],encoding='utf-8'));print(d.get('contrato'),'com',len(d.get('pedras') or []),'pedra(s)')" "$W_KR") || parar "o recibo do kernel nao le como JSON: $W_KR"; echo "  recibo do kernel ($KRC, lidos do recibo; sha256 LIDO NA HORA, igual ao pino): $KRSHA"
  $PY -c "import json,os,sys;sys.exit(0 if os.path.isdir(json.load(open(sys.argv[1],encoding='utf-8'))['arvore']) else 1)" "$W_KR" || aguarda "a arvore so-fontes do recibo do kernel (campo arvore) nao existe mais: refazer a arvore (refazer_arvore_v412_pos_selo.py, sem build; ato da gerencia) e retomar com CHAIN_DE=$1"
  # a bateria da v412: GERADA UMA vez, depois do selo, a partir dos pinos (PINOS_BN: candidato == o um.py do Nos); o que o ensaio (10) usa e' o que o aplicar (10b) usa (pino ao lado, gravado na geracao)
  BATD="$PK/bateria_pos_selo"
  if [ ! -e "$BATD/BATERIA_VINCULO_v412.json" ]; then
    mkdir -p "$BATD"
    $PY "$(cygpath -w "$(pinop gerador_bateria)")" --base "$(cygpath -w "$(pinop bateria_base_R2)")" --base-sha256 "$(pino bateria_base_R2)" --versao v412 --nos "$W_NOS" \
        --driver "$(cygpath -w "$(pinop driver_t12_t14)")" --pinos-bn "$(cygpath -w "$PK/PINOS_BN_v412.json")" \
        --pino-saida "$(cygpath -w "$BATD/PINO_UM_PY_v412.json")" --saida "$(cygpath -w "$BATD/BATERIA_VINCULO_v412.json")" > "$SEL/gerar_bateria_v412_out.txt" 2>&1 \
      || { cut -c1-300 "$SEL/gerar_bateria_v412_out.txt"; parar "o gerador da bateria (pino gerador_bateria) recusou: o Nos nao e o candidato pinado em PINOS_BN, ou o selo nao pina o um.py (saida inteira em $SEL/gerar_bateria_v412_out.txt)"; }
    $PY -c "import hashlib,json,sys;h=lambda p:hashlib.sha256(open(p,'rb').read()).hexdigest();b,p,o=sys.argv[1:4];open(o,'x',encoding='utf-8').write(json.dumps({'bateria':{'path':b,'sha256':h(b)},'pino_um_py':{'path':p,'sha256':h(p)},'nota':'pino ao lado da bateria da v412, gravado quando o bn_v412.sh a gerou (gerador do pino gerador_bateria; esboco R3.6)'},indent=1))" \
        "$(cygpath -w "$BATD/BATERIA_VINCULO_v412.json")" "$(cygpath -w "$BATD/PINO_UM_PY_v412.json")" "$(cygpath -w "$BATD/PINOS_BATERIA_v412.json")" || parar "nao gravei o pino ao lado da bateria da v412"
    echo "  bateria da v412 GERADA por script em $BATD (pino ao lado: PINOS_BATERIA_v412.json)"
  fi
  [ -f "$BATD/PINOS_BATERIA_v412.json" ] || parar "a bateria da v412 existe sem o pino ao lado ($BATD/PINOS_BATERIA_v412.json): nao se sabe quem a gerou"
  W_BAT=$(cygpath -w "$BATD/BATERIA_VINCULO_v412.json"); BAT=$(sha256f "$W_BAT")
  [ "$BAT" = "$($PY -c "import json,sys;print(json.load(open(sys.argv[1],encoding='utf-8'))['bateria']['sha256'])" "$(cygpath -w "$BATD/PINOS_BATERIA_v412.json")")" ] || parar "a bateria da v412 em disco diverge do pino gravado quando foi gerada"
  echo "  bateria da v412 (sha256 LIDO NA HORA, igual ao pino ao lado): $BAT"
}
tem_pino() { $PY -c "import json,sys;sys.exit(0 if sys.argv[2] in json.load(open(sys.argv[1],encoding='utf-8')) else 1)" "$(cygpath -w "$PK/PINOS_BN_v412.json")" "$1"; }
if [ "$UMEM" != "$UMEM_PADRAO" ]; then
  # o portao do molde: ENSAIO EM COPIA da memoria (V412_MEMORIA_DIR != a REAL) so' admite os passos que leem ou escrevem a pasta de memoria; os passos 10 a 10c tocam o real (a Bancada), e este executor so' tem eles
  echo "AVISO: V412_MEMORIA_DIR aponta para outra pasta ($UMEM): ENSAIO EM COPIA da memoria; os passos 10 a 10c tocam o real"
  for s_ in 10 10a 10b 10c; do if quer "$s_"; then parar "ensaio em copia (V412_MEMORIA_DIR=$V412_MEMORIA_DIR): o passo $s_ tocaria o real; o bn_v412.sh so' tem os passos 10 a 10c"; fi; done
fi
echo "== 0. guardas do B(n) $(date +%T)"
command -v python > /dev/null || parar "python nao esta no PATH"
S16=$($PY -c "import glob,json,os,sys;ps=sorted(glob.glob(os.path.join(sys.argv[1],'APLICADO_AO_CANONICO_*.json')));print(json.load(open(ps[-1],encoding='utf-8'))['um_py_novo']['sha16'])" "$(cygpath -w "$PK")") || parar "APLICADO_AO_CANONICO_*.json ilegivel em $PK"
$PY -c "
import hashlib, json, glob, os, sys
um, pk = sys.argv[1], sys.argv[2]
ap = json.load(open(sorted(glob.glob(os.path.join(pk, 'APLICADO_AO_CANONICO_*.json')))[-1], encoding='utf-8'))
es = json.load(open(os.path.join(pk, 'ESPERADOS_v412.json'), encoding='utf-8'))
h = hashlib.sha256(open(um, 'rb').read()).hexdigest()[:16]
print('um.py no disco', h, '== instalado', ap['um_py_novo']['sha16'], '== candidato', es['candidato_sha16'])
sys.exit(0 if h == ap['um_py_novo']['sha16'] == es['candidato_sha16'] else 1)" "$(cygpath -w "$NOS/um.py")" "$(cygpath -w "$PK")" || parar "o um.py do disco nao e o instalado"
for f in "$PK/ESPERADOS_v412.json" "$PK/PINOS_BN_v412.json" "$PK/refazer_arvore_v412_pos_selo.py" "$PK/kernel/KERNEL_RECIBO_v412.json" "$SEL/b3_recibo_v412.py"; do
  [ -f "$f" ] || parar "ferramenta/superficie ausente: $f"; done
STD="$NOS/rodada_v412_stdout.txt"
grep -q '^RITO_RC=' "$STD" || parar "o rito nao acabou (sem RITO_RC= no stdout)"
tail -3 "$STD" | cut -c1-240
if quer 10; then
echo "== 10. B(n) da Bancada, ENSAIO pos-selo, passo simples v411 -> v412 (sem salto), esboco R3.6 (nada e' gravado na Bancada; o servico pode estar no ar) $(date +%T)"
b3_prepara 10
SAIDA_E="$PK/bancada_B3_ensaio_$(date +%Y%m%d_%H%M%S)"
set +e
$PY "$W_ESB" --bancada 'C:\IALD\Bancada_Um' --producao --nos "$W_NOS" --versao v412 --fase pos_selo --modo ensaio --bateria "$W_BAT" --bateria-sha256 "$BAT" \
    --recibo-pre-selo "$W_RPS" --recibo-pre-selo-sha256 "$RPS" --selo-anterior "$W_SELO" --kernel-manifesto-anterior "$W_KMAN" \
    --kernel-recibo "$W_KR" --kernel-recibo-sha256 "$KRSHA" --criterios "$W_CRI" --criterios-sha256 "$CRI" \
    --saida "$(cygpath -w "$SAIDA_E")" > "$SEL/b3_ensaio_out.txt" 2>&1; b3=$?
set -e
tail -4 "$SEL/b3_ensaio_out.txt" | cut -c1-410
[ "$b3" = "0" ] || parar "o B(n) ENSAIO reprovou (rc=$b3): saida inteira em $SEL/b3_ensaio_out.txt"
$PY "$SEL/b3_recibo_v412.py" "$(cygpath -w "$SEL/b3_ensaio_out.txt")" ensaio || parar "o recibo do B(n) ENSAIO nao confere"
fi
if quer 10a; then
echo "== 10-bis-a. a parada do servico da Bancada Um (porta 18777), com recibo"
RP="$PK/bancada_B3_servico/RECIBO_PARADA_v412.json"
[ -f "$RP" ] || aguarda "sem o recibo da PARADA do um_bancada.py ($RP): gerar o recibo com bancada_B3_servico/recibo_parada_v412.py (exige V412_AUTORIZACAO_OPERADOR e V412_PARADA; confere a porta 18777 fechada e zero processo um_bancada.py): V412_PARADA=ja_fora_do_ar se o servico ja estava fora do ar (nada e' parado, e o recibo o diz), ou V412_PARADA=pelo_pid se ele estava no ar e foi PARADO pelo PID (ato do operador; nunca por nome; com V412_PID_PARADO e V412_PID_PARADO_CRIADO). Sem esse recibo a cadeia para aqui."
$PY -c "import socket,sys
try:
    socket.create_connection(('127.0.0.1', 18777), timeout=1.5).close()
except OSError:
    sys.exit(0)
sys.exit(1)" || parar "o servico da Bancada esta no AR (a porta 18777 responde) apesar do recibo de parada"
echo "  recibo da parada: $RP (sha256 $(sha256f "$(cygpath -w "$RP")")); porta 18777 fechada"
fi
if quer 10b; then
echo "== 10-bis. B(n) APLICAR, passo simples v411 -> v412 (sem salto), esboco R3.6 (grava o manifesto B<n> na Bancada de producao: backup de bytes, rollback se falhar) $(date +%T)"
[ "$B3_AUTORIZADO" = "sim" ] || aguarda "a B(n) nao esta autorizada: ato da gerencia sob evento c1 (SINCRONIZACAO_BANCADA, que nomeia a v412: bancada_B3_servico/evento_c1_b3_v412.py) + autorizacao do operador (o ciclo da Bancada, evento 1687). Definir B3_AUTORIZADO=sim, EVENTO=<seq> e EVENTO_HASH=<hash16 do retorno de iald.py anotar>, com o servico parado (10-bis-a) e o recibo da parada, e retomar com CHAIN_DE=10b"
[ -n "$EVENTO" ] && [ -n "$EVENTO_HASH" ] || aguarda "faltam EVENTO e EVENTO_HASH (o elo do evento c1 nomeando a gravacao)"
[ -f "$PK/bancada_B3_servico/RECIBO_PARADA_v412.json" ] || aguarda "sem o recibo da parada do servico (10-bis-a)"
b3_prepara 10b
SAIDA_B3="$PK/bancada_B3"; k=1; while [ -e "$SAIDA_B3" ]; do k=$((k+1)); SAIDA_B3="$PK/bancada_B3_$k"; done
echo "  saida do B(n): $SAIDA_B3 (pasta nova)"
set +e
$PY "$W_ESB" --bancada 'C:\IALD\Bancada_Um' --producao --nos "$W_NOS" --versao v412 --fase pos_selo --modo aplicar --bateria "$W_BAT" --bateria-sha256 "$BAT" \
    --evento "$EVENTO" --evento-hash "$EVENTO_HASH" \
    --recibo-pre-selo "$W_RPS" --recibo-pre-selo-sha256 "$RPS" --selo-anterior "$W_SELO" --kernel-manifesto-anterior "$W_KMAN" \
    --kernel-recibo "$W_KR" --kernel-recibo-sha256 "$KRSHA" --criterios "$W_CRI" --criterios-sha256 "$CRI" \
    --saida "$(cygpath -w "$SAIDA_B3")" > "$SEL/b3_aplicar_out.txt" 2>&1; b3=$?
set -e
tail -4 "$SEL/b3_aplicar_out.txt" | cut -c1-410
[ "$b3" = "0" ] || parar "o B(n) APLICAR reprovou (rc=$b3): saida inteira em $SEL/b3_aplicar_out.txt; NADA foi restaurado por esta cadeia (o esboco faz o seu rollback)"
$PY "$SEL/b3_recibo_v412.py" "$(cygpath -w "$SEL/b3_aplicar_out.txt")" aplicar || parar "o recibo do B(n) APLICAR nao confere"
fi
if quer 10c; then
echo "== 10-ter. o religamento do servico e a reconexao dos adaptadores MCP (ato do operador)"
RR="$PK/bancada_B3_servico/RECIBO_RELIGAMENTO_v412.json"
[ -f "$RR" ] || aguarda "sem o recibo do RELIGAMENTO do um_bancada.py ($RR): religar o servico (ato do operador; o comando esta no campo religar do RECIBO_PARADA_v412.json) e gerar o recibo com bancada_B3_servico/recibo_religamento_v412.py (exige V412_AUTORIZACAO_OPERADOR; confere a versao servida v412, o deployment B<n>-v412-<data>-R1 que o APLICAR deixou, o sha do manifesto novo, o um.py e o PID); reconectar os adaptadores MCP das sessoes e ato do operador"
echo "  recibo do religamento: $RR (sha256 $(sha256f "$(cygpath -w "$RR")")); o recibo_religamento_v412.py ja' conferiu, ao nascer, a identidade servida contra o recibo do 10-bis (o passo 11, fechar, nao roda na v412)"
fi
echo "== FIM $(date +%T)"
