---
title: "The Artin-Schreier normal form of discontinuity"
nodes: []
sources: [Kap42, Kuh10b, KR23, CKR25, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The Artin-Schreier normal form of discontinuity

Section 9.13 reduces the question whether the class (O1-W, disc) is empty to a question on the roots of polynomials over $L = L_{t_2}$ near $t_1$ (Question 9.13.13, part 2). The strategy after that question proposes a normal form. Each element of $L(t_1^p)$ near $t_1$ gives a separable polynomial $g = XC(X^p) - A(X^p)$ with a large logarithmic derivative at $t_1$. This section carries out the first steps of that strategy. We compute the Newton polygon of $g$ at $t_1$ and read off the roots closest to $t_1$ and their residues. We show that approximants of bounded degree stay at a bounded distance, and we express discontinuity through Kähler differentials and through key polynomials. We also explain why the argument with powers of $p$ of Theorem 9.13.1 does not apply here. The section does not decide whether (O1-W, disc) is empty. It ends with a local form of that question and a plan for it.

Most results hold in a local setting: a complete field $L$ of rank one and one element $t$ that is transcendental over $L$. After each local result we state what it gives for the data of T5-R.

### Setting

We keep the data of Target T5 (Definition 9.1.1) and assume $\lambda_2 < \infty$, the hypothesis of T5-R. Then $m \ge 2$. We keep the notation of Sections 9.4, 9.8 and 9.10 to 9.13: the distance $\operatorname{dist}(y, S) = \sup_{s \in S}\nu(y - s)$ of Section 9.4, the big field $\mathbb{M}$, which is complete and algebraically closed (Section 9.8), the closures $\operatorname{cl}(S)$ and $L_u$, the number $\kappa_L(a)$ of Section 9.11 with $\kappa_L(a) = -\infty$ for $a \in L$, the classes (O1), (O1-K), (O1-W) and (O1-W, disc) of Section 9.13, and the numbers $\delta_f$ and $r_f$ and the element $c_f$ of Theorem 9.13.8. For a polynomial $P$ the Hasse derivatives $P^{[i]}$ are defined by $P(Y + Z) = \sum_iP^{[i]}(Y)Z^i$, as in Section 9.4. The residue field of $\mathbb{M}$ is algebraically closed, because $\mathbb{M}$ is. We write $k_{\mathbb{M}}$ for it and $\bar y$ for the residue of an element $y$ with $\nu(y) \ge 0$.

*The local setting.* Let $L \subseteq \mathbb{M}$ be a complete subfield with a nontrivial valuation. It is henselian, so $\nu$ has a unique extension from $L$ to its algebraic closure $L^{ac}$ in $\mathbb{M}$, and each automorphism of a normal extension of $L$ in $\mathbb{M}$ is an isometry (Setting of Section 9.13). Let $t \in \mathbb{M}$ be transcendental over $L$. Put $\Gamma_t = \nu(L(t)^\times)$ and $\lambda_L = \operatorname{dist}(t, L)$. Since $L$ is closed in $\mathbb{M}$ and $t \notin L$, we have $\lambda_L < \infty$. Let $D$ be the derivation of $L(t)$ over $L$ with $Dt = 1$. As in Lemma 9.11.2, $D$ is *bounded with the constant $K$* if $\nu(Dy) \ge \nu(y) - K$ for each $y \in L(t)$. As before Lemma 9.11.13, $t$ is *Krasner approximable over $L$* if there are $a_n \in \mathbb{M}$, separable algebraic over $L$, with $\nu(t - a_n) > \kappa_L(a_n)$ for each $n$ and $\nu(t - a_n) \to \infty$. We say that $t$ is *not Krasner approximable with the bound $B$* if each $a \in \mathbb{M}$ that is separable algebraic over $L$ with $\nu(t - a) > B$ has $\kappa_L(a) \ge \nu(t - a)$. If $t$ is not Krasner approximable, then such a real number $B$ exists. Otherwise, for each $n$ there is $a_n$ with $\nu(t - a_n) > n$ and $\kappa_L(a_n) < \nu(t - a_n)$.

*The T5 setting.* When we apply a local result to Target T5, we take a field $F$ of (O1), and we put $L = L_{t_2}$ and $t = t_1$. By Corollary 9.13.11, part 2, $t_1$ is transcendental over $L$. Since $F \subseteq L(t_1) \subseteq \hat F$, the value group of $L(t_1)$ is $\Gamma_t = \Gamma \cong \mathbb{Z}^m$, and its residue field is $k$ (proof of Remark 9.13.5). So $L(t_1)/L$ is immediate. By Lemma 9.10.1, part 3, $(x, t_2)$ is a $p$-basis of $L$, and $[L : L^p] = p^{m+1}$. By Proposition 9.13.7, $\partial_1$ is bounded with the constant $K$ if and only if $D$ is. On (O1-W) we take for $B$ the number $c$ of the description of (O1-W) in Theorem 9.11.17. Then $t_1$ is not Krasner approximable with the bound $B$.

We use these results of other sections by number.

- Lemma 9.10.1 (the derivation $\partial$), part 3.
- Lemma 9.11.1 (Krasner absorption), Lemma 9.11.2 (continuous derivations), Theorem 9.11.10 (the swap symmetry of cell 4), Lemma 9.11.11 (continuity and the $p$-degree), Proposition 9.11.14 (Krasner absorption and the relative degree) and Theorem 9.11.17 (what stays open in cell 4).
- Proposition 9.12.1 (discontinuity forces closure) and Corollary 9.12.4 (the defect of $\hat F^{1/p}/\hat F$).
- Theorem 9.13.1 (additive towers), Lemma 9.13.6 (the closure form of discontinuity), Proposition 9.13.7 (the logarithmic derivative test), Theorem 9.13.8 (closest roots), Corollary 9.13.11 (closest roots on (O1)), Theorem 9.13.12 (the type of $t_1$ on (O1)), Question 9.13.13 and the strategy after it.
- Krasner's lemma (Theorem 4.2.9) in this form: if $a$ is separable algebraic over $L$, $b$ is algebraic over $L$ and $\nu(b - a) > \kappa_L(a)$, then $L(a) \subseteq L(b)$. This follows from Theorem 4.2.9 over the henselian field $L(b)$, because each conjugate of $a$ over $L(b)$ is a conjugate over $L$.
- On a finite dimensional vector space over a complete field of rank one all norms are equivalent [Kuh-book], as in the proof of Lemma 9.11.2, part 3.

### The normal form

By Lemma 9.13.6, part 3, $\partial_1$ is not continuous if and only if $t_1$ is a limit of elements of $L(t_1^p)$. Each element of $L(t^p)$ is $R(t^p)$ for some $R \in L(Y)$. The strategy after Question 9.13.13 attaches to $R$ one polynomial whose logarithmic derivative at $t$ is $1/(t - R(t^p))$. So a good approximation of $t$ by $R(t^p)$ becomes a large logarithmic derivative, and Proposition 9.13.7 then applies. The next lemma records the properties of this polynomial. It is not new: it is the normal form of the strategy after Question 9.13.13, written out with full proofs.

**Lemma 9.14.1 (the normal form).** Keep the local setting. Let $R \in L(Y)$, and write $R = A/C$ with $A, C \in L[Y]$ coprime and $C \ne 0$. Put
$$g_R(X) = X\,C(X^p) - A(X^p) \in L[X], \qquad \varepsilon_R = t - R(t^p), \qquad \mu_R = \nu(\varepsilon_R).$$

1. $g_R \ne 0$, $\deg g_R = \max(1 + p\deg C, p\deg A)$ with $\deg 0 = -\infty$, $g_R' = C(X^p)$, and $g_R$ is separable.
2. $C(t^p) \ne 0$, $g_R(t) = C(t^p)\varepsilon_R$ and $\varepsilon_R \ne 0$. So $\mu_R \in \Gamma_t$ and $g_R'(t)/g_R(t) = 1/\varepsilon_R$.
3. Put $\delta_R = \max\{\nu(t - \beta) : \beta \in \mathbb{M}, g_R(\beta) = 0\}$. Then $\delta_R \ge \mu_R$.
4. If $D$ is bounded with the constant $K$, then $\mu_R \le K$ for each $R$. Conversely, if $\sup_R\mu_R < \infty$, then $D$ is bounded. So $D$ is bounded if and only if $\sup_R\mu_R < \infty$.
5. In the T5 setting, $\partial_1$ is not continuous if and only if $\sup_R\mu_R = \infty$.

Status: known in substance. It is the normal form of the strategy after Question 9.13.13. Part 4 is a local form of Lemma 9.11.11, part 1, with a self-contained proof, and part 5 is Lemma 9.13.6, part 3, in the notation of the normal form. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The monomials of $XC(X^p)$ have exponents $\equiv 1 \pmod p$, and those of $A(X^p)$ have exponents $\equiv 0 \pmod p$. So no term cancels. Since $C \ne 0$, $g_R \ne 0$, and $\deg g_R$ is the larger of the two degrees. The derivative of a polynomial in $X^p$ is $0$, so $g_R' = C(X^p)$. Let $\beta \in \mathbb{M}$ be a common root of $g_R$ and $g_R'$. Then $C(\beta^p) = 0$, and so $A(\beta^p) = \beta C(\beta^p) - g_R(\beta) = 0$. So $\beta^p$ is a common root of $A$ and $C$. This is false, because a relation $UA + VC = 1$ with $U, V \in L[Y]$ holds. So $g_R$ has no multiple root.

(2) The element $t^p$ is transcendental over $L$, so $C(t^p) \ne 0$, and $g_R(t) = tC(t^p) - A(t^p) = C(t^p)\varepsilon_R$. Since $g_R \ne 0$ and $t$ is transcendental, $g_R(t) \ne 0$, so $\varepsilon_R \ne 0$. Both $C(t^p)$ and $\varepsilon_R$ lie in $L(t)^\times$, so $\mu_R \in \Gamma_t$. Divide $g_R'(t) = C(t^p)$ by $g_R(t)$.

(3) By part 1, $g_R = c\prod_\beta(X - \beta)$ with $c \in L^\times$ and distinct roots $\beta$. So $g_R'(t)/g_R(t) = \sum_\beta(t - \beta)^{-1}$. Each term has the value $-\nu(t - \beta) \ge -\delta_R$, so the sum has a value at least $-\delta_R$. By part 2 this value is $-\mu_R$.

(4) The derivation $D$ vanishes on $L$ and on $t^p$, because $D(t^p) = pt^{p-1} = 0$. So $D$ vanishes on $L(t^p)$, and $D\varepsilon_R = Dt = 1$. If $D$ is bounded with the constant $K$, then $0 = \nu(D\varepsilon_R) \ge \mu_R - K$.

For the converse, let $M_0$ be the closure of $L(t^p)$ in $\mathbb{M}$. Since the elements of $L(t^p)$ are the $R(t^p)$, we have $\sup_R\mu_R = \operatorname{dist}(t, L(t^p))$, and this number is finite if and only if $t \notin M_0$. Let $t \notin M_0$. The field $M_0$ is complete, and $t^p \in M_0$. In $\mathbb{M}$ the polynomial $X^p - t^p = (X - t)^p$ has the single root $t$. So each monic factor of it in $M_0[X]$ is $(X - t)^j$ with $0 \le j \le p$, and its coefficient $-jt$ of $X^{j-1}$ lies in $M_0$. Since $t \notin M_0$, $j = 0$ or $j = p$. So $X^p - t^p$ is irreducible over $M_0$, and $1, t, \dots, t^{p-1}$ is a basis of $M_0(t)$ over $M_0$. The derivative $d/dX$ of $M_0[X]$ maps the ideal $(X^p - t^p)$ into itself, because $(X^p - t^p)' = 0$. So it induces a derivation $D_0$ of $M_0(t)$ over $M_0$ with $D_0t = 1$, given by $D_0\big(\sum_{j < p}m_jt^j\big) = \sum_{j < p}jm_jt^{j-1}$. In the coordinates of the basis, $D_0$ does not increase the maximum norm of the coefficients. This norm is equivalent to the absolute value of $\mathbb{M}$ on $M_0(t)$ [Kuh-book]. So there is a real number $K$ with $\nu(D_0y) \ge \nu(y) - K$ for each $y \in M_0(t)$. The restriction of $D_0$ to $L(t) \subseteq M_0(t)$ is a derivation over $L$ with $t \mapsto 1$, so it is $D$. So $D$ is bounded with the constant $K$.

(5) By Lemma 9.13.6, part 3, $\partial_1$ is not continuous if and only if $t_1$ lies in the closure of $L(t_1^p)$, that is, if and only if $\operatorname{dist}(t_1, L(t_1^p)) = \sup_R\mu_R$ is infinite. $\square$

**Corollary 9.14.2 (separable approximation).** Keep the local setting, and let $L^{sep}$ be the separable closure of $L$ in $\mathbb{M}$. If $D$ is not bounded, then $\operatorname{dist}(t, L^{sep}) = \infty$. In the T5 setting, if $\partial_1$ is not continuous, then $\operatorname{dist}(t_1, L_{t_2}^{sep}) = \infty$.

Status: a consequence of Lemma 9.14.1. It gives in local form the infinite distance behind Proposition 9.12.1, parts 1 and 2.

This statement is not in Lean.

*Proof.* Let $B$ be real. By Lemma 9.14.1, part 4, there is $R$ with $\mu_R > B$. Let $\beta$ be a root of $g_R$ with $\nu(t - \beta) = \delta_R$. Its minimal polynomial over $L$ divides the separable polynomial $g_R$, so $\beta$ is separable over $L$. By Lemma 9.14.1, part 3, $\nu(t - \beta) = \delta_R \ge \mu_R > B$. For the T5 form use Lemma 9.14.1, part 5, and Proposition 9.13.7. $\square$

### The Newton polygon at $t$

The logarithmic derivative of $g_R$ at $t$ is the sum of the $(t - \beta)^{-1}$ over the roots $\beta$. Lemma 9.14.1 says that this sum has a large negative value. The closest roots can still fail to be Krasner approximants, because the large terms can come from a cluster of several roots. The Newton polygon of $g_R(t + z)$ in $z$ sees this cluster. Because of the shape of $g_R$, only the exponents $\equiv 0$ and $\equiv 1 \pmod p$ occur, and this restricts the polygon.

Fix $R = A/C$ as in Lemma 9.14.1, and drop the index $R$ when no confusion is possible. In characteristic $p$ we have $(t + z)^p = t^p + z^p$. Put
$$c_i = C^{[i]}(t^p), \qquad a_i = A^{[i]}(t^p), \qquad G_i = tc_i - a_i.$$
Then $C((t + z)^p) = \sum_ic_iz^{pi}$ and $A((t + z)^p) = \sum_ia_iz^{pi}$, so
$$g(t + z) = \sum_{i \ge 0}G_iz^{pi} + \sum_{i \ge 0}c_iz^{1 + pi} = \sum_{e \ge 0}b_ez^e.$$
So $b_{pi} = G_i$, $b_{1 + pi} = c_i$, and $b_e = 0$ if $e \not\equiv 0, 1 \pmod p$. The number $b_e$ is the Hasse derivative $g^{[e]}(t)$. Also $b_0 = g(t) = c_0\varepsilon$ and $b_1 = c_0 = C(t^p) \ne 0$. All $b_e$ lie in $L(t)$, so $\nu(b_e) \in \Gamma_t$ if $b_e \ne 0$. The *Newton polygon* of $g(t + z)$ is the lower convex hull of the points $(e, \nu(b_e))$ with $b_e \ne 0$. By the theory of Newton polygons over the algebraically closed valued field $\mathbb{M}$, a segment of slope $s$ has a horizontal length equal to the number of roots $z$ of $g(t + z)$ with $\nu(z) = -s$, counted with multiplicity. These roots are the $\beta - t$ for the roots $\beta$ of $g$. The *first segment* is the segment that starts at $(0, \nu(b_0))$, and we write $N = N_R$ for its right end.

**Theorem 9.14.3 (the Newton polygon of the normal form).** Keep the local setting, $R$, $g = g_R$, $\mu$, $\delta$, the $b_e$ and $N$ as above.

1. $-\delta = \min_{e \ge 1}(\nu(b_e) - \nu(b_0))/e$, and $N$ is the largest $e$ that attains the minimum. $N$ is the number of roots $\beta$ of $g$ with $\nu(t - \beta) = \delta$. Also $\delta \ge \mu$, with equality if and only if $(1, \nu(c_0))$ lies on the first segment.
2. If $N = 1$, then $\delta = \mu$, and the unique root $\beta$ of $g$ with $\nu(t - \beta) = \delta$ is separable over $L$ with $\nu(t - \beta) > \kappa_L(\beta)$.
3. Let $f$ be a monic irreducible factor of $g$ in $L[X]$ such that $r_f \ge 1$ of its roots $\beta$ have $\nu(t - \beta) = \delta$. If $p \nmid r_f$, then the element $c_f$ of Theorem 9.13.8, part 3, is separable algebraic over $L$, and $\nu(t - c_f) \ge \delta > \kappa_L(c_f)$. If $p \nmid N$, then such an $f$ with $p \nmid r_f$ exists.
4. If $p \mid N$, then $N = pi$ with $i \ge 1$, $G_i \ne 0$, and
$$pi\,\delta = \nu(c_0) + \mu - \nu(G_i).$$
In particular $\delta \in \frac{1}{pi}\Gamma_t$.
5. Exactly one of these two cases holds. Either some monic irreducible factor $f$ of $g$ with $r_f \ge 1$ has $p \nmid r_f$, and part 3 applies; or each such factor has $p \mid r_f$, and then $p \mid N$ and part 4 applies.

Status: parts 1 and 4 and the Newton polygon form of part 5 are results of this project. Part 2 is Theorem 9.13.8, part 4, and part 3 is Theorem 9.13.8, part 3, both applied to the factors of $g$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) By Lemma 9.14.1, part 1, the roots $\beta - t$ of $g(t + z)$ are simple, and none is $0$, because $g(t) \ne 0$. The first segment has the least slope, and this slope is $-\max_\beta\nu(\beta - t) = -\delta$. Its length is the number of roots with this value. The first slope is the least slope of a line from $(0, \nu(b_0))$ to another point $(e, \nu(b_e))$, and the first segment ends at the last point on this line. For $e = 1$ the slope is $\nu(c_0) - \nu(c_0\varepsilon) = -\mu$. So $-\delta \le -\mu$, with equality if and only if $e = 1$ attains the minimum.

