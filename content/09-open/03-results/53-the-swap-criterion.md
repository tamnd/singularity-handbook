---
title: The swap criterion for an Artin-Schreier defect step
nodes: []
sources: [Kap42, Kuh10, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The swap criterion for an Artin-Schreier defect step

This section reports the fifty-third research result. Let $k$ be algebraically closed of characteristic $p > 0$, let $m \ge 2$, let $K_0 = k(x_1, \dots, x_m)$ with a valuation whose values $\nu(x_i)$ are linearly independent over $\mathbb{Q}$, and let $E = K_0(t)$ be an immediate extension with a finite distance $\lambda$ of $t$ to $K_0$. Let $N = E^h$. An Artin-Schreier defect step over $N$ is an immediate extension $H = N(\theta)$ of degree $p$ with $\theta^p - \theta = f \in N$. We give a test for the step: a *swap criterion*. If some representative $g = f - (c^p - c)$ of the class of $f$ is near a linear function $A + Bt$ of $t$, in the sense that $\nu(g - A - Bt) > \nu(B) + \lambda$, then $H$ is the henselization of $k(x, \theta - c)$, and the system $(\theta - c, x)$ is analytically bounded in the sense of Section 3.52. With Theorem 3.52.13 this gives the property M, a good ring and local uniformization for each field $F$ of the defect case of Proposition 3.50.12 over such a base $E$ that satisfies the test. For a polynomial representative $g = h(t)$ the test is the equation $J(h) = 1$ for an integer $J(h)$, the dominant index. We prove that $J(h)$ is always a power of $p$. So each representative of degree less than $p$ passes the test. We do not know whether each defect step has a representative that passes the test (Problem 3.53.20). The section does not solve Problem 3.50.20, and it does not prove local uniformization in characteristic $p$ and dimension 4 or more.

### The idea

Let $g = h(t)$ with $h \in K[T]$, where $K$ is the henselization of $K_0$ inside $N$. The Taylor formula at $t$ gives $h(a) - h(t) = \sum_{j \ge 1}h^{[j]}(t)(a - t)^j$. If $a$ is near $t$, at a distance $\gamma$ below $\lambda$, the term of index $j$ has the value $\beta_j + j\gamma$, with $\beta_j = \nu(h^{[j]}(t))$. When $\gamma$ goes up to $\lambda$, one index wins: the largest index $J(h)$ where $j \mapsto \beta_j + j\lambda$ has its minimum. If $J(h) = 1$, the linear term wins, and $h(t)$ is near the linear function $h(a) + h^{[1]}(a)(t - a)$. Then the element $t' = a + (h(t) - h(a))/h^{[1]}(a)$ lies in $K(\theta)$, because $h(t) = \theta^p - \theta$, and it is nearer to $t$ than $\lambda$. Theorem 3.52.6 then shows that $t'$ and $x$ generate the same henselization as $t$ and $x$. So $\theta$ and $x$ generate $H$ up to henselization: we *swap* $t$ for $\theta$.

The dominant index is a power of $p$ for a reason of binomial coefficients. If $p$ does not divide $\binom{k}{i}$, then the Hasse derivative of order $k - i$ of $h^{[i]}$ is $\binom{k}{i}h^{[k]}$, and a bound on the logarithmic derivatives of a polynomial at $t$ gives $\beta_i + i\lambda < \beta_k + k\lambda$. So the index $k$ is not a minimum unless $k$ is a power of $p$.

### Setting

In this section $k$ is an algebraically closed field of characteristic $p > 0$, and $m \ge 2$. All valuations are trivial on $k$, and they have real values. We write $\wp(y) = y^p - y$, as in Section 3.50. Let $x_1, \dots, x_m$ be elements of a valued field such that $\nu(x_1), \dots, \nu(x_m)$ are linearly independent over $\mathbb{Q}$. Let $K_0 = k(x) = k(x_1, \dots, x_m)$, let $w(n) = \sum_in_i\nu(x_i)$ for $n \in \mathbb{Z}^m$, and let $\Gamma = w(\mathbb{Z}^m)$. The monomials $x^n$ have pairwise distinct values, so the $x_i$ are algebraically independent over $k$, and $\nu(\sum_nc_nx^n) = \min\{w(n) : c_n \ne 0\}$. So $\nu$ on $K_0$ is the monomial valuation of Volume 5, Section 4.5, with $u_i = x_i$, value group $\Gamma$ and residue field $k$.

Let $(H, \nu)$ be a henselian valued field that contains $K_0$. We use the notation $h_H(E_1)$ of Section 3.52 for the henselization of a subfield $E_1$ inside $H$, and Lemma 3.52.1. Let $K_H = h_H(K_0)$. It is a henselization of $K_0$, so it is isomorphic to $K_0^h$ as a valued field over $K_0$. By Volume 5, Corollary 4.5.6, the field $K_H$ is henselian, defectless and algebraically maximal, and each pseudo Cauchy sequence in $K_H$ with no limit in $K_H$ is of transcendental type (Definition 3.23.12). The completion of $K_0$ is henselian by fact (b) of Section 3.45, so by fact (a) the field $K_H$ embeds in it over $K_0$, and $K_0$ is dense in $K_H$.

For an element $y$ of a valued field extension of $K_0$ we put $\Lambda(y) = \sup_{a \in K_0}\nu(y - a)$, the *distance* of $y$ to $K_0$. It is a real number or $\infty$.

*The base.* We fix $x$ as above and an element $t$ of a valued field extension of $K_0$ such that $E = K_0(t) = k(x, t)$ is an immediate extension of $K_0$ and $\lambda = \Lambda(t) < \infty$. Let $N = E^h$, and let $K = h_N(K_0)$. By Lemma 3.53.1 below with $H = N$, the element $t$ is transcendental over $K$. The extension $N/K$ is immediate, because $N/E$, $E/K_0$ and $K/K_0$ are immediate. By Lemma 3.52.1 (2), $N = h_N(K(t))$. The field $E$ is in the Setting of Section 3.50: it has transcendence degree $m + 1$, rank one, the value group $\Gamma$ of rational rank $m$, and the residue field $k$. By Proposition 3.50.7, statement (3) with $F = E$, the field $E$ has a good ring. We fix a sequence $(a_r)$ in $K_0$ as in Lemma 3.53.1 (2) for $y = t$, and we write $\gamma_r = \nu(t - a_r)$.

*Hasse derivatives.* For a field $L$ and $h \in L[T]$ we define $h^{[j]} \in L[T]$ by $h(T + Z) = \sum_{j \ge 0}h^{[j]}(T)Z^j$ in $L[T, Z]$. Then $h(b) = \sum_jh^{[j]}(a)(b - a)^j$ for $a, b \in L$, and $(h^{[i]})^{[j]} = \binom{i + j}{i}h^{[i + j]}$. For $h = T^n$ this is $\binom{n}{i}\binom{n - i}{j} = \binom{i + j}{i}\binom{n}{i + j}$, and the general case follows by linearity.

*Relation to Problem 3.50.20.* Let $F = E(\theta)$ with $\wp(\theta) = f \in E$ be in case 3 (defect) of Proposition 3.50.12. By Step 3 of the proof of that proposition, $F^h = N(\theta)$ has degree $p$ over $N$. The extension $F^h/N$ is immediate, and $\theta \notin N$. So $(F^h, \theta, f)$ is an Artin-Schreier defect step over $N$ in the sense of Definition 3.53.7.

*Why $m \ge 2$.* For $m = 1$ the group $\Gamma = \mathbb{Z}\nu(x_1)$ is discrete. By Lemma 3.53.1 (1) the values $\nu(t - a)$ with $a \in K_0$ lie in $\Gamma$, and they are bounded above by $\lambda$. So they have a maximum, and this is against Lemma 3.53.1 (1). So for $m = 1$ there is no such $t$ (Exercise 1).

### The distance and the bound

**Lemma 3.53.1 (immediate elements with a finite distance).** Let $(H, \nu)$ be a henselian valued field that contains $K_0$, let $K_H = h_H(K_0)$, and let $y \in H$ such that $K_0(y)/K_0$ is immediate and $\Lambda(y) < \infty$.

1. For each $a \in K_0$ the value $\nu(y - a)$ lies in $\Gamma$. The supremum $\Lambda(y)$ is not a maximum.
2. There are $a_r \in K_0$, for $r \ge 1$, such that $\gamma_r = \nu(y - a_r)$ is strictly increasing with the limit $\Lambda(y)$ and $\gamma_1 > \nu(y)$. For such a sequence, $\nu(a_r) = \nu(y)$, and $\nu(a_s - a_r) = \gamma_r$ for $s > r$. So $(a_r)$ is a pseudo Cauchy sequence, and $y$ is a limit.
3. The sequence $(a_r)$ has no limit in $K_H$, and $\sup_{c \in K_H}\nu(y - c) = \Lambda(y)$ is not a maximum.
4. The element $y$ is transcendental over $K_H$, and $((y, x), \nu)$ is analytically bounded (Definition 3.52.3) on $k(x, y)$, with the bound $C_0 = \Lambda(y)$ and $C_i = \nu(x_i) + \Lambda(y) - \nu(y)$ for $1 \le i \le m$.

Status: a result of this project, with cited input through Lemma 3.52.12 and Volume 5, Corollary 4.5.6. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* 1. The element $y$ is not in $K_0$, because $\Lambda(y) < \infty$. Let $a \in K_0$. Then $y - a \ne 0$ lies in $K_0(y)$, and this extension of $K_0$ is immediate, so $\delta = \nu(y - a) \in \Gamma$. Write $\delta = w(n)$ with $n \in \mathbb{Z}^m$. The element $(y - a)/x^n$ has the value $0$, and its residue lies in the residue field $k$ of $K_0(y)$. Let $c \in k^\times$ be this residue. Then $\nu(y - a - cx^n) > \delta$, and $a + cx^n \in K_0$. So $\delta$ is not the maximum.

2. By part 1 with $a = 0$, we have $\Lambda(y) > \nu(y)$. The supremum is not attained, so we can choose $a_r$ with $\nu(y) < \gamma_1 < \gamma_2 < \dots$ and $\gamma_r \to \Lambda(y)$. Then $\nu(a_r) = \nu(y)$, because $\nu(y - a_r) > \nu(y)$. For $s > r$ we have $a_s - a_r = (y - a_r) - (y - a_s)$ with $\gamma_r < \gamma_s$, so $\nu(a_s - a_r) = \gamma_r$. So $\nu(a_l - a_s) = \gamma_s > \gamma_r = \nu(a_s - a_r)$ for $r < s < l$.

3. Let $c \in K_H$ be a limit, so $\nu(c - a_r)$ is strictly increasing. Then $a_{r+1} - a_r = (c - a_r) - (c - a_{r+1})$ gives $\nu(c - a_r) = \gamma_r$. So $\nu(y - c) \ge \min(\gamma_r, \gamma_r) = \gamma_r$ for each $r$, and $\nu(y - c) \ge \Lambda(y)$. Now let $c \in K_H$ be any element with $\nu(y - c) \ge \Lambda(y)$. The field $K_0$ is dense in $K_H$ (Setting), so there is $a \in K_0$ with $\nu(c - a) > \Lambda(y)$. Then $\nu(y - a) \ge \Lambda(y)$, so $\Lambda(y)$ is a maximum, against part 1. So no $c \in K_H$ has $\nu(y - c) \ge \Lambda(y)$. In particular $(a_r)$ has no limit in $K_H$. The values $\nu(y - a_r)$ with $a_r \in K_0 \subseteq K_H$ tend to $\Lambda(y)$, so the supremum over $K_H$ is $\Lambda(y)$, and it is not attained.

4. Let $\psi \colon k(x)^h \to K_H$ be an isomorphism of valued fields over $K_0$ (Setting). It fixes each $a_r$, so by part 3 the sequence $(a_r)$ has no limit in $k(x)^h$. Its limit $\lim_r\nu(a_{r+1} - a_r) = \Lambda(y)$ is finite. So Lemma 3.52.12 applies with $\Omega = H$ and the limit $y$, and $r_1 = 1$ in its part 3, by part 2. Part 4 of Lemma 3.52.12 gives the bound. For the transcendence over $K_H$, the sequence $(a_r)$ is of transcendental type over $K_H$ by part 3 and the Setting. The proof of Lemma 3.52.12 (2) uses only this property of $(a_r)$, the Taylor formula and $\nu(y - a_r) = \gamma_r$. So it applies to each nonzero $h \in K_H[X]$, and it gives $h(y) \ne 0$. $\square$

**Lemma 3.53.2 (algebraic points and logarithmic derivatives).** Let $\bar N$ be an algebraic closure of $N$, let $\tilde\nu$ be the extension of $\nu$ to $\bar N$ (fact (b) of Section 3.45), and let $\bar K$ be the algebraic closure of $K$ in $\bar N$.

1. $\tilde\nu(t - \alpha) < \lambda$ for each $\alpha \in \bar K$.
2. For each nonzero $P \in K[T]$ there is $r_0$ with $\nu(P(a_r)) = \nu(P(t))$ for $r \ge r_0$.
3. For each nonzero $g \in K[T]$ and each $j \ge 1$ we have $\nu(g^{[j]}(t)) + j\lambda > \nu(g(t))$.

Status: a result of this project. The proof is new, and it is not yet in a journal. Statements of this kind are in [KV] (Remark 3.53.15).

This statement is not in Lean.

*Proof.* 1. Let $\alpha \in \bar K$ with $\tilde\nu(t - \alpha) \ge \lambda$. Then $\tilde\nu(a_r - \alpha) = \gamma_r$ for each $r$, because $\gamma_r < \lambda$. Let $P \in K[T]$ be the minimal polynomial of $\alpha$, of degree $d \ge 1$. By the Taylor formula, $P(a_r) = \sum_{j=1}^dP^{[j]}(\alpha)(a_r - \alpha)^j$. Let $S_\alpha$ be the set of the $j \ge 1$ with $P^{[j]}(\alpha) \ne 0$. It contains $d$, because $P^{[d]} = 1$. For $j \in S_\alpha$ let $b_j = \tilde\nu(P^{[j]}(\alpha))$. Two of the functions $\gamma \mapsto b_j + j\gamma$ agree for at most one $\gamma$, and the $\gamma_r$ are pairwise distinct. So for large $r$ the values $b_j + j\gamma_r$ are pairwise distinct, and $\nu(P(a_r)) = \min_{j \in S_\alpha}(b_j + j\gamma_r)$. Each function $\gamma \mapsto b_j + j\gamma$ with $j \ge 1$ is strictly increasing, so $\nu(P(a_r))$ is strictly increasing for large $r$. But $(a_r)$ is a pseudo Cauchy sequence in $K$ with no limit in $K$ (Lemma 3.53.1 (3) with $H = N$), so it is of transcendental type (Setting), and $\nu(P(a_r))$ is constant for large $r$. This is a contradiction.

2. Write $P = c\prod_{i=1}^d(T - \alpha_i)$ with $c \in K^\times$ and $\alpha_i \in \bar K$. By part 1 there is $r_0$ with $\gamma_r > \tilde\nu(t - \alpha_i)$ for each $i$ and each $r \ge r_0$. Then $\tilde\nu(a_r - \alpha_i) = \tilde\nu(t - \alpha_i)$, because $a_r - \alpha_i = (t - \alpha_i) - (t - a_r)$. Take the product over $i$.

3. Write $g = c\prod_{i=1}^d(T - \alpha_i)$ as in part 2. If $j > d$, then $g^{[j]} = 0$, and the claim holds with the value $\infty$. Let $1 \le j \le d$. The map $g \mapsto (g^{[l]})_l$ satisfies the Leibniz rule $(g_1g_2)^{[l]} = \sum_{a + b = l}g_1^{[a]}g_2^{[b]}$, because $g_1(T + Z)g_2(T + Z) = (g_1g_2)(T + Z)$. For a linear factor, $(T - \alpha)^{[0]} = T - \alpha$, $(T - \alpha)^{[1]} = 1$, and the higher terms are $0$. So
$$g^{[j]} = c\sum_{|S| = j}\prod_{i \notin S}(T - \alpha_i), \qquad \frac{g^{[j]}(t)}{g(t)} = \sum_{|S| = j}\prod_{i \in S}\frac{1}{t - \alpha_i},$$
where $S$ runs over the subsets of $\{1, \dots, d\}$ with $j$ elements. Here $g(t) \ne 0$, because $t$ is transcendental over $K$. By part 1 each term of the sum has a value $-\sum_{i \in S}\tilde\nu(t - \alpha_i) > -j\lambda$. The sum is finite, so its value is larger than $-j\lambda$. $\square$

Part 2 is the statement (F1) of the Taylor method: near $t$, the elements $a_r$ give the value of each polynomial. Part 3 says that the logarithmic derivatives of a polynomial at $t$ are bounded by the distance $\lambda$.

**Lemma 3.53.3 (the value of a polynomial near the limit).** Let $h \in K[T]$ be nonconstant. Let $S(h)$ be the set of the $j \ge 1$ with $h^{[j]} \ne 0$, let $\beta_j = \nu(h^{[j]}(t))$ for $j \in S(h)$, and let $\mu_h = \min_{j \in S(h)}(\beta_j + j\lambda)$.

1. There is $r_0$ such that for $r \ge r_0$ the minimum $m_r = \min_{j \in S(h)}(\beta_j + j\gamma_r)$ is attained for exactly one $j$, and $\nu(h(t) - h(a_r)) = m_r$. The sequence $(m_r)$ is strictly increasing with the limit $\mu_h$.
2. $\sup_{b \in K}\nu(h(t) - b) = \mu_h$, and the supremum is not a maximum. The supremum over $b \in K_0$ is also $\mu_h$. So $\Lambda(h(t)) = \mu_h$.
3. $\nu(h(t)) < \mu_h$, and $h(t) \notin K$.

Status: a result of this project. The proof is new, and it is not yet in a journal. Statements of this kind are in [KV] (Remark 3.53.15).

Lean: `Singularity.valuation_eval_sub_eval_eq_of_dominant` (the step of part 1 where the unique term of least value gives the value of $h(a_r) - h(t)$. Take $L = N$, the polynomial $h$, $c = t$ and $x = a_r$. The Lean statement is in multiplicative notation, where a small value is a large additive value.)

*Proof.* 1. The set $S(h)$ is not empty, because $h$ is nonconstant. For $j \in S(h)$ we have $h^{[j]}(t) \ne 0$, because $t$ is transcendental over $K$, so $\beta_j$ is a real number. By the Taylor formula at $t$, $h(a_r) - h(t) = \sum_{j \in S(h)}h^{[j]}(t)(a_r - t)^j$, and the term of index $j$ has the value $\beta_j + j\gamma_r$. As in the proof of Lemma 3.53.2 (1), these values are pairwise distinct for large $r$. Then the value of the sum is the least value $m_r$. Each function $\gamma \mapsto \beta_j + j\gamma$ is strictly increasing, so $(m_r)$ is strictly increasing, and $m_r \to \min_j(\beta_j + j\lambda) = \mu_h$.

2. With $b = h(a_r) \in K$ we get the values $m_r$, so the supremum is at least $\mu_h$. Let $b \in K$ with $\delta = \nu(h(t) - b) \ge \mu_h$. For $r \ge r_0$ we have $m_r < \mu_h \le \delta$, so $\nu(h(a_r) - b) = m_r$. The polynomial $h - b$ is nonzero, so by Lemma 3.53.2 (2) the value $\nu((h - b)(a_r))$ is $\nu(h(t) - b) = \delta$ for large $r$. But $m_r < \delta$. This is a contradiction. So $\nu(h(t) - b) < \mu_h$ for each $b \in K$. For $b \in K$ there is $b' \in K_0$ with $\nu(b - b') > \nu(h(t) - b)$, because $K_0$ is dense in $K$. Then $\nu(h(t) - b') = \nu(h(t) - b)$. So the supremum over $K_0$ is the same.

3. Take $b = 0$ and $b = h(t)$ in part 2. $\square$

**Definition 3.53.4 (the dominant index).** Let $h \in K[T]$ be nonconstant, with $S(h)$, $\beta_j$ and $\mu_h$ as in Lemma 3.53.3. Let $\mathcal{M}(h)$ be the set of the $j \in S(h)$ with $\beta_j + j\lambda = \mu_h$. The *dominant index* of $h$ is $J(h) = \max\mathcal{M}(h)$.

The index $J(h)$ is the index that wins just below $\lambda$. Let $\gamma < \lambda$ be near $\lambda$. For $j \in \mathcal{M}(h)$ with $j < J(h)$ we have $(\beta_j + j\gamma) - (\beta_{J(h)} + J(h)\gamma) = (J(h) - j)(\lambda - \gamma) > 0$. For $j \notin \mathcal{M}(h)$ the strict inequality $\beta_j + j\lambda > \mu_h$ stays true near $\lambda$. So for large $r$ the unique index of the minimum in Lemma 3.53.3 (1) is $J(h)$, and $\nu(h(t) - h(a_r)) = \beta_{J(h)} + J(h)\gamma_r$. The set $\mathcal{M}(h)$ is written with a script letter so that it is not confused with the property M.

**Theorem 3.53.5 (the dominant index is a power of $p$).** Let $h \in K[T]$ be nonconstant, with $S(h)$ and $\beta_j$ as in Lemma 3.53.3.

1. Let $k \in S(h)$ and $0 < i < k$ with $p \nmid \binom{k}{i}$. Then $i \in S(h)$ and $\beta_i + i\lambda < \beta_k + k\lambda$.
2. Each element of $\mathcal{M}(h)$ is a power of $p$. In particular $J(h)$ is a power of $p$, and $J(h) \le \deg h$.

Status: known in substance. Part 1 is Volume 5, Lemma 4.5.10, with $F = N$ and the transcendental element $t$ of $N$ over $K$, and part 2 is the conclusion of that lemma. The index $h$ of [Kap42, Lemma 8] is the relative approximation degree of [KV]. [KV, Proposition 7.4] proves that it is a power of $p$. Our statement is at the limit radius $\lambda$, and it is Volume 5, Lemma 4.5.10. We did not read [Kap42]. We took the number of the lemma from [KV, Introduction]. We give the proof in the form that we use.

Lean: `Singularity.exists_eq_pow_of_isMin` (the final step of part 2, exact: take $S = S(h)$, $\varphi_j = \beta_j$ and $\Lambda = \lambda$. Its hypothesis `H` is part 1. Its conclusion is that a minimum $k^*$ of $j \mapsto \beta_j + j\lambda$ on $S(h)$ is a power of $p$.)

Lean: `Singularity.exists_pow_lt_not_dvd_choose` (the combinatorial step of part 2: if $k \ge 1$ is not a power of $p$, then there is $j$ with $p^j < k$ and $p \nmid \binom{k}{p^j}$.)

Lean: `Singularity.hasseDeriv_sub_hasseDeriv_eq` (the rule $(h^{[i]})^{[k - i]} = \binom{k}{i}h^{[k]}$ for $i \le k$ in the proof of part 1.)

Lean: `Singularity.valuation_natCast_eq_one` (the step $\nu(\binom{k}{i}) = 0$ for $p \nmid \binom{k}{i}$ in the proof of part 1.)

*Proof.* 1. By the Setting, $(h^{[i]})^{[k - i]} = \binom{k}{i}h^{[k]}$. The integer $\binom{k}{i}$ is not $0$ in $k$, so it is a unit of $k$ with the value $0$. The polynomial $h^{[k]}$ is not $0$, so $h^{[i]} \ne 0$ and $i \in S(h)$. Lemma 3.53.2 (3) with $g = h^{[i]}$ and the order $j = k - i \ge 1$ gives $\nu(\binom{k}{i}h^{[k]}(t)) + (k - i)\lambda > \nu(h^{[i]}(t))$, that is, $\beta_k + (k - i)\lambda > \beta_i$. Add $i\lambda$.

2. Let $k \in \mathcal{M}(h)$, and assume that $k$ is not a power of $p$. Then $k > 1$. Let $e$ be the exponent of $p$ in $k$, and let $i = p^e$. Then $i < k$. Write $k$ in base $p$. The digit of $k$ at the place $e$ is not $0$, and $i$ has the single digit $1$ at the place $e$. By the theorem of Lucas, $\binom{k}{i}$ is congruent modulo $p$ to that digit, so $p \nmid \binom{k}{i}$. By part 1, $i \in S(h)$ and $\beta_i + i\lambda < \beta_k + k\lambda = \mu_h$. This is against the definition of $\mu_h$. The bound $J(h) \le \deg h$ holds because $h^{[j]} = 0$ for $j > \deg h$. $\square$

### Descent from an analytically bounded generator

**Corollary 3.53.6 (descent from a generator with a finite distance).** Let $(F, \nu)$ be in the Setting of Section 3.50 with $m \ge 2$, and let $F^h$ be a henselization. Let $x_1, \dots, x_m, y \in F^h$ such that $\nu(x_1), \dots, \nu(x_m)$ are linearly independent over $\mathbb{Q}$, $h_{F^h}(k(x, y)) = F^h$, the extension $k(x, y)/k(x)$ is immediate, and $\Lambda(y) < \infty$, with $K_0 = k(x)$. Then M($F$) holds, $F$ has a good ring, and $\nu$ has local uniformization on $F$.

Status: a result of this project, with cited input through Proposition 3.50.7 (see the status of Proposition 3.50.7 in Section 3.50). The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* The field $K_0 = k(x) \subseteq F^h$ is as in the Setting of this section. Lemma 3.53.1 with $H = F^h$ shows that $y$ is transcendental over $h_{F^h}(K_0) \supseteq k(x)$, so $\zeta = (y, x_1, \dots, x_m)$ is algebraically independent over $k$, and that $(\zeta, \nu)$ is analytically bounded. Theorem 3.52.13 applies to $\zeta$ and gives the claim. $\square$

### Artin-Schreier defect steps and their representatives

**Definition 3.53.7 (defect steps and representatives).** An *Artin-Schreier defect step* over $N$ is a triple $(H, \theta, f)$ where $(H, \nu)$ is a valued field extension of $(N, \nu)$ with $H = N(\theta)$, the extension $H/N$ is immediate, $\theta \notin N$, and $\wp(\theta) = f \in N$. The *class* of the step is $f + \wp(N)$. A *representative* is an element $g = f - \wp(c)$ with $c \in N$, and $\theta_g = \theta - c$ is its *generator*. A *polynomial representative* is a representative $g = h(t)$ with $h \in K[T]$. The polynomial $h$ is unique, because $t$ is transcendental over $K$, and we put $J(g) = J(h)$ if $h$ is nonconstant. An element $g \in N$ satisfies the condition (AF) if there are $A, B \in K$ with $B \ne 0$ and
$$\nu(g - A - Bt) > \nu(B) + \lambda.$$

The field $H$ of a defect step has degree $p$ over $N$, by the argument of Proposition 3.50.12: $X^p - X - f$ has the roots $\theta + i$ with $i \in \mathbb{F}_p$, and none of them is in $N$. The field $H$ is henselian by fact (b) of Section 3.45.

**Lemma 3.53.8 (representatives).** Let $(H, \theta, f)$ be an Artin-Schreier defect step over $N$.

1. For each $c \in N$, the triple $(H, \theta - c, f - \wp(c))$ is again an Artin-Schreier defect step over $N$, with the same class.
2. If $g$ is a representative and $u \in N$ has $\nu(u) > 0$, then $g - u$ is a representative.
3. For each representative $g$ and each $b \in K$ we have $\nu(g - b) \le 0$.
4. The ring $K_0[t]$ is dense in $N$. So for each representative $g$ and each real number $\rho$ there is a polynomial representative $h(t)$ with $h \in K_0[T]$ and $\nu(g - h(t)) > \rho$, and each polynomial representative is nonconstant.

Status: a result of this project. The proof is new, and it is not yet in a journal.

Lean: `Singularity.sub_pow_sub_self_eq` (the step $\wp(\theta - c) = \wp(\theta) - \wp(c)$ of part 1.)

*Proof.* 1. In characteristic $p$, $(\theta - c)^p = \theta^p - c^p$, so $\wp(\theta - c) = f - \wp(c)$. Also $N(\theta - c) = N(\theta)$ and $\theta - c \notin N$.

2. The reduction of $X^p - X - u$ is $X^p - X$, with the simple root $0$. The field $N$ is henselian, so there is $c \in N$ with $\wp(c) = u$ (Hensel's lemma, [Kuh-book]). If $g = f - \wp(c_1)$, then $g - u = f - \wp(c_1 + c)$.

3. Let $\nu(g - b) > 0$. By part 2, $b = g - (g - b)$ is a representative, $b = f - \wp(c)$, with the generator $\theta_b = \theta - c \notin N$ and $\wp(\theta_b) = b \in K$. The roots of $X^p - X - b$ are $\theta_b + i$ with $i \in \mathbb{F}_p$, and none of them lies in $K \subseteq N$, so $[K(\theta_b) : K] = p$. The extensions $H/N$ and $N/K$ are immediate, so $H/K$ is immediate, and $K(\theta_b)/K$ is immediate. This is against the algebraic maximality of $K$ (Setting).

4. The field $E = K_0(t)$ is dense in $N$, by facts (a) and (b) of Section 3.45 as in the Setting. Let $Q \in K_0[T]$ be nonzero. If $Q$ is constant, then $1/Q(t) \in K_0$. Let $Q$ be nonconstant. By Lemma 3.53.2 (2) and Lemma 3.53.3 (1) and (3), there is $r$ with $\nu(Q(a_r)) = \nu(Q(t)) < \mu_Q$ and $\nu(Q(t) - Q(a_r)) > \nu(Q(t))$. Let $\delta = (Q(t) - Q(a_r))/Q(a_r)$. Then $\delta \in K_0[t]$, $\nu(\delta) > 0$, and $Q(t) = Q(a_r)(1 + \delta)$. The partial sums $Q(a_r)^{-1}\sum_{n=0}^M(-\delta)^n$ lie in $K_0[t]$, and they differ from $1/Q(t)$ by $Q(a_r)^{-1}(-\delta)^{M+1}/(1 + \delta)$, with a value that tends to $\infty$. So $1/Q(t)$ lies in the closure of $K_0[t]$ in $N$. This closure is a ring, so it contains $E$, and so it is $N$. Now let $g$ be a representative and $\rho$ real. Choose $h \in K_0[T]$ with $\nu(g - h(t)) > \max(\rho, 0)$. By part 2, $h(t)$ is a representative. If a polynomial representative $h(t)$ is constant, $h(t) = b \in K$, then $\nu(h(t) - b) = \infty > 0$, against part 3. $\square$

**Lemma 3.53.9 (the linear test).** Let $h \in K[T]$ be nonconstant. Then $h(t)$ satisfies (AF) if and only if $J(h) = 1$. If $J(h) = 1$, then for each large $r$ the elements $B = h^{[1]}(a_r)$ and $A = h(a_r) - Ba_r$ satisfy (AF), with $\nu(B) = \beta_1$. If $h \in K_0[T]$, then $A, B \in K_0$.

Status: a result of this project. The proof is new, and it is not yet in a journal.

Lean: `Singularity.valuation_linearSwap_sub_lt` (the bound in the proof of the direction from $J(h) = 1$ to (AF): with $f = h$, $a = a_r$, the element $t$, and $\rho$ the multiplicative value of $\lambda$, the hypothesis is $\nu(h^{[j]}(a_r)) + j\gamma_r > \nu(B) + \lambda$ for $2 \le j \le \deg h$, and the conclusion is $\nu(t' - t) > \lambda$ for $t' = a_r + (h(t) - h(a_r))/B$. Since $t' - t = (h(t) - A - Bt)/B$, this conclusion is (AF) for $A$ and $B$. The Lean statement is in multiplicative notation.)

*Proof.* Let $J(h) = 1$. Then $\mathcal{M}(h) = \{1\}$, so $1 \in S(h)$ and $\beta_j + j\lambda > \beta_1 + \lambda$ for each $j \in S(h)$ with $j \ge 2$. By Lemma 3.53.2 (2) applied to $h^{[j]}$, we have $\nu(h^{[j]}(a_r)) = \beta_j$ for $j \in S(h)$ and large $r$. For large $r$ also $\beta_j + j\gamma_r > \beta_1 + \lambda$ for $j \in S(h)$ with $j \ge 2$, because the left side tends to $\beta_j + j\lambda$. Fix such an $r$, and let $B = h^{[1]}(a_r)$ and $A = h(a_r) - Ba_r$. Then $\nu(B) = \beta_1$, so $B \ne 0$, and
$$h(t) - A - Bt = \sum_{j \ge 2}h^{[j]}(a_r)(t - a_r)^j$$
has a value larger than $\beta_1 + \lambda = \nu(B) + \lambda$.

Conversely, let $A, B \in K$ with $B \ne 0$ and $\nu(h(t) - A - Bt) > \nu(B) + \lambda$. Let $h_1 = h - A - BT \in K[T]$. If $h_1 = 0$, then $S(h) = \{1\}$ and $J(h) = 1$. Let $h_1 \ne 0$. By Lemma 3.53.2 (3) with $g = h_1$, for each $j \ge 1$,
$$\nu(h_1^{[j]}(t)) + j\lambda > \nu(h_1(t)) > \nu(B) + \lambda.$$
For $j \ge 2$ we have $h_1^{[j]} = h^{[j]}$, so $\beta_j + j\lambda > \nu(B) + \lambda$ for $j \in S(h)$ with $j \ge 2$. For $j = 1$ we have $h^{[1]} = h_1^{[1]} + B$ with $\nu(h_1^{[1]}(t)) > \nu(B)$, so $1 \in S(h)$ and $\beta_1 = \nu(B)$. So $\mathcal{M}(h) = \{1\}$ and $J(h) = 1$. $\square$

**Corollary 3.53.10 (the test on the class).** Let $(H, \theta, f)$ be an Artin-Schreier defect step over $N$. Then some representative satisfies (AF) if and only if some polynomial representative $h(t)$ with $h \in K_0[T]$ has $J(h) = 1$.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* If $J(h) = 1$, then $h(t)$ satisfies (AF) by Lemma 3.53.9. Conversely, let the representative $g$ satisfy (AF) with $A$ and $B$. By Lemma 3.53.8 (4) there is a polynomial representative $h(t)$ with $h \in K_0[T]$ nonconstant and $\nu(g - h(t)) > \nu(B) + \lambda$. Then $\nu(h(t) - A - Bt) > \nu(B) + \lambda$, and Lemma 3.53.9 gives $J(h) = 1$. $\square$

### The swap

**Proposition 3.53.11 (a swap of generators).** Let $(H, \nu)$ be a henselian valued field that contains $N$, let $\theta' \in H$ with $H = N(\theta')$, and let $t' \in N \cap h_H(K(\theta'))$ with $\nu(t' - t) > \lambda$.

1. The elements $t', x_1, \dots, x_m$ are algebraically independent over $k$, and $h_N(k(x, t')) = N$.
2. $H = h_H(K(\theta')) = h_H(k(x, \theta'))$.
3. The element $\theta'$ is transcendental over $K$.
4. $\Lambda(\theta') < \infty$.
5. If $H/N$ is immediate, then $K_0(\theta')/K_0$ is immediate, and $((\theta', x), \nu)$ is analytically bounded on $k(x, \theta')$, with the bound $C_0 = \Lambda(\theta')$ and $C_i = \nu(x_i) + \Lambda(\theta') - \nu(\theta')$.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* 1. The field $N$ is a henselization of $k(\zeta)$ with $\zeta = (t, x_1, \dots, x_m)$, and $(\zeta, \nu)$ is analytically bounded with $C_0 = \lambda$, by Lemma 3.53.1 (4) with $H = N$ and $y = t$. Let $\zeta' = (t', x_1, \dots, x_m)$. Then $\nu(\zeta'_0 - \zeta_0) > C_0$ and $\zeta'_i - \zeta_i = 0$ for $i \ge 1$. Theorem 3.52.6 with $L = N$ gives the claim.

2. Let $H' = h_H(k(x, \theta'))$. By Lemma 3.52.1 (3) for the inclusion of $N$ in $H$, we have $K = h_N(K_0) = h_H(K_0)$ and $h_H(k(x, t')) = h_N(k(x, t')) = N$. The field $H'$ is henselian and contains $K_0$, so $K \subseteq H'$ by Lemma 3.52.1 (1). So $K(\theta') \subseteq H'$, and $h_H(K(\theta')) \subseteq H'$ by Lemma 3.52.1 (1). So $t' \in H'$, and $k(x, t') \subseteq H'$. By Lemma 3.52.1 (1) again, $N = h_H(k(x, t')) \subseteq H'$. So $H = N(\theta') \subseteq H'$, and $H = H'$. Finally $k(x, \theta') \subseteq K(\theta') \subseteq H' = h_H(k(x, \theta'))$, so Lemma 3.52.1 (2) gives $h_H(K(\theta')) = H$.

3. Let $\theta'$ be algebraic over $K$. Then $K(\theta')$ is algebraic over $K_0$, and $H = h_H(K(\theta'))$ is algebraic over $K(\theta')$ by fact (a). So $H$ is algebraic over $K_0$. But $t \in H$ is transcendental over $K_0$.

4. Let $\hat H$ be the completion of $H$. It is henselian by fact (b). Let $\tilde K$ be the closure of $K_0$ in $\hat H$. It is complete of rank one, so it is henselian by fact (b). Assume $\Lambda(\theta') = \infty$. Then $\theta' \in \tilde K$, so $k(x, \theta') \subseteq \tilde K$, and $h_{\hat H}(k(x, \theta')) \subseteq \tilde K$ by Lemma 3.52.1 (1). By Lemma 3.52.1 (3) for the inclusion of $H$ in $\hat H$ and by part 2, $h_{\hat H}(k(x, \theta')) = H$. So $t \in \tilde K$, and $\lambda = \Lambda(t) = \infty$. This is false.

5. Let $H/N$ be immediate. Then $H/K_0$ is immediate, because $N/K_0$ is immediate, and so is its subextension $K_0(\theta')/K_0$. Lemma 3.53.1 with $y = \theta'$ and part 4 give the bound. $\square$

**Theorem 3.53.12 (the swap criterion).** Let $(H, \theta, f)$ be an Artin-Schreier defect step over $N$, and let $g = f - \wp(c)$ be a representative that satisfies (AF) with $A$ and $B$. Let $\theta_g = \theta - c$, and let $t' = (g - A)/B$. Then $t' \in N \cap K(\theta_g)$, $\nu(t' - t) > \lambda$, and:

1. $H = h_H(K(\theta_g)) = h_H(k(x, \theta_g))$;
2. $\theta_g$ is transcendental over $K$, the extension $K_0(\theta_g)/K_0$ is immediate, and $\Lambda(\theta_g) < \infty$;
3. $((\theta_g, x), \nu)$ is analytically bounded on $k(x, \theta_g)$, with the bound $C_0 = \Lambda(\theta_g)$ and $C_i = \nu(x_i) + \Lambda(\theta_g) - \nu(\theta_g)$.

If $g = h(t)$ is a polynomial representative with $J(h) = 1$, then for each large $r$ one can take $t' = a_r + (h(t) - h(a_r))/h^{[1]}(a_r)$.

Status: a result of this project. The proof is new, and it is not yet in a journal.

Lean: `Singularity.linearSwap_mem_adjoin_of_artinSchreier` (the step $t' \in K(\theta_g)$ for $t' = a_r + (h(t) - h(a_r))/h^{[1]}(a_r)$, from $\theta_g^p - \theta_g = h(t)$ with $h \in K[T]$ and $a_r \in K$. This is exact for that step.)

Lean: `Singularity.linearSwap_sub_eq_sum_div` (the identity $t' - t = \sum_{j \ge 2}h^{[j]}(a_r)(t - a_r)^j/h^{[1]}(a_r)$ for this $t'$, which gives $\nu(t' - t) = \nu(h(t) - A - Bt) - \nu(B)$ in the proof.)

*Proof.* We have $g = \wp(\theta_g) \in K(\theta_g)$ and $A, B \in K$, so $t' \in K(\theta_g)$. Also $t' \in N$, because $g \in N$. Next $t' - t = (g - A - Bt)/B$, so $\nu(t' - t) = \nu(g - A - Bt) - \nu(B) > \lambda$. By Lemma 3.53.8 (1), $(H, \theta_g, g)$ is a defect step, so $H = N(\theta_g)$, $H$ is henselian, and $H/N$ is immediate. Also $t' \in K(\theta_g) \subseteq h_H(K(\theta_g))$. Proposition 3.53.11 with $\theta' = \theta_g$ gives parts 1 to 3. For the last claim, take $A$ and $B$ as in Lemma 3.53.9. Then $(g - A)/B = (h(t) - h(a_r) + Ba_r)/B = a_r + (h(t) - h(a_r))/B$. $\square$

**Corollary 3.53.13 (the swap criterion gives M).** Let $E = k(x, t)$ be the base of the Setting. Let $F$ be a finite extension of $E$ such that $F/E$ is immediate, and let $F^h$ be a henselization, with $N = h_{F^h}(E)$ as in Section 3.50. Let $\theta \in F^h \setminus N$ with $\wp(\theta) = f \in N$ and $F^h = N(\theta)$. Assume that some representative of $f + \wp(N)$ satisfies (AF). By Corollary 3.53.10, this holds if and only if some polynomial representative $h(t)$ with $h \in K_0[T]$ has $J(h) = 1$. Then M($F$) holds, $F$ has a good ring, and $\nu$ has local uniformization on $F$. In particular this holds for $F = E(\theta)$ in case 3 of Proposition 3.50.12, if the class of $f$ has a representative that satisfies (AF).

Status: a result of this project, with cited input through Proposition 3.50.7 (see the status of Proposition 3.50.7 in Section 3.50). The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* The field $F$ is in the Setting of Section 3.50, because $F/E$ is finite and immediate. The extension $F^h/N$ is immediate, because $F^h/F$, $F/E$ and $E/K_0$ are immediate and $N \supseteq K_0$. So $(F^h, \theta, f)$ is an Artin-Schreier defect step over $N$. Let $g$ be a representative that satisfies (AF). By Theorem 3.53.12, $F^h = h_{F^h}(k(x, \theta_g))$, the extension $k(x, \theta_g)/k(x)$ is immediate, and $\Lambda(\theta_g) < \infty$. Corollary 3.53.6 with $y = \theta_g$ gives the claim. The last sentence follows from the relation to Problem 3.50.20 in the Setting. $\square$

The corollary needs no hypothesis on the value group of $F$ beyond $F/E$ immediate. If $\theta_g \in F$, then Proposition 3.50.7 (3) applies to $F$ directly, because then $k(x, \theta_g) \subseteq F \subseteq F^h = h_{F^h}(k(x, \theta_g))$ by Theorem 3.53.12 (1).

**Corollary 3.53.14 (representatives of small degree).** Let $(H, \theta, f)$ be an Artin-Schreier defect step over $N$ with a polynomial representative $h(t)$ such that $\deg h < p$. Then $J(h) = 1$, so Theorem 3.53.12 applies to $h(t)$. If $H = F^h$ as in Corollary 3.53.13, then M($F$) holds, $F$ has a good ring, and $\nu$ has local uniformization on $F$.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* The polynomial $h$ is nonconstant by Lemma 3.53.8 (4). By Theorem 3.53.5 (2), $J(h)$ is a power of $p$ with $1 \le J(h) \le \deg h < p$. So $J(h) = 1$. Lemma 3.53.9, Theorem 3.53.12 and Corollary 3.53.13 give the rest. $\square$

**Remark 3.53.15 (relation to [KV] and [Kap42]).** Kuhlmann and Vlahu [KV] study an element $x$ of an immediate extension of a henselian field $K$ and a polynomial $f$, and they define the relative approximation degree $h_K(x : f)$. In our notation $K$ is the field $K$ of the Setting and $x = t$. These are the relations that we found in the arXiv text of [KV], version 1. Lemma 3.53.2 (1) is close to [KV, Corollary 5.5]: an algebraic element does not fix the value of its minimal polynomial along the approximation. Lemma 3.53.3 (1) and the paragraph after Definition 3.53.4 correspond to [KV, Lemma 5.2], and $J(h)$ corresponds to the index of that lemma. Theorem 3.53.5 corresponds to [KV, Proposition 7.4]: the index $h$ of [Kap42, Lemma 8] is the relative approximation degree of [KV], and [KV, Proposition 7.4] proves that it is a power of $p$. Our statement is at the limit radius $\lambda$, and it is Volume 5, Lemma 4.5.10. We did not read [Kap42], and we took the number of the lemma from [KV, Introduction]. Part 1 of Proposition 3.53.11, read over the base $K$ in one variable, is the case of Remark 3.52.15. There [KV, Theorem 10.7] gives the sharper statement with $\nu(t' - t) \ge \operatorname{dist}(t, K)$. Theorem 3.53.12 for $J(h) = 1$ looks like [KV, Theorem 9.1] with $h_K(x : f) = 1$, which bounds the degree $[K(x)^h : K(f(x))^h]$ by $h_K(x : f)$. We did not check that the hypothesis (7.3) of [KV] holds here, and we do not use [KV] in the proofs. The swap of $t$ for $\theta$ is the step that [KV, Introduction] describes in the proof of Kuhlmann's theorem that each immediate function field of transcendence degree 1 over a tame field is henselian rational. A tame field of residue characteristic $p$ has a $p$-divisible value group [Kuh-book], and $\Gamma$ is not $p$-divisible, so $K$ is not tame, and that theorem does not apply to $K$. The analytic bound with several variables and Corollary 3.53.6, where $x_1, \dots, x_m$ are only in $F^h$, were not found in [KV]. This is not a claim that they are new. We did not search the literature in a systematic way.

This statement is not in Lean.

### Examples

In the examples, $m = 2$, $\nu(x_1) = 1$, $\nu(x_2) = \sqrt{2}$, and $t$, $a_r$ and $\gamma_r = w(n_{r+1})$ are as in Example 3.52.16. So $\nu(t) = 2 - \sqrt{2} \approx 0.586$, $\gamma_1 = 2\sqrt{2} - 2 \approx 0.828$, and $\gamma_r \to 1$. The extension $E = k(x, t)$ of $K_0$ is immediate by Lemma 3.52.12 (5). We have $\Lambda(t) = 1$. Indeed $\Lambda(t) \ge \lim\gamma_r = 1$. If $a \in K_0$ had $\nu(t - a) \ge 1$, then $\nu(a - a_r) = \gamma_r$ for each $r$, and $a$ would be a limit of $(a_r)$ in $K_0 \subseteq K$, against Example 3.52.16. So $E$ is a base as in the Setting with $\lambda = 1$, and the sequence $(a_r)$ is as in Lemma 3.53.1 (2).

**Example 3.53.16 (the dominant index depends on the representative).** Let $p = 2$ and $h = x_1T^2 + x_1^{10}T$. In characteristic $2$, $h^{[1]} = x_1^{10}$ and $h^{[2]} = x_1$. So $\beta_1 = 10$ and $\beta_2 = 1$, and $\beta_1 + \lambda = 11$, $\beta_2 + 2\lambda = 3$. So $J(h) = 2$. Now let $h' = h - (T^2 - T) = (1 + x_1)T^2 + (1 + x_1^{10})T$, so $h'(t) = h(t) - \wp(t)$. Then $\beta_1 = \beta_2 = 0$ for $h'$, and $\beta_1 + \lambda = 1 < 2 = \beta_2 + 2\lambda$. So $J(h') = 1$. The class of $h(t)$ modulo $\wp(N)$ is the class of $h'(t)$, but the dominant indices differ. Here $\nu(h(t)) = \min(1 + 2(2 - \sqrt{2}), 10 + 2 - \sqrt{2}) = 5 - 2\sqrt{2} > 0$, so by Lemma 3.53.8 (2) the element $h(t)$ lies in $\wp(N)$, and the extension of $N$ by a root of $X^2 - X - h(t)$ is split, not a defect step. The example only shows that $J$ is not an invariant of the class.

This statement is not in Lean.

**Example 3.53.17 (a defect step that passes the test).** Let $p = 2$, let $\theta = x_1^{-2}t$, and let $s = \theta^2 + \theta = \wp(\theta)$. The element $\theta$ is a limit of the sequence $b_r = x_1^{-2}a_r$ in $K_0$, with $\nu(\theta - b_r) = \gamma_r - 2$. Multiplication by $x_1^{-2}$ is a bijection of $K_0$, so $\Lambda(\theta) = \Lambda(t) - 2 = -1$. Also $\nu(\theta) = -\sqrt{2}$, $\nu(\theta - b_1) = 2\sqrt{2} - 4 \approx -1.17$, and $\nu(s) = 2\nu(\theta) = -2\sqrt{2}$.

*The distance of $s$.* The field $E = K_0(\theta)$ and the element $\theta$ satisfy the conditions of the base, with $\Lambda(\theta) = -1$. Apply Lemma 3.53.3 (2) to this base and to $h = T^2 + T$. In characteristic $2$, $h^{[1]} = 2T + 1 = 1$ and $h^{[2]} = 1$, so $\beta_1 = \beta_2 = 0$. So $\Lambda(s) = \min(0 - 1, 0 - 2) = -2$, and for this base $J(h) = 2$.

*A new base.* Let $E_s = K_0(s) = k(x, s) \subseteq E$. It is immediate over $K_0$, because $E$ is, and $\Lambda(s) = -2 < \infty$. So $E_s$ with the element $s$ is a base as in the Setting, with $\lambda_s = -2$. Let $N_s = h_N(E_s)$, a henselization of $E_s$.

*$\theta$ is not in $N_s$.* By Lemma 3.53.1 (4) with $H = N_s$ and $y = s$, the system $((s, x), \nu)$ is analytically bounded with $C_0 = \Lambda(s) = -2$. Let $\partial = \partial^{[e_0]}$ on $N_s$, for the system $\zeta = (s, x_1, x_2)$. By Lemma 3.52.2 it is a derivation of $N_s$, it is $0$ on $k(x)$, and $\partial s = 1$. Assume $\theta \in N_s$. From $\theta^2 + \theta = s$ we get $2\theta\partial\theta + \partial\theta = 1$, so $\partial\theta = 1$. The bound gives $\nu(\partial(\theta - a)) \ge \nu(\theta - a) - C_0$ for $a \in K_0$, that is, $\nu(\theta - a) \le \nu(1) + C_0 = -2$. But $\nu(\theta - b_1) \approx -1.17 > -2$. So $\theta \notin N_s$.

*The step.* So $X^2 - X - s$ has no root in $E_s$ and in $E_s^h$. The field $F = E_s(\theta) = k(x, \theta) = k(x, t) = E$ is immediate over $E_s$, so $F/E_s$ is in case 3 of Proposition 3.50.12, a defect step of degree $2$. Here $F^h = N = N_s(\theta)$: the field $N_s(\theta) \subseteq N$ is finite over $N_s$, so it is henselian by fact (b), and it contains $E$, so it contains $h_N(E) = N$ by Lemma 3.52.1 (1). The representative $s$ of the class $s + \wp(N_s)$ is the polynomial representative $h(s)$ with $h = T$ over the base $E_s$, and $J(T) = 1$. Theorem 3.53.12 applies with $A = 0$, $B = 1$ and $t' = s$, and it gives $N = h_N(k(x, \theta))$, which we knew. The representative $s - \wp(s) = s^2$ is $h(s)$ with $h = T^2$, and $S(T^2) = \{2\}$ in characteristic $2$, so $J(T^2) = 2$. Corollary 3.53.13 gives M($F$). This is not new, because $F = k(x, t)$ is rational and has the good ring $k[x, t]_{(x, t)}$ (Example 3.52.16).

Lean: `Singularity.inv_mul_valuation_apply_le_valuation_sub` (the step $\nu(\theta - a) \le \nu(\partial\theta) + C_0$, with $D = \partial$, the bound $\nu(\partial g) \ge \nu(g) - C_0$ for each $g \in N_s$, and $\partial a = 0$. The Lean statement is in multiplicative notation.)

**Example 3.53.18 (a ramified step with $J = 1$).** Let $p = 2$ and $f = x_1^{-2}t \in N$, so $f = h(t)$ with $h = x_1^{-2}T$ and $J(h) = 1$. Then $\nu(f) = -\sqrt{2} < 0$. Let $\theta$ be a root of $X^2 - X - f$ in an extension of $N$, and let $H = N(\theta)$. Then $2\nu(\theta) = \nu(f)$, so $\nu(\theta) = -\sqrt{2}/2$. This value is not in $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt{2}$, because $\nu(f) \notin 2\Gamma$. So $H/N$ is not immediate, and $(H, \theta, f)$ is not a defect step: it is ramified. The swap still works in part. With $A = 0$ and $B = x_1^{-2}$ we get $t' = x_1^2f = x_1^2(\theta^2 - \theta) = t$, and $t' \in N \cap K(\theta)$. So parts 1 to 4 of Proposition 3.53.11 hold: $H = h_H(k(x, \theta))$, $\theta$ is transcendental over $K$, and $\Lambda(\theta) < \infty$. But $K_0(\theta)/K_0$ is not immediate, so Lemma 3.53.1 and part 5 do not apply to $\theta$. For the field $F = E(\theta) = k(x, \theta)$, Proposition 3.50.13 gives a good ring.

Lean: `Singularity.valuation_pow_eq_of_artinSchreier` (the step $2\nu(\theta) = \nu(f)$ from $\theta^2 - \theta = f$ and $\nu(f) < 0$.)

Lean: `Singularity.valuation_ne_of_artinSchreier` (the step $\nu(\theta) \ne \nu(c)$ for each $c \in N$, from $\nu(f) \notin 2\Gamma$, where $\Gamma$ is the value group of $N$.)

**Example 3.53.19 (numbers for the dominant index).** Let $p = 2$ and $h = T^3$. Then $h^{[1]} = 3T^2 = T^2$, $h^{[2]} = 3T = T$ and $h^{[3]} = 1$. So $\beta_1 = 4 - 2\sqrt{2}$, $\beta_2 = 2 - \sqrt{2}$ and $\beta_3 = 0$, and the numbers $\beta_j + j\lambda$ are $5 - 2\sqrt{2} \approx 2.172$, $4 - \sqrt{2} \approx 2.586$ and $3$. So $J(h) = 1$, although $\deg h > p$. Here $\nu(t^3) = 6 - 3\sqrt{2} > 0$, so the step of $t^3$ is split. Next let $p = 3$ and $h = x_1^{-3}T^2$. Then $h^{[1]} = 2x_1^{-3}T$ and $h^{[2]} = x_1^{-3}$, so $\beta_1 = -1 - \sqrt{2}$ and $\beta_2 = -3$, and the numbers are $-\sqrt{2} \approx -1.414$ and $-1$. So $J(h) = 1$, as Corollary 3.53.14 says for $\deg h = 2 < 3$. Here $\nu(h(t)) = 1 - 2\sqrt{2}$, and this value is not in $3\Gamma$, so the step of $h(t)$ is ramified, as in Example 3.53.18. In both cases $\nu(h(t)) < \mu_h$, as Lemma 3.53.3 (3) says.

This statement is not in Lean.

### What this section does not prove

- It does not solve Problem 3.50.20. That problem stays open. The section does not prove local uniformization or resolution of singularities in characteristic $p$ and dimension 4 or more. These problems are open.
- It treats only the bases $E = k(x, t)$ of the Setting, with $E/k(x)$ immediate and $\Lambda(t) < \infty$. A general field $E$ with a good ring need not be of this form.
- It gives no field $F$ with M($F$) that was not known before. In Example 3.53.17 the field $F$ is rational.
- It does not treat $m = 1$, where no base of this kind exists (Exercise 1).
- It does not compute the degree $[H : h_H(K(\theta_g))]$ when the test fails, and it does not decide what happens for a class whose representatives all have $J(h) \ge p$.
- It does not prove the converse of Theorem 3.53.12.

**Problem 3.53.20 (a representative with dominant index one).** Let $E$ and $N$ be as in the Setting, and let $(H, \theta, f)$ be an Artin-Schreier defect step over $N$. Does the class $f + \wp(N)$ have a representative that satisfies (AF)? By Corollary 3.53.10, the same question is: is there a polynomial representative $h(t)$ with $h \in K_0[T]$ and $J(h) = 1$?

Status: open.

In Example 3.53.17 the answer is yes. We know no defect step where the answer is no. A positive answer for all defect steps over all bases of the Setting gives, by Corollary 3.53.13, a positive answer to Problem 3.50.20 for the fields $E$ of the Setting.

### Exercises

1. Let $m = 1$ in the Setting. Show that each value $\nu(t - a)$ with $a \in K_0$ lies in the discrete group $\mathbb{Z}\nu(x_1)$, and conclude from Lemma 3.53.1 (1) that there is no element $t$ with $K_0(t)/K_0$ immediate and $\Lambda(t) < \infty$.
2. Let $g = c\prod_{i=1}^d(T - \alpha_i)$ over a field. Prove $g^{[j]} = c\sum_{|S| = j}\prod_{i \notin S}(T - \alpha_i)$ from the Leibniz rule for Hasse derivatives. For $j = 1$, show that $g^{[1]}/g = \sum_i1/(T - \alpha_i)$, and compare with the usual logarithmic derivative.
3. Let $h \in K[T]$ be nonconstant, let $u \in K^\times$ and $b \in K$. Show that $\beta_j(uh + b) = \beta_j(h) + \nu(u)$ for $j \ge 1$, and that $J(uh + b) = J(h)$. Show that $J(h) = 1$ gives $\mu_h = \beta_1 + \lambda$ and $\nu(h(t) - h(a_r)) = \beta_1 + \gamma_r$ for large $r$.
4. Let $p = 2$, let $h = B_2T^2 + B_1T + B_0 \in K[T]$, and assume $B_2 = D^2$ with $D \in K$. Show that $h(t) - \wp(Dt) = (B_1 + D)t + B_0$. Conclude that if $B_1 + D \ne 0$, then the class of $h(t)$ has a representative with dominant index $1$.
5. Let $(H, \theta, f)$ be an Artin-Schreier defect step over $N$. Show that $\nu(\theta - c) < 0$ for each $c \in N$, and that the set $\{\nu(\theta - c) : c \in N\}$ has no maximum. Use Lemma 3.53.8 (2) for the first claim, and the residue argument of the proof of Lemma 3.53.1 (1) for the second.

### Status

- Lemmas 3.53.1, 3.53.2, 3.53.3, 3.53.8 and 3.53.9, Corollary 3.53.10, Proposition 3.53.11, Theorem 3.53.12 and Corollaries 3.53.6, 3.53.13 and 3.53.14 are a result of this project. The proofs are new, and they are not yet in a journal. They use the facts (a) and (b) of Section 3.45, Lemma 3.52.1, Lemma 3.52.2, Theorem 3.52.6, Lemma 3.52.12, and Volume 5, Corollary 4.5.6 ([Kap42] and [Kuh10] through that corollary).
- Corollaries 3.53.6 and 3.53.13 also use Theorem 3.52.13, so they have cited input through Proposition 3.50.7 (see the status of Proposition 3.50.7 in Section 3.50).
- Theorem 3.53.5 is known in substance: it is Volume 5, Lemma 4.5.10, and it corresponds to [KV, Proposition 7.4] and to [Kap42, Lemma 8] as described in its status.
- Examples 3.53.16 to 3.53.19 are computed by hand.
- Problem 3.53.20 is open.
- The steps named in the Lean lines are in Lean. The statements of this section as a whole are not in Lean.
- The proofs were read inside the project only. An outside expert has not yet read them. The map has no nodes for the new statements yet.

### Notes and references

The method is the Taylor method at the limit $t$ of a pseudo Cauchy sequence of transcendental type, as in Volume 5, Section 4.5, combined with the perturbation theorem of Section 3.52. The swap of a generator for the root of an Artin-Schreier equation is the step that [KV, Introduction] describes for tame fields.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: Theorem 3, through Volume 5, Theorem 4.5.3 and Corollary 4.5.6, in Lemmas 3.53.1 and 3.53.2 (transcendental type). Lemma 8 (the index $h$) is cited in the status of Theorem 3.53.5 and in Remark 3.53.15 through [KV, Introduction]. We did not read [Kap42].
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: Theorem 1.1, through Volume 5, Theorem 4.5.4 and Corollary 4.5.6, for the algebraic maximality of $K$ in Lemma 3.53.8 (3) and for transcendental type.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used through the facts (a) and (b) of Section 3.45, for Hensel's lemma in Lemma 3.53.8 (2), and for the definition of a tame field in Remark 3.53.15.
- [KV] F.-V. Kuhlmann and I. Vlahu, The relative approximation degree in valued function fields, Math. Z. 276 (2014), arXiv 1304.0200. Used only in the status of Theorem 3.53.5 and in Remark 3.53.15: the Introduction, Lemma 5.2, Corollary 5.5, Proposition 7.4, Theorem 9.1 and Theorem 10.7. We do not use [KV] in the proofs. We used the numbering of version 1 of the arXiv text and did not check it against the journal.
