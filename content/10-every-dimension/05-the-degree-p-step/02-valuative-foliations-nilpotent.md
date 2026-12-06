---
title: "Valuative foliations in dimension 4: the nilpotent case"
nodes: [SG000000BR, SG000000A7, SG000000AG]
sources: [Pos23, Pos24, Eke87, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Valuative foliations in dimension 4: the nilpotent case

This section studies target G5.2 of the plan, the valuative reduction of $p$-closed vector fields (ValFol), in dimension $m = 4$, for a field whose linear part at the center is nilpotent and not zero. This is item G5.2-2 of the plan (tamnd/singularity-handbook#1286). The plan asked for a lemma of the valuation route, Lemma G6'.b: one blowup along the valuation lowers the invariant $\iota = (\operatorname{ord}(b), \operatorname{ord}(c))$ of a nilpotent field. We show that this lemma is false, and we replace it by the results below.

1. The second entry of $\iota$ is not well defined (Example 5.2.8). We replace it by an invariant $\gamma$ that is well defined (Definition 5.2.9).
2. Theorem A (Theorem 5.2.17). After a point blowup along $\nu$, the saturation of a nilpotent field does not change, the new field is never multiplicative, it is smooth exactly when the tangent direction of $\nu$ is not a zero of the linear field, and otherwise the invariant does not drop. So Lemma G6'.b is false (Corollary 5.2.18).
3. Theorem B (Theorem 5.2.22). The same analysis for every regular center through the closed point. A nilpotent field can become multiplicative in one blowup only through a blowup whose transform is divided by the exceptional equation.
4. Proposition C (Proposition 5.2.25). For the field $J_4 = z_2\partial_1 + z_3\partial_2 + z_4\partial_3$ and an explicit open set of value data of rational rank 2, no ring of the sequence of point blowups along $\nu$ is smooth or multiplicative. So point blowups alone do not prove G5.2.
5. Proposition D (Proposition 5.2.27). For the same data, one blowup of the invariant surface of a Jordan chain of the linear part makes the field smooth or logarithmic, and then point blowups end at a multiplicative ring. So G5.2 holds for these pairs, but only with a center that is not a point.

Statement G5.2 itself is not refuted. What fails is the point blowup approach and the invariant of the plan. We mark each claim as proved here, cited, open, or computed. A computed claim is an exact computation over $\mathbb{F}_p$ by the Python scripts of experiment X3 (item G5.2-3, folder `docs/experiments/x3-nilpotent-foliations/` of tamnd/singularity-lean). For each computed claim we say what the script computes. We did not run Lean for this section.

### Setting

$p$ is a prime and $k$ is an algebraically closed field of characteristic $p$. $M/k$ is a function field of dimension $4$, and $\nu$ is a valuation of $M/k$ of rank one with residue field $k$ and value group $\Gamma \subseteq \mathbb{R}$. So $(M, \nu) \in \mathcal{C}(4, k)$ in the notation of Section 5.1.

$R$ is a regular local ring of dimension $4$, essentially of finite type over $k$, with fraction field $M$, residue field $k$ and maximal ideal $\mathfrak{m}$, such that $\mathcal{O}_\nu$ dominates $R$. We fix a regular system of parameters $z_1, \dots, z_4$ and write $\partial_j = \partial/\partial z_j$. We write $\widehat{R}$ for the completion. For an ideal $I$ of $R$ we put $\nu(I) = \min\{\nu(f) : f \in I\}$.

We use these standard facts. The ring $R$ is a unique factorization domain [Mat, Theorem 20.3]. The graded ring $\operatorname{gr}_{\mathfrak{m}} R$ is a polynomial ring in the classes of the $z_j$ [Mat, Theorem 14.4], so the order function $\operatorname{ord} = \operatorname{ord}_{\mathfrak{m}}$ is a valuation of $M$: $\operatorname{ord}(fg) = \operatorname{ord}(f) + \operatorname{ord}(g)$. The module $\Omega_{R/k}$ is free with the basis $dz_1, \dots, dz_4$, because $k$ is perfect and $R$ is regular and essentially of finite type over $k$ (a standard fact), so $\operatorname{Der}_k(R)$ is free with the basis $\partial_1, \dots, \partial_4$.

### $p$-closed derivations and the degree $p$ step

**Definition 5.2.1 ($p$-closed derivations).** A derivation $D \in \operatorname{Der}_k(M)$ with $D \ne 0$ is *$p$-closed* if $D^p = cD$ for some $c \in M$. Here $D^p$ is the $p$-fold composition, which is again a derivation in characteristic $p$.

Status: a definition. It is the notion of Volume 9, Lemma 6.7.1, part 4, and of [Eke87].

**Lemma 5.2.2 (the Jacobson correspondence).** Let $M' \subseteq M$ be a subfield with $M^p \subseteq M'$ and $[M : M'] = p$. There is a $p$-closed derivation $D$ of $M$ over $k$ with $M' = \ker D$, and $D$ is unique up to a factor in $M^\times$. Conversely, for each $p$-closed $D$ the field $\ker D$ contains $M^p$ and has index $p$ in $M$.

Node: SG000000A7 · Lean: none

Status: the first part is proved in Volume 9, Lemma 6.7.1, parts 2 to 4. The converse is cited: it is the Jacobson correspondence for purely inseparable extensions of exponent one (N. Jacobson, Amer. J. Math. 66 (1944); see also [Eke87]), in the case of a subfield of index $p$. We did not check the exact theorem number in Jacobson's paper.

We use two ways to write down $p$-closed fields. Both are proved here and elementary. First, if $M' = M^p(f_1, f_2, f_3)$ with $df_1 \wedge df_2 \wedge df_3 \ne 0$, then $D(g) = \det \partial(f_1, f_2, f_3, g)/\partial(z_1, \dots, z_4)$ kills $f_1, f_2, f_3$, and $\operatorname{Der}_{M'}(M)$ has dimension $1$ over $M$, so $D^p \in M D$. Second, a linear field $D = \sum_{j,l} A_{jl} z_l \partial_j$ is $p$-closed when $A^p = 0$ or $A^p = A$, because $D^p$ is the linear field of the matrix $A^p$.

The step $M' \subseteq M$ has a unique extension of $\nu$, and both residue fields are $k$. By the lemma of Ostrowski, $p = d \cdot e$, where $e = (\Gamma : \Gamma_{M'}) \in \{1, p\}$ and $d$ is the defect. So the step has defect if and only if $\Gamma_{M'} = \Gamma$. If $\Gamma$ is $p$-divisible, then $\Gamma_{M'} \supseteq p\Gamma = \Gamma$, and each step of degree $p$ has defect.

