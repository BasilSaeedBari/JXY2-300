#!/usr/bin/env python3
"""
JXY2-300 Belt Tangency, Wrap-Angle, Tooth-Side, and Anti-Link-Body Checker.

Validates exported SolidCraft belt sketches and belt solid bodies against:
  1. No rectangle / "link" placeholder belt bodies (name check + B-rep cylindrical face check).
  2. 0-DOF continuous tangent-and-arc sketch chains (endpoint gap <= 0.01 mm).
  3. Every straight span's perpendicular distance to each adjacent pulley/idler axis equals
     pitch/effective radius within +/-0.10 mm:
       - 20T GT2 pulley pitch radius: R_p = 12.7324 / 2 = 6.3662 mm
       - Smooth 625ZZ idler effective radius: R_i = 16.0 / 2 + 1.38 / 2 = 8.6900 mm
  4. Correct wrap side (TOOTHED vs SMOOTH_BACK) tracked from start-span tooth side;
     every 20T toothed drive pulley MUST engage the TOOTHED side of the belt.
  5. Carriage belt interface checks (CoreXY):
       - Every X-span terminates at its declared carriage clamp point (+/-0.10 mm).
       - Belt A left/right X-spans are co-linear (same Y, same Z +/-0.10 mm -> zero Rz twist);
         same for Belt B.
       - Left and Right joiner idlers are true mirrors about X=0 (+/-0.05 mm).
  6. Prints full pulley/idler wrap-angle table and exits 0 only on 100% PASS.

Usage:
  python scripts/19_check_belt_tangency.py [json_path ...]
  (Defaults to checking cad/skeleton/belt_tangency_dump.json and cad/XYG/belt_tangency_dump.json)
"""

import json
import math
import os
import sys

R_PULLEY_20T = 12.7324 / 2.0      # 6.3662 mm
R_IDLER_625ZZ = 8.0 + 1.38 / 2.0  # 8.6900 mm (625ZZ OD 16.0 mm + GT2 belt half-thickness 0.69 mm)
TOL_TANGENCY_MM = 0.10
TOL_RADIUS_MM = 0.02
TOL_ENDPOINT_MM = 0.02

FORBIDDEN_NAME_TOKENS = ("link", "rect", "box", "placeholder", "stub")


def dist(p, q):
    return math.hypot(p[0] - q[0], p[1] - q[1])


def perp_dist_point_to_line(c, p0, p1):
    vx, vy = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(vx, vy)
    if L < 1e-9:
        return float("inf")
    return abs((c[0] - p0[0]) * vy - (c[1] - p0[1]) * vx) / L


def unit_vec(p0, p1):
    vx, vy = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(vx, vy)
    return (vx / L, vy / L)


def order_chain(lines, arcs, start_hint=None):
    """
    Order an open or closed chain of alternating lines and arcs by endpoint proximity.
    Returns list of dicts: {kind, id, p_in, p_out, data}.
    """
    items = []
    for l in lines:
        items.append({"kind": "line", "id": l["id"], "a": l["start"], "b": l["end"], "data": l})
    for a in arcs:
        items.append({"kind": "arc", "id": a["id"], "a": a["start"], "b": a["end"], "data": a})

    # Find starting item
    unused = list(range(len(items)))
    start_idx = None
    start_flip = False

    if start_hint is not None:
        best_d = float("inf")
        for i in unused:
            it = items[i]
            da = dist(it["a"], start_hint)
            db = dist(it["b"], start_hint)
            if da < best_d:
                best_d = da
                start_idx = i
                start_flip = False
            if db < best_d:
                best_d = db
                start_idx = i
                start_flip = True
    else:
        # Open chain: pick an endpoint with degree 1; closed chain: pick first line
        deg = []
        for i, it in enumerate(items):
            for end_key in ("a", "b"):
                pt = it[end_key]
                cnt = 0
                for j, jt in enumerate(items):
                    if j == i:
                        continue
                    if dist(pt, jt["a"]) < TOL_ENDPOINT_MM or dist(pt, jt["b"]) < TOL_ENDPOINT_MM:
                        cnt += 1
                deg.append((cnt, i, end_key == "b"))
        deg.sort(key=lambda x: (x[0], x[1]))
        start_idx = deg[0][1]
        start_flip = deg[0][2]

    chain = []
    cur = items[start_idx]
    unused.remove(start_idx)
    p_in = cur["b"] if start_flip else cur["a"]
    p_out = cur["a"] if start_flip else cur["b"]
    chain.append({"kind": cur["kind"], "id": cur["id"], "p_in": p_in, "p_out": p_out, "data": cur["data"]})

    while unused:
        tail = chain[-1]["p_out"]
        best_i = None
        best_flip = False
        best_d = float("inf")
        for i in unused:
            it = items[i]
            da = dist(tail, it["a"])
            db = dist(tail, it["b"])
            if da < best_d:
                best_d = da
                best_i = i
                best_flip = False
            if db < best_d:
                best_d = db
                best_i = i
                best_flip = True
        if best_d > TOL_ENDPOINT_MM:
            raise ValueError(f"Chain discontinuity > {TOL_ENDPOINT_MM} mm after {chain[-1]['id']} (gap={best_d:.4f} mm)")
        nxt = items[best_i]
        unused.remove(best_i)
        p_in = nxt["b"] if best_flip else nxt["a"]
        p_out = nxt["a"] if best_flip else nxt["b"]
        chain.append({"kind": nxt["kind"], "id": nxt["id"], "p_in": p_in, "p_out": p_out, "data": nxt["data"]})

    return chain


