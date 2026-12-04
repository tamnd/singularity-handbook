---
title: The kernel K6
nodes: [SG0000001J, SG00000040, SG000000BV, SG000000CC, SG000000CE]
sources: [Cut09, CP19, Cos92, Pil, Kol07, Hir64, BM97, Vil89, EV98, Tem08, CP08, CP09, Abh66, Abh56, Cut04, ZS2, Lip78, dJ96, ILO14, Tem17, EGA4, Stacks, Har, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The kernel K6

Kernel K6 is the open part of the passage from a regular modification to a resolution (Remark 12.7.5, item 5). A regular modification of a 4-fold $X$ is a proper birational morphism $X' \to X$ with $X'$ regular. A resolution must also be an isomorphism over the regular locus $\mathrm{Reg}\, X$. K6 says that, when local uniformization holds, regular modifications give resolutions. Target T8 does not need K6 (Remark 12.6.12). Only the global form, Conjecture 2.7.13, needs it, through Proposition 12.7.4. This section studies K6 alone. It does not prove K6.

The section has four parts. First, we state K6 and its forms exactly (Definition 12.17.1). We prove that K6 for blowups of regular 4-folds gives the kernel K1 (Proposition 12.17.3). So a proof of K6 would also show that regular modifications give weak principalization, and we know no proof of this (Corollary 12.17.4). Second, we list what is known, and we say where the methods of dimension 3 stop. Third, we prove reductions. K6 is a problem on normal varieties (Lemma 12.17.6). A resolution of a local ring spreads out to a neighbourhood (Lemma 12.17.7). A variety with finitely many singular points has a resolution if and only if its local rings at these points have one (Proposition 12.17.8). A disconnection lemma turns a regular modification into a resolution when the bad part of its exceptional locus is apart from the good part (Lemma 12.17.9). These results show that K6 is equivalent to a local statement C1 and a gluing statement C2 (Theorem 12.17.13). Fourth, we check the last step of Cutkosky [Cut09, Section 17] in dimension 4, we show why a method of Hironaka type does not work, and we give a blowup whose center has a smaller support than a regular center but whose blowup is singular (Example 12.17.16). The section ends with the open core, Conjecture 12.17.17.

### Conventions

In this section $k$ is a field. Unless we say otherwise, it is arbitrary. A *variety* over $k$ is an integral separated scheme of finite type over $k$, and a *4-fold* is a variety of dimension 4. For a Noetherian scheme $X$ we write $\mathrm{Reg}\, X$ for the set of points with a regular local ring, and $\mathrm{Sing}\, X$ for its complement. If $X$ is of finite type over $k$, or a localization of such a scheme, then $X$ is excellent (Volume 1, Corollary 5.2.9), and $\mathrm{Reg}\, X$ is open (Theorem 12.3.6). A morphism $\pi \colon Y \to X$ is an *isomorphism over* an open set $\Omega \subseteq X$ if $\pi^{-1}(\Omega) \to \Omega$ is an isomorphism.

Let $X$ be an integral Noetherian scheme with $\mathrm{Reg}\, X$ open. A *resolution* of $X$ is a proper morphism $\pi \colon Y \to X$ with $Y$ regular, such that $\pi$ is an isomorphism over $\mathrm{Reg}\, X$ and $\pi^{-1}(\mathrm{Reg}\, X)$ is dense in $Y$. For a variety over an algebraically closed field this is Definition 12.7.1, part 3, and Volume 0, Definition 2.1.5. In Lean it is `Singularity.IsResolution`. We use one fact many times. *A resolution $Y$ of $X$ is integral, and $\pi$ maps the generic point of $Y$ to the generic point of $X$.* Indeed, $\mathrm{Reg}\, X$ contains the generic point of $X$, so the set $\pi^{-1}(\mathrm{Reg}\, X) \cong \mathrm{Reg}\, X$ is irreducible, and it is dense in $Y$. So $Y$ is irreducible, and $Y$ is reduced because it is regular. The generic point of $Y$ lies in the dense open set $\pi^{-1}(\mathrm{Reg}\, X)$, and the isomorphism maps it to the generic point of $X$. In particular a resolution of a variety is a regular modification in the sense of Definition 12.4.1. Conversely, if $\pi \colon Y \to X$ is proper, $Y$ is integral and regular, $\pi$ is an isomorphism over $\mathrm{Reg}\, X$, and $\pi^{-1}(\mathrm{Reg}\, X)$ is not empty, then $\pi^{-1}(\mathrm{Reg}\, X)$ is dense, and $\pi$ is a resolution.

A regular Noetherian scheme is the disjoint union of its finitely many connected components, and these are integral, open and closed (Remark 12.4.2). If $\pi \colon Y_1 \to X$ is proper, $Y_1$ is regular, $X$ is integral, and $\pi$ is an isomorphism over $\mathrm{Reg}\, X$, then the preimage of $\mathrm{Reg}\, X$ is irreducible. So it lies in one connected component $Y$ of $Y_1$, and $\pi|_Y$ is a resolution. This is the argument of the proof of Proposition 12.7.4. We call it *the choice of the component*.

We use these abbreviations, for a prime $p$ and a field $k$.

- (LU$_p$): local uniformization holds in each transcendence degree at most 4 over each field of characteristic $p$.
- $\mathrm{RM}_4(k)$: each 4-fold over $k$ has a regular modification, that is, a proper birational morphism $X' \to X$ with $X'$ regular. This is the hypothesis of K6 in Remark 12.7.5, item 5, and it is the Lean `Singularity.RegularModificationInDim` when $k$ runs over the algebraically closed fields of characteristic $p$. The statement $\mathrm{Res}_4^{\rm pr}(k)$ of Definition 12.7.1 asks for a projective morphism, so it implies $\mathrm{RM}_4(k)$.
- $\mathrm{Res}_4^{\rm iso}(k)$: each 4-fold over $k$ has a resolution. This is Definition 12.7.1, part 3, read for each field.

### The statement

**Definition 12.17.1 (K6 and its forms).** Let $p$ be a prime.

1. Let $X$ be a variety over a field $k$, and let $\Omega \subseteq \mathrm{Reg}\, X$ be open. We say that $\mathrm{Res}(X, \Omega)$ holds if there is a proper morphism $\pi \colon Y \to X$ with $Y$ regular, such that $\pi$ is an isomorphism over $\Omega$ and $\pi^{-1}(\Omega)$ is dense in $Y$. So $X$ has a resolution if and only if $\mathrm{Res}(X, \mathrm{Reg}\, X)$ holds.
2. *K6 at $p$* (Remark 12.7.5, item 5). If (LU$_p$) holds, and if $\mathrm{RM}_4(k)$ holds for each algebraically closed field $k$ of characteristic $p$, then $\mathrm{Res}_4^{\rm iso}(k)$ holds for each algebraically closed field $k$ of characteristic $p$.
3. *K6 over each field at $p$.* If (LU$_p$) holds, then for each field $k$ of characteristic $p$, $\mathrm{RM}_4(k)$ implies $\mathrm{Res}_4^{\rm iso}(k)$.
4. *K6 on a regular base at $p$*, written $\mathrm{K6}^{\rm reg}$. If (LU$_p$) holds, and if $\mathrm{RM}_4(k)$ holds for each algebraically closed field $k$ of characteristic $p$, then for each such $k$ the following holds: each 4-fold $X$ over $k$ that has a proper birational morphism $X \to U$ to a regular variety $U$ over $k$ has a resolution.

Lean: part 2 is `Singularity.T8KernelSix.KernelSix`, part 3 is `Singularity.T8KernelSix.KernelSixAllFields`, and part 4 is `Singularity.T8KernelSix.KernelSixRegularBase`. They are statements only. Part 1 is not in Lean.

Status: definition. Parts 2, 3 and 4 are open for each prime $p$.

We make four comments on the definition.

*The regular base.* The Lean form of part 4 lets $U$ be any regular scheme that is separated and of finite type over $k$, and it asks that $X \to U$ is an isomorphism over a nonempty open set $O \subseteq U$ whose preimage is dense in $X$. The two forms agree. Indeed, $X$ is connected, so its image lies in one connected component $U_0$ of $U$, which is a regular variety (Remark 12.4.2). The morphism $X \to U_0$ is proper, because $U_0 \to U$ is a closed immersion. It is an isomorphism over the nonempty open set $O \cap U_0$, so it is birational.

*Proper and projective.* K6 does not ask that $X$ is quasi-projective, and it asks for a proper resolution, not a projective one. So K6 contains a gluing problem, the statement C2 of Definition 12.17.12. The hypothesis of K6 is $\mathrm{RM}_4$, which is weaker than $\mathrm{Res}_4^{\rm pr}$. So the form of K6 with the hypothesis $\mathrm{Res}_4^{\rm pr}$ follows from K6.

*The relative notion.* A regular modification $X' \to X$ is an isomorphism over a nonempty open set $\Omega$, and it gives $\mathrm{Res}(X, \Omega)$. K6 asks for the largest open set, $\Omega = \mathrm{Reg}\, X$. Each method that we know in dimension 4 gives only smaller open sets. For example, by Proposition 12.16.2, part 3, K1 for one ideal $I$ on a regular variety $U$ is the statement $\mathrm{Res}(Y, \tau^{-1}(U^\circ))$ for the normalized blowup $\tau \colon Y \to U$ of $I$.

*Each field.* The relations after Conjecture 12.1.11 read "K6 over each field" with the hypothesis $\mathrm{RM}_4(k)$ for all fields $k$ of characteristic $p$ at once. Part 3 asks it for one field at a time. So part 3 implies the reading of Section 12.1 (Exercise 4). The proof of those relations shows $\mathrm{RM}_4(k)$ for the field $k$ at hand before it applies K6 to $k$, so it works with either reading. The Lean form is part 3.

**Proposition 12.17.2 (relations between the forms).** Let $p$ be a prime, and assume (LU$_p$).

1. $\mathrm{Res}_4^{\rm iso}(k)$ holds for each algebraically closed field $k$ of characteristic $p$ if and only if $\mathrm{RM}_4(k)$ holds for each such $k$ and K6 holds at $p$.
2. K6 over each field at $p$ implies K6 at $p$, and K6 at $p$ implies $\mathrm{K6}^{\rm reg}$ at $p$.

Lean: `Singularity.T8KernelSix.kernelSix_of_kernelSixAllFields` and `Singularity.T8KernelSix.kernelSixRegularBase_of_kernelSix` prove part 2. Part 1 is not stated in Lean.

Status: proved here.

*Proof.* Part 1. A resolution of a 4-fold is a regular modification (Conventions). So $\mathrm{Res}_4^{\rm iso}(k)$ gives $\mathrm{RM}_4(k)$, and K6 holds because its conclusion holds. Conversely, K6 and its hypotheses give $\mathrm{Res}_4^{\rm iso}(k)$. Part 2. Assume $\mathrm{RM}_4(k)$ for each algebraically closed field $k$ of characteristic $p$. K6 over each field, applied to each such $k$, gives $\mathrm{Res}_4^{\rm iso}(k)$. This is K6 at $p$. The conclusion of $\mathrm{K6}^{\rm reg}$ is a part of the conclusion of K6, and the hypotheses are the same. $\square$

### K6 on a regular base gives K1

The next proposition is the reason why K6 is hard. It shows that K6, already for the blowups of ideals on regular 4-folds, gives the kernel K1 in its scheme form (Definition 12.14.2, part 1).

**Proposition 12.17.3 (resolution over a regular base gives K1).** Let $k$ be a field. Assume that each 4-fold over $k$ that has a proper birational morphism to a regular variety over $k$ has a resolution. Then the scheme form $\mathrm{K1}(k)$ of Definition 12.14.2, part 1, holds.

Lean: not in Lean. The conclusion is `Singularity.WeakPrincipalizationFour`, and the hypothesis is the conclusion of `Singularity.T8KernelSix.KernelSixRegularBase` over $k$. The proof blows up an ideal sheaf on a regular scheme, and Mathlib has no blowup of a scheme along an ideal sheaf. So `Singularity/Valuation/T8KernelSix.lean` does not state this proposition.

Status: proved here, given Theorem 2.1.4 of Volume 9 (Cossart and Piltant [CP19]) for the components of dimension at most 3. The conclusion is K1, which is $\mathrm{Princ}_4^{\rm w}$ of node SG000000CC in its scheme form.

*Proof.* Let $U$ and $I$ be as in Definition 12.14.2, part 1. The scheme $U$ is regular and Noetherian. So it is the disjoint union of its connected components $U_1, \dots, U_m$, and each $U_j$ is a regular variety, open and closed in $U$ (Remark 12.4.2). The set $V(I)$ contains no nonempty open set, so it does not contain $U_j$, and $I_j = I|_{U_j}$ is a nonzero ideal. The set where $I_j$ is invertible is $U^{\rm inv} \cap U_j$. Assume that $\sigma_j \colon W_j \to U_j$ has the properties of Definition 12.14.2, part 1, for $(U_j, I_j)$. Then the disjoint union $\sigma \colon \coprod_j W_j \to U$ has them for $(U, I)$. Indeed, a finite disjoint union of proper morphisms is proper, and each of the other properties can be checked on each $U_j$ and each $W_j$. So we may assume that $U$ is a regular variety and $I \ne 0$.

Let $b \colon B = \operatorname{Bl}_I U \to U$ be the blowup of $I$. Then $B$ is a variety of dimension $\dim U \le 4$, the morphism $b$ is proper and birational, and $I \mathcal{O}_B$ is invertible [Har, Chapter II, Propositions 7.13 and 7.16]. The set $U^{\rm inv}$ is open (Definition 12.14.2), and it contains the generic point of $U$, because $I \ne 0$. Blowups commute with restriction to an open set [Stacks, Tag 0805], and the blowup of an invertible ideal is an isomorphism. So $b$ is an isomorphism over $U^{\rm inv}$. The open set $b^{-1}(U^{\rm inv}) \cong U^{\rm inv}$ is regular, so $b^{-1}(U^{\rm inv}) \subseteq \mathrm{Reg}\, B$.

We get a resolution $\pi \colon Y \to B$. If $\dim U = 4$, then $B$ is a 4-fold with the proper birational morphism $b$ to the regular variety $U$, and the hypothesis gives $\pi$. If $\dim U \le 3$, Theorem 2.1.4 of Volume 9 gives a proper morphism $Y_1 \to B$ with $Y_1$ regular that is an isomorphism over $\mathrm{Reg}\, B$, and the choice of the component gives $\pi$. In both cases $Y$ is integral, and $\pi$ maps the generic point of $Y$ to the generic point of $B$ (Conventions).

Put $\sigma = b \circ \pi \colon Y \to U$. We check the properties of Definition 12.14.2, part 1.

1. $Y$ is regular, and $\sigma$ is proper as a composite of proper morphisms.
2. The morphism $\pi$ is an isomorphism over $\mathrm{Reg}\, B$, so it is an isomorphism over the open subset $b^{-1}(U^{\rm inv})$. So $\sigma^{-1}(U^{\rm inv}) = \pi^{-1}(b^{-1}(U^{\rm inv})) \to U^{\rm inv}$ is a composite of two isomorphisms.
3. The set $\sigma^{-1}(U^{\rm inv})$ is a nonempty open subset of the irreducible space $Y$, so it is dense.
4. The image $\sigma(Y)$ is closed, because $\sigma$ is proper, and it contains the dense set $U^{\rm inv}$. So $\sigma$ is surjective.
5. Let $y \in Y$, and let $f$ generate the invertible ideal $I \mathcal{O}_{B, \pi(y)}$. Then $f$ is a nonzero element of the domain $\mathcal{O}_{B, \pi(y)}$. The local homomorphism $\mathcal{O}_{B, \pi(y)} \to \mathcal{O}_{Y, y}$ is injective, because it is compatible with the embedding of the function field of $B$ into that of $Y$, which is defined because $\pi$ maps the generic point to the generic point. So the image of $f$ is a nonzero element of the domain $\mathcal{O}_{Y,y}$, and it generates $I \mathcal{O}_{Y, y}$. So $I \mathcal{O}_Y$ is invertible at $y$.

So $\sigma$ has all the properties. $\square$

*The projective form.* Let $U$ be quasi-projective. Then $b$ is projective [Har, Chapter II, Proposition 7.16]. If the resolution $\pi$ is projective, then $\sigma$ is projective [Har, Chapter II, Exercise 4.9] and birational. Write $I = \mathcal{O}_U(-D) I'$ as in Lemma 12.7.9. The ideal $I$ is invertible where $I'$ is trivial, so $U \setminus V(I') \subseteq U^{\rm inv}$, and $\sigma$ is an isomorphism over $U \setminus V(I')$. So $\sigma$ is a weak principalization in the sense of Definition 12.7.10, part 1. Corollary 12.16.3 gives a related statement: projective resolutions of all normal quasi-projective 4-folds give K1 in the projective form. Proposition 12.17.3 needs only proper resolutions, and only of 4-folds over a regular base. Proposition 12.8.7 (node SG000000CE) goes in the other direction: K1 gives a regular modification of a 4-fold $X$ over a regular 4-fold $U$, but this morphism is an isomorphism only over $U \setminus G$, and not over $\mathrm{Reg}\, X$. We do not know whether K1 gives $\mathrm{K6}^{\rm reg}$.

**Corollary 12.17.4 (K6 gives K1 from regular modifications).** Let $p$ be a prime.

1. Assume $\mathrm{K6}^{\rm reg}$ at $p$ and (LU$_p$). If $\mathrm{RM}_4(k)$ holds for each algebraically closed field $k$ of characteristic $p$, then $\mathrm{K1}(k)$ holds for each such $k$.
2. For each field $k$, $\mathrm{Res}_4^{\rm iso}(k)$ implies $\mathrm{K1}(k)$.

Lean: not in Lean, for the reason given for Proposition 12.17.3.

Status: proved here, given Theorem 2.1.4 of Volume 9.

*Proof.* In part 1, $\mathrm{K6}^{\rm reg}$ and its hypotheses give the hypothesis of Proposition 12.17.3 over each such $k$. In part 2, $\mathrm{Res}_4^{\rm iso}(k)$ gives this hypothesis directly. $\square$

So, if (LU$_p$) holds, a proof of K6 at $p$ would also prove that $\mathrm{RM}_4$ over the algebraically closed fields of characteristic $p$ gives K1 over these fields. With Theorem 12.7.2 it would prove that $\mathrm{Fund}_4$ gives K1. We know no proof of either implication. A regular modification of $\operatorname{Bl}_I U$ can blow up regular points (Example 12.7.3), so it need not be an isomorphism over $b^{-1}(U^{\rm inv})$. So K6 is at least as hard as a problem that the route of Section 12.7 does not contain.

### What is known

We list the results on the passage from a regular modification to a resolution. We give the exact statement that we use, and we mark what we did not check.

1. *Characteristic 0.* Hironaka [Hir64] proves that each variety over a field of characteristic 0 has a resolution with more properties (node SG00000040). The later proofs [BM97], [Vil89], [EV98], [Kol07] get the isomorphism over the regular locus from a principalization of the ideal of $X$ in a smooth ambient variety, and this principalization is functorial for smooth morphisms. We read the proof of the theorem "Resolution of singularities, II" in the section "Statement of the main theorems" of the arXiv version of [Kol07] (arXiv:math/0508332). The theorem gives a projective resolution of each quasi-projective variety in characteristic 0. Its proof gets the isomorphism over the smooth locus from the functoriality, and from the fact that two smooth points of $X$ in the ambient space have isomorphic étale neighbourhoods. Kollár notes that a related technical point "has been the source of serious troubles", and he uses blow-up sequence functors to handle it. We did not check the numbering of the book version. Temkin [Tem08] extends the strong form to quasi-excellent schemes over $\mathbb{Q}$. We did not reread [Tem08], and we cite it only for the fact that the strong form in characteristic 0 rests on functorial principalization.
2. *Dimension at most 2.* Lipman [Lip78] resolves each excellent surface by normalizations and blowups of singular points, so his resolution is an isomorphism over the regular locus. We did not reread [Lip78].
3. *Dimension 3, the weak form.* Abhyankar [Abh66] gives a regular projective model of each 3-fold over an algebraically closed field of characteristic $p > 5$.
4. *Dimension 3, the work of Cutkosky.* Over an algebraically closed field of characteristic $p > 5$, [Cut09, Theorem 1.1] gives a resolution of a projective 3-fold that is an isomorphism over the regular locus. The isomorphism comes from a separate last step, [Cut09, Section 17], which follows Cossart [Cos92]. We check this step in dimension 4 in Remark 12.17.14.
5. *Dimension 3, the theorem of Cossart.* We did not open [Cos92]. Colliot-Thélène and Swinnerton-Dyer quote it in the proof of a theorem of their paper on zero-cycles and rational points on some surfaces over a global function field (arXiv:1004.2797), for a 3-fold over a finite field, as "([Co92], Théorème, p. 115)". In their words, if a 3-fold $\mathcal{X}_1$ has a smooth projective model, then there are a smooth projective 3-fold $\mathcal{X}$ and a birational morphism $\mathcal{X} \to \mathcal{X}_1$ that is an isomorphism over the smooth locus of $\mathcal{X}_1$. This is the analogue of K6 in dimension 3. We did not check the hypotheses of [Cos92] on the field.
6. *Dimension 3, Cossart and Piltant.* By the introduction of [CP19], the papers [CP08] and [CP09] treat 3-folds over each field $k$ of characteristic $p > 0$ with $[k : k^p] < \infty$. We did not check which form of resolution they give. Theorem 1.1 of [CP19] is Theorem 2.1.4 of Volume 9. Each reduced, separated, quasi-excellent Noetherian scheme $X$ of dimension at most 3 has a proper birational morphism $\pi \colon X' \to X$ with $X'$ regular, $\pi$ an isomorphism over $\mathrm{Reg}\, X$, and $\pi^{-1}(\mathrm{Sing}\, X)$ a divisor with strict normal crossings. In [CP19, Remark 1.4] the authors say that their $\pi$ is not a composite of blowups that are permissible in the sense of Hironaka. For affine $X$ it is the blowup of an ideal $I'$ such that $I' \mathcal{O}_{\mathrm{Reg}\, X}$ "is locally principal but not necessarily trivial". So the blowup ideal of a resolution need not have its support in $\mathrm{Sing}\, X$. Example 12.17.16 shows a related fact.
7. *How [CP19] gets the isomorphism.* It comes from [CP19, Proposition 4.6, Step 4], which is only sketched. The step refers to [Cos92] and to [Pil, Section 6]. It uses [CP19, Proposition 4.4], a principalization on regular excellent schemes of dimension 3 whose centers lie in the locus where the transform of the ideal is not principal. It also uses the method of [CP19, Lemma 4.5], which rests on the factorization of birational morphisms of regular local rings of dimension 2 into quadratic transforms [ZS2, Appendix 5, Theorem 3], and on the factorization of Abhyankar [Abh56] (in [CP19, Proposition 4.2]). Its last gluing is the disconnection lemma, Lemma 12.17.9, in substance.
8. *Dimension 4.* In characteristic $p$ no birational resolution of 4-folds is known, in the weak form or in the strong form. Principalization on regular 4-folds, the kernel K1, is open (node SG000000BV). We do not use the announced proofs of Hironaka in characteristic $p$. The theorems on alterations of de Jong [dJ96], Gabber [ILO14] and Temkin [Tem17] give regular $X' \to X$ that are generically finite, in general of degree more than 1 (Remark 12.10.21). They are not birational, so they say nothing on K6. The introduction of [CP19] makes the same remark on the theorem of de Jong and the regular locus.

*Where the methods of dimension 3 stop.* The three proofs of the strong form in dimension 3, [Cos92], [Cut09, Section 17] and [CP19, Proposition 4.6, Step 4], use these four tools.

1. A principalization of ideals on a regular 3-fold that is an isomorphism outside the support of the ideal. In dimension 4 this is K1, which is open.
2. Blowups over $\mathrm{Sing}\, X$ that move the strict transforms of the curves of the bad locus into the regular locus. In dimension 4 the bad locus can contain surfaces, and this is the problem O1 of Remark 12.17.14.
3. The factorization of birational morphisms of regular local rings of dimension 2 [ZS2, Appendix 5, Theorem 3], [Abh56]. In dimension 4 one needs it for regular local rings of dimension 3. Of the factorization at the general point of a curve Cutkosky writes: "This fails completely in higher dimensions" [Cut09, Section 3, Steps 4 and 5].
4. A disconnection and gluing step (Lemma 12.17.9).

### Reductions

The results of this subsection hold over each field $k$. They use the theorem of Cossart and Piltant only through Theorem 12.10.11.

**Lemma 12.17.5 (the isomorphism locus).** Let $X$ be a Noetherian scheme and $f \colon Y \to X$ a morphism of finite type. Let $X_f$ be the set of the points $x \in X$ that have an open neighbourhood $V$ such that $f$ is an isomorphism over $V$.

1. The set $X_f$ is open, and $f$ is an isomorphism over $X_f$.
2. Let $x \in X$, $A = \mathcal{O}_{X,x}$ and $f_A \colon Y \times_X \operatorname{Spec} A \to \operatorname{Spec} A$. Then $x \in X_f$ if and only if $f_A$ is an isomorphism.
3. Let $j \colon \operatorname{Spec} A \to X$ be the canonical morphism. Then $(\operatorname{Spec} A)_{f_A} = j^{-1}(X_f)$.

Lean: none.

Status: proved here, given [EGA4, 8.10.5].

*Proof.* Part 1. The set $X_f$ is a union of open sets, so it is open. The morphism $f$ is an isomorphism over each of these open sets, and to be an isomorphism is local on the target. So $f$ is an isomorphism over $X_f$.

Part 2. If $f$ is an isomorphism over an open neighbourhood $V$ of $x$, then $j$ factors through $V$, and $f_A$ is a base change of the isomorphism $f^{-1}(V) \to V$. Conversely, assume that $f_A$ is an isomorphism. The scheme $\operatorname{Spec} A$ is the limit of the affine open neighbourhoods $V$ of $x$, and the transition maps are affine. The morphism $f$ is of finite presentation, because $X$ is Noetherian. So $f_A$ is the limit of the morphisms $f^{-1}(V) \to V$, and by [EGA4, 8.10.5] one of them is an isomorphism. So $x \in X_f$.

Part 3. The points of $\operatorname{Spec} A$ are the generizations $x''$ of $x$ in $X$, and the local ring of $\operatorname{Spec} A$ at $x''$ is $\mathcal{O}_{X, x''}$. So the base change of $f_A$ to this local ring is the base change of $f$ to $\operatorname{Spec} \mathcal{O}_{X,x''}$. The scheme $\operatorname{Spec} A$ is Noetherian, and $f_A$ is of finite type. Part 2, applied to $f_A$ at $x''$ and to $f$ at $x''$, gives the claim. $\square$

For a regular modification $\pi \colon X' \to X$ we call $X \setminus X_\pi$ the *non-isomorphism locus* of $\pi$. It is closed. If $X'$ is regular, then $X_\pi \subseteq \mathrm{Reg}\, X$, so the non-isomorphism locus contains $\mathrm{Sing}\, X$. The morphism $\pi$ is a resolution if and only if its non-isomorphism locus is $\mathrm{Sing}\, X$. The research note on K6 of this project proves part 1 with the properness of $f$ and with coherent sheaves. Neither is needed. The content of the lemma is part 3, the compatibility with localization.

**Lemma 12.17.6 (open sets and the normalization).** Let $X$ be a variety over $k$.

1. If $\pi \colon Y \to X$ is a resolution and $W \subseteq X$ is a nonempty open set, then $\pi^{-1}(W) \to W$ is a resolution of $W$.
2. Let $\nu \colon X' \to X$ be the normalization. Then $\nu$ is finite, $\nu$ is an isomorphism over $\mathrm{Reg}\, X$, and $\nu^{-1}(\mathrm{Reg}\, X) \subseteq \mathrm{Reg}\, X'$. If $X'$ has a resolution, then $X$ has a resolution.
3. If each normal projective 4-fold over $k$ has a resolution, then each quasi-projective 4-fold over $k$ has a resolution.

Lean: none.

Status: proved here.

*Proof.* Part 1. The local rings of $W$ are local rings of $X$, so $\mathrm{Reg}\, W = W \cap \mathrm{Reg}\, X$. The morphism $\pi^{-1}(W) \to W$ is proper, as a base change of $\pi$. The scheme $\pi^{-1}(W)$ is open in $Y$, so it is regular. It is an isomorphism over $\mathrm{Reg}\, W \subseteq \mathrm{Reg}\, X$. The set $\pi^{-1}(\mathrm{Reg}\, W)$ is open in the integral scheme $Y$, and it is not empty, because $W$ contains the generic point of $X$. So it is dense in $\pi^{-1}(W)$.

Part 2. The normalization is finite [Har, Chapter I, Theorem 3.9A], so $X'$ is a variety of the same dimension. A regular local ring is factorial [Mat, Theorem 20.3], so it is normal. Let $x \in \mathrm{Reg}\, X$. The formation of the integral closure commutes with localization, so the base change of $\nu$ to $\operatorname{Spec} \mathcal{O}_{X,x}$ is the normalization of $\operatorname{Spec} \mathcal{O}_{X,x}$, which is an isomorphism. By Lemma 12.17.5, part 2, $\nu$ is an isomorphism over a neighbourhood of $x$. So $\nu$ is an isomorphism over $\mathrm{Reg}\, X$, and $\nu^{-1}(\mathrm{Reg}\, X) \cong \mathrm{Reg}\, X$ is a regular open subset of $X'$. Now let $\pi \colon Y \to X'$ be a resolution. The composite $\nu \circ \pi$ is proper, and $Y$ is regular. The morphism $\pi$ is an isomorphism over the open set $\nu^{-1}(\mathrm{Reg}\, X) \subseteq \mathrm{Reg}\, X'$, so $\nu \circ \pi$ is an isomorphism over $\mathrm{Reg}\, X$. The preimage of $\mathrm{Reg}\, X$ is a nonempty open subset of the integral scheme $Y$, so it is dense.

Part 3. Let $X \subseteq \mathbb{P}^N_k$ be a locally closed 4-fold, let $\bar X$ be its closure, and let $\bar\nu \colon \bar X' \to \bar X$ be the normalization. The scheme $\bar X'$ is finite over the projective variety $\bar X$. So it is proper over $k$, and the pullback of an ample invertible sheaf is ample [Har, Chapter III, Exercise 5.7(d)]. So $\bar X'$ is a normal projective 4-fold. The normalization is local on the base, so the normalization $X'$ of $X$ is the open subscheme $\bar\nu^{-1}(X)$ of $\bar X'$. By hypothesis $\bar X'$ has a resolution. By part 1, $X'$ has a resolution, and by part 2, $X$ has one. $\square$

Part 2 holds for each variety, and not only for quasi-projective ones. For a variety that is not quasi-projective, the passage to a projective variety needs the gluing statement C2 of Definition 12.17.12.

**Lemma 12.17.7 (local and global resolutions).** Let $X$ be a variety over $k$, let $x \in X$, and let $A = \mathcal{O}_{X,x}$.

1. If $X$ has a resolution, then $\operatorname{Spec} A$ has a resolution.
2. If $\operatorname{Spec} A$ has a resolution, then $x$ has an open neighbourhood $V$ in $X$ such that $V$ has a resolution.

Lean: none.

Status: proved here, given [EGA4, 8.8.2 and 8.10.5].

*Proof.* Let $j \colon \operatorname{Spec} A \to X$ be the canonical morphism. Its image is the set of the generizations of $x$, and the local rings of $\operatorname{Spec} A$ are the local rings of $X$ at these points. So $\mathrm{Reg}(\operatorname{Spec} A) = j^{-1}(\mathrm{Reg}\, X)$. For a morphism $Y \to X$, the points of $Y_A = Y \times_X \operatorname{Spec} A$ are the points of $Y$ over the image of $j$, and the local rings of $Y_A$ are the local rings of $Y$ at these points (Step 1 of the proof of Theorem 12.10.11).

Part 1. Let $\pi \colon Y \to X$ be a resolution and $\pi_A \colon Y_A \to \operatorname{Spec} A$ its base change. It is proper. The scheme $Y_A$ is regular, because its local rings are local rings of $Y$. By Lemma 12.17.5, part 3, $\pi_A$ is an isomorphism over $j^{-1}(X_\pi) \supseteq j^{-1}(\mathrm{Reg}\, X) = \mathrm{Reg}(\operatorname{Spec} A)$. For density, let $\zeta$ be the generic point of an irreducible component of $Y_A$. Its local ring in $Y_A$ has dimension 0, and it is the local ring of $Y$ at $\zeta$. The scheme $Y$ is integral, so $\zeta$ is the generic point of $Y$. So $Y_A$ is irreducible, and its generic point lies over the generic point of $X$, which is in $\mathrm{Reg}(\operatorname{Spec} A)$. So $\pi_A^{-1}(\mathrm{Reg}(\operatorname{Spec} A))$ is a nonempty open subset of the irreducible space $Y_A$, and it is dense.

Part 2. Let $\pi_A \colon Y_A \to \operatorname{Spec} A$ be a resolution. The scheme $\operatorname{Spec} A$ is the limit of the affine open neighbourhoods $V$ of $x$, with affine transition maps. The morphism $\pi_A$ is of finite presentation. By [EGA4, 8.8.2] there are such a $V$ and a morphism of finite type $\pi \colon Y \to V$ whose base change to $\operatorname{Spec} A$ is $\pi_A$. By [EGA4, 8.10.5], after we shrink $V$, the morphism $\pi$ is proper. We shrink $V$ three more times. Each time we replace $V$ by an open neighbourhood of $x$, and $Y$ by its preimage.

Step 1 (regularity). The set $\operatorname{Sing}\, Y$ is closed (Theorem 12.3.6), and $\pi$ is proper, so $D = \pi(\operatorname{Sing}\, Y)$ is closed in $V$. The points of $Y$ over the image of $j$ are the points of $Y_A$, with the same local rings, so they are regular. So $D$ does not meet the image of $j$, and $x \notin D$. Replace $V$ by $V \setminus D$. Then $Y$ is regular.

Step 2 (the isomorphism). Let $N = V \setminus V_\pi$ be the non-isomorphism locus. It is closed (Lemma 12.17.5, part 1). By Lemma 12.17.5, part 3, $j^{-1}(N)$ is the non-isomorphism locus of $\pi_A$, which lies in $\mathrm{Sing}(\operatorname{Spec} A) = j^{-1}(\mathrm{Sing}\, V)$. Let $N' = N \cap \mathrm{Reg}\, V$. It is locally closed, so it has finitely many irreducible components, with generic points $\zeta_1, \dots, \zeta_m$, and its closure is the union of the closures of the $\zeta_i$. Assume that $x$ lies in the closure of $\zeta_i$. Then $\zeta_i$ is a generization of $x$, so $\zeta_i = j(\zeta_i')$ with $\zeta_i' \in j^{-1}(N) \cap j^{-1}(\mathrm{Reg}\, V)$. This set is empty, which is a contradiction. So $x$ is not in the closure $\overline{N'}$. Replace $V$ by $V \setminus \overline{N'}$. Then $N \subseteq \mathrm{Sing}\, V$, so $\pi$ is an isomorphism over $\mathrm{Reg}\, V$.

Step 3 (density). The choice of the component gives a connected component $Y^0$ of $Y$ such that $Y^0 \to V$ is a resolution. Here $V$ is a variety, because it is a nonempty open subset of $X$. $\square$

The research note on K6 of this project states part 2 for points that are not closed, with [CP19] as the source of the local resolution. Theorem 12.10.11 already contains that case, so we do not repeat it. Part 2 also holds at a closed point, once the local ring there has a resolution.

**Proposition 12.17.8 (isolated singular points).** Let $X$ be a variety over $k$ such that $\mathrm{Sing}\, X$ is finite. Then the points of $\mathrm{Sing}\, X$ are closed, and $X$ has a resolution if and only if $\operatorname{Spec} \mathcal{O}_{X,x}$ has a resolution for each $x \in \mathrm{Sing}\, X$.

Lean: none.

Status: proved here, given [EGA4, 8.8.2 and 8.10.5].

*Proof.* Let $x \in \mathrm{Sing}\, X$. The closure of $\{x\}$ is an irreducible closed subset of the closed set $\mathrm{Sing}\, X$, so it is finite. An irreducible closed subset of positive dimension of a scheme of finite type over $k$ has infinitely many points. So $x$ is closed.

"Only if" is Lemma 12.17.7, part 1. For "if", let $\mathrm{Sing}\, X = \{x_1, \dots, x_r\}$. By Lemma 12.17.7, part 2, each $x_i$ has an open neighbourhood $V_i$ with a resolution $\pi_i \colon Y_i \to V_i$. Replace $V_i$ by $V_i \setminus \{x_l : l \ne i\}$, which is open, and $Y_i$ by its preimage (Lemma 12.17.6, part 1). Then $V_i \cap \mathrm{Sing}\, X = \{x_i\}$. Put $V_0 = \mathrm{Reg}\, X$ and $\pi_0 = \mathrm{id}$. The open sets $V_0, \dots, V_r$ cover $X$, and for $i \ne l$ the intersection $V_i \cap V_l$ lies in $\mathrm{Reg}\, X$. So $\pi_i$ and $\pi_l$ are isomorphisms over $V_i \cap V_l$. Glue the schemes $Y_i$ along the open sets $\pi_i^{-1}(V_i \cap V_l)$, with the isomorphisms $\pi_l^{-1} \circ \pi_i$ [Har, Chapter II, Exercise 2.12]. The cocycle condition holds, because each of these isomorphisms commutes with the maps to $X$. We get a scheme $Z$ with a morphism $\rho \colon Z \to X$ such that $\rho^{-1}(V_i) = Y_i$ for each $i$. Properness is local on the target [Har, Chapter II, Corollary 4.8], so $\rho$ is proper. The scheme $Z$ is regular, and $\rho$ is an isomorphism over $V_0 = \mathrm{Reg}\, X$. The scheme $Z$ is covered by the integral open sets $Y_i$, and each $Y_i$ meets $Y_0$ in a nonempty open set. So $Z$ is irreducible, and $\rho^{-1}(\mathrm{Reg}\, X)$ is dense. So $\rho$ is a resolution. $\square$

The research note on K6 of this project asks that the neighbourhoods $V_i$ are pairwise disjoint. This is not possible: two nonempty open subsets of an irreducible space meet. The proof above glues along overlaps in $\mathrm{Reg}\, X$ instead.

**Lemma 12.17.9 (the disconnection lemma).** Let $Y$ be an integral Noetherian scheme, and let $\pi' \colon Y' \to Y$ be a proper birational morphism with $Y'$ integral and regular. Let $E = Y \setminus Y_{\pi'}$ be its non-isomorphism locus (Lemma 12.17.5). Assume that $E = E_1 \cup E_2$ with $E_1$ and $E_2$ closed, $E_1 \cap E_2 = \emptyset$ and $E_1 \subseteq \mathrm{Reg}\, Y$. Then there is a proper birational morphism $\rho \colon Z \to Y$ with $Z$ integral and regular, such that $\rho$ is an isomorphism over $Y \setminus E_2$.

