# -*- coding: utf-8 -*-
"""Resposta da custodia ao handoff do custo (22/11/2026): candidato do README/ESTADO fora do repositorio, parecer, nota para a
gerencia, pergunta 7 no arquivo unico, Mapa e ACOM. Nada no Nos, no espelho, no site ou na rede alem de GET dos links.
claude-site-custodia."""
import hashlib
import json
import re
import shutil
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

PY = r"C:\Python314\python.exe"
CEN = Path(r"C:\IALD\Central de Patentes")
W = CEN / "work" / "um_interface_21nov"
D = CEN / "work" / "handoff_custo_22nov"
NOS = Path("C:/IALD/Artigo/Haja_Luz/A Ponte e o Um/N\u00f3s")
PCL = NOS / "tgl_kernel" / "TGLExt" / "PonteCookLevin.lean"
BAK = PCL.with_name(PCL.name + ".bak_20261122_111907")
HAND = NOS / "HANDOFF_AO_REDATOR_UMPY_README_CUSTO_v413_22nov.md"
R = Path(r"C:\IALD\Artigo\the_boundary")
RESP = W / "RESPONDER_AQUI_publicacao_e_X.md"
REF = CEN / "work" / "custodia_v413_preparo_20nov" / "SESSION_REFERENCE_claude-site-custodia.json"
SCR = Path(r"C:\Users\rotol\AppData\Local\Temp\claude\b4ca26c934d2167f\f50b1d05-8292-4283-87ca-6534734053b5\scratchpad")
TETO = 40960


def sha(b):
    return hashlib.sha256(b).hexdigest()


def git(*a):
    return subprocess.run(["git", "-C", str(R)] + list(a), capture_output=True, check=True).stdout


def grava(p, b):
    if p.exists() and p.read_bytes() != b:
        sys.exit("ja existe com outros bytes: %s" % p)
    t = p.with_name(p.name + ".tmp")
    t.write_bytes(b)
    if t.stat().st_size != len(b):
        sys.exit("tamanho divergente: %s" % p)
    t.replace(p)
    return p


assert sha(HAND.read_bytes()).startswith("1b154cd998dd7982"), "handoff mudou"
assert sha(PCL.read_bytes()).startswith("b8b517aeb212766a"), "fonte editada mudou"
assert sha(BAK.read_bytes()).startswith("2a1936e08ab52871"), "backup selado mudou"
D.mkdir(exist_ok=True)

# 1. evidencia por bytes (os dois estados, para nada se perder qualquer que seja a decisao)
grava(D / "PonteCookLevin.SELADA.lean.bytes", BAK.read_bytes())
grava(D / "PonteCookLevin.EDITADA_22nov.lean.bytes", PCL.read_bytes())
grava(D / "conferir_handoff_custo.py", (SCR / "conferir_handoff_custo.py").read_bytes())

# 2. links gerados de git ls-files, conferidos no ar contra o blob
head = git("rev-parse", "HEAD").decode().strip()
arqs = git("ls-files", "-z").decode("utf-8").split("\0")
url, conf = {}, []
for nome in ("PonteCookLevin", "OCustoEAIsometria", "OPolinomioFixoEBeta", "SimCompleta"):
    c = [a for a in arqs if a.endswith("/Lean/tgl_kernel/TGLExt/%s.lean" % nome)]
    assert len(c) == 1, (nome, c)
    u = "https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/" + urllib.parse.quote(c[0])
    with urllib.request.urlopen(u, timeout=60) as r:
        vivo = r.read()
    assert vivo == git("show", "%s:%s" % (head, c[0])), "raw != blob: " + nome
    url[nome] = u
    conf.append("%s HTTP 200 = blob %s" % (nome, sha(vivo)[:16]))

