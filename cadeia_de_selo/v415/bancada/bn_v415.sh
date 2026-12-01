#!/bin/sh
# [AUTORAL v415, 25/11/2026, ajudante do pos-selo da gerencia c1] molde v413/bancada/bn_v413.sh (o corpo: o portao C, o AGUARDA rc 20, os logs, o passo 11, a pasta de saida nova, sem `python -c`) no CAMINHO COMUM (v412/pos_rito/bn_v412.sh):
#   sem --cadeia-de-selos, sem o terceiro argumento do b3_recibo, sem o pino cadeia_de_selos (que e' RECUSADO), sem vereditos __SALTO_; o selo e o manifesto do kernel ANTERIORES sao os da v413 (base_v413, copias de bytes);
#   a Bancada pina a v413 (B21) e o Nos e' a v415: o B(n) grava o B22. A v414 nao e' anterior de nada (nunca subir rotulo por conta).
# [ACRESCENTADO 26/11/2026, gerencia c1 (ajudante); backup de bytes ao lado] o esboco do pos-selo e' o R3.7 (pino esboco_R3_7, derivado do R3.6 por bancada_vinculo_12out\R3_7\gerar_R3_7.py; o R3.6 fica
#   como a base e o do pre-selo); o pino residuo_fora_do_manifesto e' obrigatorio e o recibo do kernel tem de ser o KERNEL_RECIBO_R3_7 que o cita (o esboco R3.7 confere o residuo por conta propria).
# Sequencia: 10 (ENSAIO pos-selo: gera a bateria da v415 por script e roda o esboco R3.7 em modo ensaio; nada e' gravado na Bancada) ->10a (confere o recibo da PARADA: recibo_parada_v415.py; autorizacao do operador conferida de novo) ->
#   evento c1 (evento_c1_b3_v415.py: imprime EVENTO=<seq> EVENTO_HASH=<hash16>) -> 10b (APLICAR: B3_AUTORIZADO=sim, EVENTO, EVENTO_HASH, servico PARADO) -> 10c (confere o recibo do RELIGAMENTO: recibo_religamento_v415.py, pelo lancador da casa, com a placa)
#   -> 11 (fechar: os tres recibos juntos, achados pela funcao da custodia, o pino conjunto PINO_RECIBOS_B22_v415.json). Depois: aviso_f06_v415.py.
# Vereditos esperados (lidos do delta_bn_v415, que le o manifesto de producao; o b3_recibo_v415.py os confere): ensaio REPINADA_B22__ENSAIO__NADA_GRAVADO_NA_BANCADA; aplicar REPINADA_B22__APLICADA__SERVICO_DEVE_SER_REINICIADO_COM_RECIBO.
# Ambiente: CHAIN_DE e CHAIN_ATE (10, 10a, 10b, 10c, 11); B3_AUTORIZADO=sim, EVENTO=<seq>, EVENTO_HASH=<hash16> (so' o 10b); V415_ENTREGA_DIR (opcional, so' o 11: a pasta de entrega e' decisao da gerencia).
# Codigos de saida: 0 fim; 1 reprovacao (PARADA); 20 AGUARDA_OPERADOR (parou de proposito, nao e' falha; retomar com CHAIN_DE=<passo>).
# Sai na primeira reprovacao e NAO restaura nada sozinho (o esboco faz o seu rollback; a decisao de restaurar e' da gerencia). Nao para nem liga o servico: a parada e o religamento sao os recibos (atos do operador sob a autorizacao dele).
B="/c/IALD/Central de Patentes/work/cadeia_de_selo/v415/bancada"
PY="/c/Python314/python.exe -I -B -X utf8"
unset TGL_RITE_CHECKPOINT TGL_CACHE_DIR
export PYTHONIOENCODING=utf-8
set -e
parar() { echo "PARADA: $*"; echo "(nada foi restaurado: a decisao de restaurar e da gerencia)"; exit 1; }
aguarda() { echo "AGUARDA_OPERADOR: $*"; echo "(a cadeia parou de proposito, nao e' falha; retomar com CHAIN_DE=<passo>)"; exit 20; }
UV() { $PY "$B/util_bn_v415.py" "$@" | tr -d '\r'; }
UR() { $PY "$B/util_bn_v415.py" "$@"; }
ORDEM="10 10a 10b 10c 11"
DE="${CHAIN_DE:-10}"; ATE="${CHAIN_ATE:-11}"
pos() { i=0; for x in $ORDEM; do if [ "$x" = "$1" ]; then echo "$i"; return 0; fi; i=$((i+1)); done; echo "-1"; }
quer() { p=$(pos "$1"); d=$(pos "$DE"); a=$(pos "$ATE"); if [ "$d" -lt 0 ] || [ "$a" -lt 0 ]; then echo "CHAIN_DE/CHAIN_ATE desconhecido (validos: $ORDEM)"; exit 1; fi; [ "$p" -ge "$d" ] && [ "$p" -le "$a" ]; }
VER=$(UV const UM_VERSION_BN)
[ "$VER" = "v415" ] || parar "o delta_bn_v415 nao carregou (ou a Bancada nao pina nem o B21 da v413 nem o B22 da v415: o delta o confere ao ser importado)"
PK_W=$(UV const V415); PK=$(cygpath -u "$PK_W")
SEL_W=$(UV const SAIDAS_BN_DIR); SEL=$(cygpath -u "$SEL_W"); mkdir -p "$SEL"
SERV_W=$(UV const SERVICO_DIR); SERV=$(cygpath -u "$SERV_W")
SAUDE_W=$(UV const SAUDE_DIR)
PINOS_W=$(UV const PINOS_BN_ARQ)
NOS_W=$(UV const NOS)
BANC_W=$(UV const PRODUCAO)
pino() { UV pino "$PINOS_W" "$1" sha256; }
pinop() { UV pino "$PINOS_W" "$1" path; }
tem_pino() { UR tem_chave "$PINOS_W" "$1" > /dev/null 2>&1; }
b3_prepara() {
  [ -f "$(cygpath -u "$PINOS_W")" ] || aguarda "sem PINOS_BN_v415.json: gerar o FINAL com diff_e_pinos_bn_v415.py (ato da gerencia) e retomar com CHAIN_DE=$1"
  if tem_pino cadeia_de_selos; then parar "PINOS_BN_v415.json traz o pino cadeia_de_selos: a v415 e' um passo simples (a Bancada pina a v413, o Nos e' a v415), sem salto e sem cadeia de selos"; fi
  for k in criterios esboco_R3_6 esboco_R3_7 residuo_fora_do_manifesto gerador_bateria driver_t12_t14 bateria_base_R2 kernel_recibo candidato candidato_json recibo_pre_selo selo_anterior_v413 kernel_manifesto_anterior_v413 delta_bn util_bn autorizacao_bn; do
    tem_pino "$k" || aguarda "o PINO $k nao esta em PINOS_BN_v415.json (diff_e_pinos_bn_v415.py) e retomar com CHAIN_DE=$1"
    a=$(pino "$k"); p=$(pinop "$k")
    if [ -z "$a" ] || [ "$a" = "None" ] || [ -z "$p" ] || [ "$p" = "None" ]; then aguarda "o pino $k esta' pendente (NAO_PREPARADO) em PINOS_BN_v415.json: rodar diff_e_pinos_bn_v415.py quando o insumo existir e retomar com CHAIN_DE=$1"; fi
    b=$(UV sha256 "$p"); [ "$a" = "$b" ] || parar "o pino $k diverge do arquivo (pino $a != arquivo $b)"
  done
  [ "$(UV sha256 "$(cygpath -w "$B/delta_bn_v415.py")")" = "$(pino delta_bn)" ] || parar "o delta_bn_v415.py em uso nao e' o pinado em PINOS_BN_v415.json"
  [ "$(UV sha256 "$(cygpath -w "$B/util_bn_v415.py")")" = "$(pino util_bn)" ] || parar "o util_bn_v415.py em uso nao e' o pinado em PINOS_BN_v415.json"
  [ "$(UV sha256 "$(cygpath -w "$B/autorizacao_bn_v415.py")")" = "$(pino autorizacao_bn)" ] || parar "o autorizacao_bn_v415.py em uso nao e' o pinado em PINOS_BN_v415.json"
  UR pendentes_vazios "$PINOS_W" || aguarda "PINOS_BN_v415.json ainda tem pendentes (o FINAL, com o recibo pre-selo, o recibo do kernel e os criterios, antes do APLICAR) e retomar com CHAIN_DE=$1"
  [ "$(pino candidato)" = "$(UV sha256 "$NOS_W\\um.py")" ] || parar "o um.py do Nos nao e' o candidato pinado em PINOS_BN (candidato $(pino candidato))"
  [ "$(UV json "$PINOS_W" recibo_pre_selo.utilizavel_como_recibo_pre_selo_do_B_n)" = "True" ] || parar "o recibo pre-selo pinado nao e' utilizavel"
  [ "$(UV json "$PINOS_W" recibo_pre_selo.veredito)" = "$(UV const VEREDITO_PRE_SELO)" ] || parar "o recibo pre-selo pinado nao tem o veredito exato do passo simples"
  RPS=$(pino recibo_pre_selo); CRI=$(pino criterios)
  W_ESB=$(pinop esboco_R3_7); W_CRI=$(pinop criterios); W_RPS=$(pinop recibo_pre_selo)
  W_SELO=$(pinop selo_anterior_v413); W_KMAN=$(pinop kernel_manifesto_anterior_v413)
  W_KR=$(pinop kernel_recibo); KRSHA=$(pino kernel_recibo)
  echo "  recibo do kernel ($(UV json "$W_KR" contrato); sha256 LIDO NA HORA, igual ao pino): $KRSHA"
  [ "$(UV json "$W_KR" contrato)" = "KERNEL_RECIBO_R3_7" ] && [ "$(UV json "$W_KR" residuo_fora_do_manifesto.declaracao.sha256)" = "$(pino residuo_fora_do_manifesto)" ] \
    || parar "o recibo do kernel nao e' o KERNEL_RECIBO_R3_7 que cita a declaracao do residuo pinada em PINOS_BN_v415.json (sem isso o esboco R3.7 recusa a remocao, N1l)"
  echo "  $(UV json "$PINOS_W" residuo_fora_do_manifesto.frase) (declaracao pinada, sha256 $(pino residuo_fora_do_manifesto)); esboco R3.7: $(pino esboco_R3_7)"
  ARV=$(UV json "$W_KR" arvore) || true
  [ -n "$ARV" ] && [ -d "$(cygpath -u "$ARV")" ] || aguarda "a arvore so-fontes do recibo do kernel (campo arvore) nao existe mais: refaze-la (gerar_kernel_recibo_e_criterios_v415.py, sem build; ato da gerencia) e retomar com CHAIN_DE=$1"
  BATD_W=$(UV const BATERIA_POS_SELO_DIR); BATD=$(cygpath -u "$BATD_W")
  if [ ! -e "$BATD/BATERIA_VINCULO_v415.json" ]; then
    mkdir -p "$BATD"
    $PY "$(pinop gerador_bateria)" --base "$(pinop bateria_base_R2)" --base-sha256 "$(pino bateria_base_R2)" --versao v415 --nos "$NOS_W" \
        --driver "$(pinop driver_t12_t14)" --pinos-bn "$PINOS_W" --pino-saida "$BATD_W\\PINO_UM_PY_v415.json" --saida "$BATD_W\\BATERIA_VINCULO_v415.json" > "$SEL/gerar_bateria_v415_out.txt" 2>&1 \
      || { cut -c1-300 "$SEL/gerar_bateria_v415_out.txt"; parar "o gerador da bateria (pino gerador_bateria) recusou: o Nos nao e' o candidato pinado em PINOS_BN, ou o selo nao pina o um.py (saida em $SEL/gerar_bateria_v415_out.txt)"; }
    $PY "$B/gravar_pino_bateria_v415.py" "$BATD_W\\BATERIA_VINCULO_v415.json" "$BATD_W\\PINO_UM_PY_v415.json" "$BATD_W\\PINOS_BATERIA_v415.json" || parar "nao gravei o pino ao lado da bateria da v415"
    echo "  bateria da v415 GERADA por script em $BATD (pino ao lado: PINOS_BATERIA_v415.json)"
  fi
  [ -f "$BATD/PINOS_BATERIA_v415.json" ] || parar "a bateria da v415 existe sem o pino ao lado: nao se sabe quem a gerou"
  W_BAT="$BATD_W\\BATERIA_VINCULO_v415.json"; BAT=$(UV sha256 "$W_BAT")
  [ "$BAT" = "$(UV pino "$BATD_W\\PINOS_BATERIA_v415.json" bateria sha256)" ] || parar "a bateria da v415 em disco diverge do pino gravado quando foi gerada"
  echo "  bateria da v415 (sha256 LIDO NA HORA, igual ao pino ao lado): $BAT"
}
echo "== 0. guardas do B(n) $(date +%T)"
NV=$(UV nos_versao) || true
[ "$NV" = "v415 SELO_PINA_O_UM_PY" ] || parar "o Nos nao esta' na v415 selada (o selo pinando o um.py do disco): '$NV' -- o B(n) pos-selo so' roda depois da instalacao da v415"
STD="$(cygpath -u "$NOS_W")/rodada_v415_stdout.txt"
[ -f "$STD" ] || parar "sem o stdout da rodada no Nos ($STD): a instalacao o leva"
grep -q '^RITO_RC=' "$STD" || parar "o rito da v415 nao acabou (sem RITO_RC= em $STD)"
tail -3 "$STD" | cut -c1-240
for f in b3_recibo_v415.py recibo_parada_v415.py recibo_religamento_v415.py evento_c1_b3_v415.py fechar_bn_v415.py gravar_pino_bateria_v415.py saude_bancada.py util_bn_v415.py delta_bn_v415.py autorizacao_bn_v415.py aviso_f06_v415.py; do
  [ -f "$B/$f" ] || parar "ferramenta ausente: $B/$f"; done
