---
title: "Arrow (b): the change of the ground field"
nodes: [SG0000004F]
sources: [Zar40, Lip78, CP08, CP19, KK05]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Arrow (b): the change of the ground field

Let $\nu$ be a valuation of a function field $F/k$ of transcendence degree $n$, and assume that its residue field $\kappa_\nu$ is not algebraic over $k$, that is, $d = \operatorname{trdeg}_k \kappa_\nu \ge 1$. Then $\nu$ is also a valuation of $F$ over a larger field $k'$, with $\operatorname{trdeg}_{k'} F = n - d < n$. Local uniformization over $k'$ gives local uniformization over $k$. So the valuations with $d \ge 1$ need only local uniformization in lower transcendence degree. This is arrow (b) of Target T6. Zariski used it in characteristic 0 [Zar40], and it is Volume 5, Lemma 1.4.2. This section proves it in full, with the exact form of the hypothesis.

Arrow (b) has a cost in characteristic $p$. The field $k'$ is a rational function field over $k$, so it is not perfect (Lemma 13.1.9), even if $k$ is algebraically closed. So the hypothesis is local uniformization in lower transcendence degree over each field of characteristic $p$, and not only over algebraically closed or perfect fields. This is the reason that $\mathrm{LU}(p, m)$ (Definition 13.1.1) quantifies over each field of characteristic $p$.

### Setting

In this section $k$ is a field of characteristic $p \ge 0$, $F/k$ is a function field of transcendence degree $n$, and $\nu$ is a valuation of $F/k$ with valuation ring $\mathcal{O}_\nu$, maximal ideal $\mathfrak{m}_\nu$, residue field $\kappa_\nu$ and residue map $x \mapsto \bar x$. An *affine model* of $F/k$ is a finitely generated $k$-subalgebra $A$ of $F$ with $\operatorname{Frac} A = F$. We use local uniformization in its affine form (Volume 3, Proposition 4.1.6): $\nu$ has *local uniformization over $k$* if for each finite set $Z \subseteq \mathcal{O}_\nu$ there is an affine model $A$ of $F/k$ with $Z \subseteq A \subseteq \mathcal{O}_\nu$ such that the local ring $A_{\mathfrak{m}_\nu \cap A}$ is regular. In Lean this is `Singularity.HasLocalUniformization`.

For a ring $B \subseteq \mathcal{O}_\nu$ we write $B_\nu$ for the local ring $B_{\mathfrak{m}_\nu \cap B}$. Each element of $B \setminus \mathfrak{m}_\nu$ is a unit of $\mathcal{O}_\nu$, so $B_\nu \subseteq \mathcal{O}_\nu$. The maximal ideal of $B_\nu$ is $\mathfrak{m}_\nu \cap B_\nu$: an element $b/u$ with $b \in B$ and $u \in B \setminus \mathfrak{m}_\nu$ lies in $\mathfrak{m}_\nu$ if and only if $b \in \mathfrak{m}_\nu$. So an element of $B_\nu$ is a unit of $B_\nu$ if and only if it is a unit of $\mathcal{O}_\nu$.

### Lifting independent residues

**Lemma 13.4.1 (lifting independent residues).** Let $y_1, \dots, y_m \in \mathcal{O}_\nu$ be elements whose residues $\bar y_1, \dots, \bar y_m$ are algebraically independent over $k$, and let $k' = k(y_1, \dots, y_m) \subseteq F$.

1. Each nonzero $g \in k[y_1, \dots, y_m]$ is a unit of $\mathcal{O}_\nu$. In particular, $y_1, \dots, y_m$ are algebraically independent over $k$.
2. $k' \subseteq \mathcal{O}_\nu$, and $\nu(c) = 0$ for each $c \in k'^\times$. So $\nu$ is a valuation of $F/k'$, and $F/k'$ is a function field with $\operatorname{trdeg}_{k'} F = n - m$.
3. The residue map is injective on $k'$, and it maps $k'$ onto the field $k(\bar y_1, \dots, \bar y_m) \subseteq \kappa_\nu$. So $m \le d$.
4. If $\bar y_1, \dots, \bar y_m$ is a transcendence basis of $\kappa_\nu$ over $k$, then $m = d$, $\kappa_\nu$ is algebraic over the image of $k'$, and $\operatorname{trdeg}_{k'} F = n - d$.

