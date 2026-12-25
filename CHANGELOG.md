# Change log

First public release: 25 December 2026. There are 83 studies. 73 of them have been corrected since, in 122 new versions. A corrected
study keeps its number and address. The files of each earlier version stay under their tag. The [corrections page](https://oamd-org.github.io/corrections.html) shows the same list.

## Known problems, not corrected yet

We found these after publication. No theorem or proof is affected.

- **[OAMD-2026-0001](research/OAMD-2026-0001/), version 1.** The short summary leaves out two conditions: the energies are quadratic, and repeating a map must also halve the energy. Without them the stated rate is not the right one. The theorems state both conditions.
- **[OAMD-2026-0008](research/OAMD-2026-0008/), version 1.** The worked example says that no weight can be increased. This holds only while the other weight is kept, as the theorem says.
- **[OAMD-2026-0009](research/OAMD-2026-0009/), version 3.** The short summary and the introduction do not say that a burst may run past the last reading and continue with the first. The theorem counts readings in this cyclic way. Without it the stated value is false, for example for 5 readings and bursts of 3.
- **[OAMD-2026-0011](research/OAMD-2026-0011/), version 4.** The subtitle of the PDF leaves out the condition that the whole past is known. Without it a factor of two can be needed, as the example in Section 1 shows.
- **[OAMD-2026-0013](research/OAMD-2026-0013/), version 4.** The short summary does not say that staying in the same mode must also halve the energy. The theorem states it. Without it the largest growth is always 1.
- **[OAMD-2026-0014](research/OAMD-2026-0014/), version 3.** Section 2 says that all statements hold in every real inner product space with a minimiser. In spaces that are not complete one must also assume that the function has a gradient at every point. For Rⁿ nothing changes.
- **[OAMD-2026-0015](research/OAMD-2026-0015/), version 4.** The last paragraph of Section 8 leaves out a condition when it quotes a weaker bound of Fløystad and Holmsen: as printed, without "C₄-free", the sentence is false. We have not yet compared the repair with the source. No theorem of the study uses it.
- **[OAMD-2026-0017](research/OAMD-2026-0017/), version 5.** Section 7 suggests that Lean states the bound 4 for the quotients. The Lean statement only says that they are bounded; the number 4 is in its proof.
- **[OAMD-2026-0018](research/OAMD-2026-0018/), version 4.** The summary in the paper leaves out γ ≥ 2. For γ = 1 the stated maximum is false: a star has n − 1 edges. Theorem 2 and the Lean statement have the condition.
- **[OAMD-2026-0019](research/OAMD-2026-0019/), version 3.** The summary leaves out that a host needs at least one edge, and two items in Section 11 leave out the words “disconnected” and “connected”. Without them the sentences are false. The theorem and its lemmas have the conditions.
- **[OAMD-2026-0021](research/OAMD-2026-0021/), version 4.** The PDF does not say that no human has reviewed the study. This page does, and it holds for the PDF too.
- **[OAMD-2026-0021](research/OAMD-2026-0021/), version 4.** Section 9 says that we do not know the answer to a question that OAMD-2026-0061 settles in part. Section 3 says "roughly 150 steps"; the number is 174.
- **[OAMD-2026-0022](research/OAMD-2026-0022/), version 3.** The last sentence of Section 4 compares with the slowest fair family. It holds only if a suitable block design exists.
- **[OAMD-2026-0025](research/OAMD-2026-0025/), version 3.** The PDF does not say that no human has reviewed the study. This page does, and it holds for the PDF too.
- **[OAMD-2026-0030](research/OAMD-2026-0030/), version 2.** Section 4 says that inequality (1) lists the next M letters of the word. It lists them in reverse order: the last letter is used first. For M ≤ 1 there is no difference, and no proof uses the remark.
- **[OAMD-2026-0035](research/OAMD-2026-0035/), version 1.** The headline formula leaves out that every edge has at most three vertices. Without this it is false for n ≥ 10. The theorems state it.
- **[OAMD-2026-0037](research/OAMD-2026-0037/), version 4.** The PDF does not say that no human has reviewed the study. This page does, and it holds for the PDF too.
- **[OAMD-2026-0037](research/OAMD-2026-0037/), version 4.** The summary leaves out n ≥ 2. For n = 1 the characterisation is true for every q. The theorem has the condition.
- **[OAMD-2026-0039](research/OAMD-2026-0039/), version 3.** The PDF does not say that no human has reviewed the study. This page does, and it holds for the PDF too.
- **[OAMD-2026-0042](research/OAMD-2026-0042/), version 2.** Section 2 calls c the best coefficient for sums. This is proved only for one coefficient that has to work for sums of every number of matrices of every size.
- **[OAMD-2026-0043](research/OAMD-2026-0043/), version 3.** The short summary and Section 1 do not say that a burst may run past the last reading and continue with the first. The theorem counts readings in this cyclic way. Without it the statement is false, for example for 7 readings in the plane and bursts of 3.
- **[OAMD-2026-0045](research/OAMD-2026-0045/), version 2.** The remark on the dimension holds for 2 ≤ m ≤ 15; the text leaves out this range.
- **[OAMD-2026-0055](research/OAMD-2026-0055/), version 2.** The study quotes the lower bound 24/23 from a paper of Fang, Fang, Liu and Li. The journal published a correction to that paper in April 2026 (doi:10.1007/s10458-026-09746-8). We could not open it, so the number may have changed. The theorems of the study do not use it. For the same model, our later study OAMD-2026-0099 proves the larger lower bound 10/9.
- **[OAMD-2026-0061](research/OAMD-2026-0061/), version 2.** Section 1 quotes a sentence of OAMD-2026-0021 that the present version of that study no longer contains.
- **[OAMD-2026-0065](research/OAMD-2026-0065/), version 2.** The PDF does not say that no human has reviewed the study. This page does, and it holds for the PDF too.
- **[OAMD-2026-0076](research/OAMD-2026-0076/), version 2.** Section 10 leaves out n ≤ ℓ from the range it quotes from OAMD-2026-0024. Without it the sentence is false. The theorems are not affected.
- **[OAMD-2026-0077](research/OAMD-2026-0077/), version 2.** The PDF does not say that no human has reviewed the study. This page does, and it holds for the PDF too.
- **[OAMD-2026-0080](research/OAMD-2026-0080/), version 3.** The summary says that the study proves the missing direction. For some generating functions that direction already followed from known results. The study says so in its text, but not in the summary.
- **[OAMD-2026-0082](research/OAMD-2026-0082/), version 2.** The first sentence of the study's short summary leaves out the normalisation f(0) = 0, f′(0) = 1. Without it the sentence is false: f(z) = 2z is a counterexample. The theorem itself states the condition.
- **[OAMD-2026-0091](research/OAMD-2026-0091/), version 2.** The summary says that the formula is true exactly when the two standard deviations differ enough. This is meant for a correlation other than 0. For correlation 0 the formula is always true, as Theorem 1 says.
- **[OAMD-2026-0097](research/OAMD-2026-0097/), version 2.** Section 6 gives 0.301335 as the smallest quality found on a triangle. A better search finds 0.301326. The theorem is not affected.

## Corrected without a new version

- **25 December 2026, `verification/README.md` in the studies published before that correction.** It said that a successful check prints nothing. Most
  studies print a list of axioms, so a reader could think that the check had failed. It also said that warnings never matter, but Lean only
  warns about an unfinished proof. No theorem, proof or paper changed. The version 1 tags keep the old text.

## New versions

### [OAMD-2026-0002](research/OAMD-2026-0002/): The sharp second Hankel bound for nonpositive alpha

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

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0003-v1/research/OAMD-2026-0003))

