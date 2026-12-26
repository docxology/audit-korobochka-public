# Second-Wave Citation Integrity Gap Audit — *Relativistic Soliton Mechanics* (Korobochka, Zenodo 18109461)

**Audit date:** 2026-12-24  
**Artifact:** *Relativistic Soliton Mechanics*, Zenodo 18109461, DOI `10.5281/zenodo.18109461`, 104 pp. (PDF printed pp. = PDF pp.).  
**Local evidence base:** `sources/zenodo-18109461-layout.txt`; `sources/zenodo-18109461-draft.pdf`; first-wave `audits/04-citation-integrity.md`; retrieved primary/secondary records cited inline.  
**Evidence labels:** `[OBSERVED]` directly retrieved quotation/metadata; `[DERIVED]` independent calculation or comparison; `[INFERENCE]` analytic judgment; `[UNVERIFIED]` inaccessible.  
**Scope:** Second-wave completion of the citation audit: (i) recovery/verification of the four first-wave unverified items `[7]`, `[38]`, `[71]`, `[76]`; (ii) claim-support verdicts for every in-text citation use not covered by the 42 claim comparisons in audit 04; (iii) remaining bibliography metadata defects, reference-use completeness, quotations/footnotes, and missing primary sources; (iv) complete 82-reference coverage map.

---

## 1. Bottom line

1. **All 82 references are cited in the body.** No orphan entries. `[29]` appears only through a malformed citation rendering `[28, α29]` on p. 15 (already noted in audit 04); `[28]` and `[29]` are otherwise accounted for. `[29]`'s viXra submission date is confirmed as **13 September 2025** (so “September 2025” is correct; audit 04's tentative “PDF date Aug 23 2025” note is superseded). `[OBSERVED]`
2. **Three of the four previously `[UNVERIFIED]` items are now resolved**:
   - `[7]` Bohm exists; the book is **1951**, not 1955. The “Ehrenfest in reverse” characterisation is corroborated in substance by an independent scholarly source (Wheeler 1998 on Bohm §9.26), though “rendering the derivation circular” is the paper's own evaluative gloss.
   - `[38]` Peacock's thesis is now full-text verified. It argues that **proofs of the No-Signalling Theorem are circular**, not that the standard collapse discussion “inevitably leads to circular definitions or contradictions.” The footnote use is misapplied/overstated.
   - `[71]` Campion's lab report rows are verified: the paper's Cs-137 90° and 120° frequencies and uncertainties reproduce Campion's Table III energies/uncertainties within rounding. Caveat: it is an undergraduate lab report and the 120° datum is ≈3.7σ from the relativistic Compton prediction.
   - `[76]` Marshall & Santos 1988 remains **content-`[UNVERIFIED]`**: only metadata and programmatic secondary descriptions are accessible (Springer 503/closed access). No direct check of the “temporal gap = source relaxation” sentence is possible.
