# Change log

First public release: 25 December 2026. There are 83 studies. 83 of them have been corrected since, in 280 new versions. A corrected
study keeps its number and address. The files of each earlier version stay under their tag. The [corrections page](https://oamd-org.github.io/corrections.html) shows the most serious mistakes.

## Known problems, not corrected yet

We found these after publication. They are mistakes or gaps in the text around the theorems, not in the Lean proofs.

- **[OAMD-2026-0001](research/OAMD-2026-0001/), version 3.** In the table matching the proof to Lean, the row for goodBlock requires d < m ≤ n. Step 4 states this restriction. Longer stretches may revisit a mode. With three modes in the plane, the construction in Step 8 using an equilateral triangle on the unit circle gives four good steps with energy ratio (4/5)⁴, greater than (3/4)⁴. The growth bound stands. Each quadratic energy must lie between the squared length and twice that value. Step 6 compares upper bounds. For d ≥ 2 and d < m < n, the shorter run has a larger upper bound per step. The actual rates can coincide. In the ten-line example both six and ten cyclic steps have squared growth factor 9/10 per step. Leaving the cycle cannot beat 9/10 in the long run for any admissible family of ten maps in five dimensions. It can beat a particular family’s own cycle.
- **[OAMD-2026-0002](research/OAMD-2026-0002/), version 5.** In the notes for versions 3 and 4 and the opening of “Earlier work”, “every input” means every analytic function on the open unit disk that equals 1 at zero and has strictly positive real part throughout the disk. These are the expressions meant by “every one” in “Why it is true”. For real α < −2 each such function occurs as the expression J of some α-convex function. Positive real part alone would allow the constant 2, but J tends to 1 at zero. The small picture’s description refers to the full figure. The small picture shows two images of the unit disk, a bounded region on the left and a plane with a slit on the right. Only the full figure shows the graph of the maximum and the dashed portions of the proposed formula. Our statement of the Marx and Strohhäcker theorem omits the normalization. Use an analytic function k on the open unit disk with k(0) = 0, k′(0) = 1 and no other zeros. Without normalization the implication is false. For k(z) = z/4, the real part of zk′/k is 1, but that of k/z is only 1/4. In the application use the square root with value 1 at zero. “Earlier work” says our proof recovers the exact maximum at every fixed radius. In one case the proof uses V as an upper bound without explicitly showing that it is attained at that radius. This suffices for the global maximum.
- **[OAMD-2026-0004](research/OAMD-2026-0004/), version 4.** In Theorem 1 the estimate 4m ≥ h² suffices for the density conclusions. To conclude that the enlarged graph has no induced four-cycle, the starting graph must itself have none. A four-cycle has h = 2 and m = 2 and satisfies the density bound, but adding universal vertices leaves that induced cycle in place. The characterization in Theorem 2 assumes a noncomplete graph. Equality for complete graphs is proved in writing. Adding one universal vertex creates one triangle per old edge. If the original graph has no edges, it gains no triangles. The density statements assume at least three vertices. In the explanation, the allowance B increases with each addition for noncomplete graphs without induced four-cycles. For a complete graph B stays zero. In the icosahedron example with one added vertex, the triangle density is 25/143. As in the path example, the displayed fractions give the two sides of (1) after multiplication by 257/169. Proposition 19 of Fløystad and Holmsen, including (29), assumes at least three vertices and at least one edge. Our deduction of the clique bound also covers edgeless graphs on at least three vertices. Two rows of the theorem map omit assumptions. In the row on Step 8, Part 2, the eventual negativity of E assumes 4m < h², as in the proof. Here n is the current order, at least three, and 1 ≤ h < n. The three-vertex path has n = 3, h = m = 1 and E = 184. It satisfies 2n > h²(h+2) but fails 4m < h². In the row on four-cycles, test the common neighbours of each pair of distinct nonadjacent vertices. The common neighbours of adjacent vertices need not form a clique. In the complete graph on four vertices with one edge removed, the two degree-three vertices are adjacent and their common neighbours are the endpoints of the missing edge. The graph has no induced four-cycle. The theorem statements stand.
- **[OAMD-2026-0005](research/OAMD-2026-0005/), version 6.** The formulas attributed to Eriksson on the earlier-work page require a critical point on the unit sphere. Multiplicities alone do not suffice. In the Lean guide, separate multiplicities require distinct values. The derivative and sum identities listed there cover positive degrees. The main theorem already assumes criticality and three distinct values.
- **[OAMD-2026-0006](research/OAMD-2026-0006/), version 3.** In Step 4, when p > 0, “The sum is” refers to the sum of the lower estimates for the deficits d − μᵢ of the first p eigenvalues. The actual deficits can sum to more. “Earlier work” says half the adjacency energy gives a stronger bound than (5) for paths. The five-vertex path is an exception. Half its adjacency energy is 1 + √3, about 2.732, below the value 11/5 + (√5 − 1)/2, about 2.818, from (5). The small picture’s description mentions two bars. The small picture shows the tree alone. Only the full picture also shows the bars for half the Laplacian energy and the lower bound.
- **[OAMD-2026-0009](research/OAMD-2026-0009/), version 5.** The optimum assumes that the receiver gives all readings the same weight. The version 3 change log says the short description made this explicit, but the one-line description still omits it. In Limits, absorbing different fixed weights into the vector strengths requires nonnegative weights. Multiply each vector by the square root of its weight and require exact reconstruction without losses.
- **[OAMD-2026-0010](research/OAMD-2026-0010/), version 7.** The family statement in the summary uses the convention of Section 2. Hosts have at least r vertices, where r is the edge size. Below that size an empty host can be saturated because no edge can be added. For the ten-vertex example, Lean checks 1-tightness. The step from 1-tightness to connectedness for hosts with an edge is given in writing. Section 2 briefly considers allowing hosts of every size. If H has an edge, a host with fewer than r vertices is H-free and edge-maximal but has no edge, so the family fails to be k-tight. If H has no vertices, it embeds in every host. The empty family of H-free hosts is then k-tight by definition. In Section 8 the splits of three against one and two against two describe only r = 4. For r ≥ 4 and 1 ≤ k ≤ r − 2, suppose an H-saturated host has an edge but fails to be k-tight. Lemma 3 would give a set A of vertices of H with C(A) = {e}, where the edge e of H has r − 1 vertices in A and one outside. In Section 6 the joining edge has m = max(k, 2) vertices in P and r − m in Q, at least two in each block. The proof rules out every such A. Theorems 1 and 2 are unchanged.
- **[OAMD-2026-0011](research/OAMD-2026-0011/), version 6.** Theorem 1 uses Assumption (S). It suffices that the square-integrable process and the information used for forecasts are stationary together. Knowing the whole past does not suffice if extra information can arrive in a nonstationary way. In the equality example in Section 11 take n > 1, independent fair signs as innovations, and the positive square root c = √(n/(n−1)). The negative root gives the ratio 1−√(1−1/n). In the comparison with prediction theory, use innovations of variance one as in Section 10. R is the minimum mean squared error of linear prediction from past sums. For memory m use the last m sums. Two comments in Main.lean need qualification. In the proof of horizon_equality the lag index q is a natural number strictly less than Q. For Q zero there are no such indices. If the common squared norm s of the innovations is zero, the inner products at all these lags vanish. In a stationary Markov chain, corr gives a product expectation. Subtract the product of the two stationary means to get the covariance. The formal statements are unchanged.
- **[OAMD-2026-0013](research/OAMD-2026-0013/), version 6.** Fix at least two planar modes and the omitted comparisons, at most one destination per mode. Every other transition must at least halve the quadratic energy, which lies between squared length and twice that value. The five numbers are possible maxima of the long-run growth factor of squared length across omission patterns and mode counts. With two modes only three occur. The first matching row of Theorem 1 decides the rate. A loop elsewhere keeps the maximum at 1 even if a path is closed into a triangle. Lean proves the classification and the finite bound at positive times. At time zero the bound follows from the unit start and a rate greater than zero and at most one.
- **[OAMD-2026-0014](research/OAMD-2026-0014/), version 5.** The one-line description in the catalogue and metadata leaves implicit that a sharp step must start away from the minimiser. Exact line search from the minimiser stays there. The initial and final objective gaps are then both zero, so the worst-case contraction bound holds with equality. Theorem A and its Lean counterpart assume a nonzero starting gradient and exclude this case.
- **[OAMD-2026-0015](research/OAMD-2026-0015/), version 5.** In Section 7 the commutator rule needs the lowest homogeneous parts of the two matrix differences from the identity. If their bracket is nonzero, it gives the lowest term of the commutator minus the identity. The generators themselves supply height one. In Section 8 the density ratio is undefined for a graph with no edges. Divide the counting inequality by three times the number of vertex triples instead. The graph construction and bounds stand. Section 8 gives an elementary exponent of 1/2. The later study 0063 proves that 3/4 works, so the supremum lies between 3/4 and 4/5. For the triangle estimate in [10], see the remarks after Theorem D.1. Part 2 prints the recurrence for j > 2, whereas triangles require j = 2. The AI disclosure leaves out several contributions. In Section 8 the first literature reviewer supplied the argument that the graphs G_q are 3-closed with exactly (n/3)^(8/5) maximal cliques and suggested comparisons for bounded clique number and for replacing vertices by copies. An AI reader of version 4 used a complete tripartite graph with equal parts to show why the quoted 3-Leray bound needs the exclusion of induced four-cycles and proposed the wording used in version 5. A mathematics reviewer supplied the type cases and explicit commutators in Section 7. Reviewers also contributed wording on the exponent 4/5, the relation to study 0004, the comparison with the source, the note’s status and the revision history.
- **[OAMD-2026-0017](research/OAMD-2026-0017/), version 8.** The 20/9 upper bound credited to Li, Zhao and Li concerns nonzero complex L₁ spaces. On the zero space there are no unit vectors. For complex triples the constant exceeds 2.1 with the norm |x₁| + |x₂| + |x₃|. With the Euclidean norm it equals 2.
- **[OAMD-2026-0018](research/OAMD-2026-0018/), version 6.** In Section 8 and the table of earlier work, “all graphs” can wrongly suggest that the general graph formula applies with isolated vertices. On vertices 0 to 8 take the edges 06, 16, 46, 56, 27, 37, 47, 57, 12, 13, 14, 15, 34, 35 and 45. Vertex 8 is isolated. The only dominating triple is 6, 7, 8. The formula gives 12 edges, but there are 15. This graph contains a triangle. The bipartite results stand.
- **[OAMD-2026-0021](research/OAMD-2026-0021/), version 5.** The explicit construction in Section 5 proves failure from rest, including at the threshold. The separate argument in Section 8 skips a step there. The area calculation for an open basin does not apply to a set of zero area. In Section 9 an interval of starts approaches the three-cycle without landing on it. The numerical tests printed 21 tiny nonzero errors as zero when converting them to floating point. In the one-dimensional example cited in Section 9, the distance grows exponentially along a subsequence. For κ > 73.01 and a start from rest at 1, every fourth iterate grows while the immediately preceding iterates tend to zero.
- **[OAMD-2026-0022](research/OAMD-2026-0022/), version 4.** In Theorem 1 the number of draws t is a positive integer. For three coupons and one per box the bound would fail at t = 2.5. The exponent j in Section 7 must also be an integer, as in the cited theorem. The strict comparison in the theorem table requires a family whose complements form a Steiner system. The Lean bounds assume at least one coupon per box and fewer than the total number of coupons. In Sections 7 and 8 the bound from Theorem 5.4 of [6] applies to the expected time minus that of the full model. The absolute difference can be larger. The random test includes laws that are uniform on their support. In Section 7, Theorem 10 of [1] states a valid bound. Its proof in arXiv version 1 rounds up and then drops the rounding in the last inequality. Step 1 uses only the opening formula for the expected number of unseen coupons. Theorem 3.1 of [6] assumes at least two missing coupons and characterises equality at any single integer time from two onwards. The one-missing case is discussed after its proof. In Section 4 we choose boxes uniformly in the fair family model. Equal inclusion probabilities for coupons alone do not force this choice. For example, on four coupons give each of two disjoint pairs probability 1/4 and each of the other four pairs probability 1/8. Each coupon then appears with probability 1/2. Section 8 gives the bound 17/4 on the mean for k ≥ 3 when a Steiner system S(2,k,n) exists. An individual wait can be arbitrarily long. Theorem 1 still gives upper bounds without such a design. In the summary, read ‘number of coupons’ as ‘number of distinct coupon types in a box’. Three copies of the same coupon would count as just one type. The model requires ℓ different types in each box. The history for version 3 was too broad about the cases without a Steiner system. Theorem 1 alone need not determine the exact maximum. With four types and one per box, the only fair family of distinct boxes consists of all four singletons. The mean is then 25/3 draws, although a design in which each pair is omitted together once is impossible.
- **[OAMD-2026-0023](research/OAMD-2026-0023/), version 4.** At the convex endpoint n = 1 the true maximum is known to be 2. Here k = 1, so the last term in Section 5 vanishes and the choice c = 1/2 in Section 7 is optimal. In Step 5 the two expressions can be equal when the argument equals γ. In test 3 at radius 0.999 the values for n = 6, 8 and 10 round to 4.727661, 5.033027 and 5.220742. Both theorems stand. In the cited preprint, version 2 takes n ≥ 2 before (23) and includes n = 1 in the calculation for the individual Koebe function in (25). The subsequent conjecture for the full class gives no separate range. The proposed formula fails for every n ≥ 2. It also fails at n = 1 if that endpoint is included.
- **[OAMD-2026-0024](research/OAMD-2026-0024/), version 7.** Section 9 summarises the Lean checks. The final sentence of the PDF overlooks the proof that a walk of the stated grid distance exists.
- **[OAMD-2026-0025](research/OAMD-2026-0025/), version 4.** The table of earlier work omits the condition in Section 4 that the adjacency eigenvector must have sum zero. On a four-cycle the rule would otherwise give −6 from 2, but the eccentricity eigenvalues are 2 and −2. The ball covering in Section 6 uses nonnegative integer radii. Two radii of one half fail on a single edge. In Section 1 the multiplicity must be strictly between half the order and the whole order, which excludes the one-vertex graph. All five theorems stand. Section 9 overstates what Tura’s Theorem 4 proves. It assumes the spectrum of the first graph in a strong product. For an antipodal graph of order m and diameter d with equal fibre sizes a ≥ 2, each fibre contributes a − 1 copies of −d, giving m(a − 1)/a in total. With singleton fibres allowed, the four-vertex path has diameter 3 and eigenvalues 4, 1, −1 and −4. The earlier-work page omits the range n ≥ 6 in the cited formula for paths. In that range the eigenvalue zero has multiplicity n − 4. In Section 9 use p ≥ 8 and r ≥ 7 throughout the two examples from Ashokan and Chithra.
- **[OAMD-2026-0027](research/OAMD-2026-0027/), version 4.** At zero, zf′/f tends to 1 and zf″/f′ tends to 0. Adding 1 to the second quotient gives the other expression with limit 1, so J(0) = 1 as stated. The quoted bound on the absolute value of the third coefficient when the second vanishes can be written as 1/max(1, |2α+1|). This gives 1 also at α = −1/2 without dividing by zero. The thumbnail shows the coefficient disk and eight images. Only the full figure includes the funnel. In the guide, the two bounds tie at nα = −2 and nα = 0. At either value use the bound from zf′/f. For α > 0, the coefficient bound cited from Coonce and Miller assumes n-fold symmetry. The AI disclosure and review introduction omit contributions by the mathematics reviewer. That reviewer supplied the argument that the extremal reciprocal has no zeros, described the numerical tests, gave the example f(z) = z for a = 0 and suggested “derived” for the closed formula. The reviewer also limited the claim of filling a gap in Dziok’s proof for α < −1 to the case where the second coefficient vanishes. A separate AI reader proposed stating the no-zero condition in the general definition of the reciprocal class. Both readers and the literature reviewer suggested listing the remark on reciprocals among the parts outside Lean. The literature reviewer also supplied historical wording and references. A reviewer of study 0002 supplied the sentence crediting Marx and Strohhäcker.
- **[OAMD-2026-0028](research/OAMD-2026-0028/), version 6.** Theorem 1(c) gives two nonunits a and x even when G has no nontrivial character. Only the condition on characters is then vacuous. In Step 2 of that proof, the six products of weights two and one stand for types with arbitrary group labels. For example, (gs)y = b for every g in G. The study’s earlier construction was larger only for nontrivial groups. Both give nine elements for the trivial group. ElonSG’s GitHub issue 45195 of 17 December 2026 was the earliest public answer to Open Problem 3.10 we found. Our search was incomplete. The disclosure should credit the maths reviewer for specifying cyclic groups of order at least two, the referee for proposing a qualification to the one-line summary and supplying the comparison with earlier work on the cyclic group of order four, and the cold reader for wording on the omitted result about noncyclic abelian groups. (Found by GPT-6.3 Astra on 30 December 2026.)
- **[OAMD-2026-0029](research/OAMD-2026-0029/), version 5.** The theorem table reverses the restriction in Theorem 4(d). For −2 < α < −1, real λ must satisfy (3−4λ)(−1−2α) ≤ 2α²+4α+1. At α = −3/2 this means λ ≥ 13/16. In Theorem 2 the two upper bounds hold for every α, but the cited construction gives every allowed modulus of the second coefficient for α < −1. The first example needs a modulus of 8/3, regardless of phase. The theorem statements stand.
- **[OAMD-2026-0030](research/OAMD-2026-0030/), version 3.** Section 6 gives the exact rate for the pair J, B as the positive root of a cubic. The printed certificates give bounds and the numerical check alone does not prove the formula. The root is about 1.1384565161. The three theorems stand. The earlier result of Gurvits and Samorodnitsky uses real matrices in each positive integer dimension. Their proof selects a smaller family. Our general construction keeps all choices of signs and coordinates and adds the identity. Theorem 1 needs a certificate for the family that already contains the identity. In the picture the largest absolute coordinate cannot grow. The ordinary length can grow by a factor of √2 in one step.
- **[OAMD-2026-0031](research/OAMD-2026-0031/), version 5.** The stability test in Section 9 uses the radius of a uniformly observable minimal realisation. Unreachable states can grow while the gain stays zero. The threshold is an infimum over positive dwell times and need not be attained. In Section 6 the comparison requires λ ≥ 0. The shear bound in Section 4 uses 0 ≤ w ≤ 2 sinh t. In Section 3, after preparation from zero, finitely many rounds approach the gain. Endless repetition costs infinite energy. The first curve has value 1 at zero. Both main theorems stand.
- **[OAMD-2026-0032](research/OAMD-2026-0032/), version 6.** In Section 4.6 the two brackets apply only when the terms lie in opposite groups, as in Lemma 5(3). A binomial within one group already belongs to its ideal. In Section 4.7 a pure power of the first variable has nothing to exchange. It is already the target. The fibre at zero has one element. In the other degrees under discussion, a factorization missing the first variable has at least two factors. Exchange one and keep the other. Theorem B stands. Lemma 4 uses a nonnegative common multiple. Both the split into two nonempty groups and the four conditions in Section 1 require at least two generators. Issue #45835 gives the triple test for finite sets of positive integers. Its gluing statement assumes a minimal generating set of at least two elements with gcd one. Theorem 2 here allows other sets too. The issue opened on 19 December 2026. We could not establish when the corrected proof appeared. Freeness in every ordering already appears in García-Sánchez and Herrera-Poyatos, arXiv:1804.00885v2, Theorem 7.12(c). The next paragraph gives an example that is free in every ordering but is not Betti divisible. In Section 1 normalize binomials to differences of monomials, up to sign. In Lemma 5(1) choose a block on which the two exponents differ before using primitivity. In the fibre argument, collapse consecutive repetitions and erase loops in the projected sequence to obtain a path. For the equality of the universal Gröbner basis and the circuits, use the proof in Section 4.6. The short argument in Section 6 skips the justification of proportionality.
- **[OAMD-2026-0034](research/OAMD-2026-0034/), version 5.** The general definitions in Sections 1 and 8 use suprema and infima. An infimum need not be attained. The pair in Theorem 1 does attain the stated value in the complex plane with the ℓₚ norm. In the theorem table, the reversal for 1 ≤ p ≤ 2 applies to the Jensen, exchange and Minkowski inequalities. The elementary bound on twice the product of two moduli by the sum of their squares keeps its direction.
- **[OAMD-2026-0035](research/OAMD-2026-0035/), version 3.** In tests/search.cpp the program scores the starting hypergraph of each restart without testing it for a cycle. It checks for a cycle when an accepted change meets the degree condition. In Section 7 and the search log, the probability of choosing an edge of size two refers to drawing a fresh edge. A move that replaces one vertex keeps the edge size. The reported search was not exhaustive. Neither theorem depends on it.
- **[OAMD-2026-0037](research/OAMD-2026-0037/), version 6.** Section 3 overstates the rescaling rule. Rescaling a p-singular set preserves its size and the pair condition. With an arbitrary set, proportional matrices can merge, so the reverse implication can fail. In the tests for fields of size 3 and 5, the numbers multiplied by D are 18 of 27 and 100 of 125. The proofs use the valid direction. In the field with two elements, 1 is the only nonzero scalar. In matrix dimension two over a field of odd order q, the bound of q in Theorem 3 already follows from Adriaensen and De Boeck, arXiv:2402.05055v2, Proposition 4.20 and its proof. This bound alone does not classify the largest families. The repository snapshot dated 4 December establishes the counterexample by Javiops, but does not establish the first publication date.
- **[OAMD-2026-0038](research/OAMD-2026-0038/), version 3.** In Section 6, Step 3, enlarge the space to dimension at least three if needed before choosing a unit vector perpendicular to the first two. In Step 4 the claim that a graph without a K4 minor has a vertex of degree at most two requires a nonempty graph. The empty graph has the empty order. Delete an isolated vertex directly. In Section 9, Audit.lean uses the partial 2-tree theorem from Main.lean without restating it. The classifications are unchanged. The last sentence of the PDF understates Lean coverage. Section 9 gives a summary. Lean also checks the first inclusion in (1) for every finite simple graph. Study 0081, Theorem 1, answers the question left open in Section 11. On the complete graph with five vertices, one zero overlap and nine overlaps of one half are possible for quantum states but impossible for pure states. The cycle criterion in Section 10 is given by Corollary 2.1 of [13]. It credits Barrett, Johnson and Tarazaga. Both [13] and [14] list a 1996 memoir under those names. These sources do not identify the 1993 article listed as [11].
- **[OAMD-2026-0039](research/OAMD-2026-0039/), version 6.** Section 7 says the key lemma holds for every tournament. It requires at least three candidates, as in Section 4 and in Lean. The rank t must be at most the number of voters. The cost factors on the page about earlier work compare the start of a majority path with its endpoint. For comparison with the optimum the path must end at an optimum. The theorem is unchanged. In Step 2 the numbers 1, 3, 7 and 5 are factors in cost bounds. Kempe gave the path bound for total distance in Corollary 4.3 of arXiv:1911.07162v3. The reported computations through nine candidates concern odd counts in the preprint of Frank and Lederer.
- **[OAMD-2026-0042](research/OAMD-2026-0042/), version 3.** The credit for the symmetric power means goes too far. The October survey by Bourin and Zhang discusses them. Zhang had already displayed the same formula in April, in Question 1.29 of arXiv:2602.01463v3, citing a question of Bourin and Lee. This earlier use does not determine the best coefficient in the sector. The PDF summary overlooks angle zero. There the earlier coefficient equals 1 and is optimal, as the scalar matrix [1] shows. The Lean proof assumes an angle strictly between zero and 90 degrees. The strict improvement in Section 9 also requires a positive angle. In Step 3 the two weak inequalities on the imaginary part characterize the sector condition only with the additional requirement that the real part be positive definite. In Section 2 the uncertainty about shorter sums concerns the sharp factor for one summand in inequality (3). The number of matrices used in Step 7 is sufficient and was not proved minimal.
- **[OAMD-2026-0043](research/OAMD-2026-0043/), version 4.** The measuring vectors form the Parseval frame. Each reading is a scalar. Multiply each reading by its vector and add to recover the signal before losses. In the Lean audit comments, distinguish error length from the sum of squared lost readings. With the standard basis in the plane, losing the first reading of (3/5, 4/5) gives error length 3/5 and lost sum of squares 9/25. Their maxima over unit signals agree for each burst. The formal inequalities use sums of squares. In the version 3 history, divide each of the three copies of each basis vector by √3, as in Section 12. In Section 8 use real zero-sum vectors for the distance identity. The real symmetric matrix G admits a real minimizing unit vector. In Section 12 the bound from Theorem 2 assumes 1 ≤ b < min(k,d). Kalra’s Section 6 recalls optimality for two arbitrary erasures. Our comparison concerns optimization for bursts. Singh’s Theorem 2.3.7 concerns an upper bound on mean-square error. For fixed burst length L and n = 2L + 1, the replacement in Theorem 2.3.3 preserves the length distribution, so the bound is exact. The placement comparison in reference 8 concerns systematic data positions in a quantized Fourier code. At fixed quantization noise variance, equation (21) gives the same mean-square reconstruction error for every placement. The theorem statements stand. In n = kL + b, Section 2 takes k, L and b to be positive integers. For equal-norm Parseval frames, Theorems 1 and 2 assume 1 ≤ b < min(k,d) and give E > 1/k. This can fail for nonintegral k. In the plane use (e₁, e₂, e₁, e₂, e₁, e₂), dividing every standard basis vector by √3. For L = 2 every cyclic burst has error operator I/3, so E = 1/3 < 1/k for k = 5/2 and b = 1. In Lean, the bound in one_step includes twice the square root of the slack at i + 1 on (z,z) inside the parentheses. The bounds in dimension_free, planar_floor and one_extra assume d ≥ 2. The first two take an integer r with 2 ≤ r ≤ n/2 and rL ≡ ±1 modulo n. In one_extra, n = kL + 1 with k,L ≥ 2. The error bound assumes that the receiver replaces lost readings by zeros, multiplies each reading by its measuring vector and adds the products with weight 1. In the seven-vector example in Section 2, keep the measurements and zero replacement unchanged. Give the seven products fixed weights 3/4, 1, 1, 3/2, 1, 1, 3/4 in the original list order, even when some products are zero. The weighted sum recovers every signal before losses. For each nonzero signal, divide the error length by the signal length. The maximum of this ratio over all such signals and all cyclic bursts of three is 1/2 with these weights and greater than 1/2 with the original weights.
- **[OAMD-2026-0045](research/OAMD-2026-0045/), version 4.** The method needs a bounded region and a point satisfying every inequality strictly. Section 1 gives both conditions. In Section 7 and the Lean guide, the second derivative along a line is the squared Hessian norm of its direction. The guarantee uses the correct squared radius. The Lean proof constructs a planar example inside the proof of the upper bound. Attainment in the plane is not a separate theorem in this version. Only the full figure has the scale showing 14.95% of the way from the worst value to the best. The thumbnail shows the search and its endpoint without that scale. For 16 and 17 constraints, numerical tests suggest that the matrix condition in Section 5, Step 1 fails at the minimiser of φₘ. They do not rule out attainment of the lower bound. We do not know the exact guarantee for 16 or more constraints. In Section 6 the second constraint determines the feasible segment on s = 0. Use the objective calculation of Section 5, Step 4 with M² = Y + w². In Step 5 stop at M²/((1+w)(m²+w)). The planar examples with two constraints agree after a change of coordinates and a positive affine change of objective. A separate session rederived the claims before the first edition.
- **[OAMD-2026-0046](research/OAMD-2026-0046/), version 3.** The rank test in Section 3 assumes a nonempty open set. In the cube example the function of V₁ must be continuous and cover the interval. Section 9 uses the accumulation interval for nonperiodic sequences. Linero Bas and Nieves Roldán already gave the four return formulas in 2021, on page 27 of reference [6]. They credit David Callan among the solvers of Golomb’s problem. The theorem stands. In Section 2 the three formulas with x−w greater than z apply on the open cell 0 < z < y < w < x. The rotation rule describes selected returns to the closed segment. Other visits can occur in between. In particular, the upper endpoint goes to the lower endpoint after eleven steps by Section 6, relation 4. This changes y by zero modulo w−z. The last sentence of the PDF understates Lean coverage. Section 8 gives a summary. Lean also checks the result about two periods with irrational ratio. The thumbnail has 23 terms and the full plot has 44. While the window moves, the text below can still report an earlier level or triple. Pause to refresh the report. For the start (9, 10, 4, 0), the first two 12-term windows have levels 7 and 9. For a start (x, y, z, w), the three quantities are independent on each of the two open regions where x > w > y > z > 0 and either z > x − w or z < x − w. On every nonempty open subset of either region, their joint values contain an open ball in three dimensions. In framework version 0.1.3, recheck rejects the apostrophe in a theorem name in study 0046 version 3. It reports a validation error before Lean checks the proof. That error alone gives no verdict on the proof. Keep the original files unchanged.
- **[OAMD-2026-0047](research/OAMD-2026-0047/), version 4.** The summaries assume independent uniform draws with replacement, as in Section 1. Without replacement, the four-vertex cycle has smaller variance than the four-vertex path. The entry for Lemma 4 in the Lean guide needs at least three points, success of the full set and failure of every singleton, as well as an upward closed family and at least one bad pair. In the comment on Theorem 3 in Audit.lean, twice the number of unordered bad pairs is the count on the right. The left side is twice the number of vertices. The theorem stands. The last sentence of the PDF understates Lean coverage. Section 11 gives a summary. Lean also checks that a connected finite simple graph with every degree equal to two is a cycle. For connected simple undirected graphs on n ≥ 4 vertices, stop when distances to the drawn landmarks distinguish all vertices. The unique minimiser of the variance is the path for n = 4, 6, 8 or 10 and the cycle for every other n ≥ 4. The thumbnail shows an eight-vertex path and a nine-vertex cycle. Only the full figure charts the variances.
- **[OAMD-2026-0048](research/OAMD-2026-0048/), version 5.** In Section 6 take x and every intermediate root to be nonnegative, as in Snellman’s Theorem 15 and its proof. With one four-set of four colours, both 1 and −1 give the same fourth and second powers. Only 1 agrees with the intervening cube root. In Section 5 the vertex factors in Theorem B are positive on W and may be set to zero outside W. The equality classifications stand. The last sentence of the PDF understates Lean coverage. Section 7 gives a summary. Lean also checks the sum of the vertex contributions in Step 1. The thumbnail shows two tetrahedra. Only the full figure has five tetrahedra and the bars comparing the sums of triangle products. For k = 2, the bound with the loss term is an identity when S > 0. In the shorter proof of Theorem A, the use of Snellman’s Lemma 5 in Step 3 still needs the induction in Step 4. The independent checker found the stronger loss term in Section 10. A later reviewer outside the original three wrote that passage. The literature reviewer supplied the entropy argument in Section 5 and the mathematics reviewer wrote two sentences about the tests in Section 8.
- **[OAMD-2026-0049](research/OAMD-2026-0049/), version 3.** Section 1 and the explainer need an even degree of at least four for the limit of three distinct values at a critical point. The same restriction applies when ruling out minima with a repeated middle value. In degree two every unit list with sum zero is a minimum. Dividing the entries of (−2, −1, 0, 1, 2) by √10 gives an example with five distinct values. The sharp bound already assumes degree at least six. Eriksson treated symmetric points, including the case of three variables. For even degrees from four on, Zixuan He announced the saddle property for three-value critical points with one middle entry in at least four variables, and the minimum for odd numbers of variables from three on. The Lean guide omits σ > 0 in Steps 5 to 8. The strict comparison of the outer magnitudes also requires B ≤ 2k − 2. The cubic sign in Step 8 assumes degree at least eight and the same multiplicity bound. The three theorems stand.
- **[OAMD-2026-0050](research/OAMD-2026-0050/), version 5.** In the example a resting reaction adds nothing to the load because its delay is zero. Zero strength at the present time alone is insufficient. The load counts past strength over the delay. For four or more reactions with strengths adding to one, the Lean stability proof in this version assumes the load bound at all times. The extension to an eventual bound has a written proof. If all strengths vanish identically, each solution keeps its starting value, which can itself be zero. A nonzero constant rules out uniform decay. In Section 5 use the first strength equal to one, the others zero and no delay at nonpositive new times, just as on the exceptional set E. Replace negative look-back times by zero before applying F. Use the equality of the two loads only when F(t) is positive and outside E and all original look-back times are nonnegative. For delays bounded by D, the last condition holds from time D onward. In Chudinov’s Example 3.5 a nonzero initial value keeps its sign. His Example 4.1 already gives the one-term cycle and multiplier used in the first construction of Section 8. Here the parameters give growth and the delayed phase is split among several terms when there are more than two reactions. “Do not fade out” means there are fixed positive numbers w and α such that the combined strength has integral at least α over every time window of length w from time zero onwards. Recurring high peaks alone do not suffice. In Section 6 use the integrated equation for the comparison function X. Its left and right derivatives at M are 0 and −1. The final sentence should describe Section 10 as a summary. Lean also checks that the class of equations is nonempty. Section 7 uses a closed interval. A delayed time can equal its first endpoint, s+2D+W. A bounded history need not attain its supremum in absolute value. Use the running supremum. Over half a unit of normalised time, integrating the equation shows it can at most double. The later maximum exists by continuity on a closed, bounded interval. The decay estimate stands. In Section 10 the Lean definition of a solution requires an integral identity. Mathlib assigns zero to the integral of a nonintegrable function. For the normalised equations here, the history bound in the stability statement and continuity from the start ensure integrability on each finite solution interval. The example solutions are continuous on the whole line. Measurability alone would not suffice for the history.
- **[OAMD-2026-0052](research/OAMD-2026-0052/), version 5.** The last sentence of the PDF understates Lean coverage. Section 10 gives a summary. Audit.lean also checks that each vertex of the cycle has exactly two distinct neighbours.
- **[OAMD-2026-0053](research/OAMD-2026-0053/), version 5.** The credit for the symmetric power means goes too far. The October survey by Bourin and Zhang discusses them. Zhang had already displayed the same formula in April, in Question 1.29 of arXiv:2602.01463v3, citing a question of Bourin and Lee. This earlier use does not determine the best coefficient in the sector. For finite orders above one other than two, and angles strictly between zero and 90 degrees, the search found no answer for the best block coefficient. It cannot establish that no answer exists.
- **[OAMD-2026-0054](research/OAMD-2026-0054/), version 5.** For the expression on the left of (Q), the bound in the summary is twice the product of the other two distances. Section 1 needs qualifications. For Euclidean data with finite second moment, the mean uniquely minimises expected squared distance. In a general metric space a minimiser may be absent or there may be several. A loss that grows more slowly can reduce sensitivity to outliers, but does not always do so. In Section 6 the program prints the worked power value using ordinary floating point. Only 8,777 of the 30,000 random trials are in the strict case of Step 4. The displayed values and both theorems stand.
- **[OAMD-2026-0056](research/OAMD-2026-0056/), version 4.** Section 8 wrongly says that reference [8] improves the norm bound under an extra assumption. In the preprint we cited, the estimate in Theorem D fails even for the identity map. We withdraw that comparison. In Section 2, partial isometries with orthogonal ranges can give singular matrices. The inverse formulas here use ordinary inverses where they exist. Both inverses exist in the examples of Theorem 3. The three theorems and the sharp constants stand.
- **[OAMD-2026-0059](research/OAMD-2026-0059/), version 3.** The last sentence of the PDF understates Lean coverage. Section 10 gives a summary. Lean also checks the identity behind Section 4 that pairs subsets with their complements in a sum.
- **[OAMD-2026-0061](research/OAMD-2026-0061/), version 3.** In Section 4, z minimises the objective f. The auxiliary function h decreases without bound on the right. At κ = 9 + 4√5 the slopes on both sides of R agree, so only two of the three cycle points in Section 9 are kinks of the derivative. In Section 5, A is about 1.1479. Its decimal expansion begins 1.147896. This factor describes one positive subsequence every four steps. The comparison in Section 7 with growing runs excludes the zero run. All three theorems stand. Theorem 3 was already known even at κ = 9 + 4√5. For arbitrary starting pairs this follows from Theorem 2.2 and the end of Appendix C.5 of Pasechnyuk-Vilensky and Takáč, arXiv:2610.09912v2. In Section 7 the three-step construction was an earlier draft. The first published version already uses the four-step return. For a positive start in the earlier construction the signs repeat every three steps, but the values need not repeat. Section 8 summarises the Lean checks. Lean also verifies that the quadratic μx²/2 belongs to the function class. The distant-start claim and the bar in the figure concern starts at rest. Section 3 tests starts from −240 to 240 in steps of 0.02. Exactly the grid points from −80.56 through 15.16 inclusive give convergence to the minimiser. Runs from the rounded labels −80.6 and 15.2 both fail to converge. The figure and test output say that some runs reach the minimiser. No grid run ever lands exactly on it. The calculation gives no verdict between grid points. The arrows show the cycle itself.
- **[OAMD-2026-0062](research/OAMD-2026-0062/), version 4.** The earlier-work summary needs the assumptions of Theorem 1. The bound r ≤ 2s applies to positive r for which the method with s stages is SSP in the matrix sense of Section 1. Each row of U and V sums to one and the external starting values have the expansion in Section 1. For the example in Section 8 use the corrected coefficient in [9, Section 4.3]. As printed in [11, (6.34)], the derivative at zero is 1 − 2⁻⁵⁴. In Section 9 the universal step guarantee in [3, Lemma 1] assumes HS-irreducibility. The matrix bound itself needs no such assumption. The optimum in [10, Theorem 5.2] assumes at least two stages. Table 5.2 of [11] gives rounded coefficients. The main bound stands. The two examples in Section 2 and the Runge–Kutta reduction in Section 8 came from reviews before the first edition. The matrix SSP test guarantees a step size for a convex measure of size under the forward Euler assumption. A particular equation can allow larger steps. A single implicit midpoint stage can give second order. For accuracy use the local solution whose stages tend to the initial value as the step tends to zero. In version 4 Lean proves the matrix bound assuming the two order equations. The audit defines the tests separately. Its opening comment overlooks the use of midA from Main to construct the example attaining equality. Only the full chart shows the squares for explicit Runge–Kutta methods.
- **[OAMD-2026-0065](research/OAMD-2026-0065/), version 4.** Sections 7 and 11 overstate what the tournament lemma proves. With six candidates equality can hold in that lemma. The strict improvement for even numbers of candidates from four on uses the individual rankings. In Section 4 the cost bound needs a path to the comparison candidate. Without a path it gives no bound, even at zero median cost. The interval in the comparison table applies to even numbers from four on. For two candidates the best factor is 3. For twelve the outlined bar gives only an upper bound on the gain. The theorem stands. In Section 7.2, Step A, the written argument gives one lottery for all ranking profiles compatible with a fixed tournament that is not strongly connected. In that case Lean fixes the bound first and proves that each profile admits a lottery before the distances are chosen. The proof guide overstates what Lean proves about choosing one lottery across profiles. A walk can revisit a vertex. For six candidates Lean checks a decision tree. The count of 55 nonexceptional tournaments up to renaming is a separate claim in Section 6. A voter and a candidate may share a location. The small picture shows just the four candidates and their majority votes. Only the full picture has a chart. In this version, the values for eight and ten candidates in Section 8 rely on computer searches outside Lean. The proposition in Section 9 has a written proof. For version 1, the earlier-work reviewer contributed related work and the Section 11 consequence for total distance. The mathematics reviewer confirmed that consequence and supplied a summary sentence and a test for negative weights.
- **[OAMD-2026-0066](research/OAMD-2026-0066/), version 5.** In Section 4 a sum of parallel segments is a degenerate polygon. Its perimeter counts the length twice. The comparison bounds in the test output apply from dimension two. In dimension one the quotient is always one. Section 7 summarises the Lean checks. Lean also verifies the integral of a shifted sine and cosine combination on any interval. Li, Zhao and Li asked in Remark 7.9 whether their proposed value is exact for the lower constant in two dimensions for 1 ≤ p < 2. This includes p = 1. The question for arbitrary dimension does not appear among the four problems in their Section 11. Study OAMD-2026-0034 treats finite p ≥ 1 in two dimensions. For the energy comparison, Linhart had already evaluated the integral of the product of two absolute cosines on pages 59–60.
- **[OAMD-2026-0067](research/OAMD-2026-0067/), version 5.** The earlier-work summary overstates equality. In Section 7 every splitting of the six vectors gives at least two in formula (1). A split into two and four gives two, while a split into one and five gives φ + 2. The improvement in the Lean guide assumes a positive lower Lipschitz bound. The definition of optimality in the audit requires a finite condition number. The three theorems stand. The summary omits a condition of the conjecture in Section 1. In real dimension d it assumes at least 2d − 1 measurements. The planar theorem assumes at least three. The optimal six vectors in three dimensions have equal positive length, one on each line through opposite vertices of a regular icosahedron. In Section 10 the planar theorem rules out non-tight optimizers. Different tight frames can tie, for example with nine measurements. For eight planar measurements Xu, Xu and Zhang report one frame class in the first version of [1], Remark 1.6 and Table 1. The table in version 3 omits eight. We have not checked uniqueness of the octagon in the original geometry papers. In Section 10, for each tight frame of five equal-length vectors in three dimensions, the worst condition number after two rows are deleted equals that frame’s phase retrieval condition number. Both are infinite if a remaining triple is singular. The minimum over frames is (5 + √5)/2. The Lean guide should specify that proj_data uses (5) for Ax formed from the two chosen columns of P. In Sections 7 and 8 the test vector z must be zero outside the two named positions. The implication in Section 8 is false without that condition. For the five vectors exactly as displayed in Theorem 3, z = (1, 1, 1, 1, 1) has ones at j and j + 1, yet Qz = 0. With only the two specified entries nonzero, the equalities hold and the proofs go through. The two-row tests in Section 11 give lower bounds on the condition number. Checking that the six vectors attain the bound also uses the splits into two triples. The planar improvement argument in the website guide needs a finite condition number. Two horizontal measuring vectors and one vertical give identical records for (1, 1) and (1, −1), even after rescaling each vector. When finite, the condition number is the largest record distance divided by the smallest over all pairs of signals one unit apart up to sign. Doubling every measuring vector preserves this ratio and halves the greatest possible signal distance per unit of record distance. Lean’s IsTight and Audit.Tight allow a zero constant. For a system satisfying the tightness identity in positive dimension, a positive lower bound on record distance for all such pairs forces the constant to be positive.
- **[OAMD-2026-0069](research/OAMD-2026-0069/), version 4.** The earlier-work summary gives the wrong range for the formula in Theorem 1. The theorem states a strict improvement for 0 < t ≤ 1/20. At t = 1/10 that formula already exceeds the random-order factor. The improvement through 1/9 in Section 4 uses a different formula, dividing the cubic term of the exponent by three. At the zero vector the Lean definition RR gives 1 and Section 2 sets R to 0. The two formal comparisons use positive entries and both stand. The question concerns the random-order rule. It remains open whether a single rule can match or beat it on every row and beat it on at least one. The curves run from t = 0.004 to 0.05. The lower two approach 1 as t tends to zero. “New rule” refers to the construction in Theorem 1, with a different rule for each t. The study leaves novelty open. For Theorem 2, Lean checks the comparison on a row of two positive entries. The argument for extra zeros is written. Lean does not check the square-root formula.
- **[OAMD-2026-0071](research/OAMD-2026-0071/), version 5.** The ordering argument of O’Neill and Verstraëte also gives (4) in Section 4. For a fixed first index, the disjoint events all put every point of P before every point of R. The probability of that order bounds their sum. Lemma 5 of arXiv:1812.00537v2 skips the reversed pairs (1,2) and (2,1). They require opposite orders of two full points, one with first index 1 and last index 2, the other with those indices interchanged. The bound and the equality cases stand. In “Why it is true” the guide skips the grouping used in Section 4. For the collections described in the guide, let t ≥ 2 and let the numbers of places and symbols each be at least t. Divide the places in any way into t ordered nonempty groups. Read “place” in the proof sketch as one such group. A card shows a symbol in a group exactly when it shows it in every place of that group. For the two sets of cards in the sketch, use only cards showing at least one symbol in each group. None can show the same symbol in the first and last groups. The original places can repeat a symbol. For t = 3 take all four-letter words using each of 1, 2 and 3 at least once. The card 1231 has 1 at both ends. For t = 2 there is no middle group, even with more than two places, and the total can reach 1. The bound of one half and the description of equality apply for t ≥ 3. The text alternative for the small picture describes the full figure. Only the full figure shows the numbers on the cards and the scale of sums. The small picture shows six cards with three dots each. The first two cards highlight the top dot, the third the middle dot and the fourth the bottom dot. The last two cards have no highlighted dot.
- **[OAMD-2026-0072](research/OAMD-2026-0072/), version 4.** Section 7 summarises the Lean checks. The final sentence of the PDF overlooks a separate result. Lean checks that both formulas H(p,q) and k(q) give one at p = q = 2. In Section 1 the general circular constants are a supremum and an infimum over nonzero pairs in a nonzero space. They need not be attained. Both extrema considered in the plane in Theorem 1 are attained in their stated ranges. In the figure description for p = 4 the blue curve rises slightly as q increases.
- **[OAMD-2026-0074](research/OAMD-2026-0074/), version 4.** In the table of earlier work, the bounds 13/30 and 17/30 require at least two vertices. With just one vertex the first player always wins. The proof gives the condition. The earlier Lean proof in [3] uses the exact value 13/25 for the tree with legs of lengths 2, 1 and 1. This is the five-vertex double star D(1,2) in Proposition 3. For a leaf target on a tree with at least two vertices, Boppana and Lewis had already observed equality in the fixed-target bound. Section 9 gives Boppana and Lewis too much credit for the origin of the game. The star and path values and Conjecture 5.3 are theirs. Boppana and Lewis credit Onak and Parys for the search model, Stephen Merriman for the initial problem and Simon Rubinstein-Salzedo for the tree version and the question about random play.
- **[OAMD-2026-0075](research/OAMD-2026-0075/), version 4.** Section 6 summarises the Lean checks. The last sentence of the PDF overlooks a separate bound. Lean also proves M(r) ≥ 1 for every real r when the first vector has norm one. The earlier-work table should require at least two nonzero complex Hilbert summands in the Jarosz comparison. With one summand the complex line gives 2 and 0, while the complex Hilbert plane gives √2 for both constants. Step 1 uses the inequality in formula (2) for one functional. The link for Tonge leads to the 1985 report. The journal citation is for 1986. Use the same two unit vectors as centre and direction at both radii. Write M(r) for the farthest distance from the origin at radius r. The graph shows the largest value of (1 + r)M(1)/M(r) over such pairs. For two nonzero complex Hilbert spaces with the component lengths added, the peak is about 2.0998 at radius about 0.39.
- **[OAMD-2026-0076](research/OAMD-2026-0076/), version 4.** The final sentence of the PDF and the opening of the Lean guide understate the checks. Lean also proves the kernel bound for any complex matrix with the graph’s off-diagonal pattern and verifies the value six in Section 3 for both the triangle and three isolated points. Section 5 uses a positive integer power k smaller than the path length in vertices. In Section 10 the counting and pathwidth arguments give the zero forcing formula for boxes. They do not construct a real symmetric matrix attaining that nullity. Section 8 supplies the construction under the assumptions of Theorem 2. In Sections 2 and 12 the grid result in [3] requires at least two vertices. On a one-vertex grid the only vertex must start black for every positive power. In Section 10 take the maximum to be zero if no nonempty layer is within reach. In the study page’s short explanation and figure caption, take the reach k to be a positive integer smaller than the number ℓ of copies. For boxes, Theorem 2 assumes more copies than the greatest distance within one copy. This can save copies compared with Theorem 1. For a line of n points the greatest distance is n − 1, so Theorem 2 still requires at least n copies. Budnitz proved the formula for two rows when 1 ≤ k < ℓ and for three rows when 2 ≤ k < ℓ. The reference to [3] for lines assumes at least two points in the whole stack. To fill a point in the next layer, use its twin exactly k layers behind it. The weighted sum at each point can include its own number and must give nonzero weight to each other point within reach. To build the auxiliary matrix for one copy, Lemma 2 in Section 6 starts with distinct ℓ-th roots of unity on the diagonal. The inverse function theorem lets the proof add small nonzero entries on the edges and adjust the diagonal to keep those eigenvalues. Section 2 discusses k ≥ ℓ but gives no general formula in that range. The thumbnail file specifies five copies, although its alternative text says six. The full figure uses six.
- **[OAMD-2026-0077](research/OAMD-2026-0077/), version 4.** In Section 4.2 choose an integer H. For H = 5/2 the two distances in Section 4.4 sum to 7 instead of 6. Taking arbitrarily large integers suffices. Distinct labels may share a point in the metric representation. Lean checks that both costs allow exactly the same guarantees. Existence of a least guarantee for one or two candidates and for multiples of four greater than four uses the written compactness argument. Section 7 is a summary. Lean also gives a lower bound of 5/2 for two candidates. Sections 4.3 and 4.4 adapt earlier constructions. On a directed triangle with layers 0, 1 and 2 the distances for voters outside the main groups are 5 and 6 respectively, compared with 7 in [5] and 3 in [1]. Lean obtains the result of [5, Section 9] via the general median criterion. With two candidates the layer 3 assigned by pl is a lower bound. The loser has no path to the winner. The tests for Sections 5.3 and 5.4 cover 3 to 22 candidates excluding multiples of four. The Section 5.1 guarantee in the theorem guide requires m ≥ 3. With two candidates the path condition forces all probability onto the winner, giving path cost 3 against the loser. The strict improvement in Section 6 is for positive multiples of four. Without a path, dst defaults to 0 and gain to 3. Neither default gives a cost bound. The formal solution requires every candidate of positive probability to reach every target. The comparison using S assumes Reach in a tournament. The unreachable layer in tsol_of_layers is L plus one plus the sum of distances to the target with that default. In layer_metric, for each candidate a voter in the smallest majority must rank every lower layer ahead of that candidate. The base voter supplies these witnesses. The two special rankings move the pair only for near arrows. The layer gap uses inequality (1). In Section 4.4, M is an upper bound that need not be attained if E is empty.
- **[OAMD-2026-0078](research/OAMD-2026-0078/), version 4.** The strict inequality of James in the summary of earlier work requires a nonzero vector z. At z = 0 and k = 0 both sides are zero. In Section 1 the Euclidean bisector is a line for nonzero x. In Section 4 the value one uses a Euclidean bisector direction. The line in the example itself has Euclidean distance 5/√41 from the origin. In Corollary 3 the strict comparison between the linear and profile bounds in the Lean comment requires positive total weight. The comparison with Dunkl–Williams requires both weights positive.
- **[OAMD-2026-0079](research/OAMD-2026-0079/), version 4.** The formula assumes Euclidean distance as in Section 1. The short summaries omit this condition. On the unit square with the maximum norm, the two coordinate losses allow regret 2 in two rounds, above the formula. The page on earlier work wrongly says that a game without ties can reach the worst regret. With at least two rounds and positive M and D, such games can come arbitrarily close. Exact equality requires a tie between the last leader and the best fixed point on all preceding losses combined. The claim that n rounds need n dimensions also requires positive M and D. If either is zero, the regret is zero, and for D equal to zero the construction uses a single point. In Section 3, 1.866025 is a rounded value. The formula for the worst regret and the guarantee in part 3 stand. Section 1 bounds excess loss over a fixed choice. Its comparison with projected gradient descent assumes a projection exists. The search program uses S as an upper bound for the loss at zero and leaves the diagonal values free, contrary to its comment. The scatter bound in Step 3 also follows from the variance theorem of Lim and McCann, arXiv:2001.11851v1, Theorem 1.10. For linear losses the strict comparisons in Appendix C of Sinha, arXiv:2609.38375v1, also give approximation with unique leaders. Projecting gradients onto the span of the points after translating the start to zero keeps the dimension at most the number of rounds. The search found no paper asking for the exact formula. It cannot rule out such a paper. The quantity updated in Step 3 is the sum of squared distances from the mean. In the two-round test, match the vertices and subtract the loss at the comparator in each round to obtain the losses of Section 3. The regret is unchanged.
- **[OAMD-2026-0080](research/OAMD-2026-0080/), version 5.** In Sections 1 and 8 take the cutoff to be a positive member of the interval. In the power mean comparison, choose the cutoff, exponent and constant before the lists. For the inverse in Section 8, use inputs in the image of the normalized generator. If that image omits zero, the value at zero is by continuous extension. In Section 9 the two ratios describe growth. For exact examples, take an integer m ≥ 2 and start with x = 1/m². Follow it by x²/2, x²/4, x²/8 and so on. The input sums to x + x². In the first example the first m prefix means all equal x, and in the second the first m⁴ all equal x. Dividing those partial sums by the total input gives m/(1+x) and m⁴/(1+x), respectively. Both ratios grow without bound. The main results are unchanged.
- **[OAMD-2026-0081](research/OAMD-2026-0081/), version 5.** Some Lean comments misdescribe the sets of overlaps in Theorem 2. Q(G) consists of real edge lists realised by density matrices of a common finite size. Its pure subset uses projectors onto unit vectors. The boundary is that of Q(G) in the space of real edge lists. For a graph with five pairwise adjacent vertices, the list constructed in the proof is also on the boundary of Q(G) relative to the unit cube. For a vector v, the product of v with its conjugate transpose is a rank-one orthogonal projector only when v has norm one. In the Gram decomposition zero columns may give zero terms. The lemma no_three assumes three complex numbers of modulus one half. This clarification changes no formal statement. The independent reader received the four claims and a pointer to the relevant convexity theorem, consulted the cited thesis and saw no proof by the authors. This was before version 1. For version 5 the mathematics and literature reviewers checked changes without repeating their full original reviews. A referee proposed the credits for earlier work added in version 2. Another reader supplied the wording about the numerical fit in version 3.
- **[OAMD-2026-0082](research/OAMD-2026-0082/), version 4.** In Section 2 the first extremal function belongs to the starlike class and the second to the convex class of the stated order. In Section 7 the Lean proof that equality in Hadamard’s upper bound forces a diagonal matrix assumes positive diagonal entries. The matrices used here have ones on the diagonal. The thumbnail shows the larger disk and its coordinate curves. Only the full figure compares four regions and marks their determinants on a scale. The page on AI systems omits some contributions to the text. The mathematics reviewer suggested the title ending “for matrices of every size”, distinct symbols for two measures in Step 7 and the explicit credit to Marx and Strohhäcker for Theorem 2(b) in Section 8. It also questioned the attribution of the starlike estimate in the table of earlier work. A separate referee corrected the summary about earlier cases. An AI reader of the written proof proposed stating the normalisation in the summary and showed how Step 3 extends the equality argument in Section 6 to convex functions of order zero. This reader also supplied the example with negative determinant for K(α) when α < 0 in Section 9 and suggested listing both Lean statements for Theorem 1 together.
- **[OAMD-2026-0083](research/OAMD-2026-0083/), version 5.** Section 9 gives Corollary 2 too much credit. Abbe, Li and Madiman asked for the smallest modulus. Their third example already gives the die in Section 3 after one more calculation. Reduce 0, 1, 2, 4, 5 and 9 modulo 4, then replace each residue x by 3 − x. The six faces are 1, 2, 2, 2, 3 and 3. Reducing their two integer examples also gives cases below 21, including 7 and 11 from the first and 16 through 20 from the second. The threshold of 4, the group classification and the integer bounds stand.
- **[OAMD-2026-0084](research/OAMD-2026-0084/), version 4.** In dimension two or higher a zonotope has varying width if at least one segment has positive length. If all lengths vanish the width is zero. When the number of segments is zero in the corollary both families are empty and both widths vanish. The rank argument in Step 7 and the weights in Section 5 require a nonempty regular family. Lean handles the empty case separately. The cube example uses the edges meeting at one vertex. Section 6 is a summary. Lean also proves the mean width formula in every positive dimension. The thumbnail shows the two width curves and the line marking their common mean. The square and rectangle themselves appear only in the full figure. The independent proof before version 1 covered equal total lengths with n ≥ d ≥ 2 and a regular reference family. It did not cover the empty family. The final version 4 reviews checked changes. The literature reviewer proposed the credit for the weighted Sidelnikov–Welch bound, reported the unread survey by Florian and gave the hexagon and cube example showing why the dimension must be fixed. A referee pointed out that Linhart’s proof already gives bound (a) for equal lengths and identifies when equality holds. The mathematics reviewer clarified that Linhart left two constants uncomputed and supplied the comparison conditions in the description of the Lean results. This reviewer also sent a proof that a uniform probability measure exists. The author reported having already written the proof in the study. Another reader proposed corrections to the summary and the statement of the cited theorem in Section 5, supplied the derivative calculation and used a square with an extra zero segment to explain why regularity depends on the chosen segments. That reader also supplied the correction to the opening comment in Audit.lean.
- **[OAMD-2026-0085](research/OAMD-2026-0085/), version 4.** Section 8 missed a construction by Sudakov and Vieira (arXiv:1610.07907v1, Section 4.2). For k congruent to 3 modulo 4, put n = 2k − 1. Given a Hadamard matrix of order 2k − 2, they construct n − 2 pairs of k-element sets on n points. Keep both sets from three pairs and one from each remaining pair. This gives n + 1 sets with exactly three odd pairs. The enlargement in our Section 4 gives infinitely many ground sizes for that k. Theorem B holds without the matrix assumption.
- **[OAMD-2026-0090](research/OAMD-2026-0090/), version 4.** Section 6 summarises the Lean checks. The last sentence of the PDF overlooks a further result. Lean also proves that every valid resolvent bound K for the two-dimensional system satisfies K ≥ 1. In Section 1, write z = x + iy with x positive. For a finite peak, the integral averages the exponential after multiplying it by the phase exp(−iyt). The positive weights x exp(−xt) integrate to one. The phase has modulus one, so the bound by the peak stands. The Kreiss constant is a supremum. Even for the negative identity matrix it need not be attained. The peak and Kreiss constant here use the Euclidean operator norm. The peak is defined over all nonnegative times, but finding it need not require tracking the whole trajectory. For example, if the Hermitian part is negative semidefinite, squared lengths never increase and the peak is one. The maximum peak in Theorem 1 is over all complex two by two matrices satisfying the resolvent bound. This includes matrices with purely imaginary eigenvalues. The ratio question concerns stable matrices. In the discussion of earlier work, Kaupp asks the question in Section 12.7, item 4. Proposition 12.1(a) and (b) give the peak for the triangular family with both diagonal entries −1. Part (e) gives the Kreiss constant and the limiting ratio. Apkarian and Noll’s observation about conservatism concerns the Kreiss constant in preliminary tests. The estimate in the short introduction is the Kreiss constant K. For a fixed two by two matrix with eigenvalues of strictly negative real part, the peak M of the continuous-time flow satisfies K ≤ M < 2K. For the stretched rotations with damping 1/h² in Step 6, K/M tends to one half as h grows. K is the supremum of the norms of the weighted averages. Only the full graph shows the extra curve of earlier examples. In the account of earlier work, fix a stable complex 2×2 matrix A. The number h in Theorem 3 is the maximum of ‖f(A)‖ over holomorphic maps from the open left half-plane into the closed unit disc. For A = −I this norm equals |f(−1)|. If the target is the open unit disc, the norm is strictly below one, but constant functions with values 1 − 1/n for n ≥ 2 approach one. With the closed disc as target, the constant function 1 attains the maximum. This is a different optimization from the supremum defining the Kreiss constant.
- **[OAMD-2026-0091](research/OAMD-2026-0091/), version 4.** At zero correlation the conjecture holds for every allowed distance. The failure below the threshold requires nonzero correlation. In Sections 6 and 8, the plan goes from the correlated law to the product. Each move in the stated order takes the coordinates weakly away from the line while staying on the same side. The inequalities and cost formula have the correct direction. Section 8 summarises the Lean results. Exchanging the variables preserves signed correlation. The four-point cycle still works for some smaller correlations, including 0.9 with equal variances. In Section 6 a lower set can have disconnected boundary. For the countable reduction, intersect the part on or above the line y = rx with any line x + y = c. Of two points on this line, the one farther right lies in the triangle generated by any point of the dense subset close enough to the other. At most one point per line is missed, so Fubini’s theorem gives area zero. The comparison of opposite correlations in Section 9 uses a positive parameter below one. The cycle test checks 380 cases below the threshold only. In Section 9, Theorem 6.4 of the Puccetti and Rüschendorf preprint treats centred bivariate Gaussian laws with invertible covariance matrices. A common rotation gives the symmetry in (6.3). The comparison with the product of the marginals applies after centring when both variances are positive and the absolute correlation is less than one. The lower bound attributed to Móri and Székely in Section 7 uses Manhattan distance, as specified in their Remark 3.2. The search screened eleven citing titles and selected texts. No resolution of Conjecture 1 was found in the passages read. Section 9 uses a conditional argument. Assume first that the vertical plan is optimal. Only then does equality in the dual bound extend by continuity to every move of this plan, forcing k ≤ r. In the Lean table, the theorem on the mean absolute value of a linear combination assumes a positive standard deviation. If both coefficients vanish, both sides are zero directly. The study page’s short explanation assumes a jointly normal pair with positive standard deviations and uses Manhattan distance. Keep both individual distributions fixed when removing dependence. For the vertical plan put the larger standard deviation on the horizontal axis. For equal spreads the lower bound of Móri and Székely is |1 − √(1 − ρ)|, including the outer absolute value. At ρ = −1/2 this gives about 0.225. The pair has mass near every point of the plane only for |ρ| < 1. At ρ = 1 or −1 the mass lies on a line and the conjectured value holds even for equal spreads. The absence of an explicit cheapest plan concerns the range where the conjecture fails for Manhattan distance. Lean checks when the conjecture holds for centred normal pairs with standard deviations r ≥ 1 and 1 and 0 < |ρ| < 1. The reduction, the cases 0 and ±1 and the upper bound in Theorem 2 are written arguments.
- **[OAMD-2026-0092](research/OAMD-2026-0092/), version 5.** In Section 3, uniqueness among symmetric doubly stochastic matrices is up to simultaneous permutation of rows and columns. Exchanging labels 1 and 3 changes the first diagonal entry from 0 to 4/9 and preserves the spectrum. Section 6 summarises the Lean results. Lean also proves that the complete multipartite graph with equal part sizes is determined by its spectrum for every positive number of parts and every positive part size. Conjecture 5.1 concerns the line segments on which the matrices would have to lie. It applies to symmetric doubly stochastic matrices with positive trace determined by their spectrum, where the comparison is with symmetric doubly stochastic matrices up to renaming the places. A walk can retain information about its start forever. In the left example the walker stays in its original pair. For a symmetric walk on at least two places, remove one copy of 1 from the eigenvalues and let r be the largest absolute value among the rest. For distinct initial probability distributions, r is the maximum ratio of their Euclidean distance after one step to their initial distance. The distribution tends to the uniform distribution from every starting place exactly when r < 1.
- **[OAMD-2026-0095](research/OAMD-2026-0095/), version 3.** In Section 7, minimum shadow degree at least n/2 implies the degree sum condition with additive constant zero. It need not imply the condition with a positive constant. In a balanced complete bipartite graph on at least four vertices, two vertices on the same side have degree sum exactly n. Construction 31 in Section 2 requires k to divide n. Section 9 credits the edge count too broadly. Lu and Wang [2] already used four triples on five vertices to exclude a Hamiltonian Berge cycle. Li, Lu and Luo [1] posed Question 30 and gave Construction 31. Theorem 3(a) follows directly from Theorem 2 and Section 6.1 of Gordon, Kuperberg and Patashnik [4] by adding one point to every line of a projective plane.
- **[OAMD-2026-0097](research/OAMD-2026-0097/), version 4.** In Section 10, redundant inequalities count even if the analytic centre stays fixed. For example, adding x ≤ 2 and −x ≤ 2 to the square given by |x| ≤ 1 and |y| ≤ 1 keeps the centre at the origin. The Hessian and the trust region radius change. In the table matching the proof to Lean and in the Audit file, the second derivative of the barrier along a line through the centre is the squared Hessian norm of the direction. For the original square with just four inequalities, along the first coordinate the second derivative is 2 and the norm is the square root of 2. The line lemma tests two points at distance M from −w. They need not be the endpoints of the feasible interval. In the Lean comments, (k + 1) / k gives the squared radius for k ≥ 1. The function cc gives the product of p and b in Section 5, and the triangle description uses the parameter assumptions of Theorem 2. Zhang and Xia [1] analysed the ellipsoid step for general m and proved a line search guarantee for two constraints. In Section 9, Remark 3.2 of [7] uses facet inequalities. Step 0 here also allows redundant inequalities. Theorem 2 of Fu, Luo and Ye [3] assumes a dilation greater than one and credits Ye. In dimension one the largest inscribed interval already covers the whole feasible interval. The objective and the calculation of the extrema in Section 5 adapt Section 5 of [2]. The comment above the line lemma in Main.lean omits conditions. The sum and sum of squares alone do not suffice. As in the formal statement, also require k ≥ 2, b > 0, 0 ≤ δ ≤ b and p − b = (k−1)δ. In Section 3 the objective is 2183 times the one in Section 5 at m = 4 and z = 22/63. This preserves the minimisers and the fraction of the possible drop. Both endpoints of the search segment minimise the objective on that segment. The blue point shows one choice. The guarantee assumes a bounded region with a point satisfying every inequality strictly, an exact analytic centre and exact minimisation at both steps. If the ellipsoid step returns the centre, keep it. For a constant objective every point is optimal and the fraction is undefined. The paper gives no running time guarantee for the exact method. The comparison with the older method uses our guarantee across all dimensions. In study 0045 the lower bound starts at two convex quadratic inequalities and is exact from two through fifteen. For the linear method here we found no exact guarantee after line search for three or more inequalities.
- **[OAMD-2026-0098](research/OAMD-2026-0098/), version 4.** The summary needs analytic functions F with positive real part on the unit disk and F(0) = 1. At zero the term zf″/f′ vanishes. The maximum in the Lean guide requires F to have no terms of degrees 1 through p − 1. Theorem B includes this condition. The fourth numerical test reports rounded endpoints of a search, not exact minima.
- **[OAMD-2026-0099](research/OAMD-2026-0099/), version 4.** For the ratio in Sections 1 and 5, use the supremum of welfare over outcomes. On a general metric space that value need not be attained. On the interval and in the six-agent examples it is attained. The ratio is infinite if expected welfare is zero on any instance or if no finite factor works uniformly. The bound of 10/9 is unchanged. The interval in the summary is [0, 1], with utility one minus the distance for a wanted facility and zero otherwise. The lower bound already holds for six agents, three wanting only the first facility and three wanting only the second. The 10/9 lower bound assumes the rule is strategyproof for position reports. In Section 3, start each of the four comparisons from the same six agents in instance I. Change the report of just one of the four agents at the ends to the midpoint, taking each in turn. Reflecting a single altered instance or swapping the facilities describes the positions and wishes but can put the wrong agent at the midpoint. The rule may treat agents differently. The summary and the version 2 history overstate what the 2024 conference abstract establishes. Fang and Liu reported the lower bound 1.043 for public wishes there. The exact fraction 24/23 appears in Theorem 3.6 of the accepted manuscript of the 2025 paper. Section 7 distinguishes the two sources. The alternative text for the picture leaves out how the resident is chosen. In this example, a resident at the left end expects a benefit of at most 1/4 under the rule. Only that resident’s reported address changes to the midpoint. If lying about an address never increases expected benefit, the expected total benefit for the new reports is at most 9/4, while the best possible total is 5/2. The full figure compares two street diagrams. The thumbnail uses one. In Section 6 the factor for a rule covering all population sizes must hold uniformly across sizes. The lower bound of 10/9 does not apply separately at every size. With one resident, choosing an approved facility at the reported home is strategyproof and attains the optimum. In Audit.lean a general deviation may change the position, the approvals or both, with at least one facility still approved. The final approval bounds use local definitions and Mathlib. Some intermediate statements use definitions from Main.lean. In the metric version of the six-agent argument, distances are at most one and there are two points a unit apart with a common midpoint at distance one half from each. The rule must resist lies about positions. In Section 7 and the earlier-work note, the comparison with a hypothetical bound of at least 10/9 concerns Theorem 1. Section 8 reports a separate, stronger computational bound of 1.1115 with four agents, each wanting just one facility. We have not read the journal correction. Section 7 and the account of earlier work describe an unsuccessful attempt to read the April 2026 correction. The publisher’s server returned HTTP 503 when the reviewer tried to read its rules for automated access. The reviewer therefore did not request the correction page there. Other records gave the title, authors, date and type of publication. They did not say what the correction changed. The comparison with 24/23 concerns published lower bounds found in December 2026 for all randomized strategyproof rules with public wishes in the two models that allow any location.
- **26 studies, the file `verification/reviews.md`.** The file verification/reviews.md begins with “Three separate AI sessions examined this study.” That counts only the three reviews which the file describes. More sessions examined the study, among them a fresh reader. [OAMD-2026-0007](research/OAMD-2026-0007/verification/reviews.md), [OAMD-2026-0008](research/OAMD-2026-0008/verification/reviews.md), [OAMD-2026-0015](research/OAMD-2026-0015/verification/reviews.md), [OAMD-2026-0019](research/OAMD-2026-0019/verification/reviews.md), [OAMD-2026-0021](research/OAMD-2026-0021/verification/reviews.md), [OAMD-2026-0022](research/OAMD-2026-0022/verification/reviews.md), [OAMD-2026-0023](research/OAMD-2026-0023/verification/reviews.md), [OAMD-2026-0025](research/OAMD-2026-0025/verification/reviews.md), [OAMD-2026-0026](research/OAMD-2026-0026/verification/reviews.md), [OAMD-2026-0027](research/OAMD-2026-0027/verification/reviews.md), [OAMD-2026-0030](research/OAMD-2026-0030/verification/reviews.md), [OAMD-2026-0031](research/OAMD-2026-0031/verification/reviews.md), [OAMD-2026-0035](research/OAMD-2026-0035/verification/reviews.md), [OAMD-2026-0037](research/OAMD-2026-0037/verification/reviews.md), [OAMD-2026-0038](research/OAMD-2026-0038/verification/reviews.md), [OAMD-2026-0042](research/OAMD-2026-0042/verification/reviews.md), [OAMD-2026-0046](research/OAMD-2026-0046/verification/reviews.md), [OAMD-2026-0061](research/OAMD-2026-0061/verification/reviews.md), [OAMD-2026-0064](research/OAMD-2026-0064/verification/reviews.md), [OAMD-2026-0072](research/OAMD-2026-0072/verification/reviews.md), [OAMD-2026-0078](research/OAMD-2026-0078/verification/reviews.md), [OAMD-2026-0079](research/OAMD-2026-0079/verification/reviews.md), [OAMD-2026-0080](research/OAMD-2026-0080/verification/reviews.md), [OAMD-2026-0084](research/OAMD-2026-0084/verification/reviews.md), [OAMD-2026-0086](research/OAMD-2026-0086/verification/reviews.md), [OAMD-2026-0097](research/OAMD-2026-0097/verification/reviews.md)
- **67 studies, the file `AI_DISCLOSURE.md`.** The disclosure can suggest that someone tried to prove the claims independently for every edition. An AI session made that attempt before version 1. For this edition, separate AI sessions checked the mathematics and the account of earlier work. The review record describes the scope of each check. [OAMD-2026-0003](research/OAMD-2026-0003/AI_DISCLOSURE.md), [OAMD-2026-0013](research/OAMD-2026-0013/AI_DISCLOSURE.md), [OAMD-2026-0014](research/OAMD-2026-0014/AI_DISCLOSURE.md), [OAMD-2026-0015](research/OAMD-2026-0015/AI_DISCLOSURE.md), [OAMD-2026-0017](research/OAMD-2026-0017/AI_DISCLOSURE.md), [OAMD-2026-0018](research/OAMD-2026-0018/AI_DISCLOSURE.md), [OAMD-2026-0019](research/OAMD-2026-0019/AI_DISCLOSURE.md), [OAMD-2026-0021](research/OAMD-2026-0021/AI_DISCLOSURE.md), [OAMD-2026-0022](research/OAMD-2026-0022/AI_DISCLOSURE.md), [OAMD-2026-0023](research/OAMD-2026-0023/AI_DISCLOSURE.md), [OAMD-2026-0024](research/OAMD-2026-0024/AI_DISCLOSURE.md), [OAMD-2026-0025](research/OAMD-2026-0025/AI_DISCLOSURE.md), [OAMD-2026-0026](research/OAMD-2026-0026/AI_DISCLOSURE.md), [OAMD-2026-0027](research/OAMD-2026-0027/AI_DISCLOSURE.md), [OAMD-2026-0028](research/OAMD-2026-0028/AI_DISCLOSURE.md), [OAMD-2026-0029](research/OAMD-2026-0029/AI_DISCLOSURE.md), [OAMD-2026-0030](research/OAMD-2026-0030/AI_DISCLOSURE.md), [OAMD-2026-0031](research/OAMD-2026-0031/AI_DISCLOSURE.md), [OAMD-2026-0032](research/OAMD-2026-0032/AI_DISCLOSURE.md), [OAMD-2026-0034](research/OAMD-2026-0034/AI_DISCLOSURE.md), [OAMD-2026-0035](research/OAMD-2026-0035/AI_DISCLOSURE.md), [OAMD-2026-0038](research/OAMD-2026-0038/AI_DISCLOSURE.md), [OAMD-2026-0039](research/OAMD-2026-0039/AI_DISCLOSURE.md), [OAMD-2026-0042](research/OAMD-2026-0042/AI_DISCLOSURE.md), [OAMD-2026-0043](research/OAMD-2026-0043/AI_DISCLOSURE.md), [OAMD-2026-0045](research/OAMD-2026-0045/AI_DISCLOSURE.md), [OAMD-2026-0046](research/OAMD-2026-0046/AI_DISCLOSURE.md), [OAMD-2026-0047](research/OAMD-2026-0047/AI_DISCLOSURE.md), [OAMD-2026-0048](research/OAMD-2026-0048/AI_DISCLOSURE.md), [OAMD-2026-0049](research/OAMD-2026-0049/AI_DISCLOSURE.md), [OAMD-2026-0050](research/OAMD-2026-0050/AI_DISCLOSURE.md), [OAMD-2026-0052](research/OAMD-2026-0052/AI_DISCLOSURE.md), [OAMD-2026-0054](research/OAMD-2026-0054/AI_DISCLOSURE.md), [OAMD-2026-0059](research/OAMD-2026-0059/AI_DISCLOSURE.md), [OAMD-2026-0061](research/OAMD-2026-0061/AI_DISCLOSURE.md), [OAMD-2026-0062](research/OAMD-2026-0062/AI_DISCLOSURE.md), [OAMD-2026-0063](research/OAMD-2026-0063/AI_DISCLOSURE.md), [OAMD-2026-0065](research/OAMD-2026-0065/AI_DISCLOSURE.md), [OAMD-2026-0066](research/OAMD-2026-0066/AI_DISCLOSURE.md), [OAMD-2026-0067](research/OAMD-2026-0067/AI_DISCLOSURE.md), [OAMD-2026-0068](research/OAMD-2026-0068/AI_DISCLOSURE.md), [OAMD-2026-0069](research/OAMD-2026-0069/AI_DISCLOSURE.md), [OAMD-2026-0071](research/OAMD-2026-0071/AI_DISCLOSURE.md), [OAMD-2026-0072](research/OAMD-2026-0072/AI_DISCLOSURE.md), [OAMD-2026-0074](research/OAMD-2026-0074/AI_DISCLOSURE.md), [OAMD-2026-0075](research/OAMD-2026-0075/AI_DISCLOSURE.md), [OAMD-2026-0076](research/OAMD-2026-0076/AI_DISCLOSURE.md), [OAMD-2026-0077](research/OAMD-2026-0077/AI_DISCLOSURE.md), [OAMD-2026-0078](research/OAMD-2026-0078/AI_DISCLOSURE.md), [OAMD-2026-0079](research/OAMD-2026-0079/AI_DISCLOSURE.md), [OAMD-2026-0080](research/OAMD-2026-0080/AI_DISCLOSURE.md), [OAMD-2026-0081](research/OAMD-2026-0081/AI_DISCLOSURE.md), [OAMD-2026-0082](research/OAMD-2026-0082/AI_DISCLOSURE.md), [OAMD-2026-0083](research/OAMD-2026-0083/AI_DISCLOSURE.md), [OAMD-2026-0084](research/OAMD-2026-0084/AI_DISCLOSURE.md), [OAMD-2026-0085](research/OAMD-2026-0085/AI_DISCLOSURE.md), [OAMD-2026-0086](research/OAMD-2026-0086/AI_DISCLOSURE.md), [OAMD-2026-0089](research/OAMD-2026-0089/AI_DISCLOSURE.md), [OAMD-2026-0090](research/OAMD-2026-0090/AI_DISCLOSURE.md), [OAMD-2026-0091](research/OAMD-2026-0091/AI_DISCLOSURE.md), [OAMD-2026-0092](research/OAMD-2026-0092/AI_DISCLOSURE.md), [OAMD-2026-0095](research/OAMD-2026-0095/AI_DISCLOSURE.md), [OAMD-2026-0096](research/OAMD-2026-0096/AI_DISCLOSURE.md), [OAMD-2026-0097](research/OAMD-2026-0097/AI_DISCLOSURE.md), [OAMD-2026-0098](research/OAMD-2026-0098/AI_DISCLOSURE.md), [OAMD-2026-0099](research/OAMD-2026-0099/AI_DISCLOSURE.md), [OAMD-2026-0100](research/OAMD-2026-0100/AI_DISCLOSURE.md)

## What we said about the AI reviews

Each study describes in `verification/reviews.md` what its three AI reviews did. We compared these descriptions with the reports of the reviewers. In 3 studies
some sentences are wrong or not exact. Many of the mistakes are small, and none of them changes a theorem or a proof. These are the right sentences.

- **[OAMD-2026-0007](research/OAMD-2026-0007/verification/reviews.md), version 2**
  - Printed: "This session was given only the statement, not our proof." Right: "This session read the statement, the summary and the section headings, not our proof."
- **[OAMD-2026-0008](research/OAMD-2026-0008/verification/reviews.md), version 2**
  - Printed: "This session was given only the statement, not our proof." Right: "This session read the statement, the summary and the section headings, not our proof."
- **[OAMD-2026-0010](research/OAMD-2026-0010/verification/reviews.md), version 7**
  - Printed: "This session was first given only the conjecture and the claimed answer, not our proof." Right: "This session was first given only the question, with our ten-vertex hypergraph and our range of k as cases to examine. It was not told the answer and did not see our proof."

## Corrected without a new version

- **31 December 2026, [guide to 0080](https://oamd-org.github.io/research/OAMD-2026-0080/).** The guide said to keep every L-th term. The proof keeps the first term of each block, starting at positions 1, L + 1, 2L + 1 and so on. The revised guide explains how the first term affects the bounds on the two sums. It also clarifies the earlier result for quasi-arithmetic means. Pasteczka showed that if a bound works below one positive cutoff in the interval, a bound works below every such cutoff. The study and its Lean files are unchanged.

- **29 December 2026, [catalogue checker](scripts/check.py).** The catalogue check could overlook a field missing from a study’s metadata. It now compares every required field, including the study link, and distinguishes numbers from true or false. It also reports missing or malformed JSON in the catalogue or its schema. All 83 study folders are unchanged.

- **29 December 2026, AI review credits.** The review introductions for 0025, 0028, 0043, 0047, 0052, 0059, 0063, 0069, 0081 and 0092 now distinguish three review roles from the number of sessions across editions. Some reviewers supplied text, arguments or examples used in a study. The [version 4 review file for 0025](research/OAMD-2026-0025/verification/reviews.md) says three sessions. The review record lists two sessions on earlier work, one on the mathematics and one on the initial claims. That last session received Theorems 1–3 and contributed the graphs in Theorem 4 and the argument for Theorem 5. The authoring session checked those two proofs. The [review record for 0092](research/OAMD-2026-0092/verification/reviews.md) lists two mathematics sessions, while the reviewer of version 5 reports returning from earlier versions. We cannot establish the exact count. The archived files keep the original wording.

- **29 December 2026, guides to [0017](https://oamd-org.github.io/research/OAMD-2026-0017/) and [0039](https://oamd-org.github.io/research/OAMD-2026-0039/).** The guide to 0017 incorrectly said both coordinates could be made positive. A rotation preserves a zero coordinate. In the three-candidate example in 0039, the bound on the expected median distance uses equal probabilities. The caption now distinguishes the illustrated example from the general guarantee and lists the four candidate counts covered by the earlier computation. We shortened both guides. The papers and the proofs are unchanged.

- **28 December 2026, figure caption for [0024](figures/OAMD-2026-0024/caption.md).** The grid formula requires a positive integer reach. The figure caption now gives the full range from Theorem 1. The paper and the proof are unchanged.

- **25 December 2026, `verification/README.md` in the 27 studies published before that correction (0001 to 0011, 0013 to 0015, 0017 to 0019, 0021 to 0028, 0037 and 0039).** It said that a successful check prints nothing. Most
  studies print a list of axioms, so a reader could think that the check had failed. It also said that warnings never matter, but Lean only
  warns about an unfinished proof. No theorem, proof or paper changed. The version 1 tags keep the old text.

## New versions

### [OAMD-2026-0001](research/OAMD-2026-0001/): A growth bound for switched systems, attained by equiangular lines

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0001-v2/research/OAMD-2026-0001))

- The page on the reviews said about the review of earlier work: “This session searched for earlier versions of the bound. It found the ingredients in the literature but no earlier statement of the general bound.” That was right, and it still holds. The page now says instead: “This session searched the literature and opened the cited sources. In the end it found the credits right and the statement on novelty cautious.”
- The page on the reviews said about the review of earlier work: “It could not open Welch's 1974 paper or that of Gurvits and Samorodnitsky.” That was wrong or not exact. It now says: “It has not read Welch's 1974 paper or that of Gurvits and Samorodnitsky.”
- The page on the reviews said about the review of the mathematics: “It asked for three wording changes, including one false line in the theorem table. All were made and it then passed the final text.” That counted only the changes for version 1. It now also names those for version 2 and a point that this review had missed.
- The page on AI systems did not name the session that reviewed the mathematics. It now does, and it says where the text uses wording from that session and from the session that searched the literature.
- The page on AI systems said only that the session that prepared the first version added the section on where the condition matters. The example there that gives S(n,d) ≥ 2^(−1/d) is older: it was already in the project's notes of 21 December 2026. The page now says so.
- No theorem, proof or Lean statement changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0001-v1/research/OAMD-2026-0001))

