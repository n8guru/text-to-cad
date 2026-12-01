"""S31 (Nate truck): numeric fit of the seated topper (s12) against the REAL bed rails / cab / tailgate.

Run after s11_truck_nate.py + s12_topper.py. All numbers are ray casts (world metres) on the Nate Onshape
mesh (R1T_BODY) and the topper STLs; reported in mm via L.report_scores and printed as a FIT_JSON line.
"""
import json
import os
import sys

import bpy
import numpy as np
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r1t_lib as L  # noqa: E402

body = bpy.data.objects["R1T_BODY"]
topper = [o for o in bpy.data.objects if any(c.name == "10_TOPPER_CAD" for c in o.users_collection)]
shell = bpy.data.objects["SHELL_CARBON_SANDWICH"]
feet = [o for o in topper if o.name.startswith("FOOT_PAD")]
tb, ts = L.world_bvh([body]), L.world_bvh(topper)     # ts = whole kit (front pass-through, etc.)


def hit(bvh, o, d):
    h = bvh.ray_cast(Vector(o), Vector(d))
    return h[0] if h and h[0] is not None else None


F = {}
smin, smax = L.world_bbox([shell])
F["shell_bbox_x"], F["shell_bbox_y"], F["shell_top_z"] = [smin[0], smax[0]], [smin[1], smax[1]], smax[2]
# cab-back outer face vs the shell front, at several heights above the rail
rows = []
for z in (0.05, 0.15, 0.25, 0.35, 0.45):
    for y in (0.0, 0.4, 0.7):
        cab = hit(tb, (0.6, y, z), (-1, 0, 0))
        sh = hit(ts, (-1.0, y, z), (1, 0, 0))
        rows.append({"z": z, "y": y, "cab_back_x": cab.x if cab else None, "topper_front_x": sh.x if sh else None,
                     "gap_mm": (sh.x - cab.x) * 1000 if cab and sh else None})
F["cab_vs_shell_front"] = rows
# roof: real roof z vs shell top over x
F["roof_vs_shell_top"] = [{"x": x, "truck_z": (h.z if (h := hit(tb, (x, 0, 1.5), (0, 0, -1))) else None),
                           "shell_z": (h.z if (h := hit(ts, (x, 0, 1.5), (0, 0, -1))) else None)}
                          for x in (-0.6, -0.45, -0.3, -0.2, 0.2, 0.7, 1.2)]
# real rail cap: y extent of the flat cap (z within 3 mm of rail top) at mid bed, both sides
cap = {}
for x in (0.3, 0.7, 1.1, 1.3):
    ys = [y for y in np.arange(0.55, 0.95, 0.002) if (h := hit(tb, (x, y, 0.5), (0, 0, -1))) and h.z > -0.004]
    cap[x] = [min(ys), max(ys)] if ys else None
F["rail_cap_flat_y_by_x"] = cap
# foot pads vs real rail: gap (pad underside - real surface) over a grid under each pad
fg = []
for o in feet:
    lo, hi = L.bbox(o)
    zs = []
    for x in np.arange(lo[0] + 0.01, hi[0] - 0.01, 0.005):          # 5 mm grid under the pad
        for y in np.arange(lo[1] + 0.005, hi[1] - 0.004, 0.005):
            h = hit(tb, (x, y, lo[2] + 0.05), (0, 0, -1))
            zs.append((lo[2] - h.z) * 1000 if h else None)
    v = [z for z in zs if z is not None]
    fg.append({"pad": o.name, "x": [lo[0], hi[0]], "y": [lo[1], hi[1]], "underside_z_mm": lo[2] * 1000,
               "gap_min_mm": min(v) if v else None, "gap_max_mm": max(v) if v else None,
               "gap_mean_mm": float(np.mean(v)) if v else None,
               "interfering_mm2": sum(1 for z in v if z < 0) * 25.0,
               "worst_interference_at_x_y": min(((z, x, y) for (x, y), z in zip(
                   [(x, y) for x in np.arange(lo[0] + 0.01, hi[0] - 0.01, 0.005) for y in np.arange(lo[1] + 0.005, hi[1] - 0.004, 0.005)], zs)
                   if z is not None), default=None), "samples_off_rail": len(zs) - len(v)})
F["foot_pads"] = fg
# rear: topper tail vs real tailgate (outer face, top)
tg_x = max(v.co.x for v in body.data.vertices)
tg_top = hit(tb, (1.45, 0.0, 0.5), (0, 0, -1))
F["rear"] = {"shell_rear_x": smax[0], "truck_rear_x": tg_x, "tailgate_top_z_at_x1.45": tg_top.z if tg_top else None}
print("FIT_JSON " + json.dumps(F, default=float))
sc = {"cab_gap_min_mm": min(r["gap_mm"] for r in rows if r["gap_mm"] is not None),
      "pad_gap_max_mm": max((f["gap_max_mm"] for f in fg if f["gap_max_mm"] is not None), default=-1),
      "pad_gap_min_mm": min((f["gap_min_mm"] for f in fg if f["gap_min_mm"] is not None), default=-1),
      "pad_samples_off_rail": sum(f["samples_off_rail"] for f in fg)}
L.report_scores(sc)
