---
title: Compactness
nodes: [SG0V10070M, SG0V10070N, SG0V10070P, SG0V10070Q, SG0V10070R]
sources: [Ber90, Thu07, Har, Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Compactness

The patching arguments of Part III take a local statement, true near each point of the link, and make it global. For this they need two things from the topology: every open cover has a finite subcover, so that only finitely many local statements have to be joined, and distinct points have disjoint neighbourhoods, so that a local statement near one point does not interfere with the statement near another. This section proves both. The proof is Tychonoff's theorem applied to a cube $[0, 1]^A$, and it explains the two choices made in the construction of the link: the seminorms are bounded, so that they land in the cube, and seminorms with a nonzero kernel are allowed, so that the image is closed. We then describe the topology of the link by finitely many values of ideals cosupported in the boundary, and replace the Lebesgue numbers of metric spaces by finite covers by closed sets of this form. The section ends with the example that shows why the kernels cannot be left out, and why no metric is used. Since Theorem 7.4.1 is cited throughout the volume, the results come first and the one definition of the section follows them.

Throughout, $X$ is a separated scheme of finite type over $k$ and $\pi$ is a coherent ideal on $X$.

### The theorem

**Theorem 7.4.1 (compactness).** Let $X$ be a separated scheme of finite type over $k$ and $\pi$ a coherent ideal on $X$. Then $X^\beth$ is compact and Hausdorff, and $\mathcal L(X, \pi)$ is a closed subset of $X^\beth$. In particular $\mathcal L(X, \pi)$ is compact and Hausdorff for every pair $(X, \pi)$.

Node: SG0V10070M · Lean: `Singularity.BethPoint.compactSpace`

Lean: `Singularity.BethPoint.compactSpace`, `Singularity.BethPoint.t2Space` and `Singularity.LinkPoint.isClosedEmbedding_toBethPoint`, with `Singularity.LinkPoint.compactSpace` and `Singularity.LinkPoint.t2Space`, for the topology given by the norms of ideal sheaves. For $X$ separated, quasi-compact and locally Noetherian this is the topology of Definition 7.1.2, `Singularity.BethPoint.topology_eq_induced`.

The affine case is Proposition 2.2.5. We first prove it again in the form in which the general case uses it.

**Lemma 7.4.2 (the affine case).** Let $A$ be a $k$-algebra and $\pi_1, \dots, \pi_r \in A$ with $r \ge 1$. Give $[0, 1]^A$ the product topology, and write a point of it as a family $t = (t_f)_{f \in A}$.

1. The set $\Sigma$ of families $t$ such that $f \mapsto t_f$ is a multiplicative seminorm on $A$ is closed in $[0, 1]^A$, and so is the subset $\Sigma_\pi = \{t \in \Sigma : \max_it_{\pi_i} = e^{-1}\}$. Hence $\Sigma$ and $\Sigma_\pi$ are compact and Hausdorff.
2. If $A$ is of finite type over $k$ and $X = \operatorname{Spec}A$, the map $\Phi \colon X^\beth \to [0, 1]^A$, $\Phi(w) = (\lvert f\rvert_w)_{f \in A}$, is a homeomorphism onto $\Sigma$, and it maps $\mathcal L(X, (\pi_1, \dots, \pi_r))$ onto $\Sigma_\pi$.

Node: SG0V10070N · Lean: in parts, below

Lean: part (1) for $\Sigma$, `Singularity.isClosed_range_coe_boundedSeminorm` and `Singularity.isCompact_range_coe_boundedSeminorm`, and for $\Sigma_\pi$, `Singularity.isClosed_affineNormalizedLink`, `Singularity.isCompact_affineNormalizedLink` and `Singularity.t2Space_affineNormalizedLink`. Part (2), for $A$ Noetherian, `Singularity.BethPoint.isEmbedding_sectionValue_top` and `Singularity.BethPoint.range_sectionValue_top`, and for the link `Singularity.LinkPoint.isEmbedding_sectionValue_top` and `Singularity.LinkPoint.range_sectionValue_top`; on an affine scheme the topology of `Singularity.BethPoint` is thus the topology of pointwise convergence.

*Proof.* (1) The cube $[0, 1]^A$ is compact by Tychonoff's theorem and Hausdorff as a product of Hausdorff spaces. For each $f \in A$ the coordinate $t \mapsto t_f$ is continuous on $[0, 1]^A$. A family $t$ lies in $\Sigma$ if and only if it satisfies the conditions
$$t_0 = 0, \qquad t_1 = 1, \qquad t_c = 1 \ (c \in k^\times), \qquad t_{fg} = t_ft_g, \qquad t_{f+g} \le \max(t_f, t_g) \ (f, g \in A),$$
since the values lie in $[0, 1]$ and the conditions are those of Definition 7.1.1. Each single condition involves at most three coordinates through continuous functions, so it defines a closed subset of $[0, 1]^A$: the preimage of a point or of the closed set $\{(a, b, c) : a \le \max(b, c)\}$ of $[0, 1]^3$ under a continuous map. The set $\Sigma$ is the intersection of these closed sets, hence closed. The condition $\max_it_{\pi_i} = e^{-1}$ involves the $r$ coordinates $t_{\pi_1}, \dots, t_{\pi_r}$ through a continuous function, so $\Sigma_\pi$ is closed as well. A closed subset of a compact Hausdorff space is compact and Hausdorff.

(2) By Proposition 7.1.3(2) and (3), $\Phi$ is injective on $X^{\mathrm{an}}$ and maps $X^\beth$ onto the set of bounded multiplicative seminorms on $A$, which is $\Sigma$, because a bounded seminorm is exactly one with values in $[0, 1]$. By Proposition 7.1.3(4) the topology of $X^{\mathrm{an}}$ is the coarsest one for which every $w \mapsto \lvert f\rvert_w$ is continuous, and the product topology is the coarsest one for which every coordinate is continuous; so $\Phi$ is a homeomorphism of $X^\beth$, with the subspace topology, onto its image. By Proposition 7.3.4(1) the link corresponds to the bounded seminorms with $\max_i\lvert\pi_i\rvert = e^{-1}$, that is to $\Sigma_\pi$. $\square$

Both conditions that define $\Sigma_\pi$ are needed: the bound puts the seminorms in a cube, and closedness requires the seminorms with nonzero kernel. Example 7.4.6 below shows a family of points of the link with kernel zero whose limit has kernel $(y - c)$; without such limits the set of points would not be closed in the cube.

For the general case we use one fact from point set topology.

*A finite union of closed Hausdorff subspaces is Hausdorff.* Let $Y$ be a topological space and $Y = Y_1 \cup \dots \cup Y_n$ with each $Y_i$ closed in $Y$ and Hausdorff in the subspace topology. Let $y \ne y'$ be points of $Y$. For each $i$ we choose open sets $G_i \ni y$ and $G'_i \ni y'$ of $Y$ with $G_i \cap G'_i \cap Y_i = \emptyset$. If both points lie in $Y_i$, this is possible because $Y_i$ is Hausdorff: disjoint open neighbourhoods in $Y_i$ have the form $G_i \cap Y_i$ and $G'_i \cap Y_i$. If $y \notin Y_i$, take $G_i = Y \setminus Y_i$ and $G'_i = Y$; if $y' \notin Y_i$, take $G_i = Y$ and $G'_i = Y \setminus Y_i$. These are open because $Y_i$ is closed. Then $G = \bigcap_iG_i$ and $G' = \bigcap_iG'_i$ are open neighbourhoods of $y$ and $y'$, and $G \cap G'$ meets no $Y_i$, so it is empty.

*Proof of Theorem 7.4.1.* Since $X$ is quasi-compact, it is covered by finitely many affine open sets $U_1, \dots, U_n$, with $U_i = \operatorname{Spec}A_i$.

*Step 1: the pieces cover.* Every $w \in X^\beth$ has a centre $\operatorname{red}_X(w)$, which lies in some $U_i$, and then $w \in U_i^\beth$ by Proposition 7.1.5(5). So $X^\beth = U_1^\beth \cup \dots \cup U_n^\beth$.

*Step 2: each piece is compact and Hausdorff.* By the functoriality paragraph after Proposition 7.1.5, the open set $U_i^{\mathrm{an}}$ carries the subspace topology of $X^{\mathrm{an}}$, and by Proposition 7.1.5(5) the subset $U_i^\beth$ of $X^\beth$ is the space $X^\beth$ of the affine scheme $U_i$. So Lemma 7.4.2(2), applied to $A_i$, identifies $U_i^\beth$ with the closed subset $\Sigma$ of $[0, 1]^{A_i}$, and by Lemma 7.4.2(1) it is compact and Hausdorff.

*Step 3: compactness.* A finite union of compact subspaces is compact: given an open cover of $X^\beth$, finitely many members cover each $U_i^\beth$, and together they cover $X^\beth$.

*Step 4: the Hausdorff property.* By Proposition 7.3.4(2), each $U_i^\beth$ is closed in $X^\beth$. This is the place where we use that $X$ is separated. By Step 2 each $U_i^\beth$ is Hausdorff, and by Step 1 they cover $X^\beth$. The fact above shows that $X^\beth$ is Hausdorff.

*Step 5: the link.* By Proposition 7.3.4(3), $\mathcal L(X, \pi)$ is closed in $X^\beth$. A closed subset of a compact Hausdorff space is compact and Hausdorff in the subspace topology, which is the topology of the link by Definition 7.3.2. $\square$

Berkovich proves more: [for a separated scheme $X$ of finite type the whole analytification $X^{\mathrm{an}}$ is Hausdorff, and it is compact when $X$ is proper]{.unproved latex-cmd="hbwarn"} [Ber90, Chapter 3]. We need only the part $X^\beth$, and on it the proof above is complete. Separatedness cannot be dropped. Let $X$ be the affine line with a doubled origin, glued from two copies $U_1$, $U_2$ of $\mathbb A^1_k = \operatorname{Spec}k[x]$ along $\mathbb A^1_k \setminus \{0\}$, and let $o_1$, $o_2$ be the points of $X^\beth$ given by the two origins with the trivial absolute value on $k$. For $s > 0$ let $v_s$ be the point at the generic point with $\lvert f\rvert_{v_s} = e^{-s\operatorname{ord}_0f}$ on $k(x)$; it has $\lvert x\rvert_{v_s} = e^{-s} \le 1$ on both charts, so it lies in $X^\beth$. On $U_j^{\mathrm{an}}$ the values $\lvert f\rvert_{v_s}$, $f \in k[x]$, tend to $1$ if $f(0) \ne 0$ and to $0$ if $f(0) = 0$ as $s \to \infty$, which are the values at $o_j$. So $v_s$ converges to both $o_1$ and $o_2$, and $X^\beth$ is not Hausdorff. In the proof, Step 4 fails: $U_1^\beth$ is compact and Hausdorff but not closed, since $o_2$ lies in its closure.

### The topology of the link

The topology of the link was defined through all regular functions on all open sets. The next corollary shows that much less is needed: the values of ideals cosupported in the boundary already determine it. These are the functions that blowups along the boundary understand: the value of such an ideal $J$ at a point of the link equals the value of $J\mathcal O_W$ at its lift to a model $W$, by the argument that proves Theorem 7.3.5(2).

**Corollary 7.4.3 (tubes and the weak topology).** Let $(X, \pi)$ be a pair.

1. For every model $p \colon W \to X$ and every open $V \subseteq W$, the tube $\{w \in \mathcal L(X, \pi) : \operatorname{red}_W(w) \in V\}$ is compact.
2. The topology of $\mathcal L(X, \pi)$ is the coarsest topology for which the maps $w \mapsto \lvert J\rvert_w$, for all coherent ideals $J$ on $X$ with $V(J) \subseteq V(\pi)$, are continuous.

Node: SG0V10070P · Lean: `Singularity.LinkPoint.isInducing_idealNorm_support_le`

Lean: (1) for every morphism from a quasi-compact locally Noetherian scheme, `Singularity.LinkPoint.isCompact_setOf_liesOver_centre_mem`, with `Singularity.LinkPoint.isCompact_tube_of_isOpen`; (2) `Singularity.LinkPoint.isInducing_idealNorm_support_le`. Both are for the topology given by the norms of ideal sheaves, which is the topology of Definition 7.3.2 by `Singularity.BethPoint.topology_eq_induced`.

*Proof.* (1) By Proposition 7.3.8(2) the tube of an open set is closed in $\mathcal L(X, \pi)$, and a closed subset of a compact space is compact by Theorem 7.4.1.

(2) Let $\mathcal T$ be the topology of the link and $\mathcal T_J$ the coarsest topology for which the maps $\lvert J\rvert$ of the statement are continuous. By Proposition 7.3.4(3), applied with $V = X$, every such map is $\mathcal T$-continuous, so $\mathcal T_J \subseteq \mathcal T$. The topology $\mathcal T_J$ is Hausdorff: if $w \ne w'$, Theorem 7.3.7 gives an ideal $J$ of the statement with $\lvert J\rvert_w \ne \lvert J\rvert_{w'}$, and the preimages of disjoint open intervals around the two values are disjoint $\mathcal T_J$-open neighbourhoods of $w$ and $w'$. So the identity map $(\mathcal L(X, \pi), \mathcal T) \to (\mathcal L(X, \pi), \mathcal T_J)$ is a continuous bijection from a compact space (Theorem 7.4.1) to a Hausdorff space. It maps a $\mathcal T$-closed set, which is $\mathcal T$-compact, to a $\mathcal T_J$-compact set, which is $\mathcal T_J$-closed. So it is a homeomorphism, and $\mathcal T = \mathcal T_J$. $\square$

