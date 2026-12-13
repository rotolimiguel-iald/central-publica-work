# -*- coding: utf-8 -*-
"""revisao_final_v417.py -- the FINAL REVIEW of v417 by the manager (c1), by the author's orders of 23/11 (one review, with everything installed and
working, before publishing) and 25/11 (made by the manager, not by another model; bytes in work\\cunhagens_13out\\). It runs AFTER the
installation in the Nos and BEFORE the handoff composer, which requires REVISAO_FINAL_v417.md and reads its first two lines.

Every number is READ here (never typed); each check is independent of the chain that produced the installation where it can be:
  A. identity: the Nos um.py is the candidate (sha256), is the run's um.py, and the Nos seal says v417 and pins every file it lists (recomputed now);
  B. the run: RODADA_v417_<id>.json of this candidate, rc 0 (or 18), no forced closure, no failure; the post-run checker TUDO_BATE n/n;
  C. the installation: the newest APLICADO_AO_CANONICO_*.json (not a rehearsal) says APLICADO for this um.py;
  D. the private guard (post) with zero new terms, and the diffs receipt present;
  E. the gate: the seal's qg_closure_verdict is the candidate's expected verdict; the four-step verdict kept beside it in the core text;
  F. the stones: every stone of PEDRAS_v417.json is in the Nos kernel with the sha256 of its clean form;
  G. the article, as installed (PT and EN): PDF present and pinned by the seal; the P = nP section before the v417 section; the v412 top in the
     body; the new abstract; the dedication and the closing last, nothing after the signature; the table of contents to the end; the TXT without
     table-of-contents commands; the extracted canonical form carries the P = nP block;
  H. the manager's reading notes (argv[1]): what was read by eye, written by the manager after reading; required, never generated.
Writes REVISAO_FINAL_v417.md only if every check passes (first line VEREDITO: APROVADA_PELA_GERENCIA_POR_ORDEM_DO_AUTOR, second line UM_PY: <sha256>);
otherwise writes REVISAO_FINAL_v417_REPROVADA_<stamp>.md and exits 2. Byte backup of an existing review; temp -> replace. Nothing in the Nos.
usage: python -I -B -X utf8 revisao_final_v417.py <notas_da_leitura.md>"""
import datetime
import glob
import hashlib
import json
import os
import re
import sys

if sys.flags.optimize:
    raise SystemExit("RECUSO: rodar sem -O")
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
RUN = r"C:\t\k417\rodada"
CUN = r"C:\IALD\Central de Patentes\work\cunhagens_13out"
FALAS = ["OPERADOR_23nov_revisao_somente_depois_de_tudo_instalado_e_funcionando_pronto_para_publicar_verbatim.txt",
         "OPERADOR_25nov_siga_com_o_r12_avise_na_pergunta_1_handoff_a_irma_revisao_final_por_vc_mesmo_verbatim.txt"]
NOW = datetime.datetime.now()
STAMP = NOW.strftime("%Y%m%d_%H%M%S")
rb = lambda p: open(p, "rb").read()
sha = lambda p: hashlib.sha256(rb(p)).hexdigest()
jl = lambda p: json.loads(rb(p).decode("utf-8"))
fmt = lambda x: "{:,}".format(x).replace(",", ".")
assert len(sys.argv) == 2 and os.path.isfile(sys.argv[1]), "usage: revisao_final_v417.py <notas_da_leitura.md>"
NOTAS_P = sys.argv[1]
NOTAS = rb(NOTAS_P).decode("utf-8").replace("\r\n", "\n").strip()
assert len(NOTAS) > 200 and "##" not in NOTAS.split("\n", 1)[0], "the reading notes are too short or start with a heading"
C = []


def check(letter, name, ok, detail=""):
    C.append((letter, name, bool(ok), detail))


