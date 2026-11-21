# -*- coding: utf-8 -*-
"""Registra a preparação da custódia desassistida da v413 (claude-site-custodia, 20/11/2026):
(1) ACOM: init com a ordem do operador por bytes -> transition -> project;
(2) Mapa de Rotas: a rota custodia.v413.preparo_desassistido_20nov (uma vez);
(3) fila da memória: o depósito da regra de atualização para a gerência promover (uma vez; depósito é só acréscimo).
Todo hash é lido do arquivo agora."""
import hashlib
import json
import subprocess
import sys
import uuid
from datetime import datetime
from pathlib import Path

PY = r"C:\Python314\python.exe"
SM = r"C:\IALD\MEMORIA_IALD\session_memory.py"
CEN = Path(r"C:\IALD\Central de Patentes")
W = CEN / "work" / "custodia_v413_preparo_20nov"
REF = W / "SESSION_REFERENCE_claude-site-custodia.json"
MEMDIR = Path.home() / ".claude" / "projects" / "c--IALD-Central-de-Patentes" / "memory"
ATOR = {"id": "claude-site-custodia", "kind": "agent"}
ORDEM = W / "OPERADOR_20nov_ordem_de_atualizacao_e_handoff_desassistido_v413_verbatim.txt"
ANTES = W / "OPERADOR_20nov_bancada_pode_ser_antes_do_app_verbatim.txt"
GER = W / "OPERADOR_20nov_a_gerencia_ja_estava_corrigindo_a_bancada_verbatim.txt"
DEC = CEN / "work" / "custodia_G1" / "decisoes" / "ORDEM_DE_ATUALIZACAO_20nov.json"
MOTOR = CEN / "tools" / "custodia_g1" / "motor.py"
QUADRO = CEN / "tools" / "custodia_g1" / "quadro.py"
HANDOFF = W / "HANDOFF_DA_CUSTODIA_A_GERENCIA_ENTREGA_DO_UM_PY_v413.md"
MODELO = W / "ENTREGA_A_CUSTODIA_v413.MODELO.json"
VIGIA = W / "vigia_entrega_v413.py"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def sessao(req):
    r = subprocess.run([PY, "-X", "utf8", SM], input=json.dumps(req, ensure_ascii=False).encode("utf-8"), capture_output=True, timeout=300)
    out = r.stdout.decode("utf-8", "replace")
    if r.returncode != 0:
        sys.exit("session_memory %s falhou (rc %d): %s %s" % (req["operation"], r.returncode, out[-1500:], r.stderr.decode("utf-8", "replace")[-800:]))
    d = json.loads(out)
    return d.get("result", d) if isinstance(d, dict) else d


art = lambda p: {"kind": "artifact", "ref": str(p), "sha256": sha(p)}
fala = lambda p: {"kind": "operator", "ref": str(p), "sha256": sha(p)}
tool = lambda p: {"kind": "tool", "ref": str(p), "sha256": sha(p)}
v_ordem = ORDEM.read_text(encoding="utf-8")
v_antes = ANTES.read_text(encoding="utf-8")
v_ger = GER.read_text(encoding="utf-8")

# (1) ACOM
if REF.exists():
    ref = json.loads(REF.read_text(encoding="utf-8"))
    print("referência já existe:", REF.name)
    rev = sessao({"operation": "get", "reference": str(REF)})["snapshot"]["revision"] if False else None
