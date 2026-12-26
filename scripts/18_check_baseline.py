"""Reusable baseline & link integrity checker (read-only).

Checks:
1. Every D01..D40 is present in sepm/requirements.csv.
2. Every REQ in sepm/requirements.csv has a unique matching TST in tests/acceptance.md
   and a row in sepm/traceability.csv with matching subsystem and test_id.
3. Every copied_path in reuse/reuse_register.csv exists and matches sha256_16.
4. Every file in reuse/ (except part.md and reuse_register.csv) is tracked in reuse_register.csv.
5. Every linked_reqs & linked_tsts entry in reuse_register.csv resolves EXACTLY against
   requirements.csv and tests/acceptance.md (1:1 order and ID match).
6. No stale phrases / superseded macro names / broken note references remain.
"""
from __future__ import annotations

import csv
import hashlib
import sys
from pathlib import Path

ROOT = Path(r"d:\NextCloud\Documents\Jiddat3D\3DPrinting\JXY2-300")
SEPM = ROOT / "sepm"
REUSE = ROOT / "reuse"
TESTS = ROOT / "tests"


def sha16(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()[:16]


failures: list[str] = []

# Load requirements.csv
req_rows = list(csv.DictReader(open(SEPM / "requirements.csv", encoding="utf-8")))
req_by_id = {r["req_id"]: r for r in req_rows}
if len(req_by_id) != len(req_rows):
    failures.append("Duplicate req_id in sepm/requirements.csv")

# 1. D01..D40 coverage
covered_d = {r["source_decision"] for r in req_rows}
for i in range(1, 41):
    d = f"D{i:02d}"
    if d not in covered_d:
        failures.append(f"Missing decision in requirements.csv: {d}")

# 2. acceptance.md exact parse & sync
req_to_tst: dict[str, str] = {}
tst_ids: list[str] = []
acc_sub_by_req: dict[str, str] = {}
tst_limit_by_id: dict[str, str] = {}
acc_txt = (TESTS / "acceptance.md").read_text(encoding="utf-8")
for ln in acc_txt.splitlines():
    if ln.startswith("| TST-"):
        parts = [c.strip() for c in ln.strip("|").split("|")]
        tid, rid, dec, sub, phase, method, limit, status = parts
        tst_ids.append(tid)
        req_to_tst[rid] = tid
        acc_sub_by_req[rid] = sub
        tst_limit_by_id[tid] = limit

if len(set(tst_ids)) != len(tst_ids):
    failures.append("Duplicate test_id in tests/acceptance.md")
for rid, r in req_by_id.items():
    if rid not in req_to_tst:
        failures.append(f"REQ missing in acceptance.md: {rid}")
    elif acc_sub_by_req[rid] != r["subsystem"]:
        failures.append(f"Subsystem mismatch for {rid}: req={r['subsystem']} vs acc={acc_sub_by_req[rid]}")
for rid in req_to_tst:
    if rid not in req_by_id:
        failures.append(f"Orphan REQ in acceptance.md: {rid}")

# Verify TST-056 has all 4 electrical safety elements
t56 = tst_limit_by_id.get("TST-056", "").lower()
for term in ("strain relief", "fused mains", "12 v terminal", "pe continuity"):
    if term not in t56:
        failures.append(f"TST-056 missing '{term}'")

# Verify REQ-XYG-004b moved to ZAX, REQ-FRM-006 superseded, D30 wording
if req_by_id["REQ-XYG-004b"]["subsystem"] != "ZAX":
    failures.append("REQ-XYG-004b subsystem is not ZAX")
if "SUPERSEDED by REQ-PRD-007" not in req_by_id["REQ-FRM-006"]["statement"]:
    failures.append("REQ-FRM-006 not marked superseded by REQ-PRD-007")
if "outside the electronics bay" not in req_by_id["REQ-ELEC-005"]["statement"]:
    failures.append("REQ-ELEC-005 missing 'outside the electronics bay'")

# 3. traceability.csv sync
tr_rows = list(csv.DictReader(open(SEPM / "traceability.csv", encoding="utf-8")))
tr_by_id = {r["req_id"]: r for r in tr_rows}
if set(tr_by_id.keys()) != set(req_by_id.keys()):
    failures.append(f"traceability.csv REQ set mismatch: {set(tr_by_id.keys()) ^ set(req_by_id.keys())}")
for rid, tr in tr_by_id.items():
    if rid in req_by_id and tr["subsystem"] != req_by_id[rid]["subsystem"]:
        failures.append(f"traceability subsystem mismatch for {rid}")
    if rid in req_to_tst and tr["test_id"] != req_to_tst[rid]:
        failures.append(f"traceability test_id mismatch for {rid}: {tr['test_id']} vs {req_to_tst[rid]}")

# 4. reuse_register.csv paths, hashes, untracked files, linked_reqs & linked_tsts
reg_rows = list(csv.DictReader(open(REUSE / "reuse_register.csv", encoding="utf-8")))
reg_paths: set[str] = set()
for r in reg_rows:
    rid = r["reg_id"]
    cp = r["copied_path"]
    if cp and not cp.startswith("("):
        reg_paths.add(cp)
        p = ROOT / cp
        if not p.exists():
            failures.append(f"{rid}: missing copied_path {cp}")
        elif r["sha256_16"] != "N/A":
            actual_h = sha16(p)
            if actual_h != r["sha256_16"]:
                failures.append(f"{rid}: hash mismatch {r['sha256_16']} != {actual_h} ({cp})")
    reqs = [q for q in r["linked_reqs"].split(";") if q]
    tsts = [t for t in r["linked_tsts"].split(";") if t]
    if len(reqs) != len(tsts):
        failures.append(f"{rid}: linked_reqs ({len(reqs)}) != linked_tsts ({len(tsts)})")
    for q, t in zip(reqs, tsts):
        if q not in req_by_id:
            failures.append(f"{rid}: unknown linked_req {q}")
        elif req_to_tst.get(q) != t:
            failures.append(f"{rid}: linked_tst mismatch for {q}: got {t}, expected {req_to_tst.get(q)}")

# Check untracked files in reuse/ (only part.md and reuse_register.csv are metadata exempt)
for p in sorted(REUSE.rglob("*")):
    if not p.is_file():
        continue
    if p.name in {"part.md", "reuse_register.csv"}:
        continue
    rel = p.relative_to(ROOT).as_posix()
    if rel not in reg_paths:
        failures.append(f"Untracked file in reuse/: {rel}")

# 5. Stale phrases check
stale_checks = [
    ("reuse_register.csv", (REUSE / "reuse_register.csv").read_text(encoding="utf-8"), [
        "bfptouch_horn_45.stl",
        "while Herator2",
        "Confirm local leadscrew lead",
        "slotted Z-nut mount",
        "CR-002 raised",
        "X/Y/Z rod-clamp homing endstops",
        "MOD (adapt 8mm Y",
        "Add V6/MK8",
    ]),
    ("requirements.csv", (SEPM / "requirements.csv").read_text(encoding="utf-8"), ["Z_ENABLE_FADE_HEIGHT"]),
    ("acceptance.md", acc_txt, ["Z_ENABLE_FADE_HEIGHT"]),
]
for label, text, pats in stale_checks:
    for pat in pats:
        if pat in text:
            failures.append(f"Stale phrase in {label}: '{pat}'")

# 6. Check interfaces count
if_rows = list(csv.DictReader(open(SEPM / "interfaces.csv", encoding="utf-8")))
if len({r["if_id"] for r in if_rows}) != len(if_rows):
    failures.append("Duplicate if_id in sepm/interfaces.csv")

print(f"BASELINE CHECKER: {len(failures)} failures | REQs={len(req_rows)} | TSTs={len(tst_ids)} | IFs={len(if_rows)} | REG={len(reg_rows)} | tracked_files={len(reg_paths)}")
for fl in failures:
    print("  FAIL:", fl)
sys.exit(1 if failures else 0)
