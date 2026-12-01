# -*- coding: utf-8 -*-
"""CONFERÊNCIA INDEPENDENTE DO DELTA de um preparo público já publicado (22/10/2026, custódia v396): roda o PRÓPRIO código de
conferir_preparos.py (não importa a guarda nem a máscara), com UMA troca — a lista de arquivos varridos passa a ser o que difere do HEAD do
repositório do preparo (novo ou alterado, segundo o git) — e grava o relatório ao lado, varredura_conferencia_delta_<preparo>.json, com a
lista do que foi conferido. O resto do conferidor vale inteiro (inclusive «índice sem arquivo» sobre o índice todo). Os arquivos que não
mudaram já foram aprovados pela conferência completa de 22/10 e são os mesmos bytes do HEAD publicado.
Uso: conferir_delta.py <pasta_do_preparo> [regiao]   (exit 1 se achar algo)
AO LADO (26/11/2026, claude-site-custodia, C18 v415): o delta não vê o que já está no HEAD; por isso, além do delta, a ÁRVORE INTEIRA do
preparo passa pelo git grep com as regras de texto do próprio conferidor (o convite do TestFlight, o caminho do acompanhamento interno
citado e o código do convite, lido da lista privada pelo conferidor). Achado reprova (exit 1); o git grep que falha PARA, com o relatório
gravado reprovado. A lista privada ausente ou inválida faz o conferidor PARAR com exit 2.
AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b): (1) O que a varredura da árvore inteira NÃO lê (achado I5.6), e quem cobre: o
git grep -I pula todo arquivo que o git julga binário (com NUL), o que inclui o UTF-16, com ou sem BOM; não abre compactado nem PDF do HEAD
(zip, gz, PDF); e não vê o que o .gitignore ignora, como também não o vê o git status, de onde sai o delta. Os binários, o UTF-16 e os
compactados do HEAD são do conferidor por dentro, no modo arvore (o censo do P1 e o do P4); o arquivo ignorado que entra no índice é barrado
no publicador (atualizar_repo_publico.py, o COBERTO: nada entra fora do delta conferido). O que mudou (o delta) passa pelo conferidor
inteiro, que lê o UTF-16, o PDF e os compactados. (2) O git status com rc diferente de 0 PARA; o git grep com rc fora de 0 e 1, ou com
alguma linha no stderr (um arquivo que ele não pôde ler), PARA; o stderr nunca é impresso nem gravado, só a contagem das linhas dele
(achado I5.1). (3) Os padrões vão ao git pela entrada padrão, nunca pela linha de comando; o código do convite é listado como texto fixo,
sem fronteira, e cada arquivo listado é refiltrado pelo _RET_COD do conferidor, com a mesma fronteira (só letra e dígito contam; achado
I5.7). (4) A lista privada de exceções vale também aqui: o arquivo que o caminho citado lista e cuja exceção da classe
caminho_acompanhamento bate (o preparo, o caminho e o sha256 dos bytes da árvore de trabalho; se ele só existir no HEAD, os do blob) conta
no tolerado por sha. (5) O relatório com o nome final é gravado no começo, com aprovado false e o estado em andamento, e só no fim com o
veredito; o trecho do delta grava um parcial, que nunca diz aprovado e é apagado (achado I5.4). (6) As checagens não usam assert (achado
I5.2). Exits: 0 aprovado; 1 reprovado; 2 conferidor cego (lista privada ausente ou inválida, lista de exceções fora do esquema, lista de
terceiros ausente, âncora do conferir_preparos.py ausente ou repetida); 3 falha que PARA (o git status, o git grep ou o git cat-file, a
leitura de um arquivo, uma exceção não prevista), com o relatório gravado reprovado e só o nome do tipo do erro."""
import hashlib, json, os, subprocess, sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
W = Path(__file__).resolve().parent
D = Path(sys.argv[1])
REG = len(sys.argv) > 2 and sys.argv[2] == "regiao"
# AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b): o relatório final e o parcial (o trecho do delta), e o git sempre sem as
# travas opcionais (só leitura)
rp = W / ("varredura_conferencia_delta_%s.json" % D.name)
rpp = W / ("varredura_conferencia_delta_%s.parcial.json" % D.name)
_GIT = ["git", "--no-optional-locks", "-C", str(D)]
_ENV = dict(os.environ, GIT_OPTIONAL_LOCKS="0")
ROT_GIT_STATUS = "delta não conferido (o git status falhou)"
ROT_GIT_GREP = "árvore inteira não conferida (o git grep falhou)"


