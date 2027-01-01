# Check a proof yourself

You can read a study or rerun its formal proof without an AI account. Before running code, check where your copy came from. Lean can run programs during compilation. For a file you do not trust, use the [isolated checker](https://github.com/oamd-org/oamd/blob/v0.1.3/docs/recheck.md) on Linux.

**Study 0046, version 3.** Framework 0.1.3 reports “metadata.json or verification/report.json is malformed” on this edition. Its `recheck` command rejects the apostrophe in a theorem name before Lean checks the proof. Leave the files unchanged. If you do not trust the code, stop here. Do not run the direct commands on an untrusted copy.

| Method | What you need |
|:--|:--|
| [In a browser](#in-a-browser) | A GitHub account |
| [With one command](#with-one-command) | Git, Python 3.9 or later, Lean and Lake |
| [Step by step](#step-by-step) | A local copy, Lean, Lake and `sha256sum` |

## In a browser

1. [Fork this repository](https://github.com/oamd-org/research/fork).
2. In your fork, open **Actions** and enable workflows.
3. Choose **Replay a study**, press **Run workflow** and enter a study number such as `15`.
4. Open the run to see each step and the final result.

GitHub runs [the workflow](.github/workflows/replay.yml) on a checkout of your fork. Check the selected branch and revision before relying on the result.

## With one command

Install [Lean and Lake](https://lean-lang.org/install/). Allow about 6 GB of disk space for Lean and Mathlib. We tested the script on Linux.

```sh
git clone https://github.com/oamd-org/research
cd research
python3 scripts/replay.py 15
```

On first use, the Lean version manager can install the specified toolchain. Lake downloads the Mathlib files needed for these proofs. Work files go in `build/`.

1. The script compares files in the selected study with the `SHA256SUMS` list **in the same copy**.
2. Lean compiles `Main.lean` and checks `Audit.lean`, which restates the main results.
3. The script checks that `Main` contains the theorem names in `metadata.json`. It checks the reported theorem dependencies in `Main` against the allowed axioms `propext`, `Classical.choice` and `Quot.sound`.
4. A fresh kernel rechecks `Main`. This can take several minutes. The `--quick` option skips this step.

For a check without Lean, run `python3 scripts/check.py`. It checks the catalogue and study checksums, checks local links in Markdown and scans Lean text for possible shortcuts. Look at the **Tags** count. Each matching local tag is compared with the tracked files in its study folder. Use `python3 scripts/check.py --require-tags` to require all selected versions’ tags. A downloaded archive may lack Git history. See the [change log](CHANGELOG.md) for a historical correction to 27 first editions.

## Compare your copy with the website

A checksum list can change along with the files it describes. To check the list itself, find the same study ID and **version** in the [website catalogue](https://oamd-org.github.io/catalogue.json). For study 0015, run this from the repository root on Linux.

```sh
sha256sum research/OAMD-2026-0015/SHA256SUMS
```

Compare the first 64 characters with the catalogue’s `sha256sums` value. Stop if the versions or values differ. You can also supply this value to [the framework’s recheck command](https://github.com/oamd-org/oamd/blob/v0.1.3/docs/recheck.md#confirm-you-have-the-published-files). The website and repository are both maintained by OAMD. Agreement confirms that your checksum list matches the website’s list for that version. Run the checksum check as well to verify the files it lists.

## Step by step

Use a fresh copy. This example checks study 0003 on Linux. Start at the repository root and stop if any command fails.

```sh
cd research/OAMD-2026-0003
sha256sum -c SHA256SUMS
cd lean
lake exe cache get Main.lean Audit.lean
lake env lean -o Main.olean Main.lean
LEAN_PATH="$(lake env printenv LEAN_PATH):." lake env lean Audit.lean
LEAN_PATH="$(lake env printenv LEAN_PATH):." lake env leanchecker --fresh Main
```

The checksum command checks the files listed in `SHA256SUMS`. The Python check also looks for unexpected files, ignoring `.olean` files and the build, cache and Git directories listed in [the script](scripts/check.py).

Check the output for errors or a warning that a declaration uses `sorry`, which means a proof is unfinished. For study 0003 the Lean commands can succeed without printing any axioms. To inspect one theorem, append `#print axioms OAMD.Profile.extremal_order` to a working copy of `Audit.lean` and rerun the command that checks that file. For another theorem, use its full name from `theorem_mapping.md`. The manual commands do not run the script’s survey of every theorem in `Main`.

## What this tells you

Lean checks that the formal statements follow from their assumptions. Use `theorem_mapping.md` to compare each statement with the written derivation. A successful replay leaves the interpretation, citations, significance and novelty for readers to assess.

If a step fails, [tell us](https://github.com/oamd-org/research/issues/new?template=3-question.yml) the study ID, version and command. Include the relevant error after removing private information.

## Files from other people

Use the [OAMD framework](https://github.com/oamd-org/oamd) to check untrusted Lean files in a sandbox. The compiler runs without network access. The direct replay script here assumes you trust the code you run.

For study 0046 version 3, the isolated checker in framework 0.1.3 stops before Lean checks the proof. If the code is untrusted, do not switch to direct replay.
