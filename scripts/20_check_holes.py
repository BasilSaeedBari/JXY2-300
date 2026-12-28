#!/usr/bin/env python3
"""
JXY2-300 Sheet-Metal Hole, Bend-Zone, Edge-Margin & Fastener Clearance Auditor.

Checks a structured manifest of sheet-metal panels, planar faces, bend tangent zones,
holes/slots/cutouts/tabs, mated bolt pairs, and fastener envelopes (head/washer/nut +
tool-access cylinder) against:
  1. Coaxial matching hole in every mating part within +/-0.20 mm.
  2. Hole-to-bend distance >= 8.0 mm (edge of hole/slot to inner bend tangent line,
     including non-90 deg bends such as 60 deg / 30 deg on the LCD console bezel).
  3. Hole-to-edge distance >= 1.5 * d (center of hole to panel outer edge, window edge,
     or tab/slot cutout edge) AND no hole overlaps any other hole, slot, tab, or window.
  4. Fastener head/washer/nut clearance: no two fasteners' washers/heads/nuts overlap
     each other (center_dist >= r1 + r2 + 0.5 mm) or intrude into any adjacent bend zone,
     flange, or keep-out box.

Usage:
  python scripts/20_check_holes.py [manifest_json]
  (Defaults to cad/FRM/frame_holes_manifest.json)
"""

import json
import math
import os
import sys

TOL_COAXIAL_MM = 0.20
MIN_HOLE_TO_BEND_MM = 8.00
MIN_EDGE_FACTOR = 1.50  # center-to-edge >= 1.5 * d (clear material >= 1.0 * d)
MIN_FASTENER_GAP_MM = 0.50


def pt3_dist_perp_to_axis(p, q, axis):
    """Perpendicular distance between two 3D points projected orthogonal to unit axis."""
    dx, dy, dz = p[0] - q[0], p[1] - q[1], p[2] - q[2]
    dot = dx * axis[0] + dy * axis[1] + dz * axis[2]
    px = dx - dot * axis[0]
    py = dy - dot * axis[1]
    pz = dz - dot * axis[2]
    return math.sqrt(px * px + py * py + pz * pz)


def box_distance_2d(cx, cy, hx, hy, rect):
    """Signed clearance between box [cx-hx, cx+hx] x [cy-hy, cy+hy] and rect [x0, y0, x1, y1]."""
    dx = max(rect[0] - (cx + hx), (cx - hx) - rect[2], 0.0)
    dy = max(rect[1] - (cy + hy), (cy - hy) - rect[3], 0.0)
    if dx == 0.0 and dy == 0.0:
        # Overlapping -> negative penetration
        ox = min(cx + hx, rect[2]) - max(cx - hx, rect[0])
        oy = min(cy + hy, rect[3]) - max(cy - hy, rect[1])
        return -min(ox, oy)
    return math.hypot(dx, dy)


