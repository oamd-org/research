#!/usr/bin/env python3
"""Check that this repository is complete and consistent.

    python3 scripts/check.py            check all studies
    python3 scripts/check.py --require-tags    fail unless every selected tag can be checked
    python3 scripts/check.py 15 24      check only the folders of studies 0015 and 0024

Use Python 3.9 or later, and Git for tag checks. For Lean use scripts/replay.py.

What it checks:
  checksums   compare the selected studies with their local SHA256SUMS lists, excluding generated files
  catalogue   compare catalogue entries with study metadata, verification results and checksum lists
  Lean        scan the source text for possible shortcuts such as sorry and admit
  links       check local links found in Markdown
  tags        compare tracked study files with matching local tags when available
"""
import hashlib
import html
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
STUDIES = ROOT / "research"
REPO_URL = "https://github.com/oamd-org/research"
SKIP_DIRS = {".git", ".lake", ".cache", "build", "__pycache__"}
SHORTCUTS = ("sorry", "sorryAx", "admit", "axiom", "native_decide", "unsafe", "implemented_by", "extern", "skipKernelTC")


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def study_id(text):
    """'15', '0015' and 'OAMD-2026-0015' all mean OAMD-2026-0015."""
    match = re.fullmatch(r"(OAMD-\d{4}-)?(\d{1,4})", text.strip())
    if not match:
        raise ValueError(f"{text!r} is not a study number. Use for example 15 or OAMD-2026-0015.")
    return (match[1] or "OAMD-2026-") + match[2].zfill(4)


# Every check_... function returns (how many things it looked at, list of (file, line, problem)).

def check_checksums(folders):
    count, problems = 0, []
    for folder in folders:
        sums = folder / "SHA256SUMS"
        if not sums.is_file():
            problems.append((sums, 0, "missing"))
            continue
        listed = {}
        for number, line in enumerate(sums.read_text(encoding="utf-8").splitlines(), 1):
            match = re.fullmatch(r"([0-9a-f]{64})  (\S.*)", line)
            if match:
                if match[2] in listed:
                    problems.append((sums, number, "file listed more than once"))
                listed[match[2]] = match[1]
            else:
                problems.append((sums, number, "this line is not 'checksum, two spaces, path'"))
        if not listed:
            problems.append((sums, 0, "empty checksum list"))
        present = {p.relative_to(folder).as_posix() for p in walk(folder) if p != sums and p.suffix != ".olean"}
        for name in sorted(set(listed) | present):
            count += 1
            if name not in present:
                problems.append((folder / name, 0, "listed in SHA256SUMS but missing"))
            elif name not in listed:
                problems.append((folder / name, 0, "not listed in SHA256SUMS"))
            elif sha256(folder / name) != listed[name]:
                problems.append((folder / name, 0, "differs from its checksum in SHA256SUMS"))
    return count, problems


def schema_errors(value, schema, where="catalogue"):
    """The small part of JSON Schema that docs/catalogue.schema.json uses."""
    types = {"array": list, "object": dict, "string": str, "integer": int, "boolean": bool}
    known = {"$schema", "$id", "title", "description", "examples", "format", "type", "const", "enum", "pattern",
             "minimum", "minItems", "uniqueItems", "items", "required", "properties"}
    if set(schema) - known:
        yield f"docs/catalogue.schema.json uses {sorted(set(schema) - known)}, which this script does not know"
    kind = schema.get("type")
    if kind and (not isinstance(value, types[kind]) or (kind == "integer" and isinstance(value, bool))):
        yield f"{where} should be of type {kind}"
        return
    if "const" in schema and value != schema["const"]:
        yield f"{where} should be {schema['const']!r}"
    if "enum" in schema and value not in schema["enum"]:
        yield f"{where} should be one of {schema['enum']}"
    if "pattern" in schema and not re.search(schema["pattern"], value):
        yield f"{where} does not match {schema['pattern']}"
    if "minimum" in schema and value < schema["minimum"]:
        yield f"{where} should be at least {schema['minimum']}"
    if isinstance(value, list):
        if len(value) < schema.get("minItems", 0):
            yield f"{where} has too few entries"
        if schema.get("uniqueItems") and len({json.dumps(v, sort_keys=True) for v in value}) < len(value):
            yield f"{where} has repeated entries"
        for index, item in enumerate(value):
            name = item.get("id", index) if isinstance(item, dict) else index
            yield from schema_errors(item, schema.get("items", {}), f"{where}[{name}]")
    if isinstance(value, dict):
        for key in schema.get("required", []):
            if key not in value:
                yield f"{where} has no {key!r}"
        for key, sub in schema.get("properties", {}).items():
            if key in value:
                yield from schema_errors(value[key], sub, f"{where}.{key}")


