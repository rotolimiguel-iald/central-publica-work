# -*- coding: utf-8 -*-
# [AUTORAL v415, 25/11/2026, ajudante do pos-selo da gerencia c1] o ensaio de diff_e_pinos_bn_v415.py e p00_precondicoes_bn_v415.py num mundo falso (pasta NOVA, C:\t\vb28): Bancada, Nos, base_v413, recibo pre-selo e candidato de mentira; o esboco R3.6 e o PINOS_BN_v413
# sao os REAIS (so' lidos). Nada real e' gravado.
"""uso: python -I -B -X utf8 ensaio_pinos_p00_bn_v415.py <pasta de ensaio NOVA> ; grava RESULTADO_ENSAIO_PINOS_P00_BN_v415_<carimbo>.json ao lado e apaga o mundo."""
import datetime
import glob
import json
import os
import shutil
import subprocess
import sys
import time

# Legacy fixture only. Never run the historical entry point on its own.
if not getattr(sys, "_legacy_fixture", False):
    raise SystemExit("Use run_legacy.py with -I -B -X utf8")
sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import ensaio_hermetico_bn_v415 as H  # noqa: E402

HIST = H.HIST


def reg(nome, ok, obs=None):
    return H.reg("pinos_p00", nome, ok, obs)


def rodar(script, env=None):
    if script.endswith("p00_precondicoes_bn_v415.py"):
        time.sleep(1.1)   # [26/11] o p00 grava o backup do PRECONDICOES com nome de resolucao de 1 s em modo "xb": duas rodadas no mesmo segundo colidiriam (FileExistsError)
    e = dict(os.environ)
    e.update(env or {})
    r = subprocess.run([H.PY, "-I", "-B", "-X", "utf8", script], capture_output=True, text=True, encoding="utf-8", errors="replace", env=e, stdin=subprocess.DEVNULL, timeout=600)
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def main():
    R = os.path.abspath(sys.argv[1])
    assert not os.path.exists(R), "a pasta de ensaio tem de ser NOVA: %s" % R
    os.makedirs(R)
    t0 = time.time()
    try:
        M = H.Mundo(os.path.join(R, "mundo"), H.REAL_BN)
        P, D, U = M.P, M.D, M.U
        BNp, V = P["BN"], P["V"]
        for f in os.listdir(H.REAL_BN):
            if (f.endswith(".py") or f.endswith(".sh")) and ".bak" not in f and not os.path.exists(os.path.join(BNp, f)):
                shutil.copyfile(os.path.join(H.REAL_BN, f), os.path.join(BNp, f))
        diff_p, p00_p = os.path.join(BNp, "diff_e_pinos_bn_v415.py"), os.path.join(BNp, "p00_precondicoes_bn_v415.py")
        # a v413 do mundo: base_v413 coerente com o que a Bancada de mentira pina; o PINOS_BN_v413 REAL (caminhos reais, so' lidos)
        os.makedirs(os.path.join(os.path.dirname(V), "v413"), exist_ok=True)
        shutil.copyfile(os.path.join(os.path.dirname(H.REAL_V415), "v413", "PINOS_BN_v413.json"), os.path.join(os.path.dirname(V), "v413", "PINOS_BN_v413.json"))
        base = os.path.join(V, "base_v413")
        H.w(os.path.join(base, "um.py"), "# um.py v413 de mentira\n")
        H.jw(os.path.join(base, "tgl_kernel_proof_manifest.json"), {"formal_files_sha256": {"TGLExt.lean": "0" * 64}})
        H.jw(os.path.join(base, "um_absoluto_selo.json"), {"um_version": "v413", "sha256": {"um.py": H.shaf(os.path.join(base, "um.py")), "tgl_kernel_proof_manifest.json": H.shaf(os.path.join(base, "tgl_kernel_proof_manifest.json"))}})
        man = {"deployment_id": "B21-v413-GPU3", "canonical": {"version": "v413", "script": {"sha256": H.shaf(os.path.join(base, "um.py"))}, "seal": {"sha256": H.shaf(os.path.join(base, "um_absoluto_selo.json"))}}}
        H.jw(D._BANCADA_CONTRATOS, man)
        msha = H.shaf(D._BANCADA_CONTRATOS)
        # o recibo pre-selo e o pino dele
        bat = H.w(os.path.join(V, "fakes", "bateria_v413.json"), json.dumps({"versao": "ensaio"}))
        pre = H.jw(os.path.join(V, "fakes", "RECIBO_pre.json"), {"manifesto_anterior": {"sha256": msha, "deployment_id": "B21-v413-GPU3", "version": "v413"}})
        H.jw(D.PINO_RECIBO_PRE_SELO_ARQ, {"contrato": "PINO_RECIBO_PRE_SELO_v415_ENSAIO", "path": pre, "sha256": H.shaf(pre), "versao_nos": "v413", "um_py_sha16_do_nos": "a" * 16, "veredito": D.VEREDITO_PRE_SELO,
                                          "utilizavel_como_recibo_pre_selo_do_B_n": True, "bancada_pina": {"version": "v413", "deployment_id": "B21-v413-GPU3"}, "bateria": {"path": bat, "sha256": H.shaf(bat)},
                                          "valido_enquanto": {"bancada_pina": {"deployment_id": "B21-v413-GPU3", "version": "v413", "manifesto_sha256": msha, "um_py_sha256": H.shaf(os.path.join(base, "um.py")), "seal_sha256": H.shaf(os.path.join(base, "um_absoluto_selo.json"))}}})
        H.jw(D.PROVA_PRODUCAO_ARQ, {"producao_intacta": True})
        cand = H.w(os.path.join(V, "fakes", "candidato_um.py"), open(P["um"], "rb").read())   # [26/11] o candidato == o um.py do Nos do mundo (como na producao, onde o bn_v415.sh o exige)
        H.jw(D.CANDIDATO_JSON, {"candidato": cand, "sha256": H.shaf(cand), "bytes": os.path.getsize(cand)})
        # [26/11] o esboco R3.7 REAL (copiado, so' lido: a base do DIFERENCAS e' o R3.6 real que o PINOS_BN_v413 real pina) e a declaracao do residuo de mentira
        r37_real = os.path.join(H.REAL_CEN, "work", "bancada_vinculo_12out", "R3_7")
        for n in ("sincronizar_bancada.py", "DIFERENCAS_R3_6_R3_7.json", "gerar_R3_7.py"):
            H.w(os.path.join(os.path.dirname(D.ESBOCO_R3_7), n), open(os.path.join(r37_real, n), "rb").read())
        decl = H.jw(D.RESIDUO_ARQ, {"esquema": "iald.residuo_fora_do_manifesto/v1", "novo": {"um_py_sha256": H.shaf(P["um"])},
                                    "sairam_do_manifesto": [{"caminho": "_check_damming.lean", "embutido_no_um_py_v413": False, "embutido_no_um_py_v415": False, "arquivos_embutidos_na_v415_que_o_importam": []}]})
        RZ = {"declaracao": {"path": decl, "sha256": H.shaf(decl)}, "arquivos": {"_check_damming.lean": "d" * 64}}
        M.anota("claude-c1", "TESTE", {"x": 1})
        # ---- 1. sem o recibo do kernel e os criterios: pendentes, rc 3, e o PINOS_BN nao tem cadeia
        rc, o = rodar(diff_p)
        pn = json.load(open(D.PINOS_BN_ARQ, encoding="utf-8")) if os.path.exists(D.PINOS_BN_ARQ) else {}
        reg("diff_e_pinos sem o recibo do kernel e os criterios: rc 3 e pendentes == [kernel_recibo, criterios]", rc == 3 and pn.get("pendentes") == ["kernel_recibo", "criterios"], (rc, o[-300:], pn.get("pendentes")))
        reg("o PINOS_BN nao tem cadeia_de_selos; traz o anterior v413, os selos/manifestos da v413, o candidato e os scripts por sha", "cadeia_de_selos" not in pn and pn.get("bancada_anterior_v413", {}).get("deployment_id") == "B21-v413-GPU3"
            and pn.get("selo_anterior_v413", {}).get("sha256") and pn.get("kernel_manifesto_anterior_v413", {}).get("sha256") and pn.get("candidato", {}).get("sha256") == H.shaf(cand) and pn.get("scripts_do_pos_selo", {}).get("bn_v415.sh"), list(pn))
        # ---- 2. com os dois: FINAL (rc 0), backup do anterior, sha recalculado
        arv = os.path.join(V, "kernel", "arvore")
        os.makedirs(arv)
        KR_BOM = {"versao": "v415", "contrato": "KERNEL_RECIBO_R3_7", "rc": 0, "sorry": 0, "erros": 0, "arvore": arv, "pedras": [{"path": "TGLExt/X.lean"}], "residuo_fora_do_manifesto": RZ}   # [26/11] R3_7
        krp = H.jw(os.path.join(D.KERNEL_DIR, "KERNEL_RECIBO_v415.json"), KR_BOM)
        H.jw(os.path.join(D.VINCULO_DIR, "CRITERIOS_v415.json"), {"contrato": "CRITERIOS_R3_1", "versao": "v415", "preenchido": True, "x19": "nao", "esperados": {}})
        rc, o = rodar(diff_p)
        pn = json.load(open(D.PINOS_BN_ARQ, encoding="utf-8"))
        reg("diff_e_pinos com tudo: rc 0 (FINAL, pendentes == []), o backup de bytes do anterior ao lado, o sha do recibo do kernel recalculado do arquivo",
            rc == 0 and pn["pendentes"] == [] and pn["kernel_recibo"]["sha256"] == H.shaf(krp) and pn["kernel_recibo"]["n_pedras"] == 1 and glob.glob(D.PINOS_BN_ARQ + ".bak_*"), (rc, o[-300:]))
        rc, o = rodar(diff_p)
        reg("diff_e_pinos de novo, sem mudanca: rc 0 e NENHUM backup novo", rc == 0 and len(glob.glob(D.PINOS_BN_ARQ + ".bak_*")) == 1, (rc, o[-200:]))
        # ---- 3. recusas
        jw_bad = H.jw(os.path.join(D.KERNEL_DIR, "KERNEL_RECIBO_v415.json"), {"versao": "v415", "contrato": "KERNEL_RECIBO_R3_2", "rc": 0, "sorry": 3, "erros": 0, "arvore": arv, "pedras": []})
        rc, o = rodar(diff_p)
        reg("recibo do kernel com sorry != 0 -> a pino recusa (rc != 0 e != 3)", rc not in (0, 3), (rc, o[-200:]))
        H.jw(os.path.join(D.KERNEL_DIR, "KERNEL_RECIBO_v415.json"), KR_BOM)   # [26/11] restaura o recibo BOM (antes: o ruim com sorry 0, que ja nao e' R3_7)
        # [26/11] o residuo pinado exige o recibo R3_7 que o cita; o R3.7 tem de ser a derivacao registrada
        H.jw(krp, dict(KR_BOM, contrato="KERNEL_RECIBO_R3_2"))
        rc, o = rodar(diff_p)
        reg("residuo declarado e recibo do kernel R3_2 -> a pino recusa (rc != 0 e != 3)", rc not in (0, 3) and "KERNEL_RECIBO_R3_7" in o, (rc, o[-250:]))
        H.jw(krp, dict(KR_BOM, residuo_fora_do_manifesto=dict(RZ, declaracao={"path": decl, "sha256": "e" * 64})))
        rc, o = rodar(diff_p)
        reg("recibo do kernel R3_7 que cita outra declaracao -> a pino recusa", rc not in (0, 3) and "KERNEL_RECIBO_R3_7" in o, (rc, o[-250:]))
        H.jw(krp, KR_BOM)
        e7 = D.ESBOCO_R3_7
        b7 = open(e7, "rb").read()
        H.w(e7, b7 + b"\n# adulterado\n")
        rc, o = rodar(diff_p)
        reg("o esboco R3.7 em disco nao e' a derivacao registrada -> a pino recusa", rc not in (0, 3) and "derivacao" in o, (rc, o[-250:]))
        rc, o = rodar(p00_p)
        reg("o esboco R3.7 em disco nao e' a derivacao registrada -> p00 FALHOU (rc 1)", rc == 1, (rc, o[-250:]))
        H.w(e7, b7)
        sa = json.load(open(D.PINO_RECIBO_PRE_SELO_ARQ, encoding="utf-8"))
        sa["veredito"] = "OUTRO"
        H.jw(D.PINO_RECIBO_PRE_SELO_ARQ, sa)
        rc, o = rodar(diff_p)
        reg("recibo pre-selo com o veredito errado -> PARO (nada gravado como FINAL)", rc not in (0, 3) and "NAO serve" in o, (rc, o[-250:]))
        sa["veredito"] = D.VEREDITO_PRE_SELO
        H.jw(D.PINO_RECIBO_PRE_SELO_ARQ, sa)
        man2 = dict(man, deployment_id="B22-v415-20261125-R1")
        H.jw(D._BANCADA_CONTRATOS, man2)
        rc, o = rodar(diff_p)
        reg("a Bancada de producao ja pina o B22 -> recusa (o PINOS e' gerado ANTES do APLICAR)", rc not in (0, 3), (rc, o[-250:]))
        H.jw(D._BANCADA_CONTRATOS, man)
        rc, o = rodar(diff_p)
        reg("restaurada a Bancada B21, volta a rc 0", rc == 0, (rc, o[-200:]))
        # ---- 4. p00 (so' leitura; escreve o PRECONDICOES do mundo)
        rc, o = rodar(p00_p)
        pc = json.load(open(D.PRECONDICOES_BN_ARQ, encoding="utf-8")) if os.path.exists(D.PRECONDICOES_BN_ARQ) else {}
        falhas = [c for c in pc.get("checagens", []) if c.get("ok") is False]
        reg("p00 no mundo coerente: sem traceback, sem FALHA (so' PENDENTES: rodada, autorizacao), rc 3", rc == 3 and pc.get("veredito", "").startswith("NENHUMA FALHA") and not falhas and "Traceback" not in o, (rc, o[-400:], [c["checagem"][:80] for c in falhas][:4]))
        pend = [x["checagem"] for x in pc.get("pendentes", [])]
        reg("p00 aponta como pendentes a rodada e a autorizacao do operador", any("a pasta da rodada" in x for x in pend) and any("a autorizacao" in x for x in pend), [x[:60] for x in pend])
        H.w(os.path.join(BNp, "recibo_parada_v415.py"), "def (:\n")
        rc, o = rodar(p00_p)
        pc = json.load(open(D.PRECONDICOES_BN_ARQ, encoding="utf-8"))
        reg("p00 com um script que nao compila -> FALHOU (rc 1)", rc == 1 and pc.get("veredito") == "FALHOU", (rc, pc.get("veredito")))
    finally:
        res = {"contrato": "ENSAIO_PINOS_P00_BN_v415", "quando": datetime.datetime.now().isoformat(timespec="seconds"), "segundos": round(time.time() - t0), "n": len(HIST), "passa": sum(1 for h in HIST if h["ok"]), "falha": sum(1 for h in HIST if not h["ok"]),
               "testes": HIST, "escopo": "hermetico: mundo falso; so' leitura do esboco R3.6 e do PINOS_BN_v413 reais"}
        H.jw(os.path.join(AQUI, "RESULTADO_ENSAIO_PINOS_P00_BN_v415_%s.json" % time.strftime("%Y%m%d_%H%M%S")), res)
        shutil.rmtree(R, ignore_errors=True)
    for h in HIST:
        if not h["ok"]:
            print("FALHA", h["suite"], "|", h["teste"], "|", h["obs"])
    print("RESULTADO: %d/%d passam em %d s" % (res["passa"], res["n"], res["segundos"]))
    return 0 if res["falha"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
