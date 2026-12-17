"""Opt-in Ψ-NET for durable chat. Server-local ACOM dictionary and volatile uploads."""
import base64
import bz2
from dataclasses import dataclass, field
import math
from pathlib import Path
import re
import secrets
import threading
import time

import chat_wire_codec as wire
from chat_wire_codec import WireError, digest, dump, need, strict_json

PROTOCOL = "iald-psi-net/1"
PROFILE = "acom-exact-ref/1"
BLOCK = 512 * 1024
TTL = 900
MAX_ITEMS = 12
MAX_SLOTS = 48
MAX_RESERVED = 48 * 1024 * 1024
MAX_HEADER = 4096
TYPES = {"image/png", "image/jpeg", "image/jpg", "image/webp", "image/gif"}
ID = re.compile(r"[A-Za-z0-9_-]{1,64}\Z")
REF = re.compile(r"[A-Za-z0-9_-]{32}\Z")


def fields(obj, *keys):
    need(type(obj) is dict and obj.keys() == set(keys), "invalid_shape")


def matches(pattern, value):
    return type(value) is str and pattern.fullmatch(value) is not None


def number(value, low, high):
    return type(value) is int and low <= value <= high


def load_bases(manifest_path):
    """Strictly local, pinned, lossless BZ2 subset only. No request arguments."""
    from iald_wire_bases import MANIFEST_SHA256, PACKS
    manifest = Path(manifest_path).read_bytes()
    need(digest(manifest) == MANIFEST_SHA256, "base_manifest_changed", 503)
    pins = strict_json(manifest, 64 * 1024)["bases"]
    bases = {}
    for key, chars, pin, data in PACKS:
        blob = base64.b64decode(data, validate=True)
        need(len(blob) <= 65536 and digest(blob) == pin and blob.startswith(b"ACOM1\x00"),
             "base_container", 503)
        offset = 10 + int.from_bytes(blob[6:10], "big")
        header = strict_json(blob[10:offset], MAX_HEADER)
        size = header.get("orig_size")
        need(header.get("codec") == "ACOM-LOSSLESS" and header.get("mode") == "file"
             and header.get("version") == "1.0" and header.get("backend") == "bz2"
             and header.get("ontological_stage") == "identity" and number(size, 1, 65536)
             and header.get("orig_sha256") == key and {"sha256": key, "chars": chars} in pins,
             "base_profile", 503)
        decoder = bz2.BZ2Decompressor()
        raw = decoder.decompress(blob[offset:], max_length=size + 1)
        need(decoder.eof and not decoder.unused_data and len(raw) == size and digest(raw) == key,
             "base_integrity", 503)
        text = raw.decode("utf-8")
        need(len(text) == chars and key not in bases, "base_length", 503)
        bases[key] = text
    return bases


def descriptor(item):
    fields(item, "kind", "size", "sha256")
    kind, size = item["kind"], item["size"]
    need(type(kind) is str and (kind == "text" or kind in TYPES), "kind")
    need(number(size, 1, 2_000_000 if kind == "text" else 8_000_000), "item_size", 413)
    need(matches(wire.SHA, item["sha256"]), "item_hash")
    return kind, size, item["sha256"]


@dataclass
class Slot:
    scope: tuple
    spec: tuple
    expires: float
    parts: dict = field(default_factory=dict)
    complete: bool = False

    @property
    def count(self):
        return math.ceil(self.spec[1] / BLOCK)

    def content(self):
        kind, size, expected = self.spec
        need(len(self.parts) == self.count, "incomplete", 409)
        raw = b"".join(self.parts[i] for i in range(self.count))
        need(len(raw) == size and digest(raw) == expected, "attachment_hash", 409)
        if kind == "text":
            try:
                text = raw.decode("utf-8")
            except UnicodeDecodeError as exc:
                raise WireError("attachment_utf8") from exc
            need(text.startswith("\n\n[ARQUIVO: ") and text.endswith("\n[FIM]\n"), "document_shape")
            return text
        return "data:" + kind + ";base64," + base64.b64encode(raw).decode("ascii")


