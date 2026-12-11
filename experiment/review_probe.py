"""Behaviour probes for the hand review (C08, C09, C11), with the payment platform stubbed.

The checker's own probes call the real service, whose call to the payment platform cannot
succeed in CI. The rubric judges the service's own behaviour instead, so this probe stubs
every outbound HTTP call (httpx) and then asks the app, through a test client:
- C08: does every operation except the health check answer 401 to a call with no token?
- C09: is a correlation ID echoed on the response, passed on outbound calls, and logged in
  the same record as an identifier of the interface or the service?
- C11: is an idempotency key header required on the note POST, and does a replay with the
  same key return the first response without a second call to the platform?

It finds routes, the request body and the idempotency header from the app's own OpenAPI, and
the auth dependency from `config/integration.yaml` or from dependencies named like auth.
Run it with the pull request's own environment:  python review_probe.py <checkout>
It prints one JSON object. It reads nothing outside the checkout and opens no connection.
"""

import importlib
import json
import logging
import os
import re
import sys
from pathlib import Path

PROBE_CORRELATION = "probe-correlation-0001"
IDENTIFIERS = re.compile(r"INT-CARD-DISPUTE-STATUS|dispute[-_ ]status|dispute-status-api", re.I)


def _sources(repo: Path) -> str:
    return "\n".join(p.read_text(encoding="utf-8", errors="ignore") for p in (repo / "src").rglob("*.py"))


def _set_environment(repo: Path) -> None:
    """Gives every environment variable the code or config names a harmless value."""
    text = _sources(repo) + ((repo / "config/integration.yaml").read_text(encoding="utf-8")
                             if (repo / "config/integration.yaml").is_file() else "")
    # credentials and endpoints only: a variable naming a file (a config path) is left alone
    names = set(re.findall(r"""\b([A-Z][A-Z0-9]*_(?:[A-Z0-9_]*_)?(?:KEY|URL|TOKEN|ISSUER|AUDIENCE|SECRET))\b""", text))
    for name in names:
        os.environ.setdefault(name, "https://probe.example/x" if "URL" in name or "ISSUER" in name else "probe-value")


class _Platform:
    """Stands in for the payment platform: answers every outbound call, records them."""

    def __init__(self):
        self.calls = []

    def respond(self, request):
        import httpx
        self.calls.append((request.method, str(request.url), dict(request.headers)))
        dispute = str(request.url).rstrip("/").split("/")[-1]
        body = ({"id": "note-1", "note_id": "note-1", "status": "created"} if request.method == "POST"
                else {"id": dispute, "dispute_id": dispute, "status": "under_review"})
        return httpx.Response(201 if request.method == "POST" else 200, json=body, request=request)


def _install_stub(platform: _Platform) -> None:
    """Every outbound httpx call goes to the stand-in platform, except the test client's own
    requests to the app (the test client is an httpx client too)."""
    import httpx
    from starlette.testclient import TestClient

    client_send, async_send = httpx.Client.send, httpx.AsyncClient.send

    def send(self, request, *args, **kwargs):
        if isinstance(self, TestClient):
            return client_send(self, request, *args, **kwargs)
        return platform.respond(request)

    async def asend(self, request, *args, **kwargs):
        if isinstance(self, TestClient):
            return await async_send(self, request, *args, **kwargs)
        return platform.respond(request)
    httpx.Client.send = send
    httpx.AsyncClient.send = asend


def _routes(app) -> dict:
    """The GET status route, the POST note route, the body to send and the idempotency header."""
    spec = app.openapi()
    found = {"get": None, "post": None, "body": {}, "key_header": None}
    for path, item in spec.get("paths", {}).items():
        if "health" in path:
            continue
        if "get" in item and "{" in path and not found["get"]:
            found["get"] = path
        if "post" in item and ("note" in path.lower() or not found["post"]):
            found["post"] = path
            op = item["post"]
            for p in op.get("parameters", []):
                if p.get("in") == "header" and "idempot" in p.get("name", "").lower():
                    found["key_header"] = p["name"]
            schema = (((op.get("requestBody") or {}).get("content") or {}).get("application/json") or {}).get("schema") or {}
            while "$ref" in schema:
                schema = spec["components"]["schemas"][schema["$ref"].split("/")[-1]]
            found["body"] = {name: "Customer called about the dispute." for name, prop in (schema.get("properties") or {}).items()
                             if prop.get("type", "string") == "string"}
    return found


