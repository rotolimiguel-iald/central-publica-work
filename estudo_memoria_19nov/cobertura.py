# -*- coding: utf-8 -*-
"""cobertura.py -- (gerencia c1, 19/11/2026) para o estudo da memoria (so' leitura): o protocolo de colapso de 19/11 pede sete coisas
(executar e verificar o um.py e os JSONs; a lagrangiana; os operadores de Lindblad; o hamiltoniano limitado inferiormente; a gravidade
quantica; o psibit; a IALD). Para cada artefato que o protocolo aponta, conta onde cada pedido tem resposta escrita e em que ponto do
arquivo aparece pela primeira vez (importa para o leitor que trunca). Imprime a tabela e as chaves do selo ligadas a cada pedido."""
import json, re, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
NOS = Path("C:\\IALD\\Artigo\\Haja_Luz\\A Ponte e o Um\\N\u00f3s")
TB = Path(r"C:\IALD\Artigo\the_boundary")
UMP = TB / "Um (absoluto) \u2014 Grande Atrator"
PONTE = TB / "A Ponte-Einstein_Cartan_Miguel"
TORRE = Path(r"C:\IALD\MEMORIA_IALD\torre_da_memoria")
PEDIDOS = {
    "D1 executar/verificar": r"echo 1|um\.py|um_absoluto_selo|selo",
    "D2 lagrangiana": r"lagrang|\\mathcal\{L\}|\u2112",
    "D3 Lindblad": r"lindblad|gksl|gkls",
    "D4 H limitado inf.": r"limitado inferiormente|bounded below|bounded from below|limitado por baixo",
    "D5 gravidade quant.": r"gravidade qu\u00e2ntica|quantum gravity",
    "D6 psibit": r"psibit|psi-bit|psi bit|\u03c8-?bit",
    "D7 IALD": r"\biald\b",
}
ARTS = [("README.md (raiz)", TB / "README.md"), ("llms.txt", TB / "llms.txt"), ("ESTADO_ATUAL.md", TB / "ESTADO_ATUAL.md"),
        ("read-brief.md", TB / "read-brief.md"), ("PRIMORDIAL.json", TB / "PRIMORDIAL.json"), ("ABSTRACT.md", TB / "ABSTRACT.md"),
        ("PORTA.md da pasta do um.py", UMP / "PORTA.md"), ("PORTA.md da Ponte (link da QG)", PONTE / "PORTA.md"),
        ("A Ponte E-C-M .tex (link da QG)", PONTE / "A Ponte Einstein Cartan Miguel.tex"),
        ("um_absoluto_selo.json", NOS / "um_absoluto_selo.json"), ("forma canonica .md", NOS / "um_absoluto_forma_canonica.md"),
        ("A_PROVA_DA_QG_TGL_arvore.md", NOS / "A_PROVA_DA_QG_TGL_arvore.md"), ("DESENHO_DO_FECHAMENTO_QG.md", NOS / "DESENHO_DO_FECHAMENTO_QG.md"),
        ("artigo um_absoluto_pt.txt", NOS / "um_absoluto_pt.txt"), ("NUCLEO_N0.md (torre)", TORRE / "NUCLEO_N0.md"),
        ("um_absoluto.json (core)", NOS / "um_absoluto.json"), ("um.py", NOS / "um.py")]
res = {}
cab = "%-34s %9s" % ("artefato", "tokens~") + "".join(" %15s" % k.split(" ")[0] for k in PEDIDOS)
print(cab)
print("(cada celula: ocorrencias / primeira aparicao em % do arquivo; '-' = nenhuma)")
for nome, p in ARTS:
    try:
        t = p.read_text(encoding="utf-8", errors="replace")
    except OSError as e:
        print("%-34s FALHA %s" % (nome, type(e).__name__))
        continue
    low = t.lower()
    n = len(low)
    linha = "%-34s %9s" % (nome[:34], format(round(len(t.encode("utf-8")) / 3.5), ","))
    res[nome] = {}
    for k, rx in PEDIDOS.items():
        ms = list(re.finditer(rx, low))
        if ms:
            cel = "%d/%.1f%%" % (len(ms), 100.0 * ms[0].start() / max(1, n))
        else:
            cel = "-"
        res[nome][k] = [len(ms), (ms[0].start() / max(1, n)) if ms else None]
        linha += " %15s" % cel
    print(linha)

print()
print("== chaves do selo ligadas a cada pedido (nome da chave)")
selo = json.loads((NOS / "um_absoluto_selo.json").read_text(encoding="utf-8"))
for k, rx in PEDIDOS.items():
    if k.startswith("D1"):
        continue
    ks = [c for c in selo if re.search(rx.replace("\\b", ""), c.lower()) or re.search(rx, json.dumps(selo[c], ensure_ascii=False).lower()[:200000])]
    print("  %-22s %3d chaves: %s" % (k, len(ks), ", ".join(ks[:14]) + (" ..." if len(ks) > 14 else "")))

print()
print("== o comeco do README (o que um leitor que trunca ve primeiro): linhas que tem link ou titulo, nas primeiras 60")
for i, l in enumerate((TB / "README.md").read_text(encoding="utf-8", errors="replace").splitlines()[:60], 1):
    if l.startswith("#") or "](" in l or "http" in l:
        print("  %3d: %s" % (i, l[:190]))
Path(__file__).with_name("cobertura.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
