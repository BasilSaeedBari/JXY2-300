# Decision Log

Baseline authority: [MASTER_DECISIONS.md](../MASTER_DECISIONS.md) (Rev 2, 2026-12-26, D01–D40).

| Date | ID | Summary | Status |
|---|---|---|---|
| 2026-12-26 | D01–D40 | Project baseline Rev 2 (D17 625ZZ idlers; D22/D23 heated bed deferred to Phase 2). | BASELINE |
| 2026-12-26 | LIC-001 | Proposed project license: **GPL-3.0** (open-source + commercial sale). | PROPOSED |
| 2026-12-26 | PERM-B11 | HyperCube (Tech2C): written permission for full reuse, kept outside workspace (**owner-declared, 2026-12-26**). Attribution to Tech2C kept. | DECLARED |
| 2026-12-26 | PERM-B26 | `cr-hypercube-evolution`: Tech2C portions covered by owner permission (**owner-declared, 2026-12-26**); other authors' additions keep their own license/attribution (unestablished flagged). | DECLARED |
| 2026-12-26 | PERM-B24 | Micro Limit Switch (`B24`): open source, license name TBD at source (**owner-declared, 2026-12-26**). | DECLARED |
| 2026-12-26 | PERM-B25 | RepRap LCD 2004 (`B25`): open source (RepRap project), license name TBD at source (**owner-declared, 2026-12-26**). | DECLARED |
| 2026-12-26 | OWN-ROD | Use **10 mm smooth rods on ALL axes** (X, Y, and Z). | BASELINE |
| 2026-12-26 | OWN-TR8 | **TR8 leadscrews use 2 mm pitch** (note: confirm single-start 2 mm lead vs multi-start for Marlin Z steps/mm). | BASELINE |
| 2026-12-26 | FAB-001 | CRMS 1.6 mm (16 ga), V=12.0 mm, punch R=1.0–1.5 mm, R_in=2.0 mm, min flange 10.0 mm, min hole-to-bend 8.0 mm; **`K = 0.42` working value** (single param; coupon = non-blocking first-article check). | BASELINE |
| 2026-12-26 | CR-001 | HyperCube (`B11`) reclassified reusable (`MOD`) under owner-declared permission. | **CLOSED** |
| 2026-12-26 | CR-002 | Rat Rig (`B14`) kept as layout reference only. | **CLOSED** |
| 2026-12-26 | CR-003 | Herator2 (`D13`) GitHub README found (`Herator2/corexy-3d-printer`); no CAD → design new. | OPEN (plan) |
| 2026-12-26 | CR-004 | BFPTouch 2× 2 mm SG90 servo screws approved as exception to M3/M5. | **CLOSED** |
| 2026-12-26 | CR-005 | Voron Legacy (`B22`) verified GPL-3.0 (`VoronDesign/Voron-Legacy`). | **CLOSED** |
| 2026-12-26 | CR-006 | Microswitch = X/Y/Z homing; BFPTouch = bed probing & ABL mesh. | **CLOSED** |
| 2026-12-26 | OWN-PRD | `REQ-PRD-002`: 20 mm cube, each axis **19.80–20.20 mm**. `REQ-PRD-005`/`006`: no limit (record actuals, no pass/fail). `REQ-PRD-003`: stays `TBD`. | BASELINE |
| 2026-12-26 | OWN-T8  | Leadscrews confirmed **T8 4-start (2 mm pitch)**; Z steps/mm & screw-dependent dims NOT fixed yet. **5×8 mm flexible shaft coupler** connects NEMA 17 5 mm shaft to 8 mm leadscrew. | BASELINE |
| 2026-12-26 | CR-007  | `D18`: 5 mm-bore 20T pulley vs T8 8 mm leadscrew (compares 2nd SKU vs machined ends vs 5 mm stub shafts + couplers). | **OPEN** |
| 2026-12-26 | OWN-ZDR | Z NEMA 17 drives NO screw directly; 20T 5 mm motor pulley -> 1 closed GT2 belt -> 3× 20T 8 mm T8 pulleys. **D18 updated to 2 pulley SKUs**; `5×8 mm` couplers, stub shafts, and `RSK-009` removed. Lead stays `TBD` until measured. `CR-007` **CLOSED**. | BASELINE |
| 2026-12-26 | OWN-R4  | T8 confirmed: **2 mm pitch, 4-start, 8 mm lead** (`Z = 400 steps/mm` @ 1.8° & 1/16; verify motor angle per unit). `REQ-PRD-003` ≤ 1.0 mm. Added `REQ-ZAX-007` (unpowered drop check) & `REQ-FW-004` (keep Z energized while idle). `MASTER_DECISIONS.md` updated to **Rev 3**. | BASELINE |
| 2026-12-26 | OWN-R5  | **Rev 4:** Z drive FIXED (3× T8 triangle, fixed flanges, slotted Z motor mount); 2× 10 mm Z guide rods (skeleton check); `LM10LUU`; Bowden frame MK8 pref / Wade's M8 fallback, V6 1.75 mm; Z homes on BFPTouch (no Z microswitch, always fitted); `310×310` plate; open frame + enclosed elec bay + opt. acrylic mounts; `B11` HyperCube → **`REF`**; PE separate from 12 V GND (glass excluded); Marlin fade macros fixed. | BASELINE |
| 2026-12-26 | OWN-R6  | **Rev 5 (final pre-CAD cleanup):** Owner picks (avail TBD): 12 V 40 W V6 heater, 100k NTC, 4010 fan, 5015 blower. M3/M5 = own joints only (bought-part hardware exempt). XY joiner plates = 1.6 mm CRMS to start (joiner prototype confirms). `D30` = outside the electronics bay. Step-angle check for ALL motors (X/Y/Z/E). `REQ-XYG-004b` -> `ZAX` (ID kept). `REQ-FRM-006` superseded by `REQ-PRD-007`. `TST-056` restored. `IF-010`–`IF-018` added. `R038` Voron license registered. | BASELINE |
| 2026-12-26 | OWN-R7  | **Rev 6 (skeleton review):** `D12` RESTORED: all 3 T8 nut mounts float sideways (XY) / rigid vertically (Z), Z rod holders & deck screw holes slotted for assembly alignment (Z-belt tensioning stays on Z motor mount), T8 screw tops stay free (`REQ-ZAX-008` / `TST-065`). `D14` linked to `D12`. `IF-003` logged as ACCEPTED v1 limitation (unprobed `+X` strip = `\|BFP_X_OFF\|`, target `≤ 25 mm`). Uncut `400 mm` T8 leadscrews verified for full 300 mm Z. Provisional X/Y/Z rod parallelism tolerances added (`IF-002`/`017`/`018`). | BASELINE |
| 2026-12-27 | OWN-R8  | **Rev 7 (skeleton APPROVED as working baseline):** Frame Option B ADOPTED w/ conditions (closed top perimeter ring + front lower elec bay wall = torsionally closed box; front top cross member carries Y-rod front ends & front idler pairs; 2-edge C-bends + tab-and-slot only, no 4-edge box flanges; stiffness ratio estimate excluded from TSTs). Z motor slot = `±15 mm` (`Z_MOT_Y = -103..-133`). `PROV_BFP_X_OFF = -25 mm` target kept; `1.6 mm` BFP-to-heatsink gap flagged for `TOOL`. Open items logged (`RSK-009`–`011`): T8 upward-lift (no lower collar), `KFL08` real height measurement, unpowered bed drop. | BASELINE |
| 2026-12-27 | OWN-R9  | **Belt interfacing requirement (`REQ-XYG-007` / `TST-066`):** All CoreXY and Z belts shall be true 0-DOF tangent-and-arc paths on exact pitch/effective circles (`20T` PD `12.7324 mm` / `R_p = 6.3662 mm`; smooth `625ZZ` `R_i = 8.6900 mm` = `8.0 + 1.38/2`), with toothed-side engagement verified on every 20T drive pulley, real belt entry/exit openings (`≥ 1.5 mm` belt-to-edge clearance over full travel), zero rectangular/"link" placeholder belt bodies, and automated verification via `scripts/19_check_belt_tangency.py`. | BASELINE |
