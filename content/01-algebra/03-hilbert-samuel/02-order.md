---
title: The order of an element
nodes: [SG0000002E, SG0000002F]
sources: [AM69, Stacks, Mathlib]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The order of an element

In this section $R$ is a commutative ring and $I$ is an ideal of $R$. The order of an element measures how deep the element is in the filtration $R = I^0 \supseteq I \supseteq I^2 \supseteq \dots$. For a local ring and its maximal ideal it is the classical order of vanishing at the closed point.

*Why the order.* The order is the simplest measure of a singularity. A point of a hypersurface $f = 0$ is regular if and only if $f$ has order $1$ there (Proposition 1.2.10). For a hypersurface the order is also the multiplicity (Proposition 3.3.15). The classical proof of resolution in characteristic 0 chooses the points where the order is largest and blows them up, until the maximal order goes down (Volume 2, Chapters 2 and 3). Volume 6, Chapter 1 studies how the order behaves in characteristic $p$, and Volume 7, Section 1.1 refines it to the residual order. This section gives the definition and the first laws.

### The definition

**Definition 3.2.1.** The *order* of an element $f \in R$ with respect to $I$ is
$$\operatorname{ord}_I(f) = \sup \{ n \in \mathbb{N} : f \in I^n \} \in \mathbb{N} \cup \{\infty\}.$$
The set is not empty, because $f \in I^0 = R$.

Node: SG0000002E · Lean: `Singularity.Algebra.order`

**Lemma 3.2.2.** Let $f \in R$ and $n \in \mathbb{N}$. Then $n \le \operatorname{ord}_I(f)$ if and only if $f \in I^n$.

Lean: `Singularity.Algebra.le_order_iff`

*Proof.* If $f \in I^n$, then $n$ is in the set of Definition 3.2.1, so $n \le \operatorname{ord}_I(f)$. Conversely, assume that $n \le \operatorname{ord}_I(f)$. If $n = 0$, then $f \in I^0 = R$. If $n \ge 1$, then $n - 1 < \operatorname{ord}_I(f)$, so by the definition of the supremum there is an $m$ with $f \in I^m$ and $n - 1 < m$. Thus $m \ge n$, and $f \in I^m \subseteq I^n$. $\square$

Thus the set of Definition 3.2.1 is the set of all $n \le \operatorname{ord}_I(f)$. If $\operatorname{ord}_I(f) = d$ is finite, then $f \in I^d$ and $f \notin I^{d+1}$. If $\operatorname{ord}_I(f) = \infty$, then $f$ is in each power of $I$.

### The laws of the order

**Proposition 3.2.3.** Let $f, g \in R$. Then:

1. $\operatorname{ord}_I(0) = \infty$.
2. $\operatorname{ord}_I(-f) = \operatorname{ord}_I(f)$.
3. $\operatorname{ord}_I(f + g) \ge \min(\operatorname{ord}_I(f), \operatorname{ord}_I(g))$.
4. $\operatorname{ord}_I(fg) \ge \operatorname{ord}_I(f) + \operatorname{ord}_I(g)$.
5. If $I \ne R$, then $\operatorname{ord}_I(1) = 0$.
6. If $I \subseteq J$, then $\operatorname{ord}_I(f) \le \operatorname{ord}_J(f)$.

Lean: `Singularity.Algebra.order_zero`, `Singularity.Algebra.order_neg`, `Singularity.Algebra.order_add`, `Singularity.Algebra.order_mul`, `Singularity.Algebra.order_one`, `Singularity.Algebra.order_mono`

*Proof.* Each statement follows from Lemma 3.2.2. For 1, $0$ is in each ideal $I^n$. For 2, $I^n$ is closed under negation, so $f \in I^n$ if and only if $-f \in I^n$. For 3, let $n \le \min(\operatorname{ord}_I(f), \operatorname{ord}_I(g))$. Then $f, g \in I^n$, so $f + g \in I^n$ and $n \le \operatorname{ord}_I(f+g)$. Since this is true for each such $n$, statement 3 follows.

