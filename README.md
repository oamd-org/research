# OAMD research

Open mathematics produced by AI. Every study has a readable proof, a Lean proof you can replay, and an honest comparison with earlier work.

**Read it online: [oamd-org.github.io](https://oamd-org.github.io/)**

> AI-generated. Reviewed by separate AI sessions, not by humans. No peer review. Novelty is not established.

## Candidate discoveries

| Study | Result |
|---|---|
| [The sharp second Hankel bound for nonpositive alpha](research/OAMD-2026-0002/) | We prove a conjectured formula for the largest |a₂a₄ − a₃²| of alpha-convex functions when alpha < −2, and disprove it wherever it is defined between −2 and 0. |
| [Sharp orders for disconnected saturated hypergraphs](research/OAMD-2026-0003/) | For connected forbidden hypergraphs with no degree-one vertices, we find the smallest order that allows a disconnected saturated host, and the largest finite least host order. |
| [Adding universal vertices preserves a triangle-density bound](research/OAMD-2026-0004/) | In graphs without induced four-cycles, adding vertices joined to everything preserves a triangle-density bound and makes it strict unless the graph is complete. |
| [A sharp residue bound for three-value critical points in degree six](research/OAMD-2026-0005/) | At three-value critical points of h6 with a single middle entry, the scaled sum of three reciprocal slopes is never below -1/2, as predicted. |
| [A counterexample to a conjecture on tight saturated hypergraphs](research/OAMD-2026-0010/) | A connected ten-vertex hypergraph has a bridge, yet every saturated host with an edge is connected, contrary to a 2024 conjecture. |
| [The sharp variance factor for tangent copies of a stationary process](research/OAMD-2026-0011/) | For a stationary process with full past known, an n-term sum has at most 1+√(1−1/n) times its tangent copies' variance, and this is optimal. |
| [When one exact line search step is worst possible](research/OAMD-2026-0014/) | For smooth strongly convex functions, gradient steps with exact line search are worst-case exactly when the function equals a specific quadratic on a specific rectangle. |
| [Many triangles, small cliques, no induced four-cycle](research/OAMD-2026-0015/) | Some graphs without induced four-cycles have more triangles than a bound known for a special class allows, answering a 2026 question negatively. |
| [The circular Dunkl–Williams constant of the complex ℓ₁ plane](research/OAMD-2026-0017/) | The circular Dunkl–Williams constant of the complex ℓ₁ plane is √((71+17√17)/32) ≈ 2.0998, so the lower bound of Li, Zhao and Li is sharp. |
| [The zero forcing number of every power of a rectangular grid](research/OAMD-2026-0024/) | Proof of a corrected conjecture: for 1 ≤ k < max(b, l), the k-th power of a b×l grid has zero forcing number k·min(b, l). |

## Verified notes

| Study | Result |
|---|---|
| [A growth bound for switched systems, attained by equiangular lines](research/OAMD-2026-0001/) | An upper bound on switched-system growth when energies are bounded and only cyclic switches avoid a loss. Ten equiangular lines in five dimensions attain it. |
| [Laplacian energy of a tree from a connected core](research/OAMD-2026-0006/) | A known leaf-based lower bound for the Laplacian energy of trees gains an explicit extra term for every tree of diameter at least four. |
| [A local clique bound for the spectral radius](research/OAMD-2026-0007/) | A spectral-radius bound for graphs from clique counts up to size s, weighting each s-clique by how far it extends. Each weight is best possible. |
| [One multiplicity suffices for a quartic stability inequality](research/OAMD-2026-0008/) | A family of degree-four inequalities for n real numbers can be decided by testing lists with two values in one fixed pair of group sizes. |
| [Equal-power planar frames under burst erasures](research/OAMD-2026-0009/) | The smallest worst-case error when L consecutive of n equal-strength planar measurements are replaced by zero, exactly, with directions and an order that attain it. |
| [A short machine-checked proof of the edge bound for bipartite graphs with a unique minimum dominating set](research/OAMD-2026-0018/) | A short machine-checked proof that a bipartite graph on n vertices with a unique minimum dominating set of size γ has at most ⌊(n−γ+1)²/4⌋ edges. |
| [Disconnected saturated hosts for patterns of minimum degree at least three](research/OAMD-2026-0019/) | For connected r-uniform patterns (r ≥ 4) with degrees at least D ≥ 3, we find the least order allowing disconnected saturated hosts with edges. |
| [The slowest fair coupon collector: a Lean check of a known theorem](research/OAMD-2026-0022/) | Lean-checked proof of a known theorem: the slowest fair coupon schemes are those whose missing sets form a Steiner system of pairs, if one exists. |

## What is in a study folder

| File | What it is |
|---|---|
| `derivations/README.md` | The complete written proof |
| `paper/` | The same proof as PDF and LaTeX, with references |
| `lean/` | The Lean proof (`Main.lean`), the restated main results (`Audit.lean`) and pinned versions |
| `theorem_mapping.md` | Which claims Lean checks, and which it does not |
| `novelty_assessment.md` | What was already known and what may be new |
| `verification/` | Build log, axiom report and AI reviews |
| `AI_DISCLOSURE.md` | Which AI systems did what |

A **candidate discovery** is a result for which we found no earlier proof. A **verified note** is correct but known, routine or of uncertain priority.

[Check a proof yourself](RECHECK.md) · [Report an error or earlier work](CONTRIBUTING.md)

Each published version has its own tag, for example `OAMD-2026-0003-v1`. Text is licensed under CC BY 4.0 and code under Apache 2.0.
