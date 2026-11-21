# -*- coding: utf-8 -*-
# [ADAPTADO v412, 19/11/2026, claude-site-custodia (construtor), a servico da gerencia c1] sobre a subida mecanica de rotulo v411 -> v412 (a copia de bytes dela fica ao lado: conferir_exigencias_servico_v412.py.bak_20261119_bump; ela nem importava, porque o delta_v412 traz FALA_ORDEM_V412 = None).
# A ORDEM da v412 e' a autorizacao do operador ao ciclo da Bancada, registrada no evento 1687 do quadro: a seq e' LIDA dos dois recibos (SEQ_ORDEM, por ast; tem de ser a mesma nos dois), o evento e' lido do livro do quadro, o recibo da resposta e' conferido pelo sha256 que o evento registra, e a resposta, o sha16 e a data saem do recibo e do evento (nada digitado aqui);
# as datas do dia 01 ao dia anterior ao do evento nao podem sobrar nos dois recibos. Na v412 o orquestrador nao roda o B(n): o AUT que a gerencia passa aos dois recibos e' conferido no ambiente deste conferidor (V412_AUTORIZACAO_OPERADOR, o MESMO texto). O recibo da parada tem dois modos (pelo_pid e ja_fora_do_ar): o conferidor exige os dois, a escolha explicita e que o ja_fora_do_ar nao finja parada.
# Ao lado do evento, os dois recibos citam a ORDEM DIRETA do operador do mesmo dia (o arquivo da fala em work\iald_v412_20261119\bench, que manda executar o evento): o conferidor le o caminho que cada recibo abre (o mesmo nos dois), confere que o arquivo existe, e' do dia do evento e nomeia o evento e a v412, que o assert dela vem DEPOIS da conferencia do evento (que segue inteira) e que o AUT traz a fala e o sha16 dela.
# O estado do evento e' o pos-selo (o um.py do Nos JA e' o candidato da v412: a guarda do candidato deixa anotar); os recibos REAIS de referencia sao os da v411; o modo de ensaio do topo proposto (especifico da v411, lido do delta dela) nao e' herdado: a saida vai sempre para esta pasta.
# (historico: molde v411/bancada_B3_servico/conferir_exigencias_servico_v411.py, que herdou o corpo da v410 e da adaptacao da v408 [fork C], conferido de versao a versao; diffs desta adaptacao em v412/revisao_19nov/)
"""conferir_exigencias_servico_v412.py -- SO LEITURA (ast + texto; o livro do quadro, os recibos de entrada e o diagnostico sao LIDOS): NADA e' executado (nem parada, nem religamento, nem evento).
Confere nos tres scripts derivados da v412 (evento_c1_b3_v412.py, recibo_parada_v412.py, recibo_religamento_v412.py):
  (a) parada e religamento EXIGEM V412_AUTORIZACAO_OPERADOR: a atribuicao `AUT = os.environ.get("V412_AUTORIZACAO_OPERADOR", "").strip()` e o `assert AUT, ...` seguinte sao as UNICAS coisas
      executaveis antes de qualquer E/S (socket, subprocess, open, urlopen, json.load/dumps): se a variavel falta, o script cai no assert antes de tocar em qualquer coisa; nenhum nome da versao anterior sobrou;
  (b) o evento le o candidato_sha16 de ESPERADOS_v412.json em tempo de execucao: o `assert os.path.isfile(ESP)` e o assert do candidato vem ANTES do subprocess.run que anota no quadro; nenhum hash literal;
      estado pos-selo: o um.py do Nos JA e' o candidato da v412 (instalado e selado), e a guarda do candidato deixa o evento anotar (e' o estado em que a gerencia o emite, depois do ENSAIO e antes do APLICAR);
  (c) as chaves e a ordem do dict `rec` dos dois recibos = as dos recibos REAIS da v411 (RECIBO_PARADA_v411.json, RECIBO_RELIGAMENTO_v411.json);
  (d) os recibos da v412 ainda NAO existem (nada foi executado); os insumos que os scripts leem existem (RECIBO_RELIGAMENTO_v411.json com pid e no_ar_desde, o recibo do B(n) da v411 e o diagnostico anterior ao ciclo);
  (e) a autorizacao e' a do operador ao ciclo da Bancada (o evento SEQ_ORDEM, lido dos dois recibos): depois do assert AUT, parada e religamento leem o evento do livro do quadro, conferem o recibo da resposta pelo sha256 que o evento registra
      e exigem no texto passado a resposta inteira (lida do recibo), o sha16 do recibo, a data e o numero do evento; nenhuma data (do dia 01 ao dia anterior ao do evento) nem hash de autorizacao anterior sobrou nos recibos;
      ao lado do evento, a ORDEM DIRETA do operador do mesmo dia (o arquivo da fala que cada recibo abre, o mesmo nos dois, que nomeia o evento e a v412) e' conferida DEPOIS da do evento, que segue inteira;
      o AUT que a gerencia passa (V412_AUTORIZACAO_OPERADOR no ambiente deste conferidor) traz tudo isso, e tambem a fala e o sha16 da ordem direta; o religamento confere o deployment servido (B<n>-v412-<data>-R1, o que o APLICAR deixou) e a parada le o recibo do religamento da v411;
  (f) a parada tem dois modos, escolhidos por V412_PARADA (pelo_pid | ja_fora_do_ar) e nunca presumidos: o ja_fora_do_ar recusa PID parado no ambiente, le o diagnostico do evento que o da ordem complementa pelo sha256 que aquele evento registra e diz que nada foi parado.
Grava CONFERENCIA_EXIGENCIAS_SERVICO_v412.json ao lado (nao sobrescreve). uso: V412_AUTORIZACAO_OPERADOR=<o texto que a gerencia passara aos recibos> python -I -B -X utf8 conferir_exigencias_servico_v412.py"""
import ast
import glob
import hashlib
import json
import os
import re
import sys

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(HERE)
V14 = os.path.join(os.path.dirname(V), "v411")
NOS = os.path.join("C:" + os.sep, "IALD", "Artigo", "Haja_Luz", "A Ponte e o Um", "Nós")
QUADRO = os.path.join("C:" + os.sep, "IALD", "PROGRAMA_IALD", "eventos.jsonl")
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()

