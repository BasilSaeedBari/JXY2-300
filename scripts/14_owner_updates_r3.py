"""Owner updates round 3 (2026-12-26). No CAD created/modified."""
import csv
from pathlib import Path

ROOT = Path(r"d:\NextCloud\Documents\Jiddat3D\3DPrinting\JXY2-300")
SEPM = ROOT / "sepm"
CHANGES = SEPM / "changes"
TESTS = ROOT / "tests"
TODAY = "2026-12-26"

# 1) Close CR-007
(CHANGES / "CR-007_d18_5mm_pulley_vs_t8_leadscrew.md").write_text(f"""# CR-007 — D18: Two Pulley SKUs (5 mm & 8 mm Bore) — CLOSED
- **Raised:** {TODAY} | **Closed:** {TODAY} | **Status:** CLOSED (APPROVED — Option A) | **Affects:** `D18` (`REQ-XYG-006`), `D11` (`REQ-ZAX-002`), `D13` (`REQ-ZAX-004`)
- **Resolution:** Owner decided ({TODAY}):
  - The Z NEMA 17 drives **no** screw directly. Its `20T 5 mm-bore GT2` pulley drives **all three T8 screws**, each with a `20T 8 mm-bore GT2` pulley, through one continuous closed-loop GT2 belt.
  - `D18` updated to **two pulley SKUs**: `20T GT2 5 mm bore` (X, Y, Z motors) and `20T GT2 8 mm bore` (3× T8 leadscrews).
  - Removed `5×8 mm` flexible couplers, stub shafts, and `RSK-009`.
""", encoding="utf-8")

