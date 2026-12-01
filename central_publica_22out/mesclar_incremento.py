# -*- coding: utf-8 -*-
"""MESCLA de uma rodada INCREMENTAL num preparo público (22/10/2026, custódia v396: «Atualize tudo com a nova versão do um.py»).
  preparar <preparo>              grava ja_vistos_<preparo>.json (o índice + a lista local de exclusões): o que o construtor incremental pula
                                  se não mudou desde IALD_PUBLICO_DESDE;
  mesclar <preparo> <tipo> <tmp>  leva ao preparo o que a rodada incremental produziu em <tmp> (pasta NOVA, esteira original):
    - entra/atualiza: arquivo produzido, se NÃO estava antes na lista local de exclusões (o que foi excluído — pela esteira ou à mão,
      com excluir_do_preparo.py — continua fora: nada volta por uma rodada incremental) e se nenhum componente do caminho é nome
      reservado do Windows;
    - sai: arquivo que estava no índice e agora a esteira exclui, e arquivo do índice cuja origem não existe mais (no núcleo: que não é
      mais rastreado pelo git da Central);
    - não se toca: work/central_publica_22out (a esteira desta abertura: atualizar_pasta_no_preparo.py, que conhece a lista ESTEIRA);
    - fica fora inteira: work/php_e_v396_22out (a auditoria de segurança de um backup privado do WordPress: configuração, caminhos da
      hospedagem, material baixado de terceiros).
  Atualiza INDICE_PUBLICO.json (com «atualizacoes»), EXCLUSOES_PUBLICAS.json (contagens) e a lista local; grava as listas para o git
  (git_add_<preparo>.txt e git_rm_<preparo>.txt, separadas por NUL, para --pathspec-from-file --pathspec-file-nul)."""
import hashlib, json, os, re, subprocess, sys, time
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
W = Path(__file__).resolve().parent
CEN = Path(r"C:\IALD\Central de Patentes")
RES = re.compile(r"(?i)^(con|prn|aux|nul|com[0-9¹²³]|lpt[0-9¹²³]|conin\$|conout\$)(\..*)?$")
NAO_TOCAR = ("central_publica_22out/",)
# os gerados depois do construtor, na raiz do preparo (README, vínculo patentário): não têm origem e não se tocam (medido por
# sondar_indices.py em 22/10/2026: sem esta lista, o passo 3 os apagaria)
GERADOS = {"README.md", "PATENTES.md", "vinculo_patentario.json", "llms.txt"}   # llms.txt: curadoria à mão (Kimi, 23/10/2026)
FORA_INTEIRA = {"php_e_v396_22out/": "auditoria de segurança de um backup privado do WordPress (configuração, caminhos da hospedagem, "
                                     "material de terceiros)"}


def _exige(cond, rotulo):
    # AO LADO (26/11/2026, claude-site-custodia, C18 v415, P0b; §1.8): era assert, que some com python -O; agora PARA sempre
    if not cond:
        raise SystemExit("%s — PARAR" % rotulo)


def longo(base, rel=""):
    s = str(base) if not rel else str(base) + "\\" + rel.replace("/", "\\")
    return s if s.startswith("\\\\?\\") else "\\\\?\\" + s


def grava_json(p, obj, indent=None):
    t = p.with_name(p.name + ".tmp_incr")
    t.write_text(json.dumps(obj, ensure_ascii=False, indent=indent), encoding="utf-8")
    _exige(t.stat().st_size > 0, "grava_json: o temporário saiu vazio")   # AO LADO (26/11/2026, claude-site-custodia, C18 v415, P0b; §1.8): era assert
    os.replace(t, p)


op = sys.argv[1]
D = Path(sys.argv[2])
IP, EP, LP = D / "INDICE_PUBLICO.json", D / "EXCLUSOES_PUBLICAS.json", W / ("varredura_exclusoes_%s.json" % D.name)
idx = json.loads(IP.read_text(encoding="utf-8"))
local = json.loads(LP.read_text(encoding="utf-8")) if LP.is_file() else {}
ja_fora = {x for v in local.values() for x in v}