The tube of a closed set, which is open by Proposition 7.3.8(1), is in general not compact. In $\mathcal L(\mathbb A^2, (xy))$ the tube of the origin is open, and Example 7.3.9 shows that it is not closed: the points $w_a$ of the open segment, which lie in it, converge to $w_0$ as $a \to 0$, and $w_0$ is centred at the generic point of a line. Since the link is Hausdorff, a compact subset is closed, so the tube is not compact.

Part (2) gives a basis of the topology made of conditions that a blowup along the boundary leaves unchanged.

**Definition 7.4.4 (basic open sets).** Let $(X, \pi)$ be a pair. A *basic open set* of $\mathcal L(X, \pi)$ is a set
$$\{w \in \mathcal L(X, \pi) : \lvert J_i\rvert_w \in U_i \text{ for } i = 1, \dots, s\},$$
where $s \ge 0$, the $J_i$ are coherent ideals on $X$ with $V(J_i) \subseteq V(\pi)$, and the $U_i$ are open intervals of $\mathbb R$. For $s = 0$ it is the whole link.

Node: SG0V10070Q · Lean: `Singularity.LinkPoint.IsBasicOpen`

Lean: the ideals are indexed by a finite set and the intervals are bounded, which gives the same sets. The basic open sets are open, `Singularity.LinkPoint.IsBasicOpen.isOpen`, and form a basis, `Singularity.LinkPoint.isTopologicalBasis_isBasicOpen`, for the topology given by the norms of ideal sheaves, which is the topology of Definition 7.3.2 by `Singularity.BethPoint.topology_eq_induced`.