IO = {"socket", "subprocess", "open", "urlopen", "load", "loads", "dump", "dumps", "replace", "run", "connect_ex", "write", "read", "glob", "isfile", "exists"}
checks = []


def chk(nome, ok, observado, esperado=True):
    checks.append({"nome": nome, "ok": bool(ok), "observado": observado, "esperado": esperado})


def chamadas(no):
    """nomes das chamadas (a.b.c -> 'c' e 'a.b.c') dentro de um no."""
    out = []
    for n in ast.walk(no):
        if isinstance(n, ast.Call):
            f = n.func
            if isinstance(f, ast.Name):
                out.append(f.id)
            elif isinstance(f, ast.Attribute):
                out.append(f.attr)
    return out


def corpo(nome):
    p = os.path.join(HERE, nome)
    txt = open(p, encoding="utf-8").read()
    return p, txt, ast.parse(txt)


def e_assert_aut(n):
    return isinstance(n, ast.Assert) and isinstance(n.test, ast.Name) and n.test.id == "AUT"


def e_atrib_aut(n):
    if not (isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "AUT" for t in n.targets)):
        return False
    u = ast.unparse(n.value).replace("'", '"')      # ast.unparse escreve aspas simples
    return u == 'os.environ.get("V412_AUTORIZACAO_OPERADOR", "").strip()'


def chaves_do_rec(arv):
    for n in ast.walk(arv):
        if isinstance(n, ast.Assign) and isinstance(n.value, ast.Dict) and any(isinstance(t, ast.Name) and t.id == "rec" for t in n.targets):
            return [k.value for k in n.value.keys if isinstance(k, ast.Constant)]
    return None


