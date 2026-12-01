"""S11 (Nate): 00_REFERENCE_R1T = Nate's supplied Onshape R1T (reference/r1t_nate_onshape.glb), not the proxy.

Drop-in for s11_truck.py: same collection (00_REFERENCE_R1T), same object name (R1T_BODY, plus R1T_WHEELS),
same datum (metres, X rearward, Z=0 on the bed-rail top, origin at the bed's inside front wall), so s12 / s13 /
s17 / p1 run unchanged after it. Flag: R1T_TRUCK=proxy runs the old procedural truck (s11_truck.py) instead.
The GLB was built by reference/build_glb.py (alignment constants and provenance: reference/PROVENANCE.md).

Scores are measured on the imported mesh by ray casts: rail-cap height, bed floor depth, the clear opening at
the tailgate (published 1,299 mm), length/width/height, so a mis-aligned or mis-scaled import fails the assert.
"""
import os
import runpy
import sys

import bpy
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
if os.environ.get("R1T_TRUCK", "nate") == "proxy":
    runpy.run_path(os.path.join(HERE, "s11_truck.py"), run_name="__blender_loop_step__")
else:
    sys.path.insert(0, HERE)
    import r1t_lib as L  # noqa: E402

    GLB = os.environ.get("R1T_GLB", os.path.join(L.MODEL, "reference", "r1t_nate_onshape.glb"))
    L.clear_scene()
    m = L.M()
    bpy.ops.import_scene.gltf(filepath=GLB)
    objs = {o.name.split(".")[0]: o for o in bpy.data.objects}
    body, wheels = objs["R1T_BODY"], objs["R1T_WHEELS"]
    for o in (body, wheels):
        o.parent = None
        o.matrix_world = o.matrix_basis.copy()           # keep the importer's Y-up -> Z-up basis
        L.link(o, "00_REFERENCE_R1T")
    for o in list(bpy.data.objects):
        if o.type == "EMPTY":
            bpy.data.objects.remove(o, do_unlink=True)
    L.assign(body, m["paint"])
    L.assign(wheels, m["tire"])
    body["TAILGATE_FACE_X"] = max(v.co.x for v in body.data.vertices)   # s17 reads it (cut volumes are proxy-sized)
    ground_z = min(v.co.z for o in (body, wheels) for v in o.data.vertices)
    gp = bpy.data.objects.new("GROUND", bpy.data.meshes.new("GROUND"))
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, ground_z - 0.01), scale=(60, 60, 0.02))
    gp = bpy.context.object
    gp.name = "GROUND"
    L.assign(gp, m["ground"])
    L.link(gp, "00_REFERENCE_R1T")

    V = {"ctx_side": ((-1.0, -9.0, 0.10), (-1.0, 0.0, -0.40), 33),
         "ctx_rear3q": ((5.2, -4.4, 1.2), (0.2, 0.0, -0.25), 34),
         "ctx_front3q": ((-7.4, -5.2, 1.0), (-1.8, 0.0, -0.35), 33),
         "ctx_top": ((-1.0, 0.0, 8.5), (-1.0, 0.0, -0.5), 30)}
    L.look(V, res=(1400, 800))

    bpy.context.view_layer.update()
    bvh = L.world_bvh([body])

    def ray(o, d):
        h = bvh.ray_cast(Vector(o), Vector(d))[0]
        return h

    rail = ray((0.7, 0.72, 0.6), (0, 0, -1))
    floor = ray((0.7, 0.0, 0.6), (0, 0, -1))
    xg = 1.15                                                    # just ahead of the tailgate inside face
    wl = ray((xg, 0.0, -0.10), (0, 1, 0))        # from the bed centre out to each inner wall
    wr = ray((xg, 0.0, -0.10), (0, -1, 0))
    bmin, bmax = L.world_bbox([body, wheels])
    scores = {
        "rail_cap_z_m": rail.z if rail else -9, "bed_floor_z_m": floor.z if floor else -9,
        "clear_opening_at_tailgate_m": (wl.y - wr.y) if wl and wr else -9,
        "length_m": bmax[0] - bmin[0], "width_m": bmax[1] - bmin[1], "height_above_ground_m": bmax[2] - ground_z,
        "rail_above_ground_m": -ground_z, "tailgate_rear_x_m": bmax[0], "front_x_m": bmin[0],
    }
    print("SCORE " + " ".join(f"{k}={v:.4f}" for k, v in scores.items()))
    L.report_scores(scores)
