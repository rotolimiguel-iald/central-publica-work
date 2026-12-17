# -*- coding: utf-8 -*-
r"""A nota AO LADO do parágrafo do status da v417 no ESTADO_ATUAL.md (14/12/2026, claude-site-custodia; molde:
work\zenodo_v416_01dez\gravar_nota_ao_lado_v416.py). O parágrafo do handoff (bloco NOTA_EN_v417, verbatim, intocado) termina com «The Zenodo
deposit holds v416 (…).», verdade na hora do handoff; o operador depositou a v417 em 14/12/2026, DEPOIS do commit e do push da custódia.
1. Grava work\custodia_G1\decisoes\NOTA_AO_LADO_ESTADO_v417.json: o texto é o da nota da v416 (que é o da v415, da gerência c1) com as
   constantes da v417 trocadas por script, por trocas exatas e contadas; os valores novos vêm do registro público guardado
   (API_RECORD_25188940.json) e do CITATION.cff do espelho (já com o depósito da v417 registrado), nunca digitados. Não sobrescreve.
2. Põe a nota no bloco da v417 do gerador do ESTADO do espelho (tools\gerar_estado_atual.py), logo abaixo da linha do parágrafo do status,
   do mesmo jeito que o E04 faz quando a nota existe antes dele (espelho.bloco_gerar_estado): aqui o E04 já rodou e o bloco já foi publicado,
   e o parágrafo da custódia no LEDGER não se refaz (o LEDGER só cresce). Backup de bytes; o gerador tem de ser Python válido.
Sem --aplicar, só mostra."""
import ast, hashlib, json, os, re, sys, time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import motor, textos  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402

APLICAR = "--aplicar" in sys.argv
W = Path(__file__).resolve().parent
DEC = Path(r"C:\IALD\Central de Patentes\work\custodia_G1\decisoes")
TB = Path(r"C:\IALD\Artigo\the_boundary")
V, VANT = "v417", "v416"
ORDEM = (r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_13dez_pode_fazer_o_commit_do_memory_e_rodar_os_passos_finais_assim_que_chegar_o_"
         r"selo_da_v417_atualizacao_total_verbatim.txt")
assert Path(ORDEM).is_file()

ant = json.loads((DEC / ("NOTA_AO_LADO_ESTADO_%s.json" % VANT)).read_text(encoding="utf-8"))
assert hashlib.sha256(ant["texto"].encode("utf-8")).hexdigest() == ant["texto_sha256"]
rec = json.loads((W / "API_RECORD_25188940.json").read_text(encoding="utf-8"))
doi, data = rec["doi"], rec["metadata"]["publication_date"]
assert rec["metadata"]["version"] == V[1:], rec["metadata"]["version"]
cff = (TB / "CITATION.cff").read_text(encoding="utf-8")
assert re.search(r'^doi: "%s"$' % re.escape(doi), cff, re.M), "o CITATION.cff ainda não cita o depósito da v417: rode antes o registrar_zenodo_v417.py --aplicar"
m = re.search(r'value: "(10\.5281/zenodo\.\d+)"\n    description: "the previous Zenodo version: (v\d+), deposited ([0-9-]{10})', cff)
assert m and m.group(2) == VANT, m and m.groups()
doi_ant, data_ant = m.group(1), m.group(3)
# a nota da v416, lida: a data dela, o DOI dela e o depósito anterior dela (os três trocados abaixo)
ma = re.search(r"\(beside, (\d\d)/(\d\d)/(\d{4})\)\*: .*Since (\d{4}-\d\d-\d\d) the Zenodo deposit holds %s \(\[(10\.5281/zenodo\.\d+)\]\(https://doi\.org/\5\);.*"
               r"the previous deposit holds (v\d+) \((10\.5281/zenodo\.\d+)\)\.$" % VANT, ant["texto"], re.S)
assert ma, "a nota da %s não tem a forma esperada" % VANT
d_dd, d_mm, d_aa, d_iso, d_doi, d_vprev, d_doiprev = ma.groups()
assert (d_doi, d_iso) == (doi_ant, data_ant), ("a nota da %s não cita o depósito que o CITATION dá como anterior" % VANT, d_doi, doi_ant)
dd, mm, aa = data[8:10], data[5:7], data[0:4]
t = ant["texto"]
for a, b in (("(beside, %s/%s/%s)" % (d_dd, d_mm, d_aa), "(beside, %s/%s/%s)" % (dd, mm, aa)),
             ("Since %s the Zenodo deposit holds %s ([%s](https://doi.org/%s);" % (d_iso, VANT, d_doi, d_doi),
              "Since %s the Zenodo deposit holds %s ([%s](https://doi.org/%s);" % (data, V, doi, doi)),
             ("the previous deposit holds %s (%s)." % (d_vprev, d_doiprev), "the previous deposit holds %s (%s)." % (VANT, doi_ant))):
    assert t.count(a) == 1, (a, t.count(a))
    t = t.replace(a, b)