# A local schema can add fields, but it must still require and type every
# field used to check a published study.
CATALOGUE_TYPES = {
    "id": "string", "version": "integer", "date": "string", "status": "string",
    "kind": "string", "title": "string", "field": "string", "one_line": "string",
    "topics": "array", "lean_theorems": "integer", "human_reviewed": "boolean",
    "peer_reviewed": "boolean", "url": "string", "sha256sums": "string",
}


def json_file(path):
    """Read JSON without accepting duplicate fields or non-standard number tokens."""
    def unique(pairs):
        obj = dict(pairs)
        if len(obj) != len(pairs):
            raise ValueError("duplicate field in a JSON object")
        return obj

    def invalid(token):
        raise ValueError(f"invalid JSON number {token}")

    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique, parse_constant=invalid)


def check_catalogue(folders):
    path = ROOT / "catalogue.json"
    schema_path = ROOT / "docs/catalogue.schema.json"
    try:
        catalogue = json_file(path)
    except (OSError, ValueError, RecursionError) as error:
        return 0, [(path, 0, f"cannot read JSON: {error}")]
    if not isinstance(catalogue, list):
        return 0, [(path, 0, "expected a JSON array")]
    try:
        schema = json_file(schema_path)
        if not isinstance(schema, dict) or schema.get("type") != "array":
            return 0, [(schema_path, 0, "expected an array schema")]
        items = schema.get("items")
        if not isinstance(items, dict) or items.get("type") != "object":
            return 0, [(schema_path, 0, "expected an object schema for each study")]
        names = items.get("required")
        if not isinstance(names, list) or not all(isinstance(name, str) for name in names):
            return 0, [(schema_path, 0, "items.required must be a list of field names")]
        required = set(names)
        if len(required) != len(names):
            return 0, [(schema_path, 0, "items.required contains duplicate field names")]
        missing = CATALOGUE_TYPES.keys() - required
        if missing:
            return 0, [(schema_path, 0, f"items.required omits {sorted(missing)}")]
        properties = items.get("properties")
        if not isinstance(properties, dict):
            return 0, [(schema_path, 0, "expected an object for items.properties")]
        for name, kind in CATALOGUE_TYPES.items():
            field = properties.get(name)
            if not isinstance(field, dict) or field.get("type") != kind:
                return 0, [(schema_path, 0, f"expected type {kind} for {name!r}")]
        topic = properties["topics"].get("items")
        if not isinstance(topic, dict) or topic.get("type") != "string":
            return 0, [(schema_path, 0, "expected string items in 'topics'")]
        recognized = required | properties.keys()
        problems = [(path, 0, error) for error in schema_errors(catalogue, schema)]
    except (OSError, AttributeError, KeyError, TypeError, ValueError, OverflowError, RecursionError, re.error) as error:
        return 0, [(schema_path, 0, f"cannot apply schema: {error}")]
    if problems:
        return len(catalogue), problems
    if not all(isinstance(item, dict) and isinstance(item.get("id"), str) for item in catalogue):
        return 0, [(path, 0, "each study needs a string id")]
    ids = [entry["id"] for entry in catalogue]
    if ids != sorted(ids):
        problems.append((path, 0, "study IDs are out of order"))
    if len(set(ids)) < len(ids):
        problems.append((path, 0, "a study appears twice"))
    every = {p.name for p in STUDIES.iterdir() if p.is_dir()}
    problems += [(path, 0, f"{i} has no folder in research/") for i in sorted(set(ids) - every)]
    problems += [(path, 0, f"research/{i} is not in the catalogue") for i in sorted(every - set(ids))]
    try:
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
    except (OSError, ValueError) as error:
        return 0, problems + [(ROOT / "README.md", 0, f"cannot read the list of studies: {error}")]
    checked = [e for e in catalogue if e["id"] in {f.name for f in folders}]
    for entry in checked:
        folder = STUDIES / entry["id"]
        if f"research/{entry['id']}/" not in readme:
            problems.append((ROOT / "README.md", 0, f"does not list {entry['id']}"))
        try:
            facts = json_file(folder / "metadata.json")
            report = json_file(folder / "verification/report.json")
            sums = sha256(folder / "SHA256SUMS")
        except (OSError, ValueError, RecursionError) as error:
            problems.append((folder, 0, f"cannot be compared with the catalogue: {error}"))
            continue
        if not isinstance(facts, dict):
            problems.append((folder / "metadata.json", 0, "expected a JSON object"))
            continue
        if not isinstance(report, dict):
            problems.append((folder / "verification/report.json", 0, "expected a JSON object"))
            continue
        # The three generated fields do not come from metadata.json.
        expected = dict(facts, lean_theorems=report.get("theorems"), sha256sums=sums,
                        url=f"https://oamd-org.github.io/research/{folder.name}/")
        for key, value in entry.items():
            if key not in recognized:
                continue  # Future catalogue fields outside the local schema.
            if key not in expected:
                if key in required:
                    problems.append((folder / "metadata.json", 0, f"missing catalogue field {key!r}"))
                continue
            # Booleans are a subclass of int in Python. In these fields 0 and false
            # (or 1 and true) are not the same value.
            if type(expected[key]) is not type(value) or expected[key] != value:
                problems.append((path, 0, f"{entry['id']}: {key!r} differs from the study folder"))
        if report.get("ok") is not True:
            problems.append((folder / "verification/report.json", 0, "does not record a successful Lean check"))
    return len(checked), problems


