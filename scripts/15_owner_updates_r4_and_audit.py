"""Owner updates round 4 (2026-12-26) + automated consistency check."""
import csv
import re
from pathlib import Path

ROOT = Path(r"d:\NextCloud\Documents\Jiddat3D\3DPrinting\JXY2-300")
SEPM = ROOT / "sepm"
TESTS = ROOT / "tests"
TODAY = "2026-12-26"

# 1) Update requirements.csv
req_rows = list(csv.DictReader(open(SEPM / "requirements.csv", encoding="utf-8")))
for r in req_rows:
    rid = r["req_id"]
    if rid == "REQ-ZAX-002":
        r["statement"] = "The Z-axis shall use three T8 leadscrews (2 mm pitch, 4-start, 8 mm lead; Z = 400 steps/mm at 1.8° motor, 1/16, 1:1 pulleys; verify motor step angle per unit), each with a 20T 8 mm-bore GT2 pulley, driven by one NEMA 17 motor (20T 5 mm-bore GT2 pulley; drives NO screw directly) via one continuous closed-loop GT2 belt."
    elif rid == "REQ-PRD-003":
        r["statement"] = "The two diagonals of each assembled frame face (X-Y, X-Z, Y-Z) shall differ by no more than 1.0 mm."

existing = {r["req_id"] for r in req_rows}
if "REQ-ZAX-007" not in existing:
    req_rows.append({
        "req_id": "REQ-ZAX-007", "source_decision": "OWN-Z", "subsystem": "ZAX",
        "priority": "MUST", "phase": "Phase 1",
        "statement": "With the fully loaded bed, record whether the bed moves/drops when the Z motor is unpowered; it must not fall fast enough to cause damage (pass limit TBD owner).",
    })
if "REQ-FW-004" not in existing:
    req_rows.append({
        "req_id": "REQ-FW-004", "source_decision": "OWN-Z", "subsystem": "FW",
        "priority": "MUST", "phase": "Phase 1",
        "statement": "Marlin firmware shall keep the Z stepper driver energized while idle (e.g. DISABLE_INACTIVE_Z false).",
    })

