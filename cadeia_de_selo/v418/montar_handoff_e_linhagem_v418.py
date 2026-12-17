# -*- coding: utf-8 -*-
# DERIVED by hand (sonnet) from v417\montar_handoff_e_linhagem_v417.py -- reviewed by the manager before use.
"""montar_handoff_e_linhagem_v418.py -- the COMPOSER of the handoff of v418 (written by hand from the one of v417; the narrative is the v418's).
ACT OF THE MANAGER, AFTER the complete run (C:\\t\\k418\\rodada), the checker that said TUDO_BATE (CONFERENCIA_POS_RODADA_v418_*.json), the INSTALLATION in the Nos,
the diffs (DIFFS_v418_RECIBO.json), the private guard of the post phase, the regenerated tree and the final review of the manager: it composes
(1) the block «v418 SELADA» of MEMORIA_DA_LINHAGEM.md of the Nos (appended at the end, with a backup of the bytes), (2) the dated ADENDO of
DESENHO_DO_FECHAMENTO_QG.md (same) and (3) HANDOFF_v418_CUSTODIA.md (LAST: it is the trigger of the custody; the seal does not change after it), in the mold that
the custody tool G1 reads (custodia_g1.nos: RE_CAB, RE_OQUEE, paired markers, the sections «O elo B(n)» and «Pendencias SO do operador»).
WHAT CHANGES FROM THE v417 MOLD: v418 is one step over v417 (the previous one, with a vault): the new modules are the manifest of the Nos minus the one of the vault of
v417, and they all are of the house (no new third-party file; the CLRS-Lean library is inherited and read from the core); the module names are DOTTED (subfolders of
TGLExt); the page has fourteen sections; the ratified texts come VERBATIM from the markers _v417 of HANDOFF_v417_CUSTODIA.md; the gate does NOT move (it is the one
of the vault of v417, read again in the run); the B(n) link and the app stay with the executor, by the word of the author by bytes (--bn-dispensado <fala>).
NEW SECTIONS (each built from files, never from typed numbers): the modules left out of the candidate and why (trocas_v418.json), the declared import swap,
the comment readings rewritten in the cleaning (REVISAO_PROPOSTA_COMENTARIOS_v418.json), the changes of purpose in inherited registers (CANDIDATO_v418.json and
TROCAS_DO_ARTIGO_v418.json), the size of the chain folder (measured when the composer runs) and the ACOM memory reference of the mission.
BEFORE WRITING it checks the composed text with the parsers and guards of G1 itself (nos.RE_OQUEE/RE_CAB/RE_MARCADOR, textos.portao, h0dn.conferir_bloco with the
open register and the core's acervo) and with the inherited phrase guard (the one of the um.py of the sealed v417, the vault one, narrowed by the function that the
um.py of v418 carries). It REFUSES if the checker did not say TUDO_BATE, if the seal of the Nos is not v418, if the um.py is not the candidate, if the Nos is not
byte for byte the run, if the gate is not the one of the vault, or if any check fails. No commit, no push.
Usage: montar_handoff_e_linhagem_v418.py                (no flag: composes and checks, WRITES NOTHING; exit 1 on a violation, so the chain stops)
       montar_handoff_e_linhagem_v418.py --executar [--instalacao <receipt of the installation in the Nos>] [--bn-dispensado <fala.txt>] [--so-o-handoff]
                                                        (the act of the manager: writes the blocks and, last, the handoff)
       montar_handoff_e_linhagem_v418.py --ensaio       (REHEARSAL: the SHORT run of v418, C:\\t\\k418\\curta, with the retained seal, plays the part of the sealed run;
                                                        only composes and checks; writes the composition into v418\\ensaio_handoff\\, never into the Nos)"""
import datetime, glob, hashlib, json, os, re, sys, time
from pathlib import Path
sys.dont_write_bytecode = True
if sys.flags.optimize:
    raise SystemExit("REFUSED: run without -O (the guards are assert)")
sys.stdout.reconfigure(encoding="utf-8")
CEN = Path(r"C:\IALD\Central de Patentes"); sys.path.insert(0, str(CEN / "tools"))
from custodia_g1 import nos as NM, h0dn as H0, textos as TX, fatos as FG, util as UT  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402
V = Path(__file__).resolve().parent
NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"); RUN = Path(r"C:\t\k418\rodada"); CURTA = Path(r"C:\t\k418\curta")
CUN = CEN / "work" / "cunhagens_13out"
EXEC = "--executar" in sys.argv; ENSAIO = "--ensaio" in sys.argv; assert not (EXEC and ENSAIO), "--executar e --ensaio sao exclusivos"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
shb = lambda b: hashlib.sha256(b).hexdigest()
lj = lambda p: json.loads(Path(p).read_text(encoding="utf-8"))
arg = lambda k: (sys.argv[sys.argv.index(k) + 1] if k in sys.argv and sys.argv.index(k) + 1 < len(sys.argv) else None)
VER, ANT = "v418", "v417"
PAGD = V / "o_que_fica_claro_v418"
PAG = {"pt": PAGD / "O_QUE_FICA_CLARO_v418.md", "en": PAGD / "O_QUE_FICA_CLARO_v418_en.md"}
PNP = {"pt": PAGD / "P_IGUAL_NP_v418.md", "en": PAGD / "P_IGUAL_NP_v418_en.md"}
COFRE_ANT = Caminhos({}).cofre(ANT)
H_ANT = (NOS / "HANDOFF_v417_CUSTODIA.md").read_text(encoding="utf-8").replace("\r\n", "\n")
H411 = (NOS / "HANDOFF_v411_CUSTODIA.md").read_text(encoding="utf-8").replace("\r\n", "\n")
RATP = CEN / "work" / "custodia_G1" / "decisoes" / "retiradas" / "VITRINE_RATIFICADA_v411.json"; RAT = lj(RATP)
# the falas of the author by bytes (never paraphrased as a fala: the sha16 is read here). The standing ones stay; the ones of the v417 go; 14/12 and 16/12 enter.
FALA_REVISAO = CUN / "OPERADOR_23nov_revisao_somente_depois_de_tudo_instalado_e_funcionando_pronto_para_publicar_verbatim.txt"
FALA_REVISAO_FINAL = CUN / "OPERADOR_25nov_siga_com_o_r12_avise_na_pergunta_1_handoff_a_irma_revisao_final_por_vc_mesmo_verbatim.txt"
FALA_CHAVE = CUN / "OPERADOR_22nov_o_um_py_nao_busca_hash_publica_quem_busca_a_chave_e_a_interface_consertar_tudo_v414_completa_verbatim.txt"
FALA_CODEX = CUN / "OPERADOR_30nov_vou_dormir_ao_acabar_de_rodar_emita_o_handoff_de_custodia_e_ative_a_sessao_irma_app_e_bancada_com_o_codex_verbatim.txt"
FALA_README = CUN / "OPERADOR_01dez_nao_tem_problema_aumentarmos_o_readme_o_problema_e_informacao_essencial_nao_visivel_e_nao_indexada_verbatim.txt"
FALA_SELO = CUN / "OPERADOR_01dez_siga_com_o_que_e_possivel_o_selo_do_um_py_basta_conferencias_quase_interminaveis_consomem_creditos_verbatim.txt"
FALA_PR1 = CUN / "OPERADOR_14dez_vc_considerou_tudo_que_estamos_fazendo_em_paralelo_no_pr_1_ja_pode_ir_incorporando_para_a_v418_verbatim.txt"
FALA_FECHAR = CUN / "OPERADOR_16dez_vamos_fechar_agora_absorva_tudo_que_fizemos_e_feche_a_v418_enquanto_isso_va_incorporando_tudo_o_mais_verbatim.txt"
FALA_LANCAR = CUN / "OPERADOR_16dez_sim_pode_lancar_a_completa_e_provar_o_piso_no_kernel_depois_de_rodar_a_curta_e_tudo_bater_pode_prosseguir_com_tudo_verbatim.txt"
FALA_README_16 = CUN / "OPERADOR_16dez_otimo_prossiga_com_tudo_atualizar_toda_a_memoria_e_o_readme_o_limite_do_acom_nao_tem_necessidade_verbatim.txt"
# the last bound: after the short run of the first candidate he asked that what he was finishing in the PR 1 enter this version before the complete run
FALA_COTA = CUN / "OPERADOR_16dez_sim_vamos_pausar_o_treino_enquanto_rodamos_a_v418_antes_estou_fazendo_a_ultima_cota_no_pr_embutir_tudo_nesta_versao_verbatim.txt"
COTA_MODS = ("OACEAEsperancaCondicional", "OCustoGeometricoDoZeroAbsoluto", "AFormulaPrimitiva")
FALA_FIM = CUN / "OPERADOR_16dez_pode_finalizar_a_v418_acho_que_ja_colocamos_tudo_do_pr_confirme_nada_a_acrescentar_prossiga_com_tudo_verbatim.txt"
for _p in (FALA_REVISAO, FALA_REVISAO_FINAL, FALA_CHAVE, FALA_CODEX, FALA_README, FALA_SELO, FALA_PR1, FALA_FECHAR, FALA_LANCAR, FALA_README_16, FALA_COTA, FALA_FIM, PNP["pt"], PNP["en"]):
    assert _p.is_file(), ("falta a fonte por bytes", str(_p))
# the part of the speech of 16/12 that asks for the README (quoted only as an exact substring of his bytes)
FALA_README_16_TXT = "Ótimo, prossiga com tudo, não se esqueça de atualizar toda a memória e, ainda, atualizar o readme também."
assert FALA_README_16_TXT in FALA_README_16.read_bytes().decode("utf-8"), "o trecho da fala de 16/12 sobre o README nao e' verbatim"
FALA_REVISAO_TXT = FALA_REVISAO.read_bytes().decode("utf-8").strip()
FALA_REVISAO_FINAL_TXT = FALA_REVISAO_FINAL.read_bytes().decode("utf-8").strip()
FALA_FECHAR_TXT = FALA_FECHAR.read_bytes().decode("utf-8").strip()
# the rule HISTORY of the generator (no history in the texts that go to the surfaces): the superset of the one of gerar_candidato_v418.py
HISTORY = re.compile(r"operador (?:disse|pediu|mandou|corrigiu|fechou|leu)|gerência|gerencia c1|candidata R\d|revisão de terceiro|\bD4\d\d\.\d|Kimi|Codex|\bPR \d|oficina", re.I)
PH = re.compile(r"\{[A-Z][A-Z0-9_:a-z]*\}")
# a non-TUDO_BATE checker receipt of the post-run phase needs the manager's own words here (key: the receipt file name; value: the explanation, a sentence without a
# final period). None is declared: any NAO_BATE receipt without an explanation here stops the composer, and the manager decides what to say.
EXPLICACOES_NAO_BATEU = {}


def bytes_de(p):
    return "bytes `work\\cunhagens_13out\\%s`, sha16 `%s`" % (p.name, sha(p)[:16])


# ------------------------------------------------------------------ the inherited phrase guard (a piece of the um.py of the sealed v417: the one of the vault)
def carregar_guarda(base_sha256):
    um_ant = COFRE_ANT / "um.py"
    assert sha(um_ant) == base_sha256, "o um.py do cofre da v417 nao e' a base pinada pelo candidato"
    pin = (lj(COFRE_ANT / "CUSTODY_MANIFEST.json").get("um_py_pin") or "")
    assert pin[:16] == base_sha256[:16], "o CUSTODY_MANIFEST do cofre da v417 nao pina a base"
    src = um_ant.read_bytes().decode("utf-8")
    NS = {"__name__": "guarda_v417"}

    def trecho(nome):
        for pre in ("\ndef %s(" % nome, "\n%s = " % nome, "\n%s=" % nome):
            i = src.find(pre)
            if i >= 0:
                i += 1; m = re.compile(r"\n(?=[^\s#])").search(src, i + 1)
                return src[i: m.start() + 1 if m else len(src)]
        raise KeyError(nome)
    for n in ("_v392_guarda_texto", "_v412_guarda_frases"):
        exec(compile(trecho(n), "um.py v417 (%s)" % n, "exec"), NS)
    for _ in range(400):
        try:
            NS["_v412_guarda_frases"]("aquecimento: P = nP nas classes do seu dicionario; na maquina de fita nao esta demonstrado. Navier-Stokes condicional.")
            NS["_v392_guarda_texto"]("aquecimento")
            break
        except NameError as e:
            m = re.search(r"name '([A-Za-z_][A-Za-z0-9_]*)' is not defined", str(e)); assert m, e
            exec(compile(trecho(m.group(1)), "um.py v417 (%s)" % m.group(1), "exec"), NS)
    return NS["_v412_guarda_frases"], NS["_v392_guarda_texto"], src.replace("\r\n", "\n")


def fonte_da_funcao(src, nome):
    """The text of a top-level function of a program (src with LF only), up to the two blank lines that close it."""
    i = src.index("\ndef %s(" % nome) + 1
    return src[i: src.index("\n\n\n", i)]


# ------------------------------------------------------------------ utilities
def ultimo(pasta, padrao):
    xs = sorted(p for p in Path(pasta).glob(padrao) if ".bak_" not in p.name)
    return xs[-1] if xs else None


def conf_tudo_bate(pasta, padrao):
    """The newest checker that SAID TUDO_BATE (the name carries the stamp; lexical order = time order)."""
    for p in sorted((x for x in Path(pasta).glob(padrao) if ".bak_" not in x.name), reverse=True):
        r = lj(p)
        if r.get("veredito") == "TUDO_BATE" and r.get("n") and r.get("n_ok") == r.get("n"):
            return p, r
    return None, None


def mods(lista):
    """The DOTTED module names of the kernel files («TGLExt/Fatoracao418/Eliminate.lean» -> «Fatoracao418.Eliminate»): the form of the candidate and of PEDRAS_PRS_v418.json."""
    out = []
    for x in lista:
        x = x.replace("\\", "/")
        assert x.startswith("TGLExt/") and x.endswith(".lean"), ("arquivo novo do kernel fora de TGLExt/ ou que nao e' .lean", x)
        out.append(x[len("TGLExt/"): -len(".lean")].replace("/", "."))
    return out


