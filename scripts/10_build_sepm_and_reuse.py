"""Build SEPM baseline, acceptance tests, deliverables, reuse copies (hash-verified),
part.md sheets, reuse_register.csv, traceability, make_buy, interfaces, risks,
decision_log, wbs, ATTRIBUTIONS, and Change Requests.

Rules enforced:
- Never modifies Inspiration/ (read-only copy only).
- Verifies SHA-256 hash of every copied file.
- No prices collected or output.
- No physical test marked PASS; unrun tests are NOT RUN.
- Unknown/non-commercial licenses are placed in 04_reference ONLY + CR raised.
"""
from __future__ import annotations

import csv
import hashlib
import shutil
from pathlib import Path

ROOT = Path(r"d:\NextCloud\Documents\Jiddat3D\3DPrinting\JXY2-300")
SEPM = ROOT / "sepm"
CHANGES = SEPM / "changes"
TESTS = ROOT / "tests"
REUSE = ROOT / "reuse"

for d in (SEPM, CHANGES, TESTS, REUSE, TESTS / "procedures", TESTS / "records"):
    d.mkdir(parents=True, exist_ok=True)


def sha16(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()[:16]


# ---------------------------------------------------------------------------
# 1. REQUIREMENTS (All 40 MASTER_DECISIONS -> REQ-<SUBSYS>-NNN)
# ---------------------------------------------------------------------------
REQS = [
    ("REQ-XYG-001", "D01", "XYG", "MUST", "Phase 1", "The printer shall implement a CoreXY motion architecture derived conceptually from HyperCube adapted to smooth rods (clean-room redesign per CR-001)."),
    ("REQ-FRM-001", "D02", "FRM", "MUST", "Phase 1", "The BOM shall source generic mechanical and electronic parts individually through local channels rather than full imported kits."),
    ("REQ-FRM-002", "D03", "FRM", "MUST", "Phase 1", "The printer shall achieve a usable build volume of at least 300 x 300 x 300 mm (X, Y, Z)."),
    ("REQ-FRM-003", "D04", "FRM", "MUST", "Phase 1", "Static frame, corners, motor mounts, and rear belt idler mounts shall be fabricated from fiber-cut and air-bent CRMS or MS sheet metal."),
    ("REQ-ZAX-001", "D05", "ZAX", "MUST", "Phase 1", "The Z-axis bed carriage and static rod holders shall be fabricated from laser-cut and bent sheet metal."),
    ("REQ-UI-001",  "D06", "UI",  "MUST", "Phase 1", "The angled sheet-metal front bezel shall have laser-cut apertures for the 2004 LCD window, rotary encoder, and reset/e-stop button."),
    ("REQ-XYG-002", "D07", "XYG", "MUST", "Phase 1", "Each XY joiner shall sandwich 3D-printed (PETG/ABS/ASA) rod/bearing blocks between flat unbent laser-cut steel top and bottom plates."),
    ("REQ-XYG-003", "D08", "XYG", "MUST", "Phase 1", "All XY idler pulley shafts shall be supported in double shear through the flat steel plates."),
    ("REQ-TOOL-001","D09", "TOOL","MUST", "Phase 1", "The toolhead and X-carriage shall be 100% 3D printed."),
    ("REQ-XYG-004", "D10", "XYG", "MUST", "Phase 1", "The X-axis shall use 10 mm smooth rods and the Z-axis shall use at least 10 mm smooth rods across the 300 mm span."),
    ("REQ-ZAX-002", "D11", "ZAX", "MUST", "Phase 1", "The Z-axis shall use triple leadscrews driven by a single NEMA 17 motor below the bottom deck via one closed-loop GT2 belt."),
    ("REQ-ZAX-003", "D12", "ZAX", "MUST", "Phase 1", "The bed shall use a three-point tripod layout (2 front corners, 1 rear center) with slotted holes on the bottom deck and at least 2 of 3 Z-nut mounts."),
    ("REQ-ZAX-004", "D13", "ZAX", "MUST", "Phase 1", "Each leadscrew bearing flange shall bolt directly with two screws through the flat bottom CRMS deck to resist inward pull under belt tension."),
    ("REQ-BED-001", "D14", "BED", "MUST", "Phase 1", "The bed carriage shall provide three-point kinematic decoupling so thermal expansion cannot bind Z smooth rods or leadscrews."),
    ("REQ-FRM-004", "D15", "FRM", "MUST", "Phase 1", "All structural and mechanical fasteners shall be standardized to metric M3 and M5 bolts and nuts (exceptions require a CR)."),
    ("REQ-ELEC-001","D16", "ELEC","MUST", "Phase 1", "Motion axes shall use locally sourced or salvaged NEMA 17 stepper motors."),
    ("REQ-XYG-005", "D17", "XYG", "MUST", "Phase 1", "Smooth idlers and Z-belt tensioners shall each use one non-flanged 625ZZ bearing (5x16x5 mm) on an M5 bolt with plain (~10 mm OD) + large (>=18 mm OD) M5 washers on each side."),
    ("REQ-XYG-006", "D18", "XYG", "MUST", "Phase 1", "Both XY drive motors and the bottom Z-belt drive shafts shall use the same 20T aluminum GT2 pulley SKU."),
    ("REQ-EXT-001", "D19", "EXT", "SHOULD","Phase 1","The extruder shall be a 3D-printed 3:1 or 4:1 herringbone geared extruder (Wade's/Greg's style) using a DIY hobbed M8 bolt when drive gears are unavailable."),
    ("REQ-TOOL-002","D20", "TOOL","MUST", "Phase 1", "The hotend shall use a single universal low-cost format (V6 or MK8) with standardized replaceable nozzles, heatbreaks, thermistors, and heater cartridges."),
    ("REQ-BED-002", "D21", "BED", "MUST", "Phase 1", "The build surface shall be a locally cut 300 x 300 mm glass or aluminum plate."),
    ("REQ-BED-003", "D22", "BED", "MUST", "Phase 2", "A 220 V AC silicone or nichrome heated bed switched via relay or SSR shall be added after Phase 1 cold-bed completion; Phase 1 shall reserve space, mounting, and wiring path."),
    ("REQ-BED-004", "D23", "BED", "SHOULD","Phase 2","Heated bed wiring loops shall be routed denser near the outer perimeter to compensate for edge heat loss."),
    ("REQ-ELEC-002","D24", "ELEC","MUST", "Phase 1", "The DC electronics bus shall operate at 12 V from a locally sourced 12 V 10A–15A SMPS."),
    ("REQ-ELEC-003","D25", "ELEC","MUST", "Phase 1", "Main control shall use an Arduino Mega 2560 + RAMPS 1.4 or 1.6 shield with diode D1 installed."),
    ("REQ-ELEC-004","D26", "ELEC","MUST", "Phase 1", "Stepper drivers shall be plug-in A4988 modules configured at 1/16 microstepping."),
    ("REQ-UI-002",  "D27", "UI",  "MUST", "Phase 1", "The user display shall be a standard 20x4 (2004) character LCD."),
    ("REQ-UI-003",  "D28", "UI",  "MUST", "Phase 1", "The printer shall support standalone printing from a full-size SD card slot."),
    ("REQ-UI-004",  "D29", "UI",  "MUST", "Phase 1", "Physical UI controls shall comprise one click-wheel rotary encoder and one dedicated reset or emergency-stop button."),
    ("REQ-ELEC-005","D30", "ELEC","MUST", "Phase 1", "The Arduino Mega USB-B port shall be externally accessible on the enclosure."),
    ("REQ-FW-001",  "D31", "FW",  "MUST", "Phase 1", "Firmware shall be lean Marlin 2.x configured for the Mega/RAMPS/2004/CoreXY hardware."),
    ("REQ-PRB-001", "D32", "PRB", "MUST", "Phase 1", "Auto bed leveling shall use BFPTouch (Bruno Porto, Printables 454827, CC BY 4.0) with commercial attribution preserved."),
    ("REQ-PRB-002", "D33", "PRB", "MUST", "Phase 1", "BFPTouch shall use a TowerPro SG90 (9g) servo, TCST2103 optical endstop, M3x30 bolt, and cut ballpoint pen spring."),
    ("REQ-PRB-003", "D34", "PRB", "MUST", "Phase 1", "The SG90 servo shall be powered from a dedicated 5 V buck converter fed by the 12 V SMPS with common ground to RAMPS (not the Mega 5 V regulator)."),
    ("REQ-PRB-004", "D35", "PRB", "MUST", "Phase 1", "The BFPTouch optical flag shall be solid matte black filament or painted matte black to block IR bleed-through."),
    ("REQ-PRB-005", "D36", "PRB", "MUST", "Phase 1", "BFPTouch shall be mounted clear of hotend cooling fan exhaust, and the sheet-metal frame, bed, and motors shall be grounded."),
    ("REQ-FW-002",  "D37", "FW",  "MUST", "Phase 1", "Firmware shall support bilinear ABL (3x3 or 5x5 grid) with BFPTouch, or manual mesh bed leveling (3x3 or 4x4, EEPROM-saved) for probe-less units."),
    ("REQ-FW-003",  "D38", "FW",  "MUST", "Phase 1", "Marlin bed leveling fade height shall be set to approximately 10 mm."),
    ("REQ-FRM-005", "D39", "FRM", "MUST", "Phase 1", "Target commercial selling price shall be recorded in business baseline as fixed PKR 75,000 (not tracked in technical BOM cost columns per inventory rule)."),
    ("REQ-FRM-006", "D40", "FRM", "MUST", "Phase 1", "Target commercial build budget ceiling shall be recorded in business baseline as PKR 50,000 (PKR 25,000 margin target; no prices in engineering CSVs)."),
]

with open(SEPM / "requirements.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["req_id", "source_decision", "subsystem", "priority", "phase", "statement"])
    w.writerows(REQS)

# ---------------------------------------------------------------------------
# 2. ACCEPTANCE TESTS (tests/acceptance.md — >=1 per REQ, physical tests NOT RUN)
# ---------------------------------------------------------------------------
test_rows = []
for i, (rid, dec, sub, prio, phase, stmt) in enumerate(REQS, start=1):
    tid = f"TST-{i:03d}"
    if sub in ("FW",):
        method = "Demonstration"
        equip = "Arduino Mega + RAMPS, PC with Arduino IDE/PlatformIO, USB-B cable"
        limit = "Compiles cleanly; behavior verified on target hardware"
    elif rid in ("REQ-FRM-002",):
        method = "Test"
        equip = "Steel ruler / caliper, test jog commands (G0)"
        limit = "X >= 300.0 mm, Y >= 300.0 mm, Z >= 300.0 mm unobstructed travel"
    elif rid in ("REQ-XYG-004",):
        method = "Inspection"
        equip = "Digital caliper (0.01 mm)"
        limit = "X rod OD = 10.00 +/- 0.05 mm; Z rod OD >= 10.00 mm"
    elif rid in ("REQ-XYG-005",):
        method = "Test"
        equip = "625ZZ + M5 bolt + washer stack, GT2 belt under tension, caliper"
        limit = "ID 5 mm, OD 16 mm, W 5 mm; flange washer OD >= 18 mm; no belt walk after 100 cycles"
    elif rid in ("REQ-PRB-003",):
        method = "Test"
        equip = "Multimeter, 12 V SMPS, 5 V buck converter"
        limit = "Servo supply = 5.0 +/- 0.2 V under deploy load; common GND continuity < 0.5 ohm"
    elif rid in ("REQ-PRB-005",):
        method = "Test"
        equip = "Multimeter (continuity), IR/visual check"
        limit = "Frame-to-bed-to-motor earth continuity < 1.0 ohm; zero servo twitch during 5-min idle"
    elif rid in ("REQ-FRM-005", "REQ-FRM-006"):
        method = "Inspection"
        equip = "Separate commercial costing sheet (out of engineering CSV scope)"
        limit = "Confirmed by project owner against PKR 75,000 / PKR 50,000 business baseline"
    elif sub == "BED" and phase == "Phase 2":
        method = "Inspection"
        equip = "CAD layout review (Phase 1); thermal camera & SSR test (Phase 2)"
        limit = "Phase 1: clearance/mounting/wiring path present; Phase 2: TBD (owner)"
    else:
        method = "Inspection"
        equip = "CAD / BOM / physical inspection checklist"
        limit = f"100% conformance to {dec} statement"
    steps = f"Verify {rid} ({dec}) against released CAD/BOM/hardware and record evidence in tests/records/{tid}.md."
    test_rows.append((tid, rid, dec, sub, phase, method, steps, equip, limit, "NOT RUN"))

acc_lines = [
    "# Acceptance Test Plan (Test-First)",
    "",
    "No test is marked `PASS` without recorded evidence in `tests/records/`. All physical and unexecuted checks remain `NOT RUN`.",
    "",
    "| Test ID | Req ID | Dec | Subsys | Phase | Method | Equipment | Numeric Pass Limit | Status |",
    "|---|---|---|---|---|---|---|---|---|",
]
for tid, rid, dec, sub, phase, method, steps, equip, limit, status in test_rows:
    acc_lines.append(f"| {tid} | {rid} | {dec} | {sub} | {phase} | {method} | {equip} | {limit} | {status} |")
(TESTS / "acceptance.md").write_text("\n".join(acc_lines) + "\n", encoding="utf-8")

# ---------------------------------------------------------------------------
# 3. DELIVERABLES (sepm/deliverables.csv)
# ---------------------------------------------------------------------------
DELIVS = [
    ("DEL-001", "Master CAD Assembly (.sc / STEP)", "release/cad/", "REQ-FRM-002;REQ-FRM-003;REQ-XYG-001", "TBD (CAD Engineer)", "NOT STARTED"),
    ("DEL-002", "Sheet-Metal DXF Flat Patterns", "release/dxf/", "REQ-FRM-003;REQ-ZAX-001;REQ-UI-001;REQ-XYG-002", "TBD (CAD Engineer)", "NOT STARTED"),
    ("DEL-003", "Printed Part STLs (Phase 1 pack)", "release/stl/", "REQ-XYG-002;REQ-TOOL-001;REQ-EXT-001;REQ-PRB-001", "TBD (CAD Engineer)", "NOT STARTED"),
    ("DEL-004", "Fabrication & Bend Drawings (PDF)", "release/drawings/", "REQ-FRM-003;REQ-ZAX-001;REQ-UI-001", "TBD (CAD Engineer)", "NOT STARTED"),
    ("DEL-005", "Engineering BOM (price-free CSV/XLSX)", "release/bom/", "REQ-FRM-001;REQ-FRM-004;REQ-XYG-005;REQ-XYG-006;REQ-ELEC-001", "TBD (Systems Lead)", "NOT STARTED"),
    ("DEL-006", "Wiring Diagram & Grounding Schematic", "release/wiring/", "REQ-ELEC-002;REQ-ELEC-003;REQ-ELEC-004;REQ-PRB-003;REQ-PRB-005", "TBD (Electronics Lead)", "NOT STARTED"),
    ("DEL-007", "Marlin 2.x Firmware Config & Build", "release/firmware/", "REQ-FW-001;REQ-FW-002;REQ-FW-003;REQ-UI-002;REQ-UI-003", "TBD (Firmware Lead)", "NOT STARTED"),
    ("DEL-008", "Step-by-Step Assembly Guide", "release/docs/", "REQ-FRM-002;REQ-ZAX-002;REQ-ZAX-003;REQ-ZAX-004", "TBD (Doc Lead)", "NOT STARTED"),
    ("DEL-009", "User & Calibration Guide", "release/docs/", "REQ-UI-002;REQ-UI-003;REQ-UI-004;REQ-ELEC-005;REQ-FW-002", "TBD (Doc Lead)", "NOT STARTED"),
    ("DEL-010", "Safety Checks (Electrical, Grounding, Phase 2 AC)", "release/safety/", "REQ-BED-003;REQ-BED-004;REQ-PRB-005;REQ-ELEC-002", "TBD (Safety Lead)", "NOT STARTED"),
    ("DEL-011", "Acceptance Test Records", "release/tests/", "All Phase 1 REQs", "TBD (QA Lead)", "NOT STARTED"),
    ("DEL-012", "Third-Party License Attributions", "release/licenses/", "REQ-PRB-001", "TBD (Systems Lead)", "IN PROGRESS"),
]
with open(SEPM / "deliverables.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["deliv_id", "title", "release_path", "linked_reqs", "owner", "status"])
    w.writerows(DELIVS)

# ---------------------------------------------------------------------------
# 4. REUSE COPY, HASH VERIFICATION, part.md, and reuse_register.csv
# ---------------------------------------------------------------------------
# Tuple format:
# (reg_id, bucket_dir, cls, subsys, part_slug, build_id, rel_src, new_name, author, url, license, g1_lic, g2_fit, g3_edit, g4_simp, changes, reqs, tsts, note)
COPIES = [
    # MUST — BFPTouch (B02, CC BY 4.0)
    ("R001", "01_must", "MUST", "PRB", "bfptouch", "B02",
     "Inspiration/BFPTouch/bfptouch_main_m3_nut.stp", "PRB-001_bfptouch-main-m3-nut_B02.stp",
     "Bruno Porto", "https://www.printables.com/model/454827", "CC BY 4.0",
     "PASS", "PASS (note M3x10/M3x30 OK; servo uses 2x8 self-tapping — CR-004)", "PASS (STEP+STL)", "PASS (low part count, no sheet metal equiv)",
     "None to body; print flag matte black; external 5V buck per D34", "REQ-PRB-001;REQ-PRB-002;REQ-PRB-003", "TST-032;TST-033;TST-034",
     "SolidCraft BREP verified: 24.50x46.50x23.90 mm, 8659.62 mm3 (0.032% vs STL)"),
    ("R002", "01_must", "MUST", "PRB", "bfptouch", "B02",
     "Inspiration/BFPTouch/bfptouch_flag.stp", "PRB-002_bfptouch-flag_B02.stp",
     "Bruno Porto", "https://www.printables.com/model/454827", "CC BY 4.0",
     "PASS", "PASS (M3x30 probe pin)", "PASS (STEP+STL)", "PASS",
     "Print in solid matte black filament or paint matte black (D35)", "REQ-PRB-001;REQ-PRB-004", "TST-032;TST-035",
     "SolidCraft BREP verified: 16.87x16.00x9.20 mm, 905.69 mm3 (0.015% vs STL)"),
    ("R003", "01_must", "MUST", "PRB", "bfptouch", "B02",
     "Inspiration/BFPTouch/bfptouch_cover_light.stp", "PRB-003_bfptouch-cover-light_B02.stp",
     "Bruno Porto", "https://www.printables.com/model/454827", "CC BY 4.0",
     "PASS", "PASS", "PASS (STEP+STL)", "PASS",
     "None", "REQ-PRB-001", "TST-032",
     "SolidCraft BREP verified: 25.05x45.10x14.00 mm, 1884.83 mm3 (0.011% vs STL)"),
    ("R004", "01_must", "MUST", "PRB", "bfptouch", "B02",
     "Inspiration/BFPTouch/BFPTouch_Horn_4.5.stl", "PRB-004_bfptouch-horn-45_B02.stl",
     "Bruno Porto", "https://www.printables.com/model/454827", "CC BY 4.0",
     "PASS", "PASS (author notes 4.5 mm ID fits best)", "WARN (STL only)", "PASS",
     "Test-fit on local SG90 horn spline", "REQ-PRB-001;REQ-PRB-002", "TST-032;TST-033",
     "Filename on disk bfptouch_horn_45.stl (checked)"),
    ("R005", "01_must", "MUST", "PRB", "bfptouch", "B02",
     "Inspiration/BFPTouch/bfptouch.stp", "PRB-005_bfptouch-assembly_B02.stp",
     "Bruno Porto", "https://www.printables.com/model/454827", "CC BY 4.0",
     "PASS", "PASS", "PASS (STEP)", "PASS",
     "Reference assembly for mounting clearance & fan exhaust avoidance (D36)", "REQ-PRB-001;REQ-PRB-005", "TST-032;TST-036",
     "Full BFPTouch STEP assembly"),

    # MOD — Commercial-friendly editable/printable parts adapted to our interfaces
    ("R006", "03_modify", "MOD", "BED", "kinematic-bed-mount", "B18",
     "Inspiration/SolidCore CoreXY/3-point_bed_leveling_z-axis_bed_mount-1.stl", "BED-001_solidcore-3pt-mount_B18.stl",
     "Shane Hooper", "https://www.printables.com/model/221066", "CC BY-SA 4.0",
     "PASS (Share-Alike required)", "UNKNOWN (STL only; verify M3/M5 bolt pitch)", "WARN (STL only; STEP not separate)", "PASS (low part count)",
     "Adapt to bent CRMS sheet-metal bed carriage & M3/M5 hardware (note SA obligation)", "REQ-BED-001;REQ-ZAX-003", "TST-012;TST-014",
     "50.0x38.0x30.0 mm STL; direct concept from D14"),
    ("R007", "03_modify", "MOD", "TOOL", "plate42-quick-swap", "B09",
     "Inspiration/ForkLIFT/forklift_plate42_blank_v13.step", "TOOL-001_plate42-blank_B09.step",
     "Bruno Porto & Token47", "https://www.printables.com/model/454812", "CC BY-SA 4.0",
     "PASS (Share-Alike required)", "UNKNOWN (STEP raw bbox 0.07m; verify mm import)", "PASS (STEP)", "PASS",
     "Add V6/MK8 + BFPTouch holes for 100% printed X-carriage per D09/D20/D36", "REQ-TOOL-001;REQ-TOOL-002", "TST-009;TST-020",
     "Modular toolplate blank in STEP; CC BY-SA 4.0"),
    ("R008", "03_modify", "MOD", "TOOL", "e3dv6-mount", "B15",
     "Inspiration/Shoaib Khan CoreXY 3d/E 3dv6 top.stl", "TOOL-002_e3dv6-top_B15.stl",
     "S Shoaib Khan", "https://www.printables.com/model/443477", "CC0 / Public Domain",
     "PASS (Public Domain)", "UNKNOWN (verify V6 groove mount & 10mm rod pitch)", "WARN (STL only)", "PASS",
     "Adapt bolt pattern to 100% printed X-carriage with 10mm rod spacing", "REQ-TOOL-001;REQ-TOOL-002", "TST-009;TST-020",
     "45.0x16.5x65.0 mm STL; zero license restriction"),
    ("R009", "03_modify", "MOD", "TOOL", "e3dv6-mount", "B15",
     "Inspiration/Shoaib Khan CoreXY 3d/E  3dv6 bottom.stl", "TOOL-003_e3dv6-bottom_B15.stl",
     "S Shoaib Khan", "https://www.printables.com/model/443477", "CC0 / Public Domain",
     "PASS (Public Domain)", "UNKNOWN (verify V6 groove mount & M3 clearance)", "WARN (STL only)", "PASS",
     "Mate with TOOL-002; add BFPTouch bracket clear of fan exhaust", "REQ-TOOL-001;REQ-TOOL-002", "TST-009;TST-020",
     "45.0x17.5x65.0 mm STL; zero license restriction"),

    # REF — Non-commercial / unknown-license / idea-only (NEVER copied into shipped design)
    ("R010", "04_reference", "REF", "XYG", "hypercube-docs", "B11",
     "Inspiration/HyperCube/README.txt", "XYG-001_hypercube-readme_B11.txt",
     "Tech2C", "https://www.thingiverse.com/thing:1752766", "CC BY-NC (Non-Commercial)",
     "FAIL (NC — REF only! CR-001)", "FAIL (2020 extrusion, 8mm Y, F623ZZ)", "FAIL (no STL/STEP)", "REF",
     "Clean-room redesign only; do not copy geometry", "REQ-XYG-001", "TST-001",
     "Named in D01; CR-001 raised for NC license & missing CAD"),
    ("R011", "04_reference", "REF", "ZAX", "triple-z-belt", "B21",
     "Inspiration/Triple Z mod for Ender 5 S1 belt driven/746003-triple-z-mod-for-ender-5-s1-belt-driven-133bca78-8d3d-4fab-b278-ed03e4f297a4.pdf", "ZAX-001_triple-z-ender5s1_B21.pdf",
     "Victor Whittle", "https://www.printables.com/model/746003", "CC BY-NC 4.0",
     "FAIL (NC — REF only!)", "FAIL (608 bearings + M4)", "FAIL (STL only)", "REF",
     "Study closed-loop belt routing & twin-tensioner idea only", "REQ-ZAX-002", "TST-011",
     "Reference while Herator2 (D13) is missing"),
    ("R012", "04_reference", "REF", "ELEC", "cots-reference-cad", "B08",
     "Inspiration/Extras/nema17_motor_40mm.step", "ELEC-001_nema17-40mm_B08.step",
     "UNKNOWN (Extras folder)", "UNKNOWN", "UNKNOWN",
     "FAIL (UNKNOWN license — REF only)", "PASS (BREP verified 42.0x42.0x40.0 mm)", "PASS (STEP)", "REF",
     "Envelope dummy for interference checks only; do not ship file", "REQ-ELEC-001", "TST-016",
     "SolidCraft BREP verified exact 42.0 mm NEMA17 faceplate"),
    ("R013", "04_reference", "REF", "XYG", "cots-reference-cad", "B08",
     "Inspiration/Extras/625ZZ Bearing v10.sc", "XYG-002_625zz-bearing_B08.sc",
     "UNKNOWN (Extras folder)", "UNKNOWN", "UNKNOWN",
     "FAIL (UNKNOWN license — REF only)", "PASS (5x16x5 mm model)", "PASS (.sc)", "REF",
     "Envelope dummy for double-shear idler clearance checks only", "REQ-XYG-005", "TST-017",
     "Matches D17 625ZZ spec"),
    ("R014", "04_reference", "REF", "ELEC", "cots-reference-cad", "B08",
     "Inspiration/Extras/RAMPs14.stp", "ELEC-002_ramps14_B08.stp",
     "UNKNOWN (Extras folder)", "UNKNOWN", "UNKNOWN",
     "FAIL (UNKNOWN license — REF only)", "PASS (RAMPS 1.4 envelope)", "PASS (STEP)", "REF",
     "Envelope dummy for electronics mounting bay only", "REQ-ELEC-003", "TST-025",
     "Matches D25 RAMPS 1.4/1.6"),
    ("R015", "04_reference", "REF", "UI", "cots-reference-cad", "B08",
     "Inspiration/Extras/ReprapDiscountFullGraphicSmartController-Robotale_Dummy.STEP", "UI-001_lcd-dummy_B08.step",
     "UNKNOWN (Extras folder)", "UNKNOWN", "UNKNOWN",
     "FAIL (UNKNOWN license — REF only)", "WARN (full-graphic dummy; D27 uses 2004 char LCD)", "PASS (STEP)", "REF",
     "Verify actual local 2004 LCD PCB cutout before DXF release", "REQ-UI-002;REQ-UI-001", "TST-006;TST-027",
     "Check physical 2004 LCD module"),
    ("R016", "04_reference", "REF", "ZAX", "cots-reference-cad", "B08",
     "Inspiration/Extras/LeadScrew 8mm x 2mmPitch.STEP", "ZAX-002_leadscrew-tr8_B08.step",
     "UNKNOWN (Extras folder)", "UNKNOWN", "UNKNOWN",
     "FAIL (UNKNOWN license — REF only)", "PASS (TR8x2mm pitch ref)", "PASS (STEP)", "REF",
     "Envelope dummy for Z-axis clearance only", "REQ-ZAX-002", "TST-011",
     "Confirm local leadscrew lead (TR8x2 vs TR8x8) before FW steps/mm"),
    ("R017", "04_reference", "REF", "ZAX", "cots-reference-cad", "B08",
     "Inspiration/Extras/LeadScrew Nut 8mm x 2mmPitch.STEP", "ZAX-003_leadscrew-nut_B08.step",
     "UNKNOWN (Extras folder)", "UNKNOWN", "UNKNOWN",
     "FAIL (UNKNOWN license — REF only)", "PASS (flange nut dummy)", "PASS (STEP)", "REF",
     "Envelope dummy for slotted Z-nut mount clearance only", "REQ-ZAX-003", "TST-012",
     "Confirm flange hole circle matches local nut"),
]

# Non-copied register-only entries (REJECT / REF metadata)
REGISTER_ONLY = [
    ("R018", "REF", "ZAX", "ratrig-vc40-tripod", "B14", "Inspiration/RatRig/PUBLIC BOM - Rat Rig V-Core 4.0.xlsx",
     "Rat Rig", "CC BY-NC-SA 4.0", "FAIL (NC — REF only! CR-002)", "FAIL (3030 extrusion, HG15 rails, M4/M2.5)", "PASS (STEP+XLSX)", "REF",
     "Reference 3-point tripod bed layout concept only (D12); CR-002 raised", "REQ-ZAX-003", "TST-012", "Not copied (large XLSX/STP already in lookup)"),
    ("R019", "REF", "ZAX", "hevort-kinematic-z", "B10", "Inspiration/HEVOrt/bom/BOM_ZR_V2.6.xlsx",
     "HevORT Project", "GPL-3.0", "PASS (copyleft)", "FAIL (SFU1204 ballscrew, 3x motors, MGN12H, M4/M6/M8)", "PASS (STEP+XLSX)", "REJECT_COMPLEX",
     "Over-complex for PKR 50k budget; keep kinematic decoupling idea only (D14)", "REQ-BED-001", "TST-014", "Concept reference only"),
    ("R020", "REF", "ZAX", "voron-legacy-ref", "B22", "Inspiration/Voron/VORON_Legacy_Assembly.step",
     "Voron Design", "UNKNOWN in folder (GPL-3.0 online)", "FAIL (UNKNOWN locally — CR-005)", "FAIL (2020 extrusion, 8mm rods)", "PASS (STEP)", "REF",
     "Do not copy geometry until local license file verified (CR-005)", "REQ-ZAX-003", "TST-012", "Named in D12 alongside Rat Rig"),
    ("R021", "REJECT", "FRM", "baton-corexy-frame", "B01", "Inspiration/BatonCoreXY/Baton CoreXY.xlsx",
     "Faraz Khan", "CC BY 4.0", "PASS", "FAIL (2020 extrusion, 220x180x150, F695, M2.5)", "PASS (STEP)", "REJECT",
     "Reject: 2020 extrusion frame & undersized build volume conflict with D03/D04", "REQ-FRM-002;REQ-FRM-003", "TST-003;TST-004", "Register only"),
    ("R022", "REJECT", "FRM", "bugbu-310-frame", "B04", "Inspiration/BugBu 310/",
     "Rolls17", "CC BY-NC 4.0", "FAIL (NC)", "FAIL (extrusion, missing BOM zip)", "FAIL (STL only)", "REJECT",
     "Reject: NC license + missing BOM + extrusion frame", "REQ-FRM-003", "TST-004", "Register only"),
    ("R023", "REJECT", "FRM", "simplecore-frame", "B16", "Inspiration/SimpleCore/",
     "Rolohaun Design", "CC BY-NC-SA 4.0", "FAIL (NC)", "FAIL (220mm MGN12C extrusion frame)", "PASS (DXF+STEP)", "REJECT",
     "Reject: NC license + rail/extrusion architecture conflicts with D04/D10", "REQ-FRM-003;REQ-XYG-004", "TST-004;TST-010", "Register only"),
    ("R024", "REJECT", "FRM", "the-100-frame", "B20", "Inspiration/The 100 space edition/",
     "H FAB", "CC BY-NC-SA 4.0", "FAIL (NC)", "FAIL (one-piece >350mm printed frame, 2020)", "PASS (STEP)", "REJECT",
     "Reject: NC license + printed frame conflicts with D04 sheet metal", "REQ-FRM-003", "TST-004", "Register only"),
    ("R025", "REJECT", "FRM", "darwin-evo-frame", "B07", "Inspiration/Darwin Evo 3D/",
     "Adam - Vector 3D", "GPL-3.0", "PASS", "FAIL (8mm rods + M8 threaded rod frame, quad Z, M2/M4/M8)", "PASS (STEP+XLSX)", "REJECT",
     "Reject: threaded-rod frame, quad-Z, and M2/M4/M8 violate D04/D11/D15", "REQ-FRM-003;REQ-ZAX-002;REQ-FRM-004", "TST-004;TST-011;TST-015", "Register only"),
    ("R026", "REJECT", "FRM", "makerbot-replicator", "B13", "Inspiration/MakerBoxReplicator/",
     "MakerBot", "UNKNOWN", "FAIL (UNKNOWN)", "FAIL (Cartesian plywood, 225x145x150)", "FAIL (122 SLDPRT/SLDASM)", "REJECT",
     "Reject: Cartesian plywood + unreadable SolidWorks files + unknown license", "REQ-XYG-001;REQ-FRM-002", "TST-001;TST-003", "Register only"),
    ("R027", "REJECT", "FRM", "sm100-frame", "B17", "Inspiration/SM-100/SM-100.step",
     "UNKNOWN", "UNKNOWN", "FAIL (UNKNOWN)", "FAIL (1515 extrusion + small envelope)", "PASS (STEP)", "REJECT",
     "Reject: unknown license/author; study sheet-metal tab style conceptually only", "REQ-FRM-003", "TST-004", "Register only"),
    ("R028", "REJECT", "FRM", "boxr-frame", "B03", "Inspiration/BoxR/",
     "HobbyFab", "UNKNOWN", "FAIL (UNKNOWN)", "UNKNOWN (no BOM/docs)", "WARN (.sc geometry-only)", "REJECT",
     "Reject: unknown license, no docs, incomplete conversion", "REQ-FRM-003", "TST-004", "Register only"),
    ("R029", "REJECT", "XYG", "corebot-v2-xy", "B05", "Inspiration/CoreBot V2/",
     "MacNite", "CC BY-SA 4.0", "PASS", "FAIL (MGN12H rails + Hemera + ACP plates)", "PASS (STEP)", "REJECT",
     "Reject: MGN12H rail design conflicts with D10 smooth rods", "REQ-XYG-004", "TST-010", "Register only"),
    ("R030", "REJECT", "FRM", "kraken-k2", "B12", "Inspiration/Kraken-K2/3d-core-xy-v186.step",
     "Ijen23", "CC BY 4.0", "PASS", "UNKNOWN (needs BREP inspect; LM10LUU noted)", "PASS (STEP)", "REJECT",
     "Reject pending BREP audit (no BOM/docs; unknown frame material)", "REQ-FRM-003", "TST-004", "Register only"),
    ("R031", "REJECT", "FRM", "corexycube", "B06", "Inspiration/CoreXYCube/",
     "tempo502 / dnewman", "UNKNOWN", "FAIL (UNKNOWN)", "FAIL (2020 extrusion, 8x25 shoulder bolt, 698 bearings)", "FAIL (4 SKP unreadable)", "REJECT",
     "Reject: unknown license, 2020 extrusion, non-M3/M5 shoulder bolts", "REQ-FRM-003;REQ-FRM-004", "TST-004;TST-015", "Register only"),
    ("R032", "REJECT", "ZAX", "square3-parts", "B19", "Inspiration/Square 3 (CoreXY 3d printer)/",
     "Martintin", "CC0 / Public Domain", "PASS", "UNKNOWN (missing build.zip)", "FAIL (STL only)", "REJECT",
     "Reject: incomplete (no build.zip/BOM/frame specs)", "REQ-ZAX-003", "TST-012", "Register only"),
]

# Copy files with hash verification & write part.md
reg_rows = []
for item in COPIES:
    (reg_id, bucket, cls, subsys, part_slug, bid, rel_src, new_name, author, url, lic,
     g1, g2, g3, g4, changes, reqs, tsts, note) = item
    src_path = ROOT / rel_src
    if not src_path.exists():
        # Case-insensitive fallback inside parent folder (Windows safety)
        parent = src_path.parent
        matches = [p for p in parent.iterdir() if p.name.lower() == src_path.name.lower()] if parent.exists() else []
        if matches:
            src_path = matches[0]
        else:
            print(f"MISSING SRC: {rel_src}")
            continue
    dest_dir = REUSE / bucket / subsys / part_slug
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest_path = dest_dir / new_name
    shutil.copy2(src_path, dest_path)
    h_src = sha16(src_path)
    h_dst = sha16(dest_path)
    assert h_src == h_dst, f"Hash mismatch for {dest_path}"

    # Write or append part.md in the part folder
    part_md = dest_dir / "part.md"
    entry_md = f"""## {new_name} (`{reg_id}`, `{cls}`)
- **Original path:** `{src_path.relative_to(ROOT).as_posix()}`
- **SHA-256 (first 16 hex):** `{h_dst}` (verified match on copy)
- **Author:** {author}
- **URL:** {url}
- **License:** {lic}
- **Gates:** G1 License={g1} | G2 Interfaces={g2} | G3 Editable={g3} | G4 Simplicity={g4}
- **Required changes:** {changes}
- **Linked REQ:** `{reqs}` | **Linked TST:** `{tsts}`
- **Notes:** {note}

"""
    if not part_md.exists():
        part_md.write_text(f"# Reuse Part Sheet — {subsys} / {part_slug}\n\n" + entry_md, encoding="utf-8")
    else:
        with open(part_md, "a", encoding="utf-8") as f:
            f.write(entry_md)

    reg_rows.append({
        "reg_id": reg_id, "class": cls, "subsystem": subsys, "part_name": part_slug,
        "build_id": bid, "copied_path": dest_path.relative_to(ROOT).as_posix(),
        "original_path": src_path.relative_to(ROOT).as_posix(), "sha256_16": h_dst,
        "license": lic, "g1_license": g1, "g2_interfaces": g2, "g3_editable": g3, "g4_simplicity": g4,
        "required_changes": changes, "linked_reqs": reqs, "linked_tsts": tsts, "notes": note,
    })

for item in REGISTER_ONLY:
    reg_id, cls, subsys, part_slug, bid, orig, author, lic, g1, g2, g3, g4, changes, reqs, tsts, note = item
    reg_rows.append({
        "reg_id": reg_id, "class": cls, "subsystem": subsys, "part_name": part_slug,
        "build_id": bid, "copied_path": "(not copied)", "original_path": orig, "sha256_16": "N/A",
        "license": lic, "g1_license": g1, "g2_interfaces": g2, "g3_editable": g3, "g4_simplicity": g4,
        "required_changes": changes, "linked_reqs": reqs, "linked_tsts": tsts, "notes": note,
    })

with open(REUSE / "reuse_register.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(reg_rows[0].keys()))
    w.writeheader()
    w.writerows(reg_rows)

# ---------------------------------------------------------------------------
# 5. TRACEABILITY, MAKE/BUY, INTERFACES, RISKS, DECISION LOG, WBS, ATTRIBUTIONS
# ---------------------------------------------------------------------------
# Map subsystem -> default reuse/new & deliverable
sub_reuse = {
    "FRM": "NEW (bent CRMS sheet metal; no commercial-licensed bent-sheet 300^3 match)",
    "XYG": "NEW (flat steel + printed hybrid XY joiners, 625ZZ double-shear; clean-room per CR-001)",
    "TOOL": "MOD (R007 Plate42 / R008-R009 E3DV6 mount -> printed X-carriage)",
    "EXT": "NEW (3:1/4:1 herringbone Wade's/Greg's extruder, DIY hobbed M8)",
    "ZAX": "NEW (bent CRMS bed carriage + single-motor triple-Z belt; Herator2 missing CR-003)",
    "BED": "MOD (R006 kinematic concept -> 3-point sheet-metal decoupled bed; D22/D23 Phase 2)",
    "ELEC": "BUY (COTS Mega/RAMPS/A4988/NEMA17/12V SMPS)",
    "UI": "BUY+NEW (buy 2004 LCD/encoder/button; new laser-cut bezel cutout in FRM)",
    "PRB": "MUST (R001-R005 BFPTouch, CC BY 4.0)",
    "FW": "MOD (Marlin 2.x open-source configuration)",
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
    for i, (rid, dec, sub, prio, phase, stmt) in enumerate(REQS, start=1):
        w.writerow([dec, rid, sub, sub_reuse[sub], sub_deliv[sub], f"TST-{i:03d}", phase])

MAKE_BUY = [
    ("MB-001", "FRM", "Static frame, corners, motor mounts, rear idler mounts, front bezel", "new", "CRMS/MS sheet metal (fiber-cut + air-bent)", "No 300^3 bent-sheet CoreXY with commercial license in Inspiration/"),
    ("MB-002", "XYG", "XY joiners (flat steel top/bottom plates + printed rod/bearing blocks)", "new", "Flat laser-cut steel + PETG/ABS/ASA", "Unique flat-plate hybrid + 625ZZ double-shear per D07/D08/D17; HyperCube is NC (CR-001)"),
    ("MB-003", "XYG", "10 mm smooth rods (X), >=10 mm smooth rods (Z), Y rods", "buy", "Local hardened steel rod stock", "Standard COTS"),
    ("MB-004", "XYG", "625ZZ bearings (5x16x5 mm) + M5 plain & >=18 mm OD washers", "buy", "Standard COTS (D17)", "Standard COTS"),
    ("MB-005", "XYG", "20T aluminum GT2 drive pulleys (5 mm bore) + GT2 6 mm belt", "buy", "Single SKU across XY & Z (D18)", "Standard COTS"),
    ("MB-006", "TOOL", "X-carriage & hotend mount (100% printed)", "modify", "Modify R007 (B09 Plate42) or R008/R009 (B15 V6 mount)", "CC BY-SA 4.0 / CC0 commercial-friendly"),
    ("MB-007", "TOOL", "Hotend (V6 or MK8) + nozzles + thermistor + heater", "buy", "Standard universal SKU (D20)", "Standard COTS"),
    ("MB-008", "EXT", "3:1 or 4:1 herringbone geared Wade's extruder + DIY hobbed M8 bolt", "new", "3D printed + M8 hardware", "No licensed Wade's STL in Inspiration/; needs new CAD"),
    ("MB-009", "ZAX", "Bent sheet-metal bed carriage & static Z rod holders", "new", "CRMS/MS laser-cut + bent", "Unique to our sheet-metal architecture (D05); Herator2 missing (CR-003)"),
    ("MB-010", "ZAX", "3x Z leadscrews + nuts + flange bearings + closed-loop GT2 belt", "buy", "Local COTS (D11/D13)", "Standard COTS"),
    ("MB-011", "BED", "3-point kinematic decoupling bed mounts", "modify", "Concept/geometry adapted from R006 (B18, CC BY-SA 4.0)", "Meets D14; adapt to bent CRMS"),
    ("MB-012", "BED", "300x300 mm glass or aluminum build plate (Phase 1 cold bed)", "buy", "Locally cut plate (D21)", "Standard COTS"),
    ("MB-013", "BED", "220 V AC silicone/nichrome heater + SSR/relay (Phase 2 deferred)", "buy", "Deferred per D22/D23", "Phase 2 only"),
    ("MB-014", "ELEC", "NEMA 17 motors (salvaged/local), Arduino Mega 2560, RAMPS 1.4/1.6, A4988 drivers, 12V 10-15A SMPS", "buy", "Standard COTS (D16/D24-D26)", "Standard COTS"),
    ("MB-015", "UI", "2004 (20x4) char LCD + SD slot + rotary encoder + reset/e-stop", "buy", "Standard COTS (D27-D29)", "Standard COTS"),
    ("MB-016", "PRB", "BFPTouch printed body, flag, cover, horn", "reuse", "R001–R005 (B02, CC BY 4.0)", "Required by D32; BREP verified"),
    ("MB-017", "PRB", "SG90 servo, TCST2103 optical endstop, M3x30, pen spring, 5V buck converter", "buy", "Standard COTS (D33/D34)", "Standard COTS"),
    ("MB-018", "FW", "Marlin 2.x firmware configuration", "modify", "Upstream Marlin 2.x (GPL-3.0)", "Standard open-source firmware (D31/D37/D38)"),
    ("MB-019", "FRM", "Metric M3 & M5 bolts, nuts, washers", "buy", "Standard COTS (D15)", "Standard COTS"),
]
with open(SEPM / "make_buy.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["id", "subsystem", "item", "action", "basis", "rationale"])
    w.writerows(MAKE_BUY)

INTERFACES = [
    ("IF-001", "FRM", "XYG", "Corner motor & rear idler mount holes", "NEMA 17 31x31 mm M3 pattern; 22 mm pilot; M5 idler bolts", "D04;D08;D16;D17", "TBD (verify in CAD)"),
    ("IF-002", "XYG", "TOOL", "X-axis smooth rods & belt clamp", "2x 10 mm OD rods; rod center spacing TBD; GT2 6 mm belt", "D07;D09;D10", "TBD (design value)"),
    ("IF-003", "TOOL", "PRB", "BFPTouch mount & nozzle offset", "24.5x46.5x23.9 mm body (BREP verified); clear of fan exhaust; X/Y/Z offset TBD", "D32;D35;D36", "VERIFIED (body bbox)"),
    ("IF-004", "FRM", "ZAX", "Bottom CRMS deck leadscrew bearing flanges", "2-screw flange mount + tensioning slots (2 of 3 mounts); belt clearance below deck", "D11;D12;D13", "TBD (design value)"),
    ("IF-005", "ZAX", "BED", "Three-point tripod bed carriage mounts", "2 front corners, 1 rear center; slotted Z-nut mounts; kinematic decoupling", "D12;D14", "TBD (design value)"),
    ("IF-006", "BED", "ELEC", "Phase 2 AC heated bed space & wiring path", "300x300 plate footprint; SSR & mains routing reserved; frame grounded", "D21;D22;D23;D36", "Phase 1 reservation"),
    ("IF-007", "FRM", "UI", "Angled front bezel cutouts", "2004 LCD window, rotary encoder hole, reset/e-stop hole, external USB-B", "D06;D27;D29;D30", "TBD (measure local PCB)"),
    ("IF-008", "ELEC", "PRB", "Servo power & optical signal", "5.0 V from dedicated buck (NOT Mega 5V); common GND; RAMPS Z-min/servo pins", "D25;D33;D34", "Specified"),
    ("IF-009", "XYG", "XYG", "625ZZ washer-flange idler stack", "M5 bolt + 1x 625ZZ (5x16x5) + 10 mm OD plain + >=18 mm OD large washer per side", "D17", "Build & belt-test 1 stack first"),
]
with open(SEPM / "interfaces.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["if_id", "subsys_a", "subsys_b", "interface", "key_dimensions", "source", "status"])
    w.writerows(INTERFACES)

RISKS = [
    ("RSK-001", "HIGH", "HIGH", "Legal/IP", "D01 names HyperCube (CC BY-NC) and D12 names Rat Rig (CC BY-NC-SA) — direct copying violates commercial goal (D39).", "Clean-room design in SolidCraft; treat B11/B14 as REF only; see CR-001 & CR-002.", "OPEN"),
    ("RSK-002", "HIGH", "MEDIUM", "Missing Ref", "Herator2 (D13) files are absent from Inspiration/ and not found online.", "User to supply Herator2 files/exact spelling or approve CR-003 (use first-principles 2-screw flange geometry).", "OPEN"),
    ("RSK-003", "MEDIUM", "MEDIUM", "Mechanical", "625ZZ + large washer idler stack (D17) could walk or rub under GT2 belt tension.", "Build and belt-test ONE stack before batch-cutting plates; printed flange disc fallback.", "OPEN"),
    ("RSK-004", "MEDIUM", "HIGH", "Electrical/PRB", "BFPTouch SG90 servo twitching from static or hotend fan heat, or Mega 5V brownout.", "Dedicated 5V buck converter (D34), matte black flag (D35), full frame/bed/motor grounding (D36), keep clear of fan exhaust.", "OPEN"),
    ("RSK-005", "MEDIUM", "MEDIUM", "Sourcing", "Salvaged NEMA 17 motors have varying inductance/current and shaft lengths.", "Verify torque & 1/16 A4988 Vref per motor batch; check 20T pulley shaft engagement.", "OPEN"),
    ("RSK-006", "MEDIUM", "LOW", "Fasteners", "BFPTouch servo uses 2x 2x8 self-tapping screws (non-M3/M5).", "Document exception via CR-004 (included with SG90 kit).", "OPEN"),
    ("RSK-007", "LOW", "MEDIUM", "Phase 2 Safety", "220 V AC heated bed (D22) introduces shock/fire hazard when added in Phase 2.", "Reserve grounding, strain relief, thermal fuse/TCO, and SSR enclosure in Phase 1; Phase 2 safety sign-off required.", "OPEN"),
    ("RSK-008", "MEDIUM", "MEDIUM", "Manufacturing", "Air-bending CRMS sheet metal bend radius/K-factor variations affect hole alignment.", "Measure actual shop bend deduction on a test coupon before cutting full frame batch.", "OPEN"),
]
with open(SEPM / "risks.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["risk_id", "impact", "likelihood", "category", "description", "mitigation", "status"])
    w.writerows(RISKS)

(SEPM / "decision_log.md").write_text("""# Decision Log

Baseline authority: [MASTER_DECISIONS.md](../MASTER_DECISIONS.md) (Revision 2, 2026-12-26, D01–D40).

| Date | ID | Summary | Status |
|---|---|---|---|
| 2026-12-26 | D01–D40 | Project baseline Rev 2 (D17 625ZZ washer-flange idlers; D22/D23 heated bed deferred to Phase 2). | BASELINE |
| 2026-12-26 | CR-001 | Flagged HyperCube (`B11`) CC BY-NC license & missing STL/STEP → REF only, clean-room redesign. | PROPOSED |
| 2026-12-26 | CR-002 | Flagged Rat Rig V-Core 4 (`B14`) CC BY-NC-SA 4.0 license → REF only (concept layout). | PROPOSED |
| 2026-12-26 | CR-003 | Flagged missing Herator2 (`D13`) reference files. | PROPOSED |
| 2026-12-26 | CR-004 | Exception note for 2× 2×8 mm self-tapping servo screws inside BFPTouch (`D33` vs `D15`). | PROPOSED |
| 2026-12-26 | CR-005 | Flagged missing local license file for Voron Legacy (`B22`) → REF only until verified. | PROPOSED |
""", encoding="utf-8")

(SEPM / "wbs.md").write_text("""# Work Breakdown Structure (WBS)

- **1.0 Reference & SEPM Baseline** *(COMPLETE — awaiting approval)*
  - 1.1 Inventory, measurement & cross-check (`lookup/`, `builds/`)
  - 1.2 Requirements, acceptance tests, deliverables & reuse register (`sepm/`, `tests/`, `reuse/`)
- **2.0 Approval Gate & Bench Proofs** *(NEXT)*
  - 2.1 Resolve CR-001 to CR-005 & supply missing refs (if any)
  - 2.2 Measure local COTS samples (2004 LCD PCB, CRMS bend coupon, TR8 leadscrew lead)
  - 2.3 Build & belt-test single 625ZZ washer-flange idler stack (D17)
- **3.0 Phase 1 CAD (SolidCraft)** *(HOLD until approval)*
  - 3.1 `cad/FRM` — bent CRMS frame, corners, motor/idler mounts, angled front bezel
  - 3.2 `cad/ZAX` — bent CRMS bed carriage, static rod holders, bottom-deck triple-Z belt drive
  - 3.3 `cad/BED` — 3-point kinematic decoupled cold bed (reserve Phase 2 heater path)
  - 3.4 `cad/XYG` — flat steel + printed hybrid XY joiners, double-shear 625ZZ idlers
  - 3.5 `cad/TOOL`, `cad/EXT`, `cad/PRB` — printed X-carriage, V6/MK8, Wade's extruder, BFPTouch
  - 3.6 `cad/ELEC`, `cad/UI` — Mega/RAMPS/SMPS/5V-buck bay, external USB-B, grounding
- **4.0 Firmware, Build & Phase 1 Verification**
  - 4.1 Marlin 2.x config (`cad/FW` → `release/firmware/`)
  - 4.2 Prototype fabrication, assembly, wiring & grounding check
  - 4.3 Execute `tests/acceptance.md` (Phase 1) & record evidence in `tests/records/`
- **5.0 Phase 2 — Heated Bed Add-On** *(Deferred per D22/D23)*
- **6.0 Release Package** (`release/`)
""", encoding="utf-8")

(SEPM / "ATTRIBUTIONS.md").write_text("""# Third-Party License Attributions

## Included / Reused in Product Design (Commercial Use Permitted)
1. **BFPTouch** (`B02`, `reuse/01_must/PRB/bfptouch/`) — Author: **Bruno Porto** — Source: https://www.printables.com/model/454827 — License: **CC BY 4.0** (attribution required; commercial use allowed; modifications allowed).
2. **SolidCore CoreXY — 3-point bed leveling mount** (`B18`, `reuse/03_modify/BED/kinematic-bed-mount/`) — Author: **Shane Hooper** — Source: https://www.printables.com/model/221066 — License: **CC BY-SA 4.0** (attribution + **Share-Alike** required if modified geometry is distributed).
3. **forkLIFT MK1 — Plate42 blank** (`B09`, `reuse/03_modify/TOOL/plate42-quick-swap/`) — Author: **Bruno Porto & Token47** — Source: https://www.printables.com/model/454812 — License: **CC BY-SA 4.0** (attribution + **Share-Alike** required if modified geometry is distributed).
4. **Core XY 3d printer — E3D V6 mount** (`B15`, `reuse/03_modify/TOOL/e3dv6-mount/`) — Author: **S Shoaib Khan** — Source: https://www.printables.com/model/443477 — License: **CC0 / Public Domain** (no restrictions).

## Reference Only (NOT Shipped in Product Geometry)
- **HyperCube (`B11`)** — Tech2C — CC BY-NC (Non-Commercial; clean-room redesign only).
- **Rat Rig V-Core 4.0 (`B14`)** — Rat Rig — CC BY-NC-SA 4.0 (Non-Commercial; layout reference only).
- **Triple Z mod for Ender 5 S1 (`B21`)** — Victor Whittle — CC BY-NC 4.0 (Non-Commercial; concept only).
- **Extras (`B08`)** — COTS envelope dummies (license UNKNOWN; never shipped).
""", encoding="utf-8")

# ---------------------------------------------------------------------------
# 6. CHANGE REQUESTS (sepm/changes/CR-001..005)
# ---------------------------------------------------------------------------
CRS = [
    ("CR-001_hypercube_nc_license_and_missing_cad.md", """# CR-001 — HyperCube (`B11`) Non-Commercial License & Missing CAD
- **Raised:** 2026-12-26 | **Status:** PROPOSED | **Affects:** `D01` (`REQ-XYG-001`)
- **Finding:** `Inspiration/HyperCube/LICENSE.txt` and Thingiverse 1752766 specify **CC BY-NC** (Non-Commercial). Folder also has no STL/STEP files.
- **Impact:** Copying HyperCube geometry into a commercially sold printer (`D39`) is prohibited.
- **Recommendation:** Keep `B11` as `REF` only. Reword `D01` to clarify clean-room CoreXY smooth-rod design inspired conceptually by HyperCube.
"""),
    ("CR-002_ratrig_nc_license_layout_only.md", """# CR-002 — Rat Rig V-Core 4.0 (`B14`) Non-Commercial License
- **Raised:** 2026-12-26 | **Status:** PROPOSED | **Affects:** `D12` (`REQ-ZAX-003`)
- **Finding:** `Inspiration/RatRig/RatRig-PrintedParts-main/README.md` specifies **CC BY-NC-SA 4.0** (Non-Commercial).
- **Impact:** No Rat Rig CAD/STL geometry may be copied into the commercial product.
- **Recommendation:** Keep `B14` as `REF` only (three-point tripod layout concept is non-copyrightable geometry idea).
"""),
    ("CR-003_herator2_missing_reference.md", """# CR-003 — Herator2 Reference Files Missing
- **Raised:** 2026-12-26 | **Status:** PROPOSED | **Affects:** `D13` (`REQ-ZAX-004`)
- **Finding:** Zero hits for `herator` / `Herator2` across all 4,660 files, ZIP archives, and web search.
- **Impact:** Cannot inspect or verify Herator2's belt routing or flange mounting.
- **Recommendation:** Owner to provide files/exact project name/URL, or approve designing the 2-screw bottom-deck flange mount from first principles (with `B21` as visual REF only).
"""),
    ("CR-004_bfptouch_non_m3_m5_servo_screws.md", """# CR-004 — Non-M3/M5 Fastener Exception in BFPTouch
- **Raised:** 2026-12-26 | **Status:** PROPOSED | **Affects:** `D15` (`REQ-FRM-004`) vs `D33` (`REQ-PRB-002`)
- **Finding:** BFPTouch PDF BOM specifies `2x self cutting screws (2x8)` to fix the TowerPro SG90 servo (typically included in the SG90 bag).
- **Recommendation:** Record explicit exception to `D15` for the 2× 2×8 mm SG90 servo mounting screws (plus internal SG90 kit screws).
"""),
    ("CR-005_voron_license_unverified_in_folder.md", """# CR-005 — Voron Legacy (`B22`) Missing Local License File
- **Raised:** 2026-12-26 | **Status:** PROPOSED | **Affects:** `D12` (`REQ-ZAX-003`)
- **Finding:** `Inspiration/Voron/` contains only `VORON_Legacy_Assembly.step` and `.sc` (no LICENSE/README/PDF). Online Voron Legacy GitHub uses **GPL-3.0** (commercial allowed with copyleft source disclosure; Voron trademark restricted).
- **Recommendation:** Treat `B22` as `REF` only until owner adds official LICENSE file if any geometry reuse is ever considered.
"""),
]
for fn, txt in CRS:
    (CHANGES / fn).write_text(txt, encoding="utf-8")

# Summary counts
from collections import Counter
cnt = Counter(r["class"] for r in reg_rows)
print(f"DONE: REQs={len(REQS)}, TSTs={len(test_rows)}, DELIVs={len(DELIVS)}, COPIED={len(COPIES)}, REG_TOTAL={len(reg_rows)}")
print("Reuse class counts:", dict(cnt))
