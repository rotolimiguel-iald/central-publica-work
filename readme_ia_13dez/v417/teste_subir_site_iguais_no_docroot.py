# -*- coding: utf-8 -*-
r"""14/12/2026 (claude-site-custodia): teste em seco do remendo de subir_site.py (a leitura insistente do ar e o «igual no docroot»).
Nada toca a rede nem o hospedeiro: http() e Conexao() sao trocados por imitacoes; SUBIDAS vai para uma pasta temporaria."""
import hashlib
import io
import json
import os
import shutil
import sys
import tempfile
from contextlib import redirect_stdout
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"C:\IALD\Site\tgl\v3.0_bancada\tools")
sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
import subir_site as S  # noqa: E402
from custodia_g1 import site as G  # noqa: E402

S.ESPERAS_AR = (0, 0, 0)
S.time.sleep = lambda *_a, **_k: None
URL = "https://exemplo.invalid/"
falhas = []


def sha(b):
    return hashlib.sha256(b).hexdigest()


def confere(nome, cond, detalhe=""):
    print(("ok   " if cond else "FALHA") + " " + nome + ((" :: " + detalhe) if detalhe and not cond else ""))
    if not cond:
        falhas.append(nome)


class Falsa:
    """Imita a ConexaoSFTP: o docroot e' um dicionario {rel: bytes}."""
    modo, docroot, tentativas = "IMITACAO", "/docroot", []

    def __init__(self, docroot):
        self.d = docroot
        self.enviados = []

    def conectar(self):
        return self

    def detectar_docroot(self):
        return self.docroot

    def tamanho(self, rel):
        return len(self.d[rel]) if rel in self.d else None

    def baixar(self, rel, destino):
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        with open(destino, "wb") as f:
            f.write(self.d[rel])
        return len(self.d[rel])

    def enviar_atomico(self, origem, rel):
        self.d[rel] = open(origem, "rb").read()
        self.enviados.append(rel)
        return len(self.d[rel])

    def apagar(self, rel):
        self.d.pop(rel, None)

    def fechar(self):
        pass


def cenario(nome, locais, docroot, ilegiveis=(), transitorio=None, get_status=None, head_cai=(), head_tamanho=None):
    """locais/docroot: {rel: bytes}. ilegiveis: caminhos cujo GET sempre cai. transitorio: {rel: n} GETs que caem n vezes e depois respondem."""
    raiz = Path(tempfile.mkdtemp(prefix="teste_subir_"))
    base = raiz / "base"
    for rel, b in locais.items():
        p = base / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(b)
    man = {"base": str(base), "url_base": URL, "arquivos": [{"caminho": k, "bytes": len(v), "sha256": sha(v)} for k, v in sorted(locais.items())]}
    mp = raiz / "manifesto.json"
    mp.write_text(json.dumps(man), encoding="utf-8")
    S.SUBIDAS = str(raiz / "subidas")
    cx = Falsa(dict(docroot))
    quedas = dict(transitorio or {})
    gets = {}

    def http(url, metodo="GET", rng=None, timeout=90):
        rel = url[len(URL):]
        if rel not in cx.d:
            return 404, {}, b""
        b = cx.d[rel]
        if metodo == "HEAD":
            if rel in head_cai:
                return "ERR:ConnectionResetError", {}, b""
            return 200, {"content-length": str((head_tamanho or {}).get(rel, len(b))), "content-type": "text/plain"}, b""
        gets[rel] = gets.get(rel, 0) + 1
        if rel in ilegiveis:
            return "ERR:ConnectionResetError", {}, b""
        if rel in (get_status or {}):
            return get_status[rel], {}, b""
        if quedas.get(rel, 0) > 0:
            quedas[rel] -= 1
            return "ERR:ConnectionResetError", {}, b""
        if rng:
            return 206, {"content-type": "text/plain"}, b[:1024]
        return 200, {"content-length": str(len(b)), "content-type": "text/plain"}, b

    S.http = http
    S._espera_gasta[0] = 0
    S.Conexao = lambda env: cx
    buf = io.StringIO()
    with redirect_stdout(buf):
        rc = S.modo_subir(S.carregar_manifesto(str(mp)), {"TGL_FTP_PASS": "x"}, str(mp), sem_guarda=True)
    pasta = sorted(Path(S.SUBIDAS).iterdir())[-1]
    rel_txt = (pasta / "RELATORIO.md").read_text(encoding="utf-8")
    ea = json.loads((pasta / "estado_antes.json").read_text(encoding="utf-8"))["arquivos"] if (pasta / "estado_antes.json").is_file() else None
    print("--- %s: rc=%s enviados=%s" % (nome, rc, cx.enviados))
    return rc, cx, rel_txt, ea, gets, raiz


