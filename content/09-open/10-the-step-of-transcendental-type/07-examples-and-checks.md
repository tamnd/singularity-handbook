---
title: Examples and checks
nodes: []
sources: [Kap42, KK09, Kuh10, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Examples and checks

This section checks each step of the proof of Theorem 10.1.1 on explicit examples in characteristic $2$, with all the numbers. Test 1 (Proposition 10.7.1) is a step of transcendental type over a monomial base of rank one. It computes the index $\rho_0$ of the Taylor bound, the state $(R_E, D_E)$, the ring $R'$ and the unit of Step 3. Example 10.7.3 does the same for three polynomials at once, and it shows how the construction fails below $\rho_0$. Test 2 (Proposition 10.7.4) is a step of algebraic type over a base with M. It shows the line where the proof stops (Remark 10.7.5). Proposition 10.7.6 shows that the field of Test 2 can still have M, through the other order of the tower. Corollary 10.7.7 gives M and local uniformization for towers of steps of transcendental type.

### The data of Test 1

Let $p = 2$, let $k = \overline{\mathbb{F}}_2$, and let $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2 \subset \mathbb{R}$. Let $H = k((u^{\Gamma_0}))$ be the field of Hahn series $\sum_\gamma a_\gamma u^\gamma$ with $a_\gamma \in k$ and a well ordered support in $\Gamma_0$. Its valuation $\nu$ is the least exponent of the support. The value group of $H$ is $\Gamma_0$, its residue field is $k$, and $H$ is henselian [Kuh-book].

For $a = (a_1, a_2) \in \mathbb{Z}^2$ write $u^a = u_1^{a_1}u_2^{a_2}$ with $u_1 = u^1$ and $u_2 = u^{\sqrt2}$. So $u^a = u^{a_1 + a_2\sqrt2}$ and $\nu(u^a) = a_1 + a_2\sqrt2$. Distinct vectors $a$ give distinct values, because $\sqrt2$ is irrational. So a nonzero polynomial in $u_1, u_2$ has a unique term of least value, and its value is finite. Hence $u_1$ and $u_2$ are algebraically independent over $k$, and $K_0 = k(u_1, u_2) \subseteq H$ carries the monomial valuation with the values $\nu(u_1) = 1$ and $\nu(u_2) = \sqrt2$. Each field between $K_0$ and $H$ is immediate over $K_0$, because $K_0$ and $H$ have the same value group $\Gamma_0$ and the same residue field $k$.

Let $\lambda = \sqrt2 - 1 \approx 0.4142$, so $0 < \lambda < 1$ and $\lambda^2 = 1 - 2\lambda$. Write $\lambda^n = A_n + B_n\sqrt2$ with $v_n = (A_n, B_n) \in \mathbb{Z}^2$. The relation $\lambda^{n+2} = \lambda^n - 2\lambda^{n+1}$ gives $v_{n+2} = v_n - 2v_{n+1}$, and
$$v_1 = (-1, 1),\ v_2 = (3, -2),\ v_3 = (-7, 5),\ v_4 = (17, -12),\ v_5 = (-41, 29),\ v_6 = (99, -70),\ v_7 = (-239, 169).$$
Put $\tau_n = u_1u^{-v_n} = u^{(1 - A_n, -B_n)}$ and $s_n = 1 - \lambda^n$. Then $\nu(\tau_n) = 1 - (A_n + B_n\sqrt2) = s_n$. The sequence $(s_n)$ is strictly increasing with the limit $1$.

| $n$ | $\tau_n$ | $s_n$ | numerical |
|---|---|---|---|
| 1 | $u_1^{2}u_2^{-1}$ | $2 - \sqrt2$ | 0.5858 |
| 2 | $u_1^{-2}u_2^{2}$ | $2\sqrt2 - 2$ | 0.8284 |
| 3 | $u_1^{8}u_2^{-5}$ | $8 - 5\sqrt2$ | 0.9289 |
| 4 | $u_1^{-16}u_2^{12}$ | $12\sqrt2 - 16$ | 0.9706 |
| 5 | $u_1^{42}u_2^{-29}$ | $42 - 29\sqrt2$ | 0.9878 |
| 6 | $u_1^{-98}u_2^{70}$ | $70\sqrt2 - 98$ | 0.9949 |

Let $w = \sum_{n \ge 1}\tau_n \in H$. Its support is $\{s_n : n \ge 1\}$, which is well ordered, and all its coefficients are $1$. Let $c_N = \sum_{n \le N}\tau_n \in k[u_1^{\pm1}, u_2^{\pm1}] \subseteq K_0$, and let
$$f = X^2 + \tau_1X + \tau_1\tau_2 \in K_0[X].$$
In characteristic $2$ the Hasse derivatives of $f$ are $f^{[1]} = 2X + \tau_1 = \tau_1$ and $f^{[2]} = 1$ (Lemma 10.3.2).

### Test 1

**Proposition 10.7.1 (Test 1).** In this situation:

1. $\nu(w - c) < 1$ for every $c \in K_0$, and $\nu(w - c_N) = s_{N+1}$. So $(c_N)_{N \ge 1}$ is a pCs in $K_0$ with the limit $w$ and the distances $\gamma_N = s_{N+1}$. The family $(\gamma_N)$ is cofinal in $\nu(w - K_0)$, and $w$ does not lie in the closure of $K_0$ in $H$.
2. The pCs $(c_N)$ is of transcendental type over $K_0$, and also over the henselization $K_0^h \subseteq H$.
3. $w$ is transcendental over $K_0$, and $K_0(w)|K_0$ is immediate.
4. The field $K_0(w)$, with $y = w$, is in Setting RF (Definition 3.46.1) with $m = 2$, in case (b) at level $0$. M($K_0$) holds, and M($K_0(w)$) follows from Theorem 10.1.1 with $E = K_0$ and $t = w$. It also follows from Theorem 3.47.2, part 3.
5. $\nu(f(c_1)) = \sqrt2$, $\nu(f(c_2)) = 4\sqrt2 - 4 \approx 1.6569$, and $\nu(f(c_N)) = 10 - 6\sqrt2 \approx 1.5147 = \nu(f(w))$ for $N \ge 3$. With $\beta_0 = 10 - 6\sqrt2$, $\beta_1 = s_1$ and $\beta_2 = 0$, the inequality $\beta_1 + \gamma_N > \beta_0$ holds if and only if $N \ge 3$, with equality at $N = 2$, and $\beta_2 + 2\gamma_N > \beta_0$ holds for all $N \ge 1$. So $\rho_0 = 3$ is the least index that works in Lemma 10.4.1 for $Z = \{f\}$.
6. Take $\rho = 3$, $\sigma = 4$, $c = c_4$, $\mu = \tau_4 = c_4 - c_3$ and $t' = (w - c_4)/\tau_4$. Then $\nu(t') = s_5 - s_4 = 58 - 41\sqrt2 \approx 0.01724$. Put $x_1 = u^{v_4} = u_1^{17}u_2^{-12}$ and $x_2 = u^{v_5} = u_1^{-41}u_2^{29}$. Then $u_1 = x_1^{29}x_2^{12}$ and $u_2 = x_1^{41}x_2^{17}$. The pair $R_E = k[x_1, x_2]_{(x_1, x_2)}$, $D_E = \{x_1, x_2\}$ is a state of $K_0$ later than $(k[u_1, u_2]_{(u_1, u_2)}, \{u_1, u_2\})$. The set $\Sigma_E$ of Step 1 consists of monomials of this state, and it is totally ordered by divisibility. In $R' = k[x_1, x_2, t']_{(x_1, x_2, t')}$,
$$f(w) = x_1^{44}x_2^{18}\Big(1 + x_1x_2(1 + t') + x_1^4x_2^2 + x_1^{10}x_2^4 + x_1^{12}x_2^6(1 + t'^2)\Big),$$
and the bracket is a unit of $R'$.

This is Proposition 3.58.9, parts 1 to 6.

Status: a result of this project, with cited input: Volume 5, Corollary 4.5.6, which rests on [Kap42] and [Kuh10, Theorem 1.1], for part 2, Theorem 3.46.15 and Theorem 3.47.2 for part 4. The numbers of parts 5 and 6 are a direct computation, given in the proof. The proofs are new, and they are not yet in a journal.

This statement is not yet in Lean.

*Proof.* (1) Let $c \in K_0^\times$, and write $c = P/Q$ with Laurent polynomials $P, Q$ in $u_1, u_2$. Let $\kappa u^a$ be the term of $Q$ of least value. Then $Q = \kappa u^a(1 - q)$, where $\kappa \in k^\times$ and $q$ is a Laurent polynomial whose monomials have positive values $\delta_1, \dots, \delta_r$. In $H$ we have $c = \kappa^{-1}u^{-a}P\sum_{j \ge 0}q^j$. So the support of $c$ lies in the sum of a finite set and the set of the sums $\sum_jn_j\delta_j$ with $n_j \in \mathbb{N}$. Below any bound $B$ there are only finitely many such sums, because $\sum_jn_j \le B/\min_j\delta_j$. So the support of $c$ meets the interval $(-\infty, 1)$ in a finite set. The support of $w$ is the infinite set $\{s_n\} \subset (0, 1)$, with all coefficients $1$. So some $s_n$ is not in the support of $c$. Then the coefficient of $u^{s_n}$ in $w - c$ is $1$, and $\nu(w - c) \le s_n < 1$. For $c = 0$ we have $\nu(w) = s_1 < 1$.

Next, $w - c_N = \sum_{n > N}\tau_n$ has the value $s_{N+1}$, and for $M > N$ also $\nu(c_M - c_N) = \nu(\sum_{N < n \le M}\tau_n) = s_{N+1}$. So for $N < M < L$ we get $\nu(c_M - c_N) = s_{N+1} < s_{M+1} = \nu(c_L - c_M)$: $(c_N)$ is a pCs, with $\gamma_N = s_{N+1}$, and $w$ is a limit. Since $s_N \to 1$ and every element of $\nu(w - K_0)$ is smaller than $1$, the family $(\gamma_N)$ is cofinal in $\nu(w - K_0)$. An element of the closure of $K_0$ would have elements of $K_0$ at every distance, which is not the case.

(2) The field $H$ is henselian, so it contains the henselization $K_0^h$ of $K_0$ inside $H$ (Definition 10.9.1 and Proposition 10.9.2, part 1), and $K_0^h|K_0$ is immediate (Proposition 10.9.2, part 3). The field $K_0$ is dense in $K_0^h$ (Theorem 10.9.5). We show that $(c_N)$ has no limit in $K_0^h$. Let $b \in K_0^h$ be a limit. Then $\nu(w - b) \ge \min(\nu(w - c_N), \nu(c_N - b)) = s_{N+1}$ for all $N$, so $\nu(w - b) \ge 1$. By density take $c \in K_0$ with $\nu(b - c) \ge 1$. Then $\nu(w - c) \ge 1$, which contradicts part 1. The valuation of $K_0$ is the monomial valuation with the values $1$ and $\sqrt2$, which are linearly independent over $\mathbb{Q}$. This is the situation of Volume 5, Section 4.5, with $m = 2$. By Volume 5, Corollary 4.5.6, each pCs in $K_0^h$ with no limit in $K_0^h$ is of transcendental type. So $(c_N)$ is of transcendental type over $K_0^h$, and in particular over $K_0$.

(3) Lemma 10.3.7, part 3, and Lemma 10.3.8, part 3, with part 2. The extension is also immediate because $K_0(w) \subseteq H$.

(4) The field $k$ is algebraically closed of characteristic $2$, $w$ is transcendental over $K_0$ (part 3), the valuation has rank one, the residue field is $k$, and the values of $u_1, u_2$ are linearly independent over $\mathbb{Q}$. So $K_0(w)$ is in Setting RF. Its value group is $\Gamma_0$, which is free of rank $m = 2$. By Theorem 3.46.15, part 3, this is case (b). The set $S(1) = \nu(w - K_0)$ has no maximum by part 1, so the empty admissible sequence already gives (P) of Proposition 3.46.11, at level $0$. M($K_0$) holds by Theorem 3.47.2, part 3, applied to Setting RF with $m = 1$, the base $k(u_1)$ and $y = u_2$. This is case V there, because the value group $\mathbb{Z} + \mathbb{Z}\sqrt2$ has rational rank $2$. The field $K_0(w) \subseteq H$ is a valued function field over $k$ of rank one. By part 2, $w$ is a limit of a pCs in $K_0$ of transcendental type. So Theorem 10.1.1, with $F = K_0(w)$, $E = K_0$ and $t = w$, gives M($K_0(w)$). Theorem 3.47.2, part 3, for $y = w$ gives M($K_0(w)$) directly.

(5) In characteristic $2$, $c_N^2 = \sum_{n \le N}\tau_n^2$. So for $N \ge 3$
$$f(c_N) = \sum_{n \le N}\tau_n^2 + \sum_{n \le N}\tau_1\tau_n + \tau_1\tau_2 = \sum_{2 \le n \le N}\tau_n^2 + \sum_{3 \le n \le N}\tau_1\tau_n,$$
because $\tau_1^2$ and $\tau_1\tau_2$ each occur twice. The values are $\nu(\tau_n^2) = 2s_n = 2 - 2\lambda^n$ and $\nu(\tau_1\tau_n) = s_1 + s_n = 2 - \lambda - \lambda^n$. For $n \ge 2$ we have $2\lambda^n \le 2\lambda^2 = 6 - 4\sqrt2 \approx 0.343$, and $\lambda + \lambda^m > \lambda \approx 0.414$ for all $m$. So no value $2s_n$ with $n \ge 2$ equals a value $s_1 + s_m$. The values $2s_n$ are pairwise distinct, and so are the values $s_1 + s_m$. So the monomials in the sum are distinct, and they do not cancel. The least value is $\min(2s_2, s_1 + s_3) = s_1 + s_3 = 10 - 6\sqrt2$, because $2s_2 \approx 1.6569$ and $s_1 + s_3 \approx 1.5147$. It is taken only by $\tau_1\tau_3 = u^{(10, -6)}$. Also $f(c_1) = \tau_1^2 + \tau_1^2 + \tau_1\tau_2 = \tau_1\tau_2$, with the value $s_1 + s_2 = \sqrt2$, and $f(c_2) = \tau_2^2$, with the value $2s_2 = 4\sqrt2 - 4$. So $\beta_0 = 10 - 6\sqrt2$, and $\nu(f(w)) = \beta_0$ by Lemma 10.3.7, part 3. The values of $f^{[1]} = \tau_1$ and $f^{[2]} = 1$ are $\beta_1 = s_1$ and $\beta_2 = 0$. Now $\beta_1 + \gamma_N = s_1 + s_{N+1}$. It is larger than $s_1 + s_3$ if and only if $N \ge 3$, and equal to it for $N = 2$. Also $2\gamma_N = 2s_{N+1} \ge 2s_2 \approx 1.6569 > \beta_0$. The value $\nu(f(c_N))$ is constant from $N = 3$ on. So $\rho_2(f) = 3$, and the index $\rho_0 = 3$ works in Lemma 10.4.1. The index $2$ does not work, because for $\rho = 2$ the inequality of Lemma 10.4.1, part 3, fails for $i = 1$.

(6) A direct computation gives $\det(v_4, v_5) = 17 \cdot 29 - 12 \cdot 41 = 493 - 492 = 1$, $29v_4 + 12v_5 = (1, 0)$ and $41v_4 + 17v_5 = (0, 1)$. So $u_1 = x_1^{29}x_2^{12}$ and $u_2 = x_1^{41}x_2^{17}$. The two lattices of exponents agree, so $k[u_1^{\pm1}, u_2^{\pm1}] = k[x_1^{\pm1}, x_2^{\pm1}]$ and $k(x_1, x_2) = K_0$. The values of $x_1$ and $x_2$ are $\lambda^4 \approx 0.0294$ and $\lambda^5 \approx 0.0122$, which are positive. In particular $x_1$ and $x_2$ are algebraically independent over $k$, as are $u_1, u_2$. So $\nu \ge 0$ on $k[x_1, x_2]$ and $\nu > 0$ on the ideal $(x_1, x_2)$, and as in the proof of Lemma 10.5.4, part 5, $\nu$ dominates $R_E = k[x_1, x_2]_{(x_1, x_2)}$. This ring is regular of dimension $2$ with the regular system of parameters $x_1, x_2$ (Example 10.5.6), it is essentially of finite type over $k$, and its fraction field is $K_0$. So $(R_E, D_E)$ is a state of $K_0$. Since $u_1, u_2$ are monomials in $x$ with exponents in $\mathbb{N}^2$, we have $k[u_1, u_2] \subseteq k[x_1, x_2]$. An element of $k[u_1, u_2]$ outside $(u_1, u_2)$ has a nonzero constant term, so it is a unit of $R_E$. Thus $k[u_1, u_2]_{(u_1, u_2)} \subseteq R_E$, and $u_1, u_2$ are monomials of $(R_E, D_E)$. So the state is later than $(k[u_1, u_2]_{(u_1, u_2)}, \{u_1, u_2\})$.

To write $\tau_n = u^e$ in $x$, solve $e = pv_4 + qv_5$; then $\tau_n = x_1^px_2^q$. A direct computation gives
$$\tau_1 = x^{(17, 7)},\quad \tau_2 = x^{(24, 10)},\quad \tau_3 = x^{(27, 11)},\quad \tau_4 = x^{(28, 12)},\quad \tau_5 = x^{(29, 11)}.$$
For example $\tau_1 = u_1^2u_2^{-1} = x^{2(29, 12) - (41, 17)} = x^{(17, 7)}$. The Taylor formula at $c_4$ (Lemma 10.3.2), with $w - c_4 = \tau_4t'$, gives
$$f(w) = f(c_4) + \tau_1\tau_4\,t' + \tau_4^2\,t'^2, \qquad f(c_4) = \tau_1\tau_3 + \tau_1\tau_4 + \tau_2^2 + \tau_3^2 + \tau_4^2.$$
Here $\tau_1\tau_3 = x^{(44, 18)}$, and the other four terms of $f(c_4)$ are $x^{(44, 18)}$ times $x^{(1, 1)}$, $x^{(4, 2)}$, $x^{(10, 4)}$ and $x^{(12, 6)}$. So $f(c_4)$ is $x^{(44, 18)}$ times a unit of $R_E$. The set $\Sigma_E$ of Step 1 for $Z = \{f\}$ is $\{\mu, f^{[0]}(c_4), f^{[1]}(c_4)\mu, f^{[2]}(c_4)\mu^2\}$:
$$\Sigma_E = \{\tau_4,\ f(c_4),\ \tau_1\tau_4,\ \tau_4^2\} = \{x^{(28, 12)},\ x^{(44, 18)} \cdot \text{unit},\ x^{(45, 19)},\ x^{(56, 24)}\}.$$
The exponents increase in each coordinate, so $\Sigma_E$ is totally ordered by divisibility in $R_E$, and its elements are monomials of $(R_E, D_E)$. The displayed formula follows, since $\tau_1\tau_4 = x^{(44, 18)}x_1x_2$ and $\tau_4^2 = x^{(44, 18)}x_1^{12}x_2^6$. The bracket lies in $1 + (x_1, x_2, t')$, so it is a unit of $R'$. The value of $t'$ is $s_5 - s_4 = \lambda^4 - \lambda^5 = (17 - 12\sqrt2) - (-41 + 29\sqrt2) = 58 - 41\sqrt2$. $\square$

The element $t' = \sum_{n \ge 5}\tau_n/\tau_4$ is not a power series in $x_1, x_2$: its first term is $\tau_5/\tau_4 = x_1x_2^{-1}$. This does not matter. In $R'$ the element $t'$ is a new variable, and the proof uses only $\nu(t') > 0$.

The numbers check each step of the proof. Step 1: Lemma 10.4.1 gives $\rho_0 = 3$, and the state that M($K_0$) gives for the finite set $\Sigma_E$ can be taken to be the explicit state $(R_E, D_E)$. Step 2: $R'$ is the ring of Example 10.5.6. Step 3: $f(w)$ is $f(c_4) = x^{(44, 18)} \cdot \text{unit}$ times a unit of $R'$, so $\nu(f(w)) = \nu(x^{(44, 18)}) = 44\lambda^4 + 18\lambda^5$. A direct computation gives $44(17 - 12\sqrt2) + 18(-41 + 29\sqrt2) = 10 - 6\sqrt2$, in agreement with part 5.

**Remark 10.7.2 (comparison with Proposition 3.47.8).** Proposition 3.47.8, for the level $l = 0$, builds a ring $R = k[x, \tilde t]_{(x, \tilde t)}$ with $\tilde t = \psi''/N$. In Test 1 this is the ring $R_E[t']_{(\mathfrak{m}, t')}$ of Theorem 10.1.1 with $R_E = k[x]_{(x)}$, the center $c$ with $\psi'' = y - c$, and $\mu = N$. For the choice $\psi = y - c_3$ and $\psi'' = y - c_4$, with $y = w$, we get $N = \tau_4$ and $\tilde t = t'$. The weak inequality of Claim 1 there is Lemma 10.4.1, part 3, in the weak form. At the index $\rho = 2$ it is an equality for $j = 1$.

This is Proposition 3.58.9, part 7.

Status: a comparison of two constructions, under the proviso below. It is a result of this project.

This statement is not yet in Lean.

*Proof.* In the proof of Proposition 3.47.8 for $l = 0$ we have $R_0 = k[x, t_0]_{(x, t_0)}$ with $t_0 = \psi/u^{a_*}$, then $T = t_0/x^\delta = \psi/N$ and $R = R_0[T]_{\mathfrak{n}}$, with $\mathfrak{n} = (x, T - c')$ and $c'$ the residue of $T$. Since $t_0 = x^\delta T$, we get $k[x, t_0, T] = k[x, T]$, so $R = k[x, T]_{(x, T - c')}$. In the example $\psi'' - \psi = c_3 - c_4 = \tau_4$ in characteristic $2$. So $N = \tau_4$, the coefficient is $1$, and $a' = 0$. Then $T = (y - c_3)/\tau_4 = 1 + \sum_{n \ge 5}\tau_n/\tau_4$, so $c' = 1$, and $T - c' = (y - c_4)/\tau_4 = t'$. So $R = k[x, t']_{(x, t')}$. The $\psi''$-expansion of $f$ has the coefficients $f^{[j]}(c_4)$, and $\nu(\psi) = s_4 = \gamma_3 = \nu(\mu)$. So the inequality of Claim 1 there is the weak form of Lemma 10.4.1, part 3. For $\psi = y - c_2$ and $\psi'' = y - c_3$, that is, at the index $\rho = 2$, the case $j = 1$ reads $s_1 + s_3 \ge s_1 + s_3$, an equality. $\square$

Proviso. Proposition 3.47.8 chooses $\nu(\psi)$ larger than the numbers $\alpha_f$ of Proposition 3.46.16, which are not explicit. It chooses the basis $x_j = u^{\beta_j}$ by Lemma 3.47.4 for its own set of vectors. We cannot check that $\alpha_f < s_4$, or that $(v_4, v_5)$ is a basis that Lemma 3.47.4 can return. So the remark says only this: the two constructions have the same form, and they agree for the choice $\psi = y - c_3$, $\psi'' = y - c_4$ when that choice is allowed. Lemma 10.3.7 gives the explicit index $\rho_0 = 3$ where Proposition 3.47.8 has the numbers $\alpha_f$.

Remark 3.58.10 shows that Theorem 10.1.1 with the base $K_0$ reaches exactly the fields of Setting RF in case (b) at level $0$.

### Three polynomials

**Example 10.7.3 (three polynomials at once).** Keep the data of Test 1, and let $Z = \{f, g, h\}$ with
$$f = X^2 + \tau_1X + \tau_1\tau_2, \qquad g = X^2 + \tau_1X + \tau_1\tau_2 + \tau_1\tau_3, \qquad h = X + \tau_1 + \tau_2.$$
A direct computation gives the following.

1. The values at $w$ are $\nu(f(w)) = 10 - 6\sqrt2 \approx 1.5147$, $\nu(g(w)) = s_1 + s_4 = 11\sqrt2 - 14 \approx 1.5563$ and $\nu(h(w)) = s_3 \approx 0.9289$.
2. Along the pCs, $g(c_N) = f(c_N) + \tau_1\tau_3$. So $g(c_1) = \tau_1\tau_2 + \tau_1\tau_3$, $g(c_2) = \tau_2^2 + \tau_1\tau_3$, $g(c_3) = \tau_2^2 + \tau_3^2$, and $g(c_N) = \sum_{2 \le n \le N}\tau_n^2 + \sum_{4 \le n \le N}\tau_1\tau_n$ for $N \ge 4$. The values are $1.4142$, $1.5147$, $1.6569$ for $N = 1, 2, 3$, and $s_1 + s_4 \approx 1.5563$ for $N \ge 4$. Next, $h(c_1) = \tau_2$, $h(c_2) = 0$, and $h(c_N) = \sum_{3 \le n \le N}\tau_n$, with the value $s_3$, for $N \ge 3$.
3. For $g$ we have $\beta_1 = s_1$ and $\beta_1 + \gamma_N - \beta_0 = s_{N+1} - s_4$. Its sign is $-, -, 0, +$ for $N = 1, 2, 3, 4$, and $+$ after. Also $2\gamma_N \ge 2s_2 > s_1 + s_4$. For $h$ we have $h^{[1]} = 1$, $\beta_1 = 0$, and $\beta_1 + \gamma_N - \beta_0 = s_{N+1} - s_3$, with the signs $-, 0, +$ for $N = 1, 2, 3$. So the least indices that work in Lemma 10.4.1 are $\rho_0(f) = 3$, $\rho_0(g) = 4$ and $\rho_0(h) = 3$, and $\rho_0 = 4$ for $Z$.
4. Take $\rho = 4$, $\sigma = 5$, $c = c_5$, $\mu = \tau_5$ and $t' = (w - c_5)/\tau_5$, with $\nu(t') = s_6 - s_5 = \lambda^5 - \lambda^6 \approx 0.00714$. Put $x_1 = u^{v_5}$ and $x_2 = u^{v_6}$. Then $\det(v_5, v_6) = (-41)(-70) - 29 \cdot 99 = -1$, $70v_5 + 29v_6 = (1, 0)$ and $99v_5 + 41v_6 = (0, 1)$. So $u_1 = x_1^{70}x_2^{29}$ and $u_2 = x_1^{99}x_2^{41}$. The values of $x_1, x_2$ are $\lambda^5 \approx 0.01219$ and $\lambda^6 \approx 0.00505$. As in Proposition 10.7.1, part 6, $R_E = k[x_1, x_2]_{(x_1, x_2)}$ with $D_E = \{x_1, x_2\}$ is a state of $K_0$ later than $(k[u_1, u_2]_{(u_1, u_2)}, \{u_1, u_2\})$. In the exponents of $x$, the elements $\tau_1, \dots, \tau_7$ are $(41, 17)$, $(58, 24)$, $(65, 27)$, $(68, 28)$, $(69, 29)$, $(70, 28)$, $(69, 31)$.
5. The set $\Sigma_E$ consists of $h(c_5) = \tau_3 + \tau_4 + \tau_5$, $\mu = \tau_5 = h^{[1]}(c_5)\mu$, $f(c_5)$, $g(c_5)$, $\tau_1\mu = f^{[1]}(c_5)\mu = g^{[1]}(c_5)\mu$ and $\mu^2$. The exponents in $x$ of their terms of least value are $(65, 27)$, $(69, 29)$, $(106, 44)$, $(109, 45)$, $(110, 46)$, $(138, 58)$. Each element is this monomial times a unit of $R_E$, and the exponents increase in each coordinate. So $\Sigma_E$ is totally ordered by divisibility.
6. In $R' = k[x_1, x_2, t']_{(x_1, x_2, t')}$:
$$f(w) = x_1^{106}x_2^{44}\big(1 + x_1^3x_2 + x_1^4x_2^2(1 + t') + x_1^{10}x_2^4 + x_1^{24}x_2^{10} + x_1^{30}x_2^{12} + x_1^{32}x_2^{14}(1 + t'^2)\big),$$
$$g(w) = x_1^{109}x_2^{45}\big(1 + x_1x_2(1 + t') + x_1^7x_2^3 + x_1^{21}x_2^9 + x_1^{27}x_2^{11} + x_1^{29}x_2^{13}(1 + t'^2)\big),$$
$$h(w) = x_1^{65}x_2^{27}\big(1 + x_1^3x_2 + x_1^4x_2^2(1 + t')\big).$$
Each bracket is a unit of $R'$.
7. Below $\rho_0$ the construction fails, as Lemma 10.4.1 predicts. For $g$ at $\rho = 2$ (center $c_3$, $\mu = \tau_3$) we get $\nu(g(c_3)) \approx 1.6569 \ne \nu(g(w)) \approx 1.5563$, and the coefficient $g^{[1]}(c_3)\mu = \tau_1\tau_3$ of $t'$ has the value $1.5147 < \nu(g(c_3))$. So Step 3 fails. For $h$ at $\rho = 1$ the center $c_2$ is a root of $h$. At $\rho = 3$ (center $c_4$, $\mu = \tau_4$) the inequality for $g$ is an equality, $\nu(\tau_1\tau_4) = s_1 + s_4 = \nu(g(c_4))$, and Step 3 still works with the weak inequality.

This is Example 3.58.11.

Status: computed by hand, and checked again for this chapter. Each number is a direct computation, given below.

The computation. The values in part 1 come from part 2 and Lemma 10.3.7, part 3. In part 2 the expressions follow as in the proof of Proposition 10.7.1, part 5. For $N \ge 4$ the least value of $g(c_N)$ is $\min(2s_2, s_1 + s_4)$, and $s_1 + s_4 = (2 - \sqrt2) + (12\sqrt2 - 16) = 11\sqrt2 - 14 \approx 1.5563 < 1.6569 \approx 2s_2$. The exponents in part 4 solve $e = pv_5 + qv_6$ for the exponent $e = (1 - A_n, -B_n)$ of $\tau_n$. For example $\tau_1 = u_1^2u_2^{-1} = x^{2(70, 29) - (99, 41)} = x^{(41, 17)}$. In characteristic $2$,
$$f(c_5) = \tau_1\tau_3 + \tau_1\tau_4 + \tau_1\tau_5 + \tau_2^2 + \tau_3^2 + \tau_4^2 + \tau_5^2, \qquad g(c_5) = f(c_5) + \tau_1\tau_3.$$
In $x$ the terms of $f(c_5)$ have the exponents $(106, 44)$, $(109, 45)$, $(110, 46)$, $(116, 48)$, $(130, 54)$, $(136, 56)$, $(138, 58)$. Their differences to $(106, 44)$ are $(0, 0)$, $(3, 1)$, $(4, 2)$, $(10, 4)$, $(24, 10)$, $(30, 12)$, $(32, 14)$. The sum $g(c_5)$ has the six terms of $f(c_5)$ other than $\tau_1\tau_3$, with the least exponent $(109, 45)$ and the differences $(0, 0)$, $(1, 1)$, $(7, 3)$, $(21, 9)$, $(27, 11)$, $(29, 13)$. The sum $h(c_5)$ has the exponents $(65, 27)$, $(68, 28)$, $(69, 29)$. The Taylor formula at $c_5$ gives
$$f(w) = f(c_5) + \tau_1\tau_5t' + \tau_5^2t'^2, \quad g(w) = g(c_5) + \tau_1\tau_5t' + \tau_5^2t'^2, \quad h(w) = h(c_5) + \tau_5t',$$
where $\tau_1\tau_5 = x^{(110, 46)}$ and $\tau_5^2 = x^{(138, 58)}$. This gives the three formulas of part 6. In part 7, $\nu(g(c_3)) = 2s_2 = 4\sqrt2 - 4$, $\nu(\tau_1\tau_3) = 10 - 6\sqrt2$, and $g(c_4) = \tau_2^2 + \tau_3^2 + \tau_4^2 + \tau_1\tau_4$ has the value $s_1 + s_4$.

Part 7 shows the two kinds of failure below $\rho_0$. For $g$ at $\rho = 2$, the constant term does not have the least value, and $\nu(g(c_3)) \ne \nu(g(w))$: Step 3 fails. For $h$ at $\rho = 1$, the constant term is $0$, and $h(w) = \tau_2t'$ with $t' = (w - c_2)/\tau_2$: this is a monomial of $(R', D')$ if $\tau_2$ is one, but it is not $h(c)$ times a unit. At $\rho = 3$ the strict inequality fails for $g$, but the weak inequality holds, and the proof still works (Remark 10.4.4, part 2).

### Test 2: a step of algebraic type over a base with M

Keep $p = 2$, $k$, $H$, $K_0$, $\tau_n$, $s_n$, $w$ and $c_N$ of Test 1. Put
$$\vartheta = u_1^{-2}w, \qquad t_1 = \vartheta^2 + \vartheta, \qquad E = K_0(t_1), \qquad g = X^2 + X + t_1 \in E[X].$$
The field $K_0(\vartheta) = K_0(w)$ is countable, because $k$ is countable. So the algebraic closure of $K_0(\vartheta)$ in $H$ is countable. The field $H$ contains $k((u_1))$, which is uncountable. Choose $z \in H$ transcendental over $K_0(\vartheta)$, and multiply it by a power of $u_1$ so that $\nu(z) > 0$. Put
$$t_2 = \vartheta + z, \qquad c'_N = u_1^{-2}c_N \in K_0 \subseteq E.$$

**Proposition 10.7.4 (Test 2).** In this situation:

1. $\vartheta$ is a limit of the pCs $(c'_N)$ in $K_0$, with $\nu(\vartheta - c'_N) = s_{N+1} - 2$, and this pCs is of transcendental type over $K_0$. The element $t_1$ is a limit of the pCs $(c_N'^2 + c'_N)$ in $K_0$ of transcendental type. M($E$) holds.
2. $t_2$ is transcendental over $E$, $E(t_2)|E$ is immediate, and $t_2$ is a limit of the pCs $(c'_N)$ in $E$, with $\nu(t_2 - c'_N) = s_{N+1} - 2 \in [s_2 - 2, -1) \approx [-1.1716, -1)$.
3. $\nu(\vartheta - c) < -1$ for every $c \in E$, $\vartheta \notin E^h$, and $\nu(\vartheta - b) < -1$ for every $b \in E^h \subseteq H$. The extension $E^h(\vartheta)|E^h$ is immediate of degree $2$, with defect $2$.
4. For every $c \in E$: $\nu(g(c)) = 2\nu(t_2 - c) < -2 < 0 < \nu(z) = \nu(g(t_2))$. Along $(c'_N)$ the values $\nu(g(c'_N)) = 2s_{N+1} - 4$ are $-2.3431$, $-2.1421$, $-2.0589$, $-2.0244$ for $N = 1, 2, 3, 4$, strictly increasing. So $(c'_N)$ is of algebraic type over $E$, the approximation type of $t_2$ over $E$ is algebraic, and no pCs in $E$ of transcendental type has the limit $t_2$. The hypothesis of Theorem 10.1.1 fails, although $E(t_2)|E$ is immediate, $t_2$ is transcendental and M($E$) holds.
5. Over $K_0$ the same $t_2$ is a limit of the pCs $(c'_N)$ in $K_0$ of transcendental type. So M($K_0(t_2)$) holds.

This is Proposition 3.58.12.

Status: a result of this project, with cited input: Proposition 3.23.20 over $K_0$ for part 3, and Proposition 10.7.1 with its cited input. The passage from $E$ to $E^h$ in part 3 uses Section 10.9. The numbers of part 4 are a direct computation. The proofs are new, and they are not yet in a journal.

This statement is not yet in Lean.

*Proof.* (1) $\nu(\vartheta - c'_N) = -2 + \nu(w - c_N) = s_{N+1} - 2$, and $\nu(c'_M - c'_N) = s_{N+1} - 2$ for $M > N$. So $(c'_N)$ is a pCs with the limit $\vartheta$. For $F \in K_0[X]$ put $\tilde F(X) = F(u_1^{-2}X) \in K_0[X]$. Then $F(c'_N) = \tilde F(c_N)$, and its value is eventually constant by Proposition 10.7.1, part 2. So $(c'_N)$ is of transcendental type over $K_0$. Put $\varphi = X^2 + X$ and $d_N = \varphi(c'_N)$. In characteristic $2$, $\varphi(a) - \varphi(b) = (a - b)^2 + (a - b)$. So $t_1 - d_N = (\vartheta - c'_N)^2 + (\vartheta - c'_N)$, and $d_M - d_N = (c'_M - c'_N)^2 + (c'_M - c'_N)$ for $M > N$. Both have the value $2(s_{N+1} - 2)$, because $s_{N+1} - 2 < 0$. So $(d_N)$ is a pCs with the limit $t_1$. For $F \in K_0[X]$ we have $F(d_N) = (F \circ \varphi)(c'_N)$ with $F \circ \varphi \in K_0[X]$, so its value is eventually constant. M($K_0$) holds (Proposition 10.7.1, part 4). Theorem 10.1.1 for $K_0 \subseteq K_0(t_1) \subseteq H$ gives M($E$). A second proof: $E$ is in Setting RF with $y = t_1$, and Theorem 3.47.2, part 3, applies.

(2) $\vartheta$ is transcendental over $K_0$ by Proposition 10.7.1, part 3. So $t_1$ is transcendental over $K_0$, and $E(\vartheta) = K_0(\vartheta)$, because $t_1 \in K_0(\vartheta)$. If $t_2$ were algebraic over $E$, then $z = t_2 - \vartheta$ would be algebraic over $E(\vartheta) = K_0(\vartheta)$. So $t_2$ is transcendental over $E$. The field $E(t_2)$ lies in $H$, so it is immediate over $K_0$ and over $E$. Since $\nu(z) > 0 > s_{N+1} - 2 = \nu(\vartheta - c'_N)$, we get $\nu(t_2 - c'_N) = s_{N+1} - 2$. These values increase from $s_2 - 2$ to the limit $-1$.

(3) Apply Proposition 3.23.20 with the base $K_0$, the element $\vartheta$ and $\varphi = X^2 - X = X^2 + X$. Its hypotheses hold: $K_0$ has rank one and characteristic $2$; $\vartheta$ lies in the immediate extension $H$; $\vartheta$ is transcendental over $K_0$; and $(c'_N)$ is a cofinal pCs in $K_0$ of transcendental type by part 1, since $\nu(\vartheta - K_0) = -2 + \nu(w - K_0)$ has the supremum $\delta = -1$ by Proposition 10.7.1, part 1. Since $\delta \le 0$, Proposition 3.23.20 gives $\nu(\vartheta - c) < -1$ for each $c \in K_0(\varphi(\vartheta)) = E$, and $\operatorname{dist}(\vartheta, E) = -1$. We use only this conclusion over $E$. Proposition 3.23.20 is stated over its base field, and we do not apply it over $E^h$. The passage from $E$ to $E^h$ uses Section 10.9. The field $H$ is henselian of rank one, and $E^h$ is the henselization of $E$ inside $H$ (Definition 10.9.1). It lies in $H$ (Proposition 10.9.2, part 1), and $E$ is dense in $E^h$ (Theorem 10.9.5). The set $\nu(\vartheta - E)$ is bounded above by $-1$. So Corollary 10.9.6, part 3, gives $\vartheta \notin E^h$ and $\nu(\vartheta - E^h) = \nu(\vartheta - E) \subseteq (-\infty, -1)$, with the same supremum. So $\operatorname{dist}(\vartheta, E^h) = -1$. The element $\vartheta$ is a root of $X^2 + X - t_1 \in E^h[X]$ and is not in $E^h$, so $[E^h(\vartheta) : E^h] = 2$. The field $E^h(\vartheta)$ lies in $H$, and $H|K_0$ is immediate, so $E^h(\vartheta)|E^h$ is immediate. The field $E^h$ is henselian (Proposition 10.9.2, part 3), so the defect of $E^h(\vartheta)|E^h$ is $2/(1 \cdot 1) = 2$ by Volume 3, Definition 3.2.1. So $E^h(\vartheta)|E^h$ is an Artin-Schreier defect extension. It is dependent in the sense of the definition before Proposition 3.23.20: the henselization of $E^h$ is $E^h$ (Proposition 10.9.2, part 5), and $\operatorname{dist}(\vartheta, E^h) = -1 < 0$. The distance does not depend on the Artin-Schreier generator: in characteristic $2$ the other generators are $\vartheta + b$ with $b \in E^h$, and $\nu(\vartheta + b - E^h) = \nu(\vartheta - E^h)$. A second route to $\vartheta \notin E^h$ is [KV, Corollary 10.8] for $K = K_0$, $x = \vartheta$ and $y = t_1$, with $h_{K_0}(\vartheta : X^2 + X) = 2$.

(4) Let $c \in E$. By part 3, $\nu(\vartheta - c) < -1 < 0 < \nu(z)$, so $\nu(t_2 - c) = \nu(\vartheta - c)$. In characteristic $2$, $g(c) = c^2 + c + \vartheta^2 + \vartheta = (c + \vartheta)^2 + (c + \vartheta)$, and its value is $2\nu(\vartheta - c)$, because $\nu(\vartheta - c) < 0$. Next, $g(t_2) = (\vartheta + z)^2 + (\vartheta + z) + \vartheta^2 + \vartheta = z^2 + z$, with the value $\nu(z)$, because $\nu(z) > 0$. The numbers: $2(s_{N+1} - 2) = -2 - 2\lambda^{N+1}$, which is $-2.3431$, $-2.1421$, $-2.0589$, $-2.0244$ for $N = 1, 2, 3, 4$. The set $\nu(t_2 - E) = \nu(\vartheta - E)$ has no largest element, by Lemma 10.3.9, because $E(t_2)|E$ is immediate. So on each ball of $\nu(t_2 - E)$ the value $\nu(g(c)) = 2\nu(t_2 - c)$ takes at least two values. The approximation type does not fix the value of $g$. By Lemma 10.3.8, part 1, no pCs in $E$ of transcendental type has the limit $t_2$. In particular $(c'_N)$ is of algebraic type over $E$.

(5) By part 2, $\nu(t_2 - c'_N) = s_{N+1} - 2$, so $t_2$ is a limit of $(c'_N)$, which is of transcendental type over $K_0$ by part 1. M($K_0$) holds, so Theorem 10.1.1 gives M($K_0(t_2)$). $\square$

**Remark 10.7.5 (the line where the proof stops).** Take any center $c \in E$, any $\mu \in E^\times$, and $t' = (t_2 - c)/\mu$ with $\nu(t') > 0$, as Step 2 needs. Let $\gamma = \nu(t_2 - c) < 0$. Then $\nu(\mu) = \gamma - \nu(t') < \gamma$. The Hasse derivatives of $g$ are $g^{[1]} = 2X + 1 = 1$ and $g^{[2]} = 1$. So
$$g(t_2) = g(c) + \mu\,t' + \mu^2\,t'^2, \qquad \nu(g(c)) = 2\gamma, \qquad \nu(\mu^2) = 2\nu(\mu).$$
Since $\nu(\mu) < \gamma < 0$, we have $2\nu(\mu) < \nu(\mu)$ and $2\nu(\mu) < 2\gamma$. So the coefficient $\mu^2$ of $t'^2$ has the least value. The conclusion of Lemma 10.4.1, part 3, fails for $g$ in both of its parts. First, $\nu(g(c)) = 2\gamma \ne \nu(z) = \nu(g(t_2))$ for every $c \in E$. Second, the coefficient of least value is the one of $t'^2$, not the constant term. The quotients $g(t_2)/g(c)$ and $g(t_2)/\mu^2$ have the values $\nu(z) - 2\gamma > 0$ and $\nu(z) - 2\nu(\mu) > 0$. A unit of a local ring dominated by $\nu$ has the value $0$ (Lemma 10.2.4, part 6). So in every state of $E(t_2)$, the element $g(t_2)$ is neither $g(c)$ times a unit nor $\mu^2$ times a unit. One can write $g(t_2) = \mu^2(t'^2 + \mu^{-1}t' + g(c)\mu^{-2})$, and the bracket has a positive value, but it lies in $R' = R_E[t']_{(\mathfrak{m}, t')}$ only if $\mu^{-1}$ and $g(c)\mu^{-2}$ lie in $R_E$. So Step 3 fails, and the line that fails is Lemma 10.3.7, part 3: here $\nu(g(t_2)) > \nu(g(c))$ for every center $c \in E$.

What the next case needs. This is not solved here. Linear polynomials have fixed values: for $X - b$ with $b \in E$, each $c$ with $\nu(t_2 - c) > \nu(t_2 - b)$ has $\nu(c - b) = \nu(t_2 - b)$, and such $c$ exist because $\nu(t_2 - E)$ has no largest element. So $g$ is a polynomial of least degree whose value is not fixed, and the degree of the approximation type is $2 = p$. Over a henselian base this degree is always a power of $p$ [KV, Proposition 6.5]. For a general $G \in E[X]$ one has the $g$-adic expansion $G = \sum_jG_jg^j$ with $\deg G_j < 2$, and [KV, Lemma 5.4] controls $\nu(G(c))$ along the approximation type. The next case needs three things. (i) A value for $\nu(G(t_2))$ in terms of the $G_j$ and of the new value $\nu(g(t_2))$, which is not a limit of the values $\nu(g(c))$. (ii) A new parameter of the form $g(t_2)$ divided by a monomial, with a positive value. It is a polynomial of degree $p$ in $t_2$ over $E$, so the relation between $t_2$ and the new parameter is the defect extension $E^h(\vartheta)|E^h$ of degree $2$ of Proposition 10.7.4, part 3. (iii) A statement of type M for the pair formed by $E$ and $g$. This is the defect case, studied in Section 3.59. It is open.

This is the text after the proof of Proposition 3.58.12.

Status: an analysis of the proof. The first paragraph is a direct computation. The second paragraph is a description of an open problem, not a result.

This statement is not yet in Lean.

### The other order of the tower

The field $F = K_0(t_1, t_2)$ of Test 2 is reached from $K_0$ in two orders. Over $K_0(t_1)$ the element $t_2$ has algebraic type. The next proposition shows that, for a suitable $z$, the other order has only steps of transcendental type. So the obstruction of Test 2 is an obstruction to the method, not to the property M.

**Proposition 10.7.6 (the other order).** In Test 2, choose $z \in u_1k[[u_1]] \subseteq H$ transcendental over $K_0(\vartheta)$. Put $\zeta = z^2 + z$ and $F = K_0(t_1, t_2) = E(t_2)$. Then:

1. Such a $z$ exists, $\nu(z) > 0$, and $z$ lies in the closure of $K_0$ in $H$. All statements of Proposition 10.7.4 hold for this $z$. In particular $t_2$ has algebraic type over $E$, and $E^h(\vartheta)|E^h$ is a defect extension of degree $2$.
2. $t_1 = t_2^2 + t_2 + \zeta$, $F = K_0(t_2, \zeta)$, $F$ has transcendence degree $2$ over $K_0$, and $t_1$ is transcendental over $K_0(t_2)$.
3. Let $\zeta_n \in k[u_1]$ be the truncation of $\zeta$ below the degree $n$, and let $d_n = t_2^2 + t_2 + \zeta_n \in K_0(t_2)$. Then $\nu(t_1 - d_n) = \nu(\zeta - \zeta_n) \to \infty$. A subsequence of $(d_n)$ is a pCs in $K_0(t_2)$ of transcendental type with the limit $t_1$.
4. M($K_0(t_2)$) and M($F$) hold, and the valuation of $F/k$ has local uniformization.

This is Proposition 3.58.13.

Status: a result of this project, with the same cited input as Proposition 10.7.4, and Lemma 3.45.6 for part 4. Proposition 3.45.10 gives a second proof of M($F$). The proof is new, and it is not yet in a journal.

This statement is not yet in Lean.

*Proof.* (1) The set $u_1k[[u_1]]$ is uncountable, and the algebraic closure of $K_0(\vartheta)$ in $H$ is countable. So $z$ exists. Its value is at least $1$. Its truncations are polynomials in $u_1$, so $z$ lies in the closure of $K_0$. The proof of Proposition 10.7.4 uses only $\nu(z) > 0$ and the transcendence of $z$ over $K_0(\vartheta)$.

(2) In characteristic $2$, $t_2 + z = \vartheta + 2z = \vartheta$, so $t_1 = \vartheta^2 + \vartheta = (t_2 + z)^2 + (t_2 + z) = t_2^2 + t_2 + \zeta$. So $F = K_0(t_2, \zeta)$. The field $K_0(\vartheta, z)$ has transcendence degree $2$ over $K_0$, because $\vartheta$ is transcendental over $K_0$ and $z$ is transcendental over $K_0(\vartheta)$. It contains $F$. Conversely $z$ is a root of $X^2 + X - \zeta$ with $\zeta \in F$, and $\vartheta = t_2 + z$, so $K_0(\vartheta, z)$ is algebraic over $F$. So $F$ has transcendence degree $2$ over $K_0$. Since $t_2$ is transcendental over $K_0$ and $F = K_0(t_2)(t_1)$, the element $t_1$ is transcendental over $K_0(t_2)$.

(3) $t_1 - d_n = \zeta - \zeta_n$, and $\zeta \in u_1k[[u_1]]$ has $\nu(\zeta - \zeta_n) \ge n$. Also $\zeta \ne \zeta_n$, because $\zeta$ is transcendental over $K_0$. So the values are finite and tend to $\infty$, and there is a subsequence along which they are strictly increasing. As in Remark 10.3.10, this subsequence is a pCs with the limit $t_1$. Let $G \in K_0(t_2)[X]$ be nonzero. Then $G(t_1) \ne 0$ by part 2. The Taylor formula at $t_1$ has coefficients that do not depend on $n$, so $\nu(G(d_n) - G(t_1)) \to \infty$, and $\nu(G(d_n)) = \nu(G(t_1))$ for large $n$. So the pCs is of transcendental type.

(4) M($K_0(t_2)$) holds by Proposition 10.7.4, part 5. The field $F \subseteq H$ is a valued function field over $k$ of rank one. Theorem 10.1.1 for $K_0(t_2) \subseteq F$ and $t = t_1$ gives M($F$). Proposition 3.45.10 for $s = 1$ gives the same, because $K_0(t_2)$ is dense in $F$. Indeed, by part 3 the element $t_1$ lies in the completion of $K_0(t_2)$. This completion is a field, so it contains $F = K_0(t_2)(t_1)$, and in rank one this is density (the text after Definition 3.45.4). Lemma 3.45.6 gives local uniformization. $\square$

So for this $z$ the step $E \subseteq E(t_2)$ has algebraic type, the defect extension $E^h(\vartheta)|E^h$ is present, and yet M($E(t_2)$) holds. For $z$ outside the closure of $K_0$ in $H$ we know nothing: we do not know whether M($E(t_2)$) holds, and we do not know an order of the tower with only steps of transcendental type.

### Towers

**Corollary 10.7.7 (towers of transcendental type).** Let $(F, \nu)$ be a valued function field over $k$ of rank one, let $E$ be a field with $k \subseteq E \subseteq F$ and M($E$), and let $t_1, t_2 \in F$. Assume that $t_1$ is a limit of a pCs in $E$ of transcendental type, and that $t_2$ is a limit of a pCs in $E(t_1)$ of transcendental type. Then:

1. M($E(t_1)$) and M($E(t_1, t_2)$) hold, and $E(t_1, t_2)|E$ is immediate and purely transcendental of transcendence degree $2$.
2. Let $K = E(t_1, t_2)$, and let $F'$ be a valued function field over $k$ with $K \subseteq F' \subseteq K^h$ and the restriction of the valuation of $K^h$. Then M($F'$) holds, and the valuation of $F'$ has local uniformization: for each finite $Z \subseteq \mathcal{O}_{F'}$ there is an affine model $B'$ of $F'/k$ with $Z \subseteq B' \subseteq \mathcal{O}_{F'}$ such that $B'_{\mathfrak{m} \cap B'}$ is regular.
3. By Lemma 10.3.11, part 3, the hypothesis on $t_2$ can be checked over $E(t_1)^h$ instead of $E(t_1)$. It does not follow from the same condition over $E$: for $t_2 = t_1$ the condition over $E$ holds, but no pCs in $E(t_1)$ of transcendental type has the limit $t_2$. In Test 2, with $E = K_0$, the elements $t_1$ and $t_2$ are algebraically independent over $K_0$, both are limits of pCs in $K_0$ of transcendental type, but $t_2$ has algebraic type over $K_0(t_1)$. This concerns the hypothesis only: for a suitable $z$ the conclusion M($K_0(t_1, t_2)$) still holds (Proposition 10.7.6).

This is Corollary 3.58.14.

Status: a result of this project, with cited input Lemmas 3.45.6 and 3.45.8. The proof is new, and it is not yet in a journal.

Lean: parts 1 and 2, for pCs indexed by $\mathbb{N}$, are `Singularity.T9Tower.tower` and `Singularity.T9Tower.tower_le_henselization` (PR #730). The Lean form of part 1 needs no hypothesis that $F$ is a function field or that $\nu$ has rank one, and it states that $t_1, t_2$ are algebraically independent over $E$. In the Lean form of part 2, the ambient field is $F'$, and $K$ lies in it. The field $F'$ is a function field over $k$ of rank one, and it lies in the henselization of $K$ inside an algebraically closed field that is algebraic over $F'$. The Lean proof uses the transfer of Volume 9, Theorem 5.10.3, in place of Lemma 3.45.8 (Section 10.8, Proposition 10.8.16). For pCs indexed by any totally ordered sets with no largest element, parts 1 and 2 are `Singularity.T9Family.tower` and `Singularity.T9Family.tower_le_henselization` (PR #770). These forms ask that $\nu$ have rank one. Part 3 is proved in Lean for each index set (PR #770). Its first sentence is `Singularity.T9Family.tower_hypothesis_henselization_iff`, the claim on $E^h$ for the base $E(t_1)$. Its second sentence is `Singularity.T9Family.tower_hypothesis_not_of_base` with the witness $t_2 = t_1$, through `Singularity.T9Family.not_isTranscendentalTypeFamily_of_mem` (Section 10.8, Proposition 10.8.25). The example of Test 2 in part 3 is not in Lean, and the proof of part 3 does not need it.

*Proof.* (1) Theorem 10.1.1 twice, and Lemma 10.3.8, part 3, twice. Each $t_i$ is transcendental over the field before it, by Lemma 10.3.7, part 3. (2) $F'$ is finitely generated over $k$ and algebraic over $K$, so $F'|K$ is finite. Lemma 3.45.8 for $K$ and $F'$ gives M($F'$), and Lemma 3.45.6 gives local uniformization. (3) Put $E_1 = E(t_1)$. It is a subfield of $F$, and $(F, \nu)$ has rank one. So the claim on the henselization in Theorem 10.1.1, that is, Lemma 10.3.11, part 3, for $L = F$, the subfield $E_1$ and the element $t_2$, says: a pCs in $E_1$ with the limit $t_2$ is of transcendental type over $E_1$ if and only if it is of transcendental type over $E_1^h$. This is the first sentence. For the second sentence take $t_2 = t_1$. By the hypothesis on $t_1$, the element $t_2$ is a limit of a pCs in $E$ of transcendental type. Let $(d_\rho)$ be any pCs in $E(t_1)$ with the limit $t_2 = t_1$, and put $f = X - t_1$. Since $t_1 \in E(t_1)$, we have $f \in E(t_1)[X]$. The value $\nu(f(d_\rho)) = \nu(d_\rho - t_1)$ is the number $\gamma_\rho$ of $(d_\rho)$, and it is strictly increasing by Lemma 10.3.4, part 2. So it is not eventually constant, and $(d_\rho)$ is of algebraic type (the remark after Definition 10.3.5). So no pCs in $E(t_1)$ of transcendental type has the limit $t_2$, although the same condition over $E$ holds. Test 2 gives a stronger example, in which $t_1$ and $t_2$ are algebraically independent over $E = K_0$. In Test 2 the field $K_0(t_1)$ is the field $E$ of Proposition 10.7.4. By Proposition 10.7.4, parts 1 and 5, both $t_1$ and $t_2$ are limits of pCs in $K_0$ of transcendental type. By part 4, no pCs in $K_0(t_1)$ of transcendental type has the limit $t_2$. By part 2, $t_2$ is transcendental over $K_0(t_1)$, and $t_1$ is transcendental over $K_0$ by part 1 and Lemma 10.3.8, part 3. The proof of part 3 does not need this example. $\square$

What Corollary 10.7.7 gives and what it does not give. It gives local uniformization of $F'$ when $F'$ is reached from a base with M by steps of transcendental type, each over the field already built, followed by one finite step inside the henselization. Such an $F'$ is separable over $K$. The corollary says nothing when a step has algebraic type, and Test 2 shows that this happens over a base with M, even when each new element is of transcendental type over the first base. If $E(t_1)^h$ is separably algebraically maximal, then each immediate transcendental $t_2$ has a transcendental approximation type over $E(t_1)^h$ ([KK09, Lemma 2.17]; Lemma 4.6 of F.-V. Kuhlmann, Elimination of ramification II: henselian rationality, arXiv 1701.05508). By Lemma 10.3.11, part 2, and Lemma 10.3.8, part 2, it is then a limit of a pCs in $E(t_1)$ of transcendental type, and the corollary applies. We quote these two lemmas for this paragraph only. No proof of this chapter uses them, and we did not compare the second one with the journal text. So a step of algebraic type can occur only over a field whose henselization has a proper immediate separable algebraic extension. The converse is not proved. Proposition 10.7.6 shows that the obstruction is to the method, not to M.

### Exercises

1. Compute $v_8$, $\tau_7$, $\tau_8$, $s_7$ and $s_8$, and check $v_{n+2} = v_n - 2v_{n+1}$ against $\lambda^2 = 1 - 2\lambda$.
2. In Test 1, take $\rho = 3$ and $\sigma = 5$ for $Z = \{f\}$, so $c = c_5$ and $\mu = \tau_4 + \tau_5$ with $\nu(\mu) = s_4$. Compute $\nu(t')$, and show that the bracket of Step 3 is again a unit of a ring $R_E[t']_{(\mathfrak{m}, t')}$ for a suitable state $(R_E, D_E)$. Hint: use the coordinates $x_1 = u^{v_5}$, $x_2 = u^{v_6}$ of Example 10.7.3, and note that $\tau_4 + \tau_5 = \tau_4(1 + \tau_5/\tau_4)$.
3. In Test 1, compute $\rho_0$ for $Z = \{X^2 + \tau_1\tau_2\}$. Hint: compute $c_N^2 + \tau_1\tau_2$ in characteristic $2$.
4. In Test 2, show directly, without Proposition 3.23.20, that $\nu(g(c'_N))$ is strictly increasing in $N$, and that $\nu(g(c'_N)) < \nu(g(t_2))$ for all $N$.
5. In Test 2, write $g(t_2) = z^2 + z$. Explain why this identity does not give a state of $E(t_2)$ in which $g(t_2)$ is a monomial. Hint: $z$ is not in $E(t_2)$ in general; compare with Proposition 10.7.6, part 2.

### What this section does not prove

- It does not solve the step of algebraic type. For a base $E$ with M and an immediate transcendental $t$ whose approximation type over $E$ is algebraic, we do not know whether M($E(t)$) holds. Test 2 is an explicit instance over a base with M. For $z$ in the closure of $K_0$ the answer is yes, by the other order of the tower (Proposition 10.7.6). For $z$ outside the closure of $K_0$ nothing is known.
- It does not treat valuations of rank more than one.
- It does not prove local uniformization or resolution of singularities in characteristic $p$ in dimension 4 or more. That problem is open.
- It gives no new case of local uniformization. Theorem 10.1.1 removes only the steps of transcendental type, and these steps are handled in another language in [KK09].

### Status

- Proposition 10.7.1, Proposition 10.7.4, Proposition 10.7.6 and Corollary 10.7.7 are Proposition 3.58.9 (parts 1 to 6), Proposition 3.58.12, Proposition 3.58.13 and Corollary 3.58.14. They are results of this project, with cited input: Volume 5, Corollary 4.5.6 (through [Kap42] and [Kuh10, Theorem 1.1]), Proposition 3.23.20 (over $K_0$ only), Theorem 3.47.2, and Lemmas 3.45.6 and 3.45.8. The proofs are new, and they are not yet in a journal.
- Remark 10.7.2 is Proposition 3.58.9, part 7. It holds under the proviso stated after its proof.
- Example 10.7.3 and the numbers of Propositions 10.7.1 and 10.7.4 are computed by hand. They were checked again for this chapter, and the reading inside the project (research notes, full-reading-1-chapter10) checked each of them by an exact computation in $\mathbb{Z}[\sqrt2]$ and in characteristic $2$.
- Remark 10.7.5 is an analysis of the proof, followed by the description of an open problem.
- Corollary 10.7.7, parts 1 and 2, are proved in Lean for pCs indexed by $\mathbb{N}$ (PR #730, Section 10.8, Proposition 10.8.16). Corollary 10.7.7, parts 1 to 3, are proved in Lean for pCs indexed by any totally ordered sets with no largest element, in rank one (PR #770, Section 10.8, Proposition 10.8.25). The proof of part 3 uses the witness $t_2 = t_1$. The other statements of this section are not in Lean, and the example of Test 2 is not needed for part 3.

### Notes and references

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), pages 303 to 321. Used: through Lemma 10.3.7 and through Volume 5, Corollary 4.5.6.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Used: Lemma 2.17, in the discussion after Corollary 10.7.7 only.
- [KV] F.-V. Kuhlmann and I. Vlahu, The relative approximation degree in valued function fields, Math. Z. 276 (2014), arXiv 1304.0200. Used: Corollary 10.8, for the second route in Proposition 10.7.4, part 3, and Lemma 5.4 and Proposition 6.5, in Remark 10.7.5, for the description of the next case. Example 5.6 there is the model of Test 2: an Artin-Schreier defect extension and an element $\vartheta + y$ with $\nu(y)$ above the distance. There the base is a perfect hull, which is not a function field. Test 2 replaces it by $K_0(t_1)$, a function field with M.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697 to 5727, arXiv 1003.5678. Used: Theorem 1.1, through Volume 5, Corollary 4.5.6, in Propositions 10.7.1 and 10.7.4.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: the field of Hahn series and its henselian property. The henselization and the density of a field of rank one in its henselization are proved in Section 10.9.
- F.-V. Kuhlmann, Elimination of ramification II: henselian rationality, Israel J. Math. 234 (2019), arXiv 1701.05508. Used: Lemma 4.6, in the discussion after Corollary 10.7.7 only.
