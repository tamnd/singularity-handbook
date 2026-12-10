---
title: Defect
nodes: [SG00000010]
sources: [Kuh-book, Kuh16, Kuh10b, KR23, CKR25, Kuh10, Kuh00]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Defect

The defect measures how far a finite extension of a henselian field is from the equality $n = ef$. It is 1 in residue characteristic 0. In residue characteristic $p$ it can be a power of $p$, and then the value group and the residue field do not see the whole extension. In this section we define the defect, we prove a criterion that detects it, and we compute the standard example.

### Definition

**Definition 3.2.1 (defect).** Let $(K, v)$ be a henselian valued field, let $L/K$ be a finite extension of degree $n$, and let $w$ be the extension of $v$ to $L$, with ramification index $e$ and residue degree $f$. The *defect* of $L/K$ is
$$d(L/K) = \frac{n}{ef}.$$
The extension is *defectless* if $d(L/K) = 1$, and it is *immediate* if $e = f = 1$.

Node: SG00000010 · Lean: `Singularity.Valuation.defect`, `Singularity.Valuation.ramificationIndex` and `Singularity.Valuation.residueDegree` (for subfields $K \le L$ of a valued field, with $d$ a rational number), `Singularity.Valuation.ramificationIndex_mul_residueDegree_le` ($ef \le n$), `Singularity.Valuation.ramificationIndex_mul_residueDegree_mul_defect` ($n = efd$), `Singularity.Valuation.one_le_defect`, `Singularity.Valuation.defect_eq_one_iff` and `Singularity.Valuation.defect_mul_defect` (the tower law). The Lean definition uses the restriction of one valuation, so it does not need a henselian $K$. That $d$ is a power of $p$ (Theorem 3.1.4 and Corollary 3.2.2) is in Lean for a henselian $K$, in the form $n = p^\nu ef$, see there.

**Corollary 3.2.2.** In Definition 3.2.1, $d(L/K)$ is a power of the characteristic exponent $p$ of $Kv$. In particular $d(L/K) = 1$ if $\operatorname{char} Kv = 0$, or if $n$ is prime to $p$.

Lean: `Singularity.ramificationIndex_mul_inertiaDegree_eq_finrank_of_not_dvd` (the second statement, $ef = n$ if $p = 1$ or $p \nmid n$, for each henselian valued field, from Theorem 3.1.4, `Singularity.finrank_eq_pow_mul_ramificationIndex_mul_inertiaDegree`, which gives the first in the form $n = p^\nu ef$), `Singularity.div_eq_pow_of_eq_pow_mul`, `Singularity.mul_eq_of_eq_pow_mul` (with the conclusion of Theorem 3.1.4 as a hypothesis).

*Proof.* By Theorem 3.1.4, $d(L/K) = p^\nu$. If $p = 1$ this is 1. If $p$ is prime and $p \nmid n$, then $p^\nu \mid n$ forces $\nu = 0$. $\square$

If $L/K$ is immediate and $n$ is prime to $p$, then Proposition 3.1.6 gives $L = K$ directly, without the theorem of Ostrowski.

For a valued field $(K, v)$ that is not henselian, one defines the defect of an extension of $v$ to $L$ through the henselization of $K$ [Kuh-book]. We need only the henselian case. A valued field is *defectless* if each of its finite extensions satisfies $\sum_i e_if_i = n$, with the sum over all extensions of $v$. By Corollary 3.2.2, each henselian field with residue characteristic 0 is defectless.

### A criterion

The next proposition shows what an extension without defect looks like. Each element has a best approximation in $K$.

**Proposition 3.2.3.** Let $(L/K, w)$ be a finite extension of valued fields of degree $n$ with $ef = n$. Then for each $z \in L \setminus K$ the set $w(z - K) = \{w(z - a) : a \in K\}$ has a largest element.

Lean: `Singularity.exists_forall_valuation_sub_le_of_card_mul_finrank_eq` (the families $x_i$ and $y_j$ are chosen from $e$ and $f$), `Singularity.exists_forall_valuation_sub_le` (the families are hypotheses), `Singularity.card_quotient_mul_finrank_residueField_lt_finrank_of_forall_exists` (the remark after the proof: no best approximation gives $ef < n$)

