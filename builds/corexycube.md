# B06 — CoreXYCube

- **Class:** `full_printer` | **Author:** tempo502 (+ dnewman BeltedZ)
- **License:** UNKNOWN (LICENSE.txt present, not fully parsed) | **Commercial use:** `UNKNOWN`
- **Source:** Thingiverse 393155 (CoreXY Cube) & 612857 (BeltedZ)
- **Files indexed:** See [files.csv](../lookup/files.csv) (filter `build=B06`) | **Parts:** See [parts.csv](../lookup/parts.csv) | **Evidence:** See [evidence.csv](../lookup/evidence.csv)

## Geometry & Motion
- **Build volume (mm):** 212x178x195 (per README.txt with 340x340x440 frame)
- **Outer envelope (mm):** 340x340x440 (Misumi 2020 frame kit per README.txt)
- **Frame:** 2020 aluminum extrusion (Misumi frame kit); lasercut bottom/electronics panels (SVG in folder)
- **XY motion / rods / rails:** CoreXY linear rods
- **Pulleys / idlers / shear:** BeltedZ README notes 8x25mm shoulder bolts + 698 bearings for idlers
- **Z axis:** Base: cantilevered; BeltedZ subfolder: triple leadscrew + 2 linear rails
- **Bed / heater:** UNKNOWN (HBP wiring passthru noted)

## Parts Summary (MEASURED)
- **STLs:** 35 total (35 unique hashes), total volume `1088.4 cm³`, scale check `LIKELY_MM`
- **DXFs:** 0 | **STEPs:** 0 | **SolidCraft (.sc):** 0 | **XLSX BOMs:** 0 | **Unreadable CAD:** 4
- **Sheet / flat parts:** 9 SVG lasercut files present (bottom board, electronics box); bends=UNKNOWN (bend count derived from DXF/docs; flat panels = 0 bends, otherwise UNKNOWN without BREP sheet-metal unfold)

## Fasteners & Hardware
- **Fasteners:** 8x25mm shoulder bolt noted (FLAG non-M3/M5); full count UNKNOWN

## Toolhead, Probe & Electronics
- **Toolhead / extruder / hotend:** Replicator-style extruder carriage (per README)
- **Probe:** UNKNOWN
- **Electronics / firmware:** Mightyboard clone / Azteeg X3, Sailfish firmware

## Notes & Gaps
- 35 STLs measured (1088.4 cm^3). 4 .skp files logged unreadable. 8 .scad + 1 .py present.
- **Primary tag/source:** `DOCUMENTED+MEASURED` — `Inspiration/CoreXYCube/README.txt & BeltedZ/README.txt; work/measurements/B06.json`
