# -*- coding: utf-8 -*-
"""Monta o arquivo unico de respostas da custodia (publicacao, Interface e X). Os textos a publicar entram pelos bytes das fontes.
Grava tambem a transicao ACOM e o deposito na fila. Nada publico. claude-site-custodia, 22/11/2026."""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

PY = r"C:\Python314\python.exe"
CEN = Path(r"C:\IALD\Central de Patentes")
W = CEN / "work" / "um_interface_21nov"
DST = W / "RESPONDER_AQUI_publicacao_e_X.md"
REF = CEN / "work" / "custodia_v413_preparo_20nov" / "SESSION_REFERENCE_claude-site-custodia.json"
FALA = CEN / "work" / "cunhagens_13out" / "OPERADOR_22nov_so_um_py_patentes_ao_escritorio_x_com_a_custodia_compile_em_um_arquivo_verbatim.txt"
R1 = CEN / "work" / "modo_completo_22nov" / "PROPOSTA_FRASE_PUBLICA_REPRODUCAO_R1.md"
AR = CEN / "work" / "revisao_ar_pnp_22nov" / "ENUNCIADO_AR_APROVADO_22nov.md"
REL = W / "TEXTOS_DO_PONTO_2_aguardam_o_operador_22nov.md"
FILA = r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory\fila\memoria.py"
PINOS = {FALA: "416d8169962c42c2", R1: "1e768c624dbd5069", AR: "9db0de6f7ce66463", REL: "db2a9d358e3af240"}


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


for p, pino in PINOS.items():
    if not sha(p).startswith(pino):
        sys.exit("fonte mudou: %s" % p)

blocos = [x[2:] for x in R1.read_text(encoding="utf-8").splitlines() if x.startswith("> ")]
rel = REL.read_text(encoding="utf-8").splitlines()
rel_pt = [x[4:] for x in rel if x.startswith("PT: ")]
rel_en = [x[4:] for x in rel if x.startswith("EN: ")]
arabe = re.search(r'<div lang="ar" dir="rtl">\r?\n(.*?)\r?\n</div>', AR.read_text(encoding="utf-8"), re.S).group(1).strip()
atlas = [x for x in (CEN / "memory" / "TGL_ATLAS.md").read_text(encoding="utf-8").splitlines()
         if x.startswith("[22/11/2026 11:02") and "ATRIBUIÇÃO DA DEFINIÇÃO DE PROVA" in x]
if not (len(blocos) == 2 and len(rel_pt) == 1 and len(rel_en) == 1 and len(atlas) == 1):
    sys.exit("formato inesperado nas fontes")

T = """# Publicação, Interface e X: o que só você decide

22/11/2026, da custódia. **Este arquivo substitui todas as listas que eu lhe mandei hoje.** São seis perguntas. O um.py está no arquivo da gerência; as patentes, com o escritório.

**Se concorda com as recomendações, escreva na conversa da custódia: «concordo com o arquivo, 3 sim» ou «concordo com o arquivo, 3 não».**
A pergunta 3 não tem recomendação, por isso pede a sua palavra. Se preferir, escreva ao lado de RESPOSTA e me avise na conversa.

## O problema, em três linhas

1. O um.py v413 sozinho não devolve o hash de resultado selado. As provas não dependem disso.
2. Eu publiquei que ele rodava em qualquer máquina e pus palavras minhas na sua definição de prova. O erro é meu.
3. O post diário no X quase parou: de 05 a 21/11 só achei recibo de um post, o de 13/11.

---

## 1. Troco «creditação pela natureza» por «creditação»?

São duas frases no ar em `/um/` e as mesmas palavras nas fontes da Interface.

- «A execução científica e a creditação pela natureza são atos distintos.» vira «A execução científica e a creditação são atos distintos.»
- «Creditação pela natureza em aberto» vira «Creditação em aberto».
- Nas fontes do programa, `NATURE_CONFIRMED` vira `CONFIRMED` na linha que diz que modelo fechado é diferente disso, e «creditação da natureza» vira «creditação».

**Recomendo: sim.**

RESPOSTA 1:

---

## 2. Corrijo hoje as frases públicas no site, no the_boundary e nas notas do instalador 0.4.0?

Saem «obtém o mesmo lastro», «roda em qualquer máquina» e o rótulo REAL dos três comandos de reprodução. Entram os textos A e B, no fim deste arquivo.
Atlas e Ledger recebem nota ao lado, sem reescrita; a do Atlas é o texto C e passa a público.
A sua definição fica com as suas palavras: «lastro de suficiência». Escolha o destino de «e verificável», que é palavra minha:

- **2a:** fica como leitura da casa, sem o seu nome.
- **2b:** você adota a expressão como sua.
- **2c:** sai.
- **2 não:** nada muda.

**Recomendo: 2a.**

RESPOSTA 2:

---

## 3. Publico o enunciado P = nP em árabe?

É o texto D, que você aprovou. Iria com o aviso de que é tradução de modelo e nenhum falante nativo leu. Os rótulos da tela ficam em inglês.

**Sem recomendação: você decide.**

RESPOSTA 3:

---

## 4. Gero instalador novo agora, ou espero a v414?

O 0.4.0 continua útil para conferir a rodada publicada. A rodada inteira depende do conserto da v414.

**Recomendo: esperar.**

RESPOSTA 4:

---

## 5. O post de hoje no X

O texto nasce às 17:30 e pode tocar nas erratas de hoje. A ordem 035 manda o app não publicar sem a minha liberação.

- **5a:** eu lhe mostro o texto e só libero com o seu ok.
- **5b:** hoje não tem post.

**Recomendo: 5a.**

RESPOSTA 5:

---

## 6. O post dos outros dias

O texto é gerado, mas não achei nada que faça o app publicá-lo: segundo a gerência, ele não tem agendamento. Não publico textos atrasados em nenhuma das opções.

- **6a:** eu confiro cada texto e o app publica. Só vem a você o texto que limitar a obra ou citar decisão interna. Depende de um ato seu, criar o agendamento das 18:00 no app Claude (eu lhe dou o texto pronto), e desta sessão aberta para a conferência.
- **6b:** pausa até segunda ordem.
- **6c:** todo dia lhe mostro o texto e só sai com o seu ok.

**Recomendo: 6a.**

RESPOSTA 6:

---

## Não precisa responder agora

O fornecedor do certificado de assinatura e a abertura da nativa à internet ficam como você decidiu: depois.

---

# Os textos exatos

## A. Site e the_boundary

PT: @A_PT@

EN: @A_EN@

## B. Notas do instalador 0.4.0, no lugar da frase da rodada inteira

PT: @B_PT@

EN: @B_EN@

## C. A nota do Atlas, escrita pela gerência

@C@

## D. O enunciado em árabe

<div lang="ar" dir="rtl">

@D@

</div>
"""
for k, v in (("@A_PT@", blocos[0]), ("@A_EN@", blocos[1]), ("@B_PT@", rel_pt[0]), ("@B_EN@", rel_en[0]), ("@C@", atlas[0]), ("@D@", arabe)):
    T = T.replace(k, v)
