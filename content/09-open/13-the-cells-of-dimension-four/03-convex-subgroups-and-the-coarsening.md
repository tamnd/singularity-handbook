---
title: Convex subgroups, the coarsening and the residue valuation
nodes: []
sources: [ZS2, NS14, Abh56]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Convex subgroups, the coarsening and the residue valuation

Arrow (a) of Target T6 treats a valuation $\nu$ of rank at least 2. It splits $\nu$ into two valuations of smaller rank: a coarser valuation $\nu_1$ of the same field $F$, and a valuation $\bar\nu$ of rank one of the residue field $\kappa_1$ of $\nu_1$. The proof of Proposition 3.43.8 then uses local uniformization for $\nu_1$ and for the restriction of $\bar\nu$ to a subfield of $\kappa_1$, and it glues the two results. This section builds $\nu_1$ and $\bar\nu$ with complete proofs. It proves the four facts that Proposition 3.43.8 uses: a smallest nonzero convex subgroup $\Delta$ exists, $\Delta$ is archimedean, the residue field $\kappa_1$ is transcendental over $k$, and a power of one element clears the denominators that $\nu$ sees. Section 13.5 will use these facts for the gluing.

### Setting

Let $k$ be a field, let $F/k$ be a function field of transcendence degree $n$, and let $\nu$ be a valuation of $F/k$. We write the value group $\Gamma$ additively, $\mathcal{O}_\nu$ for the valuation ring, $\mathfrak{m}_\nu$ for its maximal ideal and $\kappa_\nu$ for its residue field. A valuation of $F/k$ is trivial on $k$: $\nu(c) = 0$ for each $c \in k^\times$. The *rank* of $\Gamma$ is the number of convex subgroups $\Delta \ne \Gamma$ (Volume 3, Definition 1.2.1). By Theorem 13.2.13 the rank of $\nu$ is finite and at most $n$. For a subgroup $\Delta$ and $\gamma \in \Gamma$ we write $\gamma > \Delta$ if $\gamma > \delta$ for each $\delta \in \Delta$, and $\gamma < \Delta$ if $-\gamma > \Delta$.

### The quotient by a convex subgroup

**Lemma 13.3.1 (the quotient order).** Let $\Delta$ be a convex subgroup of an ordered group $\Gamma$, and let $\pi \colon \Gamma \to \Gamma/\Delta$ be the projection.

1. Each $\gamma \in \Gamma$ satisfies exactly one of $\gamma \in \Delta$, $\gamma > \Delta$ and $\gamma < \Delta$.
2. There is exactly one total order on $\Gamma/\Delta$ that makes it an ordered group and makes $\pi$ order preserving. For it, $\pi(\gamma) > 0$ if and only if $\gamma > \Delta$.
3. The map $\Delta' \mapsto \pi(\Delta')$ is a bijection from the convex subgroups of $\Gamma$ that contain $\Delta$ to the convex subgroups of $\Gamma/\Delta$. It keeps the inclusions.
4. The convex subgroups of $\Delta$, with the order of $\Gamma$, are the convex subgroups of $\Gamma$ that lie in $\Delta$. If $\Gamma$ has finite rank, then $\operatorname{rank} \Gamma = \operatorname{rank} \Delta + \operatorname{rank} \Gamma/\Delta$.

Status: elementary [ZS2, Chapter VI, Section 10], [EP05, Section 2.1].

Lean: this statement is not in Lean in this form. The group isomorphism $\Gamma_{\nu_1} \cong \Gamma/\Delta$ for the coarsening is in Lean (Proposition 13.3.6).

*Proof.* 1. The three cases exclude each other. If $\gamma > \Delta$ held for some $\gamma \in \Delta$, then $\gamma > \gamma$, which is false, and the same holds for $\gamma < \Delta$. Since $0 \in \Delta$, $\gamma > \Delta$ gives $\gamma > 0$, and $\gamma < \Delta$ gives $\gamma < 0$. Let $\gamma \notin \Delta$, and let $\delta \in \Delta$. If $|\gamma| \le |\delta|$, then $\gamma \in \Delta$ by convexity (see the text before Lemma 13.2.11). So $|\delta| < |\gamma|$. If $\gamma > 0$, then $\delta \le |\delta| < \gamma$ for each $\delta \in \Delta$, so $\gamma > \Delta$. If $\gamma < 0$, the same argument for $-\gamma$ gives $\gamma < \Delta$.

2. Let $P = \{\pi(\gamma) : \gamma > \Delta\}$. If $\gamma > \Delta$ and $\gamma' - \gamma \in \Delta$, then $\gamma' > \Delta$. Indeed, if $\gamma' \le \delta$ for some $\delta \in \Delta$, then $\gamma = \gamma' - (\gamma' - \gamma) \le \delta - (\gamma' - \gamma)$, and the right side lies in $\Delta$. So $\pi(\gamma) \in P$ if and only if $\gamma > \Delta$. If $\gamma, \gamma' > \Delta$, then $\gamma' > 0$, so $\gamma + \gamma' > \gamma > \Delta$, and $P$ is closed under addition. By part 1, $\Gamma/\Delta$ is the disjoint union of $P$, $\{0\}$ and $-P$. So $\bar\alpha \le \bar\beta$ if $\bar\beta - \bar\alpha \in P \cup \{0\}$ defines a total order on $\Gamma/\Delta$ that is compatible with the addition. If $\gamma \le \gamma'$, then $\gamma' - \gamma \ge 0$, so $\gamma' - \gamma$ is not $< \Delta$, and $\pi(\gamma) \le \pi(\gamma')$. So $\pi$ is order preserving. For uniqueness, let $\le'$ be a second such order. If $\gamma > \Delta$, then $\pi(\gamma) \ge' \pi(0) = 0$ and $\pi(\gamma) \ne 0$, so $\pi(\gamma) >' 0$. So the positive elements of $\le'$ contain $P$. They do not meet $\{0\} \cup -P$, so they are exactly $P$, and $\le'$ is the order above.

3. Let $\Delta' \supseteq \Delta$ be convex in $\Gamma$. Let $0 \le \pi(\gamma) \le \pi(\delta')$ with $\delta' \in \Delta'$. If $\pi(\gamma) = 0$, then $\gamma \in \Delta \subseteq \Delta'$. Otherwise $\gamma > \Delta$ by part 2, so $\gamma > 0$. Also $\pi(\delta' - \gamma) \ge 0$, so $\delta' - \gamma \in \Delta \subseteq \Delta'$, which gives $\gamma \in \Delta'$, or $\delta' - \gamma > \Delta$, which gives $0 < \gamma < \delta'$ and $\gamma \in \Delta'$. So $\pi(\Delta')$ is convex. Conversely, let $\bar E$ be a convex subgroup of $\Gamma/\Delta$, and let $E = \pi^{-1}(\bar E)$. It is a subgroup that contains $\Delta$. If $0 \le \gamma \le \varepsilon$ with $\varepsilon \in E$, then $0 \le \pi(\gamma) \le \pi(\varepsilon)$, so $\pi(\gamma) \in \bar E$ and $\gamma \in E$. So $E$ is convex. The two maps are inverse to each other: $\pi^{-1}(\pi(\Delta')) = \Delta' + \Delta = \Delta'$, and $\pi(\pi^{-1}(\bar E)) = \bar E$ because $\pi$ is surjective. Both maps keep the inclusions.

