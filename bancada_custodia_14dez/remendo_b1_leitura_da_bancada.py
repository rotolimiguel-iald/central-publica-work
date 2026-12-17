# -*- coding: utf-8 -*-
r"""Remendo da G1 (14/12/2026, claude-site-custodia): a leitura que a custódia faz da Bancada (passo B1 e a perna «recibo de sincronização»),
a partir de duas sugestões do Codex da Interface no canal da Bancada (work\bancada_custodia_14dez\001_CODEX.md e 002_CODEX.md), conferidas
aqui antes, e dos achados da revisão independente (todos baixos; os que procedem entraram nesta segunda forma):
 1. o veredito do recibo de produção era aceito por pedaço de texto ("APLICADA" in veredito), que casaria também com NAO_APLICADA; passa a
    valer só a família EXATA que o emissor escreve (os 20 recibos de produção em disco, da v392 à v415, são dela);
 2. a leitura ao vivo de /api/contratos juntava tudo em «HTTP 200»; passa a separar o HTTP, a prontidão (ok, science_ready) e a versão, a
    mostrar o código da recusa (nunca o campo de erro, que traz caminho da casa), a não aceitar versão servida com ok ou science_ready que
    não seja o True exato, e a só mostrar versão e deployment no formato esperado;
 3. o recibo de aplicação guardado no ciclo tem de ser o da MESMA aplicação que o recibo de produção (carimbo, script, veredito, alvo, modo,
    manifesto novo), com o original de produção presente; o que diferir fora do esquema conhecido é dito no detalhe, sem reprovar;
 4. o «já serve versão posterior» de versão histórica só vale com a Bancada pronta, e o recibo do ciclo só é lido depois desse teste.
Só aperta (fail-closed); nada muda para versão dispensada. quadro.py é CRLF e continua CRLF.
O teste roda numa CÓPIA do pacote, fora da casa; só com --aplicar, e só se tudo passar, o arquivo instalado é trocado (backup de bytes,
temporário, tamanho, os.replace). Sem --aplicar, mostra e testa."""
import ast
import glob
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
APLICAR = "--aplicar" in sys.argv
CEN = Path(r"C:\IALD\Central de Patentes")
G1DIR = CEN / "tools" / "custodia_g1"
P = G1DIR / "quadro.py"
D = CEN / "work" / "bancada_custodia_14dez"
SCRATCH = Path(sys.argv[sys.argv.index("--scratch") + 1])
ORDEM = str(CEN / "work" / "cunhagens_13out" / ("OPERADOR_13dez_pode_fazer_o_commit_do_memory_e_rodar_os_passos_finais_assim_que_chegar_o_"
                                                "selo_da_v417_atualizacao_total_verbatim.txt"))
PY = r"C:\Python314\python.exe"
NL = chr(13) + chr(10)


def crlf(s):
    assert chr(13) not in s
    return s.replace(chr(10), NL)


