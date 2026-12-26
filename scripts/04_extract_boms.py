"""Extract structured summaries from XLSX BOM files across builds into work/boms/."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(r"d:\NextCloud\Documents\Jiddat3D\3DPrinting\JXY2-300")
OUT = ROOT / "work" / "boms"
OUT.mkdir(parents=True, exist_ok=True)

spec = importlib.util.spec_from_file_location("measure_common", ROOT / "scripts" / "02_measure_common.py")
mc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mc)

targets = [
    ("B01", ROOT / "Inspiration/BatonCoreXY/Baton CoreXY.xlsx"),
    ("B07", ROOT / "Inspiration/Darwin Evo 3D/RepRap Darwin Evo Public BOM.xlsx"),
    ("B14", ROOT / "Inspiration/RatRig/PUBLIC BOM - Rat Rig V-Core 4.0.xlsx"),
    ("B10_frame", ROOT / "Inspiration/HEVOrt/bom/BOM_Frame_ElecExt.xlsx"),
    ("B10_elec", ROOT / "Inspiration/HEVOrt/bom/BOM_Electronics.xlsx"),
    ("B10_encl", ROOT / "Inspiration/HEVOrt/bom/BOM_Enclosure_AcidBee.xlsx"),
    ("B10_hdx", ROOT / "Inspiration/HEVOrt/bom/BOM_HDx_VezPrintHead_Metal.xlsx"),
]

# Also include any other BOM_*.xlsx in HEVOrt just as sheet summaries
hev_bom_dir = ROOT / "Inspiration/HEVOrt/bom"
if hev_bom_dir.exists():
    for p in sorted(hev_bom_dir.glob("*.xlsx")):
        if not any(t[1] == p for t in targets):
            targets.append((f"B10_{p.stem}", p))

for tag, path in targets:
    if not path.exists():
        print(f"MISSING: {path}")
        continue
    wb = mc.read_xlsx(path)
    out_obj = {"file": path.relative_to(ROOT).as_posix(), "sheets": {}}
    for sname, rows in wb.items():
        # Filter completely empty rows
        nonempty = [r for r in rows if any(c.strip() for c in r)]
        out_obj["sheets"][sname] = {
            "total_rows": len(nonempty),
            "sample_rows": nonempty[:200],  # cap for token safety; prices will be ignored when reporting
        }
    out_file = OUT / f"{tag}.json"
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(out_obj, f, indent=2)
    print(f"{tag:28s} | {path.name:42s} | sheets: " + ", ".join(f"{k}({v['total_rows']})" for k, v in out_obj["sheets"].items()))
