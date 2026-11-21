# [ADAPTADO v412, 19/11/2026, claude-site-custodia (construtor), a servico da gerencia c1] sobre a subida mecanica de rotulo v411 -> v412 (a copia de bytes dela fica ao lado: evento_c1_b3_v412.py.bak_20261119_bump): o CORPO e' o do molde, generico, conferido linha a linha contra a v412 (versao v412, ESPERADOS_v412.json da pasta da cadeia, candidato_sha16 LIDO e conferido contra o um.py do Nos antes de anotar, unidade F0.6, passo simples B21 sobre a producao que pina B20-v411-20261113-R1); so' o cabecalho e a docstring mudaram (as linhas que a subida mecanica gerou diziam uma adaptacao da v412 que nao houve); nada de bundle, de contagem de modulos nem de hash digitado; o evento so' roda depois do ENSAIO (passo 10) e antes do APLICAR (10b)
# (historico: molde v411/bancada_B3_servico/evento_c1_b3_v411.py, que herdou o corpo da v410 e da adaptacao da v408 [fork C], conferido de versao a versao; diffs desta adaptacao em v412/revisao_19nov/)
"""Evento c1 SINCRONIZACAO_BANCADA do B(n) da v412 (passo simples v411 -> v412, sem salto; B21, a producao pina B20-v411-20261113-R1), no conjunto fechado de chaves do esboco R3.6 (o mesmo da R3.5). O candidato_sha16 e' LIDO de ESPERADOS_v412.json (nunca digitado) e conferido contra o um.py do Nos antes de anotar."""
import hashlib
import json
import os
import subprocess

NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
sh = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
dados = {"versao": "v412", "acao": "sincronizacao", "bancada": r"C:\IALD\Bancada_Um",
         "um_py": sh(NOS + r"\um.py"), "selo": sh(NOS + r"\um_absoluto_selo.json"), "unidade": "F0.6"}
D = os.path.dirname(os.path.abspath(__file__))
ESP = os.path.join(D, "..", "ESPERADOS_v412.json")
assert os.path.isfile(ESP), "ESPERADOS_v412.json nao existe ainda (e gerado antes do rito, por gerar_esperados_v412): sem ele o um.py do Nos nao tem com que ser conferido; nada foi anotado no quadro"
CAND16 = json.load(open(ESP, encoding="utf-8"))["candidato_sha16"]
assert len(CAND16) >= 16, CAND16
assert dados["um_py"].startswith(CAND16), ("o um.py do Nos nao e o candidato de ESPERADOS_v412.json", dados["um_py"][:16], CAND16)
r = subprocess.run(["python", r"C:\IALD\PROGRAMA_IALD\iald.py", "anotar", "--quem", "claude-c1", "--tipo", "SINCRONIZACAO_BANCADA",
                    "--unidade", "F0.6", "--dados", json.dumps(dados, ensure_ascii=False)],
                   capture_output=True, text=True, encoding="utf-8", cwd=r"C:\IALD\PROGRAMA_IALD")
print(r.stdout.strip(), r.stderr.strip()[-300:])
