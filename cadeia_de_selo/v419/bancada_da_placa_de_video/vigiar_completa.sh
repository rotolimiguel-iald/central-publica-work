#!/bin/sh
# vigiar_completa.sh <log> <pid do lancador> -- read-only: waits for the end of the complete run of the v419. It ends when the last line of the
# run's stdout is the launcher's line (LANCADOR_RC=<code> RODADA_ID=<id>), or when the launcher's process is gone in two samples 60 s apart
# (a launcher that died without its line), or after 12 hours. It samples once a minute and writes one line every ten minutes. It stops nothing.
LOG="$1"; LPID="$2"
[ -n "$LOG" ] && [ -n "$LPID" ] || { echo "uso: vigiar_completa.sh <log> <pid do lancador>"; exit 9; }
SO="/c/t/k419/rodada/rodada_v419_stdout.txt"
vivo() { tasklist //FI "PID eq $LPID" //NH 2>/dev/null | grep -c -i '^python'; }
ultima() { tail -n 1 "$SO" 2>/dev/null | tr -d '\r'; }
n=0; fora=0
while [ $n -lt 720 ]; do
  U=$(ultima)
  case "$U" in LANCADOR_RC=*) echo "$(date '+%d/%m %H:%M:%S') FIM: $U" | tee -a "$LOG"; tail -n 3 "$SO" | tr -d '\r' | cut -c1-200; exit 0;; esac
  if [ "$(vivo)" = "0" ]; then fora=$((fora+1)); else fora=0; fi
  if [ $fora -ge 2 ]; then echo "$(date '+%d/%m %H:%M:%S') O LANCADOR SUMIU sem a linha dele; ultima linha: $(echo "$U" | cut -c1-160)" | tee -a "$LOG"; exit 4; fi
  if [ $((n % 10)) -eq 0 ]; then echo "$(date '+%d/%m %H:%M:%S') linhas=$(wc -l < "$SO" 2>/dev/null | tr -d ' ') livre=$(nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits 2>/dev/null | head -n 1 | tr -d ' \r')MiB ultima: $(echo "$U" | cut -c1-110)" >> "$LOG"; fi
  n=$((n+1)); sleep 60
done
echo "$(date '+%d/%m %H:%M:%S') EXPIROU depois de 12 horas; ultima linha: $(ultima | cut -c1-160)" | tee -a "$LOG"; exit 3
