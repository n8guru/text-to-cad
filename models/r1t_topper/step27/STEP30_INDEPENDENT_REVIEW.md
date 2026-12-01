# Step 30 — review of the combined hatch-width + accessory-port mounting revision (decision 2154445)

Reviewer record, Forage task 167986 attempt 1, 2026-12-01 (ledger r1t-topper step 30).
Subject pin: `n8guru/text-to-cad` `agents/forge/r1t-topper` @ `0bb4c68121eb6974c6f739c8db10159f3394a967`
(step 30a, producer task 164576), which stacks on task 147368 @ `2cabd89ef0`. **This review changes no CAD source, parameter or generated output.**
It adds only `evidence/step30_review/` and this file. **DEPLOY-N/A:** standalone CAD, not Forage serving code.

Who did the review: this record and the reviewer checks come from claude-opus-5-5. That is the **same model** as the 30a
producer (task 164576 reports `EXECUTED_MODEL: claude-opus-5-5`). The step notes ask for a different
provider/model, so a separate cross-model review was run inside this task. It is in
[§6](#6-cross-model-review) and named by model id. Neither review is the engine's ACCEPT QC
verdict, and neither is Nate's sign-off (step 21b).

## 1. Verdict summary

**Overall: NOT ACCEPTED as complete.** The step stays open; see §9 for the proposed split. The cross-model reviewer (gpt-6.2-sol, §6) FAILs criterion 1, and I agree with its reasoning:
- The CAD meets a 1299 mm *bed-width* datum exactly.
- In the rear view, the leaf falls about 229 mm short of the visible tailgate face (about 115 mm per side).
- So the CAD does not demonstrably satisfy the operator's words "span the tailgate width".
- Resolving this needs Nate to say which width he meant, plus a tape value. It does not need a CAD tweak.

| pass criterion | result (this reviewer / cross-model reviewer) |
|---|---|
| Authoritative CAD and drawings show a tailgate-width hatch bottom, plus mechanical access/clearance checks | **Geometry PASS, intent NOT MET / FAIL.** The exported leaf mesh has a straight, continuous 1299.0 mm bottom: plane cuts at +0.25/2/5 mm all span 1299.0 mm, fully covered. The top is 947 mm. DWG-27-011 labels it "STRAIGHT BOTTOM 1299". The 0-95° sampled sweep is clear. The full regression reproduces 96 PASS / 0 FAIL / 12 OPEN. In the open-access pose the leaf low point is 316.8 mm and 10/10 cargo exit rays are clear. But the 1299 mm datum is the bed's clear width, and the rendered leaf is visibly narrower than the proxy's ~1528 mm tailgate face (§3.2). |
| Both operator-linked mounting references inspected and cited; attachment mechanism explicit; provisional interfaces labelled | **PASS WITH ONE FINDING.** Both sources were re-fetched and re-hashed today. The mechanism is explicit (C-jaw slider around a reference bridge) and every port value is labelled PROVISIONAL. **Finding F1:** the CAD bridge runs *along* the recess long axis, but the inspected Weistec image shows the port bridge *across* it (§4.2). The producer's statement "Neither cited source establishes that axis" understates what the image shows. |
| Pushed exact pin, runnable geometry checks, fresh matching visuals, independent review; no fabricated fitment or final approval | **PASS.** The reviewer pin is in §8. All suites were rerun. A regeneration was byte-compared (§2). Six blender-loop steps rendered fresh stills of the exact CAD (§5). The cross-model review is in §6. No fitment, rating or approval is claimed. |

## 2. Reproduction from a fresh worktree

- The tree was checked out at the subject pin. LFS was pulled with `git -c lfs.fetchexclude= lfs pull fork`, because the repo's `.lfsconfig` excludes `models/**`. Without that flag, `provenance.py --check` reports LFS pointers as STALE.
- `checks_step30_hatch_width.py` gave **STEP30_HATCH_WIDTH_PASS** (18/18). The lower-edge slice measured 1299.0 mm against the 1299.0 target, and the shell-cut chord measured 1316.0 mm.
- `checks_step30_mount.py` gave **STEP30_MOUNT_PASS**, with 68 solid checks.
- The full `checks_step27.py` gave **96 PASS, 0 FAIL, 12 OPEN** in 9 min 21 s at 0.98 GB RSS. The rewritten `out/checks.json` is identical to the committed file. `no_interference_closed_assembly` PASSes: 220 parts, 24 090 pairs, and the same 9-entry designed-contact allow-list. The 491 mm³ seal/surround clash is gone, and the check was not relaxed.
- Regeneration ran `assembly_step27`, `make_drawings`, `make_bom` and `export_step30_mount`. `evidence/step30_review/regen_compare.py` then compared all 759 PROVENANCE outputs:
  - **743 are byte-identical**, including every closed, open and mount-packet STL.
  - 9 SVG sections differ only in the order of their path elements. Their sorted lines are identical.
  - 4 STEP files differ only in the FILE_NAME header timestamp.
  - The 2 full-assembly STEP files are the same size. They differ only in the numbering of presentation-style entities.
  - `step30_mount_manifest.json` differs only by the STEP hashes above.

  So the outputs are reproducible from source. STEP and SVG files are not bit-stable, and `provenance.py --check` cannot tell that cosmetic churn apart from a real change. The committed outputs were restored. This review does not alter them.

## 3. Hatch bottom (decision 2154445 part a)

### 3.1 Measured
`evidence/step30_review/review_checks.py` measures the *exported* closed-assembly mesh
`out/parts/HATCH_LEAF_HATCH_LEAF_CARBON.stl`. It does not use the producer's build123d helpers.
- Vertices within 0.5 mm of the leaf's lowest z span **1299.0 mm**, from 48 vertices.
- The top band spans **947.2 mm**.
- So the leaf widens downward. There is no inward swoop.
- The ortho rear still `S4_closed_rear_closed_rear.png` is 2350 mm across 1600 px. Its dark leaf bottom edge measures 1306 mm at row 598 and 1297 mm at row 602. That agrees with the CAD.

### 3.2 Source of the 1299 mm datum and an intent question for Nate
I re-opened the Rivian R1T Upfitting Guide (Sept 2025, sha256 `847d036f…552a`):
- Printed p.28 reads "Overall bed dimensions … Maximum width 51.1 in (1,299 mm)".
- Printed p.30 reads "Bed Width [exposed cargo width] 51.1 in (1,299 mm)".
- **No tailgate width is published on pp.28-30.**

The p.28 cite in STEP30_HATCH.md is correct. The value is the bed's clear width, used as a *tailgate-width estimate*, and it is labelled that way.

**Observation:** in the drawing-derived proxy, the exterior tailgate face is wider than that datum. The tail-light stripe at row 657 measures ~1528 mm. The rail caps run out to ±828 mm, and their inner edge is at ±644 mm. In a straight rear view, the 1299 mm hatch bottom therefore still reads narrower than the visible tailgate face.

The leaf covers the clear opening. It overhangs the inner rail-cap edge by about 5.5 mm per side.

Whether "span the tailgate width" meant the clear opening (as built) or the exterior gate face is an operator-intent question, not a CAD defect. It belongs on the step 21b card, alongside the tape value T5 (TAILGATE_CONTROL.md).

### 3.3 Access and clearance
- `widened_leaf_clearance_0…95` gives 0 mm³ against the shell, the dry surround and the lowered-gate keep-out.
- blender-loop S5 (exact `parts_access` CAD) measured:
  - the lowest raised-leaf point at 316.8 mm above the rail;
  - a 700×600×550 mm cargo proxy whose top sits 135 mm above the rail;
  - 10/10 exit rays clear.

The cargo block is a proxy, not a tested load.

## 4. Accessory-port mounting (decision 2154445 part b)

### 4.1 Sources re-inspected 2026-12-01
| source | what was fetched | hash | what it shows |
|---|---|---|---|
| Weistec accessory-port adapter, https://www.weistec.com/accessory_port_adapter_for_rivian.html (HTTP 200) | install GIF `/mm5/graphics/00000001/2/access-adapter.gif`, 3 frames, 1522×1015 | `93adde9b3f4a104763a606b979082e8b9759024416f38895b91fd1e74b1bd495` (**matches the producer's hash**) | Frame 0 shows a bare oval recess, elongated along the rail. A single central bridge carries an orange mark and joins the recess's two long walls, with an opening on each side along the rail. Frame 1 shows two adapter inserts placed into those openings on either side of the bridge, each with a threaded hole. Frame 2 shows an upper plate bolted with two button-head screws. The page text says accessories attach with M10 bolts. This is an aftermarket bolted adapter. |
| TWRAPS crossbar wall mount, https://twraps.com/es/products/cargo-crossbars-wall-mount-for-rivian-r1t-r1s (HTTP 200; product JSON) | 6 product images | tw1 `a83949c8…6611`, tw2 `66f612f5…be56`, tw3 `c80f3a97…f0b5`, tw4 `cd87b3b3…3840`, tw5 `a82a0ad6…8358`, tw6 `d417d81d…43dc` | tw2 ("WHAT YOU GET") shows two 8.85 × 3.15 in ABS wall plates. Each has two pin-between-ears stations, and the pin runs across the plate's short dimension. The text claims "the same 2-stage snap-on mechanism as on your truck" and "Built to sustain 800lbs gear attached to the cross bars". |

**Not established:**
- The producer's TWRAPS feature-photo hash `9db84e91…` could not be reproduced. The CDN now serves re-versioned images (`?v=178…`), so it is unknown whether the photo it named is among today's six.
- Neither source gives port dimensions, port depth, bridge section, latch internals or a load rating that transfers to a topper.
- Weistec frame 0 is a single marketing photograph of one port. Its model year, its position (bed or roof) and its perspective accuracy are not stated.
- The TWRAPS plate is a wall-storage surrogate. Its pin orientation relative to a vehicle rail is not stated.
- The 800 lb TWRAPS claim is correctly **not** used anywhere in this CAD. I checked STEP30_MOUNTING.md and mounts.py.

### 4.2 Finding F1: bridge orientation vs the inspected source
- In the CAD (`mounts.py` `port_pins_local`; `params.json` mount), `PORT_REF_BRIDGE_PROVISIONAL` is a Ø8 × 35 mm cylinder along local **x = along the rail**. That is parallel to the long axis of the 70 × 34 mm recess. The exported mount-packet STL measures 35.0 × 8.0 × 8.0 mm, with x the longest.
- The C-jaws approach it from +u (outboard) and retract along u. This is visible in the fresh cutaways S1 and S2.
- Weistec frame 0 shows the opposite: the bridge spans the recess **short** axis, transverse to the rail.
- The producer docs say "The bridge is drawn along the local rail axis … Neither cited source establishes that axis". As an observation, that is too strong. The source does show an orientation, but it does not *establish* it on Nate's truck.

**Severity:** not a geometry FAIL. The interface is explicitly PROVISIONAL, and it is already gated by OPEN `plf_port_internals_P-CAL-01b` (measure a reference foot and port before any fabrication). But the "sourced" capture concept as drawn would need re-orientation if the photo holds. A transverse bridge turns the slider into an along-rail stroke with the jaws entering from ±x. That changes PLF_BODY, PLF_HOOK_SLIDER, SEC-30-001 and DWG-27-012/013.

**Recommendation:** a follow-on mount step re-draws the capture around a transverse bridge, or carries both orientations as an explicit alternative until P-CAL-01b. It should also correct the "Neither cited source establishes that axis" sentence in STEP30_MOUNTING.md and in the mounts.py docstring. The docstring is a hashed input, so that edit requires regeneration, which is why this review does not edit it.

`review_checks.py` row `cad_bridge_axis_matches_inspected_source_orientation` reports **FINDING**. It does not fold this into PASS.

### 4.3 Mechanism explicitness and labels
The attachment is explicit and modelled at all four primary feet:
- foot body;
- C-jaw slider in 17-4PH;
- paddle;
- cam lock;
- detent;
- rail screws and shims;
- reference bridge.

`checks_step30_mount.py` proves the following, and nothing more:
- capture and uplift collision while closed;
- release clearance while lifted 0-40 mm;
- the same jaw is used in all four feet.

STEP30_MOUNTING.md, the mounts.py header, SEC-30-001 ("PROVISIONAL bridge; OPEN linkage/preload; design only") and `checks.json` OPEN rows keep these items PROVISIONAL or OPEN:
- port dimensions;
- drive link and lock interlock (#8);
- preload;
- allowables.

No OEM crossbar, port or TWRAPS capacity is transferred.

## 5. Fresh visuals (blender-loop run `r1t-task167986`, look after every step)

Exact CAD STLs from this pin were imported into Blender 5 / Cycles. The truck is the inherited **drawing-derived proxy** (step 32 improves it separately on another branch). It is not a scan. Each step's stills were read before the next move:

| step | script | scores (this run) | committed still |
|---|---|---|---|
| S0_truck_reference | s11_truck.py | length 5.318 m, rail 1.366 m (same as the producer's S0) | (harness stills only) |
| S1_mount_closed | s30_mount_evidence.py closed | 12 parts, 1 bridge, span 35.0 mm, release 0 | `S1_mount_closed_mount_closed_assembled.png`, `S1_mount_closed_mount_closed_capture_cutaway.png` |
| S2_mount_released | s30_mount_evidence.py released | release 1, bridge free of the jaws | `S2_mount_released_mount_released_capture_cutaway.png` |
| S3_topper | s12_topper.py | 220 parts, cab gap 22.4 mm, pad datum error 7e-7 mm | `S3_topper_ctx_rear3q.png` |
| S4_closed_rear | s30_rear_evidence.py | 220 CAD meshes; ortho rear | `S4_closed_rear_closed_rear.png`, `S4_closed_rear_closed_rear3q.png` |
| S5_rear_access | s17_access.py | leaf low point 316.8 mm, cargo 135 mm above the rail, 10/10 rays | `S5_rear_access_access_rear.png`, `S5_rear_access_access_rear3q.png` |

SHA-256 of every committed still, the loop ledger and both scripts are in
`evidence/step30_review/REVIEW_MANIFEST.json`. Publishing to forage.ink uploads failed: the droplet uploads
directory does not exist on this host route (scp "No such file or directory"). The stills are therefore cited from the
pushed pin (GitHub raw URLs in the manifest), like the step 32 evidence. No gen_request registration was made.
These are deterministic renders of CAD, not generations.

## 6. Cross-model review
`evidence/step30_review/CROSS_MODEL_REVIEW.md` contains the verbatim output of reviewer model **gpt-6.2-sol**. It ran as a subagent of task 167986 and was told not to modify files.

Its verdicts:
1. **FAIL**: tailgate width (bed-width datum, short of the visible gate face).
2. **PASS-WITH-FINDINGS**: mount. It independently confirms F1 and asks for a broader `params.json` provisional note covering `stem_*`, `chan_*`, `tooth_*` and `slider_travel`.
3. **PASS-WITH-FINDINGS**: checks and visuals.

Changes made in response to its critique of `review_checks.py`, all within this review folder (no CAD change):
- The weak "no inward swoop" endpoint test is now `leaf_bottom_is_straight_and_continuous_plane_cuts`. It uses plane cuts with a covered-length union and a taper-aware tolerance. The rejected R86 rounded corner would lose about 114 mm by +5 mm.
- The seal row is renamed `…nondegenerate_sanity_only`. Interference is proven only by the B-rep `no_interference_closed_assembly` row.
- The access row is renamed `access_pose_endpoint_…` because it is not a sweep.
- The hard-coded source axis is commented as a reviewer reading of one image.

Rerun result: 10 PASS, 0 FAIL, 1 FINDING, 1 INFO.

The broader `params.json` note is a hashed-input change, so it is deferred to the mount step (§9).

## 9. Proposed continuation (needs_split)
1. **Operator decision on the hatch-bottom datum.** Nate picks the bed clear opening (1299 mm, as built) or the exterior tailgate face. That face is about 1528 mm in the proxy, *not* a fabrication datum. **Accept when** the decision is recorded and T5 (rail-cap/tailgate section) plus the tailgate face width are taped, or explicitly deferred by Nate.
2. **Mount re-orientation to the source-observed transverse bridge (F1).** Re-draw PLF_BODY and PLF_HOOK_SLIDER around a bridge across the recess short axis, or carry both orientations as alternatives until P-CAL-01b. Correct the "Neither cited source establishes that axis" text and broaden the `params.json` PROVISIONAL note. Regenerate outputs and update SEC-30-001 and DWG-27-012/013. **Accept when** `checks_step30_mount.py`, the full `checks_step27.py` (0 FAIL) and `review_checks.py` all pass with F1 cleared, and provenance is OK.
3. **If decision 1 picks the exterior face: widen the leaf, shell cut and surround to the taped datum.** **Accept when** the hatch-width suite targets the new datum within 0.1 mm, the 0-95° sweep is clear, `no_interference_closed_assembly` PASSes unrelaxed, and drawings and BOM are regenerated.
4. **Independent re-review plus fresh blender-loop stills of the combined result.** Use a model different from the producer's. **Accept when** the reviewer's verdict covers all three step-30 pass criteria and names its task id. Then hand off to the step 21b card.

## 7. Still OPEN (unchanged; none closed by this review)
The 12 OPEN rows of `checks.json` remain, as listed in STEP30A_REVIEW.md §3:
- truck tape session;
- control wells;
- P-CAL-02 port positions;
- P-CAL-01b port internals;
- latch rating;
- release-cable quote;
- crash pulse;
- hook FEA;
- #5 leaf-bottom seal;
- #6 keyed-lock route (operator choice);
- #7 GN 7233 coupler curve;
- #8 drive link and interlock.

This review adds F1 (bridge orientation) and the §3.2 intent question for Nate.

**No physical calibration, purchase, vendor contact, vehicle fitment, structural/sealing rating, fabrication release or final visual approval is claimed.**

## 8. Pin
The reviewer commit on `n8guru/text-to-cad` branch `agents/forge/r1t-topper-step30` has sole parent `0bb4c68121eb6974c6f739c8db10159f3394a967`. The Studio ledger step 30 records its full SHA.
