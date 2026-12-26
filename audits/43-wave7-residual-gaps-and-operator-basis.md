# 43 — Wave-7 Residual Gaps and Dimension-6 Operator Basis

**Audit ID:** `audit-korobochka-2026-12-24` (Wave 7 — residual-gap closure attempt)  
**Audit date:** 2026-12-25. **Artifact:** Korobochka, *Relativistic Soliton Mechanics* (working paper, 31 Dec 2025; Zenodo 18109461; 104 pp.); the 4,199-row permissioned Bluesky mirror; public X root capture.  
**Scope:** remaining `[UNVERIFIED]` items after Waves 1–6: the unpublished dimension-6 operator count, the Wheeler–Feynman action prefactor, `[76]` Marshall–Santos, Figure 4/5 provenance, the X root video, and the “3.6%” formula post.  
**Reproduction script:** [`checks/verify_wave7_gaps.py`](../checks/verify_wave7_gaps.py).  
**Evidence labels:** `[OBSERVED]` directly present in the paper/mirror/source; `[DERIVED]` independent calculation; `[INFERENCE]` analytic judgment; `[UNVERIFIED]` inaccessible/not confirmable.

---

## 1. Bottom line

- **One new Minor finding is assigned:** `W7-OP-01`. Under the paper's own field counting, the sentence that every surviving dimension-6 term “contains a gradient” is false: the mixed operator \((A_\mu A^\mu)^2\psi^*\psi\) is Lorentz-scalar, θ-invariant, dimension 6, and has no gradient. The paper supplies no operator list or selection-rule specification, so its “7 monomials / 4 terms / 3 parameters” cannot be independently reproduced.
- **No new Critical or Major finding.** The existing Major `A-23`/`02-F-05` remains the controlling finding for the incomplete “maximal coupling” basis.
- **Eq. (80) prefactor:** the Wheeler–Feynman action normalization \(-μ_0/(8π)\) is consistent with the standard symmetric direct-action form; no new prefactor defect. Distributional convergence, self-action, and regularization remain unspecified.
- **Unresolved external gaps** (documented in [`OPEN_GAPS.md`](../OPEN_GAPS.md)):
  - `[76]` Marshall & Santos (1988) remains closed-access; specific “source relaxation” wording unverified.
  - Figure 4/5 exact source/licence remains unverified; Figure 4's visual identity is the Kamerlingh Onnes Hg resistance plot, Figure 5 is an unlabelled solar-spectrum montage.
  - X root video (958 s) was not transcribed; only its thumbnail/outer text were available.
  - The mirror post `3makfbzvzhk2c` (“3.6% accuracy”) lacks its formula/image; cannot be numerically checked.
  - Full X timeline remains login-walled; no complete X read.
  - The author supplies no soliton solution, nonlocal kernel, or dimension-6 list; those are intrinsic incompletenesses, not information-retrieval gaps.
- **Updated normalized register:** **355 active rows = 16 Critical / 78 Major / 138 Medium / 123 Minor** (raw row counts, overlap caveat).

---

## 2. Dimension-6 operator claim

### 2.1 The claim (`[OBSERVED]`)

> “Dimension 6 is interesting. It contains a rich number of terms, such as \(A^\mu A_\mu \partial_\nu\psi \partial^\nu\psi^*\) … Repeating the procedure by hand is impractical, so software was developed to investigate the forms. Overall, 7 monomials survive the selection rules and combine into 4 terms, with 3 new independent parameters … **Without exception, every one of these terms contains a gradient in one field or another** … From dimension 7 onward, there are only monomials that leave behind nonlinear terms in one of the PDEs, so the search ends there.” (p. 51)

No list of the seven monomials, no selection-rule definition, and no software is included in the artifact.

### 2.2 Independent enumeration under the paper's own dimensions (`[DERIVED]`)

The paper uses [A]=1 and [ψ]=1 (p. 51; its dimension-3/4 tables require this). Under that convention, mixed Lorentz-scalar, U(1)-neutral monomials of dimension 6 include:

| Candidate | Fields | Derivatives | Dimension | Gradient? |
|---|---|---:|---:|---|
| \((A_\mu A^\mu)^2 \psi^*\psi\) | 4 A, 2 ψ | 0 | 1+1+1+1+1+1 = 6 | **No** |
| \(F_{\mu\nu}F^{\mu\nu}\psi^*\psi\) | 2 A, 2 ψ | 2 | 2+2+1+1 = 6 | Yes |
| \(A_\mu A^\mu(\partial_\nu\psi)(\partial^\nu\psi^*)\) | 2 A, 2 ψ | 2 | 1+1+1+1+1+1 = 6 | Yes |
| \(A_\mu A_\nu(\partial^\mu\psi)(\partial^\nu\psi^*)\) | 2 A, 2 ψ | 2 | 6 | Yes |
| \(A_\mu A^\mu(\psi^*\Box\psi)+\) h.c. | 2 A, 2 ψ | 2 | 6 | Yes |
| \((\partial_\mu A^\mu)A_\nu A^\nu\psi^*\psi\) | 3 A, 2 ψ | 1 | 6 | Yes |
| \(i A_\mu A^\mu A_\nu(\psi^*\partial^\nu\psi-\psi\partial^\nu\psi^*)\) | 3 A, 2 ψ | 1 | 6 | Yes |
| \(A_\mu A^\mu(\psi^*\psi)^2\) | 2 A, 4 ψ | 0 | 6 | No (quartic ψ) |

