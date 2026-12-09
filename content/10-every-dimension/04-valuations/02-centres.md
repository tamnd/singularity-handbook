---
title: Centres
nodes: [SG0V100406, SG0V100407, SG0V100408, SG0V100409, SG0V10040A, SG0000000X]
sources: [Har, ZS2, Zar44b, Tem11]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Centres

A valuation becomes a point of a model through its centre. This section defines the centre, proves with the valuative criteria that a valuation has exactly one centre on every proper model, and follows the centre through blowups. It then collects all valuations into the Zariski-Riemann space, shows that this space is the inverse limit of all proper models, and proves Zariski's theorem that it is quasi-compact. Quasi-compactness is what Zariski's patching argument takes from this space; Chapter 2 explains why the book replaces it by the normalized link of Chapter 7. The section ends with the centre of E4 followed through an infinite sequence of point blowups.

Throughout, $k$ is a field and $K$ is a finitely generated field extension of $k$. A *model* of $K/k$ is an integral scheme $X$ of finite type over $k$ with function field $K$. A *proper model* is a model that is proper over $k$.

### The centre of a valuation

A point $x$ of a model is a candidate for the place where a valuation $v$ lives when every function regular at $x$ stays finite along $v$, and every function vanishing at $x$ is small along $v$.

**Definition 4.2.1 (centre).** Let $X$ be an integral scheme with function field $K$ and let $v$ be a valuation of $K$. A point $x \in X$ is a *centre* of $v$ on $X$ if $\mathcal O_v$ dominates $\mathcal O_{X, x}$, that is, $\mathcal O_{X, x} \subseteq \mathcal O_v$ and $\mathfrak m_v \cap \mathcal O_{X, x} = \mathfrak m_x$.

Node: SG0V100406 · Lean: `Singularity.valuationCenter`

On an affine scheme the centre is easy to find. Let $X = \operatorname{Spec}A$ with $A \subseteq K$ a domain with fraction field $K$. Then $v$ has a centre on $X$ if and only if $A \subseteq \mathcal O_v$, and in that case the centre is the prime ideal $\mathfrak q = \mathfrak m_v \cap A$, so it is unique. Indeed, if $A \subseteq \mathcal O_v$, then $\mathfrak q$ is prime, the elements of $A \setminus \mathfrak q$ are units of $\mathcal O_v$, so $A_{\mathfrak q} \subseteq \mathcal O_v$, and $\mathfrak m_v \cap A_{\mathfrak q} = \mathfrak qA_{\mathfrak q}$. Conversely, if the prime $\mathfrak q'$ is a centre, then $A \subseteq A_{\mathfrak q'} \subseteq \mathcal O_v$ and $\mathfrak m_v \cap A = \mathfrak q'A_{\mathfrak q'} \cap A = \mathfrak q'$.

*Example.* The valuation E4 of Example 4.1.6 is nonnegative on $k[x, y]$, and $\mathfrak m_v \cap k[x, y]$ is the set of polynomials without constant term. So its centre on $\mathbb A^2_k$ is the origin $(x, y)$.

*Non-example.* Let $v = -\deg$ on $k(x)$, that is, $v(f/g) = \deg g - \deg f$. Its valuation ring is $k[x^{-1}]_{(x^{-1})}$. Since $v(x) = -1 < 0$, we have $k[x] \not\subseteq \mathcal O_v$, and $v$ has no centre on $\mathbb A^1_k = \operatorname{Spec}k[x]$. On $\mathbb P^1_k$, covered by $\operatorname{Spec}k[x]$ and $\operatorname{Spec}k[x^{-1}]$, the ring $k[x^{-1}]$ lies in $\mathcal O_v$, and the centre is $\mathfrak m_v \cap k[x^{-1}] = (x^{-1})$, the point $\infty$.

### The Zariski-Riemann space

Each model sees the valuations through their centres. The space of all valuations is the object that will map to all proper models at once. Chapter 2 introduced it for $A = k$ (Definition 2.1.2); we need it relative to any subring.

