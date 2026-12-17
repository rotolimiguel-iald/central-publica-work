import copy
import unittest
from unittest.mock import patch
from fixture import (Fixture, pw, body, wrapper, packet, dump, descriptor, COMMON, OWNER, OTHER, MANIFEST)
import iald_wire_bases

PLAN = "/api/iald/wire/plan"
BLOCK = "/api/iald/wire/block"
TEXT = "\n\n[ARQUIVO: teste]\nAção Ψ\n[FIM]\n"


class Wire(unittest.TestCase):
    def setUp(self):
        self.f = Fixture()
        self.addCleanup(self.f.close)

    def document(self, complete=True):
        b = TEXT.encode()
        slot = self.f.plan(b,"text").json["slots"][0]
        if complete:
            self.assertTrue(self.f.put(slot,b).json["complete"])
        return wrapper(slot, TEXT)

    def test_admission_restored_and_worker(self):
        self.assertEqual(self.f.chat(self.document()).status_code,202)
        self.assertEqual(self.f.seen[0]["messages"][0]["content"], TEXT)
        self.assertEqual(self.f.sent[0]["messages"], self.f.seen[0]["messages"])
        self.assertNotIn("iald_transport", self.f.sent[0])

    def test_disabled_legacy_and_denied(self):
        outer = self.document()
        self.f.on = False
        self.assertNotIn("wire", self.f.client.get("/api/chat-jobs/session").json)
        self.assertEqual(self.f.chat(outer).status_code,403)
        self.assertEqual(self.f.plan(b"x").status_code,403)
        self.assertEqual(self.f.chat(body(),origin=False).status_code,202)
        legacy = pw.wire.request_candidate(dump(body("x"*50000)), OWNER)
        self.assertIn(b"iald_transport",legacy)
        self.assertEqual(self.f.chat(legacy).status_code,202)

    def test_no_auth_or_origin(self):
        obj = {**COMMON,"items":[descriptor(b"x")]}
        self.assertEqual(self.f.post(PLAN,obj,origin=False).status_code,403)
        for user in ("","other"):
            self.f.user = user
            self.assertEqual(self.f.plan(b"x").status_code,403)
        self.assertFalse(self.f.blocks.slots)

    def test_unavailable_authorizer(self):
        self.f.pilot.allowed = lambda *a: 1/0
        self.assertEqual(self.f.plan(b"x").status_code,403)
        self.assertNotIn("wire", self.f.client.get("/api/chat-jobs/session").json)

    def test_conversation_and_generation(self):
        outer = self.document()
        slot = outer["iald_transport"]["refs"][0]
        self.assertEqual(self.f.put(slot,TEXT.encode(),conversation="other").status_code,410)
        self.assertEqual(self.f.chat(wrapper(slot,TEXT,"other")).status_code,410)
        self.f.account = OTHER
        self.assertEqual(self.f.chat(outer).status_code,409)
        self.assertEqual(self.f.put(slot,TEXT.encode(),account=OTHER).status_code,410)
        other = self.f.plan(TEXT.encode(),"text",account=OTHER).json["slots"][0]
        self.assertNotEqual(other["ref"],slot["ref"])
        self.assertFalse(other["have"])
        self.assertFalse(self.f.submitted)

    def test_private_conversation(self):
        outer = self.document()
        self.f.public = False
        self.assertEqual(self.f.plan(b"x").status_code,403)
        self.assertEqual(self.f.chat(outer).status_code,403)
        self.assertFalse(self.f.submitted)

    def test_expiry_and_drop(self):
        outer = self.document()
        self.f.seconds += pw.TTL
        self.assertEqual(self.f.chat(outer).status_code,410)
        second = self.document()
        self.assertNotEqual(second["iald_transport"]["refs"],outer["iald_transport"]["refs"])
        self.assertTrue(self.f.post("/api/iald/wire/drop",COMMON).json["dropped"])
        self.assertEqual(self.f.chat(second).status_code,410)

    def test_conversation_delete(self):
        obj = self.document()
        self.assertEqual(self.f.post("/api/chat-jobs/conversations/synthetic/delete",{}).status_code,200)
        self.assertEqual(self.f.chat(obj).status_code,410)

    def test_order_resume_and_conflict(self):
        raw = b"x"*pw.BLOCK+b"yz"
        slot = self.f.plan(raw).json["slots"][0]
        self.assertFalse(self.f.put(slot,b"yz",1).json["complete"])
        self.assertFalse(self.f.put(slot,b"yz",1).json["complete"])
        self.assertEqual(self.f.put(slot,b"xx",1).status_code,409)
        self.assertEqual(self.f.plan(raw).json["slots"][0]["have"],[1])
        self.assertTrue(self.f.put(slot,raw[:pw.BLOCK]).json["complete"])
        self.assertTrue(self.f.put(slot,b"yz",1).json["complete"])
        self.assertEqual(self.f.put(slot,b"yz",2).status_code,400)

    def test_corrupt_frame_and_total(self):
        slot = self.f.plan(b"xyz").json["slots"][0]
        blob = packet(slot,b"xyz")
        self.assertEqual(self.f.post(BLOCK,blob[:-1]+b"0",True).json["error"],"block_hash")
        self.assertEqual(self.f.put(slot,b"xyZ").json["error"],"attachment_hash")
        self.assertFalse(self.f.blocks.slots)
        self.assertEqual(self.f.post(BLOCK,b"123",True).status_code,400)

    def test_full_request_integrity(self):
        outer = self.document()
        for part in ("request_id","iald_conv","content","digest","shadow","refs","nested"):
            obj = copy.deepcopy(outer)
            e = obj["iald_transport"]
            if part in ("request_id","iald_conv"): obj[part] = "abc"
            if part == "content": e["payload"]["messages"][0]["content"]="!"
            if part == "digest": e["sha256"] = "e"*64
            if part == "shadow": e["payload"]["conversation_id"]="other"
            if part == "refs": e["refs"] *= 2
            if part == "nested": e["payload"]["iald_transport"]={}
            self.assertGreaterEqual(self.f.chat(obj).status_code,400,part)
        self.assertFalse(self.f.seen)

    def test_limit_and_schema(self):
        self.assertEqual(self.f.plan(b"x","audio/mp3").status_code,400)
        self.assertEqual(self.f.plan(b"x",extra=True).status_code,400)
        self.assertEqual(self.f.plan(b"x",protocol="unsupported").status_code,415)
        self.assertEqual(self.f.post(PLAN,b'{"account":"a","account":"a"}').status_code,400)
        self.assertEqual(self.f.plan(b"x",items=[dict(kind="text",size=2000001,sha256="f"*64)]).status_code,413)
        self.assertEqual(self.f.post(PLAN,b"x"*16385).status_code,413)
        with patch.object(pw,"MAX_RESERVED",2):
            self.assertEqual(self.f.plan(b"abc").json["reason"],"wire_capacity")
        self.assertFalse(self.f.blocks.slots)

    def test_reservations_reclaim_only_unused_offers(self):
        with patch.object(pw, "MAX_RESERVED", 4):
            self.f.plan(b"1234")
            slot = self.f.plan(b"abcd").json["slots"][0]
            self.assertTrue(self.f.put(slot,b"abcd").json["complete"])
            self.assertFalse(self.f.plan(b"wxyz").json["available"])
            self.assertTrue(self.f.plan(b"abcd").json["slots"][0]["complete"])

    def test_origin_checked_on_ingress_not_synthetic_worker(self):
        from flask import request
        self.f.pilot.origin_ok = lambda: request.path != "/v1/chat/completions"
        self.assertEqual(self.f.chat(self.document()).status_code,202)

    def test_incomplete_and_privilege(self):
        outer = self.document(False)
        self.assertEqual(self.f.chat(outer).status_code,409)
        outer["iald_transport"]["payload"]["messages"][0]["role"]="system"
        self.assertEqual(self.f.chat(outer).status_code,400)

    def test_no_arbitrary_acom_decoder(self):
        outer = self.document()
        with patch.object(pw.bz2,"BZ2Decompressor",side_effect=AssertionError):
            outer["iald_transport"]["encoding"]="acom-exata-base64"
            self.assertEqual(self.f.chat(outer).status_code,415)
            outer["iald_transport"].update(encoding="identity",base="f"*64)
            self.assertEqual(self.f.chat(outer).status_code,409)

    def test_invalid_local_pins(self):
        key, n, pin, blob = iald_wire_bases.PACKS[0]
        with patch.object(iald_wire_bases,"PACKS",[(key,n,"0"*64,blob)]):
            with self.assertRaises(pw.WireError): pw.load_bases(MANIFEST)
        with patch.object(iald_wire_bases,"MANIFEST_SHA256","0"*64):
            with self.assertRaises(pw.WireError): pw.load_bases(MANIFEST)

    def test_admission_guard_not_bypassed(self):
        for key, status in (("audio",415),("blocked_for_test",403)):
            obj = self.document()
            env = obj["iald_transport"]
            env["payload"][key] = True
            final = dump({**body(TEXT),key:True})
            env.update(sha256=pw.digest(final),raw_bytes=len(final))
            self.assertEqual(self.f.chat(obj).status_code,status)
        self.assertFalse(self.f.submitted)

    def test_deflate_bounded(self):
        obj = self.document()
        env = obj["iald_transport"]
        env.update(encoding=pw.wire.CODEC, payload={"protocol":pw.wire.PROTOCOL, "raw_bytes":pw.wire.REQUEST_LIMIT+1})
        self.assertEqual(self.f.chat(obj).status_code,413)


if __name__ == "__main__":
    unittest.main(verbosity=2)

