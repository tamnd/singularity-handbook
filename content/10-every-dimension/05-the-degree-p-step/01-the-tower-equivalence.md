---
title: "The tower equivalence"
nodes: [SG0000001G, SG000000BR]
sources: [Tem13, Eis95]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The tower equivalence

This section compares three statements on a class of valuations: local uniformization (LU), the ascent along one purely inseparable step of degree $p$ (target G5 of the plan), and the descent along one such step (target G5.1). The main result is Theorem 5.1.11. On each stable class, the ascent and the descent in the model form are equivalent, with no use of the theorem of Temkin. Given the theorem of Temkin, both are equivalent to local uniformization on the class. This is item G5.1-2 of the plan. We also show where the equivalence needs the model form: in the function field form, and in the descent with no containment, we know only one direction (Proposition 5.1.12 and Remark 5.1.13). We did not run Lean for this section.

### Setting

We keep the Setting of Section 4.1: $p$ is a prime and $k$ is an algebraically closed field of characteristic $p$. Fix $m \ge 1$. We write $\mathcal{C}(m, k)$ for the class of the pairs $(F, \nu)$ such that $F/k$ is a function field of dimension $m$ and $\nu$ is a valuation of $F/k$ of rank one with residue field $k$ (Volume 9, Definition 2.8.1). By Lemma 4.1.2 these are the pairs with $\nu$ in one of the cells $(r, m - r)$, $1 \le r \le m$. For a field $F$ and a power $q = p^e$ we write $F^q = \{y^q : y \in F\}$, and $F^{1/q}$ for the field of the $q$-th roots of the elements of $F$ in an algebraic closure of $F$. We write $\mathcal{O}_\nu$ and $\mathfrak{m}_\nu$ for the valuation ring and its maximal ideal. If $E \subseteq F$ is a subfield, we write $\nu$ also for the restriction of $\nu$ to $E$, with the valuation ring $\mathcal{O}_\nu \cap E$.

Lemmas 5.1.2 and 5.1.6 to 5.1.8 use only that $k$ is perfect. The class $\mathcal{C}(m, k)$ and the form of the theorem of Temkin with $l = k$ (Theorem 5.1.9) use that $k$ is algebraically closed.

### Models, centers and steps

**Definition 5.1.1 (affine models, regular centers, local uniformization).** Let $F/k$ be a function field and let $\nu$ be a valuation of $F/k$.

1. An *affine model* of $F/k$ is a finitely generated $k$-subalgebra $A \subseteq F$ with fraction field $F$. If $A \subseteq \mathcal{O}_\nu$, the *center* of $\nu$ on $A$ is the prime ideal $\mathfrak{p}_A = \mathfrak{m}_\nu \cap A$, and $A_{\mathfrak{p}_A}$ is the local ring at the center.
2. Let $S \subseteq F$ be finite. We say that $\nu$ *has a regular center over $S$ on $F$* if there is an affine model $A$ of $F/k$ with $S \subseteq A \subseteq \mathcal{O}_\nu$ such that $A_{\mathfrak{p}_A}$ is a regular local ring.
3. The valuation $\nu$ has *local uniformization* if it has a regular center over $S$ on $F$ for each finite set $S \subseteq \mathcal{O}_\nu$. For a class $c$ of pairs we write $\mathrm{LU}(c)$ for the statement that each pair of $c$ has local uniformization.

Status: a definition. Part 3 is the form of local uniformization that Volume 9, Theorem 11.1.8, uses, and the affine form of Volume 5, Proposition 4.1.2.

Lean: part 2 is `Singularity.HasRegularCenter k V S` and part 3 is `Singularity.HasLocalUniformization k V`, for a valuation subring `V` of `K`.

If $A = k[S]$ for a finite set $S$, then a model $A'$ with $S \subseteq A'$ is the same as a model with $A \subseteq A'$, because $A'$ is a $k$-algebra. We use this remark many times.

A *step of degree $p$* is a pair of fields $E \subseteq E'$ such that $E'/E$ is purely inseparable of degree $p$. The next lemma collects the facts on purely inseparable extensions that we need.

**Lemma 5.1.2 (purely inseparable extensions).** Let $K \subseteq L$ be fields of characteristic $p$.

1. If $L/K$ is finite and purely inseparable, there is a power $q = p^e$ with $L^q \subseteq K$.
2. If $K \subseteq L$ is a step of degree $p$, then $L^p \subseteq K$, and $L = K(b)$ for each $b \in L \setminus K$, with $b^p \in K \setminus K^p$. Conversely, if $L^p \subseteq K$ and $[L : K] = p$, then $K \subseteq L$ is a step of degree $p$.
3. If $L/K$ is finite and purely inseparable, there are fields $K = E_0 \subsetneq E_1 \subsetneq \dots \subsetneq E_t = L$ such that each $E_{i-1} \subseteq E_i$ is a step of degree $p$. Here $p^t = [L : K]$.
4. Let $F/k$ be a function field and let $q = p^e$. Then $k \subseteq F^q$, the extensions $F/F^q$ and $F^{1/q}/F$ are finite and purely inseparable, and $F^q$ and $F^{1/q}$ are function fields over $k$ of the same dimension as $F$. If $M \subseteq F$ is a subfield such that $F/M$ is finite and purely inseparable, then $k \subseteq M$.

Status: proved, elementary. Parts 1 and 3 are Volume 1, Lemma 2.4.1, and the proof of Volume 9, Proposition 11.1.6, part 3.

Lean: part 3 is not in Lean in this form. `Singularity.IsInT7Class.exists_pthRoot_tower` builds such a tower for the field $K_0$ of Volume 9, Proposition 11.1.6.

*Proof.* 1. This is Volume 1, Lemma 2.4.1.

2. Let $b \in L \setminus K$. Its minimal polynomial over $K$ is $X^{p^f} - b^{p^f}$ with $f \ge 1$, and its degree divides $[L : K] = p$. So $f = 1$, $b^p \in K$ and $[K(b) : K] = p$. Thus $K(b) = L$. If $b^p = c^p$ with $c \in K$, then $(b - c)^p = 0$ and $b = c \in K$, which is false. So $b^p \notin K^p$. Each element of $K$ has its $p$-th power in $K$, so $L^p \subseteq K$. For the converse, each $y \in L$ is a root of $X^p - y^p \in K[X]$, so $L/K$ is purely inseparable.

3. This is the proof of Volume 9, Proposition 11.1.6, part 3, with $K$ in place of $K_0$ and $L$ in place of $F$. That proof uses only part 1 and the fact that $[L : K]$ is finite. The degrees multiply in a tower, so $p^t = [L : K]$.

4. The field $k$ is perfect, so $k = k^q \subseteq F^q$. Write $F = k(x_1, \dots, x_n)$. The map $y \mapsto y^q$ is a field isomorphism from $F$ onto $F^q$ that maps $k$ onto $k$, so $F^q = k(x_1^q, \dots, x_n^q)$. Each $x_i$ is a root of $X^q - x_i^q$, so $F/F^q$ is finite and purely inseparable. In the same way $F^{1/q} = k(x_1^{1/q}, \dots, x_n^{1/q})$ is finite and purely inseparable over $F$. Isomorphic fields over $k$ have the same transcendence degree, and the isomorphisms $y \mapsto y^q$ map $k$ onto $k$. So $F^q$ and $F^{1/q}$ have the dimension of $F$. Last, if $F/M$ is finite and purely inseparable, part 1 gives $q$ with $F^q \subseteq M$, so $k \subseteq F^q \subseteq M$. $\square$

