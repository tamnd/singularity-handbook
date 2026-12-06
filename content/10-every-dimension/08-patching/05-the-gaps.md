---
title: "The gaps"
nodes: [SG000000CF, SG000000BV, SG000000CD]
sources: [AO, CM17, Cos92, CP08, CP19, Cut09, Gow05, KK05, KK09, NS14, Pil, Tem13, Tem17]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The gaps

Sections 8.1 to 8.4 reduce $\mathrm{PatchStep}(p, n)$ to three statements in dimension $n$: strong principalization, the closure condition, and the isomorphism over the regular locus. This section states the reduction (Corollary 8.5.1), states each gap as an open problem, and lists sub-statements that would close it, with what is known about each. The three gaps are the dimension $n$ forms of the kernels K1, K2 and K6 of Volume 9, Chapter 12. A fourth gap, (G-d), matters only for one way to prove the first. At the end we compare the route with the literature. Sections 8.6 to 8.11 develop a second route, the projective induction, which avoids (G-a) and replaces (G-c) by statements at closed points and on strict transforms. Earlier editions quoted some of its results here as [U]. They are now proved there, and we point to them. We did not run Lean for this section.

### The route

**Corollary 8.5.1 (the reduction).** Let $p \ge 0$ and $n \ge 2$.

1. Assume $\mathrm{LU}(p, n)$, $\mathrm{Fund}_n(k)$ for every field $k$ of characteristic $p$, and $\mathrm{ISO}(p, n)$. Then each variety of dimension $n$ over a field of characteristic $p$ has a resolution in the sense of $\mathrm{Res}(p, n)$. With $\mathrm{Res}(p, n - 1)$, this gives the conclusion $\mathrm{Res}(p, n)$ of $\mathrm{PatchStep}(p, n)$.
2. Let $k$ be a field of characteristic $p$. Assume $\mathrm{Princ}^{\mathrm{st}}(p, n)$ over $k$, and assume that for each triple as in $\mathrm{Fund}_n(k)$ some run of Construction 8.2.3 with a strong Step 3 has no bad chain that starts at a component of $\Phi$ whose image in $V_1$ has codimension $c$ with $3 \le c \le n - 1$. Then $\mathrm{Fund}_n(k)$ holds.

In short:
$$\mathrm{PatchStep}(p, n) \Leftarrow \mathrm{LU}(p, n) + \mathrm{Fund}_n + \mathrm{ISO}(p, n), \qquad \mathrm{Fund}_n \Leftarrow \mathrm{Princ}^{\mathrm{st}}(p, n) + (\text{no bad chain from } 3 \le c \le n - 1).$$

Lean: not in Lean. The pieces are planned in tamnd/singularity-lean#1284, #1285, #1286 and #1288.

Status: proved here.

*Proof.* (1) Let $X$ be a variety of dimension $n$ over a field $k$ of characteristic $p$. Theorem 8.1.5, part 3, gives a proper birational morphism $W \to X$ with $W$ regular. Then $\mathrm{ISO}(p, n)$ gives a resolution of $X$ that is an isomorphism over $\mathrm{Reg}\, X$. Varieties of dimension less than $n$ are covered by $\mathrm{Res}(p, n - 1)$. (2) By Lemma 8.2.2, $\mathrm{Princ}^{\mathrm{w}}(p, n)$ holds, so Construction 8.2.3 can be run. By Corollary 8.3.5 every bad chain of a run with a strong Step 3 starts at a component with $3 \le c \le n - 1$, so the run in the hypothesis has no bad chain. By Theorem 8.2.5 it satisfies $(\mathrm{A}^{\mathrm{w}})$, and Theorem 8.2.6 gives the conclusion of $\mathrm{Fund}_n$ for the triple. $\square$

The route uses no property of the field, so the passage through algebraically closed fields is not needed. It uses no statement in dimension $n - 1$, except through the known ways to get $\mathrm{Princ}^{\mathrm{st}}(p, n)$. The route of Cossart and Piltant [CP19, Lemma 4.5] meets the same closure obstacle in dimension at least 4 (Remark 8.5.4).

### (G-a) The closure condition

