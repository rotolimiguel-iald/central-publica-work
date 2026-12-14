# -*- coding: utf-8 -*-
"""adaptar_arvore_da_prova_v417.py -- (post-run of v417; mold: v416\\adaptar_arvore_da_prova_v416.py) adds to the house generator of the proof tree
(...\\cadeia_de_selo\\arvore_da_prova.py, the one the house runs at each seal) the line of the STONES OF v417, by the method of the earlier versions
(one line per version in section 8, the newest first, with a byte backup .bak_<date>_p417 beside it). The new line has NO number nor hash typed:
when the tree is generated it reads v417\\CANDIDATO_v417.json (the sha16 of the installed um.py, the flags, the ladder, the registers),
v417\\kernel_modulos_novos_v417.json (the new modules, written by diffs_v417.py from the two embedded kernels), the kernel in Nos (the sha16 of each
module, by the tree's own kh()) and the core (verdict prefix, all_verified and the number of checks of each register); what is missing comes out
AUSENTE (the tree's ruler). Text with only what is true; no history.
Without --executar: REHEARSAL -- applies the change to a COPY in v417\\ensaio_arvore\\ (with copies of the manifests the generator reads beside itself
and of the files the new line and the v416 line read), runs the copy with «v416 dry» (it only reads Nos; writes arvore_dry.md in the rehearsal
folder) and checks that the new line came out, before the v416 line, and that the title is the requested version's. With --executar (MANAGER ACT,
after the run): writes the house generator (backup first; atomic swap) and stops."""
import hashlib
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
V = Path(__file__).resolve().parent
CS = V.parent
ARV = CS / "arvore_da_prova.py"
EXEC = "--executar" in sys.argv
TS = time.strftime("%Y%m%d_%H%M%S")
sha = lambda b: hashlib.sha256(b).hexdigest()
src = ARV.read_bytes().decode("utf-8")
J = "os.path.join(os.path.dirname(os.path.abspath(__file__)), "
ANC = "_c416p = " + J + "'v416', 'CANDIDATO_v416.json')"
assert src.count(ANC) == 1, ("the anchor of the v416 block is not unique", src.count(ANC))
assert "AS PEDRAS DA v417" not in src, "the generator already has the v417 line -- nothing to do"
i = src.index(ANC)
i = src.rindex("\n", 0, i) + 1
NOVO = (
    "_c417p = " + J + "'v417', 'CANDIDATO_v417.json'); _k417p = " + J + "'v417', 'kernel_modulos_novos_v417.json')   # v417\n"
    "_c417 = json.load(open(_c417p, encoding='utf-8')) if os.path.exists(_c417p) else {}; _k417 = json.load(open(_k417p, encoding='utf-8')) if os.path.exists(_k417p) else {}; "
    "_o417 = res.get('core') or {}   # v417\n"
    "_n417 = [os.path.splitext(os.path.basename(x))[0] for x in (_k417.get('novos_v417') or [])]; _t417 = len(_k417.get('terceiros_v417') or [])   # v417\n"
    "_r417 = '; '.join('`%s` (`%s`, all_verified %s, %d checagens)' % (k, str((_o417.get(k) or {}).get('verdict') or 'AUSENTE').split('__')[0], (_o417.get(k) or {}).get('all_verified', 'AUSENTE'), "
    "len((_o417.get(k) or {}).get('checks') or [])) for k in sorted(_c417.get('registros_v417') or [])) or 'AUSENTE'   # v417\n"
    "_b417 = _c417['n_bandeiras'] if isinstance(_c417.get('n_bandeiras'), int) else 'AUSENTE'; "
    "_s417 = ('%s → %s' % (_c417['escada'][0], _c417['escada'][1])) if len(_c417.get('escada') or []) == 2 else 'AUSENTE'   # v417\n"
    "L.append('- **AS PEDRAS DA v417** `%s`: %s módulos novos da casa no kernel (%s) e %s arquivos de uma biblioteca pública de terceiros, citada e auditada: a igualdade "
    "clássica das duas classes equivale à fronteira, com o teorema de Cook–Levin tomado dessa biblioteca; a fronteira equivale à existência de um leitor de unidade fixa; uma "
    "máquina padrão total, por enumeração; o eco e o zero modular na fita; o veredito lido num dígito na escala de β; o retorno de Jones em números inteiros; e as medidas do "
    "custo das realizações construídas, que são exponenciais; o bit do sentido, a máquina que lê o próprio código, a busca que lê os códigos e o não como relógio; a oração "
    "de Tomita onde há traço; %s bandeiras novas, escada %s; os registros por especificação, lidos do core: %s. A fronteira segue sem termo. "
    "Validade no kernel não é creditação; o gate é o da v416, sem mudança de regra.' % (str(_c417.get('sha256') or 'AUSENTE')[:16], len(_n417) or 'AUSENTE', "
    "', '.join('`%s` (%s)' % (m, kh(m)) for m in _n417) or 'AUSENTE', _t417 or 'AUSENTE', _b417, _s417, _r417))   # v417\n")
