"""Owner updates round 2 (2026-12-26). No CAD created/modified."""
import csv
from pathlib import Path

ROOT = Path(r"d:\NextCloud\Documents\Jiddat3D\3DPrinting\JXY2-300")
SEPM = ROOT / "sepm"
CHANGES = SEPM / "changes"
TESTS = ROOT / "tests"
TODAY = "2026-12-26"

# 1) Create CR-007 (D18: 5 mm-bore 20T GT2 pulley vs T8 8 mm leadscrew)
(CHANGES / "CR-007_d18_5mm_pulley_vs_t8_leadscrew.md").write_text(f"""# CR-007 — D18: 5 mm-Bore 20T Pulley vs T8 (8 mm) Leadscrew
- **Raised:** {TODAY} | **Status:** OPEN (awaiting final selection for the 2 passive leadscrews) | **Affects:** `D18` (`REQ-XYG-006`), `D11` (`REQ-ZAX-002`), `D13` (`REQ-ZAX-004`)
- **Conflict:** `D18` standardizes on a single `20T aluminum GT2, 5 mm bore` pulley SKU for both XY motors and bottom Z-belt drive shafts. A `5 mm`-bore pulley **cannot** mount directly on an `Ø8 mm` T8 leadscrew.
- **Owner input ({TODAY}):** Using a **5 mm → 8 mm flexible shaft coupler** to connect the `5 mm` NEMA 17 shaft to the `8 mm` leadscrew.
- **Options comparison:**

| Option | Single pulley SKU (`D18`)? | Extra machining | Stack height / BOM | Key trade-off |
|---|---|---|---|---|
| **A. Second pulley SKU (`20T GT2, 8 mm bore`)** | **No** (2 SKUs: 5 mm + 8 mm) | None | Lowest below deck; +1 pulley SKU | Simplest, stiffest belt-to-screw mount; minor extra stock SKU |
| **B. Machined `Ø5 mm` screw ends** | **Yes** | Turn/lathe 3× T8 ends to `Ø5 mm` | Compact | Local lathe cost & runout risk; custom non-interchangeable screws |
| **C. Separate `Ø5 mm` stub shafts + `5×8 mm` flexible couplers** | **Yes** | None | Tallest below deck; +3 couplers (+3 stub shafts/bearings) | Matches owner's `5×8 mm` coupler approach; **risk:** helical flex couplers can introduce axial/angular compliance under belt tension unless supported by a thrust/flange bearing above the coupler |

- **Note:** Confirm whether the **two passive (non-motor) leadscrews** will also use Option C (`5 mm` stub shafts + `5×8 mm` couplers) or Option A (`8 mm`-bore 20T pulleys). No Z-axis screw-dependent dimensions or Z steps/mm are locked until resolved.
""", encoding="utf-8")

