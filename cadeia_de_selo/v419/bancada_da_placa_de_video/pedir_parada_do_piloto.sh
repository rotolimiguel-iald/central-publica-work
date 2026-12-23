#!/bin/sh
# pedir_parada_do_piloto.sh <log> -- asks the pilot's own controller to stop, by the interface the controller documents:
# the file STOP.request, inside the trial folder, holding the sha256 of the trial's RUN.json. The controller waits for the
# model to be idle, checks its identity, ends the pilot and releases the suspended supervisor of the house's native server.
# This script kills nothing. It refuses when anything it reads differs from what the controller recorded.
LOG="$1"
[ -n "$LOG" ] || { echo "uso: pedir_parada_do_piloto.sh <log>"; exit 9; }
J="/c/IALD/Central de Patentes/work/iald_nativa_qwen_20261222"
T="$J/max01"
diz() { echo "$(date '+%d/%m %H:%M:%S') $*" | tee -a "$LOG"; }
recusa() { diz "RECUSA: $*"; exit 2; }

[ -f "$T/RUN.json" ] && [ -f "$T/READY.json" ] && [ -f "$T/INTENT.json" ] || recusa "faltam os recibos do piloto"
[ -e "$T/STOP.request" ] && recusa "ja existe um pedido de parada"
[ -e "$T/RESTORED.json" ] && recusa "o piloto ja foi encerrado (RESTORED.json existe)"

PIN=$(sha256sum "$T/RUN.json" | cut -c1-64)
[ ${#PIN} -eq 64 ] || recusa "sha256 do RUN.json ilegivel"
[ "$(grep -c "\"run\": \"$PIN\"" "$T/READY.json")" = "1" ] || recusa "o sha256 do RUN.json nao e' o que o READY.json registra"

CTL=$(grep -o -E '"controller": *[0-9]+' "$T/INTENT.json" | grep -o -E '[0-9]+$')
SRV=$(grep -o -E '"pid": *[0-9]+' "$T/RUN.json" | grep -o -E '[0-9]+$')
case "$CTL" in ''|*[!0-9]*) recusa "PID do controlador ilegivel";; esac
case "$SRV" in ''|*[!0-9]*) recusa "PID do piloto ilegivel";; esac
[ "$(tasklist //FI "PID eq $CTL" //NH 2>/dev/null | grep -c -i '^python')" = "1" ] || recusa "o controlador (PID $CTL) nao esta' vivo"
DONO=$(netstat -ano 2>/dev/null | grep LISTENING | grep ":18855 " | awk '{print $NF}' | tr -d '\r' | sort -u)
[ "$DONO" = "$SRV" ] || recusa "a porta 18855 nao e' do piloto registrado (dono: ${DONO:-ninguem}; registrado: $SRV)"

SL=$(curl -s --noproxy '*' --max-time 8 http://127.0.0.1:18855/slots)
echo "$SL" | grep -q '"is_processing":false' || recusa "o piloto nao respondeu ocioso"
echo "$SL" | grep -q '"is_processing":true' && recusa "o piloto esta' atendendo um pedido"

diz "identidade conferida: controlador PID $CTL, piloto PID $SRV dono da porta 18855, ocioso; sha256 do RUN.json $PIN"
printf '%s' "$PIN" > "$T/STOP.request.tmp_c1" || recusa "nao consegui escrever o temporario"
[ "$(wc -c < "$T/STOP.request.tmp_c1" | tr -d ' ')" = "64" ] || { rm -f "$T/STOP.request.tmp_c1"; recusa "o temporario nao tem 64 bytes"; }
mv "$T/STOP.request.tmp_c1" "$T/STOP.request" || recusa "nao consegui pousar o pedido"
diz "pedido de parada escrito (64 bytes)"

n=0
while [ $n -lt 80 ]; do
  [ -f "$T/RESTORED.json" ] && break
  n=$((n+1)); sleep 3
done
if [ -f "$T/RESTORED.json" ]; then
  diz "o controlador encerrou: $(tr -d '\n' < "$T/RESTORED.json" | tr -s ' ' | cut -c1-200)"
  exit 0
fi
diz "depois de 240 s o controlador ainda nao gravou RESTORED.json"
exit 3
