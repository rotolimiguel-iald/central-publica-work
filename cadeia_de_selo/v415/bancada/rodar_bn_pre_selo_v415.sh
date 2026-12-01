#!/bin/sh
# [AUTORAL v415, 24/11/2026, gerencia c1] molde v413/bancada/rodar_bn_pre_selo_v413.sh (o corpo: codigos de saida sem mascara, o etapa1 desta rodada, o `utilizavel` lido
#   do pino, nenhum `python -c`), no CAMINHO COMUM (v412/bateria_pre_selo/rodar_bn_pre_selo_v412.sh): sem cadeia de selos; a Bancada (B21) e o Nos na v413.
# PRAZO: roda com o Nos AINDA na v413 (antes da instalacao da v415); com o Nos ja na v415 este runner PARA antes de tudo.
# Ordem: 0 a base v413 (copias de bytes, conferidas contra os pinos da Bancada); 1 fotografa a producao (antes); 2 ensaio (so' leitura da producao e do Nos; grava so' em
# --saida); 3 fotografa (depois); 4 confere o recibo pelo esboco (condicoes + controles negativos); 5 fotografa (final); 6 PINO_RECIBO_PRE_SELO_v415.json e
# PROVA_PRODUCAO_INTACTA_v415_pre_selo.json em v415\; 7 apaga o sandbox curto. Os passos do pos-selo (pinos finais, criterios, recibo do kernel) nao sao deste runner.
# Nao toca o Nos, nao instala, nao roda o rito, nao grava na Bancada, nao para nem religa servico, nao usa a placa de video.
# uso: sh ./rodar_bn_pre_selo_v415.sh > <OUTB_PRE_SELO>/bn_pre_selo_out_v415.txt 2>&1 ; echo "RC_BN=$?"   (passa de 120 s: rodar em segundo plano)
set -e
B="/c/IALD/Central de Patentes/work/cadeia_de_selo/v415/bancada"
PY="/c/Python314/python.exe -I -B -X utf8"
cd "$B"
UV() { $PY "$B/util_bn_v415.py" "$@" | tr -d '\r'; }
for f in rodar_ensaio_1_pre_selo_v415.sh snap_producao_v415.py conferir_recibo_pre_selo_v415.py gerar_pino_recibo_pre_selo_v415.py limpar_sandbox_vb25.py copiar_base_v413_v415.py delta_bn_v415.py util_bn_v415.py; do
  [ -f "$f" ] || { echo "FALTA $f -- NAO RODO"; exit 9; }
done
NV=$(UV nos_versao) || true
case "$NV" in
  "v413 SELO_PINA_O_UM_PY") echo "o Nos esta' na v413 (selo pina o um.py do disco): dentro do prazo do pre-selo";;
  *) echo "PRAZO_DO_PRE_SELO_PERDIDO: o Nos nao esta' na v413 com o selo pinando o um.py ($NV) -- NAO RODO"; exit 9;;
esac
JA=$(UV const BANCADA_JA_APLICADA)
[ "$JA" = "False" ] || { echo "a Bancada de producao ja nao pina a B21 da v413 (BANCADA_JA_APLICADA=$JA) -- NAO RODO"; exit 9; }
OUTB_W=$(UV const OUTB_PRE_SELO)
[ -n "$OUTB_W" ] || { echo "a pasta de saida do pre-selo nao foi lida do delta_bn_v415"; exit 9; }
OUTB=$(cygpath -u "$OUTB_W"); mkdir -p "$OUTB"
echo "saidas do pre-selo em $OUTB_W"
SB_W=$(UV const SANDBOX_CURTO)
case "$SB_W" in
  'C:\t\vb'[0-9]*) ;;
  *) echo "o sandbox curto lido do delta_bn nao e' C:\\t\\vb<digitos>: $SB_W -- NAO RODO"; exit 9;;
esac
SB=$(cygpath -u "$SB_W")
SNAP="$SB_W\\snap"
if [ -e "$SB" ]; then echo "$SB_W ja existe -- NAO RODO (limpe antes)"; exit 9; fi
for f in "$OUTB/etapa1_stdout.txt" "$OUTB/ensaio_1" "$OUTB/conferencia_pelo_esboco_v415.json" "$OUTB/prova_producao" "$OUTB/LIMPEZA_SANDBOX_$(basename "$SB").json" "$(cygpath -u "$(UV const PINO_RECIBO_PRE_SELO_ARQ)")" "$(cygpath -u "$(UV const PROVA_PRODUCAO_ARQ)")"; do
  if [ -e "$f" ]; then echo "$f ja existe (de outra rodada) -- NAO RODO (guarde e tire antes)"; exit 9; fi
done
echo "== 0. a base v413 (copias de bytes) $(date +%T)"; $PY copiar_base_v413_v415.py
mkdir -p "$SB/snap"
echo "== 1. snap antes $(date +%T)"; $PY snap_producao_v415.py antes "$SNAP"
echo "== 2. ensaio 1 (pre_selo, ensaio, --versao v413, sem cadeia) $(date +%T)"; sh ./rodar_ensaio_1_pre_selo_v415.sh || true
[ -f "$OUTB/etapa1_stdout.txt" ] || { echo "ETAPA1 FALHOU (o ensaio desta rodada nao gravou etapa1_stdout.txt)"; exit 1; }
tail -3 "$OUTB/etapa1_stdout.txt"
grep -q "ETAPA1_RC=0" "$OUTB/etapa1_stdout.txt" || { echo "ETAPA1 FALHOU"; exit 1; }
echo "== 3. snap depois $(date +%T)"; $PY snap_producao_v415.py depois "$SNAP"
echo "== 4. conferir o recibo pelo esboco R3.6 $(date +%T)"; RC_CONFERENCIA=0; $PY conferir_recibo_pre_selo_v415.py > "$OUTB/conferencia_out_v415.txt" 2>&1 || RC_CONFERENCIA=$?; tail -4 "$OUTB/conferencia_out_v415.txt"; echo "RC_CONFERENCIA=$RC_CONFERENCIA"
echo "== 5. snap final $(date +%T)"; $PY snap_producao_v415.py final "$SNAP"
echo "== 6. gerar o pino do recibo e a prova da producao intacta $(date +%T)"; RC_PINO=0; $PY gerar_pino_recibo_pre_selo_v415.py "$SNAP" > "$OUTB/pino_out_v415.txt" 2>&1 || RC_PINO=$?; tail -4 "$OUTB/pino_out_v415.txt"; echo "RC_PINO=$RC_PINO"
echo "== 7. limpar o sandbox curto $(date +%T)"; RC_LIMPAR=0; $PY limpar_sandbox_vb25.py > "$OUTB/limpar_out_v415.txt" 2>&1 || RC_LIMPAR=$?; tail -2 "$OUTB/limpar_out_v415.txt"; echo "RC_LIMPAR=$RC_LIMPAR"
echo "== FIM $(date +%T)"
PINO_W=$(UV const PINO_RECIBO_PRE_SELO_ARQ)
UTIL=$(UV json "$PINO_W" utilizavel_como_recibo_pre_selo_do_B_n) || UTIL=ilegivel
echo "UTILIZAVEL_DO_PINO=$UTIL ($PINO_W)"
if [ "$RC_CONFERENCIA" != 0 ] || [ "$RC_PINO" != 0 ] || [ "$RC_LIMPAR" != 0 ] || [ "$UTIL" != True ]; then echo "FALHOU: conferencia=$RC_CONFERENCIA pino=$RC_PINO limpar=$RC_LIMPAR utilizavel=$UTIL"; exit 1; fi
