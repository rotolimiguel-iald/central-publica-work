# -*- coding: utf-8 -*-
# [ADAPTADO v412, 19/11/2026, claude-site-custodia (construtor), a serviço da gerência c1] versao COM modulo novo, no molde v410 (o diff do kernel NAO vazio: os novos == o bundle do delta R7 == as `pedras` do KERNEL_RECIBO_v412.json, por caminho e sha256; so' a raiz muda; o Audit intacto), com as melhorias gerais da v411 (DL.saida, escrita por temporario, o esboco_R3_6 herdado do PINOS_BN_v411 e conferido contra CONTROLES_R3_6.json); importa o delta_v412_r7 (o do gerador do candidato selado; o delta_v412.py e' o da lista de 42 e PARA na importacao); recusa -O
# os dois diffs que a gerencia ja' gravou (diffs_v412.py, 19/11) NAO sao sobrescritos: tem de sair iguais byte a byte; o B(n) seguinte e' calculado da geracao lida (o B_N_SEGUINTE herdado do delta_v411 e' o da v411); saem os pinos do H0DN da v411 (a v412 nao tem insumos), entram os da v412 (contrato R11, bundle, lista dos modulos, manifesto das pedras, FLAGS, KH_N1_v412, fontes do gerador R7)
# [ADAPTADO v411, 12/11/2026, claude-construtor-v411 (retomada, fork A)] ESCRITO a partir do molde v410/diff_e_pinos_v410.py para uma versao SEM modulo novo: o diff do kernel tem de sair VAZIO (nada novo, nada removido, nada mudado); os pinos herdados vem de v410\PINOS_BN_v410.json (recalculados do arquivo); os pinos NOVOS sao os do teste H0DN x BG1 aberto (as copias duraveis dos 18 insumos e dos 7 citados), as falas congeladas e as fontes autorais do registro
"""diff_e_pinos_v412.py -- (1) DIFF_KERNEL_v412.txt: arquivos novos, removidos e mudados do kernel embutido do candidato contra o da v411 selada (base_v411). A v412 TEM modulos novos (o numero e' o de CANDIDATO_v412.json
e do bundle do delta R7, nunca digitado): os novos tem de ser EXATAMENTE os do bundle (DL.BUNDLE_RELS) e as `pedras` de kernel\\KERNEL_RECIBO_v412.json (contrato de versao COM pedra; caminho e sha256 == os do embutido),
nada removido, so' a raiz TGLExt.lean mudada (sha antes e depois == os do recibo) e o Audit intacto; senao PARA, antes de gravar qualquer coisa. (1b) DIFF_v411_v412.diff: `diff -u` do um.py da v411 selada (base_v411) contra
o candidato (o registro da subida; texto, nao e' prova de nada). Os dois saem no formato de diffs_v412.py, com que a gerencia c1 os gravou depois do rito (recibo DIFFS_v412_RECIBO.json): o que JA EXISTE NAO e' sobrescrito --
tem de ser byte a byte o que este script geraria (e ter o sha256 do recibo), senao PARA; so' o que falta e' gravado (temporario + os.replace). (2) PINOS_BN_v412.json: os sha256 que o elo B(n) pede (o esboco R3.6, que a
cadeia usa, e o R3.5 como registro; gerador e driver da bateria; base R2; CRITERIOS; recibo do kernel (contrato R3_2 COM pedras: o R3.6 o trata exatamente como a R3.5); candidato, ESPERADOS e pins; recibo pre_selo; selo e
manifesto do kernel da v411 SELADA) e os pinos NOVOS da v412 (o contrato R11, o bundle, a lista dos modulos novos, o manifesto das pedras, a lista congelada das falas, FLAGS, KH_N1 e as fontes autorais do gerador R7), LIDOS
dos arquivos por script (path e sha256 recalculados aqui; nada digitado). O que so' passa a existir depois de outro passo (o recibo pre_selo; o CRITERIOS e o ESPERADOS, se faltarem) sai `NAO_PREPARADO` e entra em `pendentes`:
pendente, nao erro. Nao ha salto de versoes (a Bancada pina a v411); o B(n) seguinte e' a geracao que ela pina + 1, lida na hora. Gerar o PINOS_BN e' ato da gerencia.
uso: python -I -B -X utf8 diff_e_pinos_v412.py   (roda DEPOIS do ESPERADOS_v412.json; recusa -O: as guardas sao assert)"""
import hashlib, json, os, shutil, subprocess, sys
if sys.flags.optimize:
    raise SystemExit("RECUSO: rodar sem -O / PYTHONOPTIMIZE (as guardas sao assert)")
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), "v390_pacote")); sys.path.insert(0, HERE)
from carregar_embutido import carregar  # noqa: E402
import delta_v412_r7 as DL  # noqa: E402   (o delta do gerador do candidato selado, gerar_candidato_v412_r7.py, contrato R11; o delta_v412.py e' o da lista de 42 modulos e PARA na importacao)
CM = json.load(open(DL.MANIFESTO_ARQ, encoding="utf-8"))
sha = lambda b: hashlib.sha256(b).hexdigest()
s8 = lambda t: sha(t.encode("utf-8"))
rd = lambda p: open(p, "rb").read()
BASE = os.path.join(HERE, DL.BASE_DIR); K = os.path.join(HERE, DL.KERNEL_DIR)
assert (CM["contrato"]["arquivo"], CM["contrato"]["sha16"]) == (os.path.basename(DL.CONTRATO_ARQ), DL.CONTRATO_SHA16), ("o delta importado nao e' o do contrato do candidato", CM["contrato"], os.path.basename(DL.CONTRATO_ARQ), DL.CONTRATO_SHA16)
_rc, _rb = rd(DL.CANDIDATO_ARQ), rd(os.path.join(BASE, "um.py"))
assert sha(_rc)[:16] == CM["sha16"] and len(_rc) == CM["bytes"], "o manifesto nao e' do arquivo"
assert sha(_rb)[:16] == CM["base_v411_sha16"] == DL.BASE_SHA16_DA_ORDEM and len(_rb) == CM["base_v411_bytes"], ("a base_v411 nao e' a v411 selada do contrato", sha(_rb)[:16])
_SHA_BASE = sha(_rb); del _rc, _rb
E0, _, _, h0 = carregar(os.path.join(BASE, "um.py")); E1, _, _, h1 = carregar(DL.CANDIDATO_ARQ)
novos = sorted(set(E1) - set(E0)); removidos = sorted(set(E0) - set(E1)); mudados = sorted(k for k in set(E0) & set(E1) if E0[k] != E1[k])
out = ["DIFF DO KERNEL EMBUTIDO %s (%s) -> %s (%s)%s" % (DL.BASE_VERSION, h0, DL.UM_VERSION, h1, " [ENSAIO do topo proposto: NAO e' candidato]" if DL.ENSAIO_TOPO_PROPOSTO else ""), "", "novos (%d):" % len(novos)]
out += ["  + %s  %s  %d B" % (k, s8(E1[k])[:16], len(E1[k].encode("utf-8"))) for k in novos]
out += ["", "removidos (%d):" % len(removidos)] + ["  - " + k for k in removidos]
out += ["", "mudados (%d):" % len(mudados)] + ["  ~ %s  %s -> %s" % (k, s8(E0[k])[:16], s8(E1[k])[:16]) for k in mudados]
out += ["", "a %s acrescenta %d modulos novos ao kernel embutido (%d -> %d arquivos); nenhum removido; os mudados acima sao os que importam os novos ou os contam" % (DL.UM_VERSION, len(novos), len(E0), len(E1))]
print("\n".join(out[:1]), "| novos", len(novos), "removidos", len(removidos), "mudados", mudados)
# (1) o diff do kernel NAO vazio (versao COM modulo, como a v410): os novos == o bundle do delta == o CANDIDATO; nada removido; so' a raiz muda (o Audit nao muda na v412). Conferido ANTES de gravar qualquer coisa
assert not removidos and novos == sorted(DL.BUNDLE_RELS) and len(novos) == DL.N_BUNDLE == CM["kernel"]["modulos_novos"] > 0 and mudados == ["TGLExt.lean"] and len(E1) == len(E0) + len(novos) == CM["formal_files_n"], \
    ("o diff do kernel nao e' so' os modulos do bundle (%d, em TGLExt/) + a raiz (o Audit nao muda na v412)" % DL.N_BUNDLE, len(novos), removidos, mudados)
