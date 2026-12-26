# Audit 23 — External X claim inventory: @cirnosad posts not in the BlueSky mirror

**Audit date:** 2026-12-24 (America/Los_Angeles)  
**Target:** Korobochka / @cirnosad external (X) technical claims that are not present in `sources/cirnosad-bsky-posts.jsonl`.  
**Canonical artifact:** `/Volumes/GitVault/Username/docxology/Private/audit-korobochka/`  
**Evidence labels:** `[OBSERVED]` — quote/document text directly captured from the linked source; `[DERIVED]` — arithmetic or logical consequence; `[INFERENCE]` — judgment; `[UNVERIFIED]` — could not be checked or no artifact supplied.

**Scope note.** This audit is artifact-level and claim-level only. It does not infer identity, protected traits, location, or intent. Political, religious and conspiracy content on the account is out of scope except where it is packaged as a technical claim. X post text can be edited or deleted; capture times are archive times, not necessarily X creation times.

---

## Third-wave validation note (`audits/29-redteam-aics-external-validation.md`)

Audit 29 independently rechecked all seven external-X findings. **No whole finding was a false positive.** Corrections that supersede details below:

- `23-EX-01` and `23-EX-02` remain **Major / Validated** (with NIST IR 8547 and OpenSSL/ML-KEM clarifications).
- `23-EX-03` is **Partially validated, Medium**: the Cryptography Incident Review Group is real and independent (21 cryptographers; 30 Nov 2026 statement); RDAP shows `cirg.org` registered 2022-06-06 and transferred 2026-11-23. “Registered 4 years ago” is literally true but misleading; “set up by Anthropic” and “factorised composites to break RSA” are false/unsupported. Anthropic’s result was asymptotic quantum cryptanalysis of structured module lattices (ML-KEM/ML-DSA), not classical RSA factoring.
- `23-EX-04`/`05` remain **Medium**; `23-EX-06`/`07` normalize to **Minor** (EX-07 partial: Hameroff did extend Orch-OR to glia).
- No genuine crypto claims were found in the 4,199-post mirror feed; the crypto claims are external-only.
- Audit 29 adds `W3-AI-01`–`05` (2 Medium, 3 Minor); see `VALIDATED_ISSUE_REGISTER.md`.

---

## 0. Sources, method, and access limits

### 0.1 Mirror baseline

`sources/cirnosad-bsky-posts.jsonl` contains **4,199 posts** from the permissioned BlueSky republication account. `[OBSERVED]` Its capture range is:

- earliest `createdAt`: `2024-09-01T03:11:57.889609+00:00`
- latest `createdAt`: `2026-12-13T06:25:01.656Z`

The mirror is **selective**, not a complete X timeline (the X profile reports ~328K tweets on the accessible Nitter profile), so “not in the mirror” is a statement about this capture only, not proof that a post does not exist. The mirror also bulk-reposted older threads in September–October 2024, so many 2022–2024 threads *are* present even though they predate the capture window.

### 0.2 External sources actually checked

| Key | Source | Coverage / access | Use in this audit |
|---|---|---|---|
| TR-user | https://threadreaderapp.com/user/cirnosad | 21 indexed threads on the user page (Jun 2025–Dec 2026) plus older threads found by search | Thread unrolling and dated copies |
| TR-1995 | https://threadreaderapp.com/thread/1995011430429724895.html | 6 tweets, 30 Nov 2025 | “Photons do not exist” thread |
| TR-2001 | https://threadreaderapp.com/thread/2001897790176460855.html | 4 tweets, 19 Dec 2025 | Fine-structure thread |
| GH-archive | https://github.com/cirnosad-threads/threads | 104 Thread Reader PDF exports (threads/), 2022–2026 | Pre-mirror technical threads; provenance of status IDs |
| Nitter/teapawt | https://nitter.gq/cirnosad (mirrors at teapawt.net, teapawt.org, teapawt.org; same teapawt engine) | Profile pages accessible; ~1,370 unique posts captured for 25 Nov–25 Dec 2026 | Post-capture and late-Nov 2026 claims; status verification |
| reSee.it | https://resee.it/tweet/... | Search results for @cirnosad subjects; search hit list | Archive of fine-structure root and other threads |
| TruthArchive | https://trutharchive.ai/feed/cirnosad | Feed/search results for @cirnosad | Duplicate archive of fine-structure root; other threads |
| Substack | https://cirno.substack.com/ | `api/v1/archive` shows only 2 posts, both 2022 | No technical content located |
| X / FxTwitter | https://x.com/cirnosad/status/... | X timeline login-walled; selected status metadata via FxTwitter/nitter | Citation targets only |

**Access limits.** `[OBSERVED]` The X timeline is login-walled from this environment. Nitter search endpoints returned HTTP 403; only profile pagination and individual status pages were usable. Thread Reader exposes only a subset of threads. reSee.it and TruthArchive index selected/archived posts; their coverage is not exhaustive. Therefore, the inventory below is **complete for the clusters checked and for the 25 Nov–25 Dec 2026 nitter sample**, but not exhaustive for the account’s 328K posts. The account’s full reply/quote graph and X edit history remain `[UNVERIFIED]`.

### 0.3 Attribution

Every external post quoted below was verified as @cirnosad by one or more of: the Thread Reader profile/handle and status URL; the Nitter profile handle; or the GitHub archive PDF header (which carries `Korobochka (@cirnosad)` and the original `cirnosad/status/<id>` URL). No quote is attributed to @cirnosad on the basis of a search snippet alone.

---

## 1. Bottom line

