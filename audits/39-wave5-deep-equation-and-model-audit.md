# 39 — Wave-5 Deep Equation, Model, and Numerical Audit

**Audit ID:** `audit-korobochka-2026-12-24` (Wave 5 — deep equation/model verification)  
**Audit date:** 2026-12-25. **Artifact:** Korobochka, *Relativistic Soliton Mechanics* (31 Dec 2025; Zenodo 18109461; 104 pp.).  
**Scope:** Independent verification of the final Lagrangian/coupling algebra, the nonrelativistic reduction sign chain, dimensional bookkeeping, and the Appendix C parameter space; correlation with the W4 numeric audit.  
**Reproduction script:** [`checks/verify_wave5_deep.py`](../checks/verify_wave5_deep.py) (pure Python standard library; no network; no writes).  
**Evidence labels:** `[OBSERVED]` printed page/text; `[DERIVED]` independent computation.

---

## 1. Bottom line

- **No new Critical, Major, or Medium equation defect** was found. The checks confirm the known defects: Eq. (147) sign chain, `16-GAP-01` field-normalization error, Eq. (198) `R∞`/`R_H`, Eq. (234) missing `2π`, and the Appendix C circular/fitted parameterization.
- **No new `W5-EQ` finding ID is assigned.**
- The coupling relations after minimal-coupling selection (`g1=2q/χ`, `κ=χ²/(2m)`, `g2=g1²/4`) are algebraically self-consistent; Eq. (168)'s coefficient `κg1²/2` becomes `q²/m` as printed.
- The Appendix C "geometric" `γ=1/(2π)` rejection is **conditional on `β=κ=1`** (for `δ=1.615`, the Lambert-W argument is −3.9489, outside the real `W_{-1}` domain [−1/e,0)). The paper's popular parameter choice is stated just before the test; for extreme `βκ` values the equation can have roots, but reaching CODATA α requires an absurdly small `βκ` (~10⁻³⁷²) and does not rescue the model as a zero-parameter prediction. This is a nuance, not a new defect.

---

## 2. Reproduction output

`python3 checks/verify_wave5_deep.py` produced (2026-12-25):

```json
{
  "eq147_expansion_residual": 0.0,
  "coupling_relations": {
    "2g2_over_g1sq": 0.5,
    "kappa_g1sq_over_2q2_m": 1.0,
    "eq168_A_coeff_over_q2_m": 1.0
  },
  "dimension_check": {
    "psi_dimension_natural": 1.5,
    "one_psi_AApsi_dimension": 3.5,
    "two_psi_kg_term_dimension": 5,
    "maxwell_F2_dimension": 4
  },
  "appendix_c": {
    "ratio_gamma_2_at_CODATA_alpha": 0.9875645856544395,
    "ratio_gamma_1_at_CODATA_alpha": 0.24689114641360987,
    "ratio_physical_gamma_at_CODATA_alpha": 0.006253825796360168,
    "root_gamma_2_delta_1.615": 0.007410396143875031,
    "root_gamma_physical_beta_kappa_1": null,
    "root_gamma_physical_beta_kappa_0.01": 0.006187369585141262,
    "lambda_we_arg_physical_gamma": -3.9488939408605654,
    "lambda_we_lower_bound": -0.36787944117144233,
    "d_ln_alpha_d_delta": 0.22890112739235371
  },
  "mode_spectrum": {
    "1d_string_n_3": 4.49688687e-10,
    "3d_cube_3_2_1": 5.608603324874083e-10,
    "ratio": 1.247219128924647
  },
  "eight_over_e7": {
    "value": 0.007295055724436132,
    "relative_error_vs_alpha": -0.0003147497456961095,
    "absolute_difference": -2.2968398638682774e-06,
    "inverse_alpha_c_over_v": 137.03599917759013
  },
  "compton": {
    "f0_EHz": 123.55899654893408,
    "reduced_compton_m": 3.8615926743523754e-13,
    "compton_m": 2.426310235380317e-12,
    "ratio_2pi": 6.283185307179586
  }
}
```

---

## 3. Checks by topic

### 3.1 Eq. (147) expansion (`A-20`)

The operator expansion `(∂t − i g1 φ/2)² Ψ e^{−iω0 t}` produces `−(ω0 + g1 φ/2)²`, not the printed `−(ω0 − g1 φ/2)²`; the difference is `+2 g1 ω0 φ Ψ`. The script's residual against the correct coefficient is `0.0`. This confirms the existing Major sign defect and its inherited chain.

### 3.2 Coupling algebra (`A-19`, `A-21`, `02-F-02`, `02-F-07`)

