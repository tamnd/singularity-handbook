---
title: The normalized link
nodes: [SG0V10070C, SG0V10070D, SG0V10070E, SG0V10070F, SG0V10070G, SG0V10070H, SG0V10070J, SG0V10070K]
sources: [Har, FJ04, Thu07, Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The normalized link

A resolution changes a scheme only over its singular locus, and the method looks only at the points of $X^\beth$ that the singular locus can see: the points centred in a closed set $V(\pi)$ that contains it. These points come in families, since $w$ and $w^t = \lvert\cdot\rvert_w^t$ define the same valuation. Fixing the value of $\pi$ picks one point in each family, and the result is the normalized link. This section defines it for every separated scheme of finite type, shows that a blowup along the boundary does not change it, shows that coherent ideals cosupported in the boundary separate its points, and introduces the reduction maps, which send a point of the link to its centre on a model. The reduction maps are not continuous; they are anticontinuous, and this is how the topology of the link remembers the Zariski topology of all models at once. Section 7.4 proves that the link is compact and Hausdorff.

Throughout, $X$ is a separated scheme of finite type over $k$. For a closed subset $Z \subseteq X$ we write $Z^{\mathrm{an}} = \{w \in X^{\mathrm{an}} : \xi_w \in Z\}$. It is closed in $X^{\mathrm{an}}$, being the complement of $(X \setminus Z)^{\mathrm{an}}$.

### Pairs and models

**Definition 7.3.1 (pair, model).** A *pair* $(X, \pi)$ consists of a reduced separated scheme $X$ of finite type over $k$ and a coherent ideal $\pi \subseteq \mathcal O_X$ such that $V(\pi)$ is nowhere dense in $X$ and contains the singular locus $\operatorname{Sing}X$. The closed set $V(\pi)$ is the *boundary*. A *model* of $(X, \pi)$ is a proper morphism $p \colon W \to X$ such that $W$ is reduced, $p$ restricts to an isomorphism $p^{-1}(X \setminus V(\pi)) \to X \setminus V(\pi)$, and $p^{-1}(X \setminus V(\pi))$ is dense in $W$.

Node: SG0V10070C · Lean: `Singularity.IsPair`

Lean: a pair is `Singularity.IsPair` and a model is `Singularity.IsModel`.

If $p \colon W \to X$ is a model, then $(W, \pi\mathcal O_W)$ is a pair. Indeed $W$ is separated and of finite type over $k$, being proper over $X$. The closed set $V(\pi\mathcal O_W) = p^{-1}(V(\pi))$ is the complement of the dense open set $p^{-1}(X \setminus V(\pi))$, so it is nowhere dense. Outside it $W$ is isomorphic to $X \setminus V(\pi)$, which is regular, so $\operatorname{Sing}W \subseteq V(\pi\mathcal O_W)$. If $(X, \pi)$ is a pair and $J$ is a coherent ideal with $V(J) \subseteq V(\pi)$, the blowup $W = \operatorname{Bl}_JX$ is a model. It is proper and an isomorphism over $X \setminus V(J) \supseteq X \setminus V(\pi)$ by Proposition 6.1.4. It is reduced, because the Rees algebra of $J$ is a subring of $\mathcal O_X[t]$. The exceptional locus $E = V(J\mathcal O_W)$ is locally the zero set of a nonzerodivisor, so it contains no generic point of an irreducible component of $W$; hence these generic points lie in $W \setminus E \cong X \setminus V(J)$, where they are generic points of components of $X$, which are not in the nowhere dense set $V(\pi)$. So every component of $W$ meets $p^{-1}(X \setminus V(\pi))$, which is therefore dense. The normalized blowup of Definition 6.2.2 is a model as well: the normalization of $W$ is finite by Theorem 6.2.4, reduced, birational on each component, and an isomorphism over the normal open set $p^{-1}(X \setminus V(\pi))$.

*Examples.* (1) The pair $(\mathbb A^n_k, (x_1 \cdots x_n))$, with boundary the union of the coordinate hyperplanes, for every $n \ge 1$; for $n = 2$ it is the pair of E6. Here $\operatorname{Sing}X$ is empty. (2) If $X$ is a reduced variety of dimension at least $1$ whose only singular point is a closed point $x$, then $(X, \mathfrak m_x)$ is a pair, with boundary $\{x\}$. (3) The blowup $\operatorname{Bl}_0\mathbb A^2_k \to \mathbb A^2_k$ is a model of $(\mathbb A^2_k, (x, y))$ and of $(\mathbb A^2_k, (xy))$.

*Non-examples.* (1) $(\mathbb A^2_k, (0))$ is not a pair, because $V(0) = \mathbb A^2_k$ is not nowhere dense. (2) For a singular $X$, $(X, \mathcal O_X)$ is not a pair, because $V(\mathcal O_X) = \emptyset$ does not contain $\operatorname{Sing}X$. (3) The blowup of $\mathbb A^2_k$ at the point $(1, 1)$ is proper but not a model of $(\mathbb A^2_k, (xy))$, since it is not an isomorphism over $(1, 1) \notin V(xy)$. (4) The morphism $\operatorname{Bl}_0\mathbb A^2_k \sqcup \operatorname{Spec}k \to \mathbb A^2_k$ that sends the extra point to the origin is proper and an isomorphism over $\mathbb A^2_k \setminus \{0\}$, but it is not a model of $(\mathbb A^2_k, (x, y))$: the extra point is open and lies over the boundary, so the preimage of the complement of the boundary is not dense.

### The link

**Definition 7.3.2 (normalized link).** Let $X$ be a separated scheme of finite type over $k$ and $\pi$ a coherent ideal on $X$; usually $(X, \pi)$ is a pair. The *normalized link* is
$$\mathcal L(X, \pi) = \{w \in X^\beth : \lvert\pi\rvert_w = e^{-1}\},$$
with the topology induced from $X^{\mathrm{an}}$, where $\lvert\pi\rvert_w$ is the value of Proposition 7.1.6. For $X = \operatorname{Spec}A$ and $\pi = (\pi_1, \dots, \pi_r)$ it is the set of bounded multiplicative seminorms $w$ on $A$ with $\max_i\lvert\pi_i\rvert_w = e^{-1}$, with the topology of pointwise convergence (Proposition 7.3.4(1)); this is Definition 2.2.4.

Node: SG0V10070D · Lean: `Singularity.LinkPoint`

Lean: the link is `Singularity.LinkPoint`, with the topology from $X^\beth$ given by the norms of ideal sheaves. For $X$ separated, quasi-compact and locally Noetherian this is the topology induced from $X^{\mathrm{an}}$, `Singularity.BethPoint.topology_eq_induced`, and for $X$ affine it is the topology of pointwise convergence, `Singularity.LinkPoint.isEmbedding_sectionValue_top`.

By Proposition 7.1.6(4) every point $w$ of the link has its centre in $V(\pi)$, since $\lvert\pi\rvert_w < 1$, and $\xi_w \notin V(\pi)$, since $\lvert\pi\rvert_w > 0$. On an integral $X$, the points of the link over the generic point are, by Proposition 7.1.4 and the paragraph after Proposition 7.1.5, the valuations of $k(X)$ of rank one with a centre on $X$ lying in $V(\pi)$, each scaled so that $v(\pi) = 1$. The other points are such valuations of the function fields of the subvarieties of $X$ not contained in $V(\pi)$.

*Examples.* (1) E6 is $\mathcal L(\mathbb A^2_k, (xy))$, the set of bounded multiplicative seminorms on $k[x, y]$ with $\lvert x\rvert\lvert y\rvert = e^{-1}$. For $0 \le a \le 1$ let $w_a$ be the monomial point $\lvert\cdot\rvert_{a, 1-a}$ of Example 7.1.7, with $\lvert x\rvert = e^{-a}$ and $\lvert y\rvert = e^{-(1-a)}$; all $w_a$ lie in the link. So does the point $f \mapsto e^{-\operatorname{ord}_tf(t, t)/2}$, with $\lvert x\rvert = \lvert y\rvert = e^{-1/2}$ and kernel $(y - x)$, which is the order of vanishing along the diagonal; it is a point over the generic point of the diagonal, not over the generic point of $\mathbb A^2$. (2) $\mathcal L(\mathbb A^2_k, (x, y))$ consists of the bounded seminorms with $\max(\lvert x\rvert, \lvert y\rvert) = e^{-1}$. Its points of kernel zero are the rank one valuations centred at the origin, normalized by $\min(v(x), v(y)) = 1$, and they form the valuative tree of Favre and Jonsson [FJ04]; the link adds the points with nonzero kernel, which are the orders of vanishing along the branches at the origin of curves through it, such as $w_\infty = e^{-\operatorname{ord}_xf(x, 0)}$ of Example 7.1.7.

*Non-example.* In $\mathcal L(\mathbb A^2_k, (x, y))$ the set of points of kernel zero, which is the set of normalized rank one valuations of $k(x, y)$ centred at the origin, is not closed: the points $w_s = \lvert\cdot\rvert_{1, s}$ of Example 7.1.7 with $s \ge 1$ have $\max(\lvert x\rvert, \lvert y\rvert) = e^{-1}$, so they lie in the link, and they converge to $w_\infty$, whose kernel is $(y)$. A link made of valuations alone would not be compact, by Section 7.4, which shows that the full link is compact.

### Reduction maps

**Definition 7.3.3 (reduction map, tube).** Let $(X, \pi)$ be a pair and $p \colon W \to X$ a model. For $w \in \mathcal L(X, \pi)$ let $\tilde w$ be the unique point of $\mathcal L(W, \pi\mathcal O_W)$ with $p^{\mathrm{an}}(\tilde w) = w$; Theorem 7.3.5 below shows that there is exactly one. The *reduction map* is
$$\operatorname{red}_W \colon \mathcal L(X, \pi) \to W, \qquad \operatorname{red}_W(w) = \operatorname{red}_W(\tilde w),$$
the centre of $w$ on $W$. For $S \subseteq W$ the *tube* of $S$ is $\operatorname{red}_W^{-1}(S) = \{w \in \mathcal L(X, \pi) : \operatorname{red}_W(w) \in S\}$. For $W = X$ and $p$ the identity this is the restriction of the map $\operatorname{red}_X$ of Definition 7.1.2.

Node: SG0V10070E · Lean: none

By the functoriality paragraph after Proposition 7.1.5, $p(\operatorname{red}_W(w)) = \operatorname{red}_X(w)$: the centres on the models lie over one another.

*Example.* In E6 the tube of the origin is $\{w : \lvert x\rvert_w < 1, \lvert y\rvert_w < 1\}$, by Proposition 7.1.6(4) applied to $J = (x, y)$ and Proposition 7.1.6(2). It contains $w_a$ for $0 < a < 1$ and the diagonal point of Example (1) after Definition 7.3.2, but not $w_0$, which has $\lvert x\rvert = 1$ and centre the generic point of the line $\{y = 0\}$. On $W = \operatorname{Bl}_0\mathbb A^2_k$ the point $w_{1/2} = e^{-\operatorname{ord}_0/2}$ has centre the generic point of the exceptional line, as in Example 7.1.7, and for $0 < a < 1/2$ the point $w_a$ has centre the closed point $(x, y_1)$ of the chart $y = xy_1$, since $\lvert y_1\rvert_{w_a} = \lvert y\rvert_{w_a}/\lvert x\rvert_{w_a} = e^{-(1 - 2a)} < 1$.

*Non-example.* The map $\operatorname{red}_X$ is not continuous. In E6 the origin is closed in $X$, but its tube is not closed in the link, since $w_a \to w_0$ as $a \to 0$ (Example 7.3.9). Proposition 7.3.8 shows that tubes of closed sets are open instead.

### Continuity of values

**Proposition 7.3.4 (affine description; continuity of values).** Let $X$ be a separated scheme of finite type over $k$.

1. Let $X = \operatorname{Spec}A$ and $\pi = (\pi_1, \dots, \pi_r)$. Under the bijection of Proposition 7.1.3(2), $\mathcal L(X, \pi)$ corresponds to the set of bounded multiplicative seminorms on $A$ with $\max_i\lvert\pi_i\rvert = e^{-1}$, and its topology is the topology of pointwise convergence on $A$.
2. For every affine open $U \subseteq X$, the subset $U^\beth$ is closed in $X^\beth$.
3. For an open $V \subseteq X$ and a coherent ideal $J$ on $V$, the map $V^\beth \to [0, 1]$, $w \mapsto \lvert J\rvert_w$, is continuous. In particular $\lvert\pi\rvert$ is continuous on $X^\beth$, and $\mathcal L(X, \pi)$ is closed in $X^\beth$.

Node: SG0V10070F · Lean: `Singularity.BethPoint.topology_eq_induced`

Lean: part (1), `Singularity.LinkPoint.range_sectionValue_top` and `Singularity.LinkPoint.isEmbedding_sectionValue_top`, also for an affine open set $U$. Part (2), for $X$ separated and locally Noetherian, `Singularity.BethPoint.exists_isOpen_preimage_eq_setOf_centre_notMem`. With a finite affine cover it gives `Singularity.BethPoint.topology_eq_induced`: for $X$ separated, quasi-compact and locally Noetherian, the topology that Lean puts on $X^\beth$, given by the norms of ideal sheaves, is the topology induced from $X^{\mathrm{an}}$. Part (3), `Singularity.BethPoint.continuous_idealNorm`, applied to the scheme $V$.

*Proof.* (1) By Proposition 7.1.3(3) the points of $X^\beth$ correspond to the bounded seminorms. For $w \in X^\beth$ with centre $x$ the images of $\pi_1, \dots, \pi_r$ generate the stalk $\pi_x$, so $\lvert\pi\rvert_w = \max_i\lvert\pi_i\rvert_w$ by Proposition 7.1.6. The topology of $X^{\mathrm{an}}$ is the topology of pointwise convergence by Proposition 7.1.3(4), and $\mathcal L(X, \pi)$ carries the subspace topology, which is again the topology of pointwise convergence on $A$.

(2) Let $U = \operatorname{Spec}A$ and $w \in X^\beth \setminus U^\beth$. We find a neighbourhood of $w$ in $X^{\mathrm{an}}$ that does not meet $U^\beth$.

If $\xi_w \in U$, then $w \in U^{\mathrm{an}}$, and since $w \notin U^\beth$, Proposition 7.1.3(3) applied to $U$ gives $a \in A$ with $\lvert a\rvert_w > 1$. The set $\{w' \in U^{\mathrm{an}} : \lvert a\rvert_{w'} > 1\}$ is open in $X^{\mathrm{an}}$, contains $w$, and does not meet $U^\beth$, on which $\lvert a\rvert \le 1$.

