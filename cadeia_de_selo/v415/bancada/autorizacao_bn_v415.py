# -*- coding: utf-8 -*-
# [AUTORAL v415, 25/11/2026, ajudante do pos-selo da gerencia c1] a autorizacao do operador para os tres atos que sao dele no B(n) da v415 (parar a Bancada pelo PID, aplicar B22, religar com a placa):
# a fala dele POR BYTES (arquivo OPERADOR_<...>_verbatim.txt em work\cunhagens_13out), pinada por sha256, e o evento da gerencia no quadro que a registra (como o 1689 foi para a v413). Nada e' digitado: caminhos e hashes vem
# do ambiente (que a gerencia preenche por script) e do livro do quadro conferido INTEIRO. NOT_FALSIFIED nao e' creditacao; o gate nao se move.
"""autorizacao_bn_v415.py -- importado pelos recibos da parada e do religamento (e pelo bn_v415.sh, pela linha de comando abaixo).
Ambiente (lido SO' aqui):
  V415_AUTORIZACAO_ARQ        o caminho da fala do operador (OPERADOR_<...>_verbatim.txt, DENTRO de work\\cunhagens_13out);
  V415_AUTORIZACAO_SHA256     o sha256 dos bytes dela (64 hex), lido por script pela gerencia (nunca de memoria);
  V415_AUTORIZACAO_OPERADOR   opcional: o TEXTO da fala (se vier, tem de ser igual aos bytes do arquivo) -- ou, se for o caminho de um arquivo existente, vale como V415_AUTORIZACAO_ARQ;
  V415_EVENTO_DECISAO         o seq do evento da gerencia (tipo AVISO_DECISAO_DO_OPERADOR_B22, quem claude-c1, unidade F0.6) e V415_EVENTO_DECISAO_HASH o hash (16+ hex) dele.
O evento diz: versao v415, fala (o mesmo caminho), fala_sha16, decisao_do_operador (um trecho LITERAL da fala) e atos == exatamente os tres atos (delta_bn: ATOS_AUTORIZADOS).
Linha de comando: python -I -B -X utf8 autorizacao_bn_v415.py ler            -> confere o ambiente; imprime o que foi conferido (rc 0) ou a recusa (rc 1)
                  python -I -B -X utf8 autorizacao_bn_v415.py recibo <json>  -> reconfere o bloco autorizacao_conferida de um recibo (parada) contra os arquivos e o livro de agora (rc 0/1)"""
import hashlib
import json
import os
import re
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import delta_bn_v415 as DBN  # noqa: E402
import util_bn_v415 as U  # noqa: E402


class AutorizacaoRecusada(Exception):
    pass


def _sha(b):
    return hashlib.sha256(b).hexdigest()


def _no_diretorio(p, d):
    return os.path.normcase(os.path.dirname(os.path.realpath(p))) == os.path.normcase(os.path.realpath(d))


def _evento(livro, seq, hash_dado, fala_path, fala_sha, texto):
    e = livro["eventos"].get(seq)
    if e is None:
        raise AutorizacaoRecusada("o evento %r da decisao do operador nao esta' no livro do quadro conferido inteiro" % (seq,))
    d = e.get("dados") or {}
    if not re.fullmatch(r"[0-9a-f]{16,64}", str(hash_dado)) or not str(e.get("hash")).startswith(str(hash_dado)):
        raise AutorizacaoRecusada("o hash dado (%s) nao e' o do evento %s no livro" % (hash_dado, seq))
    if e.get("tipo") != DBN.TIPO_DECISAO or e.get("quem") != "claude-c1" or d.get("unidade") != "F0.6" or d.get("versao") != DBN.UM_VERSION_BN:
        raise AutorizacaoRecusada("o evento %s nao e' %s da claude-c1 (unidade F0.6, versao %s): %r %r" % (seq, DBN.TIPO_DECISAO, DBN.UM_VERSION_BN, e.get("tipo"), e.get("quem")))
    if os.path.normcase(os.path.abspath(str(d.get("fala") or ""))) != os.path.normcase(os.path.abspath(fala_path)) or d.get("fala_sha16") != fala_sha[:16]:
        raise AutorizacaoRecusada("o evento %s nao nomeia esta fala (caminho e sha16) -- fala %r sha16 %r" % (seq, d.get("fala"), d.get("fala_sha16")))
    dec = str(d.get("decisao_do_operador") or "").strip()
    if len(dec) < 8 or dec not in texto:
        raise AutorizacaoRecusada("a decisao_do_operador do evento %s nao e' um trecho literal da fala do operador" % seq)
    if tuple(d.get("atos") or ()) != DBN.ATOS_AUTORIZADOS:
        raise AutorizacaoRecusada("os atos do evento %s (%r) nao sao exatamente os tres autorizados %r" % (seq, d.get("atos"), DBN.ATOS_AUTORIZADOS))
    return {"seq": seq, "hash": e["hash"], "quando": e.get("quando"), "decisao": dec, "atos": list(DBN.ATOS_AUTORIZADOS), "fala_sha16": d.get("fala_sha16")}


