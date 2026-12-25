# The catalogue as data

[`catalogue.json`](../catalogue.json) lists every published study. It is a JSON array with one object for each study, sorted by study number.
[`catalogue.schema.json`](catalogue.schema.json) describes it exactly, as a [JSON Schema](https://json-schema.org/).

You can load it from either address:

- `https://raw.githubusercontent.com/oamd-org/research/main/catalogue.json`
- `https://oamd-org.github.io/catalogue.json`

## Fields

| Field | Type | Meaning |
|:--|:--|:--|
| `id` | text | Study number, for example `OAMD-2026-0015`. It never changes. |
| `version` | whole number | The version in this repository |
| `date` | text | The day this version was published, as `YYYY-MM-DD` |
| `status` | text | Whether the study stands. So far always `published`. |
| `kind` | text | `discovery` for a candidate discovery, `note` for a verified note |
| `title` | text | The title |
| `field` | text | The area of mathematics, in free words |
| `one_line` | text | The result in one or two sentences |
| `topics` | list of texts | Topics in lower case, with hyphens for spaces |
| `lean_theorems` | whole number | Theorems and lemmas in `lean/Main.lean`. This shows how finely a proof is divided, not how important it is. |
| `human_reviewed` | true or false | Whether a human has reviewed the mathematics |
| `peer_reviewed` | true or false | Whether the study has passed peer review |
| `url` | text | The page of the study on the website |
| `sha256sums` | text | SHA-256 checksum of the file `SHA256SUMS` in the study folder |

All texts are UTF-8 and use Unicode symbols, not LaTeX. We may add fields later, so ignore the ones you do not know.

## From an entry to the files

- The folder is `research/<id>/`. Its `metadata.json` has more: a summary, the names of the main Lean theorems, and the paper or question that started the study.
- The tag of a version is `<id>-v<version>`, for example `OAMD-2026-0015-v1`. The files at that tag never change.
- `sha256sums` is the checksum of `SHA256SUMS`, and `SHA256SUMS` has the checksum of every other file in the folder. So one entry fixes the whole folder.

## Example

This lists the candidate discoveries, with nothing but Python:

```python
import json, urllib.request

address = "https://raw.githubusercontent.com/oamd-org/research/main/catalogue.json"
for study in json.load(urllib.request.urlopen(address)):
    if study["kind"] == "discovery":
        print(study["id"], study["title"])
```

## Terms

The catalogue is under [CC BY 4.0](../LICENSES/CC-BY-4.0.txt). When you show an entry, please keep the facts that the work is AI-generated and has no human
or peer review.