def rel_de(modulo):
    return "TGLExt/" + modulo.replace(".", "/") + ".lean"


def crases(lista):
    return ", ".join("`%s`" % x for x in lista) or "nenhum"


def secoes(md):
    """{n: (title, block with the heading, body)} of the sections «## n. title» of the page."""
    out = {}
    for m in re.finditer(r"^## (\d+)\. ([^\n]*)\n(.*?)(?=^## \d+\. |\Z)", md, re.M | re.S):
        out[int(m.group(1))] = (m.group(2).strip(), m.group(0).strip(), m.group(3).strip())
    return out


def plano(t):
    """The body of the page in running prose: no bold and no list marker (the backticks stay)."""
    t = re.sub(r"\*\*([^*]+)\*\*", r"\1", t)
    t = re.sub(r"^- ", "", t, flags=re.M)
    return re.sub(r"\s*\n\s*", " ", t).strip()


def clip(x, n=150):
    s = x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= n else s[: n - 3].rstrip() + "..."


def milhar(n):
    return format(int(n), ",").replace(",", ".")


def long_paths_enabled():
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SYSTEM\CurrentControlSet\Control\FileSystem") as k:
            return int(winreg.QueryValueEx(k, "LongPathsEnabled")[0])
    except Exception:
        return None


# ------------------------------------------------------------------ the new sections of the handoff of v418. Each one is a pure function of data read from files
# (so a test can feed it); each returns (text, problems): the problems are checks of the section that failed, never hidden.
def sec_fora(fora, n_uniao, n_nomeados, n_fecho, n_pedras_pr, n_ger, rels_selados):
    """(a) The modules that stayed out of the candidate, and why: trocas_v418.json, key fora_do_candidato."""
    probs = [f"módulo declarado fora do candidato, mas presente no kernel selado: {m}" for m in sorted(fora) if rel_de(m) in rels_selados]
    mais = f", mais {n_ger} da gerência (que não vêm das PRs)" if n_ger else ""
    cab = (f"**Módulos que ficaram fora do candidato, e por quê:** o levantamento da união das PRs (`levantar_uniao_v418.py`) achou {n_uniao} módulos; os {n_nomeados} "
           f"nomeados (os módulos da raiz de `TGLExt` das PRs, os de `Gravity418/` e `Espelho418/EspelhamentoNoKernel`) fecham, por imports, em {n_fecho}; entram {n_pedras_pr} "
           f"das PRs{mais}, e ficam {len(fora)} de fora, cada um com o motivo lido de `trocas_v418.json` (`fora_do_candidato`); nenhum deles está no kernel selado:")
    itens = [f"- `{m}`: {motivo.rstrip('.')}." for m, motivo in sorted(fora.items())]
    fim = (f"Os outros {n_uniao - n_fecho} módulos da união estão fora do fecho de imports dos nomeados e não são pedras desta versão; "
           "o critério é da gerência c1, e o autor pode mudá-lo.")
    return "\n".join([cab] + itens + [fim]), probs


def sec_imports(imports, fora, build_rc, build_falhas, build_pedras_sha, cand_pedras_sha, build_nome, build_sha16, script_sha16, ler_kernel):
    """(b) The declared import swap: trocas_v418.json, key imports. The sealed kernel must carry the new import and not the old one."""
    probs, itens = [], []
    n = sum(len(v) for v in imports.values())
    for m, pares in sorted(imports.items()):
        txt = ler_kernel(rel_de(m))
        if txt is None:
            probs.append(f"troca de import: o arquivo {rel_de(m)} não foi lido no kernel selado")
        for velho, novo in pares:
            if txt is not None:
                if not re.search(r"^import\s+%s\s*$" % re.escape(novo), txt, re.M):
                    probs.append(f"troca de import: o kernel selado não traz `import {novo}` em {m}")
                if re.search(r"^import\s+%s\s*$" % re.escape(velho), txt, re.M):
                    probs.append(f"troca de import: o kernel selado ainda traz `import {velho}` em {m}")
            motivo = fora.get(velho[len("TGLExt."):] if velho.startswith("TGLExt.") else velho)
            if not motivo:
                probs.append(f"troca de import: o módulo trocado {velho} não está em fora_do_candidato")
            itens.append(f"- `{m}`: de `{velho}` para `{novo}`; o módulo trocado ficou fora do candidato, e o motivo é «{(motivo or 'não declarado').rstrip('.')}».")
    if build_rc != 0 or build_falhas or build_pedras_sha != cand_pedras_sha:
        probs.append(f"troca de import: o recibo do build do sandbox ({build_nome}) não tem rc 0, sem falhas e com o pino das pedras do candidato")
    cab = (f"**Troca de import declarada:** {n} troca(s) de import em módulo da casa, e nenhuma outra no conjunto; o kernel do sandbox compilou o candidato com ela "
           f"(recibo `{build_nome}`, sha16 `{build_sha16}`: rc {build_rc}, falhas {len(build_falhas)}, o mesmo `pedras_v418_sha256` do candidato), e o kernel selado traz o import "
           f"novo e não traz o antigo. O script que prova a troca é `provar_troca_de_import_v418.py` (sha16 `{script_sha16}`).")
    return "\n".join([cab] + itens), probs


def sec_leituras(decisoes, trocas, rev_meta, mudancas, rev_sha16, ler_kernel):
    """(c) The comment readings rewritten in the cleaning, for the author to check (REVISAO_PROPOSTA_COMENTARIOS_v418.json, key decisoes)."""
    probs, info, itens = [], [], []
    if "OMeioNatPorLetra" not in decisoes:
        probs.append("a leitura reescrita de OMeioNatPorLetra não está nas decisões")
    npares = sum(len(v) for v in trocas.values())
    if npares != mudancas.get("trocas"):
        probs.append(f"os pares de trocas_v418.json ({npares}) não são os `mudancas.trocas` do manifesto das pedras ({mudancas.get('trocas')})")
    for m in sorted(decisoes):
        pares = trocas.get(m, [])
        dec = decisoes[m]
        interpretativa = (m == "OMeioNatPorLetra") or ("interpretativa" in dec.lower())
        itens.append(f"- `{m}` ({len(pares)} par(es)): {dec.rstrip('.')}." + (" **INTERPRETATIVA: o autor confere.**" if interpretativa else ""))
        if m == "OMeioNatPorLetra" and pares:
            for velho, novo in pares:
                itens.append(f"  - antes: «{clip(velho, 220)}»; depois: «{clip(novo, 220)}».")
        txt = ler_kernel(rel_de(m))
        if txt is None:
            info.append(f"comentários: o arquivo {rel_de(m)} não foi lido no kernel selado")
            continue
        for velho, novo in pares:
            if velho not in novo and velho in txt:
                info.append(f"comentários: o texto antigo de um par de {m} ainda está no kernel selado: {clip(velho, 80)}")
            if novo not in txt:
                info.append(f"comentários: o texto novo de um par de {m} não está no kernel selado: {clip(novo, 80)}")
    cab = (f"**Leituras reescritas na limpeza dos comentários:** os módulos da casa passaram por uma limpeza de comentários (no manifesto das pedras: `mudancas` "
           f"linhas_que_imprimem {mudancas.get('linhas_que_imprimem')}, regras {mudancas.get('regras')}, trocas {mudancas.get('trocas')}, cabecalho {mudancas.get('cabecalho')}); "
           f"as {len(decisoes)} decisões abaixo são as da revisão (`REVISAO_PROPOSTA_COMENTARIOS_v418.json`, sha16 `{rev_sha16}`: aceitas_do_agente {rev_meta.get('aceitas_do_agente')}, "
           f"reescritas {rev_meta.get('reescritas')}, substituidas {rev_meta.get('substituidas')}, novas {rev_meta.get('novas')}). Para o autor conferir; a de `OMeioNatPorLetra` "
           "é uma reescrita interpretativa (o comentário original estava em notação de bancada).")
    return "\n".join([cab] + itens), probs, info


def sec_proposito(mud, art_rows, art_sha16, art_sha_ok, n_art_candidato, rels_conhecidos, um_texto):
    """(d) The changes of purpose in inherited registers and data: CANDIDATO_v418.json (mudancas_de_proposito_em_registros_herdados) and TROCAS_DO_ARTIGO_v418.json."""
    probs = []
    if len(art_rows) != n_art_candidato:
        probs.append(f"as trocas do artigo ({len(art_rows)}) não são as do candidato ({n_art_candidato})")
    if not art_sha_ok:
        probs.append("TROCAS_DO_ARTIGO_v418.json não é o que o candidato pinou")
    itens = []; ult_por = ult_sus = None
    for x in mud:
        de, para = x.get("de"), x.get("para")
        corpo = f"- {clip(x.get('o_que'), 200)}"
        if de is not None or para is not None:
            corpo += f": de «{clip(de, 140)}» para «{clip(para, 140)}»"
        por = x.get("porque") or "não declarado"; sus = x.get("sustenta")
        if por == ult_por and (sus or None) == (ult_sus or None):
            corpo += "; pelo mesmo motivo e com a mesma sustentação da entrada anterior."
        else:
            corpo += f"; porque {clip(por, 300)}" + ("" if clip(por, 300).endswith(".") else ".")
            if sus:
                corpo += " Sustentada por: " + ", ".join("`%s`" % s for s in sus) + "."
        ult_por, ult_sus = por, sus
        itens.append(corpo)
    for r in art_rows:
        for s in r.get("sustenta") or []:
            partes = s.split(".")
            if not any("/".join(partes[:k]) + ".lean" in rels_conhecidos for k in range(len(partes) - 1, 0, -1)):
                probs.append(f"a declaração que sustenta uma frase do artigo não é de um módulo do kernel: {s}")
        if um_texto is not None:
            if r["novo"] not in um_texto:
                probs.append(f"a frase nova do artigo (em {r['onde']}) não está no um.py selado")
            if r["velho"] in um_texto:
                probs.append(f"a frase velha do artigo (em {r['onde']}) ainda está no um.py selado")
    cab = (f"**Mudanças de propósito em registros herdados:** o que a v418 mudou em registro, dado ou frase herdados da v417, com o motivo, lido do candidato "
           f"(`mudancas_de_proposito_em_registros_herdados`: {len(mud)} entradas, das quais {len(art_rows)} são frases do artigo herdado, que falavam da família de cunhas "
           f"de Lorentz como aberta; o texto inteiro delas está em `TROCAS_DO_ARTIGO_v418.json`, sha16 `{art_sha16}`). Para o autor conferir:")
    return "\n".join([cab] + itens), probs


def medir_pasta(p):
    nb = nf = 0; maior = ("", 0); filhos = {}
    for raiz, _ds, fs in os.walk(p):
        for f in fs:
            fp = os.path.join(raiz, f)
            try:
                s = os.path.getsize(fp)
            except OSError:
                continue
            nb += s; nf += 1
            rel = os.path.relpath(fp, p)
            top = rel.split(os.sep)[0]
            a = filhos.setdefault(top, [0, 0]); a[0] += s; a[1] += 1
            if len(fp) > maior[1]:
                maior = (rel, len(fp))
    return nb, nf, filhos, maior


def sec_tamanho(pasta, nome_rel):
    """(e) The size of the chain folder, measured when the composer runs (before it writes anything)."""
    nb, nf, filhos, (rel_maior, len_maior) = medir_pasta(pasta)
    top = sorted(filhos.items(), key=lambda kv: -kv[1][0])[:5]
    lp = long_paths_enabled()
    lps = f"`LongPathsEnabled` = {lp} (lido do registro do Windows agora)" if lp is not None else "`LongPathsEnabled` não pôde ser lido agora"
    texto = (f"**Tamanho da pasta da cadeia:** `{nome_rel}` tem {milhar(nf)} arquivos e {milhar(nb)} bytes ({nb / 1048576:.1f} MiB) medidos agora, antes de gravar o handoff e o recibo "
             "desta ferramenta. As cinco maiores entradas de primeiro nível: " + "; ".join(f"`{k}` ({milhar(v[1])} arq., {milhar(v[0])} B)" for k, v in top) +
             f". O maior caminho absoluto tem {len_maior} caracteres (`{rel_maior}`); o Windows desta máquina está com {lps}, e o limite sem isso é de 259: copiar a pasta "
             "para o cofre ou para outro lugar mais fundo pede `robocopy` (ou o prefixo de caminho longo), medido antes.")
    return texto, nb, nf


def sec_acom(ref_nova, ref_mae, objetivo_sha256):
    """(f) The ACOM memory: the reference of the mission of this version (child of the old one)."""
    a, b = lj(ref_nova), lj(ref_mae)
    probs = []
    if a.get("objective_sha256") != objetivo_sha256:
        probs.append("o objetivo da referência ACOM nova não é a ordem do autor de 16/12 (fechar a v418)")
    texto = (f"**Memória ACOM:** a missão desta versão tem referência NOVA: `work\\cadeia_de_selo\\v418\\{ref_nova.name}` (sha16 `{sha(ref_nova)[:16]}`, `context_id` "
             f"`{a.get('context_id')}`, `objective_sha256` = a ordem do autor de 16/12 de fechar a v418), filha da de 27/10 (`{ref_mae.name}`, sha16 `{sha(ref_mae)[:16]}`, "
             f"`context_id` `{b.get('context_id')}`). A antiga recusa o `project` com `ProjectionOverflow` (o estado obrigatório passou do teto automático de 1 000 000 de "
             "caracteres; `get`, `transition` e `verify` seguem funcionando) [DECLARADO: lido em `NOTAS_DA_MONTAGEM_v418.md`, não reconferido por este compositor]. Quem retomar a "
             "missão usa a referência nova exata, com `project`, e nunca a mais recente de outra sessão.")
    return texto, probs