A, A2, B, C = b"conteudo novo de A\n", b"conteudo velho de A\n", b"video B igual" * 1000, b"C igual\n"

# T1: A difere (legivel), B ilegivel por HTTP mas igual no docroot, C igual
rc, cx, txt, ea, gets, r1 = cenario("T1", {"a.txt": A, "b.mp4": B, "c.txt": C}, {"a.txt": A2, "b.mp4": B, "c.txt": C}, ilegiveis=("b.mp4",))
confere("T1 so' A foi enviado", cx.enviados == ["a.txt"], str(cx.enviados))
confere("T1 rc 0 e SUBIDA VERIFICADA", rc == 0 and "SUBIDA VERIFICADA" in txt)
confere("T1 o relatorio lista o nao reenviado", "Nao reenviados (1)" in txt and "`b.mp4` — por HTTP: AR ILEGIVEL NO GET (HTTP ERR:ConnectionResetError)" in txt)
confere("T1 estado_antes so' com A", ea is not None and list(ea) == ["a.txt"], str(ea))
confere("T1 o GET de B foi tentado 4 vezes", gets.get("b.mp4") == 4, str(gets))
linhas = G.linhas_do_relatorio(txt)
confere("T1 G1 le as 3 linhas da tabela", set(linhas) == {"a.txt", "b.mp4", "c.txt"}, str(linhas))
confere("T1 G1: a linha de B comeca por IGUAL EM TAMANHO", linhas["b.mp4"][2].startswith("IGUAL EM TAMANHO E SHA256 NO DOCROOT"), linhas.get("b.mp4", ("", "", ""))[2])
difs = G._diferencas_do_ensaio(txt[: txt.find("\n## 2.")])
confere("T1 G1: a unica diferenca da tabela e' A", [d[0] for d in difs] == ["a.txt"], str(difs))

# T2: so' B ilegivel (GET caido) e igual no docroot: NADA ENVIADO, mas rc 1 e titulo proprio (o ar nao foi lido por HTTP: falha visivel)
rc, cx, txt, ea, gets, r2 = cenario("T2", {"a.txt": A, "b.mp4": B}, {"a.txt": A, "b.mp4": B}, ilegiveis=("b.mp4",))
confere("T2 nada enviado, rc 1", cx.enviados == [] and rc == 1, "%s rc=%s" % (cx.enviados, rc))
confere("T2 o titulo NAO e' o «nada a subir» da G1 nem «SUBIDA VERIFICADA»", not G.RE_NADA.search(txt) and "SUBIDA VERIFICADA" not in txt and "NADA ENVIADO" in txt, txt[:160])

# T3: B ilegivel e DIFERENTE no docroot: segue sendo enviado
rc, cx, txt, ea, gets, r3 = cenario("T3", {"b.mp4": B}, {"b.mp4": B + b"x"}, ilegiveis=("b.mp4",))
confere("T3 B enviado (docroot diferente) e depois restaurado (2 gravacoes: o envio e a volta)", cx.enviados == ["b.mp4", "b.mp4"], str(cx.enviados))
confere("T3 a verificacao no ar falha (o GET segue caindo) e reverte", rc == 1 and "FALHOU" in txt and cx.d["b.mp4"] == B + b"x")

# T4: B ilegivel nao pode acontecer sem existir (HEAD 404 = NOVO); arquivo novo segue sendo enviado
rc, cx, txt, ea, gets, r4 = cenario("T4", {"n.txt": C}, {})
confere("T4 arquivo novo enviado e verificado", cx.enviados == ["n.txt"] and rc == 0 and "SUBIDA VERIFICADA" in txt, str(cx.enviados))

# T5: queda transitoria (2 GETs caem, o 3o responde) e o arquivo e' igual: nada a subir, pelo caminho de antes (HTTP)
rc, cx, txt, ea, gets, r5 = cenario("T5", {"b.mp4": B}, {"b.mp4": B}, transitorio={"b.mp4": 2})
confere("T5 3 GETs, estado IGUAL por HTTP, nada enviado", gets.get("b.mp4") == 3 and cx.enviados == [] and rc == 0 and G.linhas_do_relatorio(txt)["b.mp4"][2] == "IGUAL", str(gets))

