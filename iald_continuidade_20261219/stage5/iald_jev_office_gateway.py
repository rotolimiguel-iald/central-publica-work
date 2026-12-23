"""JEV local domain gateway; no Office corpus, TGL or remote model imports."""
import hashlib,json,re,secrets,unicodedata,uuid
from pathlib import Path
from iald_owner_apple_auth import AuthDenied, fingerprint
from iald_owner_binding_store import BindingStore
ID=re.compile(r'[A-Za-z0-9_-]{1,128}\Z')
VERSION='jev-office-gateway/2.2'
class PrivateCapacity(ValueError):pass


def conversation_id(payload):
    """The guard must scope the SAME ID jobs/ACOM use; client aliases cannot differ."""
    need(isinstance(payload, dict))
    present = [payload[k] for k in ('conversation_id', 'iald_conv') if k in payload]
    need(present and all(isinstance(v, str) and ID.fullmatch(v) for v in present)
         and all(v == present[0] for v in present))
    return present[0]

WORD = re.compile(r'(?<!\w)escritorio(?!\w)')
SENSITIVE = re.compile(r'\d{7}-\d{2}\.\d{4}\.\d\.\d{2}\.\d{4}|\b\d{3}\.\d{3}\.\d{3}-\d{2}\b|[\w.+-]+@[\w.-]+\.[a-z]{2,}')
SOURCE_PRIVATE = re.compile(r'\b(?:meus?|minhas?|nossos?|nossas?) (?:processos?|casos?|clientes?|peticoes?)\b')



# Local privacy boundary, before ACOM, public routing or any model. The trigger
# changes the domain only. It never authenticates a user or executes an order.
_CASE_NUMBER = re.compile(r'(?<!\d)\d{7}[-. ]?\d{2}[. ]?\d{4}[. ]?\d[. ]?\d{2}[. ]?\d{4}(?!\d)')
_STATUS = re.compile(r'\b(?:situacao|status|andamento|movimentacoes|movimentacao|tramite|tramitacao|'
                     r'como (?:esta|anda|ficou|vai)|em que (?:pe|fase)|prazo|atualizacao|ultim[oa]s? atos?)\b')
_FILE = re.compile(r'\b(?:processos?|autos|casos?|acoes judiciais|acao judicial|execucao judicial|inventario|cumprimento de sentenca)\b')
_LEGAL = re.compile(r'\b(?:execucao|ajuizad[oa]|ajuizei|autos|judicial|judiciais|tribunal|'
                    r'comarca|vara|reu|embargos|inventariante|sentenca|condominio|peticao|intimacao|exequente|'
                    r'processual|movimentacao processual|clientes?|peticoes|intimacoes|despacho|sentencas|cumprimento de sentenca|penhora|liminar|honorarios)\b')
_FILE_LOOKUP = re.compile(r'\b(?:consult(?:ar|[ae])|conf(?:ira|erir)|bus(?:que|ca|car)|pesquis(?:ar|[ae])|'
                          r'localiz(?:ar|[ae])|acess(?:ar|[ae])|procur(?:ar|[ae])|verifi(?:que|car)|veja|ver|'
                          r'leia|ler|trag[ae]|trazer|mostr(?:ar|[ae])|recuper(?:ar|[ae])|inform(?:ar|[ae]))\b')
_LEGAL_RECORD = re.compile(r'\b(?:autos|peticao|peticoes|intimac(?:ao|oes)|sentencas?|embargos|processual|'
                           r'judicia(?:l|is)|exequentes?|inventariantes?|penhoras?|comarcas?|tribuna(?:l|is)|'
                           r'honorarios?|liminar(?:es)?|exequend[oa]s?|ajuizad[oa]s?|ajuizei|condominio|varas?|reu|advogad[oa]s?|audiencias?|despachos?|mandados?|juridic[oa]s?)\b')
