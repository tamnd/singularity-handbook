---
title: Seminorms instead of valuations
nodes: [SG0V100203, SG0V100204, SG0V100205, SG0V100206]
sources: [Zar44b, Ber90, Thu07, FJ04, Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Seminorms instead of valuations

The Zariski-Riemann space is quasi-compact, and this is all that Zariski's programme takes from its topology. A patching argument needs more. It shrinks open sets to closed sets inside them, it uses a Lebesgue number of a finite cover, and it takes closures of regions and asks that they stay inside a slightly larger region. These are arguments on a compact Hausdorff space, and the Zariski-Riemann space is not Hausdorff. Its points also have all ranks, and a valuation of rank two or more takes values that cannot be compared with real numbers. This section shows the failure and introduces the space on which the book works instead: the rank one points, written as real valued multiplicative seminorms and normalized on an ideal. The full theory is Chapter 7.

### The Zariski-Riemann space is not Hausdorff

Let $k$ be a field and $K$ a finitely generated field extension of $k$. Two valuation rings $\mathcal O_2 \subsetneq \mathcal O_1$ of $K$ arise whenever a valuation $v_2$ is composed of a valuation $v_1$ and a valuation of its residue field (Section 4.1). The following proposition says that such a pair cannot be separated by open sets.

**Proposition 2.2.1 (the Zariski-Riemann space is not Hausdorff).** Let $\mathcal O_2 \subsetneq \mathcal O_1$ be two points of $\operatorname{ZR}(K/k)$. Then every open set that contains $\mathcal O_2$ contains $\mathcal O_1$. In particular, if $\operatorname{ZR}(K/k)$ has two points with $\mathcal O_2 \subsetneq \mathcal O_1$, then it is not Hausdorff.

Node: SG0V100203 · Lean: in parts, below

Lean: for $\operatorname{ZR}(K/A)$ with $A$ any ring with a map to $K$, every open set that contains $\mathcal O_2$ contains $\mathcal O_1$, `Singularity.ZariskiRiemann.mem_of_le_of_mem_isOpen`, so $\mathcal O_1$ specializes to $\mathcal O_2$, `Singularity.ZariskiRiemann.specializes_of_le`, and the space is not Hausdorff, `Singularity.ZariskiRiemann.not_t2Space_of_lt`.

*Proof.* Let $U$ be an open set with $\mathcal O_2 \in U$. By Definition 2.1.2 there is a basic open set $U(a_1, \dots, a_m)$ with $\mathcal O_2 \in U(a_1, \dots, a_m) \subseteq U$. Then $a_1, \dots, a_m \in \mathcal O_2 \subseteq \mathcal O_1$, so $\mathcal O_1 \in U(a_1, \dots, a_m) \subseteq U$. If $U_1$ and $U_2$ are open sets containing $\mathcal O_1$ and $\mathcal O_2$, then $\mathcal O_1 \in U_2$ by what we just proved, so $U_1 \cap U_2 \ne \emptyset$, and the two points are not separated. $\square$

**Example 2.2.2 (a valuation of rank two).** Let $K = k(x, y)$, let $E$ be the exceptional line of $\operatorname{Bl}_0\mathbb A^2_k$, and work on the chart with coordinates $x, y_1$ and $y = xy_1$, on which $E = V(x)$. Let $v_1 = \operatorname{ord}_E$. Every nonzero $f \in k[x, y_1]$ can be written uniquely as $f = x^ag$ with $a \ge 0$ and $x \nmid g$, and then $v_1(f) = a$ and $g(0, y_1)$ is a nonzero polynomial in $y_1$. Put
$$v_2(f) = \bigl(a, \operatorname{ord}_{y_1}g(0, y_1)\bigr) \in \mathbb Z^2,$$
with $\mathbb Z^2$ ordered lexicographically, and extend $v_2$ to $K$ by $v_2(f/g) = v_2(f) - v_2(g)$. This is a valuation: it first measures the order along $E$ and then, on the residue field $\kappa_{v_1} = k(y_1)$ of $v_1$, the order at $y_1 = 0$. Its ring $\mathcal O_{v_2}$ is contained in $\mathcal O_{v_1}$, because $v_2(f) \ge (0,0)$ forces $v_1(f) \ge 0$, and the inclusion is strict, because $1/y_1 \in \mathcal O_{v_1}$ while $v_2(1/y_1) = (0, -1) < 0$. By Proposition 2.2.1 the two points cannot be separated.

We compute some values. We have $v_2(x) = (1, 0)$ and $v_2(y) = v_2(xy_1) = (1, 1)$. For $y - x^2 = x(y_1 - x)$ we have $v_1(y_1 - x) = 0$, the residue of $y_1 - x$ on $E$ is $y_1$, so $v_2(y_1 - x) = (0, 1)$ and $v_2(y - x^2) = (1, 1)$. The difference $v_2(y) - v_2(x) = (0, 1)$ is positive, but $n \cdot (0, 1) < (1, 0) = v_2(x)$ for every $n \ge 1$: the valuation $v_2$ sees that $y$ is smaller than $x$, but by an amount that is infinitely small compared with $v_2(x)$. No order preserving homomorphism $\varphi \colon \mathbb Z^2 \to \mathbb R$ with $\varphi(1, 0) > 0$ can be injective, because $n\varphi(0, 1) < \varphi(1, 0)$ for all $n$ forces $\varphi(0, 1) \le 0$. So $v_2$ cannot be written with real values.

### Multiplicative seminorms

A rank one valuation can be written as $f \mapsto e^{-v(f)}$, a real valued function on $K$ that is multiplicative and satisfies the ultrametric inequality. On a ring of functions on a model, we also want to allow the value $0$ on a nonzero element, because the limits of such functions, as we shall see, can vanish on a prime ideal. This leads to the following notion.

**Definition 2.2.3 (multiplicative seminorm).** Let $A$ be a $k$-algebra. A *multiplicative seminorm* on $A$ is a map $\lvert\cdot\rvert \colon A \to [0, \infty)$ with $\lvert 0\rvert = 0$, $\lvert 1\rvert = 1$, $\lvert fg\rvert = \lvert f\rvert\lvert g\rvert$ and $\lvert f + g\rvert \le \max(\lvert f\rvert, \lvert g\rvert)$ for all $f, g \in A$, and $\lvert c\rvert = 1$ for all $c \in k^\times$. It is *bounded* if $\lvert f\rvert \le 1$ for all $f \in A$. Its *kernel* is $\{f \in A : \lvert f\rvert = 0\}$.

Node: SG0V100204 · Lean: none

This is Definition 7.1.1. The kernel is a prime ideal, because $\lvert\cdot\rvert$ is multiplicative and $\lvert 1\rvert = 1$. If $A$ is a domain and the kernel is zero, then $v(f) = -\log\lvert f\rvert$ extends to a valuation of the fraction field with values in $\mathbb R$, that is, a valuation of rank at most one, and the seminorm is bounded exactly when $A \subseteq \mathcal O_v$, that is, when $v$ has a centre on $\operatorname{Spec}A$.

*Examples.* On $A = k[x, y]$, the map $\lvert f\rvert = e^{-\operatorname{ord}_0f}$, where $\operatorname{ord}_0$ is the order of vanishing at the origin, is a bounded multiplicative seminorm with kernel zero. The map $\lvert f\rvert = e^{-\operatorname{ord}_xf(x, 0)}$, with $e^{-\infty} = 0$, is a bounded multiplicative seminorm with kernel $(y)$: it is the order of vanishing at the origin of the restriction of $f$ to the line $y = 0$.

*Non-examples.* The map $f \mapsto e^{-\deg f}$ on $k[x]$ is multiplicative but not ultrametric: from $1 = (1 + x) - x$ we would get $\lvert 1\rvert \le \max(\lvert 1 + x\rvert, \lvert x\rvert) = e^{-1}$, while $\lvert 1\rvert = 1$. The map $f \mapsto e^{\deg f}$ is a multiplicative seminorm, the valuation at infinity, but it is not bounded. The valuation $v_2$ of Example 2.2.2 is not of the form $-\log\lvert\cdot\rvert$ for any multiplicative seminorm, because it has no real values.

### The normalized link

A rank one valuation $v$ and its multiples $cv$, $c > 0$, have the same valuation ring, so the set of all real valued seminorms is too large by a factor $\mathbb R_{>0}$. We fix the scale on the ideal of the locus that we want to resolve. In this chapter we only need the affine case; Definition 7.3.2 treats every separated scheme of finite type.

**Definition 2.2.4 (normalized link, affine case).** Let $X = \operatorname{Spec}A$ be an affine scheme of finite type over $k$, and let $\pi = (\pi_1, \dots, \pi_r)$ be an ideal of $A$. The *normalized link* $\mathcal L(X, \pi)$ is the set of bounded multiplicative seminorms $w$ on $A$, written $f \mapsto \lvert f\rvert_w$, with $\max_i\lvert\pi_i\rvert_w = e^{-1}$. It carries the topology of pointwise convergence, the coarsest topology for which every map $w \mapsto \lvert f\rvert_w$, $f \in A$, is continuous.

Node: SG0V100205 · Lean: `Singularity.affineNormalizedLink`

Lean: the link is `Singularity.affineNormalizedLink`, a set of functions $A \to \mathbb R$ with the product topology, which is the topology of pointwise convergence, for a finite nonempty set of generators of $\pi$. That $\lvert c\rvert_w = 1$ for $c \in k^\times$ holds for every bounded seminorm is `Singularity.affineNormalizedLink_eq`.

The condition does not depend on the generators: if $f = \sum_ia_i\pi_i$ then $\lvert f\rvert_w \le \max_i\lvert a_i\rvert_w\lvert\pi_i\rvert_w \le \max_i\lvert\pi_i\rvert_w$, so $\max_i\lvert\pi_i\rvert_w$ is the largest value of $w$ on $\pi$. Every point of the link has $\lvert\pi_i\rvert_w < 1$ for all $i$, so its centre lies in $V(\pi)$, and a rank one valuation $v$ with a centre on $X$ lying in $V(\pi)$ gives exactly one point of the link, namely $\lvert f\rvert = e^{-v(f)/c}$ with $c = \min_iv(\pi_i) > 0$. We write $\lvert J\rvert_w = \max_j\lvert g_j\rvert_w$ for an ideal $J = (g_1, \dots, g_s)$; by the same argument it does not depend on the generators.

*Example.* For $X = \mathbb A^2_k$ and $\pi = (x, y)$, both seminorms of the examples after Definition 2.2.3 are points of $\mathcal L(\mathbb A^2_k, (x, y))$: for the first, $\lvert x\rvert = \lvert y\rvert = e^{-1}$, and for the second, $\lvert x\rvert = e^{-1}$ and $\lvert y\rvert = 0$.

*Non-examples.* The seminorm $f \mapsto e^{-2\operatorname{ord}_0f}$ is bounded, but $\max(\lvert x\rvert, \lvert y\rvert) = e^{-2}$, so it is not normalized; it defines the same valuation as $e^{-\operatorname{ord}_0}$, and only the latter is in the link. The trivial seminorm, $\lvert f\rvert = 1$ for $f \ne 0$, is bounded, but $\lvert x\rvert = 1$: it is not centred in $V(\pi)$. The seminorm $e^{\deg f}$ is not bounded.

In the affine case the reason for compactness can be seen in a few lines, and we give the proof here. Theorem 7.4.1 proves the same for every separated scheme of finite type by covering it with affine open sets.

**Proposition 2.2.5 (compactness, affine case).** In the situation of Definition 2.2.4, the space $\mathcal L(X, \pi)$ is compact and Hausdorff.

Node: SG0V100206 · Lean: in parts, below

Lean: compactness is `Singularity.compactSpace_affineNormalizedLink`, through `Singularity.isClosed_affineNormalizedLink` and `Singularity.isCompact_affineNormalizedLink`, and the Hausdorff property is `Singularity.t2Space_affineNormalizedLink`. The proof is the one below, and it does not use that $A$ is of finite type over $k$.

*Proof.* Send $w$ to the family $(\lvert f\rvert_w)_{f \in A}$ in the product $P = [0, 1]^A$. This map is injective, and the topology of pointwise convergence is by definition the topology induced from the product topology, so $\mathcal L(X, \pi)$ is homeomorphic to its image. The space $P$ is compact by Tychonoff's theorem and Hausdorff as a product of Hausdorff spaces. The image is the set of points $(t_f)_{f \in A}$ of $P$ that satisfy $t_1 = 1$, $t_{fg} = t_ft_g$ and $t_{f+g} \le \max(t_f, t_g)$ for all $f, g \in A$, $t_c = 1$ for all $c \in k^\times$, and $\max_it_{\pi_i} = e^{-1}$; boundedness is built into $P$. Each condition involves finitely many coordinates and is given by an equality or a non-strict inequality between continuous functions of these coordinates, so each defines a closed subset of $P$. The image is the intersection of these closed sets, hence closed in the compact Hausdorff space $P$, hence compact and Hausdorff. $\square$

Both conditions in the definition are needed for compactness. Without the bound, take $A = k[x, y]$ and $\pi = (x)$: the monomial seminorms with $\lvert x\rvert = e^{-1}$ and $\lvert y\rvert = e^n$, $n \ge 1$, are normalized, and their values at $y$ are unbounded, so no subsequence converges. Without the points with nonzero kernel, the set would not be closed, as the next example shows.

**Example 2.2.6 (the link near a divisorial point).** Let $X = \mathbb A^2_k$ and $\pi = (x, y)$, and let $w_0 = e^{-\operatorname{ord}_0}$ be the point of $\mathcal L(X, \pi)$ given by $v_1 = \operatorname{ord}_E$ of Example 2.2.2. Every $f \in k[x, y]$ becomes a polynomial $f(x, xy_1) = \sum_{i,j}c_{ij}x^iy_1^j$ in the chart coordinates. For $0 \le s < \infty$ put
$$\lvert f\rvert_s = \max\{e^{-i - sj} : c_{ij} \ne 0\},$$
and for $s = \infty$ put $\lvert f\rvert_\infty = \max\{e^{-i} : c_{i0} \ne 0\}$, the maximum over the terms with $j = 0$ (and $0$ if there are none). For each $s$ this is the monomial seminorm of $k[x, y_1]$ with weights $1$ on $x$ and $s$ on $y_1$, restricted to $k[x, y]$. It is multiplicative, because for weights that are nonnegative the terms of least weight of $fg$ are the products of the terms of least weight of $f$ and of $g$, and $k[x, y_1]$ is a domain. It is bounded, because only nonnegative exponents occur, and $\lvert x\rvert_s = e^{-1}$, $\lvert y\rvert_s = \lvert xy_1\rvert_s = e^{-1-s}$, so $\max(\lvert x\rvert_s, \lvert y\rvert_s) = e^{-1}$. So $w_s \in \mathcal L(X, \pi)$ for $0 \le s \le \infty$.

At $s = 0$ we recover $w_0$: the lowest power of $x$ in $f(x, xy_1) = \sum_dx^df_d(1, y_1)$, where $f_d$ is the homogeneous part of degree $d$ of $f$, is $x^{\operatorname{ord}_0f}$. At $s = \infty$ the point $w_\infty$ is $e^{-\operatorname{ord}_xf(x, 0)}$, the seminorm with kernel $(y)$ from the examples above. For every $f$ the function $s \mapsto \lvert f\rvert_s$ is a maximum of finitely many continuous functions of $s \in [0, \infty]$, so $s \mapsto w_s$ is continuous; it is injective because $\lvert y\rvert_s = e^{-1-s}$. As a continuous injection of a compact space into a Hausdorff space, it is a homeomorphism onto its image: a segment in the link that starts at $w_0$ and ends at the point $w_\infty$ with nonzero kernel. The points $w_s$ with $0 < s < \infty$ have kernel zero, and their limit $w_\infty$ does not, which is why the link must contain such points to be closed.

The rank two valuation $v_2$ has no point of its own. It first measures the order along $E$ and then the order at $y_1 = 0$, and in the link this refinement becomes the direction in which the segment $s \mapsto w_s$ leaves $w_0$. The two points $v_1$ and $v_2$ of the Zariski-Riemann space that could not be separated are replaced by the point $w_0$ and a segment leaving it, and $w_0$ is separated from every $w_s$ with $s > 0$, for instance by the continuous function $w \mapsto \lvert y\rvert_w$.

For $(\mathbb A^2, (x, y))$ the link is the valuative tree of Favre and Jonsson [FJ04], together with the points of nonzero kernel, which correspond to germs of curves at the origin: $w_0$ is its root, and the segment above is one of its branches. In general the link is a closed subset of the Berkovich analytic space of $X$ over $k$ with the trivial absolute value [Ber90], and the points with a centre on $X$ form Thuillier's space $X^\beth$ [Thu07]; Chapter 7 develops what we need from scratch. What we have reached is a compact Hausdorff space whose points are the rank one valuations centred in $V(\pi)$, each written once, together with limits of them. It is the space on which the patching of Section 2.4 takes place.
