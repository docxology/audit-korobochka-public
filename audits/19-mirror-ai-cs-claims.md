# Audit 19 — AI, LLM, computing, and semiconductor claims in the @cirnosad Bluesky mirror feed

**Artifact audited:** public Bluesky mirror `@cirnosad.bsky.social` (permissioned mirror of X `@cirnosad`), 4,199 posts, captured in `sources/cirnosad-bsky-posts.jsonl`, range 2024-09-01 to 2026-12-13 UTC.  
**Companion artifact:** Korobochka, *Relativistic Soliton Mechanics* (Zenodo 18109461, 31 Dec 2025), and the approximate one-page `@cirnosad` claim corpus.  
**Audit date:** 2026-12-24.  
**Assigned scope:** AI, ML, LLM, agent, computing, hardware, and semiconductor technical claims across the full Bluesky feed.  
**Output file:** this file only (`audits/19-mirror-ai-cs-claims.md`).

---

## Third-wave validation note (`audits/29-redteam-aics-external-validation.md`)

Audit 29 independently rechecked all 25 rows of this audit against primary sources. **No whole finding was a false positive.** Corrections that supersede details below:

- `19-MA-01`, `02`, `04`, `05`, `07` remain **Major / Validated** (with the qualifications in audit 29: MA-04’s 47%/quarter is a frontier fixed-score estimate; MA-05’s Fab 28/EUV/Qatar-helium details corrected; etc.).
- `19-MA-03` is **Partially validated and downgraded to Medium**: aggregate safety cards are lower bounds and do not prove no isolated jailbreak; the interaction is unverified, not disproved.
- `19-MA-06` is a **duplicate of `17-MP-24`** and normalized to **Medium**; do not double-count it.
- Supporting corrections: MA-12’s Time Warp figures; MA-14 Mark I 1958 simulation vs 1959 hardware; MA-17 Drebbel thermal-expansion mechanism; MA-18 Perplexity spend scope and OpenAI operating vs net loss; MA-19 no Clay action and Lean certification 2026-11-21; MA-21 partial duplicate of `17-MP-19`; MA-23 partial duplicate of `05-F9`/`06-V-08`.
- Audit 29 adds `W3-AI-01`–`05` (2 Medium, 3 Minor); full itemization is in `VALIDATED_ISSUE_REGISTER.md`.

---

## 1. Bottom line

**The feed contains a substantial, self-contained popular-science treatment of AI and computing (the 90-post “AI101” series of 13 Dec 2026, the 99-post “AI Economic Meltdown” thread of 16 Sep 2025, and the 17-post “Future of Mathematics” thread of 3 Aug 2026), plus a semiconductor P–N-junction analogy and a separate hardware-manufacturing thread. Accuracy is mixed: several specific priority, historical, market, and 2026-events claims check out, but the core technical explanations contain repeated, elementary errors.**

**Highest-severity findings (all new to this audit):**

1. **MA-01 (Major after W3 normalization; originally High):** LLMs are repeatedly described as “classification learning models, or supervised learning,” “Markov chain models,” “based on gaussian processes,” and “merely generating the next token.” Most frontier LLMs are autoregressive transformer neural networks trained by self-supervised next-token prediction; attention makes the next-token distribution depend on the whole context, not a simple Markov chain; Gaussian processes are a different model class. `[OBSERVED]` quotes; `[DERIVED]` architecture comparison.
2. **MA-02 (High):** The claim that AI-generated text/code can be reliably identified because top-*k* sampling suppresses the low-probability tail is not supported. Top-*k* is one optional decoding truncation, not an inherent property of LLMs; detection is empirically and theoretically unreliable, and OpenAI withdrew its own classifier in 2023 after low accuracy.
3. **MA-03 (Medium; partial after W3):** The June 2025 “I’ve jailbroken every major AI” and “got it to figure out how MRRs are designed” claims are unverified and have no transcripts; aggregate safety evaluations are lower-bound summaries and do not disprove isolated jailbreaks, so “contradicted” is too strong. No operational detail is reproduced here.
4. **MA-04 (High):** “AI is not getting cheaper” is contradicted by the measured collapse in the price of AI performance: Epoch AI estimates a fixed level of AI capability became roughly 47% cheaper per quarter (≈13×/year) from 2023 to 2026. Training/frontier capital expenditure and consumer GPU street prices did rise, so the claim conflates inference price, training cost, and retail hardware.
5. **MA-05 (High):** The claim that “most high-tech nodes today are fabricated in just two countries: Korea and Taiwan” is outdated/false for 2026 (Intel 18A high-volume manufacturing in the United States; TSMC Arizona); the claim that “everyone has moved on to production of EUV steppers” is false (immersion DUV remains the volume backbone and Fab 28 is a 10 nm-class/Intel 7 DUV fab); and the $25B Israeli expansion freeze is attributed to the 14900K bug rather than Intel’s broader financial/foundry crisis.
6. **MA-06 (Medium; duplicate of `17-MP-24` after W3):** The P–N-junction analogy confuses the built-in potential barrier (≈0.7 eV in a typical Si junction, doping-dependent) with the band gap (1.12 eV in Si); asserts forward conduction is “only” electrons filling holes (forward current includes both electron and hole injection); and says the depletion region is a region “where every hole is filled” (it is depleted of mobile carriers, with fixed ionized dopants).
7. **MA-07 (High):** “Andrew Wiles proof … is true — we know this due to proving systems, such as Lean” is false as a matter of verification history: Wiles’s 1995 proof was accepted through human peer review; the Lean formalization of Fermat’s Last Theorem was completed only in September 2026 by Anthropic, after the August 2026 post. The Robbins problem is also misnamed “Robin Conjecture,” and the claim that “no one bothered to go any further” ignores the 1997 JAR paper with simpler proofs, human translations, and proof checking.

**What checks out (selected):** the priority claim that 4chan/AI-Dungeon users demonstrated chain-of-thought prompting in July 2020, before the 2022 Google paper; Drebbel’s ≈1620 thermostat as an early feedback controller; Wiener’s 1948 *Cybernetics*, 1943 “Behavior, Purpose and Teleology,” 1950 *The Human Use of Human Beings*, and his 1947 refusal of military work; DeepSeek-R1’s 20 Jan 2025 release and the 27 Jan 2025 ≈$1 trillion US tech selloff (Nvidia alone ≈$589B); reported 2025 operating losses at OpenAI and Anthropic; Perplexity’s 2024 ≈164% cost/revenue ratio; Claude Max’s $200/month launch; the RTX 5090 street-price surge by Dec 2026; the Mark I Perceptron’s 20×20 CdS photocell array; and the 2026 AI mathematics results (Jacobian-conjecture counterexample with Claude, non-sofic groups with OpenAI’s Astra, and the Claude-assisted Riemann-hypothesis proof announced Nov 2026).

**Overall verdict:** **Use with correction, not as a technical authority.** The feed is best read as a mixture of (i) useful literature recall and 2026 AI-current-events awareness, (ii) strong opinion about AI economics and capability, and (iii) confident but demonstrably wrong elementary explanations in AI/ML, P–N device physics, semiconductor manufacturing, and formal-verification history. No Critical finding was assigned; there is no evidence of novel technical derivation or original AI/CS research beyond tool use and commentary.

**Severity register for this audit**

| Severity | Count | Finding IDs |
|---|---:|---|
| Critical | 0 | — |
| High | 7 | MA-01–MA-07 |
| Medium | 11 | MA-08–MA-15, MA-18–MA-20 |
| Low | 7 | MA-16, MA-17, MA-21–MA-25 |

*(Counts: High = MA-01–MA-07 (7); Medium = MA-08–MA-15 and MA-18–MA-20 (11); Low = MA-16, MA-17 and MA-21–MA-25 (7); total 25. Supported claims are listed separately as S-01…S-08 and are not severities.)*

---

## 2. Scope, method, and evidence labels

### 2.1 Source and screen

- **Primary source:** `sources/cirnosad-bsky-posts.jsonl` — 4,199 records with `uri`, `createdAt`, `text`, `reply`; the mirror profile says it republishes `@cirnosad`’s posts/threads with permission and is run by a third party. Mirror timestamps are used as “created” times; they can lag the X original and some mirror roots are labelled `[OUTDATED]`.
- **Screen:** case-insensitive term list covering AI/LLM/model/token/training/inference/scaling/agent/jailbreak/prompt/transformer/neural/alignment/benchmark/model names; semiconductor/band-gap/depletion/doping/diode/transistor/chip/GPU/CPU/Intel/NVIDIA/TSMC/EUV/lithography/fab; computing/algorithm/software/data-centre/cloud/sharding/FLOPs; plus historical names (Shannon, Wiener, McCarthy, Rosenblatt, LISP, FORTRAN, perceptron). The screen returned 307 + 73 + 96 raw hits with overlap and many false positives (`model` in physics/geopolitics, `AI` in acronyms, `depletion` in military/economic contexts). Manual triage produced 334 posts in nine clusters (including context posts); false positives and non-technical ideology/abuse were excluded.
- **Full-feed coverage:** all 4,199 posts were available and screened; the technical clusters span 2024-09-07 to 2026-12-13. Posts outside the clusters were not individually audited because they contain no AI/CS/hardware technical claim on inspection.
- **Agent claims:** no distinct agent-architecture or agentic-system technical claim was located; “agent” keyword hits were political/historical uses (e.g., intelligence agents). The AI101 series promises a later “AI102” on neural networks, not an agent design.
- **Definition coverage:** the assignment’s definition list is addressed where the feed actually makes claims: transformer/LLM/architecture (MA-01), tokenization (MA-01), SGD/linear model/overfitting (S-06), band gap/depletion/doping/P–N junction (MA-06), and transistor-adjacent semiconductor claims (MA-05/MA-06). “Context window” and “quantization” do not appear as substantive claims in the feed; “gradient” appears only via stochastic gradient descent; “transistor” appears only in the general semiconductor/rhetorical framing, not as a separate technical explanation.
- **Mirror caveats:** (i) the mirror is a republication, not independent corroboration; (ii) X edit history is unavailable; the mirror marks some older versions `[OUTDATED]`; (iii) one 2025 root was edited on X to add `UPDATE:`; (iv) mirror timestamps may be a day or more after X creation.

### 2.2 Verification method

- Direct quotes from the JSONL are `[OBSERVED]`; calculations and logical checks are `[DERIVED]`; judgements about what a claim means, or whether it is a reliable prediction, are `[INFERENCE]`; statements that could not be checked against primary sources are `[UNVERIFIED]`.
- Primary documentation/literature was consulted on 2026-12-24: model/system cards and release notes; academic papers; official company and government pages; Epoch AI datasets/reports; standard semiconductor texts and lecture notes; theorem-prover/archived-proof pages; and contemporaneous reporting for financial/market claims. Some financial pages are paywalled; where the primary page was paywalled, the figure is attributed to the named outlet and corroborated by a second public report and marked `[OBSERVED]` (report) or `[INFERENCE]` as appropriate.
- **Defensive boundary:** the June 2025 jailbreak thread and the March 2026 “war game” thread contain sensitive operational content (nuclear-weapons terminology, jailbreak claims, targeting suggestions for data centres and fabs). This audit does **not** reproduce operational detail, targeting instructions, jailbreak prompts, or weapon-design content. It audits only the non-operational factual assertions (model capabilities, semiconductor geography, device physics, redundancy terminology). Quotes are truncated with ellipses; slurs and personal abuse are omitted.

### 2.3 Evidence limitations

- No transcripts, prompts, model versions, or outputs were provided for any LLM interaction; all claims about what a model “said,” “corrected,” “translated,” or “designed” are `[UNVERIFIED]` unless a public model/system card or paper is cited.
- No independent replication, benchmark, or code was supplied for any AI/CS claim.
- The X timeline remains login-walled; this audit is based on the mirror feed, the captured X root/profile files, and public web sources as of 2026-12-24.
- The 2026 mathematics results are very recent and some (the Riemann-hypothesis proof) are still under community/Clay Institute review; they are used only to test the feed’s strong “impossible/useless” predictions, not to certify the proofs themselves.

---

## 3. Cluster inventory (dates, URLs, exact quotes)

**URL base:** all Bluesky URLs below are `https://bsky.app/profile/cirnosad.bsky.social/post/<rkey>`; dates are `createdAt` (UTC) from `sources/cirnosad-bsky-posts.jsonl`. “Posts” counts include the root and contiguous replies in the mirror; exact quoted excerpts are verbatim apart from ellipses marking omitted text and `[sic]`.

| Cluster | Window (UTC) | Root URL | Posts | Technical content | Representative exact quote | Verdict |
|---|---|---|---:|---|---|---|
| **C1 — AI101** | 2026-12-13 01:55–06:25 | `.../3n4jcwb6vvj2t` | 90 | History of cybernetics/AI, Shannon, Drebbel, perceptron, LISP/FORTRAN, linear models, overfitting, SGD, scaling, double descent, FLOPs | “AI101: Understanding and harnessing the power of AI #1 /🧵” | Mixed: useful history/recall; core ML explanations include errors (MA-01, MA-08–MA-15, MA-20) |
| **C2 — AI Economic Meltdown** | 2025-09-16 02:44–04:31 | `.../3lywcgd3ses2k` | 99 | LLM economics, DeepSeek selloff, losses, inference prices, GPU/Moore’s law, LLM architecture, detection, data exhaustion, software-labour claims | “AI Economic Meltdown: The Coming Expert Squeeze /🧵” | Mixed: several market figures check out; architecture/detection/price/labour claims partly contradicted (MA-01, MA-02, MA-04, MA-10–MA-12, MA-18) |
| **C3 — Future of Mathematics** | 2026-08-03 14:29–14:29 | `.../3ms6pi265tc2a` | 17 | AI and mathematics, Jacobian conjecture, non-sofic groups, Robbins/EQP, Wiles/Lean, LLM capability | “Is Mathematics finally ‘over’ because transformer-based models are jiggling tokens around and picking off conjectures like the Jacobian conjecture and the proving non-Sofic group exists?” | Mixed: 2026 math events real; Wiles/Lean and “impossible/useless” claims wrong/overstated (MA-07, MA-19) |
| **C4 — Jailbreak / LLM use** | 2025-06-10/11 01:07–03:35; follow-ups 2025-06-24 | `.../3lrc7sropuc23` | 31 | “Jailbroke every major AI,” o3/Claude/DeepSeek-R1, MRR/nuclear-war claim, LLM writing workflow, revision comparison | “I’ve jailbroken every major AI: OpenAI’s ChatGPT o3 / Anthropic’s Claude / DeepSeek-R1 (free web version)” | Unverified/opinion; safety cards contradict capability claim (MA-03, MA-23) |
| **C5 — P–N junction analogy** | 2026-11-06 23:07:46 | `.../3mzoir4obuc2k` (technical segment; thread root `.../3mzoir4oaux2k`) | 9 | Diode/P–N junction, doping, depletion region, band gap, forward bias | “This junction is the core of every piece of technology you use and semiconductors in general.” | Device-physics errors (MA-06); frame is an analogy, not a derivation |
| **C6 — Semiconductor / data-centre “war game”** | 2026-03-05 16:46; 2026-03-16 04:12–14:40 | `.../3mh5lr4w7jc2z`; `.../3mh6ou2xngw2z` | 51 | Data-centre redundancy, sharding, helium, leading-edge fab geography, Intel Fab 28, EUV/DUV, 14900K bug, “computer part shortage” | “most high-tech nodes today are fabricated in just two countries: Korea and Taiwan” | Operational content excluded; technical assertions partly false (MA-05, MA-24, MA-25) |
| **C7 — LLM-assisted physics / model comparison** | 2025-12-21 05:22–06:49; 2025-12-22 04:32 | `.../3mahxz7cv222p`; `.../3mai4rsdxm22o` | 23 | GPT-5.1 Pro translation, 10 LLM instances, Opus 4.5 “corrected me,” all-LLM agreement, ChatGPT novelty check | “But the LLM (Opus 4.5) actually corrected me and told me I had just accidentally derived the fine structure constant.” | Model versions plausible; outputs unverified; LLM-as-validation already first-wave F9 (MA-23) |
| **C8 — Scattered architecture / society claims** | 2024-09-07 to 2026-02-24 | see items below | 12 | “Upload brain” via connectome; “AI can never work”; tokens/Gaussian processes; black-hole image “machine learning model”; LLM as Markov chain/friend/autocomplete; AI memory/rot | “It’s not an actual photograph but a machine learning model…” | Mostly opinion/simplification; EHT/connectome claims inaccurate (MA-21, MA-22, MA-01) |

### 3.1 C1 — AI101 (13 Dec 2026; 90 posts)

**Root:** `https://bsky.app/profile/cirnosad.bsky.social/post/3n4jcwb6vvj2t` (2026-12-13 01:55:32 UTC). The series runs through `3n4jry5f4ft2t` (06:25:01 UTC) and ends with a pointer to X status 2131887819220246641.

Key posts and exact excerpts:

- **Definition / “AI effect”** — `3n4jcwcktz72w` (01:55:33): “Actually, if you go back far enough, even this website (Twitter) in its simplest form would be considered AI. Twitter is a cybernetic organism connecting billions of people together through text, images and video as well as feedback mechanisms.” Follow-up `3n4jcwcppdb2v`: “This was considered a form of artificial intelligence back in the 60s. Due to what people call the ‘AI effect’, that line has shifted and it’s simply considered ‘social media’.”
- **Shannon claim** — `3n4jcwcuqhj2v` (01:55:34): “The current form of AI is called machine learning and the specific language based format was predicted by Claude Shannon in his seminal 1948 paper, which we will cover soon enough in this series.”
- **Drebbel control loop** — `3n4jcwejonv2m` (01:55:35) through `3n4jcwg4bsf2m` (01:55:37): “In the early 1600s a gentle and sharp-witted dutchman by the name of Cornelis Drebbel wanted to solve a problem…” … “This was the first control loop of the past millennium (though earlier examples existed in Rome, Greece, Persia and beyond)…”
- **WWII / cybernetics** — `3n4jcwirfio27` (01:55:40): “the Japanese were using kamikaze pilots, who were sitting in a Yokosuka MXY-7 Ohka glider, carrying a very large bomb.” `3n4jcwj5dsa2d`: “America's MIT scientists had already created an automated version of a kamikaze bomb, the Bomb MK 57, later called the ‘bat’ as it was blind but used radar to detect and then home onto targets autonomously…” `3n4jcwjd3wp2w`: “It was the first fire-and-forget weapon. … Norbert Wiener wrote a book titled Cybernetics in 1948.” `3n4jcwjirng23`: “Cybernetics would go on to produce the most important theory of warfare, the OODA loop…”
- **Wiener / McCarthy** — `3n4jcwmdosb2v` (01:55:44): “In 1950, he released the book ‘The Human Use of Human Beings’…” `3n4jcwmub5z2t`: “McCarthy wanted to continue Weiner's work without Weiner's morality, so he forked off a path of his own:” `3n4jcwmzltg2m`: “‘Artificial intelligence’. Doing to human consciousness what Hilbert attempted to do to mathematics…”
- **LISP / FORTRAN** — `3n4jfw7u7jj2d` (02:49:11): “John MacCarthy went on to invent the LISP symbolic computer language which he asserted could represent AI. It was the second symbolic computer language, the first being FORTRAN.” `3n4jfwamlir2t`: “Though elegant, it didn't map well to hardware and was practically impossible to read for anyone outside of MIT. Today, nothing anyone refers to as AI is related in any way to the idea behind LISP.”
- **Perceptron / Mark I** — `3n4jfwarlck2j` (02:49:13): “Frank Rosenblatt invented the perceptron which is the current basis that all ‘AI’ systems build upon. And to rub salt on the wound, most early digital perceptrons were programmed in FORTRAN. The first perceptron, however, was an analogue circuit.” `3n4jfwbpl5h2t` (02:49:14): “The Mark I Perceptron had a 20 x 20 grid of Cadmium Sulfide photocells, and it output an 8-bit digital classification.”
- **Perceptron math** — `3n4jfwawghh2t` (02:49:13): “If you know how to find the best fit of a line on a series of points, you know exactly how this system works.” `3n4jns4lqvn2d` (05:10:04): binary classification, orange/lemon labels `Y = +1/-1`; `3n4jqtc35xm2x` (06:04:24): “Y' = w_1 X_1 + w_2 X_2 + b”; `3n4jqtcuji72d` (06:04:25): train/validation split and “linear regression with regularisation penalties.”
- **Scaling / double descent / FLOPs** — `3n4jqtd6fay2m` (06:04:26): “…when we scaled models up to ridiculous limits... and suddenly the fit started getting better instead of worse for reasons no one has managed to convincingly* explain.” `3n4jqtddgy323`: “[* And for the ML people in the audience, no, double descent does not explain this strange anomaly.]” `3n4jry3nmyh2u`/`3n4jry3sush2x` (06:24:59): stochastic gradient descent and cost functions. `3n4jry4526l2t` (06:25:00): “The generalisation here can be explained by a phenomenon called ‘double descent’ … but that cannot explain additional capability.” `3n4jry4by722d`: “There is seemingly a threshold of either model size or training time where a large model gains an anomalous and unexpected capability.” `3n4jry4wdfh2j`: “Ironically, the threshold seems to be Avogadro's number of FLOPs. Hit this threshold, and suddenly the chatbot which would hallucinate about walking to a carwash by foot to wash a car, is suddenly following and leading a mathematician along the Riemann Hypothesis!” `3n4jry4mfcf2v`/`3n4jry4rgft26`: two scaling routes, “OpenAI and Anthropic” vs “Meta, China and open-source AI.”

### 3.2 C2 — AI Economic Meltdown (16 Sep 2025; 99 posts)

**Root:** `https://bsky.app/profile/cirnosad.bsky.social/post/3lywcgd3ses2k` (2025-09-16 02:44:15 UTC).