if op == "preparar":
    vistos = sorted({a["caminho"] for a in idx["arquivos"]} | ja_fora)
    out = W / ("ja_vistos_%s.json" % D.name)
    grava_json(out, vistos)
    print("%s: %d já vistos (%d no índice, %d na lista local de exclusões) -> %s" % (D.name, len(vistos), len(idx["arquivos"]), len(ja_fora), out.name))
    sys.exit(0)

# AO LADO (26/11/2026, claude-site-custodia, C18 v415, P0b; §1.8): eram assert op == "mesclar" e assert TIPO in ("nucleo", "work", "Chatgpt")
_exige(op == "mesclar", "operação desconhecida (preparar | mesclar)")
TIPO, T = sys.argv[3], Path(sys.argv[4])
_exige(TIPO in ("nucleo", "work", "Chatgpt"), "tipo desconhecido (nucleo | work | Chatgpt)")
SRC = CEN if TIPO == "nucleo" else CEN / TIPO
ti = json.loads((T / "INDICE_PUBLICO.json").read_text(encoding="utf-8"))
tl = json.loads((W / ("varredura_exclusoes_%s.json" % T.name)).read_text(encoding="utf-8"))
# AO LADO (26/11/2026, claude-site-custodia, C18 v415): no núcleo, a origem é o COMMIT que o construtor leu (rev = origem_commit no índice
# da rodada), não o índice do git nem a árvore de trabalho. Rodada sem ele, ou commit que o git não lista, PARA antes de gravar.
REV, ARV_REV = None, set()
if TIPO == "nucleo":
    REV = ti.get("rev")
    if not isinstance(REV, str) or not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", REV) or ti.get("origem_commit") != REV:
        raise SystemExit("a rodada do núcleo não traz o commit de origem (rev = origem_commit) — PARAR")
    _lt = subprocess.run(["git", "--no-optional-locks", "-C", str(CEN), "ls-tree", "-r", "-z", "--name-only", "--full-tree", REV],
                         capture_output=True)
    ARV_REV = {x for x in _lt.stdout.decode("utf-8", "replace").split("\0") if x} if _lt.returncode == 0 else set()
    if not ARV_REV:
        raise SystemExit("git ls-tree do commit de origem %s falhou ou veio vazio (rc=%d) — PARAR" % (REV[:12], _lt.returncode))
exc = json.loads(EP.read_text(encoding="utf-8"))
por = {a["caminho"]: a for a in idx["arquivos"]}
cont = Counter()
add, rm = [], []
novos_fora = Counter()


def tocavel(rel):
    return not rel.startswith(NAO_TOCAR) and rel not in GERADOS


def fora_inteira(rel):
    for pre, m in FORA_INTEIRA.items():
        if TIPO == "work" and rel.startswith(pre):
            return m
    return None


# AO LADO (19/11/2026, claude-site-custodia; ordem do operador de 18/11, verbatim pinado por sha256 na decisão): o acompanhamento de
# patentes de 13/11 fica SÓ na partição privada. ACOMPANHAMENTO_SO_PRIVADO.json diz (a) o que fica FORA do público e (b) os arquivos
# cuja mudança é só a ligação com ele: o público MANTÉM a versão já publicada (sha256 conferido no índice). Ordem com sha divergente = PARAR.
# E toda pasta proibida do conferidor (conferir_preparos.PASTA_PROIBIDA: state, sessões, segredos...) fica fora já aqui, na mescla:
# antes só o conferidor do delta a barrava, e a rodada parava (v412: um diário de operação do Codex em .../operacao/state/journal/).
# AO LADO (26/11/2026, claude-site-custodia, C18 v415, P0b; achado I8.3): era «if _DEC.is_file(): ...», e o arquivo ausente, ou sem a chave fora ou fora.<tipo>, seguia em silêncio com
# a lista vazia: a decisão do operador não se cumpria e nada acusava. Agora a mescla PARA se o arquivo faltar, se «fora» não for um dict ou
# se fora.nucleo ou fora.work não forem dicts. fora.Chatgpt pode faltar ou ser vazio.
_DEC = W / "ACOMPANHAMENTO_SO_PRIVADO.json"
_exige(_DEC.is_file(), "ACOMPANHAMENTO_SO_PRIVADO.json ausente (a decisão do operador não se cumpriria)")
try:
    _d = json.loads(_DEC.read_text(encoding="utf-8"))