# 2) Update requirements.csv
req_rows = []
with open(SEPM / "requirements.csv", "r", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        rid = r["req_id"]
        if rid == "REQ-PRD-002":
            r["statement"] = "Dimensional print accuracy on a 20 mm calibration cube shall measure 19.80–20.20 mm on every axis (X, Y, Z)."
        elif rid == "REQ-PRD-003":
            r["statement"] = "Assembled frame diagonal squareness difference across X-Y, X-Z, and Y-Z faces shall be <= TBD (owner) mm."
        elif rid == "REQ-PRD-005":
            r["statement"] = "Total mechanical+electrical assembly time: no limit for now; record actual hours (no pass/fail)."
        elif rid == "REQ-PRD-006":
            r["statement"] = "Unique custom part count (sheet + printed SKUs): no limit for now; record actual count (no pass/fail)."
        elif rid == "REQ-ZAX-002":
            r["statement"] = "The Z-axis shall use three T8 4-start (2 mm pitch) leadscrews driven by one NEMA 17 motor (5x8 mm flexible shaft coupler to motor leadscrew) via one closed-loop GT2 belt. Z steps/mm and screw-dependent dimensions NOT fixed yet (CR-007)."
        elif rid == "REQ-XYG-006":
            r["statement"] = "Both XY motors and bottom Z-belt drive shafts shall share one 20T GT2 pulley SKU (5 mm bore) — subject to CR-007 resolution for T8 8 mm leadscrew fit."
        req_rows.append(r)

with open(SEPM / "requirements.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(req_rows[0].keys()))
    w.writeheader()
    w.writerows(req_rows)

# 3) Regenerate tests/acceptance.md cleanly from updated requirements.csv (all NOT RUN)
tlines = [
    "# Acceptance Test Plan (Test-First — Updated)",
    "",
    "No test is marked `PASS` without recorded evidence in `tests/records/`. All physical and unexecuted checks remain `NOT RUN`.",
    "",
    "| Test ID | Req ID | Source | Subsys | Phase | Method | Numeric Pass Limit | Status |",
    "|---|---|---|---|---|---|---|---|",
]
for i, r in enumerate(req_rows, start=1):
    rid = r["req_id"]
    dec = r["source_decision"]
    sub = r["subsystem"]
    phase = r["phase"]
    method = "Demonstration" if sub == "FW" else ("Test" if rid in {"REQ-FRM-002a","REQ-FRM-002b","REQ-FRM-002c","REQ-XYG-005a","REQ-PRB-003","REQ-PRB-005b","REQ-PRD-001","REQ-PRD-002","REQ-PRD-003","REQ-PRD-004"} else "Inspection")
    if rid == "REQ-PRD-002":
        limit = "20 mm cube: X, Y, Z each 19.80–20.20 mm"
    elif rid == "REQ-PRD-003":
        limit = "TBD (owner)"
    elif rid in ("REQ-PRD-005", "REQ-PRD-006"):
        limit = "Record actual value only (no pass/fail)"
    elif rid == "REQ-ZAX-002":
        limit = "T8 4-start (2 mm pitch); Z steps/mm & screw dims TBD (CR-007)"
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

# 4) Update interfaces.csv (IF-004)
if_rows = []
with open(SEPM / "interfaces.csv", "r", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        if r["if_id"] == "IF-004":
            r["key_dimensions"] = "T8 4-start (2 mm pitch); 5x8 mm flexible coupler (NEMA 17 -> 8 mm screw); pulley bore TBD per CR-007; 2-screw flange mount + slots (2 of 3 mounts)"
            r["status"] = "OPEN (CR-007)"
        if_rows.append(r)
with open(SEPM / "interfaces.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(if_rows[0].keys()))
    w.writeheader()
    w.writerows(if_rows)

# 5) Append to decision_log.md
dl = (SEPM / "decision_log.md").read_text(encoding="utf-8")
add_lines = f"""| {TODAY} | OWN-PRD | `REQ-PRD-002`: 20 mm cube, each axis **19.80–20.20 mm**. `REQ-PRD-005`/`006`: no limit (record actuals, no pass/fail). `REQ-PRD-003`: stays `TBD`. | BASELINE |
| {TODAY} | OWN-T8  | Leadscrews confirmed **T8 4-start (2 mm pitch)**; Z steps/mm & screw-dependent dims NOT fixed yet. **5×8 mm flexible shaft coupler** connects NEMA 17 5 mm shaft to 8 mm leadscrew. | BASELINE |
| {TODAY} | CR-007  | `D18`: 5 mm-bore 20T pulley vs T8 8 mm leadscrew (compares 2nd SKU vs machined ends vs 5 mm stub shafts + couplers). | **OPEN** |
"""
if "CR-007" not in dl:
    (SEPM / "decision_log.md").write_text(dl.rstrip() + "\n" + add_lines, encoding="utf-8")

# 6) Add RSK-009 for flexible coupler axial play under belt tension (if not present)
risk_rows = list(csv.DictReader(open(SEPM / "risks.csv", encoding="utf-8")))
if not any(r["risk_id"] == "RSK-009" for r in risk_rows):
    risk_rows.append({
        "risk_id": "RSK-009", "impact": "MEDIUM", "likelihood": "MEDIUM", "category": "Mechanical",
        "description": "D18 5 mm-bore 20T pulley does not fit T8 8 mm leadscrew directly; helical 5x8 mm flexible couplers can flex/compress axially if carrying belt load.",
        "mitigation": "Support each leadscrew axially in its 2-screw flange bearing above the pulley/coupler; resolve CR-007 for passive leadscrews before locking Z-axis CAD.",
        "status": "OPEN",
    })
    with open(SEPM / "risks.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(risk_rows[0].keys()))
        w.writeheader()
        w.writerows(risk_rows)

print("DONE: Owner updates r2 applied.")