def seq_do_script(arv):
    """a seq do evento da ordem que o script le (SEQ_ORDEM = <int>, no nivel do modulo), lida por ast (nunca digitada aqui)."""
    for n in arv.body:
        if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "SEQ_ORDEM" for t in n.targets) and isinstance(n.value, ast.Constant) and isinstance(n.value.value, int) and not isinstance(n.value.value, bool):
            return n.value.value
    return None


def evento(seq):
    """(o evento `seq` do livro do quadro, quantas linhas tem essa seq): linha que nao le como JSON nao conta."""
    achados = []
    with open(QUADRO, encoding="utf-8") as fh:
        for linha in fh:
            linha = linha.strip()
            if not linha.startswith("{"):
                continue
            try:
                e_ = json.loads(linha)
            except ValueError:
                continue
            if e_.get("seq") == seq:
                achados.append(e_)
    return (achados[0] if len(achados) == 1 else None), len(achados)


def no_modulo(mod, pred):
    return next((i for i, n in enumerate(mod) if pred(n)), None)


# ---- a ORDEM da v412: a seq e' LIDA dos dois recibos (tem de ser uma so'), o evento sai do livro do quadro e o recibo da resposta confere pelo sha256 que o evento registra
SEQS = {nome: seq_do_script(corpo(nome)[2]) for nome in ("recibo_parada_v412.py", "recibo_religamento_v412.py")}
SEQ = SEQS["recibo_parada_v412.py"] if (len(set(SEQS.values())) == 1 and None not in SEQS.values()) else None
EV, N_EV = evento(SEQ) if SEQ is not None else (None, 0)
DD = (EV or {}).get("dados") or {}
ORDEM_ARQ = DD.get("recibo")
ord_ok = bool(EV) and EV.get("tipo") == "AVISO_AUTORIZACAO_RECEBIDA" and DD.get("versao") == "v412" and DD.get("unidade") == "F0.6" and bool(ORDEM_ARQ) and os.path.isfile(ORDEM_ARQ) and sha(ORDEM_ARQ) == DD.get("sha256")
ord16 = sha(ORDEM_ARQ)[:16] if ord_ok else None
FRASE_DA_ORDEM = str(json.loads(open(ORDEM_ARQ, "rb").read().decode("utf-8"))["bench"]["answer"]).strip() if ord_ok else None
if EV and re.fullmatch(r"\d{4}-\d\d-\d\d", str(EV.get("quando", ""))[:10]):
    ORDEM_DATA = "%s/%s/%s" % (EV["quando"][8:10], EV["quando"][5:7], EV["quando"][0:4])            # a data da ordem, lida do evento (19/11/2026)
    DATAS_ANTERIORES = ["%02d/%s/%s" % (d_, EV["quando"][5:7], EV["quando"][0:4]) for d_ in range(1, int(EV["quando"][8:10]))]   # as datas das ordens anteriores do mes (01 ao dia anterior) nao podem sobrar
else:
    ORDEM_DATA, DATAS_ANTERIORES = None, []