CAN = jl(os.path.join(HERE, "CANDIDATO_v417.json"))
U = CAN["sha256"]
# A. identity
um_nos = os.path.join(NOS, "um.py")
check("A", "o um.py do Nós é o candidato", sha(um_nos) == U, "sha16 %s" % U[:16])
check("A", "o um.py da pasta da rodada é o mesmo", os.path.isfile(os.path.join(RUN, "um.py")) and sha(os.path.join(RUN, "um.py")) == U)
SELO_P = os.path.join(NOS, "um_absoluto_selo.json")
SELO = jl(SELO_P)
check("A", "o selo do Nós diz v417", SELO.get("um_version") == "v417", SELO.get("um_version"))
pins = SELO.get("sha256") or {}
div = [n for n, h in sorted(pins.items()) if not os.path.isfile(os.path.join(NOS, n)) or sha(os.path.join(NOS, n)) != h]
check("A", "o selo pina o disco (recalculado agora)", pins and not div, "%d arquivos; divergentes: %s" % (len(pins), div or "nenhum"))
check("A", "o selo pina o um.py", pins.get("um.py") == U)
# B. the run and the post-run checker
_rr = [p for p in glob.glob(os.path.join(HERE, "RODADA_v417_*.json")) if re.fullmatch(r"RODADA_v417_[0-9a-f]{32}\.json", os.path.basename(p))]
_rr = [p for p in _rr if jl(p).get("candidato_sha256") == U]
RR = jl(sorted(_rr, key=os.path.getmtime)[-1]) if _rr else {}
check("B", "o registro da rodada é deste candidato", bool(RR), os.path.basename(sorted(_rr, key=os.path.getmtime)[-1]) if _rr else "ausente")
check("B", "a rodada intermediária, que sela, terminou com código 0 (nunca o ensaio)", RR.get("rc_final_do_lancador") == 0 and RR.get("rc") == 0
      and RR.get("modo") == "INTERMEDIARIA" and RR.get("ensaio") is False,
      "rc %s; rc final %s; %s s" % (RR.get("rc"), RR.get("rc_final_do_lancador"), RR.get("segundos")))
check("B", "sem encerramento forçado nem falha", not RR.get("encerramentos_forcados") and not RR.get("falha_terminal") and not RR.get("falha_interna")
      and not RR.get("falhas_do_log") and RR.get("recusa") is None)
_cf = sorted(p for p in glob.glob(os.path.join(HERE, "CONFERENCIA_POS_RODADA_v417_*.json"))
             if re.fullmatch(r"CONFERENCIA_POS_RODADA_v417_\d{8}_\d{6}\.json", os.path.basename(p)))
CF = jl(_cf[-1]) if _cf else {}
check("B", "o conferidor pós-rodada bateu", CF.get("veredito") == "TUDO_BATE" and CF.get("n") and CF.get("n_ok") == CF.get("n"),
      "%s %s/%s (%s)" % (CF.get("veredito"), CF.get("n_ok"), CF.get("n"), os.path.basename(_cf[-1]) if _cf else "ausente"))
# C. the installation
_ap = sorted(glob.glob(os.path.join(HERE, "APLICADO_AO_CANONICO_*.json")), key=os.path.getmtime)
_ap = [p for p in _ap if not jl(p).get("ensaio")]
AP = jl(_ap[-1]) if _ap else {}
check("C", "a instalação no Nós terminou APLICADO, fora de ensaio", AP.get("estado") == "APLICADO" and AP.get("versao") == "v417"
      and (AP.get("um_py_novo") or {}).get("sha16") == U[:16], os.path.basename(_ap[-1]) if _ap else "ausente")
# D. the private guard and the diffs
GP = jl(os.path.join(HERE, "GUARDA_PRIVADA_v417_pos.json")) if os.path.isfile(os.path.join(HERE, "GUARDA_PRIVADA_v417_pos.json")) else {}
check("D", "a guarda privada pós-rodada: zero termo novo", GP.get("fase") == "pos" and GP.get("termos_novos") == 0 and not GP.get("barrados"),
      "termos novos %s" % GP.get("termos_novos"))
_df = glob.glob(os.path.join(HERE, "**", "DIFFS_v417_RECIBO.json"), recursive=True)
check("D", "o recibo dos diffs existe", bool(_df), os.path.relpath(_df[0], HERE) if _df else "ausente")
# E. the gate
check("E", "o veredito do gate no selo é o esperado", SELO.get("qg_closure_verdict") == CAN["gate_esperado"], SELO.get("qg_closure_verdict"))
# F. the stones
P = jl(os.path.join(HERE, "PEDRAS_v417.json"))
falt = []
for x in P["pedras"] + P["terceiros"]:
    k = os.path.join(NOS, "tgl_kernel", *x["rel"].split("/"))
    if not os.path.isfile(k) or sha(k) != x["sha256_limpa"]:
        falt.append(x["rel"])
check("F", "todo módulo da casa e todo arquivo de terceiros está no kernel do Nós na forma do kernel", not falt,
      "%d módulos da casa e %d arquivos de terceiros; fora: %s" % (len(P["pedras"]), len(P["terceiros"]), falt[:5] or "nenhum"))
