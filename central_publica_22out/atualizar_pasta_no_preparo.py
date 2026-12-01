# -*- coding: utf-8 -*-
"""Atualiza, no preparo do WORK, uma pasta inteira que mudou depois que o construtor passou por ela (22/10/2026: a própria pasta desta
abertura, work/central_publica_22out — o construtor copiou os scripts no meio do caminho; o público deve ver a esteira FINAL que rodou),
pela mesma esteira da região (guarda pública, regra do Escritório, máscara visível, filtro das notas nos .md). Fora, como no construtor:
as listas locais de varredura (varredura_*), backups e temporários. Atualiza/acrescenta as linhas no INDICE_PUBLICO.json e apaga do preparo o
que não existe mais na origem. Uso: atualizar_pasta_no_preparo.py <pasta_do_preparo_work> <subpasta_do_work>"""
import hashlib, json, os, re, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
W = Path(__file__).resolve().parent
sys.path.insert(0, str(W))
from mascara_pii import mascarar  # noqa: E402
from filtro_operacional import filtrar_markdown  # noqa: E402
import guarda_publica as GP  # noqa: E402

D, SUB = Path(sys.argv[1]), sys.argv[2].strip("/\\")
SRC = Path(r"C:\IALD\Central de Patentes\work") / SUB
TXT = {".py", ".md", ".json", ".jsonl", ".txt", ".tex", ".csv", ".yaml", ".yml", ".html", ".js", ".ts", ".log", ".out", ".xml", ".toml", ".ini",
       ".cfg", ".sh", ".ps1", ".bat", ".diff", ".patch"}
