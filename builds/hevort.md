# B10 — HEVOrt

- **Class:** `full_printer` | **Author:** HevORT Project (MirageC / contributors)
- **License:** GPL-3.0 (LICENSE.md present) | **Commercial use:** `yes`
- **Source:** docs.hevort.com (README.md)
- **Files indexed:** See [files.csv](../lookup/files.csv) (filter `build=B10`) | **Parts:** See [parts.csv](../lookup/parts.csv) | **Evidence:** See [evidence.csv](../lookup/evidence.csv)

## Geometry & Motion
- **Build volume (mm):** Configurable (multiple XY/Z/frame variants in 28 BOM xlsx files)
- **Outer envelope (mm):** UNKNOWN (multi-variant modular system; 3030 frame)
- **Frame:** 3030 T-slot aluminum extrusion (M6 T-slot nuts, M6x12 BHCS, internal L-joints, double corner brackets)
- **XY motion / rods / rails:** Multiple options: XY_STD (MGN12C/H on 2020 X-track), XY_HD9/10/12, XYHT, CFx tube options; GT2 6mm belts
- **Pulleys / idlers / shear:** XY_STD: MR115ZZ bearings, GT2 20T 3mm/5mm bore pulleys & idlers
- **Z axis:** ZR V2 / V2.5 / V2.6 / V2.8: triple SFU1204-450 ballscrews, 3x NEMA17 60mm, MGN12H 150mm guides, WobbleX WS12 or printed wobble rings (kinematic)
- **Bed / heater:** 110V or 220V AC silicone heater pad + SSR-25-DA + heatsink + TCO 250VAC 10A 192C thermal cutoff

## Parts Summary (MEASURED)
- **STLs:** 373 total (353 unique hashes), total volume `16470.6 cm³`, scale check `LIKELY_MM`
- **DXFs:** 1 | **STEPs:** 24 | **SolidCraft (.sc):** 0 | **XLSX BOMs:** 28 | **Unreadable CAD:** 0
- **Sheet / flat parts:** HevORT_Logo.dxf (22.6x22.6mm, cut 287.96mm, 3 circles); AcidBee enclosure BOM separate (bend count derived from DXF/docs; flat panels = 0 bends, otherwise UNKNOWN without BREP sheet-metal unfold)

## Fasteners & Hardware
- **Fasteners:** M3, M4, M5, M6, M8 across BOM_Frame/XY_STD/ZR_V2.6 — FLAG M4/M6/M8

## Toolhead, Probe & Electronics
- **Toolhead / extruder / hotend:** HDx VezPrintHead (metal/printed options), Goliath/Rapido/Mosquito, Orbiter/Sherpa/Vz-Hextrudort
- **Probe:** BLTouch / Optical endstops (BOM_Electronics); Beacon / QD probes (BOM_HDx)
- **Electronics / firmware:** Duet2+Duex5, Duet3 6HC, or Fysetc S6 Spider V1.1 + RPi4; 24V 350W PSU; Klipper/RRF

## Notes & Gaps
- 2,887 files total (mostly docs/images). 373 STLs (353 unique, 16,470.6 cm^3), 24 STEPs, 28 XLSXs, 6 ZIPs extracted to work/B10/.
- **Primary tag/source:** `DOCUMENTED+MEASURED` — `Inspiration/HEVOrt/bom/*.xlsx & README.md; work/measurements/B10.json`
