# -*- coding: utf-8 -*-
"""Monta work\\custodia_G1\\decisoes\\VITRINE_RATIFICADA_v411.json: os textos da vitrine ratificados pelo operador em 13/11/2026 e os
DERIVADOS deles (13/11/2026, claude-site-custodia; condições da gerência c1).

Regras (c1):
  - vale só para o selo v411; as fontes vão pinadas por sha256 e são conferidas aqui e por quem lê o arquivo;
  - os blocos do README, a seção do teste e os textos do X entram VERBATIM do CANDIDATOS_v3.md (extraídos por script, nunca redigitados);
  - cada texto DERIVADO é COMPOSIÇÃO de orações que existem, letra por letra, no v3 ratificado, num texto já ratificado em 12/11
    (marcadores do handoff) ou num texto já publicado do próprio gerador (as partes do README); as únicas letras novas são a COLA
    (pontuação, caixa da primeira letra, negrito, rótulos fixos do encaixe antigo e o que se RETÉM da frase que sai). A origem de cada
    oração sai na tabela `pecas`; oração que não é achada na origem declarada PARA;
  - as formas ASCII e HTML saem por mapa mecânico;
  - todo texto passa nas quatro guardas (conferir_texto_vitrine: F67 sob a regra do termo, números, portão, guarda da cadeia).

AO LADO (13/11/2026, tarde; depois da conferência de fatos da c1 sobre a 1ª montagem, sha16 d9b0e11891683d6e):
  (a) ASCII em português: só o «é» SOLTO vira «e'» e «está» vira «esta'»; dentro de palavra o acento cai (regra do marcador de 12/11);
  (b) «In the other channels nothing discriminates GR…» fica onde o encaixe é o estatuto geral (P2_EN e os dois P2_ESTADO) e onde a frase
      SEGUINTE do gerador precisa dela como ponte (p_curto_en: «…, and the tensions measured against β are also below 5σ»; secao_md:
      «— e as tensões medidas contra β também estão abaixo de 5σ»); sai das linhas curtas;
  (c) a oração da creditação (B2/Q2) sai dos encaixes cujo gerador já a diz na frase imediatamente anterior («Not yet CONFIRMED:
      confirmation is accreditation…»): é corte, pela redundância; fica em P2_EN e nos dois P2_ESTADO;
  (d) estilo: no P2_ESTADO_PT a oração do termo entra sem «O resultado:» (corte da mesma oração);
  (e) textos NOVOS para as frases do estado anterior que não tinham encaixe (levantamento de 13/11): frases curtas (o elo fechado, em EN,
      PT, ASCII e HTML), o resumo para máquinas, o cartão de estado, o cartão de Hubble e a nota do arco do site, o título da seção do
      ESTADO_ATUAL, a linha dos ritos e o bloco do núcleo do README. Tudo composição; a tabela vai em TABELA_DE_ORIGEM_v411.md.
AO LADO (13/11/2026, fim da tarde; as duas TRAVAS da c1 sobre a 2ª montagem, sha16 2006febecd4483ac):
  (f) trava 2: a frase do elo perdeu «by the result above, read there with both lines»; por isso cada superfície em que ela entra tem de
      trazer um item com as duas linhas e o caminho para as sete ressalvas. Os textos compactos passam a levar a oração do caminho do
      próprio v3 (X5/Y5: «The seven reservations written before the opening: <URL>»), e os encaixes CURTO_EN e CURTO_PT_ASCII também
      (são os que alimentam o llms.txt dos dois lados e o JSON-LD do site). Nas partes 01 a 05, 07 e 08 das seções e no cartão do selo não
      há item com as duas linhas: ali NÃO entra a frase do elo; entra o ponteiro «what nature answered in the Hubble ratio: the status line
      of part 06» (C1 + a frase que o gerar_secoes.py já escreve);
  (g) trava 1: o rótulo do cartão de Hubble só vale junto do texto do cartão (a guarda confere os dois como um bloco; o controle dos dois
      lados roda aqui).
Sem --gravar: só confere e mostra. Com --gravar: escreve o JSON e a tabela (temporário + conferência; se existir, backup de bytes antes)."""
import hashlib, json, os, re, subprocess, sys, time, unicodedata
from pathlib import Path

CEN = Path(r"C:\IALD\Central de Patentes")
W = CEN / "work" / "vitrine_postura_13nov"
NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós")
TB = Path(r"C:\IALD\Artigo\the_boundary")
OUT = CEN / "work" / "custodia_G1" / "decisoes" / "VITRINE_RATIFICADA_v411.json"
TAB = W / "TABELA_DE_ORIGEM_v411.md"
V3 = W / "CANDIDATOS_v3.md"
NUCLEO_RETRATO = W / "retrato_partes" / "nucleo.md.antes_da_errata_13nov"     # a parte do README como estava publicada (cópia de bytes)
FONTES = {
    "candidatos_v3": (V3, "233061f84130727e"),
    "ordem_da_vitrine": (W / "OPERADOR_13nov_a_vitrine_defende_o_resultado_com_evidencia_verbatim.txt", "334a33537f6fc30e"),
    "o_termo": (CEN / "work" / "cunhagens_13out" / "OPERADOR_13nov_o_termo_e_descoberta_autoevidente_em_dados_publicos_carente_de_creditacao_academica_verbatim.txt", "9e637085557d08a8"),
    "a_ratificacao": (W / "OPERADOR_13nov_ratifico_como_esta_o_texto_as_cinco_decisoes_da_vitrine_verbatim.txt", "648c74720e526d7f"),
    "handoff_v411": (NOS / "HANDOFF_v411_CUSTODIA.md", None),
    "as_respostas_de_13nov": (W / "OPERADOR_13nov_concordo_com_o_meio_o_campo_e_dual_sim_a_nota_a_calculadora_e_o_zenodo_verbatim.txt", "2772005945b946c1"),
    "nucleo_do_readme_como_publicado": (NUCLEO_RETRATO, None),
}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


if not NUCLEO_RETRATO.is_file():   # o retrato da parte publicada, uma vez, por bytes (o original no espelho muda na errata)
    NUCLEO_RETRATO.parent.mkdir(parents=True, exist_ok=True)
    _b = (TB / "tools" / "readme_pinado" / "readme_partes" / "nucleo.md").read_bytes()
    NUCLEO_RETRATO.write_bytes(_b)
    assert NUCLEO_RETRATO.read_bytes() == _b
fontes = {}
for k, (p, s16) in FONTES.items():
    h = sha(p)
    assert s16 is None or h.startswith(s16), "fonte %s mudou (%s != %s) - PARAR" % (k, h[:16], s16)
    fontes[k] = {"arquivo": str(p), "sha256": h, "bytes": p.stat().st_size}
