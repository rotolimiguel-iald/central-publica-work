#!/bin/sh
# [AUTORAL v415, 24/11/2026, gerencia c1] molde v413/bancada/rodar_ensaio_1_pre_selo_v413.sh (o corpo: todo valor vem do util_bn, sem `python -c`), no CAMINHO COMUM
#   da v412 (v412/bateria_pre_selo/rodar_ensaio_1_pre_selo_v412.sh): sem --cadeia-de-selos (a Bancada pina a v413 e o Nos e' a v413: nao ha salto; o esboco
#   recusaria CADEIA_DE_SELOS_SEM_SALTO) e sem --recibo-pre-selo (so' serve ao pos_selo). --versao v413 (o Nos ainda na v413: a janela fecha na instalacao da v415).
# v415, elo B(n), fase pre_selo, SO ENSAIO: o esboco R3.6 so' LE a Bancada de producao e o Nos e grava so' em --saida (DBN.OUTB_PRE_SELO\ensaio_1, raiz admitida para
# --versao v413 --fase pre_selo: work\bancada_vinculo_12out). Esboco (pino esboco_R3_6 de v413\PINOS_BN_v413.json) e bateria da v413 (pino de
# v413\bateria_pos_selo\PINOS_BATERIA_v413.json): os dois sha256 sao LIDOS dos pinos e conferidos contra o disco antes de rodar.
# Veredito esperado: JA_SINCRONIZADA__ENSAIO__NADA_GRAVADO_NA_BANCADA. Nao precisa do servico e nao usa a placa de video.
B="/c/IALD/Central de Patentes/work/cadeia_de_selo/v415/bancada"
PY="/c/Python314/python.exe -I -B -X utf8"
cd "$B" || exit 9
UV() { $PY "$B/util_bn_v415.py" "$@" | tr -d '\r'; }
OUTB_W=$(UV const OUTB_PRE_SELO)
[ -n "$OUTB_W" ] || { echo "a pasta de saida do pre-selo nao foi lida do delta_bn_v415"; exit 9; }
OUTB=$(cygpath -u "$OUTB_W"); mkdir -p "$OUTB"
SAIDA="$OUTB_W\\ensaio_1"
OUT="$OUTB/etapa1_stdout.txt"
P13=$(UV const PINOS_BN_V413_ARQ)
ESB=$(UV pino "$P13" esboco_R3_6 path); ESB_PINO=$(UV pino "$P13" esboco_R3_6 sha256); ESB_SHA=$(UV sha256 "$ESB")
[ -n "$ESB_SHA" ] && [ "$ESB_SHA" = "$ESB_PINO" ] || { echo "ESBOCO_SHA_DIVERGE $ESB_SHA != pino $ESB_PINO"; exit 9; }
PB=$(UV const BATERIA_V413_PINOS)
BAT=$(UV pino "$PB" bateria path); BAT_PINO=$(UV pino "$PB" bateria sha256); BAT_SHA=$(UV sha256 "$BAT")
[ -n "$BAT_SHA" ] && [ "$BAT_SHA" = "$BAT_PINO" ] || { echo "BATERIA_SHA_DIVERGE $BAT_SHA != pino $BAT_PINO"; exit 9; }
NOS_W=$(UV const NOS); BANC_W=$(UV const PRODUCAO); VPS=$(UV const VERSAO_DO_PRE_SELO)
[ "$VPS" = "v413" ] || { echo "a versao do pre-selo lida do delta nao e' a v413: $VPS"; exit 9; }
$PY "$ESB" \
  --bancada "$BANC_W" --producao \
  --nos "$NOS_W" \
  --versao "$VPS" --fase pre_selo --modo ensaio \
  --bateria "$BAT" --bateria-sha256 "$BAT_SHA" \
  --saida "$SAIDA" \
  > "$OUT" 2>&1
echo "ETAPA1_RC=$?" >> "$OUT"
