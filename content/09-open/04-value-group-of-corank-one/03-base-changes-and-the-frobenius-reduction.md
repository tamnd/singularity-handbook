---
title: Base changes and the Frobenius reduction
nodes: []
sources: [Kap42, Kuh10]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Base changes and the Frobenius reduction

This section gives the two tools of Section 4.4 that change the base field. The first tool is the tame base change from $K$ to $K' = K(x^\lambda)$. When $\lambda \in \mathbb{Q}\Gamma$, it makes the distance $\lambda$ of the coordinate $t$ an element of the value group, and it keeps the defect step. Lemma 4.3.4A gives a second tame base, the root base $K_d = K(x_1^{1/d}, \dots, x_m^{1/d})$ with $\gcd(d, p) = 1$, which does the same work and does not depend on $\lambda$. The second tool is the radical base change from $K$ to $K_E = K(x^{1/p^E})$, and the Frobenius reduction over it. The Frobenius reduction removes, by a change of representative over $N_E = N(x^{1/p^E})$, each term of the representative whose degree is divisible by $p$. The grading of $N_E$ by the group $\Gamma_E/\Gamma$ then brings the result back to $N$. The last part gives the exact distance of the reduced root, and it shows how a finite extension of $K_0^h$ changes the values $\nu(u - b)$. The setting and the notation are those of Section 4.2.

### The base changes

**Lemma 4.3.1 (a base change keeps the distance).** Let $u \in H$.

1. Let $\varpi \in \mathbb{Q}\Gamma$, let $d \ge 1$ be the order of $\varpi$ modulo $\Gamma$, let $\Gamma' = \Gamma + \mathbb{Z}\varpi$, and let $K' = k(x^{\Gamma'})$. Then $\operatorname{dist}(u, K') = \operatorname{dist}(u, K)$, and one supremum is attained exactly when the other supremum is attained.
2. The same holds for $K_E = k(y)$ with $y_i = x_i^{1/p^E}$ and $E \ge 1$.

*Proof.* (1) The field $K'$ is $K(x^\varpi)$. We have $x^{d\varpi} \in K$, and the monomials $x^{i\varpi}$ with $0 \le i < d$ have values in distinct cosets of $\Gamma$. So $K' = \bigoplus_{i < d}x^{i\varpi}K$. Let $b = \sum_ix^{i\varpi}b_i$ with $b_i \in K$. The support of $x^{i\varpi}b_i$ lies in the coset $i\varpi + \Gamma$, and $\operatorname{supp}(u) \subseteq \Gamma$. Elements of the Hahn field $H'$ whose supports lie in distinct cosets have a sum whose value is the least of their values. So
$$\nu(u - b) = \min\big(\nu(u - b_0), \min_{i \ge 1}\nu(x^{i\varpi}b_i)\big) \le \nu(u - b_0),$$
with $b_0 \in K$. So each value $\nu(u - b)$ with $b \in K'$ is at most a value $\nu(u - b_0)$ with $b_0 \in K$. Since $K \subseteq K'$, this gives both claims. (2) The proof is the same, with $K_E = \bigoplus_{a \in \{0, \dots, p^E - 1\}^m}y^aK$ and the cosets $\sum_ia_i\nu(x_i)/p^E + \Gamma$. $\square$

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

**Corollary 4.3.2 (the three bases).** Let $t$ be the coordinate of Section 4.2, with $\lambda = \operatorname{dist}(t, K)$ and the sequence $(a_r)$. The pair $(K, t)$ is admissible.

1. Let $K_E$ be as in Lemma 4.3.1 (2). Then $K_E$ is a monomial base. The pair $(K_E, t)$ is admissible, with $\operatorname{dist}(t, K_E) = \lambda$ and the same sequence $(a_r)$. For $h \in K^h[T]$, the numbers $\beta_j(h)$ and $\lambda_{h(t)}$ and the set $M(h)$ are the same over $K$ and over $K_E$. This part has no hypothesis on $\lambda$.
2. Assume that $\lambda \in \mathbb{Q}\Gamma$, and let $K' = k(x^{\Gamma'})$ with $\Gamma' = \Gamma + \mathbb{Z}\lambda$, that is, the field of Lemma 4.3.1 (1) for $\varpi = \lambda$. Then part 1 holds with $K'$ in the place of $K_E$.

*Proof.* The pair $(K, t)$ is admissible by Lemma 4.2.15 (2) and the choice of $t$ in Section 4.2. (1) The field $K_E = k(y_1, \dots, y_m)$ is a monomial base with the basis $\nu(y_i) = \nu(x_i)/p^E$ of $\Gamma_E$. Lemma 4.3.1 (2) with $u = t$ gives $\operatorname{dist}(t, K_E) = \lambda$, not attained. The sequence $(a_r)$ lies in $K$, so it lies in $K_E$. The field $K^h$ lies in $K_E^h$ by Theorem 4.2.11 (1). The number $\beta_j(h) = \nu(h^{[j]}(t))$ does not depend on the base. The element $h(t)$ lies in $N \subseteq H$, so Lemma 4.3.1 (2) with $u = h(t)$ shows that $\lambda_{h(t)}$ is the same over $K$ and over $K_E$. The set $M(h)$ depends only on the numbers $\beta_j(h)$ and $\lambda$. No step of this proof uses a hypothesis on $\lambda$. (2) Since $\lambda \in \mathbb{Q}\Gamma$, the group $\Gamma'$ contains $\Gamma$ with a finite index, so it is free of rank $m$, and $\Gamma' \subseteq \mathbb{Q}\Gamma$. Let $\gamma_1, \dots, \gamma_m$ be a basis of $\Gamma'$ with $\gamma_1 > 0$, which we get by a change of sign if needed. For a large integer $n$, replace $\gamma_i$ by $\gamma_i + n\gamma_1$ for $i \ge 2$. This gives a basis of positive elements, and $K' = k(x^{\gamma_1}, \dots, x^{\gamma_m})$. So $K'$ is a monomial base. The rest is the proof of part 1, with Lemma 4.3.1 (1) for $\varpi = \lambda$ in the place of Lemma 4.3.1 (2). $\square$

Lemma 4.4.11 gives the facts on $K'$ in part 2 with a second proof: $K'$ is a monomial base with the value group $\Gamma'$ and the residue field $k$, $[K' : K] = d$, and $K'^h = K^h(x^\lambda)$.

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

