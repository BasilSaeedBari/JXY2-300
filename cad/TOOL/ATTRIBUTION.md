# JXY2-300 Toolhead Attribution & License Notice

The JXY2-300 **High-Definition 2-Part `4020` Voron Clamshell Bowden Toolhead** (`cad/TOOL/TOOL_HD_Clamshell.sc`, `cad/TOOL/JXY2-300_toolhead.sc`, `cad/TOOL/JXY2-300_toolhead.step`, and `cad/TOOL/stl/TOOL_Rear_Carriage.stl` + `TOOL_Front_Cowl.stl`) is licensed under the **GNU General Public License v3.0 (`GPL-3.0`)** and adapts architecture, clearances, and design language from the following open-source projects:

1. **Voron Design — Voron Legacy, Voron DownDraft & Voron StealthBurner**
   - **Author:** Voron Design (`VoronDesign`)
   - **Source:** https://github.com/VoronDesign/Voron-Legacy (`VORON_Legacy_Assembly.step`, `Voron_DownDraft.sc`) & Voron StealthBurner architecture (`GPL-3.0`)
   - **License:** GNU General Public License v3.0 (`GPL-3.0`)
   - **Derived Elements:** Vertical split-clamshell E3D V6 groove-mount clamping tolerances (`Ø16.20 mm` collars / `Ø12.40 mm` groove / `25.4 mm` bolt pitch), true `Y = 0.0` split-clamshell architecture, `4010` / `4020` snug-fit pocket clearances (`+0.15–0.20 mm`), `1.4–1.6 mm` duct wall standards, and faceted chamfered Voron front-cowl styling.

2. **Dragon Burner v8**
   - **Author:** `chirpy2605`
   - **Source:** https://github.com/chirpy2605/voron/tree/main/V0/Dragon_Burner (`Dragon_Burner_v0.2_v8.step`)
   - **License:** GNU General Public License v3.0 (`GPL-3.0`)
   - **Derived Elements:** Monolithic low-part-count cowl philosophy, crisp `45°` faceted brow/cheek bevels, and snug-fit internal fan retention pockets.

3. **BearExxa v1 (Bear Extruder and X-Axis)**
   - **Author:** Grégoire Saunier (`gregsaun`)
   - **Source:** https://github.com/gregsaun/bear_extruder_and_x_axis (`bear_extruder_x_axis_mk3s.step`)
   - **License:** GNU General Public License v3.0 (`GPL-3.0`)
   - **Derived Elements:** `45 mm` C-C Prusa i3 X-rod spacing standard, `100%` M3 standard hex-nut captive pockets (zero brass heat-set inserts), `45°` teardrop-peaked horizontal bearing bores, and E3D V6 11-fin heatsink envelope.

4. **BFPTouch (Reference COTS Probe Interface)**
   - **Author:** Bruno Porto
   - **Source:** https://www.printables.com/model/454827 (`Inspiration/BFPTouch/BFPTouch_Main_M3_Nut.stp`, `reuse/01_must/PRB/bfptouch/`)
   - **License:** Creative Commons Attribution 4.0 International (`CC BY 4.0`)
   - **Usage:** Exact `24.5 × 23.9 × 46.5 mm` body + real `TowerPro SG90` servo (`11.8 × 31.9 × 29.9 mm`, user reference `Servo TowerPro 9g SG90.sc`) + `+8.5 mm` rear optical PCB connector keep-out and `18.000 mm` top M3 mounting pitch integrated cleanly onto `TOOL_Rear_Carriage` (`+X` side, pin at `(+24.00, -1.50 mm)`, 100% isolated from `4010` exhaust by the sealed `45°` `+X` thermal baffle wall).

5. **Hero Me Gen7 Release V4 (Aerodynamic Benchmark Reference ONLY — Clean-Room Native CAD)**
   - **Author:** MediaMan3D (`Hero Me Gen7`)
   - **License:** Creative Commons Attribution-NonCommercial-ShareAlike (`CC BY-NC-SA`)
   - **License Hygiene Note:** **ZERO Hero Me Gen7 STL meshes, CAD solids, or files were imported, copied, or derived into JXY2-300 STLs/STEPs.** Hero Me Gen7 (`HMG7.4 Standard Single 4020L/W Left Duct V3.stl`, `HMG6-single/dual-4020.stl`, `HMG7.2 Universal Base V2.stl`) was measured strictly as an **aerodynamic/CFD benchmark reference** (duct convergence ratio `~7.06:1`, downward exit angle `~31°–32°`, nozzle radial standoff, and tight E3D V6 fin shroud clearance) for clean-room native parametric SolidCraft CAD released under JXY2-300's `GPL-3.0`.