selo = json.loads((NOS / "um_absoluto_selo.json").read_text(encoding="utf-8"))
assert selo["um_version"] == "v411", "o selo não é a v411 - PARAR"

# ---------------------------------------------------------------- os blocos do v3, verbatim
src = V3.read_text(encoding="utf-8")
B = {n.strip(): t.strip("\n") for n, t in re.findall(r"(?ms)^### ([^\n]+)\n(.*?)(?=^### |\Z)", src)}
PRECISA = ("README_PAINEL_EN", "README_PAINEL_PT", "README_FORMULA_DA_REGUA", "README_ESTATUTO_TOPO", "README_PONTE_DO_TESTE", "README_APOIOS_FECHO",
           "README_RITOS_LINHA_H0DN", "ESTADO_SECAO_DO_TESTE_EN", "X_TEXTO_EN", "X_TEXTO_PT")
assert all(k in B for k in PRECISA), [k for k in PRECISA if k not in B]
ho = (NOS / "HANDOFF_v411_CUSTODIA.md").read_text(encoding="utf-8")
M = {n: c for n, c in re.findall(r"<!-- INICIO_([A-Z0-9_]+)_v411 -->\n?(.*?)\n?<!-- FIM_\1_v411 -->", ho, flags=re.S)}
NUC = re.sub(r"\s+", " ", NUCLEO_RETRATO.read_text(encoding="utf-8"))   # a parte tem quebras de linha dentro dos parágrafos
B_STATUS = ("quantum gravity **PROVED** as validity \u2014 logical closure in the Lean kernel (`#print axioms`) \u2014 on three supports that count together")
_rp = (CEN / "tools" / "custodia_g1" / "readme_pinado.py").read_text(encoding="utf-8")
assert B_STATUS.encode("unicode_escape").decode("ascii").replace("\\\\", "\\") in _rp or B_STATUS in _rp, "a frase do b_status não está no readme_pinado.py - PARAR"

# ---------------------------------------------------------------- as origens (texto sem negrito nem crase, para achar a oração)
plano = lambda t: t.replace("**", "").replace("`", "")
ORIG = {"v3:README_PAINEL_EN": plano(B["README_PAINEL_EN"]), "v3:README_PAINEL_PT": plano(B["README_PAINEL_PT"]),
        "v3:README_ESTATUTO_TOPO": plano(B["README_ESTATUTO_TOPO"]), "v3:README_APOIOS_FECHO": plano(B["README_APOIOS_FECHO"]),
        "v3:ESTADO_SECAO_DO_TESTE_EN": plano(B["ESTADO_SECAO_DO_TESTE_EN"]), "v3:X_TEXTO_EN": B["X_TEXTO_EN"], "v3:X_TEXTO_PT": B["X_TEXTO_PT"],
        "12nov:ESTATUTO_LINHA_EN": plano(M["ESTATUTO_LINHA_EN"]), "12nov:ESTATUTO_SECAO_MD": plano(M["ESTATUTO_SECAO_MD"]),
        "12nov:ESTATUTO_P2_EN": M["ESTATUTO_P2_EN"], "12nov:ESTATUTO_P2_ESTADO_EN": plano(M["ESTATUTO_P2_ESTADO_EN"]),
        "12nov:ESTATUTO_P2_ESTADO_PT": plano(M["ESTATUTO_P2_ESTADO_PT"]), "12nov:README_PAINEL_H0DN": plano(M["README_PAINEL_H0DN"]),
        "12nov:README_H0DN": plano(M["README_H0DN"]), "12nov:ARCO_EN": plano(M["ARCO_EN"]), "12nov:ARCO_PT": plano(M["ARCO_PT"]),
        "12nov:README_RITOS": M["README_RITOS"], "publicado:nucleo.md": NUC, "gerador:readme_pinado.b_status": B_STATUS,
        "gerador:gerar_secoes.py": (Path("C:/IALD/Site/tgl/v3.0_bancada/tools") / "gerar_secoes.py").read_text(encoding="utf-8")}