(2) If $N = 1$, then $e = 1$ attains the minimum, so $\delta = \mu$, and exactly one root $\beta$ has $\nu(t - \beta) = \delta$. Let $f$ be the minimal polynomial of $\beta$ over $L$. It divides $g$, so it is separable, and its roots are roots of $g$. So $\beta$ is separable, and it is the unique root of $f$ closest to $t$. Theorem 9.13.8, part 4, gives $\nu(t - \beta) > \kappa_L(\beta)$. Directly: each conjugate $\sigma\beta \ne \beta$ is another root of $g$, so $\nu(t - \sigma\beta) < \delta$, and $\nu(\beta - \sigma\beta) = \nu(t - \sigma\beta) < \nu(t - \beta)$.

(3) The factor $f$ is separable, because $g$ is. Each root $\beta$ of $g$ has $\nu(t - \beta) \le \delta$. So $\delta_f = \delta$, and $r_f$ is the number $r_f$ of Theorem 9.13.8. If $p \nmid r_f$, Theorem 9.13.8, part 3, gives $\nu(t - c_f) \ge \delta > \kappa_L(c_f)$. The element $c_f$ is the average of $r_f$ roots of $f$. So it lies in the splitting field of $f$ over $L$, and this field is separable over $L$ because $f$ is separable. So $c_f$ is separable over $L$. Since $g$ is separable, it is a constant times the product of distinct monic irreducible factors $f$, and $N = \sum_fr_f$. If $p \nmid N$, then some $r_f$ is prime to $p$, and this $r_f$ is at least $1$.

(4) The point $(N, \nu(b_N))$ is a vertex of the polygon, so $b_N \ne 0$, and $N \equiv 0$ or $1 \pmod p$. If $p \mid N$, then $N = pi$ with $i \ge 1$ and $b_N = G_i$. The slope of the first segment gives $-\delta = (\nu(G_i) - \nu(c_0\varepsilon))/(pi)$. The values $\nu(c_0)$, $\mu$ and $\nu(G_i)$ lie in $\Gamma_t$.

(5) The two cases exclude each other, and one of them holds. In the second case $N = \sum_fr_f$ is a sum of multiples of $p$. $\square$

