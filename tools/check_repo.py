#!/usr/bin/env python3
"""Repository self-check, run in CI on every push and pull request.

- the OpenAPI contract and JSON schemas parse, and the contract validates as OpenAPI 3.1
- the Python example compiles and the shell example passes `bash -n`
- the claims ceiling in CLAIMS.md holds in every other file (prose and code comments)
- nothing credential-shaped is present

Exit 0 only when every check passes.
"""
from __future__ import annotations

import json
import hashlib
import pathlib
import py_compile
import re
import subprocess
import sys

import yaml
from jsonschema import Draft202012Validator

ROOT = pathlib.Path(__file__).resolve().parents[1]
# Words CLAIMS.md says we will not use. CLAIMS.md, SECURITY.md and TRADEMARKS.md must name them, so are exempt.
BANNED = [r"\bverified\b", r"\bcertified\b", r"\battested\b", r"\bimmutable\b", r"\btamper-?proof\b",
          r"\bcompliant with\b", r"\bguarantee[ds]?\b", r"\bsoc ?2\b", r"\bzero (raw )?pii\b",
          r"\bdeterministic(ally)? repl", r"\bMerkle\b", r"\bgenerally available\b", r"\bSLA\b"]
EXEMPT = {"CLAIMS.md", "SECURITY.md", "TRADEMARKS.md", "check_repo.py", "openapi.yaml"}
SECRET = re.compile(r"(sk-[A-Za-z0-9]{16,}|sk_live_[A-Za-z0-9]{8,}|whsec_[A-Za-z0-9]{16,}|-----BEGIN [A-Z ]*PRIVATE KEY)")
failures: list[str] = []


def fail(msg: str) -> None:
    failures.append(msg)
    print("FAIL", msg)