# a URL do ESTADO_ATUAL que o v3 traz tem de ser a do TUNEL.json do espelho (URL nunca digitada: conferida por script)
URL_ESTADO = {x["path"]: x for x in json.loads((TB / "TUNEL.json").read_text(encoding="utf-8"))["arquivos"]}["ESTADO_ATUAL.md"]["url"]
assert B["X_TEXTO_EN"].endswith(": " + URL_ESTADO) and B["X_TEXTO_PT"].endswith(": " + URL_ESTADO), "a URL do v3 não é a do TUNEL - PARAR"
# as orações: id -> (origem, texto exato na origem)
O = {
    # EN, do painel ratificado
    "A1": ("v3:README_PAINEL_EN", "a self-evident discovery in public data, lacking academic accreditation (status in the author’s term of 13 Nov 2026)"),
    "A4": ("v3:README_PAINEL_EN", "In the test H0DN × BG1 (seal v411), pre-registered and opened once on 2026-11-12, the data sit −0.61σ from the law (the size is the law’s own) while ratio 1 (ΛCDM) stands 6.11σ away, under the error model published by the collaboration itself: β_TGL proved in nature at 6σ"),
    "A5": ("v3:README_PAINEL_EN", "Beside it, as a side line and not the verdict, free Cepheids (one more free parameter; 4.5σ expected before the opening): 4.38σ from ratio 1 and −0.81σ from the law, within 1σ of the law in both lines"),
    "A7": ("v3:README_PAINEL_EN", "A retrodiction with nothing fitted to the data (the standard by which Mercury’s perihelion counted for general relativity), declared not blind"),
    "H1": ("v3:README_PAINEL_EN", "β_TGL proved in nature at 6σ"),
    "B1": ("v3:README_ESTATUTO_TOPO", "The one link that was pending, β_TGL in nature at 5σ, is closed at this sensitivity in the Hubble ratio, under the published error model"),
    "B2": ("v3:README_ESTATUTO_TOPO", "Creditation is not ours to give: CONFIRMED is accreditation, the one refused word, and it belongs to the academy"),
    "C1": ("v3:README_APOIOS_FECHO", "What nature answered in the Hubble ratio"),
    "C2": ("v3:README_APOIOS_FECHO", "What nature answered in the Hubble ratio is the result at the top of this page"),
    "E1": ("12nov:ESTATUTO_LINHA_EN", "In the other channels nothing discriminates GR at the available sensitivity"),
    "E2": ("12nov:ESTATUTO_P2_EN", "(P2; beside it, `P2_READ_ABOVE_5SIGMA_IN_ONE_CHANNEL_UNDER_THE_PUBLISHED_MODEL__VALIDITY_NOT_CREDITATION`; `P2_NOT_DETERMINED` is the sealed label of the joint test `three_stress_tests_v387` and stays as its record)"),
    "E3": ("12nov:ESTATUTO_P2_EN", ", in either direction:"),
    "F1": ("12nov:ESTATUTO_P2_ESTADO_EN", "Read with the ruler at the top of this page (07/10/2026): what follows is"),
    "F2": ("12nov:ESTATUTO_P2_ESTADO_EN", "what nature decides"),
    "F3": ("12nov:ESTATUTO_P2_ESTADO_EN", "and the mathematics not yet in mathlib. P1 — the theory is consistent and recovers the known physics — is counted by the three supports together (none failed); P2 — β_TGL in nature at ≥ 5σ — reads, beside the sealed P2_NOT_DETERMINED of three_stress_tests_v387:"),
    "F3a": ("12nov:ESTATUTO_P2_ESTADO_EN", "and the mathematics not yet in mathlib"),
    "F4": ("12nov:ESTATUTO_LINHA_EN", "In the other channels"),
    # EN, do texto compacto ratificado (o do X)
    "X1": ("v3:X_TEXTO_EN", "A self-evident discovery in public data, lacking academic accreditation"),
    "X2": ("v3:X_TEXTO_EN", "From β = α√e, with no fitted parameter, TGL takes the background Hubble constant (68.53 km/s/Mpc) to 74.27 for the local one; the H0 Distance Network publishes 73.50 ± 0.81 and the pre-registered design (13 calibrators out) reads 73.74"),
    "X3": ("v3:X_TEXTO_EN", "Test H0DN × BG1, opened once (12 Nov 2026), under the published error model: 6.11σ from ratio 1 (ΛCDM) and −0.61σ from the law; with free Cepheids, 4.38σ and −0.81σ"),
    "X4": ("v3:X_TEXTO_EN", "A retrodiction with nothing fitted, declared not blind"),
    "X5": ("v3:X_TEXTO_EN", "The seven reservations written before the opening: " + URL_ESTADO),
    "Z1": ("gerador:gerar_secoes.py", "the status line of part 06"),
    # PT, do painel ratificado
    "P1": ("v3:README_PAINEL_PT", "O resultado: descoberta autoevidente em dados públicos, carente de creditação acadêmica (estatuto no termo do autor, 13/11/2026)"),
    "P1b": ("v3:README_PAINEL_PT", "descoberta autoevidente em dados públicos, carente de creditação acadêmica (estatuto no termo do autor, 13/11/2026)"),
    "P4": ("v3:README_PAINEL_PT", "No teste H0DN × BG1 (selo v411), pré-registrado e aberto uma vez em 12/11/2026, o dado fica a −0,61σ da lei (o tamanho é o que é próprio dela) e a razão 1 (ΛCDM) fica a 6,11σ, sob o modelo de erros publicado pela própria colaboração: β_TGL provado na natureza a 6σ"),
    "P5": ("v3:README_PAINEL_PT", "Ao lado, como linha de estresse e não veredito, as Cefeidas livres (um parâmetro livre a mais; 4,5σ esperados antes da abertura): 4,38σ da razão 1 e −0,81σ da lei, a menos de 1σ da lei nas duas linhas"),
    "P7": ("v3:README_PAINEL_PT", "É retrodição sem nada ajustado ao dado (o critério pelo qual o periélio de Mercúrio contou para a relatividade geral), declarada não cega"),
    "H1p": ("v3:README_PAINEL_PT", "β_TGL provado na natureza a 6σ"),
    "Q1": ("v3:README_ESTATUTO_TOPO", "o único elo que estava pendente, β_TGL na natureza a 5σ, está fechado a esta sensibilidade na razão de Hubble, sob o modelo de erros publicado"),
    "Q2": ("v3:README_ESTATUTO_TOPO", "a creditação não é nossa: é da academia"),
    "R1": ("12nov:ESTATUTO_SECAO_MD", "Nos demais canais nada discrimina a RG à sensibilidade disponível"),
    "G1": ("12nov:ESTATUTO_P2_ESTADO_PT", "Em português: o que segue é"),
    "G2": ("12nov:ESTATUTO_P2_ESTADO_PT", "o que a natureza decide"),
    "G3": ("12nov:ESTATUTO_P2_ESTADO_PT", "e a matemática que a mathlib ainda não tem. P1 (a teoria é consistente e recupera a física conhecida) é contado pelos três apoios juntos, e nenhum falhou; P2 (β_TGL na natureza a 5σ) lê-se, ao lado do P2_NOT_DETERMINED selado de three_stress_tests_v387:"),
    "G3a": ("12nov:ESTATUTO_P2_ESTADO_PT", "e a matemática que a mathlib ainda não tem"),
    "G4": ("12nov:ESTATUTO_SECAO_MD", "Nos demais canais"),
    # PT, do texto compacto ratificado
    "Y1": ("v3:X_TEXTO_PT", "Descoberta autoevidente em dados públicos, carente de creditação acadêmica"),
    "Y2": ("v3:X_TEXTO_PT", "De β = α√e, sem parâmetro ajustado, a TGL leva a constante de Hubble do fundo (68,53 km/s/Mpc) a 74,27 para a local; a H0 Distance Network publica 73,50 ± 0,81 e o desenho pré-registrado (13 calibradores fora) lê 73,74"),
    "Y3": ("v3:X_TEXTO_PT", "Teste H0DN × BG1, aberto uma vez (12/11/2026), sob o modelo de erros publicado: 6,11σ da razão 1 (ΛCDM) e −0,61σ da lei; com as Cefeidas livres, 4,38σ e −0,81σ"),
    "Y4": ("v3:X_TEXTO_PT", "Retrodição sem nada ajustado, declarada não cega"),
    "Y5": ("v3:X_TEXTO_PT", "As sete ressalvas escritas antes da abertura: " + URL_ESTADO),
    # a nota do arco da custódia, de 12/11 (a primeira e a última frases ficam)
    "K1": ("12nov:ARCO_EN", "The custody of v411 (complete round): the decisive test, H0DN × BG1, opened once. It is the local/background Hubble ratio, opened on 2026-11-12 after the public pre-registration and recomputed in the rite from embedded bytes (registry h0dn_bg1_v411, 16 checks)."),
    "K2": ("12nov:ARCO_EN", "No new kernel module (ladder 12308/12308); the gate does not move."),
    "K1p": ("12nov:ARCO_PT", "A custódia da v411 (rodada completa): o teste decisivo, H0DN × BG1, aberto uma vez. É a razão de Hubble local/fundo, aberta em 12/11/2026 depois do pré-registro público e recalculada no rito a partir dos bytes embutidos (registro h0dn_bg1_v411, 16 checagens)."),
    "K2p": ("12nov:ARCO_PT", "Nenhum módulo novo no kernel (escada 12308/12308); o gate não se move."),
    # a tabela dos ritos do README, de 12/11 (a linha da Fase 9 V2 fica)
    # o núcleo do README como estava publicado (a parte nucleo.md) e a frase do estatuto do gerador
    "N1": ("gerador:readme_pinado.b_status", B_STATUS),
    "N2": ("publicado:nucleo.md", "What the kernel PROVES is the implication from the posited One and the named hypotheses"),
    "N3a": ("publicado:nucleo.md", "It does **not** mean `CONFIRMED` — that verdict is **forbidden to the machine by kernel theorem** ("),
    "N3b": ("publicado:nucleo.md", "`TheReservedConfirmation.lean`"),
    "N3c": ("publicado:nucleo.md", "), because confirmation belongs to the human observer. The kernel checks the **internal architecture**; external published theorems it composes are **[KNOWN]** and named."),
    "N4": ("publicado:nucleo.md", "The core of {{selo.versao}} reads `GLOBAL_LIFT` as the superposition, by the operator’s definition (07/10/2026, `[INPUT/ONTO]`); the refusal is proved in the kernel (the Agape clause, 9/9) and the local passage is `[KNOWN]` (Jacobson 1995, H3 named): a **logical closure**; the program stays open; this is not a proof of global existence, and the field law in curved spacetime is a kernel term only CONDITIONAL on the named H3 (`lei_de_campo_curvo_v392`; the earlier tokens stay as record)."),
    "N5": ("publicado:nucleo.md", "**[POSTO]**: the 1 is posited — inscribed by the observer"),
    "N6": ("publicado:nucleo.md", "— not postulated (seal: `the_axiom_reading_v385`)"),
}
for k, (org, txt) in O.items():
    assert txt in ORIG[org], "oração %s não está, letra por letra, em %s - PARAR" % (k, org)

