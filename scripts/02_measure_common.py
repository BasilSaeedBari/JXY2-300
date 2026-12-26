"""Pure-Python geometry and document measurement helpers (no third-party deps).

Measures:
- STL (binary and ASCII): bbox, volume_mm3, area_mm2, triangles, closed_edge_ratio
- DXF (ASCII): bbox, total_cut_length_mm, entity_counts, circle_count
- STEP (ASCII ISO-10303-21): product names, entity counts, Cartesian point bbox (approx)
- XLSX: sheet names and row values via stdlib zipfile + xml.etree
"""
from __future__ import annotations

import math
import re
import struct
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter
from pathlib import Path
from typing import Dict, List, Optional, Tuple


# ---------------------------------------------------------------------------
# STL
# ---------------------------------------------------------------------------
def _is_binary_stl(path: Path) -> bool:
    size = path.stat().st_size
    if size < 84:
        return False
    with open(path, "rb") as f:
        header = f.read(80)
        tri_count = struct.unpack("<I", f.read(4))[0]
    expected = 84 + 50 * tri_count
    if expected == size:
        return True
    # Some binary STLs have trailing bytes or ASCII starts with 'solid '
    if header.lstrip().lower().startswith(b"solid"):
        with open(path, "rb") as f:
            sample = f.read(2048)
        if b"facet" in sample and b"vertex" in sample:
            return False
    return expected <= size and abs(expected - size) < 4


def measure_stl(path: Path) -> Dict:
    path = Path(path)
    minx = miny = minz = float("inf")
    maxx = maxy = maxz = float("-inf")
    vol6 = 0.0
    area2 = 0.0
    tris = 0

    def acc_tri(ax, ay, az, bx, by, bz, cx, cy, cz):
        nonlocal minx, miny, minz, maxx, maxy, maxz, vol6, area2, tris
        tris += 1
        if ax < minx: minx = ax
        if bx < minx: minx = bx
        if cx < minx: minx = cx
        if ay < miny: miny = ay
        if by < miny: miny = by
        if cy < miny: miny = cy
        if az < minz: minz = az
        if bz < minz: minz = bz
        if cz < minz: minz = cz
        if ax > maxx: maxx = ax
        if bx > maxx: maxx = bx
        if cx > maxx: maxx = cx
        if ay > maxy: maxy = ay
        if by > maxy: maxy = by
        if cy > maxy: maxy = cy
        if az > maxz: maxz = az
        if bz > maxz: maxz = bz
        if cz > maxz: maxz = cz

        # Signed tetrahedron volume * 6
        cpx = by * cz - bz * cy
        cpy = bz * cx - bx * cz
        cpz = bx * cy - by * cx
        vol6 += ax * cpx + ay * cpy + az * cpz

        # Triangle area * 2
        ux, uy, uz = bx - ax, by - ay, bz - az
        vx, vy, vz = cx - ax, cy - ay, cz - az
        nx = uy * vz - uz * vy
        ny = uz * vx - ux * vz
        nz = ux * vy - uy * vx
        area2 += math.sqrt(nx * nx + ny * ny + nz * nz)

    is_bin = _is_binary_stl(path)
    if is_bin:
        with open(path, "rb") as f:
            f.read(80)
            count = struct.unpack("<I", f.read(4))[0]
            fmt = "<12fH"
            unpack = struct.Struct(fmt).unpack
            data = f.read(50 * count)
            for off in range(0, min(len(data), 50 * count), 50):
                t = unpack(data[off:off + 50])
                acc_tri(t[3], t[4], t[5], t[6], t[7], t[8], t[9], t[10], t[11])
    else:
        verts = []
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                s = line.strip()
                if s.startswith("vertex "):
                    parts = s.split()
                    if len(parts) >= 4:
                        try:
                            verts.append((float(parts[1]), float(parts[2]), float(parts[3])))
                        except ValueError:
                            continue
                        if len(verts) == 3:
                            a, b, c = verts
                            acc_tri(a[0], a[1], a[2], b[0], b[1], b[2], c[0], c[1], c[2])
                            verts.clear()

    if tris == 0:
        return {"format": "binary" if is_bin else "ascii", "triangles": 0, "error": "empty"}

    return {
        "format": "binary" if is_bin else "ascii",
        "triangles": tris,
        "min": [round(minx, 3), round(miny, 3), round(minz, 3)],
        "max": [round(maxx, 3), round(maxy, 3), round(maxz, 3)],
        "size_mm": [round(maxx - minx, 3), round(maxy - miny, 3), round(maxz - minz, 3)],
        "volume_mm3": round(abs(vol6) / 6.0, 2),
        "area_mm2": round(area2 / 2.0, 2),
    }


