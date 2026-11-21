# -*- coding: utf-8 -*-
# [ADAPTADO v412, 19/11/2026, claude-site-custodia (construtor), a servico da gerencia c1] sobre a subida mecanica de rotulo v411 -> v412 (a copia de bytes dela fica ao lado: mutar_conferidor_v412.py.bak_20261119_bump), reapontado ao conferir_exigencias_servico_v412.py adaptado em 19/11/2026:
# M4 tira a conferencia da ordem do evento (o assert com a resposta e o ORDEM_SHA16), e a condicao esperada e' a do nome novo ("a ordem de ..."); M5 poe no recibo do religamento a data da ordem da v411 (12/11/2026); M6 enfia um rotulo no nome do arquivo da ORDEM DIRETA que o recibo da parada abre (o nome e' lido do texto do script, nunca digitado aqui).
# M1, M2 e M3 seguem como estavam (os alvos foram conferidos no texto dos scripts adaptados). Sem o delta (o modo de ensaio do topo proposto era da v411): o resultado vai sempre ao lado. Exige V412_AUTORIZACAO_OPERADOR no ambiente (o MESMO texto que a gerencia passa aos recibos):
# sem ele o controle sem mutacao reprova no AUT e nada se prova. A copia do conferidor que termina sem gravar a saida e' falha VISIVEL, com o stderr dela (antes era um traceback do json.load).
# (historico: molde v411/bancada_B3_servico/controle_negativo/mutar_conferidor_v411.py, que herdou o corpo da v410 e da v406; da v411 vem a remocao, no fim, do sandbox curto C:\t\vb23 que esta corrida cria, se ficou vazio: o B(n) pre-selo recusa rodar com ele existente)
"""mutar_conferidor_v412.py -- CONTROLE NEGATIVO do conferidor (conferir_exigencias_servico_v412.py). NADA do servico e' executado e nenhum script real e' alterado.
Cada mutacao roda SOZINHA numa pasta TEMPORARIA nova (copia dos tres scripts derivados da v412 + a mutacao + uma copia do conferidor apontada para elas); antes, o controle sem mutacao (os tres scripts reais) tem de dar rc 0,
e depois o conferidor tem de FALHAR (rc 1) em cada mutacao, e a condicao que falha tem de ser a que aquela mutacao fere:
  M1  recibo_parada_v412.py      : o `assert AUT` passa para DEPOIS da criacao do socket (E/S antes da exigencia da autorizacao);
  M2  recibo_religamento_v412.py : a leitura da variavel de ambiente volta a V411_AUTORIZACAO_OPERADOR (nome da versao anterior sobrando);
  M3  evento_c1_b3_v412.py       : o `assert os.path.isfile(ESP)` passa para o FIM, depois do subprocess.run que anota no quadro;
  M4  recibo_parada_v412.py      : sai a conferencia da ordem do evento (o assert com a resposta, o ORDEM_SHA16, a data e o numero do evento): qualquer texto de autorizacao passaria;
  M5  recibo_religamento_v412.py : volta como texto no script a data de uma ordem anterior (12/11/2026, a da v411);
  M6  recibo_parada_v412.py      : o caminho do arquivo da ORDEM DIRETA vira um nome que NAO existe (um rotulo de versao enfiado no nome: o tipo de defeito que uma subida mecanica de rotulo introduz).
Grava RESULTADO_CONTROLE_NEGATIVO_v412.json ao lado (nao sobrescreve) com os diffs das mutacoes e as condicoes que falharam. Nao deixa nenhum script mutado em disco (as pastas temporarias somem).
uso: V412_AUTORIZACAO_OPERADOR=<o texto que a gerencia passa aos recibos> python -I -B -X utf8 mutar_conferidor_v412.py   (a variavel V412_MUTAR_TEMP muda a pasta temporaria; o padrao e' o sandbox curto da cadeia, C:\\t\\vb23, que a cadeia limpa depois)"""
import difflib
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
SRV = os.path.dirname(HERE)                         # ...\v412\bancada_B3_servico
V = os.path.dirname(SRV)                            # ...\cadeia_de_selo\v412
V14 = os.path.join(os.path.dirname(V), "v411")
sha = lambda b: hashlib.sha256(b).hexdigest()
NOMES = ("evento_c1_b3_v412.py", "recibo_parada_v412.py", "recibo_religamento_v412.py")
TEMP_DIR = os.environ.get("V412_MUTAR_TEMP") or "C:" + os.sep + "t" + os.sep + "vb23"   # o sandbox curto da cadeia (some ao sair do with)
assert os.environ.get("V412_AUTORIZACAO_OPERADOR", "").strip(), "defina V412_AUTORIZACAO_OPERADOR com o MESMO texto que a gerencia passa aos recibos: sem ele o controle sem mutacao reprova no AUT do conferidor e nada se prova"


def ler(p):
    return open(p, encoding="utf-8").read()


