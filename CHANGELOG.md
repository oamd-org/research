# Change log

## Corrections and withdrawals

None so far. A correction becomes a new version of the study. The old version keeps its tag, and the reason is written here. Withdrawn
studies stay visible and keep their numbers.

## Known gaps

We found these after publication and plan to fix them in the next version of each study. No theorem or proof is affected.

- **[OAMD-2026-0003](research/OAMD-2026-0003/) and [OAMD-2026-0010](research/OAMD-2026-0010/): a missing reference.** Both build on a theorem of Cooper,
  Desai and Sahay. Z. Tuza had already proved the case of ordinary graphs in 1989, in
  [C4-saturated graphs of minimum size](http://dml.cz/dmlcz/701810), Proposition 2(b).
- **Misleading words in several studies.** Some files called `theorem_mapping.md` say “We compared them by hand”. An AI system made that comparison,
  not a person. No human has reviewed the mathematics.

## Corrected without a new version

- **25 December 2026, `verification/README.md` in the studies published before that correction.** It said that a successful check prints nothing. Most
  studies print a list of axioms, so a reader could think that the check had failed. It also said that warnings never matter, but Lean only
  warns about an unfinished proof. No theorem, proof or paper changed. The version 1 tags keep the old text.

## December 2026

First public release. Every study is at version 1.