By Corollary 7.4.3(2) the sets $\{w : \lvert J\rvert_w \in U\}$ form a subbasis of the topology, so the basic open sets, their finite intersections, form a basis: every open subset of the link is a union of basic open sets, and every basic open set is open.

*Examples.* (1) In E6, $X = \mathbb A^2_k$ and $\pi = (xy)$, the ideal $(x)$ has $V(x) \subseteq V(xy)$, so $N = \{e^{-0.6} < \lvert x\rvert < e^{-0.4}\}$ is a basic open set. It contains the points $w_a$ of Example 7.3.9 with $0.4 < a < 0.6$, since $\lvert x\rvert_{w_a} = e^{-a}$, so it is a neighbourhood of $w_{1/2}$. Every $w \in N$ has $\lvert x\rvert_w < 1$ and, since $\lvert x\rvert_w\lvert y\rvert_w = \lvert xy\rvert_w = e^{-1}$, also $\lvert y\rvert_w = e^{-1}/\lvert x\rvert_w < e^{-0.4} < 1$; by Proposition 7.1.3(3) its centre contains $x$ and $y$, so $N$ lies in the tube of the origin. Section 7.5 shows that $N$ is the preimage of the open segment $\{0.4 < a < 0.6\}$ under the retraction to the skeleton. (2) The tube of a closed point $q \in V(\pi)$ is the basic open set $\{w : \lvert I_q\rvert_w \in (-1, 1)\}$, where $I_q$ is the ideal of $q$: by Proposition 7.1.6(4) the centre of $w$ lies in $V(I_q) = \{q\}$ if and only if $\lvert I_q\rvert_w < 1$, and $V(I_q) = \{q\} \subseteq V(\pi)$.