If $\xi_w \notin U$, let $x = \operatorname{red}_X(w)$ and choose an affine open $U' = \operatorname{Spec}A'$ containing $x$; then $w \in U'^\beth$ by Proposition 7.1.5(5), and in particular $\xi_w \in U'$ and $\lvert b\rvert_w \le 1$ for all $b \in A'$. The closed subset $U' \setminus U$ of $U'$ is $V(h_1, \dots, h_m)$ for some $h_l \in A'$, and it contains $\xi_w$, so $\lvert h_l\rvert_w = 0$ for all $l$. Since $X$ is separated, $U \cap U'$ is affine, say $U \cap U' = \operatorname{Spec}C$, and the homomorphism $A \otimes_kA' \to C$ is surjective: $U \cap U'$ is the preimage of the diagonal of $X$ under $U \times_kU' \to X \times_kX$, hence a closed subscheme of the affine scheme $\operatorname{Spec}(A \otimes_kA')$ (see [Har, Exercise II.4.3]). The $h_l$ have no common zero on $U \cap U'$, so they generate the unit ideal of $C$: $\sum_lc_lh_l = 1$ with $c_l \in C$. Write each $c_l$ as a finite sum $c_l = \sum_ja_{lj}b_{lj}$ with $a_{lj} \in A$ and $b_{lj} \in A'$. Let
$$N = \{w' \in U'^{\mathrm{an}} : \lvert h_l\rvert_{w'} < \tfrac12 \text{ and } \lvert b_{lj}\rvert_{w'} < 2 \text{ for all } l, j\}.$$
This is an open subset of $X^{\mathrm{an}}$ that contains $w$. Suppose $w' \in N \cap U^\beth$. Then $\xi_{w'} \in U \cap U'$, and since $w'$ is bounded on $A$,
$$\lvert c_l\rvert_{w'} \le \max_j\lvert a_{lj}\rvert_{w'}\lvert b_{lj}\rvert_{w'} < 2, \qquad 1 = \Bigl\lvert\sum_lc_lh_l\Bigr\rvert_{w'} \le \max_l\lvert c_l\rvert_{w'}\lvert h_l\rvert_{w'} < 2 \cdot \tfrac12 = 1,$$
a contradiction. So $N$ does not meet $U^\beth$.