| Result | Count | Notes |
|---|---:|---|
| External technical clusters checked | 15 | Threads and posts across physics, cryptography, AI/ML, geophysics, weapons/engineering |
| Present in BlueSky mirror (duplicates) | 10 | PHYS001–003, Psychophysics, EMP, Sound of Nukes, Bunker Busters/MOP, Pyramid thread, AI101, Fine Structure |
| **Genuinely additional to the mirror capture** | **5** | Photons thread (Nov 2025), RSA/sntrup crypto (Nov 2026), crypto-incident speculation (Nov 2026), Dec 2026 AI/ML claims, Sahara geophysics (Jul 2024) |
| New substantive findings (EX) | 7 | 2 High, 3 Medium, 2 Low |

**Headline:** The most substantive missed physics cluster is the **30 Nov 2025 “Photons do not exist” thread** (`1995011430429724895`). It is absent from the BlueSky capture, is externally indexed by Thread Reader and Nitter, and directly states the anti-photon / “QM = classical mechanics” thesis that later appears in weaker form in Appendix A of *Relativistic Soliton Mechanics*. Its central derivation (“E=hf drops out of Lorentz invariance” from SO(3)) is not supported; Lamb’s “Anti-photon” is a terminological critique, not evidence against field quantization; and Millikan’s 1916 position is misrepresented.

The most actionable missed engineering/security cluster is the **29–30 Nov 2026 RSA/sntrup advice**, which gives technically wrong migration advice (RSA 2048→4096 as a response to a claimed factoring/quantum threat, and “OpenSSL → sntrup761”), then partially retracts it. The post-capture **December 2026 AI/ML claims** (50,000× / 1,000× smaller models, 64 KB Othello >2800 Elo, “Transformer is obsolete”) are extraordinary, internally inconsistent in places, and supplied without artifacts, so they are classified `[UNVERIFIED]`.

The external fine-structure thread (`2001897790176460855`, 19 Dec 2025) **confirms** the mirror capture rather than adding a claim. reSee.it and TruthArchive independently archive the same 17 Dec 2025 root text. The numerical audit of that cluster is unchanged from `audits/05-cirnosad-technical-claims.md` (8/e^7 = 0.0315% relative error; implicit equation has α on both sides and a fitted core constant).

---

## 2. Inventory of technical claim clusters

Dates are X/UTC dates where known; mirror-capture timestamps are the BlueSky mirror’s `createdAt`. “Mirror?” = exact phrase/status content found in `sources/cirnosad-bsky-posts.jsonl`.

| ID | Cluster | Date / status URL | Minimum exact quote | Mirror? | Classification |
|---|---|---|---|---|---|
| **T-01** | **Photons / E=hf / QM=classical** | 2025-11-30, 06:06 UTC; https://x.com/cirnosad/status/1995011430429724895 (thread: TR-1995) | “Photons do not exist. Only the field exists.” … “It's not a property of the field, it's a boundary condition on the genesis of an electron-positron pair.” … “Then E=hf drops out of Lorentz invariance” | **No** — searches for the phrases and status content return 0 in mirror | **NEW** |
| **T-02** | **Fine structure 0.03% / implicit equation** | 2025-12-17 root 2001336739877830780; 2025-12-19 thread https://x.com/cirnosad/status/2001897790176460855 | “Fine structure constant. How strange. Accurate to 0.03%.” … “ln(8R/a) is in the toroid inductance formula. If you identify R/a=1/alpha…” | **Yes** — B-3makfbtv2ns2c etc., 2025-12-22 04:25:03; also 8/e^7 posts 2025-12-22 04:32:16 | Duplicate |
| **T-03** | **RSA / sntrup761 migration advice** | 2026-11-29, 20:55 UTC; https://x.com/cirnosad/status/2127144336290979994 | “If you have any 2048-bit RSA keys, switch to 4096-bits for now. If you use OpenSSL, switch to sntrup761. ECC/DSA is likely not an escape hatch.” Follow-up 2127486739753411063: “Hold on this advice, don't switch yet. It may have been their target (sntrup761).” | **No** — 29 Nov 2026 is inside the mirror’s date range; this is a selective-capture omission | **NEW** |
| **T-04** | **Crypto-incident speculation** | 2026-11-29; https://x.com/cirnosad/status/2127045988082925797; 2127042027603034565 | “Most likely they've figured out how to factorise large composite numbers fast enough to break RSA.” … “Public-private key cryptography has been broken since its inception because it relies on an authentication method that requires a central trust.” | **No** — same in-range omission | **NEW** |
| **T-05** | **AI model compression/benchmarks** | 2026-12-19 to 2026-12-24; e.g. https://x.com/cirnosad/status/2134248863573917890, 2135400430343762151, 2135893565335306356, 2136043598499971239 | “I just trained a model Tabula Rasa in 170 seconds … It is 50,000x smaller than the published state of the art” … “62KB model destroys 60MB SotA published models” … “64 kilobytes, trained in under 20 minutes … beat Egaroucid Level 20 … Elo … above 2800” | **No** — post-capture | **NEW** |
| **T-06** | **“Transformer is obsolete” / Lagrangian derivation / positional encoding** | 2026-12-24; https://x.com/cirnosad/status/2136115233475465623; 2136113304389255449; 2136011971782947243; 2135959654081655033 | “Nope, the Transformer is obsolete.” … “I had Neon derive the transformer … from a Lagrangian modeling the human brain” … “I'll write up a formal proof of LLG <=> Transformer* soon.” | **No** — post-capture | **NEW** |
| **T-07** | **Sahara / crust / gravity geophysics** | 2024-07-10; https://x.com/cirnosad/status/1811159140934569999 (GH PDF `threads/cirnosad-whats-beneath-the-sahara.pdf`) | “What if our model of gravitation is wrong … and it is actually a higher order electromagnetic dipole effect…” … “instead of spinning 366.24 a year, it would spin 2 times a year, a 183x factor reduction in rotation.” | **No** — pre-mirror, not bulk-reposted | **NEW** |
| **T-08** | **PHYS001–003: atomic/fission/bomb design** | 2023-05-18/20/23; statuses 1659183755406491651, 1659806111296536576, 1661129221933264897 | “PHYS001: Basics of atomic physics and fission.” / “PHYS002: Bomb design…” / “PHYS003: Fission bomb design & history” | **Yes** — mirror reposts: 3l3bnjhyely2q, 3l3br47kmik2f, 3l4flgtqkub2n (3–18 Sep 2024) | Duplicate |
| **T-09** | **Psychophysics / explosion scales** | 2024-03-04; status 1764649127231820278 | “Psychophysics … the power law and our logarithmic senses…” | **Yes** — mirror 3l3ktd62xnd27, 2024-09-07 | Duplicate |
| **T-10** | **Nuclear EMP attack on Iran (F-35 rumor)** | 2024-04-20; status 1781812643680104514 | “Pepe Escobar has spread a rumour … A nuclear EMP attack … using, reportedly, a single F-35. Is this true? No.” | **Yes** — mirror 3l7nymui7vx2p, 2024-10-29 | Duplicate |
| **T-11** | **Sound of nuclear weapons** | 2024-09-22; status 1837846363448791470 | “What do nuclear weapons SOUND like? … a gunshot … followed by a turbulent roar.” | **Yes** — mirror 3l4s4xvtdot2j, 2024-09-23 | Duplicate |
| **T-12** | **Bunker Busters / GBU-57 MOP** | 2025-06-21; status 1936496224192139606 | “The MOP's pitiful warhead package never made any sense -- but would make perfect sense if it was nuclear…” | **Yes** — mirror 3ls5clg33v22b etc., 2025-06-21 | Duplicate |
| **T-13** | **Pyramid / Moon / Sun geometry** | 2025-08-11; status 2087163251260002782 | “The Revelation of the Pyramid, the Moon, the Earth and the Sun” … “the royal cubit … is exactly Pi/6 meters.” | **Yes** — mirror 3mstxgylcyc2x etc., captured 2026-08-12 | Duplicate |
| **T-14** | **9/11 Pentagon penetration engineering** | 2026-09-19; status 2101307193794380075 | “Penetration Depth … 64 meters … 138mm of limestone … 1680mm of bricks” | **Yes** — mirror 3mvuxz54tr322 etc., 2026-09-19 | Duplicate |
| **T-15** | **Complex systems / Ukraine infrastructure** | 2023-02-09/10 and 2023-06-15; statuses 1623669364754096128, 1624167241800634368, 1669153880524062721 | “Complex systems exhibit multiple attributes some of which are in contradiction…” | No; not in mirror | Non-quantitative / not a physics claim; recorded for completeness |