**Lemma 4.3.3 (a tame index keeps $p$-divisibility).** If $\Gamma \subseteq \Gamma'$ with $(\Gamma' : \Gamma) = d$ and $\gcd(d, p) = 1$, then $p\Gamma' \cap \Gamma = p\Gamma$.

*Proof.* Let $\gamma' \in \Gamma'$ with $p\gamma' \in \Gamma$. Also $d\gamma' \in \Gamma$, and $\gcd(d, p) = 1$, so $\gamma' \in \Gamma$. $\square$

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

**Lemma 4.3.4 (the tame base change).** Let $\wp(\theta) = g$ be a defect step over $N$. Let $\varpi \in \mathbb{Q}\Gamma$, let $d$ be the order of $\varpi$ modulo $\Gamma$ with $\gcd(d, p) = 1$, and let $\Gamma'$ and $K'$ be as in Lemma 4.3.1 (1). Put $N' = N(x^\varpi)$ and $F'^h = F^h(x^\varpi)$. Then $N' = K'(t)^h$, and $F'^h = N'(\theta)$ is a defect step over $N'$ with the value group $\Gamma'$.

*Proof.* The field $N'$ is henselian by Theorem 4.2.11 (4), and it contains $K'(t)$. So it contains $K'(t)^h$. The field $K'(t)^h$ is henselian and contains $K(t)$, so it contains $N$, and it contains $x^\varpi$. So $N' = K'(t)^h$. By Lemma 4.2.12, $[F^h(x^\varpi) : F^h] \le d$. The value group of $F^h(x^\varpi)$ contains $\Gamma'$, and $F^h$ has the value group $\Gamma$, so Theorem 4.2.10 gives $[F^h(x^\varpi) : F^h] \ge d$. The same argument gives $[N' : N] = d$. So $[F'^h : N] = pd$ and $[F'^h : N'] = pd/d = p$. The value groups of $N'$ and $F'^h$ contain $\Gamma'$, and by Theorem 4.2.10 their index over $\Gamma$ is at most $d$. So both value groups are $\Gamma'$. Theorem 4.2.10 with $e = d$ also shows that both residue fields are $k$. So $F'^h/N'$ is immediate of degree $p$. The field $N'(\theta)$ contains $N(\theta)$ and $x^\varpi$, so $N'(\theta) = F'^h$. $\square$

The proof does not use the condition $\gcd(d, p) = 1$. Theorem 4.4.2, Step 0, needs this condition for Lemma 4.3.3, and it proves it there.

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

The next lemma gives a second tame base. It adjoins the $d$-th roots of all the variables, and so it does not depend on $\lambda$. Theorem 4.4.2, Step 0, can use it in the place of $K'$, and the Lean proof uses it.

**Lemma 4.3.4A (the tame root base).** Let $d \ge 1$ with $\gcd(d, p) = 1$. Put $\Gamma_d = \frac1d\Gamma$, $y = (y_1, \dots, y_m)$ with $y_i = x^{\nu(x_i)/d}$, $K_d = k(y)$ and $N_d = N(y)$. So $y_i^d = x_i$ and $\nu(y_i) = \nu(x_i)/d$. The Hahn field $H_d = k((x^{\Gamma_d}))$ is $H(y)$, a finite extension of $H$, and we take it inside $\Omega$, as $H_E$ in Section 4.2. Let $A_d = \{0, \dots, d - 1\}^m$, and write $y^a = y_1^{a_1}\cdots y_m^{a_m}$.

1. Let $F_0 \subseteq \Omega$ be a field with $K \subseteq F_0$, the value group $\Gamma$ and the residue field $k$. Then $F_0(y) = \bigoplus_{a \in A_d}y^aF_0$. For $w = \sum_ac_ay^a$ with $c_a \in F_0$, the values $\nu(c_ay^a)$ of the nonzero terms lie in pairwise distinct classes modulo $\Gamma$, and $\nu(w) = \min_a\nu(c_ay^a)$. The field $F_0(y)$ has the value group $\Gamma_d$ and the residue field $k$, and $[F_0(y) : F_0] = d^m$. In particular, each element of $N_d$ is $\sum_ac_ay^a$ with unique $c_a \in N$, and the monomials $y^a$ with $a \in A_d$ are a basis of $N_d$ over $N$.
2. The field $K_d$ is a monomial base with the basis $\nu(y_1), \dots, \nu(y_m)$ of $\Gamma_d$ and the Hahn field $H_d$. The index $(\Gamma_d : \Gamma) = d^m$ is prime to $p$. Also $K_d^h = K^h(y)$ and $N_d = K_d(t)^h$, and $N_d$ is an immediate extension of $K_d^h$.
3. Let $\wp(\theta) = g$ be a defect step over $N$, and put $F^h = N(\theta)$. Then $\theta \notin N_d$, and $N_d(\theta) = F^h(y)$ is a defect step over $N_d$ with the value group $\Gamma_d$ and the residue field $k$.
4. Let $u \in N$, and let $b' = \sum_a\beta_ay^a$ with $\beta_a \in K^h$. Then $\nu(u - b') = \min\big(\nu(u - \beta_0), \min_{a \ne 0}\nu(\beta_ay^a)\big) \le \nu(u - \beta_0)$. So $\operatorname{dist}(u, K_d) = \operatorname{dist}(u, K)$. If this number is finite, then the supremum over $K_d$ is attained exactly when the supremum over $K$ is attained. In particular $\operatorname{dist}(t, K_d) = \lambda$.
5. The pair $(K_d, t)$ is admissible, with $\operatorname{dist}(t, K_d) = \lambda$ and the same sequence $(a_r)$. For $h \in K^h[T]$, the numbers $\beta_j(h)$ and $\lambda_{h(t)}$ and the set $M(h)$ are the same over $K$ and over $K_d$.

*Proof.* We first check the Hahn field. Each $w \in H_d$ is the sum of its parts $w_a$ with the supports in the classes $\sum_ia_i\nu(x_i)/d + \Gamma$, $a \in A_d$. Each part has a well ordered support, and $y^{-a}w_a \in H$. So $H_d = \sum_ay^aH = H(y)$, and $[H_d : H] \le d^m$. Each other choice of the roots $y_i$ in $\Omega$ differs from ours by a $d$-th root of unity, which lies in $k$. So it gives the same fields $K_d$ and $N_d$.