except ValueError:
    raise SystemExit("ACOMPANHAMENTO_SO_PRIVADO.json ilegível (JSON inválido) — PARAR")
_exige(isinstance(_d, dict) and isinstance(_d.get("ordem"), dict) and isinstance(_d["ordem"].get("arquivo"), str)
       and isinstance(_d["ordem"].get("sha256"), str), "ACOMPANHAMENTO_SO_PRIVADO.json: sem a ordem do operador (arquivo e sha256)")
_vb = Path(_d["ordem"]["arquivo"])
if not _vb.is_file() or hashlib.sha256(_vb.read_bytes()).hexdigest() != _d["ordem"]["sha256"]:
    raise SystemExit("ACOMPANHAMENTO_SO_PRIVADO.json: a fala do operador não confere por sha256 — PARAR")
_fora = _d.get("fora")
_exige(isinstance(_fora, dict), "ACOMPANHAMENTO_SO_PRIVADO.json: 'fora' ausente ou não é um dict")
for _t in ("nucleo", "work"):
    _exige(isinstance(_fora.get(_t), dict), "ACOMPANHAMENTO_SO_PRIVADO.json: 'fora.%s' ausente ou não é um dict" % _t)
_exige(_fora.get("Chatgpt") is None or isinstance(_fora.get("Chatgpt"), dict), "ACOMPANHAMENTO_SO_PRIVADO.json: 'fora.Chatgpt' não é um dict")
FORA_DEC = _fora.get(TIPO) or {}
_exige(all(isinstance(k, str) and isinstance(v, str) for k, v in FORA_DEC.items()), "ACOMPANHAMENTO_SO_PRIVADO.json: fora.%s com caminho ou motivo que não é texto" % TIPO)
_mv = _d.get("manter_versao_publica")
_exige(_mv is None or isinstance(_mv, dict), "ACOMPANHAMENTO_SO_PRIVADO.json: 'manter_versao_publica' não é um dict")
MANTER = (_mv or {}).get(TIPO) or {}
_exige(isinstance(MANTER, dict) and all(isinstance(v, dict) and isinstance(v.get("sha256_publicado"), str) for v in MANTER.values()),
       "ACOMPANHAMENTO_SO_PRIVADO.json: manter_versao_publica.%s sem o sha256_publicado" % TIPO)
import ast as _ast  # noqa: E402
_src_conf = (W / "conferir_preparos.py").read_text(encoding="utf-8")
_no = [n for n in _ast.parse(_src_conf).body if isinstance(n, _ast.Assign) and any(getattr(t, "id", "") == "PASTA_PROIBIDA" for t in n.targets)]
_exige(len(_no) == 1, "PASTA_PROIBIDA não achada (uma vez) no conferir_preparos.py")   # AO LADO (26/11/2026, claude-site-custodia, C18 v415, P0b; §1.8): era assert
_ns = {"re": re}
exec(compile(_ast.Module(body=_no, type_ignores=[]), "conferir_preparos.py (PASTA_PROIBIDA)", "exec"), _ns)
PASTA_PROIBIDA = _ns["PASTA_PROIBIDA"]
MOTIVO_PASTA = "pasta proibida (estado, perfil, login, segredo, sessão, terceiros)"


