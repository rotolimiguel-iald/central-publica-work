# -*- coding: utf-8 -*-
"""Os dois depósitos na fila da memória sobre o depósito Zenodo da v413 (claude-site-custodia, 21/11/2026), no molde dos da v411
(fila\\depositos\\claude-site\\20261113_102827_zenodo_v411_registrado.md e ..._indice.md). Só a gerência c1 promove.
A linha ANTIGA do índice é lida do MEMORY.md por script; nada é escrito no MEMORY.md nem nos tópicos."""
import hashlib
import sys
from datetime import datetime
from pathlib import Path

MEM = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory")
DEP = MEM / "fila" / "depositos" / "claude-site"
W = Path(r"C:\IALD\Central de Patentes\work\zenodo_v413_21nov")
RUN = Path(r"C:\IALD\Central de Patentes\work\custodia_G1\runs\v413_20261121_084314\RELATORIO.json")
agora = datetime.now().astimezone()
ts = agora.strftime("%Y%m%d_%H%M%S")


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def fonte(p):
    return "  - %s  sha256:%s" % (p, sha(p))


def gravar(nome, txt):
    p = DEP / nome
    if p.exists():
        sys.exit("já existe: %s" % p)
    b = txt.encode("utf-8")
    tmp = p.with_suffix(".md.tmp")
    tmp.write_bytes(b)
    if tmp.stat().st_size != len(b):
        sys.exit("temporário truncado")
    tmp.replace(p)
    print("depositado", p.name, len(b), "B, sha16", sha(p)[:16])


linhas = [ln for ln in (MEM / "MEMORY.md").read_text(encoding="utf-8").splitlines() if ln.startswith("- [HANDOFF v413")]
if len(linhas) != 1:
    sys.exit("a linha do HANDOFF v413 não é única no MEMORY.md (%d)" % len(linhas))
antiga = linhas[0]
marca = " · `c2e67bf2657a063e`"
if not antiga.endswith(marca):
    sys.exit("a linha do HANDOFF v413 não termina no pino, como se esperava")
nova = antiga[: -len(marca)] + " · Zenodo `10.5281/zenodo.24417552` (`33d68ee8`)" + marca
tam_mem = (MEM / "MEMORY.md").stat().st_size
delta = len(nova.encode("utf-8")) - len(antiga.encode("utf-8"))

fontes = [W / "CONFERENCIA_REGISTRO_ZENODO_v413.json", W / "registrar_zenodo_v413.py", W / "commit_espelho_zenodo_v413.txt",
          W / "OPERADOR_21nov_publicado_no_zenodo_atualize_tudo_v413_verbatim.txt", RUN]
cab = "---\nquem: claude-site\ncasa: Central de Patentes\ntipo: project\nestatuto: REAL\nalvo_sugerido: %s\ndepositado_em: %s\nfontes:\n%s\n---\n"
corpo = """## 21/11/2026 — Zenodo: o depósito citável passa a ser a v413 (10.5281/zenodo.24417552)

O operador depositou a v413 e avisou o DOI, pedindo «atualize tudo» (fala por bytes em `work\\zenodo_v413_21nov\\`, sha16 `5aa15855213ab831`). Registrado no espelho no commit `33d68ee8` = origin/main, pelo molde da v412 (`06dde403`); site subido e verificado.

**Fatos [REAL, lidos por script da API pública do Zenodo e recalculados]:**
- Registro «Um: Absoluto», versão «413», publicado em 2026-11-21, acesso aberto, Dataset; DOI de conceito `10.5281/zenodo.20999494` (o mesmo).
- Os **15 arquivos** conferem por md5: 13 com o Nós (`um.py` sha256 `c2e67bf2657a063e…`, 50.743.778 B, o selo, o core, os artigos PT/EN, a forma canônica, o manifesto, o pilar quântico, o diário da linhagem, o desenho e a árvore da prova) e 2 portas da pasta «Um (absoluto) — Grande Atrator», as duas no commit `ca295d55` (o da custódia da v413).
- `CITATION.cff` cita a v413; a v412 (`10.5281/zenodo.24367035`) vira a versão anterior e a v411 passa a «anterior mais antiga»; o resumo traz a escada 18498/18498 e as 44676 declarações, lidas do README e do PRIMORDIAL. ESTADO_ATUAL, README, portas, `read-brief`, `llms` e `secoes/` regerados por script (E05 + E08 + E15 + E09; E13 e E14 de fora, o selo não mudou); LEDGER com a entrada datada, só acréscimo. 277 arquivos no commit (273 na v412: a v413 tem mais portas).
- Site: E16 a E19 pela G1 (run `v413_20261121_084314`): subida verificada e leitor de IA R1. Medido no ar depois: o DOI novo 10 vezes no README raw (0 do da v412), 3 no `CITATION.cff` (1 do da v412, a «versão anterior»), 2 no `index.md`, 4 no `llms-full.txt`, 1 no `llms.txt` e 1 no `estado.txt`, sem o DOI antigo.
- A C19 segue parando só nos quatro itens da release v413 do app (memória científica da fila, ACTIVE.json, Torre e o contrato jev_control_v413.json); o vigia do app foi rearmado para retomar C19, C20, C21 e C17C quando o app chegar à v413.

**Lições [REAL]:**
1. O molde da v412 serviu sem mudança de lógica: o adaptador (`adaptar_scripts_v413.py`) só troca constantes, e cada troca tem de casar uma vez.
2. As pastas `work\\zenodo_vNNN_*` e `work\\custodia_G1\\decisoes\\` não estão no git da Central (precedente da v412): a custódia do registro é o disco e o cofre, não o commit.

**How to apply:** o depósito de uma versão futura repete este caminho (`work\\zenodo_v413_21nov\\`: `conferir_registro_zenodo_v413.py`; `registrar_zenodo_v413.py`, modo seco antes de `--aplicar`; `regerar_superficies_v413.py`; `publicar_zenodo_v413.py`; depois `custodiar.py executar --publicar` para E16 a E19).
<!-- zenodo:v413:registrado -->
"""
gravar("%s_zenodo_v413_registrado.md" % ts, cab % ("handoff-v413-custodia.md", agora.isoformat(timespec="seconds"), "\n".join(fonte(p) for p in fontes)) + "\n" + corpo)
corpo2 = ("Troca proposta da linha do índice do HANDOFF v413 depois do registro do depósito Zenodo. Ato da gerência: substituir a linha ANTIGA pela NOVA "
          "e levar a antiga, VERBATIM, ao MEMORY_2.md (regra dos dois arquivos). A linha nova tem %d bytes a mais que a antiga; o MEMORY.md tem hoje "
          "%d B (perto do teto de 24 KB: a decisão de compactar é da gerência).\n\nANTIGA:\n%s\n\nNOVA:\n%s\n<!-- zenodo:v413:indice -->\n" % (delta, tam_mem, antiga, nova))
gravar("%s_zenodo_v413_indice.md" % ts, cab % ("MEMORY.md", agora.isoformat(timespec="seconds"), fonte(W / "commit_espelho_zenodo_v413.txt")) + "\n" + corpo2)