Lean: none.

Status: proved here.

*Proof.* The open set $Y \setminus E$ is isomorphic to the open set $\pi'^{-1}(Y \setminus E)$ of $Y'$, so it is regular. With $E_1 \subseteq \mathrm{Reg}\, Y$ this gives that $Y \setminus E_2 = (Y \setminus E) \cup E_1$ is regular. Put $P = \pi'^{-1}(Y \setminus E_1)$, an open subscheme of $Y'$, and $Q = Y \setminus E_2$. Both are regular. Glue $P$ and $Q$ along the open sets $\pi'^{-1}(Y \setminus E) \subseteq P$ and $Y \setminus E \subseteq Q$, with the isomorphism $\pi'$ [Har, Chapter II, Exercise 2.12]. We get a scheme $Z$ and a morphism $\rho \colon Z \to Y$ that is $\pi'$ on $P$ and the inclusion on $Q$. These agree on the overlap. We have $(Y \setminus E_1) \cap (Y \setminus E_2) = Y \setminus E$. So $\rho^{-1}(Y \setminus E_1) = P$ and $\rho^{-1}(Y \setminus E_2) = Q$. The sets $Y \setminus E_1$ and $Y \setminus E_2$ cover $Y$, because $E_1 \cap E_2 = \emptyset$. Over the first one $\rho$ is the proper morphism $P \to Y \setminus E_1$, and over the second one it is the identity. Properness is local on the target, so $\rho$ is proper. The scheme $Z$ is regular, because $P$ and $Q$ are regular. The open set $Y \setminus E$ is not empty, because $\pi'$ is birational. So $P$ and $Q$ are integral, and they meet in a nonempty open set. So $Z$ is integral. The morphism $\rho$ is an isomorphism over $Y \setminus E_2$, and so it is birational. $\square$

