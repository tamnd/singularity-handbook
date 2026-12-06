---
title: "Variants of the statement"
nodes: [SG00000006, SG00000004]
sources: [EGA4, Har, CP19]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Variants of the statement

This section states six variants of $\mathrm{Res}(p, n)$ and the implications between them. Together they form the sub-target G1.2. Proposition 0.2.3 proves the implications that are elementary. Remark 0.2.4 gives two implications that are provable and have no written proof, and Remark 0.2.5 gives the converses, one of which is open. The section proves no case of G0, and it makes no claim beyond these statuses.

### The resolution of one scheme

**Definition 0.2.1 (resolution).** Let $X$ be a reduced noetherian scheme whose regular locus $\operatorname{Reg}(X)$ is open, and put $\operatorname{Sing}(X) = X \setminus \operatorname{Reg}(X)$. A *resolution* of $X$ is a morphism $\pi \colon Y \to X$ with these four properties.

1. $Y$ is regular.
2. $\pi$ is proper.
3. $\pi$ is an isomorphism over $\operatorname{Reg}(X)$.
4. $\pi^{-1}(\operatorname{Reg}(X))$ is dense in $Y$.

Node: SG00000004 · Lean: `Singularity.IsResolution`

Property 4 stops $Y$ from having a component that lies over $\operatorname{Sing}(X)$ only. The regular locus of a reduced noetherian scheme contains each generic point of $X$, because the local ring at a generic point is a reduced local ring of dimension 0, that is a field. So if $\operatorname{Reg}(X)$ is open, it is dense, and a resolution is birational. A scheme of finite type over a field is excellent [EGA4, Scholie 7.8.3], so its regular locus is open. Thus Definition 0.2.1 applies to each variety, and $\mathrm{Res}(p, n)$ (Definition 0.1.1) asks for a resolution in this sense.

### The six variants

**Definition 0.2.2 (the variants of $\mathrm{Res}(p, n)$).** Let $p$ be a prime and let $n \ge 0$. In parts 1 to 5, $X$ is a variety of dimension at most $n$ over a field $k$ of characteristic $p$, and the statement asks the property for each such $X$.

1. $\mathrm{Res}^{\mathrm{bir}}(p, n)$: there are a proper morphism $\pi \colon Y \to X$ with $Y$ regular and a dense open $U \subseteq X$ such that $\pi$ is an isomorphism over $U$ and $\pi^{-1}(U)$ is dense in $Y$.
2. $\mathrm{Res}^{\mathrm{proj}}(p, n)$: $X$ has a resolution $\pi$ that is projective, that is $\pi$ is a closed immersion $Y \to \mathbb{P}^N_X$ followed by the projection, for some $N$.
3. $\mathrm{Res}^{\mathrm{bl}}(p, n)$: $X$ has a resolution $\pi$ that is a composition $Y = X_r \to X_{r-1} \to \dots \to X_0 = X$ of blowups, where the centre of $X_{i+1} \to X_i$ is a regular closed subscheme of $X_i$ that lies over $\operatorname{Sing}(X)$.
4. $\mathrm{Res}^{\mathrm{emb}}(p, n)$: for each closed immersion $X \subseteq W$ into a regular variety $W$ over $k$, there is a proper morphism $\sigma \colon W' \to W$ such that $W'$ is regular, $\sigma$ is an isomorphism over $W \setminus \operatorname{Sing}(X)$, the strict transform $X'$ (the closure of $\sigma^{-1}(\operatorname{Reg}(X))$ in $W'$) is regular, and $\sigma^{-1}(\operatorname{Sing}(X))$ is the support of a divisor with simple normal crossings that has normal crossings with $X'$.
5. $\mathrm{Res}^{\mathrm{log}}(p, n)$: for each closed nowhere dense subset $Z \subseteq X$ there is a proper morphism $\pi \colon Y \to X$ such that $Y$ is regular, $\pi$ is an isomorphism over $\operatorname{Reg}(X) \setminus Z$, the preimage of $\operatorname{Reg}(X) \setminus Z$ is dense in $Y$, and $\pi^{-1}(Z \cup \operatorname{Sing}(X))$ is the support of a divisor with simple normal crossings.
6. $\mathrm{Res}^{\mathrm{qe}}(p, n)$: each reduced quasi-excellent noetherian scheme $X$ of dimension at most $n$ with $p = 0$ in $\mathcal{O}_X$ has a resolution.