# T6: queda transitoria num arquivo DIFERENTE: e' enviado e verificado
rc, cx, txt, ea, gets, r6 = cenario("T6", {"a.txt": A}, {"a.txt": A2}, transitorio={"a.txt": 1})
confere("T6 A enviado e verificado", cx.enviados == ["a.txt"] and rc == 0 and "SUBIDA VERIFICADA" in txt and cx.d["a.txt"] == A)

# T7: HEAD 200, GET 403 persistente (resposta do servidor, nao transporte), docroot igual: NAO e' dispensado; segue sendo enviado, como antes
rc, cx, txt, ea, gets, r7 = cenario("T7", {"b.mp4": B}, {"b.mp4": B}, get_status={"b.mp4": 403})
confere("T7 GET 403: enviado (nao dispensado) e uma so' leitura na comparacao", cx.enviados[:1] == ["b.mp4"] and "Nao reenviados" not in txt, "%s" % cx.enviados)

# T8: o HEAD cai (transporte) e o docroot e' igual: NAO e' dispensado (sem HEAD 200 nao ha' prova de que o ar serve o arquivo)
rc, cx, txt, ea, gets, r8 = cenario("T8", {"a.txt": A, "b.mp4": B}, {"a.txt": A2, "b.mp4": B}, head_cai=("b.mp4",))
confere("T8 HEAD caido: B enviado junto com A", cx.enviados[:2] == ["a.txt", "b.mp4"] and "Nao reenviados" not in txt, "%s" % cx.enviados)

# T9: HEAD 200, GET 503 persistente, docroot igual, A difere: B dispensado, A enviado e verificado, aviso no veredito
rc, cx, txt, ea, gets, r9 = cenario("T9", {"a.txt": A, "b.mp4": B}, {"a.txt": A2, "b.mp4": B}, get_status={"b.mp4": 503})
confere("T9 GET 503: B dispensado, A enviado, VERIFICADA com o aviso", cx.enviados == ["a.txt"] and rc == 0 and "SUBIDA VERIFICADA" in txt and "AVISO MEDIDO (14/12/2026): 1 arquivo(s) NAO reenviado(s)" in txt, "%s rc=%s" % (cx.enviados, rc))

# T10: HEAD 200 com tamanho DIFERENTE do local, GET caido, docroot igual ao local (o ar serve outra coisa): NAO e' dispensado
rc, cx, txt, ea, gets, r10 = cenario("T10", {"b.mp4": B}, {"b.mp4": B}, ilegiveis=("b.mp4",), head_tamanho={"b.mp4": 7})
confere("T10 tamanho do HEAD diferente: enviado", cx.enviados[:1] == ["b.mp4"] and "Nao reenviados" not in txt, "%s" % cx.enviados)

# T11: orcamento de espera gasto: uma leitura so'
S.ORCAMENTO_ESPERA_AR = 0
S.ESPERAS_AR = (10, 30, 60)
rc, cx, txt, ea, gets, r11 = cenario("T11", {"a.txt": A, "b.mp4": B}, {"a.txt": A2, "b.mp4": B}, ilegiveis=("b.mp4",))
confere("T11 sem orcamento: 1 GET de B na comparacao, e B dispensado pelo docroot", gets.get("b.mp4") == 1 and cx.enviados == ["a.txt"] and rc == 0, "%s %s" % (gets, cx.enviados))
S.ORCAMENTO_ESPERA_AR, S.ESPERAS_AR = 900, (0, 0, 0)
confere("falha_de_transporte: ERR, 429, 500, 503 sim; 200, 403, 404 nao",
        all(S.falha_de_transporte(x) for x in ("ERR:X", 429, 500, 503)) and not any(S.falha_de_transporte(x) for x in (200, 206, 403, 404, 410)))

for r in (r1, r2, r3, r4, r5, r6, r7, r8, r9, r10, r11):
    shutil.rmtree(r, ignore_errors=True)
print("\nRESULTADO: %s" % ("TODOS PASSARAM" if not falhas else "FALHAS: " + ", ".join(falhas)))
sys.exit(1 if falhas else 0)