_SOFTWARE_CLIENT = re.compile(
    r'\b(?:clientes? (?:de |do |da |para )?(?:vpn|e-?mail|correio eletronico|ssh|ftp|sftp|http[s]?|'
    r'sql|postgres(?:ql)?|mysql|tcp|udp|mqtt|api|git|redis|socket|rede|banco de dados|desktop|'
    r'windows|linux|software|navegador|outlook|imap|smtp|web|python|sincronizacao|remoto)|'
    r'cliente[- /]servidor|software cliente|aplicativo cliente)\b')
_TECHNICAL = re.compile(r'\b(?:cpu|gpu|cuda|pid|thread|kernel|linux|windows|computador|python|script|instalacao|configuracao|calculo|erro|aplicativo|app|algoritmo|arquivos? de sistema|'
                        r'programa|servidor|software|treinamento|um\.py|lean4?|tgl|bancada|compilacao)\b')


def owner_case_intent(text):
    """High-specificity local hints from a canonical owner's human text."""
    q = ' '.join(text.split())
    if _CASE_NUMBER.search(q) or re.match(r'^(?:queue\s*[:>-]?\s*)?ordem do operador\b', q):
        return True
    if re.search(r'\b(?:processos?|autos|casos?) (?:n[ºo°.]? *|numero *)?\d{5,}\b', q):
        return True
    lookup = _FILE_LOOKUP.search(q) or _STATUS.search(q)
    archive = re.search(r'\b(?:acervo|pasta|pastas|arquivo|arquivos|base de dados)\b', q)
    legal = _LEGAL.search(q)
    # Identify a legal record by the kind of source and object, irrespective
    # of verb morphology. Generic "file + process" is not enough on its own.
    strong = _LEGAL_RECORD.search(q)
    client = re.search(r'\bclientes?\b', q)
    # Strong legal evidence takes precedence even in a technical setting.
    if strong and (archive or client or _FILE.search(q) and lookup):
        return True
    if re.search(r'\bacervo (?:juridico|de processos)\b', q):
        return True
    if _SOFTWARE_CLIENT.search(q) and not strong:
        return False
    if client and (archive or _FILE.search(q)):
        return True
    if re.search(r'\bacervo\b', q) and legal and not _TECHNICAL.search(q):
        return True
    if re.match(r'^(?:em tese|em geral)\b', q) and not re.search(r'\b(?:cliente|autos|nosso|meu)\b', q):
        return False
    if re.search(r'\b(?:em tese|em geral|hipotetic[oa]|fictici[oa]|como funciona|o que e) (?:um |uma |o |a )?(?:processo|execucao|inventario|caso)\b'
                 r'|\b(?:caso|processo|execucao|inventario) (?:hipotetic[oa]|fictici[oa])\b', q):
        return False
    if _TECHNICAL.search(q) and not (strong or re.search(r'\b(?:vara|condominio)\b', q)):
        return False
    if archive and (client or (re.search(r'\bacervo\b', q) and (legal or _FILE.search(q)))):
        return True
    if SOURCE_PRIVATE.search(q):
        return True
    if not lookup:
        return False
    if strong and (client or _FILE.search(q) or re.search(r'\b(?:do|da|dos|das|meu|minha|ultimo|ultima)\b', q)):
        return True
    concrete = re.search(r'\b(?:processos?|casos?|inventario|autos) (?:do|da|dos|das|contra|em que|que|de execucao)\b'
                         r'|\b(?:do|no|deste|desse|naquele|nesse|neste) (?:inventario|processo)\b'
                         r'|\b(?:o|os) processos? (?:n[o.]|numero)\b', q)
    return bool((_FILE.search(q) and (legal or concrete)) or
                re.search(r'\b(?:peticao|intimacao|sentenca|andamento processual|movimentacao processual) (?:do|da|dos|das)\b', q))


