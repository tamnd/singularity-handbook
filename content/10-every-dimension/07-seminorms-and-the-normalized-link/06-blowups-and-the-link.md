---
title: Blowups and the link
nodes: [SG0V10070Y, SG0V10070Z, SG0V100710, SG0V100711, SG0V100712, SG0V100713]
sources: [Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Blowups and the link

A blowup with centre in the boundary does not change the link. It changes the way we look at the link: the points stay where they are, and the blowup gives a new reduction map, which divides the link into finer tubes, and new functions, the local generators of the pulled back ideals, whose values give the values of ideals. This is the dictionary that Part III uses. A statement about a blowup of $X$ becomes a statement about values of ideals on one fixed compact space, and the sequence of blowups that a resolution produces becomes a sequence of finer and finer partitions of that space. This section sets up the dictionary. Divisors on models give the divisorial points. Blowups act on the link by homeomorphisms compatible with centres and values, and every point of the boundary of a model is a centre. For snc pairs, blowing up a stratum keeps the skeleton and subdivides it. Finally, the values on the link determine an ideal up to integral closure, so the link sees normalized blowups exactly. The section ends with E6 and E1 under their blowups.

Throughout, $(X, \pi)$ is a pair, and for a model $p \colon W \to X$ we identify $\mathcal L(W, \pi\mathcal O_W)$ with $\mathcal L(X, \pi)$ by Theorem 7.3.5; we write $w$ for a point of either.

### Divisorial points

**Definition 7.6.1 (divisorial point).** Let $p \colon W \to X$ be a model of $(X, \pi)$ and $E \subseteq V(\pi\mathcal O_W)$ a prime divisor of $W$ such that $W$ is normal at its generic point $\eta_E$, so that $\mathcal O_{W,\eta_E}$ is a discrete valuation ring with valuation $\operatorname{ord}_E$ on the function field of the component of $W$ containing $E$. The *divisorial point* of $E$ is
$$w_E = \exp\Big(-\frac{\operatorname{ord}_E}{\operatorname{ord}_E(\pi)}\Big),$$
where $\operatorname{ord}_E(\pi)$ is the order of a generator of $\pi\mathcal O_{W,\eta_E}$. A point of $\mathcal L(X, \pi)$ is *divisorial* if it is $w_E$ for some model and some such $E$.

Node: SG0V10070Y · Lean: `Singularity.LinkPoint.IsDivisorial`, `Singularity.LinkPoint.exists_isDivisorialPoint`

Lean: with `Singularity.LinkPoint.IsDivisorialPoint` on a model. That $w_E$ is a point of the link of $W$ centred at the generic point $\eta$ of $E$ is `Singularity.LinkPoint.exists_isDivisorialPoint`, with the seminorm $\exp(-\operatorname{ord}_E/c)$ as `Singularity.ordSeminorm`, and that its restriction is a divisorial point of $\mathcal L(X, \pi)$ with reduction $\eta$ is `Singularity.LinkPoint.exists_isDivisorial`. Both ask that $\pi$ be nonzero at $\eta$, which is $\operatorname{ord}_E(\pi) < \infty$. That $w_E$ is the only point of the link with its centre is `Singularity.LinkPoint.IsDivisorialPoint.eq_of_centre_eq`.

The integer $c = \operatorname{ord}_E(\pi)$ is at least $1$, because $\eta_E \in V(\pi\mathcal O_W)$, and finite, because $\pi\mathcal O_W$ is nonzero at the generic point of every component of $W$, which lies in the dense open set $p^{-1}(X \setminus V(\pi))$. The absolute value $e^{-\operatorname{ord}_E/c}$ is bounded on $\mathcal O_{W,\eta_E}$ with maximal ideal $\{\lvert\cdot\rvert < 1\}$, so by Propositions 7.1.4 and 7.1.5 it is a point of $W^\beth$ with centre $\eta_E$, and $\lvert\pi\mathcal O_W\rvert = e^{-1}$. So $w_E$ is a point of the link. Conversely $w_E$ is the only point of the link centred at $\eta_E$: such a point is a bounded seminorm on the discrete valuation ring $\mathcal O_{W,\eta_E}$ with the value $e^{-1/c}$ on a uniformizer, and Proposition 7.2.6 with one parameter shows it is $w_E$. So the tube of $\eta_E$ is the single point $w_E$.

*Examples.* (1) In E6, let $W = \operatorname{Bl}_0\mathbb A^2$ with exceptional line $E$. For $f \in k[x, y]$ of order $m$ at the origin, with leading form $f_m$, on the chart $y = xy_1$ we have $f(x, xy_1) = x^m(f_m(1, y_1) + xg)$ with $f_m(1, y_1) \ne 0$, so $\operatorname{ord}_E = \operatorname{ord}_0$, and $\operatorname{ord}_E(xy) = 2$. So $w_E = e^{-\operatorname{ord}_0/2} = w_{1/2}$, the midpoint of the skeleton. (2) For an snc pair, the vertex $\Phi_{D_i}(1/m_i)$ of the skeleton is $e^{-\operatorname{ord}_{D_i}/m_i} = w_{D_i}$, with $W = X$. (3) In E2b (Example 7.5.7) the vertex $\lvert\cdot\rvert_{(2,1)}$ is $w_{E_{(2,1)}}$, with $\operatorname{ord}_{E_{(2,1)}}(z) = 1$.

*Non-examples.* (1) The normalized E4, the point $w_{\sqrt2 - 1}$ of E6, is not divisorial: the value group of a divisorial point is $\frac1c\mathbb Z$, of rational rank one, while that of $w_{\sqrt2 - 1}$ is $\mathbb Z(\sqrt2 - 1) + \mathbb Z(2 - \sqrt2)$, of rational rank two (Theorem 7.2.3(3)). (2) A point with nonzero kernel, such as the point $u_\infty$ of Example 7.4.6, with kernel $(y - c)$, is not divisorial, since divisorial points have kernel zero.

### The action of a model

**Definition 7.6.2 (the action of a model on the link).** Let $p \colon W \to X$ be a model of $(X, \pi)$. The model acts on the link through the identification $\mathcal L(W, \pi\mathcal O_W) = \mathcal L(X, \pi)$ of Theorem 7.3.5 and the reduction map $\operatorname{red}_W \colon \mathcal L(X, \pi) \to W$ of Definition 7.3.3. The *tube partition* of $W$ is the partition of $\mathcal L(X, \pi)$ into the nonempty tubes $\operatorname{red}_W^{-1}(y)$, $y \in W$.

Node: SG0V10070Z · Lean: `Singularity.LinkPoint.reduction`, `Singularity.LinkPoint.reduction_eq_apply_reduction`

Lean: with `Singularity.LinkPoint.tubeOver` and `Singularity.LinkPoint.tubePartition`. For a model the tube of $y$ is the fibre $\operatorname{red}_W^{-1}(y)$, `Singularity.LinkPoint.mem_tubeOver_iff`.

If $q \colon W' \to W$ is a morphism with $p \circ q = p'$ for models $p$, $p'$, then
$$\operatorname{red}_W = q \circ \operatorname{red}_{W'}$$
on the link. Indeed, the unique lift of $w$ to $W'$ maps under $q^{\mathrm{an}}$ to a lift of $w$ to $W$, which is the unique one, and centres are functorial (the paragraph after Proposition 7.1.5). Hence each tube of $W$ is the union of the tubes of $W'$ over the points of its preimage: the tube partition of $W'$ refines that of $W$. Every model of $(X, \pi)$ that dominates $W$ refines the partition, and the link itself, with its topology and the values of all ideals, does not change.

*Example.* In E6 the tube partition of $X$ has three kinds of pieces: the tube of the origin, which is $r^{-1}(\{w_a : 0 < a < 1\})$, the tubes of the closed points of $D_1 \setminus O$ and $D_2 \setminus O$, and the tubes $\{w_1\}$ and $\{w_0\}$ of the generic points of $D_1$ and $D_2$. The blowup of the origin splits the tube of the origin into the point $w_{1/2}$ and the pieces listed in Example 7.6.7.

*Remark.* A proper morphism that is an isomorphism over a neighbourhood of $V(\pi)$ also leaves the link unchanged, even if it is not a model. For example, if $p \colon W \to X$ blows up a closed point $y \notin V(\pi)$, then $U = X \setminus \{y\}$ contains $V(\pi)$ and every point of the link has its centre in $V(\pi)$, so $\mathcal L(X, \pi) = \mathcal L(U, \pi)$ by Proposition 7.1.5(5), and in the same way $\mathcal L(W, \pi\mathcal O_W) = \mathcal L(p^{-1}U, \pi\mathcal O_W)$; the two are identified by $p$.

*Non-example.* A blowup whose centre meets $X \setminus V(\pi)$ in a set of positive dimension changes the link. Let $X = \mathbb A^3_k = \operatorname{Spec}k[x, y, z]$, $\pi = (x)$, and $W = \operatorname{Bl}_CX$ for the line $C = \{y = z = 0\}$, which is not contained in $V(\pi)$. The point $w = (\eta_C, f \mapsto e^{-\operatorname{ord}_xf(x, 0, 0)})$ lies in $\mathcal L(X, \pi)$: its centre is the origin. On the chart $y = zt$ of $W$, with coordinates $x, z, t$, the exceptional divisor is $\{z = 0\}$, and for every $s \ge 0$ the Gauss seminorm $\lvert\sum c_{pq}x^pt^q\rvert = \max_{c_{pq} \ne 0}e^{-p - sq}$ on $k[x, z, t]/(z) = k[x, t]$ (Theorem 7.2.4) defines a point of $W^\beth$ with $\lvert x\rvert = e^{-1}$. Each of them maps to $w$, since $f(x, y, z) \mapsto f(x, 0, 0)$ under $y = zt$, $z = 0$. So $p^{\mathrm{an}}$ is not injective on $\mathcal L(W, \pi\mathcal O_W)$, and $W$ is not a model.

### Blowups

**Theorem 7.6.3 (blowups act by homeomorphisms).** Let $J$ be a coherent ideal on $X$ with $V(J) \subseteq V(\pi)$, and let $p \colon W \to X$ be $\operatorname{Bl}_JX$ or $\operatorname{Bl}^\nu_JX$.

1. $p$ is a model of $(X, \pi)$, and $p^{\mathrm{an}}$ restricts to a homeomorphism $\mathcal L(W, \pi\mathcal O_W) \to \mathcal L(X, \pi)$.
2. $p(\operatorname{red}_W(w)) = \operatorname{red}_X(w)$ for every $w$ in the link.
3. $\lvert J'\mathcal O_W\rvert_w = \lvert J'\rvert_w$ for every coherent ideal $J'$ on $X$ and every $w$ in the link.

Parts (2) and (3) hold for every model.

Node: SG0V100710 · Lean: `Singularity.IsPair.link_of_isBlowup`, `Singularity.IsPair.link_of_isNormalizedBlowup`

Lean: for the blowup, `Singularity.IsPair.link_of_isBlowup`, and for the normalized blowup, `Singularity.IsPair.link_of_isNormalizedBlowup`: $p$ is a model, the restriction map of links is a homeomorphism, $p(\operatorname{red}_W(w)) = \operatorname{red}_X(w)$ and $\lvert J'\mathcal O_W\rvert_w = \lvert J'\rvert_w$. The last two statements for every model are `Singularity.IsPair.link_of_isModel`.

*Proof.* (1) By the paragraph after Definition 7.3.1, $\operatorname{Bl}_JX$ and $\operatorname{Bl}^\nu_JX$ are models when $V(J) \subseteq V(\pi)$. Theorem 7.3.5(3) gives the homeomorphism. (2) This is the functoriality of centres stated after Definition 7.3.3. (3) Let $x = \operatorname{red}_X(w)$ and $y = \operatorname{red}_W(w)$, so $p(y) = x$ by (2), and let $f_1, \dots, f_m$ generate $J'_x$. Their pullbacks generate $(J'\mathcal O_W)_y$, and $\lvert p^*f_l\rvert_w = \lvert f_l\rvert_w$ by the definition of $p^{\mathrm{an}}$ (the paragraph after Proposition 7.1.5). Taking the maximum over $l$ gives (3). Only (2) and the identification of links were used, so (2) and (3) hold for every model. $\square$

**Proposition 7.6.4 (centres are reached).** Let $p \colon W \to X$ be a model of $(X, \pi)$.

1. $\operatorname{red}_W(\mathcal L(X, \pi)) = p^{-1}(V(\pi))$: every point of the boundary of $W$ is the centre of a point of the link.
2. If $J$ is a coherent ideal on $X$ such that $J\mathcal O_W$ is invertible, for instance $W = \operatorname{Bl}_JX$ or $\operatorname{Bl}^\nu_JX$, and $w$ is a point of the link with $J\mathcal O_{W,\operatorname{red}_W(w)} = (g)$, then $\lvert J\rvert_w = \lvert g\rvert_w$.

Node: SG0V100711 · Lean: `Singularity.LinkPoint.range_reduction`

Lean: from A.1.16, which Lean proves as `Singularity.exists_dominating_isDiscreteValuationRing`. The second claim is `Singularity.LinkPoint.idealNorm_comap_eq_of_stalkIdeal_eq_span`, with no hypothesis.

*Proof.* (1) The pair condition holds for $(W, \pi\mathcal O_W)$: $W$ is reduced, separated and of finite type over $k$, being proper over $X$; $V(\pi\mathcal O_W) = p^{-1}(V(\pi))$ is nowhere dense, since its complement $p^{-1}(X \setminus V(\pi))$ is dense; and the singular locus of $W$ is contained in $p^{-1}(V(\pi))$, since $p^{-1}(X \setminus V(\pi)) \cong X \setminus V(\pi)$ is regular. Proposition 7.3.6(4) applied to this pair gives $\operatorname{red}_W(\mathcal L(W, \pi\mathcal O_W)) = V(\pi\mathcal O_W)$. (2) By Theorem 7.6.3(3), $\lvert J\rvert_w = \lvert J\mathcal O_W\rvert_w$, and the latter is $\lvert g\rvert_w$ by Proposition 7.1.6. The ideal $J\mathcal O_W$ is invertible on $\operatorname{Bl}_JX$ by the universal property of the blowup, and on $\operatorname{Bl}^\nu_JX$ as the pullback of an invertible ideal. $\square$

Part (2) is the form in which blowups enter Part III: after the blowup of $J$, the value of $J$ at a point of the link is the value of a single function at its centre, and the tube partition of $\operatorname{Bl}_JX$ is the coarsest one on whose pieces this holds with one function per piece.

### Blowing up a stratum

For an snc pair we can now compare the skeleta of $X$ and of the blowup of a stratum. The blowup changes the cell structure but not the skeleton or the retraction.

**Proposition 7.6.5 (blowing up a stratum subdivides the skeleton).** Let $(X, \pi)$ be an snc pair, $S$ a stratum with $T = T(S)$ of size $s \ge 2$, and $\rho \colon W = \operatorname{Bl}_SX \to X$, with exceptional divisor $E = \rho^{-1}(S)$.

1. $W$ is a model of $(X, \pi)$, $(W, \pi\mathcal O_W)$ is an snc pair whose components are the strict transforms $D_i'$ of the $D_i$ and $E$, the divisor $E$ is irreducible, and $m_{D_i'} = m_i$ and $m_E = \sum_{i \in T}m_i$.
2. Under the identification of links, $r_W = r_X$. In particular $\operatorname{Sk}(W, \pi\mathcal O_W) = \operatorname{Sk}(X, \pi)$.
3. $w_E = \Phi_S(b)$, where $b_i = 1/m_E$ for $i \in T$. For a stratum $S''$ of $X$ contained in $S$ and $i_0 \in T$, let $C_{i_0} = \{\alpha \in \Delta_{S''} : \alpha_{i_0} = \min_{i \in T}\alpha_i\}$; it is the cone with vertex $b$ over the face $\{\alpha_{i_0} = 0\}$ of $\Delta_{S''}$, and $\Phi_{S''}(C_{i_0})$ is a cell $\Phi'_{S'}(\Delta'_{S'})$ of $W$, the identification of $C_{i_0}$ with $\Delta'_{S'}$ being linear. Cells of strata not contained in $S$ are cells of $W$. So the cell decomposition of the skeleton given by $W$ is the star subdivision of that given by $X$ at $w_E$.

