# JXY2-300 Toolhead (TOOL) Bench Test Procedure (One-Page)

**Scope:** Acceptance verification of the **High-Definition 2-Part Voron Clamshell Bowden Toolhead** (`cad/TOOL/TOOL_HD_Clamshell.sc` / `JXY2-300_toolhead.sc`, `45 mm` C-C vertical X-rods, `REQ-TOOL-001/002`, `REQ-PRB-001..005a`, `IF-002/003/011/015/019`) before first print.

**Print Orientations & Settings (`0.20 mm` layers, 4 perimeters, 35% gyroid infill, `0.45 mm` line width, ZERO supports, ZERO brass heat-set inserts — 100% M3 hex nut traps):**
- `TOOL_Rear_Carriage.stl` (`120.20 cm³`, `~82.9 g`, PETG/ABS/ASA) — **flat on `+Y` rear exterior face (`Y = +40.5 mm` down on buildplate)**; **zero supports**; `LM10LUU` split-flexure bores, rear serpentine GT2 tooth racks, V6 rear groove clamp, `+X` thermal baffle, `BFPTouch` shelf, and front duct-sealing cheek walls all print cleanly upward (`-Y` up).
- `TOOL_Front_Cowl.stl` (`44.16 cm³`, `~30.5 g`, **ABS / ASA recommended** for nozzle duct heat resistance; PETG acceptable for Phase 1 PLA/PETG) — **flat on `-Y` front chamfered face (`Y = -28.0 mm` down on buildplate)**; **zero supports**; snug-fit `4010` & `5015` pockets, `5015` alignment pegs, V6 front groove tongue, and open-backed lofted twin converging nozzle ducts all print cleanly upward (`+Y` up).

**Assembly Check (Zero Fan/Duct Screws):** Drop `4010` into front cowl pocket (wires exiting upward/rearward) and `5015` onto the 2 molded alignment pegs; seat E3D V6 into rear groove pocket; bolt `TOOL_Front_Cowl` straight onto `TOOL_Rear_Carriage` with just **`4× M3` clamshell bolts** (`2× M3×30` upper brow + `2× M3×40` rear-driven through the open `9 mm` inter-belt spine). Verify zero rattle on both fans and airtight cheek seal.

**Instruments Needed:** Digital kitchen scale (`±1 g`), shallow bowl of water (for dual-jet airflow focus), IR thermometer or thermocouple, vernier caliper (`±0.02 mm`), spring scale (`0–50 N`), 12 V supply / RAMPS + Marlin (`M48` probe repeatability).

---

## Bench Tests & Pass/Fail Criteria

