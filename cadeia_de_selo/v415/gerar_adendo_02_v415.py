# -*- coding: utf-8 -*-
"""c1, 26/11/2026: ADDENDUM 02 to the handoff of v415, by script. Errata BESIDE found in the custody's independent verification of 26/11
(the handoff and addendum 01 are pinned and are not touched). Every hash and every quoted value is read from the files.
Writes HANDOFF_v415_ADENDO_02_ERRATAS_DA_VERIFICACAO.md beside this script (refuses to overwrite). usage: gerar_adendo_02_v415.py"""
import datetime
import glob
import hashlib
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
C = r"C:\IALD\Central de Patentes"
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
OUT = os.path.join(HERE, "HANDOFF_v415_ADENDO_02_ERRATAS_DA_VERIFICACAO.md")
rd = lambda p: open(p, "rb").read()
sha = lambda p: hashlib.sha256(rd(p)).hexdigest()
H = os.path.join(NOS, "HANDOFF_v415_CUSTODIA.md")
A1 = os.path.join(HERE, "HANDOFF_v415_ADENDO_01_BN_B22.md")
TREE = os.path.join(NOS, "A_PROVA_DA_QG_TGL_arvore.md")
GEN = os.path.join(C, "work", "cadeia_de_selo", "arvore_da_prova.py")
CAND = os.path.join(HERE, "A_PROVA_DA_QG_TGL_arvore.CANDIDATA_v415_20261126_1505.md")
IDX = os.path.join(C, "work", "cadeia_de_selo", "atlas_indice.py")
TORRE = r"C:\IALD\TORRE_IALD\TORRE_v415.json"
core = json.loads(rd(os.path.join(NOS, "um_absoluto.json")))["core"]
seal = json.loads(rd(os.path.join(NOS, "um_absoluto_selo.json")))
band = core["bandeiras_do_gate_v403"]
assert "ALL_18_FLAGS_ARE_COMPUTED_NONE_IS_A_LITERAL" in band["verdict"]
hand = rd(H).decode("utf-8")
assert "15 computed + 3 literal gate flags" in hand and "«1: concordo»" in hand
tree = rd(TREE).decode("utf-8")
l212 = next(i for i, l in enumerate(tree.split("\n"), 1) if l.startswith("- **AS PEDRAS DA v415**"))
assert tree.split("\n")[l212 - 1].rstrip("\r").endswith("Validade no kernel não é creditação; o gate não se move.")
f1 = glob.glob(os.path.join(C, "work", "cunhagens_13out", "OPERADOR_25nov_1_concordo_pacote_R13_*verbatim.txt"))
assert len(f1) == 1
b1 = rd(f1[0])
assert b1.strip() == b"1:concordo"
pil = seal["quantum_pillar_reuse_v386"]
text = """# HANDOFF v415 — ADENDO 02 (%(quando)s, gerência c1): erratas ao lado, achadas na verificação independente da custódia

O handoff (`Nós\\HANDOFF_v415_CUSTODIA.md`, sha16 `%(h)s`) e o adendo 01 (sha16 `%(a1)s`) ficam como estão. Este adendo corrige ao lado, em nome próprio da gerência. Nada aqui muda o selo, o `um.py` nem o gate. A verificação: `work\\custodia_v415_26nov\\VERIFICACAO_INDEPENDENTE_v415\\`.

## 1. A árvore da prova dizia que o gate não se move [REAL, medido]

- A árvore instalada com a v415 (`Nós\\A_PROVA_DA_QG_TGL_arvore.md`, sha16 `%(tree)s`), na linha das pedras da v415 (l.%(l212)d), termina com: `Validade no kernel não é creditação; o gate não se move.` É falso para a v415: a frase veio do molde da linha da v413 no gerador da gerência. A mesma árvore mostra o gate sem o veredito dos quatro degraus ao lado (achado V415-P05).
- O gerador está corrigido (`work\\cadeia_de_selo\\arvore_da_prova.py`, sha16 `%(gen)s`): a tabela do estado traz os dois vereditos lidos do selo; a seção do gate traz o degrau da prova final, lido de `final_proof_v415`; a linha da v415 diz o que o core diz.
- A árvore corrigida está como candidata, gerada sem tocar no Nós: `work\\cadeia_de_selo\\v415\\%(candn)s` (%(candb)d B, sha256 `%(cand)s`). Entra no Nós, com esses bytes, quando a custódia avisar; depois vai ao espelho e ao `llms-full.txt` do site.

## 2. A re-âncora do Atlas dizia gate INTOCADO [REAL, medido]

- A re-âncora de 26/11 no cabeçalho do `TGL_ATLAS.md` trazia a palavra INTOCADO ao lado do veredito da prova final (achado L02). A palavra vinha do molde da ferramenta do índice. Corrigido ao lado no Atlas (marcador `errata_reancora_v415_gate_26nov`) e na ferramenta (`work\\cadeia_de_selo\\atlas_indice.py`, sha16 `%(idx)s`).
- A mesma ferramenta contava 75 módulos novos na v415. São 78 (e 9 na v414): três nomes do razonete do `um.py` estão escritos com o sublinhado escapado (`OSolverGF2_Parte2`, `OSolverGF2_Parte3`, `OSolverGF2_Parte4`) e o molde não os lia (achado L11). Corrigido ao lado no Atlas e na ferramenta; o índice vivo foi regenerado.

## 3. O bloco NOTA_EN_v415 do handoff [REAL, conferido no core]

- O bloco diz: `The reservation of v392 (15 computed + 3 literal gate flags; the unilateral V11 step) is [DECLARED by the audit] and F8.1 is open.` A parte das bandeiras envelheceu na v403. O core selado diz, em `bandeiras_do_gate_v403.verdict`: `%(band)s`. Leitura vigente: as 18 bandeiras dos quatro degraus são calculadas e 15 entram no veredito; o degrau experimental segue lendo o rito V11, unilateral. O bloco é verbatim e não se edita.

## 4. A citação da resposta do operador [REAL, pelos bytes]

- O handoff cita a resposta da pergunta 1 como «1: concordo», pelos bytes do arquivo de 25/11 (`%(f1n)s`, sha16 `%(f1)s`). Os bytes desse arquivo são `%(b1)s`, sem o espaço. A grafia com espaço é a da mensagem de 26/11. Vale o que os bytes dizem.

## 5. O que fica para a v416 (o selado não se reescreve)

- [REAL, medido pela gerência] Os dois segmentos fixos de `quantum_pillar_reuse_v386` quando o pilar é calculado: o selo traz `reused` = %(reused)s e o veredito `%(pilv)s`.
- [REAL, medido pela gerência] Três nomes do razonete com o sublinhado escapado (item 2).
- [DECLARADO pela verificação; a conferir pela gerência] O check de nome "o gate deste rito tem o mesmo veredito do gate da base", de `kh_n1_cobertura_v415` e `pedras_v415` compara com o literal dos quatro degraus e roda antes do passo da prova final (V415-RC-11). Os moldes dos registros da v415 perderam o sufixo que os da v414 têm (V415-RC-10). Literais dentro do selo que ainda leem o estado anterior do gate: `estatuto_da_prova_v391.verdict`, `a_regua`, `prova_1_kernel.gate` (V415-P07). O resumo em inglês cita a bandeira do caminho da computação e cala a da natureza (TX-10). Duas menções ao gate sem os quatro degraus ao lado, no ESTADO e no README (V415-P06).
- O enunciado árabe aprovado de P = nP diz que a versão v413 escreve a ponte: é fato histórico; tradução nova só com o operador.

## 6. O que a gerência entregou à custódia nesta data

- O commit `memoria(v415)` na Central, com o índice vivo e a memória central (o hash está no aviso à custódia e no diário da cadeia).
- O contrato da Torre para a v415 (`C:\\IALD\\TORRE_IALD\\TORRE_v415.json`, sha16 `%(torre)s`), com os dois vereditos do selo.
- As redações 1 a 7 da custódia, ratificadas ou corrigidas (frase do gate com a marca de validade; a camada dos dispositivos com `VALIDADE_NAO_CREDITACAO`; a negação do teste da natureza com as cinco frases obrigatórias do registro `h0dn_bg1_v411`).
""" % {"quando": datetime.datetime.now().strftime("%d/%m/%Y %H:%M"), "h": sha(H)[:16], "a1": sha(A1)[:16], "tree": sha(TREE)[:16], "l212": l212, "gen": sha(GEN)[:16],
       "candn": os.path.basename(CAND), "candb": os.path.getsize(CAND), "cand": sha(CAND), "idx": sha(IDX)[:16], "band": band["verdict"], "f1n": os.path.basename(f1[0]),
       "f1": sha(f1[0])[:16], "b1": b1.strip().decode("utf-8"), "reused": json.dumps(pil.get("reused")), "pilv": pil.get("verdict"), "torre": sha(TORRE)[:16]}
b = text.encode("utf-8")
assert not os.path.exists(OUT), "ja existe: o adendo nao se regrava"
with open(OUT + ".tmp", "wb") as fh:
    fh.write(b)
assert os.path.getsize(OUT + ".tmp") == len(b)
os.replace(OUT + ".tmp", OUT)
print("gravado:", OUT, "| %d B | sha256 %s" % (len(b), hashlib.sha256(b).hexdigest()))
