# Step 44: independent re-review of the combined step-30 result

| | |
|---|---|
| Subject pin | n8guru/text-to-cad `agents/forge/r1t-topper` @ `89fd470f00254b11b8a397861f411c21962595b9`. This combines 30a `0bb4c681` (seal repair), the step-30 review `211176e3` and step 42 (the transverse-bridge mount). |
| Review task | Forage mesh task **174579**, r1t-topper step 44. The orchestrator is claude-opus-5-5. |
| Independent reviewer | **gpt-6.2-sol**, subagent `547f7eef-4976-4b92-b6ce-3a5ccd0dff6c` inside task 174579. The producers of 30a and 42 were claude-opus-5-5, so the reviewer is a different model. |
| Verdict | **ACCEPT-WITH-FINDINGS** on all three step-30 pass criteria. **C1 PASS. C2 PASS-WITH-FINDINGS. C3 PASS-WITH-FINDINGS.** No blocker. |
| Not claimed | Vehicle fitment, a load rating, fabrication or production release, or Nate's approval. |

The reviewer's verdict is in `evidence/step44_review/CROSS_MODEL_REVIEW.md`, verbatim and condensed.

## 1. Reruns on the exact pin (this session)
- `cad/assembly_step27.py` regenerated the outputs with STEP27_EXPORT_OK in 49 s. The full comparison is in `evidence/step44_review/regen_compare.json`. Of the 759 PROVENANCE outputs:
  - **743 are byte-identical.**
  - 1 STEP file differs only in its header.
  - 2 assembly STEP files differ by about 98 bytes, in entity order only.
  - 9 section SVGs contain the same polygons with different path start vertices.
  - `SHELL_CARBON_SANDWICH.stl` has the same 4608 triangles, an identical vertex set, the same volume (66 514 387.93 mm³) and the same bbox; only the triangle order differs.
  
  The committed outputs were restored. This review changes no CAD.
- `checks_step30_hatch_width.py` gave **STEP30_HATCH_WIDTH_PASS** (18/18). Leaf clearance was 0 mm³ at every pose from 0 to 95°.
- `checks_step30_mount.py` gave **STEP30_MOUNT_PASS** (68 solid checks).
- The full `checks_step27.py` gave **STEP27_CHECKS_PASS** in 8 min 31 s at 1.16 GB RSS. The rewritten `out/checks.json` is **byte-identical** to the committed 96 PASS / 0 FAIL / 12 OPEN.
- `evidence/step30_review/review_checks.py` gave **11 PASS / 0 FAIL / 0 FINDING / 1 INFO**. The rerun output is `evidence/step44_review/review_checks_rerun.json`; the committed step-30 copy is left as historical evidence.
  - The leaf lower chord is 1299.0 mm and the top band 947.2 mm.
  - The bridge axis is `u_across_rail`, matching the source. The step-30 F1 finding is cleared.

## 2. Fresh blender-loop stills (run `r1t-task174579`, one move and one look per step)
The truck is **Nate's Onshape R1T reference** (step 45 GLB, datum-aligned), not the procedural proxy.

| Step | Script | Scores | Stills in `evidence/step44_review/` |
|---|---|---|---|
| S0_truck_nate | s11_truck_nate.py | rail cap z −0.2 mm, bed floor −473.2 mm, clear opening at the tailgate 1300.6 mm (published 1299) | S0_truck_nate_ctx_rear3q.png |
| S1_mount_closed | s30_mount_evidence.py closed | 12 parts, 1 transverse Ø8 bridge, release 0 | S1_…_assembled.png, S1_…_capture_cutaway.png |
| S2_mount_released | s30_mount_evidence.py released | release 1 | S2_…_capture_cutaway.png |
| S3_topper | s12_topper.py | 220 parts; roof step −129.5 mm; closest cab gap 0.0036 mm; pad gap 0.50 mm against the 4.0 mm datum | S3_topper_ctx_rear3q/junction/side_L.png |
| S4_closed_rear | s30_rear_evidence.py | ortho rear: the leaf bottom edge measures 1305.7 mm at row 600, against 1299 mm in CAD | S4_closed_rear_closed_rear(3q).png |
| S5_rear_access | s17_access.py | open-leaf low point 316.8 mm, cargo 135 mm over the rail, 10/10 rays clear | S5_rear_access_access_rear/rear3q/side.png |

`loop_ledger.json` is the harness ledger.

To reproduce the S0 step, this branch carries `blender/s11_truck_nate.py` and `reference/`, copied unchanged from step 45 at `eb2155a52`.

## 3. Findings carried forward
1. **Major: downstream calibration, not a step-30 blocker.** These observations are against the real-truck reference:
   - The closest cab/spoiler gap is about 0.
   - Modelled EPDM pad interference reaches up to 7.6 mm (`reference/fit_nate_truck.json`).
   - One sampled pad gap is 0.50 mm against the 4 mm datum.
   - The topper roof sits 129.5 mm below the cab roof.
   
   Route these to steps 22, 46 and 50 (decision 98416). They block any fitment claim.
2. **Minor.** The PASS note of `review_checks.py` still uses the pre-step-42 wording "parallel to the recess long axis". The S1/S2 `bridge_span_mm` ≈ 8 is the bridge diameter; the span is 34 mm.
3. **Note.** S5 uses the proxy-sized tailgate cut slab and the params bed depth of 465 mm. The reference measures 473.2 mm.
4. **Note.** The historical TWRAPS photo bytes were not re-verified; the dated inspection record stands.

## 4. Hand-off to the step 21b card (Nate only)
- Bind the card to the subject pin and this run.
- Show S3 side and junction, S4 closed rear, S5 access, and S1/S2 capture and release.
- State "1299 mm as built = bed clear opening, not tailgate skin (decision 2856476); tape deferred".
- List findings 1 and 3 and the OPEN port, hinge, keeper and seal items.
- Offer accept the visual direction / request revisions / hold.
- No agent-answered approval.
