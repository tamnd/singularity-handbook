---
title: First reductions
nodes: [SG0V100809, SG0V10080A, SG0V10080B]
sources: [EGA2, EGA4, Har, Mat86]
status: drafted
drafted_by: writer
reviewed_by: []
---
## First reductions

The method of the book works on the normalized link of Chapter 7, and the link is built from a scheme and an ideal. For the method to apply, the scheme should be normal and integral, the ideal should be nonzero, and the scheme should be regular off the zero set of the ideal; it helps if the ideal is invertible. This section reduces the one blowup theorem for an arbitrary pair to that situation. The reduction is short: one normalization and one normalized blowup. We also explain why two reductions that are standard in the classical approach are not needed, namely the reduction to quasi-projective schemes and the gluing of local resolutions. Throughout the section $k$ is an arbitrary field.

The input of the link is a scheme with a distinguished ideal that cuts out everything that is still to be resolved. We give this input a name.

**Definition 8.2.1 (boundary pair).** A *boundary pair* over $k$ is a pair $(Y, \pi)$ in which $Y$ is a normal integral separated scheme of finite type over $k$ and $\pi \subseteq \mathcal O_Y$ is a nonzero coherent ideal such that $Y \smallsetminus V(\pi)$ is regular. We call $\pi$ the *boundary ideal* and $V(\pi)$ the *boundary*.

Node: SG0V100809 · Lean: `Singularity.IsBoundaryPair`

A boundary pair is a pair in the sense of Definition 7.3.1: the boundary is nowhere dense because $\pi \ne 0$ and $Y$ is integral, and it contains $\operatorname{Sing} Y$. It is also the simplest instance of a graded pair (Definition 11.1.1), the one with the trivial torus, and Chapter 11 starts its induction from it.

*Example.* If $(X, B)$ is a pair in the sense of Definition 8.1.3 with $X$ normal and integral, then $(X, \mathcal I_B)$ is a boundary pair (Exercise 8.7.11). A second example is the cone $\tilde X = \operatorname{Spec} k[x,y,w]/(w^2 - xy)$ with $\pi = (w^2)$, which appears in Example 8.2.5: the cone is normal, its only singular point is the vertex, and the vertex lies on $V(w)$.

*Non-examples.* The cusp $X = \operatorname{Spec} k[x,y]/(y^2 - x^3)$ with $\pi = (x,y)$ is not a boundary pair, because $X$ is not normal; $X \smallsetminus V(\pi)$ is regular, so only normality fails. The cone $Y = \operatorname{Spec} k[x,y,w]/(w^2 - xy)$ with $\pi = (x - 1)$ is not a boundary pair, in any characteristic: $Y$ is normal and integral, but the vertex, where $x = 0$, lies outside $V(\pi)$, and $Y$ is not regular there because $w^2 - xy \in (x,y,w)^2$.

The first proposition is the reduction itself. We call its output the trivial frame of the pair, because it is the frame of Chapter 11 with trivial torus and trivial chain of flows (Definition 11.1.4); in this chapter the name is only a name.

**Proposition 8.2.2 (the trivial frame of a pair).** Let $(X, B)$ be a pair over $k$. Let $\nu \colon \tilde X \to X$ be the normalization, $\pi = \mathcal I_B \mathcal O_{\tilde X}$, and $\rho \colon X_1 = \operatorname{Bl}^\nu_\pi \tilde X \to \tilde X$ the normalized blowup of $\pi$. Then:

1. $\nu$ is finite, $\tilde X$ is the disjoint union of finitely many normal integral separated schemes of finite type over $k$, one for each irreducible component of $X$, and $\nu$ is an isomorphism over $X \smallsetminus B$;
2. $\rho$ is projective, $\pi\mathcal O_{X_1}$ is invertible, and $\rho$ is an isomorphism over $\tilde X \smallsetminus V(\pi)$;
3. $\nu \circ \rho$ maps $X_1 \smallsetminus V(\pi\mathcal O_{X_1})$ isomorphically onto $X \smallsetminus B$, which is regular;
4. every connected component $Y$ of $X_1$ is integral, and $(Y, \pi\mathcal O_Y)$ is a boundary pair with invertible boundary ideal and $\dim Y \le \dim X$.

Node: SG0V10080A · Lean: none

