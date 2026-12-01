# -*- coding: utf-8 -*-
"""adaptar_arvore_da_prova_v415.py -- (post-run of v415; mold: v413\\pos_rito\\adaptar_arvore_da_prova_v413.py) adds to the house generator of the
proof tree (...\\cadeia_de_selo\\arvore_da_prova.py, the one the house runs at each seal) the line of the STONES OF v415, by the method of the earlier
versions (one line per version in section 8, the newest first, with a byte backup .bak_<date>_p415 beside it). v414 was never published: its stones
enter in the same line, because v415 contains it whole. The new line has NO number nor hash typed: when the tree is generated it reads
v415\\CANDIDATO_v415.json (the sha16 of the installed um.py, the flags, the ladder, the registers), v414\\CANDIDATO_v414.json (the flags and the start
of the ladder), v415\\kernel_modulos_novos_v415.json (the new modules of v414 and of v415 and the module v414 changed, written by diffs_v415.py from
the two embedded kernels), the kernel in Nos (the sha16 of each module, by the tree's own kh()) and the core (verdict prefix, all_verified and the
number of checks of each register); what is missing comes out AUSENTE (the tree's ruler). Text by the method of 17/11 (only what is true; no history).
Without --executar: REHEARSAL -- applies the change to a COPY in v415\\ensaio_arvore\\ (with copies of the three manifests the generator reads beside
itself and of the files the new line reads), runs the copy with «v413 dry» (it only reads Nos; writes arvore_dry.md in the rehearsal folder) and
checks that the new line came out, before the v413 line, and that the title is the requested version's. With --executar (MANAGER ACT, after the
run): writes the house generator (backup first; atomic swap) and stops."""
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
ANC = "_e413p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'v413', 'ESPERADOS_v413.json')"
assert src.count(ANC) == 1, ("the anchor of the v413 block is not unique", src.count(ANC))
assert "AS PEDRAS DA v415" not in src, "the generator already has the v415 line -- nothing to do"
i = src.index(ANC)
i = src.rindex("\n", 0, i) + 1
J = "os.path.join(os.path.dirname(os.path.abspath(__file__)), "
NOVO = (
    "_c415p = " + J + "'v415', 'CANDIDATO_v415.json'); _k415p = " + J + "'v415', 'kernel_modulos_novos_v415.json'); _c414p = " + J + "'v414', 'CANDIDATO_v414.json')   # v415\n"
    "_c415 = json.load(open(_c415p, encoding='utf-8')) if os.path.exists(_c415p) else {}; _k415 = json.load(open(_k415p, encoding='utf-8')) if os.path.exists(_k415p) else {}; "
    "_c414 = json.load(open(_c414p, encoding='utf-8')) if os.path.exists(_c414p) else {}; _o415 = res.get('core') or {}   # v415\n"
    "_n414 = [os.path.splitext(os.path.basename(x))[0] for x in (_k415.get('novos_v414') or [])]; _n415 = [os.path.splitext(os.path.basename(x))[0] for x in (_k415.get('novos_v415') or [])]; "
    "_x415 = [os.path.splitext(os.path.basename(x))[0] for x in (_k415.get('mudados_pela_v414') or []) if x != 'TGLExt.lean']   # v415\n"
    "_r415 = '; '.join('`%s` (`%s`, all_verified %s, %d checagens)' % (k, str((_o415.get(k) or {}).get('verdict') or 'AUSENTE').split('__')[0], (_o415.get(k) or {}).get('all_verified', 'AUSENTE'), "
    "len((_o415.get(k) or {}).get('checks') or [])) for k in sorted(_c415.get('registros') or [])) or 'AUSENTE'   # v415\n"
    "_b415 = (_c414['n_bandeiras'] + _c415['n_bandeiras']) if (isinstance(_c414.get('n_bandeiras'), int) and isinstance(_c415.get('n_bandeiras'), int)) else 'AUSENTE'; "
    "_s415 = ('%s → %s' % (_c414['escada'][0], _c415['escada'][1])) if (len(_c414.get('escada') or []) == 2 and len(_c415.get('escada') or []) == 2) else 'AUSENTE'   # v415\n"
    "L.append('- **AS PEDRAS DA v415** `%s`: a v414 inteira, com %s módulos novos no kernel (%s), e %s módulos novos da v415 (%s): a descida em quatro camadas, "
    "o processo que só responde com testemunha, as leituras sobre GF(2) e o solver de paridades, a verificação na máquina padrão por um segundo caminho e os "
    "contratos nomeados medidos no kernel; o módulo da v413 que a v414 mudou: %s (sha16 no kernel: %s); %s bandeiras novas, escada %s; os registros por "
    "especificação, lidos do core: %s. Validade no kernel não é creditação; o gate não se move.' % ("
    "str(_c415.get('sha256') or 'AUSENTE')[:16], len(_n414) or 'AUSENTE', ', '.join('`%s` (%s)' % (m, kh(m)) for m in _n414) or 'AUSENTE', "
    "len(_n415) or 'AUSENTE', ', '.join('`%s` (%s)' % (m, kh(m)) for m in _n415) or 'AUSENTE', ', '.join('`%s`' % m for m in _x415) or 'AUSENTE', "
    "', '.join(kh(m) for m in _x415) or 'AUSENTE', _b415, _s415, _r415))   # v415\n")