- We added a missing reference. For ordinary graphs, the crossing argument used in one half of our split test is older than the source we credited: Zsolt Tuza published it in 1989.
- The one-line description left out two conditions of the theorem: all edges have the same size, which is at least four, and the host has at least one edge.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0004](research/OAMD-2026-0004/): Adding universal vertices preserves a triangle-density bound

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0004-v1/research/OAMD-2026-0004))

- Several sentences about the paper of Fløystad and Holmsen left out a condition. Their Theorem 2 and Proposition 19 are for graphs without an induced four-cycle. The text now says so.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0005](research/OAMD-2026-0005/): A sharp residue bound for three-value critical points in degree six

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

### [OAMD-2026-0009](research/OAMD-2026-0009/): Equal-power planar frames under burst erasures

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0009-v2/research/OAMD-2026-0009))

- The summary, the one-line text and the introduction did not say that the receiver gives all readings the same weight. With fixed but different weights, five readings can do better than the stated optimum. The condition was always part of the theorem, and these texts now say it too.
- Two sentences spoke of the best mean value. This is right for the root mean square of the sums, not for their ordinary mean. The text now says so.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0009-v1/research/OAMD-2026-0009))

- The formula at the top of the page left out the range of r, which is 1 ≤ r ≤ n/2. Without it the congruence has further solutions, and some of them give a wrong value. The theorem always had the range.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0010](research/OAMD-2026-0010/): A counterexample to a conjecture on tight saturated hypergraphs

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

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0014-v2/research/OAMD-2026-0014))

- The study called its theorems a candidate discovery. They follow in about a page from known results, the equality relations of the source and a theorem of J. C. Wells of 1973. We found no one who had said so. The study is now called a note, and Section 10 shows the way from these results to the theorems.
- A paper on the step size of Polyak was described wrongly. Its examples show that the order of the known guarantee cannot be improved, not that the guarantee is reached.
- The statement on the AI systems named one model for the checks of all studies. It now names the model for the checks of this study only.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0014-v1/research/OAMD-2026-0014))

