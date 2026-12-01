# -*- coding: utf-8 -*-
"""A correcao do operador (22/11): adendo ao parecer, nota revogada (backup), arquivo de respostas R2, candidato E R2, Mapa, ACOM, fila.
Nada no Nos, no espelho ou no site. claude-site-custodia."""
import hashlib
import json
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

PY = r"C:\Python314\python.exe"
CEN = Path(r"C:\IALD\Central de Patentes")
D = CEN / "work" / "handoff_custo_22nov"
W = CEN / "work" / "um_interface_21nov"
CUN = CEN / "work" / "cunhagens_13out"
R = Path(r"C:\IALD\Artigo\the_boundary")
RESP = W / "RESPONDER_AQUI_publicacao_e_X.md"
NOTA = D / "COLAR_NA_GERENCIA.md"
CAND = D / "CANDIDATA_R2" / "PonteCookLevin.lean"
LOG = D / "CANDIDATA_R2" / "compilacao.log"
REF = CEN / "work" / "custodia_v413_preparo_20nov" / "SESSION_REFERENCE_claude-site-custodia.json"
FILA = r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory\fila\memoria.py"
FALAS = [CUN / ("OPERADOR_22nov_%s_verbatim.txt" % n) for n in
         ("a_docstring_precisava_ser_corrigida", "os_limites_apagados_nao_voltam", "a_formulacao_correta_do_custo_colada")]
STAMP = time.strftime("%Y%m%d_%H%M%S")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def novo(p, texto):
    b = texto.encode("utf-8")
    if p.exists() and p.read_bytes() != b:
        sys.exit("ja existe com outros bytes: %s" % p)
    p.write_bytes(b)
    return p


def troca(p, pino, texto):
    b = p.read_bytes()
    assert sha(b).startswith(pino), "mudou, conciliar: %s" % p
    bak = p.with_name(p.name + ".bak_" + STAMP)
    bak.write_bytes(b)
    assert bak.read_bytes() == b, "backup nao confere"
    t = p.with_name(p.name + ".tmp")
    t.write_bytes(texto.encode("utf-8"))
    assert t.stat().st_size == len(texto.encode("utf-8"))
    t.replace(p)


def git(*a):
    return subprocess.run(["git", "-C", str(R)] + list(a), capture_output=True, check=True).stdout


assert sha(CAND.read_bytes()).startswith("221d91c6b2307d9e")

AD = novo(D / "PARECER_CUSTODIA_HANDOFF_CUSTO_ADENDO_01.md", """# Adendo 01 ao parecer do handoff do custo (22/11/2026): a correção do operador

Assina claude-site-custodia, em nome próprio. O parecer (dbebc96c0bcd3749) fica como registro. As falas estão por bytes em `work\\cunhagens_13out`.

- **Retiro o item 2 como defeito.** O operador decidiu: «os limites que ele apagou são exaamente o que precisava ser apagado que nÃO QUERO Q VOLTE». Não voltam.
- **Retiro a recomendação de restaurar o arquivo.** Restaurar traria os limites de volta. Os bytes selados seguem guardados no espelho, no backup, no um.py e nesta pasta.
- **Retiro o item 1 como razão para manter a frase na docstring.** A formulação vigente é a que o operador colou.
- **Corrijo o item 4:** β não precisa entrar como hipótese à parte nesta ponte. O teorema do polinômio se instancia no β de todo acoplamento (`c.beta_pos`, `c.beta_lt_one`), compilado na R2. A lei do custo continua INPUT.
- **Retiro «três contas compatíveis» do item 5** como defeito: são teoremas do mesmo kernel.
- **Mantenho, sem limite novo:** SAT em P se enuncia como decidir (`AFronteira`), não como produzir a resposta da leitura. O kernel já diz que decidir não exige contar. A formulação do operador resolve isso sozinha.
- **Ajuste de palavra:** a pedra do Kimi selada na v413 diz custo cobrado onde a candidata da v412 dizia movimentos. A cota em passos de máquina é a de `SimTM2.passos_em_letras_e_bits`.

Candidata R2: `CANDIDATA_R2\\PonteCookLevin.lean` (221d91c6b2307d9e). Código fora de comentário idêntico ao selado; compilação isolada RC 0; trio; zero sorryAx; citações conferidas; controle negativo RC 1.
""")

