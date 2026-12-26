# PROGRESS — Reference Printer Inventory & Measurement

Updated: 2026-12-26

## Done
- **Inventory (`scripts/01_inventory.py`):** 4,660 files across 22 folders (`B01`–`B22`) hashed and indexed in `lookup/files.csv`.
- **Archive extraction:** 6 `.zip` archives from `B10` (`HEVOrt`) extracted to `work/B10/`.
- **Batch geometry measurement (`scripts/03_batch_measure.py`):** All readable STLs (1,769), DXFs (8), STEPs (66), and XLSXs (31) measured into `work/measurements/`. Every STL folder returned `LIKELY_MM`.
- **Price-free BOM extraction (`scripts/04_extract_boms.py`, `scripts/06_dump_facts.py`):** Extracted `B01`, `B07`, `B14`, and `B10` BOMs with all price columns excluded.
- **Structured outputs (`scripts/08_build_outputs.py`):** Generated `lookup/builds.csv` (22 rows), `lookup/parts.csv` (1850 rows), `lookup/evidence.csv` (118 rows), `lookup/INDEX.md`, and 22 dossiers in `builds/`.

## Verification / Cross-Checks (28 total, 28 PASSED)
1. **STL Method 2 (`scripts/05_crosscheck.py`):** **24/24 PASS** — origin-shifted tetrahedron volume & vertex bbox vs Method 1: max diff `0.0000%` volume, `0.0000 mm` bbox.
2. **SolidCraft BREP vs Python STL (2 parts):**
   - `B02 BFPTouch_Flag`: SolidCraft BREP `905.69 mm³` vs STL `905.82 mm³` (`0.015%` diff; bbox identical `16.869×16.000×9.200 mm`).
   - `B02 BFPTouch_Cover_Light`: SolidCraft BREP `1884.83 mm³` vs STL `1885.04 mm³` (`0.011%` diff).
3. **DXF Analytical Perimeter (2 parts):**
   - `B16 2-x-side_panels.dxf`: measured `1676.0 mm` == `2*(364+474)=1676.0 mm`.
   - `B16 top_panel.dxf`: measured `1456.0 mm` == `4*364=1456.0 mm`.

## Problems & Gaps
- **Missing reference:** `Herator2` is NOT present anywhere in `Inspiration/`.
- **Missing tools:** No `python` on PATH (used LibreOffice Python 3.13.18). Third-party Python libs (`trimesh`, `ezdxf`, `OCP`, `openpyxl`, `pypdf`) absent; used pure-Python parsers + SolidCraft MCP + PDF `read_file`.
- **Unreadable CAD logged (129 files):** 121 `.sldprt` + 1 `.sldasm` (`B13 MakerBoxReplicator`), 4 `.skp` (`B06 CoreXYCube`), 3 `.f3z` (`B07 Darwin Evo 3D`, `B18 SolidCore CoreXY`).
- **Missing referenced zips:** `310-parts-bom.zip` (`B04 BugBu 310`), `build.zip` (`B19 Square 3`).
- **Large STEP assemblies:** `point_bbox_mm` from ASCII `CARTESIAN_POINT` scan includes construction/axis origins and outliers (e.g. `B12`, `B20`, `B22`) and `B18` uses small/non-mm raw coords. True outer envelopes for STEP-only builds require SolidCraft BREP import & `measure`.
- **Bend counts:** Flat DXF panels (`B01`, `B16`) have 0 bends. Bent sheet-metal parts in `B17 SM-100` and `B03 BoxR` require SolidCraft unfold/inspection before recording bend counts and smallest flange.