**Duplicate verification detail.** For each “Yes” row, an exact-phrase search of the mirror produced the matching mirror post(s); for T-02 the external thread has four tweets while the mirror has the thread plus additional replies (e.g. the 8/e^7 follow-up), confirming that external indexes are a subset of the mirror in this case.

---

## 3. New-vs-duplicate determination and mirror coverage

### 3.1 What is genuinely additional

1. **T-01 / EX-01 — “Photons do not exist” (30 Nov 2025).** Six posts; status IDs `1995011430429724895`, `1995011953815855527`, `1995012213547896947`, `1995012956543737890`, `1995013051570114615`, `1995013148018184389`. `[OBSERVED]` Neither the exact phrases (“Photons do not exist”, “Only the field exists”, “Millikan”, “electron-positron pair”, “SO(3)”) nor the status content appears anywhere in the mirror capture. The capture window includes this date, so this is a genuine mirror omission, not a date-boundary artefact.
2. **T-03 / EX-02 — RSA/sntrup advice (29 Nov 2026).** `[OBSERVED]` The mirror ends 13 Dec 2026, but the mirror does contain late-November 2026 posts for other topics; “2048”, “sntrup”, “OpenSSL”, “RSA keys” produce no matching post. The nitter status page and the follow-up confirm the post and its partial retraction.
3. **T-04 / EX-03 — Crypto-incident speculation (29 Nov 2026).** Same date and same gap; quoted in context above.
4. **T-05/T-06 / EX-04, EX-05 — December 2026 AI/ML claims.** These are fully post-capture; “Transformer is obsolete”, “50,000x”, “1.51M”, “WDDM”, “Loxo-Rel” return 0 matches in the mirror.
5. **T-07 / EX-06 — Sahara/geophysics thread (10 Jul 2024).** `[OBSERVED]` The mirror has no “crust can speed”, “tidal lock”, “183x”, “whale skeleton” or thread content. Pre-mirror and not bulk-reposted.

### 3.2 External copies that confirm the mirror (not new claims)

- **T-02, fine structure:** Thread Reader thread `2001897790176460855` (19 Dec 2025) gives the exact text of mirror posts B-3makfbtv2ns2c / B-3makfbxe4ek2c / B-3makfbzvzhk2c / B-3makfbzw2gs2c (mirrored 22 Dec 2025 04:25 UTC). reSee.it and TruthArchive host the 17 Dec 2025 root status `2001336739877830780` with the same “History is made…” text. `[OBSERVED]` The external indexes therefore **confirm** the mirror capture, including the “0.03%” claim and the admission of defeat.
- **T-08–T-14:** The GitHub archive PDFs carry original status IDs and dates (2023–2026), and the same text appears in the mirror reposts. These do not add claims; they improve provenance for the mirror’s older posts.
- **T-15:** Thread Reader 2023 threads are not technical physics/math claims and are not in the mirror; recorded but not scored.

### 3.3 Mirror capture timing vs X dates

