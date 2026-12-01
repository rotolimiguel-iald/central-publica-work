#!/bin/sh
# cadeia_pos_rodada_v415.sh -- THE POST-RUN CHAIN OF v415 (manager act c1, after rodada_v415.py ends with RITO_RC=0 and LANCADOR_RC=0/18).
# Mold: v413\pos_rito\cadeia_pos_rito_v413.sh. What changes: the v415 ran OUTSIDE Nos (C:\t\k415\rodada), so the diffs and the post guard read the
# run folder BEFORE anything is written in Nos, and the installation (instalar_v415.py) comes before the tree, which reads Nos.
# ORDER: 1 the post-run checker (conferir_pos_rodada_v415.py; TUDO_BATE or STOP) -> 2 the diffs (DIFF_v413_v415.diff, DIFF_KERNEL_v415.txt, recibo, and
# kernel_modulos_novos_v415.json) -> 3 the private guard, post stage, over the run folder and the diffs (zero new terms or STOP: author's decision)
# -> 4 the installation in Nos (instalar_v415.py; needs the B(n) pre-seal receipt PINO_RECIBO_PRE_SELO_v415.json, or SEM_PRE_SELO_BN="<reason>")
# -> 5 the proof tree (the v415 line enters the house generator by adaptar_arvore_da_prova_v415.py --executar, backup _p415; then arvore_da_prova.py
# v415) -> 6 the title guard (without the handoff) -> 7 the B(n): the three receipts by the G1 function, or the operator's decision; without them,
# WAITS (rc 20) -> 8 the composer: the conference (no writing) and, clean, --executar (the lineage block, the design addendum and, LAST, the
# HANDOFF_v415_CUSTODIA.md: the custody trigger) -> 9 the title guard (with the handoff) -> 10 the manager's surfaces (Atlas and live index:
# atlas_indice.py v415; the memory door: porta_memoria.py), ONLY with CHAIN_SUPERFICIES=sim; otherwise the commands are printed -> 11 what stays by
# hand is printed. Exits at the first failure and restores NOTHING by itself (reverting is the manager's decision). Resume: CHAIN_DE=<n> (CHAIN_ATE=<n>).
# Environment: SEM_PRE_SELO_BN="<reason>" (only if the pre-seal did not run: DECLARED DEVIATION); BN_DISPENSADO_FALA=<operator's words by bytes>
# (only if the B(n) does not close). Codes: 0 end; 1 STOP; 20 WAITS (the B(n)).
PK="/c/IALD/Central de Patentes/work/cadeia_de_selo/v415"; CS="/c/IALD/Central de Patentes/work/cadeia_de_selo"
NOS="/c/IALD/Artigo/Haja_Luz/A Ponte e o Um/Nós"; RUN="/c/t/k415/rodada"
PY="/c/Python314/python.exe -B -X utf8"; PYI="/c/Python314/python.exe -I -B -X utf8"
export PYTHONIOENCODING=utf-8
unset TGL_RITE_CHECKPOINT TGL_CACHE_DIR V415_ENSAIO_DIR
DE=${CHAIN_DE:-1}; ATE=${CHAIN_ATE:-11}
LOG="$PK/cadeia_pos_rodada_v415_$(date +%Y%m%d_%H%M%S).log"
parar() { echo "PARADA no passo $1: $2" | tee -a "$LOG"; echo "(nada foi restaurado: a decisao de reverter e da gerencia)" | tee -a "$LOG"; exit 1; }
roda() { [ "$1" -ge "$DE" ] && [ "$1" -le "$ATE" ]; }
log() { echo "$(date +%H:%M:%S) $*" | tee -a "$LOG"; }
SO="$RUN/rodada_v415_stdout.txt"
[ -f "$SO" ] || parar 0 "sem o stdout da rodada ($SO)"
tail -2 "$SO" | head -1 | tr -d '\r' | grep -qx "RITO_RC=0" || parar 0 "a penultima linha do stdout da rodada nao e' RITO_RC=0"
tail -1 "$SO" | tr -d '\r' | grep -Eqx "LANCADOR_RC=(0|18) RODADA_ID=[0-9a-f]{32}" || parar 0 "a ultima linha do stdout da rodada nao e' LANCADOR_RC=0/18 RODADA_ID=..."
if roda 1; then log "1. o conferidor pos-rodada"; $PY "$PK/conferir_pos_rodada_v415.py" < /dev/null >> "$LOG" 2>&1 || parar 1 "o conferidor nao bateu (CONFERENCIA_POS_RODADA_v415_*.json)"; tail -1 "$LOG"; fi
if roda 2; then log "2. os diffs da v415 (contra a v413)"; $PYI "$PK/diffs_v415.py" < /dev/null >> "$LOG" 2>&1 || parar 2 "os diffs reprovaram"; tail -1 "$LOG"; fi
if roda 3; then log "3. a guarda privada (fase pos: a pasta da rodada e os diffs)"; $PY "$PK/guarda_privada_v415.py" --fase pos < /dev/null >> "$LOG" 2>&1 || parar 3 "termo privado novo (GUARDA_PRIVADA_v415_pos.json): decisao do autor antes da instalacao"; tail -1 "$LOG"; fi
if roda 4; then
  log "4. a instalacao no Nos (a deriva conhecida do kernel do Nos, DERIVA_CONHECIDA_NOS_v413.json, so' passa se a v415 substitui o arquivo; nada volta aos bytes da v413)"
  if [ -n "$SEM_PRE_SELO_BN" ]; then $PY "$PK/instalar_v415.py" --sem-pre-selo-bn "$SEM_PRE_SELO_BN" < /dev/null >> "$LOG" 2>&1 || parar 4 "a instalacao recusou (ver o log)"
  else $PY "$PK/instalar_v415.py" < /dev/null >> "$LOG" 2>&1 || parar 4 "a instalacao recusou (ver o log; sem o pre-selo do B(n): SEM_PRE_SELO_BN=\"<motivo>\")"; fi
  tail -1 "$LOG"