# ---- a ORDEM DIRETA do operador, citada ao lado do evento: o caminho que cada recibo abre e' LIDO do texto dele (o mesmo nos dois), resolvido sob work\ como os scripts o resolvem a partir de D; a fala e o sha16 saem do arquivo
RX_DIRETA = re.compile(r'ORDEM_DIRETA = os\.path\.join\(D, "\.\.", "\.\.", "\.\.", "iald_v412_20261119", "bench", "([^"]+)"\)')
DIR_NOMES = {nome: (lambda m_: m_.group(1) if m_ else None)(RX_DIRETA.search(corpo(nome)[1])) for nome in ("recibo_parada_v412.py", "recibo_religamento_v412.py")}
DIR_ARQ_DE = lambda nome_: os.path.join(os.path.dirname(os.path.dirname(V)), "iald_v412_20261119", "bench", nome_)
DIR_NOME = DIR_NOMES["recibo_parada_v412.py"] if (len(set(DIR_NOMES.values())) == 1 and None not in DIR_NOMES.values()) else None
DIR_ARQ = DIR_ARQ_DE(DIR_NOME) if DIR_NOME else None
FALA_DIR = open(DIR_ARQ, "rb").read().decode("utf-8").strip() if (DIR_ARQ and os.path.isfile(DIR_ARQ)) else None
DIR16 = sha(DIR_ARQ)[:16] if FALA_DIR is not None else None
_m_dia_dir = re.match(r"OPERADOR_(\d\d)nov_", DIR_NOME or "")
dir_ok = (FALA_DIR is not None and len(FALA_DIR) >= 20 and SEQ is not None and ("evento %d" % SEQ) in FALA_DIR and "v412" in FALA_DIR
          and bool(_m_dia_dir) and ORDEM_DATA is not None and _m_dia_dir.group(1) == ORDEM_DATA[0:2] and ORDEM_DATA[3:5] == "11")   # do mesmo dia do evento (o nome do arquivo diz <dd>nov)
