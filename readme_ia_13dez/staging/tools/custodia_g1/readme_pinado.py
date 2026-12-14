# -*- coding: utf-8 -*-
"""O README PINADO (plano de 02/11/2026; ordem do operador de 03/11/2026: «chegou a hora de finalizarmos o readme como vc sugeriu pinado»).

README.md = template + partes de prosa humana + PRIMORDIAL.json (+ o bloco das portas, que gerar_portas.py mantém entre os marcadores).
O PINO (`PINO_README.json`) guarda o sha256 do README gerado, do PRIMORDIAL.json, do template, das partes e do selo de que nasceu:
`--verificar` regenera o README e o compara byte a byte com o disco e com o pino; sai 0 se confere, 1 se não (a G1 recusa a custódia).

Modos:
  --gerar               (padrão) escreve README e PINO_README.json
  --verificar           regenera, compara com o README do disco e com o pino; imprime as divergências; exit 0/1
  --conferir-fontes     junto de --verificar: refaz o PRIMORDIAL das fontes de hoje e o compara (ignora custodia.*, que é o commit)
  --extrair-partes      lê um README e grava as partes de prosa em --partes (uma vez, na migração); confere que o README se reconstrói
  --guarda ARQ          grava a guarda de frases (textos.portao da G1) em ARQ.json; exit 1 se houver violação nas partes GERADAS

Princípios (a régua da casa): nenhum número digitado (tudo do PRIMORDIAL.json); falha visível; o 4,44 nunca sozinho; NOT_FALSIFIED não é
CONFIRMED; o protocolo de colapso não entra; o README não passa de 40.960 bytes (L01 da G1); backup de bytes antes de substituir."""
import argparse
import hashlib
import json
import os
import re
import sys
import time
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from custodia_g1 import primordial as PRIM  # type: ignore
    from custodia_g1 import textos  # type: ignore
    from custodia_g1.caminhos import Caminhos  # type: ignore
else:
    from . import primordial as PRIM
    from . import textos
    from .caminhos import Caminhos

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:  # noqa: BLE001
        pass

# AO LADO (01/12/2026, claude-site-custodia; decisão do operador por bytes, work\cunhagens_13out\OPERADOR_01dez_nao_tem_problema_aumentarmos_o_
# readme_o_problema_e_informacao_essencial_nao_visivel_e_nao_indexada_verbatim.txt, sha16 7b1ede3ce6736fbe; decisoes\TETO_README_v416.json): era
# TETO = 40960. Na v416 o resumo do artigo selado não cabia (o README daria 41.249 bytes) e sairia do README; o operador decidiu que o README
# cresce, porque o problema é a informação essencial ficar invisível e sem índice. O teto passa a 49.152 bytes (48 KiB).
# AO LADO (13/12/2026, claude-site-custodia; ordem do operador por bytes, work\cunhagens_13out\OPERADOR_13dez_melhorar_o_readme_signo_beta_tgl_
# anotacao_permanente_indice_singular_portas_e_leitura_das_ias_teoremas_verbatim.txt, sha16 ce16443033c56c9c; decisoes\TETO_README_v2_13dez.json):
# era TETO = 49152. O README passa a ser o índice singular (o signo, como ler tudo, os teoremas versão a versão); o teto sobe a 81.920 bytes
# (80 KiB), abaixo do corte medido de ~100.000 caracteres por documento de um leitor real (19/09/2026): o README inteiro segue numa leitura só.
TETO = 81920                       # L01 da G1: o teto do README
MARCA_SIGNO = "<!-- SIGNO_BETA_TGL"   # a nota permanente do signo (13/12/2026): o README sem ela não sai do gerador
MARCA_INI, MARCA_FIM = "<!-- PORTAS:INI -->", "<!-- PORTAS:FIM -->"
# fórmulas da régua que o README usa e o portão da G1 (textos.FORMULAS) ainda não conhece — declaradas aqui e gravadas na GUARDA.json
FORMULAS_README_EXTRA = ("NOT_FALSIFIED ≠ CONFIRMED", "NOT_FALSIFIED ≠ `CONFIRMED`")
PRIVADO = Path(os.environ.get("USERPROFILE", str(Path.home()))) / ".iald_privado" / "termos_guarda_readme.json"
SEP = {"ponto": ".", "virg": ","}


class Falha(SystemExit):
    def __init__(self, msg):
        super().__init__("FALHA: " + msg)


def sha256b(b):
    return hashlib.sha256(b).hexdigest()


def sha256f(p):
    return sha256b(Path(p).read_bytes())


# ================================================================================================= o contexto
class Ctx:
    def __init__(self, P, prim_bytes):
        self.P = P
        self.itens = P["itens"]
        self.urls = P["urls"]
        self.fontes = P["fontes"]
        self.prim_sha16 = sha256b(prim_bytes)[:16]
        self.tex = {"abstract": None, "dedicatoria": None, "info": {"arquivo": TEX_ARQ, "origem": None, "sha256": None, "conferido_com_o_selo": False,
                                                                     "resumo": "mantido_antigo", "dedicatoria": "ausente", "avisos": ["tex nao carregado"]}}   # main() o preenche

    def v(self, id_):
        if id_ not in self.itens:
            raise Falha("item ausente no PRIMORDIAL.json: " + id_)
        return self.itens[id_]["valor"]

    def u(self, k):
        if k not in self.urls:
            raise Falha("URL ausente no PRIMORDIAL.json: " + k)
        return self.urls[k]["url"]

    def b(self, k):
        x = self.urls[k]["bytes"]
        if x is None:
            raise Falha("bytes ausentes para a URL " + k)
        return x

    def f(self, nome, campo):
        if nome not in self.fontes or self.fontes[nome].get(campo) is None:
            raise Falha("fonte/campo ausente: %s.%s" % (nome, campo))
        return self.fontes[nome][campo]


# ================================================================================================= formatos
def ponto(n):
    return format(int(n), ",").replace(",", ".")


def virg(n):
    return format(int(n), ",")


def mm(x, nd=2):
    s = ("%." + str(nd) + "f") % abs(x)
    return ("−" if x < 0 else "") + s


def cient(p):
    m, e = ("%.1e" % p).split("e")
    sup = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
    return "%s×10%s" % (m, str(int(e)).translate(sup))


# ================================================================================================= os blocos
# AO LADO (26/11/2026, claude-site-custodia; correção 1 da gerência c1 na custódia da v415): onde o README mostra o gate, o veredito dos
# quatro degraus fica ao lado, lido do selo pelo item selo.gate_quatro_degraus do PRIMORDIAL (o item só existe quando o selo traz o campo
# e ele difere do gate; sem ele, tudo sai como antes). A frase da linha 10 é a do handoff da v415.
def _gate4(C):
    it = C.itens.get("selo.gate_quatro_degraus")
    return it["valor"] if it else None


def b_gate_ao_lado(C):
    g4 = _gate4(C)
    return (" The verdict of the four degrees stays beside it, unchanged (`%s`)." % g4) if g4 else ""


def b_gate_ao_lado_campo(C):
    return " · `qg_closure_verdict_four_degrees`" if _gate4(C) else ""


def b_primordial(C):
    v = C.v
    z, zd, p = v("hubble.z_disc"), v("hubble.z_delta"), v("hubble.p_disc_unilateral")
    pin = v("selo.pin_um_py")
    return (
        "# The Boundary — Theory of Luminodynamic Gravitation (TGL)\n\n"
        "<!-- PINADO por tools/custodia_g1/readme_pinado.py · fonte PRIMORDIAL.json sha16 %s · pino PINO_README.json · não editar à mão -->\n\n"
        "> **PRIMORDIAL · seal %s** (%s) `[REAL — read by script]` · `um.py` sha256 `%s` · kernel %d files / %d terms, ladder %d/%d, "
        "in the trio · gate `%s`%s\n>\n"
        "> **Hubble-ratio test** (Phase 9 V2, pre-registered, opened once on %s, frozen verdict function): z_disc = **%sσ** calibrated (one-sided p = %s) against the "
        "flat-ΛCDM reading of the ladder, for K = E(z*)^{2β/3} with β = α√e fixed by the axiom and zero adjusted parameters · TGL’s own side z_δ = %sσ "
        "(prior power %sσ) · ln B(TGL/ΛCDM) = %s and ln B(TGL/β free) = %s (a Bayes factor, not a σ; fixed β beats free β) · `NOT_FALSIFIED_POWERED` · "
        "**below the %dσ step of accreditation (%s < %d)**; the calibration `%s` was the management’s choice (raw %s and %s). `NOT_FALSIFIED ≠ CONFIRMED`.\n>\n"
        "> PROVED = validity in the kernel; CONFIRMED is accreditation, the one refused word; β_TGL in nature at %dσ is the open step. Source: `%s.json` sha16 `%s`.\n"
        % (C.prim_sha16, v("selo.versao"), v("selo.timestamp"), pin, v("kernel.arquivos_formais"), v("kernel.declaracoes"), v("kernel.escada_limpa"), v("kernel.escada_esperada"),
           v("selo.gate"), (" · four degrees unchanged, beside (row 10)" if _gate4(C) else ""),   # AO LADO (26/11/2026): o ponteiro, texto da gerência c1
           v("hubble.data_abertura"), mm(z), cient(p), mm(zd), mm(v("hubble.poder_previo")), mm(v("hubble.lnB_lcdm")), mm(v("hubble.lnB_beta_livre")),
           v("hubble.degrau_creditacao_sigma"), mm(z), v("hubble.degrau_creditacao_sigma"), v("hubble.calibracao"), mm(v("hubble.z_disc_bruto")), mm(v("hubble.z_delta_bruto")),
           v("hubble.degrau_creditacao_sigma"), v("hubble.id"), C.f("resultado_fase9_v2", "sha16")))


def b_hubble_pt(C):
    v = C.v
    vir = lambda x: x.replace(".", ",")
    pt = ("*PT \u2014 Raz\u00e3o de Hubble (Fase 9 V2, pr\u00e9-registrada): z_disc = %sσ calibrado (p unilateral %s) contra o ΛCDM plano, com β = α√e fixo e zero par\u00e2metros ajustados; "
          "z_δ = %sσ (poder pr\u00e9vio %sσ); ln B(TGL/ΛCDM) = %s e ln B(TGL/β livre) = %s (ln B n\u00e3o \u00e9 σ; β fixo vence β livre); `NOT_FALSIFIED_POWERED`; "
          "**abaixo do degrau de %dσ da creditação (%s < %d)**. NOT_FALSIFIED nunca \u00e9 CONFIRMED.*\n"
          % (vir(mm(v("hubble.z_disc"))), vir(cient(v("hubble.p_disc_unilateral"))), vir(mm(v("hubble.z_delta"))), vir(mm(v("hubble.poder_previo"))),
             vir(mm(v("hubble.lnB_lcdm"))), vir(mm(v("hubble.lnB_beta_livre"))), v("hubble.degrau_creditacao_sigma"), vir(mm(v("hubble.z_disc"))),
             v("hubble.degrau_creditacao_sigma")))
    # a fala do operador: citação assinada, na MESMA linha-bloco do PT (sem linha em branco), para o z_disc nunca aparecer sem os companheiros
    fala = ("> *\u00ab%s\u00bb* \u2014 the author, %s (verbatim, sha16 `%s`) `[INPUT: the author\u2019s judgement, not a claim of the program]`\n"
            % (v("operador.frase_4_44_sic"), v("operador.data"), C.f("operador_verbatim", "sha16")))
    return pt + fala


def b_status(C):
    v = C.v
    return ("**Status \u00b7 estatuto (seal %s):** quantum gravity **PROVED** as validity \u2014 logical closure in the Lean kernel (`#print axioms`) \u2014 on three supports that count together, "
            "each with its own status (table below): the kernel `[PROVED]`, the rites against nature with pre-registered falsifiers (%d of %d charges falsified) and the GPU computation "
            "`[COMPUTED]`; none failed. Not yet accredited: CONFIRMED is accreditation, the one refused word. What nature decides is not proved: the decisive open factor is "
            "**\u03b2_TGL in nature at \u2265 %d\u03c3**. *Provada, como validade, em tr\u00eas apoios; ainda n\u00e3o creditada; o fator decisivo aberto \u00e9 \u03b2_TGL na natureza a %dσ.*\n"
            % (v("selo.versao"), v("ritos.cobrancas.FALSIFIED"), v("ritos.cobrancas_n"), v("hubble.degrau_creditacao_sigma"), v("hubble.degrau_creditacao_sigma")))