Status: elementary. It is the first part of Volume 5, Lemma 1.4.2.

Lean: `Singularity.algebraicIndependent_of_residue` (part 1), `Singularity.mem_of_mem_adjoin_residue` (part 2), `Singularity.residueAdjoinHom` (the map of part 3), `Singularity.isAlgebraic_range_residueAdjoinHom` and `Singularity.trdeg_adjoin_add_trdeg_residueField` (part 4), `Singularity.exists_isTranscendenceBasis_residue` (such $y_i$ exist).

*Proof.* 1. Write $g = G(y_1, \dots, y_m)$ with a polynomial $G$ over $k$. If $G \ne 0$, then the residue of $g$ is $G(\bar y_1, \dots, \bar y_m)$, because the residue map is a homomorphism of $k$-algebras, and this is not 0, because the $\bar y_i$ are algebraically independent. So $g \notin \mathfrak{m}_\nu$, and $g$ is a unit of $\mathcal{O}_\nu$. In particular $g \ne 0$. So $G(y_1, \dots, y_m) \ne 0$ for each $G \ne 0$, and the $y_i$ are algebraically independent.

2. Each element of $k'$ is $g/h$ with $g, h \in k[y_1, \dots, y_m]$ and $h \ne 0$. By part 1, $h$ is a unit of $\mathcal{O}_\nu$, so $g/h \in \mathcal{O}_\nu$. A field inside $\mathcal{O}_\nu$ consists of units and 0, so $\nu(c) = 0$ for $c \in k'^\times$. The field $F$ is generated over $k$ by finitely many elements, so it is generated over $k'$ by the same elements. By the tower law for transcendence degrees and part 1, $n = \operatorname{trdeg}_k k' + \operatorname{trdeg}_{k'} F = m + \operatorname{trdeg}_{k'} F$.

3. The residue map restricted to the field $k'$ is a ring homomorphism from a field, so it is injective. It maps $g/h$ to $\bar g/\bar h$, so its image is $k(\bar y_1, \dots, \bar y_m)$. This field has transcendence degree $m$ over $k$, and it lies in $\kappa_\nu$, so $m \le d$.

4. If the $\bar y_i$ form a transcendence basis, then $m = d$, and $\kappa_\nu$ is algebraic over $k(\bar y_1, \dots, \bar y_m)$, the image of $k'$. Part 2 gives $\operatorname{trdeg}_{k'} F = n - d$. $\square$

A transcendence basis of $\kappa_\nu$ over $k$ exists, and it is finite: $d \le n$ by the Abhyankar inequality (Proposition 13.1.3), or by part 3. Each element of the basis is the residue of an element of $\mathcal{O}_\nu$, because the residue map is surjective. So elements $y_1, \dots, y_d$ as in part 4 always exist.

### The change of the ground field

**Lemma 13.4.2 (the change of the ground field).** Let $k''$ be a field with $k \subseteq k'' \subseteq \mathcal{O}_\nu$ that is finitely generated over $k$. If $\nu$ has local uniformization over $k''$, then $\nu$ has local uniformization over $k$.

Status: elementary. It is the main step of Volume 5, Lemma 1.4.2.

Lean: `Singularity.HasLocalUniformization.of_intermediateField`.

*Proof.* The field $F$ is finitely generated over $k$, so it is finitely generated over $k''$, and $\nu$ is a valuation of $F/k''$ by the argument of Lemma 13.4.1, part 2. Write $k'' = k(b_1, \dots, b_j)$ with $b_i \in k''$. Let $Z \subseteq \mathcal{O}_\nu$ be finite. By hypothesis there is an affine model $A'$ of $F/k''$ with $Z \subseteq A' \subseteq \mathcal{O}_\nu$ such that $A'_\nu$ is regular. Write $A' = k''[a_1, \dots, a_l]$, and let
$$B = k[b_1, \dots, b_j, a_1, \dots, a_l, Z].$$

Step 1: $B$ is an affine model of $F/k$ with $Z \subseteq B \subseteq \mathcal{O}_\nu$. It is a finitely generated $k$-algebra. Since $Z \subseteq A'$ and the $b_i$ and $a_i$ lie in $A'$, we have $B \subseteq A' \subseteq \mathcal{O}_\nu$. The field $\operatorname{Frac} B$ contains $k'' = k(b_1, \dots, b_j)$ and the $a_i$, so it contains $\operatorname{Frac} A' = F$.