The mirror `createdAt` timestamps are capture/repost times, not X timestamps. Examples: fine-structure X thread 19 Dec 2025 → mirror 22 Dec 2025; AI101 X post 12 Dec 2026 23:03 UTC → mirror 13 Dec 2026 01:55 UTC; pyramid X thread 11 Aug 2025 → mirror 12 Aug 2026. `[OBSERVED]` I use X dates for claim dating and mirror timestamps only for presence checks.

---

## 4. Itemized audit findings (EX-01 … EX-07)

### EX-01 — “Photons do not exist”; E=hf allegedly follows from Lorentz invariance — **High**

**Claim source.** T-01; 30 Nov 2025; https://x.com/cirnosad/status/1995011430429724895 (Thread Reader: https://threadreaderapp.com/thread/1995011430429724895.html). `[OBSERVED]`

**Exact excerpts.**
> “Photons do not exist. Only the field exists. Einstein with his ret\*rded idea has held back physics for more than a century. Even Robert Millikan, who measured the photoelectric effect's frequency dependence, told him to let go of the idea.”

> “It's not a property of the field, it's a boundary condition on the genesis of an electron-positron pair.”

> “... electrons are NOT point-like particles but also a kind of electromagnetic mode/structure arising because of non-linearity. ... we can make use of symmetries in SO(3) to put a bound on the # of waves (or frequency) within it at rest! Then E=hf drops out of Lorentz invariance, lol.”

> “BTW, this was the last piece needed to make Quantum Mechanics = Classical Mechanics.”

**Audit.**
1. `[OBSERVED]` The thread's cited support for “anti-photon” is (a) NTRS record 19680009569 and (b) a catbox copy of W. E. Lamb, “Anti-photon”, *Applied Physics B* **60**, 77–84 (1995), DOI `10.1007/BF01135846`. Lamb's abstract states that in his view “there is no such thing as a photon”, but the paper is a **terminological/conceptual critique** of the word “photon” and localization language, not a disproof of the quantized electromagnetic field. `[OBSERVED]` The same thread's own link resolves to the 1995 Lamb article; the NTRS link is a separate 1968 NASA record and was not read in full (access/extraction limit).
2. `[OBSERVED]` Millikan's 1916 *Physical Review* paper says the “semi-corpuscular theory by which Einstein arrived at his equation seems at present to be wholly untenable” (p. 383), but his PNAS 1916 report states: “the longer I have worked and the more completely I have eliminated sources of error the better has the equation been found to predict the observed results”; and he called the data “the most direct and most tangible evidence which we yet have for the actual physical reality of Planck's h.” `[INFERENCE]` The post's “told him to let go of the idea” is an overstatement: Millikan rejected the light-quantum *interpretation* while confirming the equation and h. It does not support the claim that photons are unphysical.
3. `[DERIVED]` Lorentz invariance alone contains no dimensionful scale and therefore cannot fix an action quantum h. An “SO(3) bound on the number of waves” does not produce E=hf; one must introduce a quantum of action or a calibration E/ω = constant. The paper itself does exactly this (χ ≡ E₀/ω₀, then χ=ℏ by experiment; audit 05 §5.4). `[OBSERVED]` Thus the thread's “drops out of Lorentz invariance” is not a derivation; it is a relabelling of an experimentally fixed constant.
4. `[OBSERVED]` The same thread claims “Quantum Mechanics = Classical Mechanics” and “Planck's fudge factor makes sense”. The final paper subsequently limits itself to a spinless reconstruction up to 1928/1928 and states it did not derive Dirac, spin, gravity, or a soliton solution (audit 05 C-05, C-19; paper pp. 86, 89–90). `[DERIVED]` The 30 Nov 2025 claim is therefore inconsistent with the author's later, more limited artifact.
5. `[OBSERVED]` Standard quantum optics and QED treat the EM field as a quantized field whose excitations are photons; “only field exists” is compatible with a field ontology in QFT, but it does **not** imply the classical Maxwell field suffices. Strong evidence for non-classical light includes photon antibunching (Kimble, Dagenais & Mandel, *Phys. Rev. Lett.* **39**, 691 (1977)), loophole-free Bell tests with photons (Shalm et al., *PRL* **115**, 250402 (2015)) and electron spins (Hensen et al., *Nature* **526**, 682 (2015)); these are already listed in audit 05's source key.

**Verdict.** Quote accuracy: **accurate** to the captured thread. Truth: **unsupported / contradicted** — the anti-photon claim, the SO(3) derivation, and “QM = classical mechanics” are not established; the Lamb and Millikan citations are selectively used.

**Correction.** Describe the EM field as a quantized field; photons are its Fock-state quanta (not necessarily localized point particles). Classical EM alone cannot reproduce Planck's law, the photoelectric slope, Compton shift, or photon-antibunching statistics. Lamb's paper is a caution about terminology; Millikan verified E=hν and h.

---

### EX-02 — RSA 2048→4096 and “OpenSSL → sntrup761” migration advice — **High**

**Claim source.** T-03; 29 Nov 2026 20:55 UTC; https://x.com/cirnosad/status/2127144336290979994 (Nitter: https://nitter.gq/cirnosad/status/2127144336290979994). `[OBSERVED]`

**Exact excerpt.**
> “If you have any 2048-bit RSA keys, switch to 4096-bits for now. If you use OpenSSL, switch to sntrup761. ECC/DSA is likely not an escape hatch.”

Follow-up, 2127486739753411063 (30 Nov 2026):
> “Hold on this advice, don't switch yet. It may have been their target (sntrup761).”