- The short summary and the one-line description left out two conditions. Each energy must be a quadratic form, and repeating a map must also halve the energy. If either condition is dropped, the bound is false, for example for ten maps in five dimensions. Both texts now state the two conditions, and so does the first paragraph of the paper. The theorems always stated them.
- The summary and the introduction spoke of the growth per step. They now say that the bound is for the long run. A single step can keep the whole squared length, for example for ten maps in five dimensions.
- The headline formula now says that it is for n > d. The remark that nothing is lost when there is room for perpendicular directions now says that it is for at least two maps.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0002](research/OAMD-2026-0002/): The sharp second Hankel bound for nonpositive alpha

**Version 5, 2026-12-25** ([files of version 4](https://github.com/oamd-org/research/tree/OAMD-2026-0002-v4/research/OAMD-2026-0002))

- The page on the reviews said about the review of the mathematics: “… then tried four false variants, which Lean rejected.” That was wrong or not exact. It now says: “… then tried four altered forms, which Lean rejected.”
- The page on the reviews said about the review of the mathematics: “It asked for eight changes, mostly to wording and credit.” That was wrong or not exact. It now says: “It asked for changes, mostly to wording and credit.”
- The page on the reviews said about the review of the mathematics: “It could not open five of the older papers cited.” That was wrong or not exact. It now says: “It could not open four of the papers cited, and it did not open some of the others.”
- The page on AI systems now says that later versions contain corrections by other AI sessions. It also names three sections in which some corrections are in the words of the session that checked the mathematics.
- No theorem, proof or Lean statement changed.

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0002-v3/research/OAMD-2026-0002))

