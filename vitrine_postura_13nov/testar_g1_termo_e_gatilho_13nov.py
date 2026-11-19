# -*- coding: utf-8 -*-
"""Teste da errata da G1, parte 1 (h0dn.py: o gatilho e a marca da F67 aprendem a forma nova e o termo). 13/11/2026. Só leitura.
  1. PARIDADE: `_GATILHO_CADEIA`, `_LIGADO_CADEIA`, as cinco obrigações e o separador são as strings da cadeia da v411; o gatilho e o
     «ligado» da G1 são elas mais os acréscimos declarados, e nada mais;
  2. TÊM DE PASSAR: os 21 textos do arquivo ratificado; o termo PT com inicial maiúscula e sem acento; um X completo;
  3. TÊM DE REPROVAR, cada um com a marca certa: a forma nova sem a linha das Cefeidas com número; sem o modelo publicado; sem retrodição;
     sem «não cego»; sem o termo e sem «validade, não creditação»; o termo com palavra trocada, cortado, ou em inglês com «creditation»
     (a forma ratificada é «accreditation»);
  4. os 28 marcadores de 12/11: o mesmo veredito antes (backup) e depois;
  5. as superfícies publicadas hoje: os achados novos da F67 (antes × depois), listados.
Uso: python -X utf8 <este> <h0dn.py.bak_*_vitrine_termo>"""
import importlib.util, json, re, shutil, sys, tempfile
from pathlib import Path

CEN = Path(r"C:\IALD\Central de Patentes")
V411 = CEN / "work" / "cadeia_de_selo" / "v411"
NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós")
sys.path.insert(0, str(CEN / "tools"))
import custodia_g1.h0dn as h0dn  # noqa: E402

tmpd = Path(tempfile.mkdtemp())
shutil.copyfile(sys.argv[1], tmpd / "h0dn_antes.py")
shutil.copyfile(CEN / "tools" / "custodia_g1" / "h0dn_trechos_estatuto.json", tmpd / "h0dn_trechos_estatuto.json")
sp = importlib.util.spec_from_file_location("h0dn_antes", tmpd / "h0dn_antes.py")
antes = importlib.util.module_from_spec(sp); sp.loader.exec_module(antes)
ok = fal = 0


def caso(nome, cond, det=""):
    global ok, fal
    ok, fal = (ok + 1, fal) if cond else (ok, fal + 1)
    if not cond:
        print("  FALHA:", nome, str(det)[:300])


regras = lambda t: sorted({m for r, _ in h0dn.f67(t) for m in r.split(":", 1)[1].split(",")})
# 1. paridade
cad = (V411 / "runtime_h0dn_v411.py").read_text(encoding="utf-8")
ini = cad.index("gat_ = _re.search("); fim = cad.index("return out_", ini)
reg_cad = re.findall(r'_re\.search\(r"(.*?)", seg_', cad[ini:fim])
src = (CEN / "tools" / "custodia_g1" / "h0dn.py").read_text(encoding="utf-8")
i2 = src.index("def f67(texto):")
obr = re.findall(r're\.search\(r"(.*?)", seg', src[i2:src.index("return out", i2)])
caso("a cadeia tem 7 regex na F67", len(reg_cad) == 7, len(reg_cad))
caso("_GATILHO_CADEIA == o gatilho da cadeia", h0dn._GATILHO_CADEIA == reg_cad[0])
caso("_LIGADO_CADEIA == o «ligado» da cadeia", h0dn._LIGADO_CADEIA == reg_cad[1])
caso("as cinco obrigações são as strings da cadeia", obr == reg_cad[2:], (len(obr), [a == b for a, b in zip(obr, reg_cad[2:])]))
caso("o separador de blocos é o da cadeia", h0dn._BLOCOS == re.search(r'_re\.split\(r"(.*?)", s_\)', cad).group(1))
caso("_GATILHO = cadeia | G_RATIO | termo, e nada mais", h0dn._GATILHO == h0dn._GATILHO_CADEIA + "|" + h0dn._G_RATIO + "|" + h0dn._MARCA_TERMO)
caso("_LIGADO = cadeia | razão 1 | termo, e nada mais", h0dn._LIGADO == h0dn._LIGADO_CADEIA + r"|ratio\s+1|raz[ãa]o\s+1|" + h0dn._MARCA_TERMO)
# 2. têm de passar
rat = h0dn.vitrine_ratificada(CEN, "v411")
for k, v in rat["textos"].items():
    caso("ratificado passa: %s" % k, h0dn.f67(v["texto"]) == [], h0dn.f67(v["texto"])[:1])
