import csv
import hashlib
import os
import sys
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(r"d:\NextCloud\Documents\Jiddat3D\3DPrinting\JXY2-300")
INSP = ROOT / "Inspiration"
LOOKUP = ROOT / "lookup"
WORK = ROOT / "work"
LOOKUP.mkdir(parents=True, exist_ok=True)
WORK.mkdir(parents=True, exist_ok=True)

# Assign stable build IDs B01..B22 (sorted alphabetically, keeping Extras separate)
FOLDER_CLASS = {
    "BatonCoreXY": ("B01", "full_printer"),
    "BFPTouch": ("B02", "subsystem"),
    "BoxR": ("B03", "full_printer"),
    "BugBu 310": ("B04", "full_printer"),
    "CoreBot V2": ("B05", "full_printer"),
    "CoreXYCube": ("B06", "full_printer"),
    "Darwin Evo 3D": ("B07", "full_printer"),
    "Extras": ("B08", "other"),
    "ForkLIFT": ("B09", "full_printer"),
    "HEVOrt": ("B10", "full_printer"),
    "HyperCube": ("B11", "full_printer"),
    "Kraken-K2": ("B12", "full_printer"),
    "MakerBoxReplicator": ("B13", "full_printer"),
    "RatRig": ("B14", "full_printer"),
    "Shoaib Khan CoreXY 3d": ("B15", "full_printer"),
    "SimpleCore": ("B16", "full_printer"),
    "SM-100": ("B17", "full_printer"),
    "SolidCore CoreXY": ("B18", "full_printer"),
    "Square 3 (CoreXY 3d printer)": ("B19", "full_printer"),
    "The 100 space edition": ("B20", "full_printer"),
    "Triple Z mod for Ender 5 S1 belt driven": ("B21", "subsystem"),
    "Voron": ("B22", "full_printer"),
}

READABLE_EXTS = {
    ".stl", ".step", ".stp", ".dxf", ".svg", ".sc",
    ".pdf", ".xlsx", ".csv", ".md", ".txt", ".json",
    ".yml", ".yaml", ".cfg", ".conf", ".ini", ".py", ".scad",
    ".js", ".css", ".htm", ".html", ".xml", ".curaprofile",
    ".gcode", ".mtr", ".zip",
}
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".ico"}
UNREADABLE_CAD_EXTS = {".sldprt", ".sldasm", ".f3z", ".f3d", ".skp"}

def classify_role(rel_path: str, ext: str) -> str:
    lp = rel_path.lower()
    if ext in {".stl", ".step", ".stp", ".sc", ".sldprt", ".sldasm", ".f3z", ".f3d", ".skp", ".scad"}:
        if "asm" in lp or "assembly" in lp or "full" in lp or ext in {".sldasm", ".f3z"}:
            return "cad_assembly"
        return "cad_part"
    if ext in {".dxf", ".svg"}:
        return "2d_profile"
    if ext in {".xlsx", ".csv"} and ("bom" in lp or "bill" in lp or "part" in lp or "hardware" in lp or "fastener" in lp):
        return "bom"
    if ext in {".xlsx", ".csv"}:
        return "spreadsheet"
    if ext == ".pdf":
        return "doc_pdf"
    if ext in {".md", ".txt"}:
        if "license" in lp or "copying" in lp:
            return "license"
        if "bom" in lp:
            return "bom"
        return "doc_text"
    if ext in {".cfg", ".conf", ".ini", ".curaprofile", ".gcode", ".mtr"}:
        return "config_firmware"
    if ext in {".json"}:
        return "data_json"
    if ext in {".zip", ".7z", ".rar", ".tar", ".gz"}:
        return "archive"
    if ext in IMAGE_EXTS:
        return "image"
    if ext in {".htm", ".html", ".js", ".css", ".xml", ".woff2", ".ttf"}:
        return "web_asset"
    if ext in {".py"}:
        return "script"
    return "other"

