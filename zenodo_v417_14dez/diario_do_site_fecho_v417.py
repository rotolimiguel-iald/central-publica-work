# -*- coding: utf-8 -*-
r"""A entrada AO LADO no DIARIO_DO_SITE.md sobre o que aconteceu no site depois da custódia v417 PUBLICADA (claude-site-custodia, 14/12/2026):
a subida que reverteu e o conserto do subir_site.py, a errata das partes da LEITURA e o depósito Zenodo. Só acréscimo, no fim. Os commits, as
pastas de subida e os números são lidos do git e dos recibos aqui. Backup de BYTES antes; temporário, tamanho, os.replace; confere que cresceu.
Sem --aplicar, só mostra."""
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
APLICAR = "--aplicar" in sys.argv
CEN = Path(r"C:\IALD\Central de Patentes")
TB = Path(r"C:\IALD\Artigo\the_boundary")
BANC = Path(r"C:\IALD\Site\tgl\v3.0_bancada")
W = CEN / "work" / "zenodo_v417_14dez"
RUNS = CEN / "work" / "custodia_G1" / "runs"
D = BANC / "DIARIO_DO_SITE.md"
MARCA = "<!-- custodia:v417:errata_zenodo_diario -->"


def git(repo, *a):
    r = subprocess.run(["git", "--no-optional-locks", "-C", str(repo), *a], capture_output=True)
    assert r.returncode == 0, (a, r.stderr[-300:])
    return r.stdout.decode("utf-8", "replace").strip()


log = git(TB, "log", "-12", "--format=%h %s", "--abbrev=8").splitlines()
ZEN = [l.split()[0] for l in log if l.split(" ", 1)[1].startswith("zenodo(v417):")]
CONFS = [l.split()[0] for l in log if l.split(" ", 1)[1].startswith("conferencia(v417):")]
ERR = [l.split()[0] for l in log if l.split(" ", 1)[1].startswith("errata(v417):")]
assert len(ZEN) == 1 and len(CONFS) == 2 and len(ERR) == 1
ZEN, CONF_DOI, ERR = ZEN[0], CONFS[0], ERR[0]
reg = json.loads((W / "REGISTRO_APLICADO_v417.json").read_text(encoding="utf-8"))
med = json.loads((W / "MEDIDA_NO_AR_ZENODO_v417.json").read_text(encoding="utf-8"))
assert not med["diferem_do_local_ou_sem_200"]
n_esp = sum(1 for m in med["medidas"] if m["onde"] == "espelho")
n_site = sum(1 for m in med["medidas"] if m["onde"] == "site")
subidas = sorted(p.name for p in (BANC / "subidas").iterdir() if re.fullmatch(r"20261214_\d{6}", p.name))
assert len(subidas) == 5, subidas          # a revertida, a da custódia, a do /central/ (C18), a da errata e a do depósito
REVERTIDA, _CUST, _C18, SUB_ERR, SUB_ZEN = subidas
for run, sub in (("v417_20261214_083459", SUB_ERR), ("v417_20261214_105602", SUB_ZEN)):
    e = json.loads((RUNS / run / "18_E18.json").read_text(encoding="utf-8"))["saida"]
    assert e["veredito"] == "SUBIDA VERIFICADA" and e["nao_reenviados_iguais_no_docroot"] == 0, (run, e)