class TrustedPrefixes:
    def __init__(self, path=None):
        value = json.loads(Path(path or Path(__file__).with_name('TRUSTED_PREFIXES.json')).read_bytes())
        if value.get('schema') != 'jev-office-trusted-prefixes/v1': raise ValueError('prefix_manifest')
        self.value = value

    def suffix(self, text):
        for base in sorted(self.value['bases'], key=lambda x: x['chars'], reverse=True):
            count = base['chars']
            if len(text) < count or hashlib.sha256(text[:count].encode()).hexdigest() != base['sha256']: continue
            tail = text[count:]
            search = self.value['search_instruction']
            if tail.endswith(search): tail = tail[:-len(search)]
            if not tail: return ''
            boundary = self.value['user_context_boundary']
            if tail.startswith(boundary): return tail[len(boundary):]
        raise ValueError('unknown_system_source')


def normalize(text):
    return ''.join(c for c in unicodedata.normalize('NFKD', text.casefold()) if not unicodedata.combining(c))


def envelope(payload, trusted_prefixes, *, owner=False):
    """Only human text activates domain. Other sources may quarantine, never grant."""
    messages = payload.get('messages')
    if messages is None and isinstance(payload.get('prompt'), str):
        messages = [{'role': 'user', 'content': payload['prompt']}]
    need(isinstance(messages, list) and 0 < len(messages) <= 1000)
    humans, office_history, unsafe, sensitive, size, images = [], False, False, False, 0, False
    for m in messages:
        need(isinstance(m, dict))
        role, text = m.get('role'), m.get('content')
        if role == 'system' and isinstance(text, str):
            # Only the pinned JS base and exact search instruction are trusted.
            # Profile suffix is untrusted and NEVER an activation source.
            try:
                suffix = trusted_prefixes.suffix(text)
                size += len(suffix.encode())
                need(size <= 2_000_000)
                n = normalize(suffix)
                unsafe |= bool(WORD.search(n) or SENSITIVE.search(n) or SOURCE_PRIVATE.search(n))
            except Exception:
                unsafe = True
            continue
        if isinstance(text, list):
            # Inspect textual parts; binary/unrecognized source stays local.
            parts = []
            for p in text:
                if isinstance(p, dict) and p.get('type') in ('text', 'input_text') and isinstance(p.get('text'), str):
                    parts.append(p['text'])
                elif (isinstance(p, dict) and set(p) == {'type', 'image_url'}
                      and p.get('type') == 'image_url' and isinstance(p['image_url'], dict)
                      and set(p['image_url']) <= {'url', 'detail'}
                      and isinstance(p['image_url'].get('url'), str)
                      and p['image_url']['url'].startswith('data:image/')
                      and p['image_url'].get('detail', 'auto') in ('auto', 'low', 'high')):
                    # Legacy modality METADATA only. Downstream media scope/hash,
                    # byte/content validation and provider admission are unchanged.
                    images = True
                else:
                    unsafe = True
            text = '\n'.join(parts)
        need(isinstance(text, str))
        size += len(text.encode())
        need(size <= 2_000_000)
        normalized = normalize(text)
        unsafe |= role not in ('user', 'assistant')
        sensitive |= bool(SENSITIVE.search(normalized) or SOURCE_PRIVATE.search(normalized))
        unsafe |= any(unicodedata.category(c) == 'Cf' for c in text)
        has_word = bool(WORD.search(normalized))
        if role == 'user':
            humans.append(text)
            inferred = owner and owner_case_intent(normalized)
            if inferred and ('[arquivo:' in normalized or '[fim]' in normalized):
                # Quarantine ambiguous text rather than executing file instructions.
                unsafe = True
            office_history |= has_word or inferred
        else:
            unsafe |= has_word
        if m.get('attachments'):
            unsafe = True  # No private binary upload/custody in this scope.
    need(bool(humans))
    current_text = normalize(humans[-1])
    current_hint = bool(WORD.search(current_text) or (owner and owner_case_intent(current_text)))
    quarantine = bool(office_history and not current_hint) or sensitive
    unsafe |= any(k in payload for k in ('attachments', 'files', 'private_history', 'private_context'))
    return current_hint, unsafe, quarantine, images