reais = {"recibo_parada_v412.py": os.path.join(V14, "bancada_B3_servico", "RECIBO_PARADA_v411.json"), "recibo_religamento_v412.py": os.path.join(V14, "bancada_B3_servico", "RECIBO_RELIGAMENTO_v411.json")}
saidas = {"recibo_parada_v412.py": "RECIBO_PARADA_v412.json", "recibo_religamento_v412.py": "RECIBO_RELIGAMENTO_v412.json"}
arquivos = {}
for nome in ("recibo_parada_v412.py", "recibo_religamento_v412.py"):
    p, txt, arv = corpo(nome)
    arquivos[nome] = {"path": p, "sha256": sha(p), "bytes": os.path.getsize(p)}
    mod = arv.body
    i_atrib = no_modulo(mod, e_atrib_aut)
    i_assert = no_modulo(mod, e_assert_aut)
    chk(nome + ": ha a atribuicao AUT = os.environ.get(V412_AUTORIZACAO_OPERADOR).strip()", i_atrib is not None, i_atrib)
    chk(nome + ": o assert AUT vem logo depois da atribuicao (sem nada entre)", i_atrib is not None and i_assert == i_atrib + 1, [i_atrib, i_assert])
    antes = mod[:i_assert] if i_assert is not None else mod
    io_antes = sorted({c for n in antes for c in chamadas(n) if c in IO})
    chk(nome + ": nenhuma chamada de E/S antes do assert AUT (so imports, D e AUT)", i_assert is not None and not io_antes, io_antes, [])
    chk(nome + ": V412_AUTORIZACAO_OPERADOR aparece 2 vezes (leitura e mensagem do assert)", txt.count("V412_AUTORIZACAO_OPERADOR") == 2, txt.count("V412_AUTORIZACAO_OPERADOR"), 2)
    chk(nome + ": nenhum nome da versao anterior sobrou (V411_AUTORIZACAO_OPERADOR, RECIBO_*_v411.json como saida)", "V411_AUTORIZACAO_OPERADOR" not in txt and ('"%s"' % saidas[nome].replace("v412", "v411")) not in txt,
        ["V411_AUTORIZACAO_OPERADOR" in txt, ('"%s"' % saidas[nome].replace("v412", "v411")) in txt], [False, False])
    chk(nome + ": a frase 'por autorizacao geral do operador' nao existe", "por autorizacao geral do operador" not in txt, "por autorizacao geral do operador" in txt, False)
    chk(nome + ": grava so' em " + saidas[nome] + " e recusa sobrescrever (assert not os.path.exists)", ('"%s"' % saidas[nome]) in txt and "assert not os.path.exists(p)" in txt,
        [('"%s"' % saidas[nome]) in txt, "assert not os.path.exists(p)" in txt])
    k_novo, k_real = chaves_do_rec(arv), list(json.load(open(reais[nome], encoding="utf-8")).keys())
    chk(nome + ": chaves do dict rec (ordem) = chaves do recibo REAL da v411", k_novo == k_real, [k_novo, k_real], "listas iguais")
    # (v412) a subida mecanica apontava para um arquivo de fala com rotulo v412 que nao existe: o script agora le a ordem do livro do quadro, pela seq; confere que a seq e' a mesma nos dois e que o evento e' o aviso da autorizacao da v412
    chk(nome + ": o evento da ordem que o script le (SEQ_ORDEM, lido por ast) e' o mesmo nos dois recibos e, no livro do quadro, e' UM aviso da autorizacao do operador ao ciclo da Bancada da v412 (F0.6), com o recibo da resposta conferindo pelo sha256 que o evento registra e a resposta com 20 caracteres ou mais",
        SEQS[nome] is not None and SEQ is not None and N_EV == 1 and ord_ok and FRASE_DA_ORDEM is not None and len(FRASE_DA_ORDEM) >= 20, [SEQS, N_EV, (EV or {}).get("tipo"), DD.get("versao"), DD.get("unidade"), ord16])
    i_sha = no_modulo(mod, lambda n: isinstance(n, ast.Assert) and 'DD["sha256"]' in ast.unparse(n.test).replace("'", '"') and "hashlib.sha256(ORDEM_BYTES)" in ast.unparse(n.test))
    i_ordem = no_modulo(mod, lambda n: isinstance(n, ast.Assert) and "ORDEM_SHA16" in ast.unparse(n.test))
    chk(nome + ": a ordem de %s (a autorizacao ao ciclo da Bancada, evento %s) e' conferida: DEPOIS do assert AUT, o recibo da resposta pelo sha256 que o evento registra e o assert com ORDEM_SHA16, a resposta, a data e o numero do evento no texto passado" % (ORDEM_DATA, SEQ),
        None not in (i_assert, i_sha, i_ordem) and i_assert < i_sha < i_ordem and "eventos.jsonl" in txt and 'DD["recibo"]' in txt and '"evento %d" % SEQ_ORDEM' in txt and "ORDEM_DATA in AUT" in txt and "FRASE_DA_ORDEM in AUT" in txt, [i_assert, i_sha, i_ordem])
    i_dir = no_modulo(mod, lambda n: isinstance(n, ast.Assert) and "ORDEM_DIRETA_SHA16" in ast.unparse(n.test))
    chk(nome + ": a ordem direta do operador e' citada ao lado do evento da ordem: o arquivo que o script abre (ORDEM_DIRETA, em work\\iald_v412_20261119\\bench) existe, e' o mesmo nos dois recibos e e' do dia do evento; a fala nomeia o evento e a v412; o assert com ORDEM_DIRETA_SHA16 (a fala inteira e o sha16 no texto passado) vem DEPOIS da conferencia do evento, que segue inteira",
        DIR_NOMES[nome] is not None and os.path.isfile(DIR_ARQ_DE(DIR_NOMES[nome])) and DIR_NOME is not None and dir_ok and None not in (i_ordem, i_dir) and i_ordem < i_dir
        and "hashlib.sha256(ORDEM_DIRETA_BYTES)" in txt and "FALA_DIRETA in AUT" in txt and "ORDEM_DIRETA_SHA16 in AUT" in txt and '("evento %d" % SEQ_ORDEM) in FALA_DIRETA' in txt,
        [DIR_NOMES[nome], DIR16, dir_ok, i_ordem, i_dir])
    chk(nome + ": nenhum texto, data ou hash de autorizacao anterior sobrou (as datas do dia 01 ao dia anterior ao do evento; nenhum sha de 16 hex digitado)", ORDEM_DATA is not None and all(d_ not in txt for d_ in DATAS_ANTERIORES) and re.search(r"[0-9a-f]{16}", txt) is None, [[d_ for d_ in DATAS_ANTERIORES if d_ in txt], re.findall(r"[0-9a-f]{16}", txt), len(DATAS_ANTERIORES)], [[], [], "as datas do mes antes do dia do evento"])
    if nome == "recibo_parada_v412.py":
        chk(nome + ": le o recibo do religamento da v411 (RECIBO_RELIGAMENTO_v411.json: pid e no_ar_desde), nao depende de RELIGAMENTO_PREVIO_02nov.json (que nao existe na v412), e no modo pelo_pid o PID parado vem de V412_PID_PARADO", "RECIBO_RELIGAMENTO_v411.json" in txt and 'rel411["no_ar_desde"]' in txt and "RELIGAMENTO_PREVIO" not in txt.split('"""', 2)[2] and "V412_PID_PARADO" in txt and "V412_PID_PARADO_CRIADO" in txt, True)
        i_modo = no_modulo(mod, lambda n: isinstance(n, ast.Assert) and ast.unparse(n.test).replace("'", '"') == 'MODO in ("pelo_pid", "ja_fora_do_ar")')
        i_sock = no_modulo(mod, lambda n: isinstance(n, ast.Assign) and "socket.socket()" in ast.unparse(n.value))
        chk(nome + ": o modo da parada e' escolhido por V412_PARADA (pelo_pid | ja_fora_do_ar) e nunca presumido: o assert do modo vem DEPOIS da conferencia da ordem e ANTES da sonda da porta", 'os.environ.get("V412_PARADA", "").strip()' in txt and None not in (i_ordem, i_modo, i_sock) and i_ordem < i_modo < i_sock, [i_ordem, i_modo, i_sock])
        chk(nome + ": no modo ja_fora_do_ar o recibo nao finge parada: recusa V412_PID_PARADO e V412_PID_PARADO_CRIADO no ambiente, le o diagnostico do evento que o da ordem complementa pelo sha256 que aquele evento registra, exige zero processo no diagnostico e diz que NADA foi parado",
            'assert not os.environ.get("V412_PID_PARADO", "").strip()' in txt and '"em_complemento_ao_evento"' in txt and 'DG["sha256"]' in txt and '"processos_correspondentes"' in txt and "NADA foi parado por esta cadeia" in txt and "nenhum PID foi parado" in txt, True)
    else:
        chk(nome + ": confere o deployment servido contra o do APLICAR (B<n>-v412-<data>-R1; n = a geracao anterior, lida do recibo do B(n) da v411, + 1) e a versao servida v412", "dep_esp" in txt and "-v412-" in txt and 'c.get("deployment_id") == dep_esp' in txt and 'c.get("canonical_version") == "v412"' in txt and "RECIBO_SINCRONIZACAO_v411_*.json" in txt, True)
    chk(nome + ": o recibo da v412 ainda nao existe (nada foi executado)", not os.path.exists(os.path.join(HERE, saidas[nome])), os.path.exists(os.path.join(HERE, saidas[nome])), False)