**Audit.**
1. `[OBSERVED]` NIST SP 800-57 Part 1 Rev. 5, Table 2/4: RSA-2048 is a 112-bit classical security strength, acceptable for applying protection through 2030 and disallowed for new protection from 2031; RSA-3072 is the 128-bit target. RSA-4096 is ~150 bits (not in NIST's table). `[DERIVED]` Switching 2048→4096 raises classical factoring cost but is **not** a response to a hypothetical Shor-capable quantum computer; RSA-4096 would be broken by Shor as well.
2. `[OBSERVED]` OpenSSH has shipped hybrid post-quantum key exchange since 8.9/9.0 (`sntrup761x25519-sha512`), then made `mlkem768x25519-sha256` the default in 10.0 (Apr 2025). OpenSSL 3.5+ implements ML-KEM and hybrid TLS groups (`X25519MLKEM768`, `SecP256r1MLKEM768`, `SecP384r1MLKEM1024`), not sntrup761. `[INFERENCE]` “If you use OpenSSL, switch to sntrup761” conflates SSH key exchange with the TLS/crypto library and names an algorithm not present in OpenSSL's standard TLS group list; a forced “switch” would fail or fall back to classical algorithms.
3. `[DERIVED]` sntrup761 is a **KEM**, not a signature scheme. It protects key establishment only; it does nothing for RSA/ECDSA certificate or code-signing authentication. If the concern is a quantum adversary, the relevant migration is a hybrid KEM for key exchange **plus** a post-quantum signature (ML-DSA or SLH-DSA) for authentication; RSA-4096 does not substitute for either.
4. `[OBSERVED]` The author's own follow-up (“Hold on … don't switch yet”) partially retracts the advice and states the target may have been sntrup761. No evidence for a sntrup761 break was supplied. `[OBSERVED]` Adjacent posts claim an Anthropic-linked “Cryptography Incident Review Group” domain was registered four years earlier and that “most likely they've figured out how to factorise large composite numbers fast enough to break RSA” (2127045988082925797). `[UNVERIFIED]` That incident/factoring claim was not corroborated by any primary source located in this audit.

**Verdict.** Quote accuracy: **accurate**. Truth: **incorrect/misleading** as migration advice; partly retracted by the author.

**Correction.** Follow NIST SP 800-57 / SP 800-131A and OpenSSH/OpenSSL documentation: move RSA-2048 to 3072/4096 for classical hygiene, but for post-quantum threat models use standardized ML-KEM hybrids for key establishment and ML-DSA/SLH-DSA for signatures. Do not replace RSA with sntrup761 in OpenSSL; sntrup761 is not an OpenSSL TLS group. Treat the “RSA broken” rumor as unverified until a public cryptanalytic result exists.

---

### EX-03 — “Public-key cryptography broken since inception / Stuxnet” and factorization speculation — **Medium**

**Claim source.** T-04; 29 Nov 2026; https://x.com/cirnosad/status/2127042027603034565 and https://x.com/cirnosad/status/2127045988082925797. `[OBSERVED]`

**Exact excerpts.**
> “Public-private key cryptography has been broken since its inception because it relies on an authentication method that requires a central trust. This central trust was the failure mode that enabled the Stuxnet attack on Iran.”

> “Spoiler: They registered the website for the ‘Cryptography Incident Review Group’ 4 years ago.. The entire thing was set up by Anthropic … Most likely they've figured out how to factorise large composite numbers fast enough to break RSA.”

**Audit.**
1. `[DERIVED]` Public-key cryptography provides confidentiality/integrity without a shared secret; it does rely on certificates and trust anchors for authentication (PKI), which is a different claim from “broken since inception.” Trust-anchor compromise is a governance/operational failure, not a mathematical break.
2. `[OBSERVED]` Stuxnet used stolen/compromised code-signing keys and supply-chain insertion (Windows driver signing, Siemens PLCs), not a cryptanalytic attack on RSA or ECC. `[INFERENCE]` Citing Stuxnet as proof that public-key cryptography is mathematically broken conflates signing-certificate compromise with algorithmic security.
3. `[UNVERIFIED]` The claim about an Anthropic “Cryptography Incident Review Group” and a four-year-old domain was not confirmed by a primary registration record or an Anthropic source in the sources searched. No public factorization of an RSA challenge or standardized RSA parameter was located.
4. `[DERIVED]` Even a hypothetical classical factoring breakthrough would have to be characterized by a paper and key-size impact; the post supplies neither. A “likely” attribution is speculation.

**Verdict.** Quote accuracy: **accurate**. Truth: **unsupported / conflated**.

**Correction.** Separate PKI/endpoint compromise from mathematical cryptography. A trust-anchor compromise does not break RSA; Stuxnet is a supply-chain case. Claims about a factoring breakthrough require a published result and independent reproduction.

---

### EX-04 — AI model-compression and benchmark claims (Dec 2026) — **Medium**

**Claim source.** T-05; 19–24 Dec 2026. `[OBSERVED]` Representative URLs:

- https://x.com/cirnosad/status/2134248863573917890 (19 Dec 2026): “I just trained a model Tabula Rasa in 170 seconds … It is 50,000x smaller than the published state of the art, and smashes it so badly that it cannot even win once.”
- https://x.com/cirnosad/status/2134250176672079923 (19 Dec 2026): “62KB model destroys 60MB SotA published models.”
- https://x.com/cirnosad/status/2135400430343762151 (22 Dec 2026): “Othello … 64 kilobytes … beat Egaroucid Level 20 … Elo … above 2800 … under 20 minutes on an RTX4090.”
- https://x.com/cirnosad/status/2135893565335306356 (24 Dec 2026): “220 seconds … 1.51M parameter model + 8MB side thing I can't mention right now.”
- https://x.com/cirnosad/status/2136043598499971239 (24 Dec 2026): “128KB Chess player that has an Elo of 2380 after just 17 minutes of training.”

