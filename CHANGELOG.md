# Changelog

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). The versions follow the line `version` of `EDITION`.

## [Unreleased]

### Added

- Volume 9, Chapter 12 (The proof of Target T8): Section 12.19 (The method form of K2). The Lean form of K2 is proved from $\mathrm{Fund}_4$ by the trivial pair, so the section asks what a form of K2 must say so that the method does the work. It proves that the set $N$ of $\mathrm{Fund}_4$ is quasi-compact (Lemma 12.19.1), defines repairs under controls and the method forms of K2 (Definitions 12.19.2 and 12.19.3), and shows that the W-form collapses to $\mathrm{Fund}_4$ while the S-form gives $\mathrm{Fund}_4$ with K1, follows from K1 and a projective resolution that is an isomorphism over the regular locus, and is not proved by the trivial pair (Theorem 12.19.4 and Proposition 12.19.5). It proves the S-form for toric $V_2$ with a worked example at the point $z$ of Construction 3.24.19 (Proposition 12.19.6), the finite forms from Section 12.18 (Theorems 12.19.7 and 12.19.8), and that $\mathrm{Fund}_4$ is local on the Zariski-Riemann space (Theorem 12.19.11). It states the uniformity lemma (Conjecture 12.19.13) and the core form of K2 (Conjecture 12.19.16), lists the forms that are too optimistic (Remark 12.19.17), and relates the S-form to K6 (Remark 12.19.18). Section 12.9 has a table for Section 12.19 with the Lean work of tamnd/singularity-lean#1015. Short pointers are added after Conjecture 12.1.10, in Remark 3.67.12 and Problem 3.67.16, in Remark 12.18.17 and in Definition 12.17.1 (#736).

## [0.13.16] - 2026-12-05

### Changed

- Volume 9, Sections 7.4 and 7.13: a referee check of the proofs of Section 7.13 and of Definitions and Theorems 7.4.35 to 7.4.52 (#715). No false step was found. The fixes are small. In Section 7.4 the number $\kappa_H(\beta)$ before Theorem 7.4.47 now has the term $0$, so that it decreases when $H$ grows. Theorem 7.4.37 is no longer marked as quoted, because Proposition 7.13.5 proves it, and the status lines of Lemma 7.4.38, Theorem 7.4.41 and the section now say this. The text after Corollary 7.4.48 now says that the second proof of Theorem 7.4.27, part 4, has no quoted input. In Section 7.13, Step 3 of the proof of Proposition 7.13.21 states the inequality $e_i + ir_0 > pr$ that Step 4 uses, and the proof of Corollary 7.13.15 writes $E_{\mathrm{sep}}$ for the separable part, which was $E_s$ and so had the name of a field of the chain.
- Volume 9, Chapter 12 (The proof of Target T8): the Lean and Status lines now match the Lean repository (#736). Section 12.9 has tables for Sections 12.13 to 12.18, with the Lean work of tamnd/singularity-lean#918, #930, #940, #959, #972, #988, #1007 and #1010. Its kernel list gives the Lean name of K6, `Singularity.T8KernelSix.KernelSix`, and the log form of K1. Section 12.16 cites the faithful K1 `Singularity.WeakPrincipalizationFourQP` (tamnd/singularity-lean#922), the results of `T8KernelOneCore` for Lemma 12.16.5 and Proposition 12.16.36, and `Singularity.WeakPrincipalizationFourQPLog` and `Singularity.weakPrincipalizationFourQP_of_log` for Conjecture 12.16.37 and Theorem 12.16.38. The note under Definition 12.18.13 now says that the docstring of `RegularPreservingLU` agrees with Section 12.18 (tamnd/singularity-lean#959). A new paragraph after Corollary 12.1.13, with pointers in Sections 12.9 and 12.14, records a gap: the Lean K2 is a statement of existence and is equivalent to $\mathrm{Fund}_4$ given Step 5 (`kernelTwoProjective_iff`), so the Lean theorem "K1 and K2 give Target T8" is close to "$\mathrm{Fund}_4$ gives Target T8". A Lean form of K2 that keeps the method of Steps 2 and 3 is under study.

## [0.13.15] - 2026-12-05

### Added

- Volume 9, Chapter 9 (The proof of Target T5): Section 9.32 (Frame suprema and the resonance cases of the dominant index question). A frame is a henselian base, an immediate henselian extension and a t-coordinate, and the frame supremum of a class is the supremum of the distances of its elements to the base. Proposition 9.32.3 shows that a t-coordinate in a class is a maximizer, so a class with a t-coordinate has an attained frame supremum. Theorem 9.32.7 decides the resonance line at $-p$ for $A = t_1$. Theorems 9.32.12 and 9.32.13 decide both halves of the first case of Question 3.60.42: $B$ is not in $L$, and the step is henselian rational with the coordinate $\theta_3 + x_1x_2^{-1}B$. Theorem 9.32.19 shows that an immediate purely inseparable extension of the base blocks attainment, by one explicit inequality. Theorem 9.32.21 gives explicit defect steps over $N_2$ whose frame supremum is not attained, in each of the two frames, and Corollary 9.32.22 gives a defect step of neither kind whose number $\mu^*$ is not attained. Corollary 9.32.24 decides (Alt3) with a given partner for classes of degree at most $p$, and Proposition 9.32.25 is Lemma 3.60.25 in every frame. The results come from the p4 research notes and the referee report on them. None is in Lean.
- Volume 9, Chapter 9 (The proof of Target T5): Section 9.33 (The removal lemma for general exponent sequences and the base of Hahn type). The section replaces the sequence $\lambda^n$ of the Test 2 base by a general sequence $\delta_n$ in a group of rank $r \ge 2$ and the prime $2$ by a general prime $p$. Lemma 9.33.5 proves the cluster property (SEP) for every sequence $\kappa\beta^n$ with $\beta$ a Pisot or Salem unit. Theorem 9.33.18 proves the removal lemma in every degree under (H1'), (H2) and (SEP). Theorem 9.33.29 extends Theorem 9.21.9, and Proposition 9.33.30 extends Example 9.31.12 to one recurring class and every $p$. Theorem 9.33.36 proves that the base is algebraically maximal for $p = 2$ under (H0), (H2) and (SEP), and Theorem 9.33.37 gives the answer for general $p$ except for one inseparable case. Proposition 9.33.40 extends the criterion of Proposition 9.20.24 to every base and every $p$, and Corollary 9.33.41 and Proposition 9.33.42 give explicit members of regime (A) over the bases with one recurring class. For $p = 2$, Lemma 9.33.47 gives a valued automorphism $Y \mapsto Y + 1$, Corollary 9.33.53 shows that every datum of Hahn type outside regime (A) lies in cell 3 and has M, and Corollary 9.33.54 shows that no such datum over the bases of Theorem 9.33.36 lies in (O2). The results come from the round 26 research notes and two referee reports on them. None is in Lean.
- Volume 9, Section 7.4 (Rational complete fields and the step by a p-th root), new subsection "The theorem of Temkin in field form" (#715, item C24). Definition 7.4.45 and Example 7.4.46 give one-dimensional fields and their types. Theorem 7.4.47 derives the form of Theorem 7.4.13 that Proposition 7.4.15 uses from Theorem 7.13.36, over the base $\hat P$, whose residue field is $k$. The proof uses Krasner's lemma twice, and the theorem of Ax and Sen in the type 1 case. Corollary 7.4.48 gives HR($F_n$) and HR($E_n$) for $d = m + 1$ with no quoted input, so Theorems 7.4.19 and 7.4.27, part 4, have second proofs without Theorem 7.4.13, Theorem 7.4.14 or the facts (A1) to (A6). Remark 7.4.49 proves the reduction for each field $K \supseteq k$, as the Lean statement `TemkinSplitDiscOver` needs. Remark 7.4.50 shows by two counterexamples that the field form is false without the hypothesis $k \subseteq K$. Remarks 7.4.51 and 7.4.52 explain why a theorem of Temkin type is needed and compare the literature. The Status and Lean lines of Sections 7.1, 7.4, 7.9 and 7.13 are updated.
- Volume 9, Section 12.18 (Finite sets of valuations): Abhyankar valuations of any rank, from the research note on $\mathrm{LU}^{\rm reg}$ in ranks 3 and 4 and its referee report (#736). Lemma 12.18.93 gives the layers and the lexicographic forms in rank $h$. Lemmas 12.18.94 to 12.18.96 give the toric step for $h$ layers through the moment curve, and Example 12.18.97 shows that in rank 4 it is the weighted blowup of $(T_1, T_2, T_3, T_4^t)$. Propositions 12.18.98 to 12.18.100 give $\mathrm{LU}^{\rm iso}$ from good coordinates and the étale lifting criterion through the finest proper coarsening $\eta'$. Lemma 12.18.101 lifts the parameters of the center of $\eta'$, and Theorems 12.18.102 and 12.18.103 prove $\mathrm{LU}^{\rm iso}$ on two classes of models with no hypothesis. Remark 12.18.104 says where the rank 2 proofs stop. Given [CJS20], Lemma 12.18.105 monomializes with the residue field in each rank, Theorem 12.18.106 proves $\mathrm{LU}^{\rm reg}$ for each Abhyankar valuation when $n \le 4$, Example 12.18.107 runs it in ranks 4 and 3, and Corollary 12.18.108 proves Conjecture 12.18.32. Problems 12.18.49 and 12.18.92 and Conjecture 12.18.32 are now solved given [CJS20] and open without it. Exercise 18 runs the weighted blowup in rank 4, and the Lean lines cite tamnd/singularity-lean#1007. Hypothesis 12.18.86 now asks that $X$ contains no irreducible component of $Z$, because item 4 with $r \ge 1$ fails for $X = Z$; Lemma 12.18.87 uses it only for a hypersurface. The Lean lines of Hypotheses 12.18.70 and 12.18.86 cite `Singularity.EmbeddedResolutionDimTwo` and `Singularity.EmbeddedResolutionWithBoundaryDimTwo` (tamnd/singularity-lean#1010), stated and not proved.
- Volume 9, Section 12.16 (weak principalization in dimension four): the core of K1, from the research note on it and its referee report (#736). Lemma 12.16.26 shows that the order condition of Proposition 12.16.15 depends only on the valuations of the centers. Theorem 12.16.27 proves the strong form for a reduced divisor with a resolution by blowups along regular centers over a divisor $B$, paired with large multiples of the components of $B$. Corollaries 12.16.28 and 12.16.29 apply it to divisors pulled back from a regular 3-fold, through [CJS20, Theorem 0.3], and Example 12.16.30 is a new case of the test case, for $b \ge b_0(g_0)$, where $b_0(g_0) \ge 5$ is not computed. Example 12.16.31 reduces the instance $g = (w^2 - y^3)^2 + x w^5$, for large $b$, to an open resolution of $H$ near the $x$-axis. Propositions 12.16.32 and 12.16.33 show that one toric route fails for it. Lemma 12.16.34 and Corollary 12.16.35 glue local blowups at finitely many points. Proposition 12.16.36 shows that the ideal cannot be made invertible one point at a time, and on a regular model its non-invertible locus is empty or of pure codimension 2. Conjecture 12.16.37 is the log form $\mathrm{K1}^{\log}$, and Theorem 12.16.38 shows that it implies K1. A new subsection states the open core as Core R and Core S. Lemma 12.16.5, Remark (3) after Theorem 12.16.7 and the approaches that do not work are corrected as the referee asked, and Exercises 14 to 19 are new.

### Changed

- Volume 9, Sections 3.60, 9.06, 9.07, 9.24, 9.26 and 9.28: Question 3.60.42, the introduction and the lists of Section 3.60, Remarks 9.24.29 and 9.24.35, Proposition 9.24.33 and the open lists of Sections 9.06, 9.07 and 9.24 now record that Section 9.32 decides the first case of Question 3.60.42. Remarks 9.26.27 and 9.28.36 and the open lists of Sections 9.26 and 9.28 record that the attainment of $\mu^*$ fails in general (Corollary 9.32.22). Question 9.28.53 records the positive instance of Theorem 9.32.13 and the decision of Proposition 9.32.25 for untwisted candidates.
- Volume 9, Sections 9.20, 9.21, 9.22 and 9.31: Proposition 9.20.24, Remark 9.20.16, Theorem 9.21.9, Lemma 9.22.10, Example 9.31.12, Remark 9.31.13 and the open lists of Sections 9.20 and 9.31 now point to Section 9.33. Remark 9.20.16 is proved for $p = 2$ and data of Hahn type, and items 3 and 4 of the open list of Section 9.31 are answered in part.

## [0.13.14] - 2026-12-05

### Added

- Volume 9, Section 7.13 (Temkin's theorem for complete fields), last part (#715, item C26). Two new subsections prove the assembly of [Tem13, Theorem 3.2.3] in field form, for a base with an algebraically closed residue field. Kummer fields and the tame closure $k_t$ (Definition 7.13.30 and Lemma 7.13.31) give a tame-closed base $k_m$ (Lemma 7.13.32). Over it, $K_m$ is one-dimensional of type 4 and $k_m$-split (Lemma 7.13.33). The split property is a step that [Tem13] states without proof, and part 4 proves it from the finite steps. An averaging projection over a Galois group of order prime to $p$ (Lemma 7.13.34) brings a generator from $K_m$ down to one finite Kummer step, and Theorem 7.4.41 brings it down to $k$ (Theorem 7.13.35, Theorem B). Theorem 7.13.36 (Theorem C) passes to the closure of $K \cap \tilde k$ and back to a finite extension $l$ of $k$ by a perturbation of $z$ and a least degree, in place of [Tem3, Corollary 6.3.4]. The group of the tame descent is abelian here because the extension is a Kummer field, so the proof has no quoted input. Four new exercises. Theorem 7.4.13 stays a quoted input until box C24 derives it from Theorem C.
- Volume 9, Section 7.13 (Temkin's theorem for complete fields), second part (#715, item C26). Theorem 7.13.29 (Theorem A) proves the type 4 case of [Tem3, Theorem 6.3.1(i)] in characteristic $p$: over a tame-closed base, a one-dimensional field of type 4 that is split over the base is the closure of $k(T)$. The proof uses tame-closed bases and fields of type 4 (Definition 7.13.12), towers of immediate steps of degree $p$ (Corollary 7.13.15), the Gauss function at a point (Definition 7.13.16 and Lemma 7.13.17, [Tem3, Lemma 6.2.7]), the bound $\nu(x^p - z) \le \rho$ (Lemma 7.13.20, [Tem3, Lemma 6.2.8]), the equation of a step of degree $p$ (Proposition 7.13.21, [Tem3, Proposition 6.1.4]), the leading coefficient bound and the normal form (Lemma 7.13.24 and Proposition 7.13.25, [Tem3, Lemma 6.2.9 and Proposition 6.2.4]), and perturbation (Lemmas 7.13.26 to 7.13.28, [Tem3, Lemmas 6.3.2 and 6.3.3]). Proposition 7.13.5 now has a first proof by the almost trace of Lemma 7.2.10, as in tamnd/singularity-lean#1004, and the Sylow proof stays as a second proof. The Lean lines of Section 7.13 cite the module `T3SplitCriterion`. Theorem 7.4.13 stays a quoted input until the assembly is written.
- Volume 9, Section 7.13 (Temkin's theorem for complete fields), first part (#715, item C26). The section proves the results of [Tem13, Section 3.1] that the chapter uses, with no analytic geometry. Lemma 7.13.3 is [Tem13, Lemma 3.1.6], with an exact $p$-th root. Proposition 7.13.5 is [Tem13, Proposition 3.1.7], proved by a Sylow tower and the average of the conjugates, so the quoted Theorem 7.4.37 now has a proof, and Section 7.4 points to it. A Galois lemma (Lemma 7.13.8) gives the split criterion [Tem13, Corollary 3.1.11] (Corollary 7.13.9), the theorem of Ax and Sen (Theorem 7.13.10) and the closed field of constants (Corollary 7.13.11). Example 7.13.6 is an Artin-Schreier root whose distance is not attained, and a base that is not perfect. The type 4 case of [Tem3, Theorem 6.3.1(i)] and the assembly of [Tem13, Theorem 3.2.3] come in later parts.
- Volume 9, Chapter 11 (The proof of Target T7): Section 11.26 (Bounded depth for surface systems), on Problem 11.25.12, part 1. The surface charts of Section 11.21 form a set of regular models with (LU), and their local ring does not change when the transversal parameter changes with $f$ (Lemma 11.26.1). At the stages $P_{j,0}$ of the quadratic sequence one exceptional curve passes through the center, and the surface parameters are powers of it times units (Lemma 11.26.2). So each field with a surface system has (BD), with the depth bound $1 + \lfloor(2\lambda + C_{q_1})/\nu(\mathfrak{m}_S)\rfloor$ (Theorem 11.26.3). With Theorem 11.25.5 this proves, for odd $p$, the statement of Definition 11.6.1 for each finite separable extension in the henselization of such a field (Corollary 11.26.4), in particular for $F^p(x + x^pz)$ for each $N$, for $F^p(x + x^py + x^{2p}z)$ and for $F^p(x + G)$ with $G \in k[X, y, z]_{(X, y, z)}$ and $\nu(G) \ge 6$ (Corollary 11.26.5). Example 11.26.6 computes a datum and the bound for $p = 3$. The case $p = 2$, other fields of index $p$ such as $F^p(y + x^pz)$, and the pairs of Definition 11.22.1 stay open (Problem 11.26.7), so $\mathrm{MJ}_{\mathrm{ins}}$ stays open, and the section gives no new case of local uniformization or of Target T7. The exponents, the depth bounds and the Hensel identities were checked by a computer with sympy; this check is part of the project and is not an outside referee. Result of this project, not in a journal, and no outside referee has read the proofs. The solutions move to Section 11.27, with solutions to the five new exercises, and the status of Corollary 11.25.11, Problems 11.24.6 and 11.25.12, the status lists of Sections 11.6, 11.9 and 11.10 and the introduction are updated. A referee check corrected the remark after Theorem 11.26.3 (a bound cannot be constant in general, and Lemma 11.26.2 uses the explicit quadratic sequence), explained why the rational rank $2$ case of the remark after Corollary 11.25.6 does not occur, made the wording on Problem 11.24.6 and the remark after Example 11.26.6 precise, and replaced $\nu(\mathfrak{m}_S)$ by $\nu(\mathfrak{m}_T)$ in the solution to Exercise 11.26.3; Theorem 11.26.3 and Corollary 11.26.5 hold as stated.
- Volume 9, Section 9.5: the distance to $K_0$ along a tower of affine isoclinic moves, for points 1 and 3 of Remark 9.5.34 and box G8 of Target T5 (#724). Proposition 9.5.38 shows that each new generator has a distance at most the slope to $K_0$, that the distances shrink along a tower with coefficients in $K_0$, that constants of value at least $0$ force positive slopes, and that for $m = 1$ no affine isoclinic move exists. Corollary 9.5.39 shows that no infinite tower satisfies the bounds (H1) and (H2) of Proposition 9.5.35, so Corollaries 9.5.33, part 2, and 9.5.36 hold with no hypothesis on $\lambda_1$ and $\lambda_2$. Proposition 9.5.40 stops each tower with coefficients and constants in a subfield with discrete values, such as $k(x_1)$, with no bound on the slopes. Proposition 9.5.41 shifts the generators by elements of $K_0$ and splits the constants of negative value into two cases. Remark 9.5.42 states what stays open, with Exercises 6 and 7. Box G8 stays open.
- Volume 9, Section 9.5: exact distances and infinite affine towers (#724). Proposition 9.5.43 shows that along a tower of affine isoclinic moves with coefficients and constants in $K_0$ the distance to $K_0$ is divided exactly by each degree, so the sign of the first distance fixes the case of Proposition 9.5.41. Lemmas 9.5.44 and 9.5.45 and Corollary 9.5.46 show that such a move exists as soon as the new generator has transcendental type and stays below the slope. Lemma 9.5.47, Theorem 9.5.48 and Corollary 9.5.49 build infinite towers with the fixed polynomial $X^p - x_1^{\pm1}X$ and monomial constants in data of Target T5 in Setting S, in both cases, and prove (IT') for explicit bases $h(k(x, g_0))$ with value group $\mathbb{Z}^m$. Remark 9.5.50 states what stays open: the towers are not shown to be the alternating exchange or to lie in cell 4, and (FIN), block (a) of box G8, box G8, Target T5 and $\mathrm{Res}(p, 4)$ stay open.
- Volume 9, Section 12.18 (Finite sets of valuations): the monomialization (MON) of the coarsening by monoidal transforms, from the research note on (MON) and its referee report (#736). Lemma 12.18.78 gives the data at a regular center of the coarsening, and Example 12.18.80 shows an inseparable residue extension. Lemma 12.18.79 and Theorem 12.18.81 prove (MON) in dimension 2 by quadratic transforms, with no hypothesis, so Corollary 12.18.82 solves Problem 12.18.75 when the center has dimension at most 2. Lemma 12.18.83 does the bookkeeping of dimensions, Lemma 12.18.84 is the toric step with centers of height 2, and Example 12.18.85 runs it. Hypothesis 12.18.86 states [CJS20, Theorem 0.3]. Given it, Lemma 12.18.87 and Theorem 12.18.88 prove (MON) in dimension 3, and Corollary 12.18.89 solves Problem 12.18.75 for $n \le 4$. Given both theorems of [CJS20], Theorem 12.18.90 proves $\mathrm{LU}^{\rm reg}$ for each Abhyankar valuation of rank 2, and Corollary 12.18.91 proves Conjecture 12.18.32 when at most one member has rank 3 or 4. Problem 12.18.92 is the new smallest test. Lemma 12.18.65 now holds for each valuation of rank 1 with parameters whose values are linearly independent over $\mathbb{Q}$, and it has a part 4 on the value group. Example 12.18.77 has a second check and one clarification. Exercises 16 and 17 run Theorem 12.18.81 and Lemma 12.18.84.
- Volume 9, Section 7.4: the tame descent of a topological generator (#715, item C25). A new subsection proves the field form of the tame descent in Step 1 of the proof of [Tem13, Theorem 3.2.3]. Definition 7.4.35 defines fields of type 4 and split coordinates. Lemma 7.4.36 shows that the distance of a coordinate to the algebraic closure of the base is finite and not attained. Theorem 7.4.37 quotes [Tem13, Proposition 3.1.7], and Lemma 7.4.38 uses it to show that each coordinate over a perfect complete base is split. Lemma 7.4.39 sets up the tame Galois base change and the characters, and Proposition 7.4.40 ports Lemmas 4.5.6 to 4.5.8 and 4.5.11 to closures and adds an affine approximation of a second coordinate. Theorem 7.4.41 proves that if a complete field of type 4 over a perfect complete base becomes the closure of $l(Y)$ after a tame Galois extension $l$, then it is the closure of $\kappa(T)$, with an explicit $T$ and its distance, and the same without perfectness when $Y$ is split. Examples 7.4.42 and 7.4.43 work out the descent in characteristic $3$ and a case where two components lie at the same distance. Remark 7.4.44 says where the hypotheses enter. The proof uses the quoted Proposition 3.1.7 of [Tem13] and the quoted fact that a tame Galois group over a henselian field with an algebraically closed residue field is abelian. It had no check by a second person. The Lean proof is boxes K2 and K3 of tamnd/singularity-lean#673, not started.
- Volume 9, Chapter 11 (The proof of Target T7): Section 11.28 (A good ring of the field $K_0$), on Problem 11.9.8. Definition 11.28.1 separates two readings of the problem: we may choose the field $L$ of the theorem of Temkin (E), or each admissible $L$ must work (A). Lemma 11.28.2 shows that the finite set $S$ matters little: sets of $q$-th powers give the same admissible fields, monomials in the parameters of a regular center make $F$ admissible, the reading (A) for all $S$ is the reading (A) for $S = \emptyset$, and in the reading (E) $S$ can be dropped. Proposition 11.28.3 lists what the Frobenius descent keeps (the Setting, $m$, $\dim_{\mathbb{F}_p}\Gamma/p\Gamma$, $d$, good rings, HR, M and local uniformization) and what it loses (the field, through at least $\log_p[F : K_0] - N\delta$ steps of case D). Proposition 11.28.4 gives a good ring of $K_0$ with no claim when $F$ has a rational subfield $k(y, u)$ that contains some $F^q$. Theorem 11.28.5 and Corollary 11.28.6 show, given claims of Chapter 7 (Theorem 7.4.19 with [Tem13, Theorem 3.2.6] and [KK05, Theorem 3.4]), that $L = F(x^{1/q})$ for an admissible family $x$ works, so the weaker reading (E), which the hypothesis of Proposition 11.8.5 uses, holds; it gives M for no new field. Theorem 11.28.7 shows that the literal reading (A) is the statement that a regular center gives a good ring on the wild fields; it stays open, so Problem 11.9.8 stays open. Theorems 11.28.8 and 11.28.10 show, given the claims and Proposition 11.8.3, that M on all wild fields with the rational rank $m \ge 3$ is equivalent to Problem 11.9.9 and to the new Problem 11.28.9, for all data, on one immediate link $E_{j-1} = E_j(t^{p^{j-1}})$ of a Frobenius tower; Problem 11.28.9 is a case of Problem 11.9.9, not of Problem 11.9.8. Examples 11.28.12 and 11.28.13 revisit Examples 11.9.11 and 7.4.24. Six exercises with solutions in Section 11.29. The identities were checked by a computer with sympy; this check is part of the project and is not an outside referee. Result of this project, not in a journal, and no outside referee has read the proofs. The status of Problem 11.9.8, the table of Section 11.10 and the introduction are updated, and the reference after Proposition 11.8.5 now names Problem 11.9.8. A referee check corrected Example 11.28.12 (the field $F' = F((x_1 + t^px_2)^{1/p})$ is the rational field $k(b, x_2, x_3, t)$, so it has a good ring and M($F'$) is not open, as first stated), withdrew the claim that Problem 11.28.9 is the new smallest open statement of Problem 11.9.8, stated that the reading (A) is the literal reading and stays open, added to the Status lines that Proposition 11.8.3 rests on Theorem 7.5.30, a claim, for the wild fields, corrected the reference to Theorem 11.8.7 in the proof of Theorem 11.28.8, part 4, and made the wording on the set $S$ precise; the other numbered statements hold as stated. The solutions section moves to Section 11.29.
- Volume 9, Chapter 11 (The proof of Target T7): Section 11.29 (The step of case D with a good ring below), on Problem 11.9.9. Lemma 11.29.1 shows that the step $E(a^{1/p})/E$ depends only on $E^p(a)$. Definition 11.29.2 and Lemma 11.29.3 give the lattice of a good ring and its kernel modulo $p$. Theorem 11.29.6 gives a good ring of $E'$ when $E^p(a)$ contains a generator of type M (the chart of Lemma 3.50.10) or of type T (the ring $R[g^{1/p}]$). Theorem 11.29.8 and Corollary 11.29.9 treat a defect that lives in a subfield of transcendence degree at most $3$. Proposition 11.29.10 is a descent for the steps where the criterion fails. Examples 11.29.14 and 11.29.15 give explicit good rings above steps of case D with $m = 3$ and $d(E') = 4$, with fewer claims than Corollary 11.27.4. Problem 11.29.17 is the obstructed step, and with Section 11.28, given its claims, the smallest open statement is Problem 11.28.9 for one obstructed link. The solutions move to Section 11.30. Problem 11.9.9, Section 11.10 and the chapter introduction point to the section.
- Volume 9, Section 12.17 (The kernel K6): the cores of K6 over the closed points (#736). Definition 12.17.19 states $\mathrm{C1}^+$, Ext, $\mathrm{C1}^{\rm cpt}$, $\mathrm{C1}^{\rm iso}$ and Q. Theorem 12.17.20 proves, given Theorem 12.10.11, that $\mathrm{Res}_4^{\rm iso}$ is equivalent to each of $\mathrm{C1}^+$, Ext and $\mathrm{C1}^{\rm cpt}$, and Corollary 12.17.21 shows that C2 is not an independent core and that Conjecture 12.17.17 is equivalent to $\mathrm{C1}^+$ at $p$. Theorem 12.17.22 proves that $\mathrm{Res}_4^{\rm iso}$ is equivalent to $\mathrm{C1}^{\rm iso}$ and Q. Example 12.17.23 gives two small resolutions on an open cover that do not glue. Proposition 12.17.24 and Example 12.17.25 describe the local picture at an isolated singular point: a blowup there must have $J \mathcal{O}_P$ invertible, and on the Segre cone over $\mathbb{P}^1 \times \mathbb{P}^2$ a small resolution is the blowup of a divisorial ideal, while no $\mathfrak{m}$-primary ideal gives one. Propositions 12.17.26 to 12.17.31 resolve cones over integral projective 3-folds, points with a regular tangent cone, superisolated points, $A_n$ points, toric 4-folds and diagonalizable quotients. Remark 12.17.32 cites [Wlo22] for locally toric and binomial points and lists the open classes. Remark 12.17.14 gains a table of the inputs of [Cut09, Section 17] in dimension 4. The Lean paragraph cites `Singularity/Valuation/T8KernelSixCore.lean` (singularity-lean #972). Section 12.10 gains a paragraph after Corollary 12.10.6 and a pointer in Exercise 10.
- Volume 9, Chapter 9 (The proof of Target T5): Section 9.30 (Shifted bases in regime (A) and the reduction to Question 9.20.33). Proposition 9.30.1 shows that the admissible elements are $\vartheta^\circ = u_1^{-1}(Y + \epsilon)$ with $\epsilon \in \mathcal O_H$, and Theorem 9.30.2 gives the shift isomorphism $h(K_0(Y + \epsilon)) \cong L$ as valued fields over $K_0$, which Section 9.31 cites. Corollary 9.30.7 reduces regime (A) for every $\vartheta^\circ$ to Question 9.20.33. Theorems 9.30.14 to 9.30.26 treat reparametrizations, Möbius images, quadratics and the degenerate cubics; Theorem 9.30.22 answers Question 9.30.20 no for every $\epsilon$. Theorem 9.30.28 closes the window of Section 9.29 on $F_*$, and Corollary 9.30.31 ties (O2) in the Test 2 family to the algebraic maximality of $L$.
- Volume 9, Chapter 11 (The proof of Target T7): Section 11.30 (Bounded depth in dimension four), on Problem 11.26.7, part 3. A surface system in dimension four has the surface field of Section 11.23 and two transversal generators that are series in one uniformizer of the curve (Definition 11.30.1, Lemma 11.30.2). Theorem 11.30.3 proves (LU) and (BD) for these fields, with the bound of Theorem 11.26.3, and Corollary 11.30.4 is the transfer for $n = 4$. Lemma 11.30.5 gives the constructions of Section 11.23 in dimension four. Corollaries 11.30.6 and 11.30.7 prove the statement of Definition 11.6.1 for $F^p(xP + Q)$, for example $F^p(x)$, $F^p(z + cx)$, $F^p(z + xw)$ and $F^p(xz)$, and for $F^p(x + G)$ for odd $p$, and for $F^p(y, xP + Q)$ and $F^p(y, x + G)$ for each $p$. This corrects the Status of Problem 11.22.15, and the Status lines of Problems 11.22.15 and 11.26.7 now point to Section 11.30. The general clause of part 3 of Problem 11.22.15, $\mathrm{MJ}_{\mathrm{ins}}(F, \nu)$, stays open. Example 11.30.8 works out $F^3(x + x^3w)$, a subsection treats $p = 2$, and Problem 11.30.9 lists what stays open. Solutions to the exercises are in Section 11.31. These are results of this project, not in a journal, and no outside referee has read the proofs.
- Volume 9, Chapter 11 (The proof of Target T7): Section 11.31 (The property M along finite extensions in the cell 5), on Problem 11.9.6. Definition 11.31.1 defines good rings of corank $s$, full good rings and the form MG. The sign chart (Lemma 11.31.2) and Lemma 11.31.3 carry Steps 1 to 6 of Lemma 3.50.6 to each corank, and Proposition 11.31.4 shows that M is the same as MG. Proposition 11.31.5 shows that a good ring of corank $s$ lies over a rational field $k(x, t)$ inside its henselization, so it gives M only with M of that field. Theorem 11.31.6 proves that M goes up along the ramified radical steps and the ramified Artin-Schreier steps in each corank, with no input from Theorem 3.47.2. Corollary 11.31.7 gives M along towers of the types of Corollary 3.50.15, along Galois extensions whose decomposition group has an order prime to $p$, and along the step of Target T7 in case R, so in each corank the step keeps M if and only if its steps of case D keep M. Proposition 11.31.8 treats tame extensions that are not Galois, up to the descent of Question 3.59.15. Definition 11.31.9, Propositions 11.31.10 and 11.31.11 and Theorem 11.31.12 reduce K3 for $\Gamma \cong \mathbb{Z}^2$ to T5-R and the statement GR(2) that each such pair has a full good ring of corank $2$, given the claims Proposition 9.3.2 and Proposition 3.45.10. The section proves no new case of K3 or of Target T7. Problem 11.31.13 states the smallest open case, an Artin-Schreier defect step over a field of Target T5. Examples 11.31.14 to 11.31.17 are in the complete case, so they give no new pair with local uniformization. Solutions to the exercises are in Section 11.32, which moves from 11.31. These are results of this project, not in a journal, and no outside referee has read the proofs.

### Changed

- Volume 9, Sections 9.5, 9.7, 9.16 and 9.18: the referee fixes for the infinite affine towers (#724). The proof of Corollary 9.5.49 now takes $\tilde\Omega$ as the algebraic closure of $\hat F$ inside $C$ and applies Proposition 9.5.11 to the chain of Theorem 9.5.48, the Status lines of Lemma 9.5.45 and Theorem 9.5.48 give the classical sources, Remarks 9.5.42 and 9.5.50 are corrected and extended, a weaker bound on $\mu$ is added after Theorem 9.5.48, and Sections 9.7, 9.16 and 9.18 point to the new towers.
- Volume 9, Section 9.5: the Lean lines of Proposition 9.5.41 and Corollary 9.5.39, part 3 (tamnd/singularity-lean#1001).
- Volume 9, Section 9.5: the Lean lines of Propositions 9.5.38 and 9.5.40 and Corollary 9.5.39 (tamnd/singularity-lean#998).
- Volume 9, Sections 5.11, 5.12, 6.7, 6.8, 6.9, 6.11, 7.1, 7.2, 7.3, 7.4, 7.5, 7.9, 7.11 and 7.12: the Lean lines record tamnd/singularity-lean#945, tamnd/singularity-lean#970, tamnd/singularity-lean#973, tamnd/singularity-lean#974, tamnd/singularity-lean#977, tamnd/singularity-lean#979, tamnd/singularity-lean#981, tamnd/singularity-lean#983, tamnd/singularity-lean#985, tamnd/singularity-lean#986, tamnd/singularity-lean#987, tamnd/singularity-lean#989, tamnd/singularity-lean#991, tamnd/singularity-lean#992 and tamnd/singularity-lean#993. The bridge to `HRSmall` (Theorem 7.3.22) is in Lean with the named hypothesis `CompletionIsAlgClosed`. Theorem 7.4.2, part 3, and Corollary 7.2.16, part 2, for each $d$ are in Lean with the same hypothesis. Box L1 (Lemma 7.5.45) gives `RationalM` from `AbhyankarDefectless`, and box L2 proves `AbhyankarDefectless` in rank one. The case of higher rank stays the named hypothesis `AbhyankarDefectlessHigherRank`, and box L3 derives `KnafKuhlmannTrivialBase` from it. Boxes D7, D8 and D13 are done, and so are gaps G1 to G3 and link L9 of box D12. Gap G4 and the assembly `T3NonFGAssembly` are left, so (UP$_m$) for a value group that is not finitely generated is not proved in Lean.

## [0.13.13] - 2026-12-04

### Added

- Volume 9, Section 9.5: towers of affine isoclinic moves, for point 1 of Remark 9.5.34 and box G8 of Target T5 (#724). Proposition 9.5.35 allows a constant at each move. If the coefficients lie in $K_0$ with values at least $\beta > 0$ and each constant lies within $\beta$ of an element of $k$, an infinite tower converges to $K_0$. Corollary 9.5.36 shows that such a tower stops if it starts at $t_1 - c$ with $\lambda_1 < \infty$, or at $t_2 - c$ with $\lambda_2 < \infty$. Remark 9.5.37 states what stays open. Box G8 stays open.
- Volume 9, Chapter 11 (The proof of Target T7): Section 11.27 (The steps over the fields of Corollary 6.10.17), on Problem 11.9.5 and Example 11.9.11 in the wild part of the cell 4. Definition 11.27.1 introduces the class $\mathcal{W}$ of the fields whose completion has spectator coordinates over a base of rational rank one with rational distances, and Lemma 11.27.2 puts the fields of Corollary 6.10.17 in it. Theorem 11.27.3 proves HR, M, a good ring and local uniformization after each step over a field of $\mathcal{W}$, so Target T7 and T7$^{\mathrm{M}}$ hold there, given claims of Chapters 3 and 6, among them (UP$_1$) and Theorem 3.47.2 in case (a). For $m = 2$ this is not new, because Theorem 3.48.7 covers the cell 1. Corollary 11.27.4 settles the step of Example 11.9.11 in this sense, which Corollary 6.19.24, part 4, already gave. Lemma 11.27.5 compares case D over a field and over its completion, and Example 11.27.6 is a step of case D with no tie. Proposition 11.27.7, Lemmas 11.27.8 and 11.27.9 and Corollary 11.27.10 close $\mathcal{W}$ under the monomial steps and the roots of the coordinates under the hypothesis (G$\infty$). Propositions 11.27.11 and 11.27.12 describe the base steps as kernels of derivations, note that the base after the step by $t^{1/p}$ is not of the type of Section 6.10 in its natural coordinates, and reduce the step by $t^{1/p}$ to Problem 11.27.13, whether the distances of the closure of $k(x, t^{1/p})$ are rational, which is open. Example 11.9.11 now points to Section 11.27, and Section 11.10 has the new row. Results of this project, not in a journal. No outside referee has read the proofs. The solutions section moves to Section 11.28.

### Changed

- Volume 9, Section 9.5: the Lean lines of Proposition 9.5.35 and Corollary 9.5.36 (tamnd/singularity-lean#980).

## [0.13.12] - 2026-12-04

### Added

- Volume 9, Section 7.5: the limit step in rank one (#715, item C21). Lemma 7.5.45 proves by an approximation that a limit key polynomial of a family below a valuation with support $0$ is irreducible over the completion and over the henselization, that the limit values give a valuation of $K[y]/(\varphi)$, that this valuation is the only extension, and that over a defectless henselization with an algebraically closed residue field the index of the value group is the degree. Remark 7.5.46 gives an Artin-Schreier example over the henselization of $k(t^{1/p^\infty})$ in which this index is $1$ and the degree is $p$, so the defectless base is needed. Lemma 7.5.21 has a new part 1, the complete family in case (P), and its limit step uses Lemma 7.5.45 and Corollary 5.12.4, part 1. Proposition 7.5.22 proves that a value group that is not finitely generated gives case (A) through this part 1. So the proof of Theorem 7.5.30 and of `RationalM` no longer uses [Kuh10], [Nar21] or [NN]. The Lean paragraphs of Theorem 7.5.30 and Proposition 7.5.44 now say that box R1 is done and that box L1 is the remaining input, and Sections 7.1, 7.7, 7.9 and 7.12 update their lists of quoted inputs.
- Volume 9, Sections 6.7 and 7.12: a third route to Theorem 7.12.17, the completion descent (#715, item C23). Lemma 7.12.18 proves that the coordinates over a closed subfield are continuous and that a finite extension of a closed subfield is closed. Lemma 7.12.19 shows that the parameters of a local ring with residue field $k$ generate a dense subfield. Lemma 7.12.20 shows that $H_0$ is dense in $\mathbb{E}'$ if $H_0(\theta)$ is dense in $\mathbb{G}$ and $\theta^p \in H_0$. Lemma 7.12.21 gets algebraic independence from density and the $p$-degree. Theorem 7.12.22 uses the two normal forms of Theorem 6.7.4 to give explicit rational coordinate systems of $\mathbb{E}'$, without H4, HR($E_0$), Proposition 3.50.5, Theorem 7.4.9 or the ring $R \cap E_0$. Remark 6.7.5 gives two examples in characteristic $2$ where $R \cap F$ is not regular, and Remark 7.12.23 uses the second one. Lemma 6.7.3, part 2, now has a proof by Nakayama's lemma. Statements 7.12.18 to 7.12.29 are now 7.12.24 to 7.12.35. Step 7 of Case 2 of Theorem 6.7.4 calls its field $N$, and the status of Proposition 3.50.5 cites Theorem 3.47.2 only for M($F$) and Step 7. Lean box D13 is in progress.
- Volume 9, Section 7.12: the proof of (UP$_m$) for a value group that is not finitely generated, written for students (#715). Proposition 7.12.9, part 5, now has a full proof, with the new claim $E_0 = K \cap \mathbb{E}'$, and part 1 says why the automorphism $\varphi$ is an isometry and carries rational coordinate systems. The new Lemma 7.12.19 shows that a rational rank $m$ gives positive multiples in the span of the coordinate values, which is the form of the Lean predicate, and Proposition 7.12.20 uses it in the chain. A new subsection, "The whole proof in one place", lists the eight steps with their references, the quoted inputs, the results that the proof does not use (H4 among them), and the Lean boxes. It notes that the finitely generated case is Proposition 7.12.21 with Lemma 7.4.10. Proposition 7.12.19 to Remark 7.12.28 move up by one number. Step 2 of Proposition 7.11.3 notes the continuity of $\varphi$. The Lean lines point to the boxes D8, D10, D12a and D12b of tamnd/singularity-lean#673.
- Volume 9, Section 7.3: a new subsection on Theorem 7.3.12 inside an algebraic closure (#715). Lemma 7.3.17 gives a valuation ring of an algebraic extension real values. Proposition 7.3.18 proves that the completion of an algebraically closed field of rank one is algebraically closed, the last claim of (F6). Proposition 7.3.19 shows that the completion $\Omega'$ of an algebraically closed $\bar F$ over $F$ is a field $\Omega$ of Section 7.2. Definition 7.3.20 and Proposition 7.3.21 show that $F$ has an analytic completion if and only if $d = m + 1$. Theorem 7.3.22 proves HR($F$) for $d \le m$ with the henselization inside $\bar F$, by Krasner's argument, with no comparison of henselizations. Lemma 7.3.6 gets a new part 1, a distance bound over an algebraically closed field by the logarithmic derivative, and the proof of Proposition 7.3.7 now uses it in place of Kaplansky's pCs. The Lean lines in Sections 6.6, 7.1, 7.2, 7.3 and 7.9 point to the boxes B3a, B6a, B6b and B6d of tamnd/singularity-lean#673 and to tamnd/singularity-lean#945.
- Volume 9, Sections 5.11 and 5.12: a referee pass on Corollary 5.12.4, part 1, and its chain (#715, item C22). Lemma 5.11.1, part 1, now proves that the residue field of $k(w_1, \dots, w_m)$ is $k$: for $P/Q$ of value $0$ the terms of least value of $P$ and $Q$ have the same monomial, so the residue is a quotient of two coefficients. New Remark 5.11.8 proves part 2 of Lemma 5.11.7 without the theorem of Ostrowski when the residue field is algebraically closed (a prime degree step has $e = q$, then Sylow chains and the purely inseparable chain). Theorem 5.11.8, Proposition 5.11.9 and Remark 5.11.10 are now Theorem 5.11.9, Proposition 5.11.10 and Remark 5.11.11. Corollary 5.12.4, part 1, says that $K_0 = k(u_1, \dots, u_m)$ does not contain $y$. The Status and Lean lines record the check and box L2 of tamnd/singularity-lean#673.
- Volume 9, Section 7.5: a new subsection on the property M of $k(x, t)$ for a field of the Setting. Lemma 7.5.43 bounds the index of the value group in a finite extension. Proposition 7.5.44 states the named Lean hypothesis `RationalM` in plain mathematics and proves it from Theorem 7.5.30: the elements $x, t$ are algebraically independent, $k(x, t)$ is in Setting RF, and its value group has a finite index in $\Gamma_F$, so it is not finitely generated. Section 7.9 points to it. The Lean proof is box R1 of tamnd/singularity-lean#673, in progress.
- Volume 9, Section 7.4: Theorem 7.4.27, part 2, in the Frobenius form. If (UP$_m$) holds, $d(L) = m + 1$, HR($L$) holds and $g \in L \setminus L^p$, then HR($L^p(g)$) holds. The proof goes through Theorem 7.4.9, Lemma 7.4.1, part 3, (UP$_m$) moved by the Frobenius map, the closure $\hat L^p(g)$ of $L^p(g)$, and Lemma 7.4.1, parts 1 and 2, over $L^p$. The root form stays in part 2. The proof of part 4 now climbs the tower with $E_{j-1}^p = E_j^p(t^{p^j})$ and Lemma 7.4.12, part 4. It uses only Proposition 7.4.23, Theorem 7.4.19 for $d = m + 1$, Lemma 7.4.21, part 2, Lemma 7.4.12 and part 2. A new paragraph says why it does not use Proposition 7.4.28, part 5: that part rests on Theorem 3.47.2, case (a), for a value group that is not finitely generated, and the project knows no source for that case. The proof of Lemma 7.4.1, part 3, writes out the expansion in a $p$-basis. Remark 7.4.34, the Status list and Sections 7.1 and 7.9 are updated. The Lean proof is boxes B7a to B7c of tamnd/singularity-lean#673, in progress.
- Volume 9, Chapter 11 (The proof of Target T7): Section 11.25 (The transfer along Hensel extensions), on route (b) of Section 11.24. For a finite separable extension $M/M_0$ of rank one the right form of "$M$ lies in the henselization of $M_0$" is that $M_0$ is dense in $M$, or that $M$ is generated by a simple Hensel root; the form "unique extension, immediate, no defect" forces $M = M_0$ (Lemma 11.25.1). The trace on $M$ of the henselization of a regular chart of $M_0$ is a regular chart of $M$, with the same parameters and derivations, and it approximates $M$ modulo each power of the maximal ideal (Lemma 11.25.2). The transfer theorem carries the statement of Definition 11.6.1 from $M_0$ to $M$, in each dimension, under local uniformization (LU) and a bounded depth hypothesis (BD) on the data of $M_0$ (Definition 11.25.3, Lemma 11.25.4, Theorem 11.25.5, Corollary 11.25.6). A value bound alone does not suffice (Example 11.25.9), and (BD) is not necessary (Example 11.25.10). Corollary 11.25.11 reduces $F^p(x + x^pz)$ and $F^p(x + x^py + x^{2p}z)$ to (BD) for $k(h, Y, Z)$, which is open (Problem 11.25.12). So the section gives no new field, no case of $\mathrm{MJ}_{\mathrm{ins}}$ and nothing unconditional in the cells 4 and 5. The identities were checked by a computer with sympy; this check is part of the project and is not an outside referee. Result of this project, not in a journal, and no outside referee has read the proofs. The solutions move to Section 11.26, with solutions to the five new exercises, and the status of Proposition 11.24.5 and Problem 11.24.6, the status lists of Sections 11.6, 11.9 and 11.10 and the introduction are updated. A referee check corrected the remark after Theorem 11.25.5 (Step 2 uses rank one), the remark on quadratic sequences after Corollary 11.25.6, the citation of Theorem 11.3.6 and the status of Lemma 11.25.1.
- Volume 9, Chapter 9 (The proof of Target T5): Section 9.31 (The removal lemma in every degree and the algebraic maximality of the Test 2 base). Lemma 9.31.1 shows that sums of powers of $\lambda$ have finitely many coincidences with the points $-\lambda^n$. Theorem 9.31.2 expands the end state of the reduction loop again at a deeper level and shows that case (c) never hides an Artin-Schreier image. Corollary 9.31.3 proves the removal lemma for polynomials in $Y$ of every degree, so Conjecture 9.22.35 is true. Lemma 9.31.5 and Theorem 9.31.6 extend it to the whole base $B_\Delta$. Corollary 9.31.7 shows that $h(k(u_1, u_2, w))$ is algebraically maximal for every algebraically closed $k$ of characteristic $2$, which answers Question 9.21.28 with yes and Question 9.20.33 with no. Corollary 9.31.8 shows, with Section 9.30, that every field of the Test 2 family lies in cell 3 and has M, that none lies in (O2), and that Question 3.59.23 has the answer yes. Example 9.31.9 works out degree 7. Remarks 9.31.10 and 9.31.11 treat the scalars and the odd points. Example 9.31.12 and Remark 9.31.13 show that the sequence $\lambda^{2n}$ gives a base with an immediate purely inseparable extension. The results come from the round 25 research notes and two referee reports on them. None is in Lean.
- Volume 9, Section 12.18 (Finite sets of valuations): $\mathrm{LU}^{\rm reg}$ for Abhyankar valuations of rank 2, from the research note on $\mathrm{LU}^{\rm reg}$ in rank 2 and its referee report (#736). Theorem 12.18.43 now describes the local ring at the new center. New Statements 12.18.51 to 12.18.69 prove $\mathrm{LU}^{\rm iso}$ when the center of the coarsening of rank 1 is a divisor (Theorem 12.18.61), the center of the valuation or a singular point (Corollary 12.18.67), or a regular point at which the coarsening is monomial (Theorem 12.18.66), with the toric step in rank 2 (Lemmas 12.18.55 to 12.18.57) and the étale lifting criterion (Proposition 12.18.63). Given the embedded resolution of surfaces [CJS20, Theorem 0.2] (Hypothesis 12.18.70), Statements 12.18.71 to 12.18.74 prove $\mathrm{LU}^{\rm reg}$ when the coarsening is divisorial (Theorem 12.18.72) and solve Problem 12.18.50 (Corollary 12.18.73). New Problem 12.18.75 (monomialization by monoidal transforms with regular centers) and Proposition 12.18.76 reduce the rest of rank 2 to it. Problem 12.18.49, Remark 12.18.48, the open core and Conjecture 12.18.32 are rewritten. New worked Example 12.18.77, Exercises 14 and 15, and Status lines. The proofs are new, and one referee has checked them. The chapter introduction is updated.

### Changed

- Volume 9, Section 9.5: the Lean lines of Theorem 9.5.32, part 4, and of Corollary 9.5.33 for each side of the tower (tamnd/singularity-lean#975).
- Volume 9, Sections 9.1 and 9.5: the Lean lines of Definition 9.1.1, Lemma 9.1.2, parts 1 and 2, and Lemma 9.1.3 (tamnd/singularity-lean#966), and of Theorem 9.5.32, part 2, in the data of Target T5.
- Volume 9, Sections 9.5 and 9.13: the Lean lines of Definition 9.5.30, Lemma 9.5.31, Theorem 9.5.32, parts 1 to 3 (tamnd/singularity-lean#947), and Theorem 9.13.1, parts 1 to 5 (tamnd/singularity-lean#961). Theorem 9.5.32, part 4, and Corollary 9.5.33 are not in Lean.
- Volume 9, Sections 7.5, 7.11 and 7.12: the route of Theorem 7.12.7 no longer uses H4. Lemmas 7.12.13 and 7.11.97 use Lemma 6.7.3 in the place of Lemma 7.11.93, part 3, and Theorem 7.12.17 now has the proof by Theorem 6.7.4 first. Theorems 7.12.7 and 7.12.17 and Proposition 7.12.19 assume H1, H2, H3 and H5. H1 lists the quoted inputs of Lemma 7.5.21 and Proposition 7.5.22, H2 cites Proposition 7.5.34, and the labels (H1) to (H6) of Section 7.5 are now (Hen1) to (Hen6).
- Volume 9, Sections 3.55, 6.2, 6.7, 6.8, 6.9, 7.2, 7.4, 7.5, 7.9, 7.12 and 9.4: the Lean lines record tamnd/singularity-lean#861, tamnd/singularity-lean#889, tamnd/singularity-lean#941, tamnd/singularity-lean#942, tamnd/singularity-lean#943 and tamnd/singularity-lean#944 (#715). The embedding of Proposition 7.5.34 (Proposition 3.50.5) is in Lean as `Singularity.T7GoodRing.goodRingLeHenselization`, with no named hypothesis, and Hypotheses 7.12.1 and 7.12.2 and Section 6.7 now say so. Proposition 7.2.14 (6.8.11) and both directions of Theorem 7.2.15 (6.8.12) are in Lean. Theorem 7.4.19 for $d = m + 1$ and Proposition 7.4.25 are stated in Lean with Theorem 3.52.6 supplied (`Singularity.T3PerturbDischarged`), so only the quoted theorems of Temkin and of Knaf and Kuhlmann stay as named hypotheses. The basic facts of Hypothesis 7.12.5 (Lemma 3.45.5, part 2, Lemma 3.55.6, part 4, and Lemma 6.2.1) are in Lean. Lemma 9.4.2 is the case of one generator of `Singularity.T3DistanceBound.isAnalyticBound_of_distance`.
- Volume 9, Sections 3.59, 9.20, 9.21, 9.22 and 9.23: the status lines and open lists of Questions 3.59.23, 9.20.33, 9.21.28, 9.22.36 and 9.23.27 and of Conjecture 9.22.35 now point to Section 9.31. Conjecture 9.22.35 is proved, Questions 3.59.23, 9.20.33 and 9.21.28 are answered, and Questions 9.22.36 and 9.23.27 are open only in their literal form.

## [0.13.11] - 2026-12-04

### Added

- Volume 9, Chapter 9 (The proof of Target T5): Section 9.28 (Condition (P) and a negative answer to the dominant index question). Over a henselian base inside $H$ each Artin-Schreier class is trivial, ramified or a defect class (Lemma 9.28.1), and the parity condition (Odd$^*$) is equivalent to (Odd) (Proposition 9.28.6). A representative that is odd dominant forces a class of $N_1$ with no odd element (Theorem 9.28.10), so (P1) holds when $\lambda_1 = \infty$. For the $t_1$ of Proposition 4.4.5 the class of $t_1$ is a defect class (Lemma 9.28.14), and no representative of $D + \kappa w(t_2)^p$ with $\nu(\kappa) \notin p\Gamma$ is constant or has the dominant set $\{1\}$ (Theorem 9.28.19). Theorem 9.28.23 gives a defect step over $N_2$ of neither kind for every algebraically closed $k$, so Question 9.6.11 has a negative answer in both halves for the coordinate $t_2$ (Corollary 9.28.25); the step is henselian rational. The widened question with a change of generators is the question whether the class meets the generators of $N_2$ (Theorem 9.28.27); it holds for separated steps with a trivial or defect class (Corollary 9.28.30), and along the chain it gives T5-HR for $L_s$ under (G), (D) and (t) (Proposition 9.28.32). Independent pairs of t-elements are symmetric (Lemma 9.28.39); with this, (t) holds for the counterexample and T5-HR follows through the tame descent (Theorem 9.28.41), and (t) passes along each chain that satisfies (R*) at each step (Theorem 9.28.49, Corollary 9.28.50). The widened question holds for steps with a dominant first level defect part (Proposition 9.28.45, Example 9.28.46), with three cases left at one step (Proposition 9.28.47). The boundary $\mu^* = 0$ occurs with a step of neither kind (Theorem 9.28.51), which answers Question 9.28.37. One inseparable step is henselian rational over a generating pair if and only if $b \in M^p[V']$ (Proposition 9.28.52); the general case is Question 9.28.53. Result of this project, not in a journal, and no outside referee has read the proofs. The new statements are not in Lean.
- Volume 9, Chapter 9: Section 9.6 records the negative answer to Question 9.6.11 in its status and in the closing lists. Section 9.26 points to Section 9.28: the introduction, the status of Theorem 9.26.25 ((P) is false in general, part 2 stays true), Remark 9.26.27 (the first bullet now says "at the first level", and the candidate paragraph is replaced), and the closing sections.

## [0.13.10] - 2026-12-04

### Added

- Volume 9, Section 12.18 (Finite sets of valuations): $\mathrm{LU}^{\rm reg}$ for each Abhyankar valuation of rank 1, from the research note on $\mathrm{LU}^{\rm reg}$ and its referee report (#736). New Definition 12.18.34 ($\mathrm{LU}^{\rm iso}$), Lemmas 12.18.35 to 12.18.40, Theorem 12.18.41 ($\mathrm{LU}^{\rm iso}$ for rank 1 and rational rank 4, by one blowup of an $\mathfrak{m}_x$-primary monomial ideal and one normalization, with Zariski's Main Theorem at the center), Remark 12.18.42, Theorem 12.18.43 ($\mathrm{LU}^{\rm iso}$ for each Abhyankar valuation of rank 1, in any characteristic), Corollary 12.18.44 (a second proof of Proposition 12.18.14), Theorem 12.18.45 ($\mathrm{Sim}$ and $\mathrm{SimLU}$ for one valuation with local uniformization, finitely many Abhyankar valuations of rank 1 and coarsenings), Theorem 12.18.46 (Problem 12.18.33 is solved), the worked Example 12.18.47, Remark 12.18.48, Problem 12.18.49 ($\mathrm{LU}^{\rm reg}$ in rank at least 2, split into the cases (a), (b1) and (b2)) and Problem 12.18.50 (the new smallest test for two valuations). The referee fixes are applied. Problems 12.18.30 and 12.18.31, Conjecture 12.18.32 and the list of known cases now say that $\mathrm{LU}^{\rm reg}$ is known for each Abhyankar valuation of rank 1. Exercises 11 to 13 are new. The Lean lines name the results of tamnd/singularity-lean#930 and #940. The introduction of Chapter 12, Sections 3.67, 12.8 and 12.10 point to the new results.
- Volume 9, Section 3.52: a second proof of Theorem 3.52.6 (the perturbation of generators), after the first proof. It follows the Lean proof of tamnd/singularity-lean#932, tamnd/singularity-lean#934 and tamnd/singularity-lean#935 in eleven claims, each with its Lean declarations. Each derivation of $k(\zeta', \zeta)$ over $k(\zeta')$ is zero, by the Hasse derivatives of $k(\zeta)$ and the density of $k(\zeta)$ in its henselization, so the extension is separable, and a conjugate argument over $h_L(k(\zeta'))$ (the rigidity step) puts each $\zeta_j$ in $h_L(k(\zeta'))$. The second proof uses no completion and no Newton iteration, and it uses the bound only on $k(\zeta)$. The Lean line of Theorem 3.52.6 and the Status list are updated.
- Volume 9, Chapter 9 (The proof of Target T5): Section 9.27 (The derivation test on the gap steps of the FIN chain). The type of a gap step is a function of its base, an abstract mixed configuration, $d/dt_2$ on the gap steps with the jump bound $(p - 1)|d|$ and its sharpness, the exact constant on finite pieces and Lemma R in Hasse-Taylor form, $\Lambda_2 < \delta_2$, the Euler derivations, the level-$q$ dichotomy with the open questions (MS1) and (MS2), and the proof that $F'_q$ is not dense in $F$.
- Volume 9, Chapter 9 (The proof of Target T5): Section 9.29 (The inseparable descent and dependent Artin-Schreier defects on (O2)). The closure of $F'_p$ is the kernel of $\partial_1$, the distance $\rho_q$ is never attained, the perturbation window of width $W_q \le \varepsilon_0$, the inseparable descent at the level $p$ as the ascent of M along a dependent Artin-Schreier defect extension $F/E_\sigma$ with the correct citations of [Kuh10b], the construction at each level $q$, the question whether the window is open, the uniform estimate under FIN as regime (i), a Hahn field model of growing Frobenius heights with the corrected metric statement, and the reason to drop the route through $F'_q$.
- Volume 9, Chapter 11 (The proof of Target T7): Section 11.24 (The one-generator fields), on Problem 11.23.12 for the fields $F^p(h)$ of index $p^2$ with $p$ odd. A twisted curve element $W = (h^p - X)/h^{p^2}$ replaces $Y$ in Lemma A of Section 11.23 (Lemma 11.24.1), and this gives a surface system for $F^p(x + A(X)R)$ with $A(T) = T^ia(T)$, $i \ge 1$, $a(0) \ne 0$ and $R$ a uniformizer of the curve, for $F^p(x + x^{ip}y^e)$ with $e \mid ip - 1$, and for $F^p(x + A(X)y, z)$ of index $p$ when $y^N\psi \in k[[y^p]]$ (Theorem 11.24.2). So $F^p(x + x^py)$ is settled for each pair and each odd $p$ (Corollary 11.24.3), with a worked example for $F^3(x + x^3y)$. Proposition 11.24.5 shows where the tower and the normal forms stop, and it gives an obstruction for the natural surfaces of $F^p(x + x^pz)$ with $N \ge 2$ and of $F^p(x + x^py, z)$ with $y^N\psi \notin k[[y^p]]$. A surface system needs a purely transcendental field, and the section notes that some $F^p(h)$ may fail this. These fields stay open (Problem 11.24.6), so $\mathrm{MJ}_{\mathrm{ins}}$ is not proved, not even at the level $p$, and the section gives no new case of local uniformization or of Target T7. The identities and value bounds were checked by a computer; this check is part of the project and is not an outside referee. Result of this project, not in a journal, and no outside referee has read the proofs. The solutions move to Section 11.25, with solutions to the five new exercises, and the status of Problems 11.20.11, 11.21.13 and 11.23.12, the status lists of Sections 11.6, 11.9 and 11.10 and the introduction are updated.

### Changed

- Volume 9, Chapter 12 (The patching statement): the Lean lines and the Status lines of Sections 12.1, 12.6, 12.7, 12.8, 12.9, 12.13, 12.14 and 12.15, the introduction of the chapter and the status page record tamnd/singularity-lean#917, tamnd/singularity-lean#922 and tamnd/singularity-lean#938 (#736). Box E9n proves the theorem of Nagata for the models of Zariski with no hypothesis (`Singularity.T8Nagata.nagataCompactification`), and `Singularity/Valuation/T8BridgeNagataFree.lean` removes the hypothesis of Nagata from the Lean theorems of Target T8. So `Singularity.T8BridgeNagataFree.patchFourAlgClosed_of_kernels` and `Singularity.T8BridgeNagataFree.patchFour_of_kernelsProj_allFields` have only the older Lean forms of K1 and K2 as hypotheses. The faithful kernels `Singularity.WeakPrincipalizationFourQP` (Definition 12.7.10) and `Singularity.T8KernelsQP.KernelTwoProjective` (Conjecture 12.8.19) close the gaps 1 and 2 of Section 12.9. `Singularity.T8KernelsQP.kernelTwoProjective_iff` shows that, given Step 5, the faithful K2 is equivalent to $\mathrm{Fund}_4$. The faithful route `Singularity.T8KernelsQP.patchFour_of_kernelsQP_allFields` uses no theorem of Nagata, but it needs the projective bridge `Singularity.T8KernelsQP.WeakPrincipalizationProjBridge`. The bridge is known mathematics (Lemmas 12.7.6 and 12.7.7), and it is open in Lean because Mathlib has no blowups. K1 and K2 stay open, so Target T8 stays open.

## [0.13.9] - 2026-12-04

### Added

- Volume 9, Chapter 12 (The patching statement): Section 12.18 (Finite sets of valuations), the open core of the kernel K2 (#736). For a finite set $N_0$, $\mathrm{Fund}_4(N_0)$ is simultaneous local uniformization over the normalized join (Proposition 12.18.2), and for all pairs it is equivalent to an affine statement $\mathrm{SimLU}(N_0)$ (Theorem 12.18.5). For two valuations the mixed case is the whole case (Corollary 12.18.6). Coarsenings and divisorial valuations can be added for free (Propositions 12.18.8 and 12.18.9). Lemmas 12.18.10 and 12.18.11 and Example 12.18.12 show where the argument for one valuation stops. A relative form $\mathrm{LU}^{\rm reg}$ of local uniformization (Definition 12.18.13) holds for divisorial valuations (Proposition 12.18.14), gives the finite form (Theorem 12.18.15), and follows from $\mathrm{Fund}_4$ (Proposition 12.18.16). For two valuations the chain criterion needs only one component of the fundamental locus (Proposition 12.18.18). Relative strong factorization holds for iterated monoidal transforms (Proposition 12.18.19), which answers Exercise 8 of Section 3.25. Finitely many monomial valuations in one system of coordinates (Proposition 12.18.22), and finitely many valuations of rank 1 and rational rank 4 with any value groups (Theorem 12.18.27, through Lemmas 12.18.21 and 12.18.23 to 12.18.26), satisfy the finite form, with a worked example (Example 12.18.28). Corollary 12.18.7 gives Abhyankar valuations with isomorphic value groups from Theorem 1.4 of the unpublished preprint arXiv:math/0304159v1 of Knaf and Kuhlmann. It is not a published theorem, and Lemma 6.2 of the preprint has an unjustified step. Problems 12.18.30, 12.18.31 and 12.18.33 and Conjecture 12.18.32 state the open core. The citations of Knaf and Kuhlmann are split between the published paper (Ann. Sci. ENS 38 (2005)) and the preprint, and the Generalized Stability Theorem is cited as [KK05, Theorem 3.1] with [Kuh10]. The proof of Theorem 12.18.27 is new in this handbook and has had one independent check. No outside expert has read it yet. The statements are not in Lean.
- Volume 9, Chapter 11 (The proof of Target T7): Section 11.23 (The mixed inseparable subfields). It frees the surface of Section 11.21 from the generators $x, y, z$ by stating the data of the construction as a surface system: two elements $\sigma, \tau$ with $\sigma = u_{j_0}A$ and $\tau = u_{j_0+1}^{q_1}B$ in $\hat K$, a uniformizer $s = \sigma^r\varepsilon$, and a transversal generator that is a series in $s$ (Definition 11.23.1). A surface system runs the sequence of Section 11.21 from the stage $j_0$ with the same bound $C_{q_1}$ (Lemma 11.23.2) and gives the statement of Definition 11.6.1 for the field it generates, by the proof of Theorem 11.21.9 (Theorem 11.23.3). Three Frobenius computations build a surface system for $h = xP + Q$: Lemma 11.23.4 for $q \mid n$ or $p \nmid n$, Lemma 11.23.5 for a residual generator in the curve with a repair series $\Phi$, and Lemma 11.23.6 for the separable case $q_1 = 1$. Theorem 11.23.7 proves the statement of Definition 11.6.1 for the fields $k(h, Y, \zeta)$ and $k(h, s, \zeta)$, Corollary 11.23.8 for the fields $F^p(xP + Q)$ with $p$ odd and $P, Q \in k(y, z)$ and $P \ne 0$, for example $F^p(x)$, $F^p(xz)$ and $F^p(z + cx)$, which answers the fields $F^p(z + cx)$ of Problem 11.21.13, part 3, for odd $p$, and Corollary 11.23.9 for all the monomial subfields of index $p$ and $p^2$ with $p$ odd, of which there are $(p^3 - 1)/(p - 1)$ of each. A monomial field is a field generated over $k$ by monomials $x^ay^bz^c$ with $a, b, c \in \mathbb{Z}$. Theorem 11.23.3 also gives the field $F^p(x^2 + y)$ for odd $p$. Proposition 11.23.10 shows that for a field of index $p$ the derivations of $F$ alone miss elements of $M \setminus M^p$. The worked example is $F^3(x)$ (Example 11.23.11). Most fields for $p = 2$, for example $F^2(x)$ and $k(x^2, y, z)$, the fields with an exponent of the wrong divisibility for $q \ge p^2$, and the fields with no known surface system, for example $F^p(x + x^py)$ and $F^p(x + x^py, z)$, stay open (Problem 11.23.12). So for no pair does the section prove the statement for all the fields $M$ with $F^p \subseteq M \subseteq F$, and it does not prove $\mathrm{MJ}_{\mathrm{ins}}$ at any level. Local uniformization for these pairs is already known (Corollary 11.20.7, part 1, [CP08], [CP09]), so the section gives no new case of it, and the value is the method. The explicit identities and the monomial count were checked by a computer; this check is part of the project and is not an outside referee. Result of this project, not in a journal, and no outside referee has read the proofs. The solutions move to Section 11.24, with solutions to the five new exercises, and the status lists of Sections 11.6, 11.9, 11.10, 11.20, 11.21 and 11.22 and the introduction are updated.

### Changed

- Volume 9, Sections 3.25, 3.67 and 12.8: open item 6 and Remark 3.67.17, part 3(b), of Section 3.67 point to Section 12.18. Exercise 8 of Section 3.25 points to Proposition 12.18.19. Definitions 3.25.8 and 12.8.16 now say that the second composite may be empty. Section 12.8 points to Section 12.18 where it discusses the finite form of $\mathrm{Fund}_4$.
- Volume 9, Sections 3.52, 6.9, 7.4 and 7.9 and the introduction of Chapter 7 (The proof of Target T3): the Lean lines and the Status lines record tamnd/singularity-lean#923, tamnd/singularity-lean#928, tamnd/singularity-lean#929, tamnd/singularity-lean#931, tamnd/singularity-lean#932, tamnd/singularity-lean#934 and tamnd/singularity-lean#935. Theorem 3.52.6 (the perturbation of generators) is proved in Lean by `perturbationOfGenerators_holds`, with no named hypothesis and with no completion (tamnd/singularity-lean#932, tamnd/singularity-lean#934, tamnd/singularity-lean#935), so the statement `PerturbationOfGenerators` that Section 7.4 uses is proved in Lean. Part 3 of Lemma 3.52.5 is in Lean in the form for polynomials, and Lemma 3.52.8 is in Lean for series over a valued field (tamnd/singularity-lean#931). Theorem 7.4.19 in the case $d = m + 1$ is proved under the named hypotheses `TemkinSplitDisc` and `KnafKuhlmannTrivialBase` (tamnd/singularity-lean#923, tamnd/singularity-lean#928), and Proposition 7.4.25 is proved in full under the named hypothesis `KnafKuhlmannTrivialBase` (tamnd/singularity-lean#929). The Lean line of Lemma 7.4.12 adds claims of parts 1 and 5 for $F_n = F(u)$ (tamnd/singularity-lean#923). The case $d \le m$ of Theorem 7.4.19 is not in Lean, and no field of `T3Hypotheses` is discharged.
- Volume 9, Sections 3.52, 7.5, 7.9 and 7.12: Lemma 3.52.1, parts 0, 2 and 4, Lemma 3.52.9 and Lemma 3.52.10 get Lean lines (tamnd/singularity-lean#912, tamnd/singularity-lean#870, tamnd/singularity-lean#889) in place of "not in Lean". Proposition 7.5.27, the box lists of Section 7.9 and Remark 7.12.24 record tamnd/singularity-lean#937, the link of box D6 from an admissible sequence to the toric chart, with Lemma 7.5.20 as a hypothesis on the coefficients.

## [0.13.8] - 2026-12-04

### Added

- Volume 9, Chapter 9 (The proof of Target T5): Section 9.5 (The step of algebraic type and the exchange) has a new part on towers of additive moves, for block (a) of box G8 (the termination of the alternating exchange). An isoclinic additive polynomial is an additive polynomial whose nonzero roots all have one value, the slope (Definition 9.5.30). A root $s \notin L$ of $A(X) - r$ over a henselian field $L$ with $L(s)/L$ immediate has a value below the slope, and $\nu(r) = q\nu(s)$ (Lemma 9.5.31). So along a tower of such moves inside $F^h$ the $p$-adic order of the value of the generator in the free group $\Gamma$ decreases strictly, and a tower that starts at a generator of nonzero value has at most $\operatorname{ord}_p\nu(s_0)$ moves (Theorem 9.5.32). With coefficients in $K_0$ and slopes bounded below by some $\beta > 0$, an infinite tower needs a generator in the closure of $K_0$ (Theorem 9.5.32, part 4, from Theorem 9.13.1). Corollary 9.5.33 applies this to alternating towers that start at $(k(x, t_1), k(x, t_2))$ with $\lambda_1, \lambda_2 < \infty$. Remark 9.5.34 lists the cases where the argument stops: constants after the first move, polynomials that are not isoclinic additive, slopes that tend to $0$, and the question whether the polynomial of the exchange is additive. Box G8 and Target T5 stay open. Result of this project, not in a journal, and no outside referee has read the proofs. The new statements are not in Lean.
- Volume 9, Chapter 9 (The proof of Target T5): Section 9.24 (The approximate Frobenius grading and the algebraic type at the second level). The grading of $N_1$ in the basis $x^at_1^j$ holds with the sharp constant $(p - 1)(\lambda_1 - \nu(t_1))$ exactly when $\lambda_1 < \infty$; the grading of $N_2$ is equivalent to $[\hat F : \hat F^p] = p^{m+2}$, holds on (O2) and fails on (O1-K). The termination of the algebraic type has content only on cell 4, follows from the second level exchange, and for $\tau = 2$ means the henselization of a field of cell 2. Relative to Theorem 4.1.2, every finite immediate extension of $N_1$ is henselian rational, and the purely inseparable step reduces to the separable one over another base. For $\tau = 2$, Target T5-HR with $\lambda_2 < \infty$ follows from the separable statement on cell 2 and the termination on cell 4. Lemma 9.24.15 and Propositions 9.24.18 and 9.24.19 are in Lean (tamnd/singularity-lean#914).
- Volume 9, Chapter 9 (The proof of Target T5): Section 9.25 (Dependent and independent defects in the FIN chain, and the second level grading). In rank one an immediate Artin-Schreier extension is independent exactly when its distance is $0$ (Definition 9.25.3, Lemmas 9.25.2 and 9.25.4), every such step over a perfect base is independent (Proposition 9.25.5), a dependent step has an immediate purely inseparable partner (Proposition 9.25.6), and the conjugate gap does not depend on the element (Proposition 9.25.7, Corollary 9.25.8). The gap step of the FIN chain over $U^r$ obeys an exact affine law whose constant gives its type (Lemma 9.25.9, Theorem 9.25.11, relative to [Ax70], with Remarks 9.25.10 and 9.25.12 and Corollary 9.25.13). The gap of $F_*$ on side 1 is dependent (Example 9.25.14), a derivation test gives dependence (Lemmas 9.25.15 and 9.25.16), and both types occur in a model (Proposition 9.25.17, Example 9.25.18); Proposition 9.25.19 says what each answer gives. For statement (b): second generators and approximation types (Remark 9.25.1, Lemmas 9.25.20 and 9.25.21, Propositions 9.25.22 and 9.25.24, Corollary 9.25.23, Example 9.25.25, Question 9.25.26, Remark 9.25.27, not refereed). An embedding test for $H$ (Lemma 9.25.28, Proposition 9.25.29, Theorem 9.25.30, Remark 9.25.31). AFG_2 and FIN (Definition 9.25.32, Lemmas 9.25.33, 9.25.34 and 9.25.37, Corollary 9.25.35, Propositions 9.25.36 and 9.25.38, Theorem 9.25.39 on the closure of $S_L$, Remark 9.25.40, Question 9.25.41, Theorem 9.25.42 reducing the implication from AFG_2 to FIN to Question 9.25.41, Remark 9.25.43).
- Volume 9, Chapter 9 (The proof of Target T5): Section 9.26 (The tame descent and the dominant index question at the second level). It names the transcendental approximation type of a coordinate as the only property of the monomial base that the tame descent uses (Remark 9.26.1, Definition 9.26.2). The type of $t_2$ passes between $N_1$ and its algebraic extensions in the form of pseudo Cauchy sequences (Proposition 9.26.5), polynomials in a t-element are t-elements (Proposition 9.26.6), and the type of an Artin-Schreier generator is a distance equation (Proposition 9.26.8). The tame descent of Proposition 4.6.2 holds over every henselian base when the coordinate has the type (Lemma 9.26.10, Theorem 9.26.11, Corollaries 9.26.13 and 9.26.14), and a Galois invariant Artin-Schreier class descends (Lemma 9.26.15). On Question 9.6.11: representatives of degree less than $p$ give a positive answer (Proposition 9.26.18), the obstruction (O0) is resolved (Corollary 9.26.20), (H2) of Corollary 9.6.17 is equivalent to its conclusion (Proposition 9.26.21), and a peeling process answers the question under the hypotheses (P1) and (P2), $\mu^* < 0$ and attainment (Theorem 9.26.25, Proposition 9.26.26), which are open. The condition $\mathrm{HR}^t(L)$ gives T5-HR for $L$ (Propositions 9.26.29 and 9.26.30). Section 9.6 gets pointers to Section 9.26.

### Changed


## [0.13.7] - 2026-12-04

### Added

- Volume 9, Chapter 9 (The proof of Target T5): Section 9.23 (Hahn embeddings of the completion and the polynomial removal lemma). The henselization, its algebraic closure and the completion of each datum of T5 have valued embeddings over $K_0$ into $k((t^{\mathbb{Q}\Gamma}))$ (Theorem 9.23.1), and the henselization and the completion embed into $k((t^{\Gamma[1/p]}))$ by Kaplansky's uniqueness theorem (Theorem 9.23.3). These embeddings keep every invariant of the chapter (Corollary 9.23.5). An explicit field $h(k(x, c))$ inside $k((t^\Gamma))$ has two maximal immediate extensions that are not isomorphic over it, with a dependent Artin-Schreier defect (Proposition 9.23.8). The results on monomial towers of Sections 9.17 to 9.19 hold in every henselian field with value group $\Gamma$ and residue field $k$ over $K_0$ (Proposition 9.23.9). The henselization embeds into $k((t^\Gamma))$ on cells 1 to 3 (Proposition 9.23.10), and Question 9.23.11 asks about cell 4. Remark 9.23.14 gives a repaired text for Remark 9.19.16(b)(3). For the Test 2 base, a sharpened reduction loop (Proposition 9.23.20) and an analysis of its pushes (Proposition 9.23.25) prove the removal lemma for polynomials of degree at most $6$ in $Y = u_1^{-1}w$ (Theorem 9.23.26). Question 9.23.27 states the remaining case.
- Volume 9, Chapter 11 (The proof of Target T7): Section 11.22 (The monomial Jacobian statement for pairs of dimension four). It moves the method of Sections 11.19 to 11.21 to the pairs $F = k(x, y, z, w)$ of Definition 11.22.1, with $z \mapsto y^N\psi$ and $w \mapsto y^{N'}\chi$ over the surface of Section 11.18. These pairs lie in $\mathcal{C}(4, k)$ with the value group $\mathbb{Z}[1/2]$ and $s = 3$, so in the cell 5 (Proposition 11.22.2). A chart lemma with two refinable transversal parameters (Lemma 11.22.3) gives the conclusion of $\mathrm{MJ}$ for the field $M = F$, every affine model and every $f \notin F^p$ (Theorem 11.22.5). Admissible systems with a lattice basis (Definition 11.22.7, Lemma 11.22.8) give the statement of Definition 11.6.1 for the subfields $k(x^{q_1}, y^{q_2}, z^{q_3}, w^{q_4})$ with $q_1$ odd and $\gcd(q_2, Nq_3, N'q_4) = 1$ and, for odd $p$, the infinitely many fields $F^p(az + bw)$ (Theorem 11.22.11, Corollary 11.22.12). Proposition 11.22.14 shows that $F^p(z + cx)$, $F^p(z + xw)$, $F^p(xz)$, $F^p(x)$ and, for $p = 2$, all fields without $x$ have no admissible system, and Problem 11.22.15 states what stays open. Local uniformization for these pairs is elementary (Corollary 11.22.6), so the value is the method. Result of this project, not in a journal, and no outside referee has read the proofs. A referee check recomputed the section by hand, found no error in the main proofs, corrected the Status of Problem 11.22.15, made part 2 of that problem exclude the fields of Theorem 11.22.11, and added that Theorem 11.22.5 alone feeds no step of Proposition 11.6.2. The solutions move to Section 11.23, with solutions to the five new exercises, and the status lists of Sections 11.6, 11.9 and 11.10 and the introduction are updated.
- Volume 9, Chapter 12 (The patching statement): Section 12.17 (the kernel K6). It states K6, K6 over each field and K6 on a regular base exactly (Definition 12.17.1), with their relations (Proposition 12.17.2). K6 for the blowups of ideals on regular 4-folds gives the kernel K1 (Proposition 12.17.3), so K6 would give K1 from regular modifications (Corollary 12.17.4). The section lists what is known in characteristic 0 and in dimension at most 3, and why alterations say nothing. It proves the reductions: the isomorphism locus and localization (Lemma 12.17.5), open sets and the normalization (Lemma 12.17.6), local and global resolutions (Lemma 12.17.7), isolated singular points (Proposition 12.17.8) and a disconnection lemma (Lemma 12.17.9). K6 is equivalent to a local statement C1 and a gluing statement C2 (Theorem 12.17.13). Remark 12.17.14 checks [Cut09, Section 17] in dimension 4 and isolates two open problems, O1 and O2. Remark 12.17.15 explains why the method of Hironaka does not work with K1, and Example 12.17.16 shows that the blowup of $(x^n, y, z, w)$ in $\mathbb{A}^4$ is singular. Conjecture 12.17.17 states the open core.

### Changed

- Volume 9, Sections 6.2, 6.6, 6.8, 6.9, 6.11, 7.2 to 7.5, 7.7, 7.9 and 7.12 (The proof of Target T3): the Lean lines and the Status lines now record the Lean work of tamnd/singularity-lean#673 that the handbook did not name yet. New Lean lines name the theorems for Lemmas 7.2.8 and 7.2.10, Theorems 7.2.9 and 7.2.12, Proposition 7.2.11 and Corollary 7.2.13 (tamnd/singularity-lean#789, tamnd/singularity-lean#800, tamnd/singularity-lean#811), for Lemmas 7.3.1, 7.3.3, 7.3.6 and 7.3.10, Theorem 7.3.4 and Proposition 7.3.7, for Lemmas 7.4.1, 7.4.3, 7.4.4 and 7.4.10, Theorems 7.4.2, 7.4.5 and 7.4.9 and Corollary 7.4.7 (tamnd/singularity-lean#775 and the PRs after it), for Lemmas 7.5.24, 7.5.26 and 7.5.28 and Proposition 7.5.27, and for Lemma 7.7.6 and Theorem 7.7.7. Proposition 7.4.18 is in Lean in full (tamnd/singularity-lean#916), with Steps 2 and 6 through Lemma 3.45.11 and Lemma 3.52.1, parts 0, 2 and 4, for henselizations in $\Omega$ (tamnd/singularity-lean#912), and Steps 3 and 4 (tamnd/singularity-lean#913). Lean does not join it to Theorem 7.4.19 or to Proposition 7.4.25. The pointer statements of Sections 6.6, 6.8, 6.9 and 6.11 now have Lean lines that name the theorems of the matching statements of Sections 7.2 to 7.4, and Lemmas 6.2.1 and 6.2.3 name tamnd/singularity-lean#811, tamnd/singularity-lean#836 and tamnd/singularity-lean#846. The mathematics does not change.
- Volume 9, Section 3.59 and Chapters 9 and 14 (The proof of Target T5): Theorem 3.59.14, part 4, has a Lean line. It is box G4 of the Lean plan of Target T5, proved in tamnd/singularity-lean#921 by `Singularity.T5SettingSMain.SettingS.hasPropertyM_adjoin_root`, `Singularity.T5SettingSMain.SettingS.hasPropertyM_adjoin_root_of_mem_henselization` and `Singularity.T5SettingSMain.hasPropertyM_adjoin_root_secondLevel`. A short paragraph after the proof says that the Lean proof takes M($k(x, \eta)$) from Theorem 3.47.2, part 3, and asks that $E/k(x)$ is immediate in Setting S. Sections 9.1, 9.5 and 9.7, the chapter introduction, the dimension four table of Section 9.7 and Sections 14.1 and 14.8 now say that boxes G1 to G7 are proved in Lean (tamnd/singularity-lean#886, #865, #898 and #921) and that only box G8, the second level exchange, is open. Part T5-R in the algebraic case, Part T5-HR, Target T5 and $\mathrm{Res}(p, 4)$ stay open.
- Volume 9, Chapter 12: Remark 12.7.5, items 1 and 5, now summarize the check of [Cut09, Section 17] in dimension 4 and [CP19, Remark 1.4], say that $\mathrm{Princ}_4$ and $\mathrm{Res}_4^{\rm pr}$ are not claimed to give K6, cite the Lean statement `Singularity.T8KernelSix.KernelSix`, and point to Section 12.17. Section 12.1 now says that Lean states K6 over each field in the stronger form `Singularity.T8KernelSix.KernelSixAllFields`.

- Volume 9, Chapter 12 (The patching statement): Section 12.16 (Weak principalization in dimension four), new cases of K1 (#736). Over each field, the strong form holds when one of the two divisors is regular near their intersection, by the embedded resolution of surfaces of Cossart, Jannsen and Saito and Lemma 12.7.26 (Theorem 12.16.14). Blowups that respect the order reduce a pair to this case (Proposition 12.16.15), and Example 12.16.16 shows that the order condition can fail. K1 holds for Newton non-degenerate pairs of a polynomial and a monomial on $\mathbb{A}^n_k$, by a toric modification and Proposition 12.16.10 (Theorem 12.16.17), with the worked example of $(z^p + w^2, x)$ (Example 12.16.18). For the test case of Example 12.16.13 this gives K1 when the hypersurface is regular along the intersection (Corollary 12.16.19, strong form), for monomial $g$, in particular $g = w^2$ (Corollary 12.16.20), for binomials with exponents independent modulo $p$ (Corollary 12.16.21), and for Brieskorn-Pham $g$ (Corollary 12.16.22). The hypothesis $M(d, 4, l) < p$ of Bierstone, Grigoriev, Milman and Włodarczyk never holds for the test case (Proposition 12.16.23), and their text has a misprint \"less than $n$\" for \"less than $d$\". The list of known results now states what the papers of Blanco prove and why their log-resolution does not give K1 for binomial ideals. The wrong sentence on toric methods in Example 12.16.13 is removed, and the list after Conjecture 12.16.12 is updated. Conjecture 12.16.24 is a smaller open core, equivalent to K1, and Conjecture 12.16.25 is a log form of Theorem 12.16.14. The cases of the test case that remain open are listed, with an instance. Exercises 8 to 13 are new. The second research note on K1 is corrected in five points. The introduction of Chapter 12 points to the new results. Elementary consequences of known theorems, not in a journal, and no outside referee has read the proofs.

## [0.13.6] - 2026-12-04

### Added

- Volume 9, Chapter 9 (The proof of Target T5): Section 9.22 (Polynomial and pole candidates for a defect over the Test 2 base). The subseries of $w$ along the residue classes modulo $N$ are algebraically independent over $k(u_1, u_2)$ for every $N$ (Theorem 9.22.3), and series $\sum_nu^{-\delta_n}$ give independent defects over $h(K_0(\varphi(y_*)))$ (Proposition 9.22.5). Algebraic maximality of $L = h(k(u_1, u_2, w))$ becomes a statement about $B$ (Proposition 9.22.7). A generic point lemma settles chains, monomials, quadratics, nondegenerate polynomials and pole chains in $w$, and a reduction loop brings every element of $B$ to a narrow window (Theorem 9.22.27, Proposition 9.22.28). Conjecture 9.22.35 and the removal question 9.22.36 are open, and Remark 9.22.37 records the place of the question in the proof of Target T5. Section 9.21 now points to these results, and Question 9.21.28 is marked partly reduced. Result of this project, not in a journal. No outside referee has read these proofs.

## [0.13.5] - 2026-12-04

### Changed

- Volume 9, Chapter 12 (The patching statement): Section 12.13 (Fields that are not algebraically closed) runs the route of Sections 12.1 and 12.7 over each field. Theorem 12.13.16 shows that $\mathrm{Fund}_4(k)$ gives $\mathrm{T8}(k)$ with a projective regular modification, and Theorem 12.13.17 shows that $\mathrm{K1}(k)$ and $\mathrm{K2}(k)$ give $\mathrm{Fund}_4(k)$, with [Liu, Theorem 8.1.24] in place of [Har, Chapter II, Theorem 7.17]. Corollary 12.13.18 gives Target T8 over all fields from the kernels over all fields, so K5 is not needed on this route, and it cites the Lean theorems of `T8AnyField.lean` (tamnd/singularity-lean#901). Remark 12.13.19 compares with [CP19, Proposition 4.6]. Lemma 12.13.20 and Theorems 12.13.21 to 12.13.23 descend equivariant principalizations, outputs of $\mathrm{Fund}_4$ and choices of K2 along a finite Galois extension. Proposition 12.13.24 descends a quasi-projective regular modification with a Galois action (SGA 1, Exposé V). Proposition 12.13.26 and Example 12.13.27 treat isolated singular points that split. Remark 12.13.28 gives the state of K5.2, and Remark 12.13.29 treats gap G3 with the theorem of Poonen over finite fields. Part 1 of Conjecture 12.13.13 is now K5.1', with the hypothesis $\mathrm{H}_k(X)$, and the proof of Lemma 12.13.8, part 1, now chooses the open set $U$ with an argument. Exercise 9 is the non-split case, and Exercises 10 to 15 are new.

## [0.13.4] - 2026-12-04

### Added

- Volume 9, Chapter 12 (The patching statement): Section 12.16 (Weak principalization in dimension four). A study of the kernel K1 of Target T8. The output of K1 is integral (Lemma 12.16.1). K1 for one ideal holds if and only if the normalized blowup of the ideal has a regular projective modification that is an isomorphism over the invertible locus (Proposition 12.16.2 and Corollaries 12.16.3 and 12.16.4). The blowup of a sum of two invertible ideals is the hypersurface $g T_1 = h T_0$ in a $\mathbb{P}^1$-bundle (Lemma 12.16.5), and K1 is equivalent to its case of two divisors and to a pencil form (Theorem 12.16.7). The strong form holds for ideals pulled back from a regular 3-fold along a smooth morphism (Lemma 12.16.8 and Proposition 12.16.9) and for two divisors that cross normally near their intersection (Proposition 12.16.10). The section explains why these cases do not glue and why local uniformization gives only local principalization (Lemma 12.16.11). It states the open core (Conjecture 12.16.12) and computes a worked example (Example 12.16.6) and the test case of Example 12.8.8 (Example 12.16.13). The known results are listed with exact references, and the claims of Hironaka (2017) and Tian (2026) are marked as not checked and not used. The research note on K1 is corrected in three points. The introduction of Chapter 12 and the paragraph after Definition 12.7.10 point to the new section. Elementary consequences of known theorems, not in a journal, and no outside referee has read the proofs.

### Changed

- Volume 9, Sections 2.1, 3.25, 3.29, 3.67, 12.1, 12.7, 12.9 and 12.14 (research corrections for Target T8, #736): Theorem 2.1.4 asks for a separated scheme. Theorem 3.29.11 is proved only for a quasi-projective $U$ (gap G5), and Theorem 3.29.12 has a proof through an ample family. Construction 12.7.11 and Theorem 12.7.13 work over any field. Section 12.1 runs Proposition 12.1.7 over any field, adds the relations that give K4 from K1, K2 and K6 over each field, and proves in Remark 12.1.16 that the Lean form of K2 is equivalent to $\mathrm{Fund}_4$ given Step 5 and that its projective form contains $\mathrm{RegChow}_4$. Section 12.7 names K6 and states that box E4 is equivalent to it. Section 12.14 records that the bridge applies K1 to schemes that need not be quasi-projective. Section 12.9 adds the rows for tamnd/singularity-lean#900 and #901 and a list of the known gaps between the Lean kernels and the handbook. Section 3.25 records that $\mathrm{RSF}_3$ is not known even in characteristic 0. Remark 3.67.17 lists the proved cases of K2, with a proof of $\mathrm{Fund}_4(\{v\})$ for one valuation with local uniformization.
- Volume 9, Sections 6.7, 6.12, 7.2 to 7.5, 7.9, 7.11 and 7.12 (The proof of Target T3): the Lean lines and the Status lines record the Lean work after tamnd/singularity-lean#834, up to tamnd/singularity-lean#909. Theorem 7.3.12 and Corollary 7.3.13 are proved with no named hypothesis (tamnd/singularity-lean#882, tamnd/singularity-lean#908). The property M of $k(x, t)$ in case (a) of Theorem 7.5.30 is proved for a valuation of rank one, with the only named hypothesis `LimitStepFacts`, together with Propositions 7.5.19 and 7.5.22 and Lemma 7.5.20 in rank one (tamnd/singularity-lean#868, tamnd/singularity-lean#878, tamnd/singularity-lean#879, tamnd/singularity-lean#881). Theorem 7.2.15 for $d = m + 1$, Corollary 7.2.16, parts 1 and 3, Proposition 7.4.28, part 2, Proposition 7.4.15, Lemmas 7.4.16 and 7.4.17, Step 1 of Proposition 7.4.18, the perturbation step of Theorem 7.4.19, the second claim of Corollary 7.4.20 and one direction of Proposition 7.4.25 are proved, some under the named hypotheses `TemkinSplitDisc`, `KnafKuhlmannTrivialBase` and `PerturbationOfGenerators`. The boxes D2 and D9 of the route of Section 7.12 are complete, with Theorem 6.7.4, Steps 4 and 5, Propositions 7.11.3 and 7.11.4, the equivalence of statements 1 and 2 of Theorem 7.11.5 and Lemma 6.12.3, part 1. Remark 7.12.24 states that the boxes D6, D7, D8, D10 and D12 are open, that statement 1 of Theorem 7.11.5 is the conjecture (J$_m$), and that (UP$_m$) for $m \ge 3$ with a value group that is not finitely generated is not proved, in Lean or on paper outside the conditional route. Section 7.9 gets the part "Later Lean work on the inputs". No field of `T3Hypotheses` is discharged.

## [0.13.3] - 2026-12-04

### Added

- Volume 9, Chapter 12 (The patching statement): Section 12.15 (The compactification theorem of Nagata). A proof of the theorem of Nagata in the language of Zariski models, following Vojta (arXiv:0706.1907): each Zariski model is a subset of a complete Zariski model with the same local rings (Theorem 12.15.28). It proves quasi-domination and the union trick (Lemma 12.15.4 and Corollary 12.15.5), blowups as finite sets of charts (Proposition 12.15.9), the ideal of a closure and the complement model (Lemma 12.15.13), the pole lemma (Lemma 12.15.16), the pullback of an ideal sheaf (Lemma 12.15.17), separation by a blowup (Lemma 12.15.18), the theorem of Deligne (Theorem 12.15.19), Chow (Corollary 12.15.20), the gluing of two models (Proposition 12.15.22), and the separation of the bad loci (Lemmas 12.15.24 and 12.15.25). Two worked examples with the affine plane minus a point show why the closure of one chart is not enough and why the closures of the bad loci must be separated. This is box E9n of tamnd/singularity-lean#686. In Lean, file L1 (pull request #857) proves Lemma 12.15.4 and Corollary 12.15.5, and the Lean proof of the other files is in progress. The introduction of Chapter 12 and the paragraph after the proof of Proposition 12.14.11 now point to the new section.
- Volume 9, Chapter 11 (The proof of Target T7): Section 11.20 (The monomial Jacobian statement for a pair of dimension three). For each pair of $\mathcal{C}(3, k)$ of Proposition 11.19.11 it proves the conclusion of $\mathrm{MJ}$ for the field $M = F$, every affine model and every $f \notin F^p$ (Theorem 11.20.6), by surface charts above each model with a refinable transversal parameter (Lemma 11.20.3) and a bound $\nu(w^\alpha) \le \lambda + 9$ on the surface for the case $\partial_zf = 0$ (Lemma 11.20.5). It adds the subfields $k(x^q, y^q, z^{qq'})$ (Corollary 11.20.8), shows that only the subfields that contain some $F^q$ matter for local uniformization, and that the proof of Proposition 11.6.2 never uses the field $M = F$ itself (Lemma 11.20.2), and locates the obstruction at the subfield $k(x^p, y^p, z)$ (Proposition 11.20.9). The full statement $\mathrm{MJ}(F, \nu)$ stays open (Problem 11.20.11). Local uniformization for these pairs is elementary and known [CP08], [CP09], so the value is the method. Result of this project, not in a journal, and no outside referee has read the proofs. The solutions move to Section 11.21, with solutions to the five new exercises, and the status lists of Sections 11.6, 11.9, 11.10 and 11.19 and the introduction are updated.
- Volume 9, Chapter 11 (The proof of Target T7): Section 11.21 (A new surface for inseparable subfields). For the pairs of Proposition 11.19.11 it replaces the surface field $K^p$ of Proposition 11.20.9 by the surface field $k(x^{q_1}, s)$ with $s = z^ay^{q_2b}$, a uniformizer of the completion of $k(y)$, so that the transversal parameter is a series in $s$ and can be refined. It proves the statement of Definition 11.6.1 for the fields $k(x^{q_1}, y^{q_2}, z)$ with $q_1$ odd and $\gcd(N, q_2) = 1$ (Theorem 11.21.9), for their Frobenius images (Corollary 11.21.10), and for $M_1 = k(x^p, y^p, z)$ for each odd $p$, and for $p = 2$ when $y^N\psi \in k[[y^2]]$ (Corollary 11.21.11), which solves part 1 of Problem 11.20.11 for $M_1$ for odd $p$. The case $p = 2$ with $y^N\psi \notin k[[y^2]]$ and the other subfields stay open (Problem 11.21.13). A referee check recomputed the section by hand, found no error in the main proofs, replaced an unproved remark on the closure of $K^p$, corrected the remark on the role of the Frobenius map and of the odd $q_1$, and extended Corollary 11.21.11 to the case $p = 2$ with $y^N\psi \in k[[y^2]]$. The section gives no new case of local uniformization or of Target T7. The solutions file is now Section 11.22, with solutions to the exercises of Section 11.21, and the status lists of Sections 11.6, 11.9, 11.10, 11.20 and the chapter introduction are updated.

### Changed

- Volume 9, Chapter 14 (The assembly of the open problem): the Lean lines of Sections 14.1, 14.3, 14.4, 14.6 and 14.8 now name the theorems of Target T6 in place of four theorems of Target T0 that repeated them. The T0 theorems are removed in tamnd/singularity-lean#895. `T6Proof.rankOneReductionOverField_four` replaces `T0GroundField.rankOneReductionOverField_four`, and `T6DefectOneCell.hasLocalUniformization_defectOne_of_finite` and `T6DefectOneCell.localUniformizationCellAlgClosed_defectOne_of_wild` replace the theorems of `T0DefectOne`. No statement and no status changes.

## [0.13.2] - 2026-12-04

### Added

- Volume 9, Chapter 11 (The proof of Target T7): Section 11.19 (The monomial Jacobian statement along a surface). A surface chart splits a regular system of parameters into two parameters of a surface and transversal parameters, and an adapted element is $f_0 + \sum_lf_ly_l$ modulo $(y)^2$ with $f_0$ and $f_l$ on the surface. At a good stage of the quadratic sequence of the surface with divisors, a division of the transversal parameters by a monomial in the divisor gives $J_{D_m}(f) = w^\mu R''$ when a least exponent exists below twice the exponent of the division (Theorem 11.19.7). The divisor may have two components. In rational rank one good stages with one component exist, and the condition holds when a linear coefficient has a value below the values of the transversal parameters (Corollary 11.19.9). The theorem covers the data $J_{\{y\}}(xy^4) = y^4S_0$ of Section 11.18. An obstruction by a surface contact (Proposition 11.19.10), a pair of $\mathcal{C}(3, k)$ over the pair of Section 11.18 with the conclusion of $\mathrm{MJ}$ for the field $M = F$, the model $k[x, y, z]$ and each $f$ with $\partial_zf \ne 0$ (Propositions 11.19.11 and 11.19.12), a worked example where the curve fails and the surface works, and Problem 11.19.15. Exercises with solutions in Section 11.20, and updated status lists in Sections 11.6, 11.9, 11.10 and the introduction of Chapter 11. Result of this project, not in a journal. No outside referee has read this proof.
- Volume 9, Chapter 9 (The proof of Target T5): Section 9.5 proves box G7 of the Lean plan (tamnd/singularity-lean#865). Lemma 9.5.27 is Krasner's lemma over a henselian subfield $H$ of an algebraically closed field: a root $\eta$ of a separable polynomial over a subfield of $H$ lies in $H$ if some $y \in H$ is nearer to $\eta$ than each other root. The proof uses that conjugates over $H$ have the same values, in a finite Galois extension of $H$. If the first exchange of a root stops at $\eta$, then $\eta \in F^h$, $F \subseteq k(x, t_2, \eta)$ and $(t_2, \eta)$ is an exchange pair (Theorem 9.5.28), so M($F$) holds in this class (Corollary 9.5.29). The three statements are proved in Lean with no hypothesis. The paragraph on box G7 in Section 9.5, the status lines of Sections 9.1, 9.5 and 9.7, Section 9.7 and the chapter introduction no longer list boxes G3 and G7 as open. Box G8, the second level exchange in full, and T5-HR stay open, so Target T5 is not proved. Result of this project, not in a journal. No outside referee has read these proofs.

### Changed

- Volume 9, Section 2.8, Section 3.50 and Chapter 11 (The proof of Target T7): the Lean lines and the Status lines state that Proposition 3.50.5, Lemma 3.50.6 for $A = k$ and Proposition 3.50.7 are proved in Lean (tamnd/singularity-lean#861). The ramified radical step, the form M of Target T7 in case R and Theorem 11.8.7, statements 1 and 2, now need only the open Prop `Singularity.T3Assembly.RationalM`.

## [0.13.1] - 2026-12-04

### Added

- Volume 9, Chapter 9 (The proof of Target T5): Section 9.21 (Algebraic maximality of the base of the Test 2 family). The field $L = h(k(u_1, u_2, w))$ has no proper immediate purely inseparable extension, because the even and odd parts of $w$ have distances to $L$ in different cosets of the value group (Theorem 9.21.9). So every Artin-Schreier defect extension of $L$ and of its tame extensions of odd degree is independent, with roots in a Hahn field (Propositions 9.21.13 and 9.21.14), and $L$ is algebraically maximal if and only if it is relatively algebraically closed in $k((u^{\Gamma_0}))$, if and only if regime (A) is empty for $\vartheta^\circ = \vartheta$ (Theorem 9.21.16). Elements of degree one in $w$ give no immediate Artin-Schreier extension (Proposition 9.21.19), and the even and odd parts of $w$ are algebraically independent over $k(u_1, u_2)$ by an additive Ostrowski lemma (Theorem 9.21.26). Question 9.21.28 asks whether $L$ is relatively algebraically closed in $k((u^{\Gamma_0}))$. Section 9.20 now proves Proposition 9.20.24 for every algebraically closed field $k$ of characteristic $2$, and Question 9.20.33 is marked as reduced.

### Changed

- Volume 9, Section 2.8, Section 3.50 and Chapter 11 (The proof of Target T7): the Lean lines and the Status lines state what is now proved in Lean for Target T7 (tamnd/singularity-lean#827, #830, #831, #838, #844 and #851): the class `Singularity.IsInT7Class`, the closure of the class, the cells of T7 and T7$^{\mathrm{rc}}$, the tower, $\mathrm{MJ}(1, k)$, the reduction for good rings, and the end theorem `Singularity.T7Proof.hasLocalUniformization_of_four_le` with its open inputs, T7$^{\mathrm{rc}}$ in the cells 4 and 5. Section 11.10 describes the Lean assembly as it now is, and it explains why the end theorem goes through T7$^{\mathrm{rc}}$ and not through T7 (Remark 11.1.9). Lean proves T7 for $n = 1$, for $n \le 3$ from the cited theorems, and in the cells 2 and 3. It does not prove T7 for $n \ge 4$.

## [0.13.0] - 2026-12-04

### Added

- Volume 9, Chapter 11 (The proof of Target T7): Section 11.18 (The contact under blow-ups). If $f$ lies in the $N$-th power of the maximal ideal, then $\min(\lceil\beta_0/2\rceil, \beta_1) \ge \lceil N/2\rceil$ for each regular system of parameters (Proposition 11.18.1), so Problem 11.17.7 for all $f$ above $A$ needs an unbounded contact above $A$ (Corollary 11.18.2). A valuation of $k(x, y)$ with the value group $\mathbb{Z}[1/2]$, $\nu(y) = 2$ and $\nu(x) = 5$, built from an explicit sequence of quadratic transforms, has contact at most $5/2$ on every regular model above $k[x, y]$ (Theorem 11.18.7), so the statement of Problem 11.17.7 is false for $f = xy^4$ (Corollary 11.18.8). The obstruction is to the method, not to $\mathrm{MJ}$, which Theorem 11.11.9 gives for this pair. Problem 11.18.9 asks when the contact is unbounded. Exercises with solutions in Section 11.20, and updated status lists in Sections 11.9, 11.10, 11.17 and the introduction of Chapter 11. Result of this project, not in a journal. No outside referee has read this proof.

### Fixed

- `EDITION`: the line `singularity` names the commit `a9506e8` of tamnd/singularity. Since release 0.12.0 it named `e06e2c0`, a commit of tamnd/singularity-lean, so the build of the books could not check out the map and failed.

## [0.12.11] - 2026-12-04

### Added

- Volume 9, Chapter 9 (The proof of Target T5): Section 9.20 (The Test 2 family and the good pairs of transcendental type). For a field of Test 2 type, with $t_1 = \vartheta^{\circ2} + \vartheta^\circ$ and $t_2 = \vartheta^\circ + z$, the pair $(t_2, t_1)$ is good and the field lies in cell 3 whenever $z$ is not of algebraic type over $K_0(\vartheta^\circ)$ (Theorem 9.20.17, Corollary 9.20.18), over every algebraically closed $k$ of characteristic $2$, including $\overline{\mathbb{F}}_2$. The proof uses a contraction lemma and one perturbation that fixes $t_2$. Consequences: (Q-a) of Question 3.59.23 is empty, and its open part lies in case (c) of Example 3.59.21. The remaining regime is equivalent, for countable $k$, to a defect of $h(K_0(\vartheta^\circ))$ outside its completion (Proposition 9.20.24). Also: cell 4 depends only on $(k, x, F)$, bounds for $\tau$ by the topological transcendence degree, changes of coordinates, and Question 9.20.33. Status notes in Sections 3.59, 9.1, 9.5, 9.7, 9.10 and 9.18, and the cell 4 row of Section 9.1 and of the chapter introduction now reads "no good pair $(u, v)$ with $F = k(x, u, v)$".

## [0.12.10] - 2026-12-04

### Changed

- Volume 9, Sections 12.2, 12.9 and 12.14, Sections 12.1 and 12.7, and the introduction of Chapter 12: the bridge S5b (Theorem 12.14.14) is proved in Lean, given the theorem of Nagata `Singularity.T8Bridge.NagataCompactificationFour` (tamnd/singularity-lean#833 and #837). The Lean lines of Propositions 12.2.15, 12.14.3 and 12.14.11, Theorem 12.14.14 and Remark 12.14.15, part 2, name the new Lean results. The paragraph on the formal proof in Section 12.14 is rewritten, and the tables of Section 12.9 describe main at a9a6ce2, with a row for `patchFourAlgClosed_of_kernelsProj_of_nagata`. Over an algebraically closed field, Target T8 for one model in Lean now needs K1, K2 in the projective form and the theorem of Nagata. The theorem of Nagata is again a hypothesis of the assembly, now through S5b. K1 and K2 stay open.

## [0.12.9] - 2026-12-04

### Changed

- Volume 9, Sections 6.12, 7.4, 7.9 and 7.12, and the introduction of Chapter 7: Proposition 6.12.1, part 2, and (UP$_m$) are proved in Lean for every $m$ when the value group is finitely generated, by `Singularity.T3StepFiniteGeneration.stepByPthRootProblemFinite_holds` (tamnd/singularity-lean#834), with no named hypothesis and only the axioms `propext`, `Classical.choice` and `Quot.sound`. The proof applies Target T1 to the dense function field $k(\zeta^p, g_0)$, in the place of Theorem 5.1.1. So in this case Proposition 6.12.1, part 2, does not depend on Theorem 5.1.1. Section 7.12 has a new subsection with the Lean theorem and a sketch of its proof. Theorem 7.12.7 now assumes H1 to H5 only, and they are needed only when the value group is not finitely generated. H6 and the route through Chapter 4 stay as a second route on paper. Remark 7.12.24 names the Lean plan for the open class, the boxes D1 to D12 of tamnd/singularity-lean#673, with D1 done in #829. The statement is vacuous for $m = 0$ and $m = 1$. The class with a value group that is not finitely generated (Corollary 6.12.2, part 2) stays open for $m \ge 3$.

## [0.12.8] - 2026-12-04

### Added

- Volume 9, Chapter 9 (The proof of Target T5): Section 9.19 (Change of generator, rigidity of FIN, and blocked monomial towers). It shows that on cell 4 with $\tau(F) = 2$ a field lies in (O) if and only if M fails (Remark 9.19.1), checks the change of generator under FIN and puts the new field in (O2) with no gap at its base (Proposition 9.19.3), reduces M on (O2) under FIN at both bases to a statement about fields with no gap on either side (Corollary 9.19.6), proves FIN at both bases of $F_*$ (Example 9.19.7), writes FIN at $U$ as a rigidity of the gaps of the finite subextensions of $A(U)$ (Propositions 9.19.9 and 9.19.10), and builds from a failure of FIN a chain of fields of (O2) with gaps that tend to $0$ and an Artin-Schreier tower at the perfect level (Propositions 9.19.11 and 9.19.12). It blocks monomial twisted towers without resonance when $p^n\beta_n$ has finitely many right records (Theorem 9.19.22, Corollary 9.19.23), and bounds the distance to $K_0$ in the summable case (Theorem 9.19.21). Question 9.19.26 states the next target. It does not prove FIN on any part of (O).
- Volume 9, Chapter 11 (The proof of Target T7): Section 11.17 (The monomial Jacobian statement in rational rank one). For each pair of $\mathcal{C}(n, k)$, a regular system of parameters $t, y$ whose contact $\min_l\nu(y_l)/\nu(t)$ is larger than $\min(\lceil\beta_0/2\rceil, \beta_1)$, with the Jacobian orders $\beta_0, \beta_1$ of $f$ along the curve $y = 0$, gives the model $A_1[y_l/t^c]$ with $J_{\{t\}}(f) = t^mR''$ (Theorem 11.17.5), which contains Theorem 11.14.9 for $r = 1$. For the pairs of rational rank one with a value group that is not finitely generated there is no arc chart, and translations of the parameters keep the contact below a finite bound (Proposition 11.17.6), so $\mathrm{MJ}$ for these pairs stays open (Problems 11.17.7 and 11.17.8). Also a finite test for data of $\mathrm{MJ}$ (Lemma 11.17.3), discrete valuations that follow $\nu$ (Proposition 11.17.4), an explicit pair with $\Gamma = \mathbb{Z}[1/6]$ (Example 11.17.9), and a hand computation (Example 11.17.10). Updates Sections 2.8, 11.6, 11.9, 11.10, 11.13, the introduction and the solutions. No new case of local uniformization or of Target T7. Results of this project, not in a journal, with no outside referee.

## [0.12.7] - 2026-12-04

### Added

- Volume 9, Chapter 14 (The proof of Target T0): Theorem 14.1.9, the sharp main theorem. The wild part of kernel K2 (Target T3), K3, G(p) and P(p) give $\mathrm{Res}(p, 4)$. Theorem 14.4.16, Proposition 14.4.17, Corollary 14.5.23 and Example 14.8.8 are new, and the ledger of Section 14.8 records the fields of `T0KernelsFourSharp` (tamnd/singularity-lean#804) with their states (#884).
- Volume 9, Chapter 9 (The proof of Target T5): the proofs of box C1 and of Corollaries P' and P'' of the Lean plan. Lemma 9.2.8 (the exchange of the levels) is box C1. Definition 9.4.19 (an exchange pair), Lemma 9.4.20 (the exchange of a transcendence basis), Corollaries 9.4.21 and 9.4.22 (P' and P'') and Corollary 9.4.23 (an exchange pair gives M($F$)) write the descent of the Lean plan for graduate students. Corollaries 9.5.26 and 9.7.12 show that T5-R depends only on the second level exchange SLE, which is open (tamnd/singularity-lean#819, #823).

### Changed

- Volume 9, Part 12: the Lean lines of Section 12.14 (From varieties to models) name tamnd/singularity-lean#822, #826 and #828. The valuative criterion for the morphism of K1, part 1 of Proposition 12.14.5, Lemma 12.14.10 in the form of an open complement, and the gluing of Proposition 12.14.11 are formal.
- Volume 9, Part 12: the Lean lines of Section 12.14 (From varieties to models) name tamnd/singularity-lean#815 and #816. A domination of models gives a morphism of their schemes, which is an open immersion if the local rings are kept (Proposition 12.14.5, parts 3 and 4, one direction each). Steps 1 to 3 of the proof of Theorem 12.14.14 are formal with the trace ideal: K1 applies on the scheme of a regular model, and its output is integral with function field $K$.
- Volume 9, Theorem 3.47.2, Corollary 3.59.11 and Chapter 9 name the Lean proofs of Target T4 and of the transcendental case of Target T5 (tamnd/singularity-lean#805). Section 7.11 uses the citation keys HP19a and HP19b of the map (#884).
- Volume 9, Chapters 13 and 14, and Sections 2.7 and 3.43: the Lean lines follow the boxes B7, A4, A7, B9 and A6 of Target T6 (tamnd/singularity-lean#738, #808, #810). The cell $(n, 0)$ over a perfect field follows from the cited theorem [KK05] in Lean. The finitely generated part of the cell $(3, 1)$ is Target T1, and Target T3 alone gives K2 in Lean. The final forms `T6Proof.localUniformizationAlgClosedFour_of_cellTable` and `T6Proof.localUniformizationFour_of_cellTable` have no hypotheses `hred` and `hT1`, and arrow (a) over one field is `T6Proof.rankOneReductionOverField_four`. Section 13.12 updates its box list, its table, Remark 13.12.14, Exercises 1 and 8 and its Status. K2, K3 and the ground field step stay open, so local uniformization in characteristic $p$ in dimension 4 is not proved.
- Volume 9, Sections 2.8 and 11.2, 11.4 to 11.10, and the introduction of Chapter 11: the Lean lines and the Lean status now follow tamnd/singularity-lean#755, #757, #783, #787 and #813. The mathematics does not change.
- Volume 9, Chapter 9 and Sections 14.1 and 14.8: the Lean lines and the Lean status of Target T5 follow tamnd/singularity-lean#819 and #823. Proposition 9.2.1 names `T5ExchangeOfLevels.hasPropertyM_of_not_hasFiniteDistance`, Lemma 9.4.5 names `T5Perturb.hasPropertyM_of_algEquiv`, and Remark 9.1.7 and the introduction of Chapter 9 say that T5-R follows from SLE alone in Lean. SLE and T5-HR stay open, and Target T5 is not proved. The status page of Volume 0 records the same state.

## [0.12.6] - 2026-12-04

### Added

- Volume 9, Chapter 9 (The proof of Target T5): Section 9.18 (The test field $F_*$ is in cell 3, and the Frobenius limit on (O2)). It shows that the distances of $t_1$ in $F_*$ to $U^{ac}$ and to $K^*$ are both $2$, so $A(U) = h(U)$ and $F_*$ lies in cell 3 (Theorem 9.18.1, Corollary 9.18.2). It writes $\operatorname{dist}(t_1, K^*)$ as a Frobenius limit (Proposition 9.18.7), gives an Artin-Schreier step over a finite extension of $h(U)$ at a gap (Proposition 9.18.4), proves tame invariance of distances (Lemma 9.18.6), treats the finite subextensions of $A(U)$ on (O2) (Lemma 9.18.10, Corollary 9.18.11), and blocks twisted towers with $\Lambda_n = \infty$ (Theorem 9.18.17, Corollary 9.18.18). Sections 9.8, 9.9, 9.11, 9.17 and the chapter introduction now say that $F_*$ lies in cell 3, and Question 9.8.17 is answered.

## [0.12.5] - 2026-12-04

### Added

- Volume 9, Chapter 11 (The proof of Target T7): Section 11.16 (Arc charts in the complete case). Problem 11.15.10 has the answer no: for each $r \ge 2$ there is a pair of $\mathcal{C}(r + 1, k)$ with $s = 1$ and $\Gamma \cong \mathbb{Z}^r$ that is in the complete case and has no arc chart (Theorem 11.16.10), by an angle obstruction (Theorem 11.16.9). A pair has an arc chart if and only if some separating transcendence basis over the field of the first parameters goes to conical admissible series (Theorem 11.16.6), through a lift of arc charts along dense finite separable extensions (Theorem 11.16.5). Each subfield of finite index with the same value group of a pair with a conical embedding, for example of a rational arc pair, has an arc chart and satisfies $\mathrm{MJ}$ (Corollary 11.16.8). Problems 11.16.11 and 11.16.12 are open. The statuses of Problems 2.8.16, 11.14.15, 11.14.16, 11.15.10 and 11.15.11, the table of Section 2.8, the introduction of Chapter 11, the table of Section 11.10 and the solutions are updated. A referee check of Section 11.16 found no error in the numbered statements. It corrects the minimal elements in the solution to Exercise 11.16.2, states the cited inputs of Theorem 11.16.10 exactly ([Mat] and the fact of Example 11.2.11), and updates Section 11.15, whose introduction and status lines still called Problem 11.15.10 open.

### Changed

- Volume 9, Part 12: the Lean lines of Section 12.14 (From varieties to models) name tamnd/singularity-lean#809 and #812. Proposition 12.14.16 and Corollary 12.14.17 on the trace ideal are formal. Steps 3 and 4 of the proof of Proposition 12.14.11 are formal for models, from the named absolute theorem of Nagata. A new paragraph after the proof of Proposition 12.14.11 shows how the relative form follows from the absolute form through the join, which is the closure of the graph.
- Volume 9, Part 12: Section 12.14 (From varieties to models) gets a subsection on the trace ideal. For a finite set $F$ of rational functions over a domain $A$, the ideal $F \cdot (A : FA)$ commutes with localization, and it is invertible only where $F$ is principal, also after a pull back to a larger local ring (Proposition 12.14.16). On a model it gives a coherent ideal with invertible locus $U \setminus N$ (Corollary 12.14.17), so Steps 2 and 6 of the proof of Theorem 12.14.14 need no divisor and no factoriality. Remark 12.14.18 compares it with the twist by the polar divisor, and Exercise 12.14.8, with its solution in Section 12.12, computes an example where the two differ. The Lean lines of Section 12.14 also name tamnd/singularity-lean#803: the scheme of a model is normal if and only if the model is normal, and Corollary 12.14.9 holds for a set with a common denominator.

## [0.12.4] - 2026-12-04

### Added

- Volume 9, Chapter 10 (The step of transcendental type): a new subsection of Section 10.8 on the passage from a pseudo Cauchy sequence indexed by any totally ordered set $\Lambda$ with no largest element to one indexed by $\mathbb{N}$ (Propositions 10.8.17 to 10.8.22, Theorem 10.8.23, and Propositions 10.8.24 and 10.8.25). Each item has a proof for students and its Lean name in tamnd/singularity-lean#770. Theorem 10.1.1 and Corollary 10.7.7 are now proved in Lean for each $\Lambda$ (#874, refers to #846). The text arrived in edition 0.12.3, but the notes of 0.12.3 do not list it.

### Changed

- Corollary 10.7.7 and Corollary 3.58.14 prove part 3 with the witness $t_2 = t_1$: a pseudo Cauchy sequence with a limit in the field is not of transcendental type. The example of Test 2 stays as a stronger example, and it is not in Lean.
- The Lean lines and the status lines of Sections 10.1, 10.3, 10.7, 10.8 and 3.58 of Volume 9 name the module `T9Family` and record its axioms.

## [0.12.3] - 2026-12-04

### Added

- Volume 9, Chapter 7 (The proof of Target T3): Section 7.12 (A conditional route to the step by a p-th root). It is a conditional theorem and does not prove (UP$_m$). It names six handbook results H1 to H6, checked only inside the project, and shows that they give (UP$_m$) for each $m \ge 1$ (Theorem 7.12.7). When the value group is not finitely generated, H1 to H5 are enough: in each toric chart of Section 7.5 the module $J$ equals the module $\Lambda$ of logarithmic derivatives (Lemma 7.12.13), and $\Lambda$ is nonzero and principal in the chart adapted to the line (Lemma 7.12.14), so each step of index $p$ is rational (Theorem 7.12.17). The finitely generated case rests on H6, whose core (Theorem 4.4.4 and Propositions 4.5.12, 4.5.14 and 4.6.2) has no second reading. Corollary 7.12.8 answers Question 6.7.11 for rational fields with a value group that is not finitely generated, under H1 and H2. Examples 7.12.25 to 7.12.27 give a chart that is not adapted, with $J$ not principal, a fixed ring, and a defect step for $m = 1$. No outside expert has read the route. In Lean only Theorem 7.4.5 and Lemma 7.4.10, parts 1 to 4, are proved, and a check of the case $\Gamma \cong \mathbb{Z}^m$ is in progress. Section 6.7 gets a one-sentence pointer at Question 6.7.11, and the introduction of Chapter 7 gets one paragraph.

### Changed

- Volume 9, Section 7.12: the status lines of Corollary 7.12.8 and of the section say that the referee report VA12a checked the smaller set $W$ in the proof of Corollary 7.12.8 and found it correct. The proof now says that Lemma 7.5.26 needs $w \ge 0$ on $W$. The text before Hypothesis 7.12.1 no longer says that H5 had line by line checks, and the status of Proposition 7.12.21 now says that VA11b read Steps 2, 3 and 5 in full, VA11a checked Step 1 and VA12a read Step 6.
- Volume 4, Theorem 1.2.2, Lemma 1.2.3 and Theorem 1.2.4: the Lean lines now name `Singularity.isFinite_normalization_of_locallyOfFiniteType` (part 1 of Theorem 1.2.2 for an integral scheme), `Singularity.finite_isClosed_of_ringKrullDim_stalk_eq_two` and `Singularity.finite_isClosed_compl_regularLocus` (for Noetherian schemes, from tamnd/singularity-lean#745). The section now describes the normalization as a relative normalization, gives the full proof of part 1 of Theorem 1.2.2, explains why Lemma 1.2.3 needs no bound on $\dim X$, and adds a worked example and Exercises 5 and 6. Part 2 of Theorem 1.2.2 and the openness of $\operatorname{Reg}(X)$ for excellent surfaces are still not in Lean.
- Volume 9, Part 12: Section 12.14 and the table of Section 12.9 name the Lean proof that the scheme of a Zariski model is a separated integral variety with function field $K$ (tamnd/singularity-lean#795, part of box S5b). Part 2 of Proposition 12.14.3 is now formal for finitely generated charts.
- Volume 9, Part 12: Section 12.14 and the table of Section 12.9 name the Lean proof that the scheme of a Zariski model is proper over $k$ if and only if the model is complete (tamnd/singularity-lean#801, part of box S5b).

### Fixed

- `EDITION`: release 0.12.2 left the file empty. It now has `version 0.12.3` and the commit of the map repo that 0.12.1 used, so the tag build can make the PDF and the EPUB of each volume again.

## [0.12.2] - 2026-12-04

### Added

- Volume 9, Chapter 9 (The proof of Target T5): Section 9.17 (Distances to perfect bases and the two-way reduction of FIN). Over a perfect tame base the distance of a separable element to the base is the least value of a difference of two conjugates (Theorem 9.17.4), and it can be smaller than the Krasner number (Examples 9.17.6 and 9.17.7), so Question 9.16.27, part 1, has the answer no. Two statements of Ax are false as printed, and their supremum form holds (Remark 9.17.5). Relative to the density of the separable closure [Ax70], $\operatorname{IC}(K^*(t_1)/K^*) = A(U) \cdot K^*$, so FIN at $U$ is equivalent to the finiteness of this field (Theorem 9.17.10), and $A(U) = h(U)$ if and only if $\delta^* = \delta^{ac}$ (Theorem 9.17.12). A gap gives an Artin-Schreier step with a Krasner approximant over a finite extension of $K^*$ (Proposition 9.17.13). On (O1), FIN holds if and only if $t_1$ is algebraic over $\widehat{K^*}$, by the theorem of Ax, Sen and Tate (Theorem 9.17.16). The section computes the gap in $F_*$ and in Test 2 (Proposition 9.17.18), excludes twisted Artin-Schreier towers whose values stay away from $0$ (Proposition 9.17.20), updates the map of cell 4 and states Question 9.17.22. Section 9.16 gets a one-sentence pointer after Theorem 9.16.18.
- Volume 9, Chapter 11 (The proof of Target T7): Section 11.15 (Arc charts when the value group has rational rank at least two). For each $r \ge 2$ there is a pair of $\mathcal{C}(r + 1, k)$ with $s = 1$ and $\Gamma \cong \mathbb{Z}^r$ that has no arc chart and is not in the complete case, so Problem 11.14.15 is false (Theorem 11.15.7, Corollary 11.15.8). An arc chart exists only in the complete case (Corollary 11.15.4), and the section proves $\mathrm{MJ}$ for the Frobenius subfields of rational arc pairs (Proposition 11.15.9). The statuses of Problems 2.8.16, 11.13.12, 11.14.15 and 11.14.16, the introduction of Chapter 11 and the table of Section 11.10 are updated. A referee check of the section found no error in the statements. It cites Corollary 11.14.11 in the proof of Proposition 11.15.9, removes a circular remark from the solution to Exercise 11.15.4, and states that the other subfields of finite index of the new pairs are not treated.

### Changed

- Volume 9, Part 12: the Lean lines now name the proof of Step 5 in the language of models (tamnd/singularity-lean#792, box S5a). Sections 12.1, 12.7, 12.9 and 12.14 and the introduction of Part 12 say that box S5a is proved in Lean, that the bridge S5b is a named statement with parts formal, and that `patchFourAlgClosed_of_kernelsProj` gives Target T8 over an algebraically closed field from K1, the bridge S5b and K2 in the projective form.

## [0.12.1] - 2026-12-04

### Added

- Volume 9, Chapter 9 (The proof of Target T5): Section 9.16 (The implicit constant field and the finiteness question). The separable algebraic part of $\hat F$ over $L$ is $L \cdot A(U)$, and $[S_L : L] = [A(U) : N(U)]$, with no hypothesis on $t_1$ (Theorem 9.16.2, Example 9.16.3). So Proposition 9.11.14, parts 4 and 5, and Corollary 9.15.18 no longer use [Du, Proposition 1.5], and parts 1 and 2 of Question 9.15.21 are equivalent (Corollary 9.16.4). FIN does not depend on the generator (Proposition 9.16.6), $A(U)$ has countable dimension, and FIN holds if and only if the closure of $S_L$ is algebraic over $L$ (Proposition 9.16.7, Theorem 9.16.8, relative to [Du22, Theorem 6.2]). Lemma 9.16.9 and Proposition 9.16.10 describe the closure of $S_L$ when $\partial_1$ is bounded. On (O) the types of $t_1$ over $U$, $N(U)$ and $L$ are algebraic, purity does not apply over $U$, and $U(t_1)/U$ is of Type I in the sense of Dutta, while the Type II finiteness holds over each henselian base of rank one (Lemma 9.16.11 to Proposition 9.16.14). Purity over a finite extension gives FIN (Proposition 9.16.15, Corollary 9.16.16, relative to [Kuh10c, Lemma 3.7]), and in cell 4 the field $N(U)$ is not separable-algebraically maximal (Proposition 9.16.17, relative to [Kuh19, Lemma 4.6]). Over the perfect hull $K^*$ of the absolute ramification field of $N(U)$, $\operatorname{dist}(t_1, K^*) = \operatorname{dist}(t_1, U^{ac})$ gives $A(U) = N(U)$, and $t_1$ algebraic of degree $d$ over the completion of $K^*$ gives $[A(U) : N(U)] \le d$ (Theorem 9.16.18, Proposition 9.16.19, Example 9.16.20, Remarks 9.16.21 and 9.16.22). FIN can fail at $k(x, u)$ for some data if and only if $h(k(x, u))$ has an infinite chain of finite separable immediate extensions, and towers of constants give no such chain (Lemma 9.16.23, Propositions 9.16.24 and 9.16.25, Remark 9.16.26). An updated map of cell 4 and Question 9.16.27 state FIN on the continuous part of (O) as the next target. Sections 9.11 and 9.15 get forward pointers, and the authors of [DG] in Section 9.15 are corrected. Nothing is in Lean.
- Volume 9, Part 12 (The patching statement): Section 12.14 (From varieties to models), the bridge S5b of tamnd/singularity-lean#686. It proves that the scheme form of the kernel K1 gives its model form `WeakPrincipalizationFourModel` over an algebraically closed field, for each function field of transcendence degree 4 (Theorem 12.14.14). It glues a Zariski model to a variety (Proposition 12.14.3), proves the dictionary between the two languages (Proposition 12.14.5), twists a finite set of rational functions into an ideal sheaf by its polar divisor (Lemma 12.14.6), gets a generator from the set by Nakayama's lemma (Lemma 12.14.8 and Corollary 12.14.9), and extends the morphism of K1 to a complete model by gluing and the relative compactification theorem of Nagata (Proposition 12.14.11). Examples in dimension 2 and 3 show when the compactification is needed, and Remark 12.14.15 says that the proof uses no projective morphism. The section has seven exercises. Section 12.12 now gives their hints and solutions, Section 12.7 points to the new section in its Lean paragraph on box S5b and in its paragraph on a proper $W_2$, and the introduction of Part 12 lists the new section.

### Changed

- Section 12.14 now names the Lean results on the dictionary between Zariski models and schemes (tamnd/singularity-lean#781, #784, #788 and #790).
- Volume 5, Item 2.2.9: the Lean line now names `Singularity.finrank_residueField_eq_finrank` and the other declarations of `Singularity/Valuation/Extension/DegreeEquality.lean` (step B4.2 of tamnd/singularity#6). Section 2.2 has a new subsection on the degree equality $[Kv : K_0v_0] = [K : K_0]$: Proposition 2.2.9 with a full proof, Example 2.2.10, two new exercises, and a remark on its role in the proof of Theorem 2.2.1. The degree equality holds if and only if $e = 1$, $d = 1$ and $[K^h : K_0^h] = [K : K_0]$, and then $v$ is the only extension of $v_0$. The Lean theorem takes $d = 1$ as an explicit hypothesis, because the stability theorem is not in Lean, and part 4 (a unique extension gives $[K^h : K_0^h] = [K : K_0]$) is not in Lean. The Lean line of Proposition 2.2.7 now points to it.
- Volume 8, Section 2.1 (Semistable curves): a new subsection on the curve case in the form of the Lean library. Lemma 2.1.9 shows that a nonzero radical ideal of a regular local ring of dimension at most 1 is the unit ideal or the maximal ideal. Lemma 2.1.10 shows that a closed subset $T \ne Y$ of an integral regular scheme of local dimension at most 1 is a divisor with strict normal crossings. Theorem 2.1.11 proves the curve case of the theorem of de Jong by the normalization, with Example 2.1.12 (the projective nodal cubic) and Exercises 5 and 6. The Lean lines of Proposition 1.2.3, the Lean note of Section 1.2, the Notes of Section 2.1 and step B3.2 of Section 4.1 now follow tamnd/singularity-lean#742.

## [0.12.0] - 2026-12-04

### Added

- Volume 9, Chapter 5 (The tame case of corank one): Section 5.19 (The proof of Theorem 5.1.1 in characteristic 0). A trace lemma shows that a henselian field of residue characteristic $0$ is algebraically maximal (Lemma 5.19.1, Theorem 5.19.2), which gives fact (M1) and the algebraic maximality of the union bases for $p = 0$ (Corollary 5.19.3). The section proves the inputs B3, B5, B7, B9, B10 and B13 for $p = 0$ and Theorem 5.1.1 for $p = 0$ (Theorem 5.19.14) and for each characteristic (Corollary 5.19.15). It follows tamnd/singularity-lean#737, #743 and #744 (refers to #580). The Lean status lines of Sections 5.1, 5.9 and 5.15 to 5.18, of Chapters 11 and 14, and of the introductions of Volume 9 and of Chapter 5 now say that the case $p = 0$ is proved in Lean as a result of this project.
- Volume 9, Section 11.14 (The monomial Jacobian statement along an arc): proves the monomial Jacobian statement for each pair with value group $\mathbb{Z}$, in each dimension (Theorem 11.14.12). This covers the pairs of $\mathcal{C}(3, k)$ with transcendence defect 2 and a discrete value group, and a part of the cell 5. An arc chart replaces the monomial ring of Section 11.13: parameters of independent values, further parameters, and a map into a power series ring that reads off the valuation. On an arc chart, a chart of the lattice lemma with a translation along the arc makes the log Jacobian ideal a monomial (Theorem 11.14.9), and arc charts exist above each model once one exists (Proposition 11.14.10). Rational arc pairs (Proposition 11.14.14), two worked examples in $k[t, u, v]$ and $k[x, y, z]$, four exercises with solutions in Section 11.20, and updates to the introduction, Sections 2.8, 11.6, 11.9, 11.10 and 11.13. A referee check of the section found no mathematical error; it added three small steps to the examples and updated the status lines of Sections 2.8, 11.6 and 11.13. The existence of arc charts for transcendence defect at least 1 and a finitely generated value group stays open (Problem 11.14.15). Result of this project, not in a journal. No outside referee has read this proof. Nothing is in Lean.

### Changed

- Volume 9, Part 8 and the places that cite it: the Lean status of Target T4 now follows tamnd/singularity-lean#777, which adds the module `T4Final`. Corollary 8.1.3, the form of Target T4 with $t_1 \in F$, is proved in Lean for each prime $p$ with no hypothesis other than its own: M($F$), local uniformization and the henselian rationality of $F$. Section 8.10 is rewritten. Theorem 8.10.4 (Target T4 in Lean, with no hypothesis) replaces Proposition 8.10.4 (what remains on main), and the new Corollary 8.10.5 gives the case of transcendence degree 4. The old statements 8.10.5 to 8.10.10 become 8.10.6 to 8.10.11, and Remark 8.10.11 now says what was done and what is open. The status and Lean lines of Sections 8.1 to 8.9 and of the introduction of Part 8 now say the same. The Lean lines and status lists of Sections 3.45 and 3.57, Section 9.2 and the introduction of Chapter 9, Section 11.9, Sections 14.1 and 14.8, and the introduction of Volume 9 now follow Section 8.10. Section 3.45 now gives the Lean names of Lemma 3.45.9 for $s = 1$, Proposition 3.45.10 and Theorem 3.45.12 (tamnd/singularity-lean#700). The completion form of Theorem 8.1.2, with $t_1 \in \hat F$, is not proved in Lean (box A4 of tamnd/singularity-lean#676). The mathematics does not change, and the open problem is not proved.
- Volume 9, Part 8 and the places that cite it: the closure form of Target T4 now follows tamnd/singularity-lean#768 (module `T4ClosureForm`, box A4 of tamnd/singularity-lean#676) and the closure theorems of the module `T4Final` (tamnd/singularity-lean#777). Theorem 8.1.2, parts 3 and 4, is proved in Lean for $t_1$ in a valued field over $F$, which contains the completion form, so Target T4 is proved in Lean in both forms. Theorem 8.10.4 has the new parts 4 and 5 and steps 6 and 7, and the text after its proof explains for the student how Lean reduces the closure form to the form with $t_1 \in F$ (Remark 8.1.4 and Section 8.7). Remark 8.10.11 says that no box of Target T4 is open, and the table has new rows for Theorem 8.1.2 in the completion form, Remark 8.1.4 and Theorem 8.7.3. No statement is renumbered. The Lean lines of Definition 8.1.1, Theorem 8.1.2 and Remark 8.1.4, the Status lists of Sections 8.1, 8.7 and 8.9, the introduction of Part 8, Sections 3.57, 9.2 and 11.9, the introduction of Chapter 9, Sections 14.1 and 14.8, and the introduction of Volume 9 now say the same. The mathematics does not change, and the open problem is not proved.

## [0.11.5] - 2026-12-04

### Added

- Volume 9, Section 7.11 (The second attack on the step by a p-th root): the refereed results of a third research round on (UP$_m$), from the notes A1 to A9 and their referee reports. (J$_m$) is the same as $\mathcal{A}_m$, and it is enough to treat polynomial lines in one chart. Straightening of $p$-closed lines gives (J$_1$) under (G1) to (G4). Good rings along $\nu$, Perron steps and adapted chains give the valuative monomial form for $m = 1$ under (G1) to (G4). The norm view separates orthogonal bases from orthogonal $p$-bases and refutes the first form of the slot conjecture. The split by value group reduces (UP$_m$) to (T$_m$) and two cases. The named tie elements of Chapter 6 are members of systems, and the mixed tie of Corollary 6.31.13 is good for every field of Theorem 6.31.10. The section studies the uncovered set of one test field, and gives a sufficient condition for (J$_m$) by principal log minors. Nothing proves (UP$_m$) for $m \ge 3$, and nothing is in Lean (Statements 7.11.1 to 7.11.105).

## [0.11.4] - 2026-12-04

### Added

- Volume 9, Part 12 (The patching statement): Section 12.13 (Fields that are not algebraically closed), on the kernel K5 of tamnd/singularity-lean#686. It states K5 as Conjecture 12.13.2 and explains why the case of $\bar k$ does not transfer to $k$ (Remark 12.13.3). It reduces to a field that is algebraically closed in the function field (Lemma 12.13.4), proves that local uniformization ascends along each separable algebraic extension (Theorem 12.13.6, Corollary 12.13.7), and shows that a regular modification over $\bar k$ comes from a finite extension (Lemma 12.13.8). Proposition 12.13.9 builds a model over $k$ from a regular blowup over a finite Galois extension. Example 12.13.10 shows that this model can be singular in dimension 4, and Example 12.13.11 gives a threefold whose two small resolutions do not descend while the invariant blowup is regular. Remark 12.13.12 treats imperfect fields and Temkin. Theorem 12.13.14 proves K5 from two open steps, K5.1 (Galois descent) and K5.2 (separably closed fields), and over a perfect field from K5.1 alone. The intro of Part 12 and Section 12.9 point to the new section. Nothing is in Lean.

### Changed

- Volume 9, Section 12.7: Step 5 of the proof of Theorem 12.7.13 now states its claim with all its hypotheses, after a referee reading. The claim asks for a normal projective $V_3$, which Construction 12.7.11 gives, so the proof of Theorem 12.7.13 does not change. The proof now says that the second use of Lemma 12.7.6 needs the projective form of $\mathrm{Princ}_4^{\rm w}$, why $G$ has codimension at least 2 (Theorem 12.2.24, with its Lean form of box D1), and that $\bar G$ is the union of the closures of the points of $G$, which is the form of `IsInFundamentalClosure`. Two new paragraphs treat a complete $V_3$, by the theorem of Raynaud and Gruson, and a proper $W_2$, by gluing, the relative compactification of Nagata and normalization. The book does not use these two forms. The Lean paragraph no longer says that `RemovalStep` is what the proof gives: `RemovalStep` allows each complete normal $V_3$ and a proper morphism from K1, so it is stronger. The plan of tamnd/singularity-lean#686 splits Step 5 into box S5a (`WeakPrincipalizationFourModel` gives `RemovalStepProj`) and box S5b (the scheme form of K1 gives the model form), and both are open in Lean. The new Exercise 9 of Section 12.7, with a hint and a solution in Section 12.12, proves the statement on $\bar G$. The mathematics of Theorem 12.7.13 does not change.

## [0.11.3] - 2026-12-04

### Fixed

- `EDITION` again holds the two lines `version` and `singularity`. Release 0.11.2 (#848) left the file empty, so the tag build of 0.11.2 failed, and the release 0.11.2 has no PDF and no EPUB. Edition 0.11.3 pins the map at commit a7e94e8 of tamnd/singularity (release v0.4.102), and it has the text of 0.11.2.

### Changed

- Volume 4, Section 3.1, node SG0000000V: the Lean line now names `Singularity.IsSncAt`, `Singularity.IsSncAt.map_ringEquiv`, `Singularity.Algebra.SurfaceGerm.isSncAt_reducedTotal` and `Singularity.Algebra.SurfaceGerm.exists_isSncAt_of_chain`, for step B5.2c of tamnd/singularity#5. A new Proposition 4 identifies the local ring of a chart at a prime with the stalk of the blowup, and a new Corollary 5 gives the condition of Definition 3.1.2 at the points of a chain of blowups of local rings. A worked example computes the stalks for the cusp, and Exercises 10 and 11 are new. The Lean lines of Theorem 3.1.8 and Proposition 3 now say that the comparison with the local rings of the blown up surface is still missing.
- Volume 4, Theorem 3.1.8: Steps 3 and 4 of the proof are now also written as one induction on local rings, for step B5.2b of tamnd/singularity#5. A new part defines a curve germ, its total transform and the invariant $\mu$, proves that the exceptional curve meets each strict transform through a point of $E$ transversally and that the contact of two strict transforms goes down by 1 (Lemma 1), proves that $\mu$ goes down strictly (Lemma 2), and gives simple normal crossings after at most $\mu$ blowups by well-founded induction (Proposition 3). A worked example runs the cusp $y^2 - x^3$ to normal crossings in three blowups with the invariant at each step, and Exercise 9 shows that the bound $\mu$ is attained for two curves with contact $n$. The citations [Lip78], [Kol07, Chapter 1] and [Cut04, Chapter 3] are added. The Lean line names the module `SNCInduction` of tamnd/singularity-lean.
- Volume 8, Proposition 2.4.3: the Lean line now names the declarations of step B2.2 in `Singularity/Alteration/NodeBlowup/Family.lean` (the node of a family is free over the base, the charts $t_1$ and $t_2$ are the node of a family over a new base, the charts $u$ and $v$ are smooth, the blowup is flat over the base, the exceptional locus and the inverse image of $Z$ in each chart). Section 2.4 has a new part on the blowup over the base, with a proof, an example and Exercises 5 and 6. Volume 8, Section 4.1: the paragraph of step B2.2 gives the new state.
- Volume 9, Part 12 and Section 2.9: the Lean lines now follow tamnd/singularity-lean#756 (D1), #758 (D3), #761 (E9), #762 (C2) and #765 (A1n). Over an algebraically closed field, Target T8 is now assembled in Lean from exactly three named hypotheses: K1, Step 5 and K2 (`Singularity.T8AssemblyNoCompletion.patchFourAlgClosed_of_kernels'`). Box E9 proves the restriction statement, and boxes E9 and A1n remove the completion statement from the route. Theorem 12.2.24 (Exercise 1 of Section 2.9) is in Lean for a normal model and a complete model. Part 2 of Theorem 12.3.9 (Proposition 2.9.2) is in Lean with proper morphisms in place of projective ones. The claim $\mathrm{E}_2$ of Theorem 12.5.8 (Exercise 5 of Section 2.9) is in Lean with the theorem of Lipman as the named hypothesis `ResolutionOfSurfaces`, and Theorem 12.4.4 (Proposition 2.9.11) is in Lean in each dimension. Section 12.9 now lists the three hypotheses, the tables and the levels. K1, Step 5 and K2 are open, so Target T8 stays open, and the mathematics does not change.

## [0.11.2] - 2026-12-04

### Added

- Volume 9, Chapter 9 (The proof of Target T5): Section 9.15 (Key polynomials and the reduction of the discontinuous part to FIN). The Gauss valuation of a disc, truncation and the fact that $I(Q)$ consists of powers of $p$ give the basic tools (Lemmas 9.15.1 to 9.15.5). Key polynomials of one degree form plateaus (Lemma 9.15.6, Corollary 9.15.7). A key polynomial with $1 \in I(Q)$ gives a Krasner approximant, so no Artin-Schreier equality tower occurs when $t$ is not Krasner approximable and $L(t)/L$ is immediate (Corollaries 9.15.9 and 9.15.10). Remark 9.15.11 records what this adds to Section 9.14, which is not changed. The derivation $D$ is bounded with the constant $C$ if and only if $\sigma(Q) \le C$ for each key polynomial $Q$ (Proposition 9.15.12, Corollary 9.15.13), and $\sigma$ grows along one degree and across record degrees (Proposition 9.15.14, Remark 9.15.15, Example 9.15.16). Through the Kähler seminorm, $D$ is not bounded if and only if the separable algebraic elements are dense (Theorem 9.15.17, relative to [KT18, Lemma 2.4]). So the discontinuous part of (O) lies where FIN fails (Corollary 9.15.18, relative to [KT18] and [Du]). Remarks 9.15.19 and 9.15.20 treat separable approximants and an example of Temkin, and Question 9.15.21 states FIN on (O1) as the next target. Nothing is in Lean.

## [0.11.1] - 2026-12-03

### Changed

- Volume 9, Part 12 and Section 2.9: the Lean lines now follow tamnd/singularity-lean#752 and #733 (#843). Target T8 over an algebraically closed field is assembled in Lean from five named hypotheses (`Singularity.T8Assembly.patchFourAlgClosed_of_kernels`). The kernels K1 and K2 and Step 5 are open. The completion and restriction statements are known, and Lean does not prove them yet. Theorem 12.7.13 (E5) and Proposition 12.7.18 (E7) are in Lean. Theorem 12.7.29 enters Lean only as a named hypothesis. Section 12.9 lists the five hypotheses. Target T8 stays open, and the mathematics does not change.

## [0.11.0] - 2026-12-03

### Changed

- Volume 9, Sections 11.3, 11.4, 11.10 and 11.12 and the introduction of Chapter 11: the Lean lines and the Lean status now follow tamnd/singularity-lean#748 and #741. Theorem 11.3.6 is in Lean in all four parts, and Lemma 11.3.7 is in Lean inside an algebraically closed field with the henselization built in it. Corollary 11.3.8 is not in Lean. Lemma 11.4.5 and Propositions 11.4.6 and 11.4.7 are in Lean for each ring with a family of coordinates, and so for k[x] and its localizations. For a general regular local ring the p-basis is the open Prop `Singularity.RegularParametersArePBasis`. The mathematics does not change.
### Added

- Volume 9, Chapter 9 (The proof of Target T5): Section 9.14 (The Artin-Schreier normal form of discontinuity). Discontinuity of $\partial_1$ is the unboundedness of $\nu(t_1 - R(t_1^p))$ for the normal forms $X\,C(X^p) - A(X^p)$ (Lemma 9.14.1). Their Newton polygon at $t_1$ splits the closest clusters into those that give Krasner approximants and those of size $pi$ with a radius in $\frac{1}{pi}\Gamma$ (Theorem 9.14.3, Corollary 9.14.4), with a residual polynomial and a contraction criterion (Proposition 9.14.5, Corollary 9.14.6). Approximants of bounded degree stay at a bounded distance (Lemma 9.14.9, Corollary 9.14.10). The closest discs can be nested, but their radii lie in $\mathbb{Q} \otimes \Gamma$ (Lemma 9.14.11, Remark 9.14.12). Discontinuity is the largest possible module of Kähler differentials (Lemma 9.14.13), and Krasner approximability is a condition on key polynomials (Theorem 9.14.16). Two worked examples, exercises and a local question with a strategy (Question 9.14.19). Nothing is in Lean.

### Changed

- Volume 9, Chapter 10 and Section 3.58: the other claims of Target T9 are proved in Lean for pCs indexed by $\mathbb{N}$ (tamnd/singularity-lean#730, refers to #722). These are the immediacy (Lemma 3.58.4, part 3), the claim on $E^h$ (Lemma 3.58.5, part 3), the form for a subfield, and Corollary 3.58.14, parts 1 and 2. The Status and Lean lines, the table of Section 10.8 and the new Propositions 10.8.13 to 10.8.16 now say this.
- Volume 9, Sections 10.5, 10.8 and 3.45: the dimension formula of Theorem 10.5.2 and Lemma 10.5.4 (Proposition 10.8.8, and Lemma 3.45.17 for $s = 1$) is proved in Lean (tamnd/singularity-lean#729).

## [0.10.2] - 2026-12-03

### Changed

- Volume 9, Sections 11.5 and 11.10 and the introduction of Chapter 11, Section 2.8, and Volume 5, Sections 4.3 and 4.4 and the introduction: the Lean lines and the Lean status now follow tamnd/singularity-lean#739. Proposition 11.5.7 (Volume 5, Lemma 4.3.12, Steps 4 to 8) is in Lean as `Singularity.toricChartRegular_of_prime`, and the toric step and the monomial step (Theorems 11.5.8 and 11.5.9, Volume 5, Lemma 4.3.12 and Theorem 4.3.14) are in Lean for each prime $p$ with no hypothesis (`Singularity.toricInseparableStep_of_prime`, `Singularity.monomialInseparableStep_of_prime`). Level 4 of the plan in Section 11.10 is done. The mathematics does not change.
- Volume 9, Chapters 13 and 14, Section 2.7 and Section 3.43: the Status and Lean lines now follow tamnd/singularity-lean#735 (boxes B5 and A1 of Target T6). Proposition 3.43.8 (Proposition 13.5.5), Theorem 3.43.9 (Theorem 13.5.6), Corollaries 3.43.10 and 3.43.11 (Corollaries 13.5.7 and 13.5.8) and Theorem 2.7.5 are proved in Lean, and so is arrow (a) over all fields of characteristic $p$ (`rankOneReductionInDim_holds`). Section 13.12 moves boxes B5 and A1 to the main branch, adds rows for the new names, and adds Exercise 8 on the form over one field. The hypothesis `hred` stays in the theorems of `Valuation/T6Statements.lean` until box A7, which is to drop it. The mathematics does not change.

### Added

- Volume 9, Section 7.10 (Reductions of the step by a p-th root): the refereed results of a second research round on (UP_m) for m >= 3, which stays open. It explains why each known theorem misses the step, defines a defect class of a purely inseparable step, gives a criterion with one system and Problem 6.29.24 for two terms when p does not divide n, proves that (UP_m) is equivalent to descent through steps of index p with a criterion by a principal log module, gives criteria for orthogonal bases and the reduction to the elements g_lambda, and lists the conjectures that imply (UP_m) and the open problems (Statements 7.10.1 to 7.10.70).
- Volume 9, Section 11.13 and Section 11.20: a referee check of Section 11.13 and full solutions to its five exercises. The check found no gap in the proof of Theorem 11.13.8. It completes the proof of Proposition 11.13.11, part 1, replaces an unproved claim after it, completes the direct checks of Examples 11.13.14 and 11.13.16, and adds the missing hypothesis $u_1 \in A_1$ to Exercise 11.13.2.
- Volume 9, Section 11.13 (The monomial Jacobian statement beyond dimension 2): proves the monomial Jacobian statement for each pair with transcendence defect 0, in each dimension, so in the cell 2 and for these pairs in dimension 3, through monomial rings and charts of the lattice lemma. It reduces the case of positive transcendence defect to one model, shows why the method fails there, and states the open cases as problems.

## [0.10.1] - 2026-12-03

### Added

- Volume 9, Chapter 9 (The proof of Target T5): Section 9.13 (Closest roots and the discontinuous part of cell 4). A tower of additive equations is fixed by the residue of its first member and lies in the closed field of its coefficients (Theorem 9.13.1), which settles the degenerate case of Remark 9.12.9 (Corollary 9.13.2). Discontinuity of $\partial_1$ is a closure condition (Lemma 9.13.6) and a condition on logarithmic derivatives (Proposition 9.13.7), read off from closest roots (Theorem 9.13.8, Proposition 9.13.9). Krasner approximants are the clusters of size prime to $p$, and on (O1-W) deep clusters have a size divisible by $p$ (Corollary 9.13.11). On (O1) the element $t_1$ has an algebraic type of degree $p^k$ over $L_{t_2}$ (Theorem 9.13.12). Two worked examples, exercises and the next target as an open question. Nothing is in Lean.

## [0.10.0] - 2026-12-03

### Changed

- Volume 6, Section 2.3: a new subsection on the cleaning over an imperfect field, for step B3.6 of tamnd/singularity#7. It defines a Frobenius projection and the cleanness for it (Definition 2.3.6), gives the projection of a $p$-basis and the existence of a projection over each field, and proves Theorem 2.3.7 in full: the cleaning exists, the clean form is unique, and its order is the largest order of a series $g + h^q$. Example 2.3.8 computes the cleaning over $\mathbb{F}_2(t)$ with the $p$-basis $\{t\}$ and compares it with the perfect closure, and two exercises with hints follow. Volume 6, Proposition 2.2.1: the Lean line now names `Singularity.exists_isSeriesPClean_seriesPointTransform_add_pow`, `Singularity.exists_taylor_X_pow_add_C_eq_seriesPCleanPart` and `Singularity.isGreatest_order_add_pow`, and the sentence on what is not in Lean now names only the bound $2m - q$ for a series that is clean only in the sense of Definition 2.3.6.
- Volume 9, Chapter 13, Section 2.7 and Section 3.43: the Status and Lean lines now follow three merged Lean pull requests of Target T6. The gluing lemma (Lemma 3.43.5, Lemma 13.5.2) is proved in Lean in its affine form (tamnd/singularity-lean#710, box B4). Parts 1 and 3 of Proposition 2.7.9 (Proposition 13.8.3) are proved in Lean, and the complete parts of the cells $(2, 2)$ and $(1, 3)$ (Corollary 13.8.6) are proved with the cited theorem of Knaf and Kuhlmann as a hypothesis (tamnd/singularity-lean#716, boxes B8 and A5). The cell $(n, 0)$ over an algebraically closed field of characteristic $p > 0$ (Theorem 13.7.5) is proved in Lean with no hypothesis (tamnd/singularity-lean#728, boxes B6 and A3). Section 13.12 gives the new rows and says what stays open: boxes B5 and A1, B7 and A4, B9 and A6, and A7, and the open kernels K2 and K3 and the ground field step.

## [0.9.16] - 2026-12-03

### Added

- Volume 9, Chapter 11, Solutions to the exercises: full solutions to the exercises of Sections 11.10, 11.11 and 11.12.
- Volume 9, Chapter 5 (the tame case of corank one): Section 5.18 (The proof of Theorem 5.1.1 for a prime p). It states each input B0 to B14 of Remark 5.15.1 in mathematical language and names the section that proves it, proves the rational subfield from B1 to B11 (Lemma 5.18.1) and the property M from B1 to B14 (Proposition 5.18.2), shows that Lemma 3.45.6 gives local uniformization without Target T1 (Remark 5.18.3) and that the statement is empty for $p \ne 0$ not prime (Remark 5.18.4), and gives a reading guide. Lean: the module `T2Proof` of tamnd/singularity-lean#698. These are results of this project; a reader outside the project has not checked them. The characteristic $0$ and Target T3 stay open.
- Volume 9, Chapter 11, Solutions to the exercises: full solutions to the exercises of Sections 11.1 to 11.9, with a corrected form of Exercise 11.3.4.

### Changed

- Volume 9, Chapters 5, 7, 11, 13 and 14 and the introduction of Volume 9: the Lean lines and status rows of Target T2 now say that for a prime $p$ the Lean statements of Target T2 are proved in Lean (tamnd/singularity-lean#698) as a result of this project, and that the characteristic $0$ is open. The ledger of Section 14.8 now records the Lean state of Target T2. The status of kernel K2 and of the open problem does not change.
- Volume 9, Sections 2.9, 12.1 to 12.4, 12.7 and 12.9 and the introduction of Chapter 12: the Lean lines and status rows of Target T8 now record boxes C1, C3, C4, C6, E3 and E8 of tamnd/singularity-lean#686 on `main` at commit 8d1c346. Proposition 12.1.7 is proved in Lean with the two known statements `CompleteNormalCompletion` and `ModelRestriction` as hypotheses (box E9). Section 12.9 now states box A1 over algebraically closed fields and the new kernel K5 for the other fields. K1, K2, E5 and E9 stay open, and Target T8 stays open.

### Fixed

- Volume 9, Sections 5.13 and 5.15 to 5.17: a referee reading of Sections 5.16 and 5.17 and of the table and open list of Section 5.15. Lemma 5.16.5 now gets the term of index $0$ from (b) correctly and no longer assumes that the distance is finite. Theorem 5.16.4 now assumes that a second index of least weight exists. Lemma 5.15.11, part 1, has a complete argument for $x^{g'/q} \in K'(z)$. Proposition 5.17.3 cites [Mat, Section 5] with the statement in place of a doubtful theorem number, and the proof of Theorem 5.17.6 gets the residue field before it uses Proposition 5.17.3. Section 5.17 and the introduction now say that flatness is used for the polynomial extension of Lemma 5.17.1. Each citation of `MonomialTransform` now says that it is Lemma 5.13.7 with a valuation as in part 2, and Section 5.13 now says which of its statements are in Lean.

## [0.9.15] - 2026-12-03

### Added

- Volume 9, Section 7.6 (What is known on the step by a $p$-th root): the state of (UP$_m$) for $m \ge 3$, item C6 of tamnd/singularity-handbook#715. It states the open core exactly: only the immediate elements can fail to be good (Definition 7.6.1, Proposition 7.6.2). New, from research notes A, B and C, each checked again with a full proof: the graded pieces and directions for each value group (Theorem 7.6.7), a finite reduction (Corollary 7.6.8), the attained directions (Proposition 7.6.9), the slot and Hensel lemmas (Lemmas 7.6.10 and 7.6.11), a monomial correction for each value group (Theorem 7.6.12, Corollary 7.6.13), the mixed tie $t + Y$ (Example 7.6.16), a toric criterion (Theorem 7.6.20) with the binomials (Corollary 7.6.21), the example of three squares (Example 7.6.22) and a polynomial form of the finite reduction (Corollary 7.6.23), the derivation module for $m = 2$ (Proposition 7.6.24), the conjecture R$_m$ (Conjecture 7.6.25, Proposition 7.6.26), the ramification budget (Proposition 7.6.28), the link to dependent defect through [KR23] (Proposition 7.6.29), and the step as a hypersurface $W^p = s$ (Proposition 7.6.30). It ranks the known partial results of Sections 6.12 to 6.32 by method, explains why the case $m = 3$ needs local uniformization in dimension $4$, and states six open problems with three lines of attack (Problems 7.6.32 to 7.6.37). Remark 7.6.38 lists the gaps that it found and repaired in the research notes, and the four results of research-B that it dropped. It corrects Section 6.31, which leaves $t + Y$ undecided. It does not prove (UP$_m$) or Target T3 for any $m \ge 3$. The new claims had no check by a second person.

### Changed

- Volume 9, Section 7.1 and the introduction of Chapter 7: the plan now points to Section 7.6 for the open point, and the introduction has a paragraph on Section 7.6.

## [0.9.14] - 2026-12-03

### Added

- Volume 9, Section 12.10 (The cases of Target T8 that are proved). Target T8 holds for each variety with a regular modification (Proposition 12.10.2), and this class contains the toric 4-folds, the 4-folds smooth over a variety of dimension at most 3, some products and the cones over regular 3-folds. Each 4-fold has a proper birational model that is regular over the complement of a finite set of closed points (Theorem 12.10.11). Patching the Abhyankar valuations alone is as hard as Target T8 (Proposition 12.10.16). Nothing new is in Lean.
- Volume 9, Section 12.11 (Worked examples in dimension four). Nine examples compute by hand the join of two blowups along planes, its fundamental locus, a finite cover of the Zariski-Riemann space, a weak principalization, a check of (A$^{\rm w}$) along a fundamental curve, the toric pair of Example 12.8.14, and two examples where the characteristic matters. Nothing new is in Lean.
- Volume 9, Chapter 9 (The proof of Target T5): Section 9.12 (The $p$-degree sorting of the class (O) and the obstruction to towers). A discontinuous derivation forces closure (Proposition 9.12.1), $\tau(F) = 2$ forces the $p$-degree $p^{m+2}$ (Theorem 9.12.2), the three open classes of cell 4 are sorted by $p$-degree (Corollary 9.12.3), and towers of additive equations are obstructed in fields with value group $\mathbb{Z}^m$ (Theorem 9.12.7), with a tower in a Hahn field as a worked example and the next target as an open question. Nothing is in Lean.

### Changed

- Volume 9, Chapter 7 (The proof of Target T3): the Lean lines now read `main` of tamnd/singularity-lean at commit 363d9b0, where the assembly of Target T3 from four named hypotheses is merged (tamnd/singularity-lean#720, refers to #715). Each name of `Singularity.T3Assembly` and the new names `PropertyMWildCorankOne` and `propertyM_of_tame_of_wild` of `TameCorankOne` are now on `main` and not in progress. Lemmas 7.2.2, 7.2.3 and 7.2.7, Proposition 7.4.28, parts 2 and 6, and Lemma 7.4.29, part 1, now name their partial Lean forms in `Singularity.T3CompletionDegree` (tamnd/singularity-lean#709), and Section 7.9 has a new part on that module. The four fields of `T3Hypotheses` are still not proved in Lean, (UP$_m$) is still open for $m \ge 3$, and Target T3 is not proved.
- Volume 9, Sections 12.10 to 12.12: a referee reading. Theorem 12.10.11, Corollaries 12.10.12 and 12.10.13, the computations of Section 12.11 and the solutions of Section 12.12 were checked. Remark 12.10.18, part 1, now compactifies $X$ before it uses Chow's lemma. Remark 12.10.21 no longer says that the greatest common divisor of the degrees of the regular alterations is 1: it is a power of $p$. Remark 12.10.20, part 3, now says that the Frobenius has a source that is not regular. The text after Theorem 12.10.11 no longer says that $Z$ is not projective in general.

## [0.9.13] - 2026-12-03

### Added

- Volume 9, Chapter 9 (The proof of Target T5): Section 9.11 (The Type I case and the open class of cell 4). Condition (C) is tested on the two generators (Theorem 9.11.3), its failure is the Type I case of Dutta at both generators (Corollary 9.11.6), cell 4 and the class (O) are symmetric in $t_1$ and $t_2$ (Theorem 9.11.10), and the open part of cell 4 is stated as three classes (Theorem 9.11.17) with four open questions. Nothing is in Lean.

### Changed

- Volume 4, Lemma 3.1.7 and Theorem 3.1.8: the Lean lines now name `Singularity.Algebra.div_pow_notMem_maximalIdeal_atPrime_pow_succ` (part 4 of the lemma on the local rings of the chart: the strict transform $f/u^m$ has order at most $m$ at each point of $E$) and `Singularity.Algebra.blowupChart_atPrime_contact_add_one` (Step 3 of the theorem: the contact of the strict transforms at the point $t = 0$ is the old contact minus 1), with the helper results of tamnd/singularity-lean#684. The sentence on what is not in Lean yet is narrower: the identification of $B_Q$ with the local ring of the blown up surface is still missing. A second worked example after the rules computes the order of $f/x^2$ for $f = y^2 - x^4$ and the contact of $y$ and $y - x^3$ on the local ring at the point $(x, y/x)$, and new Exercise 8 (with a hint) computes the order of the strict transform of $y^m - x^{m+r}$. Step B5.2a of tamnd/singularity#5.
- Volume 9, Section 11.11: a referee reading. Every step of Lemmas 11.11.3 to 11.11.8, Theorem 11.11.9, Corollary 11.11.10, Proposition 11.11.12, the examples and the exercises was checked. The proof of Lemma 11.11.1, part 3, no longer says that the parameters of Definition 11.11.2 lie in the affine rings. Example 11.11.15 and Exercise 4 now write $t = x/u$, because $x_2$ is already $u$. Example 11.11.17 no longer gives the name $t$ to $u - c_0$. Theorem 11.11.9 is now cited, as a result of this project that no outside referee has read, in Problem 11.6.5, Problem 2.8.16 and its table row, Remark 11.9.7, the table of Section 11.10 and the introduction of Chapter 11.
- Volume 9, Chapter 10 and Sections 3.45 and 3.58: Target T9 is proved in Lean as `Singularity.T9Assembly.propertyMPseudoLimitStep_holds` (tamnd/singularity-lean#717, refers to #722). The Status and Lean lines now say which parts are in Lean, and Section 10.8 explains that the Lean proof replaces Step 5 by `Singularity.T2Transfer.hasPropertyM_of_forall_finset`.

## [0.9.12] - 2026-12-03

### Added

- Volume 9, Section 7.8 (Worked examples, tamnd/singularity-handbook#715): the notions of Sections 7.1 to 7.5 computed by hand on explicit fields. It gives key polynomials, the invariants $s$ and $d$ and a $p$-basis for $m = 1, 2, 3$, a field that is not rational with $d \le m$ from its HR coordinates to M and local uniformization, steps by a $p$-th root for explicit elements, and fields where one hypothesis fails. Example 7.8.5 gives a field in the Setting with $s < d \le m$ for each $m \ge 2$ (Question 6.10.28), and Theorem 7.8.14 proves that $X_1 + T^2$ is good in each rational coordinate system without Theorem 3.47.2. Both are claims with a written proof and no check by a second person. Sections 7.2 and 6.10 now point to Example 7.8.5. This entry was in the block of 0.9.8 by mistake; Section 7.8 was merged after 0.9.11.

## [0.9.11] - 2026-12-03

### Fixed

- `EDITION` now pins the map at commit 25de226 of tamnd/singularity (release v0.4.99). Editions 0.9.6 to 0.9.10 pinned commit 51e8315, which is not in tamnd/singularity. The job "volumes 0 to 9" could not check out the map, so the tag builds of these editions made no PDF and no EPUB, and the same job failed on each pull request.

### Added

- Volume 9, Section 11.11 (The monomial Jacobian statement in low dimension): a proof of MJ(2, k) along the quadratic sequence of the valuation, with a fixed choice of divisors (Lemma 11.11.1, Definition 11.11.2), the rule for the log Jacobian ideal under one quadratic transform (Lemma 11.11.3), monomialization of one element (Lemmas 11.11.4 and 11.11.5), the residual colength and its descent (Definition 11.11.6, Lemma 11.11.7), the tangency lemma from commuting derivations (Lemma 11.11.8), Theorem 11.11.9 and Corollary 11.11.10; the blow-up of a point in dimension n and a reduction of MJ (Propositions 11.11.11 and 11.11.12), a curve blow-up in dimension 3 (Example 11.11.13), the open dimension 3 case (Problem 11.11.14), worked examples and exercises.
- Volume 9, Section 4.8: the proof of Theorem 4.8.24, the Lean proof of the property M of Target T1 (tamnd/singularity-lean#712, refers to #609), in the language of the chapter. The proof now has five steps. Lemma 4.8.25 identifies the union base with $k(x)^h$ and proves a transcendence fact, Proposition 4.8.26 gets an element with a support from the descent of Target T1, and Remark 4.8.27 explains why the proof needs no defect step over a union base. The Conventions now say that the Lean form of a coordinate asks for a finite distance. Sections 11.7, 11.10, 13.9 and 13.10 no longer say that only the local uniformization part of Theorem 4.1.1 is in Lean.
- Volume 9, Sections 10.8 to 10.10: a second referee reading (tamnd/singularity-handbook#722). Section 10.10 now gives complete solutions of the 8 exercises of Section 10.9, including the Newton iterates of Exercise 10.9.3 checked in exact arithmetic. The proof of Proposition 10.9.4 now gives the right reason why the null sequences form an ideal. The hint of Exercise 10.9.1 no longer needs rank one. The solution of Exercise 10.2.3 applies Volume 3, Lemma 3.3.2, twice, and it says that the products $ab'$ and $a'b$ in $Z$ are a sufficient condition for the comparability, not a necessary one. Every Lean name, module and pull request number of Section 10.8 agrees with tamnd/singularity-lean main, and Section 10.8 is unchanged. No outside expert has read these sections.

### Changed

- Volume 3, Section 3.4 and Volume 5, Lemma 1.3.3: new Proposition 3.4.14 proves that the henselization of an algebraic extension $L/K$ is the compositum $K^hL$, and that $[K^hL : K^h] = efd$ for a finite extension, with a full proof, Example 3.4.15 over $\mathbb{Q}(i)$ for $p = 2, 3, 5$ and a new exercise. The Lean lines now name `Singularity.restrictScalars_henselizationOver_eq_sup`, `Singularity.ramificationIndex_mul_residueDegree_mul_henselizationDefect` and `Singularity.exists_etaleGenerator_of_ramificationIndex_eq_one_of_henselizationDefect_eq_one` (tamnd/singularity-lean#674), which prove the second part of Lemma 1.3.3 from $e = 1$, $d = 1$ and a separable residue extension. The equality $K^h = K_0^hK$ is no longer listed as not in Lean. The degree formula $[L : L^Z] = efd$ and Theorem 3.1.4 of Volume 3 are still not in Lean. Step B4.1c of tamnd/singularity#6.
- Volume 9: the property M of Target T1 is proved in Lean for each prime $p$ (tamnd/singularity-lean#712, release 0.5.3). Section 4.8 adds Theorem 4.8.24 with its Lean names `Singularity.PropertyMDefectOneFinitelyGenerated p r` and `Singularity.T1PropertyM.propertyMDefectOneFinitelyGenerated_holds`, the steps of its Lean proof (the descent of Target T1, Proposition 5.9.2 and Theorem 5.10.3, without Proposition 5.4.9) and seven rows of the table. The Lean lines and Status notes of Sections 4.1, 4.6, 5.1, 5.9, 5.10, 5.14, 5.15, 8.8 to 8.10, 11.7, 11.10, 13.9, 13.12, 14.1 and the ledger of Section 14.8 no longer say that this property is not in Lean. The case $p = 0$ is not proved, box F2 of tamnd/singularity-lean#676 is still open, and no reader outside the project has checked the Lean proof. The mathematics does not change.
### Added

- Volume 9, Section 12.12 (Hints and solutions to the exercises of Part 12). It gives a hint and a complete solution for each of the exercises of Sections 12.1 to 12.8, and the known state for the four open Exercises 12.8.10 to 12.8.13. Exercises 12.6.3, 12.6.4, 12.8.7 and 12.8.8 are repaired in their sections: 12.6.3 was not well posed, 12.6.4 was false as stated and now principalizes on the nonsingular model $V_1$, 12.8.7 now assumes that $R$ is essentially of finite type over a field, and 12.8.8 now says that its last claim assumes K1. The introduction of Chapter 12 lists Sections 12.10 to 12.12.

## [0.9.10] - 2026-12-03

### Added

- Volume 9, Chapter 14 (The assembly of the open problem, Target T0, tamnd/singularity-handbook#755), Sections 14.1 to 14.8. Theorem 14.1.3 (with its full proof as Theorem 14.6.2) gives $\mathrm{Res}(p, 4)$ from the kernels K2 and K3, the ground field $\mathrm{G}(p)$ and the patching $\mathrm{P}(p)$, and Proposition 14.1.4 gives the converse. Section 14.3 proves local uniformization in each dimension from the cells by strong induction. Section 14.5 treats the ground field and says why its descent is open. Section 14.7 gives the same assembly in each dimension $n \ge 4$ (Theorem 14.7.5) with the exact list of open statements. Section 14.8 is the ledger of all named statements with their state on paper and in Lean (tamnd/singularity-lean#702). The four hypotheses are open for each prime $p$, so the chapter does not prove the open case.
- Volume 9, Section 11.12 (The tame part of the cell of corank one, tamnd/singularity-handbook#735). It proves that the tame pairs of corank one meet the hypotheses of Theorem 5.1.1 before and after a step, and that a step has a trivial defect exactly in case R (Lemma 11.12.1). It proves Corollary 11.8.9, part 1, from Theorem 5.1.1 and Lemma 3.50.6, without Proposition 3.50.7 or Theorem 11.8.7 (Theorem 11.12.2), and Target T7, T7$^{\mathrm{rc}}$ and T7$^{\mathrm{M}}$ in the tame part of the cell 4 without the hypothesis of Proposition 11.9.4 (Corollary 11.12.3). These results have the standing of Theorem 5.1.1, a claim with a complete written proof. Remarks 11.12.4 to 11.12.6 list the statements of Chapter 5 that give local uniformization after the step, the standing of each input in the handbook and in Lean, and why Corollary 11.8.9, part 2, stays a claim. Proposition 11.12.7 proves a step of case R from the property M below. Problem 11.12.8 states the open step of case R over a wild pair with only local uniformization below. Examples 11.12.9 and 11.12.10 give a tame pair with steps of both cases and a wild step of case R where the first model is not regular.
- Volume 9, Sections 11.8, 11.9 and 11.10 and the introduction of Chapter 11: the standing of the tame part after Section 11.12. Corollary 11.8.9, part 1, is now Theorem 11.12.2, and Proposition 11.9.4 is replaced by Corollary 11.12.3. Both are proved from Theorem 5.1.1, which is a claim by its Status. Corollary 11.8.9, part 2, stays a claim. The Lean lines say that the inputs of the Lean forms of Theorem 5.1.1 are proved on main and that no theorem on main puts them together. The table of Section 11.10 lists the statements of Section 11.12, and the introduction lists the new section.
- Volume 9, Chapter 9 (The proof of Target T5): Section 9.8 (The topological transcendence degree and the field $F_*$). It defines the closures and the invariant $\tau(F)$ (Definition 9.8.1), proves the isometric transport and the theorem of two against one (Lemma 9.8.3, Theorem 9.8.4, after Temkin), the test with two generators (Lemma 9.8.5), that $\tau(F) \ne 0$ in T5-R (Proposition 9.8.6), that $\tau = 2$ excludes the criteria (C), (D) and (F) of Theorem 9.5.22 (Proposition 9.8.8), the finite distance when $\tau = 2$ and the descents from the field of condition H2 of Proposition 9.5.8 (Theorem 9.8.9, Corollary 9.8.10), that the two conditions of the part (Q-a) of Question 3.59.23 are equivalent and force $\tau = 1$ (Corollary 9.8.11), the coefficient lemma and the field $F_*$ with $\tau(F_*) = 2$ and M($F_*$) (Lemmas 9.8.13 and 9.8.14, Theorem 9.8.15), and the $p$-degree and separability tests for the inseparable case (Lemmas 9.8.18 and 9.8.19, Propositions 9.8.20 to 9.8.23). It cites Theorems 9.4.6 and 9.5.16 and does not prove them again. The questions whether $F_*$ lies in cell 4, the exchange over the completion, and whether a field with $\tau = 2$ lies in cell 4 stay open (Questions 9.8.17, 9.8.24 and 9.8.26).
- Volume 9, Chapter 9 (The proof of Target T5): Section 9.9, worked examples at the second level. Two lemmas on the coefficients of Hahn series and on the transcendental type (Lemmas 9.9.1 and 9.9.2), Test 1 and Test 2 with every value computed (Examples 9.9.3 and 9.9.4), one field for each decided cell, among them a new field in cell 2 and not in cell 1 (Examples 9.9.5 to 9.9.9, with Propositions 3.58.13, 3.59.20 and 3.59.22 made explicit), the field $F_*$ in Setting S with $\tau = 2$ and M by descent (Example 9.9.10), the test bed of Cossart and Piltant (Example 9.9.11), a summary table and nine exercises with hints.
- Volume 9, Chapter 9 (The proof of Target T5): Section 9.10 (The étale exchange in a completion and the reduction of cell 4). It defines a continuous derivation on the closure $L_V$ of $K_0(V)$ (Lemma 9.10.1), proves a perturbation lemma (Lemma 9.10.2) and the étale exchange: $L_V$ is finite and separable over $L_\ell$ whenever $\partial\ell \ne 0$ (Theorem 9.10.3). It shows that finite extensions of a completion are completions (Lemma 9.10.7, Proposition 9.10.8), that M($F$) holds when $F$ is algebraic over one $L_u$, separable or not (Theorem 9.10.9, Corollary 9.10.10), which closes the inseparable case of Corollary 9.5.18 and Proposition 9.8.22, and it sharpens the descent from the field of condition H2 (Theorem 9.10.13). It defines the class (O) (Definition 9.10.15) and reduces cell 4 to M on (O) (Theorem 9.10.16). Question 9.10.17 is open.

## [0.9.9] - 2026-12-03

### Added

- Volume 9, Part 8 (Target T4, tamnd/singularity-handbook#717). Section 8.10 (The Lean proof) maps each statement of Part 8 to its Lean name in tamnd/singularity-lean, with the status of each statement on main: the Lean assembly (Theorem 8.10.2), the Lean completion principle (Theorem 8.10.3) and the rational field $k(x, z)$ in the setting of Target T1 (Proposition 8.10.5). Section 8.11 (Hints and solutions) gives a full solution of each of the 51 exercises of Sections 8.1 to 8.9. A second full reading of Part 8 as a referee corrected Example 8.8.6 and proved the case $\nu(z - t) = \lambda$ of the perturbation (Proposition 8.7.9). The Lean status lines of Part 8 and of Section 5.10 agree with tamnd/singularity-lean main. Target T4 is not yet proved in Lean, and the open case is not proved.

## [0.9.8] - 2026-12-03

### Added

- Volume 9, Sections 9.4 and 9.5 (The proof of Target T5): Section 9.4 (The descent by perturbation of one coordinate) proves that M goes down from $B(\eta)$ to $F$ at a finite distance to $B^{ac}$ (Theorem 9.4.6), that the henselization keeps the type (Theorem 9.4.10), and the dehenselization (Proposition 9.4.14), and it shows that the analogue of Theorem 9.4.10 for the algebraic type is false (Example 9.4.18). Section 9.5 (The step of algebraic type and the exchange) proves that (K) only puts a root into $F^h$ (Lemma 9.5.3), the descents of Propositions 9.5.6 to 9.5.9, SLE equivalent to SLE$_F$ (Theorem 9.5.10), the conditional infinite relative degree (Proposition 9.5.11), the intrinsic test (F) for the gap (Theorem 9.5.16), and the proved part in cell 4 (Theorem 9.5.22). No outside expert has read them.
- Volume 9, Section 11.10 (The formal proof). It reads the Lean statement `Singularity.LocalUniformizationPthRootStep p n` hypothesis by hypothesis and proves that it matches Target T7 (Proposition 11.10.1), reads the Lean case split into case R and case D (Proposition 11.10.2), lists the Lean name of each numbered statement of Sections 11.1 to 11.9, describes the plan of tamnd/singularity-lean#685 level by level, explains the check of the axioms and the hypotheses stated as propositions, and reads the Lean proof of Theorem 11.3.6, part 1, line by line (Example 11.10.3). The introduction of Chapter 11 lists the new section. Target T7 has no Lean proof.
- Volume 9, Sections 11.1 to 11.9: a referee pass. Section 11.9 now says that for $n = 4$ Target T7$^{\mathrm{rc}}$, not Target T7, is equivalent to the kernels, and that the wild part of the cell 4 is equivalent to the half of T3($3$) on local uniformization. Section 11.6 no longer says that blow-ups of strata cannot make a log Jacobian ideal monomial when it is not generated by monomials. Other fixes: an index clash in the proof of Lemma 11.2.1, the conclusion of Exercise 4 of Section 11.3, the dimension of the toric chart in Section 11.5, and a wrong example number in Section 11.8.
- Volume 9, Chapter 9 (The proof of Target T5): two new sections. Section 9.6 gives henselian rationality at the second level: algebraic approximations and the transcendental type (Lemma 9.6.1), condition (T) of Section 3.60 as cell 2 (Remark 9.6.2), the Frobenius distance and the exact Artin-Schreier distance without class separation (Lemmas 9.6.3 and 9.6.4), the new data given by the generators of T5-HR (Lemma 9.6.5), the separable and inseparable parts of a finite immediate extension (Lemma 9.6.6), the tame reduction and the chain of defect steps over $N_2$ with $N_1$ in the place of $K_0^h$ (Proposition 9.6.7), the properties (B1) to (B8) for the base $N_1(y)$ (Remark 9.6.8), the density of $N_1[t_2]$ (Lemma 9.6.9), T5-HR for two kinds of defect steps (Proposition 9.6.10), the open dominant index theorem at the second level (Question 9.6.11), the Frobenius base $N_1^{1/q}$ and the failure of Lemma 4.3.5 (Lemma 9.6.12), the Hasse derivative repair as an approximate grading with the loss $(q - 1)\kappa$ (Proposition 9.6.13, Example 9.6.14, Remark 9.6.15), the second level Frobenius reduction (Definition 9.6.16), the exact distance of $T$ under two open hypotheses (Corollary 9.6.17), the obstructions (O0) to (O4) (Question 9.6.18) and the subfamily of Proposition 3.60.27 (Example 9.6.19). Section 9.7 gives the cases that stay open: M for a good pair inside the henselization (Proposition 9.7.1), the proved part of T5-R (Theorem 9.7.2), the ping-pong tower and its bound (Lemma 9.7.3), the open questions on the relative degrees (FIN) and (NAM), the infinite gap, a root in the henselization, Q-a in the simultaneous total gap, Q-b, the compositum and the general statements (Questions 9.7.4 to 9.7.10), the open statements of T5-HR, the relation to Problems 2.6.19, 2.6.20 and 2.6.21 (Remark 9.7.11), and an exact account of dimension four. Sections 3.59 and 3.60 get a pointer to these sections and stay research reports.
- Volume 9, Section 10.8 (The formal proof, tamnd/singularity-handbook#722). It states the Lean target `Singularity.PropertyMPseudoLimitStep` (Theorem 10.8.1) and compares each hypothesis with Theorem 10.1.1. The Lean proof does not use the function field, the rank one or $k \subseteq W$ (Remark 10.8.2). It compares the Lean definitions of states, monomials, divisibility and the property M with Section 10.2 (Remark 10.8.3). It takes the Lean modules one at a time: Kaplansky's lemma, where Lean proves part 1 from part 3 (Proposition 10.8.4), the Taylor bound (Proposition 10.8.5), the rules and the property M from finite sets, which replaces Step 5 (Proposition 10.8.6), the polynomial state (Propositions 10.8.7 and 10.8.8), the rules in general form (Proposition 10.8.9), Steps 3 to 5 (Proposition 10.8.10) and the assembly (Theorem 10.8.11, Remark 10.8.12). A table gives each statement of Chapter 10 with its Lean name, its module and its status. Lemmas 10.3.7 and 10.4.1 are proved in Lean (PR #694), and the Lean proof of Theorem 10.1.1 is in progress (tamnd/singularity-lean#677).
- Volume 9, Section 10.9 (The henselization of a valued field of rank one, tamnd/singularity-handbook#722). It defines the henselization inside a henselian field (Definition 10.9.1), proves its universal property (Proposition 10.9.2), the lemma of Hensel in a complete field of rank one (Lemma 10.9.3), the completion (Proposition 10.9.4), and the density of a field of rank one in its henselization (Theorem 10.9.5). Corollaries 10.9.6 and 10.9.7 give the consequences for pseudo Cauchy sequences over $E$ and over $E^h$. Examples treat $k(u)^h$ inside $k((u))$ and a field of rank two that is not dense in its henselization.
- Volume 9, Section 13.12 (The formal proof, tamnd/singularity-handbook#737). It gives a guide to the Lean definitions of Chapter 13 with their files (Definitions 13.12.1 to 13.12.7), a table of the numbered statements of Sections 13.1 to 13.11 with their Lean names, files and states, the cited and the open hypotheses with their sources, the main theorems as they are on the main branch of tamnd/singularity-lean (Theorems 13.12.10 and 13.12.12, Corollary 13.12.13, with the hypotheses `hred` and `hT1`), the planned final forms and the boxes of tamnd/singularity-lean#687 that remove each hypothesis (Remark 13.12.14), the proof that the open hypotheses follow from local uniformization in dimension 4 (Proposition 13.12.15), the check of the axioms, and what a Lean proof with a hypothesis means. Remark 13.12.9 lists the Lean lines of Section 13.1 that the Lean pull request #703 made out of date. Proposition 13.12.15 is Proposition 13.11.1, part (a), in Lean terms. The introduction of Chapter 13 has a paragraph for Section 13.12, no longer says that Section 13.12 is not written, and its Lean paragraph now says that the dimension formulas and the Lean form of Theorem 13.1.7 with two named hypotheses are on the main branch.
- Volume 9, Section 10.10 (Solutions to the exercises, tamnd/singularity-handbook#722). It gives complete solutions of the 29 exercises of Sections 10.2 to 10.7, with the numbers of Test 1 and Test 2 checked again in exact arithmetic. Exercise 10.6.4 now has an explicit example in Test 1 where part 3 of Lemma 10.6.1 fails for products, and Exercise 10.7.5 shows that $z \notin E(t_2)$ for every choice of $z$. Exercise 10.5.4 is repaired: it now says that $F = E(t)$ is the field of rational functions in $t$, instead of asking to prove that $t$ is transcendental.

### Changed

- Volume 9, Sections 13.1 and 13.12: the Lean lines of Section 13.1 name the statements of `T6Statements.lean` that are on the main branch of tamnd/singularity-lean (#703), and Remark 13.12.9 now gives only the difference for the cell $(4, 0)$.
- Volume 9, Sections 13.5 to 13.8, referee review (tamnd/singularity-handbook#737). Section 13.5 fixes the class of rings in Remark 13.5.9 (local domains are not closed under quotients), completes the proof that $R_{\mathfrak{p}} = \mathcal{O}_{\nu_1}$ in the cone example, and lists the inputs of Corollary 13.5.7. Section 13.6 fixes a cross reference, cites the dimension of the rings of Proposition 13.6.2 correctly, and proves that the model of Cossart and Piltant can be made integral in Theorem 13.6.6. Section 13.7 applies (M2) to the right field in Proposition 13.7.4, completes the irreducibility in Example 13.7.11, expands the monomial example in $\mathbb{Z}^4$ (Example 13.7.10) and adds an exercise. Section 13.8 proves that a smooth model gives the affine form of local uniformization, corrects the table of the cell $(2, 2)$ and expands the discrete example in the cell $(1, 3)$ (Example 13.8.8). The Status and Lean lines of the four sections now match the Lean names on the main branch.
- Volume 9, Sections 13.1 to 13.4: a referee review. Each numbered statement has a Status line and a Lean line, and the Lean lines name the proved files `T6DimensionFormula.lean` and `T6Coarsening.lean`. Fixed errors: Section 13.2 no longer says that (D2) can fail for a complete local domain (complete local domains are catenary, and the failure is Nagata's for other local domains); the hint to Exercise 2 of Section 13.3 uses the right inequalities; Section 13.4 no longer says that $k(y_1, \dots, y_d)$ is not separable over $k$ (the failure of smoothness comes from a field that is not perfect), corrects the models of Example 13.4.10, and states correctly which theorem of Cossart and Piltant arrow (b) needs. Gaps filled: the factors of $(X - \alpha)^p$ (Lemma 13.1.9), the attained height (Theorem 13.2.7), the ring $C'$ (Lemma 13.2.8), the irreducibility and the degree argument of Example 13.2.9, the converse in Lemma 13.3.1, part 4, Propositions 13.3.6 and 13.3.7, the case $c = 0$ in Lemma 13.3.10, the residue in Example 13.3.12, the equivalence in Corollary 13.4.6, Example 13.4.9 with no use of $\mathrm{LU}(p, 1)$, and Remark 13.4.8. New worked examples: Example 13.1.12 (four valuations and their invariants) and Example 13.2.15 (Lemma 13.2.5 on the cone). The two checker warnings of Section 13.3 are gone.
- Volume 9, Chapter 10: Remark 10.1.2 and the introduction of the chapter point to Section 10.8. The Lean lines of Theorem 10.1.1, Lemmas 10.3.2, 10.3.7 and 10.4.1, Theorem 10.5.2 and Lemma 10.5.4 give their state in Lean.
- Volume 9, Sections 10.1, 10.3 and 10.7: the density of a field of rank one in its henselization now points to Theorem 10.9.5 and is no longer quoted from [Kuh-book]. The proof of Proposition 10.7.4, part 3, now uses Proposition 3.23.20 only over $K_0$, and passes from $E$ to $E^h$ by Corollary 10.9.6. The introduction of Chapter 10 has a paragraph on Section 10.9.

### Changed

- Volume 9, Sections 9.1 to 9.3, after a careful reading: a good pair is now defined as in Section 9.7, with the proof that the two forms agree, and Section 9.1 shows that the algebraic type puts the data in Setting S. Lemma 9.3.4 fixes $n_0 = 1$ for constant polynomials, which Theorem 9.3.7 uses. Example 9.3.9 no longer says that the obstruction in its third case is only to the method, because M($F$) is open there, and it names the good pair $(\zeta, t_2)$ in the cases of Proposition 3.59.22. Section 9.1 and the introduction of Chapter 9 no longer say that Sections 9.6 and 9.7 are planned. No statement is renumbered.
- Volume 9, Section 7.9 (The formal proof), item C8 of tamnd/singularity-handbook#715. It reads the Lean statement of Target T3 line by line against Problem 6.1.2 and Definitions 7.1.1 and 7.1.2 (Definition 7.9.1), states (UP$_m$) in Lean and proves that its two forms agree (Definition 7.9.2 and Proposition 7.9.3, tamnd/singularity-lean#690), gives the named hypotheses and the structure `T3Hypotheses` with the handbook number and the source of each field (Definitions 7.9.4 to 7.9.6), and writes the proofs of the draft assembly (Lemma 7.9.7 to Corollary 7.9.12). The draft is in progress (tamnd/singularity-lean#673) and not merged. A table gives the Lean name and the status of each numbered statement of Sections 7.1 to 7.5 that has a Lean counterpart, and a part explains how to check the axioms with `#print axioms`. Target T3 is not proved in Lean, and (UP$_m$) stays open for $m \ge 3$.

### Changed

- Volume 9, Sections 7.1 to 7.5: 22 statements with a Lean counterpart now have a Lean line in place of "This statement is not in Lean.", and the Status part of each section says what is in Lean. No statement changed.
- Volume 9, Sections 13.9 to 13.11: referee pass. The proof of Theorem 13.10.2 now names the ground field and the cited form of each input for arrows (a) and (b), says that each nontrivial valuation has $r \ge 1$, and checks the exact hypotheses of Target T1 and of [KK09, Theorem 1.5] in each cell. Proposition 13.11.1 now states that its direction from K2, K3 and $\mathrm{G}(p)$ to $\mathrm{LU}(p, 4)$ assumes the inputs of Theorem 13.10.2. The proof of Proposition 13.11.9 no longer uses one symbol for two fields. The Status lines of Theorems 13.9.4 and 13.9.8 give the reading status of their sources. The Lean lines use the names of `T6Statements.lean` on the main branch. Examples have Status and Lean lines, and exercises have hints.

### Changed

- Target T0 (tamnd/singularity-handbook#755): the status page of Volume 0 states Target T0 with its status. Theorem 14.1.3 is conditional on the open statements K2, K3, $\mathrm{G}(p)$ and $\mathrm{P}(p)$, and its Lean form is in progress (tamnd/singularity-lean#702). Volume 9, Sections 2.5 and 2.7 point to Chapter 14 and Theorem 14.1.3.
- Volume 9, Section 7.7 (The small cases m = 1 and m = 2): the wild condition for $m = 1$ and $m = 2$ with examples of groups and fields (Lemmas 7.7.1 and 7.7.3), the proof of (UP$_1$) of Section 6.13 written again in full (Lemmas 7.7.5 to 7.7.13, Theorems 7.7.7, 7.7.14 and 7.7.15), T3($1$) by the route of Giraud with its list of inputs (Corollary 7.7.16, Remark 7.7.17), (UP$_2$) and T3($2$) from Theorem 3.48.7 (Corollary 7.7.21), the hypersurface form of (UP$_m$) (Proposition 7.7.22), why there is no elementary proof of (UP$_2$) (Remark 7.7.23), five worked examples, and four small gaps in Section 6.13 with their repairs (Remark 7.7.29). Nothing is claimed for $m \ge 3$.

## [0.9.7] - 2026-12-03

### Added

- Volume 9, Sections 12.7 and 12.8 (tamnd/singularity-handbook#736). Section 12.7 (Dimension 4: the route through the fundamental theorem) proves in full the first half of Theorem 3.24.4 (Theorem 12.7.2), Theorem 3.24.13 with Proposition 3.24.21 (Theorem 12.7.13), the chain criterion (Theorem 12.7.15), the divisorial case (Proposition 12.7.18) and Theorem 3.29.11 (Theorem 12.7.29). Section 12.8 (The open kernels) states the kernels K1 to K4, gives their known cases and the point where each known method stops, and proves that direct factorization in dimension 3 fails (Theorem 12.8.12). Target T8 and the kernels stay open.
- Volume 9, Sections 11.7 to 11.9 (The proof of Target T7, continued). Section 11.7 (The known cells) proves that each step with $s = 0$ is in case R (Lemma 11.7.1), proves local uniformization and Target T7 for $n = 1$ (Proposition 11.7.2), and assembles Target T7 in the cell 1 from [Abh56s], [CP08], [CP09] (Theorem 11.7.3), in the cell 2 from [KK05, Theorem 1.1] (Theorem 11.7.4) and in the cell 3 from Theorem 4.1.3 with the property M and a good ring on each field of the tower (Theorem 11.7.5 and Corollary 11.7.6). Section 11.8 (The property M across the step) defines Target T7$^{\mathrm{M}}$ (Definition 11.8.2), proves Propositions 2.8.17 and 2.8.18 in full (Propositions 11.8.3 to 11.8.6), proves that T7$^{\mathrm{M}}$ is equivalent to Problem 2.8.19 (Theorem 11.8.7) and proves it for a finitely generated value group and for $n \le 3$ (Theorem 11.8.8); the tame case is a claim (Corollary 11.8.9). Section 11.9 (The cases that stay open) proves Target T7 for a discrete value group (Proposition 11.9.2) and that for $n = 4$ Target T7 in the cells 4 and 5 is equivalent to the kernels K2 and K3 (Theorem 11.9.3), states the open cases with what is known and the smallest open statement (Problems 11.9.5, 11.9.6, 11.9.8 and 11.9.9), and gives a table of the cells. The introduction of Chapter 11 lists the new sections. Target T7 for $n = 4$ in the cells 4 and 5 stays open.
- Volume 9, Sections 13.9 to 13.11 (tamnd/singularity-handbook#737). Section 13.9 treats the cell $(3, 1)$: torsion free groups of finite rational rank (Lemma 13.9.1), the cell as the Setting of Chapters 4 to 7 with $m = 3$ (Lemma 13.9.2), its three parts (Lemma 13.9.3), the finitely generated part by Theorem 4.1.1 (Corollary 13.9.5), kernel K2 (Conjecture 13.9.6), the tame and the wild part (Theorems 13.9.7 and 13.9.8, claims) and the split of K2 (Proposition 13.9.9). Section 13.10 lists the invariants in transcendence degree 4 (Lemma 13.10.1), gives the table of the cells with the status and the source of each row, proves Theorem 13.1.7 from the table (Theorem 13.10.2), states the part with no open hypothesis (Corollary 13.10.3), the step $\mathrm{G}(p)$ (Definition 13.10.5) and the result over each field (Corollary 13.10.6). Section 13.11 states kernel K2, kernel K3, $\mathrm{G}(p)$ and the patching of Layer II (Conjectures 13.11.2, 13.11.4, 13.11.7 and 13.11.11), proves that the first three are the open part of Layer I (Proposition 13.11.1), splits K3 into three parts (Proposition 13.11.5), collects what holds over each field (Proposition 13.11.8), shows that a general descent along purely inseparable extensions would give local uniformization (Proposition 13.11.9), and says where each known method stops. No open statement is proved.

### Changed

- Volume 9, Section 3.43: the remark after Lemma 3.43.5 now says that $R'$ is a subring of $R_\mathfrak{p}$, with the reason, and the introduction of the section points to Sections 13.10 and 13.11. Section 2.7 points to Section 13.10 after the table of the cells. The introduction of Chapter 13 has paragraphs on Sections 13.9 to 13.11.

## [0.9.6] - 2026-12-03

### Added

- Volume 9, Sections 11.4 to 11.6 (The proof of Target T7, continued). Section 11.4 (The normal form) gives the $p$-basis of a regular local ring, coordinates and their derivations (Lemma 11.4.1), the log derivations and the log Jacobian ideal (Definition 11.4.2 and Lemma 11.4.3), the Taylor basis (Lemma 11.4.4), and proves Lemma 2.8.8 and Propositions 2.8.9 and 2.8.10 in full (Lemma 11.4.5 and Propositions 11.4.6 and 11.4.7), with the converse (Corollary 11.4.8). Section 11.5 (The monomial step) proves Volume 5, Theorem 4.3.14 in full (Theorem 11.5.9): the end cases (Proposition 11.5.5), the lattice and the toric chart (Lemma 11.5.6), the regularity of the local ring of the toric chart, Steps 4 to 8 (Proposition 11.5.7), and the toric step (Theorem 11.5.8). It ends with Corollary 2.8.11 (Corollary 11.5.10). In Lean, Proposition 11.5.7 is still the hypothesis `Singularity.ToricChartRegular`. Section 11.6 (The monomial Jacobian statement) states $\mathrm{MJ}(F, \nu)$ (Definition 11.6.1), proves Propositions 2.8.13 and 2.8.14 and Corollary 2.8.15 in full (Propositions 11.6.2 and 11.6.3 and Corollary 11.6.4), states $\mathrm{MJ}(n, k)$ as Problem 11.6.5, open for $n \ge 4$, and explains why it is hard with blow-ups of strata (Lemma 11.6.6) and case D (Lemma 11.6.8). Each section has worked examples and exercises with hints. The introduction of Chapter 11 describes the three sections.
- Volume 9, Section 7.5 (Henselian rationality gives local uniformization): part 3 of Theorem 7.1.3 with complete proofs for students. It restates the property M (Definition 7.5.1), Lemma 3.45.6 (Lemma 7.5.3), Lemma 3.45.7 (Lemma 7.5.4), Lemma 3.45.8 (Lemma 7.5.5), the Krasner step (Lemma 7.5.6), the key polynomial machinery of Section 3.46 (Definitions 7.5.9 and 7.5.15 to Lemma 7.5.21), Theorem 3.47.2 in case (a) (Proposition 7.5.29 and Theorem 7.5.30) and Proposition 3.50.7 (Theorem 7.5.36). The quoted results of Kuhlmann, Nart and Nart-Novacoski are Theorems 7.5.11 to 7.5.13. New: a short proof that a value group that is not finitely generated gives an infinite chain (Proposition 7.5.22), the base field of a wild field (Corollary 7.5.23), the criterion for $F \subseteq K^h$ (Lemma 7.5.7), the étale lift (Corollary 7.5.8), and a direct route from HR to local uniformization without M (Lemma 7.5.37, Proposition 7.5.38, Corollary 7.5.39, Remark 7.5.40). Remark 7.5.42 is item C7 of tamnd/singularity-handbook#715: it lists each step of the proof of Theorem 3.47.2 in case (a) that was checked, and seven gaps with their repairs. No false step was found. The new claims had no check by a second person.
- Volume 9, Sections 13.7 and 13.8 (tamnd/singularity-handbook#737). Section 13.7 proves the Abhyankar cell $(n, 0)$ over an algebraically closed field (Theorem 13.7.5): a monomial subfield $k(x)$ has local uniformization, fact (M1) holds with no extra variable (Proposition 13.7.3), so $F$ lies in the henselization of $k(x)$ and $k(x)$ is dense in $F$ (Proposition 13.7.4). It states the cases over a perfect field and over each field with [KK05] and [Cut20], and it shows where the separability of the residue field enters (Remark 13.7.9). Section 13.8 states [KK09, Theorem 1.5] in its exact form (Theorem 13.8.2), proves Proposition 2.7.9 in full (Proposition 13.8.3), compares the complete case with a monomial subfield (Proposition 13.8.4), and gives the complete parts of the cells $(2, 2)$ and $(1, 3)$ (Corollary 13.8.6). Both sections have examples, among them a monomial valuation of $k(x_1, \dots, x_4)$ with $\Gamma = \mathbb{Z}^4$ and a discrete valuation of rank one in the cell $(1, 3)$, and exercises with hints. The T6 Lean names are marked in progress (tamnd/singularity-lean#687). The parts of the cells $(2, 2)$ and $(1, 3)$ outside the complete case stay open.
- Volume 9, Sections 13.5 and 13.6 (tamnd/singularity-handbook#737). Section 13.5 proves arrow (a): the center of a coarsening (Lemma 13.5.1), the gluing lemma with all five steps (Lemma 13.5.2, which is Lemma 3.43.5), Proposition 3.43.8 with Steps (i) to (iii) (Proposition 13.5.5), Theorem 3.43.9 (Theorem 13.5.6) and Corollaries 3.43.10 and 3.43.11 (Corollaries 13.5.7 and 13.5.8). Remark 13.5.9 compares them with [NS14, Theorem 1.1] and [Tem23, Theorem 2.3.1]. Examples 13.5.3 and 13.5.4 are Examples 3.43.6 and 3.43.7, and Example 13.5.10 follows the proof on the cone. Section 13.6 proves $\mathrm{LU}(p, 0)$ and $\mathrm{LU}(p, 1)$, proves that a resolution of each affine model gives local uniformization (Lemma 13.6.4), deduces $\mathrm{LU}(p, 2)$ from Lipman and $\mathrm{LU}(p, m)$ for $m \le 3$ from Cossart and Piltant (Theorems 13.6.5 and 13.6.6), and lists the field and the input of each use in transcendence degree 4 (Proposition 13.6.8). It gives a regular center that is not smooth (Example 13.6.3) and an Abhyankar valuation with an inseparable residue field (Example 13.6.9). The Lean proofs of the gluing lemma and of Proposition 13.5.5 are in progress (tamnd/singularity-lean#687). $\mathrm{Core}(p, 4)$ stays open, and the sections do not prove local uniformization in transcendence degree 4.

### Changed

- Volume 8, Section 2.2: a new subsection "The named hypothesis in Lean" states Hypothesis 2.2.11 (the moduli of stable curves, Lean form), explains each of its parts and why the proof needs it, proves that the stable curves satisfy it (Proposition 2.2.12) and its first consequences (Corollary 2.2.13), checks it on Example 2.2.3 (Example 2.2.14), and adds Exercises 5 and 6. The Lean line of Hypothesis 2.2.5 now names `Singularity.StableCurveModuli` (step B3.1 of tamnd/singularity#9, tamnd/singularity-lean#699). Volume 8, Chapter 4: step B3.1 and the row of SG0000004J now name the structure.
- Volume 9, Section 7.1 and the introduction of Chapter 7: the plan and the proof of part 3 of Theorem 7.1.3 now point to Section 7.5, and the introduction has a paragraph on Section 7.5.

## [0.9.5] - 2026-12-03

### Added

- Volume 9, Chapter 12 (The patching statement): a new chapter that writes Target T8 for students (tamnd/singularity-handbook#736). Section 12.1 states Target T8 (Conjecture 12.1.1, which is Conjecture 2.9.7) and its open kernels K1, K2 and K4 (Conjectures 12.1.9 to 12.1.11), and proves that Target T8 is equivalent to resolution in dimension 4 under local uniformization (Proposition 12.1.6) and that $\mathrm{Fund}_4$ gives Target T8 over an algebraically closed field (Proposition 12.1.7). Section 12.2 proves the facts on centers, birational morphisms and joins, and the codimension of the fundamental locus (Theorem 12.2.24). Section 12.3 proves the quasi-compactness of the Zariski-Riemann space (Theorem 12.3.2) and Proposition 2.9.2 in full (Theorem 12.3.9). Section 12.4 proves the bookkeeping of the forms in each dimension (Theorems 12.4.3 and 12.4.4 and Corollary 12.4.5). Section 12.5 proves dimension 2 in full, with the factorization of Zariski and Abhyankar (Theorem 12.5.4) and Example 2.9.13, from the cited theorem of Lipman. Section 12.6 proves the theorem of Cutkosky on patching in dimension 3 step by step (Theorem 12.6.6), and lists which steps need K1, K2 or K4 in dimension 4 (Remark 12.6.14). Each section has examples and exercises with hints. Target T8 stays open, and the chapter does not prove resolution in dimension 4.
- Volume 9, Chapter 13 (The cells of dimension four): a new chapter that starts Target T6 for students (tamnd/singularity-handbook#737). Section 13.1 states Theorem 13.1.7: over an algebraically closed field of characteristic $p$, the kernels K2 and K3 give local uniformization of each valuation in transcendence degree 4. It defines $\mathrm{LU}(p, n)$ over each field of characteristic $p$, the invariants and the cells, proves that a rational function field is not perfect (Lemma 13.1.9), gives a regular ring that is not smooth (Example 13.1.10), and gives the table and the plan. Section 13.2 proves the Noether normalization, the dimension formulas (D1) and (D2) of Lemma 3.43.2 (Lemma 13.2.8) and the finiteness of the rank (Theorem 13.2.13). Section 13.3 proves the facts on convex subgroups, the smallest nonzero convex subgroup, the coarsening and the residue valuation (Theorem 13.3.9), and the step that clears the denominators (Lemma 13.3.10). Section 13.4 proves arrow (b): the change of the ground field (Lemmas 13.4.1 to 13.4.3, with Lemma 13.4.3 equal to Volume 5, Lemma 1.4.2), the invariants over the new field (Proposition 13.4.4), Lemma 3.43.4 (Corollary 13.4.6) and the case of transcendence degree 4 (Corollary 13.4.7). Each section has examples and exercises with hints. The Lean names of the T6 files are marked in progress (tamnd/singularity-lean#687). Theorem 13.1.7 is conditional on open kernels, and the chapter does not prove local uniformization in transcendence degree 4.
- Volume 9, Chapter 11 (The proof of Target T7): a new chapter that starts the proof of Target T7, one purely inseparable step $K \subseteq K(a^{1/p})$ along a valuation of rank one with residue field $k$, as one text for students. Section 11.1 states Target T7 and its form with a regular center, splits the class $\mathcal{C}(n, k)$ into five cells and proves the reduction from the theorem of Temkin cell by cell (Theorem 11.1.8), with Remark 11.1.9 on what separates the two forms. Section 11.2 proves that the class and each cell are closed under finite extensions and under subfields of finite index (Lemma 2.8.2 and Proposition 2.8.4 with full proofs), and proves Target T7 in the cell $s = 1$ with a finitely generated value group from Target T1 (Theorem 11.2.10). Section 11.3 defines $A(a)$, $\delta(a)$, case R and case D, and proves Theorem 2.8.6 and Lemma 2.8.7 in full (Theorem 11.3.6 and Lemma 11.3.7). Target T7 for $n = 4$ stays open. Section 2.8 and the introduction of Volume 9 point to the new chapter.

### Changed

- Volume 9, Section 2.7: the row of the cell $(3, 1)$ with the value group $\mathbb{Z}^3$ and a finite distance now says "proved over an algebraically closed field (Target T1)", by Theorem 4.1.1, with no outside reading. The status of Conjecture 2.7.10, the text after Proposition 2.7.14, the list of what the section does not prove and the status list say the same, and they point to Chapter 13. The introduction of Chapter 4 and Section 3.43 point to Chapter 13. Conjectures 2.7.11 to 2.7.13 stay open.

- Volume 9, Chapters 6 and 7: Chapter 7 is now the only place with the full proofs of the statements that it restates from Sections 6.1, 6.6, 6.8, 6.9 and 6.11. In Chapter 6 each of these statements keeps its number and its status line, and its proof is now a pointer to the Chapter 7 proof. The pointer names the repair when Chapter 7 has one (Remarks 7.2.17, 7.2.19, 7.3.16 and 7.4.34, Lemma 7.4.12, part 2, and Exercise 6 of Section 7.2). Remark 6.8.15 points to Remark 7.2.20 and Example 7.2.21. The references to steps of the removed proofs in Sections 6.6 to 6.30 now go to the Chapter 7 proofs. The status lists of Chapter 6 and its introduction say that Chapter 7 gives these proofs. Section 7.2 is written again in new words, with the same statements and the same mathematics, so that it does not copy the sentences of Chapter 6. No statement changes, and no status claims more than before.

## [0.9.4] - 2026-12-03

### Changed

- Volume 6, Sections 2.1 and 2.2: worked examples and exercises with hints for the reduction to $z^p + g$. Section 2.1 has Example 2.1.6 (a purely inseparable step of degree 2 over $\mathbb{F}_2(t)$, with the change of variable to $T^2 = t$, the ramification and two models of multiplicity 2 and 1), Example 2.1.7 (the step $y^2 + x^3$ over $k(x, y)$ and its singular and regular models) and four exercises. Section 2.2 has Example 2.2.6 (a purely inseparable extension of degree 4 in Step 2 in characteristic 2, with no generator and a tower of two steps), Example 2.2.7 (Lemma 2.2.2 and the regularity test on one element) and Exercises 3 to 5. No item is renumbered and no Lean line is changed. Step A3 of tamnd/singularity#7.

## [0.9.3] - 2026-12-03

### Added

- Volume 9, Chapter 9 (The proof of Target T5): a new chapter that starts the proof of Target T5 for students. Section 9.1 gives the data of Target T5 (Definition 9.1.1), the field $F$ (Lemma 9.1.2), the exclusion of $m = 0$ (Lemma 9.1.3), T5-R and T5-HR in exact form (Definitions 9.1.4 and 9.1.5), the form in Lean (Remark 9.1.7), the four cells and the plan. Section 9.2 proves cell 1 with no use of Target T4 (Proposition 9.2.1), shows that a discrete value group forces an infinite distance (Lemma 9.2.2) and that an infinite distance gives the transcendental type (Proposition 9.2.3), and proves M and local uniformization for $m = 1$ with an elementary argument (Theorem 9.2.4). Section 9.3 proves M of the first level for each distance (Proposition 9.3.2) and cell 2 (Theorem 9.3.3), and writes the step of transcendental type again for sequences indexed by $\mathbb{N}$ (Lemmas 9.3.4 to 9.3.6 and Theorem 9.3.7), with Test 1 and Test 2 of Section 3.58 as examples. Each section has exercises with hints. Cell 4 and T5-HR stay open. It follows tamnd/singularity-lean#678. These are results of this project with no outside reader.

### Changed

- Volume 9, Part 8 (Target T4): a full reading of Part 8 (research notes, full-reading-1-chapter8) checked each proof as a referee and as a student, and it checked that each hypothesis of Theorem 8.1.2 is used in Section 8.9. It found no false step. Part 8 now cites its own statements first. The duplicate statements are gone: the choice of $z$ is proved once (Proposition 8.5.4), and Section 8.7 keeps only the density for the chosen $z$ (Corollary 8.7.5); the old Corollary 8.9.4 repeated Corollary 8.1.3, and the old Example 8.9.7 repeated Example 8.5.9. Section 8.9 has the Krasner step for a $p$-basis (Lemma 8.9.1), the assembly (Theorem 8.9.2), which checks each hypothesis of the completion principle, and the proof of Theorem 8.1.2. Propositions 8.8.4 and 8.8.5 state the hypothesis $\nu(z - t_1) > \lambda$ that they use. The plan of Section 8.1 now names the statements of Sections 8.2 to 8.9. Sections 8.6 to 8.9 say what they use.
- Volume 9, Sections 3.45 and 3.57, and Volume 0, Section 5.1: the Lean status of Target T4. Lemma 3.45.6 is proved in Lean as `Singularity.hasLocalUniformization_of_hasPropertyM` (tamnd/singularity-lean#683), Level 1 of the milestone tamnd/singularity-lean#676. The other levels are in progress, and Target T4 has no Lean proof yet.
- Volume 6, Proposition 2.2.1: the Lean line now names the Noether normalization of a complete local ring and its comparison with the choice of a generator (`Singularity.exists_injective_finite_mvPowerSeries`, `Singularity.exists_birational_generator_mvPowerSeries_of_isSeparable`, `Singularity.exists_birational_generator_mvPowerSeries_of_finrank_eq_prime`), and the list of what is not in Lean no longer has the Noether normalization. It keeps the general existence of a coefficient field and the mixed characteristic case. New Section 2.2 text for Step 2: Theorem 2.2.4 (Noether normalization of a complete local ring, with a full proof), Corollary 2.2.5 (the comparison with Section 2.1), an example with $z^2 = xy$, a remark on why $A = S[z]$ fails in general, and two exercises.

## [0.9.2] - 2026-12-03

### Added

- Volume 9, Section 5.17 (A monomial transform of a regular local ring): a second proof of Lemma 5.13.7 without flatness, along the Lean proof of tamnd/singularity-lean#675. Lemmas 5.17.1 and 5.17.2, Proposition 5.17.3 and Corollary 5.17.4 give the dimension formula for a local ring essentially of finite type over $k$ with the residue field $k$; Lemma 5.17.5 treats the localization at the elements of value 0; Theorem 5.17.6 proves `MonomialTransform`; Corollary 5.17.8 gives B12; Remark 5.17.9 records that B1 to B14 now have Lean proofs for a prime $p$. Section 5.15 marks B12 as proved, and Sections 5.13, 5.16 and the chapter introduction point to Section 5.17.
- Volume 9, Chapter 10 (The step of transcendental type): a new chapter that writes Theorem 3.58.7 and its proof for students. Section 10.1 states Theorem 10.1.1 (M goes up along a step of transcendental type) and compares it with `Singularity.PropertyMPseudoLimitStep`, which is stated and not proved in Lean. Section 10.2 gives states, monomials and M with the rules (U), (C) and (D). Section 10.3 proves the Taylor formula for Hasse derivatives, the lemma of Kaplansky in the Hasse form and the facts on approximation types. Section 10.4 proves the Taylor bound (Lemma 10.4.1) and a variant with a free choice of the center and the scale. Section 10.5 proves that $R[X]_{(\mathfrak{m}, X)}$ is regular of dimension $d + 1$ and all the properties of the state of Lemma 3.45.17 for $s = 1$, and it fills in the parts of the proof of Lemma 3.45.17 that were left out. Section 10.6 gives the proof, with the place where each hypothesis is used. Section 10.7 checks Test 1, Example 3.58.11, Test 2 with the line where the proof stops, the other order and the towers, with all the numbers. Sections 10.2 to 10.7 have exercises with hints. The step of algebraic type stays open. These are results of this project with no outside reader.

### Changed

- Volume 9, Chapter 10: a full reading of the chapter (research notes, full-reading-1-chapter10) checked Theorem 10.1.1 and each later result line by line, the numbers of Section 10.7 by an exact computation, and the internal references. It found no mathematical gap in the proof of Theorem 10.1.1. It corrected eight local errors: the claims on the axiom of choice and on density (Section 10.3 and Remark 10.6.2, point 8), the case $\nu(t') = 0$ in Remark 10.5.5, the hint of Exercise 3 of Section 10.4, the uses of $\nu(t') > 0$ in Remark 10.6.2, point 3, the text after Lemma 10.3.7 on the equality at $N = 2$ in Proposition 10.7.1, the reason for density in Proposition 10.7.6, part 4, and the status of Remark 10.6.2. It also made six points of presentation clearer, among them the choice $\rho_0 = \max\rho_2(g)$ in Lemma 10.4.1. Sections 3.45 and 3.58, the introduction of Chapter 3 and the introduction of Volume 9 now point to Chapter 10 and to the reading. Section 3.58 stays as the research record. The step of algebraic type stays open.

## [0.9.1] - 2026-12-03

### Added

- Volume 9, Chapter 7 (The proof of Target T3): a new chapter that writes the main line of the proof of Target T3 for students. Section 7.1 gives the Setting, the invariants $s$ and $d$, the conditional main theorem (Theorem 7.1.3: HR when $d \le m$, HR from (UP) when $d = m + 1$, and the converse), Corollary 7.1.5, a table of each input with its status, and the plan. Section 7.2 gives the completion and its $p$-degree with complete proofs: the bounds $s \le d \le m + 1$ (Lemma 7.2.3), the $p$-degree in a completed perfect closure (Theorem 7.2.9), a form of the theorem of Ax, Sen and Tate (Proposition 7.2.11), the analytic bound and the $p$-degree (Theorem 7.2.15), Corollaries 7.2.16 and 7.2.18, examples for $m = 1$ and exercises with hints. It closes three gaps in the proofs of Section 6.8 (Remarks 7.2.17 and 7.2.19 and the proof of Proposition 7.2.11). (UP) and Target T3 stay open for $m \ge 3$. These are results of this project with no outside reader.
- Volume 9, Chapter 7, Sections 7.3 and 7.4: Section 7.3 (The case of p-degree at most m) restates Sections 6.6 and 6.8 with complete proofs written again for students: the stabilizer lemma (Lemma 7.3.1), a primitive element by approximation (Theorem 7.3.4), the choice of $x$ (Lemma 7.3.10), HR($F$) when $d \le m$ with no open hypothesis (Theorem 7.3.12), the property M (Corollary 7.3.14) and a good $x$ exactly when $d \le m$ (Corollary 7.3.15). Section 7.4 (Rational complete fields and the step by a p-th root) restates Sections 6.9 and 6.11: the Taylor automorphisms of a complete field (Theorem 7.4.5), the completion decides HR (Theorem 7.4.9), HR after a purely inseparable change of the base with the quoted theorems of Temkin and of Knaf and Kuhlmann (Theorem 7.4.19), the tower $E_j = F^{p^j}(x)$ with explicit links (Lemma 7.4.21), (UP) and HR (Theorem 7.4.27) and the good elements (Proposition 7.4.28, Lemma 7.4.29). New in Section 7.4: Proposition 7.4.30 and Corollary 7.4.31, which show that each link of the tower is exactly one instance of (UP) and that each instance of (UP) is the top link of a tower whose next level is a rational function field. Remark 7.4.34 repairs a fact that Lemma 6.9.1 used without proof. Both sections have new examples and exercises with hints. The references in Sections 7.1 and 7.2 now point to Sections 7.3 and 7.4. (UP) and Target T3 stay open for $m \ge 3$. These are results of this project with no outside reader.
- Volume 9, Section 5.16 (Case 1 of the dominant index theorem over the union base): a full proof of Theorem 5.3.8, Case 1, over the union base $K'$ when the distance is off the values, which gives the input B6 of the formal proof. It has the term of the trivial coset (Lemma 5.16.1), the tame root change (Proposition 5.16.2), the tie off the values with a Bezout argument (Theorem 5.16.4), the component distance over a value grading without the Hahn field (Lemma 5.16.5), the field of roots as a graded field (Lemma 5.16.6), values near the cut and the Taylor bound (Lemma 5.16.7), the Frobenius reduction at a good centre (Proposition 5.16.8), a remark on why the constant descent can fail (Remark 5.16.9), Case 1 off the values (Theorem 5.16.10) and B6 (Theorem 5.16.12). It follows tamnd/singularity-lean#654, #656, #662 and #672. These are results of this project with no outside reader.

### Changed

- Volume 3, Chapter 4, and Volume 5, Chapter 1 (local uniformization): a motivation that links local uniformization to resolution through the plan of Zariski (local uniformization at each valuation, finiteness by the quasi-compactness of the Zariski-Riemann space, patching), and exercises with hints in Sections 4.1, 4.2 and 1.1 to 1.4. The Lean lines and notes of Volume 3 and of Volume 5, Chapter 1, now agree with the main branch of singularity-lean: `Singularity.ValuationSubring.FundamentalInequalityStatement` (capital F), the moved files `Singularity/Valuation/Uniformization/Divisorial.lean` and `Singularity/Valuation/KeyPolynomial/MacLane*.lean`, Lean proofs of Corollaries 2.1.3 and 2.1.6, of Section 3.1 and of Proposition 3.2.3, the defect in the paragraph after Remark 3.2.9, Lean names for Theorems 4.1.3 and 4.1.4 and Volume 5, Theorem 1.4.1, and the Lean parts of Volume 5, Lemma 1.1.5, Section 1.2, Lemma 1.4.2, Proposition 1.4.5 and Corollary 1.4.6.
- Volume 6, Sections 4.1 and 4.2: the sketched proofs are now full proofs or cited results with checked item numbers and pages of [CP19] (arXiv:1412.0868v2). New Propositions 4.1.2 and 4.1.3 prove the locus of multiplicity $p$, the strict transforms, the lift of the arc, its closure and the invariants along the arc of Example 4.1.1, and they correct a misprint in the coordinate $T_r$ of [CP19, Example 3.18]. New Proposition 4.2.1 proves what Theorem 3.2.6 gives along a sequence of point blowups. No item is renumbered. Step A5 of tamnd/singularity#7.
- Volume 6, Section 3.3: six exercises with hints on the polyhedra of Examples 3.3.1 to 3.3.6. They compute the vertices and the invariants at the origin, the hidden vertex that appears after the blowup when cleaning removes a solvable vertex, the terms that do not change the polyhedron of [CP19, Remark 2.70] but change $\omega$, vertex preparation over $\mathbb{F}_3(t)$ with a minimal polyhedron that has a vertex in $\mathbb{N}^3$, two changes of coordinates that change the polyhedron but not $\delta$, $\epsilon$ and $\omega$, and the multiplicity at the generic point of a curve read off from the polyhedron. No item is renumbered and no Lean line is changed. Step A4 of tamnd/singularity#7.
- Volume 8: the citations of [Liu], [dJ96], [ILO14], [Kel17], [Lan02, Chapter VI, Theorem 1.8], [Har, Exercises II.3.20 and II.3.22] and [Knu83] are checked. The introduction says how each number was checked. The numbers of [dJ96] and [Knu83] agree with the scans of the articles, the numbers of [ILO14] come from arXiv:1207.3648v1, and the chapters of [Liu] agree with the table of contents of the author. [Kel17] is cited as a full work. The numbers of [Lan02] and [Har] are marked as not checked against the printed edition. Remark 2.2.8 now cites [Knu83, Theorem 2.7 and Corollary 2.6], and Section 3.2 cites [ILO14, Exposé II, Definition 1.1.2] for maximally dominating morphisms. Step A8 of tamnd/singularity#9.
- Volume 9, Section 5.15: B6 is now proved in Lean (`T2CaseOneIrrational.defectStep_holds`, tamnd/singularity-lean#672), and B12 is reduced to `MonomialTransform` (Lemma 5.13.7, `T2ChartStep.chainM_of_monomialTransform`, tamnd/singularity-lean#664). Remark 5.15.16, the Lean line of Proposition 5.15.9, the list of what the section does not prove, the status (commit 8b96021) and the list of pull requests change to match.
- Volume 4, Theorem 3.1.8: the Lean line now names `Singularity.Algebra.exceptionalLocus`, `Singularity.Algebra.strictLocus`, `Singularity.Algebra.exceptionalLocus_eq_union_of_span_pair`, `Singularity.Algebra.exceptionalLocus_inter_strictLocus_subset_blowupSchemeChartOpen`, `Singularity.Algebra.exceptionalLocus_inter_strictLocus_inter_strictLocus`, `Singularity.Algebra.exceptionalLocus_inter_strictLocus_eq_singleton` and the other results on the points of the exceptional curve, and the sentence on what is not in Lean yet is narrower. The proof gets a new part on the rules of Steps 3 and 4 on the two charts: the facts on the points of $E$ and of the strict sets, the identity $a/x = c + d (y/x) + x (q/x^2)$, the three rules with complete proofs, a worked example, and two new exercises.
- Volume 4: each Lean line now names declarations that are on the main branch of singularity-lean. The Node line of Definition 1.1.1 says that `Singularity.IsBlowUpAlong`, the Lean name of SG0000000S in the map, is not in Lean yet, and a separate Lean line names the affine results. The Node lines of Theorem 1.1.7 and of Volume 1, Theorem 1.10.6 name only `Singularity.Algebra.isRegularRing_blowupChart`, the Lean name of SG0000003C, and separate Lean lines name the other results. The citations of EGA IV now give 7.8.3 (vi) and (vii), checked against the text on numdam, and the notes of Section 2.2 say that [Art86] is cited as a full work. Step A5 of tamnd/singularity#5.
- Volume 3, Definition 3.2.1 and Volume 5, Sections 1.3, 2.2, 3.2 and 4.2: the defect is now in Lean, after tamnd/singularity-lean#668. The Lean lines name `Singularity.Valuation.defect`, `Singularity.Valuation.ramificationIndex`, `Singularity.Valuation.residueDegree` and the formula $n = efd$. Theorem 3.1.4 of Volume 3, the equality $K^h = K \cdot K_0^h$ and Theorem 2.2.2 of Volume 5 are not in Lean yet. Volume 6, Sections 2.1 and 2.2 now name the Lean definition. Volume 3, the introduction, says that the defect is in Lean.
- Volume 8, Proposition 2.4.3: the Lean line now names the blowup of the node as a scheme (tamnd/singularity-lean#658): `Singularity.Algebra.nodeBlowupScheme`, `Singularity.Algebra.nodeBlowupSchemeToSpec`, `Singularity.Algebra.nodeBlowupSchemeChartIso`, `Singularity.Algebra.nodeBlowupSchemeChartι`, `Singularity.Algebra.iSup_nodeBlowupSchemeChartOpen_eq_top`, `Singularity.Algebra.nodeBlowupSchemeChartCover` and the four chart isomorphisms. The isomorphism $D_+(x t) \cong \operatorname{Spec} P[I/x]$ as schemes and the gluing into $X'$ are no longer listed as missing. Section 4.1 now gives step B2.1 with these names and the state proved.

## [0.9.0] - 2026-12-03

### Changed

- Volume 9, Section 4.8 and the status lines of Sections 4.3, 4.4, 4.6 and 5.15: the Lean statement of Target T1 is now proved for each prime $p$ (tamnd/singularity-lean#667, release 0.5.0). Theorem 4.8.1 names `Singularity.T1Proof.localUniformizationDefectOneFinitelyGenerated_holds`. Remark 4.8.23 gives the last two steps, `FrobeniusDescentRational` (#661) and `TameRootChange` (#662), and the one line final proof. The table has rows for the new Lean names. The mathematics is not changed. The property M is not a Lean target, and the open case is not proved (#707).

## [0.8.29] - 2026-12-03

### Changed

- Volume 4, Lemma 1.1.3 and Theorem 1.1.2: the Lean lines now name `Singularity.Algebra.exceptionalIdealSheaf`, `Singularity.Algebra.exceptionalIdealSheaf_comap_chartι`, `Singularity.Algebra.exceptionalIdealSheaf_comap_chartOpen`, `Singularity.Algebra.comap_specIdealSheaf` and `Singularity.Algebra.exists_exceptionalIdealSheaf_comap_eq_span` (tamnd/singularity-lean#652): for an affine base, the inverse image of $I$ on the blowup is an ideal sheaf that is generated by $f$ on the chart of $f$, with $f$ a nonzerodivisor. The proof of part 1 of Theorem 1.1.2 now computes the inverse image of an ideal sheaf under a map of affine schemes, and new Exercise 8 (with a hint) gives a principal ideal that is not invertible. Invertible sheaves and parts 2 and 3 of Theorem 1.1.2 are still not in Lean.
- Volume 5, Chapters 2 to 4: new exercises with hints for the sections that had none. Section 2.1 gets three (the least ring of the quadratic sequence that contains $x^5/y^3$, and two counterexamples that show why the set $D$ of the lattice lemma must be finite), Section 2.2 gets three (a cubic form of Example 2.2.8 with $f = 3$ and its split form with three extensions, the case $f = n$ of Proposition 2.2.7 with the henselization, and a ramified subfield with no étale generator), Section 3.1 gets three (Artin-Schreier extensions with a pole of order 2 or $p$, the subfield $k(s^p, y)$ where each condition of Theorem 3.1.5 fails alone, and three valuations of $k(x, y, z)$ with local uniformization without the theorem of Lipman), and Section 3.2 gets two (which of $e$, $f$ and $d$ is $p$ on the surface of Example 3.2.2, and a monomial valuation for the pair of Example 3.2.1 with $d = 1$ and a best approximation). Chapter 4 opens with a reading guide that gives the aim of the chapter, the core path 4.1, 4.2, 4.3, 4.6, 4.5, 4.8, the technical Sections 4.4, 4.7, 4.9 and 4.10 with the sections that each needs, and the earlier results of Volumes 3 and 5 that each section uses. No item is renumbered and no Lean line is changed. Step A6 of tamnd/singularity#6.
- Volume 5, Lemma 1.3.3: the Lean line now names `exists_etaleGenerator_of_finrank_adjoin_henselizationOver_le` and the related results of tamnd/singularity-lean step B3.4, which prove the second part from the henselization with the hypothesis $[K_0^hK : K_0^h] \le f$. A second proof through the inertia field and an example over $\mathbb{Q}(i)$ follow the proof. Only the identification $K^h = K_0^hK$ is still not in Lean.
- Volume 8, Chapter 4: the Lean plan now follows Part B of the milestone S8. Section 4.1 gives the steps B2.1, B2.2, B3.1 to B3.4, B4.1 and B4.2 in order, names the Lean declarations of singularity-lean main for each step, and gives the state of each step (proved, open, or a named hypothesis). A short motivation, a summary of the done steps B1, the node SG0000004W, the count of the proved nodes of tiers T1 to T7 at map v0.4.96 (106 of 369, 28.7 percent) and two exercises with hints are new. The chapter introduction no longer says that no theorem of the volume has a Lean proof. Step A4 of tamnd/singularity#9.
- Volume 3, Section 3.2: new Example 3.2.7 (the polynomial $X^p - tX - 1$ of Ostrowski over the perfect hull $K$ of $\mathbb{F}_p((t))$, with the approximations $1 + t^{1/p} + t^{1/p + 1/p^2} + \dots$, a full proof that the extension has degree $p$, $e = f = 1$ and defect $p$, and its link with the Artin-Schreier form), new Example 3.2.8 (the Artin-Schreier extension $X^p - X - t^{-1}$ over the completion of $K$, with a full proof that it is still immediate of degree $p$ with defect $p$), new Remark 3.2.9 (why the defect is the main problem in characteristic $p$, with links to Volume 5, Lemma 1.3.3 and Theorems 2.2.1 and 2.2.2, and to step B4 of tamnd/singularity#6), and three exercises with hints (residue characteristic 0, a tame example with $e = f = 2$, and changes of an Artin-Schreier equation over a complete field). The citations give Kuhlmann, The defect, arXiv:1004.2135v1, Examples 3.12 and 3.13, and Ostrowski, Math. Z. 39 (1935), Section 57, through Kuhlmann. No item is renumbered and no Lean line is changed. Step A4 of tamnd/singularity#6.
- Volume 4, Theorem 1.1.7: the Lean line now names `Singularity.Algebra.isRegularScheme_blowupScheme_maximalIdeal`, `Singularity.Algebra.reesExceptionalEquiv` and `Singularity.Algebra.blowupScheme_maximalIdeal_of_dim_two` (part 1 for the base $\operatorname{Spec} A$, and part 2 in algebraic form, after step B4.4 of tamnd/singularity#5), and it says what is not in Lean. Step 0 of the proof now proves that $M^n/M^{n+1} = \mathfrak{m}^n/\mathfrak{m}^{n+1}$. A new block after the proof proves that the exceptional divisor of the blowup along $I$ is $\operatorname{Proj}(S/IS)$, with $S/IS = \bigoplus_n I^n/I^{n+1}$, and that $S/\mathfrak{m}S \cong \kappa[X_1, \dots, X_d]$ for a regular local ring, with a worked example. New Exercises 9 and 10 on the generators of $\mathfrak{m}$ and on the exceptional divisor of a local ring that is not regular.

## [0.8.28] - 2026-12-03

### Added

- Volume 9, Section 4.4: an unnumbered block after the proof of Theorem 4.4.4 that proves Case 1 for $\lambda \notin \mathbb{Q}\Gamma$ in the cut form of the Lean proof (tamnd/singularity-lean#633 to #653). It gives the cut form, the facts (F1) no ties and (F2) a negative dominant value, the constant values near $t$, the Taylor bound over $K_E$ by $p^E$-th powers, the Frobenius reduction at a good centre, the passage to $f^0$ and Lemma X in the cut form. It ends with a warning and an example ($p \ge 3$) that a descent at a fixed dominant index $J = p^\ell$ need not stop.
- Volume 9, Section 4.4: a second proof of Sub-case 2b of Theorem 4.4.4 without the Hahn field, after the Lean proof of tamnd/singularity-lean#623. It works with the Laurent polynomials in $x$, Lemmas 5.7.12 and 5.7.13, Theorem 4.2.11 (3) and Lemma 4.2.21 (2), and it does not use Lemma 4.4.3, Corollary 4.2.37, best approximation or the minimality of $J$. The proof is an unnumbered block inside the proof of Theorem 4.4.4, so no item is renumbered. Refers to #609.
- Volume 9, Section 5.15: the formal proof and its shorter routes, after tamnd/singularity-lean#580. Remark 5.15.1 maps B0 to B14 of the Lean proof to the handbook and gives the state of each in main. New full proofs of four shorter routes: Lemma 5.5.2, part 3, for $p$ prime from best approximations over $B$ (Lemmas 5.15.2 and 5.15.3, Theorem 5.15.4, #631); Lemma 3.55.18 for $p$ prime by strong induction on the index, with no Hahn field and no count of subgroups (Lemmas 5.15.5 to 5.15.7, Theorem 5.15.8, #642); the dominance at a value and Case 2 off the values over the union base of $G'$ (Proposition 5.15.9, Lemmas 5.15.10, 5.15.11, 5.15.13 and 5.15.14, Theorems 5.15.12 and 5.15.15, #641 and #635); and the tame descent with coset representatives from two named open statements (Lemmas 5.15.17 and 5.15.18, Proposition 5.15.19, #632). The section says that Theorem 5.1.1 has no complete formal proof and lists what is open. The Lean line of Lemma 5.5.2 now cites the Lean proof of part 3. Section 5.15 is added to the chapter introduction.

### Changed

- Volume 5, Lemma 1.3.3: the Lean line now names `Singularity.henselizationOver`, `Singularity.exists_valuation_algebraMap_eq_of_mem_henselizationOver`, `Singularity.exists_valuation_sub_lt_one_of_mem_henselizationOver`, `Singularity.henselizationOver_inf_eq` and `Singularity.existsUnique_comap_eq_of_henselianLocalRing`. The identification of $L^Z$ with $L \cap K_0^h$ is no longer in the list of results without a Lean proof. New Volume 3, Section 3.4 (the henselization): the centers on the integral closure, the conjugation theorem for Galois extensions of each degree, the decomposition field of a finite Galois extension and its immediacy, the henselization as a decomposition field with full proofs that it is immediate and henselian, the proof that Hensel's lemma gives a unique extension, the worked example $\mathbb{Q}^h = \mathbb{Q}_p \cap \overline{\mathbb{Q}}$, and two exercises with hints.
- Volume 9, Section 4.4: the block on the irrational case in the cut form, after the proof of Theorem 4.4.4, is corrected after a referee report. The statement $\beta_1(h) + \nu(t - b) < 0$ for each $b$ is now called the cut form of $\mu' \le 0$, not of $\mu' < 0$. The strict inequality $\mu' < 0$ comes from $\lambda \notin \mathbb{Q}\Gamma$ on paper, and in Lean the strict comparison of (P1) comes from the tie-free cut (F1) through `lt_of_cutWeightLE_pow` in kernel 11. (P1) gives a second way with $\mu' \le 0$ and (F1). The block now fixes $f$, $D$ and $E$, assumes $E \ge 1$, and uses Lemma 4.2.27 for $E = 0$. It also cites Lemma 4.3.5 (1) for the value group of $N_E$, states the Lean hypothesis `hirr`, says that `IsCutGoodCentre` is weaker than Definition 4.3.10, and says where the example uses $p \ge 3$. The dependency line and the status are updated, and Section 4.8 names `one_lt_endpointWeight_of_cut` as the cut form of $\mu' \le 0$. No item is renumbered. Refers to #609.
- Volume 9, Sections 4.4 and 4.8: the Lean status of Target T1 after tamnd/singularity-lean#624, #633, #636, #638, #640, #644 and #653 (main at commit 57c7a3b). `T1Final` joins the five proved statements to the assembly. `CutValueConstant` and `CutTaylorBound` are proved for $p$ prime. Target T1 is not proved in Lean: it still depends on `RadicalComponentDistance` (for `CaseOneIrrational`) and on `FrobeniusDescentRational` and `TieRational` (for `CaseOneRational`). Section 4.8 gets new table rows, a new Remark 4.8.23 and a new list of what it does not prove.
- Volume 9, Section 5.15: the Lean status after tamnd/singularity-lean#637, #645 and #647 (main at commit 1bc3628). B5 and B7 are proved for $p$ prime, and B12 is reduced to the chart step `ChartStep` of Theorem 5.13.10.
- Volume 1, Chapters 4 to 6: each section opens with a motivation that says why the notion matters for resolution and where later volumes use it, and Section 5.2 explains why resolution needs excellence with the example of Nagata [Nag62, Appendix, Example 3]. New worked examples with full computations: Examples 4.1.11 to 4.1.13, 4.2.10 to 4.2.13, 4.3.6 and 4.3.7 (the cusp and $xy$), 4.4.10 to 4.4.13 (Newton's method, $\sqrt{2}$ in $\mathbb{Z}_7$, the completion of $\mathbb{Q}[x]$ at $(x^2 + 1)$, the circle), 5.1.8 and 5.1.9 (formal fibres), 5.2.10 and 5.2.11 (the regular locus of $\mathbb{Z}[\sqrt{-3}]$, a catenary ring that is not Cohen-Macaulay), 5.3.10 and 5.3.11 (the completion of Nagata's ring is not reduced, the normalization of the node), 6.1.7 to 6.1.9 (the Frobenius of $k[x]$ over a perfect field, over $\mathbb{F}_p(t)$ and over a field with $[k : k^p] = \infty$), 6.2.8, 6.3.8 to 6.3.10 (Hasse derivatives) and 6.4.10 (the theorem of Kunz for a discrete valuation ring with an imperfect residue field). Example 4.3.5 now computes the two branches $y = \pm x\sqrt{1 + x}$. The proofs of steps 3 and 4 of the converse of the theorem of Kunz now give the lemma of Lech in full, and Example 5.3.7 now proves that $T^p - c$ is irreducible. Each section ends with exercises with hints. The notes give Stacks tags checked against the source of the Stacks project, and the stale sentences on the Lean library in Sections 4.1 and 6.3 are corrected. No item is renumbered and no Lean line is changed. Step A6 of tamnd/singularity#9.
- Volume 9, Sections 4.4 and 4.8: the Lean status of Target T1 after tamnd/singularity-lean#616, #618, #620 and #623 (main at commit 93f2e9e). `TieValue`, `OddPartObstruction`, `DominanceAtValue`, `SubCaseTwoB` and `CaseTwoOffValue` are now proved in Lean with no hypothesis. `CaseOneDichotomy` is split into `CaseOneIrrational` and `CaseOneRational`, and these two statements are still open in Lean. Target T1 is not proved in Lean, and `T1Assembly` still takes the six statements as hypotheses. Refers to #609.
- Volume 1, Chapters 1 to 3: each section opens with a motivation that names the later volumes that use it, and ends with exercises with hints. New worked examples with full computations, among them the two numbers of three plane curves (Example 1.1.6), the node at two points (Example 1.2.12), two local rings that are not domains (Example 1.3.16), the Whitney umbrella (Example 1.7.9), a regular curve that is not smooth (Example 1.9.6), the blowup of 3-space (Example 1.10.9), $\mathbb{Z}[\sqrt{-3}]$ (Example 2.1.7), the trace form of the node (Example 2.3.7), the cuspidal cubic in the plane (Example 2.5.11), the Hilbert-Samuel function $2n - 1$ of the cusp (Example 3.1.8), the orders in the cusp (Example 3.2.8) and the multiplicity of $(x^2, y)$ (Example 3.3.18). The citations now give the theorem, section or Stacks tag. No item is renumbered and no Lean line is changed. Step A5 of tamnd/singularity#9.
- Volume 4, Lemma 1.1.3: the Lean line now names `Singularity.Algebra.blowupSchemeChartIso`, `Singularity.Algebra.blowupSchemeChartι`, `Singularity.Algebra.blowupSchemeChartι_toSpec`, `Singularity.Algebra.iSup_blowupSchemeChartOpen_eq_top` and `Singularity.Algebra.blowupSchemeChartCover` (tamnd/singularity-lean#622), parts 1 and 2 as statements on schemes for an affine base. The Lean line of Definition 1.1.1 names `Singularity.Algebra.blowupScheme` and `Singularity.Algebra.blowupSchemeToSpec`, and the Lean line of Theorem 1.1.2 now says that the scheme and its charts are in Lean but parts 1, 2 and 3 are not. Section 1.1 also gets a motivation of the Proj construction after Definition 1.1.1, the proof of $D_+(f t) \cong \operatorname{Spec} R[I/f]$ as schemes in the proof of Lemma 1.1.3, a subsection that computes the blowup of the plane at the origin as $\operatorname{Proj}$ (the charts $k[x, y/x]$ and $k[x/y, y]$ and their gluing, after Example 1.1.13), and Exercises 6 and 7 with hints. The formula $(\ast)$ as schemes is still not in Lean.
- Volume 2, Chapters 1 to 3: Sections 2.2, 2.4 and 3.2 open with a motivation (the role of the mark, the steps that need characteristic 0, and why the restrictions of the derivative ideals are packed into one ideal). New worked examples with full computations: Example 1.1.9 (the node, resolved by one blowup), Example 1.2.3 (the proof of principalization on the node in $\mathbb{A}^3$), Example 1.3.4 ($x^2 + y^3 - z^6$, with a center of positive dimension), Example 2.1.9 (the derivative ideals of $x^2 + y^3 + z^5$), Example 2.2.10 (its first blowup in three charts and Theorem 2.2.7 for it), Example 2.3.7 (the cusp: the curves of maximal contact $y = \psi(x)$ with $\operatorname{ord} \psi \ge 2$, the coefficient ideal $(x^3)$ with the mark 2 and the ratio $3/2$), Example 2.4.4 (the cusp in characteristic 3 and 2), Example 3.1.6 (the restriction theorem for $x^2 + y^3 + z^5$), Example 3.2.13 (its coefficient ideal of order 3 and the start of the induction on the surface) and Example 3.3.12 (the two cases of Theorem 3.3.10 on a marked ideal with a monomial part). Each section of Chapters 1 to 3 ends with three or four exercises with hints. The notes now give the numbers of the statements in the preprint arXiv:math/0508332 of [Kol07, Chapter 3]. The Lean names of Chapter 4 were checked against singularity-lean main. No item is renumbered and no Lean line is changed. Step A7 of tamnd/singularity#9.

## [0.8.27] - 2026-12-03

### Changed

- Volume 6, Chapter 1: the chapter and each section open with a motivation (maximal contact in characteristic 0, its failure in characteristic $p$, and why the Hilbert-Samuel function need not drop). Section 1.1 gets a list of the words of the statements and precise references: [CP09, Theorem on p. 1839], [CP08, Propositions 4.2 and 9.1], [CP19, Definition 2.20, Section 2.2, Propositions 4.3 and 4.4] and [CJS20, Theorems 0.1 to 0.3]. New Example 1.2.8 (Narasimhan) with a full proof that the points of multiplicity 2 are exactly the curve $(t^{32}, t^7, t^{19}, t^{15})$ and that no regular or formal hypersurface germ contains it, remarks on its tangent space and on [CJS20, Theorem 14.3], and five exercises with hints. No item is renumbered and no existing Lean line is changed. Step A2 of tamnd/singularity#7.
- Volume 3, Chapter 2: each section opens with a motivation (why the rational rank and the transcendence degree of the residue field are the invariants that matter, where the case of equality is used in Volume 5, Chapter 2, why a local form and why composite valuations) and ends with four exercises with hints, and the chapter introduction names the prerequisites from [AM69]. New worked examples with full computations: Example 2.1.7 (the inequality for $\operatorname{ord}_t$, for $v_p$ through the Gauss extension and $\mathbb{Q}(i)$, and for the lexicographic valuation of rank 2), Example 2.1.8 (the monomial valuation with weights $(1, \sqrt{2})$, rational rank 2 and equality), Example 2.1.9 (the order along the exceptional curve of the blowup of the origin, with residue field $k(t)$ and equality), Example 2.1.10 (the arc $\sum t^{n!}$, with a strict inequality), Example 2.2.5 (a ramified extension of the weights $(1, \sqrt{2})$ and two choices of $K_0$ in Lemma 2.2.1), Example 2.2.6 (the exceptional curve by Lemma 2.2.1), Example 2.3.5 (the proof of Theorem 2.3.3 for the exceptional curve, with exact lengths), Example 2.3.6 (the composite of $\operatorname{ord}_E$ with $\operatorname{ord}_t$, with the data of Lemma 2.3.2) and Example 2.3.7 (a valuation of $\mathbb{Z}[x]_{(p, x)}$ in mixed characteristic with equality). The proof of Lemma 2.3.2 now shows that $\bar{v}$ is well defined and that its ring is $\mathcal{O}_v/\mathfrak{p}$, and Theorem 2.1.4 now shows why both invariants are finite. The citations now give Theorem 1 of [Abh56], Bourbaki, Commutative Algebra, Chapter VI, §10.3, Theorem 1 and Corollary 1, Engler-Prestel, Theorem 3.4.3, Vaquié, Theorem 5.5, [Mat, Theorem 15.5] and [AM69, Theorem 11.14, Propositions 3.3 and 3.5]. No item is renumbered. Step A3 of tamnd/singularity#6.
- Volume 4, Lemma 1.1.3 and Volume 8, Proposition 2.4.3: the Lean lines now name `Singularity.Algebra.idealChartTripleEquiv`, `Singularity.Algebra.idealChartOverlapEquiv_cocycle` and `Singularity.Algebra.exists_idealChartOverlapEquiv_cocycle`, the cocycle condition of the overlap isomorphisms of the charts in algebraic form (tamnd/singularity-lean#582). The gluing of the charts into a scheme is still not in Lean.
- Volume 8, Chapter 1: each section and subsection opens with a motivation, and the chapter introduction names the prerequisites from [AM69] and [Har]. New worked examples with full computations: Examples 1.2.6 to 1.2.9 (the cone with a regular projective compactification, two crossing lines, the cusp and the node, a ramified base for Theorem 1.2.5) and Examples 1.3.10 to 1.3.13 (the trace for the cone, Proposition 1.3.4 on the cone and the plane, the squaring map of $\mathbb{P}^1$ on $H^1$, the Kummer covers of $\mathbb{G}_m$). Sections 1.2 and 1.3 end with four exercises with hints each. The proofs of Lemma 1.1.11, Corollary 1.2.2, Proposition 1.2.3 (with Chow's lemma), Lemma 1.3.1, Proposition 1.3.2 and Example 1.3.5 now fill their gaps. The citations now give Stacks tags, theorem numbers in [AM69] and [Har], and chapters of [Liu]. No item is renumbered and no Lean line is changed. Step A2 of tamnd/singularity#9.
- Volume 8, Chapter 2: each section and subsection opens with a motivation, and the chapter introduction names the prerequisites from [AM69] and [Har]. New worked Example 2.3.6 and Remark 2.3.7 (the cuspidal family $y^2 = x^3 + t$ with three sections: the Galois base change of Step 5, the base change $t = w^6$ and the blowup that give a stable 3-pointed model, the extension of $\beta$ of Section 2.4, and the regular model with a divisor with strict normal crossings). Each section ends with four exercises with hints. The proofs of Proposition 2.1.2 and Lemma 2.1.3 and the Stein factorization step of Section 2.3 now fill their gaps, and Section 2.3 now proves that the Stein factorization is trivial with a section in place of a cited fact. The citations now give Stacks tags and [EGA4, Section 8]. No item is renumbered and no Lean line is changed. Step A3 of tamnd/singularity#9.

## [0.8.26] - 2026-12-02

### Added

- Volume 9, Section 5.7: a second proof of Step 2 of Theorem 5.7.9, after the Lean proof of tamnd/singularity-lean#616. It uses finite sums of monomials and no Hahn field, no embedding $\iota$ and no map $R$. New statements: Lemma 5.7.12 (finite sums of monomials), Lemma 5.7.13 (the odd reduction, for each commutative group of exponents), Lemma 5.7.14 (the key step), Theorem 5.7.15 (the distance of the odd part and the end of Step 2 without best approximation) and Remark 5.7.16 (comparison with the first proof). Remark 5.7.16 checks the Lean claim on the map $R$: $R$ needs Lemma 5.2.2, part 5, and $R = 0$ for $G_0 = \mathbb{Z}[1/p]$, but the first proof uses $R$ only for the union base pair $(G_\lambda, \Gamma)$, so this is not a gap in it. The Lean lines of Theorem 5.7.9 and of the Status now say that Step 2 is in Lean over the union base, and that Step 0, `hroot`, `hbest` and `hres` are still not proved in Lean.

### Changed

- Volume 4, Chapter 3: each subsection of Section 3.1 opens with a motivation. New worked examples with full computations over each field: Example 3.1.11 (the cusp $y^2 = x^3$, three point blowups with the chart equations, the total transform $C_3 + 2E_1 + 3E_2 + 6E_3$ with simple normal crossings, the self-intersections $-3, -2, -1$, and why the third blowup is needed) and Example 3.1.12 (the node $y^2 = x^2(x + 1)$, one blowup). Five exercises with hints (the tacnode, $y^3 = x^5$, $y^2 = x^{2n+1}$, the delta invariant of $y^3 = x^5$, the node in characteristic 2). The proofs of Lemma 3.1.7, part 4, and Theorem 3.1.8, Step 4, now give the decomposition of $\mathcal{O}'/u\mathcal{O}'$ and the points on one component. The citations now give [CJS20, Theorems 0.1 and 0.3], [Har, Theorems V.3.8 and V.3.9] and [Har, Proposition V.3.6 and Corollary V.3.7]. No item is renumbered. Step A4 of tamnd/singularity#5.
- Volume 7, Sections 3.1 and 3.2: the Lean notes now name `Singularity/Invariant/LogJacobianCompletion.lean`. Theorem 3.2.3 is in $K[[x]]$ for power series at each $K$-rational point (`Singularity.span_X_pow_mul_logJacobianSeries_eq_map`). The changes of coordinates and the regular systems of parameters of $K[[x]]$ adapted to $E$ with power series units are in Lean (`Singularity.IsAdaptedParamsSeries`, `Singularity.residualOrderMaxParamsSeries_eq_or`), for a new equation that is a polynomial.
- Volume 4, Chapter 1: each section opens with a motivation and its use for the theorem of Lipman in Chapter 2. New worked examples with full computations: Example 1.1.13 (the blowup of the plane at a point, with the strict transforms of the cusp and the node), Example 1.1.14 (the blowup of the cone $z^2 = xy$ at its vertex, where the exceptional curve is a smooth conic and the blowup is regular) and Example 1.2.8 (the cusp surface, with its normalization, conductor and singular locus). Sections 1.1 and 1.2 end with exercises with hints, and the citations now give the theorem, section or Stacks tag. Step A2 of tamnd/singularity#5.
- Volume 4, Chapter 2: Sections 2.1 and 2.2 open with a motivation (why the condition $R^1 f_* \mathcal{O} = 0$, what fails for the cone over a plane cubic, the strategy of Lipman and why the process ends) and end with five exercises with hints each. New worked examples with full computations: Example 2.1.11 ($H^1 = 0$ on the resolution of $A_n$, by the exponent sequences of the monomials in the charts of Proposition 2.3.10 and Mayer-Vietoris), Example 2.1.12 ($H^1 \cong k$ on the blowup of the cone over a plane cubic, by the grading $q_* \mathcal{O} \cong \bigoplus_n \mathcal{O}_C(n)$) and Example 2.2.7 (the invariant $h_i$ of Proposition 2.2.6 in these two runs). Section 2.3 opens with a reading guide. The citations now give Stacks tags, theorem numbers and the page of [Lip78]. No item is renumbered. Step A3 of tamnd/singularity#5.
- Volume 3, Chapter 1: each section opens with a motivation and ends with four exercises with hints, and the chapter introduction names the prerequisites from [AM69]. New worked examples with full computations: Example 1.1.9 (the $p$-adic valuation of $\mathbb{Q}$, with $\mathbb{Z}_{(p)}$, its maximal ideal, the residue field $\mathbb{F}_p$ and the value group $\mathbb{Z}$), Example 1.1.10 (the order of a power series on $k((t))$ and on $k(t)$), Example 1.1.11 (the lexicographic valuation of rank 2 on $k(x, y)$, with its ring, value group, chain of primes and coarsening to $\operatorname{ord}_y$), Example 1.3.6 (the extensions of $v_p$ to $\mathbb{Q}(i)$ for $p = 5$, $3$ and $2$), Example 1.3.7 (the integral closure of $k[t^2, t^3]$ by Corollary 1.3.4) and Example 1.3.8 (three valuation rings that dominate $k[x, y]_{(x, y)}$). The proof of Corollary 1.3.5 now shows that the maximal ideal of $W \cap K$ is $\mathfrak{m}_W \cap K$. The citations now give the proposition, theorem or exercise of [AM69], [Mat] and Engler-Prestel. No item is renumbered. Step A2 of tamnd/singularity#6.

## [0.8.25] - 2026-12-02

### Added

- Volume 5, Theorem 4.3.14: a remark after the proof on the Lean status of the monomial step. Lean proves the monomial step from the regularity of $T_Q$ in the toric step (Lemma 4.3.12), with Steps 1 to 3, the claim $U_j \in \mathcal{O}_w$ of Step 4, and Step 9 proved (`Singularity.exists_toric_chart_valuationSubring`, `Singularity.hasRegularCenter_of_centerSubring_closure`). The regularity of $T_Q$ (the rest of Step 4 and Steps 5 to 8) is the hypothesis `Singularity.ToricChartRegular`. The Lean lines of Lemma 4.3.7, Lemma 4.3.12 and Theorem 4.3.14, and the status list at the end of Section 4.3, now name these results.

### Changed

- Volume 5, Lemma 1.3.3: the Lean line now names `Singularity.eq_of_comap_decompositionField_eq`, `Singularity.exists_mem_smul_eq_of_comap_fixedField_eq`, `Singularity.exists_valuation_sub_lt_one_of_mem_decompositionField` and `Singularity.exists_valuation_algebraMap_eq_of_mem_decompositionField` (singularity-lean PR #605). They show that the decomposition field is a finite substitute for the henselization: the extension is unique over it, and it is immediate. The degree formula $[L : L^Z] = e f d$ and the passage from $e = d = 1$ to the Galois form are still not in Lean.
- Volume 6, Proposition 2.2.1: the Lean line now names `Singularity.exists_adjoin_eq_top_of_isSeparable`, `Singularity.exists_X_pow_sub_C_of_finrank_eq_prime`, `Singularity.exists_monic_algEquiv_adjoin_singleton`, `Singularity.exists_smul_mem_adjoin_singleton`, `Singularity.exists_birational_generator_of_isSeparable`, `Singularity.exists_birational_generator_of_finrank_eq_prime` and five helper results (singularity-lean PR #603; the choice of a birational generator $z$ in Step 2, with $R[z] \cong R[X]/(F)$ and $c A \subseteq R[z]$ for a nonzero $c$). The gap "the existence of a generator $z$ with $A = S[z]$" is narrowed to the equality $A = S[z]$ itself, which is false in general.
- Volume 6, Proposition 2.2.1: the Lean line now names `Singularity.exists_finite_inj_algHom_of_ringKrullDim_eq`, `Singularity.adjoin_algebraMap_eq_top_of_adjoin_eq_top`, `Singularity.natDegree_minpoly_eq_finrank_of_adjoin_eq_top`, `Singularity.exists_monic_algEquiv_adjoinRoot` and `Singularity.exists_monic_algEquiv_adjoinRoot_mvPolynomial` (tamnd/singularity-lean#594), the algebraic form of the choice of $S$ by Noether normalization over a field and the hypersurface form $A \cong R[X]/(F)$ with $F$ monic of degree $[\operatorname{Frac} A : K]$. The Noether normalization of a complete local ring, the existence of a generator $z$ and the comparison of $S$ with its completion $k[[x, y, w]]$ are still not in Lean.
- Volume 9, Section 5.7, after the Lean proof of tamnd/singularity-lean#598 and #604: Remark 5.7.7 now cites Proposition 5.7.2, item 8, in place of a "Theorem 5.7.1". Step 2 of Theorem 5.7.9 now states $R(\wp(e)) = 0$ for $e \in B'$, from $R(e^p) = R(e)$, and says that a non-monomial $\kappa$ of the same leading term changes only the part $z$ of Corollary 4.2.37. The Lean lines of Theorem 5.7.9 and of the Status now name the reduction of Step 2 to `Singularity.TieOddDistance`, which is not proved. Two Lean paragraphs get a final period. Refers to #645.
- Volume 9, Sections 4.4 to 4.6, 4.8, 5.5, 5.9 and 5.14 and the Chapter 4 introduction: the Lean status after tamnd/singularity-lean#610 to #613. Section 4.8 now says that `BaseAlgebraicallyMaximal` (#613), `ConjugateApproximation` and `SwapCoordinate` (#611) are proved, that B6 holds for $p$ prime, that `CaseTwoOffValue` is reduced to `SubCaseTwoB` (#613), that #593 and #599 are merged, and that three statements stay open. Lemmas 4.5.7, 4.5.8, 4.5.10 and 4.5.11, Propositions 4.6.2 and 4.6.4 and Theorem 4.4.4 get Lean lines. Lemma 5.5.2, part 1, and steps 2 and 4 of Theorem 5.5.3 get Lean lines (#612), and a note after the proof of Theorem 5.5.3 shows that step 4 needs only part 1 of Lemma 5.5.2. Proposition 5.9.2, Lemma 5.9.3, Corollary 5.9.4 and Theorem 5.14.3 get Lean lines (#610, #602).

## [0.8.24] - 2026-12-02

### Added

- Volume 9, Section 5.14 (The full value group at the level zero): Lemma 5.14.1 (the immediate extension), Lemma 5.14.2 (the transcendental type, from Lemma 5.11.1), Theorem 5.14.3 (a chart at the level zero by one Taylor expansion), Theorem 5.14.4 (M in case (b) at the level 0), Corollaries 5.14.5 and 5.14.6 and Remarks 5.14.7 and 5.14.8. Step (vi) of the proof of Theorem 5.1.1 in Section 5.5 now takes M from Theorem 5.13.11 (case (a)) and Corollary 5.14.6 (finitely generated case), so the proof no longer uses Section 3.47, Proposition 3.50.7, [Nar21], [NN], [Ful93] or [Har I 1.8A]; Sections 5.1, 5.4, 5.8, 5.9, 5.10, 5.12 and 5.13 and the chapter introduction updated (tamnd/singularity-handbook#645).
- Volume 9, Section 5.13 (The rational subfield by monomial transforms): referee reports on Propositions 3.47.5 and 3.47.7 and on Theorem 5.9.1 (Remarks 5.13.1 and 5.13.2), Lemma 5.13.3 (the rational subfield is not Abhyankar), Proposition 5.13.4, Lemma 5.13.6 (the values of the chain), Lemma 5.13.7 (a monomial transform, by flatness), Theorem 5.13.10 (charts at each level), Theorem 5.13.11 (the property M for $k(x, W)$ without the toric chart), Example 5.13.12 and Remark 5.13.13, with the Status of Theorem 5.1.1 and items of Sections 5.1 and 5.9 (tamnd/singularity-handbook#645).
- Volume 9, Section 5.11 (The union base without the stability theorem): Lemmas 5.11.1 and 5.11.2, Theorem 5.11.3 (the union base is algebraically maximal, and each pseudo Cauchy sequence in it with no limit is of transcendental type, from Volume 5, Theorem 4.5.24, without [Kuh10]), Proposition 5.11.4 (Volume 5, Lemmas 4.5.20 to 4.5.23, over the union base), Remark 5.11.5 (the steps of Volume 5, Theorem 4.5.24, over the union base; Step 3 fails as written when $G_0$ is not finitely generated, with a replacement), Proposition 5.11.6, Lemma 5.11.7 (a criterion for defectlessness), Theorem 5.11.8 (Lemma 5.2.5 and Theorem 5.2.6 without [Kuh10]), Proposition 5.11.9 (the separation of Proposition 5.7.2, item 8, from algebraic maximality, without [Kap42]) and Remark 5.11.10 (the uses of Theorem 5.2.6, part 1, in Chapter 5). [Kuh10] still enters through Section 3.46 and Theorem 3.47.2. From the research notes, with the corrections listed in the section (tamnd/singularity-handbook#645).
- Volume 9, Section 5.12 (The base field and the trace of the stability theorem): Lemmas 5.12.1 and 5.12.2 (the decomposition of $L \otimes_K K^h$ into a product of henselizations), Theorem 5.12.3 (a valued field is defectless when its henselization is defectless, with no other hypothesis; a complete proof of a known direction), Corollary 5.12.4 (Lemma 3.46.6, part 1, and the monomial bases without [Kuh10]), Proposition 5.12.5 (the field $K_\infty$ of Section 3.55 is a union base, so Section 3.55 needs neither [Kuh10b] nor (M1)) and Remark 5.12.6 (each use of [Kuh10] in the proof of Theorem 5.1.1, and its replacement). Sections 5.2 to 5.10 and the chapter introduction now cite Theorems 5.11.3 and 5.11.8 for the union base, the Status of Proposition 5.7.3 is corrected, and the Status of Theorem 5.1.1 lists the outside inputs that remain. Chapter 3 gets a one-line pointer after Lemma 3.46.6. These are results of this project; they are not in a journal, and no outside expert has read them.
- Volume 9, Section 4.8 (The formal proof): the Lean proof of Theorem 4.1.1 in tamnd/singularity-lean. Theorem 4.8.1 (Target T1), the descent statement and the eight statements B1 to B8 (Definitions 4.8.2 and 4.8.4, Proposition 4.8.3, Theorem 4.8.5), the Lean proofs of B1, (M1) by transport, B2, B3, B4, B7 and B8 (Propositions 4.8.7 to 4.8.14, Lemma 4.8.9), the reductions of B5 and B6 (Propositions 4.8.16 to 4.8.19), the six open statements (Definition 4.8.20, Remark 4.8.21 on tamnd/singularity-lean#595), the assembly in the open tamnd/singularity-lean#593 (Theorem 4.8.22), and a table of the handbook results with their Lean names, modules and status. The formal proof is not complete.

### Changed

- Sections 5.7 and 5.11: Lean PR #588 is now cited as merged.
- Volume 9, Sections 3.55, 4.4, 4.5 and 4.8: the Lean status lines now say that tamnd/singularity-lean#569 to #579 are merged and that their statements are on `main`, from named hypotheses where the Lean result has them. Step 3 of the Lean proof of (M1) in Section 3.55 now cites [Kuh-book] for the conjugacy of the extensions of a valuation, in place of Volume 5, Theorem 4.5.24, which is a second proof of algebraic maximality. Refers to #609.
- Volume 9, Sections 5.11 and 5.13, after a referee reading inside the project: Lemma 5.11.2, part 3, now proves that $B_A$ has the value group $A$ and the residue field $k$, from Lemma 5.11.1, part 1, and fact (a) of Section 3.45. Lemma 5.11.7, part 2, now covers each finite extension of $N$ through an embedding in $\bar N$. The references of Section 5.13 cite [Mat, Theorem 17.8] in place of Section 17, and the Matsumura numbers are confirmed. Refers to #645.
- Volume 9, Sections 5.1, 5.5 and 5.14, after a referee reading inside the project: Lemma 5.14.9 proves that case (b) at the level $0$ gives $\Gamma = \Gamma_0$ without Theorem 3.46.15, so the closing sentence of Theorem 5.14.4 now has a proof. Corollary 5.14.5 and step (vi) of the proof of Theorem 5.1.1 now cite Corollary 5.10.4 in place of Lemma 3.45.8, and the input lists name facts (a) and (b) of Section 3.45 in place of facts (a) to (d). Minor corrections in Lemma 5.14.2, Theorem 5.14.4, Remark 5.14.7 and steps (v) and (vi). Refers to #645.

### Changed

- Volume V, Item 1.3.3: the Lean line now names `Singularity.exists_etaleGenerator_of_le_inertiaField` and `Singularity.hasLocalUniformization_of_le_inertiaField`, the second part with several extensions in its Galois form. The notes of Sections 1.3 and 2.2 now say that only the passage from the hypotheses $e = d = 1$ to the Galois form is not in Lean.

## [0.8.23] - 2026-12-02

### Added

- Volume 9, Section 5.7 (The exact distance of an Artin-Schreier generator): Remark 5.7.1 (Theorem 5.2.6, part 1, inside an algebraically closed field), Propositions 5.7.2 to 5.7.4 (Lemmas 4.2.33 to 4.2.41, the route of Remark 4.2.42 and the embedding of Lemma 5.4.2 over a union base, without [Kap42]), Theorem 5.7.5 (the exact distance $\operatorname{dist}(\theta, K_{G_0}) = \frac1p\operatorname{dist}(\wp(\theta), K_{G_0}) \le 0$ for a defect step), Example 5.7.6 (the formula fails without algebraic maximality), Corollary 5.7.8 (the exact distance of $T$) and Theorem 5.7.9 (a second proof of the conclusion of Theorem 5.3.7 that does not extend the embedding to the auxiliary root), with Remarks 5.7.7, 5.7.10 and 5.7.11. The Lean lines of Proposition 5.7.2 and Theorem 5.7.5 name `Singularity/Valuation/T2DistanceKernel.lean` of the open Lean PR tamnd/singularity-lean#588, which assumes best approximation over the base. From the research notes, with the corrections listed in the section (tamnd/singularity-handbook#645).
- Volume 9, Section 5.8 (the case of infinite distance): Lemma 5.8.1, Proposition 5.8.2, Theorem 5.8.3, Lemma 5.8.4, Theorems 5.8.5 and 5.8.6, Proposition 5.8.7, Corollary 5.8.8, Remark 5.8.9 and Example 5.8.10, from the research notes. The criterion $\operatorname{dist}(t, B) = \infty$ if and only if $[\hat F : \hat F^p] = p^m$, with a full proof of the converse through a bounded derivation. It is a second account of the case $\lambda = \infty$ of Theorem 5.1.1 and fills no gap.
- Volume 9, Sections 5.9 and 5.10 (the geometric bridge, and the étale transfer and local uniformization): Theorem 5.9.1, Proposition 5.9.2, Lemma 5.9.3, Corollary 5.9.4 and Remark 5.9.5; Lemma 5.10.1, Remark 5.10.2, Theorem 5.10.3 and Corollaries 5.10.4 and 5.10.5. Theorem 5.9.1 writes out the toric chart of Propositions 3.47.5 and 3.47.7 for the chain of Lemma 5.5.6, with Lemma 3.48.5; it is a second written form of that chart and not an independent check. Proposition 5.9.2 gives M($k(x, W)$) for $G = \Gamma$ without Section 3.47. An elementary proof of Lemma 3.45.8 in rank one. When $G$ is not finitely generated, Theorem 5.1.1 still rests on the chart of Section 3.47. Refers to #645.
- Volume 9, Sections 3.55, 4.4 and 4.5, after the Lean work on Target T1 (tamnd/singularity-lean#570, #571, #573, #575, #576, #578 and #579, all open). Lemma 4.5.18 has a second proof of parts (ii) and (iii) without the derivation and the completion, and a second proof of parts (iv) and (v) without Krasner's lemma, with conjugates over the henselian field $D_0$. Proposition 4.5.12 has a direct proof of the finite distance with an Artin-Schreier conjugate. Example 4.4.14 is a defect step with the distance $-p\sqrt3 \notin \mathbb{Q}\Gamma$, and it shows that the proof of Theorem 4.4.4 does not assume that the distance is a value. Section 3.55 has notes on the Lean proofs of (M1), by transport from a model in Hahn series with Volume 5, Theorem 4.5.24 and Zorn's lemma, and of Proposition 3.55.3, part 2, which does not use the algebraic independence of $x$ and $t$. Proposition 4.5.14, Lemma 4.5.16, Lemma 4.5.18 and Proposition 3.55.3 have Lean lines. Target T1 is not proved.

### Changed

- Volume 9, Section 3.43: two remarks after Corollary 3.43.10 on the Lean main reduction. The first says that a valuation of the outside hypothesis `hout` (tamnd/singularity-lean#554) does not have rank one, so Proposition 3.43.8 and Corollary 3.43.10 cover it at the level of local uniformization. The second says that tamnd/singularity-lean#583 replaces `hout` with the named hypothesis `RankOneReductionOverField`, which is [NS14, Theorem 1.1]. The line of [NS14] names the remark (#651).
- Volume 9, Chapter 5 (referee audit, tamnd/singularity-handbook#645): Section 5.5 gets Lemma 5.5.6, Lemma 5.5.7 and Proposition 5.5.8. They build the infinite chain of case (a) from the support of $t'$ or $V''$ and give the field $M$ from it, so the case $\lambda = \infty$ of Theorem 5.5.3 no longer cites [Kuh10], [Nar21], [NN] or Theorem 3.46.15, and [Ful93] only enters in case (b) when $G$ is finitely generated. The property $\mathrm{HR}(F)$ for $\lambda = \infty$ does not use Theorem 3.47.2; only $M(F)$ does, and the toric chart of Propositions 3.47.5 and 3.47.7 still has no literature support. Lemma 5.4.3 now ports Lemma 4.5.18 in place of [KV], and [KV] is gone from Chapter 5. Theorem 5.2.6 now says that a union base is defectless, keeps algebraic maximality as part 2 and adds $L' \cap B = B_i(x^A)$ as part 3. The converse in Lemma 5.1.2 has a Bezout proof. The status lines of Theorem 5.1.1, Section 5.5 and the chapter introduction follow. The new texts had no check by a reader who did not write them.

## [0.8.22] - 2026-12-02

### Added

- Volume 9, Section 4.6: Lean lines for Lemma 4.6.10, Proposition 4.6.13, Lemma 4.6.14 and Theorem 4.6.15. A second proof of the local uniformization part of Lemma 4.6.14 with the generator $1/(Z - 1)$, which does not use that regular local rings are factorial or the lemma of Gauss. A short proof of part 1 of Lemma 4.6.12 from part 2. A note in (B7) on the citation of Proposition 4.6.4, part 2, in Theorem 4.6.15.

- Volume 9, Section 3.70 (the gluing with control, track FP): Definition 3.70.1, Theorem 3.70.2, Corollary 3.70.3, Lemma 3.70.4, Theorem 3.70.5, Corollary 3.70.6 and Remark 3.70.7, from research notes 132 and 132a. The local ring of $V_0$ at the generic point of the surface $V(F_{13})$ of Construction 3.24.19 dominates no monoidal transform with a regular center, and a point of this kind stays in the fundamental locus of each strong pair that does not change the model near it. So each strong pair, toric or not, must change $V_0$ along $V(F_{13})$ to remove the bad curve, and (A$^{\rm w}$) fails if it does not change $V_0$ at $z$. The Lean lines name `Singularity/Scheme/PatchingPermanence.lean` (tamnd/singularity-lean#561).

- Volume 9, Section 3.71 studies the hypothesis `hperf` of the main reduction, that local uniformization in transcendence degree 4 over perfect fields gives it over all fields. Regularity does not go up along an inseparable extension of the base field (Lemma 3.71.2), and a separable descent to fields of finite $p$-degree works for some fields only (Proposition 3.71.4 and Lemma 3.71.5). The Frobenius descent to a field that contains $k$ holds over every field, from the theorem of Temkin (Theorem 3.71.7) or from local uniformization over perfect fields (Theorem 3.71.8). With it, `hperf` follows from the step of degree $p$ over all fields, and `hperf` is equivalent to the implication from the step over perfect fields to the step over all fields (Theorem 3.71.9 and Corollary 3.71.10). The Lean proof is in tamnd/singularity-lean#564, with the descent as a hypothesis.
- Volume 9, Section 3.72 (the rises from every integer delta, track M2): Lemma 3.72.1, Proposition 3.72.2, Theorem 3.72.3, Remark 3.72.4, Proposition 3.72.5, Corollary 3.72.6, Remarks 3.72.7 and 3.72.8 and Propositions 3.72.9 and 3.72.10, from research notes 133 and 133a. For every odd $p$ and every $d \ge 2$ the germ $\Phi_{p,d}$ has a $(1,1,1)$ point rise from $\delta = d$, and after the rise the branch reaches a point with $\delta = \omega = d - 1 + \frac1p$ and $\mu = 0$. The computed trees have at most one rise on a branch. No third rise, no unbounded family and no bound are known. The algebraic identities and the arithmetic are checked in the Lean file of research note 133, not yet in tamnd/singularity-lean.
- Volume 9, Section 3.24: a remark after Corollary 3.24.6 on the patching hypothesis of the main reduction in Lean. It says that the hypothesis is equivalent to patching over algebraically closed fields and a change of the base field, how $\mathrm{Fund}_4$ and the first half of Theorem 3.24.4 give the first part with one more statement, and why the change of the base field stays open (research note 129, task W4 of tamnd/singularity#10).

### Changed

- Volume 6, Proposition 2.2.1: the Lean line now names `Singularity.order_seriesPointTransform_extension_le`, `Singularity.order_seriesCleanPart_seriesPointTransform_extension_le`, `Singularity.exists_taylor_seriesPointTransform_extension_isSeriesClean` and the base change facts for the closed points of the exceptional divisor whose residue field is larger than $k$, in a base change model. The identification of the model with the scheme point is still not in Lean.
- Volume 4, Lemma 1.1.3, Theorem 1.1.2 and Theorem 3.1.8: the Lean lines now name `Singularity.Algebra.idealChartOverlapEquiv` (two charts agree on their overlap, in algebraic form), `Singularity.idealChartAwayEquiv` and `Singularity.blowupChartAwayEquiv` (inverting $u$ in a chart gives $R[1/u]$). The statements on schemes and the gluing are still not in Lean (tamnd/singularity-lean#566).
- Volume 6, Proposition 2.2.1: the Lean line now names `Singularity.exists_coeff_seriesPointTransform_not_dvd`, `Singularity.order_seriesCleanPart_seriesPointTransform_le`, `Singularity.exists_isSeriesClean_seriesPointTransform_add_pow` and `Singularity.exists_taylor_seriesPointTransform_isSeriesClean` (tamnd/singularity-lean#572). One cleaning step makes $g'$ clean at the $k$-rational points away from the origins of the charts, over a perfect field, with the bound $2m - q$ on the order. The sentence on what is not in Lean is narrowed to imperfect fields.
- Volume 9, Section 3.67: the literal Conjecture 3.24.25 follows from $\mathrm{Princ}_4$ by Proposition 3.67.9 only for curves that are components of the fundamental locus. In Construction 3.24.19 the bad curve is not a component (Corollary 3.70.6 (1)), so the example of Remark 1 after Proposition 3.67.9 is corrected, and Remark 3.67.12, the place on the map and the open list point to Section 3.70. Section 3.24 and the introduction of Chapter 3 say the same.
- Volume 3, Item 3.1.2: the Lean line now names `Singularity.ValuationSubring.sum_card_quotient_mul_finrank_residueField_le_finrank_of_injective`, the fundamental inequality in full, in each rank and for each $g$, and the steps of its proof by induction on $g$. The sentence that said the case $g \ge 3$ with different smallest common overrings is not in Lean is removed.
- Volume 6, Proposition 2.2.1: the Lean line now names `Singularity.seriesPointChart_eq_X_pow_mul`, `Singularity.seriesPointChart_X_pow_add_C_eq`, `Singularity.order_seriesPointTransform_le` and `Singularity.order_seriesPointTransform_self_le` for the bound on the order at the $k$-rational points of the exceptional divisor away from the origins of the charts, for power series. The sentence on what is not in Lean now names the closed points with a larger residue field and the cleanness of $g'$ at these points.
- Volume 4, Theorem 3.1.8: the Lean line now names the other pairs of components in the chart of the blowup (`Singularity.blowupChart_strict_isMaximal`, `Singularity.blowupChart_strict_eq_top`, `Singularity.isUnit_det_of_sup_eq_maximalIdeal`, `Singularity.blowupChart_strict_separated`) and the count of the blowups of Steps 3 and 4 in a combinatorial model (`Singularity.sncTau_blowup_lt`, `Singularity.sncTau_blowup_triple`, `Singularity.sncTriple_blowup`, `Singularity.exists_iterate_snc_config`). The geometric facts and the scheme statement of simple normal crossings are still not in Lean.

## [0.8.21] - 2026-12-02

### Added

- Volume 5, Section 4.5 (milestone S10, Target T1): Lemmas 4.5.20 and 4.5.21, Theorem 4.5.22, Proposition 4.5.23, Theorem 4.5.24 and Remark 4.5.25. They give a second proof that the henselization $K$ of the monomial field is algebraically maximal and that each pseudo Cauchy sequence in $K$ with no limit is of transcendental type. The proof uses a normal form for Artin-Schreier equations, Hensel's lemma, the $p$-basis of Lemma 4.5.2, a Sylow subgroup and the theorem of Ostrowski, and it does not use [Kuh10, Theorem 1.1]. The claim that $K$ is defectless still rests on [Kuh10, Theorem 1.1]. An outside expert has not read the proof. The new statements are not in Lean.

### Changed

- Volume 3, Theorem 3.1.2: the Lean line now names the declarations for the fundamental inequality when all the extension rings lie in one valuation ring $W$ with pairwise join $W$, for two extensions in each rank, for the comparison with $W \cap K$ and its residue field, and for the multiplicativity of $e$ along $W$. The inequality for $g \ge 3$ with different smallest common overrings is still not in Lean.
- Volume 6, Proposition 2.2.1: the Lean line now names the declarations for the form $z^p + c$ of an equation of degree $p$ in characteristic $p$ with derivative $0$, and for its Weierstrass form $(z^p + c) u$ over a complete local ring. The sentence on what is not in Lean now names the choice of $S$ by Noether normalization and the comparison of the singularities of $S$ and of its completion.
- Volume 3, Lemma 2.3.2: the Lean line now names `Singularity.ValuationSubring.reductionOfLE`, `Singularity.ValuationSubring.residueFieldEquivReductionOfLE`, `Singularity.nonempty_mulEquiv_valueGroup_reductionOfLE_coarsening` and the related declarations for part 2, from tamnd/singularity-lean#546, so part 2 is in Lean. Volume 3, Theorem 3.1.2: the Lean line now names these tools and states that the reduction through a common overring $W$ is still not in Lean.
- Volume 8, Proposition 2.4.3 and Volume 4, Lemma 1.1.3: the Lean lines now name the algebraic form of the isomorphism $D_+(x t) \cong \operatorname{Spec} R[I/x]$, in `Singularity/Algebra/ReesAwayChart.lean` of the Lean repository (tamnd/singularity-lean#547). For $x \in I$ the degree 0 part of the localization of the Rees algebra at $x t$ is isomorphic to the chart $R[I/x]$ as an $R$-algebra. The isomorphism as schemes and the gluing of the charts are still not in Lean.
- Volume 6, Proposition 2.2.1: the Lean line now names the declarations for the equation $z^p + g$ after one blowup at the origin of a chart, with the bound $\operatorname{ord} g - p \le \operatorname{ord} g' \le 2 \operatorname{ord} g - p$ on the order. They are in `Singularity/Valuation/InseparableStepChart.lean` of the Lean repository. The other points of the exceptional divisor, Theorem 1.2.6 and the choice of $S$ are not in Lean.
- Volume 5, Section 4.5 (milestone S10, Target T1): the setting says that the second proof also uses that $k$ is algebraically closed. A paragraph after Corollary 4.5.6 points to Theorem 4.5.24 and says which claim still needs [Kuh10]. The status list and the references name the new items.
- Volume 9, Chapter 4 (milestone S10, Target T1): Step 0 of the proof of Theorem 4.4.2 now says why $\beta_1$ and $\beta_J$ are finite elements of $\Gamma$, and why no separate case for $\lambda \notin \mathbb{Q}\Gamma$ is needed. Item 4 of the input list of Section 4.1 points to Volume 5, Theorem 4.5.24.
- Volume 3, Theorem 3.1.2: the Lean line now names the fundamental inequality for several extensions in each rank when the valuation rings are pairwise independent, from `Singularity/Valuation/FundamentalInequalityIndependent.lean` of the Lean repository. The case of two rings with a common proper overring, which needs the reduction through the coarsening, is still not in Lean.
- Volume 4, Theorem 3.1.8: the Lean line now names the identification $B/(t) \cong R/(v)$ in the chart model, the claim $b \in (v) + \mathfrak{m}_Q^2$ and the contact of the strict transform in Step 3, from `Singularity/Surface/BlowupCurveContactChart.lean` (tamnd/singularity-lean#543). It says that the fact that $R/(v)$ is a discrete valuation ring is a hypothesis, and that the other pairs and the conclusion are still not in Lean.
- Volume 4, Lemma 1.1.3: the Lean line now names the algebraic form of part 1 from tamnd/singularity-lean#528, the cover of the blowup by the charts $D_+(f_i t)$.
- Volume 4, Lemma 3.1.7 and Theorem 3.1.8: the Lean lines now name the declarations for part 4 of the lemma in a length form and for the algebra of Steps 3 and 4 of the proof of part 2 of the theorem. They are in `Singularity/Surface/BlowupCurveMultiplicity.lean` of the Lean repository. The decomposition over the points of $C'$, the geometric facts of the steps and the conclusion on simple normal crossings are not in Lean.
- Volume 8, Proposition 2.4.3: the Lean line now names the cover by the four charts in algebraic form, in `Singularity/Algebra/NodeBlowupCover.lean` of the Lean repository. The irrelevant ideal of the Rees algebra of $I = (u, v, t_1, t_2)$ is generated by $u t, v t, t_1 t, t_2 t$, and the four charts are the charts $P[I/x]$ of `idealChart`. The isomorphism $D_+(x t) \cong \operatorname{Spec} P[I/x]$ and the gluing as a scheme are still not in Lean.
- Volume 3, Theorem 3.1.2: the Lean line now names `ValuationSubring.sum_card_quotient_mul_finrank_residueField_le_finrank` (the fundamental inequality for each $g$ when the value groups are archimedean), the linear independence step `ValuationSubring.linearIndependent_sigma_of_valuation` (each rank), and the approximation theorem in rank 1 `ValuationSubring.exists_valuation_sub_lt_of_not_le`. The case $g \ge 2$ in rank at least 2 is still not in Lean.
- Volume 9, Sections 3.51, 3.62, 3.64, 3.65 and 3.66 name the Lean declarations for Lemma 3.51.3 and for the algebra of the parts with the tag [P]: the echo identity, the support formulas, Lemma 3.66.2, Proposition 3.66.3 and the bounds with fractions. They are in `Singularity/Invariant/EchoIdentities.lean` of the Lean repository, with the steps as models on the coefficients and the support conditions as hypotheses. The parts with the tag [C], the rule and the values of the invariants are not in Lean.
- Volume 7, Theorem 3.2.3: the Lean line now also names `Singularity.map_logJacobian_eq_map_pointChart_prime`, the law at each point of the exceptional divisor of the chart with no translation, also at the points that are not $K$-rational.
- Volume 7, Section 3.1: the Lean lines now name the bound $d^{\max} \in \{\rho, \rho + 1\}$ over the adapted changes of $K[x]$ (`Singularity.residualOrderMax_eq_or`) and over the polynomial regular systems of parameters adapted to $E$ (`Singularity.residualOrderMaxParams_eq_or`).
- Volume 7, Section 3.1: the Lean line on the unit factor $u^p$ now names the power series results of `Singularity/Invariant/LogJacobianPowerSeries.lean`, so it no longer says that the units of $K[[x]]$ that are not polynomials are not in Lean.
- Volume 5, Proposition 3.1.2: a new remark after the proposition says which valuations of a function field of transcendence degree 2 need the theorem of Lipman. These are the valuations of rational rank 1 with an algebraic residue field, and, over an imperfect field only, the Abhyankar valuations with a residue field that is not separable. The Lean line also names `Singularity.hasLocalUniformization_of_trdeg_eq_two`, and the remark names the weaker hypothesis `Singularity.LocalUniformizationTrdegTwoHard` of the Lean repository. The hard rest is not proved in Lean.

## [0.8.20] - 2026-12-01

### Added

- Volume 9, Example 4.7.7 (milestone S10, Target T1): a defect step in Case 2 of Theorem 4.4.4, for each prime $p$, over $k(x_1, x_2)$ with $\nu(x_1) = 1$ and $\nu(x_2) = \sqrt 2$. Remark 4.4.13 now gives the correct case for each example.
- Volume 9, Lemma 3.45.17 (the polynomial extension of a state), from Steps 2 and 4 of the proof of Proposition 3.45.10.

### Changed

- Volume 9, Chapter 4 (milestone S10, Target T1): the text gives two routes for the case of a finite distance. The first route depends on Theorem 3.47.2, the second route (Theorem 4.6.15, Proposition 4.6.16, Remark 4.6.17) does not. Lemmas 4.5.3 and 4.5.6 get second proofs from Proposition 4.2.41 that do not use [Kap42].

- Volume 9, Chapter 4 (milestone S10, Target T1): the repairs of the full reading of Part 4 (research notes, full-reading-1). Remark 4.7.4 (2) now treats the equations $a^p - a = cx^{-e}$ correctly: the trivial extension or a ramified extension of degree $p$, never an immediate one. The input list of Section 4.1 says that the main ends of Theorems 4.4.2 and 4.4.4 still use Lemmas 4.2.25 and 4.2.26 and Corollary 4.3.12. The status of Proposition 4.6.16 lists the input through (M1). Theorem 4.6.15 (1) no longer cites a paragraph that uses Lemma 3.52.12. Section 4.2 defines a defectless field, Lemma 4.2.21 (3) and Proposition 4.6.2, Step 1, have exact wordings, and the second proof of Lemma 4.5.3 says why Lemma 4.2.40 holds in $\Omega$. Examples 4.7.1, 4.7.2 and 4.7.7 give the reasons for the degrees, the citation for $d_0$ and the case split on $p \mid s$. Section 4.5 states that Lemma 4.5.7 is the lemma of this section, and the prefix "Volume 9" is gone. The status lines record the full reading as a second reading of the statements that it checked (#609).
- Volume 9, Sections 3.45 to 3.58 and Chapter 4 (milestone S10, Target T1): the repairs of the reading of the Chapter 3 inputs (research notes, full-reading-2-chapter3). The new Lemma 3.45.17 states Steps 2 and 4 of the proof of Proposition 3.45.10, and the proof of Theorem 3.58.7 cites it. Remark 3.58.10 says where M($K_0$) comes from. Remarks 4.6.5 and 4.7.5 say that Theorem 3.58.7 is the form, for the property M, of [KK09, Lemma 3.9], and that its proof does not use that lemma. The status lines of Sections 3.45 and 3.46, Theorem 3.47.2, Proposition 3.47.8, Lemma 3.50.6, Proposition 3.50.7, Lemma 3.52.12, Proposition 3.55.3 and Theorem 3.58.7 record this reading (#609).

## [0.8.19] - 2026-12-01

### Added

- Volume 0, Section 5.1 describes edition 0.8.19.
- Volume 9, Section 4.2 (milestone S10, Target T1): Lemma 4.2.33 proves $\mathrm{dist}(u^p, K_0) = p\,\mathrm{dist}(u, K_0)$ over a monomial base in cut form, and Lemma 4.2.34 gives the exact Artin-Schreier distance $\mu/p$ for $\mu \le 0$. Lemmas 4.2.35 and 4.2.36 and Corollary 4.2.37 give the finite reduction and a ramified root from a finite truncation, with no infinite reduction and no hypothesis on the distance. Lemma 4.2.39 gives a uniform error bound from one fixed element. Lemma 4.2.40, Proposition 4.2.41 and Remark 4.2.42 give a route that does not use Kaplansky's Theorem 3 (tamnd/singularity-handbook#614).
- Volume 9, Section 4.3: Corollary 4.3.12 gives the exact distance of $T$. Lemma 4.3.13 is the correct form of the base change claim, and Example 4.3.14 shows that the set of values $\nu(t - K')$ can change (#614).
- Volume 9, Section 4.4: Lemma 4.4.11 proves that $K' = k(x^{\Gamma'})$ is a monomial base. Remark 4.4.12 explains the use of $t \in H$ in Sub-case 2b (#613).
- Volume 9, Section 4.5: Lemma 4.5.16 proves the standard fact (St1) with the ramification character. Remark 4.5.17 uses $A_4$ with $p = 2$ to show why the chain is built after the base change. Lemma 4.5.18 is a second proof of the perturbation lemma without $m \ge 2$, Theorem 3.52.6 or Lemma 3.52.12 (#613).
- Volume 9, Section 4.6: Lemmas 4.6.10 to 4.6.14, Theorem 4.6.15 and Proposition 4.6.16 give a second proof of the property M that does not use Theorem 3.47.2. Remark 4.6.18 says that the proof gives henselian rationality with a monomial basis. Example 4.7.6 computes a good ring by the second route (#615).

### Changed

- Volume 9, Remark 4.6.3 (2) now says that the proof of [KV, Theorem 14.5] assumes a transcendental approximation type, and why this holds in Part 4.
- Volume 9, Sections 4.5 to 4.7: the standard fact (St1) now points to Lemma 4.5.16, and Proposition 4.6.2 cites Lemma 4.5.18 in place of $m \ge 2$.

- Volume 3, Lemma 3.1.5: the Lean line now names `Singularity.ValuationSubring.exists_one_lt_valuation_forall_lt_one_of_comap_eq`, `Singularity.ValuationSubring.exists_approx_one_of_comap_eq`, `Singularity.ValuationSubring.exists_one_lt_valuation_forall_lt_one` and `Singularity.ValuationSubring.exists_approx_one_of_not_le`. Part 1 is in Lean for each rank, and part 2 is in Lean with archimedean value groups, without a hypothesis on $x$.
- Volume 3, Theorem 3.1.2: the Lean line now names `Singularity.ValuationSubring.exists_valuation_lt_one_forall_one_lt`, `Singularity.ValuationSubring.exists_valuation_sub_one_lt_one_forall_lt_one` and `Singularity.ValuationSubring.exists_approx_one_of_comap_eq`, the approximation step for incomparable valuation rings. The inequality for $g \ge 2$ is still not in Lean.
- Volume 6, Proposition 2.2.1: the Lean line now names `Singularity.exists_add_pow_eq_seriesCleanPart`, `Singularity.exists_isSeriesClean_add_pow`, `Singularity.pow_eq_zero_of_isSeriesClean` and `Singularity.exists_taylor_X_pow_sub_C_eq_seriesCleanPart`. The cleaning of $g$ by $z \mapsto z + \varphi$ with $\varphi$ a power series is now in Lean.
- Volume 5, Item 2.2.7: the Lean line now names `Singularity.IsAbhyankarValuation.exists_isSeparable_residueField_comap`, `Singularity.isSeparable_residueField_of_isSeparable_adjoin_residue` and `Singularity.range_algebraMap_residueField_eq_adjoin_residue`. The residue extension $Kv/K_0v_0$ of the choice of Theorem 2.2.1 is separable and $K_0v_0 = k(\bar{y})$. Only the degree $[Kv : K_0v_0] = [K : K_0]$ is not in Lean.
- Volume 6, Proposition 2.2.1: the Lean line now names `Singularity.exists_adjoin_eq_top_of_finrank_eq_prime`, `Singularity.exists_X_pow_sub_C_model`, `Singularity.exists_algebraMap_eq_of_isIntegral_of_pow_eq`, `Singularity.eq_X_pow_add_C_of_aeval_eq_zero` and `Singularity.eq_sum_pow_mul_of_pow_eq`, the equation $z^p + g$ of a purely inseparable step over a domain $S$. The sentence on what is not in Lean now names the choice of $S = k[[x, y, w]]$, the bound on the order of $g$ and the cleaning of $g$.
- Volume 5, Theorem 2.2.1: the text after the Lean line now names `Singularity.IsAbhyankarValuation.exists_isMonomialValuation_comap_of_isSeparablyGenerated`, the choice of the subfield in the proof. The text after Proposition 2.2.7 now names `Singularity.IsAbhyankarValuation.exists_isMonomialValuation_comap_basis` (values a basis of the value group, so $e = 1$) and `Singularity.IsAbhyankarValuation.exists_isSeparable_residue` (a separating transcendence basis of residues), and it says what is still missing.
- Volume 4, Lemma 3.1.7: the Lean line now names `Singularity.blowupCurve_length_eq_choose_add`, the length form of part 5. Theorem 3.1.8 now names `Singularity.blowupCurve_delta_step`, `Singularity.blowups_le_length` and `Singularity.blowups_le_length_toNat`, which prove the hypothesis of `Singularity.blowups_le_delta` for lengths. Corollary 3.1.9 now names `Singularity.length_quotient_eq_sum_choose_add` and `Singularity.length_quotient_eq_sum_of_blowups`. The chart facts and the statements on schemes are still not in Lean.
- Volume 4, Lemma 2.3.9: the Lean line now names `Singularity.IsPOneTransition.mul`, `Singularity.IsPOneTransition.one`, `Singularity.isPOneTransition_principal`, `Singularity.IsPOneTransition.add_principal` and `Singularity.IsPOneTransition.eq_zero_of_principal`, parts 1 and 3 in the model by transition functions.

## [0.8.18] - 2026-12-01

### Added

- Volume 0, Section 5.1 describes edition 0.8.18.
- Volume 9, Section 6.32 gives the cyclic towers. For each $m \ge 2$ the field $\mathbb{F}_m$ is the closure of $k(x_1, \dots, x_m, t)$ in a Hahn field, where the base variable of the tower $t$ runs through $x_1, \dots, x_m$ in a cyclic order. It is a rational complete field of rational rank $m$ of the analytic regime in the open class with $\Gamma = p\Gamma$ and essential rank $m$. Its $m + 1$ coordinate distances lie in pairwise different cosets of $\Gamma$ (Theorem 6.32.14), so the hypotheses of Theorem 6.21.13 hold, and the distance formula, (DIR), (NF) and (UP) hold (Theorem 6.32.15). Over a base with $\Gamma_0 = p\Gamma_0$ and a system whose distances lie in pairwise different cosets, each pure tie with two terms satisfies (NF) for any vector (Theorem 6.32.20; for a base of rational rank one this follows from Theorem 6.25.9). The text of Remark 6.21.14, of the end of Section 6.21, of the paragraph after Theorem 6.30.13, and of the status of Problems 6.29.22, 6.29.24, 6.31.16 and 6.31.17 now refers to the section. The section proves no case of (UP) for a general field of rational rank $m \ge 3$.

- Volume 9, Section 3.69 gives the inputs of Jung's method and a lab test of maximal contact. Theorem 3.69.5 is Theorem 3.21.7 with each input named, and it needs only the local monomialization $\mathrm{LM}_4$ of Definition 3.69.1, which $\mathrm{Emb}(\mathbb P^4)$ implies. Lemma 3.69.2 proves the lemma of Cutkosky on monomials, and Lemma 3.69.4 proves the tame step from Hypothesis 3.21.4 by Kummer theory. Definition 3.69.7 and Lemma 3.69.8 give the tower of maximal contact that the programs of research note 124 compute, and Proposition 3.69.10 gives their results as computer evidence. The results come from research note 124 and its referee check, note 124a (tamnd/singularity#297).

### Changed

- Volume 9, Section 3.21: the proof of Lemma 3.21.6 inverts the nonzero elements of $R^*$, not of $R$. Items 1 and 5 of the open list point to Section 3.69.

## [0.8.17] - 2026-12-01

### Added

- Volume 0, Section 5.1 describes edition 0.8.17.
- Volume 9, Section 6.31 gives the tower with an alternating base. The field is the closure of $k(x_1, x_2, t)$ in a Hahn field, where the base variable of the tower $t$ alternates between $x_1$ and $x_2$. It is a rational complete field of rational rank $2$ of the analytic regime in the open class with $\Gamma = p\Gamma$, essential rank $2$ and a distance $d(t)$ outside $\Gamma \otimes \mathbb{Q}$ (Theorem 6.31.10). This answers Problem 6.26.30 with yes. Corollary 6.31.13 gives a field of rational rank $3$ in the open class with essential rank $2$ and a mixed tie. The text of Sections 6.26 and 6.28 and of the chapter introduction that named Problem 6.26.30 as open now refers to the theorem. Section 6.29 has one added clause in a proof, and the opening of Section 6.22 states its limit in the words of its last part. The section proves no case of (UP) for a general field of rational rank $m \ge 3$.
- Volume 9, Section 6.30 studies the pure ties with two terms. It sorts the elements outside $\mathbb{F}^p$ into the ramified type, where the distance is attained, and the immediate type, where it is not (Proposition 6.30.2). At an element of immediate type (NF) is the same as (DIR) (Corollary 6.30.6), and for a pure tie $g + g'y^p$ this reduces (NF) to the question (Q) whether two members with the directions of $g$ and $g'$ can come from one system (Theorems 6.30.9 and 6.30.12). (Q) holds over each base with $\Gamma_0 = p\Gamma_0$ and a system whose distances lie in pairwise different cosets of $\Gamma_0$ (Theorem 6.30.13). The section gives criteria for a tie with an attained coefficient (Theorems 6.30.16 and 6.30.18), a criterion for a member of a system (Theorem 6.30.20), and the condition that a tie with three or more terms puts on the base (Proposition 6.30.25). The theorems are reductions and criteria, the section states seven open problems, and it proves no new case of (UP) for rational rank $3$ or more.
- Volume 9, Section 3.68 computes the full trees of Rule 61.9' from the root for germs where the hypotheses (H), (A) or (T) of Definition 3.62.1 fail, with an exact count of the rises under stated conditions (Lemma 3.68.1). On $461$ germs over $\mathbb F_3$ with the depth cut $14$, $349$ trees are complete, $138$ with two rises on a branch and none with three (Proposition 3.68.6), and the trees without a cut give the same (Proposition 3.68.7). Every second rise is a point rise from $\delta = 2$ to a $\delta$ in $(2, 3)$ that is not an integer (Proposition 3.68.12), and a third rise after it needs a climb of at least $\lceil \log_2 \frac1\epsilon \rceil$ steps (Proposition 3.68.13). For $p = 2$ the vertex test is Lemma 3.68.10. No germ with three rises is found, and the bound on the rises stays open.

### Changed

- Volume 9, Sections 3.62, 3.64 and 3.66: the open items on the branches where (H), (A) or (T) fails now point to Section 3.68.

## [0.8.16] - 2026-12-01

### Added

- Volume 0, Section 5.1 describes edition 0.8.16.
- Volume 9, Section 6.29 treats the elements of Problem 6.27.14 in the (NF) form. Roots of order prime to $p$ of monomials in the members of a system give a new system with the same first member (Lemmas 6.29.1 to 6.29.3). An element with a mixed tie with two terms satisfies (NF) when its coefficient in $p\mathbb{Z}^J$ does, for each vector of the tie (Theorem 6.29.7), and a pure tie satisfies (NF) when its coefficients have the directions of distinct members of one system and its vectors are part of a basis (Theorem 6.29.13). Proposition 6.29.16 sorts the proofs of Sections 6.21, 6.24 and 6.25 into the proofs that give (NF) and the proofs that give only $\mathcal{S}$. The theorems are reductions to (NF) for the base, the section states seven open problems, and it proves no new case of (UP) for rational rank $3$ or more.

### Changed

- Volume 5, Examples 4.8.9 and 4.8.11: the Lean lines now name `Singularity.hasseDeriv_one_X_pow_succ_add`, `Singularity.hasseDeriv_char_normalize_X_pow_succ_add`, `Singularity.sub_mul_sub_eq_of_eq_add_pow`, `Singularity.hasseDeriv_two_cubic_of_charTwo`, `Singularity.cubic_sub_C_sq_mul_X_sub_C_sq` and the other algebraic computations of the two examples, from tamnd/singularity-lean#500. They say that the value statements and the Hensel step are not in Lean.
- Volume 5, Lemma 4.7.13: the Lean line now names `Singularity.pow_char_sub_self_eq_eval_artinSchreierPeel`, `Singularity.adjoin_pair_sub_mul_pow_eq`, `Singularity.hasseDeriv_X_pow_char_pow`, `Singularity.hasseDeriv_artinSchreierPeel` and the other proofs of the algebra of the peeling step, from tamnd/singularity-lean#497. It says that $\delta \in K_0$, $M^{(1)}_* \ge M_*$ and the case of a constant $f^{(1)}$ are not in Lean.
- Volume 5, Example 4.6.9: the Lean line now names `Singularity.valuation_sub_pow_eq_max`, `Singularity.idealX_valuation_X_sub_zero_pow_le`, `Singularity.idealX_valuation_X_pow_add_sub_X_pow_le`, `Singularity.idealX_valuation_sub_X_ne` and the other valuation computations for $k(t)$, from tamnd/singularity-lean#497. It says that the construction of $w$, $\Gamma_w = \frac{1}{p}\mathbb{Z}$, $e(L/K) = p$ and $Kv = k$ are not in Lean.
- Volume 2, Lemma 3.3.7: the Lean line now names `Singularity.familyMonoPart_mul_familyNonmonoPart`, `Singularity.eq_familyNonmonoPart_of_mul` and `Singularity.familyNonmonoPart_eq_of_span_prod_pow_mul_eq` for all components at once and part 2 with integer coefficients, from tamnd/singularity-lean#499. The sheaf form on $X$ is still not in Lean.
- Volume 6, Examples 4.3.3, 4.3.5 and 4.3.6: the Lean lines now name `Singularity.Examples.example_4_3_3_cpIota`, `Singularity.Examples.example_4_3_3_cpIota'`, `Singularity.Examples.example_4_3_5_cpIota_0` to `Singularity.Examples.example_4_3_5_cpIota_3`, `Singularity.Examples.example_4_3_6_cpIota` and `Singularity.Examples.example_4_3_6_cpIota'` for the values of $\omega$ and $\iota$, from tamnd/singularity-lean#498. Condition (E) and the count of the 40 points of Example 4.3.6 are still not in Lean.
- Volume 4, Lemma 3.1.7: the Lean line now names `Singularity.blowupCurve_length_adjoinRoot`, `Singularity.length_quotient_pow_smul_eq_mul`, `Singularity.length_quotient_maximalIdeal_pow_of_ringKrullDim_eq_two`, `Singularity.blowupCurve_length_quotient_sup` and `Singularity.blowupCurve_length_quotient_eq_choose` for the lengths of part 3, and `Singularity.length_quotient_eq_add_length_quotient_of_le` for the additivity of length in part 5, from tamnd/singularity-lean#495. The chart facts are hypotheses, and part 4 and the rest of part 5 are still not in Lean.
- Volume 5, Example 3.2.1: the Lean line now names `Singularity.card_quotient_eq_one_of_zpowers_eq_top` and `Singularity.finrank_residueField_eq_one_of_forall_exists` for part 2 in an abstract form, from tamnd/singularity-lean#494. The facts on the arc valuation are hypotheses in Lean.
- Volume 8, Proposition 2.4.3: the Lean line now names `Singularity.Algebra.nodeBlowupChartVEquiv`, `Singularity.Algebra.nodeBlowupChartT₂Equiv`, `Singularity.Algebra.nodeBlowupChartVHom_Z` and `Singularity.Algebra.nodeBlowupChartT₂Hom_Z` for the charts $v$ and $t_2$, from tamnd/singularity-lean#493. The cover by the four charts and the inverse image of $Z$ as a closed set are still not in Lean.
- Volume 3, Lemma 2.3.2: the Lean line now names `Singularity.ker_unitsMap_mapOfLE_coarsening` and `Singularity.nonempty_mulEquiv_valueGroup_coarsening` for the isomorphism $\Gamma_W \cong \Gamma_v/\Delta$ of part 1, from tamnd/singularity-lean#492. The line says that part 2 is not in Lean yet.
- Volume 3, Proposition 3.2.3: the Lean line now names `exists_forall_valuation_sub_le_of_card_mul_finrank_eq`, which chooses the families $x_i$ and $y_j$ from $e$ and $f$, and `card_quotient_mul_finrank_residueField_lt_finrank_of_forall_exists` for the remark after the proof, from tamnd/singularity-lean#491.
- Volume 5, Lemma 4.8.5: the Lean line now names `Singularity.eq_aeval_of_derivative_eq_zero`, `Singularity.exists_expand_eq_sum_mul_pow` and `Singularity.eq_aeval_of_derivative_eq_zero_of_valuation`, from tamnd/singularity-lean#489. Facts (P) and (V) are hypotheses in Lean.
- Volume 5, Lemmas 4.5.2, 4.5.7, 4.5.9, 4.5.10 and 4.5.11: the Lean lines now name the proofs for the monomials $u^e$ (`Singularity.exists_valuation_sum_monomial_mul_pow_eq` and others), the leading terms in an immediate extension (`Singularity.exists_sub_lt_of_immediate` and others), the finite set $E_h$ (`Singularity.exists_finset_line_values_ne` and others) and the passage to the limit $\Lambda$ (`Singularity.exists_eq_pow_of_isMin_of_near` and others). The sentences on what is not in Lean are narrower.
- Volume 4, Proposition 2.3.2: the Lean line now names `Singularity.Algebra.isRegularLocalRing_anSurface_iff` and `Singularity.Algebra.isRegularLocalRing_anSurface_origin_iff`, from tamnd/singularity-lean#488, for part 1 at the rational points. The line says that the integrality, the normality, the other closed points and parts 3 and 4 are not in Lean yet.
- Volume 4, Lemma 2.3.1, Lemma 2.3.4 and Example 2.3.5: the Lean lines now name `Singularity.Algebra.isRegularLocalRing_quotient_localization_pointIdeal_iff`, `Singularity.Algebra.isRegularLocalRing_purelyInseparable_iff_fin_two` and `Singularity.Algebra.isRegularLocalRing_exampleTwoThreeFive_iff`, from tamnd/singularity-lean#486. The step from $\mathfrak{m}_P^2$ to the singular points in Lemma 2.3.4 is now in Lean. For Example 2.3.5, only the singular rational points of $X$ are in Lean, and the singular points of the blowup are not.
- Volume 3, Corollary 2.1.3 and Theorem 3.1.2: the Lean lines now name `Singularity.card_quotient_mul_finrank_residueField_le_finrank` and the finiteness of $e$ and $f$ for a finite extension, from tamnd/singularity-lean#487. Theorem 3.1.2 is now in Lean for $g = 1$, and the case $g \ge 2$ is still missing.
- Volume 5, Lemma 4.6.1, Lemma 4.6.4 and Corollary 4.6.7: the Lean lines now name `Singularity.exists_pow_eq_algebraMap_of_mem_adjoin`, `Singularity.valuation_eq_of_adjoin_eq_top`, `Singularity.exists_valuation_pow_eq_of_mem_adjoin`, `Singularity.exists_valuation_sub_lt_one_of_mem_adjoin`, `Singularity.relIndex_valueGroup_eq_one_or_eq` and `Singularity.relIndex_valueGroup_eq_iff_exists`, from tamnd/singularity-lean#485. Only the existence of the extension $w$ and the defect statement of Corollary 4.6.7, part 2, are still not in Lean.
- Volume 4, Lemma 2.3.1: the Lean line now names the proofs of the dimension and the regularity of $\mathcal{O}_{X,P}$, from tamnd/singularity-lean#482. The notes after Lemmas 2.3.1 and 2.3.4 say what is in Lean.
- Volume 6, Definition 3.1.3: the Lean line now names `Singularity.exists_pos_isUniqueMinimizer_of_mem_extremePoints_projPolyhedron`, from tamnd/singularity-lean#481, so the existence of a weight for which a vertex is the only minimum point is in Lean.

## [0.8.15] - 2026-12-01

### Added

- Volume 0, Section 5.1 describes edition 0.8.15.
- Volume 9, Section 3.67 studies the gluing of local patchings for $\mathrm{Fund}_4$ (Problem P2 of research notes 77 and 83). It defines admissible pairs of models (Definition 3.67.1) and shows that, as pure statements of existence, the good pairs are equivalent to $\mathrm{Fund}_4$ (Proposition 3.67.3). The condition (A$^{\rm w}$) of Proposition 3.24.21 holds if and only if there is no bad chain of components of the fundamental locus (Theorem 3.67.4, with the Lean proof `Singularity.weakPatching_iff_not_hasBadChain` of its topological form), and chains with more than one component are necessary (Example 3.67.6). The end of a bad chain at $L$ is rigid (Lemma 3.67.7). Conjecture 3.24.25, as it is stated, follows from $\mathrm{Princ}_4$ (Proposition 3.67.9). In Construction 3.24.19 each repair in the strong toric model must remove the face $F_{13}$, and a repair by stars contains the star at $F_{13}$ (Theorem 3.67.11). For finitely many divisorial valuations the problem is easy (Proposition 3.67.13), and two valuations already break the method (Remark 3.67.15). The gluing in the form that the method needs is Problem 3.67.16, which stays open.
- Volume 9, Section 6.26 defines the essential rank of a rational complete field, which counts the coordinates that are not spectator coordinates (Definition 6.26.5 and Proposition 6.26.7), and the normal form condition (NF), which gives (UP) (Proposition 6.26.17). Under the readings (G1) to (G4) of Section 6.13 and (UP) for rational rank $2$, each field of essential rank one satisfies (UP) (Corollary 6.26.12). A mixed tie with two terms whose vectors differ by a primitive vector is decided over each base in which each element has the direction of a member of a system (Proposition 6.26.23). The section states five open problems, and it proves no case of (UP) for a general field of rational rank $m \ge 3$.
- Volume 9, Section 6.27 shows that the moves of the sharp ball keep the normal form condition (NF) (Proposition 6.27.1), so the fields of Theorem 6.22.18 satisfy (NF), which answers Problem 6.26.29 (Corollary 6.27.2). For the critical tie $g + y$, in which the weight of the spectator coordinate $y$ is the distance of $g$, (NF) for $g$ in the base gives (NF) for $g + y$ (Theorem 6.27.4), and a mixed tie with two terms and a primitive vector reduces to this case (Corollary 6.27.5). The section states four open problems, and it proves no case of (UP) for a general field of rational rank $m \ge 3$. The status line of Problem 6.26.29 in Section 6.26 now names the answer.
- Volume 9, Section 6.28 tests one construction of a base for Problem 6.26.30: an element $W + \tau$ over the toric base of rank $2$, with a wild part $W$ of rational rank one and a series $\tau$ of Section 6.23. Above the accumulation point of $W$ the series $\tau$ is absorbed (Theorem 6.28.4 and Proposition 6.28.10), and below it the value group is free of rank $2$ (Lemma 6.28.8). The section gives a base in the open class with a distance outside $\Gamma \otimes \mathbb{Q}$ and essential rank one (Proposition 6.28.12) and a value group that forces essential rank two (Proposition 6.28.14). It states five open problems, Problem 6.26.30 stays open, and the section proves no new case of (UP).

### Changed

- Volume 9, Section 3.24: the open item on Conjecture 3.24.25 now points to Section 3.67.
- Volume 1, Lemma 6.3.4: the Lean line now names `Singularity.Algebra.MvHasse.isDiffOp_hasseDeriv` and `Singularity.Algebra.isDiffOp_polynomial_hasseDeriv`, so the last claim on $\partial^{(\beta)}$ is in Lean.

## [0.8.14] - 2026-12-01

### Added

- Volume 0, Section 5.1 describes edition 0.8.14.
- Volume 9, Section 6.24 proves, under the readings (G1) to (G4) of Section 6.13, that a base field of rational rank one whose distances meet two cosets of the value group has a rational coordinate system with its two distances in different cosets (Theorem 6.24.5). It decides the ties with two terms and the ties with three terms under a value condition, and it reduces the undecided elements of the fields $\mathbb{F}_0\langle z\rangle$ to the ties with three terms, independent vectors and no base index with the value condition (Corollary 6.24.18). The section proves no case of (UP) for a general field of rational rank $m \ge 3$.
- Volume 9, Section 6.25 proves that, for a base field of rational rank one with a $p$-divisible value group and a rational coordinate system in either order with its two distances in different cosets, each tie with two terms and each tie with three terms whose vectors are linearly independent gives an element of $\mathcal{S}$ (Theorem 6.25.9). The proof replaces one coordinate of the base by a root of an order prime to $p$. Under the readings (G1) to (G4) of Section 6.13 and (UP) for rational rank $2$, all elements of the fields $\mathbb{F}_0\langle z\rangle$ are decided (Corollary 6.25.16). The section proves no case of (UP) for a general field of rational rank $m \ge 3$.
- Volume 9, Section 6.10: the status of Question 6.10.27 now says that the answer is yes, by Proposition 6.22.16.

## [0.8.13] - 2026-12-01

### Added

- Volume 0, Section 5.1 describes edition 0.8.13.
- Volume 9, Section 3.66: where a third rise can start. On the branches of Sections 3.64 and 3.65 for $p = 3$, two of the four monomials at $\xi_1$ that can cancel the piece of $\rho$ never occur, since $[a_5]_{552}(N_1) = [a_2]_{221}(N_1) = 0$ (Lemma 3.66.2). With $M = [a_4]_{540}(N_2)$, $M = \lambda'^3A_4 + s'^3\lambda'A_1$ and $[a_5]_{650}(N_2) = \lambda'^3\rho + 2s'M$ (Proposition 3.66.3). So if $\rho \ne 0$, then $\delta(N_2) \le \frac94$, $L \le \frac54$ at the point $7$ and $\delta(\xi_2) \le 2L - 1 \le \frac32$, also in the cancelled sub-case, and Corollary 3.64.7 (2) never applies (Theorem 3.66.4). The cancelled sub-case occurs: $450$ computed germs in it reach $\xi_2$, with $\delta(\xi_2) \in \{1, \frac76, \frac43, \frac75, \frac32\}$, so the bound $\frac32$ is sharp [C] (Proposition 3.66.5). At $k$-rational points a third rise does not start at the points $6$, $7$ and $\xi_2$, and it starts at least $\lceil \log_2\frac1{\delta(\xi_2) - 1} \rceil$ steps below $\xi_2$ (Corollary 3.66.6, Proposition 3.66.7 and Theorem 3.66.12, a weak form of Theorem 3.63.6 (2) after the second rise). The pruning rules and the memo of the tree computations are sound (Lemmas 3.66.8 and 3.66.9). The $450$ trees below $\xi_2$ are complete with no rise [C] (Proposition 3.66.10). On the $21$ germs of the class $\delta(\xi_2) = \frac75$ of Section 3.65 no rise starts at depth $4$ or less below $\xi_2$, and the full trees are open [C] (Proposition 3.66.11). The section applies the eleven fixes of the referee check 122a. Whether the second rise is the last one stays open.
- Volume 9, Section 6.21 proves a closed ball at a coordinate of a rational complete field and applies it to the tower family of Section 6.20, where it gives $d_0(x) = p/(p - 1)$ for the disjunctive sequences. Over a base field whose two coordinate distances lie in different cosets it decides, under a condition on the value group, the ties with two terms and the ties with three independent terms, so the fields with spectator coordinates over the disjunctive bases have $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$, with one line by line check inside the project, no outside reading and a proof that does not use (UP) for $m = 2$.
- Volume 9, Section 6.22 sorts the elements outside the $p$-th powers into directions, gives a distance basis when $\Gamma = p\Gamma$, and proves that a rational coordinate system with orthogonal differentials and equal distances in each coset of $\Gamma$ gives $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$. It builds, for each $m \ge 2$, fields of rational rank $m$ in the open class with this property, so (UP) holds for these special fields, and it gives a new proof of (UP) for the base field of Section 6.19. It does not prove (UP) for a general $m \ge 3$. The numbered statements had one line by line check inside the project and no outside reading.
- Volume 9, Section 6.23 studies the immediate extensions of the toric base by one series $\tau$. It proves that the toric base is algebraically maximal (a statement that is expected to be known, with a direct proof), gives a formula for each distance to the $p$-th powers, and finds two kinds of fields: with an orthogonal basis of the differentials, and without one but with each distance attained. These fields have a finitely generated value group, so the section gives no new case of (UP). The statements had one line by line check inside the project and no outside reading.

### Changed

- Volume 9, Sections 6.16 and 6.20: the tie under automorphisms. Proposition 6.16.20 proves that a map of the field with a uniform gain of value keeps the distance to the $p$-th powers, the set of the tie and the kind of the tie, and that the automorphisms of Theorem 6.11.5 are such maps. Lemma 6.16.21 and Proposition 6.16.22 give the exact condition for an automorphism that adds a spectator coordinate to the first coordinate. Proposition 6.20.20 and Remark 6.20.21 apply this to the tower family: the translation $t \mapsto t + z$ is an automorphism that maps an element with no tie to an element with a mixed tie, so the tie depends on the series description. The text no longer says that the invariance under the automorphisms of Theorem 6.11.5 is not known.
- Volume 9, Sections 3.63, 3.64 and 3.65: item 2 of the open list of Section 3.63 points to Theorem 3.66.12. Item 4 of the open list of Section 3.64 now says that $(2, 5, 4)$ and $(1, 2, 2)$ never occur and that $(2, 4, 3)$ and $(1, 1, 1)$ occur in the cancelled sub-case, and it points to Theorem 3.66.4 and Remark 3.66.13 (3). Remark 3.65.10 (3) points to Theorem 3.66.4, and items 3 and 4 of the open list of Section 3.65 say what Section 3.66 proves and computes for the cancelled sub-case and for a third rise below $\xi_2$.

## [0.8.12] - 2026-12-01

### Added

- Volume 0, Section 5.1 describes edition 0.8.12.
- Volume 9, Section 3.65: the curve test at the point 7. At the point $7$ of the route for $p = 3$, two steps after the second rise, the rule takes the curve $V(z, y_0, y_1)$ if and only if $L \le K$, where $L$ is the least slope of a monomial with $e_2 = 0$ and $K$ is the least value of $(e_0 + e_1)/i$ over the monomials with $e_2 \ge 1$, and $L \ge 1$ always holds there (Lemma 3.65.2). The data at $\xi_1$ give $K \ge \min(\Phi, 1) + \frac16$ (Lemma 3.65.3), and the pieces of $\rho$ give $L \le \frac65$ or $L \le \frac76$ outside the cancelled sub-case $[a_5]_{650}(N_2) = [a_6]_{760}(N_2) = 0$, and $\delta(\xi_2) \le 2L - 1$ (Proposition 3.65.4). So under (A), (H), (T), local conditions at the point $7$, $\Phi(\xi_1) \ge 1$ and $L \le \frac76$, the rule takes the curve at $7$ (Theorem 3.65.5). A term with the factor $Q^m$ keeps $L$ and can lower $K$ (Proposition 3.65.6). In a filtered search, $2216$ germs with $\rho \ne 0$ keep two rises and reach $\xi_2$, $1208$ with $\pi = 0$ and $1008$ with $\pi \ne 0$ [C] (Propositions 3.65.7 and 3.65.8). No rational child of $\xi_2$ rises on these germs or on $7296$ germs with two added terms, which reach $\delta(\xi_2) = \frac75$; the trees below $\xi_2$ of this class were not computed to the end (Proposition 3.65.9). The section applies the fifteen fixes of the referee check 121a. A third rise stays open.
- Volume 9, Section 6.20 gives a family of base fields of rational rank one in the open class, built from a tower of $p$-power relations, with an element whose distance to the $p$-th powers is irrational. So it gives a positive answer to Problem 6.19.26, with one line by line check inside the project and no outside reading.

### Changed

- Volume 1, Theorem 4.4.9 now has a proof of part 2 and of the uniqueness in part 1 for each field of characteristic $p$, and the Lean line names all three parts for each such field. Proposition 5.2.6 is in Lean for each complete Noetherian local ring.
- Volume 9, Section 3.64: items 2, 4, 5 and 6 of the open list point to Section 3.65. Item 2 says that the stop at the point $7$ is a property of the germs $W^\rho$, $V^\rho$ and $U^\rho$, item 4 states the cancelled sub-case with the coefficients at $N_2$, item 5 cites the proof under hypotheses of Theorem 3.65.5, and item 6 is now the third rise on the branches with $\pi \ne 0$ and $\rho \ne 0$, which exist. The text after Corollary 3.64.10 and Remark 3.64.11 point to Section 3.65. Section 3.51 points to Section 3.65 in its open list.
- Volume 9, Section 6.19 names the Lean declarations for Lemma 6.19.4, for the linear algebra of Theorem 6.19.5, part 1, and for Lemma 6.19.6. They are in `Singularity/Valuation/NormCosets.lean` and `Singularity/Valuation/NormDimensionTwo.lean` of the Lean repository, for an ultrametric norm on a vector space over a field with a valuation. The norm of the differentials and the distances are not in Lean.
- Volume 9, Lemma 6.10.7 and Proposition 6.19.29 name the Lean declarations for the bound for the value of a derivative of a polynomial. They are in `Singularity/Valuation/DerivativeValueBound.lean` of the Lean repository, for a field with a valuation. The derivations of the fields and the distances are not in Lean.

## [0.8.11] - 2026-12-01

### Added

- Volume 0, Section 5.1 describes edition 0.8.11.
- Volume 9, Section 6.19: the norm of the differentials and the distances. Let $\mathbb{F}$ be a complete field of rank one and characteristic $p$ with $[\mathbb{F} : \mathbb{F}^p] = p^N$. The section defines an ultrametric norm on the differentials of $\mathbb{F}$ with $|ds| = \operatorname{dist}(s, \mathbb{F}^p)$. So the distances lie in at most $N$ cosets of the value group, elements with distances in different cosets are $p$-independent, and $dg' = f\,dg$ gives $d(g') = \nu(f) + d(g)$. The section names the parts that are in the literature. A tie of Section 6.16 has at most $m_0 + 2$ terms, and a mixed tie reduces to the exponent one. For the base field $\mathbb{F}_0$ of Example 6.16.13 each distance is $\min(\nu(\partial_tg), \nu(\partial_xg) + 2)$ and lies in the value group, so no element of $\mathbb{F}_0\langle y\rangle$ has a tie for any weights independent modulo $\mathbb{Q}$. Sections 6.16 and 6.17 now point to this result. A family of base fields of rational rank one that are not in the open class has an element $u$ with $d_0(u) = \alpha$ for each real number $\alpha$, so an irrational distance and a tie exist there. Whether a base field of the open class has an irrational distance is stated as Problem 6.19.26. The section does not prove (UP) for any $m \ge 3$.

## [0.8.10] - 2026-12-01

### Added

- Volume 0, Section 5.1 describes edition 0.8.10.
- Volume 9, Section 3.64: the zeros of the echo. If the transform of a simultaneously prepared coordinate is already prepared for the weight $(1,1,1)$ at a rational point, the step of the rule is not a rise, for a point step and for a curve step (Proposition 3.64.1). So a second rise at a rational $\lambda'$-point has $s' \ne 0$, and under the hypotheses of Corollary 3.62.7 a third rise needs $\pi = 0$ (Corollary 3.64.2). The second image $\rho = [a_5]_{850}(N_1)$ has support formulas (Proposition 3.64.4), a rise at $N_2$ needs $\delta(N_2) > \frac83 - \mu_2(\xi_1)$ (Lemma 3.64.5), and the monomials with $e_2 < \frac23 i$ whose piece $0$ survives are the images of $P$ and of $\rho$ (Lemma 3.64.6); in a sub-case with $\pi = 0$ this gives $\delta(N_2) \in \{\frac{13}6, \frac{11}5\}$ and no point rise from the next start under (C) (Corollary 3.64.7). The germs $W^\rho$, $V^\rho$ and $U^\rho$ have two rises with $\pi = 0$, exactly when $\lambda^{3a - 4} = 1$ for $W^\rho$ and $\lambda = 1$ for the others [C] (Proposition 3.64.8), and on them the route stops two steps after the second rise, with no third rise in the trees below the second start [C] (Proposition 3.64.9). The section applies the eight fixes of the referee check 120a. A third rise on a branch with $\pi = 0$ stays open.
- Volume 9, Section 6.17: the tame step. Let $\mathbb{F}$ be a rational complete field of the analytic regime with a rational coordinate system $(T, X)$, let $K$ be the closure of $k(X)$, and let $s = A(T)/B(T)$ with coprime $A, B \in K[Z]$ of a degree $n$ with $1 \le n < p$. Then the closure $M_1$ of $K(s^{1/p})$ is a rational complete field with the coordinates $(s^{1/p}, X)$, the field $M = \mathbb{F}(s^{1/p})$ is $M_1(T)$ with $[M : M_1] = (\Gamma_M : \Gamma_{M_1}) \le n$, and $M$ is a rational complete field, so $s \in \mathcal{S}$ (Theorem 6.17.9). The last step uses that a totally ramified extension of a degree prime to $p$ of a rational complete field is rational complete (Propositions 6.17.6 and 6.17.8), which depends on Theorem 3.47.2, part 2; there is no such input when the ramification index is $1$ (Remark 6.17.10). The section gives the distance of a power (Lemma 6.17.15) and the form for fields with spectator coordinates (Corollary 6.17.16). It says nothing new for $p = 2$ and nothing for a degree $n \ge p$, it does not show that an element in its range is left open by the earlier sections, and it does not solve Problem 6.11.13.
- Volume 9, Section 6.18: tame projections. Let $\mathbb{F}$ be a rational complete field of rational rank $m$ of the analytic regime, and let $\mathbb{F}' \subseteq \mathbb{F}$ be a subfield that is a rational complete field of rational rank $m$ with $[\mathbb{F} : \mathbb{F}']$ finite and prime to $p$. Then $\mathcal{S}(\mathbb{F}') \subseteq \mathcal{S}(\mathbb{F})$ (Theorem 6.18.1); the proof uses the lemma of Ostrowski and Proposition 6.17.8, and so it depends on Theorem 3.47.2, part 2, unless the degree is $1$. A projection is a family $(S, X')$ over whose closed field $\mathbb{F}$ is finite, and it is tame if the degree is prime to $p$ (Definition 6.18.3); each member of a tame projection lies in $\mathcal{S}$ (Corollary 6.18.5). The section gives three ways to find a tame projection with a given member: a count of roots with the Newton polygon (Corollary 6.18.8), an order less than $p$ in one coordinate of a positive rational coordinate system (Theorem 6.18.16), and an order less than $p$ along an admissible curve or in an admissible direction of the same power series ring (Corollaries 6.18.19 and 6.18.21). It states the open problem (TAME) and proves that (SUP) gives (TAME) and that (TAME) gives $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$ (Problem 6.18.13, Proposition 6.18.14), and it gives a new stop for the iteration through good rings (Corollary 6.18.25). The section treats tame cases only, it shows no element that it decides and that the earlier sections leave open, the wild case is open (Remark 6.18.26, Problem 6.18.27), and the section does not prove (UP) for any $m \ge 3$.

### Changed

- Volume 9, Section 3.62: the summary, the remark after Corollary 3.62.7, the text after Proposition 3.62.8, the list on the extension fields and item 2 of the open list now say that a zero of $s'$ at a rational point removes the second rise [P] and that a zero of $\pi$ does not [C], with pointers to Section 3.64. Parts (1) to (3) of Proposition 3.62.8 are unchanged. The introduction of the chapter is corrected in the same way, and Section 3.51 points to Section 3.64 in its open list.

## [0.8.9] - 2026-12-01

### Added

- Volume 0, Section 5.1 describes edition 0.8.9.
- Volume 9, Section 6.15: the sharp ball. Let $\mathbb{F}$ be a complete field of characteristic $p$ with a valuation of rank one, a finite $p$-basis and a perfect field $k$ on which the valuation is trivial, and let $d(s)$ be the distance of $s$ to $\mathbb{F}^p$. If $\nu(r) > d(s)$, then $s + r = \varphi(s) + c^p$ with an automorphism $\varphi$ of the valued field over $k$, and the two extensions by the $p$-th roots of $s$ and $s + r$ are isomorphic as valued fields (Theorem 6.15.3). So in a rational complete field of the analytic regime the set $\mathcal{S}$ is a union of classes of an equivalence relation with the radius $d(s)$ (Corollary 6.15.5). The section gives two criteria for $s \in \mathcal{S}$ (Corollaries 6.15.7 and 6.15.8), it shows that the derivations with a positive norm move $s$ exactly into its sharp ball (Proposition 6.15.10), and it states the boundary case $\nu(r) = d(s)$ as the open Problem 6.15.11.
- Volume 9, Section 6.16: fields with spectator coordinates. Let $\mathbb{F}_0$ be a rational complete field of the analytic regime with the value group $\Gamma_0$, and let $\mathbb{F} = \mathbb{F}_0\langle y\rangle$ be the completion of $\mathbb{F}_0(y)$ for the Gauss valuation with weights that are independent modulo $\Gamma_0 \otimes \mathbb{Q}$ (Lemma 6.16.1, Definition 6.16.2). Each element of $\mathbb{F}$ is a series in $y$ (Proposition 6.16.3), $\mathbb{F}$ is a rational complete field of the analytic regime, and it is in the open class if and only if $\mathbb{F}_0$ is (Proposition 6.16.4). A monomial $gy^a$ with $a \notin p\mathbb{Z}^J$ gives a rational step with no hypothesis on $\mathbb{F}_0$ (Proposition 6.16.6). The distance to the $p$-th powers is the least of numbers that the terms of the series give (Lemma 6.16.7). With (UP) for $\mathbb{F}_0$, each element for which exactly one term gives the distance lies in $\mathcal{S}$ (Theorem 6.16.10); the proof uses Corollary 6.15.5 and does not use Proposition 6.11.11, part 5. For a countable field $k$ and weights outside a countable union of affine hyperplanes this gives $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$ (Corollary 6.16.12), and so fields of the open class of each rank $m \ge 3$ in which each element gives a rational step (Example 6.16.13). The other elements have a tie; the ties are stated as the open Problems 6.16.15 and 6.16.16, with a reduction and some facts (Propositions 6.16.18 and 6.16.19). The section does not prove (UP) for any $m \ge 3$.

## [0.8.8] - 2026-12-01

### Added

- Volume 0, Section 5.1 describes edition 0.8.8.
- Volume 9, Section 6.13: the case $m = 1$ by a derivation and the normal form of Giraud. For a regular local ring of dimension 2 along the valuation, the derivations that kill $s$ have a generator $E$ with coprime coefficients and $E^p = cE$ (Lemma 6.13.2). If $E$ is regular or its linear part is not nilpotent, $s$ gives a rational step with an explicit coordinate system (Theorem 6.13.3). With the normal form theorem of Giraud, quoted with stated readings, this gives a second proof of (UP) for $m = 1$ that does not use Theorem 3.48.7 (Theorem 6.13.9 and Corollary 6.13.10). The section states a question for $m \ge 3$ as the open Problem 6.13.15.
- Volume 9, Section 6.14: a principal logarithmic gradient gives a rational step. If one entry of the gradient or of the logarithmic gradient of $s$ in a positive rational coordinate system divides the other entries in $k[[\zeta]]$, then new formal coordinates $\zeta'$ and a vector $v \notin p\mathbb{Z}^{m+1}$ give $\mathbb{F}^p(s) = \mathbb{F}^p(\zeta'^v)$, so $s \in \mathcal{S}$ (Theorem 6.14.6). The section shows that the test contains Proposition 6.12.9, part 1, and Proposition 6.12.7, shows how the test changes under two changes of coordinates, and states the existence of coordinates for the test as the open Problem 6.14.9.

### Changed

- Volume 0, Section 5.1: the paragraph on edition 0.8.7 now names Section 3.63 of Volume 9, which is part of that edition.

## [0.8.7] - 2026-12-01

### Added

- Volume 0, Section 5.1 describes edition 0.8.7.
- Volume 9, Section 6.12: formal coordinates of a rational complete field. A step by a $p$-th root keeps $\dim_{\mathbb{F}_p}\Gamma/p\Gamma$, so the open case of (UP) is the class with $\dim_{\mathbb{F}_p}\Gamma/p\Gamma < m$ (Proposition 6.12.1 and Corollary 6.12.2). A power series ring embeds in each rational complete field of the analytic regime (Lemma 6.12.3), and its coordinates give new elements with a rational step (Propositions 6.12.7, 6.12.9 and 6.12.10). The section reduces (UP) to polynomials (Proposition 6.12.11), gives an intermediate field form (Proposition 6.12.16), and states the reduced form as the open Problem 6.12.17.
- Volume 9, Section 3.63: a bound on the rises under a cap on the slope. If the third index $m$ of a curve has $\mu_m \notin \mathbb Z$ and $\delta(\mathbb 1_S) = \delta - \mu_m$, then no lift has order $\delta$ and the $\delta$-face does not move (Lemma 3.63.1). So every curve rise has $\mu_m = 0$ (Corollary 3.63.4), a rise with $\delta(\xi') \le \delta(\xi)$ is the last one (Corollary 3.63.5), and every rise except the last one has $\delta(\xi') > \delta(\xi) \ge 2$; a branch at rational points with $\delta \le 2$ at the target of each rise has at most one rise, for any tie-break (Theorem 3.63.6). This closes the open case of Proposition 3.56.2 (3). Example 3.63.7 shows that $\mu_m \notin \mathbb Z$ is needed, and Propositions 3.63.8 and 3.63.9 give the computed checks [C]. The section applies the ten fixes of the referee check 119a. A bound without a cap stays open.

### Changed

- Volume 1, Section 6.4: the text now proves the converse of the theorem of Kunz in each dimension, with the method of Lech, and the Lean line of Theorem 6.4.7 gives the theorem in full.
- Volume 9, Sections 3.42, 3.51, 3.56 and 3.62 point to Section 3.63 in their open lists, and Section 3.56 also after Proposition 3.56.2.

## [0.8.6] - 2026-11-30

### Added

- Volume 0, Section 5.1 describes edition 0.8.6.
- Volume 9, Section 6.9: the property HR after a purely inseparable extension of the base. If $x \in F^m$ has values that are linearly independent over $\mathbb{Q}$ and $F$ is separably generated over $K = k(x)$, then HR($F(x^{1/p^n})$) and HR($K.F^{p^n}$) hold for all large $n$ (Theorem 6.9.9), with a first step when $F$ is not separably generated over $K$ (Corollary 6.9.10). The section also studies the descent to $F$ (Propositions 6.9.12 and 6.9.13) and gives a criterion for HR($F$) (Proposition 6.9.14). It quotes Theorem 3.2.6 of Temkin and Theorem 3.4 of Knaf and Kuhlmann. The open problem is not solved.
- Volume 9, Section 6.10: examples of the p-degree of the completion. A field with $s = 0$ and $d = 2$ (Theorem 6.10.15) and for each $m$ a field with $s = m - 1$ and $d = m + 1$ (Corollary 6.10.17) answer Question 6.6.14 with no; an Artin-Schreier tower gives $s = 0$, $d = 1$ and $F \subseteq C_x$ (Theorem 6.10.20), so the first part of Question 6.6.13 has the answer no; for $m = 1$ each pair $(s, d)$ with $s \le d$ occurs. All these fields are rational, so they give no new case of HR($F$); the open problem is not solved.
- Volume 9, Section 6.11: in the open case $d = m + 1$, HR($F$) depends only on the completion $\hat F$ (Theorem 6.11.8), by automorphisms of a complete field with a finite $p$-basis (Theorem 6.11.5). Theorem 6.11.10 reduces HR($F$) for all fields of the Setting to the step by a $p$-th root (UP), with one direction conditional on Theorem 6.9.9, and Problem 6.11.13 states (UP) as open.

### Changed

- Volume 9, Section 3.52: Problem 3.52.19 is decided. Theorem 3.52.23 proves that the test case with $m = 1$ is analytically bounded, with $\Lambda_0 = 1$ and $\Lambda_1 \le 1 + 1/\ell_1$, and with equality when $p$ does not divide $\ell_1 - 1$. Lemmas 3.52.20 to 3.52.22 give the proof, Remark 3.52.24 says that this gives no new case of local uniformization, and Example 3.52.25 gives a series of the same kind that is not analytically bounded. The new statements are not in Lean.

## [0.8.5] - 2026-11-30

### Changed

- Volume 1, Section 6.4: the text now proves the converse of the theorem of Kunz in dimension at most 1, and the Lean line of Theorem 6.4.7 gives the Lean proof.
- Volume 1, Theorem 5.2.5: the text now gives the proof that a Cohen-Macaulay ring is universally catenary in three steps, and the Lean line gives the Lean proof of the theorem in full.
- Volume 1, Theorem 5.2.3: the text now proves that a Dedekind domain whose field of fractions has characteristic $0$ is J-2, and the Lean lines of Theorem 5.2.3, Corollary 5.2.9 and Theorem 5.3.3 give the Lean proof.
- Volume 1, Theorem 4.4.9: the Lean line now gives the existence of a Cohen ring for each field of characteristic $p$, in `Singularity.Algebra.exists_isCohenRing_of_charP`.
- Volume 9, Chapter 4 is repaired after a new line by line check: Corollary 4.3.2 is split in two parts, Lemma 4.3.5 has the correct hypothesis, six proofs get a missing line, Proposition 4.6.2 gets its credit to Kuhlmann and Vlahu, and two citation labels are corrected, also in Section 3.47.
- Volume 9, Sections 3.38, 3.44 and 3.51 point to Section 3.61 in their open lists.

### Added

- Volume 0, Section 5.1 describes edition 0.8.5.
- Volume 9, Section 6.8: the case of p-degree at most m. If $[\hat F : \hat F^p] \le p^m$, then HR($F$) and M($F$) hold (Theorem 6.8.3), and conversely $F \subseteq C_z$ for some $z \in F^m$ gives $[\hat F : \hat F^p] \le p^m$ (Corollary 6.8.10). So the open case is exactly the case where $\hat F$ is separable over $F$ (Corollary 6.8.14), and there HR($F$) depends only on $F^h$ (Corollary 6.8.13). The section states this case as Problem 6.8.16. The open problem is not solved.
- Volume 9, Section 6.7: the purely inseparable step and a derivation, with a criterion for the descent of henselian rationality and an open question.
- Volume 9, Section 3.60: the purely inseparable step at the second level. If one of the two distances of the tower is infinite, each dense step is henselian rational (Proposition 3.60.17); under a condition of transcendental type the steps of case (i) are henselian rational (Proposition 3.60.24) and case (ii) has no coordinate of the evident form (Proposition 3.60.28); for a countable $k$ immediate steps of case (ii) exist (Theorem 3.60.26), with a separable closure and no dense step over them (Proposition 3.60.29), and the $p$-degree of the closure is bounded by a field invariant (Proposition 3.60.20). The first open case is reduced to one membership question (Proposition 3.60.41), and five questions stay open.
- Volume 9, Section 3.59: the step of algebraic type. Over a base with M, an immediate transcendental step of algebraic type gives a defect extension of the henselization of degree $d = p^e$ (Propositions 3.59.4 and 3.59.5); two sufficient conditions give M for the step or for a finite extension inside the henselization (Theorems 3.59.13 and 3.59.14); the descent inside the henselization is Question 3.59.15, answered in transcendence degree 2 (Proposition 3.59.16); examples in characteristic 2 give a new case with M (Proposition 3.59.20) and the smallest open case (Question 3.59.23). The step is not solved, and the open problem is not solved.
- Volume 9, Section 3.61: two rises for p = 5, and points that are not rational. A germ $W_5$ over $\mathbb F_5$ has a branch of Rule 61.9' with two rises (Proposition 3.61.1, computed). Lemma 3.61.2, Propositions 3.61.3 and 3.61.4 and Lemma 3.61.5 prove the mechanism: one more chart origin, the cancellation at $\lambda^9 = 1$, and a breaker term. Propositions 3.61.6 to 3.61.9 give the computer tests. Proposition 3.61.10 proves the two facts of Remark 3.38.10 by a base change, and Corollary 3.61.11 extends the one-step results and the branch results built from them to all closed points. Propositions 3.61.12 to 3.61.14 show rises, and branches with two rises, through closed points that are not rational. The question of Remark 3.30.21 stays open.
- Add Chapter 5 of Volume 9: Theorem 5.1.1 states that a valuation of rank one with residue field $k$ on a function field of transcendence degree $m + 1$ over an algebraically closed field of characteristic $p$, with a value group $G$ of rational rank $m$ and $\dim_{\mathbb{F}_p}G/pG = m$, gives the property M and local uniformization; Section 5.2 proves that the henselization of a union of monomial bases is algebraically maximal (Theorem 5.2.6); Section 5.3 moves the dominant index theorem to this base (Theorem 5.3.8), with ties in $pG$ (Theorem 5.3.7); Section 5.4 moves the chain and the tame descent (Propositions 5.4.10 and 5.4.12), with a Kummer extension of degree $|G/n_0G|$ (Lemma 5.4.5), a counterexample to Lemma 4.5.4 over the union base (Example 5.4.6) and a perturbation lemma from Kuhlmann and Vlahu (Lemma 5.4.3); Section 5.5 computes the exact value group $\Gamma + \mathbb{Z}S(W)$ (Lemma 5.5.2) and gives the corrected last step (Theorem 5.5.3), whose first form is false (Remark 5.5.4); Section 5.6 gives four examples and the list of what was checked. When $G$ is not finitely generated, the proof depends on Theorem 3.47.2 in case (a). An outside expert has not read the proof, and the open problem is not solved.
- Add Chapter 6 of Volume 9: the wild case of corank one, where $\dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F < m$, stays open (Problem 6.1.2). Theorem 6.3.3, the dense type theorem, is a claim with a written proof: if the completion of $F$ is finite and separable over the closure of a field generated by monomials and $p$-power roots of some of them, and the monomials are $p$-independent in $F$, then $F$ lies in the henselization of a subfield $k(x, t')$, and Corollary 6.3.4 gives M($F$) through Proposition 3.50.7 and Theorem 3.47.2. Theorem 6.6.7 is a second claim with a written proof: if $[\hat F : \hat F^p] = p^s$, so that the completion has no inseparable defect, then $F$ lies in the henselization of a subfield $k(x, t')$; the proof uses a primitive element theorem with a compactness argument (Lemma 6.6.1 and Theorem 6.6.3). Each of the two theorems had one line by line check inside the project and no outside reading. The fields with $[\hat F : \hat F^p] > p^s$ stay open. The chapter does not solve $\mathrm{Res}(p, 4)$.
- Volume 9, Section 3.62: a third rise. For $p = 3$ the coefficient $\gamma$ of Proposition 3.51.14 at the second rise is a sum of three terms (Theorem 3.62.4 (1)), and under a bound (A) on the exponents it is $s'\lambda'^3\pi$, the echo identity (Theorem 3.62.4 (2)), so a third rise at the next $\lambda$-point needs $s'\pi = 0$ (Corollary 3.62.7); a term that cancels the echo breaks (A) and moves the rises (Proposition 3.62.9, computed). For $p = 5$ a breaker makes the first step of the next cycle drop the multiplicity under a hypothesis (NC) (Lemma 3.62.10 and Proposition 3.62.11), and the branches of $W_5$ end with two rises (Proposition 3.62.13, computed). The section applies the nine fixes of the referee check 118a. Sections 3.51 and 3.61 point to it in their open lists. A bound on the number of rises stays open.

## [0.8.4] - 2026-11-30

### Changed

- Volume 1, Corollary 5.2.9: the Lean line now names the proofs of universal catenarity over a field, over $\mathbb{Z}$ and over a complete local ring with a perfect residue field (tamnd/singularity-lean#434). The G-ring property stays a gap.

### Added

- Volume 0, Section 5.1 describes edition 0.8.4.
- Add Chapter 4 of Volume 9: Theorem 4.1.1 states that a valuation of rank one with residue field $k$ and value group $\mathbb{Z}^{n-1}$ on a function field of transcendence degree $n$ over an algebraically closed field of characteristic $p$ gives the property M and local uniformization; Sections 4.2 to 4.4 prove Theorem 4.4.4 on one Artin-Schreier defect step; Sections 4.5 and 4.6 move Theorem 4.4.4 to each henselian monomial base, build the chain of defect steps after a tame change of base (Propositions 4.5.12 and 4.5.14), descend by a grading with the characters of the Kummer group (Proposition 4.6.2), and end with the analytic bound and Theorem 3.52.13 (Proposition 4.6.4); Section 4.7 gives two worked examples, a test of the tame descent, a comparison with a preprint of Dutta and Ghosh, and the test bed $n = 3$, where the proof does not use the theorem of Cossart and Piltant. The proof depends on Theorem 3.47.2 in case (b) at level 0 with a bounded plateau. An outside expert has not read the proof, and the open problem is not solved.

## [0.8.3] - 2026-11-30

### Added

- Volume 0, Section 5.1 describes edition 0.8.3.
- Volume 9, Section 3.58: the step of transcendental type. If M holds for $E$ and $t$ is a limit of a pseudo Cauchy sequence in $E$ of transcendental type, then M holds for $E(t)$ (Theorem 3.58.7, the form for M of [KK09, Lemma 3.9]), with Kaplansky's lemma and a complete proof (Lemma 3.58.3), the equality of the condition over $E$ and over $E^h$ (Lemma 3.58.5), a Taylor bound (Lemma 3.58.6), a worked example with a monomial base and three polynomials (Proposition 3.58.9, Example 3.58.11), a step of algebraic type over a base with M (Proposition 3.58.12), the other order of that tower (Proposition 3.58.13) and a corollary on towers (Corollary 3.58.14). The step of algebraic type is not solved, rank more than one is not treated, and the open problem of local uniformization in characteristic $p$ in dimension 4 or more is not solved.
- Volume 9, Section 3.55 proves the complete case: a finite separable immediate extension of $k(x, t)$ with $t$ a limit of elements of $k(x)$ lies in the henselization of $k(x, t)$ and has M (a case of [KK09, Theorem 1.5]). It reduces a field of the Setting with a finitely generated value group to a finite separable immediate extension of a field $k(x, t)$, with $p$-bases from values (Lemma 3.55.4, in Lean), and it proves the complete case over a tame union of monomial fields with [Kuh10b, Proposition 2.8]. The case of a finite distance stays open.
- Volume 9, Section 2.9 is about the patching statement $\mathrm{Patch}_4$: the forms of local uniformization (Definition 2.9.1), compactness with a complete proof (Proposition 2.9.2), the patching theorems in dimension at most 3 of Zariski, Cutkosky, Piltant and Cossart-Piltant (Theorems 2.9.3 to 2.9.6), the steps of these proofs that use the dimension, two forms of $\mathrm{Patch}_4$ and the statement $\mathrm{E}_4$ on two models (Conjectures 2.9.7 to 2.9.9), the bookkeeping Propositions 2.9.10 and 2.9.11, and a worked example in dimension 2. It proves no new case of resolution or local uniformization.
- Volume 9, Section 2.8 makes the second decomposition of Section 2.7 exact along one valuation: the tower of steps $z^p = a$ from the theorem of Temkin (Theorem 2.8.3, Proposition 2.8.4), case R and case D with the defect over the henselization (Theorem 2.8.6, Lemma 2.8.7), the monomial form from a monomial log Jacobian ideal (Lemma 2.8.8, Propositions 2.8.9 and 2.8.10, Corollary 2.8.11), the statement MJ and its consequences (Propositions 2.8.13 and 2.8.14, Corollary 2.8.15), the relation to good rings (Propositions 2.8.17 and 2.8.18), and the open Problems 2.8.16 and 2.8.19. It proves no new case of local uniformization.
- Volume 9, Section 3.56 looks for a budget for the rises of Rule 61.9'. Proposition 3.56.1 shows that a rise starts only at $\delta \in \mathbb Z$ with $\delta \ge 2$, Proposition 3.56.2 finds the curve rises that are the last ones, and Proposition 3.56.3 shows that no step to the origin of a chart rises. Lemma 3.56.4 and Proposition 3.56.5 give the climb inequality $\omega(\xi) + \omega(\xi_2) < \frac52$ after a point rise from $\delta = 2$, under the hypotheses (H1) and (H2). Proposition 3.56.7 gives the bound $B\,\omega_1$ under Direction B, with $B = 60$ for $p = 3$, and Proposition 3.56.8 studies $\kappa = \delta - 1 - L_{\max}$. Propositions 3.56.9 to 3.56.11 test 23 candidates for a budget on eight germs [C], and Remark 3.56.12 shows that the inequalities from the slope data are sharp. The question of Remark 3.30.21 stays open.
- Volume 9, Section 3.57 proves that a valued function field in the completion of $k(x, t_1)$, with $t_1$ immediate over $k(x)$, is henselian rational and has M and local uniformization (Theorem 3.57.5, Corollary 3.57.6), with a perturbation lemma inside the completion (Lemma 3.57.4). The case that it adds is the case where $t_1$ has a finite distance to $k(x)$. A tower of two levels (Theorem 3.57.8) is treated without a condition in the complete case and under the open Hypothesis 3.57.7 in the case of a finite distance.
- Volume 9, Example 3.47.12 computes a chart of Theorem 3.47.2 in case (b) at level 0 with a bounded plateau, for $m = 2$ and $p = 2$, with a remark on odd $p$. It follows the proofs of Propositions 3.46.16 and 3.47.8 step by step, with a set $Z$ of three elements and a cone that needs a subdivision. The theorem of Knaf and Kuhlmann for the dense case does not cover this case of Theorem 3.47.2.

### Changed

- Volume 9, Lemma 3.46.13 names the right items of Theorem 3.46.4 for the inequality $\mu_n < \rho_i < \mu_{n+1}$ (items 4 and 7), and the status line of Theorem 3.47.2 and the sentence after it name the two cited inputs of case (a), [Ful93, Section 2.6] and [Har, Chapter I, Theorem 1.8A].
- Volume 1, Theorem 4.4.9: the Lean line now names the proof that a field of characteristic $p$ that is finitely generated over a perfect field has a Cohen ring (tamnd/singularity-lean#431). Other fields that are not perfect stay a gap.
- Volume 9, Sections 3.45 and 3.50: repairs after a line by line check of the two sections. The remark after Definition 3.45.4 now excludes the trivial valuation, the proof of Lemma 3.45.6 replaces $B$ by its image in $A$, and the proof of Lemma 3.45.11 shows that $F$ has rank one. In Section 3.50 the Setting now cites Volume 3, Corollary 1.3.5 for the extension of $\nu$, the sentence on the residue field of a dominated local ring now asks for $k \subseteq R$, the notation $E \subseteq F \subseteq E^h$ is defined for each valued function field, Step 4 of Proposition 3.50.5 names the two openness facts, Step 1 of Lemma 3.50.10 names the ring $A = k$, and the status lines of Lemma 3.50.8 and Proposition 3.50.12 list their cited input. No numbered statement changes.
- Volume 1, Proposition 5.2.6: the Lean line now names the proof for a complete Noetherian local ring with a perfect residue field, or with a residue field of characteristic $0$ (tamnd/singularity-lean#428). The case of a residue field that is not perfect stays a gap.
- Volume 1, Theorem 5.2.5 and Theorem 5.2.8: the Lean lines now name the proof that a regular ring is universally catenary (tamnd/singularity-lean#426), and the proofs that a Dedekind domain is universally catenary and that a field is excellent (tamnd/singularity-lean#427). The statement for a Cohen-Macaulay ring that is not regular, and the J-2 property of a Dedekind domain, stay gaps.

## [0.8.2] - 2026-11-30

### Added

- Volume 0, Section 5.1 describes edition 0.8.2.
- Volume 9, Section 3.53 proves a swap criterion for an Artin-Schreier defect step over the henselization of $k(x, t)$, with $t$ immediate over a monomial base and a finite distance $\lambda$. Lemmas 3.53.1 to 3.53.3 give the analytic bound and the Taylor values near $t$, Theorem 3.53.5 shows that the dominant index $J(h)$ is a power of $p$, Theorem 3.53.12 and Corollary 3.53.13 show that a representative with $\nu(g - A - Bt) > \nu(B) + \lambda$, or with $J(h) = 1$, gives the property M, a good ring and local uniformization, Corollary 3.53.14 treats the representatives of degree less than $p$, Remark 3.53.15 relates the section to Kuhlmann and Vlahu, and Problem 3.53.20 asks whether each defect step has a representative with $J(h) = 1$.
- Volume 9, Section 3.54 proves that a defect step $\wp(\theta) = A + Ct + Bt^p$ with coefficients in the henselization of $K = k(x_1, \dots, x_m)$ has a representative with $J = 1$, for every prime $p$. Lemma 3.54.1 and Lemma 3.54.2 treat the field $H = k((x^\Gamma))$ and pseudo Cauchy sequences, Proposition 3.54.3 gives a model in $H$, Lemma 3.54.7 gives the reduction modulo $\wp$ (a standard tool, Remark 3.54.8), Lemmas 3.54.10 and 3.54.11 relate accumulation points to the distance, and Corollary 3.54.12 gives tests for ramification. Theorems 3.54.13 and 3.54.15 treat the dominant top term and the tie, Corollary 3.54.17 gives M with Section 3.53, and Theorem 3.54.18 treats the Taylor form. Examples 3.54.20 to 3.54.22 compute supports, and Questions 3.54.23 to 3.54.26 are open. Lemma 3.54.4 is in Lean. Problem 3.50.20 stays open.
- Volume 9, Section 2.7 is a map of the open problem $\mathrm{Res}(p, 4)$ on the route of valuations: the local and the global layer (Definition 2.7.1), the invariants and the Abhyankar inequality (Proposition 2.7.3), the reductions with their sources (Theorems 2.7.4 to 2.7.7, Proposition 2.7.8), the cells of dimension 4 with the test beds of dimension 2 and 3 (Proposition 2.7.9), the open kernels K1, K2, K3 and the patching statement (Conjectures 2.7.10 to 2.7.13), and the second decomposition by steps $z^p = a$ (Theorems 2.7.15 and 2.7.16). It proves no new case of local uniformization.
- Volume 9, Section 2.10 is a record of the public status, on 30 November 2026, of the texts that claim a full proof of resolution of singularities in positive characteristic (Hironaka 2017, Hu 2022 to 2026, Tian 2026). Convention 2.10.1 says when the handbook calls a claimed proof an announcement, and Remark 2.10.2 lists known theorems on characteristic $p$ that a reader can test a claimed proof against. The section gives no judgment of the texts, and the handbook does not use them.

### Changed

- Volume 1, Theorem 5.2.5: the Lean line now names the theorems on maximal regular sequences and depth (tamnd/singularity-lean#424). The formula for a Cohen-Macaulay local ring stays a gap.
- Name the Lean proofs that a Dedekind domain whose field of fractions has characteristic $0$ is a G-ring and that a Dedekind domain is J-1 (Volume 1, Theorem 5.2.8, part 1). The proofs are in tamnd/singularity-lean#393 and tamnd/singularity-lean#423.
- Name the Lean proof of part 3 of Theorem 4.4.9 for a perfect residue field (Volume 1). The proof is in tamnd/singularity-lean#421.
- Name the Lean proof of the formal part of Theorem 5.2.5 (Volume 1): a Noetherian ring whose local rings satisfy the formula for height and dimension is catenary. The proof is in tamnd/singularity-lean#419.
- Name the Lean proof that the generic formal fibre of the ring of Nagata is $k((x))$ (Volume 1, Example 5.3.7). The proof is in tamnd/singularity-lean#418.
- Name the Lean proofs that a quotient and a localization of an excellent or quasi-excellent ring are excellent or quasi-excellent (Volume 1, Theorem 5.2.8, part 2). The proofs are in tamnd/singularity-lean#412.
- Name the Lean proof that a complete Noetherian local ring with a perfect residue field $\kappa$ is a quotient of $W(\kappa)[[X_1, \dots, X_n]]$ (Volume 1, Theorem 4.4.9, part 2). The proof is in tamnd/singularity-lean#411.
- Name the Lean proof that a quotient of a Noetherian G-ring is a G-ring (Volume 1, Theorem 5.1.7, part 1). The proof is in tamnd/singularity-lean#409.
- Name the Lean proof that the ring $D$ of Example 5.3.9 is a Noetherian local domain of dimension $1$ (Volume 1). The proof is in tamnd/singularity-lean#408.
- Name the Lean proofs that the completion of the ring of Nagata is $k[[x]]$ and that the ring of Nagata is not a G-ring (Volume 1, Example 5.3.7).
- Name the Lean proof of the uniqueness of the Cohen ring for a perfect field (Volume 1, Theorem 4.4.9).
- Volume 1, Proposition 6.2.5 has new Lean lines for the general case with a given separating transcendence basis and for the full proposition. The proofs are in tamnd/singularity-lean#401 and #403.
- Volume 1, Example 5.3.7, Proposition 5.3.8 and Example 5.3.9 have new Lean lines for the ring of Nagata. The proofs are in tamnd/singularity-lean#402.
- Volume 9, Section 3.51 points to Section 3.56 after Question 3.51.16.
- Volume 9, the introduction of Part 3 describes Section 3.56.

## [0.8.1] - 2026-11-29

### Added

- Volume 0, Section 5.1 describes edition 0.8.1.
- Volume 9, Section 3.52 proves that analytically bounded generators of a henselization can be perturbed. Definition 3.52.3 defines an analytically bounded system with the Hasse derivatives of Lemma 3.52.2, Lemmas 3.52.4 and 3.52.5 give the substitution in the completion, and Theorem 3.52.6 shows that a system $\zeta'$ with $\nu(\zeta'_i - \zeta_i) > C_i$ generates the same henselization. Lemmas 3.52.9 to 3.52.12 give bounds, Theorem 3.52.13 and Corollary 3.52.14 give a good ring in the Setting of Section 3.50, Remark 3.52.15 compares with the literature, and Problem 3.52.19 is an open test case. The determinant step is in Lean. The defect step stays open.

### Changed

- Volume 1, Section 3.3 (the blowup chart of $A_m$ and its type $A_{m-2}$), Proposition 5.3.8 (Steps 1 and 2, and the proposition in an abstract form), Example 5.3.9 (the last step), Theorem 4.4.9 (the Cohen ring of a perfect field, and the local homomorphism of part 2 for a perfect field) Proposition 5.1.6 (the full statement) and Theorem 5.1.7 (parts 1 and 3 in part) have new Lean lines. The proofs are in tamnd/singularity-lean#388, #389, #390, #393, #395, #396, #397, #398 and #399.

## [0.8.0] - 2026-11-29

### Added

- Volume 0, Section 5.1 describes edition 0.8.0.
- Volume 9, Section 3.50 proves that a good ring survives the ramified steps of prime degree. Definition 3.50.1 defines a good ring, Lemma 3.50.2 is the cone lemma for a general lattice, Lemma 3.50.3 is a count of dimensions for a chart, and Lemma 3.50.4 gives a basis of powers in a ramified step of prime degree. Proposition 3.50.5 and Lemma 3.50.6 show with Theorem 3.47.2 that a good ring exists if and only if M holds (Proposition 3.50.7). Lemma 3.50.8 treats a step inside the henselization, Lemma 3.50.9 is the Artin-Schreier chart, Lemma 3.50.10 and Corollary 3.50.11 treat the radical steps, Proposition 3.50.12 splits an Artin-Schreier step into the split, ramified and defect cases, Proposition 3.50.13 treats the ramified case, and Corollaries 3.50.14 and 3.50.15 give M and local uniformization for a tower of these steps. Examples 3.50.16 to 3.50.19 compute base fields and charts. The Artin-Schreier defect step (Problem 3.50.20) stays open.
- Volume 9, Section 3.51 studies many rises of the residual slope and the limits of the W cycle. Definitions 3.51.1 and 3.51.2 define the W cycle, its groups, pieces, breakers, threshold, gap and phase, and the hypotheses (H) and (C). Lemma 3.51.3 gives the map of the cycle on exponents, Example 3.51.4 follows the monomials of $W$ through one cycle, Proposition 3.51.5 proves the return of the square for every odd $p$, Theorem 3.51.6 bounds a rise after a rise under (H), Corollary 3.51.7 says which rises can be followed at once by a rise for $p = 3$, and Corollary 3.51.8 shows that the window of Lemma 3.40.8 has no integer at the next rise from a start of the cycle. Lemma 3.51.9 and Proposition 3.51.10 show that a rise to $\frac73$ needs a breaker prepared by a factor $\Theta^k$, Example 3.51.11 finds the groups of $\Theta^2$ in $V$, Lemma 3.51.12 shows that extra initial monomials block a rise, Theorem 3.51.13 gives the germ $V$ with two rises [C], and Proposition 3.51.14 explains why $V$ has no third rise. Proposition 3.51.15 collects the computations, Question 3.51.16 states a candidate for a quantity that the rises use up, and Remark 3.51.17 keeps Remark 3.30.21 open.

### Changed

- Volume 7, Section 4.4: Proposition 4.4.16 proves an $\omega$-constant loop of unbounded length for the germs $W_N$, with computed data at the $\lambda$-points [C], and Remark 4.4.17 says that the loop is a toric branch with boundary $\{0, 2\}$, finite by Theorem 4.5.21. The introduction, open items 2 and 3, a new Exercise 8 and the notes cite it, and open item 3 now says that the length of an $\omega$-constant run is not bounded in terms of $p$ and $\delta(\xi_0)$.
- Volume 7, Section 4.5: item 6 of the open list asks for a bound for $\ell$ in terms of the state, since the bounds of the proof depend on the state and the states $U_N$ of the loop of Proposition 4.4.16 have $\delta = \frac83$ and runs of every length $5N - 6$ with the boundary $\{0, 2\}$. The notes cite research notes 114 and 114a.
- Volume 9, the introduction of Part 3 describes Section 3.51.

## [0.7.1] - 2026-11-29

### Added

- Volume 0, Section 5.1 describes edition 0.7.1.
- Volume 9, Section 3.48 proves monomialization in transcendence degree at most three. Lemmas 3.48.1 and 3.48.2 are elementary facts on later states and on divisors of a monomial. Lemma 3.48.3 gives a state from the theorem of Cossart and Piltant, and Lemma 3.48.4 makes a finite set monomials from the embedded resolution of surfaces of Cossart, Jannsen and Saito. Lemma 3.48.5 is the lattice lemma of Volume 5 with a proof by unimodular subdivision, and Lemma 3.48.6 is the toric chart that orders monomials by divisibility. Theorem 3.48.7 gives the property M for each valued function field of transcendence degree at most 3 over each field, and Proposition 3.48.8 reduces M to the monomial form of one element. Examples 3.48.9 to 3.48.11 compute charts in rank one, in rank two and with a drop of dimension. M in characteristic $p$ and transcendence degree 4 stays open.
- Volume 9, Section 3.45 proves the completion principle. Definitions 3.45.1 to 3.45.4 define valued function fields of rank one, states, monomials, later states, the property M and dense subfields, and Lemmas 3.45.5 and 3.45.6 give their elementary properties. Lemmas 3.45.7 and 3.45.8 show that M goes up to a finite extension inside the henselization, Lemma 3.45.9 and Proposition 3.45.10 show that M goes up along a dense purely transcendental extension, and Lemma 3.45.11 is the Krasner step. Theorem 3.45.12 gives M and local uniformization for a valued function field of rank one that is dense and separably generated over a subfield with M. Example 3.45.13 computes the steps for one polynomial, Example 3.45.14 is the example of F. K. Schmidt, Remark 3.45.15 treats a defectless base, and Question 3.45.16, the dense purely inseparable case, is open.
- Volume 9, Section 3.46 studies the key polynomials of a valuation of rank one with residue field $k$ on a rational function field over a monomial base (Setting RF, Definition 3.46.1). Lemma 3.46.13 shows that the MacLane-Vaquié chain has no limit augmentation, Proposition 3.46.11 describes the elementary chain, Theorem 3.46.15 gives the three cases V, (a) and (b), and Proposition 3.46.16 gives the stability on the plateau.
- Volume 9, Section 3.47 proves local uniformization, in the form of the property M, for the fields of Setting RF (Theorem 3.47.2). Lemma 3.47.4 chooses a unimodular cone, Proposition 3.47.5 builds the toric chart, Propositions 3.47.7, 3.47.8 and 3.47.9 treat the cases (a), (b) and V, and Examples 3.47.10 and 3.47.11 compute two charts by hand.
- Volume 9, Section 3.49 reports an audit of the local Chapters III to IX of Cossart's thesis for $X(0) = \operatorname{Spec} k[[x_1, x_2, x_3]]$ with $k$ algebraically closed. Lemma 3.49.1 shows that each scheme of a modification is excellent, Lemma 3.49.2 shows that a $p$-basis of a local ring is a $p$-basis of its completion, and Corollary 3.49.3 proves that the ideals and the strata of the thesis commute with completion (IV.C.5.0). Lemma 3.49.4 shows that a formal curve in $\operatorname{Sing}_\nu$ at a thin point is a branch of an algebraic curve and gives a criterion for transversality, and Proposition 3.49.5 proves with the $\delta$ invariant that this curve is regular, transverse and equal to the formal curve after finitely many blowups (R1*), and at the point itself when the near point is unique (R1); a table lists the uses in the thesis. A table gives the plan of Chapters III to IX by the cases of $\kappa$, and Remark 3.49.6 summarizes the audit with a table of the steps that need a repair. Proposition 3.49.7 shows that the "critère Jacobien" of VI.B.2(ii) misses a family of forms for $p$ odd and $\nu \equiv 1 \pmod p$, that (ii) fails for some of them, and that B.2(iv) still holds. Proposition 3.49.8 adds the derivation that VI.E.2.8.3 omits, and Proposition 3.49.9 reads the test of VI.G.3.1 in the completions. Remark 3.49.10 states the three open points (a), (b), (c) and the step IX.A.1 (1), which is not checked, and Remark 3.49.11 states what the audit gives. The audit is not a line by line proof, and the case $0 < r < \infty$ is not audited.

### Changed

- Volume 9, Section 3.45: Definition 3.45.4 and parts 1 to 3 of Lemma 3.45.5 now have Lean lines. They name the declarations of the module `Singularity.Valuation.DenseSubfield`. Part 4 of the lemma is not in Lean.
- The edition pins the map commit 8491af0, which adds the node SG000000CY of Volume 1, Section 3.3.
- Volume 9, Section 3.41: the introduction, the motivation, the text after Theorem 3.41.4, the table of Proposition 3.41.5 and the paragraph after it, the consequence for Section 3.33, (O1), the status and the notes on [Cos87] and [Kunz69] cite Section 3.49 and name the open points (a), (b), (c) and IX.A.1 (1). The labels III.B.4.1, III.C.4 and III.C.4.2 are corrected to IV.B.4.1, IV.C.4 and IV.C.4.2, and the row on II.C.4.1 and II.C.4.4 states them precisely. (O3) does not change.
- Volume 9, Section 3.36: the status of Theorem 3.36.3, the remark on the generality, open item 2 and the status cite Section 3.49 and name its open points.
- Volume 9, Section 2.5: the status of the problem of the thesis, the track FP, the open list, the FP row, the notes and the diagram cite Section 3.49.
- Volume 9, the introduction of Part 3 describes Section 3.49, and the paragraphs on Sections 3.36 and 3.41 cite it.

## [0.7.0] - 2026-11-29

### Added

- Volume 0, Section 5.1 describes edition 0.7.0.
- Volume 9, Section 3.43 finds the open core of local uniformization in transcendence degree 4. Lemma 3.43.4 gives local uniformization of a valuation with a transcendental residue field from the lower transcendence degrees, Lemma 3.43.5 is a gluing lemma for local blowups, Proposition 3.43.8 treats rank at least 2, and Theorem 3.43.9 reduces local uniformization in each transcendence degree to rank one with an algebraic residue field. Lemma 3.43.3 writes the affine form of [CP19, Theorem 1.1]. Corollary 3.43.10 gives local uniformization of each valuation of rank at least 2 in transcendence degree 4, and Corollary 3.43.12 proves Conjecture 3.23.8. The case of rank one stays open.
- Volume 5, Section 4.10 treats the purely inseparable step $z^p = f$ of degree $p$ over a field $F_0 \subseteq K_0(y)^h$ in the setting of Section 4.5, when the distance $\Lambda$ of $y$ from $K$ is finite. Lemma 4.10.5 and Lemma 4.10.6 show that the convergent series on small discs around $y$ form a henselian field $A$, Proposition 4.10.9 shows that $A$ contains $K_0(y)^h$, Lemmas 4.10.13 to 4.10.15 and Theorem 4.10.16 prove the stability, the dominant index and the cone theorem for the elements of $A$, Theorem 4.10.18 shows that the normalization $z' = z - \pi_c(f)$ at a center near $y$ makes the linear term dominant, and Theorem 4.10.20 shows that $F \subseteq K_0(z')^h$ with $z'$ in the henselization of $F$. Examples 4.10.21 and 4.10.22 and Remark 4.10.23 show the objects and the role of the hypotheses.
- Volume 9, Section 3.44 shows that Conjecture 3.34.12 is false. Lemma 3.44.1 is an elementary proof of the vertex criterion for a monomial weight, and Corollary 3.44.2 compares two prepared coordinates. Definition 3.44.3 defines the shadow of a point step, Proposition 3.44.4 shows that the shadow slope bounds the new slope and equals a slope of the restriction to a plane, and Corollary 3.44.5 shows that every rise passes the shadow test. Theorem 3.44.6 gives a germ for $p = 3$ over $\mathbb F_3$ with a branch of Rule 61.9' through rational points with two $(1,1,1)$ rises, proved by hand, and Propositions 3.44.7 and 3.44.8 show that the branch and the rises do not depend on the free coordinates or on the prepared coordinate. Remark 3.44.9 treats the second root point. Proposition 3.44.10 shows that a rise uses up the shadow on its own plane and that the climb back restores it on a new plane, Proposition 3.44.11 explains the gap $0$ in Example 3.34.10, and Remark 3.44.12 explains what the new monomial does. Proposition 3.44.14 reports the computations. The question of Remark 3.30.21 on a bound for the number of rises stays open.

### Changed

- Volume 9, Section 3.23: a paragraph after Conjecture 3.23.8, open item 1 and the status say that the conjecture is true, and cite Section 3.43.
- Volume 9, Section 3.35: the remark after Theorem 3.35.2, Table 1, the paragraph after the table, the reference [Tem23] and the list of what the report does not prove cite Section 3.43; the rows of rank 2 or 3 are covered, and the open rows are of rank one.
- Volume 9, Section 2.5: item 1 of the track VD, the open list and the VD row cite Section 3.43.
- Volume 9, the introduction of Part 3 describes Section 3.43, and the paragraphs on Sections 3.23 and 3.35 cite it.
- Volume 9, Section 3.34: the introduction, the text after Conjecture 3.34.12, Remark 3.34.13, open item 1 and the status cite Section 3.44. The statement of the conjecture, Proposition 3.34.8 and Examples 3.34.9 and 3.34.10 do not change.
- Volume 9, Section 3.30: Remark 3.30.21, open item 1 and the status cite Section 3.44.
- Volume 9, Section 3.38: the introduction, Remark 3.38.12, open item 1 and the status cite Section 3.44.
- Volume 9, Section 3.40: the introduction, the motivation, the text after Proposition 3.40.14, Remark 3.40.15, open item 1 and the status cite Section 3.44.
- Volume 9, Section 3.42: the introduction, the end of Remark 3.42.10, the text after Proposition 3.42.11, Remark 3.42.12, open item 1 and the status cite Section 3.44.
- Volume 9, Section 2.5: the open list of the track M2, the M2 row and the notes cite Section 3.44.
- Volume 9, the introduction of Part 3 describes Section 3.44, and the paragraphs on Sections 3.34, 3.38, 3.40 and 3.42 no longer say that Conjecture 3.34.12 is open.

## [0.6.1] - 2026-11-29

### Added

- Volume 0, Section 5.1 describes edition 0.6.1.
- Volume 9, Section 2.6 is a survey of the literature on henselian rationality and on valuations with transcendence defect one. It gives the exact statements of Kuhlmann, Knaf-Kuhlmann, Temkin and Cutkosky-Kuhlmann-Rzepka that apply to the setting of Volume 5, Section 4.5, shows where the Artin-Schreier step of Kuhlmann uses a separably tame base, quotes the open problems (HR) and (LU) of Kuhlmann, states the purely inseparable descent as Problem 2.6.21, reads the counterexample of Kuhlmann of 2001, and ends with a list of what is known and what is open. It proves no new theorem. The introduction of Part 2 describes Section 2.6.
- Volume 5, Section 4.9 treats the Artin-Schreier step $\theta^p - \theta = f(x)$ over the roots of the base, the field $K_A = K(u_1^{1/q}, \dots, u_m^{1/q})$. Lemma 4.9.1 shows that $K_A$ is again a field of the setting of Section 4.5 and that the extension stays immediate over it, Lemma 4.9.2 gives the reduced form of $f$ at a center, with only exponents prime to $p$, Lemma 4.9.4 proves the identity $\Psi_1^{[q(n - 1)]} = n\Psi_n$ of the invariants, and Theorem 4.9.8 shows that the linear term of the reduced form is dominant at the level $L_1 = \Lambda + \frac{1}{q}\nu(\Psi_1(x))$, which gives a henselian generator over $K_A$ for each polynomial $f$. Examples 4.9.3 and 4.9.9 compute the reduced form and the levels. The section does not treat the descent from $K_A$ to $K$.
- Volume 9, Section 3.42 asks what the slope data $(\delta, \mu, \omega, E)$ prove about a second rise of the residual slope. Lemma 3.42.1 reads the multiplicity from $\delta$, and Lemma 3.42.2 is a lemma on cones. Lemma 3.42.3 computes a divisorial step exactly, with $\omega' = \omega - \mu_k$ at a free index, so a divisorial step never raises $\omega$. Theorem 3.42.4 shows that $\delta = 1$ is a trap at rational points, and Lemma 3.42.5 gives a trap criterion. Proposition 3.42.6 shows that the face at a point rise contains the exceptional variable, so an integer $\delta'$ after a rise satisfies $\delta' \le 2\delta - 2$. Corollary 3.42.7 shows that a point rise with $\delta' \le \delta$ is the last one, and Corollary 3.42.8 gives the shape of a branch with two rises. Example 3.42.9 computes the climb back in Example 3.34.10, three steps after the rise, to the slope data of the point of the rise, and Remark 3.42.10 explains why the slope data stop there. Proposition 3.42.11 reports the computations. The conjecture stays open.

### Changed

- Volume 9, Section 3.34: the sentence after Example 3.34.10, Remark 3.34.13, the text after Conjecture 3.34.12, open item 1 and the status cite Section 3.42.
- Volume 9, Section 3.40: open items 3 and 6 and the status cite Section 3.42.
- Volume 9, Section 2.5: the open list of the track M2, the M2 row and the notes cite Section 3.42.
- Volume 9, the introduction of Part 3 describes Section 3.42.

## [0.6.0] - 2026-11-29

### Added

- Volume 0, Section 5.1 describes edition 0.6.0.
- Volume 9, Section 3.39 treats Cossart's Problème I.B in dimension 4. Lemma 3.39.2 identifies the ideal of the thesis at a closed point in each dimension, with the local branches of a boundary with normal crossings. Proposition 3.39.5 shows that (D) is equivalent to the valuative form of the problem with a free boundary, Theorem 3.39.6 shows that each global form of the problem in dimension 4 gives (D) in dimension 4, and Corollary 3.39.7 gives $\mathrm{PILU}_4$ from it. Remark 3.39.8 gives the implications between the forms, and the form with the boundary of a modification is open. Proposition 3.39.10 identifies the cover of (D) with Posva's ring of invariants of a foliation. Lemma 3.39.12 puts the near points into the directrix at rational points in each dimension, and Proposition 3.39.14 shows that a permissible surface center in dimension 4 has at most one near point over each closed point. Examples 3.39.16 to 3.39.20 show that I.F.1 read literally, I.F.2, II.C.2.1, the first step of II.C.2.2 and II.B or C.0.1 of the thesis fail in dimension 4, Remark 3.39.22 lists what the termination in dimension 4 needs, and Proposition 3.39.23 reports the checks by computation.
- Volume 9, Section 3.40 works toward Conjecture 3.34.12 on the rises of the residual slope. Lemma 3.40.1 gives the order of a lift of a solving translation, and Proposition 3.40.2 bounds the new residual slope by the face of the polyhedron. Theorem 3.40.3 and Proposition 3.40.5 show that a point or curve step with lifts of order larger than $\delta$ does not raise $\omega$, so a rise at a rational point needs $\delta \in \mathbb Z$ and a lift of order exactly $\delta$ (Theorem 3.40.6, Corollary 3.40.7). Lemma 3.40.8 gives the window for the new slope. Example 3.40.10 is a rise with $\delta' = 2$, computed by hand, so a rise need not make $\delta$ a fraction. Lemma 3.40.12 and Proposition 3.40.13 treat two point steps in one chart, and Proposition 3.40.14 reports the computations. The conjecture stays open.
- Volume 9, Section 3.41 treats the formal case of the statement (D) in dimension 3, for $k[[x_1, x_2, x_3]]$. Definition 3.41.1 is the hypothesis I.A.1 of Cossart's thesis, and Lemmas 3.41.2 and 3.41.3 show that $\operatorname{Spec} k[[x_1, x_2, x_3]]$ and its modifications satisfy it when $[k : k^p]$ is finite, with horizontal curves that have finitely many closed points (Example 3.41.3a). Theorem 3.41.4 is the theorem of the thesis for these schemes, cited in the generality of I.A.1, in which the thesis states its local Chapters III to IX; these chapters are not checked. Proposition 3.41.5 checks the global steps of Chapters I and II, and Corollary 3.41.7 gives the formal (D) over an algebraically closed field. Proposition 3.41.8 proves the formal case from the case of varieties for $f \in \operatorname{Aut}(R) \cdot R^h + R^p$, Proposition 3.41.9 covers a finite Milnor number with the finite determinacy theorem of Boubakri, Greuel and Markwig (2012), and Example 3.41.10 is a series in the class whose singular locus is not algebraic. Proposition 3.41.12 reduces a perfect field to its algebraic closure by Galois descent, given II.C.5.5 of the thesis, and Proposition 3.41.13 and Example 3.41.14 treat imperfect fields. The formal case outside the class, without the thesis in its full generality, is open.

### Changed

- Volume 9, Section 2.5: the status of Conjecture 2.5.3, the remark on the end case, the track FP, the open list, the FP row, the diagram, the critical path and the notes cite Section 3.39.
- Volume 9, the introduction of Part 3 describes Section 3.39.
- Volume 9, Section 3.36: the introduction, the text on the generality of the thesis, open item 1 and fix (10) of the status cite Section 3.41.
- Volume 9, Section 2.5: the status of Conjecture 2.5.3, the remark on the end case, the track FP, the open list, the FP row, the diagram, the critical path and the notes cite Section 3.41.
- Volume 9, the introduction of Part 3 describes Section 3.41, and the paragraph on Section 3.36 cites it.
- Volume 9, Section 3.34: Remark 3.34.13, the text after Conjecture 3.34.12 and the status cite Section 3.40.
- Volume 9, Section 2.5: the open list of the track M2, the M2 row and the notes cite Section 3.40.
- Volume 9, the introduction of Part 3 describes Section 3.40.

### Fixed

- Volume 1, Section 4.4 cites EGA IV as the key EGA4 of the map, so the check finds the source.

## [0.5.1] - 2026-11-29

### Added

- Volume 0, Section 5.1 describes edition 0.5.1.
- Volume 9, Section 3.35 is a report on the open case with defect number one (tamnd/singularity-handbook#363). Definition 3.35.1 defines the defect number $n - r - d$, and Theorem 3.35.2 collects the known cases. Proposition 3.35.3 proves local uniformization for the value group $\mathbb{Z}$ with residue field $k$, Lemma 3.35.4 gives the Abhyankar base of Volume 5, Section 4.5, for a valuation of rank one with $r = n - 1$, $d = 0$ and a finitely generated value group, and Proposition 3.35.5 reduces local uniformization of a class of valuations that is closed under restriction to weak log monomialization along that class. A table sorts the valuations of transcendence degree 4, and it cites Volume 5, Sections 4.5 to 4.8, for the parts of the first open row that the book covers. Problem 3.35.6 (Problem W) and Conjectures 3.35.7 and 3.35.11 are open, and the section gives their evidence, test data and counterexamples, a list for an outside expert, and a list of what it does not prove. The introduction of Part 3 describes Section 3.35.
- Volume 9, Section 3.36 treats the statement (D) in dimension 3. Theorem 3.36.3 is the main theorem of Cossart's thesis (Thèses d'Orsay 203, 1987), read in the thesis and cited, with its proof not checked. Lemma 3.36.4 shows that the ideal of the thesis is the log-Jacobian ideal at closed points, and Lemma 3.36.5 gives the center of a valuation of any rank. Theorem 3.36.6 proves (D) for each instance of dimension 3, given Theorem 3.36.3, with no condition on the multiplicity (Examples 3.36.8 and 3.36.9). Corollary 3.36.10 proves Proposition 3.33.9 without its hypotheses, with the boundary $E' \cup \operatorname{supp} \alpha$ in case (2). Lemma 3.36.11 (point blowups keep the residual ideal $(1)$), Example 3.36.12 (a curve center breaks it, and (D) fails on the new model) and Remark 3.36.13 give the obstruction to the foliation route of note 104. Proposition 3.36.14 reports the computations. The formal version over $k[[x_1, x_2, x_3]]$ is open.
- Volume 9, Section 3.37 proves the statement (T) for surface valuations. Lemma 3.37.2 shows that the center of a valuation of rank one leaves every curve, also the exceptional ones, and Example 3.37.3 shows that this fails in rank 2. Lemmas 3.37.4 to 3.37.11 write the residual ideal of $\Theta$ as the singular ideal of the foliation $\ker dG$ for the boundary, and Proposition 3.37.13 makes it $(1)$ after a regular or multiplicative center. Theorem 3.37.14, Proposition 3.37.15 and Lemma 3.37.16 are the normal form theorem of Giraud (Bull. Soc. Math. France 111 (1983), 109 to 124) and its steps. Counterexample 3.37.17 ($p = 5$, $f = x^4 y^4 + x^5 y$) shows that formulas (6) and (7) of Giraud's 2.6 are false, Lemma 3.37.18 gives a corrected proof of the step that uses them, and Proposition 3.37.19 gives the well founded order for Giraud's Theorem 2.4. Theorem 3.37.21 proves (T) for each valuation of rank one, and Corollary 3.37.22, with Theorem 3.33.15(3) for rank 2, solves Problem 3.33.14 and gives (D) under (H2). Proposition 3.37.23 reports the computations.
- Volume 9, Section 3.38 shows that a rise of the residual slope needs a boundary component. Lemma 3.38.1 transforms a coordinate under the blowup, and Lemma 3.38.2 lifts each solving translation at the new point to a translation at the old point that lowers no slope. Proposition 3.38.3 bounds the slope at the new point by $2\delta - 1 - \mu_j$, and Theorem 3.38.4 proves $\omega' \le \omega + \sum_{k \in K \cap E} \mu_k - [j \notin E]\, \mu_j$ for the point, the $\omega$-constant curves and the divisorial steps, at rational points. Corollary 3.38.5 gives that a rise needs $K \cap E \ne \emptyset$ and that $\omega$ never goes up at a chart origin. Example 3.38.8 shows that the bound is sharp, Example 3.38.9 shows that the $\omega$-constant condition is needed, Remark 3.38.10 sketches the case of points that are not rational, Proposition 3.38.11 reports the checks by computation, and Remark 3.38.12 explains why Conjecture 3.34.12 stays open.

### Changed

- Volume 5, Section 4.6: Lemma 4.6.5 and Theorem 4.6.6 name the Lean statements for the case of constant type and for part 2 of the dichotomy (`Singularity.exists_valuation_eval_eq`, `Singularity.range_eq_of_not_exists`, `Singularity.exists_valuation_sub_lt_one_of_not_exists`), and the last part of the section says that only the claim $e(L/K) = p$ is not in Lean.
- Volume 9, Section 3.31: the text on dimension 3 and the multiplicity, the status of Problem 3.31.21 and fix (8) of the status cite Section 3.36, and the claim that Cossart's theorem works only on the locus of multiplicity $p$ is corrected.
- Volume 9, Section 3.33: the proof of Proposition 3.33.9(2) enlarges the boundary to $E' \cup \operatorname{supp} \alpha$, and the text after it, the text on the implicit locus, the consequences of a counterexample, open item 4 and the status cite Section 3.36.
- Volume 9, Section 3.35: the remark on dimension 3 after Problem 3.35.6 and the reference to Cossart's theorem cite Section 3.36, and the claim that the theorem works only on the locus of multiplicity $p$ is corrected.
- Volume 9, Section 2.5: the status of Conjecture 2.5.3, the remark on the end case, the route table, the track FP, the open list, the FP row, the diagram, the critical path and the notes cite Section 3.36.
- Volume 9, the introduction of Part 3 describes Section 3.36.
- Volume 9, Section 3.33: the introduction, the motivation, the status of Problem 3.33.14, the text after Theorem 3.33.15, the section on surfaces, the consequences of a counterexample, open item 1 and the status cite Section 3.37, and Problem 3.33.14 is solved.
- Volume 9, Section 3.31: the status of Problem 3.31.21 and open item 1 cite Section 3.37.
- Volume 9, Section 3.36: the text before Example 3.36.12 on the route of note 104 in dimension 2 cites Section 3.37.
- Volume 9, Section 2.5: the remark on the end case, the route table, the track FP, the open list, the FP row, the diagram, the critical path and the notes cite Section 3.37, and (D) holds under (H2).
- Volume 9, the introduction of Part 3 describes Section 3.37, and the paragraph on Section 3.33 says that Section 3.37 proves (T).
- Volume 9, Section 3.34: Remark 3.34.13, the text after Conjecture 3.34.12, open item 2 and the status cite Section 3.38. Open item 2 is settled.
- Volume 9, Section 2.5: the open list of the track M2, the M2 row and the notes cite Section 3.38.
- Volume 9, the introduction of Part 3 describes Section 3.38.
- Volume 9, Section 3.37 lists the paper of Giraud (1983) in its sources, and EDITION pins the map commit 466d610.

## [0.5.0] - 2026-11-29

### Added

- Volume 0, Section 5.1 describes edition 0.5.0.
- Volume 5, Section 4.8 treats the full normalization for the purely inseparable step $z^p = f(x)$ over an Abhyankar base of rank one. Lemma 4.8.2 gives the coefficients of the normalization $N_cf = f - R_c^p$ at a center $c$, Theorem 4.8.3 shows that one change $z' = z - R_c(x)$ at a center near $x$ makes the linear term dominant for each polynomial $f$ with $f' \ne 0$, and Theorem 4.8.6 gives henselian rationality and local uniformization for each purely inseparable step of degree $p$ over $K_0(x)$. Examples 4.8.9 to 4.8.12 show that the center matters. The section does not treat a tower of steps or the separable step for a general $f$.
- Volume 9, Section 3.34 continues the rises of the residual slope of Section 3.30. Proposition 3.34.2 gives the complete trees of Theorems 4.4.7 and 4.4.8 of Volume 7 for $p = 3, 5$, and Proposition 3.34.3 searches the 1200 germs of Proposition 3.30.20 again: 1090 trees are complete, and no branch has two rises. Lemmas 3.34.5 to 3.34.7 control a rise at a point blowup, Proposition 3.34.8 gives the two obstructions to a second rise after Theorem 4.4.8, Examples 3.34.9 and 3.34.10 are germs built by hand, and Conjecture 3.34.12 (at most one rise on a branch) is open.

### Changed

- Volume 9, Section 3.30: Proposition 3.30.20(3) no longer says that 524 of the 1200 trees are incomplete. The figure counted cut calls of the search, not germs (Remark 3.34.4). The text after Lemma 3.30.18 and after Proposition 3.30.19, Remark 3.30.21, open item 1 and the status cite Section 3.34.
- Volume 9, Section 2.5: the open list of the track M2, the M2 row and the notes cite Section 3.34.
- Volume 9, the introduction of Part 3 describes Section 3.34.

## [0.4.88] - 2026-11-29

### Added

- Volume 0, Section 5.1 describes edition 0.4.88.
- Volume 5, Section 4.6 treats the defect and the approximation by $p$-th powers over a field with a valuation of rank one and a perfect residue field. Lemma 4.6.3 is the improvement lemma, Lemma 4.6.4 computes the residue field and the ramification index of $K(f^{1/p})/K$, and Lemma 4.6.5 is the lemma of Kaplansky on the values of a polynomial of degree less than $p$ along a pseudo Cauchy sequence. Theorem 4.6.6 proves the dichotomy: if $\sup_h v(f - h^p)$ is a maximum, the step is ramified of index $p$, and if not, the step is immediate. Corollary 4.6.7 gives the defect $p$ over a henselian field. Examples 4.6.8 to 4.6.10 treat an example of the type of F. K. Schmidt, two cases with a maximum, and the perfect hull of $k((t))$ with the value group $\mathbb{Z}[1/p]$, where an Artin-Schreier extension is immediate and each extension of degree $p$ is immediate. The section lists what it does not prove. The introduction of Chapter 4 and Sections 4.2 and 4.3 cite Section 4.6.
- Volume 5, Section 4.5 treats the step of degree $p$ over an Abhyankar base of rank one. Lemma 4.5.13 (the cone lemma) and Theorem 4.5.14 (the cone theorem) show that a dominant index $p^a$ with $a \ge 1$ has a leading term that is a $p$-th power. Theorem 4.5.16 proves that an immediate extension $K_0(x, z)$ with $z^p = g(x^p) + Gx + b$ is henselian rational over the base and that the valuation has local uniformization, and Corollary 4.5.17 gives the case of additive polynomials. Examples 4.5.18 and 4.5.19 and a list of what the section does not prove are included. Volume 5, the introduction of Chapter 4 and Section 4.2 cite Section 4.5.
- Volume 5, Section 4.7 treats the Artin-Schreier step $\theta^p - \theta = f(x)$ over an Abhyankar base of rank one. Proposition 4.7.6 gives the orbit condition for $\wp(\theta)$ near an element of the base, Theorem 4.7.11 is the cone theorem for $M_* \le 0$, and Theorem 4.7.17 proves henselian rationality and local uniformization for the class of equations whose degrees have one nonzero digit in base $p$. Examples 4.7.20 to 4.7.24 and a list of what the section does not prove are included. Volume 5, the introduction of Chapter 4 and Section 4.2 cite Section 4.7.
- Volume 5, Chapter 4, Theorem 4.4.16 has a Lean line for Case 2 of the proof: `Singularity.exists_first_integral_of_derivLogJacobian_eq_span_transversal` and `Singularity.exists_origin_first_integral_of_derivLogJacobian_eq_span_transversal`. The statement $f \in E^p(t)$ is not in Lean yet.
- Volume 5, Sections 4.4 and 4.5 have new Lean lines. In Section 4.4: the converse of the log Jacobian criterion for the local ring of affine space at the origin (`Singularity.isFoliatedMonomial_origin_of_derivLogJacobian_eq_span`), the chart laws of the transformation of the log Jacobian ideal, and the example where the ideal does not stay principal. In Section 4.5: fact (V) of Lemma 4.5.2 in a general form, the Taylor lemmas of Lemma 4.5.9, the statement that the dominant index is a power of $p$ (Lemmas 4.5.10 and 4.5.11) with the choice of the center as a hypothesis. The cone theorem (Theorem 4.5.14) is not in Lean.
- Volume 9, Section 3.33 treats the statement (D) for the value groups other than $\mathbb{Z}$. Theorem 3.33.4 proves (D) in rank one and each rational rank for valuations that are formally monomial on some model, with Lemmas 3.33.1 and 3.33.2. Lemmas 3.33.6 and 3.33.7 show where the proof stops in rank at least 2, and Problem 3.33.8 (block refinement) is open. Proposition 3.33.9 reduces rank 2 with a divisorial coarsening to dimension 3. For the value group $\mathbb{Z}[1/p]$, Proposition 3.33.10 shows that no model is formally monomial, Proposition 3.33.11 that each instance has defect, and Example 3.33.12 gives an explicit base valuation. Theorem 3.33.15 proves (D) for an implicit surface in three cases and reduces the rest to the statement (T) of Problem 3.33.14, which is open, with a survey of why the results on surfaces do not give it. Proposition 3.33.17 reports the computations, with the chart rule B and Lemma 3.33.18, and Problem 3.33.19 asks whether rule B always stops.

### Changed

- Volume 9, Section 3.31: the status of Problem 3.31.21, open items 1 and 5 and the remark after the computations cite Section 3.33.
- Volume 9, Section 2.5: the remark on the end case, the route table, the track FP, the open list, the FP row, the diagram, the critical path and the notes cite Section 3.33.
- Volume 9, the introduction of Part 3 describes Section 3.33.

## [0.4.87] - 2026-11-29

### Added

- Volume 0, Section 5.1 describes edition 0.4.87.
- Volume 9, Section 3.32 reviews the track FO against the preprint [MN26] of Martínez-Núnez. Theorem 3.32.1 states its main result without equivariance, and the section lists the steps of its proof, with the input in dimension 3 on the base. Lemma 3.32.2 and Corollary 3.32.3 give a resolution of each 4-fold with a nontrivial torus action, and Example 3.32.4 gives 4-folds with no torus action. Lemma 3.32.5 shows that a torus action passes to the quotient by an invariant $p$-closed foliation, so Proposition 3.32.6 gives $\mathrm{FQ}_4$ for torus-invariant foliations, and Corollary 3.32.7 solves Problem 4.10 of note 04 in its quotient form. Proposition 3.32.8 gives $\mathrm{PIRes}_4$ for semi-invariant functions, Corollaries 3.32.9 and 3.32.10 treat hypersurfaces whose exponents lie in a hyperplane, Proposition 3.32.12 gives a projective resolution of affine 4-folds with a torus of dimension at least 2, and Proposition 3.32.13 treats reductive groups and finite quotients. Problems 3.32.14 to 3.32.18 are open.

### Changed

- Volume 9, Section 2.5: the known cases, the track FO, the FO row of the route table, the diagram of route A and the notes cite Section 3.32. The FO row no longer lists [MN26] as a proof of Conjecture 2.5.10, and Problem 4.10 of note 04 is open only in its foliation form.
- Volume 9, Section 3.22: the text after Corollary 3.22.11 and after Conjecture 3.22.16, item 5 of the open list, the status and the notes separate the quotient form, now solved by Corollary 3.32.7, from the foliation form.
- Volume 9, Section 3.29: the item on [MN26], open item 8 and the reference cite Section 3.32.
- Volume 9, Section 2.4: the paragraph on [MN26] gives its input in dimension 3 and the form of its resolution.
- Volume 9: the name of the author of [MN26] is spelled Martínez-Núnez, as on the arXiv listing.
- Volume 9, the introduction of Part 3 describes Section 3.32.

## [0.4.86] - 2026-11-28

### Added

- Volume 0, Section 5.1 describes edition 0.4.86.
- Volume 9, Section 3.31 works on the statement (D) of Problem 3.29.23. Lemma 3.31.1 gives a $p$-basis of a model, and Theorem 3.31.2 shows that (D) holds on a model if and only if the log-Jacobian ideal $\Theta_{x,E}(a)$ is a principal monomial ideal with support in the boundary $E$. Corollary 3.31.5 shows that (D) is the end case $\rho = 0$ of Volume 7, Section 3.5, for a boundary chosen on the model, and Corollary 3.31.6 shows that the approximation of $b$ does not change the test on a fixed model. Examples 3.31.3 and 3.31.4 show that the residue field must be perfect and that a free parameter is necessary. Proposition 3.31.7 and Problem 3.31.8 treat a change of the equation, Lemma 3.31.9 gives the transformation law, and Proposition 3.31.11 computes the determinant of the log-Jacobian matrix, which is the ordinary Jacobian determinant up to monomials. Definition 3.31.13, Lemma 3.31.14, Proposition 3.31.15 and Remark 3.31.16 show what a log form of $\mathrm{ELU}_3$ gives. Proposition 3.31.18 gives (D) when $A[b]$ is regular, and Proposition 3.31.19 proves (D) when the valuation is discrete of rank one on $L$, with or without defect. Proposition 3.31.20 reports the computations of notes 97 and 99, and Problem 3.31.21 states (D) for the value groups other than $\mathbb{Z}$.

### Changed

- Volume 9, Sections 3.24 and 3.29 name the Lean statements of `Fund_4`, `PILU_4`, `Princ_4^w`, `Emb_3` and Theorems 3.24.4, 3.24.5, 3.29.11 and 3.29.12, from tamnd/singularity-lean#320. The line `singularity` of `EDITION` is the map commit 69d555b, which has these names in records/lean.json.
- Volume 9, Section 3.29: Problem 3.29.23 and its status, the case of defect $d = p$, item 5 of the open list and the status cite Section 3.31.
- Volume 9, Section 2.5: a remark after Conjecture 2.5.3 connects the end case with (D), route V and the route table cite Section 3.31, the track FP covers Sections 3.24 to 3.31 and notes 97 and 99, and the FP row, the diagram and the critical path mark (D) as open only for the value groups other than $\mathbb{Z}$.
- Volume 9, the introduction of Part 3 describes Section 3.31.
- Volume 7, Section 3.5: the text on the questions that remain cites Volume 9, Section 3.31.

## [0.4.85] - 2026-11-28

### Added

- Volume 0, Section 5.1 describes edition 0.4.85.
- Volume 9, Section 3.30 proves a lower bound for the number of pivots in toric relative strong factorization. Theorem 3.30.9 shows that a directly reachable cone around a star center with its sum in $\sigma_n$ meets $\sigma_n$ in a set of extent at most $\frac{2n}{n-1}$. Theorem 3.30.10 shows that $\sigma_n$ fails the refined condition $(\mathrm{N}_k^{\rm ref})$ for $n \ge 4k + 2$, Corollary 3.30.11 gives at least $\frac{n-1}4$ rays in every pivot set of every certificate of $\sigma_n$, and Corollary 3.30.12 shows that $\mathrm{C}(k)$ is false for every $k$. Proposition 3.30.13 gives at least $\frac{k+1}4$ pivots for $F_k$. Proposition 3.30.3 proves Proposition 3.28.17 again in the form of the refined condition. The second part shows that the quantity $h$ of Volume 7, Section 4.5, is not defined at the rises of Volume 7, Theorems 4.4.7 and 4.4.8 (Proposition 3.30.17), proves a congruence for the leading monomial at a rise (Lemma 3.30.18), reports the computed trees and searches for rises at a $(1,1,1)$ vertex (Propositions 3.30.19 and 3.30.20), and states the open question on the number of rises (Remark 3.30.21).

### Changed

- Volume 5, Chapter 4, Theorem 4.4.16 has a Lean line for Case 1 of the proof: `Singularity.exists_first_integral_of_derivLogJacobian_eq_span`, `Singularity.exists_origin_first_integral_of_derivLogJacobian_eq_span` and `Singularity.exists_derivLogJacobian_eq_span_generator`. Case 2 and the statement that $f$ is in the field generated by $t$ and the $p$-th powers are not in Lean.
- Volume 7, Corollary 3.18.33 has a Lean line: `IsCornerWord.classHom_germ_eq_zero` proves, in the contrapositive form, that the monomial $\nu_e$ has the class $0$ for the Hahn model of a planar corner run that keeps $\rho \ge 1$.
- Volume 9, Section 3.28: the introduction, the text after Proposition 3.28.17, Proposition 3.28.19(2) and its proof, items 1 to 3 of the open list and the status cite Section 3.30, and no longer state $\mathrm{C}(k)$ as open for $k \ge 2$.
- Volume 9, Section 2.5: the track FP covers Sections 3.24 to 3.30, the open list, the route table and the diagram mark $\mathrm{C}(k)$ as false for every $k$, and the track M2 cites the results on rises of Section 3.30.
- Volume 9, the introduction of Part 3 describes Section 3.30.
- Volume 7, Section 4.5: items 2 and 4 of the open list cite Volume 9, Section 3.30.

## [0.4.84] - 2026-11-28

### Changed

- Volume 7, Theorem 3.18.32 has a Lean line for part 2: `IsCornerWord.not_hahnVal_hahnCl_lt` proves that the cleaned limit has a value of at least $\Lambda$, in a termwise form, for the Hahn model of a planar corner run that keeps $\rho \ge 1$.
- Volume 2, Theorems 1.1.5 to 1.1.8, 1.2.1, 3.2.4, 3.3.5, 3.3.6, 3.3.10 and 3.3.11, Lemmas 2.2.2, 3.3.2 and 3.3.4, Definition 2.2.3 and Corollary 3.2.5 have Lean lines.
- Volume 7, Proposition 3.17.3 has a Lean line: `IsCornerWord.rhoAt_eq_zero_of_starStar` and `KeepsRho.not_starStar` prove the criterion (★★) for a corner run in the Hahn model.

## [0.4.83] - 2026-11-28

### Added

- Volume 0, Section 5.1 describes edition 0.4.83.
- Volume 9, Section 3.29 treats embedded resolution of 3-folds as the central open problem. Theorem 3.29.11 proves that embedded resolution of 3-folds with an isomorphism clause over the snc locus gives the weak principalization $\mathrm{Princ}_4^{\rm w}$, in four steps, and Theorem 3.29.12 proves that the form without the clause gives a very weak principalization over each field. Example 3.29.8 shows that one hypersurface does not suffice, and the gaps (G1) to (G4) are listed. Theorem 3.29.19 proves that embedded local uniformization of 3-folds gives $\mathrm{PILU}_4$ for each valuation without defect, in each multiplicity, with the toric chart Lemma 3.29.15 and the unit absorption Lemma 3.29.16. Problem 3.29.23 states the open case (D) for valuations with defect, Examples 3.29.24, 3.29.25 and 3.29.27 treat a defect example, the cusp $x^2 + y^3$ for $p \ge 5$ and $x^2 + y^{2p+1}$, Lemma 3.29.28 gives embedded local uniformization from embedded resolution, and the section explains why the counterexample of Cutkosky does not refute (D).

### Changed

- Volume 4, Remark 2.1.4, Volume 5, Lemma 4.3.12 and Corollary 4.4.17, and Volume 8, Example 2.2.3 and Lemmas 2.3.3 and 2.3.4, have Lean lines.
- Volume 7, Lemma 3.18.30 has a Lean line: `IsCornerWord.dominantDerivative` proves the dominant derivative along a planar corner run in the Hahn model.
- Volume 9, Section 2.5 has a new critical path with embedded resolution of 3-folds as the central node, a new row of the route table, new lines in the diagram, and an updated list of open problems, in which $\mathrm{Princ}_4^{\rm w}$ is no longer a separate node. The tracks NW and FO cite [AT26] and [MN26], both checked at the level of the abstract only.
- Volume 9, Sections 3.24 and 3.25 and the introduction of Part 3 cite Section 3.29.
- Volume 9, Sections 2.5, 3.23 and 3.25 give the full data of [CJS20], arXiv 0905.2191 with its book version LNM 2270, and of [Kuh10b], Illinois J. Math. 54 (2010), arXiv 1003.5639, which is not the survey arXiv 1004.2135.
- Volume 7, Proposition 3.18.29 has a Lean line: `IsCornerWord.leastTerm` proves the least term along a planar corner run in the Hahn model.
- Volume 7, Theorem 3.18.26 has a new Lean line for part 3: `lambda_le_of_frob` and `lambda_le_corner` show that the minimum $\Lambda(f)$ is attained only at the indices $p^e e_i$.
- Volume 5, Proposition 4.4.15 has the Lean names for part 1, the ramified type. Part 2, the residual type, has no Lean proof yet.

## [0.4.82] - 2026-11-28

### Added

- Volume 0, Section 5.1 describes edition 0.4.82.
- Volume 9, Section 3.28 treats pivot sets and the number of pivots in toric relative strong factorization in dimension 3. Proposition 3.28.1 shows that a certificate lets us choose the subdivision of the cone among the restrictions of star sequences of the octant, and Corollary 3.28.2 deduces toric $\mathrm{RSF}_3$ from a one-sided form of the conjecture of Oda. Lemmas 3.28.5 to 3.28.9 describe pivot sets as tilings by closed stars and prove a parity rule, and Proposition 3.28.10 and Example 3.28.11 treat the certificate of $F_4$ with no pivot set and one star that removes the obstruction. Lemma 3.28.12 shows that every certificate gives one with a pivot set, and Proposition 3.28.15 shows that the conjecture on witnesses with at most $k$ pivots is the same as a bound on the number of pivots of certificates, so it restates $\mathrm{RSF}_3$ and does not reduce it. Proposition 3.28.17 gives a necessary condition, Proposition 3.28.18 lists the witnesses found, and Proposition 3.28.19 says that the bound is false for $k = 1$ and open for each $k \ge 2$.

### Changed

- Volume 7, Lemma 3.15.4 has a Lean line: `IsCornerWord.dominance` proves the dominance lemma in the Hahn model of a corner run.
- Volume 1, Remark 3.3.14, Volume 6, Theorems 3.2.6 and 3.2.7 and Corollary 4.3.2, and Volume 8, Example 1.2.4, Proposition 2.1.2 and Examples 2.1.6 and 2.1.7, have Lean lines.
- Volume 1, Remark 3.3.14, Volume 6, Theorems 3.2.6 and 3.2.7 and Corollary 4.3.2, and Volume 8, Proposition 2.1.2, have Lean lines.
- Volume 1, Remark 3.3.14, Volume 4, Corollary 1.2.5, Definition 2.1.3 and Remark 2.2.3, Volume 5, Lemmas 4.4.1, 4.4.3 to 4.4.5 and 4.4.18, Definition 4.4.2, Proposition 4.4.15, Theorem 4.4.16 and Corollary 4.4.19, Volume 6, Theorems 3.2.6 and 3.2.7 and Corollary 4.3.2, and Volume 8, Proposition 2.1.2, have Lean lines.
- Volume 9, Sections 3.26 and 3.27, the lists of open questions cite Section 3.28. Section 3.27 marks the volume, the year and the pages of the paper of Ewald as not confirmed. Volume 9, Section 2.5 and the introduction of Part 3 cite Section 3.28.

## [0.4.81] - 2026-11-28

### Added

- Volume 0, Section 5.1 describes edition 0.4.81.
- Volume 5, Section 4.4 is new: the log Jacobian criterion for a step of degree $p$. Lemma 4.4.4 shows that the log Jacobian ideal $J_D(f)$ does not change when we add a $p$-th power to $f$. Proposition 4.4.8 proves $E(f^{1/p}) = E(t^{1/p})$ for a foliated monomial $f$, and Theorem 4.4.11 and Corollary 4.4.12 deduce the step and local uniformization from foliated log monomialization. Lemmas 4.4.13 and 4.4.14 treat derivations with $\delta^p = 0$ and $\delta^p = \delta$. Proposition 4.4.15, Theorem 4.4.16 and Corollary 4.4.17 prove that $f$ is foliated monomial if and only if $J_D(f)$ is principal for some normal crossings divisor $D$. Lemma 4.4.18 computes the ideal after a blow-up, and Examples 4.4.20 to 4.4.22 give a foliated monomial element that is not monomial modulo $p$-th powers and a blow-up that makes a principal ideal not principal. The section says that the existence of a model with a principal log Jacobian ideal along a valuation is open in transcendence degree 4 and more.

### Changed

- Volume 7, Definition 3.1.3, Lemma 3.17.1 and Definition 3.17.5 have new Lean names for the points of a corner run in four variables and for $\rho$ in the Hahn model.
- Volume 1, Theorems 1.1.2, 4.2.9, 4.3.3, 4.4.4 and 4.4.9 and Remarks 3.1.7 and 6.4.8, and Volume 8, Propositions 1.2.3, 1.3.4, 1.3.6, 1.3.8, 2.2.6, 3.1.7 and 3.2.3, Lemmas 2.2.9 and 2.4.1, Example 2.2.3 and Corollary 3.2.5 have Lean lines. Theorems 1.1.2, 4.2.9 and 4.3.3 of Volume 1 have full Lean proofs.
- Volume 5, Corollaries 1.4.6, 2.2.3 and 4.1.3 and Propositions 3.1.2 and 4.1.2, and Volume 6, Corollary 1.1.5, Proposition 2.2.1 and Theorem 3.1.5 have Lean lines.
- Volume 7, Sections 3.18 and 3.19, and Volume 9, Section 3.19, give the Lean names for Lemmas 3.18.23 to 3.18.25 and Theorem 3.18.26 in the Hahn model of a planar corner run over a perfect field. Theorem 3.19.6 in this model now has only Theorem 3.18.32, part 1, and Corollary 3.18.33 as hypotheses.
- Volume 5, Lemma 4.3.7 has the Lean names for the step of part 2 that removes the unit. The reduction of the exponents has no Lean proof yet.

## [0.4.80] - 2026-11-28

### Added

- Volume 0, Section 5.1 describes edition 0.4.80.
- Volume 9, Section 3.27 treats the Pivot Theorem for toric relative strong factorization in dimension 3: direct reachability as membership in a monoid of matrices, the Pivot Theorem and its form with several pivots with their converses, a uniform certificate for an infinite family of cones that are not directly reachable, certificates for all regular cones with entries at most 6, the depth growth in two families, the pivot condition on all classes with entries at most 5 (127 classes undecided), the route data for the bad cones, and corrected citations on the strong factorization conjecture of Oda.
- Volume 5, Section 4.3 is new: weak log monomialization and the step of degree $p$. Theorem 4.3.2 proves, over a perfect field, that the theorem of Temkin and one purely inseparable step of degree $p$ (Definition 4.3.1) give local uniformization. Definition 4.3.4 defines the elements that are monomial modulo $p$-th powers, of the ramified and of the residual type. Theorems 4.3.8 and 4.3.10, Proposition 4.3.11 and the toric step Lemma 4.3.12 prove the step for such elements (Theorem 4.3.14). Definition 4.3.15 states weak log monomialization along a valuation as a hypothesis, and Theorem 4.3.16 and Corollary 4.3.17 deduce the step and local uniformization from it. The section says that weak log monomialization and local uniformization in transcendence degree 4 are open.

### Changed

- Volume 1, Propositions 5.1.2, 5.1.6, 5.2.6 and 5.3.8, Theorems 5.1.7, 5.2.5 and 5.2.8, Definition 5.2.7, Corollary 5.2.9 and Example 5.3.9, Volume 3, Theorems 2.3.3 and 3.1.4 and Proposition 4.1.2, and Volume 4, Definitions 1.1.8, 2.1.1 and 2.3.8, Corollaries 1.1.9 and 3.1.9, Remarks 1.1.10 and 2.3.3 and Theorem 3.1.8 have Lean lines.
- Volume 9, Section 3.26, the list of open questions cites Section 3.27. Volume 9, Section 2.5 and the introduction of Part 3 cite Section 3.27.
- Volume 5, Section 4.2, the subsection on the equations $t^p = f$ refers to Theorem 4.3.2, and the introduction of Chapter 4 describes Section 4.3. The introduction of Volume 5 lists the Lean results for Section 4.3.

## [0.4.79] - 2026-11-28

### Added

- Volume 0, Section 5.1 describes edition 0.4.79.

### Changed

- Volume 2, Proposition 2.1.7, Theorems 2.3.3 and 3.1.3, Lemmas 3.1.2 and 3.3.3 and Remark 3.2.12, Volume 3, Examples 1.4.5, 1.5.6 and 2.4.5 and Corollaries 2.3.4, 3.2.2 and 4.2.3, and Volume 5, Lemmas 1.2.3 and 1.2.4, Propositions 1.2.5 and 4.2.1, Corollary 1.3.6 and Examples 3.2.1 and 4.2.2 have Lean lines. Proposition 2.3.10 of Volume 5 has one more Lean name.
- Volume 4, Definitions 1.1.1, 1.1.4 and 1.2.1, Lemmas 2.1.5, 2.1.8, 2.2.5 and 2.3.9 and Example 2.2.4 have Lean lines.
- Volume 7, Definition 3.17.5, Lemmas 3.18.8 and 3.18.10, Theorem 3.18.11 and Theorem 3.19.6 have new Lean lines for the Hahn model of a planar corner run, and Volume 9, Section 3.19 says which results have Lean proofs.

## [0.4.78] - 2026-11-28

### Added

- Volume 0, Section 5.1 describes edition 0.4.78.
- Volume 9, Section 3.26 treats toric relative strong factorization in dimension 3: the condition (A$^{\rm w}$) in the weak and the strong model of Step 3, a game that decides direct reachability of a regular cone, certificates for all regular cones with entries at most 4 and for all but two classes with entries at most 5, the route on 801 toric pairs, a counterexample to the drop of the number $\mu$ of bad cones, and a condition under which $\mu$ drops.
- Volume 1, Section 1.3 has a new part with the proof that a regular local ring is integrally closed (Theorem 1.3.12). The proof uses a divisibility property (D), the induction on the dimension of Theorem 1.3.3 and the intersection theorem of Krull. Corollary 1.3.13 says that a regular local ring contains each element of its fraction field that has a power in the ring. Example 1.3.14 shows that the cusp does not have property (D).
- Volume 5, Corollary 2.3.12, the monomial form of a polynomial. After a valid run of the Perron algorithm, a polynomial that is not 0 is a monomial times a polynomial with a nonzero constant term. One run is sufficient for a finite set of polynomials.
- Volume 5, Section 2.3, the Perron algorithm. Theorem 2.3.5 says that a valid run of blowups of strata of codimension 2 makes a Laurent monomial of positive value a monomial, for real weights that are positive and linearly independent over the integers. The section has Lemmas 2.3.2 and 2.3.4 on steps and runs, Corollaries 2.3.6 and 2.3.7 on finite sets and on the divisibility of monomials, Examples 2.3.8 and 2.3.9, Proposition 2.3.10 on the matrix of a run, Corollary 2.3.11 on monomial charts, and seven exercises. Lemma 2.3.2 to Corollary 2.3.7 have Lean lines.

### Changed

- Volume 1, Examples 1.8.19, 3.1.6 and 3.3.16 and Propositions 4.2.8 and 6.2.5 have Lean lines.
- Volume 2, Lemma 2.2.4 and Proposition 3.2.3 and Volume 8, Lemmas 2.3.1, 2.3.2 and 2.3.5 and Propositions 2.4.2 and 2.4.4 have Lean lines. Volume 2, Lemma 3.2.2 has a second Lean name for part 2.
- Volume 6, Definitions 3.1.3, 3.2.1 and 3.2.3, Proposition 3.2.2 and Examples 1.2.7 and 4.1.1 have Lean lines.
- Volume 3, Theorem 3.1.2 and Proposition 3.1.6 and Volume 5, Proposition 1.4.5, Proposition 3.1.4 and Theorem 3.1.5 have Lean lines.
- Volume 9, Section 3.25 has the five fixes of the referee report in research note 89: the repair of Proposition 3.25.11 comes from the weak Step 3, $\tilde U_2 = U_2$ after Lemma 3.25.7, a polyhedral fan in the proof of Proposition 3.25.13, the citation of the proof of [CJS20, Corollary 0.4], and the version of [CP19]. It cites Section 3.26, and Volume 9, Section 2.5 and the introduction of Part 3 cite Section 3.26.
- Volume 1, Section 1.4, the notes refer to Theorem 1.3.12.
- Volume 5, Proposition 2.3.10 and Corollary 2.3.11 have Lean lines.
- Volume 5, Section 2.1, the remark on the lattice lemma and the introduction of Chapter 2 refer to Section 2.3.
- Volume 4, Example 2.3.14 and Lemma 3.1.7 and Volume 8, Proposition 2.4.3 have Lean lines.
- Volume 1, Proposition 3.3.15 has a full Lean proof. Volume 1, Proposition 3.2.3, Theorems 5.2.3 and 5.3.3, Propositions 5.3.2 and 5.3.4 and Corollary 5.3.5, Volume 4, Propositions 2.2.2 and 2.2.6, and Volume 6, Definition 3.2.5, Propositions 3.2.9 and 3.2.12 and Example 3.2.13 have new Lean lines.
- Volume 2, Lemma 3.3.7 and Theorem 3.3.8, Volume 4, Theorem 1.1.2, Lemma 2.1.2, Propositions 2.1.7 and 2.1.9 and Corollary 2.1.10, and Volume 5, Theorem 1.2.6 and Corollaries 1.2.7 and 1.2.8 have Lean lines.

## [0.4.77] - 2026-11-28

### Added

- Volume 0, Section 5.1 describes edition 0.4.77.
- Volume 9, Section 3.25 treats principalization in dimension 4 and relative strong factorization: the weak and the strong form of principalization, the known cases, the local input $\mathrm{RSF}_3$ of patching along curves with the toric case for $\sigma_0$ in 14 blowups, the repair of Construction 3.24.19 near its bad curve, local strong factorization for valuations of rank 1 and rational rank 3, and the dead chart that settles 36 more toric cones.
- Volume 7, Section 4.5 has the results of research note 86, the referee report on research note 81. Lemma 4.5.16 shows that $z$ stays prepared at each point when $a_p = 0$ or $a_{2p} = 0$, and Corollary 4.5.18 shows that $\omega$ then never goes up. Theorem 4.5.21 extends the toric model to each boundary, Lemma 4.5.23 and Corollary 4.5.24 describe the generic steps at points that are not chart origins, and Theorem 4.5.28 shows that the extended model terminates. Corollary 4.5.29 proves Conjecture 4.4.6 for rigid germs on branches without cancellation. Proposition 4.5.30 and Corollary 4.5.31 show that a rise of $\omega$ needs a new preparation. Examples 4.5.19, 4.5.25 and 4.5.32 give a new preparation at a chart origin and the steps of germs 57 and 63.

### Changed

- Volume 1, Example 1.2.11 has a Lean line.
- Volume 2, Lemma 2.1.1 and Volume 8, Lemma 1.1.4 have Lean lines.
- Volume 1, Proposition 3.3.15, Volume 2, Lemma 2.2.6, Volume 3, Example 1.6.9, Volume 6, Example 4.3.6 and Volume 8, Lemma 1.1.7 have Lean lines.
- Volume 9, Section 3.24 has the 12 fixes of the referee report in research note 87, and the marks of the results that note 87 confirms are removed.
- Volume 9, Section 2.5 and the introduction of Part 3 cite Section 3.25.
- Volume 6, Lemmas 2.3.2 and 2.3.3 and Examples 4.3.3 and 4.3.5, and Volume 8, Lemma 1.1.5 have Lean lines.
- Volume 7, Lemma 4.5.2, Theorem 4.5.9 and Corollary 4.5.10 need only $a_p = 0$ or $a_{2p} = 0$. Exercise 4 of Section 4.5 is now Lemma 4.5.16. Section 4.5 has the corrected computer counts of note 86, a warning on truncated searches (germ 52) and a new list of open questions. The introduction of Chapter 4 and Volume 9, Section 2.5 cite the new results.
- Volume 7, Lemmas 3.17.1, 3.19.1 and 3.19.2, Corollary 3.19.3 and Theorem 3.19.6 (Conjecture P) have Lean lines. Each line says what part is not in Lean.
- The singularity line of `EDITION` is at the map commit e7d7c98.

## [0.4.76] - 2026-11-28

### Added

- Volume 0, Section 5.1 describes edition 0.4.76.

### Changed

- Six results in Volumes 1, 2, 3 and 5 have Lean lines: the quadratic transform, the completion of the local polynomial ring, $p$-independence, the rank 2 valuation and the classical coefficient ideal.
- Volume 3, Lemma 1.6.1, Volume 4, Lemma 1.2.6 and Volume 6, Proposition 1.2.5 have Lean lines.

## [0.4.75] - 2026-11-28

### Added

- Volume 0, Section 5.1 describes edition 0.4.75.

### Changed

- Volume 1, Theorem 4.4.6, Corollary 4.4.8, Corollary 6.1.6, Lemma 6.4.3, Corollary 6.4.4, Proposition 6.4.5 and Example 6.4.9, Volume 2, Lemma 3.2.2, Proposition 3.2.10 and Corollary 3.2.11, Volume 3, Example 1.6.7, Lemma 2.2.1 and Theorem 2.2.2, Volume 4, Example 2.3.7 and Example 3.1.5, Volume 6, Lemma 3.1.2 and Lemma 3.1.4 and Volume 8, Lemma 2.1.3, Corollary 2.1.4 and Proposition 2.1.5 have new or longer Lean lines.

## [0.4.74] - 2026-11-28

### Added

- Volume 0, Section 5.1 describes edition 0.4.74.
- Volume 9, Section 3.24 treats the global step of resolution of 4-folds, for the track FP (tamnd/singularity#320, nodes SG000000BQ to SG000000C9). It proves that resolution of 4-folds by projective morphisms is equivalent to $\mathrm{PILU}_4$ and $\mathrm{Fund}_4$ (Theorems 3.24.4 and 3.24.5), and it writes the proof of Cutkosky in dimension 4: $\mathrm{Princ}_4$ and $\mathrm{Fac}_3^L$ give $\mathrm{Fund}_4$ (Theorem 3.24.13). It proves that $\mathrm{Fac}_3$ is false (Theorem 3.24.17 and Corollary 3.24.18), gives a toric pair of 4-folds where $\mathrm{Fac}_3^L$ and the weak condition (A$^{\rm w}$) fail (Construction 3.24.19, Theorem 3.24.20, Proposition 3.24.21), and explains why the step of Abhyankar breaks in dimension 4 (Proposition 3.24.22). It states $\mathrm{Fund}_4$, $\mathrm{Princ}_4$, Conjectures 3.24.24 and 3.24.25 as open, and it has ten exercises. The introduction of Part 3 has a new paragraph.
- Volume 7, Section 4.5 treats the toric branches of Rule 61.9' at multiplicity $2p$ (nodes SG000000BE to SG000000BH). It defines the toric model, proves that $\omega$ never goes up in it and that each run with $\omega$ constant is finite (Theorem 4.5.9), and gives the lexicographic pair $(\omega, \ell)$ (Corollary 4.5.10). It identifies the hidden quantity of Proposition 4.4.14 as $h - 1 = \frac{3(e-2)}{22}$ (Proposition 4.5.11), proves that no lexicographic pair that starts with $\omega$ works for all steps of the rule (Proposition 4.5.14), and gives the germ 57 branch, a germ with $a_p = a_{2p} = 0$, a step that keeps $\omega$ and is not toric, the computations of research note 81, the open problems and exercises.
- Volume 9, Section 2.5, The road to dimension four, gives a map of the routes to $\mathrm{Res}(p, 4)$ for a student: the statement, the failure of maximal contact, the two local cores, the global step of Section 3.24 ($\mathrm{Res}_4^{\rm pr}$ is equivalent to $\mathrm{PILU}_4$ and $\mathrm{Fund}_4$), the routes V, J and A and the route of Cutkosky to $\mathrm{Fund}_4$, and the tracks C4, M2, NW, TT, HS, VD, FO and FP. For each track it gives the proved steps with their numbers in Volumes 7 and 9, the false steps with their counterexamples (the strong form of H1, Conjecture L+, the monotonicity of $\omega$, the no-go for $e = 3$, $\mathrm{Fac}_3$ and $\mathrm{Fac}_3^L$, and the gap in route V of Example 82.4), and the open steps. It ends with a table, a diagram and exercises.

### Changed

- The introduction of Volume 7, Chapter 4 has a sentence on Section 4.5.
- The singularity line of `EDITION` is at the map commit bcda26f.

## [0.4.73] - 2026-11-27

### Added

- Volume 0, Section 5.1 describes edition 0.4.73.
- Volume 7, Section 3.19 has the results of research note 79 with the corrections of the referee report in note 84 (nodes SG000000BJ to SG000000BP). Theorem 3.19.14 replaces Conjecture 3.19.14 of the earlier editions: the linear runs of $Y x^p (\lambda x + w)$ have $\rho = p$, an infinite number of nonzero translations and an initial form that is not a power of a line, so the form $\operatorname{in} G_m \in K[x'_m]$ of H1 is false in each degree at least $p + 1$. Example 3.19.15 gives the computation for $p = 2$, and Corollary 3.19.16 gives more such functions. Theorem 3.19.17 and Corollary 3.19.18 show that Conjecture L+ is false also for the linear runs, also in the class of Theorem 3.19.11. Proposition 3.19.19 and Corollary 3.19.20 give the initial forms before a nonzero translation, and Conjectures 3.19.21 and 3.19.22 state the open part.
- Volume 9, Section 3.23 treats Problem V7 for value group $\mathbb{Z}^2$, for the track VD (nodes SG000000AS to SG000000BD). In rank 2 it proves local uniformization when the residue field $\kappa$ of the coarsening is finitely generated (Theorems 3.23.3 and 3.23.5), shows that $\nu$ is not of KK type when $\operatorname{trdeg}\kappa \ge 2$ (Theorem 3.23.4), and gives a valuation with $\kappa$ not finitely generated that is not of KK type (Counterexample 3.23.7). In rank 1 it reduces the problem to a rational projection (Lemma 3.23.10 and Theorem 3.23.11), proves local uniformization for towers with the ball property (Theorem 3.23.15 and Corollary 3.23.16), and gives the explicit member $k(t, t^{\sqrt 2}, \sum t^{n!}, \vartheta_0)$, which is not of KK type (Example 3.23.19). It gives defect extensions with value group $\mathbb{Z}^2$ (Proposition 3.23.20 and Example 3.23.21), the family T with the reduction of Question T1 (Example 3.23.23 and Proposition 3.23.24), three open conjectures and exercises. The introduction of Part 3 has a new paragraph.
- Volume 7, Section 3.20 treats the equations $z^q + g$ with $q = p^e$ and $e \ge 2$ (tamnd/singularity#288). It defines the Hasse-Schmidt log-Jacobian ideals $\Theta^{\le m}(g)$, $1 \le m < q$, proves that they do not depend on the coordinates or on the choice of $z$, proves the dichotomy $\rho_m \le d \le \rho_m + m$ for $m \ge p^{e-1}$, and proves the graded transformation law under a point blowup with the imbalance $\delta$. It gives the examples where the levels $m \ge 2$ go up, the upper semicontinuity of $\rho_m$, and the no-go theorem: for $e = 3$, with $n \ge 5$ for $p = 2$ and $n \ge 4$ for $p \ge 3$, each function of the germ that bounds $d$ on its fibres goes up under some blowup of a point. The section states what the theorem does not say, and it gives three open questions and nine exercises. The nodes are SG0000009V to SG000000A6.
- Volume 9, Section 3.22 treats the $p$-closed foliations on $\mathbb{A}^4$ that a torus fixes, for the track FO (nodes SG000000A7 to SG000000AR). For the diagonal maximal torus it classifies them by the subspaces of $\mathbb{F}_p^4$ (Theorem 3.22.6) and resolves them by weighted blowups with weights less than $p$ (Theorem 3.22.10). It gives invariant foliations for tori of rank 1, 2 and 3 with no toric resolution (Examples 3.22.14 and 3.22.17), and states that Example 3.22.14 is not known to be resolved. For a linear action of $\mathbb{G}_m$ with positive weights prime to $p$ it reduces the problem to threefolds with a twist (Proposition 3.22.18) and proves the results of note 73 for the additive case (Theorem 3.22.23 to Proposition 3.22.27). The section has open problems and exercises. The introduction of Part 3 has a new paragraph.
- Volume 7, Section 4.4 studies the residual slope $\omega$ at multiplicity $2p$ (nodes SG0000009K to SG0000009T). It proves that $\omega$ goes up under Rule 61.9' (Theorem 4.4.7, with the corrected value of $\sigma^*$, and Theorem 4.4.8, with the jump to $\frac{p+1}{p}$), that the low flag is intrinsic in R1 and that no flag correction is monotone (Lemma 4.4.10, Example 4.4.11, Proposition 4.4.12), that the rule terminates when $\omega = 0$ (Theorem 4.4.13), and the period-5 mechanism of the long runs (Proposition 4.4.14). It gives the computations of research note 72 on the 81 cut nodes with $\omega > 0$ as [C], names the one open subtree, and states that the termination for $\omega > 0$ is open (Conjecture 4.4.6).

### Changed

- Volume 7, Proposition 3.17.30 has a remark that it does not extend to $d = p + 1$. Section 3.18 claims Conjecture L+ only in the classes where it is proved, and its open questions say that the form $c\, x'^d$ is false and that L+ is false for the linear runs. The chapter introduction says the same. The old Remark 3.19.15 is now Remark 3.19.23.
- Volume 9, Section 3.19 and the introduction of Part 3 give the new status, with the nodes SG000000BJ to SG000000BP.
- The singularity line of `EDITION` is at the map commit 1f755b6.

## [0.4.72] - 2026-11-27

### Added

- Volume 0, Section 5.1 describes edition 0.4.72.
- Volume 7, Section 3.19 proves Conjecture P (Theorem 3.19.6): for each prime $p$, a clean $g \in K[[y, z]][x, w]$ of degree at least $1$ has no planar corner run in four variables. So Conjecture L holds for each clean $g$ (Corollary 3.19.7). The section also proves H1 and Conjecture L° for a class of linear runs of cubics in characteristic $2$ (Theorem 3.19.11), states the rest of that case as Conjecture 3.19.14, and gives the numerical evidence of notes 69, 71 and 74.
- Volume 7, Section 3.3 has the results of research note 68 with the corrections of note 70: the arc lemma, the reduction to the leading form, Theorem 3.3.26 for $n = 2$ and $D = p$ with the bound $|C| \le p - 2$, Corollary 3.3.29 for binary forms, Theorem 3.3.31 for $D = p$ when $Q$ contains no line, Example 3.3.32, Theorem 3.3.35 and Proposition 3.3.36 for changes that do not keep the weight, Theorem 3.3.38 for weighted forms in three variables, Lemma 3.3.39 for the edges, Theorem 3.3.44 on the residual order after one weighted blowup, and Conjecture 3.3.46. The new node lines are SG00000097 to SG0000009E.

### Changed

- Volume 1, Proposition 6.1.5, Corollary 6.1.6, Theorem 6.2.3 and Corollary 6.2.4, Volume 2, Theorem 2.2.7 and Volume 3, Lemma 2.2.1 have new or longer Lean lines.
- Volume 7, Sections 3.17 and 3.18 and the chapter introduction say that Section 3.19 proves Conjecture P and Conjecture L for each clean $g$, and that L° and H1 stay open for degree at least $p$ outside $K[[y, z]][x^p, w^p]$.
- Volume 9, Section 3.19 and the introduction of Part 3 give the new status, with the nodes SG0000009F to SG0000009J.
- The singularity line of `EDITION` is at the map commit 744f261.
- Volume 1, Proposition 6.1.5, Theorem 6.2.3 and Corollary 6.2.4, and Volume 5, Corollary 3.1.3 have new or longer Lean lines.
- Volume 3, Lemma 2.1.2 and Proposition 3.2.3 and Volume 2, Corollary 2.2.8 have Lean lines. The Lean forms of Proposition 3.2.3 and Corollary 2.2.8 are special forms, and the Lean lines say what is missing.
- Volume 7, Section 3.3: Example 3.3.28 replaces the old Example 3.3.25 and shows that $z^5 + x^4 y + x y^4$ and $z^5 + 2 x^2 y^2 (x + y)$ resist each change of all coordinates. Conjecture 3.3.33 states the proved cases, and the list of open problems and the notes are new. The items after Example 3.3.23 have new numbers.

## [0.4.71] - 2026-11-27

### Added

- Volume 0, Section 5.1 describes edition 0.4.71.
- Volume 0, Section 1.4 tells how to rerun a computation of the lab. It tells what the lab simulator `lab/sim` of tamnd/singularity computes (the cleaning, the residual order, the point and coordinate charts with translations, $\rho$, $\tau$ and $\nu^G$, and the random walks), how its checker accepts a certificate of a chart sequence, and how to run the scripts of a research note in `lab/notes/NN/`. The section has no new node.
- Volume 7, Sections 3.4 and 3.7 name the new Lean proofs of tamnd/singularity-lean#216 and #217. Lean proves Theorem 3.4.5 for centres that are coordinate centres after a polynomial change of coordinates that is adapted to the divisor, and the two parts of Theorem 3.7.1 as one theorem, with the case of the kangaroo points.

### Changed

- Volume 1, Lemmas 4.2.3, 4.2.4 and 6.4.2 and Corollary 6.2.4 have Lean lines. The Lean form of Corollary 6.2.4 does not have the claim on the differentials.
- Volume 3, Propositions 1.4.3, 1.4.4 and 1.5.2 and Corollary 1.5.4 have Lean lines.

## [0.4.70] - 2026-11-27

### Added

- Volume 0, Section 5.1 describes edition 0.4.70.

### Changed

- Volume 1, Corollary 1.2.7 has the Lean line `Singularity.Algebra.isRegularLocalRing_quotient_span_range`, and the section on the Lean proofs describes its proof.
- Volume 1, Corollary 1.3.4 has the Lean line `Singularity.Algebra.existsUnique_minimalPrimes_le_of_isRegularLocalRing`. The Lean form is affine, and a new paragraph describes it.
- Volume 8, Lemma 1.1.11 has the Lean line `Singularity.Algebra.exists_span_union_iff_isRegularLocalRing_quotient`.

## [0.4.69] - 2026-11-27

### Added

- Volume 0, Section 5.1 describes edition 0.4.69.

### Changed

- Volume 1, Lemmas 6.3.4 and 6.3.5 name the Lean theorems of release 0.4.57 of singularity-lean on differential operators.

## [0.4.68] - 2026-11-27

### Added

- Volume 0, Section 5.1 describes edition 0.4.68.

### Changed

- Volume 1, Lemma 4.4.2 names the Lean theorem `Singularity.Algebra.exists_isField_subring_iff_ringChar_eq` of release 0.4.56 of singularity-lean.

## [0.4.67] - 2026-11-27

### Added

- Volume 0, Section 5.1 describes edition 0.4.67.

### Changed

- Volume 1, Lemma 4.1.4 and Lemma 4.4.3 (Hensel) name their Lean proofs (singularity-lean #219 and #220). Both proofs are full. The Lean proof of Lemma 4.4.3 does not need that $R$ is Noetherian.

## [0.4.66] - 2026-11-27

### Added

- Volume 0, Section 5.1 describes edition 0.4.66.

### Changed

- Volume 4, Lemmas 1.1.3 and 1.2.3, Proposition 1.1.5 and Theorem 1.2.4 name their Lean proofs (singularity-lean #215). All four proofs are partial, and each Lean line says which part Lean proves.

## [0.4.65] - 2026-11-27

### Added

- Volume 0, Section 5.1 describes edition 0.4.65.
- Volume 7, Section 3.18 treats the corner runs in four variables with $\deg_{x, w} g \ge p$. It proves the conjecture T for the planar runs in each degree, with an additive dominant part, and Example 3.18.28 shows that the chain of Theorem 3.18.11 does not extend. It proves that there is no planar run when $\deg_{x, w} g \le p$, under the condition (C) and for $g \in K[[y, z]][x^p, w^p]$, so Conjecture L holds there. For $g \in K[[y, z]][x^p, w^p]$, and so for $B_1 x^p + B_2 w^p + B_0$ of each rank, it proves Conjecture L°, and Conjecture L+ for the runs with an infinite number of nonzero translations. It states Conjecture P as open, with the numerical evidence of research notes 64 and 67. The results come from research note 64 with the corrections of research note 67. The nodes are SG00000090 to SG00000096.

### Changed

- Volume 7, the intro of Section 3.18, Remarks 3.18.12 and 3.18.22, the notes and the open questions of Section 3.18 give the results for degree at least $p$.
- Volume 7, Remark 3.17.34, the text after Theorem 3.17.29 and the open questions of Section 3.17 point to the new results. The class $B_1 x^p + B_2 w^p + B_0$ of rank $2$ is no longer open.
- Volume 7, the intro of Chapter 3, and Volume 9, Section 3.19 and the intro of Chapter 3 give the results for degree at least $p$ and the status of the nodes SG00000090 to SG00000096.

## [0.4.64] - 2026-11-27

### Added

- Volume 0, Section 5.1 describes edition 0.4.64.

### Changed

- Volume 6, Examples 3.2.8, 3.2.15, 3.2.16, 3.3.5 and 3.3.6 name their Lean proofs (singularity-lean #213).

## [0.4.63] - 2026-11-27

### Added

- Volume 0, Section 5.1 describes edition 0.4.63.
- Volume 7, Section 3.3 reports the results of the track NW on the Newton and Frobenius preparation of $z^p + g$, from research note 55 with the corrections of research note 60. The section gives the Newton criterion in the weight form over a perfect field, with its Lean proof, and the example $z^p + t x^p$ over $\mathbb{F}_p(t)$, which shows that the field must be perfect. It gives the obstruction from the critical set for the changes of $x$ and for all changes of coordinates when $D > p$, with the example $z^3 + x^5 y + x y^5$, the case of two variables with the corrected Proposition 3.3.20, the Fano obstruction in characteristic 2 and the open case $D = p$ as Conjecture 3.3.24. It also gives the toric resolution without convenience, the corrected localization by a weighted blowup and the resolution of $z^p + h$ by one weighted blowup for a binary form $h$. The nodes are SG0000008P to SG0000008Z.
- Volume 7, Section 3.18 treats the planar runs and the hypothesis H1 for the corner runs in four variables. For $\deg_{x, w} g < p$ it proves that each corner run is linear, that the hypothesis H1 and Conjectures L and L° hold, and that $d = \rho + 1$ for $m$ large. It also proves the conjecture T for the planar runs and the polynomials of degree less than $p$, and it proves that planarity does not depend on the free coordinates. The nodes are SG00000089 to SG0000008N.

### Changed

- Volume 1, Lemma 4.1.3, Propositions 4.2.5, 4.3.1 and 4.3.2, and Theorems 4.2.6 and 4.2.7 name their Lean proofs from tamnd/singularity-lean#211. Most of them come from Mathlib. Lean proves Lemma 4.1.3, Proposition 4.2.5 and Theorems 4.2.6 and 4.2.7 in full. For Propositions 4.3.1 and 4.3.2, the Lean line says which part Lean proves.
- Volume 7, Section 3.1 names the Lean proofs of Lemma 3.6(3) and Corollary 3.8 of research note 03 for the changes of coordinates of $K[x]$ that keep the divisor, from tamnd/singularity-lean#204. The bound on $d^{\max}$ is still not in Lean.
- Volume 7, Section 3.2 names the Lean proof of Theorem 3.2.3 at a $K$-rational point of the chart that is not its origin, from tamnd/singularity-lean#202.
- Volume 7, Section 3.3 has a new paragraph in the notes and references on the results of note 55.
- Volume 7, Theorem 3.17.33 does not have the hypothesis H1 in its statement now, since Corollary 3.18.18 proves the hypothesis. The intro of Section 3.17, the text after Hypothesis 3.17.32 and Conjectures 3.17.18 and 3.17.24, Remark 3.17.34 and the open questions of Section 3.17 point to Section 3.18.
- Volume 7, the intro of Chapter 3 gives a summary of Section 3.18, and Section 3.16 points to it.
- Volume 9, Section 3.19 and the intro of Chapter 3 give the results of Volume 7, Section 3.18, and the status of the nodes SG00000089 to SG0000008N.

## [0.4.62] - 2026-11-27

### Added

- Volume 0, Section 5.1 describes edition 0.4.62.

### Changed

- Volume 3, Lemma 2.3.2 and Examples 1.4.6 and 3.1.7 name their Lean proofs from tamnd/singularity-lean#206. Lean proves the coarsening ring of part 1 of the lemma, the absence of a center of the valuation at infinity on the affine line, and the key steps of cases 2 and 3 of Example 3.1.7. Each Lean line says which part Lean proves.

## [0.4.61] - 2026-11-27

### Added

- Volume 0, Section 5.1 describes edition 0.4.61.
- Volume 9, Section 3.21 reports the research result of the track TT on Jung's method for 4-folds in characteristic $p > 24$. Under embedded resolution of divisors in $\mathbb{P}^4$, the proof of Theorem 14.4 of Cutkosky gives local uniformization of 4-folds, and a resolution needs patching in the form of Zariski. The section gives the Hermitian 4-fold with its tame and wild projections, Jung's method for one variety with a projection of local degree less than $p$, the folklore resolution of hypersurfaces of bounded degree, and the corrected example of a disguised $z^2 - x^p$. The nodes are SG0000007W to SG00000088.

### Changed

- Volume 8, Propositions 1.3.2 and 3.1.4, Lemma 3.1.8 and Example 3.1.9 name their Lean proofs from tamnd/singularity-lean#205. Lean proves Lemma 3.1.8 in full. For the other results, Lean proves the algebra, and the Lean line says which part. Example 3.1.9 had no Lean line, so it now has one.
- Volume 6, Section 1.2, and Volume 9, Section 2.3, point to Volume 9, Section 3.21, for the method in dimension 4.

## [0.4.60] - 2026-11-27

### Added

- Volume 0, Section 5.1 describes edition 0.4.60.

### Changed

- Volume 4, Lemma 1.1.6 and Examples 2.3.6, 2.3.11, 2.3.12 and 2.3.13 name their Lean proofs from tamnd/singularity-lean#198. Lean proves the chart equations, the regularity tests by the Jacobian criterion and the singular points. It does not prove normality, the integral closure or the cohomology claims. Each Lean line says which part Lean proves.

## [0.4.59] - 2026-11-27

### Added

- Volume 0, Section 5.1 describes edition 0.4.59.

### Changed

- Volume 7, Sections 3.1 and 3.2 name the Lean proofs of the log-Jacobian results of research note 03 from tamnd/singularity-lean#195, #196, #199 and #200. Definition 3.1.5 has the Lean proofs of $d = \rho + \tau$ and $\tau \in \{0, 1\}$ in fixed coordinates. Section 3.1 names the Lean proof that a factor $u^p$ with $u(0) \ne 0$ does not change the ideal in the local ring of the origin. Theorem 3.2.3 names the Lean equality in the local ring of the origin of the chart, and not in the power series ring. The switch of type after Corollary 3.2.5 names `Singularity.kangaroo_type_switch`.
- Volume 7, Example 3.15.18 names its Lean proof, and Lemma 3.16.4, Theorem 3.16.10 and Remark 3.16.15 name the Lean proofs of the facts on Lucas's theorem and on the primitive vectors that their proofs use, from tamnd/singularity-lean#193. Lemma 3.16.4, Theorem 3.16.10 and Remark 3.16.15 themselves are not in Lean.
- Volume 2, Examples 1.2.2, 1.3.2, 1.3.3, 2.3.5 and 3.2.6 name their Lean proofs from tamnd/singularity-lean#197. Lean proves the explicit computations of each example: the chart equations, the orders and the derivative and coefficient ideals. It does not prove the normal crossings conclusions, and it has no definition of maximal contact. Each Lean line says which part Lean proves.

## [0.4.58] - 2026-11-27

### Added

- Volume 0, Section 5.1 describes edition 0.4.58.
- Volume 7, Section 4.3 treats the base blowups of the algorithm of Cossart for $z^p + g$. Proposition 4.3.1 and Corollary 4.3.2 give the order of $z^q + g$ along the lifted center and the chart. Definition 4.3.3 and Lemmas 4.3.4 and 4.3.5 compute the generic multiplicity. Theorem 4.3.6 proves that the lifting test holds for a regular center if and only if the hypersurface has multiplicity $p$ at the generic point of the center, and then the blowup is permissible. Corollary 4.3.8 shows that no regular center in the multiplicity $p$ locus fails. Proposition 4.3.9 reads the test from the clean part in adapted coordinates, and Example 4.3.10 shows that the coordinates must be adapted. Proposition 4.3.11 and Corollary 4.3.12 bound the invariant $\nu$ of Cossart along a failing center. Examples 4.3.14 to 4.3.16 give failing centers of the algorithm, and Example 4.3.16 is a failing curve through a point of multiplicity $p$. The map nodes are SG0000007H to SG0000007V. Proposition 4.3.1 and Corollary 4.3.2 have Lean proofs. The results come from notes 10, 43 and 47 of the research notes.
- Volume 9, Section 3.20 reports the result, and the introductions of Volume 7, of Volume 7, Chapter 4 and of Volume 9, Chapter 3 name the new sections.
- Volume 7, Theorem 4.1.3 and Proposition 4.1.4 name the nodes SG0000007G and SG0000007F of the Lean proofs with the theorem of Lucas.

### Changed

- Volume 6, Proposition 4.3.4 names the Lean proofs of the bound on $\iota$ in part 4 and of the claim of part 2 that $(x; Z')$ is well adapted, from tamnd/singularity-lean#190. With them, Lean proves all four parts of the proposition for polynomials over a field of characteristic $p$. In Lean, $m(x) = \min(p, \operatorname{ord} F)$ is a definition, and $\kappa$ takes the values $1$ and $2$, where $2$ stands for $\kappa \ge 2$.

- Volume 5, Lemmas 1.1.6, 1.2.2 and 1.4.2 name their Lean proofs from tamnd/singularity-lean#191. Lean proves part 2 of Lemma 1.2.2 for each unique factorization domain. For the other parts, the Lean line says which part Lean proves.

- Volume 7, Section 4.2: the paragraph "When the test fails" no longer says that the test can fail when the order is $q$ at each closed point of the center. It refers to Theorem 4.3.6 and Example 4.3.16.
- The line `singularity` of `EDITION` pins the map release 0.4.63.

## [0.4.57] - 2026-11-27

### Added

- Volume 0, Section 5.1 describes edition 0.4.57.
- Volume 7, Section 3.17 treats the corner runs in four variables with two letters, with a translation vector in the two free coordinates. Lemmas 3.17.1 and 3.17.2 and Propositions 3.17.3 and 3.17.4 extend the closed form, the change of the free coordinates, the criterion (★★) and the transcendental type to two free coordinates. Lemma 3.17.6 proves that the finiteness of the translations does not depend on the free coordinates. Proposition 3.17.8, Lemma 3.17.11 and Corollary 3.17.12 give points with $\rho = 1$ and an infinite number of nonzero translations that are not products with a line, so the finiteness is false for $n = 4$ (Question 3.17.7). Theorem 3.17.13 and Corollary 3.17.14 reduce the cylindrical points to three variables, and Theorem 3.17.15 and Corollary 3.17.17 treat the functions of one linear form. Lemma 3.17.19 bounds the order of $G$ along the corner surfaces, and Theorem 3.17.21 and Example 3.17.22 show that Conjecture L+ (Conjecture 3.17.20) is false. Corollary 3.17.23 is a necessary condition for it. Theorems 3.17.27 and 3.17.29 show that a point of type $0$ with $\rho < p$ cannot be the point before a change of the letter. Proposition 3.17.30 and Lemma 3.17.31 treat the binary initial forms, and Theorem 3.17.33 proves Conjecture L (Conjecture 3.17.18) under Hypothesis 3.17.32 (H1) for $\deg_{x, w} g < p$. Conjecture L° (Conjecture 3.17.24) and H1 are open. In each known example Question 3.13.18 has a positive answer. The map nodes are SG0000006J to SG0000007E. The results come from notes 38 to 42 of the research notes, and they have no Lean proof yet.
- Volume 9, Section 3.19 reports the result, and the introductions of Volume 7, Chapter 3 and of Volume 9, Chapter 3 name the new sections. The notes of Volume 7, Sections 3.14 and 3.16 now refer to Section 3.17 for $n = 4$.

### Changed

- The line `singularity` of `EDITION` pins the map release 0.4.62.

## [0.4.56] - 2026-11-27

### Added

- Volume 0, Section 5.1 describes edition 0.4.56.

### Changed

- Volume 6, Lemma 3.2.14 and Proposition 4.3.4 name their Lean proofs from tamnd/singularity-lean#187. Lean proves Lemma 3.2.14 for polynomials over any field. For Proposition 4.3.4, Lean proves parts 1 and 3, the new divisor of part 2, and the bound on $\omega$ of part 4. The bound on $\iota$ has no Lean proof.

### Fixed

- Volume 7, Section 3.16 has six small fixes from a check of the section (research note 41). Lemma 3.16.3 allows a constant term in $K[[y_N, z_N]]$. The proof of Lemma 3.16.3 takes $\ell > \ell_0 + 1$. The limit data treat a nonzero constant $F^{[i]}$. Step 2 of the proof of Theorem 3.16.8 uses $V_m = C + B_0$ when $\tilde F$ is constant. The remark after Theorem 3.16.9 says that it uses Lemma 3.15.4 through Proposition 3.15.5. The notes after Theorem 3.16.14 call $\varphi_{J+1}$ a Laurent polynomial. None of the fixes changes a result.
- Volume 6, Sections 3.2, 3.3 and 4.3 have referee fixes for the new material of edition 0.4.55. Proposition 4.3.4 now states $S$, $h$ and the point $x$ in its hypotheses. Example 3.2.16 checks condition (E), so Theorem 3.2.7 applies to it. The notes cite [CP19, Lemma 2.78] for Lemma 3.2.14(2). Five sentences are made more exact: the bound $p > 5$ of Abhyankar, the hypotheses of Theorem 3.2.6, the transverse factor after Lemma 3.2.14, the examples that test the theorems in Section 3.3, and the claims after Example 4.3.6. All the computations were checked again with SymPy and are correct.

## [0.4.55] - 2026-11-27

### Added

- Volume 0, Section 5.1 describes edition 0.4.55.

### Changed

- Volume 6, Sections 3.2, 3.3 and 4.3 are expanded. Section 3.2 explains why the invariants are needed in characteristic $p$, and it adds Lemma 3.2.14 on the values of $\omega$ with a proof and the worked Examples 3.2.15 and 3.2.16. Section 3.3 adds Example 3.3.5, an increase of $\epsilon$ for $p = 3$ with a table of all the points over $\mathbb{F}_3$, and Example 3.3.6, the curve center of Theorem 3.2.7 in the case $\epsilon = 1$. Section 4.3 explains the aim of the experiment E4, and it adds Proposition 4.3.4, which proves in each dimension that $\epsilon$ and $\omega$ do not go up at the origin of a chart of a point blowup, with Examples 4.3.5 and 4.3.6 in dimension 4. The examples were checked with SymPy. The new statements have no Lean proof.

## [0.4.54] - 2026-11-27

### Added

- Volume 0, Section 5.1 describes edition 0.4.54.
- Volume 7, Section 3.16 proves that each corner run with free translations in three variables has only a finite number of nonzero translations, for each clean $g \in K[[y, z]][x]$ (Theorem 3.16.14). So Question 3.13.18 has a positive answer for each such run. Lemma 3.16.1 extends the closed form and the criterion (★) to power series in $x$. Lemmas 3.16.2 and 3.16.3 give the inequality of Kaplansky for power series along the translations, with the Weierstrass preparation theorem in the Tate algebra. Lemma 3.16.4 proves that the tie set of the class $\mu x + F(x^p)$ contains only $1$ and powers of $p$. Proposition 3.16.7 is an identity in the Hahn field, and Theorems 3.16.8, 3.16.9 and 3.16.10 treat the three cases of the tie set. The proof of Theorem 3.16.10 uses that the exponent vectors of the run are primitive, and it replaces the chain argument of the research notes. Example 3.16.11 shows the cross terms that Lemma 3.16.4 excludes. Lemma 3.16.12 proves that a change of the free coordinate keeps an infinite number of nonzero translations, and Theorem 3.16.13 is the finiteness for $\mu x + F(x^p, y, z)$. Remarks 3.16.15 to 3.16.17 give a second proof by transcendence and the computer tests. The map nodes are SG00000069 to SG0000006H. The results come from notes 34 to 37 of the research notes, and they have no Lean proof yet.
- Volume 9, Section 3.18 reports the result, and the introductions of Volume 7, Chapter 3 and of Volume 9, Chapter 3 name the new sections.

### Changed

- The line `singularity` of `EDITION` pins the map release 0.4.61.
- Volume 7, Section 3.14 and Volume 9, Section 3.16 name the Lean proof of Lemma 3.14.6 from singularity-lean 0.4.44. With it, parts 1 to 3 of Theorem 3.14.7 hold in Lean with no hypothesis.
- Volume 7, Sections 3.13, 3.14 and 3.15 point to Section 3.16 where they say that the finiteness for a general $g$ is open.

## [0.4.53] - 2026-11-27

### Added

- Volume 0, Section 5.1 describes edition 0.4.53.

### Changed

- The line `singularity` of `EDITION` pins the map release 0.4.60.
- Volume 7, Section 3.14 names the Lean proofs of Lemma 3.14.3, of parts 1 to 3 of Theorem 3.14.7 with the inequalities of Lemma 3.14.6 as a hypothesis, and of parts 1 and 2 of Example 3.14.9. They are in `Singularity/Invariant/OriginRunsCorner.lean` of singularity-lean 0.4.43. Volume 9, Section 3.16 reports the same Lean coverage.
- Volume 1 names the Lean proofs of Examples 1.10.7, 1.10.8, 2.5.8, 2.5.9, 2.5.10, 3.2.6, 4.1.10 and 6.1.4 and of Corollary 4.1.9. They come from pull request 181 of singularity-lean. For the blowup charts and the umbrella, the Lean proof covers only a part of the statement, and the Lean line says which part.

## [0.4.52] - 2026-11-27

### Added

- Volume 0, Section 5.1 describes edition 0.4.52.
- Volume 7, Section 3.15 treats the corner runs with free translations in three variables for a general $g \in K[[y, z]][x]$. Lemma 3.15.2 proves that $\rho$ does not depend on the free coordinate and that a run moves to each new free coordinate. Proposition 3.15.5 is the criterion (★) for the drop of $\rho$. Proposition 3.15.7 proves that the translations form a pseudo Cauchy sequence of transcendental type in the sense of Kaplansky. Proposition 3.15.10 and Corollary 3.15.11 prove that with an infinite number of nonzero translations the derivative in $x$ becomes a monomial times a unit, and they give the normal form $\mu_m x'' + Q(x''^p, y_m, z_m)$. Theorem 3.15.12 is the finiteness for the dominant index $1$. Theorem 3.15.16 proves that no such run of $\mu x + B_0$ keeps $\rho \ge 1$. Theorem 3.15.17 proves that for $\deg_x g < p$ a run has only a finite number of nonzero translations, so Question 3.13.18 has a positive answer for it. Example 3.15.18 is the point $x^2 y^{p-2} z^{p-2}$, where $\rho$ stays $1$. The map nodes are SG00000062 to SG00000068. The results come from note 30 of the research notes, with the corrections of the referee report in note 33, and they have no Lean proof yet.
- Volume 9, Section 3.17 reports the result, and the introductions of Volume 7, Chapter 3 and of Volume 9, Chapter 3 name the new sections.

### Changed

- The line `singularity` of `EDITION` pins the map release 0.4.59.
- Volume 7, Section 3.13 has a pointer to Section 3.15 after Corollary 3.13.28.

### Fixed

- Volume 7, Sections 3.13 and 3.14 no longer say that the runs with translations for $n = 3$ are treated only by Theorem 3.13.27. They now name Section 3.15, and Section 3.14 says that the case of a general $g$ is still open.

## [0.4.51] - 2026-11-27

### Added

- Volume 0, Section 5.1 describes edition 0.4.51.
- Volume 7, Section 3.14 treats the origin runs, where each step is at the origin of a chart, in each dimension. Lemma 3.14.2 gives a potential for the difference of two exponent vectors that does not go up and goes down at each window with all the letters. Theorem 3.14.5 proves that an origin run that uses all the charts an infinite number of times reaches $\rho = 0$ after a bounded number of windows. Theorem 3.14.7 proves that an origin run that uses $k$ charts an infinite number of times, with $2 \le k \le n - 1$, has $k$ corner curves with $\nu^G = d_m \ge \rho$, and it gives the order of $G$ along the other coordinate strata. Corollary 3.14.8 answers Question 3.13.18 for each origin run in each dimension $n \ge 3$, and Example 3.14.9 is an origin run in four variables that uses three charts for ever and has no surface with $\nu^G \ge \rho$. The map nodes are SG0000005X, SG0000005Y, SG0000005Z, SG00000060 and SG00000061. The results come from notes 31 and 32 of the research notes, and they have no Lean proof yet.
- Volume 9, Section 3.16 reports the result, and the introductions of Volume 7, Chapter 3 and of Volume 9, Chapter 3 name the new sections.

### Fixed

- Volume 7, Section 3.13: the formula for the exponents $E_s$ before Lemma 3.13.19 gave the exponents in the total transform. The correct formula has the shift $-p (|c_s|_1 - 1)$, and the map of the exponents is a linear map followed by a translation by a vector in $p \mathbb{Z}^3$. With this formula the line $r = (r_x, E_1(T), E_2(T))$ in the proof of Theorem 3.13.20 is right. The shift is the same for all the monomials, so the differences $E_s(\mu) - E_s(T)$, the series $G_m$ and the results do not change.
- Volume 7, Section 3.13: the text after Theorem 3.13.20 no longer says that the case $n \ge 4$ is open. Section 3.14 treats the origin runs for $n \ge 4$, and the runs with translations are open.

### Changed

- The line `singularity` of `EDITION` now pins the map commit df4e564 of tamnd/singularity, which has the nodes SG0000005X to SG00000061.
- Volume 7, Lemma 3.14.2 and Theorem 3.14.5 name their Lean proofs in `Singularity/Invariant/OriginRuns.lean`, and Volume 9, Section 3.16 reports this.

## [0.4.50] - 2026-11-27

### Added

- Volume 0, Section 5.1 describes edition 0.4.50.

### Changed

- Volume 7, Example 3.13.21 is proved in Lean. The Lean paragraph names the proofs of the conditions (H1) and (H2) and of the end of the run for $a < p$, and Volume 9, Section 3.15 reports this.

## [0.4.49] - 2026-11-27

### Added

- Volume 0, Section 5.1 describes edition 0.4.49.

### Fixed

- Volume 7, Example 3.13.21: the old text said that the blowups of corner curves keep $\rho$ for ever. This is true only for $a > p$. For $a < p$ the run stops after a finite number of steps at a point where no corner curve is a center of Theorem 3.4.5, and $\rho = a - 1$ there. The conclusion of the example does not change. The proof now has this step, a worked case with $p = 5$, and a Lean paragraph.

### Changed

- Volume 9, Section 3.15 names the Lean coverage of Example 3.13.21.

## [0.4.48] - 2026-11-27

### Added

- Volume 0, Section 5.1 describes edition 0.4.48.
- Volume 7, Section 3.13 has a new part on the corner runs with free translations. Lemmas 3.13.24 and 3.13.25 and Proposition 3.13.26 give the valuation of the irrational ray, the form of $g$ along the run and a criterion for the drop of $\rho$. Theorem 3.13.27 proves that for $g = B_1 x^p + B_0$ only a finite number of the translations are not $0$, and Corollary 3.13.28 answers Question 3.13.18 for these runs. The map node is SG0000005W. Volume 9, Section 3.15 reports the result.
- The line `singularity` of `EDITION` now pins the map release 0.4.55.

### Fixed

- Volume 7, Section 3.13: the text after Theorem 3.13.20 said that a run with a finite number of translations is a run of Theorem 3.13.20 in the coordinates $(x_N - \varphi, y_N, z_N)$ for a polynomial $\varphi$. The series $\varphi$ need not be a polynomial in $y_N, z_N$. The text now uses the coordinates of the point after the last translation.

## [0.4.47] - 2026-11-27

### Added

- Volume 0, Section 5.1 describes edition 0.4.47.
- Volume 7, Corollary 3.13.23 gives the corner curves with $\nu^G \ge \rho$ at the end of each long enough stretch of corner charts with no translation, with the Node line of the map node SG0000005V and the results of the test of note 27 of the research notes. Volume 9, Section 3.15 reports the result.
- The line `singularity` of `EDITION` now pins the map release 0.4.54.

## [0.4.46] - 2026-11-27

### Added

- Volume 0, Section 5.1 describes edition 0.4.46.
- Volume 7, Lemma 3.13.14 says that Lean proves it for the coordinate subvarieties with $h$ a polynomial, with the Node line of the map node SG0000005T and the Lean name `Singularity.orderGAlong_le_idealOrdAlong_add_one`. The Lean paragraph of Example 3.13.15 says that part 2 is proved in Lean for the coordinate subvarieties.
- Volume 7, Remark 3.13.22 gives a run with no regular surface with $\nu^G \ge \rho$ at its first points and a curve in the divisor with $\nu^G > \rho$, and the results of the tree test of note 25 of the research notes. Volume 9, Section 3.15 reports the Lean proofs and the test.
- The line `singularity` of `EDITION` now pins the map release 0.4.53.

## [0.4.45] - 2026-11-27

### Added

- Volume 0, Section 5.1 describes edition 0.4.45.
- Volume 7, Section 3.13 now proves Question 3.13.18 for $n = 3$ and the runs that take only two charts, each at the origin. Lemma 3.13.19 compares the monomials of $g$ along the irrational ray of the chart sequence, and Theorem 3.13.20 proves that for $m$ large both corner curves have $\nu^G = d_m \ge \rho$. Example 3.13.21 shows that the blowups of the corner curves alone can keep $\rho$ for ever. Volume 9, Section 3.15 reports the results and the computer tests.
- Theorem 3.13.20 and Example 3.13.21 have the Node lines of the map nodes SG0000005R and SG0000005S. The line `singularity` of `EDITION` now pins the map release 0.4.52.

## [0.4.44] - 2026-11-27

### Added

- Volume 0, Section 5.1 describes edition 0.4.44.
- Volume 7, Example 3.13.15 says which parts are proved in Lean, with the Node line of the map node SG0000005Q and the Lean name `Singularity.CornerRuns.cornerRun_of_charts`. The status text of Volume 9, Section 3.15 gives the Lean proof. The line `singularity` of `EDITION` now pins the map release 0.4.51.

## [0.4.43] - 2026-11-27

### Added

- Volume 0, Section 5.1 describes edition 0.4.43.
- Volume 7, Examples 3.13.10 and 3.13.11 have the Node lines of the map nodes SG0000005N and SG0000005P and the Lean names `Singularity.SurfaceRuns.surfaceRun_of_charts` and `Singularity.SurfaceRuns.cpRun`. The status text of Volume 9, Section 3.15 gives the Lean proofs. The line `singularity` of `EDITION` now pins the map release 0.4.50.

## [0.4.42] - 2026-11-27

### Added

- Volume 0, Section 5.1 describes edition 0.4.42.
- Volume 7, Example 3.13.15 has the Node line of the map node SG0000005M. The line `singularity` of `EDITION` now pins the map release 0.4.49.
- Volume 7, Section 3.13 now answers Question 3.13.13. Lemma 3.13.14 bounds the order of $G$ along a subvariety by the order of the whole log-Jacobian ideal. Example 3.13.15 is a run in the first case with $\tau_\rho = 1$ that takes the corners for ever and lies on no subvariety along which the order of $G$ is at least $\rho$, for each $p$ and each $n \ge 3$. So Hypothesis 3.13.12 (H4') is false. Remark 3.13.16 gives a run of the same type in the second case, and Question 3.13.18 states the corrected form with curves in the divisor. Volume 9, Section 3.15 reports the result as Lemma 3.15.6 and Example 3.15.7.

### Changed

- The introductions of Volumes 7 and 9 and the status text of Volume 7, Hypothesis 3.12.5 now give the new result. The introduction of Volume 7, Section 3.13 now gives the correct numbers of Hypothesis 3.13.12 and Question 3.13.13.

## [0.4.41] - 2026-11-26

### Added

- Volume 0, Section 5.1 describes edition 0.4.41.
- Volume 7, Section 3.13 is new. It defines the order of $G$ along a subvariety without a choice of coordinates, proves the second half of the hypothesis H4 in each dimension and the whole hypothesis for $n = 2$, and shows that the first half is false for $n = 3$. It gives Example 3.18 of Cossart and Piltant in the setting of the chapter, and it states the hypothesis H4' for subvarieties of positive dimension. Volume 9, Section 3.15 reports the result. Both cite the new paper key Chr79 of the map.

### Changed

- The map is at the release 0.4.48.
- Volume 7, Section 3.12 tells which parts of Hypothesis 3.12.5 Section 3.13 proves and which part is false.

## [0.4.40] - 2026-11-26

### Added

- Volume 0, Section 5.1 describes edition 0.4.40.
- Volume 5, Chapter 5 is new. It describes the programs toward local uniformization and resolution in dimension at least 4 in characteristic $p$, and it tells for each claim if it is a theorem, an announcement or open (tamnd/singularity-handbook#242). It cites the new paper keys Hir77, Hir03, Hir05, Hir17, Kuh00, Cut99, CP04, Cut24 and San17 of the map (tamnd/singularity-handbook#243).

### Changed

- Volume 1 gives the Lean names of eight statements (tamnd/singularity-handbook#238).
- Volume 2 gives the Lean names of the algebraic parts of Lemma 2.1.4, Corollary 2.1.5, Lemma 2.3.2, Proposition 2.4.1, Lemma 3.2.2 and Examples 2.3.4, 2.4.2, 3.2.8 and 3.3.9, at the origin of affine space. Volume 5 gives the Lean name of Lemma 1.1.1 (tamnd/singularity-handbook#241).
- Volume 8 has a second textbook pass with worked examples, and a referee pass that corrects ten groups of overclaims and wrong citations (tamnd/singularity-handbook#239, tamnd/singularity-handbook#240).

## [0.4.39] - 2026-11-26

### Added

- Volume 0, Section 5.1 describes edition 0.4.39.

### Changed

- Volume 3 gives the Lean names of Lemmas 1.1.3, 1.2.2, 1.4.2 and 3.1.1, Proposition 1.2.5, Corollaries 1.3.3 and 1.3.5, and the last claim of Corollary 2.2.4. With this edition, all claims of Corollary 2.2.4 are in Lean (tamnd/singularity-handbook#236).

## [0.4.38] - 2026-11-26

### Added

- Volume 0, Section 5.1 describes edition 0.4.38.

### Changed

- Volume 7, Section 3.11 and Volume 9, Section 3.13 describe the Lean check of Example 3.11.2 (Example 3.13.2 of Volume 9), `Singularity.KangarooExample.kangarooExample` (tamnd/singularity-lean#158, release v0.4.33). It checks the two steps where $\rho = 2$ stays, the cases of $P_0$, $P_1$ and $P_2$, and the values $1, 2, 1$ of $\tau_\rho$. The Node line of SG0000005C gives the Lean name, and the map gives it the status "proved" (tamnd/singularity#245).

## [0.4.37] - 2026-11-26

### Added

- Volume 7, Section 3.12 asks whether each run of point blowups where $\rho$ stays is finite. Example 3.12.2 proves by hand that the run of $g_k = x^4 y^{2k+1} + x^2 y^{3k+1} z^3$ with $p = 2$ and the divisor $\{y\}$ does not end, since it follows the $y$-axis, along which the order is $\rho = 4$. Remark 3.12.3 gives the point $x^p y$ that repeats for each $p$. The first form of the hypothesis H4 asked that each infinite run follows a formal curve along which the order of $\widetilde\Theta(G)$ is $\rho$. The section reports the tree tests `inv38` and `inv38b` (tamnd/singularity#245).
- Volume 7, Example 3.12.4 proves by hand that the run of $g_k = x^{5+3k} y^2 z^3 + x^{10+3k} y^3 z^2$ with $p = 2$ and the divisor $\{x, z\}$ does not end, although it starts at an isolated point of the locus where $\rho \ge 3$. It follows the $x$-axis, along which the order of $G$ is $3$ and the order of $\widetilde\Theta(G)$ is $2$. Remark 3.12.6 shows that no formal curve has the order $3$ of $\widetilde\Theta(G)$. The section reports the test `inv39` and the tree tests with isolated centers, with their limits (tamnd/singularity#245).
- Volume 9, Section 3.14 reports the result of the milestone S7.18 so far.
- Volume 1 has worked examples and new proofs: Propositions 1.2.10, 3.3.15 and 5.3.8, and Examples 1.2.11, 1.8.19, 1.10.7, 1.10.8, 2.5.9, 2.5.10, 3.3.16 and 5.3.9 (tamnd/singularity-handbook#226).
- Volume 3 has new statements and examples on rank, centers, the Zariski-Riemann space and extensions: Lemmas 1.2.6 and 3.1.5, Propositions 1.5.5 and 3.1.6, and Examples 1.2.7, 1.4.5, 1.4.6, 1.5.6, 1.6.7 to 1.6.9, 2.4.5, 3.1.7 and 3.2.6. The fundamental inequality has a full proof in rank at most 1 (tamnd/singularity-handbook#225).
- Volume 4 has new results on rational singularities and Lipman's process (Proposition 2.1.9, Corollary 2.1.10, Lemma 2.2.5, Proposition 2.2.6), a table of the steps of Lipman's proof, the resolution of A_n, D_4 and E_6 with examples in small characteristic, and a full proof of embedded resolution of curves on a smooth surface (Theorem 3.1.8) with Example 3.1.10 (tamnd/singularity-handbook#229).
- Volume 0, Section 5.1 describes edition 0.4.37.

### Changed

- Volume 7, Hypothesis 3.12.4 (H4) is now Hypothesis 3.12.5, and it asks for $G \in I_\gamma^\rho$ along the formal curve $\gamma$ of an infinite run. The first form asked for $\widetilde\Theta(G) \subseteq I_\gamma^\rho$, and Example 3.12.4 shows that it is false. The paragraph "What H4 gives" now takes the centers in the locus of the order of $G$, with $\rho$ as a second entry. The statement that a run from an isolated point of the locus of $\widetilde\Theta(G)$ is finite was not correct, and it is removed.
- Volumes 3, 5, 6 and 8 give the Lean names of Volume 3, Lemmas 1.6.5 and 2.3.1, Volume 5, Lemma 2.1.3, Volume 6, Lemma 3.2.10, and Volume 8, Lemma 1.3.1, Proposition 3.1.1 and Lemma 3.2.2 (tamnd/singularity-handbook#227, #231).
- Volume 1 corrects Lemma 1.5.5 (the module must be nonzero), and proves the bounds on projective dimension in Lemmas 1.6.2, 1.6.4 and 1.6.6 (tamnd/singularity-handbook#226).
- Volume 3 corrects the claim of Example 1.6.6 on the centers of the arc valuation (tamnd/singularity-handbook#225).
- Volume 4 corrects Proposition 2.1.9, the remark on transversal intersections, and Example 2.3.13, and it names the forms of D_4, E_6 and E_8 in characteristics 2 and 3 that it does not treat (tamnd/singularity-handbook#230).

## [0.4.36] - 2026-11-26

### Added

- Volume 0, Section 5.1 describes edition 0.4.36.

### Changed

- Volume 3, Corollary 2.2.4 gives the Lean name for the claim that $Kv$ is finitely generated (tamnd/singularity-lean#153), and the paragraph after the proof describes the Lean proof. Corollary 2.1.3 gives the Lean name for the claim that $f$ is finite. Volume 5, Section 2.2 says that the part of the corollary on $Kv$ is in Lean.
- `EDITION` pins the map at the release 0.4.44.

## [0.4.35] - 2026-11-26

### Added

- Volume 0, Section 5.1 describes edition 0.4.35.
- Volume 7, Section 3.11 describes the Lean proof that Conjecture 3.11.3 is false, `Singularity.KangarooCounterexample.not_kangarooPathConjecture`, and how it uses Lemma 3.11.4 for the two bounds on $\tau_\rho$.

### Changed

- Volume 9, Section 3.13 gives the new map statuses: SG0000005D is refuted and SG0000005G is proved. The edition 0.4.34 said that the map has no status for a false statement. That was not correct.
- The Node line of SG0000005G gives the Lean negation, and the Node line of SG0000005D says that the negation is proved.
- `EDITION` pins the map at the release 0.4.43, which has the new statuses.
- Volume 6, Lemma 1.2.4 and Lemma 4.3.1, and Volume 4, Lemma 2.3.1 and Lemma 2.3.4 give their Lean names from tamnd/singularity-lean#151. Two new paragraphs in Volume 4, Section 2.3 say which parts are in Lean.
- Volume 6, Chapters 3 and 4 have corrections of definitions, claims and citations after a review (tamnd/singularity-handbook#219).

## [0.4.34] - 2026-11-26

### Added

- Volume 0, Section 5.1 describes edition 0.4.34.
- Volume 7, Section 3.11 proves Lemma 3.11.4: in the first case, $T_\rho$ is the intersection of the directrices of the forms $E_i F = r_i F + x_i \partial_i F$ for $i \in \Delta$. It proves Proposition 3.11.5: Conjecture 3.11.3 is true if $\tau_\rho$ at the start is at most $1$.
- Volume 7, Section 3.11 gives Example 3.11.6, a kangaroo path for $p = 2$ in three variables where $\tau_\rho$ goes down from $2$ to $1$. Thus Conjecture 3.11.3 is false. The section explains the mechanism, why the earlier tests did not find the example, and a longer path with three points of the second case.
- Volume 9, Section 3.13 gives the same results, and a new subsection explains what the counterexample means for the invariant of route R1.

### Changed

- The introductions of Volume 7, Chapter 3 and Volume 9, Chapter 3 say that the conjecture is false.
- Volumes 2, 4, 5, 6 and 8 have more full proofs and worked examples, and corrections of claims and citations after a review (tamnd/singularity-handbook#209 to tamnd/singularity-handbook#216).
- `EDITION` pins the map at the release 0.4.42, which has the new nodes.

## [0.4.33] - 2026-11-26

### Added

- Volume 0, Section 5.1 describes edition 0.4.33.

### Changed

- Volume 3, Corollary 2.2.4, Corollary 2.1.3 and Lemma 2.1.2 give their Lean names. A new paragraph after the proof of Corollary 2.2.4 describes the Lean proof that the value group of an Abhyankar valuation is free. Volume 5, Section 2.2 now says that this part of the corollary is in Lean.

## [0.4.32] - 2026-11-26

### Added

- Volume 0, Section 5.1 describes edition 0.4.32.
- Volume 7, Section 3.11 follows a kangaroo path, a sequence of steps where $\rho$ stays that leaves the first case at a kangaroo point, goes through points of the second case, and comes back to the first case. Proposition 3.11.1 proves that $\tau_\rho$ does not go down along the points of the second case, and that the full codimension $\widetilde\tau$ at the end is at least $\tau_\rho$ at the start. Example 3.11.2 for $p = 2$ shows that $\tau_\rho$ can go down at the last step, and that the directrices at the start and at the end can be different. Conjecture 3.11.3 states that $\tau_\rho$ at the end is at least $\tau_\rho$ at the start. These are the nodes SG0000005B, SG0000005C and SG0000005D, for the milestone S7.17 (tamnd/singularity#231). The section also gives the random tests and a paragraph on the Lean proof.
- Volume 9, Section 3.13 gives the same result as the thirteenth research report of the milestone S7.

### Changed

- The introduction of Volume 7, Chapter 3, the introduction of Volume 9, Chapter 3, and Volume 7, Section 3.10 refer to the new results.
- `EDITION` pins the map at the release 0.4.39, which has the new nodes.

## [0.4.31] - 2026-11-26

### Added

- Volume 0, Section 5.1 describes edition 0.4.31.

### Changed

- Volume 6, Section 2.2 gives the passage from the base field to the decomposition field without the henselization (tamnd/singularity-lean#141).

## [0.4.30] - 2026-11-26

### Added

- Volume 0, Section 5.1 describes edition 0.4.30.
- Volume 7, Section 3.10 shows that the case of a point is its type. Lemma 3.10.1 proves that the order $\sigma$ of $\widetilde\Theta_0(G)$ is the residual order $d$ for each clean $g$, and Corollary 3.10.2 gives that the first case is the type $0$ and the second case is the type $1$. Theorem 3.10.3 proves that, at a step where $\rho$ stays and no component of the divisor leaves, $d$ does not go up, and $\tau_\rho$ does not go down if $d$ stays. So $d$ goes down by one at each step from the second case to the first case, and the triple $(\rho, d, \tau_\rho)$ does not get worse. These are the nodes SG00000059 and SG0000005A, for the milestone S7.16 (tamnd/singularity#225). The section also computes $d$ in Example 3.8.3, explains Example 3.2.6, lists the steps where the triple can get worse, and has a paragraph on the Lean proof.
- Volume 9, Section 3.12 gives the same result as the twelfth research report of the milestone S7, with the table of the combinations of the cases for $d$, $\tau_\rho$ and the triple.

### Changed

- Volume 5, Section 2.2 explains the choice of the monomial subfield of an Abhyankar valuation and its Lean names (tamnd/singularity-lean#138), and corrects the Lean status of Lemma 1.3.3 and Theorem 1.3.4.
- Volume 7, Section 3.7 corrects the sentence after Corollary 3.7.2. It said that both cases can occur if $\rho = d$. By Lemma 3.10.1 the point is then in the first case.
- The introduction of Volume 7, Chapter 3, the introduction of Volume 9, Chapter 3, Volume 7, Section 3.9, and Volume 9, Sections 3.6, 3.10 and 3.11 refer to the new results.
- Volume 4, Section 1.1 gives the Stacks tag 00NR for the regular quotients of a regular local ring.
- Volume 3, Section 4.2 cites Volume 6, Lemma 2.1.5 and its Lean name for the unique extension of a valuation to a purely inseparable extension.

## [0.4.29] - 2026-11-26

### Added

- Volume 0, Section 5.1 describes edition 0.4.29.
- Volume 7, Section 3.8 has the full codimension $\widetilde\tau$ of the directrix, with all of $\widetilde\Theta(G)$ in both cases. Theorem 3.8.4 proves that $\widetilde\tau$ does not go down at a step from the second case where $\rho$ stays, and Example 3.8.5 for $p = 2$ shows that it can go down at a step from the first case. These are the nodes SG00000057 and SG00000058, for the milestone S7.15 (tamnd/singularity#218). The section also has a paragraph on the Lean proof.
- Volume 9, Section 3.11 gives the same result as the eleventh research report of the milestone S7, with the table of the combinations of the cases for $\tau_\rho$ and $\widetilde\tau$.

### Changed

- The edition pins the map release 0.4.35, with the nodes SG00000057 and SG00000058 and their Lean proofs.
- The introduction of Volume 7, Chapter 3, the introduction of Volume 9, Chapter 3, and Volume 9, Section 3.10 refer to the new results.

## [0.4.28] - 2026-11-26

### Added

- Volume 0, Section 5.1 describes edition 0.4.28.
- Volume 7, Section 3.9 has Theorems 3.9.10 and 3.9.11. If $\rho$ stays, the old point is in the first case and no component of the divisor leaves, then the new point is in the first case, and $\tau_\rho$ does not go down. The theorems have no hypothesis on $p$. These are the nodes SG00000055 and SG00000056, for the milestone S7.14 (tamnd/singularity#209).
- Volume 9, Section 3.10 gives the same result as the tenth research report of the milestone S7, with the two kinds of steps where $\tau_\rho$ can go down.

### Changed

- The edition pins the map release 0.4.33, with the nodes SG00000055 and SG00000056 and their Lean proofs.
- Volume 7, Section 3.9 has a paragraph on the Lean proof of Theorems 3.9.10 and 3.9.11, and the list of the combinations of the cases says that a drop from the first case to the first case needs a leaving component. Volume 9, Section 3.9 refers to Section 3.10, and the introduction of Volume 9, Chapter 3 refers to Section 3.10.

## [0.4.27] - 2026-11-26

### Added

- Volume 0, Section 5.1 describes edition 0.4.27.
- Volume 7, Section 3.9 has Example 3.9.9, for $p = 3$ in three variables. Here $\rho$ stays, the old point is in the first case, $p$ divides $|r| + d$, and the new point is in the second case. So the hypothesis of Proposition 3.9.7 is necessary. This is the node SG00000054, for the milestone S7.13 (tamnd/singularity#208).
- Volume 9, Section 3.9 gives the same result as the ninth research report of the milestone S7, with the data of a test that records the divisor at each step.

### Changed

- The edition pins the map release 0.4.31, with the node SG00000054 and its Lean proof.
- Volume 7, Section 3.9 has a paragraph on the Lean proof of Example 3.9.9, the list of the combinations of the cases refers to Example 3.9.9, and the introduction of Volume 9, Chapter 3 refers to Section 3.9.

## [0.4.26] - 2026-11-26

### Added

- Volume 0, Section 5.1 describes edition 0.4.26.
- Volume 7, Section 3.9 has Proposition 3.9.7 and Corollary 3.9.8. If $\rho$ stays, the old point is in the first case and $p$ does not divide $|r| + d$, then the new point is in the first case, and $\tau_\rho$ does not go down. So Theorem 3.9.1 holds with no hypothesis on the new point. The section also lists the combinations of the cases where $\tau_\rho$ can go down. These are the nodes SG00000052 and SG00000053, for the milestone S7.12 (tamnd/singularity#201).
- Volume 9, Section 3.8 gives the same result as the eighth research report of the milestone S7, with a table of the combinations and the data of a test of sequences of blowups.

### Changed

- The edition pins the map release 0.4.29, with the nodes SG00000052 and SG00000053 and their Lean proofs.
- Volume 7, Section 3.9 has a paragraph on the Lean proof of Proposition 3.9.7 and Corollary 3.9.8, and the introduction of Volume 9, Chapter 3 refers to Section 3.8.

## [0.4.25] - 2026-11-26

### Added

- Volume 0, Section 5.1 describes edition 0.4.25.
- Volume 7, Section 3.9 has Examples 3.9.5 and 3.9.6, for $p = 2$ in five and four variables. In each one $\rho$ stays, both points are in the first case, $p$ divides $|r| + d$, and $\tau_\rho$ goes down. So the hypothesis of Theorem 3.9.1 is necessary. This is the node SG00000051, for the milestone S7.11 (tamnd/singularity#198).
- Volume 9, Section 3.7 gives the same result as the seventh research report of the milestone S7, with what it means for route R1.

### Changed

- The edition pins the map release 0.4.27, with the node SG00000051 and its Lean proof.
- Volume 7, Section 3.9 and Volume 9, Section 3.7 give the Lean names of tamnd/singularity-lean#128 for Example 3.9.5, and Section 3.9 has a paragraph on the Lean proof of the example.
- Volume 7, Section 3.9 no longer says that the case where $p$ divides $|r| + d$ is open. It explains where the proof fails in the examples, and why a definition of $T_\rho$ with $\widetilde\Theta(G)$ in the first case does not help.
- Volume 9, Section 3.6 and the introductions of Volume 7, Chapter 3 and Volume 9, Chapter 3 refer to the new result.

## [0.4.24] - 2026-11-26

### Added

- Volume 0, Section 5.1 describes edition 0.4.24.
- Volume 7, Section 3.9 proves that the codimension $\tau_\rho$ of the directrix of the log-Jacobian order does not go down at a point where $\rho$ stays and both points are in the first case, if $p$ does not divide $|r| + d$ (Theorem 3.9.1). Lemma 3.9.2 gives $\Phi_i = r_i F$ for the indices with $v_i \ne 0$, and Lemma 3.9.3 gives the exact weak transforms of the elements $r_i G + x_i \partial_i G$ with $v_i = 0$ and of the Euler element. Example 3.9.4, for $p = 2$, shows that the weak transform of an element of $H(g)$ need not be in $H(g'_c)$. This is the node SG00000050, for the milestone S7.10 (tamnd/singularity#193).
- Volume 9, Section 3.6 gives the same result as the sixth research report of the milestone S7, with what it does not give.
- Volume 7, Section 3.9 and Volume 9, Section 3.6 give the Lean names of tamnd/singularity-lean#126, and a subsection on the Lean proof. The Lean theorem assumes $\rho = d$ in the place of the first case at the old point, and Section 3.9 shows that the two hypotheses are equivalent.

### Changed

- The edition pins the map release 0.4.25, with the node SG00000050 and its Lean proof.
- Volume 7, Section 3.8 and Volume 9, Section 3.5 no longer say that the forms of the weak transforms lie in the span of the new forms in the cases from the first to the first. A larger test found 17 points of 2,583 where this is false. Both sections now refer to the new sections.

## [0.4.23] - 2026-11-25

### Changed

- Volume 6, Section 2.2 gives the Lean names of the passage from the decomposition field to the inertia field (tamnd/singularity-lean#124).
- Volume 6, Chapter 2 has the Lean names of tamnd/singularity-lean#123. Proposition 2.1.4 (a Galois extension of degree $p^r$ in characteristic $p$ is a tower of Artin-Schreier steps) has its Lean line. Section 2.2 has a new subsection on the induction on the degree in Steps 3 and 4 of Proposition 2.2.1: the Lean library proves it with the step of degree $p$ as an explicit hypothesis, and it does not prove this hypothesis or Proposition 2.2.1. The introduction of Volume 6 says this.
- Volume 5, Section 2.2 has a new subsection on the case of one extension. Proposition 2.2.7 gives local uniformization over a monomial subfield when the residue field extension is separable of full degree, with a complete proof and the Lean name of tamnd/singularity-lean#121.

### Added

- Volume 0, Section 5.1 describes edition 0.4.23.
- Volume 7, Section 3.8 gives the codimension $\tau_\rho$ of the directrix of the log-Jacobian order. Proposition 3.8.2 says that $\tau_\rho$ does not go down at a point where $\rho$ stays if the new point is in the second case, and Example 3.8.3, for $p = 2$, shows that $\tau_\rho$ can go down from the second case to the first case. The Lean names are from tamnd/singularity-lean#122. This is the node SG0000004Z, for the milestone S7.9 (tamnd/singularity#173).
- Volume 9, Section 3.5 gives the same result as the fifth research report of the milestone S7, with what it does not give.

## [0.4.22] - 2026-11-25

### Added

- Volume 0, Section 5.1 describes edition 0.4.22.
- Volume 7, Section 3.7 gives the points where the log-Jacobian order $\rho$ stays under a point blowup. Theorem 3.7.1 says that they lie in the directrices of the initial forms of the elements of order $\rho$ of $\widetilde\Theta_0(G)$ or of $\widetilde\Theta(G)$, Corollary 3.7.2 says that $\rho$ goes down if these directrices meet only in $0$, Corollary 3.7.3 gives the case of the initial form of $G$, and Example 3.7.4 shows that the first case is false with $\widetilde\Theta(G)$. The Lean names are from tamnd/singularity-lean#119. This is the node SG0000004X, for the milestone S7.8 (tamnd/singularity#164).
- Volume 9, Section 3.4 gives the same result as the fourth research report of the milestone S7, with what it does not give.

### Changed

- `EDITION` now pins the map at 3256549, the release 0.4.22 of the map, with the nodes SG0000004X, SG0000004Y and SG0000004Z.
- Volume 5, Section 1.3 has the Lean name of tamnd/singularity-lean#118: the existence of an étale generator in the case $f = [K : K_0]$, with a separable residue extension. The general case has no Lean proof.
- Volume 5, Section 1.3 has the Lean names of tamnd/singularity-lean#116: the lemma of Euler (Lemma 1.3.1), the étale generator (Definition 1.3.2), the first part of Lemma 1.3.3 and the lifting theorem (Theorem 1.3.4). The second part of Lemma 1.3.3 is now the node SG0000004Y of the map, with no Lean proof.

## [0.4.21] - 2026-11-25

### Changed

- `EDITION` now pins the map at d89d32f, the release 0.4.21 of the map, and Volume 0, Section 5.1 describes edition 0.4.21.
- Volume 3, Section 3.3 gives the Lean lines of Lemma 3.3.48 to Theorem 3.3.52, the finite chain criterion of MacLane-Vaquié, now that the records of the map have the names of tamnd/singularity-lean#115. Definition 3.3.47 also gives `Singularity.MuDvd`. The introduction of Volume 3 and the Lean notes of Section 3.3 no longer say that the records do not have these names.

- Volume 3, Section 3.3 adds the finite chain criterion of MacLane-Vaquié. Definition 3.3.47 states key polynomials for a valuation with any support. Theorem 3.3.51 proves that finitely many steps of MacLane-Vaquié reach $\nu$ if and only if $\nu$ has a key polynomial, for any value group and support, and Theorem 3.3.52 gives part 4 in three cases, with Lemmas 3.3.48 to 3.3.50. The proofs follow tamnd/singularity-lean#115. Part 4 of Theorem 3.3.5 no longer says that one needs limit augmentations along an infinite family. It now says that $\nu$ is the limit of a continuous family of one degree, and that $\nu$ has no key polynomial. The introduction of Volume 3 and Volume 0, Section 5.1 give the new status of part 4.

- Volume 5, Section 3.1 no longer says that Volume 4 proves the theorem of Lipman. Volume 4 gives the structure of the proof and cites the hard steps.
- Volume 4, referee fixes. The history in Section 3.1 now gives the hypotheses of each result: Zariski proved the resolution of algebraic surfaces in characteristic 0 [Zar39], without the claim on his method that we cannot confirm for that paper. Abhyankar proved the embedded resolution of surfaces in a nonsingular threefold over an algebraically closed field of characteristic $p > 0$, and threefolds over an algebraically closed field of characteristic $p > 5$ [Abh66]. The theorem of Lipman is for reduced excellent surfaces, the theorem of Cossart-Piltant [CP19] is for reduced separated quasi-excellent schemes, and the proof of Hironaka for excellent surfaces cites [Hir67b]. Lemma 1.1.6 writes $F'$ for the strict transform, so that the name no longer clashes with the homogeneous part $F_1$. Section 1.1 now says only that the blowup of a regular surface along a regular curve is an isomorphism. The introduction and the notes of Section 2.2 say what the records show for `Singularity.resolutionInDim_two`: it is planned, it has no Lean statement yet, and the bridge to the Lipman proof in AxiomMath/Stacks needs a review that is not done.

- Volume 3, referee fixes. The introduction said that nothing in the volume is proved in Lean. It now gives the Lean status of the records: the quasi-compactness of the Zariski-Riemann space, the Abhyankar inequality, parts 1 to 3 of MacLane-Vaquié and the results on part 4 up to Theorems 3.3.44 and 3.3.46, and Propositions 4.1.7 and 4.1.8, with the statements of Theorems 4.1.5, 4.2.1 and 4.2.2. It says that part 4 is proved for discrete values, not only for rank 1, and that Volume 5 proves more cases. Section 4.2 no longer says that the volume proves no local uniformization, and it cites [Tem13] without the theorem number that we cannot confirm. Section 4.1 lists the four facts of the fidelity file and points to the Lean proof of the monomial case in Volume 5. Section 3.3 no longer says that it only states the main theorem, and the intro of Chapter 3 writes $K(s)$ for the simple extension.

- Volume 6, referee fixes. Abhyankar's theorem now has its hypotheses: projective threefolds over an algebraically closed field of characteristic $p > 5$. The results of [CP08, CP09] are stated for quasi-projective varieties over a field $k$ with $[k : k^p] < \infty$. Section 1.1 now says what [Kol20] and [BMP20, Proposition 2.14] prove, and that neither is an embedded resolution. In Section 2.2, local uniformization is the condition (LU) of [CP19, Section 4.1], Step 3 gets local uniformization for $K^{\mathrm{sep}}$ from Step 4, Step 4 no longer calls $K^r/F^r$ totally ramified, the claim on immediate steps and [CP19, Remark 4.11] is restricted to the Galois steps, and the local ring $A_P$ at a non-maximal prime has dimension at most 2. Section 4.1 gives the scope of [CP19, Remark 1.7] correctly, and Section 4.2 says that Step 4 of [CP19] uses principalization in dimension 3 [CP19, Proposition 4.4]. The introduction now says which Lean names are proofs and which are statements only.

## [0.4.20] - 2026-11-25

### Changed

- `EDITION` now pins the map at b2b76e2, the release 0.4.20 of the map, and Volume 0, Section 5.1 describes edition 0.4.20.
- Volume 5, Sections 1.4 and 2.1 have the Lean names of tamnd/singularity-lean#113: parts 1 and 2 of Lemma 2.1.2, of Corollary 2.1.6 and of Lemma 1.4.2 except its last claim. Corollary 2.1.6 now says that its local uniformization is over $k$, not over $k(y)$, and why the proof of Theorem 2.2.1 needs this form. Section 2.1 gives the Lean proof of parts 1 and 2 of Lemma 2.1.2.

- Volume 5, Section 2.1 has the Lean names of tamnd/singularity-lean#111: the lattice lemma in each rank (Lemma 2.1.4), the monomial case for value groups of each rank (Theorem 2.1.5), and part 3 of Lemma 2.1.2. A second proof of Lemma 2.1.4 follows the Lean proof: induction on a convex subgroup, Lemma 2.1.8 on the archimedean complement, and a shear. The notes of Section 2.1 and the introductions of Volume 5 and of its Chapter 2 now say what the library proves.

- Volume 0, referee fixes. Section 5.1 now gives the current Lean status of the results that its first summary names: the bound of Moh for a point blowup and the claim on the graded algebra of MacLane-Vaquié have Lean proofs, part 4 of MacLane-Vaquié has a Lean proof for discrete values of rank 1 and for nonzero support but not for support 0 with values that are not discrete, the theorems of Zariski and Abhyankar on local uniformization have no Lean statement, and Proposition 4.1.8 of Volume 3 and Corollary 2.1.10 of Volume 5 have Lean proofs. The summary of S1 is in the past tense, a dangling label is fixed, and the note on $\omega$ in edition 0.4.18 says that it needs an algebraically closed field. Section 2.4 states maximal contact in the right coordinates, describes the residual order and the bound of Moh for $z^q + g$, and says that the cycle of Hauser-Perlega is for $z^{p^3} + g$. Section 2.2 names the core problem P1, the table of Section 2.3 says where Abhyankar needs an algebraically closed field, and Section 2.3 explains how the Lean statement of the theorem of de Jong differs from Theorem 2.3.5. Section 4.1 corrects the volumes of the tiers T3, T5 and T6, and Section 4.2 marks `Singularity.WeightedInvariantCharP` as planned. Sections 2.1 and 3.1 add Nakayama's lemma and the Noetherian hypothesis.

## [0.4.19] - 2026-11-25

### Changed

- `EDITION` now pins the map at 8b7a2d5, the release 0.4.19 of the map, and Volume 0, Section 5.1 describes edition 0.4.19.
- Volume 5, Section 2.1 has a new subsection on the case of rank 1, with the Lean names of tamnd/singularity-lean#110: the lattice lemma in rank 1 (Lemma 2.1.8) in the dual form with cones, local uniformization of a monomial valuation from the conclusion of the lattice lemma (Proposition 2.1.9), and the monomial case for value groups of rank 1 (Corollary 2.1.10). The notes of Section 2.1 and the introductions of Volume 5 and of its Chapter 2 now say what the library proves.

## [0.4.18] - 2026-11-25

### Added

- Volume 9, Section 3.2, the second report of the milestone S7: the end case of the log-Jacobian route. At a point with $\rho = 0$ the equation is binomial after a change of the formal coordinates. The section gives the Lean proof of the first part and what the result does not give.
- Volume 9, Section 3.3, the third report of the milestone S7: the invariant $\omega$ of Cossart and Piltant is the residual order $\rho$ of the log-Jacobian ideal for the equations $z^p + g$ over a perfect field, so it does not depend on the coordinates and does not go up under the blowups of Section 3.1 without condition (E). The section gives the Lean proof of parts 1 and 3 and what the result does not give.

### Changed

- The introduction of Volume 3 now says that Chapter 3 proves parts 1 to 3 of the theorem of MacLane-Vaquié, and part 4 for discrete values of rank 1 and for nonzero support. It cites part 4 only for support 0 with values that are not discrete.
- The introduction of Volume 9, Chapter 3 now gives Sections 3.2 and 3.3.
- Volume 7, Section 3.6 now gives the Lean names of tamnd/singularity-lean#107 for Proposition 3.6.1, Corollary 3.6.3 and Example 3.6.4. Corollary 3.6.2 has no Lean proof.
- Volume 7, Proposition 3.5.1 now gives the Lean names of tamnd/singularity-lean#100, and the subsection on the Lean proof says which steps use that $F$ is clean.
- The edition is 0.4.18, with the map at tamnd/singularity@1fdcc3c, the release 0.4.18 of the map. This map has the Lean fields of SG0000004S and SG0000004T. Volume 0, Section 5.1 describes edition 0.4.18.
- Volume 3, Section 3.3 has a new subsection on the chain of MacLane-Vaquié with limit steps (Definition 3.3.37 to Theorem 3.3.46), with the Lean names of tamnd/singularity-lean#109. A round in one degree uses the complete family of all monic polynomials of this degree. Either $\nu$ is the limit of a chain of ordinary and limit steps, or $\nu$ is the limit of a continuous family over a valuation of the chain. For $\nu$ with nonzero support, a finite chain ends with $\nu$, for any values. Theorem 3.3.5 and the text on part 4 now say what is proved and what is not.

## [0.4.17] - 2026-11-25

### Changed

- `EDITION` now pins the map at 56bd1ff, the release 0.4.17 of the map, and Volume 0, Section 5.1 describes edition 0.4.17.
- Volume 8, referee fixes. A trait is now the spectrum of a complete discrete valuation ring, as in [dJ96, 2.12]. In Example 2.1.6 the chart of $u$ now has $v = u^{n-1} t'^n$. Step 6 of Section 2.3 now defines the open set $U$ by the smoothness of $f$ at each point of the fibre, and it proves that $U$ is open and contains the generic point, so no generic flatness is needed. Section 2.3 now says that de Jong cites the finite étale Stein factorization in [dJ96, 4.12] and does not prove it. Section 2.4 applies the flattening of [dJ96, 2.19] to proper morphisms, not projective ones. Section 1.2 now refers to Theorem 2.2.2 for stable reduction and quotes the introduction of [dJ96] correctly. The introduction of Section 1.3 now asks that the alteration is finite for the trace splitting. Section 3.2 now names the log étale desingularization in Step 3 of the sketch and drops an announcement claim that we could not check. The introductions of the volume and of Chapter 4 now say that SG0000001K has the Lean statement `Singularity.deJongAlteration` with no proof, and they mention `Singularity.IsAlteration`.
- Volume 6, Chapter 2, Lean names for the steps of degree $p$ in the reduction of Cossart-Piltant. Lemma 2.1.1, Lemma 2.1.2, Theorem 2.1.3 (Part 2), Lemma 2.2.2 and Lemma 2.3.1 now give the Lean names of singularity-lean PR #105. The new Lemma 2.1.5 in Section 2.1 states and proves that a valuation ring has exactly one extension to a purely inseparable extension, and that the tower of Lemma 2.1.2 can be chosen with each $\theta_i$ in this extension. Proposition 2.2.1, the reduction itself, still has no Lean proof.
- Volume 5, referee fixes. Section 1.2 now defines the sets $I$ and $J$ in the proof of Lemma 1.2.4 before the case split, and Proposition 1.2.5 now treats the case where $p$ is associate to $y$. Section 1.4 no longer says that all known proofs in dimension at most 3 go through local uniformization, and it now calls [NS14] a reduction, not a proof. Section 2.1 cites the theorem of Hölder as [ZS2, Chapter VI] without a section number. Section 4.2 now states Conjecture 2.3.1 for valuations trivial on $k$, as in Volume 9, and gives Theorem 2.3.10 the planned Lean name `Singularity.exists_regular_p_alteration` of node SG0000001N. The mentions of the defect now give the planned Lean name `Singularity.Valuation.defect` of node SG00000010.
- Volume 2, referee fixes. Section 1.1 now says that the morphism of Theorem 1.1.6 is birational when $I$ is nonzero on each component, and that the divisor in part 2 of Theorem 1.1.7 may have multiplicities. Section 1.2 now cites Example 1.2.2 to Section "Order reduction for ideals" of [Kol07, Chapter 3]. Section 1.3 now cites the Whitney umbrella to Section "What is a good resolution algorithm?", calls the cusp a classical example, and gives Kollár's conclusion from the umbrella: the rough invariant gives the right center. Lemma 3.3.3 (2) now removes the center from $E|_S$ only when it is a component of $E|_S$, and Step A of Theorem 3.3.5 gives Kollár's reason for the cited fact on simple normal crossings.
- Volume 1, referee fixes. Citations to [Mat] whose theorem numbers were not sure now cite the section only (Sections 13, 16, 24 and 26). Proposition 1.10.1 now cites [AM69, Theorem 11.22]. The Krull intersection theorem now refers to Corollary 4.1.8, and Section 2.3 cites [Stacks] for Nagata rings without a tag number. Section 1.7 now says that an excellent ring is J-2 by definition. Section 1.8 now names the rings that Grothendieck proved to be excellent. Section 2.3 now defines a Japanese ring correctly. The proof of Theorem 3.3.13 now gives the formula for $\chi_R(n)$ only for $n \ge 1$. Section 5.2 now gives a correct example of a regular algebra over an imperfect field that is not smooth. The introduction of Chapter 5 now says that resolution fails for some schemes of finite type over a ring that is not excellent. Theorems 4.4.7 and 6.4.7 and Example 6.2.7 now give the planned Lean names of their nodes.
- Volume 0, Sections 2.4 and 2.5 now mark `Singularity.exists_regular_not_smooth` of SG0000000C as planned. The library does not have this name.

## [0.4.16] - 2026-11-25

### Added

- Volume 7, Section 3.5, the end case of the log-Jacobian ideal. Proposition 3.5.1 says that $\rho = 0$ if and only if the equation is of type 0 or of type 1. Theorem 3.5.3 gives the normal forms $z^p + x^r$ and $z^p + x^r x_j$ over $K[[x]]$, so the equation is binomial. Example 3.5.2 shows why the proposition needs a clean $F$.
- Volume 7, Section 3.6, the invariant $\omega$ of Cossart and Piltant. Proposition 3.6.1 says that $\omega = \rho$ for the equations $Z^p + f$ over a perfect field. Corollary 3.6.2 gives the independence of $\omega$ from the well adapted coordinates. Corollary 3.6.3 says that $\omega$ does not go up under a point blowup and under the blowup of a center with (H1) and (H2), in each dimension and without condition (E). Example 3.6.4 is a Hironaka-permissible blowup at which $\omega$ goes up from $2$ to $3$.

### Changed

- Volume 3, referee fixes. Section 3.3 now says that MacLane proved part 4 of Theorem 3.3.5 when $\nu$ is also discrete of rank 1, and it gives the Lean condition on $\gamma$ in additive notation. Sections 1.2, 1.5, 2.1, 3.1 and 3.2 cite [ZS2] and [Kuh-book] without the section, chapter and theorem numbers that the text cannot confirm. Section 2.3 has a small fix of wording.
- Volume 0, Section 2.3 now gives the Lean statement `Singularity.deJongAlteration` of SG0000001K, with no proof, in the place of the old planned name.
- Volume 8, Sections 1.1, 1.2 and 4.1: the Lean lines of the alterations. Definition 1.1.1 is `Singularity.IsAlteration`, and Lemmas 1.1.2, 1.1.6 and 1.1.15 point to the Lean lemmas for the parts that the library proves. Theorem 1.2.1 and Corollary 1.2.2 point to the Lean statement `Singularity.deJongAlteration`, which has no proof.
- Volume 9, referee fixes. Theorem 2.3.5 now assumes an excellent local ring and says that the Samuel slope is infinite if and only if $R_{\mathrm{red}}$ is regular [BBE25]. Theorem 2.3.3 now has the hypothesis of Knaf-Kuhlmann that the residue field is separable. Theorem 2.4.3 is now the theorem of Włodarczyk for étale locally binomial varieties. The text now says that the cycles of [HP19a] are for $q = p^3$, and not in the family $z^p + g$. The failures of [Abr25, Remark 5.9.3], the result of [Cut15], the sources [Kol20], [BMP20], [HP24], [TemD1], [TemD2], [HOST26], [MN26] and [AS22], and the description of the lab experiments E1, E2 and E4 now match the sources and the runs. The Lean lines of SG00000015, SG00000017, SG0000000C, SG00000010, SG0000001T, SG0000001C and SG0000001K now match the map and the library.
- Volume 3, Section 3.3 has the new subsection "The discrete case", after MacLane [Mac36]. Lemma 3.3.34 is the one point where the discreteness of the values of $\nu$ is used. Proposition 3.3.35 says that the values $\nu(\varphi_i)$ of an infinite MacLane chain with bounded degrees tend to $\infty$. Theorem 3.3.36 says that for a continuous family below $\nu$ each $f$ with $\nu(f) < \infty$ is stable, that support 0 gives no limit key polynomial, and that a limit key polynomial has $\nu(\varphi) = \infty$ and gives the limit augmentation $\nu$. The Lean proofs are in `Singularity/Valuation/MacLaneDiscrete.lean` of the Lean library.
- Volume 3, Section 3.3 has the new subsection "Key polynomials for the limit augmentation". Lemma 3.3.30 gives the criterion for divisibility by the limit key polynomial $\varphi$ in the limit augmentation $\mu' = [\mu_\infty; \varphi, \gamma]$. Theorem 3.3.31 proves that $\varphi$ is a key polynomial for $\mu'$, with no new hypothesis. Proposition 3.3.32 proves that each monic $\psi$ of degree $\deg \varphi$ with $\nu(\psi) \ge \nu(\varphi)$ is again a limit key polynomial. Theorem 3.3.33 proves that $[\mu_\infty; \varphi, \nu(\varphi)]$ agrees with $\nu$ up to degree $\deg \varphi$ if and only if $\varphi$ has the largest $\nu$-value among the monic polynomials of its degree, and gives one limit step of the chain in this case. The text says that the largest value is not proved to exist and that the full chain with limit steps is not built. The text gives the Lean names from tamnd/singularity-lean#99.
- The introduction of Volume 7, Chapter 3 now gives Sections 3.5 and 3.6.
- Volume 6, the remark after Definition 3.2.5 now refers to Volume 7, Section 3.6.
- `EDITION` now pins the map at 6f980c4, the release 0.4.16 of the map, and Volume 0, Section 5.1 describes edition 0.4.16.
- `EDITION` now pins the map at da3d7f5, which has the nodes SG0000004S and SG0000004T.
- Volume 4, referee fixes. The introduction now says that the text cites three steps of [Lip78], not two: the bound on $H^1$, the fact that the process reaches rational singularities, and the end of the process. Section 1.2 now says that a Noetherian domain whose normalization is not finite has no resolution (Proposition 2.2.2), and not that each ring that is not excellent has no resolution. Sections 1.1 and 3.1 cite the lemma of [Stacks] on regular quotients of a regular local ring without a tag number. Theorem 1.1.7 now gives the node SG0000003C. Section 2.2 no longer says that no step of the proof of [Lip78] uses the characteristic of a residue field, and its notes now say that the Lean library does not prove Theorem 2.2.1. Section 3.1 no longer says that a canonical embedded resolution glues for the local embeddings of a variety. It refers to the non-embedded theorem of [CJS20] instead.

## [0.4.15] - 2026-11-25

### Added

- Volume 9, Chapter 3, the research results. Section 3.1 is the first report of the milestone S7: the residual order of the log-Jacobian ideal does not go up under the blowup of a regular center that satisfies (H1) and (H2), and Example 3.1.2 shows that (H2) cannot be omitted. The section gives the statement, the proof, the Lean names of tamnd/singularity-lean#95 and tamnd/singularity-lean#96, what the result does not give, and its status.

### Changed

- The introduction of Volume 9 now gives Chapter 3.

- Volume 7, Theorem 3.4.5 and Example 3.4.6 now give the Lean names of tamnd/singularity-lean#96. A new paragraph after the proof of Theorem 3.4.5 gives the form of (H1) and (H2) in the Lean statement, with the factor $x^r$, and explains why it is the same as the form with $G$.
- The edition is 0.4.15, with the map at tamnd/singularity@475cea1, the release 0.4.15 of the map. This map has the Lean fields of SG0000004Q and SG0000004R.
- Referee fixes in Volume 6. Step 1 of the plan in Section 2.2 now cites [CP19, Propositions 4.6 and 4.8] for the reduction to complete local domains. Case 2 of condition (E), Definition 2.2.3, now also asks that $E$ lies in the locus $p = 0$ when $S$ has characteristic 0, as in [CP19, Definition 2.32]. Theorem 3.2.6 now says that the initial form of $h$ has no terms in $Z^1, \dots, Z^{p-1}$, and no longer says that $h$ is purely inseparable. The note after Theorem 3.2.7 now has $\delta \in \frac{1}{p!} \mathbb{N}$. The citations of Section 3.2 and Section 4.3 now give [CP19, Section 2.7], where $\omega$ is defined. The plan in Section 1.2, the list in Section 4.1 and the remarks after Theorem 3.2.6 and in Section 4.2 now give the hypotheses of [CP19, Theorem 3.13]: condition (E), $m = p$, $\omega > 0$ and a center of the first or the second kind. Moh's bound is now stated for point blowups, and its Node lines give `Singularity.moh_bound_holds`, which proves it. Example 2.3.4 now says hyperplane for $z = 0$ in $\mathbb{A}^4$.

## [0.4.14] - 2026-11-25

### Changed

- Volume 6 has the new Section 4.3, which reports the experiment E4 of the lab. It computes the invariants $\delta$, $\epsilon$, $\omega$ and $\iota$ of Cossart-Piltant on the random point blowups of the lab for $n = 3$ and $n = 4$ and $p = 2, 3, 5$. No step has $\omega$ or $\iota$ going up, and each increase of $\epsilon$ has the form of Theorem 3.2.6. The section proves the test for $\omega$ (Lemma 4.3.1), derives the point center case of Theorem 3.2.6 (Corollary 4.3.2), checks one step for $n = 4$ by hand (Example 4.3.3) and lists what the data does not show. The introductions of the volume and of Chapter 4 mention it.
- Referee fixes in Volume 2. Theorem 1.1.4 and the Notes of Section 1.1 no longer call embedded resolution the second main theorem of [Hir64]. The proof that resolution gives Theorem 1.1.5 now asks for an integral quasi-projective variety and the projective resolution of Theorem 1.1.3. The gluing example of Kollár in Section 1.1 has its missing hypotheses, and its last claim is attributed to Kollár. Section 2.4 says that Theorem 2.2.7 needs a perfect field and the theorem of Zariski-Nagata in characteristic $p$. Section 3.2 says that its blowup sequences take $E = \emptyset$, and the remark after Corollary 3.2.10 claims only the first center, formally. Section 3.3 says that the induction uses the functorial form of Theorem 3.3.10, which is cited. The titles of the sections of [Kol07, Chapter 3] are corrected.
- Volume 7, Section 3.4 now gives the Lean names of tamnd/singularity-lean#95 for Definition 3.4.1, Lemma 3.4.2, Theorem 3.4.3 and Lemma 3.4.4. Two new paragraphs explain the Lean form of Theorem 3.4.3 in $K[x]$, as two inclusions, and the Lean proof of Lemma 3.4.4, which reduces to a point blowup in the variables of the center. Theorem 3.4.5 and Example 3.4.6 have no Lean proof yet.
- The edition is 0.4.14, with the map at tamnd/singularity@1ddb7a8, the release 0.4.14 of the map. This map has the Lean field of SG0000004P and the runs of the experiment E4.

## [0.4.13] - 2026-11-25

### Changed

- Volume 7, Theorem 3.2.4 and Corollary 3.2.5 now give the Lean names of tamnd/singularity-lean#93. A new paragraph after the proof of Theorem 3.2.4 explains the Lean proof in $K[x]$. It uses divisibility by monomials in the place of the ideal $W$ and of unique factorization in $K[[x]]$.
- The edition is 0.4.13, with the map at tamnd/singularity@4352077, the release 0.4.13 of the map. This map has the Lean field of SG0000003N.

## [0.4.12] - 2026-11-25

### Added

- Volume 7, Section 3.4, "The log-Jacobian ideal under a blowup in a regular center", is new. It gives the ideal $\Theta_C$ of the log derivations tangent to a coordinate center $C$, the transformation law in the charts of the blowup of $C$ (Theorem 3.4.3), the bound for the order of an equimultiple weak transform (Lemma 3.4.4) and the non-increase of $\rho$ under the conditions (H1) and (H2) (Theorem 3.4.5). Example 3.4.6 shows that $\rho$ can go up when (H1) holds and (H2) fails. The proofs hold for each number of variables. The results have no Lean proof yet (tamnd/singularity#130).

### Changed

- The edition is 0.4.12, with the map at tamnd/singularity@8c6246d, the release 0.4.12 of the map. This map has the nodes SG0000004P, SG0000004Q and SG0000004R.

## [0.4.11] - 2026-11-25

### Added

- Volume 1, Corollary 6.3.7 is new: a polynomial in characteristic $p$ is a polynomial in $x_1^q, \dots, x_n^q$ if and only if each $\partial^{(\beta)}$ with $\beta \ne 0$ and $\beta_i < q$ kills it. The proof uses the theorem of Lucas in the form $\binom{qa + b}{b} \equiv 1 \pmod p$ for $b < q$. A new paragraph in Section 6.3 gives the Leibniz rule and the composition rule of the operators $\partial^{(\beta)}$.
- Volume 7, Remark 3.1.8 is new. It explains why the log-Jacobian ideal does not see the $q$-th powers for $q = p^e$ with $e \ge 2$, with the example $x^2 y^2$ for $p = 2$.

### Changed

- Volume 1, Section 6.3 and Volume 7, Proposition 1.1.4 now give the Lean names of tamnd/singularity-lean#91: the operators $\partial^{(\beta)}$, the agreement with the Hasse derivatives of Mathlib, the first step of the proof of Theorem 6.3.6 and the order criterion at a point. The notes of Section 6.3 now say which results of the section are in Lean.
- The edition is 0.4.11, with the map at tamnd/singularity@99f6d07, the release 0.4.11 of the map. This map has the nodes SG0000004M and SG0000004N, the Lean field of SG0000003M and the Lean name of SG0000000W.
- Volume 7, Section 3.2 now gives the Lean names of Definition 3.2.1, Lemma 3.2.2 and Theorem 3.2.3, from tamnd/singularity-lean#90. A new paragraph after the proof of Theorem 3.2.3 explains the Lean form in $K[x]$: two inclusions with the product $u$ of the factors $x_i + t_i$, which is a unit only in $K[[x]]$. Theorem 3.2.4 has no Lean proof yet.
- Review of Volumes 5 and 8. Volume 5, Examples 3.2.2 and 4.2.2 said that the resolution of one model, with Proposition 1.4.5, gives local uniformization. It gives a regular center over that model only, so the text now takes local uniformization from Proposition 3.1.2. Volume 8, Proposition 1.2.3 and Section 2.3 cited Chow's lemma from [Har, Exercise II.4.10], which assumes $X$ proper; they now cite [Stacks]. Volume 8, Section 2.4 referred to Proposition 2.4.5, which does not exist; it now refers to Proposition 2.4.3. Volume 8, Proposition 1.3.4 now says "no nonempty open subset". Volume 5, Section 4.2 now says that its Lean line for SG00000009 is the statement only. Volume 5, Section 4.1 now says that the proof of Temkin uses Berkovich analytic curves, not adic spaces. Volume 8, Section 3.3 no longer calls the theorem of Temkin the strongest known result toward resolution.

## [0.4.10] - 2026-11-25

### Added

- Volume 7, Chapter 3, "The log-Jacobian ideal", is new. Section 3.1 defines the ideal, proves that it does not change when a p-th power is added, and proves the dichotomy $d - 1 \le \rho \le d$ for a clean $F$ (Theorem 3.1.4). Section 3.2 proves the transformation law under a point blowup (Theorem 3.2.3) and proves that $\rho$ does not go up (Theorem 3.2.4). Section 3.3 gives the Newton criterion for $z^p + g$ (Theorem 3.3.3) and the mod $p$ Euler identity (Proposition 3.3.6). The Lean lines name the theorems of tamnd/singularity-lean#85, tamnd/singularity-lean#86 and tamnd/singularity-lean#87. Theorem 3.2.3 and Theorem 3.2.4 have no Lean proof yet.
- Volume 7, Chapter 4, "Multiplicities divisible by p", is new. Section 4.1 proves that the inseparable layer of a translation is rigid (Theorem 4.1.3) and gives the formula for $a_{p^e}$ (Proposition 4.1.4). Section 4.2 proves the lifting test for $z^q + g$ (Proposition 4.2.1).

### Changed

- The edition is 0.4.10, with the map at tamnd/singularity@11300a2, the release 0.4.10 of the map. This map has the nodes SG0000003E to SG0000003N of Volume 7 and the nodes SG00000040 to SG0000004K of Volumes 2, 5 and 8.
- Volumes 2, 5 and 8 have Node lines for the new nodes SG00000040 to SG0000004K of tamnd/singularity#123. Each line has the form `Node: TAG · Lean: none yet`, and the tags are in the `nodes` of their sections. Volume 8, Hypotheses 2.2.4 and 2.2.5 now have Node lines. Volume 2, Section 4.2 lists the results with a node and no Lean statement, and Volume 8, Section 4.1 lists the four new nodes of the volume.

## [0.4.9] - 2026-11-25

### Changed

- The edition is 0.4.9, with the map at tamnd/singularity@70120f9. The build workflow now builds all ten volumes. The releases 0.4.7 and 0.4.8 had no files for Volume 6, because the workflow did not build it.
- Volume 3, Theorem 4.2.2 now takes the finite set $S$ first, so that the extension $L$ depends on $S$, as in [Tem13] and in the Lean statement. Volume 9, Theorem 2.3.4 has the same correction. The old form, with one $L$ for all finite sets, was stronger than the theorem of Temkin.
- Volume 5, on local uniformization, is new, as a draft in four chapters. Chapter 1 proves the theorem of Abhyankar on quadratic sequences (Theorem 1.2.6), local uniformization for $k(x, y)$ over each field (Corollary 1.2.8), the lifting theorem along an étale generator (Theorem 1.3.4), the case of surfaces in characteristic 0 with a finitely generated value group (Corollary 1.3.6), the reduction to a larger ground field (Lemma 1.4.2), and the fact that a resolution gives local uniformization (Proposition 1.4.5), so that the theorem of Hironaka gives the theorem of Zariski. Chapter 2 proves the lattice lemma and the monomial case (Lemma 2.1.4 and Theorem 2.1.5), and the theorem of Knaf-Kuhlmann up to the generalized stability theorem [Kuh10] and facts on the henselization. Chapter 3 states the theorem of Abhyankar for surfaces, deduces local uniformization of surfaces over each field from the theorem of Lipman, proves the converse of the lifting theorem, and gives examples of the defect. Chapter 4 states the theorem of Temkin [Tem13], proves that it implies the Lean statement, and shows with the surface of Volume 4, Example 2.3.5, why it does not give the open case. Volume 3, Section 4.2 now says what Volume 5 proves.
- Volume 2, on resolution in characteristic 0, is new, as a draft in four chapters. Chapter 1 states the theorems of Hironaka (resolution, strong and embedded resolution, principalization in three forms and the functorial form), proves that principalization gives resolution, and works out curves, the cusp and the Whitney umbrella. Chapter 2 proves the lemmas on derivative ideals and transforms of marked ideals and the theorem on maximal contact, says exactly where characteristic 0 is used, and gives the example of Narasimhan in characteristic 2 with its Lean line. Chapter 3 proves the restriction theorem, the going-down and going-up theorems for the coefficient ideal, the formal uniqueness of maximal contact, the monomial case and the induction from order reduction to principalization, after [Kol07, Chapter 3]; it cites Kollár for tuning, the étale uniqueness and the globalization. Chapter 4 explains the Lean statement, its proof from Main Theorem I of the base, the checks, and the results of the volume that have no node.
- Volume 0, Theorem 2.3.5 now says that its Lean statement is planned. Volume 9, Section 2.3 now says that the theorem of Temkin does not give a Galois extension.
- Volume 7, Section 1.2 has the new subsection "The purely inseparable equation". The new Proposition 1.2.7 proves that for $f = z^q + F$ with $q = p^e$ and $F$ clean, over a ring of exponential characteristic $p$, the coordinate $z$ attains the characteristic polyhedron, no vertex $v \ne 0$ is solvable, and $\Delta(f; x) = \frac{1}{q} N(F)$ for a polynomial $F$. It has a complete proof, Example 1.2.8 with $p = q = 2$ and $F = x^3 + y^5$, and Remark 1.2.9 on what is not proved. The text gives the Lean names from tamnd/singularity-lean#83. Volume 6, Sections 3.1, 3.2 and 4.2, and Volume 9, Section 2.3, refer to the new proposition.
- Volume 3, Section 3.3 has the new subsection "Continuous families and limit augmentations". It constructs the limit augmentation of Vaquié [Vaq07] for a continuous family of augmentations of one degree. Definition 3.3.20 to Lemma 3.3.23 define the family, the stable polynomials and the limit $\mu_\infty$. Proposition 3.3.24 proves that $\mu_\infty$ agrees with $\nu$ on the stable polynomials, and that some polynomial is not stable exactly when the family does not reach $\nu$. Proposition 3.3.26 proves the properties of the limit key polynomials. Theorem 3.3.29 proves that the limit augmentation is a valuation with $\mu_i \le [\mu_\infty; \varphi, \nu(\varphi)] \le \nu$. The text says what part 4 of Theorem 3.3.5 still does not have. The text gives the Lean names from tamnd/singularity-lean#84.
- Volume 8, on alterations, is new, as a draft in four chapters: the theorem of de Jong with the definitions, the curve case and the limits of the theorem for resolution; the proof of de Jong, with the local computations of the blowups of semistable curves, the reductions and the induction by fibrations in curves, from the moduli of stable curves as the named Hypotheses 2.2.4 and 2.2.5 (Proposition 2.2.6 proves that the first implies the second); Galois alterations and the separable distillation of fields, the theorem of Gabber on alterations of degree prime to $\ell$ with the Sylow step, and the theorem of Temkin on alterations of degree a power of $p$; and a Lean plan with the nodes SG0000001K, SG0000001M and SG0000001N.

## [0.4.8] - 2026-11-25

### Changed

- The edition is 0.4.8, with the map at tamnd/singularity@7519db1.
- The intros of Volume 3 and of its Chapter 4 now say that Propositions 4.1.7 and 4.1.8 prove local uniformization in two easy cases.
- Volume 3, Section 3.3 has the new subsections "The choice of the key polynomial" and "The graded algebra of an augmentation". The key polynomial of a step of the chain is not unique, and the augmentation depends on the choice: Example 3.3.18 gives two choices with different augmentations. Proposition 3.3.15 proves that all key polynomials of the step have the same degree and are $\mu$-equivalent, Lemma 3.3.16 and Proposition 3.3.17 compare the augmentations, and the text says that there is no maximal choice in general [Vaq07]. Proposition 3.3.19 proves the claim of part 3 of Theorem 3.3.5 on the graded algebra, in the form with $\mu$-equivalence of the library. The text gives the Lean names from tamnd/singularity-lean#80.
- Volume 3, Section 4.1 has the new subsection "Divisorial valuations". The new Proposition 4.1.8 proves local uniformization for a valuation ring that is essentially of finite type over $k$, and for each valuation with $\operatorname{trdeg}_k K \le \operatorname{trdeg}_k \kappa_v + 1$, in particular for each divisorial valuation, in each characteristic. It has a complete proof and its Lean line, from tamnd/singularity-lean#81.

## [0.4.7] - 2026-11-25

### Changed

- Citations of Matsumura [Mat] are checked against sources that quote its theorem numbers. Volume 1, Sections 2.3 and 2.4 no longer cite [Mat, Section 33] for the finiteness of the normalization. They cite [Eis95, Corollary 13.13] and [Stacks, Tag 0335]. Volume 4, Section 1.1 says that [Mat, Theorem 14.2] gives Step 2 of Theorem 1.1.11, and it cites [Stacks, Tag 00NR] for the full statement. Volume 4, Section 3.1 cites Theorem 1.1.11 and [Stacks, Tag 00NR] for the same fact. Volume 1, Section 3.3 states the theorem of Hilbert and Serre in its form with the Poincaré series, and Section 1.6 states [Mat, Theorem 7.10] exactly. Volume 0, Section 2.1 cites [EGA4, Section 6.12] in the usual form.
- Volume 7, Section 1.4: Theorem 1.4.1 (Moh's bound) is now stated for a point blowup in the coordinates of the chart, over a field of characteristic $p$, with the second claim that $d' \le d$ if $q \nmid \operatorname{ord} F$. It has a complete proof with diagonal operators, the same as the Lean proof. The text gives the Lean names from tamnd/singularity-lean#78. The text no longer says that the theorem is not proved, and it says that blowups with larger centers are not treated.
- Volume 6, on threefolds in characteristic $p$, is new, as a draft in four chapters: the theorems of Abhyankar, Cutkosky and Cossart-Piltant and the plan of their proofs; the reduction to purely inseparable and Artin-Schreier equations of degree $p$; the characteristic polyhedron of Hironaka and the invariants of Cossart-Piltant, with examples computed by hand; and the places where the method uses dimension 3. Proposition 3.2.4 proves that cleaning gives the minimal polyhedron of $X^p + f$ over a perfect field, so that the invariant $\epsilon$ is the residual order of Volume 7.
- Volume 0, Section 5.1 says that Volume 6 is drafted.
- Volume 3, Section 3.3 has the new subsection "The chain of MacLane". It defines the MacLane chain of $\nu$ and proves its properties in Lemma 3.3.11, the theorem of MacLane for $\nu$ with discrete values in Theorem 3.3.12, and a criterion for a finite chain in Proposition 3.3.13, with complete proofs. Example 3.3.14 shows that the chain can be infinite, also for a nonzero support. The text now says that part 4 of Theorem 3.3.5 is proved without limit augmentations for $\nu$ with discrete values, and not in general. The text gives the Lean names from tamnd/singularity-lean#77.
- Volume 6 cites the works that the text names: [Abh56], [Abh59], [Cos87], [Cos92], [CP15], [Cut04], [Hir67b], [Moh96] and [Moh14].
- Volume 7, Section 1.3 said that changes of the $x$ coordinates that keep $E$ can change the residual order. This is false. The new Proposition 1.3.5 proves that the residual order, computed after cleaning, does not depend on these coordinates, as Volume 6, Proposition 3.2.4(5) says for $q = p$. The text gives an example in which the change of coordinates makes $F$ unclean. Definition 1.3.5 and Lemma 1.3.6 are now Definition 1.3.6 and Lemma 1.3.7. Section 1.4 no longer says that the Lean statement of Moh's bound may need a hypothesis on the coordinates.
- Volume 3, Section 3.3 has the new subsection "The step of MacLane". The new Lemma 3.3.9 is the inductive step of the chain of part 4 of Theorem 3.3.5, with a complete proof, and the new Lemma 3.3.10 is the first step. The text now says which parts of part 4 are proved and which are not. The text gives the Lean names from tamnd/singularity-lean#75.
- Volume 3, Section 3.3: the Lean line of Lemma 3.3.7 says that `Singularity.KeyPolynomial.map_mul_modByMonic` proves only the first claim, and it gives the short argument for the second claim.
- Volume 9, introduction of Chapter 1: Section 1.3 proves the step from integral to reduced varieties, in `Singularity.Reduction.reductionToIntegral`, so the text no longer calls it a named hypothesis.
- Volume 9, Section 1.2: the name `Singularity.Base.hironaka` does not exist in the library, so its Lean line is marked as planned.
- Volume 9, Section 1.3: five arrows in Lemma 1.3.5 and its proof had a tab character in place of `\to`.
- Volume 9, Section 1.5: P1 for $n \le 3$ holds over each field, so the text cites Theorem 2.1.4 and [CP19], and not only [CP08, CP09], which need a differentially finite field.
- Volume 9, Section 2.2: Kuhlmann introduced dependent and independent Artin-Schreier defect extensions [Kuh10b], and Kuhlmann-Rzepka extended them to mixed characteristic [KR23]. The criterion of [CKR25] is for Galois defect extensions of degree $p$ and uses the Kähler differentials of the extension of valuation rings.
- Volume 9, Section 2.3: the definition of local uniformization has the quantifier over the varieties $X$. Conjecture 2.3.2 is stated in characteristic $p$ and for the components of $X$, as in its Lean statement. The text no longer says that it is open in characteristic 0, where Hironaka's theorem proves the statement.
- Volume 1, review: the text now says that the openness of the regular locus is proved in Lean over each field (Theorem 1.9.5), in Sections 1.3, 1.7, 1.8, 2.5, 5.2 and 5.3 and in the introduction of Chapter 5. Theorem 5.2.3 has a Lean line for the case of a field. Section 1.1 proves the case $x \in \mathfrak{m}^2$ of its Lean paragraph and cites Chapter 3 for the Hilbert-Samuel polynomial. Section 1.2 states what [Stacks, Tag 00NQ] gives. Section 3.2 proves $\operatorname{ord}(fg) = \operatorname{ord} f + \operatorname{ord} g$ and says that it has no Lean proof yet. Section 4.4 corrects the example of a coefficient field that is not unique. Citations with a wrong number are corrected in Sections 1.6, 2.3, 2.4, 2.5 and 4.1.
- Volume 4, review: the introduction lists the Lean names of Chapter 3 as a fifth kind. Section 3.1 states the open set $U$ of the Lean statement as in `Singularity.IsEmbeddedResolution`: its complement consists of points of $X$ where $X$ is not regular. The Lean line of Definition 3.1.3 says that the Lean definition has no sequence of blowups, and the Lean name of the permissible closed point is given.

## [0.4.6] - 2026-11-24

### Changed

- Volume 3, Section 3.3 proves the first claim of part 3 of Theorem 3.3.5 in the new subsection "The first claim of part 3". The new Lemma 3.3.8 is the criterion for $\mu'$-divisibility. The text gives the Lean names from tamnd/singularity-lean#72.
- Volume 3, Section 4.1 has the new Proposition 4.1.7, local uniformization in transcendence degree at most 1 in each characteristic, with a proof in the affine form. The text gives the Lean names from tamnd/singularity-lean#73.
- Volume 0, Section 5.1 gives the new Lean proofs of Volume 3.
- `EDITION` has the version 0.4.6 and the commit of tamnd/singularity with the records of tamnd/singularity-lean#72 and tamnd/singularity-lean#73.

## [0.4.5] - 2026-11-24

### Changed

- Volume 3, Section 4.1 has the new Proposition 4.1.6, the affine form of local uniformization, with a proof. The new subsection "The Lean statements" gives the Lean names of tamnd/singularity-lean#69 and tamnd/singularity-lean#70. Volume 3, Section 4.2 tells how the Lean statements of Theorems 4.2.1 and 4.2.2 are written, and Volume 9, Section 2.3 tells how the Lean statement of Conjecture 2.3.2 is written. The Node lines of the nodes SG0000001E to SG0000001J give the Lean statements.
- Volume 3, Section 3.3 proves parts 1 and 2 of Theorem 3.3.5 with two new lemmas, the expansion criterion for $\mu$-minimal polynomials (Lemma 3.3.6) and the products in low degree (Lemma 3.3.7). It gives the Lean names of these results, from tamnd/singularity-lean#68.
- `EDITION` has the version 0.4.5 and the commit of tamnd/singularity with the Lean statements of local uniformization.

## [0.4.4] - 2026-11-24

### Changed

- Volume 3, Section 3.3 gives the Lean names of Lemma 3.3.2 and Definitions 3.3.3 and 3.3.4, from tamnd/singularity-lean#66. The new subsection "The Lean definitions" tells how the Lean definitions use $\mu$-equivalence in place of the graded algebra, and which parts of Theorem 3.3.5 have Lean proofs.
- `EDITION` has the version 0.4.4 and the commit of tamnd/singularity with the Lean definitions of the key polynomials.

## [0.4.3] - 2026-11-24

### Changed

- Volume 3, Section 1.5 gives the Lean names of Definition 1.5.1 and Theorem 1.5.3, from tamnd/singularity-lean#64, and it explains the Lean proof of Theorem 1.5.3 by ultrafilters.
- Volume 3, Section 2.1 gives the Lean names of Theorems 2.1.4 and 2.1.5, from tamnd/singularity-lean#63. The new subsection "The Lean proof" tells how the Lean statements are written.
- `EDITION` has the version 0.4.3 and the commit of tamnd/singularity with the Lean proofs of the Zariski-Riemann theorem and the Abhyankar inequality.

## [0.4.2] - 2026-11-24

### Changed

- Volume 4, Section 3.1 gives the Lean names of Definitions 3.1.1 to 3.1.3 and of Theorem 3.1.4, from tamnd/singularity-lean#61. The new subsection "The Lean statement" tells how the Lean statement of Theorem 3.1.4 is weaker than the theorem, and it names the two facts of the section that have Lean proofs. Volume 9, Section 2.1 and Volume 0, Section 5.1 give the new Lean name.
- `EDITION` has the version 0.4.2 and the commit of tamnd/singularity with the Lean statement of embedded resolution.

## [0.4.1] - 2026-11-24

### Added

- Volume 3, "Valuations", with four chapters at status drafted. Chapter 1 defines valuations and valuation rings, relates the rank to the prime ideals, proves the extension theorem of Chevalley (Theorem 1.3.2) and the quasi-compactness of the Zariski-Riemann space (Theorem 1.5.3, node SG0000000X), and computes the monomial and arc valuations of the plane. Chapter 2 proves the Abhyankar inequality (Theorem 2.1.5, node SG0000000Y) in the form for fields and in the local form of [Abh56], and it proves that the value group and the residue field are finitely generated in the case of equality. Chapter 3 gives the fundamental inequality, defines the defect (Definition 3.2.1, node SG00000010), proves that an extension without defect has best approximations, computes the Artin-Schreier extension with defect $p$ over the perfect hull of $\mathbb{F}_p((t))$, and defines key polynomials (Definition 3.3.3, node SG0000000Z) with the theorem of MacLane cited from [Mac36] and one MacLane chain computed by hand. Chapter 4 defines local uniformization, proves the reduction of Zariski to finitely many models (Proposition 4.1.2), and states the theorems of Zariski, Abhyankar, Cossart-Piltant (node SG0000001F), Knaf-Kuhlmann (node SG0000001E) and Temkin (node SG0000001G) with their sources.

### Changed

- The build workflow builds Volume 3.
- Volume 9, the introduction of Chapter 2 and Section 2.3 refer to Volume 3. Example 2.2.3 refers to Volume 3, Proposition 3.2.5, for the proof of its last statements.
- Volume 0, Section 5.1 describes Volume 3.
- `EDITION` has the version 0.4.1 and the commit of tamnd/singularity with the new papers on valuations.

### Fixed

- Volume 9, Section 2.1 tells that [CP08, CP09] need a base field that is differentially finite over a perfect subfield, and that [CP19] removes this hypothesis.
- The theorem headings of Volume 9, Chapter 2 use the hyphen form for the names of more than one author (Cossart-Piltant, Cossart-Jannsen-Saito, Knaf-Kuhlmann, Benito-Bravo-Encinas, Abramovich-Schober).
- Volume 3 cites [Vaq07], [Kuh10], [Kuh10b], [Zar44b] and [Zar39] with the new records of tamnd/singularity.

## [0.4.0] - 2026-11-24

### Added

- Volume 7, Section 1.4 has the subsection "Computations". It reports the runs of the experiments E1 and E2 of the lab (tamnd/singularity#72). Example 1.4.6 is a new failure of the bound of the proof of Moh for $p = 3$, found by the lab and checked by hand. Remark 1.4.7 gives the candidate secondary invariants that the lab tests, and the steps where each one goes up.

### Changed

- `EDITION` has the version 0.4.0 and the commit of tamnd/singularity with the lab. Volume 0, Section 5.1 tells that Volume 7 reports the lab and that the milestone S3 is complete.

## [0.3.3] - 2026-11-24

### Added

- Volume 4, Section 1.1 has the subsection "The blowup along a regular curve". Theorem 1.1.11 proves that a prime $P$ of a regular local ring $R$ with $R/P$ regular of dimension $\dim R - 1$ is generated by one element of $\mathfrak{m} \setminus \mathfrak{m}^2$. Corollary 1.1.12 proves that the blowup along such a subscheme is an isomorphism (node SG0000003D). Both have the Lean proofs of tamnd/singularity-lean#57, for the local ring and the chart.

### Changed

- Volume 7, Theorem 2.2.5 (the points of the same order lie in the directrix, node SG0000003B) has the Lean proof `Singularity.mem_directrix_of_ord_pointChart_eq` of tamnd/singularity-lean#55. Two new paragraphs describe the Lean definition of the directrix and the route of the Lean proof. Volume 0, Section 5.1 is changed to match.
- `EDITION` has the version 0.3.3 and the commit of tamnd/singularity at the release 0.3.2. Volume 0, Section 5.1 tells that Theorem 1.1.11 and Corollary 1.1.12 of Volume 4 have Lean proofs.

### Fixed

- Volume 7, Lemma 2.2.1 gives its Lean lemmas, and Corollary 2.2.3 states that it has no Lean proof yet. A new paragraph explains how the Lean proof of Theorem 2.2.2 uses the lemma. This removes two warnings of `shb check`.

## [0.3.2] - 2026-11-24

### Added

- Volume 4, "Resolution of surfaces", with three chapters at status drafted. Chapter 1 defines the blowup, computes the blowup of a regular surface at a closed point in each characteristic (Theorem 1.1.7, with the Lean results of Volume 1, Section 1.10), and proves that a normal excellent surface has finitely many singular points. Chapter 2 states the theorem of Lipman (Theorem 2.2.1, node SG0000001B), proves its formal parts and the properties of rational singularities, and cites the two hard steps from [Lip78]. Section 2.3 computes the surfaces $xy = z^n$, the surface $z^p = x^{p+1} + y^{p+1}$ in characteristic $p$, and the surface $z^2 = x^4 + y^4$, where the blowup is not normal and the singularity is not rational. Chapter 3 states the embedded resolution of surfaces of Cossart, Jannsen and Saito (node SG0000001C) and gives the history.

### Changed

- The build workflow builds Volume 4.
- Volume 9, Section 1.1 refers to Volume 1, Chapter 2 for curves and to Volume 4 for surfaces.
- Volume 0, Section 5.1 describes Volume 4.

### Fixed

- Fourteen Node lines in Volume 9 gave a Lean name with the mark "(the statement only)", but the Lean library has no declaration of that name. These lines now say "(planned, no Lean statement yet)". `shb check` now gives a fault when a Node line marks a name as a statement and records/lean.json does not have the name.

## [0.3.1] - 2026-11-24

### Fixed

- Volume 0, Section 5.1 gives the results of Volume 7, Chapter 2 after the results of Chapter 1.
- The build workflow builds Volume 7. The releases 0.2.14 and 0.3.0 have no PDF or EPUB file for Volume 7, and the release 0.3.1 has them.

### Changed

- `EDITION` has the version 0.3.1. It refers to the same commit of tamnd/singularity as the release 0.3.0.

## [0.3.0] - 2026-11-24

### Added

- Volume 7, Chapter 2, "The point blowup". Section 2.1 gives the charts of a point blowup and the weak transform, with Proposition 2.1.1 from tamnd/singularity-lean#52. Section 2.2 proves that the order does not go up under a point blowup (Theorem 2.2.2, node SG0000003A, `Singularity.ord_le_of_pointChart`), defines the directrix and states that the points of the same order lie in the directrix (Theorem 2.2.5, node SG0000003B, no Lean proof). It has two examples, one in characteristic 2.
- Volume 1, Section 1.10, the charts of the blowup of a regular local ring. It proves that the associated graded ring is a polynomial ring over the residue field (Proposition 1.10.1), that $R[\mathfrak{m}/x]/(x)$ is a polynomial ring (Proposition 1.10.4) and that each chart is regular (Theorem 1.10.6, node SG0000003C, `Singularity.Algebra.isRegularRing_blowupChart` from tamnd/singularity-lean#53).

### Changed

- `EDITION` refers to the release v0.3.0 of tamnd/singularity.
- Volume 0, Section 5.1 gives the status at release 0.3.0, with the milestone S2 complete.
- The introduction of Volume 7 and Section 1.3 of Volume 7 refer to Theorem 2.2.2.

## [0.2.14] - 2026-11-24

### Added

- Volume 9, Chapter 2, "The open case". Section 2.1 states the known cases in dimension at most 3 (Lipman, Cossart-Jannsen-Saito, Abhyankar, Cutkosky, Cossart-Piltant) and what is still open there. Section 2.2 explains why the methods of characteristic 0 fail. It has a complete proof that the points of order 2 of the example of Narasimhan are not in a smooth hypersurface germ, an example over an imperfect field, and an Artin-Schreier extension with defect. Section 2.3 describes the routes to dimension 4: valuations and patching, characteristic polyhedra, Rees algebras, weighted blowups, the purely inseparable equations and alterations. Section 2.4 gives the special classes with a resolution in all dimensions, with a toric example, and the next steps of the project.
- Volume 1, Section 1.9, the regular locus over an imperfect field. It proves the flat descent of regularity (Theorem 1.9.1), the descent of generic regularity along a finite injective map (Lemma 1.9.2), generic regularity over an arbitrary field (Theorem 1.9.4) and the openness of the regular locus of a scheme locally of finite type over an arbitrary field (Theorem 1.9.5). Each of these results has a Lean proof from tamnd/singularity-lean#47.
- Volume 7, Example 1.4.5, one certified cycle of Hauser and Perlega in characteristic 2 with $d = 2$. It gives the 20 point blowups of the cycle, the residual order after each step and the final equation, with the Lean names of tamnd/singularity-lean#49. Theorem 1.4.3 still has no Lean proof.

### Changed

- `EDITION` refers to the release v0.2.14 of tamnd/singularity.
- Volume 0, Section 5.1 gives the status at release 0.2.14.
- Volume 7, Chapter 1 has the Lean names of tamnd/singularity-lean#45: the order and its laws, the Newton polyhedron, cleaning, the residual order, the chart of a point blowup, and the example of Section 1.4 (Example 1.4.2, `Singularity.Examples.kangaroo`). Section 1.4 says that the Lean statement of the bound of Moh is not proved.
- Remark 1.8.18, Section 1.7, Theorem 5.3.3 and the introduction of Volume 1, Chapter 1 refer to Section 1.9. The node SG0000000K is proved for a field.
- Volume 9, Example 2.2.1 (Narasimhan) has the Lean name of tamnd/singularity-lean#50, and a paragraph on the Lean proof.
- The guide, Section 2.4, gives SG00000017 as not proved and SG00000039 as the certified cycle.

## [0.2.13] - 2026-11-24

### Added

- Volume 1, Section 3.3, the multiplicity of a regular local ring. It proves that $(\mathfrak{m}^{n+1} : a) = \mathfrak{m}^n$ for the first element $a$ of a regular sequence that generates $\mathfrak{m}$ (Lemma 3.3.12), and that a regular local ring of dimension $d$ has $\ell(R/\mathfrak{m}^{n+1}) = \binom{n+d}{d}$ and $e(R) = 1$ (Theorem 3.3.13). Each of these results has a Lean proof. Remark 3.3.14 states the converse of Nagata and gives a ring that shows that the converse needs a hypothesis.
- Volume 7, "Invariants in positive characteristic", Chapter 1, the order and the residual order. Section 1.1 proves the laws of the order and the closedness of the locus of order at least $d$ with Hasse derivatives. Section 1.2 defines the Newton polyhedron and proves the theorem of Ostrowski (Theorem 1.2.4). Section 1.3 defines cleaning and the residual order of a purely inseparable equation, after [HP19a]. Section 1.4 states the bound of Moh, computes the example of [HP19a] in which the residual order increases from $5$ to $7$ in one blowup (Example 1.4.2), and states the cycles of Hauser and Perlega (Theorem 1.4.3). These sections do not have Lean proofs yet.

### Changed

- `EDITION` refers to the release v0.2.13 of tamnd/singularity.
- Remark 3.1.7 refers to Theorem 3.3.13. Remark 3.3.11 is now Lemma 3.3.11, Lemma 3.3.12, Theorem 3.3.13 and Remark 3.3.14.

## [0.2.12] - 2026-11-24

### Added

- Volume 1, Section 1.8, generic regularity over a perfect field. It proves that a localization of a regular ring is regular (Lemma 1.8.14), generic regularity over a perfect field with a separating transcendence basis (Theorem 1.8.16), and the openness of the regular locus of an algebra of finite type and of a scheme locally of finite type over a perfect field (Theorem 1.8.17). Remark 1.8.18 explains why the method fails over an imperfect field. Each of these results has a Lean proof.

### Changed

- `EDITION` refers to the release v0.2.12 of tamnd/singularity.
- Section 1.8 has the title "Generic regularity". Sections 1.7, 5.2 and 5.3, the introduction of Chapter 5 and Volume 0, Section 5.1 now say that the openness of the regular locus is proved in Lean over a perfect field, and that the case of an imperfect field is open.

## [0.2.11] - 2026-11-24

### Added

- Volume 1, Chapter 4, completion and the Cohen structure theorem. It proves the Artin-Rees lemma (Theorem 4.1.5) and the intersection theorem of Krull (Theorem 4.1.7), the exactness and flatness of completion (Proposition 4.2.5 and Theorem 4.2.7), that the completion of a Noetherian ring is Noetherian (Theorem 4.2.9), and that a Noetherian local ring and its completion have the same dimension and embedding dimension, so that one is regular if and only if the other is (Theorem 4.3.3). It proves the existence of coefficient fields in characteristic $0$ and for a perfect residue field (Theorem 4.4.4) and the Cohen structure theorem (Theorem 4.4.7), and it states the case of mixed characteristic (Theorem 4.4.9). Example 4.3.5 shows that the completion of the local ring of the node is not a domain.
- Volume 1, Chapter 5, excellent rings. It defines G-rings, the J-2 property, universally catenary rings and excellent rings, and it proves that a Dedekind domain of characteristic $0$ is a G-ring (Proposition 5.1.6) and that a complete local ring is universally catenary (Proposition 5.2.6). It states the theorems of Grothendieck on excellent rings (Theorem 5.2.8) and on resolution and quasi-excellence (Theorem 5.3.6), proves that the regular locus of a quasi-excellent scheme is open (Proposition 5.3.2 and Theorem 5.3.3), and gives the discrete valuation ring of Nagata that is not quasi-excellent (Example 5.3.7).
- Volume 1, Chapter 6, the Frobenius and positive characteristic. It proves the first properties of the Frobenius, computes the differentials of a field extension with a $p$-basis (Theorem 6.2.3), gives a regular curve that is not smooth (Example 6.2.7), computes the differential operators of a polynomial ring with the Hasse derivatives (Theorem 6.3.6), and proves that the Frobenius of a regular ring is flat, one direction of the theorem of Kunz (Theorem 6.4.7).
- Volume 1, Section 3.3, the Hilbert-Samuel polynomial and the multiplicity. It proves the criterion for eventual polynomials by forward differences (Lemma 3.3.2), the theorem of Hilbert and Serre (Theorem 3.3.5) and the Hilbert-Samuel polynomial (Theorem 3.3.6). It defines the multiplicity (Definition 3.3.7) and proves its first laws (Proposition 3.3.8). Each of these results has a Lean proof.

### Changed

- The introduction of Volume 1 lists Chapters 4, 5 and 6.
- Remark 3.1.7 and the intro of Chapter 3 now refer to Section 3.3.
- Volume 0, Section 5.1 gives the results of the milestone S2 at this release.
- `EDITION` refers to the release v0.2.11 of tamnd/singularity.

## [0.2.10] - 2026-11-24

### Added

- Volume 1, Section 1.8, Theorem 1.8.12: the regular locus of a scheme that is locally of finite type over a field of characteristic $0$ is open.

### Changed

- `EDITION` refers to the release v0.2.10 of tamnd/singularity.

## [0.2.9] - 2026-11-24

### Added

- Volume 1, Section 1.8, generic regularity in characteristic zero. It proves the Jacobian criterion for a hypersurface (Proposition 1.8.2 and Corollary 1.8.3), the conductor lemma (Lemma 1.8.4), generic regularity over a regular base (Theorem 1.8.8) and over a field of characteristic $0$ (Theorem 1.8.9), and the openness of the regular locus of an algebra of finite type over a field of characteristic $0$ (Theorem 1.8.10). Example 1.8.11 applies the method to the cuspidal cubic. Each result has the name of its Lean proof.

### Changed

- The introduction of Chapter 1 and Section 1.7 refer to Section 1.8.
- `EDITION` refers to the release v0.2.9 of tamnd/singularity.

## [0.2.8] - 2026-11-24

### Added

- Volume 1, Section 1.7, the regular locus and the criterion of Nagata. It proves that the regular locus is stable under generization (Proposition 1.7.2), the topological criterion for an open set (Lemma 1.7.3), the spreading of a regular system of parameters (Proposition 1.7.5) and the criterion of Nagata (Theorem 1.7.7). Example 1.7.8 computes the regular locus of the cuspidal cubic. Each result has the name of its Lean proof.

### Changed

- The introduction of Chapter 1 and Section 1.6 refer to Section 1.7.
- `EDITION` refers to the release v0.2.8 of tamnd/singularity.

## [0.2.7] - 2026-11-24

### Added

- Volume 1, Section 1.6, the theorem of Serre and localization. It proves the Ext criterion for projective dimension (Lemma 1.6.1), the bound $\operatorname{pd}_R M \le \dim R$ over a regular local ring (Theorem 1.6.3), the theorem of Serre in both directions (Theorem 1.6.8), and the regularity of $R_\mathfrak{p}$ for a regular local ring $R$ (Corollary 1.6.9). Each result has the name of its Lean proof.

### Changed

- Section 1.5 and the introduction of Chapter 1 no longer say that the converse of Serre is not in Lean.
- `EDITION` refers to the release v0.2.7 of tamnd/singularity.

## [0.2.6] - 2026-11-24

### Added

- Volume 1, Section 1.5, regular sequences and the residue field. It proves that the maximal ideal of a regular local ring is generated by a regular sequence of length $\dim R$ (Theorem 1.5.3), and that the residue field has projective dimension $\dim R$ (Theorem 1.5.6). This is the first half of the theorem of Serre. The section says that the converse, which gives the localization theorem, is not in Lean yet.
- Volume 1, Chapter 3, the Hilbert-Samuel function. Section 3.1 defines the function $n \mapsto \ell(M/I^n M)$, proves that its values are finite when $I$ contains a power of a maximal ideal, and gives the count for the local ring of affine space. Section 3.2 defines the order of an element for an ideal, proves its laws, and proves with the intersection theorem of Krull that only $0$ has infinite order in a Noetherian local ring. The Lean proofs are in `Singularity/Algebra/HilbertSamuel.lean`. The chapter says that the Samuel multiplicity is not proved in Lean yet.

## [0.2.5] - 2026-11-24

### Changed

- Volume 9, Section 1.3. The reduction to integral varieties is now Theorem 1.3.1 with the Lean proof `Singularity.Reduction.reductionToIntegral`. It was a hypothesis. The new Lemma 1.3.5 proves with the valuative criterion that a finite disjoint union of proper morphisms is proper. The section "The Lean proof" gives the four steps of the formal proof.
- Volume 9, Section 1.2. Theorem 1.2.6 (characteristic 0) is now unconditional, with the Lean proof `Singularity.resolutionInDim_charZero`.
- Volume 9, Section 1.6, and Volume 1, Section 2.5. The resolution of each curve, not only of each integral curve, is now proved, with the Lean proof `Singularity.Curves.resolutionInDim_one`.
- Volume 0, Section 2.3. Theorems 2.3.3 and 2.3.4 are now unconditional.

## [0.2.4] - 2026-11-24

### Added

- Volume 1, Section 2.5, the resolution of curves. It proves that the normal locus of a domain with a finite normalization is open with the conductor, that the regular locus of a curve is open, and that the normalization of each integral curve over a field is a resolution, in each characteristic. Each result has its Lean proof.
- Volume 9, Section 1.6, curves in each characteristic. It states the result in the form of the map, and it says that the general case of curves waits for the Lean proof of the reduction to integral varieties.

### Changed

- Volume 1, Sections 1.4, 2.3 and 2.4 and the introductions of Chapters 1 and 2 now refer to Section 2.5 for the resolution of curves. Section 1.4 no longer says that the case of characteristic p is open in Lean.

## [0.2.3] - 2026-11-24

### Added

- Volume 1, Section 2.4, the normalization in characteristic p. It proves the finiteness of the integral closure of a polynomial ring in a purely inseparable extension with the $q$-th roots of the coefficients, the reduction of the general case with the normal closure, the theorem of E. Noether over each field, and the resolution of affine curves over each field. Each result has its node and its Lean proof.

### Changed

- Volume 1, Section 2.3 now refers to Section 2.4 for the general case. The paragraph on perfect fields is clearer.
- Volume 1, Chapter 2, the introduction describes Section 2.4.
- `EDITION` is 0.2.3 and points to the map at the release v0.2.3 of tamnd/singularity.

## [0.2.2] - 2026-11-24

### Added

- Volume 1, Chapter 2, Integral closure and normalization. Section 2.1 recalls integral dependence and proves that a unique factorization domain is integrally closed. Section 2.2 proves the normalization lemma of Noether with the substitution of Nagata. Section 2.3 proves that the normalization is finite when the field extension is separable, with the trace form, and in particular for each finitely generated domain in characteristic 0. It ends with the resolution of affine curves in characteristic 0.

### Changed

- Volume 1, Corollary 1.4.3, a normal scheme of dimension at most 1 is regular, now has the node SG00000024 and its Lean proof.
- Volume 1, Corollary 2.3.6, the normalization of an affine curve in characteristic 0, now has the node SG00000027 and its Lean proof, and Section 2.3 explains the Lean proof.

## [0.2.1] - 2026-11-24

### Added

- Volume 1, Commutative algebra for resolution, with Chapter 1, Regular local rings. It has four sections: dimension and the cotangent space, regular local rings and the quotient by a parameter, the proof that a regular local ring is a domain, and the description of regular local rings of dimension 1. Each section gives complete proofs for a graduate student with references to Atiyah and Macdonald, Matsumura and the Stacks project, examples (the cusp, the node, the cone, the union of two axes), an explanation of the Lean proof and notes.
- The workflow `build` builds Volumes 0, 1 and 9.

### Changed

- `shb` reads the record of the Lean build in the form with the key `decls`, that tamnd/singularity-lean writes. Before this change it did not find the declarations, and each node had the status planned. A node with named hypotheses now has the status proved-mod.
- Volume 9, Section 1.3 refers to the full proof in Volume 1 and gives the Lean name of SG0000000J.
- `EDITION` is 0.2.1 and points to the map at the release v0.2.1 of tamnd/singularity.

## [0.2.0] - 2026-11-23

### Added

- Volume 9, The open problem, Chapter 1, The proved cases and the reductions. It has five sections: dimension 0, integral varieties in characteristic 0, the reduction to integral varieties, the bridge to formal-conjectures, and the purely inseparable hypersurfaces of P1. Each section gives the statements, complete proofs for a graduate student, examples and counterexamples, an explanation of the Lean proof, and notes with references.
- Volume 0: Theorem 2.3.2 (integral varieties in characteristic 0), Hypothesis 2.3.3 (the reduction to integral varieties), Theorem 2.3.4 (characteristic 0 from the hypothesis), Proposition 2.5.4 (the bridge to formal-conjectures) and Corollary 2.5.5 (Hironaka's theorem in the form of formal-conjectures).
- The statement kind Hypothesis in `shb`.
- The workflow `build` builds Volumes 0 and 9.

### Changed

- The edition page of Volume 0 describes the milestone S1.
- `EDITION` is 0.2.0 and points to the map after the records of S1.

## [0.1.0] - 2026-11-23

### Added

- The builder `shb`, a fork of `rhb`, the builder of The Riemann Handbook. It keeps the pipeline: Markdown, then pandoc with `filters/shb.lua`, then LaTeX with `tex/handbook.sty`, then Tectonic for the PDF, and pandoc for the EPUB 3 with MathML. It keeps the fonts, the fallback fonts and the cover.
- The content format: a volume is `content/<NN-slug>/` with a `volume.yaml`, a chapter is a folder `<NN-chapter>/` with an optional `intro.md` and one file per section. A section has the front matter `title`, `nodes`, `sources`, `status`, `drafted_by` and `reviewed_by`.
- `shb check`: checks the front matter, the `Node:` lines, the node tags and the paper keys against the map of tamnd/singularity, and the dashes and the banned words.
- `shb number --write`: writes the numbers of the statements into the section files.
- `shb build`: writes `build/singularity-handbook-<NN-slug>-<version>.pdf` and `.epub`. Each `Node:` line gets a link to the node on singularity.tamnd.com and the status of the node, computed from `records/lean.json` of the map, or "planned".
- A Draft mark on the first page of each chapter that is not `reviewed`, in the PDF and in the EPUB.
- The list of the papers that the sections of a chapter cite, at the end of the chapter.
- The option `--map PATH` and the environment variable `SHB_MAP` for the checkout of tamnd/singularity.
- Tests of `shb` on a small volume in `tests/fixture`.
- The workflows `check` (the style rules, `shb check` and the tests) and `build` (Volume 0 as PDF and EPUB, and the release on a tag `v*`), with each action pinned to a commit.
- `scripts/style.py`, the writing rules of tamnd/singularity.
- `README.md`, `CONTRIBUTING.md`, `SECURITY.md`, `LICENSE` (MIT, for the builder) and `LICENSE-CONTENT` (CC BY 4.0, for the text).
- Volume 0, Section 2.3: Theorem 2.3.1, resolution in dimension 0, with its proof and its Lean name.
- Volume 0, Section 2.5: Proposition 2.5.3, the core problem P1 is a special case of the main statement, with its proof and its Lean name.

### Removed

- From `rhb`: the sources of tamnd/riemann and tamnd/riemann-lean, the ledger of declarations and its dominator tree (`corpus.py`, `ledger.py`), the links `/entry/<id>/` and their numbers, the named results, the index of Lean names, the commands `survey` and `ledger`, and the list of the riemann volumes.