**Problem 8.5.2 (G-a).** Let $n \ge 4$. Prove $(\mathrm{A}^{\mathrm{w}})_n(k)$: for each triple as in $\mathrm{Fund}_n(k)$ there is a run of Construction 8.2.3 that satisfies $(\mathrm{A}^{\mathrm{w}})$. With a strong Step 3, by Corollary 8.3.5, it is enough that some run has no bad chain that starts at a component $\Gamma$ of $\Phi$ with generic point $\eta_\Gamma \in A \cap U_2$ and $c(\Gamma) = \dim \mathcal{O}_{V_1, \alpha(\eta_\Gamma)} \in [3, n - 1]$.

Lean: not in Lean. The dimension $n$ form is planned in tamnd/singularity-lean#1284.

Status: open for $n \ge 4$. It fails for some runs (Theorem 8.4.7, part 2, for $n = 4$; for $n \ge 5$, Remark 8.4.8 [U]). In the example of Theorem 8.4.7 the condition $(\mathrm{C}_4)$, Claim A, fails for every run whose Step 3 is a composite of blowups along regular centers. So the target must be the absence of bad chains, and not Claim A.

**Remark 8.5.3 (sub-statements for (G-a)).** Each of the following would close (G-a). None is proved.

1. SL-a1, a Step 3 that is faithful near $B$. For each run of Steps 1 and 2 there is a projective birational $W_1 \to U_1$ with $W_1$ regular and $\mathcal{K} \mathcal{O}_{W_1}$ invertible, and an open set $O \subseteq A$ with $B \subseteq O$, such that $\tau \colon W_1 \to A$ is an isomorphism over $O \cap U_2$. By Volume 9, Proposition 12.20.116, part 1, whose proof is topological and does not use the dimension, this gives $(\mathrm{A}^{\mathrm{w}})$ with $\tilde U_2 = U_2$. There is a tension with Lemma 8.3.2: a strong Step 3 is faithful in codimension 2 but can fail to be faithful near $B$ (Volume 9, Theorem 12.8.15, part 2, and Remark 12.20.120, item 6).
2. SL-a2, separation by Step 2. For each triple there is a choice in Step 2, in the wide sense of Volume 9, Definition 12.23.2, such that no bad chain exists. For $n = 4$ this is Volume 9, Problem 12.23.28, part 2. Corollary 8.3.5 sharpens the configuration criterion of Volume 9, Theorem 12.23.6: only the images of components with $3 \le c \le n - 1$ can start a chain. A known positive case: if the join has a projective resolution that is an isomorphism over its regular locus, then $B$ can be removed (Volume 9, Proposition 12.23.20). Volume 9, Proposition 3.25.11, repairs the toric example near the bad curve by a change of $V_2$. The freedom to replace $V_2$ by a model over it is recorded in the map:

   Node: SG000000CF · Lean: not in Lean.

3. SL-a3, a weaker condition. Volume 9, Theorem 12.20.115, shows for $n = 4$ that the condition $(\mathrm{A}^\natural_\exists)$ of Volume 9, Definition 12.20.114, already gives $\mathrm{Fund}_4$, without K1, and that only the points over $B$ matter. Its proof does not seem to use $n = 4$ [U: checked only by reading the statement and the role of each hypothesis].
4. A residual problem at closed points. Theorem 8.10.5 proves that $\mathrm{H}(p, n - 1)$ and $\mathrm{RelRes}_{n, \mathrm{closed}}(k)$ (Definitions 8.7.1 and 8.7.6) give $\mathrm{Fund}_n(k)$ and $\mathrm{Princ}^{\mathrm{w}}(p, n)$ over $k$, without Construction 8.2.3. So in the projective induction (G-a) is not needed. The research note on the closure condition also shows that the same hypotheses give $(\mathrm{A}^{\mathrm{w}})$ for every triple and every choice in Step 2, with a Step 3 that is not a composite of blowups [U]. For $n = 4$, $\mathrm{H}(p, 3)$ holds by Corollary 8.9.7, with the caveat stated there, so $\mathrm{RelRes}_{4, \mathrm{closed}}(k)$ alone gives K1 and $\mathrm{Fund}_4(k)$. $\mathrm{RelRes}_{n, \mathrm{closed}}$ is true in characteristic 0 by the theorem of Hironaka, true for $n = 3$ over every field (Theorem 8.7.8), and open in characteristic $p$ for $n \ge 4$ (Problem 8.11.9).

