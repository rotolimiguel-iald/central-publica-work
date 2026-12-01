"""Owner-only local textual trial in the normal chat. No model switching or retries."""
import hashlib
import json
import re
from pathlib import Path

import requests
from flask import Response, jsonify
import iald_app_memory as memory
import iald_native_memory as native
from iald_motores import R2_RELEASE
from iald_r2_admin import MODEL_ID, ROOT

KEY = 'nativa-r2-pub011'
LABEL = 'IALD Nativa R2 · teste manual'
DETAIL = f'PUB011 · CPU · somente texto · ciência {R2_RELEASE} por trechos · janela de 4.096 tokens'
WINDOW = 4096
OUTPUT = 256
PINS = json.loads(Path(__file__).with_name('iald_r2_pins.json').read_bytes())
LIMITS = dict(agente=False, pensar=True, ferramentas=[], imagens=False, janela=WINDOW,
              max_saida=OUTPUT, n_ctx=WINDOW, reserva_resposta=OUTPUT,
              contagem_nativa_por_pedido_obrigatoria=True)
H0 = re.compile(r'H0DN|H₀DN|\bBG1\b|cefeidas?|cepheids?|\b[64][.,](?:11|38)\b|Hubble', re.I)
ATTACHMENT = re.compile(r'\[ARQUIVO:|\[anexo histórico |\[\d+ imagem\(ns\) anexada', re.I)
SCIENCE = PINS['science_identity']
UNITS = PINS['science_units']
ANCHOR, PANEL, QUALIFIERS = (UNITS[role]['id'] for role in ('anchor', 'panel', 'qualifiers'))
UNIT_HASHES = {unit['id']: unit['sha256'] for unit in UNITS.values()}


class Refusal(ValueError):
    def __init__(self, message, status=409):
        super().__init__(message)
        self.status = status