*Non-example.* In E6 the set $\{w : \lvert y - 1\rvert_w < e^{-1}\}$ is open in the link by Proposition 7.3.4(1), and it is not empty: it contains the points $u_s$ of Example 7.4.6 with $c = 1$ and $s > 1$. It is not given by the recipe of Definition 7.4.4 with $J = (y - 1)$, since $V(y - 1)$ is a line that is not contained in $V(xy)$. Corollary 7.4.3 says only that it is a union of basic open sets, each defined by ideals cosupported in $V(xy)$.

In a compact metric space every open cover has a Lebesgue number. The link has no metric in general (Example 7.4.6(3)), and the next corollary takes the place of Lebesgue numbers: an open cover has a finite refinement by closed sets of the basic form whose interiors still cover.

**Corollary 7.4.5 (finite covers).** Let $(X, \pi)$ be a pair and $(N_\lambda)_{\lambda \in \Lambda}$ an open cover of $\mathcal L(X, \pi)$. There are finitely many sets
$$C_j = \{w \in \mathcal L(X, \pi) : \lvert J_{j,i}\rvert_w \in [a_{j,i}, b_{j,i}] \text{ for } i = 1, \dots, s_j\}, \qquad j = 1, \dots, m,$$
with coherent ideals $J_{j,i}$ on $X$ such that $V(J_{j,i}) \subseteq V(\pi)$, and real numbers $a_{j,i} < b_{j,i}$, such that each $C_j$ is compact and contained in some $N_\lambda$, and the interiors of $C_1, \dots, C_m$ cover $\mathcal L(X, \pi)$.