class _Parar(Exception):
    """(27/11/2026, P0b) a conferência não pode seguir: PARAR com o exit dado (2 cego, 3 falha) e o relatório gravado reprovado."""

    def __init__(self, cod, regra, msg):
        super().__init__(msg)
        self.cod, self.regra = cod, regra


def _exige(cond, cod, regra, msg):
    """(27/11/2026, P0b; achado I5.2) a checagem que o assert fazia, sem sumir com python -O."""
    if not cond:
        raise _Parar(cod, regra, msg)


def _gravar(r):
    """(27/11/2026, P0b) o relatório final, por temporário e troca: nunca fica pela metade."""
    tmp = rp.with_name(rp.name + ".tmp")
    tmp.write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(tmp, rp)


def _conferir(r):
    # AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; achados I5.1 e I5.2): as definições do conferidor rodam ANTES do git status
    # (a lista privada ausente é cego, exit 2, e vence a falha do git), e o rc do git status, antes ignorado, PARA. Era, no começo do script:
    # st = subprocess.run(["git", "-C", str(D), "status", "--porcelain", "-z", "--untracked-files=all"], capture_output=True,
    #                     env=dict(os.environ, GIT_LITERAL_PATHSPECS="1")).stdout.decode("utf-8", "replace").split("\0")
    # e depois: assert src.count("for p in _todos():") == 1 and src.count('"varredura_conferencia_%s.json"') == 1
    src = (W / "conferir_preparos.py").read_text(encoding="utf-8")
    _exige(src.count("for p in _todos():") == 1 and src.count('"varredura_conferencia_%s.json"') == 1, 2,
           "conferidor cego (âncora do conferir_preparos.py ausente ou repetida)", "as âncoras do conferir_preparos.py")
    antes, depois = src.split("for p in _todos():")
    # AO LADO (27/11/2026, P0b; achado I5.4): o trecho do delta grava um PARCIAL. Era:
    # depois = "for p in _todos():" + depois.replace('"varredura_conferencia_%s.json"', '"varredura_conferencia_delta_%s.json"')
    depois = "for p in _todos():" + depois.replace('"varredura_conferencia_%s.json"', '"varredura_conferencia_delta_%s.parcial.json"')
    ns = {"__file__": str(W / "conferir_preparos.py")}
    sys.argv = [sys.argv[0], str(D)] + (["regiao"] if REG else [])
    try:
        exec(compile(antes, "conferir_preparos.py (definições)", "exec"), ns)
    except SystemExit as e:   # as listas privadas: a dos retirados, a de exceções, a de terceiros (o motivo já foi ao stderr)
        raise _Parar(2 if e.code == 2 else 3, "conferidor cego (lista privada ausente ou inválida)", "as definições do conferidor pararam")
    st = subprocess.run(_GIT + ["status", "--porcelain", "-z", "--untracked-files=all"], capture_output=True,
                        env=dict(_ENV, GIT_LITERAL_PATHSPECS="1"))
    _exige(st.returncode == 0, 3, ROT_GIT_STATUS, "git status rc %d, %d linha(s) no stderr" % (st.returncode, len(st.stderr.splitlines())))
    delta = []
    for e in st.stdout.decode("utf-8", "replace").split("\0"):
        if not e:
            continue
        cod, rel = e[:2], e[3:]
        if "D" in cod:
            continue                       # apagado: nada a varrer (o índice já não o traz)
        delta.append(rel)
    _raiz = ns["_RAIZ"]

    def _so_o_delta():
        for rel in delta:
            yield Path(_raiz + "\\" + rel.replace("/", "\\"))

    ns["_todos"] = _so_o_delta
    ns["_PARCIAL"] = True   # (27/11/2026, P0b; achado I5.4) o relatório do trecho do delta nunca diz aprovado
    if rpp.exists():
        rpp.unlink()
    try:
        exec(compile(depois, "conferir_preparos.py (varredura)", "exec"), ns)
    except SystemExit:
        pass                               # o veredito do trecho está na contagem do parcial
    rr = json.loads(rpp.read_text(encoding="utf-8"))
    rpp.unlink()
    rr.pop("parcial", None)
    r.clear()
    r.update(rr)
    r["aprovado"] = False                  # até o fim
    # AO LADO (26/11/2026, claude-site-custodia, C18 v415): era r["delta_conferido"] = sorted(delta). O caminho do acompanhamento interno
    # só se conta: vai como marcador (o arquivo com ele reprova pela regra do caminho, então o publicador nunca lê esta lista com ele)
    r["delta_conferido"] = sorted(ns["_anon"](x) for x in delta)
    r["n_delta"] = len(delta)
    # AO LADO (26/11/2026, claude-site-custodia, C18 v415; R5 da gerência c1): o delta não vê o que já está no HEAD. A árvore inteira do
    # preparo (os rastreados e os novos que o .gitignore não barra) passa pelo git grep com as regras de texto do próprio conferidor, nas
    # versões ERE definidas lá: o convite do TestFlight nas três formas e o caminho do acompanhamento interno citado; e o código do convite,
    # lido da lista privada pelo conferidor, vai ao git pela entrada padrão (nunca pela linha de comando) e nunca é impresso nem gravado.
    # rc 0 (achou) e 1 (nada) são normais; outro rc, ou o git que não roda, PARA, com o relatório gravado reprovado. Achado entra em
    # r["contagem"] (o número de arquivos por regra): reprovado, exit 1. Na amostra, o acompanhamento só se conta.
    # AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; achados I5.1, I5.2, I5.7 e I5.3): todos os padrões vão pela entrada padrão;
    # o stderr com alguma linha também PARA; o código vai como texto fixo, sem o -w (para o git, o sublinhado conta como letra), e cada
    # arquivo listado é refiltrado pelo _RET_COD; o caminho citado num arquivo que a lista privada de exceções isenta conta no tolerado por
    # sha. Eram:
    # _GREP = [("árvore inteira (git grep): convite do TestFlight sem máscara", ["-E", "-e", ns["TF_CONVITE_ERE"]], None),
    #          ("árvore inteira (git grep): caminho do acompanhamento interno citado", ["-E", "-e", ns["INTERNO_TEXTO_ERE"]], None),
    #          ("árvore inteira (git grep): código do convite do TestFlight", ["-F", "-w", "-f", "-"],
    #           "".join(c + "\n" for c in ns["_RET_CODIGOS"]).encode("utf-8"))]
    # assert ns["_RET_CODIGOS"], "a lista privada sem o código"
    # ... if _g.returncode not in (0, 1): raise RuntimeError("git grep rc %d" % _g.returncode)
    _exige(ns["_RET_CODIGOS"], 2, "conferidor cego (a lista privada sem o código)", "a lista privada sem o código")
    repo, exc = ns["_REPO"], ns["_EXCECOES"]
    com_excecao = {(a, c) for (a, c, s) in exc}

    def _bytes_de(rel):
        """os bytes que o git grep leu: o arquivo da árvore de trabalho; se ele só existir no HEAD, os do blob (o nome vai ao git pela
        entrada padrão)"""
        p = _raiz + "\\" + rel.replace("/", "\\")
        if os.path.isfile(p):
            with open(p, "rb") as f:
                return f.read()
        c = subprocess.run(_GIT + ["cat-file", "--batch"], input=("HEAD:%s\n" % rel).encode("utf-8"), capture_output=True, env=_ENV)
        cab, _, resto = c.stdout.partition(b"\n")
        partes = cab.split()
        _exige(c.returncode == 0 and not c.stderr.strip() and len(partes) == 3 and partes[1] == b"blob" and partes[2].isdigit()
               and len(resto) >= int(partes[2]), 3, "árvore inteira não conferida (o blob do HEAD não foi lido)", "git cat-file do HEAD")
        return resto[:int(partes[2])]

    _grep = [("árvore inteira (git grep): convite do TestFlight sem máscara", "-E", ns["TF_CONVITE_ERE"] + "\n", None),
             ("árvore inteira (git grep): caminho do acompanhamento interno citado", "-E", ns["INTERNO_TEXTO_ERE"] + "\n",
              "caminho_acompanhamento"),
             ("árvore inteira (git grep): código do convite do TestFlight", "-F", "".join(c + "\n" for c in ns["_RET_CODIGOS"]), "_RET_COD")]
    achou, tol, aplicadas = {}, Counter(), {}
    for rot, modo, entrada, pos in _grep:
        g = subprocess.run(_GIT + ["grep", "--untracked", "-I", "-l", "-z", "-i", modo, "-f", "-"], input=entrada.encode("utf-8"),
                           capture_output=True, env=_ENV)
        _exige(g.returncode in (0, 1) and not g.stderr.strip(), 3, ROT_GIT_GREP,
               "git grep rc %d, %d linha(s) no stderr" % (g.returncode, len(g.stderr.splitlines())))
        fs = sorted(x for x in g.stdout.decode("utf-8", "replace").split("\0") if x)
        if pos == "_RET_COD":
            fs = [f for f in fs if ns["_RET_COD"].search(_bytes_de(f).decode("utf-8", "replace"))]
        elif pos == "caminho_acompanhamento":
            fica = []
            for f in fs:
                if (repo, f) in com_excecao:
                    s = hashlib.sha256(_bytes_de(f)).hexdigest()
                    if pos in exc.get((repo, f, s), ()):
                        k = (pos, repo, f, s)
                        if k not in aplicadas:
                            tol[pos] += 1
                            aplicadas[k] = 0
                        aplicadas[k] += 1
                        continue
                fica.append(f)
            fs = fica
        if fs:
            achou[rot] = fs
    for rot, fs in achou.items():
        r.setdefault("contagem", {})[rot] = len(fs)
        r.setdefault("amostra_de_caminhos", {})[rot] = [ns["_anon"](x) for x in fs[:200]]
    r["arvore_inteira"] = {"regras": [x[0] for x in _grep], "arquivos_com_achado": {k: len(v) for k, v in achou.items()},
                           "tolerado_por_sha": dict(tol)}
    # (27/11/2026, P0b; §1.2) o tolerado por sha do relatório: a união das exceções aplicadas no trecho do delta e na árvore inteira (um
    # arquivo do delta que a árvore inteira também lista conta uma vez por classe)
    chaves = {(x["classe"], x["repo"], x["caminho"], x["sha256"]): x for x in (r.get("excecoes_aplicadas") or [])}
    for (c_, a_, f_, s_), n_ in aplicadas.items():
        x = chaves.setdefault((c_, a_, ns["_anon"](f_), s_), {"classe": c_, "repo": a_, "caminho": ns["_anon"](f_), "sha256": s_, "ocorrencias": 0})
        x["ocorrencias"] += n_
    r["excecoes_aplicadas"] = [chaves[k] for k in sorted(chaves)]
    r["tolerado_por_sha"] = dict(Counter(k[0] for k in chaves))
    print("árvore inteira de %s (git grep): %s" % (D.name, {k: len(v) for k, v in achou.items()} or "nada achado"))
    if tol:
        print("árvore inteira de %s (git grep): tolerado por sha (lista privada de exceções): %s" % (D.name, dict(tol)))
    r["aprovado"] = not r.get("contagem")
    r["exit"] = 0 if r["aprovado"] else 1
    r["estado"] = "concluído"
    return r["exit"]


# AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; achado I5.4): o relatório com o nome final nunca fica de pé de uma rodada
# anterior nem diz aprovado antes do fim: no começo ele é gravado com aprovado false e o estado em andamento.
_r = {"preparo": str(D), "regiao": REG, "aprovado": False, "exit": None, "estado": "em andamento: o delta começou e ainda não terminou"}
try:
    _gravar(_r)
    _cod = _conferir(_r)
except _Parar as _e:
    _r["aprovado"], _r["exit"], _r["estado"] = False, _e.cod, "PARADO"
    _r.setdefault("contagem", {})[_e.regra] = 1
    _gravar(_r)
    print("delta de %s: %s — PARAR" % (D.name, _e), file=sys.stderr)
    sys.exit(_e.cod)
except Exception as _e:  # noqa: BLE001 — exceção não prevista (uma leitura que falhou, o parcial ilegível): PARAR com exit 3, o relatório
    # gravado reprovado e só o nome do tipo (a mensagem pode trazer caminho, inclusive o do acompanhamento)
    _r["aprovado"], _r["exit"], _r["estado"], _r["erro"] = False, 3, "PARADO", type(_e).__name__
    _r.setdefault("contagem", {})["delta não conferido (falha: %s)" % type(_e).__name__] = 1
    _gravar(_r)
    try:
        rpp.unlink()
    except OSError:
        pass
    print("delta de %s: falha (%s) — PARAR" % (D.name, type(_e).__name__), file=sys.stderr)
    sys.exit(3)
_gravar(_r)
print("delta de %s: %d arquivos conferidos (o resto é o HEAD já aprovado) | %s" % (D.name, _r["n_delta"], "APROVADO" if _r["aprovado"] else "REPROVADO"))
sys.exit(_cod)