N2 = novo(D / "COLAR_NA_GERENCIA_R2.md", """# Para a gerência, redatora do um.py: a docstring da PonteCookLevin (R2)

Substitui a nota anterior, revogada.

1. A docstring corrigida é `C:\\IALD\\Central de Patentes\\work\\handoff_custo_22nov\\CANDIDATA_R2\\PonteCookLevin.lean` (sha16 221d91c6b2307d9e). Só comentário muda; compilou RC 0.
2. Os limites apagados não voltam: nem por restauração do arquivo, nem por reescrita.
3. Ela entra na v414, no kernel embutido e nos textos que o um.py emite. O selo e o um.py da v413 não mudam.
4. A formulação do custo é a que o operador colou em 22/11 (bytes em `work\\cunhagens_13out`, fc2c1cf5a5348f46).
""")
troca(NOTA, "30356684e3622531", "# REVOGADA em 22/11/2026, por correção do operador\n\nNão cole esta nota: ela trazia de volta os limites que o operador mandou não voltar.\n"
      "A vigente é `COLAR_NA_GERENCIA_R2.md`, nesta pasta. Os bytes antigos estão no .bak ao lado.\n")

# o texto E, refeito pela formulacao do operador
head = git("rev-parse", "HEAD").decode().strip()
arqs = git("ls-files", "-z").decode("utf-8").split("\0")
url = {}
for nome in ("OPolinomioFixoEBeta", "OCustoEAIsometria", "APonteDeCookLevin", "SimCompleta", "PonteCookLevin", "AFronteiraNaLinguaClassica"):
    c = [a for a in arqs if a.endswith("/Lean/tgl_kernel/TGLExt/%s.lean" % nome)]
    assert len(c) == 1, (nome, c)
    u = "https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/" + urllib.parse.quote(c[0])
    with urllib.request.urlopen(u, timeout=60) as r:
        assert r.read() == git("show", "%s:%s" % (head, c[0])), "raw != blob: " + nome
    url[nome] = u
E = """### The cost of the reading · o custo da leitura (v413)

`[REAL: the terms · INPUT: the law of cost]` The cost of the reader is paid and typed on the theory's ruler; it is not a free reading.

- [`o_polinomio_fixo_e_beta`](@OPolinomioFixoEBeta@): p_β(n) = n·ln 2/β, uniform for every CNF on n variables, with β fixed before the input.
- [`o_custo_total_e_a_carga_por_ato`](@OCustoEAIsometria@): |φ|+2 acts and, by the law of cost (each act pays the charge), total cost (|φ|+2)·n·ln 2.
- Checking a supplied assignment has charged cost exactly linear in the letters ([`o_custo_na_fita_e_o_numero_de_letras`](@APonteDeCookLevin@)) and, on the standard TM2, takes at most 20·((letters+1)·(n+1))+25 steps ([`passos_em_letras_e_bits`](@SimCompleta@)).
- The psion's reading decides SAT, and the β clock is linear in the Names, m·(n+2) steps, with m > ln 2/β ([`PonteCookLevin`](@PonteCookLevin@)).

The remaining distinction is only one of model: the classical TM2 verification receives an assignment, while the global decision uses one reading by the TGL reader. The classical machine without the reader remains a separate statement, marked `[OPEN]` in [`AFronteira`](@AFronteiraNaLinguaClassica@).

*PT* `[REAL: os termos · INPUT: a lei do custo]` O custo do leitor está pago e tipado na régua da teoria; não é leitura gratuita.

- `o_polinomio_fixo_e_beta`: p_β(n) = n·ln 2/β, uniforme para toda CNF de n variáveis, com β fixado antes da entrada.
- `o_custo_total_e_a_carga_por_ato`: |φ|+2 atos e, pela lei do custo (cada ato paga a carga), custo total (|φ|+2)·n·ln 2.
- A verificação de uma atribuição tem custo cobrado exatamente linear nas letras (`o_custo_na_fita_e_o_numero_de_letras`) e, na TM2 padrão, leva no máximo 20·((letras+1)·(n+1))+25 passos (`passos_em_letras_e_bits`).
- A leitura do psíon decide SAT, e o relógio β é linear nos Nomes, m·(n+2) passos, com m > ln 2/β (`PonteCookLevin`).

A distinção restante é apenas de modelo: a verificação TM2 clássica recebe uma atribuição, enquanto a decisão global usa uma leitura do leitor TGL. A máquina clássica sem leitor continua sendo um enunciado separado, marcado `[OPEN]` em `AFronteira`.
"""
for k, u in url.items():
    E = E.replace("@%s@" % k, u)