Lean: in pieces, over any field. Part (1): a variety has a normalization that is the disjoint union of normalizations of its irreducible components, `Singularity.exists_isNormalization_sigmaDesc`; for an integral variety whose boundary contains the singular locus and has empty interior, the normalization is integral, of no larger dimension and regular off the inverse image of the boundary, `Singularity.exists_normalization_model`. Parts (2) and (4), for an integral variety with integrally closed local rings and an ideal with nowhere dense support off which it is regular: the normalized blowup makes the inverse image of the ideal invertible and is again such a variety, of no larger dimension, `Singularity.exists_normalizedBlowup_model`. Part (3) and the isomorphism claims, for any locally Noetherian $X$: $\nu$ is an isomorphism over $X \smallsetminus B$, $\rho$ over $\tilde X \smallsetminus V(\pi)$ and $\nu \circ \rho$ over $X \smallsetminus B$, `Singularity.trivialFrame_isIso`. The projectivity of $\rho$, over every affine open set, is `Singularity.trivialFrame_isLocallyProjective`, from `Singularity.IsNormalizedBlowup.isLocallyProjective`, with the cited result A.2.3, `Singularity.FiniteCompProjOver`, as a hypothesis; $\rho$ is proper, `Singularity.IsNormalizedBlowup.isProper`.

*Proof.* Idea of the proof: normalization and normalized blowup are both isomorphisms where nothing needs to be done, and the hypothesis $\operatorname{Sing} X \subseteq B$ says that nothing needs to be done off $B$. We give the steps.

Step 1. Since $X$ is Noetherian and reduced, it has finitely many irreducible components $X_1', \dots, X_s'$, each integral with its reduced structure, and its normalization is the disjoint union of the normalizations $\tilde X_i'$ of the $X_i'$ [Har, Exercise II.3.8]. Each $\tilde X_i'$ is normal and integral, and $\nu$ is finite by Theorem 6.2.4. A finite morphism is separated and of finite type, so $\tilde X$ is separated and of finite type over $k$.

Step 2. Normalization is local on the base: over an open set $U \subseteq X$ the normalization of $X$ restricts to the normalization of $U$. The open set $U = X \smallsetminus B$ is regular, because $B \supseteq \operatorname{Sing} X$, so its local rings are integrally closed domains, and the normalization of $U$ is $U$ itself. Hence $\nu$ is an isomorphism over $X \smallsetminus B$. Since $V(\pi) = \nu^{-1}(V(\mathcal I_B)) = \nu^{-1}(B)$, this says that $\nu$ maps $\tilde X \smallsetminus V(\pi)$ isomorphically onto $X \smallsetminus B$. In addition $V(\pi)$ is nowhere dense in $\tilde X$: the generic point of each $\tilde X_i'$ maps to the generic point of $X_i'$, which is not in the nowhere dense set $B$.

Step 3. By Proposition 6.1.4 the blowup $\operatorname{Bl}_\pi \tilde X \to \tilde X$ is projective and an isomorphism over $\tilde X \smallsetminus V(\pi)$, and since $V(\pi)$ is nowhere dense its source is reduced, with components mapping birationally onto those of $\tilde X$. Its normalization is finite by Theorem 6.2.4, hence projective, and a composite of projective morphisms with quasi-compact target is projective [EGA2, 5.5.5(ii)]; so $\rho$ is projective. The ideal $\pi\mathcal O_{\operatorname{Bl}_\pi \tilde X}$ is invertible (Theorem 6.1.3), so its pullback $\pi\mathcal O_{X_1}$ is invertible. Over $\tilde X \smallsetminus V(\pi)$ the blowup is an isomorphism onto a normal scheme, and the normalization does nothing there, so $\rho$ is an isomorphism over $\tilde X \smallsetminus V(\pi)$.

Step 4. The preimage of $V(\pi)$ in $X_1$ is $V(\pi\mathcal O_{X_1})$, so by Steps 2 and 3 the composite $\nu \circ \rho$ maps $X_1 \smallsetminus V(\pi\mathcal O_{X_1})$ isomorphically onto $\tilde X \smallsetminus V(\pi)$ and then onto $X \smallsetminus B$, which is regular.

Step 5. The scheme $X_1$ is normal and Noetherian, so its local rings are domains and no point lies on two irreducible components. The irreducible components are therefore pairwise disjoint closed sets, finitely many, hence open, and they are the connected components. Each connected component $Y$ is irreducible and reduced, hence integral, normal, separated and of finite type over $k$. The ideal $\pi\mathcal O_Y$ is invertible, hence nonzero, and $Y \smallsetminus V(\pi\mathcal O_Y)$ is an open subset of the regular scheme of Step 4. So $(Y, \pi\mathcal O_Y)$ is a boundary pair. Finally $Y$ is birational to some $X_i'$, so $\dim Y = \operatorname{trdeg}_k k(Y) = \operatorname{trdeg}_k k(X_i') = \dim X_i' \le \dim X$. $\square$