For each variant $v$, $\mathrm{G0}^v$ is the statement "$\mathrm{Res}^v(p, n)$ for every prime $p$ and every $n \ge 0$".

In part 6 the regular locus is open, because a quasi-excellent noetherian scheme has this property by definition. Part 6 is the form of the theorem of Cossart and Piltant in dimension 3 [CP19]. A seventh variant, functorial resolution $\mathrm{G0}^{\mathrm{fun}}$ for all morphisms, is not a target. Remark 0.2.5 gives the reason.

### The implications that are elementary

**Proposition 0.2.3 (the elementary implications).** Let $p$ be a prime and let $n \ge 0$.

1. $\mathrm{Res}(p, n)$ implies $\mathrm{Res}^{\mathrm{bir}}(p, n)$.
2. Each of $\mathrm{Res}^{\mathrm{proj}}(p, n)$, $\mathrm{Res}^{\mathrm{bl}}(p, n)$ and $\mathrm{Res}^{\mathrm{log}}(p, n)$ implies $\mathrm{Res}(p, n)$.
3. $\mathrm{Res}^{\mathrm{qe}}(p, n)$ implies $\mathrm{Res}(p, n)$.
4. Assume $\mathrm{Res}^{\mathrm{emb}}(p, n)$. Then each quasi-projective variety of dimension at most $n$ over a field of characteristic $p$ has a resolution.

Status: proved here. Each part is elementary.

Lean: this statement is not in Lean. The sub-target G1.2 plans the variants and these implications in Lean. The projective variants wait for G1.5, because the version of Mathlib that the project uses has no projective space over a base scheme and no blowup of a scheme along an ideal sheaf.

*Proof.* Part 1. Let $\pi$ be a resolution of $X$ and put $U = \operatorname{Reg}(X)$. The set $U$ is open and dense (after Definition 0.2.1), $\pi$ is an isomorphism over $U$, and $\pi^{-1}(U)$ is dense in $Y$.

Part 2. In parts 2 and 3 of Definition 0.2.2 the morphism $\pi$ is a resolution by definition. For $\mathrm{Res}^{\mathrm{log}}(p, n)$ take $Z = \emptyset$. Then $\pi$ is proper, $Y$ is regular, $\pi$ is an isomorphism over $\operatorname{Reg}(X)$, and $\pi^{-1}(\operatorname{Reg}(X))$ is dense in $Y$. So $\pi$ is a resolution, and we forget the condition on the divisor.

Part 3. Let $X$ be a variety of dimension at most $n$ over a field $k$ of characteristic $p$. Then $X$ is reduced, it is noetherian because it is of finite type over $k$, and $p = 0$ in $\mathcal{O}_X$. It is excellent [EGA4, Scholie 7.8.3], so it is quasi-excellent. So $\mathrm{Res}^{\mathrm{qe}}(p, n)$ gives a resolution of $X$ in the sense of Definition 0.2.1.

Part 4. Let $X$ be quasi-projective over $k$. Then $X$ is a closed subscheme of an open subset $W$ of some $\mathbb{P}^N_k$, and $W$ is a regular variety. Let $\sigma \colon W' \to W$ be as in part 4 of Definition 0.2.2, and let $X'$ be the strict transform. The morphism $X' \to X$ is proper, because $X'$ is closed in $W'$ and $\sigma$ is proper. The scheme $X'$ is regular by hypothesis. The morphism $\sigma$ is an isomorphism over $W \setminus \operatorname{Sing}(X)$, so $X' \cap \sigma^{-1}(W \setminus \operatorname{Sing}(X)) = \sigma^{-1}(\operatorname{Reg}(X))$ maps isomorphically onto $\operatorname{Reg}(X)$. This set is dense in $X'$ by the definition of $X'$. So $X' \to X$ is a resolution. $\square$

