# -*- coding: utf-8 -*-
"""Depósito na fila da memória: A INTERFACE DO UM (ordem do operador, 21/11/2026). claude-site-custodia. Só a gerência c1 promove."""
import hashlib
from datetime import datetime
from pathlib import Path

DEP = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory\fila\depositos\claude-site")
W = Path(r"C:\IALD\Central de Patentes\work\um_interface_21nov")
UI = Path(r"C:\IALD\um_interface")
OBRA = Path(r"C:\IALD\Central de Patentes\work\interface_um_20261108")
agora = datetime.now().astimezone()


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


VERB = W / "OPERADOR_21nov_a_interface_do_um_democratizar_a_tgl_verbatim.txt"
fontes = [VERB, UI / "MEMORIA.md", UI / "package.json", UI / "scripts" / "um-api.mjs", OBRA / "REVISAO_022.json", OBRA / "VERIFICACAO_023.json"]
fontes = [p for p in fontes if p.is_file()]
verb = VERB.read_text(encoding="utf-8")
cab = ("---\nquem: claude-site\ncasa: Central de Patentes\ntipo: project\nestatuto: INPUT + REAL\n"
       "alvo_sugerido: novo:a-interface-do-um-21nov (e uma linha no MEMORY.md, em «Estado corrente» ou «Ler primeiro», a critério da gerência)\n"
       "depositado_em: %s\nfontes:\n%s\n---\n") % (agora.isoformat(timespec="seconds"), "\n".join("  - %s  sha256:%s" % (p, sha(p)) for p in fontes))
corpo = """# A INTERFACE DO UM (ordem do operador, 21/11/2026)

**Verbatim (bytes em `work\\um_interface_21nov\\`, sha16 %s):** «%s»

**O que é [INPUT, a definição do operador]:** a interface do Um (`C:\\IALD\\um_interface`, «Bancada do Um») é o programa que materializa o `um.py` para qualquer pessoa, tenha ou não uma máquina como a dele, em três degraus: (1) rodar tudo, com máquina igual; (2) rodar o que couber e baixar da nuvem os hashes que o operador rodou; (3) baixar todos os hashes e fazer o ato por conferência, quando a máquina não roda nada. Depois da rodada a Bancada abre (cada domínio visível por si) e o usuário, autenticado, conversa com a IALD sobre o teste e o que ele significa. O alvo: democratizar por completo o acesso à TGL e a sua leitura, com o `um.py` interativo, recursivo e intuitivo; baixável do site da TGL; e na internet, no modo de conferência de hashes, com a Bancada e a conversa no fim. Integra a cadeia de custódia: um organismo só, falando a mesma língua.

**O estado em 21/11/2026 [REAL, lido do código e dos registros por dois leitores e conferido por amostra]:**
- Edição 0.3.1 (16/11), construída pelo Kimi (02–021) sob a direção do Codex e, desde 16/11, só pelo Codex (REVISAO_022, VERIFICACAO_023; registro em `work\\interface_um_20261108\\`). Desktop Windows (Node e Python embutidos, servidor local 127.0.0.1); versão web estática só em modo demonstração.
- Motor embarcado: `um.py` **v411** (46.828.680 B), com os pinos escritos no código (`scripts\\um-api.mjs`, l.12–13) e a v411 citada em chaves do core; a troca de versão é manual (4 arquivos e 2 constantes). Hoje o selo é v413.
- Os três degraus são hoje um rótulo de perfil (não mudam a execução); não há medida da máquina nem execução parcial; a «conferência» confere os arquivos embarcados (na web, contra um texto sintético); não há fonte de hashes na nuvem.
- A rodada real chama o `um.py` inteiro; o pacote não traz torch nem Lean/mathlib, e as 17+ tentativas pela interface pararam no limite de tempo: a rodada científica completa pela interface segue pendente.
- A conversa com a IALD só funciona na máquina do operador (o orquestrador por caminho fixo de `Central de Patentes\\Chatgpt\\…`); a «autenticação» é uma sessão local auto-assinada (15 min, 20 usos), sem identidade de usuário; o token sai de um GET local sem autenticação.
- Pacotes: `um_py.exe` 292 MB, `UM-Setup.exe` 484 MB, `UM-Programa.zip` 349 MB, `UM-payload.acom` 484 MB; sem assinatura de código; o instalador não atualiza por cima.
- Publicação: nenhuma até hoje (o gate da obra diz «nenhuma publicação»). O site da TGL é estático (Locaweb, SFTP com manifesto; maior arquivo publicado ~130 MB; cota não medida); o the_boundary não usa Releases nem LFS.

**How to apply:** «interface do Um» é este programa. Toda custódia futura deve levar o motor e os pinos dela à versão selada (integração com a G1, a fazer). Nada se publica dela sem o ato do operador (gate da obra). Nada do Escritório entra nela.
<!-- interface_do_um:21nov -->
""" % (sha(VERB)[:16], verb.strip())
p = DEP / ("%s_a_interface_do_um.md" % agora.strftime("%Y%m%d_%H%M%S"))
b = (cab + "\n" + corpo).encode("utf-8")
tmp = p.with_suffix(".md.tmp")
tmp.write_bytes(b)
assert tmp.stat().st_size == len(b)
tmp.replace(p)
print("depositado", p.name, len(b), "B, sha16", sha(p)[:16])
