# CAD Handoff — JXY2-300 (Locally Viable 300³ CoreXY Printer, Pakistan)

Updated: 2026-12-26. **No CAD exists yet.** Read the linked source files instead of relying on memory.

## 1. Goal, Hard Limits & Priorities
- **Goal:** Open-source, commercially sellable **300 × 300 × 300 mm** CoreXY 3D printer built locally in Pakistan (`D01`–`D03`, `D39`–`D40`). Proposed project license: **GPL-3.0** (`LIC-001`, proposed).
- **Hard limits:**
  - Usable print area: **300 × 300 × 300 mm** (`D03`, `REQ-FRM-002a/b/c`, `REQ-PRD-001`) on a **310 × 310 mm** build plate (`D21`).
  - Selling price: fixed **PKR 75,000** (`D39`). Max unit build cost: **PKR 50,000** (`D40`, `REQ-PRD-007`; target PKR 42–45k; PKR 25k margin). **Do not add prices to engineering CSVs.**
  - Dimensional accuracy: 20 mm cube, each axis **19.80–20.20 mm** (`REQ-PRD-002`).
  - Frame squareness: diagonal diff **≤ 1.0 mm** per face (`X-Y`, `X-Z`, `Y-Z`) (`REQ-PRD-003`).
- **Priority order:** (1) easy assembly → (2) cheap / locally sourced → (3) bent sheet metal (no 2020 extrusion) → (4) few parts → (5) reuse before designing new (`buy → ASIS → MOD → new`).

## 2. Reading Order & Precedence
**Precedence if documents disagree:** **Owner's latest instruction > [MASTER_DECISIONS.md](MASTER_DECISIONS.md) (Rev 5) > [sepm/requirements.csv](sepm/requirements.csv) > everything else.**

Open first:
1. [MASTER_DECISIONS.md](MASTER_DECISIONS.md) (Rev 5, `D01`–`D40`)
2. [sepm/fab_constraints.md](sepm/fab_constraints.md) (vendor CRMS sheet-metal limits & working `K`)
3. [sepm/requirements.csv](sepm/requirements.csv) (`64` rows; `62` Phase 1, `2` Phase 2; `REQ-FRM-006` superseded by `REQ-PRD-007`)
4. [sepm/interfaces.csv](sepm/interfaces.csv) (`IF-001`–`IF-018`)
5. [tests/acceptance.md](tests/acceptance.md) (`TST-001`–`TST-064`, all `NOT RUN` except `TST-052` superseded)
6. [reuse/reuse_register.csv](reuse/reuse_register.csv) & [sepm/ATTRIBUTIONS.md](sepm/ATTRIBUTIONS.md)
7. [sepm/make_buy.csv](sepm/make_buy.csv), [sepm/traceability.csv](sepm/traceability.csv), [sepm/risks.csv](sepm/risks.csv), [sepm/decision_log.md](sepm/decision_log.md), [sepm/changes/](sepm/changes/)
8. [lookup/INDEX.md](lookup/INDEX.md) (only if inspecting reference builds in `builds/` or `Inspiration/`)

## 3. Current State
- **Done:** Reference inventory (`4,864` files in `lookup/files.csv`), measurements (`lookup/builds.csv`, `lookup/parts.csv`), SEPM baseline (Rev 5), reuse copies (`22` tracked files, SHA-256 verified), baseline checker passing (**0 failures**).
- **Not done:** **0 files in `cad/`**, **0 files in `release/`**. No drawings, DXFs, STLs, wiring diagram, Marlin config, or BOM quantities generated yet.
- **Tests:** Every test in [tests/acceptance.md](tests/acceptance.md) is **`NOT RUN`** (`TST-052` is `SUPERSEDED` by `TST-059`).
- **Change requests:** `CR-001`, `CR-002`, `CR-004`, `CR-005`, `CR-006`, `CR-007` **CLOSED**. Only **`CR-003`** (Herator2 concept-only, no local CAD → new design) remains **OPEN** as a plan.