(1) The element $y$ is algebraic over $F_0$, so $F_0(y) = F_0[y]$. This ring is spanned over $F_0$ by the monomials $y^b$ with $b \in \mathbb{Z}_{\ge 0}^m$. Since $y_i^d = x_i \in F_0$, we can reduce $b$ to $A_d$. So the monomials $y^a$ with $a \in A_d$ span $F_0(y)$. Let $c_a \ne 0$. Then $\nu(c_ay^a) = \nu(c_a) + \sum_ia_i\nu(x_i)/d$, and $\nu(c_a) \in \Gamma$. So $\nu(c_ay^a)$ lies in the class $\sum_ia_i\nu(x_i)/d + \Gamma$. Let $a, a' \in A_d$. The difference $\sum_i(a_i - a'_i)\nu(x_i)/d$ lies in $\Gamma$ only if $d$ divides each $a_i - a'_i$, because $\nu(x_1), \dots, \nu(x_m)$ is a basis of $\Gamma$. Since $0 \le a_i, a'_i < d$, this gives $a = a'$. So the classes of distinct $a$ are distinct, and the values of the nonzero terms are pairwise distinct. So $\nu(w) = \min_a\nu(c_ay^a)$. In particular $w = 0$ only if each $c_a$ is $0$. So the sum is direct, and $[F_0(y) : F_0] = d^m$. The values of the nonzero elements of $F_0(y)$ are the numbers $\nu(c_a) + \nu(y^a)$. These numbers fill $\Gamma_d$, because $\nu(F_0^\times) = \Gamma$ and the classes of the $\nu(y^a)$ are all the classes of $\Gamma_d$ modulo $\Gamma$. So the value group is $\Gamma_d$. Let $\nu(w) = 0$. The value $0$ lies in the class $\Gamma$, so the minimum is attained only at $a = 0$. So $\nu(w - c_0) > 0$, and the residue of $w$ is the residue of $c_0$, which lies in $k$. The field $N$ satisfies the hypotheses, because $K \subseteq N \subseteq H$. This gives the last claim.

(2) We have $K_d = k(y_1, \dots, y_m)$ with $y_i = x^{\gamma_i}$ and $\gamma_i = \nu(x_i)/d > 0$. These numbers form a basis of $\Gamma_d \subseteq \mathbb{Q}\Gamma$, and $\Gamma \subseteq \Gamma_d$. They are linearly independent over $\mathbb{Q}$, so distinct Laurent monomials in $y$ have distinct values. So $y_1, \dots, y_m$ are algebraically independent over $k$, and $K_d \subseteq H_d$. So $K_d$ is a monomial base in the sense of Definition 4.2.1. The quotient $\Gamma_d/\Gamma$ is $\bigoplus_i(\mathbb{Z}\nu(x_i)/d)/(\mathbb{Z}\nu(x_i)) \cong (\mathbb{Z}/d)^m$. Its order $d^m$ is prime to $p$, because $p$ is prime and $p \nmid d$. The field $K^h(y)$ is an algebraic extension of the henselian field $K^h$, so it is henselian by Theorem 4.2.11 (4). It contains $K_d$, so it contains $K_d^h$ by Theorem 4.2.11 (1). Conversely, $K_d^h$ is henselian and contains $K = k(y_1^d, \dots, y_m^d)$, so it contains $K^h$, and it contains $y$. So $K_d^h = K^h(y)$. In the same way, $N_d = N(y)$ is henselian and contains $K_d(t)$, so it contains $K_d(t)^h$. The field $K_d(t)^h$ is henselian and contains $K(t)$, so it contains $N$, and it contains $y$. So $N_d = K_d(t)^h$. The field $K^h$ contains $K$, and it has the value group $\Gamma$ and the residue field $k$ by Theorem 4.2.11 (2). So part 1 for $F_0 = K^h$ and for $F_0 = N$ shows that $K_d^h$ and $N_d$ both have the value group $\Gamma_d$ and the residue field $k$. So $N_d$ is immediate over $K_d^h$.

(3) Assume that $\theta \in N_d$. By part 1, $\theta = \sum_{a \in A_d}c_ay^a$ with $c_a \in N$. For $a \in A_d$ write $pa_i = dq_i + r_i$ with integers $q_i \ge 0$ and $0 \le r_i < d$, and put $q(a) = (q_i)$ and $r(a) = (r_i)$. Then $y^{pa} = x_1^{q_1}\cdots x_m^{q_m}y^{r(a)}$, with $x_1^{q_1}\cdots x_m^{q_m} \in K$. So
$$\wp(\theta) = \sum_{a \in A_d}c_a^px_1^{q_1}\cdots x_m^{q_m}y^{r(a)} - \sum_{a \in A_d}c_ay^a.$$
We have $r(a) = 0$ exactly when $d$ divides each $pa_i$. Since $\gcd(d, p) = 1$, this holds exactly when $d$ divides each $a_i$, that is, when $a = 0$. So the coefficient of $y^0$ on the right is $c_0^p - c_0$. The left side is $g \in N$, and its coefficient of $y^0$ is $g$. The coefficients are unique by part 1, so $\wp(c_0) = g$ with $c_0 \in N$. By Lemma 4.2.21 (1), $X^p - X - g$ then splits over $N$, so $\theta \in N$. This contradicts $[N(\theta) : N] = p$. So $\theta \notin N_d$, and Lemma 4.2.21 (1) gives $[N_d(\theta) : N_d] = p$. The field $N_d(\theta) = N(\theta, y)$ is $F^h(y)$. The field $F^h$ contains $K$, and it has the value group $\Gamma$ and the residue field $k$, because it is immediate over $N \subseteq H$. So part 1 for $F_0 = F^h$ and for $F_0 = N$ shows that $F^h(y)$ and $N_d$ both have the value group $\Gamma_d$ and the residue field $k$. So $N_d(\theta)/N_d$ is immediate of degree $p$. The field $N_d$ is henselian by part 2. So $N_d(\theta)$ is a defect step over $N_d$ (Definition 4.2.4).

