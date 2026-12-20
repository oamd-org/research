# Check a mathematical result without an AI account

The collection is in preparation. This guide covers the single-module
`oamd-edition-v1` layout. To practise before the first release, try
the [known scalar identity](https://github.com/oamd-org/oamd/blob/main/docs/first-result.md)
in a local framework checkout. Neither exercise needs an AI account
or publication credentials.

## Decide what the result means

Choose a result and a fixed revision. Check for later corrections
or retractions before citing it. Write down the assumptions, quantified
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

From the trusted framework root set `OAMD_RECORD` to the absolute
path of the single result directory and `OAMD_EXPECTED` to the
64-character digest. Run the following in the same shell.

~~~sh
.venv/bin/python -I - <<'PY'
import os, sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))
from oamd import edition, study

root = Path(os.environ["OAMD_RECORD"])
expected = os.environ["OAMD_EXPECTED"]
check = study.require
check(edition.valid_digest(expected), "bad expected digest")
check(root.is_absolute() and root.is_dir() and not root.is_symlink(), "bad folder")
sums = study.read_file(root/"SHA256SUMS", 65536)
check(study.digest(sums) == expected, "wrong revision or manifest")
files = {"SHA256SUMS": sums}
remaining = 32 * study.MIB
for line in sums.decode("ascii").splitlines():
    sha, name = line.split("  ", 1)
    parts = name.split("/")
    check(edition.valid_digest(sha) and len(parts) <= 9 and name not in files
          and len(files) < 256, "bad manifest entry")
    path = root
    for part in parts:
        check(study.SEGMENT.fullmatch(part) and not part.endswith("."), "bad path")
        path = path / part
        check(not path.is_symlink(), "link in path")
    data = study.read_file(path, min(8 * study.MIB, remaining))
    check(study.digest(data) == sha, "file mismatch")
    remaining -= len(data)
    files[name] = data
check(edition.recheck(files) == expected, "replay mismatch")
print("Both Lean checks passed for manifest", expected)
PY
~~~

The script reads only listed files, checks the three dependency pins
and runs two separate statement checks. Each pass compiles the proof,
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