- The study is now a note, not a candidate discovery. For alpha < -2 the proof combines known results: a theorem of Marx and Strohhäcker shows that every input occurs, and a theorem of Choi, Kim and Sugawa gives the maximum for a fixed first coefficient. What remains is a maximum over one real variable. We found nobody who had put these together.
- The page on earlier work said that we could not open the 1973 paper of Miller, Mocanu and Reade. We have now read it, and it does not contain these results.
- The page on earlier work now credits Dziok (2013), who took for granted that two special inputs occur.
- No theorem, proof or Lean file changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0002-v2/research/OAMD-2026-0002))

- The study presented as its own finding that for alpha < -2 every input with positive real part comes from an alpha-convex function. This follows in a few lines from classical theorems: one of Marx (1932) and Strohhäcker (1933), or one of Miller and Mocanu. We found the consequence nowhere in print. The text now says so and gives the arguments.
- One more step of the proof below -2, the maximum at a fixed radius, is a known theorem of Choi, Kim and Sugawa (2007). The text now says so.
- The page on earlier work now names two papers on negative alpha that we could not open.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0002-v1/research/OAMD-2026-0002))

- The text used several words of the field without explaining them. It now says what alpha-convex, starlike and convex functions are and that the quantity in the title is a determinant.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0003](research/OAMD-2026-0003/): Sharp orders for disconnected saturated hypergraphs

**Version 5, 2026-12-26** ([files of version 4](https://github.com/oamd-org/research/tree/OAMD-2026-0003-v4/research/OAMD-2026-0003))

- The one-line description said: “For connected r-uniform patterns (r≥4) without degree-one vertices, we find the smallest order allowing a nonempty disconnected saturated host, and the largest minimum host order.” The last part was false as it stood. Over all these patterns there is no largest minimum host order: it grows without bound with the number h of vertices of the pattern, and some patterns have no such host at all. The theorem and the summary give the largest finite value for each fixed h. The description now says: “For connected r-uniform h-vertex patterns (r≥4, degrees ≥2), we find which h allow disconnected saturated hosts with edges, and the largest finite minimum host order.”
- GPT-6.3 Astra found this fault when it read version 4 on 25 December 2026. The page on AI systems now names this reading. It also says that the same model had led the research.
- The page on AI systems now ends with a paragraph on how OAMD has every edition checked before publication.
- No theorem, proof or Lean file changed.

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0003-v3/research/OAMD-2026-0003))

- The page on the reviews said about the review of the mathematics: “… a clearer one-sentence summary, and two missing remarks in the lower bound.” That was wrong or not exact. It now says: “… a correct one-line summary, and two missing remarks in the lower bound.”
- The page on the reviews said about the review of the mathematics: “… a new session compared every changed sentence with the theorem and the Lean statement and passed the corrected text.” That was wrong or not exact. It now says: “… a new session checked every changed sentence and passed the corrected text.”
- The page on the reviews said about the review of earlier work: “… already gives disconnected saturated hosts for all larger orders.” That was wrong or not exact. It now says: “… already gives, for every h above r(r+1), a forbidden hypergraph on h vertices with a disconnected saturated host.”
- The page on the reviews said about the review of earlier work: “It found no earlier source for the exact threshold, the saving just below it, or the general maximum.” That was not exact, because the threshold already contains the saving. It now says: “It found no earlier source for the exact threshold, with its saving of one vertex for some edge sizes, or the general maximum.”
- The page on the reviews said about the independent proof: “… and checked the threshold by exact search for edge sizes 4 to 16.” That was wrong or not exact. It now says: “… and a program using part of them agreed for edge sizes 4 to 16.”
- The page on AI systems now names two short passages written by the session that checked the mathematics.
- No theorem, proof or Lean statement changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0003-v2/research/OAMD-2026-0003))

- We added a missing credit. The tree in the proof is a case of a general theorem of Cunningham, Cheng, and Fleiner and Jordán on the minimum cuts of a hypergraph. That theorem gives neither the smallest order nor the largest minimum.
- The conditions on the forbidden hypergraph stood before the theorem but not in it. The theorem now says itself that the hypergraph is connected and has no vertex of degree one, and that edges have at least four vertices. The headline formula says so too.
- The page on Lean said that the separate statement file checks three numerical pairs. It does more: it also states the threshold and the upper bound in general.
- No proof and no Lean file changed, and the theorem claims the same as before.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0003-v1/research/OAMD-2026-0003))

- We added a missing reference. For ordinary graphs, the crossing argument used in one half of our split test is older than the source we credited: Zsolt Tuza published it in 1989.
- The one-line description left out two conditions of the theorem: all edges have the same size, which is at least four, and the host has at least one edge.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0004](research/OAMD-2026-0004/): Adding universal vertices preserves a triangle-density bound

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0004-v3/research/OAMD-2026-0004))

- The page on the reviews said about the review of the mathematics: “This session re-derived every step, checked the statements on all graphs with 3 to 5 vertices and on 1,500 random larger ones, and restated Theorem 1 in basic terms and proved it from the study's Lean code.” That was wrong or not exact. It now says: “This session re-derived every step, tested most statements on all graphs with 3 to 5 vertices and on 1,500 random larger ones, and restated Theorem 1 in basic terms and proved it from the study's Lean code.”
- The page on the reviews said about the review of the mathematics: “It also tested the counterexample of the companion study OAMD-2026-0015 with its own program.” That left out that the main part of the test was a sample. It now says: “It also tested the counterexample of the companion study OAMD-2026-0015 with its own program, but for triangles and four-cycles only at about one in a hundred of its vertices.”
- The page on the reviews now also says about the review of the mathematics: “Like the review of earlier work, it passed four sentences on the source that left out a condition. Version 2 repairs them.”
- The page on the reviews said about the review of earlier work: “It checked every statement about the source paper and noticed that one inequality printed there fails for a path on three vertices, which does not affect this study. It asked for corrections to the summary and to the credit for one bound, and they were made.” That was wrong or not exact. It now says: “It confirmed that one inequality printed in the source paper fails for a path on three vertices, which does not affect this study. It passed four sentences on the source that left out a condition. Version 2 repairs them, two at its request.”
- The page on the reviews said about the independent proof: “It proved that the inequality survives when universal vertices are added, that it becomes strict unless the graph is complete, and the bound on missing edges, all with its own arguments. It also showed that enough universal vertices always repair the inequality, with an explicit number.” That was wrong or not exact. It now says: “For graphs without induced four-cycles it proved in its own way that the inequality survives when universal vertices are added, that it becomes strict unless the graph is complete, and the bound on missing edges. It also gave a number of universal vertices that repairs the inequality.”
- The page on AI systems did not say what two of the reviewing sessions supplied. The session that searched the literature supplied a remark on what the source already covers, and a bound on the clique number. The session that checked the mathematics supplied the passages on how Lean writes the quantity b and on what the computer check takes from study OAMD-2026-0015. The page now says so.
- No theorem, proof or Lean statement changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0004-v2/research/OAMD-2026-0004))

- The text said that a separate program recounted everything. One half of Theorem 2, Part 2 was tested on a single graph only: that the bound fails after many additions when too few edges are missing. The text now says so. Lean checks the proof of that half.
- The PDF said that Fløystad and Holmsen left open only the graphs that their theorem does not cover. Their paper does not say that its theorem settles a part of the question. The PDF now says this.
- Our lower bound for the number of missing edges is not the best possible. The text now says so and gives a slightly better one. It also credits a theorem of Han and Kwak (2012), which already implies ours in small cases.
- The negative answer to the wider question of Fløystad and Holmsen also follows from a theorem of 2006. The text now says so and refers to study OAMD-2026-0015.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0004-v1/research/OAMD-2026-0004))

- Several sentences about the paper of Fløystad and Holmsen left out a condition. Their Theorem 2 and Proposition 19 are for graphs without an induced four-cycle. The text now says so.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0005](research/OAMD-2026-0005/): A sharp residue bound for three-value critical points in degree six

**Version 6, 2026-12-25** ([files of version 5](https://github.com/oamd-org/research/tree/OAMD-2026-0005-v5/research/OAMD-2026-0005))

- The page on the reviews said about the review of the mathematics: “It wrote its own version of the theorem in basic terms and proved it from the study's Lean code; a false version with a different constant was rejected.” That claimed too much: what the session wrote did not contain part 4 of the theorem or the equality case in part 3. The page now says: “It wrote parts 1 and 2 of the theorem and the bound in part 3 in its own basic terms and proved them from the study's Lean code; a false version with a different constant was rejected.”
- The page on the reviews said about the review of earlier work: “It found that another author, Zixuan He, announced the wider conjecture for all even degrees on 13 December 2026, in a preprint whose full text we could not obtain.” That was wrong or not exact. It now says: “Another author, Zixuan He, had announced the wider conjecture for all even degrees on 13 December 2026, in a preprint whose full text we could not obtain.”
- The page on the reviews said about the review of earlier work: “Version 2: a new session checked the changed statements about earlier work, as far as it could open the sources, and passed them.” That was wrong or not exact. It now says: “Version 2: a new session found that no statement about earlier work had changed, and passed the text.”
- The page on the reviews said about the independent proof: “It confirmed the bound, the equality case and the determinant factor with its own proof, which is shorter than ours and is now used in the text with an explanation of how it relates to the Lean proof.” That was wrong or not exact. It now says: “It confirmed the bound and the equality case with its own proof. Its argument for the sign is shorter than ours and is now used in the text, with an explanation of how it relates to the Lean proof.”
- The page on AI systems did not name the session that reviewed the mathematics. It now does, and it says where the text uses its wording.
- No theorem, proof or Lean statement changed.

**Version 5, 2026-12-25** ([files of version 4](https://github.com/oamd-org/research/tree/OAMD-2026-0005-v4/research/OAMD-2026-0005))

- The page on Lean said that the statement main is the theorem of the paper, with part 4 in block sums. In part 2 this was false. The paper says that equality holds if and only if b = 0, and that then a = -c and A = C. The statement main says only that equality holds exactly when all three hold together. The rest is proved in two other statements of the main Lean file, and the page now says so.
- The same page said that an example covers the version without unit length. That example gives only that L is positive and the bound of part 2. The page now says this, and where the rest is proved. It also says that one statement assumes that L is positive.
- For four pairs of multiplicities the text said that a numerical search found no critical point of the kind studied here. An exact computation now shows that there is none. The text gives the argument, and the program is included.
- The one-line result did not say that the critical points are taken on the sphere. It does now.
- The page on the AI systems now says that its account is of the first version, and that other AI sessions made the later corrections.
- No theorem, proof or Lean file changed.

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0005-v3/research/OAMD-2026-0005))

- Part 1 of the theorem, that L is positive and the signs of the three slopes, is already in Eriksson's Theorem 1.4. On the unit sphere, that L is positive is Hunter's theorem. The text now says so.
- The text spoke of every even degree where the cited theorems need degree four or more. It now says that even degrees are at least four.
- No theorem, proof or Lean file changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0005-v2/research/OAMD-2026-0005))

- The summary left out a factor. The bound -1/2 is for the scaled sum of three reciprocal slopes, not for the plain sum. The paper itself was right.
- Two credits went to later papers. That a critical point has at most three different values, and the method with which Step 2 begins, were already in a paper of S. Brazitikos and C. Pandis of 2025. The text and the page on earlier work now say so.
- The page on Lean said that only one statement allows weights that are not integers. This is true only among the main statements.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0005-v1/research/OAMD-2026-0005))

- One sentence said as a fact that some pairs of multiplicities have no critical point of the kind studied here. Only a numerical search supports this, and the text now says so.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0006](research/OAMD-2026-0006/): Laplacian energy of a tree from a connected core

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0006-v2/research/OAMD-2026-0006))

- The page on the reviews said about the review of the mathematics: “It restated the main bounds for the standard Laplacian matrix of a graph and proved them from the study's Lean code.” That was wrong or not exact. It now says: “It restated bounds (2), (3) and (5) for the standard Laplacian matrix of a graph and proved them from the study's Lean code.”
- The page on the reviews said about the review of earlier work: “This session compared the bounds with earlier ones by Das and Mojallal, by Ganie, Rather and Pirzada, and others, and corrected two citations.” That was wrong or not exact. It now says: “This session compared the bounds with earlier ones by Das and Mojallal, by Ganie, Rather and Pirzada, and others. It asked for two corrections of citations, and they were made.”
- The page on the reviews said about the review of earlier work: “Two of the manuscripts cited could not be verified in full.” That was wrong or not exact. It now says: “Several related papers were not read in full.”
- The page on the reviews said about the independent proof: “It proved all three bounds independently, showed that the first one holds for every n with a little room to spare, and confirmed that the leading constant cannot be improved.” That was wrong or not exact. It now says: “It proved bounds (1) to (3), but was not given (4) and (5), the bounds with leaves. It showed that (3) holds for every n and that the leading constant cannot be improved.”
- The page on AI systems left out two things that reviewing sessions supplied. The session that searched the literature supplied the example of the path on four vertices. The session that reviewed the mathematics worded the passage on cores that contain leaves. The page now says so.
- No theorem, proof or Lean statement changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0006-v1/research/OAMD-2026-0006))

- The first lines said that a published lower bound for trees depends only on the number of leaves. That was wrong: it depends on the number of vertices too. The text now says so.
- The section on adding edges spoke of a core of a connected graph, but a core was defined for trees only. The section now states the conditions itself: the set is not empty, it is connected inside the graph, and every vertex is within distance two of it.
- Theorem 1 began with trees on at least two vertices and then stated bound (3) for every order. It now says plainly that (3) holds for every tree with a core, also for the tree with one vertex.
- No claim of a theorem, no proof and no Lean file changed.

### [OAMD-2026-0007](research/OAMD-2026-0007/): A local clique bound for the spectral radius

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0007-v1/research/OAMD-2026-0007))

- The summary and the introduction said that each clique of size s has its own weight and that no weight can be lowered if the bound is to hold for every graph. Read literally, this was false: in a single graph with room to spare, the weight of one clique can be lowered a little, and the bound still holds for every graph. The text now says what is proved. The weight depends only on s and on the size of the largest clique around the given one. If the weight for one such size is lowered and nothing else is changed, the inequality fails for some graph. The theorem always said this.
- The headline formula now says that s is at least 2 and that the last sum runs over the cliques of size s.
- The page on earlier work compares our bound with the bound from all cliques. It now says that the graph must have an edge and that s is at least 2.
- The page on the use of AI said that one session prepared this edition. That is true of the first version only, and the page now says so.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0008](research/OAMD-2026-0008/): One multiplicity suffices for a quartic stability inequality

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0008-v1/research/OAMD-2026-0008))

- The worked example said that no weight can be increased. This was false: if the second weight is lowered, a larger first weight is allowed. The text now says that neither weight can be increased while the other is kept. The theorem always said so. The proof of the sharp weights, the page on Lean and the page on earlier work now use the same words.
- The short description, the summary and the introduction did not say that there must be at least three numbers. They now say so. The theorem always had this condition.
- The audit file in Lean now also contains the statement on weights that work for every n, with all definitions written out.
- The page on the use of AI said that one session prepared this edition. That is true of the first version only, and the page now says so.
- No theorem or proof changed.

### [OAMD-2026-0009](research/OAMD-2026-0009/): Equal-power planar frames under burst erasures

**Version 5, 2026-12-25** ([files of version 4](https://github.com/oamd-org/research/tree/OAMD-2026-0009-v4/research/OAMD-2026-0009))

- The page on the reviews said about the review of earlier work: “… mainly from Singh's dissertation of 2012 and a theorem on planar spin systems.” That was wrong or not exact. It now says: “… mainly from Singh's dissertation of 2012 and a theorem on spin systems.”
- The page on the reviews said about the review of earlier work: “It asked for a journal reference and for credit to the authors who introduced the worst-case measure, and both were added.” That was wrong or not exact. It now says: “It asked for a journal reference and for credit to earlier authors for the worst-case measure, and both were added.”
- The page on the reviews said about the review of earlier work: “Version 2: a new session checked the changed statements about earlier work, as far as it could open the sources, and passed them.” That was wrong or not exact. It now says: “Version 2: a new session compared the changes. No statement about earlier work had changed.”
- The page on the reviews said about the independent proof: “This session was given only the statement, not our proof.” That was wrong or not exact. It now says: “This session read the statement, the summary and the section headings, not our proof.”
- The page on AI systems now says that later versions contain corrections by other AI sessions. It also names a passage in the worked example that came from the session that checked the mathematics.
- No theorem, proof or Lean statement changed.

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0009-v3/research/OAMD-2026-0009))

- The short summary, the one-line result and the introduction did not say that bursts are cyclic: a burst may run past the last reading and continue with the first. The theorem, its proof and the Lean statements count readings in this way. Without this condition the stated value is false, for example for 5 readings and bursts of 3. All these places now have the condition.
- The section on limits has a new example that shows this. For 5 readings and bursts of 3 that stay inside the list, an error of 0.7 is possible, while the best value for cyclic bursts is about 0.724. A numerical check of the example is new too.
- The limits said that fixed but different weights can do better. We had shown this only when n is kL+1 with k and L at least 2. The text now says so, and it names cases in which no choice of weights does better.
- No theorem, proof or Lean file changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0009-v2/research/OAMD-2026-0009))

- The summary, the one-line text and the introduction did not say that the receiver gives all readings the same weight. With fixed but different weights, five readings can do better than the stated optimum. The condition was always part of the theorem, and these texts now say it too.
- Two sentences spoke of the best mean value. This is right for the root mean square of the sums, not for their ordinary mean. The text now says so.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0009-v1/research/OAMD-2026-0009))

- The formula at the top of the page left out the range of r, which is 1 ≤ r ≤ n/2. Without it the congruence has further solutions, and some of them give a wrong value. The theorem always had the range.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0010](research/OAMD-2026-0010/): A counterexample to a conjecture on tight saturated hypergraphs

**Version 7, 2026-12-25** ([files of version 6](https://github.com/oamd-org/research/tree/OAMD-2026-0010-v6/research/OAMD-2026-0010))

- The page on the reviews said about the review of the mathematics: “It wrote a repaired version, under which the counterexample still works, and tried to break the new statement.” That was wrong or not exact. It now says: “It wrote a repaired version and checked that the counterexample still refutes it and a single edge does not.”
- The page on the reviews said about the review of the mathematics: “… a new session compared every changed sentence with the theorem and the Lean statement and passed the corrected text.” That was wrong or not exact. It now says: “… a new session checked every changed sentence and passed the corrected text.”
- The page on the reviews said about the review of earlier work: “This session looked for an earlier disproof of the conjecture and for papers citing it, and found none.” That was wrong or not exact. It now says: “This session found no earlier disproof of the conjecture, also not in the citing papers that it opened.”
- The page on the reviews said about the review of earlier work: “… that our argument for edge size 3 repeats the authors' own construction,” That was wrong or not exact. It now says: “… that our argument for edge size 3 resembles the authors' construction,”
- The page on the reviews said about the independent proof: “… and found smaller counterexamples of its own.” That was wrong or not exact. It now says: “… and found counterexamples with fewer edges.”
- No theorem, proof or Lean statement changed.

**Version 6, 2026-12-25** ([files of version 5](https://github.com/oamd-org/research/tree/OAMD-2026-0010-v5/research/OAMD-2026-0010))

- Section 11 describes smaller counterexamples, but it gave no proof and only pointed to a review that readers cannot see. The two short proofs now stand at the end of Section 11.
- The argument for edge size 3 in Section 8 left out one reason. A forbidden hypergraph with a single edge has no further vertices, because it is connected. Without this the sentence on a single edge would be false.
- Section 8 said that our construction for edge size 3 is the one of the source, with two blocks. This was not exact. The source uses larger blocks, and for its general theorem it extends them to a saturated host. The text now says what is the same and what is not.
- The page on Lean said that the forbidden hypergraph has the vertices 0 to 2r+1. This is true only for our construction. The formal conjecture is about forbidden hypergraphs with any finite number of vertices, and the page now says so.
- The headline formula now says that the forbidden hypergraph is connected.
- The statement on the AI systems spoke of three reviewing sessions. That was the number for the first version. Two further sessions checked versions 2 to 5, and the statement now says so.
- Neither theorem changed, and no Lean file changed.

**Version 5, 2026-12-25** ([files of version 4](https://github.com/oamd-org/research/tree/OAMD-2026-0010-v4/research/OAMD-2026-0010))

- Section 11 said that we did not study how few vertices a counterexample can have. An AI session that reviewed the study had found counterexamples with fewer edges, and for k at least 2 also with fewer vertices. The text did not say so. It now describes them.
- The page on earlier work said that a correct characterisation has to look at which splits occur among the bridges. Version 3 had removed nearly the same sentence from the summary, because it says too much. It is now removed there too.
- No theorem, proof or Lean file changed.

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0010-v3/research/OAMD-2026-0010))

- The page on Lean said that "we" compared the formal definition with the source. AI systems did this, and no human. The page now says so.
- No theorem, proof or Lean file changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0010-v2/research/OAMD-2026-0010))

- The summary said that what matters is which splits occur among the bridges. That is still too much: two hypergraphs can have the same splits and different hosts. The summary now says only that the existence of a bridge does not decide the question.
- One sentence in Section 5 spoke of what a single bridge does. Our lemma is about all bridges together, and the sentence now says what the lemma gives.
- Section 11 said that we do not claim ten to be the smallest number of vertices of a counterexample. A reader could take this for an open question. This study does not look at the question, and the text now says so.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0010-v1/research/OAMD-2026-0010))

- The summary said that what matters is how a bridge is split. That was misleading: in our example a bridge split three against one would not save the conjecture either. What matters is which splits occur among the bridges. The subtitle of the PDF and the page on earlier work are corrected in the same way.
- Section 5 now says that the condition of Lemma 3 is necessary but not sufficient, and Section 10 says what our companion study OAMD-2026-0003 proves about it. The lists of what Lean does not check now name this remark.
- We added a missing reference. For ordinary graphs Zsolt Tuza proved one direction of the conjecture in 1989, before the authors we credited.
- The page on Lean said that a comparison was made "by hand". An AI system made it by reading both texts.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0011](research/OAMD-2026-0011/): The sharp variance factor for tangent copies of a stationary process

**Version 6, 2026-12-25** ([files of version 5](https://github.com/oamd-org/research/tree/OAMD-2026-0011-v5/research/OAMD-2026-0011))

- The page on the reviews said about the review of the mathematics: “Version 2: a new session compared every changed sentence with the theorem and the Lean statement and passed the corrected text. No theorem, proof or Lean file changed.” That was wrong or not exact. It now says: “Versions 2 to 5: a new session checked the changes and passed the text. One Lean file got a new comment and two examples; no theorem or proof changed.”
- The page on the reviews said about the review of earlier work: “This session found no earlier statement of the constant for stationary processes, but it found that the constant 2 and its sharpness were published and that the exact constants follow in a few lines from classical prediction theory. The study says so in its summary.” That was wrong or not exact. It now says: “This session found no earlier statement of the constant for stationary processes. It confirmed that the constant 2 is published and sharp and, as our notes said, that the exact constants follow in a few lines from classical prediction theory. The study says so.”
- No theorem, proof or Lean statement changed.

**Version 5, 2026-12-25** ([files of version 4](https://github.com/oamd-org/research/tree/OAMD-2026-0011-v4/research/OAMD-2026-0011))

- The subtitle of the PDF said that the factor two is never needed at a fixed length. This is false without the condition that the whole past is known, as the first example in Section 1 shows. The subtitle now has the condition. Section 3 said that no process reaches the limit. This too is true only under our assumptions, and the text now says so.
- Section 1 now has a second warning example. A stationary Markov chain with two states can come as close to the factor two as one likes, if the first copy is drawn without use of the state at time 0. Section 2 now says which information we use for Markov chains.
- The first comment in the Lean file Audit.lean said that only the last section uses definitions of this study. Four statements before it use them too. The comment and the page on Lean now say which, and the end of the file writes out two more of these definitions. No Lean theorem and no Lean proof changed.
- Section 11 said that a smaller factor may hold for reversible chains. Our later study OAMD-2026-0064 shows that one does. The text now says this.
- No theorem and no proof changed.

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0011-v3/research/OAMD-2026-0011))

- The text said that the example of the source is not stationary because its two terms have different innovation variances. The two terms are equal. What is not stationary is the terms together with the information about them, because nothing is known at the start. The text now says this.
- Section 1 used this example a second time without naming its source. It now does.
- No theorem, proof or Lean file changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0011-v2/research/OAMD-2026-0011))

- The study called its results a candidate discovery. The constant for the full past follows from classical prediction theory. The constant for finite memory follows from a formula of Bénéteau, Manolaki and Seco (2021) on polynomial approximation, which we had missed. The text now says so, and the study is now called a note.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0011-v1/research/OAMD-2026-0011))

