"""Owner updates round 5 (2026-12-26) + reuse/SEPM scripted fix & link check.

- Moves HyperCube R010 copy from reuse/03_modify/XYG/hypercube/ to reuse/04_reference/XYG/hypercube/ (REF).
- Updates reuse_register.csv links & stale notes.
- Updates requirements.csv, tests/acceptance.md (fixes Marlin macro names!), interfaces.csv, make_buy.csv, traceability.csv, decision_log.md.
- Runs full link check across reuse/ untracked files, reuse_register paths, REQ<->TST<->traceability, and stale phrases.
"""
from __future__ import annotations

import csv
import re
import shutil
from pathlib import Path

ROOT = Path(r"d:\NextCloud\Documents\Jiddat3D\3DPrinting\JXY2-300")
SEPM = ROOT / "sepm"
REUSE = ROOT / "reuse"
TESTS = ROOT / "tests"
TODAY = "2026-12-26"

# 1) Move HyperCube copy from 03_modify -> 04_reference (never touch Inspiration/)
old_hc = REUSE / "03_modify/XYG/hypercube"
new_hc = REUSE / "04_reference/XYG/hypercube"
if old_hc.exists():
    new_hc.mkdir(parents=True, exist_ok=True)
    for item in old_hc.iterdir():
        shutil.move(str(item), str(new_hc / item.name))
    old_hc.rmdir()
    if not any((REUSE / "03_modify/XYG").iterdir()):
        (REUSE / "03_modify/XYG").rmdir()
    pmd = new_hc / "part.md"
    if pmd.exists():
        txt = pmd.read_text(encoding="utf-8")
        txt = txt.replace("`MOD`", "`REF`")
        pmd.write_text(txt, encoding="utf-8")

# 2) Fix reuse_register.csv links & stale notes
reg_rows = list(csv.DictReader(open(REUSE / "reuse_register.csv", encoding="utf-8")))
for r in reg_rows:
    if r["reg_id"] == "R010":
        r["class"] = "REF"
        r["copied_path"] = "reuse/04_reference/XYG/hypercube/XYG-001_hypercube-readme_B11.txt"
        r["required_changes"] = "REF only per owner decision (2026-12-26). New parts drawn from scratch."
        r["notes"] = "Owner-declared written permission kept outside workspace; classified REF by owner decision."
    elif r["reg_id"] == "R033" or r["reg_id"] == "R034":
        r["required_changes"] = "Use for X and Y homing ONLY (no Z microswitch; Z homes on BFPTouch). Adapt bolt to M3 if needed."
    elif r["reg_id"] == "R036":
        r["notes"] = "PCB 150.0x55.0 mm; holes 144.5x49.5 mm pitch; window 98.0x40.5 mm at (+13.3,+1.8); buzzer Ø13 at (136.2,44.5); encoder Ø7.5 at (137.3,26.25); reset Ø7.0 at (136.7,8.2) mm from PCB LL."