def check_manifest(path):
    data = json.load(open(path, "r", encoding="utf-8"))
    print("==========================================================================================")
    print(f"HOLE, BEND-ZONE & FASTENER AUDIT: {data['model']} ({os.path.basename(path)})")
    print(f"  Rules: coaxial <= {TOL_COAXIAL_MM:.2f} mm | hole-to-bend >= {MIN_HOLE_TO_BEND_MM:.1f} mm | center-to-edge >= {MIN_EDGE_FACTOR:.1f}*d")
    print("==========================================================================================")

    failures = []
    hole_index = {}  # (part, hole_id) -> hole dict with world3d

    # 1. Per-face geometric checks: outer edge margin, bend tangent clearance, cutout/window clearance, hole-to-hole overlap
    total_holes = 0
    total_bends_checked = 0
    for panel in data["panels"]:
        pname = panel["name"]
        for face in panel["faces"]:
            fname = face["name"]
            u0, v0, u1, v1 = face["bounds_uv"]  # [u_min, v_min, u_max, v_max] on face
            bends = face.get("bends", [])       # [{name, axis: "u"|"v", coord, tangent_pullback, side: +1|-1}]
            cutouts = face.get("cutouts", [])   # [{name, rect: [u0, v0, u1, v1], kind: "window"|"slot"|"tab_slot"|"cutout"}]
            holes = face.get("holes", [])

            for h in holes:
                total_holes += 1
                hid = h["id"]
                u, v = h["uv"]
                d = h["dia"]
                # For slotted holes, half-extents (hu, hv); for circular, (d/2, d/2)
                hu = h.get("slot_u", d) / 2.0
                hv = h.get("slot_v", d) / 2.0
                hole_index[(pname, hid)] = {
                    "part": pname, "face": fname, "hole": h,
                    "world": h["world"], "axis": face["normal"]
                }

                # 1a. Outer face boundary check:
                #     Free edges require center-to-edge >= 1.5*d (or slot end-to-edge >= 1.0*d).
                #     Bend edges are checked separately under hole-to-bend >= 8.0 mm!
                bend_edges = set()
                for b in bends:
                    if b.get("is_face_edge", True):
                        bend_edges.add((b["axis"], b["edge_side"]))

                min_free_clear = 1.0 * d  # equivalent to center-to-edge >= 1.5*d for circular holes
                checks_edge = [
                    ("u", "min", (u - hu) - u0),
                    ("u", "max", u1 - (u + hu)),
                    ("v", "min", (v - hv) - v0),
                    ("v", "max", v1 - (v + hv)),
                ]
                for ax, eside, clr in checks_edge:
                    if (ax, eside) in bend_edges:
                        continue
                    if clr < min_free_clear - 1e-6:
                        failures.append(
                            f"[EDGE] {pname}/{fname}/{hid} (d={d:.1f}): clear={clr:.2f} mm < {min_free_clear:.2f} mm (1.5*d center-to-edge) at {ax}_{eside}"
                        )

                # 1b. Bend tangent zone check (>= 8.0 mm from hole edge to inner bend tangent line)
                for b in bends:
                    total_bends_checked += 1
                    bname = b["name"]
                    # bend line is at b["coord"] along axis "u" or "v";
                    # bend tangent line extends inward by b["tangent_pullback"] toward face interior (b["inward_sign"] = +1 or -1)
                    b_in = b["coord"] + b["inward_sign"] * b["tangent_pullback"]
                    # Optional span along orthogonal axis (for partial/setback bends)
                    if "span" in b:
                        s0, s1 = b["span"]
                        orth = v if b["axis"] == "u" else u
                        orth_h = hv if b["axis"] == "u" else hu
                        if orth + orth_h < s0 or orth - orth_h > s1:
                            continue
                    coord_val = u if b["axis"] == "u" else v
                    half_ext = hu if b["axis"] == "u" else hv
                    dist_to_tang = (coord_val - b_in) * b["inward_sign"] - half_ext
                    if dist_to_tang < MIN_HOLE_TO_BEND_MM - 1e-6:
                        failures.append(
                            f"[BEND] {pname}/{fname}/{hid} (d={d:.1f}): dist to bend '{bname}' tangent = {dist_to_tang:.2f} mm < {MIN_HOLE_TO_BEND_MM:.1f} mm"
                        )

                # 1c. Cutout / window / tab-slot clearance check
                for cut in cutouts:
                    clr = box_distance_2d(u, v, hu, hv, cut["rect"])
                    req_clr = max(3.0, 0.75 * d)
                    if clr < req_clr - 1e-6:
                        failures.append(
                            f"[CUTOUT] {pname}/{fname}/{hid} (d={d:.1f}): clearance to {cut['kind']} '{cut['name']}' = {clr:.2f} mm < {req_clr:.2f} mm"
                        )

            # 1d. Hole-to-hole overlap / minimum web check on same face
            for i in range(len(holes)):
                for j in range(i + 1, len(holes)):
                    h1, h2 = holes[i], holes[j]
                    is_slot1 = ("slot_u" in h1 or "slot_v" in h1)
                    is_slot2 = ("slot_u" in h2 or "slot_v" in h2)
                    if not is_slot1 and not is_slot2:
                        clr = math.hypot(h1["uv"][0] - h2["uv"][0], h1["uv"][1] - h2["uv"][1]) - (h1["dia"] + h2["dia"]) / 2.0
                    else:
                        hu1, hv1 = h1.get("slot_u", h1["dia"]) / 2.0, h1.get("slot_v", h1["dia"]) / 2.0
                        hu2, hv2 = h2.get("slot_u", h2["dia"]) / 2.0, h2.get("slot_v", h2["dia"]) / 2.0
                        rect2 = [h2["uv"][0] - hu2, h2["uv"][1] - hv2, h2["uv"][0] + hu2, h2["uv"][1] + hv2]
                        clr = box_distance_2d(h1["uv"][0], h1["uv"][1], hu1, hv1, rect2)
                    min_web = max(2.5, 0.5 * min(h1["dia"], h2["dia"]))
                    if clr < min_web - 1e-6:
                        failures.append(
                            f"[OVERLAP] {pname}/{fname}: '{h1['id']}' <-> '{h2['id']}' web = {clr:.2f} mm < {min_web:.2f} mm"
                        )

    # 2. Coaxial mating-hole check (+/-0.20 mm)
    mates = data.get("mated_pairs", [])
    for mp in mates:
        k1 = (mp["part_a"], mp["hole_a"])
        k2 = (mp["part_b"], mp["hole_b"])
        if k1 not in hole_index:
            failures.append(f"[MATE] Missing hole {k1[0]}/{k1[1]} in pair '{mp['joint']}'")
            continue
        if k2 not in hole_index:
            failures.append(f"[MATE] Missing hole {k2[0]}/{k2[1]} in pair '{mp['joint']}'")
            continue
        h1, h2 = hole_index[k1], hole_index[k2]
        err = pt3_dist_perp_to_axis(h1["world"], h2["world"], h1["axis"])
        if err > TOL_COAXIAL_MM:
            failures.append(
                f"[MATE] Joint '{mp['joint']}' ({k1[0]}/{k1[1]} <-> {k2[0]}/{k2[1]}): coaxial err = {err:.3f} mm > {TOL_COAXIAL_MM:.2f} mm"
            )

    # 3. Fastener head/washer/nut 3D overlap & obstacle checks
    fasteners = data.get("fasteners", [])
    obstacles = data.get("obstacles", [])  # [{name, bbox: [x0,y0,z0,x1,y1,z1], exempt_joints: [...]}]
    for i in range(len(fasteners)):
        f1 = fasteners[i]
        # 3a. Fastener-to-fastener head/washer/nut/tool collision
        for j in range(i + 1, len(fasteners)):
            f2 = fasteners[j]
            b1, b2 = f1["hw_bbox"], f2["hw_bbox"]
            if (b1[0] < b2[3] + MIN_FASTENER_GAP_MM and b1[3] + MIN_FASTENER_GAP_MM > b2[0] and
                b1[1] < b2[4] + MIN_FASTENER_GAP_MM and b1[4] + MIN_FASTENER_GAP_MM > b2[1] and
                b1[2] < b2[5] + MIN_FASTENER_GAP_MM and b1[5] + MIN_FASTENER_GAP_MM > b2[2]):
                failures.append(
                    f"[FASTENER-CLASH] '{f1['id']}' ({f1['size']}) <-> '{f2['id']}' ({f2['size']}) hardware envelopes collide/gap < {MIN_FASTENER_GAP_MM} mm"
                )
        # 3b. Fastener head/nut/tool vs adjacent flanges / brackets / keep-outs
        for obs in obstacles:
            if f1["joint"] in obs.get("exempt_joints", []) or f1["id"] in obs.get("exempt_ids", []):
                continue
            ob = obs["bbox"]
            b1 = f1["hw_bbox"]
            if (b1[0] < ob[3] and b1[3] > ob[0] and
                b1[1] < ob[4] and b1[4] > ob[1] and
                b1[2] < ob[5] and b1[5] > ob[2]):
                failures.append(
                    f"[FASTENER-OBSTACLE] '{f1['id']}' ({f1['joint']}) hardware collides with '{obs['name']}'"
                )
            tb = f1.get("tool_bbox")
            if tb and (tb[0] < ob[3] and tb[3] > ob[0] and
                       tb[1] < ob[4] and tb[4] > ob[1] and
                       tb[2] < ob[5] and tb[5] > ob[2]):
                failures.append(
                    f"[TOOL-ACCESS] '{f1['id']}' ({f1['joint']}) tool clearance collides with '{obs['name']}'"
                )

    print(f"  Checked: {total_holes} holes/slots across {len(data['panels'])} panels | {len(mates)} mated bolt pairs | {len(fasteners)} fastener+tool envelopes")
    if failures:
        print(f"\n  >>> RESULT: FAIL ({len(failures)} failure(s))")
        for f in failures:
            print(f"      - {f}")
        return len(failures)
    else:
        print("\n  >>> RESULT: PASS (0 failures: all mates coaxial, all bends >= 8 mm, all edges >= 1.5*d, 0 fastener/tool clashes)")
        return 0


def main():
    repo = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if len(sys.argv) > 1:
        paths = sys.argv[1:]
    else:
        paths = [os.path.join(repo, "cad", "FRM", "frame_holes_manifest.json")]
        zax_p = os.path.join(repo, "cad", "ZAX", "zax_holes_manifest.json")
        if os.path.exists(zax_p):
            paths.append(zax_p)
        tool_p = os.path.join(repo, "cad", "TOOL", "tool_holes_manifest.json")
        if os.path.exists(tool_p):
            paths.append(tool_p)
    total_fail = 0
    for path in paths:
        if not os.path.exists(path):
            print(f"ERROR: manifest not found: {path}")
            sys.exit(2)
        total_fail += check_manifest(path)
    sys.exit(1 if total_fail > 0 else 0)


if __name__ == "__main__":
    main()
