# XY Joiner & Idler Stack Prototype Test Procedure (`IF-009` / `D07` / `D17`)

**Scope:** Bench qualification of **1× Left XY Joiner** (`1.6 mm` CRMS flat plates + `63 mm` PETG/ABS/ASA block + `LM10LUU` + `2× Ø10 mm` X-rod sockets at `45 mm` C-C + double-shear `625ZZ` idlers), **Front Double-Idler Bracket**, **Rear Corner Bracket (Motor A + `RLB`)**, and **Real `45 mm` BearExxa Bowden X-Carriage (`TOOL_Unibody_Core` + `TOOL_Rear_Clamp_Back`)** before cutting full printer sheet-metal batches.

## Prototype Rig BOM & Print/Cut Notes
- **Laser-cut (`1.6 mm` CRMS, `K = 0.42`, `R_in = 2.0 mm`, 2-edge C-bends only):**
  - `dxf/XYG_Joiner_Plate.dxf` (`48.0 × 65.0 mm` flat, qty `2` for 1 joiner / `4` for printer)
  - `dxf/XYG_Front_Idler_Bracket_L.dxf` (`52.0 × 133.19 mm` flat, qty `1`; flanges `45.6 mm`, min hole-to-bend `15.4 mm`)
  - `dxf/XYG_Rear_Corner_Bracket_L.dxf` (`79.0 × 170.19 mm` flat w/ `44 mm` upper setback over Motor A & `2.0 × 3.6 mm` obround relief, qty `1`; flanges `65.6 mm`, min hole-to-bend `8.8 mm`)
- **3D-print (PETG/ABS/ASA, 4 perimeters, 40% gyroid, 0.2 mm layer, ZERO supports):**
  - `stl/XYG_Joiner_Block_L.stl` (`63 mm` tall at `45 mm` C-C X-rod spacing, qty `1`; mirror in slicer for Right) — **print flat on `-Z` bottom plate face (`Z = 543.5`)** so inner clamp pillars grow straight up and all M5 bolt holes are vertical. Both horizontal `LM10LUU` (`Ø19.2 mm`, `+0.2 mm` ream allowance) and `2× Ø10.2 mm` X-rod bores include **truncated 45° teardrop crowns (`+Z` print-up)**; lightly deburr/ream the crown if `LM10LUU` insertion exceeds `30 N`. Real open front/rear belt channel (`X = -223.4..-215.0`, `Z = 560..590`) and carriage window (`Y = ±22`) provide `≥ 2.02 mm` horizontal and `4.50 mm` vertical belt-to-edge clearance (`≥ 1.5 mm` req per `REQ-XYG-007`).
  - Real `45 mm` X-carriage from `cad/TOOL/stl/`: `TOOL_Unibody_Core.stl` (`×1`) + `TOOL_Rear_Clamp_Back.stl` (`×1`, with integrated Voron-Legacy co-linear GT2 clamp teeth)
  - `stl/XYG_YRod_Clamp_Front.stl` (qty `1`) & `stl/XYG_YRod_Clamp_Rear.stl` (qty `1`)
  - Spacer sleeves (print upright, zero supports): `XYG_Spacer_Joiner_2_5.stl` (`×2`), `XYG_Spacer_Joiner_17_5.stl` (`×2`), `XYG_Spacer_Front_14_9.stl` (`×2`), `XYG_Spacer_Front_19_9.stl` (`×2`), `XYG_Spacer_Rear_2_0.stl` (`×1`), `XYG_Spacer_Rear_29_8.stl` (`×1`).
- **COTS Hardware (Bench Rig):**
  - `1× LM10LUU` (`Ø19 × 55 mm` provisional), `1× Ø10 × 402 mm` Y-rod, **`2× Ø10 × 220 mm` X-rod stubs** (at `45 mm` C-C, exposed `192 mm` for carriage travel), `5× 625ZZ` (`5×16×5 mm`), `10×` plain M5 washers (`Ø9.5–10.5 mm`, `~1.0 mm`), `10×` large M5 washers (`Ø ≥ 18 mm`, `~1.5 mm`), `4× M5×75` + `4× M5×16` (joiner outer captive nuts) + `5× M5×55` + `6× M5` bench/clamp bolts + nyloc/hex nuts, `4× M3×20` + `4× M3×8` (motor) + M3 nuts, `1×` NEMA 17 + `20T GT2 5 mm` pulley, `~1.8 m` GT2 6 mm belt (plus `1.000 m` cut sample to weigh `m`), rigid wooden/steel test board w/ `+X` board-fixed belt end anchor (`X = -15 mm`).