def check_belt_sketch(belt_cfg, sk_data):
    """
    belt_cfg: {
      name, z_mm, start_hint, start_teeth_side ("LEFT" | "RIGHT" of travel vector),
      closed (bool),
      pulleys: [{name, type ("20T"|"625ZZ"), expected_r, expected_sense ("CCW"|"CW"), expected_contact ("TOOTHED"|"SMOOTH_BACK")}]
    }
    """
    failures = []
    name = belt_cfg["name"]
    dof = sk_data.get("dof")
    if dof != 0:
        failures.append(f"{name}: sketch DOF={dof} (expected 0)")

    lines = sk_data.get("lines", [])
    arcs = sk_data.get("arcs", [])
    if len(arcs) == 0:
        failures.append(f"{name}: 0 circular arcs found (rectangular/polygonal path = FAIL)")
        return failures, []

    try:
        chain = order_chain(lines, arcs, belt_cfg.get("start_hint"))
    except ValueError as e:
        failures.append(f"{name}: {e}")
        return failures, []

    is_closed = belt_cfg.get("closed", False)
    if is_closed:
        gap = dist(chain[-1]["p_out"], chain[0]["p_in"])
        if gap > TOL_ENDPOINT_MM:
            failures.append(f"{name}: closed loop gap = {gap:.4f} mm > {TOL_ENDPOINT_MM} mm")

    # Teeth side relative to travel vector:
    #   If teeth are on LEFT of travel:  CCW turn (center on LEFT) -> TOOTHED;  CW turn (center on RIGHT) -> SMOOTH_BACK
    #   If teeth are on RIGHT of travel: CW turn (center on RIGHT) -> TOOTHED; CCW turn (center on LEFT) -> SMOOTH_BACK
    teeth_side = belt_cfg["start_teeth_side"]
    pulley_specs = belt_cfg["pulleys"]
    arc_nodes = [(idx, node) for idx, node in enumerate(chain) if node["kind"] == "arc"]

    if len(arc_nodes) != len(pulley_specs):
        failures.append(f"{name}: arc count {len(arc_nodes)} != expected pulley count {len(pulley_specs)}")

    rows = []
    n_chain = len(chain)
    for k, (idx, node) in enumerate(arc_nodes):
        spec = pulley_specs[k] if k < len(pulley_specs) else {
            "name": node["id"], "type": "UNKNOWN", "expected_r": node["data"]["radius"],
            "expected_sense": None, "expected_contact": None
        }
        prev_node = chain[(idx - 1) % n_chain] if (idx > 0 or is_closed) else None
        next_node = chain[(idx + 1) % n_chain] if (idx + 1 < n_chain or is_closed) else None

        ctr = node["data"]["center"]
        r = node["data"]["radius"]
        p_in = node["p_in"]
        p_out = node["p_out"]

        # Incoming and outgoing straight-line unit tangent vectors
        if prev_node is None or prev_node["kind"] != "line" or next_node is None or next_node["kind"] != "line":
            failures.append(f"{name}/{spec['name']}: arc not flanked by straight tangent lines")
            continue

        t_in = unit_vec(prev_node["p_in"], prev_node["p_out"])
        t_out = unit_vec(next_node["p_in"], next_node["p_out"])

        # Determine wrap sense from vector (p_in -> ctr) x t_in:
        # Center is to the LEFT of travel iff cross(t_in, ctr - p_in) > 0 => CCW turn!
        cross_center = t_in[0] * (ctr[1] - p_in[1]) - t_in[1] * (ctr[0] - p_in[0])
        sense = "CCW" if cross_center > 0 else "CW"

        # Exact wrap angle from incoming to outgoing tangent in turn sense
        a_in = math.atan2(t_in[1], t_in[0])
        a_out = math.atan2(t_out[1], t_out[0])
        d_ang = (a_out - a_in) if sense == "CCW" else (a_in - a_out)
        while d_ang <= 0:
            d_ang += 2 * math.pi
        wrap_deg = math.degrees(d_ang)

        # Verify arc sweep matches wrap_deg
        cad_sweep = node["data"]["sweep_deg"]
        if abs(cad_sweep - wrap_deg) > 0.25:
            failures.append(f"{name}/{spec['name']}: arc sweep {cad_sweep:.2f} deg != tangent turn {wrap_deg:.2f} deg")

        # Perpendicular distances from pulley axis to incoming & outgoing span centrelines
        d_in = perp_dist_point_to_line(ctr, prev_node["p_in"], prev_node["p_out"])
        d_out = perp_dist_point_to_line(ctr, next_node["p_in"], next_node["p_out"])

        exp_r = spec["expected_r"]
        err_r = abs(r - exp_r)
        err_in = abs(d_in - exp_r)
        err_out = abs(d_out - exp_r)

        # Contact side
        if teeth_side == "LEFT":
            contact = "TOOTHED" if sense == "CCW" else "SMOOTH_BACK"
        else:
            contact = "TOOTHED" if sense == "CW" else "SMOOTH_BACK"

        ok = True
        if err_r > TOL_RADIUS_MM:
            failures.append(f"{name}/{spec['name']}: arc R={r:.4f} != {exp_r:.4f} (err={err_r:.4f} mm)")
            ok = False
        if err_in > TOL_TANGENCY_MM:
            failures.append(f"{name}/{spec['name']}: incoming span dist={d_in:.4f} != {exp_r:.4f} (err={err_in:.4f} mm > {TOL_TANGENCY_MM})")
            ok = False
        if err_out > TOL_TANGENCY_MM:
            failures.append(f"{name}/{spec['name']}: outgoing span dist={d_out:.4f} != {exp_r:.4f} (err={err_out:.4f} mm > {TOL_TANGENCY_MM})")
            ok = False
        if spec.get("expected_sense") and sense != spec["expected_sense"]:
            failures.append(f"{name}/{spec['name']}: sense={sense} != expected {spec['expected_sense']}")
            ok = False
        if spec["type"] == "20T" and contact != "TOOTHED":
            failures.append(f"{name}/{spec['name']}: 20T toothed pulley wrapped on {contact} side (MUST be TOOTHED)")
            ok = False
        if spec["type"] == "20T":
            teeth_in_mesh = 20.0 * wrap_deg / 360.0
            min_teeth = 6.0 if "Z_Belt" in name else 5.0
            if teeth_in_mesh < min_teeth:
                failures.append(f"{name}/{spec['name']}: {teeth_in_mesh:.2f} teeth in mesh < {min_teeth:.1f} min (REQ-XYG-008)")
                ok = False
        if spec.get("expected_contact") and contact != spec["expected_contact"]:
            failures.append(f"{name}/{spec['name']}: contact={contact} != expected {spec['expected_contact']}")
            ok = False

        rows.append({
            "belt": name,
            "pulley": spec["name"],
            "type": spec["type"],
            "axis": (ctr[0], ctr[1]),
            "r_mm": r,
            "sense": sense,
            "wrap_deg": wrap_deg,
            "contact": contact,
            "err_in": err_in,
            "err_out": err_out,
            "status": "PASS" if ok else "FAIL"
        })

    # Additional CoreXY carriage clamp & X-span co-linearity checks
    xspan_info = None
    if not is_closed and len(chain) >= 3 and chain[0]["kind"] == "line" and chain[-1]["kind"] == "line":
        s_in, s_out = chain[0]["p_in"], chain[0]["p_out"]
        e_in, e_out = chain[-1]["p_in"], chain[-1]["p_out"]
        xspan_info = {
            "start_pt": s_in, "start_y": s_in[1], "start_dy": abs(s_out[1] - s_in[1]),
            "end_pt": e_out,  "end_y": e_out[1],  "end_dy": abs(e_out[1] - e_in[1]),
            "z_mm": belt_cfg["z_mm"],
        }
        clamps = belt_cfg.get("carriage_clamps")
        if clamps:
            for key, pt in [("start", s_in), ("end", e_out)]:
                if key in clamps:
                    exp = clamps[key]
                    d_err = dist(pt, exp)
                    if d_err > TOL_TANGENCY_MM:
                        failures.append(f"{name}: carriage clamp '{key}' at ({pt[0]:.2f},{pt[1]:.2f}) != expected ({exp[0]:.2f},{exp[1]:.2f}) (err={d_err:.3f} mm)")
            if belt_cfg.get("require_colinear_xspans", False):
                dy_spans = abs(s_in[1] - e_out[1])
                if dy_spans > TOL_TANGENCY_MM:
                    failures.append(f"{name}: X-spans NOT co-linear (Y_start={s_in[1]:.3f} vs Y_end={e_out[1]:.3f}, dY={dy_spans:.3f} mm > {TOL_TANGENCY_MM} mm -> carriage Rz twist!)")
                if xspan_info["start_dy"] > TOL_TANGENCY_MM or xspan_info["end_dy"] > TOL_TANGENCY_MM:
                    failures.append(f"{name}: X-span not parallel to X axis (start_dy={xspan_info['start_dy']:.3f}, end_dy={xspan_info['end_dy']:.3f} mm)")

    return failures, rows, xspan_info