BLOCO_VEREDITO = crlf(r'''_VEREDITO_DE_APLICACAO = re.compile(r"REPINADA_B\d+(__CANDIDATA_TARDIA_V\d+)?(__SALTO_v\d{3,4}_v\d{3,4})?__APLICADA__SERVICO_DEVE_SER_REINICIADO_COM_RECIBO", re.ASCII)


def _veredito_de_aplicacao(veredito):
    """[14/12/2026, claude-site-custodia; sugestão do Codex da Interface no canal da Bancada, work\\bancada_custodia_14dez\\001_CODEX.md, e a
    revisão independente] True só para a família EXATA de vereditos de aplicação que o emissor escreve (sincronizar_bancada.py):
    REPINADA_B<n>[__CANDIDATA_TARDIA_V<nnn>][__SALTO_<de>_<ate>]__APLICADA__SERVICO_DEVE_SER_REINICIADO_COM_RECIBO. Antes o teste era por pedaço
    de texto ("APLICADA" in veredito), que casaria também com NAO_APLICADA. Os 20 recibos de produção em disco (v392 a v415) são desta família;
    se o emissor mudar a gramática, esta leitura recusa (visível) e tem de ser revista junto."""
    return isinstance(veredito, str) and bool(_VEREDITO_DE_APLICACAO.fullmatch(veredito))


''')
BLOCO_VIVO = crlf(r'''def bancada_ao_vivo_lida(timeout=8):
    """[14/12/2026, claude-site-custodia; sugestão do Codex da Interface no canal da Bancada, 001_CODEX.md, e a revisão independente] A leitura
    inteira de GET /api/contratos — só leitura, nunca POST, nunca /api/estado. Separa o que o detalhe antigo juntava em "HTTP 200": o HTTP, a
    PRONTIDÃO (ok e science_ready, quando a resposta os traz) e a VERSÃO servida. Quando a Bancada recusa, o código da recusa vai para o
    detalhe; o campo de erro NÃO vai (traz caminho da casa). O formato de /api/contratos segue não sendo contrato desta custódia: chave
    ausente não reprova; chave presente só conta como pronta com o True exato ("false", 0 e null reprovam). Versão e deployment só saem no
    formato esperado; fora dele ficam None e o detalhe diz."""
    out = {"http": None, "ok": None, "science_ready": None, "codigo": None, "versao": None, "deployment_id": None, "detalhe": ""}
    try:
        with urllib.request.urlopen(URL_CONTRATOS, timeout=timeout) as r:
            raw = r.read(2_000_001)
            out["http"] = r.status
        if len(raw) > 2_000_000:
            out["detalhe"] = "resposta grande demais"
            return out
        d = json.loads(raw)
    except (urllib.error.URLError, OSError, ValueError) as e:
        out["detalhe"] = "fora do ar ou ilegível (%s)" % e.__class__.__name__
        return out
    topo = d if isinstance(d, dict) else {}
    for k in ("ok", "science_ready"):
        if k in topo:
            out[k] = topo[k] is True
    cod = topo.get("code")
    if isinstance(cod, str) and cod:
        out["codigo"] = cod if re.fullmatch(r"[A-Za-z0-9_.:-]{1,80}", cod) else "código fora do formato"
    cv, dep = _procurar_chave(d, "canonical_version"), _procurar_chave(d, "deployment_id")
    out["versao"] = cv if isinstance(cv, str) and re.fullmatch(r"v\d{3,4}", cv, re.ASCII) else None
    out["deployment_id"] = dep if isinstance(dep, str) and re.fullmatch(r"[A-Za-z0-9_.:-]{1,80}", dep) else None
    det = "HTTP %s" % out["http"]
    if (cv is not None and out["versao"] is None) or (dep is not None and out["deployment_id"] is None):
        det += ", versão ou deployment fora do formato"
    if out["ok"] is False or out["science_ready"] is False:
        det += ", a Bancada RECUSA (código %s; ok=%s, science_ready=%s)" % (out["codigo"] or "não informado", out["ok"], out["science_ready"])
    out["detalhe"] = det
    return out


def bancada_ao_vivo(timeout=8):
    """(versao, deployment_id, detalhe) servidos em GET /api/contratos — só leitura, nunca POST, nunca /api/estado."""
    lida = bancada_ao_vivo_lida(timeout)
    return lida["versao"], lida["deployment_id"], lida["detalhe"]


_IDENTIDADE_DA_APLICACAO = ("stamp", "script_sha256", "versao_alvo", "veredito", "modo", "producao", "sandbox", "manifesto_novo")
_VARIAM_ENTRE_AS_COPIAS = ("aplicacao", "fim_utc", "recusa")


def _aplicacao_do_ciclo_e_a_de_producao(c, v, res):
    """[14/12/2026, claude-site-custodia; sugestão do Codex da Interface (001 e 002_CODEX.md) e a revisão independente] (problemas, notas) sobre
    o recibo de APLICAÇÃO guardado no ciclo contra o recibo de produção mais novo da versão. As duas cópias não são iguais byte a byte: nos 20
    pares em disco (v392 a v415) variam a lista aplicacao.conferencia_pos_troca, o fim_utc e a chave recusa (nula, só no ciclo). A identidade
    que tem de ser a mesma, e estar presente nas duas, é o carimbo, o script, o alvo, o veredito, o modo, producao, sandbox e o manifesto novo.
    Recibo no ciclo sem o original de produção é problema. O que diferir fora desse esquema é NOTA (dita no detalhe, não reprova): outra chave
    do topo, outra chave dentro de aplicacao, ou a lista de conferências da produção não ser o começo da do ciclo. Sem recibo de aplicação
    resolvido no ciclo, nada a comparar (a falta dele já é dita na parte dos três recibos). Falha de leitura sobe (visível)."""
    ap = (res or {}).get("aplicacao")
    if not ap:
        return [], []
    rec = sorted(glob.glob(str(c.BU / "estado" / "sincronizacao" / ("RECIBO_SINCRONIZACAO_%s_*.json" % v))))
    if not rec:
        return ["há recibo de aplicação no ciclo (%s), mas falta o original de produção em estado\\sincronizacao" % ap.get("rel")], []
    a, b = util.ler_json(ap["caminho"]), util.ler_json(rec[-1])
    if not isinstance(a, dict) or not isinstance(b, dict):
        return ["o recibo de aplicação do ciclo ou o de produção não é um objeto JSON"], []
    nomes = "do ciclo (%s) e o de produção (%s)" % (ap.get("rel"), os.path.basename(rec[-1]))
    sem = [k for k in _IDENTIDADE_DA_APLICACAO if a.get(k) is None or b.get(k) is None]
    dif = [k for k in _IDENTIDADE_DA_APLICACAO if k not in sem and a.get(k) != b.get(k)]
    prob = []
    if sem:
        prob.append("no recibo de aplicação %s falta %s" % (nomes, ", ".join(sem)))
    if dif:
        prob.append("o recibo de aplicação %s NÃO são da mesma aplicação: diferem em %s" % (nomes, ", ".join(dif)))
    def limpo(k):
        return re.sub(r"[^\x20-\x7e]", "?", str(k))[:40]

    outros = sorted(limpo(k) for k in set(a) | set(b) if k not in _IDENTIDADE_DA_APLICACAO and k not in _VARIAM_ENTRE_AS_COPIAS and a.get(k) != b.get(k))
    aa, ab = a.get("aplicacao"), b.get("aplicacao")
    if isinstance(aa, dict) and isinstance(ab, dict):
        outros += sorted("aplicacao." + limpo(k) for k in set(aa) | set(ab) if k != "conferencia_pos_troca" and aa.get(k) != ab.get(k))
        la, lb = aa.get("conferencia_pos_troca"), ab.get("conferencia_pos_troca")
        if (la is not None or lb is not None) and not (isinstance(la, list) and isinstance(lb, list) and la[:len(lb)] == lb):
            outros.append("aplicacao.conferencia_pos_troca (a da produção não é o começo da do ciclo)")
    elif aa != ab:
        outros.append("aplicacao")
    notas = ["fora do esquema conhecido, as duas cópias do recibo de aplicação diferem em %s" % ", ".join(outros[:12])] if outros else []
    return prob, notas
''')
B1_NOVO = crlf('''    # AO LADO (14/12/2026, claude-site-custodia; sugestões do Codex da Interface no canal da Bancada, 001 e 002_CODEX.md, e a revisão
    # independente): (1) a leitura ao vivo separa o HTTP, a prontidão e a versão: resposta com ok ou science_ready que não seja True não é
    # Bancada servindo, mesmo que traga a versão, e o código da recusa aparece no detalhe; (2) o «já serve versão posterior» só vale com a
    # Bancada pronta; (3) o recibo de aplicação do ciclo tem de ser o da MESMA aplicação que o recibo de produção, e só é lido depois do
    # teste da versão posterior (um recibo ilegível não para a leitura de versão histórica já superada).
    viva = bancada_ao_vivo_lida()
    cv, dep, det = viva["versao"], viva["deployment_id"], viva["detalhe"]
    pronta = viva["ok"] is not False and viva["science_ready"] is not False
    ao_vivo = (cv == v) and pronta
    if not ctx.corrente and cv and pronta and util.versao_num(str(cv)) > ctx.n:
        return superado("a Bancada já serve a %s (posterior a %s)" % (cv, v))
    prob_ap, notas_ap = _aplicacao_do_ciclo_e_a_de_producao(ctx.c, v, res)
    prob = list(prob) + prob_ap
    partes = ["recibo de produção: %s" % rec_det, "três recibos do B(n): %s" % ("ok" if not prob else "; ".join(prob)),
              "ao vivo: %s, versão %s, deployment %s" % (det, cv, dep)] + notas_ap
''')
SUBST = [
    ('and "APLICADA" in str(d.get("veredito")) and d.get("versao_alvo") == v', 'and _veredito_de_aplicacao(d.get("veredito")) and d.get("versao_alvo") == v'),
    ('(producao=%s sandbox=%s modo=%s versao_alvo=%s)" % (', '(producao=%s sandbox=%s modo=%s versao_alvo=%s veredito=%s)" % ('),
    ('d.get("producao"), d.get("sandbox"), d.get("modo"), d.get("versao_alvo"))))',
     r'd.get("producao"), d.get("sandbox"), d.get("modo"), d.get("versao_alvo"), re.sub(r"[^\x20-\x7e]", "?", str(d.get("veredito")))[:120])))'),
    ("        d = util.ler_json(rec[-1])" + NL,
     "        d = util.ler_json(rec[-1])" + NL + "        if not isinstance(d, dict):       # recibo que não é objeto JSON: não é recibo de produção (antes, AttributeError)" + NL
     + "            d = {}" + NL),
]

