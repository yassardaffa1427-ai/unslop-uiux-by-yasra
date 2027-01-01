#!/usr/bin/env python3
"""Validate a motion handoff record's completeness, not empirical truth."""
import json
import re
import sys
from pathlib import Path

GATES = ("target", "evidence", "spec", "independent", "quality", "parity", "publication")
REQUIRED = {"analysis": set(GATES[:3]), "implementation": set(GATES[:6]), "publication": set(GATES)}
STATUSES = {"passed", "failed", "blocked", "not_run", "not_applicable"}

def check(record):
    if not isinstance(record, dict):
        return 2, ["record must be an object"]
    mode = record.get("mode")
    if not isinstance(mode, str) or mode not in REQUIRED:
        return 2, ["invalid mode"]
    gates = record.get("gates")
    if not isinstance(gates, dict) or set(gates) != set(GATES):
        return 2, ["exact gates required: " + ", ".join(GATES)]
    errors, gaps = [], []
    for name in GATES:
        gate = gates[name]
        if not isinstance(gate, dict) or gate.get("status") not in STATUSES:
            errors.append(name + ": invalid status")
            continue
        status = gate["status"]
        if status == "passed":
            evidence = gate.get("evidence")
            if not isinstance(evidence, list) or not evidence or not all(isinstance(x, str) and x.strip() for x in evidence):
                errors.append(name + ": missing evidence")
        elif not isinstance(gate.get("reason"), str) or not gate["reason"].strip():
            errors.append(name + ": reason required")
        if name in REQUIRED[mode] and status != "passed":
            gaps.append(name + ": " + status)
    if mode != "analysis":
        if not isinstance(record.get("target_identity"), str) or not record["target_identity"].strip():
            errors.append("target_identity required")
        strategy = record.get("source_strategy")
        if strategy not in ("independent", "authorized_target_reuse", "mirror"):
            errors.append("invalid source strategy")
        if strategy == "mirror":
            if gates["independent"].get("status") == "passed":
                errors.append("independent cannot be declared passed for a mirror")
            else:
                gaps.append("independent: mirror cannot pass")
        if strategy == "authorized_target_reuse" and not str(record.get("reuse_reason", "")).strip():
            errors.append("authorized_target_reuse requires reuse_reason")
    if mode == "publication" and isinstance(gates["publication"], dict) and gates["publication"].get("status") == "passed":
        d = record.get("deployment")
        if not isinstance(d, dict):
            errors.append("publication requires deployment evidence")
        else:
            local = d.get("local_artifact_sha256")
            if not isinstance(local, str) or not re.fullmatch(r"[a-f0-9]{64}", local) or local != d.get("deployed_artifact_sha256"):
                errors.append("publication requires matching verified artifact manifest hashes")
            if d.get("source_identity") != record.get("target_identity"):
                errors.append("publication source identity differs from target")
            if not isinstance(d.get("url"), str) or not d["url"].startswith("https://"):
                errors.append("publication requires HTTPS URL")
    if errors:
        return 2, errors + gaps
    return (1, gaps) if gaps else (0, ["All applicable gates declared passed; verify cited evidence independently."])

def main():
    if len(sys.argv) != 2:
        print("Usage: check_handoff.py report.json")
        return 2
    try:
        record = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
        code, messages = check(record)
    except (OSError, ValueError, TypeError) as exc:
        print(f"Invalid record: {exc}")
        return 2
    print("\n".join(messages))
    return code

if __name__ == "__main__":
    sys.exit(main())
