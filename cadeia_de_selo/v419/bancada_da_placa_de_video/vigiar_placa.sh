#!/bin/sh
# vigiar_placa.sh <log> -- read-only watcher of the video card and of the native server: every 5 minutes it samples nvidia-smi, netstat and
# tasklist into the log. It changes nothing and stops nothing. It exits when the state the launcher of the complete run refuses today (the
# pilot of the native model listening on port 18855 and less than 27000 MiB free) has changed and stays changed in two samples 90 s apart,
# or after 12 hours. A failed reading is never read as a change.
LOG="$1"
[ -n "$LOG" ] || { echo "uso: vigiar_placa.sh <log>"; exit 9; }
ler() {
  LIVRE=$(nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits 2>/dev/null | head -n 1 | tr -d ' \r')
  NS=$(netstat -ano 2>/dev/null | grep LISTENING)
  NL=$(printf '%s\n' "$NS" | grep -c LISTENING)
  P18855=$(printf '%s\n' "$NS" | grep -c ":18855 ")
  P8081=$(printf '%s\n' "$NS" | grep -c ":8081 ")
  LLAMA=$(tasklist 2>/dev/null | grep -i -c "llama-server")
}
amostra() {
  ler
  echo "$(date '+%d/%m %H:%M:%S') livre=${LIVRE:-?}MiB escutas=$NL porta18855=$P18855 porta8081=$P8081 llama=$LLAMA" >> "$LOG"
}
mudou() {
  case "$LIVRE" in ''|*[!0-9]*) return 1;; esac
  [ "$NL" -gt 0 ] || return 1
  [ "$P18855" = "0" ] && return 0
  [ "$LIVRE" -ge 27000 ] && return 0
  return 1
}
n=0
while [ $n -lt 144 ]; do
  amostra
  if mudou; then
    sleep 90
    amostra
    if mudou; then echo "MUDOU: $(tail -n 1 "$LOG")"; exit 0; fi
  fi
  n=$((n+1))
  sleep 300
done
echo "EXPIROU depois de 12 horas: $(tail -n 1 "$LOG")"
exit 3