(4) By part 2, $K_d^h = K^h(y)$. Part 1 for $F_0 = K^h$ shows that each element of $K_d^h$ is such a $b'$. The element $u - \beta_0$ lies in $N$, and each $\beta_a$ lies in $K^h \subseteq N$. So $u - b' = (u - \beta_0) - \sum_{a \ne 0}\beta_ay^a$ is a sum as in part 1 for $F_0 = N$, and part 1 gives the formula. So $\nu(u - b') \le \nu(u - \beta_0) \le \operatorname{dist}(u, K^h) = \operatorname{dist}(u, K)$, by Lemma 4.2.15 (5) for $K$. So $\operatorname{dist}(u, K_d) \le \operatorname{dist}(u, K)$. The other inequality holds because $K \subseteq K_d$. Let $\delta$ be the finite distance, and let $\nu(u - b') = \delta$ with $b' \in K_d$. Since $K_d = K(y)$, part 1 for $F_0 = K$ gives $b' = \sum_a\beta_ay^a$ with $\beta_a \in K$. Then $\nu(u - \beta_0) \ge \delta$ with $\beta_0 \in K$, so $\nu(u - \beta_0) = \delta$. The converse holds because $K \subseteq K_d$. For $u = t$ we get $\operatorname{dist}(t, K_d) = \lambda$.

(5) The field $K_d$ is a monomial base by part 2. By part 4 for $u = t$, $\operatorname{dist}(t, K_d) = \lambda < \infty$, and the supremum is not attained, because the pair $(K, t)$ is admissible by Lemma 4.2.15 (2) and the choice of $t$ in Section 4.2. So $(K_d, t)$ is admissible. The sequence $(a_r)$ lies in $K \subseteq K_d$. By part 2, $K^h \subseteq K_d^h$, so $h \in K_d^h[T]$. The number $\beta_j(h) = \nu(h^{[j]}(t))$ does not depend on the base. The element $h(t)$ lies in $N$, so part 4 for $u = h(t)$ shows that $\lambda_{h(t)}$ is the same over $K$ and over $K_d$. The set $M(h)$ depends only on the numbers $\beta_j(h)$ and $\lambda$. $\square$

Part 3 also follows from the degree count in the proof of Lemma 4.3.4: by part 1, $[F^h(y) : F^h] = [N(y) : N] = d^m$, so $[F^h(y) : N_d] = p$. This count does not use $\gcd(d, p) = 1$. Theorem 4.4.2, Step 0, needs the condition for Lemma 4.3.3 with the index $d^m$. The base $K_d$ contains $x^\varpi$ for each $\varpi \in \Gamma_d$. So, for such $\varpi$, the field $K' = K(x^\varpi)$ of Lemma 4.3.4 lies in $K_d$.

Status: elementary. We give the proof, and we do not claim that it is new.