**Remark 8.5.4 (induction on the strata does not close the gap).** One can try an induction on $c$. At the generic point $y$ of a bad stratum $Y_0$ of codimension $c < n$, the problem over $\operatorname{Spec} \mathcal{O}_{V_1, y}$ is a patching problem of dimension $c$ over an excellent local base, so a form of $\mathrm{Fund}$ in dimension $c$ over such bases (Corollary 8.4.2, part 2, for $c = 3$) gives a good model over a neighborhood of $y$. But the points of $Y_0 \cap \alpha(L)$ lie in $\mathrm{Sing}\, V_1$, and a neighborhood of $y$ chosen in this way need not contain them. So this induction removes the bad strata generically and leaves the closure obstacle [proved here as a remark, by inspection]. Proposition 8.7.4 uses instead an induction on the strata of the singular locus, with the isomorphism clause in dimension $n - 1$, and reaches the closed points. The route of Cossart and Piltant meets the same obstacle: the proof of [CP19, Lemma 4.5] reduces to an ideal whose cosupport lies over finitely many closed points of the regular locus; in dimension $n$ the analogous set is the preimage of the closure of the part of the fundamental locus of codimension at least 3, and it lies in the regular part only if this closure does not meet $\mathrm{Sing}\, V_1$ [by inspection of the proof, U].

### (G-b) Strong principalization

**Proposition 8.5.5 (what Lemma 8.3.2 needs).** The proof of Lemma 8.3.2 uses the condition that the centers lie in the locus where $\mathcal{K}$ is not invertible only after the base change to $\operatorname{Spec} \mathcal{O}_{U, x}$, for points $x \in U$ with $\dim \mathcal{O}_{U, x} = 2$. So Lemma 8.3.2, and with it Corollaries 8.3.3 and 8.3.5, hold for every composite $\sigma$ of blowups along regular centers that makes $\mathcal{K}$ invertible and is *strong in codimension 2*: for each such $x$, each center of the base change of $\sigma$ to $\operatorname{Spec} \mathcal{O}_{U, x}$ lies in the locus where $\mathcal{K}$ is not invertible.

Lean: not in Lean.

Status: proved here, by inspection of Steps 2 to 4 of the proof of Lemma 8.3.2, which use the hypothesis only on $X_i' = X_i \times_U \operatorname{Spec} R$.

Over a regular base of dimension 2 a strong principalization exists, by point blowups in the non-invertible locus. So the question is whether a global principalization can be made strong in codimension 2.

**Problem 8.5.6 (G-b).** Let $n \ge 4$. Prove $\mathrm{Princ}^{\mathrm{st}}(p, n)$, or at least the existence, for each regular quasi-projective $n$-fold $U$ and each nonzero ideal $\mathcal{K}$, of a principalization by blowups along regular centers that is strong in codimension 2.

Node: SG000000BV · Lean: not in Lean.

Status: open for $n \ge 4$. For $n \le 3$ it is Theorem 8.4.1. For $n = 4$ over algebraically closed fields, Volume 9, Theorem 12.7.29, proves only $\mathrm{Princ}^{\mathrm{bl}}_4$, from embedded resolution of 3-folds with boundary and isomorphism clauses; its centers are not controlled to lie in the non-invertible locus (gap G4 of Volume 9, Remark 12.7.30). By Example 8.3.4 this does not feed Lemma 8.3.2.

**Remark 8.5.7 (sub-statements for (G-b)).**

