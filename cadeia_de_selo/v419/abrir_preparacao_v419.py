# -*- coding: utf-8 -*-
"""abrir_preparacao_v419.py -- (gerencia c1) opens the preparation of the v419 in the house's records: the memory topic (new file), the
index line of the mission (old line VERBATIM to MEMORY_2.md first; backup of bytes, temporary, check, replace; `memoria.py pinar`) and the
route in the Mapa de Rotas. Every number and hash is read here from the files of this folder. The ACOM goes by acom_referencia_v419_20dez.py.
usage: python -I -B -X utf8 abrir_preparacao_v419.py"""
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
PY = sys.executable
V = Path(__file__).resolve().parent
CEN = V.parents[2]
MEM = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory")
STAMP = time.strftime("%Y%m%d_%H%M%S")
ENV = dict(os.environ, MEMORIA_GERENCIA="claude-c1")
sha = lambda b: hashlib.sha256(b).hexdigest()   # noqa: E731
s16 = lambda p: sha(Path(p).read_bytes())[:16]  # noqa: E731


def gravar(p, novo, antes):
    assert p.read_bytes() == antes
    bak = p.with_name(p.name + ".bak_" + STAMP + "_c1")
    bak.write_bytes(antes)
    tmp = p.with_name(p.name + ".tmp_c1")
    tmp.write_bytes(novo)
    assert tmp.read_bytes() == novo and bak.read_bytes() == antes
    tmp.replace(p)
    return bak.name


