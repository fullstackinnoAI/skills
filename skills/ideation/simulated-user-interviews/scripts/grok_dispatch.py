"""Trigger preconfigured Grok Bot routines. No keys or URLs in the browser."""
import json
import os
import re
import secrets
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlsplit


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def settings(seat):
    if not re.fullmatch(r"B(0[1-9]|10)", seat):
        raise ValueError("席位编号无效")
    url = os.environ.get("FSI_GROK_" + seat + "_URL", "").strip()
    key = os.environ.get("FSI_GROK_" + seat + "_KEY", "").strip()
    parsed = urlsplit(url)
    domain = parsed.hostname or ""
    trusted = any(domain == host or domain.endswith("." + host)
                  for host in ("grok.com", "x.ai"))
    if (parsed.scheme != "https" or not trusted or parsed.port not in (443, None)
            or parsed.username is not None or parsed.password is not None
            or parsed.fragment or not parsed.path.strip("/") or not key
            or any(ch.isspace() for ch in key + url) or "\\" in url):
        raise ValueError(seat + " 的 Routine 未配置或地址不符合要求")
    return url, key


def available():
    urls = set()
    for i in range(1, 11):
        try:
            url, _ = settings("B%02d" % i)
        except ValueError:
            break
        if url in urls:
            break
        urls.add(url)
    return len(urls)


def send(url, token, body):
    req = urllib.request.Request(url, data=json.dumps(body, ensure_ascii=False).encode(),
                                headers={"Authorization": "Bearer " + token,
                                         "Content-Type": "application/json"}, method="POST")
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect())
    with opener.open(req, timeout=20) as response:
        return response.status


def dispatch(data, messages_for, sender=send):
    """Only call after local validation and explicit per-batch authorization."""
    if not 5 <= len(data["seats"]) <= 10:
        raise ValueError("需要 5 到 10 个独立席位")
    batch = secrets.token_hex(8)
    jobs = []
    used = set()
    for seat in data["seats"]:
        url, secret = settings(seat["id"])
        if url in used:
            raise ValueError("不同席位必须对应不同的 Routine URL")
        used.add(url)
        body = {"batch": batch, "id": seat["id"], "kind": "simulation-only",
                "messages": messages_for(data, seat)}
        jobs.append((url, secret, body))

    def trigger(job):
        url, key, body = job
        try:
            code = sender(url, key, body)
            state = "accepted" if code == 200 else "not_accepted"
        except Exception:
            # Timeouts can occur after delivery. Never retry blindly.
            state = "unknown"
        return {"id":body["id"],"status":state}

    with ThreadPoolExecutor(max_workers=5) as pool:
        return {"batch":batch,"receipts":list(pool.map(trigger,jobs))}
