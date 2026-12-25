# Check a proof yourself

You do not need an AI account. You need [Lean](https://lean-lang.org/install/) and about 6 GB of free disk space.

```sh
git clone https://github.com/oamd-org/research
cd research/research/OAMD-2026-0003/lean     # any study
lake exe cache get                           # downloads the pinned Mathlib build
lake env lean -o Main.olean Main.lean        # checks every step of the proof
LEAN_PATH="$(lake env printenv LEAN_PATH):." lake env lean Audit.lean   # checks the restated main results
```

If the last two commands print no errors, Lean accepted the proof. Some proofs take a few minutes.

To check which axioms a theorem uses, add `#print axioms NAME` to the end of `Audit.lean`. You should see only `propext`,
`Classical.choice` and `Quot.sound`, which are Lean's standard axioms.

To make sure your copy matches the published one, run `sha256sum -c SHA256SUMS` inside the study folder.

## What this tells you

Lean confirms that the formal statements follow from their assumptions. Each study's `theorem_mapping.md` says which claims
in the text those statements cover. Lean does not check the wording, the references, or whether a result is new or important.