Parts 2, 3 and 4 do not split the polynomials $g_R$ into disjoint cases. Part 2 is the special case $r_f = 1$ of part 3. The hypotheses of parts 3 and 4 do not exclude each other: for example, $N = p$ is compatible with two factors that meet the closest cluster with $r_f = 1$ and $r_{f'} = p - 1$. The partition is the one of part 5. In part 3 the element $c_f$ may lie in $L$, with $\kappa_L(c_f) = -\infty$. Then $\delta \le \nu(t - c_f) \le \lambda_L$, so this happens only for $\delta \le \lambda_L$.

**Corollary 9.14.4 (no Krasner approximant beyond the bound).** Keep the local setting, and let $t$ be not Krasner approximable with the bound $B$. Let $R \in L(Y)$ with $\mu_R > B$.

1. Each monic irreducible factor $f$ of $g_R$ with $r_f \ge 1$ has $p \mid r_f$.
2. $N_R = pi$ with $i \ge 1$, $\delta_R \in \frac{1}{pi}\Gamma_t$, and
$$\nu(G_i/c_0) = \mu_R - pi\,\delta_R \le -(pi - 1)\mu_R.$$
3. Each root $\beta$ of $g_R$ with $\nu(t - \beta) = \delta_R$ has $\kappa_L(\beta) \ge \delta_R$.

In the T5 setting this holds for each field $F$ of (O1-W), with $B$ the number $c$ of Theorem 9.11.17. If $F$ lies in (O1-W, disc), then $\mu_R$ takes arbitrarily large values, by Lemma 9.14.1, part 5.

Status: a result of this project. Part 1 is a local form of Corollary 9.13.11, part 4. Part 2 is new. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Let $p \nmid r_f$. Theorem 9.14.3, part 3, gives a separable $c_f$ with $\nu(t - c_f) \ge \delta_R \ge \mu_R > B$ and $\kappa_L(c_f) < \nu(t - c_f)$. This contradicts the bound. The case $c_f \in L$ is included, with $\kappa_L(c_f) = -\infty$.

(2) By part 1 we are in the second case of Theorem 9.14.3, part 5. So $p \mid N_R$, and part 4 of that theorem gives $N_R = pi$ and $pi\,\delta_R = \nu(c_0) + \mu_R - \nu(G_i)$. This is the identity. Since $\delta_R \ge \mu_R$, the right side is at most $\mu_R - pi\,\mu_R$.

(3) The root $\beta$ is separable over $L$, because $g_R$ is separable, and $\nu(t - \beta) = \delta_R \ge \mu_R > B$. The bound gives $\kappa_L(\beta) \ge \nu(t - \beta) = \delta_R$. $\square$

### The residual polynomial

Theorem 9.14.3 counts the closest roots. Their residues relative to $t$ tell how they lie inside the closest disc. These residues are the roots of one polynomial over $k_{\mathbb{M}}$, which we can read off the first segment.

**Proposition 9.14.5 (the residual polynomial).** Keep $R$, $g$, $\mu$, $\delta$, $N$ and the $b_e$ as above. Let $d \in \mathbb{M}$ with $\nu(d) = \delta$, for example $d = \beta - t$ for a root $\beta$ of $g$ with $\nu(t - \beta) = \delta$. Put
$$h(w) = \frac{g(t + dw)}{b_0} = \sum_{e \ge 0}\frac{b_ed^e}{b_0}w^e.$$

1. Each coefficient of $h$ has a value at least $0$. The value is $0$ exactly for $e = 0$ and for the $e \ge 1$ with $(e, \nu(b_e))$ on the first segment. Let $P \in k_{\mathbb{M}}[w]$ be the polynomial of the residues of the coefficients of $h$. Then $\deg P = N$ and $P(0) = 1$.
2. The roots of $P$ in $k_{\mathbb{M}}$, with multiplicity, are the residues of the elements $(\beta - t)/d$ for the $N$ roots $\beta$ of $g$ with $\nu(t - \beta) = \delta$. They are not $0$. Two such roots $\beta, \beta'$ have the same residue if and only if $\nu(\beta - \beta') > \delta$.
3. $P(w) = Q(w^p) + wS(w^p)$ with $Q, S \in k_{\mathbb{M}}[w]$. If $S = 0$, then $P$ is a $p$-th power in $k_{\mathbb{M}}[w]$, and each class of closest roots with one residue has a size divisible by $p$.
4. The sum of the inverses of the roots of $P$, with multiplicity, is $-P'(0)$. It is $-\overline{d/\varepsilon}$ if $\delta = \mu$, and $0$ if $\delta > \mu$.

Status: a result of this project. It is a form of Theorem 9.13.8, part 5, for the whole of $g$, which may be reducible. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The value of $b_ed^e/b_0$ is $\nu(b_e) - \nu(b_0) + e\delta$. By Theorem 9.14.3, part 1, it is at least $0$, and it is $0$ exactly when $(e, \nu(b_e))$ lies on the line of slope $-\delta$ through $(0, \nu(b_0))$, that is, on the first segment. The point with $e = N$ lies on it, and the points with $e > N$ lie above it. So $\deg P = N$, and $P(0) = \bar 1 = 1$.

(2) The roots of $h$ are the $w_\beta = (\beta - t)/d$ for the roots $\beta$ of $g$, and $h(0) = 1$. So $h(w) = \prod_\beta(1 - w/w_\beta)$. For a closest root, $\nu(w_\beta) = 0$. For the other roots, $\nu(w_\beta) < 0$, so $\nu(1/w_\beta) > 0$. Each factor has coefficients of value at least $0$, and taking residues is multiplicative. So
$$P(w) = \prod_{\nu(t - \beta) = \delta}(1 - w/\bar w_\beta),$$
because the factors of the other roots have the residue $1$. The $\bar w_\beta$ are not $0$. Two closest roots have $\bar w_\beta = \bar w_{\beta'}$ if and only if $\nu(w_\beta - w_{\beta'}) > 0$, that is, $\nu(\beta - \beta') > \delta$.

(3) Only the exponents $e \equiv 0, 1 \pmod p$ occur in $h$, hence in $P$. If $S = 0$, then $P = Q(w^p) = Q_1(w)^p$, where the coefficients of $Q_1$ are the $p$-th roots of those of $Q$. They exist because $k_{\mathbb{M}}$ is algebraically closed. So each root of $P$ has a multiplicity divisible by $p$. By part 2, the multiplicity of a root $\rho$ is the number of closest roots $\beta$ with $\bar w_\beta = \rho$.

(4) From $P(w) = \prod_j(1 - w/\rho_j)$ we get $P'(0) = -\sum_j1/\rho_j$. The coefficient of $w$ in $P$ is the residue of $b_1d/b_0 = d/\varepsilon$, whose value is $\delta - \mu \ge 0$. If $\delta = \mu$ it is $\overline{d/\varepsilon}$. If $\delta > \mu$ it is $0$. $\square$

Part 4 agrees with Lemma 9.14.1, part 2. Indeed $d/\varepsilon = dg'(t)/g(t) = -\sum_\beta1/w_\beta$, and the roots that are not closest give terms of positive value.

**Corollary 9.14.6 (the contraction criterion).** Keep the local setting.

1. $N_R = 1$ if and only if $\nu(b_e/c_0) > -(e - 1)\mu_R$ for each $e \ge 2$ with $b_e \ne 0$. If $C = 1$, that is $R = A \in L[Y]$, this says $\nu(A^{[i]}(t^p)) > -(pi - 1)\mu_R$ for each $i \ge 1$.
2. Let $R_n \in L(Y)$ with $\mu_{R_n} \to \infty$, and let $B'$ be real with $\nu(b_e^{(n)}/c_0^{(n)}) \ge -B'(e - 1)$ for all $n$ and all $e \ge 2$, where $b_e^{(n)}$ and $c_0^{(n)}$ belong to $R_n$. Then $t$ is Krasner approximable over $L$.
3. Let $t$ be not Krasner approximable with the bound $B$, and let $\mu_R > B$. Then $N_R = pi$, and the coefficient at the end of the first segment satisfies $\nu(G_i/c_0) \le -(pi - 1)\mu_R$.

Status: a result of this project. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) By Theorem 9.14.3, part 1, $N = 1$ if and only if $e = 1$ is the only index that attains the minimum $-\mu$. That is, $(\nu(b_e) - \nu(c_0) - \mu)/e > -\mu$, or $\nu(b_e) - \nu(c_0) > -(e - 1)\mu$, for each $e \ge 2$ with $b_e \ne 0$. If $C = 1$, then $c_0 = 1$ and $c_i = 0$ for $i \ge 1$. So $b_{1 + pi} = 0$ and $b_{pi} = G_i = -A^{[i]}(t^p)$ for $i \ge 1$.

(2) For $n$ with $\mu_{R_n} > B'$ and $e \ge 2$ we have $-(e - 1)\mu_{R_n} < -(e - 1)B' \le \nu(b_e^{(n)}/c_0^{(n)})$. So $N_{R_n} = 1$ by part 1. Theorem 9.14.3, part 2, gives a separable $\beta_n$ with $\nu(t - \beta_n) = \mu_{R_n} > \kappa_L(\beta_n)$, and $\mu_{R_n} \to \infty$.

(3) This is Corollary 9.14.4, part 2. $\square$

Part 3 says this. On (O1-W, disc), along each sequence $R_n$ with $\mu_{R_n} \to \infty$, the normalized Hasse coefficient at the end of the first segment grows at least as fast as $(pi_n - 1)\mu_{R_n}$ in the negative direction.

### Two worked examples

The first example has $R$ of degree one and any $p$. It shows the three shapes of the first segment. The second example has $p = 2$ and three Hasse coefficients.

**Example 9.14.7 (degree one).** Let $a, b \in L$ with $b \ne 0$, and let $R = a + bY$. Then $A = a + bY$, $C = 1$,
$$g = X - a - bX^p, \qquad \varepsilon = t - a - bt^p, \qquad g(t + z) = \varepsilon + z - bz^p.$$
The points are $(0, \mu)$, $(1, 0)$ and $(p, \nu(b))$. Two distinct roots of $g$ differ by an element $y \ne 0$ with $y - by^p = 0$, that is $y^{p-1} = 1/b$. So $\nu(y) = -\nu(b)/(p - 1)$, and the roots form a coset $\beta_0 + \mathbb{F}_py_0$.

1. If $\nu(b) > -(p - 1)\mu$, then $N = 1$ and $\delta = \mu$, and the closest root is separable with $\nu(t - \beta) > \kappa_L(\beta)$.
2. If $\nu(b) = -(p - 1)\mu$, then $N = p$, the first segment contains the points with $e = 0, 1, p$, and $\delta = \mu$. With $d = \varepsilon$ we get $P(w) = 1 + w - vw^p$ with $v = \overline{b\varepsilon^{p-1}} \ne 0$. The $p$ roots of $P$ are distinct and form an affine $\mathbb{F}_p$-line in $k_{\mathbb{M}}$. If $\mu > \lambda_L$, then no root $\beta$ of $g$ has $\nu(t - \beta) > \kappa_L(\beta)$.
3. If $\nu(b) < -(p - 1)\mu$, then $N = p$, the first segment contains only the points with $e = 0$ and $e = p$, and $\delta = (\mu - \nu(b))/p > \mu$. The polynomial $P$ is a $p$-th power, so all $p$ roots have one residue. The spacing $-\nu(b)/(p - 1)$ of the roots is larger than $\delta$, and each root $\beta \notin L$ has $\kappa_L(\beta) > \nu(t - \beta)$.

