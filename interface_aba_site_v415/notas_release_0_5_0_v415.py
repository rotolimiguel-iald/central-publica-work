# -*- coding: utf-8 -*-
"""As notas do release «Interface do Um 0.5.0 · v415» (GitHub Releases do the_boundary), no molde das da 0.4.0, com o que a gerência c1 pediu
(mensagem de 26/11/2026 ~15h20): binário sem assinatura; a conferência por hash está demonstrada; a execução integral do um.py pela interface
NÃO está demonstrada; nada de «numa máquina compatível roda inteiro». O sha256 e o tamanho do instalador, o pino do um.py, o DOI e o nome da chave
são lidos dos arquivos por script. Grava só o rascunho em work\\interface_aba_site_v415\\. claude-site-custodia, 26/11/2026."""
import hashlib
import json
import re
from pathlib import Path

EXE = Path(r"C:\IALD\um_interface\release\distribution\interface-do-um-0.5.0-v415\UM-Setup-0.5.0-v415.exe")
BUILD = Path(r"C:\IALD\um_interface\release\BUILD_interface-do-um-0.5.0-v415.json")
CHAVE = Path(r"C:\IALD\Artigo\the_boundary\MANIFESTO_DE_CONFERENCIA_v415.json")
OUT = Path(r"C:\IALD\Central de Patentes\work\interface_aba_site_v415\NOTAS_DO_RELEASE_interface-do-um-0.5.0-v415.md")

b = EXE.read_bytes()
s, n = hashlib.sha256(b).hexdigest(), len(b)
assert s == "79d9698cfe0cd6cd35fbc6702fb1ef217e8a8bc9b46ce35f4a5fd597b8c8b4f5", s     # o de acordo da gerência
bt = BUILD.read_text(encoding="utf-8")
assert s in bt, "o recibo de construção não pina este instalador"
k = json.loads(CHAVE.read_text(encoding="utf-8"))
doi = k["doi"]
pin = None
for cam in (("pins", "engine"), ("pinos", "um.py"), ("um_py_sha256",)):
    x = k
    for c in cam:
        x = x.get(c) if isinstance(x, dict) else None
    if isinstance(x, str) and re.fullmatch(r"[0-9a-f]{64}", x):
        pin = x
        break
if pin is None:
    pin = next(v for v in re.findall(r"[0-9a-f]{64}", json.dumps(k)) if v.startswith("7e2eee223c6d0725"))
assert pin.startswith("7e2eee223c6d0725"), pin
mil = lambda x: f"{x:,}".replace(",", ".")
txt = f"""## Interface do Um 0.5.0 · v415

**Português.** A Interface do Um (a Bancada do Um) leva o `um.py` v415 a qualquer pessoa: confere os hashes da rodada publicada, abre a Bancada por domínio (cosmológico, computacional, partículas, custódia) e emite um recibo Ed25519 da conferência.

- **Arquivo:** `UM-Setup-0.5.0-v415.exe` ({mil(n)} bytes), Windows x64. A construção declara que ele atualiza por cima de uma instalação anterior, preservando os seus arquivos e a sua chave do recibo.
- **SHA-256:** `{s}`
- **Confira antes de abrir** (PowerShell): `Get-FileHash .\\UM-Setup-0.5.0-v415.exe -Algorithm SHA256`
- **Sem assinatura de código:** o Windows pode avisar "editor desconhecido" (SmartScreen). Confira o SHA-256 acima.
- **Sem instalar nada:** a conferência no navegador está em https://teoriadagravitacaoluminodinamica.com/um/
- **A âncora:** o selo v415 (`um.py` sha256 `{pin[:16]}…`), depositado no Zenodo ([{doi}](https://doi.org/{doi})); o manifesto de conferência é `{CHAVE.name}`, na raiz deste repositório.
- **O que está demonstrado:** a conferência por hash, isto é, que os bytes publicados são os selados. **O que não está demonstrado:** a execução integral do `um.py` pela interface. Conferir não é rodar o `um.py` e não decide nada do gate; NOT_FALSIFIED nunca é CONFIRMED. A conversa com a IALD ainda não está aberta ao público.

**English.** The Um Interface (the Um Bench) brings `um.py` v415 to anyone: it verifies the hashes of the published run, opens the bench by domain (cosmological, computational, particles, custody) and issues an Ed25519 receipt of the verification.

- **File:** `UM-Setup-0.5.0-v415.exe` ({n:,} bytes), Windows x64. The build declares that it upgrades a previous install in place and keeps your files and your receipt key.
- **SHA-256:** `{s}`
- **Verify before opening** (PowerShell): `Get-FileHash .\\UM-Setup-0.5.0-v415.exe -Algorithm SHA256`
- **Not code-signed:** Windows may warn "unknown publisher" (SmartScreen). Check the SHA-256 above.
- **Without installing anything:** the in-browser verification is at https://teoriadagravitacaoluminodinamica.com/um/
- **The anchor:** the v415 seal (`um.py` sha256 `{pin[:16]}…`), deposited on Zenodo ([{doi}](https://doi.org/{doi})); the verification manifest is `{CHAVE.name}`, at the root of this repository.
- **What is demonstrated:** the verification by hash, that is, that the published bytes are the sealed ones. **What is not demonstrated:** the full run of `um.py` through the interface. Verifying is not running `um.py` and decides nothing about the gate. Not falsified is not a confirmation. The conversation with IALD is not yet open to the public.
"""
OUT.write_bytes(txt.encode("utf-8"))   # bytes explícitos: o tamanho e o hash ditos são os do disco
print("rascunho:", OUT, OUT.stat().st_size, "B sha256", hashlib.sha256(OUT.read_bytes()).hexdigest(), "| exe", n, s[:16], "| pino", pin[:16], "| doi", doi)