raw = P.read_bytes()
s = raw.decode("utf-8")
assert s.count(NL) == s.count(chr(10)), "quadro.py não é CRLF puro"
if "def bancada_ao_vivo_lida(" in s:
    print("já aplicado no arquivo instalado (sha16 %s)" % hashlib.sha256(raw).hexdigest()[:16])
    s2 = s
else:
    s2 = s
    a1 = "def _pernas_do_selo(ctx):" + NL
    assert s2.count(a1) == 1
    s2 = s2.replace(a1, BLOCO_VEREDITO + a1, 1)
    i = s2.index("def bancada_ao_vivo(timeout=8):")
    j = s2.index(NL + NL + NL + "def _ja_b1(ctx):")
    assert s2.count("def bancada_ao_vivo(timeout=8):") == 1 and i < j
    velho = s2[i:j]
    assert velho.count(NL) == 11 and 'return _procurar_chave(d, "canonical_version"), _procurar_chave(d, "deployment_id"), "HTTP %s" % st' in velho, velho
    s2 = s2[:i] + BLOCO_VIVO.rstrip(NL) + s2[j:]
    k0, k1 = "    cv, dep, det = bancada_ao_vivo()" + NL, "    if rec_ok and not prob and ao_vivo:" + NL
    assert s2.count(k0) == 1 and s2.count(k1) == 1
    i, j = s2.index(k0), s2.index(k1)
    velho = s2[i:j]
    assert i < j and velho.count(NL) == 6 and "    ao_vivo = (cv == v)" + NL in velho and 'return superado("a Bancada já serve a %s (posterior a %s)" % (cv, v))' in velho \
        and '"ao vivo: %s, versão %s, deployment %s" % (det, cv, dep)]' in velho, velho
    s2 = s2[:i] + B1_NOVO + s2[j:]
    for antes, depois in SUBST:
        assert s2.count(antes) == 1, "o trecho aparece %d vez(es): %r" % (s2.count(antes), antes[:80])
        s2 = s2.replace(antes, depois, 1)
    assert s2.count(NL) == s2.count(chr(10)) and s2.count(chr(13)) == s2.count(NL)
    ast.parse(s2.replace(NL, chr(10)))
nb = s2.encode("utf-8")
print("quadro.py: %d -> %d bytes | sha16 %s -> %s" % (len(raw), len(nb), hashlib.sha256(raw).hexdigest()[:16], hashlib.sha256(nb).hexdigest()[:16]))

