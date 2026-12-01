"""Exercise the installed client source with synthetic storage and transport."""
import json
import subprocess
import uuid
from build import A, D, pin

OPTIONS = ["automatico","nativa","openai","claude-haiku","claude-sonnet","kimi","deepseek","mimo","nativa-r2-pub011"]


def mobile(account, cap, context):
    names = ['iald.js', 'kernel_prompt_loja.js', 'iald_transport.mjs', 'chat_wire_codec.mjs']
    paths = [A/'iald-app/www'/name for name in names]
    resources = {p.name:p.read_text('utf8') for p in paths}
    args = dict(resources=resources, account=account, id=str(uuid.uuid4()), cap=cap,
                options=OPTIONS, context=context)
    output = subprocess.check_output(['node', str(D/'probe_client.cjs')], input=json.dumps(args).encode())
    return json.loads(output), dict(scope='Cliente www atual, transporte sintético.',
                                    sha256={p.name:pin(p) for p in paths})
