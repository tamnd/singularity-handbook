---
title: Arcs and jets
nodes: [SG0V102402, SG0V102403]
sources: [Gre66, IK03, DL99, EM09, IR15]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Arcs and jets

The arc space of a variety parametrizes its formal curves, and the jet schemes parametrize its curves up to a given order. In characteristic zero they carry much information about resolutions: Nash's question on the families of arcs through the singular locus, motivic integration and the computation of discrepancies all pass through them. This section defines arcs and jets over any field, proves the one result about them that the book needs to illustrate inseparability, the description of the arcs of $z^p = f$, and computes it on the running example E2. It then says which results on arcs hold in characteristic $p$.

### Arcs and jets

Let $k$ be a field and $X$ a scheme of finite type over $k$. For a $k$-algebra $R$, an $R$-valued jet of order $m$ of $X$ is a morphism $\operatorname{Spec} R[t]/(t^{m+1}) \to X$ over $k$, and an $R$-valued arc is a morphism $\operatorname{Spec} R[[t]] \to X$ over $k$. When $X = \operatorname{Spec} k[x_1, \dots, x_n]/(f_1, \dots, f_s)$ is affine, a jet of order $m$ is an $n$-tuple of polynomials $x_i(t) = \sum_{j=0}^m x_i^{(j)}t^j$ with coefficients in $R$ such that $f_l(x(t)) \equiv 0 \bmod t^{m+1}$ for every $l$. Expanding
$$f_l\Big(\sum_{j \ge 0} x^{(j)}t^j\Big) = \sum_{j \ge 0} f_l^{(j)}\big(x^{(0)}, \dots, x^{(j)}\big)\,t^j$$
with polynomials $f_l^{(j)}$ in the variables $x_i^{(0)}, \dots, x_i^{(j)}$ over $k$, the jets of order $m$ are the $R$-points of the affine scheme defined by the $f_l^{(j)}$, $j \le m$, in the affine space with coordinates $x_i^{(j)}$, $1 \le i \le n$, $0 \le j \le m$. The constructions glue over an affine cover of $X$, because a jet has the same underlying space as its closed point.

**Definition 24.4.1 (jet schemes and the arc space).** Let $X$ be a scheme of finite type over a field $k$. For $m \ge 0$ the *jet scheme* $X_m$ is the scheme of finite type over $k$ that represents the functor $R \mapsto \operatorname{Hom}_k(\operatorname{Spec} R[t]/(t^{m+1}), X)$ on $k$-algebras. The truncation maps $X_{m+1} \to X_m$ are affine, and the *arc space* is $X_\infty = \varprojlim_m X_m$. For affine $X$, the $R$-points of $X_\infty$ are the morphisms $\operatorname{Spec} R[[t]] \to X$ over $k$. The image of the closed point $t = 0$ of an arc or a jet is its *centre*, and $\pi_m \colon X_\infty \to X_m$ denotes the truncation.

Node: SG0V102402 · Lean: none

*Example.* For $X = \mathbb A^n_k$ there are no equations, so $X_m$ is the affine space of dimension $n(m + 1)$ and $X_\infty = \operatorname{Spec} k[x_i^{(j)} : 1 \le i \le n, j \ge 0]$, a polynomial ring in countably many variables. For the cusp $X = V(y^2 - x^3) \subseteq \mathbb A^2$, the jets of order $1$ are given by $f^{(0)} = (y^{(0)})^2 - (x^{(0)})^3$ and $f^{(1)} = 2y^{(0)}y^{(1)} - 3(x^{(0)})^2x^{(1)}$. Over the origin both equations vanish, so the fibre of $X_1 \to X$ over the origin is the whole plane of tangent vectors, of dimension $2$, while over a regular point it is a line. *Non-example.* A morphism $\operatorname{Spec} R((t)) \to X$ is not an arc. For $X = \mathbb A^1 \setminus \{0\} = \operatorname{Spec} k[x, x^{-1}]$ the element $t^{-1}$ of $k((t))$ gives such a morphism, and it does not extend over $t = 0$, since $x \mapsto t^{-1}$ does not map $k[x, x^{-1}]$ into $k[[t]]$. Morphisms from $\operatorname{Spec} R((t))$ form the loop space, which is a different object.

