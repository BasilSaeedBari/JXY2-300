# JXY2-300 Toolhead (TOOL) Bench Test Procedure (One-Page)

**Scope:** Acceptance verification of the **4-part monolithic BearExxa v1 Bowden + Voron Legacy CoreXY toolhead** (`cad/TOOL/JXY2-300_toolhead.sc`, `45 mm` C-C vertical X-rods, `REQ-TOOL-001/002`, `REQ-PRB-001..005a`, `IF-002/003/011/015/019`) before first print.

**Print Orientations & Settings (0.20 mm layers, 4 perimeters, 35% gyroid infill, 0.45 mm extrusion width, ZERO brass heat-set inserts — 100% M3 hex nut traps):**
- `TOOL_Unibody_Core.stl` (`~50.3 g`, PETG/ABS/ASA) — **flat on `+Y` rear belt anvil face (`Y = +27.2 mm` down on buildplate)**; bearing half-saddles print horizontally with minimal buildplate-only touch support under the cantilevered `5015` LR arm & `BFPTouch` shelf (zero internal supports in nut traps).
- `TOOL_Rear_Clamp_Back.stl` (`~33.1 g`, PETG/ABS/ASA) — **flat on `+Y` rear exterior face (`Y = +41.0 mm` down)**; **zero supports**, GT2 lock-in clamp teeth print sharply upward (`-Y` up) for crisp tooth definition.
- `TOOL_V6_Front_Cap.stl` (`~4.0 g`, PETG/ABS/ASA) — **flat on `-Y` front face (`Y = -12.6 mm` down)**; **zero supports**.
- `TOOL_Nozzle_Fan_Duct.stl` (`~2.4 g`, **ABS / ASA / annealed HTPLA** recommended for nozzle proximity) — **flat on bottom face (`Z = 515.5 mm` down)**; **zero supports**, male `5015` intake spigot prints cleanly upward.

**Instruments Needed:** Digital kitchen scale (`±1 g`), shallow bowl of water (for duct airflow focus), IR thermometer or thermocouple, vernier caliper (`±0.02 mm`), spring scale (`0–50 N`), 12 V supply / RAMPS + Marlin (`M48` probe repeatability).

---

## Bench Tests & Pass/Fail Criteria