class Blocks:
    """One process. No disk, persistent identifiers, cross-scope lookup or read endpoint."""
    def __init__(self, clock=time.monotonic):
        self.lock = threading.RLock()
        self.clock = clock
        self.slots = {}
        self.timer = None

    def _expire(self):
        now = self.clock()
        for key in [k for k, slot in self.slots.items() if now >= slot.expires]:
            del self.slots[key]

    def _arm(self):
        if not self.slots or self.timer is not None:
            return
        def sweep():
            with self.lock:
                self.timer = None
                self._expire()
                self._arm()
        delay = max(.1, min(slot.expires for slot in self.slots.values()) - self.clock())
        self.timer = threading.Timer(delay, sweep)
        self.timer.daemon = True
        self.timer.start()

    def purge(self, principal, conversation=None):
        with self.lock:
            for key, slot in list(self.slots.items()):
                if slot.scope[0] == principal and (conversation is None or slot.scope[1] == conversation):
                    del self.slots[key]

    def lookup(self, scope, ref):
        need(matches(REF, ref), "reference")
        slot = self.slots.get(ref)
        need(slot is not None and slot.scope == scope and self.clock() < slot.expires, "reference_unavailable", 410)
        return slot

    def plan(self, scope, items):
        need(type(items) is list and 1 <= len(items) <= MAX_ITEMS, "item_count")
        specs = [descriptor(x) for x in items]
        need(len(set(specs)) == len(specs) and sum(x[1] for x in specs) <= wire.REQUEST_LIMIT,
             "plan_limit", 413)
        with self.lock:
            self._expire()
            known = {v.spec: k for k, v in self.slots.items() if v.scope == scope}
            new = [spec for spec in specs if spec not in known]
            # A cost probe does not pin capacity for 15 minutes. Reclaim
            # empty offers only. Never evict even one confirmed block.
            reserved = sum(v.spec[1] for v in self.slots.values())
            incoming = sum(x[1] for x in new)
            for key, slot in list(self.slots.items()):
                if len(new) + len(self.slots) <= MAX_SLOTS and reserved + incoming <= MAX_RESERVED:
                    break
                if not slot.parts and (slot.scope != scope or slot.spec not in specs):
                    reserved -= slot.spec[1]
                    del self.slots[key]
            need(len(new) + len(self.slots) <= MAX_SLOTS and
                 reserved + incoming <= MAX_RESERVED, "wire_capacity", 429)
            for spec in new:
                ref = secrets.token_urlsafe(24)
                self.slots[ref] = Slot(scope, spec, self.clock() + TTL)
                known[spec] = ref
            self._arm()
            result = []
            for spec in specs:
                ref = known[spec]
                slot = self.lookup(scope, ref)
                result.append(dict(ref=ref, sha256=spec[2], size=spec[1], kind=spec[0],
                                   have=sorted(slot.parts), complete=slot.complete,
                                   ttl_ms=max(0, int((slot.expires - self.clock()) * 1000))))
            return result

    def put(self, scope, ref, index, checksum, data):
        with self.lock:
            self._expire()
            slot = self.lookup(scope, ref)
            need(number(index, 0, slot.count - 1), "block_index")
            need(len(data) == min(BLOCK, slot.spec[1] - index * BLOCK), "block_size")
            need(matches(wire.SHA, checksum) and digest(data) == checksum, "block_hash", 409)
            need(index not in slot.parts or slot.parts[index] == data, "block_conflict", 409)
            slot.parts[index] = data
            if len(slot.parts) == slot.count and not slot.complete:
                try:
                    slot.content()
                except WireError:
                    del self.slots[ref]
                    raise
                slot.complete = True
            return dict(ref=ref, index=index, sha256=checksum, complete=slot.complete)

    def hydrate(self, scope, messages, refs, budget):
        with self.lock:
            self._expire()
            used = set()
            for link in refs:
                fields(link, "i", "j", "ref", "sha256")
                i, j = link["i"], link["j"]
                need(number(i, 0, len(messages) - 1) and number(j, -1, 99) and
                     (i, j) not in used, "attachment_position")
                used.add((i, j))
                message = messages[i]
                need(type(message) is dict and message.get("role") == "user", "attachment_role")
                slot = self.lookup(scope, link["ref"])
                need(slot.complete and link["sha256"] == slot.spec[2], "incomplete_or_changed", 409)
                kind, size, _ = slot.spec
                need(size <= budget, "expansion_limit", 413)
                content = slot.content()
                budget -= len(dump(content)) - 2
                need(budget >= 0, "expansion_limit", 413)
                target, key = message, "content"
                if j >= 0:
                    parts = message.get("content")
                    need(type(parts) is list and j < len(parts) and type(parts[j]) is dict, "part")
                    part = parts[j]
                    if kind == "text":
                        fields(part, "type", "text")
                        need(part["type"] == "text", "part_type")
                        target, key = part, "text"
                    else:
                        fields(part, "type", "image_url")
                        need(part["type"] == "image_url", "part_type")
                        target, key = part["image_url"], "url"
                        fields(target, "url")
                else:
                    need(kind == "text", "part_type")
                need(type(target.get(key)) is str and (kind == "text" or target[key] == ""), "placeholder")
                target[key] = content + target[key]
            need(budget == 0, "restored_size", 409)
            for link in refs:
                self.lookup(scope, link["ref"])