- The one-line description could be read as a statement about the sum of the variances of the tangent copies. In that reading it is false. It now says that the bound is about the variance of their sum, as in the theorem.
- The page on earlier work said that we had read only the abstract of a preprint of December 2026 on decoupling. We have since read its first pages and searched its full text, and the page says what we found.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0013](research/OAMD-2026-0013/): Five growth rates for planar switched systems with omitted comparisons

**Version 6, 2026-12-25** ([files of version 5](https://github.com/oamd-org/research/tree/OAMD-2026-0013-v5/research/OAMD-2026-0013))

- The page on the reviews said about the independent proof: “One inequality in that argument was checked by computer in exact rational arithmetic.” That was wrong or not exact. It now says: “Three inequalities in it were checked by computer in exact rational arithmetic.”
- The page on the reviews said that the review of earlier work asked for one replacement in the credit. It asked for several, and later for the word “quadratic” in the summary. The page now says so.
- The page on the reviews now also says what the review of the mathematics had missed: a false sentence on limits, and conditions that the summary and the headline formula left out. Versions 4 and 5 corrected them.
- The page on the use of AI said that the sessions that checked the study had no part in the research. That was not exact: the one that searched the literature supplied two passages in the section on prior work and an example in the list of changes. The page now names them. For the models of these sessions it now refers to the page on the reviews.
- No theorem, proof or Lean statement changed.

**Version 5, 2026-12-25** ([files of version 4](https://github.com/oamd-org/research/tree/OAMD-2026-0013-v4/research/OAMD-2026-0013))

- The summary said that every switch must at least halve the energy. It left out that a step within the same mode must do so too. Without this condition the squared length need not shrink even if no comparison is omitted, so the summary was false as it stood. The theorem always had the condition, and the summary now names it.
- The summary, the one-line description and the opening paragraph did not say that the energies are quadratic. With other energies between the same bounds other values occur, for example about 0.794 for two omitted comparisons in a row, so the summary was false in this respect too. The theorem always had the condition, and these texts now name it.
- The headline formula now says that there are at least two modes, as the theorem does.
- The section on limits said that multiplying both bounds on the energies by the same number changes nothing. The number must be positive, and the text now says so.
- The page on Lean now also lists the bound for a longest chain of omitted comparisons, in the section on prior work, among the claims that Lean does not check.
- The page on the use of AI listed the work of the session that prepared the first version as if it described every version. It now says that later versions contain corrections by other AI sessions.
- No theorem, proof or Lean file changed.

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0013-v3/research/OAMD-2026-0013))

- The section on limits said that any other factor or range changes some of the five numbers. This was wrong. Multiplying both bounds on the energies by one number changes nothing, and another factor multiplies all five numbers by a known amount.
- The list of what Lean does not check left out the remarks on limits and the section on prior work. It now names them.
- No theorem, proof or Lean file changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0013-v2/research/OAMD-2026-0013))

- The page on the use of AI said that all reviews ran on Claude Opus 5.6. The session that proved the claims again without seeing our proof ran on Claude Opus 5.5. The page now says so.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0013-v1/research/OAMD-2026-0013))

- The page on Lean said that we compared the formal statements with the text or the source "by hand". A reader could think that a person did this. AI systems did it by reading both, and the page now says so.
- The description of the review that had not seen our proof used the same words. It now says that this AI session gave a written argument.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0014](research/OAMD-2026-0014/): When one exact line search step is worst possible

**Version 5, 2026-12-25** ([files of version 4](https://github.com/oamd-org/research/tree/OAMD-2026-0014-v4/research/OAMD-2026-0014))

- The page on the reviews said about the review of the mathematics: “Version 2: a new session compared every changed sentence with the theorem and the Lean statement and passed the corrected text. No theorem, proof or Lean file changed.” That was wrong or not exact. It now says: “Version 2: a new session compared the corrected credit with the literature report. Version 4 adds two conditions that it had missed. No proof or Lean file changed.”
- The page on the reviews said about the review of earlier work: “This session found no earlier characterisation for general functions, but it found that the statement about quadratic functions follows from a paper of Pronzato, Wynn and Zhigljavsky (2006), and that the rectangle can be computed from a formula in Taylor's thesis. The study now credits both and claims only the result for general functions.” That was wrong or not exact. It now says: “This session found no earlier characterisation for general functions, but it found that for quadratic functions the statement on later steps follows from a paper of Pronzato, Wynn and Zhigljavsky (2006), and that the rectangle can be computed from a theorem in Taylor's thesis. The study credits both.”
- In the text on earlier work, one sentence about the theorem of Wells now says “the same theorem” instead of “his theorem”.
- The page on AI systems said that the sessions that checked the study had no part in the research. That was not exact: each of them supplied something that is now in the study. The page now says what came from each of them. It also says that another session found the argument with the theorem of Wells in Section 10. For the models of these sessions it now refers to the page on the reviews.
- No theorem, proof or Lean statement changed.

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0014-v3/research/OAMD-2026-0014))

- Section 2 said that all statements hold in every real inner product space with a minimiser. This left out a condition. In a space that is not complete a differentiable function may have no gradient at some points, and then the method is not defined there. The text now says that the function must have a gradient at every point. For n real coordinates nothing changes, and the Lean statements already had the condition.
- Section 10 said that a known result on quadratic functions is what Theorem A says for a quadratic function. This is true only if the smallest and the largest eigenvalue are the two constants of the class. Other quadratic functions of the class have no step of this kind. The text now says so.
- The statement on existence in Section 2 now says that the function belongs to the class and has the given minimiser. The headline formula now says what its two vectors are.
- No proof and no Lean file changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0014-v2/research/OAMD-2026-0014))

- The study called its theorems a candidate discovery. They follow in about a page from known results, the equality relations of the source and a theorem of J. C. Wells of 1973. We found no one who had said so. The study is now called a note, and Section 10 shows the way from these results to the theorems.
- A paper on the step size of Polyak was described wrongly. Its examples show that the order of the known guarantee cannot be improved, not that the guarantee is reached.
- The statement on the AI systems named one model for the checks of all studies. It now names the model for the checks of this study only.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0014-v1/research/OAMD-2026-0014))

- The text said that a theorem in the thesis of Adrien Taylor gives formulas for the lowest and the highest function with given data. The theorem describes them as solutions of small optimisation problems. The credit is now exact.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0015](research/OAMD-2026-0015/): Many triangles, small cliques, no induced four-cycle

**Version 5, 2026-12-25** ([files of version 4](https://github.com/oamd-org/research/tree/OAMD-2026-0015-v4/research/OAMD-2026-0015))

- The first remark of Section 8 quoted a weaker bound of Fløystad and Holmsen without its condition that the graph has no induced four-cycle. As printed, the sentence was false. The condition is there now, and we have compared it with the source. No theorem of the study uses this bound.
- Section 10 said that we did not read a preprint of Haglund from 2003. An AI session has read parts of it since, and the text now says what it found there.
- The formula shown with the title left out that the graphs have no induced four-cycle and that q is an odd prime power. It says so now.
- The statement on the AI systems said that one session prepared this edition. This holds for the first version only, and the statement now says so.
- No theorem, proof or Lean file changed.

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0015-v3/research/OAMD-2026-0015))

- The negative answer already follows from a single theorem of 2006, Theorem H of Januszkiewicz and Świątkowski, in a paper that this study cites. Earlier versions missed this theorem and credited only a longer way through buildings. The text now puts it first and gives the short argument.
- No theorem, proof or Lean file changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0015-v2/research/OAMD-2026-0015))

- Finite quotients of a group from a published paper also give graphs that answer the question. They exclude every exponent above 4/5, as Corollary 3 does. Section 7 now says this and gives the proofs. Section 10 and the page on earlier work no longer list the exponent as something that only this family gives.
- The study is now a note and no longer a candidate discovery. The bare answer and the exponent both follow from groups that were already published. What the study adds is one explicit family of this size for every odd prime power, with an elementary proof checked in Lean.
- The statement on the AI systems named one model for the checks of all studies. It now names the model for the checks of this study only.
- No theorem, no Lean file and no other proof changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0015-v1/research/OAMD-2026-0015))

- Section 10 credited systolic complexes to Januszkiewicz and Świątkowski alone. Haglund introduced them independently, and their graphs were studied earlier. The credit for the finite quotients of buildings now also names the lattice of Cartwright and Steger on which they rest.
- The one-line description left out that known theorems already imply that such graphs exist. It now says so, as the study always did.
- The page on earlier work called this study and OAMD-2026-0004 "independent". The proofs do not depend on each other, but OAMD-2026-0004 uses a graph from this study as an example.
- The page on Lean said that we compared the formal statements with the text or the source "by hand". A reader could think that a person did this. AI systems did it by reading both, and the page now says so. The page on earlier work said that the proof can be checked by hand and by Lean. It now speaks of a written proof that is also checked in Lean.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0017](research/OAMD-2026-0017/): The circular Dunkl–Williams constant of the complex ℓ₁ plane

**Version 8, 2026-12-26** ([files of version 7](https://github.com/oamd-org/research/tree/OAMD-2026-0017-v7/research/OAMD-2026-0017))

- GPT-6.3 Astra, a model of the second AI family, read version 7 on 25 December 2026 and found the faults named in the next five entries.
- The summary began: “In a complex normed space, take a circle of radius 1 whose centre has length 1, and shrink it to radius r.” It then said that the constant is 2 exactly for Hilbert spaces. For all complex normed spaces this is false: an incomplete space with an inner product also has the constant 2, and it is not a Hilbert space. The summary now speaks of nonzero complex Banach spaces, which are complete. Section 1 now names these spaces in the definition too.
- Section 1 said that the constant “is the smallest number C such that” an inequality holds. This was false, because every negative number C satisfies the inequality. The text now says “the smallest positive number C”.
- Section 1 said: “The farthest distance drops from M(1) to M(r).” This was false in general, because the distance can stay the same. The text now says that M(r) can be smaller than M(1) or equal to it.
- Section 7 said of the bound for the quotients: “This is only used to know that the supremum makes sense.” The page on Lean said that the quotients are bounded above in every complex normed space, “so the supremum makes sense”. This was false for the space that contains only zero, where there are no quotients. Both now say that the space must be nonzero, and that Lean does not state this part. A comment in the Lean file has the same gap. We did not change the file, and the page on Lean now points this out.
- The page on the AI systems said of the session that proved the claims again: “One is given only the claims”. This was false for this study, because the session also saw our example in three dimensions. The page now says so. It also names the GPT session, and the sessions that supplied the derivation from the theorem of Davie, Haagerup and Tonge in Section 8.
- No theorem, proof or Lean file changed.

**Version 7, 2026-12-25** ([files of version 6](https://github.com/oamd-org/research/tree/OAMD-2026-0017-v6/research/OAMD-2026-0017))

- The page on the reviews said about the review of the mathematics: “Version 2: a new session compared every changed sentence with the theorem and the Lean statement and passed the corrected text.” That was wrong or not exact. It now says: “Versions 2 to 6: later reviews checked all changes, without running Lean, and passed the corrected text.”
- The page on the reviews said about the review of earlier work: “Four older papers could not be read.” That was wrong or not exact. It now says: “Several older papers were not read.”
- The page on the reviews said about the independent proof: “This session was given only the statements and the definitions, not our proof.” That was wrong or not exact. It now says: “This session saw the statements and our example in three dimensions, no proof.”
- No theorem, proof or Lean statement changed.

**Version 6, 2026-12-25** ([files of version 5](https://github.com/oamd-org/research/tree/OAMD-2026-0017-v5/research/OAMD-2026-0017))

- Section 7 and the page on Lean gave the impression that Lean states the bound 4 for the quotients in every complex normed space. The formal statement says only that the quotients are bounded above. The bound 4 is true, but it stands only inside the formal proof. The text now says so.
- Section 7 said that a small program checks the numerical values. This was false for three of them, namely 0.7808, 1.2578 and 2.2222. Version 3 had corrected this on the page on Lean only.
- Section 8 and the page on earlier work said that Step 3 of our proof follows from a theorem of Davie, Haagerup and Tonge. This was false. What follows from their theorem is the inequality that the proof takes from Step 3. The text now says so and shows how.
- Section 3 now says which pair of vectors it uses. It is the pair of Section 4 with d = 3/4.
- No theorem, proof or Lean file changed.

**Version 5, 2026-12-25** ([files of version 4](https://github.com/oamd-org/research/tree/OAMD-2026-0017-v4/research/OAMD-2026-0017))

- One step of the proof is also a short consequence of a known theorem. Davie, Haagerup and Tonge showed that the complex Grothendieck constant for 2×2 matrices is 1. The text now says so.
- No theorem, proof or Lean file changed.

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0017-v3/research/OAMD-2026-0017))

- The page on Lean said that "we" compared the formal definition with the source. AI systems did this, and no human. The page now says so.
- The statement on the AI systems named one model for the checks of all studies. It now names the model for the checks of this study only.
- No theorem, proof or Lean file changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0017-v2/research/OAMD-2026-0017))

- The line under the title of the paper asked how much the farthest distance can drop. The study answers another question: how far it can fall below what a Hilbert space guarantees. The summary was corrected in version 2, but this line was overlooked.
- The page on Lean said that the program checks all decimals. It does not check three of them, namely 1.2578, 0.7808 and 2.2222.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0017-v1/research/OAMD-2026-0017))

- The summary and one sentence of Section 1 said that the constant measures how much the farthest distance can drop. They left out that the drop is compared with a factor that every Hilbert space guarantees. Without it the statement is wrong. The formulas were right.
- The page on earlier work now names a December 2026 result on a similar constant, so that the two are not confused.
- The page on Lean said that a comparison was made "by hand". An AI system made it by reading both texts.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0018](research/OAMD-2026-0018/): A short machine-checked proof of the edge bound for bipartite graphs with a unique minimum dominating set

**Version 6, 2026-12-25** ([files of version 5](https://github.com/oamd-org/research/tree/OAMD-2026-0018-v5/research/OAMD-2026-0018))

- The page on the reviews said about the review of the mathematics: “Version 2: a new session compared every changed sentence with the theorem and the Lean statement and passed the corrected text.” That was wrong or not exact. It now says: “Version 2 only removed a dead link, which a new session checked.”
- The page on the reviews said about the review of the mathematics: “Version 4 changes one sentence on the page about earlier work, which it checked.” That was wrong or not exact. It now says: “Version 5 adds a condition. The new session had passed version 4 without it.”
- The page on the reviews said about the review of earlier work: “This session found that others had already refuted the conjecture in June 2026 and posted a formula for the exact maximum on 2 December 2026, and that the bound itself goes back to a paper of 2002.” That was wrong or not exact. It now says: “This session found that others had already refuted the conjecture in June 2026 and posted a formula for the exact maximum on 2 December 2026, and that our main step goes back to a paper of 2002.”
- The page on the reviews now also says that the review of earlier work had missed the condition that version 5 adds.
- The page on the reviews said about the independent proof: “It pointed out that the printed formula also has a sign that disagrees with the source's own construction.” That was wrong or not exact. It now says: “It pointed out that the printed formula differs from the source's own construction in two signs.”
- The page on AI systems now says that later versions contain corrections by other AI sessions.
- The page on AI systems said that the sessions that checked the study had no part in the research. That was not exact: each of them supplied something that is now in the study. The page now says what came from each of them. For the models of these sessions it now refers to the page on the reviews.
- No theorem, proof or Lean statement changed.

**Version 5, 2026-12-25** ([files of version 4](https://github.com/oamd-org/research/tree/OAMD-2026-0018-v4/research/OAMD-2026-0018))

- The summary of the paper left out the condition γ ≥ 2, and two sentences in it were false without it. They said that for n ≥ 5γ−4 the exact maximum is ⌊(n−γ+1)²/4⌋, and that Lean checks that this number is attained. For γ = 1 this is wrong: the only such graphs are stars, with n−1 edges, and for n = 5 the formula gives 6 instead of 4. The introduction and the page on earlier work had the same fault. All three now state the condition. Theorem 2 and the Lean statement always had it.
- The paper said that the formula posted by FlareZ123/sniper implies our upper bound for graphs without isolated vertices. That formula is for γ ≥ 2 only, and the paper now says so and adds the easy case γ = 1.
- The short summary and the list of what Lean checks now repeat that the graph has only one smallest dominating set.
- No theorem, proof or Lean file changed.

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0018-v3/research/OAMD-2026-0018))

- The page on earlier work said that the bound is attained exactly when n is at least 5γ−4. This rests on a formula by others whose proof we did not check. The paper said so, and this page now says it too.
- No theorem, proof or Lean file changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0018-v2/research/OAMD-2026-0018))

- The page on Lean said that we compared the formal statements with the text or the source "by hand". A reader could think that a person did this. AI systems did it by reading both, and the page now says so.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0018-v1/research/OAMD-2026-0018))

- The DOI that we gave for reference [10], a 2013 article by Gao and Hou, does not work. We removed the link and say so. Journal, volume and pages are unchanged.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0019](research/OAMD-2026-0019/): Disconnected saturated hosts for patterns of minimum degree at least three

**Version 5, 2026-12-25** ([files of version 4](https://github.com/oamd-org/research/tree/OAMD-2026-0019-v4/research/OAMD-2026-0019))

- The page on the use of AI said that the session that led the study wrote the text. That session wrote only the first version, and some passages on earlier work in it were worded by the session that checked the literature. Other AI sessions wrote the corrections in versions 2 to 4. The page now says so.
- No theorem, proof or Lean statement changed.

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0019-v3/research/OAMD-2026-0019))

- Three sentences left out a condition and were false as worded. The summary of the paper did not say that a host must have at least one edge. Without an edge, two or more vertices that are too few for an edge would already be a host in separate pieces. In the list of what Lean checks, one item now says that the least order concerns disconnected hosts, and another that the pattern must be connected. The theorem, its lemmas and the Lean statements always had these conditions.
- The worked example credited the theorem with more than it says. That no smaller disconnected host exists for this pattern follows from Lemma 2, and the statements on orders 16 and 17 are about connected patterns. The text now says so.
- The text now says that the file with the restated theorems, Audit.lean, covers the value 2h−2s only for edges of four or more vertices. For edges of three vertices it is proved in Main.lean only.
- No theorem, proof or Lean file changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0019-v2/research/OAMD-2026-0019))

- The conditions on the degrees that imply our lower bound were credited to Guo, Wang, Cai and Li. That paper quotes them from an earlier one by Liu, Meng and Tian. The text now names Liu, Meng and Tian first. We did not open their paper.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0019-v1/research/OAMD-2026-0019))

- The page on the use of AI said that all reviews ran on Claude Opus 5.6. The session that proved the claims again without seeing our proof ran on Claude Opus 5.5. The page now says so.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0021](research/OAMD-2026-0021/): Polyak's heavy ball fails from rest in one dimension from 9 + 4√5 on

**Version 5, 2026-12-25** ([files of version 4](https://github.com/oamd-org/research/tree/OAMD-2026-0021-v4/research/OAMD-2026-0021))

- The PDF did not say that no human has reviewed the study. It says so now.
- Section 9 said that we do not know whether the distance to the lowest point can grow exponentially in one dimension. This was out of date. OAMD-2026-0061 shows that it can for every condition number above 73.01 and that every run is bounded up to 9 + 4√5. The text now says this, and which values are open.
- Section 3 said that rounding errors push the run of the example off its cycle after roughly 150 steps. This depends on the order of the operations. In our program it happens at step 174. The text now says so and names the program.
- The summaries answered the question with yes and did not say that this already follows from known cycles by a short argument. They say so now.
- Credit added: the three-point cycles in one variable already follow from a paper of Seiler and Carrasco of 2020, reference [9]. As sources for every condition number above 9 + 4√5 the text had named only papers of 2026.
- The lists of what Lean does not check left out our short arguments in Sections 8 and 9. They name them now.
- The statement on the AI systems said that one session wrote the text. This holds for the first version only, and the statement now says so.
- No theorem, proof or Lean file changed.

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0021-v3/research/OAMD-2026-0021))

- The study said that only the approach from rest is new. A later check showed that failure from rest follows from the three-point cycles that were already known, by a short argument that we found nowhere in print. The text now gives this argument and claims as new only the explicit formula, with the approach to a three-point cycle at the end point too. Section 9 said that we do not know whether runs from rest reach attracting three-point cycles. The new argument shows that they can, and Section 9 now says so. The study is therefore a note now, not a candidate discovery.
- The statement on the AI systems named one model for the checks of all studies. It now names the model for the checks of this study only.
- No theorem, proof or Lean file changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0021-v2/research/OAMD-2026-0021))

- Section 9 named two questions that this study leaves open: whether a whole interval of starts can fail for every condition number from 9 + 4√5 on, and whether runs can be unbounded in one dimension. The later study OAMD-2026-0061 treats both. The text now says what it shows.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0021-v1/research/OAMD-2026-0021))

- The page on Lean said that we compared the formal statements with the text or the source "by hand". A reader could think that a person did this. AI systems did it by reading both, and the page now says so.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0022](research/OAMD-2026-0022/): The slowest fair coupon collector: a Lean check of a known theorem

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0022-v3/research/OAMD-2026-0022))

- The last sentence of Section 4 said that no scheme with unequal probabilities but equal treatment of all coupons is slower. We prove this only when a Steiner system with the right parameters exists. The text now states this condition, and it says that otherwise we make no comparison with the slowest fair family.
- The summary said that the question stays open where no Steiner system exists, apart from trivial and very small cases. It now speaks of the exact answer, because the paper [6] gives the largest expected value approximately in many of these cases.
- The formula shown with the title left out that the bound is for fair families. It says so now.
- The statement on the AI systems said that one session wrote the text. This holds for the first version only, and the statement now says so.
- No theorem, proof or Lean file changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0022-v2/research/OAMD-2026-0022))

- The text said that the question stays open where no Steiner system exists. For the exact maximum this is right, but Theorem 4.1 of the paper [6] already gives the largest expected value approximately in many of these cases, when the number of coupons is large. The text now says so.
- The list of what [6] proves beyond our theorem now also names its results on the fastest schemes and one more small case.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0022-v1/research/OAMD-2026-0022))

- The page on Lean said that we compared the formal statements with the text or the source "by hand". A reader could think that a person did this. AI systems did it by reading both, and the page now says so.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0023](research/OAMD-2026-0023/): A conjectured Schwarzian norm fails: by known theorems for n ≤ 3, and by a Lean-checked proof for n ≥ 4

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0023-v3/research/OAMD-2026-0023))

- Section 3 said that for n = 4 and larger n one has to look away from the origin. The bound there was stated only for functions whose second coefficient is zero, and only n = 4 was compared, so this was not proved. It is true. The bound holds for all functions of the class, by Theorem 2 of the paper with the conjecture. The text now says so, gives a short direct proof, and compares all n from 4 on.
- The lists of what Lean does not check now name this proof.
- The statement on the AI systems said that one session wrote the text. This holds for the first version only, and the statement now says so.
- No theorem, no other proof and no Lean file changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0023-v2/research/OAMD-2026-0023))

- Section 9 and the page on earlier work said that the functions of Section 4 with α = 1 are the maps onto parallel strips, and the only convex functions with the value 2 at a point of the disc. Both statements are true only up to rotation. The text now says so.
- The inequality for the coefficients of convex functions that the upper bound uses is now credited to Hummel, with a shorter proof by Trimble, as in the paper of Chuaqui, Duren and Osgood.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0023-v1/research/OAMD-2026-0023))

- The page on Lean said that we compared the formal statements with the text or the source "by hand". A reader could think that a person did this. AI systems did it by reading both, and the page now says so.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0024](research/OAMD-2026-0024/): The zero forcing number of every power of a rectangular grid

**Version 7, 2026-12-26** ([files of version 6](https://github.com/oamd-org/research/tree/OAMD-2026-0024-v6/research/OAMD-2026-0024))

- Section 5 said: “Define monic polynomials q\_0, q\_1, … with q\_t of degree t by the Gram-Schmidt rule”. It did not say where the list ends, so the definition was wrong. From q\_(n+1) on the rule divides zero by zero, even for the sequences that the proof uses, and for other sequences this can happen earlier. The text now defines only q\_0 to q\_n. If a denominator is zero, the construction stops, and the sequence is not good for n. The proofs use no other polynomials. GPT-6.3 Astra, a model of the second AI family, found this on 25 December 2026 when it read version 6.
- The page on Lean now says how the formal definition treats a zero denominator, and why it gives the same good sequences. The page on the AI systems now names the GPT session.
- No theorem, proof or Lean file changed.

**Version 6, 2026-12-25** ([files of version 5](https://github.com/oamd-org/research/tree/OAMD-2026-0024-v5/research/OAMD-2026-0024))

- The page on the reviews said about the review of the mathematics: “It asked for no changes.” That was wrong or not exact. It now says: “It required no changes.”
- The page on the reviews said about the review of the mathematics: “Version 2: a new session compared every changed sentence with the theorem and the Lean statement and passed the corrected text.” That was wrong or not exact. It now says: “Version 2: a new session checked the changed sentences against the theorems and the source and passed the corrected text.”
- The page on AI systems said that the sessions that checked the study had no part in the research. That was not exact: at least one of them supplied something that is now in the study. The page now says so.
- No theorem, proof or Lean statement changed.

**Version 5, 2026-12-25** ([files of version 4](https://github.com/oamd-org/research/tree/OAMD-2026-0024-v4/research/OAMD-2026-0024))

- The text said, on the basis of a computation, which part of the lower bound follows from known theorems. It now gives the short argument for this part, which is k at most l - b + 2 for a grid with b rows and l columns, b at most l. It also says that the argument through the pathwidth cannot give more.
- The text counted the lower bound as new for all k from 2 on when the grid has at least four rows and four columns. That was too much. For all but the b - 3 largest values of k below l it follows from known theorems, and the text now says so everywhere.
- The page on earlier work said that the manuscript of J. Budnitz came ten days before our first version. The number was false: the dates are 14 and 25 December. The page now says only that the manuscript came before.
- The page on the AI systems now says that its account is of the first version, and that other AI sessions made the later corrections.
- No theorem, proof or Lean file changed.

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0024-v3/research/OAMD-2026-0024))

- For grids with two rows, and for three rows with k at least 2, J. Budnitz had proved the formula and the result on matrices before us, in a manuscript of 14 December 2026 on GitHub. We had missed it. The text now credits it, and it claims the lower bound as new only for k at least 2 and grids with at least four rows and four columns.
- The statement on the AI systems named one model for the checks of all studies. It now names the model for the checks of this study only.
- No theorem, proof or Lean file changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0024-v2/research/OAMD-2026-0024))

- Abiad, Flagg, Ghasemi Nezhad and Zeijlemaker say that their values for powers of paths and cycles can be read off from earlier work on matrices. We had credited these values to them alone. The text and the page on earlier work now say it as they do.
- The page on earlier work now says that Theorem 3 was known for grids with one row.
- A comment in the check program described the search in the wrong order, and the text called an example "the smallest case", which it is not. The program itself and its results were right.
- The page on Lean said that we compared the formal statements with the text or the source "by hand". A reader could think that a person did this. AI systems did it by reading both, and the page now says so.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0024-v1/research/OAMD-2026-0024))

- Section 1 stated the minimum rank problem without the condition that the other entries must not be zero. As written, the answer would have been 0. The condition is now there. Theorem 3 always had it.
- We said that others had noticed that the printed conjecture fails for all grids with more rows than columns. They recorded one such grid, with three rows and two columns, and the text now says so.
- Section 10 now credits the bound by the pathwidth to Aazami and to Barioli and coauthors, and it describes correctly which cases two known routes do not reach: the largest values of k, also on long grids.
- Two slips: the source mentions power dominating sets, not power networks, and Section 9 spoke of pictures that do not exist.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0025](research/OAMD-2026-0025/): Which eigenvalues can fill the eccentricity spectrum of a graph?

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0025-v3/research/OAMD-2026-0025))

- The PDF did not say that AI systems produced this work and that no human has reviewed it. It says so now.
- Section 3 calls the board with 16 squares the smallest square board with the property. The claim is right, but the reason was incomplete, because only the board with 9 squares was compared. The boards with 4 squares and with 1 square are now included, and the test program computes the case of 4 squares.
- Step 1 in Section 5 and the headline formula left out that the graphs must be connected. The word is now there. Every graph used in the proof is connected, so the proof was not affected.
- The statements of the theorems and the Lean files are the same.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0025-v2/research/OAMD-2026-0025))

- The text said that the study of large multiplicities for this matrix begins, as far as we know, with a paper of 2024. An earlier paper by J. Wang, X. Lei, M. Lu, S. Sorgun and H. Küçük, on arXiv since 2021, already has such a result. The text now names it.
- That paper also gives the multiplicity of the eigenvalue 0 for paths, which Section 5 uses as an example. The credit was missing.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0025-v1/research/OAMD-2026-0025))

- The page on Lean said that we compared the formal statements with the text or the source "by hand". A reader could think that a person did this. AI systems did it by reading both, and the page now says so.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0026](research/OAMD-2026-0026/): Four random points and three moments

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0026-v2/research/OAMD-2026-0026))

- Section 8 quotes the density of the skewness of four normal observations, but left out its range. The formula holds only for values between −2/√3 and 2/√3, as the cited paper says, and the density is 0 outside. Both are now in the text and in the comment of the numerical check. The short derivation in that section uses the density only near 0 and is not affected.
- The summaries spoke of bounds for every ε up to 1/100. They now say that ε is positive, as the theorem does. The headline formula and the one-line text now say that they are meant for ε tending to 0.
- The statement on the AI systems said that one session prepared this edition. That is true for the first version only, and the statement now says so.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0026-v1/research/OAMD-2026-0026))

- The page on Lean said that we compared the formal statements with the text or the source "by hand". A reader could think that a person did this. AI systems did it by reading both, and the page now says so.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0027](research/OAMD-2026-0027/): The first free coefficient of alpha-convex functions for nonpositive alpha

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0027-v3/research/OAMD-2026-0027))

- The remark on reciprocals now says that the reciprocal functions have no zeros. The definition in the cited paper of Ali and Ravichandran asks for this, but the text did not mention it at that place.
- The list of what Lean does not check left out the remark on reciprocals. It is now there.
- The statement on the AI systems said that one session prepared this edition. That is true for the first version only, and the statement now says so.
- No theorem, proof or Lean file changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0027-v2/research/OAMD-2026-0027))

- This note uses a statement of OAMD-2026-0002 on which expressions occur for alpha < -2. The text credited it to that study alone. It is a short consequence of a classical theorem of Marx and Strohhäcker, and the text now says so.
- The statement on the AI systems named one model for the checks of all studies. It now names the model for the checks of this study only.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0027-v1/research/OAMD-2026-0027))

- Two sentences used "he" for the author of a cited paper, whose pronouns we do not know. They now use the name or speak of the paper.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0028](research/OAMD-2026-0028/): Frobenius monoid algebras whose character sets are not ideals

**Version 6, 2026-12-26** ([files of version 5](https://github.com/oamd-org/research/tree/OAMD-2026-0028-v5/research/OAMD-2026-0028))

- The page on Lean said in its table: “Elements killed by all nonunits lie in one orbit”. That was false. The zero is killed by all nonunits too, and it is an orbit of its own. The condition that the algebra is Frobenius was missing as well. The row now says: “If the contracted algebra is Frobenius, any two nonzero elements killed on the right by all nonunits lie in the same right G-orbit”. The proof of Proposition 3 and the Lean statement had both conditions already.
- Another row of this table said: “Left and right orbits agree”. Without conditions that is false, for example for the monoids of Theorem 1 if G has more than one element. The row now says: “If the contracted algebra is Frobenius and mG ⊆ Gm for every m, then Gm = mG for every m”. Theorem 2 and the Lean statement had these conditions already.
- The page on Lean also said: “Part (d) is stated as: some m \* g is different from h \* m for all units h.” That was false for the group with one element. The sentence now says “if G is nontrivial”, which means that G has more than one element. Theorem 1(d) and the Lean statement had this condition already.
- In the proof of Theorem 1, Step 2, the text said: “The only case in which both sides change an element is h·gs·k=(hgk)s.” That was false, because in a product of three units both sides can change the middle one too. The text now says that three units associate by the group law, and that among nonunits only elements of type s can be changed by both actions.
- After the proof of Theorem 2 the text said: “The proof uses that G is cyclic only once: conjugating by x turns a unit k into a power of k.” That was wrong, because x need not have an inverse, and then one cannot conjugate by it. The text now says that, together with Step 1, cyclicity gives for each x in M an integer t such that kx = xk^t for every k in G.
- GPT-6.3 Astra found four of these five sentences when it read the study on 25 December 2026. The session that reviewed the mathematics found the one on left and right orbits. The page on the AI systems now says so.
- No theorem and no Lean file changed.

**Version 5, 2026-12-25** ([files of version 4](https://github.com/oamd-org/research/tree/OAMD-2026-0028-v4/research/OAMD-2026-0028))

- The page on the reviews said about the review of the mathematics: “This session re-derived both theorems and the proposition for arbitrary finite groups and found no gaps.” That was wrong or not exact. It now says: “This session re-derived both theorems and the proposition and found no gaps.”
- The page on the reviews said about the review of the mathematics: “It rebuilt the smaller example of the earlier public answer and confirmed that it works.” That was wrong or not exact. It now says: “It rebuilt the 14-element example of the earlier public answer and confirmed that it works.”
- The page on the reviews said about the review of earlier work: “The study was then reduced to what the issue does not contain, credits it, and is published as a note.” That was wrong or not exact. It now says: “The study was then reduced to two theorems that the issue does not contain, credits it, and is published as a note. Its Proposition 3 is in the issue for abelian unit groups, and the study says so.”
- The page on the reviews said about the independent proof: “The first confirmed an earlier version with larger examples. The second was given the final statements and confirmed them with its own proofs for all finite groups, and checked the example by computer for 14 groups, nonabelian ones included.” That was wrong or not exact. It now says: “The first confirmed Theorem 2 and an earlier Theorem 1 with larger examples. The second proved the final Theorem 1 and Proposition 3 again for all finite groups and checked the example by computer for 14 groups, nonabelian ones included.”
- The statement on the AI systems said that the sessions that checked the study had no part in the research. That was not exact: two of them proposed wording that the text uses. The statement now says where. For the models of these sessions it now refers to the page on the reviews.
- No theorem, proof or Lean statement changed.

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0028-v3/research/OAMD-2026-0028))

- The section on limits said that we say nothing about noncyclic groups, except one, in the restricted reading. The statement on the AI systems mentions a result about them that is left out. The section now says so, and that we do not claim this result here.
- The statement on the AI systems now makes clear that one session wrote the first version only, and that the result left out was in an unpublished earlier version.
- No theorem, proof or Lean file changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0028-v2/research/OAMD-2026-0028))

- The one-line summary said "every finite group". The statement about characters is empty for a group that has only the constant character. The summary now says "with nontrivial characters". Theorem 1 is stated for every finite group, but its part (c) says nothing about a group without such characters.
- The section on credit now says that the use of a cyclic group in Theorem 2, moving a unit past an element as a power of the generator, is already in the source.
- The statement on the AI systems named one model for the checks of all studies. It now names the model for the checks of this study only.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0028-v1/research/OAMD-2026-0028))

- The page on Lean said that we compared the formal statements with the text or the source "by hand". A reader could think that a person did this. AI systems did it by reading both, and the page now says so.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0029](research/OAMD-2026-0029/): When are the bounds for alpha-convex functions of negative order sharp?