(3) The open set $V$ is separated and of finite type over $k$, and $V^{\mathrm{an}}$ carries the subspace topology of $X^{\mathrm{an}}$ (functoriality paragraph after Proposition 7.1.5). Since $V$ is Noetherian, it is covered by finitely many affine open sets $V_1, \dots, V_n$. Every $w \in V^\beth$ has its centre in some $V_i$, so $w \in V_i^\beth$ by Proposition 7.1.5(5): the sets $V_i^\beth$ cover $V^\beth$, and by (2) applied to $V$ they are closed in $V^\beth$. On $V_i$ the coherent ideal $J$ is generated by finitely many sections $f_{i1}, \dots, f_{im_i} \in \mathcal O_X(V_i)$, whose images generate the stalk $J_x$ at every $x \in V_i$. For $w \in V_i^\beth$ the centre lies in $V_i$, so $\lvert J\rvert_w = \max_j\lvert f_{ij}\rvert_w$ by Proposition 7.1.6, and each $w \mapsto \lvert f_{ij}\rvert_w$ is continuous on $V_i^{\mathrm{an}}$ by Definition 7.1.2. So the restriction of $w \mapsto \lvert J\rvert_w$ to each of the finitely many closed sets $V_i^\beth$ is continuous, and a function whose restrictions to the members of a finite closed cover are continuous is continuous: the preimage of a closed set is a finite union of closed sets. The last sentence follows with $V = X$ and $J = \pi$, since $\mathcal L(X, \pi)$ is the preimage of the point $e^{-1}$. $\square$

