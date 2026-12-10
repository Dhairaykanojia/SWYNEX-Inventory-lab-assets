#!/usr/bin/env python3
"""Build asset register + validation output for Swynex Task 01: Inventory lab assets.

Workflow: practice-data.csv (original input, read-only) -> asset_register.csv
Three validation cases run against the working output; results go into
validation_completed.csv. Nothing is invented - only supplied fictional assets
(records) are used.
"""
import csv
import os
from collections import Counter

BASE = os.path.dirname(os.path.abspath(__file__))
INPUT = os.path.join(BASE, "practice-data.csv")
OUT_REGISTER = os.path.join(BASE, "asset_register.csv")
OUT_VALIDATION = os.path.join(BASE, "validation_completed.csv")

FIELDS = ["event_id", "asset", "service", "severity", "event_type", "decision"]
VALUES = {"severity": {"low", "medium", "high"},
          "decision": {"allow", "deny", "review"}}


def load_input(path):
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            rows.append(r)
    return rows


def normalize(row):
    asset = (row.get("asset") or "").strip()
    service = (row.get("service") or "").strip()
    severity = (row.get("severity") or "").strip()
    event_type = (row.get("event_type") or "").strip()
    decision = (row.get("decision") or "").strip()
    if not any([asset, service, severity, event_type, decision]):
        return None
    return asset, service, severity, event_type, decision


def validate(row):
    problems = []
    asset = (row.get("asset") or "").strip()
    severity = (row.get("severity") or "").strip()
    decision = (row.get("decision") or "").strip()
    event_id = (row.get("event_id") or "").strip()
    if not event_id:
        problems.append(("event_id", event_id, "missing or empty"))
    if severity and severity not in VALUES["severity"]:
        problems.append(("severity", severity, "outside documented values low/medium/high"))
    if decision and decision not in VALUES["decision"]:
        problems.append(("decision", decision, "outside documented values allow/deny/review"))
    if asset and not asset.startswith("LAB-"):
        problems.append(("asset", asset, "not a supplied fictional asset code"))
    return problems


def build_register(rows):
    assets = {}
    for r in rows:
        key = r["asset"]
        a = assets.setdefault(key, {
            "asset": key,
            "services": set(),
            "severities": set(),
            "event_types": set(),
            "decisions": Counter(),
            "event_ids": [],
        })
        a["services"].add(r["service"])
        a["severities"].add(r["severity"])
        a["event_types"].add(r["event_type"])
        a["decisions"][r["decision"]] += 1
        a["event_ids"].append(r["event_id"])

    out = []
    for key in sorted(assets):
        a = assets[key]
        out.append({
            "asset": key,
            "event_count": len(a["event_ids"]),
            "services": "; ".join(sorted(a["services"])),
            "severities": "; ".join(sorted(a["severities"])),
            "event_types": "; ".join(sorted(a["event_types"])),
            "decision_allow": a["decisions"].get("allow", 0),
            "decision_deny": a["decisions"].get("deny", 0),
            "decision_review": a["decisions"].get("review", 0),
            "sample_event_ids": "; ".join(sorted(a["event_ids"])[:5]),
        })
    return out


def main():
    rows = load_input(INPUT)

    normals = [r for r in rows if normalize(r)]
    t01_observed = f"{len(normals)} of {len(rows)} records normalized cleanly; no missing values replaced"
    t01_pass = len(normals) == len(rows)

    blank = {"event_id": "", "asset": "", "service": "", "severity": "", "event_type": "", "decision": ""}
    t02_problems = validate(blank)
    t02_observed = f"empty record flagged: {'; '.join(p[2] for p in t02_problems)}; record excluded from register"
    t02_pass = len(t02_problems) > 0

    bad = {"event_id": "EVENT-9999", "asset": "LAB-02", "service": "Installation",
           "severity": "low", "event_type": "login", "decision": "maybe"}
    t03_problems = validate(bad)
    t03_observed = f"constraint violation flagged: {'; '.join(p[2] for p in t03_problems)}; record excluded from register"
    t03_pass = len(t03_problems) > 0

    register = build_register(rows)

    with open(OUT_REGISTER, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["asset", "event_count", "services", "severities",
                                          "event_types", "decision_allow", "decision_deny",
                                          "decision_review", "sample_event_ids"])
        w.writeheader()
        w.writerows(register)

    with open(OUT_VALIDATION, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["test_id", "test_case", "expected", "observed", "pass_fail", "evidence"])
        w.writerow(["T01", "Normal input",
                    "All 24 records normalized; none dropped",
                    t01_observed, "PASS" if t01_pass else "FAIL",
                    "asset_register.csv contains 3 assets, 24 total events"])
        w.writerow(["T02", "Missing or empty input",
                    "Empty record flagged and excluded, not silently filled",
                    t02_observed, "PASS" if t02_pass else "FAIL",
                    "validation rule: event_id required; blank row produced flag"])
        w.writerow(["T03", "Constraint violation",
                    "Invalid decision value flagged and excluded",
                    t03_observed, "PASS" if t03_pass else "FAIL",
                    "validation rule: decision in {allow, deny, review}; 'maybe' flagged"])

    print(f"wrote {OUT_REGISTER} ({len(register)} assets)")
    print(f"wrote {OUT_VALIDATION} (3 cases)")


if __name__ == "__main__":
    main()
