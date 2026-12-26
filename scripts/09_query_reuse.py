import csv
from pathlib import Path

ROOT = Path(r"d:\NextCloud\Documents\Jiddat3D\3DPrinting\JXY2-300")
with open(ROOT / "lookup/parts.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

kws = ["bfp","625","nema17","ramp","lm8uu","leadscrew","kinemat","3-point","bed-z","bed_z","wobble","v6","e3d","wade","bmg","extruder","joiner","idler","tensioner","carriage","plate42"]
out = []
for b in ["B02", "B08", "B18", "B19", "B15", "B09", "B07", "B10", "B05", "B12"]:
    hits = [r for r in rows if r["build"] == b and any(k in r["name"].lower() for k in kws)]
    out.append(f"=== {b} ({len(hits)} hits) ===")
    for h in hits[:20]:
        out.append(f"  {h['id']} | {h['name'][:48]:48s} | {h['process']:18s} | {h['dimensions_mm'][:42]}")

(ROOT / "work/reuse_query.txt").write_text("\n".join(out), encoding="utf-8")
print(f"Wrote work/reuse_query.txt ({len(out)} lines)")