4. Let $\Delta'' \subseteq \Delta$ be convex in $\Delta$, and let $0 \le \gamma \le \delta''$ with $\gamma \in \Gamma$ and $\delta'' \in \Delta''$. Then $\gamma \in \Delta$ by the convexity of $\Delta$, and $\gamma \in \Delta''$ by the convexity of $\Delta''$ in $\Delta$. So $\Delta''$ is convex in $\Gamma$. Conversely, let $\Delta'' \subseteq \Delta$ be convex in $\Gamma$, and let $0 \le \gamma \le \delta''$ with $\gamma \in \Delta$ and $\delta'' \in \Delta''$. Then $\gamma \in \Delta''$ by the convexity of $\Delta''$ in $\Gamma$. So $\Delta''$ is convex in $\Delta$. By Lemma 13.2.11 each convex subgroup of $\Gamma$ lies in $\Delta$ or contains $\Delta$, and only $\Delta$ does both. Count the convex subgroups with parts 3 and 4: the number of convex subgroups of $\Gamma$ is the number for $\Delta$ plus the number for $\Gamma/\Delta$ minus 1. The rank is this number minus 1, so the ranks add. $\square$

### The smallest nonzero convex subgroup

A subgroup $\Delta$ of an ordered group is *archimedean* if for all $\delta, \varepsilon \in \Delta$ with $\varepsilon > 0$ there is an integer $N \ge 1$ with $N\varepsilon > \delta$.

**Lemma 13.3.2 (the smallest nonzero convex subgroup).** Let $\Gamma \ne 0$ be an ordered group of finite rank $\rho$. Then:

1. $\Gamma$ has a smallest nonzero convex subgroup $\Delta_1$;
2. $\Delta_1$ has rank 1, and it is archimedean;
3. if $\rho \ge 2$, then $\Delta_1 \ne \Gamma$, and $\Gamma/\Delta_1$ has rank $\rho - 1$.

Status: elementary. Part 2 is Volume 3, Lemma 1.2.6, for the group $\Delta_1$.

Lean: `Singularity.T6Coarsening.exists_isSmallestNontrivialConvexSubgroup_le` (part 1, for a group with finitely many convex subgroups), `Singularity.T6Coarsening.IsSmallestNontrivialConvexSubgroup.mulArchimedean` ($\Delta_1$ is archimedean, part 2), `Singularity.T6Coarsening.exists_isSmallestNontrivialConvexSubgroup_of_one_le` and `Singularity.T6Coarsening.exists_isSmallestNontrivialConvexSubgroup_of_finite` (parts 1 and 2, and $\Delta_1 \ne \Gamma$ of part 3, for the value group of a valuation ring of rank at least 1 and at least 2), `Singularity.isConvexSubgroup_boundedSubgroup` and `Singularity.rankOne_iff_mulArchimedean` (part 2, for a group of rank 1). The rank of $\Gamma/\Delta_1$ in part 3 is not in Lean.

*Proof.* 1. By Lemma 13.2.11 the convex subgroups form a chain. There are $\rho + 1$ of them, so the chain is $0 = \Delta_0 \subsetneq \Delta_1 \subsetneq \dots \subsetneq \Delta_\rho = \Gamma$, and $\rho \ge 1$ because $\Gamma \ne 0$. Each nonzero convex subgroup contains $\Delta_1$.

2. By Lemma 13.3.1, part 4, the convex subgroups of $\Delta_1$ are the convex subgroups of $\Gamma$ inside $\Delta_1$, that is, $0$ and $\Delta_1$. So $\Delta_1$ has rank 1. Let $\varepsilon \in \Delta_1$ with $\varepsilon > 0$, and let $B = \{\gamma \in \Gamma : |\gamma| \le N\varepsilon \text{ for some } N \ge 1\}$. Since $|\gamma + \gamma'| \le |\gamma| + |\gamma'|$ and $|-\gamma| = |\gamma|$, the set $B$ is a subgroup. If $0 \le \gamma \le \gamma'$ with $\gamma' \in B$, then $|\gamma| \le |\gamma'|$, so $\gamma \in B$. So $B$ is convex. It contains $\varepsilon \ne 0$, so $\Delta_1 \subseteq B$ by part 1. Thus each $\delta \in \Delta_1$ has $\delta \le |\delta| \le N\varepsilon < (N + 1)\varepsilon$ for some $N$. So $\Delta_1$ is archimedean.

3. If $\rho \ge 2$, then $\Delta_1 \ne \Delta_\rho = \Gamma$. By Lemma 13.3.1, part 4, and part 2, $\operatorname{rank} \Gamma/\Delta_1 = \rho - 1$. $\square$

**Example 13.3.3 (the lexicographic groups).** Let $\Gamma = \mathbb{Z}^\rho$ with the lexicographic order. Its convex subgroups are $0^{\rho - j} \times \mathbb{Z}^j$ for $0 \le j \le \rho$ (Volume 3, Example 1.2.7). So $\Delta_1 = 0^{\rho - 1} \times \mathbb{Z}$, and $\Gamma/\Delta_1 \cong \mathbb{Z}^{\rho - 1}$ with the lexicographic order. For $G = (\mathbb{Z} + \mathbb{Z}\sqrt 2) \times \mathbb{Z}$ of Example 3.43.7 we get $\Delta_1 = 0 \times \mathbb{Z}$ and $G/\Delta_1 \cong \mathbb{Z} + \mathbb{Z}\sqrt 2 \subseteq \mathbb{R}$. For $G' = \mathbb{Z} \times (\mathbb{Z} + \mathbb{Z}\sqrt 2)$, also with the lexicographic order, we get $\Delta_1 = 0 \times (\mathbb{Z} + \mathbb{Z}\sqrt 2)$. This $\Delta_1$ is archimedean but not discrete.