The lemma does not need $Y$ to be normal.

**Corollary 12.17.10 (a form of K6 for one variety).** Let $X$ be a variety over $k$. Then $X$ has a resolution if and only if there are a variety $Y$ with a proper birational morphism $e \colon Y \to X$ that is an isomorphism over $\mathrm{Reg}\, X$, and a proper birational morphism $\pi' \colon Y' \to Y$ with $Y'$ integral and regular, with this property: each connected component of the non-isomorphism locus $E$ of $\pi'$ that meets $e^{-1}(\mathrm{Reg}\, X)$ lies in $\mathrm{Reg}\, Y$.

Lean: none.

Status: proved here.

*Proof.* "If". The closed set $E$ has finitely many irreducible components, so it has finitely many connected components, and each of them is open and closed in $E$. Let $E_1$ be the union of the connected components that lie in $\mathrm{Reg}\, Y$, and $E_2$ the union of the others. Then $E_1$ and $E_2$ are closed and disjoint, and $E_1 \subseteq \mathrm{Reg}\, Y$. By hypothesis $E_2$ does not meet $e^{-1}(\mathrm{Reg}\, X)$. Lemma 12.17.9 gives $\rho \colon Z \to Y$ that is an isomorphism over $Y \setminus E_2 \supseteq e^{-1}(\mathrm{Reg}\, X)$. So $e \circ \rho$ is proper, $Z$ is integral and regular, and $e \circ \rho$ is an isomorphism over $\mathrm{Reg}\, X$. By the Conventions it is a resolution. "Only if". Take $Y = X$, $e = \mathrm{id}$, and a resolution $\pi' \colon Y' \to X$. Then $E = \mathrm{Sing}\, X$ does not meet $\mathrm{Reg}\, X$. $\square$

