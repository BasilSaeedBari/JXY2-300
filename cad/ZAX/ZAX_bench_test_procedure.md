# JXY2-300 Z-Axis (ZAX) Bench Test Procedure (One-Page)

**Scope:** Mechanical acceptance verification of the JXY2-300 3-screw closed-belt Z-axis (`cad/ZAX/JXY2-300_zax.sc`) before electronics bring-up and first print. Covers `REQ-ZAX-001..008`, `REQ-BED-001`, `REQ-FRM-002c`, `TST-005`, `TST-017..022`, `TST-061..065`, and `RSK-009..011`.

**Instruments Needed:** Digital luggage/spring scale (`0–100 N`, `±0.5 N`), vernier caliper (`±0.02 mm`), feeler gauges (`0.05–1.0 mm`), dial indicator or digital depth gauge (`±0.01 mm`), smartphone belt-frequency app (e.g., Spectroid), kitchen scale (`±0.1 g`) to weigh belt mass `m`, and 12 V power + stepper test controller (or RAMPS/Marlin) for Test 4.

---

## Pre-Test Assembly Alignment Procedure (Slotted Z Rod Holders & KFL08)
1. Install `ZAX_Rod_Holder_Bot_L/R` and `Top_L/R` with their `M5×12` bolts **snug-loose** (orthogonal `±3.0 mm` X-slots on deck/bridges + `±3.0 mm` Y-slots on holders release redundant constraints `Tx`, `Ry`, `Rx`). Leave the `6×` `KFL08` M5 bolts snug-loose.
2. Slide `ZAX_Bed_Carriage` (with `LM10LUU`s seated, **Z belt OFF**) to the **bottom stop (`Z ≈ 300 mm`)** → tighten all `4×` bottom Z-rod holder M5 bolts (`5 N·m`) and `6×` `KFL08` M5 bolts.
3. Slide carriage smoothly to the **top (`Z ≈ 0 mm`)** → tighten all `4×` top Z-rod holder M5 bolts (`5 N·m`), then snug the `4×` `M3×40` cross-clamp bolts.
4. Loop the closed GT2 Z belt (`GT2-1300-6` nominal, `±15 mm` slot accepts `1280–1320 mm`). Weigh the belt (`m = mass / length` in `kg/m`). Tension via the `2× M5×50` jacking screws to **`T_target = 28 N`** (accept window **`22–35 N`**) on the longest free span (`L = 375.9 mm`, FL/FR→RC):
   $$f_{\text{target}} = \sqrt{\frac{T}{4 \, m \, L^2}} \quad \text{(e.g. } 90.9\text{ Hz at } m = 6.0\text{ g/m, } 28\text{ N)}$$
   Lock the `4× M5×12` sled bolts on `FRM_Bottom_Deck`.

---

## Bench Tests & Pass/Fail Criteria

