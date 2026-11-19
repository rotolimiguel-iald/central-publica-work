# -*- coding: utf-8 -*-
"""Teste da errata F67 (paridade com a cadeia), 13/11/2026, claude-site-custodia. Só leitura.
  1. cada regex da F67 da G1 é a MESMA string da cadeia (gatilho, ligado, as cinco obrigações e o separador de blocos);
  2. o controle congelado GUARDA_FRASES_v411.json: cada proibida dá na G1 as MESMAS violações F67 que na cadeia; nenhuma limpa dispara;
  3. controle do teste: o h0dn.py ANTERIOR (backup) deixava passar as frases 27 e 28 ($Z$), e o novo as reprova;
  4. as superfícies publicadas da v411 (README, ESTADO_ATUAL.md, os gêmeos do site, os marcadores do handoff): a F67 nova não acha nada
     que a antiga não achasse (se achar, o teste FALHA e a gerência decide; o texto não muda aqui).
Uso: python -X utf8 <este> <caminho do backup .bak_*_f67_paridade>"""
import importlib.util, json, re, shutil, sys, tempfile
from pathlib import Path

CEN = Path(r"C:\IALD\Central de Patentes")
V411 = CEN / "work" / "cadeia_de_selo" / "v411"
sys.path.insert(0, str(CEN / "tools"))
import custodia_g1.h0dn as h0dn

BAK = Path(sys.argv[1])
tmpd = Path(tempfile.mkdtemp())
shutil.copyfile(BAK, tmpd / "h0dn_antigo.py")
shutil.copyfile(CEN / "tools" / "custodia_g1" / "h0dn_trechos_estatuto.json", tmpd / "h0dn_trechos_estatuto.json")   # o módulo lê o vizinho
sp = importlib.util.spec_from_file_location("h0dn_antigo", tmpd / "h0dn_antigo.py")
antigo = importlib.util.module_from_spec(sp); sp.loader.exec_module(antigo)

ok = fal = 0


def caso(nome, cond, det=""):
    global ok, fal
    if cond:
        ok += 1
    else:
        fal += 1
        print("  FALHA:", nome, det)


# 1. as strings
cad = (V411 / "runtime_h0dn_v411.py").read_text(encoding="utf-8")
ini = cad.index("gat_ = _re.search(")
fim = cad.index("return out_", ini)
reg_cad = re.findall(r'_re\.search\(r"(.*?)", seg_', cad[ini:fim])
src = (CEN / "tools" / "custodia_g1" / "h0dn.py").read_text(encoding="utf-8")
i2 = src.index("def f67(texto):")
# AO LADO (13/11/2026, mais tarde; a errata da vitrine): a G1 guarda as duas strings da cadeia em _GATILHO_CADEIA e _LIGADO_CADEIA e o
# gatilho dela passou a ser a cadeia MAIS os acréscimos declarados (a forma «N σ da razão 1» e o termo do operador); a paridade mede as
# strings guardadas, e os acréscimos têm teste próprio (workitrine_postura_13nov	estar_g1_termo_e_gatilho_13nov.py).
reg_g1 = [getattr(h0dn, "_GATILHO_CADEIA", h0dn._GATILHO), getattr(h0dn, "_LIGADO_CADEIA", h0dn._LIGADO)] + re.findall(r're\.search\(r"(.*?)", seg', src[i2:src.index("return out", i2)])
caso("a cadeia tem gatilho + ligado + 5 obrigações (7)", len(reg_cad) == 7, str(len(reg_cad)))
caso("a G1 tem gatilho + ligado + 5 obrigações (7)", len(reg_g1) == 7, str(len(reg_g1)))
for k, (a, b) in enumerate(zip(reg_g1, reg_cad)):
    caso("regex %d igual à da cadeia" % k, a == b, "\n   G1:     %s\n   cadeia: %s" % (a[:120], b[:120]))
spl = re.search(r'_re\.split\(r"(.*?)", s_\)', cad).group(1)
caso("o separador de blocos é o da cadeia", h0dn._BLOCOS == spl)
caso("o gatilho antigo NÃO era o da cadeia (o defeito que a errata corrige)", antigo._GATILHO != reg_cad[0])

# 2. o controle congelado
GF = json.loads((V411 / "GUARDA_FRASES_v411.json").read_text(encoding="utf-8"))["controle_negativo"]
nf67 = 0
for x in GF["proibidas"]:
    esp = [v for v in x["violacoes"] if v.startswith("F67_")]
    nf67 += bool(esp)
    caso("proibida igual à cadeia: %r" % x["frase"][:50], [r for r, _ in h0dn.f67(x["frase"])] == esp)
caso("o controle traz >= 3 frases F67 (%d)" % nf67, nf67 >= 3)
caso("nenhuma limpa dispara (%d)" % len(GF["limpas"]), all(not h0dn.f67(x["frase"]) for x in GF["limpas"]))

# 3. o controle do teste: 27 e 28
for i in (27, 28):
    fr = GF["proibidas"][i]["frase"]
    caso("[%d] tem $Z$" % i, "$Z$" in fr)
    caso("[%d] o antigo deixava passar" % i, antigo.f67(fr) == [])
    caso("[%d] o novo reprova com a regra da cadeia" % i, [r for r, _ in h0dn.f67(fr)] == [v for v in GF["proibidas"][i]["violacoes"] if v.startswith("F67_")])

# 4. as superfícies publicadas
ESP = Path(r"C:\IALD\Artigo\the_boundary")
SITE = Path(r"C:\IALD\Site\tgl\v3.0")   # o disco que sobe ao ar (caminhos.py, "SITE")
sup = [ESP / "README.md", ESP / "ESTADO_ATUAL.md", ESP / "LEDGER.md", ESP / "CITATION.cff",
       SITE / "index.html", SITE / "index.md", SITE / "llms-full.txt", SITE / "llms.txt", SITE / "i18n.js"]
hand = sorted((Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós")).glob("HANDOFF*v411*.md"))
sup += hand
lidas = 0
for p in sup:
    if not p.is_file():
        print("  (ausente, não conferida: %s)" % p)
        continue
    t = p.read_text(encoding="utf-8", errors="replace")
    lidas += 1
    novos = [x for x in h0dn.f67(t) if x not in antigo.f67(t)]
    caso("%s: a F67 nova não acha nada além da antiga" % p.name, not novos, "\n   " + "\n   ".join("%s | %s" % (r, s[:160]) for r, s in novos[:5]))
caso("superfícies lidas >= 6 (%d)" % lidas, lidas >= 6)
shutil.rmtree(tmpd, ignore_errors=True)
print("RESULTADO: %d ok, %d falha" % (ok, fal))
sys.exit(1 if fal else 0)