if quer 10; then
echo "== 10. B(n) da Bancada, ENSAIO pos-selo, passo simples v413 -> v415, esboco R3.7 (nada e' gravado na Bancada) $(date +%T)"
UR saude_do_dia "$SAUDE_W" || aguarda "portao C: sem uma conferencia A de HOJE em $SAUDE_W (python -I -B -X utf8 saude_bancada.py --saida <essa pasta>; so' leitura) e retomar com CHAIN_DE=10"
b3_prepara 10
SAIDA_E="$PK/bancada_B3_ensaio_$(date +%Y%m%d_%H%M%S)"
set +e
$PY "$W_ESB" --bancada "$BANC_W" --producao --nos "$NOS_W" --versao v415 --fase pos_selo --modo ensaio --bateria "$W_BAT" --bateria-sha256 "$BAT" \
    --recibo-pre-selo "$W_RPS" --recibo-pre-selo-sha256 "$RPS" --selo-anterior "$W_SELO" --kernel-manifesto-anterior "$W_KMAN" \
    --kernel-recibo "$W_KR" --kernel-recibo-sha256 "$KRSHA" --criterios "$W_CRI" --criterios-sha256 "$CRI" \
    --saida "$(cygpath -w "$SAIDA_E")" > "$SEL/b3_ensaio_out.txt" 2>&1; b3=$?
