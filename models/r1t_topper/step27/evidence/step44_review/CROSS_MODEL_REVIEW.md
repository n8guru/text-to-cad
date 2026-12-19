# Step 44 cross-model review (verbatim reviewer verdict)

- Reviewer model: **gpt-6.2-sol** (the producers of 30a / 42 were claude-opus-5-5)
- Reviewer: subagent `547f7eef-4976-4b92-b6ce-3a5ccd0dff6c`, run inside Forage mesh task **174579** (r1t-topper step 44). The orchestrator is claude-opus-5-5.
- Mode: read-only. The reviewer measured the exported STLs itself and opened all 12 fresh PNGs in this folder.
- Subject: n8guru/text-to-cad `agents/forge/r1t-topper` @ `89fd470f00254b11b8a397861f411c21962595b9`

**Overall: ACCEPT-WITH-FINDINGS for step 30's design-stage criteria.** There is no step-30 blocker. This is not vehicle fitment, a load rating, fabrication release, or Nate's approval.

### C1: PASS. Hatch width and nominal mechanical access
- `step27/drawings/DWG-27-011_hatch_leaf.svg` labels **STRAIGHT BOTTOM 1299**.
- The reviewer measured the exported `HATCH_LEAF_HATCH_LEAF_CARBON.stl` independently:
  - lowest 0.5 mm band: **1299.0 mm** across
  - top band: **947.2 mm**
  - the plane cuts are continuous at 1299.0 mm
- Decision 2856476 makes the **bed clear opening** the acceptance datum, not the wider exterior gate face. The S4 ortho and three-quarter views show the difference.
- `checks_step30_hatch_width.json` passes **18/18**. Overlap is zero against the shell, the dry surround and the lowered-gate keep-out at every sampled pose from 0 to 95°.
- S5 measured a lowest open-leaf point **316.8 mm** above the rail, and **10/10** cargo exit rays were clear.
- **Scope limit.** S5 uses a proxy gate slab and a **465 mm** bed-depth datum. The Onshape reference measures 473.2 mm. The nominal sweep does not show clearance on the real hinge-coupler path. The hinge, the keyed-handle keeper and the lower seal stay OPEN in `checks.json`.

### C2: PASS-WITH-FINDINGS. References and provisional attachment
- `STEP30_MOUNTING.md` and `STEP30_INDEPENDENT_REVIEW.md` record inspection of both operator links:
  - The Weistec install GIF shows a bridge **across** the oval recess.
  - TWRAPS shows pin-between-ears capture on an ABS wall-storage fixture, not on vehicle hardware.
  - Neither source gives dimensions or ratings that can be transferred.
- The reviewer measured `PORT_REF_BRIDGE_PROVISIONAL` at about **8 × 34 × 8 mm**, with the long side across the rail. Step 42 resolved the earlier axis finding: two C-jaws capture the transverse bridge, and the slider retracts 6.5 mm along the rail.
- `checks_step30_mount.json` passes **68/68**.
- `mounts.py`, `params.json` and the OPEN rows keep the port, linkage, lock interlock and preload labelled PROVISIONAL or OPEN.
- **Finding.** The historical TWRAPS photo hash could not be reproduced. Keep the dated inspection evidence, but do not describe it as re-verified bytes.

### C3: PASS-WITH-FINDINGS. Published pin and review evidence
- The local HEAD and the live fork branch both resolve to `89fd470f00…`.
- Results: **18/18** hatch checks, **68/68** mount checks, **11 PASS / 1 INFO** reviewer checks, and **96 PASS / 0 FAIL / 12 OPEN** in the full regression.
- The orchestrator reran the full regression and got STEP27_CHECKS_PASS, with `checks.json` byte-identical to the committed file. The reviewer did not rerun it.
- All 12 PNGs and the loop ledger were checked. **743/759** outputs regenerate byte-identically. The remaining differences are ordering or header-only, so do not call the outputs bit-reproducible.

### Findings
- **Major: downstream fit calibration, not a step-30 blocker.** On Nate's Onshape R1T:
  - The closest cab/spoiler clearance is effectively zero (**0.0036 mm**).
  - A single sampled pad gap is **0.50 mm** against the **4.0 mm** datum.
  - `reference/fit_nate_truck.json` reports up to **7.6 mm** of modelled pad interference.
  - The longitudinal slice at 450 mm height reads **−17.5 mm**.
  
  Under decision 98416 these carry into steps 22, 46 and 50. They block any fitment or release claim.
- **Minor.** The PASS note in `review_checks.py` and its JSON still says "parallel to the long axis". This is stale prose; both axis fields agree with the STL.
- **Minor.** The loop ledger's `bridge_span_mm ≈ 8` is the bridge diameter, not its 34 mm span.

### Step 21b card
Ask Nate to **accept the visual direction, request revisions, or hold**.
- Bind the card to the exact pin and render run.
- Show S3 side and junction, S4 closed rear, S5 open access, and S1/S2 capture and release.
- State: "1299 mm as built = clear opening, not gate skin; tape deferred."
- Flag:
  - the cab and pad observations
  - the proxy gate and the bed-depth mismatch
  - the unresolved port, hinge, keeper and seal
- Say that visual acceptance authorizes no fitment, sealing, rating, fabrication or production release.