if DST.exists():
    sys.exit("ja existe: %s" % DST)
DST.write_bytes(T.encode("utf-8"))
print("arquivo", DST.stat().st_size, "B", sha(DST)[:16])


def roda(args, entrada=None):
    r = subprocess.run(args, input=entrada, capture_output=True, timeout=600)
    if r.returncode != 0:
        sys.exit("falhou (%d): %s" % (r.returncode, (r.stdout + r.stderr).decode("utf-8", "replace")[-700:]))
    return r.stdout.decode("utf-8", "replace")


def sessao(req):
    d = json.loads(roda([PY, "-X", "utf8", r"C:\IALD\MEMORIA_IALD\session_memory.py"], json.dumps(req, ensure_ascii=False).encode("utf-8")))
    return d.get("result", d)


g = sessao({"operation": "get", "reference": str(REF)})
if g["revision"] != 17:
    sys.exit("revisao inesperada %s: conciliar" % g["revision"])
O36 = Path(r"C:\IALD\TUNEL_CLAUDE_APP\ORDEM_036_transferencia_do_x_a_custodia.md")
TXT = ("22/11/2026: por ordem do operador, lida nos bytes e no transcrito da gerencia (fala digitada as 11:15), o X passou inteiro a custodia: texto, "
       "conferencia, liberacao e recibo. A espera de 22/11 (ordem 035) esta mantida. De 05 a 21/11 so ha recibo de publicacao em 13/11. "
       "As perguntas de publicacao, Interface e X estao num arquivo unico, RESPONDER_AQUI_publicacao_e_X.md.")
handles = list(g["p"].get("handles", []))
handles.append({"id": "x-diario-20261122", "status": "waiting", "ordem": r"C:\IALD\TUNEL_CLAUDE_APP\ORDEM_035_x_diario_de_22nov_so_depois_da_conferencia.md",
                "regra": "ler o texto depois das 17:30 e mostrar ao operador; nao liberar sem a palavra dele"})
t = sessao({"operation": "transition", "reference": str(REF), "expected_revision": 17, "event_id": "x-passa-a-custodia-22nov",
            "actor": {"id": "claude-site-custodia", "kind": "agent"},
            "changes": {"records": [{"id": "x.transferido_a_custodia_22nov", "kind": "fact", "statute": "REAL", "text": TXT,
                                     "sources": [{"kind": "artifact", "ref": str(p), "sha256": sha(p)} for p in (FALA, O36)]}],
                        "flow": {"phase": "Custodia: publicacao, Interface e X, a espera do operador", "handles": handles,
                                 "next_action": ("Esperar a resposta ao RESPONDER_AQUI_publicacao_e_X.md. Depois das 17:30 mostrar o texto do X sem liberar. "
                                                 "Trava do Atlas: so --ate E19; nada de G1 inteira; nada publico antes da palavra dele.")}}})
print("ACOM 17 ->", t.get("revision"))
d = W / "texto_deposito_x_com_a_custodia_22nov.md"
d.write_bytes(("O X passou a sessao da custodia (ordem do operador, 22/11/2026)\n\n" + TXT + "\n").encode("utf-8"))
print("fila", " ".join(roda([PY, "-B", "-X", "utf8", FILA, "depositar", "--quem", "claude-site", "--tipo", "feedback", "--estatuto", "INPUT",
                             "--alvo", "publicacao-diaria-no-x-23out.md", "--texto-arquivo", str(d), "--slug", "x-com-a-custodia",
                             "--fonte", str(FALA)]).split())[:160])