# ------------------------------------------------------------------ the facts (read)
def fatos():
    F = {"ensaio": ENSAIO}
    CAN = lj(V / "CANDIDATO_v418.json")
    assert CAN.get("base_versao") == ANT, "o candidato v418 nao foi feito sobre a v417"
    pm_ant = lj(COFRE_ANT / "tgl_kernel_proof_manifest.json")["formal_files_sha256"]
    core_ant = lj(COFRE_ANT / "um_absoluto.json")["core"]
    selo_ant = lj(COFRE_ANT / "um_absoluto_selo.json")
    assert selo_ant.get("um_version") == ANT and selo_ant["sha256"]["um.py"] == CAN["base_sha256"] == sha(COFRE_ANT / "um.py"), "o cofre da v417 nao e' a base do candidato"
    if ENSAIO:
        # the SHORT run plays the part of the sealed run: the seal is the retained one, the selftest was skipped, and the checker is the one of the short run
        rr_c = sorted((p for p in V.glob("RODADA_ENSAIO_v418_*.json") if re.search(r"_[0-9a-f]{32}\.json$", p.name) and lj(p).get("candidato_sha256") == CAN["sha256"]),
                      key=lambda p: p.stat().st_mtime)
        assert rr_c, "nao ha rodada de ensaio deste candidato"
        CFP, CF = conf_tudo_bate(V, "CONFERENCIA_POS_RODADA_ENSAIO_v418_*.json")
        assert CFP, "o conferidor da rodada de ensaio nao bateu"
        selo = lj(CURTA / "um_absoluto_selo.json"); um = CURTA / "um.py"; core = lj(CURTA / "um_absoluto.json")["core"]
        assert sha(um) == CAN["sha256"], "o um.py da rodada curta nao e' o candidato"
        pm = lj(CURTA / "tgl_kernel_proof_manifest.json")["formal_files_sha256"]; SO = (CURTA / "rodada_v418_stdout.txt").read_bytes()
        RR = {"rc_final_do_lancador": 0, "servidor_religado": True}; DIFR = None; SEL16 = sha(CURTA / "um_absoluto_selo.json")[:16]
        INST = {"arquivo": "APLICADO_AO_CANONICO_<ensaio>.json", "sha16": "0" * 16, "deriva": {}}
        KER = CURTA / "tgl_kernel"
    else:
        CFP, CF = conf_tudo_bate(V, "CONFERENCIA_POS_RODADA_v418_*.json")
        assert CFP, "o conferidor da v418 nao bateu: nao monto o handoff"
        selo = lj(NOS / "um_absoluto_selo.json"); um = NOS / "um.py"; core = lj(NOS / "um_absoluto.json")["core"]
        assert selo.get("um_version") == VER and selo["sha256"]["um.py"] == sha(um) == CAN["sha256"], "o selo do Nos nao e' v418 ou o um.py nao e' o candidato"
        div = [n for n, h in selo["sha256"].items() if not (NOS / n).is_file() or sha(NOS / n) != h]
        assert not div, ("o Nos nao bate com o selo (artefatos)", div)
        assert sha(NOS / "um_absoluto_selo.json") == sha(RUN / "um_absoluto_selo.json"), "o selo do Nos nao e' o da pasta da rodada"
        for n in selo["sha256"]:
            assert sha(NOS / n) == sha(RUN / n), ("o Nos nao e' byte a byte a rodada", n)
        assert datetime.datetime.fromisoformat(CF["quando"]) >= datetime.datetime.strptime(selo["timestamp"], "%Y-%m-%d %H:%M:%S"), "o conferidor e' anterior ao selo"
        pm = lj(NOS / "tgl_kernel_proof_manifest.json")["formal_files_sha256"]
        SO = (NOS / "rodada_v418_stdout.txt").read_bytes(); so_run = (RUN / "rodada_v418_stdout.txt").read_bytes()
        cut = so_run.rstrip(b"\r\n").rfind(b"\n") + 1
        assert SO in (so_run, so_run[:cut]), "o stdout do Nos nao e' o da rodada (inteiro, ou sem a linha do lancador)"
        ml = re.fullmatch(rb"LANCADOR_RC=(\d+) RODADA_ID=([0-9a-f]{32})", so_run[cut:].strip(b"\r\n")); assert ml, "a ultima linha do stdout da rodada nao e' a do lancador"
        RR = lj(V / ("RODADA_v418_%s.json" % ml.group(2).decode()))
        assert RR.get("candidato_sha256") == CAN["sha256"] and RR.get("rc_final_do_lancador") in (0, 18) and RR.get("rc") == 0, "o registro da rodada nao e' este candidato ou nao terminou bem"
        DIFR = lj(V / "DIFFS_v418_RECIBO.json")
        assert DIFR["candidato"]["sha256"] == sha(um) and sha(V / "DIFF_KERNEL_v418.txt") == DIFR["DIFF_KERNEL_v418.txt"]["sha256"] \
            and sha(V / "DIFF_v417_v418.diff") == DIFR["DIFF_v417_v418.diff"]["sha256"], "os diffs nao sao os do recibo"
        tit_arv = (NOS / "A_PROVA_DA_QG_TGL_arvore.md").read_text(encoding="utf-8").split("\n", 1)[0].strip()
        assert tit_arv.endswith("(%s)" % VER), "a arvore da prova nao foi regerada com o rotulo da v418"
        ip = Path(arg("--instalacao")) if arg("--instalacao") else ultimo(V, "APLICADO_AO_CANONICO_*.json")
        assert ip and ip.is_file(), "o recibo da instalacao no Nos nao foi achado (passe --instalacao <recibo>)"
        INST = {"arquivo": ip.name, "sha16": sha(ip)[:16], "deriva": (lj(ip).get("kernel") or {}).get("deriva_conhecida_substituida") or {}}
        SEL16 = sha(NOS / "um_absoluto_selo.json")[:16]
        KER = NOS / "tgl_kernel"
        assert selo.get("fail_closed_selftest") == "FAIL_CLOSED_SELFTEST_PASSED"
    # the kind of run, read from the seal, the core and the record of the launcher: the complete one (in the rehearsal, the run of the rehearsal folder plays its part)
    _rc, _inh, _qp = selo.get("rite_checkpoints") or {}, selo.get("selftest_inheritance_v417") or {}, core.get("quantum_pillar_v384") or {}
    assert ENSAIO or (selo.get("fail_closed_selftest") == "FAIL_CLOSED_SELFTEST_PASSED" and "selftest_inheritance_v417" not in selo and _rc.get("switch_on") is False
                      and _rc.get("reused") == 0 and _qp.get("mode") == "COMPUTE" and _qp.get("all_verified") is True and RR.get("modo") == "COMPLETA"), \
        ("a rodada nao e' a completa que a v418 pede", selo.get("fail_closed_selftest"), _inh.get("state"), _rc.get("switch_on"), _rc.get("reused"), _qp.get("mode"), RR.get("modo"))
    body = SO.rstrip(b"\r\n").split(b"\n")
    lines = [x.strip(b"\r") for x in body]
    assert ENSAIO or b"RITO_RC=0" in lines[-2:], "o stdout do rito nao termina com RITO_RC=0 (antes da linha do lancador)"
    A0, B_ = CAN["escada"]
    assert B_ - A0 == CAN["n_bandeiras"], "a escada do candidato nao fecha com as bandeiras"
    esc_so = re.findall(rb"teoremas limpos: (\d+)/(\d+)", SO)
    assert esc_so and esc_so[0] == (str(B_).encode(), str(B_).encode()), ("a escada do stdout nao e' a esperada", esc_so[:1])
    lad_ant = core_ant["external_ladder"]
    assert lad_ant.get("n_theorems_clean") == A0 == lad_ant.get("n_theorems_expected"), "a escada da v417 no cofre nao e' a base do candidato"
    lad = core["external_ladder"]; assert [lad.get("n_theorems_clean"), lad.get("n_theorems_expected")] == [B_, B_] and lad.get("all_verified") is True
    kf = core.get("kernel_formalization") or {}; cov = kf.get("axiom_coverage_v392") or {}
    assert cov.get("fora_do_trio") == 0 and [cov.get("decl"), cov.get("thm")] == [CAN["cobertura"]["decl"], CAN["cobertura"]["thm"]], "a cobertura do core nao e' a do candidato"
    REGS18 = sorted(CAN.get("registros_v418") or []); REGS = sorted(CAN["registros"])
    for r_ in REGS:
        # in the rehearsal with the short run the pillar is reused, and the register of the single file does not seal by design (the declared difference of the short mode)
        assert (core.get(r_) or {}).get("all_verified") is True or (ENSAIO and r_ == "arquivo_unico_v414"), ("registro nao verificado", r_)
    NEW = sorted(set(pm) - set(pm_ant)); REM = sorted(set(pm_ant) - set(pm))
    MUD = sorted(k for k in set(pm) & set(pm_ant) if pm[k] != pm_ant[k] and k not in ("TGLExt.lean", "TGL/Audit.lean"))
    NEW_TERC = [k for k in NEW if k.startswith("TGLExt/CLRSLean/")]; NEW_CASA = [k for k in NEW if k not in set(NEW_TERC)]
    assert sorted(mods(NEW_CASA)) == sorted(CAN["pedras"]) and len(NEW_TERC) == CAN["n_terceiros"] == 0 and not REM and not MUD, (
        "os arquivos novos do kernel nao sao os modulos da casa do candidato (e nenhum de terceiros), ou algo saiu ou mudou",
        sorted(set(mods(NEW_CASA)) ^ set(CAN["pedras"]))[:8], len(NEW_TERC), REM[:5], MUD[:5])
    FONTES = sorted({(r_, f.get("chave")) for r_ in REGS18 for f in ((core.get(r_) or {}).get("fontes") or []) if f.get("chave")})
    F.update({"CAN": CAN, "U16": sha(um)[:16], "BYTES": um.stat().st_size, "ORIG16": CAN["base_sha256"][:16], "TS": selo["timestamp"], "SELO16": SEL16,
              "GATE": selo["qg_closure_verdict"], "GATE_ANT": selo_ant["qg_closure_verdict"], "A": A0, "B": B_, "NB": CAN["n_bandeiras"],
              "DECL": cov.get("decl"), "THM": cov.get("thm"), "CF16": sha(CFP)[:16], "CFN": CFP.name, "NCF": CF["n"], "SO16": shb(SO)[:16],
              "RCL": RR.get("rc_final_do_lancador"), "SRV": RR.get("servidor_religado"),
              "DIF_U16": DIFR["DIFF_v417_v418.diff"]["sha256"][:16] if DIFR else "1" * 16, "DIF_UB": DIFR["DIFF_v417_v418.diff"]["bytes"] if DIFR else 0,
              "DIF_K16": DIFR["DIFF_KERNEL_v418.txt"]["sha256"][:16] if DIFR else "2" * 16,
              "INST": INST, "selo": selo, "selo_ant": selo_ant, "core": core, "um": um, "KER": KER, "PM": pm, "REGS": REGS, "REGS18": REGS18, "NEW": NEW, "NEW_CASA": NEW_CASA,
              "NEW_TERC": NEW_TERC, "REM": REM, "FONTES": FONTES, "RC": _rc, "INH": _inh, "QP": _qp,
              "NCHK": {r_: len(core[r_].get("checks") or []) for r_ in REGS}, "VPRE": {r_: str(core[r_]["verdict"]).split("__")[0] for r_ in REGS}})
    return F


# ------------------------------------------------------------------ the B(n) link: the three receipts by the function of G1, or the decision of the author (as in the mold)
def elo_bn():
    c = Caminhos({}); res, prob = FG.recibos_bn_resolvidos(c, VER)
    if not prob and len(res) == 3:
        return {"modo": "RECIBOS", "recibos": {p: r["sha16"] for p, r in res.items()}, "caminhos": {p: r["rel"] for p, r in res.items()}}
    dec = CEN / "work" / "custodia_G1" / "decisoes" / ("BN_DISPENSADO_%s.json" % VER)
    if dec.is_file():
        d = lj(dec); o = CEN / d["ordem"]
        assert d.get("versao") == VER and o.is_file() and sha(o) == d.get("ordem_sha256"), "a decisao BN_DISPENSADO_v418.json nao confere (versao ou fala por sha256)"
        return {"modo": "DISPENSADO", "decisao": str(dec), "fala_sha16": d["ordem_sha256"][:16], "problemas": prob}
    fala = arg("--bn-dispensado") or (str(FALA_CODEX) if ENSAIO else None)
    if fala and Path(fala).is_file():
        return {"modo": "DISPENSADO_NA_ENTREGA", "fala": fala, "fala_sha16": sha(fala)[:16], "problemas": prob}
    raise SystemExit("RECUSO: o B(n) da v418 nao fechou (%s) e nao ha decisao do autor (decisoes\\BN_DISPENSADO_v418.json) nem --bn-dispensado <fala>: feche o B(n) "
                     "ou traga a fala do autor por bytes" % prob)


F = fatos(); BN = elo_bn(); CAN = F["CAN"]
g12, g392, _src_ant = carregar_guarda(CAN["base_sha256"])
_src418 = Path(F["um"]).read_bytes().decode("utf-8").replace("\r\n", "\n")
# the narrowing of the guard is the function that the um.py of v418 carries; it must be the one that the sealed v417 carried (otherwise the guard changed: review it)
_f_nova, _f_ant = fonte_da_funcao(_src418, "_v417_oraculo_negado"), fonte_da_funcao(_src_ant, "_v417_oraculo_negado")
assert _f_nova == _f_ant, "a funcao _v417_oraculo_negado do um.py da v418 nao e' a da v417 selada: a estreitagem da guarda de frases mudou, revisar antes de usar"
_NS418 = {"re": re}
exec(compile(_f_nova, "um.py v418 (_v417_oraculo_negado)", "exec"), _NS418)
_g12_herdada = g12
g12 = lambda t_: [(r_, tr_) for r_, tr_ in _g12_herdada(t_) if not (r_ == "F43_leitor_de_turing_sem_a_E28" and _NS418["_v417_oraculo_negado"](tr_))]
U16, A_, B_, NB = F["U16"], F["A"], F["B"], F["NB"]
NALL = len(F["NEW"]); NCASA = len(F["NEW_CASA"]); NTERC = len(F["NEW_TERC"]); MNEW = mods(F["NEW_CASA"])
HOJE = time.strftime("%d/%m/%Y"); BYTES_PT = milhar(F["BYTES"])
kf = F["core"].get("kernel_formalization") or {}
APAG = sorted(k for k, x in kf.items() if k.startswith(("gpf_", "gpi_", "qgf_")) and x is False)
DEP = TX.deposito_zenodo(Caminhos({}))
# the house modules by origin (the PRs of the author's branch, frozen by bytes), read from the manifest of the pedras and pinned by the candidate
PED = lj(V / "PEDRAS_PRS_v418.json")
assert sha(V / "PEDRAS_PRS_v418.json") == CAN["pedras_v418_sha256"], "PEDRAS_PRS_v418.json nao e' o do candidato"
P_EXEC = [s["modulo"] for s in PED["pedras"]]
assert sorted(P_EXEC) == sorted(CAN["pedras"]) == sorted(MNEW) and NTERC == CAN["n_terceiros"] == 0 and int(CAN["novas_de_terceiros"]) == 0, \
    "os modulos da casa ou os arquivos de terceiros nao sao os do candidato"