Step 2: $B_\nu \subseteq A'_\nu$. Since $B \subseteq A'$, each element of $B \setminus \mathfrak{m}_\nu$ lies in $A' \setminus \mathfrak{m}_\nu$.

Step 3: $A'_\nu \subseteq B_\nu$. Each element of $k''$ is $P/Q$ with $P, Q \in k[b_1, \dots, b_j] \subseteq B$ and $Q \ne 0$. The element $Q$ is a nonzero element of the field $k'' \subseteq \mathcal{O}_\nu$, so it is a unit of $\mathcal{O}_\nu$, and $Q \in B \setminus \mathfrak{m}_\nu$. So $k'' \subseteq B_\nu$. The $a_i$ lie in $B$, so $A' = k''[a_1, \dots, a_l] \subseteq B_\nu$. An element of $A' \setminus \mathfrak{m}_\nu$ lies in $B_\nu$ and is a unit of $\mathcal{O}_\nu$, so it is a unit of $B_\nu$ by the text before Lemma 13.4.1. So $A'_\nu \subseteq B_\nu$.

So $B_\nu = A'_\nu$ is regular, and $B$ is the affine model for $Z$. $\square$

The proof does not change the local ring: the regular local ring over $k$ is the same ring as over $k''$. Regularity is a property of the ring alone, so it is the right notion here. Smoothness depends on the ground field. If one asked for a smooth center, the proof would need a smooth center over $k''$ as its input, and such a center need not exist, even when $\nu$ has a smooth center over $k$ (Remark 13.4.8). For example, let $k$ be a field of characteristic $p > 0$, let $z$ be transcendental over $k$, and let $y = z^p$. The field $k(z)$ is a localization of the smooth $k$-algebra $k[z]$. It is the field $A = k(y)[z]/(z^p - y)$ of Example 13.1.10, which is not smooth over $k'' = k(y)$. The field $k'' = k(y)$ is separable over $k$, so the failure does not come from an inseparable extension $k''/k$. It comes from the fact that $k''$ is not perfect.