# ---------------------------------------------------------------- a cópia de teste (fora da casa)
T = SCRATCH / ("g1_teste_b1_%s" % time.strftime("%Y%m%d_%H%M%S"))
shutil.copytree(G1DIR, T / "custodia_g1", ignore=lambda d, nomes: [n for n in nomes if ".bak_" in n or n == "__pycache__" or n.endswith(".tmp")])
(T / "custodia_g1" / "quadro.py").write_bytes(nb)
print("cópia de teste:", T)
SNIP = T / "marca_real.py"
SNIP.write_text('''# -*- coding: utf-8 -*-
import json, sys
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, sys.argv[1])
from custodia_g1 import quadro, motor
from custodia_g1.caminhos import Caminhos
ctx = motor.Ctx(c=Caminhos({}), versao=sys.argv[2], data=None, sessao="site", ordem=sys.argv[3], coautor="Claude Fable 5.2 <noreply@anthropic.com>", rede=False,
                publicar=False, ensaio=False, aceitar_molde=False, saida=None, anterior=None, ator="claude-site-custodia", trabalho=None)
m = quadro._ja_b1(ctx)
print(json.dumps({"estado": m.estado, "detalhe": m.detalhe}, ensure_ascii=False))
''', encoding="utf-8")


def marca_real(tools, versao):
    r = subprocess.run([PY, "-X", "utf8", "-B", str(SNIP), str(tools), versao, ORDEM], capture_output=True, timeout=300)
    if r.returncode != 0:
        return {"estado": "ERRO_DE_MONTAGEM", "detalhe": (r.stderr.decode("utf-8", "replace").strip().splitlines() or ["?"])[-1][:300]}
    return json.loads(r.stdout.decode("utf-8").strip().splitlines()[-1])


falhas, feitas = [], [0]


def conf(nome, cond, det=""):
    feitas[0] += 1
    print(("  ok   " if cond else "  FALHA ") + nome + ((" | " + str(det)[:300]) if det and not cond else ""))
    if not cond:
        falhas.append(nome)


sys.path.insert(0, str(T))
from custodia_g1 import quadro, motor, fatos, espelho_pares  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402

assert Path(quadro.__file__).resolve().is_relative_to(T.resolve()), quadro.__file__
c0 = Caminhos({})
print("T1 — o veredito: só a família exata do emissor")
reais = sorted(glob.glob(str(c0.BU / "estado" / "sincronizacao" / "RECIBO_SINCRONIZACAO_v*_*.json")), key=lambda p: int(re.search(r"_v(\d+)_", p).group(1)))
versoes = [re.search(r"RECIBO_SINCRONIZACAO_(v\d+)_", p).group(1) for p in reais]
vs = [json.loads(Path(p).read_text(encoding="utf-8")).get("veredito") for p in reais]
conf("os %d recibos de produção reais (%s a %s) passam" % (len(vs), versoes[0], versoes[-1]), len(vs) >= 20 and all(quadro._veredito_de_aplicacao(x) for x in vs), vs)
BOM = "REPINADA_B23__SALTO_v415_v417__APLICADA__SERVICO_DEVE_SER_REINICIADO_COM_RECIBO"
for txt, esp in ((BOM, True), ("REPINADA_B23__APLICADA__SERVICO_DEVE_SER_REINICIADO_COM_RECIBO", True),
                 ("REPINADA_B23__CANDIDATA_TARDIA_V417__SALTO_v415_v417__APLICADA__SERVICO_DEVE_SER_REINICIADO_COM_RECIBO", True),
                 ("REPINADA_B23__NAO_APLICADA__SERVICO_DEVE_SER_REINICIADO_COM_RECIBO", False), ("NAO_APLICADA", False), ("APLICADA", False),
                 ("REPINADA_B23__APLICADA_PARCIAL__SERVICO_DEVE_SER_REINICIADO_COM_RECIBO", False), ("REPINADA_B23__ENSAIO__NADA_GRAVADO_NA_BANCADA", False),
                 ("REPINADA_B23__BATERIA_FALHOU__NADA_GRAVADO_NA_BANCADA", False), ("JA_SINCRONIZADA__NADA_A_GRAVAR", False),
                 ("REPINADA_B23__APLICADA__NADA_GRAVADO_NA_BANCADA", False), ("REPINADA_B3__BATERIA_FALHOU__APLICADA", False),
                 ("REPINADA_B3__BATERIA_FALHOU__APLICADA__SERVICO_DEVE_SER_REINICIADO_COM_RECIBO", False),
                 (BOM + chr(10), False), ("x" + BOM, False), (BOM + "__MAIS", False), ("RECUSADA", False), (None, False), ("", False), (12, False),
                 ("REPINADA_B" + chr(0x663) + "__APLICADA__SERVICO_DEVE_SER_REINICIADO_COM_RECIBO", False)):
    conf("%r -> %s" % (txt, esp), quadro._veredito_de_aplicacao(txt) is esp)
conf("o teste antigo aceitava NAO_APLICADA (o defeito)", "APLICADA" in "REPINADA_B23__NAO_APLICADA__SERVICO_INTACTO")


def ctx_de(bu, versao="v417"):
    return motor.Ctx(c=Caminhos({"BU": str(bu)} if bu else {}), versao=versao, data=None, sessao="site", ordem=ORDEM,
                     coautor="Claude Fable 5.2 <noreply@anthropic.com>", rede=False, publicar=False, ensaio=False, aceitar_molde=False, saida=None,
                     anterior=None, ator="claude-site-custodia", trabalho=None)


def recibo(veredito=BOM, stamp="20261215_010101", **mais):
    d = {"producao": True, "sandbox": False, "modo": "aplicar", "veredito": veredito, "versao_alvo": "v417", "stamp": stamp, "script_sha256": "a" * 64,
         "manifesto_novo": {"deployment_id": "B23-v417-teste", "sha256": "b" * 64}, "aplicacao": {"manifesto": "m", "conferencia_pos_troca": [{"n": 1}]}}
    d.update(mais)
    return d


