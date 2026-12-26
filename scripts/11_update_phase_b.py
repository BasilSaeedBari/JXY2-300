"""Phase B update:
- Inventory & hash new Inspiration folders (B23-B26) into lookup/files.csv (append if not present)
- Copy CC-BY endstop STLs (B23) to reuse/03_modify/ELEC/microswitch-rod-endstop/
- Copy Micro Limit Switch STEP (B24, UNKNOWN license) to reuse/04_reference/ELEC/micro-limit-switch/
- Save Voron Legacy GPL-3.0 official reference note & close CR-005
- Update CR-001, CR-003, add CR-006 (endstops vs BFPTouch TCST2103)
- Tighten sepm/requirements.csv (atomic single-statement REQs + product-level REQs)
- Regenerate tests/acceptance.md (1+ test per REQ, all NOT RUN)
- Update reuse_register.csv, ATTRIBUTIONS.md, decision_log.md, traceability.csv
"""
from __future__ import annotations

import csv
import hashlib
import shutil
from pathlib import Path

ROOT = Path(r"d:\NextCloud\Documents\Jiddat3D\3DPrinting\JXY2-300")
INSP = ROOT / "Inspiration"
LOOKUP = ROOT / "lookup"
SEPM = ROOT / "sepm"
CHANGES = SEPM / "changes"
REUSE = ROOT / "reuse"
TESTS = ROOT / "tests"


