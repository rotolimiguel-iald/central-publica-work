# -*- coding: utf-8 -*-
# [AUTORAL v415, 25/11/2026, ajudante do pos-selo da gerencia c1] molde v413/bancada/fechar_bn_v413.py (o passo 11: os tres recibos conferidos JUNTOS, o pino conjunto com o seq do evento, a reconferencia depois do nascimento, a tolerancia a repeticao
# bancada_B3_<k>, a trava rc 2 sem gravar nada), no CAMINHO COMUM (sem salto e sem cadeia) e com a conferencia a mais que a v415 pede: os tres recibos tem de ser ACHADOS pela funcao da propria custodia (G1: fatos.recibos_bn_resolvidos, importada so'
# para ler, nunca editada), um por papel, com o mesmo sha16 do pino.
"""fechar_bn_v415.py -- o passo 11 do B(n) da v415 (v413 -> v415, B22):
  (1) o recibo do APLICAR: glob em v415\\bancada_B3 e v415\\bancada_B3_<k>; so' os de veredito EXATO do APLICAR (REPINADA_B22__APLICADA__...); exatamente 1 cujo manifesto novo e' o sha do canonical_contracts.json da producao AGORA; o anterior e' o B21 da v413
      que o recibo pre-selo pinado viu; o evento c1 dele conferido no livro INTEIRO;
  (2) o recibo da PARADA (pid, porta, porta_fechada, hora, modo, autorizacao reconferida) e (3) o do RELIGAMENTO (versao v415, o deployment e o manifesto novo do APLICAR, o recibo do 10-bis por sha, pid VIVO e do um_bancada.py: o portao C);
      sem qualquer um: rc 2 e NADA e' gravado;
  (4) a funcao da G1 (custodia_g1.fatos.recibos_bn_resolvidos) acha UM recibo por papel e os sha16 sao os dos tres acima (senao rc 1: a custodia nao fecharia o elo);
  (5) grava PINO_RECIBOS_B22_v415.json (em bn_pos_selo) com caminho, sha256 e bytes dos tres e o evento {seq, hash}; rele os tres e o pino e compara; se o pino ja existe igual, nao regrava; se existe diferente, PARA (rc 1);
  (6) com --entrega <pasta> (decisao da gerencia; nao ha pedido do Codex em aberto para a v415) copia os tres recibos e o pino para ela e confere as copias por sha256.
uso: python -I -B -X utf8 fechar_bn_v415.py [--entrega <pasta>]   (rc 0 fechado; 2 faltam recibos, nada gravado; 1 divergencia)"""
import argparse
import glob
import json
import os
import shutil
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import autorizacao_bn_v415 as AU  # noqa: E402
import delta_bn_v415 as DBN  # noqa: E402
import util_bn_v415 as U  # noqa: E402

sha = U.sha256_arquivo
CUSTODIA_TOOLS = os.path.join(os.path.dirname(DBN.WK), "tools")