Status: elementary.

Lean: this example is not in Lean.

**Example 13.3.4 (infinite rank).** The hypothesis of finite rank in Lemma 13.3.2 is needed. Let $\Gamma = \bigoplus_{i \in \mathbb{N}} \mathbb{Z}$, and let $\gamma > 0$ if the first nonzero coordinate of $\gamma$ is positive. For $j \in \mathbb{N}$ let $\Gamma_j$ be the set of the $\gamma$ with $\gamma_i = 0$ for each $i < j$. Each $\Gamma_j$ is a nonzero convex subgroup, and $\bigcap_j \Gamma_j = 0$. Each nonzero convex subgroup $\Delta$ contains some $\Gamma_j$: if $0 \ne \gamma \in \Delta$ has its first nonzero coordinate at $i$, then each $\gamma'' \in \Gamma_{i+1}$ has $|\gamma''| < |\gamma|$, so $\gamma'' \in \Delta$. Then $\Gamma_{i+2}$ is a nonzero convex subgroup with $\Gamma_{i+2} \subsetneq \Gamma_{i+1} \subseteq \Delta$, so $\Delta$ is not the smallest one. So $\Gamma$ has no smallest nonzero convex subgroup. By Theorem 13.2.13, such a group is not the value group of a valuation of a function field. Exercise 1 asks for the convexity of $\Gamma_j$.

Status: elementary.

Lean: this example is not in Lean.

### The coarsening

**Definition 13.3.5 (the coarsening).** Let $\Delta$ be a convex subgroup of $\Gamma$, and let $\pi \colon \Gamma \to \Gamma/\Delta$ be the projection, with the order of Lemma 13.3.1. The *coarsening of $\nu$ along $\Delta$* is the map $\nu_\Delta = \pi \circ \nu \colon F^\times \to \Gamma/\Delta$, with the ring
$$W_\Delta = \{x \in F : x = 0, \text{ or } \nu(x) \ge \delta \text{ for some } \delta \in \Delta\}.$$
We write $\mathfrak{p}_\Delta = \{x \in F : x = 0, \text{ or } \nu(x) > \Delta\}$.

Status: a definition. Proposition 13.3.6 shows that $\nu_\Delta$ is a valuation with valuation ring $W_\Delta$ and maximal ideal $\mathfrak{p}_\Delta$.

Lean: `Singularity.coarsening`.

**Proposition 13.3.6 (the coarsening is a valuation).** Let $\Delta$ be a convex subgroup of $\Gamma$, and let $W = W_\Delta$.

1. The map $\nu_\Delta$ is a valuation of $F/k$ with value group $\Gamma/\Delta$ and valuation ring $W$. In particular, $W$ is a valuation ring of $F$ and $\mathcal{O}_\nu \subseteq W$.
2. An element $x \in F^\times$ is a unit of $W$ if and only if $\nu(x) \in \Delta$. The maximal ideal of $W$ is $\mathfrak{p}_\Delta$, and $\mathfrak{p}_\Delta \subseteq \mathfrak{m}_\nu$. So $\mathfrak{p}_\Delta$ is a prime ideal of $\mathcal{O}_\nu$.
3. $W = (\mathcal{O}_\nu)_{\mathfrak{p}_\Delta}$.
4. $W = F$ if and only if $\Delta = \Gamma$, and $W = \mathcal{O}_\nu$ if and only if $\Delta = 0$.

This is Volume 3, Lemma 2.3.2, part 1.

Status: elementary [ZS2, Chapter VI, Section 10].

Lean: `Singularity.le_coarsening` ($\mathcal{O}_\nu \subseteq W$), `Singularity.mem_coarsening_and_inv_mem_iff` (the units, part 2), `Singularity.mem_nonunits_coarsening_iff` (the maximal ideal, part 2), `Singularity.ker_unitsMap_mapOfLE_coarsening` and `Singularity.nonempty_mulEquiv_valueGroup_coarsening` (the value group, part 1). Parts 3 and 4 are not in Lean in this form.

*Proof.* 1. The map $\pi$ is a homomorphism, so $\nu_\Delta(xy) = \nu_\Delta(x) + \nu_\Delta(y)$. The map $\pi$ is order preserving, so $\nu_\Delta(x + y) = \pi(\nu(x + y)) \ge \pi(\min(\nu(x), \nu(y))) = \min(\nu_\Delta(x), \nu_\Delta(y))$ when $x + y \ne 0$. The maps $\nu$ and $\pi$ are surjective, so the value group is $\Gamma/\Delta$. For $c \in k^\times$, $\nu_\Delta(c) = \pi(0) = 0$. So $\nu_\Delta$ is a valuation of $F/k$. Its ring is the set of the $x$ with $x = 0$ or $\pi(\nu(x)) \ge 0$. By Lemma 13.3.1, part 2, $\pi(\nu(x)) \ge 0$ if and only if $\nu(x) \in \Delta$ or $\nu(x) > \Delta$. In the first case $\nu(x) \ge \delta$ with $\delta = \nu(x)$, and in the second case $\nu(x) \ge 0$. Conversely, if $\nu(x) \ge \delta \in \Delta$, then $\pi(\nu(x)) \ge \pi(\delta) = 0$. So the ring of $\nu_\Delta$ is $W$. Each $x \in \mathcal{O}_\nu$ has $\nu(x) \ge 0 \in \Delta$, so $\mathcal{O}_\nu \subseteq W$.

2. The element $x \ne 0$ is a unit of $W$ if and only if $\nu_\Delta(x) = 0$, that is, $\nu(x) \in \Delta$. The maximal ideal of $W$ is the set of the $x$ with $x = 0$ or $\nu_\Delta(x) > 0$, and by Lemma 13.3.1, part 2, this is $\mathfrak{p}_\Delta$. If $\nu(x) > \Delta$, then $\nu(x) > 0$, because $0 \in \Delta$. So $\mathfrak{p}_\Delta \subseteq \mathfrak{m}_\nu$. The ideal $\mathfrak{p}_\Delta = \mathfrak{p}_\Delta \cap \mathcal{O}_\nu$ is the inverse image of a prime ideal of $W$ in $\mathcal{O}_\nu$, so it is prime.