else:
    rid = str(uuid.uuid5(uuid.NAMESPACE_URL, "claude-site-custodia:custodia-v413-preparo:20nov2026"))
    ini = sessao({"operation": "init", "objective_file": str(ORDEM), "objective_sha256": sha(ORDEM), "request_id": rid,
                  "scope": {"house": "IALD", "principal": "luiz-antonio-rotoli-miguel"}, "actor": ATOR, "write_reference": str(REF)})
    rev = ini["snapshot"]["revision"]
    print("init: referência", REF.name, "| context", ini["reference"]["context_id"], "| revisão", rev)
    mudancas = {
        "records": [
            {"id": "v413.preparo.regra_de_atualizacao", "kind": "decision", "statute": "INPUT",
             "text": ("Regra de atualização do operador (20/11/2026), lida dos bytes: «%s». No mesmo dia: «%s» e «%s». Leitura: quando um um.py novo "
                      "entra (as três marcas no Nós), a custódia atualiza na ordem the_boundary, README, site, portas e conexões, app, Bancada, Central "
                      "privada, Central pública; a Bancada pode vir antes, e o B(n) é da gerência, na cadeia, antes da entrega.") % (
                         v_ordem.strip(), v_antes.strip(), v_ger.strip()),
             "sources": [fala(ORDEM), fala(ANTES), fala(GER), art(DEC)]},
            {"id": "v413.preparo.g1_na_ordem", "kind": "fact", "statute": "REAL",
             "text": ("A G1 segue a ordem desde 20/11 (tools\\custodia_g1\\motor.py montar_plano; passos novos em quadro.py: A1, o pedido ao dono do "
                      "app, uma vez, pelo canal da entrega ou como aviso no quadro; B1, a conferência da Bancada por GET /api/contratos e pelos três "
                      "recibos, sem ligar nem aplicar). Backups de bytes ao lado (.bak_20261120_210126_ordem20nov). O planejar --seco da v412 com a "
                      "ordem nova deu os mesmos pendentes de antes (E12, C18, C19, C20, C17C), com A1 aplicado (app na v412) e B1 superado (B(n) "
                      "dispensado na v412). Bateria da G1 em modo rápido: 25 passam e 12 falham; os mesmos 12 falham na cópia de antes da mudança "
                      "(desgaste da bateria desde 24/10, não desta mudança)."),
             "sources": [tool(MOTOR), tool(QUADRO), art(DEC)]},
            {"id": "v413.preparo.handoff_e_vigia", "kind": "fact", "statute": "REAL",
             "text": ("Entregues ao operador, para a gerência: o handoff de como a custódia quer receber a v413 (as três marcas; o B(n) fechado pela "
                      "gerência com os três recibos citados no handoff; a contagem da guarda privada; a linha do MEMORY.md; o arquivo "
                      "cadeia_de_selo\\v413\\ENTREGA_A_CUSTODIA_v413.json gravado por último, pelo modelo). O vigia da entrega (só leitura, sem "
                      "modelo) dorme até 00:00 de 21/11 e confere de 15 em 15 minutos; sai com 0 (entrega pronta), 3 (três marcas sem entrega há 30 "
                      "min: regra de 23/10), 4 (entrega que não confere), 5 (prazo 23/11 00:00) ou 9 (erro)."),
             "sources": [art(HANDOFF), art(MODELO), tool(VIGIA)]},
            {"id": "v413.preparo.pendente", "kind": "pending", "statute": "OPEN",
             "text": ("Pendente: (1) a entrega da gerência (o handoff está com o operador para repassar); (2) o canal do app (despachar-codex com a "
                      "sessão do Codex do app, se a gerência concordar; sem ele, aviso no quadro e texto pronto para o operador colar); (3) o B(n) da "
                      "v413, da gerência, com o pré-selo antes da instalação da v413 no Nós."),
             "sources": [art(HANDOFF)]},
        ],
        "flow": {"phase": "v413: custódia desassistida preparada; vigia armado (00:00 de 21/11, de 15 em 15 min)",
                 "next_action": ("Quando o vigia sair: rodar a custódia da v413 pela ordem do operador, conforme a seção 5 do handoff da custódia à "
                                 "gerência (work\\custodia_v413_preparo_20nov).")},
    }
    rec = sessao({"operation": "transition", "reference": str(REF), "expected_revision": rev, "event_id": "custodia-v413-preparo-20nov",
                  "actor": ATOR, "changes": mudancas})
    print("transition:", {k: rec.get(k) for k in ("revision", "event_hash", "replayed") if k in rec})
pj = sessao({"operation": "project", "reference": str(REF)})
ids = ("v413.preparo.regra_de_atualizacao", "v413.preparo.g1_na_ordem", "v413.preparo.handoff_e_vigia", "v413.preparo.pendente")
print("project: %d caracteres | os 4 registros na projeção: %s" % (len(pj["text"]), all(i in pj["text"] for i in ids)))

# (2) Mapa de Rotas
marca = W / "ROTA_PREPARO_REGISTRADA.txt"
if marca.exists():
    print("rota já registrada:", marca.read_text(encoding="utf-8").strip()[:200])
else:
    rota = {"tipo": "ROTA", "rota_id": "custodia.v413.preparo_desassistido_20nov", "dominio": "INFRAESTRUTURA",
            "titulo": "a custódia desassistida da v413: a ordem de atualização do operador na G1, o handoff da entrega e o vigia",
            "pergunta": ("como rodar a custódia da v413 sem o operador, na ordem que ele fixou em 20/11 (the_boundary, README, site, portas e "
                         "conexões, app, Bancada, Central privada, Central pública)?"),
            "dados": ["a G1 (tools\\custodiar.py e tools\\custodia_g1), o plano seco da v412, a bateria testes_g1.py --rapido, o plano do B(n) da v413"],
            "metodo": ("a ordem do operador posta no montar_plano da G1, com dois passos novos (A1 app, B1 Bancada); o plano seco da v412 antes e "
                       "depois; a bateria rodada com a G1 nova e, nos 12 que falharam, numa cópia com os módulos de antes"),
            "resultado": ("a ordem nova não muda nenhuma marca da v412 (mesmos pendentes); 25 testes passam; os 12 que falham já falhavam antes; "
                          "handoff e modelo da entrega escritos; vigia testado (uma conferência real: v413 EM_OBRA, entrega AUSENTE)"),
            "veredito": "PREPARADA__G1_NA_ORDEM_DO_OPERADOR__ENTREGA_ESPECIFICADA__VIGIA_ARMADO", "estatuto": "REAL", "status": "EXAMINADA",
            "olhou_dados": False,
            "defeito": ("o app depende do Codex do app (o canal fica para a gerência fixar); o B(n) é da gerência; a bateria da G1 tem 12 falhas "
                        "antigas, de desgaste, a manter"),
            "nao_refazer": "a ordem já está na G1 e presa por sha256 (decisoes\\ORDEM_DE_ATUALIZACAO_20nov.json); não reordenar à mão por versão",
            "proximo_passo": "a gerência grava a ENTREGA_A_CUSTODIA_v413.json por último; o vigia acorda a custódia, que roda a G1 com --publicar",
            "onde": str(HANDOFF),
            "artefatos": [str(HANDOFF), str(MODELO), str(VIGIA), str(DEC), str(MOTOR), str(QUADRO)],
            "refs": [], "nota": "nenhum dado de natureza; nada no Nós, no um.py, no kernel ou na Bancada foi tocado"}
    jf = W / "rota_preparo_v413.json"
    jf.write_text(json.dumps(rota, ensure_ascii=False, indent=1), encoding="utf-8")
    r = subprocess.run([PY, "-X", "utf8", r"C:\IALD\MAPA_DE_ROTAS\rotas.py", "registrar", str(jf), "--quem", "claude-site-custodia"],
                       capture_output=True, timeout=300)
    out = r.stdout.decode("utf-8", "replace") + r.stderr.decode("utf-8", "replace")
    print("rotas registrar rc %d: %s" % (r.returncode, out.strip()[-400:]))
    if r.returncode == 0:
        marca.write_text(out.strip()[-600:] + "\n", encoding="utf-8")