def conferir(arq, sha_pino, texto_env, seq, hash_dado, quadro=None):
    """confere a autorizacao; devolve o bloco `autorizacao_conferida` (ou levanta AutorizacaoRecusada)."""
    arq = str(arq or "").strip()
    if not arq or not os.path.isabs(arq) or not os.path.isfile(arq):
        raise AutorizacaoRecusada("defina V415_AUTORIZACAO_ARQ com o caminho ABSOLUTO da fala do operador (arquivo existente em %s): o script nao presume autorizacao" % DBN.CUNHAGENS_DIR)
    nome = os.path.basename(arq)
    if not (nome.startswith("OPERADOR_") and nome.endswith("_verbatim.txt") and _no_diretorio(arq, DBN.CUNHAGENS_DIR)):
        raise AutorizacaoRecusada("a fala tem de ser OPERADOR_<...>_verbatim.txt DENTRO de %s (os bytes do operador, gravados antes): %s" % (DBN.CUNHAGENS_DIR, arq))
    sha_pino = str(sha_pino or "").strip().lower()
    if not re.fullmatch(r"[0-9a-f]{64}", sha_pino):
        raise AutorizacaoRecusada("defina V415_AUTORIZACAO_SHA256 (64 hex, o sha256 dos bytes da fala, lido por script pela gerencia)")
    raw = open(arq, "rb").read()
    if _sha(raw) != sha_pino:
        raise AutorizacaoRecusada("os bytes da fala (%s) nao batem com o sha256 pinado (%s)" % (_sha(raw)[:16], sha_pino[:16]))
    try:
        texto = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise AutorizacaoRecusada("a fala nao e' UTF-8: %s" % exc)
    if texto_env is not None and str(texto_env).strip() and str(texto_env).strip() != texto.strip():
        raise AutorizacaoRecusada("V415_AUTORIZACAO_OPERADOR (o texto) nao e' igual aos bytes do arquivo da fala")
    if len(texto.strip()) < 20 or "bancada" not in U.texto_normalizado(texto):
        raise AutorizacaoRecusada("a fala nao fala da Bancada (ou e' curta demais para ser uma autorizacao)")
    try:
        seq_i = int(str(seq).strip())
    except ValueError:
        raise AutorizacaoRecusada("defina V415_EVENTO_DECISAO (o seq do evento da decisao do operador) e V415_EVENTO_DECISAO_HASH")
    livro = U.livro_conferido(quadro or DBN.QUADRO)
    ev = _evento(livro, seq_i, str(hash_dado or "").strip().lower(), arq, _sha(raw), texto)
    return {"fala": {"path": arq, "sha256": _sha(raw), "bytes": len(raw), "texto": texto.strip()},
            "evento_decisao": ev, "livro": {"path": quadro or DBN.QUADRO, "sha256": livro["sha256"], "n_elos": livro["n_elos"], "cabeca": livro["cabeca"]},
            "nota": "a fala do operador conferida por bytes e por sha256; o evento da gerencia conferido no livro INTEIRO (a autoria e' convencao quem=claude-c1, nao autenticacao)"}


def ler(env=None, quadro=None):
    env = os.environ if env is None else env
    arq = env.get("V415_AUTORIZACAO_ARQ", "")
    op = env.get("V415_AUTORIZACAO_OPERADOR", "")
    texto_env = op
    if not str(arq).strip() and str(op).strip() and os.path.isfile(str(op).strip()):
        arq, texto_env = str(op).strip(), None
    return conferir(arq, env.get("V415_AUTORIZACAO_SHA256"), texto_env, env.get("V415_EVENTO_DECISAO"), env.get("V415_EVENTO_DECISAO_HASH"), quadro)


def reconferir(bloco, quadro=None):
    """reconfere um bloco autorizacao_conferida ja gravado (o do recibo da parada) contra os arquivos e o livro de agora."""
    f, e = bloco["fala"], bloco["evento_decisao"]
    return conferir(f["path"], f["sha256"], f.get("texto"), e["seq"], e["hash"], quadro)


def _cli(a):
    if a and a[0] == "ler" and len(a) == 1:
        try:
            r = ler()
        except AutorizacaoRecusada as exc:
            print("AUTORIZACAO_RECUSADA:", exc)
            return 1
        print("autorizacao conferida: fala %s (sha256 %s), evento %s hash %s" % (r["fala"]["path"], r["fala"]["sha256"][:16], r["evento_decisao"]["seq"], r["evento_decisao"]["hash"][:16]))
        return 0
    if a and a[0] == "recibo" and len(a) == 2:
        try:
            r = reconferir(U.ler_json(a[1])["autorizacao_conferida"])
        except (AutorizacaoRecusada, KeyError, OSError, ValueError) as exc:
            print("AUTORIZACAO_DO_RECIBO_NAO_CONFERE:", repr(exc))
            return 1
        print("a autorizacao do recibo confere de novo: evento %s, fala sha256 %s" % (r["evento_decisao"]["seq"], r["fala"]["sha256"][:16]))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(_cli(sys.argv[1:]))
