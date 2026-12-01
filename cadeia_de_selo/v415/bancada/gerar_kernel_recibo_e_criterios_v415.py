# -*- coding: utf-8 -*-
# [AUTORAL v415, 25/11/2026, ajudante do pos-selo da gerencia c1] o gerador de KERNEL_RECIBO_v415.json e CRITERIOS_v415.json que o B(n) pos-selo exige (T17 do esboco R3.6; PLANO_BN_v415.md 2, 3.2 item 2 e risco 4). Molde: v413/pos_build_kernel_v413.py (a forma do
# recibo KERNEL_RECIBO_R3_2 e dos CRITERIOS_R3_1), mas a fonte aqui e' a RODADA da v415 (C:\t\k415\rodada: o manifesto do kernel que o selo vai pinar, o kernel em tgl_kernel\ e as capturas do lake build e do Audit que o rito escreveu), nao um build a parte.
# [ACRESCENTADO 26/11/2026, gerencia c1 (ajudante); backup de bytes ao lado] o esboco passa a ser o R3.7 (derivado da R3.6 por bancada_vinculo_12out\R3_7\gerar_R3_7.py): com removidos (o residuo fora do manifesto, _check_damming.lean na v415),
# o recibo sai no contrato KERNEL_RECIBO_R3_7 com a chave residuo_fora_do_manifesto, lida de RESIDUO_FORA_DO_MANIFESTO_v415.json depois de conferida contra o que este gerador recalcula; sem removido, tudo como antes.
"""gerar_kernel_recibo_e_criterios_v415.py -- RODA DEPOIS DA RODADA e ANTES da instalacao. So' LE a rodada (e o v413 selado em base_v413); grava so' em v415\\kernel (recibo, arvore so-fontes, copias das capturas) e v415\\vinculo (criterios).
O que faz (tudo por script, nada digitado):
  (1) recusa, em voz alta, se a pasta da rodada nao existe ou lhe falta algo: tgl_kernel_proof_manifest.json, tgl_kernel\\, um.py, tgl_kernel_build_capture.txt e tgl_kernel_audit_capture.txt (o lake build e o Audit do rito);
  (2) as PEDRAS = TODOS os arquivos formais novos ou mudados do manifesto da rodada contra o da v413 (as da v414 e as da v415 juntas; fora a raiz TGLExt.lean e o Audit), conferidas arquivo a arquivo contra tgl_kernel\\ da rodada; remocao ou mudanca fora de TGLExt/ = recusa;
      [26/11] a remocao so' passa como RESIDUO FORA DO MANIFESTO: os removidos == os da declaracao (--residuo), e os sha256 que ela afirma (manifestos, selos e um.py anterior e da rodada, o sha no ANTES de cada caminho) == os recalculados aqui;
  (3) a arvore so-fontes (copia de TGL\\, TGLExt\\ e dos arquivos da raiz, sem .lake e sem .bak) em v415\\kernel\\arvore_so_fontes_bn, e as duas capturas copiadas, conferidas por sha256, para v415\\kernel\\logs_rodada_v415;
  (4) rc (cabecalhos '# returncode:' das capturas), sorry e erros recontados com as funcoes do PROPRIO esboco R3.7 (derivado do R3.6 pinado; 26/11);as declaracoes de cada pedra: proveniencia TGL_DECL_SOURCE do log do Audit == o modulo, nome publico, impresso no Audit, no axiom_report e nomeado na fonte;
  (5) os CRITERIOS: MEDIDO na rodada (J1 = totais do KH-N1 da rodada menos os da v413; entradas antigas do Audit identicas; tokens proibidos; R1 ausente; declaracoes novas no trio) e ESPERADO pela cobertura que o CANDIDATO mediu ANTES da rodada
      (CANDIDATO_v415.json, campo cobertura) -- esperado independente; com --esperados-da-rodada o esperado e' o medido (como a v413 fez), dito em `origem`;
  (6) a conferencia final: o proprio verificar_kernel_recibo do esboco, sobre o recibo gravado, com a rodada no lugar do Nos (o manifesto da rodada no lugar do manifesto que o selo pinara). Se reprova, o recibo e os criterios vao para *.REPROVADO_<carimbo> (nao se apaga) e rc 1.
Uso: python -I -B -X utf8 gerar_kernel_recibo_e_criterios_v415.py [--rodada <pasta>] [--esperados-da-rodada] [--saida-dir <pasta de ensaio>] ...  (rc 0 pronto; 1 recusado/reprovado)"""
import argparse
import ast
import datetime
import hashlib
import importlib.util
import json
import os
import re
import shutil
import sys
import unicodedata

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import delta_bn_v415 as DBN  # noqa: E402
import util_bn_v415 as U  # noqa: E402