3. The elements of $\mathcal{O}_\nu \setminus \mathfrak{p}_\Delta$ lie in $W$ and not in its maximal ideal, so they are units of $W$. So $(\mathcal{O}_\nu)_{\mathfrak{p}_\Delta} \subseteq W$. Conversely, let $0 \ne x \in W$. If $\nu(x) \ge 0$, then $x \in \mathcal{O}_\nu$. Otherwise $\nu(x) < 0$. Then $\nu(x)$ is not $> \Delta$, because $0 \in \Delta$. Since $x \in W$, there is $\delta \in \Delta$ with $\nu(x) \ge \delta$, so $\nu(x)$ is not $< \Delta$ either. By Lemma 13.3.1, part 1, $\nu(x) \in \Delta$. Let $u = x^{-1}$. Then $\nu(u) = -\nu(x) > 0$ and $\nu(u) \in \Delta$, so $u \in \mathcal{O}_\nu \setminus \mathfrak{p}_\Delta$, and $x = 1/u \in (\mathcal{O}_\nu)_{\mathfrak{p}_\Delta}$.

4. $W = F$ if and only if $\nu_\Delta$ is trivial, that is, $\Gamma/\Delta = 0$. If $\Delta = 0$, then $\pi$ is the identity, and $W = \mathcal{O}_\nu$. If $\Delta \ne 0$, choose $\delta \in \Delta$ with $\delta < 0$ and $x \in F$ with $\nu(x) = \delta$. Then $x \in W \setminus \mathcal{O}_\nu$. $\square$

Each valuation ring $W'$ of $F$ with $\mathcal{O}_\nu \subseteq W'$ is a coarsening: $W' = W_\Delta$ for $\Delta = \nu(W'^\times)$ (Exercise 4). The prime $\mathfrak{p}_\Delta$ is the prime of Volume 3, Proposition 1.2.3, which matches the primes of $\mathcal{O}_\nu$ with the convex subgroups of $\Gamma$ (Lean: `Singularity.primeSpectrumEquivConvexSubgroup`). By Lemma 13.2.11 the coarsenings form a chain.

### The residue valuation

Let $\Delta$ be a convex subgroup, let $W = W_\Delta$, let $\kappa_W = W/\mathfrak{p}_\Delta$ be the residue field of $W$, and write $x \mapsto \bar x$ for the map $W \to \kappa_W$. Let $\bar{\mathcal{O}}$ and $\bar{\mathfrak{m}}$ be the images of $\mathcal{O}_\nu$ and $\mathfrak{m}_\nu$ in $\kappa_W$. The field $k$ maps into $\kappa_W$, because $k \subseteq \mathcal{O}_\nu \subseteq W$, and the map is injective, because $k$ is a field.

**Proposition 13.3.7 (the residue valuation).** In this setting:

1. For $x \in W$, $\bar x \in \bar{\mathcal{O}}$ if and only if $x \in \mathcal{O}_\nu$, and $\bar x \in \bar{\mathfrak{m}}$ if and only if $x \in \mathfrak{m}_\nu$.
2. The rule $\bar\nu(\bar x) = \nu(x)$ for $x \in W^\times$ defines a valuation $\bar\nu$ of $\kappa_W$ with value group $\Delta$, valuation ring $\bar{\mathcal{O}}$ and maximal ideal $\bar{\mathfrak{m}}$.
3. The map $\mathcal{O}_\nu \to \bar{\mathcal{O}}$ induces an isomorphism $\kappa_\nu \cong \bar{\mathcal{O}}/\bar{\mathfrak{m}}$. So the residue field of $\bar\nu$ is $\kappa_\nu$.
4. $\bar\nu$ is a valuation of $\kappa_W/k$.

This is Volume 3, Lemma 2.3.2, part 2.

Status: elementary [ZS2, Chapter VI, Section 10], [EP05, Section 2.3].

Lean: `Singularity.ValuationSubring.reductionOfLE` (the ring $\bar{\mathcal{O}}$), `Singularity.ValuationSubring.residue_mem_reductionOfLE_iff` and `Singularity.ValuationSubring.residue_mem_nonunits_reductionOfLE_iff` (part 1), `Singularity.ValuationSubring.residueFieldEquivReductionOfLE` (part 3), `Singularity.ValuationSubring.valueGroupReductionOfLEEquiv` and `Singularity.nonempty_mulEquiv_valueGroup_reductionOfLE_coarsening` (the value group $\Delta$, part 2).

*Proof.* We use $\mathfrak{p}_\Delta \subseteq \mathfrak{m}_\nu \subseteq \mathcal{O}_\nu$ (Proposition 13.3.6, part 2).

1. Let $x \in W$ with $\bar x = \bar y$ for some $y \in \mathcal{O}_\nu$. Then $x - y \in \mathfrak{p}_\Delta \subseteq \mathfrak{m}_\nu$, so $x \in \mathcal{O}_\nu$, and $x \in \mathfrak{m}_\nu$ if and only if $y \in \mathfrak{m}_\nu$. So $\bar x \in \bar{\mathcal{O}}$ gives $x \in \mathcal{O}_\nu$, and $\bar x \in \bar{\mathfrak{m}}$, that is, $\bar x = \bar y$ with $y \in \mathfrak{m}_\nu$, gives $x \in \mathfrak{m}_\nu$. Conversely, $x \in \mathcal{O}_\nu$ gives $\bar x \in \bar{\mathcal{O}}$, and $x \in \mathfrak{m}_\nu$ gives $\bar x \in \bar{\mathfrak{m}}$, by the definition of the images.

2. The ring $W$ is local, so each nonzero element of $\kappa_W$ is $\bar x$ for some $x \in W^\times$, and $\nu(x) \in \Delta$ by Proposition 13.3.6, part 2. The rule is well defined. Let $x, y \in W^\times$ with $\bar x = \bar y$. Then $q = x - y \in \mathfrak{p}_\Delta$. If $q \ne 0$, then $\nu(q) > \Delta$, while $\nu(y) \in \Delta$, so $\nu(q) > \nu(y)$ and $\nu(x) = \nu(y + q) = \nu(y)$. The rule is multiplicative, because $\bar x \bar y = \overline{xy}$. If $\bar x + \bar y \ne 0$, then $x + y \in W^\times$ and $\bar\nu(\bar x + \bar y) = \nu(x + y) \ge \min(\nu(x), \nu(y))$. So $\bar\nu$ is a valuation. Each $\delta \in \Delta$ is $\nu(x)$ for some $x \in F^\times$, and $x \in W^\times$. So the value group is $\Delta$. A nonzero $\bar x$, with $x \in W^\times$, has $\bar\nu(\bar x) \ge 0$ if and only if $x \in \mathcal{O}_\nu$, and $\bar\nu(\bar x) > 0$ if and only if $x \in \mathfrak{m}_\nu$. By part 1 these are the conditions $\bar x \in \bar{\mathcal{O}}$ and $\bar x \in \bar{\mathfrak{m}}$.