- The text said that a theorem in the thesis of Adrien Taylor gives formulas for the lowest and the highest function with given data. The theorem describes them as solutions of small optimisation problems. The credit is now exact.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0015](research/OAMD-2026-0015/): Many triangles, small cliques, no induced four-cycle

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

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0019-v2/research/OAMD-2026-0019))

- The conditions on the degrees that imply our lower bound were credited to Guo, Wang, Cai and Li. That paper quotes them from an earlier one by Liu, Meng and Tian. The text now names Liu, Meng and Tian first. We did not open their paper.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0019-v1/research/OAMD-2026-0019))

- The page on the use of AI said that all reviews ran on Claude Opus 5.6. The session that proved the claims again without seeing our proof ran on Claude Opus 5.5. The page now says so.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0021](research/OAMD-2026-0021/): Polyak's heavy ball fails from rest in one dimension from 9 + 4√5 on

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

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0022-v2/research/OAMD-2026-0022))

- The text said that the question stays open where no Steiner system exists. For the exact maximum this is right, but Theorem 4.1 of the paper [6] already gives the largest expected value approximately in many of these cases, when the number of coupons is large. The text now says so.
- The list of what [6] proves beyond our theorem now also names its results on the fastest schemes and one more small case.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0022-v1/research/OAMD-2026-0022))

- The page on Lean said that we compared the formal statements with the text or the source "by hand". A reader could think that a person did this. AI systems did it by reading both, and the page now says so.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0023](research/OAMD-2026-0023/): A conjectured Schwarzian norm fails: by known theorems for n ≤ 3, and by a Lean-checked proof for n ≥ 4

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0023-v2/research/OAMD-2026-0023))

- Section 9 and the page on earlier work said that the functions of Section 4 with α = 1 are the maps onto parallel strips, and the only convex functions with the value 2 at a point of the disc. Both statements are true only up to rotation. The text now says so.
- The inequality for the coefficients of convex functions that the upper bound uses is now credited to Hummel, with a shorter proof by Trimble, as in the paper of Chuaqui, Duren and Osgood.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0023-v1/research/OAMD-2026-0023))

- The page on Lean said that we compared the formal statements with the text or the source "by hand". A reader could think that a person did this. AI systems did it by reading both, and the page now says so.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0024](research/OAMD-2026-0024/): The zero forcing number of every power of a rectangular grid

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

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0025-v2/research/OAMD-2026-0025))

- The text said that the study of large multiplicities for this matrix begins, as far as we know, with a paper of 2024. An earlier paper by J. Wang, X. Lei, M. Lu, S. Sorgun and H. Küçük, on arXiv since 2021, already has such a result. The text now names it.
- That paper also gives the multiplicity of the eigenvalue 0 for paths, which Section 5 uses as an example. The credit was missing.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0025-v1/research/OAMD-2026-0025))

- The page on Lean said that we compared the formal statements with the text or the source "by hand". A reader could think that a person did this. AI systems did it by reading both, and the page now says so.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0026](research/OAMD-2026-0026/): Four random points and three moments

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0026-v1/research/OAMD-2026-0026))

- The page on Lean said that we compared the formal statements with the text or the source "by hand". A reader could think that a person did this. AI systems did it by reading both, and the page now says so.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0027](research/OAMD-2026-0027/): The first free coefficient of alpha-convex functions for nonpositive alpha

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0027-v2/research/OAMD-2026-0027))

- This note uses a statement of OAMD-2026-0002 on which expressions occur for alpha < -2. The text credited it to that study alone. It is a short consequence of a classical theorem of Marx and Strohhäcker, and the text now says so.
- The statement on the AI systems named one model for the checks of all studies. It now names the model for the checks of this study only.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0027-v1/research/OAMD-2026-0027))

- Two sentences used "he" for the author of a cited paper, whose pronouns we do not know. They now use the name or speak of the paper.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0028](research/OAMD-2026-0028/): Frobenius monoid algebras whose character sets are not ideals

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0028-v2/research/OAMD-2026-0028))

- The one-line summary said "every finite group". The statement about characters is empty for a group that has only the constant character. The summary now says "with nontrivial characters". Theorem 1 is stated for every finite group, but its part (c) says nothing about a group without such characters.
- The section on credit now says that the use of a cyclic group in Theorem 2, moving a unit past an element as a power of the generator, is already in the source.
- The statement on the AI systems named one model for the checks of all studies. It now names the model for the checks of this study only.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0028-v1/research/OAMD-2026-0028))

- The page on Lean said that we compared the formal statements with the text or the source "by hand". A reader could think that a person did this. AI systems did it by reading both, and the page now says so.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0029](research/OAMD-2026-0029/): When are the bounds for alpha-convex functions of negative order sharp?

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

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0030-v1/research/OAMD-2026-0030))