def recibos_b3():
    prob, out = [], {}
    man_disco = sha(DBN._BANCADA_CONTRATOS)
    try:
        pre = U.ler_json(DBN.PINOS_BN_ARQ)["recibo_pre_selo"]
        dep_anterior = (pre.get("bancada_pina") or {}).get("deployment_id")
        if not dep_anterior:
            raise KeyError("recibo_pre_selo.bancada_pina.deployment_id")
    except (OSError, KeyError, ValueError) as e_:
        dep_anterior = None
        prob.append("PINOS_BN_v415.json sem o recibo pre-selo pinado (o B21 anterior): %r" % (e_,))
    cands = sorted(glob.glob(os.path.join(DBN.V415, "bancada_B3", "RECIBO_SINCRONIZACAO_%s_*.json" % DBN.UM_VERSION_BN)) + glob.glob(os.path.join(DBN.V415, "bancada_B3_[0-9]*", "RECIBO_SINCRONIZACAO_%s_*.json" % DBN.UM_VERSION_BN)))
    ap = [p_ for p_ in cands if (lambda j_: j_.get("veredito") == DBN.VEREDITO_APLICAR and (j_.get("manifesto_novo") or {}).get("sha256") == man_disco)(U.ler_json(p_))]
    if len(ap) != 1:
        prob.append("exige exatamente 1 recibo do APLICAR (veredito %s) cujo manifesto novo e' o do disco (%s); achados %d entre %s" % (DBN.VEREDITO_APLICAR, man_disco[:16], len(ap), [os.path.relpath(x_, DBN.V415) for x_ in cands]))
    else:
        r = U.ler_json(ap[0])
        ma = r.get("manifesto_anterior") or {}
        if not (r.get("modo") == "aplicar" and r.get("fase") == "pos_selo" and r.get("versao_alvo") == DBN.UM_VERSION_BN and (r.get("bateria_resultado") or {}).get("veredito") == "BATERIA_PASSA" and r.get("aplicacao")
                and ma.get("version") == DBN.BANCADA_ANTERIOR and ma.get("deployment_id") == dep_anterior and not r.get("salto") and DBN.RE_DEPLOYMENT_NOVO.match(str((r.get("manifesto_novo") or {}).get("deployment_id") or ""))):
            prob.append("o recibo do APLICAR nao e' o da v413 (B21 %s) -> v415 com a bateria passando e sem salto: %s" % (dep_anterior, os.path.basename(ap[0])))
        ev = r.get("evento_c1") or {}
        try:
            e_ = U.livro_conferido(DBN.QUADRO)["eventos"].get(ev.get("evento")) or {}
            if not (ev.get("verificado") is True and str(e_.get("hash")) == str(ev.get("hash")) and e_.get("quem") == "claude-c1" and e_.get("tipo") == "SINCRONIZACAO_BANCADA" and (e_.get("dados") or {}).get("versao") == DBN.UM_VERSION_BN):
                prob.append("o evento c1 do recibo do APLICAR (%r) nao confere no livro do quadro conferido inteiro" % (ev.get("evento"),))
        except ValueError as exc:
            prob.append("o livro do quadro nao confere: %s" % exc)
        out["aplicar"] = {"path": ap[0], "sha256": sha(ap[0]), "bytes": os.path.getsize(ap[0]), "veredito": r.get("veredito"), "manifesto_novo_sha256": (r.get("manifesto_novo") or {}).get("sha256"),
                          "deployment_id": (r.get("manifesto_novo") or {}).get("deployment_id"), "evento": ev.get("evento"), "evento_hash": ev.get("hash"), "bateria": (r.get("bateria_resultado") or {}).get("veredito"), "anterior": dep_anterior}
    pp = os.path.join(DBN.SERVICO_DIR, "RECIBO_PARADA_%s.json" % DBN.UM_VERSION_BN)
    rp = os.path.join(DBN.SERVICO_DIR, "RECIBO_RELIGAMENTO_%s.json" % DBN.UM_VERSION_BN)
    if not os.path.exists(pp):
        prob.append("sem o recibo da PARADA do servico (10-bis-a): %s" % pp)
    else:
        d = U.ler_json(pp)
        if not (d.get("pid") and d.get("porta_fechada") is True and d.get("porta") == DBN.PORTA and d.get("hora") and d.get("modo") in ("pelo_pid", "ja_fora_do_ar")):
            prob.append("o recibo da parada nao traz pid, porta, porta_fechada true, hora e modo")
        try:
            AU.reconferir(d["autorizacao_conferida"])
        except (AU.AutorizacaoRecusada, KeyError, OSError, ValueError) as exc:
            prob.append("a autorizacao do recibo da parada nao se reconfere (fala por sha256 e evento no livro): %r" % (exc,))
        out["parada"] = {"path": pp, "sha256": sha(pp), "bytes": os.path.getsize(pp), "hora": d.get("hora"), "pid": d.get("pid"), "modo": d.get("modo")}
    if not os.path.exists(rp):
        prob.append("sem o recibo do RELIGAMENTO do servico (10-ter): %s" % rp)
    else:
        d = U.ler_json(rp)
        esp = out.get("aplicar") or {}
        if not (d.get("versao_servida") == DBN.UM_VERSION_BN and d.get("manifesto_sha256") and d.get("manifesto_sha256") == esp.get("manifesto_novo_sha256") and (d.get("identidade") or {}).get("deployment_id") == esp.get("deployment_id")
                and (d.get("recibo_do_10_bis") or {}).get("sha256") == esp.get("sha256") and d.get("pid") and d.get("hora")):
            prob.append("o recibo do religamento nao traz a versao servida v415, o deployment e o manifesto novo do APLICAR, o recibo do 10-bis por sha, pid e hora")
        vivo = U.processo(int(d["pid"])) if str(d.get("pid", "")).isdigit() else None
        if not (vivo and "um_bancada.py" in vivo.get("linha_de_comando", "")):
            prob.append("portao C: o PID do recibo do religamento (%r) nao esta' vivo como um_bancada.py" % (d.get("pid"),))
        out["religamento"] = {"path": rp, "sha256": sha(rp), "bytes": os.path.getsize(rp), "versao_servida": d.get("versao_servida"), "manifesto_sha256": d.get("manifesto_sha256"), "pid": d.get("pid"),
                              "pid_vivo": bool(vivo), "modo_da_placa": d.get("modo_da_placa")}
    return out, prob