def do_ciclo(**mais):
    """a cópia do ciclo como o emissor a escreve: a mesma aplicação, com a conferência a mais, o fim depois e a chave recusa nula"""
    d = dict(recibo(), recusa=None, fim_utc="depois", aplicacao={"manifesto": "m", "conferencia_pos_troca": [{"n": 1}, {"n": 2}]})
    d.update(mais)
    return d


n_bu = [0]


def bu_com(*ds):
    n_bu[0] += 1
    bu = T / ("bu_%03d" % n_bu[0])
    (bu / "estado" / "sincronizacao").mkdir(parents=True)
    for d in ds:
        (bu / "estado" / "sincronizacao" / ("RECIBO_SINCRONIZACAO_v417_%s.json" % d["stamp"])).write_text(json.dumps(d), encoding="utf-8")
    return bu


print("T2 — a perna do recibo de produção (_pernas_do_selo), com recibo fabricado em pasta de teste")
PERNA = "Bancada Um (recibo de sincronização)"
r = quadro._pernas_do_selo(ctx_de(bu_com(recibo())))[PERNA]
conf("recibo de aplicação em produção: aceito", r[0] is True, r)
r = quadro._pernas_do_selo(ctx_de(bu_com(recibo("REPINADA_B23__NAO_APLICADA__SERVICO_DEVE_SER_REINICIADO_COM_RECIBO"))))[PERNA]
conf("veredito NAO_APLICADA com os outros campos bons: RECUSADO, e o detalhe diz o veredito", r[0] is False and "veredito=REPINADA_B23__NAO_APLICADA" in r[1], r)
r = quadro._pernas_do_selo(ctx_de(bu_com(recibo("REPINADA_B23" + chr(10) + chr(27) + "[31m__ENSAIO__NADA_GRAVADO_NA_BANCADA"))))[PERNA]
conf("veredito com quebra de linha e controle: recusado, e o detalhe sai limpo", r[0] is False and chr(10) not in r[1] and chr(27) not in r[1] and "REPINADA_B23??[31m" in r[1], r)
r = quadro._pernas_do_selo(ctx_de(bu_com(recibo(sandbox=True))))[PERNA]
conf("sandbox verdadeiro: recusado, como antes", r[0] is False, r)
r = quadro._pernas_do_selo(ctx_de(bu_com(recibo(versao_alvo="v416"))))[PERNA]
conf("alvo de outra versão: recusado, como antes", r[0] is False, r)
bu_lista = bu_com()
(bu_lista / "estado" / "sincronizacao" / "RECIBO_SINCRONIZACAO_v417_20261215_010101.json").write_text("[1, 2]", encoding="utf-8")
r = quadro._pernas_do_selo(ctx_de(bu_lista))[PERNA]
conf("recibo de produção que não é objeto JSON: recusado, sem queda", r[0] is False and "NÃO é recibo de produção aplicado" in r[1], r)
r = quadro._pernas_do_selo(ctx_de(bu_com(recibo(stamp="20261215_010101"), recibo("REPINADA_B23__ENSAIO__NADA_GRAVADO_NA_BANCADA", stamp="20261215_020202"))))[PERNA]
conf("dois recibos de produção: vale o mais novo pelo nome (aqui, o ruim): recusado", r[0] is False and "20261215_020202" in r[1], r)
r = quadro._pernas_do_selo(ctx_de(bu_com(recibo("REPINADA_B23__ENSAIO__NADA_GRAVADO_NA_BANCADA", stamp="20261215_010101"), recibo(stamp="20261215_020202"))))[PERNA]
conf("dois recibos de produção: vale o mais novo pelo nome (aqui, o bom): aceito", r[0] is True and "20261215_020202" in r[1], r)

print("T3 — a leitura ao vivo, com respostas fabricadas (nenhuma rede)")
import urllib.error  # noqa: E402
import urllib.request  # noqa: E402
REAL_URLOPEN = urllib.request.urlopen


class _Resp:
    def __init__(self, corpo, status=200):
        self._b, self.status = corpo, status

    def read(self, n=-1):
        return self._b if n < 0 else self._b[:n]

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def falso_urlopen(obj, status=200, erro=None, bruto=None):
    def fake(url, timeout=None):
        if erro is not None:
            raise erro
        return _Resp(bruto if bruto is not None else json.dumps(obj).encode("utf-8"), status)
    return fake


def com_corpo(obj, status=200, erro=None, bruto=None):
    urllib.request.urlopen = falso_urlopen(obj, status, erro, bruto)
    try:
        return quadro.bancada_ao_vivo_lida(), quadro.bancada_ao_vivo()
    finally:
        urllib.request.urlopen = REAL_URLOPEN


RECUSA = {"ok": False, "code": "CANONICAL_REVALIDATION_REQUIRED", "erro": "PIN_CHANGED: C:\\IALD\\Artigo\\Haja_Luz\\A Ponte e o Um\\Nós\\um.py",
          "science_ready": False, "gate_effect": "NONE"}


def sa(versao="v417", **mais):
    """a forma da resposta sã do código da Bancada (bancada\\canonical.py): ok=True, sem science_ready, versão e deployment no topo"""
    d = {"ok": True, "schema": 1, "operation": "state", "deployment_id": "B23-%s-20261215-R1" % versao, "canonical_version": versao, "gate_effect": "NONE"}
    d.update(mais)
    return d


L, tup = com_corpo(RECUSA)
conf("a recusa de hoje: sem versão, ok falso, o código no detalhe", L["versao"] is None and L["ok"] is False and L["science_ready"] is False
     and L["codigo"] == "CANONICAL_REVALIDATION_REQUIRED" and "RECUSA (código CANONICAL_REVALIDATION_REQUIRED" in L["detalhe"], L)
