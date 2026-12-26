# B07 — Darwin Evo 3D

- **Class:** `full_printer` | **Author:** Adam - Vector 3D
- **License:** GPL-3.0 | **Commercial use:** `yes`
- **Source:** Printables 685181 (PDF)
- **Files indexed:** See [files.csv](../lookup/files.csv) (filter `build=B07`) | **Parts:** See [parts.csv](../lookup/parts.csv) | **Evidence:** See [evidence.csv](../lookup/evidence.csv)

## Geometry & Motion
- **Build volume (mm):** 295x245x180
- **Outer envelope (mm):** UNKNOWN (threaded rod frame ~610x660mm per BOM; STEP 107 MB truncated scan)
- **Frame:** 8mm hardened steel rods (12x500mm, 2x520mm, 1x472mm, 2x70mm) + M8 threaded rods (8x610mm, 2x660mm, 1x280mm) + printed corner blocks
- **XY motion / rods / rails:** 8mm smooth rods, 6x LM8LUU, 2x graphite brass bush 8x12x15, 2GT 6mm belt (4.6m)
- **Pulleys / idlers / shear:** 3x 20T 5mm-bore + 2x 20T 8mm-bore pulleys; 6x F688ZZ, 2x F695-2RS, 4x F8-16M thrust, 2x MR85ZZ
- **Z axis:** Quad TR8x8 leadscrews (4x281mm), 4x LDO-42STH48-2504AC motors, 4x POM nuts, 4x Oldham couplers, 4x 5x8 couplers
- **Bed / heater:** 305x305mm Voron 300 plate + 600W mains silicone heater + 9mm plywood mounting plate + magnetic PEI

## Parts Summary (MEASURED)
- **STLs:** 93 total (91 unique hashes), total volume `1519.6 cm³`, scale check `LIKELY_MM`
- **DXFs:** 0 | **STEPs:** 1 | **SolidCraft (.sc):** 0 | **XLSX BOMs:** 1 | **Unreadable CAD:** 1
- **Sheet / flat parts:** 1x 9mm plywood bed mounting plate (bespoke); 0 bent metal parts in BOM (bend count derived from DXF/docs; flat panels = 0 bends, otherwise UNKNOWN without BREP sheet-metal unfold)

## Fasteners & Hardware
- **Fasteners:** M2 (8 pcs), M3 (~350+ SHCS/FHCS + 228 heatsets), M4 (18 + 12 grub + 8 heatsets), M5 (58 + 29 nyloc + 39 washer + 16 heatsets), M8 (44 nut + 40 washer + 4 SHCS) — FLAG M2/M4/M8

## Toolhead, Probe & Electronics
- **Toolhead / extruder / hotend:** Voron Stealthburner + Clockwork 2 (Bondtech BMG kit) + E3D Revo Voron 24V
- **Probe:** Inductive PINDA probe
- **Electronics / firmware:** BTT Octopus Max EZ + 7x TMC2209 + Raspberry Pi 4B + BTT HDMI7 + U2C V2.1 + EBB SB2209 CAN + Knomi + Meanwell RSP-320-24 + Omron SSR; Klipper

## Notes & Gaps
- 93 STLs (91 unique, 1519.6 cm^3) measured; 1 .f3z logged unreadable. BOM price columns excluded.
- **Primary tag/source:** `DOCUMENTED+MEASURED` — `Inspiration/Darwin Evo 3D/685181-*.pdf & RepRap Darwin Evo Public BOM.xlsx; work/measurements/B07.json`