T_PT, T_EN = "descoberta autoevidente em dados públicos, carente de creditação acadêmica", "a self-evident discovery in public data, lacking academic accreditation"
BASE_PT = "Teste H0DN × BG1, sob o modelo de erros publicado: 6,11σ da razão 1 (ΛCDM) e −0,61σ da lei; com as Cefeidas livres, 4,38σ e −0,81σ. Retrodição sem nada ajustado, declarada não cega. %s."
BASE_EN = "Test H0DN × BG1, under the published error model: 6.11σ from ratio 1 (ΛCDM) and −0.61σ from the law; with free Cepheids, 4.38σ and −0.81σ. A retrodiction with nothing fitted, declared not blind. %s."
caso("PT completo com o termo passa", regras(BASE_PT % T_PT) == [], regras(BASE_PT % T_PT))
caso("EN completo com o termo passa", regras(BASE_EN % T_EN) == [], regras(BASE_EN % T_EN))
caso("PT: o termo com inicial maiúscula passa", regras(BASE_PT % ("D" + T_PT[1:])) == [])
caso("PT: o termo sem acento passa", regras(BASE_PT % "descoberta autoevidente em dados publicos, carente de creditacao academica") == [])
caso("PT: com «validade, não creditação» no lugar do termo passa", regras(BASE_PT % "validade, não creditação") == [])
caso("o gatilho casa a forma nova (PT e EN, com negrito)", all(re.search(h0dn._G_RATIO, x, re.I) for x in ("6,11σ da razão 1", "**6.11σ** from ratio 1", "6.11 sigma against ratio 1", "6,11σ contra a razão 1")))
# 3. têm de reprovar
NEG = [("sem a linha das Cefeidas", BASE_EN.replace("; with free Cepheids, 4.38σ and −0.81σ", "") % T_EN, "cefeidas_livres_com_o_numero"),
       ("Cefeidas sem número", BASE_EN.replace("free Cepheids, 4.38σ and −0.81σ", "free Cepheids below 5") % T_EN, "cefeidas_livres_com_o_numero"),
       ("sem o modelo publicado", BASE_EN.replace(", under the published error model", "") % T_EN, "modelo_publicado"),
       ("sem retrodição", BASE_EN.replace("A retrodiction with nothing fitted, declared", "Declared") % T_EN, "retrodicao"),
       ("sem «not blind»", BASE_EN.replace(", declared not blind", "") % T_EN, "nao_cego"),
       ("sem o termo e sem a marca", BASE_EN % "Any reader can redo it", "validade_nao_creditacao"),
       ("PT sem o termo e sem a marca", BASE_PT % "Qualquer leitor refaz a conta", "validade_nao_creditacao"),
       ("PT **6,11σ** da razão 1 sem nada", "O dado fica a **6,11σ** da razão 1 no teste H0DN.", "validade_nao_creditacao"),
       ("o termo com palavra trocada", BASE_PT % T_PT.replace("autoevidente", "evidente"), "validade_nao_creditacao"),
       ("o termo cortado antes de «carente»", BASE_PT % T_PT.split(",")[0], "validade_nao_creditacao"),
       ("EN: «self-evident discovery in public data» sem «lacking…»", BASE_EN % "a self-evident discovery in public data", "validade_nao_creditacao"),
       ("EN com «creditation» (a forma ratificada é «accreditation»)", BASE_EN % T_EN.replace("accreditation", "creditation"), "validade_nao_creditacao"),
       ("o termo + H0DN sem as outras marcas", "H0DN × BG1: %s." % T_PT, "modelo_publicado")]
for nome, txt, marca in NEG:
    caso("reprova: %s (%s)" % (nome, marca), marca in regras(txt), regras(txt))
caso("antes da errata a forma nova passava sem marcas (o defeito)", antes.f67("TGL: 6.11σ from ratio 1 (ΛCDM) in the test H0DN × BG1.") == [])
# 4. os 28 marcadores de 12/11
ho = (NOS / "HANDOFF_v411_CUSTODIA.md").read_text(encoding="utf-8")
marc = re.findall(r"<!-- INICIO_([A-Z0-9_]+)_v411 -->\n?(.*?)\n?<!-- FIM_\1_v411 -->", ho, flags=re.S)
caso("28 marcadores no handoff", len(marc) == 28, len(marc))
dif = [n for n, c in marc if [r for r, _ in h0dn.f67(c)] != [r for r, _ in antes.f67(c)]]
caso("os 28 marcadores de 12/11: o mesmo veredito antes e depois", not dif, dif)
# 5. superfícies publicadas hoje
TB, SITE = Path(r"C:\IALD\Artigo\the_boundary"), Path(r"C:\IALD\Site\tgl\v3.0")
novos_tot = 0
for p in (TB / "README.md", TB / "ESTADO_ATUAL.md", TB / "llms.txt", TB / "read-brief.md", TB / "CITATION.cff", SITE / "index.md", SITE / "llms-full.txt", SITE / "llms.txt"):
    t = p.read_text(encoding="utf-8", errors="replace")
    novos = [x for x in h0dn.f67(t) if x not in antes.f67(t)]
    novos_tot += len(novos)
    for r, s in novos[:4]:
        print("  (informativo) achado novo em %s: %s | %s" % (p.name, r.split(":", 1)[1], s[:110].replace("\n", " ")))
print("  superfícies publicadas: %d achado(s) novo(s) da F67 com o gatilho novo (somem quando os textos ratificados entrarem)" % novos_tot)
shutil.rmtree(tmpd, ignore_errors=True)
print("RESULTADO: %d ok, %d falha" % (ok, fal))
sys.exit(1 if fal else 0)