assert all(k.startswith("TGLExt/") and k.count("/") == 1 for k in novos), ("os modulos novos da v412 vivem em TGLExt/", [k for k in novos if not (k.startswith("TGLExt/") and k.count("/") == 1)][:10])
# ... e bate com as `pedras` do recibo do kernel (contrato de versao COM pedra; o KERNEL_RECIBO_R3_6 e' so' o da versao SEM pedra nova e nao vale aqui)
_KR = os.path.join(K, "KERNEL_RECIBO_%s.json" % DL.UM_VERSION)
kr = json.load(open(_KR, encoding="utf-8"))
assert kr["versao"] == DL.UM_VERSION and kr["rc"] == 0 and kr.get("sorry") == 0 and kr.get("erros") == 0 and kr["contrato"] in ("KERNEL_RECIBO_R3_2", "KERNEL_RECIBO_R3_4") and "versao_sem_pedra_nova" not in kr and kr["pedras"], \
    ("o recibo do kernel da v412 tem de ser de versao COM pedra (R3_2 ou R3_4), rc 0, zero sorry e zero erro", kr.get("contrato"), kr.get("rc"), len(kr.get("pedras") or []))
kp = dict((p_["path"], p_["sha256"]) for p_ in kr["pedras"])
assert len(kp) == len(kr["pedras"]) and sorted(kp) == novos, ("as pedras do recibo do kernel != os modulos novos do kernel embutido", len(kp), len(kr["pedras"]), sorted(set(kp) ^ set(novos))[:10])
_pdiv = [k for k in novos if kp[k] != s8(E1[k])]
assert not _pdiv, ("pedra do recibo do kernel com sha256 != o do embutido", _pdiv[:10])
_ra, _au = kr["raiz"], kr["audit"]
assert _ra["path"] == "TGLExt.lean" and (_ra["sha256_antes"], _ra["sha256_depois"]) == (s8(E0["TGLExt.lean"]), s8(E1["TGLExt.lean"])), "a raiz do recibo do kernel != a do embutido (antes e depois)"
assert _au["path"] in E0 and _au["path"] in E1 and _au["path"] not in mudados and _au["sha256_antes"] == _au["sha256_depois"] == s8(E1[_au["path"]]), "o Audit do recibo do kernel != o do embutido (tem de estar intacto)"
_REC = DL.saida("DIFFS_%s_RECIBO.json" % DL.UM_VERSION)
_rec = json.load(open(_REC, encoding="utf-8")) if os.path.exists(_REC) else {}