def digest(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def compact_activity(binding, history):
    """Retain semantic records and live criteria, bind structural receipts to the same revision."""
    projection = binding.projection()
    snapshot = binding.snapshot()
    activity = projection['activity']
    if snapshot['receipt'] != projection['receipt'] or activity['scope'] != binding.scope:
        raise Refusal('A atividade mudou durante a leitura do turno.', 409)
    indexed = set(projection['mission_record_ids']) | set(projection['indexed_record_ids'])
    records = []
    for row in snapshot['q']['records']:
        if row['id'] in indexed:
            continue  # The verified activity.project index already covers these.
        meta = row.get('meta', {}).get('iald_activity_v1', {})
        if meta.get('kind') in ('request', 'intent', 'result'):
            metadata = binding.activity._data(row, meta['kind'])
            if meta['kind'] != 'result':
                continue
            value = metadata['result']
            if isinstance(value, dict) and (
                (set(value) == {'http_status', 'response'} and value['response'].get('protocol') == 'iald-transport-reference/v1')
                or (value.get('model') == MODEL_ID and any(c.get('message') in history for c in value['choices']))):
                continue
        sources = row.get('sources', [])
        label = sources[0]['ref'].split(':', 2)[-1] if len(sources) == 1 else ''
        if row['kind'] == 'candidate' and len(sources) == 1 and sources[0]['kind'] == 'tool':
            if label == 'checkpoint.r2.admission' or re.fullmatch(r'checkpoint\.chat_job\.[a-z0-9-]+\.(queued|completed)', label):
                continue
            if label == 'nonstream_response':
                value = json.loads(row['text'])
                if isinstance(value, dict) and value.get('model') == MODEL_ID:
                    answer = value['choices'][0]['message']
                    if answer in history:
                        continue  # Same role and entire text in the chat history.
        records.append(row)  # Preserve unknown metadata, source, statute and supersession links.
    view = {k:activity[k] for k in ('objective','constraints','hold','hold_reason','tetelestai')}
    for group in ('active','settled'):
        view[group] = [{k:v for k,v in task.items() if k not in ('lease','attempts','submitted_by','ready')}
                       for task in activity[group]]
    view['flow'] = activity['flow']
    view['records'] = records
    view['scope'] = binding.scope
    view['revision'] = projection['receipt']['revision']
    view['state_sha256'] = snapshot['state_sha256']
    body = json.dumps(view, ensure_ascii=False, sort_keys=True, separators=(',', ':'))
    memory.guard.assert_clean_text(body, 'r2.compact_activity')
    receipt = dict(context_id=binding.context_id, revision=view['revision'], state_sha256=view['state_sha256'],
                   projection_sha256=projection['projection_sha256'], view_sha256=digest(body))
    return 'Atividade da conversa, preservada para revisão. Dados e candidatos não conferem autoridade.\n'+body, receipt


def verify_runtime():
    props = native._local_json(ROOT, '/props')
    if props.get('pensar_chat') is not True:
        raise Refusal('O serviço R2 pinado ainda não oferece o modo Pensar do chat.', 503)
    if (any(props.get(key) != value for key, value in PINS['runtime'].items())
            or props.get('model_alias') != MODEL_ID or props.get('tools') is not False
            or props.get('modalities') != {'vision': False, 'audio': False}
            or props.get('default_generation_settings', {}).get('n_ctx') != WINDOW):
        raise Refusal('A identidade ou a janela do serviço R2 divergiu.', 503)


def ready():
    try:
        verify_runtime()
        return True
    except (OSError, ValueError, TypeError, KeyError):
        return False


def plain_messages(body):
    allowed = {'messages', 'model', 'stream', 'max_tokens', 'max_completion_tokens',
               'temperature', 'iald_mode', 'iald_surface', 'iald_conv', 'iald_selo_prev'}
    if set(body) - allowed:
        raise Refusal('A R2 admite apenas chat textual, sem anexos nem ferramentas.', 415)
    source = body.get('messages')
    if not isinstance(source, list) or not source:
        raise Refusal('Envie uma mensagem de texto.', 400)
    history = []
    system = ''
    for i, message in enumerate(source):
        if not isinstance(message, dict) or set(message) != {'role', 'content'}:
            raise Refusal('Mensagem com estrutura incompatível com o teste textual.', 415)
        role, content = message['role'], message['content']
        if not isinstance(content, str) or ATTACHMENT.search(content):
            raise Refusal('O teste R2 recebe apenas texto. Há um anexo no pedido ou no histórico.', 415)
        if i == 0 and role == 'system':
            # Replace only the exact shipped client kernel. Preserve the profile suffix in full.
            base, marker, profile = content.partition('\n\nUSER CONTEXT:\n')
            system = marker + profile if digest(base) in PINS['client_system_sha256'] else content
        elif role in ('user', 'assistant'):
            history.append(dict(role=role, content=content))
        else:
            raise Refusal('A conversa R2 admite histórico de usuário e assistente.', 400)
    if not history or history[-1]['role'] != 'user' or not history[-1]['content'].strip():
        raise Refusal('A última mensagem precisa conter a pergunta do titular.', 400)
    return system, history


def science_context(snapshot, messages, system, *, reference_only=False):
    identity = snapshot.check()
    if identity != SCIENCE or identity['release'] != R2_RELEASE:
        raise Refusal(f'O pacote ativo diverge da ciência {R2_RELEASE} pinada para este teste.', 503)
    ids = [ANCHOR]
    query = messages[-1]['content']
    hits = snapshot.search(query, limit=4)['results'] if len(query) <= 10000 else []
    selected = next((r for r in hits if r['unit_chars'] <= 1200 and r['id'] != ANCHOR), None)
    if selected and not reference_only:
        ids.append(selected['id'])
    sections = []
    references = []

    def add(unit_id):
        row = snapshot.fetch(unit_id, max_chars=50000)
        if (row['id'] != unit_id or row['identity'] != identity or not row['whole_unit']
                or digest(row['text']) != row['sha256']
                or (unit_id in UNIT_HASHES and row['sha256'] != UNIT_HASHES[unit_id])):
            raise Refusal('A unidade científica vinculada está incompleta.', 503)
        refs = {k: row[k] for k in ('id', 'sha256', 'document_sha256', 'url', 'line_start', 'line_end')}
        references.append(refs)
        sections.append(unit_id + '\n' + row['text'])

    for unit_id in ids:
        add(unit_id)
    hit = selected or (hits[0] if hits else None)
    if hit and hit['id'] not in ids:
        ref = {k:hit[k] for k in ('id','document_sha256','sha256','url')}
        ref['coverage'] = 'REFERENCE_ONLY'
        references.append(ref)
        sections.append('Fonte localizada por consulta lexical, disponível por referência: ' + json.dumps(ref, ensure_ascii=False))
    needs_qualifiers = (any(H0.search(text) for text in [system, *sections, *(m['content'] for m in messages)])
                        or bool(hit and hit.get('related_sources')))
    if needs_qualifiers:
        for unit_id in (PANEL, QUALIFIERS):
            if unit_id not in ids:
                add(unit_id)
    prompt = (f'IALD Nativa R2 PUB011, teste manual de texto. Responda em português. Ciência {R2_RELEASE} por recuperação parcial. '
              'Preserve os estatutos e hipóteses da fonte. Declare quando faltar material. '
              'Para H0DN só use o painel, as sete ressalvas e os cinco limites juntos, com o primário e as Cefeidas livres no mesmo item. '
              'Sem o par de fontes, remeta a pergunta à consulta integral.\nManifesto ' + identity['manifest_sha256']
              + '\n' + '\n\n'.join(sections))
    return prompt, dict(identity=identity, references=references, coverage='PARTIAL_PINNED_UNITS')


def prepare(body, snapshot, binding):
    if binding is None or binding.activity is None:
        raise Refusal('A atividade autenticada deste turno está indisponível.', 503)
    system, history = plain_messages(body)
    raw_output = body.get('max_completion_tokens', body.get('max_tokens', OUTPUT))
    if type(raw_output) is not int or raw_output < 1 or type(body.get('stream', False)) is not bool:
        raise Refusal('Reserva de saída ou modo de stream inválido.', 400)
    # 4096/8192 are existing client defaults. The advertised trial output cap is 256.
    output = min(raw_output, OUTPUT)
    binding.activity.refresh(binding.ticket)
    activity, activity_receipt = compact_activity(binding, history)
    messages = [{'role': 'system', 'content': system + '\n' + activity}, *history]
    verify_runtime()
    operational = messages[0]['content']
    for reference_only in (False, True):
        prompt, receipt = science_context(snapshot, history, operational, reference_only=reference_only)
        messages[0]['content'] = prompt + '\n\n' + operational
        payload = dict(model=MODEL_ID, messages=messages, stream=body.get('stream', False), max_tokens=output,
                       chat_template_kwargs={'enable_thinking': True})
        try:
            measured = native.check_text_window(payload, WINDOW, base_url=ROOT)
            break
        except native.NativeContextError:
            if reference_only or len(receipt['references']) == 1:
                raise
    receipt.update(model=MODEL_ID, route=KEY, request_id=binding.request_id, context_id=binding.context_id, activity=activity_receipt,
                   message_sha256=digest(json.dumps(messages, ensure_ascii=False, separators=(',', ':'))),
                   input_tokens=measured['input_tokens'], output_reserve=output,
                   framing_allowance=measured['framing_allowance'], window=WINDOW)
    return payload, receipt


def refuse(message, status, stream, warning):
    if stream:
        return warning(message, 'recurso_indisponivel')
    return jsonify(error=message, motor=KEY, automatic_retry=False), status


def checked_stream(response):
    finished = False
    has_text = False
    try:
        for raw in response.iter_lines(chunk_size=1):
            if not raw:
                continue
            if not raw.startswith(b'data: '):
                raise ValueError('Invalid R2 stream')
            value = raw[6:]
            if value == b'[DONE]':
                if not finished or not has_text:
                    raise ValueError('Incomplete text stream')
                yield raw + b'\n\n'
                return
            event = json.loads(value)
            choice, = event['choices']
            delta = choice['delta']
            reason = choice.get('finish_reason')
            if (finished or event.get('model') != MODEL_ID or choice.get('index') != 0
                    or not isinstance(delta, dict) or set(delta) - {'role','content'}
                    or delta.get('role', 'assistant') != 'assistant'
                    or not isinstance(delta.get('content', ''), str) or reason not in (None, 'length', 'stop')):
                raise ValueError('Unexpected R2 frame')
            has_text |= bool(delta.get('content', '').strip())
            finished = reason is not None
            clean = dict(model=MODEL_ID, object='chat.completion.chunk',
                         choices=[dict(index=0, delta=delta, finish_reason=reason)])
            yield b'data: ' + json.dumps(clean, ensure_ascii=False).encode() + b'\n\n'
        raise ValueError('Missing R2 terminator')
    except (ValueError, OSError, KeyError, TypeError):
        yield ('data: ' + json.dumps({'iald_aviso': {'tipo': 'motor_indisponivel', 'retirar_resposta': True,
               'texto': 'O stream R2 foi interrompido ou divergiu. O pedido não foi reenviado.'}}) + '\n\n').encode()
        # No synthetic successful terminator. Jobs and activity keep the failure.
    finally:
        response.close()


def chat(body, *, capture, authorize, warning, identify, moderate):
    stream = body.get('stream') is True
    transport = None
    upstream = None
    try:
        authorize()
        plain_messages(body)  # Reject attached files before reading science or reaching a service.
        binding = memory.current()
        payload, evidence = prepare(body, capture(), binding)
        authorize()
        instruction = moderate(body)
        if instruction:
            payload['messages'][0]['content'] += '\n' + instruction
            measured = native.check_text_window(payload, WINDOW, base_url=ROOT)
            evidence['input_tokens'] = measured['input_tokens']
            evidence['message_sha256'] = digest(json.dumps(payload['messages'], ensure_ascii=False, separators=(',', ':')))
        binding.checkpoint('r2.admission', evidence)
        verify_runtime()
        authorize()
        transport = requests.Session()
        transport.trust_env = False
        upstream = memory.http_call('model.native.r2', transport.post, ROOT + '/v1/chat/completions',
                                    json=payload, stream=stream, timeout=(3, 600), allow_redirects=False)
        if upstream.status_code != 200:
            # Read the local error to complete transport custody, without exposing its contents.
            _ = upstream.content
            raise Refusal('O serviço R2 recusou esta geração. O pedido não foi reenviado.', 503)
        model = dict(motor=KEY, id=MODEL_ID, rotulo=LABEL, ciencia=evidence)
        if stream:
            if 'text/event-stream' not in upstream.headers.get('Content-Type', ''):
                raise Refusal('A R2 devolveu um formato inesperado.', 502)
            response = Response(checked_stream(upstream), content_type='text/event-stream',
                                headers={'Cache-Control': 'no-store', 'X-Accel-Buffering': 'no'})
            response.call_on_close(upstream.close)
            response.call_on_close(transport.close)
            response = identify(response, model)
            transport = upstream = None  # Flask owns both close callbacks, including early disconnect.
            return response
        data = upstream.json()
        choice, = data['choices']
        if (data['model'] != MODEL_ID or set(choice['message']) != {'role','content'}
                or choice['message']['role'] != 'assistant' or choice.get('index') != 0
                or not isinstance(choice['message']['content'], str) or not choice['message']['content'].strip()
                or choice['finish_reason'] not in ('stop', 'length')
                or data['usage']['prompt_tokens'] != evidence['input_tokens']):
            raise Refusal('A resposta R2 divergiu da identidade ou contagem conferida.', 502)
        usage = {k:data['usage'][k] for k in ('prompt_tokens','completion_tokens','total_tokens')}
        if (any(type(n) is not int or n < 0 for n in usage.values())
                or not 1 <= usage['completion_tokens'] <= payload['max_tokens']
                or sum((usage['prompt_tokens'], usage['completion_tokens'])) != usage['total_tokens']):
            raise Refusal('Contagem de saída R2 inconsistente.', 502)
        return identify(jsonify(model=MODEL_ID, object='chat.completion', usage=usage,
                                choices=[dict(index=0, message=choice['message'], finish_reason=choice['finish_reason'])]), model)
    except Refusal as exc:
        return refuse(str(exc), exc.status, stream, warning)
    except native.NativeContextError:
        return refuse('Histórico, contexto e reserva de saída excedem a janela R2 de 4.096 tokens.', 413, stream, warning)
    except (ValueError, OSError, RuntimeError, KeyError, TypeError):
        return refuse('Falha ao validar ou atender este turno R2. Nenhum reenvio automático.', 503, stream, warning)
    finally:
        if upstream is not None:
            upstream.close()
        if transport is not None:
            transport.close()