### The arcs of $z^p = f$

An arc of a variety of the form $z^p = f$ in characteristic $p$ is determined by its image in the affine space of the variables of $f$, and that image is described by one differential condition.

**Proposition 24.4.2 (arcs on $z^p = f$).** Let $k$ be a perfect field of characteristic $p$, let $f \in k[x_1, \dots, x_m]$, and let $X = V(z^p - f) \subseteq \mathbb A^{m+1}_k$. An arc $x(t) \in k[[t]]^m$ of $\mathbb A^m_k$ lifts to an arc $(x(t), z(t))$ of $X$ if and only if
$$\frac{d}{dt}f(x(t)) = 0,$$
and then the lift $z(t)$ is unique.

Node: SG0V102403 · Lean: `Singularity.General.G11Arcs.arc_lift_iff`

*Proof.* Put $g = f(x(t)) = \sum_{i \ge 0} g_it^i \in k[[t]]$. A lift is a series $z(t) = \sum_j h_jt^j$ with $z(t)^p = g$, so we must show that $g$ is a $p$-th power in $k[[t]]$ if and only if $g' = 0$, and that its $p$-th root is unique. Since $k$ has characteristic $p$, the map $h \mapsto h^p$ is a ring homomorphism of $k[[t]]$, and it is continuous for the $t$-adic topology, so
$$\Big(\sum_j h_jt^j\Big)^p = \sum_j h_j^pt^{pj}. \tag{1}$$
If $g = z(t)^p$, then by (1) the coefficients $g_i$ with $p \nmid i$ vanish, so $g' = \sum_i ig_it^{i-1} = 0$, because each $ig_i$ is zero: either $p \mid i$ and $i = 0$ in $k$, or $g_i = 0$. Conversely, if $g' = 0$, then $ig_i = 0$ for every $i \ge 1$, and for $p \nmid i$ the integer $i$ is a unit in $k$, so $g_i = 0$. Since $k$ is perfect, each $g_{pj}$ has a $p$-th root $g_{pj}^{1/p} \in k$, and by (1) the series $z(t) = \sum_j g_{pj}^{1/p}t^j$ satisfies $z(t)^p = g$. Finally, if $z(t)^p = w(t)^p$, then $(z - w)^p = 0$ and $k[[t]]$ is a domain, so $z = w$. $\square$

The proof shows more over an arbitrary field $k$ of characteristic $p$: a series $g$ is a $p$-th power in $k[[t]]$ if and only if $g' = 0$ and every coefficient $g_{pj}$ lies in $k^p$. Over an imperfect field the derivative condition alone does not suffice: a constant $g = a$ with $a \notin k^p$ has $g' = 0$ and no $p$-th root (Exercise 24.9.8). The proof also gives the jet schemes. By (1), the equations of the arcs of $X$ in the coordinates $x_i^{(j)}$ and $z^{(j)}$ are
$$f^{(i)}(x) = 0 \quad (p \nmid i), \qquad f^{(pj)}(x) = \big(z^{(j)}\big)^p \quad (j \ge 0), \tag{2}$$
where $f(x(t)) = \sum_i f^{(i)}(x)t^i$. So the image of $X_\infty$ in $(\mathbb A^m)_\infty$ lies in the closed subscheme $Z$ cut out by the $f^{(i)}$ with $p \nmid i$, and the fibre over a point of $Z$ consists of the $p$-th roots of the values of the $f^{(pj)}$.

**Worked example 24.4.3 (the arcs of E2).** Let $k$ be perfect of characteristic $p$, $f = xy$ and $X = V(z^p - xy)$, the surface of Worked example 24.3.2. We test three arcs of $\mathbb A^2$ with Proposition 24.4.2.

1. The arc $(t, t^{p-1})$. Here $f(x(t)) = t^p$, whose derivative $pt^{p-1}$ is zero, and the lift is $z(t) = t$.
2. The arc $(t, t)$. Here $f(x(t)) = t^2$, with derivative $2t$. It lifts if and only if $p = 2$, and then $z(t) = t$.
3. The arc $(t + t^2, t)$. Here $f(x(t)) = t^2 + t^3$, with derivative $2t + 3t^2$. This is zero only if $2 = 0$ and $3 = 0$ in $k$, which is impossible, so the arc lifts in no characteristic.