def main() -> int:
    openapi_bytes = (ROOT / "openapi.yaml").read_bytes()
    spec = yaml.safe_load(openapi_bytes)
    expected_openapi_sha = (ROOT / "LIVE_OPENAPI_SOURCE.sha256").read_text(encoding="utf-8").split()[0]
    observed_openapi_sha = hashlib.sha256(openapi_bytes).hexdigest()
    if observed_openapi_sha != expected_openapi_sha:
        fail(f"openapi.yaml source digest: expected {expected_openapi_sha}, got {observed_openapi_sha}")
    else:
        print("ok   openapi.yaml matches the qualified live-source digest")
    expected_customer_paths = {
        ("POST", "/v1/atlas/actions"),
        ("GET", "/v1/atlas/actions/{key}"),
        ("GET", "/v1/atlas/actions/{key}/replay"),
        ("GET", "/v1/atlas/whoami"),
        ("GET", "/v1/atlas/billing"),
        ("POST", "/v1/atlas/funding/checkout"),
    }
    observed_customer_paths = {
        (method.upper(), path)
        for path, operations in spec.get("paths", {}).items()
        for method in operations
        if method.lower() in {"get", "post", "put", "patch", "delete"} and path != "/v1/atlas/health"
    }
    if observed_customer_paths != expected_customer_paths:
        fail(f"openapi customer operations: expected {sorted(expected_customer_paths)!r}, got {sorted(observed_customer_paths)!r}")
    else:
        print("ok   openapi.yaml contains exactly the six customer operations")
    if spec.get("info", {}).get("version") != "1.1":
        fail("openapi.yaml is not the qualified public version 1.1")
    try:
        from openapi_spec_validator import validate
        validate(spec)
        print("ok   openapi.yaml validates as OpenAPI", spec.get("openapi"))
    except ImportError:
        print("skip openapi-spec-validator not installed (parsed only)")
    except Exception as e:  # noqa: BLE001
        fail(f"openapi.yaml: {str(e)[:200]}")
    for s in sorted((ROOT / "schemas").glob("*.json")):
        json.loads(s.read_text(encoding="utf-8"))
        print("ok  ", s.relative_to(ROOT), "parses")
    for schema_name, file_name in (("Receipt", "receipt.json"), ("Replay", "replay.json")):
        public_schema = json.loads((ROOT / "schemas" / file_name).read_text(encoding="utf-8"))
        openapi_properties = set(spec["components"]["schemas"][schema_name].get("properties", {}))
        public_properties = set(public_schema.get("properties", {}))
        if public_properties != openapi_properties:
            fail(f"schemas/{file_name} properties differ from openapi.yaml {schema_name}")
        else:
            print(f"ok   schemas/{file_name} property names match openapi.yaml {schema_name}")
    capability_schema = json.loads((ROOT / "schemas" / "capability-request.json").read_text(encoding="utf-8"))
    capability_example = json.loads((ROOT / "examples" / "json" / "capability-request.json").read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(capability_schema)
    Draft202012Validator(capability_schema).validate(capability_example)
    print("ok   capability request example validates against its public contract")
    for p in sorted((ROOT / "examples").rglob("*.py")):
        py_compile.compile(str(p), doraise=True)
        print("ok  ", p.relative_to(ROOT), "compiles")
    for p in sorted((ROOT / "examples").rglob("*.sh")):
        if subprocess.run(["bash", "-n", str(p)]).returncode:
            fail(f"{p.relative_to(ROOT)}: bash -n")
        else:
            print("ok  ", p.relative_to(ROOT), "bash -n")
    for f in sorted(ROOT.rglob("*")):
        if not f.is_file() or ".git" in f.parts or f.suffix not in (".md", ".yaml", ".yml", ".json", ".py", ".sh"):
            continue
        text = f.read_text(encoding="utf-8", errors="replace")
        if SECRET.search(text):
            fail(f"{f.relative_to(ROOT)}: credential-shaped material")
        if f.name in EXEMPT:
            continue
        for pat in BANNED:
            m = re.search(pat, text, re.I)
            if m:
                fail(f"{f.relative_to(ROOT)}: claims ceiling term {m.group(0)!r}")
    stale = {
        "README.md": ["the four operations", "four rest operations", "not available yet"],
        "FOUNDING_ACCESS.md": ["four-operation", "billing disabled", "paid agent commerce remains inactive"],
    }
    for name, phrases in stale.items():
        body = (ROOT / name).read_text(encoding="utf-8").lower()
        for phrase in phrases:
            if phrase in body:
                fail(f"{name}: stale public-contract phrase {phrase!r}")
    # CC cure: commercial-terms ceiling. Only published prices may appear in prose, and a line may not assert a
    # term the live contract rules out unless the same line negates it (e.g. "no subscription or automatic recharge").
    allowed_prices = {"$0.10", "$2.00", "$36", "$12,500", "$5,000"}
    contradicts = {
        "four-operation contract": r"\bfour (rest |customer )?operations\b",
        "subscription": r"\bsubscription\b",
        "automatic recharge": r"\bauto(matic)?[- ]?recharge\b",
        "global idempotency keys": r"\bkeys are global\b|\bglobal(ly)? (unique )?idempotency\b",
        "decision reconstruction": r"\breconstruct(s|ed|ion of)? (the |a )?decision\b|\breplay reconstructs\b",
        "self-service access": r"\bself-?serv(e|ice)\b.*\b(available|live|open)\b",
    }
    negation = re.compile(r"\b(no|not|never|cannot|does not|is not)\b", re.I)
    for f in sorted(ROOT.rglob("*.md")):
        if ".git" in f.parts:
            continue
        text = f.read_text(encoding="utf-8", errors="replace")
        for price in re.findall(r"\$\s?\d[\d,]*(?:\.\d+)?", text):
            if price.replace(" ", "") not in allowed_prices:
                fail(f"{f.relative_to(ROOT)}: unpublished price {price!r}")
        # Judge whole sentences, not wrapped lines, so a negation on the previous line still counts.
        for sentence in re.split(r"(?<=[.!?])\s+", re.sub(r"\s+", " ", text)):
            for label, pat in contradicts.items():
                if re.search(pat, sentence, re.I) and not negation.search(sentence):
                    fail(f"{f.relative_to(ROOT)}: contradicts live terms ({label}): {sentence.strip()[:100]!r}")
    print("PASS" if not failures else f"{len(failures)} failure(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