Part (2) is the place where separatedness of $X$ enters the topology. Section 7.4 uses it to show that $X^\beth$ and the link are Hausdorff: on an affine piece the link is Hausdorff by (1), as a subspace of a product of copies of $[0, 1]$, and (2) says that the affine pieces are closed. Without separatedness this fails already for the affine line with a doubled origin, where the two copies of a point centred at the origin cannot be separated.

### Model independence

**Theorem 7.3.5 (model independence).** Let $X$ be a separated scheme of finite type over $k$, $\pi$ a coherent ideal on $X$, and $p \colon W \to X$ a proper morphism that restricts to an isomorphism $p^{-1}(X \setminus V(\pi)) \to X \setminus V(\pi)$.

1. The map $p^{\mathrm{an}}$ restricts to a homeomorphism $W^\beth \setminus V(\pi\mathcal O_W)^{\mathrm{an}} \to X^\beth \setminus V(\pi)^{\mathrm{an}}$.
2. $\lvert\pi\mathcal O_W\rvert_w = \lvert\pi\rvert_{p^{\mathrm{an}}(w)}$ for every $w \in W^\beth$.
3. Hence $p^{\mathrm{an}}$ restricts to a homeomorphism $\mathcal L(W, \pi\mathcal O_W) \to \mathcal L(X, \pi)$.

In particular this holds for every model of a pair.

Node: SG0V10070G · Lean: `Singularity.LinkPoint.comapHomeomorph`

Lean: (1) `Singularity.BethPoint.comapHomeomorph`, for a model `Singularity.IsModel.bethHomeomorph`; (2) `Singularity.BethPoint.idealNorm_comap`, for any morphism; (3) `Singularity.LinkPoint.comapHomeomorph`, for a model `Singularity.IsModel.comapHomeomorph`, with `Singularity.IsModel.comap_bijective`. These are for the topology given by the norms of ideal sheaves, which is the topology of the book by `Singularity.BethPoint.topology_eq_induced`, since $W$ and $X$ are separated and of finite type over $k$.

*Proof.* Put $U = X \setminus V(\pi)$ and $U' = p^{-1}(U) = W \setminus V(\pi\mathcal O_W)$, and let $q \colon U' \to U$ be the isomorphism induced by $p$. The scheme $W$ is separated and of finite type over $k$, being proper over $X$.

