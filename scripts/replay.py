#!/usr/bin/env python3
"""Replay the Lean proof of one or more studies.

    python3 scripts/replay.py 15             check study OAMD-2026-0015
    python3 scripts/replay.py 15 24          check two studies
    python3 scripts/replay.py --quick 15     leave out the kernel replay, the slowest step

You need Lean with Lake (https://lean-lang.org/install/), Git and Python 3.9 or later. The first run downloads the pinned
version of Lean and the parts of Mathlib that the proof uses. Later runs use them again. The work happens in
build/, never in a study folder.

The steps for each study:
  1. Check the study files against SHA256SUMS in the same copy. See RECHECK.md for a separate comparison.
  2. Lean compiles the proof, lean/Main.lean.
  3. Lean compiles lean/Audit.lean, which states the main results again.
  4. Check the named targets and the reported axiom dependencies of theorems in Main.
  5. Unless you use --quick, leanchecker rechecks Main in a fresh kernel.
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time

sys.dont_write_bytecode = True
from check import ROOT, STUDIES, check_checksums, study_id  # noqa: E402

PINNED = ("lakefile.toml", "lean-toolchain", "lake-manifest.json")
STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
LIST_AXIOMS = """import Main
import Lean
open Lean Elab Command in
run_cmd do
  let env ← getEnv
  let some i := env.getModuleIdx? `Main | throwError "Main is not compiled"
  for name in env.header.moduleData[i.toNat]!.constNames do
    if let some (.thmInfo _) := env.find? name then
      let axioms ← liftCoreM (collectAxioms name)
      logInfo m!"THEOREM {name} USES {axioms.toList} END"
"""


class Failed(Exception):
    pass


def run(project, *command, show=False):
    """Run a command in the Lean project. Return its output and the seconds it took."""
    start = time.time()
    # A variable set for another project must not reach this one.
    env = {k: v for k, v in os.environ.items() if k not in ("LEAN_PATH", "LEAN_SRC_PATH", "ELAN_TOOLCHAIN")}
    result = subprocess.run(command, cwd=project, env=env, text=True, encoding="utf-8",
                            stdout=None if show else subprocess.PIPE, stderr=None if show else subprocess.STDOUT)
    if result.returncode:
        raise Failed(f"{' '.join(command)} ended with code {result.returncode}\n{(result.stdout or '')[-3000:]}")
    return result.stdout or "", round(time.time() - start)


def prepare(folder):
    """Make a Lean project in build/ with the versions this study pins. Studies with the same versions share it."""
    pinned = {name: (folder / "lean" / name).read_bytes() for name in PINNED}
    key = hashlib.sha256(b"\0".join(pinned.values())).hexdigest()[:8]
    project = ROOT / "build" / f"lean-{key}"
    compiled = project / ".lake/build/lib/lean"
    compiled.mkdir(parents=True, exist_ok=True)
    for name, data in pinned.items():
        if not (project / name).is_file() or (project / name).read_bytes() != data:
            (project / name).write_bytes(data)
    for old in compiled.glob("*.olean*"):
        old.unlink()
    for name in ("Main.lean", "Audit.lean"):
        shutil.copyfile(folder / "lean" / name, project / name)
    (project / "Axioms.lean").write_text(LIST_AXIOMS, encoding="utf-8")
    return project


def replay(sid, quick):
    folder = STUDIES / sid
    facts = json.loads((folder / "metadata.json").read_text(encoding="utf-8"))
    print(f"\n{sid}  {facts['title']}", flush=True)
    done = []

    def step(name, text):
        done.append((name, text))
        print(f"  {name:<14} {text}", flush=True)

    files, problems = check_checksums([folder])
    if problems:
        raise Failed("\n".join(f"{path.relative_to(ROOT).as_posix()}: {problem}" for path, _, problem in problems))
    step("Files", f"{files} files match the local SHA256SUMS")

    project = prepare(folder)
    print("  Getting Lean and the parts of Mathlib that this proof uses ...", flush=True)
    run(project, "lake", "exe", "cache", "get", "Main.lean", "Audit.lean", show=True)

    _, seconds = run(project, "lake", "env", "lean", "-o", ".lake/build/lib/lean/Main.olean", "Main.lean")
    step("Proof", f"Main.lean compiled in {seconds} s")
    output, seconds = run(project, "lake", "env", "lean", "Audit.lean")
    if "declaration uses" in output and "sorry" in output:
        raise Failed("Audit.lean contains an unfinished statement\n" + output[-3000:])
    step("Main results", f"Audit.lean compiled in {seconds} s")

    output, _ = run(project, "lake", "env", "lean", "Axioms.lean")
    axioms = {m[1]: set(re.findall(r"[^\s,]+", m[2])) for m in re.finditer(r"THEOREM (\S+) USES \[(.*?)\] END", output, re.S)}
    missing = [name for name in facts["targets"] if name not in axioms]
    if missing:
        raise Failed("Main.lean does not prove " + ", ".join(missing))
    extra = {name: used - STANDARD_AXIOMS for name, used in axioms.items() if used - STANDARD_AXIOMS}
    if extra:
        raise Failed("\n".join(f"{name} uses {', '.join(sorted(used))}" for name, used in extra.items()))
    used = sorted(set().union(*axioms.values()))
    step("Main theorems", f"all {len(facts['targets'])} are proved")
    step("Axioms", f"only the standard ones: {', '.join(used)}" if used else "none")

    if quick:
        step("Kernel replay", "left out (--quick)")
    else:
        print("  Replaying in a fresh kernel, usually 3 to 15 minutes ...", flush=True)
        _, seconds = run(project, "lake", "env", "leanchecker", "--fresh", "Main")
        step("Kernel replay", f"passed in {seconds} s")
    print(f"  Lean accepted this proof. What it covers: research/{sid}/theorem_mapping.md")
    return facts["title"], done


def main(args):
    if not args or any(a in ("-h", "--help") for a in args):
        print(__doc__.strip())
        return 0 if args else 2
    quick = "--quick" in args
    try:
        ids = [study_id(a) for a in args if a != "--quick"]
    except ValueError as error:
        print(error)
        return 2
    unknown = [i for i in ids if not (STUDIES / i).is_dir()]
    if unknown or not ids:
        print("No such study: " + ", ".join(unknown) if unknown else "Give at least one study number.")
        return 2
    if not shutil.which("lake"):
        print("Lean is not installed, or 'lake' is not on your PATH. See https://lean-lang.org/install/")
        return 2
    failed, summary = [], []
    for sid in ids:
        try:
            title, done = replay(sid, quick)
            summary.append(f"## {sid}: Lean accepted the proof\n\n{title}\n\n| Step | Result |\n|---|---|\n"
                           + "".join(f"| {name} | {text} |\n" for name, text in done)
                           + "\nLean does not check the prose, the references, or whether the result is new or important.\n")
        except Failed as problem:
            failed.append(sid)
            print(f"  FAILED: {problem}")
            summary.append(f"## {sid}: the replay failed\n\n~~~text\n{problem}\n~~~\n")
    if os.environ.get("GITHUB_STEP_SUMMARY"):  # the result page of a GitHub Actions run
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as page:
            page.write("\n".join(summary))
    print(f"\n{len(ids) - len(failed)} of {len(ids)} passed." + (f" Failed: {', '.join(failed)}" if failed else ""))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
