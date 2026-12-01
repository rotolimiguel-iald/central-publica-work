# -*- coding: utf-8 -*-
"""O depósito «publicada» da v415 na fila da memória (claude-site-custodia, 26/11/2026): o espelho e o site no ar, conferidos; o que falta, dito.
Molde: work\\zenodo_v413_21nov\\depositar_fila_zenodo_v413.py. Só a gerência c1 promove; nada é escrito no MEMORY.md nem nos tópicos.
Sentinela própria (custodia:v415:espelho_e_site_publicados), para não se confundir com o depósito do C16 no fim do trecho da Central."""
import hashlib
import subprocess
import sys
from datetime import datetime
from pathlib import Path

MEM = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory")
DEP = MEM / "fila" / "depositos" / "claude-site"
CEN = Path(r"C:\IALD\Central de Patentes")
TB = Path(r"C:\IALD\Artigo\the_boundary")
RUN = CEN / "work" / "custodia_G1" / "runs" / "v415_20261126_111225"
agora = datetime.now().astimezone()
ts = agora.strftime("%Y%m%d_%H%M%S")


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def git(*a):
    return subprocess.run(["git", "-C", str(TB), *a], capture_output=True).stdout.decode("utf-8").strip()


head, origem = git("rev-parse", "--short=8", "HEAD"), git("rev-parse", "--short=8", "origin/main")
if head != origem or git("status", "--porcelain"):
    sys.exit("PARAR: o espelho não está limpo e igual ao origin/main (%s / %s)" % (head, origem))
cm = git("log", "--format=%h", "-1", "--grep=^custodia(v415)")
cf = git("log", "--format=%h", "-1", "--grep=^conferencia(v415)")
fontes = [RUN / "RELATORIO.json", RUN / "09_E10.json", RUN / "10_E11.json", RUN / "18_E18.json", RUN / "19_E19.json",
          CEN / "work" / "zenodo_v415_26nov" / "CONFERENCIA_REGISTRO_ZENODO_v415.json",
          CEN / "work" / "cunhagens_13out" / "OPERADOR_25nov_quando_a_v415_chegar_atualize_tudo_comecando_pelo_repositorio_e_custodia_verbatim.txt"]
cab = ("---\nquem: claude-site\ncasa: Central de Patentes\ntipo: project\nestatuto: REAL\nalvo_sugerido: handoff-v415-custodia.md\ndepositado_em: %s\n"
       "fontes:\n%s\n---\n" % (agora.isoformat(timespec="seconds"), "\n".join("  - %s  sha256:%s" % (p, sha(p)) for p in fontes)))
corpo = ("## 26/11/2026 — v415: o espelho e o site PUBLICADOS e conferidos; o trecho da Central em curso\n\n"
         "Na ordem do operador de 25/11 (verbatim acima): o espelho `the_boundary` com o commit da custódia `%s` e o da chave de conferência `%s`, "
         "HEAD = origin/main, nada pendente; a gerência c1 conferiu os blobs e o raw do GitHub (recibo dela `CONFERENCIA_DA_GERENCIA_BLOB_v415_20261126_111640.json`). "
         "O site: subida em ensaio e subida verificadas (E17, E18: «SUBIDA VERIFICADA»), leitor de IA R1 (E19). O pedido da release v415 ao dono do app foi pelo quadro (A1).\n\n"
         "**O que entrou além do handoff, conferido pela gerência:** os quatro degraus ao lado do gate nas páginas de leitura, lidos do selo; a errata do kh sem «None» "
         "(44676 -> 46850 constantes, 33340 -> 34800 teoremas); o depósito Zenodo da v415 (10.5281/zenodo.24559707; 14 do Nós iguais por md5, as 2 portas "
         "depositadas antes do commit guardadas na Central) citado no CITATION.cff e no LEDGER; a nota ao lado do parágrafo do status no ESTADO_ATUAL (texto da "
         "gerência); 1358 bandeiras novas (as quatro chaves de escrituração do kernel_formalization ficam como auxiliares); o llms.txt do site na definição 2a.\n\n"
         "**Falta, dito:** (1) o commit de ajustes: o ponteiro do banner, a frase do PORTA.md da raiz, a fatia 04, a nota do item 3, a ordem de leitura do ESTADO "
         "e a chave de conferência com a âncora do Zenodo (a de hoje diz «sem depósito ainda»: não derivar dela a edição v415 da Interface); (2) o trecho da "
         "Central: o C3 parou na guarda da cadeia de selo (11750 arquivos contra 3539 da anterior; lista exata em `work\\custodia_v415_26nov\\C3_CADEIA_FORA_DA_FAIXA_v415_candidato.json`), "
         "depois o C4 (a pedra genérica, com a SEMANTICA_CUSTODIA rev1 para a revisão da gerência e a declaração do resíduo pinada), o runner, os 16 dispositivos, "
         "o commit da Central e a Central pública. Validade, não creditação; o gate só se moveu pelo degrau da prova final, por decisão do operador.\n\n"
         "<!-- custodia:v415:espelho_e_site_publicados -->\n" % (cm, cf))
p = DEP / ("%s_publicada_v415_espelho_e_site.md" % ts)
if any("custodia:v415:espelho_e_site_publicados" in q.read_text(encoding="utf-8", errors="replace") for q in DEP.glob("*.md")):
    sys.exit("PARAR: já há depósito com esta sentinela")
b = (cab + "\n" + corpo).encode("utf-8")
tmp = p.with_suffix(".md.tmp")
tmp.write_bytes(b)
if tmp.stat().st_size != len(b):
    sys.exit("temporário truncado")
tmp.replace(p)
print("depositado", p.name, len(b), "B, sha16", sha(p)[:16], "| espelho", head, "| custódia", cm, "| chave", cf)