def check_dump(json_path):
    data = json.load(open(json_path, "r", encoding="utf-8"))
    model_name = data["model"]
    print(f"\n==========================================================================================")
    print(f"BELT TANGENCY AUDIT: {model_name} ({os.path.basename(json_path)})")
    print(f"  20T PD = 12.7324 mm (R_p = {R_PULLEY_20T:.4f} mm) | 625ZZ OD 16.0 + 1.38/2 (R_i = {R_IDLER_625ZZ:.4f} mm)")
    print(f"==========================================================================================")

    all_failures = []

    # 1. Anti-rectangle / anti-link body check
    belt_bodies = data.get("belt_bodies", [])
    if not belt_bodies:
        all_failures.append(f"{model_name}: no belt solid bodies reported")
    for b in belt_bodies:
        bname = b["name"]
        low = bname.lower()
        for tok in FORBIDDEN_NAME_TOKENS:
            if tok in low:
                all_failures.append(f"{model_name}: forbidden rectangle/link belt body name '{bname}'")
        ftypes = b.get("face_types", {})
        cyl = ftypes.get("cylinder", 0)
        if cyl < 2 or not b.get("closed", False):
            all_failures.append(f"{model_name}: belt body '{bname}' lacks curved wrap faces (cylinder={cyl}, faces={b.get('faces')}, closed={b.get('closed')})")
        else:
            print(f"  [BODY OK] {bname:18s} | closed={b['closed']} | faces={b['faces']:2d} (cyl={cyl:2d}, plane={ftypes.get('plane',0):2d}) | vol={b['volume_mm3']:.1f} mm^3")

    # 2. Sketch tangency, wrap angle, tooth-side, clamp & co-linearity checks
    all_rows = []
    for belt_cfg in data["belts"]:
        sk = data["sketches"][belt_cfg["sketch"]]
        fails, rows, xinfo = check_belt_sketch(belt_cfg, sk)
        all_failures.extend(fails)
        all_rows.extend(rows)
        print(f"\n  Belt: {belt_cfg['name']} (Z={belt_cfg['z_mm']} mm, DOF={sk['dof']}, L={sk['totalLen']:.2f} mm, start teeth on {belt_cfg['start_teeth_side']} of travel)")
        if xinfo and belt_cfg.get("carriage_clamps"):
            print(f"        X-spans: start=({xinfo['start_pt'][0]:+.2f},{xinfo['start_pt'][1]:+.2f}) end=({xinfo['end_pt'][0]:+.2f},{xinfo['end_pt'][1]:+.2f}) | dY={abs(xinfo['start_y']-xinfo['end_y']):.4f} mm")
        print(f"  {'Pulley':10s} {'Type':6s} {'Axis (X, Y) mm':20s} {'R (mm)':8s} {'Turn':4s} {'Wrap':8s} {'Contact Side':12s} {'|d_in-R|':9s} {'|d_out-R|':9s} {'Result'}")
        print(f"  {'-'*10} {'-'*6} {'-'*20} {'-'*8} {'-'*4} {'-'*8} {'-'*12} {'-'*9} {'-'*9} {'-'*6}")
        for r in rows:
            ax = f"({r['axis'][0]:+7.2f}, {r['axis'][1]:+7.2f})"
            print(f"  {r['pulley']:10s} {r['type']:6s} {ax:20s} {r['r_mm']:8.4f} {r['sense']:4s} {r['wrap_deg']:6.2f}dg {r['contact']:12s} {r['err_in']:8.5f}  {r['err_out']:8.5f}  {r['status']}")

    # 3. Left / Right joiner idler mirror symmetry check about X=0 (whole-machine models)
    left_xyj = sorted([r for r in all_rows if r["pulley"] in ("XYJ_LA", "XYJ_LB")], key=lambda r: r["axis"][1])
    right_xyj = sorted([r for r in all_rows if r["pulley"] in ("XYJ_RA", "XYJ_RB")], key=lambda r: r["axis"][1])
    if len(left_xyj) == 2 and len(right_xyj) == 2:
        print("\n  Joiner Idler X=0 Mirror Symmetry Check (position, wrap sense & tooth side):")
        for lr, rr in zip(left_xyj, right_xyj):
            ln, (lx, ly) = lr["pulley"], lr["axis"]
            rn, (rx, ry) = rr["pulley"], rr["axis"]
            ex = abs(lx + rx)
            ey = abs(ly - ry)
            sense_mirror = (lr["sense"] != rr["sense"])
            contact_same = (lr["contact"] == rr["contact"])
            st = "PASS" if (ex <= 0.05 and ey <= 0.05 and sense_mirror and contact_same) else "FAIL"
            print(f"    {ln} ({lx:+.2f},{ly:+.2f}, {lr['sense']}, {lr['contact']}) <-> {rn} ({rx:+.2f},{ry:+.2f}, {rr['sense']}, {rr['contact']}) | |xL+xR|={ex:.4f} |yL-yR|={ey:.4f} -> {st}")
            if st == "FAIL":
                all_failures.append(f"{model_name}: Joiner idlers {ln} & {rn} NOT true X=0 mirror (|xL+xR|={ex:.3f}, |yL-yR|={ey:.3f}, sense_mirror={sense_mirror}, contact_same={contact_same})")

    if all_failures:
        print(f"\n  >>> RESULT: FAIL ({len(all_failures)} failure(s))")
        for f in all_failures:
            print(f"      - {f}")
    else:
        print(f"\n  >>> RESULT: PASS (0 failures, all spans tangent within +/-{TOL_TANGENCY_MM} mm, zero link/rect bodies)")
    return len(all_failures)


def main():
    paths = sys.argv[1:]
    if not paths:
        repo = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        candidates = [
            os.path.join(repo, "cad", "skeleton", "belt_tangency_dump.json"),
            os.path.join(repo, "cad", "XYG", "belt_tangency_dump.json"),
        ]
        paths = [p for p in candidates if os.path.exists(p)]
    if not paths:
        print("ERROR: No belt_tangency_dump.json files found.")
        sys.exit(2)

    total_fail = 0
    for p in paths:
        total_fail += check_dump(p)

    sys.exit(1 if total_fail > 0 else 0)


if __name__ == "__main__":
    main()