Each known proof in dimension 3 builds such a pair $(Y, Y')$ by blowups over $\mathrm{Sing}\, X$. The open part is to build it in dimension 4.

**Remark 12.17.11 (the disjointness is needed).** Keep the notation of Lemma 12.17.9, but assume that the closed sets $E_1$ and $E_2$ meet. The gluing of the proof still gives a scheme $Z$ and a morphism $\rho \colon Z \to Y$. The morphism $\pi'$ is proper and birational, so it is surjective, and the image of $\rho$ is $(Y \setminus E_1) \cup (Y \setminus E_2) = Y \setminus (E_1 \cap E_2)$. This is not all of $Y$. A proper birational morphism to an integral scheme is surjective, so $\rho$ is not proper. It is separated, because it is separated over each of the two open sets $Y \setminus E_1$ and $Y \setminus E_2$ that cover its image. So the failure is the properness. The research note on K6 of this project says that the gluing is not separated. That describes a different gluing: the gluing of $\mathrm{Reg}\, X$ and a regular modification $X'$ along the open set where they agree, as in Remark 12.7.5, item 4. That gluing is not separated over $X$ (Exercise 3).

### The local core and the gluing core

**Definition 12.17.12 (the statements C1 and C2).** Let $k$ be a field.

1. $\mathrm{C1}(k)$, the local core. For each normal 4-fold $X$ over $k$ and each closed point $x \in X$, the scheme $\operatorname{Spec} \mathcal{O}_{X,x}$ has a resolution.
2. $\mathrm{C2}(k)$, the gluing core. Let $X$ be a 4-fold over $k$ and $X = W_1 \cup \dots \cup W_n$ a cover by nonempty open sets. If each $W_i$ has a resolution, then $X$ has a resolution.

For a prime $p$, *C1 at $p$* is the statement: if (LU$_p$) holds and $\mathrm{RM}_4(k)$ holds for each algebraically closed field $k$ of characteristic $p$, then $\mathrm{C1}(k)$ holds for each such $k$. *C2 at $p$* is the same statement with $\mathrm{C2}(k)$.

Lean: C1 at $p$ is `Singularity.T8KernelSix.LocalStrongResolutionFour`, and C2 at $p$ is `Singularity.T8KernelSix.StrongResolutionGlueFour`. They are statements only.

Status: definition. C1 and C2 are open for each prime $p$.

In C2 the variety $X$ need not be quasi-projective. C2 is open also for projective $X$. If the members of the cover meet only in $\mathrm{Reg}\, X$, then C2 is easy, by the gluing in the proof of Proposition 12.17.8 (Exercise 6). In general two resolutions of $W_i$ and $W_l$ need not agree over $W_i \cap W_l$, because this set can contain singular points. To glue them, one needs a resolution that dominates both of them over $W_i \cap W_l$, and this is a resolution problem again.

**Theorem 12.17.13 (K6 is a local problem and a gluing problem).** Let $k$ be a field. Then $\mathrm{Res}_4^{\rm iso}(k)$ holds if and only if $\mathrm{C1}(k)$ and $\mathrm{C2}(k)$ hold. So for each prime $p$, K6 at $p$ holds if and only if C1 at $p$ and C2 at $p$ hold.

Lean: `Singularity.T8KernelSix.strongResolutionGlueFour_of_kernelSix` proves that K6 at $p$ gives C2 at $p$. The other implications are not in Lean. They use the flat base change to a local ring and the limit theorems of [EGA4, Section 8], and Mathlib has neither.

Status: proved here, given Theorem 12.10.11, which rests on Theorem 2.1.4 of Volume 9 [CP19].

*Proof.* Assume $\mathrm{Res}_4^{\rm iso}(k)$. Lemma 12.17.7, part 1, gives $\mathrm{C1}(k)$, and $\mathrm{C2}(k)$ holds because its conclusion holds.

Conversely, assume $\mathrm{C1}(k)$ and $\mathrm{C2}(k)$, and let $X$ be a 4-fold over $k$. By Lemma 12.17.6, part 2, it is enough to find a resolution of the normalization $X'$ of $X$, which is a normal 4-fold. Theorem 12.10.11 gives a proper birational morphism $\pi \colon Z \to X'$ from a variety $Z$ and a finite set $S \subseteq \mathrm{Sing}\, X'$ of closed points, such that $\pi$ is an isomorphism over $\mathrm{Reg}\, X'$ and $Z$ is regular at each point over $X' \setminus S$. Put $W_0 = X' \setminus S$. It contains $\mathrm{Reg}\, X'$, so $\pi^{-1}(W_0) \to W_0$ is proper, its source is regular, and it is an isomorphism over $\mathrm{Reg}\, W_0 = \mathrm{Reg}\, X'$. The preimage of $\mathrm{Reg}\, X'$ is a nonempty open subset of the variety $Z$, so it is dense. So $W_0$ has a resolution. For each $s \in S$, $\mathrm{C1}(k)$ gives a resolution of $\operatorname{Spec} \mathcal{O}_{X',s}$, and Lemma 12.17.7, part 2, gives an open neighbourhood $W_s$ of $s$ with a resolution. The open sets $W_0$ and $W_s$, $s \in S$, cover $X'$. So $\mathrm{C2}(k)$ gives a resolution of $X'$.