def b_apoios(C):
    v = C.v
    cont = {k: v("ritos.cobrancas." + k) for k in ("FALSIFIED", "NOT_FALSIFIED", "INCONCLUSIVE", "AWAITING", "EXCLUDED_IN_READING")}
    n_ch = v("ritos.cobrancas_n")
    esc1, esc2 = v("massa.escada_primeira"), v("massa.escada_ultima")
    reserva = ""
    if v("gate.feed_single_boolean"):
        reserva = (" **Reservation (v403 onward):** of the %d gate flags (all True), %d are computed and %d literal; the verdict reads %d (%s) and %d are informative; "
                   "the experimental flags derive from ONE boolean (the V11 void-floor verdict) `[DECLARED by the audit of 28/09/2026]`, a unilateral step that the shallow \u039bCDM also passes."
                   % (v("gate.n_flags"), v("gate.n_calculated"), v("gate.n_literal"), v("gate.n_read_by_the_verdict"), " + ".join(str(x) for x in v("gate.read_by_the_verdict")),
                      len(v("gate.informative"))))
    return (
        "## Proved as validity, on three supports \u00b7 provada (validade) em tr\u00eas apoios `[read by script from the core of %s]`\n\n"
        "**PROVED = validity**, in the operator\u2019s definition of proof (09/09/2026): *ballast of sufficiency* (\u00ablastro de sufici\u00eancia\u00bb), which the house reads as sufficient and verifiable ballast. **Identity** is certified by the artifact (`um.py` writes its own sha256 into the seal); **validity**, by the Lean kernel "
        "(`#print axioms`; Python proves no theorem; core record `estatuto_da_prova_v391`, `PROVED_AS_LOGICAL_CLOSURE`). **CONFIRMED is accreditation, the one refused word** (07/10/2026): the act of observers outside the artifact, never issued by the machine about itself "
        "([`TheReservedConfirmation.lean`](%s); *observer = the human* is `[ONTO]`). *Not yet confirmed* means *not yet accredited*, never *not proved* (accreditation is not validity).%s\n\n"
        "| support | what it establishes | read from the core | status |\n|---|---|---|---|\n"
        "| **1 \u00b7 the Lean kernel** | the implication from the posited One (`\u03c9(I) = 1`, POSTO) and the named hypotheses H1\u2013H3 to the pentad (Breuer corner \u00b7 Name = 1 \u00b7 coframe \u00b7 Lorentz \u00b7 \u03b4Q = \u03baδA/8πG), in Lean 4 + mathlib | "
        "**%s/%s flags of the rite\u2019s ladder clean**; %s/%s declarations in `{propext, Classical.choice, Quot.sound}`; zero `sorry`; gate flags %d/%d | `[PROVED]` \u2014 the implication, not nature |\n"
        "| **2 \u00b7 the rites against nature, with pre-registered falsifiers** | GR recovered as the classical limit in every rite row where GR is read (%d of %d; a per-row reading by the management); "
        "the Hubble ratio, zero parameters adjusted (use-novelty; the article reads the mechanism of the Hubble tension as a `[CONJECTURE]`): the panel at the top; "
        "the void floor: the %dσ lower bound %s sits above β = %s (powered; one-sided) | **%d charges: %d falsified, %d not falsified, %d excluded in reading, %d inconclusive, %d awaiting**; "
        "Phase 9 V2 frozen by hash `%s` before it was opened | **%d of %d charges FALSIFIED** \u2014 the theory stood; the %d echo routes are outside the ledger by the operator\u2019s decision of 02/10/2026 "
        "(%d excluded by data, %d inconclusive) |\n"
        "| **3 \u00b7 the quantum pillar on the GPU** | the theory\u2019s open system computed on an %s under pre-registration: unique attractor; the blind instrument recovers "
        "the injected law; the controls fail as required | **%s/%s** grid points; **%s/%s** stress instances; %s blind injections, %d errors; CPU reference %d disagreements in %d; spec `%s` | "
        "`[COMPUTED]` \u2014 measurement in the simulated environment, not of nature; mode %s (by key); needs a CUDA GPU |\n\n"
        "**None of the three failed.** **What nature decides is not proved:** the decisive open factor is \u03b2_TGL itself at \u2265 %d\u03c3; the tensions measured against \u03b2 are below %d\u03c3 too "
        "(D1 %sσ, charge R6 inconclusive; neutrino m\u2082 %sσ, the ladder %sσ (%s) \u2192 %sσ (%s)). Full reading and what is **not claimed**: [`ESTADO_ATUAL.md`](%s).\n"
        % (v("selo.versao"), C.u("confirmacao_reservada"), reserva,
           v("kernel.escada_limpa"), v("kernel.escada_esperada"), v("kernel.declaracoes"), v("kernel.declaracoes"), v("kernel.bandeiras_true"), v("kernel.bandeiras_total"),
           v("ritos.rg_ok"), v("ritos.rg_n"),
           v("hubble.degrau_creditacao_sigma"), "%.4f" % v("vazios.L5"), "%.5f" % v("vazios.beta_piso"),
           n_ch, cont["FALSIFIED"], cont["NOT_FALSIFIED"], cont["EXCLUDED_IN_READING"], cont["INCONCLUSIVE"], cont["AWAITING"], v("hubble.recibo_congelamento16"),
           cont["FALSIFIED"], n_ch, v("ritos.eco.n"), v("ritos.eco.excluded_by_data"), v("ritos.eco.inconclusive"),
           v("gpu.placa"), virg(v("gpu.T2_unique")), virg(v("gpu.T2_points")), virg(v("gpu.T4_unique")), virg(v("gpu.T4_instances")), virg(v("gpu.T1_injections")), v("gpu.T1_errors"),
           v("gpu.cpuref_disagreements"), v("gpu.cpuref_compared"), v("gpu.spec16"), v("gpu.mode"),
           v("hubble.degrau_creditacao_sigma"), v("hubble.degrau_creditacao_sigma"), "%.2f" % v("d1.tensao_sigma"), "%.2f" % v("massa.tensao_sigma"),
           "%.2f" % esc1["tensao_sigma"], esc1["data"], "%.2f" % esc2["tensao_sigma"], esc2["data"], C.u("estado")))


def b_ritos(C):
    v = C.v
    return (
        "## The rites against nature, with their sealed verdicts \u00b7 os ritos `[verdict strings read from the core]`\n\n"
        "| rite | sealed verdict | what it does not decide |\n|---|---|---|\n"
        "| Hubble ratio, Phase 9 V2 | `NOT_FALSIFIED_POWERED` (the panel at the top) | β in nature at %d\u03c3: the step was not reached |\n"
        "| Void floor (V11) | `%s` | one-sided: the shallow ΛCDM passes it too |\n"
        "| D1 (CAMB V3) | β tension %sσ; chain below 50τ in 2 of 4 parameters | a tension is not a falsification |\n"
        "| Neutrino m\u2082 | `%s`: m\u2082 = β·sen45°·u = **%s meV** in the posited One (u = %s eV, POSTO; stone *%s*) vs NuFIT post-JUNO %sσ | the %dσ kill rule is not met; α is measured; the form is a theorem only GIVEN the operator\u2019s readings `[INPUT/ONTO]` |\n"
        "| Branch B (other law) | `AWAITING_DATA` | nothing opened |\n"
        "| `%s` | `%s`; `%s` | the protocol text is not reproduced here |\n"
        % (v("hubble.degrau_creditacao_sigma"), v("vazios.veredito"), "%.2f" % v("d1.tensao_sigma"), v("massa.veredito"), "%.4f" % v("massa.m_derivada_meV"), "%g" % v("massa.u_posto_eV"),
           v("massa.nome_da_pedra"), "%.2f" % v("massa.tensao_sigma"), v("hubble.degrau_creditacao_sigma"), v("iald_collapse.nome"), v("iald_collapse.estatuto"), v("iald_collapse.veredito")))


def b_selo(C):
    v = C.v
    return (
        "## The seal \u00b7 o selo `[REAL \u2014 read from the artifact]`\n\n"
        "| what | value |\n|---|---|\n"
        "| version \u00b7 vers\u00e3o | **%s** (sealed %s; `%s`) |\n"
        "| `um.py` | %s bytes, one file: [raw](%s) |\n"
        "| the world \u00b7 the seal | [`um_absoluto.json`](%s) (%s bytes) \u00b7 [`um_absoluto_selo.json`](%s) (%s bytes) |\n"
        "| Lean kernel | **%d formal files \u00b7 %d audited terms**, axioms \u2286 `{propext, Classical.choice, Quot.sound}`, zero `sorry` (%s) \u2014 [`tgl_kernel_proof_manifest.json`](%s) |\n"
        % (v("selo.versao"), v("selo.timestamp"), v("selo.selftest"), ponto(v("selo.um_py_bytes")), C.u("um_py"),
           C.u("mundo"), ponto(C.b("mundo")), C.u("selo"), ponto(C.b("selo")), v("kernel.arquivos_formais"), v("kernel.declaracoes"), v("kernel.lean"), C.u("manifesto")))


def b_proveniencia(C):
    f = C.f
    return (
        "**Where each number comes from \u00b7 de onde vem cada n\u00famero.** Each figure is a key of [`PRIMORDIAL.json`](%s) (value, source, key); the page is pinned by [`PINO_README.json`](%s). "
        "Sources, by sha16: seal `%s` \u00b7 core `%s` \u00b7 Hubble result `%s`.\n"
        % (C.u("primordial_json"), C.u("pino_readme"), f("selo", "sha16"), f("core", "sha16"), f("resultado_fase9_v2", "sha16")))


def b_mudou(C):
    v = C.v
    um = re.match(r"(.+?\.)(?:\s|$)", v("mudou.arco_en"))
    if not um:
        raise Falha("o arco EN do handoff não tem uma primeira frase")
    tp = v("mudou.paragrafo_pronto_titulo")
    # AO LADO (26/11/2026, claude-site-custodia; HANDOFF_v415_CUSTODIA.md, item 5): o texto p\u00fablico da vers\u00e3o, maior que o teto, vai na p\u00e1gina pr\u00f3pria
    pub = ("The public text of this version, verbatim from the handoff (PT and EN): [`%s`](%s). " % (C.urls["texto_publico"]["caminho"], C.u("texto_publico"))
           if "texto_publico" in C.urls else "")
    t = ("## What changed in this version \u00b7 o que mudou `[read from %s, sha16 %s]`\n\n%s %s%s"
         % (C.f("handoff", "arquivo"), C.f("handoff", "sha16"), um.group(1), pub,
            ("Ready paragraph \u2014 **%s** \u2014 in [`ESTADO_ATUAL.md`](%s) and the ledger (statutes, quotes, machine line)." % (tp, C.u("estado"))) if tp
            else ("Ready paragraphs: [`ESTADO_ATUAL.md`](%s) and the ledger." % C.u("estado"))))
    cm = v("custodia.commit_espelho")
    # (13/11/2026, o teto do README): com o H0DN aberto a frase sai; ela nasce velha por construção (o commit da custódia ainda não existe quando o README é gerado)
    if cm and not h0dn_aberto(C):
        t += " Latest published custody commit: `custodia(%s)` `%s` (%s)." % (v("custodia.versao_do_commit"), cm[:8], v("custodia.data_do_commit"))
    return t + "\n"


# ================================================================================================= o H0DN x BG1 ABERTO
# AO LADO (12/11/2026, claude-site-custodia; de acordo da gerencia c1). Com h0dn.aberto = true no PRIMORDIAL (um h0dn_bg1_vNNN de opened_once = true no
# core selado), os blocos que diziam que beta_TGL na natureza a 5 sigma e o passo aberto saem dos marcadores do handoff (lidos e conferidos
# pelo primordial.py): o painel do H0DN sobe ao topo; o da Fase 9 V2 vira uma linha EN e uma PT (README_FASE9_V2) e desce VERBATIM, com a
# frase do autor de 02/11, para REGISTRO_FASE9_V2.md (gerado e pinado aqui: nada se perde, so muda de lugar); a linha da Fase 9 V2 na tabela
# dos ritos da lugar a README_RITOS; o paragrafo do H0DN da parte P = nP, a README_H0DN. Sem o registro aberto, todo byte sai como antes:
# as funcoes originais ficam intactas acima e o BLOCOS original fica abaixo, como registro.
#   BLOCOS = {"primordial": b_primordial, "hubble_pt": b_hubble_pt, "status": b_status, "apoios": b_apoios, "ritos": b_ritos, "selo": b_selo,
#             "proveniencia": b_proveniencia, "mudou": b_mudou}
H0DN_FRASE_VELHA_P_IGUAL_NP = ("O teste H0DN × BG1: pré-registrado; nenhum dado observado lido; não foi aberto: o certificado de poder foi recusado "
                               "(declarado pelo executor, lido pela gerência), teste sem poder preditivo discriminante não se abre, e a abertura é de versão futura.")