For 4, if $\operatorname{ord}_I(f) = \infty$, then $f$ is in each $I^n$, so $fg$ is in each $I^n$, and $\operatorname{ord}_I(fg) = \infty$. The case $\operatorname{ord}_I(g) = \infty$ is the same. If $a = \operatorname{ord}_I(f)$ and $b = \operatorname{ord}_I(g)$ are finite, then $f \in I^a$ and $g \in I^b$, so $fg \in I^a I^b = I^{a+b}$ and $a + b \le \operatorname{ord}_I(fg)$.

For 5, if $1 \le \operatorname{ord}_I(1)$, then $1 \in I$, so $I = R$. For 6, $I^n \subseteq J^n$ for each $n$. $\square$

Statement 4 is an inequality. Let $R = k[x, y]/(xy)$ and $I = (x, y)$. Then $\operatorname{ord}_I(x) = \operatorname{ord}_I(y) = 1$ and $xy = 0$, so $\operatorname{ord}_I(xy) = \infty$. When $(R, \mathfrak{m})$ is a regular local ring, the ring $\bigoplus_n \mathfrak{m}^n / \mathfrak{m}^{n+1}$ is a polynomial ring over the residue field [AM69, Theorem 11.22] and [Stacks, Tag 00NO]. This is Proposition 1.10.1, with the Lean proof `Singularity.Algebra.coeff_mem_maximalIdeal_of_aeval_mem_pow`. Thus it is a domain, and statement 4 is an equality for $I = \mathfrak{m}$: if $f$ and $g$ have the finite orders $a$ and $b$, then their classes in $\mathfrak{m}^a/\mathfrak{m}^{a+1}$ and $\mathfrak{m}^b/\mathfrak{m}^{b+1}$ are not $0$, so their product in $\mathfrak{m}^{a+b}/\mathfrak{m}^{a+b+1}$ is not $0$. The Lean proof of this equality is `Singularity.Algebra.mul_notMem_maximalIdeal_pow_succ`.

**Theorem 3.2.4.** Let $(R, \mathfrak{m})$ be a Noetherian local ring and let $I \ne R$ be an ideal. Then $\operatorname{ord}_I(f) = \infty$ if and only if $f = 0$.

Node: SG0000002F · Lean: `Singularity.Algebra.order_eq_top_iff`

*Proof.* By Proposition 3.2.3, $\operatorname{ord}_I(0) = \infty$. Conversely, if $\operatorname{ord}_I(f) = \infty$, then by Lemma 3.2.2 the element $f$ is in $\bigcap_n I^n$. Since $I \subseteq \mathfrak{m}$, this intersection is in $\bigcap_n \mathfrak{m}^n$, and $\bigcap_n \mathfrak{m}^n = 0$ by the intersection theorem of Krull (Corollary 4.1.8). See also [AM69, Theorem 10.17] and [Stacks, Tag 00IP], which gives $\bigcap_n I^n = 0$ directly for each proper ideal $I$ of a Noetherian local ring. $\square$

The theorem is false without the hypothesis that $R$ is Noetherian. Let $R$ be the ring of germs at $0$ of smooth functions $\mathbb{R} \to \mathbb{R}$, with the maximal ideal $\mathfrak{m}$ of the germs that vanish at $0$. The germ of $e^{-1/x^2}$ (extended by $0$ at $0$) is not $0$, but it is in each $\mathfrak{m}^n$.

**Proposition 3.2.5.** Let $(R, \mathfrak{m})$ be a local ring and let $f \in R$. Then $\operatorname{ord}_\mathfrak{m}(f) = 0$ if and only if $f$ is a unit.

Lean: `Singularity.Algebra.order_eq_zero_iff`