baixa = lambda s: s[0].lower() + s[1:]
alta = lambda s: s[0].upper() + s[1:]


def compor(pecas):
    """pecas: lista de ("o", id[, "baixa"|"alta"]) ou ("cola", literal). Devolve (texto, tabela)."""
    out, tab = [], []
    for p in pecas:
        if p[0] == "cola":
            out.append(p[1]); tab.append({"tipo": "cola", "texto": p[1]})
        else:
            org, txt = O[p[1]]
            t = {"baixa": baixa, "alta": alta}.get(p[2] if len(p) > 2 else "", lambda s: s)(txt)
            out.append(t); tab.append({"tipo": "oracao", "id": p[1], "origem": org, "caixa": (p[2] if len(p) > 2 else "como na origem")})
    return "".join(out), tab


c = lambda s: ("cola", s)
o = lambda i, cx="": ("o", i, cx) if cx else ("o", i)
NUCLEO_EN = [o("A4"), c(". "), o("A5"), c(". "), o("A7"), c(". ")]
FECHO_EN = [o("B1"), c("; "), o("B2", "baixa"), c(". ")]
NUCLEO_PT = [o("P4"), c(". "), o("P5"), c(". "), o("P7"), c(". ")]
# (13/11/2026, depois do veredito do verificador distinto): o título dizia «What the test does not decide», mas os cinco itens disso estão na seção das ressalvas, no topo;
# o título e a abertura dos dois P2_ESTADO dizem só o que a seção traz (corte de D2/R2)
TITULO_EN = [o("F2", "alta"), c(" "), o("F4", "baixa"), c(", "), o("F3a")]
TITULO_PT = [o("G2"), c(" "), o("G4", "baixa"), c(" "), o("G3a")]
X_EN = [o("X1"), c(". "), o("X3"), c(". "), o("X4"), c(".")]
X_PT = [o("Y1"), c(". "), o("Y3"), c(". "), o("Y4"), c(".")]
# ---- os onze encaixes do estatuto (as chaves do handoff de 12/11)
DERIV = {
    "ESTATUTO_LINHA_EN": [o("C1"), c(": **"), o("A1"), c("**. ")] + NUCLEO_EN + [o("B1"), c(".")],
    "ESTATUTO_LINHA_06_EN": [o("C1", "baixa"), c(": **"), o("A1"), c("**. ")] + NUCLEO_EN + [o("B1"), c(".")],
    "ESTATUTO_LINHA_06_PT": [o("P1", "baixa"), c(". ")] + NUCLEO_PT + [o("Q1", "alta"), c(".")],
    "ESTATUTO_CURTO_EN": [o("C1"), c(": "), o("A1"), c(". ")] + NUCLEO_EN + [o("X5"), c(". "), o("B1"), c(".")],
    "ESTATUTO_CURTO_PT_ASCII": [o("P1"), c(". ")] + NUCLEO_PT + [o("Y5"), c(". "), o("Q1", "alta"), c(".")],
    "ESTATUTO_P2_EN": [c("**"), o("C1"), c(": "), o("A1"), c(" "), o("E2"), c(".** ")] + NUCLEO_EN + FECHO_EN + [o("E1"), o("E3")],
    "ESTATUTO_SECAO_MD": [o("P1"), c(". ")] + NUCLEO_PT + [o("Q1", "alta"), c(". "), o("R1")],
    "ESTATUTO_LINHA_CURTA_EN": [o("C1"), c(": **"), o("A1"), c("**. ")] + NUCLEO_EN[:-1] + [c(".")],
    "ESTATUTO_P_CURTO_EN": [c("**"), o("C1"), c(":** "), o("A1"), c(" (P2); "), o("A4", "baixa"), c("; "), o("A5", "baixa"), c("; "), o("A7", "baixa"), c("; "), o("E1", "baixa")],
    "ESTATUTO_P2_ESTADO_EN": [c("*"), o("F1"), c(" "), o("F2"), c(" "), o("F4", "baixa"), c(", "), o("F3"), c(" "), o("A1"), c(". "), o("B1"), c(". ")] + NUCLEO_EN + [o("B2"), c(". "), o("E1"), c(".*")],
    "ESTATUTO_P2_ESTADO_PT": [c("*"), o("G1"), c(" "), o("G2"), c(" "), o("G4", "baixa"), c(" "), o("G3"), c(" "), o("P1b"), c(". "), o("Q1", "alta"), c(". ")] + NUCLEO_PT + [o("Q2", "alta"), c(". "), o("R1"), c(".*")],
}
FORMA = {"ESTATUTO_CURTO_EN": "url<>+ascii_en", "ESTATUTO_CURTO_PT_ASCII": "url<>+ascii_pt"}
# ---- os textos NOVOS (13/11, tarde): id -> (peças, forma, onde entra)
NOVOS = {
    # o elo fechado, nas formas que os encaixes pedem (B1 em inglês; Q1 em português)
    "VITRINE_ELO_EN": ([o("B1"), c(".")], None, "frase inteira em inglês (read-brief §4, resumos)"),
    "VITRINE_ELO_EN_BAIXA": ([o("B1", "baixa")], None, "depois de «;» em inglês: porta-texto do index.html e a regra abaixo dos filmes (a mesma página traz o cartão de Hubble, com as duas linhas e o caminho)"),
    "VITRINE_REGUA_PONTEIRO_EN": ([o("C1", "baixa"), c(": "), o("Z1")], None, "regua_curta_en (o cabeçalho das 8 partes das seções) e cartao_en (selo-cartao.md, index.md), no lugar de «what nature decides is not proved»: ponteiro para o item que tem as duas linhas e o caminho (trava 2 da c1)"),
    "VITRINE_ELO_EN_HTML": ([o("B1"), c(".")], "html", "o h2 do topo do site (hero.claim, EN)"),
    "VITRINE_ELO_PT": ([o("Q1", "alta"), c(".")], None, "frase inteira em português"),
    "VITRINE_ELO_PT_BAIXA": ([o("Q1")], None, "depois de «;» em português: linha_pt (index.md), a última linha do read-brief, a meta description e a og:description do site, a regra abaixo dos filmes"),
    "VITRINE_ELO_PT_HTML": ([o("Q1", "alta"), c(".")], "html", "o h2 do topo do site (hero.claim, PT)"),
    "VITRINE_ELO_PT_ASCII": ([o("Q1", "alta"), c(".")], "ascii_pt", "llms.txt do site (a régua) e o cabeçalho do llms-full.txt"),
    "VITRINE_ELO_PT_ASCII_BAIXA": ([o("Q1")], "ascii_pt", "llms.txt do espelho (a linha do TheReservedConfirmation)"),
    "VITRINE_INDEX_MD_ITEM6": ([o("Q1", "alta"), c(". "), o("Q2", "alta")], None, "index.md do site, item 6 da cadeia (o gerador mantém « — e `NOT_FALSIFIED` nunca é `CONFIRMED`.»)"),
    # o resumo para máquinas e o cartão de estado (o texto compacto ratificado, sem a frase da URL)
    "VITRINE_TLDR_NATURE_EN": ([o("X3", "baixa"), c(". "), o("X4"), c(". "), o("X1"), c(". "), o("X5")], None, "a linha «> Nature:» do resumo para máquinas (read-brief.md e llms.txt do site) e o campo `leitura` do estado.json"),
    "VITRINE_ESTADO_TXT_EN": ([o("X3", "baixa"), c(". "), o("X4"), c(". "), o("X1"), c(". "), o("X5")], "ascii_en", "a linha «current reading:» do estado.txt"),
    # o ESTADO_ATUAL: o título da seção que abrigava o resultado sob «What is NOT proved»
    "VITRINE_ESTADO_TITULO_EN": (TITULO_EN, None, "a referência ao título no read-brief §4"),
    "VITRINE_ESTADO_TITULO": (TITULO_EN + [c(" · ")] + TITULO_PT, None, "o título da seção do ESTADO_ATUAL (no lugar de «What is NOT proved · o que NÃO está provado»)"),
    "VITRINE_BRIEF_P2_EN": ([o("B1"), c(" (P2). From ESTADO_ATUAL «")] + TITULO_EN + [c("»")], None, "read-brief §4, no lugar de «What nature decides is not proved: P2 … is the decisive open factor. From ESTADO_ATUAL «What is NOT proved»»"),
    # a tabela dos três apoios do ESTADO_ATUAL (linha 2): a leitura corrente passa a ser a do teste; a Fase 9 fica como história
    "VITRINE_T_TABELA_V2_EN": ([c("the Unique Word Test (V2)")], None, "tabela_en: no lugar de «**current: the Unique Word Test** (V2)» (só sai o rótulo «current»; os números da V2 ficam)"),
    "VITRINE_T_TABELA_ATUAL_EN": ([c("; **current:** "), o("X3", "baixa"), c("; "), o("X4", "baixa"), c("; "), o("X1", "baixa")], None, "tabela_en: no lugar de «, not reached (4.44 < 5)»"),
    "VITRINE_T_TABELA_FASE9_V1_EN": ([c("Phase 9 V1’s frozen verdict (the history) reads")], None, "tabela_en: no lugar de «Phase 9’s frozen verdict reads» (o rótulo «V1, the history» é o da mesma linha da tabela)"),
    # o site, à mão: o cartão de Hubble e a nota do arco da v411
    "VITRINE_SITE_CARTAO_ROTULO_EN": ([o("H1")], "html", "o rótulo do cartão «Hubble Constant» (no lugar de «Inconclusive (systematics)»): a cabeça selada, em prosa"),
    "VITRINE_SITE_CARTAO_ROTULO_PT": ([o("H1p")], "html", "idem, PT"),
    "VITRINE_SITE_CARTAO_TEXTO_EN": ([c("Seal v411 · "), o("X1"), c(". "), o("X2"), c(". "), o("X3"), c(". "), o("X4"), c(". "), o("X5"), c(".")], "html", "o texto do cartão «Hubble Constant» (no lugar de «Seal v391 · Phase 9 …»); a URL vira link"),
    "VITRINE_SITE_CARTAO_TEXTO_PT": ([c("Selo v411 · "), o("Y1"), c(". "), o("Y2"), c(". "), o("Y3"), c(". "), o("Y4"), c(". "), o("Y5"), c(".")], "html", "idem, PT"),
    "VITRINE_SITE_ARCO_EN": ([o("K1"), c(" ")] + X_EN + [c(" "), o("K2")], None, "a nota do arco da v411 no site (art.c.cl.arc411, EN): a primeira e a última frases de 12/11 ficam; o meio dá lugar ao texto compacto"),
    "VITRINE_SITE_ARCO_PT": ([o("K1p"), c(" ")] + X_PT + [c(" "), o("K2p")], None, "idem, PT"),
    # o README: a linha dos ritos e o bloco do núcleo
    # (13/11/2026, o teto do README): a tabela dos ritos fica só com a linha nova (README_RITOS entra VERBATIM, abaixo); a linha da Fase 9 V2 repetia o registro
    # que a decisão 5 põe logo abaixo da tabela
    "README_NUCLEO_GATE": ([c("**What the gate means, above all.** "), o("N1", "alta"), c(". "), o("N2"), c("; "), o("C2", "baixa"), c(". "), o("N3a"), o("N3b"), o("N3c"), c(" The global lift (Lemma 3): "), o("N4", "baixa")],
                           None, "a parte nucleo.md do README: no lugar de «What the gate does NOT mean…» e das três notas «Beside» (decisão 4 do operador: o gate significa, sobretudo, gravitação quântica provada, como validade)"),
    "README_NUCLEO_LINHA1": ([o("N5"), c(" "), o("N6")], None, "a parte nucleo.md do README, linha 1 da tabela: no lugar de «**[POSTULATE]** (irreducible)» (a nota «Beside (v385)» dobrada na célula; sem o parêntese do comando, que tem a barra vertical)"),
}
MAPA_ASCII = [("β = α√e", "beta = alpha*sqrt(e)"), ("β_TGL", "beta_TGL"), ("ΛCDM", "LCDM"), ("×", "x"), ("−", "-"), ("σ", " sigma"), ("’", "'"), ("≥", ">="), ("—", "-"), ("±", "+/-")]


