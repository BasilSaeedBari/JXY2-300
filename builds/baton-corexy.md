# B01 — BatonCoreXY

- **Class:** `full_printer` | **Author:** Faraz Khan
- **License:** CC BY 4.0 | **Commercial use:** `yes`
- **Source:** Printables 591215 (PDF)
- **Files indexed:** See [files.csv](../lookup/files.csv) (filter `build=B01`) | **Parts:** See [parts.csv](../lookup/parts.csv) | **Evidence:** See [evidence.csv](../lookup/evidence.csv)

## Geometry & Motion
- **Build volume (mm):** 220x180x150 (MK1 upgrade sheet: 220x200x200)
- **Outer envelope (mm):** UNKNOWN (STEP 117/138 MB truncated scan; 2020 frame 300x300x400 mm per BOM)
- **Frame:** 2020 T-slot extrusion: 8x300mm, 4x400mm, 24x corner brackets; 6x 5mm enclosure panels (314x374 x4, 314x314 x2)
- **XY motion / rods / rails:** 8mm linear rods (2x300mm Y, 2x320mm X), polymer LM8LUU (4x); CoreXY GT2 6mm belt (4m)
- **Pulleys / idlers / shear:** 2x 20T 5mm-bore pulley, 16x F695 bearings; shear UNKNOWN (STEP not BREP-inspected)
- **Z axis:** Dual T8x8 leadscrews (200mm), 2x NEMA17, 4x 8mmx250mm rods, 4x LM8LUU, 2x 5x8 couplers
- **Bed / heater:** 230x185mm 5mm glass bed (later aluminum), 200x150mm silicone pad, 4x bed springs; MK1: 220x220mm MK3 24V + magnetic PEI

## Parts Summary (MEASURED)
- **STLs:** 0 total (0 unique hashes), total volume `0.0 cm³`, scale check `UNKNOWN`
- **DXFs:** 0 | **STEPs:** 2 | **SolidCraft (.sc):** 0 | **XLSX BOMs:** 1 | **Unreadable CAD:** 0
- **Sheet / flat parts:** 6x 5mm enclosure panels (314x374 x4, 314x314 x2); bends=0 (flat panels) (bend count derived from DXF/docs; flat panels = 0 bends, otherwise UNKNOWN without BREP sheet-metal unfold)

## Fasteners & Hardware
- **Fasteners:** M5 (8/10/16/20mm), M3 (6/8/10/12/16/20/40mm + heatsets), M2.5 (6/40mm + heatsets — FLAG non-M3/M5), M2 (MK1 probe)

## Toolhead, Probe & Electronics
- **Toolhead / extruder / hotend:** Rapid Burner v7 + Sherpa Micro / BMG clone + CHC Pro Volcano 115W
- **Probe:** UNKNOWN (base); MK1 sheet: ZeroClick/Klicky (Omron D2F)
- **Electronics / firmware:** BTT SKR Pico + Orange Pi Zero 2W, 24V 15A PSU, Klipper (MK1: EBB36 + U2C 2.1 CAN)

## Notes & Gaps
- No STLs in folder; 2 large STEP assemblies (117 MB, 138 MB) + XLSX BOM (price columns excluded).
- **Primary tag/source:** `DOCUMENTED` — `Inspiration/BatonCoreXY/591215-*.pdf & Baton CoreXY.xlsx`