---

## Test 1 — Pre-Assembly COTS Measurement & Sheet-Metal First-Article (`TST-060`)
1. **Local `LM10LUU`:** Measure caliper `OD` (`19.00 ± 0.15 mm`) & `Length` (`55.0 ± 0.5 mm`). If outside range, update `PROV_LM10LUU_OD/LEN` in `cad/skeleton/parameters.csv` before batching.
2. **Local GT2 6 mm belt linear density `m`:** Weigh an exact **`1.000 m`** sample on a `0.1 g` scale → record `m = mass_g / 1000` (`kg/m`).
3. **`D17` washer stack:** Verify plain M5 washer OD **`≤ 10.5 mm`** (contacts `625ZZ` inner race only, clears shield/outer ring) and full `1× 625ZZ + 2× plain + 2× large` stack height **`9.6–10.4 mm`**.
4. **Sheet-metal first-article (`TST-060`):** Measure bent legs on Front (`45.6 mm` OML flanges, `48.0 mm` web) & Rear (`65.6 mm` OML flanges, `45.0 mm` web) brackets; compute `BD_meas` & `K_meas` per `sepm/fab_constraints.md`. **PASS:** **`≤ 0.30 mm`/bend** (update `SHOP_K_FACTOR` globally if exceeded).

## Test 2 — `625ZZ` Washer-Stack Free Spin & Plate Flatness (`IF-009` / `D07` / `D08`)
1. Assemble all 5 double-shear `D17` stacks with their matching printed M5 spacer sleeves and torque M5 nyloc nuts to **`3.0 ± 0.5 N·m`**.
2. **PASS Criteria (all 5 idlers):**
   - **Free spin:** Each `625ZZ` spins **`≥ 3` full revolutions** from one fingertip flick with **zero scraping/rubbing**.
   - **Axial play:** **`0.00 mm`** perceptible inner-race play along M5 bolt.
   - **Large washer runout:** Radial eccentricity of each `Ø ≥ 18 mm` washer relative to `625ZZ` OD **`≤ 0.50 mm`** (if `> 0.50 mm`, switch to printed centering flange disc fallback per `D17`).
   - **Plate flatness (`D07`):** Straightedge + feeler gauge across `65 mm` flat `1.6 mm` CRMS joiner plates shows bow **`≤ 0.20 mm`**.

## Test 3 — `IF-009` GT2 Belt Tracking (Active `XYJ_LA` Rotation) & 24-Hour Creep (`D07` / `D08` / `D17`)
1. Bolt Front Bracket & Rear Corner Bracket to the test board at exact **`491.2 mm`** outer web-to-web spacing (`Y = -213.6` to `+277.6 mm`), install `402 mm` Y-rod in `XYG_YRod_Clamp_Front/Rear`, mount `XYG_Joiner_L`, seat both **`220 mm` X-rod stubs** (`28 mm` deep), and slide **`XYG_Dummy_X_Carriage`** onto the X-rods.
2. **Active belt loop (makes `XYJ_LA` & `XYJ_LB` rotate during BOTH X and Y motion):**
   - **Belt A (`Z = 582.5 mm`):** Clamp at `XYG_Dummy_X_Carriage` (`Belt A` slot) → across X-span (`+Y` side, `2.62 mm` clear of rear pillar) → **`XYJ_LA` (90° CCW, smooth back)** → through open front channel (`X = -220.69 mm`, `2.02 mm` clear of outer wall / `5.00 mm` clear of pillar) → **`FLA1` (90° CW, toothed)** → **`FLA2` (90° CW, toothed)** → outboard fixed return span (`X = -260.69 mm`, **`10.00 mm` clear** of joiner block!) → **`Motor A` (`20T` pulley, `92.66°` CW, toothed)** → `+X` board-fixed anchor (`X = -15, Y = 243.25`).
   - **Belt B (`Z = 567.5 mm`):** Board-fixed anchor (`X = -15, Y = 241.86`) → **`RLB` (`87.34°` CCW, toothed)** → through open rear channel (`X = -220.69 mm`, `2.02 mm` clear) → **`XYJ_LB` (`90°` CCW, toothed)** → `XYG_Dummy_X_Carriage` (`Belt B` slot).