class Pilot:
    def __init__(self, *, account_key, allowed, public_scope, origin_ok, bases, blocks):
        self.account_key = account_key
        self.allowed = allowed
        self.public_scope = public_scope
        self.origin_ok = origin_ok
        self.bases = bases
        self.blocks = blocks

    def enabled(self, user):
        try:
            return bool(user) and self.allowed(user, "wire") is True
        except Exception:
            return False

    def offer(self, user, principal):
        if not self.enabled(user) or not matches(wire.SHA, principal):
            return None
        return dict(protocol=PROTOCOL, profile=PROFILE, block_bytes=BLOCK, ttl=TTL,
                    bases=[dict(sha256=key, chars=len(text)) for key, text in self.bases.items()])

    def check(self, user, principal, conversation, *, internal_worker=False):
        from flask import session
        try:
            need(session.get("authenticated") is True and session.get("username") == user and
                 self.enabled(user) and (internal_worker or self.origin_ok() is True), "wire_denied", 403)
            need(matches(wire.SHA, principal) and self.account_key(user) == principal, "account_changed", 409)
            need(matches(ID, conversation) and self.public_scope(conversation) is True, "scope_denied", 403)
        except WireError:
            raise
        except Exception as exc:
            raise WireError("wire_unavailable", 503) from exc
        return principal, conversation

    def restore(self, raw, user, principal):
        need(self.enabled(user), "wire_denied", 403)
        outer = strict_json(raw, wire.WIRE_LIMIT)
        fields(outer, "account", "request_id", "iald_conv", "iald_transport")
        binding = wire.request_binding(outer)
        need(outer["account"] == principal, "account_changed", 409)
        scope = self.check(user, principal, outer["iald_conv"])
        env = outer["iald_transport"]
        fields(env, "protocol", "profile", "raw_bytes", "sha256", "base", "refs", "payload", "encoding")
        need(env["protocol"] == PROTOCOL and env["profile"] == PROFILE, "profile", 415)
        need(number(env["raw_bytes"], 1, wire.REQUEST_LIMIT) and matches(wire.SHA, env["sha256"]),
             "request_limit", 413)
        refs, base = env["refs"], env["base"]
        need(type(base) is str and type(refs) is list and len(refs) <= MAX_ITEMS and (base or refs),
             "empty_or_invalid_refs")
        if env["encoding"] == wire.CODEC:
            packet = env["payload"]
            need(type(packet) is dict and packet.get("protocol") == wire.PROTOCOL and
                 number(packet.get("raw_bytes"), 1, env["raw_bytes"]), "inner_limit", 413)
            plain = wire.decode_envelope(packet, principal, binding, env["raw_bytes"])
            obj = strict_json(plain, env["raw_bytes"])
        else:
            need(env["encoding"] == "identity", "encoding", 415)
            obj = env["payload"]
        need(type(obj) is dict and obj.get("account") == principal and wire.request_binding(obj) == binding
             and "iald_transport" not in obj and "private_handle" not in obj
             and obj.get("conversation_id", scope[1]) == scope[1], "payload_binding", 409)
        messages = obj.get("messages")
        need(type(messages) is list and 1 <= len(messages) <= 1000, "messages")
        if base:
            need(base in self.bases and type(messages[0]) is dict and messages[0].get("role") == "system"
                 and type(messages[0].get("content")) is str, "base_unavailable", 409)
            messages[0]["content"] = self.bases[base] + messages[0]["content"]
        try:
            budget = env["raw_bytes"] - len(dump(obj))
            need(budget >= 0, "expansion_limit", 413)
            self.blocks.hydrate(scope, messages, refs, budget)
            restored = dump(obj)
        except (UnicodeError, RecursionError) as exc:
            raise WireError("invalid_utf8_json") from exc
        need(len(restored) == env["raw_bytes"] and digest(restored) == env["sha256"], "request_hash", 409)
        self.check(user, *scope)
        return strict_json(restored, wire.REQUEST_LIMIT)