novo_src = src[:i] + NOVO + src[i:]
compile(novo_src, "arvore_da_prova.py", "exec")
for proib in ("CONFIRMED", "PROVED_BY", "P_EQUALS_NP", "TURING_SOLVED", "CLAY_SOLVED", "MILLENNIUM", "P = nP", "P = NP", "decide SAT", "sem o leitor"):
    assert proib not in NOVO, ("forbidden word in the new line", proib)
if EXEC:
    bk = ARV.with_name(ARV.name + ".bak_%s_p417" % TS)
    bk.write_bytes(ARV.read_bytes())
    assert bk.read_bytes() == ARV.read_bytes()
    b = novo_src.encode("utf-8")
    tmp = ARV.with_name(ARV.name + ".tmp_p417")
    tmp.write_bytes(b)
    assert tmp.stat().st_size == len(b)
    tmp.replace(ARV)
    print("arvore_da_prova.py: the v417 line added | backup", bk.name, "| sha16", sha(b)[:16])
    sys.exit(0)
# ------------------------------------------------------------------ REHEARSAL on a copy (it only reads Nos)
E = V / "ensaio_arvore"
if E.exists():
    shutil.rmtree(E)
for sub in ("v413", "v414", "v415", "v416", "v417"):
    (E / sub).mkdir(parents=True)
(E / "arvore_da_prova_v417_ENSAIO.py").write_bytes(novo_src.encode("utf-8"))
for n in ("v353_incorporacao_manifesto.json", "v354_incorporacao_manifesto.json", "v355_incorporacao_manifesto.json"):
    if (CS / n).exists():
        shutil.copyfile(CS / n, E / n)
for sub, nomes in (("v413", ("ESPERADOS_v413.json", "kernel_modulos_novos_v413.json")), ("v414", ("CANDIDATO_v414.json",)),
                   ("v415", ("CANDIDATO_v415.json", "kernel_modulos_novos_v415.json")), ("v416", ("CANDIDATO_v416.json", "kernel_modulos_novos_v416.json"))):
    for n in nomes:
        if (CS / sub / n).exists():
            shutil.copyfile(CS / sub / n, E / sub / n)
shutil.copyfile(V / "CANDIDATO_v417.json", E / "v417" / "CANDIDATO_v417.json")
KM = Path(sys.argv[sys.argv.index("--modulos") + 1]) if "--modulos" in sys.argv else V / "kernel_modulos_novos_v417.json"
assert KM.is_file(), ("the module list (diffs_v417.py, or its rehearsal with --modulos <file>) is missing", str(KM))
shutil.copyfile(KM, E / "v417" / "kernel_modulos_novos_v417.json")
r = subprocess.run([sys.executable, "-B", "-X", "utf8", str(E / "arvore_da_prova_v417_ENSAIO.py"), "v416", "dry"], capture_output=True, text=True, encoding="utf-8",
                   errors="replace", stdin=subprocess.DEVNULL, timeout=900)
md = (E / "arvore_dry.md").read_text(encoding="utf-8") if (E / "arvore_dry.md").exists() else ""
lin = [l for l in md.split("\n") if l.startswith("- **AS PEDRAS DA v417**")]
tit = md.split("\n", 1)[0] if md else ""
ok = r.returncode == 0 and len(lin) == 1 and tit.endswith("(v416)") and md.index("AS PEDRAS DA v417") < md.index("AS PEDRAS DA v416")
rec = {"quando": time.strftime("%Y-%m-%d %H:%M:%S"), "ok": ok, "rc": r.returncode, "titulo": tit, "linha_v417": lin[0] if lin else None,
       "gerador_sha16_antes": sha(ARV.read_bytes())[:16], "gerador_sha16_depois_da_troca": sha(novo_src.encode("utf-8"))[:16], "saida": (r.stdout + r.stderr)[-1500:],
       "nota": "ENSAIO: copia em v417\\ensaio_arvore (v416 dry); o gerador da casa NAO foi tocado"}
(E / "ENSAIO_ARVORE_v417.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({k: rec[k] for k in ("ok", "rc", "titulo", "gerador_sha16_antes", "gerador_sha16_depois_da_troca")}, ensure_ascii=False))
print((lin[0] if lin else "SEM A LINHA DA v417: " + (r.stdout + r.stderr)[-600:])[:700])
sys.exit(0 if ok else 1)