Node: SG0V100712 · Lean: `Singularity.StratumBlowupSubdivides`

Lean: stated, not proved. The local computation of the proof on a chart of the blowup of $S$ is `Singularity.exists_isRegularSystemOfParameters_stratumChartCoord`: at a prime of the chart, the local ring is regular, and those of $z_1$, the $z_j/z_1$ and the $z_i$ with $i > s$ that lie in the prime are part of one regular system of parameters. The local rings of the blowup are local rings of its charts $R[I/z_j]$, `Singularity.IsBlowup.exists_isLocalization_stalk`, and these are local rings of charts over the local ring $R$ of the point below, `Singularity.exists_isLocalization_idealChart_span`. At a point of $S$ the ideal of $S$ is generated by part of a regular system of parameters, `Singularity.IsLocalEquations.stalkIdeal_componentIdeal_of_isStratumPoint`. The star subdivision of the cells is not stated.

Here $\Phi'$ and $\Delta'$ denote the cells of $W$, and $r_X$, $r_W$ the two retractions.

*Proof.* (1) By Proposition 6.3.7(2), $W$ is regular and $\rho^{-1}(D)$ is an snc divisor. Since $S \subseteq V(\pi)$, $W$ is a model (Theorem 7.6.3(1) with $J = I_S$), and $\pi\mathcal O_W$ is invertible with support $\rho^{-1}(D)$. Let $y \in S$ and let $z_1, \dots, z_d$ be parameters at $y$ as in Definition 6.3.1, numbered so that $I_{D_i,y} = (z_i)$ for $i \in T = \{1, \dots, s\}$ and for the other components through $y$, $s < i \le r$. On the chart $B = R[T_2, \dots, T_s]$, $T_j = z_j/z_1$, of the proof of Proposition 6.3.7, we have $E = \{z_1 = 0\}$, $D_j' = \{T_j = 0\}$ for $2 \le j \le s$ and $D_i' = \{z_i = 0\}$ for $s < i \le r$, and
$$\pi = \Big(\prod_{i \le r}z_i^{m_i}\Big) = \Big(z_1^{m_1 + \dots + m_s}\prod_{2 \le j \le s}T_j^{m_j}\prod_{s < i \le r}z_i^{m_i}\Big).$$
This gives the multiplicities. On an open set $U$ of $X$ on which $I_S$ is generated by $z_1, \dots, z_s$, a regular sequence, $E \cap \rho^{-1}(U) = \operatorname{Proj}(\bigoplus_nI_S^n/I_S^{n + 1}) = \mathbb P^{s-1}_{S \cap U}$, since the associated graded ring of a regular sequence is a polynomial ring [Mat, Theorem 16.2]. So $E$ is covered by irreducible open sets, each containing the generic point of the fibre $\mathbb P^{s-1}_{\kappa(\eta_S)}$ over $\eta_S$, and $E$ is irreducible.

