---
title: The first level and the Taylor bound
nodes: []
sources: [Kap42, Kuh10, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The first level and the Taylor bound

This section studies one element $t$ of a complete valued field $\Omega$ such that $K_0(t)$ is an immediate extension of $K_0 = k(x_1, \dots, x_m)$. Let $\lambda$ be the distance of $t$ to $K_0$. We show that $\lambda = \infty$ exactly when $t$ lies in the closure of $K_0$. If $\lambda$ is finite, then no element of $K_0$ attains it, and $t$ is the limit of a pseudo Cauchy sequence in $K_0$ that has no limit in the henselization $h(K_0)$. The sequence is of transcendental type over $h(K_0)$, because $h(K_0)$ is algebraically maximal. From this we prove the Taylor bound (Theorem 8.6.7): for each nonzero polynomial $f$ over $h(K_0)$ and each $i \ge 1$,
$$\nu(f^{[i]}(t)) + i\lambda > \nu(f(t)).$$
As a corollary, each element that is algebraic over $K_0$ has a distance less than $\lambda$ to $t$ (Corollary 8.6.8). Section 8.7 uses the Taylor bound in a Newton iteration. In Theorem 8.1.2 we take $\Omega = \hat F$ and $t = t_1$.

The section restates Lemma 3.57.3, parts 1 and 2, with full proofs. It replaces part 3 of that lemma. Part 3 of Lemma 3.57.3 gives a bound for the Hasse derivatives in all the variables $t, x_1, \dots, x_m$ and for all elements of the henselization of $K_0(t)$, through Lemma 3.52.12. Section 8.7 needs much less: a bound for the derivatives in the variable $t$ of a polynomial in $t$. Theorem 8.6.7 gives this bound with one outside input, the algebraic maximality of $h(K_0)$.

The section uses these results of the chapter: Lemma 8.2.3 (the universal property of the henselization), Lemma 8.2.4, part 1 (complete fields are henselian), Lemma 8.2.5, parts 1 to 3 (closures), and Lemma 8.2.7, parts 1 and 3 (the first level over $h(K_0)$). From Part 5 it uses Lemma 5.11.1, parts 1 and 2 (the monomial valuation, and the algebraic maximality of $h(K_0)$). From Section 7.2 it uses the facts (F1) and (F6) on algebraic extensions of a complete field. The second proof of Lemma 8.6.5 uses Theorem 4.2.6 or Lemma 6.23.3 in place of the first proof. Remark 8.6.10 refers to Sections 3.52, 3.57, 4.2 and 5.14, and no proof of this section uses them.

### Setting and notation

Let $k$ be an algebraically closed field of characteristic $p > 0$, and let $m \ge 1$. Let $(\Omega, \nu)$ be a complete valued field with real values that contains $k$, with $\nu(c) = 0$ for each $c \in k^\times$. Let $x_1, \dots, x_m \in \Omega^\times$ have values $\nu(x_1), \dots, \nu(x_m)$ that are linearly independent over $\mathbb{Q}$. For $n \in \mathbb{Z}^m$ we put $x^n = x_1^{n_1} \cdots x_m^{n_m}$ and $w(n) = \sum_in_i\nu(x_i)$, and we put $\Gamma = w(\mathbb{Z}^m)$. Let $K_0 = k(x) = k(x_1, \dots, x_m)$. The map $w$ is injective, so distinct monomials $x^n$ have distinct values. So the $x_i$ are algebraically independent over $k$, and $\nu$ is the monomial valuation on $K_0$, with the value group $\Gamma \cong \mathbb{Z}^m$ and the residue field $k$ (Lemma 5.11.1, part 1). In particular $\Gamma \ne 0$, so $\Omega$ has rank one.

For $y \in \Omega$ the *distance* of $y$ to $K_0$ is $\Lambda(y) = \sup_{a \in K_0}\nu(y - a)$ in $\mathbb{R} \cup \{\infty\}$. An extension of valued fields is *immediate* if it keeps the value group and the residue field. An element $y \in \Omega$ is *immediate over* $K_0$ if $K_0(y)/K_0$ is immediate.

By Lemma 8.2.4, part 1, $\Omega$ is henselian. For a subfield $A \subseteq \Omega$ we write $\bar A$ for the closure of $A$ in $\Omega$ and $h(A)$ for the henselization of $A$ in $\Omega$. It lies in each henselian subfield of $\Omega$ that contains $A$ (Lemma 8.2.3 and Lemma 8.2.5, part 3). We use these facts of Section 8.2: $\bar A$ is a complete and henselian subfield of $\Omega$, so $h(A) \subseteq \bar A$ (Lemma 8.2.5, part 1); if $A \subseteq B \subseteq \bar A$, then $\bar B = \bar A$ (Lemma 8.2.5, part 2); and $K_0$ is dense in $h(K_0)$ (Lemma 8.2.7, part 1). Let $\Omega^{\mathrm{alg}}$ be an algebraic closure of $\Omega$. Each finite subextension of $\Omega^{\mathrm{alg}}/\Omega$ carries exactly one extension of $\nu$ by fact (F1) of Section 7.2. So $\nu$ has exactly one extension to $\Omega^{\mathrm{alg}}$, which we also call $\nu$. Its values are real by fact (F6) of Section 7.2.

*Hasse derivatives.* Let $A$ be a commutative ring, and let $P = \sum_jc_jX^j \in A[X]$. For $i \ge 0$ the *Hasse derivative* of order $i$ is
$$P^{[i]} = \sum_{j \ge i}\binom{j}{i}c_jX^{j - i}.$$
Here $\binom{j}{i}$ is the image in $A$ of the integer binomial coefficient. We have $P^{[0]} = P$, and $P^{[i]} = 0$ for $i > \deg P$. If $P \ne 0$ has degree $d$, then $P^{[d]}$ is the leading coefficient of $P$. The *Taylor formula* is the identity
$$P(X + Y) = \sum_{i \ge 0}P^{[i]}(X)Y^i \quad \text{in } A[X, Y].$$
To prove it, expand $(X + Y)^j = \sum_i\binom{j}{i}X^{j - i}Y^i$, multiply by $c_j$, and sum over $j$. In characteristic $p$ the Hasse derivative is not the iterated derivative divided by $i!$. For example $(X^p)^{[p]} = 1$, but the $p$-th derivative of $X^p$ is $0$. In Mathlib the Hasse derivative is `Polynomial.hasseDeriv`, and the Taylor formula is `Polynomial.taylor`.

### Pseudo Cauchy sequences

**Definition 8.6.1 (pseudo Cauchy sequences, limits and type).** Let $L$ be a subfield of $\Omega^{\mathrm{alg}}$, with the restriction of $\nu$, and let $(a_r)_{r \ge 1}$ be a sequence in $L$.

1. The sequence is *pseudo Cauchy* if $\nu(a_{r''} - a_{r'}) > \nu(a_{r'} - a_r)$ for all $r < r' < r''$. Then we put $\gamma_r = \nu(a_{r + 1} - a_r)$.
2. Let $(a_r)$ be pseudo Cauchy. An element $c \in \Omega^{\mathrm{alg}}$ is a *limit* of $(a_r)$ if $\nu(c - a_r) = \gamma_r$ for each large $r$.
3. A pseudo Cauchy sequence $(a_r)$ in $L$ is of *transcendental type* over $L$ if for each $P \in L[X]$ the value $\nu(P(a_r))$ is constant for large $r$. Otherwise it is of *algebraic type* over $L$.

Lean: `Singularity.IsPseudoCauchySeq`, `Singularity.IsPseudoLimit` and `Singularity.IsTranscendentalType` (definitions only)

The notion of a limit in part 2 is the one of Theorem 4.2.6. Part 3 is Definition 3.23.12 for sequences indexed by $\mathbb{N}$. The Lean definition of a limit asks for $\nu(c - a_\rho) = \nu(a_\sigma - a_\rho)$ for all $\rho < \sigma$, and so for all indices and not only for the large ones. Lemma 8.6.2, part 2, shows that the two forms agree up to a tail of the sequence.

**Lemma 8.6.2 (elementary facts).** Let $(a_r)$ be a pseudo Cauchy sequence in a subfield of $\Omega^{\mathrm{alg}}$, with $\gamma_r = \nu(a_{r + 1} - a_r)$.

1. $\nu(a_{r'} - a_r) = \gamma_r$ for all $r < r'$, and the sequence $(\gamma_r)$ of real numbers is strictly increasing.
2. Let $c \in \Omega^{\mathrm{alg}}$ and $r_0 \ge 1$. These conditions are equivalent: (i) $\nu(c - a_r) = \gamma_r$ for each $r \ge r_0$; (ii) the values $\nu(c - a_r)$ for $r \ge r_0$ are strictly increasing; (iii) $\nu(c - a_\rho) = \nu(a_\sigma - a_\rho)$ for all $r_0 \le \rho < \sigma$. So $c$ is a limit of $(a_r)$ if and only if $\nu(c - a_r)$ is strictly increasing for large $r$.
3. Let $c \in \Omega^{\mathrm{alg}}$. Then either $\nu(c - a_r) = \gamma_r$ for each $r$, or there is $r_0$ such that $\nu(c - a_r)$ is constant for $r \ge r_0$, with a value less than $\gamma_r$ for each $r > r_0$.

Status: elementary. These are standard facts on pseudo Cauchy sequences [Kap42]. We give the proofs.

This statement is not in Lean.

*Proof.* (1) The value $\gamma_r$ is finite. Indeed $\nu(a_{r + 2} - a_{r + 1}) > \nu(a_{r + 1} - a_r)$, so $\nu(a_{r + 1} - a_r) < \infty$. This inequality also says $\gamma_{r + 1} > \gamma_r$. Fix $r$. We show $\nu(a_{r'} - a_r) = \gamma_r$ by induction on $r' > r$. For $r' = r + 1$ this is the definition. Let $r' > r$ with $\nu(a_{r'} - a_r) = \gamma_r$. We write $a_{r' + 1} - a_r = (a_{r' + 1} - a_{r'}) + (a_{r'} - a_r)$. The first term has a value greater than $\nu(a_{r'} - a_r) = \gamma_r$, because the sequence is pseudo Cauchy and $r < r' < r' + 1$. So the sum has the value $\gamma_r$.

(2) By part 1, $\nu(a_\sigma - a_\rho) = \gamma_\rho$ for $\rho < \sigma$. So (iii) says $\nu(c - a_\rho) = \gamma_\rho$ for $\rho \ge r_0$, and this is (i). By part 1, (i) gives (ii). Assume (ii). The values $\nu(c - a_r)$ for $r \ge r_0$ are finite, because a value $\infty$ has no larger value after it. Let $r \ge r_0$. We write $a_{r + 1} - a_r = (c - a_r) - (c - a_{r + 1})$. By (ii) the second term has the larger value. So $\gamma_r = \nu(c - a_r)$, and (i) holds.

(3) Put $\delta_r = \nu(c - a_r)$. Assume that $\delta_{r_0} < \gamma_{r_0}$ for some $r_0$. Let $r > r_0$. By part 1, $\nu(a_r - a_{r_0}) = \gamma_{r_0} > \delta_{r_0}$. So $\delta_r = \nu((c - a_{r_0}) - (a_r - a_{r_0})) = \delta_{r_0}$. So $\delta_r$ is constant for $r \ge r_0$, and $\delta_r = \delta_{r_0} < \gamma_{r_0} < \gamma_r$ for $r > r_0$. Assume next that $\delta_{r_1} > \gamma_{r_1}$ for some $r_1$. Then $\delta_{r_1 + 1} = \nu((c - a_{r_1}) - (a_{r_1 + 1} - a_{r_1})) = \gamma_{r_1} < \gamma_{r_1 + 1}$, and the first case applies with $r_0 = r_1 + 1$. If neither case occurs, then $\delta_r = \gamma_r$ for each $r$. $\square$

### The first level

**Lemma 8.6.3 (the first level).** Let $t \in \Omega$ be immediate over $K_0$, and let $\lambda = \Lambda(t)$.

1. $\lambda = \infty$ if and only if $t \in \bar K_0$.
2. Let $\lambda < \infty$. Then no $a \in K_0$ has $\nu(t - a) = \lambda$: the supremum is not attained. Also $m \ge 2$.
3. Let $\lambda < \infty$. Then there are $a_r \in K_0$, for $r \ge 1$, such that $\nu(t - a_r)$ is strictly increasing with the limit $\lambda$. Each such sequence $(a_r)$ is pseudo Cauchy, with $\gamma_r = \nu(t - a_r)$, and $t$ is a limit of it.
4. Let $\lambda < \infty$. Then no $b \in h(K_0)$ has $\nu(t - b) \ge \lambda$. Each sequence $(a_r)$ as in part 3 has no limit in $h(K_0)$.

Status: elementary, given Section 8.2. It is Lemma 3.57.3, parts 1 and 2. Part 1 is Lemma 8.2.7, part 3, and the proof cites it. We give the proof of the other parts, and we do not claim that it is new.

Lean: the first claim of part 2 is `Singularity.T4TaylorBound.exists_valuation_sub_lt_of_isImmediateOver` (tamnd/singularity-lean#724), for $t = t_1 \in F$: for each $a \in K_0$ with $a \ne t_1$ there is $a' \in K_0$ with $\nu(t_1 - a') > \nu(t_1 - a)$. The other claims are not in Lean in this form.

*Proof.* (1) This is Lemma 8.2.7, part 3.

(2) Let $a_0 \in K_0$. By part 1, $t \notin \bar K_0$, so $t \ne a_0$, and $\mu = \nu(t - a_0)$ is finite. The extension $K_0(t)/K_0$ is immediate, so $\mu \in \Gamma$, and $\mu = w(n)$ for some $n \in \mathbb{Z}^m$. The element $(t - a_0)/x^n$ of $K_0(t)$ has the value $0$. Its residue lies in the residue field of $K_0(t)$, which is $k$, and it is not $0$. So there is $c \in k^\times$ with $\nu((t - a_0)/x^n - c) > 0$. Then $\nu(t - a_0 - cx^n) > w(n) = \mu$, and $a_0 + cx^n \in K_0$. So $\nu(t - a_0) < \lambda$, and the supremum is not attained. Assume that $m = 1$. Then $\Gamma = \mathbb{Z}\nu(x_1)$ is a discrete subgroup of $\mathbb{R}$. The set $\{\nu(t - a) : a \in K_0\}$ lies in $\Gamma$, it is not empty, and it is bounded above by $\lambda < \infty$. Such a set has a largest element. This contradicts what we just proved. So $m \ge 2$.

(3) By part 2 the supremum $\lambda$ is not attained. So we can choose $a_1 \in K_0$, and then inductively $a_{r + 1} \in K_0$ with $\nu(t - a_{r + 1}) > \max(\nu(t - a_r), \lambda - 1/r)$. Then $\nu(t - a_r)$ is strictly increasing with the limit $\lambda$. Let $(a_r)$ be any such sequence, and put $\delta_r = \nu(t - a_r)$. For $r < r'$ we have $\delta_{r'} > \delta_r$, so $\nu(a_{r'} - a_r) = \nu((t - a_r) - (t - a_{r'})) = \delta_r$. So for $r < r' < r''$ we get $\nu(a_{r''} - a_{r'}) = \delta_{r'} > \delta_r = \nu(a_{r'} - a_r)$. So $(a_r)$ is pseudo Cauchy, $\gamma_r = \nu(a_{r + 1} - a_r) = \delta_r$, and $t$ is a limit.

(4) Let $b \in h(K_0)$ with $\nu(t - b) \ge \lambda$. If $t = b$, then $t \in h(K_0) \subseteq \bar K_0$ by Lemma 8.2.5, part 1, and $\lambda = \infty$ by part 1. This is false. So $\mu = \nu(t - b)$ is finite. The field $K_0$ is dense in $h(K_0)$ (Lemma 8.2.7, part 1), so there is $a \in K_0$ with $\nu(b - a) > \mu$. Then $\nu(t - a) = \nu((t - b) + (b - a)) = \mu \ge \lambda$, and this contradicts part 2. Now let $b \in h(K_0)$ be a limit of $(a_r)$. Then $\nu(b - a_r) = \gamma_r$ for each large $r$. So $\nu(t - b) \ge \min(\nu(t - a_r), \nu(a_r - b)) = \gamma_r$ for each large $r$, and $\nu(t - b) \ge \lambda$. We just showed that this is impossible. $\square$

In part 4 the density of $K_0$ in $h(K_0)$ is the key. It holds because $\bar K_0$ is henselian, so it contains $h(K_0)$. This is the fact (M2) of Section 3.55. In Lean it is `Singularity.T1HenselizationDense.henselizationDense_holds` (tamnd/singularity-lean#578), in the setting of Target T1.

### The lemma of Kaplansky on minima

**Lemma 8.6.4 (the minimum of affine functions).** Let $d \ge 0$, and let $\beta_0, \dots, \beta_d \in \mathbb{R} \cup \{\infty\}$, not all equal to $\infty$. Let $(\gamma_r)_{r \ge 1}$ be a strictly increasing sequence of real numbers. Then there are $r_0 \ge 1$ and an index $i_0$ with $\beta_{i_0} < \infty$ such that
$$\beta_{i_0} + i_0\gamma_r < \beta_i + i\gamma_r \quad \text{for each } r \ge r_0 \text{ and each } i \ne i_0.$$
So for $r \ge r_0$ the minimum $\varphi_r = \min_{0 \le i \le d}(\beta_i + i\gamma_r)$ is attained at exactly one index, the index $i_0$, which does not depend on $r$. If $i_0 = 0$, then $\varphi_r = \beta_0$ for each $r \ge r_0$. If $i_0 \ge 1$, then $\varphi_r$ is strictly increasing for $r \ge r_0$.

Status: elementary. It is the lemma of [Kap42] on the values of a polynomial along a pseudo Cauchy sequence, in the form that we use. We give the proof.

This statement is not in Lean.

*Proof.* Let $I$ be the set of the indices $i$ with $\beta_i < \infty$. It is not empty. Let $i < j$ be in $I$, and put $D_r = (\beta_j + j\gamma_r) - (\beta_i + i\gamma_r) = (\beta_j - \beta_i) + (j - i)\gamma_r$. Then $D_{r + 1} - D_r = (j - i)(\gamma_{r + 1} - \gamma_r) > 0$, so $(D_r)$ is strictly increasing. If $D_r > 0$ for some $r$, let $r_{ij}$ be such an $r$. Then $D_r > 0$ for each $r \ge r_{ij}$. Otherwise $D_r \le 0$ for each $r$, and then $D_r < D_{r + 1} \le 0$. So $D_r < 0$ for each $r$, and we put $r_{ij} = 1$. In both cases $D_r$ is not $0$ and has a constant sign for $r \ge r_{ij}$. Let $r_0$ be the largest of $1$ and the numbers $r_{ij}$. There are finitely many pairs, so $r_0$ exists. For $r \ge r_0$ the numbers $\beta_i + i\gamma_r$ with $i \in I$ are pairwise distinct, and their order does not depend on $r$. Let $i_0 \in I$ be the index of the least of them. For $i \notin I$ we have $\beta_i + i\gamma_r = \infty$, which is larger. This gives the inequality. If $i_0 = 0$, then $\varphi_r = \beta_0$. If $i_0 \ge 1$, then $\varphi_r = \beta_{i_0} + i_0\gamma_r$, and it is strictly increasing because $(\gamma_r)$ is. $\square$

The hypothesis that $(\gamma_r)$ is strictly increasing cannot be dropped (Exercise 2).

### The transcendental type

**Lemma 8.6.5 (the transcendental type over the henselization).** Let $t \in \Omega$ be immediate over $K_0$ with $\lambda = \Lambda(t) < \infty$, and let $(a_r)$ be a sequence as in Lemma 8.6.3, part 3. Then $(a_r)$ is a pseudo Cauchy sequence in $h(K_0)$ of transcendental type over $h(K_0)$: for each $P \in h(K_0)[X]$ the value $\nu(P(a_r))$ is constant for large $r$.

Status: a consequence of Lemma 5.11.1, part 2, which is a result of this project with a written proof and no use of [Kuh10, Theorem 1.1]. The second proof below uses Theorem 4.2.6 ([Kap42, Theorem 3]) or Lemma 6.23.3, together with the algebraic maximality of $h(K_0)$.

This statement is not in Lean.

*Proof.* By Lemma 8.6.3, parts 3 and 4, the sequence $(a_r)$ is pseudo Cauchy in $K_0 \subseteq h(K_0)$, and it has no limit in $h(K_0)$. By Lemma 8.6.2, part 2, it does not matter which of the usual forms of the notion of a limit we use.

First proof. We apply Lemma 5.11.1 with $N = \Omega$ and $w_i = x_i$. The field $\Omega$ is henselian by Lemma 8.2.4, part 1. It contains $k$, the valuation is trivial on $k$, and its values are real. The values $\nu(x_1), \dots, \nu(x_m)$ are linearly independent over $\mathbb{Q}$. So the hypotheses hold, $K' = K_0$, and $h_N(K') = h(K_0)$. Part 2 of Lemma 5.11.1 says that each pseudo Cauchy sequence in $h(K_0)$ with no limit in $h(K_0)$ is of transcendental type. This applies to $(a_r)$.

Second proof. The field $L = h(K_0)$ is algebraically maximal: it has no proper immediate algebraic extension. This is Lemma 5.11.1, part 2, again. For a monomial base inside a Hahn field it is also Theorem 4.2.5, which quotes [Kuh10, Theorem 1.1] (see also Lemma 5.11.1, part 3). Assume that some $P \in L[X]$ has a value $\nu(P(a_r))$ that is not eventually constant. The sequence $(a_r)$ is pseudo Cauchy in $L$ with no limit in $L$. So Theorem 4.2.6, applied to the sequence $(a_{r + 1})_{r \ge 0}$, gives a proper immediate algebraic extension of $L$. This contradicts the algebraic maximality. In place of Theorem 4.2.6 one can use Lemma 6.23.3, which has a written proof: $L$ is henselian with real values, and a sequence of algebraic type with no limit in $L$ gives an element $\alpha \notin L$ with $L(\alpha)/L$ immediate. $\square$

In Lean the algebraic maximality of the henselization of a field with free values is `Singularity.isAlgebraicallyMaximalIn_henselization_of_hasFreeValues`, for an algebraically closed ambient field. The Lean proof of the Taylor bound (tamnd/singularity-lean#724) does not state Lemma 8.6.5. It uses the filter of the approximations of $t_1$ (`Singularity.approxFilter`) in place of the sequence $(a_r)$, and Lemma 5 of Kaplansky (`Singularity.exists_eventually_valuation_eval_eq`) gives the constant values near $t_1$ for each polynomial over $K_0$.

**Lemma 8.6.6 (the values at the limit).** Let $t$, $\lambda$ and $(a_r)$ be as in Lemma 8.6.5, and let $P \in h(K_0)[X]$ be nonzero. Then $P(t) \ne 0$. There is $r_0$ such that for each $r \ge r_0$:

1. $\nu(P(a_r)) = \nu(P(t))$;
2. $\nu(P^{[i]}(t)) + i\gamma_r > \nu(P(t))$ for each $i \ge 1$.

In particular $t$ is transcendental over $h(K_0)$, and so over $K_0$.

Status: a result of this project, from Lemma 8.6.5 by the method of [Kap42]. We do not claim that it is new.

Lean: `Singularity.T9Kaplansky.exists_valuation_eval_eq_aeval` and `Singularity.T9Kaplansky.exists_valuation_aeval_hasseDeriv_mul_lt` (tamnd/singularity-lean#694) prove a general form, for a pseudo Cauchy sequence of transcendental type over any field. The form of this lemma, with $h(K_0)$ and the limit $t$, is not in Lean.

*Proof.* Let $d = \deg P$, and put $\beta_i = \nu(P^{[i]}(t))$ for $0 \le i \le d$, with $\beta_i = \infty$ if $P^{[i]}(t) = 0$. The value $\beta_d$ is the value of the leading coefficient of $P$, so it is finite. The Taylor formula with $X = t$ and $Y = a_r - t$ gives
$$P(a_r) = \sum_{i = 0}^dP^{[i]}(t)(a_r - t)^i.$$
The term of index $i$ has the value $\beta_i + i\gamma_r$, because $\nu(a_r - t) = \gamma_r$. The sequence $(\gamma_r)$ is strictly increasing. Lemma 8.6.4 gives $r_0$ and $i_0$ such that for $r \ge r_0$ the term of index $i_0$ has a value strictly less than the values of all the other terms. So $\nu(P(a_r)) = \beta_{i_0} + i_0\gamma_r$ for $r \ge r_0$. If $i_0 \ge 1$, this value is strictly increasing in $r$, and it is not eventually constant. This contradicts Lemma 8.6.5. So $i_0 = 0$. Then $\beta_0 < \infty$, that is, $P(t) \ne 0$. For $r \ge r_0$ we get $\nu(P(a_r)) = \beta_0 = \nu(P(t))$ and $\beta_0 < \beta_i + i\gamma_r$ for each $i \ge 1$. For $i > d$ the derivative $P^{[i]}$ is $0$, and part 2 is clear. Each nonzero $P \in h(K_0)[X]$ has $P(t) \ne 0$, so $t$ is transcendental over $h(K_0)$. $\square$

The proof expands $P(a_r)$ at the point $t$. Lemma 4.2.22 expands $P(t)$ at the points $a_r$ and uses an induction on the degree. The expansion at $t$ needs no induction, because the hypothesis of transcendental type is used only for $P$ itself and not for its derivatives.

### The Taylor bound

**Theorem 8.6.7 (the Taylor bound at the first level).** Let $t \in \Omega$ be immediate over $K_0$ with $\lambda = \Lambda(t) < \infty$.

1. For each nonzero $f \in h(K_0)[X]$ and each $i \ge 1$,
$$\nu(f^{[i]}(t)) + i\lambda > \nu(f(t)),$$
and $f(t) \ne 0$.
2. Let $\varepsilon \ge 0$ be a real number, and let $y \in \Omega^{\mathrm{alg}}$ with $\nu(y - t) \ge \lambda + \varepsilon$. Then for each nonzero $f \in h(K_0)[X]$,
$$\nu(f(y) - f(t)) > \nu(f(t)) + \varepsilon.$$
So $\nu(f(y)) = \nu(f(t))$ and $f(y) \ne 0$. In particular $y$ is transcendental over $h(K_0)$, and so over $K_0$.

Status: a result of this project. The proof is new in this text, and it follows the plan of the Lean proof (tamnd/singularity-lean#676). We did not search the literature for this statement, and we do not claim that it is new. The proof is not in a journal, and no second person has checked it.

Lean: part 1 for $f \in K_0[X]$ and $t = t_1 \in F$ is `Singularity.T4TaylorBound.taylorBound` (tamnd/singularity-lean#724, box E4). It has an element $e \ne 0$ with $\nu(e) \ge \lambda$ in the place of $\lambda$: $\nu(f^{[i]}(t_1)) + i\nu(e) > \nu(f(t_1))$. This follows from part 1, because $i\nu(e) \ge i\lambda$, and it is the form that the Newton iteration of Section 8.7 needs. The abstract form is `Singularity.T4TaylorBound.taylor_of_isAlgebraicallyMaximalIn`. Part 2, with $\nu(e)$ in the place of $\lambda$ and $y \in F$, is `Singularity.T4Perturbation.valuation_aeval_sub_aeval_mul_lt`. The form with $f \in h(K_0)[X]$ is not in Lean.

*Proof.* (1) Let $(a_r)$ be a sequence as in Lemma 8.6.3, part 3. Lemma 8.6.6 gives $f(t) \ne 0$ and $r_0$ such that $\nu(f^{[i]}(t)) + i\gamma_{r_0} > \nu(f(t))$ for each $i \ge 1$. We have $\gamma_{r_0} < \lambda$, because $(\gamma_r)$ is strictly increasing with the limit $\lambda$. So for $i \ge 1$,
$$\nu(f^{[i]}(t)) + i\lambda > \nu(f^{[i]}(t)) + i\gamma_{r_0} > \nu(f(t)).$$
If $f^{[i]}(t) = 0$, the left side is $\infty$, and the claim is clear.

(2) The Taylor formula with $X = t$ and $Y = y - t$ gives $f(y) - f(t) = \sum_{i \ge 1}f^{[i]}(t)(y - t)^i$, a finite sum. Let $i \ge 1$. By part 1 the term of index $i$ has the value
$$\nu(f^{[i]}(t)) + i\nu(y - t) \ge \big(\nu(f^{[i]}(t)) + i\lambda\big) + i\varepsilon > \nu(f(t)) + i\varepsilon \ge \nu(f(t)) + \varepsilon.$$
Each of the finitely many terms has a value greater than $\nu(f(t)) + \varepsilon$, so their sum has one too. Since $\varepsilon \ge 0$, we get $\nu(f(y) - f(t)) > \nu(f(t))$, so $\nu(f(y)) = \nu(f(t))$. This value is finite by part 1, so $f(y) \ne 0$. $\square$

Part 2 with $y = t$ and $\varepsilon = 0$ is the transcendence of $t$. Part 2 with $\varepsilon > 0$ is the estimate that the Newton iteration of Section 8.7 needs.

**Corollary 8.6.8 (algebraic elements are farther than $\lambda$).** Let $t \in \Omega$ be immediate over $K_0$ with $\lambda = \Lambda(t) < \infty$. Then $\nu(t - \beta) < \lambda$ for each $\beta \in \Omega^{\mathrm{alg}}$ that is algebraic over $K_0$.

Status: a result of this project, with the status of Theorem 8.6.7. For a monomial base inside a Hahn field it is also Proposition 4.2.41, part 1, which uses [Kuh10, Theorem 1.1] in place of Lemma 8.6.5.

Lean: an abstract form is `Singularity.T4TaylorBound.exists_valuation_le_of_aeval_eq_zero` (tamnd/singularity-lean#724, box E3). Let $K$ be dense in a field $H$ that is algebraically maximal in an algebraically closed field, let $\alpha$ have a finite distance to $K$ and no best approximation in $K$, and let $\gamma$ be a root of a nonzero polynomial over $K$. Then some $a \in K$ has $\nu(\alpha - a) \ge \nu(\gamma - \alpha)$. For $K = K_0$, $H = h(K_0)$ and $\alpha = t$, the element $a$ is not a best approximation, so $\nu(t - \gamma) \le \nu(t - a) < \lambda$. This is the claim of the corollary.

*Proof.* Let $\beta$ be algebraic over $K_0$, and assume that $\nu(\beta - t) \ge \lambda$. Let $q \in K_0[X]$ be the minimal polynomial of $\beta$ over $K_0$. Theorem 8.6.7, part 2, with $y = \beta$ and $\varepsilon = 0$, gives $q(\beta) \ne 0$. This is false. $\square$

A second proof does not use Theorem 8.6.7. It uses only Lemma 8.6.5 and Lemma 8.6.2. Assume that $\nu(\beta - t) \ge \lambda$, and let $q = \prod_j(X - \beta_j)$ be the minimal polynomial of $\beta$ over $K_0$, with its roots $\beta_j$ in $\Omega^{\mathrm{alg}}$, repeated with multiplicity. For $\beta_j = \beta$ we have $\nu(\beta - a_r) = \gamma_r$ for each $r$, because $\nu(t - a_r) = \gamma_r < \lambda \le \nu(t - \beta)$. By Lemma 8.6.2, part 3, each value $\nu(a_r - \beta_j)$ is either equal to $\gamma_r$ for each $r$ or constant for large $r$. So $\nu(q(a_r)) = \sum_j\nu(a_r - \beta_j)$ is, for large $r$, a constant plus $e\gamma_r$, where $e \ge 1$ is the number of the indices of the first kind. So $\nu(q(a_r))$ is strictly increasing for large $r$. This contradicts Lemma 8.6.5, because $q \in K_0[X] \subseteq h(K_0)[X]$.

**Remark 8.6.9 (the route through the roots).** The second proof of Corollary 8.6.8 gives a second proof of Theorem 8.6.7, part 1. Let $f \in h(K_0)[X]$ be nonzero of degree $d \ge 1$, with leading coefficient $c$, and write $f = c\prod_{j = 1}^d(X - \beta_j)$ in $\Omega^{\mathrm{alg}}[X]$. Each $\beta_j$ is algebraic over $h(K_0)$, so it is algebraic over $K_0$, and $\nu(t - \beta_j) < \lambda$ by Corollary 8.6.8. In particular $f(t) \ne 0$. The Taylor formula and the product give
$$\sum_{i \ge 0}f^{[i]}(t)Y^i = f(t + Y) = c\prod_j(t - \beta_j + Y) = f(t)\prod_j\Big(1 + \frac{Y}{t - \beta_j}\Big).$$
So $f^{[i]}(t) = f(t)\,e_i\big((t - \beta_1)^{-1}, \dots, (t - \beta_d)^{-1}\big)$, where $e_i$ is the elementary symmetric polynomial of degree $i$. Each monomial of $e_i$ is a product of $i$ factors $(t - \beta_j)^{-1}$ with distinct $j$, and it has a value greater than $-i\lambda$. So $\nu(f^{[i]}(t)) - \nu(f(t)) > -i\lambda$. In tamnd/singularity-lean#676 box E3 is Corollary 8.6.8, and box E4 is Theorem 8.6.7, part 1. The merged Lean proof (tamnd/singularity-lean#724) goes from E3 to E4 in another way: with Lemmas 5 and 8 of Kaplansky, and not with the roots of $f$ (Section 8.10, Remark 8.10.8).

**Remark 8.6.10 (relation to Sections 3.52, 3.57, 4.2 and 5.14).** Let $L$ be the henselization of $K_0(t)$ in $\Omega$, and let $\partial^{[\alpha]}$ be the Hasse derivatives of Lemma 3.52.2 for $\zeta = (t, x_1, \dots, x_m)$. For $g = f(t)$ with $f \in K_0[X]$ and $\alpha = (i, 0, \dots, 0)$ we have $\partial^{[\alpha]}(g) = f^{[i]}(t)$. So Theorem 8.6.7, part 1, is the inequality of Definition 3.52.3 with $C_0 = \lambda$, for these $\alpha$ and $g$, and in a strict form. Lemma 3.57.3, part 3, gives the inequality for all $\alpha \in \mathbb{N}^{m + 1}$ and all $g \in L$, through Lemma 3.52.12, part 4. Section 8.7 does not need this. For a monomial base inside a Hahn field, Lemmas 4.2.22 and 4.2.23 and Corollary 4.2.24 contain Lemmas 8.6.5 and 8.6.6. The inequality $(\mathrm{T}_r)$ of Lemma 5.14.2, part 3, is the analogue of Lemma 8.6.6, part 2, at the points $b_r$ in place of the limit.

### Examples

**Example 8.6.11 (degree one: the constant $\lambda$ is sharp).** Let $f = X - b$ with $b \in h(K_0)$. Then $f^{[1]} = 1$, and Theorem 8.6.7 says $\lambda > \nu(t - b)$. This is Lemma 8.6.3, part 4. The constant $\lambda$ cannot be replaced by a smaller number $\gamma$. Indeed, there is $a \in K_0$ with $\nu(t - a) > \gamma$, and for $f = X - a$ we get $\nu(f^{[1]}(t)) + \gamma = \gamma < \nu(f(t))$.

This statement is not in Lean.

**Example 8.6.12 (one variable).** Let $m = 1$. By Lemma 8.6.3, part 2, each $t \in \Omega$ that is immediate over $K_0$ has $\lambda = \infty$, so $t \in \bar K_0$. For example, let $\Omega = k((x_1))$ with the $x_1$-adic valuation. Each $t \in \Omega$ is the limit of its partial sums, which lie in $K_0$. So Theorem 8.6.7 has content only for $m \ge 2$.

This statement is not in Lean.

**Example 8.6.13 (an element with $\lambda = 1$).** Let $k = \bar{\mathbb{F}}_p$, let $\Gamma_H = \mathbb{Z} + \mathbb{Z}\sqrt{2}$, and let $H = k((x^{\Gamma_H}))$ be the Hahn field of Section 3.54: its elements are the formal sums $b = \sum_\delta b_\delta x^\delta$ with $b_\delta \in k$ and a well ordered support $\operatorname{supp}(b) \subseteq \Gamma_H$, and $\nu(b) = \min\operatorname{supp}(b)$. It is complete and henselian (Lemma 3.54.1, part 1), and its value group is $\Gamma_H$ and its residue field is $k$. Let $m = 2$, $x_1 = x^1$ and $x_2 = x^{\sqrt{2}}$. Then $\Gamma = \Gamma_H$. Write $(\sqrt{2} - 1)^s = A_s + B_s\sqrt{2}$ with $A_s, B_s \in \mathbb{Z}$, and let $n_s = (1 - A_s, -B_s)$ for $s \ge 1$, as in Example 3.52.16. Then $w(n_s) = 1 - (\sqrt{2} - 1)^s$. For example $n_1 = (2, -1)$, $n_2 = (-2, 2)$ and $n_3 = (8, -5)$, with the values $2 - \sqrt{2}$, $2\sqrt{2} - 2$ and $8 - 5\sqrt{2}$. Let
$$t = \sum_{s \ge 1}x^{w(n_s)} \in H, \qquad a_r = \sum_{s = 1}^rx^{n_s} \in K_0.$$
Then $t$ is immediate over $K_0$, $\Lambda(t) = 1$, and $\nu(t - a_r) = w(n_{r + 1})$. So Theorem 8.6.7 applies with $\Omega = H$ and $\lambda = 1$.

This statement is not in Lean.

*Proof.* The exponents $w(n_s)$ increase strictly with the limit $1$, so the support of $t$ is well ordered, and $t \in H$. The difference $t - a_r$ is the sum of the terms with $s > r$, so $\nu(t - a_r) = w(n_{r + 1})$, which tends to $1$. So $\Lambda(t) \ge 1$. The field $K_0(t)$ lies in $H$, so $\Gamma \subseteq \Gamma_{K_0(t)} \subseteq \Gamma_H = \Gamma$, and in the same way its residue field is $k$. So $t$ is immediate over $K_0$.

We show that $\nu(t - a) < 1$ for each $a \in K_0$. Let $a = P/Q$ with $P, Q \in k[x_1, x_2]$ and $Q \ne 0$. The monomials of $Q$ have distinct values. Let $cx^{\delta}$ be the monomial of $Q$ of least value. Then $Q = cx^{\delta}(1 - u)$, where $u$ is a finite sum of terms $c_jx^{e_j}$ with $c_j \in k$, $e_j \in \mathbb{Z}^2$ and $w(e_j) > 0$. Let $S$ be the set of the sums $\sum_jl_jw(e_j)$ with $l_j \in \mathbb{N}$. Each $u^l$ has its support in $S$, and $1/(1 - u) = \sum_{l \ge 0}u^l$ in $H$. So $\operatorname{supp}(1/(1 - u)) \subseteq S$. Let $\mu > 0$ be the least $w(e_j)$. An element $\sum_jl_jw(e_j)$ of $S$ that is at most $B$ has $\sum_jl_j \le B/\mu$. So $S \cap (-\infty, B]$ is finite for each real $B$. The support of $a$ lies in the union of the finitely many translates $\operatorname{supp}(P) - w(\delta) + S$. So $\operatorname{supp}(a) \cap (-\infty, 1)$ is finite. Assume that $\nu(t - a) \ge 1$. Then $t$ and $a$ have the same coefficient at each exponent less than $1$. The series $t$ has the coefficient $1$ at the infinitely many exponents $w(n_s) < 1$. So $\operatorname{supp}(a) \cap (-\infty, 1)$ is infinite, which is false. So $\Lambda(t) \le 1$, and $\Lambda(t) = 1$. $\square$

In this example, Lemma 8.6.6 says that $t$ is transcendental over $K_0$. The proof above is a special case of the method of Lemma 3.54.10, which relates a distance to the least accumulation point of a support. In Section 8.9 this element is the first level $t_1$ of an example in dimension 4.

### What this section does not prove

- It does not prove the algebraic maximality of $h(K_0)$. Lemma 8.6.5 takes it from Lemma 5.11.1, part 2, or from Theorem 4.2.5.
- It does not prove the analytic bound of Lemma 3.57.3, part 3, in all the variables. Theorem 8.6.7 bounds only the derivatives in $t$ of polynomials in $t$.
- It says nothing on local uniformization or on the property M. These come in Sections 8.8 and 8.9. Resolution of singularities in characteristic $p$ in dimension 4 or more stays open.

### Exercises

1. Let $a \in h(K_0)$ and $f = (X - a)^p$. Compute $f^{[i]}$ for $0 \le i \le p$, and check Theorem 8.6.7, part 1, for $f$. Hint: $(X + Y - a)^p = (X - a)^p + Y^p$, so $f^{[i]} = 0$ for $0 < i < p$ and $f^{[p]} = 1$. The bound for $i = p$ is Lemma 8.6.3, part 4.
2. Show that Lemma 8.6.4 fails without the hypothesis that $(\gamma_r)$ is strictly increasing. Hint: take $d = 1$, $\beta_0 = 0$, $\beta_1 = -1$ and $\gamma_r = 1$ for each $r$.
3. Show that Theorem 8.6.7, part 1, fails for polynomials with coefficients in $\Omega$. Hint: take $f = X - t$, or $f = X - t'$ with $t' \in \Omega$ and $\nu(t - t') > \lambda$.
4. In Lemma 8.6.2, part 3, let $c$ be such that $\nu(c - a_r)$ is eventually constant with the value $\delta$. Show that $\nu(c - t) = \delta$ for each limit $t$ of $(a_r)$, and that $\delta < \lambda = \lim_r\gamma_r$. Hint: compare $c - t$ with $c - a_r$ for large $r$.
5. In Example 8.6.13 let $p \ne 2$ and $f = X^2$. Check Theorem 8.6.7, part 1, for $i = 1$ and $i = 2$ by a direct computation of the values. Hint: $\nu(t) = 2 - \sqrt{2}$, $f^{[1]} = 2X$ and $f^{[2]} = 1$.
6. Let $t$ be as in Theorem 8.6.7, and let $y \in \Omega$ with $\nu(y - t) \ge \lambda$. Show that there is exactly one homomorphism of rings $h(K_0)[t] \to h(K_0)[y]$ over $h(K_0)$ that sends $t$ to $y$, that it is injective, and that it keeps the values. Hint: $t$ and $y$ are transcendental over $h(K_0)$, and Theorem 8.6.7, part 2, with $\varepsilon = 0$ gives $\nu(f(y)) = \nu(f(t))$.

### Status

- Lemmas 8.6.2 and 8.6.4 are elementary, with proofs. Lemma 8.6.3 is Lemma 3.57.3, parts 1 and 2, with a proof.
- Lemma 8.6.5 rests on the algebraic maximality of $h(K_0)$. In the first proof this is Lemma 5.11.1, part 2, which has a written proof in Part 5 and does not use [Kuh10, Theorem 1.1]. Lemma 5.11.1 is not in Lean (tamnd/singularity-lean#580).
- Lemma 8.6.6, Theorem 8.6.7 and Corollary 8.6.8 are results of this project. The proofs are new in this text. We did not search the literature for these statements, and we do not claim that they are new. No second person has checked them, and no outside expert has read them.
- In Lean there are the definitions of Definition 8.6.1 and a general form of Lemma 8.6.6 (tamnd/singularity-lean#694). Theorem 8.6.7 for $f \in K_0[X]$, with an element $e$ with $\nu(e) \ge \lambda$ in the place of $\lambda$, Corollary 8.6.8 in an abstract form, and the first claim of Lemma 8.6.3, part 2, are proved in Lean (tamnd/singularity-lean#724, boxes E2 to E4). The Lean proof uses filters in place of pseudo Cauchy sequences. So Lemmas 8.6.2, 8.6.4 and 8.6.5 and the other parts of Lemma 8.6.3 are not in Lean in the form of this section.
- A reading of Part 8 inside the project (research notes, full-reading-1-chapter8) checked each proof of this section as a referee and as a student. It replaced the second proof of Lemma 8.6.3, part 1, by a citation of Lemma 8.2.7, part 3, and it made the setting cite the parts of Section 8.2 that it uses. It found no false step. No outside expert has read this section.

### Notes and references

The method is the method of pseudo Cauchy sequences of Kaplansky: a polynomial along a pseudo Cauchy sequence has a value that is eventually constant or eventually strictly increasing. Here it is used at the limit $t$ in place of the points of the sequence.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: the lemma on the values of polynomials along a pseudo Cauchy sequence (Lemma 8.6.4) and Theorem 3, in the form of Theorem 4.2.6, in the second proof of Lemma 8.6.5.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used only through Theorem 4.2.5, in the second proof of Lemma 8.6.5. The first proof does not use it.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions, henselizations and the extension of the valuation to an algebraic closure, through the facts (F1), (F2) and (F6) of Section 7.2.
