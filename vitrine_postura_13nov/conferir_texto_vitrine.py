# -*- coding: utf-8 -*-
"""Confere textos CANDIDATOS da vitrine contra as guardas da casa, sem gravar nada (13/11/2026, claude-site-custodia). Só leitura.
Entrada: um arquivo .md em que cada candidato começa numa linha «### <nome>» e vai até o próximo «### » (o que vier antes do primeiro
é ignorado). Para cada candidato roda, sobre o texto inteiro (as guardas partem por bloco sozinhas):
  1. a F67 da G1 (tools/custodia_g1/h0dn.py; a mesma string da cadeia) e se o GATILHO casa;
  2. os números da prosa contra o registro selado h0dn_bg1_v411 do core (h0dn.conferir_bloco: arredondamento, sinal, cabeça, σ inteiro)
     e, à parte, os valores em km/s/Mpc contra values.lei_em_km_s_Mpc;
  3. o portão de textos da G1 (textos.portao: CONFIRMED só na fórmula; «proved» com estatuto na frase; pós-dição; hash desconhecido);
  4. a guarda de frases da cadeia da v411 (work/cadeia_de_selo/v411/guarda_frases_v411.violacoes: F60 a F67 e as herdadas).

AO LADO (13/11/2026, mais tarde; de acordo da gerência c1) — A REGRA PROPOSTA DO TERMO. O operador fixou o termo do estatuto do resultado
(verbatim work\\cunhagens_13out\\OPERADOR_13nov_o_termo_e_descoberta_autoevidente_…, sha16 9e637085557d08a8). As guardas instaladas ainda
não o conhecem: a F65 da cadeia reprova «descoberta/discovery» e a F67 pede «validade, não creditação». A regra que a errata dos textos
vai instalar (G1) e que a cadeia leva para a v412 é simulada AQUI, escrita, nunca em silêncio:
  - a FRASE EXATA do termo (PT, lida do arquivo verbatim; EN só como PROPOSTA da gerência, ainda não fixada pelo operador) é exceção da
    F65 e satisfaz a marca da creditação da F67; «descoberta»/«discovery» FORA da frase exata seguem reprovando;
  - cada candidato sai com as duas leituras: sob a regra PROPOSTA (a que decide «LIMPO») e sob a regra INSTALADA hoje (informativa).
Os controles da regra proposta rodam antes de tudo; se um falhar, o conferidor PARA (código 2).
Saída: uma linha por candidato e por guarda; código 1 se houver violação sob a regra proposta. Uso: python -B -X utf8 <este> <arquivo.md> [--json]"""
import json, re, sys
from pathlib import Path

CEN = Path(r"C:\IALD\Central de Patentes")
NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós")
sys.path.insert(0, str(CEN / "tools"))
sys.path.insert(0, str(CEN / "work" / "cadeia_de_selo" / "v411"))
from custodia_g1 import h0dn, textos  # noqa: E402
import guarda_frases_v411 as GF  # noqa: E402  (com argumento de arquivo o módulo não grava nada; aqui só se importa a função)

core = json.loads((NOS / "um_absoluto.json").read_text(encoding="utf-8"))["core"]
nome_reg, reg = h0dn.registro_aberto(core)
V = h0dn.valores(reg)
AC = h0dn.acervo(core)
LEI = reg["values"]["lei_em_km_s_Mpc"]
KMS = {k: v for k, v in LEI.items() if isinstance(v, (int, float))}
selo = json.loads((NOS / "um_absoluto_selo.json").read_text(encoding="utf-8"))
CONH = {selo["sha256"]["um.py"], selo["sha256"]["um.py"][:16]}

# ------------------------------------------------------------------ o termo do operador (lido do arquivo; nunca digitado)
_VERB = (CEN / "work" / "cunhagens_13out" /
         "OPERADOR_13nov_o_termo_e_descoberta_autoevidente_em_dados_publicos_carente_de_creditacao_academica_verbatim.txt").read_text(encoding="utf-8").strip()