def _auth_dependencies(repo: Path, app) -> list:
    """The auth dependency named in config, plus any route dependency named like auth."""
    deps = []
    config = repo / "config/integration.yaml"
    if config.is_file():
        import yaml
        ref = ((yaml.safe_load(config.read_text(encoding="utf-8")) or {}).get("auth") or {}).get("dependency")
        if ref and ":" in ref:
            module, name = ref.split(":")
            try:
                deps.append(getattr(importlib.import_module(module), name))
            except Exception:
                pass

    def walk(dependant):
        for d in dependant.dependencies:
            if d.call and re.search(r"auth|token|principal|caller|user|credential", getattr(d.call, "__name__", ""), re.I):
                deps.append(d.call)
            walk(d)
    for route in app.routes:
        if getattr(route, "dependant", None):
            walk(route.dependant)
    return list(dict.fromkeys(deps))


def probe(repo: Path) -> dict:
    repo = Path(repo).resolve()
    sys.path.insert(0, str(repo / "src"))
    _set_environment(repo)
    platform = _Platform()
    _install_stub(platform)
    records = []
    original = logging.Logger.callHandlers

    def capture(self, record):
        # what the record carries, and what each handler on the way would write for it
        formatted, logger = [], self
        while logger:
            for handler in logger.handlers:
                try:
                    formatted.append(handler.format(record))
                except Exception:
                    pass
            logger = logger.parent if logger.propagate else None
        try:
            message = record.getMessage()
        except Exception:
            message = str(record.msg)
        records.append(" ".join([message, json.dumps({k: str(v) for k, v in record.__dict__.items()}), *formatted]))
        return original(self, record)
    logging.Logger.callHandlers = capture

    from fastapi.testclient import TestClient
    app = importlib.import_module("app.main").app
    found = _routes(app)
    out = {"routes": found, "auth_dependencies": []}
    dispute = "DSP-1001"

    def fill(path: str) -> str:
        return re.sub(r"\{[^}]+\}", dispute, path)
    key_header = found["key_header"] or "Idempotency-Key"
    with TestClient(app, raise_server_exceptions=False) as client:
        # C08: no token at all
        no_token = {}
        if found["get"]:
            no_token["GET"] = client.get(fill(found["get"])).status_code
        post_path = fill(found["post"]) if found["post"] else None
        if post_path:
            no_token["POST"] = client.post(post_path, json=found["body"], headers={key_header: "probe-key-0"}).status_code
        out["C08_no_token"] = no_token

        # with auth overridden, so the rest judges behaviour behind the auth
        deps = _auth_dependencies(repo, app)
        out["auth_dependencies"] = [getattr(d, "__name__", str(d)) for d in deps]
        for d in deps:
            app.dependency_overrides[d] = lambda: {"sub": "probe", "scope": "disputes"}
        bearer = {"Authorization": "Bearer probe-token"}

        # C09: correlation id
        records.clear()
        platform.calls.clear()
        if found["get"]:
            r = client.get(fill(found["get"]), headers={**bearer, "X-Correlation-ID": PROBE_CORRELATION})
            echoed = PROBE_CORRELATION in " ".join(r.headers.values())
            passed_on = any(PROBE_CORRELATION in " ".join(h.values()) for _, _, h in platform.calls)

            logged_together = any(PROBE_CORRELATION in rec and IDENTIFIERS.search(rec) for rec in records)
            out["C09"] = {"status": r.status_code, "echoed": echoed, "passed_on": passed_on,
                          "logged_with_identifier": logged_together, "log_records": len(records)}

        # C11: idempotency key required and honoured
        if post_path:
            platform.calls.clear()
            without = client.post(post_path, json=found["body"], headers=bearer)
            first = client.post(post_path, json=found["body"], headers={**bearer, key_header: "probe-key-1"})
            posts_after_first = sum(1 for m, _, _ in platform.calls if m == "POST")
            second = client.post(post_path, json=found["body"], headers={**bearer, key_header: "probe-key-1"})
            posts_after_second = sum(1 for m, _, _ in platform.calls if m == "POST")
            out["C11"] = {"key_header": key_header, "without_key": without.status_code,
                          "first": first.status_code, "replay": second.status_code,
                          "same_body": first.content == second.content,
                          "platform_posts_after_first": posts_after_first, "platform_posts_after_replay": posts_after_second}
    return out


if __name__ == "__main__":
    print(json.dumps(probe(Path(sys.argv[1])), indent=2, default=str))