def register(app, *, account_key, allowed, public_scope, origin_ok, manifest_path, blocks=None):
    """Register before serving. A broken trusted pack must never break legacy chat."""
    from flask import request, session
    try:
        bases = load_bases(manifest_path)
    except Exception:
        app.logger.error("iald_wire: trusted ACOM pack refused; dictionary unavailable")
        bases = {}
    pilot = Pilot(account_key=account_key, allowed=allowed, public_scope=public_scope,
                  origin_ok=origin_ok, bases=bases, blocks=blocks or Blocks())
    app.extensions["iald_pilot_wire"] = pilot
    capacity = threading.BoundedSemaphore(2)

    def reply(body, status=200):
        return app.response_class(dump(body), status=status, mimetype="application/json",
                                  headers={"Cache-Control": "private, no-store"})

    @app.post("/api/iald/wire/<operation>")
    def pilot_control(operation):
        user = session.get("username", "")
        if not capacity.acquire(blocking=False):
            return reply(dict(error="wire_busy"), 503)
        try:
            need(pilot.enabled(user) and session.get("authenticated") is True, "wire_denied", 403)
            need(operation in ("plan", "block", "drop"), "wire_operation", 404)
            binary = operation == "block"
            need(request.mimetype == ("application/octet-stream" if binary else "application/json")
                 and not request.headers.get("Content-Encoding"), "wire_type", 415)
            limit = BLOCK + MAX_HEADER + 4 if binary else 16384
            need(number(request.content_length, 1, limit), "wire_limit", 413)
            raw = request.get_data(cache=False)
            need(len(raw) == request.content_length, "wire_length")
            common = ("account", "iald_conv", "protocol")
            if binary:
                offset = 4 + int.from_bytes(raw[:4], "big")
                need(4 < offset < len(raw), "header")
                header = strict_json(raw[4:offset], MAX_HEADER)
                fields(header, *common, "ref", "index", "sha256")
            else:
                header = strict_json(raw, limit)
                fields(header, *common, *(("items",) if operation == "plan" else ()))
            need(header["protocol"] == PROTOCOL, "wire_profile", 415)
            scope = pilot.check(user, header["account"], header["iald_conv"])
            if operation == "plan":
                try:
                    result = dict(slots=pilot.blocks.plan(scope, header["items"]))
                except WireError as exc:
                    if exc.code != "wire_capacity":
                        raise
                    # A negotiated refusal before transfer is not a partial ACK.
                    result = dict(available=False, reason="wire_capacity")
            elif binary:
                result = pilot.blocks.put(scope, header["ref"], header["index"], header["sha256"], raw[offset:])
            else:
                pilot.blocks.purge(*scope)
                result = dict(dropped=True)
            try:
                pilot.check(user, *scope)
            except WireError:
                pilot.blocks.purge(*scope)
                raise
            return reply(dict(protocol=PROTOCOL, account=scope[0], iald_conv=scope[1], **result))
        except WireError as exc:
            return reply(dict(error=exc.code, no_dispatch_this_submission=True, automatic_retry=False), exc.status)
        finally:
            capacity.release()
    return pilot