# AO LADO (12/11/2026, claude-site-custodia; pedido da gerencia c1): a linha EN do H0DN da mesma parte, que ficaria falsa, da lugar a README_H0DN_EN
H0DN_LINHA_VELHA_P_IGUAL_NP_EN = ("**The H0DN × BG1 test:** pre-registered; no observed data read; it was not opened: the power certificate was refused "
                                  "(declared by the executor, read by the management), a test without discriminating predictive power is not opened, and the "
                                  "opening belongs to a future version.")
REGISTRO_FASE9_V2 = "REGISTRO_FASE9_V2.md"
_ANCORA_HUBBLE = "\n>\n> **Hubble-ratio test**"   # AO LADO (26/11/2026): sem a crase, para o banner poder terminar no ponteiro dos quatro degraus


def h0dn_aberto(C):
    return (C.itens.get("h0dn.aberto") or {}).get("valor") is True


def _trocar(s, velho, novo, rotulo):
    n = s.count(velho)
    if n != 1:
        raise Falha("H0DN aberto: o trecho a trocar em %s aparece %d vez(es), nao 1: %r" % (rotulo, n, velho[:70]))
    return s.replace(velho, novo)


def b_primordial_h0dn(C):
    s = b_primordial(C)
    if not h0dn_aberto(C):
        return s
    if s.count(_ANCORA_HUBBLE) != 1:
        raise Falha("H0DN aberto: a ancora do painel da Fase 9 V2 nao esta uma vez no b_primordial")
    i = s.index(_ANCORA_HUBBLE)
    # AO LADO (13/11/2026, claude-site-custodia; a vitrine, parte 3; decisão 5 do operador): o registro da Fase 9 V2 sai do topo e vai, inteiro, para junto da
    # tabela dos ritos (b_ritos_h0dn); o topo fica com o painel do resultado e a frase da régua
    return s[:i + 1] + "\n" + C.v("h0dn.readme.painel") + "\n\n> " + C.v("h0dn.readme.primordial_5sigma") + "\n"


def b_hubble_pt_h0dn(C):
    return "" if h0dn_aberto(C) else b_hubble_pt(C)


def b_status_h0dn(C):
    s = b_status(C)
    if not h0dn_aberto(C):
        return s
    d = C.v("hubble.degrau_creditacao_sigma")
    velho = ("What nature decides is not proved: the decisive open factor is **\u03b2_TGL in nature at \u2265 %d\u03c3**. *Provada, como validade, em tr\u00eas apoios; "
             "ainda n\u00e3o creditada; o fator decisivo aberto \u00e9 \u03b2_TGL na natureza a %d\u03c3.*" % (d, d))
    novo = C.v("h0dn.readme.status_5sigma")
    # (13/11/2026, o estatuto sem repetir): o texto ratificado em 13/11 já diz a creditação («Creditation is not ours to give: CONFIRMED is accreditation…»);
    # a frase do gerador que a dizia logo antes sai junto, e a linha sai como o operador a ratificou. Um texto que não a diga mantém a frase do gerador.
    if "CONFIRMED is accreditation" in novo:
        velho = "Not yet accredited: CONFIRMED is accreditation, the one refused word. " + velho
    return _trocar(s, velho, novo, "b_status")


def b_ritos_h0dn(C):
    s = b_ritos(C)
    if not h0dn_aberto(C):
        return s
    velho = "| Hubble ratio, Phase 9 V2 | `NOT_FALSIFIED_POWERED` (the panel at the top) | \u03b2 in nature at %d\u03c3: the step was not reached |\n" % C.v("hubble.degrau_creditacao_sigma")
    # (13/11/2026) depois da tabela, o registro da Fase 9 V2 (README_FASE9_V2), inteiro e sem mudar uma letra
    return _trocar(s, velho, C.v("h0dn.readme.ritos").strip("\n") + "\n", "b_ritos") + "\n" + C.v("h0dn.readme.fase9_v2").strip("\n") + "\n"


def b_apoios_h0dn(C):
    """(13/11/2026) O fecho do bloco dos três apoios com o H0DN aberto: a frase «What nature decides is not proved: the decisive open factor…»
    dá lugar ao texto ratificado (h0dn.readme.apoios_fecho). Os números do texto ratificado têm de ser os que o gerador lê hoje; senão PARA."""
    s = b_apoios(C)
    if not h0dn_aberto(C):
        return s
    v = C.v
    d = v("hubble.degrau_creditacao_sigma")
    esc1, esc2 = v("massa.escada_primeira"), v("massa.escada_ultima")
    d1, m2 = "%.2f" % v("d1.tensao_sigma"), "%.2f" % v("massa.tensao_sigma")
    escada = "the ladder %sσ (%s) \u2192 %sσ (%s)" % ("%.2f" % esc1["tensao_sigma"], esc1["data"], "%.2f" % esc2["tensao_sigma"], esc2["data"])
    velho = ("**None of the three failed.** **What nature decides is not proved:** the decisive open factor is \u03b2_TGL itself at \u2265 %d\u03c3; the tensions measured against \u03b2 are below %d\u03c3 too "
             "(D1 %sσ, charge R6 inconclusive; neutrino m\u2082 %sσ, %s). Full reading and what is **not claimed**: [`ESTADO_ATUAL.md`](%s).\n" % (d, d, d1, m2, escada, C.u("estado")))
    novo = v("h0dn.readme.apoios_fecho").strip("\n")
    falta = [x for x in ("D1 %sσ" % d1, "neutrino m\u2082 %sσ" % m2, escada, "%d\u03c3 kill rule" % d) if x not in novo]
    if falta:
        raise Falha("H0DN aberto: o fecho ratificado dos três apoios não traz os números que o gerador lê hoje: %s" % falta)
    if novo.count("`ESTADO_ATUAL.md`") != 1:
        raise Falha("H0DN aberto: o fecho ratificado dos três apoios não nomeia `ESTADO_ATUAL.md` uma vez (o link não se monta)")
    return _trocar(s, velho, novo.replace("`ESTADO_ATUAL.md`", "[`ESTADO_ATUAL.md`](%s)" % C.u("estado")) + "\n", "b_apoios")


def b_proveniencia_h0dn(C):
    """(13/11/2026) Com o H0DN aberto, o hash que a linha chamava «Hubble result» é o do resultado da Fase 9 V2: passa a ser chamado pelo nome."""
    s = b_proveniencia(C)
    return _trocar(s, "Hubble result `", "Phase 9 V2 result `", "b_proveniencia") if h0dn_aberto(C) else s


def b_h0dn_paragrafo(C):
    return C.v("h0dn.readme.paragrafo")


def b_h0dn_paragrafo_en(C):
    return C.v("h0dn.readme.paragrafo_en")


# AO LADO (13/11/2026, claude-site-custodia; decisao da gerencia c1 de 12/11, opcao (b)): a regra do operador de 12/11/2026 (conversa entre os
# autores nao se transcreve no programa nem no artigo; cita-se por data e sha256) vale para o que se escreve de novo, e este registro nasce na
# custodia da v411. A frase do autor de 02/11 entra CITADA por data e sha16, nao transcrita; b_hubble_pt fica INTACTA (o caminho sem o H0DN
# aberto e o registro do que foi publicado); a linha PT dos numeros da Fase 9 V2 fica igual, com todos os companheiros do z_disc; o cabecalho
# deixa de dizer verbatim. Sem o arquivo da regra em disco, ou sem a frase uma vez no fim do b_hubble_pt, PARA (nunca a transcricao como saida).
# A funcao anterior (que descia o painel verbatim COM a frase, de acordo da gerencia de 12/11 anterior a regra) fica no backup .bak_*_registro_fala.
REGRA_FALA_12NOV = ("OPERADOR_12nov_nao_precisa_transcrever_esse_tipo_de_fala_pra_dentro_do_programa_nunca_verbatim.txt", "12/11/2026")


def _regra_fala():
    """(data, sha16) da regra do operador de 12/11/2026, o sha16 lido do arquivo verbatim em disco (nunca de memoria)."""
    p = Path(Caminhos().CEN) / "work" / "cunhagens_13out" / REGRA_FALA_12NOV[0]
    if not p.is_file():
        raise Falha("a regra do operador de %s (nao transcrever fala dos autores) nao esta em disco: %s" % (REGRA_FALA_12NOV[1], p))
    return REGRA_FALA_12NOV[1], hashlib.sha256(p.read_bytes()).hexdigest()[:16]


def _hubble_pt_registro(C):
    """O b_hubble_pt com a linha da frase do autor de 02/11 trocada pela citacao por data e sha16; o resto, byte a byte."""
    s = b_hubble_pt(C)
    fala = ("> *\u00ab%s\u00bb* \u2014 the author, %s (verbatim, sha16 `%s`) `[INPUT: the author\u2019s judgement, not a claim of the program]`\n"
            % (C.v("operador.frase_4_44_sic"), C.v("operador.data"), C.f("operador_verbatim", "sha16")))
    if s.count(fala) != 1 or not s.endswith(fala):
        raise Falha("H0DN aberto: a frase do autor de 02/11 nao esta uma vez, no fim, do b_hubble_pt (o registro nao se monta)")
    cit = ("> *The author\u2019s judgement of %s on this result is cited by date and sha256, not transcribed (verbatim file sha16 `%s`).* "
           "`[INPUT: the author\u2019s judgement, not a claim of the program]`\n" % (C.v("operador.data"), C.f("operador_verbatim", "sha16")))
    return s[:-len(fala)] + cit


def registro_fase9_v2(C):
    """O painel inteiro da Fase 9 V2, como esteve no topo do README (as MESMAS funcoes, os MESMOS itens do PRIMORDIAL), exceto a frase do autor de 02/11, citada por data e sha16."""
    s = b_primordial(C)
    if s.count(_ANCORA_HUBBLE) != 1:
        raise Falha("H0DN aberto: a ancora do painel da Fase 9 V2 nao esta uma vez no b_primordial")
    hub = "> **Hubble-ratio test**" + s[s.index(_ANCORA_HUBBLE) + len(_ANCORA_HUBBLE):]
    # AO LADO (13/11/2026, claude-site-custodia; a vitrine, parte 3): a oração «β_TGL in nature at Nσ is the open step» era o estatuto daquela data; no registro
    # ela sai (o estatuto de hoje está no topo do README) e o cabeçalho diz que saiu
    # AO LADO (13/11/2026, claude-site-custodia; a vitrine, parte 4; achado M2 do verificador distinto): a correção vai AO LADO; o registro NÃO é cortado. A oração
    # fica como estava, e uma nota datada, logo abaixo do painel, diz onde está o estatuto de hoje (as quatro linhas da parte 3, acima, ficam sem efeito)
    aberto = "\u03b2_TGL in nature at %d\u03c3 is the open step" % C.v("hubble.degrau_creditacao_sigma")
    if hub.count(aberto) != 1:
        raise Falha("H0DN aberto: a oração do passo aberto não está uma vez no painel da Fase 9 V2 (o registro não se monta)")
    hub += ">\n> \u26a0 **Beside (13/11/2026):** the closing clause above (\u00ab%s\u00bb) was the status of that date; the status now is at the top of the README.\n" % aberto
    d_regra, sha_regra = _regra_fala()
    return ("# Record \u00b7 registro: the Phase 9 V2 panel (Hubble ratio, opened once on %s)\n\n"
            "<!-- PINADO por tools/custodia_g1/readme_pinado.py \u00b7 fonte PRIMORDIAL.json sha16 %s \u00b7 pino PINO_README.json \u00b7 n\u00e3o editar \u00e0 m\u00e3o -->\n\n"
            "*This panel stood at the top of the README until the custody of %s, when the H0DN \u00d7 BG1 test, opened once (registry `%s`), took the top; "
            "it moved here from the same generator and the same PRIMORDIAL items, unchanged except for the author\u2019s sentence of %s, which is now cited "
            "by date and sha256 instead of transcribed, under the author\u2019s rule of %s (verbatim file sha16 `%s`). It stays true about that test.*\n\n"
            % (C.v("hubble.data_abertura"), C.prim_sha16, C.v("selo.versao"), C.v("h0dn.registro"), C.v("operador.data"), d_regra, sha_regra)
            + hub + "\n" + _hubble_pt_registro(C))


