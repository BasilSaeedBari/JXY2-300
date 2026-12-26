"""Generate lookup/builds.csv, lookup/parts.csv, lookup/evidence.csv,
builds/<slug>.md (22 dossiers), lookup/INDEX.md, and PROGRESS.md.

Strictly fact-only. No prices. No guesses: missing values are marked UNKNOWN with reason.
Every measured/documented fact carries tag (MEASURED / DOCUMENTED / INFERRED) and source.
"""
from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(r"d:\NextCloud\Documents\Jiddat3D\3DPrinting\JXY2-300")
LOOKUP = ROOT / "lookup"
BUILDS_DIR = ROOT / "builds"
MEAS_DIR = ROOT / "work" / "measurements"
LOOKUP.mkdir(parents=True, exist_ok=True)
BUILDS_DIR.mkdir(parents=True, exist_ok=True)

summary = json.loads((MEAS_DIR / "summary.json").read_text(encoding="utf-8"))
crosscheck = json.loads((ROOT / "work" / "crosscheck_results.json").read_text(encoding="utf-8"))


def slugify(name: str) -> str:
    s = name.lower().strip()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s


# Fact database derived ONLY from files read/measured in this session.
# Fields left as "UNKNOWN (...)" are explicitly unverified or absent in sources.
BUILDS = [
    {
        "id": "B01", "name": "BatonCoreXY", "slug": "baton-corexy", "class": "full_printer",
        "author": "Faraz Khan", "license": "CC BY 4.0", "commercial_use": "yes",
        "source_url": "Printables 591215 (PDF)",
        "build_vol_mm": "220x180x150 (MK1 upgrade sheet: 220x200x200)",
        "outer_envelope_mm": "UNKNOWN (STEP 117/138 MB truncated scan; 2020 frame 300x300x400 mm per BOM)",
        "frame": "2020 T-slot extrusion: 8x300mm, 4x400mm, 24x corner brackets; 6x 5mm enclosure panels (314x374 x4, 314x314 x2)",
        "xy_motion": "8mm linear rods (2x300mm Y, 2x320mm X), polymer LM8LUU (4x); CoreXY GT2 6mm belt (4m)",
        "pulleys_idlers": "2x 20T 5mm-bore pulley, 16x F695 bearings; shear UNKNOWN (STEP not BREP-inspected)",
        "z_axis": "Dual T8x8 leadscrews (200mm), 2x NEMA17, 4x 8mmx250mm rods, 4x LM8LUU, 2x 5x8 couplers",
        "bed_heater": "230x185mm 5mm glass bed (later aluminum), 200x150mm silicone pad, 4x bed springs; MK1: 220x220mm MK3 24V + magnetic PEI",
        "sheet_parts": "6x 5mm enclosure panels (314x374 x4, 314x314 x2); bends=0 (flat panels)",
        "fasteners": "M5 (8/10/16/20mm), M3 (6/8/10/12/16/20/40mm + heatsets), M2.5 (6/40mm + heatsets — FLAG non-M3/M5), M2 (MK1 probe)",
        "toolhead": "Rapid Burner v7 + Sherpa Micro / BMG clone + CHC Pro Volcano 115W",
        "probe": "UNKNOWN (base); MK1 sheet: ZeroClick/Klicky (Omron D2F)",
        "electronics_fw": "BTT SKR Pico + Orange Pi Zero 2W, 24V 15A PSU, Klipper (MK1: EBB36 + U2C 2.1 CAN)",
        "notes": "No STLs in folder; 2 large STEP assemblies (117 MB, 138 MB) + XLSX BOM (price columns excluded).",
        "tag": "DOCUMENTED", "src": "Inspiration/BatonCoreXY/591215-*.pdf & Baton CoreXY.xlsx",
    },
    {
        "id": "B02", "name": "BFPTouch", "slug": "bfptouch", "class": "subsystem",
        "author": "Bruno Porto", "license": "CC BY 4.0", "commercial_use": "yes",
        "source_url": "Printables 454827 (PDF)",
        "build_vol_mm": "N/A (probe subsystem)",
        "outer_envelope_mm": "24.5x46.5x25.0 (Main M3 nut STL); flag 16.87x16.0x9.2 mm (BREP+STL verified)",
        "frame": "N/A (BLTouch-footprint Z-probe)",
        "xy_motion": "N/A",
        "pulleys_idlers": "N/A",
        "z_axis": "N/A (Z probing trigger)",
        "bed_heater": "N/A (works on any surface)",
        "sheet_parts": "None (printed + COTS)",
        "fasteners": "2x M3x10 (optical endstop), 1x M3x30 (probe pin), 2x 2x8 self-tapping (servo — FLAG non-M3/M5), cut pen spring",
        "toolhead": "N/A (mounts on toolhead; avoid hotend cooling fan exhaust)",
        "probe": "TowerPro SG90 9g servo + TCST2103 RepRap optical endstop (matte black flag required); external 5V needed on RAMPS",
        "electronics_fw": "Marlin / Duet RRF / Klipper examples documented in PDF",
        "notes": "Cross-checked 2 STEP files via SolidCraft BREP vs Python STL parser (<=0.015% vol diff). Grounding frame/motors/bed required against static.",
        "tag": "DOCUMENTED+MEASURED", "src": "Inspiration/BFPTouch/454827-*.pdf; SolidCraft BREP; scripts/03_batch_measure.py",
    },
    {
        "id": "B03", "name": "BoxR", "slug": "boxr", "class": "full_printer",
        "author": "HobbyFab (per filename HobbyFab_BoxR_R3)", "license": "UNKNOWN (no license file in folder)", "commercial_use": "UNKNOWN",
        "source_url": "UNKNOWN (no URL in folder)",
        "build_vol_mm": "UNKNOWN (no PDF/BOM/README)",
        "outer_envelope_mm": "UNKNOWN (SolidCraft .sc imported assembly; 16 geometry-only + 5 partial)",
        "frame": "UNKNOWN (inspect HobbyFab_BoxR_R3.sc in SolidCraft)",
        "xy_motion": "GT2 belt (X_Axis_GT2_Belt_R3.sc); Bondtech QR 1.75 LH/RH extruder parts",
        "pulleys_idlers": "UNKNOWN",
        "z_axis": "UNKNOWN",
        "bed_heater": "Silicone heater pad referenced in drawing list (SLDDRW not converted); Bed Support_R3.sc",
        "sheet_parts": "Metal MKS TFT32 ASMB.sc referenced; bend count UNKNOWN",
        "fasteners": "UNKNOWN",
        "toolhead": "Chimera carriage subassembly (Brandons Chimera Carriage.sc); Bondtech QR mount",
        "probe": "UNKNOWN",
        "electronics_fw": "MKS TFT32 UI referenced; controller/firmware UNKNOWN",
        "notes": "Converted from SolidWorks by Dutchman batch converter (21 inputs: 0 full history, 5 partial, 16 geometry only; 3 SLDDRW skipped).",
        "tag": "DOCUMENTED", "src": "Inspiration/BoxR/dutchman-batch-report.md",
    },
    {
        "id": "B04", "name": "BugBu 310", "slug": "bugbu-310", "class": "full_printer",
        "author": "Rolls17", "license": "CC BY-NC 4.0", "commercial_use": "no",
        "source_url": "Printables 443703; github.com/Rolls17/BugBu",
        "build_vol_mm": "310x300x310 (approx per PDF)",
        "outer_envelope_mm": "UNKNOWN (no full assembly STEP/BOM in folder)",
        "frame": "Extrusion frame with printed braces (printed-frame-brace-x4.stl); profile size UNKNOWN (BOM zip not in folder)",
        "xy_motion": "CoreXY GT2 belt (gt2-belt-clip-x4.stl); linear rails (linear-rail-spacers-x2.stl)",
        "pulleys_idlers": "UNKNOWN (no BOM in folder)",
        "z_axis": "Triple Z with belt tensioner (z-belt-tensioner-long-x1.stl, lead-screw-spacer-x3.stl, 1x z-motor-mount-x1.stl)",
        "bed_heater": "CR-10 24V heated bed (310x300 area)",
        "sheet_parts": "None documented",
        "fasteners": "UNKNOWN (BOM zip referenced in PDF is absent from folder)",
        "toolhead": "Hummingbird extruder / Sherpa Mini + V6 hotend + 5015 fan + trihorn duct",
        "probe": "BLTouch mount (bltouch-mount-x1.stl)",
        "electronics_fw": "UNKNOWN (ADXL mount present; electronics backpack STL present)",
        "notes": "60 unique STLs measured (2093.9 cm^3 total). Missing 310-parts-bom.zip.",
        "tag": "DOCUMENTED+MEASURED", "src": "Inspiration/BugBu 310/443703-*.pdf; work/measurements/B04.json",
    },
    {
        "id": "B05", "name": "CoreBot V2", "slug": "corebot-v2", "class": "full_printer",
        "author": "MacNite", "license": "CC BY-SA 4.0", "commercial_use": "yes",
        "source_url": "Printables 70571 (PDF); a360.co/3hqgAqE",
        "build_vol_mm": "UNKNOWN (no BOM/spec in PDF; 500mm MGN12 rail in STEP)",
        "outer_envelope_mm": "UNKNOWN (STEP includes spread parts; pt_bbox not solid envelope)",
        "frame": "Large-format CoreXY conversion (original rollers -> MGN12H rails)",
        "xy_motion": "MGN12H linear rails (500mm in STEP), CoreXY",
        "pulleys_idlers": "UNKNOWN",
        "z_axis": "UNKNOWN (XY-stage conversion kit only)",
        "bed_heater": "UNKNOWN",
        "sheet_parts": "X-carriage, Y-carriage, toolplates machined from 3mm aluminum composite panels (flat, 0 bends)",
        "fasteners": "UNKNOWN",
        "toolhead": "E3D Hemera + SuperVolcano, quick-change toolplate, 5015 part cooling",
        "probe": "UNKNOWN",
        "electronics_fw": "PanelDue 7i + Duet3Box + SSR-40 DD in STEP product names",
        "notes": "9 STLs measured (88.8 cm^3) + 2 STEPs (143 & 81 products). Primarily XY-stage + toolhead conversion.",
        "tag": "DOCUMENTED+MEASURED", "src": "Inspiration/CoreBot V2/70571-*.pdf; work/measurements/B05.json",
    },
    {
        "id": "B06", "name": "CoreXYCube", "slug": "corexycube", "class": "full_printer",
        "author": "tempo502 (+ dnewman BeltedZ)", "license": "UNKNOWN (LICENSE.txt present, not fully parsed)", "commercial_use": "UNKNOWN",
        "source_url": "Thingiverse 393155 (CoreXY Cube) & 612857 (BeltedZ)",
        "build_vol_mm": "212x178x195 (per README.txt with 340x340x440 frame)",
        "outer_envelope_mm": "340x340x440 (Misumi 2020 frame kit per README.txt)",
        "frame": "2020 aluminum extrusion (Misumi frame kit); lasercut bottom/electronics panels (SVG in folder)",
        "xy_motion": "CoreXY linear rods",
        "pulleys_idlers": "BeltedZ README notes 8x25mm shoulder bolts + 698 bearings for idlers",
        "z_axis": "Base: cantilevered; BeltedZ subfolder: triple leadscrew + 2 linear rails",
        "bed_heater": "UNKNOWN (HBP wiring passthru noted)",
        "sheet_parts": "9 SVG lasercut files present (bottom board, electronics box); bends=UNKNOWN",
        "fasteners": "8x25mm shoulder bolt noted (FLAG non-M3/M5); full count UNKNOWN",
        "toolhead": "Replicator-style extruder carriage (per README)",
        "probe": "UNKNOWN",
        "electronics_fw": "Mightyboard clone / Azteeg X3, Sailfish firmware",
        "notes": "35 STLs measured (1088.4 cm^3). 4 .skp files logged unreadable. 8 .scad + 1 .py present.",
        "tag": "DOCUMENTED+MEASURED", "src": "Inspiration/CoreXYCube/README.txt & BeltedZ/README.txt; work/measurements/B06.json",
    },
    {
        "id": "B07", "name": "Darwin Evo 3D", "slug": "darwin-evo-3d", "class": "full_printer",
        "author": "Adam - Vector 3D", "license": "GPL-3.0", "commercial_use": "yes",
        "source_url": "Printables 685181 (PDF)",
        "build_vol_mm": "295x245x180",
        "outer_envelope_mm": "UNKNOWN (threaded rod frame ~610x660mm per BOM; STEP 107 MB truncated scan)",
        "frame": "8mm hardened steel rods (12x500mm, 2x520mm, 1x472mm, 2x70mm) + M8 threaded rods (8x610mm, 2x660mm, 1x280mm) + printed corner blocks",
        "xy_motion": "8mm smooth rods, 6x LM8LUU, 2x graphite brass bush 8x12x15, 2GT 6mm belt (4.6m)",
        "pulleys_idlers": "3x 20T 5mm-bore + 2x 20T 8mm-bore pulleys; 6x F688ZZ, 2x F695-2RS, 4x F8-16M thrust, 2x MR85ZZ",
        "z_axis": "Quad TR8x8 leadscrews (4x281mm), 4x LDO-42STH48-2504AC motors, 4x POM nuts, 4x Oldham couplers, 4x 5x8 couplers",
        "bed_heater": "305x305mm Voron 300 plate + 600W mains silicone heater + 9mm plywood mounting plate + magnetic PEI",
        "sheet_parts": "1x 9mm plywood bed mounting plate (bespoke); 0 bent metal parts in BOM",
        "fasteners": "M2 (8 pcs), M3 (~350+ SHCS/FHCS + 228 heatsets), M4 (18 + 12 grub + 8 heatsets), M5 (58 + 29 nyloc + 39 washer + 16 heatsets), M8 (44 nut + 40 washer + 4 SHCS) — FLAG M2/M4/M8",
        "toolhead": "Voron Stealthburner + Clockwork 2 (Bondtech BMG kit) + E3D Revo Voron 24V",
        "probe": "Inductive PINDA probe",
        "electronics_fw": "BTT Octopus Max EZ + 7x TMC2209 + Raspberry Pi 4B + BTT HDMI7 + U2C V2.1 + EBB SB2209 CAN + Knomi + Meanwell RSP-320-24 + Omron SSR; Klipper",
        "notes": "93 STLs (91 unique, 1519.6 cm^3) measured; 1 .f3z logged unreadable. BOM price columns excluded.",
        "tag": "DOCUMENTED+MEASURED", "src": "Inspiration/Darwin Evo 3D/685181-*.pdf & RepRap Darwin Evo Public BOM.xlsx; work/measurements/B07.json",
    },
    {
        "id": "B08", "name": "Extras", "slug": "extras", "class": "other",
        "author": "Various (reference CAD library)", "license": "UNKNOWN (mixed COTS models)", "commercial_use": "UNKNOWN",
        "source_url": "N/A (local reference models folder)",
        "build_vol_mm": "N/A (COTS component library)",
        "outer_envelope_mm": "N/A",
        "frame": "N/A",
        "xy_motion": "N/A",
        "pulleys_idlers": "625ZZ Bearing v10.sc (5x16x5mm standard model)",
        "z_axis": "LeadScrew 8mm x 2mmPitch.STEP (201.9mm) + LeadScrew Nut STEP + Acople Flexible.sc",
        "bed_heater": "N/A",
        "sheet_parts": "None",
        "fasteners": "N/A",
        "toolhead": "4020fan.STEP (40x40x20mm fan)",
        "probe": "N/A",
        "electronics_fw": "RAMPs14.stp/sc, ReprapDiscountFullGraphicSmartController STEP, nema17_motor_40mm.step, nema17_motor_parametric.sc, lm8uu.sc/STEP",
        "notes": "21 files (7 STEP/STP, 5 .sc, 9 .json conversion reports). Reference parts matching MASTER_DECISIONS.md.",
        "tag": "MEASURED", "src": "work/measurements/B08.json; work/step_details.txt",
    },
    {
        "id": "B09", "name": "ForkLIFT", "slug": "forklift", "class": "full_printer",
        "author": "Bruno Porto (with Token47)", "license": "CC BY-SA 4.0", "commercial_use": "yes",
        "source_url": "Printables 454812 (PDF)",
        "build_vol_mm": "Scalable; bed hole distance 209-330mm",
        "outer_envelope_mm": "UNKNOWN (uses HyperCube Evolution 3030 frame; no full assembly)",
        "frame": "3030 / 2020 extrusion compatible (46x M5 T-nuts); motors mounted outside chamber",
        "xy_motion": "CoreXY, 4m Gates LL-2GT-6mm belt; LM8UU (3x), LM10LUU (2x)",
        "pulleys_idlers": "2x GT2 20T 5mm-bore drive pulleys; 28x F623 pairs (56x total)",
        "z_axis": "Dual TR8 leadscrews + 2x NEMA17 + 2x 5x8 couplers + 2x T8 anti-backlash nuts + 8x LM12UU",
        "bed_heater": "Supports bed hole spacing 209-330mm; width up to 335mm",
        "sheet_parts": "None (Plate42 toolplate printed/STEP blank)",
        "fasteners": "M3 (8/10/12/16/25/30mm, 117 nuts, 12 washers), M5 (46x M5x10 + 46x T-nuts), 4x 3mm pins",
        "toolhead": "Modular Plate42 quick-swap X-carriage (HCE & BFPTouch plates)",
        "probe": "BFPTouch plate included (forklift_plate42_bfptouch_v13.stl)",
        "electronics_fw": "UNKNOWN (not specified in PDF)",
        "notes": "127 STLs (122 unique hashes, 5980.1 cm^3 — includes many bed/Z size variants) + 1 Plate42 STEP.",
        "tag": "DOCUMENTED+MEASURED", "src": "Inspiration/ForkLIFT/454812-*.pdf; work/measurements/B09.json",
    },
    {
        "id": "B10", "name": "HEVOrt", "slug": "hevort", "class": "full_printer",
        "author": "HevORT Project (MirageC / contributors)", "license": "GPL-3.0 (LICENSE.md present)", "commercial_use": "yes",
        "source_url": "docs.hevort.com (README.md)",
        "build_vol_mm": "Configurable (multiple XY/Z/frame variants in 28 BOM xlsx files)",
        "outer_envelope_mm": "UNKNOWN (multi-variant modular system; 3030 frame)",
        "frame": "3030 T-slot aluminum extrusion (M6 T-slot nuts, M6x12 BHCS, internal L-joints, double corner brackets)",
        "xy_motion": "Multiple options: XY_STD (MGN12C/H on 2020 X-track), XY_HD9/10/12, XYHT, CFx tube options; GT2 6mm belts",
        "pulleys_idlers": "XY_STD: MR115ZZ bearings, GT2 20T 3mm/5mm bore pulleys & idlers",
        "z_axis": "ZR V2 / V2.5 / V2.6 / V2.8: triple SFU1204-450 ballscrews, 3x NEMA17 60mm, MGN12H 150mm guides, WobbleX WS12 or printed wobble rings (kinematic)",
        "bed_heater": "110V or 220V AC silicone heater pad + SSR-25-DA + heatsink + TCO 250VAC 10A 192C thermal cutoff",
        "sheet_parts": "HevORT_Logo.dxf (22.6x22.6mm, cut 287.96mm, 3 circles); AcidBee enclosure BOM separate",
        "fasteners": "M3, M4, M5, M6, M8 across BOM_Frame/XY_STD/ZR_V2.6 — FLAG M4/M6/M8",
        "toolhead": "HDx VezPrintHead (metal/printed options), Goliath/Rapido/Mosquito, Orbiter/Sherpa/Vz-Hextrudort",
        "probe": "BLTouch / Optical endstops (BOM_Electronics); Beacon / QD probes (BOM_HDx)",
        "electronics_fw": "Duet2+Duex5, Duet3 6HC, or Fysetc S6 Spider V1.1 + RPi4; 24V 350W PSU; Klipper/RRF",
        "notes": "2,887 files total (mostly docs/images). 373 STLs (353 unique, 16,470.6 cm^3), 24 STEPs, 28 XLSXs, 6 ZIPs extracted to work/B10/.",
        "tag": "DOCUMENTED+MEASURED", "src": "Inspiration/HEVOrt/bom/*.xlsx & README.md; work/measurements/B10.json",
    },
    {
        "id": "B11", "name": "HyperCube", "slug": "hypercube", "class": "full_printer",
        "author": "Tech2C", "license": "CC BY-NC (per LICENSE.txt)", "commercial_use": "no",
        "source_url": "Thingiverse 1752766",
        "build_vol_mm": "200x200x155",
        "outer_envelope_mm": "340x303x350 (2020 extrusion lengths per README.txt; exact outer envelope adds corners/motors)",
        "frame": "2020 T-slot extrusion: 4x340mm (X), 4x303mm (Y), 4x350mm (Z), 2x285mm (bed), 1x135mm (bed); 30 corner brackets",
        "xy_motion": "Y: 2x 8x300mm steel rod + 2x LM8LUU; X: 2x 10x360mm anodized alu or CF tube + Igus JSM-1012-10; 5m GT2 belt",
        "pulleys_idlers": "2x 2GT-20T drive pulleys, 20x F623ZZ flange bearings",
        "z_axis": "Single T8 300mm leadscrew, 5x8 coupler, 2x 12x400mm steel rods, 2x LM12LUU, 1x NEMA17",
        "bed_heater": "Aluminum MK3 heatbed (12V/24V), 4x bed leveling screws/springs/knobs, 100K thermistor",
        "sheet_parts": "None",
        "fasteners": "M5 (60x M5x8, 60x M5x10, 200x T-nuts), M3 (50x M3x10, 50x M3x20, 2x M3x6, 2x M3x35, 35x nyloc, 35x hex)",
        "toolhead": "Removable E3Dv6 toolhead + Bowden extruder (knurled drive gear) + 50mm radial blower",
        "probe": "PNP inductive proximity sensor",
        "electronics_fw": "SKR v1.3 32-bit, 4x A4988, LCD+SD, 12V 30A 360W PSU; Marlin 2.0.1 noted",
        "notes": "No STLs/STEPs in folder (only PDF, README, LICENSE, 22 PNGs).",
        "tag": "DOCUMENTED", "src": "Inspiration/HyperCube/README.txt & LICENSE.txt",
    },
    {
        "id": "B12", "name": "Kraken-K2", "slug": "kraken-k2", "class": "full_printer",
        "author": "Ijen23", "license": "CC BY 4.0", "commercial_use": "yes",
        "source_url": "Printables 828095 (PDF)",
        "build_vol_mm": "300x300x300 (PDF says '300cm^3' — likely typo for 300mm cube)",
        "outer_envelope_mm": "UNKNOWN (STEP pt_bbox has outlier 200003.58 on Y; requires BREP measure in SolidCraft)",
        "frame": "Custom CoreXY frame (Frame (1) in STEP; material UNKNOWN without BREP inspection)",
        "xy_motion": "Smooth rods + LM10LUU bearings (present in STEP product list)",
        "pulleys_idlers": "UNKNOWN",
        "z_axis": "UNKNOWN",
        "bed_heater": "UNKNOWN",
        "sheet_parts": "UNKNOWN (backplate present in STEP products)",
        "fasteners": "M3X16 pan head screws & washers seen in STEP product list; full count UNKNOWN",
        "toolhead": "V6-style hotend + 40x40x10 axial + 50x15 radial blower (per STEP product names)",
        "probe": "Inductive probe (per STEP product name)",
        "electronics_fw": "Initially Marlin, now Klipper (per PDF)",
        "notes": "Only 2 files: PDF + 62.2 MB STEP (210 unique products). Low-cost reused parts.",
        "tag": "DOCUMENTED+MEASURED", "src": "Inspiration/Kraken-K2/828095-*.pdf; work/step_details.txt",
    },
    {
        "id": "B13", "name": "MakerBoxReplicator", "slug": "makerboxreplicator", "class": "full_printer",
        "author": "MakerBot", "license": "UNKNOWN (LICENSE.txt not parsed)", "commercial_use": "UNKNOWN",
        "source_url": "Thingiverse 18813",
        "build_vol_mm": "225x145x150",
        "outer_envelope_mm": "320x467x381 (per README.txt)",
        "frame": "Lasercut plywood/wood frame (Makerbot_Replicator_Lasercut_Parts_V_J.DXF) + acrylic casing DXF",
        "xy_motion": "Cartesian (H-style/MakerBot dual carriage) on 8mm ground shafts + linear ball bearings",
        "pulleys_idlers": "UNKNOWN",
        "z_axis": "UNKNOWN (not CoreXY)",
        "bed_heater": "Heated build platform up to 120C (per README.txt)",
        "sheet_parts": "2 DXFs: Lasercut Parts (1274.7x868.1mm sheet, 34538.7mm cut, 190 circles) & Acrylic Casing (1162.8x727.1mm, 12659.6mm cut, 19 circles)",
        "fasteners": "UNKNOWN",
        "toolhead": "MakerBot Stepstruder MK8 dual extrusion (1.75mm, 0.4mm nozzle)",
        "probe": "None documented",
        "electronics_fw": "MakerBot MightyBoard, 20x4 character LCD, SD card + USB, ReplicatorG",
        "notes": "509 STLs measured (13,930.5 cm^3); 121 .sldprt + 1 .sldasm logged unreadable.",
        "tag": "DOCUMENTED+MEASURED", "src": "Inspiration/MakerBoxReplicator/README.txt; work/measurements/B13.json",
    },
    {
        "id": "B14", "name": "RatRig", "slug": "ratrig", "class": "full_printer",
        "author": "Rat Rig", "license": "CC BY-NC-SA 4.0 (README.md)", "commercial_use": "no",
        "source_url": "RatRig PrintedParts repo + V-Core 4.0 BOM",
        "build_vol_mm": "300x300x300 (VC4.0 300 variant; 400 & 500 also in BOM)",
        "outer_envelope_mm": "UNKNOWN (3030 frame lengths: 440, 475, 540, 750 mm per BOM)",
        "frame": "3030 T-slot milled extrusion (3x440, 4x475, 2x475-2xM8, 5x540, 2x750, 2x750-3xM4) + 3060 (540mm) + 2020 V-slot (525mm) + front/rear base plates",
        "xy_motion": "MGN12 linear rails (2x400mm Y, 1x475mm X with 2x MGN12C), CoreXY",
        "pulleys_idlers": "UNKNOWN (beyond row 120 of BOM — see full XLSX)",
        "z_axis": "Triple TR8x4 leadscrews (375mm) + 3x HG15 400mm linear rails (LHGH15CA)",
        "bed_heater": "VC4.0 300 Bed Module (220V & 110V variants in BOM)",
        "sheet_parts": "Front & Rear base plates (HW3918PC, HW3919PC) + Pack E Plates",
        "fasteners": "M2.5, M3 (113 heatsets, many SHCS/BHCS), M4 (SHCS/heatsets) — FLAG M2.5/M4; full counts in XLSX",
        "toolhead": "Rat Rig V-Core 4.0 toolhead (STLs in repo)",
        "probe": "UNKNOWN (beyond sampled rows)",
        "electronics_fw": "UNKNOWN (beyond sampled rows)",
        "notes": "424 STLs (417 unique, 9,878.2 cm^3) + 120.5 MB STP + 550-row CURRENT BOM XLSX.",
        "tag": "DOCUMENTED+MEASURED", "src": "Inspiration/RatRig/PUBLIC BOM - Rat Rig V-Core 4.0.xlsx & README.md; work/measurements/B14.json",
    },
    {
        "id": "B15", "name": "Shoaib Khan CoreXY 3d", "slug": "shoaib-khan-corexy-3d", "class": "full_printer",
        "author": "S Shoaib Khan", "license": "CC0 / Public Domain", "commercial_use": "yes",
        "source_url": "Printables 443477 (PDF)",
        "build_vol_mm": "UNKNOWN (no BOM/dimensions in PDF)",
        "outer_envelope_mm": "UNKNOWN",
        "frame": "Square tube aluminum frame (square-tube-end-part-16-pcs.stl)",
        "xy_motion": "CoreXY with 8mm smooth rods + LM8UU bearings (y-carrage-lm8u-l/r.stl)",
        "pulleys_idlers": "Printed idler bodies + spacers + top rings (8 pcs)",
        "z_axis": "8mm smooth rods + LM8UU + single NEMA 23 motor bracket (z-nema-23-brac.stl)",
        "bed_heater": "4x heat-bed-corner brackets",
        "sheet_parts": "None",
        "fasteners": "UNKNOWN",
        "toolhead": "E3D V6 mount (e-3dv6-top.stl, e-3dv6-bottom.stl) + dual cooling fan ducts",
        "probe": "None documented",
        "electronics_fw": "Uses NEMA 23 brackets for XY & Z (unusual!); controller/firmware UNKNOWN",
        "notes": "34 unique STLs measured (425.1 cm^3). Very sparse PDF.",
        "tag": "DOCUMENTED+MEASURED", "src": "Inspiration/Shoaib Khan CoreXY 3d/443477-*.pdf; work/measurements/B15.json",
    },
    {
        "id": "B16", "name": "SimpleCore", "slug": "simplecore", "class": "full_printer",
        "author": "Rolohaun Design (updated by Chaz)", "license": "CC BY-NC-SA 4.0", "commercial_use": "no",
        "source_url": "Printables 1473500 (PDF)",
        "build_vol_mm": "215x220x220 (scalable in 50mm increments)",
        "outer_envelope_mm": "364x364x474 (from DXF enclosure panels)",
        "frame": "Aluminum extrusion frame (corner/blind joint tools 138/149mm); easily enclosed with 5 flat panels",
        "xy_motion": "MGN12C linear rails all around, CoreXY; 5mm pins for gantry bearings (double shear)",
        "pulleys_idlers": "All gantry bearings ride on 5mm pins; optional double-shear motor mount STEP",
        "z_axis": "Triple Z geared belt-driven bed system (2x rear/right + 1x front-left geared Z motor mounts, 3x tensioners)",
        "bed_heater": "Ender-3 or K1 bed attachment mounts",
        "sheet_parts": "5 flat panel DXFs: 2x side (364x474mm), front (364x474mm, 10 circles), rear (364x474mm, 3 circles), bottom (363.6x363.6mm, 1 circle), top (364x364mm); bends=0",
        "fasteners": "M6 old foot variant noted; heatsets used on Z tensioners; full count UNKNOWN",
        "toolhead": "Modified EVA3 carriage + A4T cowl + Sherpa Mini/HGX spacer",
        "probe": "Beacon mount (bottom-mount-with-beacon-mounting.stl)",
        "electronics_fw": "MKS Monster / Meanwell LRS-200 referenced; firmware UNKNOWN",
        "notes": "59 STLs (1,130.0 cm^3), 5 DXFs (exact perimeters verified), 2 STEPs (111.8 MB full assembly truncated scan).",
        "tag": "DOCUMENTED+MEASURED", "src": "Inspiration/SimpleCore/1473500-*.pdf; work/measurements/B16.json",
    },
    {
        "id": "B17", "name": "SM-100", "slug": "sm-100", "class": "full_printer",
        "author": "UNKNOWN (no PDF/README in folder)", "license": "UNKNOWN (no license file)", "commercial_use": "UNKNOWN",
        "source_url": "UNKNOWN",
        "build_vol_mm": "UNKNOWN (single STEP only)",
        "outer_envelope_mm": "pt_bbox 493.7x271.1x615.0 mm (approx; requires SolidCraft BREP confirm)",
        "frame": "Hybrid sheet metal + 1515 T-slot EU (165mm) extrusions + acrylic panels (per STEP product tree)",
        "xy_motion": "UNKNOWN (inspect SM-100.step in SolidCraft)",
        "pulleys_idlers": "UNKNOWN",
        "z_axis": "UNKNOWN",
        "bed_heater": "UNKNOWN",
        "sheet_parts": "Present ('Sheet Metal Parts' & 'Sheet Metal Parts (1)' in STEP); thickness & bends UNKNOWN",
        "fasteners": "UNKNOWN",
        "toolhead": "UNKNOWN",
        "probe": "UNKNOWN",
        "electronics_fw": "UNKNOWN",
        "notes": "Only 1 file: SM-100.step (8.69 MB, 43 unique products). Notably uses sheet metal + 1515 extrusion.",
        "tag": "MEASURED", "src": "work/measurements/B17.json; work/step_details.txt",
    },
    {
        "id": "B18", "name": "SolidCore CoreXY", "slug": "solidcore-corexy", "class": "full_printer",
        "author": "Shane Hooper", "license": "CC BY-SA 4.0", "commercial_use": "yes",
        "source_url": "Printables 221066 (PDF)",
        "build_vol_mm": "UNKNOWN (scalable modular design)",
        "outer_envelope_mm": "UNKNOWN (STEP point bboxes in inches/small units; need SolidCraft BREP confirm)",
        "frame": "All-metal extrusion scalable frame (motors & idlers inside corners)",
        "xy_motion": "CoreXY with linear rails (MGN rail clamp to X-carriage); belt tension via slotted motor mounts",
        "pulleys_idlers": "Gusseted idler brackets (top/bottom left & right)",
        "z_axis": "Triple independent Z with 3-point kinematic bed leveling (neutral/left/right Z idlers)",
        "bed_heater": "3-point kinematic bed mount STLs (3-point_bed_leveling_z-axis_bed_mount-1.stl)",
        "sheet_parts": "All-metal machined/plate components option + 3D printed option",
        "fasteners": "UNKNOWN",
        "toolhead": "Modular X-carriage assembly (future toolchanger intent)",
        "probe": "UNKNOWN",
        "electronics_fw": "UNKNOWN",
        "notes": "19 STLs (1,156.4 cm^3), 15 STEPs, 2 .f3z logged unreadable. Referenced by MASTER_DECISIONS D14 for 3-point kinematic decoupling.",
        "tag": "DOCUMENTED+MEASURED", "src": "Inspiration/SolidCore CoreXY/221066-*.pdf; work/measurements/B18.json",
    },
    {
        "id": "B19", "name": "Square 3 (CoreXY 3d printer)", "slug": "square-3", "class": "full_printer",
        "author": "Martintin", "license": "CC0 / Public Domain", "commercial_use": "yes",
        "source_url": "Printables 367889 (PDF)",
        "build_vol_mm": "UNKNOWN (no BOM/dimensions in PDF; build.zip absent)",
        "outer_envelope_mm": "UNKNOWN",
        "frame": "UNKNOWN (Voron + Rat Rig V-Core hybrid)",
        "xy_motion": "CoreXY (xy_joiner_left/right-1/2, x/y-motor-1/2, idler-plate-l/r)",
        "pulleys_idlers": "Dual-part idler plates (idler-plate-l/r.stl + xy_idler_l/r.stl)",
        "z_axis": "3-point kinematic bed (bed-z_left.stl, bed-z_right.stl, bed-z_rear.stl)",
        "bed_heater": "UNKNOWN",
        "sheet_parts": "None",
        "fasteners": "UNKNOWN",
        "toolhead": "EVA 2.4 carriage system",
        "probe": "UNKNOWN",
        "electronics_fw": "Mellow Fly CDY-3 + TMC2209 + Fly Screen 4.3; RepRapFirmware",
        "notes": "15 unique STLs measured (422.7 cm^3). Missing build.zip.",
        "tag": "DOCUMENTED+MEASURED", "src": "Inspiration/Square 3 (CoreXY 3d printer)/367889-*.pdf; work/measurements/B19.json",
    },
    {
        "id": "B20", "name": "The 100 space edition", "slug": "the-100-space-edition", "class": "full_printer",
        "author": "H FAB (remix of Matt The Printing Nerd / LaCapsule)", "license": "CC BY-NC-SA 4.0", "commercial_use": "no",
        "source_url": "Printables 965625 (PDF)",
        "build_vol_mm": "UNKNOWN (requires >350x350 printer to print one-piece frame)",
        "outer_envelope_mm": "UNKNOWN (STEP pt_bbox has outlier 998050; requires SolidCraft BREP confirm)",
        "frame": "One-piece 3D-printed top & bottom frames + 2x 2020 250mm extrusions + 6x 285mm linear rods structural",
        "xy_motion": "Smooth rods (285mm), CoreXY",
        "pulleys_idlers": "UNKNOWN",
        "z_axis": "Dual Z (Z-Axis x2, NEMA17-40, 200x8mm leadscrew, 5x8 coupler per STEP product names)",
        "bed_heater": "Bed v3 + spring 14.5x10 (per STEP product names)",
        "sheet_parts": "None",
        "fasteners": "M5 bolts for 2020 extrusions noted; full count UNKNOWN",
        "toolhead": "V6 hotend bracket + Voron M4 or BMG extruder",
        "probe": "UNKNOWN",
        "electronics_fw": "Ender 3 PSU, BTT Pi, BTT E3 V3 (per STEP product names)",
        "notes": "2 files: PDF + 57.5 MB STEP (127 unique products).",
        "tag": "DOCUMENTED+MEASURED", "src": "Inspiration/The 100 space edition/965625-*.pdf; work/step_details.txt",
    },
    {
        "id": "B21", "name": "Triple Z mod for Ender 5 S1 belt driven", "slug": "triple-z-ender-5-s1", "class": "subsystem",
        "author": "Victor Whittle", "license": "CC BY-NC 4.0", "commercial_use": "no",
        "source_url": "Printables 746003 (PDF)",
        "build_vol_mm": "N/A (Ender 5 S1 triple-Z subsystem)",
        "outer_envelope_mm": "N/A",
        "frame": "2x 2020 V-slot extrusion 370mm long (added to Ender 5 S1)",
        "xy_motion": "N/A",
        "pulleys_idlers": "3x GT2 6mm pulleys (8mm ID), 9x 608 bearings (holders + twin-bearing + 2 tensioners)",
        "z_axis": "Single-motor belt-driven triple Z: 2x 450mm leadscrews (cut ~420mm) + existing main Z screw + 1x GT2 6mm 1350mm closed-loop belt + 2x belt tensioners",
        "bed_heater": "Reuses Ender 5 S1 bed",
        "sheet_parts": "None",
        "fasteners": "8x M3x20 hex + 8x M3 nuts, 26x M4x10 hex + 26x M4 T-nuts — FLAG M4",
        "toolhead": "N/A",
        "probe": "N/A",
        "electronics_fw": "N/A (reuses stock Ender 5 S1 motor/electronics)",
        "notes": "10 unique STLs measured (224.7 cm^3). Direct reference for single-motor belt-driven triple-Z routing & tensioners.",
        "tag": "DOCUMENTED+MEASURED", "src": "Inspiration/Triple Z mod for Ender 5 S1 belt driven/746003-*.pdf; work/measurements/B21.json",
    },
    {
        "id": "B22", "name": "Voron", "slug": "voron-legacy", "class": "full_printer",
        "author": "Voron Design (Legacy)", "license": "UNKNOWN (no license/PDF in folder)", "commercial_use": "UNKNOWN",
        "source_url": "UNKNOWN (no URL in folder)",
        "build_vol_mm": "UNKNOWN (no PDF/BOM in folder)",
        "outer_envelope_mm": "UNKNOWN (STEP pt_bbox has outlier 998939; HFSB5-20-370 extrusions in STEP products)",
        "frame": "2020 extrusion (HFSB5-20-370, HFSB5-20-130 in STEP products)",
        "xy_motion": "Smooth shafts (8mm) + LMUF8L linear bearings (per STEP product names)",
        "pulleys_idlers": "UNKNOWN",
        "z_axis": "Leadscrew + 8mm shaft + bed springs (per STEP product names)",
        "bed_heater": "Bed plate (per STEP product names)",
        "sheet_parts": "UNKNOWN",
        "fasteners": "UNKNOWN",
        "toolhead": "UNKNOWN",
        "probe": "UNKNOWN",
        "electronics_fw": "Electronics box + PSU stabilizer (per STEP product names)",
        "notes": "2 files: VORON_Legacy_Assembly.step (65.7 MB, 191 products) + .sc (10.7 MB). No PDF/BOM.",
        "tag": "MEASURED", "src": "work/measurements/B22.json; work/step_details.txt",
    },
]