FORA = re.compile(r"(?i)(^varredura_|\.bak_|\.tmp|__pycache__|^conferencia_|^subida_|^ja_vistos_|^git_(add|rm)_|^ACOMPANHAMENTO_SO_PRIVADO|^REESCRITA_HISTORICO|^rodadas$|_saida\d*\.txt$|^rodada_v\d+_out|^excluir_work_|^reparo_indice_sem_arquivo_)")   # subida_*: o log do envio do site traz o usuário e o caminho da hospedagem
# AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0c; CRITICO.12, saída (b) ratificada pela gerência c1): a pasta rodadas/ (os registros
# da cadeia, rodadas/<carimbo>.json, com a última linha e o stderr de cada passo: nomeiam o que foi barrado) fica LOCAL, como as varreduras. O
# padrão casa o NOME de qualquer pasta do caminho; sob work/central_publica_22out só existe esta (rodadas/, no 1º nível; medido em 27/11/2026).
# Os registros já publicados (46 no índice do work, medidos nesta data) saem do preparo e do índice como sobras, na próxima esteira; o README
# público ganhou o item dos «relatórios e registros da ferramenta de publicação» (gerar_readmes_publicos.py, R7_4_RELATORIOS). Era o
# padrão sem «|^rodadas$».
# AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0d; decisão D1, saída (a), da gerência c1; o IMPORTANTE da verificação E2 do P0c): os
# outros registros da própria ferramenta de publicação, que a saída (b) do P0c não alcançava, ficam LOCAIS também; quatro padrões novos no mesmo
# FORA: «_saida\d*\.txt$» (o console de uma execução de ferramenta da pasta: x_saida.txt, x_saida2.txt; um .py de nome x_saida.py NÃO casa, porque o
# padrão termina em .txt), «^rodada_v\d+_out» (o console de uma rodada da cadeia), «^excluir_work_» (a lista de exclusão de uma rodada, que traz
# caminhos barrados) e «^reparo_indice_sem_arquivo_» (o registro de um reparo do índice). Como varredura_ e rodadas, o FORA casa o NOME de qualquer
# parte do caminho, com a caixa que for ((?i) vale para o padrão inteiro): em qualquer profundidade sob a pasta da esteira. Medido em 27/11/2026,
# só leitura, no índice do work: das 161 entradas sob central_publica_22out/, 46 já saíam por rodadas/ e estes quatro tiram EXATAMENTE 20, todas
# no 1º nível (17 de _saida, 1 de rodada_v, 1 de excluir_work_, 1 de reparo_indice_); ficam 95 (79 .py e 16 outros); nenhuma ferramenta .py sai.
# Saem do preparo e do índice como sobras, na próxima esteira (o P3).
# AO LADO (19/11/2026, claude-site-custodia; ordem do operador de 18/11): ACOMPANHAMENTO_SO_PRIVADO*.json (a decisão que lista os arquivos da partição
# privada, lida pela mescla) e REESCRITA_HISTORICO_* (o recibo da reescrita do central-publica, que cita o commit retirado) ficam LOCAIS: o
# público não ganha vínculo com o acompanhamento interno nem o caminho até o commit retirado. O que já subiu sai como sobra no envio seguinte.
# (22/10/2026, custódia v396) ja_vistos_*.json repete os caminhos das listas LOCAIS de exclusão (que não se publicam: os próprios nomes
# podem ser nota ou dado); git_add_/git_rm_ são listas de trabalho do envio incremental
# os scripts da própria esteira trazem os PADRÕES da regra do Escritório e exemplos FICTÍCIOS (revistos um a um em 22/10/2026): a regra do
# Escritório não os barra; credencial e dado pessoal continuam valendo para eles
ESTEIRA = {"aplicar_regra_escritorio.py", "conferir_preparos.py", "guarda_publica.py", "testar_regra_escritorio.py"}
IP = D / "INDICE_PUBLICO.json"
idx = json.loads(IP.read_text(encoding="utf-8"))
pos = {a["caminho"]: i for i, a in enumerate(idx["arquivos"])}
pref = SUB.replace("\\", "/") + "/"
vistos, novos, mudados, recusados = set(), 0, 0, []
for p in sorted(SRC.rglob("*")):
    if not p.is_file() or any(FORA.search(x) for x in p.relative_to(SRC).parts):
        continue
    rel = pref + p.relative_to(SRC).as_posix()
    if p.suffix.lower() not in TXT:
        recusados.append((rel, "formato fora da esteira de texto")); continue
    txt = p.read_bytes().decode("utf-8", "replace")
    n_cred, pii = GP.avaliar_texto(txt)
    if n_cred or pii or (GP.toca_escritorio(txt) and p.name not in ESTEIRA):
        recusados.append((rel, "guarda pública")); continue
    txt, _c = mascarar(txt)
    if rel.endswith(".md"):
        txt, _n = filtrar_markdown(txt)
    b = txt.encode("utf-8")
    d = D / rel
    os.makedirs(d.parent, exist_ok=True)
    if not d.is_file() or d.read_bytes() != b:
        t = d.with_name(d.name + ".tmp_atual")
        t.write_bytes(b)
        os.replace(t, d)
        mudados += 1
    linha = {"caminho": rel, "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()}
    if rel in pos:
        idx["arquivos"][pos[rel]] = linha
    else:
        idx["arquivos"].append(linha); pos[rel] = len(idx["arquivos"]) - 1; novos += 1
    vistos.add(rel)
# o que está no preparo sob a pasta e já não existe (ou ficou fora) na origem sai
sobras = [a["caminho"] for a in idx["arquivos"] if a["caminho"].startswith(pref) and a["caminho"] not in vistos]
for rel in sobras:
    q = D / rel
    if q.is_file():
        q.unlink()
idx["arquivos"] = [a for a in idx["arquivos"] if a["caminho"] not in set(sobras)]
idx["n_arquivos"] = len(idx["arquivos"])
t = IP.with_name(IP.name + ".tmp_atual")
t.write_text(json.dumps(idx, ensure_ascii=False), encoding="utf-8")
os.replace(t, IP)
print("%s/%s: %d gravados ou atualizados (%d novos) | %d sobras tiradas | %d recusados %s | índice agora %d" % (
    D.name, SUB, mudados, novos, len(sobras), len(recusados), recusados[:6], idx["n_arquivos"]))