1. SL-b2, monomial ideals. An ideal on a regular scheme that is locally monomial in the components of a divisor with simple normal crossings can be principalized by blowups of intersections of components inside the non-invertible locus, in every characteristic, because the algorithm is combinatorial. Volume 9, Lemma 12.7.26 and Corollary 12.7.28, prove the case used there; for monomial ideals see [Gow05] [U for the exact theorem number].
2. SL-b3, making the ideal monomial. For each regular excellent $U$ of dimension $n$ and each nonzero $\mathcal{K}$, there is a composite of blowups along regular centers inside the non-invertible locus after which $\mathcal{K}$ is locally monomial along a divisor with simple normal crossings. With SL-b2 this gives $\mathrm{Princ}^{\mathrm{st}}(p, n)$. For $n = 3$ it is the content of [CP08, Proposition 4.2] as used in [CP19, Proposition 4.4]. In Volume 9, Theorem 12.7.29, the corresponding step uses general sections (so $k$ algebraically closed and $U$ quasi-projective) and embedded resolution of a general hypersurface. The reduction of weak principalization to ideals with cosupport in a divisor with simple normal crossings is recorded in the map:

   Node: SG000000CD · Lean: not in Lean.

3. Volume 9, Theorem 12.7.29, should give $\mathrm{Princ}^{\mathrm{bl}}(p, n)$ over algebraically closed fields from embedded resolution in dimension $n - 1$ with boundary and isomorphism clauses, by the same proof [U: its steps show no use of $n = 4$ beyond the dimension of the input, but this is not checked].

No route from $\mathrm{Res}(p, n - 1)$ alone, without embedding, boundary and isomorphism clauses, to any form of $\mathrm{Princ}(p, n)$ is known.

### (G-c) The isomorphism over the regular locus

**Problem 8.5.8 (G-c).** Let $n \ge 4$. Prove $\mathrm{ISO}(p, n)$: if a variety $X$ of dimension $n$ in characteristic $p$ has a proper birational morphism from a regular variety, then it has one that is an isomorphism over $\mathrm{Reg}\, X$.

Lean: not in Lean. The dimension $n$ form is planned in tamnd/singularity-lean#1288.

Status: open for $n \ge 4$. For $n \le 3$ it is known: [Cos92], [Pil, Section 6], [CP19, Proposition 4.6, Step 4], [Cut09, Section 17]. Those proofs rest on factorization over the generic points of curves, where the local rings have dimension 2 (Remark 8.4.6). We did not read [Cos92] and the details of [Pil] for this edition [U]. Theorem 8.9.4 proves the projective form $\mathrm{ISO}^{\mathrm{pr}}(p, 3)$ over every field from [CP19, Propositions 4.2 and 4.4] only. For $n \ge 4$, Theorem 8.10.6 reduces $\mathrm{ISO}^{\mathrm{pr}}(p, n)$, under $\mathrm{H}(p, n - 1)$ and $\mathrm{RelRes}_{n, \mathrm{closed}}$, to the statement $\mathrm{SA}_n$ on strict transforms, and Theorem 8.11.5 reduces $\mathrm{SA}_4$ to $\mathrm{SA}^{\mathrm{surf, fib}}_4$.

**Remark 8.5.9 (sub-statements for (G-c)).**

1. SL-c1, the part in codimension 2. Let $X' \to X$ be a projective modification with $X'$ regular, $F$ the fundamental locus of $X \dashrightarrow X'$ and $F^\circ = F \cap \mathrm{Reg}\, X$. After a strong principalization over $\mathrm{Reg}\, X$ of the ideal whose blowup is the join, the points of the new fundamental locus over $\mathrm{Reg}\, X$ should map to points of codimension at least 3. The proof should be Lemma 8.3.2 with $U = \mathrm{Reg}\, X$. It is not written out, and it needs (G-b).
2. SL-c2, the closure for ISO. The analogue of (G-a): after a suitable choice of $X'$, the closure in $X$ of the part of $F^\circ$ of codimension between 3 and $n - 1$ does not meet $\mathrm{Sing}\, X$. For $n = 3$ this range is empty after SL-c1, which is why the proofs in dimension 3 need only a factorization along curves [Cut09, Lemma 17.1].

### (G-d) Circularity in an induction

**Remark 8.5.10 (G-d).** This gap matters only if one wants $\mathrm{Princ}^{\mathrm{st}}(p, n)$ from embedded resolution in lower dimension by an induction on $n$. Such an induction needs $\mathrm{FacReg}(N)$: two composites of regular blowups of a regular excellent scheme of dimension $N$ are dominated by a third composite of regular blowups of the first. $\mathrm{FacReg}(N)$ is open for $N \ge 3$, and is close to the strong factorization problem of Oda (Volume 9, Problem 12.20.97, items 1 and 3), which is open in every characteristic. Corollary 8.5.1 does not use $\mathrm{FacReg}$.

