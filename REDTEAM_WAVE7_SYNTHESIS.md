# Seventh-Wave Residual-Gap Audit Synthesis — *Relativistic Soliton Mechanics*

**Audit ID:** `audit-korobochka-2026-12-24` (Wave 7 — final residual-gap closure)
**Audit date:** 2026-12-25. **Artifact:** Korobochka, *Relativistic Soliton Mechanics* (working paper, 31 Dec 2025), Zenodo 18109461; the 4,199-row permissioned Bluesky mirror and public X captures.
**Companion registers:** [`VALIDATED_ISSUE_REGISTER.md`](VALIDATED_ISSUE_REGISTER.md) · [`OPEN_GAPS.md`](OPEN_GAPS.md).
**Wave-7 report:** [43](audits/43-wave7-residual-gaps-and-operator-basis.md).
**Overall verdict:** **NO-GO unchanged**.

---

## 1. Bottom line

Wave 7 was the final attempt to close the remaining unverified items identified after Wave 6.

- **One new Minor finding** (`W7-OP-01`): under the paper's own field dimensions, at least one dimension-6 mixed term has no gradient — \((A_\mu A^\mu)^2\psi^*\psi\) — contradicting the statement that every surviving dimension-6 term contains a gradient. The claimed “7 monomials / 4 terms / 3 parameters” remains unreproducible because no operator list or selection rules are supplied.
- **Eq. (80) prefactor** is consistent with the standard Wheeler–Feynman direct-action normalization; no new defect. Distributional regularization remains unspecified.
- **All reachable remaining gaps are now ledgered** in [`OPEN_GAPS.md`](OPEN_GAPS.md): `[76]` remains closed-access; Figures 4/5 lack exact source/licence; the X root video was not transcribed; the mirror “3.6%” formula is missing; the full X timeline is login-walled; and the paper still supplies no soliton/nonlocal kernel.
- **No new Critical or Major finding.**
- **Updated normalized register:** **355 active rows = 16 Critical / 78 Major / 138 Medium / 123 Minor** (raw row counts with overlap caveat).

---

## 2. New Wave-7 finding

| ID | Severity | Finding | Source |
|---|---|---|---|
| **W7-OP-01** | **Minor** | Under the paper's own [A]=[ψ]=1 convention, \((A_\mu A^\mu)^2\psi^*\psi\) is a mixed, Lorentz-scalar, θ-neutral dimension-6 term with no derivative; therefore “without exception, every one of these terms contains a gradient” is false absent an unstated restriction. The 7/4/3 count is also unreproducible: no selection-rule list or code is in the artifact. | [43](audits/43-wave7-residual-gaps-and-operator-basis.md) §2 |

The controlling Major finding remains `A-23`/`02-F-05`: the “maximal coupling” basis is incomplete, dimension-5 parity is unsupported, and the dimension-6 enumeration is unpublished. `W7-OP-01` is a new local correction, not a new Major claim.

---

## 3. Gap ledger summary

| Gap | Status |
|---|---|
| `[76]` Marshall & Santos full text | `[UNVERIFIED]`; closed access |
| Dimension-6 7/4/3 list/code | Not supplied; now with explicit counterexample |
| Fig. 4 source | Probable Kamerlingh Onnes plot; exact citation absent |
| Fig. 5 source/licence | `[UNVERIFIED]`; resembles NOAO/Kitt Peak atlas |
| X root video (958 s) | Not transcribed; no local ASR |
| Post `3makfbzvzhk2c` “3.6%” formula | Missing formula/image; unverified |
| Full X timeline/edit history | Inaccessible |
| Soliton solution / nonlocal kernel | Not supplied |
| “1 part in \(10^{18}\)” mass constancy | Unsupported by cited sources; existing Major `00 F-12` |

---

## 4. Reproducibility

`python3 checks/verify_wave7_gaps.py` prints the dimension-6 candidate table and confirms at least one gradient-free mixed dimension-6 term under the paper's own field dimensions, and that the normalized [ψ]=3/2 changes the dimensions of the paper's “dimension-3/4” classes. Full output is described in audit 43 §2.

---

## 5. Final verdict

**NO-GO unchanged.** Wave 7 exhausts the reachable mathematical and source-level gaps; the remaining unresolved items are access limits or absent author data, not missing audit checks. The register stands at **355 active rows: 16 Critical / 78 Major / 138 Medium / 123 Minor** (raw counts). **GO-WITH-CONDITIONS** remains limited to critical study under the caveats in [`COMPREHENSIVE_AUDIT.md`](COMPREHENSIVE_AUDIT.md).

**Links:** [`VALIDATED_ISSUE_REGISTER.md`](VALIDATED_ISSUE_REGISTER.md) · [`OPEN_GAPS.md`](OPEN_GAPS.md) · [`COMPREHENSIVE_AUDIT.md`](COMPREHENSIVE_AUDIT.md) · [`REDTEAM_WAVE6_SYNTHESIS.md`](REDTEAM_WAVE6_SYNTHESIS.md) · [audit 43](audits/43-wave7-residual-gaps-and-operator-basis.md).

*End of Wave-7 synthesis.*
