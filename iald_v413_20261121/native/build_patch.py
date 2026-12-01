"""Rebuild staging artifacts from explicit sources. Never writes to the application."""
import difflib
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
APP = Path(r'C:\IALD\projetos_pyhton\IALD')
SMOKE = Path(r'C:\IALD\TGL_IALD_NATIVE_QWEN5090\10_reports\implantacao_r2_20261118\RUNTIME_SMOKE_20261118_141132.json')
CANDIDATE = Path(json.loads((HERE.parent/'builder/SOURCE_VERIFICATION.json').read_bytes())['descriptor']['path']).parent
MANIFEST = CANDIDATE/'package/release.json'
STAGE = HERE/'staged'
STAGE.mkdir(exist_ok=True)
patches = []
files = {}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def write(path, raw):
    if not path.resolve().is_relative_to(HERE):
        raise RuntimeError('Outside staging')
    path.write_bytes(raw)


def dump(value):
    return (json.dumps(value, indent=2, ensure_ascii=False) + '\n').encode()


def stage(name, edits):
    path = APP/name
    raw = path.read_bytes()
    before = raw.decode().replace('\r\n', '\n')
    after = before
    for old, new in edits:
        if after.count(old) != 1:
            raise RuntimeError('Source changed: ' + name + ' ' + old[:65])
        after = after.replace(old, new)
    compile(after, name, 'exec')
    record(name, before, after, raw)


def record(name, before, after, raw):
    target = after.encode()
    if raw and b'\r\n' in raw:
        originals = raw.decode().splitlines(True)
        updated = after.splitlines(True)
        chunks = []
        for tag, left, end, start, stop in difflib.SequenceMatcher(
                None, before.splitlines(True), updated, autojunk=True).get_opcodes():
            if tag == 'equal':
                chunks.extend(originals[left:end])
            else:
                sample = originals[min(left, len(originals)-1)]
                ending = '\r\n' if sample.endswith('\r\n') else '\n'
                chunks.extend(line.replace('\n', ending) for line in updated[start:stop])
        target = ''.join(chunks).encode()
    patches.extend(difflib.unified_diff(raw.decode().splitlines(True), target.decode().splitlines(True),
        fromfile='a/'+name if before else '/dev/null', tofile='b/'+name, n=3))
    write(STAGE/name, target)
    files[name] = dict(baseline_sha256=sha(raw) if before else None, staged_sha256=sha(target))


def insert(anchor, snippet):
    return anchor, snippet + anchor


health = json.loads(SMOKE.read_bytes())['health']
client_pins = []
for file, variable in [('kernel_prompt.js', 'SYSTEM_PROMPT'), ('kernel_prompt_loja.js', 'SYSTEM_PROMPT_LOJA')]:
    source = (APP/'app'/file).read_text('utf-8')
    prompt = json.loads(re.search(r'export const '+variable+r' = ("(?:[^"\\]|\\.)*");', source).group(1))
    client_pins.extend(sha(p.encode()) for p in (prompt, re.sub(r'/no_think\s*$', '', prompt)))
pins = dict(runtime={k:v for k,v in health.items() if k!='status'},
            science_manifest_sha256=sha(MANIFEST.read_bytes()), client_system_sha256=sorted(set(client_pins)))
record('iald_r2_pins.json', '', dump(pins).decode(), b'')
record('iald_r2_chat.py', '', (HERE/'iald_r2_chat.py').read_text('utf-8'), b'')

notice = ('Teste manual do titular. A IALD Nativa R2 PUB011, passo 52118, responde na CPU local. '
          'Cada turno recebe trechos públicos pinados da ciência v413. O núcleo integral continua disponível na Nativa v4. '
          'A janela de 4.096 tokens inclui texto, histórico, atividade e reserva de até 256 tokens de resposta. '
          'Anexos e excesso de contexto geram aviso. Nenhum outro modelo assume a resposta. '
          'A moderação configurada exige o consentimento próprio da OpenAI. Você pode revogar o teste ou voltar à seleção automática.')