def is_readable(ext: str) -> str:
    if ext in UNREADABLE_CAD_EXTS:
        return "no"
    if ext in {".stl", ".step", ".stp", ".dxf", ".svg", ".sc", ".xlsx", ".csv", ".md", ".txt", ".json", ".yml", ".yaml", ".cfg", ".conf", ".ini", ".py", ".scad", ".zip", ".pdf", ".xml", ".htm", ".html", ".gcode"}:
        return "yes"
    if ext in IMAGE_EXTS:
        return "image"
    if ext in {".woff2", ".ttf", ".ico", ".js", ".css"}:
        return "asset"
    return "unknown"

def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()[:16]

rows = []
file_idx = 0
folder_stats = defaultdict(lambda: {"files": 0, "size": 0, "exts": Counter(), "archives": [], "unreadable": []})
keyword_hits = defaultdict(list)
keywords = ["hypercube", "herator", "hevort", "ratrig", "rat rig", "v-core", "vcore"]

for folder in sorted(p for p in INSP.iterdir() if p.is_dir()):
    name = folder.name
    build_id, fclass = FOLDER_CLASS.get(name, ("B99", "other"))
    for p in sorted(folder.rglob("*")):
        if not p.is_file():
            continue
        file_idx += 1
        fid = f"F{file_idx:04d}"
        rel = p.relative_to(ROOT).as_posix()
        ext = p.suffix.lower()
        size = p.stat().st_size
        h = sha256_file(p)
        role = classify_role(rel, ext)
        readable = is_readable(ext)

        rows.append({
            "id": fid,
            "build": build_id,
            "folder": name,
            "folder_class": fclass,
            "path": rel,
            "type": ext or "(none)",
            "size_bytes": size,
            "hash": h,
            "role": role,
            "readable": readable,
        })

        st = folder_stats[name]
        st["files"] += 1
        st["size"] += size
        st["exts"][ext or "(none)"] += 1
        if ext in {".zip", ".f3z", ".7z", ".rar"}:
            st["archives"].append(rel)
        if readable == "no":
            st["unreadable"].append(ext)

        lp = rel.lower()
        for kw in keywords:
            if kw in lp:
                if len(keyword_hits[kw]) < 15:
                    keyword_hits[kw].append(rel)

        # Inspect zip archives and extract into work/<build_id>/<zip_stem>
        if ext == ".zip":
            dest = WORK / build_id / p.stem
            dest.mkdir(parents=True, exist_ok=True)
            try:
                with zipfile.ZipFile(p, "r") as zf:
                    names = zf.namelist()
                    for zn in names:
                        lzn = zn.lower()
                        for kw in keywords:
                            if kw in lzn and len(keyword_hits[kw]) < 15:
                                keyword_hits[kw].append(f"{rel}::{zn}")
                    zf.extractall(dest)
            except Exception as e:
                print(f"WARN: failed to extract {rel}: {e}")

out_csv = LOOKUP / "files.csv"
with open(out_csv, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["id","build","folder","folder_class","path","type","size_bytes","hash","role","readable"])
    w.writeheader()
    w.writerows(rows)

print(f"WROTE {out_csv} ({len(rows)} files)")
print("\nFOLDER SUMMARY:")
for name in sorted(FOLDER_CLASS.keys()):
    bid, fclass = FOLDER_CLASS[name]
    st = folder_stats[name]
    mb = st["size"] / (1024*1024)
    unr = dict(Counter(st["unreadable"]))
    print(f"  {bid} | {fclass:12s} | {name:40s} | {st['files']:4d} files | {mb:6.1f} MB | archives:{len(st['archives'])} | unreadable:{unr}")

print("\nKEYWORD HITS (sampled):")
for kw in keywords:
    hits = keyword_hits[kw]
    print(f"  {kw}: {len(hits)} sample hits" + (f" (e.g. {hits[0]})" if hits else ""))

print("\nARCHIVES FOUND:")
for name in sorted(FOLDER_CLASS.keys()):
    for a in folder_stats[name]["archives"]:
        print(f"  {a}")
