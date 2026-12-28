#!/usr/bin/env python3
"""
JXY2-300 Cross-File Parameter & Shared-Body Sync Auditor (scripts/21_check_sync.py).

Guards against CAD file drift across modular subsystem .sc assemblies:
  - cad/skeleton/JXY2-300_skeleton.sc (canonical parameter & shared-envelope baseline)
  - cad/FRM/JXY2-300_frame.sc
  - cad/ZAX/JXY2-300_zax.sc
  - cad/TOOL/JXY2-300_toolhead.sc (once present)

Checks:
  1. Every user parameter in cad/skeleton/parameters.csv exists in every subsystem
     snapshot in cad/sync_manifest.json with |delta| <= 0.001 mm.
  2. Every shared body present in >= 2 .sc files (excluding intentionally replaced
     subsystem-detailed bodies such as Frame_* / Bed_Carriage_Env / X_Carriage_Env)
     has matching 3D bounding box [min_x, min_y, min_z, max_x, max_y, max_z]
     within +/- 0.05 mm across all files that contain it.
  3. Every .sc file listed in cad/sync_manifest.json exists on disk.

Exit code: 0 = PASS (0 drift), 1 = FAIL (drift detected).
"""
import csv
import json
import os
import sys

PARAM_TOL = 0.001   # mm
BBOX_TOL = 0.05     # mm

# Bodies intentionally refined inside a subsystem .sc (e.g. KFL08 flange relief cut in ZAX)
# are still checked on outer envelope unless explicitly listed with a reason.
INTENTIONAL_REFINEMENTS = {
    # None needed unless outer bbox changes; KFL08 flange relief keeps identical outer bbox!
}


def load_csv_params(csv_path):
    params = {}
    with open(csv_path, "r", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            name = row["name"].strip()
            if name:
                params[name] = float(row["value"])
    return params


def main():
    repo = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    csv_path = os.path.join(repo, "cad", "skeleton", "parameters.csv")
    man_path = os.path.join(repo, "cad", "sync_manifest.json")

    if not os.path.exists(man_path):
        print(f"ERROR: {man_path} not found.")
        sys.exit(2)

    canon_params = load_csv_params(csv_path)
    man = json.load(open(man_path, "r", encoding="utf-8"))
    files = man["files"]

    print("==========================================================================================")
    print("JXY2-300 CROSS-FILE SYNC AUDIT (scripts/21_check_sync.py)")
    print(f"  Canonical CSV: cad/skeleton/parameters.csv ({len(canon_params)} params)")
    print(f"  CAD assemblies audited: {', '.join(files.keys())}")
    print(f"  Tolerances: parameter <= {PARAM_TOL:.3f} mm | shared-body bbox <= {BBOX_TOL:.2f} mm")
    print("==========================================================================================")

    failures = []

    # 1. File existence + parameter sync against canonical parameters.csv
    for key, info in files.items():
        sc_rel = info["path"]
        sc_abs = os.path.join(repo, sc_rel)
        if not os.path.exists(sc_abs):
            failures.append(f"[FILE] Missing CAD file: {sc_rel}")
        fparams = info["params"]
        for pname, cval in canon_params.items():
            if pname not in fparams:
                failures.append(f"[PARAM-MISSING] {key}: missing parameter '{pname}' (canon={cval})")
            else:
                diff = abs(float(fparams[pname]) - cval)
                if diff > PARAM_TOL:
                    failures.append(f"[PARAM-DRIFT] {key}/{pname}: {fparams[pname]} vs canon {cval} (diff={diff:.4f} > {PARAM_TOL})")

    # 2. Shared-body 3D bounding-box sync across ALL pairs of assemblies
    body_map = {}  # body_name -> {file_key: [x0,y0,z0,x1,y1,z1]}
    for key, info in files.items():
        for bname, bb in info["bodies"].items():
            body_map.setdefault(bname, {})[key] = bb

    shared_bodies = sorted([b for b, m in body_map.items() if len(m) >= 2])
    max_bbox_diff = 0.0
    max_bbox_pair = ""
    for bname in shared_bodies:
        if bname in INTENTIONAL_REFINEMENTS:
            continue
        fkeys = sorted(body_map[bname].keys())
        ref_k = fkeys[0]
        ref_bb = body_map[bname][ref_k]
        for other_k in fkeys[1:]:
            other_bb = body_map[bname][other_k]
            diffs = [abs(ref_bb[i] - other_bb[i]) for i in range(6)]
            md = max(diffs)
            if md > max_bbox_diff:
                max_bbox_diff = md
                max_bbox_pair = f"{bname} ({ref_k} vs {other_k})"
            if md > BBOX_TOL:
                failures.append(
                    f"[BBOX-DRIFT] '{bname}' ({ref_k} vs {other_k}): max_diff={md:.3f} mm > {BBOX_TOL:.2f} mm | {ref_bb} vs {other_bb}"
                )

    print(f"  Checked: {len(canon_params)} shared params x {len(files)} files = {len(canon_params)*len(files)} param checks")
    print(f"  Checked: {len(shared_bodies)} shared bodies across files | max bbox delta = {max_bbox_diff:.4f} mm ({max_bbox_pair})")

    if failures:
        print(f"\n  >>> RESULT: FAIL ({len(failures)} drift failure(s))")
        for f in failures:
            print(f"      - {f}")
        sys.exit(1)
    else:
        print("\n  >>> RESULT: PASS (0 failures: 100% parameter & shared-body bbox sync across all .sc files)")
        sys.exit(0)


if __name__ == "__main__":
    main()