(1) The source and the target are $W^\beth \cap U'^{\mathrm{an}}$ and $X^\beth \cap U^{\mathrm{an}}$. By the functoriality paragraph after Proposition 7.1.5, $q^{\mathrm{an}} \colon U'^{\mathrm{an}} \to U^{\mathrm{an}}$ and $(q^{-1})^{\mathrm{an}}$ are continuous, and they are inverse to each other, because $q$ identifies the residue fields $\kappa(q(\xi)) \cong \kappa(\xi)$. So $q^{\mathrm{an}}$ is a homeomorphism. The open subsets $U'^{\mathrm{an}}$ and $U^{\mathrm{an}}$ carry the subspace topologies, and $p^{\mathrm{an}}$ agrees with $q^{\mathrm{an}}$ on $U'^{\mathrm{an}}$. Since $p^{\mathrm{an}}$ maps $W^\beth$ into $X^\beth$, it remains to show that every $u \in X^\beth \cap U^{\mathrm{an}}$ is $p^{\mathrm{an}}(w)$ for some $w \in W^\beth$. Let $w = (q^{\mathrm{an}})^{-1}(u)$, a point of $U'^{\mathrm{an}}$ with $\xi_w = q^{-1}(\xi_u)$, and let $\kappa = \kappa(\xi_w) \cong \kappa(\xi_u)$. Since $u \in X^\beth$, there is a morphism $h \colon \operatorname{Spec}\kappa^\circ \to X$ extending the canonical $\operatorname{Spec}\kappa \to X$, and this canonical morphism is the composite of $\iota \colon \operatorname{Spec}\kappa \to W$, the canonical morphism of $\xi_w$, with $p$. By the valuative criterion of properness [Har, Theorem II.4.7] there is a morphism $\operatorname{Spec}\kappa^\circ \to W$ that restricts to $\iota$ on $\operatorname{Spec}\kappa$ (and lies over $h$). So $w \in W^\beth$.

(2) Let $y = \operatorname{red}_W(w)$ and $x = p(y) = \operatorname{red}_X(p^{\mathrm{an}}(w))$. If $f_1, \dots, f_m$ generate $\pi_x$, then $p^\#f_1, \dots, p^\#f_m$ generate $(\pi\mathcal O_W)_y = \pi_x\mathcal O_{W,y}$, and $\lvert p^\#f_i\rvert_w = \lvert f_i\rvert_{p^{\mathrm{an}}(w)}$. Take the maximum over $i$.

(3) By Proposition 7.1.6(4) a point $w \in W^\beth$ with $\lvert\pi\mathcal O_W\rvert_w = e^{-1} > 0$ has $\xi_w \notin V(\pi\mathcal O_W)$, and similarly on $X$. So $\mathcal L(W, \pi\mathcal O_W)$ and $\mathcal L(X, \pi)$ are subsets of the two sides of (1), and by (2) the homeomorphism of (1) maps the first onto the second. For a model of a pair, $p$ is proper and an isomorphism over $X \setminus V(\pi)$ by Definition 7.3.1. $\square$

The theorem says that the link does not see the model: all models of a pair have the same link, and only the reduction maps change. This is the reason for working with the link rather than with a fixed model. Model independence uses only that $p$ is proper and an isomorphism away from the boundary; it does not use that $W$ is reduced or that the complement of the boundary is dense in $W$.

### Orbits and centres

For $w \in X^{\mathrm{an}}$ and a real number $t > 0$ put $w^t = (\xi_w, \lvert\cdot\rvert_w^t)$. By fact (4) after Definition 7.1.1 this is a point of $X^{\mathrm{an}}$, and $\mathbb R_{>0}$ acts on $X^{\mathrm{an}}$ by $(t, w) \mapsto w^t$.

**Proposition 7.3.6 (one point per orbit).** Let $X$ be a separated scheme of finite type over $k$ and $\pi$ a coherent ideal on $X$.

1. For $t > 0$, $w^t \in X^\beth$ if and only if $w \in X^\beth$, and then $\operatorname{red}_X(w^t) = \operatorname{red}_X(w)$ and $\lvert J\rvert_{w^t} = \lvert J\rvert_w^t$ for every coherent ideal $J$. The map $\mathbb R_{>0} \times X^{\mathrm{an}} \to X^{\mathrm{an}}$, $(t, w) \mapsto w^t$, is continuous.
2. For $w \in X^\beth$, $\lvert\pi\rvert_w < 1$ if and only if $\operatorname{red}_X(w) \in V(\pi)$, and $\lvert\pi\rvert_w > 0$ if and only if $\xi_w \notin V(\pi)$. So
$$B = \{w \in X^\beth : 0 < \lvert\pi\rvert_w < 1\} = \operatorname{red}_X^{-1}(V(\pi)) \setminus V(\pi)^{\mathrm{an}}.$$
3. The set $B$ is stable under the action, the link $\mathcal L(X, \pi)$ meets each orbit in $B$ in exactly one point, and the map $r \colon B \to \mathcal L(X, \pi)$, $r(w) = w^{t(w)}$ with $t(w) = -1/\log\lvert\pi\rvert_w$, is a continuous retraction.
4. If $(X, \pi)$ is a pair, then $\operatorname{red}_X(\mathcal L(X, \pi)) = V(\pi)$: every point of the boundary is the centre of a point of the link.

Node: SG0V10070H · Lean: `Singularity.IsPair.range_centre`

Lean: part (1) on all of $X^{\mathrm{an}}$ is `Singularity.AnPoint.isBeth_rpowPos_iff`, `Singularity.AnPoint.red_rpowPos` and `Singularity.AnPoint.continuous_rpowPos`, for the action `Singularity.AnPoint.rpowPos`, which extends `Singularity.BethPoint.rpowPos` by `Singularity.BethPoint.toAnPoint_rpowPos`, with `Singularity.BethPoint.idealNorm_rpowPos`. Parts (2) and (3) are on $X^\beth$, for the topology given by the norms of ideal sheaves, which is the topology of the book by `Singularity.BethPoint.topology_eq_induced`. Part (2) is `Singularity.BethPoint.mem_band_iff`, and part (3) is `Singularity.BethPoint.rpowPos_mem_band`, `Singularity.BethPoint.existsUnique_rpowPos_mem_link` and the retraction `Singularity.BethPoint.linkRetraction`, with `Singularity.BethPoint.continuous_linkRetraction` and `Singularity.BethPoint.linkRetraction_toBethPoint`. Part (4) is `Singularity.IsPair.range_centre`, from A.1.16, which Lean proves as `Singularity.exists_dominating_isDiscreteValuationRing`.