CONG = V / PED["instantaneo"]
assert sha(CONG / "MANIFESTO_PRS.json") == PED["manifesto_sha256"], "o MANIFESTO_PRS.json do instantaneo nao e' o que PEDRAS_PRS_v418.json pinou"
ORIG = {o_: sum(1 for s in PED["pedras"] if s["origem"] == o_) for o_ in sorted({s["origem"] for s in PED["pedras"]})}
# every module comes from a PR of the author's branch (frozen by bytes, with its head in the manifest) or from the manager (its own manifest, pinned by sha256)
assert sum(ORIG.values()) == NCASA and all((re.fullmatch(r"pr\d+", o_) and o_[2:] in PED["cabecas"]) or o_ == "gerencia" for o_ in ORIG), ("uma origem que nao e' PR do manifesto nem a gerencia", ORIG)
ORIG_PR = {o_: n_ for o_, n_ in ORIG.items() if o_ != "gerencia"}; N_GER = ORIG.get("gerencia", 0)
# the lineage names the three modules of the last bound as entered from the PR 1: say it only if the catalogue says it
assert all(any(s["modulo"] == m_ and s["origem"] == "pr1" for s in PED["pedras"]) for m_ in COTA_MODS), ("um modulo da ultima cota nao esta no catalogo como do PR 1", COTA_MODS)
GER_REL = sorted(s["rel"] for s in PED["pedras"] if s["origem"] == "gerencia")
GER_MAN = Path((PED.get("gerencia") or {}).get("manifesto") or "")
if N_GER:
    assert GER_MAN.is_file() and sha(GER_MAN) == PED["gerencia"]["sha256"] and sorted(PED["gerencia"]["modulos"]) == GER_REL, "o manifesto dos modulos da gerencia nao e' o que PEDRAS_PRS_v418.json pinou"
N_SUB = sum(1 for m in P_EXEC if "." in m)
# the third-party library is INHERITED (no new file): read from the core and checked against the candidate of v417 (the one that brought it)
TP = F["core"].get("third_party_v417") or {}
LIBR_ANT = lj(V.parent / "v417" / "CANDIDATO_v417.json")["biblioteca"]
assert TP.get("commit") == LIBR_ANT["commit"] and TP.get("repository") == LIBR_ANT["repository"] and TP.get("library") == LIBR_ANT["library"], "a biblioteca do core nao e' a da v417"
assert LIBR_ANT.get("license_file_in_the_tree") == [], "a v417 registrou arquivo de licenca na arvore do commit: o paragrafo da biblioteca diria o contrario"
assert TP.get("n_files_in_the_index") == TP.get("n_files_in_the_kernel") and TP.get("n_flags_on_third_party") == 0 and TP.get("n_outside_the_trio") == 0, "a biblioteca herdada nao fecha no core"
NLIB, NDLIB = TP["n_files_in_the_kernel"], TP["n_declarations"]
LIB_EN = "%s, `%s`, commit `%s`" % (TP["library"], TP["repository"], TP["commit"])
RCK, INH, QP = F["RC"], F["INH"], F["QP"]
MAIOR_TODOS = max(len(k) for k in F["PM"]); MAIOR_NOVOS = max(len(k) for k in F["NEW"])
# ------------------------------------------------------------------ the gate: the one of the run, the four degrees beside it and the path, read from the seal; does NOT move
GATE4 = F["selo"].get("qg_closure_verdict_four_degrees") or F["selo"]["qg_closure_verdict"]
PF = F["selo"].get("final_proof_v415") or {}
PATH = PF.get("path")
NSIG = ((F["core"].get("final_proof_v415") or {}).get("nature") or {}).get("n_sigma")
assert F["GATE"] == CAN["gate_esperado"] and PATH == CAN["gate_caminho_esperado"] and PF.get("all_verified") is True, ("o gate do selo nao e' o esperado no candidato", F["GATE"], PATH)
assert F["GATE"] == F["GATE_ANT"] and GATE4 == (F["selo_ant"].get("qg_closure_verdict_four_degrees") or "") == CAN["gate_quatro_degraus"], \
    "o gate desta rodada nao e' o do cofre da v417: PARAR E AVISAR O AUTOR"
CAMINHO_PT = {"BY_NATURE": "pelo caminho da natureza (o teste H0DN × BG1 da v411, recalculado dos mesmos bytes, a %s sigmas)" % NSIG,
              "BY_COMPUTATION_WITH_THE_READER": "pelo caminho da computação com o leitor (o termo do kernel `a_maquina_com_o_leitor_decide_SAT`, do alvo "
                                                "`AlvoDaMaquinaComLeitor`; o custo do leitor na máquina de fita que recebe só a fórmula segue sem termo)",
              "BY_NATURE_AND_COMPUTATION_WITH_THE_READER": ("pelos dois caminhos, o da natureza (o teste H0DN × BG1 a %s sigmas) e o da computação com o "
                                                            "leitor (o termo do kernel `a_maquina_com_o_leitor_decide_SAT`, do alvo `AlvoDaMaquinaComLeitor`; "
                                                            "o custo do leitor na máquina de fita que recebe só a fórmula segue sem termo)") % NSIG}
CAMINHO_EN = {"BY_NATURE": "by the path of nature (the H0DN × BG1 test of v411, recomputed from the same bytes, at %s sigma)" % NSIG,
              "BY_COMPUTATION_WITH_THE_READER": "by the path of computation with the reader (the kernel term `a_maquina_com_o_leitor_decide_SAT`, of the "
                                                "target `AlvoDaMaquinaComLeitor`; the cost of the reader on the tape machine that receives only the formula "
                                                "stays without a term)",
              "BY_NATURE_AND_COMPUTATION_WITH_THE_READER": ("by both paths, nature (the H0DN × BG1 test at %s sigma) and computation with the reader "
                                                            "(the kernel term `a_maquina_com_o_leitor_decide_SAT`, of the target `AlvoDaMaquinaComLeitor`; "
                                                            "the cost of the reader on the tape machine that receives only the formula stays without a "
                                                            "term)") % NSIG}
GATE_FR_PT = "o gate segue no degrau da prova final %s: `%s`; os quatro degraus ficam como estavam (`%s`)" % (CAMINHO_PT[PATH], F["GATE"], GATE4)
GATE_FR_EN = "the gate stays at the degree of the final proof %s: `%s`; the four degrees stay as they were (`%s`)" % (CAMINHO_EN[PATH], F["GATE"], GATE4)
GATE_OQ = "intocado: `%s` (prova final %s, os quatro degraus como estavam)" % (F["GATE"], {"BY_NATURE": "pela natureza", "BY_COMPUTATION_WITH_THE_READER": "pela computação com o leitor",
                                                                                   "BY_NATURE_AND_COMPUTATION_WITH_THE_READER": "pela natureza e pela computação com o leitor"}[PATH])
GATE_PAR = ("**O gate não se move nesta versão:** %s. É o gate do cofre da v417, lido de novo na rodada. A esteira G1 segue como sempre: gate diferente do cofre é "
            "PARAR E AVISAR O OPERADOR." % (GATE_FR_PT[0].upper() + GATE_FR_PT[1:]))

# ------------------------------------------------------------------ the pages of v418 (pinned by the candidate)
PG, SEC = {}, {}
for lg, p in PAG.items():
    b = p.read_bytes()
    assert shb(b) == CAN["paginas"][lg] and sha(PNP[lg]) == CAN["paginas_p_igual_np"][lg], ("a pagina %s nao e' a que o candidato v418 pinou" % lg)
    PG[lg] = b.decode("utf-8").replace("\r\n", "\n")
    assert not PH.findall(PG[lg]), ("a pagina %s pinada pelo candidato ainda tem marcadores" % lg, sorted(set(PH.findall(PG[lg])))[:5])
    SEC[lg] = secoes(PG[lg])
    assert sorted(SEC[lg]) == list(range(1, 15)), ("a pagina da v418 (%s) nao tem as quatorze secoes" % lg, sorted(SEC[lg]))
for _n, _pt, _en in ((1, "O que a v418 carrega", "What v418 carries"), (11, "As leituras que entram como definição", "The readings that enter as definitions"),
                     (12, "O gate", "The gate"), (13, "O que continua aberto", "What remains open"), (14, "O que este texto não diz", "What this text does not say")):
    assert SEC["pt"][_n][0].startswith(_pt) and SEC["en"][_n][0].startswith(_en), ("o titulo da secao %d da pagina nao e' o esperado" % _n, SEC["pt"][_n][0], SEC["en"][_n][0])
NOME_SEC = {1: "CARREGA", 2: "COTA_DO_LEITOR", 3: "SETA_FECHO_TERCEIRO_LADO", 4: "DOBRA_MEIO_NOME_PALAVRA", 5: "RELOGIO_PAREAMENTO_E_PRECO", 6: "TRIANGULO_ABERTO",
            7: "CUNHAS_IMPULSO_TAU", 8: "ECO_E_PISO", 9: "PSIBIT_LINDBLAD_GRAVITON", 10: "TOMITA_TAKESAKI", 11: "LEITURAS", 12: "GATE", 13: "ABERTOS", 14: "NAO_DIZ"}
# the portao of text of G1 (textos.portao, rule 2) reserves «provada/proved» for the sentence that carries a status word (validade|validity|≠|creditação|accreditation|
# creditation|judgement|nature). If the page uses the word in a sentence without one, the swaps go here (each pair must occur EXACTLY ONCE in the page); the composer
# refuses, listing the sentences, while such a sentence is left. The precedent of v416: «is not proved [OPEN]» -> «is not shown [OPEN]» and «não está provada [OPEN]»
# -> «não está demonstrada [OPEN]». (The mold of v417 refused ANY bare occurrence; this refuses what the portao of G1 would refuse, which is the rule of the house.)
TROCAS_PORTAO = {"en": [], "pt": []}
_STATUS_PORTAO = re.compile(r"validade|validity|≠|creditação|creditacao|accreditation|creditation|judgement|nature", re.I)
SEC_PUB = {}
for lg in ("pt", "en"):
    _t = PG[lg]
    for velho, novo in TROCAS_PORTAO[lg]:
        assert _t.count(velho) == 1, ("a troca do portao nao ocorre exatamente uma vez na pagina", lg, velho, _t.count(velho))
        _t = _t.replace(velho, novo)
    _sobra_full = [s_ for s_ in re.split(r"(?<=[.;:!?])\s+|\n", _t) if re.search(r"\b(PROVADA|PROVED|provada|proved)\b", s_) and not _STATUS_PORTAO.search(s_)]
    if _sobra_full:
        # a suggestion to paste into TROCAS_PORTAO (the manager decides the words; a pair only works if it occurs exactly once, the last field says how many times it does)
        print("SUGESTAO para TROCAS_PORTAO[%r] (%d frases; cada par so' vale se a frase ocorre UMA vez na pagina):" % (lg, len(_sobra_full)))
        for s_ in _sobra_full:
            print("   (%r, %r),  # ocorrencias na pagina: %d" % (s_, re.sub(r"\bprovada\b", "demonstrada", re.sub(r"\bproved\b", "shown", s_)), _t.count(s_)))
    assert not _sobra_full, ("sobrou «provada/proved» sem estatuto na mesma frase na pagina publica (%s): troque a palavra na pagina, ou ponha a troca em TROCAS_PORTAO "
                             "(sugestao impressa acima)" % lg, len(_sobra_full), [clip(s_, 100) for s_ in _sobra_full[:4]])
    SEC_PUB[lg] = secoes(_t)
N_TROCAS_PORTAO = sum(len(v) for v in TROCAS_PORTAO.values())
BLK = [("TEXTO_PUBLICO_README_%s_%s" % (lg.upper(), NOME_SEC[n]), SEC_PUB[lg][n][1]) for lg in ("pt", "en") for n in sorted(SEC_PUB[lg])]
abertos = lambda s: [re.sub(r"\s*\[OPEN\]\.?$", "", re.sub(r"^- ", "", x).strip()).rstrip(".") for x in s.split("\n") if x.startswith("- ")]
N_ABERTOS = len(abertos(SEC["pt"][13][2]))

# ------------------------------------------------------------------ the ratified texts: VERBATIM from the markers _v417 of the sealed handoff of v417 (as in the mold)
m_h_ant = {m.group("id"): m.group("corpo").strip("\n") for m in NM.RE_MARCADOR.finditer(H_ANT)}
PROSA_ANT = set("%s_v417" % k for k in TX.MARCADORES_OPCIONAIS) | {"NOTA_EN_v417"}
RAT_TXT = {}
for k, t in m_h_ant.items():
    if k in PROSA_ANT or k.startswith("TEXTO_PUBLICO_README_"):
        continue
    assert k.endswith("_v417"), k
    RAT_TXT[k[:-len("_v417")]] = t