| # | Test | Procedure | PASS Limit | FAIL Trigger |
|---|---|---|---|---|
| **T1** | **`4010` Thermal Isolation & `5015` Lofted Twin-Duct Airflow (`REQ-PRB-005a`)** | (a) Power snug-fit front `4010` hotend fan at `12 V` with V6 heated to `210 °C` for `15 min`. Hold thin tissue strip / thermocouple at `BFPTouch` body (`X = +13.5..+37.4`). Verify integrated `2.35 mm` solid `+X` baffle wall vents all warm air out `-X` exhaust port, away from probe. Measure V6 top fins. (b) Place shallow bowl of water `2 mm` below nozzle tip `(0, 0, 514.0)` and run snug-fit `5015` blower at `100%` (`12 V`); observe dimple focus from symmetric lofted twin nozzle jets (`X = ±10.5 mm`, `38 mm²` each = `76 mm²`, `3.08×` convergence, `Z = 515.5..520.2`). | (a) **Zero airflow flutter on `BFPTouch`**, probe body **`≤ 40 °C`**, V6 top fins **`≤ 45 °C`** (no heat creep); (b) **Symmetric water dimple centered within `±3.0 mm` of nozzle tip**, strong dual jet, zero air leaks at the `Y = -13.0 mm` clamshell seam, ducts clear heater block by **`≥ 2.5 mm`**. | Warm exhaust hits `BFPTouch` (`> 45 °C` or SG90 jitter), V6 top fins `> 55 °C`, audible seam whistle/leak, fan rattle, or dimple misses nozzle by `> 5 mm`. |
| **T2** | **`BFPTouch` Repeatability (`M48`, 10 Probes, `IF-003`)** | Confirm real nozzle-to-probe offset **`(X = +19.50, Y = +1.75 mm)`** (unprobed `-X` strip = **`19.50 mm ≤ 25 mm`**), V6 heatsink gap **`2.35 mm`** solid baffle wall, `+8.5 mm` rear optical PCB connector clears lower X-rod (`1.0 mm`) & `LM10LUU` (`1.0 mm`), and matte-black optical flag (`REQ-PRB-004`). Run Marlin `M48 P10 X0 Y0` **cold** (`25 °C`) and **hot** (`210 °C` nozzle, `4010` ON, `5015` at `50%`). Record range & std dev `σ`. | **Std dev `σ ≤ 0.020 mm`** (target `≤ 0.008 mm`) and **range `≤ 0.020 mm`** over 10 consecutive probes (cold & hot); **0 false triggers / servo twitches**; stowed pin clears print by **`3.0 mm`** (`Z = 517.0`), deployed pin reaches `≥ 1.5 mm` below nozzle. | `σ > 0.020 mm`, thermal drift or SG90 jitter under hotend load, connector snag on lower X-rod, or stowed pin `< 2.0 mm` above nozzle tip. |
| **T3** | **`IF-019` Integrated CoreXY Belt Clamp Slip Test at `T_target`** | Feed all 4 GT2 6 mm belt ends (`A_L, A_R, B_L, B_R`, teeth facing `+Y` rear) into the 4 molded `2.0 mm`-pitch GT2 serpentine channels inside `TOOL_Rear_Carriage`'s `26 mm` inter-bearing spine; torque the `4× M3×10` rear pinch screws (`|X| = 22.5, Z = 582.5 / 567.5`) against captive hex nuts. Set coarse length tooth-by-tooth and apply fine tension **`T_target = 25 N`** via frame-side XY motor/idler adjustment. Mark belt exits with paint pen, then apply **`1.5×` proof pull = `38 N`** for **`60 s`** on each end. | **Belt slip `≤ 0.10 mm`** under `38 N` for `60 s` on all 4 clamp ends; Belt A (`Z = 582.5`) & Belt B (`Z = 567.5`) stay strictly co-linear (`ΔY = 0, ΔZ = 0, Rz = 0`); zero cracking in the `2.30 mm` bearing-to-belt wall. | Any tooth skip or slip `> 0.20 mm`, captive nut spinout, or visible carriage twist (`Rz ≠ 0`) under tension. |
| **T4** | **`LM10LUU` Slide-Force, Play, PTFE Arch & Moving Mass** | Slide `2× LM10LUU` into `TOOL_Rear_Carriage` from `-X` against `+X` axial shoulders and torque `4× M3×20` flexure pinch bolts (`X = ±19.5, Z = 609.8 / 540.2`). Measure steady slide force across full `300 mm` X travel with spring scale and check rocking play at nozzle tip. Weigh complete moving toolhead. Route `680 mm` PTFE + `Ø10 mm` braided sleeve through top umbilical mast zip-tie slots and jog to all 4 corners `(±150, ±150)`. | **Slide force `≤ 5.0 N`** smooth with **zero perceptible rocking play** at nozzle tip; **moving mass `≤ 450 g`** (CAD est. **`~419 g`**); **PTFE `R_min ≥ 45 mm`** (`51.5 mm` at RR corner) with **0 snags** across `300 × 300 mm`. | Binding / stick-slip (`> 8 N`), measurable bearing rattle, mass `> 450 g`, or PTFE kink (`R_min < 40 mm`). |

---

## Sign-Off Record
| Measured Metric | Recorded Value | Pass / Fail | Notes |
|---|---|---|---|
| Moving toolhead mass (T4) | _______ g | PASS / FAIL | Target `≤ 450 g` (CAD est. `419 g`) |
| T1: `BFPTouch` temp @ 210 °C & dual-jet dimple offset | _____ °C / _____ mm | PASS / FAIL | Seam leak / baffle flutter: `None / Fail` |
| T2: `M48` 10-probe `σ` & range (cold / hot) | `σ=____` / `____` mm | PASS / FAIL | Limit `σ ≤ 0.020 mm` |
| T3: Belt clamp slip @ `38 N` (`A_L/A_R/B_L/B_R`) | ___ / ___ / ___ / ___ mm | PASS / FAIL | Limit `≤ 0.10 mm` |
| T4: `LM10LUU` slide force, play & PTFE `R_min` | ____ N / ____ mm | PASS / FAIL | `≤ 5.0 N`, `0` play, `R_min ≥ 45 mm` |
