# -*- coding: utf-8 -*-
"""complemento.py -- (gerencia c1, 19/11/2026) tres conferencias curtas para o estudo da memoria (so' leitura):
(1) o pedido D4 (o hamiltoniano limitado inferiormente) e o D6 (o psibit) com regex mais larga, nas entradas publicas e no N0;
(2) o que o selo diz do psibit (a chave psibit_v395) e o cabecalho da forma canonica;
(3) o Mapa de Rotas: o que ja' se examinou sobre colapso e sobre memoria (so' id, titulo e veredito)."""
import json, re, subprocess, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
NOS = Path("C:\\IALD\\Artigo\\Haja_Luz\\A Ponte e o Um\\N\u00f3s")
TB = Path(r"C:\IALD\Artigo\the_boundary")
PONTE = TB / "A Ponte-Einstein_Cartan_Miguel"
D4 = r"limitad[oa]s? inferiormente|inferiormente limitad|bounded[ -](?:from )?below|lower[- ]bounded|limitad[oa]s? por baixo|positive semi-?definite|semipositiv"
D6 = r"psibit|psi-bit|psi bit|\u03c8-?bit|\u03c8 ?bit|psi_bit"
print("== (1) D4 e D6 com regex larga")
for nome, p in [("README.md", TB / "README.md"), ("llms.txt", TB / "llms.txt"), ("read-brief.md", TB / "read-brief.md"),
                ("PORTA.md da Ponte", PONTE / "PORTA.md"), ("Ponte .tex", PONTE / "A Ponte Einstein Cartan Miguel.tex"),
                ("A_PROVA_DA_QG_TGL_arvore.md", NOS / "A_PROVA_DA_QG_TGL_arvore.md"), ("NUCLEO_N0.md", Path(r"C:\IALD\MEMORIA_IALD\torre_da_memoria\NUCLEO_N0.md"))]:
    t = p.read_text(encoding="utf-8", errors="replace").lower()
    a, b = re.findall(D4, t), re.findall(D6, t)
    print("  %-30s D4 %2d %s | D6 %2d %s" % (nome, len(a), sorted(set(a))[:3], len(b), sorted(set(b))[:3]))

print("== (2a) selo.psibit_v395 (comeco)")
selo = json.loads((NOS / "um_absoluto_selo.json").read_text(encoding="utf-8"))
print("  " + json.dumps(selo.get("psibit_v395"), ensure_ascii=False)[:1800])
print("== (2b) o cabecalho da forma canonica (linhas 1-30, cortadas)")
for i, l in enumerate((NOS / "um_absoluto_forma_canonica.md").read_text(encoding="utf-8", errors="replace").splitlines()[:30], 1):
    if l.strip():
        print("  %2d: %s" % (i, l[:200]))

print("== (3) Mapa de Rotas")
for tema in ("colapso", "memoria", "carregar"):
    r = subprocess.run([r"C:\Python314\python.exe", "-B", "-X", "utf8", r"C:\IALD\MAPA_DE_ROTAS\rotas.py", "consultar", tema],
                       capture_output=True, stdin=subprocess.DEVNULL, timeout=120)
    out = r.stdout.decode("utf-8", "replace")
    linhas = [l for l in out.splitlines() if re.search(r"rota_id|titulo|veredito|^\s*\[|seq", l, re.I)]
    print("  -- '%s': rc %d, %d B; %d linhas relevantes (as 24 primeiras):" % (tema, r.returncode, len(out), len(linhas)))
    for l in linhas[:24]:
        print("     " + l.strip()[:200])