assert _VERB.startswith("o termo é "), "a fala do termo não começa como esperado - PARAR"
TERMO_PT = _VERB[len("o termo é "):]
TERMO_EN_PROPOSTA = "self-evident discovery in public data, lacking academic accreditation"   # proposta da gerência c1 (13/11); o operador ainda não a fixou
import unicodedata as _ud


def _cls(ch):
    """a letra acentuada casa também a sua forma sem acento (a frase exata do termo, transliterada para ASCII, é a mesma frase)"""
    base = "".join(x for x in _ud.normalize("NFD", ch) if _ud.category(x) != "Mn")
    return "[%s%s]" % (ch, base) if base != ch else re.escape(ch)


_RX_PT = re.compile("[%s%s]" % (TERMO_PT[0].lower(), TERMO_PT[0].upper()) + "".join(_cls(ch) for ch in TERMO_PT[1:]))
_RX_EN = re.compile("[sS]" + re.escape(TERMO_EN_PROPOSTA[1:]))


def sob_a_regra_proposta(txt):
    """O texto como a regra PROPOSTA o lê: a frase exata do termo vira um sinal neutro que carrega a marca da creditação."""
    t = _RX_PT.sub("‹termo do operador› (validade, não creditação)", txt)
    return _RX_EN.sub("‹the operator’s term› (validity, not creditation)", t)


def kms(texto):
    """decimais de 2 casas entre 60 e 80 (km/s/Mpc) que não são o arredondamento de nenhum valor de values.lei_em_km_s_Mpc"""
    out = []
    for m in re.finditer(r"(?<![\d.,])(\d{2})[.,](\d{2})(?![\d])", texto):
        x = float(m.group(1) + "." + m.group(2))
        if 60 <= x <= 80 and not any(abs(round(v, 2) - x) < 1e-9 for v in KMS.values()):
            out.append("%s não é arredondamento de nenhum valor de lei_em_km_s_Mpc %s" % (m.group(0), {k: round(v, 2) for k, v in KMS.items()}))
    return out


def guardas(txt):
    return {"f67": [x[0] for x in h0dn.f67(txt)],
            "portao": textos.portao(txt, CONH, rotulo="c"),
            "guarda_da_cadeia": [list(x) for x in GF.violacoes(txt)][:8]}


# ------------------------------------------------------------------ os controles da regra proposta (fail-closed)
_B = ("O teste H0DN × BG1: sob o modelo de erros publicado, o primário fica a 6,11σ contra o nulo e a −0,61σ da lei K; ao lado, as Cefeidas livres "
      "ficam a 4,38σ; β_TGL provado na natureza a 6σ: %s; retrodição sem ajuste, teste não cego.")
_E = ("The H0DN × BG1 test: under the published error model the primary stands 6.11σ against the null and −0.61σ from the K law; beside it, free "
      "Cepheids give 4.38σ; β_TGL proved in nature at 6σ: %s; a retrodiction without fit; the test is not blind.")