def detect_stl_scale_hint(sizes_list: List[List[float]]) -> str:
    """Rough unit sanity check for a collection of STL bounding boxes."""
    if not sizes_list:
        return "UNKNOWN"
    max_dims = [max(s) for s in sizes_list if s]
    med = sorted(max_dims)[len(max_dims) // 2]
    if med < 5.0:
        return "CHECK_METERS_OR_INCHES (median max dim < 5)"
    if med > 1500.0:
        return "CHECK_SCALE (median max dim > 1500)"
    return "LIKELY_MM"


# ---------------------------------------------------------------------------
# DXF (ASCII)
# ---------------------------------------------------------------------------
def measure_dxf(path: Path) -> Dict:
    path = Path(path)
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        raw_lines = [ln.rstrip("\r\n") for ln in f]

    pairs: List[Tuple[str, str]] = []
    for i in range(0, len(raw_lines) - 1, 2):
        pairs.append((raw_lines[i].strip(), raw_lines[i + 1].strip()))

    in_entities = False
    entities: List[Tuple[str, List[Tuple[str, str]]]] = []
    cur_type = None
    cur_data: List[Tuple[str, str]] = []

    i = 0
    while i < len(pairs):
        code, val = pairs[i]
        if code == "0" and val == "SECTION":
            if i + 1 < len(pairs) and pairs[i + 1][0] == "2" and pairs[i + 1][1].upper() == "ENTITIES":
                in_entities = True
                i += 2
                continue
        if in_entities:
            if code == "0" and val == "ENDSEC":
                if cur_type:
                    entities.append((cur_type, cur_data))
                break
            if code == "0":
                if cur_type:
                    entities.append((cur_type, cur_data))
                cur_type = val.upper()
                cur_data = []
            else:
                cur_data.append((code, val))
        i += 1

    minx = miny = float("inf")
    maxx = maxy = float("-inf")
    cut_len = 0.0
    counts = Counter()

    def upd(x, y):
        nonlocal minx, miny, maxx, maxy
        if x < minx: minx = x
        if y < miny: miny = y
        if x > maxx: maxx = x
        if y > maxy: maxy = y

    for etype, data in entities:
        counts[etype] += 1
        d = {}
        xs, ys, bulges = [], [], []
        for c, v in data:
            if etype == "LWPOLYLINE":
                if c == "10":
                    xs.append(float(v))
                    bulges.append(0.0)
                elif c == "20":
                    ys.append(float(v))
                elif c == "42" and bulges:
                    bulges[-1] = float(v)
                else:
                    d[c] = v
            else:
                d[c] = v

        try:
            if etype == "LINE":
                x1, y1 = float(d.get("10", 0)), float(d.get("20", 0))
                x2, y2 = float(d.get("11", 0)), float(d.get("21", 0))
                upd(x1, y1); upd(x2, y2)
                cut_len += math.hypot(x2 - x1, y2 - y1)
            elif etype == "CIRCLE":
                cx, cy, r = float(d.get("10", 0)), float(d.get("20", 0)), float(d.get("40", 0))
                upd(cx - r, cy - r); upd(cx + r, cy + r)
                cut_len += 2.0 * math.pi * r
            elif etype == "ARC":
                cx, cy, r = float(d.get("10", 0)), float(d.get("20", 0)), float(d.get("40", 0))
                a1, a2 = float(d.get("50", 0)), float(d.get("51", 0))
                ang = (a2 - a1) % 360.0
                if ang == 0:
                    ang = 360.0
                cut_len += r * math.radians(ang)
                for a in (a1, a2):
                    ra = math.radians(a)
                    upd(cx + r * math.cos(ra), cy + r * math.sin(ra))
            elif etype == "LWPOLYLINE" and xs and ys:
                n = min(len(xs), len(ys))
                for k in range(n):
                    upd(xs[k], ys[k])
                closed = (int(float(d.get("70", 0))) & 1) == 1
                segs = n if closed else n - 1
                for k in range(segs):
                    k2 = (k + 1) % n
                    dist = math.hypot(xs[k2] - xs[k], ys[k2] - ys[k])
                    b = bulges[k] if k < len(bulges) else 0.0
                    if abs(b) > 1e-9 and dist > 1e-9:
                        theta = 4.0 * math.atan(abs(b))
                        radius = dist / (2.0 * math.sin(theta / 2.0))
                        cut_len += radius * theta
                    else:
                        cut_len += dist
        except (ValueError, ZeroDivisionError):
            continue

    has_bbox = math.isfinite(minx) and math.isfinite(maxx)
    return {
        "entity_counts": dict(counts),
        "total_entities": sum(counts.values()),
        "bbox_size_mm": [round(maxx - minx, 3), round(maxy - miny, 3)] if has_bbox else None,
        "cut_length_mm": round(cut_len, 2),
        "circle_count": counts.get("CIRCLE", 0),
    }


# ---------------------------------------------------------------------------
# STEP (ISO-10303-21 lightweight metadata + point-cloud bbox)
# ---------------------------------------------------------------------------
_RE_PRODUCT = re.compile(r"PRODUCT\s*\(\s*'([^']*)'\s*,\s*'([^']*)'", re.IGNORECASE)
_RE_UNIT = re.compile(r"SI_UNIT\s*\(\s*(\.[A-Z]+\.|\$)\s*,\s*\.(METRE|GRAM|SECOND|RADIAN)\.", re.IGNORECASE)
_RE_CP = re.compile(r"CARTESIAN_POINT\s*\(\s*'[^']*'\s*,\s*\(\s*([-+]?[\d.eE+-]+)\s*,\s*([-+]?[\d.eE+-]+)\s*,\s*([-+]?[\d.eE+-]+)\s*\)", re.IGNORECASE)


def inspect_step_text(path: Path, max_bytes: int = 80 * 1024 * 1024) -> Dict:
    path = Path(path)
    size = path.stat().st_size
    products: List[str] = []
    units: set = set()
    minx = miny = minz = float("inf")
    maxx = maxy = maxz = float("-inf")
    cp_count = 0
    truncated = size > max_bytes

    bytes_read = 0
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            bytes_read += len(line)
            if "PRODUCT(" in line or "PRODUCT (" in line:
                m = _RE_PRODUCT.search(line)
                if m:
                    nm = m.group(2).strip() or m.group(1).strip()
                    if nm and nm not in products:
                        products.append(nm)
            if "SI_UNIT" in line:
                for mu in _RE_UNIT.finditer(line):
                    units.add(f"{mu.group(1)}{mu.group(2)}")
            if "CARTESIAN_POINT" in line:
                mc = _RE_CP.search(line)
                if mc:
                    x, y, z = float(mc.group(1)), float(mc.group(2)), float(mc.group(3))
                    # skip extreme dummy points? keep all and report
                    if abs(x) < 1e6 and abs(y) < 1e6 and abs(z) < 1e6:
                        cp_count += 1
                        if x < minx: minx = x
                        if y < miny: miny = y
                        if z < minz: minz = z
                        if x > maxx: maxx = x
                        if y > maxy: maxy = y
                        if z > maxz: maxz = z
            if truncated and bytes_read >= max_bytes:
                break

    has_bbox = cp_count > 0 and math.isfinite(minx)
    return {
        "file_size_mb": round(size / (1024 * 1024), 2),
        "truncated_scan": truncated,
        "units_raw": sorted(units),
        "unique_product_count": len(products),
        "sample_products": products[:40],
        "cartesian_points_scanned": cp_count,
        "point_bbox_mm": [round(maxx - minx, 2), round(maxy - miny, 2), round(maxz - minz, 2)] if has_bbox else None,
        "point_min": [round(minx, 2), round(miny, 2), round(minz, 2)] if has_bbox else None,
        "point_max": [round(maxx, 2), round(maxy, 2), round(maxz, 2)] if has_bbox else None,
    }


# ---------------------------------------------------------------------------
# XLSX (stdlib zipfile + ElementTree)
# ---------------------------------------------------------------------------
def read_xlsx(path: Path) -> Dict[str, List[List[str]]]:
    path = Path(path)
    ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
          "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
    result: Dict[str, List[List[str]]] = {}
    with zipfile.ZipFile(path, "r") as z:
        shared: List[str] = []
        if "xl/sharedStrings.xml" in z.namelist():
            root = ET.fromstring(z.read("xl/sharedStrings.xml"))
            for si in root.findall("m:si", ns):
                texts = [t.text or "" for t in si.findall(".//m:t", ns)]
                shared.append("".join(texts))

        wb = ET.fromstring(z.read("xl/workbook.xml"))
        rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
        rid_to_target = {}
        for rel in rels:
            rid_to_target[rel.attrib.get("Id", "")] = rel.attrib.get("Target", "")

        def col_idx(ref: str) -> int:
            letters = "".join(ch for ch in ref if ch.isalpha())
            idx = 0
            for ch in letters:
                idx = idx * 26 + (ord(ch.upper()) - 64)
            return max(0, idx - 1)

        for sh in wb.findall(".//m:sheet", ns):
            name = sh.attrib.get("name", "Sheet")
            rid = sh.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id", "")
            target = rid_to_target.get(rid, "").lstrip("/")
            if not target.startswith("xl/"):
                target = "xl/" + target
            if target not in z.namelist():
                continue
            sroot = ET.fromstring(z.read(target))
            rows: List[List[str]] = []
            for row in sroot.findall(".//m:sheetData/m:row", ns):
                cells = {}
                maxc = -1
                for c in row.findall("m:c", ns):
                    ref = c.attrib.get("r", "A1")
                    ci = col_idx(ref)
                    if ci > maxc:
                        maxc = ci
                    t = c.attrib.get("t", "")
                    v_el = c.find("m:v", ns)
                    is_el = c.find("m:is", ns)
                    val = ""
                    if t == "s" and v_el is not None and v_el.text is not None:
                        try:
                            val = shared[int(v_el.text)]
                        except (ValueError, IndexError):
                            val = v_el.text
                    elif t == "inlineStr" and is_el is not None:
                        val = "".join(x.text or "" for x in is_el.findall(".//m:t", ns))
                    elif v_el is not None and v_el.text is not None:
                        val = v_el.text
                    cells[ci] = val
                if maxc >= 0:
                    rows.append([cells.get(k, "") for k in range(maxc + 1)])
            result[name] = rows
    return result