**Lemma 5.2.3 (Hochschild's formula).** Let $D$ be a derivation of a commutative ring of characteristic $p$, and let $g$ be an element of the ring. Then $(gD)^p = g^p D^p + (gD)^{p-1}(g)\, D$.

Node: SG000000A7 · Lean: none

Status: cited [Pos23, Section 2.3]. It is due to G. Hochschild (Trans. Amer. Math. Soc. 79, 1955). Computed: the script `hoch2.py` checks the identity in the universal ring of differential polynomials $\mathbb{F}_p[g, Dg, D^2g, \dots]$, applied to a second differential indeterminate, for $p = 2, 3, 5, 7$.

We also use the identity $(gD)^{p-1}(g) = -g\,D^{p-1}(g^{p-1})$, which gives $c_{gD} = g^{p-1}c_D - D^{p-1}(g^{p-1})$ for a $p$-closed $D$ with $D^p = c_D D$. Computed: the script `hoch.py` checks it in the same universal ring for $p = 2, 3, 5, 7, 11$. We use it only in computations with $p = 5$ and $p = 7$, so these computations are exact. For general $p$ the identity is standard in the theory of the $p$-curvature, but we did not find a reference. No proof in this section uses it.

### Saturation, the linear part and the final forms

**Definition 5.2.4 (saturation).** Let $D$ be a $p$-closed derivation of $M$. Write $D = g\,D_R$ with $g \in M^\times$ and $D_R = \sum_j b_j \partial_j$, where $b_j \in R$ have no common prime factor. The field $D_R$ is the *saturation* of $D$ on $R$. It is unique up to a unit of $R$. We put $b = (b_1, \dots, b_4)$ and $e(R) = \operatorname{ord}(b) = \min_j \operatorname{ord}(b_j)$.

Status: a definition. The saturation exists because $R$ is a unique factorization domain.

**Lemma 5.2.5 (the function $c_R$).** We have $D_R^p = c_R D_R$ with $c_R \in R$.

Node: SG000000A7 · Lean: none

Status: proved here, elementary.

*Proof.* By Lemma 5.2.3 applied to $g^{-1}$ and $D$, the derivation $D_R^p = (g^{-1}D)^p$ is a multiple of $D$, so $D_R^p = c_R D_R$ with $c_R \in M$. The derivation $D_R^p$ maps $R$ into $R$, so $c_R b_j = D_R^p(z_j) \in R$ for each $j$. If a prime element $\pi$ of $R$ divides the denominator of $c_R$, then $\pi$ divides every $b_j$, which is false. So $c_R \in R$. $\square$

If $e(R) \ge 1$, then $D_R(\mathfrak{m}^j) \subseteq \mathfrak{m}^j$ for all $j$, and $D_R$ acts on $\mathfrak{m}/\mathfrak{m}^2$.

**Definition 5.2.6 (linear part; smooth, multiplicative, nilpotent).** Assume $e(R) \ge 1$. Write $b_j \equiv \sum_l A_{jl} z_l \bmod \mathfrak{m}^2$ with $A_{jl} \in k$. The *linear part* of $D_R$ is the map $L \colon \mathfrak{m}/\mathfrak{m}^2 \to \mathfrak{m}/\mathfrak{m}^2$, $L(\bar f) = \overline{D_R(f)}$, so $L(\bar z_j) = \sum_l A_{jl} \bar z_l$. The *linear field* of $D_R$ is the map $v \mapsto Av$ on $k^4$, the tangent space at the closed point in the coordinates $z_j$. Let $c_R(0) \in k$ be the class of $c_R$.

1. $D_R$ is *smooth* if $e(R) = 0$, that is, some $b_j$ is a unit.
2. $D_R$ is *multiplicative* if $e(R) \ge 1$ and $c_R(0) \ne 0$.
3. $D_R$ has *nilpotent linear part* if $e(R) = 1$ and $L$ is nilpotent.
4. $D_R$ has *zero linear part* if $e(R) \ge 2$.

Status: a definition. It makes precise the definitions of the valuation route of the plan. Smooth and multiplicative points are the end states of the degree $p$ step (Section 3.6 of this volume, and target G5.4 of the plan). By Lemma 5.2.7, part 1, the condition $c_R(0) \ne 0$ does not depend on the choice of $D_R$.

**Lemma 5.2.7 (the final forms).** Assume $e(R) \ge 1$.

1. For $u \in R^\times$ we have $c_{uD_R}(0) = u(0)^{p-1} c_R(0)$.
2. $L^p = c_R(0)\, L$.
3. If $e(R) \ge 2$, then $c_R = 0$ or $\operatorname{ord}(c_R) \ge (p - 1)(e(R) - 1) \ge 1$.
4. $D_R$ is multiplicative if and only if $e(R) = 1$ and $L$ is semisimple. Then the eigenvalues of $L$ lie in $c_R(0)^{1/(p-1)} \mathbb{F}_p$. The field $D_R$ is singular and not multiplicative if and only if $e(R) \ge 2$, or $e(R) = 1$ and $L$ is nilpotent. In particular "$e(R) = 1$ and $L$ is nilpotent" is equivalent to "$e(R) = 1$ and $c_R(0) = 0$".

Node: SG000000A7 · Lean: none

Status: proved here, elementary.

*Proof.* 1. By Lemma 5.2.3, $(uD_R)^p = u^p c_R D_R + (uD_R)^{p-1}(u)\,D_R$, so $c_{uD_R} = u^{p-1}c_R + (uD_R)^{p-1}(u)/u$. The operator $uD_R$ maps $R$ into $\mathfrak{m}$, so $(uD_R)^{p-1}(u) \in \mathfrak{m}$.

2. Let $f \in \mathfrak{m}$. Then $D_R(f) \in \mathfrak{m}$, so $c_R D_R(f) \equiv c_R(0) D_R(f) \bmod \mathfrak{m}^2$. Reduce $D_R^p(f) = c_R D_R(f)$ modulo $\mathfrak{m}^2$.

3. Put $e = e(R)$. Then $D_R(\mathfrak{m}^j) \subseteq \mathfrak{m}^{j + e - 1}$, so $D_R^p(z_j) \in \mathfrak{m}^{1 + p(e - 1)}$. Choose $j$ with $\operatorname{ord}(b_j) = e$. If $c_R \ne 0$, then $\operatorname{ord}(c_R) + e = \operatorname{ord}(D_R^p(z_j)) \ge 1 + p(e - 1)$, so $\operatorname{ord}(c_R) \ge (p - 1)(e - 1)$.

4. If $c_R(0) \ne 0$, then $L$ is a root of the separable polynomial $X^p - c_R(0)X$ by part 2, so $L$ is semisimple with eigenvalues in the stated set. By part 3, $e(R) = 1$. If $e(R) = 1$, some $b_j$ has a nonzero linear term, so $L \ne 0$. If $c_R(0) = 0$, then $L^p = 0$, so $L$ is nilpotent, and a nonzero nilpotent map is not semisimple. If $e(R) \ge 2$, then $L = 0$ and $c_R(0) = 0$ by part 3. The other claims follow. $\square$

### The invariant $\gamma$

The plan defines $\iota(R, D) = (\operatorname{ord}(b), \operatorname{ord}(c_R))$ with the lexicographic order. The first entry is $e(R)$ and is well defined. The second entry is not.

**Example 5.2.8 (the naive invariant is not well defined).** Let $p = 5$ and $D_R = J_4 = z_2\partial_1 + z_3\partial_2 + z_4\partial_3$, so $D_R(z_1) = z_2$, $D_R(z_2) = z_3$, $D_R(z_3) = z_4$ and $D_R(z_4) = 0$. Its matrix $A$ is one nilpotent Jordan block of size $4$, so $A^5 = 0$ and $D_R^5 = 0$. The field is saturated, because $z_2, z_3, z_4$ have no common factor. So $c_R = 0$ and $\operatorname{ord}(c_R) = \infty$. Let $u = 1 + z_1$, a unit. By Lemma 5.2.3 with $D_R^5 = 0$ we get $(uD_R)^5 = \big((uD_R)^4(u)/u\big)\, uD_R$, so $c_{uD_R} = (uD_R)^4(u)/u$. We compute its part of degree $2$. The field $D_R$ maps homogeneous polynomials of degree $d$ to homogeneous polynomials of degree $d$, and $z_1D_R$ raises the degree by one. Since $(uD_R)^4(1) = 0$ and $D_R^4(z_1) = 0$, the part of degree $2$ of $(uD_R)^4(z_1)$ is the sum over the position of the one factor $z_1 D_R$:
$$D_R^3(z_1z_2) + D_R^2(z_1z_3) + D_R(z_1z_4) = (3z_3^2 + 4z_2z_4) + (z_3^2 + 2z_2z_4) + z_2z_4 = 4z_3^2 + 7z_2z_4.$$
Modulo $5$ this is $-z_3^2 + 2z_2z_4 \ne 0$. The factor $1/u$ does not change the part of lowest degree. So $\operatorname{ord}(c_{uD_R}) = 2$, while $\operatorname{ord}(c_{D_R}) = \infty$. The two saturations $D_R$ and $uD_R$ of the same $D$ give different second entries.

Status: proved here, by the hand computation above. Computed: the script `iota_dep.py` gives the full polynomial $c_{uD_R} = -z_3^2 + 2z_2z_4 + z_2^2z_3 - 2z_1z_3^2 - z_1z_2z_4 + z_2^4 + z_1z_2^2z_3 - z_1^2z_3^2 + 2z_1^2z_2z_4$.

**Definition 5.2.9 (the invariants $\gamma$ and $\iota$).** The field $D_R$ extends to $\widehat{R}$. Put
$$\gamma(R, D) = \sup\{\operatorname{ord}(c_{uD_R}) : u \in \widehat{R}^\times\} \in \mathbb{N} \cup \{\infty\},$$
and $\iota(R, D) = (e(R), \gamma(R, D))$ if $e(R) \ge 1$, and $\iota(R, D) = (0, 0)$ if $D_R$ is smooth. We order $\mathbb{N} \times (\mathbb{N} \cup \{\infty\})$ lexicographically. We also write $\gamma_0(R, D_R) = \operatorname{ord}(c_R)$ for one fixed saturation; then $\gamma_0 \le \gamma$.

Status: a definition, new here. The lexicographic order on $\mathbb{N} \times (\mathbb{N} \cup \{\infty\})$ is a well order.

**Lemma 5.2.10 (the invariant is well defined).** The number $\gamma(R, D)$ depends only on $R$ and $D$. If $e(R) \ge 1$, then $\gamma(R, D) = 0$ if and only if $D_R$ is multiplicative.

Node: SG000000A7 · Lean: none

Status: proved here, elementary.

*Proof.* If we replace $D_R$ by $vD_R$ with $v \in R^\times$, the set $\{uvD_R : u \in \widehat{R}^\times\}$ is the set $\{uD_R : u \in \widehat{R}^\times\}$. If $D_R$ is multiplicative, then $c_{uD_R}(0) = u(0)^{p-1}c_R(0) \ne 0$ for every unit $u$ (Lemma 5.2.7, part 1, which holds in $\widehat{R}$ with the same proof), so $\gamma = 0$. If not, then $c_{uD_R}(0) = 0$ for every $u$, so $\gamma \ge 1$. $\square$

The invariant $\gamma$ can be computed exactly. Every unit $w$ of $\widehat{R}$ with $w(0) = 1$ is a $(p - 1)$-st power of a unit, and $c_{uD_R} = w c_R - D_R^{p-1}(w)$ for $w = u^{p-1}$ (the second identity after Lemma 5.2.3). So $c_{uD_R} b_j$ is affine linear in the coefficients of $w$. Choose $j$ with $\operatorname{ord}(b_j) = e(R)$. Then $\gamma \ge N$ if and only if there is $w$ with $w(0) = 1$ and $c_{uD_R} b_l \in \mathfrak{m}^{N + e(R)}$ for all $l$. This is the solvability of a finite affine linear system over $\mathbb{F}_p$. Computed: the script `gamma.py` solves it and returns $\gamma$, or "$\gamma \ge N_{\max}$" if the system is solvable for the largest $N$ that it tries (we used $N_{\max} = 6$).

### The statement and the lemma of the plan

**Conjecture 5.2.11 (G5.2 at $m = 4$).** For each $(M, \nu) \in \mathcal{C}(4, k)$, each $p$-closed $D$ and each $R$ as in the Setting, there is a regular local ring $R_1 \supseteq R$ of the same kind (essentially of finite type over $k$, with fraction field $M$ and residue field $k$, dominated by $\mathcal{O}_\nu$) such that $D_{R_1}$ is smooth or multiplicative.

Status: open. This is target G5.2 of the plan (ValFol) at $m = 4$, with the definitions of this section. By the valuation route of the plan it implies target G5.1 at $m = 4$, through the regularity of the quotient at a smooth point and the toric form of the quotient at a multiplicative point; that implication is not proved in this handbook. The open content is in the open parts of Definition 4.4.1 with $m = 4$, but G5.2 is a statement to prove for every $\nu$.

**Remark 5.2.12 (Lemma G6'.b of the plan).** The plan proposed this lemma as the first step: if $D_R$ is singular with $L \ne 0$ nilpotent, then one blowup of the center along $\nu$ gives a point where $\iota$ drops. With Definition 5.2.6 this means: $e(R) = 1$, $c_R(0) = 0$, $R'$ is the point blowup of $R$ along $\nu$, and $\iota(R', D) < \iota(R, D)$. Theorem 5.2.17 shows that this is false, with either reading of the second entry. Theorem 5.2.22 treats the other centers.

### Blowups along a valuation

**Definition 5.2.13 (blowup along $\nu$; chart, residues, tangent direction).** Let $Z = V(z_1, \dots, z_r)$ with $2 \le r \le 4$, and $I = (z_1, \dots, z_r)$. The *blowup of $Z$ along $\nu$* is the local ring $R'$ of the blowup of $\operatorname{Spec} R$ in $Z$ at the center of $\nu$. A *point blowup* is the case $r = 4$, and the *quadratic sequence* along $\nu$ is the sequence $R = R_0 \subset R_1 \subset \cdots$ of point blowups. Choose $i_0 \le r$ with $\nu(z_{i_0}) = \nu(I)$, and put $x = z_{i_0}$. For $j \le r$, $j \ne i_0$, let $a_j \in k$ be the residue of $z_j/x$ in $\mathcal{O}_\nu$, put $Y_j = z_j/x$ and $y_j = Y_j - a_j$. We call $x$ the *chart* and the $a_j$ the *residues*. The vector $\tau_N \in k^r$ with $\tau_{i_0} = 1$ and $\tau_j = a_j$ is the *normal direction* of $\nu$. For a point center we write $\tau = \tau_N \in k^4$ and call it the *tangent direction* of $\nu$.

Status: a definition. The elements $x$, $y_j$ ($j \le r$, $j \ne i_0$) and $z_l$ ($l > r$) are a regular system of parameters of $R'$, and $R'$ is the localization of $R[z_j/x : j \le r]$ at the center of $\nu$. This is standard; compare Volume 5, Definition 1.1.2, for the quadratic transform in dimension 2.

**Lemma 5.2.14 (the chart formula and the division exponent).** In the basis $\partial_x$, $\partial_{y_j}$, $\partial_{z_l}$ of $\operatorname{Der}_k(R')$,
$$D_R = b_{i_0}\,\partial_x + \sum_{j \le r,\ j \ne i_0} \frac{b_j - Y_j b_{i_0}}{x}\,\partial_{y_j} + \sum_{l > r} b_l\,\partial_{z_l}.$$
Let $a$ be the largest integer such that $x^a$ divides all these coefficients in $R'$. Then $a \ge -1$, and $D_{R'} = x^{-a} D_R$ up to a unit of $R'$. We call $a$ the *division exponent* of the blowup.

Node: SG000000BR · Lean: none

Status: proved here.

*Proof.* The formula is the chain rule: $D_R(x) = b_{i_0}$, $D_R(Y_j) = (b_j - Y_j b_{i_0})/x$ and $D_R(z_l) = b_l$. All coefficients of $xD_R$ lie in $R'$, so $a \ge -1$. We show that no height one prime $\pi \ne xR'$ of $R'$ contains all coefficients of $x^{-a}D_R$. Since $x \notin \pi$, the discrete valuation ring $R'_\pi$ is a localization of $R[z_j/x][1/x] = R[1/x]$, so $R'_\pi = R_{\mathfrak{q}}$ with $\mathfrak{q} = \pi \cap R$ of height one. The two bases of derivations differ by a matrix that is invertible over $R[1/x]$, and $x$ is a unit of $R_{\mathfrak{q}}$. The $b_j$ have no common prime factor, so $\mathfrak{q}$ does not contain all $b_j$. Hence $\pi$ does not contain all coefficients in the new basis. $\square$

**Lemma 5.2.15 (the three cases of the division exponent).** Let $\bar R = R/I$.

1. $a = -1$ if and only if $Z$ is not invariant, that is, $b_j \notin I$ for some $j \le r$.
2. $a \ge 0$ if and only if $Z$ is invariant, that is, $b_j \in I$ for all $j \le r$.
3. $a \ge 1$ if and only if $b_j \in I$ for all $j$ (that is, $Z \subseteq \operatorname{Sing}(D_R)$) and the normal linear part is radial: there is $h \in \bar R$ with $b_j \equiv h z_j \bmod I^2$ for all $j \le r$.
4. If $e(R) = 1$ and $L$ is nilpotent, then in case 3 we have $h \in \mathfrak{m}_{\bar R}$. If also $Z$ is the closed point, then case 3 does not occur: a point blowup of a field with $L \ne 0$ nilpotent has $a = 0$.

Node: SG000000BR · Lean: none

Status: proved here.

*Proof.* The ideal $xR'$ is prime, $R'/xR'$ is a localization of the polynomial ring $\bar R[Y_j : j \ne i_0]$, and $R \to R'/xR'$ factors through the injective map $\bar R \to \bar R[Y]$. In particular $xR' \cap R = I$. For $f \in I$ with $f \equiv \sum_{i \le r} h_i z_i \bmod I^2$ we have $f/x \equiv \sum_i h_i Y_i \bmod x$, with $Y_{i_0} = 1$.

2. If all $b_j \in I$ for $j \le r$, write $b_j = x\beta_j$ with $\beta_j \in R'$. The coefficients become $x\beta_{i_0}$, $\beta_j - Y_j\beta_{i_0}$ and $b_l$, all in $R'$, so $a \ge 0$.

1. Assume that $b_{j_1} \notin I$ for some $j_1 \le r$. Modulo $x$, the coefficients of $xD_R$ are $0$, $\bar b_j - Y_j \bar b_{i_0}$ and $0$. If all $\bar b_j - Y_j\bar b_{i_0}$ vanish in $\bar R[Y]$, then the coefficient of the variable $Y_j$ (there is one, since $r \ge 2$) gives $\bar b_{i_0} = 0$, and then $\bar b_j = 0$ for all $j \le r$. This is false. So $x$ does not divide $xD_R$, and $a = -1$. Parts 1 and 2 are complementary.

3. Assume $a \ge 0$ and write $b_j \equiv \sum_{i \le r} h_{ji} z_i \bmod I^2$ for $j \le r$. Then $\beta_j \equiv \sum_i h_{ji} Y_i \bmod x$. The condition $a \ge 1$ says that $x$ divides $b_l$ for $l > r$, that is $b_l \in I$, and that $\sum_i h_{ji}Y_i = Y_j \sum_i h_{i_0 i}Y_i$ in $\bar R[Y]$ for all $j \ne i_0$. Comparing the coefficients gives $h_{ji} = 0$ for $i \ne j$ and $h_{jj} = h_{i_0i_0}$. So $(h_{ji}) = h \cdot \mathrm{Id}$ with $h = h_{i_0i_0}$. The converse is the same computation read backwards.

4. The subspace $N$ of $\mathfrak{m}/\mathfrak{m}^2$ spanned by $\bar z_1, \dots, \bar z_r$ is stable under $L$, and $L|_N = h(0)\,\mathrm{Id}$. A nilpotent $L$ forces $h(0) = 0$. If $r = 4$, then $\bar R = k$, so $h = 0$ and $L = 0$, which contradicts $e(R) = 1$. $\square$

We call a blowup with $a \ge 1$ *dicritical*. If $e(R) \ge 2$, every point blowup is dicritical, by part 3 with $h = 0$.

**Lemma 5.2.16 (the value lemma).** Let $f \in I$ with $f \equiv \sum_{i \le r} h_i z_i \bmod I^2$. Then $\nu(f) \ge \nu(I)$, with equality if and only if $\sum_i h_i(0)\tau_i \ne 0$. If $e(R) \ge 1$, then $\nu(D_R(\mathfrak{m})) = \min_j \nu(b_j)$.

Node: SG000000BR · Lean: none

Status: proved here, elementary.

*Proof.* We have $f = x \cdot (f/x)$, and the value of $f/x$ at the closed point of $R'$ is $\sum_i h_i(0)\tau_i$. So $\nu(f/x) = 0$ if and only if this number is not $0$. For the second claim, $D_R(\sum_j g_j z_j) = \sum_j D_R(g_j)z_j + \sum_j g_j b_j$, and the first sum has value larger than $\nu(\mathfrak{m})$ when $e(R) \ge 1$; the minimum of the values is attained at some $f = z_j$. $\square$

### Point blowups of a nilpotent field: Theorem A

**Theorem 5.2.17 (Theorem A: point blowups of a nilpotent field).** Let $e(R) = 1$ and let $L \ne 0$ be nilpotent. Let $R'$ be the point blowup of $R$ along $\nu$, with chart $x = z_{i_0}$ and tangent direction $\tau$, and let $A$ be the matrix of Definition 5.2.6.

1. $D_{R'} = D_R$: the division exponent is $0$.
2. $c_{R'} = c_R$, and $c_R \in \mathfrak{m} \subseteq \mathfrak{m}'$. So $D_{R'}$ is not multiplicative.
3. $D_{R'}$ is smooth if and only if $A\tau \ne 0$, if and only if $\nu(D_R(\mathfrak{m})) = \nu(\mathfrak{m})$. More precisely, the $\partial_{y_j}$-coefficient of $D_{R'}$ takes the value $(A\tau)_j - \tau_j(A\tau)_{i_0}$ at the closed point of $R'$, and the $\partial_x$-coefficient lies in $\mathfrak{m}'$.
4. If $D_{R'}$ is not smooth, then $e(R') \ge 1$, $\gamma(R', D) \ge \gamma(R, D)$ and $\gamma_0(R', D_R) \ge \gamma_0(R, D_R)$. So $\iota(R', D) \ge \iota(R, D)$: the invariant never drops along a point blowup of a nilpotent field.
5. Both $e(R') = 1$ and $e(R') = 2$ occur, and $\gamma$ can go up while $e$ stays $1$.

Node: SG000000BR · Lean: none

Status: proved here. The theorem does not use the value group, the rational rank, the cell of $\nu$ or the defect of the step $\ker D \subseteq M$. The valuation enters only through $\tau$, and only in part 3.

*Proof.* 1. This is Lemma 5.2.15, part 4, with Lemma 5.2.14.

2. By part 1 the saturation is the same field, so $c_{R'} = c_R$. By Lemma 5.2.7, part 4, $c_R(0) = 0$, so $c_R \in \mathfrak{m} \subseteq \mathfrak{m}'$. By Lemma 5.2.7, part 1, the condition $c_{R'}(0) = 0$ does not depend on the unit, and by Lemma 5.2.7, part 4, a singular field with $c(0) = 0$ is not multiplicative. A smooth field is not multiplicative by definition.

3. Write $b_j = x\beta_j$ as in the proof of Lemma 5.2.15. The class of $\beta_j$ modulo $x$ is the linear form $\ell_j(Z) = \sum_l A_{jl} Z_l$ at $Z = (Y_1, \dots, 1, \dots, Y_4)$, with $1$ at the place $i_0$, because $b_j \equiv \ell_j(z) \bmod \mathfrak{m}^2$ and $\mathfrak{m}^2R' = x^2R'$. By Lemma 5.2.14 with $a = 0$, the coefficients of $D_{R'}$ are $x\beta_{i_0} \in \mathfrak{m}'$ and $\beta_j - Y_j\beta_{i_0}$ for $j \ne i_0$. At the closed point of $R'$ we have $x = 0$ and $Y = \tau$, so $\beta_j(0) = (A\tau)_j$, and the $\partial_{y_j}$-coefficient takes the value $(A\tau)_j - \tau_j(A\tau)_{i_0}$. All these values vanish if and only if $A\tau = \lambda\tau$ with $\lambda = (A\tau)_{i_0}$. The matrix $A$ is nilpotent and $\tau \ne 0$, so $\lambda = 0$. Hence $D_{R'}$ is singular if and only if $A\tau = 0$. For the value form: by Lemma 5.2.16, $\nu(D_R(\mathfrak{m})) = \min_j\nu(b_j) = \nu(x) + \min_j\nu(\beta_j)$, and $\min_j\nu(\beta_j) = 0$ if and only if some $\beta_j(0) = (A\tau)_j$ is not $0$.

4. If $D_{R'}$ is singular, all its coefficients lie in $\mathfrak{m}'$, so $e(R') \ge 1$. The local map $R \to R'$ extends to $\widehat{R} \to \widehat{R'}$ and maps units to units. If $f \in \mathfrak{m}^n$, then $f \in \mathfrak{m}'^n$, so $\operatorname{ord}_{\mathfrak{m}'}(f) \ge \operatorname{ord}_{\mathfrak{m}}(f)$. For $u \in \widehat{R}^\times$ the element $c_{uD_R}$ is the same in both rings, because $D_{R'} = D_R$. So $\gamma(R', D) \ge \sup_{u \in \widehat{R}^\times}\operatorname{ord}_{\mathfrak{m}'}(c_{uD_R}) \ge \gamma(R, D)$. With $u = 1$ we get $\gamma_0(R', D_R) \ge \gamma_0(R, D_R)$. If $e(R') \ge 2$, then $\iota(R') > \iota(R)$. If $e(R') = 1$, then $\iota(R') = (1, \gamma(R')) \ge (1, \gamma(R))$.

5. See Examples 5.2.19, 5.2.20 and 5.2.21. $\square$

**Corollary 5.2.18 (Lemma G6'.b is false).** Lemma G6'.b of the plan (Remark 5.2.12) is false, in every cell of $\mathcal{C}(4, k)$ and with or without defect. Explicit counterexamples are Examples 5.2.19 and 5.2.20, and Example 5.2.21 with the exact invariant.

Node: SG000000BR · Lean: none

Status: proved here, from Theorem 5.2.17 and the examples.

*Proof.* By Theorem 5.2.17, part 4, a point blowup of a nilpotent field never lowers $\iota$, whether the second entry is $\gamma$ or $\gamma_0$. In Example 5.2.19 the blowup is singular for every $\nu$ with $\nu(z_1) < \nu(z_j)$ for $j \ge 2$. Such coordinates exist for every $(M, \nu)$ and every $R$: take a regular system of parameters $w_1, \dots, w_4$ with $\nu(w_1)$ minimal, put $z_1 = w_1$, and replace $w_j$ by $z_j = w_j - a_jw_1$, where $a_j$ is the residue of $w_j/w_1$. Then $J_4$ in the coordinates $z_j$ is a counterexample, in every cell. $\square$

**Example 5.2.19 (one Jordan block).** Let $p \ge 5$ and $D = J_4 = z_2\partial_1 + z_3\partial_2 + z_4\partial_3$. It is linear with $A^4 = 0$, so for $p \ge 5$ the field $D^p$ is the linear field of $A^p = 0$, and $c = 0$. For $p = 3$ we have $A^3 \ne 0$, and $J_4$ is not $p$-closed. The field is saturated, so $\iota(R) = (1, \infty)$. Let $\nu(z_1) < \nu(z_j)$ for $j = 2, 3, 4$. Then $\tau = e_1$, the chart is $x = z_1$ and all residues are $0$. The first column of $A$ is $0$, because no $b_j$ has a term in $z_1$, so $A\tau = 0$. With $z_j = xy_j$:
$$D(x) = xy_2, \quad D(y_2) = y_3 - y_2^2, \quad D(y_3) = y_4 - y_2y_3, \quad D(y_4) = -y_2y_4.$$
So $e(R') = 1$, the linear part has the Jordan type $(3, 1)$ ($\bar y_2 \mapsto \bar y_3 \mapsto \bar y_4 \mapsto 0$ and $\bar x \mapsto 0$), $c_{R'} = 0$, and $\iota(R') = (1, \infty) = \iota(R)$.

Status: proved here, by hand. Computed: the script `pclosed.py` checks $D^p(z_j)\,b_l = D^p(z_l)\,b_j$ for all $j, l$, for the fields of this section.

**Example 5.2.20 (the first entry goes up).** Let $p \ge 3$ and $D_2 = z_2\partial_1 + z_3^2\partial_2$. Then $D_2(z_1) = z_2$, $D_2(z_2) = z_3^2$ and $D_2(z_3) = D_2(z_4) = 0$, so $D_2^p(z_1) = D_2^{p-2}(z_3^2) = 0$ and $D_2^p = 0$. The field is saturated, $e = 1$, and $L$ is $\bar z_1 \mapsto \bar z_2$, so $\iota(R) = (1, \infty)$. Let $\nu(z_1) < \nu(z_j)$ for $j \ge 2$. With $x = z_1$ and $z_j = xy_j$:
$$D(x) = xy_2, \quad D(y_2) = xy_3^2 - y_2^2, \quad D(y_3) = -y_2y_3, \quad D(y_4) = -y_2y_4.$$
All coefficients have order $2$, so $\iota(R') = (2, \infty) > \iota(R)$. If instead the residue $a_3$ of $z_3/z_1$ is not $0$, then $D(y_2)$ contains the term $a_3^2 x$ and $e(R') = 1$.

Status: proved here, by hand.

**Example 5.2.21 (the second entry goes up).** Let $p = 7$ and let $D = 2z_2\partial_1 + 3z_1^2\partial_2$, the Hamiltonian field of $h = z_2^2 - z_1^3$, on $k[z_1, \dots, z_4]_{(z)}$. It kills $h$, $z_3$ and $z_4$, so it is $p$-closed by the first construction after Lemma 5.2.2. It is saturated, $e = 1$, and $L$ is one Jordan block of size $2$ (Jordan type $(2, 1, 1)$). Let $\nu$ be the valuation `nuA2` of Example 5.2.30, with $\nu(z) = (1, 13/7, 20/7, 27/7)$. Along the quadratic sequence:

| ring | $\iota$ | Jordan type | division exponent of the next blowup |
|---|---|---|---|
| $R_0$ | $(1, 2)$ | $(2, 1, 1)$ | $0$ |
| $R_1$ | $(1, 3)$ | $(2, 1, 1)$ | $0$ |
| $R_2$ | $(2, \ge 6)$ | none ($e = 2$) | $1$ |
| $R_3$ | $(1, 0)$, multiplicative | linear part $\operatorname{diag}(-3, -1, 0, 0)$ | $0$ |

At $R_2$ the saturated field is $(-3z_1z_2 - 3z_1^2)\partial_1 + (-2z_2^2 + 3z_1z_2)\partial_2 - 3z_1z_3\partial_3 - 3z_1z_4\partial_4$ in the coordinates of $R_2$. The point blowup in the chart $z_1$ divides it by $x$ once and gives $(-3z_1 - 3z_1z_2)\partial_1 + (-z_2 + z_2^2)\partial_2 + 3z_2z_3\partial_3 + 3z_2z_4\partial_4$, whose linear part is semisimple and not zero. The field stays multiplicative at $R_4$, $R_5$ and $R_6$. For $p = 5$ the same field along `nuA2` gives $(1, \ge 6)$, $(1, \ge 6)$, $(2, \ge 6)$, $(1, 0)$.

Status: computed, by the script `exC.py`: the chart formula of Lemma 5.2.14 with exact arithmetic over $\mathbb{F}_p$, the residues from the truncated arc, and $\gamma$ by `gamma.py`. The fields at $R_2$ and $R_3$ can be checked by hand from Lemma 5.2.14. So the invariant goes up twice, and then the field becomes multiplicative after a dicritical step.

### Other centers: Theorem B

**Theorem 5.2.22 (Theorem B: any regular center).** Let $e(R) = 1$ and let $L \ne 0$ be nilpotent. Let $Z = V(z_1, \dots, z_r)$ with $2 \le r \le 4$, let $R'$ be the blowup of $Z$ along $\nu$, and let $a$ be its division exponent.

1. If $Z$ is not invariant ($a = -1$), then $D_{R'} = xD_R$, and it is singular and not multiplicative. Its invariant $\gamma$ can drop (Example 5.2.23).
2. If $Z$ is invariant and the blowup is not dicritical ($a = 0$), then $D_{R'} = D_R$ and $c_{R'} = c_R$. Let $L_N$ be the restriction of $L$ to the stable subspace $N = \langle \bar z_1, \dots, \bar z_r\rangle$, with matrix $A_N$. Then $D_{R'}$ is smooth if and only if $A_N\tau_N \ne 0$, if and only if $\nu(D_R(I)) = \nu(I)$. Otherwise $D_{R'}$ is not multiplicative and $\iota(R') \ge \iota(R)$.
3. If the blowup is dicritical ($a \ge 1$), then $Z \subseteq \operatorname{Sing}(D_R)$, the normal linear part is $h\,\mathrm{Id}$ with $h \in \mathfrak{m}_{\bar R}$, and $r \le 3$. The field $D_{R'}$ can be smooth, or singular with a larger $\iota$ (Example 5.2.24).

So a nilpotent field can become multiplicative in one blowup only through a dicritical blowup.

Node: SG000000BR · Lean: none

Status: proved here.

*Proof.* 1. By Lemmas 5.2.14 and 5.2.15, $D_{R'} = xD_R$, with the coefficients $xb_{i_0}$, $b_j - Y_jb_{i_0}$ and $xb_l$. All $b_j$ lie in $\mathfrak{m} \subseteq \mathfrak{m}'$, so $D_{R'}$ is singular. By Lemma 5.2.3, $c_{xD_R} = x^{p-1}c_R + (xD_R)^{p-1}(x)/x$. Put $h_0 = 1$ and $h_{i+1} = D_R(x)h_i + xD_R(h_i)$. Then $(xD_R)^i(x) = xh_i$ by induction, all $h_i$ lie in $R$, and $h_i \in \mathfrak{m}$ for $i \ge 1$, because $D_R(R) \subseteq \mathfrak{m}$. So $c_{R'} = x^{p-1}c_R + h_{p-1} \in \mathfrak{m}'$, and $D_{R'}$ is not multiplicative by Lemma 5.2.7.

2. By Lemmas 5.2.14 and 5.2.15, $D_{R'} = D_R$, so $c_{R'} = c_R$. The coefficients of $D_{R'}$ are $x\beta_{i_0}$, $\beta_j - Y_j\beta_{i_0}$ for $j \le r$, $j \ne i_0$, and $b_l \in \mathfrak{m} \subseteq \mathfrak{m}'$ for $l > r$. Write $b_j \equiv \sum_{i \le r} h_{ji} z_i \bmod I^2$ for $j \le r$. Then $\beta_j(0) = \sum_i h_{ji}(0)\tau_i$, and $(h_{ji}(0))$ is the matrix $A_N$. As in the proof of Theorem 5.2.17, part 3, all values $\beta_j(0) - \tau_j\beta_{i_0}(0)$ vanish if and only if $A_N\tau_N$ is a multiple of $\tau_N$, and since $A_N$ is nilpotent, if and only if $A_N\tau_N = 0$. The value form follows from Lemma 5.2.16 as before. If $D_{R'}$ is singular, the proof of Theorem 5.2.17, parts 2 and 4, applies word for word.

3. The conditions are Lemma 5.2.15, parts 3 and 4. For a point center, case 3 does not occur. The examples show the two outcomes.

The last sentence follows from parts 1 and 2 and Theorem 5.2.17. $\square$

**Example 5.2.23 (a center that is not invariant lowers $\gamma$).** Let $p = 5$, $D = J_4$, $\nu$ the valuation `nuA2` with $\nu(z) = (1, 9/5, 14/5, 19/5)$, and the center the curve $V(z_1, z_2, z_3)$. It is not invariant, since $D(z_3) = z_4 \notin I$. The chart is $x = z_1$ with residues $0$, the division exponent is $-1$, and
$$D_{R'} = x^2y_2\,\partial_x + x(y_3 - y_2^2)\,\partial_{y_2} + (z_4 - xy_2y_3)\,\partial_{y_3}.$$
This field has $e = 1$ and Jordan type $(2, 1, 1)$ ($\bar y_3 \mapsto \bar z_4$), and $\gamma(R') = 5$. So $\iota$ goes from $(1, \infty)$ to $(1, 5)$, a strict drop, but to a nilpotent field. The next point blowup (chart $y_2$, residues $0$, $a = 0$) gives $\iota = (1, \ge 6)$, again larger, as Theorem 5.2.17 predicts.

Status: the field $D_{R'}$ is proved here by Lemma 5.2.14. The value $\gamma(R') = 5$ is computed by `exC.py` and `gamma.py`, exactly, as described after Lemma 5.2.10.

**Example 5.2.24 (a dicritical center: the side of approach matters).** Let $D_6 = z_3(z_1\partial_1 + z_2\partial_2) + z_1\partial_4$. Then $D_6(z_1) = z_1z_3$, $D_6(z_2) = z_2z_3$, $D_6(z_3) = 0$ and $D_6(z_4) = z_1$. So $D_6^n(z_1) = z_1z_3^n$, $D_6^n(z_2) = z_2z_3^n$ and $D_6^p(z_4) = z_1z_3^{p-1}$, hence $D_6^p = z_3^{p-1}D_6$. The field is saturated, $e = 1$, and $L$ is $\bar z_4 \mapsto \bar z_1$. The center $Z = V(z_1, z_2)$ lies in $\operatorname{Sing}(D_6)$, and the normal linear part is radial with $h = z_3 \in \mathfrak{m}_{\bar R}$. So $a \ge 1$.

1. If $\nu(z_1) < \nu(z_2)$: the chart is $x = z_1$ with $z_2 = xy$. Then $D_6(x) = xz_3$, $D_6(y) = 0$ and $D_6(z_4) = x$, so $D_6 = x(z_3\partial_x + \partial_{z_4})$, $a = 1$, and $D_{R'} = z_3\partial_x + \partial_{z_4}$ is smooth.
2. If $\nu(z_2) < \nu(z_1)$: the chart is $x = z_2$ with $z_1 = xy$. Then $D_6(x) = xz_3$, $D_6(y) = 0$ and $D_6(z_4) = xy$, so $a = 1$ and $D_{R'} = z_3\partial_x + y\partial_{z_4}$. This field has $e = 1$, Jordan type $(2, 2)$ and $c_{R'} = 0$, so $\iota(R') = (1, \infty)$.

For $p = 5$, $\gamma(R) = 4$, so in case 2 the invariant goes up from $(1, 4)$ to $(1, \infty)$.

Status: proved here, by hand, except $\gamma(R) = 4$, which is computed by `gamma.py`.

### Point blowups alone do not work: Proposition C

**Proposition 5.2.25 (Proposition C: a quadratic sequence that never ends).** Let $p \ge 5$ and $D = J_4$. Let $\nu$ be centered at $R_0 = k[z_1, \dots, z_4]_{(z)}$, with $\alpha = \nu(z_1)$ and $\beta = \nu(z_2)$ rationally independent, $\alpha < \beta < 2\alpha$, $\nu(z_3) = \alpha + \beta$ and $\nu(z_4) = 2\alpha + \beta$. Let $R_0 \subset R_1 \subset \cdots$ be the quadratic sequence along $\nu$. Then for every $n \ge 0$ we have $D_{R_n} = J_4$, $e(R_n) = 1$ and $c_{R_n} = 0$, so $\iota(R_n) = (1, \infty)$. The Jordan type is $(4)$ for $n = 0$, $(3, 1)$ for $n = 1$ and $(2, 1, 1)$ for $n \ge 2$. No ring of the quadratic sequence is smooth or multiplicative for $D$. If also $\Gamma = \mathbb{Z}\alpha + \mathbb{Z}\beta$ or $\Gamma = \mathbb{Z}[1/p]\alpha + \mathbb{Z}\beta$, and the residues $c_3$ of $z_3/(z_1z_2)$ and $c_4$ of $z_4/(z_1^2z_2)$ satisfy $c_3^2 \ne 2c_4$, then the step $\ker J_4 \subseteq M$ has defect.

Node: SG000000BR · Lean: none

Status: proved here. The proof uses only the four values $\nu(z_j)$, and the fact that $z_3/(z_1z_2)$ and $z_4/(z_1^2z_2)$ are units of $\mathcal{O}_\nu$, which follows from the values. It does not use the cell of $\nu$ or the defect.

*Proof.* Step 1 (the rings). We claim that for $n \ge 1$ the ring $R_n$ is the localization at the origin of $k[x, y, w_3, w_4]$, where $x$ and $y$ are Laurent monomials in $z_1, z_2$ with $z_1, z_2 \in k[x, y]$ monomials, and there is a Laurent monomial $M_n$ in $z_1, z_2$ with
$$z_1z_2 = M_n\,xy, \qquad z_3 = M_n w_3, \qquad z_4 = M_n w_4.$$
For $n = 1$: the minimum of $\alpha$, $\beta$, $\alpha + \beta$, $2\alpha + \beta$ is $\alpha$, attained once. So the chart is $z_1$, all residues are $0$, and $x = z_1$, $y = z_2/z_1$, $w_j = z_j/z_1$, $M_1 = z_1$. For the induction step, the relations give $\nu(w_3) = \nu(z_1z_2) - \nu(M_n) = \nu(x) + \nu(y)$ and $\nu(w_4) = \nu(x) + \nu(y) + \alpha$, so $\nu(w_3)$ and $\nu(w_4)$ are larger than $\nu(x)$ and $\nu(y)$. The pair $(\nu(x), \nu(y))$ comes from $(\alpha, \beta)$ by steps of the subtractive Euclidean algorithm, which are unimodular. So it is a basis of $\mathbb{Z}\alpha + \mathbb{Z}\beta$, its two entries are positive and rationally independent, and they are distinct. Hence the minimum of the four values is attained exactly once, at $x$ or at $y$, and all residues are $0$. If it is at $x$, put $x' = x$, $y' = y/x$, $w'_j = w_j/x$ and $M_{n+1} = M_n x$. Then $M_{n+1}x'y' = M_nxy$ and $z_j = M_{n+1}w'_j$. The case of $y$ is symmetric. The substitutions $y = xy'$ and $x = yx'$ keep $z_1$ and $z_2$ monomials in the new $x, y$ with nonnegative exponents.

Step 2 (exponents). At $R_1$ we have $\nu(y) = \beta - \alpha < \alpha = \nu(x)$, so the chart of $R_1$ is $y = z_2/z_1$, and $R_2$ has $x_2 = z_2/z_1$ and $y_2 = z_1^2/z_2$, with $z_1 = x_2y_2$. Each later substitution keeps both exponents of $z_1$ in $x, y$ at least $1$. So $z_1/(xy) \in R_n$ for $n \ge 2$.

Step 3 (the field). For a Laurent monomial $N = z_1^iz_2^j$ we have $D(N)/N = i\,z_2/z_1 + j\,z_3/z_2$. Here $z_2/z_1 \in R_1 \subseteq R_n$ has positive value, so it lies in $\mathfrak{m}_n$. Also $M_n = z_1z_2/(xy)$, so $z_3/z_2 = M_nw_3/z_2 = (z_1/(xy))\,w_3$, which lies in $\mathfrak{m}_n$ for $n \ge 2$ by Step 2. So $D(x) = xh_x$, $D(y) = yh_y$ and $D(M_n) = M_nh_M$ with $h_x, h_y, h_M \in \mathfrak{m}_n$, and
$$D(w_3) = \frac{z_4}{M_n} - w_3h_M = w_4 - w_3h_M, \qquad D(w_4) = -w_4h_M.$$
So the coefficients of $D$ in the basis $\partial_x, \partial_y, \partial_{w_3}, \partial_{w_4}$ are $xh_x$, $yh_y$, $w_4 - w_3h_M$ and $-w_4h_M$. They have order $1$, and the linear part is $\bar w_3 \mapsto \bar w_4$, of Jordan type $(2, 1, 1)$. For $n = 1$ the field is the one of Example 5.2.19, of type $(3, 1)$.

Step 4 (saturation). $D_{R_0} = J_4$, with $e = 1$ and $L \ne 0$ nilpotent. If this holds at $R_n$, then Theorem 5.2.17, part 1, gives $D_{R_{n+1}} = J_4$, and Step 3 shows that $e(R_{n+1}) = 1$ and that $L$ is nilpotent and not zero. Since $J_4^p = 0$ for $p \ge 5$, $c_{R_n} = 0$ and $\gamma(R_n) = \infty$.

Step 5 (defect). $J_4(z_4) = 0$ and $J_4(z_3^2 - 2z_2z_4) = 2z_3z_4 - 2z_3z_4 = 0$. So $z_4$ and $q = z_3^2 - 2z_2z_4$ lie in $M' = \ker J_4$. We have $q = z_1^2z_2^2\big((z_3/(z_1z_2))^2 - 2z_4/(z_1^2z_2)\big)$, and the second factor has the residue $c_3^2 - 2c_4 \ne 0$. So $\nu(q) = 2\alpha + 2\beta$ and $\nu(z_4) = 2\alpha + \beta$ lie in $\Gamma_{M'}$, hence $\beta \in \Gamma_{M'}$ and $2\alpha \in \Gamma_{M'}$. Also $p\Gamma \subseteq \Gamma_{M'}$, so $p\alpha \in \Gamma_{M'}$, and since $p$ is odd, $\alpha \in \Gamma_{M'}$. If $\Gamma = \mathbb{Z}\alpha + \mathbb{Z}\beta$, this gives $\Gamma_{M'} = \Gamma$. If $\Gamma = \mathbb{Z}[1/p]\alpha + \mathbb{Z}\beta$, then $p\Gamma = \mathbb{Z}[1/p]\alpha + p\mathbb{Z}\beta$, and with $\beta$ we get $\Gamma_{M'} = \Gamma$. In both cases the step has defect, by the remark after Lemma 5.2.2. $\square$

So the point blowup approach to G5.2 fails already for a linear nilpotent field and a valuation of rational rank 2: no ring of the quadratic sequence is smooth or multiplicative, and every invariant of the formal germ that is monotone under inclusion of local rings stays constant or goes up. Valuations with these data exist. One explicit family is the arc `nuP` of Example 5.2.30; it is meant to lie in the part $\mathrm{N}(2, 2)$ of Definition 4.1.7, but we did not prove the cell membership. Computed: the script `exF.py` runs 12 steps of the quadratic sequence along `nuP` for $p = 5$ and finds $\iota = (1, \ge 4)$, type $(2, 1, 1)$ and all residues $0$ at each step, in agreement with the proposition.

### The rescue by the Jordan chain surface: Proposition D

Let $F_2$ be the field on $k[a, b, c, d]_{(a, b, c, d)}$
$$F_2 = a(2b - c)\,\partial_a + b(c - b)\,\partial_b + (d - c^2)\,\partial_c - cd\,\partial_d.$$
It is what $J_4$ becomes after two point blowups with zero residues, first in the chart $z_1$ and then in the chart $y_2 = z_2/z_1$. Indeed, with $a = z_1^2/z_2$, $b = z_2/z_1$, $c = z_3/z_2$ and $d = z_4/z_2$, Lemma 5.2.14 gives $D(b) = b(c - b)$, $D(a) = a(2b - c)$, $D(c) = d - c^2$ and $D(d) = -cd$. This happens exactly when $\nu(z_1) < \nu(z_j)$ for $j \ge 2$ and $\nu(z_2) < \min(2\nu(z_1), \nu(z_3), \nu(z_4))$. The rings $R_2$ of Proposition 5.2.25 have this form. The surface $V(c, d)$ is invariant, because $F_2(c) = d - c^2$ and $F_2(d) = -cd$ lie in $(c, d)$, and it is not contained in $\operatorname{Sing}(F_2)$. The linear part of $F_2$ is $\bar c \mapsto \bar d$, and $V(c, d)$ is the surface cut out by this Jordan chain.

Let $Q$ be the logarithmic quadratic field $Q = \sum_{u \in \{a, b, c, d\}} u\,\ell_u\,\partial_u$ with
$$\ell_a = 2b - c, \qquad \ell_b = c - b, \qquad \ell_c = d - c, \qquad \ell_d = -d.$$
No $\ell_u$ contains the variable $a$.

**Lemma 5.2.26 (the log lemma).** Let $G = \sum_u u\,m_u\,\partial_u$ on $k[u_1, \dots, u_4]_{(u)}$, where $m_u = \sum_v m_{uv}v$ are linear forms with coefficients in $\mathbb{F}_p$ and $G$ is saturated. Blow up the origin in the chart $x = u_i$ with all residues $0$, so $u_v = xu'_v$ for $v \ne i$, and put $Y_i = 1$ and $Y_v = u'_v$. Assume that the forms $m_v$ ($v \ne i$) are not all equal to $m_i$. Then the division exponent is $1$, and
$$G' = x\,m_i(Y)\,\partial_x + \sum_{v \ne i} u'_v\,\big(m_v(Y) - m_i(Y)\big)\,\partial_{u'_v}.$$
Its linear part is diagonal, with the entries $\lambda_x = m_{ii}$ and $\lambda_v = m_{vi} - m_{ii}$ for $v \ne i$. If some $\lambda$ is not $0$, then $G'$ is multiplicative. If all $\lambda$ are $0$, then $G'$ is again a saturated logarithmic quadratic field, with the linear forms $\sum_{w \ne i} m_{iw}u'_w$ for $x$ and $\sum_{w \ne i}(m_{vw} - m_{iw})u'_w$ for $u'_v$.

Node: SG000000BR · Lean: none

Status: proved here, elementary.

*Proof.* We have $G(x) = x\,m_i(u) = x^2 m_i(Y)$, and $G(u'_v) = (G(u_v) - u'_vG(x))/x = (x^2u'_vm_v(Y) - x^2u'_vm_i(Y))/x = x\,u'_v(m_v(Y) - m_i(Y))$. The polynomials $u'_v(m_v(Y) - m_i(Y))$ do not contain $x$, and one of them is not $0$ by the assumption, so $x$ does not divide it. Hence the division exponent is $1$, and $G'$ is saturated by Lemma 5.2.14. The constant term of $m_i(Y)$ is $m_{ii}$, and the constant term of $m_v(Y) - m_i(Y)$ is $m_{vi} - m_{ii}$. This gives the linear part. If some $\lambda \ne 0$, then $e(G') = 1$ and the linear part is semisimple and not zero, so $G'$ is multiplicative by Lemma 5.2.7, part 4. If all $\lambda = 0$, the constant terms vanish, and the remaining terms are as stated. $\square$

**Proposition 5.2.27 (Proposition D: the Jordan chain surface).** Let $\nu$ be centered at the origin of $k[a, b, c, d]$, consider the field $F_2$, and let $R'$ be the blowup of $V(c, d)$ along $\nu$.

1. If $\nu(d) \le \nu(c)$, then $D_{R'}$ is smooth.
2. If $\nu(c) < \nu(d)$, then in the chart $c$, with $d = cd'$, we have $D_{R'} = Q$ in the coordinates $(a, b, c, d')$, and $e(R') = 2$.
3. Consider the quadratic sequence of $Q$ along $\nu$. Assume the hypothesis (H): at each step up to and including the first step whose chart is not $a$, the minimum of the values of the four coordinates is attained only once, so that all residues are $0$. Then there is $n \ge 0$ such that the first $n$ steps have the chart $a$ and $e = 2$, and step $n + 1$ gives a multiplicative field.
4. For $D = J_4$ with $p \ge 5$ and every $\nu$ as in Proposition 5.2.25, the sequence "two point blowups, the blowup of $V(c, d)$, then point blowups" reaches a multiplicative ring after finitely many steps. So Conjecture 5.2.11 holds for $D = J_4$, these $\nu$ and $R = R_0$, although no quadratic sequence works.

Node: SG000000BR · Lean: none

Status: proved here. Part 3 is proved under the hypothesis (H). Without (H) it is open; Remark 5.2.28 treats some of the remaining cases.

*Proof.* The surface $V(c, d)$ is invariant and not in $\operatorname{Sing}(F_2)$, so the division exponent is $0$ by Lemma 5.2.15.

1. If $\nu(d) < \nu(c)$, the chart is $d$ with $c = dc'$ and $c' \in \mathfrak{m}'$. Then $D(d) = -cd = -d^2c'$ and $D(c') = (D(c) - c'D(d))/d = (d - d^2c'^2 + d^2c'^2)/d = 1$. If $\nu(c) = \nu(d)$, the chart is $c$ with $d = c(d' + r)$, where $r \ne 0$ is the residue of $d/c$. Then $D(c) = c(d' + r - c)$ and $D(d') = (D(d) - (d' + r)D(c))/c = -(d' + r)^2$, whose value at the origin is $-r^2 \ne 0$. In both cases a coefficient is a unit, so $D_{R'}$ is smooth.

2. In the chart $c$ with $d = cd'$ and residue $0$: $D(c) = cd' - c^2 = c(d' - c)$ and $D(d') = (D(d) - d'D(c))/c = (-c^2d' - cd'^2 + c^2d')/c = -d'^2$. With $D(a) = a(2b - c)$ and $D(b) = b(c - b)$, this is $Q$. All coefficients have order $2$ and have no common factor, so $D_{R'} = Q$ and $e(R') = 2$.

3. We apply Lemma 5.2.26 to $Q$. Its assumption holds at each step below, because the forms are not all equal. In the chart $a$, all $\lambda$ are $0$, because no $\ell_u$ contains $a$, so the new field is logarithmic quadratic with the forms $\ell_a$ and $\ell_v - \ell_a$, again without $a$. By induction, after $n$ steps in the chart $a$ the field is $Q^{(n)}$ with the forms $\ell^{(n)}_a = 2b - c$ and $\ell^{(n)}_v = \ell_v - n\ell_a$ for $v = b, c, d$:
$$\ell^{(n)}_b = -(1 + 2n)b + (1 + n)c, \qquad \ell^{(n)}_c = -2nb + (n - 1)c + d, \qquad \ell^{(n)}_d = -2nb + nc - d.$$
By (H) the next chart is $b$, $c$ or $d$, with residues $0$. In the chart $b$: $\lambda_c = m_{cb} - m_{bb} = -2n + (1 + 2n) = 1$. In the chart $c$: $\lambda_d = m_{dc} - m_{cc} = n - (n - 1) = 1$. In the chart $d$: $\lambda_x = m_{dd} = -1$. In each case some $\lambda \ne 0$, so the field is multiplicative by Lemma 5.2.26. The number $n$ is finite: in the chart $a$ with residues $0$, the coordinate $a$ stays, and the values of the other three coordinates go down by $\nu(a) > 0$ at each step. They stay positive, and $\Gamma \subseteq \mathbb{R}$ is archimedean, so the chart $a$ occurs only finitely many times in a row.

4. By the proof of Proposition 5.2.25, $R_2$ has the coordinates $(a, b, c, d) = (y_2, x_2, w_3, w_4)$, with $M_2 = z_2$, so the field is $F_2$, and $\nu(a) = 2\alpha - \beta$, $\nu(b) = \beta - \alpha$, $\nu(c) = \alpha$, $\nu(d) = 2\alpha$. So $\nu(c) < \nu(d)$, and part 2 gives $Q$ with $\nu(d') = \alpha$. The values $\nu(a)$ and $\nu(b)$ are rationally independent and smaller than $\alpha$. Along the chart $a$, the values of $b$, $c$, $d'$ go down by $\nu(a)$ at each step, and $\nu(b) < \nu(c) = \nu(d')$ is kept. By independence, $\nu(b) - j\nu(a) \ne \nu(a)$ for all $j$. So the first chart other than $a$ is $b$, and at each step the minimum is attained only once. The tie between $c$ and $d'$ does no harm, because neither is the minimum before $b$. So (H) holds and part 3 applies. $\square$

**Remark 5.2.28 (ties with a nonzero residue).** Hypothesis (H) can fail when the exit from the chart $a$ is a tie with a nonzero residue. Let the tangent direction there be $\tau = e_a + \sum_{v \ne a} r_ve_v$. The blowup is dicritical, and after the division by $x$ the $\partial_{u'_v}$-coefficient takes the value $r_v\big(\ell^{(n)}_v(\tau) - \ell^{(n)}_a(\tau)\big)$ at the new point, by the formula of Lemma 5.2.26 with $u'_v = y_v + r_v$. If one of these values is not $0$, the new field is smooth. For example, for $\tau = e_a + re_b$ with $r \ne 0$ the value is $r\big(-(1 + 2n)r - 2r\big) = -(3 + 2n)r^2$, so the new field is smooth unless $2n + 3 \equiv 0 \bmod p$.

Status: proved here, for the case stated. The other ties, where all these values vanish, are open.

Computed checks of Proposition 5.2.27, by the scripts `exE.py`, `exF.py` and `exH.py`, for $p = 5$:

- Along `nuB2` and `nuP`: $\iota$ goes $(1, \infty) \to (2, \infty) \to (1, 0)$ at $R_4$, in the chart $b$ with $n = 0$, with the eigenvalues $(\lambda_a, \lambda_b, \lambda_c, \lambda_d) = (3, -1, 1, 1)$, as part 3 predicts.
- Along `nuC2`: at $R_2$ the field is $F_2$ with $\nu(a, b, c, d) = (2 - \sqrt 2, \sqrt 2 - 1, 9/5 - \sqrt 2, 4/5)$. The surface blowup gives $Q$ with $\nu(d') = \sqrt 2 - 1 = \nu(b)$, the next chart is $c$ with $n = 0$ and residues $0$, and $R_4$ is multiplicative with the eigenvalues $(0, 2, -1, 1)$; $R_5$ is smooth. Along the same arc, point blowups alone ran 30 steps with $e = 2$ from $R_3$ on and did not end.
- Along `nuA2`: $\nu(c) = 1 < \nu(d) = 2$ at $R_2$, then $Q$ with $\nu(a) = 1/5$ minimal. The chart is $a$ with residues $0$ for three steps, and the fields agree with $Q^{(1)}, Q^{(2)}, Q^{(3)}$ term by term. At the next step $a$ and $b$ have equal values with the residue $2$, so (H) fails. Remark 5.2.28 with $n = 3$ and $p = 5$ gives $2n + 3 = 9 \not\equiv 0$, so the field is smooth, and the script finds $R_7$ smooth.

### Worked examples

**Example 5.2.29 (the cusp field on a defect arc).** Let $p \ge 5$ and $D = 2z_2\partial_1 + 3z_1^2\partial_2$, the field of Example 5.2.21. Its matrix $A$ has the only nonzero entry $A_{12} = 2$, so $A\tau = (2\tau_2, 0, 0, 0)$. Take the arc valuation $\nu(f) = \operatorname{ord}_t f(t, \varphi(t), \varphi_3(t), \varphi_4(t))$, where $\varphi = t + \cdots$ is transcendental over $k(t)$ and $\varphi_3, \varphi_4$ have order $2$ and are general. Then $\Gamma = \mathbb{Z}$. The tangent direction is $\tau = (1, 1, 0, 0)$, and $A\tau = (2, 0, 0, 0) \ne 0$. By Theorem 5.2.17, part 3, one point blowup makes $D$ smooth. The reason is that the tangent direction is not a zero of the linear field. The invariant $\iota$ does not drop on the way; the field becomes smooth at once.

Along `nuA2` instead, the tangent direction is $e_1$ at the first steps, $Ae_1 = 0$, and Theorem 5.2.17 gives nothing; Example 5.2.21 shows what happens.

Status: proved here, from Theorem 5.2.17.

**Example 5.2.30 (the test valuations).** All valuations of the computations are arc valuations $\nu(f) = \operatorname{ord}_t f(\varphi_1(t), \dots, \varphi_4(t))$ with $\varphi_1 = t$ and $\varphi_j$ generalized power series with exponents in $\mathbb{Q} + \mathbb{Q}\sqrt 2$ and coefficients in $\mathbb{F}_p$. Here $c_{j,n}$, $c_n$, $c'_n$ are fixed nonzero coefficients.

| name | arc ($z_1 = t$ in all) | $\nu(z)$ for $p = 5$ | intended part |
|---|---|---|---|
| `nuA2` | $z_j = \sum_{n=1}^{K} c_{j,n} t^{(j-1) + n - p^{-n}}$ for $j = 2, 3, 4$ | $(1, 9/5, 14/5, 19/5)$ | $\mathrm{N}(1, 3)$ |
| `nuB` | $z_2 = t^{\sqrt 2}$, $z_3 = \sum_n c_n t^{2 - (\sqrt 2 - 1)^n}$, $z_4 = \sum_n c'_n t^{3 - (\sqrt 2 - 1)^n}$ | $(1, \sqrt 2, 3 - \sqrt 2, 4 - \sqrt 2)$ | $\mathrm{Z}(2, 2)$ |
| `nuB2` | $z_2 = t^{\sqrt 2}$, $z_3 = \sum_n c_n t^{1 + n\sqrt 2}$, $z_4 = \sum_n c'_n t^{n + 1 + \sqrt 2}$ | $(1, \sqrt 2, 1 + \sqrt 2, 2 + \sqrt 2)$ | complete part |
| `nuC2` | $z_2 = t^{\sqrt 2}$, $z_3 = \sum_n c_n t^{n + 1 - p^{-n}}$, $z_4 = \sum_n c'_n t^{n + \sqrt 2 - p^{-n}}$ | $(1, \sqrt 2, 9/5, 4/5 + \sqrt 2)$ | $\mathrm{N}(2, 2)$ |
| `nuP` | $z_2 = t^{\sqrt 2}$, $z_3 = t^{1 + \sqrt 2}(c_3 + \sum_n c_n t^{1 - p^{-n}})$, $z_4 = t^{2 + \sqrt 2}(c_4 + \sum_n c'_n t^{1 - p^{-n}})$ | $(1, \sqrt 2, 1 + \sqrt 2, 2 + \sqrt 2)$ | $\mathrm{N}(2, 2)$ |

Two cautions. First, with periodic coefficients such an arc can be algebraic over the field generated by the other arcs, and then $f \mapsto f(\varphi)$ has a kernel. Every computation uses only finitely many terms of each $\varphi_j$, and the scripts stop when a value is not determined by the known terms. So every computed row holds for every arc that agrees with the given one up to the stated precision. Among these arcs there are arcs with $\varphi_1, \dots, \varphi_4$ algebraically independent (change the coefficients beyond the precision: there are uncountably many choices and, for $k = \overline{\mathbb{F}}_p$, only countably many algebraic relations; for a general $k$ one starts from such an arc over $\overline{\mathbb{F}}_p$ and extends the scalars, a step that we did not write out), and for them $\nu$ is a valuation of $k(z_1, \dots, z_4)$ of rank one with residue field $k$. Second, the column "intended part" is not proved. For `nuB2`, the partial sums of $z_3$ and $z_4$ lie in $k[z_1, z_2]$ and converge, so `nuB2` is in the complete part. For the others we did not prove that $\Gamma$ is the whole intended group or that the pair is not in the complete case. Theorems A and B and Propositions C and D depend only on finitely many values and residues, so they hold for every valuation with these data, whatever its part.

Status: the definitions are exact. The part of `nuB2` is proved here. The other parts are open.

**Example 5.2.31 (a nilpotent field on a defect arc with $\Gamma = \mathbb{Z}$).** Let $p = 5$, $D = J_4$, and let $\nu$ be an arc valuation with $\nu(z) = (1, 2, 2, 2)$ and general coefficients. The step $\ker J_4 \subseteq M$ has defect: $z_4 \in \ker J_4$ gives $2 \in \Gamma_{M'}$, and $5\mathbb{Z} \subseteq \Gamma_{M'}$, so $\Gamma_{M'} = \mathbb{Z} = \Gamma$.

| ring | $\iota$ | Jordan type | $\nu(z)$ | $\delta = \nu(D_R(\mathfrak{m})) - \nu(\mathfrak{m})$ | next blowup |
|---|---|---|---|---|---|
| $R_0$ | $(1, \infty)$ | $(4)$ | $(1, 2, 2, 2)$ | $1$ | chart $z_1$, residues $0, 0, 0$, $a = 0$ |
| $R_1$ | $(1, \infty)$ | $(3, 1)$ | $(1, 1, 1, 1)$ | $0$ | chart $z_1$, residues $3, 3, 2$, $a = 0$ |
| $R_2$ | $(0, 0)$, smooth | | | | |

This agrees with Theorem 5.2.17. At $R_0$, $\tau = e_1$ and $Ae_1 = 0$, so $R_1$ is singular. At $R_1$, $\tau = (1, 3, 3, 2)$ in the coordinates $(x, y_2, y_3, y_4)$, and the linear part $\bar y_2 \mapsto \bar y_3 \mapsto \bar y_4$ gives $A\tau = (0, 3, 2, 0) \ne 0$, so $R_2$ is smooth. What decides smoothness is whether the tangent direction is a zero of the linear field, a condition on the residues of $\nu$ at one step. The defect of the step plays no role in it.

Status: the defect is proved here. The table is computed by `exC.py` (row E5b), with the arc truncated at the precision of the script; the prediction from Theorem 5.2.17 is proved.

**Remark 5.2.32 (replacement invariants).** By Proposition 5.2.25, there is an infinite quadratic sequence on which no ring is smooth or multiplicative. So no invariant with values in a well ordered set can drop at every point blowup along $\nu$. A working invariant must come with a rule for the center, as in Proposition 5.2.27, or it must be allowed to stay constant for a number of steps that is bounded in terms of $\nu$, as the archimedean count in the proof of Proposition 5.2.27, part 3. We tested these candidates.

1. A third entry from the Jordan type, ordered by dominance, is not monotone. Along `nuA2` the type goes from $(2, 1, 1)$ to $(2, 2)$, and so does Example 5.2.24, case 2, while $(e, \gamma)$ does not go down. Along Proposition 5.2.25 all three entries are constant forever.
2. The gap $\delta(R) = \nu(D_R(\mathfrak{m})) - \nu(\mathfrak{m})$ decides the next point blowup ($\delta = 0$ if and only if it is smooth, by Theorem 5.2.17, part 3), but it is not monotone. Computed: the script `deltatest.py` ran 400 random fields with $e = 1$ and nilpotent linear part (a strictly triangular random linear part plus random quadratic terms) along random arcs with values in $\mathbb{Q} + \mathbb{Q}\sqrt 2$, for $p = 5$. Among 433 point blowups from a nilpotent ring to a singular ring, $\delta$ went up in 2 (for example from $17/6 - \sqrt 2/3$ to $2\sqrt 2$). The random fields were not checked to be $p$-closed; the definition of $\delta$ and Theorem 5.2.17, part 3, do not use this property, but the test is only a test of the gap. We did not check the two cases by hand.
3. The $\nu$-weighted Newton height, the minimum of the values of the Laurent monomials in the coefficients of $D$ in the logarithmic basis $z_j\partial_j$, does not change under a point blowup with residues $0$ and $a = 0$: the substitution $z_j = xy_j$ maps Laurent monomials to Laurent monomials of the same value, and it changes the logarithmic basis by an invertible integer matrix. The characteristic polygon has the same problem. Along Proposition 5.2.25 nothing moves.
4. Let $\kappa(D) = \inf\{\nu(D(f)) - \nu(f) : f \in M^\times\}$, a measure of the defect of the step. Then $\kappa(gD) = \kappa(D) + \nu(g)$, so $\kappa(D_{R'}) = \kappa(D_R) - a\,\nu(x)$, and $\kappa$ is constant along every blowup with $a = 0$. It does not see Theorem 5.2.17 or the surface blowup of Proposition 5.2.27.

Status: parts 1, 3 and 4 are proved here, elementary. Part 2 is computed, with the precision caveat of Example 5.2.30.

### Exercises

1. Show that the Hamiltonian field $D = h_{z_2}\partial_1 - h_{z_1}\partial_2$ of a polynomial $h \in k[z_1, z_2]$ is $p$-closed. Hint: it kills $h$, $z_3$ and $z_4$; use the first construction after Lemma 5.2.2.
2. Let $p = 5$ and $D_R = J_4$. Compute $\gamma(R, D)$ by hand. Hint: $c_{D_R} = 0$ already, so $\gamma = \infty$; explain why this agrees with Example 5.2.8.
3. Let $D_R = z_2\partial_1$ on $k[z_1, z_2]_{(z)}$. Show that $D_R$ is not saturated and that its saturation is smooth. (The plan used this field as an example of a nilpotent linear part; it is not one.)
4. Prove Lemma 5.2.15, part 3, in the converse direction: if $Z \subseteq \operatorname{Sing}(D_R)$ and the normal linear part is $h\,\mathrm{Id}$, then $a \ge 1$.
5. Let $D_R = z_2\partial_1 + z_4\partial_3$ (Jordan type $(2, 2)$), $p \ge 3$. Find all tangent directions $\tau$ for which the point blowup along $\nu$ is smooth. Show that for $\nu(z_1) < \nu(z_3) < \nu(z_2), \nu(z_4)$ the blowup is singular, and compute the Jordan type of $D_{R'}$.
6. In Proposition 5.2.25, compute the rings $R_3$ and $R_4$ for $\alpha = 1$, $\beta = \sqrt 2$, and write the field $J_4$ in their coordinates. Check Step 3 directly.
7. In the proof of Proposition 5.2.27, part 3, show that the forms of $Q^{(n)}$ are never all equal, so Lemma 5.2.26 applies at each step.
8. Show that in Example 5.2.24 the blowup of $V(z_1, z_2, z_4)$ is not dicritical, and decide when it is smooth.
9. Let $G$ be a logarithmic quadratic field as in Lemma 5.2.26 with $m_{uv} = 0$ for all $u$ and one fixed $v$. Show that every point blowup in the chart $v$ with residues $0$ gives a logarithmic quadratic field with the same property. This is the reason why the chart $a$ can repeat in Proposition 5.2.27.

### Open cases

Each item is open, except item 4, which Example 5.3.17 answers. Section 5.3 answers parts of items 1 to 3. The plan files them as research issues of milestone G5.

1. The Jordan chain centre lemma at $m = 4$. For a nilpotent $D_R$ with $e = 1$, is there a finite sequence of blowups along $\nu$, made of point blowups and blowups of invariant surfaces $V(c, d)$ spanned by a Jordan chain $c \mapsto d$ of $L$ with $\nu(c) < \nu(d)$, after which $D$ is logarithmic in a coordinate system, up to translations by residues? Theorem 5.3.7 gives a positive answer for flag adapted fields.
2. The logarithmic half. Do logarithmic fields satisfy Conjecture 5.2.11 along $\nu$? This is a toric problem plus the residue ties. Lemma 5.2.26 is its first step, and Remark 5.2.28 treats some ties. The ties are where the nature of $\nu$ in the open parts enters: four values in a group of rational rank at most $2$ must tie. Lemma 5.3.9 and Corollary 5.3.10 answer it for nondegenerate logarithmic fields.
3. The other starting points. The Jordan types $(3, 1)$, $(2, 2)$ and $(2, 1, 1)$, and nonlinear nilpotent fields. For $(2, 1, 1)$, Example 5.2.24 shows that the side of approach matters. For $J_4$, the branches of the first two steps that Proposition 5.2.27 does not treat (the chart $x$, or a nonzero residue, at $R_1$) are also open. Theorem 5.3.12 ends the linear fields of all types along every valuation with residue field $k$, by a sequence of Jordan chain centres that starts at $R_0$.
4. Dicritical blowups of nilpotent fields with $e = 1$. Can such a blowup give a multiplicative field directly? It can after $e$ has gone up to $2$ (Example 5.2.21 and Proposition 5.2.27). Example 5.3.17 answers the question: yes, in one step.
5. The pure quadratic sequence of $J_4$ along `nuC2`. Computed: it ran 30 steps, with $e = 2$ and a dicritical blowup at each step from $R_3$ on, and $\delta$ went down slowly from about $0.386$ to about $0.167$. Whether it ends is open. Proposition 5.2.27 ends the process in 3 steps.

### What this section does not prove

- It does not prove Conjecture 5.2.11, at $m = 4$ or for any class of valuations, except for $D = J_4$ and the valuations of Proposition 5.2.25 (Proposition 5.2.27, part 4).
- It does not prove that G5.2 implies G5.1. That implication needs the regularity of the quotient at a smooth point and the toric form of the quotient at a multiplicative point, which this handbook does not prove in the form needed.
- It does not prove the cell membership of the test valuations other than `nuB2`.
- It does not prove the identity $(gD)^{p-1}(g) = -g\,D^{p-1}(g^{p-1})$ for general $p$.
- It gives no Lean proof.

### Status

- Definitions 5.2.1, 5.2.4, 5.2.6, 5.2.9 and 5.2.13 are definitions. Definition 5.2.9 is new here.
- Lemma 5.2.2 is cited (Jacobson). Lemma 5.2.3 is cited [Pos23, Section 2.3] and checked by computer for $p \le 7$.
- Lemmas 5.2.5, 5.2.7, 5.2.10, 5.2.14, 5.2.15, 5.2.16 and 5.2.26 are proved here, elementary.
- Example 5.2.8 is proved here by hand; the full polynomial is computed.
- Conjecture 5.2.11 is open. It is target G5.2 at $m = 4$.
- Theorem 5.2.17 (Theorem A), Corollary 5.2.18 and Theorem 5.2.22 (Theorem B) are proved here. They are results of this project with no outside reading.
- Proposition 5.2.25 (Proposition C) is proved here. Proposition 5.2.27 (Proposition D) is proved here, part 3 under the hypothesis (H). Corollary 5.3.13 proves part 3 with no hypothesis (H) when $\nu$ has rank one, with a smooth or multiplicative ring at a tie. Remark 5.2.28 is proved here for the case stated.
- Examples 5.2.19, 5.2.20, 5.2.24 and 5.2.29 are proved here by hand, except one value of $\gamma$ in Example 5.2.24, which is computed. Examples 5.2.21 and 5.2.23 are computed, with the fields checkable by hand. Example 5.2.31 is computed, with a proved explanation. Example 5.2.30 gives the test valuations; their parts are open except for `nuB2`.
- Remark 5.2.32 is proved here, except part 2, which is computed.

### Notes and references

- N. Jacobson, Galois theory of purely inseparable fields of exponent one, Amer. J. Math. 66 (1944). Used: Lemma 5.2.2. We did not check the exact statement number.
- G. Hochschild, Simple algebras with purely inseparable splitting fields of exponent 1, Trans. Amer. Math. Soc. 79 (1955). Used: Lemma 5.2.3, through [Pos23, Section 2.3].
- [Pos23] B. Posva, Singularities of quotients by 1-foliations, arXiv:2311.16694. Used: Hochschild's formula in Lemma 5.2.3.
- [Pos24] Q. Posva, arXiv:2405.05735. At the scheme level it resolves 1-foliations on surfaces, and 1-foliations of corank one on threefolds, up to multiplicative singularities; for vector fields on threefolds it works on tame Deligne-Mumford stacks with weighted blowups (Theorem 3.6.1 of this volume). The plan asks whether that method runs along one valuation; this section does not answer that question. Its local invariant is not used here.
- [Eke87] T. Ekedahl, Foliations and inseparable morphisms, in Algebraic Geometry, Bowdoin 1985, Proc. Sympos. Pure Math. 46, Part 2, Amer. Math. Soc. (1987). Used: the language of $p$-closed foliations and the Jacobson correspondence in Lemma 5.2.2.
- [Mat] H. Matsumura, Commutative Ring Theory (1986). Used: Theorems 14.4 and 20.3 in the Setting.
- In characteristic $0$ the analogue of Conjecture 5.2.11 is the reduction of singularities of vector fields along a valuation, known in dimensions 2 and 3 and open in dimension 4 and more. In characteristic $p$ the condition $D^p = cD$ makes every singular point with $c(0) \ne 0$ a final form (Lemma 5.2.7), so the hard case is the nilpotent one treated here.
- The computer data are in Section 14.1 of this volume, with the scripts of experiment X3 in tamnd/singularity-lean, folder `docs/experiments/x3-nilpotent-foliations/`. The scripts are pure Python 3 and run in seconds to minutes on a laptop.