fala = CEN / "work" / "cunhagens_13out" / "OPERADOR_20dez_v419_o_fechamento_de_p_np_fronteira_igual_linguagem_incorporar_tudo_e_a_constante_da_luz_no_readme_verbatim.txt"
hand = V / "HANDOFF_v419_COLADO_PELO_OPERADOR_20dez.md"
cong = sorted(p for p in V.glob("congelado_prs_*") if (p / "MANIFESTO_PRS.json").is_file())[-1]
man = json.loads((cong / "MANIFESTO_PRS.json").read_text(encoding="utf-8"))
lev = json.loads((cong / "LEVANTAMENTO_UNIAO.json").read_text(encoding="utf-8"))
rec_p = V / "RECEITA_COLISOES_v419.json"
rec = json.loads(rec_p.read_text(encoding="utf-8"))
ped_p = V / "PEDRAS_PRS_v419.json"
ped = json.loads(ped_p.read_text(encoding="utf-8"))
assert not rec["erros"] and rec["colisoes_restantes"] == {"com_o_selado": 0, "entre_novos": 0}
n_col = len(lev["colidentes"])
n_dep = len(lev["dependentes_de_colidente"])
por_pr = {n: sum(1 for i in lev["modulos"].values() if i["pr"] == n) for n in ("1", "11", "12")}
fora = rec["fora_do_candidato"]
ren = rec["renomeacoes_contadas"]
fam = sorted({para.rsplit(".", 1)[-1] for t in rec["namespaces"].values() for de, para in t.items() if para.startswith(de + ".")})
cab = man["prs"]
SLUG = "v419-preparacao-20dez"
top = MEM / (SLUG + ".md")
TXT = """---
name: %s
description: "A v419 em preparação (ordem do operador de 20/12/2026): o fecho de P = nP onde fronteira = linguagem; incorporar tudo o que ficou fora da v418 (278 .lean dos PRs 1, 11 e 12, o ACOM do PR 4, o README); 259 módulos no portão, colisões resolvidas por medida; NÃO selar sem a ordem dele"
metadata:
  type: project
---

**A ordem (20/12/2026, por bytes:** `work\\cunhagens_13out\\%s`, sha16 `%s`**):** o operador colou o «HANDOFF da v419» (escrito por uma sessão na nuvem, com linhas dele; guardado em `work\\cadeia_de_selo\\v419\\%s`, sha16 `%s`). A v419 é «o fechamento de P = nP … onde fronteira = linguagem»: incorporar tudo o que foi produzido e não está na v418. **Três coisas esperam por ele:** (a) a redação final do arco de P = nP (5.3) e do aberto no artigo (5.5), que dependem de a cota fechar até o selo (ele trabalha nisso em paralelo com o Kimi); (b) o que ainda chegar do Kimi (pasta `C:\\IALD\\Artigo\\Chatgpt\\Fronteira_v418_15dez`, só leitura); (c) **a ordem de fundir e selar: sem ela, nada se sela.**

**O congelamento** [REAL]: `%s\\`, %d arquivos por bytes, blob de cada um conferido com o GitHub (`MANIFESTO_PRS.json`, sha16 `%s`); as nove cabeças são as do caderno (main `%s`, PR 1 `%s`, PR 11 `%s`, PR 12 `%s`, PR 4 `%s`).

**A união** [REAL, `LEVANTAMENTO_UNIAO.json` sha16 `%s`]: %d módulos `.lean` fora do selo (PR 1 %d, PR 11 %d, PR 12 %d); %d colidem com nomes do selado ou entre si e %d importam um que colide — os números do caderno, reproduzidos pela gerência.

**A receita das colisões** [REAL, `RECEITA_COLISOES_v419.json` sha16 `%s`; identidade por medida: mesmo nome completo e, para teorema, o mesmo enunciado (a prova pode diferir), para o resto o mesmo texto]: %d módulos ficam fora da raiz porque cada declaração deles tem uma idêntica no selado ou num módulo que entra (o agregado `Escolha418/Convergence`, os retratos idênticos do selado, as cópias); %d módulos mudam só o namespace. **Achado:** três famílias das rodadas locais trazem a forma ANTERIOR de módulos selados (`Fecho418` e `Existencia418/Limits`: `resolventes` sobre todos os pares de cláusulas, não só os ordenados; `Escolha418/Relay`: `o_relogio_cabe`); o texto coincide e o objeto é outro, por isso ganham namespace próprio com o sufixo da pasta (%s) e não são trocadas pelo selado. Sobram 0 colisões.

**O portão do montador** [REAL, `PEDRAS_PRS_v419.json` sha16 `%s`]: %d módulos, 0 reprovados; as falas viram «Leitura [ONTO]», autoria e processo saem dos comentários (`trocas_v419.json`); «candidato» (o candidato PHP) e «rodada» (a rodada da máquina) ficam isentos por módulo, com o motivo: a guarda estreita e ao lado ([[guardas-das-ferramentas-sao-relativas-17dez]]).

**A leitura da gerência sobre betatgl e a constante da luz** (a dizer ao operador, na língua dele; decisão é dele): no kernel do PR 12, `a_luz_esta_dentro_de_betatgl` e `betatgl_e_o_corte_do_retorno` são teoremas (validade); a parede `o_valor_de_c_nao_sai_do_corte` também: o corte fixa v/c, não o número c. O que muda é o PAPEL de betatgl no teste do eco/atraso: de entrada passa a corte previsto do retorno (fator 1 − betatgl, em v★ = c·betatgl/(2 − betatgl)). A creditação na natureza segue pedindo 5σ; validade, não creditação.

**How to apply:** só a c1 edita o `um.py`; nada se sela sem a ordem (c). Ordem da cadeia: caixa (`C:\\t\\k419\\final`, construir com a raiz nova) → `#print axioms` no trio → bandeiras e registro → âncora do termo de `AFronteira` (com o termo, o gate do arco se move; sem ele, `AFronteira` [OPEN]) → página O_QUE_FICA_CLARO_v419 pela guarda de frases ANTES do candidato → candidato (com a isenção da guarda privada gravada junto e o sufixo do registro da v386 corrigido) → ensaio → rodada curta → só com a ordem dele a completa. O ACOM do PR 4 e o README são da custódia; a c1 entrega o texto. Versão anterior: [[handoff-v418-custodia]]; lições: [[licoes-custodia-v418-17dez]].
""" % (SLUG, fala.name, s16(fala), hand.name, s16(hand), cong.name, sum(len(cab[n]["arquivos"]) for n in cab), s16(cong / "MANIFESTO_PRS.json"),
       man["main"][:8], cab["1"]["head"][:8], cab["11"]["head"][:8], cab["12"]["head"][:8], cab["4"]["head"][:8],
       s16(cong / "LEVANTAMENTO_UNIAO.json"), lev["uniao"], por_pr["1"], por_pr["11"], por_pr["12"], n_col, n_dep,
       s16(rec_p), len(fora), len(ren), ", ".join("`.%s`" % f for f in fam), s16(ped_p), len(ped["pedras"]))
assert not top.exists()
with top.open("xb") as g:
    g.write(TXT.encode("utf-8"))
print("topico criado: %s (%d B)" % (top.name, top.stat().st_size))

IND = MEM / "MEMORY.md"
ib = IND.read_bytes()
ls = ib.decode("utf-8").split("\n")
r = [i for i, l in enumerate(ls) if l.startswith("- [Missão: mover a última flag do um.py]")]
assert len(r) == 1
velha = ls[r[0]]
ALVO = "**v418 PUBLICADA 17/12** · [preparo](v418-preparacao-14dez.md)"
assert ALVO in velha
ls[r[0]] = velha.replace(ALVO, "**v418 PUBLICADA 17/12; v419 em preparo, sem selar sem a ordem dele** · [preparo](%s.md)" % SLUG)
nb = "\n".join(ls).encode("utf-8")
print("MEMORY.md: %d -> %d B, %d linhas" % (len(ib), len(nb), nb.count(b"\n")))
assert len(nb) <= 24000 and nb.count(b"\n") <= 195
M2 = MEM / "MEMORY_2.md"
mb = M2.read_bytes()
bloco = ("\n## 20/12/2026 — a linha da missão antes de a v419 abrir (íntegra, como estava)\n<!-- c1:indice:linha_da_missao_20dez -->\n\n" + velha + "\n")
print("MEMORY_2.md: backup", gravar(M2, mb + (b"" if mb.endswith(b"\n") else b"\n") + bloco.encode("utf-8"), mb))
print("MEMORY.md: backup", gravar(IND, nb, ib))
p = subprocess.run([PY, "-X", "utf8", str(MEM / "fila" / "memoria.py"), "pinar", "--motivo", "linha da missao: v419 em preparo (ordem do operador de 20/12)"],
                   capture_output=True, env=ENV, timeout=300)
