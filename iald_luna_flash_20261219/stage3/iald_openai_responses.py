"""One ResponsesAdapter per generation. Only wrap the adapter in http_call."""
import copy
import json
import math
import re
import threading

import requests
from jsonschema import Draft202012Validator

URL = "https://api.openai.com/v1/responses"
MODEL = "gpt-6-luna"


class AdapterError(RuntimeError):
    """Safe local diagnostic, never interpolate remote data."""


def check(condition, code="invalid_wire"):
    if not condition:
        raise AdapterError("luna_" + code)


def unique(pairs):
    result = {}
    for key, value in pairs:
        check(key not in result, "duplicate_key")
        result[key] = value
    return result


def number(value):
    result = float(value)
    check(math.isfinite(result))
    return result


def parse(raw):
    return json.loads(raw, object_pairs_hook=unique, parse_constant=number, parse_float=number)


def message(m):
    role, content = m["role"], m["content"]
    check(role in ("system", "developer", "assistant", "user") and not m.get("tool_calls"), "history")
    if isinstance(content, list):
        parts = []
        for part in content:
            if part["type"] == "text" and isinstance(part["text"], str):
                parts.append(dict(type="input_text", text=part["text"]))
            else:
                check(role == "user" and part["type"] == "image_url", "content")
                image = part["image_url"]
                check(image["url"].startswith(("data:image/", "https://")), "image")
                parts.append(dict(type="input_image", image_url=image["url"],
                                  detail=image.get("detail", "auto")))
        content = parts
    check(isinstance(content, (str, list)), "content")
    return dict(role=role, content=content)


def stable_prefix(messages):
    # project_messages replaces the operational suffix on each agent round.
    result = list(messages)
    for i, m in enumerate(result):
        if m["role"] in ("system", "developer") and isinstance(m["content"], str):
            base, marker, rest = m["content"].partition("\n<IALD_COMMON_MEMORY_V1>\n")
            if marker:
                check(rest.endswith("\n</IALD_COMMON_MEMORY_V1>"), "memory")
                result[i] = dict(m, content=base + marker)
            break
    return result


def schema_guard(value):
    if isinstance(value, dict):
        for key, child in value.items():
            if key in ("$ref", "$dynamicRef", "$recursiveRef"):
                check(isinstance(child, str) and child.startswith("#"), "external_reference")
            schema_guard(child)
    elif isinstance(value, list):
        for child in value:
            schema_guard(child)


def build(payload, items):
    check(payload["model"] == MODEL and payload.get("store", False) is False, "configuration")
    effort = payload.get("reasoning_effort") or "low"
    if effort in ("none", "minimal"):
        effort = "low"
    check(effort in ("low", "medium", "high", "xhigh", "max"), "effort")
    limit = payload["max_completion_tokens"]
    check(type(limit) is int and limit > 0, "limit")
    body = dict(model=MODEL, input=items, stream=True, store=False, truncation="disabled",
                reasoning={"effort": effort}, include=["reasoning.encrypted_content"],
                max_output_tokens=limit, parallel_tool_calls=False)
    for k in ("prompt_cache_key", "safety_identifier", "parallel_tool_calls"):
        if k in payload:
            body[k] = payload[k]
    validators = {}
    for tool in payload.get("tools") or []:
        check(tool["type"] == "function", "tool_type")
        fn = tool["function"]
        name = fn["name"]
        check(re.fullmatch(r"[A-Za-z0-9_-]{1,64}", name) and name not in validators, "tool_name")
        params = fn.get("parameters", {"type": "object", "additionalProperties": False})
        schema_guard(params)
        Draft202012Validator.check_schema(params)
        validators[name] = Draft202012Validator(params)
        body.setdefault("tools", []).append(dict(type="function", name=name,
            description=fn.get("description", ""), parameters=params, strict=fn.get("strict", False)))
    choice = payload.get("tool_choice", "auto" if validators else "none")
    check(choice in ("auto", "required", "none") and (validators or choice == "none"), "choice")
    if validators:
        body["tool_choice"] = choice
    return body, validators


def usage(u):
    inp, out = u["input_tokens"], u["output_tokens"]
    cached = u["input_tokens_details"]["cached_tokens"]
    reasoning = u.get("output_tokens_details", {}).get("reasoning_tokens", 0)
    total = u["total_tokens"]
    check(all(type(n) is int and n >= 0 for n in (inp, out, cached, reasoning, total))
          and cached <= inp and reasoning <= out and total == inp + out, "usage")
    return dict(prompt_tokens=inp, completion_tokens=out, total_tokens=total,
                prompt_tokens_details={k:v for k,v in u["input_tokens_details"].items()
                                       if k in ("cached_tokens","cache_write_tokens","cache_write_tokens_details")},
                completion_tokens_details={"reasoning_tokens": reasoning})