3. **Fourteen references that received no claim-level verdict in audit 04 are now assessed** (see §3): `[1]`, `[2]`, `[8]`, `[18]`, `[19]`, `[23]`, `[24]`, `[25]`, `[27]`, `[28]`, `[29]`, `[30]`, `[31]`, `[40]`. This closes claim-level coverage to **82/82 references** (audit 04's 42 comparisons cover 68 references when citation ranges are expanded; 68+14=82).
4. **New findings are itemised as `CIT2-01`–`CIT2-11`** (`CIT2-01` is withdrawn after rendered-page verification; `CIT2-11` is a carried typesetting note, not a new defect); none is Critical or High. **`CIT2-01` was an agent misreading:** the rendered p. 15 formula is $2\sqrt{1+\alpha/\pi}$ (not $2\sqrt{1+\pi}$), ≈2.00232 in the conventional $g$-factor convention; only the label “gyromagnetic ratio” is loose. The most visible new defect is **`CIT2-06`**: the Appendix C epigraph attributed to **Paul Dirac** is actually a **Richard Feynman** sentence (*QED*, 1985, p. 129).
5. **First-wave core findings are not overturned.** The Critical/High findings of audit 04 (Pippard vs London, Soffer–Weinstein, Planck/Einstein, Khrennikov record, Huntemann factor-100, etc.) stand as stated; see §8 for the explicit “already covered” cross-reference.

---

## 2. Resolution of the four first-wave unverified items

| Ref | First-wave status | Second-wave retrieval | Result |
|---|---|---|---|
| `[7]` Bohm, *Quantum Theory* | Existence/content UNVERIFIED | Open Library work `OL1244244W` (first publish 1951, Prentice-Hall); Wheeler 1998, *Ehrenfest's Theorem* PDF, p. 2 | **Exists; year corrected 1955 → 1951.** “Ehrenfest backwards” confirmed in substance; “circular” is the paper's gloss. See §2.1. |
| `[38]` Peacock thesis | Existence OK; body UNVERIFIED | Full 2019 archival PDF at `scholar.ulethbridge.ca/.../thesis_2019.pdf`; OPUS record | **Full text verified.** Supports circularity of no-signalling proofs, not the footnote's claim about collapse/causality. See §2.2. |
| `[71]` Campion lab report | URL exists; data UNVERIFIED | Page-indexed extraction of `maths.tcd.ie/~rcampion/Labs/Exp_SF_Compton_RC.pdf` (direct fetch timed out) | **Rows verified** against Campion Table III; see §2.3. |
| `[76]` Marshall & Santos | Metadata OK; content UNVERIFIED | Springer article page 503; Semantic Scholar/OpenAlex show closed access, no repository copy | **Still content-`[UNVERIFIED]`**; metadata correct; see §2.4. |

### 2.1 `[7]` Bohm, *Quantum Theory* (1955 in reference) — corrected to 1951

- **Reference as printed (p. 100):** “D. Bohm. *Quantum Theory*. Prentice-Hall physics series. Prentice-Hall, 1955.”
- **Retrieved metadata:** Open Library (`openlibrary.org/search.json?q=Quantum+Theory+Bohm`) gives *Quantum theory*, David Bohm, first publish year **1951**, Prentice-Hall; Dover reprint 1989. `[OBSERVED]` The standard bibliographic citation is therefore **D. Bohm, *Quantum Theory*, Prentice-Hall, New York, 1951** (not 1955). The 1955 date appears to be a later printing or a citation slip.
- **In-text claim (p. 7):** “Bohm, in his *Quantum Theory* [7], employed Ehrenfest's theorem in reverse — rendering the derivation circular.”
- **Independent corroboration of the “reverse” move:** Nicholas Wheeler, *Remarks concerning the status & some ramifications of EHRENFEST'S THEOREM* (Reed College, March 1998), p. 2: “there Bohm [in §9.26 of *Quantum Theory* (1951)] uses Ehrenfest's theorem ‘backwards’ to infer the necessary structure of the Schrödinger equation.” `[OBSERVED]` Wheeler also calls it a “curious argument,” not a derivation. `[OBSERVED]`
- **Verdict:** **Partial / bibliographic defect (Low).** The “in reverse” characterisation is supported. The judgment that this renders “the derivation circular” is the paper's own and is not Bohm's language; the cited argument is a heuristic reverse-consistency construction that still assumes Hamiltonian form and $[x,p]=i\hbar$. Direct inspection of Bohm's §9.26 was not completed (archive DjVu lacked a text layer in this environment), so content verification rests on Wheeler's page-level description. `[OBSERVED for Wheeler; INFERENCE for “circular”]`

### 2.2 `[38]` Peacock (1991) — full text verified; misapplied

- **Reference as printed (p. 102):** “Kent A. Peacock. *Peaceful Coexistence or Armed Truce? Quantum Nonlocality and the Space-Time View of the World*. PhD dissertation, University of Toronto, 1991.”
- **Retrieved record:** Kent A. Peacock, *Peaceful Coexistence or Armed Truce? Quantum Nonlocality and the Spacetime View of the World*, PhD dissertation, University of Toronto, 1991 (2019 cleaned archival version, “Note Added in 2019,” at `scholar.ulethbridge.ca/sites/default/files/kentpeacock/files/thesis_2019.pdf`; OPUS record `opus.uleth.ca/items/0c09fa08-dc9b-4856-a0ce-be53c4ba5092`). `[OBSERVED]` Subtitle in the actual thesis is **“Spacetime”**, not “Space-Time” (minor).
- **In-text use (p. 29, fn. 16):** “The measurement collapse problem, in essence, which despite the moaning and groaning of the pedagogues, violates their precious causality, unless one redefines it as the completely arbitrary ‘transmission of information’. The standard line of argumentation inevitably leads to circular definitions or contradictions [38].”
- **Actual thesis content:**
  - Abstract (p. iii): “I examine the various proofs that have been given of this theorem, and show that they are **essentially circular** in the sense that they either incorporate such strong assumptions about the localizability or commutativity of observables as to render them incapable of dealing with the very cases they should be best equipped to treat, or else simply presume some condition equivalent to relativistic causality.” `[OBSERVED]`
  - §2.6: the circularity defined is for **No-Signalling Theorem proofs** (argument form $A,B\vdash A$), not for the measurement-collapse discussion. `[OBSERVED]`
  - §7.8 “Are There Causal Paradoxes?” (p. 95): “The resolution of a ‘paradox’ like this is so trivial that it is *almost* not worth mentioning.” `[OBSERVED]`
- **Verdict:** **Partial / misapplied (Low–Medium).** `[38]` supports the general claim that certain standard “peaceful coexistence” arguments are circular, but it does **not** support the footnote's specific claim that the standard collapse/causality discussion “inevitably leads to circular definitions or contradictions”; Peacock devotes Ch. 7 to a covariant description of state reduction and explicitly defuses causal paradoxes. **Correction:** either move `[38]` to a sentence about the no-signalling/peaceful-coexistence circularity, or supply a source that makes the collapse/contradiction claim.

### 2.3 `[71]` Campion lab report — data verified; caveats

- **Reference as printed (p. 104):** “Ruairí Campion. Experimental lab report – compton scattering. Sf theoretical physics laboratory report, Trinity College Dublin, School of Physics, December 2020.” Actual title page: “Ruaidhrí Campion … SF Theoretical Physics … December 2020” (minor capitalization).
- **Retrieval:** direct HTTPS/HTTP to `www.maths.tcd.ie` timed out; the contents/table values were recovered from a search-indexed extraction of the same PDF URL. `[OBSERVED via indexed PDF extraction]`
- **Campion Table III (calibrated row values):**
  - θ = π/2 (90°): channel $198.33481\pm1.11816$ → $E=286.53210\pm2.03767$ keV.
  - θ = 2π/3 (120°): channel $158.75529\pm0.62938$ → $E=230.49383\pm1.50620$ keV.
  - θ = π/3 (60°): $E=410.85491\pm3.06770$ keV (not used by the paper).
  - Calibration $E=(1.41584\pm0.00348)\times\text{channel}+(5.72174\pm1.08138)$; incident fit $E_0=658.66801\pm6.22727$ keV.
- **Paper Table 1 (p. 85):**
  - Cs-137, $f'=69.28\pm0.5$ EHz, θ=90±5 [71] → $E=hf'=286.6\pm2.1$ keV.
  - Cs-137, $f'=55.73\pm0.4$ EHz, θ=120±5 [71] → $E=230.5\pm1.7$ keV.
  - Using $h=4.135667696\times10^{-15}$ eV·s, these reproduce Campion's energies and uncertainties (within rounding). `[DERIVED]`
- **Data-quality note (not a citation defect):** the 120° measurement is ≈3.7σ above the relativistic Compton expectation (224.9 keV); the 90° measurement is ≈0.9σ below (288.4 keV). `[DERIVED]` The paper itself says “the conventional Compton experiment is difficult to calibrate, so the variances are quite high,” so the citation is honestly bounded. The source is a non-peer-reviewed undergraduate report, not primary research data. `[OBSERVED]`
- **Verdict:** **Accurate citation / weak-evidence source (Low).** Audit 04's “data UNVERIFIED” is now resolved.

### 2.4 `[76]` Marshall & Santos (1988) — still content-unverified

- **Reference as printed (p. 104):** “Trevor W. Marshall and Emilio Santos. Stochastic optics: A reaffirmation of the wave nature of light. *Foundations of Physics*, 18:185–223, 1988.”
- **Retrieved metadata:** DOI `10.1007/BF01882931`; Found. Phys. **18**(2):185–223 (Feb. 1988). Crossref/OpenAlex/Semantic Scholar confirm authors, title, volume, pages, year; no open-access copy. Springer page returned HTTP 503. `[OBSERVED]`
- **In-text claim (p. 91):** “The temporal gap reflects relaxation of the source, not granularity of the field [76].”
- **Secondary evidence:** Marshall & Santos's later programmatic/expository work (e.g., “The myth of the photon,” arXiv:quant-ph/9711046, 1997) documents the stochastic-optics programme's claim that quantum-optical data admit classical stochastic-field descriptions; the indexed literature describes the 1988 paper as offering a source-relaxation plus finite-bandwidth/detector account of antibunching. `[OBSERVED for 1997 paper; INFERENCE for 1988]` Direct wording of the 1988 “temporal gap” passage could not be checked. `[UNVERIFIED]`
- **Verdict:** **Content UNVERIFIED (Low–Medium).** No bibliographic defect. Recommendation remains: obtain the 1988 text before relying on this sentence; the broader stochastic-optics position is a minority programme, not mainstream.

---

## 3. Claim-support audit of previously uncovered in-text uses

Audit 04's 42 claim comparisons cover 68 references when bracketed ranges are expanded. The remaining 14 references (all cited on pp. 4–37) are assessed in the 12 rows below (several rows group two citations; four references—`[20]`, `[21]`, `[22]`, `[26]`—also appeared in audit 04). “Verdict” follows the same categories as audit 04 (Accurate / Partial / Distorted / Fabricated record / Unverified / Not found).

| ID | Ref(s), page | In-text use (short quote) | Source evidence / metadata | Verdict | Severity |
|---|---|---|---|---|---|
| C2-01 | `[1]`, `[2]` p. 4 | “Standard presentations of quantum mechanics arrive laden with abstract postulates: the Schrödinger equation declared axiomatic, self-adjoint operators labeled ‘observables,’ states identified with rays in complex Hilbert space, the Born rule … collapse rules … [1, 2]” | Sakurai & Napolitano, *Modern QM* 2e, Ch. 1 postulates; Ballentine, *QM: A Modern Development*, density-matrix/axiomatic treatment | **Accurate** (representative textbooks; no blame) | — |
| C2-02 | `[8]` p. 9 | “Those familiar with the Stern-Gerlach experiment [8] know the electron exhibits an intrinsic magnetic moment aligning discretely along the axis of any applied homogeneous field…” | Gerlach & Stern, *Z. Phys.* 9:349–352 (1922) measured a beam of **neutral silver atoms**, showing space quantisation of atomic magnetic moments; electron spin was assigned later (Uhlenbeck–Goudsmit 1925). The following sentence's $g_e-2$ is uncited | **Partial / anachronistic** | Low |
| C2-03 | `[18]`, `[19]` p. 13 | “Any ontological theory … three necessary conditions: … 3. interpretation-free status [18, 19]” | Maudlin 2019 defends a realist ontology; Allori 2013 defends primitive ontology. Neither states this specific three-condition criterion as such | **Partial** (generic support) | Low |
| C2-04 | `[20]`, `[21]` p. 13 | “Consider a theory with two equally valid interpretations [20, 21]” | Lewis 2016 surveys the interpretation landscape (supports); `[21]` is the non-existent SEP entry identified in audit 04 | **Partial** (`[20]` supports; `[21]` broken per 04) | Low (04 Medium for `[21]`) |
| C2-05 | `[18]`, `[22]` p. 13 | “the theory fails to distinguish between the possibilities it admits [18, 22]” | Maudlin 2019; Lazarovici & Reichert, *Found. Phys.* 52, art. 120 (2022) (“The Point of Primitive Ontology”) discuss primitive ontology and underdetermination | **Partial** (relevant but not a direct statement) | Low |
| C2-06 | `[23]`, `[24]` p. 14 | “all that could be known amounts to structure between things [23, 24]” | Ladyman, “What is structural realism?” *Stud. Hist. Phil. Sci.* 29(3):409–424 (1998); SEP “Structural realism” | **Accurate** (OSR) | — |
| C2-07 | `[25]`, `[26]` p. 14 | “such complaints belong to the realm of epistemology rather than ontology [25, 26]” | Maudlin, *The Metaphysics Within Physics* (2007); Allori, “Primitive ontology in a nutshell,” *IJQF* 1(3):107–122 (2015) | **Partial / plausible** | Low |
| C2-08 | `[27]` p. 15 | “Deep exploration of the topic exists in the literature [27]” | Williamson & van der Mark, *Ann. Fond. L. de Broglie* 22(2):133–160 (1997): toroidal photon/electron model | **Accurate as illustrative example** | Low |
| C2-09 | `[28]`, `[29]` p. 15 | Consa “produced a model of the toroidal electron yielding a gyromagnetic ratio of $2\sqrt{1+\alpha/\pi}$, competing with those predicted by QED” | Rendered PDF: p. 15 prints $2\sqrt{1+\alpha/\pi}$. Consa 2025 §5.5 eq. (188) gives $g=\sqrt{1+\alpha/\pi}=1.0011607$ (half-$g$ convention); conventional $g=2\sqrt{1+\alpha/\pi}\approx2.00232$. | **Accurate in conventional $g$ convention**; only loose “gyromagnetic ratio” label | — |
| C2-10 | `[30]` p. 16 fn. 9 | “Skyrmions emerge from large-N QCD as effective descriptions of hadrons [30]” | Witten, “Skyrmions and QCD,” in *Current Algebra and Anomalies*, pp. 529–537 (1985) | **Accurate** | — |
| C2-11 | `[31]` p. 17 | “the Hopfion-like class of solitons, which include recent non-null solutions [31]” | Arrayás, Bouwmeester & Trueba, “Knots in electromagnetism,” *Phys. Rep.* 667:1–61 (2017), review of Hopfion/knot solutions | **Accurate** (generic review support) | — |
| C2-12 | `[40]` p. 37 | “In the mid-1700s, Pierre Louis Maupertuis [40] brilliantly realized the laws of Newton could be expressed as a problem of minimisation” | Maupertuis, “Les loix du mouvement et du repos déduites d’un principe métaphysique” (1746) | **Accurate** | — |
**Second-wave claim-verdict tally (12 rows, 18 references, 14 new):** 7 Accurate; 5 Partial/weak; 0 Distorted (C2-09 corrected); 0 fabricated/unverified.  
**Combined 82-reference claim-level coverage:** 68 references had claim verdicts in 04; 14 added here → **82/82**.

---

## 4. Reference-list completeness and remaining bibliographic metadata

### 4.1 Citation completeness

- **All 82 reference entries are cited somewhere in the body** (`[1]`–`[82]`, pp. 4–97). 80 are cited through ordinary bracket groups; `[28]` and `[29]` are cited only in the group `[28, α29]` on p. 15. No reference is uncited. No in-text citation number lies outside 1–82. `[OBSERVED]` (Script extraction over the 105-page layout text; pp. 100–104 excluded as reference list.)
- **Citation rendering defect (carried):** p. 15 prints `[28, α29]` instead of `[28, 29]`, a typesetting artifact (audit 04 already noted it). Low.

### 4.2 Metadata defects (carried from audit 04, confirmed here)

| Ref | Defect | Correct data |
|---|---|---|
| `[9]` | Page range 201–202 | *L’Athenaeum* no. 4086, 17 Feb 1906, pp. **201–204** |
| `[10]` | Cited pp. 486–522 of *Foundations of Science* covers only Book III (“The New Mechanics”), not the whole *Science and Method* | Fine for the quoted passage (p. 506); label range accurately or cite *Science and Method* pp. 359–549 |
| `[17]` | Missing volume/pages | *Adv. Chem. Phys.* **119**:197–253 (2001) |
| `[22]` | “52(6):1–18” | *Found. Phys.* 52(6), **article 120** (2022) |
| `[26]` | “1(2):107–122” | *Int. J. Quantum Found.* **1(3)**:107–122 (2015) |
| `[29]` | Date/questioned in 04 | viXra:2509.0080 **v1 submitted 2025-09-13** → “September 2025” is **correct** (this resolves 04's note) |
| `[35]` | Duplicate “N. Catillon”; missing author | Author list includes **M. Spighel**; the duplicate “N. Catillon” should be removed |
| `[36]` | No arXiv identifier | arXiv:**1409.0888** |
| `[42]` | Incomplete venue | Published as *Fortschr. Phys.* **73**(4):2400268 (2025), DOI `10.1002/prop.202400268` |
| `[49]` | Wrong title | Actual title: ***Properties of superconducting colloids and emulsions***, Proc. R. Soc. A 175:49–70 (1940) |
| `[21]` | No matching SEP entry | Actual SEP entry: *Philosophical Issues in Quantum Theory* by **Wayne Myrvold** (2016; rev. 2022) |
| `[77]` | No matching record | Closest real paper: *Found. Phys. Lett.* **19**(4):299–319 (2006), DOI `10.1007/s10702-006-0796-9`; Khrennikov *Found. Phys.* 40(8):1051–1064 (2010) is a different paper |
| `[78]` | Book is edited, not authored | Khrennikov (ed.), *Beyond Quantum*, Pan Stanford, 2014 |
| `[47]` | Reference gives English title; original is German | *Ueber das Gesetz der Energieverteilung im Normalspectrum*, Ann. Phys. 309(3):553–563 (1901). In-text title differs slightly (“On the Theory of the Law of Energy Distribution…”) |

### 4.3 New metadata defects found in this pass

| Ref | Defect | Correct data |
|---|---|---|
| `[7]` | Year **1955** | First published **1951**, Prentice-Hall, New York (Dover reprint 1989). Confirm chapter §9.26 for the Ehrenfest argument |
| `[38]` | Subtitle “Space-Time” | Actual subtitle **“Spacetime”**; thesis 1991, University of Toronto; clean archival version 2019 at U. Lethbridge OPUS |
| `[71]` | “Sf theoretical physics laboratory report”; “compton” lowercase | “SF Theoretical Physics laboratory report”; title “Experimental Lab Report – Compton Scattering”; author Ruaidhrí Campion; Dec. 2020; TCD School of Physics |
| `[29]` | (previous uncertainty) | Date correct; add viXra version if desired |

**Metadata verdict (after resolution and `audits/27` recheck):** 67 OK, 11 minor (including `[7]`, real book but year corrected 1955→1951), 2 material (`[49]` title; `[35]` authors), 2 no-record (`[21]`, `[77]`). In second-wave terms, `[7]` is `OK*` (year); `[38]` is `OK*` (subtitle), `[71]` is `OK*` (minor title/capitalization), `[76]` is `OK` metadata. The audit-04 tally otherwise stands; the only substantive new metadata error is `[7]`'s year.

---

## 5. Quotations and footnotes

| Quote / footnote | Page | In-text attribution | Verification | Verdict |
|---|---|---|---|---|
| “Where did we get that [equation] from? Nowhere…” | p. 7 | Feynman (1965) `[3]` | FLP Vol. III Ch. 16 §16-5: “Where did we get that from? Nowhere. It’s not possible to derive it from anything you know. It came out of the mind of Schrödinger…” `[OBSERVED]` | Accurate; Feynman was speaking of the free-particle Hamiltonian term, a narrower referent than the paper's general use, but the quote itself is exact. Bracketed “[equation]” is editorial. |
| “Schrödinger's equation cannot be derived, just as Maxwell's equations [cannot]…” | p. 7 | Weng Cho Chew (2019) `[4]` | Purdue ECE 604, Fall 2019, Lecture 38: identical sentence `[OBSERVED]` | Accurate; “[cannot]” is bracketed interpolation. |
| “By an admittedly formal analogy, Schrödinger guessed…” | p. 7 | Weinberg (1995) `[5]` | *QTF* Vol. I, p. 5, near-exact `[OBSERVED via 04]` | Accurate. |
| “The Schrödinger equation cannot be derived from first principles…” | p. 7 | Garcia (1991) `[6]` | *Physics for Computer Science Students*, Ch. 20.2a, exact; next sentence adds experimental justification `[OBSERVED via 04]` | Accurate but selective. |
| “There is no more matter, since the positive electrons no longer have real mass…” | p. 11 | Poincaré `[9, 10]` | *Science and Method* p. 506: “First, there is no more matter, since the positive electrons no longer have real mass, **or at least no constant real mass**. The present principles of our mechanics … must therefore be modified.” `[OBSERVED]` | Accurate quote; ellipsis removes a qualifier (already L-05). |
| “In this system there is no actual matter … there are only holes in the aether” | p. 11 | Poincaré `[9]` (implicit) | Standard English rendering of “La fin de la matière” (1906); no direct passage/page supplied in the paper | Plausible; no page/locator. Low. |
| “studied with attention to Kelvin's ideas on vortex atoms” | p. 13 | `[16, 17]` | Third-person sentence from Rañada & Trueba `[17]` p. 200; cannot be from Skyrme's own 1961 paper `[16]` | Misattributed to `[16]` (already L-10). |
| “Schrodinger, since you're not working on very important problems right now…” / “My colleague Debye suggested that one should have a wave equation; well, I have found one!” | p. 70 | No citation | **Felix Bloch**, “Heisenberg and the early days of quantum mechanics,” *Physics Today* 29(12):23–27 (Dec. 1976), recalling Schrödinger's colloquium talk; not Schrödinger's own words. `[OBSERVED via retrieved quotation literature]` | **Quotation without source; secondhand anecdote presented as direct speech.** Low–Medium. |
| “The damned Göttingen physicists now employ my beautiful wave mechanics…” | p. 70 (epigraph) | Schrödinger | Reported in H. Rechenberg, *Werner Heisenberg: Die Sprache der Atome* (Springer, 2010), p. 485; anecdotal, not a verifiable primary quotation. `[OBSERVED]` | Anecdotal; uncited. Low. |
| “In 1952 I saw the impossible done.” | p. 92 | Bell `[81]` | Bell, “On the impossible pilot wave,” *Found. Phys.* 12:989–999 (1982): verified in 04 | Accurate. |
| “All good theoretical physicists put this number [α] up on their wall and worry about it.” | p. 93 | **Paul Dirac** | Actually **Richard P. Feynman**, *QED: The Strange Theory of Light and Matter* (Princeton UP, 1985), p. 129: “It has been a mystery ever since it was discovered more than fifty years ago, and all good theoretical physicists put this number up on their wall and worry about it.” `[OBSERVED]` | **Misattributed**; uncited. Medium (Appendix epigraph). |
| “If you can't join 'em, beat 'em” | p. 4 (epigraph) | Julian Schwinger | Documented as Schwinger's motto/epigraph to *Particles, Sources, and Fields* (e.g., Shah 2006; Milton 2018) | Accurate attribution; source not listed. Low. |
| “Bohr's paper leads me to despair…” | p. 60 | Ehrenfest (letter, no cite) | Not independently checked | `[UNVERIFIED]`; uncited. Low. |
| Footnote 12 / 16 / 32 / 9 | pp. 23, 29, 44, 16 | `[35, 36]`; `[38]`; `[43]`; `[30]` | Footnote 12 mismatched (04); fn. 16 misapplied (§2.2); fn. 32 loose (04); fn. 9 `[30]` supports | See findings. |
| Kimble et al. `[75]` | p. 91 | “Antibunching … often cited as evidence…” | PRL 39:691–695 abstract: “antibunching is understandable only in terms of a quantized electromagnetic field”; verified in 04 | Accurate. |

**Quotation summary:** The core p. 7 quotation block ([3]–[6]) and the Bell/Kimble quotations are faithfully transcribed. The new quote problems are the **Dirac → Feynman misattribution** (p. 93) and the **uncited/secondhand Schrödinger–Debye anecdotes** (p. 70). The Poincaré quote is accurate but ellipsis-edited; the Skyrme misattribution remains as in 04.

---

## 6. Missing primary sources not already listed in audit 04

Audit 04 already listed: Compton 1923, Derrick 1964, Landau & Peierls 1931, CODATA 2022, Einstein 1905 (light quanta), Wien 1893, Hestenes, and the muonic-hydrogen anomaly (as applicable). The second-wave scan adds the following:

| Mentioned in paper | Page | Missing source | Why it matters |
|---|---|---|---|
| “Parson's magneton” / “Toroidal ring model” | pp. 12, 12 fn. 5, 59 fn. 59 | A. Parson, “A Magneton Theory of the Structure of the Atom,” *Smithsonian Misc. Coll.* **65**(11):1–80 (1915) | Named historical model invoked repeatedly with no reference; `[13]` Allen cites the tradition, but Parson's priority claim is uncited |
| “Ehrenfest's theorem” / Ehrenfest's letter | pp. 7, 60 | P. Ehrenfest, “Bemerkung über die angenäherte Gültigkeit der klassischen Mechanik innerhalb der Quantenmechanik,” *Z. Phys.* **45**:455–457 (1927) | The theorem is load-bearing in the Bohm criticism and later dynamics; only Bohm's book is cited |
| Debye/Schrödinger anecdote | p. 70 | F. Bloch, “Heisenberg and the early days of quantum mechanics,” *Physics Today* **29**(12):23–27 (1976) | Direct quotations are actually Bloch's 1976 recollection |
| “damned Göttingen physicists” | p. 70 | H. Rechenberg, *Werner Heisenberg: Die Sprache der Atome* (Springer, 2010), p. 485 | Anecdotal quotation; no source given |
| “Casimir effect” | p. 12 fn. 8 | H. B. G. Casimir, *Proc. K. Ned. Akad. Wet.* **51**:793–795 (1948) | Named effect used to argue QFT divergence, no reference |
| Millikan's confirmation | pp. 60, 77 | R. A. Millikan, “A Direct Photoelectric Determination of Planck's ‘h’,” *Phys. Rev.* **7**(3):355–388 (1916) (and oil-drop 1913 for charge quantization) | Historical experimental claim without citation |
| Bohr's 1913 model | p. 70 | N. Bohr, “On the Constitution of Atoms and Molecules,” *Phil. Mag.* **26**:1–25 (1913) | Historical priority claim without citation |
| “Fermi's golden rule” | pp. 70, 75 | E. Fermi, *Nuclear Physics* (University of Chicago Press, 1950) — or rely on [61] | The paper attributes the rule to Dirac [61] and says the name is unfair; an optional direct Fermi citation would complete the history |
| “Stern–Gerlach ... electron” | p. 9 | [8] is cited, but the electron-spin interpretation belongs to G. E. Uhlenbeck & S. A. Goudsmit, *Naturwissenschaften* **13**:953 (1925) | Removes the anachronism noted in C2-02 |

**Note:** These are mostly historical/conceptual omissions, low severity; none is a load-bearing quantitative source except perhaps Parson (named model) and Bloch (quotation provenance).

---

## 7. Itemised second-wave findings (`CIT2-xx`)

### CIT2-01 — `[28,29]` p. 15: Consa formula — **withdrawn; no defect**
- **In-text (p. 15), verified from the rendered PDF image:** “produced a model of the toroidal electron yielding a gyromagnetic ratio of $2\sqrt{1+\alpha/\pi}$, competing with those predicted by QED.”
- **Evidence:** Consa, *The Zitter Electron Model and the Anomalous Magnetic Moment*, viXra:2509.0080v1 (submitted 2025-09-13), §5.5 eq. (188): “$g = \sqrt{1+\alpha/\pi} = 1.0011607$” (half-$g$ convention); conventional $g=2\sqrt{1+\alpha/\pi}\approx2.00232$. `[OBSERVED]` The `pdftotext` extraction can drop the $\alpha$ in the radical, which caused an earlier false positive; the page image shows $\alpha$.
- **Derived:** $2\sqrt{1+\alpha/\pi}\approx2.00232$, correct to leading order for the electron $g$-factor.
- **Verdict:** **Withdrawn.** No formula error. Minor terminology only: the paper calls this a “gyromagnetic ratio,” whereas the conventional gyromagnetic ratio is $e/(2m)$ and $g$ is the dimensionless $g$-factor; this does not affect the comparison to QED.

### CIT2-02 — `[38]` Peacock (1991): footnote misapplies the thesis — **Low–Medium**
- **In-text (p. 29 fn. 16):** “The standard line of argumentation inevitably leads to circular definitions or contradictions [38].”
- **Evidence:** Peacock's abstract states that **No-Signalling Theorem proofs** are “essentially circular”; §2.6 defines that circularity; §7.8 states the causal paradox “resolution … is so trivial that it is almost not worth mentioning.” `[OBSERVED]` The thesis does not claim the measurement-collapse discussion inevitably produces contradictions. Subtitle is “Spacetime.”
- **Verdict:** **Partial / misapplied.** The thesis is a real, relevant source, but for the wrong proposition.
- **Correction:** Attach `[38]` to the no-signalling/peaceful-coexistence circularity point; supply a different source for the collapse/causality claim (or drop the sentence).

### CIT2-03 — `[7]` Bohm: year wrong; “circular” is interpretive — **Low**
- **Reference (p. 100):** year 1955. Actual first publication 1951 (Prentice-Hall). `[OBSERVED]`
- **In-text (p. 7):** “employed Ehrenfest's theorem in reverse — rendering the derivation circular.”
- **Evidence:** Wheeler 1998, p. 2: Bohm §9.26 “uses Ehrenfest's theorem ‘backwards’ to infer the necessary structure of the Schrödinger equation,” and calls it “curious.” `[OBSERVED]` It is not a proof, but “circular” is the author's characterization.
- **Verdict:** **OK\*** with interpretive overreach. **Correction:** change to 1951; cite §9.26; qualify “circular” as the paper's assessment.

### CIT2-04 — `[71]` Campion data reproduce; source is an undergraduate report — **Low**
- **Evidence:** Table 1 Cs-137 rows match Campion Table III: 90° 286.53±2.04 keV → 69.28 EHz; 120° 230.49±1.51 keV → 55.73 EHz. `[OBSERVED via indexed PDF]`
- **Caveat:** Non-peer-reviewed lab report; 120° point ≈3.7σ from Klein–Nishina. `[DERIVED]`
- **Verdict:** **Accurate citation, weak evidence.** No correction required beyond replacing with peer-reviewed data if the number is load-bearing.

### CIT2-05 — `[76]` content remains inaccessible — **Low**
- **Evidence:** DOI `10.1007/BF01882931` closed access; Springer 503. `[OBSERVED]`
- **Verdict:** **Content `[UNVERIFIED]`.** The “relaxation of the source” sentence is plausible within the stochastic-optics programme but unverified in the 1988 text.
- **Correction:** Retrieve the article or cite Marshall & Santos's later, accessible exposition if the claim is retained.

### CIT2-06 — p. 93 epigraph: Feynman quote attributed to Dirac — **Medium**
- **In-text (p. 93):** “All good theoretical physicists put this number [α] up on their wall and worry about it.” — Paul Dirac.
- **Evidence:** The sentence is Richard P. Feynman, *QED: The Strange Theory of Light and Matter* (Princeton University Press, 1985), p. 129. `[OBSERVED]`
- **Verdict:** **Misattribution.** **Correction:** attribute to Feynman and cite the book/page.

### CIT2-07 — p. 70: secondhand Schrödinger anecdotes presented as direct quotation — **Low**
- **In-text:** Debye's request and Schrödinger's “I have found one!”; the “damned Göttingen physicists” epigraph.
- **Evidence:** Bloch, *Physics Today* 29(12):23–27 (1976), recalls the exchange; the “damned Göttingen” line is reported in Rechenberg 2010, p. 485. Neither is in the reference list. `[OBSERVED]`
- **Verdict:** **Uncited secondhand quotation.** **Correction:** cite Bloch 1976 and Rechenberg, or remove quotation marks.

### CIT2-08 — p. 9: Stern–Gerlach used anachronistically for electron spin — **Low**
- **In-text:** “Those familiar with the Stern-Gerlach experiment [8] know the electron exhibits an intrinsic magnetic moment aligning discretely…”
- **Evidence:** Gerlach & Stern 1922 used a beam of neutral silver atoms; the electron-spin interpretation came after (Uhlenbeck–Goudsmit 1925). `[OBSERVED historical record]`
- **Verdict:** **Partial / anachronistic.** **Correction:** rephrase as “the Stern–Gerlach experiment demonstrated space quantisation of atomic magnetic moments; the electron's spin was later inferred,” and cite a spin-history source. The $g_e-2$ sentence is separate and uncited.

### CIT2-09 — p. 13: philosophy cluster's specific criterion not in `[18,19]` — **Low**
- **In-text:** “interpretation-free status [18, 19]” as “any ontological theory's” third necessary condition.
- **Evidence:** Maudlin 2019 and Allori 2013 defend ontology/primitive ontology but do not state this three-condition criterion. `[INFERENCE]`
- **Verdict:** **Partial/generic support.** **Correction:** either present it as the author's own criterion (no citation) or cite a source that states it.

### CIT2-10 — New missing primary sources (Parson, Ehrenfest, Bloch, Rechenberg, Casimir, Millikan, Bohr) — **Low**
- **Evidence:** Text references (pp. 12, 12 fn. 5, 59 fn. 59, 7, 60, 70, 12 fn. 8, 60/77) with no corresponding entries. `[OBSERVED]`
- **Verdict:** **Citation gaps** (historical/philosophical context). See §6 table for suggested records.
- **Correction:** Add references or remove the named priority claims.

### CIT2-11 — (carried from 04) p. 15 `[28, α29]` malformed citation — **Low**
- **Evidence:** The p. 15 text reads `[28, α29]`. `[OBSERVED]`
- **Verdict:** Typesetting artifact; `[29]` is not otherwise cited. Fix to `[28, 29]`. (Not counted as a new finding; recorded for completeness.)

---

## 8. Already covered by the first wave (do not re-litigate)

The following audit-04 findings remain the authoritative treatment; this second-wave audit did not duplicate them and found no reason to change their verdicts:

- **L-01–L-04:** Feynman, Chew, Weinberg, Garcia quotations — accurate (with selective quotation noted in L-04).
- **L-05:** Poincaré quote ellipsis — partial (low).
- **L-06–L-08:** Kelvin, Compton/Allen, Hobson — accurate.
- **L-09:** Lamb & Scully — partial.
- **L-10:** Skyrme quote via Rañada & Trueba — misattributed to `[16]`.
- **L-11:** `[21]` fake SEP record — NOT FOUND (carried).
- **L-12/L-13:** `[22]`, `[26]` minor metadata (carried).
- **L-14:** Huntemann `[33]` `10⁻¹⁸` vs `10⁻¹⁶/yr` and mass-ratio mismatch — distorted (carried).
- **L-15:** `[35]/[36]` Zitterbewegung dispute and author list — distorted/mismatch (carried).
- **L-16–L-18:** Volovik, Soltau, Królikowski — partial/accurate as in 04.
- **L-19:** Landau & Lifshitz §32 — accurate.
- **L-20:** Schwinger Nobel lecture mis-cited — distorted (carried).
- **L-21:** Aharonov–Bohm interpretations — partial.
- **L-22:** Landau & Lifshitz adiabatic invariant — accurate.
- **L-23:** Planck “quanta” — distorted (carried).
- **L-24:** Akhmediev — weak.
- **L-25:** Pippard `[52]` contradicts London-match claim — Critical (carried).
- **L-26–L-27:** Schrödinger/Heisenberg/de Broglie/Dirac — accurate.
- **L-28:** Aharonov–Bohm 1961 counter-example claim — partial.
- **L-29:** Soffer–Weinstein “indefinite Rabi oscillations” — distorted (High; carried).
- **L-30–L-31:** pre-1923 scattering, Korpel — accurate/weak.
- **L-32:** Campion/Knoll Table 1 — now partially resolved here (`CIT2-04`); conversion claim remains weak.
- **L-33:** Karageorgis–Strauss — partial.
- **L-34:** Jaynes — partial.
- **L-35:** Kimble antibunching — accurate.
- **L-36:** Marshall & Santos — content unverified (still).
- **L-37:** Khrennikov `[77]` — no record (High; carried).
- **L-38:** Bell — accurate.
- **L-39:** Roberts–Grant `[82]` — accurate constant/partial transfer.
- **L-40:** Bohm `[7]` — resolved here as 1951 + Wheeler corroboration.
- **L-41:** Peacock `[38]` — resolved here as misapplied.
- **L-42:** ghost-stability paper — accurate/weak.

Also unchanged from 04: the “Alpha29” artifact, the wrong references `[21]`/`[77]`, the `[49]` title, the `[35]` author list, and the factual `[52]` contradiction.

---

## 9. Complete 82-reference coverage map

Columns: **#**; **Cited pp.** (body only; footnotes included); **Audit-04 claim check** (`L-xx` or new `C2-xx`); **Second-wave note**.

| # | Cited pp. | 04 claim check | Second-wave note |
|---:|---|---|---|
| 1 | 4 | — (C2-01) | Accurate textbook |
| 2 | 4 | — (C2-01) | Accurate textbook |
| 3 | 7 | L-01 | Accurate |
| 4 | 7 | L-02 | Accurate |
| 5 | 7 | L-03 | Accurate |
| 6 | 7 | L-04 | Accurate selective |
| 7 | 7 | L-40 → resolved | Year 1951; Wheeler corroboration; “circular” gloss |
| 8 | 9 | — (C2-02) | Partial / anachronistic |
| 9 | 11 | L-05 | Partial; page range |
| 10 | 11 | L-05 | Partial; page range |
| 11 | 11 | L-06 | Accurate |
| 12 | 12, 78 | L-07 | Accurate |
| 13 | 12 | L-07 | Accurate |
| 14 | 12 | L-08 | Accurate (contested view) |
| 15 | 12, 77, 91 | L-09 | Partial |
| 16 | 13 | L-10 | Quote misattributed |
| 17 | 13 | L-10 | Quote source; metadata incomplete |
| 18 | 13 | — (C2-03, C2-05) | Partial / generic |
| 19 | 13 | — (C2-03) | Partial / generic |
| 20 | 13 | — (C2-04) | Accurate representative |
| 21 | 13 | L-11 | NOT FOUND |
| 22 | 13 | L-12 / C2-05 | Partial; article 120 |
| 23 | 14 | — (C2-06) | Accurate |
| 24 | 14 | — (C2-06) | Accurate |
| 25 | 14 | — (C2-07) | Partial |
| 26 | 14 | L-13 / C2-07 | Partial; issue 3 |
| 27 | 15 | — (C2-08) | Accurate example |
| 28 | 15 | — (C2-09) | Formula supported in conventional `g` convention; loose "gyromagnetic ratio" label; date confirmed |
| 29 | 15 | — (C2-09) | Formula supported in conventional `g` convention; loose "gyromagnetic ratio" label; date confirmed |
| 30 | 16 fn. 9 | — (C2-10) | Accurate |
| 31 | 17 | — (C2-11) | Accurate (generic) |
| 32 | 17 | L-14 | Accurate |
| 33 | 17 | L-14 | Distorted (factor 100) |
| 34 | 19 | L-16 | Partial |
| 35 | 23 fn. 12 | L-15 | Author mismatch; dispute distorted |
| 36 | 23 fn. 12 | L-15 | Misread as dispute |
| 37 | 25 | L-17 | Partial / weak |
| 38 | 29 fn. 16 | L-41 → resolved | Misapplied thesis; title minor |
| 39 | 34 | L-18 | Accurate |
| 40 | 37 | — (C2-12) | Accurate |
| 41 | 37, 41 | L-19 | Accurate |
| 42 | 43 | L-42 | Accurate; bib incomplete |
| 43 | 44 (×2) | L-20 | Distorted |
| 44 | 45 | L-21 | Accurate original paper |
| 45 | 45 | L-21 | Partial/interpretive |
| 46 | 59 | L-22 | Accurate |
| 47 | 60 | L-23 | Distorted |
| 48 | 64 | L-24 | Partial/weak |
| 49 | 65 | L-25 | MISMATCH title; distorted |
| 50 | 65 | L-25 | OK (contrary/insufficient) |
| 51 | 65 | L-25 | OK (contrary) |
| 52 | 65 | L-25 | OK (contrary; Critical) |
| 53 | 65 | L-25 | Accurate |
| 54 | 69 | L-26 | Accurate |
| 55 | 70 | L-26 | Accurate |
| 56 | 70 | L-26 | Accurate |
| 57 | 70 | L-26 | Accurate |
| 58 | 70 | L-26 | Accurate |
| 59 | 70 | L-26 | Accurate |
| 60 | 70 | L-26 | Accurate |
| 61 | 70, 75 | L-27 | Accurate |
| 62 | 74 | L-28 | Partial |
| 63 | 74 | L-28 | Partial |
| 64 | 75 | L-29 | Distorted |
| 65 | 78 | L-07 | Accurate |
| 66 | 78 | L-07 | Accurate |
| 67 | 78 | L-30 | Accurate/partial |
| 68 | 78 | L-30 | Accurate/partial |
| 69 | 78 | L-30 | Accurate/partial |
| 70 | 82 | L-31 | Weak |
| 71 | 85 (×2) | L-32 / resolved | Rows verified; source caveat |
| 72 | 85 | L-32 | Weak |
| 73 | 86 | L-33 | Partial |
| 74 | 91 | L-34 | Partial |
| 75 | 91 | L-35 | Accurate |
| 76 | 91 | L-36 | Content UNVERIFIED |
| 77 | 91 | L-37 | NOT FOUND |
| 78 | 91 | L-37 | Accurate (edited volume) |
| 79 | 92 | L-38 | Accurate |
| 80 | 92 | L-38 | Accurate |
| 81 | 92 | L-38 | Accurate |
| 82 | 97 | L-39 | Accurate constant / partial transfer |

**Coverage tally:** 82/82 reference entries mapped to page(s); 82/82 have a claim-support verdict after this pass (67 in audit 04 + 15 here); 82/82 cited; 1 citation-group rendering artifact (`[28, α29]`).

---

## 10. Coverage statement, confidence, gaps

**Coverage achieved**
- **Reference existence/metadata:** 82/82 attempted; 80 confirmed against retrieved metadata/primary text; 2 no-record (`[21]`, `[77]`); `[7]` now confirmed as a real 1951 book.
- **First-wave unverified items:** `[7]` resolved (existence + year + secondary content corroboration); `[38]` resolved (full text); `[71]` resolved (data rows); `[76]` still closed-access.
- **Claim-support:** 42 comparisons in audit 04 (68 references when ranges are expanded) plus 12 new rows (14 new references); 82/82 references covered.
- **Quotations:** Feynman, Chew, Weinberg, Garcia (re-verified at least by prior extraction; Feynman/Chew additionally rechecked online), Poincaré, Bell, Kimble; plus new checks of the Dirac epigraph, Schrödinger–Debye anecdotes, and Schwinger epigraph.
- **Missing primary sources:** audit-04 list retained; new additions (§6) itemized.

**Confidence**
- **High confidence:** `[7]` year; `[38]` content/misapplication; `[71]` data reproduction; Dirac quote attribution to Feynman; Schrödinger–Debye quote provenance; all 82 citations present in the body. Each rests on retrieved metadata, full text, or a directly downloaded source PDF. (`CIT2-01` was withdrawn after checking the rendered page image.)
- **Medium confidence:** the exact page/section nuance for `[27]`/`[31]`/`[30]` (generic reviews/books; content-level confirmation is broad but not page-specific); the philosophy-cluster support (`[18]`–`[26]`), where full texts were not read and the verdicts rest on titles/abstracts/known positions.
- **Low / unresolved:** `[76]` full text (closed access); direct inspection of Bohm §9.26 (archive DjVu lacked text layer; secondary Wheeler confirmation); Campion PDF (direct server timed out, verified via indexed extraction); `[71]` uncertainty rounding.

**What would change the verdict**
- Access to `[76]` full text could confirm or refute the “source relaxation” sentence.
- Access to Bohm §9.26 would allow a direct quote rather than Wheeler's description.
- The Campion PDF direct fetch would be ideal; current table values are internally consistent with the indexed extraction and with the paper's rows.

**Bottom-line recommendation for this pass**
- Fix the visible citation errors first: **CIT2-06** (Dirac → Feynman) and the `[7]` year; then **CIT2-02** (Peacock footnote). (`CIT2-01` is withdrawn.)
- Add sources for the Parson/Ehrenfest/Bloch historical points and the p. 70 anecdotes.
- Keep the first-wave corrections (Pippard `[52]`, Soffer–Weinstein `[64]`, Planck `[47]`, Khrennikov `[77]`, SEP `[21]`, Huntemann `[33]`, etc.) on the correction list; nothing in this second wave reduces their severity.

---

*Prepared as the second-wave citation-gap completion of audit 04. Evidence labels per the audit contract; no edits were made outside this file.*
