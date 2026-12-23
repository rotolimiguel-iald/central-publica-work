# -*- coding: utf-8 -*-
r"""Só leitura (17/12/2026, claude-site-custodia): mede NO AR, depois do push do espelho e da subida do site, onde aparecem o DOI novo do
depósito da v418 (lido do registro guardado, API_RECORD_25323286.json) e o DOI do depósito anterior (lido do CITATION.cff do espelho), nas
superfícies públicas: o espelho pelo raw do GitHub e o site pelo domínio. Compara ainda cada página do ar com o arquivo local, por sha256
(o raw do GitHub guarda cache por alguns minutos: diferença logo depois do push não é defeito; o script diz qual é o caso).
Grava MEDIDA_NO_AR_ZENODO_v418.json nesta pasta. Nenhum dado da casa vai no pedido: só GET de páginas públicas, com cliente genérico."""
import hashlib, json, re, sys, time, urllib.request
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
W = Path(__file__).resolve().parent
TB = Path(r"C:\IALD\Artigo\the_boundary")
SITE = Path(r"C:\IALD\Site\tgl\v3.0")
RAW = "https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/"
DOM = "https://teoriadagravitacaoluminodinamica.com/"
UA = {"User-Agent": "curl/8.9.1", "Cache-Control": "no-cache"}

rec = json.loads((W / "API_RECORD_25323286.json").read_text(encoding="utf-8"))
novo = rec["doi"].split("zenodo.")[1]
cff = (TB / "CITATION.cff").read_text(encoding="utf-8")
m = re.search(r'value: "10\.5281/zenodo\.(\d+)"\n    description: "the previous Zenodo version: (v\d+),', cff)
assert m, "o depósito anterior não foi lido do CITATION.cff"
velho, v_ant = m.group(1), m.group(2)
ALVOS = [("espelho", RAW, TB, n) for n in ("README.md", "CITATION.cff", "ESTADO_ATUAL.md", "PORTA.md", "TUNEL.md", "llms.txt", "read-brief.md")] + \
        [("site", DOM, SITE, n) for n in ("index.html", "index.md", "llms.txt", "llms-full.txt", "read-brief.md", "read-brief.txt", "estado.json", "estado.txt")]


def pegar(url):
    ult = None
    for espera in (0, 10, 30):
        if espera:
            time.sleep(espera)
        try:
            with urllib.request.urlopen(urllib.request.Request(url + "?_=%d" % int(time.time()), headers=UA), timeout=90) as r:
                return r.status, r.read()
        except Exception as e:                    # falha de leitura é falha visível: vai para o resultado
            ult = "ERR:%s" % type(e).__name__
    return ult, b""


res, ruins = [], []
for onde, base, raiz, nome in ALVOS:
    st, b = pegar(base + nome)
    local = (raiz / nome).read_bytes() if (raiz / nome).is_file() else None
    t = b.decode("utf-8", "replace")
    r = {"onde": onde, "arquivo": nome, "http": st, "bytes_no_ar": len(b), "doi_novo": t.count(novo), "doi_anterior": t.count(velho),
         "igual_ao_local": (local is not None and hashlib.sha256(b).hexdigest() == hashlib.sha256(local).hexdigest()),
         "doi_novo_no_local": (local.decode("utf-8", "replace").count(novo) if local is not None else None),
         "doi_anterior_no_local": (local.decode("utf-8", "replace").count(velho) if local is not None else None)}
    res.append(r)
    if st != 200 or not r["igual_ao_local"]:
        ruins.append("%s/%s" % (onde, nome))
    print("%-8s %-16s http %-4s novo %2d (local %s) | anterior(%s) %2d (local %s) | %s" % (
        onde, nome, st, r["doi_novo"], r["doi_novo_no_local"], v_ant, r["doi_anterior"], r["doi_anterior_no_local"],
        "igual ao local" if r["igual_ao_local"] else "DIFERE do local"))
sai = {"quando": time.strftime("%Y-%m-%dT%H:%M:%S"), "doi_novo": "10.5281/zenodo." + novo, "doi_anterior": "10.5281/zenodo." + velho, "versao_anterior": v_ant,
       "medidas": res, "diferem_do_local_ou_sem_200": ruins}
(W / "MEDIDA_NO_AR_ZENODO_v418.json").write_text(json.dumps(sai, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("RESULTADO:", "todas as %d páginas do ar são iguais ao local" % len(res) if not ruins else "DIFEREM ou sem 200: %s" % ruins)
sys.exit(1 if ruins else 0)
