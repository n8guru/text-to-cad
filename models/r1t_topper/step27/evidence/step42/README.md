# Step 42 evidence (task 168319): bridge capture re-oriented to transverse

- `review_checks_rerun.json`: the step-30 reviewer's `evidence/step30_review/review_checks.py`, rerun
  unchanged on the regenerated outputs. Result: 11 PASS, 0 FAIL, 0 FINDING, 1 INFO.
  `cad_bridge_axis_matches_inspected_source_orientation` is now PASS (cad = source = `u_across_rail`).
  The reviewer's own `review_checks.json` (task 167986) is left unmodified.
- `step42_capture_sections.png`: B-rep sections at u = +8 mm (one jaw) for the closed, caught and
  released states. It shows the PROVISIONAL transverse bridge, the C-jaw, the PLF body and the recess.
  This is a diagnostic plot, not a render. Design study only: no measured fit, rating or approval.

Regenerated in PROVENANCE order. Results: checks_step30_mount 68/68 PASS, checks_step30_hatch_width
PASS, checks_step27 96 PASS / 0 FAIL / 12 OPEN, and `provenance.py --check` PROVENANCE_OK
(22 inputs, 759 outputs).