**Version 5, 2026-12-25** ([files of version 4](https://github.com/oamd-org/research/tree/OAMD-2026-0029-v4/research/OAMD-2026-0029))

- The page on the reviews said about the review of the mathematics: “This session re-derived the theorems on negative parameters, the example with a complex parameter and the exact range in which the estimate is sharp, and compared the Lean statements with the text.” That was wrong or not exact. It now says: “This session re-derived the theorems on negative parameters, the two worked examples and the exact range in which the estimate is sharp, and compared the Lean statements with the text.”
- The page on the reviews said about the review of earlier work: “This session read Dziok's papers of 2013 and 2014, which already state one of the estimates and wrongly claim that it is always sharp.” That was wrong or not exact. It now says: “This session read Dziok's paper of 2013 and its correction of 2014. The paper already states two of the bounds and wrongly claims that they are always sharp.”
- The page on the reviews said about the review of earlier work: “For version 3 it checked in the sources that two statements first presented as new are short consequences of classical theorems.” That was wrong or not exact. It now says: “For version 3 the session checked, in two papers that quote the classical theorems, that two statements first presented as new are short consequences of them.”
- The page on the reviews said about the review of earlier work: “Two older papers could not be read.” That was wrong or not exact. It now says: “Four older papers that may contain parts of this study were not read. Several others the session knew only by title or by a short review.”
- The statement on the AI systems said that the sessions that checked the study had no part in the research. That was not exact: two of them supplied passages in the section on prior work. The statement now names these passages. For the models of these sessions it now refers to the page on the reviews.
- The text called part (c) of Theorem 5 new for all β between 1 and 3/2. This part says that the estimate is not sharp when the modulus of 1−λ is small. For β above 4/3 it follows quickly from known results. The text now says so, gives the argument, and calls only the case 1 < β ≤ 4/3 new.
- The page on earlier work gave two different ranges of β for this result. Both places now say 1 < β ≤ 4/3. The page now also says plainly that no discovery is claimed.
- No theorem, proof or Lean statement changed.

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0029-v3/research/OAMD-2026-0029))

- The section on open questions said that for α between −2 and −1 we do not know the maximum in Theorem 4 for any non-real λ with |3−4λ| < 1. This was misleading. An estimate in Step 6 of our own proof also gives the maximum for some of these λ. The section now says for which, and names only the others as open.
- The page on what may be new still listed some results that follow quickly from classical theorems, without saying that we do not call them new. It now says so and names the parts that may be new. The section on earlier work now says that the case α ≤ −2 of Theorem 2 follows quickly from Theorem 1. It called part (d) of Theorem 4 new as a whole. Its extremal functions were known, and its upper bound follows quickly from a bound of Dziok (2013), the classical bound for starlike functions and a convexity argument. The text now says so and no longer calls part (d) new.
- That page now also describes a paper of Ali and Ravichandran (2010) on a class that is related by taking reciprocals. It answers none of the questions treated here.
- The label changed from candidate discovery to verified note, because known theorems quickly give the main result. Two smaller results may be new; the page on earlier work names them.
- The statement on the AI systems now makes clear that one session wrote the first version only.
- No theorem, proof or Lean file changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0029-v2/research/OAMD-2026-0029))

- The study presented the end point alpha = -2 of Theorem 1 and the case beta < 0 of Theorem 5 as new. A later check showed that both follow quickly from classical theorems, one of Marx and Strohhäcker and one of Suffridge. We found neither result in print, but the main step for beta < 0 is a lemma of Ruscheweyh (1977) in another form. The text now says so and gives the arguments. It also no longer calls new the maximum of |γ₂| in Theorem 3 and the existence of extremal functions in part (a) of Theorem 4, because both follow quickly from Theorem 1 and classical facts.
- The statement on the AI systems named one model for the checks of all studies. It now names the model for the checks of this study only.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0029-v1/research/OAMD-2026-0029))

- The introduction in plain words spoke of any analytic function. The bounds it names hold only for functions that are one-to-one. The word is now there.
- The text said that two steps of the proof "only" give an upper bound of 1 in a range that this study leaves open. They give a little more in part of it. The word is gone.
- A proof step is now explained more precisely. The proof that certain coefficients are not zero now gives the reason.
- No theorem and no Lean file changed. The argument of the proof is the same.

### [OAMD-2026-0030](research/OAMD-2026-0030/): The accuracy factor of path-dependent quadratic Lyapunov functions is attained

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0030-v2/research/OAMD-2026-0030))

- A remark in Section 4 said that the words in inequality (1) list the next M letters. That was false for M of two or more: they list them in reverse order, so the last letter of the word is used first. The text now says this. No proof uses the remark.
- The list of what is only written, and not checked by Lean, left out two remarks in Section 2 on the pair X, Y without the identity. It now names them.
- The summary did not say that the statement on two by two matrices is about real matrices. It now does. The theorem itself was right.
- The page on earlier work listed a conference paper of 2020 by Della Rossa, Pasquini and Angeli as unread. It has been searched since then, and the page says what was found: it has no accuracy factor.
- Reference [8] now has its volume and article number.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0030-v1/research/OAMD-2026-0030))

- The section on credit said that the certificates come from the paper that asks the question. They are older. That paper itself names a paper of Lee and Khargonekar (2009), one of Lee and Dullerud (2006) and one of Daafouz and Bernussou (2001), and the section now says so.
- One step of the proof of Theorem 3(b), that only parallelograms have the largest distance from an ellipse, is a classical theorem of John (1936) and Behrend (1937). The text had no credit for it. It has one now, with a new reference [8].
- The statement on the AI systems named one model for the checks of all studies. It now names the model for the checks of this study only.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0031](research/OAMD-2026-0031/): An exact gain curve for a switched linear system, and a gain jump in the plane

**Version 5, 2026-12-25** ([files of version 4](https://github.com/oamd-org/research/tree/OAMD-2026-0031-v4/research/OAMD-2026-0031))

- The page on the use of AI said that the session that found the proofs also wrote this text. It wrote the first version. Other AI sessions corrected some sentences before the first publication, and they wrote the corrections in versions 2 to 4. The page now says so.
- The same page said that the sessions that checked the study had no part in the research. There is one exception: the session that proved the claims again without seeing our proof suggested Example 5. The page now names it there too.
- No theorem, proof or Lean statement changed.

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0031-v3/research/OAMD-2026-0031))

- One printed decimal in the proof for Example 5 was wrong. The slope is -0.2833..., not -0.2834.... The proof only needs that it is not zero.
- No theorem, proof or Lean file changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0031-v2/research/OAMD-2026-0031))

- One sentence was wrong and one was misleading. The worked example said that 0.7241 is the square of 0.8509. The last digit of the rounded numbers does not agree. The text now says that the ratio is one over the square of the hyperbolic sine of 1, which is the square of the gain.
- The text said that two of the three modes of Theorem 2 are not observable. In fact none of the three is.
- The statement on the AI systems named one model for the checks of all studies. It now names the model for the checks of this study only.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0031-v1/research/OAMD-2026-0031))

- The text said that one property can be checked "by hand". A reader could think that a person did this. It now says that a pocket calculator is enough to check it.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0032](research/OAMD-2026-0032/): For universally free numerical semigroups the Graver basis is the universal Markov basis

**Version 6, 2026-12-25** ([files of version 5](https://github.com/oamd-org/research/tree/OAMD-2026-0032-v5/research/OAMD-2026-0032))

- The page on the reviews said about the review of the mathematics: “The summary now says that two equalities, not one, give the conjecture.” That was wrong or not exact. It now says: “The paper now says that two equalities, not one, give the conjecture.”
- The page on the reviews said about the review of earlier work: “It confirmed that two results used in the proofs were proved first in a public GitHub issue of 19 December 2026, as the text says.” That was wrong or not exact. It now says: “It found that two results used in the proofs were proved first in a public GitHub issue of 19 December 2026. The text now says so.”
- The page on the reviews said about the review of earlier work: “It asked for seven corrections of credits, titles and places in the source.” That was wrong or not exact. It now says: “Its first check asked for seven corrections, among them a title and a missing citation.”
- The page on AI systems said that the sessions that checked the study had no part in the research. That was not exact: all three supplied something that is now in the study. The page now says what each of them supplied, and it refers to the page on the reviews, which names the models.
- No theorem, proof or Lean statement changed.

**Version 5, 2026-12-25** ([files of version 4](https://github.com/oamd-org/research/tree/OAMD-2026-0032-v4/research/OAMD-2026-0032))

- The definition of a primitive binomial did not say that zero does not count as a binomial. If zero counted, no binomial would be primitive. The text now says nonzero. The proofs and Lean always used the definition in this sense.
- Lemma 1 now says that its finite set is nonempty and consists of positive integers.
- The text described some random tests as larger than they are. It spoke of 900 and of 150 random sets, but these are runs, and some sets occur more than once. In the 150 runs for Lemma 4 the set has only two elements 144 times. Sections 4.6 and 5 now say so, and the test program prints these numbers.
- Section 5 now says that the count 170 of the test program is that of the universal Markov basis, and that the program does not compute a Graver basis.
- The page on Lean listed Lemma 2 as checked. Lean checks only the direction that the proofs use. The page and Section 5 now say so. The page also says now that the first two parts of Lemma 5 are steps inside a formal proof and not separate statements.
- The page on the AI systems said that one session prepared this edition. Other sessions made the last corrections to the first version and all corrections in later versions. The page now says so.
- No theorem and no Lean file changed. The proofs are the same.

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0032-v3/research/OAMD-2026-0032))

- The last remark of Section 4.7 gave a wrong reason why the four-generator argument fails for five generators. The chain comes from the condition on the Betti degrees, not from the two equal smallest entries.
- No theorem, proof or Lean file changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0032-v2/research/OAMD-2026-0032))

- The equality of the universal Gröbner basis with the set of circuits was presented as new. For numerical semigroups it is a short consequence of Theorem 3.17 of the source, and the text now says so.
- The page on earlier work said that Conjecture 3.15 follows quickly from published work, and the summary said that Conjecture 5.4 follows with published results. Both also need the triple criterion, which was proved in a public GitHub issue. The wording is now corrected.
- The page on the use of AI said that everything after the first part of the research ran as Claude Opus 5.5. The last corrections ran as Claude Opus 5.6 again. The page now agrees with the records.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0032-v1/research/OAMD-2026-0032))

- The page on the use of AI said that all reviews ran on Claude Opus 5.6. The session that proved the claims again without seeing our proof ran mostly on Claude Opus 5.5. The page now says so.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0034](research/OAMD-2026-0034/): The circular von Neumann–Jordan constant of the complex ℓₚ plane

**Version 5, 2026-12-25** ([files of version 4](https://github.com/oamd-org/research/tree/OAMD-2026-0034-v4/research/OAMD-2026-0034))

- The page on the reviews said about the review of the mathematics: “The formal theorem covers the whole result. It asked for no changes.” That was wrong or not exact. It now says: “Lean covers the whole result. The session asked for two changes in version 3.”
- The page on the reviews said about the review of earlier work: “The study was cut down to the one theorem for which it found no earlier proof.” That was wrong or not exact. It now says: “One theorem was left. This session missed that it follows from a known one.”
- The page on AI systems said that the sessions that checked the study had no part in the research. That was not exact: two of them supplied something that is now in the study. The page now says what. It no longer names the model of these sessions itself but refers to the page on the reviews, which does.
- No theorem, proof or Lean statement changed.

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0034-v3/research/OAMD-2026-0034))

- Section 1 defined the constants for every complex normed space and said that 1 lies between them. For the zero space this was false, because it has no quotient at all. The text now excludes this space. Theorem 1 was not affected.
- Section 5 defines a modulus with an exponent q and did not say that q must be positive. The 1988 paper of Pavlović does. The text now says so, and it states the remark on what may have been meant for 0 < q ≤ p ≤ 2.
- The summary and Section 2 now name the range of the result: all finite p ≥ 1.
- The page on the AI systems said that one session prepared this edition. That was true only of the first version. Other AI sessions made the later corrections, and the page now says so.
- No theorem, proof or Lean file changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0034-v2/research/OAMD-2026-0034))

- The study called its theorem a candidate discovery. The main inequality in the proof is a case of a classical theorem on rearrangements that goes back to Lorentz (1953), so the theorem is a short consequence of it. The text now says so, and the study is now called a note.
- Section 9 now says that a later study in this collection, OAMD-2026-0066, gives the constant for p = 1 in every dimension.
- The statement on the AI systems named one model for the checks of all studies. It now names the model for the checks of this study only.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0034-v1/research/OAMD-2026-0034))

- The text called two numbers "the upper bounds known before". Older theorems together give closer bounds, as Section 6 of the study says itself. Sections 1 and 3 now say so too, and Section 1 names the better lower bound for p = 1 in the source.
- Section 5 now says that the modulus it uses was introduced by Davis, Garling and Tomczak-Jaegermann (1984). Pavlović names them in his paper. Our text had left this out.
- A proof step is now explained more precisely. For p between 1 and 2 the text said that every inequality changes direction. Three auxiliary inequalities do not, and the text now names them.
- Some words suggested that a person had checked a calculation by hand. No person did. The one-line description no longer uses a name that it does not explain, and Section 9 now says what this study leaves open, not what is unknown.
- No theorem and no Lean file changed. The argument of the proof is the same.

### [OAMD-2026-0035](research/OAMD-2026-0035/): Edge-count counterexamples to an Ore-type conjecture on Berge cycles stop at nine vertices

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0035-v2/research/OAMD-2026-0035))

- The page on the use of AI listed only the work on the first version. It did not say that another AI session wrote the corrections in version 2. It now says so.
- The same page said that separate Claude Opus 5.6 sessions check every edition of OAMD. That was false. Some checks of other studies ran as Claude Opus 5.5. The page now names the model for the checks of this study only.
- The lists of what Lean does not check now name the remark in Section 2 that the bound on the size of the edges is needed.
- The proof of Theorem 2 now says at its start that every edge of the hypergraph has at most three vertices. The proof always used this.
- No theorem, no step of a proof and no Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0035-v1/research/OAMD-2026-0035))

- The headline formula left out that every edge has at most three vertices. Without this condition it was false for every n ≥ 10: the hypergraph whose only edge contains all n vertices satisfies the degree condition. The formula now names the condition. Theorems 1 and 2 always had it.
- The sentence that joins the two theorems, the page on Lean and the page on earlier work now name the same condition.
- The introduction quoted Ore's theorem without its condition that the graph has at least three vertices. The condition is now there.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0037](research/OAMD-2026-0037/): When are the largest p-singular families of GL(n,q) Sylow translates?

**Version 6, 2026-12-25** ([files of version 5](https://github.com/oamd-org/research/tree/OAMD-2026-0037-v5/research/OAMD-2026-0037))

- The page on the use of AI listed only the work on the first version. It did not say that other AI sessions wrote the corrections in versions 2 to 5. It now says so. It also says that the session that reviews the mathematics proposed the wording of some passages of the first version.
- In the table of what Lean checks, the row for Step 1 spoke of a central element of any finite group. As worded this was false. The Lean theorem needs a central element that is not 1 and whose order is not divisible by p, in a group whose order is divisible by p. The table now says so. The paper uses this step only for scalar matrices other than 1 with n at least 2. They always meet these conditions, so Theorem 1 is not affected.
- The list of what Lean does not check now names the same condition on the order of the central element.
- Five places in the comments of the file Main.lean left out a condition and were false as worded. The comment above the theorem for Step 1 left out that p must divide the order of the group. Another one called 1 the only scalar over the field with two elements. It is the only one that is not zero. The comment above the theorem on all other cases and one heading left out that n must be at least 2. The introduction of the file left out that p is 2 in the line on symmetric groups.
- No theorem, proof or Lean statement changed.

**Version 5, 2026-12-25** ([files of version 4](https://github.com/oamd-org/research/tree/OAMD-2026-0037-v4/research/OAMD-2026-0037))

- The PDF did not say that no human has reviewed the work. It now says so under the title. The online text always did.
- The summary at the start of the paper left out the condition that n is at least 2. For n = 1 the description is true for every q. The condition is now there. Theorem 1 always had it.
- The example with 64 matrices said that a 1 in row 1, column 2 alone makes the order of a matrix even. As a statement about all matrices this was false. It holds for the matrices of the example, which fix the first unit vector and send the second one to itself plus a multiple of the first. The text now says so. Step 2 of the proof always had this condition.
- The lists of what Lean does not check left out Lemma 2, which says that scalar factors do not matter. Lean proves only the case that Step 1 uses. The lists now name the lemma.
- No theorem, proof or Lean file changed.

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0037-v3/research/OAMD-2026-0037))

- The page on earlier work described the case n = 2 as a statement about all sets of permutations of the projective line. It holds only for permutations that come from PGL(2,q). The page now says so and gives an example.
- No theorem, proof or Lean file changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0037-v2/research/OAMD-2026-0037))

- The page on the use of AI said that all reviews ran on Claude Opus 5.6. The session that proved the claims again without seeing our proof ran mostly on Claude Opus 5.5. The page now says so.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0037-v1/research/OAMD-2026-0037))

- The page on Lean said that we compared the formal statements with the text or the source "by hand". A reader could think that a person did this. AI systems did it by reading both, and the page now says so.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0038](research/OAMD-2026-0038/): Convex sets of state overlaps and graphs without a K4 minor

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0038-v2/research/OAMD-2026-0038))

- The page on the use of AI did not say that other AI sessions wrote the corrections in version 2, or that reviewers proposed the wording of some passages of version 1. It now says so. It also said that no reviewing session had a part in the research, and the page with the AI reviews said that none of them wrote the study. There is one exception: the last step in the derivation of Theorem 2 from published results, the one for density matrices, came from the session that reviews the mathematics. Both pages now name it.
- The page with the AI reviews said that the label "candidate discovery" stays. That was out of date. The study has been a verified note since version 2, because its main theorem follows in a few lines from published results. The page now says so, and it says that the review of earlier work and the review of the mathematics had both missed this at first.
- The page with the AI reviews also said that two papers state the opposite of Theorem 1. That was worded too strongly. The page now says that they describe the possible values differently, and the text explains the difference.
- No theorem, proof or Lean statement changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0038-v1/research/OAMD-2026-0038))

- Version 1 claimed too much. The main theorem (Theorem 2) follows in a few lines from published results. The text now gives this derivation and says what is left: the inequality for four mixed states (Theorem 3), and the triangle for states with one common eigenbasis. The study is now called a note.
- The abstract of a Zenodo record of Zixuan He of 30 November 2026 announced the test on cycles for pure states (Corollary 4). We had missed it and now credit it.
- A third paper is now named that describes the values of incoherent states differently from Theorem 1.
- The statement on the AI systems named one model for the checks of all studies. It now names the model for the checks of this study only.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0039](research/OAMD-2026-0039/): The best randomized voting rule for the median voter

**Version 6, 2026-12-26** ([files of version 5](https://github.com/oamd-org/research/tree/OAMD-2026-0039-v5/research/OAMD-2026-0039))

- Section 6, on four candidates, said: “If some candidate beats all others, choose it. The cost is at most 3.” It said about the second case: “The cost is at most 3, against the loser as well.” Both sentences about the cost were false. The cost is a distance and has no such bound: if every distance is 4, every lottery costs 4. The proof bounds the cost by 3 times the cost of any candidate. The text now says: “The median distortion is at most 3.” and “The expected median cost is at most 3 times the median cost of any candidate, including the loser.”
- The table of Lean statements said: “Terms between different groups are not negative (Step 4)”. That is false for single terms, which can be negative. The Lean lemma and the proof use only the sum of two opposite terms. The table now says: “For candidates in different groups, the two opposite ordered terms have nonnegative sum (Step 4)”.
- Section 7 said that the inequality for d is equivalent to “the existence of a metric on all points”, and the page on Lean said “the existence of a metric on all voters and candidates”. In the usual sense of the word metric this is false, because two different points then never have distance zero. Here several voters and candidates may stand at the same point. Both places now say pseudometric, as the source does, and explain the word. They also say that it extends d. The old sentences left this out, as the reviewers of version 6 noticed.
- GPT-6.3 Astra, a model of another AI family than the one that prepared and reviewed the earlier versions, found the other faults when it read version 5 on 25 December 2026. The page on AI systems now says so.
- No theorem and no Lean file changed. The argument of the proof is the same.

**Version 5, 2026-12-25** ([files of version 4](https://github.com/oamd-org/research/tree/OAMD-2026-0039-v4/research/OAMD-2026-0039))

- The page on the reviews said about the review of the mathematics: “After one change in the credits it read the changed parts again.” That was wrong or not exact. It now says: “It also checked Part 4 and a new credit, both added later.”
- The page on the reviews said about the review of the mathematics: “No theorem or proof had to change.” That was wrong or not exact. It now says: “No theorem had to change. Version 4 repairs the rule for ties in the proof.”
- The page on the reviews said about the review of earlier work: “This session found that Frank and Lederer had already defined the rule behind the proof and had computed the answer for at most nine candidates.” That was wrong or not exact. It now says: “This session found that Frank and Lederer had the rule behind the proof and a computer result that implies the answer for odd numbers up to 9.”
- The page on AI systems now says that all later versions contain corrections, not only those that it named.
- The page on the reviews did not say that the independent proof was made before Part 4 was added. It now says: “Part 4 was added later and is not covered by this check.”
- The page on AI systems said that OAMD has every study checked by sessions that had no part in the research. That was not exact: in some studies such a session also supplied something that is now in the text. In this study two of them supplied some of the words, and the page now says where. It no longer names the model of these sessions itself but refers to the page on the reviews, which does.
- No theorem, proof or Lean statement changed.

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0039-v3/research/OAMD-2026-0039))

- The theorem says that the lottery depends only on who wins each pairwise vote. The proof decided ties arbitrarily, so this sentence was not proved for votes with ties: the same results could lead to two different lotteries. The proof now decides ties by a fixed list of the candidates. If the linear program has several solutions, it takes one by a fixed rule. The bounds were not affected.
- The PDF did not say that no human has reviewed the study. It now does.
- The page on Lean said that the file Audit.lean restates all four parts of the theorem. That was false for two sentences. That the lottery depends only on the pairwise votes is not in Lean at all, as the page said further down. That the same rankings by m voters are bad for every lottery is proved in the main file only. The page and Section 7 now say so.
- The page on the AI systems said that separate Claude Opus 5.6 sessions check every edition. That was false, because some checks of other studies ran as Claude Opus 5.5. The page now names the model for this study only.
- The same page said that one session prepared this edition. That was true only of version 1. Other Claude Opus 5.6 sessions made the corrections in versions 2 to 4, and the page now says so.
- No theorem and no Lean file changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0039-v2/research/OAMD-2026-0039))

- The text credited the definitions, among them the median cost, to the paper that asks the question. That paper itself credits them to Anshelevich, Bhardwaj, Elkind, Postl and Skowron. The text now does the same.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0039-v1/research/OAMD-2026-0039))

- The source has better bounds than ours for high percentiles, and the factor 4 − 1/m of one of its rules holds for all higher percentiles too, not only for the median. The text left this out. It now gives both facts.
- The text said that the rules in two earlier papers never use a covered candidate. That holds for their rules for the median in general metric spaces, not for all their rules.
- Frank and Lederer studied the same problem for the total distance, but they do not call it a game. The text said that the game is theirs.
- A proof step is now explained more precisely. In Step 6, for the distances above the median, the text gave only part of the reason why the argument of Step 1 still gives the claim.
- The study OAMD-2026-0065, which came later, treats an even number of candidates. The summary and Section 9 now point to it.
- The page on Lean said that we compared the formal statements with the text or the source "by hand". A reader could think that a person did this. AI systems did it by reading both, and the page now says so.
- No theorem and no Lean file changed. The argument of the proof is the same.

### [OAMD-2026-0042](research/OAMD-2026-0042/): The best block coefficient for the average modulus of a sectorial matrix

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0042-v2/research/OAMD-2026-0042))

- Section 2 called c the best coefficient for sums, without a condition. As it stood, this claimed too much. Step 7 proves it for one coefficient that has to work for sums of every number of matrices of every size. Section 2 and Step 7 now say this. The table of Lean statements, the novelty text and the statement on the AI systems have the same condition now.
- The novelty text said that the note does not settle the best constant for a fixed number of matrices. This is true only for fewer matrices than Step 7 uses, for instance one. The text now says so.
- The one-line result and the two short summaries spoke of a sector without saying where its corner is. They now name the sector of Section 1, which has its corner at zero and lies around the positive real axis.
- The statement on the AI systems said that one session prepared the edition. This is true for the first version only.
- No theorem and no Lean file changed. The proofs are the same.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0042-v1/research/OAMD-2026-0042))

- For p = 2, Section 10 gave only a numerical estimate. Another study of this collection, OAMD-2026-0053, determines the best coefficient, and the section now says so.
- The statement on the AI systems named one model for the checks of all studies. It now names the model for the checks of this study only.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0043](research/OAMD-2026-0043/): The price of equal strength under burst erasures

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0043-v3/research/OAMD-2026-0043))

- The one-line result, the summary and Section 1 did not say that bursts are cyclic: a burst may run past the last reading and continue with the first. Section 2, all proofs and the Lean statements count readings in this way. Without this condition the claim that equal strengths always give a worst error above 1/k is false. All these places now have the condition.
- Section 2 has a new example that shows this. It has seven readings in the plane and bursts of three. Every burst that stays inside the list has error exactly 1/2, which is 1/k for this case. A numerical check of the example is new too.
- The size of the extra damage for b = 1 holds for fixed d and k when the bursts get longer and longer. The headline formula and Section 1 left this out, and the summary said only that bursts are long. Now all three say it.
- The text on earlier work now says that the bursts in Kalra's paper do not run past the end of the list, while Singh counts positions cyclically, as this note does.
- The proof of Theorems 1 and 2 used in Step 2 that a certain number is not negative, but gave the reason only in Step 3. The reason now stands in Step 2. The proof of Theorem 4 now says why a constant stays bounded.
- The table of Lean statements left out conditions of Theorem 3, namely that d is at least 2 and r at most n/2, and in the case of one extra reading that d, k and L are at least 2. It now has them.
- No theorem and no Lean file changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0043-v2/research/OAMD-2026-0043))

- Section 12 suggested that the harmonic frame may be the best one for d = 3 and one extra reading. For bursts of length 2 this can fail. The unit vectors, repeated three times, have worst error 1/3 for nine readings, and the harmonic frame has about 0.431. The text now says so.
- The exact order of the extra damage holds for fixed d and k. This condition was missing in one sentence.
- The section on Lean now says that the optimum for d = 2 is checked in the files of an earlier study and not here.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0043-v1/research/OAMD-2026-0043))

- The page on the use of AI said that all reviews ran on Claude Opus 5.6. The first of the two sessions that tried to prove the claims again without seeing our proof ran almost entirely on Claude Opus 5.5. The page now says so.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0045](research/OAMD-2026-0045/): A trust-region step with one line search: the exact guarantee for 3 to 15 convex quadratic constraints, and a lower bound beyond

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0045-v3/research/OAMD-2026-0045))

- The page on the reviews said about the review of earlier work: “This session found that a preprint by Wang had already given the exact value for two constraints.” That was wrong or not exact. It now says: “This session confirmed that a preprint by Wang already has the exact value for two constraints.”
- The page on the reviews said about the review of earlier work: “It read Wang's repository completely.” That was wrong or not exact. It now says: “It read the source of Wang's paper and the program that comes with it completely, but did not run the program.”
- The page on the reviews said about the review of the mathematics: “It asked for four corrections, for example of what the Lean proof covers about attainment.” That was wrong or not exact. It now says: “It asked for four corrections of the first version, for example of what the Lean proof covers about attainment, and for small ones later.”
- The page on AI systems now says that all later versions contain corrections, not only those that it named.
- The page on AI systems said that the sessions that checked the study had no part in the research. That was not exact: two of them also wrote some of the words. The page now says which. It no longer names the model of these sessions itself but refers to the page on the reviews, which does.
- No theorem, proof or Lean statement changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0045-v2/research/OAMD-2026-0045))

- The remark in Section 5 said that the value is the same in every fixed dimension from two on. The proof gives this only for 2 to 15 constraints, and the remark now has this condition. For more constraints the exact value is not known. New in the remark: the limit in Theorem 3 also holds in every fixed dimension from two on.
- Section 5, Step 1 did not give the numbers that prove the case of each m, and it did not say why one number for each m is enough. It now gives the numbers and the reason, and a program checks them in exact arithmetic.
- Section 4, Step 2 has a second, shorter proof of the line lemma. A later AI session found it. Lean checks the first proof.
- The summary now says that the region is bounded, as the problem in Section 1 requires.
- The account of the literature search was out of date. It said that zbMATH was not searched and that Semantic Scholar refused requests. Later AI sessions searched both and found no answer for three or more constraints. The account now says so.
- The statement on the AI systems said that one session prepared the edition. This is true for the first version only.
- No theorem and no Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0045-v1/research/OAMD-2026-0045))

- The credit to Zhonghan Wang for two constraints was too small. The preprint also writes the exact constant with a root of an explicit polynomial. This study proves no such form. The text now says so.
- In Section 5, Step 1, the text spoke of a list of inequalities without saying where it is. It now names the place in the Lean file.
- The sentence on dimension one did not cover the case in which the first step does not move. It now does.
- No theorem and no Lean file changed. The argument of the proof is the same.

### [OAMD-2026-0046](research/OAMD-2026-0046/): Conserved quantities of a fourth-order max recurrence

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0046-v2/research/OAMD-2026-0046))

- Some comments in the Lean files said too much. Such comments are notes for human readers, and Lean does not check them. One said that no relation between the three quantities holds on a certain set. That was false: V₁ is smaller than V₂ there, so max(0, V₁ − V₂) = 0 is a relation that holds. The comment now says what is true: a relation that holds on this set must be zero at all values in a nonempty open set.
- A heading and two comments said that there is no fourth quantity. That was false too, because the sum V₁ + V₂ is another one. The word independent was missing, and all three now have it.
- A comment said, without naming the region, that wherever x − w is at most z every continuous conserved quantity is a function of the three. Outside the region this can be false, for example near the start (10, 9, 8, 7). The comment now names the region. Two comments spoke of open sets where nonempty open sets are meant, and they now say so.
- The page on Lean warned the reader about most of these comments. The warning is no longer needed and was taken out.
- In Section 9, a sentence on the source spoke of the density of these values. After the example before it, this could be read as the values of z and w. The second entries are meant, and the text now says so.
- The note on version 2 said that the abstract of Zixuan He gives the value of the third quantity only inside the key region. More exactly, the abstract defines this quantity for every start, as minus the lower limit of the sequence, and gives a formula without a limit only inside the region. For starts that are not periodic it also describes a computation in finitely many steps, as Section 2 says, and this includes starts with z = 0 or x = w.
- The page on the AI systems now says that the session named there wrote the first version of the text. The word independent was missing there too.
- The same page said that separate Claude Opus 5.6 sessions check every edition of OAMD, and that they had no part in the research. Neither was exact. Some checks of other studies ran as Claude Opus 5.5. The page now names the model for the checks of this study only. In this study the session that proved the claims again supplied a start, the precise form of one statement and a remark, the session that checked the literature supplied a start in Section 3, and the session that checked the proofs supplied one explaining sentence in Section 7. The page now names all three sessions.
- No theorem, proof or Lean statement changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0046-v1/research/OAMD-2026-0046))

- One sentence on earlier work was false. It said that x, z and w are unchanged each time a sequence returns to the region R. If z = 0 or x = w, a sequence can also meet R with other values of z and w: (5, 2, 0, 3) reaches (5, 4, 2, 5) after 8 steps. The text and the page on earlier work now say what the source shows. The proof does not use the false sentence.
- The subtitle of the paper said that there is no independent fourth quantity on one region. We show this only for continuous quantities, and the subtitle now says so. The text now also says that part (c) covers only quantities that are continuous on the whole space, while the source and Zixuan He allow others.
- The summary said that the abstract of Zixuan He gives the value of the third quantity on the key region. It gives it only inside this region, and the summary now says so.
- An earlier paper by M. Csörnyei and M. Laczkovich, which the source names, was missing. The text now credits it.
- Some statements on open sets left out the word nonempty or open. The four relations in Section 6 now say which state becomes which. The page on Lean now says that some comments in the Lean files are too strong.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0047](research/OAMD-2026-0047/): Cycles and short paths minimise the variance of the random resolving time

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0047-v3/research/OAMD-2026-0047))

- The page on the reviews said about the review of the mathematics: “This session re-derived every step, tested the theorems on all connected graphs with up to 7 vertices with its own programs and restated two of them in Lean.” That was wrong or not exact. It now says: “This session re-derived the theorems, tested them on all connected graphs with up to 7 vertices with its own programs and restated two of them in Lean.”
- The page on the reviews said about the review of earlier work: “It also found that two steps of our proofs were known. The study credits all of this.” That was wrong or not exact. It now says: “It found two known steps in our proofs and missed a third, found by another session.”
- The page on AI systems called the models of the reviews closely related to the one that prepared the study. That said too little: some of the reviews ran on the same model. The page now refers to the page on the reviews, which names the models.
- The page on AI systems did not name what the session that reviewed the mathematics had supplied: the value for the graph G\_9 in Section 10 and a correction in the proof of Theorem 3. It does now. It also says which passages the reviews worded.
- No theorem, proof or Lean statement changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0047-v2/research/OAMD-2026-0047))

- The summary said that the main step for even orders follows from a counting argument that Garijo, González and Márquez published in 2013. This was misleading. They published a covering and used it to bound the number of vertices. The short count of pairs that follows is added here. The summary, Section 2 and the page on earlier work now say so.
- Section 2 gave a formula that stays below the claimed number of pairs for 11 vertices. The claim is right, because the number of pairs is an integer. The text now says this.
- The list of what Lean does not check left out the shorter proof in Section 6 and one bound in Section 9. The text also said that the audit file states all results again. It states Theorems 1, 2 and 3 and a consequence of Proposition 6.
- The headline formula did not say that the graphs are connected. It does now. The theorems always had this condition.
- The last sentence of Section 9 said that in the edge version a vertex of degree three spoils many more pairs. This is false in general: in the star with three leaves, three pairs are bad in both versions. The sentence now names the fact that the proof uses.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0047-v1/research/OAMD-2026-0047))

- Version 1 claimed too much. It called the statement that many pairs of vertices fail to resolve the graph its main step. For 11 or more vertices this follows in a few lines from an argument that D. Garijo, A. González and A. Márquez published in 2013, in a paper that this study already cited for something else. The same argument is enough for the answer in the vertex version for every even order from 6 on.
- Section 6 now gives this shorter proof, in writing only. The summary, Sections 2, 8 and 12 and the page on earlier work say what is known.
- The study is now called a note and no longer a candidate discovery. We still found no earlier statement of the answer itself.
- Section 10 said that the edge version first has other graphs with the largest variance for five vertices. This happens already for four vertices. The text now says so.
- Section 10 now says how the two bounds on the random time give the variance bound. A reader who inserts them in the usual formula gets too little.
- No theorem and no Lean file changed. The longer proof is still there.

### [OAMD-2026-0048](research/OAMD-2026-0048/): When is the Maclaurin inequality on the faces of a simplex an equality?

**Version 5, 2026-12-25** ([files of version 4](https://github.com/oamd-org/research/tree/OAMD-2026-0048-v4/research/OAMD-2026-0048))

- The page on the reviews said about the sessions that examined the study: “None of them wrote it.” That was wrong or not exact. It now says: “None of them wrote it, with two exceptions: the session that proved the claims without seeing our proof found the stronger loss term in Section 10, and the session that reviewed earlier work found the route through entropy inequalities and wrote the passage about it at the end of Section 5.”
- The page on AI systems said that the sessions that checked the study had no part in the research. That was not exact: two of them supplied arguments that are now in the study. The page now says so, and it refers to the page on the reviews for the models.
- That page had also named only a part of what these sessions wrote. It now says that the session that reviewed earlier work wrote the passage at the end of Section 5 and worded several remarks on earlier work, and that the session that reviewed the mathematics wrote two sentences in Section 8 on what the test program covers. It also says that the later session that wrote the words on the stronger loss term is not one of the three on the page on the reviews.
- No theorem, proof or Lean statement changed.

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0048-v3/research/OAMD-2026-0048))

- Section 6 could be read as if equality in the bound on the shadow held for every family whose number of sets is binomial(r, k) times the k-th power of an integer. That is false: four pairs that all contain one fixed vertex are a counterexample. The source reports only that equality occurred exactly at these sizes. The text now says so and gives the counterexample. Theorem C was always right.
- The introduction called the case of product weights a classical inequality of Maclaurin without its conditions. The numbers must not be negative, and the inequality is about their (k-1)-th powers. Both are now stated.
- We said that we wrote our own Lean proof, but not that the definitions of the two sums have the same names and the same form as in the files of the source. The text now says so.
- The text said that a program computes the table in Section 3 with exact fractions. The two bounds in that table are rounded floating-point numbers, and the text now says so.
- The page on the AI systems now says that its account is of the first version, and that other AI sessions made the later corrections.
- No theorem and no Lean file changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0048-v2/research/OAMD-2026-0048))

