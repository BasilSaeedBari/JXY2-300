# JXY2-300 Toolhead Attribution & License Notice

The JXY2-300 **High-Definition 2-Part Voron Clamshell Bowden Toolhead** (`cad/TOOL/TOOL_HD_Clamshell.sc`, `cad/TOOL/JXY2-300_toolhead.sc`, `cad/TOOL/JXY2-300_toolhead.step`, and `cad/TOOL/stl/TOOL_Rear_Carriage.stl` + `TOOL_Front_Cowl.stl`) is licensed under the **GNU General Public License v3.0 (`GPL-3.0`)** and adapts architecture, clearances, and design language from the following open-source projects:

1. **Voron Design — Voron Legacy & Voron StealthBurner**
   - **Author:** Voron Design (`VoronDesign`)
   - **Source:** https://github.com/VoronDesign/Voron-Legacy (`VORON_Legacy_Assembly.step`) & Voron StealthBurner architecture (`GPL-3.0`)
   - **License:** GNU General Public License v3.0 (`GPL-3.0`)
   - **Derived Elements:** Vertical split-clamshell E3D V6 groove-mount clamping tolerances (`Ø16.20 mm` collars / `Ø12.40 mm` groove / `25.4 mm` bolt pitch), stacked front-intake `4010` + `5015` vertical packaging, open-backed zero-support twin converging side ducts sealed by the mating carriage wall, and faceted chamfered Voron front-cowl styling.

2. **Dragon Burner v8**
   - **Author:** `chirpy2605`
   - **Source:** https://github.com/chirpy2605/voron/tree/main/V0/Dragon_Burner (`Dragon_Burner_v0.2_v8.step`)
   - **License:** GNU General Public License v3.0 (`GPL-3.0`)
   - **Derived Elements:** Monolithic low-part-count cowl philosophy, `2.0 mm` nominal duct/shell wall thicknesses, crisp `45°` faceted brow/cheek bevels, and snug-fit internal fan retention pockets.

3. **BearExxa v1 (Bear Extruder and X-Axis)**
   - **Author:** Grégoire Saunier (`gregsaun`)
   - **Source:** https://github.com/gregsaun/bear_extruder_and_x_axis (`bear_extruder_x_axis_mk3s.step`, `nozzle_fan_duct.stl`)
   - **License:** GNU General Public License v3.0 (`GPL-3.0`)
   - **Derived Elements:** `45 mm` C-C Prusa i3 X-rod spacing standard, `100%` M3 standard hex-nut captive pockets (zero brass heat-set inserts), exact `5015` outlet-to-nozzle `~3.1×` duct convergence benchmark (`234 → 76 mm²`, `+1.5 mm` above nozzle tip), and E3D V6 11-fin heatsink envelope.

4. **BFPTouch (Reference COTS Probe Interface)**
   - **Author:** Bruno Porto
   - **Source:** https://www.printables.com/model/454827 (`Inspiration/BFPTouch/BFPTouch_Main_M3_Nut.stp`, `reuse/01_must/PRB/bfptouch/`)
   - **License:** Creative Commons Attribution 4.0 International (`CC BY 4.0`)
   - **Usage:** Exact `24.5 × 23.9 × 46.5 mm` body + `+8.5 mm` rear optical PCB connector keep-out and `18.000 mm` top M3 mounting pitch integrated cleanly onto `TOOL_Rear_Carriage` (`+X` side, pin at `(+19.50, +1.75 mm)`, isolated from `4010` exhaust by the solid `+X` thermal baffle wall).
