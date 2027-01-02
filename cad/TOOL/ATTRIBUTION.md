# JXY2-300 Toolhead Attribution & License Notice

The JXY2-300 4-part monolithic Bowden toolhead (`cad/TOOL/JXY2-300_toolhead.sc`, `cad/TOOL/JXY2-300_toolhead.step`, and `cad/TOOL/stl/*.stl`) is licensed under the **GNU General Public License v3.0 (`GPL-3.0`)** and incorporates geometry and design features adapted from the following open-source projects:

1. **BearExxa v1 (Bear Extruder and X-Axis)**
   - **Author:** Grégoire Saunier (`gregsaun`)
   - **Source:** https://github.com/gregsaun/bear_extruder_and_x_axis (`bear_extruder_x_axis_mk3s.step`)
   - **License:** GNU General Public License v3.0 (`GPL-3.0`)
   - **Derived Elements:** `45 mm` C-C vertical X-rod spacing architecture, monolithic carriage + E3D V6 groove-mount layout, `-X` `4010` axial hotend fan & front `-Y` `5015` vertical blower packaging, M3 captive hex-nut hardware philosophy (zero heat-set inserts), quick-swap front V6 service cap, and tucked horseshoe wrap-around `TOOL_Nozzle_Fan_Duct` part-cooling geometry (stripped of direct-drive Bondtech gears, NEMA 17 extruder flange, filament sensor, and Cartesian X-ends for Bowden CoreXY use).

2. **Voron Legacy**
   - **Author:** Voron Design
   - **Source:** https://github.com/VoronDesign/Voron-Legacy (`a_belt_clip_x2.stl`, `VORON_Legacy_Assembly.step`)
   - **License:** GNU General Public License v3.0 (`GPL-3.0`)
   - **Derived Elements:** Co-linear 4-point CoreXY GT2 6 mm toothed lock-in belt-clamp geometry (`2.0 mm` pitch teeth engaging the `+Y` belt teeth inside the `26 mm` inter-bearing zone of `TOOL_Rear_Clamp_Back`).

3. **BFPTouch (Reference COTS Probe Interface)**
   - **Author:** Bruno Porto
   - **Source:** https://www.printables.com/model/454827 (`reuse/01_must/PRB/bfptouch/`)
   - **License:** Creative Commons Attribution 4.0 International (`CC BY 4.0`)
   - **Usage:** Standard `18.0 mm` top M3 mounting interface and `24.5 × 23.9 × 46.5 mm` BREP envelope (`B02`) integrated onto `TOOL_Unibody_Core` (`+X` side, shielded by the solid thermal exhaust baffle).
