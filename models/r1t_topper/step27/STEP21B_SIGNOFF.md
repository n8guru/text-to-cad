# Step 21b: refreshed Nate-only design sign-off package

Project r1t-topper (924515), ledger step 21b, mesh task 174700. Producer: claude-sonnet-5-5.
This is a producer record. It is NOT an approval, and no agent may answer the card it feeds.
Only Nate can approve; silence is not approval.

## 0. Pin this card is bound to

| | |
|---|---|
| Repo / branch | `n8guru/text-to-cad`, `agents/forge/r1t-topper-step21b` |
| Sign-off pin | the commit that carries this file (the hash is quoted in the card, the step evidence and the completion result; a file cannot hold its own hash) |
| CAD content | integration of every accepted CAD change, all checked below |
| Included | 30a seal repair `0bb4c68121`; step-30 hatch width + sourced mount; step-42 transverse-bridge capture `89fd470f00`; step-44 review `a2cac0099c`; step-31 rear-camera provision `538fdd3264`; step-32c / step-45 reference truck `8633460e79` / `eb2155a521` |
| Not included | step 51 toolbox removal (`c4443e1b5b`, step 51 is blocked) and anything in steps 46/48/49/50/52 |

Why an integration commit: the step-44 review pin (`a2cac0099c`) carries 30a + 42 but not 31 or 32c/45, and the
older "sign-off pin" `f30662ca03` (step 31 + 32c on 30a) was never pushed and lacks 42. This commit merges them
(two merge commits, only generated files conflicted), regenerates every generated artefact from the merged source,
and checks it. Every source file other than the generated outputs is taken unchanged from the named parents.

## 1. Checks on this exact tree (rerun this session, `~/text-to-cad/.venv`)

| Check | Result |
|---|---|
| `cad/assembly_step27.py` (STEP, part STLs, sections) | STEP27_EXPORT_OK |
| `cad/checks_step27.py` (full regression) | **96 PASS / 0 FAIL / 12 OPEN** (STEP27_CHECKS_PASS, 7 min 54 s) |
| `cad/checks_step30_mount.py` | STEP30_MOUNT_PASS, 68 solid checks |
| `cad/checks_step30_hatch_width.py` | STEP30_HATCH_WIDTH_PASS |
| `cad/checks_step31_camera.py` | STEP31_CAMERA_PASS, 15 PASS / 0 FAIL / 1 OPEN |
| `cad/provenance.py --check` | PROVENANCE_OK, 24 inputs, 755 outputs unchanged |

The 12 OPEN checks are the same declared provisional items as before (port internals, hinge, keeper, seal and
truck-measurement items). The part count in the render is 218 (step 44 showed 220): step 31 replaced two hatch
glazing items, as recorded in `STEP31_CAMERA.md`.

## 2. Renders from this CAD (`evidence/step21b/`, sha256 in `STILLS.sha256`)

Blender/Cycles stills of the exact STL parts exported from this tree, placed on Nate's Onshape R1T reference
(step 45 GLB, datum-aligned), made with the managed `blender-loop` (run `r1t-task174700`, one move and one look per
step, ledger `loop_ledger.json`). They are not photographs, not a scan and not a fitment proof.

| File | Shows |
|---|---|
| `01_topper_on_r1t_rear3q.png` | Whole topper on the R1T from the rear three-quarter: one closed hatch, CHMSL light bar, louvred cage + glass side windows |
| `02_topper_on_r1t_side.png` | Side profile, roofline against the cab |
| `03_closed_rear_hatch_chmsl.png` | Straight-on rear, hatch closed, no fixed crossbar |
| `04_hatch_raised_tailgate_down_access.png` | Hatch raised, tailgate folded down, box in the bed (your point 1 on card 2081357) |
| `05_mount_capture_closed_cutaway.png` | Port Latch Foot jaw capturing the transverse bridge (provisional geometry) |
| `06_mount_released_cutaway.png` | Same, released |