Lean: parts 2 to 4, in the form of Section 4.8 over the base $B = k(z)^h$ and the roots $y_i^d = z_i$, are the named hypothesis `Singularity.T2TieRational.TameRootChange` (tamnd/singularity-lean#654, merged). It is proved in Lean as `Singularity.T2TameRootChange.tameRootChange_holds` (tamnd/singularity-lean#662, merged). The Lean statement asks for a field $L' \supseteq L$ such that $\theta_0$ is a coordinate of $L'$ over $k(y)^h$, $L'(\theta)/L'$ is a defect step, and the greatest lower bound of the distance does not change. In the setting of this section, parts 2, 3 and 4 give such a field, $L' = N_d$.

### The grading

From here on, $E \ge 1$, $y = (y_1, \dots, y_m)$ with $y_i = x_i^{1/p^E}$, and $y^a = y_1^{a_1}\cdots y_m^{a_m}$.

**Lemma 4.3.5 (the grading).** Let $F_0 \subseteq \Omega$ be a field with $K \subseteq F_0$, the value group $\Gamma$ and the residue field $k$. We do not ask that $F_0$ contains $K^h$.

1. $F_0(y) = \bigoplus_{a \in \{0, \dots, p^E - 1\}^m}y^aF_0$, and $\nu(\sum_ay^aw_a) = \min_a\nu(y^aw_a)$. The value group of $F_0(y)$ is $\Gamma_E$, and its residue field is $k$.
2. $K_E^h = K^h(y) = (K^h)^{1/p^E}$.
3. For a polynomial $P = \sum_ay^aP_a$ with $P_a \in F_0[S]$, the Hasse derivatives keep the grading: $P^{[j]} = \sum_ay^aP_a^{[j]}$. For a polynomial $P$ over any field of characteristic $p$ and $j \ge 1$: $(P^p)^{[j]} = 0$ if $p \nmid j$, and $(P^p)^{[j]} = (P^{[j/p]})^p$ if $p \mid j$.

*Proof.* (1) The value $\nu(y^aw_a)$ lies in the coset $\sum_ia_i\nu(x_i)/p^E + \Gamma$. These cosets are pairwise distinct for distinct $a$, because $\nu(x_1), \dots, \nu(x_m)$ is a basis of $\Gamma$. So the values of the nonzero terms are pairwise distinct. This gives the formula for $\nu$ and the linear independence of the $y^a$ over $F_0$. The field $F_0(y) = F_0[y]$ is spanned by the monomials $y^b$, and $y_i^{p^E} = x_i \in F_0$ reduces $b$ to $\{0, \dots, p^E - 1\}^m$. So part 1 uses only the cosets, $x_i \in F_0$, and the residue field $k$ of $F_0$. The formula for $\nu$ gives the value group $\Gamma_E$. If $\nu(w) = 0$, the minimum is attained only at $a = 0$, because $\sum_ia_i\nu(x_i)/p^E \notin \Gamma$ for $a \ne 0$. So $w - w_0$ has a positive value, and the residue of $w$ is the residue of $w_0$, which is in $k$. (2) The field $K^h(y)$ is henselian by Theorem 4.2.11 (4), and it is algebraic over $K_E$ and contains $K_E$. So $K_E^h \subseteq K^h(y)$. Also $K^h \subseteq K_E^h$, because $K_E^h$ is henselian and contains $K$, and $y \in K_E^h$. So $K_E^h = K^h(y)$. Next, $K^h(y) \subseteq (K^h)^{1/p^E}$. By (1) with $F_0 = K^h$, the degree $[K^h(y) : K^h]$ is $p^{Em}$. By Lemma 4.2.18, $[K^h : (K^h)^p] = p^m$, so $[(K^h)^{1/p} : K^h] = p^m$. By induction on $E$, $[(K^h)^{1/p^E} : K^h] = p^{Em}$. So the two fields are equal. (3) The first claim holds coefficient by coefficient. For the second claim write $P = \sum_nc_nS^n$. Then $P^p = \sum_nc_n^pS^{pn}$ and $(S^{pn})^{[j]} = \binom{pn}{j}S^{pn - j}$. By Lemma 4.2.13 (2), the coefficient is $0$ if $p \nmid j$. If $j = pl$, it is $\binom nl$, an element of $\mathbb{F}_p$. So $(P^p)^{[pl]} = \sum_nc_n^p\binom nlS^{p(n - l)} = (P^{[l]})^p$. $\square$

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

**Definition 4.3.6 (components).** Let $F_0$ be as in Lemma 4.3.5. For $w \in F_0(y)$ write $w = \sum_ay^aw_a$ with $w_a \in F_0$. The element $[w]_a = y^aw_a$ is the *component of degree $a$* of $w$. The degrees form the group $G = \Gamma_E/\Gamma \cong (\mathbb{Z}/p^E)^m$: the degree of $y^a$ is the class of $\sum_ia_i\nu(x_i)/p^E$, and $y^ay^b$ has the degree $a + b$. For a polynomial $P \in F_0(y)[S]$, the component $[P]_a$ is taken coefficient by coefficient.

This statement is not in Lean.

**Lemma 4.3.7 (components keep the distance).** Let $F_0$ be as in Lemma 4.3.5, and let $w \in F_0(y)$. Then $\operatorname{dist}([w]_a, K_E) \ge \operatorname{dist}(w, K_E)$ for each $a$. Also $\operatorname{dist}(w^p, K_E) \ge p\operatorname{dist}(w, K_E)$.

*Proof.* By Lemma 4.3.5 (1) for the field $K$ in the place of $F_0$, each $b \in K_E$ is $b = \sum_ay^ab_a$ with $b_a \in K \subseteq F_0$. By Lemma 4.3.5 (1),
$$\nu(w - b) = \min_a\nu(y^a(w_a - b_a)) \le \nu([w]_a - y^ab_a),$$
and $y^ab_a \in K_E$. This gives the first claim. For the second claim, $\nu(w^p - b^p) = p\nu(w - b)$, and $b^p \in K_E$. $\square$

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

### The Frobenius reduction

Let $\wp(\theta) = g = f(t)$ be a defect step over $N$ with $f \in K^h[S]$. The polynomial $f$ is not constant by Lemma 4.2.30 (1). Let $D = \deg f$, and let $E$ be the largest integer with $p^E \le D$. If $E = 0$, then each $j$ with $1 \le j \le D$ is prime to $p$. So Lemma 4.2.27 gives $M(f) \subseteq \{1\}$, and $M(f)$ is not empty because $f$ is not constant. So $M(f) = \{1\}$, and there is nothing to do.

Let $E \ge 1$, $K_E = k(y)$ and $N_E = N(y)$. By Lemma 4.3.5, $N_E = \bigoplus_ay^aN$ and $K_E^h = \bigoplus_ay^aK^h$. The field $N_E$ is henselian and contains $K_E(t)$, and the field $K_E(t)^h$ contains $N$ and $y$. So $N_E = K_E(t)^h$, as in Lemma 4.3.4.

**Definition 4.3.8 (the data of the Frobenius reduction).** Fix $r$. Put $\rho = u_r = t - a_r$ and $d_j = f^{[j]}(a_r) \in K^h$ for $j \ge 0$. For $j \ge 1$ write $j = j'p^{e(j)}$ with $p \nmid j'$. Since $j \le D$, we have $e(j) \le E$, so $d_j^{1/p^i} \in K_E^h$ for $i \le e(j)$ (Lemma 4.3.5 (2)). Put
$$c_r = \sum_{1 \le j \le D,\ e(j) \ge 1}\ \sum_{i = 1}^{e(j)}d_j^{1/p^i}(S - a_r)^{j/p^i} \in K_E^h[S],$$
and, for $p \nmid j'$,
$$b_{j'} = \sum_{e \ge 0,\ j'p^e \le D}d_{j'p^e}^{1/p^e}.$$
These data depend on $r$, but we do not write $r$ in $d_j$ and $b_{j'}$.

This statement is not in Lean.

**Lemma 4.3.9 (the telescoping).**

1. $f - \wp(c_r) = f^{(r)}$, where $f^{(r)} = d_0 + \sum_{p \nmid j'}b_{j'}(S - a_r)^{j'}$.
2. $b_{j'}^{p^E} = G_{j'}(a_r)$, where $G_{j'} = \sum_e(f^{[j'p^e]})^{p^{E - e}} \in K^h[S]$.

*Proof.* (1) The Taylor formula at $a_r$ gives $f = \sum_jd_j(S - a_r)^j$. For each $j$ with $e = e(j) \ge 1$, the sum over $i$ telescopes:
$$\sum_{i = 1}^e\wp\big(d_j^{1/p^i}(S - a_r)^{j/p^i}\big) = d_j(S - a_r)^j - d_j^{1/p^e}(S - a_r)^{j'}.$$
So $f - \wp(c_r) = d_0 + \sum_{j \ge 1}d_j^{1/p^{e(j)}}(S - a_r)^{j'}$, and we collect the terms with the same $j'$. (2) We raise $b_{j'}$ to the power $p^E$ term by term. Each term gives $d_{j'p^e}^{p^{E - e}} = (f^{[j'p^e]}(a_r))^{p^{E - e}}$, with $e \le E$ because $p^e \le D$. $\square$

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

**Definition 4.3.10 (good indices).** Put $\tilde\beta_{j'} = \nu(G_{j'}(t))/p^E$. An index $r$ is *good* if, for each $j'$ with $G_{j'} \ne 0$, $\nu(b_{j'}) = \tilde\beta_{j'}$, and the numbers $v_{j'} = \tilde\beta_{j'} + j'\gamma_r$ for the $j'$ with $b_{j'} \ne 0$ are pairwise distinct. For a good $r$, $j_*$ is the index of the least $v_{j'}$. We put $T = \theta - c_r(t) \in N_E(\theta)$ and $\mu' = \operatorname{dist}(f^{(r)}(t), K_E)$.

This statement is not in Lean.

We explain these data. If $G_{j'}(t) = 0$, then $G_{j'} = 0$, because $t$ is transcendental over $K^h$ (Corollary 4.2.24), and so $b_{j'} = 0$ for each $r$. If $G_{j'} \ne 0$, Corollary 4.2.24 gives $\nu(G_{j'}(a_r)) = \nu(G_{j'}(t))$ for large $r$, so $\nu(b_{j'}) = \tilde\beta_{j'}$ for large $r$. The slopes $j'$ are distinct, and $\gamma_r$ increases strictly, so two of the affine functions $\tilde\beta_{j'} + j'\gamma$ agree at one value of $\gamma$ at most. So each large $r$ is good. Since $\wp$ is additive, $\wp(T) = f(t) - \wp(c_r(t)) = f^{(r)}(t)$ by Lemma 4.3.9 (1).

**Corollary 4.3.11 (the Frobenius reduction).** Let $r$ be good.

1. $[N_E(\theta) : N_E] = p$, and $N_E(\theta) = F^h(y)$ is immediate over $N_E$, with the value group $\Gamma_E$.
2. Some $b_{j'}$ is not $0$.
3. Over the admissible pair $(K_E, t)$ (Corollary 4.3.2 (1)), the polynomial $h = f^{(r)} - d_0$ has $M(h) = \{1\}$ and $\nu(h^{[1]}(t)) = v_{j_*} - \gamma_r$, and $\mu' = v_{j_*} + \lambda - \gamma_r$.
4. $\mu' \le 0$.
5. $\operatorname{dist}(T, K_E) \ge \mu'/p$.

*Proof.* (1) The field $F^h$ contains $K^h$, and it has the value group $\Gamma$ and the residue field $k$, because it is immediate over $N \subseteq H$. By Lemma 4.3.5 (1) for $F_0 = F^h$ and for $F_0 = N$, $[F^h(y) : F^h] = p^{Em}$ and $[N(y) : N] = p^{Em}$. So $[F^h(y) : N] = p^{Em}\cdot p$. So $[F^h(y) : N(y)] = p$, and $F^h(y) = N(\theta)(y) = N_E(\theta)$. By Lemma 4.3.5 (1), both fields have the value group $\Gamma_E$ and the residue field $k$.

(2) If all $b_{j'}$ are $0$, then $\wp(T) = d_0 \in K^h \subseteq K_E^h$. The field $K_E^h(T)$ lies in $N_E(\theta)$, so it is immediate over $K_E^h$, and its degree is $1$ or $p$ by Lemma 4.2.21 (1). Theorem 4.2.5 for the monomial base $K_E$ gives $T \in K_E^h$. Then $\theta = T + c_r(t) \in N_E$, which contradicts (1).

(3) We have $h = \sum_{j'}b_{j'}(S - a_r)^{j'}$, so
$$h^{[i]}(t) = \sum_{j'}\binom{j'}{i}b_{j'}\rho^{j' - i}.$$
For $i = 1$ the coefficients $\binom{j'}{1} = j'$ are not $0$ in $k$, because $p \nmid j'$. The terms have the values $v_{j'} - \gamma_r$, and these are pairwise distinct because $r$ is good. So $\nu(h^{[1]}(t)) = v_{j_*} - \gamma_r$. For $i \ge 2$, each term has a value at least $v_{j_*} - i\gamma_r$, so
$$\nu(h^{[i]}(t)) + i\lambda \ge v_{j_*} + i(\lambda - \gamma_r) > v_{j_*} + (\lambda - \gamma_r),$$
because $\lambda > \gamma_r$. So $M(h) = \{1\}$. By (2), $h$ is not constant. Lemma 4.2.26 over $(K_E, t)$ gives $\operatorname{dist}(h(t), K_E) = v_{j_*} + \lambda - \gamma_r$. Since $d_0 \in K_E^h$, Lemma 4.2.15 (5) gives $\operatorname{dist}(d_0 + h(t), K_E) = \operatorname{dist}(h(t), K_E)$.

(4) We apply Lemma 4.2.30 (2) to the monomial base $K_E$, to the pair $(K_E, t)$ with $t \in H \subseteq H_E$, to $N_E = K_E(t)^h$, and to the defect step of (1), with $c = c_r(t) \in N_E$. It gives $\mu' = \operatorname{dist}(g - \wp(c_r(t)), K_E) \le 0$.

(5) By Lemma 4.2.26, the supremum $\mu'$ is not attained. Take $D_s \in K_E$ such that $\mu'_s = \nu(f^{(r)}(t) - D_s)$ increases strictly to $\mu'$. So $\mu'_s < \mu' \le 0$. Let $R$ be the reduction of Lemma 4.2.20 for $\Gamma_E$. Put $D_s^* = D_s - R(D_s)$, and take $e_s \in K_E^h$ with $\wp(e_s) = D_s^*$ (Lemma 4.2.20 (5) for $K_E$). Then
$$\wp(T - e_s) = (f^{(r)}(t) - D_s) + R(D_s).$$
Assume $\nu(R(D_s)) < \mu'_s$. Then this element has the value $\nu(R(D_s)) < 0$, which is not in $p\Gamma_E$ by Lemma 4.2.20 (2). By Lemma 4.2.21 (2), $\nu(T - e_s) = \nu(R(D_s))/p \notin \Gamma_E$. This contradicts (1). So $\nu(R(D_s)) \ge \mu'_s$, and $\nu(\wp(T - e_s)) \ge \mu'_s$. Lemma 4.2.21 (2) then gives $\nu(T - e_s) \ge \mu'_s/p$, in both cases $\nu(T - e_s) < 0$ and $\nu(T - e_s) \ge 0$, because $\mu'_s < 0$. By the density of $K_E$ in $K_E^h$ (Lemma 4.2.15 (5)) there is $d'_s \in K_E$ with $\nu(T - d'_s) \ge \mu'_s/p$. So $\operatorname{dist}(T, K_E) \ge \mu'/p$. The proof holds also for $\mu' = 0$. $\square$

Part 5 uses the defect hypothesis through the value group $\Gamma_E$ of $N_E(\theta)$. Example 4.4.8 shows that part 5 can fail without it. Section 4.4 uses only the lower bound of part 5. We do not need an upper bound for $\operatorname{dist}(T, K_E)$. Corollary 4.3.12 gives the equality without the map $R$, and Section 4.4 can take the lower bound from it.

Status: a result of this project, with cited input [Kuh10, Theorem 1.1] and [Kap42, Theorem 3] through Theorems 4.2.5 and 4.2.6. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

### Exact distances and finite base changes

**Corollary 4.3.12 (the exact distance of $T$).** Let $r$ be good. Then $\operatorname{dist}(T, K_E) = \mu'/p$. If $\mu' < 0$, then the supremum $\operatorname{dist}(T, K_E)$ is not attained.

*Proof.* The field $K_E(T)$ lies in $N_E(\theta)$, which has the value group $\Gamma_E$ by Corollary 4.3.11 (1). So $K_E(T)$ has the value group $\Gamma_E$. We have $\wp(T) = f^{(r)}(t)$, and $\mu' = \operatorname{dist}(f^{(r)}(t), K_E) \le 0$ by Corollary 4.3.11 (4). Lemma 4.2.34 with $K_0 = K_E$, $\vartheta = T$ and $w = f^{(r)}(t)$ gives $\operatorname{dist}(T, K_E) = \mu'/p$. Let $\mu' < 0$. The supremum $\mu'$ is not attained. To see this, put $h = f^{(r)} - d_0$ as in Corollary 4.3.11 (3). If $\nu(f^{(r)}(t) - D) = \mu'$ with $D \in K_E$, take $d' \in K_E$ with $\nu(d_0 - d') > \mu'$ (Lemma 4.2.15 (5)). Then $\nu(h(t) - (D - d')) = \mu' = \operatorname{dist}(h(t), K_E)$, and this contradicts Lemma 4.2.26 for $h$ over $(K_E, t)$. So Lemma 4.2.34 shows that the supremum $\operatorname{dist}(T, K_E)$ is not attained. $\square$

This is a second proof of Corollary 4.3.11 (5), with the equality. It does not use the map $R$ of Lemma 4.2.20.

Status: a result of this project, with cited input [Kuh10, Theorem 1.1] and [Kap42, Theorem 3] through Corollary 4.3.11 and Lemma 4.2.26. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

**Lemma 4.3.13 (a finite base change keeps the distance).** Let $K_0$ be a monomial base, let $M \subseteq \Omega$ be a finite extension of $K_0^h$ with the value group $\Gamma_M$, and let $u_0 = 1, u_1, \dots, u_{e - 1}$ be a basis of $M$ over $K_0^h$ as in Lemma 4.2.40 (1). Let $u \in \Omega$ be such that $K_0(u)$ has the value group $\Gamma_0$.

1. For $b = \sum_ib_iu_i$ with $b_i \in K_0^h$, $\nu(u - b) = \min\big(\nu(u - b_0), \min_{i \ge 1}\nu(b_iu_i)\big)$.
2. $\operatorname{dist}(u, M) = \operatorname{dist}(u, K_0)$. If this number is finite, then the supremum over $M$ is attained exactly when the supremum over $K_0$ is attained.
3. For $\gamma \in \Gamma_0$, there is $b \in M$ with $\nu(u - b) = \gamma$ if and only if there is $b' \in K_0$ with $\nu(u - b') = \gamma$. So the finite values $\nu(u - b')$ with $b' \in K_0$ are the values $\nu(u - b)$ with $b \in M$ that lie in $\Gamma_0$.
4. Let $L_1 \subseteq \Omega$ be a field that contains $K_0^h$, with the value group $\Gamma_0$ and the residue field $k$. Then $u_0, \dots, u_{e - 1}$ is a basis of $L_1M$ over $L_1$, and $\nu(\sum_ic_iu_i) = \min_i\nu(c_iu_i)$ for $c_i \in L_1$. The field $L_1M$ has the value group $\Gamma_M$ and the residue field $k$. For each field $N_1$ with $K_0^h \subseteq N_1 \subseteq L_1$ and $[L_1 : N_1] < \infty$, $[L_1M : N_1M] = [L_1 : N_1]$.

*Proof.* (1) If $u \in K_0^h$, then $u - b_0 \in K_0^h$, and Lemma 4.2.40 (1) gives the formula. Let $u \notin K_0^h$. Then $u - b_0 \ne 0$. By Lemma 4.2.15 (5) there is $b' \in K_0$ with $\nu(b_0 - b') > \nu(u - b_0)$, so $\nu(u - b_0) = \nu(u - b')$. The element $u - b'$ is a nonzero element of $K_0(u)$, so its value lies in $\Gamma_0$. For $i \ge 1$ and $b_i \ne 0$, the value $\nu(b_iu_i)$ lies in the class $\nu(u_i) + \Gamma_0$, and these classes are pairwise distinct and not $\Gamma_0$. So the nonzero terms of $u - b = (u - b_0) - \sum_{i \ge 1}b_iu_i$ have pairwise distinct values, and the value of the sum is the least of them. (2) By (1), $\nu(u - b) \le \nu(u - b_0)$ with $b_0 \in K_0^h$. So $\operatorname{dist}(u, M) \le \operatorname{dist}(u, K_0^h) = \operatorname{dist}(u, K_0)$ (Lemma 4.2.15 (5)). The other inequality holds because $K_0 \subseteq M$. Let $\delta$ be the finite distance. If $\nu(u - b) = \delta$ with $b \in M$, then $\nu(u - b_0) \ge \delta$, and a $b' \in K_0$ with $\nu(b_0 - b') > \delta$ gives $\nu(u - b') \ge \delta$, so $\nu(u - b') = \delta$. The converse holds because $K_0 \subseteq M$. (3) If $b' \in K_0$, then $b' \in M$. Conversely, let $\nu(u - b) = \gamma \in \Gamma_0$ with $b \in M$. By (1), $\gamma$ is the value of one of the nonzero terms. The terms of index $i \ge 1$ have values outside $\Gamma_0$, so $\gamma = \nu(u - b_0)$. As in (2), there is $b' \in K_0$ with $\nu(u - b') = \gamma$. The finite values $\nu(u - b')$ with $b' \in K_0$ lie in $\Gamma_0$, because $K_0(u)$ has the value group $\Gamma_0$. (4) The field $L_1M$ is $L_1[M]$, because $M$ is algebraic over $K_0^h \subseteq L_1$. Since $M = \sum_iK_0^hu_i$, the elements $u_i$ span $L_1M$ over $L_1$. For $c_i \in L_1$ the values of the nonzero terms $c_iu_i$ lie in the pairwise distinct classes $\nu(u_i) + \Gamma_0$, because $L_1$ has the value group $\Gamma_0$. This gives the formula for $\nu$ and the linear independence. So the value group of $L_1M$ is the union of the classes $\nu(u_i) + \Gamma_0$, and this union is $\Gamma_M$. If $\nu(\sum_ic_iu_i) = 0$, then the minimum is attained only at $i = 0$. So the residue of the sum is the residue of $c_0 \in L_1$, which lies in $k$. The field $N_1$ also contains $K_0^h$ and has the value group $\Gamma_0$ and the residue field $k$. So $[N_1M : N_1] = e = [L_1M : L_1]$, and $[L_1M : N_1M] = [L_1M : L_1][L_1 : N_1]/[N_1M : N_1] = [L_1 : N_1]$. $\square$

The lemma needs no separability of $M/K_0^h$, and it does not need that $u$ is transcendental. Part 3 is the correct form of the statement that the set of values $\nu(u - b)$ does not change under the base change. The full set of values can change, by Example 4.3.14. Part 4 with $L_1 = F^h$ and $N_1 = N$ shows that a finite base change $M$ of this kind keeps the degree $p$ of a defect step $F^h/N$, and that $F^hM/NM$ is immediate.

Status: elementary, given the cited input [Kuh10, Theorem 1.1] through Lemma 4.2.40. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

**Example 4.3.14 (the set of values can change).** Let $M = K^h(x_1^{1/p})$. By Lemma 4.2.12 and Theorem 4.2.10, $[M : K^h] = p$ and $\Gamma_M = \Gamma + \mathbb{Z}\nu(x_1)/p$. Let $u = t$, the coordinate of Section 4.2. Then $K(t) \subseteq H$ has the value group $\Gamma$, and $\lambda = \operatorname{dist}(t, K) < \infty$. Choose an integer $n$ with $\eta = \nu(x_1)/p - n\nu(x_1) < \lambda$, and choose $a \in K$ with $\nu(t - a) > \eta$. Put $b = a + x_1^{1/p - n} \in M$. The element $x_1^{1/p - n}$ has the value $\eta$, so $\nu(t - b) = \eta$. But $\eta \notin \Gamma$, and each finite value $\nu(t - b')$ with $b' \in K$ lies in $\Gamma$. So the set of the values $\nu(t - b)$ with $b \in M$ is strictly larger than the set of the values $\nu(t - b')$ with $b' \in K$. Only the parts in $\Gamma$ are equal, as Lemma 4.3.13 (3) says. The distances are equal, by Lemma 4.3.13 (2).

This statement is not in Lean.

### What this section does not prove

This section does not prove that a representative with the dominant index $1$ exists. It gives the representative $f^{(r)}$ over $N_E$, and Section 4.4 brings it back to $N$. Lemma 4.3.13 is about finite extensions of $K_0^h$ only. The other base changes of this section are of three kinds only: a tame extension of the value group by one element, the adjunction of the $d$-th roots of the variables with $\gcd(d, p) = 1$, and the adjunction of the $p^E$-th roots of the variables. The setting is the one class of valuations of Section 4.2, and the results are about one Artin-Schreier defect step. This section does not prove local uniformization in any dimension. Local uniformization in characteristic $p$ in dimension 4 or more is open, and it is not proved here.

### Status

- Lemmas 4.3.1, 4.3.3, 4.3.4, 4.3.4A, 4.3.5, 4.3.7 and 4.3.9 and Corollary 4.3.2 are elementary, given the quoted results of Section 4.2. We give the proofs.
- Corollaries 4.3.11 and 4.3.12 are a result of this project, with cited input [Kuh10, Theorem 1.1] and [Kap42, Theorem 3]. The proofs are new, and they are not yet in a journal.
- Lemma 4.3.13 is elementary, given [Kuh10, Theorem 1.1] through Lemma 4.2.40. Example 4.3.14 is elementary.
- Each proof of the statements up to Corollary 4.3.11 was read line by line by two readers of the project who did not write it. They found no false step. The chapter as one whole then had a new line by line check by two readers of the project, each on one half. They found no false step. The repairs that came from this check are in this text. An outside expert has not read the proofs, and the new proofs are not in a journal.
- Corollary 4.3.12, Lemma 4.3.13 and Example 4.3.14 were added after these checks. Then the full reading of Part 4 (research notes, full-reading-1), a second reader of the project who did not write them, checked their proofs line by line. The reader found no false step. An outside expert has not read these proofs.
- The full reading of Part 4 also read again each proof of the statements up to Corollary 4.3.11 line by line. It found no false step, and it found nothing to repair in this section.
- The quoted results are those of Section 4.2. We compared Theorems 2.3 and 5.1 of Kuhlmann, The defect, and [Kuh10, Theorem 1.1] with the arXiv text. We checked [Kap42, Theorem 3] only through secondary sources. We did not compare the section numbers of Engler and Prestel with the book.
- Lemma 4.3.4A was added after these checks. No outside reader has checked its proof yet.
- Corollary 4.3.11 (1) to (5) is in Lean over a general base with a graded $p$-basis, as `Singularity.T2RadicalBase.exists_isFrobeniusDescent_of_radical` (tamnd/singularity-lean#656, `main` at commit 93e9d2b). Part 5 in the setting of Target T1 is `Singularity.T2RadicalBase.exists_radicalComponent_sub_lt`. Parts 2 to 4 of Lemma 4.3.4A, in the form of Section 4.8, are the named hypothesis `Singularity.T2TieRational.TameRootChange`, which is proved in Lean as `Singularity.T2TameRootChange.tameRootChange_holds` (tamnd/singularity-lean#662, merged). The Frobenius reduction in the rational case of Target T1 is the named hypothesis `Singularity.T2CaseOneRational.FrobeniusDescentRational`, which is proved in Lean as `Singularity.T1RationalFrobenius.frobeniusDescentRational_holds` (tamnd/singularity-lean#661, merged), through `Singularity.T2RadicalBase.exists_isFrobeniusDescent_of_roots`. No other statement of this section is in Lean. The map has no nodes for the statements of this section yet.

### Notes and references

The Frobenius reduction removes the terms of degree divisible by $p$ by the telescoping identity of Lemma 4.3.9. This is the classical way to reduce an Artin-Schreier equation, but here the roots $d_j^{1/p^i}$ of the coefficients are needed, so the reduction takes place over $N_E$. The grading of Lemma 4.3.5 is the tool that brings the information back to $N$. Lemma 4.3.13 (3) is the correct form of the claim that a finite base change keeps the set of the values $\nu(u - b)$: only the part of this set in $\Gamma_0$ stays the same, and Example 4.3.14 shows that the full set can change. The quoted results are listed in Section 4.2.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: Theorem 3, through Theorem 4.2.6, in Corollaries 4.3.11 and 4.3.12.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: Theorem 1.1, through Theorem 4.2.5, in Corollary 4.3.11 (2) and (4), and through Lemma 4.2.40 in Lemma 4.3.13.
- A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: Section 3.3 for the fundamental inequality (Theorem 4.2.10) in Lemma 4.3.4, and Chapter 5 for the henselization (Theorem 4.2.11).