For the second claim, fix $p$ and assume the hypotheses (LU$_p$) and $\mathrm{RM}_4(k)$ for each algebraically closed field $k$ of characteristic $p$. Then the conclusion of K6 is $\mathrm{Res}_4^{\rm iso}(k)$ for each such $k$, and the conclusions of C1 and C2 at $p$ are $\mathrm{C1}(k)$ and $\mathrm{C2}(k)$ for each such $k$. The first claim shows that these are equivalent. $\square$

If $\mathrm{Sing}\, X$ is finite, Proposition 12.17.8 shows that C1 at the points of $\mathrm{Sing}\, X$ is enough, and C2 is not needed.

### The last step of Cutkosky in dimension 4

**Remark 12.17.14 (an audit of [Cut09, Section 17] in dimension 4).** Does K6 follow from K1 and a regular modification? We do not know. We read [Cut09, Section 17] in the arXiv version (arXiv:math/0606530), and we check each step in dimension 4. Let $V$ be a normal projective 4-fold (Lemma 12.17.6), and let $U = \mathrm{Reg}\, V$. The steps are these.

- S1. There is a projective birational morphism $\Phi \colon W \to V$ with $W$ regular [Cut09, Theorem 16.2]. In dimension 4 this is the hypothesis $\mathrm{Res}_4^{\rm pr}$. Theorem 12.7.2, part 2, gives it from $\mathrm{LU}_4^-$ and $\mathrm{Fund}_4$.
- S2. Let $G$ be the closure in $V$ of the fundamental locus of the birational map $\Phi^{-1}$ on $U$. Since $V$ is normal, $G$ has dimension at most $\dim V - 2$, by the main theorem of Zariski. In dimension 3, $G$ consists of curves and points. In dimension 4 it can contain surfaces.
- S3. A sequence of blowups of points over $\mathrm{Sing}\, V$, followed by a normalization, gives $\beta \colon V_1 \to V$ that is an isomorphism over $U$, such that the strict transforms of the curves of $G$ lie in $\mathrm{Reg}\, V_1$ [Cut09, Lemma 17.1]. The proof of Lemma 17.1 has two parts. The first part makes the strict transform of the curve $C$ nonsingular by blowups of points [Cut04, Corollary 4.4]. The second part blows up, again and again, the point of the strict transform of $C$ over a point of $C \cap \mathrm{Sing}\, V$, and the computation with $f / x^{m_d + n}$ shows that the strict transform of $C$ enters the regular locus. As stated, Lemma 17.1 allows blowups of any points. But $\beta$ must be an isomorphism over $U$, so the first part must blow up only points over $\mathrm{Sing}\, V$. This is possible, because the second part needs only that $C$ is nonsingular at the points of $C \cap \mathrm{Sing}\, V$ (Exercise 8). We found no step of the proof that uses $\dim V = 3$. We did not write out the proof in dimension 4, so we do not state it as a lemma. For the surfaces of $G$ the step is open. This is problem O1 below.
- S4. Let $\mathcal{J}$ be the ideal with $V_1 = \operatorname{Bl}_{\mathcal{J}} V$. A principalization $\gamma \colon W_1 \to W$ of $\mathcal{J} \mathcal{O}_W$ that is an isomorphism over $\Phi^{-1}(U)$ [Cut09, Theorem 1.3]. The morphism $\beta$ is an isomorphism over $U$, so $\mathcal{J}$ is invertible on $U$, and $\mathcal{J} \mathcal{O}_W$ is invertible on $\Phi^{-1}(U)$. So in dimension 4 the scheme form of K1 is enough for this step.
- S5. Let $C_1, \dots, C_r$ be the curves in the fundamental locus of $\Psi^{-1} \colon V_1 \dashrightarrow W_1$ that do not meet $\beta^{-1}(U)$ and that meet the strict transform of $G$. Cutkosky factors $W_1 \to V_1$ near the generic point of each $C_i$ by the theorem of Zariski and Abhyankar [Abh56]. In dimension 4 the corresponding loci are surfaces and curves. At the generic point of a surface the local ring of $V_1$ is regular of dimension 2, and [Abh56] applies. At the generic point of a curve the local ring has dimension 3, and the factorization fails [Cut09, Section 3, Steps 4 and 5]. A substitute is needed. One could blow up an ideal that agrees near the generic point of $C_i$ with an ideal whose blowup is $W_1$, but we did not check the bookkeeping of the supports and of the normality.
- S6. Blowups of points $V_2 \to V_1$ separate the strict transforms of the $C_i$ from the strict transforms of the curves of $G$. In dimension 3 the two sets meet in finitely many points. In dimension 4 they can meet along a curve in $\mathrm{Reg}\, V_1$, and the blowup of a singular curve makes $V_2$ singular. We expect that K1 on a neighbourhood of $G$ in $\mathrm{Reg}\, V_1$, with the extension of ideals of Lemma 12.7.7, keeps the regularity. We did not check this.
- S7. A principalization of $\mathcal{K} \mathcal{O}_{W_1}$ [Cut09, Theorem 1.3], where $V_3 = \operatorname{Bl}_{\mathcal{K}} V_2$. The support of $\mathcal{K}$ lies over $\mathrm{Sing}\, V$, so K1 is enough.
- S8. Let $G_3$ be the fundamental locus of $\alpha^{-1}$, where $\alpha \colon W_2 \to V_3$. Let $H$ be the union of the connected components of $G_3$ that contain the strict transform of $G$, and $H' = G_3 \setminus H$. Cutkosky writes: "By our construction, $H \cap H' = \emptyset$, $H$ is contained in the nonsingular locus of $V_3$, and $\delta(H')$ is contained in the singular locus of $V$." The first claim holds by the definition of $H$. The claim $H \subseteq \mathrm{Reg}\, V_3$ is the hypothesis of Corollary 12.17.10, and the text does not argue it. Then Cutkosky blows up an ideal $\mathcal{L}_1$ on $V_3$ that removes $H$, and this last step is Lemma 12.17.9 in substance.

We found two typos in [Cut09, Section 17]. In "$\mathcal{M} = \mathcal{M}_1 \cap \mathcal{M}_2$ where $\mathcal{O}_{V_3}$ is supported on $H'$", the sheaf should be $\mathcal{O}_{V_3} / \mathcal{M}_1$. In "the birational map $V_4 \to W_3$", the target should be $W_2$. In dimension 3, [CP19, Proposition 4.6, Step 4] gives an independent proof of the disconnection.

So two problems remain open in dimension 4, besides K1 and the substitute for S5.

- *O1.* Let $V$ be a normal 4-fold and $S \subseteq V$ a surface whose generic point lies in $\mathrm{Reg}\, V$. Find $e \colon V_1 \to V$, an isomorphism over $\mathrm{Reg}\, V$, such that the strict transform of $S$ lies in $\mathrm{Reg}\, V_1$. K6 gives O1: take for $V_1$ a resolution of $V$. With the curve case of S3 at the generic points of the curves of $S \cap \mathrm{Sing}\, V$, we expect that the bad locus can be made finite, as in Lemma 12.17.7. At the remaining closed points O1 is a local statement of the type of C1. We did not check the curve case over excellent local rings of dimension 3.
- *O2.* After S6 and S7, no connected component of the new fundamental locus that meets the strict transform of $G$ meets the part over $\mathrm{Sing}\, V$. In dimension 3 the text of [Cut09] does not argue this, and we expect the argument to be in [Cos92], which we did not open. In dimension 4 a separation step can need a resolution of $\operatorname{Bl}_Q \Omega$ with $\Omega \subseteq \mathrm{Reg}\, V_1$ regular, and that is $\mathrm{K6}^{\rm reg}$. So the argument is circular unless $\mathrm{K6}^{\rm reg}$ is proved first.

We expect that, under (LU$_p$) and $\mathrm{Res}_4^{\rm pr}$, the statements K1, O1, O2 and a substitute for S5 give K6. We do not claim this, because we did not check the details.

**Remark 12.17.15 (the method of Hironaka and K1).** One can try to embed $X$ locally in a regular variety $P$ and principalize the ideal of $X$, or of $\mathrm{Sing}\, X$, with K1. This does not work as it is, for three reasons.

1. *The ambient dimension.* At a point $x \in \mathrm{Sing}\, X$ of a 4-fold the embedding dimension is at least 5. So $\dim P \ge 5$, and K1, which is about regular schemes of dimension at most 4, does not apply. A principalization on regular schemes of dimension $N \ge 5$ is a different open problem.
2. *No control over $X$.* A weak principalization of the ideal $I_X$ on $P$ is an isomorphism over the invertible locus of $I_X$, which is $P \setminus X$. It says nothing about $X$ itself. Even the strong form $\mathrm{Princ}_N$ has its centers in $V(I_X) = X$, so they can meet regular points of $X$. In characteristic 0 the isomorphism over the regular locus of $X$ comes from the functoriality of the principalization for smooth morphisms (item 1 of What is known). The forms of Definition 12.7.10 have no functoriality.
3. *A regular modification first.* Let $X' \to X$ be a regular modification. K1 for $I_{\mathrm{Sing}\, X} \mathcal{O}_{X'}$ gives $W \to X'$ that is an isomorphism outside the preimage of $\mathrm{Sing}\, X$. But $X' \to X$ is in general not an isomorphism over $\mathrm{Reg}\, X$ (Example 12.7.3), and the composite with $W \to X'$ cannot repair this. A repair needs a contraction, and no blowup method gives one.