- The section on credit said that the certificates come from the paper that asks the question. They are older. That paper itself names a paper of Lee and Khargonekar (2009), one of Lee and Dullerud (2006) and one of Daafouz and Bernussou (2001), and the section now says so.
- One step of the proof of Theorem 3(b), that only parallelograms have the largest distance from an ellipse, is a classical theorem of John (1936) and Behrend (1937). The text had no credit for it. It has one now, with a new reference [8].
- The statement on the AI systems named one model for the checks of all studies. It now names the model for the checks of this study only.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0031](research/OAMD-2026-0031/): An exact gain curve for a switched linear system, and a gain jump in the plane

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

### [OAMD-2026-0037](research/OAMD-2026-0037/): When are the largest p-singular families of GL(n,q) Sylow translates?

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

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0038-v1/research/OAMD-2026-0038))

- Version 1 claimed too much. The main theorem (Theorem 2) follows in a few lines from published results. The text now gives this derivation and says what is left: the inequality for four mixed states (Theorem 3), and the triangle for states with one common eigenbasis. The study is now called a note.
- The abstract of a Zenodo record of Zixuan He of 30 November 2026 announced the test on cycles for pure states (Corollary 4). We had missed it and now credit it.
- A third paper is now named that describes the values of incoherent states differently from Theorem 1.
- The statement on the AI systems named one model for the checks of all studies. It now names the model for the checks of this study only.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0039](research/OAMD-2026-0039/): The best randomized voting rule for the median voter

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

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0042-v1/research/OAMD-2026-0042))

- For p = 2, Section 10 gave only a numerical estimate. Another study of this collection, OAMD-2026-0053, determines the best coefficient, and the section now says so.
- The statement on the AI systems named one model for the checks of all studies. It now names the model for the checks of this study only.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0043](research/OAMD-2026-0043/): The price of equal strength under burst erasures

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0043-v2/research/OAMD-2026-0043))

- Section 12 suggested that the harmonic frame may be the best one for d = 3 and one extra reading. For bursts of length 2 this can fail. The unit vectors, repeated three times, have worst error 1/3 for nine readings, and the harmonic frame has about 0.431. The text now says so.
- The exact order of the extra damage holds for fixed d and k. This condition was missing in one sentence.
- The section on Lean now says that the optimum for d = 2 is checked in the files of an earlier study and not here.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0043-v1/research/OAMD-2026-0043))

- The page on the use of AI said that all reviews ran on Claude Opus 5.6. The first of the two sessions that tried to prove the claims again without seeing our proof ran almost entirely on Claude Opus 5.5. The page now says so.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0045](research/OAMD-2026-0045/): A trust-region step with one line search: the exact guarantee for 3 to 15 convex quadratic constraints, and a lower bound beyond

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0045-v1/research/OAMD-2026-0045))

- The credit to Zhonghan Wang for two constraints was too small. The preprint also writes the exact constant with a root of an explicit polynomial. This study proves no such form. The text now says so.
- In Section 5, Step 1, the text spoke of a list of inequalities without saying where it is. It now names the place in the Lean file.
- The sentence on dimension one did not cover the case in which the first step does not move. It now does.
- No theorem and no Lean file changed. The argument of the proof is the same.

### [OAMD-2026-0047](research/OAMD-2026-0047/): Cycles and short paths minimise the variance of the random resolving time

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0047-v1/research/OAMD-2026-0047))

- Version 1 claimed too much. It called the statement that many pairs of vertices fail to resolve the graph its main step. For 11 or more vertices this follows in a few lines from an argument that D. Garijo, A. González and A. Márquez published in 2013, in a paper that this study already cited for something else. The same argument is enough for the answer in the vertex version for every even order from 6 on.
- Section 6 now gives this shorter proof, in writing only. The summary, Sections 2, 8 and 12 and the page on earlier work say what is known.
- The study is now called a note and no longer a candidate discovery. We still found no earlier statement of the answer itself.
- Section 10 said that the edge version first has other graphs with the largest variance for five vertices. This happens already for four vertices. The text now says so.
- Section 10 now says how the two bounds on the random time give the variance bound. A reader who inserts them in the usual formula gets too little.
- No theorem and no Lean file changed. The longer proof is still there.

### [OAMD-2026-0048](research/OAMD-2026-0048/): When is the Maclaurin inequality on the faces of a simplex an equality?

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0048-v2/research/OAMD-2026-0048))

- The page on the use of AI said that we had no report of a blind check of Theorem C. There was one: the session that did not see our proofs confirmed Theorem C as well.
- The text did not say that Hölder's inequality, which the source uses, gives a slightly stronger loss term than our step with Bernoulli's inequality. Section 10 now states it, with a written proof only.
- The source leaves the equality cases open in a numbered remark, Remark 7. We called it an unlabelled remark, which was unclear.
- The statement on the AI systems named one model for the checks of all studies. It now names the model for the checks of this study only.
- No theorem and no Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0048-v1/research/OAMD-2026-0048))

- The text called the equality cases "new" for faces larger than single corners, although this study claims no discovery and the result also follows from published inequalities. It now says only what this study adds.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0050](research/OAMD-2026-0050/): The best constant in an integral stability test with several delays

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0050-v2/research/OAMD-2026-0050))

