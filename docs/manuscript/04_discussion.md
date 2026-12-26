# Discussion and limitations

The audit supports a narrow, bounded conclusion: on the reviewed artifacts and
waves, the technical material does not establish the stronger public claims,
and several load-bearing arguments require correction or additional evidence.
It does not claim that every finding is equally severe, nor that the audit
replaces peer review, domain-specific mathematical verification, or access to
the private evidence set.

Limitations recorded in the repository include:

- Raw third-party captures are omitted from the public copy; some claims
  therefore carry explicit access limits in `OPEN_GAPS.md`.
- Several wave findings were normalized, deduplicated, or corrected between
  passes; the canonical counts and errata are those in
  `VALIDATED_ISSUE_REGISTER.md` and the wave syntheses, not the raw file counts.
- The audit checks textual, symbolic, numerical, provenance, and public-claim
  consistency; it does not assert a complete physical theory or an alternative
  derivation.
- Wave status is dated; later revisions of the paper or public claims require a
  new dated audit pass rather than silent edits to prior findings.

Reproduction commands and file checks for this public audit collection are
recorded in `docs/verification.md`.