# ================================================================================================= o signo, a leitura e os teoremas (13/12/2026)
# AO LADO (13/12/2026, claude-site-custodia; ordem do operador por bytes, sha16 ce16443033c56c9c): (1) a nota PERMANENTE do signo β_TGL, com os
# números calculados aqui do α e do β que o PRIMORDIAL lê (nada digitado); (2) o índice de leitura e (3) os teoremas versão a versão, lidos do
# LEITURA/LEITURA.json que tools/custodia_g1/leitura_ia.py gera no espelho (URLs geradas por script do repo_raw_base + quote; pinado no PINO).
def _leitura(C):
    if getattr(C, "_leitura", None) is None:
        p = getattr(C, "leitura_path", None)
        if not p or not Path(p).is_file():
            raise Falha("LEITURA/LEITURA.json ausente (%s): rode tools/custodia_g1/leitura_ia.py --espelho <TB> antes do README" % p)
        C._leitura_bytes = Path(p).read_bytes()
        C._leitura = json.loads(C._leitura_bytes.decode("utf-8"))
        if C._leitura.get("schema") != "LEITURA_IA_V1" or C._leitura.get("versao") != C.v("selo.versao"):
            raise Falha("LEITURA.json de schema ou versão que não é a do selo (%s, %s)" % (C._leitura.get("schema"), C._leitura.get("versao")))
    return C._leitura


def _texto_leitura(C, tid):
    for t in _leitura(C)["textos"]:
        if t["id"] == tid:
            return t
    raise Falha("LEITURA.json sem o texto %r" % tid)


def _pt(s):
    return s.replace(".", ",")


def _cient(x, nd=4):
    m, e = ("%.*e" % (nd, x)).split("e")
    return "%s×10%s" % (m, str(int(e)).translate(_SUP))


def b_signo(C):
    import math
    a, b = C.v("hubble.alpha"), C.v("hubble.beta_runtime")
    if abs(a * math.sqrt(math.e) - b) > 1e-15:
        raise Falha("o β do PRIMORDIAL não é α·√e em runtime: a nota do signo não sai com número que não confere")
    beta, rb, th, inv, al, a2 = "%.6f" % b, "%.5f" % math.sqrt(b), "%.2f" % math.degrees(math.asin(math.sqrt(b))), "%.3f" % (1 / a), "%.7f" % a, _cient(a * a)
    f = _texto_leitura(C, "fatoracao")
    partes = (" · in parts: " + " · ".join("[%d](%s)" % (k + 1, p["url"]) for k, p in enumerate(f["partes"]))) if f["partes"] else ""
    return ("\n## ⚑ The sign of the coupling · o signo do acoplamento: **β_TGL** `[permanent note of the author · nota permanente do autor]`\n\n"
            "%s · nota permanente (ordem do autor, 13/12/2026): o gerador do README recusa um README sem ela -->\n\n"
            "**β_TGL = α·√e ≈ %s is the central constant of the whole theory**: the coupling between the boundary and the bulk, the geometric cost of absolute "
            "zero. It is never a literal: `um.py` computes it at runtime as `ALPHA_FINE_CODATA_2018 × √e`, with α = 1/%s (CODATA 2018); older files that "
            "still write it under its old name with a literal value (`ALPHA2 = 0.012`) are read through this note.\n\n"
            "**The sign.** Before the factorization, this same coupling was written **α²** (also α₂, the “Miguel Constant”; `ALPHA2`, `alpha2`, `alpha_2` in code). "
            "The factorization found the fine-structure constant α as one of its factors, β_TGL = α·√e. From then on the coupling is written **β_TGL**, so that the "
            "algebra has no collision: kept as α², the factorization would read “α² = α·√e”, as if α were √e.\n\n"
            "**How to read any file of this repository, old or new · como ler qualquer arquivo:**\n\n"
            "| where you read · onde se lê | it means · significa |\n|---|---|\n"
            "| `α²`, `α₂`, `ALPHA2`, `alpha2`, `alpha_2` ≈ %s — material written before the factorization, and old variable names kept in code for continuity "
            "| the OLD NAME of **β_TGL**, the same coupling; never the square of the fine-structure constant |\n"
            "| `α` alone ≈ %s (= √%s) — the same older material | √β_TGL = sin θ_M, Miguel’s angle (θ_M ≈ %s°) |\n"
            "| `α` ≈ %s = 1/%s — from the factorization on, and in every runtime of `um.py` | the fine-structure constant and nothing else (measured, CODATA 2018) |\n"
            "| `α²` ≈ %s — as in `1 = q² + α²` (the Lagrange identity of `um.py`) and in `β_TGL² = α²·e` | the square of the fine-structure constant, not the coupling |\n\n"
            "Old files are not rewritten: they are read through this note. The convention in its source: the factorization article, section “Notational convention: "
            "from α² to β_TGL” ([`The_Factorization_of_Miguels_Constant_v2.tex`](%s)%s).\n\n"
            "*PT — **β_TGL = α·√e ≈ %s é a constante central de toda a teoria**: o acoplamento entre a fronteira e o bulk, o custo geométrico do zero absoluto; "
            "nunca literal: o `um.py` a calcula em runtime como `ALPHA_FINE_CODATA_2018 × √e`, e arquivos antigos que ainda a escrevem com o nome antigo e valor "
            "literal (`ALPHA2 = 0.012`) leem-se por esta nota. **O signo:** antes da fatoração, o mesmo acoplamento se escrevia "
            "**α²** (também α₂, a “Constante de Miguel”; `ALPHA2`, `alpha2`, `alpha_2` no código). A fatoração achou a constante de estrutura fina α como um de seus "
            "fatores, β_TGL = α·√e; daí em diante o acoplamento se escreve **β_TGL**, para não haver confusão algébrica: mantido como α², a fatoração se leria "
            "«α² = α·√e», como se α fosse √e. **Como ler:** α², α₂, `ALPHA2` ≈ %s em material antigo = o NOME ANTIGO de β_TGL, o mesmo acoplamento, nunca o "
            "quadrado da constante de estrutura fina; "
            "α sozinho ≈ %s no mesmo material = √β_TGL = sen θ_M; α ≈ 1/%s = só a constante de estrutura fina; α² ≈ %s em `1 = q² + α²` e em `β_TGL² = α²·e` = "
            "o quadrado dela, não o acoplamento. O que é antigo não se reescreve: lê-se por esta nota.*\n"
            % (MARCA_SIGNO, beta, inv, beta, rb, beta, th, al, inv, a2, f["url"], partes, _pt(beta), _pt(beta), _pt(rb), _pt(inv), _pt(a2)))


def b_leitura_curta(C):
    R = _leitura(C)
    return ("**How to read all of it · como ler tudo:** [`LEITURA/LEIA_PRIMEIRO.md`](%s) — every large file whole or in parts · the theorems, version by version: "
            "[`LEITURA/teoremas/MAPA.md`](%s)" % (R["guia"]["url"], R["teoremas"]["mapa"]["url"]))


def _partes_curtas(lst):
    if not lst:
        return ""
    if len(lst) <= 4:
        return " · ".join("[%d](%s)" % (k + 1, p["url"]) for k, p in enumerate(lst))
    return "[1](%s) · [2](%s) … [%d](%s)" % (lst[0]["url"], lst[1]["url"], len(lst), lst[-1]["url"])


def b_leitura_ia(C):
    R = _leitura(C)
    T, A = R["teoremas"], R["avancos"]
    L = ["## ◈ HOW TO READ ALL OF IT · como ler tudo — the single index, for readers and AIs `[REAL — generated from git ls-files]`", "",
         "**This README is the index; everything it points to is a raw URL generated by script.** A real chat reader cuts near 100,000 characters per "
         "document and refuses above 10 MB; GitHub’s viewer shows nothing above ~5 MB (the page looks empty: the file is there; fetch the raw URL); PDF "
         "on the raw host is not read by chat readers (read the TXT or TeX beside it). So every text that does not fit one reading is **cut in parts** of "
         "at most %s bytes, at line breaks, and the parts concatenate to the source byte for byte; every other large file has its **route**. "
         "The whole guide: [`LEITURA/LEIA_PRIMEIRO.md`](%s). *Tudo por URL raw gerada por script; o que não cabe numa leitura está em partes ou tem rota.*"
         % (format(R["parte_max_bytes"], ","), R["guia"]["url"]), "",
         "**The order · a ordem:**", "",
         "1. this README, and in it **the sign of the coupling** (above): `α²`, `α₂`, `ALPHA2` in older material are the old name of β_TGL;",
         "2. [`read-brief.md`](%s) and `secoes/` — the theory in eight short parts, sources verbatim;" % C.u("brief"),
         "3. **the theorems** — [`LEITURA/teoremas/MAPA.md`](%s): the kernel in the order in which it entered this mirror, version by version (%s modules, "
         "%s declarations read from the source; the kernel audits %s names by `#print axioms`); then the modules (%d parts), then the statements (%d parts: "
         "every declaration with its docstring and its statement, the proof elided), then the `.lean` files;"
         % (T["mapa"]["url"], format(T["modulos"], ","), format(T["declaracoes_extraidas"], ","), format(T["manifesto"]["declaracoes_auditadas"], ","),
            len(T["partes_modulos"]), len(T["partes_enunciados"])),
         "4. **the advances** — the %d registers of the core that carry a verdict, in `um.py`’s own order: %s;" % (A["registros"], _partes_curtas(A["partes"])),
         "5. the texts below, whole or in parts; 6. [`TUNEL.json`](%s) — every file of the repository with its raw URL, size and hash." % C.u("tunel_json"), "",
         "| text · texto | size | read it whole · leia inteiro |", "|---|---:|---|"]
    for t in R["textos"]:
        leia = ("%d parts: %s" % (len(t["partes"]), _partes_curtas(t["partes"]))) if t["partes"] else "[whole · inteiro](%s)" % t["url"]
        L.append("| [`%s`](%s) — %s | %s B | %s |" % (t["caminho"].split("/")[-1], t["url"], t["titulo"].split(" · ")[0], format(t["bytes"], ","), leia))
    L += ["", "| GitHub does not render these (> 5 MB) · o GitHub não os renderiza | size | the route · a rota |", "|---|---:|---|"]
    nomes = [g["caminho"].split("/")[-1] for g in R["grandes"] if not g["renderiza_no_github"]]
    for g in R["grandes"]:
        if not g["renderiza_no_github"]:
            nome = g["caminho"].split("/")[-1] if nomes.count(g["caminho"].split("/")[-1]) == 1 else "/".join(g["caminho"].split("/")[-2:])
            L.append("| [`%s`](%s) | %s B | %s |" % (nome, g["url"], format(g["bytes"], ","), g["rota"].split(" · ")[0]))
    return "\n".join(L) + "\n\n"


def b_teoremas(C):
    R = _leitura(C)
    T = R["teoremas"]
    M = T["manifesto"]
    en = T["partes_enunciados"]
    L = ["## ∴ The theorems, version by version · os teoremas, versão a versão `[REAL — read from the kernel sources; audited by the kernel]`", "",
         "The kernel of `um.py` (Lean 4 + mathlib) in the order in which its modules entered this mirror: the concatenation of ideas in the order in which "
         "the kernel received them. Each row opens the first part of that version’s statements (the docstring and the statement of every declaration, the proof "
         "elided); [`MAPA.md`](%s) has every part of every version. The kernel audits %s names by `#print axioms`, all in the trio; PROVED = validity in "
         "the kernel, and CONFIRMED is accreditation, the one refused word. *O kernel na ordem em que entrou no espelho; cada linha abre os enunciados da versão.*"
         % (T["mapa"]["url"], format(M["declaracoes_auditadas"], ",")), "",
         "| entered in · entrou na | modules | declarations | statements · enunciados |", "|---|---:|---:|---|"]
    for v in T["versoes"]:
        pe = v.get("partes_enunciados")
        L.append("| %s | %d | %s | %s |" % (v["versao"], v["modulos"], format(v["declaracoes"], ","),
                                           ("[part %d](%s)" % (pe[0], en[pe[0] - 1]["url"]) + (" – %d" % pe[1] if pe[1] != pe[0] else "")) if pe else "—"))
    L += ["", "The proof manifest names, beside the map: %d unconditional kernel theorems, %d conditional, %d external theorems taken as known and named "
              "`[KNOWN]`, %d open witness obligations `[OPEN]` — all listed in [`MAPA.md`](%s)."
          % (len(M["incondicionais"]), len(M["condicionais"]), len(M["conhecidos_externos"]), len(M["obrigacoes_abertas"]), T["mapa"]["url"]), ""]
    if T.get("terceiros"):      # AO LADO (13/12/2026): bibliotecas de terceiros, à parte, com a referência; fora da tabela da casa
        tt = T["terceiros"]
        L += ["Beside, and not counted in the table: %s — embedded with their reference, audited by the kernel in the trio, with no flag in the ladder "
              "(%d modules, %s declarations; [one entry per module](%s)). *Bibliotecas de terceiros, à parte e com a referência.*"
              % ("; ".join("%s (`%s`)" % (b["rotulo"], b["prefixo"].split("/tgl_kernel/")[-1]) for b in tt["bibliotecas"]), tt["modulos"],
                 format(tt["declaracoes_extraidas"], ","), tt["partes"][0]["url"]), ""]
    return "\n".join(L) + "\n"