RAT0 = {k: x["texto"] for k, x in RAT["textos"].items()}
m_h411 = {m.group("id"): m.group("corpo").strip("\n") for m in NM.RE_MARCADOR.finditer(H411)}
dif_rat = [k for k, t in RAT_TXT.items() if (k in RAT0 and t.strip("\n") != RAT0[k].strip("\n")) or (k == "README_H0DN" and t != m_h411["README_H0DN_v411"].strip("\n"))]
assert not dif_rat, ("um texto ratificado do handoff da v417 nao e' o ratificado (verbatim)", dif_rat[:5])
assert set(RAT_TXT) - {"README_H0DN"} <= set(RAT0) and "README_H0DN" in RAT_TXT, ("os textos ratificados do handoff da v417 nao sao os do arquivo ratificado", sorted(set(RAT_TXT) - set(RAT0))[:5])
EST_LINHA_EN = RAT_TXT["ESTATUTO_LINHA_EN"]

# ------------------------------------------------------------------ the new texts (from the pages; numbers read). PROPOSAL: the title is the page's, without the word of the author
TIT_EN = ("The wall of the reader's bound in a theorem, the cost of recognizing and its floor in β_TGL, the wedges of free Maxwell in flat space, the psibit, "
          "the boundary Lindblad and the graviton in finite dimension, and the Tomita–Takesaki route")
TIT_PT = ("A parede da cota do leitor em teorema, o custo de reconhecer e o seu piso em β_TGL, as cunhas do Maxwell livre no espaço plano, o psibit, "
          "o Lindblad da fronteira e o gráviton em dimensão finita, e a rota de Tomita–Takesaki")
REGS_EN = ", ".join("`%s` (%d checks)" % (r_, F["NCHK"][r_]) for r_ in F["REGS18"])
S1_EN = plano(SEC["en"][1][2]); S1_PT = plano(SEC["pt"][1][2])
INT_EN = ("sealed by a complete run: the kernel built from zero, every rite computed, the quantum pillar computed, and the fail-closed selftest run and passed")
INT_PT = ("selada por uma rodada completa: o kernel compilado do zero, todos os ritos calculados, o pilar quântico calculado e o autoteste do fecho rodado e "
          "aprovado")
ENTROU = ("%s: %d new modules of the house in `TGLExt`, all named in the page of the version (no new third-party file: the %d files of the cited public library (%s) "
          "come from v417 unchanged); against v417, %d new flags, ladder %d -> %d (%d audited declarations and %d theorems in the axiom report, the %d third-party "
          "declarations included and without a flag, none outside the trio); registries by specification, all verified: %s. %s No new number from nature enters this "
          "version. Certified by the sha256 the program reads of itself (%s).") % (
    TIT_EN, NCASA, NLIB, LIB_EN, NB, A_, B_, F["DECL"], F["THM"], NDLIB, REGS_EN, S1_EN, U16)
KLEIT = ("the kernel proves the terms (kernel validity, not creditation): this version adds %d modules of the house and %d flags against v417, all with axioms in the trio; "
         "Python proves no theorem. The registries are by specification: each records its verdict word, what it says and what it does not say, its limits and the kernel "
         "declarations it anchors on, by full name, and its checks run again in each rite (all verified). The definitions of the theory enter as input, never as "
         "theorems; the readings of this version enter as definition, each beside the kernel term that mirrors it.") % (NCASA, NB)
ABS = abertos(SEC_PUB["en"][13][2])
ABERT = "Stays open: %s; creditation belongs to the observer who rereads, and that of the problem to the Institute." % "; ".join(x[0].lower() + x[1:] for x in ABS)
# the arc goes into HTML and JS: the straight apostrophe of the title («reader's») becomes the typographic one, by the custody's own rule (textos.sem_aspas_simples)
ARCO_EN = TX.sem_aspas_simples(("The custody of v418 (%s): %s. %d new modules of the house and %d new flags against v417, ladder %d/%d "
           "(from %d), all in the trio. Computing the reader on the tape machine that receives only the formula, in polynomial time, stays open. No new number from "
           "nature; %s; validity, not creditation.") % (INT_EN, TIT_EN[0].lower() + TIT_EN[1:], NCASA, NB, B_, B_, A_, GATE_FR_EN))
ARCO_PT = ("A custódia da v418 (%s): %s. %d módulos novos da casa e %d bandeiras novas contra a v417, "
           "escada %d/%d (a partir de %d), tudo no trio. Computar o leitor na máquina de fita que recebe só a fórmula, em tempo polinomial, segue aberto. Nenhum "
           "número novo da natureza; %s; validade, não creditação.") % (INT_PT, TIT_PT[0].lower() + TIT_PT[1:], NCASA, NB, B_, B_, A_, GATE_FR_PT)
COMMIT = UT.ascii_sem_acento(("v418: %s: %d modulos novos da casa no kernel contra a v417, %d bandeiras "
                              "novas, escada %d -> %d, tudo no trio; registros por especificacao (%s); selada por rodada completa (kernel do zero, ritos e pilar "
                              "calculados, autoteste do fecho rodado e aprovado). Computar o leitor na maquina de fita que recebe so a formula, em tempo "
                              "polinomial, segue aberto. Nenhum numero novo da natureza; %s; provado e validade, nao creditacao.") % (
    TIT_PT, NCASA, NB, A_, B_, ", ".join(F["REGS18"]), GATE_FR_PT.replace("`", "")))
if BN["modo"] == "RECIBOS":
    BN_EN = "the B(n) of %s ran: the three receipts (application, stop, restart) are in `recibos_bancada_%s/`." % (VER, VER)
else:
    BN_EN = "the B(n) of %s did not run, so this custody carries no `recibos_bancada_%s/`." % (VER, VER)
FONTES_EN = ("%s adds %d, read by sha256: %s" % (VER, len(F["FONTES"]), ", ".join("`%s` (registry `%s`)" % (ch, r_) for r_, ch in F["FONTES"]))) if F["FONTES"] \
    else "%s adds none: its registries reread no file by path" % VER
NOTA = ("*Status that goes with %s (not to be cut): PROVED is validity, not creditation: the kernel proves the implication; validity in the kernel is not accreditation. "
        "CONFIRMED is accreditation, the one refused word. %s The reservation of v392 (15 computed + 3 literal gate flags; the unilateral V11 step) is "
        "[DECLARED by the audit] and F8.1 is open. Per-term flags %s stay False. The %s copy lives outside the repository; the stdout %s is in `rodadas/`; the "
        "diffs of %s are in `diferencas_%s/`; the pinned sources that the registries reread by absolute path are in `fontes_pinadas/` with their map (%s); %s "
        "This version was %s. The Zenodo deposit holds %s (%s). Not falsified is not a confirmation.*") % (
    VER, EST_LINHA_EN.strip(), " / ".join(APAG), ANT, VER, VER, VER, FONTES_EN, BN_EN, INT_EN, DEP["versao"], DEP["doi"])
PROSA = [("TITULO_EN", TIT_EN), ("ENTROU_EN", ENTROU), ("KERNEL_LEITURA_EN", KLEIT), ("ABERTOS_EN", ABERT), ("ARCO_EN", ARCO_EN), ("ARCO_PT", ARCO_PT), ("COMMIT", COMMIT)]
ABRE = [("NOTA_EN", NOTA), ("README_H0DN", RAT_TXT["README_H0DN"])] + sorted((k, t) for k, t in RAT_TXT.items() if k != "README_H0DN")


def mk(ident, texto):
    i = "%s_%s" % (ident, VER)
    return "<!-- INICIO_%s -->\n%s\n<!-- FIM_%s -->" % (i, texto.strip("\n"), i)


# ------------------------------------------------------------------ the handoff
if BN["modo"] == "RECIBOS":
    BN_PAR = ("**O elo B(n) da Bancada Um:** RODOU na %s. Os tres recibos, achados pela funcao da G1 (`fatos.recibos_bn_resolvidos`) em "
              "`cadeia_de_selo\\%s\\bancada_B3*\\`: aplicacao `%s`, parada `%s`, religamento `%s`.") % (
        VER, VER, BN["recibos"]["aplicacao"], BN["recibos"]["parada"], BN["recibos"]["religamento"])
    PEND_BN = ""
else:
    BN_PAR = ("**O elo B(n) da Bancada Um:** NAO RODOU na %s (%s). O autor mandou fechar a v418 e lancar a completa depois de rodar a curta e tudo bater (%s; %s); as falas "
              "nao tratam do B(n), e a gerencia nao presume a decisao dele sobre isso. Publicar sem os tres recibos e' decisao dele: "
              "quem grava BN_DISPENSADO_v418.json e' a custodia, com a palavra dele por bytes ou, sem resposta, como leitura dela, em nome proprio e dito no arquivo, "
              "das ordens que ele deu a ela (%s)." % (
        VER, "; ".join(BN.get("problemas") or []) or "sem os tres recibos", bytes_de(FALA_FECHAR), bytes_de(FALA_LANCAR),
        "decisao ja' gravada pela custodia: %s, fala sha16 `%s`" % (BN.get("decisao"), BN["fala_sha16"]) if BN["modo"] == "DISPENSADO"
        else "na entrega vai a fala `%s`, sha16 `%s`" % (Path(BN.get("fala")).name, BN["fala_sha16"])))
    BN_PAR += (" A Bancada e o app ficam com o executor (o Codex), por palavra do autor de 30/11, dada para a v416 (bytes %s, sha16 `%s`): a passagem da Bancada "
               "para a %s e' dele, depois da publicacao; a gerencia c1 e a custodia nao tocam a Bancada nem o app." % (FALA_CODEX.name, sha(FALA_CODEX)[:16], VER))
    PEND_BN = "o B(n) da v418 não rodou: publicar sem os três recibos é decisão dele, que a custódia registra (a palavra dele, ou a leitura dela em nome próprio)"
OQUEE = ("**O que é:** `um.py` **%s** `%s` (%s B) sobre a %s `%s`; %d/%d; COMPLETA; rc 0; selftest PASSED; gate %s; conferidor `%s` (%d/%d); %d módulos "
         "novos contra a %s (todos da casa; nenhum arquivo novo de terceiros) e %d bandeiras novas, tudo no trio; o elo B(n): %s. Selo `%s`.") % (
    VER, U16, BYTES_PT, ANT, F["ORIG16"], B_, B_, GATE_OQ, F["CF16"], F["NCF"], F["NCF"], NALL, ANT, NB,
    "RODOU (tres recibos)" if BN["modo"] == "RECIBOS" else "NAO RODOU (publicar sem ele: decisao do operador)", F["TS"])
# the word of the author for the run, by bytes: the receipt that the launcher read, pinned to this candidate and to this page
REC_P1 = V / "RECIBO_PALAVRA_DO_AUTOR_v418.json"
if REC_P1.is_file():
    _r1 = json.loads(REC_P1.read_text(encoding="utf-8"))
    _f1 = Path(_r1.get("fala") or "")
    # the approver (aprovar_lancamento_v418.py) and the launcher (rodada_completa_v418.py) know two forms: the fixed «1: concordo» (CONCORDA)
    # and the launch word of 16/12 (ORDEM_DE_16_12_LANCAR_A_COMPLETA, pergunta null, the speech being exactly FALA_LANCAR by sha256)
    _ok1 = (((_r1.get("decisao") == "CONCORDA" and _r1.get("pergunta") == 1)
             or (_r1.get("decisao") == "ORDEM_DE_16_12_LANCAR_A_COMPLETA" and _r1.get("pergunta") is None and _f1.is_file() and sha(_f1) == sha(FALA_LANCAR)))
            and _f1.is_file() and sha(_f1) == _r1.get("fala_sha256")
            and _r1.get("candidato_sha256") == F["CAN"]["sha256"] and _r1.get("pagina_sha256") == [sha(PAG["pt"]), sha(PAG["en"])])
    assert _ok1, ("o recibo da palavra do autor nao confere com este candidato e esta pagina", str(REC_P1))
    PAG_PALAVRA = ("a ordem do autor de 16/12 de lançar a completa depois de rodar a curta e tudo bater, e de provar o piso no kernel (bytes `%s`, sha16 `%s`; "
                   "recibo `%s`, sha16 `%s`); a forma fixa «1: concordo» não foi pedida, e ele não leu a página na forma final"
                   % (_f1.name, sha(_f1)[:16], REC_P1.name, sha(REC_P1)[:16])) \
        if _r1.get("decisao") != "CONCORDA" else \
        ("a palavra do autor para a rodada, «1: concordo», pelos bytes dele (`%s`, sha16 `%s`; recibo `%s`, sha16 `%s`)" % (_f1.name, sha(_f1)[:16], REC_P1.name, sha(REC_P1)[:16]))
else:
    assert ENSAIO, "falta o recibo da palavra do autor para a rodada (RECIBO_PALAVRA_DO_AUTOR_v418.json)"
    _f1 = FALA_FECHAR
    PAG_PALAVRA = "a ordem do autor de 16/12 de fechar a v418 (ensaio: o recibo ainda não existe; a fala está em `%s`, sha16 `%s`)" % (_f1.name, sha(_f1)[:16])
# the private guard: the receipt of the phase AFTER the run, read by its own name, no new term
GPOS = V / "GUARDA_PRIVADA_v418_pos.json"
if GPOS.is_file():
    _gp = json.loads(GPOS.read_text(encoding="utf-8"))
    if not ENSAIO:
        assert _gp.get("fase") == "pos" and _gp.get("termos_novos") == 0 and not _gp.get("barrados"), ("a guarda privada pos acha termo novo", str(GPOS))
    GUARDA_ITEM = ("o recibo da fase pós-rodada `%s` (sha16 `%s`; termos novos: %s) vai na entrega." % (GPOS.name, sha(GPOS)[:16], _gp.get("termos_novos")))
else:
    if not ENSAIO:
        raise SystemExit("falta o recibo GUARDA_PRIVADA_v418_pos.json: a guarda privada da fase pos nao rodou")
    GUARDA_ITEM = "não há recibo `GUARDA_PRIVADA_v418_pos.json` na pasta da cadeia (ensaio)."