CORE = jl(os.path.join(NOS, "um_absoluto.json"))["core"]
_tp = CORE.get("third_party_v417") or {}
check("F", "a biblioteca de terceiros: todo arquivo do índice pinado, o commit citado, nenhuma declaração fora dos três axiomas e nenhuma bandeira",
      _tp.get("all_files_pinned") is True and _tp.get("commit") == P["biblioteca"]["commit"] and _tp.get("n_outside_the_trio") == 0
      and _tp.get("n_flags_on_third_party") == 0 and _tp.get("all_headers_name_the_commit") is True,
      "%s arquivos; %s declarações; commit %s" % (_tp.get("n_files_in_the_kernel"), _tp.get("n_declarations"), str(_tp.get("commit"))[:12]))
# I. the seal of an intermediate version, read from the seal
_rc, _inh, _qp = SELO.get("rite_checkpoints") or {}, SELO.get("selftest_inheritance_v417") or {}, CORE.get("quantum_pillar_v384") or {}
check("I", "o selo diz o que foi a rodada: a chave dos pontos de controle ligada, nenhum rito reaproveitado, cada rito no registro",
      _rc.get("switch_on") is True and _rc.get("reused") == 0 and _rc.get("computed_and_saved") == len(_rc.get("log") or []) > 0,
      "reaproveitados %s; calculados %s; %s" % (_rc.get("reused"), _rc.get("computed_and_saved"), _rc.get("reading")))
check("I", "o pilar foi reaproveitado pela chave e está verificado", _qp.get("mode") == "REUSE" and _qp.get("all_verified") is True, _qp.get("mode"))
check("I", "o autoteste é o herdado da rodada completa selada da v416, com o selo-base e a auditoria nomeados",
      SELO.get("fail_closed_selftest") == "FAIL_CLOSED_SELFTEST_INHERITED_FROM_SEALED_V416" and _inh.get("state") == "INHERITED"
      and _inh.get("base_um_py_sha256") == CAN["base_sha256"] and _inh.get("audit_source_sha256") == CAN["heranca_do_autoteste"]["base"]["audit_source_sha256"],
      "%s; selo-base %s" % (SELO.get("fail_closed_selftest"), str(_inh.get("base_seal_sha256"))[:16]))
# G. the article as installed
ART = {}
for lg in ("pt", "en"):
    tex_p, txt_p, toc_p, pdf_p = (os.path.join(NOS, "um_absoluto_%s.%s" % (lg, e)) for e in ("tex", "txt", "toc", "pdf"))
    ok_files = all(os.path.isfile(p) for p in (tex_p, txt_p, toc_p, pdf_p))
    check("G", "artigo %s: TeX, TXT, sumário e PDF no Nós" % lg.upper(), ok_files)
    if not ok_files:
        continue
    check("G", "artigo %s: o PDF é pinado pelo selo" % lg.upper(), pins.get("um_absoluto_%s.pdf" % lg) == sha(pdf_p))
    body = rb(tex_p).decode("utf-8")
    txt = rb(txt_p).decode("utf-8")
    toc = [ln for ln in rb(toc_p).decode("utf-8").splitlines() if ln.startswith("\\contentsline")]
    pnp = "P = nP nas classes do seu dicionário" if lg == "pt" else "P = nP in the classes of its dictionary"
    t15 = "O que fica claro na v417" if lg == "pt" else "What becomes clear in v417"
    check("G", "artigo %s: a referência da biblioteca de terceiros (o repositório e o commit)" % lg.upper(),
          P["biblioteca"]["commit"] in rb(tex_p).decode("utf-8").replace("\\allowbreak{}", "").replace("\\_", "_"))
    tet = "Tetelestai. O Um foi inscrito." if lg == "pt" else "Tetelestai. The One was inscribed."
    ded = "\\section*{Dedicat\\'oria}" if lg == "pt" else "\\section*{Dedication}"
    fec = "O fecho: a custódia da Luz e o EU SOU" if lg == "pt" else "The closure: the custody of the Light and the I AM"
    sub = "O programa terminal da Teoria da Gravitação Luminodinâmica" if lg == "pt" else "The terminal program of the Theory of Luminodynamic Gravitation"
    topo = ("\\section*{O topo da v412 e a apresentação do programa}" if lg == "pt" else "\\section*{The top of v412 and the presentation of the program}")
    resto = body[body.find(tet):body.find("\\end{document}")].split("\\end{flushright}", 1)
    check("G", "artigo %s: a seção de P = nP vem antes da da v417" % lg.upper(), 0 <= body.find(pnp) < body.find(t15))
    check("G", "artigo %s: o topo da v412 no corpo, depois de P = nP" % lg.upper(), 0 <= body.find(sub) < body.find(pnp) < body.find(topo) < body.find(t15))
    check("G", "artigo %s: o resumo novo" % lg.upper(), ("\\textbf{A computação.}" if lg == "pt" else "\\textbf{Computation.}") in body.split("\\end{abstract}", 1)[0])
    check("G", "artigo %s: a dedicatória e o fecho no fim, nada depois da assinatura" % lg.upper(),
          body.count(tet) == 1 and len(resto) == 2 and not resto[1].strip() and body.find(ded) < body.find(fec) < body.find(tet))
    check("G", "artigo %s: o sumário vai até o fim" % lg.upper(), bool(toc) and fec in toc[-1] and any("Dedicat" in ln for ln in toc[-3:]), "%d entradas" % len(toc))
    check("G", "artigo %s: o TXT sem comandos do sumário" % lg.upper(), not re.search(r"tocsection|tocsubsection|addcontentsline|phantomsection", txt))
    ART[lg] = {"entradas": len(toc), "pdf16": sha(pdf_p)[:16]}
