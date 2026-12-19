# Nate's R1T reference model (render lane only, not fitment authority)

* Source: `~/syncthing/downloads/Rivian R1T single part.step` (Onshape export 2026-10-13, AP242 tessellated, 354 MB,
  1,368 solids/shells, 3,792,205 triangles, metres). sha256 `6e1abac02739ebe4633b67355fe35adb3aa470407a0bac079b6b024d0afad9d4`. Original untouched; not committed (LFS-sized, forge-local).
* Reader: `step_tess.py` (numpy/re). Build: `build_glb.py` (Blender 5.3, `blender -b --python`): drops parts with bbox diagonal < 40 mm
  (255 bolts/clips), per-part Decimate to ~380 k tris, splits `R1T_BODY` (exterior, bed, tailgate, rails, interior shells) and `R1T_WHEELS` (tyres/wheels), exports GLB.
* Output: `r1t_nate_onshape.glb` sha256 `276c1801e5f075681720d8b9ce29cb6571bccc1956a4396a0832972a807e6d00` (13.2 MB, 379,496 tris).
* Rights: Rivian's guides forbid reproduction (insight 84139); Nate supplied this model himself; origin of the Onshape model beyond Nate's supply is not established. Do not redistribute.

## Alignment to the CAD datum (r1t_lib frame: X rearward, Z up, z=0 on bed-rail top, origin at bed inside front wall)
STEP is metres, Y up, rear = +Z. Proper rotation, no mirror, no scale: x = z_s - 1.348, y = x_s, z = y_s - 1.335.
Constants measured on the tessellation by triangle/plane slices: rail cap top y_s 1.333-1.336 (flat cap), bed front-wall inside face z_s 1.348 (y_s 1.05).
Measured after import (ray casts, `s11_truck_nate.py` scores): rail cap z -0.2 mm; bed floor z -473.2 mm (proxy -465);
**clear opening at x=1.15 (ahead of tailgate) 1300.6 mm vs published 1299**; tailgate inner face x 1.334, outer face x 1.543 (z -0.05) / 1.577 (z -0.2); tailgate top z -1.6 mm (proxy -32);
rail top above ground 1.336 m (params 1.366); length 5.6015, width 2.268 (incl. mirrors), height 1.927 (incl. antenna fin).
Real rail cap flat y: 0.664 inner to 0.802 (x 0.3) / 0.792 (x 0.7) / 0.778 (x 1.1) / 0.770 (x 1.3) (proxy 0.644 / 0.783 / 0.828).

## Use
`blender/s11_truck_nate.py` (drop-in for s11: same collection 00_REFERENCE_R1T, object R1T_BODY). `R1T_TRUCK=proxy` runs the old procedural `s11_truck.py`.
Then `s12_topper.py`, `s31_fit_nate.py` (fit numbers -> `fit_nate_truck.json`), `s32_stills_nate.py` (stills in `stills/`).
CPU-only runs: `BLENDER_GPU_LEASE=0 R1T_CYCLES_DEVICE=CPU`. Not run: s17_access / p1 (their tailgate cut volumes are proxy-sized; the real gate needs its own cut).