*Proof.* (1) The valuation ring of $\lvert\cdot\rvert_w^t$ on $\kappa(\xi_w)$ is the same as that of $\lvert\cdot\rvert_w$, and so is its maximal ideal $\{\lvert\cdot\rvert < 1\}$. The definition of $X^\beth$ and of the centre involve only this valuation ring, so the first two claims hold. The third follows from Proposition 7.1.6, since $\max_i\lvert f_i\rvert^t = (\max_i\lvert f_i\rvert)^t$. For continuity, the preimage of $V^{\mathrm{an}}$ is $\mathbb R_{>0} \times V^{\mathrm{an}}$, and on it $(t, w) \mapsto \lvert f\rvert_{w^t} = \lvert f\rvert_w^t$ is continuous for $f \in \mathcal O_X(V)$, because $(s, t) \mapsto s^t$ is continuous on $[0, \infty) \times (0, \infty)$.

(2) This is Proposition 7.1.6(4) for $J = \pi$.

(3) By (1), $\lvert\pi\rvert_{w^t} = \lvert\pi\rvert_w^t$, and for $0 < s < 1$ the equation $s^t = e^{-1}$ has exactly one solution $t = -1/\log s > 0$. So $B$ is stable, each orbit in $B$ meets $\mathcal L(X, \pi)$ exactly once, $\mathcal L(X, \pi) \subseteq B$, and $r$ is the identity on $\mathcal L(X, \pi)$. The function $t(w)$ is continuous on $B$ by Proposition 7.3.4(3), and $r$ is the composite of $w \mapsto (t(w), w)$ with the continuous action.

(4) The inclusion $\subseteq$ holds by (2). Let $x \in V(\pi)$, and let $Y$ be an irreducible component of $X$ through $x$, with its reduced structure and generic point $\eta$. The set of points of $Y$ not on any other component is a nonempty open subset of $X$ contained in $Y$; as $V(\pi)$ is nowhere dense, $Y \not\subseteq V(\pi)$, so $\eta \notin V(\pi)$, and in particular $x \ne \eta$. The local ring $R = \mathcal O_{Y,x} = \mathcal O_{X,x}/\mathfrak q$, where $\mathfrak q$ is the prime of $\eta$, is a Noetherian local domain with fraction field $\kappa(\eta)$, and it is not a field. Apply Theorem 6.2.6 to $I = \mathfrak m_R$ and $f = 1$: the element $1$ is not integral over $\mathfrak m_R$, since an equation $1 + a_1 + \dots + a_N = 0$ with $a_i \in \mathfrak m_R^i$ would make $1$ an element of $\mathfrak m_R$. So there is a discrete valuation $v$ of $\kappa(\eta)$ whose valuation ring dominates $R$. Let $f_1, \dots, f_m$ generate $\pi_x$ and $\bar f_i$ be their images in $R$. They lie in $\mathfrak m_R$, so $v(\bar f_i) > 0$, and they are not all zero, since $\eta \notin V(\pi)$; so $c = \min_iv(\bar f_i)$ is a positive real number. Let $w = (\eta, e^{-v/c})$. For $f \in \mathcal O_{X,x}$ we have $\lvert f\rvert_w = e^{-v(\bar f)/c} \le 1$, with strict inequality if and only if $\bar f \in \mathfrak m_v \cap R = \mathfrak m_R$, that is $f \in \mathfrak m_x$; and $\eta$ is a generization of $x$. By Proposition 7.1.5(1) and (2), $w \in X^\beth$ with $\operatorname{red}_X(w) = x$, and $\lvert\pi\rvert_w = \max_ie^{-v(\bar f_i)/c} = e^{-1}$. $\square$

Thus the link is a section of the quotient of $B$ by $\mathbb R_{>0}$: it is the space of rays of points of $X^\beth$ centred in the boundary and not lying over it. Part (4) also shows that the reduction map to any model $W$ is onto the preimage of the boundary, by Theorem 7.3.5 applied to the pair $(W, \pi\mathcal O_W)$.

### Separation by ideals

The method compares ideals cosupported in the boundary, and the next theorem says that the link has no more points than such ideals can tell apart. A single model does not suffice for this: two points with the same centre on every model may still differ, and the theorem uses ideals with arbitrarily high powers of $\pi$, which correspond to blowups ever deeper in the boundary.

**Theorem 7.3.7 (separation).** Let $X$ be a separated scheme of finite type over $k$ and $\pi$ a coherent ideal on $X$. If $w, w' \in \mathcal L(X, \pi)$ satisfy $\lvert J\rvert_w = \lvert J\rvert_{w'}$ for every coherent ideal $J$ on $X$ with $V(J) \subseteq V(\pi)$, then $w = w'$.

Node: SG0V10070J · Lean: `Singularity.LinkPoint.eq_of_idealNorm_eq`