Status: a direct computation.

This statement is not in Lean.

*Proof.* The slopes from $(0, \mu)$ are $-\mu$ for $e = 1$ and $(\nu(b) - \mu)/p$ for $e = p$. We have $(\nu(b) - \mu)/p > -\mu$ if and only if $\nu(b) > -(p - 1)\mu$. Theorem 9.14.3, part 1, gives $N$ and $\delta$ in the three cases. Case 1 is Theorem 9.14.3, part 2.

In case 2, $h(w) = g(t + \varepsilon w)/\varepsilon = 1 + w - b\varepsilon^{p-1}w^p$, and $\nu(b\varepsilon^{p-1}) = \nu(b) + (p - 1)\mu = 0$. So $P = 1 + w - vw^p$ with $v \ne 0$. Since $P' = 1$, the roots of $P$ are distinct. For two roots $\rho, \rho'$ the difference $y = \rho' - \rho$ satisfies $y - vy^p = P(\rho') - P(\rho) = 0$. So the roots are $\rho_0 + \mathbb{F}_py_1$ with $y_1^{p-1} = 1/v$. Now let $\beta$ be a root of $g$ with $\nu(t - \beta) > \kappa_L(\beta)$, and let $f$ be its minimal polynomial over $L$. Since $N = p = \deg g$, all roots of $g$, and so all roots of $f$, have the distance $\delta$ from $t$. By Theorem 9.13.8, part 4, $\beta$ is the only root of $f$ at this distance. So $\deg f = 1$ and $\beta \in L$. Then $\mu = \delta = \nu(t - \beta) \le \lambda_L$. So if $\mu > \lambda_L$, no such $\beta$ exists.

In case 3, the coefficient of $w^p$ in $h$ is $-bd^p/\varepsilon$, of value $\nu(b) + p\delta - \mu = 0$, and the coefficient of $w$ is $d/\varepsilon$, of value $\delta - \mu > 0$. So $P = 1 - uw^p = (1 - u^{1/p}w)^p$ with $u = \overline{bd^p/\varepsilon}$. Put $\xi = -\nu(b) > (p - 1)\mu$. Then $p\xi - (p - 1)(\mu + \xi) = \xi - (p - 1)\mu > 0$, so $\xi/(p - 1) > (\mu + \xi)/p = \delta$. Let $\beta \notin L$ be a root of $g$. It is separable, so it has a conjugate $\sigma\beta \ne \beta$, which is another root of $g$. So $\kappa_L(\beta) = \xi/(p - 1) > \delta = \nu(t - \beta)$. $\square$

In case 3 the radius $\delta = (\mu - \nu(b))/p$ lies in $\frac{1}{p}\Gamma_t$, and it need not lie in $\Gamma_t$. So the arithmetic of one Newton polygon gives no obstruction with powers of $p$. The example does not show that case 3 occurs at a large depth. By Lemma 9.14.9 below, with $d = p$, the numbers $\mu_R$ for $R$ of degree one are bounded, because each closest root of $g_R$ has degree at most $p$ over $L$ and $\delta_R \ge \mu_R$. So the example is consistent with values in $\Gamma_t$, and we claim no more.

**Example 9.14.8 (three Hasse coefficients for $p = 2$).** Let $p = 2$, $C = 1$ and $A = a_0 + a_1Y + a_2Y^2$ with $a_0, a_1, a_2 \in L$ and $a_2 \ne 0$. Put $\alpha_1 = \nu(a_1)$, with $\alpha_1 = \infty$ if $a_1 = 0$, and $\alpha_2 = \nu(a_2)$. Then
$$g = X - a_0 - a_1X^2 - a_2X^4, \qquad g(t + z) = \varepsilon + z + a_1z^2 + a_2z^4,$$
and the points are $(0, \mu)$, $(1, 0)$, $(2, \alpha_1)$ and $(4, \alpha_2)$. The polynomial $a_2y^4 + a_1y^2 + y$ is additive and separable, so its roots form a subgroup $W \subseteq \mathbb{M}$ of order $4$, and the roots of $g$ are $\beta + W$ for one root $\beta$.

1. $N = 1$ if and only if $\alpha_1 > -\mu$ and $\alpha_2 > -3\mu$. Then the closest root $\beta$ has $\nu(t - \beta) > \kappa_L(\beta)$.
2. If $\alpha_2 < -3\mu$ and $\alpha_1 > (\mu + \alpha_2)/2$, then $N = 4$, the first segment contains only the points with $e = 0$ and $e = 4$, $\delta = (\mu - \alpha_2)/4 > \mu$, and $P = (1 + uw)^4$ for some $u \in k_{\mathbb{M}}$. All four roots of $g$ have one residue, and each $y \in W \setminus \{0\}$ has $\nu(y) > \delta$.
3. If $\alpha_1 < -\mu$ and $\alpha_2 > 2\alpha_1 - \mu$, then $N = 2$, $\delta = (\mu - \alpha_1)/2 > \mu$, and $P$ is a square. The two closest roots have one residue.
4. If $\alpha_1 = -\mu$ and $\alpha_2 = -3\mu$, then $N = 4$, all four points lie on the first segment, and $\delta = \mu$. With $d = \varepsilon$, $P = 1 + w + uw^2 + vw^4$ with $u, v \ne 0$. The polynomial $P$ is separable, and its roots form a coset of a subgroup of order $4$ of $k_{\mathbb{M}}$. So any two roots $\beta \ne \beta'$ of $g$ have $\nu(\beta - \beta') = \delta$.

Status: a direct computation.

This statement is not in Lean.

*Proof.* In characteristic $2$ the signs do not matter, so $g(t + z) = \varepsilon + z + a_1z^2 + a_2z^4$ by the computation before Theorem 9.14.3. The slopes from $(0, \mu)$ are $-\mu$, $(\alpha_1 - \mu)/2$ and $(\alpha_2 - \mu)/4$ for $e = 1, 2, 4$.

(1) This is Corollary 9.14.6, part 1, with $e = 2$ and $e = 4$, and Theorem 9.14.3, part 2.

