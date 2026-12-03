---
title: "Arrow (a): the reduction to rank one"
nodes: []
sources: [NS14, Tem23, CP08, CP19]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Arrow (a): the reduction to rank one

Let $\nu$ be a valuation of rank at least 2 of a function field $F/k$ of transcendence degree $n$. Section 13.3 splits $\nu$ into the coarsening $\nu_1$ and the residue valuation $\bar\nu$ of rank one on the residue field $\kappa_1$ of $\nu_1$. The coarsening has a transcendental residue field, so arrow (b) gives it local uniformization (Section 13.4). The residue valuation lives on a field of lower transcendence degree. This section glues the two results to local uniformization of $\nu$. This is arrow (a) of Target T6. It is Proposition 3.43.8, and this section writes its proof again with each step.

The tool is the gluing lemma (Lemma 13.5.2, which is Lemma 3.43.5). Let $R$ be a local ring of a model at the center of $\nu$, and let $\mathfrak{p}$ be the center of $\nu_1$ on $R$. If the local ring $R_\mathfrak{p}$ and the quotient $R/\mathfrak{p}$ are regular, then one blowup makes $R$ regular. Local uniformization of $\nu_1$ makes $R_\mathfrak{p}$ regular, and local uniformization of $\bar\nu$ makes $R/\mathfrak{p}$ regular. The section ends with the reduction theorem (Theorem 13.5.6, which is Theorem 3.43.9) and its form in transcendence degree 4 (Corollary 13.5.7, which is Corollary 3.43.10).

The reduction of local uniformization to rank one is a theorem of Novacoski and Spivakovsky [NS14, Theorem 1.1], and Temkin proves it by another method [Tem23, Theorem 2.3.1]. We do not claim that Proposition 13.5.5 is a new theorem. It is a form of the theorem of [NS14] for function fields, with a direct proof. Remark 13.5.9 compares the forms.

### Setting

In this section $k$ is a field of characteristic $p \ge 0$, and $F/k$ is a function field of transcendence degree $n$. We use local uniformization in the affine form of Section 13.4 (Volume 3, Proposition 4.1.6). An *affine model* of $F/k$ is a finitely generated $k$-subalgebra $A$ of $F$ with $\operatorname{Frac} A = F$. A valuation $\nu$ of $F/k$ has local uniformization if for each finite set $Z \subseteq \mathcal{O}_\nu$ there is an affine model $A$ with $Z \subseteq A \subseteq \mathcal{O}_\nu$ such that $A_{\mathfrak{m}_\nu \cap A}$ is regular. For a ring $B \subseteq \mathcal{O}_\nu$ we write $B_\nu = B_{\mathfrak{m}_\nu \cap B}$, as in Section 13.4.

A ring $R$ is a *local domain essentially of finite type over $k$* if $R = C_Q$ for a finitely generated $k$-domain $C$ and a prime ideal $Q$ of $C$. For such a ring with fraction field $F$ we use the dimension formulas of Lemma 13.2.8: (D1) $\dim R + \operatorname{trdeg}_k \kappa(R) = n$, and (D2) $\operatorname{ht} P + \dim R/P = \dim R$ for each prime $P$ of $R$. A valuation $\nu$ of $F/k$ *dominates* $R$ if $R \subseteq \mathcal{O}_\nu$ and $\mathfrak{m}_\nu \cap R = \mathfrak{m}_R$.

A valuation $\nu_1$ of $F/k$ is a *coarsening* of $\nu$ if $\mathcal{O}_\nu \subseteq \mathcal{O}_{\nu_1}$. The coarsening $\nu_1 = \nu_\Delta$ of Definition 13.3.5 is one. We use two facts from commutative algebra. Krull's theorem: if $R$ is a Noetherian local ring and $y \in \mathfrak{m}_R$, then $\dim R/(y) \ge \dim R - 1$ (Volume 1, Lemma 1.1.4). A Noetherian local ring $R$ is *regular* if $\mathfrak{m}_R$ has $\dim R$ generators (Volume 1, Definition 1.2.1).

### The center of a coarsening

**Lemma 13.5.1 (the center of a coarsening).** Let $\nu_1$ be a coarsening of $\nu$.

1. $\mathfrak{m}_{\nu_1} \subseteq \mathfrak{m}_\nu$.
2. Let $B \subseteq \mathcal{O}_{\nu_1}$ be a subring, and let $B_{\nu_1} = B_{\mathfrak{m}_{\nu_1} \cap B}$. Then $B_{\nu_1} \subseteq \mathcal{O}_{\nu_1}$, and the maximal ideal of $B_{\nu_1}$ is $\mathfrak{m}_{\nu_1} \cap B_{\nu_1}$. An element of $B_{\nu_1}$ is a unit of $B_{\nu_1}$ if and only if it is a unit of $\mathcal{O}_{\nu_1}$.
3. Let $B \subseteq B' \subseteq B_{\nu_1}$ be subrings. Then $B'_{\nu_1} = B_{\nu_1}$.
4. Let $B \subseteq \mathcal{O}_\nu$ be a subring, and let $\mathfrak{p}' = \mathfrak{m}_{\nu_1} \cap B_\nu$. Then $\mathfrak{p}' = (\mathfrak{m}_{\nu_1} \cap B) B_\nu$, and $(B_\nu)_{\mathfrak{p}'} = B_{\nu_1}$.

Status: elementary. Part 1 is the fact before Lemma 3.43.5. Part 3 is the argument of Lemma 13.3.10, part 3, in a general form.

Lean: this statement is not in Lean in this form. Lemma 13.3.10, part 3, which uses part 3 for the ring $A_1[1/w]$, is in Lean in the form of Step (i) of Proposition 13.5.5 (tamnd/singularity-lean#735).

*Proof.* 1. Let $x \in \mathfrak{m}_{\nu_1}$. If $x \notin \mathcal{O}_\nu$, then $x^{-1} \in \mathfrak{m}_\nu \subseteq \mathcal{O}_{\nu_1}$, and $1 = x \cdot x^{-1} \in \mathfrak{m}_{\nu_1}$. This is false. If $x$ is a unit of $\mathcal{O}_\nu$, then $x^{-1} \in \mathcal{O}_\nu \subseteq \mathcal{O}_{\nu_1}$, so $x$ is a unit of $\mathcal{O}_{\nu_1}$. This is also false. So $x \in \mathfrak{m}_\nu$.

2. An element of $B \setminus \mathfrak{m}_{\nu_1}$ lies in $\mathcal{O}_{\nu_1} \setminus \mathfrak{m}_{\nu_1}$, so it is a unit of $\mathcal{O}_{\nu_1}$. So $B_{\nu_1} \subseteq \mathcal{O}_{\nu_1}$. Let $x = b/u$ with $b \in B$ and $u \in B \setminus \mathfrak{m}_{\nu_1}$. Then $\nu_1(x) = \nu_1(b)$, so $x \in \mathfrak{m}_{\nu_1}$ if and only if $b \in \mathfrak{m}_{\nu_1} \cap B$. The maximal ideal of $B_{\nu_1}$ is the set of the $b/u$ with $b \in \mathfrak{m}_{\nu_1} \cap B$, so it is $\mathfrak{m}_{\nu_1} \cap B_{\nu_1}$. An element of the local ring $B_{\nu_1}$ is a unit if and only if it is not in this ideal, that is, if and only if it is a unit of $\mathcal{O}_{\nu_1}$.

3. Let $\mathfrak{q} = \mathfrak{m}_{\nu_1} \cap B$ and $\mathfrak{q}' = \mathfrak{m}_{\nu_1} \cap B'$. By part 2, $B' \subseteq \mathcal{O}_{\nu_1}$. Since $B \subseteq B'$, we have $B \setminus \mathfrak{q} \subseteq B' \setminus \mathfrak{q}'$, so $B_\mathfrak{q} \subseteq B'_{\mathfrak{q}'}$. Conversely, let $u \in B' \setminus \mathfrak{q}'$. Then $u \in B_\mathfrak{q}$, and $u$ is a unit of $\mathcal{O}_{\nu_1}$. By part 2, $u$ is a unit of $B_\mathfrak{q}$. Also $B' \subseteq B_\mathfrak{q}$. So each fraction $b'/u$ with $b' \in B'$ and $u \in B' \setminus \mathfrak{q}'$ lies in $B_\mathfrak{q}$, and $B'_{\mathfrak{q}'} \subseteq B_\mathfrak{q}$.