*Proof.* Choose $x_1 = 1, x_2, \dots, x_e \in L^\times$ whose values represent the cosets of $\Gamma_v$ in $\Gamma_w$. Choose $y_1 = 1, y_2, \dots, y_f \in \mathcal{O}_w$ whose residues form a basis of $Lw/Kv$. By Lemma 2.1.2 the $n = ef$ elements $x_iy_j$ are linearly independent, so they form a basis of $L/K$. Write $z = \sum_{i,j} c_{ij}x_iy_j$ with $c_{ij} \in K$. Since $z \notin K$, some $c_{ij}$ with $(i, j) \ne (1, 1)$ is not 0. Let $M = \min_{(i,j) \ne (1,1)}(v(c_{ij}) + w(x_i))$, which is finite. For $a \in K$, Lemma 2.1.2 gives
$$w(z - a) = \min\big(v(c_{11} - a), M\big) \le M,$$
with equality for $a = c_{11}$. So $M$ is the largest element of $w(z - K)$. $\square$

So if some $z \in L \setminus K$ has no best approximation in $K$, then $ef < n$. For a henselian $K$, this means that $L/K$ has defect.

### The Artin-Schreier example

Let $p$ be a prime, let $K_0 = \mathbb{F}_p((t))$ and let $v = \operatorname{ord}_t$. Fix an algebraic closure of $K_0$. For $m \ge 0$ let $t^{1/p^m}$ be the root of $X^{p^m} - t$ in it, which is unique because the characteristic is $p$. Let $K_m = \mathbb{F}_p((t^{1/p^m}))$. It is a field of Laurent series in $u = t^{1/p^m}$, and $v(x) = \operatorname{ord}_u(x)/p^m$ extends $v$ to $K_m$. Its value group is $\frac{1}{p^m}\mathbb{Z}$ and its residue field is $\mathbb{F}_p$. Let $K = \bigcup_m K_m$. The coefficients are in $\mathbb{F}_p$, so the $p$-th root of $\sum a_iu^i \in K_m$ is $\sum a_iu^{i/p} \in K_{m+1}$. Thus $K$ is perfect, and it is the perfect hull of $K_0$. Its value group is $\mathbb{Z}[1/p]$ and its residue field is $\mathbb{F}_p$.

Let $\vartheta$ be a root of $X^p - X - t^{-1}$, and let $L = K(\vartheta)$. For $m \ge 0$ let
$$s_m = \sum_{i=1}^m t^{-1/p^i} \in K_m, \qquad \eta_m = \vartheta - s_m.$$
Then $s_m^p = t^{-1} + s_{m-1}$ for $m \ge 1$, so we have the *Artin-Schreier relation*
$$\eta_m^p - \eta_m = t^{-1/p^m}.$$

**Lemma 3.2.4.** Let $m \ge 0$ and let $w$ be an extension of $v$ from $K_m$ to $K_m(\vartheta)$. Then $w(\eta_m) = -1/p^{m+1}$. The extension $K_m(\vartheta)/K_m$ has degree $p$, with $e = p$ and $f = 1$, and the value group of $w$ is $\frac{1}{p^{m+1}}\mathbb{Z}$.

Lean: `Singularity.valuation_pow_eq_of_one_lt_valuation_pow_sub_self` (the claim on the value of $\eta_m$, in multiplicative notation)

*Proof.* The right side of the Artin-Schreier relation has value $-1/p^m < 0$. If $w(\eta_m) \ge 0$, the left side has value $\ge 0$. So $w(\eta_m) < 0$, and then $w(\eta_m^p) = pw(\eta_m) < w(\eta_m)$. By Lemma 1.1.3 the left side has value $pw(\eta_m)$, so $w(\eta_m) = -1/p^{m+1}$. The value group of $w$ contains $\frac{1}{p^m}\mathbb{Z}$ and $1/p^{m+1}$, so it contains $\frac{1}{p^{m+1}}\mathbb{Z}$, and $e \ge p$. Since $\vartheta$ is a root of a polynomial of degree $p$, Corollary 2.1.3 gives $ef \le [K_m(\vartheta) : K_m] \le p$. So $e = p$, $f = 1$, the degree is $p$, and the value group is $\frac{1}{p^{m+1}}\mathbb{Z}$. $\square$