def lean_code(text):
    """Replace comments (which nest in Lean) and strings by spaces, so that line numbers stay right."""
    out, i, depth = [], 0, 0
    token = re.compile(r'/-|-/|--[^\n]*|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])\'', re.S)
    while True:
        match = token.search(text, i)
        # Inside a block comment only its delimiters count.
        while depth and match and match[0] not in ("/-", "-/"):
            match = re.compile(r"/-|-/").search(text, match.start())
        end = match.start() if match else len(text)
        chunk = text[i:end]
        out.append(re.sub(r"[^\n]", " ", chunk) if depth else chunk)
        if not match:
            return "".join(out)
        if match[0] == "/-":
            depth += 1
        elif match[0] == "-/":
            depth = max(0, depth - 1)
        out.append(re.sub(r"[^\n]", " ", match[0]))
        i = match.end()


def check_lean(folders):
    word = re.compile(r"(?<![\w.'])(?:" + "|".join(SHORTCUTS) + r")(?![\w'])")
    files = [p for folder in folders for p in walk(folder) if p.suffix == ".lean"]
    problems = []
    for path in files:
        for number, line in enumerate(lean_code(path.read_text(encoding="utf-8")).split("\n"), 1):
            problems += [(path, number, f"uses '{found}'") for found in word.findall(line)]
    return len(files), problems