def tirar(rel, motivo):
    p = longo(D, rel)
    if os.path.exists(p):
        os.remove(p)
    if rel in por:
        del por[rel]
        rm.append(rel)
    if motivo:
        local.setdefault(motivo, []).append(rel)
        novos_fora[motivo] += 1


# 1) o que a rodada produziu
for a in ti["arquivos"]:
    rel = a["caminho"]
    if not tocavel(rel):
        cont["não tocado (esteira da abertura)"] += 1; continue
    m = fora_inteira(rel)
    if m:
        if rel in por:
            tirar(rel, m)
        elif rel not in ja_fora:
            local.setdefault(m, []).append(rel); novos_fora[m] += 1
        cont["fora inteira: " + m[:40]] += 1; continue
    if any(RES.match(c) for c in rel.split("/")):
        if rel in por:
            tirar(rel, "nome reservado do Windows")
        cont["nome reservado do Windows (fora)"] += 1; continue
    if rel in ja_fora:
        cont["mantido fora (exclusão anterior)"] += 1; continue
    if rel in FORA_DEC:
        if rel in por:
            tirar(rel, FORA_DEC[rel])
        else:
            local.setdefault(FORA_DEC[rel], []).append(rel); novos_fora[FORA_DEC[rel]] += 1
        cont["fora (acompanhamento só no privado)"] += 1; continue
    if rel in MANTER:
        ant = por.get(rel)
        if not ant or ant["sha256"] != MANTER[rel]["sha256_publicado"]:
            raise SystemExit("manter a versão pública de %s: o índice não tem o sha256 publicado da decisão — PARAR" % rel)
        cont["mantida a versão pública (acompanhamento só no privado)"] += 1; continue
    if rel not in por and any(PASTA_PROIBIDA.match(c) for c in rel.split("/")[:-1]):
        local.setdefault(MOTIVO_PASTA, []).append(rel); novos_fora[MOTIVO_PASTA] += 1
        cont["fora (pasta proibida)"] += 1; continue
    b = open(longo(T, rel), "rb").read()
    _exige(hashlib.sha256(b).hexdigest() == a["sha256"] and len(b) == a["bytes"], "a rodada não confere: %s" % rel)   # AO LADO (26/11/2026, claude-site-custodia, C18 v415, P0b; §1.8): era assert
    ant = por.get(rel)
    if ant and ant["sha256"] == a["sha256"]:
        cont["igual (nada muda)"] += 1; continue
    os.makedirs(os.path.dirname(longo(D, rel)), exist_ok=True)
    with open(longo(D, rel), "wb") as fh:
        fh.write(b)
    por[rel] = {"caminho": rel, "bytes": a["bytes"], "sha256": a["sha256"]}
    add.append(rel)
    cont["atualizado" if ant else "adicionado"] += 1

# AO LADO (12/11/2026, claude-site-custodia; de acordo da gerencia c1): o ja publicado que a rodada exclui SO pelo formato nao sai se os
# bytes de agora (na origem e no preparo) tem o sha256 do indice. Sem isso, a v411 tiraria do topo do work o vetor e o estimador S0 do
# pre-registro do H0DN (os .npz publicados fora da cadeia em 12/11, commit 769fcb26). Guarda, credencial e dado pessoal seguem tirando.
SO_FORMATO = "binário de cache ou outro formato"


def mesmos_bytes(rel):
    s = por[rel]["sha256"]
    for base in (SRC, D):
        p = longo(base, rel)
        if not os.path.isfile(p):
            return False
        with open(p, "rb") as fh:
            if hashlib.sha256(fh.read()).hexdigest() != s:
                return False
    return True


