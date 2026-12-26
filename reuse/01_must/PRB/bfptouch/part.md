# Reuse Part Sheet — PRB / bfptouch

## PRB-001_bfptouch-main-m3-nut_B02.stp (`R001`, `MUST`)
- **Original path:** `Inspiration/BFPTouch/bfptouch_main_m3_nut.stp`
- **SHA-256 (first 16 hex):** `26264daded08ca19` (verified match on copy)
- **Author:** Bruno Porto
- **URL:** https://www.printables.com/model/454827
- **License:** CC BY 4.0
- **Gates:** G1 License=PASS | G2 Interfaces=PASS (note M3x10/M3x30 OK; servo uses 2x8 self-tapping — CR-004) | G3 Editable=PASS (STEP+STL) | G4 Simplicity=PASS (low part count, no sheet metal equiv)
- **Required changes:** None to body; print flag matte black; external 5V buck per D34
- **Linked REQ:** `REQ-PRB-001;REQ-PRB-002;REQ-PRB-003` | **Linked TST:** `TST-032;TST-033;TST-034`
- **Notes:** SolidCraft BREP verified: 24.50x46.50x23.90 mm, 8659.62 mm3 (0.032% vs STL)

## PRB-002_bfptouch-flag_B02.stp (`R002`, `MUST`)
- **Original path:** `Inspiration/BFPTouch/bfptouch_flag.stp`
- **SHA-256 (first 16 hex):** `e1b9254fae64d594` (verified match on copy)
- **Author:** Bruno Porto
- **URL:** https://www.printables.com/model/454827
- **License:** CC BY 4.0
- **Gates:** G1 License=PASS | G2 Interfaces=PASS (M3x30 probe pin) | G3 Editable=PASS (STEP+STL) | G4 Simplicity=PASS
- **Required changes:** Print in solid matte black filament or paint matte black (D35)
- **Linked REQ:** `REQ-PRB-001;REQ-PRB-004` | **Linked TST:** `TST-032;TST-035`
- **Notes:** SolidCraft BREP verified: 16.87x16.00x9.20 mm, 905.69 mm3 (0.015% vs STL)

## PRB-003_bfptouch-cover-light_B02.stp (`R003`, `MUST`)
- **Original path:** `Inspiration/BFPTouch/bfptouch_cover_light.stp`
- **SHA-256 (first 16 hex):** `8806b8f3ab96fea6` (verified match on copy)
- **Author:** Bruno Porto
- **URL:** https://www.printables.com/model/454827
- **License:** CC BY 4.0
- **Gates:** G1 License=PASS | G2 Interfaces=PASS | G3 Editable=PASS (STEP+STL) | G4 Simplicity=PASS
- **Required changes:** None
- **Linked REQ:** `REQ-PRB-001` | **Linked TST:** `TST-032`
- **Notes:** SolidCraft BREP verified: 25.05x45.10x14.00 mm, 1884.83 mm3 (0.011% vs STL)

## PRB-004_bfptouch-horn-45_B02.stl (`R004`, `MUST`)
- **Original path:** `Inspiration/BFPTouch/BFPTouch_Horn_4.5.stl`
- **SHA-256 (first 16 hex):** `b9a7f028b550e893` (verified match on copy)
- **Author:** Bruno Porto
- **URL:** https://www.printables.com/model/454827
- **License:** CC BY 4.0
- **Gates:** G1 License=PASS | G2 Interfaces=PASS (author notes 4.5 mm ID fits best) | G3 Editable=WARN (STL only) | G4 Simplicity=PASS
- **Required changes:** Test-fit on local SG90 horn spline
- **Linked REQ:** `REQ-PRB-001;REQ-PRB-002` | **Linked TST:** `TST-032;TST-033`
- **Notes:** Filename on disk bfptouch_horn_45.stl (checked)

## PRB-005_bfptouch-assembly_B02.stp (`R005`, `MUST`)
- **Original path:** `Inspiration/BFPTouch/bfptouch.stp`
- **SHA-256 (first 16 hex):** `71d0d6dc1e0cceb7` (verified match on copy)
- **Author:** Bruno Porto
- **URL:** https://www.printables.com/model/454827
- **License:** CC BY 4.0
- **Gates:** G1 License=PASS | G2 Interfaces=PASS | G3 Editable=PASS (STEP) | G4 Simplicity=PASS
- **Required changes:** Reference assembly for mounting clearance & fan exhaust avoidance (D36)
- **Linked REQ:** `REQ-PRB-001;REQ-PRB-005` | **Linked TST:** `TST-032;TST-036`
- **Notes:** Full BFPTouch STEP assembly