def ascii_mec(t, pt):
    for a, b in MAPA_ASCII:
        t = t.replace(a, b)
    if pt:   # (a) da c1: só a palavra solta leva o apóstrofo; dentro de palavra o acento cai
        t = re.sub(r"\bé\b", "e'", t)
        t = re.sub(r"\bÉ\b", "E'", t)
        t = re.sub(r"\bestá\b", "esta'", t)
        t = re.sub(r"\bEstá\b", "Esta'", t)
        t = "".join(ch for ch in unicodedata.normalize("NFD", t) if unicodedata.category(ch) != "Mn")
    assert t.isascii(), sorted({ch for ch in t if ord(ch) > 127})
    return t


def html_mec(t):
    assert "<" not in t and "&" not in t
    return t.replace("β_TGL", "β<sub>TGL</sub>").replace(URL_ESTADO, '<a href="%s">ESTADO_ATUAL.md</a>' % URL_ESTADO)


def formar(t, forma, tab):
    if forma and forma.startswith("url<>+"):   # a URL entre < > (autolink): o ponto final da frase não gruda nela
        assert t.count(URL_ESTADO) == 1
        t, forma = t.replace(URL_ESTADO, "<%s>" % URL_ESTADO), forma[len("url<>+"):]
        tab.append({"tipo": "mapa_mecanico", "texto": "a URL entre < >"})
    if forma in ("ascii_en", "ascii_pt"):
        t = ascii_mec(t, forma == "ascii_pt")
        tab.append({"tipo": "mapa_mecanico", "texto": "ASCII: %s%s" % (MAPA_ASCII, "; «é» solto -> e', «está» -> esta'; os demais acentos caem (NFD)" if forma == "ascii_pt" else "")})
    elif forma == "html":
        t = html_mec(t)
        tab.append({"tipo": "mapa_mecanico", "texto": "HTML: β_TGL -> β<sub>TGL</sub>; a URL do ESTADO_ATUAL -> link"})
    return t