set -e
tail -4 "$SEL/b3_ensaio_out.txt" | cut -c1-410
[ "$b3" = "0" ] || parar "o B(n) ENSAIO reprovou (rc=$b3): saida inteira em $SEL/b3_ensaio_out.txt"
$PY "$B/b3_recibo_v415.py" "$(cygpath -w "$SEL/b3_ensaio_out.txt")" ensaio || parar "o recibo do B(n) ENSAIO nao confere"
fi
if quer 10a; then
echo "== 10-bis-a. a parada do servico da Bancada Um, com recibo"
RP="$SERV/RECIBO_PARADA_v415.json"
[ -f "$RP" ] || aguarda "sem o recibo da PARADA ($RP): gerar com recibo_parada_v415.py (V415_AUTORIZACAO_ARQ, V415_AUTORIZACAO_SHA256, V415_EVENTO_DECISAO, V415_EVENTO_DECISAO_HASH; V415_PARADA=parar_pelo_pid (o script le o PID da porta, confere a linha de comando e a hora de criacao, e o para pelo PID; --seco antes) | registrar_pid_parado | ja_fora_do_ar). Nunca por nome"
UR porta_fechada > /dev/null || parar "o servico da Bancada esta no AR (a porta responde) apesar do recibo de parada"
echo "  recibo da parada: $RP (sha256 $(UV sha256 "$(cygpath -w "$RP")")); porta fechada"
fi
if quer 10b; then
echo "== 10-bis. B(n) APLICAR, passo simples v413 -> v415, esboco R3.7 (grava o manifesto B22 na Bancada de producao: backup de bytes, rollback se falhar) $(date +%T)"
[ "$B3_AUTORIZADO" = "sim" ] || aguarda "o APLICAR nao esta autorizado: evento c1 (evento_c1_b3_v415.py, depois do ENSAIO) + a autorizacao do operador (a fala por bytes e o evento da gerencia). Definir B3_AUTORIZADO=sim, EVENTO=<seq> e EVENTO_HASH=<hash16>, com o servico parado e o recibo da parada, e retomar com CHAIN_DE=10b"
[ -n "$EVENTO" ] && [ -n "$EVENTO_HASH" ] || aguarda "faltam EVENTO e EVENTO_HASH (o evento_c1_b3_v415.py imprime EVENTO=<seq> EVENTO_HASH=<hash16>)"
[ -f "$SERV/RECIBO_PARADA_v415.json" ] || aguarda "sem o recibo da parada do servico (10-bis-a)"
RPW="$SERV_W\\RECIBO_PARADA_v415.json"
MODO_P=$(UV json "$RPW" modo) || true
case "$MODO_P" in pelo_pid|ja_fora_do_ar) ;; *) parar "o recibo da parada nao diz o modo (pelo_pid | ja_fora_do_ar): '$MODO_P'";; esac
$PY "$B/autorizacao_bn_v415.py" recibo "$RPW" || parar "a autorizacao do operador gravada no recibo da parada nao se reconfere (a fala por sha256 e o evento no livro conferido inteiro)"
[ -f "$SEL/b3_ensaio_out.txt" ] || aguarda "sem o ENSAIO pos-selo (10): a ordem e' ENSAIO -> evento -> APLICAR"
b3_prepara 10b
$PY "$B/b3_recibo_v415.py" "$(cygpath -w "$SEL/b3_ensaio_out.txt")" ensaio > /dev/null || parar "o ENSAIO pos-selo nao confere: o APLICAR so' vem depois de um ensaio que passa"
REC_E=$(UV recibo_do_stdout "$(cygpath -w "$SEL/b3_ensaio_out.txt")")
UR evento_depois_do_ensaio "$EVENTO" "$EVENTO_HASH" "$REC_E" || parar "o evento $EVENTO nao confere no livro (hash, autor, tipo) ou nao e' posterior ao fim do recibo do ensaio"
UR porta_fechada > /dev/null || parar "o servico esta no AR: o APLICAR exige o servico parado (o esboco recusa SERVICO_NO_AR)"
SAIDA_B3="$PK/bancada_B3"; k=1; while [ -e "$SAIDA_B3" ]; do k=$((k+1)); SAIDA_B3="$PK/bancada_B3_$k"; done
echo "  saida do B(n): $SAIDA_B3 (pasta nova)"
set +e
$PY "$W_ESB" --bancada "$BANC_W" --producao --nos "$NOS_W" --versao v415 --fase pos_selo --modo aplicar --bateria "$W_BAT" --bateria-sha256 "$BAT" \
    --evento "$EVENTO" --evento-hash "$EVENTO_HASH" \
    --recibo-pre-selo "$W_RPS" --recibo-pre-selo-sha256 "$RPS" --selo-anterior "$W_SELO" --kernel-manifesto-anterior "$W_KMAN" \
    --kernel-recibo "$W_KR" --kernel-recibo-sha256 "$KRSHA" --criterios "$W_CRI" --criterios-sha256 "$CRI" \
    --saida "$(cygpath -w "$SAIDA_B3")" > "$SEL/b3_aplicar_out.txt" 2>&1; b3=$?