**Definition 4.2.2 (Zariski-Riemann space).** Let $K$ be a field and $A \subseteq K$ a subring. The *Zariski-Riemann space* $\operatorname{ZR}(K/A)$ is the set of valuation rings $\mathcal O$ of $K$ with $A \subseteq \mathcal O$, with the topology whose basic open sets are
$$U(a_1, \dots, a_m) = \{\mathcal O \in \operatorname{ZR}(K/A) : a_1, \dots, a_m \in \mathcal O\}$$
for finite subsets $\{a_1, \dots, a_m\}$ of $K$.

Node: SG0V100407 · Lean: `Singularity.ZariskiRiemann`

The sets $U(a_1, \dots, a_m)$ are closed under finite intersections, since $U(a_1, \dots, a_m) \cap U(b_1, \dots, b_l) = U(a_1, \dots, a_m, b_1, \dots, b_l)$, so they form a basis of a topology. For $A = k$ this is Definition 2.1.2.

*Example.* We determine $\operatorname{ZR}(k(x)/k)$. Let $\mathcal O$ be a valuation ring of $K = k(x)$ containing $k$. Suppose first $x \in \mathcal O$, so $k[x] \subseteq \mathcal O$, and let $\mathfrak q = \mathfrak m_{\mathcal O} \cap k[x]$. If $\mathfrak q = 0$, every nonzero polynomial is a unit of $\mathcal O$, so $\mathcal O = K$, the trivial valuation ring. Otherwise $\mathfrak q = (\pi)$ for a monic irreducible polynomial $\pi$, and $\mathcal O$ dominates $k[x]_{(\pi)}$. This ring is a discrete valuation ring, hence a valuation ring of $K$, so $\mathcal O = k[x]_{(\pi)}$ by the maximality in Theorem 4.1.5. If $x \notin \mathcal O$, then $x^{-1} \in \mathfrak m_{\mathcal O}$, and the same argument with $k[x^{-1}]$ gives $\mathcal O = k[x^{-1}]_{(x^{-1})}$. Hence $\operatorname{ZR}(k(x)/k)$ consists of the trivial valuation ring and the local rings $\mathcal O_{\mathbb P^1, P}$ of the closed points $P$ of $\mathbb P^1_k$, and $\mathcal O \mapsto$ (its centre) is a bijection onto $\mathbb P^1_k$ that sends $K$ to the generic point. It is a homeomorphism. A basic open set $U(a_1, \dots, a_m)$ contains $K$ and every closed point at which no $a_i$ has a pole, so it is the complement of a finite set of closed points. Conversely, the complement of a finite set $\{P_1, \dots, P_r\}$ of closed points is $U(a_1, \dots, a_r)$, with $a_i = \pi_i^{-1}$ if $P_i$ is the zero of the irreducible polynomial $\pi_i$ and $a_i = x$ if $P_i = \infty$. These are exactly the nonempty open sets of $\mathbb P^1_k$.

*Non-example.* Subspaces of the Zariski-Riemann space need not be quasi-compact. The set of valuations of rank one of $k(x, y)$ centred at the origin of $\mathbb A^2$, with the topology induced from $\operatorname{ZR}(k(x, y)/k)$, is not quasi-compact (Exercise 4.9.4). The whole space is (Theorem 4.2.6): the valuations of rank two fill the gaps.

### Centres on proper models and on blowups