(2) Let $w$ be in the link, $x = \operatorname{red}_X(w)$ and $y' = \operatorname{red}_W(w)$, and put $u = r_X(w)$ and $u' = r_W(w)$. We show $u = u'$.

*Case 1: $x \notin S$.* Then $\rho$ is an isomorphism over a neighbourhood of $x$, and $\eta_{S_x} \notin S$ (otherwise $x \in S_x \subseteq S$). The components of $\rho^{-1}(D)$ through $y'$ are the strict transforms of the $D_i$ through $x$, with the same local equations, and the stratum of $W$ through $y'$ has generic point $\rho^{-1}(\eta_{S_x})$, with the same local ring. So $u' = u$.

*Case 2: $x \in S$.* Take parameters $z_1, \dots, z_d$ of $R = \mathcal O_{X,x}$ as in (1), now with $T_x = \{1, \dots, r\} \supseteq T$, and put $\alpha_i = \alpha_i(w) > 0$ for $i \le r$. Renumbering within $T$, we may assume $\alpha_1 = \min_{i \in T}\alpha_i$. Let $J_1 = \{j \in T : \alpha_j > \alpha_1\}$ and $J_0 = T \setminus (J_1 \cup \{1\})$. Since $\lvert z_1\rvert_w > 0$, $w$ extends to $R[z_1^{-1}]$, and on the chart $B = R[T_2, \dots, T_s] \subseteq R[z_1^{-1}]$ it has $\lvert T_j\rvert_w = e^{-(\alpha_j - \alpha_1)} \le 1$; so $w$ is bounded on $B$, and by uniqueness of lifts (Theorem 7.3.5(1)) it is the lift of $w$ to $W$. Hence $y'$ is the point of $\operatorname{Spec}B$ with prime $\mathfrak P = \{g \in B : \lvert g\rvert_w < 1\}$, and $\mathcal O_{W,y'} = B_{\mathfrak P}$, blowups commuting with flat base change. The prime $\mathfrak P$ contains $z_1$, $T_j$ for $j \in J_1$, and $z_i$ for $s < i \le r$, and not $T_j$ for $j \in J_0$. So the components of $\rho^{-1}(D)$ through $y'$ are $E$, $D_j'$ for $j \in J_1$ and $D_i'$ for $s < i \le r$, with equations $z_1$, $T_j$, $z_i$, which by Step 3 of the proof of Proposition 6.3.7 are part of a regular system of parameters of $\mathcal O_{W,y'}$. Their values at $w$ give the coordinates
$$\alpha'_E = \alpha_1, \qquad \alpha'_j = \alpha_j - \alpha_1 \ (j \in J_1), \qquad \alpha'_i = \alpha_i \ (s < i \le r),$$
and $u'$ is the monomial point with these weights, which restricts on $\mathcal O_{W,y'}$ to the monomial seminorm with these weights and weight $0$ on the remaining parameters (proof of Theorem 7.5.3(3)).