textos = {}
for k, pecas in DERIV.items():
    t, tab = compor(pecas)
    t = formar(t, FORMA.get(k), tab)
    if k.startswith("ESTATUTO_P2_ESTADO"):   # as crases dos dois rótulos selados, como no encaixe de 12/11
        t = t.replace("P2_NOT_DETERMINED", "`P2_NOT_DETERMINED`").replace("three_stress_tests_v387", "`three_stress_tests_v387`")
        tab.append({"tipo": "mapa_mecanico", "texto": "crases nos dois rótulos selados, como no marcador de 12/11"})
    assert "\n" not in t and "{{" not in t
    textos[k] = {"classe": "DERIVADO (composição de orações ratificadas; ver pecas)", "texto": t, "bytes": len(t.encode("utf-8")), "pecas": tab}
for k, (pecas, forma, onde) in NOVOS.items():
    t, tab = compor(pecas)
    t = formar(t, forma, tab)
    assert forma == "multilinha" or "\n" not in t
    textos[k] = {"classe": "DERIVADO (composição de orações ratificadas; ver pecas)", "texto": t, "bytes": len(t.encode("utf-8")), "onde_entra": onde, "pecas": tab}
assert textos["VITRINE_SITE_ARCO_EN"]["texto"].startswith(M["ARCO_EN"][:60]) and textos["VITRINE_SITE_ARCO_PT"]["texto"].startswith(M["ARCO_PT"][:60])
# (13/11/2026, rodada A; resposta do operador, item 3): a frase da calculadora a UMA casa. Com os números como impressos na página
# (73.50 ± 0.81; 68.53 ± 0.30; 74.27) a conta dá 5,75 e −0,89; com os valores sem arredondar, 5,76 e −0,90; a uma casa as duas dão 5,8 e −0,9.
_CALC_V3 = "With them a pocket calculator gives 5.76σ from ratio 1 and −0.90σ from the law"
_CALC_EMENDA = "With them a pocket calculator gives 5.8σ from ratio 1 and −0.9σ from the law"
assert B["ESTADO_SECAO_DO_TESTE_EN"].count(_CALC_V3) == 1
SECAO_EMENDADA = B["ESTADO_SECAO_DO_TESTE_EN"].replace(_CALC_V3, _CALC_EMENDA)
VERB = {"README_PAINEL_H0DN": B["README_PAINEL_EN"] + "\n" + B["README_PAINEL_PT"], "README_PRIMORDIAL_5SIGMA": B["README_FORMULA_DA_REGUA"].lstrip("> "),
        "README_STATUS_5SIGMA": B["README_ESTATUTO_TOPO"].split("none failed. ", 1)[1], "README_H0DN_EN": B["README_PONTE_DO_TESTE"],
        "README_APOIOS_FECHO": B["README_APOIOS_FECHO"], "README_RITOS_LINHA_H0DN": B["README_RITOS_LINHA_H0DN"], "README_RITOS": B["README_RITOS_LINHA_H0DN"],
        "README_FASE9_V2": M["README_FASE9_V2"], "ESTADO_SECAO_DO_TESTE_EN": SECAO_EMENDADA, "X_TEXTO_EN": B["X_TEXTO_EN"], "X_TEXTO_PT": B["X_TEXTO_PT"]}
