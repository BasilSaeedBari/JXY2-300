"""Final pre-CAD cleanup (2026-12-26). No CAD created/modified.

1. Updates requirements.csv (Rev 5: D07 1.6 mm CRMS joiner plates, D15 own joints only /
   bought hardware exempt, D16 step-angle check for ALL motors, D20 owner toolhead picks,
   D30 'outside the electronics bay', REQ-XYG-004b moved to subsystem ZAX keeping ID,
   REQ-FRM-006 marked SUPERSEDED by REQ-PRD-007).
2. Updates tests/acceptance.md (restores TST-056 full wording, syncs subsystem/limits for
   moved/updated REQs, marks TST-052 superseded by TST-059, adds TST-065 if new REQ).
3. Updates sepm/traceability.csv & sepm/make_buy.csv & sepm/decision_log.md.
4. Updates sepm/interfaces.csv (adds missing IF-010..IF-018 as TBD with closing CAD phase).
5. Fixes stale notes in reuse/reuse_register.csv (R004, R007, R010, R011, R016, R017, R018, R035),
   registers Voron license file (R038), and rebuilds ALL linked_reqs & linked_tsts by exact
   lookup against requirements.csv and tests/acceptance.md (no index offsetting!).
"""
from __future__ import annotations

import csv
import hashlib
import re
from pathlib import Path

ROOT = Path(r"d:\NextCloud\Documents\Jiddat3D\3DPrinting\JXY2-300")
SEPM = ROOT / "sepm"
REUSE = ROOT / "reuse"
TESTS = ROOT / "tests"
TODAY = "2026-12-26"