def achados_pela_g1(cen=None):
    """a funcao da custodia (so' leitura): {papel: {caminho, rel, sha16}} e os problemas dela. cen=None: a Central de verdade; um caminho: uma raiz de ensaio."""
    if CUSTODIA_TOOLS not in sys.path:
        sys.path.insert(0, CUSTODIA_TOOLS)
    from custodia_g1 import fatos as FG  # noqa: E402
    from custodia_g1.caminhos import Caminhos  # noqa: E402
    return FG.recibos_bn_resolvidos(Caminhos({"CEN": cen} if cen else {}), DBN.UM_VERSION_BN)


def main(argv, cen_g1=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--entrega", default=None)
    a = ap.parse_args(argv)
    B3, PB3 = recibos_b3()
    if PB3:
        print("FECHAR RECUSADO -- o elo B(n) da Bancada nao esta' completo (nada foi gravado):")
        for x in PB3:
            print("  -", x)
        return 2
    try:
        res, pg = achados_pela_g1(cen_g1)
    except Exception as exc:   # noqa: BLE001
        print("FECHAR RECUSADO -- nao li a funcao da custodia (custodia_g1.fatos.recibos_bn_resolvidos): %r (nada foi gravado)" % (exc,))
        return 1
    mapa = {"aplicacao": "aplicar", "parada": "parada", "religamento": "religamento"}
    dif = [("papel %s: custodia %s, pino %s" % (g, (res.get(g) or {}).get("sha16"), B3[m]["sha256"][:16])) for g, m in mapa.items() if (res.get(g) or {}).get("sha16") != B3[m]["sha256"][:16]]
    if pg or dif:
        print("FECHAR RECUSADO -- a funcao da G1 nao acha os tres recibos como o pino (um por papel, mesmo sha16): problemas %s; diferencas %s (nada foi gravado)" % (pg, dif))
        return 1
    pino = {"contrato": "PINO_RECIBOS_B%d_v415" % DBN.N_SEGUINTE, "recibos": {k_: {"path": v_["path"], "sha256": v_["sha256"], "bytes": v_["bytes"]} for k_, v_ in B3.items()},
            "evento_c1": {"seq": B3["aplicar"]["evento"], "hash": B3["aplicar"]["evento_hash"]},
            "salto": None, "de_para": {"de": B3["aplicar"]["anterior"], "para": B3["aplicar"]["deployment_id"], "manifesto_novo_sha256": B3["aplicar"]["manifesto_novo_sha256"]},
            "religamento": {"pid": B3["religamento"]["pid"], "pid_vivo_ao_fechar": B3["religamento"]["pid_vivo"], "modo_da_placa": B3["religamento"]["modo_da_placa"]},
            "achados_pela_g1": {g: {"rel": res[g]["rel"], "sha16": res[g]["sha16"]} for g in mapa},
            "nota": "os tres recibos do B(n) da v415 (passo simples v413 -> v415, B22) conferidos juntos pelo fechar_bn_v415.py e achados um por papel pela funcao da custodia"}
    pino_p = os.path.join(DBN.SAIDAS_BN_DIR, "PINO_RECIBOS_B%d_v415.json" % DBN.N_SEGUINTE)
    dados = (json.dumps(pino, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    if os.path.exists(pino_p):
        if open(pino_p, "rb").read() != dados:
            print("PARO: %s ja existe e difere do que os recibos de agora dao (outro APLICAR ou recibo trocado): decisao da gerencia; nada foi regravado" % pino_p)
            return 1
        print("o pino conjunto ja existia igual (idempotente):", pino_p)
    else:
        U.gravar_json_novo(pino_p, pino)
    for k_, v_ in pino["recibos"].items():                                  # a reconferencia depois do nascimento: os tres e o pino, relidos do disco
        assert sha(v_["path"]) == v_["sha256"] and os.path.getsize(v_["path"]) == v_["bytes"], "o recibo %s mudou depois do pino" % k_
    assert open(pino_p, "rb").read() == dados, "o pino conjunto relido nao e' o gravado"
    entregues = []
    if a.entrega:
        os.makedirs(a.entrega, exist_ok=True)
        for src in [v_["path"] for v_ in pino["recibos"].values()] + [pino_p]:
            dst = os.path.join(a.entrega, os.path.basename(src))
            if os.path.exists(dst):
                if sha(dst) != sha(src):
                    print("PARO: %s ja existe na pasta de entrega e difere do recibo: nada foi sobrescrito" % dst)
                    return 1
            else:
                shutil.copyfile(src, dst + ".tmp")
                assert sha(dst + ".tmp") == sha(src)
                os.replace(dst + ".tmp", dst)
            assert sha(dst) == sha(src)
            entregues.append({"de": src, "para": dst, "sha256": sha(dst)})
    print(json.dumps({"fechado": True, "pino": pino_p, "pino_sha256": sha(pino_p), "evento_c1": pino["evento_c1"], "entregues": entregues}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