novo_src = src[:i] + NOVO + src[i:]
compile(novo_src, "arvore_da_prova.py", "exec")
for proib in ("CONFIRMED", "PROVED_BY", "P_EQUALS_NP", "TURING_SOLVED", "CLAY_SOLVED", "MILLENNIUM", "P = nP", "P = NP", "decide SAT"):
    assert proib not in NOVO, ("forbidden word in the new line", proib)
if EXEC:
    bk = ARV.with_name(ARV.name + ".bak_%s_p415" % TS)
    bk.write_bytes(ARV.read_bytes())
    assert bk.read_bytes() == ARV.read_bytes()
    b = novo_src.encode("utf-8")
    tmp = ARV.with_name(ARV.name + ".tmp_p415")
    tmp.write_bytes(b)
    assert tmp.stat().st_size == len(b)
    tmp.replace(ARV)
    print("arvore_da_prova.py: the v415 line added | backup", bk.name, "| sha16", sha(b)[:16])
    sys.exit(0)
# ------------------------------------------------------------------ REHEARSAL on a copy (it only reads Nos)
E = V / "ensaio_arvore"
if E.exists():
    shutil.rmtree(E)
for sub in ("v413", "v414", "v415"):
    (E / sub).mkdir(parents=True)
(E / "arvore_da_prova_v415_ENSAIO.py").write_bytes(novo_src.encode("utf-8"))
for n in ("v353_incorporacao_manifesto.json", "v354_incorporacao_manifesto.json", "v355_incorporacao_manifesto.json"):
    if (CS / n).exists():
        shutil.copyfile(CS / n, E / n)
for n in ("ESPERADOS_v413.json", "kernel_modulos_novos_v413.json"):
    if (CS / "v413" / n).exists():
        shutil.copyfile(CS / "v413" / n, E / "v413" / n)
shutil.copyfile(CS / "v414" / "CANDIDATO_v414.json", E / "v414" / "CANDIDATO_v414.json")
shutil.copyfile(V / "CANDIDATO_v415.json", E / "v415" / "CANDIDATO_v415.json")
KM = Path(sys.argv[sys.argv.index("--modulos") + 1]) if "--modulos" in sys.argv else V / "kernel_modulos_novos_v415.json"
assert KM.is_file(), ("the module list (diffs_v415.py, or its rehearsal with --modulos <file>) is missing", str(KM))
shutil.copyfile(KM, E / "v415" / "kernel_modulos_novos_v415.json")
r = subprocess.run([sys.executable, "-B", "-X", "utf8", str(E / "arvore_da_prova_v415_ENSAIO.py"), "v413", "dry"], capture_output=True, text=True, encoding="utf-8",
                   errors="replace", stdin=subprocess.DEVNULL, timeout=600)
md = (E / "arvore_dry.md").read_text(encoding="utf-8") if (E / "arvore_dry.md").exists() else ""
lin = [l for l in md.split("\n") if l.startswith("- **AS PEDRAS DA v415**")]
tit = md.split("\n", 1)[0] if md else ""
ok = r.returncode == 0 and len(lin) == 1 and tit.endswith("(v413)") and md.index("AS PEDRAS DA v415") < md.index("AS PEDRAS DA v413")
rec = {"quando": time.strftime("%Y-%m-%d %H:%M:%S"), "ok": ok, "rc": r.returncode, "titulo": tit, "linha_v415": lin[0] if lin else None,
       "gerador_sha16_antes": sha(ARV.read_bytes())[:16], "gerador_sha16_depois_da_troca": sha(novo_src.encode("utf-8"))[:16], "saida": (r.stdout + r.stderr)[-1500:],
       "nota": "ENSAIO: copia em v415\\ensaio_arvore (v413 dry); o gerador da casa NAO foi tocado"}
(E / "ENSAIO_ARVORE_v415.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({k: rec[k] for k in ("ok", "rc", "titulo", "gerador_sha16_antes", "gerador_sha16_depois_da_troca")}, ensure_ascii=False))
print((lin[0] if lin else "SEM A LINHA DA v415")[:1500])
sys.exit(0 if ok else 1)