def grava_ou_confere(nome_, b_):
    """(v412) o que JA EXISTE nao e' sobrescrito: tem de ser byte a byte `b_` e ter o sha256 do recibo da gerencia (DIFFS_v412_RECIBO.json, se lista o arquivo), senao PARA; o que falta e' gravado por temporario + os.replace."""
    p_ = DL.saida(nome_); r_ = _rec.get(nome_) or {}
    if os.path.exists(p_):
        a_ = rd(p_)
        assert a_ == b_, ("%s JA EXISTE e nao e' o que este script geraria: PARO sem sobrescrever (arquivo %s, gerado aqui %s)" % (nome_, sha(a_)[:16], sha(b_)[:16]))
        assert r_.get("sha256") in (None, sha(a_)), ("%s em disco != o sha256 do recibo %s" % (nome_, os.path.basename(_REC)), sha(a_)[:16], str(r_.get("sha256"))[:16])
        return {"estado": "JA_EXISTIA_IDENTICO__NAO_SOBRESCRITO", "sha256": sha(a_), "bytes": len(a_), "recibo": os.path.basename(_REC) if r_ else None, "gerado_por": _rec.get("por") if r_ else None}
    open(p_ + ".tmp", "wb").write(b_); os.replace(p_ + ".tmp", p_)
    assert rd(p_) == b_, "o %s gravado nao confere" % nome_
    return {"estado": "GRAVADO", "sha256": sha(b_), "bytes": len(b_)}


curto = lambda d_: {k_: (v_[:16] if isinstance(v_, str) and len(v_) == 64 else v_) for k_, v_ in d_.items()}
_NDK = "DIFF_KERNEL_%s.txt" % DL.UM_VERSION; _NDD = "DIFF_%s_%s.diff" % (DL.BASE_VERSION, DL.UM_VERSION)
_dk = grava_ou_confere(_NDK, ("\n".join(out) + "\n").encode("utf-8"))
print(_NDK + ":", curto(_dk))
# (1b) o diff do um.py inteiro: diff -u do sistema (difflib seria quadratico em 50 MB); a base e' a copia de bytes do Nos v411 selado (base_v411)
_dif = shutil.which("diff"); _ddm = {"ferramenta": _dif}
if _dif:
    _r = subprocess.run([_dif, "-u", "--label", "um.py %s %s" % (DL.BASE_VERSION, h0), "--label", "um.py %s %s" % (DL.UM_VERSION, h1), os.path.join(BASE, "um.py"), DL.CANDIDATO_ARQ], capture_output=True)
    assert _r.returncode in (0, 1), ("diff -u falhou", _r.returncode, _r.stderr[:300])
    _ddm.update(grava_ou_confere(_NDD, _r.stdout), rc=_r.returncode)
