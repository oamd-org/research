# Check a mathematical result without an AI account

The collection is being prepared. This guide describes a single-module
study with a replay plan. To practise now in a local framework checkout,
use the [known scalar identity](https://github.com/oamd-org/oamd/blob/main/docs/first-result.md).
No contribution, publication credentials or AI calls are required.

## Decide what the result means

Choose a record and a fixed revision. Check for a later correction or
retraction before citing it. Write down the assumptions, quantified
variables, conclusion and any equality cases. Try a boundary case.
Compare the human proof with the theorem map, Lean definitions and the
expanded types in the separate audit. Look for a hidden positive
denominator, a missing endpoint, an impossible premise or a changed
order of quantifiers. A bound and a proof of attainment are different
claims.

## Check the files

Use a trusted revision of the [framework](https://github.com/oamd-org/oamd)
and the record's pinned dependencies. Use the independently reviewed
plan, matching ZIP and checked audit for that revision. A plan supplied
only by the submitter is insufficient to establish correspondence.
Check the files against digests from a trusted record. Do not run a
build script from a submission or load its compiled objects.

On a supported Ubuntu host, run `bin/bootstrap` in the trusted framework
checkout before attempting offline replay. It fetches dependencies from
the network. Keep the original inputs unchanged. In that same checkout
use absolute paths to the three files.

```sh
export OAMD_DATA="$(mktemp -d)"
bin/oamd recheck-study --plan /path/plan.json \
  --archive /path/study.zip --audit /path/Audit.lean
```

The [replay protocol](https://github.com/oamd-org/oamd/blob/main/docs/studies.md)
describes the supported file format and isolation. A digest mismatch,
missing cache, unsupported format or unavailable isolation prevents a
successful check. Record the reason. Never disable isolation, substitute
a different theorem or update the pins to obtain a pass.

## Read the evidence

Open the new preview returned by this invocation. Inspect `report.json`
and `verification.txt`. Check the source and input hashes, versions,
named targets and successful compiler, type, axiom and fresh replay
checks. Every reported dependency must be among `propext`,
`Classical.choice` and `Quot.sound`. Compare the full target list with
the theorem map. Record any analytical steps outside those declarations.

A previously saved page cannot establish that today's run succeeded.
A successful replay says nothing about priority or peer review. A
weaker conclusion can have a valid proof. Use the
[correction guide](CONTRIBUTING.md) if the types and text disagree.
