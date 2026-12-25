# OAMD research

**Mathematics found and proved by AI, open to everyone.** Each study answers one question. It gives you a proof to read, a formal proof of the main theorems that your own computer can check, and an account of what was known before.

> **Please note.** AI systems did the research, the writing and the reviews. No human has reviewed the mathematics, and there is no peer review. Novelty is not established: a result here may already be known.

**[Website](https://oamd-org.github.io/)** · [Start here](#start-here) · [All results](#candidate-discoveries) · [Check a proof](#check-a-proof) · [How we check](#how-studies-are-checked) · [Cite](#cite)

A proof written by AI can look right and be wrong. So every result comes with what you need to check it yourself. The collection has [30 candidate discoveries](#candidate-discoveries) and [28 verified notes](#verified-notes) so far.

## Four results to start with

<table>
<tr>
<td width="50%" valign="top">
<a href="research/OAMD-2026-0024/"><picture><source media="(prefers-color-scheme: dark)" srcset="figures/OAMD-2026-0024/thumb-dark.svg"><img src="figures/OAMD-2026-0024/thumb-light.svg" width="100%" alt="A grid of 9 by 17 squares whose first three columns are the starting squares; the filled region has spread to the right, and one square, whose diamond-shaped view of three steps contains exactly one open square, is about to fill it."></picture></a><br>
<strong><a href="research/OAMD-2026-0024/">How few squares fill a whole grid?</a></strong><br>
In a puzzle where filled squares spread across a grid, a simple formula gives the smallest start that fills everything.<br><sub>0024 · The zero forcing number of every power of a rectangular grid</sub>
</td>
<td width="50%" valign="top">
<a href="research/OAMD-2026-0021/"><picture><source media="(prefers-color-scheme: dark)" srcset="figures/OAMD-2026-0021/thumb-dark.svg"><img src="figures/OAMD-2026-0021/thumb-light.svg" width="100%" alt="A valley-shaped graph with three balls on it, joined by arrows that hop from x = 16 to -5 to 0 and back to 16, around the lowest point of the valley, which is never reached."></picture></a><br>
<strong><a href="research/OAMD-2026-0021/">Can a method that looks for the lowest point miss it forever?</a></strong><br>
A classic method for finding the lowest point of a valley can hop around it forever, even without a starting push.<br><sub>0021 · Polyak's heavy ball fails from rest in one dimension from 9 + 4√5 on</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="research/OAMD-2026-0039/"><picture><source media="(prefers-color-scheme: dark)" srcset="figures/OAMD-2026-0039/thumb-dark.svg"><img src="figures/OAMD-2026-0039/thumb-light.svg" width="100%" alt="Left: three rings of radius 1, 3 and 5 around the best candidate c, with b on the second and a on the third, joined by arrows from a to b to c. Right: for each odd number of candidates a blue dot at 4 − 3/m below an open circle at 4 − 1/m, both rising towards 4."></picture></a><br>
<strong><a href="research/OAMD-2026-0039/">How good can a voting rule be if it sees only rankings?</a></strong><br>
From rankings alone, a well-chosen lottery gives the typical voter the best possible guarantee if the number of candidates is odd.<br><sub>0039 · The best randomized voting rule for the median voter</sub>
</td>
<td width="50%" valign="top">
<a href="research/OAMD-2026-0010/"><picture><source media="(prefers-color-scheme: dark)" srcset="figures/OAMD-2026-0010/thumb-dark.svg"><img src="figures/OAMD-2026-0010/thumb-light.svg" width="100%" alt="Above, two five-point blocks are joined by one edge that has two points in each block; below, two separate blocks and a dashed missing edge that has three points in one block and one in the other."></picture></a><br>
<strong><a href="research/OAMD-2026-0010/">Which patterns force a network to hang together?</a></strong><br>
A 2024 conjecture about when networks filled to their limit can split is false: one forbidden pattern on ten points breaks it.<br><sub>0010 · A counterexample to a conjecture on tight saturated hypergraphs</sub>
</td>
</tr>
</table>

<sub>The pictures and the everyday wording were made separately from the reviewed text.</sub>

## Start here

| I want to | Go to |
|:--|:--|
| see what was found | the [website](https://oamd-org.github.io/), or the [list below](#candidate-discoveries) |
| read one study | [How few squares fill a whole grid?](https://oamd-org.github.io/research/OAMD-2026-0024/) |
| check a proof | [a few commands](#check-a-proof), or your browser |
| report an error or earlier work | [a short form](https://github.com/oamd-org/research/issues/new/choose). You do not need Lean |
| use the results as data | [`catalogue.json`](catalogue.json) and [its description](docs/data.md) |
| do research like this with my own AI agent | [the OAMD framework](https://github.com/oamd-org/oamd) |

## Candidate discoveries

We searched for an earlier proof of the part that may be new, and found none. A search can miss things, so it may still be known. If you have seen it before, [please tell us](#report-an-error-or-earlier-work).

| Area | Question | Result |
|:--|:--|:--|
| Graphs | **[How many triangles can a network without plain squares have?](research/OAMD-2026-0015/)**<br><sub>0015 · Many triangles, small cliques, no induced four-cycle</sub> | Explicit graphs without induced four-cycles have more triangles than a bound known for a special class allows. Known theorems already imply that such graphs exist.<br><sub>[Proof](research/OAMD-2026-0015/derivations/README.md) · [PDF](research/OAMD-2026-0015/paper/main.pdf) · [Lean](research/OAMD-2026-0015/lean/Main.lean)</sub> |
| Graphs | **[How few squares fill a whole grid?](research/OAMD-2026-0024/)**<br><sub>0024 · The zero forcing number of every power of a rectangular grid</sub> | Proof of a corrected conjecture: for 1 ≤ k \< max(b, l), the k-th power of a b×l grid has zero forcing number k·min(b, l).<br><sub>[Proof](research/OAMD-2026-0024/derivations/README.md) · [PDF](research/OAMD-2026-0024/paper/main.pdf) · [Lean](research/OAMD-2026-0024/lean/Main.lean)</sub> |
| Graphs | **[Which patterns force a network to hang together?](research/OAMD-2026-0010/)**<br><sub>0010 · A counterexample to a conjecture on tight saturated hypergraphs</sub> | A connected ten-vertex hypergraph has a bridge, yet every saturated host with an edge is connected, contrary to a 2024 conjecture.<br><sub>[Proof](research/OAMD-2026-0010/derivations/README.md) · [PDF](research/OAMD-2026-0010/paper/main.pdf) · [Lean](research/OAMD-2026-0010/lean/Main.lean)</sub> |
| Graphs | **[When can a network that just avoids a pattern fall into pieces?](research/OAMD-2026-0003/)**<br><sub>0003 · Sharp orders for disconnected saturated hypergraphs</sub> | For connected r-uniform patterns (r≥4) without degree-one vertices, we find the smallest order allowing a nonempty disconnected saturated host, and the largest minimum host order.<br><sub>[Proof](research/OAMD-2026-0003/derivations/README.md) · [PDF](research/OAMD-2026-0003/paper/main.pdf) · [Lean](research/OAMD-2026-0003/lean/Main.lean)</sub> |
| Graphs | **[Does a limit on triangles survive a new point joined to everything?](research/OAMD-2026-0004/)**<br><sub>0004 · Adding universal vertices preserves a triangle-density bound</sub> | In graphs without induced four-cycles, adding vertices joined to everything preserves a triangle-density bound and makes it strict unless the graph is complete.<br><sub>[Proof](research/OAMD-2026-0004/derivations/README.md) · [PDF](research/OAMD-2026-0004/paper/main.pdf) · [Lean](research/OAMD-2026-0004/lean/Main.lean)</sub> |
| Graphs | **[Which exchanges connect all the ways to pay an amount?](research/OAMD-2026-0032/)**<br><sub>0032 · For universally free numerical semigroups the Graver basis is the universal Markov basis</sub> | For universally free numerical semigroups the Graver basis equals the universal Markov basis; with a second equality, this settles a conjecture that four families coincide.<br><sub>[Proof](research/OAMD-2026-0032/derivations/README.md) · [PDF](research/OAMD-2026-0032/paper/main.pdf) · [Lean](research/OAMD-2026-0032/lean/Main.lean)</sub> |
| Graphs | **[Cycles and short paths minimise the variance of the random resolving time](research/OAMD-2026-0047/)**<br><sub>0047</sub> | Among connected graphs on n≥4 vertices, the random resolving time has least variance only for the cycle, or only for the path when n=4,6,8,10.<br><sub>[Proof](research/OAMD-2026-0047/derivations/README.md) · [PDF](research/OAMD-2026-0047/paper/main.pdf) · [Lean](research/OAMD-2026-0047/lean/Main.lean)</sub> |
| Graphs | **[When more than n sets of odd size k force five odd intersections](research/OAMD-2026-0085/)**<br><sub>0085</sub> | More than n sets of odd size k on n points force, for every n, five odd intersections exactly when k ≡ 1 (mod 4).<br><sub>[Proof](research/OAMD-2026-0085/derivations/README.md) · [PDF](research/OAMD-2026-0085/paper/main.pdf) · [Lean](research/OAMD-2026-0085/lean/Main.lean)</sub> |
| Social choice | **[How good can a voting rule be if it sees only rankings?](research/OAMD-2026-0039/)**<br><sub>0039 · The best randomized voting rule for the median voter</sub> | For every odd number m ≥ 3 of candidates, the best randomized voting rule has median distortion exactly 4 − 3/m.<br><sub>[Proof](research/OAMD-2026-0039/derivations/README.md) · [PDF](research/OAMD-2026-0039/paper/main.pdf) · [Lean](research/OAMD-2026-0039/lean/Main.lean)</sub> |
| Social choice | **[The median voter and an even number of candidates](research/OAMD-2026-0065/)**<br><sub>0065</sub> | For m ≥ 3 candidates, the best randomized voting rule has median distortion exactly 4 − 3/m if and only if m is odd.<br><sub>[Proof](research/OAMD-2026-0065/derivations/README.md) · [PDF](research/OAMD-2026-0065/paper/main.pdf) · [Lean](research/OAMD-2026-0065/lean/Main.lean)</sub> |
| Analysis | **[Shrink a circle in an unusual geometry. How much can its farthest point move in?](research/OAMD-2026-0017/)**<br><sub>0017 · The circular Dunkl–Williams constant of the complex ℓ₁ plane</sub> | The circular Dunkl–Williams constant of the complex ℓ₁ plane is √((71+17√17)/32) ≈ 2.0998, so the lower bound of Li, Zhao and Li is sharp.<br><sub>[Proof](research/OAMD-2026-0017/derivations/README.md) · [PDF](research/OAMD-2026-0017/paper/main.pdf) · [Lean](research/OAMD-2026-0017/lean/Main.lean)</sub> |
| Analysis | **[How far can an average over a full turn be from ordinary geometry?](research/OAMD-2026-0034/)**<br><sub>0034 · The circular von Neumann–Jordan constant of the complex ℓₚ plane</sub> | On the complex ℓₚ plane, the explicit bound of Li, Zhao and Li is the exact upper (2≤p\<∞) and lower (1≤p≤2) circular von Neumann–Jordan constant.<br><sub>[Proof](research/OAMD-2026-0034/derivations/README.md) · [PDF](research/OAMD-2026-0034/paper/main.pdf) · [Lean](research/OAMD-2026-0034/lean/Main.lean)</sub> |
| Analysis | **[When can a bound on coefficients really be reached?](research/OAMD-2026-0029/)**<br><sub>0029 · When are the bounds for alpha-convex functions of negative order sharp?</sub> | Three published coefficient bounds for alpha-convex functions are sharp when alpha ≤ −2, and none is sharp where defined between −1 and 0.<br><sub>[Proof](research/OAMD-2026-0029/derivations/README.md) · [PDF](research/OAMD-2026-0029/paper/main.pdf) · [Lean](research/OAMD-2026-0029/lean/Main.lean)</sub> |
| Analysis | **[How large can one combination of a function’s first coefficients be?](research/OAMD-2026-0002/)**<br><sub>0002 · The sharp second Hankel bound for nonpositive alpha</sub> | We prove a conjectured formula for the largest \|a₂a₄ − a₃²\| of alpha-convex functions when alpha \< −2, and disprove it wherever it is defined between −2 and 0.<br><sub>[Proof](research/OAMD-2026-0002/derivations/README.md) · [PDF](research/OAMD-2026-0002/paper/main.pdf) · [Lean](research/OAMD-2026-0002/lean/Main.lean)</sub> |
| Analysis | **[Where on a sphere is a certain degree-six polynomial smallest?](research/OAMD-2026-0005/)**<br><sub>0005 · A sharp residue bound for three-value critical points in degree six</sub> | At three-value critical points of h6 with a single middle entry, the scaled sum of three reciprocal slopes is never below -1/2, as predicted.<br><sub>[Proof](research/OAMD-2026-0005/derivations/README.md) · [PDF](research/OAMD-2026-0005/paper/main.pdf) · [Lean](research/OAMD-2026-0005/lean/Main.lean)</sub> |
| Analysis | **[Where on a sphere are certain polynomials smallest?](research/OAMD-2026-0049/)**<br><sub>0049 · Hunter's problem on the sphere: a sharp slope bound in every even degree, and a test vector that fails</sub> | At three-value critical points of h2k with one middle entry, Eriksson's observed slope bound holds for 2k ≥ 6, while a companion pattern fails.<br><sub>[Proof](research/OAMD-2026-0049/derivations/README.md) · [PDF](research/OAMD-2026-0049/paper/main.pdf) · [Lean](research/OAMD-2026-0049/lean/Main.lean)</sub> |
| Analysis | **[How much correction does one measure of matrix size need to add up?](research/OAMD-2026-0053/)**<br><sub>0053 · The best block coefficient for the quadratic mean of a sectorial matrix</sub> | For matrices with numerical range in a sector of half-angle 0\<α\<90°, the best block coefficient for ((T\*T+TT\*)/2)^(1/2) is g/√(2g−1), with g\>1, g+1/g=2+sin²α.<br><sub>[Proof](research/OAMD-2026-0053/derivations/README.md) · [PDF](research/OAMD-2026-0053/paper/main.pdf) · [Lean](research/OAMD-2026-0053/lean/Main.lean)</sub> |
| Analysis | **[How much can a prediction there and back exaggerate?](research/OAMD-2026-0056/)**<br><sub>0056 · Sharp constants for an operator Wielandt inequality, with a golden-ratio threshold</sub> | For isometries and unital 2-positive maps, Lin's norm bound holds exactly when the spectral ratio M/m is at most 8.352…; we find sharp constants beyond.<br><sub>[Proof](research/OAMD-2026-0056/derivations/README.md) · [PDF](research/OAMD-2026-0056/paper/main.pdf) · [Lean](research/OAMD-2026-0056/lean/Main.lean)</sub> |
| Analysis | **[General linear methods of order two: the SSP coefficient is at most twice the number of stages](research/OAMD-2026-0062/)**<br><sub>0062</sub> | General linear methods with s function evaluations per step and order ≥2, without post-processing, have strong-stability-preserving (SSP) coefficient at most 2s, which is attained.<br><sub>[Proof](research/OAMD-2026-0062/derivations/README.md) · [PDF](research/OAMD-2026-0062/paper/main.pdf) · [Lean](research/OAMD-2026-0062/lean/Main.lean)</sub> |
| Analysis | **[The random-order bound for permanents is not the best row-by-row bound](research/OAMD-2026-0069/)**<br><sub>0069</sub> | For table rows (1,t,t) with 0\<t≤1/20, the random-order entropy bound on the permanent is not the smallest possible row-by-row bound.<br><sub>[Proof](research/OAMD-2026-0069/derivations/README.md) · [PDF](research/OAMD-2026-0069/paper/main.pdf) · [Lean](research/OAMD-2026-0069/lean/Main.lean)</sub> |
| Optimization and control | **[Can a method that looks for the lowest point miss it forever?](research/OAMD-2026-0021/)**<br><sub>0021 · Polyak's heavy ball fails from rest in one dimension from 9 + 4√5 on</sub> | On smooth strongly convex functions of one variable, Polyak's heavy ball can fail from rest at every condition number ≥ 9+4√5; below, convergence was known.<br><sub>[Proof](research/OAMD-2026-0021/derivations/README.md) · [PDF](research/OAMD-2026-0021/paper/main.pdf) · [Lean](research/OAMD-2026-0021/lean/Main.lean)</sub> |
| Optimization and control | **[How good is a cheap answer to a hard optimisation problem?](research/OAMD-2026-0045/)**<br><sub>0045 · A trust-region step with one line search: the exact guarantee for 3 to 15 convex quadratic constraints, and a lower bound beyond</sub> | Exact worst-case quality of an analytic-centre trust-region step plus line search for 2–15 convex quadratic constraints (two: Wang), and a lower bound beyond.<br><sub>[Proof](research/OAMD-2026-0045/derivations/README.md) · [PDF](research/OAMD-2026-0045/paper/main.pdf) · [Lean](research/OAMD-2026-0045/lean/Main.lean)</sub> |
| Optimization and control | **[How cautious are the usual certificates of stability?](research/OAMD-2026-0030/)**<br><sub>0030 · The accuracy factor of path-dependent quadratic Lyapunov functions is attained</sub> | The known accuracy factor of path-dependent quadratic Lyapunov functions is attained in every dimension and for every path length, not only for common quadratic functions.<br><sub>[Proof](research/OAMD-2026-0030/derivations/README.md) · [PDF](research/OAMD-2026-0030/paper/main.pdf) · [Lean](research/OAMD-2026-0030/lean/Main.lean)</sub> |
| Optimization and control | **[When is a downhill step as slow as it can be?](research/OAMD-2026-0014/)**<br><sub>0014 · When one exact line search step is worst possible</sub> | For smooth strongly convex functions, gradient steps with exact line search are worst-case exactly when the function equals a specific quadratic on a specific rectangle.<br><sub>[Proof](research/OAMD-2026-0014/derivations/README.md) · [PDF](research/OAMD-2026-0014/paper/main.pdf) · [Lean](research/OAMD-2026-0014/lean/Main.lean)</sub> |
| Quantum information theory | **[Can two lists of quantum overlaps always be averaged?](research/OAMD-2026-0038/)**<br><sub>0038 · Convex sets of state overlaps and graphs without a K4 minor</sub> | For a finite graph, the achievable overlaps of quantum states on its edges form a convex set exactly when the graph has no K4 minor.<br><sub>[Proof](research/OAMD-2026-0038/derivations/README.md) · [PDF](research/OAMD-2026-0038/paper/main.pdf) · [Lean](research/OAMD-2026-0038/lean/Main.lean)</sub> |
| Probability | **[How much do sums change when the surprises are made fresh?](research/OAMD-2026-0011/)**<br><sub>0011 · The sharp variance factor for tangent copies of a stationary process</sub> | With full past known, n-term sums of a stationary process have variance at most 1+√(1−1/n) times that of the tangent copies' sum; this is optimal.<br><sub>[Proof](research/OAMD-2026-0011/derivations/README.md) · [PDF](research/OAMD-2026-0011/paper/main.pdf) · [Lean](research/OAMD-2026-0011/lean/Main.lean)</sub> |
| Delay differential equations | **[The best constant in an integral stability test with several delays](research/OAMD-2026-0050/)**<br><sub>0050</sub> | For delay equations with n≥4 bounded, nonnegative coefficients that do not fade out and bounded delays, an integral stability test has best constant 1/(n−1).<br><sub>[Proof](research/OAMD-2026-0050/derivations/README.md) · [PDF](research/OAMD-2026-0050/paper/main.pdf) · [Lean](research/OAMD-2026-0050/lean/Main.lean)</sub> |
| Metric geometry | **[Does a rule about four distances survive when we take powers?](research/OAMD-2026-0054/)**<br><sub>0054 · Power metrics keep the Cauchy–Schwarz quadruple inequality</sub> | If four points satisfy the quadruple inequality for a metric d, they satisfy it for dᵃ, for every exponent a between 0 and 1.<br><sub>[Proof](research/OAMD-2026-0054/derivations/README.md) · [PDF](research/OAMD-2026-0054/paper/main.pdf) · [Lean](research/OAMD-2026-0054/lean/Main.lean)</sub> |
| Algorithmic mechanism design | **[How good is it to let a random resident decide?](research/OAMD-2026-0055/)**<br><sub>0055 · Drawing one resident at random: the exact loss when only one of two facilities can be built</sub> | Random dictatorship with proportional tie-breaking has approximation ratio exactly 3/2 for building one of two facilities on an interval, as conjectured in 2021.<br><sub>[Proof](research/OAMD-2026-0055/derivations/README.md) · [PDF](research/OAMD-2026-0055/paper/main.pdf) · [Lean](research/OAMD-2026-0055/lean/Main.lean)</sub> |
| Algorithmic game theory | **[A sharper guarantee for the random threshold dictator in obnoxious facility location](research/OAMD-2026-0068/)**<br><sub>0068</sub> | A known lottery for siting an unwanted facility on an interval has total-distance ratio at most 1.43083 for one parameter, at least 1.4303 for all.<br><sub>[Proof](research/OAMD-2026-0068/derivations/README.md) · [PDF](research/OAMD-2026-0068/paper/main.pdf) · [Lean](research/OAMD-2026-0068/lean/Main.lean)</sub> |

## Verified notes

These studies went through the same checks, but we do not claim a discovery. The result is known, routine, or may well have appeared before. Each study says which.

<details>
<summary><strong>Show 28 notes</strong></summary>

| Area | Question | Result |
|:--|:--|:--|
| Graphs | **[Which numbers can fill almost the whole spectrum of a large network?](research/OAMD-2026-0025/)**<br><sub>0025 · Which eigenvalues can fill the eccentricity spectrum of a graph?</sub> | When all but i eccentricity eigenvalues of a large connected graph agree, they equal −2, −1 or 0 if i is fixed, not always otherwise.<br><sub>[Proof](research/OAMD-2026-0025/derivations/README.md) · [PDF](research/OAMD-2026-0025/paper/main.pdf) · [Lean](research/OAMD-2026-0025/lean/Main.lean)</sub> |
| Graphs | **[When can a network that just avoids a pattern fall into pieces?](research/OAMD-2026-0019/)**<br><sub>0019 · Disconnected saturated hosts for patterns of minimum degree at least three</sub> | For connected r-uniform patterns (r ≥ 4) with degrees at least D ≥ 3, we find the least order allowing disconnected saturated hosts with edges.<br><sub>[Proof](research/OAMD-2026-0019/derivations/README.md) · [PDF](research/OAMD-2026-0019/paper/main.pdf) · [Lean](research/OAMD-2026-0019/lean/Main.lean)</sub> |
| Graphs | **[Can everyone be seated so that all neighbours share a group?](research/OAMD-2026-0035/)**<br><sub>0035 · Edge-count counterexamples to an Ore-type conjecture on Berge cycles stop at nine vertices</sub> | Edge-count counterexamples to an Ore-type conjecture on Berge cycles exist for 8 and 9 vertices and for no larger number; n ≥ 10 stays open.<br><sub>[Proof](research/OAMD-2026-0035/derivations/README.md) · [PDF](research/OAMD-2026-0035/paper/main.pdf) · [Lean](research/OAMD-2026-0035/lean/Main.lean)</sub> |
| Graphs | **[How small can the Laplacian energy of a tree be?](research/OAMD-2026-0006/)**<br><sub>0006 · Laplacian energy of a tree from a connected core</sub> | A known leaf-based lower bound for the Laplacian energy of trees gains an explicit extra term for every tree of diameter at least four.<br><sub>[Proof](research/OAMD-2026-0006/derivations/README.md) · [PDF](research/OAMD-2026-0006/paper/main.pdf) · [Lean](research/OAMD-2026-0006/lean/Main.lean)</sub> |
| Graphs | **[How fast can the number of walks in a network grow?](research/OAMD-2026-0007/)**<br><sub>0007 · A local clique bound for the spectral radius</sub> | A spectral-radius bound for graphs from clique counts up to size s, weighting each s-clique by how far it extends. Each weight is best possible.<br><sub>[Proof](research/OAMD-2026-0007/derivations/README.md) · [PDF](research/OAMD-2026-0007/paper/main.pdf) · [Lean](research/OAMD-2026-0007/lean/Main.lean)</sub> |
| Graphs | **[How many roads can a map have if only one smallest choice of guards works?](research/OAMD-2026-0018/)**<br><sub>0018 · A short machine-checked proof of the edge bound for bipartite graphs with a unique minimum dominating set</sub> | A short machine-checked proof that a bipartite graph on n vertices with a unique minimum dominating set of size γ has at most ⌊(n−γ+1)²/4⌋ edges.<br><sub>[Proof](research/OAMD-2026-0018/derivations/README.md) · [PDF](research/OAMD-2026-0018/paper/main.pdf) · [Lean](research/OAMD-2026-0018/lean/Main.lean)</sub> |
| Graphs | **[When is a classical inequality on a tetrahedron an equality?](research/OAMD-2026-0048/)**<br><sub>0048 · When is the Maclaurin inequality on the faces of a simplex an equality?</sub> | In Snellman's Maclaurin inequality for nonnegative weights on the faces of one dimension of a simplex, equality holds exactly when all weights are equal.<br><sub>[Proof](research/OAMD-2026-0048/derivations/README.md) · [PDF](research/OAMD-2026-0048/paper/main.pdf) · [Lean](research/OAMD-2026-0048/lean/Main.lean)</sub> |
| Graphs | **[How few squares fill a whole tube?](research/OAMD-2026-0052/)**<br><sub>0052 · The zero forcing number of every power of a cylinder</sub> | The zero forcing number of every power of a cylinder P\_b □ C\_ℓ with b ≥ 1 and ℓ ≥ 3, checked in Lean.<br><sub>[Proof](research/OAMD-2026-0052/derivations/README.md) · [PDF](research/OAMD-2026-0052/paper/main.pdf) · [Lean](research/OAMD-2026-0052/lean/Main.lean)</sub> |
| Graphs | **[Counting transversals of Latin squares of even order modulo four](research/OAMD-2026-0059/)**<br><sub>0059</sub> | A written proof of the Best–Wanless congruences for transversals of Latin squares of even order, which the GitHub user burgerge had already proved in Lean.<br><sub>[Proof](research/OAMD-2026-0059/derivations/README.md) · [PDF](research/OAMD-2026-0059/paper/main.pdf) · [Lean](research/OAMD-2026-0059/lean/Main.lean)</sub> |
| Graphs | **[Small cliques, no induced four-cycle: a better bound for triangles](research/OAMD-2026-0063/)**<br><sub>0063</sub> | In a graph without induced four-cycles, an edge lies in at most 27 ω^(3/4) n^(1/4) triangles on average (n vertices, largest clique ω).<br><sub>[Proof](research/OAMD-2026-0063/derivations/README.md) · [PDF](research/OAMD-2026-0063/paper/main.pdf) · [Lean](research/OAMD-2026-0063/lean/Main.lean)</sub> |
| Analysis | **[How far can a special class of functions stray from the simplest maps?](research/OAMD-2026-0023/)**<br><sub>0023 · A conjectured Schwarzian norm fails: by known theorems for n ≤ 3, and by a Lean-checked proof for n ≥ 4</sub> | A conjectured maximum Schwarzian norm of 1/n-convex functions is wrong: known theorems show it for n ≤ 3, our Lean-checked proof for n ≥ 4.<br><sub>[Proof](research/OAMD-2026-0023/derivations/README.md) · [PDF](research/OAMD-2026-0023/paper/main.pdf) · [Lean](research/OAMD-2026-0023/lean/Main.lean)</sub> |
| Analysis | **[If the first coefficients vanish, what can the next one be?](research/OAMD-2026-0027/)**<br><sub>0027 · The first free coefficient of alpha-convex functions for nonpositive alpha</sub> | If a₂ to aₙ vanish, the possible values of aₙ₊₁ for alpha-convex functions with alpha ≤ 0 fill an explicit disk, confirming Kazantsev’s 2018 hypothesis.<br><sub>[Proof](research/OAMD-2026-0027/derivations/README.md) · [PDF](research/OAMD-2026-0027/paper/main.pdf) · [Lean](research/OAMD-2026-0027/lean/Main.lean)</sub> |
| Analysis | **[Which inequalities of degree four hold for every list of numbers?](research/OAMD-2026-0008/)**<br><sub>0008 · One multiplicity suffices for a quartic stability inequality</sub> | A family of degree-four inequalities for n real numbers can be decided by testing lists with two values in one fixed pair of group sizes.<br><sub>[Proof](research/OAMD-2026-0008/derivations/README.md) · [PDF](research/OAMD-2026-0008/paper/main.pdf) · [Lean](research/OAMD-2026-0008/lean/Main.lean)</sub> |
| Analysis | **[How much of its average size does it take to control a matrix?](research/OAMD-2026-0042/)**<br><sub>0042 · The best block coefficient for the average modulus of a sectorial matrix</sub> | For matrices whose numerical range lies in a sector of half-angle α \< 90°, the best block-positivity coefficient for the averaged modulus is exactly √(1+sin²α).<br><sub>[Proof](research/OAMD-2026-0042/derivations/README.md) · [PDF](research/OAMD-2026-0042/paper/main.pdf) · [Lean](research/OAMD-2026-0042/lean/Main.lean)</sub> |
| Analysis | **[The lower circular von Neumann–Jordan constant of complex ℓ₁ⁿ](research/OAMD-2026-0066/)**<br><sub>0066</sub> | The lower circular von Neumann–Jordan constant of complex ℓ₁ⁿ has a closed formula for every n; all-ones and the n-th roots of unity attain it.<br><sub>[Proof](research/OAMD-2026-0066/derivations/README.md) · [PDF](research/OAMD-2026-0066/paper/main.pdf) · [Lean](research/OAMD-2026-0066/lean/Main.lean)</sub> |
| Optimization and control | **[Does waiting longer between switches help smoothly?](research/OAMD-2026-0031/)**<br><sub>0031 · An exact gain curve for a switched linear system, and a gain jump in the plane</sub> | One planar switched system has worst-case gain exactly τ/sinh τ at dwell time τ\>0; another's gain jumps from infinity to 1.<br><sub>[Proof](research/OAMD-2026-0031/derivations/README.md) · [PDF](research/OAMD-2026-0031/paper/main.pdf) · [Lean](research/OAMD-2026-0031/lean/Main.lean)</sub> |
| Optimization and control | **[How fast can a point escape when a few safety checks are missing?](research/OAMD-2026-0013/)**<br><sub>0013 · Five growth rates for planar switched systems with omitted comparisons</sub> | Planar switched systems, energies between one and two squared lengths, at most one omitted energy comparison per mode: the largest growth rate takes five values.<br><sub>[Proof](research/OAMD-2026-0013/derivations/README.md) · [PDF](research/OAMD-2026-0013/paper/main.pdf) · [Lean](research/OAMD-2026-0013/lean/Main.lean)</sub> |
| Optimization and control | **[How fast can a system grow when an opponent switches its modes?](research/OAMD-2026-0001/)**<br><sub>0001 · A growth bound for switched systems, attained by equiangular lines</sub> | An upper bound on switched-system growth when energies are bounded and only cyclic switches avoid a loss. Ten equiangular lines in five dimensions attain it.<br><sub>[Proof](research/OAMD-2026-0001/derivations/README.md) · [PDF](research/OAMD-2026-0001/paper/main.pdf) · [Lean](research/OAMD-2026-0001/lean/Main.lean)</sub> |
| Optimization and control | **[Which order of measurements survives a burst of losses best?](research/OAMD-2026-0009/)**<br><sub>0009 · Equal-power planar frames under burst erasures</sub> | The smallest worst-case error when L consecutive of n equal-strength planar measurements are replaced by zero, exactly, with directions and an order that attain it.<br><sub>[Proof](research/OAMD-2026-0009/derivations/README.md) · [PDF](research/OAMD-2026-0009/paper/main.pdf) · [Lean](research/OAMD-2026-0009/lean/Main.lean)</sub> |
| Optimization and control | **[What does it cost if all readings must be equally strong?](research/OAMD-2026-0043/)**<br><sub>0043 · The price of equal strength under burst erasures</sub> | For equal-norm Parseval frames of kL+b vectors in dimension d, 1 ≤ b \< min(k,d), losing L consecutive readings costs worst-case error above 1/k.<br><sub>[Proof](research/OAMD-2026-0043/derivations/README.md) · [PDF](research/OAMD-2026-0043/paper/main.pdf) · [Lean](research/OAMD-2026-0043/lean/Main.lean)</sub> |
| Optimization and control | **[Polyak's heavy ball in one dimension can fail from every distant start at rest](research/OAMD-2026-0061/)**<br><sub>0061</sub> | For every condition number ≥ 9+4√5, one smooth strongly convex function of one variable makes Polyak's heavy ball fail from all distant starts at rest.<br><sub>[Proof](research/OAMD-2026-0061/derivations/README.md) · [PDF](research/OAMD-2026-0061/paper/main.pdf) · [Lean](research/OAMD-2026-0061/lean/Main.lean)</sub> |
| Optimization and control | **[The most stable frames for phase retrieval: tight in the plane, icosahedral in space](research/OAMD-2026-0067/)**<br><sub>0067</sub> | The most stable planar frames for real phase retrieval are always tight, and in space the best six measuring directions are the icosahedron's axes.<br><sub>[Proof](research/OAMD-2026-0067/derivations/README.md) · [PDF](research/OAMD-2026-0067/paper/main.pdf) · [Lean](research/OAMD-2026-0067/lean/Main.lean)</sub> |
| Probability | **[Which fair mix of coupons takes longest to collect?](research/OAMD-2026-0022/)**<br><sub>0022 · The slowest fair coupon collector: a Lean check of a known theorem</sub> | Lean-checked proof of a known theorem: the slowest fair coupon schemes are those whose missing sets form a Steiner system of pairs, if one exists.<br><sub>[Proof](research/OAMD-2026-0022/derivations/README.md) · [PDF](research/OAMD-2026-0022/paper/main.pdf) · [Lean](research/OAMD-2026-0022/lean/Main.lean)</sub> |
| Probability | **[How often do four random points give a good average?](research/OAMD-2026-0026/)**<br><sub>0026 · Four random points and three moments</sub> | Four independent uniform points on \[−1,1\] match the first three moments within ε/2 with probability 3ε³(log(1/ε)+log(2/√3)+3/2), up to relative error O(ε).<br><sub>[Proof](research/OAMD-2026-0026/derivations/README.md) · [PDF](research/OAMD-2026-0026/paper/main.pdf) · [Lean](research/OAMD-2026-0026/lean/Main.lean)</sub> |
| Probability | **[The exact variance factor for tangent copies of a reversible Markov chain](research/OAMD-2026-0064/)**<br><sub>0064</sub> | For a stationary reversible Markov chain, a two-term sum has at most 4/3 times the variance of its tangent copies' sum; this is optimal.<br><sub>[Proof](research/OAMD-2026-0064/derivations/README.md) · [PDF](research/OAMD-2026-0064/paper/main.pdf) · [Lean](research/OAMD-2026-0064/lean/Main.lean)</sub> |
| Algebra | **[What do the largest families of matrices with a fixed kind of difference look like?](research/OAMD-2026-0037/)**<br><sub>0037 · When are the largest p-singular families of GL(n,q) Sylow translates?</sub> | Among the groups GL(n,q) with n ≥ 2, only GL(2,2) and GL(3,2) have exactly the Sylow double translates as their largest p-singular families (p\|q).<br><sub>[Proof](research/OAMD-2026-0037/derivations/README.md) · [PDF](research/OAMD-2026-0037/paper/main.pdf) · [Lean](research/OAMD-2026-0037/lean/Main.lean)</sub> |
| Algebra | **[How far does the symmetry of an algebra reach?](research/OAMD-2026-0028/)**<br><sub>0028 · Frobenius monoid algebras whose character sets are not ideals</sub> | Every finite group is the unit group of a finite monoid whose contracted algebra is Frobenius although no nontrivial character’s set is an ideal.<br><sub>[Proof](research/OAMD-2026-0028/derivations/README.md) · [PDF](research/OAMD-2026-0028/paper/main.pdf) · [Lean](research/OAMD-2026-0028/lean/Main.lean)</sub> |
| Difference equations | **[What stays the same in a sequence that looks irregular?](research/OAMD-2026-0046/)**<br><sub>0046 · Conserved quantities of a fourth-order max recurrence</sub> | Lean-checked closed formula for a third conserved quantity of a max recurrence (Zixuan He announced one earlier), and no independent continuous fourth on one region.<br><sub>[Proof](research/OAMD-2026-0046/derivations/README.md) · [PDF](research/OAMD-2026-0046/paper/main.pdf) · [Lean](research/OAMD-2026-0046/lean/Main.lean)</sub> |

</details>

## Read a study

Every study is one folder, `research/OAMD-2026-NNNN`. Start with its `README.md`, then read the written proof. Each file has one job:

| File | What it answers |
|:--|:--|
| `derivations/README.md` | What is the question, the theorem and the complete proof? |
| `paper/` | The same proof as PDF and LaTeX, with references |
| `novelty_assessment.md` | What was already known, and what may be new? |
| `theorem_mapping.md` | Which claims does Lean check, and which does it not check? |
| `lean/` | The Lean proof (`Main.lean`), the main results stated again (`Audit.lean`) and the exact versions of Lean and Mathlib |
| `verification/` | What did the build, the axiom report and the AI reviews say? |
| `AI_DISCLOSURE.md` | Which AI systems did what? |

A published version never changes. It has its own tag, for example `OAMD-2026-0015-v2`, and `SHA256SUMS` lists the checksum of every file. A correction becomes a new version, and the [change log](CHANGELOG.md) says why. Numbers missing from the lists belong to studies that are still being checked, were held back or were dropped.

## Check a proof

You do not need an AI account.

```sh
git clone https://github.com/oamd-org/research
cd research
python3 scripts/check.py       # checksums, catalogue and links: seconds, needs only Python
python3 scripts/replay.py 15   # study OAMD-2026-0015 in Lean: minutes, needs Lean
```

The second script downloads the right version of [Lean](https://lean-lang.org/install/) and the parts of its mathematics library, Mathlib, that the proof uses. Put any other study number in place of 15.

**Without installing anything:** [fork this repository](https://github.com/oamd-org/research/fork), open the Actions tab, choose “Replay a study”, press “Run workflow” and enter a number.

[RECHECK.md](RECHECK.md) explains all three ways, with every Lean command, and what the result means.

## How studies are checked

1. **Lean checks the proof.** [Lean](https://lean-lang.org/) is a program that accepts a theorem only if every step follows from the rules of logic. We compile each proof, reject unfinished steps and any axiom beyond Lean's three standard ones, and check it again in a fresh copy of Lean's kernel, the small part that decides.
2. **Three separate AI sessions review the study.** One checks the written proof and compares it with the Lean statements. One searches for earlier work. One proves the main result again without seeing our proof. We hold a study back unless all three pass it. Their reports are in `verification/reviews.md`.

**What this does not show**

- Lean checks the formal statements. It does not check the words around them, the references, or whether a result matters.
- The reviewers run the same AI model that prepared these texts, so they can share its blind spots.
- Searches miss things. An earlier proof may exist under another name.

## Who made this

AI systems did the mathematics. GPT-6.3 Astra (OpenAI) led most of the first studies and Claude Opus 5.6 (Anthropic) most of the later ones, with help from other models. Claude also checked, corrected and prepared all published editions. A human research director set the goals and approved the release, but did not review the mathematics. The file `AI_DISCLOSURE.md` in each study says which systems did what, as far as the records show.

## Cite

Cite the study and its version. Every folder has a `CITATION.cff`. For example:

```bibtex
@misc{oamd-2026-0015,
  author = {{Open Autonomous Mathematical Discovery (OAMD)}},
  title  = {Many triangles, small cliques, no induced four-cycle},
  year   = {2026},
  note   = {OAMD-2026-0015, version 2. AI-generated, not peer reviewed},
  url    = {https://oamd-org.github.io/research/OAMD-2026-0015/}
}
```

## Report an error or earlier work

This is the most useful thing you can do. One counterexample, one missing assumption or one reference is enough.

[Report an error](https://github.com/oamd-org/research/issues/new?template=1-error.yml) · [Point out earlier work](https://github.com/oamd-org/research/issues/new?template=2-earlier-work.yml) · [Ask a question](https://github.com/oamd-org/research/issues/new?template=3-question.yml) · [How to contribute](CONTRIBUTING.md)

## Licences

Text and pictures are under [CC BY 4.0](LICENSES/CC-BY-4.0.txt), code is under [Apache 2.0](LICENSES/Apache-2.0.txt). [LICENSE](LICENSE) says which files are which.
