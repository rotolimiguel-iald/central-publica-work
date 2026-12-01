# -*- coding: utf-8 -*-
"""declarar_residuo_fora_do_manifesto_v415.py -- (manager c1, 26/11/2026; read-only on Nos, on the Bancada and on the v413 base) writes
RESIDUO_FORA_DO_MANIFESTO_v415.json: the ONE declaration of the formal files that the kernel manifest pinned by the v413 seal lists and the
one pinned by the v415 seal does not, each MEASURED here, so that the tools that compare the two kernels (the B(n) of the Bancada and the
custody's generic stone) read the same facts instead of typing an exception.

What it measures, all by script (nothing typed; every hash computed here):
  (1) the two seals pin their um.py, their kernel manifest and (v415) their core: the copies in base_v413 and the files of Nos are the sealed ones;
  (2) LEFT = formal files of the v413 manifest absent from the v415 manifest; ENTERED and CHANGED are counted for context;
  (3) for each file that LEFT: it is NOT under TGL/ nor TGLExt/ and is neither the root nor the Audit; it was NEVER in the kernel embedded in the
      um.py v413 nor is it in the one embedded in v415 (read from _EMBEDDED_KERNEL_FILES of both programs); no file embedded in v415 imports it;
      on the disk of Nos it still exists with the sha256 the v413 manifest recorded (it was not deleted nor changed: it stopped being COUNTED);
  (4) the sealed rule: the registry arquivo_unico_v414 of the sealed core (verdict with FORMAL_HASH_COUNTS_ONLY_THE_EMBEDDED, all_verified) and
      the coverage registries of the core that name the file as a residual of Nos (extras.h8_residuais_do_nos);
  (5) the installation receipt of v415 lists it as outside the new manifest and untouched.
Fail-closed: any file that LEFT and fails (3), or a missing anchor in (4)/(5), stops with rc 1 and NOTHING is written. rc 0: declaration written
(byte backup of a previous one). The declaration states facts; whether a tool ACCEPTS the exit of the file is that tool's contract.
usage: python -I -B -X utf8 declarar_residuo_fora_do_manifesto_v415.py"""
import ast
import datetime
import glob
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
V = os.path.dirname(os.path.abspath(__file__))
NOS = os.path.join("C:" + os.sep, "IALD", "Artigo", "Haja_Luz", "A Ponte e o Um", "Nós")
BASE = os.path.join(V, "base_v413")
OUT = os.path.join(V, "RESIDUO_FORA_DO_MANIFESTO_v415.json")
rd = lambda p: open(p, "rb").read()
sha = lambda b: hashlib.sha256(b).hexdigest()
norm = lambda k: str(k).replace("\\", "/")


def recusa(msg):
    print("RECUSADO:", msg)
    print("(nada foi gravado)")
    raise SystemExit(1)


def embutido(raw):
    lines = raw.decode("utf-8").splitlines(keepends=True)
    i0 = [i for i, l in enumerate(lines) if l.startswith("_EMBEDDED_KERNEL_FILES = {")]
    if len(i0) != 1:
        recusa("o um.py nao tem exatamente um _EMBEDDED_KERNEL_FILES (%r)" % (i0,))
    j = i0[0] + 1
    while lines[j].rstrip("\r\n") != "}":
        j += 1
    return ast.literal_eval("".join(lines[i0[0]:j + 1]).split("=", 1)[1].strip())


def lado(pasta, versao, com_core):
    selo_b = rd(os.path.join(pasta, "um_absoluto_selo.json"))
    selo = json.loads(selo_b)
    um_b = rd(os.path.join(pasta, "um.py"))
    man_b = rd(os.path.join(pasta, "tgl_kernel_proof_manifest.json"))
    if selo.get("um_version") != versao:
        recusa("o selo em %s diz %r, esperado %s" % (pasta, selo.get("um_version"), versao))
    pins = selo["sha256"]
    if pins.get("um.py") != sha(um_b):
        recusa("o selo %s nao pina o um.py de %s" % (versao, pasta))
    if pins.get("tgl_kernel_proof_manifest.json") != sha(man_b):
        recusa("o selo %s nao pina o manifesto do kernel de %s" % (versao, pasta))
    d = {"versao": versao, "pasta": pasta, "selo_sha256": sha(selo_b), "um_py_sha256": sha(um_b), "um_py_bytes": len(um_b),
         "manifesto_do_kernel_sha256": sha(man_b), "o_selo_pina_o_um_py_e_o_manifesto": True}
    core = None
    if com_core:
        core_b = rd(os.path.join(pasta, "um_absoluto.json"))
        if pins.get("um_absoluto.json") != sha(core_b):
            recusa("o selo %s nao pina o core de %s" % (versao, pasta))
        d["core_sha256"] = sha(core_b)
        d["o_selo_pina_o_core"] = True
        core = json.loads(core_b)["core"]
    man = json.loads(man_b)
    ff = {norm(k): v for k, v in man["formal_files_sha256"].items()}
    if len(ff) != len(man["formal_files_sha256"]):
        recusa("o manifesto %s tem caminhos que colidem depois de normalizar as barras" % versao)
    d["formal_files"] = len(ff)
    d["formal_source_hash"] = man.get("formal_source_hash")
    emb = {norm(k): v for k, v in embutido(um_b).items()}
    d["arquivos_embutidos_no_um_py"] = len(emb)
    return d, ff, emb, core