| # | Test | Procedure | PASS Limit | FAIL Trigger |
|---|---|---|---|---|
| **T1** | **`4010` Thermal Isolation & `5015` BearExxa Duct Airflow (`REQ-PRB-005a`)** | (a) Power `-X` `4010` hotend fan at `12 V` with V6 heated to `210 °C` for `15 min`. Hold thin tissue strip / thermocouple at `BFPTouch` body (`X = +22.0, Y = +1.5`). Verify `2.8 mm` integrated `+X` baffle wall (`X = +12.4..+15.2`) redirects warm exhaust upward/rearward. Measure V6 top fins. (b) Place shallow bowl of water `2 mm` below nozzle tip `(0, 0, 514.0)` and run front tucked `5015` blower at `100%` (`12 V`); observe dimple focus from front (`Y = -10.5`) & twin C-arm (`X = ±9.6`) jets (`Z = 516.8..519.8`). | (a) **Zero airflow flutter on `BFPTouch`**, probe body **`≤ 40 °C`**, V6 top fins **`≤ 45 °C`** (no heat creep); (b) **Symmetric water dimple centered within `±3.0 mm` of nozzle tip**, strong jet, zero air leaks at `5015` slip-fit spigot, duct clears heater block by **`≥ 1.6 mm`**. | Warm exhaust hits `BFPTouch` (`> 45 °C` or SG90 twitches), V6 top fins `> 55 °C`, duct sags/warps near heater block, or dimple misses nozzle tip by `> 5 mm`. |
| **T2** | **`BFPTouch` Repeatability (`M48`, 10 Probes, `IF-003`)** | Confirm real nozzle-to-probe offset **`(X = +22.0, Y = +1.5 mm)`** (unprobed `-X` strip = `22.0 mm ≤ 25 mm`), V6 heatsink gap **`4.85 mm`** (`≥ 1.9 mm`), heater-block gap **`8.0 mm`** (`≥ 4.0 mm`), and matte-black optical flag (`REQ-PRB-004`). Run Marlin `M48 P10 X0 Y0` **cold** (`25 °C`) and **hot** (`210 °C` nozzle, `4010` ON, `5015` at `50%`). Record range and std dev `σ`. | **Std dev `σ ≤ 0.020 mm`** (target `≤ 0.008 mm`) and **range `≤ 0.020 mm`** over 10 consecutive probes (cold & hot); **0 false triggers / servo twitches**; stowed pin clears print by **`3.0 mm`** (`Z = 517.0`), deployed pin reaches `≥ 1.5 mm` below nozzle. | `σ > 0.020 mm`, thermal drift or SG90 jitter under hotend load, or stowed pin `< 2.0 mm` above nozzle tip. |
| **T3** | **`IF-019` CoreXY Belt Clamp Slip Test at `T_target`** | Seat all 4 GT2 6 mm belt ends (`A_L, A_R, B_L, B_R`, teeth facing `+Y` rear) into the 4 Voron-Legacy toothed lock-in channels of `TOOL_Rear_Clamp_Back` inside the `26 mm` inter-bearing gap; torque the `4× M3×18` center spine bolts (`Z = 575.0`) against captive hex nuts. Set coarse length tooth-by-tooth and apply fine tension **`T_target = 25 N`** via frame-side XY motor/idler adjustment. Mark belt exits with paint pen, then apply **`1.5×` proof pull = `38 N`** for **`60 s`** on each belt end. | **Belt slip `≤ 0.10 mm`** under `38 N` for `60 s` on all 4 clamp ends; Belt A (`Z = 582.5`) & Belt B (`Z = 567.5`) remain strictly co-linear (`ΔY = 0, ΔZ = 0, Rz = 0`); zero cracking in the `2.3–2.5 mm` bearing-to-belt wall. | Any tooth skip or slip `> 0.20 mm`, nut-trap spinout, or visible carriage twist (`Rz ≠ 0`) under tension. |
| **T4** | **`LM10LUU` Slide-Force, Play, PTFE Arch & Moving Mass** | Torque the `4× M3×18` bearing saddle bolts (`Z = 610.5 / 539.5`) around `2× LM10LUU` on the `45 mm` C-C hardened `Ø10 mm` X-rods. Measure steady breakaway/slide force across full `300 mm` X travel with spring scale and check radial/rocking play at the nozzle tip. Weigh complete moving toolhead. Route `680 mm` PTFE + `Ø10 mm` braided harness through the `TOOL_Unibody_Core` top mast zip-tie slots and jog to all 4 corners `(±150, ±150)`. | **Slide force `≤ 5.0 N`** smooth with **zero perceptible rocking play** at nozzle tip; **moving mass `≤ 450 g`** (CAD est. **`~397 g`**); **PTFE `R_min ≥ 45 mm`** (`51.5 mm` at RR corner) with **0 snags** across `300 × 300 mm`. | Binding / stick-slip (`> 8 N`), measurable bearing rattle, mass `> 450 g`, or PTFE kink (`R_min < 40 mm`). |

---

## Sign-Off Record
| Measured Metric | Recorded Value | Pass / Fail | Notes |
|---|---|---|---|
| Moving toolhead mass (T4) | _______ g | PASS / FAIL | Target `≤ 450 g` (CAD est. `397 g`) |
| T1: `BFPTouch` temp @ 210 °C & water dimple offset | _____ °C / _____ mm | PASS / FAIL | Baffle flutter: `None / Fail` |
| T2: `M48` 10-probe `σ` & range (cold / hot) | `σ=____` / `____` mm | PASS / FAIL | Limit `σ ≤ 0.020 mm` |
| T3: Belt clamp slip @ `38 N` (`A_L/A_R/B_L/B_R`) | ___ / ___ / ___ / ___ mm | PASS / FAIL | Limit `≤ 0.10 mm` |
| T4: `LM10LUU` slide force, play & PTFE `R_min` | ____ N / ____ mm | PASS / FAIL | `≤ 5.0 N`, `0` play, `R_min ≥ 45 mm` |