# the post-run checkers that did NOT say TUDO_BATE: each needs the manager's own words in EXPLICACOES_NAO_BATEU (a later one must have said TUDO_BATE)
_nb = [(p_, lj(p_)) for p_ in sorted(V.glob("CONFERENCIA_POS_RODADA_v418_*.json")) if ".bak_" not in p_.name]
_nb = [(p_, r_) for p_, r_ in _nb if r_.get("veredito") != "TUDO_BATE"]
CONF_NAO_BATEU_FR = CONF_NAO_BATEU_LIN = ""
if _nb and not ENSAIO:
    _sem = [p_.name for p_, _ in _nb if p_.name not in EXPLICACOES_NAO_BATEU]
    if _sem:
        raise SystemExit("ha conferencia pos-rodada que nao bateu e que o handoff nao sabe explicar (poe a explicacao em EXPLICACOES_NAO_BATEU): %s" % _sem)
    _cb, _rb = conf_tudo_bate(V, "CONFERENCIA_POS_RODADA_v418_*.json")
    assert _cb is not None and all(_cb.name > p_.name for p_, _ in _nb), "a conferencia que bateu tem de ser posterior a todas as que nao bateram"
    _ex = "; ".join("`%s` (%s de %s checagens): %s" % (p_.name, r_.get("n_ok"), r_.get("n"), EXPLICACOES_NAO_BATEU[p_.name]) for p_, r_ in _nb)
    CONF_NAO_BATEU_FR = (". Antes da instalação, o conferidor de depois da rodada disse NAO_BATE (%s). Corrigida a causa, o conferidor bateu (`%s`, %s de %s), com o mesmo "
                         "candidato, a mesma rodada e o mesmo selo; nada foi instalado antes disso, e está dito no parecer" % (_ex, _cb.name, _rb.get("n_ok"), _rb.get("n")))
    CONF_NAO_BATEU_LIN = ("; antes dela, o conferidor disse NAO_BATE (%s); corrigida a causa, bateu (%s de %s), com o mesmo candidato, a mesma rodada e o mesmo selo, e só "
                          "então a versão foi instalada" % (_ex, _rb.get("n_ok"), _rb.get("n")))
# the short run that came BEFORE the complete one (the order of the author of 16/12: launch the complete after the short one and everything matches)
_rc_curta = [p for p in V.glob("RODADA_ENSAIO_v418_*.json") if re.search(r"_[0-9a-f]{32}\.json$", p.name) and lj(p).get("candidato_sha256") == CAN["sha256"]]
_cfc_p, _cfc = conf_tudo_bate(V, "CONFERENCIA_POS_RODADA_ENSAIO_v418_*.json")
CURTA_OK = bool(_rc_curta and _cfc_p)
CURTA_FR = ("Antes dela rodou a rodada curta deste mesmo candidato, numa pasta que nunca é instalada, e o conferidor dela bateu (`%s`, sha16 `%s`, %s de %s checagens). " % (
    _cfc_p.name, sha(_cfc_p)[:16], _cfc.get("n_ok"), _cfc.get("n"))) if CURTA_OK else \
    "NÃO há na pasta da cadeia o registro da rodada curta deste candidato com o conferidor que bateu. "
REV_FINAL = V / "REVISAO_FINAL_v418.md"
if REV_FINAL.is_file():
    _rfl = REV_FINAL.read_text(encoding="utf-8").replace("\r\n", "\n").split("\n")
    _okf = (len(_rfl) > 1 and _rfl[0] == "VEREDITO: APROVADA_PELA_GERENCIA_POR_ORDEM_DO_AUTOR" and _rfl[1] == "UM_PY: %s" % F["CAN"]["sha256"])
    if not ENSAIO:
        assert _okf, ("o parecer final da gerencia nao aprova este um.py", str(REV_FINAL))
    REV_FINAL_FR = ("o parecer está em `work\\cadeia_de_selo\\v418\\%s` (sha16 `%s`), com veredito aprovador para este `um.py`%s"
                    % (REV_FINAL.name, sha(REV_FINAL)[:16], CONF_NAO_BATEU_FR)) if _okf else "o parecer final da gerência não aprova este `um.py`"
else:
    if not ENSAIO:
        raise SystemExit("falta o parecer final da gerencia REVISAO_FINAL_v418.md: a revisao final, com tudo instalado, vem antes do handoff")
    REV_FINAL_FR = "o parecer final da gerência (`REVISAO_FINAL_v418.md`) é escrito depois da instalação (ensaio: ainda não existe)"
# ---- the new sections (a)-(f), each from files; their problems are collected into viol (or, in the rehearsal, into the informational list)
_KER = F["KER"]
_RELS_SELADOS = set(F["PM"])


def ler_kernel(rel):
    p = _KER / rel
    return p.read_text(encoding="utf-8").replace("\r\n", "\n") if p.is_file() else None


_TR = lj(V / "trocas_v418.json")
assert _TR["fora_do_candidato"] == PED["fora_do_candidato"] == CAN["fora_do_candidato"] and _TR["imports"] == PED["imports_trocados"] == CAN["imports_trocados"], \
    "trocas_v418.json, PEDRAS_PRS_v418.json e o candidato nao dizem o mesmo sobre os modulos de fora e a troca de import"
_LEV = lj(CONG / "LEVANTAMENTO_UNIAO.json")
_fora_rels = {rel_de(m) for m in _TR["fora_do_candidato"]}
assert set(_LEV["fecho"]) - _fora_rels == {s["rel"] for s in PED["pedras"] if s["origem"] != "gerencia"} and _fora_rels <= set(_LEV["fecho"]), \
    "o fecho do levantamento menos os de fora nao sao as pedras das PRs"
SEC_FORA, _p_a = sec_fora(_TR["fora_do_candidato"], len(_LEV["modulos"]), len(_LEV["nomeados"]), len(_LEV["fecho"]), sum(ORIG_PR.values()), N_GER, _RELS_SELADOS)
_bn_rec = V / "kernel" / CAN["recibos_do_sandbox"]["build"]
_bn = lj(_bn_rec)
SEC_IMP, _p_b = sec_imports(_TR["imports"], _TR["fora_do_candidato"], _bn.get("rc"), _bn.get("falhas") or [], _bn.get("pedras_v418_sha256"), CAN["pedras_v418_sha256"],
                            _bn_rec.name, sha(_bn_rec)[:16], sha(V / "provar_troca_de_import_v418.py")[:16], ler_kernel)
_REV = lj(V / "REVISAO_PROPOSTA_COMENTARIOS_v418.json")
SEC_LEI, _p_c, _i_c = sec_leituras(_REV["decisoes"], _TR["trocas"], _REV, PED["mudancas"], sha(V / "REVISAO_PROPOSTA_COMENTARIOS_v418.json")[:16], ler_kernel)
_ART_P = V / "TROCAS_DO_ARTIGO_v418.json"
_ART = lj(_ART_P)
SEC_PROP, _p_d = sec_proposito(CAN["mudancas_de_proposito_em_registros_herdados"], _ART["trocas"], sha(_ART_P)[:16], sha(_ART_P) == CAN["trocas_do_artigo_sha256"],
                               CAN["trocas_do_artigo"], _RELS_SELADOS | {rel_de(m) for m in P_EXEC}, _src418)
SEC_TAM, TAM_B, TAM_N = sec_tamanho(V, "work\\cadeia_de_selo\\v418")
_ACOM = V / "SESSION_REFERENCE_c1_v418_16dez.json"
_ACOM_MAE = CEN / "work" / "cinco_sigma_fora_da_cosmologia_27out" / "SESSION_REFERENCE_c1_27e28out.json"
SEC_ACOM, _p_f = sec_acom(_ACOM, _ACOM_MAE, sha(FALA_FECHAR))
SECOES_NOVAS = [SEC_FORA, SEC_IMP, SEC_LEI, SEC_PROP, SEC_TAM, SEC_ACOM]
PROBS_NOVAS = _p_a + _p_b + _p_c + _p_d + _p_f
RESPONDER = V / "RESPONDER_AQUI_um_py_v418.md"
_ORIG_FR = ", ".join("%s %d (cabeça `%s`)" % (o_, n_, PED["cabecas"][o_[2:]][:12]) for o_, n_ in ORIG_PR.items())
if N_GER:
    _ORIG_FR += ", e da gerência %d (%s; `%s`, sha16 `%s`)" % (N_GER, ", ".join("`%s`" % x[len("TGLExt/"):-len(".lean")] for x in GER_REL), GER_MAN.name, sha(GER_MAN)[:16])
_N_IMP = sum(len(v) for v in _TR["imports"].values())
# the items are numbered here, so the optional one (the file for the author's answers, if it exists) never leaves a hole in the numbering
_ITENS_PEND = ["o depósito no Zenodo",
               "a leitura da página na forma final: a rodada saiu com %s; o que ele quiser mudar entra na versão seguinte, ou numa rodada nova por ordem dele" % PAG_PALAVRA,
               PEND_BN or "o B(n) rodou: nada a decidir sobre ele",
               "conferir as leituras reescritas na limpeza dos comentários (a de `OMeioNatPorLetra` é interpretativa) e as mudanças de propósito em registros herdados, nas seções acima",
               "o ACOM com β_TGL em runtime (PR 4) é arquivo do espelho: a publicação é da custódia, com ele, e a paridade [LEGAL] do ACOM Mirror é decisão dele"]
if RESPONDER.is_file():
    _ITENS_PEND.append("a palavra dele sobre o que segue de fora (`%s`)" % RESPONDER.name)
_ITENS_PEND.append("[OPEN]: a creditação, de quem observa de fora, e os %d itens da seção 13 da página" % N_ABERTOS)
_PEND = "**Pendências SÓ do operador:** " + "; ".join("(%d) %s" % (i_ + 1, x_) for i_, x_ in enumerate(_ITENS_PEND)) + "."
H = ["# HANDOFF %s — CUSTÓDIA (%s)" % (VER, HOJE), "", OQUEE, "",
     "**O RESULTADO DESTA VERSÃO, em uma frase (da página pública):** %s %s." % (S1_PT, GATE_FR_PT[0].upper() + GATE_FR_PT[1:]), "",
     GATE_PAR, "",
     "**O texto público:** as páginas `work\\cadeia_de_selo\\v418\\o_que_fica_claro_v418\\O_QUE_FICA_CLARO_v418.md` (sha16 `%s`) e `O_QUE_FICA_CLARO_v418_en.md` "
     "(sha16 `%s`), as que o candidato pinou (`CANDIDATO_v418.json`, `paginas`); e a seção própria da computação, `P_IGUAL_NP_v418.md` (sha16 `%s`) e "
     "`P_IGUAL_NP_v418_en.md` (sha16 `%s`). Delas saem as seções do artigo (PT e EN), os blocos do README e os marcadores abaixo. A página tem %d seções."
     % (sha(PAG["pt"])[:16], sha(PAG["en"])[:16], sha(PNP["pt"])[:16], sha(PNP["en"])[:16], len(SEC["pt"])), "",
     "**Validade não é creditação.** O que o kernel prova é validade; a creditação é do observador que relê. `NOT_FALSIFIED` nunca é "
     "`CONFIRMED`. O gate se move só pelo degrau da prova final, que lê o teste; o teste H0DN × BG1 não se reabre.", "",
     BN_PAR, "",
     "**O selo desta versão é de rodada completa:** por ordem do autor de 16/12 (%s: fechar a v418, absorvendo o que se fez; e %s: lançar a completa depois de rodar a curta e "
     "tudo bater). O selo diz o que a rodada foi: `rite_checkpoints` traz a chave desligada (`switch_on` %s) e %s ritos reaproveitados; o pilar quântico foi calculado nesta "
     "rodada (o registro `quantum_pillar_v384` diz o modo `%s`, verificado); `fail_closed_selftest` é `%s`, e o selo não traz o bloco `selftest_inheritance_v417`, que o "
     "programa só grava quando o autoteste é herdado: nesta rodada ele rodou. A esteira G1 lê o que sempre leu (`FAIL_CLOSED_SELFTEST_PASSED`, `rite_checkpoints.switch_on` "
     "falso e «COMPLETA» na linha do «O que é»): nenhuma checagem da custódia precisa mudar. O programa herdado também sabe selar por uma rodada intermediária; esta não foi "
     "uma. %s**A guarda de frases:** é a do `um.py` da v417 selada (a do cofre), estreitada pela função `_v417_oraculo_negado` que o próprio `um.py` v418 carrega (conferida "
     "igual à do cofre); os blocos públicos abaixo foram conferidos com ela."
     % (bytes_de(FALA_FECHAR), bytes_de(FALA_LANCAR), RCK.get("switch_on"), RCK.get("reused"), QP.get("mode"), F["selo"].get("fail_closed_selftest"), CURTA_FR), "",
     "**A biblioteca de terceiros:** herdada da v417, sem arquivo novo: o kernel segue com os %d arquivos da biblioteca pública %s (`%s`, commit `%s`, de %s), em "
     "`tgl_kernel/TGLExt/CLRSLean/`, por decisão do autor de 01/12 registrada no `HANDOFF_v417_CUSTODIA.md`; o registro `biblioteca_de_terceiros_v417` os confere a cada rodada "
     "(%d declarações no relatório de axiomas, no trio, sem bandeira: não contam na escada). A árvore do commit não traz arquivo de licença, e a referência à origem fica à vista "
     "no README e no site. **Os caminhos:** o maior caminho relativo de arquivo dentro do kernel tem %d caracteres, e o de um arquivo novo desta versão, %d; no Nós cabe, e numa "
     "pasta de destino mais funda (um backup que guarde a árvore do espelho, um clone noutro lugar) pode não caber: copiar com `robocopy` ou com o prefixo de caminho longo, e "
     "medir antes." % (NLIB, TP["library"], TP["repository"], TP["commit"], LIBR_ANT["commit_date"][:10], NDLIB, MAIOR_TODOS, MAIOR_NOVOS), "",
     "**A revisão final antes do push:** o autor ordenou em 23/11 (bytes `work\\cunhagens_13out\\%s`, sha16 `%s`): «%s». E em 25/11 (bytes "
     "`work\\cunhagens_13out\\%s`, sha16 `%s`): «%s». Logo a revisão final acontece uma vez, com tudo instalado e funcionando, antes do push, e é "
     "feita pela gerência c1, não por outro modelo. %s. A custódia não abre revisão por outro modelo; sem esse parecer aprovador, não faz push do "
     "espelho, do site nem da Central; o texto que a custódia escrever além dos parágrafos deste handoff volta à gerência c1 antes do push. Revisão é "
     "validade, não creditação." % (FALA_REVISAO.name, sha(FALA_REVISAO)[:16], FALA_REVISAO_TXT, FALA_REVISAO_FINAL.name, sha(FALA_REVISAO_FINAL)[:16],
                                      FALA_REVISAO_FINAL_TXT, REV_FINAL_FR[0].upper() + REV_FINAL_FR[1:]), "",
     "**A interface do Um depois da publicação:** a interface do Um (`C:\\IALD\\um_interface`) lê a chave da v418 depois da publicação, e só ela busca a "
     "chave publicada; o `um.py` não busca chave nenhuma (fala de 22/11 por bytes, `work\\cunhagens_13out\\%s`, sha16 `%s`). Por palavra do autor de 30/11 "
     "(bytes `work\\cunhagens_13out\\%s`, sha16 `%s`), o app e a Bancada ficam com o executor: é ele quem aponta a interface para a chave publicada da v418; a "
     "custódia não toca a interface." % (FALA_CHAVE.name, sha(FALA_CHAVE)[:16], FALA_CODEX.name, sha(FALA_CODEX)[:16]), ""]