def validate(response, validators, choice, previous):
    check(response["status"] == "completed" and response.get("error") is None
          and response.get("incomplete_details") is None, "not_completed")
    check(response["model"] == MODEL, "model")
    calls, texts, ids = [], [], set(previous)
    refused = False
    check(isinstance(response["output"], list), "items")
    for item in response["output"]:
        kind = item["type"]
        check(item.get("status", "completed") == "completed", "item")
        if kind == "reasoning":
            check(isinstance(item.get("encrypted_content"), str) and item["encrypted_content"], "encrypted")
        elif kind == "message":
            check(item["role"] == "assistant")
            for part in item["content"]:
                check(part["type"] in ("output_text", "refusal"))
                refused |= part["type"] == "refusal"
                texts.append(part["refusal" if part["type"] == "refusal" else "text"])
        else:
            check(kind == "function_call" and choice != "none", "unexpected_tool")
            check(item.get("status") == "completed", "call_status")
            name, cid, args = item["name"], item["call_id"], item["arguments"]
            check(name in validators and isinstance(cid, str) and cid.strip() and cid not in ids, "call")
            ids.add(cid)
            check(isinstance(args, str), "arguments")
            obj = parse(args)
            check(isinstance(obj, dict) and validators[name].is_valid(obj), "schema")
            calls.append(dict(type="function", id=cid, function=dict(name=name, arguments=args)))
    text = "".join(texts)
    check(not (refused and calls) and (calls or text.strip()), "empty_or_mixed")
    check(choice != "required" or calls or refused, "required")
    return text, calls


def events(source):
    data = []
    event = ""
    for line in source.iter_lines(decode_unicode=False):
        if not line:
            if data:
                value = parse(b"\n".join(data).decode("utf-8"))
                check(not event or value["type"] == event, "event")
                yield value
            event, data = "", []
        elif line.startswith(b"data:"):
            data.append(line[5:].lstrip())
        elif line.startswith(b"event:"):
            event = line[6:].strip().decode("ascii")
        else:
            check(line.startswith((b":", b"id:", b"retry:")), "sse")
    raise AdapterError("luna_missing_completed")


def frame(delta, finish=None, **extra):
    value = dict(choices=[dict(index=0, delta=delta, finish_reason=finish)], **extra)
    return b"data: " + json.dumps(value, separators=(",", ":")).encode("ascii") + b"\n\n"


class ChatStream:
    status_code = 200
    headers = {"Content-Type": "text/event-stream; charset=utf-8"}

    def __init__(self, source, session, chunks):
        self._source, self._session, self._chunks = source, session, chunks

    def close(self):
        try:
            self._source.close()
        finally:
            self._session.close()

    def iter_lines(self, decode_unicode=False, **kwargs):
        try:
            for chunk in self._chunks:
                for line in chunk.splitlines():
                    yield line.decode("utf-8") if decode_unicode else line
        except AdapterError:
            raise
        except requests.exceptions.Timeout:
            raise AdapterError("luna_timeout") from None
        except requests.exceptions.RequestException as exc:
            # requests may wrap urllib3 ReadTimeoutError in ConnectionError.
            if exc.args and type(exc.args[0]).__name__ == "ReadTimeoutError":
                raise AdapterError("luna_timeout") from None
            raise AdapterError("luna_stream_transport") from None
        except Exception:
            raise AdapterError("luna_invalid_stream") from None
        finally:
            self.close()


