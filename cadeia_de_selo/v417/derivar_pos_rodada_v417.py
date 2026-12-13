# -*- coding: utf-8 -*-
"""derivar_pos_rodada_v417.py -- derives the tools of AFTER the run of the v417 from the v416 ones, by the version names (v416 -> v417,
v415 -> v416, k416 -> k417) and by exact replacements, each count asserted:
  * diffs_v417.py: the new files of the embedded kernel are the house modules of the candidate PLUS the third-party files (counted
    apart); the list the proof tree reads carries the house modules, and the third-party files beside;
  * bn_resolvido_v417.py: the version;
  * adaptar_arvore_da_prova_v417.py: the line of the v417 in the house generator of the proof tree (the sentence of this version);
  * revisao_final_v417.py: the run is the intermediate one (code 0); every house module and every third-party file is in the Nos kernel
    in its kernel form; the seal is the one of an intermediate version (what was reused and what was inherited, read from the seal);
  * cadeia_pos_rodada_v417.sh: the names.
The composer of the handoff is written apart (montar_handoff_e_linhagem_v417.py).
usage: python -I -B -X utf8 derivar_pos_rodada_v417.py"""
import hashlib
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
V416 = os.path.join(os.path.dirname(HERE), "v416")
sha16 = lambda b: hashlib.sha256(b).hexdigest()[:16]


def base(nome, numeros=False):
    raw = open(os.path.join(V416, nome), "rb").read()
    t = raw.decode("utf-8")
    nl = "\r\n" if "\r\n" in t else "\n"
    t = t.replace(nl, "\n")
    assert "\x00" not in t
    if numeros:
        t = t.replace("416", "\x00").replace("415", "416").replace("\x00", "417")
    else:
        t = t.replace("v416", "\x00").replace("v415", "v416").replace("\x00", "v417").replace("k416", "k417").replace("V416_ENSAIO_DIR", "V417_ENSAIO_DIR")
    return raw, t, nl


def rep(t, velho, novo, n=1):
    assert t.count(velho) == n, (velho[:80], t.count(velho), n)
    return t.replace(velho, novo)


def grava(nome, t, nl, raw, compilar=True):
    if compilar:
        compile(t, nome, "exec")
    b = t.replace("\n", nl).encode("utf-8")
    p = os.path.join(HERE, nome)
    with open(p + ".tmp", "wb") as f:
        f.write(b)
    assert os.path.getsize(p + ".tmp") == len(b)
    os.replace(p + ".tmp", p)
    print("%-36s %6d B  sha16 %s  (de %s)" % (nome, len(b), sha16(b), sha16(raw)))


# ---------------------------------------------------------------- diffs
raw, t, nl = base("diffs_v416.py")
t = rep(t, 'assert sorted(nome(k) for k in novos) == sorted(CAN["pedras"]) and all(k.startswith("TGLExt/") for k in novos), (\n'
           '    "the new modules of v417 are not the candidate\'s stones", sorted(set(map(nome, novos)) ^ set(CAN["pedras"]))[:10])\n',
        'T3P = "TGLExt/CLRSLean/"          # the third-party library sits under this folder: counted apart, never a stone of the house\n'
        'casa = [k for k in novos if not k.startswith(T3P)]\n'
        'terceiros = [k for k in novos if k.startswith(T3P)]\n'
        'assert sorted(nome(k) for k in casa) == sorted(CAN["pedras"]) and all(k.startswith("TGLExt/") and k.count("/") == 1 for k in casa) \\\n'
        '    and len(terceiros) == int(CAN["n_terceiros"]), (\n'
        '    "the new files of v417 are not the candidate\'s house modules plus its third-party files", sorted(set(map(nome, casa)) ^ set(CAN["pedras"]))[:10], len(terceiros))\n')
t = rep(t, 'out += ["", "a v417 acrescenta %d modulos novos ao kernel embutido (%d -> %d arquivos); nenhum removido; o unico mudado e\' a raiz, que importa os novos" % (\n'
           '    len(novos), len(E0), len(E1))]\n',
        'out += ["", "a v417 acrescenta %d arquivos novos ao kernel embutido (%d -> %d arquivos): %d modulos da casa e %d arquivos de uma biblioteca publica de terceiros "\n'
        '        "(em TGLExt/CLRSLean/, com a referencia a origem no cabecalho de cada um); nenhum removido; o unico mudado e\' a raiz, que importa os modulos da casa" % (\n'
        '    len(novos), len(E0), len(E1), len(casa), len(terceiros))]\n')
t = rep(t, '"novos_v417": novos, "mudados": mudados}', '"novos_v417": casa, "terceiros_v417": terceiros, "mudados": mudados}')
grava("diffs_v417.py", t, nl, raw)

# ---------------------------------------------------------------- the B(n) counter
raw, t, nl = base("bn_resolvido_v416.py")
grava("bn_resolvido_v417.py", t, nl, raw)

