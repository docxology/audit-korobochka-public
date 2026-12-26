# Audit 03 — Experimental Claims (§11, Appendices A and C)

**Primary artifact:** Korobochka, *Relativistic Soliton Mechanics* (Zenodo 18109461; DOI 10.5281/zenodo.18109461), PDF pages 1–104.

**Scope audited:** §11 (pp. 58–87), Appendix A (pp. 91–92), Appendix C (pp. 93–98), with cross-checks against the public claim register where relevant. Page numbers are printed/PDF page numbers.

**Method:** Read the supplied layout text and rendered PDF pages 58, 61, 64–66, 68, 84, 86, 95–97; recomputed all arithmetic, unit conversions, uncertainties, and algebraic factors independently with standalone Python. All numerical results below are reproducible from the stated inputs.

**Depends on:** No external peer review or independent replication was available. The original student lab report [71] and textbook [72] are not in the audit folder; the citation characterization of [49–52] is based on the reference metadata and standard literature context.

---

## Bottom-line verdict

The numerical content of §11 does not support the paper's strongest claims. §11.1 restates Planck's law rather than deriving it and imports the quantum assumption it claims to eliminate. §11.2 arrives at the London equation only after inserting the measured London penetration depth and an unmodeled condensate/phase-lock assumption, so the “derived without any postulation” claim is not supported. §11.4 contains historical exposition rather than a quantitative hydrogen calculation, and its Figure 6 Balmer wavelengths are partly wrong. §11.5 and §11.6 provide no quantitative derivation. §11.7 does reproduce the standard Compton shift, but Eq. (234) drops a factor of \(2\pi\), and the empirical “independent” determination of \(\omega_0\) is circular in the way the paper actually performs it: Table 1 converts MeV to EHz with \(h\), and Table 2 computes the benchmark from \(m_e\), \(\hbar\), and \(c\). Appendix C's 98.75% figure is a one-parameter consistency check that the paper itself then rejects. Appendix A's Cauchy–Schwarz statement is correct as a textbook bound, but the proposed evasion is qualitative and does not establish the paper's photonless claim. Appendix C's 0.03%, 1.2%, and \(8/e^7\) claims appear in public X posts but not in the paper.

**Ranking summary:** no Critical findings; 4 High; 5 Medium; 4 Low. The clearest hard numerical error is F-02 (missing \(2\pi\) in Eq. 234). The clearest reproducibility failure is F-03/F-04 (Compton “measurement” and tables).

---

## Itemized findings

### F-01 [High] §11.1 — Planck's law is restated, not derived; the quantization step is imported and \(\chi=\hbar\) is then fixed by assuming the result

**Evidence:**  
- p. 59–60: Planck's derivation is narrated through Eq. (164)–(165), ending with “each resonator could only hold a fixed and specific energy… and consequently identified the function \(F(\nu/T)\), producing what is known as Planck's distribution law” (Eq. 166).  
- p. 60: “Planck's mode restriction is an unnecessary postulation in retrospect, since the restriction follows directly from \(E=\chi\omega\)…”  
- p. 60, Eq. (167): \(\chi=h/2\pi=\hbar\); immediately followed by “Measuring the blackbody radiation yields the constant.”

**Analysis:** [OBSERVED] The paper does not derive the mean energy per mode, the geometric series, the 3D mode density factor \(8\pi\nu^2/c^3\), or the normalization. It jumps from the assumption \(E_n=n h f_0\) to Eq. (166). The only quantum input in Eq. (165), \(E_n=n h f_0\), is precisely the quantization postulate the paper says it removes; asserting it “follows directly from \(E=\chi\omega\)” is circular because \(\chi\) is defined as \(\hbar\) via Eq. (167), and \(\hbar\) is then obtained from the blackbody law in the sentence that follows. There is no comparison to measured blackbody data or residual analysis; Fig. 3 is a plot, not a fit. Eq. (163)'s \(E=b'\nu\) from equipartition is also unsupported: equipartition gives a temperature-dependent mean energy per mode, not a fixed linear \(E(\nu)\) relation.

**Correction / next check:** Either (a) present the standard derivation explicitly from mode counting and the partition function, state quantization as an independent input, and compare numerically to data, or (b) call §11.1 an interpretation of Planck's law, not a derivation. Define whether \(\chi\) is fixed by blackbody data or by definition; do not count both as independent evidence.

---

### F-02 [High] §11.7.6, Eq. (234) — Compton wavelength formula is missing a factor of \(2\pi\)