## 4. Architecture Summary (One Page)
- **Frame (`FRM`, `D04`, `D06`, `D30`):** Open static frame + **enclosed electronics bay**, fiber-cut/air-bent **1.6 mm CRMS** sheet metal. Mounting points for optional outer acrylic panels (printer must work without them). Angled front bezel with laser-cut LCD 2004, encoder, buzzer, and reset apertures. Mega USB-B accessible **outside the electronics bay**.
- **XY Gantry (`XYG`, `D01`, `D07`, `D08`, `D10`, `D17`, `D18`):** CoreXY drawn from scratch. **10 mm smooth rods** + `LM10LUU` bearings on X & Y. Flat-plate hybrid XY joiners: PETG/ABS/ASA printed blocks sandwiched between flat unbent **1.6 mm CRMS** plates (to start; confirm by joiner prototype). All XY idlers in **double shear**, each using **one** non-flanged `625ZZ` (`5×16×5 mm`) on M5 bolt with plain (~10 mm OD) + large (≥18 mm OD) M5 washer per side (printed flange disc fallback). Drive pulleys: **`20T GT2 5 mm bore`**.
- **Toolhead & Extruder (`TOOL`/`EXT`, `D09`, `D19`, `D20`):** 100% 3D-printed X-carriage & toolhead. **V6 hotend (`1.75 mm`)**. **Bowden**, frame-mounted extruder (prefer bought MK8-type kit, avail TBD; fallback Wade's geared w/ approved M8 hobbed bolt).
- **Z Axis (`ZAX`, `D05`, `D10`–`D13`, `D18`):** Bent 1.6 mm CRMS bed carriage & static rod holders. **FIXED triple-leadscrew triangle** (2 front corners, 1 rear centre): 3× **T8 (2 mm pitch, 4-start, 8 mm lead)**, `20T GT2 8 mm-bore` pulleys. **One NEMA 17 under the deck** (`20T 5 mm-bore`) drives **no** screw directly; **one closed-loop GT2 belt** drives all three screws. Flange holes on bottom deck are **FIXED** (2 screws each); **tensioning slots on the Z motor mount**. **Two 10 mm Z guide rods** separate from screws (`LM10LUU`) — verify in skeleton! Bottom bearings carry axial bed + radial belt load (`KFL08` candidate, avail TBD).
- **Bed (`BED`, `D14`, `D21`–`D23`):** **310 × 310 mm** glass or aluminum plate (`300 × 300` usable), 3-point kinematic decoupling. **Phase 1 = cold bed.** Phase 2 (`D22`/`D23`) = 220 V AC silicone/nichrome heater via SSR/relay (reserve space, mounting, wiring path now).
- **Probe, Endstops & Grounding (`PRB`/`ELEC`, `D31`–`D36`):** **X & Y homing:** mechanical micro limit switches on 10 mm rod-clamp mounts. **No Z microswitch** — **always-fitted BFPTouch** handles `Z-min` homing, probing, and ABL. SG90 powered by dedicated **5 V buck** from 12 V SMPS (common 12 V GND). Matte black flag; clear of hotend fan exhaust. **Mains PE** (frame, metallic bed support, motor chassis) kept **separate** from **12 V DC return (GND)**; **exclude glass** from continuity tests.
- **Electronics, UI & FW (`ELEC`/`UI`/`FW`, `D16`, `D24`–`D31`, `D37`–`D38`):** 12 V 10–15 A SMPS, Arduino Mega 2560 + RAMPS 1.4/1.6 (D1 installed), A4988 at 1/16, 2004 LCD + full-size SD + rotary encoder + reset/e-stop. Lean Marlin 2.x: `Z = 400 steps/mm` (verify step angle for all X/Y/Z/E motors), `DISABLE_INACTIVE_Z false`, `AUTO_BED_LEVELING_BILINEAR`, `ENABLE_LEVELING_FADE_HEIGHT` + `DEFAULT_LEVELING_FADE_HEIGHT 10.0`.
- **Fasteners (`D15`):** M3/M5 on **our own joints**; bought-part hardware exempt. Approved exceptions: BFPTouch 2× `2×8 mm` SG90 screws (`CR-004`); M8 hobbed bolt only if Wade's fallback used.

## 5. Values Matrix (Separate Lists)
### Confirmed Values
- **Shop bend limits ([sepm/fab_constraints.md](sepm/fab_constraints.md)):** CRMS **`1.6 mm` (16 ga)**, 90° air bend, `V = 12.0 mm`, punch `R = 1.0–1.5 mm`, **`SHOP_R_IN = 2.0 mm`**, **`SHOP_MIN_FLANGE = 10.0 mm`** (OML datum), **`SHOP_MIN_HOLE_TO_BEND = 8.0 mm`** (edge-to-inside-tangent datum).
- **Rods / Screws / Pulleys / Idlers:** 10 mm smooth rods (X, Y, Z); `T8` 2 mm pitch, 4-start, 8 mm lead (`Z = 400 steps/mm` @ 1.8°, 1/16, 1:1); two 20T GT2 pulley SKUs (`5 mm` & `8 mm` bore); `625ZZ` (`5×16×5 mm`) + M5 plain (~10 mm) + large (≥18 mm) washers.
- **Build plate / Usable area:** `310 × 310 mm` plate, `300 × 300 × 300 mm` usable.
- **BREP-measured COTS (`SolidCraft`):**
  - `BFPTouch` (`B02`): main `24.50 × 46.50 × 23.90 mm`, flag `16.87 × 16.00 × 9.20 mm`, cover `25.05 × 45.10 × 14.00 mm`.
  - `NEMA 17` (`B08`): faceplate `42.00 × 42.00 mm`, body `40.00 mm`.
  - `Micro Limit Switch` (`B24`): body `12.90 × 6.60 × 5.90 mm` (pins to `Y=-6.24`, lever to `Y=+7.84`).
  - `RepRap LCD 2004` (`B25`, from PCB lower-left): PCB `150.00 × 55.00 mm` (depth `36.30 mm`), holes `144.50 × 49.50 mm` pitch, window **`98.00 × 40.50 mm`** at `(+13.30, +1.80)`, buzzer **`Ø13.00`** at `(136.20, 44.50)`, encoder **`Ø7.50`** at `(137.30, 26.25)`, reset **`Ø7.00`** at `(136.70, 8.20)`.

### Owner Picks (Unverified Availability)
- `12 V 40 W` V6 heater cartridge, `100k NTC` thermistor, `4010` hotend fan (12 V), `5015` part-cooling blower (12 V) (`D20`).
- Bought `MK8-type` Bowden extruder kit (`D19`).
- `KFL08` flange pillow block bottom Z bearings (`D11`).

### Provisional Values
- **`SHOP_K_FACTOR = 0.42`** (single parametric constant; `BA = 4.197 mm`, `BD = 3.003 mm` at 90°). Non-blocking first-article check during build (`REQ-FAB-001` / `TST-060`).
- **XY joiner flat steel plates = `1.6 mm CRMS`** to start; confirm by joiner prototype (`D07`).

### Key TBDs (with Closing Phase)
- `IF-001`/`IF-017`/`IF-018`: Frame/rod/motor mount coords (`CAD FRM/XYG/ZAX skeleton`).
- `IF-002`: X/Y rod spacing & `LM10LUU` travel check (`CAD XYG skeleton`).
- `IF-003`: BFPTouch `X/Y/Z` probe offset (`CAD TOOL`).
- `IF-004`/`IF-005`/`IF-016`: Z closed belt length, pulley wrap, teeth-in-mesh, tension slot travel, tripod spacing (`CAD ZAX skeleton`).
- `IF-010`/`IF-011`/`IF-012`/`IF-013`/`IF-014`/`IF-015`: Extruder mount, PTFE path, electronics bay cutouts, X/Y switch triggers, optional acrylic holes, toolhead harness (`CAD EXT/FRM/ELEC/TOOL/XYG`).
- `REQ-ZAX-007`: Unpowered bed-drop pass limit (`owner / Phase 1 prototype test`).
- `REQ-PRD-005`/`006`: No limit — record actual assembly hours & unique custom part count.
- Motor step angle (`1.8°` vs `0.9°`) verified per unit for **X, Y, Z, E** (`D16`).
- `LIC-001`: Proposed GPL-3.0 (owner sign-off).

## 6. Reuse Summary ([reuse/reuse_register.csv](reuse/reuse_register.csv))
- **MUST (5 files, `reuse/01_must/PRB/bfptouch/`):** `B02` BFPTouch (`R001`–`R005`), **CC BY 4.0** (attribution; commercial/mod OK).
- **ASIS (2 files, `reuse/02_as_is/`):**
  - `ELEC/micro-limit-switch/ELEC-005_micro-limit-switch_B24.step` (`R035`) — open source, license name TBD (**owner-declared, 2026-12-26**).
  - `UI/reprap-lcd-2004/UI-002_reprap-lcd-2004-assembly_B25.sc` (`R036`) — RepRap open source, license name TBD (**owner-declared, 2026-12-26**).
- **MOD (6 files, `reuse/03_modify/`):**
  - `BED/kinematic-bed-mount/BED-001_solidcore-3pt-mount_B18.stl` (`R006`), **CC BY-SA 4.0** (attribution + Share-Alike).
  - `TOOL/plate42-quick-swap/TOOL-001_plate42-blank_B09.step` (`R007`), **CC BY-SA 4.0** (attribution + Share-Alike).
  - `TOOL/e3dv6-mount/TOOL-002/003_*.stl` (`R008`–`R009`), **CC0 / Public Domain**.
  - `ELEC/microswitch-rod-endstop/ELEC-003/004_*.stl` (`R033`–`R034`), **CC BY** (**X & Y homing only**).
- **REF (13 rows; never copy into product):** Includes **`HyperCube` (`B11`, `R010`, `reuse/04_reference/XYG/hypercube/`) — REF ONLY, do not copy or trace**; `cr-hypercube-evolution` (`B26`, `R037`), `Rat Rig V-Core 4.0` (`B14`, `R018`, CC BY-NC-SA 4.0 layout only), `Voron Legacy` (`B22`, `R020` + `R038` GPL-3.0 license file), `HevORT` (`B10`, `R019`, GPL-3.0), `Triple Z Ender 5 S1` (`B21`, `R011`, CC BY-NC 4.0), and `Extras` COTS dummies (`B08`, `R012`–`R017`, UNKNOWN license).
- **REJECT (12 rows):** Register-only (`R021`–`R032`).

## 7. Traps Already Hit
1. **"Two" means Z guide rods only** — the **three T8 leadscrews in a triangle** (2 front corners, 1 rear centre) are **FIXED**.
2. **No Z microswitch** — Z homes on **BFPTouch (`Z-min`)**; microswitches are **X & Y only**.
3. **`625ZZ` idlers are non-flanged** — washer stack on each side (plain ~10 mm + large ≥18 mm OD) forms the flanges; test 1 stack before batch cut.
4. **Two pulley bores** — `20T 5 mm` (X, Y, Z motors) and `20T 8 mm` (3× T8 screws). **No `5×8` couplers or stub shafts.**
5. **T8 screws are 4-start, 8 mm lead** (2 mm pitch) → `400 steps/mm` at 1.8°, 1/16, 1:1. Verify step angle per motor.
6. **Leadscrew flanges are FIXED** — tensioning slots go on the **Z motor mount**, not the flanges or Z nuts.
7. **Marlin fade macros:** `ENABLE_LEVELING_FADE_HEIGHT` + `DEFAULT_LEVELING_FADE_HEIGHT 10.0` (not `Z_ENABLE_FADE_HEIGHT`).

## 8. CAD Working Rules
- Phases are **levels of detail**; any part may change; **nothing is frozen until the owner says so**.
- Keep **one shared parameter set** (including `SHOP_K_FACTOR = 0.42`, `SHOP_R_IN = 2.0`, `SHOP_MIN_FLANGE = 10.0`, `SHOP_MIN_HOLE_TO_BEND = 8.0`, rod Ø `10.0`, plate `310`, travel `300`).
- **List impacts** before changing any shared interface/parameter.
- **Decisions (`D01`–`D40`) change only with owner approval** (raise a CR in `sepm/changes/`).
- Save CAD inside `cad/<SUBSYS>/` (`FRM`, `XYG`, `TOOL`, `EXT`, `ZAX`, `BED`, `ELEC`, `UI`, `PRB`, `FW`). Never edit `Inspiration/`.

## 9. Tools & Commands
- **SolidCraft MCP (`solidcraft-live`):** Connected live (`doc.open`, `file.insert_step`, `run_script`, `call_command`, `measure`, `body_topology`, `inspect_design`, `screenshot`). Always call `skill_reference {"skill":"solidcraft-modeling"}` before building new CAD.
- **Python:** Windows Store `python` is absent; use `"C:\Program Files\LibreOffice\program\python.exe"`.
- **Scripts:** `scripts/01_inventory.py` – `18_check_baseline.py` (`02_measure_common.py` = pure-Python STL/DXF/STEP/XLSX parser).
- **Run baseline checker:**
  ```powershell
  & "C:\Program Files\LibreOffice\program\python.exe" "scripts\18_check_baseline.py"
  ```
  *(Last run: `0 failures | REQs=64 | TSTs=64 | IFs=18 | REG=38 | tracked_files=22`.)*

## 10. First CAD Task (Report and Stop)
Build **only the whole-machine skeleton** in SolidCraft (`cad/FRM/` or master skeleton file):
- Parametric envelope, **300 × 300 × 300 mm** travel box, **310 × 310 mm** build plate, **all 10 mm rods** (X, Y, and 2× Z), **3× T8 triangle screws**, **Z motor + closed GT2 belt path**, XY motors & `625ZZ` double-shear idlers, `LM10LUU` bearing envelopes, and electronics bay / LCD 2004 / BFPTouch keep-out boxes.
- Run checks and report numbers: (1) full **300³ travel**, (2) **interferences/collisions** (`inspect.interference`), (3) **Z-belt wrap angles & teeth-in-mesh** on all 4 pulleys, (4) **`LM10LUU` length vs travel & carriage space**, (5) **two-rod Z constraint check** (report clearly if under/over-constrained!).
- **Stop after reporting** — wait for owner review before detailing sheet-metal bends or printed parts.

## Could Not Verify / Minor Drift Noted
- `sepm/ATTRIBUTIONS.md` line 7 still lists HyperCube's old path `reuse/03_modify/XYG/hypercube/` (actual path is `reuse/04_reference/XYG/hypercube/`); update on next doc pass.
- Exact `LM10LUU` OD/length is **not** measured in any repo file (only `lm8uu` exists in `B08`); verify local bearing datasheet/sample before locking X/Y/Z carriages.
- `B09` `TOOL-001_plate42-blank_B09.step` raw STEP bbox showed `0.07 m` — verify mm scale on SolidCraft import.
- `B24` (`Micro Limit Switch`) and `B25` (`RepRap LCD 2004`) specific open-source license names remain TBD at source (owner-declared open source).
- `Herator2` (`CR-003`) has no local CAD (`github.com/Herator2/corexy-3d-printer`).
- Full verbatim `GPL-3.0` text is referenced by URL in `R038`, not yet saved verbatim into `release/licenses/`.