assert d_vprev not in t and d_doiprev not in t and ("%s/%s/%s" % (d_dd, d_mm, d_aa)) not in t
handoff = (Caminhos({}).NOS / ("HANDOFF_%s_CUSTODIA.md" % V)).read_text(encoding="utf-8")
assert "The Zenodo deposit holds %s (%s)." % (VANT, doi_ant) in handoff, "o bloco NOTA_EN_%s não termina como esperado" % V
d = {"schema": "iald.custodia.nota_ao_lado_estado/v1", "versao": V, "quando": data,
     "de": ("custódia (claude-site-custodia), %s/%s/%s: o texto é o da nota da %s (decisoes\\NOTA_AO_LADO_ESTADO_%s.json, texto_sha256 %s), que é o da "
            "v415, da gerência c1, com as constantes da %s trocadas por script (a data, a versão e o DOI do depósito, lidos do registro público; a "
            "versão e o DOI do depósito anterior, lidos do CITATION.cff)" % (dd, mm, aa, VANT, VANT, ant["texto_sha256"], V)),
     "onde": "ESTADO_ATUAL.md, logo abaixo do parágrafo «Status that goes with %s (not to be cut)» (bloco NOTA_EN_%s do handoff, verbatim, intocado)" % (V, V),
     "por_que": ("o parágrafo do handoff termina com «The Zenodo deposit holds %s (%s).», verdade na hora do handoff; o operador depositou a %s "
                 "depois do commit e do push da custódia. A nota fica ao lado; o bloco verbatim não se mexe, e o parágrafo da custódia no LEDGER, "
                 "já publicado, também não (o LEDGER ganha a entrada do depósito, só acréscimo)." % (VANT, doi_ant, V)),
     "texto": t, "texto_sha256": hashlib.sha256(t.encode("utf-8")).hexdigest()}
print("texto da nota:", t)

# ---- o lugar no gerador do ESTADO: a linha do parágrafo do status da v417, uma vez
ctx = motor.Ctx(c=Caminhos({}), versao=V, data=None, sessao="site", ordem=ORDEM, coautor="Claude Fable 5.2 <noreply@anthropic.com>", rede=False,
                publicar=False, ensaio=False, aceitar_molde=False, saida=None, anterior=None, ator="claude-site-custodia", trabalho=None)
T = textos.construir(ctx)
assert not T.violacoes, T.violacoes
linha_nota = "    L.append(%s)\n" % repr(T.nota_en.texto)
ger = TB / "tools" / "gerar_estado_atual.py"
raw = ger.read_bytes()
eol = "\r\n" if raw.count(b"\r\n") > raw.count(b"\n") // 2 else "\n"
s = raw.decode("utf-8").replace("\r\n", "\n")
acrescimo = '    L.append("")\n    L.append(%s)\n' % repr(t)
assert s.count(linha_nota) == 1, ("a linha do parágrafo do status não está uma vez no gerador do ESTADO", s.count(linha_nota))
assert repr(t) not in s, "a nota já está no gerador do ESTADO"
s2 = s.replace(linha_nota, linha_nota + acrescimo, 1)
print("gerador do ESTADO: a nota entra logo abaixo do parágrafo do status (%d -> %d caracteres; fim de linha %r)" % (len(s), len(s2), eol))
if not APLICAR:
    print("MODO SECO: nada foi escrito (use --aplicar)")
    sys.exit(0)
P = DEC / ("NOTA_AO_LADO_ESTADO_%s.json" % V)
if P.exists():
    sys.exit("PARAR: já existe %s" % P)
b = (json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
tmp = P.with_name(P.name + ".tmp_grava")
tmp.write_bytes(b)
assert tmp.stat().st_size == len(b)
os.replace(tmp, P)
print("gravado:", P.name, "| sha256", hashlib.sha256(P.read_bytes()).hexdigest())
ts = time.strftime("%Y%m%d_%H%M%S")
bak = ger.with_name(ger.name + ".bak_%s_nota_ao_lado_zenodo_%s" % (ts, V))
bak.write_bytes(raw)
assert bak.read_bytes() == raw
nb = s2.replace("\n", eol).encode("utf-8")
tmp = ger.with_name(ger.name + ".tmp")
tmp.write_bytes(nb)
ast.parse(s2)                                # o gerador tem de ser Python válido (sem deixar __pycache__ no espelho)
assert tmp.stat().st_size == len(nb) > len(raw)
os.replace(tmp, ger)
print("gerador do ESTADO gravado:", len(raw), "->", len(nb), "| backup", bak.name)