- The page on the use of AI said that we had no report of a blind check of Theorem C. There was one: the session that did not see our proofs confirmed Theorem C as well.
- The text did not say that Hölder's inequality, which the source uses, gives a slightly stronger loss term than our step with Bernoulli's inequality. Section 10 now states it, with a written proof only.
- The source leaves the equality cases open in a numbered remark, Remark 7. We called it an unlabelled remark, which was unclear.
- The statement on the AI systems named one model for the checks of all studies. It now names the model for the checks of this study only.
- No theorem and no Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0048-v1/research/OAMD-2026-0048))

- The text called the equality cases "new" for faces larger than single corners, although this study claims no discovery and the result also follows from published inequalities. It now says only what this study adds.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0049](research/OAMD-2026-0049/): Hunter's problem on the sphere: a sharp slope bound in every even degree, and a test vector that fails

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0049-v2/research/OAMD-2026-0049))

- The page on the reviews said about the review of the mathematics: “This session re-derived every step of the proof, recomputed the counterexample exactly and compared the Lean statements with the source. It found no error and asked for no required change.” That was wrong or not exact. It now says: “This session re-derived every step of the proof, recomputed the counterexample and compared Lean with the text. It required no change, but missed a false sentence on Lean, now corrected.”
- The page on the reviews said about the review of earlier work: “This session found no earlier answer to the conjecture.” That was wrong or not exact. It now says: “Our own study OAMD-2026-0005 had proved pattern (ii) in degree six. Beyond that, this session found no earlier answer on either pattern.”
- The page on the reviews said about the review of earlier work: “It asked for one more credit: Brazitikos and Pandis proved the bound on the number of different values before the paper we had named. The study now says so.” That was wrong or not exact. It now says: “Its main correction of the credits: Brazitikos and Pandis proved the bound on the number of different values before the paper we named. The study says so.”
- The page on the reviews said about the independent proof: “It confirmed the counterexample to the second observation with rigorous numerical bounds.” That was wrong or not exact. It now says: “It confirmed the counterexample to pattern (i) with rigorous numerical bounds.”
- The page on the reviews said about the independent proof: “It also found one of our statements too vague to test, and the study now names the point and the degrees it is about.” That was wrong or not exact. It now says: “It also found that one claim, as we had put it to this session, was too vague to test. The study names the point and the degrees.”
- The page on AI systems did not say that the session that reviewed earlier work also worded several sentences on earlier work in this study. It says so now.
- That page also said that Claude Opus 5.6 sessions with no part in the research check every edition. That was not exact: some reviews of other studies ran on Claude Opus 5.5, and some reviewers supplied words or arguments. The page now refers to the page on the reviews, which names the models.
- No theorem, proof or Lean statement changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0049-v1/research/OAMD-2026-0049))

- Section 3 said that the constant of Theorem 1 is attained in every degree and cited Eriksson's Theorem 1.4(4) for it, but gave no proof except in the example of degree eight. A short proof that the symmetric point is critical is now given, and Lean checks in every even degree from six on that this point attains the constant.
- The headline formula did not say that the middle value occurs once. It says so now. The theorems always had their conditions.
- The list of formal statements said that nothing in the Lean files covers a middle value that occurs more than 2k-2 times in degree eight and higher. This was not true. The files prove the signs of the slopes, the slope formula and the case in which the middle value is zero for these points too. Only the inequality is not proved there.
- Section 5 now says what a quotient means where its denominator is zero, and Section 3 repeats Eriksson's short proof that a point whose middle value occurs more than once is never a minimum.
- No theorem and no step of the proofs changed.

### [OAMD-2026-0050](research/OAMD-2026-0050/): The best constant in an integral stability test with several delays

**Version 5, 2026-12-26** ([files of version 4](https://github.com/oamd-org/research/tree/OAMD-2026-0050-v4/research/OAMD-2026-0050))

- GPT-6.3 Astra, an AI model of another company than the one that prepared this study, read version 4 on 25 December 2026 and found the faults listed here. No theorem and no Lean file changed.
- The last step of Section 8, from cycles with jumps to continuous coefficients and delays, was not proved as printed. Version 4 inserted short pauses into the cycle and said: "The equations differ only on a set of times of length O(ε)". For two and three terms this is false: the pauses shift the last phase, in which the look-back point moves with the time, so there the equations differ at times whose total length does not tend to zero. The statement that Q grows only a little also lacked a reason. The new text keeps the length of the cycle, changes the equation only in short intervals before each jump, and gives a complete proof with explicit bounds.
- Below Proposition 3, version 4 said: "In words: if x was at most 1 for a long time and then crosses zero, it falls below zero by at most (n-1)M+m(M)." This was false: it left out the error term of the proposition, which only tends to zero. The new sentence includes it.
- Section 5 said of the change of time that Q "does not change". This was false in general: Q can change at single moments of the new time, those that come from times at which all coefficients are zero. The text now defines the new coefficients and delays at every moment and shows that a bound on Q that holds from some time on is kept.
- Section 7 said that x is nonincreasing "from s+2D+W on". This was false: it holds only up to the time t of the claim. The proof uses it only up to t.
- Section 9 described a known test with the constant 1+1/e without saying that its quotients need a positive sum of the coefficients. It now says so.
- Section 10 said that a solution "may have any measurable history" before its starting time in the stability statement. This was misleading: the history must also be bounded by B. The text now lists what the Lean statement asks for, and theorem\_mapping.md does so too.
- Section 11 said: "We do not know the best constant when the delays are also bounded by a given number." This was misleading. Such a bound alone does not change the constant, because time can be sped up. Together with a condition on the size of the coefficients, for example that their sum is 1, it can matter. The text does not determine the best constant for that case and now says so.
- AI\_DISCLOSURE.md now names the contributions of GPT-6.3 Astra, and novelty\_assessment.md says that we also read the statement of Theorem 1 in arXiv:0806.3234.

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0050-v3/research/OAMD-2026-0050))

- The last check in lean/Audit.lean, that the class of equations is not empty, left out that the coefficients and the delays are measurable. It now states this too. The theorem behind it, class\_nonempty, always had it.
- Section 9 said that we had not opened the paper of Malygina of 2023. We have now read it in the Russian original. Its theorem holds for several terms too, but it measures the sum of all coefficients over the longest delay, so it does not answer the question.
- Section 9 now credits a paper of Malygina and Chudinov of 2023. It decides by one test equation whether a whole family of equations with several delays is stable.
- We could not open a paper of Berezansky and Braverman of 2011 whose abstract announces open problems on related constants. The text now says so.
- The statement on the AI systems now says that later versions contain corrections by other sessions.
- No theorem and no proof changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0050-v2/research/OAMD-2026-0050))

- The definition of the decay in Section 1 now says that solutions start at a time zero or later. The conditions of Theorem 1 only speak about these times, and without these words the first part of the theorem would not be true.
- Section 5 now says what happens at the times at which all coefficients are zero.
- The argument of the proof is the same, and no Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0050-v1/research/OAMD-2026-0050))

- A remark in Section 8 said that the coefficients jump in the example on the border. For an equation with one term it is the delay that jumps. The remark now covers both cases.
- A proof step is now explained more precisely. Section 6 used a formula for a solution without saying why it holds.
- No theorem and no Lean file changed. The argument of the proof is the same.

### [OAMD-2026-0052](research/OAMD-2026-0052/): The zero forcing number of every power of a cylinder

**Version 5, 2026-12-25** ([files of version 4](https://github.com/oamd-org/research/tree/OAMD-2026-0052-v4/research/OAMD-2026-0052))

- The page on the reviews said about the independent proof: “The study says so and leaves the real case open.” That was wrong or not exact. It now says: “The study says so. For real symmetric matrices it gives the answer only in special cases.”
- The page on AI systems said that the sessions that checked the study had no part in the research. That was not exact: the session that reviewed earlier work supplied the counting bound and the derivation for long circles in Section 8, and the derivation for long tori in Section 11. The page now says so. It also no longer says that every edition is checked by Claude Opus 5.6, because some reviews of other studies ran on Claude Opus 5.5.
- That page also said that other sessions asked for corrections before the first publication. It now adds that another AI session made them.
- Section 8 and the page on earlier work said about the counting bound: “It misses many cylinders with ℓ close to 2b.” That is true, but most of the missed cases are not close to 2b. Both places now say on which computed cylinders the bound misses a value.
- The page that compares the text with the Lean files said that the file Audit.lean states the Theorem. It states all values of the Theorem, and the page now says that.
- No theorem, proof or Lean statement changed.

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0052-v3/research/OAMD-2026-0052))

- The formula at the top of the study page was printed without its conditions, which are k at least 1 and circles of length at least 3. The conditions are now there. The theorem in the text always had them.
- The short summary said that the number is k times min(2b, l) for small powers, without saying which powers these are or what b and l are. It now says so: the cylinder is made of b circles of length l, and 1 ≤ k < b.
- The introduction said that Abiad, Flagg, Ghasemi Nezhad and Zeijlemaker began the study of this number for powers of graphs. Others had treated single cases before, for example powers of cycles. It now says that the four authors began the systematic study.
- Section 10 said that Lean states the whole theorem. Lean states all its values. That the power is a complete graph in part (c) is shown there only inside a proof, not as a statement of its own, and the text now says so.
- The page on earlier work said that we have no answer for real symmetric matrices. We know it in special cases, such as b = 1, and the page now says so.
- The page on the AI systems now says that one AI session wrote the first version and that other AI sessions made the later corrections.
- No theorem, proof or Lean file changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0052-v2/research/OAMD-2026-0052))

- The study credited the value for powers of cycles to a paper of 2026. G. J. Chang and J. C.-H. Lin had proved it earlier, in a paper dated 2014, together with the largest kernel dimension of real symmetric matrices. The text, the page on earlier work and the references now say so.
- The counting bound in Section 8 is a known bound, by way of the pathwidth of a graph. The text now names the sources.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0052-v1/research/OAMD-2026-0052))

- The summary said that Abiad, Flagg, Ghasemi Nezhad and Zeijlemaker started the subject. Zero forcing is older. Their paper began the systematic study for powers of graphs, as Section 8 always said.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0053](research/OAMD-2026-0053/): The best block coefficient for the quadratic mean of a sectorial matrix

**Version 5, 2026-12-26** ([files of version 4](https://github.com/oamd-org/research/tree/OAMD-2026-0053-v4/research/OAMD-2026-0053))

- Section 7 said about the inequality (7) for sums that “no smaller coefficient works in (7) for all finite sums of matrices of all sizes”. As it stood, this was false. The coefficient in (7) stands inside a norm, so its negative gives the same bound. The text now says that our constant is the least real factor in front of the norm. This is the same as the least coefficient at or above zero inside the norm. Section 10 and the page on earlier work now say it too, and so does the end of the proof in Section 7.
- The construction in Section 7 needs an angle above zero, and the text did not say so. It now treats the angle zero first. There the least number is 1.
- Section 1 said about the coefficient of the source: “It is not the least constant.” Section 10 said about our constant and large p: “For large p it is not”, that is, not the best one. For the angle zero both sentences were false. There all these constants are 1, and 1 is the least one for every order. The two sentences are now limited to angles above zero, and Section 1 gives the reason.
- For the same reason it was false for the angle zero that the best coefficient is open for all orders other than 1 and 2. Sections 1 and 10 and the page on earlier work now say that this is about angles above zero. Section 9 and the page on earlier work also compared our constant with the one from Drury’s theorem, and said without this condition that ours is smaller for p = 2. At the angle zero both are 1. Section 10 also said without this condition that many matrices need less than our constant. Section 10 and the page on earlier work said that we do not know the best constant for a single matrix. At the angle zero every matrix needs exactly 1. The condition is there now.
- GPT-6.3 Astra, a model of another AI family, found the first three points when it read version 4 on 25 December 2026. The page on AI systems now names it.
- The theorem in Section 2, its proof and the Lean files did not change.

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0053-v3/research/OAMD-2026-0053))

- The page on the reviews said about the review of earlier work: “This session found that a theorem of Drury and a public note of December 2026 already give smaller factors than the source, and that a record by Z. He, now removed, had announced one too.” That was wrong or not exact. It now says: “This session confirmed that a theorem of Drury and a public note of December 2026 give smaller factors than the source, and that a record by Z. He, now removed, had announced one too.”
- The page on AI systems now says where the text has sentences from the session that checked the mathematics. It also says that the checking sessions had no other part in the research, and it refers to the page on the reviews for their models.
- No theorem, proof or Lean statement changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0053-v2/research/OAMD-2026-0053))

- Section 7 said that its proof does not cover a fixed number of matrices. Section 10, the page on earlier work and the notes on version 2 said that for a fixed number the best constant for sums is open. As they stood, these sentences were false. The proof in Section 7 uses a number of matrices that depends on the angle, for example 4 at 45 degrees. For this number and for every larger one the best constant is known, and it is the one of this study. For a single matrix we do not know it. The text now says so.
- Section 7 now says what inequality (3) of the source is. The number (3) also stands for another formula in this study.
- The statement on the AI systems said that one session prepared the edition. This is true for the first version only.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0053-v1/research/OAMD-2026-0053))

- The page on earlier work could be read as if the best constant were known for sums of a fixed number of matrices. It is known only for all finite sums together. For a fixed number it is open.
- Section 1 now says where a full proof stands that an earlier coefficient is valid for every p.
- The statement on the AI systems named one model for the checks of all studies. It now names the model for the checks of this study only.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0054](research/OAMD-2026-0054/): Power metrics keep the Cauchy–Schwarz quadruple inequality

**Version 5, 2026-12-25** ([files of version 4](https://github.com/oamd-org/research/tree/OAMD-2026-0054-v4/research/OAMD-2026-0054))

- The page on the reviews said about the review of the mathematics: “It asked for five corrections of the text. The main one: the text had said too much about what does not follow from a paper of September 2026. The theorems and the proofs did not change.” That was wrong or not exact. It now says: “It asked for five corrections of the text in version 1 and for eight in version 3. The main one concerned what does not follow from a paper of September 2026. The sentence it proposed was wrong too, and version 3 corrects it.”
- The page on the reviews said about the review of earlier work: “For general metric spaces it found no earlier answer, so the label "candidate discovery" stays.” That was wrong or not exact. It now says: “For exponents above 0.855 it found no earlier answer, so the label "candidate discovery" stays.”
- The page on AI systems named only a part of what the checking sessions supplied. It now also names the classical route for CAT(0) spaces, the passages in Sections 5, 6 and 7 that the session that checks the proofs wrote, and the sentences on earlier work that the session that checks the literature wrote.
- That page also said that the sessions that check an edition had no part in the research. It now makes an exception for the contributions that it names, and it refers to the page on the reviews for the models.
- No theorem, proof or Lean statement changed.

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0054-v3/research/OAMD-2026-0054))

- The remark at the end of Section 5 said without a reason that the example with the constant 4 satisfies the inequality in every order of the points. The claim is true, and the remark now proves it. A program checks the formulas with exact fractions.
- The two constants for the wider class divide by values of the function. Section 5 now proves that these are positive unless the function is zero everywhere. Lean does not check this, and the list of what Lean does not check now says so.
- At four places, comments in the two Lean files used the formula number and the notation of the source without saying so. They now use the names of this study. No Lean statement and no Lean proof changed.
- The page on earlier work called the list of papers that cite the first paper incomplete. A later session read the titles of all 57 entries on the list of Semantic Scholar and searched some of the papers in full text. It found no answer. The page now says so.
- The statement on the AI systems said that one session prepared the edition. This is true for the first version only.
- No theorem of this study changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0054-v2/research/OAMD-2026-0054))

- The study said that for four points without Ptolemy's inequality Theorem 1 does not follow from the paper of Schötz of September 2026. For exponents a up to about 0.8548 it does, by a short argument that is now given. The new part for powers is the range from there to 1.
- The case of CAT(0) spaces is now also credited to classical theorems of Gromov and Schoenberg.
- The statement on the AI systems named one model for the checks of all studies. It now names the model for the checks of this study only, and it says which sessions found the new argument.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0054-v1/research/OAMD-2026-0054))

- Two sentences called this study a "note". On this site a note claims no discovery, but this study is a candidate discovery. They now say "study".
- No theorem, proof or Lean file changed.

### [OAMD-2026-0055](research/OAMD-2026-0055/): Drawing one resident at random: the exact loss when only one of two facilities can be built

**Version 4, 2026-12-26** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0055-v3/research/OAMD-2026-0055))

- Section 8 defined universally group-strategyproof rules and then said: “The proportional rule has this stronger property too.” This is true as defined there, for each single draw. But it could be read as a statement about expected utility, and that statement is false. Two agents can both raise their expected utility by lying together. Section 8 now says so and gives an example, in which the values rise from 4/5 and 19/20 to 9/10 and 1. Section 11 now names this limit.
- GPT-6.3 Astra, a model of another AI family, found this and supplied the example when it read version 3 on 25 December 2026.
- The page on AI systems now says this too. Its last paragraph said that all checking sessions run the same model that prepared the edition. It now refers to the page on the reviews for the models. The page also names the passages in Sections 9 and 10 and on the page on earlier work that two reviewing sessions wrote for version 1.
- No theorem, proof or Lean file changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0055-v2/research/OAMD-2026-0055))

- Section 11 quoted the lower bound 24/23 for every strategyproof random rule from a paper of 2025. It did not say that the journal published a correction to that paper in April 2026. We could not open the correction and do not know what it corrects. The text now says so where it uses the number. No theorem of this study uses it.
- The bound is older than the text said. The abstract of a conference paper by Fang and Liu of 2024 already states 1.043. This paper is now credited.
- Our later study OAMD-2026-0099 proves the larger lower bound 10/9. The text now gives it.
- Section 2 said without an example that neither of two rules is always better, and it left out one kind of lie. It now has two small examples and covers that lie. Section 5 now gives the reason for both bounds on the number t.
- Three comments in the Lean files could be read as if the lower bound 3/2 were formally proved for every tie-breaking rule. The formal theorems cover the rules that use the same probability for every dictator, as Section 9 says. The comments now say so too.
- No theorem, proof or formal statement changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0055-v1/research/OAMD-2026-0055))

- The text said that for the best strategyproof rule of any kind only the upper bound 3/2 is known. That was wrong. A lower bound of 24/23 is in a paper that this study cites, by Fang, Fang, Liu and Li. The text and the page on earlier work now say so.
- Version 1 presented it as new that some strategyproof rule has ratio 3/2 in the general setting, where 2 was known. This already follows in a few lines from Theorem 5.6 of the source, for a slightly different rule. Section 2 now says so and gives the argument. The conjecture about the proportional rule and the formula for a fixed probability do not follow in this way.
- The page on Lean now says who compared the formal definitions with the source: AI systems, and no human.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0056](research/OAMD-2026-0056/): Sharp constants for an operator Wielandt inequality, with a golden-ratio threshold

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0056-v3/research/OAMD-2026-0056))

- The page on the reviews said about the review of the mathematics: “This session re-derived every step, checked the identities by computer algebra and restated the main results in Lean.” That was wrong or not exact. It now says: “This session re-derived every step, checked the identities by computer algebra and restated some results in Lean.”
- The page on the reviews said about the review of the mathematics: “It asked for small corrections of the text, mainly to list more completely what Lean does not check.” That was wrong or not exact. It now says: “It asked for five small corrections, among them a fuller list of what Lean does not check.” The next sentence was: “They are made; the theorems are not affected.” It is now: “Four are made. The fifth was not needed, because the session that did the research was reported to have confirmed its account of how the constants were found. The theorems are not affected.”
- The page on the reviews said about the independent proof: “This session was given only the claims and proved all three again in its own way, with different extremal examples.” That was wrong or not exact. It now says: “This session was given only the claims and proved all three again in its own way, in part with other examples.”
- The page on AI systems now says that all later versions contain corrections, not only those that it named.
- The page on AI systems said that the sessions that checked the study had no part in the research. That was not exact: some of them supplied words or ideas that are now in the study. The page now names what came from the review of the mathematics and from the review of earlier work. It also says that the report on the independent proof has an example of its own with a map that is not unital. For the models of these sessions the page now refers to the page on the reviews.
- Section 9 names papers that also treat powers of the two factors of Γ. It left out the paper of Fu and Yang, and it now names it.
- No theorem, proof or Lean statement changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0056-v2/research/OAMD-2026-0056))

- Section 8 said that the bound of Gumus is stronger than a bound on the page of the trureturing project. This is true only when both are stated in terms of M/m alone. For data in which the condition number is small, the bound on that page is the smaller one. The text now says this.
- Section 8 said that Fu and He proved a weaker constant. According to its review in zbMATH, the paper of Gumus points out a gap in their paper. We have read neither paper, and the text now says only that the constant was published.
- The list of formal statements said that the audit file states all of Theorem 2 again. It leaves out that the upper bound for the real part is attained. That part is proved in the main Lean file only.
- The lists of what is not checked by Lean left out the remark on prescribed sizes. It is now in both.
- Section 2 said that two pairs of expressions differ by a square. They differ by a square times a positive factor.
- Two more papers that we could not read are now named.
- In the entry for version 2, the case in which the product is a number means the case in which it is a multiple of the identity.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0056-v1/research/OAMD-2026-0056))

- The section on limits said that we do not study how the constants change when the sizes are prescribed. The examples of the study already show that they do not change, apart from the case in which the product is a number. The section now says this, with the reason.
- The short texts left out the condition that the two isometries have orthogonal ranges. It is in Theorem 1, and the short texts now have it too.
- The statement on the AI systems named one model for the checks of all studies. It now names the model for the checks of this study only, and it says that a review session supplied the remark on sizes.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0058](research/OAMD-2026-0058/): Further cases of the Hao–Wang–Zhang conjecture, such as n = 60: a Davenport bound for Erdős–Burgess constants

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0058-v3/research/OAMD-2026-0058))

- The page on AI systems called the models of the reviews closely related to the one that prepared the study. That said too little: some of the reviews ran on the same model. The page now refers to the page on the reviews, which names the models.
- That page also said that the sessions that checked the study had no part in the research. That was not exact. The argument for one value in the proof of Corollary D, item 2, came from the reviews, and the session that checked the literature wrote most of the passages with the further credits. The page now says so.
- The page on the reviews said about the review of the mathematics: “This session re-derived every step, counted the open cases again and restated the bound in Lean.” That was wrong or not exact. It now says: “This session re-derived every step except the cited theorems, counted the open cases again and restated the bound in Lean.”
- It also said there: “All are corrected; the theorems are not affected.” It now adds: “It also wrote the missing argument, which the independent re-derivation had given too. It had called a false remark about the smallest cases of another family right; a later session found that fault.”
- The page on the reviews said about the review of earlier work: “It had missed that paper and a wrong sentence before.” That was wrong or not exact. It now says: “It had missed that paper and a wrong sentence before, and it had passed a claim of novelty that was too strong.”
- No theorem, proof or Lean statement changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0058-v2/research/OAMD-2026-0058))

- The title said "from n = 60 on". This could be read as if the conjecture were proved for every n from 60 on. This note proves it only for the values described in Corollary D, and other cases were known before. The first value that stays open is 120. The title now says "such as n = 60".
- Corollary D, item 1, called a case new exactly under a certain condition. That was too strong, because novelty is not established. The text now says which cases the earlier results quoted in Section 1 do not cover.
- Corollary D, item 3, in the README said that the smallest cases are 495 and 990. That was false: 525 and 735 lie between them. These two are the smallest cases of the two forms, and the text now says so.
- The short summary now says that the ring is finite and commutative, as in all theorems.
- The summary in the PDF left out 204 in its list of the first cases.
- Step 6 of the README said that known cases have at most two prime factors. It now says at most two distinct prime factors.
- Section 5 of the PDF did not say that the exponent of the idempotent power must be at least 1. It says so now.
- Section 5 of the README said that the Lean file has no axioms. It adds none of its own, but it uses standard axioms of Lean, among them the axiom of choice.
- One row of the table of Lean statements spoke of a finite group. It now says finite abelian group, as the Lean statement does.
- The statement on the AI systems said that one session researched and wrote the edition. This is true only of the first version, and the statement now says so.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0058-v1/research/OAMD-2026-0058))

- The lower bound was credited only to the papers on the integers modulo n and on general rings. For quotient rings of polynomial rings H. Wang, J. Hao and L. Zhang proved it in a paper of 2019, where they also stated the analogous conjecture. The text, the page on earlier work and the references now say so.
- The page on earlier work said that no other paper has a case of the conjecture with three distinct primes. That was wrong: the case of squarefree n was known, for example n = 105. It also named the wrong authors for one paper. Both are corrected.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0059](research/OAMD-2026-0059/): Counting transversals of Latin squares of even order modulo four

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0059-v2/research/OAMD-2026-0059))

- The page on the reviews said about the review of the mathematics: “In the first version one Lean file did not compile and one sentence claimed too much for Lean.” That was wrong or not exact. It now says: “In the first draft one Lean file did not compile and one sentence claimed too much for Lean.”
- The page on the reviews said about the review of the mathematics: “This session re-derived the proof line by line, compared the Lean statements with the printed conjectures, and tested every congruence with its own program, among others on all 9408 reduced squares of order six.” That was not exact: inside the proof it tested only some of the congruences. The page now says that it tested every congruence of the theorem.
- The page on AI systems said that the sessions that checked the study had no part in the research. That was not exact: the session that checked the mathematics supplied the wording of a few sentences. The page now names them. For the models of these sessions it now refers to the page on the reviews.
- The comparison with the Lean proof of burgerge did not say that this proof, too, reduces the congruences to one parity. Section 11 and the page on earlier work now say so.
- Section 7 now cites Ryser's book where it uses Ryser's formula. Before, only the list of references and a remark in Section 11 named the book.
- Version 2 also reworded the sentence on the 67 transversals in Section 3. Its entry did not name this.
- No theorem, proof or Lean statement changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0059-v1/research/OAMD-2026-0059))

- The plan of the proof in Section 4 said that every other count can be expressed through one parity. This was false for the four types of transversals, as Section 2 already said. The plan now names the counts whose remainders this parity fixes, and says that it does not fix the parity of the four types. Two similar sentences, in Section 11 and on the page about earlier work, are corrected too.
- The section on Lean said that the formal proof covers all even orders. It covers all positive even orders, and the text now says so.
- The summary in the paper used the words near misses without a definition, and one sentence there could be read as a statement about other counts, for which it is false. That sentence now speaks of the diagonals that miss exactly one symbol.
- Section 6 used in both directions a fact that it stated in one direction only. The fact is now stated in full. It follows by counting sets.
- The statement on the AI systems now makes clear that one session wrote the first version only.
- No theorem and no Lean file changed. The argument of the proof is the same.

### [OAMD-2026-0061](research/OAMD-2026-0061/): Polyak's heavy ball in one dimension can fail from every distant start at rest

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0061-v2/research/OAMD-2026-0061))

- The short summary left out that the runs start at rest. Without this condition its sentence on two parabolas is false: with them, some runs that start with momentum do converge. The condition is there now. The subtitle of the PDF lacked it too, and it left out that the function in Theorem 1 depends on the distance.
- Section 1 quotes two passages of OAMD-2026-0021 that this study no longer contains. The text now says that they come from its first version. It also says that, for every condition number above 9 + 4√5, a whole interval of failing starts follows from known cycles by a short argument. Section 7 had said this only from 100 on.
- After Theorem 3 the text referred to Section 7 for convergence below 9 + 4√5 from any two starting values. The proof is in OAMD-2026-0021, and the text now refers to it.
- Section 7 now says why no start at rest lies on the four rays excluded in the theorem of Lagarias and Rains. The page on earlier work now lists for Theorem 2 only the link to the parameters of Polyak, one slope and the constant as possibly new.
- Section 9 gave the numbers of steps after which rounding frees the runs of the example. They hold for our program only. With another order of the operations the runs were still on the cycle after 20000 steps, and the text now says so.
- The PDF did not say that no human has reviewed the study. It says so now. The statement on the AI systems now names the outcome of two checks that it had described as unfinished, and says that later versions contain corrections by other AI sessions.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0061-v1/research/OAMD-2026-0061))

- Section 4 said that Step 2 is the only place where the threshold enters. Step 5 uses a consequence of it, q > 3/5. The text now says so.
- The summary could be read as if one function fails for every distance at once. The function depends on the distance, and the summary now says so.
- The map with two parabolas is, after a change of scale, one of a family that Lagarias and Rains studied for its own sake. The section on credit now names them, as reference [13]. Once the slopes are chosen, their Theorem 2.4 already gives the unbounded runs, so the statement for every start in Theorem 2 is no longer listed as possibly new.
- The statement on the AI systems named one model for the checks of all studies. It now names the model for the checks of this study only.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0062](research/OAMD-2026-0062/): General linear methods of order two: the SSP coefficient is at most twice the number of stages

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0062-v3/research/OAMD-2026-0062))

- The page on the reviews said about the sessions that examined the study: “None of them wrote it, with one exception: the session that proved the claims without seeing our proof supplied the two examples in Section 2 and the second argument in Section 8.” That was wrong. It now says: “None of them wrote it, but each of them supplied something that is in the text. The session that proved the claims without seeing our proof supplied the two examples in Section 2. The session that reviewed earlier work supplied the second argument in Section 8. The session that reviewed the mathematics supplied short passages in Sections 1 and 9.”
- The page on the reviews said about the review of earlier work: “The study now gives this argument, says so in its summary and calls its result small.” That was wrong or not exact. It now says: “The study gives this argument and a shorter one found later, and is now a note.”
- The page on the reviews said about the review of earlier work: “For version 3 it corrected a sentence on two proofs in the paper of Gottlieb and coauthors that it had suggested itself.” That was wrong or not exact. It now says: “Version 3 corrects a wrong sentence, suggested by this session, on the paper of Gottlieb and coauthors.”
- The page on AI systems said that the sessions that checked the study had no part in the research. That was not exact: each of them supplied something that is now in the study. The page now says so, and it also names the short passages that came from the check of the proofs. For the models of these sessions it now refers to the page on the reviews.
- The page on the reviews said about the review of the mathematics: “This session re-derived every line of the proof, recomputed the examples with exact fractions and compared the Lean statements with the text.” That was not exact: it checked the two examples in Section 2 by hand only. The page now says so, and it also says what this session asked for in versions 2 and 3.
- The summary left out a condition of Theorem 1: every stage and every value that a method carries from step to step must approximate the solution at some time. It now states it. Theorem 1 always had this condition.
- No theorem, proof or Lean statement changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0062-v2/research/OAMD-2026-0062))

- The headline formula and the one-line result left out a condition of Theorem 1: every stage and every value that a method carries from step to step must approximate the solution at some time. Both now state it. Theorem 1 always had this condition. For lack of room the one-line result no longer says that the bound is attained. This is still true and stands in the text.
- Section 8 said that one of the proofs in the paper of Gottlieb and coauthors uses the theorem of Aldous and Shepp. That was wrong: both proofs in the main text of that paper use it. The text now says so.
- Section 8 called the numbers sigma\_l the errors of the carried values. That was wrong: they are coefficients of second order, and the text now calls them so. The proof is not affected.
- The statement on the AI systems said that one session prepared the edition. This is true only of the first version, and the statement now says so.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0062-v1/research/OAMD-2026-0062))

- Version 1 claimed too much. The bound already follows in about ten lines from a theorem on random waiting times that D. Aldous and L. Shepp proved in 1987, applied to many steps of the method at once. We had not seen this. Section 8 now gives the argument, in writing only.
- The study is now called a note and no longer a candidate discovery. Its own part is a direct proof that uses neither this theorem nor the theorem on Runge–Kutta methods, and the Lean version of that proof.
- Section 9 called the best bound for order three unknown. If the number of old values is free, order three allows no bound below 2s. The text now gives an explicit family of methods that shows this. It agrees with a table in the thesis of D. Ketcheson.
- Two credits are more exact now: for the earlier bound for multistep methods, and for the remark that the stability function alone cannot give a proof.
- No theorem and no Lean file changed. The direct proof is the same.

### [OAMD-2026-0063](research/OAMD-2026-0063/): Small cliques, no induced four-cycle: a better bound for triangles

**Version 5, 2026-12-27** ([files of version 4](https://github.com/oamd-org/research/tree/OAMD-2026-0063-v4/research/OAMD-2026-0063))

- Section 2 said that for graphs of bounded clique number Theorem 1 “also follows from a theorem of Fox” and coauthors. The summary and Section 6 suggested the same. The cited bound gives the order of growth with an unspecified constant for each fixed bound on clique size. Section 6 now shows this by deleting vertices of least degree. The explicit bound for all clique sizes still follows from Gyárfás, Hubenko and Solymosi.
- The summary spoke of “which powers” can occur. The interval from 3/4 to 4/5 locates the supremum. Smaller exponents, including 1/2, still work. We do not know whether the supremum itself works.
- Section 2 said that Theorem 1 “is better than that one exactly when” the relative clique size is below a threshold. This was false for graphs without edges, where both bounds are zero. The strict comparison now requires at least one edge, and the tests include this case and equality at the threshold.
- The one-line summary and a comment in Audit.lean now require at least one edge for the average over edges. We also make the requirement of at least three vertices explicit for densities.
- The page on earlier work said “A proof of these statements in Lean.” This could include the upper limit 4/5. Lean here checks the count and density bounds and that 3/4 works. The exclusion of exponents above 4/5 comes from Corollary 3 of OAMD-2026-0015.
- Section 6 now credits the clique cover in the proofs of Gyárfás, Hubenko and Solymosi and of Gyárfás and Sárközy. It gives the consequence of the edge bound of Loh and coauthors for bounded clique number. The page on earlier work said “PDF pages 26 and 27” for Fox and coauthors. These are the printed numbers, on PDF pages 27 and 28. We also clarify which search records were available.
- The page on AI systems now credits contributions to the corrections and points to the review record for the models. The theorem statements and their proofs are unchanged. Only comments changed in the Lean files.

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0063-v3/research/OAMD-2026-0063))

- Section 6 derives Theorem 1 from a theorem of Gyárfás, Hubenko and Solymosi. The last inequality there, with the constant 2.82, was printed with the sign for smaller than. For a graph without edges this was false, because both sides are 0. The sign now means at most.
- A comment in the Lean file Main.lean, above the theorem clique\_ge, gave Corollary 3 without the condition that the graph has no induced four-cycle. Without this condition the statement is false. The theorem itself always had the condition, and the comment now has it too. The introduction of the file now says that the comments on the lemmas and theorems are about such graphs.
- A comment in the Lean file Audit.lean said that the size of a clique is bounded below by the average number of triangles on an edge. That was false: the large graph in Section 3 has clique number 3 and eleven triangles on every edge. The comment now gives the bound of Corollary 3 with its condition.
- Version 3 put a new paragraph into Section 6, and after it two sentences could be misread. The paragraph on bounded clique number spoke of their hypotheses and their theorem without naming Fox and coauthors. It now names them. The sentence on who found the exponent 3/4 could be taken as credit for the new derivation from the theorem of Gyárfás, Hubenko and Solymosi, which came from another AI session. It now speaks only of who first noticed the exponent.
- Two more sentences are clearer. Section 3 said that each of these pairs has few common neighbours. This could be read as a statement about all pairs in the list, and then it is false. It now names the pairs that are meant, those of two different vertices that are not joined. Section 5 said that the graphs of OAMD-2026-0015 come from their vertices. It now says how many vertices they have and that all have the same degree.
- The page on the AI systems now lists the corrections made before and after the first publication in two separate lines.
- The page on the AI systems called the reviewing models closely related to the one that wrote the first version. One of them, Claude Opus 5.6, is the same model. The page now says so.
- Theorem 1, Corollaries 2 and 3, their proofs and the Lean statements did not change.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0063-v2/research/OAMD-2026-0063))

- Corollary 3 was false as printed. It left out the condition that the graph has no induced four-cycle. The text now states it. The proof and the Lean theorem always had it. The headline formula and the page on Lean left out the same condition, and they now state it too.
- The text understated earlier work. Theorem 1, even with a smaller constant, follows in a few lines from a theorem of Gyárfás, Hubenko and Solymosi (2002). The text, the summary and the page on earlier work now say so, and Section 6 gives the argument. The note adds the statement with an explicit constant and a proof checked in Lean.
- The description of a theorem of Fox and coauthors was wrong. Its second part bounds the number of cliques with j+1 vertices by means of the number with j vertices, so the case of triangles is j = 2.
- Section 3 said that a certain number is never large in a graph without induced four-cycles. This is false if the graph has large cliques. The text now gives the bound that holds: two vertices that are not joined have at most as many common neighbours as the largest clique has vertices.
- The page on the use of AI said that one session prepared this edition. One session wrote the first version, and other sessions made corrections. The page now says so.
- No proof and no Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0063-v1/research/OAMD-2026-0063))

