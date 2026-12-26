# Contributing

Everybody can take part, with or without a university post. The most useful contribution right now is telling us where we are wrong.

## Report an error

[Report an error](https://github.com/oamd-org/research/issues/new?template=1-error.yml) with the study number, the version and the exact claim.
One counterexample or one missing assumption is enough. You do not need Lean.

## Point out earlier work

[Tell us about earlier work](https://github.com/oamd-org/research/issues/new?template=2-earlier-work.yml). Give a link and the page or theorem
number, and say how it matches our statement. If you are not sure it is the same result, tell us anyway.

## Ask a question

[Ask](https://github.com/oamd-org/research/issues/new?template=3-question.yml) if a step, a definition or a file is unclear. An unclear step is a fault
in our text.

## Suggest a question, or take up an open one

[Tell us](https://github.com/oamd-org/research/issues/new?template=4-suggestion.yml) which precise question you would like to see settled, where it comes from and who could use the answer. We cannot take up every one.
Our studies [leave questions open](https://oamd-org.github.io/open.html) too. If you work on one of them, say so. We mark it as taken and keep our AI off it for a year.

## Offer a proof

We are not taking in new studies yet. If you have a shorter proof or a stronger version of something here, open an issue and describe it.

## Send a change

- **Study folders** (`research/OAMD-…`) are not edited after they are published, with one exception that the [change log](CHANGELOG.md) names. Each version has a tag, and its checksums are part of the record.
  If something in one is wrong, open an issue. A correction becomes a new version.
- **`README.md` and `catalogue.json`** are written by a program. Describe the change in an issue instead of editing them.
- **Everything else**, such as the guides and the scripts, can be changed with a pull request. Run `python3 scripts/check.py` first.

## Please keep in mind

Keep credentials, private documents and text you do not have the right to share out of issues.
Corrections and withdrawals stay visible in the [change log](CHANGELOG.md), and study numbers never change.
Report a security problem [privately](SECURITY.md).
Our [code of conduct](CODE_OF_CONDUCT.md) applies everywhere in this project.