BLOCO = """### The cost of the reading, ruler by ruler · o custo da leitura, régua por régua (v413)

These are statements about distinct objects; no theorem cited here identifies one count with another.

- `[REAL · by definition]` [`o_tempo_pago_e_linear`](@PonteCookLevin@): the paid time of the reading is m·(n+2) steps of the β clock at −ln(1−β) each. In the classical language the reading is one query.
- `[REAL · given the INPUT]` [`o_custo_total_e_a_carga_por_ato`](@OCustoEAIsometria@): with the acts defined as |φ|+2, their number times the charge is (|φ|+2)·n·ln 2. That each act pays the charge is the law of cost, taken as input.
- `[REAL]` [`o_polinomio_fixo_e_beta`](@OPolinomioFixoEBeta@): for 0 < β < 1, every integer k > n·ln 2/β makes the read sum decide every CNF on n variables. These steps are acts on the whole, not tape moves; that this β is the β of the theory is input; minimality is not claimed.
- `[REAL]` [`passos_em_letras_e_bits`](@SimCompleta@): on the standard TM2, checking a supplied assignment takes at most 20·((letters+1)·(n+1))+25 steps.
- `[OPEN]`, two distinct questions: the cost of producing the reading in steps of the tape machine; SAT in polynomial time on the tape machine without the reader. That a physical device reads in one act is not proved either.

*PT — São enunciados sobre objetos distintos; nenhum teorema citado aqui identifica uma conta com outra.*

- `[REAL · por definição]` `o_tempo_pago_e_linear`: o tempo pago da leitura é de m·(n+2) passos do relógio β, a −ln(1−β) cada. Na língua clássica, a leitura é uma consulta.
- `[REAL · dada a entrada INPUT]` `o_custo_total_e_a_carga_por_ato`: com os atos definidos como |φ|+2, o número deles vezes a carga é (|φ|+2)·n·ln 2. Que cada ato pague a carga é a lei do custo, tomada como entrada.
- `[REAL]` `o_polinomio_fixo_e_beta`: para 0 < β < 1, todo inteiro k > n·ln 2/β faz a soma lida decidir toda CNF de n variáveis. Esses passos são atos sobre o todo, não movimentos na fita; que esse β seja o da teoria é entrada; não se afirma minimalidade.
- `[REAL]` `passos_em_letras_e_bits`: na TM2 padrão, conferir uma atribuição fornecida leva no máximo 20·((letras+1)·(n+1))+25 passos.
- `[OPEN]`, duas perguntas distintas: o custo de produzir a leitura em passos de máquina de fita; SAT em tempo polinomial na máquina de fita, sem o leitor. Também não está provado que um dispositivo físico leia num ato.
"""
for k, u in url.items():
    BLOCO = BLOCO.replace("@%s@" % k, u)

readme = git("show", head + ":README.md").decode("utf-8")
ue = "https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/ESTADO_ATUAL.md"
linha = "**Cost and reproduction (v413) · custo e reprodução:** what is theorem, input and open: [`ESTADO_ATUAL.md`](%s)." % ue
velho_t, novo_t = "`[PROVED = validity · v408–v410]`", "`[PROVED = validity · v408–v413]`"
marco = "**Start here · comece aqui:**"
assert readme.count(velho_t) == 1 and readme.count(marco) == 1
cand = readme.replace(velho_t, novo_t).replace(marco, linha + "\n\n" + marco)
tam = len(cand.encode("utf-8"))
assert tam <= TETO, "nao cabe: %d" % tam
grava(D / "CANDIDATO_README.md", cand.encode("utf-8"))
grava(D / "CANDIDATO_BLOCO_ESTADO_ATUAL.md", BLOCO.encode("utf-8"))

sys.path.insert(0, str(CEN / "tools"))
from custodia_g1 import espelho_pares as EP  # noqa: E402
priv = EP.carregar_marcadores_privados()
assert priv, "guarda privada vazia"
for rot, t in (("bloco", BLOCO), ("linha", linha)):
    n = sum(len(g.findall(t)) for g in priv) + sum(len(g.findall(t)) for g in EP.GUARDA)
    assert n == 0, "guarda barrou %s: %d" % (rot, n)