Node: SG0V10070R · Lean: `Singularity.LinkPoint.exists_finite_cover`

Lean: `Singularity.LinkPoint.exists_finite_cover`, with the sets $C_j$ as `Singularity.LinkPoint.IsBasicClosed`, for the topology given by the norms of ideal sheaves, which is the topology of Definition 7.3.2 by `Singularity.BethPoint.topology_eq_induced`.

*Proof.* Let $w \in \mathcal L(X, \pi)$ and choose $\lambda$ with $w \in N_\lambda$. By Definition 7.4.4 and the remark after it, there is a basic open set $B = \{\lvert J_i\rvert \in (a_i, b_i), i = 1, \dots, s\}$ with $w \in B \subseteq N_\lambda$. Choose real numbers $a'_i < b'_i$ with $a_i < a'_i < \lvert J_i\rvert_w < b'_i < b_i$, and put $C_w = \{\lvert J_i\rvert \in [a'_i, b'_i], i = 1, \dots, s\}$. Then $C_w \subseteq B \subseteq N_\lambda$. The set $C_w$ is closed, as an intersection of preimages of closed intervals under continuous maps (Proposition 7.3.4(3)), hence compact by Theorem 7.4.1. Its interior contains the basic open set $\{\lvert J_i\rvert \in (a'_i, b'_i), i = 1, \dots, s\}$, which contains $w$. So the interiors of the sets $C_w$, $w \in \mathcal L(X, \pi)$, form an open cover of the link, and by compactness finitely many of them cover it. $\square$

Every compactness argument in the later chapters runs through finite subcovers of this kind, or through nets: in a compact space every net has a convergent subnet. Sequences are not enough. When $k$ is countable and $X$ is affine, the link is a subspace of the countable product $[0, 1]^A$ (Lemma 7.4.2), so it is metrizable; but the next example shows that for uncountable $k$ a point of the link can fail to have a countable basis of neighbourhoods. The patching arguments of Chapters 10 and 11 therefore use no metric and no Lebesgue number.

### Why the kernels are needed

The points with nonzero kernel are not valuations of the function field of $X$. The next example shows that the link needs them, and that its topology is not described by sequences.

