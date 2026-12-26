# Open Gaps and Residual Uncertainty Ledger

**Audit ID:** `audit-korobochka-2026-12-24`
**Last updated:** 2026-12-25 (Wave 9)
**Canonical status:** [`VALIDATED_ISSUE_REGISTER.md`](VALIDATED_ISSUE_REGISTER.md) (355 active rows: 16 Critical / 78 Major / 138 Medium / 123 Minor; raw row counts with overlap caveat).
**Overall verdict:** **NO-GO** for established derivation; **GO-WITH-CONDITIONS** only for critical study.

This ledger tracks items that remain inaccessible, unverified, or intentionally outside the artifact-level scope. It is not a list of open action items for the author.

## Remaining gaps

| ID | Gap / claim | Current status | Evidence / blocker | Next feasible check |
|---|---|---|---|---|
| G-01 | `[76]` Marshall & Santos (1988) specific “source relaxation” claim | **Content `[UNVERIFIED]`** | DOI/metadata confirmed; Springer closed access; no public manuscript located | Obtain library text; compare the exact sentence |
| G-02 | Dimension-6 operator enumeration: “7 monomials / 4 terms / 3 parameters” | **Unreproducible**; `W7-OP-01` Minor | No list/code/selection rules in paper; independent examples include gradient-free \((A^2)^2\psi^*\psi\); see audit 43 | Author supplies operator list/code; redo in canonical normalization |
| G-07 | Full X timeline and edit history | **Inaccessible** | X login wall; only captures and third-party mirror available | Authorized archival capture; no claim of complete review |
| G-08 | Soliton solution and nonlocal kernel | **Not supplied** | No field equation, action, or numerical solution in artifact | Author supplies; otherwise remains unfalsifiable |
| G-09 | “One part in \(10^{18}\)” mass constancy | **Unsupported by cited sources** | Cited Huntemann bound is \(10^{-16}\)/yr on \(m_p/m_e\); existing Major `00 F-12` | Correct or withdraw; no additional row needed |
| G-10 | Historical/philosophical secondary sources | **Partially verified** | Peacock thesis body and Bohm printing verified; other background quotes remain secondhand | Primary archival checks; low impact |
| G-11 | X timeline deleted replies and removed equation image | **Unavailable** | Existing captures document removal/absence; no recovery path | No further work possible without archive |
| G-12 | `[71]` Campion Compton-scattering data rows | **Content `[UNVERIFIED]`** | TCD PDF timed out again; paper's three-row extraction remains unverified at source | Obtain the PDF and compare calibration/fit rows |

## Closed gaps

| ID | Gap / claim | Resolution | Evidence |
|---|---|---|---|
| G-03 | Figure 4 exact bibliographic source | **Resolved** as Comm. Leiden No. 124c (1911), KNAW Proc. 14 II, 818–821, graph at p. 820 | Exact visual match; see [audit 45](audits/45-wave9-source-closure-and-claim-completeness.md) §2; confirms `13-FT-04` |
| G-04 | Figure 5 exact atlas instrument/licence | **Resolved** as NOIRLab/NSO Kitt Peak FTS image | Visual match to `noao-sun.jpg`; credit N.A.Sharp, NOAO/NSO/Kitt Peak FTS/AURA/NSF; see [audit 44](audits/44-wave8-source-closure-and-inner-consistency.md) §2 |
| G-05 | X root video (958 s) content | **Resolved** as third-party Arvin Ash explainer, not author narration | Local Whisper transcript; root text introduces it as background; see [audit 44](audits/44-wave8-source-closure-and-inner-consistency.md) §3 and [`sources/x-root-video-note.md`](sources/x-root-video-note.md) |
| G-06 | Mirror post `3makfbzvzhk2c` (“3.6% accuracy”) formula | **Formula recovered**; 3.6% result remains unreproducible and is covered by `20-INV-13` | Image `bafkreigt...` is classical thin-core vortex-ring energy; no parameter definitions/substitution; see [audit 45](audits/45-wave9-source-closure-and-claim-completeness.md) §3 |

**Boundary:** no inference about personal identity, protected traits, private location, mental state, or intent. The audit is artifact-level and defensive only.