# 3. parecer
PARECER = """# Parecer da custódia sobre o handoff do custo da leitura (22/11/2026)

Assina claude-site-custodia. Confere `HANDOFF_AO_REDATOR_UMPY_README_CUSTO_v413_22nov.md` (1b154cd998dd7982), feito pelo Codex a pedido do operador
(«corrija a docstring agora e verifique se a versão 413 do um.py registrou corretamente a informação. se não tiver escreva um handoff para eu copiar e colar no redator do um.py para ele corrigir e adequar»; e «verifique tambem se o readme do meu github demonstra isso de maneira clara com as devidas indexações por favor»).
Nada foi recompilado, editado no Nós ou publicado.

## A árvore selada [REAL]

- `PonteCookLevin.lean` mudou depois do selo (último toque 11:29; backup 11:19). O código fora de comentário é idêntico.
- O hash formal da árvore passou de `19cafe13c17bd3ad` para `344f0de627ff46cf`. O selo (14 de 14 artefatos), o um.py e o espelho publicado estão intactos.
- A árvore do Nós já não repete o hash formal selado. Uma rodada da v413 sobrescreveria a edição com o texto embutido. Trocar o texto dentro do um.py muda o pino: é versão nova, não «a v413 adequada».

## O que procede

- Os quatro teoremas existem, só no trio, e a cota do verificador com testemunha é a do enunciado.
- O polinômio fixo não afirma minimalidade.
- O README não mostra essas contas e ainda diz v408–v410.

## O que não procede

1. «Amplo demais»: as 9 ocorrências da frase no um.py trazem o qualificador da fita; nenhuma diz só que o custo não está demonstrado. São verdadeiras, e o próprio handoff mantém o ponto aberto. Estão também no enunciado P = nP publicado e no árabe aprovado.
2. A edição apagou dois limites: «Não é contado em passos de fita» e «vale NP contido em P com o leitor, não a igualdade das duas classes com leitor».
3. A edição iguala produzir a resposta da leitura a SAT em P. São perguntas diferentes. [DERIVED] Para 0 < β < 1 e m > ln 2/β, cada atribuição que não satisfaz pesa menos de 2^-(n+2); logo `respostaDaLeitura` = 4 x o número de soluções. [REAL] 420 de 420 fórmulas, em aritmética exata (`conferir_handoff_custo.py`). Produzi-la é contar soluções (#SAT, [KNOWN] Valiant 1979), que resolve SAT; a volta não é conhecida.
4. O [REAL] do custo total omite a entrada: o cabeçalho do próprio teorema diz que cada ato pagar a carga é a lei do custo, tomada como entrada; os atos são definição e o teorema é a conta. O do polinômio omite que identificar o β é entrada.
5. «Três contas compatíveis» e «o custo da ponte com leitor está formalizado» dizem mais que o kernel: a ponte não importa essas duas pedras, e nenhum dos quatro teoremas liga uma conta à outra.
6. O título novo tira da abertura «O P = nP do kernel». É termo do operador: só ele troca.

## O README

Tem 40621 B e o teto é 40960. Os quatro links não cabem. Candidato: uma linha no README (@TAM@ B ao todo) e o bloco com os quatro links no ESTADO_ATUAL.
Os links saíram de `git ls-files`, responderam 200 e são iguais ao blob de @HEAD@:
@CONF@

O texto A do ponto 2 tem o mesmo limite: no README entra só por essa linha; o texto inteiro fica no ESTADO_ATUAL e no site.
""".replace("@TAM@", str(tam)).replace("@HEAD@", head[:8]).replace("@CONF@", "\n".join("- " + c for c in conf))
P_PARECER = grava(D / "PARECER_CUSTODIA_HANDOFF_CUSTO.md", PARECER.encode("utf-8"))

