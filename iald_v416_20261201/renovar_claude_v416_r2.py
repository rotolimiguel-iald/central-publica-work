"""One local credential replacement authorized by the IALD operator for v416."""
import hashlib
import importlib.util
import os
import re
import sys
import time
from datetime import datetime
from http.server import HTTPServer
from pathlib import Path

import psutil

SOURCE = Path(r"C:\IALD\projetos_pyhton\IALD\ferramentas_claude\salvar_chave_claude.py")
if hashlib.sha256(SOURCE.read_bytes()).hexdigest() != "93709cc34b3dfac8df33f42febb004cec8304b2c51125db545743687dfca7213":
    raise SystemExit("Formulário de origem mudou.")
spec = importlib.util.spec_from_file_location("claude_local_form", SOURCE)
form = importlib.util.module_from_spec(spec)
spec.loader.exec_module(form)
FIELD = re.compile(rb'(?m)^(?:\xef\xbb\xbf)?[ \t]*IALD_CLAUDE_API_KEY[ \t]*=[ \t]*([\'"]?)(sk-ant-[\w-]{20,500})\1[ \t]*(?:#[^\r\n]*)?\r?$')

def replacement(data, key):
    if key.startswith("sk-ant-admin") or not re.fullmatch(r"sk-ant-[A-Za-z0-9_-]{20,500}", key):
        raise ValueError("Use uma chave de API comum da Anthropic.")
    matches = list(FIELD.finditer(data))
    if len(matches) != 1 or len(re.findall(rb'(?m)^(?:\xef\xbb\xbf)?[ \t]*IALD_CLAUDE_API_KEY[ \t]*=', data)) != 1:
        raise ValueError("A configuração existente precisa ser conferida.")
    found = matches[0]
    start, end = found.span(2)
    if found[2] == key.encode("ascii"):
        raise ValueError("O valor já está instalado.")
    return data[:start] + key.encode("ascii") + data[end:]

def rotate(key):
    before = form.TARGET.read_bytes()
    if hashlib.sha256(before).digest() != baseline:
        raise ValueError("A configuração mudou desde a abertura do formulário.")
    updated = replacement(before, key)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    backup = form.TARGET.with_name(".env.bak_" + stamp)
    temp = form.TARGET.with_name(".env.tmp_" + stamp)
    form.protected_write(backup, before)
    form.protected_write(temp, updated)
    try:
        if form.TARGET.read_bytes() != before:
            raise ValueError("A configuração mudou durante a gravação.")
        os.replace(temp, form.TARGET)
        if form.TARGET.read_bytes() != updated:
            raise RuntimeError("Falha de verificação.")
    finally:
        temp.unlink(missing_ok=True)

class OwnerForm(form.Handler):
    def valid_target(self):
        if self.path != "/iald/renovar-claude" or self.headers.get("Host") != f"127.0.0.1:{self.server.server_port}":
            return False
        try:
            client, = [c for c in psutil.net_connections("tcp4")
                       if c.laddr == self.client_address and c.raddr == self.server.server_address and c.pid]
            return psutil.Process(client.pid).username().casefold() == owner
        except (ValueError, OSError, psutil.Error):
            return False

if __name__ == "__main__":
    if sys.argv[1:] == ["test"]:
        old = b"sk-ant-api" + b"a" * 40
        new = "sk-ant-" + "b" * 40
        for data in (b"\xef\xbb\xbfIALD_CLAUDE_API_KEY='" + old + b"'\r\nOTHER=yes\r\n",
                     b"\n  IALD_CLAUDE_API_KEY = " + old + b" # comment\n"):
            assert replacement(data, new) == data.replace(old, new.encode())
        for data, key in [(data + data, new), (b"", new), (data, old.decode()),
                          (data, "sk-ant-admin" + "c" * 40)]:
            try:
                replacement(data, key)
            except ValueError:
                continue
            raise AssertionError("Entrada inválida aceita")
        print("TESTS_OK")
    elif sys.argv[1:] == ["serve"]:
        baseline = hashlib.sha256(form.TARGET.read_bytes()).digest()
        owner = psutil.Process().username().casefold()
        form.save_key = rotate
        with HTTPServer(("127.0.0.1", 0), OwnerForm) as server:
            server.timeout = 1
            print(f"FORM=http://127.0.0.1:{server.server_port}/iald/renovar-claude", flush=True)
            deadline = time.monotonic() + 900
            while not form.SAVED and time.monotonic() < deadline:
                server.handle_request()
    else:
        raise SystemExit("test | serve")