# ---- o evento
pe, te, ae = corpo("evento_c1_b3_v412.py")
arquivos["evento_c1_b3_v412.py"] = {"path": pe, "sha256": sha(pe), "bytes": os.path.getsize(pe)}
mod = ae.body


def idx(pred):
    return next((i for i, n in enumerate(mod) if pred(n)), None)


i_isfile = idx(lambda n: isinstance(n, ast.Assert) and "os.path.isfile(ESP)" in ast.unparse(n.test))
i_cand = idx(lambda n: isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "CAND16" for t in n.targets))
i_conf = idx(lambda n: isinstance(n, ast.Assert) and "startswith(CAND16)" in ast.unparse(n.test))
i_run = idx(lambda n: isinstance(n, ast.Assign) and "subprocess.run" in ast.unparse(n.value))
chk("evento: assert os.path.isfile(ESP) < leitura de CAND16 < assert startswith(CAND16) < subprocess.run (anotar no quadro)", None not in (i_isfile, i_cand, i_conf, i_run) and i_isfile < i_cand < i_conf < i_run,
    [i_isfile, i_cand, i_conf, i_run], "ordem crescente")
chk("evento: ESP = ..\\ESPERADOS_v412.json e le o campo candidato_sha16", 'os.path.join(D, "..", "ESPERADOS_v412.json")' in te and '["candidato_sha16"]' in te, True)
chk("evento: nenhum hash literal (16 a 64 hex entre aspas)", re.search(r'"[0-9a-f]{16,64}"', te) is None, re.findall(r'"[0-9a-f]{16,64}"', te), [])
chk("evento: V412_AUTORIZACAO_OPERADOR nao e usada (o evento nao exige a variavel; so' parada e religamento)", "V412_AUTORIZACAO_OPERADOR" not in te, "V412_AUTORIZACAO_OPERADOR" in te, False)
chk("evento: versao v412, acao sincronizacao, unidade F0.6, tipo SINCRONIZACAO_BANCADA", '"versao": "v412"' in te and '"acao": "sincronizacao"' in te and '"unidade": "F0.6"' in te and '"SINCRONIZACAO_BANCADA"' in te, True)
esp_p = os.path.join(V, "ESPERADOS_v412.json")
cand16_ = json.load(open(esp_p, encoding="utf-8"))["candidato_sha16"] if os.path.exists(esp_p) else None
um_nos16_ = sha(os.path.join(NOS, "um.py"))[:16]
chk("estado pos-selo: ESPERADOS_v412.json presente e o um.py do Nos E' o candidato dele (a v412 instalada e selada): a guarda do candidato deixa o evento anotar, que e' o estado em que a gerencia o emite (depois do ENSAIO, antes do APLICAR)", cand16_ is not None and um_nos16_ == cand16_, [cand16_, um_nos16_], "iguais")
# ---- o AUT que a gerencia passa aos dois recibos (na v412 o orquestrador nao roda o B(n)): o MESMO texto, no ambiente deste conferidor
AUT_AMB = os.environ.get("V412_AUTORIZACAO_OPERADOR", "").strip()
chk("o AUT que a gerencia passa aos dois recibos (V412_AUTORIZACAO_OPERADOR no ambiente deste conferidor) e' a autorizacao ao ciclo da Bancada: traz o sha16 do recibo da resposta (calculado aqui), a resposta inteira, a data e o numero do evento, e, ao lado, a fala inteira e o sha16 da ordem direta; nenhuma data de ordem anterior do mes",
    bool(AUT_AMB) and ord16 is not None and ORDEM_DATA is not None and ord16 in AUT_AMB and FRASE_DA_ORDEM in AUT_AMB and ORDEM_DATA in AUT_AMB and ("evento %d" % SEQ) in AUT_AMB
    and DIR16 is not None and DIR16 in AUT_AMB and FALA_DIR in AUT_AMB and not any(d_ in AUT_AMB for d_ in DATAS_ANTERIORES), [bool(AUT_AMB), ord16, ORDEM_DATA, SEQ, DIR16])
