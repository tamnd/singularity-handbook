---
title: Valuations and valuation rings
nodes: []
sources: [ZS2, AM69, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Valuations and valuation rings

In this section we define Krull valuations and valuation rings. We prove that a valuation ring determines its valuation up to equivalence. All rings are commutative with $1$.

*Why valuations.* A discrete valuation ring measures the order of a zero or a pole of a function along a prime divisor, with values in $\mathbb{Z}$ [AM69, Chapter 9]. Resolution of singularities needs a finer measure. On a surface, we may want to compare two functions at a point first by their order along a curve through the point and then, if the two orders are equal, by their order at the point. The result is an element of $\mathbb{Z}^2$ with the lexicographic order, and not an integer (Example 1.1.11). Krull valuations are the measures of this kind, with values in an ordered group. Their rings, the valuation rings, are local and integrally closed, and their ideals form a chain, but in general they are not Noetherian. The method of Zariski treats one valuation at a time: the valuation ring is the local object on which the local problem of resolution is posed (Section 1.4 and Chapter 4). The reader who knows [AM69, Chapter 5] has seen valuation rings already. This section adds the valuations themselves and the ordered groups in which they take values.

### Ordered groups and valuations

**Definition 1.1.1 (ordered group).** An *ordered group* is an abelian group $\Gamma$, written additively, with a total order $\le$ such that $\alpha \le \beta$ implies $\alpha + \gamma \le \beta + \gamma$ for all $\alpha, \beta, \gamma \in \Gamma$. We add a symbol $\infty$ with $\gamma < \infty$ and $\gamma + \infty = \infty + \infty = \infty$ for each $\gamma \in \Gamma$.

An ordered group is torsion free. Indeed, let $\gamma > 0$ and $n \ge 1$. Then $n\gamma \ge (n-1)\gamma \ge \dots \ge \gamma > 0$, so $n\gamma \ne 0$. The groups $\mathbb{Z}$, $\mathbb{Q}$ and $\mathbb{R}$ with the usual order are ordered groups. The group $\mathbb{Z}^2$ with the lexicographic order is an ordered group: $(a, b) < (c, d)$ if $a < c$, or if $a = c$ and $b < d$.

**Definition 1.1.2 (valuation).** Let $K$ be a field. A *valuation* of $K$ is a map $v : K \to \Gamma \cup \{\infty\}$ to an ordered group $\Gamma$ with these properties.

1. $v(x) = \infty$ if and only if $x = 0$.
2. $v(xy) = v(x) + v(y)$ for all $x, y \in K$.
3. $v(x + y) \ge \min(v(x), v(y))$ for all $x, y \in K$.

The subgroup $\Gamma_v = v(K^\times)$ of $\Gamma$ is the *value group* of $v$. The valuation is *trivial* if $\Gamma_v = 0$. If $k \subseteq K$ is a subfield, a *valuation of $K/k$* is a valuation of $K$ that is trivial on $k$.

Lean: `Valuation` (in Mathlib, in the multiplicative notation)

In Mathlib a valuation takes values in an ordered group with zero, written multiplicatively, and the inequality in condition 3 goes the other way. The additive form of Definition 1.1.2 is `AddValuation` in Mathlib. We use the additive form, as Zariski and Samuel do [ZS2, Chapter VI].

**Lemma 1.1.3.** Let $v$ be a valuation of $K$ and let $x, y \in K$. Then $v(1) = v(-1) = 0$, $v(-x) = v(x)$, and $v(x^{-1}) = -v(x)$ for $x \ne 0$. If $v(x) \ne v(y)$, then $v(x + y) = \min(v(x), v(y))$. More generally, let $x_1, \dots, x_n \in K$, and assume that the minimum of $v(x_1), \dots, v(x_n)$ is attained at exactly one index $i$. Then $v(x_1 + \dots + x_n) = v(x_i)$.

Lean: `Singularity.valuation_basic_properties`

*Proof.* From $1 = 1 \cdot 1$ we get $v(1) = 2v(1)$, so $v(1) = 0$. From $1 = (-1)^2$ we get $2v(-1) = 0$, so $v(-1) = 0$ because $\Gamma$ is torsion free. Then $v(-x) = v(-1) + v(x) = v(x)$, and $v(x) + v(x^{-1}) = v(1) = 0$. Let $v(x) < v(y)$. Then $v(x + y) \ge v(x)$. Also $x = (x + y) + (-y)$, so $v(x) \ge \min(v(x + y), v(y))$. Since $v(x) < v(y)$, this minimum is $v(x + y)$, and $v(x + y) \le v(x)$. For the general claim, let $y$ be the sum of the terms $x_j$ with $j \ne i$. Each of these terms has $v(x_j) > v(x_i)$. By condition 3 and induction on the number of terms, $v(y) \ge \min_{j \ne i} v(x_j) > v(x_i)$. The two-term case gives $v(x_i + y) = v(x_i)$. $\square$

Mathlib writes valuations multiplicatively, with the order reversed. So in Lean $v(1) = 1$, and $\min$ is $\max$. The Lean statement collects the Mathlib results `Valuation.map_one`, `Valuation.map_neg`, `map_inv₀`, `Valuation.map_add_of_distinct_val` and `Valuation.map_sum_eq_of_lt`.

### Valuation rings

**Definition 1.1.4 (valuation ring).** Let $K$ be a field. A subring $V \subseteq K$ is a *valuation ring of $K$* if for each $x \in K^\times$ we have $x \in V$ or $x^{-1} \in V$. A domain $V$ is a *valuation ring* if it is a valuation ring of its field of fractions.

Let $v$ be a valuation of $K$. The *ring of $v$* is $\mathcal{O}_v = \{x \in K : v(x) \ge 0\}$. Its subset $\mathfrak{m}_v = \{x \in K : v(x) > 0\}$ is the *maximal ideal of $v$*, and $Kv = \mathcal{O}_v/\mathfrak{m}_v$ is the *residue field* of $v$. For $x \in \mathcal{O}_v$ we write $\bar{x}$ for its class in $Kv$. If $v$ is a valuation of $K/k$, then $k \subseteq \mathcal{O}_v$ and $k \to Kv$ is injective, so $Kv$ is an extension of $k$.

**Proposition 1.1.5.** Let $v$ be a valuation of $K$. Then $\mathcal{O}_v$ is a valuation ring of $K$. It is a local ring, its maximal ideal is $\mathfrak{m}_v$, and its group of units is $\{x : v(x) = 0\}$.

Lean: `Valuation.valuationSubring` (in Mathlib)

*Proof.* By conditions 2 and 3 of Definition 1.1.2 and Lemma 1.1.3, $\mathcal{O}_v$ is a subring of $K$ and $\mathfrak{m}_v$ is an ideal of $\mathcal{O}_v$. Let $x \in K^\times$. If $v(x) < 0$, then $v(x^{-1}) = -v(x) > 0$, so $x^{-1} \in \mathcal{O}_v$. Thus $\mathcal{O}_v$ is a valuation ring. An element $x \in \mathcal{O}_v$ is a unit of $\mathcal{O}_v$ if and only if $v(x^{-1}) \ge 0$, that is, if and only if $v(x) = 0$. Thus $\mathfrak{m}_v$ is the set of nonunits of $\mathcal{O}_v$. A ring in which the nonunits form an ideal is local, with this ideal as maximal ideal. $\square$

**Definition 1.1.6 (equivalence).** Two valuations $v : K \to \Gamma \cup \{\infty\}$ and $v' : K \to \Gamma' \cup \{\infty\}$ are *equivalent* if there is an isomorphism of ordered groups $\varphi : \Gamma_v \to \Gamma_{v'}$ with $v'(x) = \varphi(v(x))$ for each $x \in K^\times$.

Equivalent valuations have the same ring. The next theorem gives the converse, and it shows that each valuation ring comes from a valuation.

**Theorem 1.1.7 (valuations and valuation rings).** Let $V$ be a valuation ring of $K$, and let $\Gamma_V = K^\times/V^\times$. For $x, y \in K^\times$ put $xV^\times \le yV^\times$ if $y/x \in V$. Then $\Gamma_V$ is an ordered group, and the map $v_V : K \to \Gamma_V \cup \{\infty\}$ with $v_V(x) = xV^\times$ for $x \ne 0$ and $v_V(0) = \infty$ is a valuation with ring $V$. Two valuations of $K$ are equivalent if and only if they have the same ring. Thus $v \mapsto \mathcal{O}_v$ is a bijection from the set of equivalence classes of valuations of $K$ to the set of valuation rings of $K$.

Lean: `Valuation.isEquiv_iff_valuationSubring` (in Mathlib, for the last two claims)

*Proof.* The relation $\le$ is well defined, because $y/x \in V$ does not change if we multiply $x$ and $y$ by units of $V$. It is reflexive since $1 \in V$, and transitive since $V$ is closed under products. It is antisymmetric: if $y/x \in V$ and $x/y \in V$, then $y/x$ is a unit of $V$, so $xV^\times = yV^\times$. It is total, because $y/x \in V$ or $x/y \in V$. If $y/x \in V$, then $(yz)/(xz) \in V$, so the order is compatible with the group law. Thus $\Gamma_V$ is an ordered group. The neutral element is $1 \cdot V^\times$, and $x \in V$ if and only if $1 \cdot V^\times \le xV^\times$.

Conditions 1 and 2 of Definition 1.1.2 hold for $v_V$ by definition. For condition 3, let $x, y \in K^\times$ with $x + y \ne 0$, and assume that $v_V(x) \le v_V(y)$. Then $y/x \in V$, so $(x + y)/x = 1 + y/x \in V$, and $v_V(x) \le v_V(x + y)$. Thus $v_V$ is a valuation, and $\mathcal{O}_{v_V} = \{x : 1 \cdot V^\times \le xV^\times\} \cup \{0\} = V$.

Let $v$ be a valuation of $K$ with ring $V = \mathcal{O}_v$. By Proposition 1.1.5, $v(x) = v(y)$ if and only if $x/y \in V^\times$, and $v(x) \le v(y)$ if and only if $y/x \in V$. Thus $\varphi(xV^\times) = v(x)$ is a well defined isomorphism of ordered groups $\Gamma_V \to \Gamma_v$ with $v = \varphi \circ v_V$. So $v$ is equivalent to $v_V$. If two valuations have the same ring $V$, then both are equivalent to $v_V$, so they are equivalent to each other. $\square$

From now on we identify equivalent valuations. We write $\mathcal{O}_v$, $\mathfrak{m}_v$, $\Gamma_v$ and $Kv$ for a valuation $v$, and $v_V$ for the valuation of a valuation ring $V$.

**Lemma 1.1.8.** Let $V$ be a valuation ring of $K$.

1. Each ring $W$ with $V \subseteq W \subseteq K$ is a valuation ring of $K$.
2. The ideals of $V$ are totally ordered by inclusion.
3. Each finitely generated ideal of $V$ is principal.
4. $V$ is integrally closed.
5. If $V$ is Noetherian and $V \ne K$, then $V$ is a discrete valuation ring, and $\Gamma_V \cong \mathbb{Z}$.

Lean: `Singularity.valuationSubring_properties` (part 5 without the claim that the value group is $\mathbb{Z}$)

*Proof.* Part 1 is clear from Definition 1.1.4. For part 2, let $I, J$ be ideals with $I \not\subseteq J$, and let $x \in I \setminus J$. Let $y \in J$ with $y \ne 0$. If $x/y \in V$, then $x = (x/y)y \in J$, which is false. So $y/x \in V$ and $y = (y/x)x \in I$. Thus $J \subseteq I$. For part 3, let $I = (x_1, \dots, x_n)$ with $x_i \ne 0$, and choose $i$ with $v_V(x_i)$ minimal. Then $x_j/x_i \in V$ for each $j$, so $I = (x_i)$.

For part 4, let $x \in K$ be integral over $V$, with $x^n + a_1x^{n-1} + \dots + a_n = 0$ and $a_j \in V$. Assume that $x \notin V$. Then $x \ne 0$ and $x^{-1} \in V$. We divide the equation by $x^{n-1}$ and get $x = -(a_1 + a_2x^{-1} + \dots + a_nx^{-(n-1)}) \in V$, a contradiction.

For part 5, the maximal ideal $\mathfrak{m}_V$ is finitely generated, so $\mathfrak{m}_V = (\pi)$ by part 3, and $\pi \ne 0$ because $V \ne K$. Let $x \in V \setminus \{0\}$. Since $V$ is Noetherian, $\bigcap_n (\pi^n) = 0$ by Corollary 4.1.8 of Volume 1, so there is a largest $n$ with $x \in (\pi^n)$. Then $x = u\pi^n$ with $u \notin (\pi)$, so $u$ is a unit. Thus each $x \in K^\times$ is $u\pi^n$ with $u \in V^\times$ and $n \in \mathbb{Z}$, and $v_V(x) \mapsto n$ is an isomorphism $\Gamma_V \cong \mathbb{Z}$ of ordered groups. $\square$

Conversely, a discrete valuation ring is a valuation ring, because each $x \in K^\times$ is $u\pi^n$ with $u$ a unit and $n \in \mathbb{Z}$. Theorem 1.4.2 of Volume 1 characterizes the discrete valuation rings among the Noetherian local domains of dimension 1. A valuation ring of dimension at least 2 is never Noetherian, by part 5 and Corollary 1.2.4 below. Thus most valuation rings of this volume are not Noetherian, and the tools of Volume 1 do not apply to them directly.

The results of this section are classical. Proposition 1.1.5 and parts 1 and 4 of Lemma 1.1.8 are [AM69, Proposition 5.18]. Theorem 1.1.7 is [AM69, Chapter 5, Exercises 30 and 31], and part 2 of Lemma 1.1.8 is [AM69, Chapter 5, Exercise 28]. Part 5 of Lemma 1.1.8 is [AM69, Chapter 9, Exercise 3], and the characterization of discrete valuation rings that we quote is [AM69, Proposition 9.2]. The same material is in [Mat, Section 10], in [ZS2, Chapter VI] and in A. J. Engler and A. Prestel, Valued Fields, Springer (2005), Section 2.1.

### Three worked examples

The next three examples are the models for most valuations of this volume. The first two are discrete of rank 1, and the third has rank 2. We compute in each case the valuation ring, its maximal ideal, the residue field and the value group.

**Example 1.1.9 (the $p$-adic valuation of $\mathbb{Q}$).** Fix a prime number $p$. By unique factorization in $\mathbb{Z}$, each $x \in \mathbb{Q}^\times$ has a unique form $x = p^n a/b$ with $n \in \mathbb{Z}$ and integers $a, b$ prime to $p$, $b > 0$. Put $v_p(x) = n$ and $v_p(0) = \infty$.

*It is a valuation.* Condition 1 of Definition 1.1.2 holds by definition. If $x = p^n a/b$ and $y = p^m c/d$, then $xy = p^{n+m}(ac)/(bd)$, and $ac$ and $bd$ are prime to $p$ because $p$ is prime. So $v_p(xy) = n + m$. For condition 3, let $n \le m$ and $x + y \ne 0$. Then $x + y = p^n(ad + p^{m-n}cb)/(bd)$. The numerator $ad + p^{m-n}cb$ is an integer, so it is $p^s e$ with $s \ge 0$ and $e$ prime to $p$, while $bd$ is prime to $p$. So $v_p(x + y) = n + s \ge n = \min(v_p(x), v_p(y))$.

*The value group.* Since $v_p(p) = 1$, the value group is $\mathbb{Z}$.

*The ring and the maximal ideal.* We have $v_p(x) \ge 0$ if and only if $x = a/b$ with $p \nmid b$. So $\mathcal{O}_{v_p} = \mathbb{Z}_{(p)}$, the localization of $\mathbb{Z}$ at the prime ideal $(p)$. Its units are the fractions $a/b$ with $p \nmid a$ and $p \nmid b$, and its maximal ideal is $\mathfrak{m}_{v_p} = p\mathbb{Z}_{(p)}$. This is the discrete valuation ring of Lemma 1.1.8, part 5, with $\pi = p$.

*The residue field.* Consider the map $\mathbb{Z} \to \mathbb{Z}_{(p)}/p\mathbb{Z}_{(p)}$. Its kernel is $\mathbb{Z} \cap p\mathbb{Z}_{(p)}$. If $n = pa/b$ with $p \nmid b$, then $nb = pa$, so $p \mid n$. Thus the kernel is $p\mathbb{Z}$. The map is surjective: for $a/b$ with $p \nmid b$, choose $c \in \mathbb{Z}$ with $bc \equiv 1 \pmod p$. Then $a/b - ac = a(1 - bc)/b \in p\mathbb{Z}_{(p)}$, so the class of $a/b$ is the class of the integer $ac$. Thus $\mathbb{Q}v_p \cong \mathbb{Z}/p\mathbb{Z} = \mathbb{F}_p$.

*Numbers.* Let $p = 3$. Then $v_3(18/5) = 2$, since $18/5 = 3^2 \cdot 2/5$, and $v_3(-7/45) = -2$, since $45 = 3^2 \cdot 5$. The two values are distinct, so Lemma 1.1.3 gives $v_3(18/5 - 7/45) = -2$. Indeed $18/5 - 7/45 = 155/45 = 31/9$. When the two values are equal, the value of the sum can be larger: $v_3(1/2) = v_3(1/4) = 0$, but $v_3(1/2 + 1/4) = v_3(3/4) = 1$. The residue of $7/5$ in $\mathbb{F}_3$ is $2$: here $5c \equiv 1 \pmod 3$ for $c = 2$, and $7 \cdot 2 = 14 \equiv 2$. Check: $7/5 - 2 = -3/5 \in 3\mathbb{Z}_{(3)}$.

Exercise 1 below shows that the valuation rings $\mathbb{Z}_{(p)}$ and $\mathbb{Q}$ are all the valuation rings of $\mathbb{Q}$.

**Example 1.1.10 (the order of a power series).** Let $k$ be a field, and let $k((t))$ be the field of Laurent series $f = \sum_{i \ge i_0} a_it^i$ with $a_i \in k$ and $i_0 \in \mathbb{Z}$. For $f \ne 0$ let $\operatorname{ord}_t f$ be the least $i$ with $a_i \ne 0$, and put $\operatorname{ord}_t 0 = \infty$.

*It is a valuation of $k((t))/k$.* Let $f, g \ne 0$ with $\operatorname{ord}_t f = n$ and $\operatorname{ord}_t g = m$, and with lowest coefficients $a_n$ and $b_m$. The coefficient of $t^j$ in $fg$ is 0 for $j < n + m$, and the coefficient of $t^{n+m}$ is $a_nb_m \ne 0$. So $\operatorname{ord}_t(fg) = n + m$. Each coefficient of $f + g$ of index less than $\min(n, m)$ is 0, so $\operatorname{ord}_t(f + g) \ge \min(n, m)$. A nonzero constant has order 0. The set $k((t))$ is a field: write $f = t^nu$ with $u = a_n + a_{n+1}t + \dots$ and $a_n \ne 0$. The series $u^{-1} = \sum_{j \ge 0} c_jt^j$ with $c_0 = a_n^{-1}$ and $c_j = -a_n^{-1}\sum_{i=1}^{j} a_{n+i}c_{j-i}$ for $j \ge 1$ satisfies $uu^{-1} = 1$, so $f^{-1} = t^{-n}u^{-1}$.

*Ring, ideal, residue field, value group.* The ring is $\mathcal{O} = k[[t]]$, and its units are the series $u$ with $u(0) \ne 0$, by the formula for $u^{-1}$. The maximal ideal is $tk[[t]]$. The map $k[[t]] \to k$, $f \mapsto f(0)$, is surjective with kernel $tk[[t]]$, so the residue field is $k$. Since $\operatorname{ord}_t t = 1$, the value group is $\mathbb{Z}$.

*Numbers.* $\operatorname{ord}_t(t^2 + t^3) = 2$. The series $(1 - t)^{-1} = \sum_{i \ge 0} t^i$ has order 0 and residue $1$. For $f = (t^2 - t^3)/(t + t^4)$ we get $\operatorname{ord}_t f = 2 - 1 = 1$, and $f/t = (1 - t)/(1 + t^3)$ is a unit with residue $1$. The sum $t^{-1} + (1 - t^{-1})$ has order $0$, while both terms have order $-1$: again equal values can give a larger value.

*The restriction to $k(t)$.* The field $k(t)$ embeds in $k((t))$, since each polynomial with a nonzero constant term is a unit of $k[[t]]$. For a nonzero polynomial $g$, the number $\operatorname{ord}_t g$ is the largest power of $t$ that divides $g$. Let $f = g/h \in k(t)^\times$ with coprime polynomials $g, h$. If $t \nmid h$, then $\operatorname{ord}_t f = \operatorname{ord}_t g \ge 0$. If $t \mid h$, then $t \nmid g$, and $\operatorname{ord}_t f = -\operatorname{ord}_t h < 0$. So the ring of the restriction is $k(t) \cap k[[t]] = k[t]_{(t)}$, its maximal ideal is $tk[t]_{(t)}$, its residue field is $k$, and its value group is $\mathbb{Z}$. This is the valuation ring of the origin of the affine line. Example 1.5.6 lists all the valuation rings of $k(t)$ that contain $k$.

**Example 1.1.11 (a valuation of rank 2 on $k(x, y)$).** Let $k$ be a field, $K = k(x, y)$, and let $\Gamma = \mathbb{Z}^2$ with the lexicographic order of Section 1.2: $(a, b) < (c, d)$ if $a < c$, or if $a = c$ and $b < d$. For a nonzero polynomial $f = \sum c_{ij}x^iy^j$ put
$$v(f) = \min\{(j, i) : c_{ij} \ne 0\},$$
the minimum in the lexicographic order. Equivalently, let $j = \operatorname{ord}_y f$ and write $f = y^jg$ with $y \nmid g$. Then $g(x, 0) \ne 0$, and $v(f) = (j, \operatorname{ord}_x g(x, 0))$. Indeed, $j$ is the least exponent of $y$ in $f$, and $g(x, 0)$ is the sum of the terms $c_{ij}x^i$ of $f$ with this exponent $j$. So $v$ first measures the order of $f$ along the line $y = 0$, and then the order at the origin of what remains. In particular $v(x) = (0, 1)$ and $v(y) = (1, 0)$. This is the valuation of Example 1.6.4.

*It is a valuation.* Each term of $f + g$ is a term of $f$ or of $g$, so $v(f + g) \ge \min(v(f), v(g))$. Let $f = y^jf'$ and $g = y^lg'$ with $f'(x, 0) \ne 0$ and $g'(x, 0) \ne 0$. Then $fg = y^{j+l}f'g'$ and $(f'g')(x, 0) = f'(x, 0)g'(x, 0) \ne 0$, so
$$v(fg) = (j + l, \operatorname{ord}_x f'(x, 0) + \operatorname{ord}_x g'(x, 0)) = v(f) + v(g).$$
Put $v(f/g) = v(f) - v(g)$ for nonzero polynomials $f, g$. This is well defined: if $f/g = f_1/g_1$, then $fg_1 = f_1g$, and $v(f) + v(g_1) = v(f_1) + v(g)$. It is multiplicative, and $f/g + f'/g' = (fg' + f'g)/(gg')$ gives the inequality for sums. So $v$ is a valuation of $K/k$.

*The value group.* The values $v(x) = (0, 1)$ and $v(y) = (1, 0)$ generate $\mathbb{Z}^2$, so $\Gamma_v = \mathbb{Z}^2$ with the lexicographic order.

*The valuation ring.* Let $W = k[x, y]_{(y)}$. It is the ring of the discrete valuation $\operatorname{ord}_y$ of $K$, and its residue field is $W/yW = k(x)$, with the residue map $h \mapsto \bar{h}$, where $\bar{h} = g(x, 0)/g'(x, 0)$ for $h = g/g'$ with $y \nmid g'$. Let $\operatorname{ord}_x$ be the order at $x = 0$ on $k(x)$, as in Example 1.1.10. We claim that
$$\mathcal{O}_v = \{h \in W : \bar{h} \in k[x]_{(x)}\}, \qquad \mathfrak{m}_v = \{h \in W : \bar{h} \in xk[x]_{(x)}\}.$$
Let $h \in K^\times$ with $v(h) = (a, b)$. Write $h = y^{a}g_1/g_2$ with polynomials $g_1, g_2$ not divisible by $y$. Then $a = \operatorname{ord}_y h$ and $b = \operatorname{ord}_x g_1(x, 0) - \operatorname{ord}_x g_2(x, 0)$. If $a > 0$, then $h \in yW$, so $\bar{h} = 0$, and $h \in \mathfrak{m}_v$ since $v(h) > 0$. If $a < 0$, then $h \notin W$ and $v(h) < 0$. If $a = 0$, then $h \in W$, $\bar{h} = g_1(x, 0)/g_2(x, 0)$ and $b = \operatorname{ord}_x \bar{h}$. So $v(h) \ge 0$ if and only if $\bar{h} \in k[x]_{(x)}$, and $v(h) > 0$ if and only if $\bar{h} \in xk[x]_{(x)}$. This proves the claim.

*The residue field.* The map $\mathcal{O}_v \to k$, $h \mapsto \bar{h}(0)$, is a surjective ring homomorphism, since it is the identity on $k$, and its kernel is $\mathfrak{m}_v$ by the claim. So $Kv = k$.

*Numbers.* $v(x + y) = (0, 1)$, $v(y - x^3 + x^2y) = \min\{(1, 0), (0, 3), (1, 2)\} = (0, 3)$, and $v(y/x^n) = (1, -n) > 0$ for each $n \ge 0$. So $y/x^n \in \mathfrak{m}_v$ for each $n$, although $v(x^n) = (0, n)$ is as large as we like in the second coordinate. The element $(x + y)/x = 1 + y/x$ is a unit of $\mathcal{O}_v$ with residue $1$.

*The maximal ideal is principal.* We claim $\mathfrak{m}_v = x\mathcal{O}_v$. Let $g \in \mathfrak{m}_v$ with $v(g) = (a, b) > 0$. Then $v(g/x) = (a, b - 1)$. If $a > 0$, this is positive. If $a = 0$, then $b \ge 1$ and $b - 1 \ge 0$. In both cases $g/x \in \mathcal{O}_v$. The reason is that $(0, 1)$ is the least positive element of $\Gamma_v$.

*The chain of prime ideals.* The ideal $yW$ lies in $\mathcal{O}_v$, since its elements have $\bar{h} = 0$, and it is a prime ideal of $\mathcal{O}_v$, since it is the prime $yW$ of $W$ intersected with $\mathcal{O}_v$. It is not $0$ and not $\mathfrak{m}_v$, since $y \in yW$ and $x \notin yW$. We show that
$$0 \subsetneq yW \subsetneq x\mathcal{O}_v = \mathfrak{m}_v$$
are all the prime ideals of $\mathcal{O}_v$. Let $P \ne 0$ be a prime ideal. Case 1: $P$ contains an element $h$ with $v(h) = (0, b)$. Since $h$ is not a unit, $b \ge 1$. Then $x^b/h$ has value $0$, so it is a unit, and $x^b \in P$. So $x \in P$ and $P = \mathfrak{m}_v$. Case 2: each $h \in P$ has $v(h) = (a, b)$ with $a \ge 1$, that is, $P \subseteq yW$. Fix $h \ne 0$ in $P$ with $v(h) = (a, b)$, and let $g \in yW$ with $g \ne 0$ and $v(g) = (c, d)$, $c \ge 1$. The first coordinate of $v(g^{a+1}/h)$ is $(a + 1)c - a \ge 1$, so $g^{a+1}/h \in \mathcal{O}_v$, and $g^{a+1} \in P$. Since $P$ is prime, $g \in P$. So $P = yW$. Thus $\dim \mathcal{O}_v = 2$. Proposition 1.2.3 and Example 1.2.7 give the same chain from the convex subgroups $0 \subsetneq 0 \times \mathbb{Z} \subsetneq \mathbb{Z}^2$.

*The ring is not Noetherian.* An element $h \ne 0$ lies in $x^n\mathcal{O}_v$ if and only if $v(h) \ge (0, n)$. This holds for all $n$ if and only if the first coordinate of $v(h)$ is positive. So $\bigcap_n \mathfrak{m}_v^n = \bigcap_n x^n\mathcal{O}_v = yW \ne 0$. In a Noetherian local ring this intersection is $0$ (Corollary 4.1.8 of Volume 1). So $\mathcal{O}_v$ is not Noetherian, as part 5 of Lemma 1.1.8 predicts for a valuation ring that is not discrete. Exercise 3 shows that the prime $yW$ is not finitely generated.

*The coarsening to rank 1.* Let $w = \operatorname{pr}_1 \circ v$, the first coordinate of $v$. The projection $\operatorname{pr}_1 : \mathbb{Z}^2 \to \mathbb{Z}$ is a homomorphism, and it preserves the order: $(a, b) \le (c, d)$ implies $a \le c$. So $w$ is a valuation of $K$, and $w(f) = \operatorname{ord}_y f$. Its ring is $W$, its value group is $\mathbb{Z} = \mathbb{Z}^2/(0 \times \mathbb{Z})$, the quotient by the convex subgroup $0 \times \mathbb{Z}$, its rank is 1, and its residue field is $k(x)$. The ring $W$ is the localization of $\mathcal{O}_v$ at the prime $yW$. Indeed, the elements of $\mathcal{O}_v \setminus yW$ are the $h$ with $v(h) = (0, b)$, so they are units of $W$, and $(\mathcal{O}_v)_{yW} \subseteq W$. Conversely, let $h \in W$ with $v(h) = (a, b)$. If $a > 0$, then $h \in \mathcal{O}_v$. If $a = 0$, put $n = \max(-b, 0)$. Then $hx^n \in \mathcal{O}_v$ and $x^n \in \mathcal{O}_v \setminus yW$, so $h = hx^n/x^n \in (\mathcal{O}_v)_{yW}$. The description of $\mathcal{O}_v$ above says that $v$ is recovered from $w$ and the valuation $\operatorname{ord}_x$ of the residue field $k(x)$ of $w$: the ring $\mathcal{O}_v$ is the inverse image of $k[x]_{(x)}$ under $W \to k(x)$. So $v$ is the composite of $w$ and $\operatorname{ord}_x$ in the sense of Lemma 2.3.2. Thus the three rings between $\mathcal{O}_v$ and $K$ are $\mathcal{O}_v \subsetneq W \subsetneq K$, the localizations of $\mathcal{O}_v$ at $\mathfrak{m}_v$, at $yW$ and at $0$. Example 1.6.8 gives the Lean names for this valuation and its coarsening on polynomials.

### Exercises

1. Show that the valuation rings of $\mathbb{Q}$ are $\mathbb{Q}$ and the rings $\mathbb{Z}_{(p)}$ of Example 1.1.9, one for each prime $p$. Hint: a valuation ring $V$ of $\mathbb{Q}$ contains $\mathbb{Z}$, and $\mathfrak{m}_V \cap \mathbb{Z}$ is a prime ideal of $\mathbb{Z}$. If it is $0$, each nonzero integer is a unit of $V$. If it is $p\mathbb{Z}$, then $\mathbb{Z}_{(p)} \subseteq V$. If $V$ contained $1/p$, then $p$ would be a unit of $V$. Use the form $x = p^na/b$ to conclude.
2. Let $A$ be a domain with field of fractions $K$. Show that $A$ is a valuation ring of $K$ if and only if the ideals of $A$ are totally ordered by inclusion. Deduce that for a valuation ring $V$ and a prime $\mathfrak{p}$ of $V$, the rings $V_\mathfrak{p}$ and $V/\mathfrak{p}$ are valuation rings of their fields of fractions. Hint: one direction is part 2 of Lemma 1.1.8. For the other, compare the principal ideals $(a)$ and $(b)$ for $x = a/b$. This is [AM69, Chapter 5, Exercise 28].
3. Let $V$ be a valuation ring with valuation $v$ and value group $\Gamma$. For an ideal $I \ne 0$ of $V$ let $S_I = v(I \setminus \{0\})$. Show that $S_I$ is an upper set of $\Gamma_{\ge 0}$ (if $\gamma \in S_I$ and $\delta \ge \gamma$, then $\delta \in S_I$), that $I = \{x \in V : x = 0 \text{ or } v(x) \in S_I\}$, and that $I \mapsto S_I$ is a bijection from the nonzero ideals of $V$ to the nonempty upper sets of $\Gamma_{\ge 0}$. Deduce that in Example 1.1.11 the prime $yW$ is not finitely generated. Hint: $I$ is principal if and only if $S_I$ has a least element. For $yW$, the set $S_{yW}$ contains $(1, -n)$ for each $n$.
4. (The Gauss extension.) For a nonzero polynomial $f = \sum_i a_it^i \in \mathbb{Q}[t]$ put $w(f) = \min_i v_p(a_i)$, and put $w(f/g) = w(f) - w(g)$. Show that $w$ is a valuation of $\mathbb{Q}(t)$ that extends $v_p$, with value group $\mathbb{Z}$ and with residue field $\mathbb{F}_p(\bar{t})$, where $\bar{t}$ is transcendental over $\mathbb{F}_p$. Hint: write $f = p^{w(f)}f_0$, where $f_0 \in \mathbb{Z}_{(p)}[t]$ has a coefficient that is a unit. The reduction of $f_0$ modulo $p$ is a nonzero polynomial in $\mathbb{F}_p[t]$, and $\mathbb{F}_p[t]$ is a domain. This is the lemma of Gauss. Valuations of this kind are the starting point of the key polynomials of Section 3.3. Engler and Prestel treat them in Valued Fields, Section 2.2.1.