**Audit.**
1. `[DERIVED]` The numbers are not on a single consistent baseline. 60 MB / 62 KB ≈ **991×** (decimal: 60,000/62 ≈ 968×), i.e. ~1,000×, not 50,000×. “50,000× smaller” would require a ~3.1 GB baseline for a 62 KB model. The 17 Dec 2026 post says “1000x smaller … 100x faster … 10x better” (product ~10⁶×); the 19 Dec post says 50,000×; the 24 Dec post says “1.51M parameter + 8MB side.” `[INFERENCE]` These are different baselines/claims presented without a definition of “SotA.”
2. `[UNVERIFIED]` No model weights, code, dataset, training logs, evaluation harness, or independent reproduction were linked in the captured posts. The claims about beating Egaroucid Level 20 (>2800 Elo) with a 64 KB model in 20 minutes and a 128 KB chess model at Elo 2380 in 17 minutes are extraordinary and were not reproducible from the supplied material.
3. `[OBSERVED]` The account itself repeatedly flags the work as “an experiment,” says “I cannot share the details,” and describes the “8MB side thing I can't mention.” `[INFERENCE]` This is a priority claim, not a verifiable benchmark; it should be treated as `[UNVERIFIED]`, not as an established result.
4. `[DERIVED]` Othello Elo is not directly comparable to human/engine Elo without a named rating pool and opponent set; “above 2800” is not meaningful without the pool. A 64 KB model can be a tiny game-specific evaluator, which would not generalize to LLMs or to “Transformer obsolete.”

**Verdict.** Quote accuracy: **accurate** to captured Nitter/Thread Reader. Truth: **unsubstantiated**; internal arithmetic inconsistency in the compression ratio baselines.

**Correction.** Publish weights/code and a reproducible benchmark with fixed baselines and wall-clock/training-compute accounting. Distinguish parameter count, file size (weights vs code vs side data), and compute. Do not label a specialized small model as “50,000× smaller than SotA” without naming the baseline.

---

### EX-05 — “Transformer is obsolete” / “LLG <=> Transformer” / Lagrangian transformer derivation — **Medium**

**Claim source.** T-06; 24 Dec 2026. `[OBSERVED]`

- https://x.com/cirnosad/status/2136011971782947243: “Nope, the Transformer is obsolete. When all the oomfs are ready we'll announce what will come next.”
- https://x.com/cirnosad/status/2136113304389255449: “I had Neon derive the transformer from ‘Attention is all you need’ from a Lagrangian modeling the human brain by rejecting the Copenhagen dogma.”
- https://x.com/cirnosad/status/2135959654081655033: “I'll write up a formal proof of LLG <=> Transformer* soon.”
- https://x.com/cirnosad/status/2136115233475465623: “I'm pre-announcing an alternative ‘positional encoding’ … I cannot share the details of, for the purpose of priority.”
- https://x.com/cirnosad/status/2136274366329708606: “Yann LeCunn is using the same symplectic geometry methodology as I am (Lagrangians rather than cost functions)…”

**Audit.**
1. `[UNVERIFIED]` No derivation, proof, code, or model is provided. “LLG” is not defined in the captured post; “Transformer*” is not defined; “formal proof” is promised, not supplied.
2. `[INFERENCE]` The assertion that a Lagrangian formulation “derives the transformer” is a strong mathematical claim; it needs a precise map from a Lagrangian/energy functional to self-attention, positional encoding, and training dynamics, plus empirical demonstration. A derivation-by-LLM inside a private context is not a proof.
3. `[OBSERVED]` The LeCun/JEPA comparison is not supported by the quoted post: LeCun's JEPA line uses predictive world models and energy-based objectives; calling it “the same methodology” as a brain Lagrangian is an analogy, not a technical identification.
4. `[UNVERIFIED]` “Transformer is obsolete” is a claim about an architecture; the successes described elsewhere are for small game-specific models, not a replacement of transformers for language. The author elsewhere says “I don't want to bother with LLMs because I have something better” (23 Dec 2026), which is a preference, not evidence.

**Verdict.** Quote accuracy: **accurate**. Truth: **unsupported** (promissory; no artifact).

**Correction.** Provide the derivation/proof, define symbols, and report a controlled comparison against transformer baselines. Until then, treat as a priority announcement.

---

### EX-06 — Sahara / crust / gravity geophysics thread — **Medium-Low**

**Claim source.** T-07; 10 Jul 2024; https://x.com/cirnosad/status/1811159140934569999; archived PDF: https://github.com/cirnosad-threads/threads/blob/main/threads/cirnosad-whats-beneath-the-sahara.pdf. `[OBSERVED]`

**Exact excerpts.**
> “What if our model of gravitation is wrong (hint: it is) and it is actually a higher order electromagnetic dipole effect, which would explain ‘tidal locking’ and stable orbits better?”

> “… instead of spinning 366.24 a year, it would spin 2 times a year, a 183x factor reduction in rotation.”

> “BTW the composition of desert sand and ocean sand is exactly the same. So they had to make up a different ‘mechanism’ in which the sands were created lol.”

**Audit.**
1. `[DERIVED]` 366.24 / 2 = 183.12, so the arithmetic of the ratio is correct. `[INFERENCE]` The physical model is not: tidal locking of the crust to the Sun would yield one solar day per year (roughly one rotation per orbit relative to the Sun), not two; and the ocean's angular momentum is negligible compared with the solid Earth's. “Crust decoupling from mantle” is not a supported mechanism for a 183× spin reduction.
2. `[DERIVED]` A “higher-order electromagnetic dipole” gravitational model has no standard derivation and contradicts precision tests of gravity; no equations or predictions are supplied. `[UNVERIFIED]` as stated.
3. `[INFERENCE]` “Desert sand and ocean sand composition is exactly the same” is false as a general claim: ocean sands often contain biogenic carbonate/shell, heavy minerals, and different grain rounding; desert sands vary widely (quartz, feldspar, carbonate). The Sahara's marine fossils/whale skeletons are well explained by marine deposition and tectonic uplift, not by a recent crustal/ocean event. The thread acknowledges “this is all hypothetical,” which limits its factual status.
4. `[OBSERVED]` The thread is pre-mirror and was not reposted; it was not found in the 4,199-post BlueSky capture.