def sha16(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()[:16]


# ---------------------------------------------------------------------------
# 1. Update sepm/requirements.csv (preserve order & IDs; add REQ-TOOL-003 for D20 picks)
# ---------------------------------------------------------------------------
req_rows = list(csv.DictReader(open(SEPM / "requirements.csv", encoding="utf-8")))
for r in req_rows:
    rid = r["req_id"]
    if rid == "REQ-XYG-002b":
        r["statement"] = "Each XY joiner printed block shall be sandwiched top and bottom between flat, unbent laser-cut steel plates (1.6 mm CRMS to start; confirm by joiner prototype)."
    elif rid == "REQ-XYG-004b":
        r["subsystem"] = "ZAX"  # moved to ZAX, ID kept
    elif rid == "REQ-FRM-004":
        r["statement"] = "Our own structural and mechanical joints shall use metric M3 or M5 fasteners (hardware belonging to bought parts is exempt). Approved exceptions: BFPTouch 2x 2x8 mm SG90 screws (CR-004); M8 hobbed bolt only if Wade's fallback is used (D19)."
    elif rid == "REQ-ELEC-001":
        r["statement"] = "Motion axes shall use locally sourced or salvaged NEMA 17 stepper motors; verify step angle (1.8° vs 0.9°) on ALL motors (X, Y, Z, and E) per unit."
    elif rid == "REQ-TOOL-002":
        r["statement"] = "Hotend shall be a V6 hotend for 1.75 mm filament with standardized nozzles, heatbreaks, thermistors, and heater cartridges. Owner picks (availability TBD): 12 V 40 W V6 heater, 100k NTC thermistor, 4010 hotend fan (12 V), and 5015 part-cooling blower (12 V)."
    elif rid == "REQ-ELEC-005":
        r["statement"] = "The Arduino Mega USB-B port shall be accessible outside the electronics bay."
    elif rid == "REQ-FRM-006":
        r["priority"] = "SUPERSEDED"
        r["statement"] = "SUPERSEDED by REQ-PRD-007 (unit build budget ceiling PKR 50,000 per D40)."
    elif rid == "REQ-PRD-004":
        r["statement"] = "Electrical safety prior to power-on: strain relief, fused mains inlet, covered/protected 12 V terminals, and mains PE continuity (< 1.0 ohm on frame, metallic bed support, and motors; PE separate from 12 V GND; glass excluded)."

with open(SEPM / "requirements.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["req_id", "source_decision", "subsystem", "priority", "phase", "statement"])
    w.writeheader()
    w.writerows(req_rows)

req_by_id = {r["req_id"]: r for r in req_rows}
all_req_ids = set(req_by_id.keys())

# ---------------------------------------------------------------------------
# 2. Update tests/acceptance.md (preserve TST-001..TST-064 1:1 with requirements.csv)
# ---------------------------------------------------------------------------
acc_lines = (TESTS / "acceptance.md").read_text(encoding="utf-8").splitlines()
new_acc = []
for ln in acc_lines:
    if ln.startswith("| TST-"):
        parts = [c.strip() for c in ln.strip("|").split("|")]
        tid, rid, dec, sub, phase, method, limit, status = parts
        if rid in req_by_id:
            sub = req_by_id[rid]["subsystem"]  # keeps REQ-XYG-004b -> ZAX synced
        if tid == "TST-056" or rid == "REQ-PRD-004":
            limit = "Strain relief present; fused mains inlet; covered 12 V terminals; PE continuity < 1.0 ohm (frame/metallic bed support/motors; PE != 12 V GND; glass excluded)"
        elif tid == "TST-052" or rid == "REQ-FRM-006":
            limit = "SUPERSEDED by TST-059 (REQ-PRD-007)"
            status = "SUPERSEDED"
        elif rid == "REQ-XYG-002b":
            limit = "Flat unbent 1.6 mm CRMS top/bottom plates to start; confirmed by joiner prototype"
        elif rid == "REQ-FRM-004":
            limit = "Our own joints M3/M5 only (bought-part hardware exempt; CR-004 & D19 M8 exceptions)"
        elif rid == "REQ-ELEC-001":
            limit = "NEMA 17 motors; step angle (1.8° vs 0.9°) verified & recorded for X, Y, Z, and E per unit"
        elif rid == "REQ-TOOL-002":
            limit = "V6 1.75 mm; owner picks avail TBD (CAD TOOL phase): 12 V 40 W heater, 100k NTC, 4010 fan, 5015 blower"
        elif rid == "REQ-ELEC-005":
            limit = "Mega USB-B accessible outside the electronics bay"
        new_acc.append(f"| {tid} | {rid} | {dec} | {sub} | {phase} | {method} | {limit} | {status} |")
    elif ln.startswith("# Acceptance Test Plan"):
        new_acc.append("# Acceptance Test Plan (Test-First — Rev 5)")
    else:
        new_acc.append(ln)

(TESTS / "acceptance.md").write_text("\n".join(new_acc) + "\n", encoding="utf-8")

# Build EXACT lookup map req_id -> tst_id from acceptance.md
req_to_tst = {}
for ln in new_acc:
    if ln.startswith("| TST-"):
        parts = [c.strip() for c in ln.strip("|").split("|")]
        req_to_tst[parts[1]] = parts[0]

# ---------------------------------------------------------------------------
# 3. Update sepm/traceability.csv (keep REQ-XYG-004b -> ZAX and REQ-FRM-006 note)
# ---------------------------------------------------------------------------
tr_rows = list(csv.DictReader(open(SEPM / "traceability.csv", encoding="utf-8")))
for r in tr_rows:
    rid = r["req_id"]
    if rid in req_by_id:
        r["subsystem"] = req_by_id[rid]["subsystem"]
    if rid == "REQ-XYG-004b":
        r["reuse_or_new"] = "NEW (2x 10 mm Z guide rods + LM10LUU separate from screws; skeleton check)"
        r["deliverables"] = "DEL-001;DEL-002;DEL-004;DEL-008"
    elif rid == "REQ-FRM-006":
        r["reuse_or_new"] = "SUPERSEDED by REQ-PRD-007"
    r["test_id"] = req_to_tst[rid]

with open(SEPM / "traceability.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(tr_rows[0].keys()))
    w.writeheader()
    w.writerows(tr_rows)

# ---------------------------------------------------------------------------
# 4. Update sepm/make_buy.csv (owner toolhead picks + 1.6 mm CRMS joiner plates + M3/M5 scope)
# ---------------------------------------------------------------------------
mb_rows = list(csv.DictReader(open(SEPM / "make_buy.csv", encoding="utf-8")))
for r in mb_rows:
    if r["id"] == "MB-002":
        r["basis"] = "Flat laser-cut 1.6 mm CRMS (to start; confirm by joiner prototype) + PETG/ABS/ASA blocks"
    elif r["id"] == "MB-007":
        r["item"] = "V6 hotend (1.75 mm) + 12 V 40 W heater + 100k NTC thermistor + 4010 hotend fan + 5015 blower + nozzles/heatbreaks (owner picks, availability TBD)"
    elif r["id"] == "MB-019":
        r["item"] = "Metric M3 & M5 bolts, nuts, washers (for our own joints; bought-part hardware exempt)"
with open(SEPM / "make_buy.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(mb_rows[0].keys()))
    w.writeheader()
    w.writerows(mb_rows)

# ---------------------------------------------------------------------------
# 5. Update sepm/interfaces.csv (add missing IF-010..IF-018 as TBD with closing CAD phase)
# ---------------------------------------------------------------------------
if_rows = list(csv.DictReader(open(SEPM / "interfaces.csv", encoding="utf-8")))
for r in if_rows:
    if r["if_id"] == "IF-001":
        r["key_dimensions"] = "NEMA 17 31x31 mm M3 pattern; 22 mm pilot; M5 idler bolts; 1.6 mm CRMS frame/joiner plates"
    elif r["if_id"] == "IF-005":
        r["key_dimensions"] = "3-point tripod bed carriage + 2x 10 mm Z guide rods w/ LM10LUU (separate from screws); kinematic decoupling; TBD"
    elif r["if_id"] == "IF-007":
        r["key_dimensions"] = "LCD 2004 PCB 150.0x55.0 mm, holes 144.5x49.5 mm pitch; window 98.0x40.5 mm at (+13.3,+1.8); buzzer Ø13.0 at (136.2,44.5); encoder Ø7.5 at (137.3,26.25); reset Ø7.0 at (136.7,8.2) mm from PCB LL"

existing_ifs = {r["if_id"] for r in if_rows}
new_ifs = [
    ("IF-010", "FRM", "EXT", "Frame-mounted Bowden extruder bracket", "MK8-type kit preferred (avail TBD) or Wade's fallback; bolt pattern TBD", "D19", "TBD (CAD EXT phase)"),
    ("IF-011", "EXT", "TOOL", "Bowden PTFE tube path & fittings", "1.75 mm filament; 4 mm OD / 2 mm ID PTFE min bend radius TBD", "D19;D20", "TBD (CAD EXT/TOOL phase)"),
    ("IF-012", "FRM", "ELEC", "Enclosed electronics bay cutouts & mounts", "Mega/RAMPS, 12 V SMPS, 5 V buck, external USB-B outside electronics bay, fused mains inlet, strain relief, PE stud, cable pass-throughs TBD", "D04;D24;D25;D30;D34;D36", "TBD (CAD FRM/ELEC phase)"),
    ("IF-013", "ELEC", "XYG", "X & Y homing micro limit switch mounts", "10 mm rod-clamp mounts (B23 MOD); switch body 12.90x6.60x5.90 mm (B24 BREP); trigger contact face TBD; NO Z switch", "D31", "TBD (CAD XYG/ELEC phase)"),
    ("IF-014", "FRM", "FRM", "Optional outer acrylic panel mounting holes", "Hole pattern/spacing & fastener size (M3/M5) TBD; open frame must work without panels", "D04", "TBD (CAD FRM phase)"),
    ("IF-015", "ELEC", "TOOL", "Toolhead wiring harness & fan/heater mounts", "12 V 40 W V6 heater, 100k NTC thermistor, 4010 hotend fan, 5015 blower, BFPTouch; duct & strain relief TBD", "D20;D32;D36", "TBD (CAD TOOL/ELEC phase)"),
    ("IF-016", "ZAX", "ZAX", "Z closed-loop GT2 belt geometry", "Pulley center distances, belt pitch length, wrap angles, teeth-in-mesh, Z motor tensioning slot travel TBD", "D11;D12;D18", "TBD (CAD ZAX skeleton)"),
    ("IF-017", "XYG", "FRM", "Y-axis 10 mm rod end-clamp mounts on frame", "Rod center spacing, clamp hole pattern on 1.6 mm CRMS frame TBD", "D04;D10", "TBD (CAD FRM/XYG skeleton)"),
    ("IF-018", "ZAX", "FRM", "Z-axis 10 mm static rod holder mounts", "2x 10 mm Z guide rod positions & bent CRMS top/bottom holders TBD (confirm by skeleton constraint check)", "D05;D10", "TBD (CAD FRM/ZAX skeleton)"),
]
for tup in new_ifs:
    if tup[0] not in existing_ifs:
        if_rows.append(dict(zip(["if_id","subsys_a","subsys_b","interface","key_dimensions","source","status"], tup)))

with open(SEPM / "interfaces.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["if_id","subsys_a","subsys_b","interface","key_dimensions","source","status"])
    w.writeheader()
    w.writerows(if_rows)

# ---------------------------------------------------------------------------
# 6. Fix reuse_register.csv stale notes, register Voron license file,
#    and REBUILD ALL linked_reqs & linked_tsts by EXACT lookup (no offsetting!)
# ---------------------------------------------------------------------------
reg_rows = list(csv.DictReader(open(REUSE / "reuse_register.csv", encoding="utf-8")))

# Exact semantic requirement mappings per reg_id (verified against Rev 5 requirements.csv)
REQ_MAP = {
    "R001": ["REQ-PRB-001", "REQ-PRB-002", "REQ-PRB-003"],
    "R002": ["REQ-PRB-001", "REQ-PRB-004"],
    "R003": ["REQ-PRB-001"],
    "R004": ["REQ-PRB-001", "REQ-PRB-002"],
    "R005": ["REQ-PRB-001", "REQ-PRB-005a", "REQ-PRB-005b"],
    "R006": ["REQ-BED-001", "REQ-ZAX-003a"],
    "R007": ["REQ-TOOL-001", "REQ-TOOL-002"],
    "R008": ["REQ-TOOL-001", "REQ-TOOL-002"],
    "R009": ["REQ-TOOL-001", "REQ-TOOL-002"],
    "R010": ["REQ-XYG-001"],
    "R011": ["REQ-ZAX-002"],
    "R012": ["REQ-ELEC-001"],
    "R013": ["REQ-XYG-005a", "REQ-XYG-005b"],
    "R014": ["REQ-ELEC-003"],
    "R015": ["REQ-UI-001", "REQ-UI-002"],
    "R016": ["REQ-ZAX-002"],
    "R017": ["REQ-ZAX-003b", "REQ-ZAX-004"],
    "R018": ["REQ-ZAX-003a"],
    "R019": ["REQ-BED-001"],
    "R020": ["REQ-ZAX-003a"],
    "R021": ["REQ-FRM-002a", "REQ-FRM-002b", "REQ-FRM-002c", "REQ-FRM-003a"],
    "R022": ["REQ-FRM-003a"],
    "R023": ["REQ-FRM-003a", "REQ-XYG-004a"],
    "R024": ["REQ-FRM-003a"],
    "R025": ["REQ-FRM-003a", "REQ-ZAX-002", "REQ-FRM-004"],
    "R026": ["REQ-XYG-001", "REQ-FRM-002a"],
    "R027": ["REQ-FRM-003a"],
    "R028": ["REQ-FRM-003a"],
    "R029": ["REQ-XYG-004a"],
    "R030": ["REQ-FRM-003a"],
    "R031": ["REQ-FRM-003a", "REQ-FRM-004"],
    "R032": ["REQ-ZAX-003a"],
    "R033": ["REQ-ELEC-006"],
    "R034": ["REQ-ELEC-006"],
    "R035": ["REQ-ELEC-006"],
    "R036": ["REQ-UI-001", "REQ-UI-002", "REQ-UI-003", "REQ-UI-004a", "REQ-UI-004b"],
    "R037": ["REQ-XYG-001"],
    "R038": ["REQ-ZAX-003a"],
}

# Register Voron license file as R038 if absent
voron_lic = REUSE / "04_reference/ZAX/voron-legacy/LICENSE_GPL-3.0_REFERENCE.md"
if not any(r["reg_id"] == "R038" for r in reg_rows) and voron_lic.exists():
    reg_rows.append({
        "reg_id": "R038",
        "class": "REF",
        "subsystem": "ZAX",
        "part_name": "voron-legacy-license",
        "build_id": "B22",
        "copied_path": voron_lic.relative_to(ROOT).as_posix(),
        "original_path": "https://github.com/VoronDesign/Voron-Legacy/blob/main/LICENSE",
        "sha256_16": sha16(voron_lic),
        "license": "GPL-3.0 (VoronDesign/Voron-Legacy)",
        "g1_license": "PASS (GPL-3.0 copyleft; CR-005 closed)",
        "g2_interfaces": "N/A (license record)",
        "g3_editable": "PASS (Markdown)",
        "g4_simplicity": "N/A",
        "required_changes": "Preserve copyright/license & source disclosure if reusing Voron Legacy geometry; no Voron trademark use.",
        "linked_reqs": "",
        "linked_tsts": "",
        "notes": "Official GPL-3.0 license reference record for B22 (CR-005 closed).",
    })

for r in reg_rows:
    rid = r["reg_id"]
    # Fix stale notes
    if rid == "R004":
        r["notes"] = "Disk filename: BFPTouch_Horn_4.5.stl (hash verified)."
    elif rid == "R007":
        r["required_changes"] = "Add V6 (1.75 mm Bowden) + BFPTouch holes (clear of fan exhaust) for 100% printed X-carriage (D09/D20/D32/D36)."
    elif rid == "R010":
        r["g2_interfaces"] = "REF only (8mm Y, 2020 extrusion, F623ZZ; new parts drawn from scratch)"
    elif rid == "R011":
        r["notes"] = "REF only — belt routing/tensioner concept; Herator2 GitHub repo found (CR-003), no local CAD."
    elif rid == "R016":
        r["notes"] = "Confirmed: T8, 2 mm pitch, 4-start, 8 mm lead (Z = 400 steps/mm @ 1.8°, 1/16, 1:1); envelope dummy only."
    elif rid == "R017":
        r["required_changes"] = "Envelope dummy for fixed-flange Z-nut mount clearance only (tensioning slots on Z motor mount per D12)."
    elif rid == "R018":
        r["required_changes"] = "Layout reference only (D12); CR-002 closed (2026-12-26)."
    elif rid == "R035":
        r["required_changes"] = "None (mating model for X and Y rod-clamp homing endstops ONLY; no Z microswitch — Z homes on BFPTouch)."
    elif rid == "R038" and voron_lic.exists():
        r["sha256_16"] = sha16(voron_lic)

    # Rebuild linked_reqs & linked_tsts by EXACT lookup (no arithmetic offsetting!)
    if rid in REQ_MAP:
        reqs = REQ_MAP[rid]
        for q in reqs:
            assert q in all_req_ids, f"Unknown REQ {q} for {rid}"
        tsts = [req_to_tst[q] for q in reqs]
        r["linked_reqs"] = ";".join(reqs)
        r["linked_tsts"] = ";".join(tsts)

with open(REUSE / "reuse_register.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(reg_rows[0].keys()))
    w.writeheader()
    w.writerows(reg_rows)

# ---------------------------------------------------------------------------
# 7. Append Rev 5 to sepm/decision_log.md
# ---------------------------------------------------------------------------
dl = (SEPM / "decision_log.md").read_text(encoding="utf-8")
add = f"| {TODAY} | OWN-R6  | **Rev 5 (final pre-CAD cleanup):** Owner picks (avail TBD): 12 V 40 W V6 heater, 100k NTC, 4010 fan, 5015 blower. M3/M5 = own joints only (bought-part hardware exempt). XY joiner plates = 1.6 mm CRMS to start (joiner prototype confirms). `D30` = outside the electronics bay. Step-angle check for ALL motors (X/Y/Z/E). `REQ-XYG-004b` -> `ZAX` (ID kept). `REQ-FRM-006` superseded by `REQ-PRD-007`. `TST-056` restored. `IF-010`–`IF-018` added. `R038` Voron license registered. | BASELINE |\n"
if "OWN-R6" not in dl:
    (SEPM / "decision_log.md").write_text(dl.rstrip() + "\n" + add, encoding="utf-8")

print(f"CLEANUP DONE: REQs={len(req_rows)}, IFs={len(if_rows)}, REG={len(reg_rows)}")