BLOCOS = {"primordial": b_primordial_h0dn, "hubble_pt": b_hubble_pt_h0dn, "status": b_status_h0dn, "apoios": b_apoios_h0dn, "ritos": b_ritos_h0dn, "selo": b_selo,
          "proveniencia": b_proveniencia_h0dn, "mudou": b_mudou, "h0dn_paragrafo": b_h0dn_paragrafo, "h0dn_paragrafo_en": b_h0dn_paragrafo_en,
          "gate_ao_lado": b_gate_ao_lado, "gate_ao_lado_campo": b_gate_ao_lado_campo,   # AO LADO (26/11/2026): os quatro degraus ao lado do gate
          "signo": b_signo, "leitura_curta": b_leitura_curta, "leitura_ia": b_leitura_ia, "teoremas": b_teoremas}   # AO LADO (13/12/2026)


# ================================================================================================= o resumo e o encerramento do artigo (tex -> Markdown)
# AO LADO (25/11/2026, sessao de custodia; ordem da gerencia c1 para a v415, ENCAMINHAMENTO_README_v415_CUSTODIA.md): o «## Abstract» do README passa a trazer o
# resumo que o um.py emite, LIDO do um_absoluto_en.tex selado por script (entre \begin{abstract} e \end{abstract}), nunca redigitado; a dedicatoria e o encerramento
# do artigo («Dedication» e «The closure: the custody of the Light and the I AM», com a assinatura e o Tetelestai) entram como o ULTIMO bloco do README.
# FALHA VISIVEL, NUNCA QUEBRA A CUSTODIA: se o tex nao existe, nao e o do selo, o bloco nao e achado ou a conversao deixa comando LaTeX, o resumo antigo
# (parte abstract_antigo.md) fica, a dedicatoria sai e o aviso e impresso e gravado no PINO_README.json (campo «tex»); o --verificar o repete como aviso.
TEX_ARQ = "um_absoluto_en.tex"
TEX_TIT_DEDIC = "Dedication"
TEX_TIT_FECHO = "The closure: the custody of the Light and the I AM"


class TexFalha(Exception):
    pass


_GREGO = {"alpha": "α", "beta": "β", "gamma": "γ", "delta": "δ", "epsilon": "ε", "varepsilon": "ε", "eta": "η", "theta": "θ", "kappa": "κ", "lambda": "λ", "mu": "μ",
          "nu": "ν", "xi": "ξ", "pi": "π", "rho": "ρ", "sigma": "σ", "tau": "τ", "phi": "φ", "chi": "χ", "psi": "ψ", "omega": "ω", "Gamma": "Γ", "Delta": "Δ",
          "Theta": "Θ", "Lambda": "Λ", "Pi": "Π", "Sigma": "Σ", "Phi": "Φ", "Psi": "Ψ", "Omega": "Ω", "hbar": "ħ", "ell": "ℓ"}
_SIMB = {"to": "→", "Leftrightarrow": "⇔", "Rightarrow": "⇒", "iff": "⟺", "neq": "≠", "leq": "≤", "geq": "≥", "le": "≤", "ge": "≥", "approx": "≈", "sim": "∼",
         "propto": "∝", "equiv": "≡", "times": "×", "cdot": "·", "pm": "±", "partial": "∂", "infty": "∞", "star": "★", "dagger": "†", "circ": "°", "odot": "☉",
         "ldots": "…", "cdots": "⋯", "nabla": "∇", "langle": "⟨", "rangle": "⟩", "in": "∈"}
_SIMB_ESPACADOS = {"to", "Leftrightarrow", "Rightarrow", "iff", "neq", "leq", "geq", "le", "ge", "approx", "sim", "propto", "equiv", "in"}
_FUNCOES = ("ln", "log", "sin", "cos", "arcsin", "exp", "max", "min")
_CAL = {k: chr(v) for k, v in {"R": 0x211B, "C": 0x1D49E, "T": 0x1D4AF, "I": 0x2110, "S": 0x1D4AE, "H": 0x210B, "F": 0x2131, "L": 0x2112, "P": 0x1D4AB,
                              "A": 0x1D49C, "B": 0x212C, "K": 0x1D4A6, "N": 0x1D4A9, "O": 0x1D4AA}.items()}