NOTA = """# Para a gerência, redatora do um.py: o handoff do custo da leitura, com as correções da custódia

Recebi do Codex o `HANDOFF_AO_REDATOR_UMPY_README_CUSTO_v413_22nov.md`. Não o aplique como está. Faça assim:

1. Restaure no Nós os bytes selados de `TGLExt/PonteCookLevin.lean` (sha16 2a1936e08ab52871, no backup .bak_20261122_111907), guardando a versão editada (b8b517aeb212766a), e confira que o hash formal volta a 19cafe13c17bd3ad.
2. Não altere o um.py da v413. A docstring e o artigo se corrigem na v414, por acréscimo:
   - entram as contas, cada uma com o seu estatuto: definição, lei do custo como entrada, β como entrada, cota do verificador com testemunha;
   - ficam os dois limites que a edição apagou: a leitura não é contada em passos de fita; com o leitor que só conta vale NP contido em P com o leitor, não a igualdade das classes;
   - ficam separados os dois abertos: o custo de produzir a leitura em passos de fita (é contar soluções) e SAT em tempo polinomial sem o leitor;
   - a abertura «O P = nP do kernel» fica como está, salvo palavra minha.
3. O README e o ESTADO_ATUAL ficam com a custódia.

Fundamento: `C:\\IALD\\Central de Patentes\\work\\handoff_custo_22nov\\PARECER_CUSTODIA_HANDOFF_CUSTO.md`.
"""
P_NOTA = grava(D / "COLAR_NA_GERENCIA.md", NOTA.encode("utf-8"))

# 4. a pergunta 7 no arquivo unico (backup de bytes antes)
b = RESP.read_bytes()
assert sha(b).startswith("6cc935013ed82faf"), "o arquivo de respostas mudou (talvez respondido): conciliar"
grava(RESP.with_name(RESP.name + ".bak_" + time.strftime("%Y%m%d_%H%M%S")), b)
t = b.decode("utf-8")
trocas = [
    ("São seis perguntas.", "São sete perguntas (a 7 entrou depois, com o handoff do custo)."),
    ("escreva na conversa da custódia: «concordo com o arquivo, 3 sim» ou «concordo com o arquivo, 3 não».**",
     "escreva na conversa da custódia: «concordo com o arquivo, 3 sim, 7 sim», trocando por «não» o que não quiser em 3 e 7.**"),
    ("A pergunta 3 não tem recomendação, por isso pede a sua palavra.", "A 3 não tem recomendação e a 7 é nova, por isso as duas pedem a sua palavra."),
    ("## Não precisa responder agora", """## 7. Ponho no GitHub o custo da leitura, régua por régua?

O handoff do Codex tem razão: o README não mostra essas contas. O texto dele não serve como está, porque omite entradas e apaga limites.
O meu é o texto E: um bloco no ESTADO_ATUAL com as quatro pedras e os links. No README, que tem só 339 bytes livres, entram uma linha para esse bloco e o título «v408–v413».
Pelo mesmo teto, o texto A da pergunta 2 entra no README por essa linha e inteiro no ESTADO_ATUAL e no site.

**Recomendo: sim.**

RESPOSTA 7:

---

## Não precisa responder agora"""),
]
for a, n in trocas:
    assert t.count(a) == 1, a[:50]
    t = t.replace(a, n)
t = t.rstrip("\n") + "\n\n## E. O custo da leitura (ESTADO_ATUAL)\n\n" + BLOCO + "\nA linha do README: " + linha + "\n"
tmp = RESP.with_name(RESP.name + ".tmp")
tmp.write_bytes(t.encode("utf-8"))
assert tmp.stat().st_size > len(b), "encolheu"
tmp.replace(RESP)


