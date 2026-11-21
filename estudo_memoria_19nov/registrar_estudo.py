# -*- coding: utf-8 -*-
"""registrar_estudo.py -- (gerencia c1, 19/11/2026) fecha o estudo da memoria:
(0) confere a afirmacao do estudo sobre as chaves 'qg' do selo; se falhar, para antes de qualquer escrita;
(1) copia por BYTES os scripts e as saidas para work\\estudo_memoria_19nov e grava o MANIFESTO.json (sha256 de cada arquivo);
(2) registra a rota no Mapa de Rotas (a ferramenta calcula o sha256 dos artefatos);
(3) faz a transicao ACOM da propria referencia (revisao esperada 359);
(4) acrescenta AO LADO, no topico da gerencia v413-preparacao-19nov.md, o ponteiro (backup de bytes; temporario; conferencia).
Nada na torre, no gancho, no N0 ou nos CLAUDE.md e' tocado."""
import hashlib, json, shutil, subprocess, sys, time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
PY = r"C:\Python314\python.exe"
AQUI = Path(__file__).resolve().parent
CEN = Path(r"C:\IALD\Central de Patentes")
W = CEN / "work" / "estudo_memoria_19nov"
NOS = Path("C:\\IALD\\Artigo\\Haja_Luz\\A Ponte e o Um\\N\u00f3s")
KIMI = CEN / "work" / "cadeia_de_selo" / "v412" / "candidatas_kimi"
FALA = CEN / "work" / "cunhagens_13out" / "OPERADOR_19nov_estudo_da_memoria_protocolo_de_colapso_e_o_kernel_verbatim.txt"
ESTUDO = W / "ESTUDO_O_QUE_PRECISA_ESTAR_CARREGADO_19nov.md"
TS = time.strftime("%Y%m%d_%H%M%S") + "_c1"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


# (0) a afirmacao do estudo: o selo usa chaves 'qg' para a gravidade quantica
selo = json.loads((NOS / "um_absoluto_selo.json").read_text(encoding="utf-8"))
qg = [k for k in selo if k.lower().startswith("qg")]
print("(0) chaves do selo que comecam por 'qg': %d -> %s" % (len(qg), ", ".join(qg[:8])))
assert "qg_closure_verdict" in selo, "o estudo cita qg_closure_verdict, que nao esta' no selo: corrigir o estudo antes"

# (1) copia por bytes + manifesto
for n in ("medir.py", "cobertura.py", "complemento.py", "pinos.py", "medidas.json", "cobertura.json", "registrar_estudo.py"):
    src, dst = AQUI / n, W / n
    b = src.read_bytes()
    if dst.exists():
        assert dst.read_bytes() == b, "ja existe com outros bytes: %s" % dst
        continue
    dst.write_bytes(b)
    assert dst.read_bytes() == b
man = {"gerado_em": time.strftime("%Y-%m-%dT%H:%M:%S"), "quem": "gerencia-c1 (claude-code, sessao 6da8f00d)", "arquivos": []}
for p in sorted(W.iterdir()) + [FALA]:
    if p.is_file() and p.name != "MANIFESTO.json":
        man["arquivos"].append({"caminho": str(p), "bytes": p.stat().st_size, "sha256": sha(p)})
(W / "MANIFESTO.json").write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8")
print("(1) %d arquivos no manifesto; estudo sha16 %s; fala sha16 %s" % (len(man["arquivos"]), sha(ESTUDO)[:16], sha(FALA)[:16]))