**Lemma 13.4.3 (Volume 5, Lemma 1.4.2).** Let $\nu$ be a valuation of $F/k$, and let $y_1, \dots, y_m \in \mathcal{O}_\nu$ be elements whose residues are algebraically independent over $k$. Then $y_1, \dots, y_m$ are algebraically independent over $k$, the field $k' = k(y_1, \dots, y_m)$ lies in $\mathcal{O}_\nu$, and $\nu$ is a valuation of the function field $F/k'$. If $\nu$ has local uniformization as a valuation of $F/k'$, then $\nu$ has local uniformization as a valuation of $F/k$. If the residues form a transcendence basis of $\kappa_\nu$ over $k$, then $\kappa_\nu$ is algebraic over $k'$ and $\operatorname{trdeg}_{k'} F = \operatorname{trdeg}_k F - \operatorname{trdeg}_k \kappa_\nu$.

Node: SG0000004F · Lean: `Singularity.isAlgebraic_range_residueAdjoinHom`

Status: a theorem of the literature [Zar40]. It holds in each characteristic.

Lean: `Singularity.algebraicIndependent_of_residue`, `Singularity.mem_of_mem_adjoin_residue`, `Singularity.HasLocalUniformization.of_intermediateField`, `Singularity.isAlgebraic_range_residueAdjoinHom`, `Singularity.trdeg_adjoin_add_trdeg_residueField`, and the packaged form `Singularity.exists_intermediateField_trdeg_add_trdeg_residueField`.

*Proof.* The claims on $y_1, \dots, y_m$ and $k'$ are Lemma 13.4.1, parts 1 and 2. The field $k'$ is finitely generated over $k$ and lies in $\mathcal{O}_\nu$, so Lemma 13.4.2 with $k'' = k'$ gives the claim on local uniformization. The last claim is Lemma 13.4.1, part 4. $\square$

### The invariants over the new field

Arrow (b) changes the field and the transcendence degree. It does not change the valuation ring. So the value group, the rank and the rational rank stay the same, and the cell stays the same.

**Proposition 13.4.4 (the invariants over $k'$).** Let $\nu$ have the invariants $n$, $\rho$ (the rank), $r$, $d$ and $s = n - r - d$ of Definition 13.1.2 over $k$. Let $y_1, \dots, y_d \in \mathcal{O}_\nu$ be elements whose residues form a transcendence basis of $\kappa_\nu$ over $k$, and let $k' = k(y_1, \dots, y_d)$. As a valuation of $F/k'$, $\nu$ has the invariants $n' = n - d$, $\rho' = \rho$, $r' = r$, $d' = 0$ and $s' = s$. If $\nu$ has rank one, then $\nu$ lies in the cell $(r, s)$ over $k'$.

Status: elementary.

Lean: `Singularity.exists_intermediateField_trdeg_add_trdeg_residueField` (the equation $n' + d = n$). The other claims are not stated in Lean in this form.

*Proof.* The valuation ring $\mathcal{O}_\nu$, its maximal ideal and the residue field $\kappa_\nu$ do not depend on the ground field. The value group $\Gamma = F^\times/\mathcal{O}_\nu^\times$ does not depend on it either. So $\rho' = \rho$ and $r' = r$. By Lemma 13.4.1, part 4, $n' = n - d$, and $\kappa_\nu$ is algebraic over the image of $k'$, so $d' = 0$. Then $s' = n' - r' - d' = n - d - r = s$. If $\rho = 1$, then $\nu$ has rank one and $d' = 0$ over $k'$, with $\operatorname{trdeg}_{k'} F = r + s$ and rational rank $r$. This is the cell $(r, s)$ of Definition 13.1.4. $\square$

So arrow (b) moves a valuation of rank one with $d \ge 1$ into the cell $(r, s)$ in the lower transcendence degree $r + s = n - d$, over the field $k'$. The residue field over $k'$ need not be $k'$ itself. It is an algebraic extension of the image of $k'$, and it can be inseparable (Example 13.4.10).

### Arrow (b)

**Theorem 13.4.5 (arrow (b), the general form).** Let $p \ge 0$ and $e \ge 0$, and assume $\mathrm{LU}(p, m)$ for each $m \le e$. For $p = 0$, $\mathrm{LU}(0, m)$ is defined by the words of Definition 13.1.1, with fields of characteristic 0. Let $k$ be a field of characteristic $p$, let $F/k$ be a function field of transcendence degree $n$, and let $\nu$ be a valuation of $F/k$ with $n \le d + e$, where $d = \operatorname{trdeg}_k \kappa_\nu$. Then $\nu$ has local uniformization.

Status: a theorem of the literature in characteristic 0 [Zar40]. The proof here holds in each characteristic.

Lean: `Singularity.hasLocalUniformization_of_trdeg_le_trdeg_residueField_add`.

*Proof.* By Lemma 13.4.1 and the text after it, there are $y_1, \dots, y_d \in \mathcal{O}_\nu$ whose residues form a transcendence basis of $\kappa_\nu$ over $k$. Let $k' = k(y_1, \dots, y_d)$. By Lemma 13.4.1, $F/k'$ is a function field of transcendence degree $m = n - d \le e$, and $\nu$ is a valuation of $F/k'$. The field $k'$ contains $k$, so it has characteristic $p$. By the hypothesis $\mathrm{LU}(p, m)$, applied to the field $k'$, the valuation $\nu$ has local uniformization over $k'$. By Lemma 13.4.2, it has local uniformization over $k$. $\square$

The proof uses the hypothesis once, for $m = n - d$, over the field $k'$. This field is not perfect when $d \ge 1$ and $p > 0$ (Lemma 13.1.9).

**Corollary 13.4.6 (Lemma 3.43.4).** Let $n \ge 1$, and assume $\mathrm{LU}(p, m)$ for each $m < n$. Let $k$ be a field of characteristic $p$, let $F/k$ be a function field of transcendence degree $n$, and let $\nu$ be a valuation of $F/k$ with $d \ge 1$. Then $\nu$ has local uniformization. So, under this hypothesis, $\mathrm{LU}(p, n)$ holds if and only if each valuation with $d = 0$ of each function field of transcendence degree $n$ over each field of characteristic $p$ has local uniformization.

Status: a result of this project (Lemma 3.43.4). For $d \ge n - 2$ it is Volume 5, Corollary 3.1.3.

Lean: `Singularity.hasLocalUniformization_of_residueTrdeg_ne_zero` (the first claim) and `Singularity.localUniformizationInDim_iff_zeroDimensional` (the equivalence, with `Singularity.LocalUniformizationZeroDimensionalInDim` for the valuations with $d = 0$).

*Proof.* Apply Theorem 13.4.5 with $e = n - 1$. Since $d \ge 1$, $n \le d + (n - 1)$. For the equivalence, assume first $\mathrm{LU}(p, n)$. Then each valuation of each function field of transcendence degree $n$ over each field of characteristic $p$ has local uniformization, and in particular each such valuation with $d = 0$ has it. For the other direction, a valuation with $d = 0$ has local uniformization by assumption, and a valuation with $d \ge 1$ has it by the first claim. $\square$

**Corollary 13.4.7 (transcendence degree 4).** Let $k$ be a field of characteristic $p > 0$, let $F/k$ be a function field of transcendence degree 4, and let $\nu$ be a valuation of $F/k$ with $d \ge 1$. Then $\nu$ has local uniformization. The input for each value of $d$ is:

| $d$ | $\operatorname{trdeg}_{k'} F$ | input over $k' = k(y_1, \dots, y_d)$ | Lean |
|---|---|---|---|
| 4 | 0 | $\mathrm{LU}(p, 0)$, elementary | `Singularity.localUniformizationInDim_zero` |
| 3 | 1 | $\mathrm{LU}(p, 1)$, curves | `Singularity.localUniformizationInDim_one` |
| 2 | 2 | $\mathrm{LU}(p, 2)$, Lipman [Lip78] (Volume 5, Proposition 3.1.2) | cited: `Singularity.LocalUniformizationTrdegTwo` |
| 1 | 3 | $\mathrm{LU}(p, 3)$, Cossart and Piltant [CP19] (Lemma 3.43.3) | cited: `Singularity.localUniformization_three` |

Status: a consequence of Corollary 13.4.6 and Lemma 3.43.3, which cites [Lip78] and [CP19]. For $d \ge 2$ it is Volume 5, Corollary 3.1.3, and for $d = 1$ it is the Remark after that corollary.

Lean: `Singularity.localUniformizationFour_iff_zeroDimensional`. It has the statements of Lipman and of Cossart and Piltant as hypotheses, `Singularity.LocalUniformizationTrdegTwo` and `Singularity.localUniformization_three`. Both are definitions of type `Prop` and not axioms.

*Proof.* By Lemma 3.43.3, $\mathrm{LU}(p, m)$ holds for $m \le 3$. Apply Corollary 13.4.6 with $n = 4$. The table lists the value $m = 4 - d$ for which the proof of Theorem 13.4.5 uses $\mathrm{LU}(p, m)$. $\square$

The case $d = 1$ is the hardest. It needs local uniformization in transcendence degree 3 over $k(y_1)$, a field that is not perfect. For a perfect $k$ the field $k(y_1)$ is finitely generated over a perfect field, and [CP08] with its sequel is enough (Lemma 3.43.3 and the text after it). For an arbitrary $k$ of characteristic $p$ the proof needs [CP19]. An algebraically closed field is perfect. So for arrow (b) in Theorem 13.1.7, which is over an algebraically closed field, [CP08] with its sequel is enough, although the proof of Theorem 13.1.7 cites Lemma 3.43.3 and so [CP19]. The Lean form uses the statement `Singularity.localUniformization_three` over each field.

**Remark 13.4.8 (fields that are not perfect).** The field $k' = k(y_1, \dots, y_d)$ is not perfect when $d \ge 1$ and $p > 0$, by Lemma 13.1.9. Over $k'$ a regular local ring need not be smooth (Example 13.1.10). Local uniformization asks for a regular center, and Lemma 13.4.2 moves a regular center over $k'$ to the same regular center over $k$. A smooth center over $k'$ cannot be reached in general. Let $L = k'(y^{1/p})$ be the field $A$ of Example 13.1.10, let $F = L(x)$, and let $\nu = \operatorname{ord}_x$. Let $B$ be an affine model of $F/k'$ and let $\mathfrak{q}$ be a prime of $B$. The ring $F \otimes_{k'} k'(y^{1/p})$ is a localization of $B_\mathfrak{q} \otimes_{k'} k'(y^{1/p})$. It contains $L \otimes_{k'} k'(y^{1/p})$, which is not reduced by Example 13.1.10. A localization of a reduced ring is reduced, so $B_\mathfrak{q} \otimes_{k'} k'(y^{1/p})$ is not reduced, and $B_\mathfrak{q}$ is not smooth over $k'$. So $\nu$ has no smooth center on any affine model over $k'$. Over $k$ the same valuation has a smooth center. Write $z = y^{1/p}$. Then $F = k(z, x)$ is a rational function field over $k$, and $\nu = \operatorname{ord}_x$ is the valuation of the discrete valuation ring $k[z, x]_{(x)}$. Its center on the affine model $k[z, x]$ is the prime $(x)$, and $k[z, x]_{(x)}$ is a localization of the smooth $k$-algebra $k[z, x]$. The residue field is $k(z)$, so $d = 1$, and the residue of $y = z^p$ is transcendental over $k$. So $y_1 = y$ is an allowed choice in arrow (b), and it leads to $k' = k(y)$, where no smooth center exists. So arrow (b) would fail for a notion of local uniformization with smooth centers. This is also why Volume 5 states local uniformization with regular centers (Volume 5, the Remark after Lemma 1.4.2).

Status: a remark.

Lean: this remark is not in Lean.

### Examples

**Example 13.4.9 (a divisorial valuation).** Let $F = k(x, y, z, w)$, and let $\nu = \operatorname{ord}_x$ be the order of vanishing along $x = 0$, that is, the valuation of the discrete valuation ring $k[x, y, z, w]_{(x)}$. Its residue field is $k(y, z, w)$, so $d = 3$, $r = 1$ and $s = 0$. Take $y_1 = y$, $y_2 = z$ and $y_3 = w$. Then $k' = k(y, z, w)$, $F = k'(x)$, and $\nu$ is the valuation $\operatorname{ord}_x$ of $k'(x)/k'$. Over $k'$, the affine model $k'[x]$ has the local ring $k'[x]_{(x)}$, a discrete valuation ring, so it is regular. For $Z = \emptyset$ the proof of Lemma 13.4.2 gives $B = k[y, z, w, x]$, and $B_\nu = k[x, y, z, w]_{(x)}$, which is regular. For a general finite $Z \subseteq \mathcal{O}_\nu$, let $A' = k'[x, Z]$. The valuation ring of $\operatorname{ord}_x$ on $k'(x)$ is $k'[x]_{(x)}$, so $k'[x] \subseteq A' \subseteq \mathcal{O}_\nu = k'[x]_{(x)}$. Each element of $k'[x] \setminus x k'[x]$ lies in $A' \setminus \mathfrak{m}_\nu$, so it is a unit of $A'_\nu$. So $\mathcal{O}_\nu = k'[x]_{(x)} \subseteq A'_\nu \subseteq \mathcal{O}_\nu$, and $A'_\nu = \mathcal{O}_\nu$ is a discrete valuation ring, so it is regular. Here no result in transcendence degree 1 is needed, because $\mathcal{O}_\nu$ is itself the local ring of an affine model. This valuation is the case $d = 3$ of Corollary 13.4.7, where the table uses $\mathrm{LU}(p, 1)$ for a general valuation.

Status: elementary.

Lean: this example is not in Lean.

**Example 13.4.10 (an inseparable residue field over $k'$).** Let $F = k(x, y)$, and let $\nu$ be the order of vanishing along the curve $x = y^2$, that is, the valuation of the discrete valuation ring $k[x, y]_{(x - y^2)}$. The residue field is $\operatorname{Frac}(k[x, y]/(x - y^2)) = k(\bar y)$, with $\bar x = \bar y^2$. So $d = 1$, $n = 2$, $r = 1$ and $s = 0$.

1. Take $y_1 = y$. Then $k' = k(y)$ and $F = k'(x)$. Over $k'$, $\nu$ is the valuation of $k'(x)$ at the prime $x - y^2$ of $k'[x]$, which has degree 1 in $x$. Its residue field is $k'[x]/(x - y^2) = k'$. So the image of $k'$ is all of $\kappa_\nu$, and over $k'$ the valuation lies in the cell $(1, 0)$ with residue field $k'$.
2. Take $y_1 = x$. The residue $\bar x = \bar y^2$ is transcendental over $k$, so this choice is allowed. Then $k' = k(x)$, and $\kappa_\nu = k(\bar y)$ has degree 2 over the image $k(\bar y^2)$ of $k'$. If $p = 2$, this extension is purely inseparable. Over $k'$, $\nu$ is the valuation of $k'(y)$ at the prime $y^2 - x$ of $k'[y]$. This polynomial is irreducible, because it has degree 2 and no root in $k(x)$: if $x = (g/h)^2$ with $g, h \in k[x]$ and $h \ne 0$, then $x h^2 = g^2$, and the degree $1 + 2\deg h$ is odd while $2 \deg g$ is even. Its residue field is $k'(\sqrt x)$. For $p = 2$ this is the situation of Exercise 5 of Section 13.1.

In case 1 the model $k'[x]$, and in case 2 the model $k'[y]$, has a regular local ring at the center of $\nu$: it is $k'[x]_{(x - y^2)}$ or $k'[y]_{(y^2 - x)}$, the local ring of a principal ideal domain at a nonzero prime, so it is a discrete valuation ring. In both cases Lemma 13.4.2 with $Z = \emptyset$ gives the model $B = k[x, y]$ with the regular local ring $B_\nu = k[x, y]_{(x - y^2)}$. The choice of the $y_i$ changes the residue field over $k'$, but it does not change the conclusion.

Status: elementary.

Lean: this example is not in Lean.

**Example 13.4.11 (into the Abhyankar cell).** Let $F = k(w, x, y, z)$, and let $\nu$ be the valuation that is trivial on $k(w)$ and is the monomial valuation of $k(w)(x, y, z)$ with values in $\mathbb{R}$ and $\nu(x) = 1$, $\nu(y) = \sqrt 2$, $\nu(z) = \sqrt 3$ (Volume 3, Lemma 1.6.1, over the field $k(w)$). The numbers $1$, $\sqrt 2$ and $\sqrt 3$ are linearly independent over $\mathbb{Q}$, so the monomials in $x, y, z$ have distinct values, and $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt 2 + \mathbb{Z}\sqrt 3$. The valuation has rank 1, because $\Gamma \subseteq \mathbb{R}$, and $r = 3$. Its residue field is $k(w)$. Indeed, the initial form of each nonzero polynomial over $k(w)$ in $x, y, z$ is one monomial $c\, x^a y^b z^e$ with $c \in k(w)^\times$. If $\nu(f) = \nu(g)$, then $f$ and $g$ have initial forms with the same monomial, because the value determines the monomial. By the residue formula of Volume 3, after Lemma 1.6.1, the residue of $f/g$ is the residue of the quotient of the two coefficients, an element of $k(w)$. So $n = 4$, $d = 1$ and $s = 0$. With $y_1 = w$ and $k' = k(w)$, Proposition 13.4.4 puts $\nu$ into the cell $(3, 0)$ over $k'$, the Abhyankar cell in transcendence degree 3. Local uniformization over $k'$ follows from $\mathrm{LU}(p, 3)$ over $k'$, or from the theorem of Knaf and Kuhlmann [KK05] for Abhyankar valuations, because the residue field $k'$ is separable over $k'$. Lemma 13.4.2 then gives local uniformization over $k$.

Status: elementary, given [KK05] or Lemma 3.43.3.

Lean: this example is not in Lean.

### Exercises

1. Let $\nu$ be the trivial valuation of $F/k$, so $\mathcal{O}_\nu = F$ and $d = n$. Show directly that $\nu$ has local uniformization, and compare with Theorem 13.4.5 for $e = 0$. Hint: for each affine model $A$ the center is the prime $0$, and $A_{(0)} = F$ is a field.
2. Show that the converse of Lemma 13.4.1, part 1, fails: find $y_1, y_2 \in \mathcal{O}_\nu$ that are algebraically independent over $k$ but whose residues are algebraically dependent. Hint: in Example 13.4.9 take $y_1 = y$ and $y_2 = y + x$.
3. Show that the number $\operatorname{trdeg}_{k'} F = n - d$ does not depend on the choice of the $y_i$ in Proposition 13.4.4, but the field $k'$ does. Hint: Example 13.4.10.
4. In Example 13.4.10 with $p = 2$ and $y_1 = x$, show that $\kappa_\nu$ is not separable over the image of $k'$. Show that with $y_1 = y$ it is equal to the image of $k'$.
5. Call $\nu$ *divisorial* if some affine model $A \subseteq \mathcal{O}_\nu$ of $F/k$ has a center $\mathfrak{q} = \mathfrak{m}_\nu \cap A$ of height 1. Show that then $d = n - 1$, and prove that $\nu$ has local uniformization with no use of $\mathrm{LU}(p, 1)$. Hint: (D1) for $A_\mathfrak{q}$ gives $\operatorname{trdeg}_k \kappa(\mathfrak{q}) = n - 1$, and $\kappa(\mathfrak{q}) \subseteq \kappa_\nu$. The integral closure $A'$ of $A$ in $F$ is finite over $A$ [Eis95, Corollary 13.13], and $A' \subseteq \mathcal{O}_\nu$ because a valuation ring is integrally closed. Let $\mathfrak{q}' = \mathfrak{m}_\nu \cap A'$. Theorem 13.2.7 gives $\operatorname{ht} \mathfrak{q}' = n - \operatorname{tr}(A'/\mathfrak{q}') = n - \operatorname{tr}(A/\mathfrak{q}) = 1$. So $A'_{\mathfrak{q}'}$ is a normal Noetherian local domain of dimension 1, so it is a discrete valuation ring [AM69, Proposition 9.2]. A valuation ring of $F$ that dominates a discrete valuation ring of $F$ is equal to it. Then argue as in Example 13.4.9 with the model $A'[Z]$.
6. Let $k$ be perfect and let $y$ be transcendental over $k$. Show that $k(y)$ is finitely generated over the perfect field $k$, and explain why [CP08] suffices for the case $d = 1$ of Corollary 13.4.7 when $k$ is perfect. Hint: Lemma 3.43.3 and the text after it.

### What this section does not prove

- It does not prove $\mathrm{LU}(p, 2)$ or $\mathrm{LU}(p, 3)$. It cites them through Lemma 3.43.3 and Volume 5, Proposition 3.1.2.
- It does not treat the valuations with $d = 0$. These are the valuations of the cells, and Sections 13.7 to 13.9 treat them.
- It does not move local uniformization from an algebraically closed field to a field that is not algebraically closed. Arrow (b) moves in the other direction: from the larger field $k'$ down to $k$, along $k \subseteq k' \subseteq \mathcal{O}_\nu$. The upward step of Remark 13.1.11 is open.

### Status

- Lemmas 13.4.1 and 13.4.2 and Lemma 13.4.3 (Volume 5, Lemma 1.4.2) are proved here in full, and they are proved in Lean.
- Theorem 13.4.5 and Corollary 13.4.6 are proved here and in Lean, with $\mathrm{LU}(p, m)$ as a hypothesis.
- Corollary 13.4.7 is proved here from Lemma 3.43.3, which cites [Lip78] and [CP19]. In Lean the two cited theorems are hypotheses.
- Proposition 13.4.4 is elementary. Only the equation $n' + d = n$ is in Lean.
- Examples 13.4.9 and 13.4.10 are elementary and are proved here in full. Example 13.4.11 is elementary given [KK05] or Lemma 3.43.3. The examples are not in Lean.

### Notes and references

- [Zar40] O. Zariski, Local uniformization on algebraic varieties, Ann. of Math. 41 (1940). Used: the reduction to valuations with an algebraic residue field, in characteristic 0.
- [Lip78] J. Lipman, Desingularization of two-dimensional schemes, Ann. of Math. 107 (1978). Used: $\mathrm{LU}(p, 2)$ over each field, through Volume 5, Proposition 3.1.2.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008). Used: $\mathrm{LU}(p, 3)$ over a field finitely generated over a perfect field.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019). Used: $\mathrm{LU}(p, 3)$ over each field, through Lemma 3.43.3.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. 38 (2005). Used: Example 13.4.11.
- [AM69] M. F. Atiyah and I. G. Macdonald, Introduction to Commutative Algebra, Addison-Wesley, 1969. Used: the discrete valuation rings (Proposition 9.2), in the hint to Exercise 5.
- [Eis95] D. Eisenbud, Commutative Algebra with a View Toward Algebraic Geometry, Graduate Texts in Mathematics 150, Springer, 1995. Used: the finiteness of the integral closure (Corollary 13.13), in the hint to Exercise 5.
