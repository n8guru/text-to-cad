"""S51 (Nate truck): Cycles stills for Step 51 - no toolboxes, simple windows in all four side sockets and the
single-pane rear hatch, seen from BOTH sides (the old default kit hid a toolbox in R1 on the passenger side).
Run after s11_truck_nate.py + s12_topper.py."""
import os
import sys

import bpy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r1t_lib as L  # noqa: E402

V = {
    "s51_side_driver": ((-1.2, 10.5, 0.05), (-1.2, 0.0, -0.25), 36),
    "s51_side_passenger": ((-1.2, -10.5, 0.05), (-1.2, 0.0, -0.25), 36),
    "s51_rear3q_driver": ((5.6, 4.4, 1.0), (0.4, 0.0, -0.05), 36),
    "s51_rear3q_passenger": ((5.6, -4.4, 1.0), (0.4, 0.0, -0.05), 36),
    "s51_rear": ((8.0, 0.0, 0.35), (0.5, 0.0, -0.2), 40),
}
names = sorted(o.name for o in bpy.data.objects)
scores = {
    "toolbox_parts": sum("TOOLBOX" in n for n in names),
    "cage_parts": sum("CAGE" in n for n in names),
    "side_window_panes": sum(n.endswith("_MOD_WINDOW_PANE_PC") for n in names),
    "hatch_glazing_panes": sum("HATCH_LEAF_GLAZING_PANE" in n for n in names),
}
paths = L.look(V, res=(1600, 1000), engine="CYCLES", samples=int(os.environ.get("R1T_SAMPLES", "64")))
scores["stills"] = len(paths)
L.report_scores(scores)