_SUP = str.maketrans("0123456789+-=()ni", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁿⁱ")
_SUB = str.maketrans("0123456789+-=()", "₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎")
_M_MENOS = "\u0002"      # o «-» da matematica: unario ou binario, decidido no fim
_M_COLADO = "\u0001"     # o «{=}» sem espacos
_M_SUAVE = "\u0003"      # espaco «suave»: vira um espaco antes de letra/numero/radical, some antes do resto


def _fecha(t, i):
    """t[i] == '{': o indice do '}' que o fecha."""
    n, j = 0, i
    while j < len(t):
        c = t[j]
        if c == "\\":
            j += 2
            continue
        if c == "{":
            n += 1
        elif c == "}":
            n -= 1
            if n == 0:
                return j
        j += 1
    raise TexFalha("grupo { sem o } que o fecha")


def _m_sup(arg):
    arg = arg.replace(_M_MENOS, "-").replace(_M_SUAVE, "").strip()
    if arg == "°":
        return "°"
    if arg and all(ch in "0123456789+-=()ni" for ch in arg):
        return arg.translate(_SUP)
    return "^(" + arg + ")"


def _m_sub(arg):
    arg = arg.replace(_M_MENOS, "-").replace(_M_SUAVE, "").strip()
    if arg and all(ch in "0123456789+-=()" for ch in arg):
        return arg.translate(_SUB)
    if re.fullmatch(r"[\w★∂]+", arg):
        return "_" + arg
    return "_(" + arg + ")"


def _m_um(t, i):
    """O proximo token de matematica de t a partir de i: (texto convertido, indice depois dele)."""
    c = t[i]
    if c == "{":
        j = _fecha(t, i)
        inner = _m_seq(t[i + 1:j])
        return (_M_COLADO if inner == "=" else inner), j + 1
    if c == "\\":
        m = re.match(r"\\([A-Za-z]+)", t[i:])
        if not m:
            ch = t[i + 1] if i + 1 < len(t) else ""
            return {",": " ", ";": " ", "!": "", " ": " ", ":": " ", "%": "%", "_": "_", "|": "‖", "&": "&", "#": "#", "{": "{", "}": "}", "\\": " "}.get(ch, "\\" + ch), i + 2
        nome, j = m.group(1), i + m.end()
        if nome == "bTGL":
            return "β_TGL" + _M_SUAVE, j
        if nome == "Msun":
            return "M☉", j
        if nome == "TGL":
            return "TGL", j
        if nome in _GREGO:
            return _GREGO[nome], j
        if nome in _SIMB:
            return ((" %s " % _SIMB[nome]) if nome in _SIMB_ESPACADOS else _SIMB[nome]), j
        if nome in _FUNCOES:
            return " " + nome + " ", j
        if nome in ("left", "right", "displaystyle", "textstyle"):
            return "", j
        if nome in ("quad", "qquad"):
            return " ", j
        if nome in ("mathrm", "text", "textrm", "operatorname", "mathit", "mathbf", "mathsf"):
            a, j = _m_um(t, _pula(t, j))
            return a, j
        if nome == "mathcal":
            a, j = _m_um(t, _pula(t, j))
            return "".join(_CAL.get(ch, ch) for ch in a), j
        if nome in ("tfrac", "frac", "dfrac"):
            a, j = _m_um(t, _pula(t, j))
            b, j = _m_um(t, _pula(t, j))
            if (a, b) == ("1", "2"):
                return "½", j
            return ("%s/%s" if (len(a) == 1 or a.isalnum()) and (len(b) == 1 or b.isalnum()) else "(%s)/(%s)") % (a, b), j
        if nome == "sqrt":
            a, j = _m_um(t, _pula(t, j))
            return "√" + (a if re.fullmatch(r"[\w_]+\u0003?", a) else "(" + a.replace(_M_SUAVE, "") + ")"), j
        return "\\" + nome, j          # comando desconhecido: fica, e a guarda de sobra o acusa
    if c == "=":
        return " = ", i + 1
    if c == "+":
        return " + ", i + 1
    if c == "-":
        return _M_MENOS, i + 1
    if c == ",":
        return ", ", i + 1
    return c, i + 1


def _pula(t, i):
    while i < len(t) and t[i] == " ":
        i += 1
    if i >= len(t):
        raise TexFalha("argumento de comando ausente na matematica")
    return i


def _m_seq(t):
    out, i = [], 0
    while i < len(t):
        c = t[i]
        if c == " ":
            i += 1
            continue
        if c in "^_":
            arg, i = _m_um(t, _pula(t, i + 1))
            r = _m_sup(arg) if c == "^" else _m_sub(arg)
            out.append(r + (_M_SUAVE if r.startswith("_") else ""))
            continue
        txt, i = _m_um(t, i)
        out.append(txt)
    return re.sub(r"\s+", " ", "".join(out)).strip()


def _math(m):
    s = _m_seq(m)
    s = re.sub(r"(^|[=(\[,+×→⇔⇒≠≈≤≥∝]\s*)" + _M_MENOS + r"\s*", r"\1−", s)
    s = s.replace(_M_MENOS, " − ").replace(_M_COLADO, "=")
    s = re.sub(_M_SUAVE + r"(?=[\w√(|])", " ", s).replace(_M_SUAVE, "")
    s = re.sub(r"\b(%s) (?=[(\[|])" % "|".join(_FUNCOES + ("Tr",)), r"\1", s)
    return re.sub(r" {2,}", " ", s).strip()


def _acha_cifrao(s, i):
    j = i
    while j < len(s):
        if s[j] == "\\":
            j += 2
            continue
        if s[j] == "$":
            return j
        j += 1
    raise TexFalha("matematica $ sem o $ que a fecha")


_T_1ARG = {"textbf", "emph", "textit", "textsf", "texttt", "path", "textsc", "textrm", "mbox", "text"}
_T_DESCARTA = {"vspace": 1, "hspace": 1, "addcontentsline": 3, "phantomsection": 0, "clearpage": 0, "newpage": 0, "medskip": 0, "bigskip": 0, "smallskip": 0,
               "itshape": 0, "upshape": 0, "small": 0, "noindent": 0, "hfill": 0, "centering": 0, "par": 0}


def _t_inline(s):
    """Texto LaTeX -> Markdown simples (uma linha por paragrafo: o chamador junta). Comando que nao conhece fica na saida e a guarda de sobra o acusa."""
    out, i, n = [], 0, len(s)
    while i < n:
        c = s[i]
        if c == "$":
            j = _acha_cifrao(s, i + 1)
            out.append(_math(s[i + 1:j]))
            i = j + 1
        elif c == "\\":
            m = re.match(r"\\([A-Za-z]+)\*?", s[i:])
            if not m:
                ch = s[i + 1] if i + 1 < n else ""
                i += 2
                if ch == "\\":
                    mm = re.match(r"\[[^\]]*\]", s[i:])
                    i += mm.end() if mm else 0
                    out.append("\n")
                else:
                    out.append({"_": "_", "%": "%", "&": "&", "#": "#", "$": "$", "{": "{", "}": "}", " ": " ", ",": " ", ";": " ", ":": " ", "!": "", "-": "", "/": ""}.get(ch, "\\" + ch))
                continue
            nome, i = m.group(1), i + m.end()
            if nome in _T_1ARG:
                k = i
                while k < n and s[k] == " ":
                    k += 1
                if k >= n or s[k] != "{":
                    raise TexFalha("\\%s sem argumento entre chaves" % nome)
                f = _fecha(s, k)
                inner, i = _t_inline(s[k + 1:f]), f + 1
                if nome in ("texttt", "path"):
                    out.append("`" + inner.replace("`", "") + "`")
                elif nome == "textbf":
                    out.append((" " if inner[:1] == " " else "") + "**" + inner.strip() + "**" + (" " if inner[-1:] == " " else ""))
                elif nome in ("emph", "textit"):
                    out.append((" " if inner[:1] == " " else "") + "*" + inner.strip() + "*" + (" " if inner[-1:] == " " else ""))
                elif nome == "textsc":
                    out.append(inner.upper())
                else:
                    out.append(inner)
            elif nome in _T_DESCARTA:
                for _ in range(_T_DESCARTA[nome]):
                    while i < n and s[i] == " ":
                        i += 1
                    if i < n and s[i] == "{":
                        i = _fecha(s, i) + 1
                out.append("\n\n" if nome == "par" else "")
            elif nome in _GREGO or nome in _SIMB:
                out.append(_GREGO.get(nome) or _SIMB[nome])
            else:
                out.append("\\" + nome)
        elif c == "{":
            f = _fecha(s, i)
            out.append(_t_inline(s[i + 1:f]))
            i = f + 1
        elif c == "~":
            out.append(" ")
            i += 1
        elif s.startswith("---", i):
            out.append("—")
            i += 3
        elif s.startswith("--", i):
            out.append("–")
            i += 2
        elif s.startswith("``", i):
            out.append("“")
            i += 2
        elif s.startswith("''", i):
            out.append("”")
            i += 2
        elif c == "%":
            k = s.find("\n", i)
            i = n if k < 0 else k
        else:
            out.append(c)
            i += 1
    return "".join(out)


def _par_md(txt):
    s = _t_inline(txt)
    s = re.sub(r"\s*\n\s*", " ", s)
    return re.sub(r" {2,}", " ", s).strip()


def _italico(s):
    """A linha em italico, a menos que ja traga outro italico dentro (o itálico aninhado quebraria no Markdown)."""
    return s if (not s or "*" in s.replace("**", "")) else "*" + s + "*"


_RX_ENV = re.compile(r"\\begin\{(quote|flushright)\}(.*?)\\end\{\1\}", re.S)


def _bloco_md(tex):
    """Um trecho do artigo (paragrafos, quote, flushright) -> lista de paragrafos Markdown, na ordem do tex."""
    pars, pos = [], 0

    def texto(t):
        for p in re.split(r"\n\s*\n", t):
            s = _par_md(p)
            if s:
                pars.append(s)
    for m in _RX_ENV.finditer(tex):
        texto(tex[pos:m.start()])
        pos = m.end()
        env, inner = m.group(1), m.group(2)
        if env == "quote":
            for p in re.split(r"\\par\b\s*(?:\\medskip)?", inner):
                s = _par_md(p)
                if s:
                    pars.append("> " + (s if "\\upshape" in p else _italico(s)))
        else:
            for p in re.split(r"\\\\(?:\[[^\]]*\])?", inner):
                s = _par_md(p)
                if s:
                    pars.append("> " + _italico(s))
    texto(tex[pos:])
    return pars


def _juntar(pars):
    """Paragrafos -> texto: linha em branco entre eles; dentro de um blockquote, uma linha «>» em branco."""
    out = []
    for k, p in enumerate(pars):
        if k and p.startswith("> ") and pars[k - 1].startswith("> "):
            out.append(">")
        elif k:
            out.append("")
        out.append(p)
    return "\n".join(out)


def _sem_latex(texto):
    r = re.search(r"[\\${}]", re.sub(r"`[^`]*`", "", texto))
    if r:
        raise TexFalha("a conversao deixou LaTeX no texto: %r" % texto[max(0, r.start() - 40):r.end() + 40].replace("\n", " "))
    if re.search(r"\]\(", re.sub(r"`[^`]*`", "", texto)):
        raise TexFalha("a conversao fez um falso link Markdown: %r" % re.search(r".{0,40}\]\(.{0,40}", texto).group(0))


def resumo_md(ab):
    """O texto entre \\begin{abstract} e \\end{abstract} -> «## Abstract» + um paragrafo por bloco, em Markdown simples."""
    pars = [_par_md(p) for p in re.split(r"\n\s*\n", ab)]
    pars = [p for p in pars if p]
    if not pars:
        raise TexFalha("o resumo do artigo esta vazio")
    corpo = "\n\n".join(pars)
    _sem_latex(corpo)
    return "## Abstract\n\n" + corpo + "\n"


def dedicatoria_md(ded, fecho):
    """A dedicatoria e o encerramento -> o ultimo bloco do README (começa por uma linha em branco; termina em \\n)."""
    d, f = _bloco_md(ded), _bloco_md(fecho)
    if not d or not f:
        raise TexFalha("a dedicatoria ou o encerramento estao vazios")
    envs = list(_RX_ENV.finditer(fecho))
    if not envs or "Tetelestai" not in envs[-1].group(2) or fecho[envs[-1].end():].strip():
        raise TexFalha("o ultimo bloco do encerramento nao e' o do Tetelestai (o encerramento tem de ser o fim do artigo)")
    corpo = "\n## %s\n\n%s\n\n## %s\n\n%s\n" % (TEX_TIT_DEDIC, _juntar(d), TEX_TIT_FECHO, _juntar(f))
    _sem_latex(corpo)
    return corpo


def bloco_do_resumo(t):
    r"""O texto entre \begin{abstract} e \end{abstract}, achado UMA vez; TexFalha se nao."""
    ini, fim = "\\begin{abstract}", "\\end{abstract}"
    if t.count(ini) != 1 or t.count(fim) != 1:
        raise TexFalha("o tex nao traz exatamente um bloco %s ... %s (%d, %d)" % (ini, fim, t.count(ini), t.count(fim)))
    return t[t.index(ini) + len(ini):t.index(fim)]


def blocos_da_dedicatoria(t):
    """(dedicatoria_tex, encerramento_tex), cada secao achada UMA vez, a dedicatoria antes do encerramento; TexFalha se nao."""
    rd = re.compile(r"\\(?:sub)*section\*\{" + re.escape(TEX_TIT_DEDIC) + r"\}")
    rf = re.compile(r"\\(?:sub)*section\*\{" + re.escape(TEX_TIT_FECHO) + r"\}")
    d, f = list(rd.finditer(t)), list(rf.finditer(t))
    if len(d) != 1 or len(f) != 1:
        raise TexFalha("o tex nao traz exatamente uma secao «%s» e uma «%s» (%d, %d)" % (TEX_TIT_DEDIC, TEX_TIT_FECHO, len(d), len(f)))
    if d[0].end() > f[0].start():
        raise TexFalha("a dedicatoria nao vem antes do encerramento")
    resto = t[f[0].end():]
    k = re.search(r"\n\\(?:sub)*section\b|\n\\paragraph\b|\\end\{document\}", resto)
    return t[d[0].end():f[0].start()], resto[:k.start() if k else len(resto)]


def carregar_tex(a):
    """Le o um_absoluto_en.tex (do Nos, conferido com o sha256 do selo; ou o de --tex, de ensaio) e devolve
    {abstract, dedicatoria, info}; abstract/dedicatoria = None onde falhou (o aviso vai em info['avisos'])."""
    info = {"arquivo": TEX_ARQ, "origem": None, "sha256": None, "conferido_com_o_selo": False, "resumo": "mantido_antigo", "dedicatoria": "ausente", "avisos": []}
    res = {"abstract": None, "dedicatoria": None, "info": info}
    try:
        p = Path(a.tex) if getattr(a, "tex", None) else Path(a.nos) / TEX_ARQ
        info["origem"] = "explicita (ensaio)" if getattr(a, "tex", None) else "Nos"
        if not p.is_file():
            raise TexFalha("o %s nao existe: %s" % (TEX_ARQ, p))
        b = p.read_bytes()
        info["sha256"] = sha256b(b)
        if info["origem"] == "Nos":
            sp = Path(a.nos) / "um_absoluto_selo.json"
            if not sp.is_file():
                raise TexFalha("o selo do Nos nao existe para conferir o tex: %s" % sp)
            esperado = (json.loads(sp.read_text(encoding="utf-8")).get("sha256") or {}).get(TEX_ARQ)
            if esperado != info["sha256"]:
                raise TexFalha("o %s do Nos (sha16 %s) nao e o do selo (sha16 %s)" % (TEX_ARQ, info["sha256"][:16], str(esperado)[:16]))
            info["conferido_com_o_selo"] = True
        t = b.decode("utf-8")
    except (TexFalha, OSError, ValueError, UnicodeDecodeError) as e:
        info["avisos"].append("tex indisponivel: %s" % e)
        return res
    try:
        res["abstract"] = resumo_md(bloco_do_resumo(t))
        info["resumo"] = "ok"
    except TexFalha as e:
        info["avisos"].append("resumo: %s" % e)
    try:
        ded, fecho = blocos_da_dedicatoria(t)
        res["dedicatoria"] = dedicatoria_md(ded, fecho)
        info["dedicatoria"] = "ok"
    except TexFalha as e:
        info["avisos"].append("dedicatoria/encerramento: %s" % e)
    return res


# ================================================================================================= o motor do template
RX = re.compile(r"\{\{([^{}|]+?)(?:\|([a-z0-9_]+))?\}\}")


def escalar(C, nome, filtro):
    v = C.v
    if nome.startswith("fonte."):
        _, n, campo = nome.split(".", 2)
        x = C.f(n, campo)
    elif nome == "pin16":
        x = v("selo.pin_um_py")[:16]
    elif nome == "zenodo.relacao":
        x = ", byte-identical to this seal" if v("zenodo.mesmo_selo") else ", older than this seal; a new Zenodo version is the operator’s act"
    elif nome == "prim.sha16":
        x = C.prim_sha16
    else:
        x = v(nome)
    if filtro in SEP:
        x = format(int(x), ",").replace(",", SEP[filtro])
    elif filtro == "sha16":
        x = str(x)[:16]
    elif filtro:
        raise Falha("filtro desconhecido: " + filtro)
    return str(x)


def render_texto(C, texto, partes_dir, portas, segs, rotulo, nivel=0):
    """Expande `texto` em segmentos (tipo, nome, conteúdo) anexados a `segs`; tipo: gerado | herdado | portas."""
    pos = 0
    buf = []

    def flush(tipo):
        if buf:
            segs.append((tipo, rotulo, "".join(buf)))
            buf.clear()

    tipo_base = "herdado" if rotulo.startswith("parte:") else "gerado"
    for m in RX.finditer(texto):
        buf.append(texto[pos:m.start()])
        pos = m.end()
        nome, filtro = m.group(1).strip(), m.group(2)
        if nome == "portas":
            flush(tipo_base)
            segs.append(("portas", "portas", portas))
        elif nome.startswith("bloco:"):
            k = nome[6:]
            if k not in BLOCOS:
                raise Falha("bloco desconhecido: " + k)
            flush(tipo_base)
            segs.append(("gerado", "bloco:" + k, BLOCOS[k](C)))
        elif nome.startswith("parte:"):
            arq = Path(partes_dir) / (nome[6:] + ".md")
            if not arq.is_file():
                raise Falha("parte ausente: " + str(arq))
            if nivel > 0:
                raise Falha("parte dentro de parte não é permitida: " + nome)
            flush(tipo_base)
            txt_parte = arq.read_text(encoding="utf-8")
            if h0dn_aberto(C) and nome[6:] == "p_igual_np":   # AO LADO (12/11/2026, claude-site-custodia; de acordo da gerencia c1): o paragrafo do H0DN vem do handoff, como bloco gerado
                txt_parte = _trocar(txt_parte, H0DN_FRASE_VELHA_P_IGUAL_NP, "{{bloco:h0dn_paragrafo}}", "parte p_igual_np")
                txt_parte = _trocar(txt_parte, H0DN_LINHA_VELHA_P_IGUAL_NP_EN, "{{bloco:h0dn_paragrafo_en}}", "parte p_igual_np (linha EN)")
            render_texto(C, txt_parte, partes_dir, portas, segs, "parte:" + nome[6:], nivel + 1)
        elif nome.startswith("tex:"):
            # AO LADO (25/11/2026, custodia v415): o resumo e o encerramento VIVEM no artigo; aqui entram como texto herdado do artigo selado (a guarda de
            # frases do proprio um.py ja os percorreu). Sem o resumo, volta a parte abstract_antigo.md; sem a dedicatoria, nada entra (aviso visivel).
            k = nome[4:]
            if k not in ("abstract", "dedicatoria"):
                raise Falha("bloco tex desconhecido: " + k)
            flush(tipo_base)
            if C.tex.get(k):
                segs.append(("herdado", "tex:" + k, C.tex[k]))
            elif k == "abstract":
                arq = Path(partes_dir) / "abstract_antigo.md"
                if not arq.is_file():
                    raise Falha("parte ausente (resumo antigo, usada quando o tex falha): " + str(arq))
                render_texto(C, arq.read_text(encoding="utf-8"), partes_dir, portas, segs, "parte:abstract_antigo", nivel + 1)
        elif nome.startswith("url:"):
            buf.append(C.u(nome[4:]))
        elif nome.startswith("bytes:"):
            buf.append(ponto(C.b(nome[6:])))
        else:
            buf.append(escalar(C, nome, filtro))
    buf.append(texto[pos:])
    flush(tipo_base)


def renderizar_no_teto(C, template, partes_dir, portas):
    """AO LADO (25/11/2026, claude-site-custodia): o README nao pode quebrar a custodia por tamanho quando a culpa e' do texto herdado do artigo.
    Se passar do teto, CEDE nesta ordem, com aviso gravado no PINO (campo «tex») e impresso: (1) volta o resumo antigo; (2) sai o bloco da
    dedicatoria e do encerramento. A mesma regra vale no --gerar e no --verificar (o regenerado tem de ser o mesmo). Se nem assim couber, Falha."""
    texto, segs = renderizar(C, template, partes_dir, portas)
    n = len(texto.encode("utf-8"))
    for k, estado, frase in (("abstract", ("resumo", "mantido_antigo"), "o resumo do artigo"),
                             ("dedicatoria", ("dedicatoria", "ausente"), "a dedicatoria e o encerramento")):
        if n <= TETO or not C.tex.get(k):
            continue
        C.tex[k] = None
        C.tex["info"][estado[0]] = estado[1]
        C.tex["info"]["avisos"].append("teto: %s nao coube (o README daria %d bytes, teto %d); saiu deste README, segue no artigo" % (frase, n, TETO))
        texto, segs = renderizar(C, template, partes_dir, portas)
        n = len(texto.encode("utf-8"))
    return texto, segs


def renderizar(C, template, partes_dir, portas):
    segs = []
    render_texto(C, Path(template).read_text(encoding="utf-8"), partes_dir, portas, segs, "template")
    texto = "".join(s[2] for s in segs)
    sobra = re.search(r"\{\{[^{}]*\}\}", texto)
    if sobra:
        raise Falha("placeholder não resolvido no README gerado: %s" % sobra.group(0))
    # AO LADO (13/12/2026, claude-site-custodia; ordem do operador por bytes, sha16 ce16443033c56c9c): a nota do signo β_TGL é PERMANENTE
    if texto.count(MARCA_SIGNO) != 1:
        raise Falha("o README tem de trazer a nota permanente do signo β_TGL exatamente uma vez ({{bloco:signo}} no template); achadas %d" % texto.count(MARCA_SIGNO))
    return texto, segs


def extrair_portas(texto):
    if texto.count(MARCA_INI) != 1 or texto.count(MARCA_FIM) != 1:
        raise Falha("o README não tem exatamente um bloco %s … %s" % (MARCA_INI, MARCA_FIM))
    i, j = texto.index(MARCA_INI), texto.index(MARCA_FIM) + len(MARCA_FIM)
    if j < i:
        raise Falha("marcadores das portas fora de ordem")
    return texto[i:j]


# ================================================================================================= a extração das partes (migração)
CORTES = (("abstract", "## Abstract", "## ✦ The core on one page"), ("nucleo", "## ✦ The core on one page", "## The ledger"),
          ("citar", "## Citing This Work", "## License"), ("licenca", "## License", "## Author"), ("autor", "## Author", "\n---\n\n*Generated by"))


def extrair_partes(readme_txt, C, saida):
    """Corta a prosa humana do README atual em partes e troca os valores DINÂMICOS por {{placeholders}}; confere que a parte, expandida, volta idêntica."""
    subs = [(C.v("selo.pin_um_py"), "{{selo.pin_um_py}}"), (C.v("zenodo.doi"), "{{zenodo.doi}}"), (C.v("zenodo.data"), "{{zenodo.data}}"), (C.v("zenodo.versao"), "{{zenodo.versao}}"),
            (", older than this seal; a new Zenodo version is the operator’s act" if not C.v("zenodo.mesmo_selo") else ", byte-identical to this seal", "{{zenodo.relacao}}"),
            ("%d formal files / %d audited terms" % (C.v("kernel.arquivos_formais"), C.v("kernel.declaracoes")),
             "{{kernel.arquivos_formais}} formal files / {{kernel.declaracoes}} audited terms"),
            (C.v("selo.versao"), "{{selo.versao}}")]
    # a ordem importa: o pin antes da versão; o depósito antes do selo (v401 ≠ v406, mas os dois são trocados de forma literal)
    out = {}
    rel = []
    for nome, ini, fim in CORTES:
        i = readme_txt.index(ini)
        j = readme_txt.index(fim, i + len(ini)) if fim.startswith("\n") or True else None
        seg = readme_txt[i:j]
        orig = seg
        n_sub = {}
        for lit, ph in subs:
            c = seg.count(lit)
            if c and not (lit == C.v("zenodo.versao") and (nome not in ("citar", "autor") or C.v("zenodo.mesmo_selo"))):
                seg = seg.replace(lit, ph)
                n_sub[ph] = c
        out[nome] = (seg, orig, n_sub)
    saida = Path(saida)
    saida.mkdir(parents=True, exist_ok=True)
    for nome, (seg, orig, n_sub) in out.items():
        segs = []
        render_texto(C, seg, saida, "", segs, "parte:" + nome)
        volta = "".join(s[2] for s in segs)
        # a expansão do placeholder do pin escreve o valor inteiro; a parte original deve voltar byte a byte
        if volta != orig:
            raise Falha("a parte %s não se reconstrói a partir dos placeholders (diferença na posição %d)" % (nome, next(k for k, (a, b) in enumerate(zip(volta, orig)) if a != b)))
        (saida / (nome + ".md")).write_bytes(seg.encode("utf-8"))
        rel.append("%s.md: %d bytes, %s" % (nome, len(seg.encode("utf-8")), n_sub or "sem placeholders"))
    return rel


# ================================================================================================= a guarda de frases
def conhecidos_de(texto_primordial):
    s = set(re.findall(r"(?<![0-9a-fA-F])[0-9a-f]{64}(?![0-9a-fA-F])", texto_primordial)) | set(re.findall(r"(?<![0-9a-fA-F])[0-9a-f]{16}(?![0-9a-fA-F])", texto_primordial))
    return {x.lower() for x in s}


def _neutraliza(t):
    for f in FORMULAS_README_EXTRA:
        t = t.replace(f, " ")
    return t


def regra_444(texto, P):
    """O 4,44 nunca sozinho: cada parágrafo que traz o z_disc traz também z_δ, ln B, «5σ» e o veredito NOT_FALSIFIED_POWERED (ou a tradução PT)."""
    z = P["itens"]["hubble.z_disc"]["valor"]
    en, pt = "%.2f" % z, ("%.2f" % z).replace(".", ",")
    falhas = []
    for par in re.split(r"\n\s*\n", texto):
        if re.search(r"(?<![0-9.,])(%s|%s)(?![0-9])" % (re.escape(en), re.escape(pt)), par):
            for rotulo, rx in (("z_δ", r"z_δ|z_delta"), ("ln B", r"ln B"), ("o degrau de 5σ", r"5σ"), ("o veredito NOT_FALSIFIED_POWERED", r"NOT_FALSIFIED_POWERED"),
                               ("«ln B não é σ» / Bayes factor", r"Bayes|não é σ|not a σ"), ("«abaixo do degrau»", r"below|abaixo")):
                if not re.search(rx, par):
                    falhas.append("parágrafo com z_disc=%s sem %s: %r" % (en, rotulo, par[:70]))
    return falhas


def guardar(segs, P, prim_txt):
    conh = conhecidos_de(prim_txt) | {sha256b(prim_txt.encode("utf-8"))[:16]}          # o sha16 do próprio PRIMORDIAL.json (citado no cabeçalho) foi calculado nesta rodada
    res = {"geradas": [], "herdadas": [], "portas": [], "regra_444": [], "proibidos_privados": None, "formulas_readme_extra": list(FORMULAS_README_EXTRA)}
    for tipo, nome, conteudo in segs:
        if tipo == "gerado":
            conj = conh
            alvo = "geradas"
        else:
            conj = conh | conhecidos_de(conteudo)        # prosa herdada e bloco das portas: os hashes que o próprio trecho traz (não foram calculados nesta rodada)
            alvo = "herdadas" if tipo == "herdado" else "portas"
        for x in textos.portao(_neutraliza(conteudo), conj, rotulo=nome):
            res[alvo].append(x)
    full = "".join(s[2] for s in segs)
    res["regra_444"] = regra_444(full, P)
    # os termos proibidos (lista privada, fora do repositório): só a contagem; os termos nunca saem
    if not PRIVADO.is_file():
        raise Falha("a lista de bloqueio privada está ausente (%s): sem ela a guarda não roda (fail-closed)" % PRIVADO)
    termos = json.loads(PRIVADO.read_text(encoding="utf-8"))["termos"]
    achados = [t for t in termos if t.lower() in full.lower() or t.lower() in prim_txt.lower()]
    res["proibidos_privados"] = {"n_termos_na_lista": len(termos), "achados": len(achados)}
    res["extra_ok"] = {
        "sem_protocolo_de_colapso": ("indicators_6" not in prim_txt and "physical_basis" not in prim_txt and "controls_required" not in prim_txt),
        "sem_dispositivos_das_patentes": ("dispositivo" not in prim_txt.lower()),
    }
    res["nota"] = ("geradas = texto escrito pelo gerador (template e blocos): a condicao de entrega e' 0; herdadas = prosa humana verbatim do livro-razao (append-only; "
                   "cada frase ja' tem a nota «Beside» ao lado no proprio README); portas = bloco mantido por gerar_portas.py; regra_444 = o z_disc nunca sozinho; "
                   "formulas_readme_extra = formulas da regua que o README usa e textos.FORMULAS ainda nao conhece (propostas para a G1)")
    res["n_geradas"], res["n_herdadas"], res["n_portas"] = len(res["geradas"]), len(res["herdadas"]), len(res["portas"])
    res["n_total_candidato"] = res["n_geradas"] + res["n_herdadas"] + res["n_portas"]
    res["n_regra_444"] = len(res["regra_444"])
    res["condicao_de_entrega_ok"] = bool(res["n_geradas"] == 0 and res["n_regra_444"] == 0 and res["proibidos_privados"]["achados"] == 0 and all(res["extra_ok"].values()))
    return res


# ================================================================================================= pino, gerar, verificar
def partes_hashes(partes_dir):
    return {p.name: sha256f(p) for p in sorted(Path(partes_dir).glob("*.md"))}


def montar_pino(C, readme_bytes, prim_bytes, template, partes_dir, readme_nome, portas, nos, gerador_dir):
    return {
        "schema": "PINO_README_V1",
        "versao": C.v("selo.versao"),
        "readme": {"arquivo": readme_nome, "bytes": len(readme_bytes), "sha256": sha256b(readme_bytes), "sha16": sha256b(readme_bytes)[:16], "teto_bytes": TETO},
        "bloco_portas_sha256": sha256b(portas.encode("utf-8")),
        "readme_sem_portas_sha256": sha256b(readme_bytes.decode("utf-8").replace(portas, MARCA_INI + MARCA_FIM).encode("utf-8")),
        "primordial": {"arquivo": "PRIMORDIAL.json", "sha256": sha256b(prim_bytes), "sha16": sha256b(prim_bytes)[:16]},
        "template": {"arquivo": Path(template).name, "sha256": sha256f(template)},
        "partes": partes_hashes(partes_dir),
        "selo": {"arquivo": "um_absoluto_selo.json", "sha256": C.f("selo", "sha256")},
        "pin_um_py": C.v("selo.pin_um_py"),
        "gerador": {"readme_pinado.py": sha256f(Path(gerador_dir) / "readme_pinado.py"), "primordial.py": sha256f(Path(gerador_dir) / "primordial.py")},
        "tex": C.tex["info"],      # AO LADO (25/11/2026): de onde vieram o resumo e o encerramento (sha256 do tex, conferido com o selo?), ou por que ficou o resumo antigo
        # AO LADO (13/12/2026): o índice de leitura de que os blocos signo/leitura_ia/teoremas saíram
        "leitura_ia": {"arquivo": "LEITURA/LEITURA.json", "sha256": sha256b(C._leitura_bytes)} if getattr(C, "_leitura_bytes", None) else None,
        "regra": "o README so se edita pelo gerador; qualquer byte fora dele reprova o --verificar e a custodia",
    }


def _sem_carimbo(d):
    return {k: v for k, v in d.items() if k != "gerado_utc"}


def escrever_bytes(p, b, rotulo):
    p = Path(p)
    if p.exists():
        if p.read_bytes() == b:
            return "inalterado"
        bak = p.with_name(p.name + ".bak_" + time.strftime("%Y%m%d_%H%M%S"))
        bak.write_bytes(p.read_bytes())
        assert bak.read_bytes() == p.read_bytes()
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_bytes(b)
    assert tmp.stat().st_size == len(b)
    os.replace(tmp, p)
    return "escrito"


def cmd_gerar(a, C, prim_bytes):
    portas_de = Path(a.portas_de)
    portas = extrair_portas(portas_de.read_text(encoding="utf-8"))
    texto, segs = renderizar_no_teto(C, a.template, a.partes, portas)   # 25/11: cede o texto herdado antes de quebrar
    b = texto.encode("utf-8")
    if len(b) > TETO:
        raise Falha("o README passou do teto de %d bytes: %d" % (TETO, len(b)))
    saida = Path(a.saida)
    saida.mkdir(parents=True, exist_ok=True)
    est = escrever_bytes(saida / a.nome, b, "README")
    pino = montar_pino(C, b, prim_bytes, a.template, a.partes, a.nome, portas, a.nos, Path(__file__).resolve().parent)
    if h0dn_aberto(C):   # AO LADO (12/11/2026, claude-site-custodia; de acordo da gerencia c1): o painel inteiro da Fase 9 V2, ao lado, pinado
        reg_txt = registro_fase9_v2(C)
        # AO LADO (13/11/2026, claude-site-custodia; decisao da gerencia c1): o sha16 da regra de 12/11, citado no cabecalho do registro, lido do disco
        viol_h = textos.portao(_neutraliza(reg_txt), conhecidos_de(prim_bytes.decode("utf-8")) | {C.prim_sha16, _regra_fala()[1]}, rotulo=REGISTRO_FASE9_V2) + regra_444(reg_txt, C.P)
        for id_ in ("painel", "fase9_v2", "primordial_5sigma", "status_5sigma", "paragrafo", "paragrafo_en", "ritos"):
            t_ = C.v("h0dn.readme." + id_)
            viol_h += textos.portao(_neutraliza(t_), conhecidos_de(prim_bytes.decode("utf-8")), rotulo="h0dn.readme." + id_) + regra_444(t_, C.P)
        if viol_h:
            raise Falha("H0DN aberto: o portao de textos ou a regra do 4,44 recusam: %s" % " | ".join(viol_h[:6]))
        rb_ = reg_txt.encode("utf-8")
        est_r = escrever_bytes(saida / REGISTRO_FASE9_V2, rb_, "REGISTRO")
        pino["registro_fase9_v2"] = {"arquivo": REGISTRO_FASE9_V2, "bytes": len(rb_), "sha256": sha256b(rb_)}
        print("%s: %d bytes, sha16 %s [%s]" % (REGISTRO_FASE9_V2, len(rb_), sha256b(rb_)[:16], est_r))
    pp = saida / "PINO_README.json"
    if pp.exists() and _sem_carimbo(json.loads(pp.read_text(encoding="utf-8"))) == pino:
        est_p = "inalterado"
    else:
        pino["gerado_utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        est_p = escrever_bytes(pp, (json.dumps(pino, ensure_ascii=False, indent=1) + "\n").encode("utf-8"), "PINO")
    print("%s: %d bytes (teto %d), sha16 %s [%s]; PINO_README.json [%s]" % (a.nome, len(b), TETO, sha256b(b)[:16], est, est_p))
    ti = C.tex["info"]
    print("TEX (%s, sha16 %s, conferido com o selo: %s): resumo %s · dedicatoria %s" % (ti["origem"], str(ti["sha256"])[:16], ti["conferido_com_o_selo"], ti["resumo"], ti["dedicatoria"]))
    for x in ti["avisos"]:
        print("AVISO README (tex): " + x)
    if a.guarda:
        G = guardar(segs, C.P, prim_bytes.decode("utf-8"))
        if portas_de.is_file():           # a mesma guarda sobre o README ATUAL (todo ele, sem partição), para comparar
            atual = portas_de.read_text(encoding="utf-8")
            G["baseline_readme_atual"] = {"arquivo": str(portas_de.name), "sha16": sha256b(atual.encode("utf-8"))[:16],
                                          "violacoes_totais": len(textos.portao(_neutraliza(atual), conhecidos_de(atual) | conhecidos_de(prim_bytes.decode("utf-8")), rotulo="README_atual"))}
        Path(a.guarda).write_bytes((json.dumps(G, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
        print("GUARDA: geradas %d · 4,44 %d · proibidos privados %d · herdadas %d · portas %d (condicao_de_entrega_ok=%s) -> %s" % (
            G["n_geradas"], G["n_regra_444"], G["proibidos_privados"]["achados"], G["n_herdadas"], G["n_portas"], G["condicao_de_entrega_ok"], a.guarda))
        return 0 if G["condicao_de_entrega_ok"] else 1
    return 0


def cmd_verificar(a, C, prim_bytes):
    erros, avisos = [], []
    avisos += ["tex: " + x for x in C.tex["info"]["avisos"]]    # AO LADO (25/11/2026): o resumo antigo que ficou ou a dedicatoria que saiu e' aviso visivel, nunca erro
    readme_p = Path(a.readme)
    pino_p = Path(a.pino)
    if not readme_p.is_file() or not pino_p.is_file():
        print("REPROVADO: README ou PINO_README.json ausente")
        return 1
    rb = readme_p.read_bytes()
    pino = json.loads(pino_p.read_text(encoding="utf-8"))
    if len(rb) > TETO:
        erros.append("o README passa do teto de %d bytes: %d" % (TETO, len(rb)))
    if sha256b(rb) != pino["readme"]["sha256"]:
        erros.append("o README do disco (%s) não é o do pino (%s): foi editado fora do gerador, ou o laço das portas rodou depois do pino" % (sha256b(rb)[:16], pino["readme"]["sha16"]))
    if sha256b(prim_bytes) != pino["primordial"]["sha256"]:
        erros.append("o PRIMORDIAL.json do disco não é o do pino")
    if sha256f(a.template) != pino["template"]["sha256"]:
        erros.append("o template mudou desde o pino")
    atuais = partes_hashes(a.partes)
    if atuais != pino["partes"]:
        erros.append("as partes mudaram desde o pino: %s" % sorted(set(atuais.items()) ^ set(pino["partes"].items()))[:4])
    if pino.get("leitura_ia"):     # AO LADO (13/12/2026): o LEITURA.json do disco é o de que o README nasceu
        lp = Path(getattr(C, "leitura_path", "") or "")
        if not lp.is_file() or sha256f(lp) != pino["leitura_ia"]["sha256"]:
            erros.append("o LEITURA/LEITURA.json do disco não é o do pino (regenere a LEITURA e o README)")
    if a.nos:
        sp = Path(a.nos) / "um_absoluto_selo.json"
        if sp.is_file() and sha256f(sp) != pino["selo"]["sha256"]:
            erros.append("o selo do Nós (%s) não é o de que o README nasceu (%s)" % (sha256f(sp)[:16], pino["selo"]["sha256"][:16]))
    try:
        portas = extrair_portas(rb.decode("utf-8"))
        texto, _ = renderizar_no_teto(C, a.template, a.partes, portas)   # 25/11: a mesma regra do --gerar
        if texto.encode("utf-8") != rb:
            i = next((k for k, (x, y) in enumerate(zip(texto.encode("utf-8"), rb)) if x != y), min(len(texto), len(rb)))
            erros.append("o README regenerado (%d B) difere do do disco (%d B) a partir do byte %d: %r != %r" % (len(texto.encode("utf-8")), len(rb), i, texto.encode("utf-8")[i:i + 50], rb[i:i + 50]))
    except SystemExit as e:
        erros.append(str(e))
    if h0dn_aberto(C):   # AO LADO (12/11/2026, claude-site-custodia; de acordo da gerencia c1): o registro da Fase 9 V2 confere com o gerador e com o pino
        rp_ = readme_p.parent / REGISTRO_FASE9_V2
        try:
            esperado_ = registro_fase9_v2(C).encode("utf-8")
            if not rp_.is_file() or rp_.read_bytes() != esperado_:
                erros.append("%s ausente ou diferente do regenerado" % REGISTRO_FASE9_V2)
            elif (pino.get("registro_fase9_v2") or {}).get("sha256") != sha256b(esperado_):
                erros.append("%s nao e o do pino" % REGISTRO_FASE9_V2)
        except SystemExit as e:
            erros.append(str(e))
    g = Path(__file__).resolve().parent
    for nome in ("readme_pinado.py", "primordial.py"):
        if pino.get("gerador", {}).get(nome) != sha256f(g / nome):
            avisos.append("o gerador %s mudou desde o pino (regenere para repinar)" % nome)
    if a.conferir_fontes:
        novo = PRIM.montar({"nos": a.nos, "espelho": a.espelho, "resultado": a.resultado, "handoff": a.handoff, "operador": a.operador})
        velho = json.loads(prim_bytes.decode("utf-8"))
        dif = [k for k in novo["itens"] if not k.startswith("custodia.") and novo["itens"][k] != velho["itens"].get(k)]
        dif += [k for k in velho["itens"] if k not in novo["itens"]]
        for k, f in novo["fontes"].items():
            if f.get("sha256") and velho["fontes"].get(k, {}).get("sha256") != f["sha256"]:
                dif.append("fonte:" + k)
        if novo["urls"] != velho["urls"]:
            dif.append("urls")
        if dif:
            erros.append("o PRIMORDIAL.json está defasado frente às fontes de hoje: %s" % dif[:8])
    for x in erros:
        print("  ✗ " + x)
    for x in avisos:
        print("  ! " + x)
    print("README PINADO: %s (%d erros, %d avisos; %d bytes, sha16 %s)" % ("CONFERE" if not erros else "REPROVADO", len(erros), len(avisos), len(rb), sha256b(rb)[:16]))
    return 0 if not erros else 1


def main(argv=None):
    cam = Caminhos()
    ap = argparse.ArgumentParser(description="README pinado: gera, verifica e extrai as partes")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--gerar", action="store_true")
    g.add_argument("--verificar", action="store_true")
    g.add_argument("--extrair-partes", metavar="README", help="README de onde cortar as partes (migração)")
    ap.add_argument("--primordial", required=True, help="PRIMORDIAL.json")
    ap.add_argument("--template", help="template do README")
    ap.add_argument("--partes", help="pasta readme_partes/")
    ap.add_argument("--saida", help="pasta de saída do README e do pino")
    ap.add_argument("--nome", default="README.md", help="nome do README gerado (padrão README.md)")
    ap.add_argument("--portas-de", help="README de onde copiar o bloco das portas (padrão: README.md do espelho)")
    ap.add_argument("--guarda", help="grava a guarda de frases neste arquivo .json")
    ap.add_argument("--readme", help="--verificar: o README a conferir")
    ap.add_argument("--pino", help="--verificar: o PINO_README.json")
    ap.add_argument("--conferir-fontes", action="store_true")
    ap.add_argument("--nos")
    ap.add_argument("--tex", help="ensaio: o um_absoluto_en.tex de onde ler o resumo e o encerramento (padrao: o do --nos, conferido com o sha256 do selo)")
    ap.add_argument("--espelho")
    ap.add_argument("--resultado")
    ap.add_argument("--handoff")
    ap.add_argument("--operador")
    ap.add_argument("--leitura", help="o LEITURA/LEITURA.json (padrão: o do --espelho)")   # AO LADO (13/12/2026)
    a = ap.parse_args(argv)
    prim_bytes = Path(a.primordial).read_bytes()
    P = json.loads(prim_bytes.decode("utf-8"))
    if P.get("schema") != "PRIMORDIAL_V1":
        raise Falha("PRIMORDIAL.json de schema desconhecido")
    C = Ctx(P, prim_bytes)
    a.portas_de = a.portas_de or str(Path(a.espelho or cam.TB) / "README.md")
    C.leitura_path = a.leitura or str(Path(a.espelho or cam.TB) / "LEITURA" / "LEITURA.json")   # AO LADO (13/12/2026)
    a.nos = a.nos or str(cam.NOS)
    if not a.extrair_partes:
        C.tex = carregar_tex(a)    # AO LADO (25/11/2026): o resumo e o encerramento do artigo (falha visivel, nunca quebra: ver carregar_tex)
    if a.extrair_partes:
        if not a.partes:
            raise Falha("--extrair-partes pede --partes")
        for linha in extrair_partes(Path(a.extrair_partes).read_text(encoding="utf-8"), C, a.partes):
            print("  " + linha)
        return 0
    if not (a.template and a.partes):
        raise Falha("--template e --partes são obrigatórios")
    if a.verificar:
        if not (a.readme and a.pino):
            raise Falha("--verificar pede --readme e --pino")
        return cmd_verificar(a, C, prim_bytes)
    if not a.saida:
        raise Falha("--gerar pede --saida")
    return cmd_gerar(a, C, prim_bytes)


if __name__ == "__main__":
    sys.exit(main())