**Remark 8.5.11 (a shortcut that is circular).** The statement $\mathrm{R}^{\mathrm{reg}}$ of Volume 9, Definition 12.20.118, gives K1 and K2 at once (Volume 9, Corollary 12.20.119); its proof does not use the dimension [by inspection]. But Volume 9, Remark 12.20.120, item 4, calls it circular in substance: it is a resolution statement with the isomorphism clause for normal varieties over a regular variety. Under $\mathrm{LU}(p, n)$, every condition that gives $\mathrm{Fund}_n$ carries the full weight of $\mathrm{Res}^{\mathrm{pr}}_n$, by Proposition 8.1.6. So no form of the closure condition can be much cheaper than projective regular modification in dimension $n$.

### The literature

No published work reduces resolution to local uniformization in dimension at least 4, in any characteristic. We record what the literature says.

- Temkin writes that Zariski "deduced global desingularization for threefolds (it is unknown if one can reduce global desingularization to local uniformization in higher dimensions)" [Tem13, Section 1.2, item (ii)]. His inseparable local uniformization gives a covering by finitely many regular varieties, with no patching [Tem13, Corollary 1.3.3]. The conjecture that each integral variety has a regular alteration with purely inseparable function field extension [Tem13, Conjecture 1.3.1], due to Abramovich and Oort [AO, 2.9], is open. Regular alterations of $p$-power degree over perfect fields exist [Tem17]; the method is of the type of de Jong and does not patch local uniformizations.
- Knaf and Kuhlmann prove local uniformization for Abhyankar places [KK05] and for every place after a finite extension of the function field [KK09]. Novacoski and Spivakovsky reduce local uniformization to valuations of rank 1 [NS14]. These results are local and contain no patching.
- Cutkosky and Mourtada write in their introduction that there is still no direct proof, even in characteristic 0, that local uniformizations can be modified so that they patch to a global resolution, unless the local statement is so strong that patching is not needed [CM17].
- Piltant gives six axioms on a regularity property of threefolds that give a regular projective model and a resolution [Pil]. The axioms are stated for threefolds [U beyond the abstract].
- Teissier, in a 2023 preprint on toric embedded resolution (arXiv 2311.12456), asks to combine the toric embeddings that uniformize single valuations of a complete local ring into one embedding. This is a gluing problem inside one local ring. We did not add it as a source in this edition.

In every version the common core is: principalization with centers in the non-invertible locus, in the ambient dimension (G-b); and control of the fundamental locus near the closure of the points over which two principalizations differ (G-a). In dimension 3 the second reduces to factorization in dimension 2 (Section 8.3). In dimension $n \ge 4$ it does not (Section 8.4).

### Priorities

1. (G-a) for $n = 4$, in the form SL-a2 or SL-a3, on the toric triples of Section 8.4 and Volume 9. A triple with no run free of bad chains, for every choice, would show that the method of Cutkosky cannot give $\mathrm{Fund}_4$; Volume 9, Problem 12.23.28, part 3, lists the properties such a triple must have. The projective induction of Sections 8.6 to 8.11 is the other main candidate. It replaces (G-a) and (G-c) by $\mathrm{RelRes}_{4, \mathrm{closed}}$ and $\mathrm{SA}^{\mathrm{surf, fib}}_4$ (Problems 8.11.9 and 8.11.10).
2. SL-b3, and Problem 8.5.6 in the form strong in codimension 2, for $n = 4$ over every field. Together with SL-a1 they decide whether Step 3 can be strong in codimension 2 and faithful near $B$ at the same time.
3. SL-c1, which should follow from the method of Lemma 8.3.2.

### Exercises