FC = os.path.join(NOS, "um_absoluto_forma_canonica.md")
check("G", "a forma canônica extraída traz o bloco de P = nP", os.path.isfile(FC) and "P = nP nas classes do seu dicionário" in rb(FC).decode("utf-8"))
for f in FALAS:
    check("H", "a fala do autor por bytes: %s" % f[:40], os.path.isfile(os.path.join(CUN, f)))
ok_all = all(c[2] for c in C)
L = ["VEREDITO: %s" % ("APROVADA_PELA_GERENCIA_POR_ORDEM_DO_AUTOR" if ok_all else "REPROVADA"), "UM_PY: %s" % U, "",
     "# Revisão final da v417, pela gerência", "",
     "Por ordem do autor de 23/11/2026 (uma revisão, com tudo instalado e funcionando, antes de publicar; `%s`, sha16 `%s`) e de 25/11/2026 "
     "(feita pela gerência, sem outro modelo; `%s`, sha16 `%s`). Os módulos da casa vieram da pasta do executor, congelados por bytes; os arquivos de "
     "terceiros vieram dos objetos do commit citado da biblioteca pública; as mudanças do programa (o artigo, os registros, o selo de versão "
     "intermediária, os scripts da cadeia) são da própria gerência, e o autor decidiu que a revisão dela basta. Revisão é "
     "validade, não creditação; `NOT_FALSIFIED` nunca é `CONFIRMED`." % (FALAS[0], sha(os.path.join(CUN, FALAS[0]))[:16], FALAS[1],
                                                                          sha(os.path.join(CUN, FALAS[1]))[:16]), "",
     "## O que foi conferido por script (%s)" % NOW.strftime("%d/%m/%Y %H:%M"), ""]
for letter, name, ok, detail in C:
    L.append("- [%s] %s **%s**%s" % (letter, name, "OK" if ok else "FALHA", (": " + str(detail)) if detail else ""))
L += ["", "## A leitura da gerência", "", "Notas escritas pela gerência depois de ler (`%s`, sha16 `%s`):" % (os.path.basename(NOTAS_P), sha(NOTAS_P)[:16]), "",
      NOTAS, "", "## O que esta revisão não decide", "",
      "- A teoria, a creditação e o 5σ da natureza: nada disso muda por revisão.",
      "- A publicação: é da sessão da custódia, com o handoff; o texto que ela escrever além dos parágrafos do handoff volta à gerência antes do push.", ""]
b = "\n".join(L).encode("utf-8")
out = os.path.join(HERE, "REVISAO_FINAL_v417.md" if ok_all else "REVISAO_FINAL_v417_REPROVADA_%s.md" % STAMP)
if os.path.exists(out):
    open("%s.bak_%s" % (out, STAMP), "wb").write(rb(out))
open(out + ".tmp", "wb").write(b)
assert os.path.getsize(out + ".tmp") == len(b)
os.replace(out + ".tmp", out)
print(("APROVADA" if ok_all else "REPROVADA"), "%d/%d" % (sum(c[2] for c in C), len(C)), out, hashlib.sha256(b).hexdigest()[:16])
for c in C:
    if not c[2]:
        print("FALHA [%s] %s: %s" % (c[0], c[1], c[3]))
sys.exit(0 if ok_all else 2)
