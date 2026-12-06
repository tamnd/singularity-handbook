---
title: Worked examples at the second level
nodes: []
sources: [Kap42, Kuh10, KK09, Kuh-book, CP19, CJS20]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Worked examples at the second level

This section takes explicit fields through the case split of Target T5-R. Each field is a subfield $F = k(x, t_1, t_2)$ of a field of Hahn series. So each element has a series, and each value is the least exponent of a series. We compute every value and every pseudo Cauchy sequence (pCs) that an argument uses, and we checked each number twice by hand. The cells are those of Section 9.1: cell 1 ($\lambda_1 = \infty$), cell 2 (the approximation type of $t_2$ over $E$ is transcendental), cell 3 (the type is algebraic, and a good pair of Corollary 3.59.11 generates $F$) and cell 4 (Setting S with no good pair). The examples are Test 1 and Test 2 of Section 3.58 (Examples 9.9.3 and 9.9.4), one field for each decided cell (Examples 9.9.5 to 9.9.9), the field $F_*$ of Theorem 9.8.15 (Example 9.9.10) and the test bed of Cossart and Piltant (Example 9.9.11). A table at the end gives the cell of each example and the result that closes it.

Sections 3.58 and 3.59 choose the transcendental elements of their examples by a count. Here we choose them explicitly, over a larger field of constants, so that each value can be computed. Two lemmas make this work. Lemma 9.9.1 reads distances off the coefficients of a series, and Lemma 9.9.2 turns a bound on distances into the transcendental type. The section proves no new case of T5-R. Example 9.9.6, a field in cell 2 and not in cell 1, is new.

### Setting

We keep the data of Target T5 (Definition 9.1.1) and the notation of Sections 9.1 to 9.3. Unless we say otherwise, $p = 2$. Let $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$ and $G = \mathbb{Q}\Gamma_0$. For an algebraically closed field $k$ of characteristic 2 let $H = k((u^{\Gamma_0}))$ and $\mathbb{M} = k((u^G))$ be the fields of Hahn series with exponents in $\Gamma_0$ and in $G$. The valuation $\nu$ of a series is its least exponent. Put $u_1 = u^1$, $u_2 = u^{\sqrt2}$, $K_0 = k(u_1, u_2)$, $x = (u_1, u_2)$ and $m = 2$. For $a = (a_1, a_2) \in \mathbb{Z}^2$ write $u^a = u_1^{a_1}u_2^{a_2}$, so $\nu(u^a) = a_1 + a_2\sqrt2$.

Facts on these fields. The field $H$ is henselian [Kuh-book]. It has the value group $\Gamma_0$ and the residue field $k$, so each field between $K_0$ and $H$ is immediate over $K_0$. The field $\mathbb{M}$ is complete. It is maximally complete, its value group is divisible and its residue field is algebraically closed, so it is algebraically closed [Kap42]. So $\mathbb{M}$ contains a completion $\hat F$ of each subfield $F$ of $H$ and an algebraic closure $\tilde\Omega$ of $\hat F$ with the unique extension of $\nu$. We take closures, algebraic closures and henselizations inside $\mathbb{M}$. For a subfield $L$ of $\mathbb{M}$, $L^a$ is its algebraic closure in $\mathbb{M}$, and the distance of $t$ to $L$ is $\operatorname{dist}(t, L) = \sup \nu(t - L)$.

The data of Test 1. Let $\lambda = \sqrt2 - 1$, write $\lambda^n = A_n + B_n\sqrt2$ with $v_n = (A_n, B_n) \in \mathbb{Z}^2$, and put
$$\tau_n = u_1u^{-v_n}, \qquad s_n = \nu(\tau_n) = 1 - \lambda^n, \qquad w = \sum_{n \ge 1}\tau_n, \qquad c_N = \sum_{n \le N}\tau_n.$$
The data of Test 2 add $\vartheta = u_1^{-2}w$, $t_1 = \vartheta^2 + \vartheta$, $E = K_0(t_1)$, $g = X^2 + X + t_1$, $c'_N = u_1^{-2}c_N$, an element $z \in H$ transcendental over $K_0(\vartheta)$ with $\nu(z) > 0$, $t_2 = \vartheta + z$ and $F = E(t_2)$. For a quadratic polynomial $f = X^2 + aX + b$ in characteristic 2 we have $f(c + Y) = f(c) + aY + Y^2$, so the Hasse derivatives are $f^{[1]} = a$ and $f^{[2]} = 1$.

Two fields of constants. Let $k_0 = \overline{\mathbb{F}}_2$, the field of Sections 3.58 and 3.59. Let $k_*$ be the algebraic closure of $\mathbb{F}_2(\sigma_n, r_n : n \ge 1)$, where the $\sigma_n$ and $r_n$ are algebraically independent over $\mathbb{F}_2$. Both fields are countable. The proofs of Propositions 3.58.9, 3.58.12, 3.58.13 and 3.59.20 use only that $k$ is algebraically closed of characteristic 2 and countable. The countability serves only to choose $z$. So these results hold for $k = k_*$, and we use them for both fields.

Closures. For a set $S \subseteq \mathbb{M}$ let $\operatorname{cl}(S)$ be the closure in $\mathbb{M}$ of $K_0(S)^a$. It is a complete and algebraically closed field [Kuh-book]. Definition 9.8.1 defines the invariant $\tau(F)$ with these closures: $\tau(F) = 0$ if $F \subseteq \operatorname{cl}(\emptyset)$, $\tau(F) = 1$ if $\tau(F) \ne 0$ and $F \subseteq \operatorname{cl}(u)$ for some $u \in \mathbb{M}$, and $\tau(F) = 2$ in the other cases. We use Theorem 9.8.4: if $s_1 \notin \operatorname{cl}(s_2)$ and $s_2 \notin \operatorname{cl}(s_1)$, then no $u \in \mathbb{M}$ has $s_1, s_2 \in \operatorname{cl}(u)$.

Good pairs. As in Section 9.7, a pair $(u, v)$ of elements of $F$ is good if $v$ is transcendental over $k(x, u)$, and $v$ lies in the closure of $k(x, u)$ or is of transcendental type over $k(x, u)$. We say that $v$ is dense over $k(x, u)$ in the first case.

### Two lemmas on coefficients

For a set $S \subseteq \mathbb{M}$ let $k_S$ be the algebraic closure in $k$ of the field generated over $\mathbb{F}_2$ by the coefficients of the elements of $S$. For an algebraically closed subfield $k' \subseteq k$ put $\mathbb{M}_{k'} = k'((u^G)) \subseteq \mathbb{M}$. The coefficients of $u_1$, $u_2$, $\tau_n$, $w$, $\vartheta$ and $c'_N$ are $0$ and $1$. So $k_S = \overline{\mathbb{F}}_2$ for each set $S$ of these elements.

**Lemma 9.9.1 (coefficients).** Let $S \subseteq \mathbb{M}$ be finite.