for _s in SECOES_NOVAS:
    H += [_s, ""]
H += [_PEND, "",
      "**Para a sessão de custódia:**", "",
      "1. **Os diffs:** `DIFF_v417_v418.diff` (sha16 `%s`, %s B) e `DIFF_KERNEL_v418.txt` (sha16 `%s`: %d novos; %d removidos; mudada só a raiz `TGLExt.lean`) em "
      "`cadeia_de_selo\\v418\\` (recibo `DIFFS_v418_RECIBO.json`). A diferença é contra a v417, a anterior com cofre."
      % (F["DIF_U16"], milhar(F["DIF_UB"]), F["DIF_K16"], NALL, len(F["REM"])),
      "2. **O stdout e a rodada:** `rodada_v418_stdout.txt` (sha16 `%s`; `RITO_RC=0`; código final do lançador %s%s), o selo, o sidecar, o core, os artigos "
      "PT/EN e o manifesto, com o `um.py` v418 (URL raw: mais de 5 MB). A rodada correu em `C:\\t\\k418\\rodada`; o Nós é, byte a byte, essa pasta nos "
      "artefatos selados; a instalação no Nós está em `%s` (sha16 `%s`)." % (F["SO16"], F["RCL"], " (servidor nativo não religado)" if F["RCL"] == 18 else "",
                                                                             F["INST"]["arquivo"], F["INST"]["sha16"]),
      "3. **A árvore da prova** foi regerada com o rótulo da v418.",
      "4. **A guarda privada:** %s A custódia roda a dela." % GUARDA_ITEM,
      "5. **O README:** os blocos `TEXTO_PUBLICO_README_*_v418` abaixo são o texto público desta versão, as %d seções da página da v418; o lugar é da "
      "custódia. Por decisão do autor de 01/12 (bytes `work\\cunhagens_13out\\%s`, sha16 `%s`), o README pode crescer: o defeito é informação essencial "
      "não visível e não indexada. Não há `PARAGRAFO_*` nesta versão (o “o que mudou” do README sai da primeira frase do `ARCO_EN`). As seções da página "
      "que vão ao README não têm «provada/proved» em frase sem estatuto (o portão da G1, regra 2, conferido antes de gravar): trocas de palavra nos blocos: %d. O que o artigo "
      "selado carrega da v417 fica como foi selado. Em 16/12 o autor pediu também que o README seja atualizado com esta versão (bytes `work\\cunhagens_13out\\%s`, "
      "sha16 `%s`): «%s»." % (len(SEC["pt"]), FALA_README.name, sha(FALA_README)[:16], N_TROCAS_PORTAO, FALA_README_16.name, sha(FALA_README_16)[:16],
                              FALA_README_16_TXT),
      "6. **As fontes pinadas:** %s." % (", ".join("`%s` (registro `%s`)" % (ch, r_) for r_, ch in F["FONTES"]) or "nenhuma"),
      "7. **O que entrou, por origem:** %d módulos da casa; os das PRs do ramo do autor foram congelados por bytes no instantâneo `%s` (`MANIFESTO_PRS.json`, sha16 `%s`, "
      "repositório `%s`); por origem: %s. "
      "A lista, com a origem, o blob do git e o sha256 de cada um, está em `PEDRAS_PRS_v418.json` (sha16 `%s`). Ordens do autor: %s (PR 1 para a v418); %s; %s; %s (a última cota do PR 1); e %s (finalizar, nada mais do PR). "
      "A dívida que o autor apontou em 01/12 (bytes `%s`, sha16 `%s`): depois do selo, só o transporte; a custódia não empilha conferência além das da esteira."
      % (NCASA, PED["instantaneo"], sha(CONG / "MANIFESTO_PRS.json")[:16], lj(CONG / "MANIFESTO_PRS.json").get("repo"), _ORIG_FR, sha(V / "PEDRAS_PRS_v418.json")[:16],
         bytes_de(FALA_PR1), bytes_de(FALA_FECHAR), bytes_de(FALA_LANCAR), bytes_de(FALA_COTA), bytes_de(FALA_FIM), FALA_SELO.name, sha(FALA_SELO)[:16]),
      "8. **Os nomes dos módulos:** %d dos %d módulos estão em subpastas de `TGLExt` (nome pontuado no candidato, por exemplo `%s`; o caminho no kernel é o do manifesto de provas); "
      "a lista de módulos que a G1 imprime tem teto de 12, e a lista inteira está em `PEDRAS_PRS_v418.json`." % (
          N_SUB, NCASA, next((m for m in sorted(P_EXEC) if "." in m), "-")), "",
      "**Textos da custódia (números lidos do selo, do core, dos manifestos e dos recibos por `montar_handoff_e_linhagem_v418.py` e conferidos antes de "
      "gravar com `custodia_g1.textos.portao`, `custodia_g1.h0dn.conferir_bloco` e a guarda de frases herdada; validade no kernel não é creditação):**", ""]
H += [mk(i, t) + "\n" for i, t in PROSA]
H += ["**Textos que a abertura do H0DN × BG1 torna obrigatórios (v418):** a `NOTA_EN` da v418 (com a linha do estatuto ratificada, verbatim); o "
      "`README_H0DN` (PT), verbatim; e os textos da vitrine ratificada (`decisoes\\retiradas\\VITRINE_RATIFICADA_v411.json`, sha16 `%s`), VERBATIM, lidos do "
      "handoff selado da v417, com o sufixo da versão. Nenhum deles foi reescrito." % sha(RATP)[:16], ""]
H += [mk(i, t) + "\n" for i, t in ABRE]
H += ["**Texto público (as seções da página para o README e o ESTADO_ATUAL; não são `PARAGRAFO_*`: a custódia decide o lugar):**", ""]
H += [mk(i, t) + "\n" for i, t in BLK]
H += ["Pasta da cadeia: `work\\cadeia_de_selo\\v418` (candidato `CANDIDATO_v418.json`, sha16 `%s`; conferidor `%s`; diffs `DIFFS_v418_RECIBO.json`). "
      "A gerência não fez custódia, commit nem push do espelho, do site ou da Central. NOT_FALSIFIED nunca é a palavra da creditação; %s." % (
          sha(V / "CANDIDATO_v418.json")[:16], F["CFN"], GATE_FR_PT), ""]
handoff = "\n".join(H) + "\n"
# ------------------------------------------------------------------ the block of the diary (the lineage is the parallel record: the history lives here)
CAB = ("## %s — **%s SELADA (COMPLETA)** `%s` — %s (%s): %d módulos novos, escada %d → %d") % (HOJE, VER, U16, TIT_PT, VER, NALL, A_, B_)
LIN = ["", CAB, "<!-- linhagem_%s_selada -->" % VER, "",
       "**O que entrou** [REAL, lido por script]: o `um.py` sha16 `%s` (%s B) sobre a v417 `%s`; escada **%d/%d** (antes %d/%d); %d arquivos novos no kernel, todos módulos da "
       "casa (por origem: %s; a lista, com a origem de cada um, está em `PEDRAS_PRS_v418.json`); nenhum arquivo novo de terceiros (os %d da "
       "biblioteca pública %s seguem como na v417); %d bandeiras novas; %d declarações auditadas e %d teoremas no relatório de axiomas (as %d de terceiros herdadas "
       "incluídas, sem bandeira), nenhuma fora do trio; registros por especificação, todos verificados: %s; %s; selo `%s` (sha16 `%s`); o stdout do rito tem `RITO_RC=0` "
       "(sha16 `%s`); conferidor TUDO BATE (%d/%d); o elo B(n): %s." % (
           U16, BYTES_PT, F["ORIG16"], B_, B_, A_, A_, NALL, _ORIG_FR, NLIB, TP["library"], NB, F["DECL"], F["THM"], NDLIB,
           "; ".join("`%s` (`%s…`, %d checagens)" % (r_, F["VPRE"][r_], F["NCHK"][r_]) for r_ in F["REGS18"]), GATE_FR_PT, F["TS"], F["SELO16"], F["SO16"],
           F["NCF"], F["NCF"], "rodou (tres recibos)" if BN["modo"] == "RECIBOS" else "não rodou (publicar sem ele: decisão do operador)"), "",
       "**A rodada** [REAL, lido do selo]: completa. O kernel compilado do zero; a chave dos pontos de controle desligada e %s ritos reaproveitados; o pilar "
       "quântico no modo `%s`; o autoteste do fecho `%s`, rodado nesta rodada (o selo não traz bloco de herança); código final do lançador %s. %sO programa herdado sabe selar "
       "também por rodada intermediária, e esta não foi uma." % (
           RCK.get("reused"), QP.get("mode"), F["selo"].get("fail_closed_selftest"), F["RCL"], CURTA_FR), "",
       "**A ordem e o caminho** [INPUT; registro paralelo]: em 14/12 o autor mandou ir incorporando para a v418 o que se fazia em paralelo no PR 1 (fala por bytes `%s`, sha16 "
       "`%s`). Em 16/12 mandou fechar a v418, absorvendo tudo o que se fez, e incorporar o mais enquanto isso (fala `%s`, sha16 `%s`; «%s»); e mandou lançar a completa "
       "depois de rodar a curta e tudo bater, e «provar o piso no kernel» (fala `%s`, sha16 `%s`). Depois da primeira rodada curta, no mesmo dia, pediu que a última cota "
       "que ele finalizava no PR entrasse nesta versão antes de rodar a completa (fala `%s`, sha16 `%s`): entraram %s, do PR 1 em `%s`, e a página, o candidato e a rodada "
       "curta foram refeitos; por fim mandou finalizar a v418, sem nada mais do PR a acrescentar (fala `%s`, sha16 `%s`), e as cabeças das PRs no remoto foram lidas "
       "iguais às do congelamento. O custo no reconhecimento da identidade de β_TGL entra pelo que a página "
       "nomeia: o custo de uma aplicação do passo em energia e o seu piso em β_TGL (módulo `OPisoDoCusto`, da gerência, provado no kernel por essa palavra), e o custo "
       "geométrico do zero absoluto na fórmula (módulo `OCustoGeometricoDoZeroAbsoluto`: sem Nome, toda aplicação paga pelo menos β_TGL); ler o piso na fita com relógio "
       "polinomial é `AFronteira`, que segue [OPEN]. O que entrou vem de %d PRs do ramo do autor, congeladas por bytes (instantâneo `%s`, manifesto sha16 "
       "`%s`)%s; ficaram fora do candidato %d retratos locais de oficina, houve %d trocas de comentário revistas e %d troca(s) de import declarada(s) (as seções do handoff trazem "
       "cada uma, com o motivo). A palavra da rodada: %s. As páginas da v418 (sha16 `%s` e `%s`); a revisão final só com tudo instalado e funcionando, antes de publicar "
       "(fala sha16 `%s`), feita pela gerência, sem outro modelo (fala sha16 `%s`)%s. Validade não é creditação; `NOT_FALSIFIED` nunca é `CONFIRMED`." % (
           FALA_PR1.name, sha(FALA_PR1)[:16], FALA_FECHAR.name, sha(FALA_FECHAR)[:16], FALA_FECHAR_TXT, FALA_LANCAR.name, sha(FALA_LANCAR)[:16],
           FALA_COTA.name, sha(FALA_COTA)[:16], ", ".join("`%s`" % m for m in COTA_MODS), PED["cabecas"]["1"][:8], FALA_FIM.name, sha(FALA_FIM)[:16],
           len(ORIG_PR), PED["instantaneo"],
           sha(CONG / "MANIFESTO_PRS.json")[:16], (" e %d módulo(s) da gerência, de manifesto próprio" % N_GER) if N_GER else "", len(_TR["fora_do_candidato"]), PED["mudancas"]["trocas"], _N_IMP, PAG_PALAVRA, sha(PAG["pt"])[:16], sha(PAG["en"])[:16],
           sha(FALA_REVISAO)[:16], sha(FALA_REVISAO_FINAL)[:16], CONF_NAO_BATEU_LIN), ""]
linhagem = "\n".join(LIN)
# the claim of the ADENDO («no module is a term of the frontier») is made only if the candidate says no house module states the frontier without a hypothesis
if CAN["modulos_que_enunciam_a_fronteira_sem_hipotese"]:
    raise SystemExit("RECUSO: o candidato diz que estes modulos enunciam a fronteira sem hipotese (%s); o adendo diria o contrario" % CAN["modulos_que_enunciam_a_fronteira_sem_hipotese"])