(a) $u' \le u$ on $R$. The point $u'$ is bounded on $\mathcal O_{W,y'} \supseteq R$. Its values are $\lvert z_1\rvert_{u'} = e^{-\alpha_1}$; $\lvert z_j\rvert_{u'} = \lvert z_1\rvert_{u'}\lvert T_j\rvert_{u'} = e^{-\alpha_j}$ for $j \in J_1$; $\lvert z_j\rvert_{u'} = e^{-\alpha_1} = e^{-\alpha_j}$ for $j \in J_0$, since $T_j$ is a unit at $y'$; $\lvert z_i\rvert_{u'} = e^{-\alpha_i}$ for $s < i \le r$; and $\lvert z_i\rvert_{u'} \le 1$ for $i > r$. By the inequality proved at the start of the proof of Theorem 7.5.3(3), $\lvert f\rvert_{u'} \le \lvert f\rvert_u$ for $f \in R$.

(b) $u \le u'$ on $\mathcal O_{W,y'}$. First, $u$ is bounded on $\mathcal O_{W,y'}$. Since $\lvert z_1\rvert_u = e^{-\alpha_1} > 0$ and $\lvert T_j\rvert_u = e^{-(\alpha_j - \alpha_1)} \le 1$, $u$ is bounded on $B$. For $g \in B$ write $g = \tilde g/z_1^n$ with $\tilde g \in R$; by Theorem 7.5.3(3), $\lvert g\rvert_w = \lvert\tilde g\rvert_we^{n\alpha_1} \le \lvert\tilde g\rvert_ue^{n\alpha_1} = \lvert g\rvert_u$. So $\lvert g\rvert_u < 1$ implies $g \in \mathfrak P$: the elements of $B \setminus \mathfrak P$ have value $1$ at $u$, and $u$ is bounded on $B_{\mathfrak P} = \mathcal O_{W,y'}$. Its values on the boundary parameters at $y'$ are $\lvert z_1\rvert_u = e^{-\alpha'_E}$, $\lvert T_j\rvert_u = e^{-\alpha'_j}$ and $\lvert z_i\rvert_u = e^{-\alpha'_i}$, and on the other parameters at most $1$. The same inequality, now on $\mathcal O_{W,y'}$, gives $\lvert g\rvert_u \le \lvert g\rvert_{u'}$ for $g \in \mathcal O_{W,y'}$.

By (a) and (b), $u$ and $u'$ agree on $R$. Both are absolute values on the function field, which is the fraction field of $R$, so $u = u'$. Hence $r_W = r_X$, and $\operatorname{Sk}(W, \pi\mathcal O_W) = r_W(\mathcal L) = r_X(\mathcal L) = \operatorname{Sk}(X, \pi)$.

(3) The point $w_E$ is the vertex $\Phi'_E(1/m_E)$ of the skeleton of $W$ (Example (2) after Definition 7.6.1). Its centre on $X$ is $\rho(\eta_E) = \eta_S$, and $\alpha_i(w_E) = \operatorname{ord}_E(z_i)/m_E = 1/m_E$ for $i \in T$, since $z_i = z_1T_i$ with $T_i$ a unit at $\eta_E$. So $w_E = r_W(w_E) = r_X(w_E) = \Phi_S(b)$ by (2).

Let $S'' \subseteq S$ be a stratum, so $T(S'') \supseteq T$, and fix $i_0 \in T$. For $\alpha \in C_{i_0}$ put $\mu = m_E\alpha_{i_0} \in [0, 1]$; if $\mu < 1$, then $\varphi = (\alpha - \mu b)/(1 - \mu)$ lies in $\Delta_{S''}$ and has $\varphi_{i_0} = 0$, and conversely $\mu b + (1 - \mu)\varphi \in C_{i_0}$ for every such $\varphi$ and $\mu \in [0, 1]$. So $C_{i_0}$ is the cone from $b$ over the face $\{\alpha_{i_0} = 0\}$, and the $C_{i_0}$, $i_0 \in T$, cover $\Delta_{S''}$. Apply case 2 of (2) at the point $x = \eta_{S''}$, where $T_x = T(S'')$, with the chart of $z_{i_0}$. The prime $(z_{i_0}, T_j \ (j \in T \setminus \{i_0\}), z_i \ (i \in T(S'') \setminus T))$ of this chart has residue ring $\kappa(\eta_{S''})$, so it is a point of $W$ at which $\lvert T(S'')\rvert$ components meet in codimension $\lvert T(S'')\rvert$; it is the generic point of a stratum $S'$ of $W$. For $\alpha$ in $C_{i_0}$ with all coordinates positive, case 2 shows that $\Phi_{S''}(\alpha) = r_X(\Phi_{S''}(\alpha)) = r_W(\Phi_{S''}(\alpha))$ is $\Phi'_{S'}(\alpha')$, where $\alpha'_E = \alpha_{i_0}$, $\alpha'_j = \alpha_j - \alpha_{i_0}$ for $j \in T \setminus \{i_0\}$ and $\alpha'_i = \alpha_i$ for $i \in T(S'') \setminus T$, after the face relation on $W$ when some $\alpha'_j$ vanish. The map $\alpha \mapsto \alpha'$ is linear, with inverse $\alpha_{i_0} = \alpha'_E$, $\alpha_j = \alpha'_j + \alpha'_E$, $\alpha_i = \alpha'_i$, and maps $C_{i_0}$ onto $\Delta'_{S'}$, as the computation of $\sum m'\alpha'$ in case 2 shows. Both sides are continuous in $\alpha$ by Theorem 7.5.3(1), so the equality extends from the dense subset of $C_{i_0}$ with positive coordinates to all of $C_{i_0}$. For a stratum $S''$ not contained in $S$, $\eta_{S''} \notin S$, and as in case 1 the cell of $S''$ is the cell of the stratum of $W$ with generic point $\rho^{-1}(\eta_{S''})$. Every stratum of $W$ arises in one of these two ways or as a face of one, according as its generic point lies over $X \setminus S$ or over $S$. $\square$

The case $s = 1$ is excluded because then $S$ is a component $D_i$, the blowup is an isomorphism, and nothing changes. Proposition 7.6.5 is the reason why the skeleton of an snc model is not an invariant of the pair: each blowup of a stratum adds the vertex $w_E$ and subdivides, while the union of the cells stays the same. Exercise 7.8.15 works it out for $\operatorname{Bl}_0\mathbb A^3$ with $\pi = (xyz)$.

### What the link sees

The values of an ideal on the link determine the ideal up to integral closure. This is how statements about normalized blowups, which depend only on integral closures (Section 6.2), are translated into statements on the link.

**Proposition 7.6.6 (normalized blowups are seen by the link).** Let $(X, \pi)$ be a pair with $X$ integral, and let $I$, $J$ be coherent ideals with $V(I), V(J) \subseteq V(\pi)$. If $\lvert I\rvert_w = \lvert J\rvert_w$ for every $w \in \mathcal L(X, \pi)$, then $\bar I = \bar J$ and $\operatorname{Bl}^\nu_IX \cong \operatorname{Bl}^\nu_JX$ over $X$. Conversely, if $\bar I = \bar J$ then $\lvert I\rvert = \lvert J\rvert$ on the link.

Node: SG0V100713 · Lean: `Singularity.IsPair.exists_iso_of_idealNorm_eq`

Lean: from A.1.16, which Lean proves as `Singularity.exists_dominating_isDiscreteValuationRing`; the integral closures agree by `Singularity.IsPair.isIntegralOverIdeal_of_idealNorm_eq`. The converse is `Singularity.BethPoint.idealNorm_eq_of_isIntegralOverIdeal`, with no hypothesis.

*Proof.* Let $K$ be the function field of $X$, $x \in X$, and $v$ a discrete valuation of $K$ whose valuation ring dominates $\mathcal O_{X,x}$. If $x \notin V(\pi)$, then $I_x = J_x = \mathcal O_{X,x}$ and $v(I_x) = v(J_x) = 0$. If $x \in V(\pi)$, then $\pi_x \subseteq \mathfrak m_x$ and $\pi_x \ne 0$, since $V(\pi)$ is nowhere dense in the integral scheme $X$, so $c = v(\pi_x) = \min_lv(\pi_l)$ over generators of $\pi_x$ lies in $(0, \infty)$. The absolute value $w = e^{-v/c}$ is a point of $X^{\mathrm{an}}$ over the generic point (Proposition 7.1.4); it is bounded on $\mathcal O_{X,x}$ with $\mathfrak m_x = \{\lvert\cdot\rvert_w < 1\}$, because $v$ dominates $\mathcal O_{X,x}$, so its centre is $x$ by Proposition 7.1.5; and $\lvert\pi\rvert_w = e^{-1}$. So $w$ lies in the link, and $e^{-v(I_x)/c} = \lvert I\rvert_w = \lvert J\rvert_w = e^{-v(J_x)/c}$. Hence $v(I_x) = v(J_x)$ for all $x$ and $v$, and Corollary 6.2.7 gives $\bar I = \bar J$. Since $X$ is of finite type over $k$, it is quasi-excellent (Theorem 6.2.4), and Corollary 6.2.7 also gives $\operatorname{Bl}^\nu_IX \cong \operatorname{Bl}^\nu_JX$. The converse is Proposition 7.1.6(3). $\square$

Only the points of the link over the generic point, and among them only the divisorial ones up to scaling, are used in the proof; the other points carry no further information about integral closures. They are needed for compactness (Section 7.4).

### Two examples

**Example 7.6.7 (E6 and E1 under blowups).** (1) *E6.* Let $W = \operatorname{Bl}_0\mathbb A^2$ and $\pi = (xy)$. On the chart $y = xy_1$, with coordinates $(x, y_1)$, $\pi\mathcal O_W = (x^2y_1)$: the components are $E = \{x = 0\}$ with $m_E = 2$ and the strict transform $D_2' = \{y_1 = 0\}$ of the $x$-axis with $m = 1$. A monomial point with weights $\alpha_E$, $\alpha'$ in $(x, y_1)$ and $2\alpha_E + \alpha' = 1$ has $\lvert x\rvert = e^{-\alpha_E}$ and $\lvert y\rvert = \lvert x\rvert\lvert y_1\rvert = e^{-(\alpha_E + \alpha')}$, so it is $w_a$ with $a = \alpha_E \in [0, 1/2]$. The chart $x = x_1y$ gives $a \in [1/2, 1]$ in the same way. So the skeleton of $W$ is the segment $\{w_a\}$, now with three vertices $w_0$, $w_{1/2} = w_E$, $w_1$, as Proposition 7.6.5 predicts with $m_E = 1 + 1$ and $b = (1/2, 1/2)$. The tube of the origin of $X$ splits into: the point $w_{1/2}$, the tube of $\eta_E$; the tube $r^{-1}(\{w_a : 0 < a < 1/2\})$ of the origin of the chart $(x, y_1)$, since a point is centred there if and only if $\lvert x\rvert < 1$ and $\lvert y_1\rvert = e^{-(1 - 2a)} < 1$; the tube $r^{-1}(\{w_a : 1/2 < a < 1\})$ of the origin of the other chart; and, for each other closed point $q$ of $E$, the open set $B_q$ of Example 7.5.6(6) for $a = 1/2$, where $v = y/x = y_1$ is the coordinate on $E$.