def without_code_and_math(text):
    def blank(match):
        return re.sub(r"[^\n]", " ", match[0])
    text = re.sub(r"^( *)(```+|~~~+).*?^\1\2[ \t]*$", blank, text, flags=re.S | re.M)
    text = re.sub(r"<!--.*?-->", blank, text, flags=re.S)
    text = re.sub(r"(`+)(?!`).+?(?<!`)\1(?!`)", blank, text)
    text = re.sub(r"\$\$.+?\$\$", blank, text, flags=re.S)
    return re.sub(r"\$[^$\n]+\$", blank, text)


def headings(path):
    """The anchors that GitHub makes for the headings of a Markdown file."""
    text, anchors = path.read_text(encoding="utf-8"), set()
    anchors.update(re.findall(r'<a\s[^>]*(?:id|name)="([^"]+)"', text))
    text = re.sub(r"^( *)(```+|~~~+).*?^\1\2[ \t]*$", "", text, flags=re.S | re.M)
    for title in re.findall(r"^#{1,6}[ \t]+(.+?)[ \t]*#*$", text, flags=re.M):
        title = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", html.unescape(title))
        slug = re.sub(r"[^\w\- ]", "", title.strip().lower()).replace(" ", "-")
        name, n = slug, 0
        while name in anchors:
            n += 1
            name = f"{slug}-{n}"
        anchors.add(name)
    return anchors


def link_problem(source, url):
    """Return None if the link works or leaves the repository, otherwise what is wrong."""
    url = html.unescape(url)
    own = re.match(re.escape(REPO_URL) + r"/(?:blob|tree)/main/(.*)", url)
    if own:
        url = "/" + own[1]
    elif re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:|//", url):
        return None
    name, _, anchor = url.partition("#")
    name = unquote(name.partition("?")[0])
    target = source
    if name:
        target = Path(os.path.normpath((ROOT / name.lstrip("/")) if name.startswith("/") else (source.parent / name)))
    if target != ROOT and ROOT not in target.parents:
        return "leaves the repository"
    here = ROOT  # compare names exactly, also on systems that ignore case
    for part in target.relative_to(ROOT).parts:
        if not here.is_dir() or part not in os.listdir(here):
            return "does not exist"
        here = here / part
    if anchor and target.is_file():
        lines = re.fullmatch(r"L(\d+)(?:-L(\d+))?", anchor)
        if target.suffix == ".md" and unquote(anchor).lower() not in headings(target):
            return "has no such heading"
        if lines and int(lines[2] or lines[1]) > len(target.read_text(encoding="utf-8").splitlines()):
            return "has fewer lines"
    return None


def check_links(folders, everything):
    files = [p for p in walk(ROOT) if p.suffix == ".md" and (everything or any(f in p.parents for f in folders))]
    count, problems = 0, []
    patterns = [r"\]\(\s*<([^>\n]+)>", r"\]\(\s*((?:[^\s()<>]|\([^\s()]*\))+)", r"^ {0,3}\[[^\]]+\]:\s*<?([^\s>]+)",
                r"\b(?:href|src)\s*=\s*\"([^\"]+)\"", r"\bsrcset\s*=\s*\"([^\"\s,]+)\""]
    for path in files:
        text = without_code_and_math(path.read_text(encoding="utf-8"))
        for pattern in patterns:
            for match in re.finditer(pattern, text, flags=re.M):
                count += 1
                problem = link_problem(path, match[1])
                if problem:
                    problems.append((path, text.count("\n", 0, match.start()) + 1, f"link {match[1]} {problem}"))
    return count, problems


def git(*args):
    """Use local Git only and report a failed comparison as an error."""
    return subprocess.run(
        ["git", "--no-replace-objects", "-C", str(ROOT), *args],
        stdin=subprocess.DEVNULL, capture_output=True, encoding="utf-8",
        errors="replace", check=True, timeout=30,
    ).stdout