with open(REUSE / "reuse_register.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(reg_rows[0].keys()))
    w.writeheader()
    w.writerows(reg_rows)

# 3) Update requirements.csv
req_rows = list(csv.DictReader(open(SEPM / "requirements.csv", encoding="utf-8")))
updates = {
    "REQ-XYG-001": ("D01", "The motion system shall use a CoreXY belt architecture drawn from scratch in SolidCraft (HyperCube B11 = REF only)."),
    "REQ-FRM-003a": ("D04", "Open static frame, enclosed electronics bay, corners, motor mounts, and rear idler mounts shall be fiber-cut 1.6 mm CRMS (16 ga) per sepm/fab_constraints.md; frame includes mounting points for optional outer acrylic panels (printer must work without them)."),
    "REQ-XYG-004a": ("D10", "The X-axis and Y-axis shall each use two 10.0 mm OD smooth rods with LM10LUU linear bearings; verify LM10LUU length against travel and carriage space in CAD."),
    "REQ-XYG-004b": ("D10", "The Z-axis shall use smooth rods separate from the leadscrews: start with two 10.0 mm OD rods + LM10LUU bearings and confirm by skeleton constraint check (report if it fails)."),
    "REQ-ZAX-002": ("D11", "Z drive is FIXED: three T8 leadscrews (2 mm pitch, 4-start, 8 mm lead; Z = 400 steps/mm @ 1.8° motor, 1/16, 1:1; verify step angle per unit) in a triangle (2 front corners, 1 rear centre), one NEMA 17 under deck (20T 5 mm pulley) driving all three screws (20T 8 mm pulleys) via one closed GT2 belt. Do not change screw count or layout."),
    "REQ-ZAX-003b": ("D12", "Leadscrew bearing flange holes on the bottom CRMS deck shall be FIXED; belt tensioning slots shall be placed on the Z motor mount."),
    "REQ-ZAX-004": ("D13", "Each leadscrew bearing flange shall bolt directly with two fixed screws through the flat bottom CRMS deck (new design, Herator2 concept only; CR-003)."),
    "REQ-FRM-004": ("D15", "Structural and mechanical fasteners shall be metric M3 or M5 (approved exceptions: BFPTouch 2x 2x8 mm SG90 screws per CR-004; M8 hobbed bolt only if Wade's fallback is used)."),
    "REQ-EXT-001": ("D19", "Extruder shall be Bowden, mounted on the frame. Prefer a bought MK8-type kit (availability TBD); fallback is 3D-printed 3:1/4:1 herringbone Wade's with approved M8 hobbed bolt."),
    "REQ-TOOL-002": ("D20", "Hotend shall be a V6 hotend for 1.75 mm filament with standardized nozzles, heatbreaks, thermistors, and heater cartridges."),
    "REQ-BED-002": ("D21", "Build plate shall be a locally cut 310 x 310 mm glass or aluminum plate delivering a 300 x 300 mm usable print area."),
    "REQ-ELEC-006": ("D31", "X and Y homing shall use mechanical micro limit switches on 10 mm rod-clamp mounts. NO Z microswitch — Z homes on BFPTouch (Z-min)."),
    "REQ-FW-001": ("D31", "Firmware shall be lean Marlin 2.x configured for CoreXY, Mega/RAMPS, A4988, 2004 LCD, X/Y microswitches, and BFPTouch Z-min homing."),
    "REQ-PRB-001": ("D32", "BFPTouch (Bruno Porto, Printables 454827, CC BY 4.0) shall be always fitted and used for Z-min homing, bed probing, and auto bed mesh leveling."),
    "REQ-PRB-005b": ("D36", "Mains protective earth (PE) shall bond the sheet-metal frame, metallic bed support, and motor chassis, kept SEPARATE from the 12 V DC return (GND). Glass build plate is excluded from continuity tests."),
    "REQ-FW-002": ("D37", "Firmware shall enable AUTO_BED_LEVELING_BILINEAR (3x3 or 5x5 grid) with the always-fitted BFPTouch."),
    "REQ-FW-003": ("D38", "Firmware shall enable leveling fade height at 10.0 mm using Marlin macros ENABLE_LEVELING_FADE_HEIGHT and DEFAULT_LEVELING_FADE_HEIGHT 10.0 (M420 Z10)."),
}
for r in req_rows:
    if r["req_id"] in updates:
        r["source_decision"], r["statement"] = updates[r["req_id"]]

with open(SEPM / "requirements.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["req_id", "source_decision", "subsystem", "priority", "phase", "statement"])
    w.writeheader()
    w.writerows(req_rows)

# 4) Regenerate tests/acceptance.md (fixed Marlin macros + phase-tagged TBDs + all NOT RUN)
tlines = [
    "# Acceptance Test Plan (Test-First — Rev 4)",
    "",
    "No test is marked `PASS` without recorded evidence in `tests/records/`. All physical and unexecuted checks remain `NOT RUN`.",
    "",
    "| Test ID | Req ID | Source | Subsys | Phase | Method | Numeric Pass Limit | Status |",
    "|---|---|---|---|---|---|---|---|",
]
for i, r in enumerate(req_rows, start=1):
    rid, dec, sub, phase = r["req_id"], r["source_decision"], r["subsystem"], r["phase"]
    method = "Demonstration" if sub == "FW" else ("Test" if rid in {"REQ-FRM-002a","REQ-FRM-002b","REQ-FRM-002c","REQ-XYG-005a","REQ-PRB-003","REQ-PRB-005b","REQ-PRD-001","REQ-PRD-002","REQ-PRD-003","REQ-PRD-004","REQ-ZAX-005","REQ-ZAX-007"} else ("Analysis" if rid in {"REQ-ZAX-006","REQ-XYG-004a","REQ-XYG-004b"} else "Inspection"))
    limits = {
        "REQ-PRD-002": "20 mm cube: X, Y, Z each 19.80–20.20 mm",
        "REQ-PRD-003": "Diagonal diff <= 1.0 mm on each face (X-Y, X-Z, Y-Z)",
        "REQ-PRD-005": "Record actual hours only (no pass/fail)",
        "REQ-PRD-006": "Record actual count only (no pass/fail)",
        "REQ-ZAX-002": "3x T8 (8 mm lead, 400 steps/mm @ 1.8°/1/16) triangle + 1 motor + 1 closed GT2 belt",
        "REQ-ZAX-003b": "Flange holes fixed; tensioning slots on Z motor mount",
        "REQ-ZAX-005": "Rated for axial bed + radial belt load; KFL08 availability TBD (CAD ZAX phase)",
        "REQ-ZAX-006": "Wrap angle & teeth-in-mesh computed on all 4 Z pulleys; min limit TBD (CAD ZAX skeleton)",
        "REQ-ZAX-007": "Record bed drop speed/distance, Z unpowered; pass limit TBD (Phase 1 prototype test)",
        "REQ-XYG-004a": "10.00 +/- 0.05 mm OD; LM10LUU length vs travel checked (CAD XYG skeleton)",
        "REQ-XYG-004b": "2x 10.00 +/- 0.05 mm Z rods separate from screws; skeleton constraint check (CAD ZAX skeleton)",
        "REQ-XYG-006": "Exactly 2 SKUs: 20T GT2 5 mm bore & 20T GT2 8 mm bore",
        "REQ-FW-002": "AUTO_BED_LEVELING_BILINEAR enabled (3x3 or 5x5 grid)",
        "REQ-FW-003": "ENABLE_LEVELING_FADE_HEIGHT + DEFAULT_LEVELING_FADE_HEIGHT 10.0 (M420 Z10)",
        "REQ-FW-004": "DISABLE_INACTIVE_Z false (Z energized while idle)",
        "REQ-FRM-003b": "R_in = 2.0 +/- 0.3 mm; flange >= 10.0 mm (OML working datum)",
        "REQ-FRM-003c": "Hole/slot edge to bend line >= 8.0 mm",
        "REQ-FAB-001": "First-article record only (non-blocking); working K=0.42",
        "REQ-PRD-004": "PE continuity < 1.0 ohm (frame/bed-support/motors); PE separate from 12 V GND; glass excluded",
        "REQ-PRB-005b": "PE continuity < 1.0 ohm on frame, metallic bed support, motors; PE != 12 V GND; glass excluded",
        "REQ-PRD-007": "Separate commercial sheet <= PKR 50,000",
        "REQ-PRB-003": "5.0 +/- 0.2 V under load; GND < 0.5 ohm",
        "REQ-UI-001": "Window 98.0x40.5, enc Ø7.5, rst Ø7.0, buz Ø13.0 mm (BREP)",
        "REQ-BED-002": "Plate 310 x 310 mm; usable print area 300 x 300 mm",
        "REQ-BED-003": "Phase 1: space/mount/wiring path reserved; Phase 2: TBD (Phase 2 heated bed)",
        "REQ-BED-004": "Phase 2: denser perimeter loops; pass limit TBD (Phase 2 heated bed)",
        "REQ-EXT-001": "Frame-mounted Bowden; MK8 kit avail TBD (CAD EXT phase); Wade's M8 fallback",
        "REQ-TOOL-002": "V6 hotend, 1.75 mm filament",
        "REQ-ELEC-006": "X & Y microswitches on 10 mm rods; NO Z microswitch",
    }
    lim = limits.get(rid, (">= 300.0 mm unobstructed travel" if rid.startswith("REQ-FRM-002") else f"100% conformance to {rid}"))
    tlines.append(f"| TST-{i:03d} | {rid} | {dec} | {sub} | {phase} | {method} | {lim} | NOT RUN |")
(TESTS / "acceptance.md").write_text("\n".join(tlines) + "\n", encoding="utf-8")

# 5) Update interfaces.csv (remaining TBDs tagged with CAD phase!)
if_rows = list(csv.DictReader(open(SEPM / "interfaces.csv", encoding="utf-8")))
for r in if_rows:
    if r["if_id"] == "IF-001":
        r["status"] = "TBD (CAD FRM/XYG skeleton)"
    elif r["if_id"] == "IF-002":
        r["key_dimensions"] = "2x 10.0 mm OD X-rods + 2x 10.0 mm OD Y-rods + LM10LUU; spacing TBD (CAD XYG skeleton); GT2 6 mm belt"
        r["status"] = "TBD (CAD XYG skeleton)"
    elif r["if_id"] == "IF-003":
        r["key_dimensions"] = "24.5x46.5x23.9 mm BFPTouch body (BREP); always fitted; clear of fan exhaust; X/Y/Z probe offset TBD (CAD TOOL phase)"
    elif r["if_id"] == "IF-004":
        r["key_dimensions"] = "FIXED: 3x T8 (8 mm lead, 20T 8 mm pulley) triangle, 2-screw FIXED flange holes; 1x NEMA 17 (20T 5 mm pulley) w/ tensioning slots on Z motor mount; KFL08 candidate"
        r["status"] = "TBD (CAD ZAX skeleton — wrap & KFL08)"
    elif r["if_id"] == "IF-005":
        r["key_dimensions"] = "3-point tripod bed carriage + 2x 10 mm Z guide rods w/ LM10LUU (separate from screws); kinematic decoupling; TBD (CAD ZAX/BED skeleton)"
        r["status"] = "TBD (CAD ZAX/BED skeleton)"
    elif r["if_id"] == "IF-006":
        r["key_dimensions"] = "310x310 mm plate (300x300 usable); Phase 2 AC heater path reserved; PE separate from 12 V GND; glass excluded"
    elif r["if_id"] == "IF-008":
        r["key_dimensions"] = "5.0 V from dedicated buck (NOT Mega 5V); common 12 V GND (separate from mains PE); RAMPS Z-min/servo pins"
with open(SEPM / "interfaces.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(if_rows[0].keys()))
    w.writeheader()
    w.writerows(if_rows)

# 6) Update make_buy.csv
mb_rows = list(csv.DictReader(open(SEPM / "make_buy.csv", encoding="utf-8")))
for r in mb_rows:
    if r["id"] == "MB-003":
        r["item"] = "10 mm smooth rods (X, Y, and Z — Z starts with 2 rods) + LM10LUU linear bearings"
    elif r["id"] == "MB-007":
        r["item"] = "V6 hotend (1.75 mm) + nozzles + thermistor + heater"
    elif r["id"] == "MB-008":
        r["item"] = "Bowden frame-mounted extruder: prefer bought MK8-type kit (avail TBD); fallback Wade's geared (M8 exception)"
        r["action"] = "buy (fallback: new)"
    elif r["id"] == "MB-012":
        r["item"] = "310x310 mm glass or aluminum build plate (300x300 usable, Phase 1 cold bed)"
with open(SEPM / "make_buy.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(mb_rows[0].keys()))
    w.writeheader()
    w.writerows(mb_rows)

# 7) Update traceability.csv
sub_reuse = {
    "FRM": "NEW (open 1.6 mm CRMS frame + enclosed elec bay + opt. acrylic mounts)",
    "XYG": "NEW (flat steel + printed hybrid, 10 mm rods + LM10LUU, 625ZZ double-shear; HyperCube B11 REF)",
    "TOOL": "MOD (R007 Plate42 / R008-R009 V6 mount, 1.75 mm Bowden)",
    "EXT": "BUY (MK8 kit preferred) / fallback NEW (Wade's w/ M8 exception)",
    "ZAX": "NEW (FIXED 3x T8 triangle, 2x 10 mm rods + LM10LUU, fixed flanges, slotted Z motor mount)",
    "BED": "MOD (R006 kinematic concept; 310x310 plate; Phase 2 heater deferred)",
    "ELEC": "BUY + MOD (COTS + R033/R034 X/Y microswitches; PE separate from 12 V GND)",
    "UI": "ASIS + NEW (R036 LCD 2004 BREP + bezel cutout)",
    "PRB": "MUST (R001–R005 BFPTouch, always fitted, Z-min homing + ABL)",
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

# 8) Append Rev 4 to decision_log.md
dl = (SEPM / "decision_log.md").read_text(encoding="utf-8")
add = f"| {TODAY} | OWN-R5  | **Rev 4:** Z drive FIXED (3× T8 triangle, fixed flanges, slotted Z motor mount); 2× 10 mm Z guide rods (skeleton check); `LM10LUU`; Bowden frame MK8 pref / Wade's M8 fallback, V6 1.75 mm; Z homes on BFPTouch (no Z microswitch, always fitted); `310×310` plate; open frame + enclosed elec bay + opt. acrylic mounts; `B11` HyperCube → **`REF`**; PE separate from 12 V GND (glass excluded); Marlin fade macros fixed. | BASELINE |\n"
if "OWN-R5" not in dl:
    (SEPM / "decision_log.md").write_text(dl.rstrip() + "\n" + add, encoding="utf-8")

# 9) LINK & CONSISTENCY CHECK (report failures only)
failures = []
reg_paths = {r["copied_path"] for r in reg_rows if r["copied_path"] and not r["copied_path"].startswith("(")}
# Verify every registered copied_path exists
for rp in sorted(reg_paths):
    if not (ROOT / rp).exists():
        failures.append(f"BROKEN reuse_register path: {rp}")
# Verify no untracked payload files in reuse/
for p in sorted(REUSE.rglob("*")):
    if not p.is_file():
        continue
    if p.name in {"part.md", "reuse_register.csv"} or p.name.startswith("LICENSE_"):
        continue
    rel = p.relative_to(ROOT).as_posix()
    if rel not in reg_paths:
        failures.append(f"UNTRACKED file in reuse/: {rel}")
# Verify REQ <-> TST <-> traceability
acc_txt = (TESTS / "acceptance.md").read_text(encoding="utf-8")
req_ids = [r["req_id"] for r in req_rows]
tr_ids = [r["req_id"] for r in csv.DictReader(open(SEPM / "traceability.csv", encoding="utf-8"))]
for rid in req_ids:
    if rid not in acc_txt:
        failures.append(f"REQ missing in acceptance.md: {rid}")
if set(req_ids) != set(tr_ids):
    failures.append(f"REQ/traceability mismatch: {set(req_ids) ^ set(tr_ids)}")
# Verify wrong Marlin macro removed
if "Z_ENABLE_FADE_HEIGHT" in acc_txt or "Z_ENABLE_FADE_HEIGHT" in (SEPM / "requirements.csv").read_text(encoding="utf-8"):
    failures.append("STALE Marlin macro Z_ENABLE_FADE_HEIGHT found")

print(f"LINK CHECK COMPLETE: {len(failures)} failures (REQs={len(req_rows)}, copied_paths={len(reg_paths)})")
for fl in failures:
    print("  FAIL:", fl)
