"""S32 (Nate truck): Cycles stills of the seated topper on Nate's Onshape R1T - side, 3/4 rear, rear, plus a
close-up of the cab-roof / topper-front junction. Run after s11_truck_nate.py + s12_topper.py.."""
import os
import sys

import bpy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r1t_lib as L  # noqa: E402

V = {   # "nate_" prefix: the blender-loop runtime writes its own side/front/overhead stills
    "nate_side": ((-1.2, 10.5, 0.05), (-1.2, 0.0, -0.25), 36),
    "nate_rear3q": ((5.6, 4.4, 1.0), (0.4, 0.0, -0.05), 36),
    "nate_rear": ((8.0, 0.0, 0.35), (0.5, 0.0, -0.2), 40),
    "nate_junction": ((-0.9, 2.6, 0.85), (-0.1, 0.5, 0.35), 45),
}
paths = L.look(V, res=(1600, 1000), engine="CYCLES", samples=int(os.environ.get("R1T_SAMPLES", "96")))
L.report_scores({"stills": len(paths)})