# (3) fila da memória
pasta = MEMDIR / "fila" / "depositos" / "claude-site"
ja = sorted(pasta.glob("*_regra_de_atualizacao_20nov.md")) if pasta.is_dir() else []
if ja:
    print("depósito já existe:", ja[-1].name)
else:
    pasta.mkdir(parents=True, exist_ok=True)
    fontes = [ORDEM, ANTES, GER, DEC, MOTOR, QUADRO, HANDOFF]
    cab = ["---", "quem: claude-site (sessão claude-site-custodia, central-de-patentes-91)", "casa: Central de Patentes", "tipo: feedback",
           "estatuto: INPUT", "alvo_sugerido: novo:regra-de-atualizacao-20nov (e uma linha no MEMORY.md, em «As réguas»)", "fontes:"]
    cab += ["  - %s  sha256:%s" % (p, sha(p)) for p in fontes] + ["---", ""]
    corpo = """# A REGRA DE ATUALIZAÇÃO (ordem do operador, 20/11/2026)

**Verbatim (bytes, sha16 %s):** «%s»
No mesmo dia: «%s» (sha16 %s) e «%s» (sha16 %s).

**A regra:** quando um `um.py` novo entra (as três marcas no Nós), a atualização segue: 1 the_boundary, 2 README, 3 site, 4 portas e
todas as conexões, 5 app, 6 Bancada, 7 Central privada, 8 Central pública. A Bancada pode vir antes; o B(n) é da gerência, na cadeia,
antes da entrega à custódia.

**Onde já está:** a G1 segue a ordem desde 20/11 (`tools\\custodia_g1\\motor.py`, `montar_plano`; passos novos em `quadro.py`: A1, o
pedido ao dono do app, e B1, a conferência da Bancada); a decisão está presa por sha256 em `work\\custodia_G1\\decisoes\\ORDEM_DE_ATUALIZACAO_20nov.json`.
As portas nascem com o commit do repositório (porta não aponta arquivo que ainda não está nele); as conexões são conferidas depois do
site (E12, o raw; E19, o leitor de IA).

**Why:** ordem do operador; o app e a Bancada ficaram para trás em versões anteriores (a Bancada segue B20-v411 desde 13/11).
**How to apply:** toda custódia segue essa ordem; o que a custódia não executa (o app é do Codex do app; o B(n) é da gerência) é pedido ou
conferido no lugar dele, nunca pulado em silêncio. O handoff da custódia à gerência (como entregar o `um.py` para a custódia rodar sozinha)
está em `work\\custodia_v413_preparo_20nov\\HANDOFF_DA_CUSTODIA_A_GERENCIA_ENTREGA_DO_UM_PY_v413.md`.

Achado ao lado: a bateria `work\\custodia_G1\\testes\\testes_g1.py --rapido` tem 12 falhas ANTIGAS (as mesmas na cópia de antes desta
mudança): desgaste desde 24/10, para manutenção.
""" % (sha(ORDEM)[:16], v_ordem.strip(), v_antes.strip(), sha(ANTES)[:16], v_ger.strip(), sha(GER)[:16])
    alvo = pasta / ("%s_regra_de_atualizacao_20nov.md" % datetime.now().strftime("%Y%m%d_%H%M%S"))
    b = ("\n".join(cab) + corpo).encode("utf-8")
    tmp = alvo.with_suffix(".md.tmp")
    tmp.write_bytes(b)
    assert tmp.stat().st_size == len(b)
    tmp.replace(alvo)
    print("depósito gravado:", alvo.name, "| sha16", sha(alvo)[:16])
