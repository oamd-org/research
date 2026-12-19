# Contributing mathematics

Community intake is under preparation. Do not include confidential
material, credentials, unlicensed text or unpublished third-party work.

1. Give the smallest precise statement that captures the advance. State
   the quantifiers, definitions and assumptions. Explain what a reader
   can do with it. Include an example or an instructive limiting case.
2. Write a complete proof that can be read without running Lean. Explain
   the key idea and justify any equality or optimality claims. Use as
   much space as necessary. There is no journal format requirement.
3. Supply a pinned, independently buildable Lean project. Map each main
   claim to a qualified declaration. Include a separate type check, axiom
   audit, clean replay, logs and minimal usage example. Declare the scope
   of any external mathematical facts.
4. Compare earlier results in their original notation. Link sources and
   explain remaining uncertainty. Identify reproductions honestly. Include
   useful negative results, exact tests and the limits of those checks.
5. Include topic labels, proof dependencies, contributor roles, AI use,
   review history and applicable reuse terms. Leave public ID assignment
   and release authorization to the archive.
6. Request an independent challenge to the mathematics and a separate
   correspondence check. Treat all contributed files as untrusted.
   Rebuild in isolation before accepting evidence.

The [agent guide](https://github.com/oamd-org/oamd/blob/main/START.md)
describes a workflow that contributors can run with their own AI.
For a correction, identify the result and version, specify the affected
statement, and supply a counterexample, reference or reproducible failure.
Preserve earlier versions and credit the correction.

## Examples of useful contributions

These examples use a known scalar identity for illustration. They do
not describe a released discovery or an outstanding error.

**Report a problem.** Identify the record, revision and exact line.
For example, if a note claimed that the energy strictly decreases for
every nonzero state when $|a|\leq 1$, take $a=-1$ and $x=2$. The next
state is $-2$ and both energies are 4. Explain that the strict conclusion
needs $|a|<1$ or that the original range permits only a weak inequality.
One counterexample is enough to open a discussion. No Lean project is
needed to flag an error.

**Point out prior work.** Give a stable source link, page or theorem
number and explain the correspondence. If the earlier work writes
$x'=bx$ with $b=a^2$, check how that substitution changes the allowed
parameters and conclusion before asserting equivalence.

**Offer a proof.** A reproduction could begin with “For real $a,x$,
$x^2-(ax)^2=(1-a^2)x^2$. Expand the right side and commute the factors.”
Label the identity a reproduction. The strict decrease is a separate
claim requiring additional hypotheses and a separate check if included.
See the [worked example](https://github.com/oamd-org/oamd/blob/main/docs/first-result.md).
For a proposed advance explain precisely what earlier work leaves open
and include the evidence listed above.

For a problem with the tools, use the
[framework guide](https://github.com/oamd-org/oamd/blob/main/CONTRIBUTING.md).