(2) *E1.* Let $X = \mathbb A^2_k$ with $\pi = (x, y)$, so that $\mathcal L(X, \pi)$ is the space of Example (2) after Definition 7.3.2, containing the valuative tree. The three point blowups of Example 1.2.11 that resolve the cusp $C = \{y^2 = x^3\}$ are models, each blowing up a closed point of the boundary of the previous one, and compositions of models are models. In the charts of Example 1.2.11 they are $y = xy_1$, then $x = y_1x_2$, then $x_2 = y_1x_3$, with exceptional divisors $E_1 = \{x = 0\}$ in the coordinates $(x, y_1)$, $E_2 = \{y_1 = 0\}$ in $(x_2, y_1)$ and $E_3 = \{y_1 = 0\}$ in $(y_1, x_3)$, and the strict transform of the cusp is $C' = \{x_3 = 1\}$. We compute the divisorial points.

- In $(x, y_1)$ a monomial $x^py^q$ is $x^{p + q}y_1^q$, so $\operatorname{ord}_{E_1}(x^py^q) = p + q$ and $\operatorname{ord}_{E_1} = \operatorname{ord}_0$, the monomial valuation with weights $(1, 1)$.
- In $(x_2, y_1)$, with $x = y_1x_2$ and $y = y_1^2x_2$, $x^py^q = y_1^{p + 2q}x_2^{p + q}$. The exponent map $(p, q) \mapsto (p + 2q, p + q)$ has determinant $-1$, so no terms of a polynomial cancel, and $\operatorname{ord}_{E_2}$ is the monomial valuation with weights $(1, 2)$.
- In $(y_1, x_3)$, with $x = y_1^2x_3$ and $y = y_1^3x_3$, $x^py^q = y_1^{2p + 3q}x_3^{p + q}$, the exponent map has determinant $-1$, and $\operatorname{ord}_{E_3}$ is the monomial valuation with weights $(2, 3)$.

