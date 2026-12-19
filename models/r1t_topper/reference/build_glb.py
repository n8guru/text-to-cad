"""Blender (-b --python): Nate's Onshape R1T STEP -> review-size GLB in the topper datum frame.

Run:  R1T_STEP=<path .step> R1T_GLB=<out .glb> blender -b --python build_glb.py   (or via blender-loop step)

Datum frame (r1t_lib.py): metres, X rearward, Y (+) , Z up, origin = centreline at the bed's inside
front wall, Z=0 on the bed-rail top. STEP axes (metres, Y up, front = -Z, driver side = -X) map by a
PROPER rotation (x_b = z_s - FRONT_WALL, y_b = x_s, z_b = y_s - RAIL_TOP), no mirroring.
Constants measured on the STEP tessellation (triangle/plane slices; see PROVENANCE.md).
"""
import hashlib
import os
import sys

import bpy
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step_tess  # noqa: E402

STEP = os.environ.get("R1T_STEP", os.path.expanduser("~/syncthing/downloads/Rivian R1T single part.step"))
GLB = os.environ.get("R1T_GLB", os.path.join(os.path.dirname(os.path.abspath(__file__)), "r1t_nate_onshape.glb"))
RAIL_TOP = 1.335        # STEP y of the flat bed-rail cap top (1.333-1.336 along the bed)
FRONT_WALL = 1.348      # STEP z of the bed front-wall inside face at mid depth (y 1.05)
MIN_DIAG = 0.04         # drop bolts/clips smaller than 40 mm
TARGET_TRIS = 380_000
WHEELS = [(sx * 0.87, 0.43, sz * 1.745) for sx in (1, -1) for sz in (1, -1)]   # STEP x, y, z centres

parts = step_tess.load(STEP)
bpy.ops.wm.read_factory_settings(use_empty=True)
keep = {n: vt for n, vt in parts.items() if np.linalg.norm(vt[0].max(0) - vt[0].min(0)) >= MIN_DIAG}
diag = {n: float(np.linalg.norm(v.max(0) - v.min(0))) for n, (v, t) in keep.items()}
want = {n: min(len(keep[n][1]), 6000 * diag[n] ** 2 + 40) for n in keep}
k = min(1.0, TARGET_TRIS / sum(want.values()))
print(f"parts {len(parts)} -> {len(keep)}; source tris {sum(len(t) for v, t in parts.values())}")

mats = {c: bpy.data.materials.new(n) for c, n in (("paint", "R1T_REF_PAINT"), ("wheel", "R1T_REF_WHEEL"))}
mats["paint"].diffuse_color = (0.55, 0.56, 0.58, 1)
mats["wheel"].diffuse_color = (0.08, 0.08, 0.09, 1)
groups = {"paint": [], "wheel": []}
for n, (V, T) in keep.items():
    W = np.stack([V[:, 2] - FRONT_WALL, V[:, 0], V[:, 1] - RAIL_TOP], 1).astype(np.float32)
    me = bpy.data.meshes.new(n)
    me.from_pydata(W.tolist(), [], T.tolist())
    me.validate(clean_customdata=False)
    o = bpy.data.objects.new(n, me)
    bpy.context.scene.collection.objects.link(o)
    ratio = min(1.0, k * want[n] / len(T))
    if ratio < 0.98:
        m = o.modifiers.new("d", "DECIMATE")
        m.ratio = ratio
        bpy.context.view_layer.objects.active = o
        bpy.ops.object.modifier_apply(modifier=m.name)
    c = (V.max(0) + V.min(0)) / 2
    cls = "wheel" if diag[n] < 1.6 and any(np.linalg.norm(c - np.array(w)) < 0.42 for w in WHEELS) else "paint"
    me.materials.append(mats[cls])
    groups[cls].append(o)

tot = 0
for cls, name in (("paint", "R1T_BODY"), ("wheel", "R1T_WHEELS")):
    objs = groups[cls]
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.object.join()
    j = bpy.context.object
    j.name = j.data.name = name
    for p in j.data.polygons:
        p.use_smooth = True
    j.data.set_sharp_from_angle(angle=np.radians(35))
    tot += len(j.data.polygons)
    print(name, "tris", len(j.data.polygons))
bpy.ops.object.select_all(action="SELECT")
bpy.ops.export_scene.gltf(filepath=GLB, export_format="GLB", use_selection=True, export_apply=False)
sha = hashlib.sha256(open(GLB, "rb").read()).hexdigest()
open(GLB + ".sha256", "w").write(f"{sha}  {os.path.basename(GLB)}\n")
print(f"GLB {GLB} bytes {os.path.getsize(GLB)} tris {tot} sha256 {sha}")