TRIO = {"propext", "Classical.choice", "Quot.sound"}
RAIZ_REL, AUDIT_REL = "TGLExt.lean", "TGL/Audit.lean"
R1_ARQ = "TGLExt/TheSingularityReadsTheAttractor.lean"
sha = lambda b: hashlib.sha256(b).hexdigest()
rd = lambda p: open(p, "rb").read()
fw = lambda p: str(p).replace(os.sep, "/")


class Recusa(Exception):
    pass


def esboco():
    """o esboco R3.7 (26/11; antes o R3.6): o R3.6 pinado em PINOS_BN_v413.json (o sha vem do pino, nunca digitado) e' a base de DIFERENCAS_R3_6_R3_7.json, e o R3.7 em disco
    e' o resultado registrado nele; importado SO' para usar as funcoes dele (o __main__ dele nao roda)."""
    pin6 = U.ler_json(DBN.PINOS_BN_V413_ARQ)["esboco_R3_6"]
    if sha(rd(pin6["path"])) != pin6["sha256"]:
        raise Recusa("o esboco R3.6 em disco nao e' o pinado em PINOS_BN_v413.json")
    dif_b = rd(DBN.DIFERENCAS_R3_7)
    dif, s7 = json.loads(dif_b.decode("utf-8")), sha(rd(DBN.ESBOCO_R3_7))
    if (dif.get("base") or {}).get("sha256") != pin6["sha256"] or (dif.get("resultado") or {}).get("sha256") != s7:
        raise Recusa("o esboco R3.7 em disco (%s) nao e' a derivacao que DIFERENCAS_R3_6_R3_7.json registra a partir do R3.6 pinado" % s7[:16])
    pin = {"path": DBN.ESBOCO_R3_7, "sha256": s7, "base_R3_6_sha256": pin6["sha256"], "diferencas": {"path": DBN.DIFERENCAS_R3_7, "sha256": sha(dif_b)}}
    spec = importlib.util.spec_from_file_location("sincronizar_bancada_r37_para_o_kernel_recibo_v415", pin["path"])
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    if getattr(mod, "KERNEL_CONTRATO_R3_7", None) != "KERNEL_RECIBO_R3_7" or not hasattr(mod, "conferir_residuo_fora_do_manifesto"):
        raise Recusa("o esboco carregado nao e' o R3.7 (sem o contrato KERNEL_RECIBO_R3_7 ou sem conferir_residuo_fora_do_manifesto)")
    return mod, pin


def residuo_declarado(S, decl_p, removidos, ff_a, anterior_dir, man_ant_b, man_n_b, um_n_b, selo_n_b):
    """[ACRESCENTADO 26/11/2026] o RESIDUO FORA DO MANIFESTO: os removidos medidos aqui tem de ser EXATAMENTE os da declaracao, e os sha256 que ela afirma tem de bater com os
    que este gerador recalcula dos arquivos que pode reler (o manifesto do kernel, o selo e o um.py anteriores; os da rodada; o sha no ANTES de cada caminho). Devolve a chave
    residuo_fora_do_manifesto do recibo {declaracao: {path, sha256}, arquivos: {caminho: sha256 no ANTES}}. O esboco R3.7 confere tudo de novo, por conta propria."""
    if not os.path.isfile(decl_p):
        raise Recusa("%d arquivo(s) formal(is) do kernel anterior ausente(s) no manifesto da rodada (%s) e sem a declaracao do residuo em %s: remocao nao e' pedra" % (len(removidos), removidos[:5], decl_p))
    db = rd(decl_p)
    try:
        d = S.json_estrito(db)
    except ValueError as exc:
        raise Recusa("a declaracao do residuo %s nao e' JSON estrito: %s" % (decl_p, exc))
    if not isinstance(d, dict) or d.get("esquema") != S.RESIDUO_ESQUEMA:
        raise Recusa("a declaracao do residuo nao tem o esquema %s" % S.RESIDUO_ESQUEMA)
    itens = d.get("sairam_do_manifesto") if isinstance(d.get("sairam_do_manifesto"), list) else []
    caminhos = [i.get("caminho") for i in itens if isinstance(i, dict)]
    if len(caminhos) != len(itens) or len(set(caminhos)) != len(caminhos) or sorted(caminhos) != removidos:
        raise Recusa("os removidos medidos aqui %s != os da declaracao do residuo %s" % (removidos[:5], sorted(str(c) for c in caminhos)[:5]))
    ant, nov = d.get("anterior") or {}, d.get("novo") or {}
    fatos = [("anterior.manifesto_do_kernel_sha256", ant.get("manifesto_do_kernel_sha256"), sha(man_ant_b)),
             ("anterior.selo_sha256", ant.get("selo_sha256"), sha(rd(os.path.join(anterior_dir, "um_absoluto_selo.json")))),
             ("anterior.um_py_sha256", ant.get("um_py_sha256"), sha(rd(os.path.join(anterior_dir, "um.py")))),
             ("novo.manifesto_do_kernel_sha256", nov.get("manifesto_do_kernel_sha256"), sha(man_n_b)),
             ("novo.um_py_sha256", nov.get("um_py_sha256"), sha(um_n_b)),
             ("novo.selo_sha256", nov.get("selo_sha256"), sha(selo_n_b))]
    fatos += [("sairam_do_manifesto[%s].sha256_no_manifesto_da_v413" % i["caminho"], i.get("sha256_no_manifesto_da_v413"), ff_a[i["caminho"]]) for i in itens]
    diverge = [(n, str(v)[:16], h[:16]) for n, v, h in fatos if str(v or "").lower() != h]
    if diverge:
        raise Recusa("a declaracao do residuo afirma sha256 que este gerador nao recalcula dos arquivos: %s" % diverge[:4])
    return {"declaracao": {"path": fw(os.path.abspath(decl_p)), "sha256": sha(db)}, "arquivos": {c: ff_a[c] for c in removidos}}


