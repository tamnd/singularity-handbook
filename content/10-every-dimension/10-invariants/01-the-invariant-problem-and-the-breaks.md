---
title: "The invariant problem and the four breaks"
nodes: []
sources: [CJS20, CP08, CP09, Hau03, HSch12, Nar83, Moh87, Hau08, Hau10, HP19a, HP19b, TemD1, BenV13, AQS24, AT26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The invariant problem and the four breaks

This section states target G10 and explains why the proof in characteristic $0$ does not carry over to characteristic $p$. Project note 03 (Section 1.3) names four breaks, B1 to B4. For each break we give the mechanism, an example with the exact reference, and the Lean name when the example is in Lean. Section 10.2 proves the general bound on break B2. Sections 10.3 and 10.4 treat the log-Jacobian ideal, which answers breaks B2 and B3 at point centres, and Section 10.5 states the open targets. Sections 10.3 and 10.4 develop the log-Jacobian ideal, an invariant that does not see the choices of break B3 and that controls break B2 when $q = p$. Section 10.5 states the open targets. Each claim has one of three marks: proved (here or in a cited place), cited (with the place in the source), or open.

### Target G10

Let $k$ be a perfect field of characteristic $p > 0$. Let $Z$ be a regular variety over $k$ of dimension $n$, and let $X \subset Z$ be a reduced hypersurface. The history of a resolution is a composite $\pi \colon W \to Z$ of blowups, with the strict transform $X'$ of $X$ on $W$ and a boundary divisor $B'$ on $W$. A closed subscheme of $W$ is a *permissible centre* if it is regular and has normal crossings with $B'$.

**Definition 10.1.1 (resolving invariant).** A *resolving invariant* for $X$ is a rule $\iota$ that gives, for each history $(\pi, X', B')$, a function from the points of $W$ to a well-ordered set $\Lambda$, with three properties. The function is upper semicontinuous. Its maximal locus is a permissible centre. If $m$ is the maximal value and $b$ is the blowup of the maximal locus, then the function of the history $(\pi \circ b, X'', B'')$ takes values smaller than $m$ at all points.

Status: a definition. Lean: `Singularity.General.G10Invariants.IsResolutionInvariant` (on main, not yet in a release).

Since $\Lambda$ is well ordered, the maximal value can drop only finitely many times. So the blowups of the maximal loci stop after finitely many steps. If the values are chosen so that the smallest value marks the points where $X'$ is regular and has normal crossings with $B'$, then the last step is an embedded resolution of $X$.

**Problem 10.1.2 (G10, resolution by an invariant).** For each prime $p$ and each $n \ge 1$, each reduced hypersurface in a regular variety of dimension at most $n$ over a perfect field of characteristic $p$ has a resolving invariant.

Status: open. For $n \le 2$ it is known, with a canonical invariant, by Cossart, Jannsen and Saito [CJS20]. For $n = 3$ it is known in the form of Cossart and Piltant [CP08, CP09], where the blowups are not all permissible in the sense above. Lean: `Singularity.General.G10`, `Singularity.General.G10Invariants.InvariantResolutionInDim` (on main, not yet in a release).

The Lean statement leaves out one feature of the target. The target asks for an invariant of germs: its value at a point depends only on the germ and on the history at the point. `InvariantResolutionInDim` does not encode this locality, and it allows a separate invariant for each $X$. The docstring of `Singularity.General.G10` says this.

### The template of characteristic 0

In characteristic $0$ the invariant has five parts. We follow the account of Hauser [Hau03] and the game of Hauser and Schicho [HSch12], which isolates the combinatorial frame.

1. The order of the ideal at the point. It is the first entry of the invariant.
2. A hypersurface of maximal contact. It is a regular hypersurface that contains the points of maximal order near the point, and its strict transforms keep this property under permissible blowups.
3. The coefficient ideal. It is an ideal on the hypersurface of maximal contact, and its resolution makes the order drop.
4. The boundary. A factor splits off the monomial part along the exceptional divisors, and a counter keeps track of the old components.
5. Induction on the dimension. The coefficient ideal lives in dimension $n - 1$, and the invariant in dimension $n - 1$ gives the next entries.

Status: cited, [Hau03] for the proof and [HSch12] for the game. In characteristic $p$ each part fails or loses a property. Note 03 groups the failures into four breaks.

### Break B1: no maximal contact

Let $f = z^q + g(x)$ with $q = p^e$ and $e \ge 1$. In characteristic $0$ the derivative $\partial_z^{q-1} f = q!\, z$ has order $1$, and $z = 0$ is a hypersurface of maximal contact. In characteristic $p$ this fails. We write $D_z^{(i)}$ for the Hasse derivatives in $z$, defined by $h(z + s) = \sum_{i \ge 0} D_z^{(i)}(h)\, s^i$.

**Lemma 10.1.3.** For $0 < i < q$, $D_z^{(i)}(z^q) = 0$ and $D_z^{(i)}(f) = 0$. Also $D_z^{(q)}(f) = 1$.

Status: proved here.

Lean: not in Lean.

*Proof.* In characteristic $p$, $(z + s)^q = z^q + s^q$. So the coefficient of $s^i$ is $0$ for $0 < i < q$, and it is $1$ for $i = q$. The function $g$ does not depend on $z$. $\square$

So the derivatives of $f$ in $z$ give either $0$ or a unit, and no derivative of $f$ in any direction gives a hypersurface of order $1$ that contains the points of order $q$. Narasimhan showed that no regular hypersurface can contain these points in general.

**Example 10.1.4 (Narasimhan).** Let $k$ be a field of characteristic $2$, and let
$$X = V(x^2 + y z^3 + z w^3 + y^7 w) \subset \mathbb{A}^4_k.$$
The curve $\gamma(t) = (t^{32}, t^7, t^{19}, t^{15})$ in the coordinates $(x, y, z, w)$ lies in the locus of the points of multiplicity $2$ of $X$. The local ring of $\gamma$ at the origin has embedding dimension $4$. So no regular hypersurface of $\mathbb{A}^4_k$ contains the locus of multiplicity $2$ of $X$ near the origin.

Status: the example is [Nar83]; the computation below is proved here. Node: SG00000018 · Lean: `Singularity.Examples.narasimhan` (Release 0.10.32), as in Volume 6, Example 2.3.5. The computation below is not in Lean.

*Proof.* Put $f = x^2 + g$ with $g = y z^3 + z w^3 + y^7 w$. At a point $a$ of $\mathbb{A}^4_k$, the expansion of $f$ at $a$ contains $x^2$, so the multiplicity of $X$ at $a \in X$ is at most $2$. It is $2$ if and only if $f$ and its partial derivatives vanish at $a$. The partial derivatives are $\partial_x f = 2x = 0$, $\partial_y f = z^3 + y^6 w$, $\partial_z f = y z^2 + w^3$ and $\partial_w f = z w^2 + y^7$, since $3 = 7 = 1$ in $k$. Along $\gamma$, the three monomials of $g$ become $t^{7 + 57}$, $t^{19 + 45}$ and $t^{49 + 15}$, all equal to $t^{64}$. So $f(\gamma) = t^{64} + 3 t^{64} = 0$. The three derivatives become $t^{57} + t^{57}$, $t^{45} + t^{45}$ and $t^{49} + t^{49}$, so they vanish. Thus $\gamma$ lies in the locus of multiplicity $2$. The completed local ring of $\gamma$ at the origin is $k[[t^7, t^{15}, t^{19}, t^{32}]]$, the ring of the semigroup $S = \langle 7, 15, 19, 32 \rangle$. None of the four generators lies in the semigroup generated by the other three (Exercise 2), so none is a sum of two nonzero elements of $S$. The elements of $\mathfrak{m}^2$ are the series with exponents in $(S \setminus 0) + (S \setminus 0)$, so the four generators are linearly independent in $\mathfrak{m}/\mathfrak{m}^2$, and the embedding dimension is $4$. A curve in a regular hypersurface of $\mathbb{A}^4_k$ has embedding dimension at most $3$ at each point. $\square$

### Break B2: the residual order can increase

In characteristic $0$, at a point where the order stays the same after a permissible blowup, the order of the coefficient ideal does not increase. In characteristic $p$ the natural replacement is the residual order $d$ of $f = z^q + g$ with $g$ clean: the order of $g$ after the monomial factor along the boundary is removed (Definition 10.2.1). It can increase.

**Example 10.1.5 (an increase).** Let $p = 2$, $q = 4$, $f = z^4 + x^2 y^2 w^3 (w (x + y)^4 + x^{13})$ and $E = V(xyw)$. The residual order is $d = 5$. Take the point blowup in the $x$-chart with the translation $y \mapsto y + 1$. Then $\pi(F) = x^4 F'$, and cleaning removes the fourth power $x^8 w^4 y^4$ from $F'$. The new divisor is $E' = V(xw)$, the residual order is $d' = 7$, and the order of $f'$ is still $4$.

Status: cited, [HP19a, Section 3]; the computation is Volume 7, Example 1.4.2. Node: SG00000016 · Lean: `Singularity.Examples.kangaroo`, `Singularity.Examples.kangaroo_increase` (Release 0.10.32).

Theorem 10.2.2 (Moh) bounds the increase at one point blowup by $p^{e-1}$. In Example 10.1.5 the bound is attained: $7 = 5 + 2$. Hauser calls a point where the residual order increases a *kangaroo point* [Hau08]. For $q = p$, Corollary 10.3.13 shows that an increase at a point blowup is a switch of the type from $0$ to $1$. An increase at one blowup does not prevent a resolution. A sequence of increases can.

**Example 10.1.6 (the cycle of Hauser and Perlega).** Let $K$ be an algebraically closed field of characteristic $p$. There is an equation $f = z^{p^3} + F(x_1, \dots, x_n)$ and an infinite sequence of point blowups such that the order of the strict transforms stays $p^3$ and the residual orders tend to infinity. One can take $n = 5$ for $p = 2$ and $n = 4$ for $p \ge 3$. For $p = 2$, one cycle starts from $F_0 = x^4 y^4 w^6 (w^2 + x^3 u^{10})$ with the divisor $xyuw = 0$. It has seven steps and $20$ point blowups, the residual orders are $2, 6, 5, 5, 5, 5, 4, 4$, and the last equation has the starting shape with the residual order $4$ in place of $2$.

Status: the theorem is cited, [HP19a, Section 4]; it is Volume 7, Theorem 1.4.3. The cycle for $p = 2$ is Volume 7, Example 1.4.5. Node: SG00000017, SG00000039 · Lean: `Singularity.Examples.hauserPerlegaCycle`, `Singularity.Examples.cycleF7_shape` (Release 0.10.32), for the one cycle with $Q = 0$ and $A = 1$. The theorem has no Lean proof.

The cycle disproves the stability theorem of Moh for $e \ge 3$. For $e = 1$ the stability theorem holds [HP19a, Section 3]. The cycle uses point blowups at points where a larger centre is permissible, so it does not show that a resolution with other centres fails (Volume 7, Remark 1.4.4). It shows that the residual order alone cannot drive an induction.

### Break B3: cleaning depends on the coordinates

The change $z \mapsto z + h$ replaces $g$ by $g + h^q$. So only the class of $g$ modulo $q$-th powers matters, and the residual order is computed on the clean representative: we remove the monomials whose exponents are all divisible by $q$. Over a perfect field their sum is a $q$-th power. The clean representative depends on the coordinates $x$. After a blowup, the coordinates at a new point are new, and cleaning must be done again. At a translated point this can remove the terms of the lowest degree. In Example 10.1.5 it removes $x^8 w^4 y^4$, and in Example 10.3.14 it removes $x^2 y''^2$.

Status: proved by the examples cited. The residual order of Hauser is the maximum over the coordinates that keep the boundary, and computing it needs a preparation of the coordinates [Hau10]. Corollary 10.3.6 shows that all the values in different coordinates lie in $\{\rho, \rho + 1\}$ for an invariant $\rho$ when $q = p$. Exercise 5 shows that without a boundary the order of the clean representative does not depend on the coordinates. So break B3 comes from the boundary.

### Break B4: the invariants do not glue

The last break concerns the global step: the local invariants must be upper semicontinuous, and the centres must glue. Four results from the literature show what fails.

1. The multiorder of $x^2 + y^2 z$ in characteristic $2$ is $(2, 3, 3)$ at the closed point and $(2, 2)$ at the generic point of the singular line [TemD1, Section 1.2.2].
2. The elimination order of Villamayor is not upper semicontinuous in characteristic $p$ [BenV13] (the paper arXiv 1004.1803 of Benito and Villamayor).
3. Weighted blowups with a weight $w_i$ divisible by $p$ give stacks that are not Deligne-Mumford [AQS24].
4. The pinch point has no weighted resolution that keeps the normal crossings locus [AT26, Theorem 1.4.1].

Status: cited, at the places given. We do not reproduce the proofs.

### How the breaks are linked

The four breaks depend on each other. B1 forces B3: with no hypersurface of maximal contact, the only hypersurface at hand is $z = 0$, and $z$ is defined only up to $z \mapsto z + h$, so $g$ is defined only modulo $q$-th powers, and its residual order needs cleaning in chosen coordinates. B3 lets B2 happen: at a translated point, cleaning in the new coordinates removes the terms of the lowest degree, and the residual order goes up (Example 10.1.5). B2 stops the induction on the dimension, because the secondary invariant can increase without bound (Example 10.1.6). B4 stops the gluing, because the candidate invariants are not upper semicontinuous or their centres are not regular.

Status: an explanation of the structure, from project note 03, Section 1.3. Each link uses only the results stated above.

### Exercises

1. Let $q = p^e$ and let $a, i$ be integers with $q \mid a$ and $q \nmid i$. Show that $\binom{a}{i} = 0$ in $\mathbb{F}_p$. Deduce Lemma 10.1.3 for the monomial $z^a$.
2. Show that none of $7, 15, 19, 32$ is a sum of elements of the other three, with repetitions allowed.
3. In Example 10.1.4, show that the set of points of multiplicity $2$ of $X$ is the set of common zeros of $f$, $\partial_y f$, $\partial_z f$ and $\partial_w f$, and that it contains the image of $\gamma$.
4. Let $k = \mathbb{F}_p(a)$ with $a$ transcendental over $\mathbb{F}_p$. Show that $a x^p \in k[x]$ is not a $p$-th power in $k[[x]]$. Explain why the definition of the clean representative needs $k$ perfect, while the clean part (the sum of the monomials outside $k[x^q]$) makes sense over every field.
5. Let $k$ be perfect, $E = \emptyset$ and $g \in k[[x_1, \dots, x_n]]$. Let $g_c$ be the clean representative of $g$ in the coordinates $x$ and $g_c'$ the clean representative in other coordinates $x'$. Show that $\operatorname{ord} g_c = \operatorname{ord} g_c'$. (Hint: $\operatorname{in}(g_c)$ is not a $q$-th power, and this does not depend on the coordinates; compare the initial forms of $g_c$ and of $g_c' = g_c - h^q$.)
6. In Example 10.1.5, check that the bound $d + p^{e-1}$ of Theorem 10.2.2 is attained, and that the bound $\lfloor d/p^r \rfloor p^r + p^r$ of the proof of Moh fails (Volume 7, Example 1.4.2).

### Status

- Target G10 (Problem 10.1.2): open for $n \ge 3$ in the form with permissible centres; known for $n \le 2$ [CJS20].
- Lemma 10.1.3 and the computation of Example 10.1.4: proved here.
- Examples 10.1.5 and 10.1.6: cited [HP19a]; the computations are in Volume 7 and in Lean (Release 0.10.32), except the general theorem of Example 10.1.6.
- Break B4: cited.

### Notes and references

The four breaks and their links are from project note 03, Section 1.3. Narasimhan's example is [Nar83]. Moh's bound is [Moh87], and the counterexample to his stability theorem is [HP19a]. Hauser introduced kangaroo points in [Hau08] and surveys the problem in [Hau10]. Hauser and Perlega characterize the increase of the residual order in [HP19b]. The characteristic $0$ proof is surveyed in [Hau03], and its frame is the game of [HSch12]. The results on gluing are [TemD1], [BenV13], [AQS24] and [AT26].
