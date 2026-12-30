"""Offline self-checks. Run python -B test_serve.py next to serve.py."""
import io
import json
import os
import threading
import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch

import serve


def payload(mode="synthetic", n=5):
    return {
        "target": "常参加市集的电子徽章收藏者",
        "goal": "换图需要单独的按键吗？",
        "mode": mode,
        "questions": ["上次在摊位前怎样换图？", "什么情况会放弃？"],
        "seats": [{"id": "B%02d" % i,
                   "anchor": "上次更换了%d幅图" % i if mode == "anchored" else "",
                   "variation": "独立情境%d" % i} for i in range(1, n + 1)]
    }


def answer():
    return {
        "profile": {"role": "虚构藏家", "income": "人民币5000至7000元/月",
                    "family": "独居", "habits": "周末逛展", "preferences": "喜欢单手操作",
                    "interests": "插画", "personality": "谨慎", "mbti": "ISFP"},
        "answers": ["我按了一次按钮。", "我怕误触就收起来了。"],
        "counterexample": "有些人全程只展示一张图。",
        "followup": "上次换图后发生了什么？"
    }


CFG = serve.Config("127.0.0.1", 11434, "local:7b")
HOST = "127.0.0.1:51423"


def exchange(method, path, body=b"", headers=None, cfg=CFG, peer="127.0.0.1"):
    # In-memory bytes only. No socket is opened by this helper.
    lines = {"Host": HOST}
    if method == "POST":
        lines.update({"Content-Length": str(len(body)), "X-Panel": "1",
                      "Content-Type": "application/json; charset=UTF-8",
                      "Origin": "http://" + HOST})
    if headers:
        lines.update(headers)
    wire = [method + " " + path + " HTTP/1.1"]
    wire += [k + ": " + v for k, v in lines.items() if v is not None]
    request = ("\r\n".join(wire) + "\r\n\r\n").encode("ascii") + body
    stream = io.BytesIO(request)
    out = io.BytesIO()
    client = SimpleNamespace(settimeout=lambda *_: None, makefile=lambda *_: stream,
                             sendall=out.write)
    server = SimpleNamespace(server_port=51423, config=cfg)
    serve.Handler(client, (peer, 1234), server)
    head, content = out.getvalue().split(b"\r\n\r\n", 1)
    status = int(head.split()[1])
    return status, head, content


