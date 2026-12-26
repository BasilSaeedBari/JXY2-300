# B02 — BFPTouch

- **Class:** `subsystem` | **Author:** Bruno Porto
- **License:** CC BY 4.0 | **Commercial use:** `yes`
- **Source:** Printables 454827 (PDF)
- **Files indexed:** See [files.csv](../lookup/files.csv) (filter `build=B02`) | **Parts:** See [parts.csv](../lookup/parts.csv) | **Evidence:** See [evidence.csv](../lookup/evidence.csv)

## Geometry & Motion
- **Build volume (mm):** N/A (probe subsystem)
- **Outer envelope (mm):** 24.5x46.5x25.0 (Main M3 nut STL); flag 16.87x16.0x9.2 mm (BREP+STL verified)
- **Frame:** N/A (BLTouch-footprint Z-probe)
- **XY motion / rods / rails:** N/A
- **Pulleys / idlers / shear:** N/A
- **Z axis:** N/A (Z probing trigger)
- **Bed / heater:** N/A (works on any surface)

## Parts Summary (MEASURED)
- **STLs:** 10 total (10 unique hashes), total volume `33.1 cm³`, scale check `LIKELY_MM`
- **DXFs:** 0 | **STEPs:** 8 | **SolidCraft (.sc):** 0 | **XLSX BOMs:** 0 | **Unreadable CAD:** 0
- **Sheet / flat parts:** None (printed + COTS) (bend count derived from DXF/docs; flat panels = 0 bends, otherwise UNKNOWN without BREP sheet-metal unfold)

## Fasteners & Hardware
- **Fasteners:** 2x M3x10 (optical endstop), 1x M3x30 (probe pin), 2x 2x8 self-tapping (servo — FLAG non-M3/M5), cut pen spring

## Toolhead, Probe & Electronics
- **Toolhead / extruder / hotend:** N/A (mounts on toolhead; avoid hotend cooling fan exhaust)
- **Probe:** TowerPro SG90 9g servo + TCST2103 RepRap optical endstop (matte black flag required); external 5V needed on RAMPS
- **Electronics / firmware:** Marlin / Duet RRF / Klipper examples documented in PDF

## Notes & Gaps
- Cross-checked 2 STEP files via SolidCraft BREP vs Python STL parser (<=0.015% vol diff). Grounding frame/motors/bed required against static.
- **Primary tag/source:** `DOCUMENTED+MEASURED` — `Inspiration/BFPTouch/454827-*.pdf; SolidCraft BREP; scripts/03_batch_measure.py`
