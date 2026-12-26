# B16 — SimpleCore

- **Class:** `full_printer` | **Author:** Rolohaun Design (updated by Chaz)
- **License:** CC BY-NC-SA 4.0 | **Commercial use:** `no`
- **Source:** Printables 1473500 (PDF)
- **Files indexed:** See [files.csv](../lookup/files.csv) (filter `build=B16`) | **Parts:** See [parts.csv](../lookup/parts.csv) | **Evidence:** See [evidence.csv](../lookup/evidence.csv)

## Geometry & Motion
- **Build volume (mm):** 215x220x220 (scalable in 50mm increments)
- **Outer envelope (mm):** 364x364x474 (from DXF enclosure panels)
- **Frame:** Aluminum extrusion frame (corner/blind joint tools 138/149mm); easily enclosed with 5 flat panels
- **XY motion / rods / rails:** MGN12C linear rails all around, CoreXY; 5mm pins for gantry bearings (double shear)
- **Pulleys / idlers / shear:** All gantry bearings ride on 5mm pins; optional double-shear motor mount STEP
- **Z axis:** Triple Z geared belt-driven bed system (2x rear/right + 1x front-left geared Z motor mounts, 3x tensioners)
- **Bed / heater:** Ender-3 or K1 bed attachment mounts

## Parts Summary (MEASURED)
- **STLs:** 59 total (59 unique hashes), total volume `1130.0 cm³`, scale check `LIKELY_MM`
- **DXFs:** 5 | **STEPs:** 2 | **SolidCraft (.sc):** 0 | **XLSX BOMs:** 0 | **Unreadable CAD:** 0
- **Sheet / flat parts:** 5 flat panel DXFs: 2x side (364x474mm), front (364x474mm, 10 circles), rear (364x474mm, 3 circles), bottom (363.6x363.6mm, 1 circle), top (364x364mm); bends=0 (bend count derived from DXF/docs; flat panels = 0 bends, otherwise UNKNOWN without BREP sheet-metal unfold)

## Fasteners & Hardware
- **Fasteners:** M6 old foot variant noted; heatsets used on Z tensioners; full count UNKNOWN

## Toolhead, Probe & Electronics
- **Toolhead / extruder / hotend:** Modified EVA3 carriage + A4T cowl + Sherpa Mini/HGX spacer
- **Probe:** Beacon mount (bottom-mount-with-beacon-mounting.stl)
- **Electronics / firmware:** MKS Monster / Meanwell LRS-200 referenced; firmware UNKNOWN

## Notes & Gaps
- 59 STLs (1,130.0 cm^3), 5 DXFs (exact perimeters verified), 2 STEPs (111.8 MB full assembly truncated scan).
- **Primary tag/source:** `DOCUMENTED+MEASURED` — `Inspiration/SimpleCore/1473500-*.pdf; work/measurements/B16.json`