*Proof.* *Step 1: the centres agree.* Let $x = \operatorname{red}_X(w)$ and $x' = \operatorname{red}_X(w')$, let $Z$ be the closure of $x$ with its reduced structure, and let $I_Z$ be its ideal. The ideal $J = I_Z + \pi$ is coherent with $V(J) = Z \cap V(\pi) \subseteq V(\pi)$. By Proposition 7.1.6(2) and (4), $\lvert J\rvert_w = \max(\lvert I_Z\rvert_w, \lvert\pi\rvert_w) < 1$, because $x \in Z$ and $\lvert\pi\rvert_w = e^{-1}$. So $\lvert J\rvert_{w'} < 1$, and $x' \in V(J) \subseteq Z$ by Proposition 7.1.6(4): $x'$ is a specialization of $x$. By symmetry $x$ is a specialization of $x'$. Then $x$ and $x'$ have the same closure, and since an irreducible closed subset of a scheme has exactly one generic point [Har, Exercise II.2.9], $x = x'$.

*Step 2: the values on an affine chart agree.* Let $U = \operatorname{Spec}A$ be an affine open set containing $x$, and let $f \in A$. The ideal sheaf on $U$ generated by $f$ is coherent, so it is the restriction of a coherent ideal $F$ on $X$ [Har, Exercise II.5.15]. For $M \ge 1$ let $E_M = F + \pi^M$. It is coherent, with $V(E_M) = V(F) \cap V(\pi) \subseteq V(\pi)$. At $x \in U$ its stalk is $f\mathcal O_{X,x} + \pi_x^M$, so by Proposition 7.1.6(2), applied at the common centre $x$,
$$\max(\lvert f\rvert_w, e^{-M}) = \lvert E_M\rvert_w = \lvert E_M\rvert_{w'} = \max(\lvert f\rvert_{w'}, e^{-M}).$$
Letting $M \to \infty$ gives $\lvert f\rvert_w = \lvert f\rvert_{w'}$.

*Step 3: conclusion.* By Proposition 7.1.5(5), $w$ and $w'$ lie in $U^\beth \subseteq U^{\mathrm{an}}$, and by Step 2 they define the same seminorm on $A$. By Proposition 7.1.3(2), applied to $U$, $w = w'$. $\square$

The proof uses the ideals $E_M$ only at one point, but these ideals are global: Step 2 needs that a function on an affine chart near the centre extends to a coherent ideal on $X$, modified only inside the boundary. If $X$ is affine, $X = \operatorname{Spec}A$ and $\pi = (\pi_1, \dots, \pi_r)$, one can take $F = fA$ directly.

### Anticontinuity

**Proposition 7.3.8 (anticontinuity of reduction).** Let $(X, \pi)$ be a pair and $p \colon W \to X$ a model.

1. For a closed subset $F \subseteq W$ and any coherent ideal $I_F$ on $W$ with $V(I_F) = F$, the tube $\{w \in \mathcal L(X, \pi) : \operatorname{red}_W(w) \in F\}$ equals $\{w : \lvert I_F\rvert_{\tilde w} < 1\}$ and is open in $\mathcal L(X, \pi)$.
2. For an open subset $V \subseteq W$, the tube $\{w \in \mathcal L(X, \pi) : \operatorname{red}_W(w) \in V\}$ is closed in $\mathcal L(X, \pi)$.

Node: SG0V10070K · Lean: `Singularity.LinkPoint.isOpen_setOf_liesOver_centre_mem`

Lean: the openness in part (1) is `Singularity.LinkPoint.isOpen_setOf_liesOver_centre_mem`, with the description by $\lvert I_F\rvert < 1$ from `Singularity.BethPoint.idealNorm_lt_one_iff` on $W$, and part (2) is `Singularity.LinkPoint.isClosed_setOf_liesOver_centre_mem`, for the topology given by the norms of ideal sheaves, which is the topology of the book by `Singularity.BethPoint.topology_eq_induced`.

*Proof.* By Theorem 7.3.5, $w \mapsto \tilde w$ is a homeomorphism $\mathcal L(X, \pi) \to \mathcal L(W, \pi\mathcal O_W)$, and $\operatorname{red}_W(w) = \operatorname{red}_W(\tilde w)$ by definition. By Proposition 7.1.6(4), applied on $W$, the centre of $\tilde w$ lies in $F = V(I_F)$ if and only if $\lvert I_F\rvert_{\tilde w} < 1$. By Proposition 7.3.4(3), applied to the separated scheme $W$ of finite type, $\tilde w \mapsto \lvert I_F\rvert_{\tilde w}$ is continuous on $W^\beth$, so the set where it is less than $1$ is open in $W^\beth$, and its intersection with $\mathcal L(W, \pi\mathcal O_W)$ is open there. Transporting by the homeomorphism gives (1). The tube of $V$ is the complement of the tube of the closed set $W \setminus V$, so it is closed by (1). $\square$

So $\operatorname{red}_W$ is continuous when $W$ is given the topology whose open sets are the closed sets of the Zariski topology. The tube of a closed point is open, and the tube of an open subset of $W$ is closed. In the language of the method, a condition at the centre that is closed in the Zariski topology, such as lying on a given exceptional divisor or in the singular locus of a model, defines an open subset of the link.

### The worked example

**Example 7.3.9 (E6: the tube of the origin is open and not closed).** Let $(X, \pi) = (\mathbb A^2_k, (xy))$, and let $w_a$, $0 \le a \le 1$, be the monomial points with $\lvert x\rvert = e^{-a}$ and $\lvert y\rvert = e^{-(1-a)}$, as in Example (1) after Definition 7.3.2.

*The tube of the origin.* By Proposition 7.3.8(1) with $I_F = (x, y)$, the tube of the origin is the open set $\{\lvert(x, y)\rvert < 1\} = \{\lvert x\rvert < 1, \lvert y\rvert < 1\}$. It contains $w_a$ for $0 < a < 1$. For $f = \sum c_{ij}x^iy^j$,
$$\lvert f\rvert_{w_a} = \max\{e^{-ai - (1-a)j} : c_{ij} \ne 0\} \longrightarrow \max\{e^{-j} : c_{ij} \ne 0\} = e^{-\operatorname{ord}_yf} = \lvert f\rvert_{w_0} \qquad (a \to 0),$$
since a maximum of finitely many continuous functions of $a$ is continuous. By Proposition 7.3.4(1) this is convergence in the link: $w_a \to w_0$. The limit has $\lvert x\rvert_{w_0} = 1$, so its centre is $\{f : \lvert f\rvert_{w_0} < 1\} = (y)$, the generic point of the line $\{y = 0\}$, and not the origin. So the tube of the origin is not closed, and $\operatorname{red}_X$ is not continuous at $w_0$. In the same way $w_a \to w_1$ as $a \to 1$, with centre the generic point of $\{x = 0\}$. The segment $\{w_a : 0 \le a \le 1\}$ is the skeleton of Section 7.5. The open segment lies in the tube of the origin, and its endpoints $w_0$ and $w_1$ are the only points of the link centred at the generic points of the two boundary lines. For instance, a point centred at the generic point of $\{y = 0\}$ is bounded on the discrete valuation ring $k[x, y]_{(y)}$, so it has value $1$ at the unit $x$, hence $\lvert y\rvert = e^{-1}$, and it is $e^{-\operatorname{ord}_y} = w_0$.

*Separation.* Let $w'$ be the monomial point of $k[x, y]_{(x, y)}$ in the regular system of parameters $(x, y - x)$ with weights $(1/2, 1)$, so that $\lvert x\rvert_{w'} = e^{-1/2}$ and $\lvert y - x\rvert_{w'} = e^{-1}$, restricted to $k[x, y]$. By the strict ultrametric equality $\lvert y\rvert_{w'} = \lvert x + (y - x)\rvert_{w'} = e^{-1/2}$, so $\lvert xy\rvert_{w'} = e^{-1}$ and $w' \in \mathcal L(X, \pi)$, with centre the origin. For every monomial,
$$\lvert x^iy^j\rvert_{w'} = e^{-(i+j)/2} = \lvert x^iy^j\rvert_{w_{1/2}},$$
so $w'$ and $w_{1/2}$ have the same value at every ideal generated by monomials. They are different points, and Theorem 7.3.7 finds an ideal that tells them apart: $J = (y - x) + (x, y)^2$ is cosupported at the origin, which lies in $V(xy)$, and
$$\lvert J\rvert_{w_{1/2}} = \max(e^{-1/2}, e^{-1}) = e^{-1/2}, \qquad \lvert J\rvert_{w'} = \max(e^{-1}, e^{-1}) = e^{-1},$$
where $\lvert y - x\rvert_{w_{1/2}} = e^{-1/2}$ because both monomials of $y - x$ have weight $1/2$. The monomial point in $(x, y - x)$ with both weights $1/2$ is $w_{1/2}$ itself: for equal weights the ideals $I_t$ of Definition 7.2.1 are powers of the maximal ideal in any regular system of parameters, so both points are $e^{-\operatorname{ord}_0/2}$. The two points differ in the direction of the line $y = x$, which no monomial ideal in $x$ and $y$ can see. On the blowup of the origin, $w_{1/2}$ is centred at the generic point of the exceptional line and $w'$ at its closed point $y_1 = 1$ in the chart $y = xy_1$, since $\lvert y_1 - 1\rvert_{w'} = \lvert(y - x)/x\rvert_{w'} = e^{-1/2} < 1$.

Lean: the points $w_a$ are `Singularity.segmentPoint`, and $a \mapsto w_a$ is continuous by `Singularity.continuous_segmentPoint`, so $w_a \to w_0$ and $w_a \to w_1$. For $0 \le a \le 1$, $w_a$ is centred at the origin exactly when $0 < a < 1$, by `Singularity.segmentPoint_centre_eq_originPoint_iff`, so the tube of the origin is not closed. The separation is `Singularity.separationPoint_ne_segmentPoint`, with $w'$ as `Singularity.separationPoint` and $J$ as `Singularity.separationIdeal`: the values at the monomials are `Singularity.planeValue_separationPoint_X_mul_X_pow` and `Singularity.planeValue_segmentPoint_half_X_mul_X_pow`, and the values of $J$ are `Singularity.idealNorm_separationIdeal_segmentPoint` and `Singularity.idealNorm_separationIdeal_separationPoint`. Of the centres on the blowup, Lean has only $\lvert y - x\rvert_{w'} < \lvert x\rvert_{w'}$, `Singularity.planeValue_separationPoint_sub_lt`.

What we have reached is a space attached to a pair, independent of the model, whose points are separated by the values of ideals cosupported in the boundary, with reduction maps to all models that are anticontinuous. Section 7.4 proves that it is compact and Hausdorff, and Section 7.5 computes it for snc pairs.