Centres are morphisms in disguise. Let $X$ be a model and let $\eta \colon \operatorname{Spec}K \to X$ be the inclusion of the generic point. If $x$ is a centre of $v$, the inclusion $\mathcal O_{X, x} \subseteq \mathcal O_v$ defines a morphism $h_x \colon \operatorname{Spec}\mathcal O_v \to \operatorname{Spec}\mathcal O_{X, x} \to X$ over $k$ that restricts to $\eta$ on the generic point and sends the closed point to $x$. Conversely, let $h \colon \operatorname{Spec}\mathcal O_v \to X$ be a $k$-morphism that restricts to $\eta$, and let $x$ be the image of the closed point. Then $h$ induces a local homomorphism $\mathcal O_{X, x} \to \mathcal O_v$, which is the inclusion of subrings of $K$ because $h$ restricts to $\eta$; so $\mathcal O_v$ dominates $\mathcal O_{X, x}$ and $x$ is a centre. These constructions are inverse to each other, and distinct centres give distinct morphisms. So the centres of $v$ on $X$ are the $k$-morphisms $\operatorname{Spec}\mathcal O_v \to X$ extending $\eta$, and the valuative criteria count them.

**Theorem 4.2.3 (valuative criteria [Har, Theorems II.4.3 and II.4.7]).** Let $X$ be a model of $K/k$ and $v$ a valuation of $K$ trivial on $k$.

(a) If $X$ is separated over $k$, then $v$ has at most one centre on $X$.

(b) If $X$ is proper over $k$, then $v$ has exactly one centre on $X$.

More generally, if $f \colon Y \to X$ is a proper morphism of noetherian schemes, $\mathcal O$ is a valuation ring of a field $L$, and $\operatorname{Spec}L \to Y$ and $\operatorname{Spec}\mathcal O \to X$ form a commutative square with $f$, then there is exactly one morphism $\operatorname{Spec}\mathcal O \to Y$ that makes both triangles commute.

Node: SG0V100408 · Lean: `Singularity.Monomialization.subsingleton_isCenter_of_isSeparated`, `Singularity.Monomialization.existsUnique_isCenter_of_isProper_spec`

Lean: (a) is `Singularity.Monomialization.subsingleton_isCenter_of_isSeparated`, for $X$ separated over any separated base, and (b) is `Singularity.Monomialization.existsUnique_isCenter_of_isProper_spec`, the case of $\operatorname{Spec}k$ of `Singularity.Monomialization.existsUnique_isCenter_of_isProper`. The last sentence is `Singularity.Monomialization.valuativeCriterion_of_isProper`, without the noetherian hypothesis. The discussion before the theorem is `Singularity.Monomialization.isCenter_iff_exists_fac`.

*Proof.* The cited criteria say: for a morphism $f \colon Y \to S$ with $Y$ noetherian, $f$ is separated if and only if every commutative square as above, with $S$ in place of $X$, has at most one lift [Har, Theorem II.4.3], and if $f$ is of finite type, $f$ is proper if and only if every such square has exactly one lift [Har, Theorem II.4.7]. The last sentence of the theorem is the second criterion. For (a) and (b), take $S = \operatorname{Spec}k$, $L = K$, $\mathcal O = \mathcal O_v$ with the structure morphism $\operatorname{Spec}\mathcal O_v \to \operatorname{Spec}k$ given by $k \subseteq \mathcal O_v$, and the square formed by $\eta$. Its lifts are the $k$-morphisms $\operatorname{Spec}\mathcal O_v \to X$ extending $\eta$, which are the centres of $v$ by the discussion before the theorem. $\square$

**Proposition 4.2.4 (centres under blowups).** Let $X$ and $Y$ be models of $K/k$ with $X$ separated over $k$, and let $f \colon Y \to X$ be a proper birational morphism over $k$ that induces the identity of $K$. Let $v$ be a valuation of $K$, trivial on $k$, with centre $x$ on $X$.

(a) $v$ has exactly one centre $y$ on $Y$, and $f(y) = x$.

(b) Let $Y = \operatorname{Bl}_JX$ be the blowup of a nonzero coherent ideal $J$, let $U = \operatorname{Spec}A$ be an affine open set of $X$ containing $x$, and let $g_1, \dots, g_m \in A$ generate $J$ on $U$. Then $f^{-1}(U)$ is covered by the affine charts $\operatorname{Spec}A[J/g_i]$, where $A[J/g_i] = A[g_1/g_i, \dots, g_m/g_i] \subseteq K$. The centre $y$ lies in the chart of index $i$ if and only if $v(g_i) = \min_jv(g_j)$, and then $y$ is the prime ideal $\mathfrak m_v \cap A[J/g_i]$ and $\mathcal O_{Y, y}$ is the localization of $A[J/g_i]$ at it.