4. Let $\mathfrak{q} = \mathfrak{m}_{\nu_1} \cap B$ and $N = \mathfrak{m}_\nu \cap B$. By part 1, $\mathfrak{q} \subseteq N$. Let $x = b/u$ with $b \in B$ and $u \in B \setminus N$. Then $u$ is a unit of $\mathcal{O}_\nu$, so it is a unit of $\mathcal{O}_{\nu_1}$, and $\nu_1(x) = \nu_1(b)$. So $x \in \mathfrak{m}_{\nu_1}$ if and only if $b \in \mathfrak{q}$, and $\mathfrak{p}' = \mathfrak{q} B_N$. For primes $\mathfrak{q} \subseteq N$ of $B$, the localization of $B_N$ at $\mathfrak{q} B_N$ is $B_\mathfrak{q}$, because both rings are the fractions $b/u$ with $u \in B \setminus \mathfrak{q}$. $\square$

### The gluing lemma

**Lemma 13.5.2 (gluing).** Let $R$ be a local domain essentially of finite type over $k$ with fraction field $F$, let $\nu$ be a valuation of $F/k$ that dominates $R$, let $\nu_1$ be a coarsening of $\nu$, and let $\mathfrak{p} = \mathfrak{m}_{\nu_1} \cap R$. Assume that $R_\mathfrak{p}$ and $R/\mathfrak{p}$ are regular. Then there are $y_1, \dots, y_r \in \mathfrak{p}$ and $a \in R \setminus \mathfrak{p}$ with $y_i/a \in \mathfrak{m}_\nu$ for each $i$, such that the ring
$$R' = B_\nu = B_{\mathfrak{m}_\nu \cap B}, \qquad B = R[y_1/a, \dots, y_r/a],$$
is regular. Also $\dim R' = \dim R$, and $R'_{\mathfrak{p}'} = R_\mathfrak{p}$ for $\mathfrak{p}' = \mathfrak{m}_{\nu_1} \cap R'$.

This is Lemma 3.43.5.

Status: a result of this project. The proof is new, and it is not yet in a journal. An outside expert has not read it. It is proved in Lean (tamnd/singularity-lean#710, box B4), in the affine form of the Lean line.

Lean: `Singularity.T6Gluing.exists_isRegularLocalRing_of_gluing` in `Singularity/Valuation/T6Gluing.lean`, in the affine form. Let $A \subseteq \mathcal{O}_\nu$ be an affine model of $F/k$, and let $R = A_\mathfrak{q}$ with $\mathfrak{q} = \mathfrak{m}_\nu \cap A$. Each ring $R$ of the lemma has this form. If $R_\mathfrak{p}$ and $R/\mathfrak{p}$ are regular, then there is an affine model $A'$ with $A \subseteq A' \subseteq \mathcal{O}_\nu$ such that the local ring of $A'$ at the center of $\nu$ is regular, and the local ring of $A'$ at the center of $\nu_1$ is isomorphic to $R_\mathfrak{p}$. The model is the chart $A' = A[y_1/a, \dots, y_r/a]$, `Singularity.T6Gluing.chart`. The Lean statement does not state the equality $\dim R' = \dim R$. Its proof uses it. The steps of the proof are in Lean: the choice of $y$ and $a$ is `Singularity.T6Gluing.exists_mul_mem_span_of_isRegularLocalRing`, Step 1 is `Singularity.T6Gluing.valuation_div_lt_one`, Steps 2 to 4 are `Singularity.Algebra.isRegularLocalRing_of_gluing_span`, with `Singularity.Algebra.isRegularLocalRing_of_gluing`, and Step 5 is `Singularity.T6Gluing.bijective_localRingHom_of_forall_exists`. The formulas (D1) and (D2) of Step 3 are `Singularity.Algebra.ringKrullDim_add_trdeg_residueField` and `Singularity.Algebra.hasHeightDimFormula_of_essFiniteType`. The form that Step (iii) of Proposition 13.5.5 uses is `Singularity.T6Gluing.hasRegularCenter_of_gluing`.

*Proof.* Since $R \subseteq \mathcal{O}_\nu \subseteq \mathcal{O}_{\nu_1}$, the set $\mathfrak{p}$ is a prime ideal of $R$, and $\mathfrak{p} \subseteq \mathfrak{m}_\nu \cap R = \mathfrak{m}_R$ by Lemma 13.5.1, part 1. Let $r = \operatorname{ht} \mathfrak{p} = \dim R_\mathfrak{p}$. If $r = 0$, then $\mathfrak{p} = 0$, and $R = R/\mathfrak{p}$ is regular. Then the lemma holds with no $y_i$, with $a = 1$, $B = R$ and $R' = R$, and $R'_{\mathfrak{p}'} = R_{(0)} = F = R_\mathfrak{p}$. From now on let $r \ge 1$.

The choice of $y$ and $a$. The ring $R_\mathfrak{p}$ is regular of dimension $r$, so its maximal ideal $\mathfrak{p} R_\mathfrak{p}$ has $r$ generators. Each generator is $b/s$ with $b \in \mathfrak{p}$ and $s \in R \setminus \mathfrak{p}$, and $s$ is a unit of $R_\mathfrak{p}$. So we can take the generators in $\mathfrak{p}$. Call them $y_1, \dots, y_r$. The ring $R$ is Noetherian, so the ideal $\mathfrak{p}$ has generators $z_1, \dots, z_m$. Each $z_j$ lies in $\mathfrak{p} R_\mathfrak{p}$, so $z_j = \sum_i (c_{ji}/s_{ji}) y_i$ with $c_{ji} \in R$ and $s_{ji} \in R \setminus \mathfrak{p}$. We clear the denominators. There are $c_{ji} \in R$ and $d_j \in R \setminus \mathfrak{p}$ with
$$d_j z_j = \sum_{i=1}^r c_{ji} y_i.$$
This equation holds in $R_\mathfrak{p}$. The map $R \to R_\mathfrak{p}$ is injective, because $R$ is a domain. So the equation holds in $R$. Let $a = d_1 \cdots d_m$. Then $a \notin \mathfrak{p}$, because $\mathfrak{p}$ is prime.

Step 1: $y_i/a \in \mathfrak{m}_\nu$. The element $a$ lies in $\mathcal{O}_{\nu_1} \setminus \mathfrak{m}_{\nu_1}$, so it is a unit of $\mathcal{O}_{\nu_1}$. The element $y_i$ lies in $\mathfrak{m}_{\nu_1}$. So $y_i/a \in \mathfrak{m}_{\nu_1}$, and $\mathfrak{m}_{\nu_1} \subseteq \mathfrak{m}_\nu$ by Lemma 13.5.1, part 1. So $B \subseteq \mathcal{O}_\nu$, and the ring $R' = B_\nu$ is defined.

Step 2: the quotient by the new parameters. Let $y'_i = y_i/a$, and let $(y')B$ be the ideal of $B$ that $y'_1, \dots, y'_r$ generate. We have $a/d_j = \prod_{l \ne j} d_l \in R$, so
$$z_j = \sum_i c_{ji} \frac{a}{d_j} y'_i \in (y')B.$$
So $\mathfrak{p} B \subseteq (y')B$. Each element of $B = R[y'_1, \dots, y'_r]$ is a polynomial in the $y'_i$ with coefficients in $R$, so it is congruent modulo $(y')B$ to an element of $R$. So the map $R \to B/(y')B$ is onto. Let $I = (y')B \cap R$ be its kernel. Then $\mathfrak{p} \subseteq I$. Let $N = \mathfrak{m}_\nu \cap B$. By Step 1, $(y')B \subseteq N$, so $I \subseteq N \cap R = \mathfrak{m}_\nu \cap R = \mathfrak{m}_R$. So $B/(y')B \cong R/I$ is a local ring with maximal ideal $\mathfrak{m}_R/I$. The prime $N/(y')B$ of $B/(y')B$ corresponds to $N \cap R = \mathfrak{m}_R$, so it is the maximal ideal. Localization is exact, and a local ring does not change under localization at its maximal ideal. So
$$R'/(y')R' = (B/(y')B)_{N/(y')B} = B/(y')B \cong R/I.$$
In particular $\mathfrak{p} \subseteq I \subseteq \mathfrak{m}_R$, and the residue field of $R'$ is the residue field $\kappa(R)$ of $R$.

Step 3: $\dim R' = \dim R$ and $I = \mathfrak{p}$. Write $R = C_Q$ with $C$ a finitely generated $k$-domain. Each element of $R$ is $c/u$ with $c \in C$ and $u \in C \setminus Q$. So $B$ is a localization of the finitely generated $k$-algebra $C[y_1/a, \dots, y_r/a]$, and $R'$ is a local ring of this algebra. So $R'$ is a local domain essentially of finite type over $k$. Also $R \subseteq R' \subseteq F$, so $\operatorname{Frac} R' = F$. By (D1) for $R$ and for $R'$, and because the residue fields are equal (Step 2),
$$\dim R' = n - \operatorname{trdeg}_k \kappa(R) = \dim R.$$
The ideal $(y')R'$ has $r$ generators, and they lie in $\mathfrak{m}_{R'}$. Krull's theorem, applied $r$ times, gives
$$\dim R/I = \dim R'/(y')R' \ge \dim R' - r = \dim R - r.$$
By (D2) for the prime $\mathfrak{p}$, $\dim R - r = \dim R/\mathfrak{p}$. So $\dim R/I \ge \dim R/\mathfrak{p}$. Assume $I \ne \mathfrak{p}$. Then $I/\mathfrak{p}$ is a nonzero ideal of the Noetherian local domain $R/\mathfrak{p}$. Each prime of $R/\mathfrak{p}$ that contains $I/\mathfrak{p}$ is nonzero. So each chain $P_0 \subsetneq \dots \subsetneq P_t$ of primes of $R/\mathfrak{p}$ that contain $I/\mathfrak{p}$ extends to the chain $0 \subsetneq P_0 \subsetneq \dots \subsetneq P_t$. This gives $\dim R/I + 1 \le \dim R/\mathfrak{p}$, which is a contradiction. So $I = \mathfrak{p}$.

Step 4: regularity. By Steps 2 and 3, $R'/(y')R' \cong R/\mathfrak{p}$. This ring is regular of dimension $e = \dim R/\mathfrak{p} = \dim R - r$. Choose $w_1, \dots, w_e \in \mathfrak{m}_R$ whose images form a regular system of parameters of $R/\mathfrak{p}$. The ideal $\mathfrak{m}_{R'}$ contains $(y')R'$, and $\mathfrak{m}_{R'}/(y')R'$ is the maximal ideal of $R'/(y')R' \cong R/\mathfrak{p}$. The images of the $w_j$ generate it. So
$$\mathfrak{m}_{R'} = (y'_1, \dots, y'_r, w_1, \dots, w_e)R'.$$
This ideal has $r + e = \dim R = \dim R'$ generators. So $R'$ is regular.

Step 5: the localization at the center of $\nu_1$. Let $P_B = \mathfrak{m}_{\nu_1} \cap B$. By Lemma 13.5.1, part 4, for the ring $B$, we have $R'_{\mathfrak{p}'} = (B_\nu)_{\mathfrak{p}'} = B_{\nu_1}$. Since $a \notin \mathfrak{p}$, the element $1/a$ lies in $R_\mathfrak{p}$, so $R \subseteq B \subseteq R_\mathfrak{p} = R_{\nu_1}$. By Lemma 13.5.1, part 3, $B_{\nu_1} = R_{\nu_1} = R_\mathfrak{p}$. So $R'_{\mathfrak{p}'} = R_\mathfrak{p}$. $\square$

The ring $B$ is a chart of the blowup of $\operatorname{Spec} R$ with center the ideal $(a, y_1, \dots, y_r)$, and $R'$ is a local ring of this blowup. In the terms of [NS14], $R'$ is a local blowup of $R$. The prime $N = \mathfrak{m}_\nu \cap B$ contains $P_B$, so $R' = B_N \subseteq B_{P_B} = R_\mathfrak{p}$. So $R \subseteq R' \subseteq R_\mathfrak{p}$.

The proof does not use the rank of $\nu$ or of $\nu_1$, and it does not use that $k$ is perfect. It uses that $R$ is essentially of finite type over $k$ only in Step 3, through (D1) and (D2). Both hypotheses on $R$ are needed. Exercise 1 gives a ring where $R/\mathfrak{p}$ is regular and $R_\mathfrak{p}$ is not.

**Example 13.5.3 (the cone).** Let $R = (k[x, y, w]/(xy - w^2))_{(x, y, w)}$. By Example 13.2.9 this ring has dimension 2. Its maximal ideal needs 3 generators, because $xy - w^2$ lies in the square of $(x, y, w)$, so $R$ is not regular. Its fraction field is $F = k(y, w)$, with $x = w^2/y$. Let $\nu$ be the monomial valuation of $F$ with values in $\mathbb{Z}^2$ with the lexicographic order and
$$\nu(w) = (1, 0), \qquad \nu(y) = (0, 1), \qquad \text{so } \nu(x) = (2, -1).$$
The values of the monomials $y^i w^j$ are $(j, i)$, and they are distinct, so $\nu$ is the minimum of the values of the terms. The elements $x$, $y$ and $w$ have positive values, so $\nu$ dominates $R$. Let $\nu_1$ be the coarsening given by the first coordinate. It is the coarsening of Theorem 13.3.9. Then $\nu_1(w) = 1$, $\nu_1(y) = 0$ and $\nu_1(x) = 2$. An element of $R$ outside $(x, w)$ is $g + h$ with $g \in k[y]_{(y)}$ nonzero and $h \in (x, w)$, so it has $\nu_1$-value 0. So $\mathfrak{p} = \mathfrak{m}_{\nu_1} \cap R = (x, w)$.

1. $R/\mathfrak{p} = k[y]_{(y)}$ is regular of dimension 1. In $R_\mathfrak{p}$ the element $y$ is a unit and $x = w^2/y$, so $\mathfrak{p} R_\mathfrak{p} = (w)$, and $R_\mathfrak{p}$ is a discrete valuation ring. Here $r = 1$ and $y_1 = w$.
2. The generators of $\mathfrak{p}$ are $z_1 = x$ and $z_2 = w$, with $y \cdot x = w \cdot w$ and $1 \cdot w = 1 \cdot w$. So $d_1 = y$, $d_2 = 1$ and $a = y$. Step 1 holds: $\nu(w/y) = (1, -1) > 0$.
3. Let $w' = w/y$. Then $w = yw'$ and $x = w^2/y = yw'^2$. So $B = R[w']$ is a localization of the polynomial ring $k[y, w']$.
4. In the variables $y, w'$ the monomials $y^i w'^j$ have the values $(j, i - j)$, and they are distinct. So $\nu$ is monomial in $y$ and $w'$, both values are positive, and the center of $\nu$ is $(y, w')$. So $R' = k[y, w']_{(y, w')}$. It is regular of dimension 2, with the regular system of parameters $(w', y)$, as in Step 4: $y'_1 = w'$ and $w_1 = y$.
5. $R'/(w') = k[y]_{(y)} = R/\mathfrak{p}$, as Step 3 says. The center of $\nu_1$ on $R'$ is $\mathfrak{p}' = (w')$, because $\nu_1(w') = 1$ and $\nu_1(y) = 0$. On $k[y, w']$ the value $\nu_1(g)$ is the smallest power of $w'$ in $g$, so $\nu_1$ is the order of vanishing along $w' = 0$, and $\mathcal{O}_{\nu_1} = k[y, w']_{(w')} = R'_{\mathfrak{p}'}$. The ring $R_\mathfrak{p}$ is a discrete valuation ring, so it is a valuation ring of $F$. It lies in $\mathcal{O}_{\nu_1}$, and $\mathfrak{m}_{\nu_1} \cap R_\mathfrak{p} = \mathfrak{p} R_\mathfrak{p}$ by Lemma 13.5.1, part 2. So $\mathcal{O}_{\nu_1}$ dominates the valuation ring $R_\mathfrak{p}$, and then the two rings are equal. Indeed, let $f \in \mathcal{O}_{\nu_1}$ with $f \notin R_\mathfrak{p}$. Then $f^{-1} \in \mathfrak{p} R_\mathfrak{p} \subseteq \mathfrak{m}_{\nu_1}$, and $1 = f f^{-1} \in \mathfrak{m}_{\nu_1}$, which is false. So $R'_{\mathfrak{p}'} = R_\mathfrak{p}$, as Step 5 says.

This is Example 3.43.6.

Status: elementary.

Lean: this example is not in Lean.

**Example 13.5.4 (dimension 3, with $r = 2$).** Let $R = (k[x, y, z, w]/(xy - zw))_{(x, y, z, w)}$. This ring has dimension 3 by Lemma 13.2.3 and (D1). The element $xy - zw$ lies in the square of the maximal ideal, so the maximal ideal needs 4 generators, and $R$ is not regular. Its fraction field is $F = k(y, z, w)$, with $x = zw/y$. Let $\mathfrak{p} = (x, z, w)$.

1. $R/\mathfrak{p} = k[y]_{(y)}$ is regular of dimension 1. So $\mathfrak{p}$ is prime, and $\operatorname{ht} \mathfrak{p} = 3 - 1 = 2$ by (D2). In $R_\mathfrak{p}$ the element $y$ is a unit and $x = zw/y$, so $\mathfrak{p} R_\mathfrak{p} = (z, w)$. This ideal has 2 generators and $\dim R_\mathfrak{p} = 2$, so $R_\mathfrak{p}$ is regular. Here $r = 2$, $y_1 = z$ and $y_2 = w$.
2. The valuation. Let $G = (\mathbb{Z} + \mathbb{Z}\sqrt 2) \times \mathbb{Z}$ with the lexicographic order, and let $\nu$ be the monomial valuation of $F$ with
$$\nu(z) = (1, 0), \qquad \nu(w) = (\sqrt 2, 0), \qquad \nu(y) = (0, 1), \qquad \text{so } \nu(x) = (1 + \sqrt 2, -1).$$
This is the valuation of Example 13.3.12. The monomials $y^i z^j w^l$ have the values $(j + l\sqrt 2, i)$, and these are distinct, so $\nu$ is a valuation of rank 2. The elements $x, y, z, w$ have positive values, so $\nu$ dominates $R$. Let $\nu_1$ be the coarsening given by the first coordinate. It has $\nu_1(y) = 0$ and positive values on $x$, $z$ and $w$. As in Example 13.5.3, an element of $R$ outside $\mathfrak{p}$ has $\nu_1$-value 0. So $\mathfrak{m}_{\nu_1} \cap R = \mathfrak{p}$.
3. The data of the proof. The generators of $\mathfrak{p}$ are $z_1 = x$, $z_2 = z$ and $z_3 = w$, with $y \cdot x = w \cdot z$. So $d_1 = y$, $d_2 = d_3 = 1$ and $a = y$. Step 1 holds: $\nu(z/y) = (1, -1) > 0$ and $\nu(w/y) = (\sqrt 2, -1) > 0$.
4. The blowup. The center is $(a, y_1, y_2) = (y, z, w)$, and we use the chart of $y$. Let $z' = z/y$ and $w' = w/y$. Then $z = yz'$, $w = yw'$ and $x = zw/y = yz'w'$. So $B$ is a localization of the polynomial ring $k[y, z', w']$.
5. The monomials $y^i z'^j w'^l$ have the values $(j + l\sqrt 2, i - j - l)$, and they are distinct. So $\nu$ is monomial in $y, z', w'$, and all three values are positive. The center of $\nu$ is $(y, z', w')$, and $R' = k[y, z', w']_{(y, z', w')}$. This ring is regular of dimension $3 = \dim R$. Its regular system of parameters is $(z', w', y)$: the new parameters $y'_1 = z'$ and $y'_2 = w'$, and the lift $w_1 = y$ of the parameter of $R/\mathfrak{p}$.
6. $R'/(z', w') = k[y]_{(y)} = R/\mathfrak{p}$, as Step 3 says. The center of $\nu_1$ on $R'$ is $\mathfrak{p}' = (z', w')$. In $R'_{\mathfrak{p}'}$ the element $y$ is a unit, so $R'_{\mathfrak{p}'} = k[y, y^{-1}, z', w']_{(z', w')}$. Also $R[1/y] = k[y, y^{-1}, z, w]$, so $R_\mathfrak{p} = k[y, y^{-1}, z, w]_{(z, w)}$. Since $k[y, y^{-1}, z', w'] = k[y, y^{-1}, z, w]$ and $(z', w') = (z, w)$ in this ring, $R'_{\mathfrak{p}'} = R_\mathfrak{p}$, as Step 5 says.

This is Example 3.43.7.

Status: elementary.

Lean: this example is not in Lean.

### Rank at least two

**Proposition 13.5.5 (arrow (a): rank at least 2).** Let $n \ge 1$, and assume $\mathrm{LU}(p, m)$ for each $m < n$. Let $k$ be a field of characteristic $p$, let $F/k$ be a function field of transcendence degree $n$, and let $\nu$ be a valuation of $F/k$ of rank at least 2. Then $\nu$ has local uniformization.

This is Proposition 3.43.8.

Status: a result of this project. The proof is new, and it is not yet in a journal. An outside expert has not read it. The statement is a form of [NS14, Theorem 1.1] for function fields (Remark 13.5.9). It is proved in Lean (tamnd/singularity-lean#735).

Lean: the preparation is in the module `T6Coarsening`: `Singularity.T6Coarsening.exists_isSmallestNontrivialConvexSubgroup_of_two_le_ringKrullDim` (the group $\Delta$ exists, $\Delta \ne \Gamma$, and $\Delta$ is archimedean), `Singularity.T6Coarsening.residueTrdeg_coarsening_ne_zero` ($d(\nu_1) \ge 1$) and `Singularity.T6Coarsening.hasLocalUniformization_coarsening` (local uniformization of $\nu_1$). The step with $w^N$ in Step (i) is `Singularity.T6Coarsening.exists_pow_mul_mem`. The full proposition is `Singularity.T6RankReduction.hasLocalUniformization_of_two_le_ringKrullDim` (box B5, tamnd/singularity-lean#735), with $\mathrm{LU}(p, m)$ for $m < n$ as the hypothesis `hlow` and the rank as `2 ≤ ringKrullDim V`. Its three steps are `Singularity.T6RankReduction.exists_isRegularLocalRing_center_coarsening` (Step (i)), `Singularity.T6RankReduction.exists_regular_quotient` (Step (ii)) and `Singularity.T6Gluing.hasRegularCenter_of_gluing` (Step (iii), Lemma 13.5.2).

*Proof.* The preparation. By Theorem 13.2.13 the rank $\rho$ of $\nu$ is finite. By Lemma 13.3.2, $\Gamma = \Gamma_\nu$ has a smallest nonzero convex subgroup $\Delta$, and $\Delta$ is archimedean. Since $\rho \ge 2$, $\Delta \ne \Gamma$. Let $\nu_1$ be the coarsening of $\nu$ along $\Delta$ (Definition 13.3.5), with valuation ring $\mathcal{O}_{\nu_1}$, maximal ideal $\mathfrak{m}_{\nu_1}$ and residue field $\kappa_1$. Write $x \mapsto \bar x$ for the residue map $\mathcal{O}_{\nu_1} \to \kappa_1$. Let $\bar\nu$ be the residue valuation of $\kappa_1$ (Proposition 13.3.7). It has value group $\Delta$ and is trivial on $k$. For $x \in \mathcal{O}_{\nu_1}$ we have $x \in \mathcal{O}_\nu$ if and only if $\bar x \in \mathcal{O}_{\bar\nu}$, and $x \in \mathfrak{m}_\nu$ if and only if $\bar x \in \mathfrak{m}_{\bar\nu}$ (Proposition 13.3.7, part 1). By Theorem 13.3.9, part 4, $d(\nu_1) \ge 1$. By Corollary 13.4.6, with the hypothesis $\mathrm{LU}(p, m)$ for $m < n$, the coarsening $\nu_1$ has local uniformization over $k$.

Let $Z \subseteq \mathcal{O}_\nu$ be finite. By Lemma 13.3.10, part 1, there is $w \in \mathfrak{m}_\nu \setminus \mathfrak{m}_{\nu_1}$ with $\nu(w) \in \Delta$. Choose generators of $F$ over $k$ in $\mathcal{O}_\nu$. If a generator $f$ is not in $\mathcal{O}_\nu$, replace it by $1/f$. Let $s_0 \subseteq \mathcal{O}_\nu$ be a finite set that contains $Z$, $w$ and these generators. Each $k$-subalgebra of $F$ that contains $s_0$ has fraction field $F$.

Step (i): the ring at the center of $\nu_1$. Local uniformization of $\nu_1$ gives an affine model $A$ of $F/k$ with $s_0 \subseteq A \subseteq \mathcal{O}_{\nu_1}$ such that $A_\mathfrak{q}$ is regular, where $\mathfrak{q} = \mathfrak{m}_{\nu_1} \cap A$. Write $A = k[s_0, c_1, \dots, c_l]$. The elements $c_i$ need not lie in $\mathcal{O}_\nu$. By Lemma 13.3.10, parts 2 and 3, there is $N \ge 0$ such that $A_1 = k[s_0, c_1 w^N, \dots, c_l w^N]$ lies in $\mathcal{O}_\nu$ and $(A_1)_{\mathfrak{q}_1} = A_\mathfrak{q}$, where $\mathfrak{q}_1 = \mathfrak{m}_{\nu_1} \cap A_1$. This is the only place where the proof uses that $\Delta$ is archimedean. Let $R_1 = (A_1)_\nu$ and $\mathfrak{p}_1 = \mathfrak{m}_{\nu_1} \cap R_1$. By Lemma 13.5.1, part 4, $(R_1)_{\mathfrak{p}_1} = (A_1)_{\mathfrak{q}_1} = A_\mathfrak{q}$, and this ring is regular.

Step (ii): the ring $R_1/\mathfrak{p}_1$. Write $A_1 = k[s_1]$ with $s_1$ finite. The ideal $\mathfrak{q}_1$ is the kernel of the map $A_1 \to \kappa_1$, so $A_1/\mathfrak{q}_1 \cong k[\bar s_1] \subseteq \kappa_1$. The residue field of $\mathfrak{q}_1$ is $L = \operatorname{Frac} k[\bar s_1]$. It is a function field over $k$, and $L \subseteq \kappa_1$.

The ideal $\mathfrak{q}_1$ is not 0. Indeed, choose $f \in F$ with $\nu_1(f) > 0$; it exists because $\Gamma/\Delta \ne 0$. Write $f = g/h$ with $g, h \in A_1$ and $h \ne 0$. Then $\nu_1(g) = \nu_1(f) + \nu_1(h) > 0$, so $0 \ne g \in \mathfrak{q}_1$. So $\operatorname{ht} \mathfrak{q}_1 \ge 1$. The ring $(A_1)_{\mathfrak{q}_1}$ is a local domain essentially of finite type over $k$ with fraction field $F$ and residue field $L$. By (D1) for it,
$$m := \operatorname{trdeg}_k L = n - \operatorname{ht} \mathfrak{q}_1 \le n - 1.$$
The restriction of $\bar\nu$ to $L$ is a valuation of $L/k$, with valuation ring $\mathcal{O}_{\bar\nu} \cap L$. By the hypothesis $\mathrm{LU}(p, m)$ over the field $k$, it has local uniformization. If $m = 0$, this is $\mathrm{LU}(p, 0)$, which holds (Lemma 13.6.1). The set $\bar s_1$ lies in $\mathcal{O}_{\bar\nu} \cap L$, because $s_1 \subseteq \mathcal{O}_\nu$. So there is an affine model $\bar A$ of $L/k$ with $\bar s_1 \subseteq \bar A \subseteq \mathcal{O}_{\bar\nu}$ such that the ring $\bar A_{\mathfrak{m}_{\bar\nu} \cap \bar A}$ is regular. Write $\bar A = k[\bar s_1, \gamma_1, \dots, \gamma_e]$. Each $\gamma_i$ lies in $L = \operatorname{Frac}(A_1/\mathfrak{q}_1)$. With a common denominator, $\gamma_i = \bar g_i/\bar h$ with $g_i, h \in A_1$ and $h \notin \mathfrak{q}_1$.

The element $h$ is a unit of $\mathcal{O}_{\nu_1}$, so $g_i/h \in \mathcal{O}_{\nu_1}$, and its residue is $\gamma_i \in \mathcal{O}_{\bar\nu}$. So $g_i/h \in \mathcal{O}_\nu$. Let
$$A_2 = A_1[g_1/h, \dots, g_e/h], \qquad \mathfrak{q}_2 = \mathfrak{m}_{\nu_1} \cap A_2, \qquad R_2 = (A_2)_\nu, \qquad \mathfrak{p}_2 = \mathfrak{m}_{\nu_1} \cap R_2.$$
Then $A_2$ is an affine model with $s_0 \subseteq A_2 \subseteq \mathcal{O}_\nu$. Since $h \notin \mathfrak{q}_1$, we have $A_1 \subseteq A_2 \subseteq (A_1)_{\mathfrak{q}_1}$. By Lemma 13.5.1, part 3, $(A_2)_{\mathfrak{q}_2} = (A_1)_{\mathfrak{q}_1}$. By part 4, $(R_2)_{\mathfrak{p}_2} = (A_2)_{\mathfrak{q}_2}$. So $(R_2)_{\mathfrak{p}_2}$ is regular.

The image of $A_2$ in $\kappa_1$ is $k[\bar s_1, \gamma_1, \dots, \gamma_e] = \bar A$, and the kernel of $A_2 \to \kappa_1$ is $\mathfrak{q}_2$. So $A_2/\mathfrak{q}_2 \cong \bar A$. An element $x \in A_2$ lies in $\mathfrak{m}_\nu$ if and only if $\bar x \in \mathfrak{m}_{\bar\nu}$. So the image of the prime $\mathfrak{m}_\nu \cap A_2$ in $\bar A$ is $\mathfrak{m}_{\bar\nu} \cap \bar A$. By Lemma 13.5.1, part 4, $\mathfrak{p}_2 = \mathfrak{q}_2 R_2$. A quotient commutes with a localization, so
$$R_2/\mathfrak{p}_2 \cong (A_2/\mathfrak{q}_2)_{(\mathfrak{m}_\nu \cap A_2)/\mathfrak{q}_2} \cong \bar A_{\mathfrak{m}_{\bar\nu} \cap \bar A}.$$
This ring is regular.

Step (iii): the gluing. The ring $R_2$ is a local domain essentially of finite type over $k$ with fraction field $F$. The valuation $\nu$ dominates it, and $\mathfrak{p}_2 = \mathfrak{m}_{\nu_1} \cap R_2$. By Step (ii), $(R_2)_{\mathfrak{p}_2}$ and $R_2/\mathfrak{p}_2$ are regular. Lemma 13.5.2 gives $y_1, \dots, y_r \in \mathfrak{p}_2$ and $a \in R_2 \setminus \mathfrak{p}_2$ with $y_i/a \in \mathfrak{m}_\nu$, such that $R' = B_\nu$ is regular, where $B = R_2[y_1/a, \dots, y_r/a]$. With a common denominator, write $y_i = y_i^0/u$ and $a = a^0/u$ with $y_i^0, a^0, u \in A_2$ and $u \notin \mathfrak{m}_\nu$. Then $a^0 \ne 0$ and $y_i^0/a^0 = y_i/a$. Let
$$A' = A_2[y_1^0/a^0, \dots, y_r^0/a^0].$$
Then $A'$ is a finitely generated $k$-algebra, $\operatorname{Frac} A' = F$, and $Z \subseteq A_2 \subseteq A' \subseteq \mathcal{O}_\nu$, because $y_i^0/a^0 = y_i/a \in \mathfrak{m}_\nu$. Let $T = A_2 \setminus \mathfrak{m}_\nu$. Then $T^{-1}A_2 = R_2$, so $T^{-1}A' = R_2[y_1/a, \dots, y_r/a] = B$. The elements of $T$ are units of $\mathcal{O}_\nu$, so $T$ does not meet $\mathfrak{m}_\nu \cap A'$, and $\mathfrak{m}_\nu \cap B = T^{-1}(\mathfrak{m}_\nu \cap A')$. A localization at a prime does not change under a first localization at a set outside the prime. So
$$A'_\nu = (T^{-1}A')_{\mathfrak{m}_\nu \cap B} = B_\nu = R',$$
and this ring is regular. So $A'$ is an affine model for $Z$ as in the definition of local uniformization. $\square$

The proof uses the hypothesis twice. Corollary 13.4.6 for $\nu_1$ uses $\mathrm{LU}(p, n - d(\nu_1))$ over a field $k(y_1, \dots, y_{d(\nu_1)})$, which is not perfect (Lemma 13.1.9). Step (ii) uses $\mathrm{LU}(p, m)$ with $m \le n - 1$ over the field $k$ itself. The proof uses that $\bar\nu$ has rank one only to find $w$ and $N$ in Step (i). It does not use that $\nu_1$ has rank one, so it needs no induction on the rank. Section 13.6 lists the fields and the transcendence degrees that occur for $n = 4$ (Proposition 13.6.8).

Example 13.5.10 below follows the proof for the valuation of Example 13.5.3.

### The reduction theorem

**Theorem 13.5.6 (the reduction to rank one with an algebraic residue field).** Let $n \ge 1$, and assume $\mathrm{LU}(p, m)$ for each $m < n$. Then $\mathrm{LU}(p, n)$ holds if and only if $\mathrm{Core}(p, n)$ holds.

This is Theorem 3.43.9.

Status: a result of this project. The proof is new, and it is not yet in a journal. An outside expert has not read it. It is proved in Lean (tamnd/singularity-lean#735).

Lean: `Singularity.T6RankReduction.localUniformizationInDim_iff_rankOneAlgebraic`, with $\mathrm{LU}(p, m)$ for $m < n$ as the hypothesis `hlow` (tamnd/singularity-lean#735). Its right side is `Singularity.LocalUniformizationRankOneAlgebraicInDim p n`, the statement $\mathrm{Core}(p, n)$. The older form `Singularity.localUniformizationInDim_iff_zeroDimensional` is weaker: its right side is local uniformization of each valuation with $d = 0$, of each rank. The Lean library states the reduction of [NS14] as `Singularity.RankOneReductionInDim`, a definition of type `Prop` and not an axiom, and `Singularity.T6RankReduction.rankOneReductionInDim_holds` proves it from Proposition 13.5.5.

*Proof.* $\mathrm{Core}(p, n)$ is a special case of $\mathrm{LU}(p, n)$. Conversely, assume $\mathrm{Core}(p, n)$. Let $k$ be a field of characteristic $p$, let $F/k$ be a function field of transcendence degree $n$, and let $\nu$ be a valuation of $F/k$. There are three cases.

1. The rank of $\nu$ is at least 2. Then Proposition 13.5.5 applies.
2. $d \ge 1$. Then Corollary 13.4.6 applies. This case contains the trivial valuation, which has rank 0 and $d = n \ge 1$.
3. Otherwise $\nu$ has rank one and $d = 0$, so $\kappa_\nu$ is algebraic over $k$. Then $\mathrm{Core}(p, n)$ applies.

A valuation of rank 0 is trivial, so it is in case 2. So each valuation is in one of the three cases, and $\nu$ has local uniformization. $\square$

**Corollary 13.5.7 (transcendence degree 4).** Let $k$ be a field of characteristic $p > 0$, and let $F/k$ be a function field of transcendence degree 4. Each valuation $\nu$ of $F/k$ of rank at least 2, and each valuation with $d \ge 1$, has local uniformization. So $\mathrm{LU}(p, 4)$ is equivalent to $\mathrm{Core}(p, 4)$.

This is Corollary 3.43.10.

Status: a result of this project, from Proposition 13.5.5, Corollary 13.4.6, Lemma 13.6.1, Proposition 13.6.2 and the cited Theorems 13.6.5 and 13.6.6. Theorem 13.6.5 is the case $m = 2$, from the theorem of Lipman (Volume 4, Theorem 2.2.1). Theorem 13.6.6 is the case $m = 3$, from [CP19, Theorem 1.1] (Lemma 3.43.3). It is not yet in a journal. It does not prove $\mathrm{LU}(p, 4)$, because $\mathrm{Core}(p, 4)$ is open. It is proved in Lean for $p$ prime, with the cited Theorems 13.6.5 and 13.6.6 as hypotheses (tamnd/singularity-lean#735).

Lean: `Singularity.T6RankReduction.hasLocalUniformization_of_two_le_ringKrullDim_four` (the claim for rank at least 2) and `Singularity.T6RankReduction.localUniformizationInDim_four_iff` (the equivalence), for $p$ prime, with `Singularity.LocalUniformizationTrdegTwo` and `Singularity.localUniformization_three` as hypotheses (tamnd/singularity-lean#735). The claim for $d \ge 1$ is `Singularity.hasLocalUniformization_of_residueTrdeg_ne_zero` with `Singularity.localUniformizationInDim_lt_four`. The older form `Singularity.localUniformizationFour_iff_zeroDimensional` is the equivalence in the weaker form, for all primes $p$ together.

*Proof.* $\mathrm{LU}(p, 0)$ is Lemma 13.6.1, $\mathrm{LU}(p, 1)$ is Proposition 13.6.2, $\mathrm{LU}(p, 2)$ is Theorem 13.6.5, and $\mathrm{LU}(p, 3)$ is Theorem 13.6.6. Each of them is a statement over each field of characteristic $p$, and this is the form that the two arrows need: Corollary 13.4.6 uses it over the fields $k(y_1, \dots, y_d)$, and Step (ii) of Proposition 13.5.5 uses it over $k$ (Proposition 13.6.8). So the hypothesis "$\mathrm{LU}(p, m)$ for each $m < 4$" of Proposition 13.5.5, Corollary 13.4.6 and Theorem 13.5.6 holds. Apply Proposition 13.5.5 and Corollary 13.4.6 with $n = 4$ for the first claim, and Theorem 13.5.6 with $n = 4$ for the second. $\square$

The open part of $\mathrm{LU}(p, 4)$ is $\mathrm{Core}(p, 4)$: the valuations of rank one with an algebraic residue field. Over an algebraically closed field these are the valuations of the cells, and Sections 13.7 to 13.11 treat them.

**Corollary 13.5.8 (all transcendence degrees).** $\mathrm{LU}(p, n)$ holds for all $n \ge 0$ if and only if $\mathrm{Core}(p, n)$ holds for all $n \ge 1$.

This is Corollary 3.43.11.

Status: a result of this project, from Theorem 13.5.6. It is not yet in a journal. It is proved in Lean (tamnd/singularity-lean#735).

Lean: `Singularity.T6RankReduction.forall_localUniformizationInDim_iff`, with no hypothesis (tamnd/singularity-lean#735). The Lean statement `Singularity.RankOneReductionInDim` is a close form (Exercise 4), and `Singularity.T6RankReduction.rankOneReductionInDim_holds` proves it for each $p$ and $n$.

*Proof.* Assume $\mathrm{LU}(p, n)$ for all $n \ge 0$. Each valuation that $\mathrm{Core}(p, n)$ is about is a valuation of a function field of transcendence degree $n$ over a field of characteristic $p$, so $\mathrm{LU}(p, n)$ gives it local uniformization. So $\mathrm{Core}(p, n)$ holds for all $n \ge 1$. Conversely, assume $\mathrm{Core}(p, n)$ for all $n \ge 1$. We prove $\mathrm{LU}(p, n)$ by induction on $n$. The case $n = 0$ is Lemma 13.6.1. Let $n \ge 1$, and assume $\mathrm{LU}(p, m)$ for each $m < n$. Then Theorem 13.5.6 and $\mathrm{Core}(p, n)$ give $\mathrm{LU}(p, n)$. $\square$

**Remark 13.5.9 (comparison with [NS14] and [Tem23]).** Novacoski and Spivakovsky prove the reduction to rank one for a class $\mathcal{M}$ of Noetherian local rings that is closed under homomorphic images, finitely generated birational extensions and localizations [NS14, Theorem 1.1]. This is Theorem 2.7.4. If each valuation of rank one centered in a ring of $\mathcal{M}$ has local uniformization, then each valuation centered in a ring of $\mathcal{M}$ has it. Temkin proves the same reduction for a class of quasi-excellent schemes that is closed under modifications and closed immersions [Tem23, Theorem 2.3.1]. The two forms differ from Theorem 13.5.6 in these ways.

1. The class. The local rings essentially of finite type over a fixed field $k$ of characteristic $p$ form a class as in [NS14]. A homomorphic image of such a ring and a localization of it at a prime are rings of the same kind over $k$, and so is a local ring of a finitely generated extension of it. The local domains alone do not form such a class, because a homomorphic image of a domain need not be a domain: $k[x]_{(x)}/(x^2)$ is an image of $k[x]_{(x)}$. So [NS14] applied to this class needs local uniformization of the valuations of rank one in each lower dimension, over the same field. Theorem 13.5.6 needs $\mathrm{LU}(p, m)$ for $m < n$, for all valuations, over each field of characteristic $p$. By Corollary 13.5.8 both reduce to the valuations of rank one in all transcendence degrees.
2. The ground field. Proposition 13.5.5 uses $\mathrm{LU}(p, m)$ over the fields $k(y_1, \dots, y_t)$, through arrow (b). The proof of [NS14] stays over $k$.
3. The method. The proof of [NS14] treats the rank one step through local blowups, as Lemma 13.5.2 does. Proposition 13.5.5 makes one step from $\nu$ to $\nu_1$ and $\bar\nu$, and it gets local uniformization of $\nu_1$ from arrow (b) for each rank of $\nu_1$. So it needs no induction on the rank. It uses the dimension formulas (D1) and (D2), so it works only for rings essentially of finite type over a field. Example 13.2.10 shows that (D1) can fail for other rings.
4. The status. [NS14] and [Tem23] are published papers. Proposition 13.5.5 and Theorem 13.5.6 have a written proof in this handbook, and an outside expert has not read it.

No proof in this chapter uses [NS14] or [Tem23]. The Lean library states [NS14] for function fields in two forms: `Singularity.RankOneReductionInDim`, over all fields of characteristic $p$, and `Singularity.RankOneReductionOverField k n`, over one field $k$. Proposition 13.5.5 proves the first form in Lean (`Singularity.T6RankReduction.rankOneReductionInDim_holds`, tamnd/singularity-lean#735). The main theorems of `Valuation/T6Statements.lean` (Section 13.12) take the second form as the hypothesis `hred`. The step of the Lean proof works over one field (Definition 13.12.5), and box A7 proves the second form for $n = 4$ from the cited Theorems 13.6.5 and 13.6.6: `Singularity.T6Proof.rankOneReductionOverField_four` (tamnd/singularity-lean#808). The final forms of Section 13.12 do not have `hred`.

Status: a remark.

Lean: this remark is not in Lean. The definition `Singularity.RankOneReductionInDim` that it names is on the main branch, and `Singularity.T6RankReduction.rankOneReductionInDim_holds` proves it.

### Examples

**Example 13.5.10 (Proposition 13.5.5 on the cone).** Let $F = k(y, w)$ and let $\nu$ be the valuation of Example 13.5.3, with $\nu(w) = (1, 0)$ and $\nu(y) = (0, 1)$. Let $x = w^2/y$, and let $Z = \{x, y, w\}$. Here $n = 2$, $\Delta = 0 \times \mathbb{Z}$, and $\nu_1$ is the first coordinate of $\nu$. As in Example 13.3.12, $\kappa_1 = k(\bar y)$ and $\bar\nu = \operatorname{ord}_{\bar y}$. The element $w$ of Lemma 13.3.10 is $y$ here, because $\nu(y) = (0, 1) \in \Delta$. So $s_0 = \{x, y, w\}$ contains $Z$, the element of Lemma 13.3.10 and the generators $y, w$ of $F$.

1. Step (i). The ring $A = k[x, y, w, 1/y] = k[y, y^{-1}, w]$ is an affine model with $s_0 \subseteq A \subseteq \mathcal{O}_{\nu_1}$, because $\nu_1(1/y) = 0$. Its center is $\mathfrak{q} = (w)$, and $A_\mathfrak{q}$ is a discrete valuation ring, so it is regular. So local uniformization of $\nu_1$ can give this $A$. The element $c_1 = 1/y$ has $\nu(c_1) = (0, -1) < 0$, so it is not in $\mathcal{O}_\nu$. With $N = 1$ we get $c_1 y = 1$ and $A_1 = k[x, y, w]$. This is the ring of the cone. So $R_1 = R$ is the ring of Example 13.5.3. It is not regular, and $(R_1)_{\mathfrak{p}_1} = R_\mathfrak{p}$ is regular.
2. Step (ii). Here $L = \operatorname{Frac}(A_1/(x, w)) = k(\bar y)$, and $m = 1 = n - \operatorname{ht}(x, w)$. The ring $k[\bar y]$ already contains $\bar s_1 = \{0, \bar y\}$, and its localization at the center of $\bar\nu$ is $k[\bar y]_{(\bar y)}$, which is regular. So we can take $\bar A = k[\bar y]$, with no new elements, and $A_2 = A_1$.
3. Step (iii). Example 13.5.3 gives $a = y$ and $y_1 = w$. So $A' = k[x, y, w, w/y] = k[y, w']$ with $w' = w/y$, and $A'_\nu = k[y, w']_{(y, w')}$ is regular. It contains $Z$.

So the proof replaces the singular model of the cone by the chart $k[y, w']$ of its blowup. Step (i) is needed here: the model $A$ that local uniformization of $\nu_1$ gives need not lie in $\mathcal{O}_\nu$.

Status: elementary.

Lean: this example is not in Lean.

**Example 13.5.11 (where the hypothesis is used for $n = 3$).** Let $\nu$ be the valuation of Example 13.5.4 on $F = k(y, z, w)$, of rank 2. By Example 13.3.12, $\kappa_1 = k(\bar y)$ and $d(\nu_1) = 1$. Corollary 13.4.6 for $\nu_1$ changes the ground field to $k(y)$, and over $k(y)$ the field $F$ has transcendence degree 2. So it uses $\mathrm{LU}(p, 2)$ over $k(y)$. In fact $\nu_1$ restricted to $k(y)(z, w)$ is the monomial valuation with $\nu_1(z) = 1$ and $\nu_1(w) = \sqrt 2$, an Abhyankar valuation over $k(y)$, and the model $k(y)[z, w]$ is regular at its center. Step (ii) uses a function field $L \subseteq \kappa_1 = k(\bar y)$ of transcendence degree at most 1 over $k$, so it uses $\mathrm{LU}(p, 1)$ or $\mathrm{LU}(p, 0)$ over $k$. Step (iii) is the gluing of Example 13.5.4.

Status: elementary.

Lean: this example is not in Lean.

### Exercises

1. Let $R$ be the Whitney umbrella $(k[x, y, z]/(z^2 - x^2 y))_{(x, y, z)}$, and let $\mathfrak{p} = (x, z)$. Show that $\mathfrak{p}$ is prime, that $R/\mathfrak{p} = k[y]_{(y)}$ is regular, and that $R_\mathfrak{p}$ is not regular. So the hypothesis on $R_\mathfrak{p}$ in Lemma 13.5.2 does not follow from the hypothesis on $R/\mathfrak{p}$. Hint: in $R_\mathfrak{p}$ the element $y$ is a unit and $(z/x)^2 = y$, so $z/x$ is integral over $R_\mathfrak{p}$. Show that $z/x \notin R_\mathfrak{p}$, and use that a regular local ring is normal.
2. Let $R = (k[x, y, z, w]/(xy - zw))_{(x, y, z, w)}$ and $\mathfrak{p} = (x, z)$. Show that $R/\mathfrak{p} = k[y, w]_{(y, w)}$, that $R_\mathfrak{p}$ is a discrete valuation ring with parameter $z$, and that $\operatorname{ht} \mathfrak{p} = 1$. Let $\nu$ be the monomial valuation of $k(y, z, w)$ with values in $\mathbb{Z} \times (\mathbb{Z} + \mathbb{Z}\sqrt 2)$ with the lexicographic order, and with $\nu(z) = (1, 0)$, $\nu(y) = (0, 1)$ and $\nu(w) = (0, \sqrt 2)$. Show that the center of the first coordinate on $R$ is $\mathfrak{p}$. Follow the proof of Lemma 13.5.2 with $a = y$, and show that $R' = k[y, w, z']_{(y, w, z')}$ with $z' = z/y$. Hint: $y \cdot x = w \cdot z$, so $d_1 = y$.
3. In Lemma 13.5.2, show that $R \subseteq R' \subseteq R_\mathfrak{p}$. Then let $R = k[y, w]_{(y, w)}$, with the valuation of Example 13.5.3 and $\nu_1$ its first coordinate. Show that $\mathfrak{p} = (w)$, that the proof gives $a = 1$, and that $R' = R$. Hint: for the first part, $\mathfrak{m}_{\nu_1} \cap B \subseteq \mathfrak{m}_\nu \cap B$. For the second part, $\mathfrak{p}$ has the single generator $w$, so $m = 1$ and $d_1 = 1$.
4. Let $n \ge 0$. Assume that for each $m \le n$ and each field $k$ of characteristic $p$, each valuation of rank one of each function field of transcendence degree $m$ over $k$ has local uniformization. Show that $\mathrm{LU}(p, n)$ holds. This is the statement `Singularity.RankOneReductionInDim`. Hint: induction on $m$, with Lemma 13.6.1 and Theorem 13.5.6. The Lean proof, `Singularity.T6RankReduction.rankOneReductionInDim_holds`, is a strong induction on $n$ with Proposition 13.5.5.
5. Let $F/k$ have transcendence degree 2, and let $\nu$ be a valuation of rank 2. Show that the proof of Proposition 13.5.5 uses only $\mathrm{LU}(p, 0)$ and $\mathrm{LU}(p, 1)$, and say where it uses each of them. Hint: by Theorem 13.3.9, part 4, $d(\nu_1) = 1$, so Corollary 13.4.6 uses $\mathrm{LU}(p, 1)$ over $k(y_1)$. In Step (ii), $m \le 1$.
6. In Example 13.5.10, let $Z = \{x, y, w, w^3/y^2\}$. Show that $Z \subseteq \mathcal{O}_\nu$, and follow the three steps of the proof of Proposition 13.5.5. Hint: $w^3/y^2 = y w'^3$ lies in $k[y, w']$.

### What this section does not prove

- It does not prove local uniformization in transcendence degree 4. Corollary 13.5.7 leaves $\mathrm{Core}(p, 4)$ open, and $\mathrm{Core}(p, 4)$ is the hard part of the problem.
- It does not prove the cited input $\mathrm{LU}(p, m)$ for $m = 2, 3$. Section 13.6 states it with its sources.
- It does not give local monomialization or an embedded form of local uniformization. The ring $R'$ of Lemma 13.5.2 is regular, but the proof gives no normal crossings.
- It does not prove the theorems of [NS14] and [Tem23] in their general form. Proposition 13.5.5 is only for function fields.
- It does not prove arrow (a) over one field, `Singularity.RankOneReductionOverField k 4`, which is the hypothesis `hred` of Section 13.12, with no cited input. Proposition 13.5.5 and the gluing lemma are proved in Lean (boxes B5 and B4, tamnd/singularity-lean#735 and #710), and this form follows from them with the cited Theorems 13.6.5 and 13.6.6. Box A7 states it in this way: `Singularity.T6Proof.rankOneReductionOverField_four` takes the two cited theorems as hypotheses (tamnd/singularity-lean#808).

### Status

- Lemma 13.5.1 is elementary.
- Lemma 13.5.2, Proposition 13.5.5, Theorem 13.5.6 and Corollaries 13.5.7 and 13.5.8 are Lemma 3.43.5, Proposition 3.43.8, Theorem 3.43.9 and Corollaries 3.43.10 and 3.43.11. They are results of this project with complete written proofs. They are not yet in a journal, and an outside expert has not read them. Corollary 13.5.7 also uses the cited Theorems 13.6.5 and 13.6.6.
- In Lean: Lemma 13.5.2 is proved in the affine form of its Lean line (tamnd/singularity-lean#710). The formulas (D1) and (D2) are proved. Proposition 13.5.5, Theorem 13.5.6 and Corollaries 13.5.7 and 13.5.8 are proved, with the hypotheses of their Lean lines (tamnd/singularity-lean#735).
- Examples 13.5.3, 13.5.4, 13.5.10 and 13.5.11 are elementary.

### Notes and references

- [NS14] J. Novacoski and M. Spivakovsky, Reduction of local uniformization to the rank one case, in Valuation Theory in Interaction, EMS, 2014, arXiv 1204.4751. Used: Theorem 1.1, for the comparison in Remark 13.5.9 and as the Lean statements `Singularity.RankOneReductionInDim` and `Singularity.RankOneReductionOverField`. No proof of this section uses it.
- [Tem23] M. Temkin, the reduction of local uniformization to height one, arXiv 2301.09160. Used: Theorem 2.3.1, only for the comparison in Remark 13.5.9.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019). Used: Theorem 1.1, through Theorem 13.6.6, in Corollary 13.5.7.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008). With its sequel, enough in place of [CP19] in Corollary 13.5.7 when $k$ is perfect (Proposition 13.6.8).