**Proposition 3.2.5.** The extension $L/K$ has degree $p$. Let $w$ be an extension of $v$ to $L$. Then $\Gamma_w = \mathbb{Z}[1/p]$ and $Lw = \mathbb{F}_p$, so $L/K$ is immediate. The set $w(\vartheta - K)$ has no largest element. Since $K$ is henselian, $d(L/K) = p$.

Lean: `Singularity.artinSchreierPoly_irreducible_or_splits`, `Singularity.artinSchreierPoly_roots_toFinset` (the facts on the Artin-Schreier polynomial that the proof uses)

*Proof.* If $\vartheta \in K$, then $\vartheta \in K_m$ for some $m$, and $K_m(\vartheta) = K_m$, which contradicts Lemma 3.2.4. So $\vartheta \notin K$. The roots of $X^p - X - t^{-1}$ are $\vartheta + i$ with $i \in \mathbb{F}_p$, because $(\vartheta + i)^p - (\vartheta + i) = \vartheta^p - \vartheta$. Let $G \in K[X]$ be a monic factor of degree $j$ with $0 < j < p$. Then $G = \prod_{i \in S}(X - \vartheta - i)$ for a set $S$ of $j$ elements of $\mathbb{F}_p$. Its coefficient of $X^{j-1}$ is $-(j\vartheta + \sum_{i \in S} i)$. This is in $K$, and $j$ is invertible in $\mathbb{F}_p$, so $\vartheta \in K$, which is false. Thus $X^p - X - t^{-1}$ is irreducible over $K$, and $[L : K] = p$.

Each element of $L$ is a polynomial in $\vartheta$ with finitely many coefficients in $K$, so it lies in $K_m(\vartheta)$ for some $m$. By Lemma 3.2.4 its value is in $\frac{1}{p^{m+1}}\mathbb{Z} \subseteq \mathbb{Z}[1/p]$, and its residue, if defined, is in $\mathbb{F}_p$. So $\Gamma_w = \mathbb{Z}[1/p] = \Gamma_v$ and $Lw = \mathbb{F}_p = Kv$.

Let $a \in K$, and choose $m$ with $a \in K_m$. Then $\vartheta - a = \eta_m + (s_m - a)$. Here $w(\eta_m) = -1/p^{m+1}$ is not in $\frac{1}{p^m}\mathbb{Z}$, while $v(s_m - a)$ is in $\frac{1}{p^m}\mathbb{Z} \cup \{\infty\}$. So the two values differ, and by Lemma 1.1.3,
$$w(\vartheta - a) = \min\big(-1/p^{m+1}, v(s_m - a)\big) \le -1/p^{m+1} < -1/p^{m+2} = w(\vartheta - s_{m+1}).$$
So no element of $w(\vartheta - K)$ is the largest.

The field $K_0$ is complete for a discrete valuation of rank 1, so it is henselian (Section 3.1). The field $K$ is algebraic over $K_0$, so it is henselian. Thus $w$ is the only extension of $v$ to $L$, and $d(L/K) = p/(1 \cdot 1) = p$. $\square$

The proof of the first three claims does not use that $K$ is henselian. Only the value of the defect uses it, through the uniqueness of $w$. The one fact that we cite is that the complete field $K_0$ is henselian [Kuh-book]. Proposition 3.2.3 and the third claim show again that $ef < p$, without a computation of $e$ and $f$.

**Example 3.2.6 (three Artin-Schreier extensions).** Let $K_0 = \mathbb{F}_p((t))$ with $v = \operatorname{ord}_t$, and let $K$ be its perfect hull, as above. Both fields are henselian. We compare three extensions of degree $p$ given by Artin-Schreier polynomials $X^p - X - a$. Over any field $F$ of characteristic $p$, such a polynomial is irreducible if it has no root in $F$: the argument of the first paragraph of the proof of Proposition 3.2.5 uses only that its roots are $\vartheta + i$ with $i \in \mathbb{F}_p$.

