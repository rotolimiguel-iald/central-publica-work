# -*- coding: utf-8 -*-
# [AUTORAL v415, 25/11/2026, ajudante do pos-selo da gerencia c1] molde v412/pos_rito/b3_recibo_v412.py (CAMINHO COMUM: sem salto, sem cadeia de selos) com os consertos da v413 (o recibo pre-selo pinado e a producao que ele viu).
"""b3_recibo_v415.py -- confere o que o sincronizar_bancada.py (esboco R3.7 desde 26/11 -- antes R3.6 --, PASSO SIMPLES v413 -> v415, SEM salto e SEM cadeia de selos) imprimiu: a ULTIMA linha JSON do stdout cita o recibo; o recibo e' aberto e o sha256 confere
com o impresso; a bateria PASSA; versao alvo v415, fase pos_selo, modo o pedido. Os numeros sao LIDOS do recibo e do delta_bn, nunca digitados aqui:
  (1) manifesto_anterior.version == v413 e o deployment == o que o recibo pre-selo PINADO viu (B21-v413-GPU3, lido do PINOS_BN); n = a geracao dele + 1 == N_SEGUINTE (22);
  (2) o manifesto anterior do recibo == o que o recibo pre-selo pinado viu, por sha256 (a producao nao mudou entre o pre-selo e agora); o recibo pre-selo do recibo e' o pinado;
  (3) o recibo NAO declara salto nem cadeia de selos; (4) o veredito EXATO: REPINADA_B22__ENSAIO__NADA_GRAVADO_NA_BANCADA (ensaio) ou REPINADA_B22__APLICADA__SERVICO_DEVE_SER_REINICIADO_COM_RECIBO (aplicar);
  (5) manifesto_novo.deployment_id == B22-v415-<data>-R1; (6) no aplicar, a pos_conferencia diz ok, versao v415 e o sha do manifesto novo; no ensaio, nenhuma aplicacao; (7) os pinos da versao da bateria sao os da v415;
  (8) [ACRESCENTADO 26/11/2026] o recibo foi feito pelo esboco pinado esboco_R3_7 (script_sha256) e o T17 PASSA no contrato KERNEL_RECIBO_R3_7 dizendo RESIDUO FORA DO MANIFESTO (R3.7): <caminhos> (a frase do pino residuo_fora_do_manifesto).
uso: python -I -B -X utf8 b3_recibo_v415.py <arquivo com o stdout do esboco> ensaio|aplicar
rc 0 = confere; rc 1 = nao confere (a cadeia PARA). Nao escreve nada. NOT_FALSIFIED nao e' a palavra da creditacao; o gate nao se move."""
import hashlib
import json
import os
import re
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import delta_bn_v415 as DBN  # noqa: E402

RX_GERACAO = re.compile(r"^B(\d+)-")


def _geracao(deployment_id):
    m = RX_GERACAO.match(str(deployment_id or ""))
    return int(m.group(1)) if m else None