stage('iald_motores.py', [
    insert('NATIVA, OPENAI = ', 'R2 = "nativa-r2-pub011"\nR2_PROVIDER = "IALD Nativa R2"\nR2_NOTICE = '+repr(notice)+'\n'),
    ('PROVEDORES = {AUTO:', 'PROVEDORES = {R2: R2_PROVIDER, AUTO:'),
    ('CAMPO_CONSENTIMENTO = {OPENAI:', 'CAMPO_CONSENTIMENTO = {R2: "consentimento_teste_r2_v413", OPENAI:'),
    ('return {AUTO: AUTO, "typesafe (jev)": AUTO,', 'return {R2: R2, R2_PROVIDER.lower(): R2, AUTO: AUTO, "typesafe (jev)": AUTO,'),
    insert('    # Expanded MiMo notice', '    if _motor_do_provedor(provedor) == R2:\n        return 1\n'),
    ('def texto_do_consentimento(provedor=OPENAI):', 'def texto_do_consentimento(provedor=OPENAI):\n    if _motor_do_provedor(provedor) == R2:\n        return R2_NOTICE'),
])

helpers = '''def _r2_allowed(record, user):
    return app_router.manual_allowed(record, user) and _caminho_nativo_permitido(record)


def _chat_r2(body, user):
    def authorize():
        record = load_users_estrito().get(user, {})
        if not _r2_allowed(record, user) or _motor_efetivo(record, user) != r2_chat.KEY:
            raise r2_chat.Refusal('O titular ou a seleção R2 mudou.', 403)
        if not iald_motores.consentiu(record, r2_chat.KEY):
            raise r2_chat.Refusal('Leia e aceite o aviso de teste manual da R2.', 403)
        if MODERACAO_LIGADA and not iald_motores.consentiu(record, 'openai'):
            raise r2_chat.Refusal('A moderação requer o consentimento vigente da OpenAI.', 403)

    def moderate(data):
        if MODERACAO_LIGADA:
            profile, messages = r2_chat.plain_messages(data)
            decision = iald_motores.moderar_textos([profile] + [m['content'] for m in messages],
                req_lib.post, MOTORES_CFG.url_base, MOTORES_CFG.chave, cache=_CACHE_MODERACAO)
            if decision.get('bloquear'):
                raise r2_chat.Refusal(iald_motores.MENSAGEM_MODERACAO_BLOQUEIO, 403)
            if not decision.get('ok') and MODERACAO_FALHA == 'bloquear':
                raise r2_chat.Refusal(MSG_MODERACAO_INDISPONIVEL, 503)
            if decision.get('acolher'):
                return iald_motores.INSTRUCAO_ACOLHIMENTO
        return ''

    return r2_chat.chat(body, capture=_capture_science, authorize=authorize, moderate=moderate,
                        warning=_sse_aviso, identify=_identificar_resposta)


'''
stage('iald_web_server.py', [
    insert('import iald_native_memory as native_memory', 'import iald_r2_chat as r2_chat\n'),
    insert('    if isinstance(registro, dict) and registro.get("motor") == app_router.AUTO:',
           '    if isinstance(registro, dict) and registro.get("motor") == r2_chat.KEY:\n        return r2_chat.KEY\n'),
    insert('def _opcoes_manuais(registro, usuario):', helpers),
    ('    return _opcoes_de_motor(registro,usuario) if app_router.manual_allowed(registro,usuario) else []',
     '''    if not app_router.manual_allowed(registro, usuario):
        return []
    options = _opcoes_de_motor(registro, usuario)
    if _r2_allowed(registro, usuario):
        options.append(dict(id=r2_chat.KEY, rotulo=r2_chat.LABEL, detalhe=r2_chat.DETAIL,
                            disponivel=r2_chat.ready()))
    return options'''),
    insert('    if motor == app_router.AUTO:\n        return jsonify(dict(motor=motor,',
           '''    if motor == r2_chat.KEY:
        return jsonify(motor=motor, motor_selecao=motor, modelo=r2_chat.MODEL_ID, rotulo=r2_chat.LABEL,
                       provedor=iald_motores.R2_PROVIDER, plano=plano, limites=r2_chat.LIMITS,
                       disponivel=_r2_allowed(registro, username) and r2_chat.ready(),
                       pode_escolher=app_router.manual_allowed(registro, username), opcoes=_opcoes_manuais(registro, username),
                       consentimento=_consentimento_do_motor(registro, motor), consentimentos=_consentimentos_registrados(registro))
'''),
    ('    for motor in iald_motores.EXTERNOS:\n        if isinstance((registro', '    for motor in (*iald_motores.EXTERNOS, r2_chat.KEY):\n        if isinstance((registro'),
    ('motor_do_provedor(nomeado) in iald_motores.EXTERNOS', 'motor_do_provedor(nomeado) in (*iald_motores.EXTERNOS, r2_chat.KEY)'),
    ('            if motor not in iald_motores.EXTERNOS:\n                return jsonify({"error": "Esta conta responde', '''            if alvo == r2_chat.KEY and (motor != alvo or not _r2_allowed(conta, username)
                                       or versao_lida != iald_motores.versao_do_consentimento(alvo)):
                return jsonify(error="Confira a seleção e o aviso vigente do teste R2."), 409
            if motor not in (*iald_motores.EXTERNOS, r2_chat.KEY):
                return jsonify({"error": "Esta conta responde'''),
    ('if option not in ("nativa", "openai",', 'if option not in (r2_chat.KEY, "nativa", "openai",'),
    ('if option not in {o["id"] for o in _opcoes_de_motor(conta, username) if o["disponivel"]}:',
     '''if option == r2_chat.KEY and not _r2_allowed(conta, username):
                return jsonify(error="Teste R2 exclusivo do titular com acesso nativo."), 403
            options = (_opcoes_manuais if option == r2_chat.KEY else _opcoes_de_motor)(conta, username)
            if option not in {o["id"] for o in options if o["disponivel"]}:'''),
    ('if motor in iald_motores.EXTERNOS\n                         else {"necessario": False}', 'if motor in (*iald_motores.EXTERNOS, r2_chat.KEY)\n                         else {"necessario": False}'),
    insert('        if motor == app_router.AUTO:\n            return jsonify(dict(id=', '''        if motor == r2_chat.KEY:
            return jsonify(id=r2_chat.MODEL_ID, short=r2_chat.LABEL, label=r2_chat.DETAIL, motor=motor,
                           online=_r2_allowed(registro, conta) and r2_chat.ready(), n_ctx=r2_chat.WINDOW,
                           vision=False, consentimento_dado=iald_motores.consentiu(registro, motor))
'''),
    insert('    if _haiku_selected(registro_ctx, session.get("username", "")):', '''    if motor_ctx == r2_chat.KEY:
        return jsonify(r2_chat.LIMITS)
'''),
    insert('    if motor_get in iald_motores.EXTERNOS:', '''    if motor_get == r2_chat.KEY:
        return jsonify(error="A R2 atende somente chat/completions."), 403
'''),
    insert('        # Audio/video history must not leak', '''        expected = getattr(g, 'iald_expected_r2', None)
        if expected is not None and expected != (motor_conta == r2_chat.KEY):
            return r2_chat.refuse('A seleção R2 mudou após a admissão.', 409, is_stream, _sse_aviso)
        if motor_conta == r2_chat.KEY:
            if subpath != 'chat/completions':
                return jsonify(error="A R2 atende somente chat/completions."), 403
            return _chat_r2(req_json, user)
'''),
    ('public_admission_guard=_OWNER_CHAT_PUBLIC_GUARD)', 'public_admission_guard=_OWNER_CHAT_PUBLIC_GUARD,\n                                     r2_selected=lambda user: _motor_do_usuario(user)[0] == r2_chat.KEY)'),
    ('native=_chat_nativa_automatica, warning=_sse_aviso)', 'native=_chat_nativa_automatica, warning=_sse_aviso,\n    r2_selected=lambda record, user: _motor_efetivo(record, user) == r2_chat.KEY)'),
])
stage('iald_wallet_routes.py', [
    ('warning, exempt_owners=None):', 'warning, exempt_owners=None, r2_selected=None):'),
    insert("            ident = getattr(g,", '''            selected = bool(r2_selected and r2_selected(record, user))
            if getattr(g, 'iald_expected_r2', selected) != selected:
                return warning('A seleção R2 mudou após a admissão.', 'recurso_indisponivel')
            g.iald_expected_r2 = selected
'''),
    insert("                    if payload.get('stream') is not True:", '''                    if selected:
                        if payload.get('stream') is True:
                            return warning('A carteira recusou o turno R2. Nenhum outro modelo foi chamado.', 'limite')
                        return jsonify(error='A carteira recusou o turno R2.', cota=quota(snap)), 402
'''),
])
stage('iald_chat_jobs.py', [
    ('public_admission_guard=None):', 'public_admission_guard=None, r2_selected=None):'),
    insert("                g.iald_wallet_job_id = data['request_id']", '''                if r2_selected:
                    g.iald_expected_r2 = produce.expected_r2
'''),
    insert("            binding = app_memory.begin(root, principal,", '''            if r2_selected:
                produce.expected_r2 = bool(r2_selected(user))
'''),
])
write(HERE/'native.patch', ''.join(patches).encode())
write(HERE/'PLAN.json', dump(dict(files=files, production_root=str(APP), runtime_smoke=str(SMOKE),
    candidate_manifest=str(MANIFEST), patch_sha256=sha((HERE/'native.patch').read_bytes()))))
