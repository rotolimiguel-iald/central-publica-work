"""Authenticated monthly wallet routes, task admission and operator controls."""
from pathlib import Path
import json
import uuid
import threading
from urllib.parse import urlsplit
from flask import request, session, g, jsonify, Response
from iald_monthly_wallet import Wallet, WalletError
import iald_wallet_runtime as runtime

NOTICE = ("O crédito desta parcela terminou. A IALD Nativa limitada continua disponível. "
          "O saldo negativo de tarefas já iniciadas será descontado da próxima liberação.")
POLICY_TEXT = ("US$ 7 por ciclo mensal, em duas parcelas de US$ 3,50: no início e 15 dias depois. "
               "Saldo positivo e créditos extras expiram no fim do ciclo. Uma tarefa já iniciada "
               "pode terminar com saldo negativo, descontado da próxima parcela. "
               "Créditos são de uso do serviço; não são TGL Coin.")

def register(app, root, *, users, account_key, allowed, admin_check, native, warning, exempt_owners=None, r2_selected=None):
    from iald_wallet_policy import POLICY
    exemptions = frozenset(POLICY['exempt_account_generations'] if exempt_owners is None else exempt_owners)
    path = Path(root)/'.iald_runtime/monthly_wallet/wallet.sqlite3'
    instance = None
    lock = threading.RLock()

    def store():
        nonlocal instance
        with lock:
            if instance is None:
                path.parent.mkdir(parents=True, exist_ok=True)
                instance = Wallet(path)
            return instance

    def identity(username):
        record = users().get(username)
        if not record or not allowed(record, username):
            raise PermissionError('Account is not approved')
        # Fields can be set only by the trusted administrator. No email heuristic.
        owner = account_key(username)
        exempt = owner in exemptions
        # Exemption is pinned to the authorized account generation. A future
        # token-only flag, admin role or matching name does not add an exemption.
        snap = store().ensure_account(owner, exempt=exempt)['wallet']
        return owner, record, snap

    def quota(snap):
        return dict(tipo='carteira_mensal', plano='iald_mensal', carteira=snap,
                    definicao=POLICY_TEXT,
                    renova_mes_utc=snap['cycle']['ends_at'],
                    # Older clients still receive an intelligible definition.
                    tokens_dia=None, tokens_mes=None)

    def dispatch(view, subpath):
        if subpath != 'chat/completions':
            return view(subpath)
        task = None
        admitted = False
        try:
            user = session.get('username', '')
            owner, record, snap = identity(user)
            # Internal ChatJobs sets g after authenticating its request. Direct
            # API callers receive a fresh ID; request-body IDs grant no privilege.
            selected = bool(r2_selected and r2_selected(record, user))
            if getattr(g, 'iald_expected_r2', selected) != selected:
                return warning('A seleção R2 mudou após a admissão.', 'recurso_indisponivel')
            g.iald_expected_r2 = selected
            ident = getattr(g, 'iald_wallet_job_id', None) or str(uuid.uuid4())
            receipt = store().begin_task(owner, ident)
            if not receipt.get('may_dispatch'):
                if receipt['status'] == 'rejected_balance':
                    payload = request.get_json(silent=True) or {}
                    if selected:
                        if payload.get('stream') is True:
                            return warning('A carteira recusou o turno R2. Nenhum outro modelo foi chamado.', 'limite')
                        return jsonify(error='A carteira recusou o turno R2.', cota=quota(snap)), 402
                    if payload.get('stream') is not True:
                        return jsonify(error=NOTICE, cota=quota(snap)), 402
                    # The existing public native pipeline preserves moderation,
                    # approved-account checks and canonical/public-only context.
                    response = native(payload, user, record,
                        routing_instruction='Modo nativo limitado: responda com os recursos locais disponíveis.')
                    if isinstance(response, Response) and response.is_streamed:
                        original = response.response
                        def fallback():
                            yield 'data: '+json.dumps({'iald_status':{'fase':'nativa','rotulo':NOTICE}},ensure_ascii=False)+'\n\n'
                            try:
                                yield from original
                            finally:
                                if hasattr(original, 'close'): original.close()
                        response.response = fallback()
                    return response
                return warning('Uma resposta desta conta já está em andamento ou este envio já foi processado.', 'em_andamento')
            admitted = True
            task = runtime.Task(store(), owner, ident, user)
            with runtime.bind(task):
                response = view(subpath)
            response = app.make_response(response)
            if not response.is_streamed:
                task.release('failed' if response.status_code >= 400 else 'completed')
                return response
            original = iter(response.response)
            done = False
            finalized = False
            close_attempted = False
            finish_status = None
            close_lock = threading.RLock()
            def finish(status):
                nonlocal finalized, close_attempted, finish_status
                with close_lock:
                    if finalized:
                        # A child may have failed its final durable write after
                        # the request reference was successfully released.
                        return task.finalize()
                    if finish_status is None:
                        finish_status = status
                    with runtime.bind(task):
                        try:
                            if not close_attempted:
                                close_attempted = True
                                if hasattr(original, 'close'): original.close()
                        finally:
                            task.release(finish_status)
                    finalized = True
            def stream():
                nonlocal done
                status = 'cancelled'
                failure = None
                try:
                    while True:
                        with runtime.bind(task):
                            try: value = next(original)
                            except StopIteration: done = True; break
                        yield value
                    status = 'completed'
                except BaseException as error:
                    failure = error
                    if not isinstance(error, GeneratorExit):
                        status = 'failed'
                    raise
                finally:
                    try:
                        finish(status)
                    except BaseException:
                        if failure is None:
                            raise
                        app.logger.exception('Wallet stream cleanup did not finalize')
            response.response = stream()
            response.call_on_close(lambda: finish('completed' if done else 'cancelled'))
            return response
        except BaseException as error:
            if admitted:
                try:
                    if task is not None:
                        task.release('failed')
                    else:
                        store().finish_task(owner, ident, 'failed')
                except BaseException:
                    # Preserve the initiating exception and leave pending usage
                    # and live workers intact. Never clear debt or replay here.
                    app.logger.exception('Wallet task cleanup did not finalize')
            if isinstance(error, (WalletError, OSError, ValueError, PermissionError)):
                return warning('O controle de créditos precisa de conferência. Nenhuma nova chamada foi autorizada.', 'limite')
            raise

    @app.route('/api/wallet', methods=['GET'])
    def api_wallet():
        try:
            _, _, snap = identity(session.get('username',''))
            return jsonify(quota(snap))
        except (WalletError, PermissionError, OSError):
            return jsonify(error='Carteira indisponível.'), 503

    @app.after_request
    def wallet_metadata(response):
        if request.path != '/api/motor' or response.status_code != 200:
            return response
        try:
            data = response.get_json()
            if isinstance(data, dict):
                _, _, snap = identity(session.get('username',''))
                data['cota'] = quota(snap)
                response.set_data(json.dumps(data, ensure_ascii=False))
                response.headers['Cache-Control'] = 'no-store'
        except (WalletError, PermissionError, OSError):
            data = response.get_json() or {}
            data['cota'] = {'erro':'O controle de créditos está indisponível.'}
            response.set_data(json.dumps(data, ensure_ascii=False))
        return response

    @app.route('/admin/api/monthly-wallet', methods=['GET','POST'])
    def admin_monthly_wallet():
        denied = admin_check()
        if denied is not None: return denied
        if request.method == 'POST':
            origin = urlsplit(request.headers.get('Origin', ''))
            host = urlsplit(request.host_url)
            if (not request.is_json or origin.scheme != host.scheme or origin.netloc != host.netloc
                    or origin.hostname not in ('127.0.0.1','localhost')):
                return jsonify(error='Origem administrativa inválida.'), 403
            try:
                data = request.get_json()
                if set(data) != {'username','event_id','amount_usd','note'}:
                    raise ValueError('Fields')
                owner, _, _ = identity(data['username'])
                result = store().admin_credit(owner, data['event_id'], data['amount_usd'], data['note'])
                return jsonify(ok=True, receipt=result)
            except (ValueError, WalletError, PermissionError, OSError):
                return jsonify(error='Crédito não aplicado. Confira a conta, o valor e o identificador.'), 400
        rows = []
        try:
            for name, record in users().items():
                if not allowed(record,name): continue
                _, _, snap = identity(name)
                rows.append({'username':name, 'name':record.get('name') or record.get('nome') or name, 'wallet':snap})
            return jsonify(policy=POLICY_TEXT, price_brl='70.00', checkout_active=False, accounts=rows)
        except (WalletError, PermissionError, OSError):
            return jsonify(error='Carteiras indisponíveis.'), 503

    @app.route('/admin/monthly-wallet')
    def admin_wallet_page():
        denied = admin_check()
        if denied is not None: return denied
        from iald_wallet_page import PAGE
        return Response(PAGE, content_type='text/html; charset=utf-8',
            headers={'Cache-Control':'no-store','Content-Security-Policy':
                     "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; frame-ancestors 'self'"})
    return dispatch, store
