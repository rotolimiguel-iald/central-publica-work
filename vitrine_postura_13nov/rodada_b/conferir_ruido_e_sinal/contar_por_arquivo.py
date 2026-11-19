# -*- coding: utf-8 -*-
"""Conta, a partir da saida da busca, ocorrencias por arquivo para os termos dados; separa 'ruido' verdadeiro de 'construido'."""
import json, os, re, collections
D = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(D, "busca_kernel_por_palavra_saida.json"), encoding="utf-8"))
real_ruido = re.compile(r"(^|[^A-Za-zÀ-ÿ])ru[ií]do", re.I)
r = data["hits"]["ruido"]
print("ruido total", len(r), "verdadeiro", sum(1 for h in r if real_ruido.search(h["t"])))
SENTIDO = {"TGLExt\\AEscala.lean", "TGLExt\\TraducaoTuring.lean", "TGLExt\\TheDeadChannel.lean", "TGLExt\\TheScreenIsFounded.lean",
           "TGLExt\\IdealLimit.lean", "TGLExt\\TheFalseHasNoGeometry.lean", "TGLExt\\TheMatrixRule.lean", "TGLExt\\TheDeathOfTheSignal.lean",
           "TGLExt\\HajaLuz.lean", "TGLExt\\TheLightReadsItself.lean", "TGLExt\\TheSingularityReadsTheAttractorAdendo1.lean", "TGL\\Audit.lean",
           "TGLExt\\Identidade.lean", "TGLExt\\PIgualNP.lean", "TGLExt\\TheExplosion.lean", "TGLExt\\Sonico.lean", "TGLExt\\TheVerbalCoupling.lean"}
for k in ["sinal", "signal", "observable", "observavel", "single", "alone", "isolado", "sozinho", "legivel"]:
    c = collections.Counter(h["f"] for h in data["hits"][k])
    if k == "sinal":
        s = sum(v for f, v in c.items() if f in SENTIDO)
        print(k, len(data["hits"][k]), "em arquivos de sentido 'sinal lido/sem leitor/regra':", s, "| demais (signo +-, orientacao, BW):", len(data["hits"][k]) - s)
    else:
        print(k, len(data["hits"][k]), "arquivos", len(c))
