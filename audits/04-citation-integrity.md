# Citation Integrity Review — *Relativistic Soliton Mechanics* (Korobochka, Zenodo 18109461)

**Audit date:** 2026-12-24  
**Artifact under review:** *Relativistic Soliton Mechanics*, Zenodo record 18109461, DOI `10.5281/zenodo.18109461`, publication date 2025-12-31, 104 pp.  
**Method:** CogSecSkills `critical_review.citation_integrity_review` (SKILL.md + workflow.md), Steps 1–5.  
**Evidence labels:** `[OBSERVED]` directly retrieved metadata/text; `[DERIVED]` audit calculation or comparison; `[INFERENCE]` analytic judgment; `[UNVERIFIED]` could not retrieve/confirm.  
**Scope:** All 82 references (pp. 100–104), all in-text uses (pp. 4–97), with detailed source comparisons for the load-bearing quotations and technical claims in §§2–5, 7, 10, 11 and Appendices A–C.

---

## 1. Bottom-line verdict

**Overall citation integrity: LOW–MODERATE (weak; Grade D).** The bibliography is mostly composed of real works, but the load-bearing citations do not reliably support the sentences they are attached to. Surface existence is not the problem: of 82 references, **67 are bibliographically sound**, **10 have minor metadata defects**, **2 have material bibliographic mismatches** (wrong title or author list), **2 have no matching record and appear to be confabulated/garbled records**, and **1 could not be directly verified**. All 82 references are cited at least once; there are no wholly unused references.

The pattern is not random: **real sources are repeatedly used for stronger, different, or opposite claims** than they state (source laundering / context stripping), alongside a small number of apparently invented or conflated bibliographic records. The most serious items are:

