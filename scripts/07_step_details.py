import json
from pathlib import Path

ROOT = Path(r"d:\NextCloud\Documents\Jiddat3D\3DPrinting\JXY2-300")
out = []
for bid in ["B01", "B02", "B05", "B07", "B08", "B09", "B10", "B12", "B14", "B16", "B17", "B18", "B20", "B22"]:
    d = json.loads((ROOT / f"work/measurements/{bid}.json").read_text(encoding="utf-8"))
    out.append(f"=== {bid} {d['folder']} ===")
    for s in d["steps"][:3]:
        out.append(f"  {s['name']} | units={s.get('units_raw')} | prods={s.get('unique_product_count')}")
        sp = s.get("sample_products", [])
        if sp:
            out.append("    sample: " + "; ".join(sp[:25]))
out_path = ROOT / "work/step_details.txt"
out_path.write_text("\n".join(out), encoding="utf-8")
print(f"WROTE {out_path} ({len(out)} lines)")
