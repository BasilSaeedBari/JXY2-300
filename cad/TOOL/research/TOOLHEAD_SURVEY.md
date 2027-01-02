# JXY2-300 Toolhead Survey

**Date:** 2027-01-02  
**Target Machine Constraints:**
- **X-Axis:** 45 mm C-C vertical smooth rods, Ø10 mm rods, 2× `LM10LUU` (Ø19 × 55 mm) or `LM10UU` (Ø19 × 29 mm) — only **26 mm** clear between bearing ODs.
- **Kinematics:** CoreXY — 2 parallel GT2 6 mm belts (A & B, ~10–15 mm Z-pitch) clamping co-linearly (4 ends) inside the inter-bearing zone.
- **Phase 1 BOM:** 1.75 mm Bowden E3D V6 groove mount, 4010 axial hotend fan, 5015 part-cooling blower, BFPTouch servo probe (24.5 × 23.9 × 46.5 mm, `|X_offset| ≤ 25 mm`).
- **Keep-Out Budget:** `−46 / +44 mm` in X (**90 mm** total width), `−28 mm` in front of nozzle.
- **Priorities:** Monolithic / low printed part count (1–3 large rigid parts), M3/M5 hex nuts over heat-set inserts, editable CAD (`STEP` / `.f3d` / `.scad` / `.FCStd` / public Onshape), permissive open-source license (no NC/ND for Top 3).

Data below was verified directly against live GitHub repos, `LICENSE` files, BOM docs, STEP product trees, and measured STL bounding boxes (downloaded into `Inspiration/toolheads_45mm/`).

---

## 1. Native CoreXY Smooth-Rod / Modular Backplate Systems

### EVA 2.4.2 (`eva-2`) — **Runner-Up (#2)**
- **URL:** https://github.com/EVA-3D/eva-2 | Docs: https://2.eva-3d.page/
- **License:** **GPL-3.0** (verbatim on `step_files/index.html`: *"EVA is released under GPLv3"*; author asks for attribution/donation if commercialized). *Note: Repo is archived and superseded by EVA 3, which is CC BY-NC-SA 4.0.*
- **CAD Source:** Public Onshape documents (Bowden, E3D V6, BLTouch, cooling) + `stls.zip` (136 STLs). No single master STEP in GitHub.
- **Native Geometry:** MGN12 rail (not smooth rod), CoreXY dual co-linear GT2 belts (`back_corexy.stl`, `50.6 × 71.0 × 35.9 mm`).
- **Measured Width:** **44.1 mm** core (`universal_face`), **60.7 mm** (`TriHorn Duct Default.stl`) — comfortably inside 90 mm keep-out.
- **BOM Fit:** **Exact Phase 1 match** — `drives/bowden` + `hotends/v6` + `4010` axial + single `5015` blower + `bl_touch_mount.stl` + **zero heat-set inserts** (27× M3 hex nuts + 2× M5 nyloc nuts per official Bowden+V6 BOMs).
- **Part Count:** **10–13 separate STLs** (`top_mgn12`, `back_corexy`, 2× `tension_slider`, `bottom_mgn12_short_duct`, `TriHorn Duct Default`, `cable_holder`, `universal_face`, `unversal_cable_mount`, `face_belt_grabber`, `v6_face`, `v6_face_clamp`, `v6_support`, `bl_touch_mount`).
- **Pros:** Exact BOM match, native CoreXY belt clamping, zero heat-set inserts, narrow width, proven cooling ducts.
- **Cons / Mods Needed:** Requires designing a **brand-new monolithic 45 mm LM10LUU CoreXY backplate** to replace `back_corexy` + `top_mgn12` + `bottom_mgn12` + sliders; stock modular front still stacks ~6 small bolted pieces; Onshape-only source CAD (must export STEPs).