Node: SG0V100409 · Lean: none

Lean: (a) is `Singularity.Monomialization.existsUnique_isCenter_and_map_eq`, for a proper dominant morphism of integral schemes with $X$ separated, so birationality is not needed. For (b), Lean works with the charts $A[J/g_i]$ as subrings of $K$, `Singularity.Monomialization.blowupChart`: the criterion is `Singularity.Monomialization.blowupChart_le_iff`, some chart contains the centre by `Singularity.Monomialization.exists_blowupChart_le`, and the local ring at the centre is described by `Singularity.Monomialization.mem_centerLocalRing_iff`. For the blowup `Singularity.Algebra.blowupScheme` of $\operatorname{Spec}A$, the coordinate ring of the chart of index $i$ maps onto $A[g_1/g_i, \dots, g_m/g_i] \subseteq K$ (`Singularity.Monomialization.map_idealChart_eq_blowupChart`), so it is this subring (`Singularity.Monomialization.idealChartEquiv`), and the criterion holds for it in that form (`Singularity.Monomialization.chartToField_mem_iff`). The blowup of a domain along a nonzero ideal is integral (`Singularity.Monomialization.isIntegral_blowupScheme`, with no Noetherian hypothesis), and its function field is $K$ (`Singularity.Monomialization.blowupFunctionFieldEquiv`), compatibly with the charts (`Singularity.Monomialization.blowupFunctionFieldEquiv_germ`, `Singularity.Monomialization.isFractionRing_idealChart`). That the centre is a point of the blowup scheme is not in Lean. On an affine chart the centres are known: on $\operatorname{Spec}R$ a point is a centre of $V$ exactly when $R \subseteq V$ and the point is $\mathfrak m_V \cap R$ (`Singularity.Monomialization.isCenter_spec_iff`), and for $A \subseteq K$ the centre on $\operatorname{Spec}A$ is `Singularity.valuationCenter` (`Singularity.Monomialization.isCenter_spec_iff_valuationCenter`), with local ring `Singularity.centerLocalRing`.

*Proof.* (a) The centre $x$ gives a $k$-morphism $h \colon \operatorname{Spec}\mathcal O_v \to X$ extending the generic point of $X$. Since $f$ induces the identity of $K$, the generic point $\eta_Y \colon \operatorname{Spec}K \to Y$ satisfies $f \circ \eta_Y = h|_{\operatorname{Spec}K}$, so we have a commutative square. The scheme $Y$ is noetherian and $f$ is proper, so by the last sentence of Theorem 4.2.3 there is a lift $h' \colon \operatorname{Spec}\mathcal O_v \to Y$ with $f \circ h' = h$. By the discussion before Theorem 4.2.3, the image $y$ of the closed point under $h'$ is a centre of $v$ on $Y$, and $f(y) = h(\text{closed point}) = x$. The morphism $Y \to \operatorname{Spec}k$ is the composite of the proper, hence separated, morphism $f$ and the separated morphism $X \to \operatorname{Spec}k$, so $Y$ is separated over $k$, and $y$ is the only centre by Theorem 4.2.3(a).