rel_rev = (BANC / "subidas" / REVERTIDA)
assert rel_rev.is_dir()
baks = {n: sorted(p.name for p in (BANC / "tools").glob(n + ".bak_20261214_*")) for n in ("subir_site.py", "subir_em_lotes.py", "gerar_llms_site.py", "gerar_read_brief.py")}
assert all(baks.values()), baks
assert any("iguais_no_docroot" in b for b in baks["subir_site.py"]) and sum("errata_partes_80000" in b for b in baks["gerar_llms_site.py"] + baks["gerar_read_brief.py"]) == 2
agora = time.strftime("%d/%m/%Y %H:%M")
entrada = """
## %(agora)s — ao lado da custódia v417: a subida que reverteu, a errata das partes da LEITURA e o depósito Zenodo (sessão site da Central)

Três fatos do site depois da custódia PUBLICADA, todos pela G1 e com subida verificada.

1. **A subida que reverteu e o conserto.** A primeira subida do site (`%(rev)s`) falhou e REVERTEU sozinha: depois de duas leituras inteiras do site em seguida, o hospedeiro derrubou oito GETs de vídeos que não tinham mudado, 280 MB entraram na fila e o SFTP caiu. O `tools\\subir_site.py` passou a insistir só em falha de transporte (ERR, 429, 5xx), com orçamento de espera, e a conferir pelo docroot (bytes e sha256) o arquivo com HEAD 200, tamanho igual e GET derrubado, sem reenviá-lo; se nada sobra a enviar, diz NADA ENVIADO e sai com rc 1. Backup: %(bk_subir)s. Teste em seco (T1 a T11): `Central de Patentes\\work\\readme_ia_13dez\\v417\\teste_subir_site_iguais_no_docroot.py`. Nas subidas seguintes nenhum arquivo ficou sem reenviar (0 nos recibos do E18).
2. **Errata, em nome próprio da custódia.** Os guias do site (`llms.txt`, `read-brief.md`) diziam que as partes da LEITURA do espelho têm até 80.000 bytes; o limite é do CONTEÚDO de cada parte, que traz ainda um cabeçalho curto (medido antes da errata: 151 de 293 partes passavam de 80.000 B; a maior, 81.215 B). Geradores corrigidos (`gerar_llms_site.py`, `gerar_read_brief.py`; backups %(bk_ger)s); espelho `%(err)s`; subida `%(sub_err)s`, VERIFICADA.
3. **O depósito Zenodo da v417** (`%(doi)s`, ato do operador). O index, o `index.md`, o `llms.txt`, o `llms-full.txt`, o `read-brief` e o cartão de estado passaram a citar o DOI novo: o `aplicar_selo.py` carimba os links do index; o `atualizar_dados_selo_site.py` não roda de novo com o site já na versão corrente (pede o backup da própria versão) e ficou fora do rito. Espelho `%(zen)s` (o registro) e `%(conf)s` (o manifesto de conferência com o DOI); subida `%(sub_zen)s`, VERIFICADA; leitor de IA ok. Medido no ar: as %(n_site)d páginas do site e as %(n_esp)d do espelho iguais às locais por sha256, todas com o DOI novo.

Dois reparos só de texto nas ferramentas da subida, sem mudar o comportamento: o comentário do orçamento de espera no `subir_site.py` e a frase da parada com NADA ENVIADO no `subir_em_lotes.py` (backups %(bk_texto)s). A Interface do Um (`/um/`) não foi tocada: apontá-la para o manifesto de conferência da v417 é do executor. Um depósito é arquivo, não creditação; o depósito não move o gate.
%(marca)s
""" % {"agora": agora, "rev": REVERTIDA, "bk_subir": ", ".join("`%s`" % b for b in baks["subir_site.py"] if "iguais_no_docroot" in b),
       "bk_texto": ", ".join("`%s`" % b for b in baks["subir_site.py"] + baks["subir_em_lotes.py"] if "_104313_" in b),
       "bk_ger": ", ".join("`%s`" % b for b in baks["gerar_llms_site.py"] + baks["gerar_read_brief.py"] if "errata_partes_80000" in b), "err": ERR, "sub_err": SUB_ERR, "doi": reg["doi"],
       "zen": ZEN, "conf": CONF_DOI, "sub_zen": SUB_ZEN, "n_site": n_site, "n_esp": n_esp, "marca": MARCA}
raw = D.read_bytes()
assert b"\r" not in raw and raw.endswith(b"\n")
assert MARCA.encode("utf-8") not in raw, "a entrada já está no diário"
nb = raw + entrada.encode("utf-8")
print(entrada)
print("DIARIO_DO_SITE.md: %d -> %d bytes" % (len(raw), len(nb)))
if not APLICAR:
    print("MODO SECO (use --aplicar)")
    sys.exit(0)
bak = D.with_name(D.name + ".bak_%s_ao_lado_custodia_v417" % time.strftime("%Y%m%d_%H%M%S"))
bak.write_bytes(raw)
assert bak.read_bytes() == raw
tmp = D.with_name(D.name + ".tmp")
tmp.write_bytes(nb)
assert tmp.stat().st_size == len(nb) > len(raw)
os.replace(tmp, D)
assert D.read_bytes() == nb
print("gravado | backup", bak.name, "| sha16", hashlib.sha256(nb).hexdigest()[:16])