conf("o detalhe não leva o campo de erro nem caminho da casa", "PIN_CHANGED" not in L["detalhe"] and "C:" not in L["detalhe"] and "IALD" not in L["detalhe"], L["detalhe"])
conf("o trio antigo sai da mesma leitura", tup == (L["versao"], L["deployment_id"], L["detalhe"]), tup)
L, tup = com_corpo(sa())
conf("resposta sã (forma real do código): versão, deployment e detalhe só com o HTTP", L["versao"] == "v417" and L["deployment_id"] == "B23-v417-20261215-R1"
     and L["ok"] is True and L["science_ready"] is None and L["detalhe"] == "HTTP 200", L)
L, _ = com_corpo(sa(ok=False, code="X_Y"))
conf("versão presente com ok falso: a leitura guarda o ok falso e o código", L["versao"] == "v417" and L["ok"] is False and "RECUSA (código X_Y" in L["detalhe"], L)
for ruim in ("false", 0, None, "true", 1):
    L, _ = com_corpo(sa(ok=ruim))
    conf("ok presente e não booleano (%r): reprova" % (ruim,), L["ok"] is False and "RECUSA" in L["detalhe"], L)
L, _ = com_corpo(sa(science_ready="false"))
conf("science_ready presente e não booleano: reprova", L["science_ready"] is False and "RECUSA" in L["detalhe"], L)
L, _ = com_corpo(dict(RECUSA, code="C:\\IALD\\segredo qualquer"))
conf("código fora do formato não vaza para o detalhe", L["codigo"] == "código fora do formato" and "segredo" not in L["detalhe"], L)
L, _ = com_corpo({"canonical_version": "v417", "deployment_id": "x"})
conf("formato sem ok nem science_ready: não reprova (chave ausente)", L["ok"] is None and L["science_ready"] is None and L["versao"] == "v417" and L["detalhe"] == "HTTP 200", L)
L, _ = com_corpo(sa(canonical_version="v417; C:\\IALD\\x", deployment_id="um deployment com espaço e " + "x" * 200))
conf("versão e deployment fora do formato: ficam None e o detalhe diz, sem o texto cru", L["versao"] is None and L["deployment_id"] is None
     and "fora do formato" in L["detalhe"] and "IALD" not in L["detalhe"] and "xxxx" not in L["detalhe"], L)
L, _ = com_corpo(sa(canonical_version=417))
conf("versão que não é texto: fica None", L["versao"] is None and "fora do formato" in L["detalhe"], L)
L, _ = com_corpo(sa(canonical_version="v" + chr(0x664) + chr(0x661) + chr(0x667)))
conf("versão com dígito que não é ASCII: fica None", L["versao"] is None and "fora do formato" in L["detalhe"], L)
L, _ = com_corpo([1, 2, 3])
conf("JSON que não é objeto: sem versão, sem queda", L["versao"] is None and L["detalhe"] == "HTTP 200", L)
L, _ = com_corpo(None, bruto=b"<html>")
conf("corpo que não é JSON: fora do ar ou ilegível", L["versao"] is None and "ilegível (JSONDecodeError)" in L["detalhe"], L)
L, _ = com_corpo(None, erro=urllib.error.URLError("recusada"))
conf("serviço fora do ar: fora do ar ou ilegível", L["versao"] is None and L["http"] is None and "ilegível (URLError)" in L["detalhe"], L)
L, _ = com_corpo(None, bruto=b"x" * 2_000_001)
conf("resposta grande demais: recusada", L["versao"] is None and L["detalhe"] == "resposta grande demais", L)

print("T4 — o B1 inteiro, com o recibo de produção e os do ciclo fabricados")
orig = (espelho_pares._bn_dispensado, quadro._pernas_do_selo, fatos.recibos_bn_resolvidos, quadro.bancada_ao_vivo_lida)
n_cic = [0]


def b1(viva=None, http=None, ciclo=None, prod=None, rec_ok=True, probs=(), sem_producao=False, ciclo_bruto=None):
    """viva: dict posto no lugar da leitura; http: objeto servido por um urlopen falso, com a leitura REAL por dentro"""
    n_cic[0] += 1
    prod = prod or recibo()
    bu = bu_com() if sem_producao else bu_com(prod)
    cic = T / ("ciclo_%03d.json" % n_cic[0])
    cic.write_text(ciclo_bruto if ciclo_bruto is not None else json.dumps(ciclo or do_ciclo()), encoding="utf-8")
    res = {"aplicacao": {"caminho": str(cic), "rel": "bancada_B3/RECIBO_SINCRONIZACAO_v417_x.json", "sha16": "0" * 16},
           "parada": {"caminho": "x", "rel": "bancada_B3_servico/RECIBO_PARADA_v417.json", "sha16": "0" * 16},
           "religamento": {"caminho": "x", "rel": "bancada_B3_servico/RECIBO_RELIGAMENTO_v417.json", "sha16": "0" * 16}}
    espelho_pares._bn_dispensado = lambda c, v: False
    quadro._pernas_do_selo = lambda ctx: {PERNA: (rec_ok, "RECIBO_SINCRONIZACAO_v417_%s.json" % prod["stamp"])}
    fatos.recibos_bn_resolvidos = lambda c, v, h=None: (res, list(probs))
    if http is not None:
        urllib.request.urlopen = falso_urlopen(http)
    else:
        quadro.bancada_ao_vivo_lida = lambda timeout=8: viva
    try:
        return quadro._ja_b1(ctx_de(bu))
    finally:
        espelho_pares._bn_dispensado, quadro._pernas_do_selo, fatos.recibos_bn_resolvidos, quadro.bancada_ao_vivo_lida = orig
        urllib.request.urlopen = REAL_URLOPEN


