# R1T topper — public measurement register

**Status:** public-data research, not vehicle metrology. Prepared 2026-12-01. Values apply to Gen-1 R1T unless stated. Published specifications apply only to their named datum/configuration; they do not certify topper fitment.

## Sources

- **R1** — Rivian, *R1T Upfitting Guide*, September 2025 (United States), official PDF: https://assets.ctfassets.net/2md5qhoeajym/5ysf6K5UtGtHedY1fMeClC/b83307f7e8f03838a1906bff88707f95/r1t-upfitting-guide-en-us-20250924.pdf (retrieved 2026-12-01). Printed pp.28-30 specs; p.59 bed/roof port diagram and ratings. The guide's p.2 notice restricts reproduction; this register reports numerical facts, not drawings.
- **R2** — Rivian R1T Owner's Guide, MY2022-24 v2024.19: https://assets.rivian.com/2md5qhoeajym/1cd09Qz1ZrFCRf6M6soQzD/4bc158982fe9d8a4a5a6bd6610d729e8/r1t-og-en-us-20240527.pdf (project research accessed 2026-11-28). Used for qualitative, undimensioned line art only.
- **R3** — same official guide as R1, p.59. Port positions are drawn but not dimensioned; ratings are not geometry.
- **R4** — Owner forum tape value of 1,373 mm for bed length, recorded in 22a protocol §1.2 as an 8 mm discrepancy against Rivian's 1,381 mm. Original post URL was not retained; weak anecdotal corroboration only. Protocol accessed 2026-12-01.

## Public dimension register

| Protocol items | Best public value | Source / cross-check | Uncertainty, CAD comparison |
|---|---:|---|---|
| X1 bed inside length at rail, tailgate up, without tonneau | 1,381 mm (54.4 in) | R1 p.30, retrieved 2026-12-01. R4 reports 1,373 mm, 8 mm shorter; prefer Rivian's named spec, retain forum discrepancy as likely datum/configuration or tape error. | Spec rounded; allow at least ±5 mm. CAD 1,381: delta 0. |
| Bed length at rail with tonneau | 1,377 mm (54.2 in) | R1 p.30, 2026-12-01 | 4 mm less than no-tonneau configuration; not conflict. Allow ±5 mm. |
| Bed length at floor, tailgate down (S4) | 2,130 mm (83.9 in) | R1 p.30, 2026-12-01 | Endpoint datum not illustrated. Existing CAD gate slab approx. 525 mm; its total envelope is not directly comparable. Published length exceeds its modeled 1,904 mm envelope by 226 mm, but reconcile endpoints before CAD adjustment. |
| Exposed bed width (Y1/S3) | 1,299 mm (51.1 in) | R1 pp.29-30, 2026-12-01 | Protocol's 1,277 mm wheelhouse width is narrower section, not conflict. CAD rail-inner 1,288 is 11 mm less, but not same datum. ±5 mm published rounding. |
| Bed height, tonneau open (Z3 proxy) | 465 mm (18.3 in) | R1 pp.29-30, 2026-12-01 | Closed-tonneau maximum cargo height is 432 mm; different state. Source calls this bed height, not expressly rail-cap plane. CAD 465: delta 0; ±5 mm. |
| Max cargo height, tonneau closed | 432 mm | R1 p.29, 2026-12-01 | 33 mm below open value; do not substitute for rail datum. |
| Overall height, Standard, 34-in tires, no antenna (Z2) | 1,834 mm (72.2 in) | R1 p.28, 2026-12-01 | CAD estimate 1,829; +5 mm, within protocol ±15 mm. Tire, suspension and ground state matter. |
| Overall height with roof crossbars | 1,910 mm (75.1 in) | R1 p.28, 2026-12-01 | +76 mm vs no-bar configuration; no bar spacing/port coordinates implied. |
| Bed-top accessory ports | Four shown; 2,500 N (551 lbf) per port | R1 p.59 diagram and text, 2026-12-01 | Count/function and rating only; no dimensioned centers or internal section. Rating is not custom topper capacity. |
| Roof crossbars | 113 kg dynamic / 353 kg static per pair (250/780 lb) | R1 p.59, 2026-12-01 | Capacity only, not crossbar station spacing or foot geometry. |