else:
    _ddm.update({"estado": "NAO_GERADO_NEM_CONFERIDO: diff -u nao esta no PATH", "ja_existe": os.path.exists(DL.saida(_NDD))})
print(_NDD + ":", curto(_ddm))
V = os.path.join(HERE, "vinculo")
f = lambda p, **kw: dict({"path": p, "sha256": sha(open(p, "rb").read()), "bytes": os.path.getsize(p)}, **kw) if os.path.exists(p) else {"path": p, "sha256": None, "estado": "NAO_PREPARADO"}
_pino_pr = DL.saida("PINO_RECIBO_PRE_SELO_%s.json" % DL.UM_VERSION); pendentes = []
if os.path.exists(_pino_pr):
    pr = json.load(open(_pino_pr, encoding="utf-8"))
    assert sha(open(pr["path"], "rb").read()) == pr["sha256"], "o recibo pre-selo mudou desde o pino"
    rp = {"path": pr["path"], "sha256": pr["sha256"], "versao_nos": pr["versao_nos"], "veredito": pr["veredito"], "utilizavel_como_recibo_pre_selo_do_B_n": pr["utilizavel_como_recibo_pre_selo_do_B_n"], "pino_do_pino": f(_pino_pr),
          "um_py_sha16_do_nos": pr["um_py_sha16_do_nos"], "bancada_pina": pr["bancada_pina"], "sem_salto": True}
else:   # o B(n) pre-selo ainda nao rodou (bateria_pre_selo\rodar_bn_pre_selo_v412.sh): PENDENTE, nao erro
    pr = None; rp = {"path": _pino_pr, "sha256": None, "estado": "NAO_PREPARADO", "motivo": "PINO_RECIBO_PRE_SELO_v412.json ainda nao existe: o B(n) pre-selo da v412 nao rodou"}; pendentes.append("recibo_pre_selo")
P11 = json.load(open(os.path.join(DL.V411, "PINOS_BN_v411.json"), encoding="utf-8"))   # o esboco R3.6 (acrescentado ali por repinar_bn_v411_r36.py) e o R3.5 (registro), o gerador e o driver da bateria, a base R2 (so' leitura; o sha e' RECALCULADO do arquivo)


def do_v411(k):
    d = P11[k]; assert os.path.exists(d["path"]) and sha(open(d["path"], "rb").read()) == d["sha256"], ("o pino herdado da v411 diverge do arquivo", k)
    return f(d["path"], origem="PINOS_BN_v411.json[%s] (recalculado do arquivo)" % k)