fi
if roda 5; then
  log "5. a arvore da prova com o rotulo da v415"
  if ! grep -q "AS PEDRAS DA v415" "$CS/arvore_da_prova.py"; then $PY "$PK/adaptar_arvore_da_prova_v415.py" --executar < /dev/null >> "$LOG" 2>&1 || parar 5 "a linha da v415 nao entrou no gerador da arvore"; fi
  ( cd "$CS" && $PY arvore_da_prova.py v415 < /dev/null ) >> "$LOG" 2>&1 || parar 5 "arvore_da_prova.py v415 falhou"
  tail -2 "$LOG"
fi
if roda 6; then log "6. a guarda do titulo (sem o handoff)"; $PYI "$CS/v413/pos_rito/guarda_titulo_versao_v413.py" v415 --sem-handoff < /dev/null >> "$LOG" 2>&1 || parar 6 "documento declarado com a versao de outro selo no titulo"; tail -1 "$LOG"; fi
if roda 7; then
  log "7. o elo B(n): os tres recibos (funcao da G1) ou a decisao do operador"
  # 25/11: counted by the custody's own function (G1 fatos.recibos_bn_resolvidos, read-only): one receipt per role, the same rule
  if $PY "$PK/bn_resolvido_v415.py" < /dev/null >> "$LOG" 2>&1; then bn_ok=1; else bn_ok=0; fi
  if [ "$bn_ok" -ne 1 ] && [ ! -f "/c/IALD/Central de Patentes/work/custodia_G1/decisoes/BN_DISPENSADO_v415.json" ] && [ -z "$BN_DISPENSADO_FALA" ]; then
    log "AGUARDA: o B(n) da v415 nao fechou pela regra da G1 (um recibo por papel; ver as linhas acima) e nao ha decisao do operador: feche o B(n) (v415\\bancada) e retome com CHAIN_DE=8"; exit 20
  fi
fi
if roda 8; then
  log "8. o compositor: a conferencia, depois a escrita"
  set -- ; [ -n "$BN_DISPENSADO_FALA" ] && set -- "$@" --bn-dispensado "$BN_DISPENSADO_FALA"
  $PY "$PK/montar_handoff_e_linhagem_v415.py" "$@" < /dev/null >> "$LOG" 2>&1 || parar 8 "a conferencia do compositor reprovou (ver o log): nada escrito"
  grep -q "conferencia (prosa, NOTA, blocos, formas, guarda de frases, marcadores de pagina, historia): LIMPA" "$LOG" || parar 8 "a conferencia do compositor nao saiu LIMPA"
  $PY "$PK/montar_handoff_e_linhagem_v415.py" --executar "$@" < /dev/null >> "$LOG" 2>&1 || parar 8 "o compositor nao gravou"
  tail -1 "$LOG"
fi
if roda 9; then log "9. a guarda do titulo (com o handoff)"; $PYI "$CS/v413/pos_rito/guarda_titulo_versao_v413.py" v415 < /dev/null >> "$LOG" 2>&1 || parar 9 "o handoff ou a arvore sem a versao do selo no titulo"; tail -1 "$LOG"; fi
if roda 10; then
  if [ "$CHAIN_SUPERFICIES" = "sim" ]; then
    log "10. as superficies da gerencia: Atlas e indice vivo, porta da memoria"
    ( cd "$CS" && $PY atlas_indice.py v415 < /dev/null ) >> "$LOG" 2>&1 || parar 10 "atlas_indice.py v415 falhou"
    $PY "/c/LAR_MIGUEL/porta_memoria.py" < /dev/null >> "$LOG" 2>&1 || parar 10 "porta_memoria.py falhou"
  else
    log "10. (CHAIN_SUPERFICIES != sim) as superficies da gerencia, para rodar a mao: cd \"$CS\" && $PY atlas_indice.py v415 ; $PY /c/LAR_MIGUEL/porta_memoria.py"
  fi
fi
if roda 11; then
  log "11. a mao, nesta ordem: a linha do MEMORY.md (gerencia c1, re-pino); o topico da v415; a rota no Mapa e a transicao ACOM; grep -c v415 em cada superficie;"
  log "    e o aviso a sessao de custodia (as tres marcas estao no Nos)"
fi
log "FIM da cadeia pos-rodada (passos $DE a $ATE)"; exit 0
