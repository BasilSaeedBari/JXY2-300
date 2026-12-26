# B18 — SolidCore CoreXY

- **Class:** `full_printer` | **Author:** Shane Hooper
- **License:** CC BY-SA 4.0 | **Commercial use:** `yes`
- **Source:** Printables 221066 (PDF)
- **Files indexed:** See [files.csv](../lookup/files.csv) (filter `build=B18`) | **Parts:** See [parts.csv](../lookup/parts.csv) | **Evidence:** See [evidence.csv](../lookup/evidence.csv)

## Geometry & Motion
- **Build volume (mm):** UNKNOWN (scalable modular design)
- **Outer envelope (mm):** UNKNOWN (STEP point bboxes in inches/small units; need SolidCraft BREP confirm)
- **Frame:** All-metal extrusion scalable frame (motors & idlers inside corners)
- **XY motion / rods / rails:** CoreXY with linear rails (MGN rail clamp to X-carriage); belt tension via slotted motor mounts
- **Pulleys / idlers / shear:** Gusseted idler brackets (top/bottom left & right)
- **Z axis:** Triple independent Z with 3-point kinematic bed leveling (neutral/left/right Z idlers)
- **Bed / heater:** 3-point kinematic bed mount STLs (3-point_bed_leveling_z-axis_bed_mount-1.stl)

## Parts Summary (MEASURED)
- **STLs:** 19 total (19 unique hashes), total volume `1156.4 cm³`, scale check `LIKELY_MM`
- **DXFs:** 0 | **STEPs:** 15 | **SolidCraft (.sc):** 0 | **XLSX BOMs:** 0 | **Unreadable CAD:** 2
- **Sheet / flat parts:** All-metal machined/plate components option + 3D printed option (bend count derived from DXF/docs; flat panels = 0 bends, otherwise UNKNOWN without BREP sheet-metal unfold)

## Fasteners & Hardware
- **Fasteners:** UNKNOWN

## Toolhead, Probe & Electronics
- **Toolhead / extruder / hotend:** Modular X-carriage assembly (future toolchanger intent)
- **Probe:** UNKNOWN
- **Electronics / firmware:** UNKNOWN

## Notes & Gaps
- 19 STLs (1,156.4 cm^3), 15 STEPs, 2 .f3z logged unreadable. Referenced by MASTER_DECISIONS D14 for 3-point kinematic decoupling.
- **Primary tag/source:** `DOCUMENTED+MEASURED` — `Inspiration/SolidCore CoreXY/221066-*.pdf; work/measurements/B18.json`