### Stable classes

**Definition 5.1.3 (stable classes).** A class $c \subseteq \mathcal{C}(m, k)$ is *stable* if it has these two properties.

1. If $(K, \nu) \in c$ and $L/K$ is a finite purely inseparable extension, then $(L, w) \in c$, where $w$ is the extension of $\nu$ to $L$.
2. If $(F, \nu) \in c$ and $M \subseteq F$ is a subfield such that $F/M$ is finite and purely inseparable, then $(M, \nu) \in c$.

The extension $w$ in part 1 exists and is unique by Lemma 5.1.4, part 1. By Lemma 5.1.2, part 4, the field $M$ in part 2 contains $k$.

Status: a definition, new in this form.

Lean: this notion is not in Lean. The class `Singularity.IsInT7Class k n V` and its closure lemmas (tamnd/singularity-lean#827, #838) give the case $c = \mathcal{C}(m, k)$.

**Lemma 5.1.4 (the classes are stable).** Let $K \subseteq L$ be fields with $k \subseteq K$, such that $L/K$ is finite and purely inseparable. Let $q$ be as in Lemma 5.1.2, part 1.

1. Let $\nu$ be a valuation of $K/k$. There is exactly one valuation $w$ of $L$ that extends $\nu$. Its valuation ring is $\mathcal{O}_w = \{y \in L : y^q \in \mathcal{O}_\nu\}$.
2. Let $w$ be a valuation of $L/k$ and let $\nu$ be its restriction to $K$. Then $(K, \nu) \in \mathcal{C}(m, k)$ if and only if $(L, w) \in \mathcal{C}(m, k)$. In this case $q\Gamma_L \subseteq \Gamma_K \subseteq \Gamma_L$, the groups $\Gamma_K$ and $\Gamma_L$ have the same rational rank, and $\Gamma_K$ is finitely generated if and only if $\Gamma_L$ is finitely generated.
3. These classes are stable: $\mathcal{C}(m, k)$; each cell $(r, m - r)$ of Definition 4.1.1; the part of the cell $(r, m - r)$ with $\Gamma$ finitely generated, and the part with $\Gamma$ not finitely generated; each cell of Volume 9, Definition 11.1.4, and the tame part and the wild part of its cell 4; each intersection of stable classes.

Status: proved, elementary. Part 1 is Volume 9, Section 11.1, Exercise 5. The cells of Volume 9 in part 3 are Volume 9, Corollary 11.2.7. We did not check whether the complete part, the parts $\mathrm{Z}(r, s)$ and the parts $\mathrm{N}(r, s)$ of Definition 4.1.7 are stable, and we make no claim for them.

Lean: part 2 for the class is `Singularity.IsInT7Class.of_finiteDimensional` and the lemmas of Volume 9, Proposition 11.2.9. Part 1 for one step is `Singularity.existsUnique_valuationSubring_comap_eq`.

*Proof.* 1. The function $y \mapsto \nu(y^q)/q$ is a valuation of $L$ that extends $\nu$ (Volume 9, Section 11.1, Exercise 5), so an extension exists. Let $w$ be any extension. For $y \in L$ we have $y^q \in K$ and $w(y^q) = q\,w(y)$. So $w(y) \ge 0$ if and only if $\nu(y^q) \ge 0$. This fixes $\mathcal{O}_w$, and so it fixes $w$ up to equivalence.

2. The field $L$ is a function field over $k$ of dimension $\operatorname{trdeg}_k K$, and conversely (Volume 9, Lemma 11.2.1). For $y \in L^\times$ we have $q\,w(y) = \nu(y^q) \in \Gamma_K$. So $q\Gamma_L \subseteq \Gamma_K \subseteq \Gamma_L$. Multiplication by $q$ is injective on the torsion free group $\Gamma_L$, so $q\Gamma_L \cong \Gamma_L$ as ordered groups. If $\Gamma_K$ embeds in $\mathbb{R}$ as an ordered group, then so does $\Gamma_L \cong q\Gamma_L \subseteq \Gamma_K$. If $\Gamma_L$ embeds in $\mathbb{R}$, then so does its subgroup $\Gamma_K$. Both groups are nonzero if one is, because $q\Gamma_L \subseteq \Gamma_K \subseteq \Gamma_L$. So $\nu$ has rank one if and only if $w$ has rank one. The rational ranks satisfy $\operatorname{rr}(\Gamma_L) = \operatorname{rr}(q\Gamma_L) \le \operatorname{rr}(\Gamma_K) \le \operatorname{rr}(\Gamma_L)$. If $\Gamma_L$ is finitely generated, its subgroup $\Gamma_K$ is finitely generated. If $\Gamma_K$ is finitely generated, its subgroup $q\Gamma_L \cong \Gamma_L$ is finitely generated. For the residue fields, $k \subseteq \kappa_\nu \subseteq \kappa_w$, and for $y \in \mathcal{O}_w$ the residue of $y^q$ is the $q$-th power of the residue of $y$, and it lies in $\kappa_\nu$. So $\kappa_w$ is algebraic over $\kappa_\nu$. If $\kappa_\nu = k$, then $\kappa_w$ is algebraic over the algebraically closed field $k$, so $\kappa_w = k$. If $\kappa_w = k$, then $k \subseteq \kappa_\nu \subseteq k$.

3. By part 2, the dimension, the rank one, the residue field $k$, the rational rank and the finite generation of the value group are the same for $(K, \nu)$ and $(L, w)$. This gives the first three classes, for property 1 with part 1, and for property 2 with $M$ in place of $K$ and $F$ in place of $L$. The cells of Volume 9 are Volume 9, Corollary 11.2.7, parts 1 and 2. The last claim is clear from Definition 5.1.3. $\square$

### The statements

**Definition 5.1.5 (the ascent, the descent and their weaker forms).** Let $c \subseteq \mathcal{C}(m, k)$ be a class.

1. $\mathrm{Asc}(c)$, the ascent in the model form: for each $(K, \nu) \in c$, each step $K \subseteq L$ of degree $p$ with the extension $w$ of $\nu$, and each affine model $A$ of $K/k$ with $A \subseteq \mathcal{O}_\nu$ and $A_{\mathfrak{p}_A}$ regular, there is an affine model $B$ of $L/k$ with $A \subseteq B \subseteq \mathcal{O}_w$ and $B_{\mathfrak{p}_B}$ regular.
2. $\mathrm{Desc}(c)$, the descent in the model form: for each $(M, \nu) \in c$, each subfield $M'$ with $M^p \subseteq M' \subseteq M$ and $[M : M'] = p$, and each affine model $B$ of $M/k$ with $B \subseteq \mathcal{O}_\nu$ and $B_{\mathfrak{p}_B}$ regular, there is an affine model $A$ of $M'/k$ with $B \cap M' \subseteq A \subseteq \mathcal{O}_\nu$ and $A_{\mathfrak{p}_A}$ regular.
3. $\mathrm{Asc}^{\mathrm{ff}}(c)$, the ascent in the function field form: for each $(K, \nu) \in c$ with local uniformization and each step $K \subseteq L$ of degree $p$, the extension $w$ has local uniformization.
4. $\mathrm{Desc}^{\mathrm{ff}}(c)$, the descent in the function field form: for each $(M, \nu) \in c$ with local uniformization and each $M'$ as in part 2, the restriction of $\nu$ to $M'$ has local uniformization.
5. $\mathrm{Desc}^{\mathrm{w}}(c)$, the weak descent: for $(M, \nu)$, $M'$ and $B$ as in part 2, the restriction of $\nu$ to $M'$ has a regular center on some affine model of $M'/k$.

Status: definitions. Part 1 is target G5 of the plan in the model form, and part 2 is target G5.1 in the model form. By Lemma 5.1.2, part 2, the condition on $M'$ in part 2 says that $M' \subseteq M$ is a step of degree $p$. The ring $B \cap M'$ is an affine model of $M'/k$ by Lemma 5.1.6. Part 3 is Target T7 of Volume 9, Definition 11.1.2, on the class $c$. Part 5 has no containment, and it is the wording of target G5.1 in the target tree of the plan (Remark 5.1.13).

Lean: part 1 is equivalent to `Singularity.RegularCenterPthRootStep p m` on the class $\mathcal{C}(m, k)$ (Proposition 5.1.10). Part 3 is `Singularity.LocalUniformizationPthRootStep p m`. Parts 2, 4 and 5 are not in Lean. Issue G5.1-1 of the plan will state part 2.

The containment $B \cap M' \subseteq A$ in part 2 is the descent analogue of $A \subseteq B$ in part 1. It is the part of $B$ that lies in the smaller field, and Proposition 5.1.10 shows that it is what keeps a finite set along the descent.

### Three lemmas

**Lemma 5.1.6 (the affine model lemma).** Let $F/k$ be a function field, let $B$ be an affine model of $F/k$, let $q = p^e$, and let $M'$ be a field with $F^q \subseteq M' \subseteq F$.

1. The set $B^q = \{b^q : b \in B\}$ is a subring of $B$. If $B = k[x_1, \dots, x_n]$, then $B^q = k[x_1^q, \dots, x_n^q]$, and $B^q$ is an affine model of $F^q/k$.
2. The ring $B$ is a finite $B^q$-module. It is generated by the monomials $x_1^{\alpha_1} \cdots x_n^{\alpha_n}$ with $0 \le \alpha_i < q$.
3. The ring $B \cap M'$ contains $B^q$, it is a finite $B^q$-module, and it is a finitely generated $k$-algebra.
4. The fraction field of $B \cap M'$ is $M'$. So $B \cap M'$ is an affine model of $M'/k$.
5. Let $\nu$ be a valuation of $F/k$ with $B \subseteq \mathcal{O}_\nu$. Then $B \cap M' \subseteq \mathcal{O}_\nu \cap M'$, and the center of $\nu$ on $B \cap M'$ is $\mathfrak{p}_B \cap M'$.

Status: proved here, elementary. The local ring of $B \cap M'$ at the center need not be regular when $B_{\mathfrak{p}_B}$ is regular (Example 5.1.15).

Lean: not in Lean. The plan proposes the name `affineModel_inter_of_pow_le`.

*Proof.* 1. The map $b \mapsto b^q$ is a ring homomorphism in characteristic $p$, and it is injective. So $B^q$ is a subring of $F$. It lies in $B$, because $B$ is a ring. It is generated as a ring by $k^q = k$ and the elements $x_i^q$, so $B^q = k[x_1^q, \dots, x_n^q]$. Its fraction field is the image of $F$ under the same map, that is $F^q$.

2. Each element of $B$ is a $k$-linear combination of monomials $x^\beta = x_1^{\beta_1} \cdots x_n^{\beta_n}$. Write $\beta_i = q\gamma_i + \alpha_i$ with $0 \le \alpha_i < q$. Then $x^\beta = (x^\gamma)^q x^\alpha$ and $(x^\gamma)^q \in B^q$. For $c \in k$ we have $c = (c^{1/q})^q \in B^q$, because $k$ is perfect. So $c\,x^\beta \in B^q x^\alpha$.

3. We have $B^q \subseteq B$ and $B^q \subseteq F^q \subseteq M'$, so $B^q \subseteq B \cap M'$. The set $B \cap M'$ is closed under the operations of $B$, so it is a $B^q$-submodule of $B$. The ring $B^q$ is a finitely generated $k$-algebra, so it is noetherian. A submodule of a finite module over a noetherian ring is finite. Let $g_1, \dots, g_s$ generate $B \cap M'$ as a $B^q$-module. Then $B \cap M' = k[x_1^q, \dots, x_n^q, g_1, \dots, g_s]$.

4. The fraction field of $B \cap M'$ lies in $M'$. Let $y \in M'$. Write $y = b/c$ with $b, c \in B$ and $c \ne 0$. Then $y = bc^{q-1}/c^q$. Here $c^q \in B^q \subseteq B \cap M'$, and $bc^{q-1} = y\,c^q$ lies in $B$ and in $M'$. So $y$ is a fraction of two elements of $B \cap M'$.

5. This is clear from $\mathfrak{m}_\nu \cap (B \cap M') = (\mathfrak{m}_\nu \cap B) \cap M'$. $\square$

**Lemma 5.1.7 (the Frobenius transport).** Let $F/k$ be a function field, let $\nu$ be a valuation of $F/k$, let $q = p^e$, and let $A$ be an affine model of $F/k$ with $A \subseteq \mathcal{O}_\nu$. Let $w$ be the extension of $\nu$ to $F^{1/q}$ (Lemma 5.1.4, part 1).

1. The ring $A^q$ is an affine model of $F^q/k$ with $A^q \subseteq A$ and $A^q \subseteq \mathcal{O}_\nu$, and its local ring at the center of $\nu$ is isomorphic to $A_{\mathfrak{p}_A}$.
2. The ring $A^{1/q} = \{y \in F^{1/q} : y^q \in A\}$ is an affine model of $F^{1/q}/k$ with $A \subseteq A^{1/q} \subseteq \mathcal{O}_w$, and its local ring at the center of $w$ is isomorphic to $A_{\mathfrak{p}_A}$.

In particular, if $A_{\mathfrak{p}_A}$ is regular, the local rings in parts 1 and 2 are regular.

Status: proved, elementary. It is the argument of Volume 9, Proposition 11.1.6, parts 1 and 2.

Lean: the map $y \mapsto y^q$ is `Singularity.T7ClassClosure.descent`, as in Volume 9, Proposition 11.1.6.

*Proof.* Let $E$ be $F$ or $F^{1/q}$, with the valuation $\nu$ or $w$, and let $\varphi(y) = y^q$ on $E$. It is a field isomorphism from $E$ onto $E^q$, and $\varphi(k) = k$ because $k$ is perfect. For $E = F^{1/q}$ we have $E^q = F$, and $\nu(\varphi(y)) = q\,w(y)$. For $E = F$ we have $\nu(\varphi(y)) = q\,\nu(y)$. In both cases $\varphi$ maps the valuation ring of $E$ onto $\mathcal{O}_\nu \cap E^q$, and the maximal ideal onto $\mathfrak{m}_\nu \cap E^q$. If $A' \subseteq E$ is an affine model of $E/k$ in the valuation ring, then $\varphi(A') = k[\varphi(\text{generators})]$ is an affine model of $E^q/k$ in $\mathcal{O}_\nu$, the center of $\nu$ on $\varphi(A')$ is the image of the center on $A'$, and $\varphi$ induces an isomorphism of the local rings at the centers. Part 1 is the case $E = F$, $A' = A$, with $A^q \subseteq A$ as in Lemma 5.1.6, part 1. Part 2 is the case $E = F^{1/q}$ with $A' = \varphi^{-1}(A) = A^{1/q}$: the ring $\varphi^{-1}(A)$ is generated over $k = \varphi^{-1}(k)$ by the inverse images of the generators of $A$, its fraction field is $\varphi^{-1}(F) = F^{1/q}$, and $\varphi$ maps it onto $A$. For $a \in A$ we have $a^q \in A$, so $A \subseteq A^{1/q}$. $\square$

**Lemma 5.1.8 (the roots, Volume 9, Lemma 11.1.7).** Let $F/k$ be a function field, let $\nu$ be a valuation of $F/k$, and let $A$ be an affine model of $F/k$ with $A \subseteq \mathcal{O}_\nu$ and $R = A_{\mathfrak{p}_A}$ regular. Let $T \subseteq F$ be finite, and assume that each $g \in T$ has a power $g^n \in A$ with $n \ge 1$. Then $A[T]$ is an affine model of $F/k$ with $T \subseteq A[T] \subseteq \mathcal{O}_\nu$, and its local ring at the center of $\nu$ is $R$.

Status: proved in this handbook, Volume 9, Lemma 11.1.7. The key point is that a regular local ring is integrally closed.

Lean: `Singularity.HasRegularCenter.union_of_pow_mem`

### The theorem of Temkin

**Theorem 5.1.9 (Temkin, the affine form).** Let $F/k$ be a function field, let $\nu$ be a valuation of $F/k$, and let $S \subseteq \mathcal{O}_\nu$ be finite. There are a finite purely inseparable extension $L/F$, with the extension $w$ of $\nu$, and an affine model $B$ of $L/k$ with $S \subseteq B \subseteq \mathcal{O}_w$ and $B_{\mathfrak{p}_B}$ regular.

Node: SG0000001G · Lean: the hypothesis `Singularity.localUniformization_inseparable`

Status: cited [Tem13, Theorem 1.3.2], in the affine form of Volume 5, Proposition 4.1.2, and Volume 9, Theorem 11.1.5. It is Theorem 3.4.1 (the known input G3.6) of this volume, over an algebraically closed field. We checked the use against the statement in [Tem13]. There, $K/k$ is a finitely generated field extension, $K^\circ$ is any valuation ring of $K$ that contains $k$, and $X$ is an affine $k$-model of $K^\circ$. The conclusion gives finite purely inseparable extensions $l/k$ and $L/lK$ and an affine model $X'$ that refines $X$, such that the extension of $K^\circ$ to $L$ is centered on a simple $l$-smooth point of the normalization $\mathrm{Nr}_L(X')$. Here $k$ is algebraically closed, so $l = k$. A smooth point is a regular point. Volume 5, Proposition 4.1.2, takes $X = \operatorname{Spec} k[S \cup \{a_1, \dots, a_n\}]$ with $F = k(a_1, \dots, a_n)$ and $a_i \in \mathcal{O}_\nu$, and $B$ is the coordinate ring of an affine open neighbourhood of the center in $\mathrm{Nr}_L(X')$. The normalization is finite over $X'$ [Eis95, Corollary 13.13], and it contains the image of $S$.

The field $L$ depends on $S$. The theorem gives one regular center over $S$ on $L$. It does not give one field $L$ on which $w$ has local uniformization. Every use below takes one set $S$ and uses $L$ only for that set.

### The forms with a finite set

**Proposition 5.1.10 (the model forms keep finite sets).** Let $c \subseteq \mathcal{C}(m, k)$ be a class.

1. $\mathrm{Asc}(c)$ holds if and only if T7$^{\mathrm{rc}}$ holds on $c$: for each $(K, \nu) \in c$, each step $K \subseteq L$ of degree $p$, and each finite $S \subseteq K$, if $\nu$ has a regular center over $S$ on $K$, then $w$ has a regular center over $S$ on $L$.
2. $\mathrm{Desc}(c)$ holds if and only if this holds: for each $(M, \nu) \in c$, each step $M' \subseteq M$ of degree $p$, and each finite $S \subseteq M'$, if $\nu$ has a regular center over $S$ on $M$, then $\nu$ has a regular center over $S$ on $M'$.

Status: proved here, elementary. Part 1 is the remark after Volume 9, Definition 11.1.3, on the class $c$.

Lean: the right side of part 1 on $\mathcal{C}(m, k)$ is `Singularity.RegularCenterPthRootStep p m`. Part 2 is not in Lean.

*Proof.* 1. Assume $\mathrm{Asc}(c)$, and let $A \supseteq S$ be a model on which $\nu$ has a regular center. $\mathrm{Asc}(c)$ gives $B \supseteq A \supseteq S$. Conversely, let $A = k[S]$ with $S$ finite, and assume that $A_{\mathfrak{p}_A}$ is regular. The right side gives a model $B$ of $L/k$ with $S \subseteq B \subseteq \mathcal{O}_w$ and $B_{\mathfrak{p}_B}$ regular. Then $A = k[S] \subseteq B$.

2. Assume $\mathrm{Desc}(c)$, and let $B \supseteq S$ be a model of $M/k$ on which $\nu$ has a regular center. Then $S \subseteq B \cap M'$, and $\mathrm{Desc}(c)$ gives $A \supseteq B \cap M' \supseteq S$. Conversely, let $B$ be as in Definition 5.1.5, part 2. By Lemma 5.1.6, part 3, with $q = p$, there is a finite set $T$ with $B \cap M' = k[T]$. Then $\nu$ has a regular center over $T$ on $M$, on the model $B$. The right side gives a model $A$ of $M'/k$ with $T \subseteq A \subseteq \mathcal{O}_\nu$ and $A_{\mathfrak{p}_A}$ regular. Then $B \cap M' = k[T] \subseteq A$. $\square$

### The tower equivalence

**Theorem 5.1.11 (the tower equivalence).** Let $c \subseteq \mathcal{C}(m, k)$ be a stable class.

1. $\mathrm{Desc}(c)$ implies $\mathrm{Asc}(c)$.
2. $\mathrm{Asc}(c)$ implies $\mathrm{Desc}(c)$.
3. $\mathrm{LU}(c)$ implies $\mathrm{Asc}(c)$ and $\mathrm{Desc}(c)$.
4. Given Theorem 5.1.9, $\mathrm{Desc}(c)$ implies $\mathrm{LU}(c)$, and $\mathrm{Asc}(c)$ implies $\mathrm{LU}(c)$.
5. So, given Theorem 5.1.9, $\mathrm{LU}(c)$, $\mathrm{Asc}(c)$ and $\mathrm{Desc}(c)$ are equivalent. Parts 1, 2 and 3 do not use Theorem 5.1.9.

Status: proved here, given the cited Theorem 5.1.9 in part 4. It is a result of this project with no outside reading. The equivalence of $\mathrm{Asc}(c)$ with $\mathrm{LU}(c)$ on the cells of Volume 9 is Volume 9, Theorem 11.1.8, part 3. As far as we know, the proof of parts 1 and 2 with no use of Theorem 5.1.9 is new. The statement is elementary, and we do not claim that it is deep. The node SG000000BR, the model ascent $\mathrm{PILU}_4$ of dimension 4, is a statement of the same kind as $\mathrm{Asc}(\mathcal{C}(4, k))$, for all valuations of dimension 4. We do not compare the two forms here.

Lean: the second claim of part 4 for the class $\mathcal{C}(m, k)$ is `Singularity.hasLocalUniformization_of_regularCenterPthRootStep` (tamnd/singularity-lean#838), with the hypotheses `Singularity.localUniformization_inseparable` and `Singularity.RegularCenterPthRootStep p m`. Part 3 for the ascent and one pair is `Singularity.T7Proof.hasRegularCenter_image_of_hasLocalUniformization`. Parts 1 and 2, the descent, and the restriction to a stable class are not in Lean. The plan proposes the name `ascent_iff_insDesc` for parts 1 and 2. It needs no Temkin hypothesis.

*Proof.* 1. Assume $\mathrm{Desc}(c)$. Let $(K, \nu) \in c$, let $K \subseteq L$ be a step of degree $p$ with the extension $w$, and let $A$ be an affine model of $K/k$ with $A \subseteq \mathcal{O}_\nu$ and $A_{\mathfrak{p}_A}$ regular. Let $N = K^{1/p}$, taken in an algebraic closure of $L$. By Lemma 5.1.2, part 2, $L^p \subseteq K$, so $L \subseteq N$. By Lemma 5.1.2, part 4, $N/K$ is finite and purely inseparable, so $N/L$ is finite and purely inseparable. Let $w_N$ be the extension of $\nu$ to $N$. Its restriction to $L$ extends $\nu$, so it is $w$ by Lemma 5.1.4, part 1. We write $w$ for $w_N$. By property 1 of Definition 5.1.3, $(N, w) \in c$.

By Lemma 5.1.7, part 2, with $q = p$, the ring $A^{1/p}$ is an affine model of $N/k$ with $A \subseteq A^{1/p} \subseteq \mathcal{O}_w$, and its local ring at the center of $w$ is regular. By Lemma 5.1.2, part 3, there are fields $L = E_0 \subsetneq E_1 \subsetneq \dots \subsetneq E_t = N$ such that each $E_{i-1} \subseteq E_i$ is a step of degree $p$. Each $N/E_i$ is finite and purely inseparable, so $(E_i, w) \in c$ by property 2 of Definition 5.1.3. By Lemma 5.1.2, part 2, $E_i^p \subseteq E_{i-1}$ and $[E_i : E_{i-1}] = p$.

We build affine models $B_t, B_{t-1}, \dots, B_0$ such that $B_i$ is an affine model of $E_i/k$ with $A \subseteq B_i \subseteq \mathcal{O}_w$ and with a regular local ring at the center of $w$. Let $B_t = A^{1/p}$. Let $i \ge 1$, and let $B_i$ be built. Apply $\mathrm{Desc}(c)$ to the pair $(E_i, w) \in c$, the subfield $E_{i-1}$ and the model $B_i$. It gives an affine model $B_{i-1}$ of $E_{i-1}/k$ with $B_i \cap E_{i-1} \subseteq B_{i-1} \subseteq \mathcal{O}_w$ and with a regular local ring at the center. We have $A \subseteq K \subseteq L \subseteq E_{i-1}$ and $A \subseteq B_i$, so $A \subseteq B_i \cap E_{i-1} \subseteq B_{i-1}$. The model $B = B_0$ of $L/k$ has $A \subseteq B \subseteq \mathcal{O}_w$ and $B_{\mathfrak{p}_B}$ regular. If $t = 0$, then $B = A^{1/p}$.

2. Assume $\mathrm{Asc}(c)$. Let $(M, \nu) \in c$, let $M'$ be a subfield with $M^p \subseteq M' \subseteq M$ and $[M : M'] = p$, and let $B$ be an affine model of $M/k$ with $B \subseteq \mathcal{O}_\nu$ and $B_{\mathfrak{p}_B}$ regular. By Lemma 5.1.7, part 1, with $q = p$, the ring $B^p$ is an affine model of $M^p/k$ with $B^p \subseteq \mathcal{O}_\nu$, and its local ring at the center of $\nu$ is regular. By Lemma 5.1.2, part 4, $M/M^p$ is finite and purely inseparable, so $M'/M^p$ is finite and purely inseparable. By Lemma 5.1.2, part 3, there are fields $M^p = E_0 \subsetneq E_1 \subsetneq \dots \subsetneq E_t = M'$ such that each $E_{i-1} \subseteq E_i$ is a step of degree $p$. Each $M/E_i$ is finite and purely inseparable, so $(E_i, \nu) \in c$ by property 2 of Definition 5.1.3. The valuation $\nu$ of $E_i$ is the extension of $\nu$ of $E_{i-1}$, and it is the only one (Lemma 5.1.4, part 1).

We build affine models $A_0 \subseteq A_1 \subseteq \dots \subseteq A_t$ such that $A_i$ is an affine model of $E_i/k$ with $A_i \subseteq \mathcal{O}_\nu$ and with a regular local ring at the center of $\nu$. Let $A_0 = B^p$. Let $i \ge 1$, and let $A_{i-1}$ be built. Apply $\mathrm{Asc}(c)$ to the pair $(E_{i-1}, \nu) \in c$, the step $E_{i-1} \subseteq E_i$ and the model $A_{i-1}$. It gives $A_i$ with $A_{i-1} \subseteq A_i \subseteq \mathcal{O}_\nu$. So $A_t$ is an affine model of $M'/k$ with $B^p \subseteq A_t \subseteq \mathcal{O}_\nu$ and with a regular local ring at the center.

By Lemma 5.1.6, part 3, with $q = p$, there is a finite set $T$ with $B \cap M' = k[T]$. For $g \in T$ we have $g \in B$, so $g^p \in B^p \subseteq A_t$. By Lemma 5.1.8, applied to the field $M'$, the model $A_t$ and the set $T$, the ring $A = A_t[T]$ is an affine model of $M'/k$ with $A \subseteq \mathcal{O}_\nu$, and its local ring at the center is the regular local ring of $A_t$. Since $A$ is a $k$-algebra that contains $T$, we have $B \cap M' = k[T] \subseteq A$.

3. Assume $\mathrm{LU}(c)$. For the ascent, let $(K, \nu)$, $L$, $w$ and $A$ be as in Definition 5.1.5, part 1, and write $A = k[S]$ with $S$ finite. By property 1 of Definition 5.1.3, $(L, w) \in c$, so $w$ has local uniformization. We have $S \subseteq A \subseteq \mathcal{O}_\nu \subseteq \mathcal{O}_w$. So there is an affine model $B$ of $L/k$ with $S \subseteq B \subseteq \mathcal{O}_w$ and $B_{\mathfrak{p}_B}$ regular, and $A = k[S] \subseteq B$. For the descent, let $(M, \nu)$, $M'$ and $B$ be as in Definition 5.1.5, part 2. By property 2 of Definition 5.1.3, $(M', \nu) \in c$. By Lemma 5.1.6, parts 3 and 5, $B \cap M' = k[T]$ with $T$ finite and $T \subseteq \mathcal{O}_\nu \cap M'$. Local uniformization of $\nu$ on $M'$ for the set $T$ gives an affine model $A$ of $M'/k$ with $T \subseteq A \subseteq \mathcal{O}_\nu$ and $A_{\mathfrak{p}_A}$ regular, and $B \cap M' = k[T] \subseteq A$.

4. Assume $\mathrm{Desc}(c)$. Let $(F, \nu) \in c$ and let $S \subseteq \mathcal{O}_\nu$ be finite. Theorem 5.1.9 gives a finite purely inseparable extension $L/F$, the extension $w$ of $\nu$, and an affine model $B$ of $L/k$ with $S \subseteq B \subseteq \mathcal{O}_w$ and $B_{\mathfrak{p}_B}$ regular. By property 1 of Definition 5.1.3, $(L, w) \in c$. By Lemma 5.1.2, part 3, there are fields $F = E_0 \subsetneq \dots \subsetneq E_t = L$ such that each $E_{i-1} \subseteq E_i$ is a step of degree $p$, and $(E_i, w) \in c$ by property 2. As in the proof of part 1, starting from $B_t = B$, $\mathrm{Desc}(c)$ gives affine models $B_i$ of $E_i/k$ with $B_i \subseteq \mathcal{O}_w$, with regular local rings at the centers, and with $B_i \cap E_{i-1} \subseteq B_{i-1}$. Since $S \subseteq F \subseteq E_{i-1}$, induction gives $S \subseteq B_i$ for each $i$. The model $B_0$ of $F/k$ has $S \subseteq B_0 \subseteq \mathcal{O}_w \cap F = \mathcal{O}_\nu$ and a regular local ring at the center. Since $S$ was arbitrary, $\nu$ has local uniformization. The second claim follows from part 2 and the first claim. Volume 9, Theorem 11.1.8, part 1, gives a direct proof of the second claim on the cells of Volume 9. That proof goes up the tower from $L^q$ to $F$ and uses Lemma 5.1.8 at the end.

5. Parts 3 and 4 give the equivalences. Parts 1 to 3 use only Lemmas 5.1.2 to 5.1.8. $\square$

So the descent and the ascent carry the same information on each stable class. The descent goes down from a regular model of $K^{1/p}$, which is free by the Frobenius transport. The ascent goes up from a regular model of $M^p$, which is also free. The two proofs use the class only through properties 1 and 2 of Definition 5.1.3, so the theorem holds cell by cell, and in each part of a cell that is stable.

### The function field forms

**Proposition 5.1.12 (the function field forms).** Let $c \subseteq \mathcal{C}(m, k)$ be a stable class.

1. $\mathrm{LU}(c)$ implies $\mathrm{Asc}^{\mathrm{ff}}(c)$ and $\mathrm{Desc}^{\mathrm{ff}}(c)$.
2. $\mathrm{Asc}(c)$ implies $\mathrm{Asc}^{\mathrm{ff}}(c)$, and $\mathrm{Desc}(c)$ implies $\mathrm{Desc}^{\mathrm{ff}}(c)$. These implications do not use Theorem 5.1.9.
3. Let $\mathrm{UT}(c)$ be the statement: for each $(F, \nu) \in c$ there is a finite purely inseparable extension $L/F$ such that the extension $w$ of $\nu$ to $L$ has local uniformization. If $\mathrm{UT}(c)$ and $\mathrm{Asc}^{\mathrm{ff}}(c)$ hold, then $\mathrm{LU}(c)$ holds. If $\mathrm{UT}(c)$ and $\mathrm{Desc}^{\mathrm{ff}}(c)$ hold, then $\mathrm{LU}(c)$ holds.
4. We do not know a proof that $\mathrm{Asc}^{\mathrm{ff}}(c)$, $\mathrm{Desc}^{\mathrm{ff}}(c)$ or $\mathrm{Desc}^{\mathrm{w}}(c)$ implies $\mathrm{LU}(c)$, even given Theorem 5.1.9.

Status: parts 1 to 3 are proved here, elementary. Part 4 is open: these three implications are open for $m \ge 4$ and $c = \mathcal{C}(m, k)$. $\mathrm{UT}(c)$ follows from $\mathrm{LU}(c)$ with $L = F$, and it is open for $m \ge 4$. It is stronger than Theorem 5.1.9, because there the field $L$ depends on the finite set.

Lean: the first claim of part 1 for one pair is `Singularity.T7Assembly.hasLocalUniformization_of_step`. Parts 2 to 4 are not in Lean.

*Proof.* 1. By Definition 5.1.3, the pairs $(L, w)$ and $(M', \nu)$ of Definition 5.1.5, parts 3 and 4, lie in $c$, so they have local uniformization.

2. Assume $\mathrm{Asc}(c)$. Let $(K, \nu) \in c$ have local uniformization, let $K \subseteq L$ be a step of degree $p$, and let $S \subseteq \mathcal{O}_w$ be finite. By Lemma 5.1.2, part 2, $S^p = \{s^p : s \in S\} \subseteq K \cap \mathcal{O}_w = \mathcal{O}_\nu$. Local uniformization of $\nu$ gives a model $A \supseteq S^p$ of $K/k$ with a regular center. $\mathrm{Asc}(c)$ gives a model $B \supseteq A$ of $L/k$ with a regular center. Lemma 5.1.8 with the set $S$ gives the model $B[S] \supseteq S$ with the same regular local ring. Now assume $\mathrm{Desc}(c)$. Let $(M, \nu) \in c$ have local uniformization, let $M'$ be as in Definition 5.1.5, part 2, and let $S \subseteq \mathcal{O}_\nu \cap M'$ be finite. Local uniformization on $M$ gives a model $B \supseteq S$ of $M/k$ with a regular center. Then $S \subseteq B \cap M'$, and $\mathrm{Desc}(c)$ gives a model $A \supseteq B \cap M' \supseteq S$ of $M'/k$ with a regular center.

3. Let $(F, \nu) \in c$, and let $L$ be as in $\mathrm{UT}(c)$. By Lemma 5.1.2, part 1, there is $q$ with $L^q \subseteq F$. Assume $\mathrm{Desc}^{\mathrm{ff}}(c)$. Take the steps $F = E_0 \subsetneq \dots \subsetneq E_t = L$ of Lemma 5.1.2, part 3. Each $(E_i, w)$ lies in $c$, and $E_{i-1}$ is a subfield of $E_i$ as in Definition 5.1.5, part 2. Going down from $E_t = L$, $\mathrm{Desc}^{\mathrm{ff}}(c)$ gives local uniformization on each $E_i$, and so on $F$. Now assume $\mathrm{Asc}^{\mathrm{ff}}(c)$. Let $K_0 = L^q$ and $\varphi(y) = y^q$. As in the proof of Lemma 5.1.7, $\varphi$ is an isomorphism from $L$ onto $K_0$ that maps $k$ onto $k$, $\mathcal{O}_w$ onto $\mathcal{O}_\nu \cap K_0$, affine models onto affine models, and centers onto centers, with isomorphic local rings. So $\nu$ has local uniformization on $K_0$ (Volume 9, Section 11.1, Exercise 4). We have $F^q \subseteq L^q = K_0 \subseteq F$, so $F/K_0$ is finite and purely inseparable, and $(K_0, \nu) \in c$. Take the steps $K_0 = E_0 \subsetneq \dots \subsetneq E_t = F$. Going up, $\mathrm{Asc}^{\mathrm{ff}}(c)$ gives local uniformization on each $E_i$, and so on $F$.

4. We explain the obstacle. To go up a tower with $\mathrm{Asc}^{\mathrm{ff}}(c)$ we need local uniformization at the bottom. Theorem 5.1.9 gives a field $L$ and the bottom field $K_0 = L^q$, but both depend on the finite set $S$, and on $K_0$ we get one regular center over $S^q$ only. To go down a tower with $\mathrm{Desc}^{\mathrm{ff}}(c)$ we need local uniformization on $L$, and we have one regular center over $S$ only. This is Volume 9, Remark 11.1.9. $\mathrm{Desc}^{\mathrm{w}}(c)$ gives a regular center on $M'$ but forgets the finite set, so in the proof of Theorem 5.1.11, part 4, we lose $S$ after the first step. $\square$

**Remark 5.1.13 (the statements of the plan).** The target tree of the plan states target G5 in the function field form $\mathrm{Asc}^{\mathrm{ff}}$, that is Target T7 in each dimension, and it says that this is equivalent to local uniformization given Theorem 5.1.9. It states target G5.1 as $\mathrm{Desc}^{\mathrm{w}}$, with no containment. By Proposition 5.1.12, part 4, these two equivalences are open as stated. Theorem 5.1.11 proves them for the model forms $\mathrm{Asc}$ and $\mathrm{Desc}$. So we suggest the following for the Lean statements. The statement `Singularity.General.G5` of issue G5-1 should be the model form, that is `Singularity.RegularCenterPthRootStep p m` (T7$^{\mathrm{rc}}$) for each dimension $m$, or $\mathrm{Asc}$ on a stable class. The statement of G5.1 for issue G5.1-1 should be $\mathrm{Desc}$ with the containment $B \cap M' \subseteq A$. The function field forms then follow (Proposition 5.1.12, part 2) and can stay as weaker consequences.

Status: a remark on statements. It adds no claim beyond Proposition 5.1.12.

**Remark 5.1.14 (the descent as a kernel).** Let $M' \subseteq M$ be a step of degree $p$, and write $M = M'(b)$ with $b^p \in M'$. The polynomial $X^p - b^p$ has derivative zero, so there is a unique $M'$-linear derivation $D$ of $M$ with $D(b) = 1$. Then $D\big(\sum_{i < p} c_i b^i\big) = \sum_{0 < i < p} i\,c_i b^{i-1}$, so $\ker D = M'$, and $B \cap M' = \ker(D|_B)$ for each affine model $B$ of $M/k$. So the ring $B \cap M'$ is the ring of the constants of a derivation, and Example 5.1.15 shows that such a ring can be singular when $B$ is regular. The descent asks for a regular model of $M'$ over this ring of constants.

Status: proved, elementary (Exercise 6).

Lean: not in Lean.

### Examples

**Example 5.1.15 (regularity does not descend, and a descent model).** Let $M = k(x, y)$, and let $\alpha$ be an irrational real number with $p - 1 < \alpha < p$. Let $\nu$ be the monomial valuation with $\nu(x) = 1$ and $\nu(y) = \alpha$, so $\nu\big(\sum c_{ij} x^i y^j\big) = \min\{i + j\alpha : c_{ij} \ne 0\}$ (Volume 3, Example 2.1.8). Its value group is $\mathbb{Z} + \mathbb{Z}\alpha$ and its residue field is $k$, so $(M, \nu)$ lies in the cell $(2, 0)$. For $p = 2$ one can take $\alpha = \sqrt 2$, which is the valuation of Volume 9, Example 11.1.10.

*The step.* The monomials $x^i y^j$ with $0 \le i, j < p$ form a basis of $M$ over $M^p = k(x^p, y^p)$. Let $M' = M^p(xy) = k(x^p, y^p, xy)$. The elements $(xy)^i = x^i y^i$, $0 \le i < p$, are part of the basis, so they are a basis of $M'$ over $M^p$, and $[M' : M^p] = p$. So $[M : M'] = p$ and $M^p \subseteq M'$, as in Definition 5.1.5, part 2.

*The ring $B \cap M'$.* Let $B = k[x, y]$. Both $x$ and $y$ have positive value, so $B \subseteq \mathcal{O}_\nu$, the center is $(x, y)$, and $B_{(x, y)}$ is regular. We claim $B \cap M' = k[x^p, y^p, xy]$. The inclusion $\supseteq$ is clear. Let $f \in B \cap M'$. Group the monomials of $f$ by the residues of their exponents modulo $p$: $f = \sum_{0 \le i, j < p} g_{ij} x^i y^j$ with $g_{ij} \in k[x^p, y^p]$. Since $f \in M'$, the coordinates of $f$ in the basis $x^i y^j$ over $M^p$ vanish for $i \ne j$. So $f = \sum_i g_{ii} (xy)^i \in k[x^p, y^p, xy]$. Let $U, V, W$ map to $x^p, y^p, xy$. The kernel of $k[U, V, W] \to B \cap M'$ contains $W^p - UV$. The ring $k[U, V, W]/(W^p - UV)$ is a domain of dimension 2, because $W^p - UV$ is irreducible, and $B \cap M'$ is a domain of dimension $\operatorname{trdeg}_k M' = 2$. A surjection between affine domains of the same dimension is an isomorphism. So $B \cap M' \cong k[U, V, W]/(W^p - UV)$. The center of $\nu$ on it is $(U, V, W)$, because all three elements have positive value. The element $W^p - UV$ lies in $(U, V, W)^2$, so the local ring at the center has embedding dimension 3 and dimension 2. It is singular. So regularity does not descend along $B \mapsto B \cap M'$.

*A descent model.* Let $u = x^p$ and $v = y x^{1-p} = (xy)\,x^{-p}$. Then $u, v \in M'$ and $\nu(v) = \alpha - (p - 1) > 0$. We have $xy = uv$ and $y^p = v^p x^{p(p-1)} = v^p u^{p-1}$, so $k(u, v) \supseteq k(x^p, y^p, xy) = M'$, and $k(u, v) = M'$. The elements $u$ and $v$ are algebraically independent, because $\operatorname{trdeg}_k M' = 2$. So $A = k[u, v]$ is a polynomial ring and an affine model of $M'/k$, with $A \subseteq \mathcal{O}_\nu$ and the regular center $(u, v)$. It contains $x^p = u$, $y^p = v^p u^{p-1}$ and $xy = uv$, so $B \cap M' \subseteq A$. This is the conclusion of $\mathrm{Desc}$ for this $B$. It is also what the proof of Theorem 5.1.11, part 2, builds: there $t = 1$, the model $A_1 = A$ contains $B^p = k[x^p, y^p]$, and $A_1[T] = A$ for $T = \{x^p, y^p, xy\}$.

*The ascent back.* The model $B' = k[x, v] = k[x, y x^{1-p}]$ of $M/k$ contains $A$, because $u = x^p$. It is a polynomial ring with the regular center $(x, v)$, and $y = v x^{p-1} \in B'$. So $B'$ is the conclusion of $\mathrm{Asc}$ for the step $M' \subseteq M$ and the model $A$.

Status: proved here, elementary. The valuation lies in the cell $(2, 0)$, where local uniformization is known (Theorem 4.3.1). We use it only to show the objects of this section with numbers.

**Example 5.1.16 (an immediate step).** Let $M = k(x, y)$ with the valuation $\nu = \operatorname{ord}_t \circ \iota$ of Example 4.1.10 for $m = 2$, where $\iota(x) = t$ and $\iota(y) = \varphi \in tk[[t]]$ with $t$ and $\varphi$ algebraically independent over $k$. Assume $\varphi - t \in t^2 k[[t]]$, so $\nu(y) = 1$. The pair lies in the cell $(1, 1)$. Let $M' = k(x^p, y)$. Then $M = M'(x)$, $x^p \in M'$, $x \notin M'$, so $M' \subseteq M$ is a step of degree $p$. We have $\Gamma_{M'} = \mathbb{Z} = \Gamma_M$, because $\nu(y) = 1$, and both residue fields are $k$. So the step has ramification index 1 and residue degree 1: it is immediate. Let $B = k[x, y]$, with the regular center $(x, y)$. The elements $1, x, \dots, x^{p-1}$ form a basis of $M$ over $M'$, and each $f \in B$ is $\sum_{i < p} g_i(x^p, y)\,x^i$ with polynomials $g_i$. As in Example 5.1.15, $f \in M'$ if and only if $g_i = 0$ for $i \ge 1$. So $B \cap M' = k[x^p, y]$, a polynomial ring with the regular center $(x^p, y)$, and $A = B \cap M'$ solves $\mathrm{Desc}$. In this example the descent is free, and the ascent from $A$ back to $M$ is the model $B$.

Status: proved here, elementary. Immediate steps are the hard case of the degree $p$ step, and Chapter 6 is about them. This example shows only that an immediate step can have a regular ring of constants.

### Exercises

1. Let $M = k(x, y)$ and $M' = k(x^p, y^p, x + y)$. Show that $[M : M'] = p$, and that $k[x, y] \cap M' = k[x + y, y^p]$. Hint: use the basis $(x + y)^i y^j$ of $M$ over $M^p$. Show that this ring is regular.
2. In Example 5.1.15 with $p = 2$ and $0 < \alpha < 1$, find an affine model $A$ of $M'/k$ with $k[x^2, y^2, xy] \subseteq A \subseteq \mathcal{O}_\nu$ and a regular center. Hint: try $A = k[y^2, x y^{-1}]$.
3. Show directly, without Theorem 5.1.11, that $\mathrm{LU}(c)$ implies $\mathrm{Desc}^{\mathrm{w}}(c)$, and that $\mathrm{Desc}(c)$ implies $\mathrm{Desc}^{\mathrm{w}}(c)$.
4. Show that the subclass of $\mathcal{C}(m, k)$ of the pairs with $\Gamma \cong \mathbb{Z}^r$ is stable. Hint: Lemma 5.1.4, part 2, and the fact that a finitely generated torsion free group is free.
5. Let $c$ be a stable class. Show that $\mathrm{UT}(c)$ and $\mathrm{Asc}^{\mathrm{ff}}(c)$ hold if and only if $\mathrm{LU}(c)$ holds.
6. Prove Remark 5.1.14. Hint: the derivation of $M'[X]$ given by $d/dX$ maps the ideal $(X^p - b^p)$ into itself.
7. In the proof of Theorem 5.1.11, part 1, explain why one cannot apply $\mathrm{Desc}(c)$ to the model $A$ itself. Hint: $A$ lies in $K$, which is below $L$.
8. Let $F/k$ be a function field, $B$ an affine model of $F/k$ and $q = p^e$. Show that $\{y \in F : y^q \in B\} = B$ if $B$ is normal. Show that this fails for $B = k[x^2, x^3]$ and $F = k(x)$.

### What this section does not prove

- It does not prove $\mathrm{Asc}(c)$, $\mathrm{Desc}(c)$ or $\mathrm{LU}(c)$ for any class that was open before. Target G5 stays open for $m \ge 4$.
- It does not prove that the function field forms $\mathrm{Asc}^{\mathrm{ff}}$ (Target T7) and $\mathrm{Desc}^{\mathrm{ff}}$, or the weak descent $\mathrm{Desc}^{\mathrm{w}}$, imply local uniformization (Proposition 5.1.12, part 4).
- It does not prove the theorem of Temkin. Part 4 of Theorem 5.1.11 cites it.
- It does not check whether the complete part and the parts $\mathrm{Z}$ and $\mathrm{N}$ of Definition 4.1.7 are stable classes.
- It gives no Lean proof. The descent is not in Lean.

### Status

- Definitions 5.1.1, 5.1.3 and 5.1.5 are definitions.
- Lemmas 5.1.2, 5.1.4, 5.1.6 and 5.1.7 are proved here, elementary. Lemma 5.1.8 is Volume 9, Lemma 11.1.7, proved in this handbook and in Lean.
- Theorem 5.1.9 is cited [Tem13, Theorem 1.3.2]. In Lean it is a named hypothesis.
- Proposition 5.1.10 is proved here, elementary.
- Theorem 5.1.11 is proved here, parts 1 to 3 with no cited input and part 4 given Theorem 5.1.9. It is a result of this project with no outside reading. In Lean, part 4 for the ascent on $\mathcal{C}(m, k)$ is proved. Parts 1 and 2 are not in Lean.
- Proposition 5.1.12, parts 1 to 3, are proved here, elementary. Part 4 is open.
- Remarks 5.1.13 and 5.1.14 add no claim beyond Proposition 5.1.12 and Exercise 6.
- Examples 5.1.15 and 5.1.16 are proved here, elementary.

### Notes and references

- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), arXiv:0804.1554. Used: Theorem 1.3.2, in the affine form of Theorem 5.1.9, in Theorem 5.1.11, part 4. Remark 1.3.5 there reduces local uniformization to a statement on purely inseparable steps in the model form. This section compares that model form with the descent.
- [Eis95] D. Eisenbud, Commutative Algebra with a View Toward Algebraic Geometry, Springer (1995). Used: Corollary 13.13, the finiteness of the normalization, in Theorem 5.1.9.
- The other inputs are sections of this handbook: Volume 1, Lemma 2.4.1; Volume 3, Example 2.1.8; Volume 5, Proposition 4.1.2 and Theorem 4.3.2; Volume 9, Definitions 2.8.1, 11.1.2, 11.1.3 and 11.1.4, Theorem 11.1.5, Proposition 11.1.6, Lemma 11.1.7, Theorem 11.1.8, Remark 11.1.9, Example 11.1.10, Lemma 11.2.1 and Corollary 11.2.7; and Sections 3.4, 4.1 and 4.3 of this volume.
- The proof of Theorem 5.1.11, parts 3 and 4, follows Volume 5, Theorem 4.3.2, and Volume 9, Theorem 11.1.8. The plan names this result as the tower equivalence of target G5.1.