- The definition of the decay in Section 1 now says that solutions start at a time zero or later. The conditions of Theorem 1 only speak about these times, and without these words the first part of the theorem would not be true.
- Section 5 now says what happens at the times at which all coefficients are zero.
- The argument of the proof is the same, and no Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0050-v1/research/OAMD-2026-0050))

- A remark in Section 8 said that the coefficients jump in the example on the border. For an equation with one term it is the delay that jumps. The remark now covers both cases.
- A proof step is now explained more precisely. Section 6 used a formula for a solution without saying why it holds.
- No theorem and no Lean file changed. The argument of the proof is the same.

### [OAMD-2026-0052](research/OAMD-2026-0052/): The zero forcing number of every power of a cylinder

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0052-v2/research/OAMD-2026-0052))

- The study credited the value for powers of cycles to a paper of 2026. G. J. Chang and J. C.-H. Lin had proved it earlier, in a paper dated 2014, together with the largest kernel dimension of real symmetric matrices. The text, the page on earlier work and the references now say so.
- The counting bound in Section 8 is a known bound, by way of the pathwidth of a graph. The text now names the sources.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0052-v1/research/OAMD-2026-0052))

- The summary said that Abiad, Flagg, Ghasemi Nezhad and Zeijlemaker started the subject. Zero forcing is older. Their paper began the systematic study for powers of graphs, as Section 8 always said.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0053](research/OAMD-2026-0053/): The best block coefficient for the quadratic mean of a sectorial matrix

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0053-v1/research/OAMD-2026-0053))

- The page on earlier work could be read as if the best constant were known for sums of a fixed number of matrices. It is known only for all finite sums together. For a fixed number it is open.
- Section 1 now says where a full proof stands that an earlier coefficient is valid for every p.
- The statement on the AI systems named one model for the checks of all studies. It now names the model for the checks of this study only.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0054](research/OAMD-2026-0054/): Power metrics keep the Cauchy–Schwarz quadruple inequality

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0054-v2/research/OAMD-2026-0054))

- The study said that for four points without Ptolemy's inequality Theorem 1 does not follow from the paper of Schötz of September 2026. For exponents a up to about 0.8548 it does, by a short argument that is now given. The new part for powers is the range from there to 1.
- The case of CAT(0) spaces is now also credited to classical theorems of Gromov and Schoenberg.
- The statement on the AI systems named one model for the checks of all studies. It now names the model for the checks of this study only, and it says which sessions found the new argument.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0054-v1/research/OAMD-2026-0054))

- Two sentences called this study a "note". On this site a note claims no discovery, but this study is a candidate discovery. They now say "study".
- No theorem, proof or Lean file changed.

### [OAMD-2026-0055](research/OAMD-2026-0055/): Drawing one resident at random: the exact loss when only one of two facilities can be built

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0055-v1/research/OAMD-2026-0055))

- The text said that for the best strategyproof rule of any kind only the upper bound 3/2 is known. That was wrong. A lower bound of 24/23 is in a paper that this study cites, by Fang, Fang, Liu and Li. The text and the page on earlier work now say so.
- Version 1 presented it as new that some strategyproof rule has ratio 3/2 in the general setting, where 2 was known. This already follows in a few lines from Theorem 5.6 of the source, for a slightly different rule. Section 2 now says so and gives the argument. The conjecture about the proportional rule and the formula for a fixed probability do not follow in this way.
- The page on Lean now says who compared the formal definitions with the source: AI systems, and no human.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0056](research/OAMD-2026-0056/): Sharp constants for an operator Wielandt inequality, with a golden-ratio threshold

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0056-v1/research/OAMD-2026-0056))

- The section on limits said that we do not study how the constants change when the sizes are prescribed. The examples of the study already show that they do not change, apart from the case in which the product is a number. The section now says this, with the reason.
- The short texts left out the condition that the two isometries have orthogonal ranges. It is in Theorem 1, and the short texts now have it too.
- The statement on the AI systems named one model for the checks of all studies. It now names the model for the checks of this study only, and it says that a review session supplied the remark on sizes.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0058](research/OAMD-2026-0058/): Further cases of the Hao–Wang–Zhang conjecture, from n = 60 on: a Davenport bound for Erdős–Burgess constants

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0058-v1/research/OAMD-2026-0058))

- The lower bound was credited only to the papers on the integers modulo n and on general rings. For quotient rings of polynomial rings H. Wang, J. Hao and L. Zhang proved it in a paper of 2019, where they also stated the analogous conjecture. The text, the page on earlier work and the references now say so.
- The page on earlier work said that no other paper has a case of the conjecture with three distinct primes. That was wrong: the case of squarefree n was known, for example n = 105. It also named the wrong authors for one paper. Both are corrected.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0061](research/OAMD-2026-0061/): Polyak's heavy ball in one dimension can fail from every distant start at rest

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0061-v1/research/OAMD-2026-0061))