def check_tags(folders, require_tags=False):
    count, problems = 0, []
    if not (ROOT / ".git").exists() or not shutil.which("git"):
        if require_tags:
            problems.append((ROOT, 0, "tag checks require Git and a Git checkout"))
        return count, problems
    try:
        tags = set(git("tag", "--list", "OAMD-*").splitlines())
    except (OSError, subprocess.SubprocessError):
        return 0, [(ROOT, 0, "could not list the local study tags")]
    for folder in folders:
        meta = folder / "metadata.json"
        try:
            version = json_file(meta)["version"]
        except (OSError, ValueError, KeyError, TypeError, RecursionError):
            problems.append((meta, 0, "could not read the study version for the tag check"))
            continue
        if (not re.fullmatch(r"OAMD-[0-9]{4}-[0-9]{4}", folder.name)
                or type(version) is not int or version < 1):
            problems.append((meta, 0, "invalid study number or version for the tag check"))
            continue
        tag = f"{folder.name}-v{version}"
        if tag not in tags:
            if require_tags:
                problems.append((folder, 0, f"missing local tag {tag}"))
            continue
        # All versions in the current catalogue follow the one-off change to
        # replay instructions on 25 December. Compare the entire tracked tree.
        path = folder.relative_to(ROOT).as_posix()
        try:
            names = git("diff", "--no-ext-diff", "--no-textconv", "--no-renames",
                        "--name-only", "-z", f"refs/tags/{tag}^{{commit}}", "--", path)
        except (OSError, subprocess.SubprocessError):
            problems.append((folder, 0, f"could not compare the study with tag {tag}"))
            continue
        count += 1
        problems += [(ROOT / name, 0, f"differs from local tag {tag}")
                     for name in names.split("\0") if name]
    return count, problems

def walk(folder):
    for base, dirs, names in os.walk(folder):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for name in sorted(names):
            yield Path(base) / name


def report(path, line, problem):
    name = path.relative_to(ROOT).as_posix()
    print(f"  {name}{f':{line}' if line else ''}: {problem}")
    if os.environ.get("GITHUB_ACTIONS") == "true":  # show the problem next to the file on GitHub
        clean = [s.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A") for s in (name, problem)]
        file = clean[0].replace(":", "%3A").replace(",", "%2C")
        print(f"::error file={file}{f',line={line}' if line else ''}::{clean[1]}")


def plural(n):
    return f"{n} problem{'' if n == 1 else 's'}"


def main(args):
    if any(a in ("-h", "--help") for a in args):
        print(__doc__.strip())
        return 0
    require_tags = "--require-tags" in args
    args = [arg for arg in args if arg != "--require-tags"]
    try:
        folders = [STUDIES / study_id(a) for a in args] or sorted(p for p in STUDIES.iterdir() if p.is_dir())
    except ValueError as error:
        print(error)
        return 2
    missing = [f.name for f in folders if not f.is_dir()]
    if missing:
        print("No such study: " + ", ".join(missing))
        return 2
    results = [
        ("Checksums", "files", check_checksums(folders)),
        ("Catalogue", "studies", check_catalogue(folders)),
        ("Lean", "files", check_lean(folders)),
        ("Links", "links", check_links(folders, everything=not args)),
        ("Tags", "tracked studies", check_tags(folders, require_tags)),
    ]
    for name, unit, (count, problems) in results:
        if count == 1:
            unit = {"studies": "study", "tracked studies": "tracked study"}.get(unit, unit.rstrip("s"))
        print(f"{name:<10} {count:>5} {unit:<15} {'ok' if not problems else plural(len(problems))}")
        for problem in problems:
            report(*problem)
    bad = sum(len(problems) for _, _, (_, problems) in results)
    compared = results[-1][2][0]
    if compared != len(folders):
        print(f"Compared {compared} of {len(folders)} selected studies with local tags.")
    print("All completed checks passed." if not bad else f"Found {plural(bad)}.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