*Proof.* By Lemma 3.2.2, $\operatorname{ord}_\mathfrak{m}(f) \ge 1$ if and only if $f \in \mathfrak{m}$. In a local ring, $f \in \mathfrak{m}$ if and only if $f$ is not a unit. $\square$

### The order of a hypersurface

**Example 3.2.6.** Let $k$ be a field, let $A = k[x, y]$, let $\mathfrak{n} = (x, y)$ and let $R = A_\mathfrak{n}$ with maximal ideal $\mathfrak{m} = \mathfrak{n} R$. Let $f = y^2 - x^3$, the equation of the cusp of Example 1.2.4. Then $f \in \mathfrak{m}^2$. Also $f \notin \mathfrak{m}^3$. Indeed, the ideal $\mathfrak{n}^3$ is $\mathfrak{n}$-primary, so it is the inverse image of $\mathfrak{m}^3 = \mathfrak{n}^3 R$ in $A$ [AM69, Proposition 4.8]. The polynomial $f$ has the monomial $y^2$ of degree 2, so $f \notin \mathfrak{n}^3$. Thus $\operatorname{ord}_\mathfrak{m}(f) = 2$.

The same argument shows the general rule. For a polynomial $f \in A$ with $f(0) = 0$, the order $\operatorname{ord}_\mathfrak{m}(f)$ is the smallest degree of a monomial of $f$. A point of the hypersurface $f = 0$ is regular if and only if the order of $f$ there is $1$ (Proposition 1.2.10). The order is the multiplicity of the hypersurface at the point (Proposition 3.3.15), and the proofs of resolution in characteristic 0 make it smaller by blowups. In characteristic $p$ the order alone does not give a proof. Let $f = z^p + g$ with $g \in k[x_1, \dots, x_4]$. Then $\operatorname{ord}_\mathfrak{m}(f) = \min(p, \operatorname{ord}_\mathfrak{m}(g)) \le p$ for each $g$, and the methods for this case use the residual order of $g$ after the coordinate changes that remove $p$-th powers (node SG00000013).

Lean: `Singularity.Example.order_cusp`

### Worked examples

**Example 3.2.7 (the order depends on the ideal).** Let $k$ be a field and let $R = k[x, y]_{(x, y)}$ with maximal ideal $\mathfrak{m}$. Let $f = x^3 + x^2 y = x^2(x + y)$.

*The ideal $\mathfrak{m}$.* Each monomial of $f$ has degree $3$, so $\operatorname{ord}_\mathfrak{m}(f) = 3$ by the rule after Example 3.2.6.

*The ideal $(x)$.* We have $f = x^2(x + y) \in (x)^2$. Assume that $f \in (x)^3 = x^3 R$. Then $x^2(x + y) = x^3 u$ for some $u \in R$. The ring $R$ is a domain, so $x + y = xu$, and $y \in xR$. This is false, because the image of $y$ in $R/xR \cong k[y]_{(y)}$ is not $0$. Thus $\operatorname{ord}_{(x)}(f) = 2$. This agrees with Proposition 3.2.3, part 6: $(x) \subseteq \mathfrak{m}$ and $2 \le 3$.

*The ideal $(y)$.* The image of $f$ in $R/yR \cong k[x]_{(x)}$ is $x^3 \ne 0$. So $f \notin (y)$ and $\operatorname{ord}_{(y)}(f) = 0$.

*A ring that is not local.* Let $R = k \times k$ and $I = k \times 0$. Then $R$ is Noetherian and $I \ne R$. The element $e = (1, 0)$ satisfies $e^2 = e$, so $e = e^n \in I^n$ for each $n$, and $\operatorname{ord}_I(e) = \infty$. But $e \ne 0$. So Theorem 3.2.4 needs the hypothesis that $R$ is local. Here $I$ is a maximal ideal with $I^n = I$ for each $n$, so its powers do not get smaller. In a Noetherian local ring this cannot happen for a proper ideal $I \ne 0$, by Nakayama's lemma.