def salvar(path, dados):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if os.path.exists(path):
        bak = path + ".bak_" + datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        shutil.copyfile(path, bak)
        assert rd(bak) == rd(path), ("o backup nao e' copia de bytes", bak)
    tmp = path + ".tmp"
    with open(tmp, "wb") as f:
        f.write(dados)
    assert os.path.getsize(tmp) == len(dados), ("escrita truncada", path)
    os.replace(tmp, path)
    assert rd(path) == dados


def sj(path, obj):
    salvar(path, (json.dumps(obj, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))


def funcoes_do_um_py(um_p):
    """_lean_strip_comments_and_strings e _LEAN_FORBIDDEN_TOKENS do um.py DADO (por ast; nada e' executado alem da funcao copiada)."""
    src = rd(um_p).decode("utf-8")
    tree = ast.parse(src)
    fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "_lean_strip_comments_and_strings")
    ns = {"re": re, "os": os}
    exec(compile(ast.get_source_segment(src, fn), "<um.strip>", "exec"), ns)
    toks = ast.literal_eval(next(ast.get_source_segment(src, n.value) for n in tree.body if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", None) == "_LEAN_FORBIDDEN_TOKENS"))
    return ns["_lean_strip_comments_and_strings"], toks


def audit_anterior_texto(args, ff_ant):
    """o Audit.lean do kernel ANTERIOR: --audit-anterior; ou o do Nos se o sha e' o do manifesto anterior; ou o embutido no um.py anterior (ast), conferido por sha."""
    alvo = ff_ant[AUDIT_REL]
    cand = [args.audit_anterior] if args.audit_anterior else []
    cand.append(os.path.join(DBN.NOS, "tgl_kernel", "TGL", "Audit.lean"))
    for p in cand:
        if p and os.path.isfile(p) and sha(rd(p)) == alvo:
            return rd(p).decode("utf-8"), p
    um = os.path.join(args.anterior_dir, "um.py")
    src = rd(um).decode("utf-8")
    emb = ast.literal_eval(next(ast.get_source_segment(src, n.value) for n in ast.parse(src).body if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", None) == "_EMBEDDED_KERNEL_FILES"))
    t = emb.get(AUDIT_REL)
    if t is None or sha(t.encode("utf-8")) != alvo:
        raise Recusa("nao achei o Audit.lean do kernel anterior com o sha do manifesto anterior (%s): nem em --audit-anterior, nem no Nos, nem embutido no um.py anterior" % alvo[:16])
    return t, "embutido em " + um


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--rodada", default=DBN.RODADA)
    ap.add_argument("--versao", default=DBN.UM_VERSION_BN)
    ap.add_argument("--anterior-dir", default=DBN.BASE_UM_PY_ANTERIOR, help="o selo, o manifesto, o core e o um.py da versao ANTERIOR (v413: base_v413, copias de bytes)")
    ap.add_argument("--um-py", default=None, help="o um.py da rodada (padrao: <rodada>\\um.py)")
    ap.add_argument("--audit-anterior", default=None)
    ap.add_argument("--candidato-json", default=DBN.CANDIDATO_JSON)
    ap.add_argument("--esperados-da-rodada", action="store_true")
    ap.add_argument("--saida-dir", default=None, help="so' para ensaio: grava kernel\\ e vinculo\\ sob esta pasta em vez de v415\\")
    ap.add_argument("--residuo", default=DBN.RESIDUO_ARQ, help="[26/11] a declaracao do residuo fora do manifesto (so' lida quando ha removidos)")
    a = ap.parse_args(argv)
    kdir = os.path.join(a.saida_dir, "kernel") if a.saida_dir else DBN.KERNEL_DIR
    vdir = os.path.join(a.saida_dir, "vinculo") if a.saida_dir else DBN.VINCULO_DIR
    arv = os.path.join(kdir, "arvore_so_fontes_bn")
    R, V = a.rodada, a.versao
    # (1) a rodada tem de existir, inteira
    need = {"manifesto": os.path.join(R, "tgl_kernel_proof_manifest.json"), "tgl_kernel": os.path.join(R, "tgl_kernel"), "um.py": a.um_py or os.path.join(R, "um.py"),
            "build": os.path.join(R, "tgl_kernel_build_capture.txt"), "audit": os.path.join(R, "tgl_kernel_audit_capture.txt")}
    falta = [k for k, p in need.items() if not (os.path.isdir(p) if k == "tgl_kernel" else os.path.isfile(p))]
    if not os.path.isdir(R) or falta:
        raise Recusa("A RODADA DA %s NAO ESTA' PRONTA em %s: falta %s. Este gerador so' roda DEPOIS da rodada (o rito escreve o manifesto, o kernel e as capturas) e ANTES da instalacao; nada foi escrito." % (V, R, falta or "a pasta"))
    S, esb_pin = esboco()
    man_n_b = rd(need["manifesto"])
    man_n = json.loads(man_n_b.decode("utf-8"))
    selo_ant = U.ler_json(os.path.join(a.anterior_dir, "um_absoluto_selo.json"))
    man_ant_b = rd(os.path.join(a.anterior_dir, "tgl_kernel_proof_manifest.json"))
    if (selo_ant.get("sha256") or {}).get("tgl_kernel_proof_manifest.json") != sha(man_ant_b):
        raise Recusa("o manifesto do kernel anterior (copia) nao e' o que o selo anterior pina")
    man_a = json.loads(man_ant_b.decode("utf-8"))
    ff_n, ff_a = man_n.get("formal_files_sha256"), man_a.get("formal_files_sha256")
    if not isinstance(ff_n, dict) or not isinstance(ff_a, dict) or not ff_n or not ff_a:
        raise Recusa("manifesto sem formal_files_sha256")
    for nome, m in (("da rodada", man_n), ("anterior", man_a)):
        for c in ("lean_version", "lake_version"):
            if not (isinstance(m.get(c), list) and m.get(c) and all(isinstance(s, str) and s.strip() for s in m.get(c))):
                raise Recusa("o manifesto %s nao traz %s como LISTA nao vazia de texto (N1m)" % (nome, c))
    if RAIZ_REL not in ff_n or AUDIT_REL not in ff_n or RAIZ_REL not in ff_a or AUDIT_REL not in ff_a:
        raise Recusa("a raiz ou o Audit nao estao nos manifestos")
    # (2) as pedras: o conjunto TODO (as da v414 e as da v415 juntas)
    removidos = sorted(set(ff_a) - set(ff_n))
    um_n_b = rd(need["um.py"])
    selo_n_p = os.path.join(R, "um_absoluto_selo.json")
    residuo = None
    if removidos:   # [26/11] so' como residuo fora do manifesto declarado e conferido (o esboco R3.7 confere de novo)
        if not os.path.isfile(selo_n_p):
            raise Recusa("%d arquivo(s) formal(is) do kernel anterior ausente(s) no manifesto da rodada e a rodada nao tem o selo (%s): o residuo nao e' conferivel" % (len(removidos), selo_n_p))
        selo_n_b = rd(selo_n_p)
        pins_n = json.loads(selo_n_b.decode("utf-8")).get("sha256") or {}
        if pins_n.get("um.py") != sha(um_n_b) or pins_n.get("tgl_kernel_proof_manifest.json") != sha(man_n_b):
            raise Recusa("o selo da rodada nao pina o um.py e o manifesto do kernel da rodada")
        residuo = residuo_declarado(S, a.residuo, removidos, ff_a, a.anterior_dir, man_ant_b, man_n_b, um_n_b, selo_n_b)
    pedras_rel = sorted(c for c in ff_n if c not in (RAIZ_REL, AUDIT_REL) and ff_n[c] != ff_a.get(c))
    fora = [c for c in pedras_rel if not (c.startswith("TGLExt/") and c.endswith(".lean"))]
    if fora or not pedras_rel:
        raise Recusa("pedras vazias ou fora de TGLExt/*.lean (N1l): %s" % (fora[:5] or "nenhuma pedra"))
    kt = os.path.join(R, "tgl_kernel")
    mal = [c for c, h in ff_n.items() if not os.path.isfile(os.path.join(kt, *c.split("/"))) or sha(rd(os.path.join(kt, *c.split("/")))) != h]
    if mal:
        raise Recusa("o tgl_kernel da rodada nao bate com o manifesto da rodada em %d arquivo(s): %s" % (len(mal), mal[:5]))
    # (3) a arvore so-fontes e as capturas (copias conferidas)
    if os.path.isdir(arv):
        os.replace(arv, arv + "_anterior_" + datetime.datetime.now().strftime("%Y%m%d_%H%M%S"))
    os.makedirs(arv)
    ign = shutil.ignore_patterns("*.bak*")
    for rel in ("TGL", "TGLExt"):
        shutil.copytree(os.path.join(kt, rel), os.path.join(arv, rel), copy_function=shutil.copy2, ignore=ign)
    for f in os.listdir(kt):
        p = os.path.join(kt, f)
        if os.path.isfile(p) and ".bak" not in f:
            shutil.copy2(p, os.path.join(arv, f))
    n_lean, n_o16, links = S.contar_lean_recursivo(arv)
    if links:
        raise Recusa("a arvore so-fontes tem juncao ou link: %s" % links[:3])
    bak_na_arvore = [os.path.join(d, f) for d, _, fs in os.walk(arv) for f in fs if ".bak" in f]
    if bak_na_arvore:
        raise Recusa("a arvore so-fontes tem .bak: %s" % bak_na_arvore[:3])
    for c, h in ff_n.items():
        if sha(rd(os.path.join(arv, *c.split("/")))) != h:
            raise Recusa("a arvore so-fontes diverge do manifesto em %s" % c)
    logs = {}
    for k, nome in (("build", "tgl_kernel_build_capture_%s.txt" % V), ("audit", "tgl_kernel_audit_capture_%s.txt" % V)):
        dst = os.path.join(kdir, "logs_rodada_%s" % V, nome)
        b = rd(need[k])
        if os.path.exists(dst):
            if rd(dst) != b:
                raise Recusa("a copia %s ja existe e difere da captura da rodada: nao sobrescrevo" % dst)
        else:
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            with open(dst + ".tmp", "wb") as f:
                f.write(b)
            os.replace(dst + ".tmp", dst)
        assert rd(dst) == b
        logs[k] = (dst, b)
    # (4) rc, sorry, erros, e as declaracoes
    txt = {k: S.normalizar_log(b)[0] for k, (_, b) in logs.items()}
    rcs = [int(x) for t in (rd(need["build"]).decode("utf-8", "replace"), rd(need["audit"]).decode("utf-8", "replace")) for x in re.findall(r"(?m)^# returncode:\s*(-?\d+)\s*$", t)]
    if not rcs or any(rcs):
        raise Recusa("rc das capturas (cabecalhos '# returncode:'): %s (exige ao menos um e todos 0)" % (rcs,))
    n_sorry = sum(S.contar_sorry(t)[0] for t in txt.values())
    n_err = sum(len(S.RE_LOG_ERRO.findall(t)) for t in txt.values())
    if n_sorry or n_err:
        raise Recusa("as capturas tem sorry=%d erros=%d (o recibo exige zero)" % (n_sorry, n_err))
    AL = txt["audit"]
    # os NOMES (axiomas, proveniencia, cobertura) vem do texto BRUTO (UTF-8; so' o fim de linha normalizado): o NFKC do esboco funde nomes distintos (ex.: TGLExt.QGClosureCertificate.H e a versao com o H duplo U+210D: 25 nomes na v413)
    ALR = logs["audit"][1].decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
    axm = {}
    for m in re.finditer(r"(?m)^'([^\n]+)' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)", ALR):
        axm[m.group(1)] = [x.strip() for x in (m.group(2) or "").replace("\n", " ").split(",") if x.strip()]
    prov = {}
    for ln in ALR.splitlines():
        if ln.startswith("TGL_DECL_SOURCE\t"):
            p = ln.split("\t")
            if len(p) != 3 or not re.fullmatch(r"TGL(?:Ext)?(?:\.[A-Za-z0-9_]+)*", p[2]) or p[1] in prov:
                raise Recusa("linha TGL_DECL_SOURCE malformada ou repetida: %r" % ln[:120])
            prov[p[1]] = p[2].replace(".", "/") + ".lean"
    cov = re.search(r"TGL_AXIOM_COVERAGE_TOTAL decl=(\d+) thm=(\d+) fora_do_trio=(\d+)", ALR)
    if not (axm and prov and cov):
        raise Recusa("o log do Audit nao tem axiomas, proveniencia e a linha de cobertura")
    c_decl, c_thm, c_fora = (int(x) for x in cov.groups())
    if not (c_decl == len(axm) == len(prov) and c_fora == 0):
        raise Recusa("KH-N1: cobertura %s != #axiomas %d / #proveniencia %d, ou fora_do_trio != 0" % ((c_decl, c_thm, c_fora), len(axm), len(prov)))
    if any(not set(v) <= TRIO for v in axm.values()) or any(not set(v) <= TRIO for v in (man_n.get("axiom_report") or {}).values()):
        raise Recusa("axioma fora do trio no log do Audit ou no axiom_report do manifesto da rodada")
    ar_n, ar_a = man_n.get("axiom_report") or {}, man_a.get("axiom_report") or {}
    decl_log = {m.group(1) for m in S.RE_LOG_DECL.finditer(AL)}
    # o N1k do esboco compara cada declaracao com o log NORMALIZADO (NFKC, sem Cf): so' nome estavel sob essa normalizacao pode ser declarado numa pedra (os demais ficam ditos em `omitidas`)
    estavel = lambda n: "".join(c for c in unicodedata.normalize("NFKC", n) if unicodedata.category(c) != "Cf") == n
    pedras, sem_decl, omitidas = [], [], {}
    for rel in pedras_rel:
        fonte = rd(os.path.join(arv, *rel.split("/"))).decode("utf-8-sig")
        dl0 = sorted({n for n, r in prov.items() if r == rel and not n.startswith("_private.") and n in ar_n and n.split(".")[-1].strip("\u00ab\u00bb")
                      and re.search(r"(?<![\w'.])" + re.escape(n.split(".")[-1].strip("\u00ab\u00bb")) + r"(?![\w'])", fonte)})
        dl = [n for n in dl0 if estavel(n) and n in decl_log]
        if len(dl) != len(dl0):
            omitidas[rel] = [n for n in dl0 if n not in dl]
        if not dl:
            sem_decl.append(rel)
        pedras.append({"path": rel, "sha256": ff_n[rel], "declaracoes": dl})
    aud_mods = []
    for rel in list(sem_decl):
        if S.auditar_fonte_de_auditoria(rd(os.path.join(arv, *rel.split("/"))).decode("utf-8-sig"))["ok"]:
            aud_mods.append(rel)
    ainda = [r for r in sem_decl if r not in aud_mods]
    if ainda:
        raise Recusa("%d pedra(s) sem nenhuma declaracao aceita (N1k) e que nao sao modulo de auditoria: %s (o B(n) recusaria o recibo)" % (len(ainda), ainda[:8]))
    for p in pedras:
        if p["path"] in aud_mods:
            p["declaracoes"] = []
    # (5) os criterios: medido e esperado
    core_a = json.loads(rd(os.path.join(a.anterior_dir, "um_absoluto.json")).decode("utf-8"))["core"]
    cov_a = (core_a.get("kernel_formalization") or {}).get("axiom_coverage_v392") or {}
    if not isinstance(cov_a.get("decl"), int) or not isinstance(cov_a.get("thm"), int):
        raise Recusa("o core anterior nao traz kernel_formalization.axiom_coverage_v392 {decl, thm}")
    audit_old, audit_old_origem = audit_anterior_texto(a, ff_a)
    nomes_antigos = sorted({x.lstrip("@") for x in S.RE_PRINT_AXIOMS_NOME.findall(audit_old)})
    iguais = sum(1 for n in nomes_antigos if n in axm and set(axm[n]) == set(ar_a.get(n, ["?"])))
    strip_fn, toks = funcoes_do_um_py(need["um.py"])
    hits = []
    for d, _, fs in os.walk(arv):
        for f in fs:
            if f.lower().endswith(".lean"):
                code = strip_fn(rd(os.path.join(d, f)).decode("utf-8"))
                hits += ["%s:%s" % (os.path.relpath(os.path.join(d, f), arv), t) for t in toks if re.search(r"\b%s\b" % re.escape(t), code) and not f.startswith("Probe")]
    novas = [n for n in axm if n not in ar_a]
    medido = {"j1_declaracoes": c_decl - cov_a["decl"], "j1_teoremas": c_thm - cov_a["thm"], "j1_fora_do_trio": c_fora, "audit_entradas_antigas_identicas": iguais, "tokens_proibidos": len(hits),
              "r1_ausente": not os.path.exists(os.path.join(arv, *R1_ARQ.split("/"))), "declaracoes_novas_no_trio": all(set(axm[n]) <= TRIO for n in novas)}
    if a.esperados_da_rodada:
        esperado, orig = dict(medido), "esperados = medido da rodada (como a v413 fez; NAO independentes)"
    else:
        cj = U.ler_json(a.candidato_json)
        cc = cj.get("cobertura") or {}
        if not (isinstance(cc.get("decl"), int) and isinstance(cc.get("thm"), int) and cc.get("fora_do_trio") == 0):
            raise Recusa("o candidato nao traz cobertura {decl, thm, fora_do_trio=0} (CANDIDATO_v415.json): use --esperados-da-rodada (dito em `origem`)")
        esperado = {"j1_declaracoes": cc["decl"] - cov_a["decl"], "j1_teoremas": cc["thm"] - cov_a["thm"], "j1_fora_do_trio": 0, "audit_entradas_antigas_identicas": len(nomes_antigos), "tokens_proibidos": 0,
                    "r1_ausente": True, "declaracoes_novas_no_trio": True}
        orig = ("[DERIVED] esperados INDEPENDENTES da rodada: J1 = a cobertura que o CANDIDATO mediu antes da rodada (%s, sha256 %s) menos os totais do core anterior (%s); entradas antigas do Audit identicas = todas (%d nomes do Audit anterior); "
                "zero token proibido; R1 ausente; declaracoes novas no trio" % (os.path.basename(a.candidato_json), sha(rd(a.candidato_json))[:16], os.path.basename(os.path.join(a.anterior_dir, "um_absoluto.json")), len(nomes_antigos)))
    x19 = "sim" if any(os.path.basename(p["path"]) == S.X19_PEDRA for p in pedras) else "nao"
    imp = S.impressao_formal(ff_a)
    ep_audit = [p["path"] for p in pedras if p["path"] in aud_mods]
    contrato = "KERNEL_RECIBO_R3_7" if residuo else ("KERNEL_RECIBO_R3_4" if ep_audit else "KERNEL_RECIBO_R3_2")   # [26/11] R3_7 = o R3_4 + o residuo fora do manifesto
    recibo = {"contrato": contrato, "versao": V, "rc": 0, "sorry": n_sorry, "erros": n_err,
              "build_full_log": {"path": fw(logs["build"][0]), "sha256": sha(logs["build"][1])}, "audit_log": {"path": fw(logs["audit"][0]), "sha256": sha(logs["audit"][1])},
              "toolchain": {"lean_version": man_n["lean_version"], "lake_version": man_n["lake_version"]}, "arvore": fw(arv),
              "raiz": {"path": RAIZ_REL, "sha256_antes": ff_a[RAIZ_REL], "sha256_depois": ff_n[RAIZ_REL]}, "audit": {"path": AUDIT_REL, "sha256_antes": ff_a[AUDIT_REL], "sha256_depois": ff_n[AUDIT_REL]},
              "pedras": pedras, "formal_files_antes": ff_a, "axiomas": sorted(TRIO),
              "varredura_tokens": {"recursiva": True, "arquivos_lean": n_lean, "arquivos_lean_em_TGLExt_O16": n_o16},
              "criterios": {k: {"medido": v} for k, v in medido.items()},
              "nos_kernel_impressao": {"definicao": "sha256 do JSON canonico de formal_files_sha256 do manifesto pinado pelo selo anterior (v413)", "antes": imp, "depois": imp},
              "quando_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
              "nota": "gerado por gerar_kernel_recibo_e_criterios_v415.py a partir da RODADA %s (as pedras sao as da v413 para a v415: as da v414 e as da v415 juntas; o manifesto, o kernel e as capturas do lake build e do Audit sao os do rito); a arvore so-fontes e as capturas "
                      "estao copiadas e conferidas em v415\\kernel; NAO conferido ainda contra o selo da v415 (o B(n) o confere no passo 10)" % R}
    if ep_audit:
        recibo["modulos_de_auditoria"] = ep_audit
    if residuo:   # [26/11]
        recibo["residuo_fora_do_manifesto"] = residuo
        recibo["nota"] += ("; RESIDUO FORA DO MANIFESTO (R3.7): %s (declarado em %s, sha256 %s; o contrato e' o KERNEL_RECIBO_R3_7: o esboco R3.7 confere cada arquivo por conta propria)"
                           % (", ".join(removidos), os.path.basename(a.residuo), residuo["declaracao"]["sha256"]))
    crit = {"contrato": "CRITERIOS_R3_1", "versao": V, "preenchido": True, "x19": x19, "esperados": esperado, "origem": orig + "; x19=%r: a LightNetStandardWedgeDataBGL %s entre as pedras" % (x19, "consta" if x19 == "sim" else "nao consta"),
            "nota": "NOT_FALSIFIED nunca e creditacao; nada aqui move o gate"}
    kp, cp = os.path.join(kdir, "KERNEL_RECIBO_%s.json" % V), os.path.join(vdir, "CRITERIOS_%s.json" % V)
    sj(kp, recibo)
    sj(cp, crit)
    # (6) a conferencia final: o verificador do proprio esboco, com a rodada no lugar do Nos
    nos_sim = {"_kernel_man": man_n, "kernel": {"lean_version": man_n["lean_version"], "lake_version": man_n["lake_version"], "sha256": sha(man_n_b)},
               "dir": R, "um_py": {"sha256": sha(um_n_b)}}   # [26/11] o R3.7 le, no residuo, a pasta (tgl_kernel\), o um.py e o selo da rodada no lugar dos do Nos
    if os.path.isfile(selo_n_p):
        nos_sim["_selo_raw"] = rd(selo_n_p)
    pre_sim = {"kernel_anterior": {"raiz_sha256": ff_a[RAIZ_REL], "audit_sha256": ff_a[AUDIT_REL], "impressao_formal": imp}}
    crit_carregado = S.carregar_criterios(cp, sha(rd(cp)), V)
    passa, detalhe, _pino = S.verificar_kernel_recibo(kp, V, nos_sim, sha(rd(kp)), pre_sim, False, crit_carregado)
    if not passa:
        carimbo = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        os.replace(kp, kp + ".REPROVADO_" + carimbo)
        os.replace(cp, cp + ".REPROVADO_" + carimbo)
        raise Recusa("O VERIFICADOR DO ESBOCO REPROVOU O RECIBO: %s (recibo e criterios movidos para *.REPROVADO_%s; nada foi apagado)" % (detalhe, carimbo))
    print("KERNEL_RECIBO %s  sha256 %s  | CRITERIOS %s  sha256 %s" % (kp, sha(rd(kp))[:16], cp, sha(rd(cp))[:16]))
    print("contrato %s | %d pedras (%d declaracoes) | medido == esperado: %s | arvore %s (%d .lean) | verificador do esboco (sha16 %s): PASSA" % (
        recibo["contrato"], len(pedras), sum(len(p["declaracoes"]) for p in pedras), medido == esperado, arv, n_lean, esb_pin["sha256"][:16]))
    print("medido:", json.dumps(medido), "| origem do Audit anterior:", audit_old_origem[:80])
    if residuo:   # [26/11]
        print("RESIDUO FORA DO MANIFESTO (R3.7): %s | declaracao %s sha256 %s | conferido pelo verificador do esboco R3.7: %s"
              % (", ".join(removidos), a.residuo, residuo["declaracao"]["sha256"], ((_pino or {}).get("residuo_fora_do_manifesto") or {}).get("frase")))
    if omitidas:
        print("declaracoes de nome instavel sob NFKC/Cf deixadas de fora das pedras (o N1k do esboco nao as aceitaria):", json.dumps(omitidas, ensure_ascii=False)[:400])
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        sys.exit(main(sys.argv[1:]))
    except Recusa as exc:
        print("RECUSADO:", exc)
        sys.exit(1)