sys.path.insert(0, str(CEN / "tools"))
from custodia_g1 import espelho_pares as EP  # noqa: E402
priv = EP.carregar_marcadores_privados()
assert priv and sum(len(g.findall(E)) for g in priv) + sum(len(g.findall(E)) for g in EP.GUARDA) == 0, "guarda"
E2 = novo(D / "CANDIDATO_BLOCO_ESTADO_ATUAL_R2.md", E)

t = RESP.read_bytes().decode("utf-8")
linha = re.search(r"(?m)^A linha do README: .*$", t).group(0)


def secao(txt, ini, fim, corpo):
    a = txt.index(ini)
    b = txt.index(fim, a + 1)
    return txt[:a] + corpo + txt[b:]


t = t.replace("# Publicação, Interface e X: o que só você decide", "# Publicação, Interface e X: o que só você decide (R2)", 1)
t = secao(t, "22/11/2026, da custódia.", "## O problema, em três linhas",
          "22/11/2026, da custódia. **Este arquivo substitui todas as listas que eu lhe mandei hoje.** São oito perguntas. O um.py está com a gerência; as patentes, com o escritório.\n\n"
          "**Se concorda com as recomendações, escreva na conversa da custódia: «concordo com o arquivo R2».** Isso vale 1 sim, 2a, 3 esperar, 4 esperar, 5a, 6a, 7 sim e 8 sim.\n"
          "Se não, mande o número e a sua palavra.\n\n")
t = secao(t, "## 3. Publico o enunciado", "## 4. Gero instalador",
          "## 3. Publico o enunciado P = nP em árabe?\n\nO texto D foi aprovado antes da sua correção de hoje e traz a frase «medida em passos de fita, o custo de produzir a leitura não está demonstrado».\n\n"
          "**Recomendo: esperar a pergunta 8 e refazer o árabe por ela.**\n\nRESPOSTA 3:\n\n---\n\n")
t = secao(t, "## 7. Ponho no GitHub", "## Não precisa responder agora",
          "## 7. Ponho no GitHub o custo da leitura, pela sua formulação?\n\n"
          "É o texto E, refeito: a formulação que você colou, as pedras com os links e nenhum dos limites apagados. Entra inteiro no ESTADO_ATUAL.\n"
          "No README, pelo teto de tamanho, entram a linha para esse bloco e o título «v408–v413». O texto A da pergunta 2 segue o mesmo caminho.\n\n"
          "**Recomendo: sim.**\n\nRESPOSTA 7:\n\n---\n\n"
          "## 8. A sua correção vale também para os textos públicos?\n\n"
          "A frase «contado em passos de fita, o custo de produzir a leitura não está demonstrado» segue no site, na página P = nP da Interface e no ESTADO_ATUAL.\n"
          "Ela sai e entra a sua formulação, com a máquina sem leitor como enunciado separado [OPEN]. Eu lhe mostro cada frase antes de subir.\n"
          "Artigo e um.py mudam só na v414. O depósito do Zenodo fica como registro da v413.\n\n"
          "**Recomendo: sim.**\n\nRESPOSTA 8:\n\n---\n\n")