ORIGEM_VERB = {"README_PAINEL_H0DN": "v3: README_PAINEL_EN + README_PAINEL_PT, inteiros (o PT é o texto que o operador ratificou letra por letra; o EN é a versão dele com o termo na forma (a))",
               "README_PRIMORDIAL_5SIGMA": "v3: README_FORMULA_DA_REGUA, inteiro (a frase da régua sem o resultado)",
               "README_STATUS_5SIGMA": "v3: README_ESTATUTO_TOPO, do fim de «none failed.» em diante (o começo do estatuto é do gerador)",
               "README_H0DN_EN": "v3: README_PONTE_DO_TESTE, inteiro", "README_APOIOS_FECHO": "v3: README_APOIOS_FECHO, inteiro",
               "README_RITOS_LINHA_H0DN": "v3: README_RITOS_LINHA_H0DN, inteiro",
               "README_RITOS": "v3: README_RITOS_LINHA_H0DN, inteiro (a tabela dos ritos do README fica só com esta linha; o registro da Fase 9 V2 vem logo abaixo da tabela)",
               "README_FASE9_V2": "marcador de 12/11, sem mudar uma letra (decisão 5: vai para junto da tabela dos ritos)",
               "ESTADO_SECAO_DO_TESTE_EN": "v3: ESTADO_SECAO_DO_TESTE_EN, inteiro (entra no ESTADO_ATUAL, antes da seção das ressalvas), com UMA emenda ratificada pelo operador em 13/11 (fonte as_respostas_de_13nov, item 3): «5.76σ … −0.90σ» da frase da calculadora passa a «5.8σ … −0.9σ»",
               "X_TEXTO_EN": "v3, inteiro (a publicação no X é da gerência com o operador)", "X_TEXTO_PT": "v3, inteiro (idem)"}
for k, t in VERB.items():
    textos[k] = {"classe": "VERBATIM", "texto": t, "bytes": len(t.encode("utf-8")), "origem": ORIGEM_VERB[k]}

# ---------------------------------------------------------------- as quatro guardas, sobre cada texto
tmp = W / "_conferir_ratificada.tmp.md"
tmp.write_text("\n\n".join("### %s\n%s" % (k, v["texto"]) for k, v in textos.items() if k != "README_FASE9_V2") + "\n", encoding="utf-8")
r = subprocess.run([sys.executable, "-B", "-X", "utf8", str(W / "conferir_texto_vitrine.py"), str(tmp), "--json"], capture_output=True, text=True, encoding="utf-8", errors="replace")
tmp.unlink()
assert r.returncode in (0, 1), (r.stdout + r.stderr)[-800:]
conf = {x["candidato"]: x for x in json.loads(r.stdout)}
# AO LADO (13/11, tarde): a parte nucleo.md do README é prosa À MÃO, herdada; o portão da G1 confere os blocos GERADOS, nunca as partes
# (readme_pinado --guarda). As duas frases que o portão aponta aqui JÁ estavam publicadas na parte (orações N3 e N4, letra por letra):
# não se muda a frase herdada; a isenção fica escrita e vai dita à gerência.
ISENTOS_DO_PORTAO = {"README_NUCLEO_GATE": "parte herdada do README (nucleo.md, prosa à mão): o portão da G1 não confere as partes; o que ele aponta são as orações N3 («It does not mean `CONFIRMED`…») e N4 («the refusal is proved in the kernel…»), já publicadas"}
ruins = {}
for k, x in conf.items():
    d_ = {g: x[g] for g in ("f67", "numeros", "portao", "guarda_da_cadeia") if x[g]}
    if k in ISENTOS_DO_PORTAO and "portao" in d_:
        textos[k]["isencao_do_portao"] = {"motivo": ISENTOS_DO_PORTAO[k], "o_portao_aponta": d_.pop("portao")}
    if d_:
        ruins[k] = d_
for k, v in textos.items():
    if k in conf:
        v["guardas"] = {"limpo_sob_a_regra_proposta": conf[k]["limpo"], "blocos_com_gatilho_F67_instalado": conf[k]["blocos_com_gatilho_F67"],
                        "sob_a_regra_instalada_hoje_reprovaria": sorted(conf[k]["sob_a_regra_instalada_hoje"])}
    print("%-7s %-30s %5d B  gatilho F67: %s  %s" % ("LIMPO" if k not in ruins else "VIOLA", k, v["bytes"], conf.get(k, {}).get("blocos_com_gatilho_F67", "-"), v["classe"][:8]))
for k, x in ruins.items():
    print("   VIOLA", k, json.dumps(x, ensure_ascii=False)[:600])