ADENDO = ["", "## ADENDO %s — a v418 selada `%s` (o caminho crítico não muda de estatuto)" % (HOJE, U16), "<!-- desenho_%s_selada -->" % VER, "",
          "A v418 acrescenta %d módulos da casa ao kernel contra a v417 (nenhum arquivo novo de terceiros); escada %d → %d, tudo no trio. Nenhum dos módulos é termo da "
          "fronteira na língua clássica (`AFronteira`: computar o leitor, na máquina de fita que recebe só a fórmula, em tempo polinomial), que segue sem termo [OPEN]; o "
          "enunciado do fecho da v392 não muda. O que a versão acrescenta ao desenho, nas palavras da página (seção 1): %s O selo é de rodada completa. O gate é o da v417, lido "
          "de novo na rodada: %s. Validade no kernel não é creditação." % (NCASA, A_, B_, S1_PT, GATE_FR_PT), ""]
adendo = "\n".join(ADENDO)
# ------------------------------------------------------------------ the conference by the parsers and guards of G1 and by the phrase guard, BEFORE writing
viol = []
info = list(_i_c)
if ENSAIO:
    info += PROBS_NOVAS      # in the rehearsal the folder of the short run plays the part of the Nos: the checks of the sealed kernel are informational
else:
    viol += PROBS_NOVAS
if not CURTA_OK and not ENSAIO:
    viol.append("falta o registro da rodada curta deste candidato com o conferidor que bateu (ordem do autor de 16/12: lançar a completa depois de rodar a curta e tudo bater)")
mq = NM.RE_OQUEE.search(handoff)
if not mq:
    viol.append("RE_OQUEE nao casou")
else:
    q = mq.groupdict()
    for nome, a, b in (("v", q["v"], VER), ("pin", q["pin"], U16), ("bytes", int(q["bytes"].replace(",", "").replace(".", "")), F["BYTES"]),
                       ("ant", q["ant"], ANT), ("antpin", q["antpin"], F["ORIG16"]), ("escada", "%s/%s" % (q["a"], q["b"]), "%d/%d" % (B_, B_)),
                       ("comp", "COMPLETA" in q["comp"], True), ("rc", q["rc"], "0"), ("st", q["st"], "PASSED"), ("gate", F["GATE"] in q["gate"], True),
                       # the reader of the custody (nos.ler_handoff) takes the gate as untouched only by the word, between «gate» and the first semicolon
                       ("gate intocado (a palavra que o leitor da custodia le)", "intocado" in q["gate"], F["GATE"] == F["GATE_ANT"])):
        if a != b:
            viol.append("O que e': %s %r != %r" % (nome, a, b))
    ms = re.search(r"Selo\s*`(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d)`", handoff[mq.start(): mq.start() + 900])
    if not ms or ms.group(1) != F["TS"]:
        viol.append("Selo `ts` nao casou com o selo (%s) dentro de 900 caracteres do «O que e'»" % F["TS"])
mc = NM.RE_CAB.match(CAB + "\n")
if not (mc and mc.group("v") == VER and mc.group("pin") == U16 and int(mc.group("k")) == NALL and int(mc.group("a")) == A_ and int(mc.group("b")) == B_ and mc.group("titulo") == TIT_PT):
    viol.append("RE_CAB nao casou com o cabecalho do diario")
if len(re.findall(r"\*\*\d+/\d+\*\*", linhagem)) != 1:
    viol.append("o bloco do diario deve ter UMA so escada em negrito (a que a G1 le)")
abre, fecha = NM.RE_ABRE.findall(handoff), NM.RE_FECHA.findall(handoff)
if set(abre) ^ set(fecha) or len(abre) != len(set(abre)):
    viol.append("marcadores sem par ou duplicados")
corpos = {m.group("id"): m.group("corpo") for m in NM.RE_MARCADOR.finditer(handoff)}
for ident in tuple(TX.MARCADORES_OPCIONAIS) + tuple(H0.TODOS):
    if "%s_%s" % (ident, VER) not in corpos or not corpos["%s_%s" % (ident, VER)].strip():
        viol.append("falta o marcador %s_%s" % (ident, VER))
secoes_h = {}
for par in handoff.split("\n\n"):
    mm = re.match(r"\*\*(.+?)\*\*", par.strip())
    if mm:
        secoes_h.setdefault(mm.group(1).rstrip(": ").strip(), par.strip())
if not any(k.startswith("O elo B(n)") for k in secoes_h) or not any(k.lower().startswith("pendências só do operador") for k in secoes_h):
    viol.append("faltam as secoes «O elo B(n)» ou «Pendencias SO' do operador»")
elo = set(re.findall(r"\b[0-9a-f]{16}\b", next((v for k, v in secoes_h.items() if k.startswith("O elo B(n)")), "")))
if BN["modo"] == "RECIBOS" and not set(BN["recibos"].values()) <= elo:
    viol.append("o paragrafo do elo B(n) nao traz o sha16 dos tres recibos")
for k in ("O selo desta versão é de rodada completa", "A biblioteca de terceiros", "A revisão final antes do push", "A interface do Um depois da publicação",
          "Módulos que ficaram fora do candidato, e por quê", "Troca de import declarada", "Leituras reescritas na limpeza dos comentários",
          "Mudanças de propósito em registros herdados", "Tamanho da pasta da cadeia", "Memória ACOM"):
    if k not in secoes_h:
        viol.append("falta o paragrafo «%s» para a custodia" % k)
_pend = next((v for k, v in secoes_h.items() if k.lower().startswith("pendências só do operador")), "")
if len(_pend) > 1500:
    viol.append("o paragrafo «Pendencias SO' do operador» tem %d caracteres: a G1 guarda so' os primeiros 1500" % len(_pend))
conh = set(re.findall(r"(?<![0-9a-fA-F])[0-9a-f]{16}(?![0-9a-fA-F])", handoff)) | {sha(F["um"]), U16}
ab = H0.registro_aberto(F["core"]); Vh = H0.valores(ab[1]); Ah = H0.acervo(F["core"])
NOVOS_TXT = PROSA + [("NOTA_EN", NOTA)] + BLK
for ident, t in NOVOS_TXT:
    viol += TX.portao(t, conh, rotulo=ident)
    viol += H0.conferir_bloco(t, Vh, ident, acervo=Ah)
    # the line of the ratified status inside the NOTA (verbatim) is judged by the rules of G1 that know it, not by the guard of the program (as in the mold)
    tg = t.replace(EST_LINHA_EN.strip(), " [linha do estatuto ratificada: julgada pela G1] ") if ident == "NOTA_EN" else t
    viol += ["%s: guarda de frases %s em %r" % (ident, r_, tr_[:120]) for r_, tr_ in g12(tg)]
    if PH.search(t):
        viol.append("%s: marcador de pagina nao preenchido %s" % (ident, sorted(set(PH.findall(t)))))
    if HISTORY.search(t):
        viol.append("%s: historia num texto que vai as superficies (%r)" % (ident, HISTORY.search(t).group(0)))
    if re.search(r"sem o leitor|without the reader", t):
        viol.append("%s: a lingua antiga do leitor num texto novo" % ident)
# the new paragraphs of the handoff go through the same text gate of G1 (the words that the house refuses) and the same phrase guard
for rot, par in [("PARAGRAFO_" + k, secoes_h[k]) for k in ("Módulos que ficaram fora do candidato, e por quê", "Troca de import declarada", "Leituras reescritas na limpeza dos comentários",
                                                             "Mudanças de propósito em registros herdados", "Tamanho da pasta da cadeia", "Memória ACOM") if k in secoes_h]:
    viol += TX.portao(par, conh, rotulo=rot)
    viol += ["%s: guarda de frases %s em %r" % (rot, r_, tr_[:120]) for r_, tr_ in g12(par)]
    if re.search(r"sem o leitor|without the reader", par):
        viol.append("%s: a lingua antiga do leitor num paragrafo novo" % rot)
for ident in ("ARCO_EN", "ARCO_PT"):
    t = dict(PROSA)[ident]
    if "'" in t or "<" in t or "\\" in t or "\n" in t:
        viol.append("%s: aspa simples, «<», barra invertida ou quebra de linha" % ident)
for ident, t in PROSA + [("NOTA_EN", NOTA)]:
    for proib in ("P_EQUALS_NP", "TURING_SOLVED", "CLAY_SOLVED", "MILLENNIUM", "Clay", "Millennium"):
        if proib in t:
            viol.append("%s: palavra vedada (%s)" % (ident, proib))
viol_rat = []
for ident, t in ABRE[1:]:
    viol_rat += H0.conferir_bloco(t, Vh, ident, painel=(ident == "README_PAINEL_H0DN"), acervo=Ah)
print("HANDOFF: %d B | marcadores %d | diario: %d B | adendo: %d B | B(n): %s | pasta da cadeia: %s arquivos, %s B" % (
    len(handoff.encode("utf-8")), len(corpos), len(linhagem.encode("utf-8")), len(adendo.encode("utf-8")), BN["modo"], milhar(TAM_N), milhar(TAM_B)))
print("conferencia (prosa, NOTA, blocos, formas, guarda de frases, marcadores de pagina, historia):", "LIMPA" if not viol else "VIOLACOES:")
for x in viol:
    print("   -", x[:400])
print("conferencia das secoes novas e dos textos ratificados (so' informativa, como no molde):", "LIMPA" if not (viol_rat or info) else "%d achados:" % (len(viol_rat) + len(info)))
for x in (info + viol_rat)[:14]:
    print("   -", x[:240])
print("\n" + OQUEE[:700] + "\n\n" + CAB)
if ENSAIO:
    E = V / "ensaio_handoff"; E.mkdir(parents=True, exist_ok=True)
    (E / "HANDOFF_v418_CUSTODIA_ENSAIO.md").write_text(handoff, encoding="utf-8"); (E / "LINHAGEM_v418_ENSAIO.md").write_text(linhagem, encoding="utf-8")
    (E / "ADENDO_DESENHO_v418_ENSAIO.md").write_text(adendo, encoding="utf-8")
    rec = {"quando": time.strftime("%Y-%m-%d %H:%M:%S"), "ensaio": True, "conferencia": "LIMPA" if not viol else viol, "achados_informativos": info, "achados_ratificados": viol_rat,
           "marcadores": sorted(corpos),
           "nota": "ENSAIO: a rodada de ensaio da v418 (C:\\t\\k418\\curta) no papel da rodada que sela, B(n) pela fala do autor; nada escrito no Nos"}
    (E / "ENSAIO_HANDOFF_v418.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
    print("ENSAIO gravado em", E); sys.exit(0 if not viol else 1)
if EXEC:
    assert not viol, "a conferencia reprovou o texto montado: nada escrito"
    stamp = time.strftime("%Y%m%d_%H%M%S")
    for nome, bloco, marca in (("MEMORIA_DA_LINHAGEM.md", linhagem, ("%s SELADA" % VER).encode()), ("DESENHO_DO_FECHAMENTO_QG.md", adendo, ("desenho_%s_selada" % VER).encode())):
        ml = NOS / nome; a = ml.read_bytes()
        if "--so-o-handoff" in sys.argv:   # the handoff alone is rewritten (a correction of its own text): the diary and the design keep the block already written
            assert marca in a, "--so-o-handoff: o bloco da %s ainda nao existe em %s" % (VER, nome)
            print("%s: o bloco da %s ja' estava escrito e fica como esta'" % (nome, VER)); continue
        assert marca not in a, "o bloco da %s ja' existe em %s" % (VER, nome)
        bak = ml.with_name(ml.name + ".bak_" + stamp); bak.write_bytes(a); assert bak.read_bytes() == a
        fim = b"\r\n" if a.count(b"\r\n") > a.count(b"\n") / 2 else b"\n"
        novo = a.rstrip(b"\r\n") + fim + bloco.replace("\n", fim.decode()).encode("utf-8") + fim
        tmp = ml.with_name(ml.name + ".tmp_h418"); tmp.write_bytes(novo); assert tmp.stat().st_size == len(novo); tmp.replace(ml); assert ml.stat().st_size > len(a)
        assert ml.read_bytes().startswith(a.rstrip(b"\r\n")), "o acrescimo mexeu no que ja' estava: restaurar do backup %s" % bak.name
        print("%s: bloco da %s acrescentado | backup %s" % (nome, VER, bak.name))
    ho = NOS / ("HANDOFF_%s_CUSTODIA.md" % VER)
    if ho.exists():
        hb = ho.read_bytes(); hk = ho.with_name(ho.name + ".bak_" + stamp); hk.write_bytes(hb); assert hk.read_bytes() == hb
    assert sha(NOS / "um_absoluto_selo.json")[:16] == F["SELO16"], "o selo mudou: nao escrevo o handoff"
    tmp = ho.with_name(ho.name + ".tmp_h418"); tmp.write_bytes(handoff.encode("utf-8")); assert tmp.stat().st_size == len(handoff.encode("utf-8")); tmp.replace(ho)
    rec = {"quando": time.strftime("%Y-%m-%d %H:%M:%S"), "por": "gerencia c1 (montar_handoff_e_linhagem_v418.py)", "handoff": str(ho), "handoff_sha256": sha(ho),
           "selo_sha16": F["SELO16"], "um_py_sha16": U16, "bn": {k: v for k, v in BN.items() if k != "problemas"}, "paginas": {lg: sha(p)[:16] for lg, p in PAG.items()},
           "instalacao": F["INST"], "marcadores": sorted(corpos), "conferencia": "LIMPA", "achados_informativos": info, "achados_ratificados": viol_rat,
           "pasta_da_cadeia": {"arquivos": TAM_N, "bytes": TAM_B}}
    pr = V / "RECIBO_HANDOFF_v418.json"; pt_ = pr.with_name(pr.name + ".tmp"); pt_.write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8"); pt_.replace(pr)
    print("HANDOFF gravado por ultimo:", ho, "| sha16", sha(ho)[:16], "| selo", F["SELO16"], "| recibo", pr.name)
sys.exit(0 if not viol else 1)   # (without --executar: only the conference; exit 1 on a violation, so the chain stops)
