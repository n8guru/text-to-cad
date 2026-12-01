"""Step 30 independent review checks (task 167986) — mesh-level, NOT the producer's code path.

Reads only exported artefacts (binary STLs written by assembly_step27 / export_step30_mount,
out/checks*.json) plus blender/params.json, so a defect in the producer's build123d check
helpers cannot pass silently here.  Run from the repo root after regenerating outputs:

    python models/r1t_topper/step27/evidence/step30_review/review_checks.py

Writes review_checks.json next to this file.  Exit 1 if any PASS-required check fails.
FINDING rows are review findings, never folded into PASS.  Nothing here is a fitment,
structural, sealing or approval statement: every vehicle value is drawing/published-number
derived and every port value is PROVISIONAL.
"""
import json
import struct
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
STEP27 = HERE.parents[1]
OUT = STEP27 / "out"
PARAMS = STEP27.parent / "blender" / "params.json"

# Rivian R1T Upfitting Guide Sept 2025 (sha256 847d036f...552a), re-read 2026-12-01:
# printed p.28 "Overall bed dimensions ... Maximum width 51.1 in (1,299 mm)";
# printed p.30 "Bed Width [exposed cargo width] 51.1 in (1,299 mm)".
# No tailgate width is published on pp.28-30; 1299 mm is a bed-width ESTIMATE of the gate.
PUBLISHED_BED_WIDTH_MM = 1299.0


def read_stl(path):
    """Binary STL -> (n,3,3) float array in the file's units (mm)."""
    b = Path(path).read_bytes()
    n = struct.unpack("<I", b[80:84])[0]
    if len(b) == 84 + 50 * n:
        rec = np.frombuffer(b[84:84 + 50 * n], dtype=np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)),
                                                              ("a", "<u2")]))
        return rec["v"].astype(float)
    tris, cur = [], []                      # ASCII fallback
    for line in b.decode("ascii", "replace").splitlines():
        t = line.split()
        if t and t[0] == "vertex":
            cur.append([float(x) for x in t[1:4]])
            if len(cur) == 3:
                tris.append(cur)
                cur = []
    return np.asarray(tris, dtype=float)


def bbox(tris):
    v = tris.reshape(-1, 3)
    return v.min(0), v.max(0)


def lower_edge_chord(tris, band=0.5):
    """Width (along the axis of largest extent among x/y) of vertices within `band` mm of min z."""
    v = tris.reshape(-1, 3)
    low = v[v[:, 2] <= v[:, 2].min() + band]
    span = low.max(0) - low.min(0)
    return float(max(span[0], span[1])), float(v[:, 2].min()), int(len(low))


def section_lateral(tris, h):
    """Plane z=h cut of the mesh: (extent, covered) along the wider of x/y.

    `covered` is the union length of the cut segments projected on that axis, so a bottom
    strip that is continuous across the leaf covers ~its full extent; a swoop or notch does not.
    """
    z = tris[:, :, 2]
    pts = []
    for t, zz in zip(tris, z):
        s = []
        for i, j in ((0, 1), (1, 2), (2, 0)):
            if (zz[i] - h) * (zz[j] - h) < 0:
                f = (h - zz[i]) / (zz[j] - zz[i])
                s.append(t[i] + f * (t[j] - t[i]))
        if len(s) == 2:
            pts.append(s)
    if not pts:
        return 0.0, 0.0
    seg = np.asarray(pts)[:, :, :2]
    ax = 0 if np.ptp(seg[:, :, 0]) >= np.ptp(seg[:, :, 1]) else 1
    iv = np.sort(seg[:, :, ax], axis=1)
    iv = iv[np.argsort(iv[:, 0])]
    cov, (a, b) = 0.0, iv[0]
    for lo_, hi_ in iv[1:]:
        if lo_ > b:
            cov += b - a
            a, b = lo_, hi_
        else:
            b = max(b, hi_)
    cov += b - a
    return float(iv[:, 1].max() - iv[:, 0].min()), float(cov)