1. **`[52]` Pippard (1953) directly contradicts the London-match claim.** Page 65 says penetration-depth measurements "determined to match the London equations [49, 50, 51, 52]." Pippard's own abstract says his result **"throws doubt on the phenomenological theory of F. and H. London"** and proposes a new nonlocal equation. `[51]` (1950) reports field-dependence of the penetration depth, also contrary to the constant London model. `[49]` has the wrong title.
2. **`[64]` Soffer & Weinstein (1999) is misrepresented.** Page 75 cites it for the claim that without continuum discretization "Fermi's golden rule" yields "indefinite Rabi oscillations." The paper's abstract is about nonlinear Klein–Gordon resonance, slow radiation damping, and metastable states—not Rabi oscillations.
3. **`[47]` Planck (1901) is used to make a historically false contrast.** Page 60 says "The 'quanta' idea came later, because of Einstein." Planck's 1901 paper already introduces discrete **Energieelemente** and prints `h = 6.55×10⁻²⁷ erg·s`. What came later with Einstein is field/light quantization, not the "quanta" idea as such.
4. **`[77]` (Khrennikov, *Foundations of Physics* 40:532–563, 2010) has no matching record.** The title closely resembles Khrennikov's 2006 *Foundations of Physics Letters* paper (*Prequantum Classical Statistical Field Theory: Complex Representation, Hamilton-Schrödinger Equation, and Interpretation of Stationary States*, 19(4):299–319), but the cited wording ("Hamilton-Jacobi dynamics and spin") and page range do not match it; the 2010 *Foundations of Physics* paper by Khrennikov is *Description of Composite Quantum Systems by Means of Classical Random Fields*, 40(8):1051–1064. Moreover, a Crossref ISSN 0015-9018 scan of vol. 40 shows pp. 532–544 and 545–572 are two unrelated articles, so pages 532–563 do not correspond to any single paper. The reference appears conflated.
5. **`[21]` (Wüthrich, SEP, "Quantum theory: Philosophical issues") is not an SEP entry.** The actual SEP entry is *Philosophical Issues in Quantum Theory* by **Wayne Myrvold** (first published 2016; revision 2022). The cited author/title/edition do not exist as given.
6. **`[33]` (Huntemann et al. 2014) is quantitatively misstated.** Page 17 claims "zero observed change in mass at the level of one part in `10^18`." The abstract reports `(1/μ)(dμ/dt) = −0.5(1.6)×10⁻¹⁶ yr⁻¹` for `μ = m_p/m_e`—about two orders of magnitude weaker and about a mass *ratio*, not electron mass. `[32]` does support an electron-stability bound (`τ > 6.6×10²⁸ yr`).
7. **`[49]` Shoenberg (1940) has the wrong title.** The actual Proc. R. Soc. A 175:49–70 paper is *Properties of superconducting colloids and emulsions* (`10.1098/rspa.1940.0043`), not "The magnetic properties of superconducting colloidal mercury."
8. **`[35]`/`[36]` mischaracterize the Zitterbewegung literature.** Footnote 12 (p. 23) calls the measurement "somewhat disputed" with `[35, 36]`. `[36]` (Bauer) is not a dispute/critique; its abstract says the data are "consistent with a free particle quantum mechanical motion described by Dirac's Hamiltonian." The `[35]` author list also duplicates "N. Catillon" and omits M. Spighel.
9. **`[43]` (Schwinger's Nobel lecture) is mis-cited on p. 44** as the source of "the same brute-force method ... for the proof of low-energy nonlinear uniqueness." The lecture contains no such proof; it mentions "various useful phenomenological calculation techniques" generically.
10. **Missing primary sources for load-bearing claims:** no citation to Compton's 1923 *Phys. Rev.* 21:483 paper while discussing the 1923 experiment; no citation to Derrick (1964) though Derrick's theorem is invoked twice; no citation to Landau & Peierls (1931) for the line-broadening claim; no CODATA reference for the 2022 constants used at pp. 85/97; no Hestenes reference despite public claim C-17 crediting Hestenes.

**Recommendation:** Do not treat the paper as a reliable scholarly source for its cited claims without line-by-line re-verification. It is usable as a primary object of analysis (and the public-claim register), not as evidence that the cited literature supports its conclusions. Specific corrections are given below.

---

## 2. Method, evidence base, and limits

- **Reference extraction:** parsed all 82 entries from pp. 100–104; verified all 82 are cited in the body using `pdftotext` page scans. `[29]` is cited on p. 15 in a PDF-rendered string `[28, α29]` (typesetting artifact); otherwise normal.
- **Metadata retrieval:** Crossref API (`api.crossref.org`, polite pool), DOI registration/Crossref records, arXiv abstract pages, HAL, NobelPrize.org, NASA NTRS, Cambridge/Springer/Wiley pages where accessible, Internet Archive OCR, and Wikisource/Gutenberg texts. `[OBSERVED]`
- **Primary-text comparison:** retrieved abstracts/full texts for the key sources: Feynman Lectures Vol. III Ch. 16 §16-5; Chew Purdue ECE 604 Lecture 38; Weinberg QTF Vol. I p. 5; Garcia & Damask Ch. 20.2a (archive OCR); Poincaré (Gutenberg); Compton 1918 (BHL OCR); Pippard 1950/1953 abstracts; Shoenberg 1940 abstract; Planck 1901 (Wikisource); Huntemann arXiv:1407.4408; Borexino arXiv:1509.01223; Aharonov–Bohm 1961; Aharonov–Cohen–Rohrlich 2016; Karageorgis–Strauss arXiv:math/0611559; Soffer–Weinstein arXiv:chao-dyn/9807003; Catillon HAL abstract; Bauer arXiv:1409.0888; Bell 1982 PDF; Jaynes 1973 OCR; Kimble et al. 1977 PDF; Volovik book text; L&L Vol. 2 §32 and Vol. 1 §49; Roberts–Grant via IOP and later literature; etc.
- **Limits:** Some publishers blocked automated access (Royal Society Cloudflare, Springer 503, APS Cloudflare, TCD server timeout); OpenAlex and Semantic Scholar rate-limited. Where only metadata was retrievable, the existence verdict is separated from the claim-support verdict. Content of `[7]` (Bohm), `[38]` (Peacock thesis body), `[71]` (Campion PDF data rows), and `[76]` (Marshall & Santos full text) remains `[UNVERIFIED]`. See §8.
- **Not assessed:** technical correctness of the derivations; author identity or intent; protected traits; private information; whether the pseudonymous author's public account is operated by any particular person.

---

## 3. Reference-by-reference audit (all 82 references)

Legend: **OK** = exists and matches cited metadata; **OK\*** = exists but minor bibliographic defect (pages/year/incomplete); **MISMATCH** = exists but material bibliographic error (wrong title/authors); **NOT FOUND** = no matching record located; **UNVERIFIED** = could not confirm existence/content. DOIs/URLs in the evidence column were retrieved during this audit; entries without a link rely on the stated retrieved database/source.

| # | Reference (short) | In-text use (page / role) | Retrieved evidence / metadata | Verdict |
|---:|---|---|---|---|
| 1 | Sakurai & Napolitano, *Modern Quantum Mechanics*, 2e (2011) | p. 4 QM posits | Crossref `10.1017/9781108499996` (CUP 2017/2020 editions; authors/title confirmed) | OK |
| 2 | Ballentine, *Quantum Mechanics: A Modern Development* (1998) | p. 4 QM posits | Crossref `10.1142/3142` | OK |
| 3 | Feynman, Leighton & Sands, *FLP Vol. III* (1965) | p. 7 quotation | Quote found in FLP III Ch. 16 §16-5 (FLP online/mirror); book exists | OK |
| 4 | Chew, *Lectures on Electromagnetic Field Theory* (2019) | p. 7 quotation | Purdue ECE 604 Fall 2019 Lecture 38 PDF (wcchew); quote on pp. ~? | OK |
| 5 | Weinberg, *QFT Vol. I: Foundations* (1995) | p. 7 quotation | QTF Vol. I PDF p. 5: "By an admittedly formal analogy..." | OK |
| 6 | Garcia & Damask, *Physics for Computer Science Students* (1991) | p. 7 quotation | archive.org OCR, Ch. 20.2a: exact quote found | OK |
| 7 | Bohm, *Quantum Theory* (1955) | p. 7 "Ehrenfest in reverse" | No direct full-text record retrieved; book existence not independently confirmed here | UNVERIFIED |
| 8 | Gerlach & Stern, *Z. Phys.* 9:349–352 (1922) | p. 9 Stern–Gerlach spin orientation | Crossref `10.1007/BF01326983`; note experiment used Ag atoms, not free electrons | OK (content partial) |
| 9 | Poincaré, "La fin de la matière," *L'Athenaeum* (1906) | p. 11 Poincaré essay | Cairn: *L'Athenaeum* no. 4086, 17 Feb 1906, pp. **201–204**; ref says 201–202 | OK* |
| 10 | Poincaré, *Science and Method* in *Foundations of Science* (1913) | p. 11 "There is no more matter..." | Gutenberg #39713: Science and Method begins p. 359; pages cited 486–522 = Book III "The New Mechanics"; quote p. 506 | OK* |
| 11 | Thomson (Kelvin), "On vortex atoms," *Proc. R. Soc. Edinb.* 6:94–105 (1869) | p. 11 Kelvin vortex atoms | Crossref `10.1017/S0370164600045430` | OK |
| 12 | Compton, *Phys. Rev.* 14(1):20–43 (1919) | pp. 12, 78 ring electron | Crossref `10.1103/PhysRev.14.20` | OK |
| 13 | Allen, "The case for a ring electron," *Proc. Phys. Soc.* 31:49–68 (1919) | p. 12 Allen ring electron | Crossref `10.1088/1478-7814/31/1/303` (Crossref year 1918; vol. 31 spans 1918–19) | OK |
| 14 | Hobson, "There are no particles, there are only fields," *AJP* 81:211–223 (2013) | p. 12 quotations | Crossref `10.1119/1.4789885`; quotes verified in arXiv:1204.4616 PDF | OK (contested view) |
| 15 | Lamb & Scully, "The photoelectric effect without photons" (1969) | pp. 12, 77, 91 anti-photon | NASA NTRS 19680009569/19690054849 (1968 report; 1969 Kastler volume) | OK |
| 16 | Skyrme, "A non-linear field theory," *Proc. R. Soc. A* 260:127–138 (1961) | p. 13 Skyrme | Crossref `10.1098/rspa.1961.0018` | OK (quote not in it) |
| 17 | Rañada & Trueba, "Topological electromagnetism with hidden nonlinearity" (2001) | p. 13 Skyrme/Kelvin quote | Crossref `10.1002/0471231495.ch2`, *Adv. Chem. Phys.* 119, pp. **197–253**; ref omits pages | OK* |
| 18 | Maudlin, *Philosophy of Physics: Quantum Theory* (2019) | p. 13 ontological criteria | Princeton UP book; review metadata (e.g., Allori 2020; *Filozofia* 75(6):500–504) | OK |
| 19 | Allori, "Primitive ontology and the structure..." (2013) | p. 13 ontology | Crossref `10.1093/acprof:oso/9780199790807.003.0002`, pp. 58–75 | OK |
| 20 | Lewis, *Quantum Ontology* (2016) | p. 13 interpretations | OUP book; review DOI `10.1017/S0012217316000652` | OK |
| 21 | Wüthrich, "Quantum theory: Philosophical issues," SEP (2022) | p. 13 interpretation-free / two interpretations | **No such SEP entry**; actual SEP entry *Philosophical Issues in Quantum Theory* by Wayne Myrvold (2016, rev. 2022) | **NOT FOUND** |
| 22 | Lazarovici & Reichert, "The point of primitive ontology," *Found. Phys.* 52(6) (2022) | p. 13 primitive ontology | Crossref `10.1007/s10701-022-00639-w`; Springer: vol. 52, **article 120**; ref says 52(6):1–18 | OK* |
| 23 | Ladyman, "What is structural realism?" (1998) | p. 14 structural realism | Crossref `10.1016/S0039-3681(98)80129-5`, 29(3):409–424 | OK |
| 24 | Ladyman, "Structural realism," SEP (Winter 2020) | p. 14 structural realism | SEP entry verified | OK |
| 25 | Maudlin, *The Metaphysics Within Physics* (2007) | p. 14 epistemology vs ontology | OUP book; review DOI `10.1007/s10670-010-9219-1` | OK |
| 26 | Allori, "Primitive ontology in a nutshell," *IJQF* (2015) | p. 14 ontology | PhilSci/ IJQF: **1(3):107–122**; ref says 1(2):107–122 | OK* |
| 27 | Williamson & van der Mark, "Is the electron a photon with toroidal topology?" (1997) | p. 15 electron topology | AFLB 22(2):133–160 PDF (fondationlouisdebroglie.org) | OK |
| 28 | Consa, "Helical solenoid model of the electron," *Prog. Phys.* 14(2):80–89 (2018) | p. 15 toroidal electron | PDF progress-in-physics.com/2018/PP-53-06.PDF | OK |
| 29 | Consa, "The zitter electron model..." viXra:2509.0080 (2025) | p. 15 toroidal gyromagnetic | viXra PDF 2509.0080v1; PDF date Aug 23 2025; ref says Sept 2025 | OK* |
| 30 | Witten, "Skyrmions and QCD" (1985) | p. 16 Skyrmions/large-N QCD | Crossref `10.1142/9789814503044_0010`, pp. 529–537 | OK |
| 31 | Arrayás, Bouwmeester & Trueba, "Knots in electromagnetism," *Phys. Rep.* 667:1–61 (2017) | p. 17 Hopfion solutions | Crossref `10.1016/j.physrep.2016.11.001` | OK |
| 32 | Agostini et al. (Borexino), *PRL* 115:231802 (2015) | p. 17 electron stability | Crossref `10.1103/PhysRevLett.115.231802`; arXiv:1509.01223: `τ > 6.6×10²⁸ yr` (90% CL) | OK |
| 33 | Huntemann et al., *PRL* 113:210802 (2014) | p. 17 `10⁻¹⁸` mass stability | Crossref `10.1103/PhysRevLett.113.210802`; arXiv:1407.4408 limits `~1.6×10⁻¹⁶/yr` on `m_p/m_e` | OK (metadata); claim mismatch |
| 34 | Volovik, *The Universe in a Helium Droplet* (2003) | p. 19 helium-drop analogy | OUP book PDF; spectrum `E²=M²(p)+c⊥²(p×l̂)²`; anisotropic `c∥, c⊥` | OK (content partial) |
| 35 | Catillon et al., *Found. Phys.* 38(7):659–664 (2008) | p. 23 Zitterbewegung measurement | Crossref `10.1007/s10701-008-9225-1`; author list: ...R. G. Kirsch, J. C. Poizat, J. Remillieux, L. Roussel, **M. Spighel**; ref duplicates "N. Catillon" | **MISMATCH** |
| 36 | Bauer, "On electron channeling and the de Broglie internal clock," arXiv (2014) | p. 23 disputed measurement | arXiv:1409.0888 (2 Sep 2014); ref lacks arXiv ID | OK* |
| 37 | Soltau, "The covariant relativistic derivation of de Broglie relation," arXiv:2508.03908 (2025) | p. 25 general E–ω result | arXiv:2508.03908, submitted 2025-08-05 | OK |
| 38 | Peacock, PhD thesis, U. Toronto (1991) | p. 29 collapse contradictions | U. Lethbridge repository `opus.uleth.ca/items/0c09fa08-...`: title matches; body not retrieved | OK (existence); content UNVERIFIED |
| 39 | Królikowski et al., *Phys. Rev. E* 64:016612 (2001) | p. 34 nonlocal NLSE analogy | Crossref `10.1103/PhysRevE.64.016612` | OK |
| 40 | Maupertuis, "Les loix du mouvement..." (1746) | p. 37 least-action history | Berlin-Brandenburg Academy register; Wikisource text | OK |
| 41 | Landau & Lifshitz, *Classical Theory of Fields*, 4e (1975) | pp. 37, 41 §32 Lagrangian | Crossref `10.1016/B978-0-08-025072-4...`; archive text §32 "The energy-momentum tensor" derives field eqs. | OK |
| 42 | Errasti Díez, Gaset Rifà & Staudt, "Foundations of ghost stability" (2024) | p. 43 higher-order/ghost terms | arXiv:2408.16832; published *Fortschr. Phys.* 73(4) (2025) DOI `10.1002/prop.202400268`; ref incomplete | OK* |
| 43 | Schwinger, "Relativistic quantum field theory," Nobel Lecture (1965/1972) | p. 44 phenomenological method | NobelPrize.org PDF; lecture text retrieved | OK (metadata); mis-cited on p. 44 |
| 44 | Aharonov & Bohm, *Phys. Rev.* 115:485–491 (1959) | p. 45 AB effect | Crossref `10.1103/PhysRev.115.485` | OK |
| 45 | Aharonov, Cohen & Rohrlich, *Phys. Rev. A* 93:042110 (2016) | p. 45 AB nonlocality | Crossref `10.1103/PhysRevA.93.042110`; arXiv:1502.05716 | OK |
| 46 | Landau & Lifshitz, *Mechanics*, 3e (1976) | p. 59 adiabatic invariant | Crossref `10.1016/B978-0-08-050347-9...`; archive §49.6–49.7 `I=∮p dq/2π` | OK |
| 47 | Planck, *Ann. Phys.* 309(3):553–563 (1901) | p. 60 blackbody/quanta | Crossref `10.1002/andp.19013090310`; Wikisource text has "Energieelement" and `h=6.55×10⁻²⁷` | OK (metadata); claim distorted |
| 48 | Akhmediev et al., *Opt. Lett.* 23(11):852–854 (1998) | p. 64 phase-locking analogy | Crossref `10.1364/OL.23.000852`, 23(11):852 | OK (weak support) |
| 49 | Shoenberg, *Proc. R. Soc. A* 175:49–70 (1940) | p. 65 London penetration | Crossref `10.1098/rspa.1940.0043`: title **"Properties of superconducting colloids and emulsions"**; ref title is not the paper | **MISMATCH** |
| 50 | Pippard, *Nature* 159:434–435 (1947) | p. 65 penetration depth | Crossref `10.1038/159434b0` | OK |
| 51 | Pippard, *Proc. R. Soc. A* 203:210–223 (1950) | p. 65 penetration depth | Crossref `10.1098/rspa.1950.0135`; abstract: field dependence of penetration depth | OK (contrary to use) |
| 52 | Pippard, *Proc. R. Soc. A* 216:547–568 (1953) | p. 65 London match | Crossref `10.1098/rspa.1953.0040`; abstract: "throws doubt on the phenomenological theory of F. and H. London" | OK (contrary to use) |
| 53 | London, *Superfluids*, Vol. 1 (1950) | p. 65 London model | Book; Science review DOI `10.1126/science.113.2938.447` | OK |
| 54 | Heisenberg, *Z. Phys.* 33:879–893 (1925) | p. 69 matrix mechanics | Crossref `10.1007/BF01328377` | OK |
| 55 | de Broglie, thesis (1924); *Ann. Phys.* 10(3):22–128 (1925) | p. 70 matter wave | Crossref `10.1051/anphys/192510030022` | OK |
| 56 | Schrödinger, *Ann. Phys.* 384(4):361–376 (1926) | p. 70 first paper | Crossref `10.1002/andp.19263840404` | OK |
| 57 | Schrödinger, *Ann. Phys.* 384(6):489–527 (1926) | p. 70 second | Crossref `10.1002/andp.19263840602` | OK |
| 58 | Schrödinger, *Ann. Phys.* 385(13):437–490 (1926) | p. 70 third | Crossref `10.1002/andp.19263851302` | OK |
| 59 | Schrödinger, *Ann. Phys.* 386(18):109–139 (1926) | p. 70 fourth | Crossref `10.1002/andp.19263861802` | OK |
| 60 | Schrödinger, *Ann. Phys.* 384(8):734–756 (1926) | p. 70 equivalence | Crossref `10.1002/andp.19263840804` | OK |
| 61 | Dirac, *Proc. R. Soc. A* 114:243–265 (1927) | pp. 70, 75 transition probabilities | Crossref `10.1098/rspa.1927.0039` | OK |
| 62 | Aharonov & Bohm, *Phys. Rev.* 122:1649–1658 (1961) | p. 74 line broadening | Crossref `10.1103/PhysRev.122.1649`; abstract retrieved | OK (partial support) |
| 63 | Busch, "The time-energy uncertainty relation" (2008) | p. 74 line broadening | Crossref `10.1007/978-3-540-73473-4_3`, pp. 73–105 | OK |
| 64 | Soffer & Weinstein, *Invent. Math.* 136(1):9–74 (1999) | p. 75 Fermi golden rule/Rabi | Crossref `10.1007/s002220050303`; arXiv:chao-dyn/9807003 abstract (nonlinear KG) | OK (metadata); claim distorted |
| 65 | Compton, *J. Wash. Acad. Sci.* 8(1):1–11 (1918) | p. 78 three shapes | BHL OCR item-018452, Vol. VIII No. 1, Jan 4 1918 | OK |
| 66 | Compton, *Phys. Rev.* 14(3):247–259 (1919) | p. 78 three shapes | Crossref `10.1103/PhysRev.14.247` | OK |
| 67 | Sadler & Mesham, *Phil. Mag.* 24(139):138–149 (1912) | p. 78 early softening | Crossref `10.1080/14786440708637316` | OK |
| 68 | Gray, *Phil. Mag.* 26(154):611–623 (1913) | p. 78 early softening | Crossref `10.1080/14786441308635008` | OK |
| 69 | Florance, *Phil. Mag.* 27(158):225–244 (1914) | p. 78 early softening | Crossref `10.1080/14786440208635084` | OK |
| 70 | Korpel, *Acousto-Optics*, 2e (CRC Press, 1996) | p. 82 photoelastic analogy | CRC Press/ISBN 9780824797713, Optical Science and Engineering 57 | OK |
| 71 | Campion, "Experimental lab report – Compton scattering," TCD (2020) | p. 85 Cs-137 data rows | TCD page listing; `maths.tcd.ie/~rcampion/Labs/Exp_SF_Compton_RC.pdf`; PDF fetch timed out; author "Ruaidhrí" | OK* (data UNVERIFIED) |
| 72 | Knoll, *Radiation Detection and Measurement*, 4e (2010) | p. 85 Tl-208 row | Wiley 4e (2010); Crossref reviews confirm 3e (2000) | OK |
| 73 | Karageorgis & Strauss, *J. Diff. Eq.* 241(1):184–205 (2007) | p. 86 instability theorem | Crossref `10.1016/j.jde.2007.06.006`; arXiv:math/0611559 abstract | OK (partial support) |
| 74 | Jaynes, "Survey of the present status of neoclassical radiation theory" (1973) | p. 91 Compton/laser coverage | Crossref `10.1007/978-1-4684-2034-0_5`, pp. 35–81; OCR text | OK (partial support) |
| 75 | Kimble, Dagenais & Mandel, *PRL* 39:691–695 (1977) | p. 91 photon antibunching | Crossref `10.1103/PhysRevLett.39.691`; MIT PDF abstract | OK |
| 76 | Marshall & Santos, *Found. Phys.* 18(2):185–223 (1988) | p. 91 source-relaxation claim | Crossref `10.1007/BF01882931`; full text inaccessible (Springer 503) | OK (metadata); content UNVERIFIED |
| 77 | Khrennikov, *Found. Phys.* 40:532–563 (2010) | p. 91 PCSFT | **No matching record**; title closely matches FPL 19(4):299–319 (2006) `10.1007/s10702-006-0796-9`; Found. Phys. 40(8):1051–1064 (2010) is a different title; vol. 40 pp. 532–544 and 545–572 are unrelated articles | **NOT FOUND** |
| 78 | Khrennikov (ed.), *Beyond Quantum* (2014) | p. 91 PCSFT | Crossref `10.1201/b15540`; Jenny Stanford/Pan Stanford, 392 pp, edited volume | OK* |
| 79 | Bell, "On the impossible pilot wave," *Found. Phys.* 12:989–999 (1982) | p. 92 Bohm/von Neumann | Crossref `10.1007/BF01889272`; PDF quote verified | OK |
| 80 | Bell, "Are there quantum jumps?" (1987) | p. 92 Bell/Bohm | Crossref `10.1017/CBO9780511564253.005`, pp. 41–52 | OK |
| 81 | Bell, *Speakable and Unspeakable in Quantum Mechanics*, 2e (2004) | p. 92 reprint/quote | Crossref `10.1017/CBO9780511815676` (2004 chapters) | OK |
| 82 | Roberts & Grant, *J. Phys. A* 4(1):55–72 (1971) | p. 97 `δ=1.615` | Crossref `10.1088/0305-4470/4/1/009`; constant used in vortex-ring energy (cond-mat/0009060 eq. 2, ref. [15]) | OK(partial support) |

**Tally (existence/metadata):** 67 OK; 10 OK\*; 2 MISMATCH (`[35]`, `[49]`); 2 NOT FOUND (`[21]`, `[77]`); 1 UNVERIFIED (`[7]`). All 82 are cited; `[29]` appears via the typesetting artifact `[28, α29]` on p. 15.

---

## 4. Load-bearing claim-vs-source verdicts

Legend: **Accurate** = source says what is claimed and supports the point; **Partial** = real source, but overstated/underqualified or only weakly supportive; **Distorted** = source says something materially different or opposite; **Fabricated record** = no matching bibliographic source; **Unverified** = source not retrievable. Severity reflects effect on the paper's argument, not editorial polish.

| ID | Ref(s), page | In-text claim (short quote) | Retrieved source passage / metadata | Verdict | Severity | Supports point? / correction |
|---|---|---|---|---|---|---|
| L-01 | `[3]` p. 7 | "Where did we get that [equation] from? Nowhere..." | FLP III Ch. 16 §16-5: "Where did we get that from? Nowhere. It's not possible to derive it from anything you know. It came out of the mind of Schrödinger..." | Accurate | — | Yes; quotation faithful (minor `[equation]`/`It is` normalization). |
| L-02 | `[4]` p. 7 | "Schrödinger's equation cannot be derived, just as Maxwell's equations [cannot]..." | Purdue ECE 604 Fall 2019 Lect. 38: "Schrodinger equation cannot be derived just as in the case Maxwell's equations. It is a wonderful result of a postulate and a guessing game..." | Accurate | — | Yes; bracketed `[cannot]` is editorial interpolation, acceptable. |
| L-03 | `[5]` p. 7 | "By an admittedly formal analogy, Schrödinger guessed..." | Weinberg QTF I p. 5: "By an admittedly formal analogy, Schrodinger guessed that an electron in the external fields A, φ would be described by a wave function..." | Accurate | — | Yes. |
| L-04 | `[6]` p. 7 | "The Schrödinger equation cannot be derived from first principles..." | Garcia & Damask Ch. 20.2a: exact sentence; next sentence adds "The justification lies in the fact that its predictions agree with the experiment." | Accurate (selective) | Low | Quote truly supports; paper omits the qualification/justification. |
| L-05 | `[9]`,`[10]` p. 11 | "There is no more matter, since the positive electrons no longer have real mass..." | Gutenberg p. 506: "First, there is no more matter, since the positive electrons no longer have real mass, **or at least no constant real mass**. The present principles of our mechanics ... must therefore be modified." | Partial | Low | Quote accurate but ellipsis removes the qualifying clause; `[9]` page range 201–204, `[10]` pages 486–522 are Book III only. |
| L-06 | `[11]` p. 11 | "In 1867, Lord Kelvin had proposed atoms were knotted vortices..." | Crossref: *On Vortex Atoms*, Proc. R. Soc. Edinb. 6:94–105 (1869), read 25 Apr 1867 | Accurate | — | Yes. |
| L-07 | `[12]`,`[13]`,`[65]`,`[66]` pp. 12, 78 | Compton ring electron; "proposing three shapes... rigid shell... flexible shell... thin ring" | Compton 1918 BHL OCR: rigid spherical shell; "perfectly flexible"; "ring of electricity"; 1919 papers `10.1103/PhysRev.14.20`, `10.1103/PhysRev.14.247`; Allen `10.1088/1478-7814/31/1/303` | Accurate | — | Yes; historical account supported. |
| L-08 | `[14]` p.12 | Hobson: "There are no particles in any of this..." / "There is no particle. An electron is its field." | arXiv:1204.4616 PDF: exact quotes; AJP 81:211–223; note published Comment by Nauenberg, AJP 81:708 (2013) | Accurate (contested) | Low | Quote accurate; paper presents contested view as authority without noting published objection. |
| L-09 | `[15]` pp. 12, 77, 91 | "QFT lacks an ontological framework ... as explained by Willis Lamb in [15]"; photoelectric effect | NTRS 19680009569: "classical field falling on quantized atomic electron"; paper is about photoelectric effect without photons, not a QFT-ontology critique as such | Partial | Low | `[15]` supports pp. 77/91; p. 12 attribution is vague/hedged ("though Lamb may have intended something different"). |
| L-10 | `[16]`,`[17]` p. 13 | "Skyrme acknowledged ... 'studied with attention to Kelvin's ideas on vortex atoms' [16, 17]" | Quote is third-person, found in Rañada & Trueba `[17]` p. 200 (per nLab citation); Skyrme's 1961 paper `[16]` is authored by Skyrme and cannot contain this third-person sentence | Partial / misattributed | Low | Cite `[17]` as the secondary source; do not attach the quote to `[16]`. |
| L-11 | `[21]` p. 13 | "Consider a theory with two equally valid interpretations [20, 21]" / interpretation-free status | SEP: *Philosophical Issues in Quantum Theory* by Wayne Myrvold (2016; rev. 2022); no SEP entry by Wüthrich with this title | Fabricated record | Medium | Underlying point generic; replace with Myrvold 2022 or a relevant interpretation source. |
| L-12 | `[22]` p. 13 | Primitive-ontology incompleteness | Crossref `10.1007/s10701-022-00639-w`; Springer: *Found. Phys.* 52, article 120 (2022) | Partial (bib minor) | Low | Content likely relevant; fix pages/article number. |
| L-13 | `[26]` p. 14 | Primitive ontology / epistemology | IJQF 1(**3**):107–122 (2015); ref says 1(2) | Partial (bib minor) | Low | Fix issue number. |
| L-14 | `[32]`,`[33]` p. 17 | "lower bound on electron stability exceeds 10²⁸ years, with zero observed change in mass at the level of one part in 10¹⁸" | Borexino arXiv:1509.01223: "τ > 6.6 10²⁸ yr at 90% C.L."; Huntemann arXiv:1407.4408: `(1/α)(dα/dt) = −0.20(20)×10⁻¹⁶/yr`, `(1/μ)(dμ/dt) = −0.5(1.6)×10⁻¹⁶/yr`, `μ=m_p/m_e` | Distorted | Medium–High | `[32]` supports lifetime (specific decay); `[33]` gives ~`1.6×10⁻¹⁶/yr` for a mass *ratio*, not `10⁻¹⁸` electron-mass constancy. Correct numbers and wording. |
| L-15 | `[35]`,`[36]` p. 23 fn 12 | "attempted measurement of the Zitterbewegung frequency [35, 36], but the result remains somewhat disputed" | `[35]` HAL abstract: "model ... to show compatibility ... with de Broglie hypothesis"; `[36]` arXiv:1409.0888: "observed characteristics ... consistent with ... Dirac's Hamiltonian"; not a critique | Distorted / Partial | Medium | Fix `[35]` authors; cite `[36]` as alternative interpretation, not dispute; add a genuine critique if claiming dispute. |
| L-16 | `[34]` p. 19 | "quasiparticles obey E² = c⊥²p⊥² + c∥²p∥² ... mirrors Planck relation" | Volovik text: spectrum `E² = M²(p) + c⊥²(p×l̂)²`, `M(p)=v_F(p−p_F)`; anisotropic metric speeds `c∥, c⊥` discussed | Partial | Low | Analogy broadly real; formula is simplified/relocated (mass term omitted; `E²` is not the paper's Planck relation). |
| L-17 | `[37]` p. 25 | "a general result for any overall K^μ given an E and ω relation follows—for instance, see [37]" | arXiv:2508.03908: historical/heuristic and four-momentum derivation of de Broglie relation | Partial/weak | Low | Soltau does not establish the general coarse-grained result claimed; a more direct source is needed. |
| L-18 | `[39]` p. 34 | "curiously similar to the nonlocal nonlinear Schrödinger PDE used in quantum optics [39]" | Królikowski et al., *Modulational instability in nonlocal nonlinear Kerr media*, PRE 64:016612 | Accurate | — | Yes; nonlocal NLSE in optics. |
| L-19 | `[41]` pp. 37, 41 | "Following §32 of Landau & Lifshitz [41], the Lagrange density L(...) generates a generalised Euler-Lagrange equation" | L&L Vol. 2 §32 "The energy-momentum tensor": derives field equations (32.2) from action `S=∫Λ dV dt` and energy-momentum tensor | Accurate | — | Yes. |
| L-20 | `[43]` p. 44 | "The operator L_i is derived through the same brute-force method [43] employed for the proof of low-energy nonlinear uniqueness" | Nobel lecture PDF: discusses action/QFT, "various useful phenomenological calculation techniques"; no brute-force uniqueness proof | Distorted / mis-cited | Medium | Remove `[43]` from that sentence (cite the paper's own §10.2); footnote 32 credit to Schwinger is only loose. |
| L-21 | `[44]`,`[45]` p. 45 | AB effect as reason to depend on A is "mistaken—either ... or ontological nonlocality is embraced [45]" | `[45]` arXiv:1502.05716: "the Aharonov-Bohm effect is, in general, nonlocal"; `[44]` is the original 1959 paper | Partial / interpretive | Low | `[45]` supports nonlocality; the "mistaken" dismissal is author's interpretation, not source's claim. |
| L-22 | `[46]` p. 59 | "E = Iω ... linearity remains provided system stays in mode and λ varied only slightly [46]" | L&L *Mechanics* §49.6–49.7: `I = (1/2π)∮p dq` adiabatic invariant; `I` constant under slow parameter variation | Accurate | — | Yes, for adiabatic invariance (paper's "λ varied only slightly" is loose). |
| L-23 | `[47]` p. 60 | "The 'quanta' idea came later, because of Einstein, who decided to postulate that the quantization was happening to the field itself" | Planck 1901 (Wikisource): "Nennen wir einen solchen Teil ein Energieelement ε ... U_N = P·ε"; `h = 6,55·10⁻²⁷ erg·sec`; DOI `10.1002/andp.19013090310` | Distorted | Medium | Planck's paper already has energy elements/h; Einstein's later step is field/light quantization (1905). Reword and cite Einstein 1905. |
| L-24 | `[48]` p. 64 | "phenomenology has analogies in many coupled oscillator systems and macroscopic solitons as well [48]" | Akhmediev et al. 1998: phase locking/periodic soliton evolution in passively mode-locked fiber lasers | Partial/weak | Low | Supports soliton phase-locking in one laser system, not "many coupled oscillator systems"; analogy is illustrative only. |
| L-25 | `[49]`–`[53]` p. 65 | "penetration depth was measured experimentally and determined to match the London equations [49, 50, 51, 52]" | `[52]` abstract: "It is suggested that this result **throws doubt on the phenomenological theory of F. and H. London**, and a new equation for the supercurrent is proposed..."; `[51]` abstract: penetration depth depends on applied field; `[49]` actual title "Properties of superconducting colloids and emulsions"; `[53]` London book | Distorted / contradicted | **Critical** | Decisive: Pippard's 1953 paper is a challenge to London, not a confirmation. Remove claim; distinguish London, Shoenberg (1940), and Pippard (1950–53 nonlocal). |
| L-26 | `[54]`–`[60]` pp. 69–70 | Heisenberg matrix mechanics; de Broglie thesis; Schrödinger papers; equivalence | All DOIs/pages verified in Crossref (`[54]`–`[60]`) | Accurate | — | Yes. |
| L-27 | `[61]` pp. 70, 75 | Dirac 1927 derived transition intensities / Fermi golden rule | DOI `10.1098/rspa.1927.0039`; title "The quantum theory of the emission and absorption of radiation" | Accurate | — | Yes. |
| L-28 | `[62]`,`[63]` p. 74 | "Aharonov and Bohm showed the claim is false through their counter-example in 1961 [62, 63]" | `[62]` abstract: criticizes Δ(E′−E)≳h/Δt conclusion as "erroneous in two respects"; `[63]` is a review chapter, not AB | Partial | Medium | AB 1961 critiques energy-time measurement uncertainty; does not directly give a counter-example to natural line broadening as stated. Recite precisely. |
| L-29 | `[64]` p. 75 | "Without the discretization of the continuum, 'Fermi's golden rule' would not yield a transition rate at all—rather, the equation would produce indefinite Rabi oscillations between states [64]" | Soffer–Weinstein abstract: nonlinear KG equations; "spatially localized and time-periodic solutions ... destroyed ... via slow radiation"; "nonlinear analogue of the Fermi golden rule"; metastable states | Distorted / unsupported | **High** | Source says nonlinear radiation damping/metastability; no Rabi-oscillation result. Replace with a proper QM/continuum source or remove. |
| L-30 | `[67]`–`[69]` p. 78 | Sadler & Mesham, Gray, Florance "had all observed the phenomenon ... very first Compton scattering experiments" | Crossref DOIs/pages verified; AJP historical review (DOI `10.1119/1.1970139`) abstract: "Many of the experimental facts of the Compton effect were well known from the studies of scattering of gamma rays some years before..." | Accurate / Partial | Low | Historical priority is supported in substance; "very first Compton scattering experiments" is anachronistic author framing, not source language. |
| L-31 | `[70]` p. 82 | "analogous to the photoelastic effect in acoustic-optics [70]" | Korpel, *Acousto-Optics*, 2e (1996, CRC Press, Optical Science and Engineering 57), ISBN 9780824797713 | Metadata OK; weak support | Low | Book exists; analogy illustrative, not evidence for the derivation. |
| L-32 | `[71]`,`[72]` p. 85 | Table 1 Cs-137 and Tl-208 data used to extract `ω0`; "independent of ... constants" | `[71]` TCD lab report listing exists; PDF fetch timed out; `[72]` Knoll 4e exists; paper itself says energies "converted into frequencies" | Partial / Unverified | Medium | `[71]` is an undergraduate lab report; data rows could not be verified; conversion uses `h`. Replace with peer-reviewed Compton data; do not claim `ℏ`-independent measurement from these sources. |
| L-33 | `[73]` p. 86 | "Derrick's theorem or that of Karageorgis and Strauss [73] establish that soliton solutions are nonlinearly unstable under certain convexity conditions" | arXiv:math/0611559: steady states of `u_tt − Δu = f(x,u)`, "`f` is convex in `u`"; linear instability with positive eigenfunction implies nonlinear instability | Partial | Low–Medium | The theorem is about steady states of wave/heat eqs. with convex `f`, not generic solitons; Derrick theorem is uncited. Qualify. |
| L-34 | `[74]` p. 91 | "same reasoning covers the Compton effect, stimulated emission, and laser physics [74]" | Jaynes 1973 OCR: discusses laser dynamics, Lamb semiclassical laser theory, stimulated emission; "Compton" appears only as "Compton cutoff frequency" | Partial | Low | Supports laser/stimulated-emission semiclassical discussion; no Compton-effect argument. |
| L-35 | `[75]` p. 91 | "Antibunching of photons [75] is often cited as evidence that semiclassical theory cannot accommodate it" | Kimble et al. abstract: "antibunching is understandable only in terms of a quantized electromagnetic field"; "direct evidence ... for a quantum jump" | Accurate | — | Yes; accurately represents the standard reading. |
| L-36 | `[76]` p. 91 | "temporal gap reflects relaxation of the source, not granularity of the field [76]" | Metadata verified (`10.1007/BF01882931`); full text inaccessible (Springer 503); abstract fragment: local-realistic stochastic optics | Unverified | Medium | Cannot confirm the specific source-relaxation claim; likely a heterodox alternative, not a standard explanation. Retrieve full text. |
| L-37 | `[77]`,`[78]` p. 91 | PCSFT represents quantum systems as classical random fields; reproduces correlations | `[77]` no matching record; `[78]` Khrennikov (ed.) *Beyond Quantum* (2014) real; real precursor: FPL 19(4):299–319 (2006) | `[77]` Fabricated record; `[78]` Accurate | **High** (bib) | Fix `[77]` to real 2006/2010 papers; `[78]` is an edited volume; PCSFT remains a minority framework. |
| L-38 | `[79]`–`[81]` p. 92 | "Bohm's 1952 papers first revealed to Bell the fatal flaw in von Neumann's earlier 'proof' ... 'In 1952 I saw the impossible done' [81]" | Bell 1982 PDF: "But in 1952 I saw the impossible done. It was in papers by David Bohm."; discusses von Neumann assumption; `[79]` pp. 989–999; `[80]` pp. 41–52 | Accurate | — | Yes; quote verified in `[79]`, reprinted in `[81]`. |
| L-39 | `[82]` p. 97 | "the NLSE δ = 1.615 from Bose-Einstein condensates [82] may be substituted" | Crossref `10.1088/0305-4470/4/1/009`, 4(1):55–72; `1.615` appears as vortex-ring energy constant in later literature (cond-mat/0009060 eq. 2, ref. [15] = Roberts & Grant); paper later rejects toy model | Accurate constant / Partial transfer | Low–Medium | Constant is real and traceable; it is not an NLSE "δ" in [82] itself, and the model is rejected at p. 97. |
| L-40 | `[7]` p. 7 | "Bohm, in his Quantum Theory [7], employed Ehrenfest's theorem in reverse—rendering the derivation circular" | No full text retrieved; book metadata unverified | Unverified | Low | Check Bohm 1955 chapter on Schrödinger equation before retaining this historiographical claim. |
| L-41 | `[38]` p. 29 | Collapse/causality arguments "inevitably lead to circular definitions or contradictions [38]" | Thesis exists at U. Lethbridge repository; body inaccessible | Unverified | Low | Retrieve thesis and verify the specific circularity claim. |
| L-42 | `[42]` p. 43 | Recent paper "promising progress" on higher-order/ghost stability | arXiv:2408.16832 abstract: "new method to analytically prove global stability in ghost-ridden dynamical systems"; published Fortschr. Phys. 2025 | Accurate (weak) | Low | Relevant to ghost stability generally; fix incomplete reference. |

**Claim-level tally:** 15 accurate/supportive; 17 partial/weak; 5 distorted/contrary; 2 fabricated bibliographic records; 3 unverified (42 checks).

---

## 5. Top flagged citations (expanded evidence)

### F-01 — `[52]` Pippard (1953): direct contradiction on London equations — **Critical**
- **In-text claim (p. 65, §11.2.2):** "The penetration depth was measured experimentally and determined to match the London equations [49, 50, 51, 52]."
- **Source `[52]` abstract (Proc. R. Soc. A 216:547–568, DOI `10.1098/rspa.1953.0040`):** "The penetration depth, λ, in superconducting tin at 0° K has been found to be capable of variation by the addition of impurity, 3% of indium causing it to be nearly doubled... **It is suggested that this result throws doubt on the phenomenological theory of F. and H. London**, and a new equation for the supercurrent is proposed, in which the current is related to an average of the vector potential over a region around the point considered." `[OBSERVED]`
- **Source `[51]` abstract (DOI `10.1098/rspa.1950.0135`):** "investigate the dependence of the penetration depth in superconducting tin on the strength of the applied field." `[OBSERVED]`
- **Additional defect:** `[49]`'s title is wrong (see F-07).
- **Analysis:** The citation set functions as a consistency check for the paper's London-like derivation, but its central modern paper says the opposite. This is not a minor contextual omission; Pippard's nonlocal kernel is the historical correction to London theory. `[INFERENCE]`
- **Correction:** Either (a) present Pippard 1950/1953 as showing deviations/nonlocal corrections to London and reconcile the model, or (b) restrict the London match claim to `[49]`/`[53]` and cite a proper source for London's local limit. Do not lump `[49]–[52]`.

### F-02 — `[64]` Soffer & Weinstein (1999): wrong mechanism — **High**
- **In-text claim (p. 75, §11.4.8):** "Without the discretization of the continuum, 'Fermi's golden rule' would not yield a transition rate at all—rather, the equation would produce indefinite Rabi oscillations between states [64]."
- **Source abstract (Invent. Math. 136:9–74, DOI `10.1007/s002220050303`; arXiv:chao-dyn/9807003):** "nonlinear Klein-Gordon equations ... spatially localized and time-periodic solutions of the linear problem are destroyed by generic nonlinear Hamiltonian perturbations via slow radiation of energy to infinity. These solutions can therefore be thought of as metastable states... a nonlinear analogue of the Fermi golden rule." `[OBSERVED]`
- **Analysis:** The source's "Fermi golden rule" is an analogue for resonance/decay of nonlinear bound states, not a statement that discretization is required to avoid "indefinite Rabi oscillations." No Rabi-oscillation result appears in the abstract. `[DERIVED]`
- **Correction:** Replace `[64]` with a source that actually establishes the claimed continuum/Fermi-golden-rule or Rabi behavior; otherwise rewrite the sentence to match the resonance-damping result.

### F-03 — `[47]` Planck (1901): "quanta came later" is false — **Medium–High**
- **In-text claim (p. 60, §11.1):** "Planck's original derivation appeared in a paper titled 'On the Theory of the Law of Energy Distribution in the Normal Spectrum' [47]. The 'quanta' idea came later, because of Einstein, who decided to postulate that the quantization was happening to the field itself."
- **Source text (Wikisource of *Ann. Phys.* 309:553–563; DOI `10.1002/andp.19013090310`):** "Nennen wir einen solchen Teil ein Energieelement ε, so ist mithin zu setzen: U_N = P·ε"; "h = 6,55·10⁻²⁷ erg·sec." `[OBSERVED]`
- **Analysis:** Planck's paper already quantizes the energy of material resonators and computes `h`. Einstein's later contribution is light/field quantization (1905), not the "quanta" idea. The paper's sentence is true only if "quanta" is silently narrowed to "field quanta"; as written it is historically distorted. Title translation in text/reference also differs slightly from the standard "On the Law of the Energy Distribution in the Normal Spectrum." `[DERIVED]`
- **Correction:** Say "Planck introduced discrete energy elements for resonators in [47]; Einstein later proposed quantized light/field quanta (cite Einstein 1905)."

### F-04 — `[77]` Khrennikov (2010): no matching record — **High (bibliographic)**
- **In-text claim (p. 91, Appendix A):** PCSFT "formalized that in prequantum classical statistical field theory (PCSFT) [77, 78], where quantum systems represent classical random fields..."
- **Retrieved records:** The entry as printed (*Prequantum classical statistical field theory: Complex representation, Hamilton-Jacobi dynamics and spin*, *Found. Phys.* 40:532–563, 2010) does not appear in Crossref or in the searches performed. The closest real article is *Foundations of Physics Letters* **19(4):299–319 (2006)**, DOI `10.1007/s10702-006-0796-9`, titled *Prequantum Classical Statistical Field Theory: Complex Representation, Hamilton-Schrödinger Equation, and Interpretation of Stationary States* (note: "Schrödinger Equation," not "Hamilton-Jacobi dynamics and spin"; pages 299–319, not 532–563). Khrennikov's *Foundations of Physics* paper in 2010 is **40(8):1051–1064**, DOI `10.1007/s10701-009-9392-8`, titled *Description of Composite Quantum Systems by Means of Classical Random Fields*. A Crossref ISSN `0015-9018` scan of *Found. Phys.* vol. 40 shows **pp. 532–544** = *Classical and Non-relativistic Limits of a Lorentz-Invariant Bohmian Model...* (`10.1007/s10701-010-9413-7`) and **pp. 545–572** = *Charge Conservation, Klein's Paradox...* (`10.1007/s10701-010-9414-6`), so 532–563 spans two unrelated articles and is not a valid page range for one paper. `[OBSERVED]`
- **Correction:** Replace `[77]` with the 2006 FPL paper and/or the 2010 Found. Phys. paper, with correct titles/pages; retain `[78]` for the book. Flag PCSFT as a minority program.

### F-05 — `[21]` SEP citation is not an SEP entry — **Medium**
- **In-text claim (p. 13, §3.6):** "Consider a theory with two equally valid interpretations [20, 21]."
- **SEP page:** `plato.stanford.edu/entries/qt-issues/` is *Philosophical Issues in Quantum Theory*, by **Wayne Myrvold**, "First published Mon Jul 25, 2016; substantive revision Wed Mar 23, 2022." No SEP entry by Christian Wüthrich with the cited title was found; SEP search for Wüthrich returns other entries (quantum gravity, time, gauge theories, etc.). `[OBSERVED]`
- **Correction:** Cite Myrvold's SEP entry (or another directly relevant source) with the correct title/author/edition. The substantive point (two interpretations leaving ontology underdetermined) does not depend on the misattribution.

### F-06 — `[33]` Huntemann et al. (2014): factor-100 and observable mismatch — **Medium–High**
- **In-text claim (p. 17, §5.5):** "with zero observed change in mass at the level of one part in 10¹⁸ [32, 33]."
- **Source abstract (PRL 113:210802; arXiv:1407.4408):** "a least-squares analysis yields (1/α)(dα/dt) = −0.20(20)×10⁻¹⁶/yr and (1/μ)(dμ/dt) = −0.5(1.6)×10⁻¹⁶/yr, confirming a previous limit on dα/dt and providing the most stringent limit on dμ/dt..." where μ = proton-to-electron mass ratio. `[OBSERVED]`
- **Borexino `[32]`:** "τ > 6.6 10²⁸ yr at 90% C.L." for electron decay into neutrino + photon. `[OBSERVED]`
- **Analysis:** The paper's `10⁻¹⁸` is two orders of magnitude tighter than the cited bound, and `[33]` constrains `m_p/m_e`, not electron mass. `[DERIVED]`
- **Correction:** Quote `~1.6×10⁻¹⁶ yr⁻¹` for `d ln(m_p/m_e)/dt`, and describe `[32]` as a mode-specific electron-lifetime bound. Do not attach "electron stability" to a mass-ratio measurement.

### F-07 — `[49]` Shoenberg (1940): wrong title — **Medium**
- **Reference (p. 102):** "D. Shoenberg. The magnetic properties of superconducting colloidal mercury. Proceedings of the Royal Society of London. Series A, 175:49–70, 1940."
- **Actual record (Crossref `10.1098/rspa.1940.0043`):** *Properties of superconducting colloids and emulsions*, Proc. R. Soc. A 175(960):49–70, 28 March 1940. Abstract explicitly cites "theoretical predictions as to the details of this penetration have been made by F. and H. London (1935)." `[OBSERVED]`
- **Note:** The title in the paper appears to blend Shoenberg's 1939 *Nature* letter "Superconducting Colloidal Mercury" and Whitehead's 1956 paper "The magnetic properties of some superconducting mercury colloids" (`10.1098/rspa.1956.0212`).
- **Correction:** Fix title/pages; `[49]` can support an early London penetration comparison, but not the Pippard papers' later claims.

### F-08 — `[35]`/`[36]` Catillon & Bauer: bad author list; `[36]` is not itself a rebuttal — **Medium** (W3 partial)
- **In-text claim (p. 23 fn 12):** "some have also attempted measurement of the Zitterbewegung frequency [35, 36], but the result remains somewhat disputed."
- **`[35]` abstract (HAL in2p3-00311952):** "A model is presented to show the compatibility of our data with the de Broglie hypothesis."
- **`[36]` abstract (arXiv:1409.0888):** "In the present paper, the observed characteristics of this process are shown to be consistent with a free particle quantum mechanical motion described by Dirac's Hamiltonian." It is an alternative theoretical interpretation, not a rebuttal/dispute.
- **Author list:** actual `[35]` authors include `R. G. Kirsch, ... L. Roussel, M. Spighel`; the reference duplicates `N. Catillon` and omits Spighel.
- **Correction:** Fix `[35]` authors; describe `[36]` accurately; cite an actual critique (e.g., arXiv:1403.4580) if retaining "disputed."
- **W3 qualification:** the `[35]` author-list defect is solid; `[36]` is an alternative Dirac-consistent analysis, not a rebuttal. The footnote can also be read as citing both for measurement attempts while “somewhat disputed” is the paper's own broad claim, so treat the “misread dispute” component as partially validated rather than a full false positive.

### F-09 — `[43]` Schwinger (1965): mis-cited for the paper's own proof — **Medium**
- **In-text claim (p. 44, §10.3):** "The operator L_i is derived through the same brute-force method [43] employed for the proof of low-energy nonlinear uniqueness."
- **Nobel lecture text:** discusses action formulations and says strong-interaction QFT "did serve to direct attention toward various useful phenomenological calculation techniques"; contains no brute-force uniqueness proof. `[OBSERVED]`
- **Footnote 32** credits Schwinger with "the original idea behind the phenomenological Lagrangian method"; this is at best a loose historical credit (Schwinger's lecture is not about a "phenomenological Lagrangian method" as such).
- **Correction:** Cite the paper's §10.2 for the method; retain `[43]` only with a carefully worded historical note (or replace with a source on effective/phenomenological Lagrangians).

### F-10 — `[16]`/`[17]` Skyrme quotation is from the secondary source — **Low–Medium**
- **In-text claim (p. 13, §3.5):** "Skyrme acknowledged coming up with the idea while he 'studied with attention to Kelvin's ideas on vortex atoms' [16, 17]."
- **Evidence:** The sentence is a third-person historical statement attributed to Rañada & Trueba 2001, p. 200 (nLab cites it as "Skyrme had studied with attention Kelvin's ideas on vortex atoms. (Ranada-Trueba 01, p. 200)"). Skyrme's own 1961 paper `[16]` cannot contain a third-person statement about himself. `[OBSERVED via nLab citation; full [17] not retrieved]`
- **Correction:** Cite `[17]` as the source of the quotation/paraphrase; keep `[16]` for the model itself.

### F-11 — Missing Compton (1923) primary source, while using 1919 papers and a 2020 student report — **Medium**
- **In-text claims:** p. 12 "before his famous 1923 scattering experiment"; §11.7 pp. 78–85 describes Compton's 1923 experiment and extraction of `ω0` but cites only `[65, 12, 66]` (1918/1919), `[67–69]` (pre-1923), `[71]` (2020 student report), `[72]` (textbook).
- **Missing primary:** A. H. Compton, "A Quantum Theory of the Scattering of X-rays by Light Elements," *Phys. Rev.* 21(5):483–502 (1923), DOI `10.1103/PhysRev.21.483` (APS record retrieved). `[OBSERVED]`
- **Correction:** Cite the 1923 paper and peer-reviewed modern Compton data; the student report `[71]` can be an illustrative exercise, not the primary quantitative basis.

### F-12 — Missing primary sources for other strong claims — **Low–Medium**
- **Derrick's theorem** invoked on pp. 17 and 86 without citing G. H. Derrick, *J. Math. Phys.* 5:1252 (1964), DOI `10.1063/1.1704233` (retrieved OSTI/APS metadata).
- **Landau & Peierls** invoked on p. 74 for line broadening without a citation.
- **CODATA 2022** values used at pp. 85 and 97 without a reference entry.
- **Hestenes** credited in public claim C-17 but has zero mentions in the paper or reference list (confirmed by full-text search). `[OBSERVED]`
- **Correction:** Add primary citations or remove the named claims.

---

## 6. Pattern analysis

1. **Mostly real bibliography, selectively repurposed.** 80/82 references correspond to real works (with `[7]` unverified); `[21]` and `[77]` are the only bibliographic records with no matching source. The dominant failure mode is **context stripping/source laundering**: real, often excellent, sources are cited for claims they do not make or contradict.
   - `[52]` (Pippard) is used to support London, while explicitly doubting London.
   - `[64]` (Soffer–Weinstein) is used for Rabi oscillations, while addressing nonlinear resonance decay.
   - `[47]` (Planck) is used for "quanta came later," while containing energy elements and `h`.
   - `[33]` (Huntemann) is used for `10⁻¹⁸` electron-mass stability, while reporting `~10⁻¹⁶/yr` on `m_p/m_e`.
   - `[36]` (Bauer) is presented as a dispute, while offering a Dirac-consistent alternative.
   - `[54]`–`[60]` are properly used; the classical historical citations are mostly accurate.
2. **Confabulated/conflated bibliographic records.** `[21]` (fake SEP author/title/edition) and `[77]` (title of a 2006 paper + volume/pages of a different 2010 paper) show citation construction without bibliographic lookup. `[49]` (wrong title) and `[35]` (duplicated "N. Catillon", omitted Spighel) look like the same failure mode at smaller scale. `[INFERENCE]` No intent is inferred.
3. **Adjacent fringe/heterodox literature used as authority.** The paper's anti-photon/ontological program relies repeatedly on minority or non-mainstream sources: `[27]` (Annales Fondation Louis de Broglie), `[28]` (Progress in Physics, unindexed), `[29]` (viXra preprint), `[76]` (stochastic optics), `[77]`/`[78]` (PCSFT), plus `[14]` Hobson and `[15]` Lamb–Scully (legitimate but contested/anti-photon). The paper often hedges ("The derivation may lack full justification"; "No claim is made that PCSFT is a valid framework"), but these sources are the sole support for strong claims about spin/topology and photon non-existence. `[INFERENCE]`
4. **Citation padding and uneven density.** The philosophy block `[18]`–`[26]` (nine references) supports a generic two-paragraph ontology criterion; some are directly relevant (`[19]`, `[22]`, `[23]`, `[26]`), but the cluster is dense relative to the argument and includes the fabricated `[21]`. Conversely, the historical/experimental critical points are under-sourced: no Compton 1923, no Derrick 1964, no CODATA, no Landau–Peierls. The four-reference lump `[49]`–`[52]` hides a contradictory source inside a single citation; the four Schrödinger papers `[56]`–`[59]` are justified by the text "series of extremely detailed ... papers." No completely uncited reference was found.
5. **Missing primary sources for strong historical claims.** Beyond F-11/F-12: no Einstein 1905 for light quanta while telling the Planck/Einstein story; no Hestenes despite public C-17; no Landau–Peierls 1931; no source for "Wien used this theorem in 1893" (p. 59); no source for the muonic-hydrogen anomalies (pp. 25, 98); no source for the CODATA comparison. Some claims are qualitative and acceptable without citation; the load-bearing numerical/historical ones are not.
6. **Public-claim alignment.** The public register (`cirnosad-claims.md`) is relevant to citation integrity because the public claims lean on the paper as authority:
   - **C-01/C-02/C-03/C-06/C-07/C-08/C-09 (fine-structure headline):** the paper's Appendix C (p. 97) rejects the toy ring-electron model ("must be rejected as physically impossible on geometric grounds") and notes the `γ=2` value used to get 98.75% is "impossible." The public "history is made / mystery solved" root (`C-01`) is not supported by the final paper's own conclusion; the `[82]` citation for the `1.615` constant does not rehabilitate the rejected fit. `[OBSERVED]`
   - **C-12 (paper launch):** presents the London-equation derivation as established; the paper's experimental check on p. 65 misuses Pippard `[52]`. `[OBSERVED]`
   - **C-17 (Hestenes/Consa lineage):** credits Hestenes and Consa; Consa is cited `[28,29]`, Hestenes is entirely absent from the paper; the paper explicitly puts spin/Dirac out of scope (pp. 5, 89). `[OBSERVED]`
   - **C-19 (Dirac/aether-mesh derivation):** no Dirac-equation derivation and no Hestenes citation; paper says spin/Dirac outside scope. `[OBSERVED]`

---

## 7. Severity summary of citation findings

| Severity | Findings | Examples |
|---|---|---|
| **Critical** | Direct reversal of a load-bearing source on a central experimental validation claim | `[49]`–`[52]` Pippard vs London claim |
| **High** | Major misrepresentation; fabricated bibliographic record; invalid load-bearing fit; historical distortion | `[64]` Soffer–Weinstein; `[77]` Khrennikov record; `[47]` Planck historical distortion (borderline High) |
| **Medium** | Quantitative misstatement; wrong title/author; mis-cited Nobel lecture; misread dispute; fabricated SEP record; unverified key experimental source | `[33]`; `[49]`; `[43]`; `[35]`/`[36]`; `[21]`; `[71]`; `[62]`/`[63]`; missing Compton 1923 |
| **Low** | Minor metadata errors; weak/tangential support; selective quote; quotations from secondary source | `[9]`,`[10]`,`[17]`,`[22]`,`[26]`,`[29]`,`[36]`,`[42]`,`[48]`,`[70]`,`[74]`,`[78]`; `[16]` quote; `[67]`–`[69]` framing |

---

## 8. Coverage gaps and confidence

**Coverage achieved**
- **Existence/metadata:** 82/82 attempted. 80 confirmed against retrieved metadata or primary PDF/OCR; 1 (`[7]`) not directly retrieved; 2 (`[21]`, `[77]`) no matching record found.
- **Content comparison:** 42 claim-level checks covering the load-bearing quotations and technical citations in §§2–5, 7, 10, 11, Appendices A–C, with retrieved passages/abstracts for all but the unverified items.
- **Key verifications:** `[3]`–`[6]` quotes; `[9]`/`[10]` Poincaré; `[11]` Kelvin; `[12]`/`[13]`/`[65]`/`[66]` Compton/Allen; `[14]` Hobson; `[15]` Lamb–Scully; `[16]`/`[17]` Skyrme quote; `[21]` SEP; `[22]`/`[26]`; `[32]`/`[33]`; `[34]` Volovik; `[35]`/`[36]`; `[39]`; `[41]` L&L §32; `[43]` Schwinger; `[44]`/`[45]`; `[46]`; `[47]` Planck; `[49]`–`[52]` Shoenberg/Pippard; `[53]`–`[61]`; `[62]`/`[63]`; `[64]`; `[67]`–`[69]`; `[73]`; `[74]` Jaynes; `[75]` Kimble; `[77]`; `[79]`–`[81]` Bell; `[82]` Roberts–Grant.

**Gaps / inaccessible**
- `[7]` Bohm, *Quantum Theory*: no full text retrieved; existence and "Ehrenfest in reverse" claim `[UNVERIFIED]`.
- `[17]` Rañada & Trueba: full chapter not retrieved; quote location relies on nLab's citation (p. 200); confirmed metadata/pages via Crossref.
- `[38]` Peacock thesis: repository record confirms title/author/year/institution; thesis body not retrieved; content claim `[UNVERIFIED]`.
- `[71]` Campion lab report: URL listed by TCD search but PDF fetch timed out; data rows `[UNVERIFIED]`. The paper itself calls it "publicly available data ... one by a physics student."
- `[76]` Marshall & Santos: Springer 503; only metadata and a short abstract fragment retrieved; specific "source relaxation" claim `[UNVERIFIED]`.
- `[74]` Jaynes: scanned PDF OCR retrieved; OCR quality adequate for presence/absence of topics, but page-level nuance not audited.
- Publisher blocks prevented direct PDF retrieval for Royal Society (`[49]`–`[52]` beyond Crossref abstracts) and APS (`[51]` etc.); Crossref abstracts were sufficient for the decisive contradiction in `[52]`.
- OpenAlex/Semantic Scholar rate-limited; Crossref polite queries were used instead. Some searches (Exa) hit rate limits; fallback web search/Crossref/DOI pages used.

**Confidence**
- **High confidence** in the top findings F-01 (`[52]`), F-02 (`[64]`), F-03 (`[47]`), F-04 (`[77]`), F-05 (`[21]`), F-06 (`[33]`), F-07 (`[49]`), F-08 (`[35]`/`[36]`), F-09 (`[43]`), F-10 (`[16]`/`[17]`), F-11 (Compton 1923): each rests on retrieved abstract/full text or unequivocal bibliographic metadata.
- **Medium confidence** for the overall audit because several full texts could not be retrieved (`[7]`, `[38]`, `[71]`, `[76]`) and because existence verdicts for some books rely on reviews/secondary records rather than direct publisher metadata. None of the missing items would reverse the overall verdict; the decisive load-bearing findings are already grounded in retrieved primary abstracts.
- **What this review cannot determine:** intent (honest error vs. confabulation), whether the author's technical derivations are correct, whether the pseudonymous author's public claims are coordinated with any other account, or whether inaccessible sources would change the verdict on `[76]`/`[71]`. It can state that the citation record as published is unreliable in the specific ways documented.
- **Weakest evidence link:** the `[76]` content comparison (unverified) and `[71]` data rows (unverified). Neither affects the High findings.
- **Next discriminating checks:**
  1. Retrieve Marshall & Santos (1988) full text to test whether it supports the "temporal gap reflects relaxation of the source" claim.
  2. Retrieve Campion (2020) PDF and verify the two Cs-137 rows/uncertainties against Table 1.
  3. Verify `Foundations of Physics` 40 (2010) tables of contents to confirm there is no `40:532–563` Khrennikov article (current search says none).
  4. Read Bohm (1955) chapter on the Schrödinger equation to test the "Ehrenfest in reverse" claim.
  5. Read Peacock (1991) thesis relevant chapter for the collapse/circularity claim.
  6. Obtain Pippard (1953) full text for the exact field/current relation and compare with the paper's eqs. (184)–(189).

---

## 9. Bottom-line recommendation

The paper's citation apparatus is **not reliable enough to support its load-bearing historical and experimental claims**. The bibliography is real in the main, but several of the most consequential citations say the opposite of what the paper attributes to them, two entries appear invented/conflated, and key primary sources are missing. For due diligence or scholarly use:

- **Do not cite** the paper's claims about: London/Pippard experimental confirmation; Fermi golden rule/Rabi behavior; Planck/Einstein "quanta" history; the `10⁻¹⁸` electron-mass stability; the Zitterbewegung "dispute"; the SEP interpretation citation; the Schwinger "brute-force method" attribution; or the Khrennikov PCSFT entry as printed.
- **Re-verify independently** the Compton 1923 experiment and `ω0` extraction; the `1.615` transfer from vortex-ring energetics to the toy ring model; and the fine-structure `α` fit (which the paper itself rejects, pp. 96–97, and which remains the headline in public claims C-01/C-02/C-09).
- **Correct the record** before any public or scholarly reuse: fix `[21]`, `[22]`, `[26]`, `[35]`, `[49]`, `[77]`; rewrite the claims at pp. 17, 19, 44, 60, 65, 74–75, 91; add Compton 1923, Derrick 1964, Einstein 1905, Landau–Peierls 1931, CODATA 2022, and Hestenes (or remove the public C-17 attribution).

---

*Prepared under the CogSecSkills Citation Integrity Review workflow. Evidence labels follow the audit contract: `[OBSERVED]` retrieved passage/metadata; `[DERIVED]` comparison/calculation; `[INFERENCE]` analytic judgment; `[UNVERIFIED]` not retrievable.*