1. $X^p - X - t^{-1}$ over $K_0$. By Lemma 3.2.4 with $m = 0$, the extension has $e = p$ and $f = 1$, so $d = 1$. The element $\vartheta$ has the best approximation $0$ in $K_0$, with $w(\vartheta) = -1/p$, as Proposition 3.2.3 predicts.
2. $X^p - X - 1$ over $K_0$. Let $\vartheta$ be a root and $w$ an extension of $v$. If $w(\vartheta) < 0$, then $w(\vartheta^p - \vartheta) = pw(\vartheta) < 0 = v(1)$. If $w(\vartheta) > 0$, then $w(\vartheta^p - \vartheta) > 0$. Both are false, so $w(\vartheta) = 0$, and the residue $\bar{\vartheta}$ is a root of $X^p - X - 1$ over $\mathbb{F}_p$. This polynomial has no root in $\mathbb{F}_p$, since $a^p - a = 0$ for $a \in \mathbb{F}_p$. So $\bar{\vartheta} \notin \mathbb{F}_p$, and $\vartheta \notin K_0$, since the residue field of $K_0$ is $\mathbb{F}_p$. Thus the polynomial is irreducible over $K_0$, and over $\mathbb{F}_p$. The residue field of $w$ contains $\mathbb{F}_p(\bar{\vartheta})$, of degree $p$. So $f = p$, $e = 1$ and $d = 1$. The extension is unramified.
3. $X^p - X - t^{-1}$ over $K$. By Proposition 3.2.5, $e = f = 1$ and $d = p$.

Lean: `Singularity.artinSchreierPoly_irreducible`, `Singularity.valuation_eq_one_of_valuation_pow_sub_self_eq_one` (the polynomial and the values, not the defect)

So the same polynomial gives a defectless extension of $K_0$ and a defect extension of $K$. Over $K$ the element $t^{-1}$ has all $p$-power roots, and the substitutions $\vartheta \mapsto \vartheta - s_m$ move the ramification of case 1 to smaller and smaller values, until no ramification is left.

The sequence $s_m$ approximates $\vartheta$ better and better. The values $w(\vartheta - s_m) = -1/p^{m+1}$ increase to 0, but they never reach a maximum in $K$. A change of coordinates $\vartheta \mapsto \vartheta - a$ with $a \in K$ can never make the value of $\vartheta$ as large as possible. In residue characteristic 0 this cannot happen in a henselian field, by Corollary 3.2.2 and Proposition 3.2.3. In characteristic $p$, local uniformization must deal with such extensions, and Chapter 4 explains how. Volume 9, Section 2.2, uses the same example. Kuhlmann studies defect extensions in [Kuh16] and [Kuh-book]. Kuhlmann divided the Artin-Schreier defect extensions into dependent and independent ones [Kuh10b]. Kuhlmann and Rzepka extend this division to the Galois defect extensions of degree $p$ in mixed characteristic, and they relate it to deeply ramified fields [KR23]. Also Cutkosky, Kuhlmann and Rzepka characterize the independent ones by their module of Kähler differentials [CKR25].

### Two more defect extensions

The next two examples give defect extensions of degree $p$ with every computation. The first one is the original form of the example of Ostrowski. Its polynomial is not an Artin-Schreier polynomial, so the proof of irreducibility is different. The second one shows that the defect of Proposition 3.2.5 does not go away when we complete $K$.

