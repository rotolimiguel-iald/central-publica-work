# -*- coding: utf-8 -*-
# [AUTORAL v415, 25/11/2026, ajudante do pos-selo da gerencia c1] molde v413/bancada/diff_e_pinos_bn_v413.py, no CAMINHO COMUM: sem cadeia de selos e sem delta principal; o candidato e' o um.py da rodada (CANDIDATO_v415.json); os dois diffs da v415
# (DIFF_v413_v415.diff e DIFF_KERNEL_v415.txt) sao da cadeia principal (diffs_v415.py), nao deste script.
"""diff_e_pinos_bn_v415.py -- grava PINOS_BN_v415.json (os sha256 que o elo B(n) pede, LIDOS dos arquivos por script; path e sha256 recalculados aqui; nada digitado). Os pinos:
  o esboco R3.6 (+ R3.5 registro), o gerador, o driver e a base R2 da bateria (herdados do PINOS_BN_v413.json e RECALCULADOS dos arquivos); o anterior do UM.PY = a v413 (selo e manifesto do kernel em v415\\base_v413, conferidos um contra o outro);
  o anterior da BANCADA = o B21 da v413 que a producao pina AGORA (o PINOS e' gerado ANTES do APLICAR); o recibo pre-selo (PINO_RECIBO_PRE_SELO_v415.json: utilizavel, veredito exato, v413, a Bancada que ele viu e' a de hoje) e a bateria do pre-selo (a da v413);
  o candidato (o um.py da rodada, de CANDIDATO_v415.json) e o proprio CANDIDATO_v415.json; o recibo do kernel (KERNEL_RECIBO_v415.json) e os criterios (CRITERIOS_v415.json), do gerador gerar_kernel_recibo_e_criterios_v415.py;
  o delta_bn_v415.py, o util_bn_v415.py e o autorizacao_bn_v415.py (o pos-selo recusa um deles trocado). Nao ha pino cadeia_de_selos (passo simples). Backup de bytes do PINOS_BN anterior antes de regravar. Recusa -O (as guardas sao assert).
  [ACRESCENTADO 26/11/2026] o esboco que o POS-SELO chama e' o R3.7 (pino esboco_R3_7: o arquivo derivado, conferido contra DIFERENCAS_R3_6_R3_7.json; o esboco_R3_6 fica como a base da derivacao e o do pre-selo)
  e a declaracao do residuo fora do manifesto (pino residuo_fora_do_manifesto: RESIDUO_FORA_DO_MANIFESTO_v415.json; o recibo do kernel tem de ser o KERNEL_RECIBO_R3_7 e cita-la por sha256).
rc 0: FINAL (pendentes == []); rc 3: gravado com pendentes (o bn_v415.sh so' roda o 10 com o FINAL); rc 1: recusa.
uso: python -I -B -X utf8 diff_e_pinos_bn_v415.py"""
import sys

if sys.flags.optimize:
    raise SystemExit("RECUSO: rodar sem -O / PYTHONOPTIMIZE (as guardas sao assert)")
sys.dont_write_bytecode = True
import json
import os
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import delta_bn_v415 as DBN  # noqa: E402
import util_bn_v415 as U  # noqa: E402

sha = U.sha256_arquivo