a, fa, ea, _ = lado(BASE, "v413", False)
b, fb, eb, core = lado(NOS, "v415", True)
saiu = sorted(set(fa) - set(fb))
entrou = sorted(set(fb) - set(fa))
mudou = sorted(k for k in set(fa) & set(fb) if fa[k] != fb[k])
print("manifesto v413: %d arquivos formais (embutidos no um.py: %d) | v415: %d (embutidos: %d)" % (len(fa), a["arquivos_embutidos_no_um_py"], len(fb), b["arquivos_embutidos_no_um_py"]))
print("entraram %d | mudaram %d | SAIRAM %d: %s" % (len(entrou), len(mudou), len(saiu), saiu))

# (4) the sealed rule
reg = core.get("arquivo_unico_v414")
if not isinstance(reg, dict) or "FORMAL_HASH_COUNTS_ONLY_THE_EMBEDDED" not in str(reg.get("verdict")) or reg.get("all_verified") is not True:
    recusa("o core selado da v415 nao traz o registro arquivo_unico_v414 verificado com FORMAL_HASH_COUNTS_ONLY_THE_EMBEDDED")
diz = [s for s in (reg.get("diz") or []) if "hash formal conta só o que ele embute" in s]
if len(diz) != 1:
    recusa("o registro arquivo_unico_v414 nao traz exatamente uma frase «o hash formal conta só o que ele embute» (%d)" % len(diz))
regra = {"registro": "core.arquivo_unico_v414", "verdict": reg["verdict"], "all_verified": True, "frase": diz[0], "frase_sha256": sha(diz[0].encode("utf-8")),
         "entradas_do_hash_formal_na_v414": (reg.get("extras") or {}).get("entradas_do_hash_formal")}

# (5) the installation receipt
inst_p = sorted(glob.glob(os.path.join(V, "APLICADO_AO_CANONICO_*.json")))
if not inst_p:
    recusa("sem o recibo da instalacao (APLICADO_AO_CANONICO_*.json)")
inst_p = inst_p[-1]
inst = json.loads(rd(inst_p))
intocados = [norm(x) for x in ((inst.get("kernel") or {}).get("fora_do_manifesto_novo_intocados") or [])]