_e6 = do_v411("esboco_R3_6")   # o esboco que a cadeia usa desde a v411: e' o que R3_6\controles_r3_6.py conferiu
_c6 = json.load(open(os.path.join(os.path.dirname(_e6["path"]), "CONTROLES_R3_6.json"), encoding="utf-8"))
assert _c6.get("veredito") == "R3_6_CONFERIDA_POR_SCRIPT" and _c6["modulos"]["R3_6"]["sha256"] == _e6["sha256"], "o esboco R3.6 pinado nao e' o que os controles da R3.6 conferiram (CONTROLES_R3_6.json)"
_bp = DL.BANCADA_PINA_HOJE   # lida do canonical_contracts.json da producao (so' leitura) quando o delta_v411 e' importado; o B_N_SEGUINTE herdado de la' e' o da v411 e NAO serve aqui
assert _bp["version"] == DL.BASE_VERSION, ("a Bancada de producao nao pina a v411: o B(n) da v412 nao seria um passo simples v411 -> v412 (o PINOS_BN e' gerado ANTES do B(n))", _bp)
B_N_SEGUINTE = "B%d" % (int(_bp["n"]) + 1)
_SELO, _KMAN = os.path.join(BASE, "um_absoluto_selo.json"), os.path.join(BASE, "tgl_kernel_proof_manifest.json")
_selo = json.load(open(_SELO, encoding="utf-8"))
assert _selo.get("um_version") == DL.BASE_VERSION and _selo["sha256"]["um.py"] == _SHA_BASE and _selo["sha256"]["tgl_kernel_proof_manifest.json"] == sha(rd(_KMAN)), "o selo da base_v411 nao e' o da v411 ou nao pina o um.py e o manifesto do kernel da base"
pn = {"criterios": f(os.path.join(V, "CRITERIOS_%s.json" % DL.UM_VERSION)), "kernel_recibo": f(_KR, contrato=kr["contrato"], n_pedras=len(kr["pedras"]), n_modulos=len(kr["pedras"]), modulos_de_auditoria=kr.get("modulos_de_auditoria", [])),
      "candidato": f(DL.CANDIDATO_ARQ, papel=DL.ROTULO_DO_ARTEFATO), "esperados": f(DL.saida("ESPERADOS_%s.json" % DL.UM_VERSION)), "pins_do_candidato": f(DL.PINS_ARQ),
      "esboco_R3_5": do_v411("esboco_R3_5"), "esboco_R3_6": _e6, "gerador_bateria": do_v411("gerador_bateria"), "driver_t12_t14": do_v411("driver_t12_t14"), "bateria_base_R2": do_v411("bateria_base_R2"),
      "bateria_do_pre_selo": (f(pr["bateria"]["path"], versao=DL.BASE_VERSION, nota="a bateria do ensaio pre_selo (a da v411 gerada e pinada na cadeia anterior); a do POS_SELO da v412 e' GERADA pelo chain depois do selo") if pr else {"path": None, "sha256": None, "estado": "NAO_PREPARADO", "motivo": "depende do recibo pre_selo"}),
      "recibo_pre_selo": rp,
      "selo_anterior_v411": f(_SELO, nota="o selo da v411 (custodia, o FIM da cadeia anterior): --selo-anterior"),
      "kernel_manifesto_anterior_v411": f(_KMAN, nota="o manifesto do kernel da v411 (custodia): --kernel-manifesto-anterior"),
      "nota": "[REAL] lido dos arquivos por script (diff_e_pinos_v412.py): path e sha256 RECALCULADOS; sem salto de versoes (a Bancada de producao pina a v411 = o Nos de antes da instalacao), logo sem pino de cadeia de selos nem 3o argumento do b3_recibo; "
              "o esboco que a cadeia usa e' o R3.6 (esboco_R3_6, herdado de PINOS_BN_v411.json e conferido contra CONTROLES_R3_6.json; o esboco_R3_5 fica como registro) e o gerador, o driver e a base R2 da bateria sao os da cadeia anterior, reaproveitados; "
              "o recibo do kernel e' do contrato %s com %d pedras == os modulos novos do kernel embutido (versao COM modulo novo: o R3.6 trata esse contrato exatamente como a R3.5); o passo da Bancada na v412 e' o simples v411 -> v412 (o B(n) seguinte e' %s = a geracao que a Bancada pina, %s, + 1)." % (kr["contrato"], len(kr["pedras"]), B_N_SEGUINTE, _bp["deployment_id"]),
      **DL.MARCA_ENSAIO}
if pr is None:
    pendentes.append("bateria_do_pre_selo")
if pn["esperados"].get("sha256") is None:
    pendentes.append("esperados")
    print("AVISO: ESPERADOS_v412.json ainda NAO existe: o pino dele sai NAO_PREPARADO e entra em `pendentes`")
else:
    assert json.load(open(pn["esperados"]["path"], encoding="utf-8")).get("candidato_sha16") == CM["sha16"], "o ESPERADOS_v412.json nao e' o do candidato"
if pn["criterios"].get("sha256") is None:   # o que o consome e' o B(n) (T17) e o pos-rito
    pendentes.append("criterios")
    print("AVISO: vinculo\\CRITERIOS_v412.json NAO existe: o pino sai NAO_PREPARADO e entra em `pendentes`")
else:
    _cr = json.load(open(pn["criterios"]["path"], encoding="utf-8"))
    assert _cr.get("versao") == DL.UM_VERSION and _cr.get("preenchido") is True, "o CRITERIOS_v412.json nao e' o da v412 preenchido"