This is **not** a claim of a complete independent EFT basis: several entries are related by integration by parts, and the last is excluded if the paper imposes the unstated rule that the interaction is bilinear in ψ. It is enough to establish two facts:

1. The statement that **no** dimension-6 surviving term is gradient-free is false under the paper's stated dimensions, because \((A_\mu A^\mu)^2\psi^*\psi\) is a legitimate mixed scalar unless an unstated restriction on A power is added.
2. The claimed **7/4/3** count is not reproducible: the answer depends on unwritten choices (maximum A power, whether second derivatives count, whether F²-type terms are retained, and whether total derivatives/IBP are removed). The artifact does not specify those choices.

The independent check is reproduced by `python3 checks/verify_wave7_gaps.py`. It also shows that with the physically normalized [ψ]=3/2, the one-ψ monomials called “dimension 3” are 7/2 and the two-ψ monomials called “dimension 4” are 5; the entire dimension-6 classification is therefore provisional until the field normalization is fixed.

### 2.3 Finding

**`W7-OP-01` — Minor — “All dimension-6 survivors contain a gradient” is false under the paper's own dimensions, and the 7/4/3 count cannot be reproduced without missing selection rules.**  
The controlling Major finding remains `A-23` (basis incomplete; dim-5 parity unsupported; dim-6 enumeration unpublished). This row records the specific gradient-free counterexample and the reproducibility failure. Confidence: high on the dimension count and the missing list; the exact intended 7 operators cannot be reconstructed from the artifact.

---

## 3. Wheeler–Feynman action prefactor (Eq. 80)

**Claim:** \(S_f = -\frac{\mu_0}{8\pi}\int d^4x\,J_\mu(x)\,\delta((x-x')^2)\,J^\mu(x')\,d^4x'\) (p. 40, Eq. 80).

**Check (`[DERIVED]`/`[OBSERVED]`):** This is the standard symmetric (half-retarded + half-advanced) Wheeler–Feynman direct-action normalization: the half-sum Green function contributes \(1/2\) times the \(μ_0/(4π)\) symmetric kernel. The prefactor is therefore consistent with the standard direct-action form. The expression remains a distribution-valued bilinear; the paper does not define a regularization, self-action subtraction, or convergence prescription for the double integral. No new finding is assigned; the existing `[UNVERIFIED]` note in audit 01 is narrowed to those distributional caveats.

---

## 4. Remaining source/media gaps

| Item | Status | Evidence / why unresolved |
|---|---|---|
| `[76]` Marshall & Santos (1988), *Found. Phys.* 18:185–223 | **Content `[UNVERIFIED]`** | Metadata/DOI confirmed; Springer returns 503/closed access; no author manuscript found. The specific “source relaxation” sentence cannot be checked directly. |
| Figure 4 (p. 63) | **Source identity probable, not cited** | Rendered image is the Dutch Kamerlingh Onnes Hg resistance plot; the paper gives no reference. Existing `13-FT-02/04` stand. |
| Figure 5 (p. 68) | **Source `[UNVERIFIED]`** | Rendered image is a multi-strip colour solar spectrum; resembles a NOAO/Kitt Peak FTS atlas image, but no credit/licence/source is supplied. |
| X root video `2001331712631214080` | **Not transcribed** | The public capture exposes a 958 s MP4; no ASR tool was available in the audit environment. Only the root text/thumbnail were reviewed. |
| Mirror `3makfbzvzhk2c` (“3.6% accuracy”) | **`[UNVERIFIED]`** | The post references a formula but has no attached image/formula in the mirror or public API view; the formula cannot be evaluated. |
| Full X timeline | **Inaccessible** | X is login-walled; only captures and the third-party mirror are available. |
| Paper's soliton/nonlocal sector | **Not supplied** | No field equation, kernel, or solution; cannot be independently constructed. This is an artifact incompleteness, not a retrieval gap. |

Also already covered: the “1 part in \(10^{18}\)” mass-constancy claim is contradicted by its cited Huntemann bound (`10⁻¹⁶/yr` on \(m_p/m_e\)) and remains under the existing Major `00 F-12`; no new row is added.

---

## 5. Residual reproducibility and limitations

- The operator table is a lower-bound counterexample set, not a complete basis; it demonstrates underdetermination, not the exact authorial enumerator.
- The mirror is selective; the root video and X edit history could not be checked.
- Closed-access citations remain `[UNVERIFIED]`; metadata existence is separated from claim support.
- No new personal/protected-trait or intent inference is made.

---

## 6. Net effect

Wave 7 closes the reachable portion of the last mathematical and media gaps, adds the Minor `W7-OP-01` correction to the dimension-6 claim, and records the remaining blockers in [`OPEN_GAPS.md`](../OPEN_GAPS.md). **NO-GO remains unchanged.**