(b) By construction $f^{-1}(U) = \operatorname{Bl}_{J|_U}U = \operatorname{Proj}\bigoplus_{d \ge 0}J^d$, with $J = (g_1, \dots, g_m)A$, and it is covered by the open sets $D_+(g_i)$, where $g_i$ is placed in degree one. The ring of $D_+(g_i)$ is the degree zero part of the localization at $g_i$, which consists of the fractions $a/g_i^d$ with $a \in J^d$; since $A$ is a domain, this ring is the subring $A[g_1/g_i, \dots, g_m/g_i]$ of $K$. If $v(g_i) = \min_jv(g_j)$, then $v(g_j/g_i) \ge 0$ for all $j$, and $A \subseteq \mathcal O_{X, x} \subseteq \mathcal O_v$, so $A[J/g_i] \subseteq \mathcal O_v$. By the affine case after Definition 4.2.1, $v$ has the centre $\mathfrak m_v \cap A[J/g_i]$ on the chart, which is open in $Y$, so this point is a centre of $v$ on $Y$ and equals $y$ by (a). If $v(g_i) > v(g_j)$ for some $j$, then $g_j/g_i \notin \mathcal O_v$, so $A[J/g_i] \not\subseteq \mathcal O_v$, and $v$ has no centre on the chart; since a centre on $Y$ lying in an open subscheme is a centre on that subscheme, $y$ is not in the chart. $\square$

Proposition 4.2.4 is how the book follows a valuation through a sequence of blowups: at each step one compares the values of the generators of the centre of the blowup and moves to the chart of a generator of least value. Example 4.2.7 does this for E4.

The next proposition makes precise the sense in which the Zariski-Riemann space is the limit of all proper models. For proper models $X$ and $Y$ of $K/k$, write $Y \ge X$ if there is a $k$-morphism $Y \to X$ inducing the identity of $K$; such a morphism is unique, because two morphisms to a separated scheme that agree on a dense open subset of a reduced scheme are equal. For each proper model $X$ let $c_X \colon \operatorname{ZR}(K/k) \to X$ send a valuation to its centre (Theorem 4.2.3(b)). If $Y \ge X$, with morphism $f \colon Y \to X$, then $f \circ c_Y = c_X$ by Proposition 4.2.4(a).

**Proposition 4.2.5 (the space as a limit [ZS2, Chapter VI, Section 17]).** The proper models of $K/k$ with the relation $\ge$ form a directed system, and the map $c = (c_X)_X \colon \operatorname{ZR}(K/k) \to \varprojlim_XX$, into the inverse limit of the underlying topological spaces, is a homeomorphism.

Node: SG0V10040A · Lean: none

Lean: for proper models in the sense of Zariski and Samuel, finite sets of affine charts in $K$, the system is directed by `Singularity.Monomialization.instIsDirectedProperModel`, and $c$ is a homeomorphism onto the inverse limit by `Singularity.Monomialization.centerHomeomorph`. These models are not compared in Lean with the schemes of Definition 4.2.1.

*Sketch of proof.* We indicate the four steps; the details are in [ZS2, Chapter VI, Section 17]. Directedness: for proper models $X_1, X_2$, the closure $X_3$ of the image of the generic point in $X_1 \times_kX_2$ is a proper model with $X_3 \ge X_1$ and $X_3 \ge X_2$. Injectivity: if $\mathcal O \ne \mathcal O'$, there is $a$ in one of them, say $a \in \mathcal O \setminus \mathcal O'$; then $a$ is transcendental over $k$ (an element algebraic over $k$ is integral over $k \subseteq \mathcal O'$ and lies in $\mathcal O'$ by Proposition 4.1.4(a)), and for a proper model $X$, on the closure $X_a$ of the graph of the rational map $X \dashrightarrow \mathbb P^1_k$ given by $a$, the centre of $\mathcal O$ maps into $\operatorname{Spec}k[a]$ while the centre of $\mathcal O'$ maps to $a = \infty$; so the centres on $X_a$ differ. Surjectivity: a compatible family $(x_X)$ gives a directed union $R = \bigcup_X\mathcal O_{X, x_X}$ of local rings along local inclusions, which is a local ring dominating every $\mathcal O_{X, x_X}$; for $a \in K^\times$ the point $x_{X_a}$ lies over $\operatorname{Spec}k[a]$ or over $\operatorname{Spec}k[a^{-1}]$, so $a \in R$ or $a^{-1} \in R$, and $R$ is a valuation ring with centre $x_X$ on every $X$. Topology: if $\operatorname{Spec}B \subseteq X$ is an affine open set with $B = k[b_1, \dots, b_m]$, the affine case after Definition 4.2.1 gives $c_X^{-1}(\operatorname{Spec}B) = U(b_1, \dots, b_m)$, so every $c_X$ is continuous; conversely $U(a_1, \dots, a_m)$ is the preimage of the open set of the join of $X$ with the graphs of $a_1, \dots, a_m$ that lies over $\mathbb A^m \subseteq (\mathbb P^1_k)^m$, so $c$ is open onto its image. $\square$

