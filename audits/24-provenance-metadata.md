# Provenance, Metadata, Versioning, File Integrity, Distribution, and Citation Audit — Zenodo 18109461

**Audit ID:** `audit-korobochka-2026-12-24` / `24-provenance-metadata`  
**Artifact:** Korobochka, *Relativistic Soliton Mechanics* (working paper, 31 Dec 2025), Zenodo record [`18109461`](https://zenodo.org/records/18109461), DOI [`10.5281/zenodo.18109461`](https://doi.org/10.5281/zenodo.18109461), 104 pp.  
**Capture window:** 2026-12-24 18:20–18:40 PST / 2026-12-25 02:20–02:40 UTC. Some third-party snapshots have later or earlier capture dates as stated.  
**Evidence labels:** `[OBSERVED]` directly retrieved and inspected; `[DERIVED]` independent calculation/comparison; `[INFERENCE]` calibrated analytic judgment; `[UNVERIFIED]` inaccessible or not independently confirmed.  
**Companion reports:** `RED_TEAM_AUDIT.md`, `audits/00-foundations-ontology.md`, `audits/04-citation-integrity.md`, `audits/05-cirnosad-technical-claims.md`, `audits/07-literature-replication.md`.

**Third-wave validation note (`audits/30-redteam-provenance-validation.md`):** audit 30 rechecked all PROV and INV findings against live APIs/records. It confirms the record/file hashes, stats, license null, owner “Deleted user”, and citation graph; it corrects the HTTP detail below (only `18005877` returns 410; `18057637` now returns 302 → `18057638`), softens “misleadingly inflate uptake” to “index-dependent and version-pair-inflated”, and normalizes PROV-01–04 to **Medium** (provenance/citation-quality, not Major technical defects), PROV-06/08/09/10/12 to **Minor**, and PROV-11 as a duplicate of INV-02/05. It also corrects mirror counts (199 rows/203 footer dates, not 198/202), claim-register dates, and the fine-structure chronology mapping. See `VALIDATED_ISSUE_REGISTER.md`.

---

## 0. Bottom line

1. **The record is technically live, open, minimal, and stable.** Zenodo record `18109461` (concept `18109460`) is a single-version working paper with one public file, `draft.pdf` (2,437,011 bytes; MD5 `83816c73a6d4a33c58db719926e247f1`; SHA-256 `d28c5aaf0192283abae95780c69661d81620e322920ae2266ee18513dc9a8b2b`; 104 pages). A fresh download, the local audit copy, and the Wayback Machine PDF capture are byte-identical. `[OBSERVED]`
2. **The metadata is unusually thin for a purported major physics result.** No license/rights statement, no affiliation, no ORCID, no author email, no keywords/subjects, no communities, no related identifiers, no code/data, no version string, and no document-level PDF metadata. The only affiliation-like string is the first-page footnote `* Gensokyo @cirnosad`. `[OBSERVED]`
3. **The record shows no observable post-publication record maintenance.** Zenodo's embedded record JSON identifies the owner profile as **“Deleted user”** (`id 1504311`; `/api/users/1504311` → HTTP 404), whereas a comparison record shows a normal profile; the reason/date of deletion are not observable. The record's `created` and `updated` timestamps are 0.48 s apart and there is no later version/errata; the author still promoted the paper on X on 24 Dec 2026. `[OBSERVED]` / `[INFERENCE]`
4. **There is no evidence of peer review or independent validation.** The paper is a “Working paper”; the only review language is an unnamed dedication to “private peer reviewers and background collaborators” (p. 99). Zenodo's own citation broker reports **0** citing records. `[OBSERVED]`
5. **Citation counts are small, graph-dependent, and version-pair-inflated.** DataCite reports **4** citations, but these are two Zaiken “Hopfion” works counted through both version/parent DOIs; their PDFs cite an X draft URL, not the Zenodo DOI. On W3 recheck, `18005877` returns HTTP 410 while `18057637` returns 302 → `18057638`; their DOIs resolve to the latest versions `18005878` / `18057638`. OpenAlex reports **2** citations: (a) Zaiken `18129852`, which **misstates the title and claims an exact α derivation the paper does not contain**; and (b) DihedralFractal `24266052`, which cites the manuscript but explicitly says Appendix C **does not predict α_fs**. No peer-reviewed citation was located. `[OBSERVED]` / `[DERIVED]`
6. **Public attention is real but is not validation.** X collected ~341k views on the 31 Dec 2025 announcement post; Zenodo reports 20,545 total views / 17,790 unique views and 15,091 total downloads / 11,662 unique downloads by capture. No accessible third-party PDF copy differs from the Zenodo file; a Pakistan Defence Forum attachment is listed by search indexes but was not retrievable or checksummable. `[OBSERVED]` / `[UNVERIFIED]`

**Overall provenance/trust verdict:** **LOW–MODERATE (weak).** The file is retrievable and stable, and the title/creator/date bind cleanly to the PDF; however, the record lacks license, identity/affiliation verification, peer review, code/data, author maintenance, and independent citation support. The public citation trail already contains a material title/result misstatement and a metadata-only citation relation that does not match the citing PDFs.

---

## 1. Exact record metadata and provenance table

Primary sources: Zenodo API `https://zenodo.org/api/records/18109461`; Zenodo record HTML `https://zenodo.org/records/18109461`; Zenodo export JSON `https://zenodo.org/records/18109461/export/json`; OAI-PMH `https://zenodo.org/oai2d?verb=GetRecord&identifier=oai:zenodo.org:18109461&metadataPrefix=oai_dc`; DataCite API `https://api.datacite.org/dois/10.5281/zenodo.18109461`; OpenAlex API `https://api.openalex.org/works/https://doi.org/10.5281/zenodo.18109461`. All `[OBSERVED]` unless marked.

### 1.1 Identity and bibliographic metadata

| Field | Observed value | Source / note |
|---|---|---|
| Record ID | `18109461` | Zenodo API; conceptual parent `18109460` |
| Concept record ID | `18109460` | Zenodo API `conceptrecid`; concept DOI record |
| Version DOI | `10.5281/zenodo.18109461` | DOI resolves 302 → `https://zenodo.org/doi/10.5281/zenodo.18109461` → record; DataCite registered |
| Concept DOI | `10.5281/zenodo.18109460` | DOI resolves 302 → Zenodo; DataCite `HasVersion` `18109461`; `versionCount: 1` |
| Title | **Relativistic Soliton Mechanics** | Zenodo title (no `[DRAFT]`); PDF title page includes `[DRAFT]` |
| Creator | **Korobochka** (single name) | Zenodo creators; DataCite `nameType: Personal`, `familyName: Korobochka`; no ORCID/affiliation |
| Affiliation / ORCID | `affiliation: null`; no ORCID | Zenodo API; DataCite creators `nameIdentifiers: []`, `affiliation: []`; OpenAlex `orcid: null` |
| Affiliation-like string in PDF | `* Gensokyo @cirnosad` (first-page footnote) | PDF p. 1; OpenAlex ingests raw affiliation `Gensokyo`; no institution identified |
| Publication date | `2025-12-31` | Zenodo metadata; PDF title page “December 31, 2025”; DataCite `publicationYear: 2025` |
| Created (server) | `2025-12-31T15:55:15.588190+00:00` | Zenodo API |
| Modified / updated | `2025-12-31T15:55:16.070604+00:00` | 0.48 s after creation; OAI datestamp `2025-12-31T15:55:16Z` |
| Resource type | **Working paper** (`publication` / `workingpaper`) | Zenodo; DataCite `resourceType: Working paper`, `resourceTypeGeneral: Text`; DataCite/CSL/OpenAlex also assert article-like types (see §5.5) |
| Version | `metadata.version: null`; HTML displays **“Version v1”** | Zenodo API vs record HTML; only version index 0, `is_last: true` |
| Language | `null` (Zenodo/DataCite); OpenAlex `en` | Metadata absent; PDF is English |
| Publisher | Zenodo | DataCite/OpenAlex/HTML citation; Zenodo metadata `publisher` absent |
| License | **`null`** | Zenodo API `license: null`; DataCite `rightsList: []`; OpenAlex `license: null`; no license/copyright statement found in PDF |
| Access | **Open**; files public; no embargo | Zenodo `access_right: open`; export `access.record/files: public`, `status: open` |
| Status / state | `published` / `done` / `submitted: true` / deletion `P` (not deleted) | Zenodo API/export |
| Revision | `revision: 3` (internal counter) | Zenodo API; public `/revisions` → HTTP 403 (no public revision history) |
| Keywords / subjects | `keywords: null`; no communities | Zenodo API; DataCite subjects `[]`; OpenAlex supplies auto-generated keywords/topics, not author-supplied |
| Communities | none (`total: 0`) | Zenodo `/api/records/18109461/communities`; HTML Communities section empty |
| Related identifiers | **`null`** | Zenodo metadata; DataCite only `IsVersionOf 10.5281/zenodo.18109460`; no citation/DOI/URL links |
| Version relation | `index: 0`, `is_last: true`, parent recid `18109460` | Zenodo metadata.relations |
| Custom “meeting” field | `meeting.url: http://cirno.substack.com` | Zenodo `custom_fields.meeting:meeting`; HTML renders **“Conference / Conference website”** (not a conference; see §3) |
| Owner profile | **“Deleted user”** (`id 1504311`, `username: Deleted user`, empty email) | Zenodo record HTML `data-record.expanded.parent.access.owned_by`; `/api/users/1504311` and profile page → HTTP 404. Comparison record `18129852` shows owner `Zaiken C` / `zaikenc`. |
| Description | “The derivation of the Schr¨odinger equation, the Planck relation, the de Broglie relation, the Klein–Gordon equation and the London equation, with quantum mechanics emerging in the form of the unique low-energy limit of nonlinear electromagnetism under Lorentz invariance.” | Zenodo API raw HTML uses `&uml;` → renders **“Schr¨odinger”**, not “Schrödinger”; DataCite/CSL/OpenAlex repeat the typo (see §5.5) |
| Record page citation | `Korobochka. (2025). Relativistic Soliton Mechanics. Zenodo. https://doi.org/10.5281/zenodo.18109461` | Zenodo HTML citation panel |
| OAI-PMH type/rights | `dc:type: info:eu-repo/semantics/workingPaper`; `dc:rights: info:eu-repo/semantics/openAccess` | OAI-PMH. `dc:description` is double-escaped HTML (`&amp;lt;p&amp;gt;…`) |

### 1.2 File, statistics, and integrity metadata

| Field | Observed value | Source / check |
|---|---|---|
| Public file | `draft.pdf` (single public file) | Zenodo API `files`; export `files.count: 1` |
| MIME type | `application/pdf` | Zenodo export/files endpoint |
| Size | `2,437,011` bytes (2.4 MB nominal) | Zenodo API; matches HTTP download and local copy |
| Zenodo checksum | `md5:83816c73a6d4a33c58db719926e247f1` | Zenodo API; matches fresh download |
| SHA-256 (computed) | `d28c5aaf0192283abae95780c69661d81620e322920ae2266ee18513dc9a8b2b` | `sha256sum` on fresh download; matches `sources/zenodo-18109461-draft.pdf` |
| Preview metadata | width `595`, height `842`; storage class `L` | Zenodo file entry |
| File created/updated | file created `2025-12-31T15:55:15.630405Z`; updated `15:55:15.653990Z` | Zenodo `/api/records/18109461/files` |
| Stats (record API, 2026-12-25 02:21Z) | views **20,545**; unique views **17,790**; downloads **15,091**; unique downloads **11,662**; data volume **36.8 GB**; version stats identical | Zenodo API; HTML sidebar/table displays rounded/unique figures (18K views, 12K downloads; 17,790 / 11,662) |
| Earliest Web Archive record snapshot | 2025-12-31 22:34:23 UTC: title, “Version v1”, `draft.pdf`, same MD5; **1,100 views / 1,006 downloads / 3.9 GB** | Wayback CDX + decompressed capture; ~6 h 39 min after publication |
| Web Archive PDF capture | 2026-01-01 23:52:55 UTC; MD5 `83816c73a6d4a33c58db719926e247f1`; SHA-256 `d28c5a…b8b2b`; byte-identical to current | Wayback fetch + `cmp`; `[OBSERVED]` |
| DataCite record dates | created/registered/updated `2025-12-31T15:55:16.000Z`; `metadataVersion: 0`; state `findable` | DataCite API |
| OAI datestamp | `2025-12-31T15:55:16Z` | OAI-PMH |

---

## 2. PDF structure, embedded metadata, and self-identification

### 2.1 Top-level PDF and conformance

| Check | Observed | Evidence |
|---|---|---|
| PDF version | 1.5 | `pdfinfo` |
| Pages | 104 (A4: 595.276 × 841.89 pt) | `pdfinfo`; matches title page and record description |
| Document Info (`/Info`) | **Absent** — no Title, Author, Subject, Keywords, Creator, Producer, CreationDate, or ModDate | `pdfinfo`; `qpdf --show-object=trailer` has no `/Info`; `strings` only shows embedded figure InfoDicts |
| XMP metadata stream | `no`; “Custom Metadata: no” | `pdfinfo` |
| Tagged / accessibility | not tagged | `pdfinfo` |
| Encryption / JavaScript / forms | not encrypted; no JavaScript; no forms | `pdfinfo`; `qpdf --check` |
| Embedded files | 0 | `pdfdetach -list` |
| Conformance warning | `qpdf --check` succeeds with warning: object `994 0` has duplicated `/Group` key; last occurrence overrides | `qpdf --check` 12.4.4; benign-looking conformance defect, not corruption |
| File name | generic `draft.pdf` | Zenodo file key |

### 2.2 Embedded figure metadata (not document metadata)

The PDF has no top-level metadata, but four embedded figure objects retain their original application metadata (`[OBSERVED]` from `strings`/`qpdf --show-object`):

| Figure object | Title / creator / producer | Creation / modification dates |
|---|---|---|
| `./worldtube.pdf` | Title `worldtube`; Creator `Adobe Illustrator 24.3 (Windows)`; Producer `Adobe PDF library 15.00` | `D:20251210234935+09'00'` / `+08'00'` |
| `./planck.pdf` | Creator `Wolfram Mathematica 12.1.1.0 for Microsoft Windows (64-bit) (June 9, 2020)`; Producer `cairo 1.15.4` | `20251221151941Z` / same |
| `./balmer-spectrum.pdf` | Title `balmer_spectrum`; Creator `Adobe Illustrator 24.3 (Windows)`; Producer `Adobe PDF library 15.00` | `D:20251124221137+09'00'` / same |
| `./compton-scattering.pdf` | Title `compton-scattering`; Creator `Adobe Illustrator 24.3 (Windows)`; Producer `Adobe PDF library 15.00` | `D:20251224001803+09'00'` / same |

These dates prove only that the embedded figures were prepared before the 31 Dec 2025 deposit; they do **not** establish document provenance or review.

### 2.3 Internal self-identification and missing statements

- `[OBSERVED]` Title page: “Relativistic Soliton Mechanics … **[DRAFT]** / **Korobochka\*** / **December 31, 2025**”; footnote `* Gensokyo @cirnosad` (p. 1). The PDF has no DOI, `zenodo`, `18109461`, email address, or version string in its extracted text.
- `[OBSERVED]` No code/data-availability statement, no repository/DOI link for code, no funding statement, no competing-interest statement, no copyright/license statement, and no appendix data tables beyond the paper’s own tables. Reference list spans pp. 100–104, numbered to `[82]`.
- `[OBSERVED]` p. 99 dedication: “Dedicated to all those who supported me during the writing of this paper, especially my dear oomfies, private peer reviewers and background collaborators.” No reviewer names, affiliations, reports, or review venue are given.
- `[OBSERVED]` p. 97: “The toy ring electron theory must be rejected as physically impossible on geometric grounds.” The paper therefore does not supply the exact α derivation later attributed to it by Zaiken `18129852` (see §5.3).

---

## 3. Provenance and trust signals

| Signal | Observation | Assessment |
|---|---|---|
| Pseudonymity | Creator is single-name **Korobochka**; PDF footnote `Gensokyo @cirnosad`; X profile `@cirnosad`; X pre-commitment post (17 Dec 2025) says “Now you know why I'm publishing this anonymously.” | `[OBSERVED]`; pseudonymity is permitted but removes institutional accountability. No identity inference made. |
| Affiliation / ORCID | Zenodo creator affiliation `null`; DataCite `affiliation: []`, no name identifiers; OpenAlex ORCID `null`, raw affiliation `Gensokyo`; PDF has no institution/email | `[OBSERVED]`; no verifiable institutional or ORCID linkage; no institution is identified. |
| Record owner maintenance | Owner profile reads **“Deleted user”**; user API 404; compare `18129852` owner “Zaiken C” / `zaikenc`; requests disabled (`allow_guest_requests: false`, `allow_user_requests: false`) | `[OBSERVED]` display; `[INFERENCE]` account was deleted/anonymised at unknown date, leaving the record without self-service author maintenance. |
| License / rights | Zenodo `license: null`; DataCite `rightsList: []`; OpenAlex `license: null`; no license/copyright text in PDF | `[OBSERVED]`; reuse rights are unspecified. The standard Zenodo record citation does not cure the missing license. |
| Peer review | Resource type “Working paper”; no journal/peer-review metadata; only unnamed “private peer reviewers” in p. 99 dedication; no reviews/reports located; Zenodo has no comments; `/requests` 403; PubPeer returned Cloudflare 403 | `[OBSERVED]`; `[INFERENCE]` no evidence of independent peer review. The “private peer reviewers” phrase is an assertion without traceable reports. |
| Code / data availability | One PDF; no supplemental files, code, data, or numerical soliton solution; no availability statement | `[OBSERVED]`; theory paper can be self-contained, but independent computational verification is unavailable. |
| Versioning / errata | One version; created/updated same second; DataCite `metadataVersion: 0`; no errata/correction version; owner account deleted; no author response attached to record | `[OBSERVED]`; no post-publication record update. Author remains publicly active on X (e.g., 24 Dec 2026 status), but no record correction/errata was found. |
| Public claims vs artifact | 17 Dec 2025 X root claims “Fine structure mystery solved?” and a robust −3% to +7% result; 21–22 Dec posts walk it back; 31 Dec paper p. 97 rejects toy ring model; 15 Jan 2026 post nevertheless says “I have proven it”; 24 Dec 2026 post promotes “my Relativistic Soliton Mechanics PDF” | `[OBSERVED]` in claims register `sources/cirnosad-claims.md` and captured X/mirror. `[INFERENCE]` public framing and artifact content are not reconciled; reach exceeds evidential support. |
| Metadata hygiene | `meeting.url` points to `http://cirno.substack.com` and renders as “Conference / Conference website”; Substack public archive contains only 2 posts (2022-05-08 “Coming soon”; 2022-10-16 “Russia Will Not Use Nuclear Weapons in Ukraine”), neither about the paper; description has `Schr&uml;odinger`; version null vs UI v1; OAI double-escaped HTML; DataCite/OpenAlex type inconsistencies | `[OBSERVED]`; low-level metadata defects that reduce machine-readability and confidence in record curation. |
| Comments / reviews | Zenodo public broker `isCitedBy` returns **0**; no public comment/review section; `/requests` 403; PubPeer blocked; no formal review located in web searches | `[OBSERVED]`; absence is bounded by access limits (§8). |

---

## 4. Versioning and revision history

- `[OBSERVED]` Zenodo `/api/records/18109461/versions` returns **total 1**: only record `18109461`, version index 0, `is_last: true`, publication 2025-12-31, same file/checksum/stats. `/versions/latest` redirects (301) to `18109461`; the concept page `18109460` redirects 302 to `18109461`.
- `[OBSERVED]` DataCite concept `10.5281/zenodo.18109460` reports `HasVersion` → `18109461`, `versionCount: 1`; version DOI `18109461` reports `IsVersionOf` → `18109460`, `versionOfCount: 1`, `versionCount: 0`.
- `[OBSERVED]` No newer record, replacement, retraction, or deprecated version of *Relativistic Soliton Mechanics* was found. Zenodo title search returns `18109461` plus one unrelated record (`17680983`, Valdepenas), not a version (§5.4).
- `[OBSERVED]` Zenodo `created` = `2025-12-31T15:55:15.588190Z`, `modified`/`updated` = `15:55:16.070604Z`; OAI datestamp `15:55:16Z`; DataCite `created`/`registered`/`updated` = `15:55:16Z`, `metadataVersion: 0`. Record HTML “Created/Modified December 31, 2025.”
- `[OBSERVED]` Public revisions endpoint returns **HTTP 403 Permission denied**; only internal `revision: 3` is visible. Thus there is no public edit log. `[OBSERVED]` The Wayback record capture at 22:34 UTC on 31 Dec already shows the same title, “Version v1”, `draft.pdf`, and MD5; the 1 Jan 2026 PDF archive is byte-identical to the current file.
- `[INFERENCE]` There is **no evidence of any post-publication metadata or file change**. The 0.48 s created→updated interval is consistent with a single publish operation, not later editing. Caveat: private revision history and any server-side staff changes cannot be excluded from public sources.

---

## 5. Indexes, metadata assertions, duplicates, and citations

### 5.1 Index coverage and metadata assertions

| Index / endpoint | Query | Result (capture) | Notes |
|---|---|---|---|
| Zenodo API | `/api/records/18109461` | 200; record live, open, published | Primary metadata; rate headers `x-ratelimit-limit: 133`, remaining >120 |
| Zenodo HTML | `/records/18109461` | 200; “Published December 31, 2025 / Version v1 / Working paper / Open”; 17,790 views / 11,662 downloads (unique display) | Meta tags: `citation_title`, `citation_author`, `citation_doi`, `citation_pdf_url`; canonical record URL |
| Zenodo OAI-PMH | `GetRecord` `oai:zenodo.org:18109461` | datestamp `2025-12-31T15:55:16Z`; `dc:type` workingPaper; `dc:rights` openAccess | `dc:description` contains double-escaped HTML (`&amp;lt;p&amp;gt;…`) |
| Zenodo broker | `/api/relationships?id=…&relation=isCitedBy` | **0** for version DOI, recid, and concept DOI | Zenodo’s own citation panel source |
| DataCite | `/dois/10.5281/zenodo.18109461` | 200; findable; `citationCount: 4`; `citationsOverTime: 2025=4`; rights/subjects empty; `metadataVersion: 0` | Primary DOI registration; description has `Schr¨odinger` typo |
| DataCite concept | `/dois/10.5281/zenodo.18109460` | 200; `versionCount: 1`; `HasVersion` 18109461; `citationCount: 0` | Concept DOI |
| OpenAlex | work by DOI | 200; work `W7117878813`; DOI mapped to concept `10.5281/zenodo.18109460`; title/date match; `type: article`; `cited_by_count: 2`; `referenced_works_count: 53`; license null; OA green PDF | Author ORCID null; raw affiliation `Gensokyo`; `locations_count: 2`; `is_retracted: false`; created 2026-01-01, updated 2026-12-22 |
| OpenAlex citers | `filter=cites:W7117878813` | **2** results: `18129851` (Zaiken) and `24266051` (DihedralFractal) | See §5.3 |
| Crossref | DOI lookup | HTTP 404 (Zenodo is DataCite-registered, not Crossref) | Title/author query returned unrelated works; no Crossref record for this paper |
| Semantic Scholar | DOI lookup / title search | DOI: 404 “not found”; title search: HTTP 429 rate-limit | No indexed record observed; access limited |
| Google Scholar | exact DOI / title | HTTP 302 → `google.com/sgsync` “Verifying…” bot gate; no results page retrieved | Search-engine snippets showed unrelated soliton papers, not this record |
| OpenAIRE | DOI search | 1 result; DOI 18109460/18109461; open access; Zenodo/DataCite | Zenodo page says “Indexed in OpenAIRE”; indexing is not quality evidence |
| Archive.org | advanced search | 1 unrelated audio item; no paper copy | No archive.org copy found |
| Hacker News (Algolia) | title search | 0 hits | No HN discussion found |
| Fatcat | DOI lookup | timed out | Not verified |
| PubPeer | search DOI | HTTP 403 Cloudflare | No record obtained |
| Web search | DOI/title/substack/X/forum queries | No independent PDF copy; forum thread with attachment; imageboard links | Search backends partially rate-limited/synthesised; primary fetches used where possible |

### 5.2 Citation graphs — counts do not agree

| Source | Count | What it counts | Evidence |
|---|---:|---|---|
| Zenodo broker `isCitedBy` | **0** | No relationships returned for version or concept DOI | `https://zenodo-broker.web.cern.ch/api/relationships?id=18109461&scheme=recid&relation=isCitedBy` (also DOI and concept queries) |
| DataCite `citationCount` | **4** | 4 DOI rows declaring `Cites` 18109461: `18005877`, `18005878`, `18057638`, `18057637` — all Zaiken “Hopfion Universe” works; 2025 bucket | DataCite API + relatedIdentifier query (5 total rows incl. concept `HasVersion`) |
| OpenAlex `cited_by_count` | **2** | `W7118076629` (Zaiken `18129851` concept / `18129852` file) and `W7233566150` (DihedralFractal `24266051`/`24266052`) | OpenAlex citers JSON |
| Crossref / Google Scholar / Semantic Scholar | not available / no record | — | See access limits |

**Derived:** DataCite’s “4” is **not four distinct citing works**. It is two works, each represented by a version/parent DOI pair. On W3 recheck, `18005877` returns **HTTP 410** while `18057637` returns **HTTP 302 → `18057638`**; both DOIs resolve to the latest records and DataCite still counts both pairs. None of these four is a peer-reviewed work. `[DERIVED]`

### 5.3 Verified citing works and exact citation contexts

#### A. Zaiken, `10.5281/zenodo.18129852` (concept `18129851`) — **misstates title and result** `[OBSERVED]`

- Title: **“Casimir-Driven Vacuum Energy Resonance in Coiled Fiber Optics: A Viviani/Hopfion Interpretation of Recent Quantum Teleportation Results and Extension of the Schrödinger's Fallacy Framework”**; creator `Zaiken`; publication 2026-01-02; record created 2026-01-02T10:12:29Z; license CC-BY-4.0; file `QuantumEntanglement.pdf` (250,918 bytes; MD5 `f3158ad721fd919b99319aaba9d3547e`); resource type `Publication`; `related_identifiers: null`.
- Body (PDF p. 2): “Independently, recent work by Koro (6) has derived an exact analytic expression for the fine structure constant α from first principles in relativistic soliton mechanics. This result provides additional constraints on vacuum electromagnetic scaling that are consistent with the Hopfion framework presented here.”
- Reference [6] (PDF p. 3): “Koro. Exact Analytic Derivation of the Fine Structure Constant from Relativistic Soliton Mechanics. Zenodo, 2025. https://doi.org/10.5281/zenodo.18109461.”
- **Mismatch:** the resolved Zenodo record is titled *Relativistic Soliton Mechanics*, is a working paper, and its Appendix C rejects the toy ring model and does not derive α from first principles (p. 97: “The toy ring electron theory must be rejected as physically impossible on geometric grounds”; see `audits/00`/`05`). The citing paper also uses “Koro” rather than “Korobochka.”
- This work is not linked from DataCite (no `Cites` relation in its metadata) but is one of OpenAlex’s two citations. `[OBSERVED]`
- It is a pseudonymous self-published Zenodo record, not peer-reviewed. `[OBSERVED]`

#### B. DihedralFractal, `10.5281/zenodo.24266052` (concept `24266051`) — **critical use, not endorsement** `[OBSERVED]`

- Title: **“Soliton Fields, Stochastic Detection, and Nonlocal Correlations”**; creator `DihedralFractal`; publication/creation 2026-11-15 (created 2026-11-15T23:54:57Z); license CC-BY-4.0; files `soliton_paper.pdf` (1,434,927 bytes; MD5 `69435923c315d7d1a7065f233ccc1dd6`) and `soliton_cpp_data.zip` (2,156,383 bytes); Zenodo `description: null`, `related_identifiers: null`, `keywords: null`, no communities. 139-page PDF, generated with LaTeX/pdfTeX.
- Body (PDF p. 1): “Korobochka proposes that a localized electromagnetic excitation can represent a particle [1]. Its rest phase gives the frequency and wave vector seen in a moving frame.”
- Body (PDF p. 133): “In the notation of Eq. (197) of Korobochka [1] …”
- Body (PDF p. 136): “The equality in Korobochka’s Appendix C therefore supplies no further relation that fixes a size or predicts αfs [1, 19].”
- Reference [1] (PDF p. 137): “Korobochka, Relativistic Soliton Mechanics (2025), manuscript.” — **no DOI/URL**.
- It is the second OpenAlex citation (`W7233566150`, DOI 24266051 concept), not in DataCite’s citation graph (metadata has no `Cites` relation). It is a pseudonymous preprint; it has code/data, unlike Korobochka’s record. `[OBSERVED]`

#### C. Zaiken “Hopfion Universe” works — DataCite `Cites` relations, but PDFs cite an X status, not the Zenodo DOI `[OBSERVED]`

| Latest record / parent | Exact title | Publication date | Zenodo `updated` | PDF reference to Korobochka |
|---|---|---|---|---|
| `18005878` / `18005877` | *The Hopfion Universe: A 4D Topological Encoding of Spacetime, Matter, and Quantum Fields via Conserved Hopf Charge* | 2025-12-21 | 2025-12-31T18:59:04Z | Ref [2] (PDF p. 4): “Korobochka. Relativistic Soliton Mechanics: Quantum mechanics as the unique low-energy limit of non-Linear electromagnetics under Lorentz invariance: the derivation of Planck’s relation, De Broglie’s relation, the London equation, the Klein Gordon equation and Schrödinger’s equation from a solitonic field ontology [DRAFT]. December 17, 2025. Available at: https://x.com/cirnosad/status/2001231538495861127.” |
| `18057638` / `18057637` | *The Hopfion Universe Part II : A 4D Topological Encoding of Spacetime, Matter, and Quantum Fields via Conserved Hopf Charge* | 2025-12-26 | 2025-12-31T18:57:41Z | Ref [5] (PDF p. 5): “Korobochka (2025). "Relativistic Soliton Mechanics..." (draft). Available at: https://x.com/cirnosad/status/2001231538495861127.” |

- Both PDFs contain **no `18109461`/Zenodo DOI string** for Korobochka; they cite the 17 Dec 2025 X status `2001231538495861127` (the anonymous pre-commitment post) and a longer/nonexistent subtitle. Their Zenodo metadata nevertheless declares `related_identifiers: {relation: "cites", identifier: "10.5281/zenodo.18109461"}`.
- Both records were updated `2025-12-31T18:57:41Z` / `18:59:04Z`, about **3 h after** Zenodo `18109461` was created at `15:55:15Z`. The citation relation therefore cannot predate the record’s existence; no public changelog is available to confirm when the relation was added, but the update timestamps are after publication. `[OBSERVED]` / `[DERIVED]`
- On W3 recheck, the earlier DOI `18005877` returns Zenodo API **410** while `18057637` returns **302 → `18057638`**; both resolve to the latest versions, and DataCite still lists both pairs as `Cites`, producing the version-pair-inflated count of 4. `[OBSERVED]`
- Both are listed as preprints; Hopfion 1 includes code files and Hopfion 2 includes code/draft; neither is peer-reviewed. `[OBSERVED]`

#### D. Any other citing works?

No other citing work was located. `[OBSERVED]` Zenodo broker: 0; DataCite related-identifier query: only the 4 Zaiken rows + concept HasVersion; OpenAlex: only the two works above; Crossref title query: unrelated; OpenAIRE: one record (the paper itself); archive.org/HN: none. Web search and Google Scholar were access-limited, so this is bounded (§8).

### 5.4 Duplicate records / title and name collisions

- `[OBSERVED]` Zenodo title search for `"Relativistic Soliton Mechanics"` returned 2 records: `18109461` and `17680983` (*Resolving the Point-Particle Paradox via Relativistic Soliton Mechanics*, C. Valdepenas, 2025-11-22, DOI `10.5281/zenodo.17680983`, CC-BY-NC-SA, ORCID `0009-0001-4714-666X`). A full-text search of Valdepenas’s PDF found **no mention of Korobochka, cirnosad, or `18109461`**; it is a distinct paper using the phrase “Relativistic Soliton”, not a duplicate/version. `[OBSERVED]`
- `[OBSERVED]` Zenodo creator search for `Korobochka` returned 3 records: `18109461` plus two unrelated 2019/2020 papers by `Alexander Korobochka` with ORCID `0000-0003-0592-108X`; do not merge identities. `[OBSERVED]`
- `[OBSERVED]` OpenAlex has one work (`W7117878813`) with concept/version locations; DataCite has one concept + one version DOI. No duplicate version deposit was found.
- `[OBSERVED]` Zenodo searches for `cirnosad` and `Gensokyo` returned 0 records; no author profile/other deposits surfaced.

### 5.5 Metadata assertions across indexes (fidelity issues)

- **DataCite/CSL/OpenAlex type drift:** Zenodo/DataCite `resourceType: Working paper`, but DataCite `schemaOrg: ScholarlyArticle`, `bibtex: article`, `citeproc: article-journal`; CSL export `type: article`; OpenAlex `type: article`. `[OBSERVED]`
- **OpenAlex concept mapping:** OpenAlex’s work DOI is the concept DOI `10.5281/zenodo.18109460`, with `locations` containing both concept and version DOIs; `cited_by_count: 2`, `counts_by_year: 2026=2`, `referenced_works_count: 53`. The paper’s reference list runs to `[82]`; OpenAlex’s reference count is incomplete relative to the document. `[OBSERVED]`
- **OpenAlex affiliation:** raw affiliation `Gensokyo` (from the PDF footnote), author ID `A5121734368`, no ORCID. `[OBSERVED]`
- **Description encoding:** Zenodo API/HTML/CSL/DataCite render “Schr¨odinger” (from `&uml;`), not “Schrödinger”; OAI `oai_dc` exposes double-escaped HTML. `[OBSERVED]`
- **Version/type inconsistency:** Zenodo metadata `version: null` while HTML labels “Version v1”; `meeting.url` field is used for a Substack website and rendered as “Conference website”. `[OBSERVED]`
- **OpenAlex/DataCite topics/keywords:** OpenAlex auto-generates keywords/topics; Zenodo keywords and DataCite subjects are empty. Not author assertions. `[OBSERVED]`

---

## 6. Distribution and public copies

### 6.1 Public distribution channels

| Channel / URL | Date / capture | What was found | File copy? | Copy comparison |
|---|---|---|---|---|
| X root: `https://x.com/cirnosad/status/2001336739877830780` | 2025-12-17 17:00:36 UTC; FxTwitter capture 2026-12-24 | “History is made: Fine structure mystery solved? /🧵 UPDATE: My model may have solved… the origin of the fine structure constant… −3% to 7%…” 451 likes, 128 reposts, 52 replies, 48,285 views | No PDF copy found | N/A; pre-dates Zenodo deposit by 14 days |
| X pre-commitment: `https://x.com/cirnosad/status/2001231538495861127` | 2025-12-17 10:02:34 UTC; FxTwitter capture | “Now you know why I'm publishing this anonymously. Posting this just in case as pre-commitment. Will be sharing with trusted peers before publishing…” 747 likes, 92 reposts, 58 replies, 25,265 views | No | This is the URL cited by Zaiken Hopfion refs |
| X announcement: `https://x.com/cirnosad/status/2006394514479730765` | 2025-12-31 15:58:23 UTC; FxTwitter capture | Exact record title/abstract + `https://zenodo.org/records/18109461`; 964 likes, 206 reposts, 109 replies, 341,221 views | No; links Zenodo | 3 min 08 s after record creation |
| Bluesky mirror: `https://bsky.app/profile/cirnosad.bsky.social/post/3mbexzh6j4k2r` | 2026-01-01 18:09:35 UTC; local JSONL capture | Exact title/abstract + `zenodo.org/records/18109461`; mirror account is third-party (`@kiritonervegear.bsky.social` per profile), “Reposted with permission” | No; links Zenodo | Mirror, not independent corroboration |
| Pakistan Defence Forum thread: `https://defencepk.com/forums/threads/relativistic-soliton-mechanics.29557/` | Thread start 2026-01-01 per search index; direct fetch HTTP 403 Cloudflare; no Wayback capture | Search index shows thread summary, Zenodo source link, and attachment block `draft.pdf` (2.3 MB, 1 view) | **Attachment listed; not retrieved** | `[UNVERIFIED]`; no checksum/text comparison; likely a copy of the same draft but unconfirmed |
| Endchan `/pol/` thread 104124: `https://endchan.org/pol/preview/104124.html` | 2026-01-03 | Links `https://zenodo.org/records/18109461`; comment says user attached PDF to DeepSeek, not that it was uploaded to thread | No | Link only |
| Palanq `/bant/` thread 23834654: `https://archive.palanq.win/bant/thread/23834654/` | 2026-01-02 | Links Zenodo record; post text quotes announcement | No PDF link | Link only |
| 4plebs `/pol/` thread 524563045: `https://archive.4plebs.org/pol/thread/524563045/` | 2025-12-29 (pre-publication) | Discussion before release; no Zenodo/PDF link found | No | Pre-release discussion; not a copy |
| Author Substack: `https://cirno.substack.com` (also `meeting.url`) | Archive API/RSS capture 2026-12-25 | Public archive has only 2 posts: 2022-05-08 “Coming soon”; 2022-10-16 “Russia Will Not Use Nuclear Weapons in Ukraine”. No paper/soliton post | No | No paper content or copy |
| Wayback Machine record/PDF | Record captures from 2025-12-31 22:34:23 through 2026-03-04; PDF capture 2026-01-01 23:52:55 | Record and PDF archived; earliest snapshot already has same MD5 and “Version v1” | Yes (archive copy) | **Byte-identical** to Zenodo/current file |
| X post 2026-12-24: `https://x.com/cirnosad/status/2136129019859153292` | 2026-12-24 15:57 UTC | “drop my Relativistic Soliton Mechanics PDF into the context…” linking announcement; 136 likes, 12 reposts, 21 replies, 9,712 views | No | Ongoing promotion, 1 year later |
| Archive.org / HN / web search | Capture 2026-12-25 | No paper copy; HN 0; search only links/forum/imageboards | No | No independent copy located |

### 6.2 Copy comparison

- `[OBSERVED]` Fresh Zenodo download = local audit copy = Wayback PDF capture = MD5 `83816c73a6d4a33c58db719926e247f1`, SHA-256 `d28c5aaf0192283abae95780c69661d81620e322920ae2266ee18513dc9a8b2b`.
- `[OBSERVED]` No accessible copy with different text or checksum was found. All accessible social links point to the Zenodo record rather than hosting a file.
- `[UNVERIFIED]` The Pakistan Defence Forum thread’s attachment `draft.pdf` (2.3 MB) could not be fetched (Cloudflare 403; no Wayback capture). Its checksum/content difference is not established. This is the only third-party file copy indicated by indexes.
- `[OBSERVED]` Reach progression: Wayback snapshot at 2025-12-31 22:34 UTC reported 1,100 views / 1,006 downloads (3.9 GB); current API at 2026-12-25 02:21 UTC reports 20,545 total views (17,790 unique) and 15,091 total downloads (11,662 unique), 36.8 GB. These are reach metrics, not validation.

---

## 7. Provenance timeline

| Date/time (UTC) | Event | Source / evidence |
|---|---|---|
| 2025-12-10 23:49:35 +09:00 | Embedded `worldtube.pdf` figure metadata creation date | PDF figure InfoDict |
| 2025-12-17 10:02:34 | X pre-commitment post: “Now you know why I'm publishing this anonymously… Will be sharing with trusted peers before publishing.” | FxTwitter status `2001231538495861127` |
| 2025-12-17 17:00:36 | X root “History is made: Fine structure mystery solved? … −3% to 7%” | FxTwitter status `2001336739877830780`; claims register C-01 |
| 2025-12-21–22 | Public walk-backs: “free variable… 2π factor,” “two really stupid errors,” “I have to admit defeat” | Bluesky mirror feed; claims register C-02–C-10 |
| 2025-12-21 15:19:41 / 2025-12-24 00:18:03 +09:00 | Embedded planck/compton figure creation dates | PDF figure InfoDicts |
| 2025-12-31 15:55:15–16 | Zenodo record `18109461` created/modified/published; one file; `revision: 3` | Zenodo API; OAI datestamp; DataCite |
| 2025-12-31 15:58:23 | X announcement links Zenodo; 341,221 views at capture | FxTwitter status `2006394514479730765` |
| 2025-12-31 18:57:41 / 18:59:04 | Zaiken Hopfion records `18057638` / `18005878` updated with `Cites` relation to `18109461` | Zenodo API `updated`; DataCite relatedIdentifiers |
| 2025-12-31 22:34:23 | Wayback captures record page; 1,100 views / 1,006 downloads; same MD5/title/v1 | Wayback CDX + capture |
| 2026-01-01 18:09:35 | Bluesky mirror posts title/abstract + Zenodo link | Local `cirnosad-bsky-posts.jsonl` |
| 2026-01-01 23:52:55 | Wayback captures PDF; byte-identical to current | Wayback CDX + checksum |
| 2026-01-02 10:12:29 | Zaiken `18129852` created; cites “Koro” with wrong title/result | Zenodo API; citing PDF pp. 2–3 |
| 2026-01-03 | Endchan `/pol/` thread links Zenodo; says PDF was put into DeepSeek | Endchan page |
| 2026-01-15 / 2026-02-26 | Public posts continue stronger claims (“I have proven it”; “all of QM falls out”; aether/Dirac derivation claim) | Bluesky mirror; claims register C-13–C-19 |
| 2026-02-21 22:54 | Mirror post: “I maybe should be happy that no one seems to have read or understood my paper.” | Local JSONL |
| 2026-11-15 23:54:57 | DihedralFractal `24266052` created; cites manuscript and explicitly says Appendix C does not predict α_fs | Zenodo API; citing PDF p. 136 |
| 2026-12-22 | OpenAlex work `updated_date` | OpenAlex JSON |
| 2026-12-24 15:57 | X post promotes dropping the PDF into context; links announcement | FxTwitter status `2136129019859153292` |
| 2026-12-24/25 02:20–02:40 | Audit capture: record API/HTML/OAI, DataCite, OpenAlex, Wayback, PDF, Substack, forum/feed checks | This report |

---

## 8. Itemized findings

| ID | Severity | Finding | Evidence / URLs |
|---|---|---|---|
| **PROV-01** | **High** | **Zenodo owner profile is “Deleted user”; the record has no visible author maintenance path.** Embedded record JSON shows owner `id 1504311`, `username: Deleted user`, `full_name: Deleted user`, empty email; `/api/users/1504311` and `/users/1504311` return 404. Comparison record `18129852` shows a normal owner (`Zaiken C` / `zaikenc`). Record requests are disabled (`allow_guest_requests/allow_user_requests: false`). No errata/update exists. | [Record HTML](https://zenodo.org/records/18109461) `data-record`; [user API 1504311](https://zenodo.org/api/users/1504311) → 404; [comparison record](https://zenodo.org/records/18129852) |
| **PROV-02** | **High** | **No evidence of peer review; “private peer reviewers” are unnamed and untraceable.** Record type is Working paper; no journal, review reports, or reviewer identities. The only review language is p. 99: “especially my dear oomfies, private peer reviewers and background collaborators.” Zenodo broker citations = 0; no comments; `/requests` 403; PubPeer inaccessible; no reviews located. | PDF p. 99; [record](https://zenodo.org/records/18109461); [broker citations](https://zenodo-broker.web.cern.ch/api/relationships?id=18109461&scheme=recid&relation=isCitedBy); [PubPeer](https://pubpeer.com/search?q=10.5281%2Fzenodo.18109461) (403) |
| **PROV-03** | **High** | **Downstream citation misstates both title and result.** Zaiken `18129852` claims “an exact analytic expression for the fine structure constant α from first principles” and cites “Exact Analytic Derivation of the Fine Structure Constant from Relativistic Soliton Mechanics.” The DOI resolves to *Relativistic Soliton Mechanics*, whose p. 97 rejects the toy ring model and contains no α derivation. This is a non-peer-reviewed Zenodo publication, not independent confirmation. | [Zaiken record](https://zenodo.org/records/18129852); citing PDF pp. 2–3; target PDF p. 97; `audits/00`, `audits/05` |
| **PROV-04** | **High** | **Citation counts are inconsistent and misleadingly inflate uptake.** Zenodo broker: 0. DataCite: 4, all Zaiken Hopfion version/parent DOIs for 2 works; two record IDs return HTTP 410 while their DOIs resolve redirect; the citing records were updated ~3 h after `18109461` publication (the relation cannot predate publication); citing PDFs reference an X status, not the Zenodo DOI. OpenAlex: 2 different works (Zaiken `18129852` misstatement; DihedralFractal `24266052` critical use). No peer-reviewed citation located. | [Zenodo broker](https://zenodo-broker.web.cern.ch/api/relationships?id=18109461&scheme=recid&relation=isCitedBy); [DataCite](https://api.datacite.org/dois/10.5281/zenodo.18109461); [OpenAlex citers](https://api.openalex.org/works?filter=cites:W7117878813); [Zaiken 18129852](https://zenodo.org/records/18129852); [DihedralFractal 24266052](https://zenodo.org/records/24266052) |
| **PROV-05** | **Medium** | **No license/rights metadata.** Zenodo `license: null`; DataCite `rightsList: []`; OpenAlex license null; PDF has no copyright/license statement. Reuse, redistribution, and derivative rights are unspecified. | [Zenodo API](https://zenodo.org/api/records/18109461); [DataCite](https://api.datacite.org/dois/10.5281/zenodo.18109461); PDF text search |
| **PROV-06** | **Medium** | **Single-name pseudonymous creator with no affiliation/ORCID/email.** Zenodo creator `Korobochka`, affiliation null; DataCite `nameType: Personal`, family name `Korobochka`, no identifiers; OpenAlex raw affiliation `Gensokyo`; PDF footnote `* Gensokyo @cirnosad`. Identity/institutional accountability cannot be verified. Pseudonymity alone is not misconduct. | Zenodo creator; DataCite creators; PDF p. 1; [OpenAlex](https://api.openalex.org/works/https://doi.org/10.5281/zenodo.18109461) |
| **PROV-07** | **Medium** | **No code, data, supplement, or soliton numerical solution is deposited or referenced.** Record contains only `draft.pdf` (2,437,011 bytes). No data/code availability statement or repository link appears in the paper. Independent computational reproduction is unavailable. | Zenodo `files`; PDF text search; paper p. 89 (no soliton constructed; see `audits/00`/`02`) |
| **PROV-08** | **Medium** | **No post-publication versioning, errata, or author correction.** One version only; `created`/`updated` 0.48 s apart; DataCite `metadataVersion: 0`; OAI datestamp 15:55:16Z; no newer/deprecated record; owner account appears deleted; no author response attached. Public revisions endpoint is 403. | Zenodo `/versions`, OAI, DataCite; [record versions](https://zenodo.org/api/records/18109461/versions); `/revisions` → 403 |
| **PROV-09** | **Low–Medium** | **Metadata hygiene and encoding defects.** `meeting.url` = `http://cirno.substack.com` renders as “Conference / Conference website”; the Substack archive has only two unrelated 2022 posts. Description uses `Schr&uml;odinger` → “Schr¨odinger”; OAI `dc:description` is double-escaped HTML; version is null despite UI “v1”; DataCite/CSL/OpenAlex type assertions drift to article/ScholarlyArticle; OpenAlex reference count 53 vs paper’s 82 and raw affiliation `Gensokyo`. | [record](https://zenodo.org/records/18109461); [Substack archive](https://cirno.substack.com/archive); [OAI](https://zenodo.org/oai2d?verb=GetRecord&identifier=oai:zenodo.org:18109461&metadataPrefix=oai_dc); [DataCite](https://api.datacite.org/dois/10.5281/zenodo.18109461); OpenAlex JSON |
| **PROV-10** | **Low–Medium** | **The PDF is not self-identifying and lacks document-level archival metadata.** No DOI/URL/18109461 in text; no `/Info` (Title/Author/Creator/Producer/dates), no XMP, not tagged, generic `draft.pdf`; only embedded figure InfoDicts carry dates/producers. `qpdf --check` warns of duplicated `/Group` key in object 994. Copies can be bound by checksum, but the file alone does not point to the record. | PDF metadata/strings; `pdfinfo`; `qpdf --check`; PDF p. 1 |
| **PROV-11** | **Medium** | **Public promotion and attention outpace and contradict the artifact, with no correction attached to the record.** X root 17 Dec claims “Fine structure mystery solved?” and −3%/+7% (48,285 views at capture); 31 Dec announcement links Zenodo 3 min after deposit (341,221 views); record stats 20,545 total views / 15,091 downloads by 2026-12-25; paper p. 97 rejects the toy ring model; no formal correction/errata exists. Reach is not validation. | FxTwitter `2001336739877830780`, `2006394514479730765`; Zenodo API stats; PDF p. 97; `sources/cirnosad-claims.md` |
| **PROV-12** | **Low** | **Public copy accounting is incomplete.** Pakistan Defence Forum thread index lists an attachment `draft.pdf` (2.3 MB), but direct fetch is Cloudflare 403 and no Wayback capture exists; its checksum/text could not be compared. All other accessible social/forum links point to Zenodo; Wayback PDF is identical. | [forum thread](https://defencepk.com/forums/threads/relativistic-soliton-mechanics.29557/) (403); [Wayback CDX](https://web.archive.org/cdx/search/cdx?url=zenodo.org/records/18109461*&output=json) |

**Severity summary:** High: PROV-01–04. Medium: PROV-05–08, PROV-11. Low–Medium/Low: PROV-09, PROV-10, PROV-12. These are provenance/evidentiary findings, not claims about the author’s identity, protected traits, or intent.

---

## 9. Coverage, access limits, and confidence

### 9.1 Coverage performed

- **Zenodo:** API record, concept redirect, versions, files, media-files, communities, access, requests (403), revisions (403), HTML meta tags/embedded `data-record`, export JSON, CSL export, OAI-PMH `oai_dc`, search by title/creator/`18109461`/`cirnosad`/`Gensokyo`, DOI and concept DOI resolution.
- **DataCite/OpenAlex:** version + concept DataCite records; DataCite related-identifier query; OpenAlex work + citation list; OpenAIRE DOI search; Crossref DOI/title; Semantic Scholar; Google Scholar; Fatcat (timeout); PubPeer (403); archive.org; Hacker News.
- **File:** fresh Zenodo download; local copy; MD5/SHA-256; `pdfinfo`, `qpdf --check`, `strings`, `qpdf --show-object` for figure InfoDicts; `pdftotext -layout` search for provenance/availability/license/DOI strings; Wayback PDF fetch and `cmp`.
- **Distribution:** X FxTwitter captures for root, pre-commitment, announcement, and 24 Dec 2026 post; local Bluesky mirror feed; Substack API/RSS/about; Wayback CDX; web searches for title/DOI/Substack/X/Bluesky/forums/copies; direct checks of Endchan, Palanq, 4plebs (via reader proxy), Pakistan Defence Forum (403).

### 9.2 Access limits and failure modes

- **Zenodo:** API rate limit headers report `x-ratelimit-limit: 133` (remaining >120 at capture); no block encountered. `/api/records/18109461/revisions` and `/requests` return **403 Permission denied**; `/api/users/1504311` returns **404**; no public edit log or owner contact. Stats are a point-in-time snapshot.
- **OpenAlex:** record query succeeded; citation query succeeded; the API then reported the anonymous daily budget exhausted (`$0` remaining, reset around 19:05 UTC) — further author/work queries were not made. `cited_by_count` and `referenced_works_count` are OpenAlex assertions, not independent counts.
- **Semantic Scholar:** DOI lookup returned 404; title search returned HTTP 429. **Google Scholar:** redirected to `google.com/sgsync` “Verifying…” (bot gate); no Scholar results obtained.
- **X:** full timeline/login wall; only selected statuses via FxTwitter and third-party mirrors; edit history/deleted replies unavailable. Metrics are snapshots. The Bluesky `@cirnosad.bsky.social` feed is a third-party mirror (“Reposted with permission”), not independent corroboration.
- **Forums/social:** Pakistan Defence Forum returns Cloudflare 403; Wayback CDX has no capture; its attachment is unverified. 4plebs direct access 403 (reader proxy used); Endchan/Palanq accessible. PubPeer 403. Fatcat timed out. Web-search backends were intermittently rate-limited and produced synthesised prose; primary API/file checks were preferred.
- **Substack:** archive API accepts `limit=25` (not 50); public archive contains only 2 posts; no search/post about the paper.
- **No access:** private Zenodo revision history, owner account details, deleted X posts/edits, and any unpublished reviewer reports.

### 9.3 Confidence

| Judgment | Confidence | Basis |
|---|---|---|
| Record fields, identifiers, dates, file size, checksums, one-version status, owner display “Deleted user”, no license | **High** | Direct Zenodo/DataCite/OAI/HTML/PDF/checksum evidence |
| File integrity and byte-identity of current, local, and Wayback copies | **High** | MD5/SHA-256 and `cmp` across three copies |
| Exact titles/quotes/dates of citing works and their mismatch | **High** | Downloaded citing PDFs and Zenodo metadata |
| Citation graph discrepancy (0/4/2) and 410/duplicate DOI relations | **High** for captured snapshots; **Medium** for completeness as indexes may update | Primary APIs; current snapshot only |
| No post-publication update | **Medium–High** | Timestamps + Wayback + one version; public revision log 403, so staff-side changes cannot be excluded |
| Owner account deletion/anonymisation (vs display name only) | **Medium** | “Deleted user” profile + 404 + comparison record; deletion date/reason unknown |
| Absence of other reviews/copies | **Medium** | Broad but bounded searches; X login wall, PubPeer/forum blocks, search rate limits |
| Intent, identity, protected traits, private facts | **Not assessed** | Out of scope; no inference made |

---

## 10. Bottom-line recommendation

Treat Zenodo `18109461` as a **self-published, unlicensed, pseudonymous working paper with a stable but minimal record and no demonstrated independent validation**. The record is safe to cite as the version of record for the PDF using the Zenodo citation and hash, but **do not** present it as peer-reviewed, institutionally affiliated, or accompanied by code/data/responses; **do not** repeat the public “fine-structure solved” claim or the Zaiken “Exact Analytic Derivation” title/result. Any downstream citation count should distinguish Zenodo broker (0), DataCite (4 declared relations = 2 Zaiken works via version pairs), and OpenAlex (2 works, one critical and one misstating the paper). Record metadata should be treated as frozen: the owner appears as “Deleted user,” and no errata/version update exists.