def mesh_volume(tris):
    a, b, c = tris[:, 0], tris[:, 1], tris[:, 2]
    return float(np.einsum("ij,ij->i", a, np.cross(b, c)).sum() / 6.0)


def main():
    rows = []

    def row(name, status, **kw):
        rows.append({"name": name, "status": status, **kw})

    closed = OUT / "parts"
    access = OUT / "parts_access"

    # 1. tailgate-width lower hatch chord, measured on the exported closed-assembly leaf mesh
    leaf = read_stl(closed / "HATCH_LEAF_HATCH_LEAF_CARBON.stl")
    chord, zmin, nlow = lower_edge_chord(leaf)
    row("leaf_lower_edge_chord_from_exported_mesh",
        "PASS" if abs(chord - PUBLISHED_BED_WIDTH_MM) <= 0.5 else "FAIL",
        measured_mm=round(chord, 2), target_mm=PUBLISHED_BED_WIDTH_MM, band_mm=0.5,
        low_vertices=nlow, leaf_zmin_mm=round(zmin, 2),
        basis="published bed width p.28/p.30 used as tailgate-width ESTIMATE; no published tailgate width")
    lo, hi = bbox(leaf)
    upper = leaf.reshape(-1, 3)
    top = upper[upper[:, 2] >= hi[2] - 0.5]
    top_w = float(max(np.ptp(top[:, 0]), np.ptp(top[:, 1])))
    row("leaf_wider_at_bottom_band_than_top_band",
        "PASS" if chord > top_w else "FAIL", bottom_mm=round(chord, 2), top_mm=round(top_w, 2))
    # straight, continuous bottom: plane cuts just above the lowest point must already span the
    # full chord and be covered end-to-end (a rounded/swooping corner shrinks the low cuts).
    cuts = {}
    for dh in (0.25, 2.0, 5.0, 10.0):
        ext, cov = section_lateral(leaf, zmin + dh)
        cuts[f"+{dh}mm"] = {"extent_mm": round(ext, 1), "covered_mm": round(cov, 1)}
    # The tapered sides legitimately narrow the cut ~0.24 mm per mm of height (1296.6 at +10);
    # an R86 rounded corner (the rejected design) would lose ~114 mm by +5 mm.
    allow = {"+0.25mm": 1.0, "+2.0mm": 1.0, "+5.0mm": 2.0, "+10.0mm": 5.0}
    ok = all(c["extent_mm"] >= PUBLISHED_BED_WIDTH_MM - allow[k] and c["covered_mm"] >= 0.99 * c["extent_mm"]
             for k, c in cuts.items())
    row("leaf_bottom_is_straight_and_continuous_plane_cuts", "PASS" if ok else "FAIL", cuts=cuts)

    # 2. the leaf bottom does not exceed the published bed width (it must sit over the gate)
    lateral = float(max(hi[0] - lo[0], hi[1] - lo[1]))
    row("leaf_overall_lateral_extent_within_published_bed_width",
        "PASS" if lateral <= PUBLISHED_BED_WIDTH_MM + 0.5 else "FAIL",
        measured_mm=round(lateral, 2), limit_mm=PUBLISHED_BED_WIDTH_MM)

    # 3. sanity only: exported seal/surround meshes are non-degenerate (positive signed volume).
    # This does NOT prove watertightness or non-interference; the B-rep interference result is
    # the no_interference_closed_assembly row below.
    seal = read_stl(closed / "HATCH_BULB_SEAL_DD6139.stl")
    sur = read_stl(closed / "HATCH_HATCH_SURROUND_6061.stl")
    row("seal_and_surround_meshes_nondegenerate_sanity_only",
        "PASS" if mesh_volume(seal) > 0 and mesh_volume(sur) > 0 else "FAIL",
        seal_mm3=round(mesh_volume(seal), 1), surround_mm3=round(mesh_volume(sur), 1))

    # 4. access pose endpoint only (not a sweep; the 0-95 deg sampled sweep is the producer's
    # widened_leaf_clearance_* rows): raised leaf low point vs closed leaf low point
    leaf_open = read_stl(access / "HATCH_LEAF_HATCH_LEAF_CARBON.stl")
    lo_o, _ = bbox(leaf_open)
    row("access_pose_endpoint_leaf_low_point_rise",
        "PASS" if lo_o[2] > zmin + 250.0 else "FAIL",
        open_zmin_mm=round(float(lo_o[2]), 2), closed_zmin_mm=round(zmin, 2), min_rise_mm=250.0)

    # 5. producer regression reports (re-generated in this review run)
    chk = json.loads((OUT / "checks.json").read_text())
    counts = {}
    for c in chk["results"]:
        counts[c["state"]] = counts.get(c["state"], 0) + 1
    byname = {c["name"]: c for c in chk["results"]}
    row("full_regression_zero_fail",
        "PASS" if counts.get("FAIL", 0) == 0 and counts.get("PASS", 0) > 0 else "FAIL", counts=counts)
    row("no_interference_closed_assembly_still_pass",
        "PASS" if byname.get("no_interference_closed_assembly", {}).get("state") == "PASS" else "FAIL",
        detail=byname.get("no_interference_closed_assembly", {}).get("detail"))

    # 6. attachment mechanism: bridge axis in the exported mount packet vs the inspected source
    p = json.loads(PARAMS.read_text())["mount"]
    br = read_stl(OUT / "parts_step30_mount_closed" / "PORT_REF_BRIDGE_PROVISIONAL_11.stl")
    blo, bhi = bbox(br)
    ext = bhi - blo
    bridge_axis = "x_along_rail" if ext[0] >= ext[1] else "u_across_rail"
    recess_long = "x_along_rail" if p["port_x"] >= p["port_u"] else "u_across_rail"
    row("bridge_axis_vs_recess_long_axis_in_cad", "INFO",
        bridge_axis=bridge_axis, bridge_extent_mm=[round(float(e), 2) for e in ext],
        recess_long_axis=recess_long, recess_mm=[p["port_x"] * 1000, p["port_u"] * 1000])
    # Source observation (Weistec access-adapter.gif frame 0, sha256 93adde9b...1bd495, re-hashed
    # 2026-12-01): the bare port's oval recess is elongated along the rail and its central bridge
    # spans the recess SHORT axis (two openings either side, along the rail).
    # Hard-coded by design: it is a reviewer's reading of one image, not a measurable input.
    source_bridge_axis = "u_across_rail"
    row("cad_bridge_axis_matches_inspected_source_orientation",
        "FINDING" if bridge_axis != source_bridge_axis else "PASS",
        cad=bridge_axis, source_observed=source_bridge_axis,
        note="CAD bridge is parallel to the recess long axis; the inspected Weistec frame shows it "
             "across the short axis. Interface is labelled PROVISIONAL; this is a review finding "
             "for the next mount revision / P-CAL-01b, not a measured vehicle fact.")

    for f in ("checks_step30_hatch_width.json", "checks_step30_mount.json"):
        res = json.loads((OUT / f).read_text())["results"]
        row(f"producer_{f[:-5]}_all_passed",
            "PASS" if res and all(r["passed"] for r in res) else "FAIL", n=len(res))

    bad = [r for r in rows if r["status"] == "FAIL"]
    result = {"reviewer_task": 167986, "rows": rows,
              "summary": {s: sum(r["status"] == s for r in rows) for s in ("PASS", "FAIL", "FINDING", "INFO")}}
    (HERE / "review_checks.json").write_text(json.dumps(result, indent=1) + "\n")
    for r in rows:
        print(r["status"], r["name"], {k: v for k, v in r.items() if k not in ("name", "status")})
    print("STEP30_REVIEW_CHECKS", "FAIL" if bad else "OK", result["summary"])
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