(2) We have $(\alpha_2 - \mu)/4 < -\mu$ if and only if $\alpha_2 < -3\mu$, and $(\alpha_2 - \mu)/4 < (\alpha_1 - \mu)/2$ if and only if $\alpha_1 > (\mu + \alpha_2)/2$. So only $e = 4$ attains the minimum, and $N = 4$ and $\delta = (\mu - \alpha_2)/4$. The residual polynomial is $P = 1 + u^4w^4 = (1 + uw)^4$, where $u^4$ is the residue of $a_2d^4/\varepsilon$. By Proposition 9.14.5, parts 2 and 3, all four closest roots have one residue, and so $\nu(\beta - \beta') > \delta$ for any two of them. Since $N = 4 = \deg g$, all roots of $g$ are closest roots, and their differences are the elements of $W$.

(3) We have $(\alpha_1 - \mu)/2 < -\mu$ if and only if $\alpha_1 < -\mu$, and $(\alpha_2 - \mu)/4 > (\alpha_1 - \mu)/2$ if and only if $\alpha_2 > 2\alpha_1 - \mu$. So only $e = 2$ attains the minimum. Then $P = 1 + u^2w^2 = (1 + uw)^2$ for some $u$.

(4) All three slopes are $-\mu$, so $N = 4$ and $\delta = \mu$. With $d = \varepsilon$, $h = 1 + w + a_1\varepsilon w^2 + a_2\varepsilon^3w^4$, and all coefficients have the value $0$. So $u = \overline{a_1\varepsilon}$ and $v = \overline{a_2\varepsilon^3}$ are not $0$. In characteristic $2$, $P' = 1$, so $P$ is separable. The differences of its roots are the roots of the additive separable polynomial $vy^4 + uy^2 + y$, which form a subgroup of order $4$. The last claim is Proposition 9.14.5, part 2. $\square$

The boundary cases are similar. For example, if $\alpha_1 = -\mu$ and $\alpha_2 > -3\mu$, then the first segment contains the points with $e = 0, 1, 2$, $N = 2$ and $\delta = \mu$ (Exercise 9). In cases 2 and 3 the closest cluster has one residue class of size $4$ or $2$, as Corollary 9.14.4 requires on (O1-W). In case 4 the residues of the closest cluster form an affine $\mathbb{F}_2$-space. This is the shape that the strategy after Question 9.13.13 expects.

### Approximants of bounded degree

The polynomials of degree one in Example 9.14.7 cannot approximate $t$ well. This is a general fact. An element of bounded degree over a complete field stays at a bounded distance from a transcendental element. The proof uses the equivalence of norms.

**Lemma 9.14.9 (bounded degree gives bounded depth).** Let $L \subseteq \mathbb{M}$ be a complete subfield with a nontrivial valuation, let $\tau \in \mathbb{M}$ be transcendental over $L$, and let $d \ge 1$. Then
$$\sup\{\nu(\tau - a) : a \in L^{ac},\ [L(a) : L] \le d\} < \infty.$$

Status: a result of this project. It was found and proved by the referee reading of the round 9 research notes. We expect that it is known, but we give no reference. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Suppose that the supremum is $\infty$. Then there are $a_n \in L^{ac}$ with $\nu(\tau - a_n) \to \infty$ whose minimal polynomials $h_n$ over $L$ all have one degree $d' \le d$. The element $\tau$ is not $0$, so we may assume $\nu(\tau - a_n) > \nu(\tau)$ for each $n$. Then $\nu(a_n) = \nu(\tau)$. The field $L$ is henselian, so all roots of $h_n$ in $\mathbb{M}$ have the value $\nu(\tau)$. Write $h_n(\tau) = \prod_j(\tau - a_{n,j})$ over the $d'$ roots, with multiplicity, and with $a_{n,1} = a_n$. The factor for $a_n$ has the value $\nu(\tau - a_n)$, and each other factor has a value at least $\nu(\tau)$. So
$$\nu(h_n(\tau)) \ge \nu(\tau - a_n) + (d' - 1)\nu(\tau) \to \infty.$$
Write $h_n = X^{d'} + q_n$ with $q_n \in L[X]_{<d'}$, the space of polynomials of degree less than $d'$. Then $q_n(\tau) - q_{n'}(\tau) = h_n(\tau) - h_{n'}(\tau)$ tends to $0$ as $n, n' \to \infty$. Put $|y| = e^{-\nu(y)}$. The map $q \mapsto |q(\tau)|$ is a norm on $L[X]_{<d'}$, because $\tau$ is transcendental. By the equivalence of norms [Kuh-book], the coefficients of the $q_n$ form Cauchy sequences in $L$. Since $L$ is complete, $q_n \to q$ coefficientwise for some $q \in L[X]_{<d'}$. Put $h = X^{d'} + q$. Evaluation at $\tau$ is continuous, so $h(\tau) = \lim h_n(\tau) = 0$. The polynomial $h$ is monic, so $\tau$ is algebraic over $L$. This is false. $\square$

**Corollary 9.14.10 (degrees and Krasner numbers along approximants).** Keep the local setting.

1. Let $a_n \in L^{ac}$ with $\nu(t - a_n) \to \infty$. Then $[L(a_n) : L] \to \infty$. Let $R_n \in L(Y)$ with $\mu_{R_n} \to \infty$, and let $\beta_n$ be a root of $g_{R_n}$ with $\nu(t - \beta_n) = \delta_{R_n}$. Then $[L(\beta_n) : L] \to \infty$ and $\deg g_{R_n} \to \infty$.
2. Let $a_n \in \mathbb{M}$ be separable algebraic over $L$ with $\nu(t - a_n) \to \infty$. Then $\kappa_L(a_n) \to \infty$.
3. Let $a \in \mathbb{M} \setminus L$ be separable algebraic over $L$. Then $\operatorname{dist}(a, L) \le \kappa_L(a)$.

Status: part 1 is a result of this project. Parts 2 and 3 are standard consequences of Krasner's lemma. They were stated by the referee reading of the round 9 research notes. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) If $[L(a_n) : L] \le d$ for infinitely many $n$, Lemma 9.14.9 bounds $\nu(t - a_n)$ for these $n$. This contradicts $\nu(t - a_n) \to \infty$. By Lemma 9.14.1, part 3, $\nu(t - \beta_n) = \delta_{R_n} \ge \mu_{R_n} \to \infty$, so $[L(\beta_n) : L] \to \infty$. Also $[L(\beta_n) : L] \le \deg g_{R_n}$.

(2) Suppose that $\kappa_L(a_n) \le K$ for infinitely many $n$. Drop the other $n$, and drop the $n$ with $\nu(t - a_n) \le K$. For any two remaining indices $n, n'$ we get $\nu(a_n - a_{n'}) > K$, since both $a_n$ and $a_{n'}$ are within $\nu > K$ of $t$. Krasner's lemma gives $L(a_n) \subseteq L(a_{n'})$, because $\nu(a_{n'} - a_n) > \kappa_L(a_n)$, and in the same way $L(a_{n'}) \subseteq L(a_n)$. So all $a_n$ lie in one finite extension $L(a_{n_0})$, and their degrees over $L$ are bounded. This contradicts part 1.

(3) Let $c \in L$ with $\nu(a - c) > \kappa_L(a)$. Krasner's lemma gives $L(a) \subseteq L(c) = L$, which is false. So $\nu(a - c) \le \kappa_L(a)$ for each $c \in L$. $\square$

Part 1 says that the strategy after Question 9.13.13 must use $R$ of unbounded degree. In particular, $t$ is never a limit of elements $a + bt^p$ with $a, b \in L$. Exercise 5 gives a direct proof of this special case.

### Nested discs, and why powers of $p$ do not help

Theorem 9.13.1 shows that towers of additive equations with values in $\mathbb{Z}^m$ are rigid, because $\bigcap_jp^j\mathbb{Z}^m = 0$. One may hope for the same effect here. On (O1-W, disc) each deep normal form has a closest cluster whose size is divisible by $p$, and its radius has a denominator $pi$. We show that the closest discs can be chosen nested. Then we explain why this hope fails.

**Lemma 9.14.11 (nested closest discs).** Keep the local setting, and let $D$ be not bounded.

1. There are $R_n \in L(Y)$ with $\mu_{R_n} > n$ and $\mu_{R_{n+1}} > \delta_{R_n}$ for each $n$. For such $R_n$ the sequence $\delta_{R_n}$ is strictly increasing with the limit $\infty$, and the discs $\mathcal{D}_n = \{y \in \mathbb{M} : \nu(y - t) \ge \delta_{R_n}\}$ strictly decrease.
2. Let $t$ be not Krasner approximable with the bound $B$. Then each $n$ with $\mu_{R_n} > B$ has $N_{R_n} = pi_n$ with $i_n \ge 1$, and $\delta_{R_n} \in \frac{1}{pi_n}\Gamma_t$.
3. Each $a \in \mathbb{M}$ with $\nu(t - a) > \lambda_L$ has $\operatorname{dist}(a, L) = \lambda_L$. In the situation of part 2, let $\delta_{R_n} > \max(B, \lambda_L)$, and let $\beta_n$ be a root of $g_{R_n}$ with $\nu(t - \beta_n) = \delta_{R_n}$. Then
$$\lambda_L = \operatorname{dist}(\beta_n, L) < \delta_{R_n} \le \kappa_L(\beta_n).$$

Status: a result of this project. The proof is elementary. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) By Lemma 9.14.1, part 4, $\sup_R\mu_R = \infty$. Each $\delta_R$ is finite, because $g_R(t) \ne 0$. So we can choose the $R_n$ one after the other. Then $\delta_{R_{n+1}} \ge \mu_{R_{n+1}} > \delta_{R_n}$, and $\delta_{R_n} \ge \mu_{R_n} > n$. So $\mathcal{D}_{n+1} \subseteq \mathcal{D}_n$, and a closest root of $g_{R_n}$ lies in $\mathcal{D}_n$ and not in $\mathcal{D}_{n+1}$.

(2) This is Corollary 9.14.4, part 2.

(3) Let $c \in L$. Then $\nu(t - c) \le \lambda_L < \nu(t - a)$, so $\nu(a - c) = \nu(t - c)$. Take the supremum over $c \in L$. For $a = \beta_n$, Corollary 9.14.4, part 3, gives $\delta_{R_n} \le \kappa_L(\beta_n)$. $\square$

**Remark 9.14.12 (what Lemma 9.14.11 does not show).**

1. *The inequality does not separate the classes.* The inequality $\operatorname{dist}(\beta_n, L) < \kappa_L(\beta_n)$ of Lemma 9.14.11, part 3, has the shape of the rank one description of a dependent Artin-Schreier defect in [Kuh10b]. But it holds in (O1-K) too. Let $t$ be Krasner approximable with approximants $a_n$. For large $n$ we have $\nu(t - a_n) > \lambda_L$, so $a_n \notin L$, and Lemma 9.14.11, part 3, and Corollary 9.14.10, parts 2 and 3, give $\operatorname{dist}(a_n, L) = \lambda_L \le \kappa_L(a_n)$ and $\kappa_L(a_n) \to \infty$. So the gap between $\kappa_L$ and the distance to $L$ tends to $\infty$ in both classes. Also $L(\beta_n)/L$ need not have degree $p$, and we do not know that it is immediate or a defect extension. We draw no conclusion about dependent defect from Lemma 9.14.11.
2. *Why Theorem 9.13.1 does not apply.* The proof of Theorem 9.13.1 needs the elements whose values it iterates to lie in one valued field $V$ whose value group $\Delta$ satisfies (V1), $\bigcap_jp^j\Delta = 0$. In Lemma 9.14.11 the values that lie in $\Gamma_t$ are $\mu_{R_n}$, $\nu(c_0^{(n)})$ and $\nu(G_{i_n}^{(n)})$. The radii $\delta_{R_n}$ are distances to closest roots $\beta_n$. On (O1-W) these roots have $\kappa_L(\beta_n) \ge \nu(t - \beta_n)$, so Lemma 9.11.1 does not put them into $\hat F$. The radii lie in $\frac{1}{pi_n}\Gamma_t \subseteq \mathbb{Q} \otimes \Gamma_t$. In $\mathbb{Q} \otimes \Gamma_t$ each element is divisible by each power of $p$, so (V1) fails there, and a new denominator $pi_n$ at each stage costs nothing. Example 9.14.7 shows that one stage alone is consistent with values in $\Gamma_t$. So an obstruction, if there is one, must come from the way the stages fit together. We have no such argument.

Status: a remark. Part 1 uses Corollary 9.14.10, and it was found by the referee reading of the round 9 research notes.

This statement is not in Lean.

### Discontinuity and Kähler differentials

Cutkosky, Kuhlmann and Rzepka [CKR25] characterize independent defect [KR23] in a Galois extension of degree $p$ by the vanishing of the Kähler differentials of the valuation rings. One may ask for a similar description of the discontinuity of $D$. The next lemma gives one. Its direction is opposite to that of [CKR25]: discontinuity makes the module of differentials as large as possible.

**Lemma 9.14.13 (discontinuity and differentials).** Keep the local setting. Let $\mathcal{O}$ be the valuation ring of $\nu$ on $L(t)$, and let $\mathcal{O}_L$ be that of $L$. Since $t$ is transcendental, $\Omega_{L(t)/L} = L(t)\,dt$. Let $\Lambda \subseteq L(t)\,dt$ be the image of the natural map $\Omega_{\mathcal{O}/\mathcal{O}_L} \to \Omega_{L(t)/L}$.

1. $\Lambda$ is isomorphic to the quotient of $\Omega_{\mathcal{O}/\mathcal{O}_L}$ by its torsion submodule, and
$$\Lambda = \Big\{\sum_ja_jD(y_j) : a_j, y_j \in \mathcal{O}\Big\}\,dt.$$
2. Let $D$ be bounded with the constant $K$. Then $\Lambda \subseteq \{f\,dt : \nu(f) \ge -K\}$ and $\Lambda \ne 0$. For each $a \in \mathcal{O}$ with $\nu(a) > 0$ we have $a\Lambda \ne \Lambda$ and $\bigcap_na^n\Lambda = 0$. So the $a$-adic completion of $\Lambda$ is not $0$.
3. Let $D$ be not bounded. Then $\Lambda = L(t)\,dt$. So $a\Lambda = \Lambda$ for each $a \in \mathcal{O}$ with $\nu(a) > 0$, and the $a$-adic completion of $\Lambda$ is $0$.

So $D$ is bounded if and only if $\Lambda \ne L(t)\,dt$, and if and only if $a\Lambda \ne \Lambda$ for one, or for each, $a \in \mathcal{O}$ with $\nu(a) > 0$.

Status: a result of this project. It was found and proved by the referee reading of the round 9 research notes, and it closes a gap in those notes. The proof is elementary. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The field $L(t)$ is the localization of $\mathcal{O}$ at its nonzero elements, and $L$ is a localization of $\mathcal{O}_L$. Kähler differentials commute with localization, so $\Omega_{\mathcal{O}/\mathcal{O}_L} \otimes_{\mathcal{O}}L(t) = \Omega_{L(t)/L}$. The kernel of the map $M \to M \otimes_{\mathcal{O}}L(t)$ for an $\mathcal{O}$-module $M$ is the torsion submodule of $M$. The module $\Omega_{\mathcal{O}/\mathcal{O}_L}$ is generated by the $dy$ with $y \in \mathcal{O}$, and in $\Omega_{L(t)/L}$ we have $dy = D(y)\,dt$, since $D$ is the $L$-derivation with $Dt = 1$.

(2) Each $y \in \mathcal{O}$ has $\nu(Dy) \ge \nu(y) - K \ge -K$. The set $\{f\,dt : \nu(f) \ge -K\}$ is an $\mathcal{O}$-module, so it contains $\Lambda$. Choose $c \in L^\times$ with $\nu(c) \ge -\nu(t)$. Then $ct \in \mathcal{O}$ and $D(ct) = c \ne 0$, so $\Lambda \ne 0$. For $\nu(a) > 0$ we get $a^n\Lambda \subseteq \{f\,dt : \nu(f) \ge n\nu(a) - K\}$, so $\bigcap_na^n\Lambda = 0$. If $a\Lambda = \Lambda$, then $\Lambda = a^n\Lambda$ for each $n$, so $\Lambda = 0$, which is false. The kernel of the map from $\Lambda$ to its $a$-adic completion is $\bigcap_na^n\Lambda = 0$, and $\Lambda \ne 0$.

(3) First, $\Lambda = L(t)\,dt$ as soon as the values $\nu(f)$ for $f\,dt \in \Lambda$ are not bounded below. Indeed, for $f' \ne 0$ choose $f\,dt \in \Lambda$ with $\nu(f) \le \nu(f')$. Then $f'/f \in \mathcal{O}$, and $f'\,dt = (f'/f)f\,dt \in \Lambda$. Now fix $\pi \in L$ with $\gamma_1 = \nu(\pi) > 0$. Let $K$ be real. Since $D$ is not bounded, there is $y \in L(t)^\times$ with $\nu(Dy) < \nu(y) - K$. Choose $n \in \mathbb{Z}$ with $0 \le \nu(y) + n\gamma_1 < \gamma_1$, and put $y' = \pi^ny$. Then $y' \in \mathcal{O}$, and $D(y') = \pi^nD(y)$ has the value $\nu(Dy) + n\gamma_1 < \nu(y') - K < \gamma_1 - K$. So $\Lambda$ has elements of arbitrarily small value. Then $a\Lambda = aL(t)\,dt = \Lambda$, so $\Lambda/a^n\Lambda = 0$ for each $n$. $\square$

In the referee report the unbounded case is described by the vanishing of the separated completion for the maximal ideal $\mathfrak{m}$ of $\mathcal{O}$. We use principal ideals $a\mathcal{O}$ instead. When $\Gamma_t$ is dense in $\mathbb{R}$, an $\mathcal{O}$-module such as $\{f\,dt : \nu(f) > -K\}$ is equal to $\mathfrak{m}$ times itself. So we do not claim that $\mathfrak{m}\Lambda = \Lambda$ holds only in the unbounded case. In [CKR25] the extension is finite, the differentials of the fields vanish, and only torsion is measured. Here $\Omega_{L(t)/L}$ has rank one. We do not transfer their equivalence to our setting.

### Key polynomials

The normal forms $g_R$ are special polynomials. The theory of key polynomials for the valuation $f \mapsto \nu(f(t))$ on $L[X]$ treats the closest roots of all polynomials at once, in a coherent sequence. It goes back to MacLane and Vaquié, and we use the form of Novacoski and Spivakovsky [NS18]. We give the definitions in the form we need, and we express Krasner approximability in these terms.

For $f \in L[X]$ of degree at least $1$ let $\delta_f = \max\{\nu(t - \alpha) : \alpha \in \mathbb{M}, f(\alpha) = 0\}$, and let $N_f$ be the number of roots $\alpha$ with $\nu(t - \alpha) = \delta_f$, counted with multiplicity. For $f$ monic, separable and irreducible, $\delta_f$ is the number of Theorem 9.13.8, and $N_f = r_f$. Let $I(f)$ be the set of $e \ge 1$ with $(\nu(f(t)) - \nu(f^{[e]}(t)))/e = \delta_f$.

**Lemma 9.14.14 (the invariant $\delta_f$).** Keep the local setting, and let $f \in L[X]$ have degree at least $1$. Then
$$\delta_f = \max_{e \ge 1}\frac{\nu(f(t)) - \nu(f^{[e]}(t))}{e}.$$
The set $I(f)$ is the set of $e \ge 1$ such that $(e, \nu(f^{[e]}(t)))$ lies on the first segment of the Newton polygon of $f(t + z)$, and $\max I(f) = N_f$. Also $1 \in I(f)$ if and only if $\nu(f(t)) - \nu(f'(t)) = \delta_f$. For $f = g_R$ we get $\delta_f = \delta_R$ and $N_f = N_R$.

Status: standard. It is the theory of Newton polygons.

This statement is not in Lean.

*Proof.* We have $f(t + z) = \sum_ef^{[e]}(t)z^e$ and $f(t) \ne 0$. The argument of Theorem 9.14.3, part 1, applies to any such $f$: the first slope is $-\delta_f$, it is the least slope $(\nu(f^{[e]}(t)) - \nu(f(t)))/e$, and the first segment ends at $N_f$. The points on the line of the first segment are exactly the $e$ that attain the maximum, and none of them lies beyond $N_f$. Finally $f^{[1]} = f'$. $\square$

The number $\delta_f$ is the invariant that [NS18] writes $\varepsilon(f)$, and $I(f)$ is the set of indices where it is attained. We write $\delta_f$ to avoid a clash with the element $\varepsilon_R$.

**Definition 9.14.15 (key polynomial).** A monic polynomial $Q \in L[X]$ of degree at least $1$ is a *key polynomial* of $t$ over $L$ if each $f \in L[X]$ with $1 \le \deg f < \deg Q$ has $\delta_f < \delta_Q$.

Status: a definition. It is the definition of [NS18] for the valuation $f \mapsto \nu(f(t))$, written with Lemma 9.14.14.

This statement is not in Lean.

**Theorem 9.14.16 (Krasner approximants and key polynomials).** Keep the local setting.

1. Each key polynomial $Q$ is irreducible. If $I(Q) = \{1\}$, then $Q$ is separable, it has exactly one root $\alpha$ with $\nu(t - \alpha) = \delta_Q$, and $\nu(t - \alpha) > \kappa_L(\alpha)$.
2. $t$ is Krasner approximable over $L$ if and only if for each real $B$ there is a key polynomial $Q$ with $\delta_Q > B$ and $I(Q) = \{1\}$.
3. Let $t$ be not Krasner approximable with the bound $B$. Then each key polynomial $Q$ with $\delta_Q > B$ has $p \mid \max I(Q)$. In particular $\max I(Q) \ge p$.

Status: a result of this project. Parts 1 and 2 were found and proved by the referee reading of the round 9 research notes. Part 3 is the form of Corollary 9.14.4, part 1, for key polynomials. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Let $Q = Q_1Q_2$ with $Q_1, Q_2 \in L[X]$ of positive degree. The roots of $Q$ are those of $Q_1$ and of $Q_2$, so $\delta_Q = \max(\delta_{Q_1}, \delta_{Q_2})$. Both $Q_i$ have degrees between $1$ and $\deg Q - 1$, so $\delta_{Q_i} < \delta_Q$ for both. This is false, so $Q$ is irreducible. Let $I(Q) = \{1\}$. Then $\nu(Q'(t))$ is finite, so $Q' \ne 0$, and the irreducible $Q$ is separable. By Lemma 9.14.14, $N_Q = \max I(Q) = 1$, so $Q$ has exactly one root $\alpha$ with $\nu(t - \alpha) = \delta_Q$. Theorem 9.13.8, part 4, gives $\nu(t - \alpha) > \kappa_L(\alpha)$.

(2) If such $Q$ exist for each $B$, part 1 gives separable $\alpha$ with $\nu(t - \alpha) = \delta_Q > \kappa_L(\alpha)$ and $\delta_Q > B$. So $t$ is Krasner approximable. Conversely, let $t$ be Krasner approximable, and let $B$ be real. Choose a separable $a$ with $\gamma = \nu(t - a) > B$ and $\gamma > \kappa_L(a)$. Let $h$ be the minimal polynomial of $a$, so $\delta_h \ge \gamma$. Let $Q$ be a monic polynomial of least degree with $\delta_Q \ge \gamma$. Each $f$ with $1 \le \deg f < \deg Q$ has $\delta_f < \gamma \le \delta_Q$, so $Q$ is a key polynomial, and $\deg Q \le \deg h$. Let $\alpha$ be a root of $Q$ with $\nu(t - \alpha) = \delta_Q$. Then $\nu(a - \alpha) \ge \min(\nu(a - t), \nu(t - \alpha)) \ge \gamma > \kappa_L(a)$. Krasner's lemma gives $L(a) \subseteq L(\alpha)$. So $\deg h = [L(a) : L] \le [L(\alpha) : L] \le \deg Q \le \deg h$. Hence $L(a) = L(\alpha)$, and $Q$ is the minimal polynomial of $\alpha$, so $\alpha$ is separable. Let $\sigma$ be an $L$-embedding of $L(\alpha)$ into $\mathbb{M}$ with $\sigma\alpha \ne \alpha$. Then $\sigma a \ne a$, because $L(a) = L(\alpha)$. Write $\alpha = a + e$. Then $\nu(e) \ge \gamma$ and $\nu(\sigma e) = \nu(e)$, so $\nu(\sigma e - e) \ge \gamma$. Also $\nu(\sigma a - a) \le \kappa_L(a) < \gamma$. So $\nu(\alpha - \sigma\alpha) = \nu(a - \sigma a) < \gamma \le \nu(t - \alpha)$. Hence $\kappa_L(\alpha) < \nu(t - \alpha)$. By Theorem 9.13.8, part 4, $\alpha$ is the only root of $Q$ with $\nu(t - \alpha) = \delta_Q$. So $N_Q = 1$, and $I(Q) = \{1\}$ by Lemma 9.14.14. Also $\delta_Q \ge \gamma > B$.

(3) Let $Q$ be a key polynomial with $\delta_Q > B$. By part 1 it is irreducible. If $Q$ is not separable, then $Q = Q_s(X^{p^j})$ with $j \ge 1$ and $Q_s$ separable, and each root of $Q$ has the multiplicity $p^j$. So $p \mid N_Q$. If $Q$ is separable, then $N_Q = r_Q$. If $p \nmid r_Q$, Theorem 9.13.8, part 3, gives a separable $c_Q$ with $\nu(t - c_Q) \ge \delta_Q > B$ and $\kappa_L(c_Q) < \nu(t - c_Q)$. This contradicts the bound. So $p \mid N_Q = \max I(Q)$ in both cases. $\square$

**Remark 9.14.17 (a dictionary, corrected).**

1. In the notation of [NS18], $\delta_g = \varepsilon(g)$ and $N_g = \max I(g)$. A Krasner approximant at the depth $\delta$ corresponds to $I = \{1\}$: for key polynomials by Theorem 9.14.16, and for the normal forms by Theorem 9.14.3, part 2. The weaker condition $1 \in I(g)$ only says that $\nu(g(t)) - \nu(g'(t)) = \delta_g$, and for $g = g_R$ that $\delta_R = \mu_R$. In case 2 of Example 9.14.7 we have $I(g) = \{1, p\}$, and if $\mu > \lambda_L$, then no root of $g$ is a Krasner approximant.
2. Nart [Nart] cites a result of [NS18] as Proposition 2.4: for a key polynomial $Q$, the elements of $I(Q)$ are powers of $p$. We have not checked this result in the text of [NS18], and we use it nowhere. It is false for polynomials that are not key polynomials. For $p = 2$, $f = X^3 - 1$ and $\nu(t) > 0$ we get $I(f) = \{3\}$ (Exercise 2). For the normal forms, $I(g_R) \subseteq \{e : e \equiv 0, 1 \pmod p\}$ comes from the shape of $g_R$ alone. It does not use [NS18].
3. We do not know whether the $g_R$, or their irreducible factors, are key polynomials. If the result of part 2 holds, then Theorem 9.14.16, part 3, sharpens to this: if $t$ is not Krasner approximable with the bound $B$, each key polynomial $Q$ with $\delta_Q > B$ has $\max I(Q) = p^j$ with $j \ge 1$.

Status: a remark.

This statement is not in Lean.

### The local question

Corollary 9.13.11 and the results of this section say what a field of (O1-W, disc) looks like near $t_1$. All of it is local. So one can ask whether a complete field of the same shape can carry such an element $t$ at all. A yes would show that a proof that (O1-W, disc) is empty must use the global data of T5. A no would show that (O1-W, disc) is empty.

**Remark 9.14.18 (what a local example must satisfy).** Keep the local setting. Let $D$ be not bounded, and let $t$ be not Krasner approximable with the bound $B$.

1. $\lambda_L < \infty$ and $\operatorname{dist}(t, L^{sep}) = \infty$ (Corollary 9.14.2).
2. Along each sequence $R_n$ with $\mu_{R_n} \to \infty$ we have $\deg g_{R_n} \to \infty$ (Corollary 9.14.10, part 1). For large $n$, $N_{R_n} = pi_n$ and $\nu(G_{i_n}/c_0) \le -(pi_n - 1)\mu_{R_n}$ (Corollary 9.14.6, part 3).
3. For $\mu_R > B$, each factor $f$ of $g_R$ that meets the closest cluster has $p \mid r_f$ (Corollary 9.14.4). Each key polynomial $Q$ with $\delta_Q > B$ has $p \mid \max I(Q)$ (Theorem 9.14.16, part 3).
4. A sufficient condition. Let $\widehat{L(t)}$ be the closure of $L(t)$ in $\mathbb{M}$, and let $S$ be the set of its elements that are separable algebraic over $L$. If $S$ is not dense in $\widehat{L(t)}$, then $t$ is not Krasner approximable over $L$.
5. In the T5 setting, put $\lambda = \operatorname{dist}(t_1, L)$. The approximation type of $t_1$ over $L$ is algebraic, its least degree is $p^k$ with $k \ge 1$, and $L$ is not algebraically maximal (Theorem 9.13.12). Each $a \in \mathbb{M}$ algebraic over $L$ with $\nu(t_1 - a) > \lambda$ has $[L(a) : L] \ge p^k$.

Status: a remark. Parts 1 to 3 collect results of this section. Part 4 is the argument of Proposition 9.11.14, part 1, in local form, and it is not new. Part 5 follows from Theorem 9.13.12 and its proof.

This statement is not in Lean.

*Proof of parts 4 and 5.* (4) Let $a$ be separable algebraic over $L$ with $\nu(t - a) > \kappa_L(a)$. Lemma 9.11.1, with the complete field $N = \widehat{L(t)}$, which contains $L$ and $t$, gives $a \in N$, so $a \in S$. So if $t$ is Krasner approximable, then $t$ lies in the closure of $S$. The set $S$ is a field, so its closure is a field. It contains $L$ and $t$, so it contains $\widehat{L(t)}$, and $S$ is dense in $\widehat{L(t)}$.

(5) Let $(c_n)$ and $Q$ be as in Theorem 9.13.12, with $\deg Q = p^k$. Let $a$ be algebraic over $L$ with $\nu(t_1 - a) > \lambda$, and let $h$ be its minimal polynomial over $L$. The proof of Theorem 9.13.12, part 1, shows that $\nu(c_n - a) = \gamma_n$ for each $n$, and that then $\nu(h(c_n))$ is eventually strictly increasing. By the choice of $Q$, $\deg h \ge \deg Q = p^k$. $\square$

**Question 9.14.19 (the local question).** Let $m \ge 2$. Is there a complete subfield $L \subseteq \mathbb{M}$ and an element $t \in \mathbb{M}$ with these properties?

1. The value group of $L$ is isomorphic to $\mathbb{Z}^m$, the residue field of $L$ is algebraically closed, and $[L : L^p] = p^{m+1}$.
2. $t$ is transcendental over $L$, and $L(t)/L$ is immediate.
3. $t$ lies in the closure of $L(t^p)$.
4. $t$ is not Krasner approximable over $L$.

Status: open.

This statement is not in Lean.

A field $F$ of (O1-W, disc) gives a yes, with $L = L_{t_2}$ and $t = t_1$. Indeed $L$ is complete with the value group $\Gamma \cong \mathbb{Z}^m$ and $m \ge 2$, its residue field is $k$, and $[L : L^p] = p^{m+1}$ (T5 setting). The element $t_1$ is transcendental over $L$, and $L(t_1)/L$ is immediate (T5 setting). It lies in the closure of $L(t_1^p)$ by Lemma 9.13.6, part 3, and it is not Krasner approximable by the definition of (O1-W). So a no would make (O1-W, disc) empty. Then, by Corollary 9.13.11, part 1, each field of (O) with $\partial_1$ not continuous would lie in (O1-K). Relative to [Du, Proposition 1.5], FIN at $k(x, t_2)$ would then remove the discontinuous part of (O) (Proposition 9.11.14, part 5). A yes would not give a field of (O). It would show that the local data alone do not empty (O1-W, disc).

*A strategy: key polynomials and an Artin-Schreier equality tower.* We state a plan, and we prove none of its steps. It comes from the referee report on the round 9 research notes. Theorem 9.14.3 and Example 9.14.7 show that one normal form carries no obstruction. An obstruction, if there is one, lies in the way the stages fit together. The theory of key polynomials is a theory of such coherent sequences of closest clusters, and it works over any complete field of rank one. The plan has four steps.

1. Literature. Read [NS18], and in particular the result that Nart cites as Proposition 2.4, to see exactly when $I(Q)$ consists of powers of $p$. Then read Novacoski [Nov] and Novacoski and Spivakovsky [NS-K] for the way dependent and independent defect are read off minimal limit key polynomials in rank one, and Nart [Nart].
2. Discontinuity through key polynomials. Prove that $D$ is bounded if and only if $\nu(Q(t)) - \nu(Q'(t))$ is bounded above over the key polynomials $Q$. One direction is immediate: if $D$ is bounded with the constant $K$, then $\nu(f'(t)) \ge \nu(f(t)) - K$ for each $f \in L[X]$, because $D(f(t)) = f'(t)$. For the other direction, expand $f = \sum_jf_jQ^j$ with $\deg f_j < \deg Q$, and use $D(f(t)) = \sum_j\big(D(f_j(t))Q(t)^j + jf_j(t)Q(t)^{j-1}Q'(t)\big)$ with the orthogonality of such expansions for the truncated valuation of $Q$. By Lemma 9.14.14, $\nu(Q(t)) - \nu(Q'(t)) = \delta_Q$ exactly when $1 \in I(Q)$. The expected result is this: $t$ is as in (O1-W, disc) if and only if, for cofinally many key polynomials, $\nu(Q(t)) - \nu(Q'(t)) \to \infty$ while $\max I(Q) \ge p$. The model case is case 2 of Example 9.14.7, with $I = \{1, p\}$.
3. A local construction. Take for $L$, for example, the completion of $k(s_1, \dots, s_{m+1})$ for a valuation with $\nu(s_1), \dots, \nu(s_{m+1})$ linearly independent over $\mathbb{Q}$, or a field with the value group $\mathbb{Z}^m$ and $[L : L^p] = p^{m+1}$, which is closer to T5. By the augmentation of MacLane and Vaquié, build a valuation on $L[X]$ with trivial support, with all augmentation values in the value group of $L$ and trivial residue extensions, so that $L(t)/L$ will be immediate. Its key polynomials $Q_n$ should have the degree $p^n$, an Artin-Schreier equality cluster with $I(Q_n) = \{1, p\}$ and residues on an affine $\mathbb{F}_p$-line, and $\delta_{Q_n} \to \infty$. Realize the valuation as $f \mapsto \nu(f(t))$ with $t \in \mathbb{M}$ a limit of closest roots of the $Q_n$. Then check discontinuity by step 2, the failure of Krasner approximability by Theorem 9.14.16, which needs that the $Q_n$ are all the key polynomials beyond some degree, and immediacy. The construction may break at one place: the Artin-Schreier spacing $-\nu(b_n)/(p - 1)$ must be $\delta_{Q_n}$, while $\nu(Q_n(t))$ and all intermediate values must lie in the value group. This is where the group $\mathbb{Z}^m$ can enter, as in Theorem 9.13.1.
4. Decision. If step 3 succeeds, Question 9.14.19 has a yes, and a proof that (O1-W, disc) is empty must use the global data. If step 3 fails for a reason that persists in every augmentation sequence with values in the value group, this reason is a proof that, over a complete field of rank one with the value group $\mathbb{Z}^m$, discontinuity implies Krasner approximability. That gives (O1-W, disc) $= \emptyset$, and with Proposition 9.11.14, part 5, it reduces the discontinuous part of (O) to FIN at $k(x, t_2)$.

The global data that a proof could use are these: the value group $\Gamma \cong \mathbb{Z}^m$; the $p$-basis $(x, t_2)$ of $L_{t_2}$ with $[L_{t_2} : L_{t_2}^p] = p^{m+1}$ (Lemma 9.10.1, part 3); the defect formula of Corollary 9.12.4; the swap symmetry of Theorem 9.11.10; and the fact that $F$ is finitely generated over $k$.

### Exercises

1. Let $R = A/C$ be as in Lemma 9.14.1. Show that $C(X^p) = g_R'$ and $A(X^p) = Xg_R' - g_R$, so $g_R$ determines $A$ and $C$. For $R = Y^2/(1 + Y)$ show that $\deg g_R = 2p$. Hint: differentiate $g_R$, and use part 1 of the lemma.
2. Let $p = 2$, let $\nu(t) > 0$, and let $f = X^3 - 1$. Show that $I(f) = \{3\}$ and $\delta_f = 0$. Show that $f$ is not a key polynomial of $t$. Hint: $f(t + z) = (t^3 - 1) + t^2z + tz^2 + z^3$ in characteristic $2$. For the second claim, $f$ is reducible, and $X - 1$ has $\delta_{X - 1} = 0$.
3. Let $p = 3$, and take case 2 of Example 9.14.7. Show that the three roots of $P(w) = 1 + w - vw^3$ have the sum of inverses $-1$. Compare with Proposition 9.14.5, part 4, for $d = \varepsilon$. Hint: $-P'(0) = -1$.
4. Let $P \in k_{\mathbb{M}}[w]$ with $P(0) = 1$, and let $\rho_1, \dots, \rho_N$ be its roots with multiplicity. Show that $P(w) = \prod_j(1 - w/\rho_j)$ and $-P'(0) = \sum_j1/\rho_j$. Hint: compare leading coefficients and constant terms.
5. Keep the local setting. Show that $L + Lt^p$ is a closed subset of $\mathbb{M}$ that does not contain $t$. Conclude that $\nu(t - a - bt^p)$ is bounded for $a, b \in L$, without Lemma 9.14.9. Hint: a finite dimensional subspace of a normed space over a complete field is complete [Kuh-book]. If $t = a + bt^p$, then $t$ is algebraic over $L$.
6. Let $Q$ be a key polynomial of $t$ with $I(Q) = \{1\}$, and let $\alpha$ be its root with $\nu(t - \alpha) = \delta_Q$. Show directly that $Q$ is separable and irreducible, and that $\nu(\alpha - \sigma\alpha) = \nu(t - \sigma\alpha) < \nu(t - \alpha)$ for each conjugate $\sigma\alpha \ne \alpha$. Hint: Lemma 9.14.14 gives $N_Q = 1$.
7. In case 2 of Example 9.14.8, show directly that each $y \in W \setminus \{0\}$ has $\nu(y) > \delta$. Hint: the nonzero elements of $W$ are the roots of $1 + a_1y + a_2y^3$. Treat the cases $\alpha_1 \ge \alpha_2/3$ and $\alpha_1 < \alpha_2/3$ apart, and use the Newton polygon of this polynomial. In the first case all roots have the value $-\alpha_2/3$. In the second case one root has the value $-\alpha_1$ and two roots have the value $(\alpha_1 - \alpha_2)/2$.
8. Let $\Gamma_t$ be dense in $\mathbb{R}$, let $\mathfrak{m}$ be the maximal ideal of $\mathcal{O}$, and let $K$ be real. Show that the $\mathcal{O}$-module $E = \{f\,dt : \nu(f) > -K\}$ satisfies $\mathfrak{m}E = E$. Conclude that the equality $\mathfrak{m}\Lambda = \Lambda$ alone does not show that $D$ is not bounded, if $\Lambda$ is of this form. Hint: for $\nu(f) > -K$ choose $a \in \mathcal{O}$ with $0 < \nu(a) < \nu(f) + K$, and write $f = a(f/a)$.
9. In Example 9.14.8, let $\alpha_1 = -\mu$ and $\alpha_2 > -3\mu$. Show that $I(g) = \{1, 2\}$, $N = 2$ and $\delta = \mu$. With $d = \varepsilon$, show that $P = 1 + w + uw^2$ with $u = \overline{a_1\varepsilon} \ne 0$, and that $P$ is separable. Conclude that the two closest roots of $g$ have different residues, and that their difference has the value $\delta$. Hint: the points with $e = 0, 1, 2$ lie on a line of slope $-\mu$, and $(4, \alpha_2)$ lies above it. In characteristic $2$, $P' = 1$.

### What this section does not prove

- It does not decide whether (O1-W, disc) or (O1-K) is empty, and it gives no field in (O).
- It does not answer Question 9.14.19.
- It does not prove that the shape of case 4 of Example 9.14.8, or any shape with $\delta_R > \mu_R$, occurs at unbounded depth for one $t$.
- It does not prove that the $g_R$ or their factors are key polynomials, and it does not check or use the result of [NS18] that Nart cites as Proposition 2.4.
- It proves nothing about dependent defect. Lemma 9.14.11 is not a statement about defect.
- It does not prove any step of the strategy after Question 9.14.19.
- It does not prove M on any class of cell 4, FIN of Question 9.7.4 at any base, $\mathrm{Res}(p, 4)$, or local uniformization in characteristic $p$ in dimension 4 or more.

### Status

- Lemma 9.14.1, Corollary 9.14.2, Theorem 9.14.3, Corollary 9.14.4, Proposition 9.14.5, Corollary 9.14.6, Lemma 9.14.9, Corollary 9.14.10, Lemma 9.14.11, Lemma 9.14.13 and Theorem 9.14.16 are results of this project. They rest on the statements of Sections 9.10 to 9.13 that they cite, on Krasner's lemma, on the theory of Newton polygons and on the equivalence of norms. Lemma 9.14.1 is the normal form that the strategy after Question 9.13.13 asks for. Parts 2 and 3 of Theorem 9.14.3 are Theorem 9.13.8, parts 4 and 3, applied to the factors of $g_R$. Corollary 9.14.10, parts 2 and 3, are standard consequences of Krasner's lemma. Lemma 9.14.14 is standard.
- Examples 9.14.7 and 9.14.8 are computations. Definition 9.14.15 is the definition of [NS18] in our notation. Remarks 9.14.12, 9.14.17 and 9.14.18 are remarks. Question 9.14.19 is open, and the strategy after it is a plan.
- A reading inside the project (research notes, round 9, with a referee report on them) checked the proofs of these statements in an earlier form. It asked for these repairs, which this section makes: the closest cluster in the normal form has a size $N$ with $p \mid N$ or $p \nmid N$, and the case split is by the factors of $g_R$ (Theorem 9.14.3, part 5); a claim that approximants of degree one force Krasner approximability was vacuous and is replaced by Lemma 9.14.9 and Corollary 9.14.10; the reading of Lemma 9.14.11 as dependent defect is withdrawn (Remark 9.14.12, part 1); the link between discontinuity and differentials is proved (Lemma 9.14.13), with principal ideals in the place of the maximal ideal; the dictionary with key polynomials is corrected, so that Krasner approximants correspond to $I = \{1\}$ (Theorem 9.14.16, Remark 9.14.17); the conjecture of a local example is the open Question 9.14.19. No outside expert has read this section.
- None of these statements is in Lean.

### Notes and references

The statements of this section come from the ninth round of research notes on Target T5 and from the referee report on it. Lemma 9.14.1, Theorem 9.14.3, Proposition 9.14.5, Corollary 9.14.6, Lemma 9.14.11 and the sufficient condition of Remark 9.14.18, part 4, are from the notes. Lemma 9.14.9, Corollary 9.14.10, parts 2 and 3, Lemma 9.14.13, Theorem 9.14.16, parts 1 and 2, the corrected dictionary and the strategy after Question 9.14.19 are from the referee report. Corollaries 9.14.2 and 9.14.4, Examples 9.14.7 and 9.14.8, part 3 of Theorem 9.14.16 and part 5 of Remark 9.14.18 are written out for this section.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: only through Theorem 9.13.12, in Remark 9.14.18, part 5.
- [Kuh10b] F.-V. Kuhlmann, A classification of Artin-Schreier defect extensions and characterizations of defectless fields, Illinois J. Math. 54 (2010), no. 2, 397-448. Used: the notion of dependent Artin-Schreier defect, in Remark 9.14.12, part 1. No result of [Kuh10b] is used in a proof.
- [KR23] F.-V. Kuhlmann and A. Rzepka, The valuation theory of deeply ramified fields and its connection with defect extensions, Trans. Amer. Math. Soc. 376 (2023), arXiv 1811.04396. Used: the notion of independent defect, in the text before Lemma 9.14.13. No result of [KR23] is used in a proof.
- [CKR25] S. D. Cutkosky, F.-V. Kuhlmann and A. Rzepka, On the computation of Kähler differentials and characterizations of Galois extensions with independent defect, Math. Nachr. 298 (2025), no. 5, 1549-1577, arXiv 2305.10022. Used: the vanishing of the Kähler differentials for independent defect in degree $p$, as the motivation of Lemma 9.14.13. No result of [CKR25] is used in a proof.
- [NS18] J. Novacoski and M. Spivakovsky, Key polynomials and pseudo-convergent sequences, J. Algebra 495 (2018), 199-219. Used: the invariant $\varepsilon(f)$ and the definition of key polynomials, in Lemma 9.14.14 and Definition 9.14.15. The result on powers of $p$ in Remark 9.14.17 is cited from [Nart], is not checked, and is not used.
- [NS-K] J. Novacoski and M. Spivakovsky, Kähler differentials, pure extensions and minimal key polynomials, arXiv 2311.14322. Used: in step 1 of the strategy after Question 9.14.19 only.
- [Nov] J. Novacoski, A characterization for the defect of rank one valued field extensions, J. London Math. Soc. 109 (2024). Used: in step 1 of the strategy after Question 9.14.19 only.
- [Nart] E. Nart, Minimal limit key polynomials, J. London Math. Soc. (2025). Used: Proposition 2.4, as a citation of [NS18], in Remark 9.14.17, part 2. It is not used in a proof.
- [Du] A. Dutta, Extensions of valuations to rational function fields over completions, arXiv 2203.04801. Used: only through Proposition 9.11.14, part 5, in the text after Question 9.14.19.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: Krasner's lemma, the equivalence of norms on finite dimensional spaces over a complete field, in Lemma 9.14.9 and Exercise 5, and the theorem of Ostrowski through Theorem 9.13.12.