# 2) o que a rodada excluiu: se estava publicado, sai
for motivo, rels in tl.items():
    for rel in rels:
        if not tocavel(rel):
            continue
        if rel in por:
            # AO LADO (26/11/2026, claude-site-custodia, C18 v415; D8): um caminho do MANTER cuja versão no índice é a publicada da decisão
            # (sha256_publicado) fica quando a esteira exclui a versão nova; antes ele saía, e foi assim que o FINAL de 13/11 de duas
            # patentes saiu do núcleo em 19/11. Com outro sha, sai como antes.
            if rel in MANTER and por[rel]["sha256"] == MANTER[rel]["sha256_publicado"]:
                cont["mantida a versão pública (a esteira exclui a nova)"] += 1; continue
            if motivo.startswith(SO_FORMATO) and mesmos_bytes(rel):
                cont["mantido (já publicado com os mesmos bytes; só o formato)"] += 1; continue
            tirar(rel, motivo); cont["saiu (a esteira agora exclui)"] += 1
        elif rel not in ja_fora:
            local.setdefault(motivo, []).append(rel); novos_fora[motivo] += 1

# 2b) AO LADO (26/11/2026, claude-site-custodia, C18 v415, P0b; achado I3.2): a decisão fora.<tipo> só se aplicava, no passo 1, ao que a rodada PRODUZIU. Um caminho já publicado que a
# rodada pula (não mudou) e que a decisão põe fora seguia no índice e no disco, em silêncio (rc 0, contagem vazia). Agora também sai: o que é
# tocável e está no índice se tira e se conta, como no passo 1
for rel, m in FORA_DEC.items():
    if tocavel(rel) and rel in por:
        tirar(rel, m); cont["fora (acompanhamento só no privado)"] += 1

# 3) o que não existe mais na origem
if TIPO == "nucleo":
    # AO LADO (26/11/2026, claude-site-custodia, C18 v415): era
    #     tr = set(x for x in subprocess.run(["git", "-C", str(CEN), "ls-files", "-z"], capture_output=True).stdout.decode("utf-8", "replace").split("\0") if x)
    #     sumidos = [r for r in list(por) if tocavel(r) and (r not in tr or not os.path.exists(longo(CEN, r)))]
    # a origem do núcleo é o commit da rodada (git ls-tree do REV), sem o teste de existência na árvore de trabalho
    sumidos = [r for r in list(por) if tocavel(r) and r not in ARV_REV]
else:
    sumidos = [r for r in list(por) if tocavel(r) and not os.path.exists(longo(SRC, r))]
for r in sumidos:
    tirar(r, None); cont["saiu (sumiu da origem)"] += 1

agora = time.strftime("%Y-%m-%d %H:%M:%S")
idx["arquivos"] = sorted(por.values(), key=lambda x: x["caminho"])
idx["n_arquivos"] = len(idx["arquivos"])
idx["atualizado_em"] = agora
idx.setdefault("atualizacoes", []).append({"em": agora, "motivo": "custódia v396 (22/10/2026): rodada incremental pela mesma esteira",
                                            "adicionados": cont["adicionado"], "atualizados": cont["atualizado"], "removidos": len(rm)})
# AO LADO (26/11/2026, claude-site-custodia, C18 v415): o índice público do núcleo leva o sha completo do commit privado de que saiu
if TIPO == "nucleo":
    idx["origem_commit"] = REV
    idx["atualizacoes"][-1]["origem_commit"] = REV
for m, n in novos_fora.items():
    exc["por_motivo"][m] = exc["por_motivo"].get(m, 0) + n
exc.setdefault("atualizacoes", []).append({"em": agora, "novas_exclusoes_por_motivo": dict(novos_fora)})
grava_json(IP, idx)
grava_json(EP, exc, indent=1)
grava_json(LP, local, indent=0)
for nome, lst in (("git_add", add), ("git_rm", rm)):
    (W / ("%s_%s.txt" % (nome, D.name))).write_bytes(b"\0".join(x.encode("utf-8") for x in lst))
if TIPO == "nucleo":
    print("origem do núcleo: commit %s (ls-tree: %d caminhos)" % (REV[:12], len(ARV_REV)))
print("%s (%s): %s | índice agora %d | listas: git_add %d, git_rm %d" % (D.name, TIPO, dict(cont), idx["n_arquivos"], len(add), len(rm)))