def gravar(p, t):
    with open(p, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(t)


def so_uma_linha(t, prefixo):
    linha = [x for x in t.splitlines(True) if x.startswith(prefixo)]
    assert len(linha) == 1, (prefixo, len(linha))
    return linha[0]


def m1(t):   # o assert AUT depois do socket
    linha = so_uma_linha(t, "assert AUT,")
    assert t.count("s.close()\n") == 1
    return t.replace(linha, "").replace("s.close()\n", "s.close()\n" + linha, 1)


def m2(t):   # nome da versao anterior na leitura da variavel
    a = 'os.environ.get("V412_AUTORIZACAO_OPERADOR"'
    assert t.count(a) == 1
    return t.replace(a, 'os.environ.get("V411_AUTORIZACAO_OPERADOR"', 1)


def m3(t):   # o assert do ESPERADOS no fim
    linha = so_uma_linha(t, "assert os.path.isfile(ESP)")
    return t.replace(linha, "") + linha


def m4(t):   # sai a conferencia da ordem do evento (o assert com a resposta, o ORDEM_SHA16, a data e o numero do evento)
    return t.replace(so_uma_linha(t, "assert FRASE_DA_ORDEM in ORDEM_BYTES"), "")


def m5(t):   # a data de uma ordem anterior (a da v411) de volta, como texto
    a = '"""10-ter da v412'
    assert t.count(a) == 1
    return t.replace(a, a + " (autorizacao de 12/11/2026)", 1)


RX_DIRETA = re.compile(r'("iald_v412_20261119", "bench", ")(OPERADOR_\d\d[a-z]{3}_)([^"]*")')   # (so' o caminho que o script ABRE: ORDEM_DIRETA = os.path.join(D, ..., "bench", "<nome>"))


def m6(t):   # o nome do arquivo da ORDEM DIRETA vira um inexistente (um rotulo de versao enfiado no nome), o tipo de defeito que uma subida mecanica de rotulo introduz
    achados = RX_DIRETA.findall(t)
    assert len(achados) == 1, ("o caminho da ordem direta nao esta uma (e so' uma) vez no script", len(achados))
    return RX_DIRETA.sub(lambda m_: m_.group(1) + m_.group(2) + "v412_" + m_.group(3), t, count=1)


# (nome, script, funcao, o comeco do nome da condicao do conferidor que aquela mutacao fere)
MUTACOES = [("M1_assert_AUT_depois_do_socket", "recibo_parada_v412.py", m1, "recibo_parada_v412.py: nenhuma chamada de E/S antes do assert AUT"),
            ("M2_nome_da_versao_anterior_na_variavel", "recibo_religamento_v412.py", m2, "recibo_religamento_v412.py: ha a atribuicao AUT"),
            ("M3_assert_do_ESPERADOS_depois_do_subprocess", "evento_c1_b3_v412.py", m3, "evento: assert os.path.isfile(ESP)"),
            ("M4_sem_a_conferencia_da_ordem_do_evento", "recibo_parada_v412.py", m4, "recibo_parada_v412.py: a ordem de "),
            ("M5_data_da_ordem_da_v411_no_script", "recibo_religamento_v412.py", m5, "recibo_religamento_v412.py: nenhum texto, data ou hash de autorizacao anterior"),
            ("M6_arquivo_da_ordem_direta_inexistente_no_caminho", "recibo_parada_v412.py", m6, "recibo_parada_v412.py: a ordem direta do operador e' citada")]
CONF = ler(os.path.join(SRV, "conferir_exigencias_servico_v412.py"))
a = "V = os.path.dirname(HERE)\n"
assert CONF.count(a) == 1
CONF = CONF.replace(a, "V = " + repr(V) + "\n")   # o conferidor copiado: HERE = a pasta temporaria (os scripts), V e V14 = as pastas reais v412 e v411
a = 'V14 = os.path.join(os.path.dirname(V), "v411")'
assert CONF.count(a) == 1
CONF = CONF.replace(a, "V14 = " + repr(V14))


def rodar(tmp, nome_do_script=None, novo=None):
    """copia os tres scripts reais para tmp (um deles mutado, se pedido) e roda a copia do conferidor; devolve (rc, condicoes que falharam, n, n_ok)"""
    for n in NOMES:
        shutil.copyfile(os.path.join(SRV, n), os.path.join(tmp, n))
    if nome_do_script:
        gravar(os.path.join(tmp, nome_do_script), novo)
    gravar(os.path.join(tmp, "conferir_mut.py"), CONF)
    r = subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", os.path.join(tmp, "conferir_mut.py")], capture_output=True, text=True, encoding="utf-8", env=dict(os.environ))   # (o AUT do ambiente vai a copia do conferidor; ela grava so' na pasta temporaria)
    saida_p = os.path.join(tmp, "CONFERENCIA_EXIGENCIAS_SERVICO_v412.json")
    if not os.path.isfile(saida_p):
        raise SystemExit("a copia do conferidor terminou sem gravar a saida (rc %r) em %s; stderr: %s" % (r.returncode, tmp, (r.stderr or "")[-1500:]))
    saida = json.load(open(saida_p, encoding="utf-8"))
    return r.returncode, [{"nome": x["nome"], "observado": x["observado"]} for x in saida["condicoes"] if not x["ok"]], saida["n_condicoes"], saida["n_condicoes_ok"]


CRIOU_SANDBOX = not os.path.exists(TEMP_DIR)
os.makedirs(TEMP_DIR, exist_ok=True)
with tempfile.TemporaryDirectory(dir=TEMP_DIR) as tmp:
    rc0, falhas0, n0, nok0 = rodar(tmp)   # o controle SEM mutacao: os scripts reais passam (senao a deteccao abaixo nao prova nada)
resultados = {}; diffs = {}
for k, n, fn, esperada in MUTACOES:
    with tempfile.TemporaryDirectory(dir=TEMP_DIR) as tmp:
        original = ler(os.path.join(SRV, n)); novo = fn(original)
        assert novo != original, ("a mutacao nao mudou nada", k)
        diffs[k] = "".join(difflib.unified_diff(original.splitlines(True), novo.splitlines(True), fromfile="real/" + n, tofile="mutado/" + n))
        rc, falhas, nn, nok = rodar(tmp, n, novo)
    resultados[k] = {"script": n, "rc": rc, "n_condicoes": nn, "n_condicoes_ok": nok, "condicoes_que_falharam": falhas, "condicao_esperada": esperada,
                     "pegou_a_condicao_esperada": any(f["nome"].startswith(esperada) for f in falhas), "pegou": rc == 1 and any(f["nome"].startswith(esperada) for f in falhas)}
SANDBOX = {"caminho": TEMP_DIR, "existia_antes": not CRIOU_SANDBOX, "criado_aqui": CRIOU_SANDBOX, "vazio_no_fim": None, "removido_no_fim": False}
if CRIOU_SANDBOX:   # so' o que ESTA corrida criou, e so' se ficou vazio (os.rmdir recusa pasta com conteudo): o molde deixava C:\t\vb23 vazio e o B(n) pre-selo recusa rodar com ele existente
    SANDBOX["vazio_no_fim"] = not os.listdir(TEMP_DIR)
    if SANDBOX["vazio_no_fim"]:
        os.rmdir(TEMP_DIR)
        SANDBOX["removido_no_fim"] = True
res = {"contrato": "RESULTADO_CONTROLE_NEGATIVO_v412", "sandbox_curto": SANDBOX, "script": {"path": os.path.abspath(__file__), "sha256": sha(open(os.path.abspath(__file__), "rb").read())},
       "conferidor": {"path": os.path.join(SRV, "conferir_exigencias_servico_v412.py"), "sha256": sha(open(os.path.join(SRV, "conferir_exigencias_servico_v412.py"), "rb").read())},
       "controle_sem_mutacao": {"rc": rc0, "esperado_rc": 0, "n_condicoes": n0, "n_condicoes_ok": nok0, "condicoes_que_falharam": falhas0},
       "mutacoes": list(resultados), "esperado_rc": 1, "resultados": resultados, "rc_do_conferidor_por_mutacao": {k: v["rc"] for k, v in resultados.items()},
       "falhas_por_mutacao": {k: [f["nome"] for f in v["condicoes_que_falharam"]] for k, v in resultados.items()},
       "toda_mutacao_foi_pega": rc0 == 0 and all(v["pegou"] for v in resultados.values()),
       "diffs_das_mutacoes": diffs, "escopo": "nada do servico foi executado; nenhum script real foi alterado; as pastas temporarias foram apagadas; NOT_FALSIFIED nao e creditacao; o gate nao se move"}
OUT_DIR = HERE   # (v412) sem o delta: o modo de ensaio do topo proposto era da v411; o resultado vai sempre ao lado
dest = os.path.join(OUT_DIR, "RESULTADO_CONTROLE_NEGATIVO_v412.json")
if os.path.exists(dest):
    raise SystemExit("ja existe, nao sobrescrevo: " + dest)
with open(dest + ".tmp", "w", encoding="utf-8", newline="\n") as fh:
    fh.write(json.dumps(res, ensure_ascii=False, indent=1) + "\n")
os.replace(dest + ".tmp", dest)
print("controle sem mutacao: rc", rc0, "(%d/%d condicoes ok)" % (nok0, n0), "| toda mutacao pega:", res["toda_mutacao_foi_pega"])
for k, v in resultados.items():
    print(" ", k, "-> rc", v["rc"], "|", len(v["condicoes_que_falharam"]), "condicao(oes) falhou(aram) | pegou a esperada:", v["pegou_a_condicao_esperada"])
print(dest, sha(open(dest, "rb").read())[:16])
sys.exit(0 if res["toda_mutacao_foi_pega"] else 1)