with open(SEPM / "requirements.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["req_id", "source_decision", "subsystem", "priority", "phase", "statement"])
    w.writeheader()
    w.writerows(req_rows)

# 2) Regenerate tests/acceptance.md (all NOT RUN)
tlines = [
    "# Acceptance Test Plan (Test-First — Updated Rev 3)",
    "",
    "No test is marked `PASS` without recorded evidence in `tests/records/`. All physical and unexecuted checks remain `NOT RUN`.",
    "",
    "| Test ID | Req ID | Source | Subsys | Phase | Method | Numeric Pass Limit | Status |",
    "|---|---|---|---|---|---|---|---|",
]
for i, r in enumerate(req_rows, start=1):
    rid, dec, sub, phase = r["req_id"], r["source_decision"], r["subsystem"], r["phase"]
    method = "Demonstration" if sub == "FW" else ("Test" if rid in {"REQ-FRM-002a","REQ-FRM-002b","REQ-FRM-002c","REQ-XYG-005a","REQ-PRB-003","REQ-PRB-005b","REQ-PRD-001","REQ-PRD-002","REQ-PRD-003","REQ-PRD-004","REQ-ZAX-005","REQ-ZAX-007"} else ("Analysis" if rid == "REQ-ZAX-006" else "Inspection"))
    if rid == "REQ-PRD-002":
        limit = "20 mm cube: X, Y, Z each 19.80–20.20 mm"
    elif rid == "REQ-PRD-003":
        limit = "Diagonal diff <= 1.0 mm on each face (X-Y, X-Z, Y-Z)"
    elif rid in ("REQ-PRD-005", "REQ-PRD-006"):
        limit = "Record actual value only (no pass/fail)"
    elif rid == "REQ-ZAX-002":
        limit = "T8 2mm pitch / 4-start / 8mm lead; 400 steps/mm (verify 1.8°/unit); 1x 5mm + 3x 8mm 20T pulleys"
    elif rid == "REQ-ZAX-005":
        limit = "Rated for axial bed + radial belt load; no slip/play under load (KFL08 TBD)"
    elif rid == "REQ-ZAX-006":
        limit = "Wrap angle & teeth-in-mesh computed on all 4 Z pulleys; min limit TBD (CAD)"
    elif rid == "REQ-ZAX-007":
        limit = "Record drop distance/speed with full bed, Z unpowered; pass limit TBD (owner)"
    elif rid == "REQ-FW-004":
        limit = "Z driver stays energized while idle (DISABLE_INACTIVE_Z = false)"
    elif rid == "REQ-XYG-006":
        limit = "Exactly 2 SKUs: 20T GT2 5 mm bore & 20T GT2 8 mm bore"
    elif rid == "REQ-FRM-003b":
        limit = "R_in = 2.0 +/- 0.3 mm; flange >= 10.0 mm (OML working datum)"
    elif rid == "REQ-FRM-003c":
        limit = "Hole/slot edge to bend line >= 8.0 mm"
    elif rid == "REQ-FAB-001":
        limit = "First-article record only (non-blocking); working K=0.42"
    elif rid == "REQ-PRD-004":
        limit = "Earth continuity < 1.0 ohm; no exposed live terminals; fuse rated"
    elif rid == "REQ-PRD-007":
        limit = "Separate commercial sheet <= PKR 50,000"
    elif rid.startswith("REQ-FRM-002"):
        limit = ">= 300.0 mm unobstructed travel"
    elif rid == "REQ-XYG-004a":
        limit = "X & Y rods: 10.00 +/- 0.05 mm OD"
    elif rid == "REQ-XYG-004b":
        limit = "Z rods: 10.00 +/- 0.05 mm OD"
    elif rid == "REQ-PRB-003":
        limit = "5.0 +/- 0.2 V under load; GND < 0.5 ohm"
    elif rid == "REQ-PRB-005b":
        limit = "Continuity < 1.0 ohm across frame, bed, motors"
    elif rid == "REQ-FW-003":
        limit = "Marlin Z_ENABLE_FADE_HEIGHT = 10.0 mm"
    elif rid == "REQ-UI-001":
        limit = "Window 98.0x40.5, enc Ø7.5, rst Ø7.0, buz Ø13.0 mm (BREP)"
    else:
        limit = f"100% conformance to {rid}"
    tlines.append(f"| TST-{i:03d} | {rid} | {dec} | {sub} | {phase} | {method} | {limit} | NOT RUN |")
(TESTS / "acceptance.md").write_text("\n".join(tlines) + "\n", encoding="utf-8")

# 3) Update interfaces.csv (IF-004) & make_buy.csv (MB-010)
if_rows = list(csv.DictReader(open(SEPM / "interfaces.csv", encoding="utf-8")))
for r in if_rows:
    if r["if_id"] == "IF-004":
        r["key_dimensions"] = "3x T8 (2 mm pitch, 4-start, 8 mm lead) w/ 20T 8 mm-bore pulley; 1x NEMA 17 w/ 20T 5 mm-bore pulley; bottom bearing axial+radial (KFL08 candidate, avail TBD); 2-screw flange mount + slots"
with open(SEPM / "interfaces.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(if_rows[0].keys()))
    w.writeheader()
    w.writerows(if_rows)

mb_rows = list(csv.DictReader(open(SEPM / "make_buy.csv", encoding="utf-8")))
for r in mb_rows:
    if r["id"] == "MB-010":
        r["item"] = "3x T8 leadscrews (2 mm pitch, 4-start, 8 mm lead) + nuts + bottom axial/radial bearings (KFL08 candidate, avail TBD) + closed-loop GT2 belt"
with open(SEPM / "make_buy.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(mb_rows[0].keys()))
    w.writeheader()
    w.writerows(mb_rows)

# 4) Update traceability.csv
sub_reuse = {
    "FRM": "NEW (1.6 mm CRMS bent sheet metal; fab_constraints.md)",
    "XYG": "NEW (flat steel + printed hybrid, 625ZZ double-shear; HyperCube B11 MOD)",
    "TOOL": "MOD (R007 Plate42 / R008-R009 E3DV6 mount)",
    "EXT": "NEW (3:1/4:1 herringbone Wade's extruder)",
    "ZAX": "NEW (bent CRMS carriage + 1-motor belt-driven 3x T8 8mm-lead w/ 20T 8mm pulleys; CR-003 concept)",
    "BED": "MOD (R006 kinematic concept; Phase 2 heated bed deferred)",
    "ELEC": "BUY + MOD (COTS + R033/R034 endstop clamp, CR-006 closed)",
    "UI": "ASIS + NEW (R036 LCD 2004 BREP + bezel cutout)",
    "PRB": "MUST (R001–R005 BFPTouch, CC BY 4.0)",
    "FW": "MOD (Marlin 2.x GPL-3.0)",
}
sub_deliv = {
    "FRM": "DEL-001;DEL-002;DEL-004;DEL-005",
    "XYG": "DEL-001;DEL-002;DEL-003;DEL-005",
    "TOOL": "DEL-001;DEL-003;DEL-005",
    "EXT": "DEL-003;DEL-005",
    "ZAX": "DEL-001;DEL-002;DEL-004;DEL-008",
    "BED": "DEL-001;DEL-002;DEL-010",
    "ELEC": "DEL-005;DEL-006;DEL-010",
    "UI": "DEL-002;DEL-006;DEL-009",
    "PRB": "DEL-003;DEL-006;DEL-012",
    "FW": "DEL-007;DEL-009",
}
with open(SEPM / "traceability.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["decision", "req_id", "subsystem", "reuse_or_new", "deliverables", "test_id", "phase"])
    for i, r in enumerate(req_rows, start=1):
        sub = r["subsystem"]
        w.writerow([r["source_decision"], r["req_id"], sub, sub_reuse[sub], sub_deliv[sub], f"TST-{i:03d}", r["phase"]])

# 5) Append to decision_log.md
dl = (SEPM / "decision_log.md").read_text(encoding="utf-8")
add = f"| {TODAY} | OWN-R4  | T8 confirmed: **2 mm pitch, 4-start, 8 mm lead** (`Z = 400 steps/mm` @ 1.8° & 1/16; verify motor angle per unit). `REQ-PRD-003` ≤ 1.0 mm. Added `REQ-ZAX-007` (unpowered drop check) & `REQ-FW-004` (keep Z energized while idle). `MASTER_DECISIONS.md` updated to **Rev 3**. | BASELINE |\n"
if "OWN-R4" not in dl:
    (SEPM / "decision_log.md").write_text(dl.rstrip() + "\n" + add, encoding="utf-8")

# 6) CONSISTENCY AUDIT across MASTER_DECISIONS, requirements, tests, interfaces, traceability
acc_txt = (TESTS / "acceptance.md").read_text(encoding="utf-8")
md_txt = (ROOT / "MASTER_DECISIONS.md").read_text(encoding="utf-8")
tr_rows = list(csv.DictReader(open(SEPM / "traceability.csv", encoding="utf-8")))
if_txt = (SEPM / "interfaces.csv").read_text(encoding="utf-8")
mb_txt = (SEPM / "make_buy.csv").read_text(encoding="utf-8")

req_ids = [r["req_id"] for r in req_rows]
tr_ids = [r["req_id"] for r in tr_rows]
conflicts = []

# Check 1: D01..D40 coverage in requirements.csv
covered_d = {r["source_decision"] for r in req_rows}
missing_d = [f"D{i:02d}" for i in range(1, 41) if f"D{i:02d}" not in covered_d]
if missing_d:
    conflicts.append(f"MISSING DECISIONS in requirements.csv: {missing_d}")

# Check 2: REQ <-> TST 1:1
for rid in req_ids:
    if rid not in acc_txt:
        conflicts.append(f"REQ missing in acceptance.md: {rid}")
if len(set(req_ids)) != len(req_ids):
    conflicts.append("DUPLICATE req_id in requirements.csv")

# Check 3: REQ <-> traceability 1:1
missing_tr = set(req_ids) - set(tr_ids)
extra_tr = set(tr_ids) - set(req_ids)
if missing_tr or extra_tr:
    conflicts.append(f"TRACEABILITY mismatch: missing={missing_tr}, extra={extra_tr}")

# Check 4: Stale terms scan (excluding explicit negation lines like 'No 5x8')
for label, txt in [("requirements.csv", (SEPM / "requirements.csv").read_text(encoding="utf-8")),
                   ("acceptance.md", acc_txt),
                   ("interfaces.csv", if_txt),
                   ("make_buy.csv", mb_txt)]:
    for pat, msg in [
        (r"5x8\s*mm|5×8\s*mm|flexible coupler|stub shaft", "stale coupler/stub shaft mention"),
        (r"lead\s+TBD|lead\s+stays\s+TBD", "stale lead TBD mention"),
        (r"REQ-PRD-003.*TBD", "stale REQ-PRD-003 TBD"),
        (r"single pulley SKU|one 20T.*SKU", "stale single-pulley SKU mention"),
        (r"RSK-009", "stale RSK-009 mention"),
    ]:
        if re.search(pat, txt, re.IGNORECASE):
            conflicts.append(f"STALE in {label}: {msg}")

# Check 5: Known minor/intentional doc discrepancies
if "single SKU" in mb_txt.lower():
    conflicts.append("STALE in make_buy.csv: 'single SKU' wording")
if "CR-001" in tr_rows[0]["reuse_or_new"] or "closed" not in md_txt.lower():
    conflicts.append("Check CR-001 wording consistency")

# Check 6: D10 note vs old IF-002 / MB-003 wording
if "Y rods" in mb_txt and "10 mm" not in mb_txt.split("MB-003")[1].split("\n")[0]:
    conflicts.append("MINOR in make_buy.csv MB-003: clarify Y rods = 10 mm and Z rods = 10 mm (not '>=10 mm')")
if "at least 10" in (SEPM / "requirements.csv").read_text(encoding="utf-8").lower():
    conflicts.append("MINOR: 'at least 10 mm' phrasing still present somewhere")

print(f"DONE: REQs={len(req_rows)}, TSTs={len(req_rows)}, TRs={len(tr_rows)}")
print(f"CONFLICTS FOUND: {len(conflicts)}")
for c in conflicts:
    print("  -", c)
