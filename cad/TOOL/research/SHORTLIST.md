# JXY2-300 Toolhead Shortlist & Recommendation

**Target Spec:** `45 mm` C-C vertical rods · `Ø10 mm` rods + `2× LM10LUU (Ø19 × 55 mm)` (`26 mm` clear inter-bearing gap) · CoreXY dual co-linear GT2 6 mm belts (~10–15 mm Z-pitch) · Bowden E3D V6 · `4010` axial + `5015` blower · `BFPTouch` (`|X_offset| ≤ 25 mm`) · M3/M5 hex nuts · keep-out `(-46 / +44 mm X, -28 mm Y front)` · **1–3 large rigid parts**, editable CAD, permissive open-source license.

---

## Ranking Summary

| Rank | Toolhead | License | CAD Source | Part Count (Bowden V6) | Heat-Sets | Native 45mm | Native CoreXY | 4010+5015+V6 | Width (X) |
|---|---|---|---|---|---|---|---|---|---|
| **#1 Winner** | **BearExxa v1** | **GPL-3.0** | `.f3z` + `.step` | **3–4** (stripped) | **None** | **Yes (45 mm)** | No (mod rear) | **Yes** | **52–65 mm** |
| **#2 Runner-Up** | **EVA 2.4.2** | **GPL-3.0** | Onshape + STL | 10–13 (6–8 w/ custom back) | **None** | No (MGN12) | **Yes** | **Yes (+ BLTouch)** | **44–61 mm** |
| **#3** | **Voron Legacy** | **GPL-3.0** | `.f3d` + `.step` | 13 (7–9 merged) | Yes | No (40 mm) | **Yes** | 4010+4020+V6 | **59–66 mm**\* |

*\*Excluding optional `84.9 mm` rear cable-chain wing (`bowden_adapter_rear.stl`).*  
*Honorable Mention (ultra-low part count): **Dragon Burner v8** (`GPL-3.0`, `24.7 MB` `.step`, **3–4 parts**), excluded from Top 3 solely due to `3010 + twin 4010` fan mismatch, heat-set inserts, and no BLTouch/BFPTouch mount.*

---

## #1 Winner — BearExxa v1 (`bearexxa-v1`)

**Why it wins:** Unbeatable balance of **unibody rigidity / lowest part count**, exact **45 mm C-C** geometry, exact **E3D V6 + 4010 + 5015** BOM, **zero heat-set inserts** (100% M3 hex/square/nyloc nuts), **GPL-3.0**, and full editable **`.f3z` + `.step`** right in GitHub. Stripping the Bondtech direct-drive cavity turns it into an ultra-stiff **3–4 part** Bowden toolhead (`monolithic carriage+V6 core`, `rear clamp cap`, `5015 duct`, `BFPTouch bracket` — or fuse the duct/probe mount to hit **2–3 printed parts**!).

