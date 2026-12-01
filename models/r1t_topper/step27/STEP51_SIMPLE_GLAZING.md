# Step 51: no toolbox variants, simple side/rear glazing

Ledger: r1t-topper step 51 (split child of 48 / 46). Nate 12-01: drop the complicated toolboxes and use
simple windows so the renders can focus on the details. Status: producer work, NOT independently reviewed.

## Source design change (build123d, `step27/cad`)

* `side_socket.payload()` no longer has a `TOOLBOX` branch; `PAYLOAD_KINDS = ("WINDOW", "CAGE")`.
  Asking for `TOOLBOX` now raises `ValueError`.
* `assembly_step27.DEFAULT_KIT` is WINDOW in all four side sockets (was L1 CAGE, R1 TOOLBOX).
  CAGE (dog grate) stays an optional, non-default payload; `payload_set()` exports WINDOW + CAGE only.
* Side window = one flat 5 mm hard-coat PC pane per socket (2 per side). Rear hatch = the existing single
  inside-glazed pane (no mullion since Step 31). Both are unchanged in shape; only the variants went away.
* Toolbox rows removed from the material table, BOM tolerances (DWG-27-016), fastener joint J14 and the
  drawing set; the latch service-load check now uses a 9 kg WINDOW/CAGE module (no tool contents) and the
  module-removal sweep uses the WINDOW payload. Joint J13 (cage rail) is marked `optional`.
* Blender lane: `s14_anim.py` swaps WINDOW -> optional CAGE (was CAGE -> TOOLBOX); toolbox looks removed
  from `r1t_lib.LOOK`; docstrings updated.

## Regenerated

`assembly_step27.py` (STEP27_EXPORT_OK, 205 distinct parts, 86.4 kg), `make_bom.py`, `make_drawings.py`
(17 sheets; DWG-27-016 toolbox sheet no longer produced), `checks_step27.py` (result in the commit message).
No `*TOOLBOX*` part exists in out/parts, parts_open, parts_access or parts_payloads.

## Stills (Nate's Onshape R1T, blender-loop run `r1t-step51-t168061`, CPU Cycles 64 spp)

`evidence/step51/`: side_driver, side_passenger, rear3q_passenger, rear (hashes in SHA256SUMS).
In-scene counts: toolbox_parts 0, cage_parts 0, side_window_panes 4, hatch_glazing_panes 1.
These are producer working stills; the independent render and review belongs to ledger step 52.
Known, pre-existing: the reference GLB shows the passenger front door ajar (truck mesh, not topper).
Not addressed here (later steps): hatch hinge/struts/latch presentation (49), R1S profile / fit (50).