More generally, a monomial arc $(at^\alpha, bt^\beta)$ with $a, b \in k^\times$ and $\alpha, \beta \ge 1$ has $f(x(t)) = abt^{\alpha+\beta}$, and it lifts if and only if $p \mid \alpha + \beta$. These are exactly the pairs $(\alpha, \beta)$ that lie in the lattice $N = \{n \in \mathbb Z^2 : n_1 + n_2 \equiv 0 \bmod p\}$ of Worked example 24.3.2, Step 2: the monomial arcs of the toric surface $X$ through its vertex are the lattice points of its cone, as for every toric variety.

The example shows a phenomenon of characteristic $p$. The projection $X \to \mathbb A^2$, $(x, y, z) \mapsto (x, y)$, is finite and surjective, and for every field $L \supseteq k$ it is injective on $L$-points, since $z^p = xy$ determines $z$. These three properties are stable under base change, and a finite surjective morphism that is injective on points is a homeomorphism, so the projection is a universal homeomorphism. On points, $X$ and $\mathbb A^2$ cannot be told apart. On arcs they can: by Proposition 24.4.2, the map $X_\infty(k) \to (\mathbb A^2)_\infty(k)$ is injective with image $Z(k)$, where $Z$ is cut out by the coefficients $f^{(i)}$ with $p \nmid i$. Since $f^{(1)} = x^{(0)}y^{(1)} + x^{(1)}y^{(0)}$ is a nonzero polynomial, $Z$ is a proper closed subset of the irreducible scheme $(\mathbb A^2)_\infty$, and the arcs of $X$ form a thin subset of the arcs of the plane.

### What is known in characteristic $p$

Some results on arcs hold in every characteristic. Greenberg's theorem [Gre66] says that [for $X$ of finite type over $k$ there are integers $c, N \ge 1$ such that, for $n \ge N$, every jet of order $cn$ agrees with an arc modulo $t^n$; in particular the image $\pi_m(X_\infty)$ of the arc space in each jet scheme is constructible]{.unproved latex-cmd="hbwarn"}. The theorem holds in every characteristic and uses no resolution. An arc $\gamma \colon \operatorname{Spec} K[[t]] \to X$, for an integral $X$ and a field $K \supseteq k$, whose generic point maps to the generic point of $X$ and whose closed point does not, defines the order function $f \mapsto \operatorname{ord}_t f(\gamma)$, a discrete valuation of rank one of the function field of $X$ whose centre is the image of the closed point (Exercise 24.9.9). Such a valuation need not be divisorial: for $X = \mathbb A^2$ and $\gamma = (t, h(t))$ with $h \in k[[t]]$ transcendental over $k(t)$, the residue field of the valuation is contained in that of $k((t))$, which is $k$, so its transcendence degree over $k$ is $0$ and not $1$.

Nash asked whether the irreducible families of arcs through the singular locus of a variety correspond to the essential divisors, the exceptional divisors that appear on every resolution. Nash showed that [the map from families to divisors is injective]{.unproved latex-cmd="hbwarn"}, and Ishii and Kollár showed that [it is bijective for toric singularities and not bijective in general, by an example of dimension $4$]{.unproved latex-cmd="hbwarn"} [IK03]. The question needs resolutions to define its target, so in characteristic $p$ it can be asked only where resolutions are known. Motivic integration [DL99] and much of the theory of discrepancies through jets [EM09] use a resolution of singularities in an essential way, through the change of variables formula along a log resolution, and so they are results of characteristic zero. Ishii and Reguera developed a theory of singularities through jet schemes in every characteristic, with Mather-Jacobian discrepancies and inversion of adjunction, that does not use resolution [IR15].

Arcs see the inseparability of $z^p = f$ directly, where points do not: the projection to the plane is a universal homeomorphism, while its image on arcs is a thin closed subset. No method based on arcs is known to produce a resolution in characteristic $p$, and the book does not use arcs.