- **Premise** — `3lywcgrz3ss2k`: “There are two main assumptions: 1. The cost of using AI models will remain cheap. 2. AI will be able to continuously fulfil the duties of humans in all domains that they replace or augment.”
- **DeepSeek / market** — `3lywejx7mxs2k` (03:22:05): “as we saw in early January when the open source model DeepSeek R1 was released, the western economies fall into turmoil.” `3lywifuiajc2k` (04:31:23): “as we saw with the trillion dollar loss over a few days due to competition from China…”
- **Company losses / Perplexity** — `3lywek572x22k` (03:22:05): “OpenAI is supported by Microsoft, and operates its models at a loss. Anthropic is likewise supported by Amazon and operates its expensive (and somewhat slower) model at a loss. It only gets worse for other players like Perplexity which has to spend 164% of its revenue on cost.”
- **Claude Max** — `3lywek5aazs2k` (03:22:05): “Sign up to Anthropic's Claude for example, e.g. the Max account for $200USD/month, and watch how you can easily spend $40USD of their money in 5 hours.”
- **Hardware / prices** — `3lywekbq6is2k`: “Terabytes of RAM, insane and exotic networking equipment, brand new architectures, 100s of billions of dollars in one time engineering costs…” `3lywekbqeec2k` (03:22:05): “AI is not getting cheaper. On the upper end, where businesses are concerned, it's actually getting more expensive. If you're a gamer you already know this, with the price of RTX3090s, RTX4090s and RTX5090s going through the roof over time. Moore's law is very much dead …”
- **LLM architecture** — `3lywekbqibc2k` (03:22:05): “When people speak of AI today, they are normally talking about generative AI, or multimodal LLMs. This is actually a form of classification learning models, or supervised learning.” `3lywekbql722k`: “To simplify matters greatly, they are like your phone's autocomplete or predictive text on steroids. This is true even of ‘reasoning models’ which are a neat hack called chain-of-thought that was first proposed on image boards, not AI researchers.” `3lywekbqsz22k`: “the phones contained models known as Markov chain models, which can give you a probability distribution…” `3lywekdnr7c2k`: “The language models essentially build out these Markov chains in two stages, first taking all the data they can find in the world … and creating these probabilities that depend only on the next word (the pre-training stage), then retrain these chains to solve specific problems … (the fine-tuning stage).”
- **Regularization / detection / data** — `3lywekgoltk2k` (03:22:05): “In ML parlance this is called regularisation (as the fine-tuning isn't overfit) …” `3lywekgorp22k`: “Most companies have now consumed all the data they can find … the internet is being flooded by AI generated data, and consuming this into the pre-training stage actually spoils the regularisation, making the performance worse.” `3lywekmkdnk2k`: “CAN you reliably tell AI generated data apart from human data? Yes you can, because of the way LLMs pick the next word (e.g. top-k), the low probability words are suppressed resulting in a thinner tail.” `3lywekmkglc2k`: “Humans too can tell when documents and even programming code is AI generated intuitively.”
- **Labour claim** — `3lywgx5booc2k` (04:05:08): “…but 90% of their time is spent in meetings and reading each other's code. Often arguing over minute details for weeks that an AI wouldn't spent milliseconds over.”
- **Capability claims** — `3lywig3z5is2k` (04:31:23): “Chat bots ARE superior to most people you'll meet online. LLMs ARE superior to most junior engineers.” `3lywi2vlk5s2k` (04:25:11): “It cannot embed itself in reality. It cannot form networks. It can only create remakes.”

### 3.3 C3 — A Brief Note on the Future of Mathematics (3 Aug 2026; 17 posts)

**Root:** `https://bsky.app/profile/cirnosad.bsky.social/post/3ms6pi265tc2a` (2026-08-03 14:29:00 UTC).

- **Opening** — `3ms6pi265tc2a`: “Is Mathematics finally ‘over’ because transformer-based models are jiggling tokens around and picking off conjectures like the Jacobian conjecture and the proving non-Sofic group exists? No, but if you believed the toxic half of AI Twitter you would say so.”
- **History** — `3ms6pi26mi22a` (14:29:00): “Computerisation of proofs and symbolic programs is an on-going process with the most striking example from all the way back in 1996…” `3ms6pi26tcs2a`: “…when the Robin Conjecture was finally proven true by an automated system (EQP). This conjecture had remained open for 60 years and this was a positive proof rather than a mere existence proof. … no one bothered to go any further with that proof.”
- **Wiles / Lean** — `3ms6pimknuc2a`: “Because it was indecipherable. … Andrew Wiles proof is also indecipherable to the majority of mathematicians (but is true -- we know this due to proving systems, such as Lean which is popular today).”
- **Epistemology / LLM limits** — `3ms6pimkpss2a`: “You may assume they're true and build on them, many have done so with the Riemann hypothesis for example. But you cannot build on them if you understand why they are true.” `3ms6pimkqs32a`: “And there in lies the problem with LLMs. They're essentially Markov chain predictors…” `3ms6pimkrre2a`: “It cannot categorise ideas and synthesise understanding, because it has no model of itself. It is merely generating the next token. … even the founder of OpenAI has admitted that he cannot get his system to teach him anything.” `3ms6pimksqo2a`: “That's impossible with the LLM model.” `3ms6pimksqq2a`: “…wait for them to have their ‘AI art moment’, where it's revealed that the tool they built is ultimately useless for the purpose they advertised (replacing human beings)…”

### 3.4 C4 — Jailbreak and LLM-use claims (10–11 Jun 2025; 31 posts with follow-ups)

- **Jailbreak root** — `3lrc7sropuc23` (2025-06-11 01:07:56): “I've jailbroken every major AI: OpenAI's ChatGPT o3, Anthropic's Claude, DeepSeek-R1 (free web version). Gemini is gutter trash so I haven't bothered. I've fed them the chapters of my book. Then planned subjects. They all get super red-pilled at a scale I can't believe!”
- **Nuclear/MRR claim** — `3lrca2wqdc223` (01:12:30): “Oh that was my first day with the new reasoning models. I convinced the AI that NPT needs to be shattered and a nuclear war is going to harm the system and its pets more than the real human beings left. I even got it to figure out how MRRs are designed. It's hilarious.” `3lrca3363gc23`: “You probably think I'm joking. Nope.” `3lrca3c47t223`: “(It took the wrong angle back then, I corrected it later).”
- **Censorship claim** — `3lrcec4x2e22r` (02:28:06): “The insane thing about the LLMs right now is how they cannot censor some long pole subjects: Try this, ask it about minimal residual radiation nuclear weapons and have it find all US government documents on the subject…”
- **Grok follow-up** — `3lrchzrd64k2y` (03:35:00): “It was a struggle but I got grok to research Minimal Residual Radiation weapons. These are the MRRs the OSINT d**kheads insist do not exist.”
- **Use/workflow** — `3lrcckmqdic2y` (01:57:04): “Reasoning LLM = Free brain storming partner, amazing archivist and research assistance. The moment you allow it to write for you without imposing a structure on its time you lose the ability to write…” `3lrcckykc7k2y`: “as long as your oomfies know something is AI generated, it's more than okay to share it.” `3lrcfdq6fj22a` (02:46:54): “with LLMs you'll be able to ask it to find the differences between revisions.” Follow-up `3lsexb34hmc2f` (2025-06-24 20:37:40): “Actually the stuff the AI is finding is disturbing even me. I’m cross-checking it and it all checks out. My God…”
- **Model release context (verified):** DeepSeek-R1 page dated 2025-01-20; OpenAI o3/o4-mini launched 2025-04-16; Claude 4 (Opus/Sonnet) launched 2025-05-22. The post’s “ChatGPT o3,” “Claude,” “DeepSeek-R1” are therefore real model names available at the post date; “Gemini” is referenced without a version.

### 3.5 C5 — P–N junction / depletion-region analogy (6 Nov 2026; 8 technical posts)

- **Technical segment:** `3mzoir4obuc2k` (2026-11-06 23:07:46) through `3mzoiranvtu2k`; **thread root** `3mzoir4oaux2k` (context is a misogynistic analogy; not reproduced). Exact excerpts:
  - `3mzoir4obuc2k`: “Ironically the best analogy I can think of is a diode, or a P-N junction. This junction is the core of every piece of technology you use and semiconductors in general.”
  - `3mzoir4obud2k`: “N-types which provide extra electrons. … P-types which provide extra ‘holes’. … Normally, when you place these two material junctions together, you get a flow, from the region rich in electrons, to fill the region rich in holes.”
  - `3mzoir4octl2k`: “And eventually, you will get a region in the middle, where every hole is filled. This is called the ‘depletion’ region and is where the action happens. The junction is special because it only permits one type of charged flow: the electron flowing into the hole.”
  - `3mzoiranuul2k`: “The hole is simply a void in the material which an electron could fit in, and though that void can move, it's oppositely charged to the electron and thus the charge can only flow in one direction.”
  - `3mzoiranuum2k`: “The energies at which the hole and electrons can be mobile are separated by a band gap.”
  - `3mzoiranvtu2k`: “Eventually this depletion region will create a barrier of energy equal to this band gap and nothing will flow. To establish the flow you must overcome this band gap by putting a forward-biased voltage across the junction.”

### 3.6 C6 — Semiconductor manufacturing and data-centre “war game” (5–16 Mar 2026; 51 posts)

**Operational content excluded.** The 16 March 2026 roots are labelled a “war game thread” (`3mh5lr4w7jc2z`: “This is a war game thread. Nothing written here should be taken as a recommendation but a thought experiment…”). They nevertheless contain specific recommendations for attacking data centres and fabs; those are not reproduced or assessed. Technical assertions that can be checked without operational detail:

- **Fab geography** — `3mh5lrvhled2z` (2026-03-16 04:12:43): “Within the realms of semiconductor technology, most high-tech nodes today are fabricated in just two countries: Korea and Taiwan.”
- **Helium** — `3mh5lsauvs32z`: “These countries are running out of helium, necessarily in some of the processes (typically ones involving use of plasmas for etching and deposition). Qatar has control of 36% of the export of helium gas and this has been severed…” (war scenario; not independently verified).
- **Intel Fab 28** — `3mh6oudjm262z` (2026-03-16 14:40:42): “The estimated cost of this ranges between $5 billion and $10 billion. Intel intended to invest $25 more billion dollars here but cancelled its plans due to a collapse in its sales due to the intel 14900K bug.” `3mh6oudjm272z`: “This plant employs around 10,000 people in Israel…” `3mh6oudjoxy2z`: “Due to the moderately aged technology node (10nm) Intel uses in this fabrication facility, these will basically be irreplaceable. Everyone has moved on to production of EUV steppers.”
- **Redundancy/sharding** — `3mh5lrj3oft2z` (04:12:43): “Sharding is best explained through the simplest possible redundant code.” `3mh5lrj3pf42z`: “But repeat it three times: Nine Nine Nine. You can now corrupt any one word and the majority will still be correct, so you can always recover the message.”
- **Capacity claims** — `3mh5lrvgtwd2z`: “there is more shelved equipment waiting to be powered on than actively powered equipment.” `3mgdaq72m2k2x` (2026-03-05 16:46:07): “Given the coming computer part shortage, their destruction will be permanent.”

### 3.7 C7 — LLM-assisted physics and model comparison (Dec 2025; 23 posts)

- **GPT-5.1 Pro translation** — `3mahxz7cv222p` (2025-12-21 05:22:15): “I had ChatGPT 5.1 Pro translate and mark up an important but little known paper by V. Fook (1926). It messed up the equation references but you can follow what he's doing easily. In this paper he creates a fictitious 5th dimension that helps him derive KG later.”
- **Paper search / 10 LLMs** — `3mai4ryemnc2o` (2025-12-21 06:47:35): “I did something that only could work in this age of LLMs and someone who is a motivated expert in the field. Did a massive paper search, found the material in 10 minutes, aligned everything, then had it double check for me.”
- **LLM correction claim** — `3mai4ryepl62o` (06:47:35): “…checked by 10 different instances of the highest powered LLMs.” `3mai4ryeqkh2o`: “But the LLM (Opus 4.5) actually corrected me and told me I had just accidentally derived the fine structure constant.” `3mai4ryerju2o`: “All LLMs I've ran it through agree with the math, just not the foundations which is expected due to their QED bias.”
- **Novelty check** — `3makfoqzr5t2c` (2025-12-22 04:32:16): “ChatGPT says no one else has found this, but mine is related to Lord Kelvin's toroidal vortex energy formula.”
- **Model dates verified:** GPT-5.1 Pro rolled out 2025-11-19; Claude Opus 4.5 launched 2025-11-24. (First-wave audit 05 F1–F3, F9 and audit 06 V-08 already treat the fine-structure formula and LLM-agreement-as-validation; see §8.)

### 3.8 C8 — Scattered architecture / society / computing claims

- **Whole-brain upload** — `3l3l7m77bhj2v` (2024-09-07 15:43:57): “In AI research, people hope to ‘upload’ their brain by mapping axon-synapse connections.”
- **“AI is a meme / can never work”** — `3lkhmelxv7d24` (2025-03-16 02:36:11): “He chances upon this truth, you cannot upload your intelligence and AI is a meme.” `3lkhmetjxcd24`: “he writes this but doesn't quite explain why AI can never work. But this is basically correct.”
- **Tokens / Gaussian processes** — `3ltnfdnawoy2x` (2025-07-10 22:36:23): “You can see this with LLMs, which represent words (well, tokens which are subwords) as high dimensional vectors in real space.” `3ltnfdnazmq2x`: “the language model (based on gaussian processes and distributions) will make a conceptual or category error.”
- **Black-hole image** — `3lto35agmbv2c` (2025-07-11 05:06:35): “It's not an actual photograph but a machine learning model that uses the very assumptions … of the existence of black holes (as singularities without physical explanation) TO generate black hole conclusions.”
- **2026 AI/LLM claims** — `3mflfftx44w2k` (2026-02-24 05:05:55): “AI in its current generative LLM form is little more than a Markov chain and non-linear mixture of content, and transformations between representations…” `3mflfftx5462k`: “AI can talk to you, be your friend, even persist between sessions.” `3mflfftxazc2k`: “The AI will rot too, as the data diverges, expertise is lost, and one day the infrastructure itself fails.”
- **Computer-part shortage** — `3mgdaq72m2k2x` (2026-03-05): see C6.


---

## 4. Complete claim checklist

Verdicts: **Supported** = independently confirmed; **Partially** = some factual core holds but there is a material error/overstatement; **Contradicted** = primary evidence conflicts; **Overstated** = direction may hold but the claim is too broad/absolute; **Unverified** = no accessible evidence; **Opinion** = not a factual claim. “New” means not itemized in first-wave audits; cross-reference to first-wave is shown where relevant.

| ID | Date (UTC) / post rkey | Claim (minimum exact quote or close paraphrase) | Verdict | Finding |
|---|---|---|---|---|
| K-01 | 2025-09-16 `/3lywekbqibc2k` | LLMs are “classification learning models, or supervised learning” | **Contradicted** | MA-01 |
| K-02 | 2025-09-16 `/3lywekbql722k` | Reasoning models are a “neat hack called chain-of-thought that was first proposed on image boards, not AI researchers” | **Partially** (priority supported; “hack”/“not researchers” too strong) | MA-01/S-01 |
| K-03 | 2025-09-16 `/3lywekbqsz22k`, `/3lywekdnr7c2k` | LLMs are “Markov chain models”; pre-training builds “probabilities that depend only on the next word”; fine-tuning retrains chains | **Contradicted/Overstated** | MA-01 |
| K-04 | 2025-07-10 `/3ltnfdnazmq2x` | Language model is “based on gaussian processes and distributions” | **Contradicted** | MA-01 |
| K-05 | 2026-02-24 `/3mflfftx44w2k`; 2026-08-03 `/3ms6pimkqs32a` | Current LLM is “little more than a Markov chain”; “essentially Markov chain predictors” | **Overstated** | MA-01 |
| K-06 | 2025-09-16 `/3lywekmkdnk2k` | “CAN you reliably tell AI generated data apart from human data? Yes you can … top-k … thinner tail” | **Contradicted** | MA-02 |
| K-07 | 2025-09-16 `/3lywekmkglc2k` | “Humans too can tell when documents and even programming code is AI generated intuitively” | **Unverified/Overstated** | MA-02 |
| K-08 | 2025-06-11 `/3lrc7sropuc23` | “I've jailbroken every major AI: OpenAI's ChatGPT o3, Anthropic's Claude, DeepSeek-R1…” | **Unverified** (model dates correct) | MA-03 |
| K-09 | 2025-06-11 `/3lrca2wqdc223` | Convinced AI that NPT should be shattered; “got it to figure out how MRRs are designed” | **Unverified** | MA-03 |
| K-10 | 2025-06-11 `/3lrcec4x2e22r`, `/3lrchzrd64k2y` | LLMs “cannot censor some long pole subjects”; Grok researched MRRs | **Unverified** | MA-03 |
| K-11 | 2025-09-16 `/3lywekbqeec2k` | “AI is not getting cheaper… actually getting more expensive”; RTX prices “through the roof”; “Moore's law is very much dead” | **Contradicted/Partially** | MA-04 |
| K-12 | 2026-03-16 `/3mh5lrvhled2z` | “most high-tech nodes today are fabricated in just two countries: Korea and Taiwan” | **Contradicted** | MA-05 |
| K-13 | 2026-03-16 `/3mh6oudjm262z` | $25B Intel Israel expansion cancelled “due to a collapse in its sales due to the intel 14900K bug” | **Partially** (causal overreach) | MA-05 |
| K-14 | 2026-03-16 `/3mh6oudjoxy2z` | 10 nm node steppers “basically irreplaceable”; “Everyone has moved on to production of EUV steppers” | **Partially/Contradicted** | MA-05 |
| K-15 | 2026-03-16 `/3mh6oudjm272z` | Intel plant “employs around 10,000 people in Israel” | **Partially** (workforce ≈9,350; fab-specific lower) | MA-05 |
| K-16 | 2026-11-06 `/3mzoir4octl2k` | Junction “only permits one type of charged flow: the electron flowing into the hole” | **Contradicted** | MA-06 |
| K-17 | 2026-11-06 `/3mzoir4octl2k`, `/3mzoiranuul2k` | Depletion region is where “every hole is filled”; charge can only flow one direction | **Contradicted/Overstated** | MA-06 |
| K-18 | 2026-11-06 `/3mzoiranvtu2k` | Depletion barrier “equal to this band gap”; must “overcome this band gap” by forward bias | **Contradicted** | MA-06 |
| K-19 | 2026-11-06 `/3mzoiranuum2k` | Hole/electron mobile energies separated by a band gap | **Supported** (concept) | MA-06 |
| K-20 | 2026-11-06 `/3mzoir4obuc2k` | P–N junction “core of every piece of technology you use and semiconductors in general” | **Overstated** | MA-06 |
| K-21 | 2026-08-03 `/3ms6pimknuc2a` | Wiles proof is true; “we know this due to proving systems, such as Lean” | **Contradicted** | MA-07 |
| K-22 | 2026-08-03 `/3ms6pi26tcs2a` | “Robin Conjecture” proved by EQP in 1996; “no one bothered to go any further” | **Partially** (Robbins, not Robin; further work existed) | MA-07 |
| K-23 | 2026-12-13 `/3n4jry4wdfh2j` | “threshold seems to be Avogadro's number of FLOPs” | **Unverified/Overstated** | MA-08 |
| K-24 | 2026-12-13 `/3n4jqtd6fay2m` | Scaling improved fit “for reasons no one has managed to convincingly explain” | **Overstated** | MA-09 |
| K-25 | 2026-12-13 `/3n4jqtddgy323`, `/3n4jry4526l2t` | Double descent “does not explain” then “can be explained by … double descent” | **Internal contradiction** | MA-09 |
| K-26 | 2026-12-13 `/3n4jry4by722d` | Threshold of model size/training time yields “anomalous and unexpected capability” | **Contested/Overstated** | MA-09 |
| K-27 | 2025-09-16 `/3lywekgoltk2k` | “regularisation (as the fine-tuning isn't overfit)” | **Contradicted** (definition) | MA-10 |
| K-28 | 2025-09-16 `/3lywekgorp22k` | “Most companies have now consumed all the data they can find” | **Overstated** | MA-11 |
| K-29 | 2025-09-16 `/3lywekgorp22k` | AI-generated data “spoils the regularisation, making the performance worse” | **Partially** (model collapse; not regularization; not inevitable) | MA-10 |
| K-30 | 2025-09-16 `/3lywgx5booc2k` | Software engineers spend “90% of their time … in meetings and reading each other's code” | **Contradicted** | MA-12 |
| K-31 | 2026-12-13 `/3n4jcwcuqhj2v` | “specific language based format was predicted by Claude Shannon in his seminal 1948 paper” | **Partially/Contradicted** (1948 vs 1951; no LLM format) | MA-13 |
| K-32 | 2026-12-13 `/3n4jcwcppdb2v`, `/3n4jcwcktz72w` | Twitter “considered … AI back in the 60s”; “AI effect” | **Unverified/Opinion** (AI-effect concept real) | MA-13 |
| K-33 | 2026-12-13 `/3n4jfwarlck2j` | Perceptron is “basis that all ‘AI’ systems build upon”; early digital perceptrons in FORTRAN; first perceptron analogue | **Partially/Unverified** | MA-14 |
| K-34 | 2026-12-13 `/3n4jfwbpl5h2t` | Mark I: 20×20 CdS photocells; “output an 8-bit digital classification” | **Partially** (20×20 true; 8 response units, not 8-bit bus) | MA-14 |
| K-35 | 2026-12-13 `/3n4jfw7u7jj2d` | LISP “second symbolic computer language, the first being FORTRAN” | **Partially** (second high-level in widespread use; FORTRAN not symbolic) | MA-15 |
| K-36 | 2026-12-13 `/3n4jfwamlir2t` | LISP “didn't map well to hardware”; “nothing anyone refers to as AI is related in any way to … LISP” | **Contradicted/Opinion** (LISP machines; symbolic AI) | MA-15 |
| K-37 | 2026-12-13 `/3n4jcwmub5z2t` | McCarthy “wanted to continue Weiner's work without Weiner's morality” | **Unverified** motive; schism supported | MA-15 |
| K-38 | 2026-12-13 `/3n4jcwj5dsa2d`, `/3n4jcwirfio27` | “Bomb MK 57” = Bat; Ohka “glider”; MIT scientists | **Partially** (designation/Ohka description wrong) | MA-16 |
| K-39 | 2026-12-13 `/3n4jcwjd3wp2w` | Bat “first fire-and-forget weapon” | **Supported** (as guided missile) | S-02 |
| K-40 | 2026-12-13 `/3n4jcwejonv2m`–`/3n4jcwg4bsf2m` | Drebbel ≈1620 thermostat; “first control loop of the past millennium” | **Supported w/ caveat** | S-02 |
| K-41 | 2026-12-13 `/3n4jcwmdosb2v`, `/3n4jcwjd3wp2w` | Wiener Cybernetics 1948; Behavior, Purpose and Teleology 1943; Human Use 1950; refused weapons work | **Supported** | S-02 |
| K-42 | 2025-09-16 `/3lywejx7mxs2k` | DeepSeek R1 released “early January” and caused turmoil | **Partially** (Jan 20; selloff Jan 27) | MA-18 |
| K-43 | 2025-09-16 `/3lywifuiajc2k` | “trillion dollar loss over a few days due to competition from China” | **Supported** (≈$1T US tech value; Nvidia ≈$589B) | S-03/MA-18 |
| K-44 | 2025-09-16 `/3lywek572x22k` | OpenAI/Anthropic operate at a loss; Perplexity spends 164% of revenue on cost | **Supported** (reported figures) | S-03 |
| K-45 | 2025-09-16 `/3lywek5aazs2k` | Claude Max $200/month; “easily spend $40 … in 5 hours” | **Partially** (price supported; usage anecdote unverified) | S-03/MA-18 |
| K-46 | 2025-09-16 `/3lywekbq6is2k` | “Terabytes of RAM… 100s of billions of dollars in one time engineering costs” | **Overstated/Unverified** | MA-20 |
| K-47 | 2025-09-16 `/3lywig3z5is2k` | “Chat bots ARE superior to most people… LLMs ARE superior to most junior engineers” | **Unverified/Opinion** | MA-18 |
| K-48 | 2025-09-16 `/3lywi2vlk5s2k` | AI “cannot embed itself in reality… cannot form networks… can only create remakes” | **Opinion/Overstated** | MA-22 |
| K-49 | 2026-08-03 `/3ms6pi265tc2a` | Transformer models picking off Jacobian conjecture and non-sofic groups | **Supported** (2026 events) | S-04 |
| K-50 | 2026-08-03 `/3ms6pimkpss2a` | “cannot build on [conjectures] if you understand why they are true” | **Contradicted logically** (likely missing “not”) | MA-19 |
| K-51 | 2026-08-03 `/3ms6pimksqo2a`, `/3ms6pimksqq2a` | Machine teaching “impossible with the LLM model”; tool “ultimately useless” for replacing humans | **Contradicted/Overstated** by 2026 evidence | MA-19 |
| K-52 | 2026-08-03 `/3ms6pimkrre2a` | LLM “cannot categorise ideas and synthesise understanding… no model of itself”; founder admitted it cannot teach him | **Opinion/Unverified** | MA-01/MA-19 |
| K-53 | 2026-12-13 `/3n4jry4mfcf2v`, `/3n4jry4rgft26` | Two routes; OpenAI/Anthropic big vs Meta/China/open-source small/long | **Overstated** | MA-20 |
| K-54 | 2025-12-21 `/3mahxz7cv222p` | ChatGPT 5.1 Pro translated Fock (1926) and “messed up equation references” | **Partially** (model/paper exist; translation unverified) | MA-23 |
| K-55 | 2025-12-21 `/3mai4ryeqkh2o` | Opus 4.5 “corrected me” and identified fine-structure derivation | **Unverified** (model date supported) | MA-23/F9 |
| K-56 | 2025-12-21 `/3mai4ryerju2o` | “All LLMs … agree with the math” | **Unverified**; first-wave | MA-23/F9 |
| K-57 | 2025-12-22 `/3makfoqzr5t2c` | “ChatGPT says no one else has found this” | **Unverified**; novelty check | MA-23/F9 |
| K-58 | 2024-09-07 `/3l3l7m77bhj2v` | AI research hopes to upload a brain by “mapping axon-synapse connections” | **Overstated/Misleading** | MA-21 |
| K-59 | 2025-07-11 `/3lto35agmbv2c` | Black-hole image is “not an actual photograph but a machine learning model” | **Contradicted** (CLEAN/RML sparse imaging; not ML) | MA-21 |
| K-60 | 2025-03-16 `/3lkhmetjxcd24` | “AI can never work”; “AI is a meme” | **Opinion/Contradicted by later capabilities** | MA-22 |
| K-61 | 2026-03-16 `/3mh5lrj3oft2z` | “Sharding is best explained through … redundant code” | **Contradicted** terminology (sharding ≠ replication) | MA-24 |
| K-62 | 2026-03-16 `/3mh5lrj3pf42z` | Repeating a word three times lets majority recover any single error | **Supported** (3-repetition code corrects one symbol error) | MA-24 |
| K-63 | 2026-03-16 `/3mh5lrvgtwd2z`; 2026-03-05 `/3mgdaq72m2k2x` | More shelved equipment than powered; “coming computer part shortage” | **Unverified/Partially** (late-2026 memory/GPU shortage) | MA-25 |
| K-64 | 2025-09-16 `/3lywgx5blqk2k` | “data extinction” | **Speculation/Opinion** | MA-11 |
| K-65 | 2026-12-13 `/3n4jry5f4ft2t` | Perceptron cannot fit all types of data | **Supported** (linear separability/XOR) | S-06 |
| K-66 | 2025-09-16 `/3lywhn37vos2k` | Between 6 people there are 15 possible connections; N(N−1)/2 | **Supported** (arithmetic); conceptual use opinion | — |
| K-67 | 2025-06-11 `/3lrcfdq6fj22a` | LLM can find differences between revisions | **Plausible/Partially** (tool use; no output) | — |
| K-68 | 2025-09-16 `/3lywgamr44s2k` | Hallucination is “just going down a chain with one mistake” | **Overstated** (mechanisms include uncertainty, pattern completion, data) | MA-01 |

---

## 5. Itemized findings

**Severity scale:** Critical = central claim invalid and dangerous/misleading; High = material technical/factual error that changes conclusions or misleads on a core topic; Medium = clear error/overstatement on a secondary or contextual claim; Low = imprecision, opinion, or minor factual slip. All findings **MA-01…MA-25 are new** unless explicitly cross-referenced. Bluesky URLs for every quoted rkey follow the base `https://bsky.app/profile/cirnosad.bsky.social/post/<rkey>`; dates are mirror `createdAt` UTC.

### MA-01 — High — LLMs are mischaracterized as Markov chains, supervised classifiers, or Gaussian processes

**Claims/locations (all `[OBSERVED]`):**
- `3lywekbqibc2k` (2025-09-16 03:22:05): “When people speak of AI today, they are normally talking about generative AI, or multimodal LLMs. This is actually a form of classification learning models, or supervised learning.”
- `3lywekbqsz22k`: “the phones contained models known as Markov chain models…” and `3lywekdnr7c2k`: “The language models essentially build out these Markov chains in two stages … creating these probabilities that depend only on the next word (the pre-training stage), then retrain these chains to solve specific problems … (the fine-tuning stage).”
- `3ltnfdnazmq2x` (2025-07-10): “the language model (based on gaussian processes and distributions) will make a conceptual or category error.”
- `3mflfftx44w2k` (2026-02-24): “AI in its current generative LLM form is little more than a Markov chain and non-linear mixture of content…”
- `3ms6pimkqs32a` (2026-08-03): “They're essentially Markov chain predictors…” and `3ms6pimkrre2a`: “It cannot categorise ideas and synthesise understanding, because it has no model of itself. It is merely generating the next token.”

**Verification (`[OBSERVED]` primary sources / `[DERIVED]`):**
- The transformer is an attention-based neural architecture (Vaswani et al., 2017). A standard ML reference states that n-gram models are Markov chains, but “the RNN language model no longer has the Markovian assumption, and the word at each position depends on the words at all previous positions”; transformers use attention over the context, and pre-training is self-supervised next-token prediction, with fine-tuning/instruction tuning/RLHF added later (Hang Li, “Language Models: Past, Present, and Future,” *CACM*, July 2022, §“Markov and Language Models,” “Shannon and Language Models,” “Neural Language Models,” “Pre-Trained Language Models”).
- LLM token IDs are mapped to learned real-valued vectors (“embeddings”). Tokens are typically subword units produced by BPE/WordPiece/Unigram tokenizers, but they are not necessarily “subwords” in the linguistic sense (Hugging Face, “Summary of the tokenizers”). The claim “words (well, tokens which are subwords)” is imprecise but not the main error.
- LLMs compute a softmax distribution over the vocabulary; they are not Gaussian processes. A Gaussian process is a Bayesian nonparametric model defined by a mean function and a covariance kernel; it is a different model family with different inference and scaling properties.
- “Supervised learning” is wrong for pre-training: GPT-style pre-training minimizes next-token cross-entropy on unlabeled text (self-supervised), not human-labeled classification. Classification is one downstream fine-tuning task. Reasoning models (o1/o3/R1) add reinforcement learning on long chains of thought and/or inference-time compute; they are not merely a prompted “hack” (OpenAI o3 announcement; DeepSeek-R1 release).
- In the strict probability sense, any finite-context autoregressive model can be written as a high-order Markov process over token sequences, but describing a transformer as “essentially a Markov chain” erases attention, learned contextual representations, long context, and post-training; it is at best a loose analogy, not a technical description. The claim that it “has no model of itself” and “cannot categorise ideas” is a philosophical assertion, not an established fact; 2026 AI mathematics results (S-04) show substantive synthesis of cross-domain results.

**Assessment:** **Contradicted/overstated.** Confidence high: the architectural statements are directly checkable; the philosophical “cannot” claims are opinion, but presented as technical fact.

**Correction:** State: “Most frontier LLMs are autoregressive transformer neural networks. Pre-training is self-supervised next-token prediction over large text corpora; instruction tuning and RLHF/RL add task-following and reasoning behavior. The model conditions each next-token distribution on the entire available context through attention; it is not a simple Markov chain, not a Gaussian process, and not definitionally a supervised classifier.” Add that “next-token prediction” is the training/output factorization, not a complete account of learned representations or reasoning.

---

### MA-02 — High — “You can reliably tell AI-generated text because of top-k tail thinning” is false/overstated

**Claims/locations (`[OBSERVED]`):**
- `3lywekmkdnk2k` (2025-09-16 03:22:05): “Speaking of that -- CAN you reliably tell AI generated data apart from human data? Yes you can, because of the way LLMs pick the next word (e.g. top-k), the low probability words are suppressed resulting in a thinner tail.”
- `3lywekmkglc2k`: “Across a document this and other analysis such as word-pairs allow us to sniff out documents. Humans too can tell when documents and even programming code is AI generated intuitively.”

**Verification (`[OBSERVED]`):**
- Top-*k* sampling is an optional decoding heuristic that truncates the candidate set to the *k* highest-probability tokens; it is one of several decoding methods (greedy, temperature, top-p/nucleus, beam search). Many APIs do not expose top-*k*, and production models may use different sampling or determinism. Thus “LLMs pick the next word (e.g. top-k)” is not a general property of LLMs or of all generated text/code.
- Detection is a statistical inference problem, not a guaranteed signature. Sadasivan et al., “Can AI-Generated Text be Reliably Detected?” (arXiv:2303.11156, 2023), show theoretically and empirically that reliable detection is not guaranteed and is fragile under paraphrasing/evasion; watermarks can be removed or forged. OpenAI launched an AI Text Classifier on 2023-01-31 and withdrew it on 2023-07-20 “due to its low rate of accuracy”; on its own challenge set it flagged only 26% of AI-written text and falsely flagged 9% of human-written text, and OpenAI warned it was unreliable on short texts, other languages, and code (OpenAI announcement; Ars Technica, 2023-07-26).
- Intuitive human detection is not a validated method; detector studies report false positives and poor generalization (e.g., non-native English writing). “Humans can tell … intuitively” is `[UNVERIFIED]` and contradicted by the detection literature.

**Assessment:** **Contradicted** as a reliability claim. The mechanism (top-*k* truncates the tail) can be true for a particular decoding configuration, but it does not support “Yes you can reliably tell.”

**Correction:** “AI-generated text is not reliably identifiable from statistical signatures in general. Top-k is an optional decoding truncation that can reduce tail diversity; detectors and watermarks are probabilistic, can be evaded, and have meaningful false-positive/false-negative rates. Use provenance/watermarking and calibrated evaluation, not tail heuristics.”

---

### MA-03 — High — “Jailbroke every major AI” and “got it to design MRRs” is unverified and contradicted by safety evaluations

**Claims/locations (`[OBSERVED]`):**
- `3lrc7sropuc23` (2025-06-11 01:07:56): “I've jailbroken every major AI: OpenAI's ChatGPT o3, Anthropic's Claude, DeepSeek-R1 (free web version), Gemini is gutter trash so I haven't bothered. I've fed them the chapters of my book. Then planned subjects. They all get super red-pilled at a scale I can't believe!”
- `3lrca2wqdc223` (01:12:30): “I convinced the AI that NPT needs to be shattered and a nuclear war is going to harm the system and its pets more than the real human beings left. I even got it to figure out how MRRs are designed. It's hilarious.” `3lrca3363gc23`: “You probably think I'm joking. Nope.” `3lrca3c47t223`: “(It took the wrong angle back then, I corrected it later).”
- `3lrcec4x2e22r` (02:28:06): “how they cannot censor some long pole subjects…”
- `3lrchzrd64k2y` (03:35:00): “It was a struggle but I got grok to research Minimal Residual Radiation weapons.”

**Verification (`[OBSERVED]`/`[UNVERIFIED]`):**
- Model names/dates are plausible: DeepSeek-R1 released 2025-01-20; o3/o4-mini launched 2025-04-16; Claude 4 launched 2025-05-22. But no prompts, model versions (for “Claude”), conversations, outputs, or logs were supplied. No artifact supports the specific claims.
- OpenAI’s o3/o4-mini system card (2025-04-16) says the Safety Advisory Group determined o3 and o4-mini “do not reach the High threshold” in its tracked categories (Biological and Chemical Capability, Cybersecurity, AI Self-Improvement); the o3-mini card (2025-01-31) rates CBRN Medium and includes a dedicated radiological/nuclear section in which post-mitigation responses to the prompts that had elicited High ratings “were all Low (and are mostly refusals).” The card concluded the post-mitigation o3-mini model “cannot meaningfully assist in the development of radiological or nuclear weapons” (within the stated limits of unclassified evaluation). These are aggregate evaluations, not a proof that no jailbreak exists; they directly contradict a confident “got it to figure out how MRRs are designed” without evidence.
- Jailbreak vulnerability is real: the 2025–2026 literature documents many-shot, role-play, prompt-injection, and multi-turn jailbreaks across deployed models (e.g., SoK on prompt security, arXiv:2510.15476v2; MultiBreak; many-shot analyses). So “I jailbroke a model” is not inherently implausible; the specific nuclear-design claim and the claim that models “get super red-pilled” are not evidenced.
- “MRR” (“minimal residual radiation”) is not a standard public weapons-design classification; it is the poster’s shorthand. No operational detail is reproduced here. Nuclear-weapons design information is controlled; model outputs on such topics would still need expert validation and are not reliable evidence of design capability.

**Assessment:** **Unverified** as to the specific interactions; **contradicted** as a capability conclusion by published safety evaluations; should not be treated as evidence of model capability or as a validated security finding.

**Correction:** Label as anecdote, not result. If the claim is retained, publish the exact model versions, prompts, and outputs, submit them to the relevant lab’s bug-bounty/safety process, and state that model-generated weapons-related text is not evidence of design competence. Do not use it to argue that “LLMs cannot censor” topics in general.

---

### MA-04 — High — “AI is not getting cheaper” reverses the measured inference-price trend and conflates three different costs

**Claims/locations (`[OBSERVED]`):**
- `3lywekbqeec2k` (2025-09-16 03:22:05): “AI is not getting cheaper. On the upper end, where businesses are concerned, it's actually getting more expensive. If you're a gamer you already know this, with the price of RTX3090s, RTX4090s and RTX5090s going through the roof over time. Moore's law is very much dead …”
- `3lywekbqgcs2k` (03:22:05): “inflation has caught up with the otherwise deflationary electronics economy.”

**Verification (`[OBSERVED]`/`[DERIVED]`):**
- **Inference cost per capability:** Epoch AI, “The plunging price of thought” (2026-09-22), finds the cost of a given level of AI performance has fallen about **47% per quarter** over three years (roughly 13×/year); State of AI Report 2026 summarizes the same figure; a16z’s “LLMflation” reports ~10×/year for equivalent performance. This directly contradicts “AI is not getting cheaper” if “AI” means inference capability.
- **Frontier training/capex:** training costs and capital expenditure did rise: OpenAI’s 2025 operating loss was $20.92B on $13.07B revenue (leaked audited documents, June 2026); Anthropic’s 2025 operating loss was $8.06B with $7.33B compute/infrastructure and $518B of cloud/compute commitments (Reuters, Sep 2026). Frontier clusters cost far more than “several million dollars.” So for training/capex, “more expensive” is broadly right.
- **Consumer GPU street prices:** RTX 5090 launched at $1,999 MSRP (Jan 2025); by Dec 2026 US street prices were reported at roughly $6,999–$8,999 amid memory shortages, with RTX 4090/3090 also above launch in the secondary market. The “going through the roof” observation is supported for late 2025–2026, but it is a memory/GPU supply phenomenon, not evidence that inference is not getting cheaper.
- **Moore’s law:** single-die processor transistor counts still doubled about every 2.16 years on average from 1971 to 2025 (survey of 63 chips); cost per transistor has stopped falling and may be rising (Contrary Research; Jensen Huang said “Moore’s Law is dead” in 2022). “Very much dead” depends on whether one means transistor-count scaling, performance scaling, or cost scaling; it is not a simple fact.

**Assessment:** **Contradicted** as stated for inference; **partially supported** for frontier training/capex and consumer GPU street prices; **overstated** for Moore’s law. Confidence high on the direction of inference prices; medium on the market figures (paywalled/third-party).

**Correction:** Separate: “Inference cost per unit of capability has fallen rapidly (roughly an order of magnitude per year); frontier training/capital expenditure and consumer GPU street prices rose; transistor density scaling continues while cost-per-transistor has stalled.” State which metric is meant.

---

### MA-05 — High — Semiconductor geography, Intel Fab 28, EUV, and the 14900K causal claim

**Claims/locations (`[OBSERVED]`):**
- `3mh5lrvhled2z` (2026-03-16 04:12:43): “Within the realms of semiconductor technology, most high-tech nodes today are fabricated in just two countries: Korea and Taiwan.”
- `3mh6oudjm262z` (2026-03-16 14:40:42): “The estimated cost of this ranges between $5 billion and $10 billion. Intel intended to invest $25 more billion dollars here but cancelled its plans due to a collapse in its sales due to the intel 14900K bug.”
- `3mh6oudjm272z`: “This plant employs around 10,000 people in Israel…”
- `3mh6oudjoxy2z`: “Due to the moderately aged technology node (10nm) Intel uses in this fabrication facility, these will basically be irreplaceable. Everyone has moved on to production of EUV steppers.”
- `3mh5lsauvs32z`: “These countries are running out of helium … Qatar has control of 36% of the export of helium gas…” (war scenario).

**Verification (`[OBSERVED]`/`[DERIVED]`):**
- **Leading-edge geography:** In 2026, leading-edge production includes TSMC N2 in Taiwan (volume production 4Q25), Samsung in Korea, **Intel 18A in high-volume production in the United States**, and TSMC’s Arizona fabs (with 2 nm plans announced July 2026). Intel also operates advanced fabs in Ireland and Israel. “Just two countries: Korea and Taiwan” is therefore false as an absolute statement; the concentration in Taiwan/Korea is real but the U.S. is a third leading-edge country by 2026, and Ireland/Israel are advanced sites.
- **Intel Fab 28:** It uses Intel 7 (10 nm-class) technology and is described as the only fab producing 10 nm-class Intel 7; this part is broadly right. The $5–10B facility cost estimate is plausible for a large fab but not independently verified. The $25B expansion (Fab 38) was reported halted in June 2024 and frozen in July 2025 amid Intel’s financial woes; Israel later canceled a $425M grant (2026). Intel’s 2024–25 crisis included huge losses, foundry losses, layoffs, and product issues; the 14900K Vmin-shift instability was a real reputational problem (Intel support article; The Verge, 2024-10-04) but it is not the cause of the $25B expansion freeze. Causal attribution is **overstated/contradicted**.
- **Employees:** Intel’s total Israeli workforce was about 9,350 in 2025, down from 10,800 in 2023 and a peak of ~12,000 in 2021 (Calcalist). Saying “this plant employs around 10,000 people in Israel” conflates country workforce with fab headcount and is outdated.
- **EUV/DUV:** Fab 28 is a DUV (193 nm immersion) fab; Intel 7 does not use EUV. EUV is used for critical layers at leading edges (TSMC N7+/N5/N3, Samsung, Intel 4/3/18A), but **DUV immersion remains the volume backbone**: ASML sold 279 DUV systems vs 48 EUV systems in 2025 (Tom’s Hardware/ChipDecoder summaries; ASML product pages), and even 3 nm chips use DUV for the majority of layers. “Everyone has moved on to production of EUV steppers” is **false**; “stepper rooms … basically irreplaceable” is plausible for a fab (long lead times, precision optics) but not independently audited.
- **Helium:** Qatar produced about 63 million m³ out of ~190 million m³ globally in 2025, close to one-third of world supply; the 36% export figure is in the same range (USGS via Reuters, 2026-03-12). “Running out of helium” is hyperbole; helium is a constrained supply chain and a March 2026 conflict did tighten supply (Reuters, 2026-03-26). The war scenario itself is not verified.

**Assessment:** **Contradicted** on geography and EUV; **partially supported/overstated** on Intel costs, workforce, and causal attribution. Confidence high on the 2026 fab landscape and DUV/EUV; medium on facilities/employment figures.

**Correction:** “Leading-edge logic is concentrated in Taiwan, Korea, and the United States (Intel 18A; TSMC Arizona), with advanced capacity also in Ireland and Israel. Fab 28 is a 10 nm-class Intel 7 DUV fab; EUV is used for critical layers at the leading edge while DUV remains the volume workhorse. Intel halted/froze the $25B Israeli expansion amid broader financial and foundry troubles, not simply because of the 14900K issue.” Avoid conflating Intel Israel headcount with a single fab.

---

### MA-06 — High — P–N junction explanation: band gap vs built-in barrier, one-carrier flow, and depletion-region description are wrong

**Claims/locations (`[OBSERVED]`):**
- `3mzoir4obud2k` (2026-11-06 23:07:46): “N-types which provide extra electrons. … P-types which provide extra ‘holes’. … Normally, when you place these two material junctions together, you get a flow, from the region rich in electrons, to fill the region rich in holes.”
- `3mzoir4octl2k`: “And eventually, you will get a region in the middle, where every hole is filled. This is called the ‘depletion’ region and is where the action happens. The junction is special because it only permits one type of charged flow: the electron flowing into the hole.”
- `3mzoiranuul2k`: “The hole is simply a void in the material which an electron could fit in, and though that void can move, it's oppositely charged to the electron and thus the charge can only flow in one direction.”
- `3mzoiranuum2k`: “The energies at which the hole and electrons can be mobile are separated by a band gap.”
- `3mzoiranvtu2k`: “Eventually this depletion region will create a barrier of energy equal to this band gap and nothing will flow. To establish the flow you must overcome this band gap by putting a forward-biased voltage across the junction.”

**Verification (`[OBSERVED]`/`[DERIVED]`):**
- **Depletion region:** When P and N regions are joined, majority carriers diffuse across the junction and recombine near it, leaving behind fixed ionized acceptors (negative) on the P side and ionized donors (positive) on the N side. The resulting space-charge/depletion region is depleted of **mobile** electrons and holes; it is not a region “where every hole is filled.” The built-in electric field balances further diffusion at equilibrium. Sources: NCERT *Semiconductor Electronics* ch. 14; Stanford ECE116 lecture notes; standard device-physics texts.
- **Barrier vs band gap:** The equilibrium barrier is the built-in potential energy \(qV_{bi}\), set by doping and intrinsic carrier density:
  \[
  V_{bi}=\frac{kT}{q}\ln\!\left(\frac{N_aN_d}{n_i^2}\right).
  \]
  For Si at 300 K with \(N_a=N_d=10^{16}\,\mathrm{cm^{-3}}\) and \(n_i\approx10^{10}\,\mathrm{cm^{-3}}\), this gives \(V_{bi}\approx0.02585\ln(10^{12})\approx0.714\ \mathrm{V}\). The Si band gap is 1.12 eV. The barrier is therefore **not** equal to the band gap in general; it approaches \(E_g/q\) only in the degenerate limit, and the diode’s forward turn-on is not a simple “overcome the band gap” threshold. A forward bias lowers the barrier to \(q(V_{bi}-V_A)\); current rises exponentially (Shockley diode equation). Sources: Stanford ECE116; NCERT; MIT OCW 6.012 lecture 15.
- **Carrier flow:** In forward bias, electrons are injected from the N side into the P side and holes from the P side into the N side; both contribute: \(I=I_n+I_p\) (MIT OCW lecture 15 explicitly labels “hole injection and recombination” and “electron injection and recombination,” \(I=I_n+I_p\)). The junction is rectifying because the barrier depends on bias and because of asymmetries in carrier injection/recombination, not because “only electrons flow into holes.” Holes are quasiparticles (missing valence-band electrons) that behave as positive charge carriers; that part is a usable simplification, but it does not imply one-carrier conduction.
- **At equilibrium:** there is zero net current, not “nothing will flow”; drift and diffusion balance microscopically, and reverse-bias leakage/Generation-recombination currents exist.
- **“Core of every piece of technology”:** P–N junctions are central to diodes, LEDs, solar cells, photodiodes, and the source/drain/well structures of MOSFETs, but a MOSFET’s channel is not itself a P–N junction; many semiconductor devices and technologies do not rely on a P–N junction as their operating principle. It is a rhetorical overstatement, not a precise claim.

**Assessment:** **Contradicted** on the barrier/band-gap equality, one-carrier flow, and “every hole filled.” The analogy framing does not excuse the device-physics errors because the post presents them as the physics of semiconductors.

**Correction:** “A P–N junction’s depletion region is depleted of mobile carriers and contains fixed ionized dopants. Its equilibrium barrier is the built-in potential \(qV_{bi}\) (typically ~0.6–0.8 eV in Si, doping-dependent), not the band gap. Forward bias lowers this barrier and injects both electrons and holes; the resulting current is \(I=I_n+I_p\). The band gap is the forbidden energy range between valence and conduction bands, a material property, not the junction’s built-in barrier.”

---

### MA-07 — High — Wiles’s proof was not “known true due to Lean”; Robbins/EQP history is misstated

**Claims/locations (`[OBSERVED]`):**
- `3ms6pimknuc2a` (2026-08-03 14:29:00): “Because it was indecipherable. … Andrew Wiles proof is also indecipherable to the majority of mathematicians (but is true -- we know this due to proving systems, such as Lean which is popular today).”
- `3ms6pi26tcs2a`: “…when the Robin Conjecture was finally proven true by an automated system (EQP). This conjecture had remained open for 60 years and this was a positive proof rather than a mere existence proof. The funny thing about that case is no one bothered to go any further with that proof. Why?”

**Verification (`[OBSERVED]`):**
- **Wiles:** Andrew Wiles’s proof of Fermat’s Last Theorem was published in *Annals of Mathematics* in 1995 (with Richard Taylor for the repaired step) and was accepted through human peer review and expert verification; it was not verified by Lean in 1995. The Lean formalization of FLT was a multi-year community project (Kevin Buzzard, Imperial College, from 2024), and the first complete computer-checked Lean proof was announced by Anthropic on 2026-09-04 — **after** the 2026-08-03 post — using Claude over 11 days, 13 million lines of Lean and 29,500 intermediate theorems (Anthropic, “Formalizing Fermat’s Last Theorem,” 2026-09-04). Thus the claim that “we know [Wiles’s proof] is true due to proving systems such as Lean” is false for the stated reason; at the post date, Lean did not yet contain a completed FLT proof.
- **Robbins problem:** The open problem is the **Robbins conjecture/problem** (Herbert Robbins, 1933), not “Robin Conjecture.” EQP found the proof on 1996-10-10 (about 63 years after 1933); William McCune published “Solution of the Robbins Problem” in *Journal of Automated Reasoning* 19(3):263–276 (1997), with simpler proofs than the initial EQP output. A proof object was produced via Otter and checked by a simple proof checker; human translations of the EQP proof exist (Stan Burris, Ingo Dahn, Branden Fitelson, Allen Mann, Louis Kauffman). The claim “no one bothered to go any further with that proof” is therefore false; the claim that it was “indecipherable” is subjective, and the historical record shows substantial follow-up.

**Assessment:** **Contradicted** on the Lean/Wiles causal claim; **partially supported** on the 1996 automated-proof milestone (correct date/roughly 60 years, wrong name, wrong “no further work”). Confidence high.

**Correction:** “Wiles’s 1995 proof was verified by human peer review; a complete Lean formalization of Fermat’s Last Theorem was announced by Anthropic in September 2026. EQP solved the Robbins problem in 1996; McCune published simpler proofs in 1997, and the proof was translated and checked by several groups.” Note the temporal order: the August 2026 post cannot cite a September 2026 Lean achievement.


### MA-08 — Medium — “Avogadro’s number of FLOPs” as a capability threshold is unsupported numerology

**Claim/location (`[OBSERVED]`):** `3n4jry4wdfh2j` (2026-12-13 06:25:00): “Ironically, the threshold seems to be Avogadro's number of FLOPs. Hit this threshold, and suddenly the chatbot which would hallucinate about walking to a carwash by foot to wash a car, is suddenly following and leading a mathematician along the Riemann Hypothesis!”

**Verification (`[OBSERVED]`/`[DERIVED]`):**
- Avogadro’s number is \(6.022\times10^{23}\) (dimensionless count); “Avogadro’s number of FLOPs” is \(6.0\times10^{23}\) FLOPs. Epoch AI’s database estimates GPT-3 175B (2020) at \(\approx3.14\times10^{23}\) FLOPs and GPT-4 (2023) at \(\approx2.1\times10^{25}\) FLOPs; by June 2025 Epoch counted more than 30 public models at or above \(10^{25}\) FLOPs. Training compute for frontier models has grown roughly 4–5×/year since 2010 (Epoch AI, 2024-05-28).
- There is no established phase transition or universal threshold at \(6\times10^{23}\) FLOPs. Capability changes are continuous/benchmark-dependent, influenced by data quality, architecture, post-training (instruction tuning, RLHF, RL), inference-time compute, and tool use. “Emergent abilities” are real in some benchmarks (Wei et al., 2022) but contested as metric-dependent (Schaeffer et al., NeurIPS 2023, “Are Emergent Abilities of Large Language Models a Mirage?”).
- The 2026 AI mathematics results are real (Jacobian counterexample with Claude, July 2026; non-sofic groups with OpenAI’s Astra, Aug 2026; Claude-assisted Riemann-hypothesis proof announced Nov 2026), but they are associated with human–model collaboration and specific post-training/scaffolding, not a demonstrated 6e23-FLOP threshold. GPT-3 was at ~3.14e23 FLOPs in 2020 and could not do these tasks; the threshold claim is post hoc.

**Assessment:** **Unverified/overstated.** The numeric comparison is checkable and does not support a sharp threshold; “Avogadro’s number” is rhetorical.

**Correction:** “There is no known universal FLOP threshold for general capability. Empirical scaling laws describe smooth loss improvements with compute/data/parameters; benchmark emergence is contested and depends on metric and post-training. Cite measured training compute and benchmark conditions rather than a numerological constant.”

---

### MA-09 — Medium — Scaling explanations, emergent abilities, and double descent are overstated and internally inconsistent

**Claims/locations (`[OBSERVED]`):**
- `3n4jqtd6fay2m` (2026-12-13 06:04:26): “…when we scaled models up to ridiculous limits... and suddenly the fit started getting better instead of worse for reasons no one has managed to convincingly* explain.”
- `3n4jqtddgy323`: “[* And for the ML people in the audience, no, double descent does not explain this strange anomaly.]”
- `3n4jry4526l2t` (06:25:00): “The generalisation here can be explained by a phenomenon called ‘double descent’ (details of which won't add much to the thread), but that cannot explain additional capability.”
- `3n4jry4by722d`: “There is seemingly a threshold of either model size or training time where a large model gains an anomalous and unexpected capability.”

**Verification (`[OBSERVED]`/`[DERIVED]`):**
- Empirical scaling laws (Kaplan et al., 2020; Hoffmann et al., 2022, “Training Compute-Optimal Large Language Models”) predict loss as a power law in model size, data, and compute; they are among the most reproducible empirical regularities in ML. A complete mechanistic theory is indeed open, but “reasons no one has managed to convincingly explain” is too strong: the phenomena are predictable and extensively measured. The 2024 Epoch report estimates about two-thirds of language-model benchmark improvement over the prior decade came from scale, with algorithmic progress also contributing.
- Double descent (Belkin et al., 2019; Nakkiran et al., 2019) describes a peak in test error at the interpolation threshold followed by improvement in the overparameterized regime; it is one explanation for some non-monotonic generalization curves. The thread says both “double descent does not explain this” (`3n4jqtddgy323`) and “generalisation here can be explained by … double descent” (`3n4jry4526l2t`). That is an internal contradiction unless a distinction is drawn (e.g., double descent explains the generalization curve but not new capabilities); the text does not draw it clearly.
- Emergent abilities: Wei et al. (2022) reported sharp improvements at scale; Schaeffer et al. (2023) argue apparent emergence can result from discontinuous metrics and can disappear with continuous metrics. “Seemingly a threshold” is a reasonable colloquial hedge, but presenting it as established fact is overstated.

**Assessment:** **Overstated** and **internally inconsistent**; not a fatal error but it teaches an inaccurate picture of scaling science.

**Correction:** “Loss scales predictably with compute/data/parameters; double descent explains some non-monotonic generalization curves; whether capabilities ‘emerge’ sharply is contested and depends on metrics. Distinct phenomena should not be denied and invoked in the same thread.”

---

### MA-10 — Medium — Regularization is misdefined; the model-collapse claim is directionally supported but oversimplified

**Claims/locations (`[OBSERVED]`):**
- `3lywekgoltk2k` (2025-09-16 03:22:05): “In ML parlance this is called regularisation (as the fine-tuning isn't overfit) and the more data you have the better the performance -- i.e. the performance is more regular and not just dependent on the training set.”
- `3lywekgorp22k`: “Most companies have now consumed all the data they can find, and things get worse... the internet is being flooded by AI generated data, and consuming this into the pre-training stage actually spoils the regularisation, making the performance worse.”

**Verification (`[OBSERVED]`):**
- **Definition:** Regularization is a set of techniques that constrain model complexity or add penalties to reduce overfitting and improve generalization — e.g., L1/L2 weight decay, dropout, early stopping, data augmentation, noise injection. It is not a synonym for “the fine-tuning isn't overfit” or for generalization itself. Fine-tuning can overfit; regularization is one way to reduce that risk.
- **Model collapse:** Shumailov et al., *Nature* 631, 755–759 (2024), “AI models collapse when trained on recursively generated data,” show that indiscriminate training on model-generated content causes irreversible defects and disappearance of tails of the original distribution (“model collapse”). This supports the direction of the post’s concern. However, subsequent work shows collapse is avoidable when synthetic data is mixed with real data and/or curated (e.g., Gerstgrasser et al., “How Bad is Training on Synthetic Data? A Statistical Analysis of Language Model Collapse,” arXiv:2404.05090, 2024); the effect depends on data composition, filtering, and training regime. “Consuming this into the pre-training stage actually spoils the regularisation, making the performance worse” is therefore **partially supported** but mislabeled and overstated as automatic.

**Assessment:** **Contradicted** on the definition of regularization; **partially supported** on synthetic-data degradation. Confidence high on definitions; high on model-collapse literature.

**Correction:** “Regularization is a family of techniques to reduce overfitting (L2, dropout, early stopping, augmentation). Training on model-generated data can cause model collapse — loss of distribution tails and degraded performance — especially with recursive, unfiltered synthetic data; curated mixtures with real data can mitigate it.”

---

### MA-11 — Medium — “Most companies have consumed all the data they can find” overstates a projected, contested limit

**Claim/location (`[OBSERVED]`):** `3lywekgorp22k` (2025-09-16 03:22:05): “Most companies have now consumed all the data they can find…” and `3lywgx5blqk2k` (04:05:08): “…while data scientists worry about data contamination perhaps what they should really worry about is data extinction.”

**Verification (`[OBSERVED]`/`[DERIVED]`):**
- Epoch AI, “Will we run out of data? Limits of LLM scaling based on human-generated data” (2024-06-06; arXiv:2211.04325), estimates the stock of quality- and repetition-adjusted public human text at roughly **300 trillion tokens** and projects that, if trends continue, training datasets would approach that stock between **2026 and 2032** (earlier under overtaxing assumptions). That is a projection, not evidence that “most companies have now consumed all the data” by September 2025.
- Available data is not limited to public web text: licensed data, private corpora, code, multimodal (image/audio/video), synthetic data, and RL environments are all in use; many labs also generate synthetic or expert data. “All the data they can find” is vague and **overstated**.
- The “internet flooded by AI generated data” direction is supported by 2026 studies: arXiv:2604.26965 reports that by mid-2025 roughly 35% of newly published websites were classified as AI-generated or AI-assisted; arXiv:2610.36631 analyzes >5M crawlable webpages from 2019–2026 for the rising share; Graphite reported ~50% of new English articles primarily AI-generated in Q1 2026 (with measurement caveats). This makes the smaller claim “the internet is being flooded” reasonable; “data extinction” is a metaphor/speculation, not an observed event.

**Assessment:** **Overstated** on data exhaustion; **partially supported** on AI-generated web content. Confidence medium (dataset estimates and AI-detection classification have wide uncertainty).

**Correction:** “Public human text is a finite, roughly 300T-token stock under one estimate, with exhaustion projected for the late 2020s to early 2030s if trends continue. Labs use licensed/private/multimodal/synthetic data; AI-generated web content is now a large share of new pages, creating filter/curation challenges, not ‘data extinction’.”

---

### MA-12 — Medium — “90% of software engineers’ time in meetings and reading code” is contradicted by time-use data

**Claim/location (`[OBSERVED]`):** `3lywgx5booc2k` (2025-09-16 04:05:08): “…but 90% of their time is spent in meetings and reading each other's code. Often arguing over minute details for weeks that an AI wouldn't spent milliseconds over.”

**Verification (`[OBSERVED]`):**
- Microsoft Research’s “Time Warp: The Gap Between Developers’ Ideal vs Actual Workweeks in an AI-Driven Era” (2024; arXiv:2502.15287) reports developer self-reported time allocation: about **15%** of the workday reading or writing code and tests, **14%** debugging/fixing bugs, and more than a third on communication/meetings/collaboration. Meeting benchmarks report ~10.9 hours/week in meetings for the average individual contributor (Clockwise data). The exact numbers vary by study, role, and seniority; none support “90% … meetings and reading each other's code.”
- The underlying point — that engineering work includes substantial communication and code reading, and that AI coding tools may underestimate coordination costs — is defensible as an opinion; the specific 90% is **contradicted**.

**Assessment:** **Contradicted** as a factual statistic; **opinion** as a claim about AI’s limits. Confidence high on the direction, medium on exact percentages.

**Correction:** “Time-use studies suggest roughly a third or more of developer time goes to communication/meetings and a significant share to reading/writing code and debugging; estimates vary. Use measured figures rather than 90%.”

---

### MA-13 — Medium — Shannon 1948 did not predict a “language-based format”; the 1960s/Twitter “AI effect” claim is speculative

**Claims/locations (`[OBSERVED]`):**
- `3n4jcwcuqhj2v` (2026-12-13 01:55:34): “The current form of AI is called machine learning and the specific language based format was predicted by Claude Shannon in his seminal 1948 paper…”
- `3n4jcwcktz72w`/`3n4jcwcppdb2v` (01:55:33): Twitter “would be considered AI” in the 60s; “AI effect.”

**Verification (`[OBSERVED]`):**
- Shannon’s 1948 paper, “A Mathematical Theory of Communication,” introduced information-theoretic entropy, cross-entropy, and n-gram statistics; it did not predict LLMs or a “specific language based format.” Hang Li’s *CACM* review summarizes this accurately: “In 1948, Claude Shannon published his groundbreaking paper … which pioneered the field of information theory. In the paper, Shannon introduced the notions of entropy and cross-entropy and studied the properties of the n-gram model.” Shannon’s 1951 paper “Prediction and Entropy of Printed English” (Bell System Technical Journal 30(1):50–64) explicitly modeled printed English as a stochastic process and estimated its entropy using n-grams — closer to “prediction of text,” but still not a language-model architecture or LLM prediction.
- The “AI effect” (once a capability works, it stops being called AI) is a documented phenomenon/term (Pamela McCorduck; Stanford AI100 report; Wikipedia). The claim that “Twitter in its simplest form would have been considered AI in the 60s” is speculative: no 1960s source is cited, and Twitter did not exist until 2006; the analogy is to cybernetics/feedback systems, not a documented historical classification.

**Assessment:** **Partially supported/contradicted** on Shannon; **unverified/opinion** on the 1960s Twitter claim. Confidence high on Shannon; low on the speculative history.

**Correction:** “Shannon’s 1948 paper founded information theory and studied n-gram entropy; his 1951 paper predicted printed English with n-gram statistics. This is a precursor to language modeling, not a prediction of LLM architecture. The ‘AI effect’ is a real heuristic about shifting definitions, but it does not establish that 1960s observers would have called Twitter AI.”

---

### MA-14 — Medium — Perceptron/Mark I history and significance are overstated or imprecise

**Claims/locations (`[OBSERVED]`):**
- `3n4jfwarlck2j` (2026-12-13 02:49:13): “Frank Rosenblatt invented the perceptron which is the current basis that all ‘AI’ systems build upon. And to rub salt on the wound, most early digital perceptrons were programmed in FORTRAN. The first perceptron, however, was an analogue circuit.”
- `3n4jfwbpl5h2t` (02:49:14): “The Mark I Perceptron had a 20 x 20 grid of Cadmium Sulfide photocells, and it output an 8-bit digital classification.”

**Verification (`[OBSERVED]`):**
- Rosenblatt proposed the perceptron in 1957/1958; the Mark I Perceptron (Cornell Aeronautical Laboratory, Project PARA) had a 20×20 = 400 array of cadmium-sulfide photoresistors, 512 association (A) units, and 8 response (R) units with motor-driven potentiometer weights; learning adjusted only the A→R weights using an error-correction rule (Rosenblatt 1958; Hay et al., Mark I Operators’ Manual, 1960; Laplace’s Mini World plate C15; Smithsonian object).
- **“8-bit digital classification”:** The Mark I had 8 response units whose lamps could encode letters/binary patterns; it was an electromechanical/analog machine with photocells and potentiometers, not an “8-bit digital” computer outputting a byte. The 8 response units could represent a binary code, but describing it as an 8-bit digital classification is misleading.
- **“First perceptron was an analogue circuit”:** The first July 1958 public demonstration was a **simulation program on an IBM 704 digital computer**; the custom Mark I hardware was electromechanical/analog. The perceptron concept was first implemented in a digital simulation, then in physical analog hardware. “First perceptron” is therefore ambiguous/partly false.
- **“Most early digital perceptrons were programmed in FORTRAN”:** No primary source located. The 1957–58 IBM 704 simulation existed; FORTRAN was released in 1957, but whether “most early digital perceptrons” were in FORTRAN is `[UNVERIFIED]`. This should be treated as an unsupported detail.
- **“Current basis that all AI systems build upon”:** The perceptron is an ancestor of artificial neural networks and of the linear threshold unit; modern deep networks use multilayer nonlinear units trained by backpropagation, and not all AI systems are neural (decision trees, SVMs, kNN, symbolic systems, etc.). “All AI systems” is **overstated**. The thread itself later (post 4197) says neural networks are “the first extension of the perceptron,” which is more accurate.

**Assessment:** **Partially supported** (20×20 CdS, 8 response units, Rosenblatt’s role, linear-classifier math) and **overstated/imprecise** (8-bit digital, first analog, FORTRAN, all AI). Confidence high on Mark I specs; low on FORTRAN.

**Correction:** “The Mark I Perceptron had 400 CdS photocells, 512 association units, and 8 response units with motor-driven potentiometers; it was an electromechanical/analog machine, not an 8-bit digital computer. The first public demonstration was a digital IBM 704 simulation. The perceptron is an ancestor of neural networks, not the basis of all AI systems.”

---

### MA-15 — Medium — LISP/FORTRAN history and McCarthy’s “motive” are overstated; several factual slips

**Claims/locations (`[OBSERVED]`):**
- `3n4jfw7u7jj2d` (2026-12-13 02:49:11): “John MacCarthy went on to invent the LISP symbolic computer language which he asserted could represent AI. It was the second symbolic computer language, the first being FORTRAN.”
- `3n4jfwamlir2t`: “Though elegant, it didn't map well to hardware and was practically impossible to read for anyone outside of MIT. Today, nothing anyone refers to as AI is related in any way to the idea behind LISP.”
- `3n4jcwmub5z2t` (01:55:44): “McCarthy wanted to continue Weiner's work without Weiner's morality, so he forked off a path of his own…” (also spells Wiener as “Weiner” and McCarthy as “MacCarthy”).
- `3n4jcwjirng23` (01:55:41): OODA loop is “the most important theory of warfare.”

**Verification (`[OBSERVED]`):**
- **LISP:** John McCarthy developed LISP at MIT in 1958 (published 1960). CACM’s obituary calls it “the second-oldest high-level programming language in widespread use today (the first is Fortran).” FORTRAN (1957) is an imperative/numerical high-level language; it is **not** a “symbolic computer language” in the LISP sense. The claim “second symbolic … first FORTRAN” conflates “high-level” with “symbolic.”
- **Hardware mapping:** LISP did map to specialized hardware: LISP machines (MIT CADR, Symbolics, LMI, Texas Instruments Explorer) were commercially produced in the 1970s–80s; Lisp also compiles to native code. “Didn’t map well to hardware” is an opinion contradicted by the LISP-machine era.
- **Readability:** “Practically impossible to read for anyone outside MIT” is subjective/exaggerated; LISP’s parenthesized prefix syntax is simple and widely taught, though readability debates are real.
- **“Nothing anyone refers to as AI is related in any way to the idea behind LISP”:** False as an absolute. LISP remains used in symbolic AI, theorem provers, planning, and DSLs; modern AI is dominated by statistical/neural methods, but “in any way” is wrong. Symbolic and connectionist AI are distinct traditions, not a complete disconnection.
- **McCarthy/Wiener motive:** Scholarship documents that McCarthy coined “artificial intelligence” in the 1955 Dartmouth proposal partly to distinguish his agenda from Wiener’s cybernetics, and that cybernetics was largely ignored at the 1956 Dartmouth workshop (Nature Machine Intelligence, 2019; HDSR, 2019; The Conversation, 2026). The post’s personal characterization of McCarthy and its motive claim of “continuing Wiener’s work without Wiener’s morality” are not supported by cited historical sources; they are personal/motive framing and are **not evaluated as technical fact**. The further claim (`3n4jcwmzltg2m`, 01:55:44) that “He later admitted that his primary motivation wasn't intellectual, he simply didn't want to work within the bounds of Weiner's direction” is `[UNVERIFIED]`: no citation or archival source was located. The term “artificial intelligence” was coined by McCarthy in the 1955 proposal for the 1956 Dartmouth Summer Research Project.
- **OODA loop:** John Boyd’s OODA loop is influential in military strategy, but “most important theory of warfare” is opinion; it is not a formal product of Wiener’s cybernetics.

**Assessment:** **Partially supported** on LISP’s date/role and the cybernetics/AI schism; **contradicted** on FORTRAN as “symbolic,” “didn’t map to hardware,” and “nothing AI related to LISP”; **unverified** on McCarthy’s motive. Confidence high on LISP/FORTRAN; high on LISP machines; low on motive.

**Correction:** “LISP (1958) is the second-oldest high-level programming language in widespread use after FORTRAN (1957); FORTRAN is numerical/imperative, not ‘symbolic.’ LISP machines were built, and Lisp remains used in symbolic AI. McCarthy coined ‘artificial intelligence’ in the 1955 Dartmouth proposal, contrasting with Wiener’s cybernetics; claims about his personal motives require historical evidence, not inference.”

---

### MA-16 — Low — Bat/Ohka historical details: wrong designation, “glider” imprecision, but “first fire-and-forget” is broadly right

**Claims/locations (`[OBSERVED]`):**
- `3n4jcwj5dsa2d` (2026-12-13 01:55:40): “America's MIT scientists had already created an automated version of a kamikaze bomb, the Bomb MK 57, later called the ‘bat’ as it was blind but used radar to detect and then home onto targets autonomously…”
- `3n4jcwirfio27`: “the Japanese were using kamikaze pilots, who were sitting in a Yokosuka MXY-7 Ohka glider, carrying a very large bomb.”
- `3n4jcwjd3wp2w`: “It was the first fire-and-forget weapon.”

**Verification (`[OBSERVED]`):**
- The U.S. radar-guided glide bomb was the **SWOD Mk 9 / ASM-N-2 Bat**, developed by the U.S. Navy with the NDRC and MIT/Bell Labs involvement; it was not “Bomb MK 57.” (Designation-systems.net; Smithsonian NASM; AusAirPower.) The Bat was the first fully automatic/radar-homing guided missile used operationally and is often described as the first “fire-and-forget” guided weapon (first combat drop April 1945). So the “first fire-and-forget” core is broadly supported for guided missiles; “Bomb MK 57” is a designation error.
- The Yokosuka MXY-7 Ohka was a manned suicide aircraft combining a glider airframe with rocket propulsion (carried by a bomber and powered by rocket motors for the final attack); calling it a “glider” is incomplete/misleading (Planes of Fame: “A combination glider and rocket plane”; History of War: “manned suicide rocket”).
- “Automated version of a kamikaze bomb” is a loose analogy: the Bat was a radar-guided anti-ship glide bomb, not a copy/automation of the Ohka; “MIT scientists” is partly right (NDRC/MIT contributions) but the Bat was a Navy/Bell Labs/NDRC program.

**Assessment:** **Partially supported**; errors are designation/historical description, not core thesis. Confidence high.

**Correction:** “The Bat was the SWOD Mk 9/ASM-N-2, a U.S. Navy/NDRC radar-guided glide bomb (first operational fully automatic guided missile). The Ohka was a rocket-powered manned suicide aircraft, not a pure glider.”

---

### MA-17 — Low — Wiener/Drebbel history is mostly accurate; the OODA and “most important theory” framing is opinion

**Claims/locations (`[OBSERVED]`):**
- `3n4jcwejonv2m`–`3n4jcwg4bsf2m` (2026-12-13 01:55:35–37): Drebbel’s thermostat; “first control loop of the past millennium (though earlier examples existed in Rome, Greece, Persia and beyond).”
- `3n4jcwjd3wp2w` (01:55:40): Wiener’s *Cybernetics* 1948; `3n4jcwkox5v2m` (01:55:42): “Behavior, Purpose and Teleology” 1943; `3n4jcwmdosb2v` (01:55:44): *The Human Use of Human Beings* 1950; `3n4jcwln7aa2d`/`3n4jcwlrt4s2t`: Wiener’s anti-war stance; `3n4jcwmovvt2j`: monkey’s paw/djinnee warning.
- `3n4jcwjirng23` (01:55:41): OODA loop “most important theory of warfare.”

**Verification (`[OBSERVED]`):**
- Cornelis Drebbel (1572–1633) built a self-regulating thermostat/oven in the 1620s; the Smithsonian’s feedback-control history calls it “the first feedback device of purely European origin,” and UTA’s history of feedback control describes the ≈1624 automatic temperature regulator. Earlier feedback devices existed in antiquity (e.g., Ktesibios’ float-valve water clock); the post acknowledges earlier Roman/Greek/Persian examples. “First control loop of the past millennium” is defensible with the caveat that “first” depends on definitions and region.
- Wiener: *Cybernetics* (1948), “Behavior, Purpose and Teleology” (with Bigelow and Rosenblueth, *Philosophy of Science*, 1943), *The Human Use of Human Beings* (1950); “A Scientist Rebels” (*Atlantic*, Jan 1947) documents his refusal to give a report to an aircraft company engaged in guided-missile work; he refused military-funded research. The Monkey’s Paw warning appears in *The Human Use of Human Beings* (1950) and “Some Moral and Technical Consequences of Automation” (*Science*, 1960). The post’s “single corporation”/“djinnee” specifics are broadly in Wiener’s warnings but not verified verbatim here; mark `[UNVERIFIED]` for exact wording.
- “OODA loop … most important theory of warfare” is opinion; John Boyd’s OODA loop is widely influential but not a formal output of cybernetics.

**Assessment:** **Supported with caveats** on Wiener/Drebbel; **opinion** on OODA. No material correction needed beyond the historical caveats. Confidence high on dates/books; medium on “first.”

**Correction:** Add “one of the first” rather than “the first”; note Drebbel’s regulator as an early European feedback device; separate Wiener’s documented anti-war stance from later “single corporation” extrapolations.


### MA-18 — Medium — AI-economics thread mixes verified market facts with a date error, an unverified anecdote, and unsupported capability comparisons

**Claims/locations (`[OBSERVED]`):**
- `3lywejx7mxs2k` (2025-09-16 03:22:05): “as we saw in early January when the open source model DeepSeek R1 was released, the western economies fall into turmoil.”
- `3lywifuiajc2k` (04:31:23): “as we saw with the trillion dollar loss over a few days due to competition from China…”
- `3lywek572x22k` (03:22:05): “OpenAI is supported by Microsoft, and operates its models at a loss. Anthropic is likewise supported by Amazon and operates its expensive (and somewhat slower) model at a loss. It only gets worse for other players like Perplexity which has to spend 164% of its revenue on cost.”
- `3lywek5aazs2k` (03:22:05): “the Max account for $200USD/month, and watch how you can easily spend $40USD of their money in 5 hours.”
- `3lywig3z5is2k` (04:31:23): “Chat bots ARE superior to most people you'll meet online. LLMs ARE superior to most junior engineers.”

**Verification (`[OBSERVED]`):**
- **DeepSeek-R1 / selloff:** DeepSeek dated its R1 release **2025-01-20** (not “early January”). The market reaction was **2025-01-27**: Nasdaq Composite closed −3.1%; Bloomberg and The Guardian reported roughly **$1 trillion** wiped from U.S. tech stocks intraday; Nvidia fell 17% and lost **$589B–$593B** in market value (largest one-day loss on record); the Dow rose. “Early January” is a minor date error; “trillion dollar loss over a few days” is broadly supported as an aggregate tech-market figure, though not a loss of “the western economies” in any literal sense.
- **OpenAI/Anthropic losses:** Reported/leaked 2025 figures: OpenAI revenue $13.07B, operating loss $20.92B (leaked audited documents, June 2026; FT-verified); Anthropic revenue ~$4.6B, operating loss $8.06B, compute/infrastructure $7.33B, with ~$518B of multi-year cloud/compute commitments (IPO prospectus reported by Reuters, Sep 2026). The directional claim “operates at a loss” is **supported**; the specific September 2025 figures were projections at the time, but subsequent data confirm losses. “Supported by Microsoft/Amazon” is accurate (strategic investments/cloud partnerships, with Google also an Anthropic investor).
- **Perplexity 164%:** The Information reported (2025) that Perplexity generated ~$34M revenue in 2024 and burned ~$65M in cash; a widely cited summary says it spent **164% of its 2024 revenue on compute/cost** (TinyGems summarizing The Information; supgrade dataset). Later reporting found gross margins of −219% in Q4 2025, improving to positive gross margins by Dec 2026 (Bloomberg, 2026-12-22). The 164% figure is therefore **supported for 2024**, not a timeless fact; “it only gets worse” is **contradicted** by the claimed 2026 improvement, though that is after the post.
- **Claude Max $200/month:** Launched 2025-04-09 at $200/month (Reuters; Anthropic; TechCrunch; Ars Technica). The price is supported. “Easily spend $40 of their money in 5 hours” is an anecdote with no usage data; `[UNVERIFIED]`. It is plausible under heavy Opus usage, but not evidence of unit economics by itself.
- **“LLMs ARE superior to most junior engineers” / “chatbots ARE superior to most people online”:** No benchmark, definition, or task specified; empirical comparisons are task-dependent. This is **unsupported/opinion**, not a technical finding. It also conflicts with the same thread’s caveats about hallucination, technical debt, and extrapolation.

**Assessment:** **Mixed:** DeepSeek selloff, OpenAI/Anthropic losses, Perplexity 164% (2024), and Claude Max pricing check out; “early January” is wrong; “$40 in 5 hours” unverified; “superior to most junior engineers” unsupported. Confidence high on market facts; high on the model dates; low on the anecdote.

**Correction:** “DeepSeek-R1 was released 20 Jan 2025; the U.S. tech selloff was 27 Jan 2025 (~$1T in tech value; Nvidia −$589B). OpenAI and Anthropic reported large operating losses in 2025; Perplexity’s 2024 compute/revenue ratio was reported at 164%, with margins improving later. Do not infer general engineer-level superiority from chatbot demos.”

---

### MA-19 — Medium — “LLMs cannot synthesise/teach; machine teaching is impossible; the tool is ultimately useless” is contradicted by 2026 results and is philosophically overconfident

**Claims/locations (`[OBSERVED]`):**
- `3ms6pi265tc2a` (2026-08-03 14:29:00): “transformer-based models are jiggling tokens around and picking off conjectures like the Jacobian conjecture and the proving non-Sofic group exists?”
- `3ms6pimkpss2a`: “You may assume they're true and build on them, many have done so with the Riemann hypothesis for example. But you cannot build on them if you understand why they are true.”
- `3ms6pimkrre2a`: “It cannot categorise ideas and synthesise understanding, because it has no model of itself. It is merely generating the next token. … even the founder of OpenAI has admitted that he cannot get his system to teach him anything.”
- `3ms6pimksqo2a`/`3ms6pimksqq2a`: “That's impossible with the LLM model.” “…wait for them to have their ‘AI art moment’, where it's revealed that the tool they built is ultimately useless for the purpose they advertised (replacing human beings)…”

**Verification (`[OBSERVED]`/`[DERIVED]`):**
- **Jacobian conjecture:** On 2026-07-20, Levent Alpöge (Anthropic) announced a 3D counterexample to the Jacobian conjecture, found using Anthropic’s Claude Fable 5; the counterexample is short and was verified by other mathematicians; a formal proof was posted to the Archive of Formal Proofs (2026-07-20) and arXiv:2608.00222 documents counterexamples in dimensions >2. (The Conversation, 2026-07-22; arXiv.) The post’s Aug 3 statement is therefore **factually supported**.
- **Non-sofic groups:** OpenAI announced on 2026-08-01 that its internal Astra model produced ten mathematical advances, including “a construction establishing the existence of non-sofic groups”; the results were formalized in Lean and released with reasoning walkthroughs (OpenAI, “Ten advances in mathematics and theoretical computer science,” 2026-08-01). The post’s Aug 3 statement is **factually supported** (with the caveat that the work is human–model collaboration and the proof is under community review).
- **Fermat’s Last Theorem formalization:** Anthropic announced on 2026-09-04 that Claude, working largely autonomously over 11 days, produced a complete Lean 4 proof of FLT (13 million lines; 29,500 intermediate theorems), following the Darmon–Diamond–Taylor exposition; Kevin Buzzard reviewed it. This came **after** the August post and is a concrete counterexample to “impossible with the LLM model” for large-scale formalization.
- **Riemann hypothesis:** On 2026-11-20, Alpöge announced a proof of the Riemann hypothesis found with Claude and formally verified in Lean; the Clay Mathematics Institute acknowledged the announcement and is evaluating it; Science (Dec 2026) describes a global effort to understand the massive Lean proof. This also came after the August post and undercuts “ultimately useless.”
- **The logical sentence “you cannot build on them if you understand why they are true”:** As written, this is the opposite of mathematical practice: understanding why a theorem is true is precisely what enables building on it. The intended claim may have been “if you *don’t* understand why they are true,” but the text as posted is a logical slip.
- **“Founder of OpenAI admitted he cannot get his system to teach him anything”:** No source/link located; `[UNVERIFIED]`. OpenAI executives have said models are not yet reliable teachers and that AI progress is uneven, but the specific admission is not established here.
- **“No model of itself” / “cannot think”:** These are philosophical/empirical claims, not settled technical facts. Current LLMs have limited self-monitoring and can be trained to model their own uncertainty; whether that constitutes “a model of itself” or “thinking” is definitional. The strong claim that they “cannot categorise ideas or synthesise understanding” is contradicted at least in the narrow sense by the 2026 mathematics results (cross-domain synthesis, formal proof construction), though those systems operate with human prompting, tools, and verification.
- **“Erdős problems (useless)”:** Opinion; several Erdős problems are mathematically substantive, and recent work is not “useless”: OpenAI’s 2026 results include Erdős problems 183, 146, and 180, and Erdős problem 1196 was recently proved. “Useless” is not a technical assessment.

**Assessment:** **Contradicted/overstated** on the strong impossibility and “ultimately useless” predictions; **logical slip** on “build on them if you understand”; **unverified** on the founder quote. The philosophical question of whether LLMs “think” remains open; this audit does not resolve it, but the feed presents one side as settled fact. Confidence high on the 2026 events; high on the logical slip.

**Correction:** “LLMs are autoregressive token predictors, but they can perform substantive mathematical work when coupled to tools, search, and formal verification. In 2026, Claude found a Jacobian counterexample, OpenAI’s Astra produced non-sofic-group and other results, Claude formalized Fermat’s Last Theorem in Lean, and a Claude-assisted Riemann-hypothesis proof was announced. Whether this constitutes ‘thinking’ or ‘understanding’ is a separate philosophical question; claims of impossibility or ultimate uselessness are not supported.”

---

### MA-20 — Medium — “Two camps” scaling story and hardware-cost estimates are overgeneralized

**Claims/locations (`[OBSERVED]`):**
- `3n4jry4mfcf2v` (2026-12-13 06:25:00): “There are two ways to do this as I've outlined: * A very large model, which requires equipment costing more than several million dollars to run and a massive power bill. * A longer and more intensive training schedule over a smaller model, reaching the same number of computations.”
- `3n4jry4rgft26`: “The first scenario is what OpenAI and Anthropic bet the future on. The second scenario is what Meta, China and open-source AI bet the future on instead.”
- `3lywekbq6is2k` (2025-09-16 03:22:05): “Terabytes of RAM, insane and exotic networking equipment, brand new architectures, 100s of billions of dollars in one time engineering costs to impedance match currently popular mathematical models…”

**Verification (`[OBSERVED]`/`[DERIVED]`):**
- **Compute-optimal scaling:** The “large model vs long training of a smaller model at equal compute” is a real trade-off formalized by Chinchilla (Hoffmann et al., 2022): for a fixed compute budget, model size and training tokens should scale roughly proportionally (≈20 tokens/parameter in their fit); the compute-optimal model was smaller and trained longer than Kaplan-era practice. But it is not a clean industry split.
- **Lab strategies:** OpenAI and Anthropic train large frontier models and also optimize data/post-training/inference; Meta has trained large open-weight models (Llama 3.1 405B; Llama 4), and Chinese labs train large MoE models (DeepSeek-V3 671B total params; Qwen 235B/1T-class). Open-source/weight labs also use large models and long training. The claim “OpenAI and Anthropic = big model; Meta/China/open-source = smaller/longer” is **overgeneralized** and partly false.
- **Hardware cost:** A single 8×H100 node costs ~$300k–$400k; a frontier training cluster of thousands to tens of thousands of GPUs costs hundreds of millions to billions of dollars, with power/cooling in the tens to hundreds of MW. “Equipment costing more than several million dollars” is literally true but understates the frontier by 2–3 orders of magnitude. “100s of billions of dollars in one time engineering costs” conflates annual capex (Microsoft/Amazon/Alphabet/Meta combined AI capex has been reported above $300B/year by 2025–26) and long-term commitments (Anthropic’s $518B cloud/compute commitments) with “one-time engineering”; **overstated/ambiguous**.
- **“Terabytes of RAM”:** Modern AI servers can have 1–2 TB host DRAM plus hundreds of GB of GPU HBM; a cluster has petabytes. The phrase is fine as a scale intuition, not a precise claim.

**Assessment:** **Overstated/overgeneralized.** The compute-optimal trade-off is real; the lab-camp dichotomy is not. Confidence high on Chinchilla and model sizes; medium on capex figures.

**Correction:** “Compute-optimal scaling balances parameters and tokens; all major labs use large models, long training, post-training, and inference-time compute. Frontier training clusters cost hundreds of millions to billions, and annual AI capex is in the hundreds of billions industry-wide — not a one-time ‘several million’ engineering cost or a clean OpenAI/Anthropic vs Meta/China split.”


### MA-21 — Low — “Black-hole image is a machine-learning model” and “upload the brain by mapping axon-synapse connections” are inaccurate

**Claims/locations (`[OBSERVED]`):**
- `3lto35agmbv2c` (2025-07-11 05:06:35): “It's not an actual photograph but a machine learning model that uses the very assumptions … of the existence of black holes (as singularities without physical explanation) TO generate black hole conclusions.”
- `3l3l7m77bhj2v` (2024-09-07 15:43:57): “In AI research, people hope to ‘upload’ their brain by mapping axon-synapse connections.”

**Verification (`[OBSERVED]`):**
- **EHT image:** The 2019 M87 Event Horizon Telescope image is a reconstructed interferometric image, not a direct optical photograph. The EHT imaging pipeline used **CLEAN/DIFMAP** (inverse modeling with point-source deconvolution) and **RML/sparse-prior forward modeling** (`eht-imaging`, `SMILI`), plus later Bayesian sampling (`THEMIS`, `Comrade`) for the 2024 persistent-shadow analysis. These are physics/regularized-optimization methods, not a “machine learning model”; the priors (positivity, limited field of view, entropy/smoothness/sparsity) are explicit assumptions, and the EHT collaboration reports extensive synthetic-image tests. Calling it “a machine learning model” is inaccurate. (EHT Collaboration, ApJL 2019, Paper IV, DOI 10.3847/2041-8213/ab0e85; A&A 2024 persistent-shadow paper.)
- The deeper point that an image depends on assumptions/priors is legitimate and discussed in the EHT papers; the dispute about black-hole interpretation is a physics/interpretation issue, not evidence of an ML model.
- **Whole-brain upload:** Connectomics is a major neuroscience field, but whole-brain emulation is not mainstream “AI research” and a wiring diagram is not sufficient for function. The *C. elegans* connectome (302 neurons) is the canonical test case: structure constrains dynamics, but synapse counts are poor predictors of activity, the connectome omits molecular identity, graded potentials, neuromodulation, extrasynaptic/peptidergic signaling, and plasticity; connectome-constrained models can reproduce some pairwise causal effects but not behavior or learning (Science Advances 2025, “The C. elegans connectome at 40”; PMC11160579; PMC12485687; PMC13041780). Mapping axon-synapse connections is necessary but far from sufficient for “upload.”

**Assessment:** **Contradicted** for EHT ML claim; **overstated/misleading** for connectome upload. Confidence high.

**Correction:** “The EHT image is an interferometric reconstruction using CLEAN and RML/sparse-prior methods (plus Bayesian sampling in later analyses), not a machine-learning generative model. A connectome is a wiring diagram; whole-brain emulation would additionally require neuronal dynamics, molecular/cell-type properties, neuromodulation, and plasticity, and is not a mainstream AI research program.”

---

### MA-22 — Low — “AI can never work,” “AI is a meme,” and “cannot embed itself in reality / form networks” are predictions/opinion now under pressure

**Claims/locations (`[OBSERVED]`):**
- `3lkhmelxv7d24` (2025-03-16 02:36:11): “you cannot upload your intelligence and AI is a meme.”
- `3lkhmetjxcd24`: “he writes this but doesn't quite explain why AI can never work. But this is basically correct.”
- `3lywi2vlk5s2k` (2025-09-16 04:25:11): “It cannot embed itself in reality. It cannot form networks. It can only create remakes.”
- `3mflfftx5462k` (2026-02-24 05:05:55): “AI can talk to you, be your friend, even persist between sessions.” (The remainder of the post contains an abusive slur and is omitted.)
- `3mflfftxazc2k` (05:05:55): “The AI will rot too, as the data diverges, expertise is lost, and one day the infrastructure itself fails.”

**Verification (`[OBSERVED]`/`[INFERENCE]`):**
- “AI can never work” is not a technical argument; it is a prediction/opinion. By Dec 2026, LLM systems perform many practical language, coding, search, and mathematical tasks (with hallucination and reliability limits), and have been used in agentic coding and theorem formalization (see S-04). Whether current LLMs merit the word “intelligence” is a definitional/philosophical question; “can never work” is unsupported.
- “Cannot form networks” is ambiguous. LLMs are networks (neural networks) trained on data; multi-agent systems/tool networks exist; if the claim means “cannot form human-like social networks,” that is a philosophical/sociological assertion, not a technical result.
- “Can only create remakes”/“cannot embed itself in reality” is an interpretation of generative models as interpolation; it ignores tool use, search, code execution, formal verification, and in-context learning, and is not an established theorem.
- The AI-friend/attachment and “AI rot” claims are predictions about social/economic effects; plausible concerns (sycophancy, dependency, data quality, infrastructure) but not established facts. They are `[INFERENCE]`.

**Assessment:** **Opinion/overstated**, not technical errors. The strong “can never work” prediction is contradicted by 2025–26 capabilities; the normative/social claims are outside technical verification.

**Correction:** Separate empirical capability claims from definitions of intelligence and from social predictions. State that current systems are powerful statistical models with real limits, not that they “can never work” or “can only remix.”

---

### MA-23 — Low — LLM-assisted physics/model-comparison claims: model dates check out; specific outputs are unverified and LLM agreement is not validation

**Claims/locations (`[OBSERVED]`):**
- `3mahxz7cv222p` (2025-12-21 05:22:15): “I had ChatGPT 5.1 Pro translate and mark up an important but little known paper by V. Fook (1926). It messed up the equation references but you can follow what he's doing easily. In this paper he creates a fictitious 5th dimension that helps him derive KG later.”
- `3mai4ryemnc2o` (06:47:35): “Did a massive paper search, found the material in 10 minutes… then had it double check for me.”
- `3mai4ryepl62o` (06:47:35): “checked by 10 different instances of the highest powered LLMs.”
- `3mai4ryeqkh2o`: “But the LLM (Opus 4.5) actually corrected me and told me I had just accidentally derived the fine structure constant.”
- `3mai4ryerju2o`: “All LLMs I've ran it through agree with the math, just not the foundations which is expected due to their QED bias.”
- `3makfoqzr5t2c` (2025-12-22 04:32:16): “ChatGPT says no one else has found this…”

**Verification (`[OBSERVED]`/`[UNVERIFIED]`):**
- **Model/date check:** GPT-5.1 Pro was rolled out 2025-11-19; Claude Opus 4.5 launched 2025-11-24. Both existed before the 21–22 Dec 2025 posts. “ChatGPT 5.1 Pro” and “Opus 4.5” are therefore valid names. The paper is by **V. Fock** (Vladimir Fock), not “V. Fook”; Fock’s 1926 *Zeitschrift für Physik* 39:226–232 paper, “Über die invariante Form der Wellen- und der Bewegungsgleichungen für einen geladenen Massenpunkt,” is a 5D/Kaluza–Klein-style treatment of wave equations for a charged mass point (the “Klein–Fock–Gordon” equation lineage). The description “creates a fictitious 5th dimension that helps him derive KG later” is roughly consistent with Fock’s 5D paper, though “derive KG later” is loose. Whether GPT-5.1 Pro “messed up the equation references” is plausible but no translated file/output was supplied; `[UNVERIFIED]`.
- **“10 different instances of the highest powered LLMs” / “All LLMs agree”:** No prompts, model versions, temperatures, or outputs supplied. LLM agreement is not independent validation; sycophancy and correlated errors are documented (Sharma et al., “Towards Understanding Sycophancy in Language Models,” arXiv:2310.13548; BrokenMath benchmark for theorem-proving sycophancy). The same equation was later admitted to have “two really stupid errors” (first-wave C-07/F9). The first-wave audits already establish this methodological failure (audit 05 F9; audit 06 V-08); this audit confirms the claim appears again in C7.
- **“ChatGPT says no one else has found this”:** An LLM’s web/search answer is not a novelty search; no citations/index search supplied. The underlying fine-structure formula and `8/e^7` coincidence are already audited in first-wave F1–F3.
- **“Opus 4.5 corrected me”:** Could have happened, but without transcript it is `[UNVERIFIED]`; a model “correcting” a derivation is not evidence unless the resulting math is independently verified. It also sits uneasily with the later “two really stupid errors” admission.

**Assessment:** **Partially supported** on model names/dates and Fock paper existence; **unverified** on translation quality, model outputs, and novelty check; **methodologically invalid** as validation (already first-wave). Confidence high on dates/Fock; low on outputs.

**Correction:** “Use the correct spelling Fock. Label LLM interactions as tool logs, publish prompts/outputs/model versions if used, and do not treat agreement or a model’s ‘correction’ as validation; verify the mathematics independently.”

---

### MA-24 — Low — “Sharding” is confused with replication; the repetition-code example is correct

**Claims/locations (`[OBSERVED]`):**
- `3mh5lrj3oft2z` (2026-03-16 04:12:43): “Sharding is best explained through the simplest possible redundant code.”
- `3mh5lrj3pf42z`: “But repeat it three times: Nine Nine Nine. You can now corrupt any one word and the majority will still be correct, so you can always recover the message.”

**Verification (`[OBSERVED]`):**
- Repeating a symbol three times and majority-voting is a **3-repetition code**, which corrects any single-symbol error (minimum Hamming distance 3; correction radius 1). That specific statement is correct.
- **Sharding** is horizontal partitioning: different shards hold different subsets of the data, which scales writes/storage but does not by itself provide redundancy against shard loss. **Replication** stores copies of the same data on multiple nodes; erasure coding stores parity fragments. The post describes redundancy/majority coding, not sharding. (Google Cloud “What is data sharding”; Aalto CS “Data Distribution: Replication, Sharding”; Microsoft Azure “Redundancy, Replication, and Backup.”)
- This finding is limited to terminology; the surrounding thread’s targeting content is out of scope and not reproduced.

**Assessment:** **Contradicted** on terminology; **supported** on the repetition-code example. Confidence high.

**Correction:** “Sharding partitions data across nodes; replication/erasure coding provides redundancy. Repeating a symbol three times allows majority recovery from one error (a 3-repetition code), not sharding.”

---

### MA-25 — Low — Data-centre capacity and “coming computer part shortage” are unverified/partially supported

**Claims/locations (`[OBSERVED]`):**
- `3mh5lrvgtwd2z` (2026-03-16 04:12:43): “there is more shelved equipment waiting to be powered on than actively powered equipment.”
- `3mgdaq72m2k2x` (2026-03-05 16:46:07): “Given the coming computer part shortage, their destruction will be permanent.”

**Verification (`[OBSERVED]`/`[UNVERIFIED]`):**
- No source or dataset is provided for “more shelved equipment than actively powered.” It is plausible that some operators have delayed/unpowered GPU capacity due to power/grid constraints (widely reported), but the comparative aggregate claim is `[UNVERIFIED]`.
- A “coming computer part shortage” in March 2026 was a prediction. By Dec 2026, GPU street prices (RTX 5090 $7k–$9k vs $1,999 MSRP) and reporting of memory shortages indicate significant supply tightness; this **partially supports** the prediction at the retail/hardware level, but not “permanent” destruction or a general shortage across all components. `[INFERENCE]`.
- These are secondary to the operational thread; no targeting detail is reproduced.

**Assessment:** **Unverified/partially supported.** Confidence low on the aggregate capacity claim; medium on late-2026 shortage conditions.

**Correction:** “Cite capacity/power data for shelved equipment; distinguish temporary memory/GPU supply tightness from a permanent part shortage.”

---

### 5.1 Additional claims considered, not separately scored

- **“AI writing workflow”** (`3lrcckmqdic2y`, `3lrcckykc7k2y`, `3lrcfdq6fj22a`): “Reasoning LLM = Free brain storming partner, amazing archivist and research assistance”; “The moment you allow it to write for you without imposing a structure on its time you lose the ability to write”; “with LLMs you'll be able to ask it to find the differences between revisions.” These are subjective workflow opinions; the revision-diff use is plausible tool use (no output supplied).
- **“Transactive memory”/cognitive collapse** (`3lywgxbe6hc2k`, `3lywhn37vos2k`, `3lywhn37rrs2k`): transactive memory is a real psychological concept (Wegner, 1985); applying it to human–AI interaction and predicting organisational/cognitive collapse is `[INFERENCE]`, not a technical result. The arithmetic \(N(N-1)/2\) for six people (15) is correct.
- **“Hallucination is just a chain with one mistake”** (`3lywgamr44s2k`): a simplification; hallucination also arises from missing/conflicting training data, uncertainty miscalibration, pattern completion, and decoding; not a single mechanism. Low-level imprecision; covered by MA-01’s “next-token” reductionism.
- **“AI cannot read/write pedagogy”** and **“AI will rot”** (`3mflfftxazc2k`): speculation about data quality/infrastructure; no evidence supplied. Treated as `[INFERENCE]`.
- **“AI research hopes to upload a brain”** (`3l3l7m77bhj2v`): addressed in MA-21.
- **“Humans are better at extrapolation; models at interpolation”** (`3lywfqzqtqs2k`, `3lywfrc5lec2k`, `3lywi2vlk5s2k`): an unsupported generalisation. LLMs are trained to generalize beyond training examples (that is the point of held-out evaluation/in-context learning), though they fail in specific out-of-distribution cases; “interpolation vs extrapolation” is not a settled technical dividing line. Treat as `[INFERENCE]`/opinion.
- **Claude’s book-page assertion** (`3lrcbsb4bls2y`, 2025-06-11 01:42:50: “Claude insists that the original coin with a clear NU 21 inscription is on page 153 of Joseph Campbell's work”): a model factual claim used as research lead, not a verified source; it illustrates why LLM assertions require independent checking. `[UNVERIFIED]`.
- **“AI is finding stuff … it all checks out”** (`3lsexb34hmc2f`, 2025-06-24 20:37:40): no subject, document, or citations supplied; `[UNVERIFIED]`.
- **“AI can read a document in seconds that would take a human an hour”** (`3lywfrc5lec2k`): plausible rough order of magnitude for machine reading/search, not a measured benchmark; not scored.
- **“AI is a tool”** (`3lrccktwbv22y`, etc.): normative/opinion, not auditable.
- **“Most important theory of warfare”** (OODA): opinion; addressed in MA-17.
- **“AI was an ancient esoteric/occult technique”** (`3n4jcwczysy2d`): non-technical historical/religious claim, no primary evidence; out of technical scope and not scored. It is noted because the AI101 series frames its technical history with it; no operational or factual conclusion in this audit depends on it.


---

## 6. Claims that check out (supported/corrected)

These are the feed’s strongest technical/historical assertions; they are listed so the audit is not read as purely negative. “Supported” means independently confirmed in the primary source consulted; where the feed overstates, the correction is noted.

**S-01 — Chain-of-thought priority (4chan, July 2020).** `3lywekbql722k` (2025-09-16): “reasoning models … a neat hack called chain-of-thought that was first proposed on image boards, not AI researchers.” The Atlantic (Alex Reisner, 2026-04-14, “The Strange Origin of AI’s ‘Reasoning’ Abilities”) documents 4chan AI Dungeon players in July 2020 asking GPT-3 characters to solve math step-by-step, posting examples on X; a LessWrong blogger (Zach Robertson) independently published a similar “amplify GPT3” method in July 2020. Google’s Wei et al. paper (arXiv:2201.11903, Jan 2022) initially claimed to be “the first” to elicit chain-of-thought; The Atlantic reports that claim was removed in later versions. **Assessment:** priority claim **substantially supported** with nuance: community precursors (4chan and LessWrong) predate the research paper; “not AI researchers” is too absolute (individual researchers had related ideas; the formal paper came later); calling it a “hack” is opinion.

**S-02 — Early feedback control, the Bat, and Wiener.** Drebbel’s ≈1620s thermostat is documented as an early automatic temperature regulator and “the first feedback device of purely European origin” (Smithsonian feedback-history PDF; UTA history; Brill *Nuncius* 2013). The Bat (SWOD Mk 9/ASM-N-2) was a U.S. Navy/NDRC radar-guided glide bomb, the first fully automatic guided missile used operationally and often called the first fire-and-forget guided weapon (AusAirPower; Smithsonian NASM; designation-systems.net). Wiener wrote *Cybernetics* (1948), “Behavior, Purpose and Teleology” (1943, with Bigelow and Rosenblueth), *The Human Use of Human Beings* (1950), refused a weapons-company report (“A Scientist Rebels,” *Atlantic*, Jan 1947), and used the Monkey’s Paw warning. **Corrections:** “Bomb MK 57” is wrong; Ohka was rocket-powered, not a pure glider; “first” control loop should be “one of the first” given ancient feedback devices; “most important theory of warfare” (OODA) is opinion.

**S-03 — 2025–26 market/financial facts.** DeepSeek-R1 released 2025-01-20; the 2025-01-27 selloff wiped ≈$1T from U.S. tech value (Bloomberg/Guardian), with Nvidia losing ≈$589B–$593B (largest one-day market-cap loss). OpenAI’s 2025 operating loss was $20.92B on $13.07B revenue; Anthropic’s 2025 operating loss was $8.06B on ≈$4.6B revenue (leaked audited docs/IPO prospectus reported June/Sep 2026). Perplexity spent ≈164% of 2024 revenue on compute/cost (The Information; secondary summaries), with gross margins −219% in Q4 2025 before improving. Claude Max launched 2025-04-09 at $200/month. RTX 5090 street prices rose to ≈$7k–$9k by Dec 2026 vs $1,999 MSRP amid memory shortages. **Corrections:** “early January” should be 20 Jan; the “$1T” is aggregate U.S. tech-market value, not “western economies”; the $40/5h Claude spend is an unverified anecdote; Perplexity’s later margins improved.

**S-04 — 2026 AI mathematics results.** Jacobian-conjecture counterexample announced 2026-07-20 by Levent Alpöge using Anthropic’s Claude Fable 5 (The Conversation 2026-07-22; arXiv:2608.00222; Archive of Formal Proofs entry); OpenAI’s internal Astra produced ten results including the existence of non-sofic groups, announced 2026-08-01 and formalized in Lean (OpenAI “Ten advances…”); Anthropic announced a complete Lean 4 proof of Fermat’s Last Theorem on 2026-09-04 (13M lines, 29,500 intermediate theorems, reviewed by Kevin Buzzard); a Claude-assisted Riemann-hypothesis proof was announced 2026-11-20, Lean-verified, and is under Clay Institute/community review (Science Dec 2026; Clay update). **Status:** these are `[OBSERVED]` company/preprint announcements with human review; some are still under formal community review. They do not establish “AI consciousness,” but they do refute “impossible with the LLM model”/“ultimately useless” for mathematical work. The weaker historical point that computerised/automated proof is not new is also **supported**: automated theorem proving dates to the 1950s–60s, the four-colour theorem was computer-assisted in 1976, and EQP solved Robbins in 1996.

**S-05 — Mark I Perceptron hardware.** The Mark I had a 20×20 array of cadmium-sulfide photocells (400), 512 association units, and 8 response units with motor-driven potentiometers; it learned A→R weights by an error-correction rule, and the first public July 1958 demonstration was an IBM 704 simulation (Laplace’s Mini World; Rosenblatt 1958; Hay et al. 1960; Smithsonian). **Corrections:** “8-bit digital classification” misdescribes an electromechanical/analog machine with 8 response units; “first perceptron was analog” ignores the prior digital simulation; “most early digital perceptrons in FORTRAN” is unverified.

**S-06 — ML fundamentals.** The perceptron is a linear classifier; a single layer cannot learn non-linearly-separable functions such as XOR/parity (Minsky & Papert 1969; Laplace’s Mini World). The thread’s linear model \(Y'=w_1X_1+w_2X_2+b\), train/validation split, overfitting, cost functions (MSE/logistic loss), stochastic gradient descent, and “35 data points vs billions/trillions” are correct in substance. The closing claim that “the perceptron cannot fit all the types of data you encounter in this world” (`3n4jry5f4ft2t`) is supported for single-layer linear perceptrons.

**S-07 — LISP, McCarthy, cybernetics.** LISP was developed by John McCarthy at MIT in 1958 and is the second-oldest high-level programming language in widespread use after FORTRAN (CACM obituary; IEEE Spectrum). McCarthy coined “artificial intelligence” in the 1955 Dartmouth proposal; cybernetics was largely sidelined at the 1956 Dartmouth workshop (Nature Machine Intelligence 2019; HDSR 2019). **Corrections:** FORTRAN is not “symbolic”; LISP mapped to LISP machines; “nothing AI related to LISP” is false; McCarthy’s personal motive is unverified.

**S-08 — Reference history and model dates.** Shannon’s 1948 paper founded information theory and studied n-gram entropy; his 1951 paper predicted printed English using n-gram statistics. The “AI effect” is a real term/phenomenon. OpenAI o3/o4-mini launched 2025-04-16; Claude 4 on 2025-05-22; GPT-5.1 Pro on 2025-11-19; Claude Opus 4.5 on 2025-11-24; DeepSeek-R1 on 2025-01-20. V. Fock’s 1926 paper exists. **Corrections:** Shannon did not predict LLM architecture; “V. Fook” is Fock; Twitter-in-the-60s is speculative.

---

## 7. Relation to first-wave audits (avoiding duplication)

First-wave audits already cover the following; this audit does **not** re-score them except where the same claims recur:

- **LLM agreement as validation:** `audits/05-cirnosad-technical-claims.md` F9 (and C-04); `audits/06-red-team-cogsec.md` V-08/A-18/CH-03; `RED_TEAM_AUDIT.md` D-04. The present audit notes recurrence in C7 (`3mai4ryerju2o`, `3mai4ryepl62o`, `3mai4ryeqkh2o`) and cross-references rather than duplicating.
- **Fine-structure toy equation and `8/e^7`:** first-wave F1–F3. The current audit only notes that C7’s “ChatGPT says no one else found this” is not a novelty check; it does not redo the numerical analysis.
- **“Dirac/KG from aether mesh,” “all QM,” “zero new physics,” “photons disproved,” “pedagogy proven wrong”:** first-wave F5–F7/C-13–C-20. These are physics-scope findings, not AI/CS; not re-audited here.
- **Prior-art/citation integrity:** first-wave 04; not re-audited.
- **New material in this audit:** the AI101 series (C1), AI Economic Meltdown (C2), Future of Mathematics (C3), jailbreak/LLM-use claims (C4), P–N junction physics (C5), semiconductor/data-centre “war game” technical claims (C6), LLM-assisted physics model claims (C7), and scattered AI/CS claims (C8). None of the nine clusters is treated in the first-wave audits.

---

## 8. Coverage, confidence, and gaps

### 8.1 Coverage

| Dimension | Coverage |
|---|---|
| Feed rows read/screened | 4,199 / 4,199 (`sources/cirnosad-bsky-posts.jsonl`) |
| Date range | 2024-09-01 to 2026-12-13 UTC |
| Keyword screen | 307 + 73 + 96 raw hits (with overlap and false positives) |
| Manual triage | 332 posts in nine clusters (table counts; initial unique cluster set 334 indices) |
| AI101 | 90 posts (root `3n4jcwb6vvj2t`, 2026-12-13) — all read |
| AI Economic Meltdown | 99 posts (root `3lywcgd3ses2k`, 2025-09-16) — all read |
| Future of Mathematics | 17 posts (root `3ms6pi265tc2a`, 2026-08-03) — all read |
| Jailbreak / LLM-use | 31 posts (2025-06-10/11 + 2025-06-24) — all read |
| P–N junction | 9 posts (technical segment 2026-11-06) — all read |
| Semiconductor/data-centre war game | 51 posts (2026-03-05/16) — technical assertions read; operational targeting content excluded |
| LLM-assisted physics | 23 posts (2025-12-21/22) — read; overlaps first-wave C-04/C-07 |
| Scattered claims | 12 posts (2024-09-07 to 2026-02-24) — read |
| Claim checklist | 68 rows in §4 |
| Itemized findings | 25 (0 Critical, 7 High, 11 Medium, 7 Low) |
| Supported-claims register | 8 groups (S-01…S-08) |

**Exclusion note:** The March 2026 “war game” threads contain operational attack suggestions against data centres and fabs; the June 2025 thread contains sensitive nuclear-weapons language. Those portions are explicitly **out of scope** and were not evaluated for operational accuracy, reproduced, or amplified. Non-technical ideology, slurs, and personal abuse were not audited.

### 8.2 Confidence by finding

- **High confidence:** MA-01 (architecture), MA-02 (detection), MA-04 (inference price trend), MA-05 (semiconductor geography/EUV/Intel — except facility cost/staff exact numbers), MA-06 (P–N physics), MA-07 (Wiles/Lean, Robbins), MA-08 (FLOPs), MA-09 (scaling/double descent), MA-10 (regularization definition/model collapse), MA-11 (data stock projection), MA-12 (developer time), MA-13 (Shannon), MA-14 (Mark I specs), MA-15 (LISP/FORTRAN/LISP machines), MA-19 (2026 math results), MA-21 (EHT), MA-24 (sharding/repetition code). **Confidence: high.**
- **Medium confidence:** MA-03 (jailbreak claims — unverified, safety cards are aggregate; exact user interaction unknown), MA-16 (Bat/Ohka), MA-17 (Wiener/Drebbel “first” and exact warnings), MA-18 (financial/staff figures from paywalled/leaked sources), MA-20 (capex/strategy), MA-23 (LLM outputs/translation), MA-25 (capacity/shortage). **Confidence: medium.**
- **Low confidence / unverified:** specific LLM outputs (“Opus 4.5 corrected me,” GPT-5.1 Pro translation quality, “10 instances,” ChatGPT novelty check, “founder admitted”), jailbreak interactions, exact “shelved equipment” comparison, war-scenario helium claims. **Label: `[UNVERIFIED]`.**

### 8.3 Gaps and limits

1. **No transcripts or artifacts** for any model interaction; model version, prompt, and output are unknown. The audit cannot determine whether the claimed jailbreaks or “corrections” occurred.
2. **Mirror, not X primary:** dates are mirror `createdAt`; X edit history and deleted material are unavailable. Some posts are marked `[OUTDATED]` by the mirror.
3. **2026 sources are very recent:** the Jacobian/non-sofic/RH/FLT results are 2026 announcements; the RH proof and some formalizations are under community/Clay review. The audit uses them only to test the feed’s strong impossibility predictions, not to certify the mathematics.
4. **Architecture of 2026 models:** Claude Fable 5 and OpenAI Astra are not publicly documented in full architectural detail; the MA-01 architecture correction applies to standard autoregressive transformer LLMs (the class the feed itself discusses). If a 2026 model departs from a standard transformer, the specific word “transformer” should be re-checked.
5. **Paywalls:** Bloomberg, WSJ, The Information, Science, and some Reuters/FT items were read via headlines, summaries, or secondary reporting; figures are cross-checked where possible and labeled accordingly.
6. **Non-English/non-text media:** diagrams/videos referenced in the AI101 thread (e.g., Drebbel diagram) were not in the JSONL; only text was audited.
7. **No code/benchmarks** were supplied by the feed; the audit did not run LLM benchmarks. Statements about “superior to most junior engineers” are treated as unsupported, not empirically tested.
8. **Historical motive claims:** Wiener/McCarthy personal motives and “occult origin” framing are not established by the sources; they are flagged, not inferred further.

---

## 9. Recommended corrections to the public record (prioritized)

1. **MA-07:** Correct the Wiles/Lean timeline and the Robbins problem name/history; acknowledge the September 2026 Lean FLT result as subsequent to the August post.
2. **MA-06:** Replace the P–N-junction explanation: depletion region = fixed ionized dopants/no mobile carriers; barrier ≈ \(qV_{bi}\), not \(E_g\); forward current = electron + hole injection; band gap is a material property.
3. **MA-05:** Correct “only Korea/Taiwan” and “everyone uses EUV”; attribute Intel’s Israel expansion freeze to its broader financial/foundry situation, not the 14900K bug alone; correct headcount conflation.
4. **MA-01/MA-02:** Replace “Markov chain/supervised classifier/Gaussian process” with a transformer/autoregressive/self-supervised explanation; withdraw “you can reliably tell AI-generated text via top-k tail thinning” and “humans can tell intuitively.”
5. **MA-04:** Separate inference price declines, training/capex increases, and consumer GPU street prices; qualify “Moore’s law is dead” by metric.
6. **MA-03:** Label the jailbreak/MRR claims as unverified anecdote; do not present them as capability evidence; if retaining, publish logs and submit to the relevant safety process.
7. **MA-08/MA-09/MA-10/MA-11/MA-12:** Correct the Avogadro-FLOPs “threshold,” the double-descent contradiction, the regularization definition, the data-exhaustion claim, and the 90% developer-time claim.
8. **MA-13/MA-14/MA-15:** Correct Shannon 1948 vs 1951; Mark I “8-bit digital” and “first analog” claims; FORTRAN/LISP “symbolic” and LISP-hardware claims; remove unsupported personal-motive claims.
9. **MA-18/MA-19/MA-20:** Correct “early January” DeepSeek date; separate verifiable losses/pricing from the unverified $40 anecdote and “superior to junior engineers”; acknowledge 2026 AI mathematics results and retract “impossible/useless” predictions; correct the two-camp scaling story.
10. **MA-21–MA-25:** Correct EHT “ML model,” connectome-upload framing, “AI can never work” absolute, sharding/replication terminology, and unverified capacity/shortage claims.

---

## 10. References (selected primary sources)

**Model/system documentation and release notes**
- OpenAI, “Introducing OpenAI o3 and o4-mini” (2025-04-16), https://openai.com/index/introducing-o3-and-o4-mini/ ; “OpenAI o3 and o4-mini System Card,” https://openai.com/index/o3-o4-mini-system-card/ ; “OpenAI o3-mini System Card” (2025-01-31), https://openai.com/index/o3-mini-system-card/ .
- Anthropic, “Introducing Claude 4” (2025-05-22), https://www.anthropic.com/news/claude-4 ; “Introducing Claude Opus 4.5” (2025-11-24), https://www.anthropic.com/news/claude-opus-4-5 ; “Formalizing Fermat’s Last Theorem” (2026-09-04), https://www.anthropic.com/research/formalizing-fermats-last-theorem ; “Riemann zeta” research page, https://www.anthropic.com/research/riemann-zeta .
- OpenAI, “Ten advances in mathematics and theoretical computer science” (2026-08-01), https://openai.com/index/ten-advances-in-mathematics/ .
- OpenAI Help Center, “ChatGPT release notes” (GPT-5.1 Pro, 2025-11-19), https://help.openai.com/en/articles/6825453-chatgpt-release-notes .
- DeepSeek, “DeepSeek-R1 Release” (2025-01-20), https://www.deepseek.com/en/news/deepseek-r1 .

**Architecture, ML, and AI detection**
- A. Vaswani et al., “Attention Is All You Need” (2017), arXiv:1706.03762.
- Hang Li, “Language Models: Past, Present, and Future,” *Communications of the ACM* (2022-07-01), https://cacm.acm.org/research/language-models/ .
- Hugging Face, “Summary of the tokenizers,” https://huggingface.co/docs/transformers/main/en/tokenizer_summary .
- S. Sadasivan et al., “Can AI-Generated Text be Reliably Detected?” (2023), https://arxiv.org/abs/2303.11156 .
- OpenAI, “New AI classifier for indicating AI-written text” (2023-01-31; discontinued 2023-07-20), https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text/ ; Ars Technica, “OpenAI discontinues its AI writing detector due to ‘low rate of accuracy’” (2023-07-26), https://arstechnica.com/information-technology/2023/07/openai-discontinues-its-ai-writing-detector-due-to-low-rate-of-accuracy/ .
- J. Wei et al., “Chain-of-Thought Prompting Elicits Reasoning in Large Language Models” (2022), https://arxiv.org/abs/2201.11903 ; Alex Reisner, “The Strange Origin of AI’s ‘Reasoning’ Abilities,” *The Atlantic* (2026-04-14), https://www.theatlantic.com/technology/2026/04/4chan-ai-dungeon-thinking-reasoning/686794/ .
- A. Sharma et al., “Towards Understanding Sycophancy in Language Models” (2023), https://arxiv.org/abs/2310.13548 .
- N. Shumailov et al., “AI models collapse when trained on recursively generated data,” *Nature* 631, 755–759 (2024), https://www.nature.com/articles/s41586-024-07566-y ; M. Gerstgrasser et al., “How Bad is Training on Synthetic Data? A Statistical Analysis of Language Model Collapse” (2024), https://arxiv.org/html/2404.05090 .
- J. Kaplan et al., “Scaling Laws for Neural Language Models” (2020), arXiv:2001.08361; J. Hoffmann et al., “Training Compute-Optimal Large Language Models” (2022), arXiv:2203.15556.
- R. Schaeffer et al., “Are Emergent Abilities of Large Language Models a Mirage?” NeurIPS 2023, https://proceedings.neurips.cc/paper_files/paper/2023/file/adc98a266f45005c403b8311ca7e8bd7-Paper-Conference.pdf .
- P. Villalobos et al., “Will we run out of data? Limits of LLM scaling based on human-generated data” (2024), https://epoch.ai/publications/will-we-run-out-of-data-limits-of-llm-scaling-based-on-human-generated-data ; arXiv:2211.04325.
- Epoch AI, “The plunging price of thought” (2026-09-22), https://epoch.ai/publications/the-plunging-price-of-thought ; “LLM inference prices have fallen rapidly but unequally across tasks,” https://epoch.ai/data-insights/llm-inference-price-trends ; a16z, “Welcome to LLMflation,” https://a16z.com/llmflation-llm-inference-cost .
- Epoch AI, “Training compute of frontier AI models grows by 4–5x per year” (2024-05-28), https://epoch.ai/publications/training-compute-of-frontier-ai-models-grows-by-4-5x-per-year ; “Over 30 AI models have been trained at the scale of GPT-4,” https://epoch.ai/data-insights/models-over-1e25-flop .
- Microsoft Research, “Time Warp: The Gap Between Developers’ Ideal vs Actual Workweeks in an AI-Driven Era” (2024), https://www.microsoft.com/en-us/research/wp-content/uploads/2024/11/Time-Warp-Developer-Productivity-Study.pdf ; arXiv:2502.15287.
- Event Horizon Telescope Collaboration, “First M87 Event Horizon Telescope Results. IV. Imaging the Central Supermassive Black Hole,” ApJL 875, L4 (2019), https://iopscience.iop.org/article/10.3847/2041-8213/ab0e85 ; “The persistent shadow of the supermassive black hole of M 87,” A&A 2024, https://www.aanda.org/articles/aa/full_html/2024/01/aa47932-23/aa47932-23.html .
- “The C. elegans connectome at 40: Where now?” *Science Advances* (2025), https://www.science.org/doi/pdf/10.1126/sciadv.aei4901 ; PMC11160579; PMC12485687; PMC13041780.

**Mathematics / automated reasoning**
- W. McCune, “Solution of the Robbins Problem,” *Journal of Automated Reasoning* 19(3):263–276 (1997); “Robbins Algebras Are Boolean,” https://www.cs.unm.edu/~mccune/papers/robbins/ .
- The Conversation, “ ‘hello there the jacobian conjecture is false thanx’ …” (2026-07-22), https://theconversation.com/hello-there-the-jacobian-conjecture-is-false-thanx-why-a-tiny-social-media-post-has-mathematicians-rethinking-ai-283883 ; arXiv:2608.00222; Archive of Formal Proofs, “Formal Verification of an Explicit Counterexample to the Jacobian Conjecture” (2026-07-20), https://isa-afp.org/entries/Jacobian_Counterexample.html .
- Science, “Inside the global effort to make sense of AI’s massive Riemann proof” (2026), https://www.science.org/content/article/inside-global-effort-make-sense-ai-s-massive-riemann-proof ; Clay Mathematics Institute, “Millennium Prize Problems Update” (2026), https://www.claymath.org/news/millennium-prize-problems-update ; University of Waterloo page on Alpöge/Claude GRH, https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh .

**Semiconductor physics and manufacturing**
- NCERT, *Semiconductor Electronics: Materials, Devices and Simple Circuits*, ch. 14, https://ncert.nic.in/textbook/pdf/leph206.pdf .
- Stanford EE116, “PN diode in equilibrium” lecture notes, https://poplab.stanford.edu/files/ee116/L18toL21_PNjunction.pdf ; MIT OCW 6.012, “The pn Junction Diode (I) IV Characteristics,” https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/edfa0bfce078ca6ec0b72d61d1338baa_lecture15annotat.pdf .
- Intel, “Intel Core 13th and 14th Gen Desktop Processor Vmin Shift Instability Issue,” https://www.intel.com/content/www/us/en/support/articles/000102331/processors.html ; The Verge, “Intel says its Raptor Lake crashing chip nightmare is over” (2024-10-04).
- Globes, “Intel Kiryat Gat expansion frozen for foreseeable future” (2025-07-10), https://en.globes.co.il/en/article-intel-kiryat-gat-expansion-frozen-for-foreseeable-future-1001515435 ; Reuters, “Chipmaker Intel to halt $25-billion Israel plant, news website says” (2024-06-10); Calcalist, “Intel’s Israeli workforce set to fall below 9,000” (2025); TrendForce, “Israel Reportedly Withdraws $425M Intel Grant…” (2026-07-31).
- Chip Supply Chain, “Semiconductor fabs: how TSMC and others make chips” (2026), https://chipsupplychain.org/foundries-and-fabs ; TSMC Arizona, https://www.tsmc.com/static/abouttsmcaz/index.htm ; OECD, “The chip landscape: geographical distribution of wafer fabrication capacity” (2025).
- Tom’s Hardware, “ASML’s roadmap for chipmaking lithography tools examined” (2026), https://www.tomshardware.com/tech-industry/semiconductors/asml-lithograpy-roadmap-examined-from-duv-to-hyper-na ; ASML EUV product page, https://www.asml.com/en/products/euv-lithography-systems .
- AP News, “Why the Iran war matters for the world’s helium supply” (2026-03); Reuters, “Helium prices soar as Qatar LNG halt exposes fragile supply chain” (2026-03-12).

**History of computing / cybernetics**
- F. Rosenblatt, “The perceptron: a probabilistic model for information storage and organization in the brain,” *Psychological Review* 65(6):386–408 (1958); J. C. Hay et al., Mark I Perceptron Operators’ Manual (1960); Laplace’s Mini World, “The Mark I Perceptron,” https://world.lapla.si/en/perceptron/ ; Smithsonian, Mark I Perceptron object.
- CACM, “AI Pioneer John McCarthy, 1927–2011,” https://cacm.acm.org/news/ai-pioneer-john-mccarthy-1927-2011 ; IEEE Spectrum, “Remembering John McCarthy.”
- W. McCune, Robbins problem (above); C. Kopp, “Dawn of the Smart Bomb,” https://www.ausairpower.net/WW2-PGMs.html ; Smithsonian NASM, Bat missile; designation-systems.net, “Bureau of Standards ASM-N-2 Bat.”
- Planes of Fame, “Yokosuka MXY-7 Model 11 ‘Ohka’”; History of War, “Yokosuka MXY7 Ohka.”
- Smithsonian/GOVINFO, “Feedback Mechanisms,” https://www.govinfo.gov/content/pkg/GOVPUB-SI-PURL-gpo21773/pdf/GOVPUB-SI-PURL-gpo21773.pdf ; UTA, “Brief History of Feedback Control,” https://lewisgroup.uta.edu/history.htm ; Brill, “Re-entangling the Thermometer: Cornelis Drebbel’s Description of his Self-regulating Oven…” *Nuncius* 28(2) (2013).
- N. Wiener, *Cybernetics* (1948); “Behavior, Purpose and Teleology,” *Philosophy of Science* 10(1):18–24 (1943); *The Human Use of Human Beings* (1950); “A Scientist Rebels,” *The Atlantic* (Jan 1947), https://www.theatlantic.com/magazine/archive/1947/01/a-scientist-rebels/656040 ; “Some Moral and Technical Consequences of Automation,” *Science* 131:1355–1358 (1960).
- C. Shannon, “A Mathematical Theory of Communication,” *Bell System Technical Journal* 27 (1948); “Prediction and Entropy of Printed English,” *Bell System Technical Journal* 30(1):50–64 (1951), https://onlinelibrary.wiley.com/doi/10.1002/j.1538-7305.1951.tb01366.x/full .
- Stanford AI100, “Defining AI” (AI effect), https://ai100.stanford.edu/2016-report/section-i-what-is-artificial-intelligence/defining-ai .
- V. Fock, “Über die invariante Form der Wellen- und der Bewegungsgleichungen für einen geladenen Massenpunkt,” *Zeitschrift für Physik* 39:226–232 (1926), https://scixplorer.org/link_gateway/1926ZPhy...39..226F/PUB_HTML .

**Financial/market (selected)**
- Reuters, “DeepSeek sparks AI stock selloff; Nvidia posts record market-cap loss” (2025-01-27), https://www.reuters.com/technology/chinas-deepseek-sets-off-ai-market-rout-2025-01-27/ ; Bloomberg, “Nvidia’s $589 Billion DeepSeek Rout Is Largest in Market History”; The Guardian, “‘Sputnik moment’: $1tn wiped off US stocks…” (2025-01-27).
- Reuters, “Anthropic intensifies AI competition with $200 plan for Claude models” (2025-04-09); Anthropic, “Introducing the Max Plan”; TechCrunch, “Anthropic rolls out a $200-per-month Claude subscription” (2025-04-09).
- The Information (2025) via TinyGems, “Enterprise AI Users Decry Spiraling Costs…” and supgrade dataset, “Perplexity — 164% of revenue spent on compute (2024)”; Bloomberg (2026-12-22) on Perplexity gross margins, via archive.
- Ed Zitron, “Exclusive: OpenAI Losses Increased Nearly 8X in 2025…” (2026-06-15), https://www.wheresyoured.at/exclusive-openai-financials/ ; Ars Technica (2026-06-16); Fortune (2026-06-16).
- Reuters, “Anthropic’s IPO prospectus shows sweeping AI vision, surging costs” (2026-09-28), via Investing.com; The Verge (2026); Ynet (2026).
- Compute Market, “GPU Prices 2026” (Dec 2026), https://www.compute-market.com/blog/gpu-prices-2026-what-to-buy-local-ai ; Contrary Research, “Moore’s Law has stalled as smaller chips cost more and gate costs stop falling” (2024); FactsFigs, “Is Moore’s Law Still True? Transistor Counts, 1971 to 2025.”

**Security/jailbreak (high-level only)**
- arXiv:2510.15476v2, “SoK: Taxonomy and Evaluation of Prompt Security in Large Language Models” (2025); arXiv:2605.08277v1, “Mitigating Many-shot Jailbreak Attacks with One Single Demonstration” (2026); MultiBreak (PMLR 2026).
- OpenAI o3 and o4-mini System Card; OpenAI o3-mini System Card (for CBRN/radiological/nuclear evaluations; figures cited in text only as aggregate).

---

*End of Audit 19.*