Their values on $\pi$ are $\min(1, 1) = 1$, $\min(1, 2) = 1$ and $\min(2, 3) = 2$, so the divisorial points are the monomial points $\lvert\cdot\rvert_{1,1}$, $\lvert\cdot\rvert_{1,2}$ and $\lvert\cdot\rvert_{1,3/2}$ in $(x, y)$. The cusp point $\lvert f\rvert_C = e^{-\operatorname{ord}_tf(t^2, t^3)/2}$ of Example 7.2.8 lies in the link, with $\lvert x\rvert_C = e^{-1}$ and $\lvert y\rvert_C = e^{-3/2}$. By Proposition 7.2.5, $\lvert\cdot\rvert_C \le \lvert\cdot\rvert_{1,3/2}$, with strict inequality at $y^2 - x^3$, where the left side is $0$ and the right side is $e^{-3}$. The centres separate the two points only at the last step. On the first model both are centred at the origin of $(x, y_1)$, since $\lvert y_1\rvert = \lvert y\rvert/\lvert x\rvert = e^{-1/2} < 1$ for both. On the second both are centred at the origin of $(x_2, y_1)$, since $\lvert x_2\rvert = \lvert x\rvert/\lvert y_1\rvert = e^{-1/2}$. On the third, $\lvert x_3\rvert = \lvert x_2\rvert/\lvert y_1\rvert = 1$ for both; the point $w_{E_3}$ is centred at $\eta_{E_3}$, so $\lvert 1 - x_3\rvert_{w_{E_3}} = 1$, while $x_3 = x^3/y^2$ maps to $t^6/t^6 = 1$ under $x = t^2$, $y = t^3$, so $\lvert 1 - x_3\rvert_C = 0$ and the cusp point is centred at the point $E_3 \cap C'$. The three blowups make the boundary together with the strict transform snc, but in the link the cusp point stays a point with nonzero kernel, attached below $w_{E_3}$.