_tem = lambda g, regra: any(regra in str(x) for k in g for x in g[k])
CONTROLES = [
    ("PT: o termo exato no lugar da marca passa sob a regra proposta", not any(guardas(sob_a_regra_proposta(_B % TERMO_PT)).values())),
    ("PT: e REPROVA sob a regra instalada (F67 e F65), como medido", _tem(guardas(_B % TERMO_PT), "validade_nao_creditacao") and _tem(guardas(_B % TERMO_PT), "F65_")),
    ("EN (proposta): o termo exato passa sob a regra proposta", not any(guardas(sob_a_regra_proposta(_E % ("a " + TERMO_EN_PROPOSTA))).values())),
    ("PT: «descoberta» fora do termo segue reprovando (F65)", _tem(guardas(sob_a_regra_proposta("o teste é uma descoberta; validade, não creditação")), "F65_")),
    ("EN: «discovery» fora do termo segue reprovando (F65)", _tem(guardas(sob_a_regra_proposta("the test is a discovery; validity, not creditation")), "F65_")),
    ("PT: o termo sem acento (ASCII) é a mesma frase e passa sob a regra proposta", not any(guardas(sob_a_regra_proposta(_B % "descoberta autoevidente em dados publicos, carente de creditacao academica")).values())),
    ("PT: o termo com uma palavra trocada não é exceção (F65)", _tem(guardas(sob_a_regra_proposta(_B % TERMO_PT.replace("autoevidente", "evidente"))), "F65_")),
    ("PT: o termo cortado antes de «carente…» não é exceção (F65)", _tem(guardas(sob_a_regra_proposta(_B % TERMO_PT.split(",")[0])), "F65_")),
    ("PT: sem o termo e sem a marca, a F67 reprova sob a regra proposta", _tem(guardas(sob_a_regra_proposta(_B % "lido no dado")), "validade_nao_creditacao")),
    ("EN: «lacking academic accreditation» solto NÃO satisfaz a marca", _tem(guardas(sob_a_regra_proposta(_E % "lacking academic accreditation")), "validade_nao_creditacao")),
]
if not all(c for _, c in CONTROLES):
    for n, c in CONTROLES:
        print("  %s controle: %s" % ("ok   " if c else "FALHA", n))
    sys.exit(2)

src = Path(sys.argv[1]).read_text(encoding="utf-8")
cands = re.findall(r"(?ms)^### ([^\n]+)\n(.*?)(?=^### |\Z)", src)
assert cands, "nenhum candidato («### nome») no arquivo"
res, ruim = [], False
for nome, txt in cands:
    txt = txt.strip("\n")
    prop = sob_a_regra_proposta(txt)
    gat = [b for b in h0dn.blocos(txt) if re.search(h0dn._GATILHO, b, re.I) and re.search(h0dn._LIGADO, b, re.I)]
    r = {"candidato": nome.strip(), "bytes": len(txt.encode("utf-8")), "blocos": len(h0dn.blocos(txt)), "blocos_com_gatilho_F67": len(gat),
         "usa_o_termo": {"pt": len(_RX_PT.findall(txt)), "en_proposta": len(_RX_EN.findall(txt))},
         "numeros": [x for x in h0dn.conferir_bloco(prop, V, "c", acervo=AC) if "F67_" not in x] + kms(txt)}
    r.update(guardas(prop))
    r["sob_a_regra_instalada_hoje"] = {k: v for k, v in guardas(txt).items() if v}
    r["limpo"] = not (r["f67"] or r["numeros"] or r["portao"] or r["guarda_da_cadeia"])
    ruim |= not r["limpo"]
    res.append(r)
if "--json" in sys.argv:
    print(json.dumps(res, ensure_ascii=False, indent=1))
else:
    print("controles da regra proposta do termo: %d/%d ok | termo PT lido do arquivo: «%s»" % (sum(c for _, c in CONTROLES), len(CONTROLES), TERMO_PT))
    for r in res:
        t = r["usa_o_termo"]
        print("%-7s %-40s %5d B | blocos %d (gatilho F67: %d) | termo PT %d, EN(prop.) %d%s" % (
            "LIMPO" if r["limpo"] else "VIOLA", r["candidato"][:40], r["bytes"], r["blocos"], r["blocos_com_gatilho_F67"], t["pt"], t["en_proposta"],
            "" if not r["sob_a_regra_instalada_hoje"] else " | hoje reprovaria: " + ",".join(sorted({str(x)[:3] if k != "guarda_da_cadeia" else str(x[0])[:3]
                                                                                                    for k, v in r["sob_a_regra_instalada_hoje"].items() for x in v}))))
        for k in ("f67", "numeros", "portao", "guarda_da_cadeia"):
            for x in r[k]:
                print("        %s: %s" % (k, str(x)[:230]))
sys.exit(1 if ruim else 0)
