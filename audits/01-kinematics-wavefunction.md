# Audit 01 — Kinematics and Wavefunction: Sections 6–9

**Artifact:** Korobochka, *Relativistic Soliton Mechanics* (Zenodo 18109461; 31 Dec 2025 draft).
**Scope assigned:** Sections 6–9, pp. 20–36, equations (6)–(67). The assignment also names equations up to (82); (68)–(82) are in §10.1–10.2, pp. 37–40, and were only spot-checked here (see F-21 and Coverage Gaps).
**Evidence:** `sources/zenodo-18109461-draft.pdf`, `sources/zenodo-18109461-layout.txt`, [`cirnosad-claims.md`](../sources/cirnosad-claims.md). The public copy [omits the PDF and extracted text](../sources/README.md#intentionally-omitted-from-this-public-copy).
**Labels:** `[OBSERVED]` directly quoted/seen; `[DERIVED]` own algebra/logic; `[INFERENCE]` judgment; `[UNVERIFIED]` not independently established.

---

## Bottom-line verdict

**REJECT the main claim that §§6–9 derive Planck’s relation, de Broglie’s relation, a soliton wavefunction, and the source-free Klein–Gordon equation without quantum postulates.**

The report contains a largely correct — but standard — relativistic stress-energy derivation of four-momentum, followed by algebraically routine plane-wave manipulations. The claimed “derivation” is circular or definitional at the decisive points:

1. \(\chi \equiv E_0/\omega_0\) is **defined**, not derived; Eq. (31) is then only the statement that both \((E,\mathbf p)\) and \((\omega,\mathbf k)\) transform as four-vectors with the same rest-frame ratio. The value \(\chi=\hbar\), its universality, and any quantization content are not derived; the author explicitly concedes this on p. 25.
2. The wavefunction \(\psi=\sqrt{\rho}\,e^{i\theta}\), with \(\rho=T^{00}/\int T^{00}\), is **postulated** as a coarse-grained model, not obtained from a soliton. No soliton solution is constructed.
3. The Klein–Gordon/Schrödinger equations are obtained by **reverse-engineering** a linear wave equation from an assumed relativistic dispersion relation and Fourier ansatz. The linear Klein–Gordon equation is neither a soliton equation nor a consequence of the nonlinear restoring dynamics invoked throughout §§6–9.
4. Several internal mathematical claims are false or inconsistent: \(\psi,\rho,\theta\) are said to be Lorentz-invariant (F-03); the rest-frame transverse wavevector in §7 is incompatible with the dispersion relation of §9 (F-06); the charge density defined from the full \(T^{00}\) conflicts with the Coulomb-flux charge condition (F-04); the nonlinear stress tensor/Poynting formulas are not valid for the nonlinear theory the paper requires (F-05).

Public claims C-12 (derivation of Planck/Schrödinger/Klein–Gordon), C-14 (“without postulation”), C-15 (“required relation for an electron”), C-17 (“perfect clock… all of QM falls out”), and C-20 (“why E=hbar omega is not a quantum relation”) are not supported by the §§6–9 argument as written.

---

## Itemized findings

### F-01 — Critical — The Planck relation is tautological; \(\chi\) is defined, not derived
**Location:** §7, p. 23 Eq. (14); pp. 24–25 Eqs. (21)–(22), (27)–(31). Public claims C-12, C-14, C-20.
**Evidence:**
> “\(\chi \equiv \frac{E_0}{\omega_0}\)” — p. 23, Eq. (14) `[OBSERVED]`
> “Division of equation (21) by (27) yields … \(E/\omega = \chi\)” — p. 24, Eq. (29) `[OBSERVED]`
> “the relation has been demonstrated, but the experimental determination of the value \(\chi=\hbar\) nor the detailed origin of its particular value [has not been demonstrated]” — p. 25 `[OBSERVED]`
**Analysis:** \(\chi\) is introduced as the ratio of two rest-frame parameters of an unspecified soliton. Given \(E=\gamma E_0\) and \(\omega=\gamma\omega_0\), the equality \(E/\omega=E_0/\omega_0=\chi\) is an identity, not a derivation of Planck’s law. Similarly \(p_\parallel/k_\parallel=\chi\) follows from the assumed boost of \(p\) and \(k\). No quantization, no universality, and no determination of \(\hbar\) is produced. `[DERIVED]` The only nontrivial input is that the soliton has a definite single rest frequency and that the local phase gradient transforms as a four-vector; neither requires quantum mechanics. **Correction:** either derive \(\chi\) and its universality from a specified soliton action, or present Eq. (31) as a classical species-dependent dispersion identity. **Next check:** prove \(\chi\) is identical for electron and other species; show how its numerical value is fixed without fitting.

### F-02 — Critical — The wavefunction and charge density are constructed by fiat from \(T^{00}\) and \(\theta\), not derived
**Location:** §8.2, pp. 29–31, Eqs. (33), (34), (37). Public claims C-12, C-15, C-17.
**Evidence:**
> “\(\rho(\mathbf x,t)=\frac{T^{00}(t,\mathbf x)}{\int T^{00}(t,\mathbf x)d^3x}\)” — p. 29 Eq. (33) `[OBSERVED]`
> “\(\psi(\mathbf x,t)=\sqrt{\rho(\mathbf x,t)}e^{i\theta(\mathbf x,t)}\)” — p. 30 Eq. (37) `[OBSERVED]`
> “The density proves strictly positive or zero everywhere, a coarse-grained approximation since the structure inside the soliton remains unknown.” — p. 29 `[OBSERVED]`
**Analysis:** The construction explicitly starts from an unknown soliton, normalizes its energy density, and appends a phase \(\theta=\omega_0\tau\). That is a *model ansatz*, not an output of soliton dynamics. The paper itself concedes the interior structure is unknown and no soliton solution is presented. Hence \(\psi\) cannot be said to follow from the soliton, and the later current/charge/Maxwell coupling inherits an unverified empirical density. `[INFERENCE]` **Correction:** solve or specify the nonlinear field equations, derive the density from a conserved Noether current (or Gauss-law charge distribution), and demonstrate the resulting \(\psi\) obeys the stated wave equation. **Next check:** compare Eq. (33) against the actual charge distribution generated by the soliton field.

### F-03 — High — Claimed Lorentz invariance of \(\psi,\psi^*,\rho,\theta\) is false
**Location:** §8.2, p. 31; §8.1, pp. 27–29. Public claim C-17.
**Evidence:**
> “Both \(\psi\) and \(\psi^*\) constitute Lorentz-invariants, representing a soliton state in \(\phi\). The component \(\theta\) is also Lorentz-invariant, and \(\rho\) represents the stationary configuration of the soliton in the rest frame—also Lorentz-invariant.” — p. 31 `[OBSERVED]`
**Analysis:** \(T^{00}\) is the time-time component of a tensor, not a Lorentz scalar. Under a boost it mixes with momentum flux and stress; the normalized energy density is not invariant, and the spatial profile Lorentz-contracts. The paper elsewhere says the density “gets smeared over spacetime” and each part experiences space-varying boosts (§8.1, pp. 27–29), contradicting this claim. Likewise \(\theta=\omega_0 t-\mathbf k\cdot\mathbf x\) is a scalar *field* whose value at an event is frame-independent, but the soliton’s phase configuration is not invariant; a boost changes its functional dependence and its frequency. A complex field \(\psi\) and its conjugate are not “invariants” in the sense claimed. `[DERIVED]` **Correction:** state the covariant transformation law of \(\psi\) and \(T^{\mu\nu}\); call \(\psi\) a scalar field, not a Lorentz invariant; define \(\rho\) in the rest frame and give its boosted density transformation. **Next check:** explicitly boost Eq. (37) and verify the density tail and normalization.

### F-04 — High — Charge density proportional to the full \(T^{00}\) is inconsistent with the assumed Coulomb far field
**Location:** §6.1 p. 20 Eqs. (6)–(7); §8.2 p. 29 Eq. (33); §8.3 p. 32 Eq. (49). Public claim C-15.
**Evidence:**
> “\(\int_{S(\bar\lambda_c)} \mathbf D\cdot d\mathbf S=q=-|e|\)” — p. 20 Eq. (6) `[OBSERVED]`
> “The resulting expression must be without radiative \(1/r\) terms…” — p. 20 `[OBSERVED]`
> “\(\rho_q(\mathbf x,t)=q\rho(\mathbf x,t)\)” with \(\rho\propto T^{00}\) — p. 29 Eq. (33) `[OBSERVED]`
**Analysis:** If the field is exactly Coulomb outside the reduced Compton wavelength, the far-field electromagnetic energy density is proportional to \(r^{-4}\), so a density defined as \(\rho\propto T^{00}\) necessarily has support at \(r>\bar\lambda_c\). `[DERIVED]` For a Coulomb tail starting at \(\bar\lambda_c\), the energy outside is \(e^2/(8\pi\epsilon_0\bar\lambda_c)\approx 1.864\ \mathrm{keV}\), i.e. \(0.365\%\) of the electron rest energy \(511\ \mathrm{keV}\). Thus the normalized charge density assigns a nonzero fraction of the charge to the far field. That would make the enclosed charge a function of radius and would not produce the exact Coulomb flux \(q\) required by Eq. (6). The paper cannot simultaneously treat \(T^{00}\) as the total field energy and the charge density as its normalized version while keeping the exterior field exactly Coulomb. `[DERIVED]` **Correction:** separate the soliton core energy density from the long-range Coulomb field, or define \(\rho_q\) independently and verify Gauss’s law; do not identify charge density with total energy density over all space. **Next check:** integrate Eq. (33) outside \(\bar\lambda_c\) and compare with Eq. (6).

### F-05 — High — Nonlinear-electrodynamics stress tensor and Poynting theorem are replaced by the linear Maxwell formulas
**Location:** §6.3 p. 21 Eqs. (10)–(13), (17). The paper repeatedly requires nonlinear and nonlocal electromagnetism (§5.3, §6.1, §7).
**Evidence:**
> “For any Lorentz-invariant Lagrangian, the energy flow is derived from the Umov-Poynting vector \(\mathbf S\) and the energy density \(u\): \(u=\frac12(\mathbf E\cdot\mathbf D+\mathbf B\cdot\mathbf H)\), \(\mathbf S=\mathbf E\times\mathbf H\).” — p. 21 Eq. (10) `[OBSERVED]`
**Analysis:** In a genuinely nonlinear electromagnetic theory (e.g. Euler–Heisenberg, Born–Infeld, or the unknown nonlocal theory posited here), the canonical/Belinfante stress-energy tensor is not generally the linear Maxwell expression. For nonlinear constitutions, \(u=\int \mathbf E\cdot d\mathbf D+\cdots\) is not \(\frac12(\mathbf E\cdot\mathbf D+\mathbf B\cdot\mathbf H)\), and \(\mathbf S=\mathbf E\times\mathbf H\) alone omits the nonlinear field contributions. Moreover, the Poynting theorem for the field alone is \(\partial_t u+\nabla\cdot\mathbf S=-\mathbf J\cdot\mathbf E\); Eq. (13) drops the source term even though Eq. (49) later makes \(\rho_q\) a Maxwell source. `[DERIVED]` **Correction:** derive \(T^{\mu\nu}\) from the specified nonlinear Lagrangian, include all constitutive corrections, and distinguish field-only from total (field+matter) conservation. **Next check:** write the stress tensor for the nonlinear action and verify whether the integrals in Eqs. (11)–(17) remain unchanged.

### F-06 — High — Rest-frame transverse wavevector contradicts the dispersion relation
**Location:** §7 p. 24 Eq. (23); §9 p. 33 Eqs. (51)–(52). Public claims C-14, C-17.
**Evidence:**
> “there must exist a point in the rest frame of the soliton with a 4-vector \(k^\mu=(\omega_0/c,0,k_y,k_z)\)” — p. 24 Eq. (23) `[OBSERVED]`
> “\(\omega^2=c^2k^2+\omega_0^2\)” — p. 33 Eq. (51) `[OBSERVED]`
**Analysis:** If a four-wavevector describes a mode satisfying the soliton dispersion Eq. (51), then in the rest frame \(\omega=\omega_0\) forces \(|\mathbf k|=0\). Eq. (23), however, permits nonzero \(k_y,k_z\). `[DERIVED]` For the phase in Eq. (23),
\[
\omega^2-c^2(k_x^2+k_y^2+k_z^2)=\omega_0^2-c^2(k_y^2+k_z^2)\neq \omega_0^2
\]
whenever \(k_y\) or \(k_z\neq0\). The “local phase gradient” and the “aggregate four-wavenumber” used later cannot both be mass-shell four-vectors. The paper needs to distinguish them explicitly; as written, the assumptions are incompatible. **Correction:** state that local phase gradients of a nonlinear soliton need not satisfy the free dispersion; derive the coarse-grained \(K^\mu\) separately and show it has zero transverse components in the rest frame. **Next check:** recompute the boost of Eq. (23) with \(k_y=k_z=0\) and compare with Eq. (26).

### F-07 — High — The coarse-graining step \(P^\mu=\chi K^\mu\) is asserted, not derived
**Location:** §7 p. 25, text after Eq. (31).
**Evidence:**
> “Strictly speaking, the \(p\) and \(k\) entering (31) are defined at different levels: \(p\) was obtained through an energy-weighted integral of \(T^{0j}\) over the soliton, whereas \(k^\mu\) in the derivation above was a local 4-vector in a particular patch. Comparison requires definition of an effective wave 4-vector \(K^\mu\)… the averaging preserves proportionality, yielding \(P^\mu=\chi K^\mu\).” — p. 25 `[OBSERVED]`
**Analysis:** The author identifies the gap and then closes it by assertion. `[DERIVED]` The energy-weighted integral of \(T^{0j}\) is not shown to equal \(\chi\) times an energy-weighted average of \(\partial^j\theta\). In general \(T^{0j}\) contains stress-energy contributions not reducible to \(u\,\partial^j\theta\); for a nonlinear soliton with internal circulation, the local momentum flux need not be parallel to the phase gradient. The statement that “the boost adds the same longitudinal component to every local \(k^\mu\)” only holds if every local patch has the same rest frequency; even then it establishes the ratio only for the chosen boost component, not the full vector relation. **Correction:** prove \(\int T^{0j}\,\mathrm d^3x = \chi\int u\,k^j\,\mathrm d^3x/E\) from a specified stress tensor and soliton solution; otherwise present Eq. (31) as a kinematic ansatz. **Next check:** evaluate both sides for an explicit localized wave packet.

### F-08 — Medium — Sign/convention inconsistency: phase, Schrödinger equation, and action
**Location:** §8.2 p. 30 Eqs. (34), (36), (37); §9.2 pp. 34–35 Eqs. (56)–(57), (61)–(62); §10.1 p. 37 Eq. (70). Public claims C-14, C-20.
**Evidence:**
> “\(\theta=\omega_0\tau+\theta_0\)” and “\(\psi=\sqrt{\rho}e^{i\theta}\)” — p. 30 Eqs. (34), (37) `[OBSERVED]`
> Fourier pair: \(\bar\eta(k,\omega)=\iint \eta\,e^{-i(kx-\omega t)}dx\,dt\), \(\eta=\iint\bar\eta\,e^{i(kx-\omega t)}dk\,d\omega\) — p. 34 Eqs. (56)–(57) `[OBSERVED]`
> “\(i\frac{\partial\psi}{\partial t}=-\frac{\chi}{2m}\nabla^2\psi\)” — p. 35 Eq. (62) `[OBSERVED]`
**Analysis:** With \(\theta=\omega t-\mathbf k\cdot\mathbf x\), the field \(\psi=\sqrt{\rho}e^{i\theta}\) behaves as \(e^{+i\omega t}\). Then \(i\partial_t\psi=-\omega\psi\), while the right-hand side of Eq. (62) equals \(+\omega\psi\) when \(\omega=\chi k^2/(2m)\). Eq. (62) is instead consistent with \(\psi\propto e^{i(kx-\omega t)}=e^{-i\theta}\). Thus the \(\psi\) defined in §8 is the complex conjugate of the one used to derive Eq. (62). `[DERIVED]` Separately, Eq. (35) takes \(S=+mc^2\int d\tau\), whereas Eq. (70) takes \(S=-\alpha\int ds=-\alpha c\int d\tau\); the sign of the action is inconsistent between §§8 and 10. **Correction:** fix a single Fourier/phase convention (e.g. \(\theta=\mathbf k\cdot\mathbf x-\omega t\) or use \(\psi^*\) in the Schrödinger derivation) and align the action sign in Eqs. (35) and (70). **Next check:** substitute Eq. (37) directly into Eq. (62) and report the sign.

### F-09 — High — Klein–Gordon/Schrödinger equations are reverse-engineered from an assumed dispersion, not uniquely derived
**Location:** §9.1–9.2 pp. 33–35, Eqs. (50)–(67). Public claims C-12, C-14.
**Evidence:**
> “The derivation above needs zero postulates and zero operator formalism, just the dispersion relation and a Fourier transformation.” — p. 35 `[OBSERVED]`
> “The PDE represents the restorative nonlinear electromagnetic force of the soliton configuration…” — pp. 35–36 `[OBSERVED]`
**Analysis:** The derivation assumes (i) \(E^2=p^2c^2+m^2c^4\), (ii) \(E=\chi\omega\), \(p=\chi k\), (iii) a plane-wave Fourier representation, and (iv) that \(k^2\to-\nabla^2\), \(\omega^2\to-\partial_t^2\). Given these, Eq. (67) is simply the Fourier transform of the mass-shell relation; no soliton dynamics enters. `[DERIVED]` Any dispersion relation can be promoted to a linear PDE by this recipe, and many other PDEs (higher-order, nonlocal, nonlinear) share the same dispersion. The paper’s later uniqueness claim relies on §10 and is not established here. **Correction:** label the result a standard wave-equation representation of the assumed dispersion; if a genuine derivation is claimed, derive the dispersion and the linear/nonlinear PDE from a specified field Lagrangian and soliton solution. **Next check:** exhibit a second wave equation with the same dispersion to demonstrate non-uniqueness.

### F-10 — Medium — The center-of-energy integral is not absolutely convergent for a Coulomb tail
**Location:** §7 p. 23 Eq. (15).
**Evidence:**
> “\(\mathbf x=\frac1E\int_{\mathbb R^3}\mathbf xT^{00}d^3x\)” — p. 23 Eq. (15) `[OBSERVED]`
**Analysis:** A Coulomb far field has \(T^{00}\sim r^{-4}\); hence \(\int |\mathbf x|T^{00}d^3x\sim\int dr/r\), which diverges logarithmically. `[DERIVED]` The vector integral vanishes by symmetric integration only for a centered, exactly spherical configuration, and the definition is not absolutely convergent for a moving/boosted soliton or when the center is shifted. **Correction:** define the center with a compact-support core density, or use a subtracted/regularized energy density; specify the integration prescription and boundary terms. **Next check:** evaluate Eq. (15) with a Coulomb tail and an arbitrary origin shift.

### F-11 — Medium — “Frequency increases with boost” conflates coordinate phase frequency with proper clock rate
**Location:** §7 p. 25, discussion after Eq. (31); Eq. (27).
**Evidence:**
> “Notably, the frequency increases with particle boost… Ordinarily, a boost slows time for the moving particle… yet embedding the ‘clock’ in the form of a phase frequency causes the boost to act in an inverse manner.” — p. 25 `[OBSERVED]`
**Analysis:** For a plane wave at rest, \(\omega=\gamma\omega_0\) is the lab-frame phase frequency; the proper frequency (the phase rate along the soliton’s worldline) remains \(\omega_0\), and the phase at fixed lab position advances slower than the proper clock. `[DERIVED]` This is ordinary time dilation applied to phase, not an inversion of time dilation. The statement is at best a confusing coordinate-language remark and at worst a conceptual error that is then used to motivate the matter-wave hypothesis. **Correction:** distinguish \(k^0\) (lab phase frequency) from the proper frequency \(\omega_0\); avoid the claim that the boost makes the clock run faster. **Next check:** compute \(\theta\) along the worldline \(x=vt\) and compare with the fixed-\(x\) frequency.

### F-12 — Medium — “No speed limit / Einstein postulate superfluous” does not follow from the wave equation
**Location:** §8.1 p. 27 Eq. (32).
**Evidence:**
> “no requirement exists to ‘limit’ any speeds or find preferred frames. This follows from being a solution to the wave equation… additional postulation such as Einstein’s is, to use his favorite word, superfluous.” — p. 27 `[OBSERVED]`
**Analysis:** A fixed-speed wave equation \(\Box_c\phi=0\) is Lorentz-invariant only if the underlying medium/dynamics admit no preferred frame. The paper explicitly invokes a nonlinear nonlocal restorative medium; such a medium can select a rest frame and break the Lorentz symmetry that Eq. (32) assumes. `[INFERENCE]` One cannot infer the absence of a preferred frame from writing a Lorentz-invariant *linear* equation when the actual soliton theory is nonlinear and nonlocal. **Correction:** demonstrate Lorentz invariance of the full nonlinear action and its soliton solutions, or retain the relativity postulate. **Next check:** show how the nonlocal restoring force transforms under boosts.

### F-13 — Medium — Current continuity and Hamilton–Jacobi are asserted before any dynamical equation for \(\psi\)
**Location:** §8.3 pp. 31–32, Eqs. (40)–(48). Public claims C-12, C-17.
**Evidence:**
> “\(\rho_q=q|\psi|^2\) represents a source term… A current \(\mathbf J\) readily emerges from \(|\psi|\) given its construction from the stress tensor, and the continuity equation applies directly.” — p. 31 `[OBSERVED]`
> “Moreover, \(|\psi|^2\) is the charge density and obeys continuity \(\partial_\mu j^\mu=0\) as it was assembled from the stress-energy tensor.” — p. 32 `[OBSERVED]`
**Analysis:** Energy conservation \(\partial_\mu T^{\mu0}=0\) does not imply \(\partial_\mu(\rho\partial^\mu\theta)=0\); that requires a field equation such as \(\Box\theta=0\) and/or the Klein–Gordon equation, neither of which has been established at this point. `[DERIVED]` The relation \(P^\mu=\partial^\mu S\) (Eq. 40) assumes a single-valued irrotational phase; the paper also insists the energy flow circulates and the phase lives on \(S^1\), so the phase can be multivalued and the Hamilton–Jacobi gradient need not be globally defined. **Correction:** derive \(J^\mu\) as the Noether current of a specified Lagrangian after Eq. (67); treat phase circulation/vortices explicitly. **Next check:** test \(\partial_\mu(\rho\partial^\mu\theta)\) for a boosted localized density.

### F-14 — Medium — \(S^3\)/Hopf/SU(2) “necessity” is unsupported and conflates bundles with products
**Location:** §8.2 pp. 29–31.
**Evidence:**
> “were the soliton to lack structure or the polarization and phase to be independent, these two could be combined by taking a product… \(S^1\times S^2\). This is not the case and the observed behavior necessitates a \(S^3\) manifold…” — p. 30 `[OBSERVED]`
**Analysis:** \(S^1\times S^2\) and \(S^3\) are different 3-manifolds; the phase \(S^1\) plus a polarization direction \(S^2\) naturally gives a \(U(1)\)-bundle over \(S^2\), with \(S^3\) as the total space only for the nontrivial Hopf bundle. The paper asserts the nontrivial bundle from “observed behavior” without a field configuration or topological invariant. `[INFERENCE]` The subsequent SU(2), quaternionic, and spinor claims are likewise undeveloped. In addition, \(\psi=\sqrt{\rho}e^{i\theta}\) is not differentiable at zeros of \(\rho\) (the author acknowledges phase undefined at \(\rho=0\)), so the representation may fail precisely at vortex cores. **Correction:** specify the actual bundle and prove its topology from the soliton; state regularity conditions for \(\psi\). **Next check:** construct an explicit field map and compute its Chern class.

### F-15 — Medium — Eq. (65)–(67) promote a 1+1D derivative to 3+1D without justification
**Location:** §9.2 p. 35, Eqs. (65)–(67).
**Evidence:**
> \(-\partial^2\psi/\partial t^2=-c^2\partial^2\psi/\partial x^2+\omega_0^2\psi\) — Eq. (65) `[OBSERVED]`
> \(\Box\psi+\frac{m^2c^2}{\chi^2}\psi=(\partial_\mu\partial^\mu+\frac{m^2c^2}{\chi^2})\psi=0\) — Eq. (67) `[OBSERVED]`
**Analysis:** Equations (65)–(66) use only the \(x\)-derivative, while Eq. (67) writes the four-dimensional d’Alembertian. For a 3+1D scalar field, Eq. (65) must use \(\nabla^2\psi\), not \(\partial_x^2\psi\). `[DERIVED]` This is a straightforward notational/derivation gap, but it matters for the claimed general source-free Klein–Gordon equation. **Correction:** replace \(\partial_x^2\) by \(\nabla^2\) and define \(\Box=(1/c^2)\partial_t^2-\nabla^2\) in Eq. (67).

### F-16 — Medium — The linear Klein–Gordon equation is not a soliton equation and cannot provide the claimed restoring force
**Location:** §9 pp. 33–36, Eqs. (51), (67).
**Evidence:**
> “The PDE represents the restorative nonlinear electromagnetic force of the soliton configuration tied to energy circulation.” — pp. 35–36 `[OBSERVED]`
**Analysis:** The equation derived is the linear source-free Klein–Gordon equation. Its solutions are dispersive plane waves; a localized finite-energy wave packet spreads rather than remains an extended stable soliton. The mass term \(\omega_0^2\) supplies a rest frequency/gap, not a nonlinear confining force. The nonlinear and nonlocal terms invoked in §§5–8 do not appear in Eq. (67). `[DERIVED]` Thus Eq. (67) cannot describe the soliton whose existence and stability are assumed; at best it is a kinematic envelope equation. **Correction:** derive the nonlinear amplitude equation (or show that the soliton is a solution of a nonlinear extension) and distinguish it from the linear KG approximation. **Next check:** test whether a localized finite-energy solution of Eq. (67) exists and is stable (it is not for the free linear KG).

### F-17 — Low — Four-momentum normalization inconsistency between §6.2 and §7
**Location:** §6.2 pp. 20–21; §7 p. 23 Eq. (19).
**Evidence:**
> “timelike momentum product \(P^\mu P_\mu=m^2c^4>0\)” — p. 20–21 `[OBSERVED]`
> “\(P^\mu=(E_0/c,\mathbf 0)\)” — p. 23 Eq. (19) `[OBSERVED]`
**Analysis:** With the normalization \(P^\mu=(E/c,\mathbf p)\) used in Eq. (19), \(P^\mu P_\mu=(E_0/c)^2=m^2c^2\), not \(m^2c^4\). `[DERIVED]` The §6.2 statement is consistent only with a different normalization \(P^\mu=(E,c\mathbf p)\). This is a bookkeeping error, but it signals that the four-vector conventions are not fixed consistently. **Correction:** choose one normalization and use it throughout (§6.2 should read \(P^\mu P_\mu=m^2c^2\) if \(P^0=E/c\)).

### F-18 — Low — “B=0 at rest” conflicts with the required internal energy circulation
**Location:** §6.3 p. 21 Eqs. (10)–(13); §7 p. 23; §8.1 p. 27.
**Evidence:**
> “The magnetic field at rest of an electron is zero, hence the energy flow \(\mathbf S\) should also go asymptotically to zero at some critical radius. The interior flow of \(\mathbf S\) must be closed…” — p. 21 `[OBSERVED]`
> “all energy flowing at light speed \(c\) internally” — p. 23 `[OBSERVED]`
**Analysis:** If \(\mathbf B=0\) everywhere at rest, then \(\mathbf S=\mathbf E\times\mathbf H=0\) everywhere, so there is no internal energy flow. If \(\mathbf B\) is nonzero only in a closed internal configuration with zero exterior, that must be stated explicitly. `[DERIVED]` The two statements are in tension as written. **Correction:** specify the interior \(\mathbf B,\mathbf H\) configuration and its boundary condition; distinguish total field at rest from external field.

### F-19 — Low — Eq. (9) and the variable-phase-velocity wave equation Eq. (63) are speculative / undefined
**Location:** §6.2 p. 21 Eq. (9); §9.2 p. 35 Eq. (63).
**Evidence:**
> “\(E=\sqrt{mc}\cdot\sqrt{mc}\)” — p. 21 Eq. (9) `[OBSERVED]`
> “\(\Box_{v_p(\mathbf x)}\psi=0\)” — p. 35 Eq. (63) `[OBSERVED]`
**Analysis:** Eq. (9) is dimensionally \(mc\) if \(\sqrt{mc}\) is read literally; the printed typesetting suggests \((\sqrt m\,c)(\sqrt m\,c)=mc^2\), but the bilinear “current density” construction is not derived. The author explicitly leaves the origin of mass out of scope, so Eq. (9) is motivational, not a result. Eq. (63) uses an undefined variable-coefficient operator; the claim that it is equivalent to the Schrödinger equation is left to the reader and is at best a heuristic eikonal statement. **Correction:** remove Eq. (9) or derive it; define \(\Box_{v_p(\mathbf x)}\) and give the equivalence proof or drop Eq. (63).

### F-20 — Medium — Generality across soliton species and universality of \(\chi\) are not established
**Location:** §7 p. 25; compare headline claims C-12, C-14, C-17.
**Evidence:**
> “the derivation applies to only one soliton species; no claims about universality of internal-frequency relations between species have been put forward.” — p. 25 `[OBSERVED]`
**Analysis:** The paper’s headline claim that quantum mechanics emerges for matter requires a universal \(\chi\). If each species has its own rest-frequency ratio, then Eq. (31) is a species-specific classical relation, and the identification with \(\hbar\) is not universal. `[INFERENCE]` The text itself limits the claim, which contradicts the abstract and public claims that the Schrödinger/Klein–Gordon equations for matter follow. **Correction:** either prove universality or restrict the physical claims to an electron-specific classical model; reconcile with the public claims.

### F-21 — Low (spot-check) — Equations (68)–(82) are outside §§6–9; standard algebra mostly checks, but conceptual notation is loose
**Location:** §10.1–10.2, pp. 37–40, Eqs. (68)–(82). This is outside the assigned sections and overlaps with the Lagrangian audit; included only for completeness of the requested equation range.
**Evidence/analysis:** Eqs. (68)–(74) are the standard free-particle action/Lagrangian expansion; Eq. (70) has the negative sign that conflicts with Eq. (35) (F-08). Eq. (79) and Eq. (82) are the standard Maxwell Lagrangian forms; the sign in Eq. (79) yields \(\partial_\mu F^{\mu\nu}=\mu_0 J^\nu\) under the paper’s convention. Eqs. (75)–(76) define an unknown nonlinear partition and are not mathematical relations until \(S_e[\psi]\) and the couplings are specified. Eq. (80) is the Wheeler–Feynman nonlocal current action; its prefactor and convergence were **not** independently verified here `[UNVERIFIED]`. Eq. (81) is a discrete rewriting of Eq. (80), also unverified. **Correction:** defer to the Section 10 audit; reconcile the sign of Eq. (70) with Eq. (35).

---

## What survives / what fails

| Area | Survives | Fails / unsupported |
|---|---|---|
| Charge and energy definitions (§6.1–6.3) | Gauss-law surface integral (6), Coulomb form (7), finite-energy integral (11) as *definitions*; algebra of continuity (12)–(13) in the linear Maxwell case | Charge distribution (33) inconsistency with Coulomb tail (F-04); nonlinear stress tensor omitted (F-05); \(B=0\) vs circulation (F-18); formal mass relation (9) not derived |
| Momentum and boost (§7, Eqs. 15–22) | Stress-energy derivation of \(\mathbf v=c^2\mathbf p/E\) (17)–(18) under conservation and boundary assumptions; standard boost (20)–(22) | First moment conditional divergence (F-10); nonlinear \(T^{\mu\nu}\) caveat (F-05); normalization slip (F-17) |
| Planck/de Broglie (§7, Eqs. 14, 23–31) | Plane-wave boost algebra: \(\omega=\gamma\omega_0\), \(k_\parallel=\gamma\omega_0v/c^2\), ratio \(E/\omega=p/k=\chi\) **if \(\chi\) is defined** | No derivation of \(\chi\) or \(\hbar\) (F-01); local \(k^\mu\) inconsistent with dispersion (F-06); coarse-graining \(P=\chi K\) unproven (F-07); universality absent (F-20) |
| Wavefunction and phase (§8.2, Eqs. 33–39) | Algebraic reconstruction \(\rho=\psi^*\psi\), \((\cos\theta,\sin\theta)\) (38)–(39); complex representation as a chosen model | \(\psi,\rho,\theta\) Lorentz-invariance false (F-03); wavefunction constructed, not derived (F-02); \(S^3\)/Hopf/SU(2) unsupported (F-14); differentiability at \(\rho=0\) |
| Current and Maxwell coupling (§8.3, Eqs. 40–49) | Algebra from \(\psi=\sqrt{\rho}e^{i\theta}\) to \(j^\mu=\rho\partial^\mu\theta\) (43)–(48), with a sign convention; Maxwell \(\partial_\mu F^{\mu\nu}=\mu_0J^\nu\) correct in SI convention | Continuity asserted before a field equation (F-13); HJ assumes irrotational phase; charge density model F-04 |
| Dispersion and wave equations (§9, Eqs. 50–67) | Relativistic dispersion algebra (50)–(52); nonrel expansion (53)–(55); Fourier-to-PDE correspondence (64)–(67) dimensionally consistent | Reverse-engineered/ non-unique (F-09); 1D→3D mismatch (F-15); linear KG has no soliton/confinement (F-16); sign convention (F-08) |
| Topology / ontic claims (§8) | Phase can be represented on \(S^1\); complex amplitude is a convenient model | “Necessitates \(S^3\)” and SU(2)/spinor claims not proven (F-14); “clock speeds up” misstatement (F-11) |
| Section 10 spot-check (Eqs. 68–82) | Standard free-particle Lagrangian algebra (68)–(74); standard Maxwell action forms (79), (82) | Eq. (70) sign conflict with Eq. (35); Eqs. (75)–(76) undefined; Eq. (80) prefactor unverified |

---

## Coverage gaps, unverified steps, and confidence

**Not verified / inaccessible:**
- No explicit soliton field equation or solution is supplied in the paper. Therefore the existence, stability, charge, finite energy, and rest frequency of the claimed soliton are `[UNVERIFIED]`. Every statement in §§6–9 that depends on an unspecified nonlinear/nonlocal dynamics inherits this gap.
- The identification \(\chi=\hbar\) and the claim that every species has the same \(\chi\) are `[UNVERIFIED]`; the paper itself disclaims a derivation of the value and universality (p. 25).
- The exact prefactor and convergence of the nonlocal Wheeler–Feynman action Eq. (80) and its discretization Eq. (81) were not checked; they are outside §§6–9 and belong to the §10 audit.
- The physical interpretation of \(\omega_0\) in the Compton-scattering/experimental section (§11) was not audited here; only its use as a rest-frame frequency in §§6–9 was assessed.
- The Hopf/SU(2) topology claim was assessed only for mathematical plausibility; no explicit soliton field map was available to compute a bundle invariant.
- Equations (68)–(82) were only spot-checked; a full §10 Lagrangian/uniqueness audit is required and is assigned elsewhere.

**Confidence:**
- **High** confidence in the algebraic/dimensional checks reported for Eqs. (6)–(67), the sign-convention problem (F-08), the rest-frame \(k_\perp\) incompatibility (F-06), the normalization slip (F-17), and the conditional divergence of Eq. (15) (F-10).
- **High** confidence that \(\chi\) is defined rather than derived and that Eq. (31) is a kinematic identity in the single-frequency plane-wave limit (F-01).
- **Medium** confidence in the nonlinear stress-tensor critique (F-05) and the charge-density/Coulomb-tail inconsistency (F-04), because the paper never specifies the nonlinear constitutive relations; the exact degree of inconsistency depends on how \(T^{00}\) is intended to be split between core and far field.
- **Medium** confidence in the topology and “no preferred frame” critiques (F-12, F-14), which are conceptual rather than algebraic.
- **Low** certainty on claims that would require an actual soliton solution or a full §10 derivation; these are explicitly marked `[INFERENCE]`/`[UNVERIFIED]`.

**Suggested disposition:** Treat §§6–9 as a heuristic classical wave-kinematics discussion and as a source of definitions and conjectures, not as a derivation of quantum mechanics or of Planck’s constant. Do not cite Eqs. (31), (37), (67) as established results without supplying the missing nonlinear soliton solution, the coarse-graining proof, and the universality argument.
