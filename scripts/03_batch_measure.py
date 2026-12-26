"""Batch measure all readable STL, DXF, and STEP files listed in lookup/files.csv.

Also measures extracted zip contents under work/<build_id>/.
Outputs:
- work/measurements/<build_id>.json
- work/measurements/summary.json
"""
import csv
import importlib.util
import json
import os
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(r"d:\NextCloud\Documents\Jiddat3D\3DPrinting\JXY2-300")
LOOKUP = ROOT / "lookup"
OUT_DIR = ROOT / "work" / "measurements"
OUT_DIR.mkdir(parents=True, exist_ok=True)

spec = importlib.util.spec_from_file_location("measure_common", ROOT / "scripts" / "02_measure_common.py")
mc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mc)

target_builds = set(sys.argv[1:]) if len(sys.argv) > 1 else None

by_build = defaultdict(list)
with open(LOOKUP / "files.csv", "r", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        if target_builds and row["build"] not in target_builds:
            continue
        by_build[row["build"]].append(row)

summary = {}
for bid in sorted(by_build.keys()):
    rows = by_build[bid]
    folder_name = rows[0]["folder"] if rows else bid
    data = {
        "build": bid,
        "folder": folder_name,
        "stls": [],
        "dxfs": [],
        "steps": [],
        "scs": [],
        "xlsxs": [],
        "docs": [],
        "unreadable_cad": [],
        "scale_hint": "N/A",
    }
    sizes_list = []

    for r in rows:
        p = ROOT / r["path"]
        ext = r["type"].lower()
        if ext == ".stl":
            try:
                m = mc.measure_stl(p)
                m["id"] = r["id"]
                m["path"] = r["path"]
                m["name"] = p.name
                if "size_mm" in m:
                    sizes_list.append(m["size_mm"])
                data["stls"].append(m)
            except Exception as e:
                data["stls"].append({"id": r["id"], "path": r["path"], "name": p.name, "error": str(e)})
        elif ext == ".dxf":
            try:
                m = mc.measure_dxf(p)
                m["id"] = r["id"]
                m["path"] = r["path"]
                m["name"] = p.name
                data["dxfs"].append(m)
            except Exception as e:
                data["dxfs"].append({"id": r["id"], "path": r["path"], "name": p.name, "error": str(e)})
        elif ext in {".step", ".stp"}:
            try:
                m = mc.inspect_step_text(p)
                m["id"] = r["id"]
                m["path"] = r["path"]
                m["name"] = p.name
                data["steps"].append(m)
            except Exception as e:
                data["steps"].append({"id": r["id"], "path": r["path"], "name": p.name, "error": str(e)})
        elif ext == ".sc":
            data["scs"].append({"id": r["id"], "path": r["path"], "name": p.name, "size_bytes": int(r["size_bytes"])})
        elif ext == ".xlsx":
            try:
                wb = mc.read_xlsx(p)
                data["xlsxs"].append({
                    "id": r["id"],
                    "path": r["path"],
                    "name": p.name,
                    "sheets": {k: len(v) for k, v in wb.items()},
                })
            except Exception as e:
                data["xlsxs"].append({"id": r["id"], "path": r["path"], "name": p.name, "error": str(e)})
        elif ext in {".pdf", ".md", ".txt", ".csv", ".yml", ".yaml", ".cfg", ".conf", ".scad", ".json"}:
            data["docs"].append({"id": r["id"], "path": r["path"], "name": p.name, "type": ext, "size_bytes": int(r["size_bytes"])})
        elif r["readable"] == "no":
            data["unreadable_cad"].append({"id": r["id"], "path": r["path"], "name": p.name, "type": ext})

    data["scale_hint"] = mc.detect_stl_scale_hint(sizes_list)
    total_stl_vol = sum(s.get("volume_mm3", 0.0) for s in data["stls"] if "volume_mm3" in s)
    unique_stl_hashes = len({r["hash"] for r in rows if r["type"].lower() == ".stl"})

    out_path = OUT_DIR / f"{bid}.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    summary[bid] = {
        "folder": folder_name,
        "stl_count": len(data["stls"]),
        "stl_unique_hash": unique_stl_hashes,
        "stl_total_vol_cm3": round(total_stl_vol / 1000.0, 1),
        "scale_hint": data["scale_hint"],
        "dxf_count": len(data["dxfs"]),
        "step_count": len(data["steps"]),
        "sc_count": len(data["scs"]),
        "xlsx_count": len(data["xlsxs"]),
        "doc_count": len(data["docs"]),
        "unreadable_cad": len(data["unreadable_cad"]),
    }
    print(f"{bid} | {folder_name:38s} | STL:{len(data['stls']):3d} (uniq:{unique_stl_hashes:3d}, {total_stl_vol/1000.0:7.1f} cm3, {data['scale_hint']}) | DXF:{len(data['dxfs']):2d} | STEP:{len(data['steps']):2d} | SC:{len(data['scs']):2d} | XLSX:{len(data['xlsxs']):2d} | UNREAD:{len(data['unreadable_cad']):3d}")

sum_path = OUT_DIR / "summary.json"
with open(sum_path, "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2)
print(f"\nWROTE {sum_path}")