### Implications that need more input

**Remark 0.2.4 (two implications with the status provable).** These implications are on the list of G1.2 with the status provable. No proof is written in this volume.

1. $\mathrm{G0}^{\mathrm{bl}}$ implies $\mathrm{G0}^{\mathrm{proj}}$. Over a quasi-projective base, a blowup along a coherent ideal is projective, and a composition of projective morphisms is projective [Har, Sections II.4 and II.7]. The work is the case of a variety $X$ that is not quasi-projective, for the definition of projective in Definition 0.2.2.
2. $\mathrm{G0}^{\mathrm{emb}}$ implies $\mathrm{G0}$. Proposition 0.2.3, part 4, covers the quasi-projective varieties. A variety of dimension 3 or more need not be quasi-projective. For such a variety there are two ways: Chow's lemma gives a projective birational morphism $\tilde X \to X$ with $\tilde X$ quasi-projective, and the composition of a resolution of $\tilde X$ with $\tilde X \to X$ must then be corrected over $\operatorname{Reg}(X)$; or the embedded resolutions of an affine open cover must be glued, which needs that they agree on the overlaps.

**Remark 0.2.5 (the converses, and functoriality).**

1. $\mathrm{G0}$ implies $\mathrm{G0}^{\mathrm{qe}}$: this is the sub-target G7.5.1, and it is open. A quasi-excellent scheme, for example the spectrum of a complete local ring, need not be of finite type over a field, so a resolution of varieties does not apply to it directly.
2. $\mathrm{G0}$ implies $\mathrm{G0}^{\mathrm{proj}}$: Chow's lemma gives a projective cover, and its resolution uses $\mathrm{Res}$ again in the same dimension. The project has no written argument, and this implication is not on the list of G1.2.
3. We do not know whether $\mathrm{G0}^{\mathrm{bir}}$ implies $\mathrm{G0}$. We make no claim.
4. Functorial resolution for all morphisms is not a target. The research notes of the project record that no resolution functor commutes with purely inseparable base change. No outside reader has checked this. Example 0.2.8 shows the phenomenon in the simplest case. Resolution that is functorial for smooth morphisms stays possible.

### Worked examples

**Example 0.2.6 (the birational form is weaker for one morphism).** Let $k$ be a field, let $X = \mathbb{A}^2_k$, and let $\pi \colon Y \to X$ be the blowup of the origin. Then $Y$ is regular, $\pi$ is proper, $\pi$ is an isomorphism over the dense open set $U = X \setminus \{0\}$, and $\pi^{-1}(U)$ is dense in $Y$. So $\pi$ has the property of part 1 of Definition 0.2.2. But $\operatorname{Reg}(X) = X$, and $\pi$ is not an isomorphism over $X$. So $\pi$ is not a resolution. The identity of $X$ is a resolution. The centre of $\pi$ does not lie over $\operatorname{Sing}(X) = \emptyset$, so $\pi$ is also excluded by part 3 of Definition 0.2.2.

**Example 0.2.7 (one blowup of the cusp).** Let $k$ be a field and let $X = V(y^2 - x^3) \subseteq W = \mathbb{A}^2_k$. In each characteristic $\operatorname{Sing}(X)$ is the origin: if $p \ne 2, 3$ the two partial derivatives $-3x^2$ and $2y$ vanish only at the origin; if $p = 2$ the derivative $x^2$ vanishes only on $x = 0$, and $y^2 = 0$ there; if $p = 3$ the derivative $2y$ vanishes only on $y = 0$, and $x^3 = 0$ there. Let $\sigma \colon W' \to W$ be the blowup of the origin. In the chart $y = x y_1$ the total transform is $x^2(y_1^2 - x)$, the exceptional divisor is $E = \{x = 0\}$, and the strict transform is $X' = \{x = y_1^2\}$, which is regular. In the chart $x = x_1 y$ the total transform is $y^2(1 - x_1^3 y)$, and $X'$ does not meet $E = \{y = 0\}$. So $X' \to X$ is a resolution, and it is a single blowup in a regular centre over $\operatorname{Sing}(X)$, as in part 3 of Definition 0.2.2. It is not an embedded resolution: on $X'$ the function $x$ is $y_1^2$, so $X'$ meets $E$ with multiplicity 2 at the origin of the chart, and $X'$ does not have normal crossings with $E$.