**Example 7.4.6 (why kernels are needed).** Let $X = \mathbb A^2_k = \operatorname{Spec}k[x, y]$ and $\pi = (xy)$, the pair E6. Fix $c \in k^\times$. Every $f \in k[x, y]$ has a unique expansion $f = \sum_{i,j}d_{ij}x^i(y - c)^j$ with $d_{ij} \in k$, namely the expansion of the polynomial $f(x, y + c)$. For $0 \le s < \infty$ put
$$\lvert f\rvert_{u_s} = \max\{e^{-(i + sj)} : d_{ij} \ne 0\}, \qquad \lvert f\rvert_{u_\infty} = e^{-\operatorname{ord}_xf(x, c)},$$
with $\lvert 0\rvert = 0$ and $e^{-\infty} = 0$. In the notation of Example 7.1.7, $\lvert f\rvert_{u_s} = \lvert f(x, y + c)\rvert_{1,s}$ and $\lvert f\rvert_{u_\infty} = \lvert f(x, y + c)\rvert_{w_\infty}$. Since $f \mapsto f(x, y + c)$ is a $k$-algebra automorphism of $k[x, y]$, Example 7.1.7 shows that each $u_s$ is a bounded multiplicative seminorm on $k[x, y]$, with kernel zero for $s < \infty$ and kernel $(y - c)$ for $s = \infty$. So each $u_s$ is a point of $X^\beth$ (Proposition 7.1.3(3)), and for $0 \le s < \infty$ it is a valuation of $k(x, y)$ (Proposition 7.1.4). We describe this family.

(1) *A branch of the link.* We have $\lvert x\rvert_{u_s} = e^{-1}$ and, since $y = c + (y - c)$ has the terms $c$ of weight $0$ and $y - c$ of weight $s$, $\lvert y\rvert_{u_s} = 1$. So $\lvert xy\rvert_{u_s} = e^{-1}$, and $u_s \in \mathcal L(X, \pi)$ for $0 \le s \le \infty$ by Proposition 7.3.4(1). For $0 < s \le \infty$ the centre is $\{f : \lvert f\rvert_{u_s} < 1\} = (x, y - c)$, the point $(0, c)$ of the line $\{x = 0\}$. At $s = 0$ we get $\lvert f\rvert_{u_0} = \max\{e^{-i} : d_{ij} \ne 0\} = e^{-\operatorname{ord}_xf}$, because the largest power of $x$ dividing $f$ is the same in both expansions; so $u_0 = w_1$, the endpoint of the segment of Example 7.3.9, centred at the generic point of $\{x = 0\}$. For each $f$ the function $s \mapsto \lvert f\rvert_{u_s}$ is continuous on $[0, \infty)$, as a maximum of finitely many continuous functions, and it tends to $\lvert f\rvert_{u_\infty}$ as $s \to \infty$ by the argument of Example 7.1.7: if $f(x, c) \ne 0$ and $i_0 = \operatorname{ord}_xf(x, c)$, then $\lvert f\rvert_{u_s} = e^{-i_0}$ for $s > i_0$, and if $f(x, c) = 0$, then $y - c$ divides $f$ and $\lvert f\rvert_{u_s} \le e^{-s}$. By Proposition 7.3.4(1) the map $[0, \infty] \to \mathcal L(X, \pi)$, $s \mapsto u_s$, is continuous. It is injective, since $\lvert y - c\rvert_{u_s} = e^{-s}$, so by Theorem 7.4.1 it is a homeomorphism onto its image, a closed segment in the link that leaves $w_1$ and ends at the point $u_\infty$ with kernel $(y - c)$. For two different constants $c \ne c'$ the segments meet only at $w_1$: on the segment of $c'$ the function $y - c = (y - c') + (c' - c)$ has value $1$, while on the segment of $c$ it has value $e^{-s} < 1$ for $s > 0$.

(2) *The kernels are needed.* Let $\mathcal L^0 \subseteq \mathcal L(X, \pi)$ be the set of points with kernel zero, that is, the points over the generic point of $X$. The points $u_s$, $s < \infty$, lie in $\mathcal L^0$ and converge to $u_\infty \notin \mathcal L^0$ as $s \to \infty$. So $\mathcal L^0$ is not closed in the link. Since the link is Hausdorff, a compact subset of it is closed, so $\mathcal L^0$ is not compact. A space made only of valuations of $k(x, y)$, with the topology of pointwise convergence, has a family $u_s$ without a limit point in it as $s \to \infty$; the compactness of Theorem 7.4.1 is bought by adding the points with nonzero kernel. Here $u_\infty$ is the point $(\xi, e^{-\operatorname{ord}_x})$, where $\xi$ is the generic point of the line $\{y = c\}$ and $\operatorname{ord}_x$ is the order of vanishing at its point $(0, c)$.