Structural QC (not taste): each still was judged against a source-cited checklist by `muse/muse-spark-1.3-contributor`
through the `class:vision` router (not the producer), all six PASS. Raw judge output is in
`intention_qc_readiness.json`. The local Qwen judge could not start on this host (upstream exit), so the router
judge was used, as the gate allows.

Measured in the scene: topper roof 128.6 mm below the cab roof; closest cab/spoiler gap 0.006 mm; EPDM pad
gap −0.29 mm against the 4.0 mm datum; open-hatch low point 316.8 mm; hatch bottom 1299 mm.

## 3. Phase-3 pack summary (each document states its own base commit)

| Step | Pin | One-line finding |
|---|---|---|
| 33 structural / load | forage `1597378fa5a0`, CAD base `2cabd89ef0` | Reconciled mass budget **91.10 kg**; all six limit port cases clear SF 1.5 (min 3.47); the **10 g crash case does not** (2,598 N vs 2,500 N rating, SF 0.96, +3.9 %) so the product is **not crash-rated** and secondary retention is the lever; no FEA run; module latch SF 0.74 with 20 kg toolbox contents; hatch latch SF 1.32 at 1.5 kPa |
| 34 compliance | forage `168012698321` | 28 obligation rows (FMVSS 108/111/205, alterer duties, payload label, warranty, liability, recall duty); no compliance conclusion; items marked for qualified review (counsel / compliance engineer) |
| 37 CubCrafters DFM / cost | forage `300fb211a7da`, CAD base `2cabd89ef0` | Plausible for metal and hand-built composites, shell unproven; prototype about **$79k–$114k** (range $53k–$259k); tooling about $51k tier-1 ($67k all); unit cost about $24k–$28k; biggest risk is CubCrafters' capacity and appetite; RFQ unsent |
| 39 commercial viability | forage `a0141b52c09e` | Thin market, listed R1T toppers at or below about $3.2k; at the step-37 cost a $11,900 price does not break even at 50 units; proposal: paper cost-down, then a zero-spend waitlist, no deposits yet |
| 38 Rivian Upfit (optional) | forage `2956dcc01e95` | Outreach packet drafted, UNSENT, never blocking |
| 40 / 41 / 22a | text-to-cad `1f9fbe1539`; decision 2856476 | Public R1T dimensions documented; hatch bottom kept at 1,299 mm (bed clear opening), tape readings deferred by Nate; measurement protocol written for later |

Not done in the pack: steps 33 and 37 were computed on the pre-30a base `2cabd89ef0` and were not re-run on
this tree (their own re-run notes say the deltas are the hatch group mass, CG and latch numbers). Step 35 (IP) and
36 (attorney) are superseded and not part of this package.

## 4. What you should know before deciding

1. **Toolbox and glazing.** This pin still carries the default kit with a cage and a toolbox module. Your
   2026-12-01 direction (R1S profile, simple windows, no toolboxes, market-style hinge and struts) is steps
   46/48/49/50/52 and is **not applied** here. Approving this card approves the visual direction of this pin
   only; it does not close those steps.
2. **Reference-model fit observations (carried from the step-44 review, still true for the integrated tree):**
   closest cab/spoiler gap is about 0; modelled pad interference up to 7.6 mm against Nate's truck model; roof
   about 129 mm below the cab roof. These are calibration items for steps 22/46/50 and block any fitment claim.
3. **Open-hatch scene.** In the integrated open-access scene (`S5`, the source of image 04) the tailgate
   probe scores differ from step 44: 17 of 33 bed-to-gate rays clear, 84 of 240 gate probes bad, one tailgate
   mesh penetration. Step-32 verify task 165502 had already flagged the step-32 rear-bumper mesh intersecting the
   lowered tailgate in this scene; the cause here was not isolated. Judge image 04 by eye, not by those scores.
4. **Not claimed:** vehicle fitment, sealing, structural rating, crash safety, compliance, fabrication release,
   supplier willingness or price, and any approval by you.

## 5. Offer to Nate

Approve visual direction / Request changes. Request-changes text goes straight to the revision queue. No agent
answers for you.