R1 is the only numeric primary source found for these specs. The R4 forum value is not an independent source of equivalent quality. Two presentations within one Rivian PDF are not independent corroboration.

## Checklist values without a public dimension

These protocol values remain proxy estimates, not published measurements. R2 line-art coordinates are undimensioned; uncertainty bands below are conservative screening allowances, not statistical confidence intervals. No public-source precision should be imputed.

| 22a items | Existing CAD/protocol value (mm) | Evidence gap and uncertainty | Delta / status |
|---|---:|---|---|
| Z1 rail-cap height above ground | 1,366 (protocol band 1,344-1,366) | No rail-to-ground spec found; tire, ride-height and ground dependent. At least ±22 mm. | No correction; provisional. |
| Z4, X5a spoiler tip | z +427; 132 forward | R2 line-art trace / proxy, not dimensioned; ±15 mm. | Provisional. |
| X5b cab rear at 4 heights; X5c spoiler root | forward offsets 150,164,172,180 at z 45,196,292,355; root 296 forward, z447 | R2 undimensioned outline / proxy; ±20 mm, perspective- and datum-sensitive. | Provisional. |
| X2 outer tailgate face; X3 top-cap thickness; X4 rail flat end | 1,441; 60; 1,365 | No public dimensional section found; face is proxy arithmetic (1,381+60); ±15-25 mm. | Unknown publication basis. |
| Y2 rail-cap flat/outer width; Y3 rail outer width; Y4 cab width | 139/184; 1,656; 1,600 | No dimensioned section found; R2 outline estimate ±20-30 mm. Exposed cargo width is not a substitute. | Provisional. |
| P1-P4 bed-port centers; P5 pitch/spans; P6 diagonals | x 307/1,154; half-y 724/710; pitch 847; spans 1,448/1,420; diagonals 1,665 | R1 p.59 draws ports but does not dimension them. Diagram-scaled proxy; allow ±30 mm centers, ±40 mm derived spans. | Retain as provisional, not OEM exact coordinates. |
| P7 cap flatness | “flat” | No public flatness requirement found; cannot estimate responsibly from illustration. | Unknown. |
| P8 port opening / internals | opening 70×34; depth 30; pin Ø8, pitch 25, axis 14 below cap, offset 4 | R1 p.59 is illustration only. 22a explicitly labels these guesses without published basis. Envelope uncertainty at least ±10 mm; pin/retention geometry wholly unknown. | Not evidence-backed; accessory load rating does not fill gap. |
| W1-W3 control-button positions; W4 footprint/recess | placeholder x 60/1,300; half-y 700; footprint unknown | Project's guide review found no button position, footprint or recess dimensions published. | Placeholder only; unknown. |
| Z5, S1-S3 tailgate cap/profile/shut gap/hinge; S4 surface/segment | -32; profiles absent; gap 0; hinge approx. rail−465 at x 1,381-1,441; +59 / 525 | No dimensioned tailgate section found. Proxy geometry, ±15-30 mm; profile and gap unquantified. | Provisional. S4 segment is not the 2,130 mm published full-bed datum. |
| C1 roof-glass port centers | x 1,600 and 675 forward; half-y 610 | R1 p.59 shows four ports without dimensions; diagram-scaled ±30 mm. | Provisional. |

## Conflict decisions and CAD deltas

1. Prefer R1's 1,381 mm bed-at-rail spec over the weak R4 1,373 mm owner tape value; preserve the 8 mm discrepancy rather than averaging unlike-quality observations.
2. Do not equate exposed bed width with rail-inner or rail-outer width; do not infer port coordinates from the undimensioned p.59 illustration or internals from load ratings.
3. Exact public-data matches: X1 1,381 and Z3 465. Z2 official 1,834 is 5 mm above the protocol's 1,829 estimate, within its tolerance. Public 1,299 exposed width is 11 mm wider than 1,288 rail-inner CAD but not the same datum. Tonneau-on bed length is 1,377 vs 1,381 without tonneau. Tailgate-down 2,130 cannot be directly compared with CAD slab until endpoint datum is reconciled. All remaining checklist dimensions are explicitly provisional or unknown.
4. These data do not establish vehicle fitment, sealing, structural capacity or manufacturing release. The official guide's reproduction notice and the project's separate rights question remain applicable; seek counsel before commercial reproduction/use of traced coordinates. No Nate action requested.