# ---- insumos que os scripts leem
rel8 = os.path.join(V14, "bancada_B3_servico", "RECIBO_RELIGAMENTO_v411.json")
bn8 = sorted(glob.glob(os.path.join(V14, "bancada_B3", "RECIBO_SINCRONIZACAO_v411_*.json")))
chk("insumo da parada: RECIBO_RELIGAMENTO_v411.json existe, e' da porta 18777 e traz pid, no_ar_desde e hora_recibo (o ultimo religamento conhecido; a v412 nao tem RELIGAMENTO_PREVIO)", os.path.isfile(rel8) and (lambda d_: d_.get("porta") == 18777 and str(d_.get("pid", "")).isdigit() and bool(d_.get("no_ar_desde")) and bool(d_.get("hora_recibo")))(json.load(open(rel8, encoding="utf-8"))), rel8)
chk("insumo do religamento: um unico RECIBO_SINCRONIZACAO_v411_*.json em v411\\bancada_B3", len(bn8) == 1, [os.path.basename(x) for x in bn8], 1)
bn9 = sorted(glob.glob(os.path.join(V, "bancada_B3", "RECIBO_SINCRONIZACAO_v412_*.json")))
chk("o recibo do B(n) da v412 ainda nao existe (v412\\bancada_B3 vazia de recibo)", len(bn9) == 0, [os.path.basename(x) for x in bn9], [])
SEQ_DIAG = DD.get("em_complemento_ao_evento")
EVD, N_EVD = evento(SEQ_DIAG) if (isinstance(SEQ_DIAG, int) and not isinstance(SEQ_DIAG, bool)) else (None, 0)
DG = ((EVD or {}).get("dados") or {}).get("diagnostico") or {}
dg_ok = N_EVD == 1 and bool(DG.get("path")) and os.path.isfile(DG["path"]) and sha(DG["path"]) == DG.get("sha256")
DIAG = json.load(open(DG["path"], encoding="utf-8")) if dg_ok else {}
chk("insumo do modo ja_fora_do_ar: o evento que o da ordem complementa registra o diagnostico da Bancada anterior ao ciclo (path e sha256), o arquivo confere pelo sha256 e diz zero processo um_bancada.py, com a hora da observacao",
    dg_ok and (DIAG.get("live") or {}).get("processos_correspondentes") == 0 and bool(DIAG.get("observado_em")), [SEQ_DIAG, DG.get("path"), dg_ok, (DIAG.get("live") or {}).get("processos_correspondentes"), DIAG.get("observado_em")])