class Gateway:
    def __init__(self, state, *, account, apple_guard, select_domain, trusted_prefixes=None):
        self.state, self.account, self.apple_guard, self.select_domain = state, account, apple_guard, select_domain
        self.trusted_prefixes = trusted_prefixes or TrustedPrefixes()

    def authority(self, account):
        need(account.get('canonical_owner') is True)
        identity = self.apple_guard('private.read')
        need(isinstance(identity, dict) and identity.get('owner') is True
             and identity.get('principal') == account.get('owner_principal')
             and identity.get('user_generation') == account.get('owner_generation'))
        return identity

    def response(self, route, plan, handle=None, code=None):
        result = dict(route=route, domain=plan.domain, context_profile=plan.context_profile,
                      message={'public':'', 'private':'Consulta local do escritório.',
                        'reauthenticate':'Entre com sua identidade Apple autorizada.',
                        'unavailable':'Consulta local indisponível. Nenhum envio público foi feito.'}[route])
        if handle is not None: result['private_handle'] = handle
        if code is not None: result['code'] = code
        return result

    def decide(self, payload):
        blocked = self.select_domain(quarantine=True)
        try:
            need(isinstance(payload, dict))
            conversation = conversation_id(payload)
            account = self.account()
            need(isinstance(account.get('account_key'), str) and len(account['account_key']) == 64)
            # Read-only lookup. NO mapping writes before canonical current Apple proof.
            handle = self.state.route_state(account['account_key'], conversation, payload.get('private_handle'))
            try:
                hint, unsafe, quarantine, images = envelope(
                    payload, self.trusted_prefixes, owner=(account.get('canonical_owner') is True or
                                                           account.get('privacy_only') is True))
            except Exception:
                hint, unsafe, quarantine, images = False, True, True, False
            plan = self.select_domain('office_private' if hint else None,
                                      private_sticky=handle is not None, quarantine=unsafe or quarantine)
            if plan.domain == 'public':
                return self.response('public', plan)
            if account.get('canonical_owner') is not True or plan.domain != 'office_private':
                return self.response('unavailable', plan)
            try:
                self.authority(account)
            except AuthDenied as error:
                return self.authentication_failure(error, plan)
            if unsafe or images:
                # A local policy refusal is never sent to remote TypeSafe for rescue.
                return self.response('unavailable', plan)
            if handle is None:
                handle = self.state.route_state(account['account_key'], conversation, None, make_private=True)
            return self.response('private', plan, handle)
        except PrivateCapacity:
            return self.response('unavailable', blocked, code='private_context_capacity')
        except Exception:
            return self.response('unavailable', blocked)

    def restore(self, conversation):
        plan = self.select_domain('office_private')
        try:
            need(isinstance(conversation, str) and ID.fullmatch(conversation))
            account = self.account()
            # Looking up this account's opaque mapping releases no private
            # content. Ordinary conversations never need a private Apple proof.
            handle = self.state.route_state(account['account_key'], conversation, None)
            if handle is None:
                return self.response('public', self.select_domain())
            if account.get('canonical_owner') is not True:
                return self.response('unavailable', plan)
            try: self.authority(account)
            except AuthDenied as error: return self.authentication_failure(error, plan)
            return self.response('private', plan, handle)
        except Exception:
            return self.response('unavailable', plan)

    def authentication_failure(self, error, plan):
        # A broken binding or a storage error cannot be repaired by logging in.
        route = 'reauthenticate' if error.args == ('owner_private_denied',) else 'unavailable'
        return self.response(route, plan)

    def require_private_context(self, conversation, handle):
        """Parent private worker calls before bridge and AGAIN before result return."""
        account = self.account()
        identity = self.authority(account)
        need(isinstance(conversation, str) and ID.fullmatch(conversation) and isinstance(handle, str))
        current = self.state.route_state(account['account_key'], conversation, handle)
        need(current is not None and current == handle)
        plan = self.select_domain('office_private', private_sticky=True)
        need(plan.context_profile == 'office_minimal' and not plan.remote_typesafe and not plan.load_tgl)
        return identity

    def require_office_operation(self, operation, arguments):
        """Hook existing private bridge chat.* route into JEV's local control plane.

        Transport/nonce/HMAC and original-human Office order gate stay unchanged.
        No case/schema/model/tool module is imported here.
        """
        account = self.account()
        identity = self.authority(account)
        need(operation in ('chat.start', 'chat.get', 'chat.history') and isinstance(arguments, dict))
        plan = self.select_domain('office_private', private_sticky=True)
        need(plan.executor == 'local_office' and not plan.load_tgl and not plan.remote_typesafe)
        if operation == 'chat.start':
            need(set(arguments) == {'request_id', 'conversation_id', 'processo_id', 'query'}
                 and isinstance(arguments['query'], str) and 0 < len(arguments['query']) <= 12000)
            need(str(uuid.UUID(arguments['request_id'])) == arguments['request_id'])
        if operation in ('chat.start', 'chat.history') and 'conversation_id' in arguments:
            handle = arguments['conversation_id']
            need(isinstance(handle, str) and str(uuid.UUID(handle)) == handle)
            with self.state.custody.exclusive():
                value = self.state.custody._read('chat_privacy.dpapi')
                need(isinstance(value, dict) and isinstance(value.get('contexts'), dict))
                need(any(r.get('account_key') == account['account_key'] and r.get('handle') == handle
                         for r in value['contexts'].values()))
        return identity


