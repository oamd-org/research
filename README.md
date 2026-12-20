# OAMD Mathematics

Find mathematical results, human-readable derivations and reusable
Lean proofs in the [research catalogue](https://oamd-org.github.io/research.html).
The [machine-readable catalogue](https://oamd-org.github.io/catalogue.json)
tracks public records, revisions and withdrawals. An empty catalogue
means no public results have been released.

This branch contains the reader and contribution guides. The empty
`catalogue.json` here is a setup fixture. The publisher creates the
`records` branch with the first release. Its root
`catalogue.json` lists the records in that snapshot. For a particular
revision use the tag linked from its research page. Check the current
catalogue for corrections before relying on an older snapshot.

## How to read a result

Each result has a stable folder on the records branch. Start with
the mathematical statement and assumptions. Follow the proof in Markdown,
inspect the corresponding Lean declarations or use a pinned project to
recheck them. The PDF is a portable reading copy.

```text
research/OAMD-YYYY-NNNN/
  README.md                  Question, statement, assumptions and example
  derivations/README.md      Complete proof, including boundary cases
  lean/                      Main.lean, Audit.lean, Expanded.lean and pins
  theorem_mapping.md         Human statements matched to Lean declarations
  verification/              Build, replay and axiom evidence
  tests/                     Exact checks and counterexamples
  novelty_assessment.md      Earlier results, differences and uncertainty
  paper/                     HTML, PDF, LaTeX and references
  metadata.json              Identity, version, subject and provenance
  AI_DISCLOSURE.md           Roles and review status
  CITATION.cff               Version-specific citation
  LICENSE                    Reuse terms
  NOTICE                     Sources and third-party credits
  SHA256SUMS                 Checksums of this revision's files
```

Use one folder per contribution. Index overlapping subjects by topic
labels and theorems by fully qualified Lean name. Revisions keep the
identifier. A Git tag of the form `OAMD-YYYY-NNNN-v1` fixes one revision.
Corrections and retractions must remain visible.

## Reuse and contribute

[Recheck a proof](RECHECK.md) · [Contribution guide](CONTRIBUTING.md)
· [Research harness](https://github.com/oamd-org/oamd)
· [Formal library](https://oamd-org.github.io/library.html)

The intended terms for original contributions are CC BY 4.0 for the
exposition and Apache-2.0 for Lean and other code. Check each result's
licence before reuse. Third-party material retains its own terms.
AI review, human review, peer review and formal proof checking are
separate. Lean verifies specific statements under their formal assumptions.
It cannot determine priority or scientific importance.