**Figure 7.6.1 (blowing up the origin in E6).** Two copies of the skeleton segment from $w_0$ to $w_1$, one above the other. The upper copy, for $X$, has one cell, the whole segment, and the tube of the origin shaded over the open segment. The lower copy, for $\operatorname{Bl}_0\mathbb A^2$, has the new vertex $w_{1/2} = w_E$ marked; the shading over $(0, 1/2)$ and over $(1/2, 1)$ is labelled by the two chart origins, and a few branches $B_q$ hang from $w_{1/2}$, labelled by the points $y_1 = c$ of $E$.

**Figure 7.6.2 (E1 on the valuative tree).** A tree with root $\lvert\cdot\rvert_{1,1} = w_{E_1}$. From the root a segment of monomial points $\lvert\cdot\rvert_{1,s}$ goes up with $s$ increasing from $1$, passing $\lvert\cdot\rvert_{1,3/2} = w_{E_3}$ and $\lvert\cdot\rvert_{1,2} = w_{E_2}$, and ending at the point with kernel $(y)$ when $s = \infty$. At $w_{E_3}$ a short branch leaves the segment and ends at the cusp point $\lvert\cdot\rvert_C$, drawn as a hollow dot. Mark each divisorial point with its divisor.

| point | weights on $(x, y)$ | value on $\pi = (x, y)$ | centre on the third model |
|---|---|---|---|
| $w_{E_1}$ | $(1, 1)$ | $e^{-1}$ | generic point of $E_1'$ |
| $w_{E_2}$ | $(1, 2)$ | $e^{-1}$ | generic point of $E_2'$ |
| $w_{E_3}$ | $(1, 3/2)$ | $e^{-1}$ | generic point of $E_3$ |
| cusp point | not monomial | $e^{-1}$ | $E_3 \cap C'$ |

The section has shown that blowups with centre in the boundary act on the link by homeomorphisms that keep values and refine centres, that every point of the boundary of a model is a centre, that blowing up a stratum of an snc pair keeps the skeleton and the retraction and subdivides the cells, and that the link determines ideals up to integral closure, hence normalized blowups. Part III builds on exactly these facts: the patching theorem of Chapter 10 works on the compact link of Section 7.4, and the blowups it produces are read through Theorem 7.6.3 and Proposition 7.6.4.