res = {"contrato": "CONFERENCIA_EXIGENCIAS_SERVICO_v412", "como": "so leitura (ast + texto; o livro do quadro, os recibos de entrada e o diagnostico lidos); nada foi executado; a producao nao foi tocada", "script": {"path": os.path.abspath(__file__), "sha256": sha(os.path.abspath(__file__))},
       "arquivos": arquivos, "ordem": {"evento": SEQ, "recibo": ORDEM_ARQ, "recibo_sha16": ord16, "data": ORDEM_DATA, "resposta": FRASE_DA_ORDEM, "evento_do_diagnostico": SEQ_DIAG,
                 "ordem_direta": {"arquivo": DIR_ARQ, "sha16": DIR16, "fala": FALA_DIR}},
       "condicoes": checks, "n_condicoes": len(checks), "n_condicoes_ok": sum(1 for c in checks if c["ok"]),
       "exigem_V412_AUTORIZACAO_OPERADOR": {"recibo_parada_v412.py": True, "recibo_religamento_v412.py": True} if all(c["ok"] for c in checks if "AUT" in c["nome"] or "V412_AUTORIZACAO_OPERADOR" in c["nome"]) else "VER condicoes",
       "escopo": "NOT_FALSIFIED nao e creditacao; o gate nao se move"}
dest = os.path.join(HERE, "CONFERENCIA_EXIGENCIAS_SERVICO_v412.json")
if os.path.exists(dest):
    raise SystemExit("ja existe, nao sobrescrevo: " + dest)
with open(dest + ".tmp", "w", encoding="utf-8", newline="\n") as fh:
    fh.write(json.dumps(res, ensure_ascii=False, indent=1) + "\n")
os.replace(dest + ".tmp", dest)
print("%d/%d condicoes ok" % (res["n_condicoes_ok"], res["n_condicoes"]), "| exigem:", res["exigem_V412_AUTORIZACAO_OPERADOR"])
for c in checks:
    if not c["ok"]:
        print("FALHA:", c["nome"], c["observado"])
print(dest, sha(dest)[:16])
sys.exit(0 if res["n_condicoes_ok"] == res["n_condicoes"] else 1)