def main():
    f = lambda p, **kw: U.pinar(p, **kw) if (p and os.path.exists(p)) else {"path": p, "sha256": None, "estado": "NAO_PREPARADO"}
    pendentes, pn = [], {}
    # o anterior da BANCADA: a producao ainda pina a v413 (B21)
    assert DBN.BANCADA_PINA_HOJE["version"] == DBN.BANCADA_ANTERIOR and DBN.BANCADA_PINA_HOJE["n"] == DBN.N_SEGUINTE - 1, ("a Bancada de producao ja nao pina o B21 da v413 (o PINOS_BN e' gerado antes do APLICAR)", DBN.BANCADA_PINA_HOJE)
    man_raw = open(DBN._BANCADA_CONTRATOS, "rb").read()
    man = json.loads(man_raw)
    pn["bancada_anterior_v413"] = {"deployment_id": man.get("deployment_id"), "version": (man.get("canonical") or {}).get("version"), "manifesto_sha256": U.sha256_bytes(man_raw),
                                   "um_py_pinado": ((man.get("canonical") or {}).get("script") or {}).get("sha256"), "seal_sha_pinado": ((man.get("canonical") or {}).get("seal") or {}).get("sha256"),
                                   "nota": "o anterior da Bancada e' a v413 (B21, deployment lido do canonical_contracts.json da producao, so' leitura); a v414 nao e' anterior de nada"}
    # os pinos herdados da cadeia anterior (recalculados do arquivo)
    p13 = U.ler_json(DBN.PINOS_BN_V413_ARQ)
    for k in ("esboco_R3_6", "esboco_R3_5", "gerador_bateria", "driver_t12_t14", "bateria_base_R2"):
        d = p13[k]
        assert os.path.exists(d["path"]) and sha(d["path"]) == d["sha256"], ("o pino herdado da v413 diverge do arquivo", k)
        pn[k] = f(d["path"], origem="PINOS_BN_v413.json[%s] (recalculado do arquivo)" % k)
    cj = U.ler_json(os.path.join(os.path.dirname(pn["esboco_R3_6"]["path"]), "CONTROLES_R3_6.json"))
    assert cj.get("veredito") == "R3_6_CONFERIDA_POR_SCRIPT" and cj["modulos"]["R3_6"]["sha256"] == pn["esboco_R3_6"]["sha256"], "o esboco R3.6 pinado nao e' o que os controles da R3.6 conferiram"
    # [ACRESCENTADO 26/11/2026] o esboco do POS-SELO: o R3.7, derivado do R3.6 pinado (a base) por gerar_R3_7.py; o registro da derivacao amarra as duas pontas
    if os.path.exists(DBN.ESBOCO_R3_7) and os.path.exists(DBN.DIFERENCAS_R3_7):
        dif = U.ler_json(DBN.DIFERENCAS_R3_7)
        assert (dif.get("base") or {}).get("sha256") == pn["esboco_R3_6"]["sha256"] and (dif.get("resultado") or {}).get("sha256") == sha(DBN.ESBOCO_R3_7), "o esboco R3.7 em disco nao e' a derivacao que DIFERENCAS_R3_6_R3_7.json registra a partir do R3.6 pinado"
        pn["esboco_R3_7"] = f(DBN.ESBOCO_R3_7, base="esboco_R3_6", revisao="R3.7 (26/11/2026)", diferencas=f(DBN.DIFERENCAS_R3_7), gerador=f(DBN.GERADOR_R3_7), n_substituicoes=dif.get("n_substituicoes"),
                              nota="o esboco que o pos-selo chama (10 e 10b); o R3.6 e' a base da derivacao e o esboco do pre-selo")
    else:
        pn["esboco_R3_7"] = {"path": DBN.ESBOCO_R3_7, "sha256": None, "estado": "NAO_PREPARADO", "motivo": "bancada_vinculo_12out\\R3_7\\gerar_R3_7.py nao gravou o R3.7 e o registro da derivacao"}
        pendentes.append("esboco_R3_7")
    # o anterior do UM.PY: a v413 (copias de bytes)
    selo, kman, uma = (os.path.join(DBN.BASE_UM_PY_ANTERIOR, n) for n in ("um_absoluto_selo.json", "tgl_kernel_proof_manifest.json", "um.py"))
    sj = U.ler_json(selo)
    assert sj.get("um_version") == DBN.UM_PY_ANTERIOR and (sj.get("sha256") or {}).get("um.py") == sha(uma) and (sj.get("sha256") or {}).get("tgl_kernel_proof_manifest.json") == sha(kman), "o selo da base_v413 nao e' o da v413 ou nao pina o um.py e o manifesto do kernel da base"
    assert sha(selo) == (man.get("canonical") or {}).get("seal", {}).get("sha256") and sha(uma) == (man.get("canonical") or {}).get("script", {}).get("sha256"), "a base_v413 nao e' o que a Bancada pina (selo e um.py)"
    pn["selo_anterior_v413"] = f(selo, nota="o selo da v413 (custodia v415\\base_v413): --selo-anterior")
    pn["kernel_manifesto_anterior_v413"] = f(kman, nota="o manifesto do kernel da v413 (custodia): --kernel-manifesto-anterior")
    # o recibo pre-selo e a bateria do pre-selo
    if os.path.exists(DBN.PINO_RECIBO_PRE_SELO_ARQ):
        pr = U.ler_json(DBN.PINO_RECIBO_PRE_SELO_ARQ)
        assert sha(pr["path"]) == pr["sha256"], "o recibo pre-selo mudou desde o pino"
        serve = (pr.get("utilizavel_como_recibo_pre_selo_do_B_n") is True and pr.get("veredito") == DBN.VEREDITO_PRE_SELO and pr.get("versao_nos") == DBN.VERSAO_DO_PRE_SELO
                 and (pr.get("bancada_pina") or {}).get("deployment_id") == DBN.BANCADA_PINA_HOJE["deployment_id"] and (pr.get("valido_enquanto") or {}).get("bancada_pina", {}).get("manifesto_sha256") == U.sha256_bytes(man_raw)
                 and not pr.get("salto") and not pr.get("cadeia_de_selos"))
        if not serve:
            raise SystemExit("PARO: o recibo pre-selo pinado NAO serve ao B(n) (utilizavel %r, veredito %r, versao_nos %r, a Bancada de hoje %s): nada foi gravado" % (
                pr.get("utilizavel_como_recibo_pre_selo_do_B_n"), pr.get("veredito"), pr.get("versao_nos"), DBN.BANCADA_PINA_HOJE["deployment_id"]))
        pn["recibo_pre_selo"] = {"path": pr["path"], "sha256": pr["sha256"], "versao_nos": pr["versao_nos"], "veredito": pr["veredito"], "utilizavel_como_recibo_pre_selo_do_B_n": True, "pino_do_pino": f(DBN.PINO_RECIBO_PRE_SELO_ARQ),
                                 "um_py_sha16_do_nos": pr["um_py_sha16_do_nos"], "bancada_pina": pr["bancada_pina"]}
        pn["bateria_do_pre_selo"] = f(pr["bateria"]["path"], versao=DBN.VERSAO_DO_PRE_SELO, nota="a bateria do ensaio pre_selo (a da v413, a versao que a Bancada pina); a do POS_SELO da v415 e' gerada pelo bn_v415.sh depois da instalacao")
    else:
        pn["recibo_pre_selo"] = {"path": DBN.PINO_RECIBO_PRE_SELO_ARQ, "sha256": None, "estado": "NAO_PREPARADO", "motivo": "o pre-selo (rodar_bn_pre_selo_v415.sh) nao gravou PINO_RECIBO_PRE_SELO_v415.json"}
        pn["bateria_do_pre_selo"] = {"path": p13["esboco_R3_6"]["path"], "sha256": None, "estado": "NAO_PREPARADO", "motivo": "depende do recibo pre-selo"}
        pendentes += ["recibo_pre_selo", "bateria_do_pre_selo"]
    # o candidato (o um.py da rodada) e o proprio CANDIDATO_v415.json
    pn["candidato_json"] = f(DBN.CANDIDATO_JSON)
    cj15 = U.ler_json(DBN.CANDIDATO_JSON) if os.path.exists(DBN.CANDIDATO_JSON) else {}
    pn["candidato"] = f(cj15.get("candidato"), nota="o um.py candidato da v415 (o que a rodada executou e a instalacao leva ao Nos); o bn_v415.sh exige candidato.sha256 == o um.py do Nos")
    if pn["candidato"].get("sha256"):
        assert pn["candidato"]["sha256"] == cj15.get("sha256") and pn["candidato"]["bytes"] == int(cj15.get("bytes")), "o um.py candidato em disco nao e' o do CANDIDATO_v415.json"
    # [ACRESCENTADO 26/11/2026] a declaracao do residuo fora do manifesto (o que saiu do manifesto do kernel da v413 para o da v415), medida por script; o recibo do kernel R3_7 a cita por sha256
    if os.path.exists(DBN.RESIDUO_ARQ):
        rz = U.ler_json(DBN.RESIDUO_ARQ)
        cams = sorted(str(i.get("caminho")) for i in (rz.get("sairam_do_manifesto") or []) if isinstance(i, dict))
        assert rz.get("esquema") == "iald.residuo_fora_do_manifesto/v1" and cams and len(cams) == len(rz.get("sairam_do_manifesto")), "a declaracao do residuo nao e' do esquema v1 ou nao declara caminho"
        if pn["candidato"].get("sha256"):
            assert (rz.get("novo") or {}).get("um_py_sha256") == pn["candidato"]["sha256"], "a declaracao do residuo nao e' a do um.py candidato"
        pn["residuo_fora_do_manifesto"] = f(DBN.RESIDUO_ARQ, caminhos=cams, frase="RESIDUO FORA DO MANIFESTO (R3.7): " + ", ".join(cams),
                                            nota="o que saiu do manifesto do kernel (v413 -> v415) e deixou de ser contado pelo hash formal; o recibo do kernel (KERNEL_RECIBO_R3_7) a cita e o esboco R3.7 confere cada arquivo")
    else:
        pn["residuo_fora_do_manifesto"] = {"path": DBN.RESIDUO_ARQ, "sha256": None, "estado": "NAO_PREPARADO", "motivo": "declarar_residuo_fora_do_manifesto_v415.py nao gravou a declaracao"}
        pendentes.append("residuo_fora_do_manifesto")
    # o recibo do kernel e os criterios (do gerador)
    kr_p, cr_p =os.path.join(DBN.KERNEL_DIR, "KERNEL_RECIBO_%s.json" % DBN.UM_VERSION_BN), os.path.join(DBN.VINCULO_DIR, "CRITERIOS_%s.json" % DBN.UM_VERSION_BN)
    pn["kernel_recibo"], pn["criterios"] = f(kr_p), f(cr_p)
    if pn["criterios"].get("sha256"):
        cr = U.ler_json(cr_p)
        assert cr.get("versao") == DBN.UM_VERSION_BN and cr.get("preenchido") is True, "o CRITERIOS_v415.json nao e' o da v415 preenchido"
    if pn["kernel_recibo"].get("sha256"):
        kr = U.ler_json(kr_p)
        assert kr.get("versao") == DBN.UM_VERSION_BN and kr.get("rc") == 0 and kr.get("sorry") == 0 and kr.get("erros") == 0, ("o recibo do kernel da v415 nao e' rc 0 sem sorry nem erro", {k: kr.get(k) for k in ("versao", "rc", "sorry", "erros")})
        pn["kernel_recibo"].update(contrato=kr.get("contrato"), n_pedras=len(kr.get("pedras") or []), modulos_de_auditoria=kr.get("modulos_de_auditoria", []), arvore=kr.get("arvore"))
        if pn["residuo_fora_do_manifesto"].get("sha256"):   # [26/11] com o residuo declarado, o recibo do kernel e' o R3_7 e cita a declaracao pinada, com os mesmos caminhos
            rk = kr.get("residuo_fora_do_manifesto") or {}
            assert kr.get("contrato") == "KERNEL_RECIBO_R3_7" and (rk.get("declaracao") or {}).get("sha256") == pn["residuo_fora_do_manifesto"]["sha256"] and sorted(rk.get("arquivos") or {}) == pn["residuo_fora_do_manifesto"]["caminhos"], (
                "com o residuo declarado, o recibo do kernel tem de ser o KERNEL_RECIBO_R3_7 e citar a declaracao pinada com os mesmos caminhos", kr.get("contrato"))
            pn["kernel_recibo"].update(residuo_fora_do_manifesto=sorted(rk["arquivos"]))
    # os scripts do B(n) por sha (o pos-selo recusa um trocado)
    pn["delta_bn"] = f(os.path.join(HERE, "delta_bn_v415.py"), nota="o delta so' do B(n) (constantes, BANCADA_PINA_HOJE lido do manifesto de producao, sandbox curto)")
    pn["util_bn"] = f(os.path.join(HERE, "util_bn_v415.py"), nota="as funcoes comuns dos scripts do B(n) (livro do quadro conferido inteiro; parar so' pelo PID; linha de comando dos .sh)")
    pn["autorizacao_bn"] = f(os.path.join(HERE, "autorizacao_bn_v415.py"), nota="a autorizacao do operador por bytes e o evento da gerencia")
    pn["scripts_do_pos_selo"] = {n: sha(os.path.join(HERE, n)) for n in ("bn_v415.sh", "b3_recibo_v415.py", "recibo_parada_v415.py", "recibo_religamento_v415.py", "evento_c1_b3_v415.py", "fechar_bn_v415.py", "aviso_f06_v415.py",
                                                                          "gravar_pino_bateria_v415.py", "saude_bancada.py", "evento_decisao_operador_v415.py", "gerar_kernel_recibo_e_criterios_v415.py", "diff_e_pinos_bn_v415.py") if os.path.exists(os.path.join(HERE, n))}
    for k in ("candidato", "kernel_recibo", "criterios"):
        if pn[k].get("sha256") is None:
            pendentes.append(k)
    bad = [k for k, v in pn.items() if isinstance(v, dict) and "path" in v and v.get("sha256") is None and k not in pendentes]
    assert not bad, ("pino sem arquivo fora de pendentes", bad)
    pn["nota"] = ("[REAL] lido dos arquivos por script (diff_e_pinos_bn_v415.py): path e sha256 RECALCULADOS; o B(n) da v415 e' o PASSO SIMPLES v413 -> v415 (a Bancada de producao pina %s; o Nos do pre-selo era a v413): sem cadeia de selos (o pino e' RECUSADO), "
                  "o veredito do pos-selo e' %s e o do APLICAR %s; o anterior da Bancada e' o B21 da v413 (bancada_anterior_v413), o do um.py e' a v413 (selo_anterior_v413, kernel_manifesto_anterior_v413); o esboco do pos-selo e' o R3.7 (esboco_R3_7, derivado do R3.6, que fica como a base e foi o do pre-selo), com o residuo fora do manifesto declarado (residuo_fora_do_manifesto); a v414 nao e' anterior de nada."
                  % (DBN.BANCADA_PINA_HOJE["deployment_id"], DBN.VEREDITO_ENSAIO_POS_SELO, DBN.VEREDITO_APLICAR))
    pn["pendentes"] = pendentes
    dados = (json.dumps(pn, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    backup = None
    if os.path.exists(DBN.PINOS_BN_ARQ):
        antes = open(DBN.PINOS_BN_ARQ, "rb").read()
        if antes != dados:
            backup = DBN.PINOS_BN_ARQ + ".bak_" + time.strftime("%Y%m%d_%H%M%S")
            with open(backup, "xb") as fh:
                fh.write(antes)
            assert open(backup, "rb").read() == antes, "o backup de bytes do PINOS_BN anterior nao confere"
    with open(DBN.PINOS_BN_ARQ + ".tmp", "wb") as fh:
        fh.write(dados)
    assert os.path.getsize(DBN.PINOS_BN_ARQ + ".tmp") == len(dados)
    os.replace(DBN.PINOS_BN_ARQ + ".tmp", DBN.PINOS_BN_ARQ)
    assert open(DBN.PINOS_BN_ARQ, "rb").read() == dados
    print({k: (v["sha256"] or "NAO_PREPARADO")[:16] for k, v in pn.items() if isinstance(v, dict) and "sha256" in v})
    print("PINOS_BN:", DBN.PINOS_BN_ARQ, sha(DBN.PINOS_BN_ARQ)[:16], "| backup do anterior:", backup, "| B(n):", DBN.B_N_SEGUINTE, "| pendentes:", pendentes or "nenhum")
    return 3 if pendentes else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
