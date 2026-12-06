---
title: The open kernels
nodes: [SG000000BQ, SG000000BV, SG000000C9, SG000000C6, SG000000BZ, SG000000C0, SG000000C2, SG000000C3, SG000000C4, SG000000C5, SG000000C7, SG000000C8, SG000000CG, SG000000CH, SG000000CN, SG000000CC, SG000000CD, SG000000CE, SG000000CF, SG000000CJ, SG000000BR, SG0000001K, SG0000001D, SG0000001J]
sources: [Cut09, CP19, CP08, CP09, CJS20, Gow05, Bla12, Hir64, Abh56, Abh66, Kar03, AKMW02, AT19, DSK11, Zar44, Ful93, Har, ZS2, Tem13, Tem23, Tem17, dJ96, ILO14, KK05, Cut15, Cut20, Nar83, Moh87, HP19a, BV10, BenV13, Kaw07, KM10, KM16, ATW24, ATW20, McQ20, TemD1, TemD2, AQS24, AQS25, AT26, Abr25, Hir17, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The open kernels

Section 12.1 reduced Target T8 over an algebraically closed field to two statements, K1 and K2. It isolated a third statement, K4, for the global form over the other fields. K4 gives no route to Target T8 for one variety over such a field (Remark 12.1.15). K1 and K2 together give $\mathrm{Fund}_4$, which the Lean work calls K3 (Proposition 12.1.12). This section is about these four statements. For each kernel we give the precise statement with all its terms, the cases that are known with exact references and with a proof where the proof is short, and the place where each known method stops in dimension 4 and characteristic $p$.

We say it at the start, and the section repeats it at the end: the kernels are open. This section does not prove K1, K2, K3 or K4. It does not prove Target T8, and it does not prove resolution of singularities in dimension 4 in characteristic $p$. Each conditional statement below names its hypotheses.

The section has one central example. It is a regular local ring $S_0$ of dimension 3 that birationally dominates $R = F[x, y, z]_{(x, y, z)}$ but is not an iterated monoidal transform of $R$ for any choice of regular centers (Theorem 12.8.12). It shows that the factorization statement $\mathrm{Fac}_3$, which the proof of Cutkosky uses in dimension 3, is false in the form that dimension 4 needs (Corollary 12.8.13). We prove these two results in full. The example is the reason why K2 is the condition (A$^{\rm w}$) and not a factorization statement.

Section 12.7 proves the first half of Theorem 3.24.4 (Theorem 12.7.2), Theorem 3.24.13 with Proposition 3.24.21 (Theorem 12.7.13), Theorem 3.29.11 (Theorem 12.7.29), Proposition 3.67.13 (Proposition 12.7.18) and the chain criterion, Theorem 3.67.4 (Theorem 12.7.15). Each of them is an implication or a special case. We cite them and do not prove them again here.

### Conventions

Unless we say otherwise, $k$ is an algebraically closed field of characteristic $p > 0$. A *variety* is an integral separated scheme of finite type over $k$, and a *regular 4-fold* is a regular quasi-projective variety of dimension 4. For a normal variety $V$ we write $\mathrm{Reg}\, V$ for its regular locus, which is open, and $\mathrm{Sing}\, V$ for its complement. A *model* of a function field $K/k$ is a variety with function field $K$, and the center of a valuation on a model is as in Section 12.2. For a nonzero coherent ideal $I$ on a regular variety $U$ we write $I = \mathcal{O}_U(-D) I'$ with $D$ an effective divisor and $V(I')$ of codimension at least 2 (Lemma 3.25.1). Then $V(I')$ is the locus where $I$ is not invertible. To avoid a clash with the function field $K$, we write ideals with calligraphic letters where both occur.

### The terms

**Definition 12.8.1 (the forms of principalization in dimension 4).** Let $U$ be a regular 4-fold over a field $k$ and let $I$ be a nonzero coherent ideal on $U$.

1. $\mathrm{Princ}_4$ (Conjecture 3.24.7): there is a composite $\sigma \colon W \to U$ of blowups along regular centers, each center in the locus where the transform of $I$ is not invertible, such that $I \mathcal{O}_W$ is invertible.
2. $\mathrm{Princ}_4^{\rm bl}$ (Definition 3.29.2): there is a composite $\sigma \colon W \to U$ of blowups along regular centers, each center over $V(I')$, with $W$ regular and $I \mathcal{O}_W$ invertible.
3. $\mathrm{Princ}_4^{\rm w}$ (Definition 3.25.2): there is a projective birational morphism $\sigma \colon W \to U$ with $W$ regular, $\sigma$ an isomorphism over $U \setminus V(I')$, and $I \mathcal{O}_W$ invertible.
4. $\mathrm{Princ}_4^{\rm vw}$ (Definition 3.29.2): there is a composite $\sigma \colon W \to U$ of blowups along regular centers with $W$ regular and $I \mathcal{O}_W$ invertible, with no condition on the locus where $\sigma$ is an isomorphism.

Each statement is meant for all pairs $(U, I)$ over $k$. Kernel K1 is $\mathrm{Princ}_4^{\rm w}$ over an algebraically closed field of characteristic $p$.

In form 1 each $W_i$ is regular, because the blowup of a regular scheme along a regular center is regular. A composite of blowups whose centers lie over $V(I')$ is projective, birational, and an isomorphism over $U \setminus V(I')$. So $\mathrm{Princ}_4 \Rightarrow \mathrm{Princ}_4^{\rm bl} \Rightarrow \mathrm{Princ}_4^{\rm w}$, and $\mathrm{Princ}_4^{\rm w} \Rightarrow \mathrm{Princ}_4^{\rm vw}$ holds by Lean (`Singularity.Fidelity.veryWeakPrincipalizationFour_of_weakPrincipalizationFour`), in the form of the Lean statements without the clauses on blowups.

**Definition 12.8.2 (embedded resolution of threefolds with a boundary).** Let $Y$ be a regular 4-fold, $E$ a divisor on $Y$ with simple normal crossings, and $X \subset Y$ a reduced hypersurface with no component in $E$. An *admissible sequence* for $(Y, X, E)$ is a sequence $Y_r \to \dots \to Y_0 = Y$ with $Y_{i+1} = \mathrm{Bl}_{C_i} Y_i$, where $X_i$ is the strict transform of $X$, $E^{(i)}$ is the strict transform of $E$ plus all the exceptional divisors, and $C_i \subseteq X_i$ is regular and has normal crossings with $E^{(i)}$.

1. $\mathrm{Emb}_3^{\rm bd}$: each such triple has an admissible sequence with $X_r + E^{(r)}$ a divisor with simple normal crossings.
2. $\mathrm{Emb}_3^{\rm bd,iso}$: the same, and in addition each $C_i$ lies in the locus where $X_i + E^{(i)}$ does not have simple normal crossings.

This is Definition 3.29.1, items 1 and 2.

Lean: `Singularity.EmbeddedResolutionThreefoldBoundary` and `Singularity.EmbeddedResolutionThreefoldBoundaryIso` (the statements only, without the clauses on blowups)

In form 2 the sequence is an isomorphism over the open set where $X + E$ has simple normal crossings. This isomorphism clause is what Step 5 of the patching proof needs (Proposition 12.8.5 below).

**Definition 12.8.3 (admissible pairs and the condition (A$^{\rm w}$)).** Let $(V_0, V_1, N)$ be as in $\mathrm{Fund}_4$ (Conjecture 12.8.24 below), and put $U_i = \mathrm{Reg}\, V_i$. An *admissible pair* is a pair $(V_2, V_3)$ of normal projective models of $K$ such that:

1. $V_2$ dominates $V_0$ and $V_1$, by $\pi \colon V_2 \to V_0$ and $\alpha \colon V_2 \to V_1$;
2. $L \subseteq U_2 = \mathrm{Reg}\, V_2$, where $L$ is the set of the centers on $V_2$ of the $\nu \in N$ whose center on $V_1$ is singular;
3. $V_3$ dominates $V_1$ by $\beta \colon V_3 \to V_1$, and $\beta^{-1}(U_1)$ is regular;
4. the birational map $\gamma \colon V_3 \dashrightarrow V_2$ is a morphism on $\beta^{-1}(U_1)$.

The pair is *strong* if, in addition, $\beta^{-1}(U_1) \to U_1$ is a composite of blowups along regular centers. Let $\Phi \subseteq V_2$ be the *fundamental locus* of $\gamma^{-1} \colon V_2 \dashrightarrow V_3$, the complement of the largest open set on which $\gamma^{-1}$ is a morphism (Definition 3.24.10). Put $A = \alpha^{-1}(U_1)$ and $B = A \setminus U_2$, the set of the singular points of $V_2$ over $\mathrm{Reg}\, V_1$. The pair satisfies (A$^{\rm w}$) if there is an open set $\tilde U_2$ with
$$L \subseteq \tilde U_2 \subseteq U_2 \quad\text{and}\quad \overline{\Phi \cap \tilde U_2} \cap A \subseteq \tilde U_2.$$

This is Definition 3.67.1 and Proposition 3.24.21. The pair $(V_2, V_3)$ of Steps 2 and 3 of the proof of Theorem 3.24.13 (Construction 12.7.11) is an admissible pair, and it is strong when Step 3 uses a principalization by blowups along regular centers. Since $V_2$ is normal and $V_3$ is projective, $\Phi$ is closed of codimension at least 2 (Theorem 12.2.24). In words, (A$^{\rm w}$) asks for an open set of regular points that contains the bad centers $L$ and that is closed under taking the part over $\mathrm{Reg}\, V_1$ of the closure of the fundamental locus.

### Kernel K1: weak principalization

**Conjecture 12.8.4 (K1, Conjecture 12.1.9).** Let $k$ be an algebraically closed field of characteristic $p > 0$. Then $\mathrm{Princ}_4^{\rm w}$ holds over $k$: for each regular 4-fold $U$ over $k$ and each nonzero coherent ideal $I = \mathcal{O}_U(-D) I'$ on $U$ there is a projective birational morphism $\sigma \colon W \to U$ with $W$ regular, $\sigma$ an isomorphism over $U \setminus V(I')$, and $I \mathcal{O}_W$ invertible.

Node: SG000000BV · Lean: `Singularity.WeakPrincipalizationFour` (the statement only, over each field, for regular separated schemes of finite type of dimension at most 4)

The faithful Lean form is `Singularity.WeakPrincipalizationFourQP`, the statement only, over each field, for regular quasi-projective $U$ of dimension 4 and with $W$ quasi-projective over $k$, so that $\sigma$ is projective (Definition 12.7.10). The older form is not comparable with it.

Status: open for each prime $p$.

The patching proof uses principalization at three places. Lemma 3.25.3 records which form each place needs.

**Proposition 12.8.5 (the arrows into K1).** Let $k$ be a field.

1. In the proof of Theorem 3.24.13 and its variant Proposition 3.24.21, Steps 2 and 3 need only a regular model on which the ideal is invertible, so $\mathrm{Princ}_4^{\rm vw}$ is enough for them. Step 5 needs $\mathrm{Princ}_4^{\rm w}$, with its isomorphism clause. The strong form $\mathrm{Princ}_4$ is used only in Lemma 3.24.11, which is the case $d = 2$ of Claim A. In Proposition 3.24.21 it is used only if one proves (A$^{\rm w}$) for the components with $d = 2$ by the argument of Lemma 3.24.11.
2. If $k$ is infinite and each regular 4-fold over $k$ is smooth over $k$, then $\mathrm{Emb}_3^{\rm bd,iso}$ over $k$ implies $\mathrm{Princ}_4^{\rm bl}$ over $k$, hence K1 over $k$ (Theorem 3.29.11; Theorem 12.7.29 is the case of an algebraically closed field).
3. $\mathrm{Emb}_3^{\rm bd}$ over $k$ implies $\mathrm{Princ}_4^{\rm vw}$ over $k$ (Theorem 3.29.12).

Node: SG000000CC · Lean: `Singularity.veryWeakPrincipalization_of_embeddedResolution` (the statement only, without the clauses on blowups)

*Proof.* Part 1 is Lemma 3.25.3, together with the remark after Theorem 3.29.12 that $\mathrm{Princ}_4^{\rm vw}$ suffices for Steps 2 and 3. We recall the reason. In Step 2 the centers of the principalization $W_0 \to U_0$ never occur later, and only the regularity of $W_0$ and the invertibility of $I \mathcal{O}_{W_0}$ are used. In Step 3 only the morphism $\tau \colon W_1 \to Z$ is used, and it exists because $W_1$ is normal and the ideal is invertible on it. In Step 5 the model $W_2 \to \tilde U_2$ must be an isomorphism off the closed set $G$, so the isomorphism clause is needed. Lemma 3.24.11 follows the centers of a principalization one at a time, so it needs the strong form. Part 2 is Theorem 3.29.11. Section 12.7 proves it over an algebraically closed field as Theorem 12.7.29, and we do not repeat the proof here.

Part 3 has a short proof. Let $\mathcal{L}$ be a very ample sheaf on $U$, and choose $m$ such that $I \otimes \mathcal{L}^m$ is generated by nonzero global sections $t_1, \dots, t_r$. Such an $m$ exists because $I$ extends to a coherent sheaf on a projective closure of $U$, as in Step 1 of the proof of Lemma 12.7.23. Let $H$ be the reduced divisor with support $\bigcup_j \operatorname{Supp} \operatorname{div}(t_j)$. Apply $\mathrm{Emb}_3^{\rm bd}$ to $(U, H, 0)$. On the result $Y'$ the total transform $B'$ of $H$ has simple normal crossings, and $I \mathcal{O}_{Y'} \otimes \mathcal{L}^m = \sum_j \mathcal{O}(-D_j)$ with $D_j = \operatorname{div}(t_j)$ pulled back, a divisor supported on $B'$. A sum of two invertible ideals $\mathcal{O}(-D) + \mathcal{O}(-D')$ with $D$ and $D'$ supported on a divisor with simple normal crossings becomes invertible after finitely many blowups along intersections $B_i \cap B_j$ of two components (Lemma 3.29.9, which is Lemma 12.7.26). These centers are regular, and the new total transform still has simple normal crossings. Apply this $r - 1$ times. The result $W$ is regular, and $I \mathcal{O}_W$ is invertible. $\square$

Part 2 is the reason why Section 3.29 calls $\mathrm{Emb}_3^{\rm bd,iso}$ the central open node of the road. Part 3 has no isomorphism clause, so it does not give K1. Section 3.29 lists the gaps between these arrows and the strong form as (G1) to (G4). The gap (G4) says that the strong form does not come out of this route, and that the natural tool for it, order reduction for weak transforms of ideals, contains $\mathrm{MD}_3$ for principal ideals.

**Theorem 12.8.6 (known cases of K1).** Let $U$ be a regular 4-fold over $k$ and $I$ a nonzero coherent ideal on $U$.

1. If $I' = \mathcal{O}_U$, then $\sigma = \mathrm{id}$ satisfies $\mathrm{Princ}_4$.
2. In characteristic 0, $\mathrm{Princ}_4$ holds by the theorem of Hironaka [Hir64] and by the functorial algorithms.
3. If $I$ is locally generated by monomials in the local equations of the components of a divisor with simple normal crossings, then Goward gives a principalization of $I$ by blowups along regular centers, in each characteristic [Gow05]. If $I$ is a monomial ideal in the coordinates of $\mathbb{A}^4_k$, then a toric resolution of the normal fan of its Newton polyhedron that keeps the regular cones gives $\mathrm{Princ}_4^{\rm w}$. The toric resolution is the theorem of Cox, Little and Schenck, Toric Varieties, Chapter 11 (see [Ful93]), and Exercise 5 asks for the isomorphism clause.
4. For binomial ideals, Blanco gives a log resolution in each characteristic by a combinatorial algorithm [Bla12].
5. Let $\eta \in V(I')$ be a point that is not closed. Then there are an open neighborhood $U_\eta$ of $\eta$ and a principalization of $I|_{U_\eta}$ by blowups along regular centers.
6. In ambient dimension 3 the strong form holds in each characteristic [Cut09, Theorem 1.3], [CP19, Proposition 4.4]. In ambient dimension at most 2 it is classical.

Node: SG000000BV · Lean: none yet

*Proof.* Parts 2, 3, 4 and 6 are the cited results, collected in Theorem 3.25.4. Part 1 is clear: if $I' = \mathcal{O}_U$, then $I = \mathcal{O}_U(-D)$ is invertible, and $V(I')$ is empty. For part 5, the local ring $\mathcal{O}_{U,\eta}$ is regular and excellent. Its dimension is at most 3, because $\eta$ is not closed, and at least 2, because $\eta \in V(I')$ and $V(I')$ has codimension at least 2. We may replace $I$ by $I'$, because $\mathcal{O}_U(-D)$ is invertible. If the dimension is 3, then [CP19, Proposition 4.4], which is stated for an excellent regular irreducible scheme of dimension three, gives a finite sequence of blowups of $\operatorname{Spec} \mathcal{O}_{U,\eta}$ along regular centers that principalizes $I' \mathcal{O}_{U,\eta}$. If the dimension is 2, then the classical principalization of an ideal in a two-dimensional regular local ring by blowups of closed points does the same. We cite this classical result by name, without a reference number. The centers and the blowups are defined by finitely many equations, so they spread out to an open neighborhood of $\eta$. The regular locus of each center is open, and it contains the points over $\eta$, so after we shrink the neighborhood the centers stay regular and the ideal stays invertible. $\square$

The table of Section 3.25 records three limits of this list. For Goward we read only the main statement, and we did not check whether his centers lie in the non-invertible locus. For Blanco we read only the abstracts. The local principalizations of part 5 at different points $\eta$ are not compatible, and no known argument glues them. So at the closed points of $V(I')$ both $\mathrm{Princ}_4$ and $\mathrm{Princ}_4^{\rm w}$ are open in characteristic $p$. The introduction of [CP19] says that resolution of varieties of dimension $n \ge 4$ over a field remains open. Abramovich and Temkin list resolution of quasi-excellent threefolds and principalization on surfaces as the best results known beyond characteristic 0 [AT19, Remark 2.2.3(ii)].

K1 is not a small statement. It already contains a resolution problem of full depth.

**Proposition 12.8.7 (K1 resolves the 4-folds over a regular 4-fold).** Assume K1 over $k$. Let $U$ be a regular 4-fold and $X \to U$ a projective birational morphism. Then there is a regular variety $W$ with a projective birational morphism $W \to X$. If $X \to U$ is an isomorphism over $U \setminus G$, with $G$ closed of codimension at least 2, then $W \to X$ is an isomorphism over $U \setminus G$.

Node: SG000000CE · Lean: none yet

*Proof.* By Corollary 12.32.14, which is [Har, Theorem II.7.17] over any field, $X \cong \mathrm{Bl}_J U$ for a coherent ideal $J$, and in the second case we can take $V(J) \subseteq G$ by Lemma 3.24.8. K1 gives $\sigma \colon W \to U$ with $W$ regular, $J \mathcal{O}_W$ invertible, and $\sigma$ an isomorphism over $U \setminus V(J')$. By the universal property of the blowup, $\sigma$ factors through $\mathrm{Bl}_J U = X$, and $W \to X$ is projective because $W \to U$ is projective and $X \to U$ is separated. In the second case $V(J') \subseteq V(J) \subseteq G$. $\square$

The proof uses no property of $k$. So Proposition 12.8.7 holds over any field $k$, with $\mathrm{K1}(k)$ of Definition 12.13.15, part 2, in place of K1. Section 12.42 uses it in this form.

So K1 gives a regular modification, a regular variety with a projective birational morphism, of each projective rational 4-fold $X$. Take the closure $\Gamma$ of the graph of a birational map $X \dashrightarrow \mathbb{P}^4$. Then $\Gamma \to \mathbb{P}^4$ is projective and birational, Proposition 12.8.7 gives $W \to \Gamma$, and $W \to \Gamma \to X$ is projective and birational. It need not be an isomorphism over $\mathrm{Reg}\, X$. This is open in characteristic $p$. Section 3.25 also reduces K1 to ideals whose cosupport lies in a divisor with simple normal crossings (Proposition 3.25.5, Node SG000000CD), with [CJS20, Corollary 0.4] as the tool. The reduction does not remove the hard part, as the next example shows.

**Example 12.8.8 (the purely inseparable equations sit inside K1).** Let $U = \mathbb{A}^4_k$ with coordinates $x, y, w, z$, let $g \in k[x, y, w]$, and let $I = (z^p + g,\ x^a y^b)$ with $a, b \ge 1$. The cosupport $V(I)$ lies in the divisor $xy = 0$, which has simple normal crossings, so the reduction of Proposition 3.25.5 does not change this pair. Let $\sigma \colon W \to U$ be as in K1. Off the divisor $xy = 0$ the ideal is the unit ideal, so $\sigma$ is an isomorphism there. Near a point of $x = 0$ where $y$ is a unit, the ideal is $(z^p + g, x^a)$, and its cosupport is the surface $H \cap \{x = 0\}$, where $H = V(z^p + g)$. Section 3.25 notes that a principalization of $I$ contains the resolution of the hypersurface $H$ near the locus $xy = 0$. Equations of the form $z^p + g$ are the subject of Conjecture 2.3.7. Here $g$ has $n = 3$ variables, so $H$ is a threefold, and Theorem 2.1.4 of Cossart and Piltant resolves $H$ as an abstract scheme. That resolution lives on $H$ only. K1 asks for a modification of the regular 4-fold $U$ with an isomorphism clause, which is a statement of embedded type, like $\mathrm{Emb}_3^{\rm bd,iso}$ in Proposition 12.8.5, part 2. No known method gives such statements on 4-folds in characteristic $p$.

### The factorization that fails

The proof of Cutkosky in dimension 3, written for dimension 4 as Theorem 3.24.13, has a Claim A. Its hard case is a component $\Gamma_2$ of $\Phi$ that meets $L$ and maps onto a curve of $\mathrm{Reg}\, V_1$. At the generic point of $\Gamma_2$ the claim needs a factorization statement for regular local rings of dimension 3. We now define it and show that it fails.

**Definition 12.8.9 (monoidal transforms and factorization).** Let $R \subseteq S$ be regular local rings of the same dimension with a common fraction field, with $S$ dominating $R$, and let $\nu$ be a valuation that dominates $S$.

1. A *monoidal transform* of $R$ is a local ring $R_1$ of the blowup of $\operatorname{Spec} R$ along a prime $P$ with $R/P$ regular, such that $R_1$ dominates $R$. An *iterated monoidal transform* is the result of finitely many monoidal transforms.
2. The pair $(R, S)$ has *direct factorization* if $S$ is an iterated monoidal transform of $R$.
3. It has *local strong factorization along $\nu$* if there is a regular local ring $T$, dominated by $\nu$, that is an iterated monoidal transform of both $R$ and $S$.
4. It has *local weak factorization along $\nu$* if $R$ and $S$ are joined by a finite chain of monoidal transforms and their inverses, all dominated by $\nu$.

Let $U$ be a regular 4-fold, $\mathcal{K}$ a nonzero ideal on $U$, $\alpha \colon Z \to U$ the normalized blowup of $\mathcal{K}$, and $\sigma \colon W \to U$ a principalization of $\mathcal{K}$ by blowups along regular centers in the non-invertible locus, with the induced morphism $\tau \colon W \to Z$. Then $\mathrm{Fac}_3$ is the statement: for each such $(U, \mathcal{K})$ there is such a $\sigma$ with $\tau$ a local isomorphism over each $\zeta \in \mathrm{Reg}\, Z$ with $\dim \overline{\alpha(\zeta)} = 1$ and $\dim \mathcal{O}_{Z,\zeta} \ge 2$. $\mathrm{Fac}_3^L$ for a triple $(V_0, V_1, N)$ is the same statement for the ideal of Step 3 of the proof of Theorem 3.24.13 on $U_1$, and only for the points $\zeta$ whose closure meets $L$.

This is Definitions 3.24.12 and 3.24.14 (Nodes SG000000BZ and SG000000C0). Direct factorization implies local strong factorization, with $T = S$, and local strong factorization implies local weak factorization. In dimension 2 all three hold, by Abhyankar [Abh56, Theorem 3]. The proof of Claim A in the case $d = 1$ uses $\mathrm{Fac}_3^L$, and the case $d = 2$ uses Lemma 3.24.11, which is the dimension 2 case and holds for each principalization.

**Lemma 12.8.10 ($\mathrm{Fac}_3$ is direct factorization).** Suppose that $\mathrm{Fac}_3$ holds for $(U, \mathcal{K})$, and let $\zeta$ be as in $\mathrm{Fac}_3$. Then $S = \mathcal{O}_{Z,\zeta}$ is an iterated monoidal transform of $R = \mathcal{O}_{U,\alpha(\zeta)}$.

Node: SG000000C0 · Lean: none yet

*Proof.* Since $\tau$ is a local isomorphism over $\zeta$, there is a point $w \in W$ with $\mathcal{O}_{W,w} = S$. Make the base change of $\sigma$ to $\operatorname{Spec} R$. It is flat, so it commutes with blowups, and the centers stay regular. Choose a valuation $\nu$ that dominates $S$ [ZS2, Chapter VI], and follow its center through the blowups. If a center does not contain the current center of $\nu$, the local ring does not change. If it contains it, then the center $C$ is regular at that point $c$, so $\mathcal{O}_{C,c} = \mathcal{O}_{Y,c}/P$ is a regular local ring, $P$ is a prime with a regular quotient, and the new local ring is a monoidal transform. At the end the local ring is $\mathcal{O}_{W,w} = S$. $\square$

Conversely, each regular local ring that is essentially of finite type over $R$ and birationally dominates $R$ occurs as some $\mathcal{O}_{Z,\zeta}$ (Lemma 3.24.15). So $\mathrm{Fac}_3$ asks for direct factorization, which is the strongest of the three forms.

Let $F$ be a field and $R = F[x, y, z]_{(x, y, z)}$. Let
$$g_1 = (0, 1, 3), \qquad g_2 = (1, 1, 1), \qquad g_3 = (2, 1, 0),$$
and let $\sigma_0 \subset \mathbb{R}^3_{\ge 0}$ be the cone that they span. Its determinant is $0 \cdot (0 - 1) - 1 \cdot (0 - 2) + 3 \cdot (1 - 2) = -1$, so $\sigma_0$ is regular. Let $S_0$ be the local ring of $F[\sigma_0^\vee \cap \mathbb{Z}^3]$ at its maximal monomial ideal. It is a regular local ring of dimension 3. Each point in the relative interior of $\sigma_0$ has a positive coefficient on $g_2$, so all its coordinates are positive, and $x, y, z$ lie in the maximal ideal of $S_0$. So $S_0$ birationally dominates $R$.

**Lemma 12.8.11 (the coordinates of $S_0$).** The dual basis of $(g_1, g_2, g_3)$ is
$$u_1 = (1, -2, 1), \qquad u_2 = (-3, 6, -2), \qquad u_3 = (2, -3, 1).$$
So $S_0 = F[X_1, X_2, X_3]_{(X_1, X_2, X_3)}$ with $X_1 = x y^{-2} z$, $X_2 = x^{-3} y^6 z^{-2}$, $X_3 = x^2 y^{-3} z$, and
$$x = X_2 X_3^2, \qquad y = X_1 X_2 X_3, \qquad z = X_1^3 X_2.$$
A monomial $x^u$ lies in $S_0$ if and only if $u \in \sigma_0^\vee$.

Node: SG000000C2 · Lean: none yet

*Proof.* The pairings are $\langle g_i, u_j \rangle = \delta_{ij}$: for example $\langle g_1, u_1 \rangle = 0 - 2 + 3 = 1$, $\langle g_2, u_2 \rangle = -3 + 6 - 2 = 1$, $\langle g_3, u_3 \rangle = 4 - 3 + 0 = 1$, $\langle g_1, u_2 \rangle = 0 + 6 - 6 = 0$, $\langle g_3, u_1 \rangle = 2 - 2 + 0 = 0$, and the other four are checked in the same way. Since $\sigma_0$ is regular, $\sigma_0^\vee \cap \mathbb{Z}^3$ is the free monoid on $u_1, u_2, u_3$, so $F[\sigma_0^\vee \cap \mathbb{Z}^3] = F[X_1, X_2, X_3]$ with $X_j = x^{u_j}$. The exponent vector of $x$ is $(1, 0, 0) = \sum_j \langle g_j, (1,0,0) \rangle u_j = 0 \cdot u_1 + 1 \cdot u_2 + 2 \cdot u_3$, so $x = X_2 X_3^2$. In the same way $(0,1,0) = u_1 + u_2 + u_3$ and $(0,0,1) = 3 u_1 + u_2$. For the last claim, let $x^u = f/h$ with $f, h \in F[X_1, X_2, X_3]$ and $h(0) \ne 0$. Then $x^u h = f$, and the monomial $x^u$ appears in $x^u h$ with the coefficient $h(0) \ne 0$. So $u$ is an exponent of a monomial of $f$, and $u \in \sigma_0^\vee$. $\square$

**Theorem 12.8.12 ($S_0$ has no first center).** Let $F$ be a field. There is no prime $P \subseteq \mathfrak{m}_R$ of height at least 2 with $R/P$ regular such that $P S_0$ is principal. Hence $\mathfrak{m}_R S_0$ is not principal, and $S_0$ is not an iterated monoidal transform of $R$ for any choice of regular centers.

Node: SG000000C3 · Lean: none yet

*Proof.* We use Lemma 12.8.11 throughout.

Step 1 (the divisor $X_2 = 0$ gives the order). Let $\nu$ be the order of vanishing along $X_2 = 0$ on $\operatorname{Spec} S_0$. The monomial $x^a y^b z^c$ maps to a monomial in $X_1, X_2, X_3$ whose exponent of $X_2$ is $a + b + c$, by the formulas of Lemma 12.8.11. The monomial map is injective on exponents, because its matrix is invertible. So distinct monomials of $F[x, y, z]$ go to distinct monomials, and there is no cancellation. Hence $\nu(f) = \mathrm{ord}_{\mathfrak{m}_R}(f)$ for each polynomial $f$, and also for each $f \in R$, because a unit of $R$ has a nonzero constant term and $\nu$ is $0$ on it. In particular $X_2$ divides each element of $\mathfrak{m}_R$ in $S_0$.

Step 2 (height 3). The only prime of height 3 is $\mathfrak{m}_R = (x, y, z)$. If $\mathfrak{m}_R S_0$ were principal, then one of $x$, $y$, $z$ would generate it, by Nakayama's lemma: a finitely generated ideal $J$ of a local ring is principal if and only if $J/\mathfrak{m} J$ has dimension at most 1, and then one of any set of generators generates $J$. By Lemma 12.8.11, $x$ generates $(x, y, z) S_0$ only if $y/x$ and $z/x$ lie in $S_0$, that is, only if $(-1, 1, 0)$ and $(-1, 0, 1)$ lie in $\sigma_0^\vee$. Both fail at $g_3$, since $\langle g_3, (-1, 1, 0) \rangle = -1$ and $\langle g_3, (-1, 0, 1) \rangle = -2$. The element $y$ generates only if $x/y \in S_0$, and $\langle g_1, (1, -1, 0) \rangle = -1$. The element $z$ generates only if $x/z \in S_0$, and $\langle g_1, (1, 0, -1) \rangle = -3$. So $\mathfrak{m}_R S_0$ is not principal.

Step 3 (height 2). Let $P$ be a prime of height 2 with $R/P$ regular. Then $R/P$ is a regular local ring of dimension 1, so $P = (u, v)$ with $u, v$ part of a regular system of parameters of $R$. So $u$ and $v$ have order 1, and their initial forms $l_1$ and $l_2$ are linearly independent linear forms in $x, y, z$. By Step 1, $u = X_2 u'$ and $v = X_2 v'$ in $S_0$, and $P S_0 = X_2 \cdot (u', v') S_0$. Since $S_0$ is a domain, $P S_0$ is principal if and only if $(u', v') S_0$ is principal. Reduce modulo $X_2$, with $S_0 / X_2 S_0 = T = F[X_1, X_3]_{(X_1, X_3)}$. Multiply $u$ by a unit of $R$ so that it is a polynomial $h(0) l_1 + a_{\ge 2}$ with $a_{\ge 2}$ of order at least 2. A monomial of degree $d \ge 2$ becomes $X_2^d$ times a monomial, so after division by $X_2$ it keeps a factor $X_2$. Since $x / X_2 = X_3^2$, $y / X_2 = X_1 X_3$ and $z / X_2 = X_1^3$, we get
$$u' \equiv l_1(X_3^2,\ X_1 X_3,\ X_1^3), \qquad v' \equiv l_2(X_3^2,\ X_1 X_3,\ X_1^3) \pmod{X_2},$$
up to nonzero constants. If $(u', v') S_0$ is principal, then its image in $T$ is principal. So it is enough to show that the ideal $I = (f_1, f_2)$ of $T$ is not principal when $f_1$ and $f_2$ are linearly independent elements of
$$W = \mathrm{span}_F \{X_3^2,\ X_1 X_3,\ X_1^3\}.$$
The images of $l_1$ and $l_2$ are independent, because the three monomials are distinct. Suppose that $I$ is principal. By Nakayama's lemma one of $f_1$, $f_2$ generates $I$. Call it $f$, call the other one $g$, and write $g = q f$ with $q \in T$. The nonzero elements of $W$ have order 2, except the nonzero multiples of $X_1^3$, which have order 3.

- If $f$ has order 3, then $f = c X_1^3$, and $X_1^3$ divides $g = a X_3^2 + b X_1 X_3 + c' X_1^3$. Divisibility by the prime $X_1$ gives $a = 0$, and then divisibility by $X_1^2$ gives $b = 0$. So $g$ is a multiple of $f$, which contradicts the independence.
- If $f$ has order 2 and $g$ has order 3, then $g = c' X_1^3$, so $f$ divides $X_1^3$ in the factorial ring $T$, and $f$ is a unit times $X_1^2$. Then $X_1^2$ divides $f = a X_3^2 + b X_1 X_3 + c X_1^3$, which gives $a = b = 0$ as before, and $f$ has order 3. This is a contradiction.
- If $f$ and $g$ both have order 2, then $q$ is a unit. Let $q(0) \in F$ be its residue. The element $h = g - q(0) f = (q - q(0)) f$ lies in $W$ and has order at least 3, so $h = c X_1^3$. If $c \ne 0$, then $f$ divides $X_1^3$, and the second case gives a contradiction. If $c = 0$, then $g = q(0) f$, which contradicts the independence.

So $P S_0$ is never principal.

Step 4 (no chain). Suppose that $R = T_0 \subset T_1 \subset \dots \subset T_r = S_0$ is a chain of monoidal transforms. A step whose center has height at most 1 is the identity, because a prime of height 1 of a regular local ring is principal and its blowup is an isomorphism. Since $X_1 = x z / y^2$ has a pole along $y = 0$, $S_0 \ne R$. So we can assume that the first center $P$ has height at least 2. It lies in $\mathfrak{m}_R$, and $P T_1$ is principal, so $P S_0$ is principal. This contradicts Steps 2 and 3. $\square$

The theorem covers, for example, the centers $(x + a y,\ z + b x)$ with $a, b \in F$, $(x - y^2, z)$ and $(y - x^2, z - x^3)$. A computation in Section 3.24 shows that $\sigma_0$ is one of the 144 regular cones with entries at most 3, out of 2515, that toric star subdivisions of the octant do not reach, and that 3 is the least bound for such a cone. Theorem 12.8.12 is stronger than the toric statement, because it allows every regular center.

**Corollary 12.8.13 ($\mathrm{Fac}_3$ is false).** Over each field $k$ and in each characteristic, $\mathrm{Fac}_3$ fails for $U = \mathbb{A}^4_k$ with coordinates $(t, x, y, z)$ and
$$\mathcal{K} = (x^3 y^3 z^2,\ x^4 y z^3,\ y^9,\ x^5 z^3).$$

Node: SG000000C4 · Lean: none yet

*Proof.* The exponents of $\mathcal{K}$ in $(x, y, z)$ are $u_0 = (3, 3, 2)$ and
$$u_0 + u_1 = (4, 1, 3), \qquad u_0 + u_2 = (0, 9, 0), \qquad u_0 + u_3 = (5, 0, 3).$$
For $w \in \mathbb{R}^3_{\ge 0}$, the exponent $u_0$ minimizes $\langle w, \cdot \rangle$ on the four exponents if and only if $\langle w, u_j \rangle \ge 0$ for $j = 1, 2, 3$, and by Lemma 12.8.11 this is the cone $\sigma_0$. So $\sigma_0$ is the cone of the vertex $u_0$ in the normal fan of the Newton polyhedron of $\mathcal{K}$. The normalized blowup of a monomial ideal is the toric variety of the normal fan of its Newton polyhedron [Ful93]. So the normalized blowup $Z$ of $\mathcal{K}$ has the affine chart $\operatorname{Spec} k[t] \otimes_k k[\sigma_0^\vee \cap \mathbb{Z}^3] = \operatorname{Spec} k[t, X_1, X_2, X_3]$. Let $\zeta$ be the generic point of the line $X_1 = X_2 = X_3 = 0$ in this chart. Then
$$\mathcal{O}_{Z,\zeta} = k(t)[X_1, X_2, X_3]_{(X_1, X_2, X_3)},$$
which is $S_0$ over $F = k(t)$. So $\zeta \in \mathrm{Reg}\, Z$, $\dim \mathcal{O}_{Z,\zeta} = 3$, and $\alpha(\zeta)$ is the generic point of the $t$-line, so $\dim \overline{\alpha(\zeta)} = 1$ and $\mathcal{O}_{U,\alpha(\zeta)} = k(t)[x, y, z]_{(x, y, z)}$, which is $R$ over $F$. If $\mathrm{Fac}_3$ held for $(U, \mathcal{K})$, then $S_0$ would be an iterated monoidal transform of $R$ by Lemma 12.8.10. This contradicts Theorem 12.8.12. $\square$

In this example $V_1 = \mathbb{A}^4$ is regular, so $L$ is empty and $\mathrm{Fac}_3^L$ has no content. Section 3.24 puts the same local ring over a singular point of a projective toric 4-fold. We describe the construction and then prove what it shows.

**Example 12.8.14 (the toric pair of Construction 3.24.19).** Work in $N = \mathbb{Z}^4$ with coordinates $(t, x, y, z)$. Put $f = (2, 1, 1, 1)$, let $e_x, e_y, e_z$ be the unit vectors of the last three coordinates, and put $v_5 = (-1, -1, -1, -1)$. Then $f + e_x + e_y + e_z + 2 v_5 = 0$, and the cones over the proper subsets of $\{f, e_x, e_y, e_z, v_5\}$ form the fan of $V_1 = \mathbb{P}(1, 1, 1, 1, 2)$. The cone $C = \langle f, e_x, e_y, e_z \rangle$ has determinant 2, and the other four maximal cones have determinant $\pm 1$. So $\mathrm{Sing}\, V_1$ is one point $p_1$, of type $\frac12(1,1,1,1)$. The face $\tau_1 = \langle e_x, e_y, e_z \rangle$ of $C$ and of $C' = \langle e_x, e_y, e_z, v_5 \rangle$ gives a curve $V(\tau_1)$ from $p_1$ to the regular fixed point $p_1'$ of $C'$, and its generic point $\eta_1$ has the local ring $R = k(t)[x, y, z]_{(x, y, z)}$.

Let $\pi(t, x, y, z) = (x, y, z)$. The model $V_0$ is the toric variety of the fan $\Sigma_0$ that we get from the common refinement of the fan of $V_1$ and the cones $\pi^{-1}(\rho)$, for $\rho$ in the normal fan of $\mathcal{K}$ of Corollary 12.8.13, by the star subdivisions at $r = (1, 1, 1, 1)$ and $r' = (-2, 1, 1, 1)$. The common refinement is the normal fan of a Minkowski sum of polytopes, and star subdivisions keep projectivity, so $V_0$ is projective. In it the cone $\{0\} \times \sigma_0$ is a face of exactly two maximal cones, $D = \langle \sigma_0, r \rangle$ with $\det D = 1$ and $D' = \langle \sigma_0, r' \rangle$ with $\det D' = -2$. The curve $\Gamma = V(\sigma_0) \subseteq V_0$ has the generic point $\eta_2$ with
$$\mathcal{O}_{V_0, \eta_2} = k(t)[a, b, c]_{(a, b, c)}, \qquad x = b c^2, \quad y = a b c, \quad z = a^3 b,$$
which is $S_0$ over $k(t)$, and $\eta_2$ maps to $\eta_1$. Its two ends are the fixed point $p_2$ of $D$, which is regular and maps to the singular point $p_1$, and the fixed point $z$ of $D'$, which is singular and maps to the regular point $p_1'$. The monomial valuation $v$ of weight $w = (1, 4, 4, 5)$, the sum of the generators of $D$, has the center $p_2$ on $V_0$ and $p_1$ on $V_1$, so $v \in N$ and $p_2 \in L$. The monomial valuation $v'$ of weight $w' = (-2, 4, 4, 5) = g_1 + g_2 + g_3 + r'$ has the center $z$ on $V_0$ and $p_1'$ on $V_1$, so $v' \in N$.

Each number in this example is a finite integer computation. Construction 3.24.19 gives each of them, and the scripts of research note 83 check them with exact arithmetic. We do not repeat the computations of the refinement here. Exercise 3 asks for the coordinates of $w$ and $w'$.

**Theorem 12.8.15 (Claim A and $\mathrm{Fac}_3^L$ fail for the toric pair).** Run Steps 1 to 4 of the proof of Theorem 3.24.13 on the triple $(V_0, V_1, N)$ of Example 12.8.14, with any principalization $W_1$ of Step 3 by blowups along regular centers.

1. $\eta_2$ lies in the fundamental locus $\Phi$ of $V_2 \dashrightarrow V_3$. A component of $\Phi$ through $\eta_2$ meets $L$ at $p_2$ and is not contained in $\alpha^{-1}(\mathrm{Sing}\, V_1)$. So Claim A fails, through its case $d = 1$, and $\mathrm{Fac}_3^L$ is false for this triple. This holds for each choice in Step 2, over each field and in each characteristic.
2. With the choice $J = \mathcal{O}$ in Step 2, so that $V_2 = V_0$, the condition (A$^{\rm w}$) fails: for each open $\tilde U_2$ with $L \subseteq \tilde U_2 \subseteq U_2$, the closure of $\Phi \cap \tilde U_2$ contains $z \in B$.
3. The conclusion of $\mathrm{Fund}_4$ holds for $(V_0, V_1)$.

Node: SG000000C5 · Lean: none yet

*Proof.* Since $V_0$ dominates $V_1$, the graph of Step 1 is $V_0$ itself, and the ideal $I$ of Step 1 is the unit ideal. The choice $J = \mathcal{O}$ in Step 2 gives $V_2 = V_0$, with $\alpha$ the toric morphism. Another choice of $J$ changes $V_2$ only over $\mathrm{Sing}\, V_0$, and $\eta_2$ is a regular point of $V_0$. So the local ring of $V_2$ at $\eta_2$ is $S_0$ over $k(t)$ for each choice, and $p_2 \in \overline{\{\eta_2\}}$ because $\sigma_0 \subseteq D$.

(1) Suppose that $\gamma^{-1}$ is a morphism near $\eta_2$, and put $q = \gamma^{-1}(\eta_2)$. Then $\beta(q) = \alpha(\eta_2) = \eta_1 \in U_1$, so $q \in \beta^{-1}(U_1) \cong W_1$, where $\gamma$ is the morphism $\tau$. The morphism $\gamma \circ \gamma^{-1}$ is the identity on a dense open set, and $V_2$ is separated, so $\tau(q) = \eta_2$. The local homomorphisms $\mathcal{O}_{V_2,\eta_2} \to \mathcal{O}_{W_1,q} \to \mathcal{O}_{V_2,\eta_2}$ are inclusions in the function field with the identity as composite, so $\mathcal{O}_{W_1,q} = S_0$. The base change of $W_1 \to U_1$ to $\operatorname{Spec} R$ is flat and keeps the centers regular, so, as in the proof of Lemma 12.8.10, $\mathcal{O}_{W_1,q}$ is an iterated monoidal transform of $R$. This contradicts Theorem 12.8.12 over $F = k(t)$. So $\eta_2 \in \Phi$. A component $\Gamma_2$ of $\Phi$ through $\eta_2$ contains $p_2 \in L$, and $\alpha(\eta_2) = \eta_1 \in U_1$, so $\Gamma_2 \not\subseteq \alpha^{-1}(\mathrm{Sing}\, V_1)$. With $d = \dim \overline{\alpha(\Gamma_2)}$ as in Claim A, $d \ne 2$ by Lemma 3.24.11, and $d \ne 0$ because $\alpha(\eta_2)$ is the generic point of a curve. So $d = 1$. The point $\eta_2$ satisfies all the conditions of $\mathrm{Fac}_3^L$, and $\tau$ is not a local isomorphism over it.

(2) The set $\tilde U_2$ is open and contains $p_2$, so it contains its generization $\eta_2$. Hence $\eta_2 \in \Phi \cap \tilde U_2$, and $z \in \overline{\{\eta_2\}} \subseteq \overline{\Phi \cap \tilde U_2}$. Also $\alpha(z) = p_1'$ is regular, so $z \in A$, and $z$ is singular on $V_2 = V_0$, so $z \in B$ and $z \notin \tilde U_2$.

(3) Take a common refinement of the two fans and a toric resolution of it by star subdivisions (the toric resolution theorem of Cox, Little and Schenck, Toric Varieties, Chapter 11; see [Ful93]). It gives a regular projective toric $W$ that dominates $V_0$ and $V_1$, and each valuation has a regular center on $W$. $\square$

Part 3 shows that Example 12.8.14 is not a counterexample to $\mathrm{Fund}_4$. It is a counterexample to the method of Claim A. Part 2 depends on the choice $J = \mathcal{O}$: the point $z$ lies in $\mathrm{Sing}\, V_0$, and another choice in Step 2 can change $V_2$ over $z$. For the other choices part 2 is open. Part 1 needs that $W_1$ is a composite of blowups. For the weak choice of $W_1$ that Lemma 3.25.3 allows, $\eta_2$ need not lie in $\Phi$ (Remark 3.26.6).

### Why the kernel is (A$^{\rm w}$) and what $\mathrm{RSF}_3$ would give

Claim A follows from $\mathrm{Fac}_3^L$, and Theorem 12.8.15 shows that $\mathrm{Fac}_3^L$ fails. So the kernel cannot be a direct factorization statement. Two weaker statements suggest themselves: a weaker condition on the fundamental locus, and a weaker factorization. Section 3.24 took the first, and Section 3.25 studied the second. We explain both.

Step 6 of the proof of Theorem 3.24.13 needs only that the closed set $\bar G$ of Step 5 does not reach the centers over $\mathrm{Reg}\, V_1$ that lie outside the open set where Step 5 works. This is exactly (A$^{\rm w}$): Proposition 3.24.21 shows that K1 and (A$^{\rm w}$) give the conclusion of $\mathrm{Fund}_4$ (Theorem 12.7.13), and that Claim A implies (A$^{\rm w}$) (Remark 12.7.14, part 1). The converse fails. Replace $V_0$ in Example 12.8.14 by a toric resolution that keeps the regular cones $D$ and $\sigma_0$. Then $V_2 = V_0$ is regular, so $B$ is empty and (A$^{\rm w}$) holds with $\tilde U_2 = U_2$, while Claim A still fails by Theorem 12.8.15, part 1. So (A$^{\rm w}$) is strictly weaker than Claim A, and it is the weakest condition of its kind that Steps 5 and 6 can use. This is why K2 is (A$^{\rm w}$).

The second way keeps the shape of Claim A but asks for less than direct factorization. Strong factorization allows a common model above $R$ and $S$. At the generic point $\eta_2$ of a bad curve $\Gamma$ one would blow up $V_2$ along centers through $\Gamma$ and choose $W_1$ again, so that the two sides meet near $\eta_2$. One modification near $\eta_2$ must serve all the valuations at the same time. So the local input is not local strong factorization along one valuation, but the relative form below.

**Definition 12.8.16 (relative strong factorization).** Let $R \subseteq S$ be regular local rings of dimension 3 with the same fraction field, with $S$ dominating $R$ and essentially of finite type over $R$. The pair has *relative strong factorization*, written $\mathrm{RSF}(R, S)$, if there are a composite $Y \to \operatorname{Spec} R$ of blowups along regular centers, a projective birational morphism $Z \to \operatorname{Spec} R$, and a point $\zeta \in Z$ with $\mathcal{O}_{Z,\zeta} = S$, such that $Y \to Z$ is a morphism over a neighborhood of $\zeta$, and $Y \times_Z \operatorname{Spec} S \to \operatorname{Spec} S$ is a composite of blowups along regular centers. For an ideal $\mathcal{K}$ of $R$ with $\mathcal{K} S$ invertible, the *strong variant* asks in addition that the centers of $Y \to \operatorname{Spec} R$ lie over the non-invertible locus of $\mathcal{K}$. $\mathrm{RSF}_3$ is the statement that $\mathrm{RSF}(R, S)$ holds for all such pairs. The second composite may be empty: the empty composite is the identity. Lemma 12.8.17 needs only this.

This is Definition 3.25.8 (Node SG000000CG).

**Lemma 12.8.17 ($\mathrm{RSF}$ gives local strong factorization).** If $\mathrm{RSF}(R, S)$ holds, then $(R, S)$ has local strong factorization along each valuation $\nu$ that dominates $S$.

Node: SG000000CG · Lean: none yet

*Proof.* Let $T$ be the local ring of the center of $\nu$ on $Y \times_Z \operatorname{Spec} S$. This scheme is an open part of a localization of $Y$, so $T$ is a local ring of $Y$, and following the center of $\nu$ through the first composite shows that $T$ is an iterated monoidal transform of $R$, as in the proof of Lemma 12.8.10. Following the center through the second composite shows that $T$ is an iterated monoidal transform of $S$. It is regular, because a blowup of a regular scheme along a regular center is regular, and $\nu$ dominates it. $\square$

The converse is open. Local strong factorization along each valuation gives, by the compactness of the Zariski-Riemann space, finitely many local solutions, and there is no known reason for them to glue to one modification.

**Theorem 12.8.18 (toric relative strong factorization for $\sigma_0$, cited).** Over each field $F$, $\mathrm{RSF}(R, S_0)$ holds in its strong variant for the ideal $\mathcal{K}$ of Corollary 12.8.13, with torus-invariant centers. On the side of $R$, 14 smooth star subdivisions at 2-dimensional cones of the octant give a regular fan $F_1$ with 24 maximal cones that refines the normal fan of $\mathcal{K}$, and each of its centers lies in the non-invertible locus of $\mathcal{K}$. The cone $\sigma_0$ is the union of 6 maximal cones of $F_1$. On the side of $S_0$, these 6 cones come from $\sigma_0$ by 5 smooth star subdivisions: at $\langle g_1, g_3 \rangle$ with the new ray $(2, 2, 3)$, at $\langle g_1, g_2 \rangle$ with $(1, 2, 4)$, at $\langle g_3, (2,2,3) \rangle$ with $(4, 3, 3)$, at $\langle g_2, (1,2,4) \rangle$ with $(2, 3, 5)$, and at $\langle g_1, (2,2,3) \rangle$ with $(2, 3, 6)$.

Node: SG000000CH · Lean: none yet

This is Theorem 3.25.10, with the table of the 14 stars. Each claim is a finite computation with integer vectors. We check the side of $S_0$ here. Each new ray is the sum of the two generators of its center: $(0,1,3) + (2,1,0) = (2,2,3)$, $(0,1,3) + (1,1,1) = (1,2,4)$, $(2,1,0) + (2,2,3) = (4,3,3)$, $(1,1,1) + (1,2,4) = (2,3,5)$, and $(0,1,3) + (2,2,3) = (2,3,6)$. So each step is a smooth star subdivision, it replaces each cone that contains the center by two cones of the same determinant, and all cones stay regular. Each new ray satisfies $\langle w, u_j \rangle \ge 0$ for $j = 1, 2, 3$, so it lies in $\sigma_0$. In the coordinates of Lemma 12.8.11 the first center $\langle g_1, g_3 \rangle$ is the curve $X_1 = X_3 = 0$ of $\operatorname{Spec} S_0$, and the second one is the strict transform of the curve $X_1 = X_2 = 0$. Exercise 6 asks for the side of $R$.

So $\mathrm{RSF}$ holds at the generic point of the bad curve of Example 12.8.14. Proposition 3.25.11 (Node SG000000CJ) lifts these stars to $V_2$ and shows that, with the weak Step 3, the failure of (A$^{\rm w}$) at $z$ disappears near $\Gamma$. Section 3.25 also proves $\mathrm{RSF}(R, S_\sigma)$ for each regular cone in the octant with entries at most 2, and for 418 of the 429 classes of cones with entries at most 3 (Theorem 3.25.12). Section 3.26 extends this computation (Theorem 3.26.19). Each class with entries at most 4 has a certificate, including the 11 classes that Theorem 3.25.12 left open, and 5494 of the 5496 classes with entries at most 5 have one. So $\mathrm{RSF}(R, S_\sigma)$ holds for these cones. The two classes without a certificate are $\langle (0,1,3), (1,2,5), (5,2,0) \rangle$ and $\langle (0,2,3), (1,4,5), (5,3,0) \rangle$, and they are open. Toric $\mathrm{RSF}_3$ follows from the strong factorization conjecture of Oda (Proposition 3.25.13), which is open in dimension 3 [AKMW02, Section 0.5], with special cases by Da Silva and Karu [DSK11]. For valuations of rank 1 and rational rank 3, local strong factorization in dimension 3 holds in each characteristic (Proposition 3.25.14, Node SG000000CN), from the toric theorem of Karu [Kar03] (Theorem 3.24.23).

What $\mathrm{RSF}_3$ would give is the local input (N1) of the open list of Section 3.25: a modification of both sides near the generic point of one bad curve. It would not give the other four items of that list:

- (N2) the closures of the new centers stay regular, also at the points of $\Gamma$ over $\mathrm{Sing}\, V_1$;
- (N3) the modification creates no new component of $\Phi$ through $L$;
- (N4) the alternating blowups along $\Gamma$ terminate;
- (N5) the weak principalization at the closed points, which is K1.

Section 3.70 adds a sharper limit. In Example 12.8.14 the curve $\Gamma$ is not a component of $\Phi$. The component is the surface $S_{13} = V(\langle g_1, g_3 \rangle)$, whose generic point $\xi$ maps to $\eta_1$ and has a local ring of dimension 2 that is not reachable from $R$ (Corollary 3.70.3). Every repair that makes $V_2 \dashrightarrow V_3$ a morphism over $\eta_\Gamma$ must change $V_2$ near $\xi$ (Theorem 3.70.5, part 1), and each solution of the gluing problem must change $V_2$ at $z$ (Corollary 3.70.6, part 4). So a repair along the curve alone, which is what $\mathrm{RSF}_3$ at $\eta_\Gamma$ provides, cannot be enough in general.

### Kernel K2: the condition (A$^{\rm w}$)

**Conjecture 12.8.19 (K2, Conjecture 12.1.10).** Let $k$ be an algebraically closed field of characteristic $p > 0$, and assume K1 over $k$. Let $(V_0, V_1, N)$ be as in $\mathrm{Fund}_4$. Then the principalizations in Steps 2 and 3 of the proof of Theorem 3.24.13 (Construction 12.7.11) can be chosen such that the admissible pair $(V_2, V_3)$ that they give satisfies (A$^{\rm w}$) of Definition 12.8.3.

Node: SG000000C9 · Lean: `Singularity.T8FundamentalRoute.KernelTwoFour` (a named Prop, for the models of Zariski, with complete normal models in place of projective ones)

The faithful Lean form is `Singularity.T8KernelsQP.KernelTwoProjective`, for one function field, and `Singularity.T8KernelsQP.KernelTwoFourProjective` over each algebraically closed field of characteristic $p$ (pull request #922). All four models $V_0$, $V_1$, $V_2$ and $V_3$ are projective and normal, as in Construction 12.7.11. Given Step 5 in the form `Singularity.T8KernelsQP.RemovalStepProjective`, it is equivalent to $\mathrm{Fund}_4$ in the form `Singularity.T8KernelsQP.FundamentalPairProjective` (`Singularity.T8KernelsQP.kernelTwoProjective_iff`). One direction is Theorem 12.7.13. For the other, the trivial pair $V_2 = V_3 = W$ of a model $W$ as in $\mathrm{Fund}_4$ satisfies (A$^{\rm w}$) (Proposition 3.67.3, part 2, and Remark 12.1.16). So the Lean form asserts nothing beyond what K1 and K2 give through Theorem 12.7.13. Unlike the older projective form `Singularity.T8RemovalModel.KernelTwoProj`, it does not contain $\mathrm{RegChow}_4$.

Status: open for each prime $p$. The Lean form also asks for the existence of the models $V_2$ and $V_3$ of Construction 12.7.11, which the handbook builds from K1 (Conjecture 12.1.10). So the faithful Lean form is equivalent to $\mathrm{Fund}_4$ given Step 5, and it is not a smaller problem.

In K2, Step 3 may use any regular $W_1$, projective and birational over $U_1$, that dominates $\alpha^{-1}(U_1)$, because this is all that the later steps use (Proposition 12.8.5, part 1). We call this the *weak reading* of Step 3. The *strong reading* asks that $W_1 \to U_1$ be a composite of blowups along regular centers, which makes $(V_2, V_3)$ a strong admissible pair. Several results below hold for one reading only, and we say which.

**Proposition 12.8.20 (known cases of K2).** Let $(V_2, V_3)$ be an admissible pair for $(V_0, V_1, N)$.

1. If $B = \emptyset$, then (A$^{\rm w}$) holds with $\tilde U_2 = U_2$.
2. If no component of $\Phi$ meets $L$, then (A$^{\rm w}$) holds with $\tilde U_2 = U_2 \setminus \Phi$. This is the case if $V_1$ is regular, because then $L$ is empty.
3. Assume K1. If $V_0$ is regular, then the choice $J = \mathcal{O}$ in Step 2 gives an admissible pair with (A$^{\rm w}$), for each choice in Step 3.
4. If a component of $\Phi$ meets both $L$ and $B$, then (A$^{\rm w}$) fails for this pair.

Lean: `Singularity.weakPatching_of_subset` (part 1) and `Singularity.not_weakPatching_of_meets` (part 4), both proved, in the topological form of Corollary 12.7.16

*Proof.* (1) Here $A \subseteq U_2$, so $\overline{\Phi \cap U_2} \cap A \subseteq A \subseteq U_2$. (2) The set $\Phi$ is closed, so $\tilde U_2 = U_2 \setminus \Phi$ is open. A point of $L$ that lies in $\Phi$ lies in a component of $\Phi$ that meets $L$, so $L \cap \Phi = \emptyset$ and $L \subseteq \tilde U_2$. Then $\Phi \cap \tilde U_2 = \emptyset$, and the condition holds. If $V_1$ is regular, no center on $V_1$ is singular, so $L = \emptyset$. (3) With $V_0 = U_0$ regular, Step 2 takes a principalization $W_0 \to V_0$ of the ideal $I$ of Step 1, which K1 gives, and $X_1 = W_0$. The ideal $I \mathcal{O}_{W_0}$ is invertible, so its blowup is an isomorphism, and $V_2 = W_0$ is regular. So $U_2 = V_2$, $B = \emptyset$, and part 1 applies. (4) Let $\Gamma_i$ be the component, with generic point $\eta_i$, and let $\tilde U_2$ be as in (A$^{\rm w}$). Take $p \in \Gamma_i \cap L$. Then $p \in \tilde U_2$, and $\tilde U_2$ is open, so $\eta_i \in \tilde U_2$. So $\Gamma_i = \overline{\{\eta_i\}} \subseteq \overline{\Phi \cap \tilde U_2}$. Take $b \in \Gamma_i \cap B$. Then $b \in \overline{\Phi \cap \tilde U_2} \cap A \subseteq \tilde U_2 \subseteq U_2$, but $b \notin U_2$. $\square$

Part 3 does not give a new case of $\mathrm{Fund}_4$: when $V_0$ is regular, Proposition 12.8.25 below proves $\mathrm{Fund}_4$ directly from K1. Parts 1, 2 and 4 are Corollary 3.67.5, parts 1, 2 and 4, and Corollary 12.7.16, parts 1, 2 and 4. Part 4 is the mechanism of Theorem 12.8.15, part 2, where the component through $\eta_2$ meets $L$ at $p_2$ and $B$ at $z$.

A single component is not the only obstruction. The exact test uses chains.

**Theorem 12.8.21 (the chain criterion, Theorem 12.7.15).** Let $(V_2, V_3)$ be an admissible pair, and let $\Gamma_1, \dots, \Gamma_n$ be the irreducible components of $\Phi$. Call $i \to j$ a *link* if $\Gamma_i \cap \Gamma_j \cap A \ne \emptyset$. A *bad chain* is a sequence $i_0, \dots, i_m$ with $m \ge 0$ such that $\Gamma_{i_0} \cap L \ne \emptyset$, $i_k \to i_{k+1}$ for each $k < m$, and $\Gamma_{i_m} \cap B \ne \emptyset$. Then (A$^{\rm w}$) holds if and only if there is no bad chain.

Lean: `Singularity.weakPatching_iff_not_hasBadChain`

This is Theorem 3.67.4, applied with $X = V_2$, $U = U_2$ and $A = \alpha^{-1}(U_1)$. Section 12.7 proves it in full as Theorem 12.7.15. Its proof is a short argument in general topology, and the Lean theorem proves the topological form, with a finite index type. Proposition 12.8.20, part 4, is the case $m = 0$. Example 3.67.6 (Example 12.7.17 and Example 12.8.31) shows a finite space where only a chain with $m \ge 1$ shows the failure. We know no such chain on a 4-fold.

For toric pairs there is a positive result, and it shows how much depends on the reading of Step 3.

**Theorem 12.8.22 (toric pairs, cited).** Let $(V_0, V_1)$ be a pair of projective toric 4-folds with the same torus, and let $V_2$ be toric with a toric morphism $\alpha \colon V_2 \to V_1$ and $L \subseteq U_2$.

1. In the weak reading, let $W_1$ be a toric resolution of $\alpha^{-1}(U_1)$ by star subdivisions that keeps each regular cone over $U_1$. Then (A$^{\rm w}$) holds with $\tilde U_2 = U_2$ (Proposition 3.26.5).
2. In the strong reading, for the pair of Example 12.8.14 with $V_2 = V_0$, the condition (A$^{\rm w}$) fails for each toric $W_1$ that is a sequence of stars over $U_1$ and refines the fan of $V_2$ over $U_1$ (Corollary 3.26.10).

Lean: none yet

Part 1 is a known case of K2 for toric pairs, in the weak reading. Remark 3.26.6 explains why it does not touch Theorem 12.8.15: there $\sigma_0$ is a regular cone over $U_1$, so the weak $W_1$ keeps it, and $\eta_2$ is not in $\Phi$. Part 1 uses the toric description of $\Phi$, and it says nothing about pairs that are not toric. Outside the toric case, a $W_1$ that keeps the regular locus of $\alpha^{-1}(U_1)$ and is regular needs a resolution of $\alpha^{-1}(U_1)$, which is the problem itself.

The results of Section 3.70 bound the strategies for K2 in the strong reading. We collect them.

**Theorem 12.8.23 (limits of the repairs, cited).** Let $(V_0, V_1)$ be the pair of Example 12.8.14, in each characteristic, with $V_2 = V_0$.

1. For each strong admissible pair $(V_2, V_3)$, the surface $S_{13}$ is an irreducible component of $\Phi$, and the curve $\Gamma$ is not (Corollary 3.70.6, part 1).
2. Conjecture 3.24.25, patching along curves, fails in the reading where $V_2' \to V_2$ is an isomorphism over $V_2 \setminus \Gamma$ (Corollary 3.70.6, part 2).
3. A sequence of modifications of $V_2$, each an isomorphism off a closed set of dimension at most 1, never removes the points over $\eta_\Gamma$ from the fundamental locus (Corollary 3.70.6, part 3).
4. If a proper birational $V_2' \to V_2$ is an isomorphism over a neighborhood of $z$, then (A$^{\rm w}$) fails for each pair $(V_2', V_3')$ as in Lemma 3.70.4 (Theorem 3.70.5, part 2).

Lean: none yet

These results do not show that K2 fails. They show that a proof of K2 must change $V_2$ along surfaces and at the singular points of $V_2$ over $\mathrm{Reg}\, V_1$. Problem 3.67.16 states the form of the gluing that the method needs, and whether it is equivalent to $\mathrm{Fund}_4$ is open. Remark 3.67.15 shows that two valuations, $v$ and $v'$ of Example 12.8.14, already form a bad chain of length 0.

The local form of K2 at one curve is Conjecture 3.24.25 (Node SG000000C9): given projective birational morphisms $\alpha \colon V_2 \to V_1$ and $\beta \colon V_3 \to V_1$ of normal 4-folds with $\beta^{-1}(\mathrm{Reg}\, V_1)$ regular, and a curve $\Gamma$ in the fundamental locus of $V_2 \dashrightarrow V_3$ with $\alpha(\Gamma)$ a curve that meets $\mathrm{Sing}\, V_1$, find composites of blowups along regular centers $V_2' \to V_2$ over $\mathrm{Reg}\, V_2$ near $\alpha^{-1}(\mathrm{Sing}\, V_1)$ and $V_3' \to V_3$ over $\beta^{-1}(\mathrm{Reg}\, V_1)$, both isomorphisms off a neighborhood of $\Gamma$, such that $V_2' \dashrightarrow V_3'$ is a morphism near the generic point of $\Gamma$. Under $\mathrm{Princ}_4$ it holds when $\Gamma$ is a component of the fundamental locus (Proposition 3.67.9). Theorem 12.8.23, part 1, shows that in the main example $\Gamma$ is not a component.

### Kernel K3: $\mathrm{Fund}_4$

**Conjecture 12.8.24 (K3, $\mathrm{Fund}_4$, Conjecture 3.24.3).** Let $k$ be an algebraically closed field of characteristic $p > 0$. Let $K/k$ be a function field of transcendence degree 4, let $V_0$ and $V_1$ be normal projective models of $K/k$, and let $N$ be the set of the valuations of $K/k$ whose center on $V_0$ or on $V_1$ is a regular point. Then there is a normal projective model $W$ of $K/k$, with birational morphisms $W \to V_0$ and $W \to V_1$, such that each $\nu \in N$ has a regular center on $W$.

Node: SG000000BQ · Lean: `Singularity.FundamentalTheoremFour` (the statement only, with complete models in place of projective models)

The faithful Lean form is `Singularity.T8KernelsQP.FundamentalPairProjective`, for one function field, with projective normal models $V_0$, $V_1$ and $W$ (Definition 12.6.1).

Status: open for each prime $p$. It follows from K1 and K2 (Proposition 12.1.12), and it gives Target T8 over $k$ (Proposition 12.1.7). In Lean, both arrows are proved for the models of Zariski with named hypotheses (boxes E5 and E8). With boxes E9 and A1n, the first arrow has only K1, Step 5 and K2 as hypotheses, and the second arrow has only $\mathrm{Fund}_4$ as a hypothesis. In the faithful forms, the first arrow is `Singularity.T8KernelsQP.fundamentalPairProjective_of_kernelTwoProjective`, from Step 5 and K2, and Step 5 follows from K1 and the projective bridge of Section 12.14 (`Singularity.T8KernelsQP.removalStepProjective_of_kernelOne`). The second arrow is `Singularity.T8KernelsQP.patchFour_conclusion_of_fundamentalPairProjective`, with only $\mathrm{Fund}_4$ as a hypothesis. Section 12.9 lists them.

The deduction of K3 from K1 and K2 is Proposition 3.24.21 together with Lemma 3.25.3, and Section 12.7 writes it in full (Theorem 12.7.13). We do not repeat it. Here are the known cases of K3 itself.

**Proposition 12.8.25 (known cases of K3).**

1. Over an algebraically closed field of characteristic 0, the conclusion of $\mathrm{Fund}_4$ holds.
2. In dimension at most 3, $\mathrm{Fund}_n(k)$ of Definition 12.6.1 holds over each algebraically closed field $k$ (Corollary 12.6.7 for $n = 3$, Theorem 12.5.8 for $n = 2$, and for $n = 1$ because a normal curve is regular).
3. Assume K1 over $k$. If $V_0$ or $V_1$ is regular, then the conclusion of $\mathrm{Fund}_4$ holds for $(V_0, V_1, N)$, with a regular $W$.
4. Over each field, if $V_0$ and $V_1$ are projective toric 4-folds with the same torus, then the conclusion of $\mathrm{Fund}_4$ holds, with a regular toric $W$.
5. If $N_0 \subseteq N$ is a finite set of divisorial valuations, then the conclusion of $\mathrm{Fund}_4$ holds for $N_0$ in place of $N$ (Proposition 3.67.13, which is Proposition 12.7.18).

Lean: part 5 is `Singularity.T8FundamentalRoute.fundamentalOn_of_divisorial` (box E7), proved for the models of Zariski with `Singularity.T8Reductions.CompleteNormalCompletion` as a hypothesis. Box E9n proves this hypothesis, as `Singularity.T8BridgeNagataFree.completeNormalCompletion` (pull request #938). The other parts are not in Lean.

*Proof.* (1) Theorem 12.4.9 gives resolution over $k$ in characteristic 0, and resolution of the normalized graph of $V_0 \dashrightarrow V_1$ by a projective morphism gives a regular projective $W$ that dominates both models. This is the converse half of Theorem 3.24.4. Each valuation has a regular center on a regular $W$. (2) This is Corollary 12.6.7 and Theorem 12.5.8. For $n = 1$ the two normal projective models are equal and regular, so $W = V_0$ works.

(3) By symmetry let $V_1$ be regular. Let $\Gamma \subseteq V_0 \times V_1$ be the closure of the graph of $V_1 \dashrightarrow V_0$. The projection $\Gamma \to V_1$ is projective and birational, so $\Gamma \cong \mathrm{Bl}_J V_1$ for a coherent ideal $J$ [Har, Theorem II.7.17]. K1 applied to $J$ on the regular 4-fold $V_1$ gives $\sigma \colon W \to V_1$, projective and birational, with $W$ regular and $J \mathcal{O}_W$ invertible. By the universal property of the blowup, $\sigma$ factors through $\Gamma$, so $W$ dominates $V_0$ and $V_1$. The model $W$ is regular, hence normal, and it is projective because $W \to V_1$ is projective and $V_1$ is projective. Each valuation of $K/k$ has a center on the projective $W$, and the center is a regular point. So each $\nu \in N$ has a regular center on $W$.

(4) The fans $\Sigma_0$ and $\Sigma_1$ are complete and are the normal fans of polytopes $P_0$ and $P_1$. Their common refinement is the normal fan of $P_0 + P_1$, so its toric variety is projective, and it dominates $V_0$ and $V_1$. A sequence of star subdivisions turns it into a regular fan (the toric resolution theorem of Cox, Little and Schenck, Toric Varieties, Chapter 11; see [Ful93]), and each star subdivision keeps projectivity. The result $W$ is regular, projective, and dominates both models, so each valuation has a regular center on it.

(5) This is Proposition 3.67.13. Section 12.7 proves it as Proposition 12.7.18, and we do not repeat the proof here. $\square$

Part 3 is the remark after Proposition 3.24.21 that $\mathrm{Fund}_4$ is easy when $V_0$ is regular, and its proof does not use K2. Part 4 contains Theorem 12.8.15, part 3. Part 5 is the case of finitely many divisorial valuations, and it does not use K1. For a finite set $N_0$ that contains a valuation that is not divisorial, $\mathrm{Fund}_4(N_0)$ is in the open list of Section 3.67. Section 12.18 studies this finite form. It proves it for finitely many valuations of rank 1 and rational rank 4 (Theorem 12.18.27), for one valuation with local uniformization together with finitely many Abhyankar valuations of rank 1 (Theorem 12.18.45), and in other cases. It states the open core as Problems 12.18.30, 12.18.31, 12.18.49 and 12.18.50. None of these cases is $\mathrm{Fund}_4$ in characteristic $p$ for two singular models that are not toric.

### Kernel K4: the change of the base field

**Conjecture 12.8.26 (K4, Conjecture 12.1.11).** Let $p$ be a prime. Assume that local uniformization holds in each transcendence degree at most 4 over each field of characteristic $p$, and that each variety of dimension at most 4 over each algebraically closed field of characteristic $p$ has a resolution. Then each variety of dimension at most 4 over each field of characteristic $p$ has a resolution.

Lean: `Singularity.ResolutionBaseChangeFour` (the statement only).

Status: open, as far as we know. Section 12.1 notes that no known argument uses the premise on algebraically closed fields. So for a field that is not algebraically closed, K4 asks for the conclusion of Conjecture 2.7.13 over that field, and no known argument makes this easier than Conjecture 2.7.13 itself.

Here a resolution is meant in the sense of Section 2.3, as in Conjecture 2.7.13.

**Proposition 12.8.27 (known cases of K4).** Let $p$ be a prime and $k$ a field of characteristic $p$.

1. If $k$ is algebraically closed, then the conclusion of K4 over $k$ is part of its premise.
2. In dimension at most 3 the conclusion of K4 holds over each field of characteristic $p$, with no premise.

Lean: none yet

*Proof.* Part 1 is clear. For part 2, a variety over a field is a reduced Noetherian scheme of finite type over a field, hence quasi-excellent. Theorem 2.1.4 of Cossart and Piltant gives a proper birational morphism from a regular scheme that is an isomorphism over the regular locus, and it states that $\mathrm{Res}(p, 3)$ holds for each $p$. $\square$

Characteristic 0 is not a case of K4, because K4 is a statement in characteristic $p$. Over perfect fields that are not algebraically closed, K4 is open in dimension 4. We list the obstructions that we know, each with a reference in this handbook.

**Remark 12.8.28 (why the base change is hard).** Let $X$ be a variety of dimension 4 over a field $k$ of characteristic $p$, and let $\bar k$ be an algebraic closure.

1. *Descent of a resolution.* A resolution $X'' \to X_{\bar k}$ is defined over a finite extension $k'$ of $k$. If $k'/k$ is Galois with group $G$, one would like a $G$-equivariant resolution and then the quotient. In characteristic 0 the canonical resolution is equivariant. In characteristic $p$ no canonical resolution is known in dimension 4, and a group of order divisible by $p$ acts wildly: the trace is no longer surjective and the quotient map can have inseparable residue field extensions (Volume 8, Example 3.1.9, a wild involution). So the tools of characteristic 0 for quotients do not apply.
2. *Regular is not smooth.* Over an imperfect field a regular variety need not be smooth, and $X_{\bar k}$ can fail to be reduced (Example 2.2.2). Then a resolution of $X_{\bar k}$ is not even a statement about $X$.
3. *Valuations.* A valuation of $\bar k(X_{\bar k})$ does not restrict to a valuation of $k(X)$ with the same properties (Remark 12.1.15).
4. *Alterations.* Each variety has a regular alteration (Theorem 2.3.8 [dJ96]), of degree prime to a given $\ell \ne p$ (Theorem 2.3.9 [ILO14]), and, over a perfect field, of degree a power of $p$ (Theorem 2.3.10 [Tem17] and Volume 8, Corollary 3.3.3). An alteration is generically finite and not birational, and a purely inseparable alteration carries no birational information (Volume 8, Example 1.3.5). So none of these gives a resolution of $X$ from one of $X_{\bar k}$.

### Where each method stops

This subsection says for each method where it stops in dimension 4 and characteristic $p$, and which kernel it would serve. We describe the methods only to the extent that the kernels need. Volume 5, Chapter 5, and Volume 7 treat them in full.

*The invariant of Hironaka.* The proof in characteristic 0 [Hir64] drives an induction by hypersurfaces of maximal contact, coefficient ideals and a final monomial case. All three fail in characteristic $p$ (Volume 5, Section 5.3). Maximal contact fails already in dimension 3: by the example of Narasimhan [Nar83] (Example 2.2.1) the points of maximal order of a hypersurface in characteristic 2 lie in no regular hypersurface germ. The residual order of a purely inseparable equation can increase under a point blowup [Moh87] (Volume 7, Example 1.4.2), and Hauser and Perlega show that it can tend to infinity along a sequence of point blowups [HP19a] (Volume 7, Theorem 1.4.3). So the method stops at its first step on a 4-fold, the choice of a hypersurface on which to induct. It would serve K1 through $\mathrm{Princ}_4$ or $\mathrm{Emb}_3^{\rm bd,iso}$.

*Cossart and Piltant.* Their proof for threefolds [CP08, CP09, CP19] uses the characteristic polyhedron of Hironaka. Its non-increasing invariants exist in each dimension, but the decrease comes from a projection of the polyhedron in $\mathbb{R}^3$ to a polygon, and no projection is known for $n = 4$ (Volume 5, Section 5.2). Their reduction to degree $p$ uses embedded resolution of surfaces [CJS20] and principalization in dimension 3, so in dimension 4 it would need $\mathrm{Emb}_3$, which is the route to K1. Their patching (Theorem 12.6.13) needs, at the generic point of a curve of the fundamental locus, that $\mathfrak{m}_R S$ is principal for $R \subsetneq S$ of dimension 2. In dimension 4 the rings have dimension 3, and this fails (Example 12.8.29). So for K2 the method stops at the generic points of the curves in the fundamental locus that map onto curves.

*Cutkosky.* His principalization in dimension 3 comes from order reduction for weak transforms of ideals [Cut09, Theorems 1.3 and 5.6]. Its analogue in dimension 4 contains $\mathrm{MD}_3$ for principal ideals (gap (G4) of Section 3.29), so for K1 it stops at the strong form. His patching [Cut09, Theorem 15.1] uses direct factorization at the generic points of curves, and Theorem 12.8.12 shows that it fails in dimension 3 over $k(t)$. So for K2 the method stops at Claim A, case $d = 1$ (Theorem 12.8.15). Local monomialization, the relative tool of characteristic 0, fails in characteristic $p$ with a defect $p^2$ [Cut15] (Volume 5, Theorem 5.1.3). Local uniformization of Abhyankar valuations holds in each characteristic [Cut20], but it is a statement of Layer I, and Target T8 assumes all of Layer I.

*Abhyankar.* His factorization theorem in dimension 2 [Abh56, Theorem 3] is the tool of Lemma 3.24.11, and it still works for the case $d = 2$ of Claim A in dimension 4. His resolution of threefolds for $p > 5$ [Abh66] goes through embedded resolution of surfaces with this restriction on $p$. In dimension 4 the factorization is needed at the generic point $\xi$ of a curve, for regular local rings of dimension 3 over the field $\kappa(\xi)$, which is not perfect, and there it fails (Proposition 3.24.22, Node SG000000C7, and Theorem 12.8.12). So the method stops at the same place as the method of Cutkosky.

*The log methods of Temkin and of Abramovich, Temkin and Włodarczyk.* The weighted method gives a canonical resolution by weighted blowups in characteristic 0 [ATW24, McQ20] (Volume 5, Theorem 5.3.1), with logarithmic forms for principalization [ATW20] and an axiomatic frame by Temkin [TemD1, TemD2]; [Abr25] is an introduction. All use maximal contact in a weak form, so they meet the failures above. In characteristic $p$ the known results are for curves: Abramovich, Quek and Schober resolve curves in a regular surface with multi-weighted and weighted blowups [AQS24, AQS25], and they show that the tangent space of the stack can grow. Abramovich and Temkin show that weighted blowups cannot resolve the pinch points in characteristic 2 while keeping the normal crossings locus [AT26]. So for K1 these methods stop in ambient dimension 2. The weak factorization theorems [AKMW02] and their functorial form [AT19] are in characteristic 0, and they use resolution in dimension $d + 1$ to factor in dimension $d$. For the factorization in dimension 3 that K2 would like, this is resolution in dimension 4, which is the problem itself. The reductions of Temkin, inseparable local uniformization [Tem13, Theorem 1.3.2] and height reduction [Tem23], are statements of Layer I. Temkin writes that it is unknown whether global desingularization reduces to local uniformization above dimension 3 [Tem13, Section 1.2(ii)].

*The defect and the purely inseparable step.* For a finite extension of a henselian valued field, or more generally when the valuation extends uniquely, the defect is a power of the characteristic exponent of the residue field, by the lemma of Ostrowski [Kuh-book]. In residue characteristic $p$ it is a power of $p$. The defect is the obstruction in the purely inseparable step of local uniformization in dimension 4 ($\mathrm{PILU}_4$, Conjecture 3.24.2, Node SG000000BR). Section 3.29 proves this step for each valuation without defect, given embedded local uniformization of threefolds (Theorem 3.29.19 and Lemma 3.29.28), and it reduces the case of defect to the open statement (D) of Problem 3.29.23. Knaf and Kuhlmann treat Abhyankar valuations [KK05]. All of this is Layer I. Target T8 assumes local uniformization, so these methods do not touch K1, K2 or K4 directly. The purely inseparable equations $z^p + g$ do reach K1, through Example 12.8.8.

*Kawanoue and Matsuki.* The idealistic filtration program [Kaw07, KM10] gives an invariant that drops in ambient dimension 3, also at the kangaroo points of Hauser [KM16]. Kawanoue and Matsuki reduce the general case to a monomial case in each dimension, and they say that the monomial case is the hard step in characteristic $p$. They do not claim resolution in dimension 4. The programs of Bravo, Benito and Villamayor [BV10, BenV13] give invariants in each dimension and a resolution in a strong monomial case, and the step from that case to the general case is not known. So for K1 these programs stop at the monomial case in ambient dimension 4. The manuscript [Hir17] of Hironaka claims resolution in each dimension. It is an announcement, and this handbook does not use it.

*De Jong.* Alterations [dJ96] (Theorem 2.3.8, Node SG0000001K) and their refinements [ILO14, Tem17] give regular varieties that are generically finite over $X$. They give no birational model, no isomorphism clause, and no control of the centers. So they serve none of the kernels, as Remark 12.8.28, part 4, explains for K4.

### Summary table

| kernel | known cases | what is open | which method stops where |
|---|---|---|---|
| K1, $\mathrm{Princ}_4^{\rm w}$ | $I' = \mathcal{O}_U$; characteristic 0; monomial and binomial ideals; near each point that is not closed; ambient dimension at most 3 (Theorem 12.8.6) | the closed points of $V(I')$ for each $p$; gluing of local principalizations; $\mathrm{Emb}_3^{\rm bd,iso}$; the strong form | Hironaka: no maximal contact on a 4-fold; Cossart and Piltant: no projection of the polyhedron for $n = 4$, reduction needs $\mathrm{Emb}_3$; Cutkosky: order reduction needs $\mathrm{MD}_3$; Kawanoue and Matsuki, Villamayor: the monomial case in dimension 4; weighted methods: curves only; de Jong: not birational |
| K2, (A$^{\rm w}$) | $B = \emptyset$; no component of $\Phi$ meets $L$, for example $V_1$ regular; $V_0$ regular under K1; toric pairs in the weak reading (Proposition 12.8.20, Theorem 12.8.22) | each pair that is not toric; the pair of Example 12.8.14 with a strong $W_1$ and a choice $J \ne \mathcal{O}$; Problem 3.67.16; (N2) to (N4) | Cutkosky and Abhyankar: direct factorization fails in dimension 3 (Theorem 12.8.12); Cossart and Piltant: $\mathfrak{m}_R S$ need not be principal; $\mathrm{RSF}_3$: only near one curve, and the bad component is a surface (Theorem 12.8.23); Oda: open; weak factorization: characteristic 0 and circular |
| K3, $\mathrm{Fund}_4$ | characteristic 0; dimension at most 3; $V_0$ or $V_1$ regular under K1; toric pairs; divisorial $N_0$ (Proposition 12.8.25) | each algebraically closed field of characteristic $p$ | known only through K1 and K2; Zariski and Cutkosky: patching in dimension at most 3; Cossart and Piltant: Lemma 4.5 of [CP19] in dimension 3 |
| K4, base change | $k$ algebraically closed; dimension at most 3 (Proposition 12.8.27) | each field that is not algebraically closed, perfect fields included | no canonical resolution to descend; wild quotients are not regular; over an imperfect field regular is not smooth; alterations are not birational |

### Examples

**Example 12.8.29 (the condition of Cossart and Piltant fails in dimension 3).** Let $F$ be a field, $R = F[x, y, z]_{(x, y, z)}$, and let $S = R[y/x]_{(x,\, y/x,\, z)}$, the monoidal transform of $R$ along the curve $V(x, y)$ at the point $x = y/x = z = 0$. Put $y_1 = y/x$. Then $S = F[x, y_1, z]_{(x, y_1, z)}$, and
$$\mathfrak{m}_R S = (x,\ x y_1,\ z) S = (x, z) S.$$
The ideal $(x, z) S$ is generated by two elements of a regular system of parameters, so it is not principal. Thus $S \ne R$ and $\mathfrak{m}_R S$ is not principal, although $S$ is a monoidal transform of $R$. In dimension 2 the only center of height at least 2 is the maximal ideal, and a center of height 1 is principal, so its blowup gives $S = R$. So in dimension 2 a monoidal transform $S \ne R$ is a transform along the closed point, and then $\mathfrak{m}_R S$ is principal. In dimension 3 a center of height 2 breaks this. This is the second half of Proposition 3.24.22.

**Example 12.8.30 (two valuations break the method).** In Example 12.8.14, take $N_0 = \{v, v'\}$. The proof of Theorem 12.8.15, part 2, uses only these two valuations: $p_2$ is the center of $v$ and lies in $L$, $z$ is the center of $v'$ and lies in $B$, and $\Gamma$ joins them inside the fundamental locus. Now blow up the point $p_2$ by the star subdivision at $D$. Since $w = (1, 4, 4, 5)$ is the sum of the rays of $D$, the center of $v$ becomes the generic point of the exceptional divisor, which is not in $\Phi$ because $\Phi$ has codimension at least 2. So (A$^{\rm w}$) for $N_0$ holds after this blowup, which lies over $p_1 \in \mathrm{Sing}\, V_1$. This is Remark 3.67.15, parts 1 and 2. For the whole of $N$ the end at $L$ cannot be moved in this way, because $L$ contains the centers of all the valuations in $N$ with a singular center on $V_1$.

**Example 12.8.31 (a chain of length 1 in a finite space).** Let $X = \{\eta_1, \eta_2, p, q, b\}$ with the topology in which the closed sets are the sets closed under specialization for $p < \eta_1$, $q < \eta_1$, $q < \eta_2$, $b < \eta_2$. Let $\Gamma_1 = \{\eta_1, p, q\}$, $\Gamma_2 = \{\eta_2, q, b\}$, $L = \{p\}$, $U = X \setminus \{b\}$ and $A = \{q, b\}$. No single $\Gamma_i$ meets both $L$ and $A \setminus U = \{b\}$. But an open set that contains $p$ contains $\eta_1$, so $q$ lies in the closure of $\Phi \cap \tilde U$ and in $A$, so it must lie in $\tilde U$. Then $\eta_2 \in \tilde U$, and $b$ lies in the closure and in $A$ but not in $U$. So the topological form of (A$^{\rm w}$) fails, through the chain $1, 2$. This is Example 3.67.6.

### Exercises

1. Check all nine pairings $\langle g_i, u_j \rangle$ of Lemma 12.8.11, and derive the formulas $x = X_2 X_3^2$, $y = X_1 X_2 X_3$ and $z = X_1^3 X_2$.
2. Show directly from Lemma 12.8.11 that $(x + a y,\ z + b x) S_0$ is not principal for $a, b \in F$. Which case of Step 3 of the proof of Theorem 12.8.12 applies?
3. In Example 12.8.14, compute the coordinates of $w = (1, 4, 4, 5)$ in the basis $(f, e_x, e_y, e_z)$ of $C$, and of $w' = (-2, 4, 4, 5)$ in the basis $(e_x, e_y, e_z, v_5)$ of $C'$. Deduce that the centers of $v$ and $v'$ on $V_1$ are $p_1$ and $p_1'$. Hint: the answers are $(\frac12, \frac72, \frac72, \frac92)$ and $(6, 6, 7, 2)$.
4. Prove that Claim A implies (A$^{\rm w}$), with $\tilde U_2$ equal to $U_2$ minus the components of $\Phi$ that do not meet $L$. Hint: under Claim A the closure of $\Phi \cap \tilde U_2$ lies in $\alpha^{-1}(\mathrm{Sing}\, V_1)$, which does not meet $A$.
5. Let $\mathcal{K}$ be a monomial ideal on $\mathbb{A}^4_k$. Show that a toric resolution of the normal fan of its Newton polyhedron that keeps the regular cones gives $\mathrm{Princ}_4^{\rm w}$ for $\mathcal{K}$. Hint: if $\mathcal{K}$ is invertible on the chart of a face $\tau$ of the octant, then $\tau$ lies in one normal cone, so $\tau$ is a cone of the refinement.
6. Carry out the 14 stars of Theorem 3.25.10 from the octant, and check that each of the 6 cones of the side of $S_0$ in Theorem 12.8.18 occurs among the 24 maximal cones.
7. Show that $\mathrm{RSF}(R, S)$ implies local weak factorization along each valuation that dominates $S$, and that direct factorization implies $\mathrm{RSF}(R, S)$ when $R$ is essentially of finite type over a field.
8. Let $(V_2, V_3)$ be an admissible pair with $V_1$ regular. Show that $L = \emptyset$, that (A$^{\rm w}$) holds, and that, under K1, Proposition 12.8.25, part 3, gives the conclusion of $\mathrm{Fund}_4$ without Steps 2 to 6.
9. Prove Proposition 12.8.27, part 2, in dimension 2 from the theorem of Lipman (Theorem 2.1.2) instead of Theorem 2.1.4.
10. (Open.) Decide whether K2 holds for the triple of Example 12.8.14 in the strong reading of Step 3, for some choice of $J$ in Step 2 and some modification of $V_2$ in the sense of Lemma 3.25.7. Section 3.26 reduces this to a problem on the octant.
11. (Open.) Prove or disprove the converse of Lemma 12.8.17. Find a certificate, or prove that none exists, for the two classes of regular cones with entries at most 5 that Theorem 3.26.19, part 3, leaves open. The 11 classes that Theorem 3.25.12 left open now have certificates (Theorem 3.26.19, part 2).
12. (Open.) Find a geometric bad chain with $m \ge 1$ for an admissible pair of 4-folds, or prove that the components of $\Phi$ that matter never form one.
13. (Open.) Prove K4 for perfect fields of characteristic $p$, or find a reduction of it to algebraically closed fields that uses the premise of K4.

### What this section does not prove

- It does not prove K1, K2, K3 or K4. Each kernel is open for each prime $p$.
- It does not prove Target T8, local uniformization in dimension 4, or resolution of singularities in dimension 4 in characteristic $p$.
- It does not prove again the results of Section 12.7: Theorems 3.24.4, 3.24.13 and 3.29.11 and Propositions 3.24.21 and 3.67.13 (Theorems 12.7.2, 12.7.13 and 12.7.29 and Proposition 12.7.18). It cites them. Each of them is an implication or a special case, and none of them proves a kernel.
- It does not prove the cited known cases of K1: characteristic 0 [Hir64], the monomial case, the binomial case [Bla12], and principalization in ambient dimension 3 [Cut09, CP19].
- It does not check the integer computations of Example 12.8.14 or the side of $R$ in Theorem 12.8.18. Construction 3.24.19, Theorem 3.25.10 and the scripts of research notes 83 and 85 do this.
- It does not prove the toric results of Theorem 12.8.22 or the results of Section 3.70 collected in Theorem 12.8.23. The chain criterion (Theorem 12.8.21) is proved in Section 12.7 as Theorem 12.7.15, not here.
- It does not prove that Construction 3.24.19 blocks the method of Theorem 3.24.13 in the strong reading for every choice in Step 2. This is open.

### Status

- Definitions 12.8.1 to 12.8.3, 12.8.9 and 12.8.16 restate Conjecture 3.24.7 and Definitions 3.24.10, 3.24.12, 3.24.14, 3.25.2, 3.25.8, 3.29.1, 3.29.2 and 3.67.1.
- Conjectures 12.8.4, 12.8.19, 12.8.24 and 12.8.26 restate K1, K2, K3 and K4 (Conjectures 12.1.9, 12.1.10, 3.24.3 and 12.1.11). All four are open.
- Proposition 12.8.5: part 1 is Lemma 3.25.3, part 2 is Theorem 3.29.11 (cited), and part 3 is Theorem 3.29.12, proved here given Lemma 3.29.9.
- Theorem 12.8.6 is Theorem 3.25.4: parts 1 and 5 are proved here, and the other parts are cited.
- Proposition 12.8.7 is Proposition 3.25.6, proved here.
- Lemma 12.8.10, Lemma 12.8.11, Theorem 12.8.12 and Corollary 12.8.13 are proved here in full. They are Lemma 3.24.15, Proposition 3.24.16 and Theorem 3.24.17, and Corollary 3.24.18, results of this project.
- Theorem 12.8.15 is Theorem 3.24.20, proved here given the integer facts of Construction 3.24.19 and the steps of the proof of Theorem 3.24.13.
- Lemma 12.8.17 is Lemma 3.25.9, proved here. Theorem 12.8.18 is Theorem 3.25.10, cited, with the side of $S_0$ checked here.
- Proposition 12.8.20 is proved here, and parts 1 and 4 are proved in Lean. Theorem 12.8.21 is Theorem 12.7.15, proved in Section 12.7 and in Lean. Theorems 12.8.22 and 12.8.23 are cited from Sections 3.26 and 3.70.
- Proposition 12.8.25: parts 2 and 5 are cited, part 1 is cited through Theorem 12.4.9 and Theorem 3.24.4, and parts 3 and 4 are proved here.
- Proposition 12.8.27 is proved here, given Theorem 2.1.4.

### Notes and references

The kernels come from Section 12.1, which takes them from Sections 3.24, 3.25, 3.29, 3.67 and 3.70. The factorization counterexample is from research notes 77 and 83, with the referee reports in notes 82 and 87. The relative factorization is from note 85, with the referee report in note 89. The chain criterion is from note 125, and the results of Section 3.70 are from note 132. The toric resolution theorem that we use is in Cox, Little and Schenck, Toric Varieties (Graduate Studies in Mathematics 124, 2011), Chapter 11. The key [Ful93] of the map covers Fulton and this book together. We did not check the theorem number in that chapter, so we cite it by chapter.

- [Cut09] S. D. Cutkosky, Resolution of singularities for 3-folds in positive characteristic, Amer. J. Math. 131 (2009). Used: Theorems 1.3, 5.6 and 15.1, through Sections 3.24 and 12.6. The numbers are those of the journal version, and the Notes of Section 12.6 map them to arXiv version 3.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), arXiv 1412.0868v2. Used: Proposition 4.4 and the introduction, and Lemma 4.5 and Proposition 4.6 through Theorem 12.6.13.
- [CP08], [CP09] V. Cossart and O. Piltant, J. Algebra 320 (2008) and 321 (2009). Used: through Volume 5, Section 5.2.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Lecture Notes in Math. 2270 (2020), arXiv 0905.2191. Used: Corollary 0.4, through Proposition 3.25.5.
- [Gow05] R. Goward, Trans. Amer. Math. Soc. 357 (2005). Used: the main statement only.
- [Bla12] R. Blanco, Math. Nachr. 285 (2012) and Q. J. Math. 63 (2012). Used: the abstracts only.
- [Hir64] H. Hironaka, Ann. of Math. 79 (1964). Cited for Theorem 12.8.6, part 2.
- [Abh56] S. Abhyankar, Amer. J. Math. 78 (1956). Used: Theorem 3, through Lemma 3.24.11.
- [Abh66] S. Abhyankar, Resolution of Singularities of Embedded Algebraic Surfaces (1966). Cited for threefolds with $p > 5$.
- [Kar03] K. Karu, Local strong factorization of toric birational maps, J. Algebraic Geom. 14 (2005). Cited through Theorem 3.24.23 and Proposition 3.25.14.
- [AKMW02] D. Abramovich, K. Karu, K. Matsuki and J. Włodarczyk, Torification and factorization of birational maps, J. Amer. Math. Soc. 15 (2002). Used: Section 0.5, on the conjecture of Oda.
- [AT19] D. Abramovich and M. Temkin, Functorial factorization of birational maps for qe schemes in characteristic 0, Algebra Number Theory 13 (2019). Used: Remark 2.2.3(ii), as quoted in Section 3.25.
- [DSK11] K. Da Silva and K. Karu, Tohoku Math. J. 63 (2011). Cited for special cases of the conjecture of Oda.
- [Zar44] O. Zariski, Ann. of Math. 45 (1944). Cited for the patching method.
- [Ful93] W. Fulton, Introduction to Toric Varieties (1993). Used: normalized blowups of monomial ideals and toric resolution.
- [Har] R. Hartshorne, Algebraic Geometry (1977). Used: Theorem II.7.17.
- [ZS2] O. Zariski and P. Samuel, Commutative Algebra II (1960). Used: Chapter VI, valuations that dominate a local ring.
- [Tem13] M. Temkin, J. Algebra 373 (2013). Used: Theorem 1.3.2 and the sentence of Section 1.2(ii).
- [Tem23] M. Temkin, arXiv 2301.09160. Cited for height reduction.
- [Tem17] M. Temkin, Ann. of Math. 186 (2017). Cited through Theorem 2.3.10.
- [dJ96] A. J. de Jong, Publ. Math. IHES 83 (1996). Cited through Theorem 2.3.8.
- [ILO14] L. Illusie, Y. Laszlo and F. Orgogozo (eds.), Astérisque 363-364 (2014). Cited through Theorem 2.3.9.
- [KK05] H. Knaf and F.-V. Kuhlmann, Ann. Sci. ENS 38 (2005). Cited for Abhyankar valuations.
- [Cut15] S. D. Cutkosky, Math. Ann. 362 (2015). Cited through Volume 5, Theorem 5.1.3.
- [Cut20] S. D. Cutkosky, Local uniformization of Abhyankar valuations, Michigan Math. J. 71 (2022). Cited.
- [Nar83] R. Narasimhan, Hyperplanarity of the equimultiple locus, Proc. Amer. Math. Soc. 87 (1983). Cited through Example 2.2.1.
- [Moh87] T. T. Moh, Publ. RIMS 23 (1987). Cited through Volume 7, Example 1.4.2.
- [HP19a] H. Hauser and S. Perlega, J. Algebraic Geom. 28 (2019). Cited through Volume 7, Theorem 1.4.3.
- [BV10] A. Bravo and O. Villamayor, Adv. Math. 224 (2010). Cited through Volume 5, Section 5.3.
- [BenV13] A. Benito and O. Villamayor, Compositio Math. 149 (2013). Cited through Volume 5, Section 5.3.
- [Kaw07], [KM10], [KM16] H. Kawanoue, and H. Kawanoue and K. Matsuki, the idealistic filtration program: Publ. RIMS 43 (2007), arXiv math/0612008, arXiv 1205.4556 and 1507.05195. Cited through Volume 5, Section 5.3.
- [ATW24], [ATW20] D. Abramovich, M. Temkin and J. Włodarczyk, Algebra Number Theory 18 (2024), and J. Eur. Math. Soc. 22 (2020) and Algebra Number Theory 14 (2020). Cited through Volume 5, Theorem 5.3.1.
- [McQ20] M. McQuillan, Geom. Funct. Anal. 30 (2020). Cited.
- [TemD1], [TemD2] M. Temkin, Dream resolution I and II, arXiv 2503.18205 and 2507.11698. Cited.
- [AQS24], [AQS25] D. Abramovich, M. H. Quek and B. Schober, arXiv 2412.16426 and 2507.01232. Cited.
- [AT26] D. Abramovich and M. Temkin, arXiv 2602.15612. Cited.
- [Abr25] D. Abramovich, CIRM notes, arXiv 2503.17321. Cited as an introduction.
- [Hir17] H. Hironaka, Resolution of singularities in positive characteristics, manuscript dated 23 March 2017. Cited as an announcement, not used.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book draft. Cited for the defect.