- Section 5 said that we do not know whether graphs of a certain kind exist. As worded this was wrong, because complete graphs are of that kind. The open case is the one in which the clique number is small compared with the number of vertices, and the text now says so.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0064](research/OAMD-2026-0064/): The exact variance factor for tangent copies of a reversible Markov chain

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0064-v3/research/OAMD-2026-0064))

- Two sentences on finite chains left out a condition: every state must have positive mass in the stationary law. One stands in Step 1 of the proof, the other in the remark on the sign of the eigenvalues in Section 6. Both write a function as a sum of eigenvectors of the chain. If some state has mass zero, this can be false at that state. Both sentences now have the condition.
- The theorem does not depend on these two sentences. The proof uses the spectral measure, which exists for every stationary reversible chain. The two sentences only explain it for finite chains.
- Step 6 of the proof said that the variance of the sum of the copies is positive exactly when the function g is not zero. This is false if g differs from zero only on a set of states with mass zero, because the variance is then zero. The text now says: exactly when ⟨g, g⟩, the mean of g squared, is positive. The two lists of what Lean does not check now say the same. The theorem does not use this sentence.
- The page on the AI systems called the reviewing models closely related to the one that prepared this edition. One of them, Claude Opus 5.6, is the same model. The page now says so.
- Apart from the added condition in Step 1 and the corrected sentence in Step 6, no proof changed. No theorem and no Lean file changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0064-v2/research/OAMD-2026-0064))

- Part (c) of the theorem, on equality, left out a condition. Its equations hold at almost every state for the stationary law, which for a finite chain means at all states of positive mass. Read at every state, the printed statement was false. The Lean statement had the condition. The theorem and Step 6 of its proof now state it too.
- The summary called the new factor smaller for every n. For n = 1 this is false, because both factors are 1. It now says n≥2, as the theorem does. The page on what may be new had the same gap. The summary also said "a known past" where a fully known past is needed.
- The weather example and the chain with two states now say that they start in their stationary law, and the identity for two terms now says that it is for stationary reversible chains. Without a stationary start the numbers of the example would be different.
- The reference list now names all the places in the cited texts that are used here. The statement on the AI systems now makes clear that one session prepared the first version only.
- Apart from the added condition in Step 6, no proof changed. No Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0064-v1/research/OAMD-2026-0064))

- The first comment in the Lean file Audit.lean said that its statements use no definition of this study except in the last section. The first two theorems do use them. The comment now says so. No Lean statement and no Lean proof changed.
- The equation for the number x₃ in Section 9 is stated in the text only and is not checked by Lean. The two lists of what Lean does not check left this out, and now name it.
- No theorem and no proof changed.

### [OAMD-2026-0065](research/OAMD-2026-0065/): The median voter and an even number of candidates

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0065-v3/research/OAMD-2026-0065))

- The page on the reviews said about the review of earlier work: “This session compared the study with its sources and repeated the searches that had failed before.” That was wrong or not exact. It now says: “This session compared the study with its sources and repeated failed searches. One failed again.”
- The page on the reviews said about the independent proof: “It advised against a conjecture for all even numbers, and the study makes none.” This advice was given in a message and is not in the report of that review. The page now says what the report says: “For even numbers from ten on it proved only the two bounds.”
- The page on AI systems called the models of the reviews closely related to the one that prepared the study. That said too little: some of the reviews ran on the same model. The page now refers to the page on the reviews, which names the models.
- The page on AI systems said that the sessions that checked the study had no part in the research. That was not exact: two of them contributed to the first version. They gave a consequence in Section 11, the closest public work, words on the searches, a test in one program and a sentence in the summary. The page now names these contributions. It also says now that another session put in the corrections that were asked for before the first publication.
- No theorem, proof or Lean statement changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0065-v2/research/OAMD-2026-0065))

- The PDF did not say that no human has reviewed the study. It now says so on the first page and at the end.
- The subtitle of the PDF said that a lottery can do slightly better with an even number of candidates. For two candidates this is false. The subtitle now has the condition that there are at least four, and it names the number that is improved.
- The page on the Lean proof said that the audit file restates the key lemma. The restatement left out a part that the proof needs: the candidate found has a path of three arrows to everybody who covers it. The main Lean file always had this part. The audit file now has it too.
- Section 2 said that the computation for ten candidates has not been repeated. A reviewer has run it again, with the programs of this study only. The text now says so.
- The page on the AI systems now says that one session prepared the first version only.
- No theorem and no proof changed. In Lean only this one statement in the audit file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0065-v1/research/OAMD-2026-0065))

- Section 1 said that a few extreme voters cannot change the median distance much. That is wrong. One voter who moves far away can change it a lot. True is that it does not matter how far away the voters beyond the median are.
- The text credited the definitions, among them the median cost, to the paper that asks the question. That paper itself credits them to Anshelevich, Bhardwaj, Elkind, Postl and Skowron. The text now does the same.
- The summary credited the case of an odd number of candidates to our earlier study alone. The lower bound is from the preprint that asks the question. The summary now says so.
- Section 11 said that Frank and Lederer reduce the best rule to a game. They describe the best rule as the one that makes the largest expected path length as small as possible, and they do not call this a game. The text now says so.
- The text called our tournament with a shadow candidate a new step. The paper that asks the question already has this tournament, with our median distances for the case that the shadow is best. Section 11 and the page on earlier work now say so.
- Section 11 and the page on earlier work now also name a bound of the same paper for rules that see only who wins each duel. It covers the numbers of candidates that are powers of 3. Section 9 has such a bound for other numbers.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0066](research/OAMD-2026-0066/): The lower circular von Neumann–Jordan constant of complex ℓ₁ⁿ

**Version 5, 2026-12-25** ([files of version 4](https://github.com/oamd-org/research/tree/OAMD-2026-0066-v4/research/OAMD-2026-0066))

- The page on the reviews said about the review of the mathematics: “It found no error in the mathematics.” That was wrong or not exact. It now says: “It found one gap in (b), now closed.”
- The page on the reviews said about the review of the mathematics: “For version 3 it confirmed the sentence on the equality conditions and the remark that the theorem of 2024 holds in every dimension.” That was wrong or not exact. It now says: “For version 3 it confirmed the sentences on the equality conditions and on Linhart's conjecture in every dimension.”
- The page on the reviews said about the review of earlier work: “This session found that J. Linhart proved the polygon statement behind the result for equal segments in 1988.” That was wrong or not exact. It now says: “This session found that J. Linhart proved the polygon step for two or three equal segments in 1988.”
- The page on the reviews said about the review of earlier work: “After version 1 was public it found that a 2024 theorem of S. Borodachov and five co-authors also covers unequal segments.” That was wrong or not exact. It now says: “Later another reviewer found that a 2024 theorem of S. Borodachov and five co-authors also covers unequal segments.”
- The page on AI systems called the models of the reviews closely related to the one that prepared the study. That said too little: some of the reviews ran on the same model. The page now refers to the page on the reviews, which names the models.
- The text on the conjecture of Linhart now uses the name instead of pronouns.
- The page on AI systems said that the sessions that checked the study had no part in the research. That was not exact: two of them supplied passages of the first version. The page now names these passages.
- Section 1 defined the constants for every complex normed space and said that 1 lies between them. For the zero space this was false, because it has no quotient at all. The text now excludes this space. The theorem was not affected.
- No theorem, proof or Lean statement changed.

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0066-v3/research/OAMD-2026-0066))

- Section 1 said that our earlier study OAMD-2026-0034 named the case of three or more coordinates among its limits. Its present version refers to this study for that case, and the text now says so.
- The page on earlier work credited the extremal pair to H. Li, Y. Zhao and Y. Li for two coordinates only. It now says, as Section 8 does, that the same pair is in their paper for every number of coordinates, where it attains the upper constant for the maximum norm.
- Section 7 said that the main statement in Lean contains the fact that the pair in the theorem attains the value. That statement says only that some pair does. The stronger fact was already a step of the Lean proof. The audit file now states it on its own, and Section 7 names both statements.
- Section 2 called the link with the maximum norm only a comparison of two formulas. There is a reason for it: one pair attains both values. Section 2 now says how.
- The page on the AI systems now says that one session prepared the first version only.
- No theorem and no proof changed. In Lean only the audit file has one more statement.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0066-v2/research/OAMD-2026-0066))

- The study listed the pairs that attain the constant as its own addition. A large part of that description, the angles and the equal weights, already follows from the conditions for equality in a theorem that S. Borodachov and five co-authors published in 2024. The text and the page on earlier work now say so.
- The text now says that the same theorem settles Linhart's conjecture in every dimension, not only in the plane, and names our later study OAMD-2026-0084.
- The page on earlier work said that our study OAMD-2026-0034 names the case of three or more coordinates as unknown. Its present version refers to this study instead.
- The pair of vectors that attains the constant is already in a proof of the paper by Li, Zhao and Li, for every number of coordinates and the maximum norm. The credit was missing for more than two coordinates.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0066-v1/research/OAMD-2026-0066))

- Version 1 claimed too much. It said that this study adds the polygon statement of Section 4 for segments of different lengths. That statement already follows from a theorem of S. Borodachov, P. Boyvalenkov, P. Dragnev, D. Hardin, E. Saff and M. Stoyanova (arXiv:2412.07442, Theorem 7.1 and Corollary 7.5). We had missed their paper.
- Together with Step 1 of our proof, their theorem also gives the value of the constant. Sections 4 and 8, the references and the page on earlier work now say so.
- The study is now called a note and no longer a candidate discovery.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0067](research/OAMD-2026-0067/): The most stable frames for phase retrieval: tight in the plane, icosahedral for six vectors in space

**Version 5, 2026-12-25** ([files of version 4](https://github.com/oamd-org/research/tree/OAMD-2026-0067-v4/research/OAMD-2026-0067))

- The page on the reviews said about the review of the mathematics: “This session re-derived all proofs, compared the Lean statements with the text and tested the bounds with its own programs.” That was wrong or not exact. It now says: “This session re-derived all proofs, compared the Lean statements with the text and recomputed the best values by program.”
- The page on the reviews said about the review of the mathematics: “Both passages were rewritten as it asked.” That was wrong or not exact. It now says: “Both passages were then rewritten.”
- The page on AI systems called the models of the reviews closely related to the one that prepared the study. That said too little: some of the reviews ran on the same model. The page now refers to the page on the reviews, which names the models.
- The page on AI systems now says that later versions contain corrections by other AI sessions.
- The page on AI systems said that the sessions that checked the study had no part in the research. That was not exact: the session that searched the literature wrote passages on earlier work, and the session that checked the proofs supplied some words. The page now names these passages.
- No theorem, proof or Lean statement changed.

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0067-v3/research/OAMD-2026-0067))

- Section 11 said that our Theorem 1 does not give the smallest value for eight vectors in the plane and for larger powers of two. That was misleading. Theorem 1 gives no value for any number of vectors, and for 4, 8, 16, 32 and 64 vectors the value is known from the work of others on polygons. Section 11 now says where the values come from.
- Section 5 now says that we have not read the works on the best octagon and do not know whether there is only one.
- The text and the summary said that the case of an odd factor was known. Every number has the odd factor 1. Meant are the numbers that are not powers of two, and the text now says so.
- No theorem, proof or Lean file changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0067-v2/research/OAMD-2026-0067))

- The title now says that the icosahedral answer in space is for six vectors. The theorem always said so.
- The text on polygons left out eight vectors in the plane without saying so. It now says that this case is known, according to the source.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0067-v1/research/OAMD-2026-0067))

- Section 10 gave the question to Xu, Xu and Zhang. Xia, Xu and Xu asked it, as Section 1 and the page on earlier work already said. Section 10 now says so too.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0068](research/OAMD-2026-0068/): A sharper guarantee for the random threshold dictator in obnoxious facility location

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0068-v3/research/OAMD-2026-0068))

- The page on the reviews said about the review of earlier work: “… and found no smaller factor for this game, for this mechanism or any other.” That was wrong or not exact. It now says: “… and found no smaller factor for this game in the literature.”
- The page on AI systems called the models of the reviews closely related to the one that prepared the study. That said too little: some of the reviews ran on the same model. The page now refers to the page on the reviews, which names the models.
- The page on AI systems now also says where the text has words from the session that checked the mathematics, and that the checking sessions had no other part in the research.
- No theorem, proof or Lean statement changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0068-v2/research/OAMD-2026-0068))

- The proof of part (c) divides by the expected welfare, but did not say why it is not zero between the two ends of the range of the parameter. It now gives the reason. The Lean proof had it.
- The proof of Lemma 1 uses a reflection. It now says that the reflected rule differs from the rule at one single threshold, which does not matter.
- Section 1 said that the older mechanism with ratio 3/2 is from 2013. That is the year of the journal paper. The source says that preliminary work appeared in 2011, and the text now says so.
- A comment in the Lean file named a condition that the theorem below it does not have. The comment is corrected.
- The record of the search now includes two later searches, which found no earlier improvement. The page on the AI systems now says that one session prepared the first version only.
- No theorem or proof in Lean changed. The results are the same.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0068-v1/research/OAMD-2026-0068))

- The record of the search said that only news feeds and a list of publications came up on GitHub. Three pull requests in a public project came up as well. They are about the other question of the source. The record now names them.
- The sentence on the best known upper bound now refers to the literature only. Another law for the threshold may do better, as Section 9 says.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0069](research/OAMD-2026-0069/): The random-order bound for permanents is not the best row-by-row bound

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0069-v3/research/OAMD-2026-0069))

- The page on the reviews said about the review of the mathematics: “It asked us to say more exactly what Lean covers: Lean proves Theorems 1 and 2, and nothing about rows of a general form. Theorem 3 has a written proof only.” That was wrong or not exact. It now says: “It asked us to say more exactly what Lean covers: for example, Theorem 2 only for vectors with two coordinates. Theorem 3 has a written proof only.”
- The page on the AI systems said that the second session of the independent proof had seen only the statement and a short reduction from the first report, and that it used a different route. The page on the reviews said nearly the same. That was not exact. The session was also given ideas to try, among them the loss in the entropy proof, and its proof starts from the same formula for the loss as ours. Both pages now say so.
- The page on the AI systems said that the sessions that checked the study had no part in the research. That was not exact: two of them wrote sentences that are in the study. The page now names these passages. For the models of the reviews it now refers to the page on the reviews.
- No theorem, proof or Lean statement changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0069-v2/research/OAMD-2026-0069))

- Section 2 called the random-order bound R a row factor, but gave it no value at a row of zeros. The value there is now set to 0. No proof uses this case.
- The page on the Lean proof gave a wrong reason why a term with p\_j = 0 in the formula for Lambda is 0. The reason is the factor p\_j itself, not the rule of Lean for division by zero.
- The text version of the paper now says at the top that it is AI-generated and that no human has reviewed it. The PDF already said so. Two printing errors in the PDF are repaired.
- The page on the AI systems said that one session prepared this edition. That is true for the first version only, and the page now says so.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0069-v1/research/OAMD-2026-0069))

- A later check found that the bound for permanents behind Theorem 1 follows in a few lines from a classical theorem, MacMahon's Master Theorem, and that this gives a slightly smaller value on a longer range of t. Section 4 now says this and gives the argument. The study is now a note and no longer a candidate discovery. What may be new is Theorem 3, which Lean does not check.
- The text gave no credit to the source for two things. The source also writes down what the entropy method loses and uses it, and it states that the function is strictly concave with a unique maximiser. Both are credited now.
- Section 3 said that the new value cannot be improved by much. The known room below it is about six times its gain, and the text now gives both numbers.
- The record of the search now names the later searches.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0071](research/OAMD-2026-0071/): The set-tuple inequality of O'Neill and Verstraëte is not tight beyond t = 2

**Version 5, 2026-12-25** ([files of version 4](https://github.com/oamd-org/research/tree/OAMD-2026-0071-v4/research/OAMD-2026-0071))

- The page on the reviews said about the review of the mathematics: “For version 3 it checked the condition t ≥ 3, which another AI session had found missing in the statement of Theorem B.” That was wrong or not exact. It now says: “It had missed that Theorem B needs the condition t ≥ 3. Another AI session found this, and version 4 has it throughout.”
- The page on the reviews also said that this review asked for clear labels on two statements that Lean does not check. There were three. The page now says so.
- The page on the reviews said about the review of earlier work: “For version 3 it checked the corrected sentences.” That was wrong or not exact. It now says: “In version 4 it checked that the sentences about the value 1/2 have the condition t ≥ 3 where they need it.”
- The page on the reviews said about the independent proof: “This session was given only the claims and proved all three again: the bound for every t from three on, its decay when the number of indices grows, and that the six permutations are the only case with the value one half.” That was wrong or not exact. It now says: “This session was given only the claims and proved all three again: the bound for every t from three on, that the six permutations reach the value one half, and that this is the only case.”
- The page on the reviews said about the independent proof: “It also found a false sentence in our text about the case where the number of indices equals t. That sentence is corrected.” That was wrong or not exact. It now says: “Its value for the case where the number of indices equals t showed that a sentence in our text was false. It is corrected.”
- The page on AI systems called the models of the reviews closely related to the one that prepared the study. That said too little: some of the reviews ran on the same model. The page now refers to the page on the reviews, which names the models.
- The page on AI systems did not name a few sentences that the session reviewing the mathematics had worded. It names them now.
- The summaries said that O'Neill and Verstraëte generalised the inequality in 2021. That was wrong: their first arXiv version of December 2018 already has it, and 2021 is only the year of publication. Both summaries are corrected.
- Section 8 named two versions of that paper as the ones we used. It now adds that the first arXiv version was used only for the history in Section 7.
- No theorem, proof or Lean statement changed.

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0071-v3/research/OAMD-2026-0071))

- Version 3 put the missing condition t ≥ 3 into Theorem B. Its note said that the condition is now wherever the theorem is repeated. That was false. The summary, Sections 2 and 6 and the page about the Lean proof still said, without this condition, that only the six permutations reach the value 1/2. For t = 2 other examples reach it too. All these places now have the condition. Section 2 and the page about the Lean proof also said, without this condition, that the sum is less than 1/2 for m ≥ 4. For t = 2 it can be 1 for every m. Both now have the condition, and Section 6 states it for all three Lean results.
- Section 8 says that the bound is reached only for t = m = 3. It now adds that this, too, is meant for t ≥ 3.
- Section 7 and the page on earlier work now say that the question is older than the published paper. The first arXiv version of December 2018 already asks it, and J. O'Neill lists it as an open problem in slides of March 2019. The record of the search now includes a third search.
- The page on the AI systems now says that one session prepared the first version only, and that later corrections come from other sessions.
- No theorem, proof, number or Lean file changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0071-v2/research/OAMD-2026-0071))

- Theorem B says which examples reach the value 1/2. Its statement did not repeat the condition t ≥ 3. Without that condition it is false: for t = 2 other examples also reach 1/2. The condition is now in the theorem and wherever it is repeated. The proof always used it, and the Lean statement always had it.
- Section 3 now says that the sequences in its last examples have t distinct indices.
- No proof, number or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0071-v1/research/OAMD-2026-0071))

- The subtitle and the one-line description said that six permutations reach the bound 1/2, without saying for which t. This holds for t = 3 only. For larger t the sum is at most 4/11. Both now say so.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0072](research/OAMD-2026-0072/): Circular means of any exponent in the complex ℓₚ plane

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0072-v3/research/OAMD-2026-0072))

- The first comment in the Lean file Audit.lean said that all statements in this file use only notions of the library Mathlib. That was false: the check audit\_hilbert uses the two formulas H and K of this study. The comment now names this exception.
- The introduction of the Lean file Main.lean called two theorems max\_k and min\_k. Their names are max\_K and min\_K, and the introduction now says so.
- The list of what Lean does not check left out the remark in Section 8 that a classical theorem on rearrangements gives the two cases with the value H(p, q). This remark has a written argument only, as Section 7 says, and the list now names it.
- Section 8 and the page on earlier work now name a place where this classical theorem can be read, Theorem 3.1 of Puccetti and Wang (2015). Before, the reader had to look it up in our earlier study. They also say that we know the paper of Lorentz only through Puccetti and Wang.
- The page on earlier work left out two limits on p. The theorem gives the largest value for 2 ≤ p < ∞ and the smallest for 1 ≤ p ≤ 2, and the page now says so.
- The page on the AI systems now lists the corrections made before and after the first publication in two separate lines.
- The page on the AI systems called the reviewing models closely related to the ones that wrote and corrected this text. One of them, Claude Opus 5.6, is the same model. The page now says so.
- No theorem, proof or Lean statement changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0072-v2/research/OAMD-2026-0072))

- Section 8 now gives a missing credit: the two cases with the value H(p, q) are a short consequence of a classical theorem on rearrangements that goes back to Lorentz (1953). The summary on the web page and the page on earlier work say so too.
- Proposition 2, the summary of the paper and the one-line description did not say that p is finite. The proofs need this condition, and it now stands there.
- Section 9 counted the smallest value for p = 2, q at least 2 and three or more coordinates among the open cases. That was false: this value is 1.
- The proof of Corollary 4 said that all pairs which attain the values in Theorem 1 have two vectors of equal length. This is false for p = 2. The proof needs it only for the two pairs named in Theorem 1, and the text now says that.
- A remark in Section 5 called the length only a quasi-norm for all p up to 2. That was false for p from 1 to 2, where it is a norm.
- Two small conditions were missing: the common factor in Section 1 must not be 0, and Corollary 3 needs a space with a nonzero vector, a positive q and an epsilon that is not negative.
- The page on the Lean proof said that the lemmas mem\_H and mem\_K name the pairs with the extreme values. Their statements say only that some pair has the value. The list of what Lean does not check left out the remarks in Section 9 on more coordinates. Both are repaired.
- The page on the AI systems said that one session prepared this edition. That is true for the first version only, and the page now says so.
- Theorem 1, its proof and the Lean files did not change.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0072-v1/research/OAMD-2026-0072))

- The PDF of version 1 called itself version 2 in the footer. The number is now right.
- The remark on more coordinates called all other cases open. For even p with q at most p and enough coordinates, the proof in this note already gives the value. The text now says so.
- The credit to Pavlović (1988) now names the remark that extends the theorem to exponents up to 2.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0074](research/OAMD-2026-0074/): No tree is worse than the star in the random tree search game

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0074-v3/research/OAMD-2026-0074))

- The page on AI systems called the models of the reviews closely related to the one that prepared the study. That said too little: some of the reviews ran on the same model. The page now refers to the page on the reviews, which names the models.
- The page on AI systems did not say that the session that checked the mathematics had proposed wording for some sentences of the text, and that a separate session had supplied the case of stars in the proof of Proposition 3. The page now names both.
- The page on earlier work said that the files of Stone's repository were last listed at 04:03 UTC on 25 December 2026. They were listed again at 05:47 UTC, with the same result. The page now gives this time.
- No theorem, proof or Lean statement changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0074-v2/research/OAMD-2026-0074))

- The short descriptions said that no tree is worse for the first player than the star. They left out that both must have the same number of vertices. Without this condition the sentence is false: with three vertices the star gives five ninths, with four vertices it gives only one half. The title is a short form of the same statement. It also means trees with the same number of vertices.
- The page on earlier work called the result a discovery. It is a candidate discovery: we found no earlier proof, but novelty is not established. The page now says so.
- The proof of Proposition 3 did not treat stars separately, and for them the recursion in the proof names trees that do not exist. The case is now treated first. The proposition is unchanged.
- The text said that Lean does not check the values for three and five vertices. Lean checks them for the star. Only the double star and the path with five vertices are not checked. The text now says so.
- The page on the use of AI said that one session prepared this edition. That is true for the first version only, and the page now says so.
- No theorem and no Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0074-v1/research/OAMD-2026-0074))

- The text said that an inequality in Stone's note would give the odd case, and that the note does not prove it. By an identity in the same note the inequality is equivalent to Theorem 1, so Theorem 1 proves it. The text now says so.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0075](research/OAMD-2026-0075/): How far a growing circle can reach in the ℓ₁-sum of two Hilbert spaces

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0075-v3/research/OAMD-2026-0075))

- The page on the reviews said about the review of earlier work: “It compared every statement about other papers with those papers and asked for no change in version 1.” That was wrong or not exact. It now says: “It compared all but one statement about other papers with them and asked for no change in version 1.”
- The page on the reviews said about the review of the mathematics: “This session re-derived both theorems and the corollary step by step, checked every identity in exact arithmetic and compared the Lean statements with the text. It found no error.” That was not exact. It checked the polynomial identities in exact arithmetic, and it found no error in the theorems, the proofs or the Lean statements. The page now says so, and it says that this review had missed the faults that versions 2 and 3 corrected.
- The page on the AI systems said that the sessions that checked the study had no part in the research. That was not exact: the one that reviewed the mathematics had proposed some of the wording in Section 6 and on the page on Lean. The page now says so. It also names the session that supplied the argument in Section 7 for all pairs of spaces. For the models of the reviews it now refers to the page on the reviews.
- Section 6 named Theorem 2 for two copies of the complex numbers next to special cases of results of Li, Zhao and Li, and did not say that it is from the companion study OAMD-2026-0017. It now says so.
- No theorem, proof or Lean statement changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0075-v2/research/OAMD-2026-0075))

- The formula at the head of the page did not say in which space u and v lie, and it did not explain M. They are unit vectors of the ℓ₁-sum of two nonzero complex Hilbert spaces. In other spaces the formula can be false.
- Version 2 said only for two copies of the complex numbers that one inequality in the proof also follows from a theorem of Davie, Haagerup and Tonge. The theorem gives this inequality for all pairs of nonzero complex Hilbert spaces. The text now says so and shows how.
- The line under the title of the PDF and a sentence in Section 7 spoke of the exact growth and the exact quotient. The study finds the largest quotient over all unit vectors, and the text now says so.
- Corollary 3 now repeats its conditions: p lies between 0 and 1, and u and v are unit vectors of the spaces in Theorem 1. The equation for p has other real solutions, and for them the formula is wrong.
- Section 1 now defines the constant for nonzero complex spaces only, and Section 8 asks its question for nonzero spaces only.
- The page on earlier work gave the value 2 − r to the complex plane with the maximum norm. It belongs to the space of pairs of complex numbers with that norm.
- The page on Lean now says that Theorem 2 also allows r = 0, that the program prints two numbers of the worked example without testing them, and that Lean does not check the remark on the known theorem in Section 7 and the statements in Section 8.
- The page on the AI systems said that one session prepared this edition. One session wrote the first version, and other sessions suggested or made corrections.
- Apart from these conditions no theorem changed. No proof and no Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0075-v1/research/OAMD-2026-0075))

- For two copies of the complex numbers, one inequality in the proof also follows from a theorem of Davie, Haagerup and Tonge on 2×2 matrices, as version 5 of the companion study OAMD-2026-0017 says. The text now says so.
- The footer of the PDF of version 1 named another study by mistake. It now has the right number.
- The page on Lean said that "we" compared the formal definitions with the source. AI systems did this, and no human. The page now says so.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0076](research/OAMD-2026-0076/): The zero forcing number of powers of a graph times a long path

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0076-v3/research/OAMD-2026-0076))

- The page on the reviews said about the sessions that examined the study: “None of them wrote it.” That was wrong or not exact. It now says: “None of them wrote it, with two exceptions: the session that reviewed earlier work supplied the argument in Section 10 for k ≤ ℓ−n+1 and for boxes, and the boxes named in Section 2, and the session that reviewed the mathematics wrote several sentences in Sections 10 and 12.”
- The page on the reviews said about the review of the mathematics: “It found no exception and no error.” That was wrong or not exact. It now says: “It found no exception and no gap.”
- The page on the reviews said about the review of earlier work: “A later search found a manuscript by Budnitz of December 2026 that settles paths of two and three points; it is now credited too.” That was wrong or not exact. It now says: “Another session later found a manuscript by Budnitz of December 2026 on paths of two and three points; it is now credited too.”
- The page on AI systems said that the sessions that checked the study had no part in the research. That was not exact: two of them supplied words or arguments that are now in the study. The page now says so, and it also names the sentences that the session that reviewed the mathematics wrote.
- The page on AI systems named Claude Opus 5.5 as a second model of the reviews. Our records show only Claude Opus 5.6, the model that also prepared the study. The page now refers to the page on the reviews, which names the models.
- The page on AI systems now says that all later versions contain corrections, not only those that it named.
- No theorem, proof or Lean statement changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0076-v2/research/OAMD-2026-0076))

- Section 10 quotes a computation from our study OAMD-2026-0024, on a simpler bound for grids. We had left out the condition that the grid has at least as many layers as the graph H has vertices. Without it the sentence was false: for three vertices, two layers and k = 1 the bound is 2 and not 3. The sentence now gives the whole range, 2 ≤ n ≤ 14, n ≤ ℓ ≤ 33 and 1 ≤ k < ℓ. The page on earlier work had the same gap and is corrected too.
- The summary of the text now says that k is at least 1. The theorems always said so.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0076-v1/research/OAMD-2026-0076))

- The value for k = 1 was credited to a paper of 2017. That paper credits it to the AIM group (2008), and the text now says so.
- The existence of real symmetric matrices with prescribed eigenvalues and a given graph is now also credited to Monfared and Shader. The text said that the preprint of Abiad and others began the study of these numbers. It now says the systematic study.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0077](research/OAMD-2026-0077/): Voting rules that see only who wins each duel

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0077-v3/research/OAMD-2026-0077))

- The page on the reviews said about the review of the mathematics: “This session re-derived both theorems, compared the definitions with the source and the Lean statements with the text, and recomputed the best guarantees for three to six candidates in exact arithmetic. It found no error and required no change. The value for eight candidates comes from an earlier study of this series; the session did not recompute it.” That was wrong or not exact. It now says: “This session re-derived both theorems, compared the definitions with the source and the Lean statements with the text, and recomputed the best guarantees for three to eight candidates in exact arithmetic. The values for eight candidates are computed and not proved. It found no error in the mathematics and required no change. It overlooked that the PDF of the first two versions did not say that no human has reviewed the work.”
- The page on the reviews did not say that the review of earlier work had missed three credits and had proposed misleading words for the introduction. Version 2 corrected both. The page now says so.
- The page on the AI systems said that the sessions that checked the study had no part in the research. That was not exact. The one that checked the mathematics had suggested a step of the argument in Section 2. The one that searched for earlier work had proposed a sentence in Section 8, a row of the page on earlier work and two sentences of the list of changes for version 3. The words of two passages in Section 2 came from a separate session that read the study later. The page now names all of this. For the models of the reviews it now refers to the page on the reviews.
- No theorem, proof or Lean statement changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0077-v2/research/OAMD-2026-0077))

- The PDF did not say that no human has reviewed the study. It now says so at the end.
- The argument that a best guarantee exists left out a step: for every tournament, some candidate reaches all others by paths of at most two arrows, so that some guarantee is possible at all. The step is now in Section 2.
- For eight candidates, the comparison with rules that see complete rankings said only that the exact value is not known. Two computed values from an earlier study in this series suggest that a rule that sees only the duels loses something there, too. The text now gives both numbers and says that they are computed and not proved.
- The page on the use of AI said that one session prepared this edition. That is true for the first version only, and the page now says so.
- No theorem changed, and no proof of a theorem and no Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0077-v1/research/OAMD-2026-0077))

- The introduction said that Kizilkaya, Kalayci, Kempe and Micha studied the median mainly for rules that see all rankings. They also have rules and bounds for rules that see only the duels. The text now says so.
- Three credits were added: a rule of the same authors with the guarantee 4 minus 1/m, and in the paper on the total distance, earlier claims by Anshelevich and others and by Kempe and a bound of 4.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0078](research/OAMD-2026-0078/): An old answer to a question about bisectors in normed planes

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0078-v3/research/OAMD-2026-0078))

- The page on the AI systems said that one session wrote this text. That was not exact. Two of the reviewing sessions had written a few passages of the first version, and other sessions made the corrections of versions 2 and 3. The page now says so.
- The entry for version 3 left something out. Three places had also said that Corollary 3 is stronger than the Dunkl–Williams inequality. This is true for its second bound only: the first bound is weaker when the length of u - v is less than 0.343 times the length of u + v. Version 3 corrected these places too.
- Two comments in the Lean file called a simpler, linear bound the same bound as the one with the function φ. This was false: for some lengths the linear bound is weaker. The comments now say for which.
- No theorem, proof or Lean statement changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0078-v2/research/OAMD-2026-0078))

- One sentence said that Corollary 3 is best possible. This is true for its second bound only. For the first bound it is false when the length of u - v is less than 0.585 times the length of u + v. The sentence, the page on the Lean files, the page on earlier work and the test program now name the second bound.
- The list of the tools used in our direct proofs left out the intermediate value theorem. It is used to show that the bisector contains suitable points.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0078-v1/research/OAMD-2026-0078))

- Two credits were missing. The example that shows that the constant 1/2 is sharp goes back to James (1945), as a later paper reports. The vectors that give equality in Theorem 1 for small r are in the proof of Example 4.1 of reference [1].
- No theorem, proof or Lean file changed.

### [OAMD-2026-0079](research/OAMD-2026-0079/): The exact worst-case regret of follow the leader

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0079-v3/research/OAMD-2026-0079))

- The page on the AI systems said that one session prepared this edition and that, as far as its records show, no other AI system contributed to the proof. That was not exact. Other sessions had written some sentences of the first version, two of them in the proof, and later sessions made the corrections of versions 2 and 3. The page now says so. It also says that the blind check was not given the argument on games in fewer than n dimensions.
- The page on the Lean files said that the test program compares its decimals and the simplex game with the number printed by PEPit. It compares one value only: the formula for two rounds with M = 1 and D = 1/2. The page now says so.
- The page on earlier work and the entry for version 3 said that none of the 79 papers that cite the PEPit paper is about follow the leader. This was concluded from the titles alone: no title names the rule. The page now says this, and that most of these papers were not opened.
- No theorem, proof or Lean statement changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0079-v2/research/OAMD-2026-0079))

- The rule was defined by a point where the losses so far are smallest. If the set is not closed there may be no such point. The text now says that we consider only games in which it exists.
- The regret of the game may have no largest value also when the set is closed, if the space has infinite dimension and is not complete. This case was missing.
- The text said that n rounds need n dimensions, but it proved only that the bound is not attained in fewer dimensions. It now also shows that games in fewer dimensions do not come arbitrarily close to the bound. Lean did not check this argument.
- The text said that a program computes the worked example and the comparison with PEPit. The program computes the decimals and plays the general game, but it does not run PEPit, and the variant of the example without ties was computed by hand only. The text now says so.
- The page on earlier work now reports a search among 79 papers that cite the PEPit paper. None is about follow the leader.
- No theorem changed, and no proof of a theorem and no Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0079-v1/research/OAMD-2026-0079))

- The section on limits said that variants of the rule with a regularisation term are the ones used in practice. That is not true in general, and we had no source for it. The words are removed.
- The regret of the game was defined as a largest value. If the set is not closed there may be none. The text now says what the bound means in that case.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0080](research/OAMD-2026-0080/): Weak Hardy quasi-arithmetic means are Hardy means near zero

**Version 5, 2026-12-25** ([files of version 4](https://github.com/oamd-org/research/tree/OAMD-2026-0080-v4/research/OAMD-2026-0080))

- The page on the AI systems said that all of the work was done in one session. That was not exact. The session that searched the literature had written the direct argument at the end of Section 6, other sessions had supplied the title and a few changes of wording, and later sessions made the corrections of versions 2 to 4. The page now says so. It also says more exactly what the blind check did not cover.
- The summary said that we prove it for all symmetric, monotone, repetition-invariant means. A reader could take this for the whole equivalence, which the study does not claim for these means in general. What we prove for them is the other direction, from weak Hardy to Hardy for small terms. The summary now says so.
- No theorem, proof or Lean statement changed.

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0080-v3/research/OAMD-2026-0080))

- The summary said that one direction was known and that we prove the other. It did not say that for some generating functions the other direction also followed from known results. The summary and Section 1 now say so. The credit itself was already in Section 8.
- The section on limits said that the example in Section 3 shows that more is not true in general. This was false. The proof gives the Hardy property below every bound in the interval, not only below some bound. The section now says this and gives the argument. Lean did not check this remark. The example shows only that the property can fail on the whole interval.
- The same section said that the proof gives no value for the bound. For quasi-arithmetic means every bound in the interval works, by a result of Pasteczka that the text already quoted. The sentence now says so.
- Section 3 described the second operation of the proof wrongly. It keeps every L-th term and leaves out all others.
- Section 8 now says more exactly what we add to a known inequality, and that the derivation of the known special case needs a short argument that we leave out.
- One comment in the Lean file gave the wrong number of a theorem of the source. No theorem and no proof changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0080-v2/research/OAMD-2026-0080))