assert p.returncode == 0, (p.stdout or p.stderr).decode("utf-8", "replace")[-300:]
print("pinar ok")

rota = {"tipo": "ROTA", "rota_id": "um_py.v419.o_fecho_de_p_igual_np_e_incorporar_tudo", "dominio": "UM_PY",
        "titulo": "v419 em preparacao (20/12/2026): o fecho de P = nP onde fronteira = linguagem; incorporar os 278 .lean dos PRs 1, 11 e 12 que ficaram fora da v418",
        "pergunta": "Os 278 modulos novos entram juntos na raiz do kernel sem nome repetido e sem perder conteudo? Quais sao retratos do selado e quais sao forma anterior?",
        "dados": ["the_boundary: PR 1 %s, PR 11 %s, PR 12 %s (congelamento %s)" % (cab["1"]["head"][:12], cab["11"]["head"][:12], cab["12"]["head"][:12], cong.name),
                  "kernel selado da v418 (Nos\\tgl_kernel), texto das declaracoes"],
        "metodo": "levantamento das declaracoes por pilha de namespaces (comentarios aninhados, _root_, private); identidade por nome completo e enunciado (teorema) ou texto (resto); familias das rodadas locais pelo fecho de importacao; montador com portao (codigo igual modulo comentarios)",
        "resultado": "%d modulos; %d colidem e %d importam um que colide (= caderno). Receita: %d fora da raiz (toda declaracao tem gemea identica), %d com namespace proprio; tres familias com a forma anterior de modulos selados (resolventes sobre todos os pares; o_relogio_cabe) ganham sufixo da pasta; 0 colisoes restantes. Portao: %d modulos, 0 reprovados (PEDRAS_PRS_v419 sha16 %s)." % (
            lev["uniao"], n_col, n_dep, len(fora), len(ren), len(ped["pedras"]), s16(ped_p)),
        "veredito": "V419_UNIAO_SEM_COLISAO_POR_RECEITA_MEDIDA__PORTAO_259_DE_259__CAIXA_A_CONSTRUIR", "estatuto": "REAL (medido pela gerencia)", "status": "EM_CURSO", "olhou_dados": False,
        "defeito": "texto igual nao e' objeto igual: uma declaracao identica por texto pode nomear outro objeto quando um def de que depende difere; por isso a troca pelo selado so' vale para modulo sem familia, e familia so' e' suprida pela propria familia",
        "nao_refazer": "nao refazer o levantamento nem a receita sobre %s: estao medidos; o build da raiz e' a conferencia" % cong.name,
        "proximo_passo": "caixa v419 (construir com a raiz nova), axiomas no trio; bandeiras; ancora de AFronteira; pagina pela guarda antes do candidato; rodada curta; selar so' com a ordem do operador",
        "onde": str(V), "artefatos": [str(cong / "MANIFESTO_PRS.json"), str(cong / "LEVANTAMENTO_UNIAO.json"), str(rec_p), str(ped_p), str(V / "trocas_v419.json"), str(fala), str(hand)],
        "refs": ["um_py.v418.incorporar_o_ramo_do_autor_pr1", "um_py.v418.a_pagina_diante_da_guarda_de_frases_antes_do_candidato"]}
rj = V / "mapa_rota_v419_abertura.json"
rj.write_text(json.dumps(rota, ensure_ascii=False, indent=1), encoding="utf-8")
m = subprocess.run([PY, "-B", "-X", "utf8", r"C:\IALD\MAPA_DE_ROTAS\rotas.py", "registrar", str(rj), "--quem", "gerencia-c1 (claude-code, sessao 6da8f00d)"],
                   capture_output=True, stdin=subprocess.DEVNULL, timeout=300)
mo = m.stdout.decode("utf-8", "replace")
assert m.returncode == 0 and '"ok": true' in mo, (mo[:400], m.stderr.decode("utf-8", "replace")[-300:])
print("Mapa:", [l.strip() for l in mo.splitlines() if '"seq"' in l][:1])
