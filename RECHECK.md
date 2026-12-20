# Check a mathematical result without an AI account

This guide covers the single-module `oamd-edition-v1` layout.
To practise with a familiar result, try
the [known scalar identity](https://github.com/oamd-org/oamd/blob/main/docs/first-result.md)
in a local framework checkout. Neither exercise needs an AI account
or publication credentials.

## Decide what the result means

Choose a result in the [catalogue](https://oamd-org.github.io/research.html)
and follow its GitHub source link to a fixed revision. The `main`
branch contains these guides. The publisher keeps the latest result
folders on `records` and each revision under its own Git tag.
Check for later corrections or retractions before citing it.
Write down the assumptions, quantified
variables, conclusion and any equality cases. Try a boundary case.
Compare the derivation and theorem map with the definitions in
`lean/Main.lean`, the primary checks in `lean/Audit.lean` and the
additional declarations in `lean/Expanded.lean`. Look for hidden
positive denominators, missing endpoints, impossible premises and
changed quantifiers. A bound and a proof of attainment are distinct claims.

## Check the files and repeat the proof

Use a trusted revision of the [framework](https://github.com/oamd-org/oamd)
matching the record. On a supported Ubuntu host, run `bin/bootstrap`
from that checkout to fetch dependencies. Keep this checkout separate
from all research files. Never run a build script from a submission
or load its compiled objects. The replay below uses the installed
framework's networkless workers.

Use the result's directory from a clean, fixed, read-only checkout.
Obtain the SHA-256 digest of its **manifest** from an independently
trusted catalogue for the same revision. This is the catalogue
entry's `sha256` value. A digest computed only from the received
files cannot authenticate them. If either source is missing, stop.

Ask your PI to recheck that exact edition with the trusted framework,
or run this command in the framework checkout. Replace the two values
with the absolute path and the 64-character digest.

~~~sh
bin/oamd recheck-edition --record /absolute/path/to/result-folder \
  --manifest-sha256 "$OAMD_EXPECTED"
~~~

The result includes the identifier, revision, current status in that
checkout, named targets, declaration count and manifest digest. Compare
these with the independently saved catalogue. A retracted proof can still
compile. Always consult the latest status before reuse.

The command compares the entire directory with its manifest and checks
the dependency pins. Each of two separate passes compiles the proof,
checks the types, queries the named axioms and replays the compiled
module through a fresh Lean kernel. The expanded pass uses
`Expanded.lean` under the temporary name `Audit.lean`. Both transcripts
must match the saved logs. A missing cache, failed command, changed
output or unavailable isolation prevents a pass. Keep the error, verify
your checkout and report any persistent mismatch. Preserve the pins.

## Interpret the evidence

Read `verification/README.md`, `verification/report.json`,
`verification/build.log` and `verification/expanded.log`. Check the
main target list against the theorem map. Only `propext`,
`Classical.choice` and `Quot.sound` are permitted axiom dependencies.
Record any analytical steps outside the checked declarations.

A successful replay confirms the specified formal checks for those
bytes. It cannot establish the strength of the statement, the accuracy
of every sentence, priority or peer review. Use the
[correction guide](CONTRIBUTING.md) if the types and text disagree.