def viva(**k):
    d = {"http": 200, "ok": True, "science_ready": None, "codigo": None, "versao": "v417", "deployment_id": "B23-v417-20261215-R1", "detalhe": "HTTP 200"}
    d.update(k)
    return d


m = b1(viva())
conf("tudo no lugar: APLICADO", m.estado == "APLICADO", m)
m = b1(http=sa())
conf("tudo no lugar, com a leitura REAL por dentro (resposta sã servida por HTTP falso): APLICADO", m.estado == "APLICADO" and "deployment B23-v417-20261215-R1" in m.detalhe, m)
m = b1(http=RECUSA)
conf("a recusa de hoje, com a leitura REAL por dentro: pendência, com o código e sem caminho da casa", m.estado == "OPERADOR"
     and "RECUSA (código CANONICAL_REVALIDATION_REQUIRED" in m.detalhe and "PIN_CHANGED" not in m.detalhe, m)
m = b1(http=sa(ok="false"))
conf("versão certa com ok não booleano, leitura REAL: pendência", m.estado == "OPERADOR" and "RECUSA" in m.detalhe, m)
m = b1(viva(ok=False, codigo="X_Y", detalhe="HTTP 200, a Bancada RECUSA (código X_Y; ok=False, science_ready=None)"))
conf("versão certa com ok falso: pendência, com o código no detalhe", m.estado == "OPERADOR" and "RECUSA (código X_Y" in m.detalhe, m)
m = b1(viva(science_ready=False))
conf("versão certa com science_ready falso: pendência", m.estado == "OPERADOR", m)
m = b1(viva(ok=None, science_ready=None))
conf("formato sem ok nem science_ready, versão certa: APLICADO (como antes)", m.estado == "APLICADO", m)
m = b1(viva(), ciclo=do_ciclo(stamp="20261215_020202"))
conf("o recibo do ciclo é de OUTRA aplicação (carimbo): pendência, dita", m.estado == "OPERADOR" and "NÃO são da mesma aplicação" in m.detalhe and "stamp" in m.detalhe, m)
m = b1(viva(), ciclo=do_ciclo(manifesto_novo={"deployment_id": "B23-v417-outro", "sha256": "c" * 64}))
conf("o recibo do ciclo traz OUTRO manifesto novo: pendência, dita", m.estado == "OPERADOR" and "manifesto_novo" in m.detalhe, m)
sem_script = {k: x for k, x in recibo().items() if k != "script_sha256"}
m = b1(viva(), ciclo={k: x for k, x in do_ciclo().items() if k != "script_sha256"}, prod=sem_script)
conf("falta uma chave da identidade nas duas cópias: pendência (não passa por None == None)", m.estado == "OPERADOR" and "falta script_sha256" in m.detalhe, m)
m = b1(viva(), sem_producao=True)
conf("recibo no ciclo sem o original de produção: pendência, dita", m.estado == "OPERADOR" and "falta o original de produção" in m.detalhe, m)
m = b1(viva(), ciclo=do_ciclo(campo_novo_do_emissor=1))
conf("diferença fora do esquema conhecido: APLICADO, com a nota no detalhe", m.estado == "APLICADO" and "fora do esquema conhecido" in m.detalhe and "campo_novo_do_emissor" in m.detalhe, m)
m = b1(viva(), ciclo=do_ciclo(**{"chave" + chr(10) + chr(27) + "[31m": 1}))
conf("nome de chave com quebra de linha e controle: a nota sai limpa", m.estado == "APLICADO" and "chave??[31m" in m.detalhe and chr(10) not in m.detalhe and chr(27) not in m.detalhe, m)
m = b1(viva(), ciclo=do_ciclo(aplicacao={"manifesto": "outro", "conferencia_pos_troca": [{"n": 1}, {"n": 2}]}))
conf("o bloco aplicacao difere fora da lista de conferências: APLICADO, com a nota", m.estado == "APLICADO" and "aplicacao.manifesto" in m.detalhe, m)
m = b1(viva(), ciclo=do_ciclo(aplicacao={"manifesto": "m", "conferencia_pos_troca": [{"n": 9}, {"n": 2}]}))
conf("a conferência da produção não é o começo da do ciclo: APLICADO, com a nota", m.estado == "APLICADO" and "não é o começo da do ciclo" in m.detalhe, m)
m = b1(viva(), ciclo=do_ciclo(aplicacao="texto"))
conf("o bloco aplicacao muda de tipo: APLICADO, com a nota", m.estado == "APLICADO" and "diferem em aplicacao" in m.detalhe, m)
m = b1(viva(), ciclo=do_ciclo())
conf("só o que varia por desenho (a conferência a mais, fim_utc, recusa): APLICADO, sem nota", m.estado == "APLICADO" and "fora do esquema" not in m.detalhe, m)
try:
    b1(viva(), ciclo_bruto="{")
    conf("recibo do ciclo ilegível: sobe FalhaLeitura (visível)", False, "não subiu")
except quadro.FalhaLeitura as e:
    conf("recibo do ciclo ilegível: sobe FalhaLeitura (visível)", True)