**Example 0.2.8 (a regular curve that becomes singular).** Let $k = \mathbb{F}_p(t)$ and $X = V(f) \subseteq \mathbb{A}^2_k$ with $f = y^p - x^{p+1} - t$. Over $\bar k$ the partial derivatives are $\partial f / \partial x = -x^p$ and $\partial f / \partial y = 0$, so the only possible singular point is the closed point $P$ with maximal ideal $\mathfrak{m} = (x, y^p - t)$ of $k[x, y]$. In the local ring $\mathcal{O}_{X, P}$ we have $y^p - t = x^{p+1}$, so the maximal ideal of $\mathcal{O}_{X, P}$ is generated by $x$. The ring $\mathcal{O}_{X, P}$ has dimension 1, so it is regular, and $X$ is regular. So the identity of $X$ is a resolution of $X$. Let $k' = k(s)$ with $s^p = t$. Over $k'$ we have $f = (y - s)^p - x^{p+1}$, which has order $p \ge 2$ at the point $(0, s)$. So $X_{k'}$ is singular, and the base change of the identity is not a resolution of $X_{k'}$. A rule that picks the identity for regular schemes does not commute with the base change $k \to k'$. The curve is the test singularity TB15 of Appendix B.

### Exercises

1. Write out part 2 of Proposition 0.2.3 for $\mathrm{Res}^{\mathrm{log}}(p, n)$, and show that the condition "$\pi^{-1}(\operatorname{Reg}(X) \setminus Z)$ is dense" cannot be dropped: give a proper morphism from a regular scheme to $\mathbb{A}^1_k$ that is an isomorphism over $\mathbb{A}^1_k$ minus a point and has a component over that point. Hint: take a disjoint union.
2. Let $A$ be a noetherian ring and let $B$ be a finite $A$-algebra. Show that $\operatorname{Spec} B \to \operatorname{Spec} A$ is projective in the sense of part 2 of Definition 0.2.2. Conclude that the normalization of a reduced affine curve over a field is a resolution that is projective. Hint: generators $b_1, \dots, b_N$ of $B$ as an $A$-module give an immersion into $\mathbb{P}^N_A$, and a proper immersion is a closed immersion. A normal noetherian ring of dimension 1 is regular.
3. Do the computation of Example 0.2.8 for $p = 2$ by hand: $f = y^2 - x^3 - t$ over $\mathbb{F}_2(t)$. Show that the closed point $(x, y^2 - t)$ is a regular point of $X$, and that after the base change to $\mathbb{F}_2(t^{1/2})$ the curve has a cusp.

### Status

- Definition 0.2.1 is the definition of a resolution in Lean, `Singularity.IsResolution`.
- The variants are definitions. None of them is in Lean yet.
- Proposition 0.2.3 is proved here, and it is not in Lean.
- The two implications of Remark 0.2.4 are provable. No proof is written.
- $\mathrm{G0} \Rightarrow \mathrm{G0}^{\mathrm{qe}}$ is open (G7.5.1). $\mathrm{G0}^{\mathrm{fun}}$ is not a target.

### Notes and references

- [EGA4] A. Grothendieck, Éléments de géométrie algébrique IV, Publ. Math. IHÉS (1964 to 1967). Used: Scholie 7.8.3, a scheme of finite type over a field is excellent.
- [Har] R. Hartshorne, Algebraic Geometry, Springer (1977). Used: Sections II.4 and II.7, projective morphisms and blowups.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019). Cited for the form $\mathrm{Res}^{\mathrm{qe}}$ in dimension 3.