- Section 4 said that Step 2 is the only place where the threshold enters. Step 5 uses a consequence of it, q > 3/5. The text now says so.
- The summary could be read as if one function fails for every distance at once. The function depends on the distance, and the summary now says so.
- The map with two parabolas is, after a change of scale, one of a family that Lagarias and Rains studied for its own sake. The section on credit now names them, as reference [13]. Once the slopes are chosen, their Theorem 2.4 already gives the unbounded runs, so the statement for every start in Theorem 2 is no longer listed as possibly new.
- The statement on the AI systems named one model for the checks of all studies. It now names the model for the checks of this study only.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0062](research/OAMD-2026-0062/): General linear methods of order two: the SSP coefficient is at most twice the number of stages

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0062-v1/research/OAMD-2026-0062))

- Version 1 claimed too much. The bound already follows in about ten lines from a theorem on random waiting times that D. Aldous and L. Shepp proved in 1987, applied to many steps of the method at once. We had not seen this. Section 8 now gives the argument, in writing only.
- The study is now called a note and no longer a candidate discovery. Its own part is a direct proof that uses neither this theorem nor the theorem on Runge–Kutta methods, and the Lean version of that proof.
- Section 9 called the best bound for order three unknown. If the number of old values is free, order three allows no bound below 2s. The text now gives an explicit family of methods that shows this. It agrees with a table in the thesis of D. Ketcheson.
- Two credits are more exact now: for the earlier bound for multistep methods, and for the remark that the stability function alone cannot give a proof.
- No theorem and no Lean file changed. The direct proof is the same.

### [OAMD-2026-0063](research/OAMD-2026-0063/): Small cliques, no induced four-cycle: a better bound for triangles

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0063-v1/research/OAMD-2026-0063))

- Section 5 said that we do not know whether graphs of a certain kind exist. As worded this was wrong, because complete graphs are of that kind. The open case is the one in which the clique number is small compared with the number of vertices, and the text now says so.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0064](research/OAMD-2026-0064/): The exact variance factor for tangent copies of a reversible Markov chain

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0064-v1/research/OAMD-2026-0064))

- The first comment in the Lean file Audit.lean said that its statements use no definition of this study except in the last section. The first two theorems do use them. The comment now says so. No Lean statement and no Lean proof changed.
- The equation for the number x₃ in Section 9 is stated in the text only and is not checked by Lean. The two lists of what Lean does not check left this out, and now name it.
- No theorem and no proof changed.

### [OAMD-2026-0065](research/OAMD-2026-0065/): The median voter and an even number of candidates

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0065-v1/research/OAMD-2026-0065))

- Section 1 said that a few extreme voters cannot change the median distance much. That is wrong. One voter who moves far away can change it a lot. True is that it does not matter how far away the voters beyond the median are.
- The text credited the definitions, among them the median cost, to the paper that asks the question. That paper itself credits them to Anshelevich, Bhardwaj, Elkind, Postl and Skowron. The text now does the same.
- The summary credited the case of an odd number of candidates to our earlier study alone. The lower bound is from the preprint that asks the question. The summary now says so.
- Section 11 said that Frank and Lederer reduce the best rule to a game. They describe the best rule as the one that makes the largest expected path length as small as possible, and they do not call this a game. The text now says so.
- The text called our tournament with a shadow candidate a new step. The paper that asks the question already has this tournament, with our median distances for the case that the shadow is best. Section 11 and the page on earlier work now say so.
- Section 11 and the page on earlier work now also name a bound of the same paper for rules that see only who wins each duel. It covers the numbers of candidates that are powers of 3. Section 9 has such a bound for other numbers.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0066](research/OAMD-2026-0066/): The lower circular von Neumann–Jordan constant of complex ℓ₁ⁿ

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

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0067-v2/research/OAMD-2026-0067))

- The title now says that the icosahedral answer in space is for six vectors. The theorem always said so.
- The text on polygons left out eight vectors in the plane without saying so. It now says that this case is known, according to the source.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0067-v1/research/OAMD-2026-0067))

- Section 10 gave the question to Xu, Xu and Zhang. Xia, Xu and Xu asked it, as Section 1 and the page on earlier work already said. Section 10 now says so too.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0068](research/OAMD-2026-0068/): A sharper guarantee for the random threshold dictator in obnoxious facility location

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0068-v1/research/OAMD-2026-0068))

- The record of the search said that only news feeds and a list of publications came up on GitHub. Three pull requests in a public project came up as well. They are about the other question of the source. The record now names them.
- The sentence on the best known upper bound now refers to the literature only. Another law for the threshold may do better, as Section 9 says.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0069](research/OAMD-2026-0069/): The random-order bound for permanents is not the best row-by-row bound

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0069-v1/research/OAMD-2026-0069))

