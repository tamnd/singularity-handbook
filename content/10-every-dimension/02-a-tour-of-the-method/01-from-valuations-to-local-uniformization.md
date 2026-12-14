---
title: From valuations to local uniformization
nodes: [SG0V100201, SG0V100202, SG0V100208]
sources: [Zar40, Zar44, Zar44b, Har, Mat, Stacks, Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## From valuations to local uniformization

Resolution of singularities asks for one regular model of a scheme, and this is a global question: the model must be regular at every one of its points at once. Zariski's idea was to split the question into many small ones. A valuation of the function field sees only one point of each model, its centre, so one can ask for a model on which this single point is regular. This local question is easier, and Zariski answered it in characteristic zero in every dimension [Zar40]. The second half of his programme is to put the local answers together. Since the space of all valuations is quasi-compact, finitely many local answers suffice, and the task is to combine finitely many models, each good near some valuations, into one model that is good everywhere. This section explains the first half and computes, in the smallest possible example, why the second half is where the difficulty lies.

### Centres and local uniformization

Throughout the section $k$ is a field, $X$ is an integral separated scheme of finite type over $k$ with function field $K$, and a valuation of $K$ means a valuation $v$ of $K$ that is trivial on $k$, with valuation ring $\mathcal O_v$ and maximal ideal $\mathfrak m_v$. The local rings $\mathcal O_{X,x}$ are subrings of $K$. We want to attach to $v$ a point of $X$ in the same way as a point of a curve is attached to the order of vanishing at that point: the point at which the functions of nonnegative value are regular and the functions of positive value vanish.

**Definition 2.1.1 (centre, local uniformization).** Let $v$ be a valuation of $K$. A point $x \in X$ is a *centre* of $v$ on $X$ if $\mathcal O_{X,x} \subseteq \mathcal O_v$ and $\mathfrak m_v \cap \mathcal O_{X,x} = \mathfrak m_x$, that is, if $\mathcal O_v$ dominates $\mathcal O_{X,x}$. We say that $v$ is *uniformized* on a proper birational morphism $X' \to X$, with $X'$ integral, if $v$ has a centre on $X'$ and this centre is a regular point of $X'$. *Local uniformization* of $v$ on $X$ is a proper birational morphism $X' \to X$ on which $v$ is uniformized.

Node: SG0V100201 · Lean: none

Because $X$ is separated, $v$ has at most one centre on $X$, and if $X$ is proper over $k$ it has exactly one [Har, Exercise II.4.5]; Section 4.2 proves both facts. The definition is the form, for one model, of the local uniformization of Section 1.5, which asks for a regular local ring of some model dominated by $\mathcal O_v$.

*Example.* Let $X = \operatorname{Spec}k[x, y]$, let $Y = \operatorname{Bl}_0X$ with exceptional line $E$, and let $v = \operatorname{ord}_E$ be the order of vanishing along $E$. On the chart of $Y$ with coordinates $x, y_1$ and $y = xy_1$, the line $E$ is $V(x)$, and $v(x) = 1$, $v(y_1) = 0$. The centre of $v$ on $X$ is the origin, a regular point, and the centre on $Y$ is the generic point of $E$, also regular: here $v$ is uniformized already on $X$.

*Non-examples.* The valuation $v = -\deg$ of $k(x)$ has no centre on $\mathbb A^1_k = \operatorname{Spec}k[x]$, because $v(x) = -1 < 0$, so $k[x] \not\subseteq \mathcal O_v$; on $\mathbb P^1_k$ its centre is the point at infinity. For a valuation whose centre exists but is singular, let $X$ be the surface of Example 2.5.1 and $v$ the order of vanishing along the reduced exceptional curve of $\operatorname{Bl}_0X$. Its centre on $X$ is the origin, which is a singular point, so $v$ is not uniformized on $X$; it is uniformized on $\operatorname{Bl}_0 X$, where its centre is the generic point of a curve along which $\operatorname{Bl}_0X$ is regular.

The set of all valuations is the stage on which Zariski's programme is played. Its topology is chosen so that the set of valuations with a centre on a given affine model, at which a given finite set of functions is regular, is open.

**Definition 2.1.2 (Zariski-Riemann space).** The *Zariski-Riemann space* $\operatorname{ZR}(K/k)$ is the set of valuation rings $\mathcal O$ of $K$ with $k \subseteq \mathcal O$, with the topology whose basic open sets are $U(a_1, \dots, a_m) = \{\mathcal O : a_1, \dots, a_m \in \mathcal O\}$ for finite subsets $\{a_1, \dots, a_m\}$ of $K$.

Node: SG0V100202 · Lean: none

The basic open sets are closed under finite intersections, since $U(a_1, \dots, a_m) \cap U(b_1, \dots, b_l) = U(a_1, \dots, a_m, b_1, \dots, b_l)$. If $A = k[a_1, \dots, a_m] \subseteq K$, then $U(a_1, \dots, a_m)$ is the set of valuation rings that contain $A$, that is, the set of valuations that have a centre on $\operatorname{Spec}A$. The full treatment, with the topology described through the models of $K$, is Section 4.2.

*Example.* Let $k$ be algebraically closed and $K = k(x)$. Every valuation ring of $K$ containing $k$ is either $K$ itself (the trivial valuation) or the local ring of $\mathbb P^1_k$ at a closed point, because a nontrivial one contains $k[x]$ or $k[x^{-1}]$ and is then the localization at a maximal ideal. So $\operatorname{ZR}(k(x)/k)$ is in bijection with the points of $\mathbb P^1_k$, the trivial valuation corresponding to the generic point, and the basic open sets $U(a_1, \dots, a_m)$ are the open sets of $\mathbb P^1_k$ on which $a_1, \dots, a_m$ are regular.

*Non-example.* Let $k = \mathbb F_p(t)$ and $K = k(x)$. The Gauss extension of the $t$-adic valuation, $v(\sum_i c_ix^i) = \min_i v_t(c_i)$, is a valuation of $K$ whose ring does not contain $k$, since $v(t^{-1}) = -1$. It is not a point of $\operatorname{ZR}(K/k)$. The condition $k \subseteq \mathcal O$ is what ties the space to models of finite type over $k$.

Zariski proved that $\operatorname{ZR}(K/k)$ is quasi-compact [Zar44b]; we prove this as Theorem 4.2.6. Quasi-compactness is the reason the programme has a chance: if every valuation has a model on which it is uniformized, and uniformization on a model is an open condition, then finitely many models suffice.

### Resolution gives local uniformization

The local question is a consequence of the global one. This is the easy direction, and its proof shows how the centre of a valuation moves from one model to another.

**Proposition 2.1.3 (resolution gives local uniformization).** Let $X$ be an integral separated scheme of finite type over $k$ with function field $K$, and let $\pi \colon Y \to X$ be a resolution in the sense of Section 1.1. Then $Y$ is integral with function field $K$, and every valuation $v$ of $K$ that has a centre on $X$ has a centre on $Y$, which is a regular point. In particular, if $X$ is proper over $k$, every valuation of $K/k$ is uniformized on $Y$.

Node: SG0V100208 · Lean: in parts, below

Lean: $Y$ is integral by `Singularity.IsResolution.isIntegral`, and its function field is $K$ by `Singularity.IsResolution.isIso_functionFieldMap`. The centre on $Y$, a regular point, is `Singularity.IsResolution.exists_isCenter_of_isCenter`, and the last claim is `Singularity.IsResolution.exists_isCenter_of_isProper`. The proof is the one below, and it does not use that $X$ is separated or of finite type over $k$.

*Proof.* The open set $\operatorname{Reg}X$ contains the generic point of $X$, whose local ring is the field $K$, so it is a nonempty open subset of the irreducible space $X$ and is irreducible. The morphism $\pi$ is an isomorphism over $\operatorname{Reg}X$, so $\pi^{-1}(\operatorname{Reg}X)$ is irreducible, and it is dense in $Y$ by the definition of a resolution. Hence $Y$ is irreducible. A regular scheme is reduced, because regular local rings are domains [Mat, Theorem 14.3]. So $Y$ is integral, and its function field is the function field of the dense open set $\pi^{-1}(\operatorname{Reg}X) \cong \operatorname{Reg}X$, which is $K$. The morphism $\pi$ is proper, so it is separated, and $Y$ is separated over $k$ because $X$ is.

Let $x$ be the centre of $v$ on $X$. The inclusion $\mathcal O_{X,x} \subseteq \mathcal O_v$ is a local homomorphism, so it defines a morphism $\operatorname{Spec}\mathcal O_v \to X$ that sends the closed point to $x$ and the generic point to the generic point of $X$. Together with the morphism $\operatorname{Spec}K \to Y$ given by the generic point of $Y$, it forms a commutative square over $\pi$. Since $\pi$ is proper, the valuative criterion of properness [Har, Theorem II.4.7] gives a morphism $\operatorname{Spec}\mathcal O_v \to Y$ that makes both triangles commute. Let $y$ be the image of the closed point. The morphism gives a local homomorphism $\mathcal O_{Y,y} \to \mathcal O_v$, and it is the inclusion of subrings of $K$, because it is compatible with the generic points. So $\mathcal O_{Y,y} \subseteq \mathcal O_v$ and $\mathfrak m_v \cap \mathcal O_{Y,y} = \mathfrak m_y$: the point $y$ is a centre of $v$ on $Y$. It is a regular point because $Y$ is regular.

If $X$ is proper over $k$, every valuation of $K/k$ has a centre on $X$, by the valuative criterion applied to $X \to \operatorname{Spec}k$ [Har, Theorem II.4.7], and the first part applies. $\square$

The converse is the hard direction, and it is the subject of the rest of this section and of the whole book: from local uniformization for every valuation, construct one resolution.

### The patching problem

Suppose that every valuation $v$ of $K$ has a local uniformization $X_v \to X$. Uniformization on $X_v$ is an open condition on $v$: if the centre of $v$ on $X_v$ is regular, then it lies in an affine open set $\operatorname{Spec}A_v \subseteq \operatorname{Reg}X_v$, and every valuation whose ring contains $A_v$ has its centre in this open set, hence at a regular point. So the open sets $U_v = \{\mathcal O : A_v \subseteq \mathcal O\}$ cover $\operatorname{ZR}(K/k)$, and by quasi-compactness finitely many of them do. We are left with the following problem.

*The patching problem.* Given finitely many proper birational morphisms $X_1 \to X, \dots, X_m \to X$ and open sets $U_1, \dots, U_m$ covering $\operatorname{ZR}(K/k)$ such that every valuation in $U_i$ is uniformized on $X_i$, find one proper birational $Y \to X$ on which every valuation is uniformized.

The obvious candidate is the join of the $X_i$, the closure of the image of the generic point in the fibre product $X_1 \times_X \dots \times_X X_m$. It dominates every $X_i$, so every valuation has a centre on it, and each of these centres maps to the centre on each $X_i$. But a model that dominates a regular one need not be regular, and the next example shows that the join of two regular models can be singular.

**Example 2.1.4 (the join of two regular models is singular).** Let $X = \mathbb A^3_k = \operatorname{Spec}k[x, y, z]$, and let $X_1 = \operatorname{Bl}_{(x,y)}X$ and $X_2 = \operatorname{Bl}_{(x,z)}X$ be the blowups of two coordinate lines. Both are regular, because they are blowups of a regular scheme along regular centres. On the chart of $X_1$ where $x$ generates the ideal $(x, y)$, put $y = xy_1$; this chart is $\operatorname{Spec}k[x, y_1, z]$. On the chart where $y$ generates, put $x = x_1y$; this chart is $\operatorname{Spec}k[x_1, y, z]$. We work on the second chart.

The join of $X_1$ and $X_2$ is the blowup of $X$ along the product ideal $(x, y)(x, z)$, because the blowup of a product $IJ$ is the blowup of $J\mathcal O_{\operatorname{Bl}_I X}$ on $\operatorname{Bl}_IX$ [Stacks, Tag 080A], and the latter is the closure of the generic point in $X_1 \times_X X_2$ (Section 6.1). On the chart $\operatorname{Spec}k[x_1, y, z]$ of $X_1$ the ideal $(x, z)$ becomes $(x_1y, z)$. Its blowup has two charts. On the chart where $z$ generates, put $x_1y = zt$; the chart is the hypersurface
$$H = V(x_1y - zt) \subseteq \operatorname{Spec}k[x_1, y, z, t].$$
The partial derivatives of $x_1y - zt$ with respect to $x_1, y, z, t$ are $y, x_1, -t, -z$. They all vanish at the origin, which lies on $H$, so the origin is a singular point of $H$ by the Jacobian criterion. In every characteristic, $x_1y - zt$ is a nondegenerate quadratic form in four variables, so $H$ is the cone over a smooth quadric surface. On the other chart, where $x_1y$ generates, put $z = x_1ys$; this chart is $\operatorname{Spec}k[x_1, y, s]$ and it is regular.

So $X_1$ and $X_2$ are regular, and their join is singular at the point $P$ that lies over the origin of the chart of $X_1$ above. A valuation $v$ centred at $P$, for instance the order of vanishing along the exceptional divisor of the blowup of $H$ at $P$, is uniformized on $X_1$ and on $X_2$, but not on their join.

The example contains the whole difficulty in miniature. Each of $X_1$ and $X_2$ is a correct local answer, and there is no reason why two correct local answers should be compatible. Zariski solved the patching problem for surfaces and threefolds in characteristic zero by an argument special to small dimension [Zar44]. In this book we do not patch models. We replace the notion "a model on which $v$ is uniformized" by "an ideal whose blowup controls a neighbourhood of $v$", where control is a condition on the points of a region, not on a single model, which can be extended from one region to a larger one. Section 2.4 explains this, and Chapters 9 to 12 carry it out. Before that, Section 2.2 changes the space on which the patching takes place.