The invertibility of $\pi\mathcal O_{X_1}$ is the reason for the normalized blowup. A boundary pair $(\tilde X, \pi)$ is already available after Step 2, but on $\tilde X$ the ideal $\pi$ need not be invertible, and the descent of Proposition 8.1.10 multiplies the centre by a power of $\pi$, which changes the blowup unless $\pi$ is invertible after the blowup. On $X_1$ it is invertible from the start.

**Remark 8.2.3 (no gluing and no quasi-projectivity).** The classical proofs of resolution construct local resolutions and must make them agree on overlaps, or they reduce first to quasi-projective schemes, where every projective birational morphism is a blowup (Proposition 6.1.9). The method of this book does neither. The proof of Theorem 8.5.1 constructs one coherent ideal on $X_1$ from data on the compact space $\mathcal L(X_1, \pi\mathcal O_{X_1})$; it never covers $X$ by open sets on which partial resolutions are glued, and it never passes to completions or henselizations of local rings of $X$ whose results would have to be algebraized. The step from $X_1$ back to $X$ is the conductor argument of Section 12.2, which works on any separated scheme of finite type and uses neither Proposition 6.1.9 nor the global part of Proposition 6.2.11. The only global input is the compactness of the link (Theorem 7.4.1). This is a statement about a proof rather than a mathematical assertion, and Remark 12.3.4 makes it precise once the proof is written.

The last result of the section says where the regularity of a blowup is decided. Since $\pi$ cuts out everything that is still to be resolved, only the points of the blowup over $V(\pi)$ matter, and each of them is the centre of a point of the link. So a statement about all points of the link can decide whether a blowup is regular. This is why the link is the right space to work on.

**Lemma 8.2.4 (reduction to the exceptional locus).** Let $(Y, \pi)$ be a boundary pair, $J \subseteq \mathcal O_Y$ a nonzero coherent ideal with $V(J) \subseteq V(\pi)$, and $\sigma \colon W = \operatorname{Bl}_J Y \to Y$. Then:

1. $W$ is integral, and $\sigma$ is projective and an isomorphism over $Y \smallsetminus V(\pi)$;
2. $W$ is regular if and only if it is regular at every point of $\sigma^{-1}(V(\pi)) = V(\pi\mathcal O_W)$;
3. every point $y \in V(\pi\mathcal O_W)$ is the centre on $W$ of a point of $\mathcal L(Y, \pi)$, viewed as a point of $\mathcal L(W, \pi\mathcal O_W)$ by Theorem 7.3.5.

Node: SG0V10080B · Lean: none

Lean: part (2) is `Singularity.IsBlowup.isRegularScheme_iff`, and the form of part (3) with A.1.16, which Lean proves, as a hypothesis, for an invertible inverse image of pi, is `Singularity.DominatingDVR.exists_linkPoint_centre`.

*Proof.* Part 1 is Proposition 6.1.4, since $V(J) \subseteq V(\pi)$ is nowhere dense and $Y \smallsetminus V(\pi) \subseteq Y \smallsetminus V(J)$. For part 2, the open set $W \smallsetminus V(\pi\mathcal O_W)$ is isomorphic to $Y \smallsetminus V(\pi)$, which is regular, so the regularity of $W$ is decided at the points of $V(\pi\mathcal O_W)$.

For part 3, let $y \in V(\pi\mathcal O_W)$ and $R = \mathcal O_{W,y}$, a Noetherian local domain with fraction field $K = k(Y)$. The generic point of $W$ does not lie in $V(\pi\mathcal O_W)$, because $\pi \ne 0$ and $W$ is integral, so $y$ is not the generic point and $\dim R \ge 1$. There is a discrete valuation ring of $K$ that dominates $R$ [EGA2, 7.1.7]; let $v$ be its normalized valuation. The ideal $\pi R$ is nonzero and contained in the maximal ideal of $R$, so $0 < v(\pi R) < \infty$, where $v(\pi R)$ is the minimum of $v$ on a finite set of generators. Put $|f| = e^{-v(f)/v(\pi R)}$ for $f \in K$. This is an absolute value on $K$, trivial on $k$, with $|f| \le 1$ for $f \in R$ and $\{f \in R : |f| < 1\} = \mathfrak m_R$, because the valuation ring dominates $R$. By Proposition 7.1.5 the point $w = (\eta, |\cdot|)$, with $\eta$ the generic point of $W$, lies in $W^\beth$ and has centre $y$. By Proposition 7.1.6, $|\pi\mathcal O_W|_w = e^{-v(\pi R)/v(\pi R)} = e^{-1}$, so $w \in \mathcal L(W, \pi\mathcal O_W)$. The morphism $\sigma$ is a model of $(Y, \pi)$ in the sense of Definition 7.3.1, so Theorem 7.3.5 identifies $w$ with a point of $\mathcal L(Y, \pi)$, whose centre on $W$ is $y$. $\square$

