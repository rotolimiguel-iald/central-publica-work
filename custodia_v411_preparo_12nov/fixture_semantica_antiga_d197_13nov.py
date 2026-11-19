# -*- coding: utf-8 -*-
"""Fixture do teste da D197 (13/11/2026, claude-site-custodia; condição da gerência c1, ressalva (b) do verificador das ferramentas): copia
SÓ o SEMANTICA_CUSTODIA.json de antes da regeneração (o do cofre movido para C:\\t) para work\\, para o teste não depender de C:\\t.
Nada mais sai de C:\\t. Ordem: (1) o sha256 conferido contra o que o verificador leu (cc756eec9e79fb9b) e contra o recibo da mudança do cofre;
(2) ANTES da cópia, a guarda de material privado (a da cadeia da v411: os 7 termos da casa + os marcadores privados, pela função da G1; só
contagens) e a guarda pública da Central (credencial, dado pessoal, Escritório); qualquer achado PARA sem copiar; (3) cópia de bytes ('xb'),
conferida. Uso: python -X utf8 <este>"""
import hashlib, json, subprocess, sys
from pathlib import Path

CEN = Path(r"C:\IALD\Central de Patentes")
SRC = Path(r"C:\t\custodia_v411_cofre_antes_d197\um_unificado_v411\SEMANTICA_CUSTODIA.json")
REC = Path(r"C:\t\custodia_v411_cofre_antes_d197\RECIBO_MOVER_COFRE_v411_D197.json")
DST = CEN / "work" / "custodia_v411_preparo_12nov" / "fixtures" / "SEMANTICA_CUSTODIA_v411_antes_d197.json"
GMP = CEN / "work" / "cadeia_de_selo" / "v411" / "guarda_material_privado_v411.py"
CP = CEN / "work" / "central_publica_22out"
ESPERADO16 = "cc756eec9e79fb9b"

b = SRC.read_bytes()
h = hashlib.sha256(b).hexdigest()
assert h.startswith(ESPERADO16), "o SEMANTICA de C:\\t não é o que o verificador leu (%s) - PARAR" % h[:16]
rec = json.loads(REC.read_text(encoding="utf-8"))
assert rec["arquivos"]["um_unificado_v411"]["SEMANTICA_CUSTODIA.json"]["sha256"] == h, "difere do recibo da mudança do cofre - PARAR"
print("1. sha256 %s… = o do verificador e o do recibo" % h[:16])
r = subprocess.run([sys.executable, "-B", "-X", "utf8", str(GMP), str(SRC)], capture_output=True, text=True, encoding="utf-8", errors="replace")
print("2a. guarda de material privado: rc %d | %s" % (r.returncode, (r.stdout.strip().splitlines() or ["?"])[0]))
assert r.returncode == 0, "a guarda de material privado acusou ou não carregou: NÃO copio - PARAR"
sys.path.insert(0, str(CP))
import guarda_publica as GP  # noqa: E402
t = b.decode("utf-8")
n_cred, pii = GP.avaliar_texto(t)
esc = GP.toca_escritorio(t)
print("2b. guarda pública: credenciais %d | carga com dado pessoal %d | toca o Escritório %s" % (n_cred, len(pii or {}), esc))
assert not n_cred and not pii and not esc, "a guarda pública acusou: NÃO copio - PARAR"
DST.parent.mkdir(parents=True, exist_ok=True)
with DST.open("xb") as f:
    f.write(b)
assert DST.read_bytes() == b and hashlib.sha256(DST.read_bytes()).hexdigest() == h
print("3. copiado: %s (%d B, sha16 %s)" % (DST, len(b), h[:16]))