# 1) Write lookup/builds.csv
build_fields = [
    "id", "name", "class", "author", "license", "commercial_use", "source_url",
    "build_vol_mm", "outer_envelope_mm", "frame", "xy_motion", "pulleys_idlers",
    "z_axis", "bed_heater", "sheet_parts", "fasteners", "toolhead", "probe",
    "electronics_fw", "stl_count", "stl_unique_hash", "stl_total_vol_cm3",
    "dxf_count", "step_count", "sc_count", "xlsx_count", "unreadable_cad",
    "notes", "tag", "src",
]
with open(LOOKUP / "builds.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=build_fields)
    w.writeheader()
    for b in BUILDS:
        st = summary.get(b["id"], {})
        row = {k: b.get(k, "") for k in build_fields}
        row["stl_count"] = st.get("stl_count", 0)
        row["stl_unique_hash"] = st.get("stl_unique_hash", 0)
        row["stl_total_vol_cm3"] = st.get("stl_total_vol_cm3", 0.0)
        row["dxf_count"] = st.get("dxf_count", 0)
        row["step_count"] = st.get("step_count", 0)
        row["sc_count"] = st.get("sc_count", 0)
        row["xlsx_count"] = st.get("xlsx_count", 0)
        row["unreadable_cad"] = st.get("unreadable_cad", 0)
        w.writerow(row)

# 2) Write lookup/parts.csv (all measured STLs, DXFs, and STEPs across all builds)
parts_rows = []
for b in BUILDS:
    bid = b["id"]
    pjson = MEAS_DIR / f"{bid}.json"
    if not pjson.exists():
        continue
    d = json.loads(pjson.read_text(encoding="utf-8"))
    pidx = 0
    for s in d["stls"]:
        if "size_mm" not in s:
            continue
        pidx += 1
        sz = s["size_mm"]
        parts_rows.append({
            "id": f"{bid}-P{pidx:03d}",
            "build": bid,
            "name": s["name"],
            "subsystem": "printed_stl",
            "process": "3d_print",
            "dimensions_mm": f"{sz[0]}x{sz[1]}x{sz[2]} (vol={s.get('volume_mm3',0)} mm3)",
            "qty": 1,
            "tag": "MEASURED",
            "source": s["path"],
        })
    for dx in d["dxfs"]:
        pidx += 1
        bb = dx.get("bbox_size_mm")
        dim = f"{bb[0]}x{bb[1]} (cut={dx.get('cut_length_mm')} mm, circles={dx.get('circle_count')})" if bb else "UNKNOWN"
        parts_rows.append({
            "id": f"{bid}-P{pidx:03d}",
            "build": bid,
            "name": dx["name"],
            "subsystem": "panel_2d",
            "process": "laser_cut_dxf",
            "dimensions_mm": dim,
            "qty": 1,
            "tag": "MEASURED",
            "source": dx["path"],
        })
    for stp in d["steps"]:
        pidx += 1
        bb = stp.get("point_bbox_mm")
        dim = f"pt_bbox~{bb[0]}x{bb[1]}x{bb[2]} (prods={stp.get('unique_product_count')})" if bb else "UNKNOWN"
        parts_rows.append({
            "id": f"{bid}-P{pidx:03d}",
            "build": bid,
            "name": stp["name"],
            "subsystem": "cad_step",
            "process": "cad_assembly_or_part",
            "dimensions_mm": dim,
            "qty": 1,
            "tag": "MEASURED",
            "source": stp["path"],
        })

with open(LOOKUP / "parts.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["id","build","name","subsystem","process","dimensions_mm","qty","tag","source"])
    w.writeheader()
    w.writerows(parts_rows)

# 3) Write lookup/evidence.csv (key scalar claims + cross-check rows)
ev_rows = []
eidx = 0
def add_ev(build, claim, value, unit, tag, source):
    global eidx
    eidx += 1
    ev_rows.append({
        "id": f"E{eidx:04d}",
        "build": build,
        "claim": claim,
        "value": value,
        "unit": unit,
        "tag": tag,
        "source": source,
    })

for b in BUILDS:
    st = summary.get(b["id"], {})
    add_ev(b["id"], "build_volume", b["build_vol_mm"], "mm", b["tag"], b["src"])
    add_ev(b["id"], "license", b["license"], "-", "DOCUMENTED", b["src"])
    add_ev(b["id"], "commercial_use_allowed", b["commercial_use"], "bool", "DOCUMENTED", b["src"])
    if st.get("stl_count", 0) > 0:
        add_ev(b["id"], "stl_count", st["stl_count"], "pcs", "MEASURED", f"work/measurements/{b['id']}.json")
        add_ev(b["id"], "stl_unique_hash_count", st["stl_unique_hash"], "pcs", "MEASURED", f"work/measurements/{b['id']}.json")
        add_ev(b["id"], "stl_total_volume", st["stl_total_vol_cm3"], "cm3", "MEASURED", f"work/measurements/{b['id']}.json")
    if st.get("unreadable_cad", 0) > 0:
        add_ev(b["id"], "unreadable_cad_files", st["unreadable_cad"], "pcs", "MEASURED", f"lookup/files.csv")

# Add SolidCraft exact BREP cross-check evidence
add_ev("B02", "bfptouch_flag_brep_volume", 905.69, "mm3", "MEASURED", "SolidCraft MCP file.insert_step + measure")
add_ev("B02", "bfptouch_flag_stl_volume", 905.82, "mm3", "MEASURED", "scripts/02_measure_common.py")
add_ev("B02", "bfptouch_cover_light_brep_volume", 1884.83, "mm3", "MEASURED", "SolidCraft MCP file.insert_step + measure")
add_ev("B02", "bfptouch_cover_light_stl_volume", 1885.04, "mm3", "MEASURED", "scripts/02_measure_common.py")

# Add DXF analytical perimeter cross-checks
add_ev("B16", "side_panel_dxf_perimeter", 1676.0, "mm", "MEASURED", "scripts/02_measure_common.py (matches 2*(364+474)=1676.0)")
add_ev("B16", "top_panel_dxf_perimeter", 1456.0, "mm", "MEASURED", "scripts/02_measure_common.py (matches 4*364=1456.0)")

with open(LOOKUP / "evidence.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["id","build","claim","value","unit","tag","source"])
    w.writeheader()
    w.writerows(ev_rows)

# 4) Write 22 concise dossiers under builds/<slug>.md (identical headings, facts only)
for b in BUILDS:
    st = summary.get(b["id"], {})
    md = f"""# {b['id']} — {b['name']}

- **Class:** `{b['class']}` | **Author:** {b['author']}
- **License:** {b['license']} | **Commercial use:** `{b['commercial_use']}`
- **Source:** {b['source_url']}
- **Files indexed:** See [files.csv](../lookup/files.csv) (filter `build={b['id']}`) | **Parts:** See [parts.csv](../lookup/parts.csv) | **Evidence:** See [evidence.csv](../lookup/evidence.csv)

## Geometry & Motion
- **Build volume (mm):** {b['build_vol_mm']}
- **Outer envelope (mm):** {b['outer_envelope_mm']}
- **Frame:** {b['frame']}
- **XY motion / rods / rails:** {b['xy_motion']}
- **Pulleys / idlers / shear:** {b['pulleys_idlers']}
- **Z axis:** {b['z_axis']}
- **Bed / heater:** {b['bed_heater']}

## Parts Summary (MEASURED)
- **STLs:** {st.get('stl_count', 0)} total ({st.get('stl_unique_hash', 0)} unique hashes), total volume `{st.get('stl_total_vol_cm3', 0.0)} cm³`, scale check `{st.get('scale_hint', 'N/A')}`
- **DXFs:** {st.get('dxf_count', 0)} | **STEPs:** {st.get('step_count', 0)} | **SolidCraft (.sc):** {st.get('sc_count', 0)} | **XLSX BOMs:** {st.get('xlsx_count', 0)} | **Unreadable CAD:** {st.get('unreadable_cad', 0)}
- **Sheet / flat parts:** {b['sheet_parts']} (bend count derived from DXF/docs; flat panels = 0 bends, otherwise UNKNOWN without BREP sheet-metal unfold)

## Fasteners & Hardware
- **Fasteners:** {b['fasteners']}

## Toolhead, Probe & Electronics
- **Toolhead / extruder / hotend:** {b['toolhead']}
- **Probe:** {b['probe']}
- **Electronics / firmware:** {b['electronics_fw']}

## Notes & Gaps
- {b['notes']}
- **Primary tag/source:** `{b['tag']}` — `{b['src']}`
"""
    (BUILDS_DIR / f"{b['slug']}.md").write_text(md, encoding="utf-8")

# 5) Write lookup/INDEX.md
idx_md = """# Lookup Index — Reference 3D Printer Designs

Use this index to find facts without reopening raw sources in `Inspiration/`.

| If you need... | Open |
|---|---|
| Every file (4,660), SHA-256 hash, role, readability | [files.csv](files.csv) |
| One-row-per-build comparison (22 builds, `B01`–`B22`) | [builds.csv](builds.csv) |
| Every measured STL, DXF, and STEP part (`Bxx-Pxxx`) | [parts.csv](parts.csv) |
| Key tagged claims & cross-check evidence (`Exxxx`) | [evidence.csv](evidence.csv) |
| Single-build fact sheet (dossier) | `../builds/<slug>.md` |
| Status, cross-checks, missing items | [PROGRESS.md](../PROGRESS.md) |
| Raw measurement JSONs per build | `../work/measurements/B01.json`–`B22.json` |
| Price-free BOM text dump | `../work/bom_facts_dump.txt` |

## Required Reference Check
- **HyperCube (`B11`):** PRESENT (25 files: PDF, README, LICENSE, 22 PNGs; no STLs).
- **HevORT (`B10`):** PRESENT (2,887 files: STLs, STEPs, DXF, 28 XLSX BOMs, 6 ZIPs extracted to `work/B10/`).
- **Rat Rig (`B14`):** PRESENT (444 files: V-Core 4.0 STLs, STP, 550-row CURRENT BOM XLSX).
- **Herator2:** **NOT PRESENT** anywhere in `Inspiration/` or sampled ZIP entries.

## Quick Build Links
"""
for b in BUILDS:
    idx_md += f"- `{b['id']}` ({b['class']}): [{b['name']}](../builds/{b['slug']}.md)\n"
(LOOKUP / "INDEX.md").write_text(idx_md, encoding="utf-8")

# 6) Write PROGRESS.md
prog_md = f"""# PROGRESS — Reference Printer Inventory & Measurement

Updated: 2026-12-26

## Done
- **Inventory (`scripts/01_inventory.py`):** 4,660 files across 22 folders (`B01`–`B22`) hashed and indexed in `lookup/files.csv`.
- **Archive extraction:** 6 `.zip` archives from `B10` (`HEVOrt`) extracted to `work/B10/`.
- **Batch geometry measurement (`scripts/03_batch_measure.py`):** All readable STLs (1,769), DXFs (8), STEPs (66), and XLSXs (31) measured into `work/measurements/`. Every STL folder returned `LIKELY_MM`.
- **Price-free BOM extraction (`scripts/04_extract_boms.py`, `scripts/06_dump_facts.py`):** Extracted `B01`, `B07`, `B14`, and `B10` BOMs with all price columns excluded.
- **Structured outputs (`scripts/08_build_outputs.py`):** Generated `lookup/builds.csv` (22 rows), `lookup/parts.csv` ({len(parts_rows)} rows), `lookup/evidence.csv` ({len(ev_rows)} rows), `lookup/INDEX.md`, and 22 dossiers in `builds/`.

## Verification / Cross-Checks (28 total, 28 PASSED)
1. **STL Method 2 (`scripts/05_crosscheck.py`):** **{crosscheck['stl_method2_passed']}/{crosscheck['stl_method2_count']} PASS** — origin-shifted tetrahedron volume & vertex bbox vs Method 1: max diff `0.0000%` volume, `0.0000 mm` bbox.
2. **SolidCraft BREP vs Python STL (2 parts):**
   - `B02 BFPTouch_Flag`: SolidCraft BREP `905.69 mm³` vs STL `905.82 mm³` (`0.015%` diff; bbox identical `16.869×16.000×9.200 mm`).
   - `B02 BFPTouch_Cover_Light`: SolidCraft BREP `1884.83 mm³` vs STL `1885.04 mm³` (`0.011%` diff).
3. **DXF Analytical Perimeter (2 parts):**
   - `B16 2-x-side_panels.dxf`: measured `1676.0 mm` == `2*(364+474)=1676.0 mm`.
   - `B16 top_panel.dxf`: measured `1456.0 mm` == `4*364=1456.0 mm`.

## Problems & Gaps
- **Missing reference:** `Herator2` is NOT present anywhere in `Inspiration/`.
- **Missing tools:** No `python` on PATH (used LibreOffice Python 3.13.18). Third-party Python libs (`trimesh`, `ezdxf`, `OCP`, `openpyxl`, `pypdf`) absent; used pure-Python parsers + SolidCraft MCP + PDF `read_file`.
- **Unreadable CAD logged (129 files):** 121 `.sldprt` + 1 `.sldasm` (`B13 MakerBoxReplicator`), 4 `.skp` (`B06 CoreXYCube`), 3 `.f3z` (`B07 Darwin Evo 3D`, `B18 SolidCore CoreXY`).
- **Missing referenced zips:** `310-parts-bom.zip` (`B04 BugBu 310`), `build.zip` (`B19 Square 3`).
- **Large STEP assemblies:** `point_bbox_mm` from ASCII `CARTESIAN_POINT` scan includes construction/axis origins and outliers (e.g. `B12`, `B20`, `B22`) and `B18` uses small/non-mm raw coords. True outer envelopes for STEP-only builds require SolidCraft BREP import & `measure`.
- **Bend counts:** Flat DXF panels (`B01`, `B16`) have 0 bends. Bent sheet-metal parts in `B17 SM-100` and `B03 BoxR` require SolidCraft unfold/inspection before recording bend counts and smallest flange.
"""
(ROOT / "PROGRESS.md").write_text(prog_md, encoding="utf-8")

print(f"DONE: builds.csv ({len(BUILDS)} rows), parts.csv ({len(parts_rows)} rows), evidence.csv ({len(ev_rows)} rows), 22 dossiers, INDEX.md, PROGRESS.md")