set -e
tail -4 "$SEL/b3_aplicar_out.txt" | cut -c1-410
[ "$b3" = "0" ] || parar "o B(n) APLICAR reprovou (rc=$b3): saida inteira em $SEL/b3_aplicar_out.txt; NADA foi restaurado por esta cadeia (o esboco faz o seu rollback)"
$PY "$B/b3_recibo_v415.py" "$(cygpath -w "$SEL/b3_aplicar_out.txt")" aplicar || parar "o recibo do B(n) APLICAR nao confere"
fi
if quer 10c; then
echo "== 10-ter. o religamento do servico (recibo_religamento_v415.py, pelo lancador da casa, com a placa) e a reconexao dos adaptadores MCP (ato do operador)"
RR="$SERV/RECIBO_RELIGAMENTO_v415.json"
[ -f "$RR" ] || aguarda "sem o recibo do RELIGAMENTO ($RR): o recibo_religamento_v415.py religa pelo lancador da casa (C:\\IALD\\Bancada_Um\\ferramentas\\iniciar_persistente.py: sobe sempre com a placa, ordem de 21/11), confere /api/contratos (so' ele) e grava o recibo; exige a mesma autorizacao da parada; --seco antes; reconectar os MCP e' ato do operador"
echo "  recibo do religamento: $RR (sha256 $(UV sha256 "$(cygpath -w "$RR")"))"
fi
if quer 11; then
echo "== 11. fechar: os tres recibos do B(n) juntos, achados pela funcao da custodia, o pino conjunto com o evento e a reconferencia (fechar_bn_v415.py) $(date +%T)"
RR_W="$SERV_W\\RECIBO_RELIGAMENTO_v415.json"
[ -f "$(cygpath -u "$RR_W")" ] || aguarda "sem o recibo do religamento (10-ter): o passo 11 nao fecha sem ele"
PIDR=$(UV json "$RR_W" pid) || true
UR pid_vivo_um_bancada "$PIDR" > /dev/null || parar "portao C: o PID do recibo do religamento ($PIDR) nao esta' vivo como um_bancada.py"
set +e
if [ -n "$V415_ENTREGA_DIR" ]; then $PY "$B/fechar_bn_v415.py" --entrega "$V415_ENTREGA_DIR"; rcf=$?; else $PY "$B/fechar_bn_v415.py"; rcf=$?; fi
set -e
if [ "$rcf" = "2" ]; then aguarda "fechar_bn_v415.py: o elo B(n) nao esta' completo (faltam recibos; nada foi gravado)"; fi
[ "$rcf" = "0" ] || parar "fechar_bn_v415.py falhou (rc=$rcf)"
echo "FALTA (ato da gerencia): o aviso F0.6 no quadro apontando o pino conjunto e os tres recibos: $PY \"$B/aviso_f06_v415.py\""
fi
echo "== FIM $(date +%T)"