# ---------------------------------------------------------------- the line of the v417 in the proof tree
raw, t, nl = base("adaptar_arvore_da_prova_v416.py", numeros=True)
m = re.search(r"NOVO = \(\n.*?\nnovo_src = src\[:i\] \+ NOVO \+ src\[i:\]\n", t, re.S)
assert m, "the block of the new line was not found"
NOVO = '''NOVO = (
    "_c417p = " + J + "'v417', 'CANDIDATO_v417.json'); _k417p = " + J + "'v417', 'kernel_modulos_novos_v417.json')   # v417\\n"
    "_c417 = json.load(open(_c417p, encoding='utf-8')) if os.path.exists(_c417p) else {}; _k417 = json.load(open(_k417p, encoding='utf-8')) if os.path.exists(_k417p) else {}; "
    "_o417 = res.get('core') or {}   # v417\\n"
    "_n417 = [os.path.splitext(os.path.basename(x))[0] for x in (_k417.get('novos_v417') or [])]; _t417 = len(_k417.get('terceiros_v417') or [])   # v417\\n"
    "_r417 = '; '.join('`%s` (`%s`, all_verified %s, %d checagens)' % (k, str((_o417.get(k) or {}).get('verdict') or 'AUSENTE').split('__')[0], (_o417.get(k) or {}).get('all_verified', 'AUSENTE'), "
    "len((_o417.get(k) or {}).get('checks') or [])) for k in sorted(_c417.get('registros_v417') or [])) or 'AUSENTE'   # v417\\n"
    "_b417 = _c417['n_bandeiras'] if isinstance(_c417.get('n_bandeiras'), int) else 'AUSENTE'; "
    "_s417 = ('%s → %s' % (_c417['escada'][0], _c417['escada'][1])) if len(_c417.get('escada') or []) == 2 else 'AUSENTE'   # v417\\n"
    "L.append('- **AS PEDRAS DA v417** `%s`: %s módulos novos da casa no kernel (%s) e %s arquivos de uma biblioteca pública de terceiros, citada e auditada: a igualdade "
    "clássica das duas classes equivale à fronteira, com o teorema de Cook–Levin tomado dessa biblioteca; a fronteira equivale à existência de um leitor de unidade fixa; uma "
    "máquina padrão total, por enumeração; o eco e o zero modular na fita; o veredito lido num dígito na escala de β; o retorno de Jones em números inteiros; e as medidas do "
    "custo das realizações construídas, que são exponenciais; %s bandeiras novas, escada %s; os registros por especificação, lidos do core: %s. A fronteira segue sem termo. "
    "Validade no kernel não é creditação; o gate não se move.' % (str(_c417.get('sha256') or 'AUSENTE')[:16], len(_n417) or 'AUSENTE', "
    "', '.join('`%s` (%s)' % (m, kh(m)) for m in _n417) or 'AUSENTE', _t417 or 'AUSENTE', _b417, _s417, _r417))   # v417\\n")
novo_src = src[:i] + NOVO + src[i:]
'''
t = t[:m.start()] + NOVO + t[m.end():]
# the rehearsal on a copy keeps the folders of the earlier versions the generator reads
t = rep(t, 'for sub in ("v413", "v414", "v416", "v417"):', 'for sub in ("v413", "v414", "v415", "v416", "v417"):')
t = rep(t, '                   ("v416", ("CANDIDATO_v416.json", "kernel_modulos_novos_v416.json"))):',
        '                   ("v415", ("CANDIDATO_v415.json", "kernel_modulos_novos_v415.json")), ("v416", ("CANDIDATO_v416.json", "kernel_modulos_novos_v416.json"))):')
assert "AS PEDRAS DA v417" in t and "_c416p = " in t
grava("adaptar_arvore_da_prova_v417.py", t, nl, raw)

# ---------------------------------------------------------------- the final review
raw, t, nl = base("revisao_final_v416.py")
t = rep(t, 'check("B", "a rodada terminou com código 0 (ou 18)", RR.get("rc_final_do_lancador") in (0, 18) and RR.get("rc") in (0, 18),\n',
        'check("B", "a rodada intermediária, que sela, terminou com código 0 (nunca o ensaio)", RR.get("rc_final_do_lancador") == 0 and RR.get("rc") == 0\n'
        '      and RR.get("modo") == "INTERMEDIARIA" and RR.get("ensaio") is False,\n')