**Verdict.** Quote accuracy: **accurate**. Truth: **unsupported**; one arithmetic ratio correct, physical interpretation speculative/incorrect.

**Correction.** Present as a hypothesis with equations and quantitative tests; the geological record (Wadi al-Hitan) and Earth's angular momentum budget do not support the claimed mechanism.

---

### EX-07 — Minor/unverified AI and neuroscience side claims — **Low**

**Claim sources.** 24 Dec 2026, e.g.:

- https://x.com/cirnosad/status/2136237012244131845: “Orch-OR completely ignores glial cells and proposes an unrealistic means of entanglement.”
- https://x.com/cirnosad/status/2136125680098410983: “Penrose almost got it perfectly right… the brain is not an ideal gas.”
- https://x.com/cirnosad/status/2136120396697223410: “Avoid using windows for machine learning training. WDDM ruins your day.”
- https://x.com/cirnosad/status/2136231455835705807: “Gee I wonder why looped models keep outperforming unlooped models.”
- https://x.com/cirnosad/status/2136122382461092335: “MUH SAFETY in AI is designed to ensure that small models can never compete…”

**Audit.** `[UNVERIFIED]` These are brief opinions rather than reproducible claims. Orch-OR is a speculative theory focused on neuronal microtubules; glial involvement is not part of its core proposal. The WDDM complaint is a plausible anecdotal Windows/CUDA overhead issue but is not a measured result. “Looped models outperform unlooped” is a design observation that needs a benchmark. The “AI safety” claim is a motive attribution with no evidence; it is not a technical result. None of these are relied on in the paper. `[INFERENCE]` They should be treated as commentary.

**Correction.** If any is to be treated as a technical claim, supply benchmarks/citations; otherwise keep in the commentary register.

---

## 5. Paper and fine-structure claims as indexed externally

### 5.1 What the external indexes show

| External record | Date | Content | Relationship to mirror |
|---|---|---|---|
| Thread Reader `2001897790176460855` | X 2025-12-19 | 4-tweet “Fine structure constant. How strange. Accurate to 0.03%…” thread | **Exact text** of mirror B-3makfbtv2ns2c, B-3makfbxe4ek2c, B-3makfbzvzhk2c, B-3makfbzw2gs2c (captured 2025-12-22) → **confirms mirror** |
| reSee.it `2001336739877830780` | X 2025-12-17 17:00:36 UTC (root) | “History is made: Fine structure mystery solved? …” | Same text as mirror root B-3mai4rsdxm22o (2025-12-21, `[OUTDATED]`) and X root → **confirms mirror** |
| TruthArchive `2001336739877830780` and feed | 2025-12-17 root | Same post/thread | Same as mirror → **confirms mirror** |
| Thread Reader `1995011430429724895` | X 2025-11-30 | “Photons do not exist…” 6 tweets | **Not in mirror** → new (EX-01) |

### 5.2 Does external indexing confirm or contradict the mirror?

`[OBSERVED]` It **confirms** the mirror for the fine-structure cluster: the text, the “0.03%”, the `ln(8R/a)` / `R/a = 1/α` / Hopf-fibration / `8/e^7` discussion, and the admission of defeat all match. It does **not** independently confirm the scientific claim; these are the same author's self-published posts.

The numerical audit in `audits/05-cirnosad-technical-claims.md` remains authoritative for the technical evaluation:

- `[DERIVED]` `8/e^7 = 0.0072950557` vs CODATA α `0.0072973526`: relative error **−0.031475%**, absolute 2.30×10⁻⁶ (≈2.3 ppm absolute, not 2 ppm relative). The near-integer is `ln(8/α) = 6.9996852`; “7” is the rounded logarithm.
- `[DERIVED]` The implicit equation `1 = 8πα(ln(8/α) − δ)` has α on both sides and assumes `R/a = 1/α`; it is a toy-model consistency equation, not a derivation. The paper's Appendix C rejects the toy ring model on geometric grounds (audit 05 F1–F2).
- `[OBSERVED]` The external thread's “electron mass to within 3.6%” is not an independent derivation; audit 05 reproduced the paper's Eq. 255 at CODATA α as 0.98756 (1.24% low; quoted 98.75%). The 0.03% `8/e^7` coincidence is not in the paper.
- `[INFERENCE]` External indexing (Thread Reader, reSee.it, TruthArchive) adds **circulation evidence**, not technical corroboration. It shows the claims were publicly reachable and preserved; it does not make them peer-reviewed.

### 5.3 Relation to the paper's final artifact

The Nov 2025 “Photons do not exist” thread and the Dec 2025 fine-structure thread are the two external physics threads that map directly onto the paper's thesis (Appendix A anti-photon; Appendix C fine-structure toy model). The mirror missed the first and preserved the second. Both are consistent with the paper's interpretive commitments; neither is supported by standard QED or by the paper's own final scope limitations (no Dirac derivation, no spin, no gravity, no soliton solution; audit 05 F5, P-03).

---

## 6. Coverage, confidence, remaining gaps

### 6.1 Coverage