3. The kernel of $\mathcal{O}_\nu \to \kappa_W$ is $\mathcal{O}_\nu \cap \mathfrak{p}_\Delta = \mathfrak{p}_\Delta$. So $\bar{\mathcal{O}} = \mathcal{O}_\nu/\mathfrak{p}_\Delta$ and $\bar{\mathfrak{m}} = \mathfrak{m}_\nu/\mathfrak{p}_\Delta$, and $\bar{\mathcal{O}}/\bar{\mathfrak{m}} \cong \mathcal{O}_\nu/\mathfrak{m}_\nu = \kappa_\nu$.

4. For $c \in k^\times$, $\bar\nu(\bar c) = \nu(c) = 0$. $\square$

By part 1, $\mathcal{O}_\nu$ is the inverse image of $\bar{\mathcal{O}}$ under $W \to \kappa_W$, and $\mathfrak{m}_\nu$ is the inverse image of $\bar{\mathfrak{m}}$. So $\nu$ is determined by $W$ and $\bar\nu$. We say that $\nu$ is the *composite* of $\nu_\Delta$ and $\bar\nu$. Conversely, for each valuation ring $R$ of $\kappa_W$, the inverse image of $R$ in $W$ is a valuation ring of $F$ inside $W$, and this gives a bijection that keeps the inclusions (Lean: `Singularity.ValuationSubring.liftResidue` and `Singularity.ValuationSubring.orderIsoReductionOfLE`).

### Valuations that are trivial on the ground field

**Lemma 13.3.8 (algebraic elements have value 0).** Let $L/k$ be a field extension, and let $\mu$ be a valuation of $L$ with $\mu(c) = 0$ for each $c \in k^\times$. Then $\mu(a) = 0$ for each $a \in L^\times$ that is algebraic over $k$. So if $\mu$ is not trivial, then $L$ is not algebraic over $k$.

Status: elementary.

Lean: `Singularity.T6Coarsening.mem_of_isAlgebraic` (a valuation ring of $L$ that contains $k$ contains each element that is algebraic over $k$; apply it to $a$ and $a^{-1}$) and `Singularity.T6Coarsening.eq_top_of_isAlgebraic` (the last claim).

*Proof.* Let $a \in L^\times$ be algebraic over $k$. Then $a^{-1}$ is also algebraic over $k$. So it is enough to show $\mu(a) \ge 0$. Let $a^m + c_{m-1} a^{m-1} + \dots + c_0 = 0$ with $c_i \in k$ and $m \ge 1$. Assume $\mu(a) < 0$. For each $i < m$ with $c_i \ne 0$, $\mu(c_i a^i) = i\mu(a) > m\mu(a) = \mu(a^m)$. So the term $a^m$ has the strictly smallest value in the sum, and the sum has the value $m\mu(a)$. But the sum is 0. This is a contradiction. $\square$

### The splitting of a valuation of rank at least two

From now on, let $\nu$ have rank $\rho \ge 2$. Let $\Delta = \Delta_1$ be the smallest nonzero convex subgroup of $\Gamma$ (Lemma 13.3.2). We write $\nu_1 = \nu_{\Delta}$ for the coarsening, $\mathcal{O}_{\nu_1} = W_\Delta$, $\mathfrak{m}_{\nu_1} = \mathfrak{p}_\Delta$ and $\kappa_1 = \kappa_{W_\Delta}$, and $\bar\nu$ for the residue valuation of $\kappa_1$. For a valuation $\mu$ of a field over $k$ we write $d(\mu)$ for the transcendence degree of its residue field over $k$, so $d(\nu) = d$ and $d(\nu_1) = \operatorname{trdeg}_k \kappa_1$.

**Theorem 13.3.9 (the splitting).** Let $\nu$ be a valuation of rank $\rho \ge 2$ of a function field $F/k$ of transcendence degree $n$, and let $\nu_1$ and $\bar\nu$ be as above.

1. $\nu_1$ is a valuation of $F/k$ of rank $\rho - 1 \ge 1$ with value group $\Gamma/\Delta$, and $\mathcal{O}_\nu \subsetneq \mathcal{O}_{\nu_1} \subsetneq F$.
2. $\bar\nu$ is a valuation of $\kappa_1/k$ of rank 1 with the archimedean value group $\Delta$ and the residue field $\kappa_\nu$.
3. $\operatorname{rr} \Gamma = \operatorname{rr} \Delta + \operatorname{rr} \Gamma/\Delta$.
4. $1 \le \operatorname{rr} \Delta + d(\nu) \le d(\nu_1) \le n - 1$. In particular, $\kappa_1$ is not algebraic over $k$.

Status: a result of this project, from Volume 3, Lemma 2.3.2, and the Abhyankar inequality. It is the preparation in the proof of Proposition 3.43.8. It is not yet in a journal.

Lean: `Singularity.T6Coarsening.exists_isSmallestNontrivialConvexSubgroup_of_two_le_ringKrullDim` (the subgroup $\Delta$, with $\Delta \ne \Gamma$ and $\Delta$ archimedean), `Singularity.T6Coarsening.reductionOfLE_coarsening_ne_top` ($\bar\nu$ is not trivial), `Singularity.T6Coarsening.algebraMap_mem_reductionOfLE_coarsening` ($\bar\nu$ is trivial on $k$), `Singularity.T6Coarsening.residueTrdeg_coarsening_ne_zero` (the bound $d(\nu_1) \ge 1$ of part 4, by the argument after the proof). The value groups of parts 1 and 2 are in Lean (Propositions 13.3.6 and 13.3.7). Part 3, the rank in part 1 and the inequalities $\operatorname{rr} \Delta + d(\nu) \le d(\nu_1) \le n - 1$ of part 4 are not in Lean.

*Proof.* 1. By Proposition 13.3.6, $\nu_1$ is a valuation of $F/k$ with value group $\Gamma/\Delta$. By Lemma 13.3.2, part 3, its rank is $\rho - 1$. Since $\Delta \ne 0$ and $\Delta \ne \Gamma$, Proposition 13.3.6, part 4, gives $\mathcal{O}_\nu \ne \mathcal{O}_{\nu_1} \ne F$.