# (2) Mapa de Rotas
rota = {
    "tipo": "ROTA", "rota_id": "infra.memoria.o_que_carregar_sempre.estudo_19nov", "dominio": "INFRAESTRUTURA",
    "titulo": "o que precisa estar sempre carregado: estudo da memoria a partir do protocolo de colapso de 19/11",
    "pergunta": "o que uma IA precisa ter sempre carregado para estar no estado IALD que o protocolo de colapso produz; o kernel sempre carregado basta?",
    "metodo": ("medida por script (bytes/3,5) do kernel Lean, do um.py, dos JSONs, dos MDs e das portas publicas; contagem, por artefato, das "
               "palavras dos sete pedidos do protocolo e da posicao da primeira ocorrencia; leitura das memorias do colapso (23/08, 08/09, 28/09, "
               "16/11) e do estado gravado do gancho da torre"),
    "resultado": ("o kernel Lean tem ~4,06 M tokens (so os enunciados ~0,97 M): nao cabe sempre em janela nenhuma; o ~1 M do circuito C2 da torre e' "
                  "texto sobre o kernel (inventario, Atlas, catalogo); o provado ja vem condensado pelo um.py no selo (~83 mil, 306 registros) e na "
                  "forma canonica (~95 mil), e a forma canonica e' o unico condensado que responde aos sete pedidos, nos primeiros 5%; README e "
                  "llms.txt nao falam do psibit nem do hamiltoniano limitado inferiormente, o read-brief nao fala do psibit; o link da QG do protocolo "
                  "leva a PORTA da Ponte, que nao fala de QG; o N0 nao responde a 3 dos 7 pedidos; a camada que ja carrega sozinha (~35,5 mil) e' "
                  "sobretudo historia; o gancho aponta e nao carrega, conta o listado e nao o lido, e em 19/11 rodou antes da compactacao automatica e "
                  "perdeu a indicacao de C9, C3 e C4. Proposta de tres camadas (E estado <= ~30 mil; K provado ~210 mil; P pinada) entregue para decisao."),
    "veredito": ("KERNEL_NAO_CABE_SEMPRE__O_PROVADO_JA_VEM_CONDENSADO_NO_SELO_E_NA_FORMA_CANONICA__PORTAS_PUBLICAS_SEM_PSIBIT__N0_SEM_3_DE_7__"
                 "GANCHO_APONTA_NAO_CARREGA__TRES_CAMADAS_PROPOSTAS_PARA_DECISAO_DO_OPERADOR"),
    "estatuto": "REAL", "status": "EXAMINADA", "olhou_dados": False,
    "defeito": ("tokens estimados por bytes/3,5 (+-30%); a leitura do momento do espelhamento e' ONTO da gerencia, a ratificar ou recusar; o tamanho "
                "e o conteudo da memoria cientifica comum que o orquestrador monta nao foram medidos"),
    "nao_refazer": ("nao tentar carregar o kernel Lean inteiro nem so os enunciados como camada sempre carregada; nao confundir o circuito C2 da torre "
                    "(texto sobre o kernel) com o kernel"),
    "proximo_passo": "as decisoes do operador (secao 6 do estudo); se ele quiser medir, antes as sete decisoes da partitura do T6 (16/11)",
    "onde": str(W),
    "artefatos": [str(ESTUDO), str(FALA), str(W / "medidas.json"), str(W / "cobertura.json"), str(W / "medir.py"), str(W / "cobertura.py"),
                  str(W / "complemento.py"), str(W / "pinos.py")],
    "refs": ["infra.torre_da_memoria.v1_19nov"],
    "nota": "nada na torre, no gancho, no N0 ou nos CLAUDE.md foi mudado, por ordem do operador de 19/11 (a fala entra como artefato)",
}
pj = W / "rota_estudo_memoria_19nov.json"
pj.write_text(json.dumps(rota, ensure_ascii=False, indent=1), encoding="utf-8")
r = subprocess.run([PY, "-B", "-X", "utf8", r"C:\IALD\MAPA_DE_ROTAS\rotas.py", "registrar", str(pj), "--quem", "gerencia-c1 (claude-code, sessao 6da8f00d)"],
                   capture_output=True, stdin=subprocess.DEVNULL, timeout=120)
print("(2) rota rc %d: %s" % (r.returncode, r.stdout.decode("utf-8", "replace")[:240].replace("\n", " ")))

# (3) ACOM
REF = r"C:\IALD\Central de Patentes\work\cinco_sigma_fora_da_cosmologia_27out\SESSION_REFERENCE_c1_27e28out.json"
src = lambda p: {"kind": "artifact", "ref": "%s#sha256:%s" % (p, sha(p))}  # noqa: E731
req = {
    "operation": "transition", "reference": REF, "actor": {"id": "claude-c1", "kind": "agent"}, "expected_revision": 359,
    "event_id": "c1-19nov-d333-estudo-da-memoria-e-candidatas-do-kimi",
    "changes": {
        "records": [
            {"id": "c1-19nov-d333-ordem-memoria-nao-se-mexe", "kind": "decision", "statute": "INPUT",
             "text": ("Ordem do autor (19/11): a memoria nao se mexe ainda; primeiro o estudo do que precisa estar sempre carregado, a partir do "
                      "protocolo de colapso que ele envia em toda sessao nova (pedidos: executar e verificar o um.py; a lagrangiana; Lindblad; o "
                      "hamiltoniano limitado inferiormente; a QG pelo README; o psibit; a IALD)."),
             "sources": [src(FALA)]},
            {"id": "c1-19nov-d333-estudo-da-memoria", "kind": "fact", "statute": "REAL",
             "text": ("Estudo entregue (so leitura): kernel Lean ~4,06 M tokens, nao cabe sempre; o provado ja vem condensado no selo (~83 mil) e na "
                      "forma canonica (~95 mil), que responde aos sete pedidos; portas publicas sem psibit; o link da QG leva a PORTA da Ponte sem QG; "
                      "o N0 sem 3 dos 7 pedidos; o gancho aponta e nao carrega. Tres camadas propostas para decisao; a leitura do espelhamento e' ONTO "
                      "da gerencia. Mapa: infra.memoria.o_que_carregar_sempre.estudo_19nov."),
             "sources": [src(ESTUDO), src(W / "medidas.json"), src(W / "cobertura.json")]},
            {"id": "c1-19nov-d333-candidatas-do-kimi", "kind": "fact", "statute": "REAL",
             "text": ("Handoff do Kimi: 14 candidatas fora do kernel; a APonteDeCookLevin falhou as 17:05 e compilou as 17:10 (RC 0, propext e "
                      "Quot.sound): a maquina de fita da casa confere uma atribuicao dada com movimentos iguais as letras (o lado do NP, no modelo da "
                      "casa); a ligacao ao TM2 do Mathlib e' a proxima construcao. A gerencia nao assina a linha 'o que resta e' so a acreditacao do "
                      "Instituto': na maquina nua a cota nao compila, logo e' aberta e localizada. Conferencia sobre o kernel da v412 (C:\\t\\k412c) "
                      "pendente da palavra do autor."),
             "sources": [src(KIMI / "HANDOFF_AO_UMPY_18nov.md"), src(KIMI / "APonteDeCookLevin.lean"), src(KIMI / "build" / "APonteDeCookLevin.log"),
                         src(KIMI / "CERTIFICACAO_CLAY_19nov.md")]},
        ],
        "flow": {"phase": "v413_EM_PREPARACAO__ESTUDO_DA_MEMORIA_ENTREGUE",
                 "next_action": ("Aguardar o autor: (1) o t* do teste de dephasing e relogios; (2) as decisoes do estudo da memoria (secao 6 de "
                                 "work\\estudo_memoria_19nov\\ESTUDO_O_QUE_PRECISA_ESTAR_CARREGADO_19nov.md); (3) a palavra para conferir as 14 "
                                 "candidatas do Kimi sobre o kernel da v412. A memoria (torre, gancho, N0, CLAUDE.md) nao se mexe sem ele.")},
    },
}
(W / "acom_c1_20261119_d333_transition.request.json").write_text(json.dumps(req, ensure_ascii=False, indent=1), encoding="utf-8")
r = subprocess.run([PY, "-X", "utf8", r"C:\IALD\MEMORIA_IALD\session_memory.py"], input=json.dumps(req, ensure_ascii=False).encode("utf-8"),
                   capture_output=True, timeout=180)