Part 3 is the form in which Chapters 9 and 12 use the link: to show that a blowup is regular, one shows that its local ring at the centre of every point of the link is regular, and the centres of the points of the link cover the exceptional locus. In the reverse direction, a point of the link has exactly one centre on each model, because the models are separated.

**Example 8.2.5 (E2 in characteristic 2).** Let $k$ have characteristic $2$ and $X_0 = \operatorname{Spec} A_0$ with $A_0 = k[x,y,z]/(z^2 - x^3y^3)$, the surface E2 with $(a, b) = (3, 3)$. We compute the trivial frame of the pair $(X_0, \operatorname{Sing} X_0)$.

*The singular locus.* Put $f = z^2 - x^3y^3$. Its partial derivatives are $\partial_x f = -3x^2y^3 = x^2y^3$, $\partial_y f = x^3y^2$ and $\partial_z f = 2z = 0$. At a point of $X_0$ where $xy \ne 0$ the derivative $\partial_x f$ is a unit, so $X_0$ is smooth, hence regular, there. At a point of $V(z, xy)$ the local ring of $\mathbb A^3$ has maximal ideal $\mathfrak n$ containing $z$ and one of $x$, $y$, so $z^2 \in \mathfrak n^2$ and $x^3y^3 \in \mathfrak n^3$; hence $f \in \mathfrak n^2$ and $X_0$ is not regular there. The remaining points of $X_0$ have $xy = 0$, hence $z^2 = 0$, so they lie on $V(z, xy)$. Thus $B = \operatorname{Sing} X_0 = V(z, xy)$, the union of the two lines $\{x = z = 0\}$ and $\{y = z = 0\}$. Its ideal is $\mathcal I_B = (z, xy)A_0$, which is radical since $A_0/(z, xy) = k[x,y]/(xy)$ is reduced.

*The normalization.* Put $w = z/(xy)$ in the fraction field of $A_0$. Then $w^2 = z^2/(x^2y^2) = xy$, so $w$ is integral over $A_0$. Let $\tilde A = k[x,y,w]/(w^2 - xy)$. This ring is normal in every characteristic: it is a hypersurface, hence Cohen-Macaulay, and its singular locus is the vertex, of codimension $2$, so it satisfies Serre's conditions $S_2$ and $R_1$ [Mat86, Theorem 23.8]. As $k[x,y]$-modules, $\tilde A = k[x,y] \oplus k[x,y]\,w$ is free, and $A_0 = k[x,y] \oplus k[x,y]\,z$ embeds into it by $z \mapsto xyw$, with image $k[x,y] \oplus k[x,y]\,xyw$. So $A_0 \subseteq \tilde A$ is a finite extension with the same fraction field, and $\tilde A$ is the normalization of $A_0$.

*The conductor.* An element $a = f + gw$ of $\tilde A$, with $f, g \in k[x,y]$, lies in the conductor $\mathfrak c = \{a : a\tilde A \subseteq A_0\}$ if and only if $a$ and $aw = xyg + fw$ lie in $A_0$, that is, if and only if $xy$ divides $g$ and $f$. So $\mathfrak c = xy\tilde A = xy\,k[x,y] \oplus k[x,y]\,z$, which is also the ideal $(xy, z)A_0$: indeed $(xy, z)A_0 = xy\,k[x,y] + k[x,y]\,z + k[x,y]\,z^2$, and $z^2 = x^3y^3$. Hence $\mathcal I_B = \mathfrak c$.

*The trivial frame.* We get $\pi = \mathcal I_B\tilde A = (xy, xyw)\tilde A = xy\tilde A = w^2\tilde A$. This ideal is principal and generated by a nonzerodivisor, so it is already invertible, its blowup is the identity, and $X_1 = \tilde X_0$. The boundary is $V(w) = V(w, xy)$, the two lines $\{x = w = 0\}$ and $\{y = w = 0\}$ through the vertex, and the boundary pair is $(\tilde X_0, (w^2))$. The map $\nu$ is an isomorphism over $X_0 \smallsetminus B$, as Proposition 8.2.2 says, and it maps each of the two boundary lines of $\tilde X_0$ isomorphically onto one of the two singular lines of $X_0$. The example continues in Section 12.4, where the vertex of the cone is resolved by one more blowup.