# 2) Update requirements.csv
req_rows = []
with open(SEPM / "requirements.csv", "r", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        rid = r["req_id"]
        if rid == "REQ-ZAX-002":
            r["statement"] = "The Z-axis shall use three T8 leadscrews (2 mm pitch; lead TBD until confirmed by measurement), each with a 20T 8 mm-bore GT2 pulley, driven by one NEMA 17 motor (20T 5 mm-bore GT2 pulley; drives NO screw directly) via one continuous closed-loop GT2 belt."
        elif rid == "REQ-XYG-006":
            r["statement"] = "The printer shall standardize on two 20T aluminum GT2 pulley SKUs: 5 mm bore (for X, Y, and Z motors) and 8 mm bore (for the three T8 leadscrews) per CR-007."
        req_rows.append(r)

# Add REQ-ZAX-005 and REQ-ZAX-006 if not already present
existing_ids = {r["req_id"] for r in req_rows}
if "REQ-ZAX-005" not in existing_ids:
    req_rows.append({
        "req_id": "REQ-ZAX-005", "source_decision": "OWN-Z", "subsystem": "ZAX",
        "priority": "MUST", "phase": "Phase 1",
        "statement": "Each T8 leadscrew bottom bearing shall carry both axial bed load and radial belt side load (candidate: KFL08 flange pillow block; local availability TBD).",
    })
if "REQ-ZAX-006" not in existing_ids:
    req_rows.append({
        "req_id": "REQ-ZAX-006", "source_decision": "OWN-Z", "subsystem": "ZAX",
        "priority": "MUST", "phase": "Phase 1",
        "statement": "Belt wrap angle on every Z-drive pulley (1x motor 20T 5 mm + 3x screw 20T 8 mm) shall be checked and documented to prevent tooth skipping under load.",
    })

with open(SEPM / "requirements.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["req_id", "source_decision", "subsystem", "priority", "phase", "statement"])
    w.writeheader()
    w.writerows(req_rows)

# 3) Regenerate tests/acceptance.md (all NOT RUN)
tlines = [
    "# Acceptance Test Plan (Test-First — Updated)",
    "",
    "No test is marked `PASS` without recorded evidence in `tests/records/`. All physical and unexecuted checks remain `NOT RUN`.",
    "",
    "| Test ID | Req ID | Source | Subsys | Phase | Method | Numeric Pass Limit | Status |",
    "|---|---|---|---|---|---|---|---|",
]
for i, r in enumerate(req_rows, start=1):
    rid, dec, sub, phase = r["req_id"], r["source_decision"], r["subsystem"], r["phase"]
    method = "Demonstration" if sub == "FW" else ("Test" if rid in {"REQ-FRM-002a","REQ-FRM-002b","REQ-FRM-002c","REQ-XYG-005a","REQ-PRB-003","REQ-PRB-005b","REQ-PRD-001","REQ-PRD-002","REQ-PRD-003","REQ-PRD-004","REQ-ZAX-005"} else ("Analysis" if rid == "REQ-ZAX-006" else "Inspection"))
    if rid == "REQ-PRD-002":
        limit = "20 mm cube: X, Y, Z each 19.80–20.20 mm"
    elif rid == "REQ-PRD-003":
        limit = "TBD (owner)"
    elif rid in ("REQ-PRD-005", "REQ-PRD-006"):
        limit = "Record actual value only (no pass/fail)"
    elif rid == "REQ-ZAX-002":
        limit = "1x 20T 5mm motor + 3x 20T 8mm screws, 1 closed GT2 belt; lead TBD"
    elif rid == "REQ-ZAX-005":
        limit = "Rated for axial bed + radial belt load; no slip/play under load (KFL08 TBD)"
    elif rid == "REQ-ZAX-006":
        limit = "Wrap angle & teeth-in-mesh computed on all 4 Z pulleys; min limit TBD (CAD)"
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

# 4) Remove RSK-009 from risks.csv
risk_rows = [r for r in csv.DictReader(open(SEPM / "risks.csv", encoding="utf-8")) if r["risk_id"] != "RSK-009"]
with open(SEPM / "risks.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(risk_rows[0].keys()))
    w.writeheader()
    w.writerows(risk_rows)

# 5) Update interfaces.csv (IF-004)
if_rows = []
with open(SEPM / "interfaces.csv", "r", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        if r["if_id"] == "IF-004":
            r["key_dimensions"] = "3x T8 (2 mm pitch; lead TBD) w/ 20T 8 mm-bore pulley; 1x NEMA 17 w/ 20T 5 mm-bore pulley (no direct screw drive); bottom bearing carries axial+radial (KFL08 candidate, avail TBD); 2-screw flange mount + slots"
            r["status"] = "OPEN (KFL08 & wrap check)"
        if_rows.append(r)
with open(SEPM / "interfaces.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(if_rows[0].keys()))
    w.writeheader()
    w.writerows(if_rows)

# 6) Update make_buy.csv (two pulley SKUs, remove coupler note)
mb_rows = []
with open(SEPM / "make_buy.csv", "r", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        if r["id"] == "MB-005":
            r["item"] = "20T aluminum GT2 drive pulleys: 5 mm bore (X,Y,Z motors) & 8 mm bore (3x T8 screws) + GT2 6 mm belt"
            r["basis"] = "Two pulley SKUs per CR-007 (updated D18)"
        elif r["id"] == "MB-010":
            r["item"] = "3x T8 leadscrews (2 mm pitch, lead TBD) + nuts + bottom axial/radial bearings (KFL08 candidate, avail TBD) + closed-loop GT2 belt"
        mb_rows.append(r)
with open(SEPM / "make_buy.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(mb_rows[0].keys()))
    w.writeheader()
    w.writerows(mb_rows)

# 7) Update traceability.csv (include new REQ-ZAX-005 & REQ-ZAX-006, zero orphans)
sub_reuse = {
    "FRM": "NEW (1.6 mm CRMS bent sheet metal; fab_constraints.md)",
    "XYG": "NEW (flat steel + printed hybrid, 625ZZ double-shear; HyperCube B11 MOD)",
    "TOOL": "MOD (R007 Plate42 / R008-R009 E3DV6 mount)",
    "EXT": "NEW (3:1/4:1 herringbone Wade's extruder)",
    "ZAX": "NEW (bent CRMS carriage + 1-motor belt-driven 3x T8 w/ 20T 8mm pulleys; CR-003 concept)",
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

# 8) Append to decision_log.md
dl = (SEPM / "decision_log.md").read_text(encoding="utf-8")
add = f"| {TODAY} | OWN-ZDR | Z NEMA 17 drives NO screw directly; 20T 5 mm motor pulley -> 1 closed GT2 belt -> 3× 20T 8 mm T8 pulleys. **D18 updated to 2 pulley SKUs**; `5×8 mm` couplers, stub shafts, and `RSK-009` removed. Lead stays `TBD` until measured. `CR-007` **CLOSED**. | BASELINE |\n"
if "OWN-ZDR" not in dl:
    (SEPM / "decision_log.md").write_text(dl.rstrip() + "\n" + add, encoding="utf-8")

print(f"DONE: REQs={len(req_rows)}, TSTs={len(req_rows)}, RISKs={len(risk_rows)}")