(3) *No countable basis of neighbourhoods at $w_1$ when $k$ is uncountable.* Write $u_s^{(c)}$ for the points above, to show the dependence on $c$. Let $N_1, N_2, \dots$ be countably many neighbourhoods of $w_1$. By Corollary 7.4.3(2) each $N_n$ contains a basic open set $B_n \ni w_1$, defined by finitely many ideals $J$ of $k[x, y]$ with $V(J) \subseteq V(xy)$. Choose finitely many generators of each of these ideals, and let $F$ be the countable set of all nonzero generators so obtained. For $J = (f_1, \dots, f_m)$ and $w \in X^\beth$ we have $\lvert J\rvert_w = \max_l\lvert f_l\rvert_w$ by Proposition 7.1.6, since the $f_l$ generate every stalk of $J$. Write each $f \in F$ as $f = x^{m_f}g_f$ with $x \nmid g_f$; then $g_f(0, y)$ is a nonzero polynomial in $y$ and has finitely many roots. Since $k$ is uncountable, there is $c \in k^\times$ that is a root of none of the $g_f(0, y)$, $f \in F$. For this $c$ and every $f \in F$, the expansion of $g_f$ in $x$ and $y - c$ has the constant term $g_f(0, c) \ne 0$, so $\lvert g_f\rvert_{u_s^{(c)}} = 1$ and
$$\lvert f\rvert_{u_s^{(c)}} = e^{-m_f} = e^{-\operatorname{ord}_xf} = \lvert f\rvert_{w_1} \quad\text{for all } s \ge 0.$$
Hence $\lvert J\rvert_{u_1^{(c)}} = \lvert J\rvert_{w_1}$ for every ideal $J$ used to define the $B_n$, and $u_1^{(c)} \in B_n \subseteq N_n$ for all $n$. But $u_1^{(c)} \ne w_1$, so by the Hausdorff property there is a neighbourhood $N$ of $w_1$ that does not contain $u_1^{(c)}$, and no $N_n$ is contained in $N$. So $w_1$ has no countable basis of neighbourhoods, and the link of E6 is not first countable, hence not metrizable, when $k$ is uncountable.

**Figure 7.4.1 (a branch at an endpoint of the E6 segment).** Draw the skeleton of E6 as a horizontal segment from $w_0$ on the left to $w_1$ on the right, the points $w_a$ in between. At $w_1$ draw several segments leaving it, one for each of a few constants $c \in k^\times$. Each is parametrized by $s \in [0, \infty]$, starts at $u_0^{(c)} = w_1$, has its points $u_s^{(c)}$ with $0 < s < \infty$ marked as valuations centred at $(0, c)$, and ends at the tip $u_\infty^{(c)}$, the point with kernel $(y - c)$, drawn as a hollow dot. The points $u_s^{(c)}$ with $s > 0$ lie in the tube of the closed point $(0, c)$, which is open, and $w_1$ lies in its closure without belonging to it.

| $s$ | $\lvert x\rvert_{u_s}$ | $\lvert y\rvert_{u_s}$ | $\lvert y - c\rvert_{u_s}$ | kernel | centre |
|---|---|---|---|---|---|
| $0$ | $e^{-1}$ | $1$ | $1$ | $0$ | generic point of $\{x = 0\}$ |
| $0 < s < \infty$ | $e^{-1}$ | $1$ | $e^{-s}$ | $0$ | $(0, c)$ |
| $\infty$ | $e^{-1}$ | $1$ | $0$ | $(y - c)$ | $(0, c)$ |

The branches at $w_1$ are only part of the link near $w_1$: Section 7.5 shows that the fibre of the retraction over $w_1$ contains all of them, and describes the fibres over the other points of the skeleton.

The section has shown that the link of every pair is a compact Hausdorff space, that its topology is the weak topology of the values of ideals cosupported in the boundary, and that open covers have finite refinements by closed sets defined by finitely many such values. These are the facts that Part III uses. Section 7.5 computes the link of a pair whose boundary is a simple normal crossings divisor, where it retracts onto a finite polyhedral complex.