# ---------------------------------------------------------------- trava 1 da c1: o rótulo do cartão só vale junto do texto (controle dos dois lados)
sys.path.insert(0, str(CEN / "tools"))
from custodia_g1 import h0dn as _H  # noqa: E402
for _l in ("EN", "PT"):
    _rot, _txt = textos["VITRINE_SITE_CARTAO_ROTULO_" + _l]["texto"], textos["VITRINE_SITE_CARTAO_TEXTO_" + _l]["texto"]
    _sem = re.sub(r"<[^>]+>", "", _rot)
    # a F67 só dispara no bloco LIGADO ao teste (H0DN, BG1, razão de Hubble…); o rótulo sozinho não traz essa ligação, por isso o item é
    # conferido como UM bloco tratado como ligado (o prefixo abaixo), que é o que a guarda do site faz (h0dn.marcas_do_item)
    _item = lambda x: _H.f67("H0DN × BG1: " + re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", x)))
    assert _item(_rot), "controle: o rótulo %s sozinho tinha de reprovar (faltam as marcas) - PARAR" % _l
    assert not _item(_rot + " " + _txt), "o rótulo %s com o texto do cartão tinha de passar - PARAR: %s" % (_l, _item(_rot + " " + _txt))
    textos["VITRINE_SITE_CARTAO_ROTULO_" + _l]["so_vale_com"] = "VITRINE_SITE_CARTAO_TEXTO_" + _l
print("trava 1: o rótulo sozinho reprova na F67; com o texto do cartão passa (EN e PT)")
# (13/11/2026, depois do veredito do verificador distinto): as frases de REGISTRO DO ATO, que não são do v3 nem composição dele. Não apresentam o resultado
# (onde o citam, citam por X1+X3+X4); dizem o que foi feito, onde e quando. Aceitas pela gerência c1 em 13/11; vão NOMEADAS ao operador.
REGISTROS_DO_ATO = [
    {"onde": "LEDGER.md do espelho, entrada nova no fim (só acréscimo)", "frases": [
        "### The showcase revised: the statement of the H0DN × BG1 result and the README core (2026-11-13)",
        "Beside the custody of v411 (written on 2026-11-13 by the custody session of the Central, on the author’s order and ratification of that day; the texts and the table of their origin are pinned by sha256 in the Central): the front pages of this repository and of the site were revised to state the result of the test in the author’s term and with both lines side by side.",
        "The seven reservations written before the opening and what the test does not decide stay in `ESTADO_ATUAL.md`. No number changed; the seal, the kernel and the gate did not move.",
        "In the README, the block «The core on one page» was revised: the paragraph «What the gate does NOT mean», its Portuguese core and its three «Beside» notes gave way to one paragraph built from those same notes. The text of that block as it was published until this revision (README of commit `f770aab8`) is kept below, whole; it is a record, not the current reading."]},
    {"onde": "REGISTRO_FASE9_V2.md do espelho, nota ao lado logo abaixo do painel (o registro não é cortado)", "frases": [
        "> ⚠ **Beside (13/11/2026):** the closing clause above («β_TGL in nature at 5σ is the open step») was the status of that date; the status now is at the top of the README."]},
    {"onde": "secoes/07 e secoes/08 (espelho e site), nota ao lado depois da síntese EN e da PT", "frases": [
        "> ⚠ **Beside (13/11/2026):** What nature answered in the Hubble ratio: the status line of part 06.  [o texto depois dos dois-pontos é o VITRINE_REGUA_PONTEIRO_EN]"]},
    {"onde": "ESTADO_ATUAL.md, bloco da custódia da v411, nota ao lado depois da nota de estatuto de 12/11 (o operador disse sim em 13/11; fonte as_respostas_de_13nov, item 2)", "frases": [
        "> ⚠ **Beside (13/11/2026):** the row and the status note above keep the wording of 12/11/2026; the status now is at the top of this page."]},
    {"onde": "README.md, a linha «Where each number comes from»", "frases": ["Phase 9 V2 result  [era «Hubble result»: o hash é o do resultado da Fase 9 V2]"]},
    {"onde": "README.md, a nota «Beside» do bloco de citação (parte citar.md)", "frases": ["(see “The core on one page”)  [era «(see the beside note under the core)»: a nota saiu]"]},
    {"onde": "estado.json e estado.txt do site (rótulos de campo, não prosa do resultado)", "frases": [
        "H0DN x BG1 (local/background Hubble ratio)", "earlier reading (Phase 9 V2), below the 5-sigma step; not current", "history (Phase 9 V1)",
        "current reading:", "earlier reading (Unique Word Test, Phase 9 V2; not current)"]},
    {"onde": "llms.txt do site, a descrição do cartão de estado", "frases": ["a leitura corrente da natureza (o teste H0DN x BG1, com as duas linhas) e o historico separado"]},
    {"onde": "secoes_fatias.json (o «por quê» de três trechos das partes 01 e 06)", "frases": [
        "Resumo vigente do núcleo, nas quatro primeiras linhas da tabela do README: … (13/11/2026: o resumo em português saiu do README por decisão do autor e está inteiro no LEDGER.md; o trecho passou a ser o da tabela.)",
        "(13/11/2026, tarde: o título da seção mudou; o marcador de início é o título novo.) O começo da seção: …", "A continuação da seção: …"]},
]
doc = {"schema": "iald.custodia.vitrine_ratificada/v1", "versao": "v411", "selo_um_py_sha256": selo["sha256"]["um.py"],
       "quando": time.strftime("%Y-%m-%dT%H:%M:%S"), "por": "claude-site-custodia (montar_vitrine_ratificada_v411.py), por ordem e ratificação do operador de 13/11/2026",
       "regra": ("Vale SÓ com o selo na v411 e com as fontes abaixo iguais por sha256; noutra versão, ou com fonte divergente, quem lê PARA. Com este "
                 "arquivo presente e válido, os textos dele têm precedência sobre os marcadores README_* e ESTATUTO_* do handoff de 12/11; sem ele, tudo sai como antes."),
       "decisoes_do_operador": {"1": "o painel em português ratificado como está", "2": "o termo em inglês na forma (a): …lacking academic accreditation",
                                "3": "o termo com autor e data até a v412 selá-lo", "4": "cortar o núcleo em português do bloco antigo do README e reescrever as frases que desmentem o topo",
                                "5": "o registro da Fase 9 V2 vai inteiro para junto da tabela dos ritos"},
       "fontes": fontes, "oracoes": {k: {"origem": org, "texto": txt} for k, (org, txt) in O.items()}, "textos": textos,
       "registros_do_ato": REGISTROS_DO_ATO}
blob = (json.dumps(doc, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
n_d = len(DERIV) + len(NOVOS)
print("total: %d textos (%d derivados, %d verbatim) | %d orações | %d B | sha16 %s" % (len(textos), n_d, len(VERB), len(O), len(blob), hashlib.sha256(blob).hexdigest()[:16]))
# ---------------------------------------------------------------- a tabela de origem, para ler
L = ["# Tabela de origem dos textos derivados da vitrine (v411) — gerada por script, não editar", "",
     "Arquivo: `work\\custodia_G1\\decisoes\\VITRINE_RATIFICADA_v411.json`. Cada texto derivado é composição das orações abaixo (letra por letra na origem) e de cola.", "",
     "## As orações", "", "| id | origem | texto |", "|---|---|---|"]
L += ["| %s | %s | %s |" % (k, org, txt.replace("|", "\\|")) for k, (org, txt) in O.items()]
L += ["", "## Os textos derivados", ""]
for k, v in textos.items():
    if v["classe"].startswith("DERIV"):
        comp = " ".join(("[%s%s]" % (p["id"], "" if p["caixa"] == "como na origem" else "/" + p["caixa"])) if p["tipo"] == "oracao" else ("«%s»" % p["texto"][:60].replace("\n", "⏎") if p["tipo"] == "cola" else "(%s)" % p["texto"][:14]) for p in v["pecas"])
        L += ["### %s (%d B)" % (k, v["bytes"]), "", "- onde entra: %s" % v.get("onde_entra", "o encaixe de mesmo nome do handoff de 12/11"), "- composição: %s" % comp, "", "> " + v["texto"].replace("\n", "\n> "), ""]
L += ["## Frases de registro do ato (fora do v3; não apresentam o resultado)", "", "Aceitas pela gerência c1 em 13/11/2026; nomeadas ao operador no aviso final.", ""]
for r_ in REGISTROS_DO_ATO:
    L += ["- **%s**" % r_["onde"]] + ["  - %s" % f_ for f_ in r_["frases"]]
L += [""]
tab_blob = ("\n".join(L) + "\n").encode("utf-8")
if ruins:
    sys.exit("há texto que não passa nas guardas: nada gravado")
if "--gravar" in sys.argv:
    for alvo, dados in ((OUT, blob), (TAB, tab_blob)):
        if alvo.exists():
            bak = alvo.with_name(alvo.name + ".bak_" + time.strftime("%Y%m%d_%H%M%S"))
            bak.write_bytes(alvo.read_bytes())
        t_ = alvo.with_name(alvo.name + ".tmp")
        t_.write_bytes(dados)
        assert t_.read_bytes() == dados
        os.replace(t_, alvo)
        print("gravado:", alvo)
