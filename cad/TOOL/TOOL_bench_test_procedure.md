# JXY2-300 Toolhead (TOOL) Bench Test Procedure (One-Page)

**Scope:** Acceptance verification of the 100% printed CoreXY toolhead (`cad/TOOL/JXY2-300_toolhead.sc`, `REQ-TOOL-001/002`, `REQ-PRB-001..005a`, `IF-002/003/011/015/019`) before first print.

**Print Orientation (Zero/Minimal Supports, PETG/ABS/ASA, 4 perimeters, 35% gyroid):**
- `TOOL_X_Carriage.stl` — flat on front mounting face (`-Y` down; zero supports, teardrop/ream `Ø19.4` LM10LUU saddles).
- `TOOL_V6_Clamp_Front.stl`, `TOOL_BFP_Mount.stl`, `TOOL_Belt_Clamp_Cap_L/R.stl`, `TOOL_Belt_Shuttle.stl` (×2) — flat on largest mating face (zero supports).
- `TOOL_Hotend_Shroud_4010.stl` — flat on front fan face (`-Y` down; zero supports; solid `-X` baffle prints vertically).
- `TOOL_Part_Fan_Duct_5015.stl` — flat on carriage/cheek side (`-X` down; minimal touch-buildplate support only under intake lip).

**Instruments Needed:** Digital kitchen scale (`±1 g`), shallow bowl of water (for duct airflow focus), IR thermometer or thermocouple, vernier caliper (`±0.02 mm`), spring scale (`0–50 N`), 12 V supply / RAMPS + Marlin (`M48` probe repeatability).

---

## Bench Tests & Pass/Fail Criteria

| # | Test | Procedure | PASS Limit | FAIL Trigger |
|---|---|---|---|---|
| **T1** | **4010 Thermal Isolation & 5015 Duct Airflow Check (`REQ-PRB-005a`)** | (a) Power `4010` hotend fan at `12 V` with hotend heated to `210 °C` for `15 min`. Hold thin tissue strip / thermocouple at `BFPTouch` body (`X = -25, Y = 0`). Measure V6 upper heatsink fin temperature. (b) Place a shallow bowl of water `2 mm` below nozzle tip `(0, 0, 514)` and power `5015` blower at `100%` (`12 V`); observe dimple center vs nozzle tip (duct outlet at `(+10.5, 0, 516.8)`, `14 × 4.5 mm`, aimed `22°` down at `(0, 0, 512.6)`). | (a) **Zero airflow flutter on `BFPTouch`** (blocked by `-X` shroud baffle), `BFPTouch` body temp **`≤ 40 °C`**, V6 top fins **`≤ 45 °C`** (no heat creep); (b) **Water dimple centered within `±3.0 mm` of nozzle tip**, strong crisp jet with no air leaks at `5015` intake joint. | Hot exhaust hits `BFPTouch` (`> 45 °C` or servo twitches), V6 top fins `> 55 °C`, or water dimple misses nozzle tip by `> 5 mm` / blows directly on heater block. |
| **T2** | **`BFPTouch` Repeatability (`M48`, 10 Probes, `IF-003`)** | Verify probe offset `(X = -25.0, Y = 0.0 mm)` (unprobed `+X` strip = `25.0 mm`), heatsink gap `≥ 1.9 mm` (heater block `≥ 5.0 mm`), and matte-black flag (`REQ-PRB-004`). Run Marlin `M48 P10 X0 Y0` **cold** (`25 °C`) and again **hot** (`210 °C` nozzle, `4010` fan ON, `5015` fan at `50%`). Record range (`max − min`) and std dev `σ`. | **Range `≤ 0.020 mm`** and **`σ ≤ 0.008 mm`** over 10 consecutive probes (both cold AND hot); **0 false triggers / servo twitches**; deployed tip clears nozzle by `≥ 1.5 mm`, stowed pin clears print by `≥ 2.5 mm`. | Range `> 0.020 mm`, any thermal drift / SG90 twitch when hotend + fans are on, or stowed pin `< 2.0 mm` above nozzle tip. |
| **T3** | **`IF-019` Belt Clamp Slip & Tensioner Test** | Install GT2 6 mm belts into `TOOL_Belt_Clamp_Cap_L` (`-X` stationary) and `TOOL_Belt_Shuttle_AR/BR` (`+X` screw-tensioned via `2× M3×25`). Mark belt edge at clamp exit with white paint pen. Tighten shuttles to **`T_target = 25 N`** (check `±6.0 mm` smooth shuttle travel, verify X-spans remain co-linear `ΔY = 0, ΔZ = 0`). Apply **`1.5×` proof pull = `38 N`** for **`60 s`** via spring scale on each of the 4 clamp ends (`A_L, A_R, B_L, B_R`). Measure paint-mark displacement with caliper. | **Belt slip `≤ 0.10 mm`** under `38 N` for `60 s` on all 4 clamps; shuttles translate smoothly across `≥ 10 mm` stroke without binding or twisting carriage (`Rz = 0`). | Any tooth jump or slip `> 0.20 mm`, stripped M3 threads in shuttle/cap, or carriage twists under belt tension. |
| **T4** | **PTFE/Harness Full-Travel Check (`IF-011/015`) & Moving Mass** | Weigh complete assembled moving toolhead (incl. `2× LM10LUU`, V6, fans, `BFPTouch`, 24× M3, half-umbilical) before installing on X-rods. Route `680 mm` PTFE (`4/2 mm`) + Ø10 mm braided harness through `TOOL_X_Carriage` mast zip-tie slots to rear-right extruder/frame clip. Jog toolhead manually to all 4 corners `(±150, ±150)` and verify PTFE bend radius at tightest corner `(+150, +150)` and zero snag on frame/belts. | **Moving mass `≤ 450 g`** (CAD target `~390 g`); **PTFE min bend radius `R_min ≥ 45 mm`** (`51.5 mm` theoretical at RR corner); **0 snags / kinks / belt contact** across full `300 × 300 mm` XY envelope. | Mass `> 480 g`, PTFE kinks (`R_min < 40 mm`), or harness catches on belts/joiners/frame at any corner. |

---

## Sign-Off Record
| Measured Metric | Recorded Value | Pass / Fail | Notes |
|---|---|---|---|
| Moving toolhead mass (T4) | _______ g | PASS / FAIL | Target `≤ 450 g` (CAD est. `390 g`) |
| T1: `BFPTouch` temp @ 210 °C & water dimple offset | _____ °C / _____ mm | PASS / FAIL | Baffle flutter: `None / Fail` |
| T2: `M48` 10-probe range (cold / hot) & `σ` | _____ / _____ mm (`σ=____`) | PASS / FAIL | Limit `≤ 0.020 mm` |
| T3: Belt clamp slip @ `38 N` (`A_L/A_R/B_L/B_R`) | ___ / ___ / ___ / ___ mm | PASS / FAIL | Limit `≤ 0.10 mm` |
| T4: PTFE `R_min` @ `(+150,+150)` & corner snag check | _____ mm / 0 snags | PASS / FAIL | Limit `≥ 45 mm` |
