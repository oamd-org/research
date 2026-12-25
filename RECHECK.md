# Check a proof yourself

You do not need an AI account. There are three ways, from the least work to the most.

| Way | You need | Time |
|:--|:--|:--|
| [In a browser](#in-a-browser) | A GitHub account | One form, then a wait of some minutes |
| [With one command](#with-one-command) | Python and Lean | Some minutes |
| [Step by step](#step-by-step) | Lean | Some minutes, and you see every command |

## In a browser

1. [Fork this repository](https://github.com/oamd-org/research/fork).
2. In your fork, open the **Actions** tab and allow workflows to run.
3. Choose **Replay a study**, press **Run workflow** and enter a study number, for example `15`.
4. Open the run to follow it. The page of the run shows the result.

The run uses your copy of the files on GitHub's computers. The steps are in [`replay.yml`](.github/workflows/replay.yml).

## With one command

You need Python 3.9 or later, [Lean](https://lean-lang.org/install/) and about 6 GB of free disk space.
We tested the script on Linux. Lean also runs on macOS and Windows, but we have not tried the script there.

```sh
git clone https://github.com/oamd-org/research
cd research
python3 scripts/replay.py 15
```

The script checks that the files are the published ones, compiles the proof and the restated main results, lists the axioms, and then
checks everything again in a fresh copy of Lean's kernel. It stops at the first problem. The last step is the slowest
and usually takes 3 to 15 minutes. `--quick` leaves it out. The script works in `build/`,
which you can delete. Lean and the downloaded Mathlib files stay in your home folder, in `~/.elan` and `~/.cache/mathlib`.

To check the files without Lean, run `python3 scripts/check.py`. It compares every file with its checksum, the catalogue with the
folders, and each folder with its published tag.

## Step by step

```sh
# Any study, from the root of this repository
cd research/OAMD-2026-0003/lean
# Download the parts of Mathlib that are needed
lake exe cache get Main.lean Audit.lean
# Check every step of the proof
lake env lean -o Main.olean Main.lean
# Check the restated main results
LEAN_PATH="$(lake env printenv LEAN_PATH):." lake env lean Audit.lean
```

If the last two commands print no errors, Lean accepted the files. Some proofs take a few minutes. You can ignore warnings about style. One
warning does matter: `declaration uses 'sorry'` means that a proof is unfinished. No study here should show it.

To check the compiled proof again in a fresh kernel:

```sh
LEAN_PATH="$(lake env printenv LEAN_PATH):." lake env leanchecker --fresh Main
```

To check which axioms a theorem uses, add `#print axioms NAME` to the end of `Audit.lean`. You should see only `propext`,
`Classical.choice` and `Quot.sound`, which are Lean's standard axioms. The names of the main theorems are in `theorem_mapping.md`.

To make sure your copy matches the published one, run `sha256sum -c SHA256SUMS` inside the study folder, before you change anything. The steps above create
`Main.olean` and `.lake/`, which are not part of the study.

## What this tells you

Lean confirms that the formal statements follow from their assumptions. Each study's `theorem_mapping.md` says which claims
in the text those statements cover. Lean does not check the wording, the references, or whether a result is new or important.

If something fails, [tell us](https://github.com/oamd-org/research/issues/new?template=3-question.yml) and paste the full output.

## Files from other people

Lean can run other programs while it compiles a file. So treat a Lean file from somebody you do not know like any other program. The
[OAMD framework](https://github.com/oamd-org/oamd) checks such files in a sandbox without network access. It needs Linux.