- **Mirror:** 4,199 BlueSky posts, 2024-09-01 to 2026-12-13; exact-phrase searches run for every cluster in §2.
- **Thread Reader:** 21 threads listed on the user page plus 4 older threads found by search; 6 unrolled in full for this audit.
- **GitHub archive:** 104 thread PDFs inspected by title; 10 technical titles read/skimmed; status IDs and dates extracted.
- **Nitter:** ~1,370 unique recent posts (25 Nov–25 Dec 2026) captured and keyword-filtered; individual status pages used for T-03/T-04 and the Photons thread.
- **reSee.it / TruthArchive:** search results reviewed; they mostly archive political/conspiracy content and duplicate the fine-structure/MOP/nuclear-sound threads; no additional physics derivation found.
- **Substack:** only 2 posts (2022), no technical content.
- **X:** login wall; no full-timeline search; no edit history.

### 6.2 Confidence

| Claim class | Confidence | Reason |
|---|---|---|
| Quotes and status attribution | **High** | Verified via Thread Reader, Nitter and/or archived PDF with handle and status URL |
| “Absent from mirror” | **High** for exact phrases/status content | Composite phrase searches and exact-match scans; mirror range checked |
| Photons / QFT / fine-structure corrections | **High** | Standard QM/QED and arithmetic; consistent with audit 05 |
| Crypto migration corrections | **High** | NIST SP 800-57, OpenSSH, OpenSSL documentation |
| AI model claims | **Low/unverified** | No artifacts; extraordinary claims; inconsistent baselines |
| Sahara geophysics | **Medium** | Qualitative standard geophysics; no full numerical model |
| Full X timeline coverage | **Low** | Login wall; 328K tweets; sampled recent and indexed threads only |

### 6.3 Remaining gaps / next checks

1. **X archive:** obtain a complete @cirnosad timeline (X API/archive) to identify 2024–2025 technical threads missed by the mirror beyond the Photons thread; the mirror is selective and the current sample cannot estimate the miss rate.
2. **Photons thread follow-ups:** retrieve all replies/quotes (including the Kimble et al. 1977 reply) to see whether the author retracted or refined the “QM = classical” claim.
3. **Crypto:** obtain the primary announcement about the “Cryptography Incident Review Group” and the alleged four-year-old domain; check whether any credible factoring/quantum claim exists.
4. **AI claims:** request weights/code for the 62 KB/64 KB models and the Tabula Rasa/1.51M parameter models; if provided, reproduce the claimed benchmarks and compute-matched baselines.
5. **Paper:** no external index other than threadreader/reSee/TruthArchive was found for the fine-structure claim; obtain the final 104-page PDF's Appendix A and C for the exact cross-references if not already covered by audit 05 (already audited there).
6. **Pre-2023:** the GitHub archive has 104 PDFs; older threads not in the mirror may contain additional technical claims. Extract titles/dates for all 104 and compare against the mirror systematically.

---

## 7. Evidence key (new sources)

| Key | URL | Date | Note |
|---|---|---|---|
| TR-1995 | https://threadreaderapp.com/thread/1995011430429724895.html | X 2025-11-30 | 6-tweet Photons thread; absent from mirror |
| TR-2001 | https://threadreaderapp.com/thread/2001897790176460855.html | X 2025-12-19 | Fine-structure thread; confirms mirror |
| X-1995 | https://x.com/cirnosad/status/1995011430429724895 | 2025-11-30 06:06 UTC | Photons root |
| X-2001 | https://x.com/cirnosad/status/2001897790176460855 | 2025-12-19 | Fine-structure root |
| X-2127 | https://x.com/cirnosad/status/2127144336290979994 | 2026-11-29 20:55 UTC | RSA/sntrup advice |
| X-2127b | https://x.com/cirnosad/status/2127486739753411063 | 2026-11-30 | Retraction/“hold on” |
| X-2127c | https://x.com/cirnosad/status/2127045988082925797 | 2026-11-29 | Crypto-incident speculation |
| X-2127d | https://x.com/cirnosad/status/2127042027603034565 | 2026-11-29 | PKI/Stuxnet claim |
| X-2134 | https://x.com/cirnosad/status/2134248863573917890 | 2026-12-19 | Tabula Rasa / 50,000× |
| X-2135 | https://x.com/cirnosad/status/2135400430343762151 | 2026-12-22 | Othello 64 KB / Elo |
| X-2136 | https://x.com/cirnosad/status/2136011971782947243 | 2026-12-24 | “Transformer is obsolete” |
| GH-sahara | https://github.com/cirnosad-threads/threads/blob/main/threads/cirnosad-whats-beneath-the-sahara.pdf | X 2024-07-10 | Sahara thread |
| reSee-fs | https://resee.it/tweet/2001336739877830780 | X 2025-12-17 | Fine-structure root archive |
| TA-fs | https://trutharchive.ai/post/2001336739877830780 | X 2025-12-17 | Fine-structure root archive |
| Lamb-1995 | https://doi.org/10.1007/BF01135846 | 1995 | Anti-photon (terminological critique) |
| Millikan-1916 | https://doi.org/10.1073/pnas.2.2.78 | 1916 | Photoelectric test of Einstein equation |
| Kimble-1977 | https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.39.691 | 1977 | Photon antibunching |
| Bell-2015-e | https://www.nature.com/articles/nature15759 | 2015 | Hensen et al. electron-spin Bell test |
| Bell-2015-ph | https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.115.250402 | 2015 | Shalm et al. photonic Bell test |
| NIST-800-57 | https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57Pt1r5.pdf | 2020 | Key management / RSA-2048 status |
| OpenSSH-PQ | https://www.openssh.org/pq.html | accessed 2026-12-24 | sntrup761/mlkem hybrid KEX default history |
| OpenSSL-PQ | https://pqc.directory/openssl/ | accessed 2026-12-24 | ML-KEM / hybrid TLS groups |

---

*End of Audit 23.*