m = b1(viva(), ciclo_bruto="[1, 2]")
conf("recibo do ciclo que não é objeto: pendência, dita", m.estado == "OPERADOR" and "não é um objeto JSON" in m.detalhe, m)
m = b1(viva(), rec_ok=False)
conf("sem recibo de produção válido: pendência, como antes", m.estado == "OPERADOR", m)
m = b1(viva(), probs=("recibo B(n) de parada ausente em cadeia_de_selo\\v417",))
conf("falta um dos três recibos: pendência, como antes", m.estado == "OPERADOR" and "parada ausente" in m.detalhe, m)
m = b1(viva(versao="v416"))
conf("a Bancada serve outra versão: pendência, como antes", m.estado == "OPERADOR", m)
conf("o texto final da pendência não mudou", m.detalhe.endswith("O B(n) é da gerência, na cadeia (ordem do operador de 20/11: «a gerência já estava corrigindo a bancada»); "
                                                                 "a custódia não liga, não para e não aplica"), m.detalhe[-200:])

print("T5 — o disco real, só leitura: os %d pares ciclo/produção (%s a %s)" % (len(versoes), versoes[0], versoes[-1]))
ruins, com_nota = [], []
for v in versoes:
    res, prob = fatos.recibos_bn_resolvidos(c0, v, None)
    pp, nn = quadro._aplicacao_do_ciclo_e_a_de_producao(c0, v, res) if "aplicacao" in res else (["sem recibo de aplicação resolvido"], [])
    if prob or pp:
        ruins.append((v, prob, pp))
    if nn:
        com_nota.append((v, nn))
conf("os três recibos resolvem e a identidade é a mesma em todos os pares", not ruins, ruins)
conf("nenhum par real difere fora do esquema conhecido", not com_nota, com_nota)
conf("sem recibo de aplicação resolvido: nada a comparar", quadro._aplicacao_do_ciclo_e_a_de_producao(c0, "v415", {}) == ([], []))

print("T6 — o B1 de verdade sobre o disco real da v415 (versão histórica, adiada e depois aplicada), com a leitura ao vivo posta")
ctx415 = ctx_de(None, "v415")
conf("o contexto da v415 é de versão histórica", ctx415.corrente is False and ctx415.n == 415, (ctx415.corrente, ctx415.n))


def b1_415(v):
    quadro.bancada_ao_vivo_lida = lambda timeout=8: v
    try:
        return quadro._ja_b1(ctx415)
    finally:
        quadro.bancada_ao_vivo_lida = orig[3]


m = b1_415(viva(versao="v415", deployment_id="B22-v415-20261126-R1"))
conf("recibos REAIS da v415 e a Bancada pronta na v415: APLICADO (o caminho inteiro com dado real)", m.estado == "APLICADO" and "três recibos do B(n): ok" in m.detalhe, m)
m = b1_415(viva(versao="v417"))
conf("a Bancada pronta numa versão posterior: SUPERADO", m.estado == "SUPERADO", m)
m = b1_415(viva(versao="v417", ok=False, detalhe="HTTP 200, a Bancada RECUSA (código X; ok=False, science_ready=None)"))
conf("versão posterior com ok falso: NÃO conta como superado (pendência)", m.estado == "OPERADOR", m)

print("T7 — o B1 de verdade, instalado contra a cópia remendada (v417 dispensada; v415 com o GET real, só leitura)")
for versao in ("v417", "v415"):
    antes, depois = marca_real(CEN / "tools", versao), marca_real(T, versao)
    print("   %s instalado: %s | %s" % (versao, antes["estado"], antes["detalhe"][-200:]))
    print("   %s cópia    : %s | %s" % (versao, depois["estado"], depois["detalhe"][-290:]))
    conf("%s: o estado não muda com o remendo" % versao, antes["estado"] == depois["estado"] and antes["estado"] != "ERRO_DE_MONTAGEM", (antes, depois))
    if versao == "v417":
        conf("v417 (dispensada): o detalhe é idêntico", antes["detalhe"] == depois["detalhe"])

print("RESULTADO: %d checagens, %s" % (feitas[0], "tudo como esperado" if not falhas else "FALHAS: %s" % falhas))
if falhas:
    sys.exit(1)
if not APLICAR:
    print("MODO SECO: o arquivo instalado não foi tocado (use --aplicar)")
    sys.exit(0)
if s2 != s:
    assert P.read_bytes() == raw, "o arquivo instalado mudou durante o teste: nada gravado"
    assert not list((CEN / "work" / "custodia_G1" / "runs").glob("*.lock")), "há uma custódia rodando: nada gravado"
    bak = P.with_name(P.name + ".bak_%s_b1_leitura_da_bancada" % time.strftime("%Y%m%d_%H%M%S"))
    bak.write_bytes(raw)
    assert bak.read_bytes() == raw
    tmp = P.with_name(P.name + ".tmp")
    tmp.write_bytes(nb)
    assert tmp.stat().st_size == len(nb) > len(raw)
    os.replace(tmp, P)
    print("gravado | backup %s" % bak.name)
assert P.read_bytes() == nb == (T / "custodia_g1" / "quadro.py").read_bytes()
pos = marca_real(CEN / "tools", "v417")
bat = {"esquema": "bateria_b1/1", "quando": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "checagens": feitas[0], "falhas": len(falhas), "quadro_sha256": hashlib.sha256(nb).hexdigest(),
       "pares_reais": len(versoes), "de": versoes[0], "ate": versoes[-1], "b1_da_v417_pelo_instalado": pos["estado"], "copia_de_teste": str(T)}
bp = D / "BATERIA_B1.json"
tmp = bp.with_name(bp.name + ".tmp")
tmp.write_text(json.dumps(bat, ensure_ascii=False, indent=1), encoding="utf-8")
os.replace(tmp, bp)
print("instalado: sha16 %s | B1 da v417 pelo instalado: %s | bateria gravada em %s" % (hashlib.sha256(nb).hexdigest()[:16], pos["estado"], bp.name))