- Two parts of the result were implied by known work that the text did not name. The inequality at the end of Step 3 follows in a few lines from a paper of Páles and Pasteczka (2019). For increasing concave functions with a finite limit at 0 the conjecture follows from results on Cesàro–Orlicz spaces, mainly by Kiwerski and Kolwicz (2018). Both are now credited. We found nothing that implies the conjecture as a whole.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0080-v1/research/OAMD-2026-0080))

- The conjecture is from 2018, not from 2020. It is in the preprint of December 2018; 2020 is the year of the journal issue.
- Two steps of the proof use ideas that are in a paper of Páles and Pasteczka of 2016: sorting the sequence, and writing every term twice. The text now credits them.
- The section on limits said that we did not know whether the mean must be nondecreasing and repetition invariant. Neither condition can be dropped, and the section now has a short example for each. These two examples were not checked by Lean.
- Two sentences are now clearer: what the source asks in its Remark 3.7, and for which means the equivalence is routine.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0081](research/OAMD-2026-0081/): Five quantum states whose overlaps no pure states have

**Version 5, 2026-12-26** ([files of version 4](https://github.com/oamd-org/research/tree/OAMD-2026-0081-v4/research/OAMD-2026-0081))

- Section 8 said about mutually unbiased bases: “Such bases are called mutually unbiased, and C^d has at most d+1 of them”. For d = 1 that is false if bases that differ only by a phase count as different, as the text allowed. The sentence now begins “For d ≥ 2”. The study uses the bound only for d = 2, where it is three.
- The last line of the paper said: “Lean checks the formal statements listed in Section 7 and nothing else.” That was false. Lean also checks statements that Section 7 does not list, for example that every list realised by pure states belongs to the set of all possible lists. The table on the page on Lean lists this one. The line now says: “Section 7 summarises which results Lean checks.”
- GPT-6.3 Astra found these two sentences when it read the study on 25 December 2026. The page on the AI systems now says so.
- No theorem and no Lean file changed.

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0081-v3/research/OAMD-2026-0081))

- The page on the reviews said about the review of the mathematics: “This session re-derived every step, including the topological argument in Lemma 4, compared the quotations and definitions with the thesis, and restated the Lean theorems in basic terms.” That was wrong or not exact. It now says: “This session re-derived every step, including the topological argument in Lemma 4, compared the quotations and definitions with the thesis, and restated Theorem 1 in Lean in basic terms.”
- The page on AI systems said that the sessions that checked the study had no part in the research. That was not exact. The page now names more of the passages and arguments that came from them. For the models of these sessions the page now refers to the page on the reviews.
- No theorem, proof or Lean statement changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0081-v2/research/OAMD-2026-0081))

- The test program and its stored output called the number 3.95e-04 the best fit by pure states to the list of Theorem 1. That was false. The fitted vectors do not have length exactly 1, and the number contains the errors of their squared lengths. The program and its output now say so. The number is the same, and neither the paper nor a proof uses it.
- The page on the AI systems now says that other AI sessions made the corrections after the first version.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0081-v1/research/OAMD-2026-0081))

- The text gave the case of graphs without a K4 minor, and the failure of Conjectures 7.22 and 7.23, to our study OAMD-2026-0038 alone. That study says that both follow in a few lines from earlier work of others. The text now names this work.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0082](research/OAMD-2026-0082/): Hermitian Toeplitz determinants of convex functions, for matrices of every size

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0082-v3/research/OAMD-2026-0082))

- The page on the reviews said about the review of the mathematics: “This session derived every step again, compared the Lean statements with its own version and tested the lower bounds on 1086 functions with exact arithmetic.” That was wrong or not exact. It now says: “This session derived every step again, compared the Lean statements with the text, and the bounds also with its own Lean version, and tested the lower bounds on 1086 functions with exact arithmetic.”
- The page on the reviews said about the review of earlier work: “It found that one step, a formula for the coefficients, follows from a theorem of 1973, and that the whole proof combines known theorems.” That was wrong or not exact. It now says: “It found that one step, a formula for the coefficients, follows from a theorem of 1973, and that the proofs combine known theorems, apart from a short argument on the cases of equality that it did not find elsewhere.” It also said: “The paper of 1973 could not be opened.” That was not exact either. It now says: “The session did not read the paper of 1973 itself.”
- The page on AI systems said that one session prepared this edition. That session prepared the first version, and the page now says so.
- The page on AI systems said that the sessions that checked the study had no part in the research. That was not exact: two of them supplied passages and a credit that are now in the study. The page now names them.
- The page on AI systems called the models of the reviews closely related to the one that prepared the study. That said too little: some of the reviews ran on the same model. The page now refers to the page on the reviews, which names the models.
- The page on AI systems now says that all later versions contain corrections, not only those that it named.
- No theorem, proof or Lean statement changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0082-v2/research/OAMD-2026-0082))

- The first sentence of the short summary was false. It left out that the function must be normalised, that is f(0) = 0 and f′(0) = 1. Without this condition f(z) = 2z is a counterexample. The summary, the one-line text and the short formula now state the condition. The theorems always had it.
- The short texts now say for which orders α the sharp lower bounds are proved: α ≥ 0 for convex functions and α ≥ 1/2 for starlike functions. The section on limits also names the convex case.
- The proof of Theorem 3 (a) now says why its first part also settles the two end cases, α = 1/2 for starlike and α = 0 for convex functions.
- The list of what Lean checks now names both audit theorems behind Theorem 1. The text says that the bounds for convex functions also use the theorem of Marx and Strohhäcker.
- No theorem and no Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0082-v1/research/OAMD-2026-0082))

- The summary said that earlier papers had settled the orders up to 4 one at a time. One paper treats two orders together. The words are gone.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0083](research/OAMD-2026-0083/): When can the entropy of a sum exceed the entropy of a difference?

**Version 5, 2026-12-25** ([files of version 4](https://github.com/oamd-org/research/tree/OAMD-2026-0083-v4/research/OAMD-2026-0083))

- The page on the reviews said about the review of the mathematics: “This session checked every step and constant again with exact arithmetic, also in the long proof that three whole numbers are not enough.” That was wrong or not exact. It now says: “This session checked every step and recomputed every constant, also in the long proof that three whole numbers are not enough.”
- The novelty assessment and the page on the reviews said that the session that checked the literature read the four arXiv versions of the source. It read parts of the newest one and searched the three older ones for certain words. The novelty assessment also said that this session looked at the papers that cite the source or the paper of Lapidoth and Pete. It read their titles and some of the abstracts. The texts now say this.
- The page on AI systems said that the sessions that checked the study had no part in the research. That was not exact: two of them supplied wording that is now in the text. The page now names it.
- The page on AI systems called the models of the reviews closely related to the one that prepared the study. That said too little: some of the reviews ran on the same model. The page now refers to the page on the reviews, which names the models.
- No theorem, proof or Lean statement changed.

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0083-v3/research/OAMD-2026-0083))

- The summary said that eight was the best known number of values for whole numbers. That claimed more than we know. Eight is the number in the examples of the source, and the text now says so.
- Four short steps were missing in the proofs and are now written out: inequality (1) holds for all weights that are not negative and not only for probabilities, the function in Step 3 of Section 6 is continuous up to t = 1, the last bound in Step 5 decreases, and Corollary 2 for m = 3.
- Section 9 now names a paper of Cohen and Zamir (2008) that we could not read. According to Lapidoth and Pete, it shows that the two entropies can differ by almost one bit. We do not know whether it contains small examples. The section also repeats the credit to Harremoës and Topsøe for the case of three elements.
- The headline formula now says that the group is abelian. The theorem always said so.
- No theorem and no Lean file changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0083-v2/research/OAMD-2026-0083))

- Our direct proof for groups with three elements was called different and shorter. It is a special case of a theorem of Harremoës and Topsøe (2001) on the largest entropy for a given sum of squares. The text now credits them.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0083-v1/research/OAMD-2026-0083))

- The text did not say that the third example of the source has only six values. It does now. The number eight holds for whole numbers.
- One remark could be read as if the case of more than three values were settled. It concerns only some sets of four integers, and the text now says so.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0084](research/OAMD-2026-0084/): Linhart's conjecture on the variance of the width of zonotopes

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0084-v3/research/OAMD-2026-0084))

- The summary at the top of the paper lacked a third condition: the zonotopes must lie in a space of the same dimension. Without it the sentence is false. The regular hexagon in the plane and the cube in space are both regular zonotopes spanned by three segments, and at the same mean width the width of the cube varies more. The summary now has the condition. The conjecture as quoted in Section 1, the proof and the Lean statement always had it.
- The two short summaries on the study page, the sentence on Linhart's own theorem in Section 1, the corollary in Section 2 and the page on earlier work did not say it either. They now do. The corollary means the same as before.
- A comment at the top of the file Audit.lean was false. It said that only notions of the library Mathlib appear in the statements of that file. The last two statements, on the cube and on the regular hexagon, use the definition of a regular system from this study. The comment now says so.
- A comment at the main bound in the file Main.lean left out two conditions of the theorem: the dimension is at least two, and not all segments have length zero. Without them the sentence on equality is false. The comment now names them.
- The entry for version 3 did not name two changes. The last item of Section 7 had not said what the regular polygon is compared with. Since version 3 it does: with zonotopes in the plane that have the same number of segments, at least two, and the same mean width. And since version 3 the file README.md ends with the notice that the PDF already had: the work is AI-generated and has no human or peer review.
- The page on what Lean checks described the two Lean theorems on the conjecture without their conditions on the second zonotope. In that form the sentence is false. The page now says that both zonotopes are spanned by the same number of segments in the same space and have the same total length or the same mean width. The Lean statements always had these conditions.
- Two comments did not describe exactly what stands below them. In Main.lean, a lemma on the rotations of a plane was said to give an average. It gives the integral over the angles from 0 to π, which is π times the average. At the top of the program tests/check.py, the first check was said to concern a single product. It compares the mean square of the width with formula (1). Both comments are now right, and the program prints the same numbers as before.
- A sentence in Section 7 used a gendered pronoun for the author of a cited paper, whose pronouns we do not know. It now speaks of the proof in that paper. Its content is the same.
- No proof and no Lean statement changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0084-v2/research/OAMD-2026-0084))

- The summary at the top of the paper stated the conjecture without its two conditions. As printed the sentence was false. It is about zonotopes that are spanned by the same number of segments and have the same mean width, and the summary now says so. The conjecture in Section 1, the theorem and its corollary always had these conditions.
- Section 5 quoted a published theorem without the condition that the function is continuous on the closed interval from 0 to 1, and it did not say that the second measure is a probability measure too. In that form the theorem is false. The conditions are added. They hold here, so the conclusion does not change.
- The text now says that being regular is a property of the given segments and not of the body alone, and that the two remarks on pairs without a regular zonotope need at least as many segments as dimensions.
- The page on the use of AI now says that later versions contain corrections by other sessions.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0084-v1/research/OAMD-2026-0084))

- For equal lengths, the proof in Linhart’s paper of 1988 already gives bound (a), except for the values of two constants that depend only on d, and shows that only regular zonotopes reach it. The text now credits this.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0085](research/OAMD-2026-0085/): When more than n sets of odd size k force five odd intersections

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0085-v3/research/OAMD-2026-0085))

- The page on the reviews said about the review of earlier work: “It noted that some steps are standard and that a few older papers could not be opened.” That was wrong or not exact. It now says: “It noted that some steps are standard. It did not read a few older papers.”
- The page on AI systems said that the sessions that checked the study had no part in the research. That was not exact: the session that reviewed the mathematics supplied a remark in Section 9, some sentences in Section 8 and some wording elsewhere. The page now says so.
- The page on AI systems called the models of the reviews closely related to the one that prepared the study. That said too little: some of the reviews ran on the same model. The page now refers to the page on the reviews, which names the models.
- Section 7 said that the least values use O'Neill's bound of three odd pairs. Only the least value 3 uses it, and the text now says so.
- No theorem, proof or Lean statement changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0085-v2/research/OAMD-2026-0085))

- The note on version 2 and the page on earlier work said that the condition on n in Theorem C follows from Brown's theorem in about ten lines. That claimed too much. Only the last step of the proof follows, once one knows that there are n + 1 sets and that the three odd pairs are disjoint. Section 8 had this right, and the page on earlier work now says the same.
- The proof of Theorem C uses O'Neill's bound of three odd pairs, which we quote from the source and do not prove. Section 6 said so, but the list of what Lean does not check did not. Section 7 and that list now name it.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0085-v1/research/OAMD-2026-0085))

- Steps 1 to 3 of the first proof are a special case of a known theorem, the classification by E. H. Brown (1972) of quadratic forms with values modulo 4. An expert gets Theorem A and the condition on n in Theorem C from it in about ten lines each. The text had only called the tools standard. It now names the theorem. The families of Theorem B do not follow from it.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0086](research/OAMD-2026-0086/): One distance behind several convergence theorems for rational recurrences

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0086-v3/research/OAMD-2026-0086))

- The comment at the top of the Lean file was false for equation 11. It said that this equation is treated for all parameters. The theorem there needs A to be smaller than α, and the comment now says so. The text and the Lean statement always had this condition.
- A second comment in that file, at an auxiliary theorem on positive solutions, left out that β must be positive. Without this condition the statement is false: if each new number is one divided by the product of the last two, the numbers repeat with period three. The Lean statement always had the condition, and the comment now names it.
- The entry for version 3 left out some small changes of that version. Step 1 of the proof says that the numbers u and v are positive, which it needs. Section 7 speaks of any two positive solutions, where it had said any two solutions, and gives the journal and the pages of the paper by Ladas, Lugo and Palladino. The page on Lean says that the audit file restates the main Lean theorems, where it had said the theorem and the corollary. The page on the AI systems says that only the sections on these equations were read in the two papers of Amleh, Camouzis and Ladas, that the named session prepared the first version, and that later versions contain corrections by other sessions.
- The page on the AI systems called the reviewing models closely related to the one that prepared this study. One of them, Claude Opus 5.6, is the same model. The page now says so.
- No theorem, proof or Lean statement changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0086-v2/research/OAMD-2026-0086))

- The short formula at the head of the page left out the condition that the six coefficients are not negative. Without it the formula is false. The theorem in the text and in Lean always had this condition.
- The convergence results for part of the parameters in Conjectures 14.1, 16.1 and 19.1 follow in about a dozen lines from two published theorems, one of Camouzis and Ladas and one of Janowski and Kulenović. The text now says so and shows how.
- The last section listed these three conjectures as open outside our ranges. That was too strong. Theorems in the source settle some of the rest, and the text now gives an example.
- The text and the page on the Lean file said more about seven of the eight equations than Lean checks. For these Lean checks that each solution has a positive limit. That it is the same limit for all solutions, and that it is stable, follows from the general theorem.
- The summary now says that the distance shrinks within two steps unless it is zero, and the subtitle speaks of positive solutions.
- A comment at the top of the Lean file still says that equation 11 is treated for all parameters. That is wrong: the theorem there needs A to be smaller than α, as the text and the Lean statement say.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0086-v1/research/OAMD-2026-0086))

- Version 1 was wrong about what is new. It called the proofs of three conjectures a candidate discovery, and a paper of 2016 the probable proof of two more. M. R. S. Kulenović and M. Mehuljić had proved all five in 2012. We had overlooked their paper, although a paper that we cite names it.
- The study is now called a note. The title, the summary, the text and the page on earlier work say that the five conjectures were settled before. This study gives another proof of them, with one distance for all.
- For part of the parameters in three more conjectures we still found no earlier proof.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0089](research/OAMD-2026-0089/): Numbers whose multiples have the same digit sums

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0089-v3/research/OAMD-2026-0089))

- The page on the reviews said about the review of the mathematics: “It asked for one clearer explanation in the worked example, which was changed.” That was wrong or not exact. It now says: “It found a wrong remark on the proof in the worked example, now corrected.”
- The page on the reviews said about the review of earlier work: “This session found that the case of a single digit sum was already known: it follows from a theorem of Dartyge and Tenenbaum (2005), which could also replace most of our proof for repeated digit sums.” The session of the independent proof had found this. The review of earlier work confirmed it in the paper itself. The page now says so.
- The page on AI systems said that two of the sessions that checked the study had written some of its text, but not which of them wrote what, and its last paragraph said that they had no part in the research. The page now names what each of the three sessions supplied, and the page on the reviews refers to it.
- The last paragraph of the page on AI systems no longer names the models of the reviews. It refers to the page on the reviews, which names them.
- No theorem, proof or Lean statement changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0089-v2/research/OAMD-2026-0089))

- Section 6 said that for m at least 2 this study adds a proof without exponential sums. That was misleading. A theorem of Dartyge and Tenenbaum can replace most of our proof, and their proof of it uses no exponential sums either. The text now names this theorem, in place of a corollary, and says that our proof is self-contained and uses a different construction.
- The text said only that Dartyge and Tenenbaum build on work of Solinas from 1989. By their account, Solinas had already proved a weaker form of their theorem, so the case m = 1 appears to go back at least to 1989. The text now says so. We know the paper of Solinas only through theirs.
- Section 5 now lists exactly what the test program computes. That 16111111111 is the least number that separates 9 and 18 for two repeated digit sums is a written argument, not a computation.
- The page on the AI systems said that one session prepared this edition. In fact two reviewing sessions had also written some of the text of the first version, and other sessions made the later corrections. The page now says so. No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0089-v1/research/OAMD-2026-0089))

- For 9n and 18n with two repeated digit sums, the study gave a first difference at n = 1111111074074 and called the least such n unknown. The least n is 16111111111. The text now says so and gives the short argument, and the test program checks both values there.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0090](research/OAMD-2026-0090/): The Kreiss constant of a 2×2 matrix and its largest transient growth

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0090-v3/research/OAMD-2026-0090))

- The page on the reviews said about the independent proof: “This session was given only the claims and proved them again in its own way, including the closed formula and the two statements that Lean does not check.” That was wrong or not exact. It now says: “This session was given only the claims and proved them again in its own way, including three that Lean does not check, one of them the closed formula.”
- The page on the reviews said about the independent proof: “It compared them with several hundred random matrices by computer.” That was wrong or not exact. It now says: “It tested three of them on 400 to 60,000 random matrices each.”
- The page on AI systems said that the sessions that checked the study had no part in the research. That was not exact: at least one of them supplied something that is now in the study. The page now says so.
- The page on AI systems called the models of the reviews closely related to the one that prepared the study. That said too little: some of the reviews ran on the same model. The page now refers to the page on the reviews, which names the models.
- No theorem, proof or Lean statement changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0090-v2/research/OAMD-2026-0090))

- The table of what Lean checks named the wrong statement for one direction of Step 0, from the norm bound to the inequality with the determinant. It now names the right one. The proof always used the right one.
- The text said that the test program recomputes the numbers in Section 3. It did not do so for the matrices A\_c. The program now computes them too, for five values of c, and agrees with the formula.
- The page on the AI systems said that one session prepared this edition. In fact other AI sessions supplied parts of the text before version 1 and corrected later versions, and the page now says so. No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0090-v1/research/OAMD-2026-0090))

- Version 1 did not say that two short arguments in Section 7 came from the AI session that reviewed the literature: the bound that follows from the theorem on powers, and the equality for one Möbius map. The page on AI systems now says so.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0091](research/OAMD-2026-0091/): The earth mover's correlation of a bivariate normal pair

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0091-v3/research/OAMD-2026-0091))

- The page on the reviews said about the review of earlier work: “It corrected the credit: a 2021 survey already names the value for equal variances, and the criterion behind the short argument for the exact range was used before for another distance.” That was wrong or not exact. It now says: “It corrected the credit: a 2021 survey names the value for equal variances and a correlation of at least 0 (probably a slip), and the criterion behind the short proof of the range was used before for another distance.”
- The page on AI systems named two short arguments that came from sessions checking the study, but its last paragraph said that these sessions had no part in the research. The page now names what each of them supplied, also the wording of passages on earlier work, and the page on the reviews refers to it.
- The page on AI systems called the models of the reviews closely related to the one that prepared the study. That said too little: some of the reviews ran on the same model. The page now refers to the page on the reviews, which names the models.
- No theorem, proof or Lean statement changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0091-v2/research/OAMD-2026-0091))

- The summary in the paper said that the conjectured formula is true exactly when the standard deviations differ enough. That is false for correlation 0, where the formula always holds, as Theorem 1 says. The paper and the short summary now say that this condition is for a correlation other than 0 and for the Manhattan distance.
- The text now also gives a short proof that the formula is right for correlation 1 and -1, for the Manhattan distance. Before, it only quoted a theorem of the source. The lists of what Lean does not check now name this case.
- The separate Lean file that states the results again now also contains the lower bound of Theorem 2 and the strict inequality for unequal standard deviations. Before, it only printed the axioms of these two, although the text said that the main theorems are stated again there.
- The page on the AI systems said that one session prepared this edition. That was true only of the first version, and the page now says so. The PDF now says at the end that this is AI-generated research without human or peer review. No theorem and no proof changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0091-v1/research/OAMD-2026-0091))

- The summary said that the measure is how much mass must move. It is the work of moving the mass, that is, mass times distance. The other pages had this right.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0092](research/OAMD-2026-0092/): Irreducible counterexamples to a conjecture on doubly stochastic matrices

**Version 5, 2026-12-26** ([files of version 4](https://github.com/oamd-org/research/tree/OAMD-2026-0092-v4/research/OAMD-2026-0092))

- The summary said “We give irreducible counterexamples in every order from four on, which is the least possible, with a proof in Lean.” This could suggest that Lean proves minimality. The summary now separates the Lean proof of existence in every order from four on from the written argument for minimality, which uses Theorem 3.7 of Mourad and Abbas for order three.
- Section 6 said “with all its claims” about Theorem 1. It now specifies that Lean checks the two families of counterexamples and the two printed matrices. The list of written proofs already included minimality.
- Section 7 said: “The link between projections with constant diagonal and spherical 2-designs is standard, also under the name "equal-norm tight frames".” That is false. The points of a spherical 2-design have sum zero, and the vectors of an equal-norm tight frame need not. The right name is balanced unit norm tight frames. The projection must also send the vector with all entries 1 to zero. The text and the page on earlier work now say so. Theorem 4 and its proof have both conditions and did not change.
- Credit was missing. The step that five points on a circle are unique, used for the cycle of five vertices in Theorem 3(b), and unions of rotated triangles, as in the example of the octahedron and the hexagon, are in a paper of Heineken, Morillas and Tarazaga from 2020. They take the classification on the circle from a paper of Hong from 1982. Section 7 and the page on earlier work now say this. That page had said “No earlier source found for the rest” about Theorem 3.
- The earlier answer to question (1), with the six-cycle, contradicts Theorem 2.14 in the preprint of Mourad and Abbas for blocks of size three. Our text did not mention this. Section 7 now does. It also says that the case of this theorem that we need is correct and has its own proof in Section 5.
- Section 7 said that “the definitions” are due to Mourad and Abbas. For graphs the notion is older. It now names the definition for matrices only. Section 1 said of the irreducible case “For odd n≥5 it was decided by He”. We know only the abstract of that paper, so the text now says that He announced it. It also says more clearly what the examples of Ma and Zhang leave undecided. Section 7 now also says that the argument of Step 5 occurs in two earlier texts, and gives a source for the fact that regular complete multipartite graphs are DS.
- A GPT-6.3 Astra session found the faults in Sections 1 and 7 when it checked the literature on 25 December 2026. The page on the AI systems now names the sessions that worked on this version and directs readers to the review record for the models used in each review. No theorem, proof or Lean file changed.

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0092-v3/research/OAMD-2026-0092))

- The page on the AI systems said, and the entry for version 3 says, that one session prepared the first version. That is not exact. The session that searched the literature had also written the sentences on the paper of Reams, in Sections 5 and 7 and on the page on earlier work, and the session that checked the mathematics had proposed a few short changes of wording. The page now says so.
- The page on the AI systems did not say that Theorem 1(b) was given to the blind check only after its first report, and that the last sentence of Theorem 4 and the six-cycle in Theorem 3(b) were not given to it. It now says so.
- Two expressions in earlier entries were unclear. In the entry for version 2, the starting matrix is the matrix C\_n of Section 1. In the entry for version 3, the list of open points is the list of limits in Section 8.
- No theorem, proof or Lean statement changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0092-v2/research/OAMD-2026-0092))

- The remark at the end of Section 4 and the list of open points speak of parameters for which Theorem 1(b) makes no statement. They named this range only for n at least 6. It also exists for n = 4, where it is the range of rho above 1 and up to 2. The text now says so, and it says that this study does not settle the range.
- The table of what Lean checks did not say that the two formal statements of Theorem 2 differ. The one in the main file is about the graph of the theorem. The one in the separate statement file says only that a graph with these properties exists. The table now says this.
- The page on the AI systems said that one session prepared this edition. That was true only of the first version, and the page now says so. No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0092-v1/research/OAMD-2026-0092))

- For t between 0 and 1/n, the matrix in Theorem 1(a) lies on the segment from the starting matrix to the matrix of He, and the same argument works for it. The text had listed this case next to the even orders without saying so. The credit is now given.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0095](research/OAMD-2026-0095/): An Ore-type condition allows too few edges for a Hamiltonian Berge cycle up to about 2r² vertices

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0095-v2/research/OAMD-2026-0095))

- The page on the reviews said about the review of the mathematics: “It contributed Theorem 3 (a) itself, and corrected six sentences, among them the one-line summary.” That was wrong or not exact. It now says: “It contributed Theorem 3 (a). The one-line summary it wrote lacked a condition and is corrected.”
- The page on the reviews also said of the review of the mathematics: “It found no error.” It found none in the theorems, the proofs or the Lean statements, but some sentences of the text were wrong or not exact. They were corrected before publication. The page now says so.
- The page on AI systems now also names the words that the review of the mathematics supplied, and the page on the reviews refers to it.
- The page on AI systems named Claude Opus 5.5 as a second model of the reviews. Our records show only Claude Opus 5.6, the model that also prepared the study. The page now refers to the page on the reviews, which names the models.
- The page on AI systems now says that all later versions contain corrections, not only those that it named.
- No theorem, proof or Lean statement changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0095-v1/research/OAMD-2026-0095))

- The one-line description spoke of an Ore-type condition and did not say that its additive constant must stay fixed while r grows. Read for any constant, it was false. It now speaks of Ore's condition for shadow degrees (numbers of neighbours), which is the case of the constant 0.
- The summary compared our examples only with a construction in the source of the question, which has about r²/2 vertices. Coverings of a known kind give about r², as Sections 2 and 9 already said. The summary now names them. Compared with these the gain is a factor of about 2, not 4.
- The definition of the largest number of vertices in Section 2 now says that r is at least 2. In Section 3 a sentence that did not follow from the one before is replaced by the count: ten points and seven blocks.
- The footer of the PDF did not name the study. It now gives the number and the version.
- The page on the use of AI now says that another AI session made these corrections.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0096](research/OAMD-2026-0096/): Which three-value critical points exist in degree six?

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0096-v1/research/OAMD-2026-0096))

- The page on AI systems said that the sessions that checked the study had no part in the research. That was not exact: two of them supplied something that is now in the study. The page now names what each of them supplied, and the page on the reviews refers to it.
- The page on what Lean checks said that the Lean proof uses limit statements. Where the proof in Section 5.3 takes a limit, Lean uses one explicit value instead. The page now says so.
- The report on the search now says that one phrase was not searched to the end in one large collection.
- The page on AI systems named Claude Opus 5.5 as a second model of the reviews. Our records show only Claude Opus 5.6, the model that also prepared the study. The page now refers to the page on the reviews, which names the models.
- The page on AI systems now says that later versions contain corrections by other AI sessions.
- No theorem, proof or Lean statement changed.

### [OAMD-2026-0097](research/OAMD-2026-0097/): One trust-region step and one line search on a polytope: explicit two-sided bounds for the worst case

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0097-v3/research/OAMD-2026-0097))

- Section 8 and the page on the Lean proof list what Lean does not check. Both lists left out two statements of Section 1: that the centre is unique, and that the matrix H is positive definite. For these there is only the short argument in the text. The lists now name them. The Lean theorems hold for every centre and do not need them.
- The entry for version 3 did not name one change. Section 10 had said that we have no proof that Theorem 1 is never sharp. Since version 3 it says only that this text has no proof.
- The page on the AI systems named two models for the review sessions. The three review sessions that the page describes ran on Claude Opus 5.6, the same model that prepared this study. The page now says so.
- The same page said that the review sessions had no part in the research. There are exceptions: the session that checked the proofs supplied the present argument for the remark on redundant inequalities, and the session that searched the literature wrote the comparison with an older guarantee for polytopes in Sections 9 and 10. The page now names both there.
- No theorem, proof or Lean file changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0097-v2/research/OAMD-2026-0097))

- Section 6 gave 0.301335 as the smallest quality that a numerical search found on a triangle. That search had stopped too early. A better one, now in the test program, reaches 0.301326 (rounded), and a second program with another method gives the same number. The sentence now gives this number. It is still not a proof that no smaller value occurs. No theorem depends on it.
- The summary now says that the lower bound holds for three or more inequalities, as Theorem 1 does.
- The text now says why the matrix in the method is positive definite, so that the region of step 2 is an ellipsoid. It used this without saying so.
- The page on the AI systems now says that later versions contain corrections by other AI sessions. No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0097-v1/research/OAMD-2026-0097))

- The text said that the exact guarantee is not known for any number of inequalities. For two inequalities it is known, and it is 1. The sentence now starts at three.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0098](research/OAMD-2026-0098/): Alpha-convex functions with a gap: when every expression occurs

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0098-v3/research/OAMD-2026-0098))

- The page on the reviews said about the sessions that examined the study: “None of them wrote it.” That was wrong or not exact. It now says: “None of them wrote it, but each of them supplied something that is in the text. The session that reviewed earlier work supplied the description for α = −1, the direct argument for it and several passages on earlier work. The session that reviewed the mathematics supplied the example with |F′(0)| ≈ 0.541 and the statement on symmetric functions. The session that proved the claims without seeing our proof supplied the averaging argument for α = −1/n. The last two both proposed the sentence on α = −2/(p+1).”
- The page on the reviews said about the independent proof: “The remark on a second problem in the same paper was not in its list.” That was wrong or not exact. It now says: “Some smaller parts of the text were not in its list, among them the description for α = −1 and the remark on a second problem in the same paper.”
- The page on AI systems named only a part of what the sessions that checked the study had supplied, and its last paragraph said that they had no part in the research. The page now names what each of the three sessions supplied, and the page on the reviews refers to it.
- The page on AI systems named Claude Opus 5.5 as a second model of the reviews. Our records show only Claude Opus 5.6, the model that also prepared the study. The page now refers to the page on the reviews, which names the models.
- The page on AI systems said that only the corrections of version 3 came from another AI session. Those of version 2 did too. The page now says this of all later versions.
- No theorem, proof or Lean statement changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0098-v2/research/OAMD-2026-0098))

- The summary of the text said that a small first coefficient is enough when the gap is one step too short. This was false for α = −1 and p = 1, where the coefficient must be 0. The summary now states the condition α < −2/(p+1), as Theorem B always did.
- A credit was missing. On page 1367 of the paper of 2018 Kazantsev proves that (1+z²)/(1−z²) does not occur for −1 < α < 0. This is part (c) of Theorem B for p = 1, and one direction of Theorem A for p = 2. The section on prior work and the page on earlier work now say so. The maximum in Theorem B (a) is contained in our study OAMD-2026-0027 for functions with the same gap, for every p. Both sections now say so.
- The section on prior work named only Lemma 2.4 of Ali, Nagpal and Ravichandran as the source of Lemma 2. For a first coefficient equal to 0 their Lemma 2.1 is needed. Both are named now.
- The second derivation for α ≤ −2/p, in the section on prior work, needs the condition h'(0) = 1. The text now states it.
- The page on the use of AI now says that another AI session made these corrections.
- No theorem, no step of the main proofs and no Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0098-v1/research/OAMD-2026-0098))

- For p = 2, Theorem B (a) follows at once from Proposition 1 and a formula in the paper of Kazantsev that the study already cites. The text now says so.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0099](research/OAMD-2026-0099/): One of two facilities: every strategyproof random rule sometimes loses at least a tenth

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0099-v3/research/OAMD-2026-0099))

- The page on the reviews said about the review of earlier work: “This session found no earlier proof of 10/9, or of any bound above 24/23, for public wishes.” That was wrong or not exact. It now says: “This session found no earlier published proof of 10/9, or of any bound above 24/23, for all randomized strategyproof rules with public wishes in the two models of this study.”
- The page on AI systems named only a part of what the sessions that checked the study had supplied, and its last paragraph said that they had no part in the research. The page now also names two short arguments in Section 3 and the wording of several sentences, among them the one-line summary, and the page on the reviews refers to it.
- The page on AI systems said that every change is listed in this record. That was not exact, because the change that added that sentence was not listed. The page now says that the corrections are listed.
- The page on AI systems named Claude Opus 5.5 as a second model of the reviews. Our records show only Claude Opus 5.6, the model that also prepared the study. The page now refers to the page on the reviews, which names the models.
- No theorem, proof or Lean statement changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0099-v2/research/OAMD-2026-0099))

- The program behind the number 1.1115 in Section 8 treats two agents who want the same facility as interchangeable. The explanation at its top did not say why this is allowed. It now does: one may average the rule over the exchange of such agents. The program, its result and the number are unchanged.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0099-v1/research/OAMD-2026-0099))

- The earlier lower bound 24/23 was dated 2025. It already stands in the abstract of a conference paper by Fang and Liu of 2024, which the study did not name. The year is corrected and the paper is credited.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0100](research/OAMD-2026-0100/): When does adding universal vertices repair a triangle-density bound?

**Version 4, 2026-12-25** ([files of version 3](https://github.com/oamd-org/research/tree/OAMD-2026-0100-v3/research/OAMD-2026-0100))

- The page on the reviews said about the review of earlier work: “This session found no earlier statement of the theorem on gaps, of the boundary case with b > 0, or of the two examples.” That was wrong or not exact. It now says: “This session found no earlier statement of the theorem on gaps, the full answer in the boundary case or the examples.”
- The text had the same fault in two places: it called the whole case 4m = h² with b > 0 new. OAMD-2026-0004 had settled some of these graphs, as the text also says. In both places it now claims only the full answer in the case 4m = h².
- The page on the reviews said about the review of the mathematics: “This session first proved the claims itself, then checked every step of the text and restated the theorems in Lean in its own words; they follow from the study's theorems.” It had a proof of its own only for the theorem on gaps, starting from an idea in the test program, and its restatement in Lean covers Theorems 1 to 3, not the two examples. The page now says so.
- The page on AI systems said that the sessions that checked the study had no part in the research, and named only advice from them. Two of them also wrote sentences that are in the study. The page now names what each of them supplied, and the page on the reviews refers to it.
- The page on AI systems named Claude Opus 5.5 as a second model of the reviews. Our records show only Claude Opus 5.6, the model that also prepared the study. The page now refers to the page on the reviews, which names the models.
- No theorem, proof or Lean statement changed.

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0100-v2/research/OAMD-2026-0100))

- The text said that the test program checks Step 3 on many values. The program tested only the order of the three numbers in that step. It now also tests that the other four numbers in that step have no valley, and the text says exactly what is tested.
- The text said that the separate Lean file states Theorems 1 to 4 again. For the first graph of Theorem 4 it states only that the set is empty. The equality in the same sentence of the theorem follows from the counts in the main Lean file. The text now says so.
- The text now also says which cases the random graphs in the test did not reach.
- The page on the AI systems said that one session prepared this study. That was true only of the first version, and the page now says so. No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0100-v1/research/OAMD-2026-0100))

- The section on earlier work said that study OAMD-2026-0004 had settled the equality case only for one kind of graph. Part 1 of its Theorem 2 also settles the graphs that satisfy the bound themselves. The text now says so.
- The footer of the PDF now has the number of the study.
- No theorem, proof or Lean file changed.
