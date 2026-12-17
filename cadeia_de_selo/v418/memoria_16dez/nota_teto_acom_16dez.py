# -*- coding: utf-8 -*-
"""nota_teto_acom_16dez.py -- (gerencia c1) a dated note, beside, in the topic torre-iald-jev-memoria-31out.md: the ceiling of the adaptive
projection of the ACOM (set by the manager on 31/10) was removed on 16/12 by order of the operator, by bytes. Backup of BYTES in the same folder;
append only; writing by temporary, checked, then replaced; the marker avoids a second copy. The operator's words are quoted only as an exact
substring of his file. usage: python -I -B -X utf8 nota_teto_acom_16dez.py [--seco]"""
import hashlib
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
MEM = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory")
TOP = MEM / "torre-iald-jev-memoria-31out.md"
FALA = Path(r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_16dez_otimo_prossiga_com_tudo_atualizar_toda_a_memoria_e_o_readme_o_limite_do_acom_nao_tem_necessidade_verbatim.txt")
SM = Path(r"C:\IALD\MEMORIA_IALD\session_memory.py")
BAK_SM = Path(r"C:\IALD\MEMORIA_IALD\session_memory.py.bak_20261216_164534")
MARCA = "<!-- c1:acom_projecao_sem_teto_16dez -->"
fb = FALA.read_bytes()
TRECHO = "Limite do ACOM não tem necesssidade, nao sei pq ficou com limite"
assert TRECHO in fb.decode("utf-8"), "the quoted part is not an exact substring of the operator's file"
s = SM.read_bytes().decode("utf-8")
assert "AUTO_PROJECT_CAP = 1_000_000" not in s and "MAX_JSON_BYTES" in s, "session_memory.py does not carry the removal of the ceiling"
assert BAK_SM.is_file() and "AUTO_PROJECT_CAP = 1_000_000" in BAK_SM.read_bytes().decode("utf-8"), "the backup of session_memory.py is not the state with the ceiling"
NOTA = """

## 16/12/2026 — o teto da projeção adaptativa da ACOM saiu (ordem do operador; nota da gerência c1)
%s

[INPUT, por bytes] A fala do operador de 16/12/2026 (`work\\cunhagens_13out\\%s`, %d B, sha16 `%s`) traz, entre outras ordens: «%s».

[REAL] O teto era da gerência: em 31/10, ao tornar a projeção adaptativa (o `project` sem `max_chars` cresce até caber o estado obrigatório), a gerência travou esse crescimento em 1.000.000 de caracteres (`AUTO_PROJECT_CAP`). A referência antiga da gerência (`work\\cinco_sigma_fora_da_cosmologia_27out\\SESSION_REFERENCE_c1_27e28out.json`) passou do teto por 941 caracteres e a projeção dela recusava. Em 16/12 o teto saiu de `C:\\IALD\\MEMORIA_IALD\\session_memory.py` (sha16 agora `%s`; o estado anterior, com o teto, em `%s`): o único limite que fica é o do armazém, `MAX_JSON_BYTES` = 32 MiB por documento; um `max_chars` explícito segue recusando com erro visível. Medido pela gerência no mesmo dia: a referência antiga projeta inteira (1.001.850 caracteres); a da missão v418, 5.581; `max_chars` 256 recusa. As notas ao lado estão no README, no SESSION_BRIDGE e no SESSION_MEMORY da memória comum (marcador `projecao_sem_teto_16dez`).

**How to apply:** projetar sem teto não é ler tudo: uma projeção de um milhão de caracteres é maior do que um modelo lê de uma vez, e cada sessão projeta a referência da sua própria missão. A PODA (índice e recuperação pelo `get`) para a referência antiga só entra se o operador quiser.
""" % (MARCA, FALA.name, len(fb), hashlib.sha256(fb).hexdigest()[:16], TRECHO, hashlib.sha256(SM.read_bytes()).hexdigest()[:16], BAK_SM.name)
r0 = TOP.read_bytes()
assert MARCA.encode("utf-8") not in r0, "the note is already there"
nl = "\r\n" if r0.count(b"\r\n") > r0.count(b"\n") // 2 else "\n"
novo = r0.rstrip(b"\r\n") + NOTA.replace("\n", nl).encode("utf-8")
print("topico: %d -> %d B" % (len(r0), len(novo)))
if "--seco" in sys.argv:
    print(NOTA)
    raise SystemExit(0)
stamp = time.strftime("%Y%m%d_%H%M%S")
bak = TOP.with_name(TOP.name + ".bak_" + stamp + "_c1")
bak.write_bytes(r0)
assert bak.read_bytes() == r0
tmp = TOP.with_name(TOP.name + ".tmp_c1")
tmp.write_bytes(novo)
assert tmp.read_bytes() == novo
tmp.replace(TOP)
assert TOP.read_bytes() == novo and len(novo) > len(r0)
print("gravado; backup", bak.name)