def main(argv, pinos_arq=None):
    if len(argv) != 3 or argv[2] not in ("ensaio", "aplicar"):
        print("uso: b3_recibo_v415.py <stdout> ensaio|aplicar   (sem terceiro argumento: a v415 e' um passo simples, sem cadeia de selos)")
        return 1
    modo = argv[2]
    linhas = [l for l in open(argv[1], encoding="utf-8", errors="replace").read().splitlines() if l.strip().startswith("{")]
    if not linhas:
        print("B(n) %s: o stdout nao traz a linha JSON do esboco" % modo)
        return 1
    try:
        imp = json.loads(linhas[-1])
    except ValueError as e:
        print("B(n) %s: a ultima linha JSON nao le: %r" % (modo, e))
        return 1
    rp = imp.get("recibo")
    if not rp or not os.path.isfile(rp):
        print("B(n) %s: sem recibo (veredito %r, recusa %r)" % (modo, imp.get("veredito"), imp.get("recusa")))
        return 1
    raw = open(rp, "rb").read()
    if hashlib.sha256(raw).hexdigest() != imp.get("recibo_sha256"):
        print("B(n) %s: o sha256 do recibo nao confere com o impresso" % modo)
        return 1
    r = json.loads(raw.decode("utf-8"))
    bat = (r.get("bateria_resultado") or {}).get("veredito")
    ver = str(r.get("veredito") or "")
    prob = []
    if os.path.basename(rp).startswith("RECUSA_"):
        prob.append("o arquivo e' uma RECUSA")
    if r.get("versao_alvo") != DBN.UM_VERSION_BN or r.get("fase") != "pos_selo" or r.get("modo") != modo:
        prob.append("versao/fase/modo do recibo: %r %r %r" % (r.get("versao_alvo"), r.get("fase"), r.get("modo")))
    if bat != "BATERIA_PASSA":
        prob.append("bateria: %r" % bat)
    ma = r.get("manifesto_anterior") or {}
    m = _geracao(ma.get("deployment_id"))
    n = (m + 1) if m is not None else None
    if ma.get("version") != DBN.BANCADA_ANTERIOR:
        prob.append("a Bancada de producao nao pinava a v413 (manifesto_anterior %r %r): o B(n) da v415 e' o passo simples v413 -> v415" % (ma.get("version"), ma.get("deployment_id")))
    if n != DBN.N_SEGUINTE:
        prob.append("a geracao do B novo (%r) nao e' a esperada (%r)" % (n, DBN.N_SEGUINTE))
    try:
        pinos = json.load(open(pinos_arq or DBN.PINOS_BN_ARQ, encoding="utf-8"))
        pr = pinos["recibo_pre_selo"]
        prb = open(pr["path"], "rb").read()
        if hashlib.sha256(prb).hexdigest() != pr["sha256"]:
            prob.append("o recibo pre_selo em disco diverge do pino (%s)" % pr["path"])
        else:
            pre = json.loads(prb.decode("utf-8"))
            mp = pre.get("manifesto_anterior") or {}
            if (mp.get("sha256"), mp.get("deployment_id"), mp.get("version")) != (ma.get("sha256"), ma.get("deployment_id"), ma.get("version")):
                prob.append("o manifesto anterior do recibo (%s %s) != o do recibo pre_selo pinado (%s %s): a Bancada de producao mudou desde o pre_selo" % (
                    ma.get("deployment_id"), str(ma.get("sha256"))[:16], mp.get("deployment_id"), str(mp.get("sha256"))[:16]))
        if (pr.get("bancada_pina") or {}).get("deployment_id") != ma.get("deployment_id"):
            prob.append("o deployment anterior do recibo (%r) != o que o PINOS_BN registra para a Bancada (%r)" % (ma.get("deployment_id"), (pr.get("bancada_pina") or {}).get("deployment_id")))
        if ((r.get("recibo_pre_selo") or {}).get("sha256")) != pr["sha256"]:
            prob.append("o recibo pre_selo do recibo (%s) nao e' o pinado (%s)" % (str((r.get("recibo_pre_selo") or {}).get("sha256"))[:16], pr["sha256"][:16]))
    except (OSError, KeyError, TypeError, ValueError) as e:
        prob.append("nao li o recibo pre_selo pinado em PINOS_BN_v415.json: %r" % (e,))
    try:   # (8) [26/11] o esboco R3.7 pinado e o residuo dito no T17
        e7 = pinos["esboco_R3_7"]["sha256"]
        frase = pinos["residuo_fora_do_manifesto"]["frase"]
        if not e7 or r.get("script_sha256") != e7:
            prob.append("o recibo nao foi feito pelo esboco R3.7 pinado (script_sha256 %s, pino esboco_R3_7 %s)" % (str(r.get("script_sha256"))[:16], str(e7)[:16]))
        t17 = [t for t in ((r.get("bateria_resultado") or {}).get("testes") or []) if isinstance(t, dict) and t.get("id") == "T17_LEAN_KERNEL"]
        if not (frase and len(t17) == 1 and t17[0].get("resultado") == "PASSA" and frase in str(t17[0].get("detalhe") or "")
                and (t17[0].get("kernel_recibo") or {}).get("contrato") == "KERNEL_RECIBO_R3_7"):
            prob.append("o T17 do recibo nao PASSA no contrato KERNEL_RECIBO_R3_7 dizendo %r" % (frase,))
    except (NameError, KeyError, TypeError) as e:
        prob.append("nao li os pinos esboco_R3_7 e residuo_fora_do_manifesto em PINOS_BN_v415.json: %r" % (e,))
    if r.get("salto") or r.get("cadeia_de_selos"):
        prob.append("o recibo declara salto ou cadeia de selos: a v415 e' um passo simples (a Bancada pina a v413, o Nos e a v415)")
    esperado = DBN.VEREDITO_ENSAIO_POS_SELO if modo == "ensaio" else DBN.VEREDITO_APLICAR
    if ver != esperado:
        prob.append("o veredito %r nao e' o esperado %r" % (ver, esperado))
    mn = r.get("manifesto_novo") or {}
    if not DBN.RE_DEPLOYMENT_NOVO.match(str(mn.get("deployment_id") or "")):
        prob.append("manifesto_novo.deployment_id=%r (esperado B%d-%s-<data>-R1)" % (mn.get("deployment_id"), DBN.N_SEGUINTE, DBN.UM_VERSION_BN))
    ap = r.get("aplicacao")
    if modo == "aplicar":
        pc = (ap or {}).get("pos_conferencia") or {}
        if not ap:
            prob.append("o aplicar nao traz a aplicacao")
        elif not (pc.get("ok") is True and pc.get("canonical_version") == DBN.UM_VERSION_BN and pc.get("canonical_manifest_sha256") == mn.get("sha256")):
            prob.append("a pos_conferencia do aplicar nao diz ok, versao v415 e o sha do manifesto novo: %r" % {k: pc.get(k) for k in ("ok", "canonical_version", "canonical_manifest_sha256")})
    elif ap:
        prob.append("o ENSAIO traz uma aplicacao (nada podia ter sido gravado)")
    pv = (r.get("bateria") or {}).get("pinos_da_versao") or {}
    if pv.get("versao") != DBN.UM_VERSION_BN or pv.get("declarados") is not True or pv.get("conferidos_contra_o_nos_lido") is not True:
        prob.append("os pinos da versao da bateria nao sao os da v415 conferidos contra o Nos lido: %r" % {k: pv.get(k) for k in ("declarados", "versao", "conferidos_contra_o_nos_lido")})
    print("B(n) %s: veredito=%s bateria=%s recibo=%s sha16=%s manifesto_novo=%s anterior=%s" % (modo, ver, bat, rp, str(imp.get("recibo_sha256", ""))[:16], (mn.get("sha256") or "")[:16], ma.get("deployment_id")))
    for p in prob:
        print("  PROBLEMA:", p)
    return 1 if prob else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv))