**Evidence:**  
- Eq. (233), p. 84: \(\lambda'_\gamma-\lambda_\gamma=\frac{2\pi c}{\omega_0}(1-\cos\theta)\).  
- Eq. (234), p. 84: \(\lambda'_\gamma-\lambda_\gamma=\frac{\chi}{mc}(1-\cos\theta)\), with the preceding line “Recall that \(E_0=mc^2=\chi\omega_0\).”

**Analysis:** [DERIVED] Substituting \(\omega_0=mc^2/\chi\) into Eq. (233) gives
\[
\lambda'_\gamma-\lambda_\gamma=\frac{2\pi c\,\chi}{mc^2}(1-\cos\theta)
=\frac{2\pi\chi}{mc}(1-\cos\theta)=\frac{h}{mc}(1-\cos\theta).
\]
Eq. (234) is therefore short by \(2\pi\approx6.283\). With \(\chi=\hbar\) from Eq. (167), Eq. (234) would give \(3.8616\times10^{-13}\,\mathrm{m}\) for the Compton wavelength, versus the standard \(h/(m_e c)=2.4263\times10^{-12}\,\mathrm{m}\). Eq. (238) later uses \(\omega_0=2\pi c/\lambda_C\), which is the correct relation; this confirms Eq. (234) is the inconsistent step, not a redefinition of \(\chi\).

On the derivation itself: [OBSERVED] Eqs. (232)–(238) do not assume the standard Compton formula. The wave-mixing route (204)–(232) obtains the same algebra from a two-state transition current, a beat frequency \(\Omega=\omega-\omega_0\), and phase matching \(k'_\gamma=k_\gamma-k\). However, it does assume the two-state mixing ansatz, the specific cross-current form, the selection of the lower-frequency branch, and the free-electron dispersion relation (225). Those are the kinematic inputs of standard Compton scattering in wave language; the derivation therefore reproduces the standard kinematics but is not independent of them. The angle dependence and the \(2\pi c\) factor in Eq. (233) are correct; the only algebraic defect is the dropped \(2\pi\) in Eq. (234).

**Correction / next check:** Replace Eq. (234) by
\[
\lambda'_\gamma-\lambda_\gamma=\frac{2\pi\chi}{mc}(1-\cos\theta)=\frac{h}{mc}(1-\cos\theta).
\]
Recheck every subsequent numerical statement that used the Compton wavelength; none in Table 1 used Eq. (234) directly, so Table 1 arithmetic is unaffected.

---

### F-03 [High] §11.7.7 — “\(\omega_0\) is independent of \(\hbar\) and mass” is contradicted by the actual data pipeline and Table 2

**Evidence:**  
- Table 1, p. 85: source frequencies are listed as \(160.07\) and \(632.06\) EHz; the text says energies “usually quoted in MeV” were converted to frequencies.  
- Open p. 85 text: “Coincidentally, \(\bar f_0\) lies near the theoretical value derived from CODATA 2022” (Table 2 lists \(c\), \(\hbar\), \(m_e\), and \(f_0=123.559\) EHz).  
- p. 86: “independent of any theoretical commitment… The measurement needs no \(\hbar\), no mass, no quantum postulates: only the speed of light and a wavelength.”

**Analysis:** [DERIVED] \(0.662\,\mathrm{MeV}=160.071\,\mathrm{EHz}\) and \(2.614\,\mathrm{MeV}=632.062\,\mathrm{EHz}\) only after dividing by \(h=6.62607015\times10^{-34}\,\mathrm{J\,s}\); the table's EHz values are exactly energy-to-frequency conversions via \(h\). Eq. (236) is homogeneous of degree one in frequency: if both \(f\) and \(f'\) are obtained as \(E/h\), then \(\bar f_0\) carries \(1/h\). The reported benchmark \(f_0=123.559\) EHz is \(m_ec^2/h\) (equivalently \(m_ec^2/(2\pi\hbar)\)), computed using \(m_e\) and \(\hbar\). Comparing the two cancels \(h\). Thus this is effectively a rest-energy/mass determination expressed in frequency units, not an independent determination of a soliton rest frequency. The statement in Table 2 that the result is “CODATA 2022 Recommended Values and Calculated \(f_0\)” also directly uses the constants the text says are unnecessary. Algebraically, Eq. (236) is simply a rearrangement of the standard Compton shift formula; extracting a rest frequency or rest energy from a single-angle Compton measurement is the standard Compton-wavelength/rest-mass determination, not a new observable specific to the soliton model.

**Correction / next check:** If the claim is to be made experimentally, provide raw Bragg wavelengths or detector calibration chains and show that frequency is anchored to a primary time/length standard without \(h\); state the calibration uncertainty inherited from the energy scale. Remove “independent of \(\hbar\)” from the table comparison, or label it explicitly as a consistency check of \(m_ec^2/h\).

---

### F-04 [Medium] §11.7.7, Tables 1–2 — data provenance, independence, and uncertainty propagation are overstated

**Evidence:**  
- p. 84–85: “Two experiments with publicly available data… one by a physics student and the other by a professional nuclear engineer… Values from three experiments are now integrated…”  
- Table 1 lists three rows: two Cs-137 rows from [71] and one Tl-208 row from [72]. References: [71] Ruairí Campion, Trinity College Dublin student lab report (2020); [72] Glenn F. Knoll, *Radiation Detection and Measurement*, 4th ed. (2010), a textbook.  
- p. 85: “The dataset was larger but some representative data that were not subject to systematic errors… were picked for purely demonstrative purposes.”  
- Table 1 uncertainties: \(f'\) errors \(\pm0.5\), \(\pm0.4\), none; angles \(90\pm5^\circ\), \(120\pm5^\circ\), \(180^\circ\).

**Analysis:** [DERIVED] The two Cs-137 rows are not independent experiments: they come from the same student report and the same source/calibration. The third row is cited to a textbook, not a primary experiment; the paper's description as “three experiments” and “one by a professional nuclear engineer” is therefore inaccurate. [OBSERVED] The reported \(\pm3.9\) EHz is consistent with the sample standard deviation of the three extracted values (computed \(3.97\) EHz) but ignores the stated angle uncertainties: propagating \(\pm5^\circ\) around \(90^\circ\) and \(120^\circ\) gives about \(\pm10.7\) and \(\pm6.6\) EHz, respectively. The Tl-208 row has no uncertainty at all. The selection of “representative” rows after discarding a larger dataset is not a random sample, so the quoted uncertainty is not a measurement error bar.

**Correction / next check:** Identify every row's original experiment and calibration; do not cite a textbook as an experiment. Include all accepted rows and propagate both angle and frequency errors. Report a \(\chi^2\) or full covariance, not a three-point sample standard deviation.

---

### F-05 [High] §11.2.2 — The London equation is reverse-fitted from the measured penetration depth and an ad hoc condensate assumption, not derived from the soliton model

**Evidence:**  
- p. 64: “there will be no macroscopic soliton density gradient… all carriers would have phase locked… \(\rho_t\) will be constant”; “act like one, or a ‘Bose-Einstein Condensate’.”  
- p. 65, Eq. (187): \(\lambda_L^2=m/(\mu_0 n_s q^2)\), followed by “The penetration depth was measured experimentally and determined to match the London equations [49, 50, 51, 52].”  
- p. 66: “The ‘un-derivable’ London equation was derived without any postulation.”

**Analysis:** [OBSERVED] The derivation takes the standard London penetration-depth relation (187) as an input, equates it to the screening length from the modified Maxwell equation (184), and solves for \(\kappa\) and \(g_1\) using the empirical room-temperature Coulomb constraint (175). That determines two couplings from two empirical relations; it does not predict the Meissner effect or \(\lambda_L\). The phase-lock/condensate assumption is stated phenomenologically and not derived; the paper itself says “a full explanation lies outside the remit” (p. 64). Consequently the result is a consistency fit, not the claimed postulate-free derivation. The paper also states “No reliance on [BCS] is necessary” (p. 64), but the phase coherence and constant macroscopic density it uses are exactly the BCS condensate ingredients it avoids modeling.

**Correction / next check:** Reframe §11.2.2 as a two-parameter consistency check of the modified Maxwell equation; if a derivation is claimed, derive the phase coherence and the \(n_s\) relation from the soliton dynamics (or explicitly specify BCS inputs), and predict \(\lambda_L\) before inserting it.

---

### F-06 [Medium] §11.2.2, Eqs. (184)–(189) — charge density \(\rho_t\) and carrier number density \(n_s\) are conflated; carrier charge/mass unspecified

**Evidence:**  
- p. 61, Eq. (170)–(171): \(\rho_t\) is explicitly the total charge density in Gauss's law; \(J_t^0=c\rho_t\).  
- p. 65: “the only free density left is the charge carrier density, so again \(\rho_t=n_s\).”  
- p. 65, Eq. (187): London form uses \(n_s\) as the standard number density; Eq. (188): \(\frac{\mu_0 n_s q^2}{m}=\frac12\mu_0\kappa g_1^2\rho_t\Rightarrow\kappa g_1^2=\frac{2q^2}{m}\) after setting \(\rho_t=n_s\).  
- p. 64 suggests BCS “Cooper pair” spinless carriers, but \(q\) and \(m\) are never assigned pair or single-electron values.

**Analysis:** [DERIVED] If \(\rho_t\) is a charge density (as defined in Eq. 170) and \(n_s\) is a number density (as in Eq. 187), then \(\rho_t=q n_s\), so Eq. (188) should carry an extra factor \(q\) and give \(\kappa g_1^2=2q/m\), not \(2q^2/m\). If instead \(\rho_t\) is a number density, the notation in Eqs. (168)–(175) is inconsistent with the charge-density identification. Separately, if BCS pairs are intended, \(q=2e\) and \(m\approx2m_e\), whereas the hydrogen-spectrum derivation uses \(g_1=2e/\hbar\); the coupling written in Eq. (189) then differs by a factor of two depending on the carrier convention. The paper does not state which convention it uses.

**Correction / next check:** Define \(\rho_t\), \(n_s\), \(q\), and \(m\) consistently (number versus charge density; pair versus electron) and redo Eqs. (168)–(192). Propagate the resulting factor into Eq. (189).

---

### F-07 [Medium] §11.3 — The promised flux-quantum derivation is absent

**Evidence:** p. 66, §11.3 “Flux Closure” consists of a placeholder: “[To be completed in the final revision of this paper. Here I will demonstrate how the spinless soliton creates the same ‘magnetic flux quantum’ in superconductors due to phase coherence … It was taken out from the paper to meet the deadline and will be added next year.]”

**Analysis:** [OBSERVED] There is no flux-closure calculation, no quantization condition, and no comparison to measured flux quanta in this section. Any claim relying on a derived flux quantum from the soliton phase is unsupported by the paper as supplied.

**Correction / next check:** Complete the section or remove references to flux quantization from claims; if retained, derive the phase integral \(\oint\nabla\theta\cdot d\ell=2\pi n\) with the correct normalization and compare numerically to \(h/(2e)\).

---

### F-08 [Medium] §11.4 / Figure 6 — No quantitative hydrogen derivation; Eq. (198) yields \(R_\infty\) rather than \(R_H\); Balmer tick labels are wrong

**Evidence:**  
- p. 68, Fig. 6: Balmer series labeled with lines at 384, 428, 484, 557, and 656 nm, with \(n=3,\dots,9\) labels above the spectrum.  
- p. 71, Eq. (198): \(R_H=\dfrac{m e^2 g_1^2}{256\pi^3\epsilon_0^2 c\chi}\).  
- p. 68 explicitly notes the Rydberg formula is “universal, if adjusted for reduced mass and atomic number,” but Eq. (198) uses the electron mass \(m\), not the reduced mass.

**Analysis:** [DERIVED] Using the paper's \(g_1=2e/\hbar\) and CODATA constants, Eq. (198) evaluates to \(R_\infty\approx10{,}973{,}731.58\,\mathrm{m^{-1}}\), the infinite-proton-mass value. The hydrogen \(R_H\) uses the reduced mass \(m_r=m_em_p/(m_e+m_p)\) and is lower by \(0.0544\%\), \(10{,}967{,}758.36\,\mathrm{m^{-1}}\); the formula therefore cannot be called \(R_H\) without the reduced-mass factor. More visibly, the standard vacuum/air Balmer wavelengths are approximately 656.3 (n=3), 486.1 (n=4), 434.0 (n=5), 410.2 (n=6), 397.0 (n=7), 388.9 (n=8), and 383.5 nm (n=9); Fig. 6 instead shows 428 nm and 557 nm as Balmer lines. 557 nm is not a Balmer line at all. The figure's spacing and the n-labels also do not correspond to the displayed wavelengths. The Bohr–Sommerfeld material on pp. 69–70 is historical narrative only; it contains no explicit Bohr–Sommerfeld quantization formula or numerical calculation to check.

**Correction / next check:** Replace Fig. 6 labels with computed \(R_H\) values for the stated transitions; insert the reduced mass into Eq. (198) or label it \(R_\infty\). If the soliton Hamiltonian is meant to predict the spectrum, explicitly solve its Coulomb problem and compare line frequencies numerically.
**W3 qualification (`audits/27` / `13 FT-06`):** the colored line positions in Fig. 6 are geometrically correct on a hidden \(1/\lambda\)-linear scale; the axis ticks are quarter-point wavelength values (427.9, 484.0, 557.1 nm), not Balmer line labels. Only the tick labels/caption mislead—do not say the line positions themselves are mislabeled.

---

### F-09 [Low] §11.4.5 and §11.4.8 — “Soliton mechanics” explanations and transition probabilities are programmatic, not quantitative

**Evidence:**  
- p. 72–74: qualitative claims that the soliton “does not radiate” as a steady state, that transitions occur through “nonlinear mixing,” and that the electron is “stretched out across the distance of 2a₀.”  
- p. 75: “An analysis of transition probabilities lies beyond the present scope…”  
- p. 75, Eq. (200) gives Fermi's golden rule; Eq. (202) gives \(\rho(\omega)=\omega^2 V/(\pi^2 c^3)\).  
- p. 74: line broadening attributed qualitatively to finite lifetime and atom-field coupling.

**Analysis:** [OBSERVED] The standard equations quoted in §11.4.8 are algebraically consistent (Eq. 200 has the correct golden-rule form; Eq. 202 is the standard two-polarization free-space mode density). However, the paper does not derive any transition rate, dipole matrix element, selection rule, or linewidth for its soliton, and the explanation of non-radiation in the ground state is an assertion rather than a calculation. The qualitative claims cannot be checked numerically against standard QM, and the paper concedes this scope limit.

**Correction / next check:** Either supply a concrete time-dependent soliton calculation for one transition (e.g., 2p→1s Einstein A coefficient) and compare with the measured rate, or mark the mechanism explicitly as interpretive motivation rather than a test.

---

### F-10 [Medium] Appendix C, Eqs. (254)–(256) — 98.75% is a consistency fit the paper rejects; 0.03%, 1.2%, and \(8/e^7\) are not in the paper; the Lambert-W formula is algebraically correct

**Evidence:**  
- p. 97: \(m_{\rm pred}/m=98.75\%\) for \(\beta=1,\kappa=1,\gamma=2,\delta=1.615\) (Eq. 255). The next paragraph rejects \(\gamma=2\): “the \(\gamma\) factor is impossible—a ring electron should have a \(\gamma\) equal to \(1/(2\pi)\)… A value of 2 would only make sense if the charge were half the radius of the Compton wavelength…”  
- p. 97: “The sensitivity of \(\alpha\) to \(\delta\) proves minute…” and “The toy ring electron theory must be rejected as physically impossible on geometric grounds.”  
- p. 97, Eq. (256): \(\frac1\alpha=-\frac{2\pi\gamma^2}{\beta}W_{-1}\!\left(-\frac{\beta\kappa e^\delta}{16\pi\gamma^2}\right)\).  
- Public claims only: X/Bluesky C-02 (1.2%), C-09 (0.03%), C-10 (\(8/e^7\)). None appears in the supplied paper.

**Analysis:** [DERIVED] Eq. (254) gives \(m_{\rm pred}/m=2\pi\alpha\gamma^2/\beta[\ln(8/(\kappa\alpha))-\delta]\); with the stated inputs it gives \(98.756\%\), matching Eq. (255). Because \(\gamma=2\) is the single tuned parameter and the paper itself declares it geometrically impossible, this is a consistency check, not a prediction. Solving the same equation for \(\alpha\) at \(\beta=\kappa=1,\gamma=2,\delta=1.615\) gives \(\alpha=0.0074104\), \(1/\alpha=134.946\), which is \(1.55\%\) above the CODATA \(\alpha\); it is not the measured value. Eq. (256) is algebraically correct for the model, but it is just the Lambert-W inversion of the same mass equation. The claimed minute sensitivity is not borne out over \(\delta=1.5\)–2.0: the solved \(\alpha\) ranges from \(-1.05\%\) to \(+11.48\%\) relative to CODATA. The public “\(-3\%\) to \(+7\%\)” robustness claim is not reproduced for that interval (paper claim absent). The \(0.03\%\) claim corresponds to \(8/e^7=0.00729506\), \(0.0315\%\) below CODATA \(\alpha\), a bare numerical coincidence with no derivation in the paper.

**Correction / next check:** Label Eq. (255) as a fit; retain the paper's rejection of \(\gamma=2\). If sensitivity is quoted, show the derivative and the parameter domain. Do not attribute \(8/e^7\) or the 0.03%/1.2% figures to the paper.

---

### F-11 [Low] Appendix A — Cauchy–Schwarz bound is stated correctly, but the proposed escape is not a model calculation

**Evidence:** Appendix A, pp. 91–92: “Classical stochastic fields satisfy \(g^{(2)}(0)\ge1\) by the Cauchy–Schwarz inequality: antibunched light violates this bound. Yet, such derivation assumes detectors passively measure time-averaged intensity… Accounting for this, antibunching emerges from the source dynamics…” and “classical waves interfere, and interference can produce correlation functions violating these bounds…”.

**Analysis:** [OBSERVED] The \(g^{(2)}(0)\ge1\) bound for a stationary positive classical intensity is standard and is stated correctly. The subsequent evasion is qualitative: detector dead time/source relaxation can affect measured click correlations, but the paper supplies no detector model, no stochastic-field calculation, and no reproduction of an antibunching curve. [INFERENCE] The claim that classical interference alone can violate the intensity Cauchy–Schwarz bound is not correct for a stationary positive intensity distribution; interference changes the mean intensity and its fluctuations, not the positivity of \(I(t)I(t')\). The PCSFT reference is cited as a separate framework, not derived or tested here. There are no Appendix A numerical results to reproduce.

**Correction / next check:** Define the detector response and source dynamics, compute \(g^{(2)}(\tau)\) for the proposed classical soliton model, and compare to the Kimble et al. antibunching data; otherwise state that Appendix A is an interpretive/philosophical argument, not a quantitative replacement for quantum optics.

---

### F-12 [Low] Figure 3 and minor algebra/notation slips

**Evidence:**  
- p. 58, Fig. 3 vertical axis: “Spectral Energy Density (kJ/m³·nm)” with 5500 K peak near \(8\times10^{11}\).  
- p. 65, Eq. (185): boundary at \(z=0\), but solution is written \(B_z=B_0e^{-x/\lambda_L}\).  
- p. 95, Eq. (247): \(E=mc^2=(\sqrt{mc})\cdot(\sqrt{mc})\); at face value the product is \(mc\), not \(mc^2\).  
- p. 61: “Coulomb's law… verified to an extraordinary degree, \(10^{16}\) or higher”—if read literally as a positive exponent, this is not a valid precision statement; likely a missing minus sign.

**Analysis:** [DERIVED] For \(T=5500\,\mathrm{K}\), the Planck peak is at \(\lambda_{\rm peak}\approx527\,\mathrm{nm}\), and the spectral energy density per unit wavelength is
\[
u_\lambda=\frac{8\pi hc}{\lambda^5(e^{hc/\lambda k_BT}-1)}
\approx 8.64\times10^{5}\,\mathrm{J\,m^{-4}}
\approx 8.64\times10^{-7}\,\mathrm{kJ\,m^{-3}\,nm^{-1}}.
\]
The plotted value \(8\times10^{11}\) is off by about 18 orders of magnitude in those units. [OBSERVED] The boundary-coordinate and square-root notation errors are local and do not propagate, but they reduce confidence in the typesetting/checking of displayed calculations.

**Correction / next check:** Regenerate Fig. 3 with consistent units (state whether \(u_\lambda\) per metre or per nanometre, or plot spectral radiance \(B_\lambda\)); correct Eq. (185) to \(z\); correct Eq. (247) to \(E=mc^2=m c^2\); fix the Coulomb-precision exponent.

---

### F-13 [Low] §11.2.2 — Pippard/Shoenberg citations do not validate the paper's local coupling as claimed

**Evidence:** p. 65: “The penetration depth was measured experimentally and determined to match the London equations [49, 50, 51, 52].” References: [49] Shoenberg (1940), colloidal mercury; [50] Pippard (1947), penetration-depth method; [51] Pippard (1950), field variation of penetration depth; [52] Pippard (1953), field/current relation.

**Analysis:** [INFERENCE] These are genuine penetration-depth experiments, but Pippard's 1950/1953 work is known for showing that the penetration depth depends on magnetic field and mean free path and for motivating a nonlocal generalization of the London relation. Citing them as simply confirming the London equations overstates the match; at minimum the paper should state the regime (pure limit, low field, local limit) in which the London form applies. No numerical \(\lambda_L\) from these references is used in the paper, so the citation is illustrative rather than a quantitative validation.

**Correction / next check:** Quote the measured \(\lambda_L\), material, temperature, and field for at least one cited dataset, and compare it to the model's predicted \(\lambda_L\) before fitting. Acknowledge Pippard's nonlocal corrections where relevant.

---

### F-14 [Low] §11.5–§11.6 — Photoelectric effect has no equations; Thomson cross-section is quoted, not derived

**Evidence:**  
- §11.5, pp. 76–77: qualitative description of threshold, intensity proportionality, work function, and extraction of \(\chi\); no equation for \(E_k=h\nu-\Phi\) or photoelectric cross-section.  
- §11.6, p. 77, Eq. (203): \(d\sigma/d\Omega=\frac12 r_e^2(1+\cos^2\theta)\), described as Thomson's equation; no derivation from the paper's bilinear field and no total cross-section or polarization analysis.

**Analysis:** [OBSERVED] Eq. (203) is the standard unpolarized Thomson differential cross-section and is correct. Nothing in §11.5–11.6 tests the soliton ontology quantitatively; the photoelectric section states standard facts and asserts a “nonlinear mixing” explanation without an equation, while the Thomson section repeats the standard result. [INFERENCE] “Thomson scattering operates entirely within the linear regime of the bilinear approximation” is an assertion, not a demonstrated derivation.

**Correction / next check:** For the photoelectric effect, write the model's threshold condition and cross-section (or cite the Lamb–Scully semiclassical calculation with its assumptions). For Thomson scattering, derive Eq. (203) from the bilinear Lagrangian or explicitly label it as an input formula.

---

## Reproduced numerical checks

All "independent" values were calculated in standalone Python from the stated inputs and CODATA 2022 values; `h = 6.62607015e-34 J s`, `ℏ = h/(2π)`, `m_e = 9.1093837139e-31 kg`, `c = 299792458 m/s`, `α = 7.2973525643e-3`.

| # | Check (paper location) | Input(s) | Paper value | Independent value | Verdict |
|---|---|---|---|---|---|
| 1 | Planck formula coefficient, Eq. (166), p. 60 | Symbolic | \(B(\nu,T)=8\pi h\nu^3c^{-3}/(e^{h\nu/k_BT}-1)\) | Standard spectral energy density \(u_\nu\); coefficient correct for \(u_\nu\) (not spectral radiance \(B_\nu=2h\nu^3/c^2\)) | Formula correct for energy density; no derivation; notation ambiguous |
| 2 | Fig. 3 peak, p. 58 | \(T=5500\) K, Planck \(u_\lambda\) | Plot peak \(\sim8\times10^{11}\) kJ m⁻³ nm⁻¹ | \(\lambda_{\rm peak}=527\) nm, \(u_\lambda=8.64\times10^{-7}\) kJ m⁻³ nm⁻¹ | **FAIL** — vertical scale/label inconsistent by \(\sim10^{18}\) |
| 3 | Rydberg constant from Eq. (198), p. 71 | \(g_1=2e/\hbar\), CODATA | symbolic \(R_H\) | \(R_\infty=10{,}973{,}731.58\) m⁻¹; CODATA \(R_\infty=10{,}973{,}731.568\) m⁻¹ | Formula algebra correct; yields \(R_\infty\), not \(R_H\) |
| 4 | Hydrogen reduced-mass correction | \(m_r=m_em_p/(m_e+m_p)\) | not included | \(R_H=10{,}967{,}758.36\) m⁻¹; \(0.0544\%\) below \(R_\infty\) | **FAIL as labelled \(R_H\)**; omitted despite prose mention |
| 5 | Fig. 6 Balmer wavelengths, p. 68 | Hydrogen \(n\to2\) | 384, 428, 484, 557, 656 nm | 383.7, 389.0, 397.1, 410.3, 434.2, 486.3, 656.5 nm (vacuum) | **FAIL** — 428 and 557 nm are not Balmer labels; several transitions mislabeled |
| 6 | Thomson differential cross-section, Eq. (203), p. 77 | Standard \(r_e\) | \(\frac12 r_e^2(1+\cos^2\theta)\) | Standard unpolarized Thomson result | **PASS** (quoted, not derived) |
| 7 | Compton shift factor, Eq. (233) vs Eq. (234), p. 84 | \(\omega_0=mc^2/\chi\), \(\chi=\hbar\) | Eq. (234): \(\lambda'-\lambda=\chi/(mc)(1-\cos\theta)\) | Correct: \(2\pi\chi/(mc)(1-\cos\theta)=h/(mc)(1-\cos\theta)\) | Eq. (233) PASS; Eq. (234) **FAIL by \(2\pi\)** |
| 8 | Table 1 row 1, p. 85 | \(f=160.07\) EHz, \(f'=69.28\) EHz, \(\theta=90^\circ\) | 122.1 EHz | 122.146 EHz | PASS |
| 9 | Table 1 row 2 | \(f=160.07\) EHz, \(f'=55.73\) EHz, \(\theta=120^\circ\) | 128.2 EHz | 128.245 EHz | PASS |
| 10 | Table 1 row 3 | \(f=632.06\) EHz, \(f'=55.13\) EHz, \(\theta=180^\circ\) | 120.8 EHz | 120.796 EHz | PASS |
| 11 | Mean and scatter, Eq. (237), p. 85 | Three row values above | \(123.7\pm3.9\) EHz | Mean \(123.729\) EHz; sample SD \(3.969\) EHz (population \(3.240\)) | PASS for sample SD; not a full error bar |
| 12 | Table 1 uncertainty propagation | \(\theta\pm5^\circ\), \(f'\pm0.5/0.4\) | \(\pm3.9\) EHz reported | Row 1: \(1.55\) (f') + \(10.66\) (θ) → \(10.77\) EHz; row 2: \(1.41+6.46\) → \(6.61\) EHz | **FAIL** — angle error dominates and is not included |
| 13 | MeV→EHz conversion | Cs-137 0.662 MeV; Tl-208 ~2.614 MeV | 160.07; 632.06 EHz | 160.071; 632.062 EHz using \(E/h\) | PASS; conversion explicitly uses \(h\) |
| 14 | Table 2 \(f_0\), p. 85 | CODATA \(m_e,c,\hbar\) (via \(h=2\pi\hbar\)) | 123.559 EHz | 123.5589965 EHz | PASS; uses \(m_e\) and \(h\) (circular with F-03) |
| 15 | Appendix C \(\alpha=r_e/\bar\lambda_C\), Eq. (245), p. 94 | CODATA constants | 0.0072973525643(11) | 0.0072973525693 | PASS |
| 16 | Appendix C 98.75%, Eq. (255), p. 97 | \(\alpha\), \(\beta=\kappa=1\), \(\gamma=2\), \(\delta=1.615\) | 98.75% | 98.756% | PASS arithmetic; not a prediction (γ=2 rejected by paper) |
| 17 | Appendix C Lambert-W inversion, Eq. (256), p. 97 | \(\beta=\kappa=1\), \(\gamma=2\), \(\delta=1.615\) | symbolic | \(1/\alpha=134.946\) (\(\alpha=0.0074104\)); \(1.55\%\) above CODATA | Algebra PASS; not CODATA |
| 18 | Appendix C sensitivity | \(\delta=1.5\)–2.0 | “proves minute” | Solved \(\alpha\): \(-1.05\%\) to \(+11.48\%\) vs CODATA | Claim overstated |
| 19 | \(8/e^7\) (X claim C-09/C-10; not in paper) | \(8/e^7\) | “accurate to 0.03%” (X only) | \(0.00729506\), \(0.0315\%\) below CODATA \(\alpha\) | Numerical coincidence reproduced; **not in paper** |
| 20 | \(1.2\%\) claim (X claim C-02; not in paper) | \(1=8\pi\alpha[\ln(8/\alpha)-1.615]\) | “within 1.2%” (X only) | Root \(\alpha=0.0074104\), \(1.55\%\) above CODATA; mass ratio at true \(\alpha\) is \(98.756\%\) (\(1.24\%\) low) | Not reproduced as stated; **not in paper** |
| 21 | \(\alpha_core\) range 1.5–2.0 (X claim C-03; not in paper) | Eq. (254) solved for \(\alpha\) | “\(-3\%\) to \(+7\%\)” (X only) | \(-1.05\%\) to \(+11.48\%\) | Not reproduced; **not in paper** |

**Additional symbolic checks:**  
- Eq. (184)–(189) algebra is internally consistent *assuming* the measured London relation (187) and \(\rho_t=n_s\); the density identification hides the factor \(q\) discussed in F-06.  
- Eq. (246) and (250) match the standard thin-core Kelvin-vortex and thin-loop asymptotic forms up to the core-constant convention \(\delta\); no new numerical prediction follows.  
- Eq. (240)–(243) reproduce the classical electron radius \(r_e=2.81794\times10^{-15}\) m and the standard electromagnetic self-energy \(e^2/(8\pi\epsilon_0a)\), then double it by Poincaré-stress assumption; arithmetic correct.  
- Eq. (232), (235), and (238) are algebraically correct in terms of the paper's variables; the error is localized to Eq. (234).

---

## Coverage gaps and confidence

**Coverage gaps**

- **Upstream derivations not audited:** The existence of the modified Maxwell equation (168), the values of \(\kappa\) and \(g_1\), and the derivation of the dispersion relation (225) come from §§1–10 and were taken as given; this audit tests only their use in §11 and the appendices. F-05/F-06 are conditional on Eq. (168) itself.
- **Original experimental sources unavailable:** The Campion lab report [71] and Knoll textbook [72] were not present in the supplied sources. Row provenance and the claim that [72] is an “experiment” therefore rely on the reference metadata. [UNVERIFIED] for the raw data and detector calibration.
- **Pippard/Shoenberg full texts unavailable:** The characterization of [51,52] as showing field-dependent/nonlocal penetration-depth behavior is standard-literature context and is labeled [INFERENCE]/[UNVERIFIED] where not directly quoted.
- **Appendix A:** No numbers exist to reproduce; the analysis is limited to the logical status of the Cauchy–Schwarz argument and the absence of a detector/model calculation. The Khrennikov PCSFT references were not independently verified.
- **Appendix C public claims:** The 0.03%, 1.2%, and \(8/e^7\) statements are taken from the supplied claim register (mirror/X capture), not from the paper. The register notes the mirror is a third-party republication and some posts are marked `[OUTDATED]`.

**Confidence**

- **High** for arithmetic, unit conversions, error propagation, and factor checks (F-02, F-04, F-08, F-10, table rows 2–21); all were independently recomputed.
- **High** that §11.1 supplies no derivation of the Planck distribution and that §11.3 is a placeholder; both are direct textual observations.
- **Medium** for the methodological characterization of §11.2 (F-05/F-06): the conclusion depends on how one reads the importing of \(\lambda_L\) and the density notation, but the paper's own equations show the measured London relation being used as input.
- **Medium** for citation/historical characterizations (F-13); original full texts were not read.
- **High** that the paper's principal claimed numerical prediction in Appendix C (98.75%) is a consistency fit that the paper rejects, not an independent prediction.