- A later check found that the bound for permanents behind Theorem 1 follows in a few lines from a classical theorem, MacMahon's Master Theorem, and that this gives a slightly smaller value on a longer range of t. Section 4 now says this and gives the argument. The study is now a note and no longer a candidate discovery. What may be new is Theorem 3, which Lean does not check.
- The text gave no credit to the source for two things. The source also writes down what the entropy method loses and uses it, and it states that the function is strictly concave with a unique maximiser. Both are credited now.
- Section 3 said that the new value cannot be improved by much. The known room below it is about six times its gain, and the text now gives both numbers.
- The record of the search now names the later searches.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0071](research/OAMD-2026-0071/): The set-tuple inequality of O'Neill and Verstraëte is not tight beyond t = 2

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0071-v2/research/OAMD-2026-0071))

- Theorem B says which examples reach the value 1/2. Its statement did not repeat the condition t ≥ 3. Without that condition it is false: for t = 2 other examples also reach 1/2. The condition is now in the theorem and wherever it is repeated. The proof always used it, and the Lean statement always had it.
- Section 3 now says that the sequences in its last examples have t distinct indices.
- No proof, number or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0071-v1/research/OAMD-2026-0071))

- The subtitle and the one-line description said that six permutations reach the bound 1/2, without saying for which t. This holds for t = 3 only. For larger t the sum is at most 4/11. Both now say so.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0072](research/OAMD-2026-0072/): Circular means of any exponent in the complex ℓₚ plane

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0072-v1/research/OAMD-2026-0072))

- The PDF of version 1 called itself version 2 in the footer. The number is now right.
- The remark on more coordinates called all other cases open. For even p with q at most p and enough coordinates, the proof in this note already gives the value. The text now says so.
- The credit to Pavlović (1988) now names the remark that extends the theorem to exponents up to 2.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0074](research/OAMD-2026-0074/): No tree is worse than the star in the random tree search game

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0074-v1/research/OAMD-2026-0074))

- The text said that an inequality in Stone's note would give the odd case, and that the note does not prove it. By an identity in the same note the inequality is equivalent to Theorem 1, so Theorem 1 proves it. The text now says so.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0075](research/OAMD-2026-0075/): How far a growing circle can reach in the ℓ₁-sum of two Hilbert spaces

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0075-v1/research/OAMD-2026-0075))

- For two copies of the complex numbers, one inequality in the proof also follows from a theorem of Davie, Haagerup and Tonge on 2×2 matrices, as version 5 of the companion study OAMD-2026-0017 says. The text now says so.
- The footer of the PDF of version 1 named another study by mistake. It now has the right number.
- The page on Lean said that "we" compared the formal definitions with the source. AI systems did this, and no human. The page now says so.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0076](research/OAMD-2026-0076/): The zero forcing number of powers of a graph times a long path

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0076-v1/research/OAMD-2026-0076))

- The value for k = 1 was credited to a paper of 2017. That paper credits it to the AIM group (2008), and the text now says so.
- The existence of real symmetric matrices with prescribed eigenvalues and a given graph is now also credited to Monfared and Shader. The text said that the preprint of Abiad and others began the study of these numbers. It now says the systematic study.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0077](research/OAMD-2026-0077/): Voting rules that see only who wins each duel

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0077-v1/research/OAMD-2026-0077))

- The introduction said that Kizilkaya, Kalayci, Kempe and Micha studied the median mainly for rules that see all rankings. They also have rules and bounds for rules that see only the duels. The text now says so.
- Three credits were added: a rule of the same authors with the guarantee 4 minus 1/m, and in the paper on the total distance, earlier claims by Anshelevich and others and by Kempe and a bound of 4.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0078](research/OAMD-2026-0078/): An old answer to a question about bisectors in normed planes

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0078-v1/research/OAMD-2026-0078))

- Two credits were missing. The example that shows that the constant 1/2 is sharp goes back to James (1945), as a later paper reports. The vectors that give equality in Theorem 1 for small r are in the proof of Example 4.1 of reference [1].
- No theorem, proof or Lean file changed.

### [OAMD-2026-0079](research/OAMD-2026-0079/): The exact worst-case regret of follow the leader

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0079-v1/research/OAMD-2026-0079))

- The section on limits said that variants of the rule with a regularisation term are the ones used in practice. That is not true in general, and we had no source for it. The words are removed.
- The regret of the game was defined as a largest value. If the set is not closed there may be none. The text now says what the bound means in that case.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0080](research/OAMD-2026-0080/): Weak Hardy quasi-arithmetic means are Hardy means near zero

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

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0081-v1/research/OAMD-2026-0081))

- The text gave the case of graphs without a K4 minor, and the failure of Conjectures 7.22 and 7.23, to our study OAMD-2026-0038 alone. That study says that both follow in a few lines from earlier work of others. The text now names this work.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0082](research/OAMD-2026-0082/): Hermitian Toeplitz determinants of convex functions, for matrices of every size

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0082-v1/research/OAMD-2026-0082))

- The summary said that earlier papers had settled the orders up to 4 one at a time. One paper treats two orders together. The words are gone.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0083](research/OAMD-2026-0083/): When can the entropy of a sum exceed the entropy of a difference?