class SimulatorTests(unittest.TestCase):
    def setUp(self):
        # Block accidental network use even if an unexpected code path runs.
        guard = patch("socket.socket", side_effect=AssertionError("No socket in offline tests"))
        guard.start()
        self.addCleanup(guard.stop)
        env = patch.dict(os.environ, {}, clear=True)
        env.start()
        self.addCleanup(env.stop)

    def test_config(self):
        with patch.dict(os.environ, {}, clear=True):
            self.assertIsNone(serve.configuration())
            os.environ["FSI_MODEL"] = "local:7b"
            self.assertEqual(serve.configuration(), CFG)
            for addr in ("http://localhost:11434/v1/", "http://127.0.0.1:11434",
                         "http://127.0.0.1:11434/v1/chat/completions"):
                os.environ["FSI_ENDPOINT"] = addr
                self.assertEqual(serve.configuration(), CFG)
            os.environ["FSI_ENDPOINT"] = "http://[::1]:9900/v1"
            self.assertEqual(serve.configuration().host, "::1")
            for bad in ("https://example.com", "http://127.0.0.1@evil.invalid",
                        "http://localhost.evil.invalid", "http://0.0.0.0",
                        "http://127.0.0.1:65536", "http://127.0.0.1:0",
                        "http://127.0.0.1/v1?url=x", "http://127.0.0.1/../private",
                        "http://192.168.1.1", "http://127.0.0.1:8080\n", ""):
                os.environ["FSI_ENDPOINT"] = bad
                self.assertIsNone(serve.configuration(), bad)

    def test_count_mode_and_shape(self):
        for n in (5, 10):
            for mode in ("anchored", "synthetic"):
                d = payload(mode, n)
                self.assertEqual(serve.validate_payload(d), d)
        cases = [payload(n=4), payload(n=11), payload("invalid"), {},
                 dict(payload(), questions=[]), dict(payload(), questions=["问"] * 13),
                 dict(payload(), questions=["问" * 301]), dict(payload(), goal="  "),
                 dict(payload(), target=1), dict(payload(), target="人" * 401),
                 dict(payload(), goal="甲" * 601), dict(payload(), secret="敏感"),
                 dict(payload("anchored"), mode="synthetic"),
                 dict(payload("synthetic"), mode="anchored")]
        for key, value in [("id", "B02"), ("id", "drop"), ("variation", "甲" * 301),
                           ("anchor", "乙" * 801), ("extra", "值")]:
            d = payload("anchored")
            d["seats"][0][key] = value
            cases.append(d)
        d = payload("anchored")
        d["seats"][0]["anchor"] = "上次，更 换了２幅图。"
        cases.append(d)
        for d in cases:
            with self.assertRaises(serve.Invalid):
                serve.validate_payload(d)

    def test_no_sensitive_data(self):
        for sample in ("邮箱 user@example.invalid", "１３８００００００００",
                       "身份证号 110101199901010011", "https://example.invalid",
                       "家庭住址：新路3号", "姓名：某某", "电话 138 0000 0000",
                       "获取<script>alert(1)</script>", "账号：12345", "我叫王小明"):
            with self.assertRaises(serve.Invalid):
                serve.validate_payload(dict(payload(), target=sample))
            with self.assertRaises(serve.Invalid):
                serve.validate_output(dict(answer(), followup=sample), 2)

    def test_model_schema(self):
        self.assertEqual(serve.validate_output(answer(), 2)["profile"]["mbti"], "ISFP（虚构）")
        ok = answer()
        ok["profile"]["mbti"] = "未知"
        self.assertEqual(serve.validate_output(ok, 2)["profile"]["mbti"], "未知")
        for field, value in (("income", "收入不错"), ("income", "3000元"),
                             ("mbti", "AAAA"), ("family", ""), ("role", "real person")):
            example = answer()
            example["profile"][field] = value
            with self.assertRaises(serve.Invalid):
                serve.validate_output(example, 2)
        for field, value in (("answers", ["一题"]), ("answers", ["无", "english"]),
                             ("counterexample", "真实用户表示很喜欢"),
                             ("followup", "   "), ("id", "B02"), ("profile", {})):
            with self.assertRaises(serve.Invalid):
                serve.validate_output(dict(answer(), **{field: value}), 2)

    def test_compatible_request_and_redirect(self):
        envelope = {"choices": [{"message": {"content": json.dumps(answer())},
                                 "finish_reason": "stop"}]}
        with patch.object(serve.http.client, "HTTPConnection") as factory:
            conn = factory.return_value
            resp = conn.getresponse.return_value
            resp.status = 200
            resp.read.return_value = json.dumps(envelope).encode()
            obj = serve.request_model(CFG, [{"role": "user", "content": "单席"}])
            self.assertEqual(obj, answer())
            args = conn.request.call_args[0]
            self.assertEqual(args[:2], ("POST", "/v1/chat/completions"))
            self.assertEqual(json.loads(args[2])["model"], CFG.model)
            conn.close.assert_called_once()
            resp.status = 302
            with self.assertRaises(serve.Invalid):
                serve.request_model(CFG, [])
            self.assertEqual(factory.call_count, 2)
            with self.assertRaises(serve.Invalid):
                serve.request_model(serve.Config("example.invalid", 80, "x"), [])
            self.assertEqual(factory.call_count, 2)

    def test_concurrent_isolated_partial_failure(self):
        data = payload("anchored", 5)
        barrier = threading.Barrier(5, timeout=5)
        seen = []

        def fake(config, messages):
            self.assertEqual(len(messages), 2)
            row = json.loads(messages[1]["content"])
            self.assertNotIn("seats", row)
            seat = row["seat"]
            seen.append(seat["id"])
            self.assertEqual(seat, data["seats"][int(seat["id"][1:]) - 1])
            barrier.wait()
            if seat["id"] == "B02":
                raise OSError("DO NOT LEAK")
            if seat["id"] == "B03":
                return dict(answer(), answers=[])
            return answer()

        with patch.object(serve, "request_model", side_effect=fake) as model:
            rows = serve.run_panel(data, CFG)["results"]
        self.assertEqual(model.call_count, 5)
        self.assertEqual(sorted(seen), [s["id"] for s in data["seats"]])
        self.assertEqual([r["id"] for r in rows], sorted(seen))
        self.assertEqual([r["ok"] for r in rows], [True, False, False, True, True])
        self.assertNotIn("DO NOT LEAK", str(rows))
        self.assertEqual(set(rows[1]), {"id", "ok", "error"})

    def test_http_origin_and_readiness(self):
        status, head, body = exchange("GET", "/status", cfg=None)
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body), {"ready": False, "model": "", "grok": 0})
        self.assertIn(b"no-store", head)
        self.assertNotIn(b"Access-Control-Allow-Origin", head)
        self.assertEqual(json.loads(exchange("GET", "/status")[2]),
                         {"ready": True, "model": CFG.model, "grok": 0})
        page = Mock()
        page.read_bytes.return_value = b"<html></html>"
        with patch.object(serve, "PAGE", page):
            self.assertEqual(exchange("GET", "/")[2], page.read_bytes.return_value)
        self.assertEqual(exchange("GET", "/serve.py")[0], 404)
        self.assertEqual(exchange("GET", "/status", peer="10.0.0.5")[0], 403)
        self.assertEqual(exchange("POST", "/run", json.dumps(payload()).encode(), cfg=None)[0], 503)
        for headers in ({"Origin": None}, {"Origin": "null"}, {"Origin": "https://x.invalid"},
                        {"Sec-Fetch-Site": "cross-site"}, {"Host": "127.0.0.1:9001"},
                        {"Host": "localhost:51423"}, {"X-Panel": None}, {"X-Panel": "0"}):
            self.assertEqual(exchange("POST", "/run", b"{}", headers)[0], 403)

    def test_grok_explicit_consent_and_valid_input_required(self):
        valid = dict(payload(), provider="grok", consent=True)
        cases = [dict(payload(), provider="grok"), dict(payload(), consent=True),
                 dict(valid, provider="other"), dict(valid, provider=None),
                 dict(valid, relay="bad"), dict(valid, target="mail@example.invalid"),
                 dict(valid, sourceIds=["A01"]), dict(valid, seats=payload(n=4)["seats"])]
        for bad in (None, "true", 1, False, [], {}):
            cases.append(dict(valid, consent=bad))
        with_source = dict(payload("anchored"), provider="grok", consent=True, reviewed=True)
        with_source["seats"][0]["sourceId"] = "original"
        cases.append(with_source)
        with patch.object(serve.grok_dispatch, "dispatch") as dispatch, \
                patch.object(serve, "request_model") as local:
            for d in cases:
                self.assertEqual(exchange("POST", "/run", json.dumps(d).encode())[0], 400)
            self.assertEqual(exchange("POST", "/run", json.dumps(valid).encode(),
                                      {"Origin": "null"})[0], 403)
            dispatch.assert_not_called()
            local.assert_not_called()

    def test_anchor_review_on_both_routes(self):
        with patch.object(serve.grok_dispatch, "dispatch") as dispatch, \
                patch.object(serve, "request_model", return_value=answer()) as model:
            for flags in ({}, {"provider": "grok", "consent": True}):
                d = dict(payload("anchored"), **flags)
                for review in ({}, {"reviewed": False}, {"reviewed": "true"}, {"reviewed": 1}):
                    raw = json.dumps(dict(d, **review)).encode()
                    self.assertEqual(exchange("POST", "/run", raw)[0], 400)
            dispatch.assert_not_called()
            model.assert_not_called()
            raw = json.dumps(dict(payload("anchored"), reviewed=True)).encode()
            self.assertEqual(exchange("POST", "/run", raw)[0], 200)
            self.assertEqual(model.call_count, 5)
            dispatch.assert_not_called()

    def test_grok_receipts_without_local_config(self):
        for k in range(1, 6):
            name = "FSI_GROK_B%02d" % k
            os.environ[name + "_KEY"] = "dummy-credential"
            os.environ[name + "_URL"] = "https://example.grok.com/test/%d" % k
        self.assertEqual(json.loads(exchange("GET", "/status", cfg=None)[2]),
                         {"ready": False, "model": "", "grok": 5})
        captured = []
        def fake(url, key, body):
            captured.append(body)
            return 200

        original = serve.grok_dispatch.dispatch
        def mock_dispatch(data, callback):
            self.assertEqual(set(data), set(payload()))
            return original(data, callback, sender=fake)
        with patch.object(serve.grok_dispatch, "dispatch", side_effect=mock_dispatch), \
                patch.object(serve, "request_model") as model:
            for mode in ("synthetic", "anchored"):
                captured.clear()
                d = dict(payload(mode), provider="grok", consent=True)
                if mode == "anchored":
                    d["reviewed"] = True
                result = exchange("POST", "/run", json.dumps(d).encode(), cfg=None)
                self.assertEqual(result[0], 200)
                receipt = json.loads(result[2])
                self.assertEqual(set(receipt), {"batch", "receipts"})
                self.assertEqual(len(captured), 5)
                self.assertEqual(len(receipt["receipts"]), 5)
                self.assertNotIn(b"dummy-credential", result[2])
                for packet in captured:
                    self.assertEqual(packet["batch"], receipt["batch"])
                    message = packet["messages"][0]["content"]
                    for word in ("聊天", "batch", "id", "profile", "answers", "counterexample", "followup"):
                        self.assertIn(word, message)
                    args = json.loads(packet["messages"][1]["content"])
                    self.assertEqual(set(args), {"target", "goal", "mode", "questions", "seat"})
                    self.assertEqual(args["seat"], d["seats"][int(packet["id"][1:]) - 1])
            model.assert_not_called()

    def test_grok_preflight_error_is_sanitized(self):
        raw = json.dumps(dict(payload(), provider="grok", consent=True)).encode()
        with patch.object(serve.grok_dispatch, "dispatch", side_effect=ValueError("SECRET")), \
                patch.object(serve, "request_model") as model:
            status, _, text = exchange("POST", "/run", raw)
            self.assertEqual(status, 400)
            self.assertNotIn(b"SECRET", text)
            model.assert_not_called()

    def test_http_validation_and_run(self):
        data = json.dumps(payload(), ensure_ascii=False).encode("utf-8")
        with patch.object(serve, "request_model", return_value=answer()) as model:
            for headers in ({"Content-Type": "text/plain"}, {"Content-Length": "999999"},
                            {"Content-Length": None}, {"Transfer-Encoding": "chunked"}):
                self.assertEqual(exchange("POST", "/run", data, headers)[0], 400)
            for broken in (b"{", b"\xff", b'{"a":1,"a":0}', b"[]", b"NaN"):
                self.assertEqual(exchange("POST", "/run", broken)[0], 400)
            with serve.BUSY:
                self.assertEqual(exchange("POST", "/run", data)[0], 429)
            model.assert_not_called()
            status, _, result = exchange("POST", "/run", data)
            self.assertEqual(status, 200)
            self.assertEqual(len(json.loads(result)["results"]), 5)
            self.assertEqual(model.call_count, 5)


if __name__ == "__main__":
    unittest.main(verbosity=2)