**Example 3.2.7 (the polynomial of Ostrowski).** Keep $K_0 = \mathbb{F}_p((t))$, $v = \operatorname{ord}_t$, the fields $K_m = \mathbb{F}_p((t^{1/p^m}))$ and the perfect hull $K = \bigcup_m K_m$ as above. For $\lambda \in \frac{1}{p^m}\mathbb{Z}$ we write $t^\lambda = (t^{1/p^m})^{p^m\lambda} \in K_m$. Let $\xi$ be a root of
$$P = X^p - tX - 1,$$
and let $L' = K(\xi)$. We show that $[L' : K] = p$, $e = f = 1$ and $d(L'/K) = p$.

*The approximations.* For $i \ge 0$ put $\lambda_i = 1/p + 1/p^2 + \dots + 1/p^i$. So $\lambda_0 = 0$, $p\lambda_i = 1 + \lambda_{i-1}$ for $i \ge 1$, and $\lambda_i = (1 - p^{-i})/(p - 1) < 1/(p - 1)$. For $m \ge 0$ put
$$c_m = \sum_{i=0}^m t^{\lambda_i} \in K_m, \qquad \zeta_m = \xi - c_m.$$
So $c_0 = 1$. For $m \ge 1$ the Frobenius map is additive, so $c_m^p = \sum_{i=0}^m t^{p\lambda_i} = 1 + \sum_{i=1}^m t^{1 + \lambda_{i-1}} = 1 + tc_{m-1}$. With $\xi^p - t\xi - 1 = 0$ this gives $\zeta_m^p - t\zeta_m = 1 - c_m^p + tc_m = t(c_m - c_{m-1}) = t^{1 + \lambda_m}$. For $m = 0$ we have $\zeta_0^p - t\zeta_0 = \xi^p - 1 - t\xi + t = t$. So for each $m \ge 0$,
$$\zeta_m^p - t\zeta_m = t^{1 + \lambda_m}.$$

*The value of $\zeta_m$.* Let $m \ge 0$, let $w$ be an extension of $v$ from $K_m$ to $K_m(\xi)$, and let $\gamma = w(\zeta_m)$. If $\gamma \ge 1/(p - 1)$, then $p\gamma \ge 1 + \gamma \ge p/(p - 1)$, so both terms of the left side have value at least $p/(p - 1)$. But the right side has value $1 + \lambda_m < 1 + 1/(p - 1) = p/(p - 1)$. This is a contradiction, so $\gamma < 1/(p - 1)$. Then $p\gamma < 1 + \gamma$, and by Lemma 1.1.3 the left side has value $p\gamma$. Thus $p\gamma = 1 + \lambda_m = p\lambda_{m+1}$, and
$$w(\zeta_m) = \lambda_{m+1} = \frac{p^m + p^{m-1} + \dots + 1}{p^{m+1}}.$$
The numerator is $1$ modulo $p$, so $\lambda_{m+1} \notin \frac{1}{p^m}\mathbb{Z}$, and the group generated by $\frac{1}{p^m}\mathbb{Z}$ and $\lambda_{m+1}$ is $\frac{1}{p^{m+1}}\mathbb{Z}$. So $e \ge p$ for $K_m(\xi)/K_m$. Corollary 2.1.3 gives $ef \le [K_m(\xi) : K_m] \le p$. Thus $[K_m(\xi) : K_m] = p$, $e = p$, $f = 1$, and the value group of $w$ is $\frac{1}{p^{m+1}}\mathbb{Z}$. In particular $P$ is irreducible over each $K_m$.

*The degree.* Assume that $P = GH$ with monic $G, H \in K[X]$ of positive degree. The coefficients of $G$ and $H$ are finitely many, so they lie in one field $K_m$. This contradicts the irreducibility of $P$ over $K_m$. So $P$ is irreducible over $K$, and $[L' : K] = p$.

*The value group and the residue field.* Let $w$ be an extension of $v$ to $L'$. Each element of $L'$ is a polynomial in $\xi$ with finitely many coefficients in $K$, so it lies in $K_m(\xi)$ for some $m$. By the computation above its value is in $\frac{1}{p^{m+1}}\mathbb{Z} \subseteq \mathbb{Z}[1/p]$, and its residue, if it is defined, is in $\mathbb{F}_p$, because $f = 1$ for $K_m(\xi)/K_m$ and $K_m$ has the residue field $\mathbb{F}_p$. So $\Gamma_w = \mathbb{Z}[1/p] = \Gamma_v$ and $L'w = \mathbb{F}_p = Kv$. Thus $e = f = 1$.

*The defect.* The field $K$ is henselian, as in the proof of Proposition 3.2.5. So $w$ is the only extension of $v$ to $L'$, and
$$d(L'/K) = \frac{[L' : K]}{ef} = \frac{p}{1 \cdot 1} = p.$$
So the fundamental inequality $p = n \ge ef = 1$ is strict.

*No best approximation.* Let $a \in K$, and choose $m$ with $a \in K_m$. Then $\xi - a = \zeta_m + (c_m - a)$. Here $w(\zeta_m) = \lambda_{m+1}$ is not in $\frac{1}{p^m}\mathbb{Z}$, while $v(c_m - a)$ is in $\frac{1}{p^m}\mathbb{Z} \cup \{\infty\}$. So by Lemma 1.1.3,
$$w(\xi - a) = \min\big(\lambda_{m+1}, v(c_m - a)\big) \le \lambda_{m+1} < \lambda_{m+2} = w(\xi - c_{m+1}).$$
So $w(\xi - K)$ has no largest element. Its elements $\lambda_m$ increase to $1/(p - 1)$. This agrees with Proposition 3.2.3.

*The link with Proposition 3.2.5.* Let $b$ be a root of $X^{p-1} - t$, so $b = t$ if $p = 2$, and put $\eta = (\xi - 1)/b$. Then $\xi^p - 1 = t\xi = b^{p-1}\xi$, so $\eta^p - \eta = \xi/b - (\xi - 1)/b = b^{-1}$. Thus over $K(b)$ the substitution $\xi = 1 + b\eta$ turns $P$ into the Artin-Schreier polynomial $X^p - X - b^{-1}$, and $v(b^{-1}) = -1/(p - 1)$. The approximations match: $b \cdot b^{-1/p^i} = b^{(p^i - 1)/p^i} = t^{\lambda_i}$, so $c_m = 1 + b(b^{-1/p} + \dots + b^{-1/p^m})$, which is $1 + bs_m$ with $b$ in place of $t$. The proof above does not use $b$. It works in $K$ alone.

Kuhlmann gives this transformation in [F.-V. Kuhlmann, The defect, in: Commutative Algebra, Noetherian and Non-Noetherian Perspectives, Springer, New York, 2011; arXiv:1004.2135, Example 3.13]. He reports that Ostrowski gave the example in this form, with $\mathbb{F}_p(t)$ in place of $\mathbb{F}_p((t))$ [A. Ostrowski, Untersuchungen zur arithmetischen Theorie der Körper, Math. Z. 39 (1935), 269-404, Section 57]. We took the section number of Ostrowski from Kuhlmann and did not compare it with the paper of Ostrowski. The Artin-Schreier form of Proposition 3.2.5 is Example 3.12 of the same paper of Kuhlmann, numbered as in arXiv:1004.2135v1.

**Example 3.2.8 (the defect survives the completion).** Let $K$ be the perfect hull of $\mathbb{F}_p((t))$ as above. Its valuation $v$ has rank 1, since $\Gamma_v = \mathbb{Z}[1/p] \subseteq \mathbb{R}$. Let $\hat{K}$ be the completion of $(K, v)$, with the valuation $\hat{v}$ that extends $v$ [Kuh-book]. It is the field of classes of Cauchy sequences of $K$. We use two facts on it: $\hat{K}$ is complete, and $K$ is dense in $\hat{K}$, that is, for each $z \in \hat{K}$ and each $\gamma \in \mathbb{R}$ there is $a \in K$ with $\hat{v}(z - a) > \gamma$. We show that the Artin-Schreier polynomial $X^p - X - t^{-1}$ gives an extension of $\hat{K}$ with degree $p$, $e = f = 1$ and $d = p$.

*$\hat{K}$ has the same invariants as $K$.* Let $z \in \hat{K}$, $z \ne 0$. By density there is $a \in K$ with $\hat{v}(z - a) > \hat{v}(z)$. By Lemma 1.1.3, $v(a) = \hat{v}(z)$, so $\Gamma_{\hat{v}} = \Gamma_v = \mathbb{Z}[1/p]$. If $\hat{v}(z) = 0$, then $\hat{v}(z - a) > 0$, so $z$ and $a$ have the same residue, and the residue field of $\hat{K}$ is $Kv = \mathbb{F}_p$.

*The unique extension.* The field $\hat{K}$ is complete for a valuation of rank 1, so it is henselian (Section 3.1, [Kuh-book]). Let $\vartheta$ be a root of $X^p - X - t^{-1}$ in an algebraic closure of $\hat{K}$, let $\hat{L} = \hat{K}(\vartheta)$, and let $\hat{w}$ be the unique extension of $\hat{v}$ to $\hat{L}$. The field $L = K(\vartheta)$ lies in $\hat{L}$, and the restriction of $\hat{w}$ to $L$ extends $v$. Since $K$ is henselian, this restriction is the valuation $w$ of Proposition 3.2.5. So the computations of Lemma 3.2.4 and Proposition 3.2.5 hold for $\hat{w}$ on $L$. In particular, for each $a \in K$ we have $\hat{w}(\vartheta - a) \le -1/p^{m+1} < 0$, where $a \in K_m$.

*The degree.* Assume that $\vartheta \in \hat{K}$. By density there is $a \in K$ with $\hat{v}(\vartheta - a) > 0$. This contradicts the last inequality. So $X^p - X - t^{-1}$ has no root in $\hat{K}$. By the remark before Example 3.2.6, an Artin-Schreier polynomial without a root is irreducible. So $[\hat{L} : \hat{K}] = p$.

*The value group and the residue field.* Let $z \in \hat{L}$, $z \ne 0$. Write $z = \sum_{i=0}^{p-1} c_i\vartheta^i$ with $c_i \in \hat{K}$. Since $\hat{w}(\vartheta) = -1/p$, each $i \le p - 1$ has $\hat{w}(\vartheta^i) = -i/p > -1$. By density choose $a_i \in K$ with $\hat{v}(c_i - a_i) > \hat{w}(z) + 1$, and put $z' = \sum_{i=0}^{p-1} a_i\vartheta^i \in L$. Then
$$\hat{w}(z - z') \ge \min_i\big(\hat{v}(c_i - a_i) - i/p\big) > \hat{w}(z) + 1 - 1 = \hat{w}(z).$$
By Lemma 1.1.3, $\hat{w}(z) = w(z') \in \Gamma_w = \mathbb{Z}[1/p]$. If $\hat{w}(z) = 0$, then $\hat{w}(z - z') > 0$, so $z$ has the residue of $z'$, which is in $Lw = \mathbb{F}_p$. So $\hat{L}/\hat{K}$ has $e = f = 1$, and $d(\hat{L}/\hat{K}) = p/(1 \cdot 1) = p$.

*No best approximation.* Let $c \in \hat{K}$, and choose $a \in K$ with $\hat{v}(c - a) > 0$. Then $\hat{w}(\vartheta - a) < 0 < \hat{v}(a - c)$, so $\hat{w}(\vartheta - c) = w(\vartheta - a)$ by Lemma 1.1.3. So $\hat{w}(\vartheta - \hat{K}) = w(\vartheta - K)$, and this set has no largest element, by the proof of Proposition 3.2.5.

So the completion does not remove the defect. The extension $L/K$ is immediate, but $K$ is not dense in $L$: no element of $K$ is closer to $\vartheta$ than $0$. Kuhlmann makes this remark at the end of [The defect, Example 3.12], cited in Example 3.2.7. If an immediate extension of $K$ lies in $\hat{K}$, then $K$ is dense in it. The extensions of Proposition 3.2.5 and of this example are not of this kind.

### Why the defect matters in characteristic $p$

**Remark 3.2.9 (the defect is the main problem in characteristic $p$).** Proposition 3.2.5 and Examples 3.2.7 and 3.2.8 show one mechanism. A sequence of elements of $K$ approximates the generator better and better, but no element of $K$ is a best approximation. The value group and the residue field do not grow, so the invariants of Chapter 2 do not see the extension. In residue characteristic 0 this cannot happen in a henselian field: by Corollary 3.2.2 each finite extension has $n = ef$, and then Proposition 3.2.3 gives a best approximation of each element.

Volume 5 meets the defect at three places. First, Volume 5, Section 1.3 lifts local uniformization from a subfield $K_0$ to $K$ along an étale generator, and the second part of Volume 5, Lemma 1.3.3 gives an étale generator when $K/K_0$ has $e = 1$, a separable residue extension and $d = 1$. Second, for an Abhyankar valuation the generalized stability theorem of Kuhlmann (Volume 5, Theorem 2.2.2, which is [Kuh10, Theorem 1.1]) gives $d = 1$, and the theorem of Knaf and Kuhlmann (Volume 5, Theorem 2.2.1) follows. In characteristic 0 the proof needs only Corollary 3.2.2 at this point. Third, Volume 5, Section 3.2 shows how a defect extension blocks the naive lifting of a regular chart, and Volume 5, Chapter 4 handles the immediate Artin-Schreier extensions in the proof of Temkin. In the formal proof, the defect of a finite extension and the stability theorem for an Abhyankar valuation are step B4 of the milestone issue tamnd/singularity#6. The defect is in Lean as `Singularity.Valuation.defect` (Definition 3.2.1). The stability theorem is not in Lean yet.

Kuhlmann describes the role of the defect in the open problems of positive characteristic in [The defect, Section 2], cited in Example 3.2.7, and he gives a program for local uniformization by reduction to tame fields, which are defectless, in [Kuh00]. Local uniformization in characteristic $p$ is open in dimension at least 4, and we do not claim progress on it.

### Exercises

1. *Residue characteristic 0.* Let $(K, v)$ be henselian with $\operatorname{char} Kv = 0$. (a) Show that each finite immediate extension of $K$ is $K$ itself. (b) Let $L/K$ be finite and $z \in L \setminus K$. Show that $w(z - K)$ has a largest element. (c) Let $k$ be a field of characteristic 0, let $p$ be a prime and let $K_0 = k((t))$. Show that $X^p - X - t^{-1}$ has a root in $k((t^{1/p}))$, and that the extension of $K_0$ that it generates has $e = p$, $f = 1$ and $d = 1$. Explain why the argument fails in characteristic $p$. Hint: for (a) use Proposition 3.1.6 with $p = 1$. For (b) use Corollary 3.2.2 and Proposition 3.2.3. For (c) put $X = t^{-1/p}U$. Then $U^p - t^{(p-1)/p}U - 1 = 0$, a monic equation over $k[[t^{1/p}]]$ whose reduction $U^p - 1$ has the simple root 1, because its derivative $pU^{p-1}$ is not 0 at 1. Apply Hensel's lemma (Volume 1, Lemma 4.4.3). In characteristic $p$ the reduction is $(U - 1)^p$, and the root 1 is not simple.
2. *A tame example.* Let $p$ be an odd prime, let $K = \mathbb{F}_p((t))$ with $v = \operatorname{ord}_t$, let $c \in \mathbb{F}_p$ be a non-square, and let $L = K(\sqrt{c}, \sqrt{t})$. Show that $[L : K] = 4$, $e = 2$, $f = 2$ and $d(L/K) = 1$. Compute $e$ and $f$ for the three quadratic subextensions $K(\sqrt{c})$, $K(\sqrt{t})$ and $K(\sqrt{ct})$, and check that $e$ and $f$ are multiplicative in the tower $K \subseteq K(\sqrt{c}) \subseteq L$. Hint: $w(\sqrt{t}) = 1/2$ gives $e \ge 2$. The residue of $\sqrt{c}$ is a root of $X^2 - c$, which has no root in $\mathbb{F}_p$, so $f \ge 2$. Then Corollary 2.1.3 gives $4 \le ef \le [L : K] \le 4$. For $K(\sqrt{ct})$ use $w(\sqrt{ct}) = 1/2$. The defect is 1 also by Corollary 3.2.2, since 4 is prime to $p$.
3. *Changing the Artin-Schreier equation.* Let $(F, u)$ be a field of characteristic $p$ that is complete for a valuation of rank 1. (a) Let $b \in F$ with $u(b) > 0$. Show that $x = -\sum_{i \ge 0} b^{p^i}$ converges in $F$ and that $x^p - x = b$. (b) Let $a, a' \in F$ with $a' - a = c^p - c + b$ for some $c, b \in F$ with $u(b) > 0$. Let $\vartheta$ be a root of $X^p - X - a$. Show that $\vartheta + c + x$, with $x$ as in (a), is a root of $X^p - X - a'$, and that both polynomials generate the same extension of $F$. (c) In Example 3.2.8, show that for each $m \ge 0$ and each $b \in \hat{K}$ with $\hat{v}(b) > 0$, the field $\hat{L}$ is generated over $\hat{K}$ by a root of $X^p - X - (t^{-1/p^m} + b)$. Hint: for (a), the partial sums form a Cauchy sequence because $u(b^{p^i}) = p^iu(b)$ tends to infinity, and $x^p - x$ is a telescoping sum. For (b), the Frobenius map is additive. For (c), use the Artin-Schreier relation $\eta_m^p - \eta_m = t^{-1/p^m}$ before Lemma 3.2.4 and part (b) with $c = -s_m$.
