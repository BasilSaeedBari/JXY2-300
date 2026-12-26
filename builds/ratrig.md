# B14 — RatRig

- **Class:** `full_printer` | **Author:** Rat Rig
- **License:** CC BY-NC-SA 4.0 (README.md) | **Commercial use:** `no`
- **Source:** RatRig PrintedParts repo + V-Core 4.0 BOM
- **Files indexed:** See [files.csv](../lookup/files.csv) (filter `build=B14`) | **Parts:** See [parts.csv](../lookup/parts.csv) | **Evidence:** See [evidence.csv](../lookup/evidence.csv)

## Geometry & Motion
- **Build volume (mm):** 300x300x300 (VC4.0 300 variant; 400 & 500 also in BOM)
- **Outer envelope (mm):** UNKNOWN (3030 frame lengths: 440, 475, 540, 750 mm per BOM)
- **Frame:** 3030 T-slot milled extrusion (3x440, 4x475, 2x475-2xM8, 5x540, 2x750, 2x750-3xM4) + 3060 (540mm) + 2020 V-slot (525mm) + front/rear base plates
- **XY motion / rods / rails:** MGN12 linear rails (2x400mm Y, 1x475mm X with 2x MGN12C), CoreXY
- **Pulleys / idlers / shear:** UNKNOWN (beyond row 120 of BOM — see full XLSX)
- **Z axis:** Triple TR8x4 leadscrews (375mm) + 3x HG15 400mm linear rails (LHGH15CA)
- **Bed / heater:** VC4.0 300 Bed Module (220V & 110V variants in BOM)

## Parts Summary (MEASURED)
- **STLs:** 424 total (417 unique hashes), total volume `9878.2 cm³`, scale check `LIKELY_MM`
- **DXFs:** 0 | **STEPs:** 1 | **SolidCraft (.sc):** 0 | **XLSX BOMs:** 1 | **Unreadable CAD:** 0
- **Sheet / flat parts:** Front & Rear base plates (HW3918PC, HW3919PC) + Pack E Plates (bend count derived from DXF/docs; flat panels = 0 bends, otherwise UNKNOWN without BREP sheet-metal unfold)

## Fasteners & Hardware
- **Fasteners:** M2.5, M3 (113 heatsets, many SHCS/BHCS), M4 (SHCS/heatsets) — FLAG M2.5/M4; full counts in XLSX

## Toolhead, Probe & Electronics
- **Toolhead / extruder / hotend:** Rat Rig V-Core 4.0 toolhead (STLs in repo)
- **Probe:** UNKNOWN (beyond sampled rows)
- **Electronics / firmware:** UNKNOWN (beyond sampled rows)

## Notes & Gaps
- 424 STLs (417 unique, 9,878.2 cm^3) + 120.5 MB STP + 550-row CURRENT BOM XLSX.
- **Primary tag/source:** `DOCUMENTED+MEASURED` — `Inspiration/RatRig/PUBLIC BOM - Rat Rig V-Core 4.0.xlsx & README.md; work/measurements/B14.json`