1. Write out the proof of Corollary 8.5.1, part 1, and check that the resolution satisfies the density condition of $\mathrm{Res}(p, n)$.
2. Show that, for $n = 3$, Corollary 8.5.1, part 2, has no hypothesis beyond $\mathrm{Princ}^{\mathrm{st}}(p, 3)$, and compare with Corollary 8.4.2.
3. Check Proposition 8.5.5 against the proof of Lemma 8.3.2: list each step and say whether it uses the strong condition, and over which base.
4. In the example of Theorem 8.4.7, which of SL-a1, SL-a2 and SL-a3 is known to hold? (Use Remark 8.4.8.)
5. Let $X$ be a normal surface over a field. Prove $\mathrm{ISO}$ for $X$ from the factorization of birational morphisms of regular surfaces, and say where the argument fails for $n = 4$.
6. Explain why Proposition 8.1.6 implies that a proof of $(\mathrm{A}^{\mathrm{w}})_n(k)$ for all triples, together with $\mathrm{Princ}^{\mathrm{w}}(p, n)$ and $\mathrm{LU}(p, n)$, would prove $\mathrm{Res}^{\mathrm{pr}}_n(k)$.

### What this section does not prove

- It does not close any of the gaps (G-a) to (G-d).
- It does not prove the weak reading of $(\mathrm{A}^{\mathrm{w}})$ quoted in Remark 8.5.3, item 4; it is [U]. The other results of that item are proved in Sections 8.7 to 8.10.
- It does not prove SL-c1 or the extension of Volume 9, Theorem 12.7.29, to dimension $n$.

### Status

- Corollary 8.5.1 is proved here.
- Problems 8.5.2, 8.5.6 and 8.5.8 are open for $n \ge 4$.
- Proposition 8.5.5 is proved here, by inspection of the proof of Lemma 8.3.2.
- Remarks 8.5.3, 8.5.7 and 8.5.9 state open sub-problems and cite partial results; the items marked [U] are not checked.
- Remark 8.5.4 is proved here as a remark, except the parts marked [U]. Remarks 8.5.10 and 8.5.11 cite Volume 9 and Proposition 8.1.6.
- None of these results is in Lean. The handbook issues tamnd/singularity-handbook#1271, #1272 and #1274 track this section.

### Notes and references

- [AO] D. Abramovich, F. Oort, Alterations and resolution of singularities, in: Resolution of Singularities (Obergurgl, 1997), Progr. Math. 181, Birkhäuser (2000), 39-108. Used: 2.9.
- [CM17] S. D. Cutkosky, H. Mourtada, Defect and local uniformization, RACSAM 113 (2019), 4211-4226, arXiv:1711.02726. Used: the introduction.
- [Cos92] V. Cossart, Modèle projectif régulier et désingularisation, Math. Ann. 293 (1992), 115-121. Used: ISO in dimension 3.
- [CP19] V. Cossart, O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535. Used: Proposition 4.4, Lemma 4.5, Proposition 4.6, Step 4.
- [Cut09] S. D. Cutkosky, Resolution of singularities for 3-folds in positive characteristic, Amer. J. Math. 131 (2009), 59-127. Used: Section 17, Lemma 17.1.
- [Gow05] R. Goward, A simple algorithm for principalization of monomial ideals, Trans. Amer. Math. Soc. 357 (2005), 4805-4812. Used: SL-b2.
- [KK05] H. Knaf, F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. 38 (2005), 833-846.
- [KK09] H. Knaf, F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), 428-453.
- [NS14] J. Novacoski, M. Spivakovsky, Reduction of local uniformization to the rank one case, in: Valuation Theory in Interaction, EMS (2014), 404-431.
- [Pil] O. Piltant, An axiomatic version of Zariski's patching theorem, RACSAM 107 (2013), 91-121. Used: Section 6, and the axioms.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), 65-119. Used: Section 1.2, Conjecture 1.3.1, Corollary 1.3.3.
- [Tem17] M. Temkin, Tame distillation and desingularization by $p$-alterations, Ann. of Math. 186 (2017), 97-126.
- The research notes on the closure condition and on the projective induction are not public. The results of them that earlier editions quoted here as [U] are proved in Sections 8.7 to 8.10, with the corrections of their referee reports. The weak reading of $(\mathrm{A}^{\mathrm{w}})$ in Remark 8.5.3, item 4, is still [U].