**Example 3.2.8 (a strict product inequality in a domain).** Let $R = k[[x, y]]/(y^2 - x^3)$, the cusp of Example 3.1.8, with maximal ideal $\mathfrak{m}$. The ring $R$ is a domain. Indeed, each element of $R$ has the form $g_0(x) + g_1(x) y$ with $g_0, g_1 \in k[[x]]$, because $y^{2m} - x^{3m}$ is a multiple of $y^2 - x^3$. The map $R \to k[[t]]$ with $x \mapsto t^2$ and $y \mapsto t^3$ sends this element to $g_0(t^2) + g_1(t^2) t^3$. Its even part is $g_0(t^2)$ and its odd part is $g_1(t^2) t^3$, so the map is injective, and $R$ is a subring of the domain $k[[t]]$. Example 3.1.8 gives a basis of $R/\mathfrak{m}^n$: the classes of $x^i$ with $i < n$ and of $x^i y$ with $i < n - 1$.

The classes of $x$ and $y$ are basis elements of $R/\mathfrak{m}^2$, so $x, y \notin \mathfrak{m}^2$ and $\operatorname{ord}_\mathfrak{m}(x) = \operatorname{ord}_\mathfrak{m}(y) = 1$. Now $y^2 = x^3$ in $R$. The element $x^3$ is in $\mathfrak{m}^3$, and its class is a basis element of $R/\mathfrak{m}^4$, so $x^3 \notin \mathfrak{m}^4$. Thus
$$\operatorname{ord}_\mathfrak{m}(y \cdot y) = \operatorname{ord}_\mathfrak{m}(x^3) = 3 > 2 = \operatorname{ord}_\mathfrak{m}(y) + \operatorname{ord}_\mathfrak{m}(y).$$
So Proposition 3.2.3, part 4, can be strict in a local domain. The reason is that the class of $y$ in $\mathfrak{m}/\mathfrak{m}^2$ has square $0$ in $\mathfrak{m}^2/\mathfrak{m}^3$, so the graded ring $\bigoplus_n \mathfrak{m}^n/\mathfrak{m}^{n+1}$ is not a domain. By the remark after Proposition 3.2.3, this cannot happen in a regular local ring.

### Exercises

1. Let $R$ be the local ring of $\mathbb{A}^3_k$ at the origin, with maximal ideal $\mathfrak{m}$. Compute $\operatorname{ord}_\mathfrak{m}$ of $x^2 - y^2 z$, of $z^p + x^{p+1}$ for a prime $p$, and of $(x + y)^3 - x^3$. Hint: use the rule after Example 3.2.6. For the last one, the monomial $y^3$ has coefficient $1$ in each characteristic. The answers are $2$, $p$ and $3$.
2. Let $f, g \in R$ with $\operatorname{ord}_I(f) < \operatorname{ord}_I(g)$. Show that $\operatorname{ord}_I(f + g) = \operatorname{ord}_I(f)$. Hint: write $f = (f + g) + (-g)$ and apply Proposition 3.2.3, parts 2 and 3, to this sum.
3. Let $R = k[[x]]$ and let $a, b \ge 1$. Show that $\operatorname{ord}_{(x^a)}(x^b) = \lfloor b/a \rfloor$. In particular $\operatorname{ord}_{(x^2)}(x^5) = 2$, while $\operatorname{ord}_{(x)}(x^5) = 5$. Hint: $(x^a)^n = (x^{an})$, and $x^b \in (x^c)$ if and only if $b \ge c$.
4. Let $R$ be a Noetherian domain and let $I \ne R$ be an ideal. Show that $\operatorname{ord}_I(f) = \infty$ implies $f = 0$. Hint: choose a maximal ideal $\mathfrak{m} \supseteq I$. The image of $f$ in $R_\mathfrak{m}$ has infinite order for $I R_\mathfrak{m}$, so it is $0$ by Theorem 3.2.4. The map $R \to R_\mathfrak{m}$ is injective, because $R$ is a domain.