| # | Test | Procedure | PASS Limit | FAIL Trigger |
|---|---|---|---|---|
| **T1** | **Z Drag Force & Binding Check (Motor Unplugged)** | Unplug Z NEMA 17 connector (open circuit, no shorted phases). Install `310×310` build plate (`m_moving ≈ 3.70 kg` Phase 1 / `4.13 kg` Phase 2). Hook digital scale under carriage center (`X=0, Y=0`) and lift steadily (`~5–10 mm/s`) over full `300 mm` stroke (`Z=300 → 0`). Repeat lifting with **Z belt OFF** (rods + screws only) and **Z belt ON** (at `T_target = 28 N`). Record peak force `F_peak`, steady mean `F_mean`, and static weight `W = m_moving · g`. | **Net drag `F_drag = F_mean − W ≤ 12.0 N`** (belt ON) and **`≤ 6.0 N`** (belt OFF); **peak-to-mean spike `F_peak − F_mean ≤ 4.0 N`**; **0 binding spots** across full `300 mm` travel (`≥ 300.0 mm` unobstructed stroke). | `F_drag > 12.0 N`, any tight/binding spot (`spike > 4.0 N`), audible squeal/chatter, or travel `< 300.0 mm`. |
| **T2** | **T8 Float-Mount Free Play & Captive Retention (`REQ-ZAX-008`)** | Test each of the 3 captive 45° dovetail Oldham mounts (`FL`, `FR`, `RC`) with T8 screw uncoupled: (a) slide `Nut_Carrier` left/right (X) and front/back (Y) with caliper; (b) pull vertically (Z) under `15 N` reversal to verify captive dovetail axial retention (zero separation); (c) apply `0.5 N·m` twist to brass nut. Verify `T8` screw top remains completely free at `Z = 0` (`12.2 mm` above nut). | **XY float `≥ ±1.5 mm`** (spec `≥ ±1.0 mm`, nominal `±2.0 mm`) in both X and Y with `< 1.5 N` sliding force; **Z backlash `≤ 0.05 mm`** and **0 separation** under `15 N` upward pull; **0° nut rotation**; screw top free. | XY float `< ±1.0 mm`, sticky/jammed slider (`> 3 N`), Z play `> 0.05 mm`, pieces separate under upward load, or nut spins in carrier. |
| **T3** | **3-Point Kinematic Tram Range & Repeatability (`REQ-BED-001`)** | Place dial indicator on each of the 3 kinematic mount corners (`FL`, `FR`, `RC`). Turn each `M5` knurled thumbwheel (`0.8 mm/turn`) from full down to full up within preload spring engagement. Lift plate `5 mm` off the Cone/V-groove/Flat seats and re-seat `5×`; record Z repeatability. Check `≥ 15 mm` air gap under plate for Phase 2 `220 V` heater. | **Adjustment range `≥ ±2.0 mm` (`≥ 4.0 mm` total)** per point (spec `≥ ±1.5 mm`); fine resolution `≤ 0.10 mm` per `1/8` turn; **re-seating repeatability `≤ 0.03 mm`**; heater clearance `≥ 15.0 mm`. | Range `< ±1.5 mm`, loose/unbound spring, repeatability `> 0.05 mm`, or plate binds thermally when nudged along V-groove/Flat. |
| **T4** | **3-Screw Sync (20 Full Z Cycles) & Unpowered Drop (`TST-063`)** | (a) Tram plate within `0.05 mm` across `FL`, `FR`, `RC`. Measure & record Z height at all 3 corners at `Z = 10 mm`. Run **20 consecutive full Z cycles** (`Z = 0 ↔ 300 mm` at `8 mm/s`, `100 mm/s²` accel, with `+1.5 kg` dummy print weight centered on plate; Z A4988 set to `I_trip = 1.15–1.20 A`). Re-measure all 3 corners at `Z = 10 mm`. (b) At `Z = 150 mm` (with `+1.5 kg` weight), cut Z motor power and record bed drop distance/speed onto rubber bottom bumpers (`REQ-FW-004` is primary hold; bed drops AWAY from nozzle = safe). (c) Pull each T8 screw upward with `20 N` at KFL08 slot extremes to verify `RSK-009` `Ø24` washer + `ZAX_KFL08_Backing_Plate` (`7.00 mm` overlap) hard stop. | (a) **Corner height drift `ΔZ ≤ 0.05 mm`** between any two corners after 20 full cycles (0 tooth skip; 1 tooth = `0.40 mm`); (b) **Firmware idle hold `= 0.0 mm`**, and unpowered drop controlled/non-damaging onto rubber bumpers (if hard slam / uncontrolled drop, trigger **`T8×4` 2-start fallback**); (c) **T8 upward lift `≤ 0.6 mm`** (hard-stopped by `Ø24` washer against `Ø10` backing plate). | Any corner drift `> 0.05 mm`, T8 screw lifts `> 1.0 mm`, or unpowered drop damages carriage/bumpers (switch to `T8×4` fallback). |

---

## Sign-Off Record
| Measured Metric | Recorded Value | Pass / Fail | Notes (e.g. actual `KFL08` height `PROV_KFL08_H`, measured belt `m` g/m) |
|---|---|---|---|
| Actual `KFL08` height (`RSK-010`) | _______ mm | — | Compare vs `12.0 mm` nominal (`39 mm` carriage margin) |
| Z belt length & mass `m` | _______ mm / _____ g/m | — | Target `f = _______ Hz` at `28 N` |
| T1: `F_drag` (belt ON / OFF) & spike | _____ N / _____ N / _____ N | PASS / FAIL | Binding spots: `_______` |
| T2: Oldham XY float (FL/FR/RC) & Z play | ±___ / ±___ / ±___ mm; ___ mm | PASS / FAIL | Nut spin: `None / Fail` |
| T3: Tram range & repeatability | ±_____ mm / _____ mm | PASS / FAIL | Phase 2 heater gap: `_____ mm` |
| T4: 20-cycle corner drift & unpowered drop | _____ mm / _____ mm in 60 s | PASS / FAIL | Upward lift stop: `_____ mm` |