t = rep(t, 'P = jl(os.path.join(HERE, "PEDRAS_v417.json"))\n'
           'falt = []\n'
           'for x in P["pedras"]:\n'
           '    k = os.path.join(NOS, "tgl_kernel", "TGLExt", x["modulo"] + ".lean")\n'
           '    if not os.path.isfile(k) or sha(k) != x["sha256_limpa"]:\n'
           '        falt.append(x["modulo"])\n'
           'check("F", "toda pedra está no kernel do Nós na forma limpa", not falt, "%d pedras; fora: %s" % (len(P["pedras"]), falt or "nenhuma"))\n',
        'P = jl(os.path.join(HERE, "PEDRAS_v417.json"))\n'
        'falt = []\n'
        'for x in P["pedras"] + P["terceiros"]:\n'
        '    k = os.path.join(NOS, "tgl_kernel", *x["rel"].split("/"))\n'
        '    if not os.path.isfile(k) or sha(k) != x["sha256_limpa"]:\n'
        '        falt.append(x["rel"])\n'
        'check("F", "todo módulo da casa e todo arquivo de terceiros está no kernel do Nós na forma do kernel", not falt,\n'
        '      "%d módulos da casa e %d arquivos de terceiros; fora: %s" % (len(P["pedras"]), len(P["terceiros"]), falt[:5] or "nenhum"))\n'
        'CORE = jl(os.path.join(NOS, "um_absoluto.json"))["core"]\n'
        '_tp = CORE.get("third_party_v417") or {}\n'
        'check("F", "a biblioteca de terceiros: todo arquivo do índice pinado, o commit citado, nenhuma declaração fora dos três axiomas e nenhuma bandeira",\n'
        '      _tp.get("all_files_pinned") is True and _tp.get("commit") == P["biblioteca"]["commit"] and _tp.get("n_outside_the_trio") == 0\n'
        '      and _tp.get("n_flags_on_third_party") == 0 and _tp.get("all_headers_name_the_commit") is True,\n'
        '      "%s arquivos; %s declarações; commit %s" % (_tp.get("n_files_in_the_kernel"), _tp.get("n_declarations"), str(_tp.get("commit"))[:12]))\n'
        '# I. the seal of an intermediate version, read from the seal\n'
        '_rc, _inh, _qp = SELO.get("rite_checkpoints") or {}, SELO.get("selftest_inheritance_v417") or {}, CORE.get("quantum_pillar_v384") or {}\n'
        'check("I", "o selo diz o que foi a rodada: a chave dos pontos de controle ligada, nenhum rito reaproveitado, cada rito no registro",\n'
        '      _rc.get("switch_on") is True and _rc.get("reused") == 0 and _rc.get("computed_and_saved") == len(_rc.get("log") or []) > 0,\n'
        '      "reaproveitados %s; calculados %s; %s" % (_rc.get("reused"), _rc.get("computed_and_saved"), _rc.get("reading")))\n'
        'check("I", "o pilar foi reaproveitado pela chave e está verificado", _qp.get("mode") == "REUSE" and _qp.get("all_verified") is True, _qp.get("mode"))\n'
        'check("I", "o autoteste é o herdado da rodada completa selada da v416, com o selo-base e a auditoria nomeados",\n'
        '      SELO.get("fail_closed_selftest") == "FAIL_CLOSED_SELFTEST_INHERITED_FROM_SEALED_V416" and _inh.get("state") == "INHERITED"\n'
        '      and _inh.get("base_um_py_sha256") == CAN["base_sha256"] and _inh.get("audit_source_sha256") == CAN["heranca_do_autoteste"]["base"]["audit_source_sha256"],\n'
        '      "%s; selo-base %s" % (SELO.get("fail_closed_selftest"), str(_inh.get("base_seal_sha256"))[:16]))\n')
t = rep(t, '    t15 = "O que fica claro na v417" if lg == "pt" else "What becomes clear in v417"\n',
        '    t15 = "O que fica claro na v417" if lg == "pt" else "What becomes clear in v417"\n'
        '    check("G", "artigo %s: a referência da biblioteca de terceiros (o repositório e o commit)" % lg.upper(),\n'
        '          P["biblioteca"]["commit"] in rb(tex_p).decode("utf-8").replace("\\\\allowbreak{}", "").replace("\\\\_", "_"))\n')
t = rep(t, '"(feita pela gerência, sem outro modelo; `%s`, sha16 `%s`). As pedras finais vieram da oficina do Kimi e foram revisadas pela gerência; as "\n'
           '     "mudanças do programa (o artigo, o gate, os scripts da cadeia) são da própria gerência, e o autor decidiu que a revisão dela basta. Revisão é "\n',
        '"(feita pela gerência, sem outro modelo; `%s`, sha16 `%s`). Os módulos da casa vieram da pasta do executor, congelados por bytes; os arquivos de "\n'
        '     "terceiros vieram dos objetos do commit citado da biblioteca pública; as mudanças do programa (o artigo, os registros, o selo de versão "\n'
        '     "intermediária, os scripts da cadeia) são da própria gerência, e o autor decidiu que a revisão dela basta. Revisão é "\n')
grava("revisao_final_v417.py", t, nl, raw)

# ---------------------------------------------------------------- the chain
raw, t, nl = base("cadeia_pos_rodada_v416.sh")
assert "v413/pos_rito/guarda_titulo_versao_v413.py" in t and "k416" not in t
t = rep(t, 'tail -1 "$SO" | tr -d \'\\r\' | grep -Eqx "LANCADOR_RC=(0|18) RODADA_ID=[0-9a-f]{32}" || parar 0 "a ultima linha do stdout da rodada nao e\' LANCADOR_RC=0/18 RODADA_ID=..."',
        'tail -1 "$SO" | tr -d \'\\r\' | grep -Eqx "LANCADOR_RC=0 RODADA_ID=[0-9a-f]{32}" || parar 0 "a ultima linha do stdout da rodada nao e\' LANCADOR_RC=0 RODADA_ID=..."')
grava("cadeia_pos_rodada_v417.sh", t, nl, raw, compilar=False)