3. **Target tension (`T = 4 · m · L² · f²`):**
   - Set operating tension target **`T_target = 15.0 ± 2.0 N`**.
   - Measure exact free plucked span `L` (`m`, e.g., `0.250 m` along the outboard return span) and compute target pluck frequency from measured `m` (`kg/m`):
     `f_target = (1 / (2 · L)) · sqrt(15.0 / m)` Hz *(example: for `m = 0.007 kg/m` & `L = 0.250 m`, `f_target = 92.6 Hz`; for `L = 0.150 m`, `f_target = 154.3 Hz` — always use measured `m` & `L`)*.
   - Verify tension with a phone spectrum app / guitar tuner to **`f_target ± 6.5%`** (equivalent to `15.0 ± 2.0 N`).
4. **Cycling (drives `XYJ_LA`, `FLA1`, `FLA2`, and `Motor A` under full load):**
   - **Y motion:** Hold `XYG_Dummy_X_Carriage` stationary in X while cycling `XYG_Joiner_L` **`≥ 250 mm` along Y for `100` full cycles** (50 slow `~50 mm/s`, 50 brisk `~200 mm/s`).
   - **X motion:** Hold `XYG_Joiner_L` stationary in Y while cycling `XYG_Dummy_X_Carriage` **`≥ 120 mm` along X for `100` full cycles** (confirming `XYJ_LA` rotates smoothly on every stroke).
   - **24-hour static hold:** Leave under `T_target = 15.0 N` tension for **24 hours**, then re-pluck at the same span `L` and compute `T_after = 4 · m · L² · f_after²`.
5. **PASS Criteria:**
   - **Tracking:** Belt stays between the `Ø ≥ 18 mm` large washers on `XYJ_LA`, `XYJ_LB`, `FLA1`, `FLA2`, `RLB` for all 200 cycles — **`0` climb-outs**, **`0` visible belt edge fraying/rubber dust**, **`≥ 1.5 mm` actual clearance** in joiner belt openings (nominal `2.02 mm` wall / `2.62 mm` pillar), **`≥ 8.0 mm` actual clearance** on outboard return span (nominal `10.00 mm`).
   - **Creep (`D07`/`D08`):** **`T_after ≥ 12.5 N`** (`≤ 17%` tension loss, i.e., `f_after ≥ 0.91 · f_initial`); M5 idler bolt tilt across the `66.2 mm` plate span **`≤ 0.20 mm`** (`< 0.17°`).

## Test 4 — `LM10LUU` Fit, Slop, Friction & X-Rod Socket Grip (`REQ-XYG-004a`)
1. **Bearing insertion & retention:** After optional light deburring/reaming of the horizontal teardrop crown, `LM10LUU` seats against the `+Y` shoulder with **`≤ 30 N`** hand force (no cracking at flexure slit); with `-Y` M3 retainer + washer installed, axial end play is **`≤ 0.10 mm`**.
2. **Radial slop on Y-rod:** Apply **`10 N` (`~1.0 kgf`)** transverse load (`±X`, `±Z`) at joiner center; measure deflection against test board. **PASS: `≤ 0.15 mm`** total play.
3. **Sliding friction (no belt):** Pull joiner along Y-rod with spring scale across full stroke. **PASS: `≤ 3.0 N` (`~300 gf`)** breakaway & sliding force, zero binding spots.
4. **X-rod sockets (`28 mm` deep):** Seat both `220 mm` X-rod stubs, tighten M3 front clamp screws. **PASS:** resists **`≥ 50 N` (`~5 kgf`)** axial pull-out and **`≤ 0.10 mm`** radial rock measured `100 mm` from joiner face.

---
### Result Sign-Off (Record in `tests/records/TST-013.md` & `TST-025.md`)
`LM10LUU` OD=`____ mm`, L=`____ mm` | Belt `m`=`____ kg/m`, `L`=`____ m`, `f_target`=`____ Hz` | `T_start`=`____ N` → `T_24h`=`____ N` | `K_meas`=`____` | Slop=`____ mm` | Slide=`____ N` | `[ ] PASS  [ ] FAIL`