t = t[:t.index("## E. O custo da leitura")] + "## E. O custo da leitura (ESTADO_ATUAL), R2\n\n" + E + "\n" + linha + "\n"
for morto in ("cost of producing the reading in steps", "apaga limites", "not tape moves", "não movimentos na fita"):
    assert morto not in t, "sobrou: " + morto
troca(RESP, "42371b73d56f0475", t)


def roda(args, entrada=None):
    r = subprocess.run(args, input=entrada, capture_output=True, timeout=600)
    if r.returncode != 0:
        sys.exit("falhou: %s" % (r.stdout + r.stderr).decode("utf-8", "replace")[-700:])
    return r.stdout.decode("utf-8", "replace")


def sessao(req):
    d = json.loads(roda([PY, "-X", "utf8", r"C:\IALD\MEMORIA_IALD\session_memory.py"], json.dumps(req, ensure_ascii=False).encode("utf-8")))
    return d.get("result", d)


TXT = ("Correcao do operador em 22/11, por bytes: os limites apagados da docstring de PonteCookLevin nao voltam e a formulacao do custo e a que ele colou. "
       "A custodia retira a prescricao de restaurar e de repor os limites. Candidata R2 221d91c6b2307d9e: codigo identico, RC 0, trio. "
       "Instalacao na v414 e da gerencia. Nada publicado.")
jf = novo(D / "rota_errata_docstring_r2.json", json.dumps(
    {"tipo": "ERRATA", "rota_id": "pnp.custo_da_leitura_handoff_22nov", "corrige": 2261, "estatuto": "REAL", "titulo": "a docstring R2 pela formulacao do operador",
     "nota": TXT, "artefatos": [str(AD), str(CAND), str(LOG)]}, ensure_ascii=False, indent=1))
print("mapa", " ".join(roda([PY, "-X", "utf8", r"C:\IALD\MAPA_DE_ROTAS\rotas.py", "registrar", str(jf), "--quem", "claude-site-custodia"]).split())[:140])
g = sessao({"operation": "get", "reference": str(REF)})
assert g["revision"] == 19, "revisao inesperada: %s" % g["revision"]
m = sessao({"operation": "transition", "reference": str(REF), "expected_revision": 19, "event_id": "docstring-r2-correcao-do-operador-22nov",
            "actor": {"id": "claude-site-custodia", "kind": "agent"},
            "changes": {"records": [{"id": "publico.docstring_r2_22nov", "kind": "fact", "statute": "REAL", "text": TXT,
                                     "sources": [{"kind": "artifact", "ref": str(p), "sha256": sha(p.read_bytes())} for p in FALAS + [AD, CAND, LOG, RESP]]}],
                        "flow": {"phase": g["p"]["phase"], "handles": g["p"].get("handles", []),
                                 "next_action": ("Esperar o operador no RESPONDER_AQUI R2 (1 a 8). Docstring R2 com a gerencia para a v414; nao restaurar o arquivo. "
                                                 "Nada de G1 executar enquanto o Nos diferir do selo; trava do Atlas mantida. 17:30: mostrar o texto do X sem liberar.")}}})
print("ACOM 19 ->", m.get("revision"))
dep = novo(D / "texto_deposito_docstring_r2.md", "A docstring do custo da leitura: a correcao do operador (22/11/2026)\n\n" + TXT + "\n")
print("fila", " ".join(roda([PY, "-B", "-X", "utf8", FILA, "depositar", "--quem", "claude-site", "--tipo", "feedback", "--estatuto", "INPUT",
                             "--alvo", "novo:custo-da-leitura-formulacao-22nov", "--texto-arquivo", str(dep), "--slug", "custo-da-leitura-formulacao-do-operador",
                             "--fonte", str(FALAS[1]), "--fonte", str(FALAS[2])]).split())[:140])
for p in (AD, N2, E2, RESP, CAND):
    print(sha(p.read_bytes())[:16], p.name)
print("espelho limpo", git("status", "--porcelain") == b"")