**Version 3, 2026-12-25** ([files of version 2](https://github.com/oamd-org/research/tree/OAMD-2026-0083-v2/research/OAMD-2026-0083))

- Our direct proof for groups with three elements was called different and shorter. It is a special case of a theorem of Harremoës and Topsøe (2001) on the largest entropy for a given sum of squares. The text now credits them.
- No theorem, proof or Lean file changed.

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0083-v1/research/OAMD-2026-0083))

- The text did not say that the third example of the source has only six values. It does now. The number eight holds for whole numbers.
- One remark could be read as if the case of more than three values were settled. It concerns only some sets of four integers, and the text now says so.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0084](research/OAMD-2026-0084/): Linhart's conjecture on the variance of the width of zonotopes

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0084-v1/research/OAMD-2026-0084))

- For equal lengths, the proof in Linhart’s paper of 1988 already gives bound (a), except for the values of two constants that depend only on d, and shows that only regular zonotopes reach it. The text now credits this.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0085](research/OAMD-2026-0085/): When more than n sets of odd size k force five odd intersections

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0085-v1/research/OAMD-2026-0085))

- Steps 1 to 3 of the first proof are a special case of a known theorem, the classification by E. H. Brown (1972) of quadratic forms with values modulo 4. An expert gets Theorem A and the condition on n in Theorem C from it in about ten lines each. The text had only called the tools standard. It now names the theorem. The families of Theorem B do not follow from it.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0086](research/OAMD-2026-0086/): One distance behind several convergence theorems for rational recurrences

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0086-v1/research/OAMD-2026-0086))

- Version 1 was wrong about what is new. It called the proofs of three conjectures a candidate discovery, and a paper of 2016 the probable proof of two more. M. R. S. Kulenović and M. Mehuljić had proved all five in 2012. We had overlooked their paper, although a paper that we cite names it.
- The study is now called a note. The title, the summary, the text and the page on earlier work say that the five conjectures were settled before. This study gives another proof of them, with one distance for all.
- For part of the parameters in three more conjectures we still found no earlier proof.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0089](research/OAMD-2026-0089/): Numbers whose multiples have the same digit sums

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0089-v1/research/OAMD-2026-0089))

- For 9n and 18n with two repeated digit sums, the study gave a first difference at n = 1111111074074 and called the least such n unknown. The least n is 16111111111. The text now says so and gives the short argument, and the test program checks both values there.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0090](research/OAMD-2026-0090/): The Kreiss constant of a 2×2 matrix and its largest transient growth

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0090-v1/research/OAMD-2026-0090))

- Version 1 did not say that two short arguments in Section 7 came from the AI session that reviewed the literature: the bound that follows from the theorem on powers, and the equality for one Möbius map. The page on AI systems now says so.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0091](research/OAMD-2026-0091/): The earth mover's correlation of a bivariate normal pair

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0091-v1/research/OAMD-2026-0091))

- The summary said that the measure is how much mass must move. It is the work of moving the mass, that is, mass times distance. The other pages had this right.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0092](research/OAMD-2026-0092/): Irreducible counterexamples to a conjecture on doubly stochastic matrices

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0092-v1/research/OAMD-2026-0092))

- For t between 0 and 1/n, the matrix in Theorem 1(a) lies on the segment from the starting matrix to the matrix of He, and the same argument works for it. The text had listed this case next to the even orders without saying so. The credit is now given.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0097](research/OAMD-2026-0097/): One trust-region step and one line search on a polytope: explicit two-sided bounds for the worst case

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0097-v1/research/OAMD-2026-0097))

- The text said that the exact guarantee is not known for any number of inequalities. For two inequalities it is known, and it is 1. The sentence now starts at three.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0098](research/OAMD-2026-0098/): Alpha-convex functions with a gap: when every expression occurs

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0098-v1/research/OAMD-2026-0098))

- For p = 2, Theorem B (a) follows at once from Proposition 1 and a formula in the paper of Kazantsev that the study already cites. The text now says so.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0099](research/OAMD-2026-0099/): One of two facilities: every strategyproof random rule sometimes loses at least a tenth

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0099-v1/research/OAMD-2026-0099))

- The earlier lower bound 24/23 was dated 2025. It already stands in the abstract of a conference paper by Fang and Liu of 2024, which the study did not name. The year is corrected and the paper is credited.
- No theorem, proof or Lean file changed.

### [OAMD-2026-0100](research/OAMD-2026-0100/): When does adding universal vertices repair a triangle-density bound?

**Version 2, 2026-12-25** ([files of version 1](https://github.com/oamd-org/research/tree/OAMD-2026-0100-v1/research/OAMD-2026-0100))

- The section on earlier work said that study OAMD-2026-0004 had settled the equality case only for one kind of graph. Part 1 of its Theorem 2 also settles the graphs that satisfy the bound themselves. The text now says so.
- The footer of the PDF now has the number of the study.
- No theorem, proof or Lean file changed.