def register(app, gateway, *, origin_ok, private_forward=None):
    from flask import request, jsonify
    def reply(value):
        status = 200 if value['route'] in ('public', 'private') else 403 if value['route'] == 'reauthenticate' else 503
        response = jsonify(value); response.status_code = status
        response.headers.update({'Cache-Control':'private, no-store','Referrer-Policy':'no-referrer'})
        return response
    @app.post('/api/owner-chat/preflight')
    def jev_office_preflight():
        if not origin_ok() or not request.is_json:
            return reply(gateway.response('unavailable', gateway.select_domain(quarantine=True)))
        return reply(gateway.decide(request.get_json(silent=True)))
    @app.post('/api/owner-chat/context')
    def jev_office_context():
        data = request.get_json(silent=True)
        if not origin_ok() or not isinstance(data, dict) or set(data) != {'conversation_id'}:
            return reply(gateway.response('unavailable', gateway.select_domain(quarantine=True)))
        return reply(gateway.restore(data['conversation_id']))

    def private_error(code, status=503, *, uncertain=False):
        response = jsonify({'error': code, 'message': 'Consulta privada recusada ou indisponível. Nada foi enviado ao fluxo público.',
                            'automatic_retry': False, 'uncertain': uncertain})
        response.status_code = status
        response.headers.update({'Cache-Control':'private, no-store','Pragma':'no-cache','Referrer-Policy':'no-referrer'})
        return response

    def private_auth_error(error, *, uncertain=False):
        # authority() has checked canonical ownership before verifying proof.
        code = 'owner_apple_required' if error.args == ('owner_private_denied',) else 'private_request_refused'
        return private_error(code, 403, uncertain=uncertain)

    def uuid_ok(value):
        return isinstance(value, str) and str(uuid.UUID(value)) == value

    def scoped_data(extra):
        # No multipart parsing/upload and no profile/client alias override here.
        need(origin_ok() is True and request.is_json and request.content_length is not None
             and 0 < request.content_length <= 65536)
        data = request.get_json(silent=True)
        need(isinstance(data, dict) and set(data) == {'conversation_id', 'private_handle'} | set(extra))
        need(uuid_ok(data['private_handle']))
        identity = gateway.require_private_context(conversation_id(data), data['private_handle'])
        return data, identity

    def scope_stamp(identity):
        return {k: identity.get(k) for k in ('principal','user_generation','binding_id','binding_epoch')}

    def recheck(data, identity):
        latest = gateway.require_private_context(data['conversation_id'], data['private_handle'])
        need(scope_stamp(latest) == scope_stamp(identity))
        return latest

    def forward(data, identity, operation, arguments):
        need(callable(private_forward))
        recheck(data, identity)  # Including after a membership check, before next call.
        result = private_forward(identity, operation, arguments)  # No retries here.
        recheck(data, identity)  # Revocation discards late private contents.
        need(isinstance(result, dict))
        return result

    def private_reply(value):
        response = jsonify(value)
        response.headers.update({'Cache-Control':'private, no-store','Pragma':'no-cache','Referrer-Policy':'no-referrer'})
        return response

    @app.post('/api/owner-chat/start')
    def jev_office_start():
        entered = False
        try:
            data, identity = scoped_data({'request_id', 'query'})
            need(uuid_ok(data['request_id']) and isinstance(data['query'], str)
                 and 0 < len(data['query']) <= 12000 and bool(data['query'].strip()))
            args = {'request_id': data['request_id'], 'conversation_id': data['private_handle'],
                    'processo_id': 0, 'query': data['query']}
            gateway.require_office_operation('chat.start', args)
            entered = True
            result = forward(data, identity, 'chat.start', args)
            need(result.get('job_id') == data['request_id'])
            return private_reply(dict(result, private_conversation_id=data['private_handle']))
        except AuthDenied as error:
            return private_auth_error(error, uncertain=entered)
        except (PrivacyDenied, ValueError, TypeError, KeyError):
            return private_error('private_request_refused', 403, uncertain=entered)
        except Exception:
            return private_error('private_start_uncertain' if entered else 'private_service_unavailable',
                                 uncertain=entered)

    @app.post('/api/owner-chat/get')
    def jev_office_get():
        try:
            data, identity = scoped_data({'job_id'})
            need(uuid_ok(data['job_id']))
            # Read membership in the SAME mapped Office UUID before chat.get.
            # History is transient only; no raw query/history/app job persistence.
            history = forward(data, identity, 'chat.history', {'conversation_id': data['private_handle']})
            need(isinstance(history.get('items'), list))
            if not any(isinstance(row, dict) and row.get('id') == data['job_id'] for row in history['items']):
                # Same result for absent IDs and IDs belonging to another context.
                # Current proof/context is checked again before even this empty reply.
                recheck(data, identity)
                return private_error('private_job_not_found', 404)
            result = forward(data, identity, 'chat.get', {'job_id': data['job_id']})
            need(result.get('job_id') == data['job_id'])
            return private_reply(result)
        except AuthDenied as error:
            return private_auth_error(error)
        except (PrivacyDenied, ValueError, TypeError, KeyError):
            return private_error('private_request_refused', 403)
        except Exception:
            return private_error('private_service_unavailable')

    @app.post('/api/owner-chat/history')
    def jev_office_history():
        try:
            data, identity = scoped_data(set())
            result = forward(data, identity, 'chat.history', {'conversation_id': data['private_handle']})
            need(isinstance(result.get('items'), list))
            return private_reply(dict(result, private_conversation_id=data['private_handle']))
        except AuthDenied as error:
            return private_auth_error(error)
        except (PrivacyDenied, ValueError, TypeError, KeyError):
            return private_error('private_request_refused', 403)
        except Exception:
            return private_error('private_service_unavailable')
    # No public token/link or persisted export: authenticated owner bytes only.
    from threading import BoundedSemaphore
    document_lock = BoundedSemaphore(1)

    @app.post('/api/owner-chat/export')
    def jev_office_export():
        acquired = False
        try:
            data, identity = scoped_data({'job_id', 'format'})
            need(uuid_ok(data['job_id']) and data['format'] in ('txt', 'md', 'pdf', 'docx'))
            history = forward(data, identity, 'chat.history', {'conversation_id': data['private_handle']})
            need(isinstance(history.get('items'), list))
            if not any(isinstance(row, dict) and row.get('id') == data['job_id'] for row in history['items']):
                recheck(data, identity)
                return private_error('private_job_not_found', 404)
            acquired = document_lock.acquire(blocking=False)
            if not acquired: return private_error('private_document_busy', 429)
            result = forward(data, identity, 'chat.get', {'job_id': data['job_id']})
            need(result.get('job_id') == data['job_id'])
            from iald_private_document import render_document
            rendered = render_document(result, data['format'])
            recheck(data, identity)
            response = private_reply(rendered)
            response.headers['X-Content-Type-Options'] = 'nosniff'
            return response
        except AuthDenied as error:
            return private_auth_error(error)
        except (PrivacyDenied, ValueError, TypeError, KeyError):
            return private_error('private_document_refused', 403)
        except Exception:
            return private_error('private_document_unavailable')
        finally:
            if acquired: document_lock.release()

    def public_guard(data, *, required_conversation_key=None):
        if required_conversation_key is not None:
            # Durable jobs require the exact canonical iald_conv later used by
            # ChatJobs.submit and app_memory.begin; no alias-only fallback.
            value = data.get(required_conversation_key) if isinstance(data, dict) else None
            if not isinstance(value, str) or not re.fullmatch(r'[A-Za-z0-9_-]{1,64}', value):
                return reply(gateway.response('unavailable', gateway.select_domain(quarantine=True)))
        decision = gateway.decide(data)
        if decision['route'] == 'public': return None
        response = reply(decision)
        if decision['route'] == 'private': response.status_code = 409
        return response
    return public_guard