*The strong form of principalization.* With $\mathrm{Princ}_4$ of Definition 12.7.10, part 3, the method of [CP19, Proposition 4.6, Steps 2 to 4] is the natural candidate for K6. Its Lemma 4.5 uses the factorization for regular local rings of dimension 2. In dimension 4 one needs it for regular local rings of dimension 3, where it fails [Cut09, Section 3, Steps 4 and 5]. So we do not claim that $\mathrm{Princ}_4$ and $\mathrm{Res}_4^{\rm pr}$ give K6. No counterexample is known either. K6 holds in characteristic 0, and we know no counterexample in characteristic $p$ to any part of it.

**Example 12.17.16 (a smaller center can give a singular blowup).** Let $k$ be a field of any characteristic, let $\Omega = \mathbb{A}^4_k = \operatorname{Spec} k[x, y, z, w]$, and let $n \ge 2$. The ideal $I = (y, z, w)$ is the ideal of a line, and $\operatorname{Bl}_I \Omega \cong \mathbb{A}^1_k \times \operatorname{Bl}_0 \mathbb{A}^3_k$ is regular. Let $\mathfrak{m} = (x, y, z, w)$. The ideal $J = I + \mathfrak{m}^n = (x^n, y, z, w)$ has the smaller support $\{0\}$, and $\operatorname{Bl}_J \Omega \to \Omega$ is an isomorphism over $\Omega \setminus \{0\}$. We show that $\operatorname{Bl}_J \Omega$ is singular.