**Local Reference Folder:** [bearexxa-v1](file:///d:/NextCloud/Documents/Jiddat3D/3DPrinting/JXY2-300/Inspiration/toolheads_45mm/bearexxa-v1)

### Reuse vs Modify File List
- **Reuse as-is (geometry/concept):**
  - `nozzle_fan_duct.stl` (from `bear_extruder_x_axis_mk3s.step`) — compact `46.0 × 39.0 × 18.0 mm` vertical-5015 part-cooling duct.
  - E3D V6 groove-mount pocket, 4010 heatsink fan plenum, and vertical 5015 mounting boss inside `extruder_body`.
  - M3 hex/square nut trap tolerances from `bear_extruder_x_axis.f3z`.
- **Modify in CAD:**
  - `x_carriage` & `x_carriage_back`: enlarge bearing cradles from `LM8UU (Ø15 mm)` → **`LM10LUU (Ø19 × 55 mm)`** keeping `45 mm C-C`; remove middle/lower Prusa 3-bearing layout in favor of symmetric 2× `LM10LUU`.
  - `x_carriage_back`: replace single Cartesian belt slot with **dual co-linear CoreXY GT2 6 mm belt clamps** (4 belt ends: A-L, A-R, B-L, B-R, ~10–15 mm Z-pitch) fitting inside the **26 mm inter-bearing gap** (borrow tooth-clamp geometry from `voron-legacy` `a_belt_clip_x2.stl` or `eva-2` `face_belt_grabber.stl`).
  - `extruder_body`: delete Bondtech gear cavity, NEMA17 motor flange, idler, and filament sensor; cap the top with an integrated **PC4-M10 / ECAS04 Bowden fitting** (and optionally fuse `x_carriage` + `extruder_body` into a single monolithic print!).
  - Replace 8 mm PINDA inductive ear with a **BFPTouch servo bracket** (`24.5 × 23.9 × 46.5 mm`, shielded from 4010 exhaust).
- **Drop completely:** `extruder_cover`, `extruder_idler`, `filament_sensor_cover`, `filament_sensor_lever`, `cable_guide_back_a/b`, `x_end_idler*`, `x_end_motor`.

### Footprint vs JXY2-300 Keep-Out `(-46 / +44 mm X, -28 mm Y front)`
- **Width (X):** Carriage `52.0 mm`, stripped body `~56–63 mm` (stock DD body `62.8 mm`, cover `65.1 mm`) — **≥ 25 mm margin** inside `90 mm` budget, leaving room to mount **BFPTouch** (`24.5 mm` wide) on one side at `|X_offset| ≈ 20–24 mm` without exceeding `-46 / +44 mm`.
- **Front Depth (Y):** Stripping the front Bondtech cover & stepper trims depth significantly; check `nozzle_fan_duct` (`39 mm` total depth centered around nozzle ≈ `~20–24 mm` forward) against **`-28 mm`**.

### Showstoppers to Verify in CAD
1. **26 mm inter-bearing belt gap:** Two GT2 6 mm belts + M3/M5 clamp ribs must fit cleanly between the `Ø19 mm` `LM10LUU` OD saddles (`45 − 19 = 26 mm` vertical center zone). Confirm minimum wall thickness between upper/lower bearing bores and belt teeth (target ≥ 2.5–3.0 mm).
2. **BFPTouch exhaust shielding & X-offset:** Verify `24.5 mm` servo body clears the vertical `5015` blower AND `4010` exhaust while keeping `|X_offset| ≤ 25 mm` and staying within `-46 / +44 mm`.
3. **55 mm `LM10LUU` length vs duct/probe clearance:** Confirm the `55 mm` bearing length does not block the nozzle-to-duct airflow path or rear belt clamp bolt access.

---

## #2 Runner-Up — EVA 2.4.2 (`eva-2`)

**Why it's #2:** The **only** GPL-3.0 design with an **exact out-of-the-box Phase 1 BOM match**: native CoreXY dual belts, Bowden, E3D V6, `4010` axial, single `5015` blower, BLTouch mount, and **zero heat-set inserts** (all M3 hex + M5 nyloc nuts). Loses #1 solely because it consists of **10–13 small bolted pieces** stock and its native CAD lives on **Onshape** (repo archived, superseded by NC-licensed EVA 3).

**Local Reference Folder:** [eva-2](file:///d:/NextCloud/Documents/Jiddat3D/3DPrinting/JXY2-300/Inspiration/toolheads_45mm/eva-2)

### Reuse vs Modify File List
- **Reuse as-is (export from Onshape links in `SOURCES.txt`):**
  - `TriHorn Duct Default.stl` (`60.7 × 16.1 × 48.0 mm`) — proven `5015` part-cooling duct.
  - `v6_face.stl` + `v6_face_clamp.stl` + `v6_support.stl` (`40.0 mm` wide) — E3D V6 groove mount + `4010` fan mount.
  - `bl_touch_mount.stl` (`13.3 × 33.0 × 19.0 mm`) — adapt hole spacing for BFPTouch.
- **Replace with 1 new monolithic part:**
  - Replace `back_corexy.stl` + `top_mgn12.stl` + `bottom_mgn12_short_duct.stl` + 2× `tension_slider_9mm_belt_M5.stl` with a **single monolithic 45 mm `LM10LUU` CoreXY backplate** exposing EVA's front 4-bolt pattern.
- **Drop / simplify:** `unversal_cable_mount.stl`, `cable_holder.stl`, M5 tension sliders (clamp GT2 6 mm directly into backplate).

### Footprint vs JXY2-300 Keep-Out
- **Width (X):** Core `44.1 mm`, `TriHorn` duct **`60.7 mm`** — leaves **~29 mm spare X** for BFPTouch (`|X_offset| ≤ 25 mm`).
- **Front Depth (Y):** Compact V6 front (`v6_face` `12 mm` + `4010` fan `10 mm` + `v6_support` `20.3 mm`) — verify nozzle Y centerline keeps front shroud inside **`-28 mm`**.

### Showstoppers to Verify in CAD
1. **Part-count stackup:** Even with a custom monolithic backplate, the stock front (`universal_face` + `v6_face` + `v6_face_clamp` + `v6_support` + `TriHorn` + `bl_touch_mount`) is still **6 bolted parts** — recommend Boolean-merging `v6_face + universal_face + v6_support` in Onshape/CAD before printing.
2. **BFPTouch vs BLTouch height/depth:** `bl_touch_mount.stl` is sized for a slim BLTouch (~11.5 mm thick); BFPTouch is **`24.5 × 23.9 × 46.5 mm`** — confirm servo body clearance against the 5015 blower and X-rods.
3. **Exporting clean STEPs:** EVA 2's Onshape links point to archived "bleeding-edge" workspaces; export frozen STEPs immediately and commit/archive them safely.

---

## #3 — Voron Legacy (`voron-legacy`)

**Why it's #3:** Best **native smooth-rod CoreXY** reference with full **GPL-3.0** `.f3d` + `.step` (`65.7 MB`, already local!). Proves co-linear dual GT2 belt clamping, Bowden E3D V6 packaging, and `4010` cooling on parallel smooth rods. Loses top two spots due to **40 mm C-C / 8 mm rods**, **4020 blower** (not 5015), **13 printed parts**, heat-set inserts, and inductive-only probe mount.

**Local Reference Folder:** [voron-legacy](file:///d:/NextCloud/Documents/Jiddat3D/3DPrinting/JXY2-300/Inspiration/toolheads_45mm/voron-legacy) (master STEP at [VORON_Legacy_Assembly.step](file:///d:/NextCloud/Documents/Jiddat3D/3DPrinting/JXY2-300/Inspiration/Voron/VORON_Legacy_Assembly.step))

### Reuse vs Modify File List
- **Reuse as-is (reference):** `a_belt_clip_x2.stl` (clean CoreXY GT2 clamping geometry), E3D V6 cartridge retention + Bowden adapter spacing (`printhead_front/rear_e3dv6`, `bowden_adapter_*`).
- **Modify in CAD:** Expand `x_carriage_left/right` rod spacing `40 → 45 mm` and bores `Ø15 → Ø19 mm` (`LM10LUU`); swap `4020` blower housing for a `5015` duct; replace `probe_retainer_bracket` with a BFPTouch mount; merge split halves (`left+right`, `printhead_rear+bowden`) to cut 13 parts down to ~4–5; swap heat-set bosses to M3 hex nut traps.
- **Drop:** `84.9 mm` cable-chain wing on `bowden_adapter_rear.stl`.

### Footprint vs JXY2-300 Keep-Out
- **Width (X):** `59.3 mm` (`blower_housing`) / `66.1 mm` (`a_hotend_fan_mount`) — fits inside `90 mm` budget if the `84.9 mm` rear cable wing is trimmed.
- **Front Depth (Y):** `printhead_front_e3dv6` (`38.5 mm` deep overall around rod/nozzle axis) — check nozzle-to-front-face distance against **`-28 mm`**.

### Showstoppers to Verify in CAD
1. **4020 → 5015 packaging:** A 5015 blower is taller/wider than Voron's integrated 4020 fan bay; requires a fresh duct shroud rather than a minor edit.
2. **Heat-set vs nut-trap wall thickness:** Converting Legacy's compact heat-set bosses to M3 hex nut traps may thicken the front shroud past `-28 mm`.
3. **High stock part count (13 pcs):** Significant CAD cleanup needed to hit the JXY2-300 target of 1–3 rigid monolithic prints.

---

## Recommended Next Step for CAD Team
Start from **BearExxa v1** (`bear_extruder_x_axis_mk3s.step` / `.f3z`) as the primary **45 mm unibody + 4010 + 5015 + V6 + hex-nut** base, and **borrow the dual co-linear GT2 6 mm belt-clamp teeth** directly from **Voron Legacy** (`a_belt_clip_x2.stl`) / **EVA 2.4.2** (`face_belt_grabber.stl`) inside the 26 mm inter-bearing gap between the two `Ø19 × 55 mm LM10LUU` saddles. Keep **EVA 2.4.2**'s `TriHorn` duct and `bl_touch_mount` as backup front modules if you prefer a swappable modular toolhead face later.