def sha16(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()[:16]


# 1) Append 4 new folders (B23..B26) to lookup/files.csv if not already listed
existing_paths = set()
existing_rows = []
with open(LOOKUP / "files.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    fieldnames = reader.fieldnames
    for r in reader:
        existing_paths.add(r["path"])
        existing_rows.append(r)

new_folders = [
    ("B23", "Endstop for Microswitch", "subsystem"),
    ("B24", "Micro Limit Switch", "part"),
    ("B25", "RepRap LCD 2004", "subsystem"),
    ("B26", "cr-hypercube-evolution", "full_printer"),
]
next_idx = len(existing_rows) + 1
added = 0
for bid, fname, fclass in new_folders:
    fdir = INSP / fname
    if not fdir.exists():
        continue
    for p in sorted(fdir.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(ROOT).as_posix()
        if rel in existing_paths:
            continue
        ext = p.suffix.lower()
        readable = "no" if ext in {".sldprt", ".sldasm", ".f3d", ".scdoc"} else (
            "image" if ext in {".jpg", ".jpeg", ".png"} else "yes"
        )
        role = "cad_part" if ext in {".stl", ".step", ".stp", ".igs", ".obj", ".sldprt", ".f3d", ".scdoc", ".sc"} else (
            "cad_assembly" if ext == ".sldasm" else (
                "license" if "license" in rel.lower() else (
                    "doc_pdf" if ext == ".pdf" else (
                        "doc_text" if ext in {".txt", ".md"} else (
                            "2d_profile" if ext == ".dxf" else "other"
                        )
                    )
                )
            )
        )
        existing_rows.append({
            "id": f"F{next_idx:04d}", "build": bid, "folder": fname, "folder_class": fclass,
            "path": rel, "type": ext or "(none)", "size_bytes": p.stat().st_size,
            "hash": sha16(p), "role": role, "readable": readable,
        })
        existing_paths.add(rel)
        next_idx += 1
        added += 1

with open(LOOKUP / "files.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=fieldnames)
    w.writeheader()
    w.writerows(existing_rows)
print(f"files.csv: appended {added} new files (total {len(existing_rows)})")

# 2) Copy new reuse files with hash verification
def copy_with_part_md(bucket, subsys, slug, rel_src, new_name, reg_id, cls, bid, author, url, lic, g1, g2, g3, g4, changes, reqs, tsts, note):
    src = ROOT / rel_src
    dst_dir = REUSE / bucket / subsys / slug
    dst_dir.mkdir(parents=True, exist_ok=True)
    dst = dst_dir / new_name
    shutil.copy2(src, dst)
    hs, hd = sha16(src), sha16(dst)
    assert hs == hd, f"Hash mismatch {dst}"
    pmd = dst_dir / "part.md"
    entry = f"""## {new_name} (`{reg_id}`, `{cls}`)
- **Original path:** `{rel_src}`
- **SHA-256 (first 16 hex):** `{hd}` (verified match on copy)
- **Author:** {author}
- **URL:** {url}
- **License:** {lic}
- **Gates:** G1 License={g1} | G2 Interfaces={g2} | G3 Editable={g3} | G4 Simplicity={g4}
- **Required changes:** {changes}
- **Linked REQ:** `{reqs}` | **Linked TST:** `{tsts}`
- **Notes:** {note}

"""
    if not pmd.exists():
        pmd.write_text(f"# Reuse Part Sheet — {subsys} / {slug}\n\n" + entry, encoding="utf-8")
    else:
        with open(pmd, "a", encoding="utf-8") as f:
            f.write(entry)
    return {
        "reg_id": reg_id, "class": cls, "subsystem": subsys, "part_name": slug,
        "build_id": bid, "copied_path": dst.relative_to(ROOT).as_posix(),
        "original_path": rel_src, "sha256_16": hd, "license": lic,
        "g1_license": g1, "g2_interfaces": g2, "g3_editable": g3, "g4_simplicity": g4,
        "required_changes": changes, "linked_reqs": reqs, "linked_tsts": tsts, "notes": note,
    }

# Remove existing part.md for these two new dirs so re-runs stay idempotent
for d in [REUSE / "03_modify/ELEC/microswitch-rod-endstop", REUSE / "04_reference/ELEC/micro-limit-switch"]:
    pm = d / "part.md"
    if pm.exists():
        pm.unlink()

new_reg_entries = [
    copy_with_part_md(
        "03_modify", "ELEC", "microswitch-rod-endstop",
        "Inspiration/Endstop for Microswitch/files/EndStop_10mm.stl", "ELEC-003_endstop-10mm_B23.stl",
        "R033", "MOD", "B23", "Petruk", "https://www.thingiverse.com/thing:1377171", "CC BY",
        "PASS (CC BY commercial+mod OK)", "PASS (10mm rod clamp; verify switch size vs 12.9x6.6x5.9mm)", "WARN (STL only)", "PASS (1 printed part)",
        "Verify fit against local micro limit switch; adapt bolt to M3 if needed",
        "REQ-ELEC-006", "TST-ELEC-006", "Measured: 18.0x17.5x23.0 mm, 4053.82 mm3"
    ),
    copy_with_part_md(
        "03_modify", "ELEC", "microswitch-rod-endstop",
        "Inspiration/Endstop for Microswitch/files/EndStopNano_10mm.stl", "ELEC-004_endstop-nano-10mm_B23.stl",
        "R034", "MOD", "B23", "Petruk", "https://www.thingiverse.com/thing:1377171", "CC BY",
        "PASS (CC BY commercial+mod OK)", "PASS (10mm rod clamp; compact)", "WARN (STL only)", "PASS (1 printed part)",
        "Check fit against local subminiature switch (12.9x6.6x5.9mm)",
        "REQ-ELEC-006", "TST-ELEC-006", "Measured: 18.0x17.5x14.0 mm, 2130.67 mm3"
    ),
    copy_with_part_md(
        "04_reference", "ELEC", "micro-limit-switch",
        "Inspiration/Micro Limit Switch/Micro Limit Switch.STEP", "ELEC-005_micro-limit-switch_B24.step",
        "R035", "REF", "B24", "UNKNOWN", "UNKNOWN", "UNKNOWN",
        "FAIL (UNKNOWN license — REF only)", "PASS (BREP verified 12.90x6.60x5.90 mm body)", "PASS (STEP)", "REF",
        "Envelope dummy for endstop mount clearance only; do not ship file",
        "REQ-ELEC-006", "TST-ELEC-006", "SolidCraft BREP verified subminiature switch body 12.90x6.60x5.90 mm"
    ),
    {
        "reg_id": "R036", "class": "REF", "subsystem": "UI", "part_name": "reprap-lcd-2004",
        "build_id": "B25", "copied_path": "(not copied — SLDPRT unreadable)",
        "original_path": "Inspiration/RepRap LCD 2004/", "sha256_16": "N/A",
        "license": "UNKNOWN", "g1_license": "FAIL (UNKNOWN license — REF only)",
        "g2_interfaces": "UNKNOWN (SLDPRT/SLDASM unreadable; PCB/window/encoder/button MUST be measured physically)",
        "g3_editable": "FAIL (SolidWorks only)", "g4_simplicity": "REF",
        "required_changes": "Measure physical local 2004 LCD PCB outline, mounting holes, LCD window, encoder & reset button before cutting bezel DXF",
        "linked_reqs": "REQ-UI-001;REQ-UI-002", "linked_tsts": "TST-UI-001;TST-UI-002",
        "notes": "21 files (9 SLDPRT/SLDASM + 12 JPG)",
    },
    {
        "reg_id": "R037", "class": "REF", "subsystem": "XYG", "part_name": "cr-hypercube-evolution",
        "build_id": "B26", "copied_path": "(not copied — conflicted license & .scdoc)",
        "original_path": "Inspiration/cr-hypercube-evolution/", "sha256_16": "N/A",
        "license": "README claims CC-BY, but upstream HyperCube 1752766 is CC BY-NC (CONFLICT)",
        "g1_license": "FAIL (CONFLICTED/UNCLEAR — REF only)", "g2_interfaces": "FAIL (3030/2020 extrusion)",
        "g3_editable": "FAIL (SpaceClaim .scdoc unreadable)", "g4_simplicity": "REF",
        "required_changes": "Do not copy geometry; concept reference only",
        "linked_reqs": "REQ-XYG-001", "linked_tsts": "TST-XYG-001",
        "notes": "158 files newly added to Inspiration/",
    },
]

# Update reuse_register.csv (remove prior R033..R037 if re-running, update B22 Voron license note)
reg_rows = []
with open(REUSE / "reuse_register.csv", "r", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        if r["reg_id"] in {"R033", "R034", "R035", "R036", "R037"}:
            continue
        if r["reg_id"] == "R020":
            r["license"] = "GPL-3.0 (VoronDesign/Voron-Legacy)"
            r["g1_license"] = "PASS (GPL-3.0 copyleft; CR-005 closed)"
            r["required_changes"] = "May reuse with GPL-3.0 attribution & source disclosure; do not use Voron trademark"
        reg_rows.append(r)
reg_rows.extend(new_reg_entries)
with open(REUSE / "reuse_register.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(reg_rows[0].keys()))
    w.writeheader()
    w.writerows(reg_rows)

# 3) Save Voron Legacy GPL-3.0 reference note (URL + key duties) and close CR-005
voron_dir = REUSE / "04_reference/ZAX/voron-legacy"
voron_dir.mkdir(parents=True, exist_ok=True)
(voron_dir / "LICENSE_GPL-3.0_REFERENCE.md").write_text("""# Voron Legacy — GPL-3.0 License Record

- **Repository:** https://github.com/VoronDesign/Voron-Legacy
- **Official License File:** https://github.com/VoronDesign/Voron-Legacy/blob/main/LICENSE
- **Raw Text URL:** https://raw.githubusercontent.com/VoronDesign/Voron-Legacy/main/LICENSE
- **License:** GNU General Public License v3.0 (`GPL-3.0`)
- **Commercial Use:** ALLOWED
- **Modification:** ALLOWED
- **Obligations (Copyleft):**
  1. Preserve original copyright notices and license text.
  2. State significant changes made to reused files.
  3. Distribute modified designs/source CAD under GPL-3.0 (compatible with project license GPL-3.0).
  4. Do **NOT** use the `Voron` trademark or imply official endorsement.
- **Note:** Save the full verbatim `LICENSE` text file offline when downloading from GitHub into `release/licenses/GPL-3.0.txt`.
""", encoding="utf-8")

# 4) Update Change Requests (CR-001, CR-003, CR-005 CLOSED, add CR-006)
(CHANGES / "CR-001_hypercube_nc_license_and_missing_cad.md").write_text("""# CR-001 — HyperCube (`B11`) Non-Commercial License & Missing CAD
- **Raised:** 2026-12-26 | **Updated:** 2026-12-26 | **Status:** OPEN (awaiting owner sign-off) | **Affects:** `D01` (`REQ-XYG-001`)
- **Rule:** Modifying a **CC BY-NC** design does **NOT** remove the Non-Commercial restriction.
- **Policy:** Never copy HyperCube files or trace its geometry. Only general mechanical concepts (CoreXY layout, belt path) may be used, drawn 100% from scratch in SolidCraft.
- **Same rule applies to:** `cr-hypercube-evolution` (`B26`, conflicting README license claim vs upstream `1752766` CC BY-NC).
- **Action needed:** Owner to formally confirm clean-room CoreXY concept wording in `D01`.
""", encoding="utf-8")

(CHANGES / "CR-003_herator2_missing_reference.md").write_text("""# CR-003 — Herator2 (`D13`) No CAD Available; Design New
- **Raised:** 2026-12-26 | **Updated:** 2026-12-26 | **Status:** OPEN (plan recorded) | **Affects:** `D13` (`REQ-ZAX-004`)
- **Official source found:** https://github.com/Herator2/corexy-3d-printer (GitHub username `Herator2` — compact 120 mm³ enclosed CoreXY in Onshape, Klipper; single-motor closed-loop-belt triple-leadscrew Z-axis).
- **Gap:** No local CAD files available.
- **Plan:** Treat `D13` as a **concept** only. Design the single-motor triple-leadscrew closed-loop belt drive and 2-screw bottom-deck flange mount **new from scratch** in SolidCraft (`cad/ZAX/`).
""", encoding="utf-8")

(CHANGES / "CR-005_voron_license_unverified_in_folder.md").write_text("""# CR-005 — Voron Legacy (`B22`) License Verified & CLOSED
- **Raised:** 2026-12-26 | **Closed:** 2026-12-26 | **Status:** CLOSED | **Affects:** `D12` (`REQ-ZAX-003`)
- **Resolution:** Official repository `https://github.com/VoronDesign/Voron-Legacy` verified under **GPL-3.0** (`https://github.com/VoronDesign/Voron-Legacy/blob/main/LICENSE`). Record saved to `reuse/04_reference/ZAX/voron-legacy/LICENSE_GPL-3.0_REFERENCE.md`.
- **Duties:** Compatible with proposed project license **GPL-3.0**. Preserve copyright/license, note changes, disclose source CAD, and do **not** use the Voron trademark.
""", encoding="utf-8")

(CHANGES / "CR-006_microswitch_endstops_vs_bfptouch_tcst2103.md").write_text("""# CR-006 — Micro Limit Switch X/Y/Z Endstops vs BFPTouch Optical Sensor
- **Raised:** 2026-12-26 | **Status:** PROPOSED (no conflict if kept separate) | **Affects:** `D33` (`REQ-PRB-002`) + new `REQ-ELEC-006`
- **Finding:** RepRap optical endstop PCBs are **not** locally available for X/Y/Z limit homing. X/Y/Z limits will use **mechanical micro limit switches on rod-clamp mounts** (`B23`, CC BY).
- **Compatibility check:** Does **NOT** conflict with `D33` provided the **TCST2103 optical sensor** remains dedicated strictly to the **BFPTouch Z-probe** (separate function & pin).
- **Action needed:** Owner to confirm sourcing of bare TCST2103 sensor for BFPTouch alongside mechanical microswitches for X/Y/Z limits.
""", encoding="utf-8")

# 5) Tightened atomic Requirements (one testable statement per REQ + product-level REQs)
ATOMIC_REQS = [
    ("REQ-XYG-001", "D01", "XYG", "MUST", "Phase 1", "The motion system shall implement a CoreXY belt architecture drawn from scratch (concept only per CR-001) adapted to smooth rods."),
    ("REQ-FRM-001", "D02", "FRM", "MUST", "Phase 1", "Every BOM item shall be individually sourceable through local channels without importing a full printer kit."),
    ("REQ-FRM-002a","D03", "FRM", "MUST", "Phase 1", "The printer shall achieve unobstructed X travel of at least 300.0 mm."),
    ("REQ-FRM-002b","D03", "FRM", "MUST", "Phase 1", "The printer shall achieve unobstructed Y travel of at least 300.0 mm."),
    ("REQ-FRM-002c","D03", "FRM", "MUST", "Phase 1", "The printer shall achieve unobstructed Z travel of at least 300.0 mm."),
    ("REQ-FRM-003a","D04", "FRM", "MUST", "Phase 1", "Static frame, corners, motor mounts, and rear idler mounts shall be fiber-cut 1.6 mm CRMS (16 ga) per sepm/fab_constraints.md."),
    ("REQ-FRM-003b","D04", "FRM", "MUST", "Phase 1", "All 90° air bends shall use SHOP_R_IN = 2.0 mm, V = 12.0 mm, and minimum flange SHOP_MIN_FLANGE >= 10.0 mm."),
    ("REQ-FRM-003c","D04", "FRM", "MUST", "Phase 1", "All holes and slots on bent sheet parts shall maintain edge-to-bend distance >= SHOP_MIN_HOLE_TO_BEND (8.0 mm)."),
    ("REQ-ZAX-001a","D05", "ZAX", "MUST", "Phase 1", "The Z-axis bed carriage shall be fabricated from laser-cut and bent 1.6 mm CRMS per sepm/fab_constraints.md."),
    ("REQ-ZAX-001b","D05", "ZAX", "MUST", "Phase 1", "The static Z rod holders shall be fabricated from laser-cut and bent 1.6 mm CRMS per sepm/fab_constraints.md."),
    ("REQ-UI-001",  "D06", "UI",  "MUST", "Phase 1", "The angled sheet-metal front bezel shall include laser-cut cutouts for the 2004 LCD window, rotary encoder, and reset/e-stop button (verified against physical PCB before cutting)."),
    ("REQ-XYG-002a","D07", "XYG", "MUST", "Phase 1", "XY joiner rod and bearing blocks shall be 3D printed in PETG, ABS, or ASA."),
    ("REQ-XYG-002b","D07", "XYG", "MUST", "Phase 1", "Each XY joiner printed block shall be sandwiched top and bottom between flat, unbent laser-cut steel plates."),
    ("REQ-XYG-003", "D08", "XYG", "MUST", "Phase 1", "Every XY idler pulley shaft shall be supported in double shear through flat steel plates."),
    ("REQ-TOOL-001","D09", "TOOL","MUST", "Phase 1", "The toolhead and X-carriage shall be 100% 3D printed."),
    ("REQ-XYG-004a","D10", "XYG", "MUST", "Phase 1", "The X-axis shall use two 10.0 mm OD smooth rods."),
    ("REQ-XYG-004b","D10", "XYG", "MUST", "Phase 1", "The Z-axis shall use smooth rods of at least 10.0 mm OD."),
    ("REQ-ZAX-002", "D11", "ZAX", "MUST", "Phase 1", "The Z-axis shall use three leadscrews driven by a single NEMA 17 motor below the deck via one continuous closed-loop GT2 belt."),
    ("REQ-ZAX-003a","D12", "ZAX", "MUST", "Phase 1", "The bed shall use a three-point tripod layout (two front corners, one rear center)."),
    ("REQ-ZAX-003b","D12", "ZAX", "MUST", "Phase 1", "The bottom CRMS deck and at least two of the three Z-nut mounts shall include slotted holes for self-centering and belt tensioning."),
    ("REQ-ZAX-004", "D13", "ZAX", "MUST", "Phase 1", "Each leadscrew bearing flange shall bolt directly with two screws through the flat bottom CRMS deck (new design inspired conceptually by Herator2)."),
    ("REQ-BED-001", "D14", "BED", "MUST", "Phase 1", "The bed carriage shall provide three-point kinematic decoupling so thermal expansion cannot bind Z rods or leadscrews."),
    ("REQ-FRM-004", "D15", "FRM", "MUST", "Phase 1", "All structural and mechanical fasteners shall be metric M3 or M5 (exceptions require an approved CR, e.g. CR-004)."),
    ("REQ-ELEC-001","D16", "ELEC","MUST", "Phase 1", "Motion axes shall use locally sourced or salvaged NEMA 17 stepper motors."),
    ("REQ-XYG-005a","D17", "XYG", "MUST", "Phase 1", "Each smooth idler and Z-belt tensioner shall use exactly one non-flanged 625ZZ bearing (5x16x5 mm) on an M5 bolt."),
    ("REQ-XYG-005b","D17", "XYG", "MUST", "Phase 1", "Each side of the 625ZZ bearing shall have one ~10 mm OD plain M5 washer followed by one >=18 mm OD large M5 washer (or printed flange fallback)."),
    ("REQ-XYG-006", "D18", "XYG", "MUST", "Phase 1", "Both XY motors and all bottom Z-belt drive shafts shall share one 20T aluminum GT2 pulley SKU."),
    ("REQ-EXT-001", "D19", "EXT", "SHOULD","Phase 1","The extruder shall be a 3D-printed 3:1 or 4:1 herringbone geared Wade's/Greg's design using a DIY hobbed M8 bolt when drive gears are unavailable."),
    ("REQ-TOOL-002","D20", "TOOL","MUST", "Phase 1", "The hotend shall use one universal format (V6 or MK8) with standardized nozzles, heatbreaks, thermistors, and heater cartridges."),
    ("REQ-BED-002", "D21", "BED", "MUST", "Phase 1", "The build plate shall be a locally cut 300 x 300 mm glass or aluminum plate."),
    ("REQ-BED-003", "D22", "BED", "MUST", "Phase 2", "A 220 V AC silicone or nichrome heated bed switched by relay/SSR shall be added after Phase 1; Phase 1 CAD shall reserve space, mounting, and wiring path."),
    ("REQ-BED-004", "D23", "BED", "SHOULD","Phase 2","Heated bed heating wire loops shall be routed denser near the outer perimeter."),
    ("REQ-ELEC-002","D24", "ELEC","MUST", "Phase 1", "The DC bus shall operate on a 12 V 10A–15A SMPS power supply."),
    ("REQ-ELEC-003","D25", "ELEC","MUST", "Phase 1", "Control electronics shall use an Arduino Mega 2560 + RAMPS 1.4/1.6 shield with diode D1 installed."),
    ("REQ-ELEC-004","D26", "ELEC","MUST", "Phase 1", "Stepper drivers shall be plug-in A4988 modules configured for 1/16 microstepping."),
    ("REQ-UI-002",  "D27", "UI",  "MUST", "Phase 1", "The display shall be a standard 20x4 (2004) character LCD."),
    ("REQ-UI-003",  "D28", "UI",  "MUST", "Phase 1", "The printer shall support standalone printing from a full-size SD card slot."),
    ("REQ-UI-004a", "D29", "UI",  "MUST", "Phase 1", "The front UI shall include one click-wheel rotary encoder."),
    ("REQ-UI-004b", "D29", "UI",  "MUST", "Phase 1", "The front UI shall include one dedicated reset or emergency-stop button."),
    ("REQ-ELEC-005","D30", "ELEC","MUST", "Phase 1", "The Arduino Mega USB-B port shall be accessible from the outside of the enclosure."),
    ("REQ-ELEC-006","NEW", "ELEC","MUST", "Phase 1", "X, Y, and Z homing limit switches shall use mechanical micro limit switches on rod-clamp mounts (separate from BFPTouch TCST2103; CR-006)."),
    ("REQ-FW-001",  "D31", "FW",  "MUST", "Phase 1", "Firmware shall be lean Marlin 2.x configured for CoreXY, Mega/RAMPS, A4988, 2004 LCD, and mechanical endstops."),
    ("REQ-PRB-001", "D32", "PRB", "MUST", "Phase 1", "Auto bed leveling shall use BFPTouch (Bruno Porto, Printables 454827, CC BY 4.0) with attribution."),
    ("REQ-PRB-002", "D33", "PRB", "MUST", "Phase 1", "BFPTouch shall use a TowerPro SG90 servo, TCST2103 optical endstop, M3x30 bolt, and cut pen spring."),
    ("REQ-PRB-003", "D34", "PRB", "MUST", "Phase 1", "The SG90 servo shall be powered from a dedicated 5 V buck converter fed by the 12 V SMPS with common ground to RAMPS."),
    ("REQ-PRB-004", "D35", "PRB", "MUST", "Phase 1", "The BFPTouch optical flag shall be solid matte black filament or painted matte black."),
    ("REQ-PRB-005a","D36", "PRB", "MUST", "Phase 1", "BFPTouch shall be mounted clear of the hotend cooling fan exhaust path."),
    ("REQ-PRB-005b","D36", "PRB", "MUST", "Phase 1", "The sheet-metal frame, bed, and stepper motors shall be electrically grounded to earth/common GND."),
    ("REQ-FW-002",  "D37", "FW",  "MUST", "Phase 1", "Firmware shall enable bilinear ABL (3x3 or 5x5 grid) with BFPTouch, or manual mesh leveling (3x3 or 4x4, EEPROM) without probe."),
    ("REQ-FW-003",  "D38", "FW",  "MUST", "Phase 1", "Marlin bed leveling fade height shall be set to 10 mm."),
    ("REQ-FRM-005", "D39", "FRM", "MUST", "Phase 1", "Product target selling price is fixed at PKR 75,000 (business baseline; excluded from engineering BOM CSVs)."),
    ("REQ-FRM-006", "D40", "FRM", "MUST", "Phase 1", "Product target build budget ceiling is PKR 50,000 (PKR 25,000 margin target; excluded from engineering BOM CSVs)."),
    # Product-level requirements not covered by a single decision
    ("REQ-PRD-001", "PROD","FRM", "MUST", "Phase 1", "Usable print volume shall be >= 300 x 300 x 300 mm without colliding with clamps, bezel, or probe."),
    ("REQ-PRD-002", "PROD","XYG", "MUST", "Phase 1", "Dimensional print accuracy on a 100 mm calibration cube shall be within TBD (owner) mm."),
    ("REQ-PRD-003", "PROD","FRM", "MUST", "Phase 1", "Assembled frame diagonal squareness difference across X-Y, X-Z, and Y-Z faces shall be <= TBD (owner) mm."),
    ("REQ-PRD-004", "PROD","ELEC","MUST", "Phase 1", "Electrical safety: strain relief, fused mains inlet, protected 12 V terminals, and earth continuity shall pass check prior to power-on."),
    ("REQ-PRD-005", "PROD","FRM", "SHOULD","Phase 1","Target total mechanical+electrical assembly time shall be <= TBD (owner) hours."),
    ("REQ-PRD-006", "PROD","FRM", "SHOULD","Phase 1","Unique custom part count (sheet + printed SKUs) shall be <= TBD (owner)."),
    ("REQ-PRD-007", "PROD","FRM", "MUST", "Phase 1", "Total unit build cost (tracked in separate commercial sheet) shall be <= PKR 50,000 per D40."),
    ("REQ-FAB-001", "FAB", "FRM", "MUST", "Phase 1", "One 1.6 mm CRMS bend test coupon shall be bent and measured per sepm/fab_constraints.md to derive actual K-factor before cutting the full frame batch."),
]

with open(SEPM / "requirements.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["req_id", "source_decision", "subsystem", "priority", "phase", "statement"])
    w.writerows(ATOMIC_REQS)

# Regenerate tests/acceptance.md (1:1 with ATOMIC_REQS, all NOT RUN)
tlines = [
    "# Acceptance Test Plan (Test-First — Tightened)",
    "",
    "No test is marked `PASS` without recorded evidence in `tests/records/`. All physical and unexecuted checks remain `NOT RUN`.",
    "",
    "| Test ID | Req ID | Source | Subsys | Phase | Method | Numeric Pass Limit | Status |",
    "|---|---|---|---|---|---|---|---|",
]
for i, (rid, dec, sub, prio, phase, stmt) in enumerate(ATOMIC_REQS, start=1):
    tid = f"TST-{i:03d}"
    method = "Demonstration" if sub == "FW" else ("Test" if rid in {"REQ-FRM-002a","REQ-FRM-002b","REQ-FRM-002c","REQ-XYG-005a","REQ-PRB-003","REQ-PRB-005b","REQ-PRD-001","REQ-PRD-002","REQ-PRD-003","REQ-PRD-004","REQ-FAB-001"} else "Inspection")
    if rid == "REQ-FRM-003b":
        limit = "R_in = 2.0 +/- 0.3 mm; flange >= 10.0 mm (datum confirmed)"
    elif rid == "REQ-FRM-003c":
        limit = "Hole/slot edge to bend line >= 8.0 mm; ovality <= 0.2 mm"
    elif rid == "REQ-FAB-001":
        limit = "K_meas derived from bent coupon & recorded in fab_constraints.md"
    elif "TBD (owner)" in stmt:
        limit = "TBD (owner)"
    elif rid == "REQ-PRD-004":
        limit = "Earth continuity < 1.0 ohm; no exposed live terminals; fuse rated"
    elif rid == "REQ-PRD-007":
        limit = "Separate commercial sheet <= PKR 50,000"
    elif rid.startswith("REQ-FRM-002"):
        limit = ">= 300.0 mm unobstructed travel"
    elif rid == "REQ-XYG-004a":
        limit = "10.00 +/- 0.05 mm OD"
    elif rid == "REQ-XYG-004b":
        limit = ">= 10.00 mm OD"
    elif rid == "REQ-PRB-003":
        limit = "5.0 +/- 0.2 V under load; GND < 0.5 ohm"
    elif rid == "REQ-PRB-005b":
        limit = "Continuity < 1.0 ohm across frame, bed, motors"
    elif rid == "REQ-FW-003":
        limit = "Marlin Z_ENABLE_FADE_HEIGHT = 10.0 mm"
    else:
        limit = f"100% conformance to {rid}"
    tlines.append(f"| {tid} | {rid} | {dec} | {sub} | {phase} | {method} | {limit} | NOT RUN |")
(TESTS / "acceptance.md").write_text("\n".join(tlines) + "\n", encoding="utf-8")

# Update traceability.csv (zero orphans!)
sub_reuse = {
    "FRM": "NEW (1.6 mm CRMS bent sheet metal; fab_constraints.md)",
    "XYG": "NEW (flat steel + printed hybrid, 625ZZ double-shear; clean-room per CR-001)",
    "TOOL": "MOD (R007 Plate42 / R008-R009 E3DV6 mount)",
    "EXT": "NEW (3:1/4:1 herringbone Wade's extruder)",
    "ZAX": "NEW (bent CRMS carriage + Herator2-concept triple-Z belt drive, CR-003)",
    "BED": "MOD (R006 kinematic concept; Phase 2 heated bed deferred)",
    "ELEC": "BUY + MOD (COTS + R033/R034 endstop clamp, CR-006)",
    "UI": "BUY + NEW (2004 LCD TBD physical measure + bezel cutout)",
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
    for i, (rid, dec, sub, prio, phase, stmt) in enumerate(ATOMIC_REQS, start=1):
        w.writerow([dec, rid, sub, sub_reuse[sub], sub_deliv[sub], f"TST-{i:03d}", phase])

# 6) Update ATTRIBUTIONS.md & decision_log.md
(SEPM / "ATTRIBUTIONS.md").write_text("""# Third-Party License Attributions

**Proposed Project License:** **GPL-3.0** (open-source and commercial sales allowed; source CAD/files disclosed under GPL-3.0).

## Allowed Reuse Sources (GPL-3.0, CC BY, CC BY-SA 4.0, CC0)
1. **BFPTouch** (`B02`, `reuse/01_must/PRB/bfptouch/`) — **Bruno Porto** — https://www.printables.com/model/454827 — **CC BY 4.0** (attribution; commercial & mod OK).
2. **Endstop for Microswitch** (`B23`, `reuse/03_modify/ELEC/microswitch-rod-endstop/`) — **Petruk** — https://www.thingiverse.com/thing:1377171 — **CC BY** (attribution; commercial & mod OK).
3. **SolidCore CoreXY — 3-point bed mount** (`B18`, `reuse/03_modify/BED/kinematic-bed-mount/`) — **Shane Hooper** — https://www.printables.com/model/221066 — **CC BY-SA 4.0** (attribution + Share-Alike).
4. **forkLIFT MK1 — Plate42 blank** (`B09`, `reuse/03_modify/TOOL/plate42-quick-swap/`) — **Bruno Porto & Token47** — https://www.printables.com/model/454812 — **CC BY-SA 4.0** (attribution + Share-Alike).
5. **Core XY 3d printer — E3D V6 mount** (`B15`, `reuse/03_modify/TOOL/e3dv6-mount/`) — **S Shoaib Khan** — https://www.printables.com/model/443477 — **CC0 / Public Domain**.
6. **Voron Legacy** (`B22`, `reuse/04_reference/ZAX/voron-legacy/`) — **Voron Design** — https://github.com/VoronDesign/Voron-Legacy — **GPL-3.0** (compatible with project GPL-3.0; no Voron trademark use).

## Reference Only (NEVER Copy or Trace Geometry)
- **HyperCube (`B11`)** — Tech2C — **CC BY-NC** (non-commercial; modifying does NOT remove NC).
- **cr-hypercube-evolution (`B26`)** — conflicting README CC-BY claim vs upstream `1752766` CC BY-NC.
- **Rat Rig V-Core 4.0 (`B14`)** — **CC BY-NC-SA 4.0**.
- **Triple Z mod for Ender 5 S1 (`B21`)** — **CC BY-NC 4.0**.
- **Extras (`B08`), Micro Limit Switch (`B24`), RepRap LCD 2004 (`B25`)** — UNKNOWN license (envelope reference only).
""", encoding="utf-8")

(SEPM / "decision_log.md").write_text("""# Decision Log

Baseline authority: [MASTER_DECISIONS.md](../MASTER_DECISIONS.md) (Rev 2, 2026-12-26, D01–D40).

| Date | ID | Summary | Status |
|---|---|---|---|
| 2026-12-26 | D01–D40 | Project baseline Rev 2 (D17 625ZZ idlers; D22/D23 heated bed deferred to Phase 2). | BASELINE |
| 2026-12-26 | LIC-001 | Proposed project license: **GPL-3.0** (open-source + commercial sale). | PROPOSED |
| 2026-12-26 | FAB-001 | Confirmed CRMS 1.6 mm (16 ga), V=12.0 mm, punch R=1.0–1.5 mm, R_in=2.0 mm, min flange 10.0 mm, min hole-to-bend 8.0 mm; provisional K=0.42 (`INFERRED`). | BASELINE |
| 2026-12-26 | CR-001 | HyperCube (`B11`) CC BY-NC: never copy/trace; general concepts only. | OPEN (sign-off) |
| 2026-12-26 | CR-002 | Rat Rig V-Core 4.0 (`B14`) CC BY-NC-SA 4.0: layout REF only. | OPEN |
| 2026-12-26 | CR-003 | Herator2 (`D13`) GitHub README found; no CAD → design triple-Z belt drive & 2-screw flange mount new. | OPEN |
| 2026-12-26 | CR-004 | BFPTouch 2× 2×8 mm self-tapping servo screw exception (`D33` vs `D15`). | OPEN |
| 2026-12-26 | CR-005 | Voron Legacy (`B22`) verified GPL-3.0 (`VoronDesign/Voron-Legacy`). | **CLOSED** |
| 2026-12-26 | CR-006 | Mechanical micro limit switches on rod-clamp mounts for X/Y/Z homing (separate from BFPTouch TCST2103). | OPEN |
""", encoding="utf-8")

print(f"DONE: ATOMIC_REQS={len(ATOMIC_REQS)}, TSTs={len(ATOMIC_REQS)}, REUSE_REG={len(reg_rows)}")
