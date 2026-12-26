"""Dump price-free BOM facts and DXF measurements to work/bom_facts_dump.txt."""
import json
from pathlib import Path

ROOT = Path(r"d:\NextCloud\Documents\Jiddat3D\3DPrinting\JXY2-300")
lines = []

# B01
d = json.loads((ROOT / "work/boms/B01.json").read_text(encoding="utf-8"))
lines.append("=== B01 Baton CoreXY (price-free col 0) ===")
for sn, sv in d["sheets"].items():
    lines.append(f"SHEET: {sn} ({sv['total_rows']} rows)")
    for r in sv["sample_rows"]:
        if r and r[0].strip():
            lines.append("  - " + r[0].strip())

# B07
d = json.loads((ROOT / "work/boms/B07.json").read_text(encoding="utf-8"))
lines.append("\n=== B07 Darwin Evo (Category | Name | Qty | UoM) ===")
sv = d["sheets"]["Sheet1"]
for r in sv["sample_rows"][3:]:
    if len(r) >= 4 and r[2].strip():
        uom = r[4].strip() if len(r) > 4 else ""
        lines.append(f"  [{r[1][:18]}] {r[2][:60]} | qty={r[3]} {uom}")

# B14
d = json.loads((ROOT / "work/boms/B14.json").read_text(encoding="utf-8"))
lines.append("\n=== B14 Rat Rig V-Core 4.0 (CURRENT, first 120 rows: QTY | SKU | Name) ===")
sv = d["sheets"]["CURRENT"]
for r in sv["sample_rows"][:120]:
    if len(r) >= 4 and (r[1].strip() or r[3].strip()):
        lines.append(f"  {r[1]:>6s} | {r[2]:12s} | {r[3][:70]}")

# B10 key BOMs
for bn in ["B10_frame", "B10_elec", "B10_BOM_ZR_V2.6", "B10_BOM_XY_STD", "B10_hdx"]:
    p = ROOT / "work/boms" / f"{bn}.json"
    if not p.exists():
        continue
    d = json.loads(p.read_text(encoding="utf-8"))
    lines.append(f"\n=== {bn} ({d['file']}) ===")
    for sn, sv in d["sheets"].items():
        if sv["total_rows"] == 0:
            continue
        lines.append(f"SHEET: {sn} ({sv['total_rows']} rows)")
        for r in sv["sample_rows"][:50]:
            cols = [c.strip()[:40] for c in r[:5] if c.strip()]
            if cols:
                lines.append("  " + " | ".join(cols))

# DXF metrics
lines.append("\n=== DXF MEASUREMENTS ===")
for bid in ["B10", "B13", "B16"]:
    d = json.loads((ROOT / "work/measurements" / f"{bid}.json").read_text(encoding="utf-8"))
    for dx in d["dxfs"]:
        lines.append(f"  {bid} | {dx['name']:44s} | bbox={dx.get('bbox_size_mm')} | cut={dx.get('cut_length_mm')} mm | circles={dx.get('circle_count')} | ents={dx.get('total_entities')}")

# STEP summary
lines.append("\n=== STEP SUMMARY (all builds) ===")
for bid in [f"B{i:02d}" for i in range(1, 23)]:
    p = ROOT / "work/measurements" / f"{bid}.json"
    if not p.exists():
        continue
    d = json.loads(p.read_text(encoding="utf-8"))
    for st in d["steps"]:
        lines.append(f"  {bid} | {st['name']:44s} | {st.get('file_size_mb')} MB | prods={st.get('unique_product_count')} | pt_bbox={st.get('point_bbox_mm')} | trunc={st.get('truncated_scan')}")

out = ROOT / "work" / "bom_facts_dump.txt"
out.write_text("\n".join(lines), encoding="utf-8")
print(f"WROTE {out} ({len(lines)} lines)")