The proposition is the precise form of the slogan that the Zariski-Riemann space is the "limit of all blowups". We do not use it in the proofs of this book, but it explains Theorem 4.2.6: an inverse limit of quasi-compact spaces of this kind is quasi-compact. We give the direct proof.

**Theorem 4.2.6 (Zariski, quasi-compactness).** For every subring $A$ of a field $K$, the space $\operatorname{ZR}(K/A)$ is quasi-compact.

Node: SG0000000X · Lean: `Singularity.ZariskiRiemann.compactSpace`

*Proof.* Let $P = \{0, 1\}^K$ with the product topology of the discrete topologies, a compact Hausdorff space by the theorem of Tychonoff. Map $\operatorname{ZR}(K/A)$ to $P$ by sending $\mathcal O$ to its indicator function $\chi_{\mathcal O}$. This map is injective. A function $\chi \in P$ is the indicator function of a valuation ring containing $A$ if and only if (i) $\chi(a) = 1$ for every $a \in A$; (ii) for all $a, b \in K$, if $\chi(a) = \chi(b) = 1$ then $\chi(a + b) = \chi(ab) = 1$, and $\chi(-a) = 1$; (iii) for every $a \in K^\times$, $\chi(a) = 1$ or $\chi(a^{-1}) = 1$. Each single condition involves only finitely many coordinates, so the set of $\chi$ satisfying it is closed in $P$. The image $Z$ of $\operatorname{ZR}(K/A)$ is the intersection of these closed sets, hence closed and compact. Give $\operatorname{ZR}(K/A)$ the topology induced from $P$ through this bijection onto $Z$ (the *patch topology*); it is compact. The basic open set $U(a_1, \dots, a_m)$ is the preimage of $\{\chi : \chi(a_1) = \dots = \chi(a_m) = 1\}$, which is open in $P$. So the topology of Definition 4.2.2 is coarser than the patch topology, the identity map from the patch topology to it is continuous, and the image of a compact space under a continuous map is quasi-compact. $\square$

The Zariski-Riemann space is not Hausdorff: if $\mathcal O_2 \subsetneq \mathcal O_1$, every open set containing $\mathcal O_2$ contains $\mathcal O_1$ (Proposition 2.2.1). In $\operatorname{ZR}(k(x, y)/k)$ the valuation ring of $v_2$ in Example 4.1.6 and the ring $k[x, y]_{(x)}$ of $\operatorname{ord}_x$ are such a pair, and every nonempty open set contains the trivial valuation ring $K$. A patching argument that shrinks open sets to closed sets inside them, or takes a Lebesgue number of a finite cover, cannot run on this space. This is why Chapter 7 replaces it by a compact Hausdorff space of rank one points.

### The centre of E4 through blowups

**Example 4.2.7 (the centre of E4 through blowups).** Let $v$ be the valuation E4 of Example 4.1.6, with $v(x) = 1$ and $v(y) = \sqrt2$. Its centre on $X_0 = \mathbb A^2_k$ is the origin. We blow up the centre again and again and follow it with Proposition 4.2.4.

