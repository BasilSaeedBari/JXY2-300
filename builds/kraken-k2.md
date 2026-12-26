# B12 — Kraken-K2

- **Class:** `full_printer` | **Author:** Ijen23
- **License:** CC BY 4.0 | **Commercial use:** `yes`
- **Source:** Printables 828095 (PDF)
- **Files indexed:** See [files.csv](../lookup/files.csv) (filter `build=B12`) | **Parts:** See [parts.csv](../lookup/parts.csv) | **Evidence:** See [evidence.csv](../lookup/evidence.csv)

## Geometry & Motion
- **Build volume (mm):** 300x300x300 (PDF says '300cm^3' — likely typo for 300mm cube)
- **Outer envelope (mm):** UNKNOWN (STEP pt_bbox has outlier 200003.58 on Y; requires BREP measure in SolidCraft)
- **Frame:** Custom CoreXY frame (Frame (1) in STEP; material UNKNOWN without BREP inspection)
- **XY motion / rods / rails:** Smooth rods + LM10LUU bearings (present in STEP product list)
- **Pulleys / idlers / shear:** UNKNOWN
- **Z axis:** UNKNOWN
- **Bed / heater:** UNKNOWN

## Parts Summary (MEASURED)
- **STLs:** 0 total (0 unique hashes), total volume `0.0 cm³`, scale check `UNKNOWN`
- **DXFs:** 0 | **STEPs:** 1 | **SolidCraft (.sc):** 0 | **XLSX BOMs:** 0 | **Unreadable CAD:** 0
- **Sheet / flat parts:** UNKNOWN (backplate present in STEP products) (bend count derived from DXF/docs; flat panels = 0 bends, otherwise UNKNOWN without BREP sheet-metal unfold)

## Fasteners & Hardware
- **Fasteners:** M3X16 pan head screws & washers seen in STEP product list; full count UNKNOWN

## Toolhead, Probe & Electronics
- **Toolhead / extruder / hotend:** V6-style hotend + 40x40x10 axial + 50x15 radial blower (per STEP product names)
- **Probe:** Inductive probe (per STEP product name)
- **Electronics / firmware:** Initially Marlin, now Klipper (per PDF)

## Notes & Gaps
- Only 2 files: PDF + 62.2 MB STEP (210 unique products). Low-cost reused parts.
- **Primary tag/source:** `DOCUMENTED+MEASURED` — `Inspiration/Kraken-K2/828095-*.pdf; work/step_details.txt`