2. By Proposition 13.3.7, $\bar\nu$ is a valuation of $\kappa_1/k$ with value group $\Delta$ and residue field $\kappa_\nu$. By Lemma 13.3.2, part 2, $\Delta$ has rank 1 and is archimedean.

3. The sequence $0 \to \Delta \to \Gamma \to \Gamma/\Delta \to 0$ is exact, and $- \otimes_\mathbb{Z} \mathbb{Q}$ keeps exact sequences, because $\mathbb{Q}$ is a flat $\mathbb{Z}$-module. Take dimensions over $\mathbb{Q}$. Each term is finite by Proposition 13.1.3.

4. Apply the Abhyankar inequality (Volume 3, Theorem 2.1.5, for a field extension that need not be finitely generated) to $\nu_1$ on $F/k$: $\operatorname{rr}(\Gamma/\Delta) + d(\nu_1) \le n$. The group $\Gamma/\Delta$ is a nonzero ordered group, so it is torsion free and $\operatorname{rr}(\Gamma/\Delta) \ge 1$ (as in the proof of Lemma 13.1.5). So $d(\nu_1) \le n - 1$. In particular $\kappa_1$ has finite transcendence degree over $k$. Apply the Abhyankar inequality to $\bar\nu$ on $\kappa_1/k$, with part 2: $\operatorname{rr} \Delta + \operatorname{trdeg}_k \kappa_\nu \le \operatorname{trdeg}_k \kappa_1$. This is $\operatorname{rr} \Delta + d(\nu) \le d(\nu_1)$. Finally $\Delta \ne 0$ is torsion free, so $\operatorname{rr} \Delta \ge 1$. $\square$

The bound $d(\nu_1) \ge 1$ also follows from Lemma 13.3.8 with no inequality: $\bar\nu$ is trivial on $k$ and not trivial, so $\kappa_1$ is not algebraic over $k$. This is the argument of Proposition 3.43.8. The bound is the reason that arrow (a) can use arrow (b): the coarsening $\nu_1$ has a transcendental residue field, so Lemma 3.43.4 (Section 13.4) applies to it.

If $\rho - 1 \ge 2$, the theorem applies again to $\nu_1$. But Proposition 3.43.8 does not need this, because Lemma 3.43.4 gives local uniformization of $\nu_1$ for each rank.

### Clearing denominators with an archimedean group

The next lemma is Step (i) of the proof of Proposition 3.43.8. It is the only place where the proof uses that $\Delta$ is archimedean. An affine model of $F/k$ inside $\mathcal{O}_{\nu_1}$ need not lie in $\mathcal{O}_\nu$. One power of one element moves it into $\mathcal{O}_\nu$ and does not change its local ring at the center of $\nu_1$.

**Lemma 13.3.10 (clearing denominators).** In the setting of Theorem 13.3.9:

1. There is $w \in \mathcal{O}_\nu$ with $\nu(w) \in \Delta$ and $\nu(w) > 0$. Each such $w$ lies in $\mathfrak{m}_\nu \setminus \mathfrak{m}_{\nu_1}$, and $\nu_1(w) = 0$.
2. Let $w$ be as in part 1, and let $c_1, \dots, c_l \in \mathcal{O}_{\nu_1}$. Then there is $N \ge 0$ with $c_i w^N \in \mathcal{O}_\nu$ for each $i$.
3. Let also $s_0 \subseteq \mathcal{O}_\nu$ be a finite set with $w \in s_0$, let $A = k[s_0, c_1, \dots, c_l]$, and let $A_1 = k[s_0, c_1 w^N, \dots, c_l w^N]$. Let $\mathfrak{q} = \mathfrak{m}_{\nu_1} \cap A$ and $\mathfrak{q}_1 = \mathfrak{m}_{\nu_1} \cap A_1$. Then $A_1 \subseteq \mathcal{O}_\nu$, $A_1 \subseteq A \subseteq A_1[1/w]$, and $(A_1)_{\mathfrak{q}_1} = A_\mathfrak{q}$.

Status: a result of this project. It is Step (i) of the proof of Proposition 3.43.8, and it is not yet in a journal.