Suppose that at some stage $v$ is centred at the origin of a chart $\operatorname{Spec}k[u, w]$, a polynomial ring in two variables, where $u$ and $w$ are Laurent monomials in $x, y$ with $v(u), v(w) > 0$. The values $v(u)$ and $v(w)$ are different, since $u/w$ is a Laurent monomial $x^ay^b$ with $(a, b) \ne (0, 0)$ (the exponent vectors of $u$ and $w$ form a basis of $\mathbb Z^2$, as we shall see) and $v(x^ay^b) = a + b\sqrt2 \ne 0$. Blow up the origin, the ideal $J = (u, w)$. By Proposition 4.2.4(b) the new centre lies in the chart $\operatorname{Spec}k[u, w/u]$ if $v(u) < v(w)$, and in $\operatorname{Spec}k[u/w, w]$ if $v(w) < v(u)$. The chart is again a polynomial ring in two variables, its two coordinates again have positive value, and the exponent matrix changes by an elementary matrix of determinant $1$. So the new centre is again the origin of the chart, the point where the exceptional curve $V(u)$ or $V(w)$ of the last blowup meets the other coordinate curve, which is the strict transform of an earlier exceptional curve or of an axis. The table follows the first eight blowups.

| step | chart | $u$ | $v(u)$ | $w$ | $v(w)$ |
|---|---|---|---|---|---|
| 0 | $\mathbb A^2$ | $x$ | $1$ | $y$ | $\sqrt2 \approx 1.4142$ |
| 1 | $w \mapsto w/u$ | $x$ | $1$ | $x^{-1}y$ | $\sqrt2 - 1 \approx 0.4142$ |
| 2 | $u \mapsto u/w$ | $x^2y^{-1}$ | $2 - \sqrt2 \approx 0.5858$ | $x^{-1}y$ | $\sqrt2 - 1$ |
| 3 | $u \mapsto u/w$ | $x^3y^{-2}$ | $3 - 2\sqrt2 \approx 0.1716$ | $x^{-1}y$ | $\sqrt2 - 1$ |
| 4 | $w \mapsto w/u$ | $x^3y^{-2}$ | $3 - 2\sqrt2$ | $x^{-4}y^3$ | $3\sqrt2 - 4 \approx 0.2426$ |
| 5 | $w \mapsto w/u$ | $x^3y^{-2}$ | $3 - 2\sqrt2$ | $x^{-7}y^5$ | $5\sqrt2 - 7 \approx 0.0711$ |
| 6 | $u \mapsto u/w$ | $x^{10}y^{-7}$ | $10 - 7\sqrt2 \approx 0.1005$ | $x^{-7}y^5$ | $5\sqrt2 - 7$ |
| 7 | $u \mapsto u/w$ | $x^{17}y^{-12}$ | $17 - 12\sqrt2 \approx 0.0294$ | $x^{-7}y^5$ | $5\sqrt2 - 7$ |
| 8 | $w \mapsto w/u$ | $x^{17}y^{-12}$ | $17 - 12\sqrt2$ | $x^{-24}y^{17}$ | $17\sqrt2 - 24 \approx 0.0416$ |

At each step the larger of the two values is replaced by the difference of the two. This is the subtractive Euclidean algorithm on the pair $(1, \sqrt2)$: first $w$ is divided by $u$ once ($\lfloor\sqrt2\rfloor = 1$), and from then on each coordinate is divided by the other twice in a row, which is the continued fraction $\sqrt2 = [1; 2, 2, 2, \dots]$. For instance, at step 8 the exponent matrix $\begin{pmatrix}17 & -12\\ -24 & 17\end{pmatrix}$ has determinant $289 - 288 = 1$. Since $\sqrt2$ is irrational, the two values are never equal and never become $0$, so the algorithm never stops. At every stage the centre is a closed point where two curves of the configuration (exceptional curves, or strict transforms of the axes) cross, and it is never the generic point of a curve: a valuation centred at the generic point of a curve on a regular surface is dominated by a discrete valuation ring, so by Theorem 4.1.5 it is that discrete valuation ring and has value group $\mathbb Z$, while $v$ has rational rank two. This is the geometric meaning of $\operatorname{rr}(v) = 2$. In the toric language of Chapter 6, the successive charts correspond to cones that subdivide the positive quadrant again and again and shrink to the ray through $(1, \sqrt2)$.