### Voron Legacy (`voron-legacy`) — **#3 Pick**
- **URL:** https://github.com/VoronDesign/Voron-Legacy
- **License:** **GPL-3.0** (verified `LICENSE`).
- **CAD Source:** `CAD/VORON_Legacy_Assembly.f3d` + `CAD/VORON_Legacy_Assembly.step` (**65.7 MB**, already local at [VORON_Legacy_Assembly.step](file:///d:/NextCloud/Documents/Jiddat3D/3DPrinting/JXY2-300/Inspiration/Voron/VORON_Legacy_Assembly.step)).
- **Native Geometry:** **40 mm C-C**, 8 mm smooth rods (`LM8UU` / `LM8LUU`), native CoreXY dual co-linear GT2 belts (`a_belt_clip_x2.stl`).
- **Measured Width:** `x_carriage_left/right` `44.1 mm` each; `printhead_front_e3dv6` `58.6 mm`; `a_blower_housing_front` `59.3 mm`; `a_hotend_fan_mount` `66.1 mm`; `bowden_adapter_rear` `84.9 mm` (cable-chain wing).
- **BOM Fit:** Native Bowden + E3D V6 + **4010 axial** hotend fan + **4020 radial blower** (not 5015) + inductive probe bracket (not BFPTouch) + M3 heat-set inserts.
- **Part Count:** **13 printed parts** stock (2 carriage halves, 2 belt clips, 2 V6 printhead halves, 2 blower housing halves, 1 hotend fan mount, 3 Bowden adapter pieces, 1 probe bracket).
- **Pros:** True native CoreXY smooth-rod architecture with full STEP/F3D and GPL-3.0; exact 4010 + Bowden V6 heritage; all main parts fit under 66.1 mm width.
- **Cons / Mods Needed:** Expand rod spacing `40 → 45 mm` and bores `Ø15 → Ø19 mm` (26 mm inter-bearing gap is actually *wider* than Legacy's 25 mm!); swap 4020 blower housing for 5015; swap inductive bracket for BFPTouch; convert heat-set bosses to hex nut traps if avoiding inserts; merge multi-piece printhead/adapter to cut part count.

### Voron 1.8 (`voron-1-8`)
- **URL:** https://github.com/VoronDesign/Voron-1 (`Voron1.8` branch)
- **License:** **GPL-3.0**.
- **CAD Source:** `CAD/Voron V1.8 Master Model v148.f3z` + `.step`.
- **Notes:** Adds `x_carriage_pivot_block` and multi-piece Afterburner Bowden/V6 modules (~12–14 parts), 4010 + 4020 blower, heat-set inserts. Superseded as a smooth-rod reference by Voron Legacy.

### ProosaXY (`proosaxy`)
- **URL:** https://github.com/SnakeOilXY/ProosaXY
- **License:** **GPL-3.0** (upstream Annex Sherpa Mini uses Annex license).
- **CAD Source:** `src/MAIN-ASSEMBLY.step.zip`, FreeCAD folder, and `Mods/Front belt tensioners/src/front-belt-tensioner-10mm-rod-assembly.step` (downloaded locally).
- **Notes:** Active Prusa MK3/S-to-CoreXY conversion blending BearExxa, Prusa MK3, EVA2, and Sherpa Mini — includes **10 mm rod / LM10LUU** upgrade STEPs! Great engineering reference for CoreXY 10 mm clamping even though its toolhead is DD-focused (Sherpa Mini) and multi-part.

### Constructive Realities HyperCube Evolution (`cr-hevo`)
- **URL:** https://github.com/constructiverealities/cr-hypercube-evolution (already local in `Inspiration/cr-hypercube-evolution/`)
- **License:** **CC-BY** (permissive, verified `README.md`).
- **CAD Source:** SpaceClaim `.scdoc` (editable in free DesignSpark Mechanical) + tagged release `.stp`.
- **Notes:** Includes native **10 mm `LM10UU` CoreXY X-shuttle** (`X - Shuttle Body - 10mm.scdoc`, `CustomExtruderMount_BLTouch+DualFan.scdoc`, `E3D V6 Hotend.scdoc`). Major drawbacks: proprietary SpaceClaim primary CAD format and non-45 mm HEVO rod spacing.

### HyperCube Evolution FreeCAD Port (`hevo-freecad`)
- **URL:** https://github.com/jvegaf/HyperCube-Evolution-FreeCAD
- **License:** **Apache-2.0** (most permissive license in this survey!).
- **CAD Source:** `assembly.FCStd` + `STP/X Carriage.stp` (406 KB, downloaded locally).
- **Notes:** Native FreeCAD + STEP, CoreXY smooth-rod, but last pushed 2017, 8 mm LM8UU, non-45 mm spacing, no modern 5015 or BFPTouch mount.

### HevORT (`hevort`)
- **URL:** https://github.com/MirageC79/HevORT (already local in `Inspiration/HEVOrt/`)
- **License:** **GPL-3.0** (verified `LICENSE`).
- **Notes:** High-performance CoreXY platform, but modern `PrintHead` targets MGN12 rails, direct-drive, and CPAP/high-flow hotends rather than 45 mm smooth rods or Bowden V6.

### Disqualified CoreXY Smooth-Rod Candidates
- **FuseBox2** (`alexyu132/fusebox2`, GPL-3.0): **STL-only** in repo, 8 mm rods, no probe mount.
- **Hyperfab / diegotrap** (`diegotrap/hypercube`, `.FCStd`, 10 mm `LM10LUU`): **NO LICENSE file** — legally unsafe for an open-source printer release; 2017 Titan DD design.
- **HEVO LM10 remixes** (`geoffsim`, `konstantinwall` on Thingiverse): **CC BY-NC** + **STL-only**.

---

## 2. Unibody Bowden 45 mm i3 Designs

### TNS E3D V6 Bowden Carriage — Adjustable / exezm0r BLTouch Cap (`tns-e3dv6-adj`)
- **URLs:** Original [thing:2099577](https://www.thingiverse.com/thing:2099577) | Adjustable [thing:2875176](https://www.thingiverse.com/thing:2875176) (`GrkMangas`) | BLTouch cap [thing:2796112](https://www.thingiverse.com/thing:2796112) (`exezm0r`)
- **License:** Thingiverse Creative Commons (exact NC/SA flag **must be verified** on live Thingiverse page before commercial/OS redistribution; Thingiverse returned bot-gated pages during automated fetch).
- **CAD Source:** `.f3d` linked by `GrkMangas`; `.step` + `.iges` provided by `exezm0r` on the BLTouch cap.
- **Geometry & BOM:** **44–47 mm C-C** (covers 45 mm!), 8 mm `LM8UU`, **Bowden E3D V6**, 3010/4010 hotend fan, 5015 blower, BLTouch cap, **3–4 printed parts**, M3 hex nuts.
- **Pros:** Minimalist low-part-count Bowden V6 blueprint at exact 45 mm C-C.
- **Cons / Mods Needed:** Unverified CC license (risk of NC flag), Cartesian single belt (needs dual co-linear CoreXY clamps), `Ø15 → Ø19 mm` bore enlargement, and no direct GitHub repo.

### Hero Me Gen7 (`hero-me-gen7`) — **Disqualified**
- **URL:** https://www.printables.com/model/39322-hero-me-gen-7-platform-release4
- **License / CAD:** **CC BY-NC-SA**; public downloads are **STL-only** (STEP files gated behind Patreon/Thangs). 7–10 bolted pieces + heat-set inserts.

---

## 3. Native Prusa MK3 / 45 mm Direct-Drive Systems

### BearExxa v1 — Bear Extruder & X-Axis (`bearexxa-v1`) — **Winner (#1)**
- **URL:** https://github.com/gregsaun/bear_extruder_and_x_axis
- **License:** **GPL-3.0** (verified `LICENSE`).
- **CAD Source:** `source/bear_extruder_x_axis.f3z` (24.7 MB) + `source/bear_extruder_x_axis_mk3s.step` (12.1 MB) — **both downloaded locally**.
- **Native Geometry:** Exact **45 mm C-C**, 8 mm rods (3× `LM8UU`), Cartesian single GT2 6 mm belt.
- **Measured Dimensions (STL BBox):**
  - `x_carriage.stl`: **52.0 × 89.0 × 22.4 mm**
  - `x_carriage_back.stl`: **52.0 × 80.2 × 7.8 mm**
  - `extruder_body.stl`: **62.8 × 94.5 × 27.0 mm** (unibody core)
  - `extruder_cover.stl`: **65.1 × 50.2 × 23.0 mm**
  - `nozzle_fan_duct.stl`: **46.0 × 39.0 × 18.0 mm**
- **BOM Fit:** Native **E3D V6 groove mount**, **4010 axial** hotend fan, vertical **5015 blower**, **zero heat-set inserts** (14× M3 hex + 4× M3 nyloc + 7× M3 square nuts per `manual/bom.md`).
- **Part Count:** **6 core DD parts** (`x_carriage`, `x_carriage_back`, `extruder_body`, `extruder_cover`, `extruder_idler`, `nozzle_fan_duct`). Stripped of Bondtech DD gears + filament sensor → **3–4 large rigid structural parts** (can even fuse carriage + Bowden V6 body!).
- **Pros:** Unibody stiffness, exact 45 mm C-C, exact 4010+5015+V6, zero heat-set inserts, active GPL-3.0 repo, native `.f3z` + `.step`, compact width (`65.1 mm` << `90 mm` budget).
- **Cons / Mods Needed:**
  - Enlarge `LM8UU` (`Ø15 mm`) bores → `LM10LUU` (`Ø19 mm`), leaving 26 mm between bearing ODs.
  - Replace single Cartesian rear belt slot (`x_carriage_back`) with **dual co-linear CoreXY GT2 belt clamps** (4 belt ends) inside the 26 mm inter-bearing zone.
  - Strip DD Bondtech cavity & motor boss to a simple top Bowden ECAS/PC4-M10 collet.
  - Replace PINDA 8 mm inductive bore with a **BFPTouch** servo bracket (`|X_offset| ≤ 25 mm`).

### Original Prusa i3 MK3S (`prusa-mk3s`)
- **URL:** https://github.com/prusa3d/Original-Prusa-i3 (`MK3S` branch)
- **License:** **Mixed** — repo root `LICENSE` is **GPL-2.0**, while `x-carriage.scad` header explicitly declares **GPL-3.0**.
- **CAD Source:** OpenSCAD (`.scad`) for X-carriage (`x-carriage.scad`, `x-carriage-back.scad`, `bearing.scad`, `print-fan-support.scad`); **STEP** (`.stp`) for extruder (`extruder-body.stp`, `extruder-cover.stp`, `fan-shroud.stp`). All downloaded locally.
- **Measured Width:** `x-carriage.stl` **52.0 mm**, `extruder-body.stl` **62.0 mm**, `extruder-cover.stl` **65.0 mm**.
- **Pros:** Parametric OpenSCAD X-carriage at exact 45 mm C-C, 4010 + 5015 + V6, zero heat-sets.
- **Cons:** Less rigid multi-piece extruder compared to BearExxa's unibody body, and mixed GPL-2.0/3.0 licensing. BearExxa v1 strictly dominates it.

### Disqualified Prusa / 45 mm DD Candidates
- **PitStop Extruder** (`mihaidesigns.com/pitstop/`): **CC BY-NC-SA** (NC blocks commercial-compatible OS release), heavy magnetic DD complexity unnecessary for Bowden.
- **Skelestruder** (`thing:2845416`): **STL-only** official release, DD geared extruder only.

---

## 4. Voron / Modern Compact Toolheads Adapted to 45 mm

### Dragon Burner v8 (`dragon-burner-v8`) — *Honorable Mention (Lowest Part Count)*
- **URL:** https://github.com/chirpy2605/voron/tree/main/V0/Dragon_Burner
- **License:** **GPL-3.0** (verified `LICENSE`).
- **CAD Source:** `Dragon_Burner_v0.2_v8.step` (**24.7 MB**, downloaded locally). Verified internal `PRODUCT` entries include `V6_Mount_Front/Back/Rear`, `Bowden_Mount`, and `Cowl`.
- **Part Count:** **3–4 compact printed parts** (+ custom 45 mm CoreXY backplate).
- **Pros:** Smallest/lightest modern GPL-3.0 toolhead with **real STEP**, native **E3D V6 groove mount**, and **Bowden** support.
- **Cons (BOM mismatch):** Uses **3010 hotend fan + twin 4010 blowers** (not 4010 + 5015), requires **6× M3 heat-set inserts**, **no BLTouch/BFPTouch** mount (Klicky/SlideSwipe/ZeroClick only), and requires a custom 45 mm LM10LUU CoreXY backplate. *Best option if JXY2-300 ever drops 5015/BFPTouch.*

### Voron StealthBurner + 45 mm X-Carriage (`voron-stealthburner-45mm`)
- **URLs:** [Voron-Stealthburner](https://github.com/VoronDesign/Voron-Stealthburner) (GPL-3.0, `.step`) + [Printables 1056786](https://www.printables.com/model/1056786-x-carriage-for-45mm-50mm-and-55mm-rod-distance-vo) (`made0fjello`, includes `.step` + `.f3d` for 45/50/55 mm rod spacing).
- **Cons:** Oversized/heavy DD-first toolhead (~75–85 mm wide, tight against 90 mm keep-out and `-28 mm` front budget), 8–12 parts, M3 heat-set inserts required, Cartesian carriage needs CoreXY belt redesign.

### Mini-Stealth (`mini-stealth`)
- **URL:** https://github.com/atrushing/Mini_Stealth
- **License:** **GPL-3.0**. Has a ready-made **45 mm Prusa X-carriage** (`Common_Parts/Prusa_x-carriages/`).
- **Cons:** Native CAD is **Blender `.blend` (mesh, via torrent)** — no parametric STEP/F3D/SCAD; twin 4010 blowers; **8× M3 heat-set inserts** on the Prusa backplate alone.

### AntHead (`anthead`)
- **URL:** https://github.com/PrintersForAnts/AntHead
- **License:** **GPL-3.0**. Has `Anthead_Bowden.step` + `Hotend_Base v31.step` (downloaded locally).
- **Cons:** Supports **TZ-V6** (not standard E3D V6 groove mount), **2510 axial + twin 4010 blowers**, heat-set inserts, no BLTouch/BFPTouch.

### Voron DownDraft (`voron-downdraft`)
- **URL:** https://github.com/VoronDesign/voron-downdraft (note `Inspiration/Voron/Toolhead/Voron_DownDraft.sc` already exists locally).
- **License:** **GPL-3.0**.
- **Cons:** **2510 hotend fan** + dual 4010 or dual 5015 (wide — X-travel loss warning right in README!), TZ-V6 v2 rather than groove-mount V6, high part count (8–12 pcs), heat-set inserts.

### Disqualified Modern Toolheads (Non-Commercial License)
- **EVA 3** (`EVA-3D/eva-main`): **CC BY-NC-SA 4.0** (verified `LICENCE`); also dropped native V6 mount.
- **Xol-Toolhead** (`Armchair-Heavy-Industries/Xol-Toolhead`): **CC BY-NC-SA 4.0** (verified `LICENSE`).
- **A4T** (`Armchair-Heavy-Industries/A4T`): **CC BY-NC-SA 4.0** (verified `LICENSE`).
- **Vz-Printhead Printed** (`VzBoT3D/Vz-Printhead-Printed`): **Non-Commercial** (verified `README.md`).