- `g2 = g1²/4` gives `2g2 = g1²/2`; Eq. (168) prints `(κ/2) g1² A^ν ρ`.
- `g1 = 2q/χ`, `κ = χ²/(2m)` gives `κ g1² = 2q²/m`, so `(κ/2) g1² = q²/m`; Eq. (190) prints `q² ρ A^ν/m`.
- The `g1` and `g3` signs in Eq. (100) remain as previously found; the covariant `A²` sign in Eq. (100)/(168)/(190) is the known error cluster (`A-19`). No new algebra defect.

### 3.3 Dimension bookkeeping (`16-GAP-01`)

With `∫ρ d³x = 1` (Eq. 33) and `ψ = √ρ e^{iθ}` (Eq. 37), `[ψ]=3/2` in natural units. The one-`ψ` monomials `A_μA^μψ`, `A_μ∂^μψ`, `(∂_μA^μ)ψ` therefore have dimension `1+1+3/2 = 7/2`, not 3; the two-`ψ` KG terms in Eq. (96) have dimension 5; Maxwell `F²` has dimension 4. The paper's p. 43 admission (`[ψ]=1` “taken for consistency”) is the self-stated reset. This independently confirms the Critical `16-GAP-01` result.

### 3.4 Appendix C parameter space (`B-17`, `A-38`, `D-01`)

- At CODATA α: `m_pred/m = 0.9875646` for `γ=2, β=κ=1, δ=1.615`; `γ=1` gives `0.2468911`; `γ=1/(2π)` gives `0.0062538`. The factor-4 relationship between γ=1 and γ=2 is exact (`0.9875646/0.2468911 = 4.000`).
- Solving `1 = (2π α γ²/β)[ln(8/(κα)) − δ]` for `γ=2, β=κ=1, δ=1.615` gives α = `0.007410396144` (1/α = 134.94555), **+1.549%** vs CODATA α — matching the W4 finding.
- For `γ=1/(2π), β=κ=1, δ=1.615`, the Lambert-W argument is `−3.9489 < −1/e`, so **no real root**; this confirms the paper's rejection under its stated `β=κ=1` choice. For a deliberately tiny `βκ=0.01`, a real root appears at α≈0.006187 (−15.2%), but this is not a physical parameter choice and does not restore a zero-parameter prediction.
- `d ln α/dδ ≈ 0.2289` near δ=1.615 (~12.5% over δ 1.5–2.0), confirming that the paper's “minute sensitivity” wording is false (`A-38`/`21-SYM-21`).
- “The 8 comes pure from ring geometry” is correct for the logarithm's argument `8/(κα)` (Kelvin/Neumann thin-ring constant), while the prefactor `8π` depends on the fitted γ=2. The prior W3 note conflating the two is corrected in the register (`W4-COR-04`).

### 3.5 3D vs 1D mode spectrum (`W4-PAPER-02`)

Eq. (164) prints `ν_n = n c/(2L)`, the 1D string spectrum. A 3D reflecting cube has `ν = (c/2L)√(n_x²+n_y²+n_z²)`; for (3,2,1) the ratio is `√14/3 ≈ 1.2472`. This confirms the W4-PAPER-02 Minor finding and shows the 3D density of states used in Eq. (166) does not follow from Eq. (164) alone.

### 3.6 Numerical identities (`W4-NUM-01` boundary; known non-errors)

- `8/e^7 = 0.0072950557244`; relative error vs CODATA α = `−0.031475%`, absolute difference `−2.29684×10⁻⁶` (2.30 ppm). Both statements in the public record are compatible only with the correct absolute/relative distinction.
- `c/v₁ = 1/α = 137.035999` is the standard Bohr-model identity, not evidence for `8/e^7`.
- `f0 = m_e c²/h = 123.5589965 EHz`; the Compton/ reduced-Compton ratio is exactly `2π = 6.283185`. The known Eq. (234) missing-2π defect stands.
- No new numeric defect found beyond `W4-NUM-01` (p. 61 positive `10¹⁶` exponent).

---

## 4. New findings in this report

**None.** All checks either confirm existing findings or add quantitative detail to them. The deep audit found no new Critical/Major/Medium equation or model defect.

---

## 5. Limitations

- The script uses double-precision arithmetic; it is sufficient for the quoted checks but not an interval-arithmetic proof.
- The paper's “dimension-6 7/4/3” enumeration remains unpublished/unverified; no operator list or code exists in the artifact.
- The nonlocal sector and soliton existence remain outside what can be numerically checked from the supplied paper.
- No new source archive or code was required beyond `checks/verify_wave5_deep.py`; it performs no network access and writes no files.