The blowup is covered by the four charts $\operatorname{Spec} R[J / g]$, where $R = k[x, y, z, w]$ and $g$ runs over the generators $x^n, y, z, w$. Take $g = w$, and put $a = x^n / w$, $b = y / w$, $c = z / w$. Then $R[J/w] = k[x, w, a, b, c]$, a subring of $k(x, y, z, w)$, because $y = bw$ and $z = cw$. Let $F = x^n - AW$ in the polynomial ring $k[X, W, A, B, C]$. The polynomial $F$ has degree 1 in $A$, with the coefficient $-W$, and $W$ does not divide $X^n$. So $F$ is irreducible, and $(F)$ is a prime ideal of height 1. The surjection $k[X, W, A, B, C] \to R[J/w]$ sends $F$ to 0. Its kernel is a prime ideal that contains $(F)$, and both quotients are domains of dimension 4. So the kernel is $(F)$, and the chart is the hypersurface $F = 0$ in $\mathbb{A}^5_k$.

Let $P$ be a point of the chart. If $w(P) \ne 0$ or $a(P) \ne 0$, then $\partial F / \partial A = -W$ or $\partial F / \partial W = -A$ does not vanish at $P$. So $F$ is not in the square of the maximal ideal of $P$ in $\mathbb{A}^5_k$, and the chart is regular at $P$. If $w(P) = a(P) = 0$, then $x^n = aw$ gives $x(P) = 0$. At such a point $F \in (x, w, a)^2$, because $n \ge 2$, so $F$ lies in the square of the maximal ideal, and the local ring of the chart has dimension 4 and embedding dimension 5. So the singular locus of the chart is the plane $x = w = a = 0$, with the coordinates $b, c$. It lies over the origin of $\Omega$. The charts for $y$ and for $z$ are the same, with the roles of the variables exchanged. The chart for $x^n$ is $\operatorname{Spec} k[x, y/x^n, z/x^n, w/x^n]$, a polynomial ring in 4 variables, so it is regular.

So the support of a center with a regular blowup cannot be made smaller in this naive way. This fits [CP19, Remark 1.4]: a resolution is the blowup of an ideal, but this ideal need not have its support in the singular locus.

### The open core