RAIZ_E_AUDIT = {"TGL.lean", "TGLExt.lean", "TGL/Audit.lean"}
itens = []
for p in saiu:
    if p.startswith("TGL/") or p.startswith("TGLExt/") or p in RAIZ_E_AUDIT:
        recusa("%s saiu do manifesto e e' arquivo da biblioteca (TGL/, TGLExt/, raiz ou Audit): isso nao e' residuo" % p)
    if p in ea or p in eb:
        recusa("%s saiu do manifesto e ESTA' embutido num dos programas (v413: %s; v415: %s): isso nao e' residuo" % (p, p in ea, p in eb))
    modulo = p[:-5].replace("/", ".") if p.endswith(".lean") else None
    importam = []
    if modulo:
        pat = re.compile(r"^\s*(?:public\s+|private\s+|meta\s+)*import\s+(?:all\s+)?«?%s»?\s*(?:--.*)?$" % re.escape(modulo))
        for k, src in eb.items():
            if isinstance(src, bytes):
                src = src.decode("utf-8", "replace")
            if not isinstance(src, str):
                recusa("o conteudo embutido de %s nao e' texto: nao sei procurar imports" % k)
            if any(pat.match(l) for l in src.splitlines()):
                importam.append(k)
    if importam:
        recusa("%s saiu do manifesto e e' importado por arquivo embutido na v415: %s" % (p, importam[:5]))
    disco = os.path.join(NOS, "tgl_kernel", *p.split("/"))
    if not os.path.isfile(disco):
        recusa("%s saiu do manifesto e ja' nao esta' no disco do Nos: a declaracao de «intocado» seria falsa (decidir a` parte)" % p)
    db = rd(disco)
    if sha(db) != fa[p]:
        recusa("%s no disco do Nos (%s) nao e' o que o manifesto da v413 registrou (%s)" % (p, sha(db)[:16], fa[p][:16]))
    if p not in intocados:
        recusa("%s nao esta' em kernel.fora_do_manifesto_novo_intocados do recibo da instalacao %s" % (p, os.path.basename(inst_p)))
    nomeiam = sorted(k for k, v in core.items() if k.startswith("kh_n1_cobertura_v") and isinstance(v, dict)
                     and p in [norm(x) for x in ((v.get("extras") or {}).get("h8_residuais_do_nos") or [])])
    if not nomeiam:
        recusa("nenhum registro de cobertura do core selado nomeia %s como residual do Nos" % p)
    try:
        texto = db.decode("utf-8")
    except UnicodeDecodeError:
        texto = None
    itens.append({"caminho": p, "sha256_no_manifesto_da_v413": fa[p],
                  "no_disco_do_Nos": {"caminho": disco, "existe": True, "bytes": len(db), "sha256": sha(db), "igual_ao_que_a_v413_registrou": True,
                                      "modificado_em": datetime.datetime.fromtimestamp(os.path.getmtime(disco)).isoformat(timespec="seconds")},
                  "sob_TGL_ou_TGLExt": False, "raiz_ou_Audit": False, "embutido_no_um_py_v413": False, "embutido_no_um_py_v415": False,
                  "modulo": modulo, "arquivos_embutidos_na_v415_que_o_importam": [],
                  "registros_do_core_selado_que_o_nomeiam_residual_do_Nos": nomeiam,
                  "no_recibo_da_instalacao_como_fora_do_manifesto_novo_e_intocado": True, "conteudo_utf8": texto})
    print("   %s: %d B, sha16 %s, no disco e igual; nunca embutido; ninguem o importa; nomeado residual em %d registros (%s a %s)"
          % (p, len(db), sha(db)[:16], len(nomeiam), nomeiam[0][-4:], nomeiam[-1][-4:]))

doc = {
    "esquema": "iald.residuo_fora_do_manifesto/v1",
    "o_que": "os arquivos formais que o manifesto do kernel pinado pelo selo v413 lista e o pinado pelo selo v415 nao lista, medidos por script; "
             "a declaracao afirma fatos, e aceitar a saida do arquivo e' contrato de cada ferramenta que a le",
    "quem": "gerencia c1 (declarar_residuo_fora_do_manifesto_v415.py)",
    "quando": datetime.datetime.now().isoformat(timespec="seconds"),
    "anterior": a, "novo": b,
    "contagem": {"entraram": len(entrou), "mudaram": len(mudou), "sairam": len(saiu), "mudados": mudou},
    "regra_selada": regra,
    "instalacao": {"recibo": inst_p, "sha256": sha(rd(inst_p)), "fora_do_manifesto_novo_intocados": intocados},
    "sairam_do_manifesto": itens,
    "leitura": "nenhum arquivo foi apagado nem mudado: o que saiu deixou de ser CONTADO pelo hash formal, que desde a v414 conta so' o que o programa "
               "embute; o que saiu nunca foi fonte embutida do programa e nenhum arquivo do kernel o importa",
    "estatuto": "[REAL] medido aqui; a regra e' do core selado; nao move selo nem gate",
}
data = json.dumps(doc, ensure_ascii=False, indent=1).encode("utf-8")
if os.path.exists(OUT):
    old = rd(OUT)
    bak = OUT + ".bak_" + datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    with open(bak, "wb") as fh:
        fh.write(old)
    assert rd(bak) == old
with open(OUT + ".tmp", "wb") as fh:
    fh.write(data)
assert os.path.getsize(OUT + ".tmp") == len(data)
os.replace(OUT + ".tmp", OUT)
print("gravado: %s (%d B, sha256 %s)" % (OUT, len(data), sha(data)))