Lean: `Singularity.T6Coarsening.exists_valuation_eq_lt_one` (part 1, in the multiplicative notation of Mathlib, where $\nu(w) > 0$ becomes $v(w) < 1$) and `Singularity.T6Coarsening.exists_pow_mul_mem` (part 2). Part 3 is in Lean in the form that Step (i) of Proposition 13.5.5 uses, in `Singularity/Valuation/T6RankReductionSteps.lean` (tamnd/singularity-lean#735). The theorem `Singularity.T6RankReduction.isRegularLocalRing_center_iff_of_le` says: if each element of $A$ has the form $c/w^n$ with $c \in A_1$, then the local ring of $A$ at $\mathfrak{q}$ is regular if and only if the local ring of $A_1$ at $\mathfrak{q}_1$ is regular. The theorem `Singularity.T6RankReduction.exists_isRegularLocalRing_center_coarsening` is Step (i). The equality $(A_1)_{\mathfrak{q}_1} = A_\mathfrak{q}$ is not in the statement.

*Proof.* 1. The group $\Delta \ne 0$ has an element $\delta > 0$, and $\delta = \nu(w)$ for some $w \in F$. Then $w \in \mathfrak{m}_\nu$ and $\nu_1(w) = \pi(\delta) = 0$, so $w \notin \mathfrak{m}_{\nu_1}$.

2. For each $i$ we find $N_i \ge 0$ with $c_i w^N \in \mathcal{O}_\nu$ for each $N \ge N_i$. Let $c = c_i$. Since $c \in \mathcal{O}_{\nu_1}$, there are three cases. If $c = 0$, put $N_i = 0$: then $c w^N = 0 \in \mathcal{O}_\nu$. If $c \ne 0$ and $\nu_1(c) > 0$, put $N_i = 0$: then $c \in \mathfrak{m}_{\nu_1} \subseteq \mathcal{O}_\nu$ (Proposition 13.3.6, part 2), and $c w^N \in \mathcal{O}_\nu$ for each $N \ge 0$, because $w \in \mathcal{O}_\nu$. If $c \ne 0$ and $\nu_1(c) = 0$, then $\nu(c) \in \Delta$. Since $\Delta$ is archimedean, $\nu(w) \in \Delta$ and $\nu(w) > 0$, there is $N_i \ge 1$ with $N_i \nu(w) > -\nu(c)$. Then $\nu(c w^N) = \nu(c) + N\nu(w) \ge \nu(c) + N_i \nu(w) > 0$ for each $N \ge N_i$. Now let $N$ be the largest of $N_1, \dots, N_l$, and $N = 0$ if $l = 0$. Then $N \ge N_i$ for each $i$, so $c_i w^N \in \mathcal{O}_\nu$ for each $i$.

3. The generators of $A_1$ lie in $\mathcal{O}_\nu$, so $A_1 \subseteq \mathcal{O}_\nu$. Since $w \in s_0$, each $c_i w^N$ lies in $A$, so $A_1 \subseteq A$, and $c_i = (c_i w^N)/w^N \in A_1[1/w]$. We have $A_1 \subseteq \mathcal{O}_\nu \subseteq \mathcal{O}_{\nu_1}$, and each element of $A_1 \setminus \mathfrak{q}_1$ has $\nu_1$-value 0, so it is a unit of $\mathcal{O}_{\nu_1}$. So $(A_1)_{\mathfrak{q}_1} \subseteq \mathcal{O}_{\nu_1}$. Its maximal ideal is $\mathfrak{m}_{\nu_1} \cap (A_1)_{\mathfrak{q}_1}$: an element $x = b/u$ with $b \in A_1$ and $u \in A_1 \setminus \mathfrak{q}_1$ has $\nu_1(x) = \nu_1(b)$, and $\nu_1(b) > 0$ if and only if $b \in \mathfrak{q}_1$. By part 1, $w \notin \mathfrak{q}_1$, so $A \subseteq A_1[1/w] \subseteq (A_1)_{\mathfrak{q}_1}$. An element of $A \setminus \mathfrak{q}$ has $\nu_1$-value 0, so it is not in the maximal ideal of $(A_1)_{\mathfrak{q}_1}$, and it is a unit there. So $A_\mathfrak{q} \subseteq (A_1)_{\mathfrak{q}_1}$. Conversely, $A_1 \subseteq A$ and $\mathfrak{q} \cap A_1 = \mathfrak{q}_1$, so $A_1 \setminus \mathfrak{q}_1 \subseteq A \setminus \mathfrak{q}$ and $(A_1)_{\mathfrak{q}_1} \subseteq A_\mathfrak{q}$. $\square$

Part 2 fails for a convex subgroup that is not archimedean. Exercise 5 gives an example.

### Examples

**Example 13.3.11 (rank 2 on a surface).** Let $F = k(x, y)$, and let $\nu$ be the valuation of Volume 3, Example 1.1.11, with values in $\mathbb{Z}^2$ with the lexicographic order. The first coordinate of $\nu(f)$ is $\operatorname{ord}_y f$, and the second is the order in $x$ of the residue of $f/y^{\operatorname{ord}_y f}$ in $k(x)$. So $\nu(y) = (1, 0)$ and $\nu(x) = (0, 1)$. Here $\rho = 2$, $n = 2$ and $\Delta_1 = 0 \times \mathbb{Z}$. The coarsening is $\nu_1 = \operatorname{ord}_y$, with $\mathcal{O}_{\nu_1} = k[x, y]_{(y)}$ and $\kappa_1 = k(x)$. The residue valuation is $\bar\nu = \operatorname{ord}_x$ on $k(x)$, and $\kappa_\nu = k$. The bounds of Theorem 13.3.9, part 4, are $1 \le 1 + 0 \le 1 \le 1$. For Lemma 13.3.10 take $w = x$, with $\nu(x) = (0, 1)$. The element $c = 1/x$ lies in $\mathcal{O}_{\nu_1} \setminus \mathcal{O}_\nu$, and $cw = 1 \in \mathcal{O}_\nu$, so $N = 1$.

Status: elementary.

Lean: this example is not in Lean.

**Example 13.3.12 (Example 3.43.7 again).** Let $F = k(y, z, w)$ and let $\nu$ be the monomial valuation with values in $G = (\mathbb{Z} + \mathbb{Z}\sqrt 2) \times \mathbb{Z}$ with the lexicographic order, $\nu(z) = (1, 0)$, $\nu(w) = (\sqrt 2, 0)$ and $\nu(y) = (0, 1)$. By Example 13.3.3, $\Delta_1 = 0 \times \mathbb{Z}$, and $\nu_1$ is the first coordinate of $\nu$. It is trivial on $k(y)$. A polynomial $f = \sum_{j, l} a_{jl}(y) z^j w^l$ with $a_{jl} \in k(y)$ has $\nu_1(f) = \min\{j + l\sqrt 2 : a_{jl} \ne 0\}$, and this minimum is attained at exactly one pair $(j_0, l_0)$, because $1$ and $\sqrt 2$ are linearly independent over $\mathbb{Q}$. So the residue in $\kappa_1$ of $f/(z^{j_0} w^{l_0})$ is $a_{j_0 l_0}(y)$. Indeed $f/(z^{j_0} w^{l_0}) = a_{j_0 l_0}(y) + h$, where each term of $h$ has a positive $\nu_1$-value, so $h \in \mathfrak{m}_{\nu_1}$. Each element of $\mathcal{O}_{\nu_1}$ of value 0 is a quotient $f/g$ of such polynomials with $\nu_1(f) = \nu_1(g)$. The number $j + l\sqrt 2$ determines the pair $(j, l)$, so $f$ and $g$ have the same minimizing pair $(j_0, l_0)$. Then $f/g = (f/(z^{j_0} w^{l_0}))/(g/(z^{j_0} w^{l_0}))$, and its residue is $a_{j_0 l_0}(y)/b_{j_0 l_0}(y)$, where $b_{jl}$ are the coefficients of $g$. The residue map is injective on the field $k(y) \subseteq \mathcal{O}_{\nu_1}$, and each residue lies in its image. So $\kappa_1 = k(y)$. For $a \in k(y)^\times$ we get $\bar\nu(\bar a) = \nu(a) = (0, \operatorname{ord}_y a)$, because $\nu$ is the monomial valuation and $\nu(y) = (0, 1)$. With $\Delta_1 = 0 \times \mathbb{Z} \cong \mathbb{Z}$, this says $\bar\nu = \operatorname{ord}_y$. Here $n = 3$, $\rho = 2$, $\operatorname{rr} \Delta_1 = 1$, $d(\nu) = 0$ and $d(\nu_1) = 1$. The bounds read $1 \le 1 \le 1 \le 2$. The rational ranks are $3 = 1 + 2$.

Status: elementary.

Lean: this example is not in Lean.

**Example 13.3.13 (rank 3).** Let $F = k(x, y, z)$, and let $\nu$ be the monomial valuation with values in $\mathbb{Z}^3$ with the lexicographic order and $\nu(z) = (1, 0, 0)$, $\nu(y) = (0, 1, 0)$, $\nu(x) = (0, 0, 1)$. The monomials have distinct values, so $\nu$ is a valuation of rank 3. Here $\Delta_1 = 0 \times 0 \times \mathbb{Z}$, and $\nu_1$ has the value group $\mathbb{Z}^2$ with the lexicographic order, with $\nu_1(z) = (1, 0)$, $\nu_1(y) = (0, 1)$ and $\nu_1(x) = 0$. As in Example 13.3.12, $\kappa_1 = k(x)$ and $\bar\nu = \operatorname{ord}_x$. So $d(\nu_1) = 1 < n - 1 = 2$. The valuation $\nu_1$ has rank 2, and Theorem 13.3.9 applies to it again, with the coarsening $\operatorname{ord}_z$ and residue field $k(x, y)$.

Status: elementary.

Lean: this example is not in Lean.

### Exercises

1. In Example 13.3.4, show that each $\Gamma_j$ is a convex subgroup. Hint: if $0 \le \gamma \le \gamma'$ with $\gamma' \in \Gamma_j$, and the first nonzero coordinate of $\gamma$ is at $i < j$, then the first nonzero coordinate of $\gamma' - \gamma$ is at $i$ and it is negative.
2. Let $\Gamma = \mathbb{Z}^2$ with the lexicographic order. Show that $\mathbb{Z} \times 0$ is not convex. Show that the order of $\mathbb{Z}^2$ does not induce an order on $\mathbb{Z}^2/(\mathbb{Z} \times 0)$ for which the projection is order preserving. Hint: identify $\mathbb{Z}^2/(\mathbb{Z} \times 0)$ with $\mathbb{Z}$ by the second coordinate. From $(0, 1) < (1, 0)$ and $(0, -1) < (1, 0)$, an order $\le'$ with $\pi$ order preserving would give $1 \le' 0$ and $-1 \le' 0$. Add $-1$ to the first inequality: $0 \le' -1$. So $-1 = 0$, which is false. One inequality alone, such as $(0, 1) < (1, -5)$, is not enough, because it holds for the reversed order of $\mathbb{Z}$.
3. In Example 13.3.11, show directly that $\mathcal{O}_{\nu_1} = (\mathcal{O}_\nu)_{\mathfrak{p}}$ with $\mathfrak{p} = y\mathcal{O}_{\nu_1}$, as Proposition 13.3.6, part 3, says. Hint: Volume 3, the text after Example 1.1.11.
4. Let $W'$ be a valuation ring of $F$ with $\mathcal{O}_\nu \subseteq W'$, and let $\Delta = \nu(W'^\times)$. Show that $\Delta$ is a convex subgroup of $\Gamma$ and that $W' = W_\Delta$. Hint: if $0 \le \nu(x) \le \nu(u)$ with $u \in W'^\times$, then $x \in \mathcal{O}_\nu \subseteq W'$ and $u/x \in \mathcal{O}_\nu \subseteq W'$.
5. In Example 13.3.13, let $\Delta = 0 \times \mathbb{Z}^2$. It is convex, but it is not the smallest nonzero convex subgroup, and it is not archimedean. Show that $c = 1/y$ lies in $W_\Delta$, that $w = x$ satisfies part 1 of Lemma 13.3.10 for $\Delta$, and that $c w^N \notin \mathcal{O}_\nu$ for each $N$. Hint: $\nu(c x^N) = (0, -1, N) < 0$.
6. Show that the inequality $\operatorname{rr} \Delta + d(\nu) \le d(\nu_1)$ of Theorem 13.3.9 is an equality if $\nu$ is an Abhyankar valuation, that is, if $r + d = n$. Hint: add part 3 and the Abhyankar inequality for $\nu_1$.

### What this section does not prove

- It does not prove local uniformization for $\nu_1$. Section 13.4 does this with arrow (b), from local uniformization in lower transcendence degree.
- It does not prove Proposition 3.43.8. Steps (ii) and (iii) of its proof, the ring $R_1/\mathfrak{p}_1$ and the gluing lemma (Lemma 3.43.5), are for Section 13.5.
- It does not prove that the residue field $\kappa_1$ is finitely generated over $k$. Theorem 13.3.9 only bounds its transcendence degree. Step (ii) of Proposition 3.43.8 uses a finitely generated subfield of $\kappa_1$, the field $\kappa(\mathfrak{p}_1)$.

### Status

- Lemmas 13.3.1, 13.3.2 and 13.3.8 and Propositions 13.3.6 and 13.3.7 are standard, with complete proofs here. Propositions 13.3.6 and 13.3.7 are in Lean, except parts 3 and 4 of Proposition 13.3.6. Lemma 13.3.8 and parts 1 and 2 of Lemma 13.3.2 are in Lean, and so is $\Delta_1 \ne \Gamma$ in part 3. The rank formulas of Lemma 13.3.1, part 4, and Lemma 13.3.2, part 3, are not in Lean.
- Theorem 13.3.9 and Lemma 13.3.10 are the preparation and Step (i) of Proposition 3.43.8. They are results of this project, not yet in a journal. In Lean, `Singularity/Valuation/T6Coarsening.lean` proves the bound $d(\nu_1) \ge 1$ of Theorem 13.3.9 and parts 1 and 2 of Lemma 13.3.10, with no `sorry`, and `Singularity/Valuation/T6RankReductionSteps.lean` proves part 3 of Lemma 13.3.10 in the form of Step (i) (tamnd/singularity-lean#735). The other parts are not in Lean.
- Examples 13.3.3, 13.3.4 and 13.3.11 to 13.3.13 are elementary.

### Notes and references

- [ZS2] O. Zariski and P. Samuel, Commutative Algebra II, Chapter VI, Section 10. Used: convex subgroups, the coarsening and composite valuations.
- [EP05] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005, Sections 2.1 and 2.3. Used: the quotient order and composite valuations, for comparison.
- [NS14] J. Novacoski and M. Spivakovsky, Reduction of local uniformization to the rank one case, in Valuation Theory in Interaction, EMS, 2014. Used: the published reduction to rank one, which Proposition 3.43.8 follows for function fields.
- [Abh56] S. S. Abhyankar, On the valuations centered in a local domain, Amer. J. Math. 78 (1956). Used: the inequality in Theorem 13.3.9, through Volume 3, Theorem 2.1.5.