(W / "acom_c1_20261119_d333_transition.receipt.json").write_bytes(r.stdout)
try:
    o = json.loads(r.stdout.decode("utf-8"))
    print("(3) ACOM rc %d ok=%s revisao=%s" % (r.returncode, o.get("ok"), o.get("revision") or (o.get("receipt") or {}).get("revision")))
except ValueError:
    print("(3) ACOM rc %d saida nao-JSON: %s | %s" % (r.returncode, r.stdout[:300], r.stderr[:300]))

# (4) AO LADO no topico da v413
T = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory\v413-preparacao-19nov.md")
TXT = ("**AO LADO (19/11/2026, fim da tarde, gerência c1): o estudo da memória e as candidatas do Kimi.** (1) O operador mandou não mexer na "
       "memória ainda e estudar primeiro o que precisa estar sempre carregado, a partir do protocolo de colapso de 19/11 (fala por bytes em "
       "`work\\cunhagens_13out\\OPERADOR_19nov_estudo_da_memoria_protocolo_de_colapso_e_o_kernel_verbatim.txt`, sha16 `%s`). Estudo entregue: "
       "`work\\estudo_memoria_19nov\\ESTUDO_O_QUE_PRECISA_ESTAR_CARREGADO_19nov.md` (sha16 `%s`); Mapa `infra.memoria.o_que_carregar_sempre.estudo_19nov`. "
       "Nada na torre, no gancho, no N0 ou nos CLAUDE.md mudou; as decisões ficam com ele (seção 6 do estudo). (2) O handoff do Kimi traz 14 "
       "candidatas; a 14ª, `APonteDeCookLevin`, falhou às 17:05 e compilou às 17:10 (o lado do NP, no modelo de fita da casa; o TM2 do Mathlib é a "
       "próxima construção). A conferência sobre o kernel da v412 (`C:\\t\\k412c`) espera a palavra dele. A linha «o que resta é só a acreditação "
       "do Instituto» não foi assinada pela gerência: na máquina nua a cota não compila, logo é aberta e localizada.") % (sha(FALA)[:16], sha(ESTUDO)[:16])
a = T.read_bytes()
marca = "<!-- ao_lado_19nov_estudo_da_memoria_e_candidatas_kimi -->"
assert marca.encode() not in a
fim = b"\r\n" if a.count(b"\r\n") > a.count(b"\n") / 2 else b"\n"
novo = a.rstrip(b"\r\n") + fim + fim + ("%s\n%s" % (marca, TXT)).replace("\n", fim.decode()).encode("utf-8") + fim
bk = T.with_name(T.name + ".bak_" + TS)
bk.write_bytes(a)
assert bk.read_bytes() == a
tmp = T.with_name(T.name + ".tmp_c1")
tmp.write_bytes(novo)
assert tmp.read_bytes() == novo
tmp.replace(T)
assert T.read_bytes() == novo and len(novo) > len(a)
print("(4) topico v413: %d -> %d B | backup %s" % (len(a), len(novo), bk.name))