class ResponsesAdapter:
    def __init__(self, api_key):
        check(isinstance(api_key, str) and api_key.strip() and not re.search(r"\s", api_key), "key")
        self._key = api_key
        self._lock = threading.Lock()
        self._ready = True
        self._prefix = None
        self._rounds = []
        self._seen = set()

    def _input(self, messages):
        if self._prefix is None:
            self._prefix = stable_prefix(messages)
        n = len(self._prefix)
        check(n and stable_prefix(messages[:n]) == self._prefix, "prefix_changed")
        items = [message(m) for m in messages[:n]]
        for turn in self._rounds:
            assistant = messages[n]
            check(assistant["role"] == "assistant" and assistant["tool_calls"] == turn["calls"]
                  and (assistant.get("content") or "") == turn["text"], "history_changed")
            items.extend(turn["output"])
            n += 1
            outputs = []
            for call in turn["calls"]:
                m = messages[n]
                check(m["role"] == "tool" and m["tool_call_id"] == call["id"]
                      and isinstance(m["content"], str), "tool_output")
                outputs.append(dict(type="function_call_output", call_id=call["id"], output=m["content"]))
                n += 1
            check(turn.setdefault("results", outputs) == outputs, "results_changed")
            items.extend(outputs)
        check(n == len(messages), "unexpected_history")
        return items

    def _translate(self, source, validators, choice, parallel):
        emitted = []
        response_id = None
        finished_calls = {}
        for event in events(source):
            kind = event["type"]
            metadata = event.get("response")
            if metadata is not None and ("model" in metadata or "usage" in metadata or
                                         kind in ("response.created", "response.completed")):
                check(metadata.get("model") == MODEL, "model")
            if kind == "response.completed":
                check(metadata and metadata.get("model") == MODEL, "model")
            if kind == "response.created":
                check(response_id is None)
                response_id = event["response"]["id"]
            elif kind == "response.output_item.done":
                item = event["item"]
                if item["type"] == "function_call":
                    index = event["output_index"]
                    check(type(index) is int and index >= 0 and index not in finished_calls, "call_index")
                    finished_calls[index] = item
            elif kind in ("response.output_text.delta", "response.refusal.delta"):
                part = event["delta"]
                check(isinstance(part, str))
                emitted.append(part)
                yield frame({"content": part})
            elif kind in ("response.failed", "response.incomplete", "error", "response.cancelled"):
                failed = event.get("response") or {}
                if failed.get("usage"):
                    yield frame({}, usage=usage(failed["usage"]))
                raise AdapterError("luna_" + kind.split(".")[-1])
            elif kind == "response.completed":
                result = event["response"]
                check(isinstance(result["id"], str) and result["id"] and (response_id is None or response_id == result["id"]), "identity")
                counts = usage(result["usage"])
                yield frame({}, usage=counts)
                text, calls = validate(result, validators, choice, self._seen)
                for index, item in finished_calls.items():
                    check(result["output"][index] == item, "call_mismatch")
                check(len(calls) <= 1 or parallel, "parallel_calls")
                prefix = "".join(emitted)
                check(text.startswith(prefix), "text_mismatch")
                if len(text) > len(prefix):
                    yield frame({"content": text[len(prefix):]})
                delta = {}
                if calls:
                    delta["tool_calls"] = [dict(c, index=i) for i, c in enumerate(calls)]
                    self._seen.update(c["id"] for c in calls)
                    self._rounds.append(dict(output=result["output"], text=text, calls=calls))
                else:
                    self._rounds.clear()
                    self._prefix = None
                yield frame(delta, "tool_calls" if calls else "stop")
                with self._lock:
                    self._ready = bool(calls)
                yield b"data: [DONE]\n\n"
                return
            else:
                check(kind.startswith("response."), "event")

    def __call__(self, payload, timeout=None):
        with self._lock:
            check(self._ready, "replay_or_busy")
            self._ready = False
        try:
            payload = copy.deepcopy(payload)
            body, validators = build(payload, self._input(payload["messages"]))
        except AdapterError:
            raise
        except Exception:
            raise AdapterError("luna_invalid_payload") from None
        session = requests.Session()
        session.trust_env = False
        try:
            source = session.post(URL, json=body, headers={"Authorization": "Bearer " + self._key,
                "Accept": "text/event-stream"}, timeout=timeout or (10, 600),
                stream=True, allow_redirects=False, verify=True)
        except Exception as exc:
            session.close()
            if isinstance(exc, requests.exceptions.Timeout):
                raise AdapterError("luna_timeout") from None
            raise AdapterError("luna_transport") from None
        if source.status_code != 200:
            status = source.status_code
            code = f"luna_http_{status}"
            # Only let the original narrow, unprocessed refusal list through.
            # Recovery.inspect still requires durable receipt and a first send.
            if status in (401, 403, 404, 429):
                try:
                    from iald_auto_recovery import refusal_code
                    code = refusal_code(source) or code
                except Exception:
                    pass
            source.close()
            session.close()
            # Never expose upstream headers, bodies, prepared requests or retry hints.
            error = requests.Response()
            error.status_code = status if 400 <= status <= 599 else 502
            error.headers["Content-Type"] = "application/json"
            error._content = json.dumps({"error": {"code": code,
                "message": "Responses request rejected"}}).encode()
            error._content_consumed = True
            return error
        return ChatStream(source, session, self._translate(source, validators, body.get("tool_choice", "none"),
                                                                    body.get("parallel_tool_calls", True)))