# ---- [v412] os pinos NOVOS, lidos dos arquivos (path e sha256 RECALCULADOS) e conferidos contra o candidato (CANDIDATO_v412.json) e o delta R7: fail-closed (a v412 nao tem insumos nem citados: os pinos do H0DN da v411 nao entram)
pn["contrato_v412"] = f(DL.CONTRATO_ARQ, sha16_do_candidato=CM["contrato"]["sha16"], nota="o contrato congelado da versao (a regua do gerador R7); CANDIDATO_v412.json o pina por sha16")
pn["bundle"] = f(DL.BUNDLE_ARQ, n=DL.N_BUNDLE, sha16_do_candidato=CM["kernel"]["bundle_sha16"], nota="o bundle dos modulos novos (fontes normalizadas, ordem topologica, sufixo da raiz)")
pn["kernel_modulos_novos"] = f(DL.BUNDLE_LISTA_ARQ, n=len(DL.BUNDLE_RELS), nota="a lista dos modulos novos (== os novos do DIFF_KERNEL == as pedras do recibo do kernel)")
pn["manifesto_pedras"] = f(DL.MANIFESTO_ARQ_PEDRAS, n_modulos=DL.N_MODULOS_DO_MANIFESTO, nota="o manifesto das pedras do contrato R11 (o delta confere o sha16 contra o contrato e o bundle)")
_VC = os.path.join(HERE, "VERBATIM_CONGELADO_%s.json" % DL.UM_VERSION)
pn["verbatim_congelado"] = f(_VC, n=(json.load(open(_VC, encoding="utf-8")).get("n") if os.path.exists(_VC) else None), n_falas_embutidas=DL.N_FALAS_V412, nota="a lista congelada das falas (registro paralelo: o um.py nao a le; so' nome, tamanho e sha256 de cada arquivo)")
_FL = os.path.join(K, "FLAGS_%s.json" % DL.UM_VERSION)
pn["kernel_flags"] = f(_FL, n_flags=CM["n_bandeiras"], sha16_do_candidato=CM["kernel"]["flags_sha16"])
pn["kernel_kh_n1"] = f(os.path.join(K, "KH_N1_%s.json" % DL.UM_VERSION), nota="o KH-N1 da v412 (o DL.KH_N1_INSUMO herdado do delta_v411 e' o nome da v411)")
for _nome in ("delta_v412_r7.py", "registros_v412_r7.py", "textos_registros_v412_r7.py", "e7_lib_v412.py", "guarda_frases_v412_r7.py", "verificar_historia_texto_v412_r7.py", "acom_conferencias_v412.py",
              "runtime_v412_codigo_r7.py", "runtime_v412_guarda.py", "gerar_candidato_v412_r7.py"):
    pn["fonte_" + _nome[:-len(".py")]] = f(os.path.join(HERE, _nome), nota="fonte autoral do construtor (pipeline R7): o gerador do candidato a importa ou le (o registro, o texto, a guarda e o runtime sao DERIVADOS dela)")
assert "fonte_" + os.path.basename(CM["gerador"])[:-len(".py")] in pn, ("o gerador do candidato nao esta' entre as fontes pinadas", CM["gerador"])
assert (pn["contrato_v412"].get("sha256") or "")[:16] == CM["contrato"]["sha16"] and (pn["bundle"].get("sha256") or "")[:16] == CM["kernel"]["bundle_sha16"] and (pn["kernel_flags"].get("sha256") or "")[:16] == CM["kernel"]["flags_sha16"], \
    "o contrato, o bundle ou o FLAGS em disco != o pino do candidato"
assert json.load(open(_FL, encoding="utf-8"))["n_flags"] == CM["n_bandeiras"], "o FLAGS_v412.json nao tem o numero de bandeiras do candidato"
pn["diffs"] = {_NDK: _dk, _NDD: _ddm}   # o estado dos dois diffs nesta corrida (sem "path": nao e' pino)
assert not any("kimi" in str((v_ or {}).get("path") or "").lower().split(os.sep) for v_ in pn.values() if isinstance(v_, dict)), "veto: nenhum pino da pasta do Kimi"
bad = [k for k, v in pn.items() if isinstance(v, dict) and "path" in v and v.get("sha256") is None and k not in pendentes]
assert not bad, ("pino sem arquivo", bad)
pn["pendentes"] = pendentes
_pp = DL.saida("PINOS_BN_%s.json" % DL.UM_VERSION)
open(_pp + ".tmp", "w", encoding="utf-8").write(json.dumps(pn, ensure_ascii=False, indent=1)); os.replace(_pp + ".tmp", _pp)
print({k: (v["sha256"] or "NAO_PREPARADO")[:16] for k, v in pn.items() if isinstance(v, dict) and "sha256" in v and not k.startswith("fonte_")}); print("fontes pinadas:", sum(1 for k in pn if k.startswith("fonte_")), "| B(n) seguinte:", B_N_SEGUINTE, "| pendentes:", pendentes or "nenhum")