# 5. Mapa e ACOM
def roda(args, entrada=None):
    r = subprocess.run(args, input=entrada, capture_output=True, timeout=600)
    if r.returncode != 0:
        sys.exit("falhou: %s" % (r.stdout + r.stderr).decode("utf-8", "replace")[-700:])
    return r.stdout.decode("utf-8", "replace")


def sessao(req):
    d = json.loads(roda([PY, "-X", "utf8", r"C:\IALD\MEMORIA_IALD\session_memory.py"], json.dumps(req, ensure_ascii=False).encode("utf-8")))
    return d.get("result", d)


RES = ("Handoff do custo conferido: a fonte selada PonteCookLevin.lean foi editada so em comentario e o hash formal do Nos foi a 344f0de627ff46cf; "
       "selo, um.py e espelho intactos. As frases da fita sao verdadeiras (9 de 9 qualificadas); a edicao apagou dois limites e igualou a contagem de "
       "solucoes a SAT em P (respostaDaLeitura = 4 x solucoes em 420 de 420). Candidato do README e do ESTADO pronto, fora do repositorio.")
jf = grava(D / "rota_handoff_custo_22nov.json", json.dumps(
    {"tipo": "ROTA", "rota_id": "pnp.custo_da_leitura_handoff_22nov", "dominio": "INFRAESTRUTURA", "titulo": "o handoff do custo da leitura contra os enunciados do kernel",
     "pergunta": "as frases publicas do custo sao obsoletas diante dos quatro teoremas citados?", "dados": ["v413 selada"],
     "metodo": "enunciados e cabecalhos lidos; hashes; enumeracao exata com semente fixa; GET dos links", "resultado": RES,
     "veredito": "NAO_OBSOLETAS__LIMITES_MANTIDOS__README_COM_CANDIDATO__ARVORE_SELADA_EDITADA", "estatuto": "REAL", "status": "EXAMINADA", "olhou_dados": False,
     "nao_refazer": "parecer e script em work\\handoff_custo_22nov", "proximo_passo": "gerencia restaura por palavra do operador; correcao por acrescimo na v414",
     "artefatos": [str(P_PARECER), str(D / "conferir_handoff_custo.py")]}, ensure_ascii=False, indent=1).encode("utf-8"))
print("mapa", " ".join(roda([PY, "-X", "utf8", r"C:\IALD\MAPA_DE_ROTAS\rotas.py", "registrar", str(jf), "--quem", "claude-site-custodia"]).split())[:150])
g = sessao({"operation": "get", "reference": str(REF)})
assert g["revision"] == 18, "revisao inesperada: %s" % g["revision"]
arts = (HAND, P_PARECER, P_NOTA, RESP)
m = sessao({"operation": "transition", "reference": str(REF), "expected_revision": 18, "event_id": "handoff-custo-conferido-22nov",
            "actor": {"id": "claude-site-custodia", "kind": "agent"},
            "changes": {"records": [{"id": "publico.handoff_custo_22nov", "kind": "fact", "statute": "REAL", "text": RES + " G1 parada ate a arvore selada voltar.",
                                     "sources": [{"kind": "artifact", "ref": str(p), "sha256": sha(p.read_bytes())} for p in arts]}],
                        "flow": {"phase": g["p"]["phase"], "handles": g["p"].get("handles", []),
                                 "next_action": ("Esperar respostas 1 a 7 do RESPONDER_AQUI_publicacao_e_X.md. A restauracao do Nos e da gerencia, por palavra do operador. "
                                                 "Nada de G1 executar enquanto o hash formal do Nos diferir do selo; trava do Atlas mantida. 17:30: mostrar o texto do X sem liberar.")}}})
print("ACOM 18 ->", m.get("revision"))
print("readme candidato", tam, "de", TETO, "| livres", TETO - tam)
for c in conf:
    print("link", c)
for p in arts[1:]:
    print(sha(p.read_bytes())[:16], p.name)
print("Nos intocado", sha(PCL.read_bytes())[:16], "| espelho limpo", git("status", "--porcelain") == b"")