**Conjecture 12.17.17 (the core of K6).** Let $p$ be a prime, and let $k$ be an algebraically closed field of characteristic $p$. Assume (LU$_p$) and $\mathrm{RM}_4(k')$ for each algebraically closed field $k'$ of characteristic $p$. Then:

1. for each normal 4-fold $X$ over $k$ and each closed point $x \in X$, the scheme $\operatorname{Spec} \mathcal{O}_{X,x}$ has a resolution (C1);
2. for each 4-fold $X$ over $k$ and each finite open cover of $X$ whose members have resolutions, $X$ has a resolution (C2).

Lean: part 1 is `Singularity.T8KernelSix.LocalStrongResolutionFour` and part 2 is `Singularity.T8KernelSix.StrongResolutionGlueFour`, as statements at $p$.

Status: open. By Theorem 12.17.13 it is equivalent to K6 at $p$.

**Remark 12.17.18 (the simplest open case).** Let $X$ be a normal projective 4-fold over an algebraically closed field $k$ of characteristic $p$, with one singular point $x$, and let $\Phi \colon X' \to X$ be a projective regular modification. By Proposition 12.17.8, $X$ has a resolution if and only if $\operatorname{Spec} \mathcal{O}_{X,x}$ has one. So this case is C1 at an isolated singular point. Let $E$ be the non-isomorphism locus of $\Phi$, and let $G$ be the closure of $E \setminus \{x\}$. If $x \notin G$, then $E = G \cup (E \cap \{x\})$ with disjoint closed parts, and $G \subseteq X \setminus \{x\} = \mathrm{Reg}\, X$. So Lemma 12.17.9, with $E_1 = G$ and $E_2 = E \cap \{x\}$, gives a resolution of $X$. The open case is $x \in G$: the morphism $\Phi$ blows up regular points that accumulate at $x$. If $G$ contains a surface through $x$, the method of Remark 12.17.14 needs O1 at $x$. We know no method that treats this case in general.

### Lean

The Lean statements of this section are in `Singularity/Valuation/T8KernelSix.lean` (pull request #918 of singularity-lean), in the namespace `Singularity.T8KernelSix`. The file states `KernelSix`, `KernelSixAllFields`, `KernelSixRegularBase`, `LocalStrongResolutionFour` and `StrongResolutionGlueFour` (Definitions 12.17.1 and 12.17.12). These are open. The file proves the direct relations `kernelSix_of_kernelSixAllFields`, `kernelSixRegularBase_of_kernelSix` and `strongResolutionGlueFour_of_kernelSix` (Proposition 12.17.2, part 2, and one direction of Theorem 12.17.13). It also proves `strongResolutionOfRegularModificationFour_iff_kernelSix`: with the theorem of Cossart and Piltant in dimension at most 3 as the hypothesis `h3`, box E4 `Singularity.StrongResolutionOfRegularModificationFour` holds if and only if K6 holds at each prime. This is the equivalence of Proposition 12.7.4 and Remark 12.7.5, item 5, and the library does not prove `h3`. Proposition 12.17.3 and Corollary 12.17.4 are not in Lean, because Mathlib has no blowup of a scheme along an ideal sheaf. Lemmas 12.17.5, 12.17.6 and 12.17.7, Proposition 12.17.8 and the other directions of Theorem 12.17.13 are not in Lean, because they use the limit theorems of [EGA4, Section 8] or the normalization. Lemma 12.17.9 and Corollary 12.17.10 are not in Lean.

### Exercises

1. Let $X$ be a variety and $\Omega \subseteq \mathrm{Reg}\, X$ a nonempty open set. Show that $\mathrm{Res}(X, \Omega)$ holds if and only if $X$ has a regular modification that is an isomorphism over $\Omega$. Hint: for "only if", show as in the Conventions that $Y$ is integral and that $\pi$ is birational.
2. In Example 12.17.16, show that the fibre of $\operatorname{Bl}_J \Omega$ over the origin is $\mathbb{P}^3_k$, with the homogeneous coordinates $T_0, T_1, T_2, T_3$ for $x^n, y, z, w$, and that the singular locus of $\operatorname{Bl}_J \Omega$ is the plane $T_0 = 0$ in this fibre. Hint: $x^n, y, z, w$ is a regular sequence, so the fibre cone of $J$ is a polynomial ring in four variables over $k$. On the chart for $w$, the fibre is $x = w = 0$, with the coordinates $a = T_0/T_3$, $b$, $c$.
3. Let $X = \mathbb{A}^4_k$ and let $X' \to X$ be the blowup of the origin. Glue $X$ and $X'$ along the open set $X \setminus \{0\}$ and its preimage. Show that the result is not separated over $X$. Hint: take a line through the origin, its strict transform, and the valuative criterion; the origin of $X$ and a point of the exceptional $\mathbb{P}^3_k$ are both limits of the same curve.
4. Show that K6 over each field at $p$ (Definition 12.17.1, part 3) implies the reading of Section 12.1: if (LU$_p$) holds and $\mathrm{RM}_4(k)$ holds for each field $k$ of characteristic $p$, then $\mathrm{Res}_4^{\rm iso}(k)$ holds for each such $k$. Show that the proof of the relations after Conjecture 12.1.11 uses only part 3 for one field at a time. Hint: the proof shows $\mathrm{RM}_4(k)$ for the field $k$ at hand.
5. Show that Lemma 12.17.5, part 2, fails without the hypothesis that $f$ is of finite type. Hint: take a curve $X$, a closed point $x$, and $f \colon \operatorname{Spec} \mathcal{O}_{X,x} \to X$. The base change of $f$ to $\operatorname{Spec} \mathcal{O}_{X,x}$ is an isomorphism, because $f$ is a monomorphism. The image of $f$ is not open.
6. Let $X$ be a 4-fold and $X = W_1 \cup W_2$ an open cover with $W_1 \cap W_2 \subseteq \mathrm{Reg}\, X$. Show that resolutions of $W_1$ and $W_2$ glue to a resolution of $X$. This is the easy case of C2. Hint: follow the proof of Proposition 12.17.8.
7. Let $\nu \colon X' \to X$ be the normalization of the cuspidal cubic $y^2 = x^3$ in $\mathbb{A}^2_k$. Show that $X'$ is regular, that $\nu$ is a resolution, and that $\nu$ is not an isomorphism over any neighbourhood of the cusp. Show that for a 4-fold $X$ the inclusion $\nu^{-1}(\mathrm{Reg}\, X) \subseteq \mathrm{Reg}\, X'$ of Lemma 12.17.6 can be strict. Hint: the normalization is $t \mapsto (t^2, t^3)$. For the 4-fold, take the product of the cubic with $\mathbb{A}^3_k$.
8. In the proof of [Cut09, Lemma 17.1], show that it is enough to blow up points over $\mathrm{Sing}\, V$. Hint: the second part of the proof is local at a point $q \in C \cap \mathrm{Sing}\, V$, and it uses only that $C$ is nonsingular at $q$. The singular points of a curve over a given finite set of points can be resolved by blowups of points over this set.

### What this section does not prove

- It does not prove K6 at any prime, in any of the forms of Definition 12.17.1, and it does not prove C1, C2, O1, O2 or Conjecture 12.17.17.
- It does not claim that K1, O1, O2 and a substitute for step S5 give K6, and it does not claim that $\mathrm{Princ}_4$ and $\mathrm{Res}_4^{\rm pr}$ give K6.
- It does not decide whether K1 gives $\mathrm{K6}^{\rm reg}$.
- It does not prove the theorem of Cossart and Piltant (Theorem 2.1.4 of Volume 9), Theorem 12.10.11, or the other cited results. It does not check [Cos92], [Tem08], [Lip78], [CP08] or [CP09] beyond the statements quoted, the numbering of the book [Kol07], or the sketched Step 4 of [CP19, Proposition 4.6].
- In Remark 12.17.14 it does not check steps S5, S6 and S8 in dimension 4, and it does not write out [Cut09, Lemma 17.1] in dimension 4.

### Status

- Proposition 12.17.2, Proposition 12.17.3, Corollary 12.17.4, Lemmas 12.17.5, 12.17.6, 12.17.7 and 12.17.9, Proposition 12.17.8, Corollary 12.17.10 and Theorem 12.17.13 are proved here, given the results of [Har], [Mat], [Stacks] and [EGA4] quoted in the proofs, given Theorem 2.1.4 of Volume 9 for Proposition 12.17.3 and Corollary 12.17.4, and given Theorem 12.10.11 for Theorem 12.17.13. Example 12.17.16 is proved here, in each characteristic.
- K6, its forms, C1, C2 and Conjecture 12.17.17 are open for each prime $p$. The audit of Remark 12.17.14 and the conjectural reduction there are not claimed.
- These results are elementary consequences of known theorems. We do not claim that they are new. They come from the research note on K6 of this project. While we checked the note, we corrected these points. Theorem 2.1.4 enters the reductions through Theorem 12.10.11, so we do not repeat the spreading out at points that are not closed. The openness of the isomorphism locus needs neither properness nor coherent sheaves, and its content is the compatibility with localization (Lemma 12.17.5). The reduction to the normalization holds for each variety (Lemma 12.17.6, part 2). The neighbourhoods in Proposition 12.17.8 cannot be pairwise disjoint, and the proof glues along overlaps in $\mathrm{Reg}\, X$. Without the disjointness, the gluing of Lemma 12.17.9 fails to be proper, and it is separated (Remark 12.17.11). The first step of [Cut09, Lemma 17.1] must blow up only points over $\mathrm{Sing}\, V$. Definition 12.7.1, part 3, asks for a proper resolution, not a projective one. [Cos92] is quoted in arXiv:1004.2797 inside a proof over a finite field, as "Théorème, p. 115". We cite the theorem of Kollár by its name, and not by a number.
- In Lean, the statements of Definitions 12.17.1 and 12.17.12 and the relations listed in the subsection Lean are in `Singularity.T8KernelSix`. The other results of this section are not in Lean.

### Notes and references

The section follows the research note on K6 of this project. We reread the statements of [Cut09] and [CP19] that we use, and the proof of the strong resolution theorem in the arXiv version of [Kol07].

- [Cut09] S. D. Cutkosky, Resolution of singularities for 3-folds in positive characteristic, Amer. J. Math. 131 (2009), arXiv:math/0606530. Used: Theorem 1.1, Theorem 1.3, Theorem 16.2, Lemma 17.1 and Section 17, in Remark 12.17.14; Section 3, Steps 4 and 5, for the failure of factorization.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), arXiv:1412.0868. Used: Theorem 1.1 (Theorem 2.1.4 of Volume 9), Remark 1.4, Propositions 4.2, 4.4 and 4.6 and Lemma 4.5, for comparison, and the introduction.
- [Cos92] V. Cossart, Modèle projectif régulier et désingularisation, Math. Ann. 293 (1992), 115 to 121. Not opened. Used: the statement as quoted by Colliot-Thélène and Swinnerton-Dyer in arXiv:1004.2797.
- [Pil] O. Piltant, An axiomatic version of Zariski's patching theorem. Used: as cited in [CP19, Proposition 4.6, Step 4].
- [Kol07] J. Kollár, Lectures on Resolution of Singularities, Ann. of Math. Stud. 166 (2007), arXiv:math/0508332. Used: the theorem "Resolution of singularities, II" and its proof, in the arXiv version.
- [Hir64] H. Hironaka, Resolution of singularities of an algebraic variety over a field of characteristic zero, Ann. of Math. 79 (1964). Used: for comparison.
- [BM97] E. Bierstone and P. Milman, Invent. Math. 128 (1997). Used: for comparison.
- [Vil89] O. Villamayor, Ann. Sci. ENS 22 (1989). Used: for comparison.
- [EV98] S. Encinas and O. Villamayor (1998). Used: for comparison.
- [Tem08] M. Temkin, Desingularization of quasi-excellent schemes in characteristic zero, Adv. Math. 219 (2008), and the later papers. Not reread. Used: for comparison.
- [CP08], [CP09] V. Cossart and O. Piltant, J. Algebra 320 (2008) and 321 (2009). Used: as described in the introduction of [CP19].
- [Abh66] S. S. Abhyankar, Resolution of Singularities of Embedded Algebraic Surfaces (1966). Used: for comparison.
- [Abh56] S. S. Abhyankar, On the valuations centered in a local domain, Amer. J. Math. 78 (1956). Used: the factorization in dimension 2, as cited in [Cut09] and [CP19].
- [Cut04] S. D. Cutkosky, Resolution of Singularities, Graduate Studies in Mathematics 63 (2004). Used: Corollary 4.4, as cited in the proof of [Cut09, Lemma 17.1].
- [ZS2] O. Zariski and P. Samuel, Commutative Algebra II (1960). Used: Appendix 5, Theorem 3, as cited in [CP19, Lemma 4.5].
- [Lip78] J. Lipman, Desingularization of two-dimensional schemes, Ann. of Math. 107 (1978). Not reread. Used: for comparison.
- [dJ96], [ILO14], [Tem17] The theorems on alterations of de Jong, Gabber and Temkin, through Remark 12.10.21. Used: for comparison.
- [EGA4] A. Grothendieck, EGA IV. Used: 8.8.2 (morphisms of finite presentation over a limit) and 8.10.5 (properness and isomorphisms over a limit), in Lemmas 12.17.5 and 12.17.7.
- [Stacks] The Stacks project. Used: Tag 0805 (blowups commute with flat base change).
- [Har] R. Hartshorne, Algebraic Geometry (1977). Used: Chapter I, Theorem 3.9A; Chapter II, Exercise 2.12, Corollary 4.8, Exercise 4.9, Propositions 7.13 and 7.16; Chapter III, Exercise 5.7(d).
- [Mat] H. Matsumura, Commutative Ring Theory (1986). Used: Theorem 20.3 (regular local rings are factorial).