class PrivacyDenied(ValueError):
    pass

def need(condition):
    if not condition:
        raise PrivacyDenied('privacy_admission_refused')

class PrivacyState:
    """Persistent DPAPI singleton registry; never evicts a private conversation.

    Missing/corrupt registry fails closed. initialize_local is explicit CLI setup,
    never an HTTP side effect. No raw text, case names or credentials are stored.
    """
    def __init__(self, directory, *, custody=None, capacity=256):
        self.custody = custody or BindingStore(directory)
        self.capacity = capacity

    def initialize_local(self):
        self.custody.initialize_local()
        with self.custody.exclusive():
            need(self.custody._read('chat_privacy.dpapi') is None)
            self.custody._write('chat_privacy.dpapi', {'schema': 'owner-chat-state/v1', 'contexts': {}})

    def route_state(self, account_key, conversation, handle, *, make_private=False):
        key = fingerprint({'account': account_key, 'conversation': conversation})
        with self.custody.exclusive():
            state = self.custody._read('chat_privacy.dpapi')
            need(isinstance(state, dict) and state.get('schema') == 'owner-chat-state/v1'
                 and isinstance(state.get('contexts'), dict))
            record = state['contexts'].get(key)
            if handle:
                need(isinstance(record, dict) and isinstance(handle, str)
                     and secrets.compare_digest(handle, record['handle']))
            if record is not None:
                need(record.get('mode') == 'private' and record.get('account_key') == account_key)
                return record['handle']
            if make_private:
                if len(state['contexts']) >= self.capacity: raise PrivateCapacity('private_context_capacity')
                handle = str(uuid.uuid4())  # Compatible with office chat.start; not a bearer grant.
                state['contexts'][key] = dict(mode='private', handle=handle, account_key=account_key)
                if len(json.dumps(state, separators=(',', ':')).encode()) > 60000: raise PrivateCapacity('private_context_capacity')
                self.custody._write('chat_privacy.dpapi', state)
                return handle
            return None

def account_from_adapter(adapter, session):
    """Uses existing strict server loaders, not username/email/admin as authority."""
    need(session.get('authenticated') is True)
    material = adapter.material(session.get('username', ''))
    need(not material['blocked'])
    config = adapter.config()  # Existing DPAPI + verified candidate/migration custody.
    binding = config.get('binding') or {}
    canonical = (binding.get('enabled') is True and binding.get('principal') == 'luiz'
        and binding.get('principal') == material['principal']
        and binding.get('user_generation') == material['generation']
        and binding.get('subject') in material['linked_subjects'])
    return dict(account_key=fingerprint({'principal': material['principal'],
                                        'generation': material['generation']}),
                canonical_owner=canonical,
                # A missing binding may quarantine a request, never grant access.
                privacy_only=material['principal'] == 'luiz',
                owner_principal=fingerprint({'binding': binding['id'], 'generation': material['generation']}) if canonical else None,
                owner_generation=material['generation'] if canonical else None)