1. The field $\mathbb{M}_{k'}$ is algebraically closed for each algebraically closed subfield $k' \subseteq k$.
2. Let $a \in K_0(S)^a$. Then there is a finite set $A \subseteq k$ such that $a \in \mathbb{M}_{k'}$, where $k'$ is the algebraic closure of $k_S(A)$ in $k$.
3. Let $\theta \in \mathbb{M}$, and let $e_1 < e_2 < \cdots$ be exponents in $G$ with the limit $\Lambda \in \mathbb{R} \cup \{\infty\}$. Assume that the coefficients $\theta_{e_n}$ of $\theta$ at $e_n$ are algebraically independent over $k_S$. Then $\nu(\theta - a) < \Lambda$ for each $a \in K_0(S)^a$, and $\theta$ is transcendental over $K_0(S)$. If $\Lambda < \infty$, then $\theta \notin \operatorname{cl}(S)$.

Status: a result of this project; the proof in this section has not had an outside reading. Part 1 has the cited input [Kap42]. Parts 2 and 3 are elementary.

Lean: parts 1 and 2, with the exponents in $\mathbb{R}$ in place of $G$ (tamnd/singularity-lean#1198). For part 1, `Singularity.T5HahnAlgClosed.isAlgClosed_hahnSeries` proves that the Hahn field `HahnSeries ℝ K` is algebraically closed for each algebraically closed field $K$, of any characteristic, with the instance `Singularity.T5HahnAlgClosed.instIsAlgClosedHahnSeries`. The proof does not cite [Kap42]. It builds a root of a polynomial as a maximal partial root, by Zorn's lemma and a Newton step. `Singularity.T5HahnAlgClosed.hahnAlgClosed` proves with it the named statement `Singularity.T5CoefficientCriterion.HahnAlgClosed`. For part 2, `Singularity.T5HahnAlgClosed.exists_finset_of_isRoot` proves: let $K$ be a subfield of an algebraically closed field $k$, let $Z$ be a set of series in `HahnSeries ℝ k` with all coefficients in $K$, and let $a$ be a root of a nonzero polynomial whose coefficients lie in the field generated by the constants $k$ and by $Z$. Then there is a finite set $A \subseteq k$ such that each coefficient of $a$ is algebraic over $K(A)$. With $K = k_S$ and $Z = S \cup \{u_1, u_2\}$, this gives part 2. Part 3 is not in Lean.

*Proof.* (1) The field $\mathbb{M}_{k'}$ is maximally complete, with the divisible value group $G$ and the algebraically closed residue field $k'$. So it is algebraically closed [Kap42].

(2) The coefficients of the minimal polynomial of $a$ over $K_0(S)$ are quotients of polynomials in $u_1$, $u_2$ and the elements of $S$, with coefficients in $k$. Let $A$ be the finite set of these coefficients in $k$. The elements $u_1$, $u_2$ and the elements of $S$ have their coefficients in $k_S \subseteq k'$, so they lie in $\mathbb{M}_{k'}$. So the minimal polynomial of $a$ has its coefficients in $\mathbb{M}_{k'}$. By part 1 it splits into linear factors over $\mathbb{M}_{k'}$. So its root $a$ lies in $\mathbb{M}_{k'}$.

(3) Let $a \in K_0(S)^a$, and take $A$ and $k'$ as in part 2. The transcendence degree of $k'$ over $k_S$ is at most $|A|$. So at most $|A|$ of the algebraically independent elements $\theta_{e_n}$ lie in $k'$. Choose $n$ with $\theta_{e_n} \notin k'$. The coefficient of $\theta - a$ at $e_n$ is $\theta_{e_n} - a_{e_n}$, and $a_{e_n} \in k'$. So this coefficient is not $0$, and $\nu(\theta - a) \le e_n < \Lambda$. In particular $\theta \ne a$ for each $a \in K_0(S)^a$, so $\theta$ is transcendental over $K_0(S)$. If $\Lambda < \infty$, then no element of $K_0(S)^a$ has a distance larger than $\Lambda$ to $\theta$, so $\theta$ does not lie in the closure $\operatorname{cl}(S)$. $\square$

**Lemma 9.9.2 (a bound on distances gives the transcendental type).** Let $L \subseteq \mathbb{M}$ be a subfield, and let $(c_\rho)$ be a pCs in $L$ with a limit $\theta \in \mathbb{M}$, the distances $\gamma_\rho = \nu(\theta - c_\rho)$ and the breadth $\delta = \sup_\rho\gamma_\rho$. Assume that $\nu(\theta - a) < \delta$ for each $a \in L^a$. Then $(c_\rho)$ is of transcendental type over $L$, it has no limit in $L$, and $\theta$ is transcendental over $L$.

Status: a classical argument of Kaplansky [Kap42], in the direction that we need. The proof is elementary.

This statement is not in Lean.

*Proof.* Let $f \in L[X]$ be nonzero, and write $f = \beta\prod_i(X - a_i)$ with $\beta \in L$ and $a_i \in L^a$. Each $\nu(\theta - a_i)$ is smaller than $\delta$, and the $\gamma_\rho$ increase to $\delta$. So for large $\rho$ we have $\gamma_\rho > \nu(\theta - a_i)$ for each $i$. Then $c_\rho - a_i = (c_\rho - \theta) + (\theta - a_i)$ has the value $\nu(\theta - a_i)$. So $\nu(f(c_\rho)) = \nu(\beta) + \sum_i\nu(\theta - a_i)$ for large $\rho$, and the pCs is of transcendental type. A limit $b \in L$ would have $\nu(\theta - b) \ge \gamma_\rho$ for each $\rho$, so $\nu(\theta - b) \ge \delta$, against the hypothesis. If $\theta \in L^a$, then $a = \theta$ gives $\nu(\theta - a) = \infty \ge \delta$, against the hypothesis. $\square$

### Test 1 and Test 2 in full

**Example 9.9.3 (Test 1 in full).** Take the data of Test 1, with $k = k_0$ or $k = k_*$.

1. The powers of $\lambda$ satisfy $v_0 = (1, 0)$, $v_1 = (-1, 1)$ and $v_{n+2} = v_n - 2v_{n+1}$. The first values are in the table below. The exponent $e$ of $\tau_n = u^e$ is $e = (1 - A_n, -B_n)$.

| $n$ | $v_n$ | $\lambda^n$ | $\tau_n$ | $s_n$ exact | $s_n$ |
|---|---|---|---|---|---|
| 1 | $(-1, 1)$ | 0.414214 | $u_1^{2}u_2^{-1}$ | $2 - \sqrt2$ | 0.5858 |
| 2 | $(3, -2)$ | 0.171573 | $u_1^{-2}u_2^{2}$ | $2\sqrt2 - 2$ | 0.8284 |
| 3 | $(-7, 5)$ | 0.071068 | $u_1^{8}u_2^{-5}$ | $8 - 5\sqrt2$ | 0.9289 |
| 4 | $(17, -12)$ | 0.029437 | $u_1^{-16}u_2^{12}$ | $12\sqrt2 - 16$ | 0.9706 |
| 5 | $(-41, 29)$ | 0.012193 | $u_1^{42}u_2^{-29}$ | $42 - 29\sqrt2$ | 0.9878 |
| 6 | $(99, -70)$ | 0.005051 | $u_1^{-98}u_2^{70}$ | $70\sqrt2 - 98$ | 0.9949 |
| 7 | $(-239, 169)$ | 0.002092 | $u_1^{240}u_2^{-169}$ | $240 - 169\sqrt2$ | 0.9979 |

2. $\nu(w - c_N) = s_{N+1}$, and $\nu(w - c) < 1$ for each $c \in K_0$. So $(c_N)$ is a pCs in $K_0$ with the limit $w$, the distances $\gamma_N = s_{N+1}$ and the breadth $1$, and $\operatorname{dist}(w, K_0) = 1$. The pCs is of transcendental type over $K_0$, and $w$ is transcendental over $K_0$.
3. Let $f = X^2 + \tau_1X + \tau_1\tau_2$. Then $f(c_1) = \tau_1\tau_2$ with the value $\sqrt2 \approx 1.4142$, $f(c_2) = \tau_2^2$ with the value $4\sqrt2 - 4 \approx 1.6569$, and $\nu(f(c_N)) = s_1 + s_3 = 10 - 6\sqrt2 \approx 1.5147$ for $N \ge 3$. The values of $f^{[1]} = \tau_1$ and $f^{[2]} = 1$ are $\beta_1 = s_1$ and $\beta_2 = 0$. The least index of Lemma 3.58.6 for $Z = \{f\}$ is $\rho_0 = 3$.
4. Put $x_1 = u^{v_4} = u_1^{17}u_2^{-12}$ and $x_2 = u^{v_5} = u_1^{-41}u_2^{29}$. Then $u_1 = x_1^{29}x_2^{12}$, $u_2 = x_1^{41}x_2^{17}$, $\nu(x_1) = \lambda^4 \approx 0.029437$ and $\nu(x_2) = \lambda^5 \approx 0.012193$. In the exponents of $x$, the elements $\tau_1, \dots, \tau_7$ are $x^{(17, 7)}$, $x^{(24, 10)}$, $x^{(27, 11)}$, $x^{(28, 12)}$, $x^{(29, 11)}$, $x^{(28, 14)}$ and $x^{(31, 7)}$.
5. With $t' = (w - c_4)/\tau_4$, of the value $s_5 - s_4 = 58 - 41\sqrt2 \approx 0.017244$,
$$f(w) = x_1^{44}x_2^{18}\Big(1 + x_1x_2(1 + t') + x_1^4x_2^2 + x_1^{10}x_2^4 + x_1^{12}x_2^6(1 + t'^2)\Big),$$
and the bracket is a unit of $k[x_1, x_2, t']_{(x_1, x_2, t')}$.

Status: a result of this project, with the cited input of Proposition 3.58.9. The numbers are a direct computation, checked twice by hand: each value of $\tau_n$ was computed from its exponent in $u$ and again from its exponent in $x$.

This statement is not in Lean.

*Proof.* (1) We have $\lambda^2 = 3 - 2\sqrt2 = 1 - 2\lambda$, so $\lambda^{n+2} = \lambda^n - 2\lambda^{n+1}$, which gives the recursion. For example $v_7 = v_5 - 2v_6 = (-41, 29) - (198, -140) = (-239, 169)$, and $v_8 = (577, -408)$. The exponent of $\tau_n = u_1u^{-v_n}$ is $(1, 0) - v_n$. Its value is $1 - A_n - B_n\sqrt2 = 1 - \lambda^n$. For instance $\tau_7 = u^{(240, -169)}$ has the value $240 - 169\sqrt2 = 1 - \lambda^7$.

(2) This is Proposition 3.58.9, parts 1 to 3. In short: the support of an element of $K_0$ meets $(-\infty, 1)$ in a finite set, and the support $\{s_n\}$ of $w$ is infinite with all coefficients $1$. The tail $w - c_N = \sum_{n > N}\tau_n$ has the value of its first term $\tau_{N+1}$.

(3) In characteristic 2, $c_N^2 = \sum_{n \le N}\tau_n^2$. So
$$f(c_N) = \sum_{2 \le n \le N}\tau_n^2 + \sum_{3 \le n \le N}\tau_1\tau_n \qquad (N \ge 3),$$
because $\tau_1^2$ and $\tau_1\tau_2$ occur twice. The value of $\tau_n^2$ is $2s_n$, and the value of $\tau_1\tau_n$ is $s_1 + s_n$. Here $2s_2 = 4\sqrt2 - 4 \approx 1.6569$, and $2s_n > 2s_2$ for $n > 2$. Also $s_1 + s_3 = (2 - \sqrt2) + (8 - 5\sqrt2) = 10 - 6\sqrt2 \approx 1.5147$, and $s_1 + s_n > s_1 + s_3$ for $n > 3$. A value $2s_n$ with $n \ge 2$ is never a value $s_1 + s_j$, because $2\lambda^n \le 2\lambda^2 \approx 0.343 < \lambda + \lambda^j$. So the least value is taken only by $\tau_1\tau_3 = u^{(10, -6)}$, and it is $10 - 6\sqrt2$. For $N = 1$ and $N = 2$ we get $f(c_1) = \tau_1\tau_2 = u^{(0, 1)}$, with the value $\sqrt2$, and $f(c_2) = \tau_2^2 = u^{(-4, 4)}$, with the value $4\sqrt2 - 4$. For the index: $\beta_1 + \gamma_N = s_1 + s_{N+1}$ is larger than $\nu(f(w)) = s_1 + s_3$ exactly when $N \ge 3$, and equal to it for $N = 2$. Also $\beta_2 + 2\gamma_N = 2s_{N+1} \ge 2s_2 > s_1 + s_3$ for each $N$. So $\rho_0 = 3$.

(4) A direct computation gives $\det(v_4, v_5) = 17 \cdot 29 - 12 \cdot 41 = 493 - 492 = 1$, $29v_4 + 12v_5 = (493 - 492, -348 + 348) = (1, 0)$ and $41v_4 + 17v_5 = (697 - 697, -492 + 493) = (0, 1)$. So $u^{(a, b)} = x^{a(29, 12) + b(41, 17)}$. For $\tau_1 = u^{(2, -1)}$ this gives $x^{(58 - 41, 24 - 17)} = x^{(17, 7)}$. The other exponents follow in the same way. The second check: the value of $x^{(p, q)}$ is $p\lambda^4 + q\lambda^5 = p(17 - 12\sqrt2) + q(-41 + 29\sqrt2)$. For $(17, 7)$ this is $289 - 287 + (-204 + 203)\sqrt2 = 2 - \sqrt2 = s_1$. For $(28, 12)$ it is $476 - 492 + (-336 + 348)\sqrt2 = 12\sqrt2 - 16 = s_4$. For $(31, 7)$ it is $527 - 287 + (-372 + 203)\sqrt2 = 240 - 169\sqrt2 = s_7$. The other four agree too.

(5) By the Taylor formula at $c_4$, $f(w) = f(c_4) + \tau_1\tau_4t' + \tau_4^2t'^2$, with $f(c_4) = \tau_1\tau_3 + \tau_1\tau_4 + \tau_2^2 + \tau_3^2 + \tau_4^2$. In the exponents of $x$ the five terms of $f(c_4)$ are $(44, 18)$, $(45, 19)$, $(48, 20)$, $(54, 22)$ and $(56, 24)$. Their differences to $(44, 18)$ are $(0, 0)$, $(1, 1)$, $(4, 2)$, $(10, 4)$ and $(12, 6)$. The coefficient of $t'$ is $\tau_1\tau_4 = x^{(45, 19)}$, and the coefficient of $t'^2$ is $\tau_4^2 = x^{(56, 24)}$. This gives the formula. The bracket lies in $1 + (x_1, x_2, t')$. Finally $\nu(t') = s_5 - s_4 = \lambda^4 - \lambda^5 = (17 - 12\sqrt2) - (-41 + 29\sqrt2) = 58 - 41\sqrt2$. $\square$

**Example 9.9.4 (Test 2 in full).** Take the data of Test 2, with $k = k_0$ or $k = k_*$ and any $z$. These are data of Target T5 with $m = 2$ (Example 9.1.8).

1. $\nu(\vartheta) = -\sqrt2$, $\nu(t_1) = -2\sqrt2 \approx -2.8284$, and $\nu(t_2) = -\sqrt2$.
2. $\nu(\vartheta - c'_N) = \nu(t_2 - c'_N) = \gamma_N$ with $\gamma_N = s_{N+1} - 2 = -1 - \lambda^{N+1}$. The first values are in the table below.
3. Put $d_N = c_N'^2 + c'_N \in K_0$. Then $\nu(t_1 - d_N) = 2\gamma_N$, and $\lambda_1 = -2$.
4. $\lambda_2 = -1$. For each $c \in E$, $\nu(g(c)) = 2\nu(t_2 - c) < -2$. Also $g(t_2) = z^2 + z$, with the value $\nu(z) > 0$.
5. Setting S holds with $t = t_2$, the pCs $(c'_N)$, $d = 2$, $\delta = -1$, $\eta = \vartheta$ and $z = t_2 - \vartheta$. The roots of $g$ are $\vartheta$ and $\vartheta + 1$, and the Krasner condition (K) of Theorem 3.59.14 holds.

| $N$ | $\gamma_N$ exact | $\gamma_N$ | $2\gamma_N$ exact | $2\gamma_N$ |
|---|---|---|---|---|
| 1 | $-4 + 2\sqrt2$ | $-1.1716$ | $-8 + 4\sqrt2$ | $-2.3431$ |
| 2 | $6 - 5\sqrt2$ | $-1.0711$ | $12 - 10\sqrt2$ | $-2.1421$ |
| 3 | $-18 + 12\sqrt2$ | $-1.0294$ | $-36 + 24\sqrt2$ | $-2.0589$ |
| 4 | $40 - 29\sqrt2$ | $-1.0122$ | $80 - 58\sqrt2$ | $-2.0244$ |
| 5 | $-100 + 70\sqrt2$ | $-1.0051$ | $-200 + 140\sqrt2$ | $-2.0101$ |
| 6 | $238 - 169\sqrt2$ | $-1.0021$ | $476 - 338\sqrt2$ | $-2.0042$ |

Status: a result of this project, with the cited input of Propositions 3.58.9 and 3.58.12 and Example 3.59.18. The numbers are a direct computation, checked twice by hand.

This statement is not in Lean.

*Proof.* (1) The first term of $w$ is $\tau_1 = u_1^2u_2^{-1}$, so the first term of $\vartheta$ is $u_2^{-1}$, with the value $-\sqrt2$. The value of $\vartheta^2$ is $-2\sqrt2$, smaller than the value of $\vartheta$, so $\nu(t_1) = -2\sqrt2$. Since $\nu(z) > 0 > -\sqrt2$, $\nu(t_2) = \nu(\vartheta)$.

(2) $\vartheta - c'_N = u_1^{-2}(w - c_N)$ has the value $-2 + s_{N+1} = -1 - \lambda^{N+1}$, and $\nu(z) > 0 > \gamma_N$. For the table: $\gamma_1 = -1 - \lambda^2 = -1 - (3 - 2\sqrt2) = -4 + 2\sqrt2$, $\gamma_2 = -1 - (5\sqrt2 - 7) = 6 - 5\sqrt2$, $\gamma_3 = -1 - (17 - 12\sqrt2)$, $\gamma_4 = -1 - (29\sqrt2 - 41)$, $\gamma_5 = -1 - (99 - 70\sqrt2)$ and $\gamma_6 = -1 - (169\sqrt2 - 239)$. The second check uses the decimals of $\lambda^n$ in Example 9.9.3: $-1 - 0.171573 = -1.1716$, and so on. The first terms are explicit: $c'_1 = u_2^{-1}$, and $c'_2 - c'_1 = u_1^{-2}\tau_2 = u^{(-4, 2)}$, with the value $-4 + 2\sqrt2 = \gamma_1$.

(3) In characteristic 2, $\varphi(X) = X^2 + X$ is additive. So $t_1 - d_N = (\vartheta - c'_N)^2 + (\vartheta - c'_N)$, and its value is $2\gamma_N$, because $\gamma_N < 0$. For example $d_1 = u_2^{-2} + u_2^{-1}$, and $\nu(t_1 - d_1) = -8 + 4\sqrt2$. The values $2\gamma_N$ increase to $-2$. The pCs $(d_N)$ is of transcendental type over $K_0$ (Proposition 3.58.12, part 1), so its distances are cofinal in $\nu(t_1 - K_0)$ (Lemma 3.58.4, part 1). So $\lambda_1 = -2$.

(4) This is Proposition 3.58.12, parts 3 and 4: $\nu(t_2 - c) = \nu(\vartheta - c) < -1$ for each $c \in E$, and $g(c) = (c + \vartheta)^2 + (c + \vartheta)$. With $\gamma_N \to -1$ this gives $\lambda_2 = -1$. Next, $g(t_2) = (\vartheta + z)^2 + (\vartheta + z) + \vartheta^2 + \vartheta = z^2 + z$, and $\nu(z^2) = 2\nu(z) > \nu(z)$.

(5) This is Example 3.59.18. The breadth is $\sup_N\gamma_N = -1$. The other root of $g$ is $\vartheta + 1$, because $g(\vartheta + 1) = g(\vartheta) + 1 + 1 = 0$. So (K) reads $\nu(z) > \nu(\vartheta - (\vartheta + 1)) = \nu(1) = 0$, which holds. $\square$

In the language of Section 9.1 the field $F$ of Example 9.9.4 has $\lambda_1 < \infty$ and the algebraic type. So it is not in cell 1 and not in cell 2, and the method of Theorem 9.3.7 stops at the polynomial $g$ (Example 9.3.9). Whether it lies in cell 3 depends on $z$. Examples 9.9.7 to 9.9.9 treat three choices of $z$. Example 9.9.10 changes $\vartheta$ and $z$ together. Example 9.5.23 gives the polynomial data of Test 2.

### One field for each decided cell

**Example 9.9.5 (cell 1).** Let $k = k_*$, and put
$$z_0 = \sum_{n \ge 1}r_nu_1^n \in u_1k[[u_1]], \qquad t_1 = z_0, \qquad t_2 = w, \qquad E = K_0(z_0), \qquad F = K_0(z_0, w).$$
This is the field of Example 9.2.7 with an explicit choice of the element that is called $z$ there.

1. $z_0$ is transcendental over $K_0(w)$, and these are data of Target T5 with $m = 2$.
2. $\nu(z_0 - \sum_{j \le n}r_ju_1^j) = n + 1$ for each $n \ge 0$. So $\lambda_1 = \infty$.
3. $\nu(w - c_N) = s_{N+1}$, and $\nu(w - c) < 1$ for each $c \in E$. So $\lambda_2 = 1$.
4. $F$ lies in cell 1, and M($F$) holds by Proposition 9.2.1. The pCs $(c_N)$ is of transcendental type over $E$ (Example 9.3.8, part 1), so $F$ also lies in cell 2.

Status: a result of this project, with the cited input of Proposition 3.58.9, Proposition 9.2.1 and Example 9.3.8. The numbers are a direct computation.

This statement is not in Lean.

*Proof.* (1) Apply Lemma 9.9.1, part 3, with $S = \{w\}$, $\theta = z_0$ and $e_n = n$. Here $k_S = \overline{\mathbb{F}}_2$, and the coefficients $r_n$ of $z_0$ are algebraically independent over it. So $z_0$ is transcendental over $K_0(w)$. The rest is Example 9.2.7, part 1.

(2) $z_0 - \sum_{j \le n}r_ju_1^j = \sum_{j > n}r_ju_1^j$, and its first coefficient $r_{n+1}$ is not $0$. The values $n + 1$ are not bounded, so $\lambda_1 = \operatorname{dist}(z_0, K_0) = \infty$.

(3) This is Example 9.2.7, part 2: $\nu(w - E) = \nu(w - K_0)$ by Proposition 9.2.1, part 2. The first distances are $s_2 \approx 0.8284$, $s_3 \approx 0.9289$ and $s_4 \approx 0.9706$.

(4) Proposition 9.2.1, part 4, and Example 9.3.8, part 1, whose proof uses only that $z_0$ lies in the closure of $K_0$. Then Theorem 9.3.3 gives M($F$) a second time. $\square$

**Example 9.9.6 (cell 2 and not cell 1).** Let $k = k_*$, and put
$$\xi = \sum_{n \ge 1}r_nu_1\tau_n, \qquad \xi_N = \sum_{n \le N}r_nu_1\tau_n \in K_0, \qquad t_1 = w, \qquad t_2 = \xi, \qquad E = K_0(w), \qquad F = K_0(w, \xi).$$

1. $\xi$ is transcendental over $E$, and these are data of Target T5 with $m = 2$.
2. $\lambda_1 = 1$.
3. $\nu(\xi) = 3 - \sqrt2 \approx 1.5858$, $\nu(\xi - \xi_N) = 1 + s_{N+1}$, and $\nu(\xi - a) < 2$ for each $a \in E^a$. So $\lambda_2 = 2$.
4. The pCs $(\xi_N)$ is of transcendental type over $E$, and the approximation type of $\xi$ over $E$ is transcendental. So $F$ lies in cell 2, and not in cell 1. M($F$) holds by Theorem 9.3.3.
5. For example, $\nu(\xi - u_1w) = 3 - \sqrt2$.

The first distances are $1 + s_2 = 2\sqrt2 - 1 \approx 1.8284$, $1 + s_3 = 9 - 5\sqrt2 \approx 1.9289$, $1 + s_4 = 12\sqrt2 - 15 \approx 1.9706$ and $1 + s_5 = 43 - 29\sqrt2 \approx 1.9878$.

Status: a result of this project; the proof in this section has not had an outside reading. It has the cited input of Proposition 3.58.9, Lemma 3.58.4 and Theorem 9.3.3. The numbers are a direct computation, checked twice by hand.

This statement is not in Lean.

*Proof.* (1) The support of $\xi$ is $\{1 + s_n\}$, and its coefficient at $1 + s_n$ is $r_n$. Apply Lemma 9.9.1, part 3, with $S = \{w\}$, $\theta = \xi$, $e_n = 1 + s_n$ and $\Lambda = 2$. Here $k_S = \overline{\mathbb{F}}_2$. So $\nu(\xi - a) < 2$ for each $a \in K_0(w)^a$, and $\xi$ is transcendental over $E$. The element $w$ is transcendental over $K_0$ (Example 9.9.3, part 2). The fields $E$ and $F$ lie in $H$, so they are immediate over $K_0$, and the values $1$ and $\sqrt2$ of $x$ are linearly independent over $\mathbb{Q}$.

(2) $\lambda_1 = \operatorname{dist}(w, K_0) = 1$ by Example 9.9.3, part 2.

(3) The first term of $\xi$ is $r_1u_1\tau_1 = r_1u_1^3u_2^{-1}$, with the value $3 - \sqrt2$. The tail $\xi - \xi_N = \sum_{n > N}r_nu_1\tau_n$ has the first term $r_{N+1}u_1\tau_{N+1}$, with the value $1 + s_{N+1}$. For $M > N$ the difference $\xi_M - \xi_N$ has the same value. So $(\xi_N)$ is a pCs in $K_0 \subseteq E$ with the limit $\xi$ and the breadth $2$. The bound $\nu(\xi - a) < 2$ is part 1. So $\lambda_2 = \sup\nu(\xi - E) = 2$. The second check of the numbers: $1 + s_{N+1} = 2 - \lambda^{N+1}$, and $2 - 0.171573 = 1.8284$, $2 - 0.071068 = 1.9289$, $2 - 0.029437 = 1.9706$, $2 - 0.012193 = 1.9878$.

(4) Lemma 9.9.2 with $L = E$, the pCs $(\xi_N)$ and $\delta = 2$ shows that $(\xi_N)$ is of transcendental type over $E$. By Lemma 3.58.4, part 1, the approximation type of $\xi$ over $E$ is transcendental. Since $\lambda_1 = 1 < \infty$, the field is not in cell 1. Theorem 9.3.3 gives M($F$), with M($E$) from Proposition 9.3.2.

(5) $\xi - u_1w = \sum_n(r_n - 1)u_1\tau_n$, and the first coefficient $r_1 - 1$ is not $0$, because $r_1$ is transcendental over $\mathbb{F}_2$. $\square$

The constants $r_n$ do the work in this example. Over $k_0 = \overline{\mathbb{F}}_2$ all coefficients are algebraic over $\mathbb{F}_2$, Lemma 9.9.1 gives nothing, and we do not know a bound for $\nu(\xi - E)$ of this kind. Example 9.82.9 uses the same device of generic coefficients to give a second coordinate of transcendental type over a base that is not algebraically maximal.

**Example 9.9.7 (Proposition 3.58.13 made explicit).** Let $k = k_*$, take the data of Test 2 with $z = z_0 = \sum_{n \ge 1}r_nu_1^n$, and put $\zeta = z_0^2 + z_0$.

1. $z_0$ is transcendental over $K_0(\vartheta)$, $\nu(z_0) = 1$, and $z_0$ lies in the closure of $K_0$. Example 9.9.4 holds for this $z$: $\lambda_1 = -2$, $\lambda_2 = -1$, the type of $t_2$ over $E$ is algebraic, and $\nu(g(t_2)) = 1$.
2. $\zeta = \sum_{j \ge 1}b_ju_1^j$ with $b_j = r_j$ for odd $j$ and $b_j = r_j + r_{j/2}^2$ for even $j$. Each $b_j$ is not $0$. So $\nu(\zeta) = 1$, and $\nu(\zeta - \zeta_n) = n$, where $\zeta_n = \sum_{j < n}b_ju_1^j$.
3. $t_1 = t_2^2 + t_2 + \zeta$. Put $d_n = t_2^2 + t_2 + \zeta_n \in K_0(t_2)$. Then $\nu(t_1 - d_n) = n$. So $(d_n)$ is a pCs in $K_0(t_2)$ with the limit $t_1$ and the breadth $\infty$, and $t_1$ is dense over $K_0(t_2)$.
4. The pair $(t_2, t_1)$ is good, so $F$ lies in cell 3. M($F$) holds by Proposition 3.58.13 and by Corollary 3.59.11.

Status: a result of this project, with the cited input of Propositions 3.58.12 and 3.58.13 and Corollary 3.59.11. The numbers are a direct computation.

This statement is not in Lean.

*Proof.* (1) Lemma 9.9.1, part 3, with $S = \{\vartheta\}$ and $e_n = n$: here $k_S = \overline{\mathbb{F}}_2$, and the coefficients $r_n$ of $z_0$ are algebraically independent over it. The first term of $z_0$ is $r_1u_1$. The truncations of $z_0$ lie in $k[u_1]$. Example 9.9.4 uses only $\nu(z) > 0$ and the transcendence of $z$ over $K_0(\vartheta)$, and $\nu(g(t_2)) = \nu(z_0) = 1$.

(2) In characteristic 2, $z_0^2 = \sum_nr_n^2u_1^{2n}$. So the coefficient of $u_1^j$ in $\zeta$ is $r_j$ for odd $j$ and $r_j + r_{j/2}^2$ for even $j$. The element $r_j$ is transcendental over $\mathbb{F}_2(r_{j/2})$, so $b_j \ne 0$. The first terms are $\zeta = r_1u_1 + (r_2 + r_1^2)u_1^2 + r_3u_1^3 + (r_4 + r_2^2)u_1^4 + \cdots$. The tail $\zeta - \zeta_n$ starts with $b_nu_1^n$.

(3) In characteristic 2, $t_2 + z_0 = \vartheta$. So $t_1 = (t_2 + z_0)^2 + (t_2 + z_0) = t_2^2 + t_2 + \zeta$, and $t_1 - d_n = \zeta - \zeta_n$. The values $n$ are strictly increasing and not bounded. So $(d_n)$ is a pCs with the limit $t_1$, and $t_1$ lies in the closure of $K_0(t_2)$. The element $t_1$ is transcendental over $K_0(t_2)$ (Proposition 3.58.13, part 2).

(4) M($K_0(t_2)$) holds by Proposition 3.58.12, part 5. Proposition 3.45.10 for the dense step from $K_0(t_2)$ to $F = K_0(t_2, t_1)$ gives M($F$). In the language of Corollary 3.59.11 this is the pair $(y_1, y_2) = (t_2, t_1)$, with $y_2$ in the closure of $k(x, y_1)$. $\square$

**Example 9.9.8 (Proposition 3.59.20 in numbers).** Let $k = k_0$, take the data of Test 2, put $y = u_1^3\vartheta = u_1w$, and let $z = \sum_{i \ge 1}\varepsilon_iy^i$ with $\varepsilon_i \in \{0, 1\}$, $\varepsilon_1 = 1$, and $z$ transcendental over $K_0(\vartheta)$, as in Proposition 3.59.20. The values below do not depend on the choice of the $\varepsilon_i$.

1. $y = \sum_nu_1\tau_n$ has the support $\{1 + s_n\}$, and $\nu(y) = 3 - \sqrt2 \approx 1.5858$. Also $\nu(y^2) = 6 - 2\sqrt2 \approx 3.1716 > 2$, and $\nu(z) = 3 - \sqrt2$.
2. $\nu(z - u_1c_N) = 1 + s_{N+1}$, which is about $1.8284$, $1.9289$, $1.9706$, $1.9878$ for $N = 1, 2, 3, 4$. Also $\nu(z - c) < 2$ for each $c \in K_0$. So $\operatorname{dist}(z, K_0) = 2$, and $z$ is not in the closure of $K_0$. The element $z$ lies in the closure of $K_0(\vartheta)$.
3. Put $\Phi_n(Y) = \sum_{i \le n}\varepsilon_i(u_1^3Y)^i \in K_0[Y]$. On the ball $B = \{Y : \nu(Y - \vartheta) \ge \nu(z)\}$ the $i$-th term of $\Phi_n$ moves values by at least $3i - (i - 1)\sqrt2 = 3 + (i - 1)(3 - \sqrt2)$, that is by $3$, $4.5858$, $6.1716$ for $i = 1, 2, 3$. So Lemma 3.59.12 applies with $\kappa = 3$. The errors satisfy $\nu(z - \Phi_n(\vartheta)) \ge (n + 1)(3 - \sqrt2)$, which is $3.1716$, $4.7574$, $6.3431$ for $n = 1, 2, 3$.
4. The first step of the iteration in the proof of Lemma 3.59.12 is $y_1 = t_2 - \Phi_n(t_2)$. For $n \ge 2$ we have $\nu(y_1 - \vartheta) = 6 - \sqrt2 \approx 4.5858$. So one step moves the value from $\nu(t_2 - \vartheta) = 3 - \sqrt2$ up by exactly $\kappa = 3$.
5. $\vartheta$, $z$ and $t_1$ lie in the closure of $K_0(t_2)$. The pair $(t_2, t_1)$ is good, so $F$ lies in cell 3, and M($F$) holds by Proposition 3.59.20.

Status: a result of this project, with the cited input of Proposition 3.59.20 and Lemma 3.59.12. The numbers are a direct computation, checked twice by hand.

This statement is not in Lean.

*Proof.* (1) $y = u_1w = \sum_nu_1\tau_n$, and the first term is $u_1\tau_1 = u_1^3u_2^{-1}$, with the value $3 - \sqrt2$. The terms of $z$ with $i \ge 2$ have values at least $2(3 - \sqrt2) = 6 - 2\sqrt2 > 2$, so $\nu(z) = \nu(y)$.

(2) $z - u_1c_N = u_1(w - c_N) + \sum_{i \ge 2}\varepsilon_iy^i$. The first part has the value $1 + s_{N+1} < 2$, and the second part has a value larger than $2$. The second check: $1 + s_{N+1} = 2 - \lambda^{N+1}$, as in Example 9.9.6. For $c \in K_0$, $\nu(y - c) = 1 + \nu(w - c/u_1) < 2$ by Example 9.9.3, part 2. The partial sums $\sum_{i \le n}\varepsilon_iy^i$ lie in $K_0(\vartheta)$ and tend to $z$.

(3) Let $Y, Y' \in B$. Then $\nu(Y) = \nu(Y') = \nu(\vartheta) = -\sqrt2$, because $\nu(Y - \vartheta) \ge 3 - \sqrt2 > 0 > -\sqrt2$. Now
$$(u_1^3Y)^i - (u_1^3Y')^i = u_1^{3i}(Y - Y')\sum_{a + b = i - 1}Y^aY'^b,$$
and the sum has a value at least $-(i - 1)\sqrt2$. So the value is at least $\nu(Y - Y') + 3i - (i - 1)\sqrt2$, and $3i - (i - 1)\sqrt2 = 3 + (i - 1)(3 - \sqrt2) \ge 3$. Next, $z - \Phi_n(\vartheta) = \sum_{i > n}\varepsilon_iy^i$, because $u_1^3\vartheta = y$. Its value is at least $(n + 1)\nu(y)$.

(4) We have $y_1 - \vartheta = (z - \Phi_n(\vartheta)) - (\Phi_n(t_2) - \Phi_n(\vartheta))$. The term $i = 1$ of $\Phi_n(t_2) - \Phi_n(\vartheta)$ is $u_1^3(t_2 - \vartheta) = u_1^3z$, with the value $3 + 3 - \sqrt2 = 6 - \sqrt2$. The term $i = 2$ is $\varepsilon_2u_1^6(t_2^2 - \vartheta^2) = \varepsilon_2u_1^6z^2$ in characteristic 2, with the value $6 + 6 - 2\sqrt2 = 12 - 2\sqrt2 \approx 9.1716$ or $\infty$. By the bound in (3), a term with $i \ge 3$ has a value at least $3i + 3 - i\sqrt2 \ge 12 - 3\sqrt2 \approx 7.7574$. The error $z - \Phi_n(\vartheta)$ has a value at least $3(3 - \sqrt2) \approx 4.7574$ for $n \ge 2$. All these values are larger than $6 - \sqrt2 \approx 4.5858$. So $\nu(y_1 - \vartheta) = 6 - \sqrt2$, and $6 - \sqrt2 = (3 - \sqrt2) + 3$.

(5) Proposition 3.59.20, parts 4 and 5. In short: Lemma 3.59.12 puts $\vartheta$ and $z$ into the closure of $K_0[t_2]$, so $\zeta = z^2 + z$ and $t_1 = t_2^2 + t_2 + \zeta$ lie in the closure of $K_0(t_2)$. $\square$

**Example 9.9.9 (Proposition 3.59.22 made explicit).** Take the data of Test 2, and put $\zeta = z^2 + z$.

1. For each $n \ge 1$, $z = \sum_{j < n}\zeta^{2^j} + z^{2^n}$. So $\nu(z - \sum_{j < n}\zeta^{2^j}) = 2^n\nu(z)$, and $z$ lies in the closure of $\mathbb{F}_2(\zeta) \subseteq K_0(\zeta)$.
2. (The case of the transcendental type.) Let $k = k_*$ and $z = z_0$ as in Example 9.9.7. Then $t_2$ is a limit of the pCs $(c'_N)$, with $\nu(t_2 - c'_N) = \gamma_N$, and this pCs is of transcendental type over $K_0(\zeta)$. The same holds for $\vartheta$ over $K_0(z_0)$, which is the hypothesis of the second case of Proposition 3.59.22. The pair $(\zeta, t_2)$ is good, and M($F$) holds by Corollary 3.59.11.
3. (The case of the closure.) Let $k = k_0$ and let $z$ be as in Example 9.9.8. Let $\Psi \in \mathbb{F}_2[[Y]]$ be the inverse of $\Phi = \sum_i\varepsilon_iY^i$ for the composition. Then
$$\Psi \equiv Y + \varepsilon_2Y^2 + \varepsilon_3Y^3 + (\varepsilon_4 + \varepsilon_2 + \varepsilon_2\varepsilon_3)Y^4 \pmod{Y^5},$$
$y = \Psi(z)$, and $\nu(y - \Psi_n(z)) \ge (n + 1)(3 - \sqrt2)$ for the truncation $\Psi_n$ of $\Psi$ in degrees at most $n$. So $\vartheta = u_1^{-3}y$ lies in the closure of $K_0(z)$, which is the hypothesis of the first case of Proposition 3.59.22. Then $t_2$ is dense over $K_0(\zeta)$, the pair $(\zeta, t_2)$ is good, and M($F$) holds.

Status: a result of this project, with the cited input of Propositions 3.58.12, 3.59.20 and 3.59.22, Theorem 3.58.7 and Corollary 3.59.11. The numbers are a direct computation. The series $\Psi$ was computed twice by hand.

This statement is not in Lean.

*Proof.* (1) $\zeta = z^2 + z$ gives $z = \zeta + z^2$. Square it in characteristic 2: $z^2 = \zeta^2 + z^4$. By induction, $z = \sum_{j < n}\zeta^{2^j} + z^{2^n}$. The value of $z^{2^n}$ is $2^n\nu(z)$, which tends to $\infty$ because $\nu(z) > 0$. For $z = z_0$ these values are $2, 4, 8, \dots$, and for the $z$ of Example 9.9.8 they are $2^n(3 - \sqrt2)$, that is $3.1716$, $6.3431$, $12.6863$ for $n = 1, 2, 3$. This part gives Step 2 of the proof of Proposition 3.59.22 without Krasner's lemma: $z$ lies in the closure of $K_0(\zeta)$.

(2) Since $\nu(z_0) = 1 > 0 > \gamma_N$, $\nu(t_2 - c'_N) = \nu(\vartheta - c'_N) = \gamma_N$. The field $F = K_0(\zeta, t_2)$ has the transcendence degree 2 over $K_0$ (Proposition 3.58.13, part 2), so $t_2$ is transcendental over $K_0(\zeta)$. The element $\zeta$ lies in $u_1k[[u_1]]$, so $K_0$ is dense in $K_0(\zeta)$. Let $G \in K_0(\zeta)[X]$ be nonzero. Multiply $G$ by a nonzero element of $K_0[\zeta]$, so that $G = \sum_{j \le e}a_jX^j$ with $a_j \in K_0[\zeta]$. Then $G(t_2) \ne 0$. Choose $a'_j \in K_0$ with $\nu(a_j - a'_j) > \nu(G(t_2)) + j\sqrt2$, and put $G' = \sum_ja'_jX^j$. We have $\nu(t_2) = \nu(c'_N) = -\sqrt2$ for each $N$. So for $Y = t_2$ and for $Y = c'_N$,
$$\nu((G - G')(Y)) \ge \min_j\big(\nu(a_j - a'_j) - j\sqrt2\big) > \nu(G(t_2)).$$
So $\nu(G'(t_2)) = \nu(G(t_2))$, and $G' \ne 0$. The pCs $(c'_N)$ is of transcendental type over $K_0$ (Proposition 3.58.12, part 1), so $\nu(G'(c'_N)) = \nu(G'(t_2))$ for large $N$ (Lemma 3.58.3, part 3). Then $\nu(G(c'_N)) = \nu(G(t_2))$ for large $N$. So $(c'_N)$ is of transcendental type over $K_0(\zeta)$. The same argument with $K_0(z_0)$, $\vartheta$ and $\nu(\vartheta) = -\sqrt2$ in place of $K_0(\zeta)$, $t_2$ and $\nu(t_2)$ gives the hypothesis of Proposition 3.59.22. M($K_0(\zeta)$) holds by Theorem 3.47.2, part 3 (Step 1 of the proof of Proposition 3.59.22). Theorem 3.58.7 for $K_0(\zeta) \subseteq F$ and $t = t_2$ gives M($F$). This is Corollary 3.59.11 with $(y_1, y_2) = (\zeta, t_2)$, as in Proposition 9.4.15.

(3) Write $\Psi = Y + a_2Y^2 + a_3Y^3 + a_4Y^4 + \cdots$. In characteristic 2 with $\varepsilon_i \in \mathbb{F}_2$, $\Phi^2 = \sum_i\varepsilon_iY^{2i} \equiv Y^2 + \varepsilon_2Y^4$, $\Phi^3 = \Phi^2\Phi \equiv Y^3 + \varepsilon_2Y^4$ and $\Phi^4 \equiv Y^4$, modulo $Y^5$. So
$$\Psi(\Phi) \equiv Y + (\varepsilon_2 + a_2)Y^2 + (\varepsilon_3 + a_3)Y^3 + (\varepsilon_4 + a_2\varepsilon_2 + a_3\varepsilon_2 + a_4)Y^4 \pmod{Y^5}.$$
This equals $Y$ if and only if $a_2 = \varepsilon_2$, $a_3 = \varepsilon_3$ and $a_4 = \varepsilon_4 + \varepsilon_2 + \varepsilon_2\varepsilon_3$, since $\varepsilon_2^2 = \varepsilon_2$. The second check: for $\Phi = Y + Y^2$ the formula gives $\Psi \equiv Y + Y^2 + Y^4$, and indeed $(Y + Y^2) + (Y + Y^2)^2 + (Y + Y^2)^4 \equiv Y + Y^2 + Y^2 + Y^4 + Y^4 = Y$ modulo $Y^5$. Evaluation at an element of positive value is a ring homomorphism from $\mathbb{F}_2[[Y]]$ to the complete field $\mathbb{M}$ that is compatible with composition. Since $z = \Phi(y)$ with $\nu(y) > 0$, we get $\Psi(z) = (\Psi \circ \Phi)(y) = y$. The difference $y - \Psi_n(z) = \sum_{i > n}a_iz^i$ has a value at least $(n + 1)\nu(z) = (n + 1)(3 - \sqrt2)$. The elements $\Psi_n(z)$ lie in $\mathbb{F}_2[z]$. So $y$ and $\vartheta = u_1^{-3}y$ lie in the closure of $K_0(z)$. By part 1, $z$ and $\vartheta$ lie in the closure of $K_0(\zeta)$, so $t_2 = \vartheta + z$ does too. M($K_0(\zeta)$) holds as in (2), and Proposition 3.45.10 for the dense step gives M($F$). This is the first case of the proof of Proposition 3.59.22. $\square$

Remark. Part 2 shows one pCs with two types. The pCs $(c'_N)$ is of algebraic type over $E = K_0(t_1)$, where the value $\nu(g(c'_N)) = 2\gamma_N$ is not eventually constant. Over $K_0(\zeta)$ the same pCs is of transcendental type. The base field decides the type (Exercise 8). Part 3 gives a second proof of M($F$) for the field of Example 9.9.8, through the order $(\zeta, t_2)$ in place of $(t_2, t_1)$.

### The field $F_*$

Section 9.8 introduces the field $F_*$. We write $y_*$ and $\xi$ for the two series in its definition, so that the letters $y$ and $z$ of Example 9.9.8 stay free. The series $\xi$ is the series of Example 9.9.6.

**Example 9.9.10 (the field $F_*$).** Let $k = k_*$, and put
$$y_* = \sum_{n \ge 1}\sigma_n\tau_n, \qquad \xi = \sum_{n \ge 1}r_nu_1\tau_n, \qquad \vartheta' = \vartheta + y_*, \qquad t_1 = \vartheta'^2 + \vartheta', \qquad t_2 = \vartheta' + \xi,$$
$$E = K_0(t_1), \qquad F_* = E(t_2), \qquad g = X^2 + X + t_1.$$

1. The supports are $\operatorname{supp}y_* = \{s_n\} \subset (0, 1)$, $\operatorname{supp}\xi = \{1 + s_n\} \subset [3 - \sqrt2, 2)$ and $\operatorname{supp}\vartheta = \{s_n - 2\} \subset [-\sqrt2, -1)$. The values are $\nu(y_*) = 2 - \sqrt2 \approx 0.5858$, $\nu(\xi) = 3 - \sqrt2 \approx 1.5858$, $\nu(\vartheta') = \nu(t_2) = -\sqrt2$ and $\nu(t_1) = -2\sqrt2 \approx -2.8284$.
2. $\nu(\vartheta' - c) = \nu(\vartheta - c) < -1$ for each $c \in K_0$, and $\nu(\vartheta' - c'_N) = \nu(t_2 - c'_N) = \gamma_N$, with the values of Example 9.9.4.
3. These are data of Target T5 with $m = 2$, $\lambda_1 = -2$ and $\lambda_2 = -1$. Setting S holds with $t = t_2$, the pCs $(c'_N)$, $d = 2$, $\delta = -1$, $\eta = \vartheta'$ and $z = \xi$. Also $\nu(g(t_2)) = \nu(\xi^2 + \xi) = 3 - \sqrt2$, $g$ is separable, and (K) holds. So $F_*$ is in neither cell 1 nor cell 2.
4. $\nu(\xi - a) < 2$ for each $a \in K_0(\vartheta')^a$, and $\nu(\vartheta' - a) < 1$ for each $a \in K_0(\xi)^a$. So $\xi \notin \operatorname{cl}(\vartheta')$ and $\vartheta' \notin \operatorname{cl}(\xi)$.
5. $\tau(F_*) = 2$, and $\vartheta' \notin \operatorname{cl}(t_2)$.
6. M($F_*$) holds, and $\nu$ has local uniformization on $F_*$.
7. $F_*$ lies in cell 3: $(t_2, t_1)$ is a good pair of transcendental type (Corollary 9.18.2).

Status: a result of this project; the proof in this section has not had an outside reading. It has the cited input of Propositions 3.58.9 and 3.58.12, Theorems 3.58.7 and 3.59.14, Theorem 9.8.4, Theorem 9.4.6 and Corollary 9.4.9. Part 7 is Corollary 9.18.2, which rests on Theorem 9.18.1. The numbers are a direct computation, checked twice by hand.

This statement is not in Lean.

*Proof.* (1) The coefficient of $y_*$ at $s_n$ is $\sigma_n$, and the coefficient of $\xi$ at $1 + s_n$ is $r_n$. The support of $\vartheta = u_1^{-2}w$ is $\{s_n - 2\}$, and $s_1 - 2 = -\sqrt2$. All supports lie in $\Gamma_0$, so all elements lie in $H$. The supports of $\vartheta$ and $y_*$ are disjoint, because one lies below $-1$ and the other above $0$. So $\nu(\vartheta') = \nu(\vartheta) = -\sqrt2$, and the coefficients of $\vartheta'$ are $1$ on $\{s_n - 2\}$ and $\sigma_n$ on $\{s_n\}$. Since $\nu(\xi) > 0 > \nu(\vartheta')$, $\nu(t_2) = -\sqrt2$. Since $\nu(\vartheta') < 0$, $\nu(t_1) = 2\nu(\vartheta') = -2\sqrt2$.

(2) Let $c \in K_0$. By Example 9.9.3, part 2, $\nu(w - u_1^2c) < 1$, so $\nu(\vartheta - c) < -1 < 0 < \nu(y_*)$. So $\nu(\vartheta' - c) = \nu(\vartheta - c)$. For $c = c'_N$ this is $\gamma_N$ (Example 9.9.4, part 2), and $\nu(\xi) > 0 > \gamma_N$ gives the same value for $t_2$.

(3) The element $\vartheta'$ is transcendental over $K_0$ by Lemma 9.9.1, part 3, with $S = \emptyset$, $e_n = s_n$ and the coefficients $\sigma_n$. The element $\xi$ is transcendental over $K_0(\vartheta')$ by part 4 below. The proof of Proposition 3.58.12 uses only these properties of $\vartheta$ and $z$: $\vartheta \in H$ is transcendental over $K_0$, $\nu(\vartheta - c'_N) = s_{N+1} - 2$, the pCs $(c'_N)$ is cofinal in $\nu(\vartheta - K_0)$ and of transcendental type over $K_0$, $\sup\nu(\vartheta - K_0) = -1$, $z \in H$, $\nu(z) > 0$, and $z$ is transcendental over $K_0(\vartheta)$. By part 2, the pair $(\vartheta', \xi)$ has all of them. So Proposition 3.58.12 and Example 3.59.18 hold for $\vartheta'$ and $\xi$ in place of $\vartheta$ and $z$, and the proof of Example 9.9.4 gives the values of $\lambda_1$, $\lambda_2$, $d$ and $\delta$. In detail, $t_1 - d'_N = (\vartheta' - c'_N)^2 + (\vartheta' - c'_N)$ with $d'_N = c_N'^2 + c'_N$, so $\nu(t_1 - d'_N) = 2\gamma_N \to -2$. Next $g(t_2) = (\vartheta' + \xi)^2 + (\vartheta' + \xi) + \vartheta'^2 + \vartheta' = \xi^2 + \xi$, with the value $\nu(\xi)$. The roots of $g$ are $\vartheta'$ and $\vartheta' + 1$, so $g$ is separable, and (K) reads $\nu(\xi) > 0$.

(4) Lemma 9.9.1, part 3, twice. First take $S = \{\vartheta'\}$. Then $k_S$ is the algebraic closure of $\mathbb{F}_2(\sigma_n : n \ge 1)$. The coefficients $r_n$ of $\xi$ at $1 + s_n \to 2$ are algebraically independent over $k_S$. So $\nu(\xi - a) < 2$ for $a \in K_0(\vartheta')^a$. Next take $S = \{\xi\}$. Then $k_S$ is the algebraic closure of $\mathbb{F}_2(r_n : n \ge 1)$. The coefficients $\sigma_n$ of $\vartheta'$ at $s_n \to 1$ are algebraically independent over $k_S$. So $\nu(\vartheta' - a) < 1$ for $a \in K_0(\xi)^a$.

(5) The element $\vartheta'$ is a root of $g \in F_*[X]$, and $\xi = t_2 - \vartheta'$. Assume that $F_* \subseteq \operatorname{cl}(u)$ for some $u \in \mathbb{M}$. The field $\operatorname{cl}(u)$ is algebraically closed, so $\vartheta' \in \operatorname{cl}(u)$ and $\xi \in \operatorname{cl}(u)$. By part 4 and Theorem 9.8.4 this is impossible. So $\tau(F_*) = 2$. If $\vartheta' \in \operatorname{cl}(t_2)$, then $\xi = t_2 - \vartheta' \in \operatorname{cl}(t_2)$ too, and the exchange theorem gives the same contradiction.

(6) We follow the chain of five steps.

- Step 1. By Theorem 3.59.14, part 1, $\vartheta' \in F_*^h$.
- Step 2. M($K_0(\vartheta')$) holds. Indeed, $\vartheta'$ is a limit of $(c'_N)$, which is of transcendental type over $K_0$, and M($K_0$) holds (proof of Proposition 3.58.9, part 4). Theorem 3.58.7 applies.
- Step 3. M($K_0(\vartheta', \xi)$) holds. Indeed, $(\xi_N)$ with $\xi_N = \sum_{n \le N}r_nu_1\tau_n \in K_0$ is a pCs with the limit $\xi$, the distances $1 + s_{N+1}$ and the breadth $2$ (Example 9.9.6, part 3). By part 4 and Lemma 9.9.2 with $L = K_0(\vartheta')$, it is of transcendental type over $K_0(\vartheta')$. Theorem 3.58.7 applies.
- Step 4. $K_0(\vartheta', \xi) = K_0(t_2, \vartheta')$, because $t_2 = \vartheta' + \xi$. It contains $t_1 = \vartheta'^2 + \vartheta'$, so it contains $F_*$.
- Step 5. Theorem 9.4.6 (Theorem P of the research notes) with $B = K_0(t_2) \subseteq F_*$ and $\eta = \vartheta'$. Its hypotheses hold: $\eta \in F_*^h$ by Step 1, $F_* \subseteq B(\eta) \subseteq h(B(\eta))$ by Step 4, M($B(\eta)$) by Step 3, and $\operatorname{dist}(\eta, B^{ac}) < \infty$ by part 5. Indeed, if this distance were infinite, then $\vartheta'$ would lie in $\operatorname{cl}(t_2)$. Theorem 9.4.6 gives M($F_*$). This is case (B) of Theorem 9.5.22 and case 5 of Theorem 9.7.2.

Steps 1 to 5 are the proof of Corollary 9.4.9, written out for $F_*$. Indeed, $g = P(X) - t_1$ with $P = X^2 + X$ is the main case of Setting S, $g$ is separable, (K) holds by part 3, and $z = \xi$ is of transcendental type over $k(x, \vartheta')$ by Step 3. So Corollary 9.4.9 with $B = K_0(t_2)$ gives M($F_*$) in one step, and so does Proposition 9.5.8, part 3, with $r = t_2$. The proofs of Propositions 9.5.6 and 9.5.7 apply with $\vartheta'$ and $\xi$ in the place of $\vartheta$ and $z$, because both distances in part 4 are finite. So $F_*$ is in case (E) of Theorem 9.5.22 too. Lemma 3.45.6 gives local uniformization.

(7) Cell 4 asks that no good pair generates $F_*$. A good pair $(u, v)$ with $v$ dense over $k(x, u)$ would give $F_* = k(x, u, v) \subseteq \operatorname{cl}(u)$, against $\tau(F_*) = 2$. So only good pairs with $v$ of transcendental type over $k(x, u)$ remain. Corollary 9.18.2 shows that $(t_2, t_1)$ is such a pair, so $F_*$ is not in cell 4, and it lies in cell 3. $\square$

Why the known criteria do not reach $F_*$. We go through the list of Section 9.7.

- Cell 1 and cell 2 fail by part 3: $\lambda_1 = -2 < \infty$, and the type of $t_2$ over $E$ is algebraic.
- Proposition 3.58.13 needs $z$ in the closure of $K_0$. Here $\nu(\xi - c) < 2$ for each $c \in K_0$, by part 4.
- Proposition 3.59.20 and Lemma 3.59.12 need $z$ in the closure of $K_0(\eta)$: condition (i) of the lemma asks $\nu(z - \Phi_n(\eta)) \to \infty$ with $\Phi_n \in K_0[Y]$. Here $\xi \notin \operatorname{cl}(\vartheta')$ by part 4. The conclusion of the lemma would also put $\vartheta'$ into $\operatorname{cl}(t_2)$, against part 5.
- Proposition 3.59.22 in its first case needs $\vartheta'$ in the closure of $K_0(\xi)$, which fails by part 4. Its second case needs the transcendental type of $\vartheta'$ over $K_0(\xi)$. We do not know whether this holds.
- Condition H1 (Theorem 3.59.13) with $E_0 = K_0$ and $b = t_1$ in the form of the closure needs $t_1$ in the closure of $K_0(t_2)$. By Proposition 3.59.10, parts 1 and 4, this is equivalent to $\xi$ in the closure of $K_0(t_2)$, and then $\vartheta' = t_2 - \xi$ would lie in $\operatorname{cl}(t_2)$, against part 5. H1 in the form of the type needs $\zeta_* = \xi^2 + \xi$ of transcendental type over $K_0(t_2)$. This holds by Corollary 9.18.2, since $\zeta_* = t_1 - (t_2^2 + t_2)$.
- Target T4 (Theorem 3.57.5 and Corollary 3.57.6, case 6 of Theorem 9.7.2) needs $F_* \subseteq \overline{K_0(V)}$ for some $V$, and then $F_* \subseteq \operatorname{cl}(V)$, against $\tau(F_*) = 2$.
- Condition H2 (Theorem 3.59.14) gives M($F'$) for $F' = F_*(\vartheta') = K_0(\vartheta', \xi)$, by Steps 2 and 3 above. In general the step from $F'$ down to $F_*$ is Question 3.59.15. For $F_*$ Theorem 9.4.6 closes this gap, because the distance in Step 5 is finite.

So among the results of Chapter 3, none proves M($F_*$). The descent of Section 9.4 proves it (Theorem 9.4.6 and Corollary 9.4.9), and so do Propositions 9.5.6 to 9.5.8 in the form above. If $\vartheta'$ has the transcendental type over $K_0(\xi)$, or $\zeta_*$ has it over $K_0(t_2)$, then $F_*$ has a good pair of transcendental type and lies in cell 3. Section 9.18 proves the second condition (Corollary 9.18.2), so $F_*$ lies in cell 3. The first condition is still open.

### The test bed of Cossart and Piltant

**Example 9.9.11 (a threefold of rational rank one).** Let $p = 3$, let $k$ be the algebraic closure of $\mathbb{F}_3(a_n, b_n : n \ge 2)$ with algebraically independent $a_n, b_n$, and let $H = k((x))$ with $\nu(x) = 1$. Put $K_0 = k(x)$,
$$t_1 = x + \sum_{n \ge 2}a_nx^n, \qquad t_2 = x + \sum_{n \ge 2}b_nx^n, \qquad E = K_0(t_1), \qquad F = E(t_2).$$
This is Example 9.1.9 over a larger field of constants, with explicit choices.

1. $t_1$ is transcendental over $K_0$, $t_2$ is transcendental over $E$, and these are data of Target T5 with $m = 1$.
2. Let $T_n$ and $T'_n$ be the truncations of $t_1$ and $t_2$ in degrees less than $n$. Then $\nu(t_1 - T_n) = \nu(t_2 - T'_n) = n$ for $n \ge 2$. So $\lambda_1 = \lambda_2 = \infty$.
3. For $f = X^3 - X - t_1$ (Example 9.2.6), $f(t_2) = x - (a_2 + b_2)x^2 + \cdots$, so $\nu(f(t_2)) = 1$, and $\nu(f(T'_n)) = 1$ for each $n \ge 3$.
4. $F$ lies in cell 1 and in cell 2. Setting S cannot occur (Proposition 3.59.24), and T5-R is empty for $F$, because $\lambda_2 = \infty$. M($F$) and local uniformization hold by Theorem 9.2.4, and local uniformization also by [KK09, Theorem 1.5].

Status: a result of this project; the proof in this section has not had an outside reading. It has the cited input of Theorem 9.2.4, Proposition 3.59.24 and [KK09, Theorem 1.5]. The numbers are a direct computation.

This statement is not in Lean.

*Proof.* (1) Lemma 9.9.1 and its proof hold with $\mathbb{M}$ replaced by $k((x^{\mathbb{Q}}))$, $K_0$ by $k(x)$ and $\mathbb{F}_2$ by $\mathbb{F}_3$, because $k'((x^{\mathbb{Q}}))$ is algebraically closed for each algebraically closed $k' \subseteq k$ [Kap42]. With $S = \emptyset$ and the coefficients $a_n$, $t_1$ is transcendental over $K_0$. With $S = \{t_1\}$, $k_S$ is the algebraic closure of $\mathbb{F}_3(a_n)$, and the coefficients $b_n$ show that $t_2$ is transcendental over $E$. The rest is Example 9.1.9.

(2) The first term of $t_1 - T_n$ is $a_nx^n$, and $a_n \ne 0$. The same holds for $t_2$ with $b_n$. The truncations lie in $k[x] \subseteq K_0 \subseteq E$.

(3) In characteristic 3, $t_2^3 = x^3 + \sum_nb_n^3x^{3n}$. So $f(t_2) = t_2^3 - t_2 - t_1 = -2x - (a_2 + b_2)x^2 + (1 - a_3 - b_3)x^3 + \cdots$, and $-2 = 1$ in $k$. The coefficient $a_2 + b_2$ is not $0$. For $n \ge 3$, $\nu(t_2 - T'_n) = n \ge 2$, so Example 9.2.6, part 2, gives $\nu(f(T'_n)) = 1$. Directly: $f(T'_n) - f(t_2) = -(T'_n - t_2) + (T'_n - t_2)^3$ has a value at least $n > 1$.

(4) Cell 1 is $\lambda_1 = \infty$. By Proposition 9.2.3 the infinite distance $\lambda_2$ gives the transcendental type of $t_2$ over $E$, so $F$ lies in cell 2. The value group $\mathbb{Z}$ of $E$ is discrete, so Proposition 3.59.24 excludes Setting S. The rest is Theorem 9.2.4 and Remark 9.2.5. $\square$

The test bed of issue #416 also has fields with a value group of rational rank one that is not discrete, such as $\mathbb{Z}[1/3]$. These are not data of Target T5, because there the value group is $\mathbb{Z}\nu(x_1)$ (Remark 9.2.5). They have M by Theorem 3.48.7, with the input of [CP19] and [CJS20]. So the test bed of Cossart and Piltant gives no field with $\lambda_2 < \infty$, and T5-R has content only for $m \ge 2$.

### Summary

| Example | Cell | Closing result |
|---|---|---|
| 9.9.3, Test 1, $K_0(w)$ | first level, no cell | Theorem 3.58.7 (Proposition 3.58.9, part 4) |
| 9.9.4, Test 2, any $z$ | Setting S; the cell depends on $z$ | Question 3.59.23 for $z$ outside the closure of $K_0(\vartheta)$ |
| 9.9.5, $t_1 = z_0$, $t_2 = w$ | cells 1 and 2 | Proposition 9.2.1 (also Theorem 9.3.3) |
| 9.9.6, $t_1 = w$, $t_2 = \xi$ | cell 2, not cell 1 | Theorem 9.3.3 |
| 9.9.7, Test 2 with $z = z_0$ | cell 3, pair $(t_2, t_1)$ with $t_1$ dense | Proposition 3.58.13 (Corollary 3.59.11) |
| 9.9.8, Test 2 with $z = \sum\varepsilon_iy^i$ | cell 3, pair $(t_2, t_1)$ with $t_1$ dense | Proposition 3.59.20 (Theorem 3.59.13) |
| 9.9.9, part 2 | cell 3, pair $(\zeta, t_2)$ of transcendental type | Proposition 3.59.22, second case (Corollary 3.59.11) |
| 9.9.9, part 3 | cell 3, pair $(\zeta, t_2)$ with $t_2$ dense | Proposition 3.59.22, first case |
| 9.9.10, $F_*$ | Setting S, $\tau = 2$; cell 3, pair $(t_2, t_1)$ of transcendental type, Corollary 3.59.11 | Theorem 9.4.6 and Corollary 9.4.9 (cases (B) and (E) of Theorem 9.5.22) |
| 9.9.11, Cossart and Piltant | cells 1 and 2; $\lambda_2 = \infty$, T5-R empty | Theorem 9.2.4 ([KK09, Theorem 1.5]) |

No example of this section lies in cell 4 by a proof. Section 9.79 gives a field of the data of Target T5 in cell 4: the field $F_{ex}$ of Section 9.71 (Corollary 9.79.3).

### Exercises

1. In Test 1 let $g_1 = f + \tau_1\tau_3$. Show that $g_1(c_1) = \tau_1\tau_2 + \tau_1\tau_3$, $g_1(c_2) = \tau_2^2 + \tau_1\tau_3$, $g_1(c_3) = \tau_2^2 + \tau_3^2$ and $\nu(g_1(c_N)) = s_1 + s_4 = 11\sqrt2 - 14 \approx 1.5563$ for $N \ge 4$. Show that the least index of Lemma 3.58.6 for $\{g_1\}$ is $\rho_0 = 4$. Hint: the values for $N = 1, 2, 3$ are $1.4142$, $1.5147$, $1.6569$; compare Example 3.58.11. The sign of $\beta_1 + \gamma_N - \nu(g_1(w)) = s_{N+1} - s_4$ is $-, -, 0, +$ for $N = 1, 2, 3, 4$.
2. In Test 2 compute $c'_3 - c'_2$, its exponent in $u$ and its value. Then check the rows $N = 5$ and $N = 6$ of the table of Example 9.9.4 by exact arithmetic in $\mathbb{Z} + \mathbb{Z}\sqrt2$. Hint: $c'_3 - c'_2 = u_1^{-2}\tau_3 = u^{(6, -5)}$, with the value $6 - 5\sqrt2 = \gamma_2$. For $N = 5$ use $\lambda^6 = 99 - 70\sqrt2$, and for $N = 6$ use $\lambda^7 = 169\sqrt2 - 239$.
3. In Example 9.9.6 show directly that $\nu(\xi - c) < 2$ for each $c \in K_0(w)$, with no use of algebraic closures. Hint: write $c = P(w)/Q(w)$ with $P, Q \in K_0[X]$. The coefficients of $P$ and $Q$ involve finitely many constants, so they lie in $k'(u_1, u_2)$ for the algebraic closure $k'$ of a finitely generated field over $\mathbb{F}_2$. So the series of $c$ has its coefficients in $k'$, and some $r_n$ is not in $k'$.
4. Let $\Phi = Y + Y^3 + Y^4$ over $\mathbb{F}_2$. Compute the inverse $\Psi$ of $\Phi$ modulo $Y^5$, and check $\Psi(\Phi) \equiv Y$ by hand. Hint: $\varepsilon_2 = 0$ and $\varepsilon_3 = \varepsilon_4 = 1$, so $\Psi \equiv Y + Y^3 + Y^4$. In the check, $\Phi^3 \equiv Y^3$ and $\Phi^4 \equiv Y^4$ modulo $Y^5$.
5. Let $\nu(z) > 0$ and $\zeta = z^2 + z$ in characteristic 2. Show that $z = \sum_{j \ge 0}\zeta^{2^j}$ in $\mathbb{M}$. For $z = z_0$ of Example 9.9.7 compute $\nu(z_0 - \zeta - \zeta^2)$. Hint: Example 9.9.9, part 1, with $n = 2$ gives $z_0^4$, with the value $4$.
6. In Example 9.9.10 compute the first two terms of $\vartheta'$, of $t_2$ and of $g(t_2)$, with their values. Show that the supports of $\vartheta$, $y_*$ and $\xi$ are pairwise disjoint. Hint: $\vartheta' = u_2^{-1} + u^{(-4, 2)} + \cdots + \sigma_1u^{(2, -1)} + \cdots$, and the values of the first two terms are $-\sqrt2$ and $-4 + 2\sqrt2$. The leading term of $g(t_2) = \xi^2 + \xi$ is $r_1u_1^3u_2^{-1}$, with the value $3 - \sqrt2$. The three supports lie in $[-\sqrt2, -1)$, $(0, 1)$ and $[3 - \sqrt2, 2)$.
7. Let $L$ be a valued field whose value group is a discrete subgroup of $\mathbb{R}$. Show that a strictly increasing and bounded family $(\gamma_\rho)$ of values, over an index set with no largest element, does not exist. Deduce that Setting S does not occur over $L$, and that the field of Example 9.9.11 has no step of algebraic type. Hint: a bounded set of a discrete subgroup of $\mathbb{R}$ is finite; compare Proposition 3.59.24 and Lemma 9.2.2.
8. In Test 2 with $z = z_0$, show that the pCs $(c'_N)$ is of algebraic type over $K_0(t_1)$ and of transcendental type over $K_0(\zeta)$. Which polynomial shows the first claim? Hint: for the first claim use $g = X^2 + X + t_1$ and the values $2\gamma_N$ of Example 9.9.4. For the second claim follow the proof of Example 9.9.9, part 2, and explain where the density of $K_0$ in $K_0(\zeta)$ enters. Why does the same argument fail over $K_0(t_1)$?
9. In Example 9.9.8 take $\varepsilon_2 = 1$ and $n = 1$. Show that $\nu(y_1 - \vartheta) = 6 - 2\sqrt2$, so that the first step gains less than $\kappa = 3$ when $n$ is too small. Hint: here $z - \Phi_1(\vartheta) = \sum_{i \ge 2}\varepsilon_iy^i$ has the value $2(3 - \sqrt2) = 6 - 2\sqrt2 < 6 - \sqrt2$.

### What this section does not prove

- It does not prove T5-R in cell 4, and it gives no field that lies in cell 4. Example 9.9.10 gives a field in Setting S with $\tau = 2$, for which M holds. It lies in cell 3 by Corollary 9.18.2.
- It does not answer Question 3.59.23. Its fields with $z$ outside the closure of $K_0(\vartheta)$ use the larger field of constants $k_*$ and the element $\vartheta'$ in place of $\vartheta$. Over $k_0 = \overline{\mathbb{F}}_2$, Lemma 9.9.1 says nothing.
- It does not prove T5-HR for any of its fields with $\lambda_2 < \infty$.
- It does not prove local uniformization in characteristic $p$ in dimension 4 or more.

### Status

- Lemma 9.9.1 is a result of this project, with the cited input [Kap42] for part 1. Lemma 9.9.2 is a classical argument of Kaplansky.
- Examples 9.9.3 to 9.9.11 are results of this project. Their numbers are a direct computation, checked twice by hand. They rest on the results of Sections 3.58, 3.59, 9.2 and 9.3 that each status line names. Example 9.9.10 also rests on Theorem 9.8.4, on Theorem 9.4.6 and Corollary 9.4.9, and on Propositions 9.5.6 to 9.5.8.
- Example 9.9.6 is new. The explicit choices $z_0$, $\xi$ and the constants $a_n, b_n$ are new. The other examples write known results of Sections 3.58, 3.59, 9.1 and 9.2 again with all values computed.
- We found no error in the computations of Sections 3.58 and 3.59 that this section uses. Example 9.9.9, part 1, gives a second proof of Step 2 of the proof of Proposition 3.59.22 that does not use Krasner's lemma.
- In Lean (tamnd/singularity-lean#1198): Lemma 9.9.1, parts 1 and 2, with the exponents in $\mathbb{R}$ in place of $G$. The Lean line of the lemma gives the details. The other statements of this section are not in Lean.
- No outside expert has read this section.

### Notes and references

The examples of this section are explicit forms of the tests in Sections 3.58 and 3.59. The tests choose a transcendental element by a count, and then only bounds on its values are known. The larger field of constants $k_*$ replaces the count by a choice of coefficients, so that each value is exact. This device is old in the theory of Hahn series. The algebraic closure of the field of Hahn series over a smaller field of constants is again a field of Hahn series, and an element whose coefficients are transcendental over that field stays far from it. The direction of Kaplansky's criterion in Lemma 9.9.2 is the first step of the theory of immediate extensions [Kap42].

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: the algebraic closure of fields of Hahn series in Lemma 9.9.1 and the criterion of Lemma 9.9.2.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: through Proposition 3.58.9 and Theorem 3.47.2.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Used: Theorem 1.5 (the complete case), in Example 9.9.11.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: Hahn series, henselian fields and completions.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535. Used: through Theorem 3.48.7, after Example 9.9.11.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Desingularization: invariants and strategy, Lecture Notes in Math. 2270, Springer, 2020. Used: through Theorem 3.48.7, after Example 9.9.11.
