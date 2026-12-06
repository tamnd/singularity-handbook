---
title: "Residue lifting and parameters at the special states of F_ex"
nodes: []
sources: [AM69, Mat, Stacks, Eis95]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Residue lifting and parameters at the special states of $F_{ex}$

Section 9.87 turned the isolation of a fine special state into a condition on one residue map. A fine special state $(T, D_V)$ of level $n$ has the ring $T = R_V[\omega]_{(\mathfrak m, \omega)}$, and the residue map $\rho \colon T \to T/\omega T = R_V$. The state is isolated exactly when $\rho$ maps $T \cap F$ onto $R_V$ (Theorem 9.87.18). Corollary 9.87.23 then reduces M($F_{ex}$) to two conditions on fine special states. The first is (H1b): $\rho(T \cap F) = R_V$. The second is (H1c): for each parameter $d \in D_V$, the ideal $dT$ is the only height one prime of $T$ over $dT \cap (T \cap F)$. Section 9.87 left both conditions open. This section studies them.

The main tool is an explicit lift. Each $y \in V_n$ is $H_y(b_n)$ for exactly one polynomial $H_y \in U[X]$ of degree less than $[V_n : U]$. The element $H_y(t_1)$ lies in $F$, and its residue is $y$ whenever it lies in $T$. We write $H_y(t_1)$ as a trace, and we bound its Taylor coefficients at $b_n$. The values of these coefficients are never an obstruction. The obstruction lies in the ring $R_V$, and we describe it.

We prove the following results.

1. The minimal polynomial $\Phi_n$ of $b_n$ is $\mathcal{L}(X) - \beta$ for an additive polynomial $\mathcal{L}$ with coefficients in $K_0$. So $\Phi_n'$ is the constant $\Delta_n$, only the numbers $E_{p^j - 1}$ can be nonzero, and $f_\omega$ is an additive polynomial in $\omega$ (Lemma 9.90.1). At the level $2$ of the smallest choice all of this is explicit (Proposition 9.90.2).
2. The lift $H_y(t_1)$ is a trace (Proposition 9.90.3), and its Taylor coefficients satisfy $\nu(H_y^{[i]}(b_n)) \ge \nu(y) - i\chi_{n-1}$ (Proposition 9.90.5). This is the exact form of Remark 9.87.24, item 2.
3. (H1b) holds at each fine special state whose ring $R_V$ is a localization of the integral closure in $V_n$ of a subring of $U$ that contains the $E_i$ (Theorem 9.90.7). This is the case exactly when $R_V$ is quasi-finite over a local ring of $U$ that contains the $E_i$ (Definition 9.90.8, Corollary 9.90.9 and Remark 9.90.10), and exactly when $R_V$ has a system of parameters in $U$ (Proposition 9.90.11).
4. A problem whose elements are, up to factors in $U^\times$, powers of one element $y$ with $F = U(y)$ is solved by a state of $F_{ex}$ (Proposition 9.90.12). Also $\nu(t_1 - c) \le \chi_1$ for every $c \in U$ (Proposition 9.90.13).
5. (H1c) holds for the parameters in an explicit group $\Lambda$ and for their roots (Proposition 9.90.17 and Lemma 9.90.18). Together with result 3 this gives a conditional form of M($F_{ex}$) (Theorem 9.90.19). Its hypotheses are open here (Question 9.90.20). Section 9.92 proves them for $m = 2$.
6. For the monogenic states $R_V = C[b_n - c]$ we prove (H1b), we compute $T \cap F$, and we decide (H1c) for the parameter $b_n - c$ in two of three cases (Propositions 9.90.22 and 9.90.23). We also show their limits (Propositions 9.90.24 to 9.90.26) and treat one blow-up (Example 9.90.27).

Part A treats the additive polynomial of a level. Part B treats the lift. Part C proves result 3. Part D treats the problems of result 4. Part E treats (H1c). Part F treats the monogenic states. Part G gives a heuristic remark on the structure of (H1b) and (H1c), and a question.

This section does not decide M($F_{ex}$). Section 9.92 proves M($F_{ex}$) for $m = 2$ (Theorem 9.92.5) with states of $V_n$ built from a chart over $K_0$, and it shows that these states satisfy the hypotheses of Theorem 9.90.19.

### Setting

In this section $k$ is an algebraically closed field of characteristic $p > 0$. We use the valued function fields of Definition 3.45.1, the states of Definition 3.45.2 with the rules (U), (C) and (D), and the property M of Definition 3.45.3. Problems and the phrase "a state solves a problem" are as in the Setting of Section 9.89. We use the Setting of Section 9.87 and its notation: $K_0$, $E = K_0(t_1)$, $U = K_0(t_2)$ and $F = F_{ex} = U(t_1)$; the big field $\mathbb{M}$ with its valuation $\nu$; the number $\zeta$ and the numbers $q_j$, $Q_j$, $\kappa_j$, $\theta_j$, $\sigma_j$ and $\varepsilon_0$; the polynomial $P = P_n$, the group $W_n$ and the elements $r_n$ and $b_n$; the fields $V_n$ and $G_n$; the facts (T1) to (T7); the numbers $\chi_j$ of Theorem 9.87.9; the polynomial $\Pi$, the element $\Delta_n = \Pi(0)$ and the numbers $E_i$ of Lemma 9.87.12; the special states and the fine special states (Definition 9.87.13); the residue map $\rho$ of Lemma 9.87.15; and the elements $u$ and $f_\omega$ of Proposition 9.87.16. The field $E$ and the numbers $E_i$ have nothing to do with each other.

A local ring of $U$ is a local domain with fraction field $U$ that is essentially of finite type over $k$. For a domain $C$ and a field $L \supseteq C$ we write $C'$ for the integral closure of $C$ in $L$ when $L$ is clear.

The level. We fix $n \ge 2$ and write $V = V_n$, $b = b_n$, $N = N_n = Q_n/q_1$, $\Phi = \Phi_n$ and $W = W_n$. By Proposition 9.86.9, parts 1 and 2, $[V : U] = [G_n : F] = N$, a power of $p$, $V = U(b)$, and the $F$-embeddings of $G_n$ into $\mathbb{M}$ are the maps $\tau_w$, $w \in W$, with $\tau_w(t_1) = t_1$ and $\tau_w(b) = b + P(w)$. Also $N \ge q_2 \ge 256$. For a polynomial $H$ we use the Hasse derivatives $H^{[i]}$, defined by $H(X + Y) = \sum_{i \ge 0}H^{[i]}(X)Y^i$.

The fact (Uni). By Proposition 9.86.9, part 5, $\nu|_U$ has exactly one extension to $V$. For $w \in W$ the restriction of $\nu \circ \tau_w$ to $V$ is such an extension. So
$$\nu(\tau_w(y)) = \nu(y) \qquad \text{for all } y \in V \text{ and } w \in W.$$
We call this fact (Uni). In particular $\nu(b) = \nu(t_1) = \varepsilon_0$, since $\nu(t_1 - b) > \zeta > \varepsilon_0$ (Setting 9.71.6, (d), and (T4)).

Canonical representatives. For $y \in V$ let $H_y \in U[X]$ be the unique polynomial of degree less than $N$ with $H_y(b) = y$. The map $y \mapsto H_y$ is $U$-linear.

Problems. For a problem $(A_0, D_0, \Sigma)$ of $F_{ex}$ we run Steps 1 and 2 of the proof of Theorem 9.85.14 with $B = U$ and $t = t_1$. Step 1 writes $A_0$ as the localization of $k[g_1, \dots, g_l]$ at a prime. It calls this ring $C$, but in this section the letter $C$ denotes subrings of $U$. Steps 1 and 2 give the set $\Sigma' = \Sigma \cup D_0 \cup \{g_i : g_i \ne 0\} \cup \{1\}$, the polynomials $P_s, Q_s \in U[X]$ with $s = P_s(t_1)/Q_s(t_1)$ for $s \in \Sigma'$, the finite set $\mathcal{P}$ of these polynomials, the numbers $\beta_{P,i} = \nu(P^{[i]}(t_1))$, the number $\lambda$ and a number $\gamma_0$. For a special state centered at $b$ we have the elements $s_V = P_s(b)/Q_s(b)$ and $c_{P,i} = P^{[i]}(b)\pi^i/P(b)$ of Step 3.

Fine pairs. Definition 9.87.13 asks $\pi \in K_0$. Some results below need only $\pi \in U^\times$. A fine pair of level $n$ is a pair $(R_V, \pi)$ with these properties.

- $R_V$ is a regular local ring of $V$, essentially of finite type over $k$, with residue field $k$, and dominated by $\nu$.
- $\pi \in U^\times$ and $\chi_{n-1} \le \nu(\pi) < \nu(t_1 - b)$.
- $R_V$ contains the numbers $E_1, \dots, E_{N-1}$ of Lemma 9.87.12 for this $\pi$. They lie in $K_0(\pi) \subseteq U$.

We then put $\omega = (t_1 - b)/\pi$ and $T = R_V[\omega]_{(\mathfrak m, \omega)}$, where $\mathfrak m$ is the maximal ideal of $R_V$. As in the Setting of Section 9.87, $T$ is a regular local ring of $G_n$ with residue field $k$, dominated by $\nu$. A fine special state of level $n$ gives a fine pair.

Fine pairs in Section 9.87. Lemma 9.87.15 needs only a regular local ring $R_V$ with fraction field $V$. The proof of Proposition 9.87.16 uses only the identity $\Phi(t_1) = \Delta_n\pi\omega u$ and the fact that $\Delta_n\pi$ lies in $F$. This holds for $\pi \in U^\times$. So Lemma 9.87.15 and Proposition 9.87.16 hold for every fine pair, with the same proofs. Theorem 9.87.18 rests on Theorem 9.87.5, Proposition 9.87.16 and the proof of Proposition 9.86.8, part 3. Its proof uses the standing hypothesis of Part D of Section 9.87 only to know that $T \cap F$ contains a finitely generated $k$-algebra with fraction field $F$. So Theorem 9.87.18 holds for a fine pair whenever $T \cap F$ contains such an algebra.

### Part A. The additive polynomial of a level

The conjugates of $b$ are $b + P(w)$, and the differences $P(w)$ form a group. So the minimal polynomial of $b$ is a translate of an additive polynomial. This one fact explains why the derivative of $\Phi$ is constant and why most of the numbers $E_i$ vanish.

**Lemma 9.90.1 (the additive polynomial of a level).** Put $\mathcal{L}(X) = \mathcal{L}_n(X) = \prod_{w \in W}(X - P(w))$. Let $\pi \in \mathbb{M}^\times$, and define the numbers $E_i \in K_0(\pi)$ by the identity of Lemma 9.87.12 for this $\pi$.

1. $\mathcal{L}$ is an additive polynomial of degree $N$ with coefficients in $K_0$. So $\mathcal{L} = \sum_{j=0}^{e}\ell_jX^{p^j}$ with $p^e = N$, $\ell_e = 1$ and $\ell_0 = \Delta_n$.
2. $\Phi = \mathcal{L} - \beta$ with $\beta = \mathcal{L}(b) \in U$. So $\Phi'$ is the constant $\Delta_n$.
3. $\nu(\ell_j) \ge (N - p^j)\chi_1$ for each $j$. In particular $\nu(\ell_j) > 0$ for $j < e$.
4. $E_i = 0$ unless $i = p^j - 1$ for some $j$, and $E_{p^j - 1} = \ell_j\pi^{p^j - 1}/\ell_0$.
5. Put $g(Y) = \sum_iE_iY^{i+1}$, as in Proposition 9.87.17. Then $g(Y) = \mathcal{L}(\pi Y)/(\ell_0\pi)$. It is additive in $Y$, and its roots form the group $\mathcal{Z} = \{z_w : w \in W\}$ of $N$ elements, with $z_w = P(w)/\pi$. If $\pi \in U^\times$ and $\omega = (t_1 - b)/\pi$, then $f_\omega = \Phi(t_1)/(\Delta_n\pi) = g(\omega)$.
6. Put $\mathcal{Z}^* = \mathcal{Z} \setminus \{0\}$. Then $u(Y) = \sum_iE_iY^i = \prod_{z \in \mathcal{Z}^*}(1 - Y/z)$.

Status: a result of this project from the h1b research notes, checked by the referee report on them, which found it correct. It rests on (T4), Proposition 9.86.9, part 2, Theorem 9.87.9 and Lemma 9.87.12.

This statement is not in Lean.

*Proof.* 1. The polynomial $P$ is additive with coefficients in $K_0$, and $W$ is a group, since it is the set of the roots of the additive polynomial $D_n$. So $A = P(W)$ is a subgroup of $(\mathbb{M}, +)$. It has $N$ elements, because distinct $w$ give distinct conjugates $b + P(w)$ by (T4). Put $f(X) = \prod_{a \in A}(X - a)$. For $c \in A$ the map $a \mapsto a - c$ permutes $A$, so $f(X + c) = f(X)$. Put $h(X, Y) = f(X + Y) - f(X) - f(Y)$. The terms $Y^N$ of $f(X + Y)$ and $f(Y)$ cancel, so $h$ has degree less than $N$ in $Y$ over the domain $\mathbb{M}[X]$. For $c \in A$ we get $h(X, c) = f(X) - f(X) - f(c) = 0$. So $h$ has $N$ distinct roots in $Y$, and $h = 0$. So $f = \mathcal{L}$ is additive. An additive polynomial has only monomials $X^{p^j}$. Indeed, let $m$ be an exponent of $f$ that is not a power of $p$, and let $p^v$ be the largest power of $p$ that divides $m$. Then $0 < p^v < m$, the binomial coefficient $\binom{m}{p^v}$ is not divisible by $p$ (Lucas), and the monomial $X^{p^v}Y^{m - p^v}$ occurs in $f(X + Y) - f(X) - f(Y)$ with a nonzero coefficient. Also $f(0) = 0$. The group $W$ is a vector space over $\mathbb{F}_p$, so $N = p^e$ for some $e$. By Lemma 9.87.12, $\Pi = \prod_{w \ne 0}(X - P(w))$ lies in $K_0[X]$, so $\mathcal{L} = X\Pi$ lies in $K_0[X]$, and its linear coefficient is $\Pi(0) = \Delta_n$.

2. By Proposition 9.86.9, part 2, $\Phi(X) = \prod_w(X - b - P(w)) = \mathcal{L}(X - b) = \mathcal{L}(X) - \mathcal{L}(b)$, since $\mathcal{L}$ is additive. Here $\Phi \in U[X]$ and $\mathcal{L} \in K_0[X]$, so $\beta = \mathcal{L}(X) - \Phi(X)$ lies in $U$. The derivative of $X^{p^j}$ is $0$ for $j \ge 1$, so $\Phi' = \ell_0 = \Delta_n$.

3. Up to sign, $\ell_j$ is the elementary symmetric function of degree $N - p^j$ in the $N$ elements $P(w)$. A product that contains $P(0) = 0$ vanishes. Every other product has $N - p^j$ factors $P(w)$ with $w \ne 0$, each of value at least $\chi_1$ (Theorem 9.87.9, part 4). For $j < e$ we have $N - p^j > 0$ and $\chi_1 > 0$.

4 and 5. By Lemma 9.87.12, $\sum_iE_iY^i = \Pi(\pi Y)/\Pi(0)$. Here $\Pi = \mathcal{L}/X$ and $\Pi(0) = \ell_0$. So
$$\sum_iE_iY^i = \frac{\mathcal{L}(\pi Y)}{\ell_0\pi Y} = \sum_{j=0}^{e}\frac{\ell_j\pi^{p^j - 1}}{\ell_0}Y^{p^j - 1}.$$
This gives part 4, and $g(Y) = \mathcal{L}(\pi Y)/(\ell_0\pi)$. A polynomial of the form $Y \mapsto \mathcal{L}(\pi Y)$ is additive. Its roots are the $Y$ with $\pi Y \in P(W)$, that is, the elements of $\mathcal{Z}$, and $\mathcal{Z}$ is a group because $P(W)$ is one. If $\pi \in U^\times$, then $\Phi(t_1) = \mathcal{L}(t_1 - b) = \mathcal{L}(\pi\omega) = \ell_0\pi g(\omega)$, so $f_\omega = g(\omega)$.

6. The polynomial $u(Y) = g(Y)/Y$ has degree $N - 1$, the $N - 1$ distinct roots $\mathcal{Z}^*$, and the constant term $u(0) = E_0 = 1$. A polynomial with these properties is $\prod_{z \in \mathcal{Z}^*}(1 - Y/z)$. $\square$

For a fixed $\pi \in \mathbb{M}^\times$ we write $u = u_\pi$, $g = g_\pi$ and $z_w$ for the objects of Lemma 9.90.1, built with this $\pi$.

The next proposition makes Lemma 9.90.1 explicit at the smallest choice of Example 9.84.12, in the characteristic $p = 2$. There $q_1 = 16$, $q_2 = 256$, $z = x_1$, $\zeta = \nu(x_1) = 1$, $m_1 = t^{\theta_1}$ and $\theta_1 \in (1/15, 1/15 + 1/16)$, and $A_j(X) = X^{q_j} + x_1X$. By Proposition 9.87.11, $\chi_1 = 1 + 256\theta_1/255$ lies in $(1.0669, 1.1297)$, and all $255$ elements $w \ne 0$ of $W_2$ give the value $\chi_1$.

**Proposition 9.90.2 (the level $2$ at the smallest choice).** Take the smallest choice and $n = 2$, so $N = 256$.

1. $D_2(Y) = Y^{256} - (x_1 - m_1)Y$, so $W_2 = \mathbb{F}_{256}w_0$ with $w_0^{255} = x_1 - m_1$. Put $\alpha_0 = m_1w_0$. Then for $c \in \mathbb{F}_{256}^\times$
$$P(cw_0) = c\alpha_0(c^{15}\alpha_0^{15} + x_1), \qquad \nu(P(cw_0)) = \chi_1.$$
2. $\Delta_2 = \ell_0 = m_1^{255}(x_1 + m_1)\big(x_1^{17} + m_1^{255}(x_1 + m_1)\big)^{15}$, and $\nu(\Delta_2) = 255 + 256\theta_1 = 255\chi_1$.
3. $\Phi_2 = \mathcal{L}(X) - \beta$ with $\mathcal{L} = \sum_{j=0}^{8}\ell_jX^{2^j}$ and $\ell_8 = 1$, and $\nu(\beta) = 256\varepsilon_0$.
4. With $\pi = x_1^2$ only nine numbers $E_i$ can be nonzero: $E_{2^j - 1} = \ell_jx_1^{2(2^j - 1)}/\ell_0$ for $j = 0, \dots, 8$. Each has the value at least $(2^j - 1)(2 - \chi_1)$. In particular $E_{255} = x_1^{510}/\Delta_2$, and $f_\omega = \sum_{j=0}^{8}E_{2^j - 1}\omega^{2^j}$.

Status: a result of this project from the h1b research notes, checked by the referee report on them, which found it correct. It rests on Setting 9.71.6, the paragraph after the proof of Theorem 9.71.10, Theorem 9.87.9, Proposition 9.87.11 and Lemma 9.90.1.

This statement is not in Lean.

*Proof.* 1. The form of $D_2$ is the paragraph after the proof of Theorem 9.71.10, as in the worked example of Section 9.86. For $c \in \mathbb{F}_{256}$ the map $w \mapsto cw$ maps the roots of $Y^{256} - aY$ to roots, so $W_2 = \mathbb{F}_{256}w_0$. In characteristic $2$ we have $x_1 - m_1 = x_1 + m_1$ and $P = A_1 \circ A_2$. Since $c^{255} = 1$,
$$A_2(cw_0) = cw_0\big((cw_0)^{255} + x_1\big) = cw_0(x_1 + m_1 + x_1) = cm_1w_0 = c\alpha_0,$$
and $A_1(c\alpha_0) = c^{16}\alpha_0^{16} + x_1c\alpha_0 = c\alpha_0(c^{15}\alpha_0^{15} + x_1)$. For the value: $\theta_1 < 1$, so $\nu(x_1 + m_1) = \theta_1$, $\nu(w_0) = \theta_1/255$ and $\nu(\alpha_0) = 256\theta_1/255$. So $\nu(c^{15}\alpha_0^{15}) = 256\theta_1/17$. Since $\theta_1 > 1/15 > 17/256$, this is larger than $1 = \nu(x_1)$. So $\nu(P(cw_0)) = 256\theta_1/255 + 1 = \chi_1$.

2. In characteristic $2$, $\Delta_2 = \prod_{w \ne 0}(-P(w)) = \prod_{c \ne 0}c\alpha_0(c^{15}\alpha_0^{15} + x_1)$. The product of all elements of the cyclic group $\mathbb{F}_{256}^\times$ of odd order is $1$. Next, $\alpha_0^{255} = m_1^{255}w_0^{255} = m_1^{255}(x_1 + m_1)$. The map $c \mapsto c^{15}$ maps $\mathbb{F}_{256}^\times$ onto the group $\mu_{17}$ of the $17$th roots of unity, with fibres of $15$ elements, since $255 = 15 \cdot 17$. In characteristic $2$, $\prod_{\eta \in \mu_{17}}(x_1 + \eta X) = x_1^{17} + X^{17}$. With $X = \alpha_0^{15}$ we have $X^{17} = \alpha_0^{255}$, and the formula follows. For the value: $\nu(m_1^{255}(x_1 + m_1)) = 256\theta_1 > 256/15 > 17 = \nu(x_1^{17})$. So the last factor has the value $15 \cdot 17 = 255$, and $\nu(\Delta_2) = 256\theta_1 + 255 = 255\chi_1$.

3. Lemma 9.90.1, parts 1 and 2, give the form of $\Phi_2$. In characteristic $2$, $\beta = \mathcal{L}(b) = \prod_w(b + P(w)) = \prod_w\tau_w(b)$. Each factor has the value $\nu(b) = \varepsilon_0$ by (Uni).

4. Lemma 9.90.1, parts 4 and 5, with $\ell_8 = 1$. By Lemma 9.90.1, part 3, and part 2 above,
$$\nu(E_{2^j - 1}) \ge (256 - 2^j)\chi_1 + 2(2^j - 1) - 255\chi_1 = (2^j - 1)(2 - \chi_1). \qquad \square$$

So at the level $2$ the divisor $\omega = 0$ of the special state has the equation $f_\omega = g(\omega)$, an additive polynomial in $\omega$ with nine coefficients in $K_0$, all of value at least $0$. The element $\pi = x_1^2$ lies in the fine window, since $\chi_1 < 2 < 2 + \theta_2 + \sigma_3 = \nu(t_1 - b_2)$.

### Part B. The canonical lift

Let $y \in V$. The polynomial $H_y$ has coefficients in $U$, so $H_y(t_1)$ lies in $F$. If it lies in $T$, its residue is $H_y(b) = y$ (Lemma 9.87.15). So $H_y(t_1)$ is the natural candidate for a lift of $y$ to $T \cap F$. We compute it by Lagrange interpolation at the $N$ conjugates of $b$.

**Proposition 9.90.3 (the lift formula).** Let $y \in V$ and $H = H_y$.

1. For every $\pi \in \mathbb{M}^\times$ we have, in $\mathbb{M}[Y]$,
$$H(b + \pi Y) = \sum_{w \in W}\tau_w(y)\,u_\pi(Y - z_w).$$
So the scaled Taylor coefficients $h_i(y) = H^{[i]}(b)\pi^i$ are $h_i(y) = \sum_w\tau_w(y)\,[Y^i]\,u_\pi(Y - z_w)$, where $[Y^i]$ denotes the coefficient of $Y^i$.
2. Let $\pi \in U^\times$ and $\omega = (t_1 - b)/\pi$. Then $H(t_1) = \operatorname{Tr}_{G_n/F}(y\,u(\omega))$. The map $L \colon V \to F$, $L(y) = H_y(t_1)$, is $U$-linear, $L(y) = \sum_ih_i(y)\omega^i$, and $h_0(y) = y$.

Status: a result of this project from the h1b research notes, checked by the referee report on them, which found it correct. Part 1 holds for every $\pi \in \mathbb{M}^\times$, and part 2 needs $\pi \in U^\times$. It rests on Proposition 9.86.9, parts 1 and 2, and Lemma 9.90.1.

This statement is not in Lean.

*Proof.* 1. The $N$ elements $b_w = b + P(w)$ are distinct. Lagrange interpolation at these nodes gives
$$H(X) = \sum_{w \in W}H(b_w)\frac{\Phi(X)}{(X - b_w)\Phi'(b_w)},$$
since both sides have degree less than $N$ and agree at the $N$ nodes. By Lemma 9.90.1, part 2, $\Phi' = \ell_0$. The coefficients of $H$ lie in $U$, and $\tau_w$ fixes $U$, so $H(b_w) = \tau_w(H(b)) = \tau_w(y)$. At $X = b + \pi Y$ we get $\Phi(b + \pi Y) = \mathcal{L}(\pi Y) = \ell_0\pi g(Y)$ by Lemma 9.90.1, parts 2 and 5, and $X - b_w = \pi(Y - z_w)$. So the term of $w$ is $\tau_w(y)g(Y)/(Y - z_w)$. The polynomial $g$ is additive and $g(z_w) = 0$, so $g(Y) = g(Y - z_w) = (Y - z_w)u(Y - z_w)$. This gives the formula. The formula for $h_i(y)$ follows from the Taylor formula $H(b + \pi Y) = \sum_iH^{[i]}(b)\pi^iY^i$.

2. Put $Y = \omega$, so $b + \pi\omega = t_1$. Since $\pi \in U \subseteq F$, we have $\tau_w(\omega) = (t_1 - b - P(w))/\pi = \omega - z_w$. The coefficients $E_i$ of $u$ lie in $K_0(\pi) \subseteq U$. So $\tau_w(y\,u(\omega)) = \tau_w(y)\,u(\omega - z_w)$. The extension $G_n/F$ is separable of degree $N$, and the $\tau_w$ are its $N$ distinct $F$-embeddings into $\mathbb{M}$ (Proposition 9.86.9, parts 1 and 2). So the sum in part 1 is the trace. The map $y \mapsto H_y$ is $U$-linear, so $L$ is $U$-linear. The expansion of $L(y)$ is the Taylor formula of Lemma 9.87.15, and $h_0(y) = H(b) = y$. $\square$

The next lemma bounds the coefficients of the polynomials $u(Y - z_w)$. It uses the Gauss valuation. For a field $K$ with a valuation $\mu$, the Gauss valuation $\mu_G$ on $K[Y]$ is $\mu_G(\sum_ia_iY^i) = \min_i\mu(a_i)$. It is multiplicative (Gauss's lemma), and $\mu_G(a - Y) = \min(\mu(a), 0)$.

**Lemma 9.90.4 (a Gauss norm).** Let $\pi \in \mathbb{M}^\times$, let $K$ be a field that contains $\mathcal{Z}$, and let $\mu$ be a valuation of $K$ with $\mu(z) \le 0$ for all $z \in \mathcal{Z}^*$. Then $\mu_G(u(Y - z_w)) = -\mu(z_w) \ge 0$ for each $w \ne 0$, and $\mu_G(u(Y)) = 0$. So each coefficient of each $u(Y - z_w)$ has a $\mu$-value at least $0$.

Status: a result of this project from the h1b research notes, checked by the referee report on them, which found it correct. It rests on Lemma 9.90.1.

This statement is not in Lean.

*Proof.* By Lemma 9.90.1, part 6,
$$u(Y - z_w) = \prod_{z \in \mathcal{Z}^*}\Big(1 - \frac{Y - z_w}{z}\Big) = \prod_{z \in \mathcal{Z}^*}\frac{z + z_w - Y}{z}.$$
The Gauss valuation is multiplicative, so
$$\mu_G(u(Y - z_w)) = \sum_{z \in \mathcal{Z}^*}\big(\min(\mu(z + z_w), 0) - \mu(z)\big).$$
The set $\mathcal{Z}$ is a group. So as $z$ runs over $\mathcal{Z}^*$, the element $z' = z + z_w$ runs over $\mathcal{Z} \setminus \{z_w\}$. If $w = 0$, this set is $\mathcal{Z}^*$, every term is $\mu(z) - \mu(z) = 0$, and the sum is $0$. If $w \ne 0$, the set $\mathcal{Z} \setminus \{z_w\}$ contains $0$, with $\min(\mu(0), 0) = 0$, and the set $\mathcal{Z}^* \setminus \{z_w\}$, on which $\min(\mu(z'), 0) = \mu(z')$. So the sum is $\sum_{z' \in \mathcal{Z}^* \setminus \{z_w\}}\mu(z') - \sum_{z \in \mathcal{Z}^*}\mu(z) = -\mu(z_w)$. $\square$

**Proposition 9.90.5 (the Taylor bound).** Let $y \in V \setminus \{0\}$ and $H = H_y$.

1. $\nu(H^{[i]}(b)) \ge \nu(y) - i\chi_{n-1}$ for every $i \ge 0$.
2. Let $\pi \in U^\times$ with $\nu(\pi) \ge \chi_{n-1}$. Then $\nu(h_i(y)) \ge \nu(y)$ for every $i$, and $h_i(y) = E_iy + r_i$ with $\nu(r_i) \ge \nu(y) + \nu(\pi) - \chi_{n-1}$.

Status: a result of this project from the h1b research notes, checked by the referee report on them, which found it correct. It rests on (Uni), that is, Proposition 9.86.9, part 5, on Theorem 9.87.9, Proposition 9.90.3 and Lemma 9.90.4.

This statement is not in Lean.

*Proof.* 2. For $w \ne 0$ we have $\nu(z_w) = \nu(P(w)) - \nu(\pi) \le \chi_{n-1} - \nu(\pi) \le 0$ (Theorem 9.87.9, part 4). Lemma 9.90.4 with $K = \mathbb{M}$ and $\mu = \nu$ shows that each coefficient of $u(Y - z_w)$ has a value at least $\nu(\pi) - \nu(P(w)) \ge \nu(\pi) - \chi_{n-1}$ for $w \ne 0$. For $w = 0$ the coefficients are the $E_i$, and they have values at least $0$. By (Uni), $\nu(\tau_w(y)) = \nu(y)$. Proposition 9.90.3, part 1, now gives $h_i(y) = E_iy + r_i$ with $r_i = \sum_{w \ne 0}\tau_w(y)[Y^i]u(Y - z_w)$ and the stated bounds.

1. Take $w_* \in W^{(n-1)}$ and put $\pi_* = P(w_*)$. Then $\nu(\pi_*) = \chi_{n-1} \ge \nu(P(w))$ for all $w \ne 0$ (Theorem 9.87.9, parts 2 and 4). Proposition 9.90.3, part 1, holds for $\pi_* \in \mathbb{M}^\times$. The proof of part 2 above used only Proposition 9.90.3, part 1, and $\nu(\pi) \ge \chi_{n-1}$, not $\pi \in U$. So it gives $\nu(H^{[i]}(b)\pi_*^i) \ge \nu(y)$, that is, $\nu(H^{[i]}(b)) \ge \nu(y) - i\chi_{n-1}$. $\square$

Part 1 is the exact form of Remark 9.87.24, item 2. By (Uni) the minimum of the conjugate values $\nu_w(y)$ that appears there is $\nu(y)$, and there are no small terms.

So for a fine $\pi$ and the canonical representatives $H_y$, every scaled Taylor coefficient that Corollary 9.87.19 asks to lie in $R_V$ has a value at least $\nu(y)$, which is at least $0$ when $y \in R_V$. For the canonical representatives the Taylor conditions never fail for reasons of value. They are conditions on the ring $R_V$, not on $\nu$. This needs the degree bound $\deg H < N$. Let $c \in R_V \cap U$ and $d \in U^\times$, and put $H = c + \Phi/d$. Then $H(b) = c$, but $H^{[1]}(b)\pi = \Delta_n\pi/d$, and this has a negative value when $\nu(d) > \nu(\Delta_n\pi)$ (Exercise 3).

For $H = X - c$ with $c \in U$, part 1 at $i = 1$ gives $0 \ge \nu(b - c) - \chi_{n-1}$. Proposition 9.90.13 sharpens this to $\nu(b - c) \le \chi_1$.

### Part C. Quasi-finite states and (H1b)

The lift $L(y)$ lies in $T$ when its Taylor coefficients $h_i(y)$ lie in $R_V$. The next proposition shows that integrality over a ring of $U$ passes from $y$ to all the $h_i(y)$. This is what turns (H1b) into a condition on $R_V$ alone.

**Proposition 9.90.6 (integral lifting).** Let $\pi \in U^\times$, and let $C \subseteq U$ be a subring that contains all $E_i$. Let $C'$ be the integral closure of $C$ in $V$. Then $h_i(C') \subseteq C'$ for all $i$, and $L(C') \subseteq C'[\omega]$.

Status: a result of this project from the h1b research notes, checked by the referee report on them, which found it correct after its repairs. We use its repair R1 in the note after the proof. It rests on Proposition 9.90.3, Lemma 9.90.4 and [AM69, Theorem 5.21 and Corollary 5.22].

This statement is not in Lean.

*Proof.* Let $\tilde N$ be a normal closure of $V/U$ inside $\mathbb{M}$. It contains the conjugates $b_w = b + P(w)$, so it contains the $P(w)$ and the $z_w = P(w)/\pi$. Let $y \in C'$, and let $\mu$ be a valuation of $V$ with $\mu \ge 0$ on $C$. Extend $\mu$ to a valuation $\mu''$ of $\tilde N$ [AM69, Theorem 5.21]. Each $\tau_w(y)$ is integral over $C$, since it is a root of the same monic equation over $C$ as $y$. So $\mu''(\tau_w(y)) \ge 0$. Next,
$$Y^{N-1}u(1/Y) = \prod_{z \in \mathcal{Z}^*}(Y - 1/z) = \sum_iE_iY^{N-1-i}$$
is monic, since $E_0 = 1$, and its coefficients lie in $C$. So each $1/z$ with $z \in \mathcal{Z}^*$ is integral over $C$, $\mu''(1/z) \ge 0$, and $\mu''(z) \le 0$. Lemma 9.90.4 with $K = \tilde N$ and $\mu''$ shows that the coefficients of every $u(Y - z_w)$ have $\mu''$-values at least $0$. By Proposition 9.90.3, part 1, $\mu''(h_i(y)) \ge 0$, that is, $\mu(h_i(y)) \ge 0$, since $h_i(y) \in V$. This holds for each valuation $\mu$ of $V$ with $\mu \ge 0$ on $C$. The intersection of the valuation rings of $V$ that contain $C$ is $C'$ [AM69, Corollary 5.22]. So $h_i(y) \in C'$. The last claim follows from Proposition 9.90.3, part 2. $\square$

If $E_i \in C \subseteq \mathcal{O}_\nu$, then $\nu(E_i) \ge 0$ for all $i$. The proof shows that then $\nu(1/z) \ge 0$ for all $z \in \mathcal{Z}^*$, that is, $\nu(\pi) \ge \chi_{n-1}$. This is the inequality of a fine pair. It does not give $\pi \in K_0$, so it does not make a special state fine in the sense of Definition 9.87.13.

**Theorem 9.90.7 (quasi-finite states satisfy (H1b)).** Let $(R_V, \pi)$ be a fine pair of level $n$. Suppose that $R_V = (C')_{\mathfrak n}$ for a subring $C \subseteq U$ that contains all $E_i$, where $C'$ is the integral closure of $C$ in $V$ and $\mathfrak n$ is a prime of $C'$. Then $\rho(T \cap F) = R_V$, and $T$ is isolated.

Status: a result of this project from the h1b research notes, checked by the referee report on them, which found it correct after its repairs. We use its repairs R1 and R2: the theorem is stated for fine pairs, and the proof of isolation does not assume that $T$ solves a problem. It rests on Lemma 9.87.15, Proposition 9.87.16, Theorem 9.87.5, the proof of Theorem 9.87.18 and Proposition 9.90.6.

This statement is not in Lean.

*Proof.* The residue map sends $T$ into $R_V$, so $\rho(T \cap F) \subseteq R_V$. Let $x \in R_V$, and write $x = a/s$ with $a, s \in C'$ and $s \notin \mathfrak n$. By Proposition 9.90.6, $L(a)$ and $L(s)$ are polynomials in $\omega$ with coefficients in $C' \subseteq R_V$, so they lie in $T$ (Lemma 9.87.15). They lie in $F$, since $L(y) = H_y(t_1)$ with $H_y \in U[X]$. By Lemma 9.87.15, $\rho(L(a)) = a$ and $\rho(L(s)) = s$. The map $\rho$ is surjective with kernel $\omega T \subseteq \mathfrak{m}_T$, so $\rho^{-1}(\mathfrak{m}_{R_V})$ is a maximal ideal of $T$, and it is $\mathfrak{m}_T$. The element $s$ is a unit of $R_V$, so $L(s) \notin \mathfrak{m}_T$, and $L(s)$ is a unit of $T$. Hence $L(a)/L(s) \in T \cap F$, and $\rho(L(a)/L(s)) = a/s = x$.

Isolation. The ring $R_V = (C')_{\mathfrak n}$ has the fraction field $V$, so $\operatorname{Frac}(C') = V$. The ring $C'$ is integral over $C$, so $V$ is algebraic over $\operatorname{Frac}(C)$. For $v \in U$ there is $c \in C \setminus \{0\}$ such that $cv$ is integral over $C$ (clear the denominators of an equation of $v$ over $\operatorname{Frac}(C)$). So $C' \cap U$ has the fraction field $U$. The field $U$ is finitely generated over $k$, so there is a finitely generated $k$-algebra $C_0 \subseteq C' \cap U$ with fraction field $U$. The element $b$ is algebraic over $U$, so there is $c \in C_0 \setminus \{0\}$ such that $cb$ is integral over $C_0$, hence over $C$, and $cb \in C'$. Then $H_{cb} = cX$, so $L(cb) = ct_1$, and $ct_1 \in T \cap F$ by Proposition 9.90.6. So $C_0[ct_1] \subseteq T \cap F$, and it has the fraction field $F$. So Theorem 9.87.5 applies to $T$, and Theorem 9.87.18 holds for this fine pair (the Setting). Its implication (d) $\Rightarrow$ (a) shows that $T$ is isolated. $\square$

So (H1b) holds as soon as $R_V$ is integral over a subring of $U$ that contains the $E_i$, up to localization. The next definition states this as a property of $R_V$ that does not mention $t_1$.

**Definition 9.90.8 (the condition (QF)).** A fine pair $(R_V, \pi)$ satisfies (QF) if there is a local ring $A$ of $U$, that is, a local domain with fraction field $U$ that is essentially of finite type over $k$, such that $E_i \in A \subseteq R_V$ for all $i$, and $\mathfrak{m}_AR_V$ is $\mathfrak{m}_{R_V}$-primary.

Status: a definition of this project from the h1b research notes, checked by the referee report on them, which found it correct after its repairs. We use its repair R2: $A$ has the fraction field $U$.

This statement is not in Lean.

**Corollary 9.90.9 (the quasi-finite form).** Let $(R_V, \pi)$ be a fine pair that satisfies (QF) with the ring $A$. Then $R_V = (A')_{\mathfrak n}$, where $A'$ is the integral closure of $A$ in $V$ and $\mathfrak n = \mathfrak{m}_{R_V} \cap A'$. Hence (H1b) holds, that is, $\rho(T \cap F) = R_V$, and $T$ is isolated.

Status: a result of this project from the h1b research notes, checked by the referee report on them, which found it correct after its repairs. We use its repair R2. It rests on Theorem 9.90.7 and [Stacks, Tag 00Q9].

This statement is not in Lean.

*Proof.* The ring $R_V$ is essentially of finite type over $k$, so $R_V = (B_0)_{\mathfrak{q}_0}$ for a finitely generated $k$-algebra $B_0 \subseteq R_V$ and a prime $\mathfrak{q}_0$ of $B_0$. Put $B = A[B_0] \subseteq R_V$, a finitely generated $A$-algebra, and $\mathfrak{q} = \mathfrak{m}_{R_V} \cap B$. Then $B_{\mathfrak q} = R_V$. Indeed, the elements of $B \setminus \mathfrak q$ are units of $R_V$, so $B_{\mathfrak q} \subseteq R_V$, and $R_V = (B_0)_{\mathfrak{q}_0} \subseteq B_{\mathfrak q}$. The ideal $\mathfrak{m}_AR_V$ is proper, so $\mathfrak{m}_A \subseteq \mathfrak{m}_{R_V} \cap B = \mathfrak q$, and $\mathfrak q \cap A = \mathfrak{m}_A$. The fibre ring $B_{\mathfrak q}/\mathfrak{m}_AB_{\mathfrak q} = R_V/\mathfrak{m}_AR_V$ is artinian, and both residue fields are $k$. So $A \to B$ is quasi-finite at $\mathfrak q$. Let $S'$ be the integral closure of $A$ in $B$. By Zariski's Main Theorem [Stacks, Tag 00Q9] there is $g \in S' \setminus \mathfrak q$ with $S'_g = B_g$. Hence $R_V = B_{\mathfrak q} = (S')_{\mathfrak q \cap S'}$. Now $S' \subseteq A' \subseteq R_V$. The second inclusion holds because $R_V$ is regular, hence normal, and contains $A$. The elements of $S' \setminus \mathfrak q$ lie in $A' \setminus \mathfrak n$. So $R_V = (S')_{\mathfrak q \cap S'} \subseteq (A')_{\mathfrak n} \subseteq R_V$. Theorem 9.90.7 with $C = A$ finishes the proof. $\square$

**Remark 9.90.10 (on the condition (QF)).**

1. Let $A$ be as in (QF). Then $A \to R_V$ is never unramified, that is, $\mathfrak{m}_AR_V \ne \mathfrak{m}_{R_V}$. Indeed, $A \subseteq R_V \cap U$ contains a finitely generated $k$-algebra with fraction field $U$, so Proposition 9.87.20 says that $\mathfrak{m}_{R_V}$ is not generated by elements of $U$, and the generators of $\mathfrak{m}_A$ lie in $U$. So (QF) does not contradict Proposition 9.87.20: it asks only that $\mathfrak{m}_AR_V$ be $\mathfrak{m}_{R_V}$-primary. The proved reason for the ramification is Proposition 9.87.20. As a comment, one may see it as a trace of the defect of $V/U$ (Proposition 9.86.9, part 5), but we do not use this.
2. By Lemma 9.90.1, part 4, the condition $E_i \in A$ says that $\ell_j\pi^{p^j - 1}/\ell_0 \in A$ for all $j$. Replacing $\pi$ by $\pi a$ with $a \in A$ replaces $E_{p^j - 1}$ by $a^{p^j - 1}E_{p^j - 1}$, since $E_i$ is homogeneous of degree $i$ in $\pi$. So enlarging $\pi$ inside the window by a factor in $A$ keeps the $E_i$ in $A$.
3. Conversely, let $R_V = (C')_{\mathfrak n}$ as in Theorem 9.90.7, with $C$ finitely generated over $k$. Let $C''$ be the integral closure of $C$ in $U$. As in the proof of Theorem 9.90.7, $U$ is algebraic over $\operatorname{Frac}(C)$, hence finite over it, and $C''$ has the fraction field $U$. By the finiteness of the integral closure [Eis95, Corollary 13.13], $C''$ and $C'$ are finite $C$-modules. Put $\mathfrak p = \mathfrak n \cap C''$ and $A = C''_{\mathfrak p}$. Then $A$ is a local ring of $U$, it contains the $E_i$, and $A \subseteq R_V$. The ring $R_V/\mathfrak{m}_AR_V$ is a localization of the finite algebra $C' \otimes_{C''}\kappa(\mathfrak p)$ over the field $\kappa(\mathfrak p)$, so it is artinian, and $\mathfrak{m}_AR_V$ is $\mathfrak{m}_{R_V}$-primary. So (QF) holds. Hence Theorem 9.90.7 for finitely generated $C$ and Corollary 9.90.9 have the same scope.
4. Whether (H1b) forces (QF) is open (Question 9.90.30). Section 9.92 does not need it: it proves (QF) directly for the chart states (Proposition 9.92.3).

Status: a remark of this project from the h1b research notes, checked by the referee report on them, which found it correct after its repairs. We use its repairs R6 in item 1 and R7 in item 3. It rests on Proposition 9.87.20, Lemma 9.90.1 and [Eis95, Corollary 13.13].

This statement is not in Lean.

The condition (QF) asks for a ring $A$. The next proposition removes $A$ from the statement. It says that (QF) is the existence of a system of parameters of $R_V$ in $U$. We recall that a system of parameters of a local ring $R$ of dimension $d$ is a set of $d$ elements of $\mathfrak{m}_R$ that generate an $\mathfrak{m}_R$-primary ideal [Mat, Section 14].

**Proposition 9.90.11 (a reformulation of (QF)).** Let $(R_V, \pi)$ be a fine pair such that $R_V \cap U$ contains a finitely generated $k$-algebra with fraction field $U$. Let $d = \dim R_V$.

1. (QF) holds if and only if there are finitely many elements $a_1, \dots, a_r \in U \cap \mathfrak{m}_{R_V}$ that generate an $\mathfrak{m}_{R_V}$-primary ideal of $R_V$.
2. If $a_1, \dots, a_r$ are as in part 1, then some $d$ linear combinations of them with coefficients in $k$ form a system of parameters of $R_V$.

So (QF) holds if and only if $R_V$ has a system of parameters that consists of elements of $U$.

Status: a result of this project from the h1b research notes, checked by the referee report on them, which found it correct after its repairs. We use its repair R9: part 2 gives a system of parameters in the usual sense. It rests on Corollary 9.90.9, Proposition 9.87.20 and the paragraph after it, and [Mat, Section 14].

This statement is not in Lean.

*Proof.* 1. If (QF) holds with $A$, then $\mathfrak{m}_A$ is finitely generated, its generators lie in $U \cap \mathfrak{m}_{R_V}$, and they generate $\mathfrak{m}_AR_V$. Conversely, let $a_1, \dots, a_r$ be as in part 1. Let $\eta_1, \dots, \eta_m \in R_V \cap U$ generate a $k$-algebra with fraction field $U$. Put $B = k[a_1, \dots, a_r, \eta_1, \dots, \eta_m, E_1, \dots, E_{N-1}] \subseteq R_V \cap U$, $\mathfrak q = \mathfrak{m}_{R_V} \cap B$ and $A = B_{\mathfrak q}$. Then $A \subseteq R_V$, $A$ is a local ring of $U$, and it contains the $E_i$. Also $\mathfrak{m}_{R_V} \supseteq \mathfrak{m}_AR_V \supseteq (a_1, \dots, a_r)R_V$, so $\mathfrak{m}_AR_V$ is $\mathfrak{m}_{R_V}$-primary.

2. Put $I = (a_1, \dots, a_r)R_V$ and $R = R_V$. We show by induction on $j$, for $0 \le j \le d$, that there are $k$-linear combinations $c_1, \dots, c_j$ of the $a_i$ with $\dim R/(c_1, \dots, c_j) \le d - j$. For $j = 0$ this is clear. Let $j < d$, and let $\mathfrak{P}_1, \dots, \mathfrak{P}_s$ be the minimal primes $\mathfrak P$ of $(c_1, \dots, c_j)$ with $\dim R/\mathfrak P = d - j$. If there are none, any $c_{j+1}$ works. No $\mathfrak{P}_l$ contains $I$, since $I$ is $\mathfrak{m}_R$-primary and $\dim R/\mathfrak{P}_l > 0$. For each $l$, the set of the vectors $(\gamma_1, \dots, \gamma_r) \in k^r$ with $\sum_i\gamma_ia_i \in \mathfrak{P}_l$ is a $k$-subspace of $k^r$, and it is proper, since some $a_i$ is not in $\mathfrak{P}_l$. The field $k$ is algebraically closed, hence infinite, and a vector space over an infinite field is not a finite union of proper subspaces. So we can choose $\gamma$ outside all of these subspaces and put $c_{j+1} = \sum_i\gamma_ia_i$. Each prime $\mathfrak Q \supseteq (c_1, \dots, c_{j+1})$ contains a minimal prime $\mathfrak P$ of $(c_1, \dots, c_j)$. If $\dim R/\mathfrak P = d - j$, then $\mathfrak P \ne \mathfrak Q$ because $c_{j+1} \notin \mathfrak P$, so $\dim R/\mathfrak Q < d - j$. Otherwise $\dim R/\mathfrak Q \le \dim R/\mathfrak P < d - j$. So $\dim R/(c_1, \dots, c_{j+1}) \le d - j - 1$. For $j = d$ we get $d$ elements $c_1, \dots, c_d \in U \cap \mathfrak{m}_R$ with $\dim R/(c_1, \dots, c_d) = 0$. They form a system of parameters [Mat, Section 14]. The last sentence of the proposition follows from parts 1 and 2. $\square$

Compare Proposition 9.87.20. It says that a ring $R_V$ as above never has a regular system of parameters in $U$. Proposition 9.90.11 says that a system of parameters in $U$, not necessarily regular, is enough for (H1b). So for these rings the open part of (H1b), through this route, lies exactly between the two kinds of systems of parameters.

### Part D. One-element problems

The problems used as tests in Sections 9.86 and 9.87 have the set $\mathcal{P} = \{X\}$. We show that they are solved inside $F_{ex}$, without special states. So they test only the route through special states. We also bound the distance of $t_1$ from $U$.

**Proposition 9.90.12 (one-element problems are solved in $F_{ex}$).** Let $(A_0, D_0, \Sigma)$ be a problem of $F_{ex}$. Let $y \in F$ with $F = U(y)$, and suppose that every element of $\Sigma'$ lies in $U^\times \cdot y^{\mathbb{Z}}$. Then a state of $F_{ex}$ solves the problem. In particular this holds if every element of $\Sigma'$ lies in $U^\times \cdot (t_1 - c)^{\mathbb{Z}}$ for one $c \in U$.

Status: a result of this project from the h1b research notes, checked by the referee report on them, which found it correct. It rests on M($U$) (Theorem 3.48.7, as in the paragraph At $F_{ex}$ after Setting 9.85.11), Setting 9.71.6, Lemma 3.45.17, the rules (U), (C) and (D), and Step 6 of the proof of Lemma 3.45.8.

This statement is not in Lean.

*Proof.* The field $F = U(y)$ has transcendence degree $1$ over $U$, so $y$ is transcendental over $U$. Its value $\gamma = \nu(y)$ lies in the value group $\Gamma$ of $F$ (the paragraph At $F_{ex}$ after Setting 9.85.11), so $u_0 = t^\gamma$ lies in $K_0 \subseteq U$ (Setting 9.71.6). The residue field of $F$ is $k$, so there is $c' \in k^\times$ with $\nu(y/u_0 - c') > 0$. Put $w = y/u_0 - c'$. Then $\nu(w) > 0$, $F = U(w)$, and $w$ is transcendental over $U$. For $s \in \Sigma'$ write $s = a_sy^{e_s}$ with $a_s \in U^\times$ and $e_s \in \mathbb{Z}$. Then
$$s = (a_su_0^{e_s})\,(c' + w)^{e_s}.$$
M($U$) holds. So there is a state $(R_U, D_U)$ of $U$ in which every element of the finite set $\Sigma_U = \{a_su_0^{e_s} : s \in \Sigma'\}$ is a monomial and $\Sigma_U$ is totally ordered by divisibility. Lemma 3.45.17, with $E = U$ and the one element $w$, shows that $R' = R_U[w]_{(\mathfrak m, w)}$ gives a state $(R', D_U)$ of $F$, with $R_U^\times \subseteq R'^\times$ and with comparability preserved. The element $c' + w$ lies in $R'$ and has the value $0$, so it is a unit of $R'$ by rule (U). By rule (D), each $a_su_0^{e_s}$ is a monomial of $(R', D_U)$, so each $s \in \Sigma'$ is a monomial of $(R', D_U)$. For $s, s' \in \Sigma'$ the quotient $s'/s$ is $(a_{s'}u_0^{e_{s'}})/(a_su_0^{e_s})$ times a unit of $R'$. So $\Sigma'$ is totally ordered by divisibility in $R'$. The rest is the argument of Step 6 of the proof of Lemma 3.45.8. Each nonzero $g_i$ has $\nu(g_i) \ge 0$ and is comparable with $1 \in \Sigma'$, so $g_i \in R'$ by rule (C). The elements of $k[g_1, \dots, g_l]$ outside the center of $\nu$ have the value $0$, so they are units of $R'$ by rule (U). So $A_0 \subseteq R'$. The elements of $D_0$ and of $\Sigma$ lie in $\Sigma'$. So $(R', D_U)$ solves the problem. For $y = t_1 - c$ we have $F = U(t_1) = U(t_1 - c)$. $\square$

If every polynomial in $\mathcal{P}$ is of the form $aX^e$ with $a \in U^\times$, then every element of $\Sigma'$ lies in $U^\times \cdot t_1^{\mathbb{Z}}$. This covers the problems with $\mathcal{P} = \{X\}$ of the worked examples of Sections 9.86 and 9.87, and the problem of The next step of Section 9.87. So these problems are solved by states of $F_{ex}$, and they are not candidates for a problem that no state of $F_{ex}$ solves. They still test whether a special state can be isolated with good parameters.

**Proposition 9.90.13 (the distance of $t_1$ from $U$).** For every $c \in U$ and every $n \ge 2$,
$$\nu(t_1 - c) = \nu(b_n - c) \le \chi_1.$$

Status: a result of this project from the h1b research notes, checked by the referee report on them, which found it correct. It rests on (Uni) and Theorem 9.87.9.

This statement is not in Lean.

*Proof.* By Theorem 9.87.9, parts 2 and 4, there is $w \in W^{(1)}$, and $\nu(P(w)) = \chi_1$. Since $c \in U$, we have $\tau_w(b - c) = b - c + P(w)$, and (Uni) gives $\nu(b - c + P(w)) = \nu(b - c)$. If $\nu(b - c) > \chi_1$, then $\nu(b - c + P(w)) = \chi_1 < \nu(b - c)$, a contradiction. So $\nu(b - c) \le \chi_1$. Finally $\nu(t_1 - b) > \chi_{n-1} \ge \chi_1$ (Theorem 9.87.9, part 3), so $\nu(t_1 - c) = \nu(b - c)$. $\square$

So the number $\delta_2 = \sup_{c \in U}\nu(t_1 - c)$ of the Setting of Section 9.89 satisfies $\delta_2 \le \chi_1$, and the value $\nu(b_n - c)$ does not depend on $n \ge 2$. At the smallest choice, $\chi_1 < 1.1297 < 2$.

**Corollary 9.90.14 (the window for one-element problems).** Let $c \in U$, and let $\mathcal{P}$ consist of polynomials $a(X - c)^e$ with $a \in U^\times$ and $e \ge 0$, at least one with $e \ge 1$. Then $\lambda = \nu(t_1 - c) \le \chi_1$, and $\gamma_0 = \lambda$ has the property of Step 2: if $\nu(t_1 - b) > \lambda$, then $\nu(P^{[i]}(b)) = \beta_{P,i}$ and $P^{[i]}(b) \ne 0$ for all $P \in \mathcal{P}$ and $i$ with $P^{[i]} \ne 0$. At the level $2$ of the smallest choice, $\pi = x_1^2$ lies in the window $[\max(\lambda, \chi_1), \nu(t_1 - b_2))$.

Status: a result of this project from the h1b research notes, checked by the referee report on them, which found it correct. It rests on Step 2 of the proof of Theorem 9.85.14 and Proposition 9.90.13.

This statement is not in Lean.

*Proof.* For $P = a(X - c)^e$ we have $P^{[i]} = a\binom{e}{i}(X - c)^{e-i}$. Whenever $P^{[i]} \ne 0$, we get $\beta_{P,0} - \beta_{P,i} = i\nu(t_1 - c)$. Let $e \ge 1$, and let $p^v$ be the largest power of $p$ that divides $e$. Then $\binom{e}{p^v}$ is not divisible by $p$ (Lucas), so a pair $(P, i)$ with $i \ge 1$ and $P^{[i]} \ne 0$ exists, and $\lambda = \nu(t_1 - c)$. Proposition 9.90.13 gives $\lambda \le \chi_1$. Now let $\nu(t_1 - b) > \lambda$. Write $b - c = (t_1 - c)(1 + \delta)$ with $\delta = -(t_1 - b)/(t_1 - c)$, so $\nu(\delta) > 0$. Then
$$P^{[i]}(b) - P^{[i]}(t_1) = a\binom{e}{i}(t_1 - c)^{e-i}\big((1 + \delta)^{e-i} - 1\big),$$
and this is $0$ or has a value larger than $\beta_{P,i}$. This is the property that Step 2 asks of $\gamma_0$, and it gives $\nu(P^{[i]}(b)) = \beta_{P,i}$ and $P^{[i]}(b) \ne 0$. At the smallest choice, $\lambda \le \chi_1 < 2 < 2 + \theta_2 + \sigma_3 = \nu(t_1 - b_2)$. $\square$

**Remark 9.90.15 (the range of $\lambda$).** Let $(A_0, D_0, \Sigma)$ be a problem of $F_{ex}$, and let $n \ge 2$.

1. If $\nu(t_1 - b_n) > \max(\gamma_0, \lambda)$, then a fine special state of level $n$ with $\pi \in K_0$ solves the problem (Proposition 9.87.14).
2. A special state of level $n$ built as in the Setting of Section 9.87 has $\lambda \le \nu(\pi) < \nu(t_1 - b_n)$, it is fine only if $\chi_{n-1} \le \nu(\pi)$, and Lemma 9.85.12 needs its hypothesis 2: $\nu(P^{[i]}(b_n)) + i\nu(\pi) \ge \nu(P(b_n))$ for $P \in \mathcal{P}$ and $i \ge 1$ with $P^{[i]}(b_n) \ne 0$. These are necessary conditions on $\pi$. We state no converse in terms of $\gamma_0$: $\gamma_0$ is any number with the property of Step 2, so it is not an invariant of the problem.
3. The number $\lambda$ is not bounded. Let $\Phi_n \in \mathcal{P}$. Then $\Phi_n^{[1]} = \Delta_n$ is constant (Lemma 9.90.1, part 2), and Proposition 9.86.9, part 3, gives $\beta_{\Phi_n,0} - \beta_{\Phi_n,1} = \nu(\Phi_n(t_1)) - \nu(\Delta_n) = \nu(t_1 - b_n)$. So $\lambda \ge \nu(t_1 - b_n)$, the window of item 2 is empty, and the level $n$ cannot be used for this problem. A higher level must be used, as in Theorem 9.86.15.

Status: a remark of this project from the h1b research notes, checked by the referee report on them, which found it correct after its repairs. We use its repair R4: we state the sufficient condition and the necessary conditions separately, and we give no condition in terms of $\gamma_0$ that is both. It rests on Proposition 9.87.14, Lemma 9.85.12, Proposition 9.86.9, part 3, and Lemma 9.90.1.

This statement is not in Lean.

### Part E. (H1c) and the group $\Lambda$

Condition (H1c) asks that each parameter of $R_V$ be, up to a unit of $T$, an element of $F$ (Proposition 9.87.21). Lemma 9.85.12 gives such elements for free: each $P(b)$ with $P \in \mathcal{P}$ is a unit of $T$ times $P(t_1) \in F$. In this part $(T, D_V)$ is a special state of level $n$ built by Steps 1 to 4 of the proof of Theorem 9.85.14, with $\pi \in U^\times$ and $T = R_V[\omega]_{(\mathfrak m, \omega)}$.

**Definition 9.90.16 (the group $\Lambda$).** $\Lambda$ is the subgroup of $G_n^\times$ generated by $U^\times$, $R_V^\times$ and the elements $P(b)$ with $P \in \mathcal{P}$.

Status: a definition of this project from the h1b research notes, checked by the referee report on them, which found it correct. The group $\Lambda$ depends on $R_V$, so on the output of M($V_n$).

This statement is not in Lean.

**Proposition 9.90.17 ((H1c) for parameters in $\Lambda$).**

1. $\Lambda \subseteq T^\times \cdot F^\times$.
2. $s_V \in \Lambda$ for every $s \in \Sigma'$.
3. Let $H \in U[X]$ with $H(b) \ne 0$ and $H^{[i]}(b)\pi^i/H(b) \in R_V$ for all $i \ge 1$. Then $H(b) \in T^\times \cdot F^\times$.
4. Let $T$ be isolated, and let $d \in D_V$ lie in $T^\times \cdot F^\times$, for instance $d \in \Lambda$ or $d = H(b)$ as in part 3. Then $d$ satisfies (H1c): $dT$ is the only height one prime of $T$ over $dT \cap (T \cap F)$.
5. If $X - c \in \mathcal{P}$ for some $c \in U$, then $\pi/(b - c) \in R_V$. So $b - c$ divides $\pi$ in $R_V$, and $b - c \in \Lambda$.

Status: a result of this project from the h1b research notes, checked by the referee report on them, which found it correct. It rests on Lemma 9.85.12, Step 3 of the proof of Theorem 9.85.14, rule (D), Lemma 9.87.15 and Proposition 9.87.21.

This statement is not in Lean.

*Proof.* 1. We have $U^\times \subseteq F^\times$. The inclusion $R_V \subseteq T$ is local and both rings are dominated by $\nu$, so $R_V^\times \subseteq T^\times$ (rule (D)). For $P \in \mathcal{P}$, Lemma 9.85.12 gives $P(t_1) = P(b)u_P$ with $u_P \in T^\times$. Here $P(t_1) \in F^\times$, since $P \ne 0$ has coefficients in $U$ and $t_1$ is transcendental over $U$. So $P(b) = P(t_1)u_P^{-1}$. The set $T^\times \cdot F^\times$ is a group.

2. $s_V = P_s(b)/Q_s(b)$ with $P_s, Q_s \in \mathcal{P}$.

3. By Lemma 9.87.15,
$$H(t_1) = H(b)\Big(1 + \sum_{i \ge 1}\frac{H^{[i]}(b)\pi^i}{H(b)}\omega^i\Big),$$
and the bracket lies in $1 + \omega T \subseteq T^\times$. Also $H(t_1) \in F^\times$.

4. This is Proposition 9.87.21.

5. For $P = X - c$ we have $P^{[1]} = 1$ and $c_{P,1} = \pi/(b - c)$. By Step 3 of the proof of Theorem 9.85.14, $c_{P,1} \in R_V$. Also $b - c = P(b) \in \Lambda$. $\square$

The group $\Lambda$ is not contained in $R_V^\times \cdot U$ in general. At a monogenic state with $X - c \in \mathcal{P}$, the element $b - c$ lies in $\Lambda$ but not in $R_V^\times \cdot U$ (Proposition 9.90.26, part 1). So Proposition 9.90.17 goes beyond the inclusion $D_V \subseteq R_V^\times \cdot U$, which Proposition 9.87.20 excludes for a full regular system of parameters.

**Lemma 9.90.18 (roots).** Let $(F, \nu)$ be a valued function field over $k$ and $G \in \operatorname{Ext}(F)$. Let $T$ be an isolated regular local ring of $G$, let $d$ be a regular parameter of $T$, and let $e \ge 1$. If $d^e \in T^\times \cdot F$, then $d \in T^\times \cdot F$.

Status: a result of this project from the h1b research notes, checked by the referee report on them, which found it correct. It rests on Proposition 9.87.21 and [Mat, Theorem 20.3].

This statement is not in Lean.

*Proof.* Put $S = T \cap F$. By Proposition 9.87.21, $dT \cap S = fS$ for a prime element $f$ of $S$, and $fT = dq_1 \cdots q_sT$, where $q_1T, \dots, q_sT$ are the height one primes of $T$ over $fS$ other than $dT$. Write $d^e = vf'$ with $v \in T^\times$ and $f' \in F$. Then $f' = v^{-1}d^e$ lies in $T \cap F = S$ and in $dT$, so $f' \in fS$. Suppose that $s \ge 1$. Then $q_1$ divides $f$ in $T$, hence it divides $f'$ and $d^e$. The ring $T$ is factorial [Mat, Theorem 20.3], and $q_1$ is a prime element of $T$, so $q_1$ divides $d$. Then $dT \subseteq q_1T$, and both are primes of height one, so $dT = q_1T$, a contradiction. So $s = 0$, and $d \in T^\times \cdot F$ by Proposition 9.87.21. $\square$

Lemma 9.90.18 does not extend to products of several parameters. In Example 9.87.22 both $d$ and $d''$ are regular parameters, $d''T$ is a second height one prime over $dT \cap S$, and $d \notin T^\times \cdot F$.

The next theorem combines (QF) with Proposition 9.90.17. It is a form of Corollary 9.87.23 in which (H1b) is replaced by (QF), and (H1c) is asked only for the parameters that the problem uses.

**Theorem 9.90.19 (conditional M($F_{ex}$)).** Suppose that every problem $(A_0, D_0, \Sigma)$ of $F_{ex}$ has a level $n \ge 2$, a fine $\pi \in K_0$ in the window of Proposition 9.87.14, and a state $(R_V, D_V)$ of $V_n$ as in Step 3 of the proof of Theorem 9.85.14, with these properties. Each $s_V$ for $s \in \Sigma'$, each $c_{P,i}$ and each nonzero $E_i$ is a monomial of $(R_V, D_V)$, these elements are totally ordered by divisibility in $R_V$, and the $c_{P,i}$ and the $E_i$ lie in $R_V$. The ring $R_V \cap U$ contains a finitely generated $k$-algebra with fraction field $U$. And, with $T = R_V[\omega]_{(\mathfrak m, \omega)}$:

- (i) the fine pair $(R_V, \pi)$ satisfies (QF), that is, $R_V$ has a system of parameters in $U$ (Proposition 9.90.11);
- (ii) every $d \in D_V$ that occurs with a nonzero exponent in some element of $D_0 \cup \Sigma$, written as a monomial of $(T, D_V)$, lies in $T^\times \cdot F$.

Then M($F_{ex}$) holds, and SD($G_n/F_{ex}$) holds for every $n \ge 2$.

Status: a result of this project from the h1b research notes, checked by the referee report on them, which found it correct after its repairs. We use its repair R3: the exponents in (ii) are nonzero, not positive; the hypothesis on $R_V \cap U$ is added; and the last step is the proof of Corollary 9.87.23, applied to a smaller parameter set. It is a conditional statement. Its hypotheses were not known to hold for any problem when this section was written. For $m = 2$ they hold for every problem (Section 9.92, the paragraph after Theorem 9.92.5). It uses a level for each problem, and it does not use the degree reduction of Section 9.89. It rests on Corollary 9.90.9, Proposition 9.90.11, the remark after Proposition 9.87.21, Proposition 9.87.21, the proof of Corollary 9.87.23, Proposition 9.86.8, part 3, (T6) and Proposition 9.86.6, part 2.

This statement is not in Lean.

*Proof.* Let $(A_0, D_0, \Sigma)$ be a problem of $F_{ex}$, with $n$, $\pi$ and $(R_V, D_V)$ as in the hypothesis. Steps 3 and 4 of the proof of Theorem 9.85.14 show that $(T, D_V)$ is a fine special state that solves the problem (Proposition 9.87.14). The pair $(R_V, \pi)$ is a fine pair, so by (i) and Corollary 9.90.9, $T$ is isolated. Let $D'_V$ be the set of the $d \in D_V$ that occur with a nonzero exponent in some element of $D_0 \cup \Sigma$, written as a monomial of $(T, D_V)$. By the remark after Proposition 9.87.21, $(T, D'_V)$ is a state of $G_n$ that solves the problem. By (ii), $D'_V \subseteq T^\times \cdot F$. Now we follow the proof of Corollary 9.87.23 for the state $(T, D'_V)$. Each $d \in D'_V$ is $d = u_df_d$ with $u_d \in T^\times$ and $f_d \in F$. The ring $T$ is isolated, so Proposition 9.86.8, part 3, gives a state of $F_{ex}$ with the parameters $f_d$ that solves the same problems as $(T, D'_V)$, in particular $(A_0, D_0, \Sigma)$. The field $F_{ex}$ has a state by (T6). So M($F_{ex}$) holds, and Proposition 9.86.6, part 2, gives SD($G_n/F_{ex}$) for every $n \ge 2$. $\square$

The exponents in (ii) can be read on $R_V$. For $s \in \Sigma'$ we have $s = s_V\,u_{P_s}/u_{Q_s}$ with units $u_{P_s}, u_{Q_s}$ of $T$ (Step 4 of the proof of Theorem 9.85.14), so $s$ and $s_V$ have the same exponents. Condition (ii) holds for $d$ if $d \in \Lambda$, or if $d^e \in \Lambda \cdot T^\times$ for some $e \ge 1$, by Proposition 9.90.17, part 1, and Lemma 9.90.18. The elements of $D_V$ are regular parameters of $R_V$, hence of $T$, so Lemma 9.90.18 applies.

**Question 9.90.20 (the hypotheses of Theorem 9.90.19).** For every problem of $F_{ex}$, are there a level $n$, a fine $\pi \in K_0$ and a state $(R_V, D_V)$ of $V_n$ as in Step 3 of the proof of Theorem 9.85.14 that satisfy (i) and (ii) of Theorem 9.90.19?

Status: a question of this project from the h1b research notes, checked by the referee report on them. For $m = 2$ it has a positive answer (Corollary 9.92.7, part 5). For every $m \ge 2$ it has a positive answer relative to Sections 9.87 and 9.90 at a general $m$ (Corollary 9.96.22, part 4, and Remark 9.96.23).

This statement is not in Lean.

The following paragraph is a heuristic, not a proof. The two conditions are of different kinds. Condition (i) is a condition on $R_V$ alone, inside the defect extension $V_n/U$. It mentions $\pi$ only through the $E_i$. Condition (ii) asks how the monomial factorizations that M($V_n$) produces relate to the special elements $P(b)$. We expect that (ii) fails, if at all, at a node as in Example 9.87.22: an element $s_V$ of $\Lambda$ that factors as $d_1d_2$ with $d_1T \cap S = d_2T \cap S$. No such node at $F_{ex}$ is known.

### Part F. Monogenic states

This part tests Parts C and E on the simplest rings $R_V$: those generated over a regular local ring of $U$ by one element $b - c$. For them we can compute everything.

In this part we take $m = 2$, as at the smallest choice, so $\operatorname{trdeg}_kU = 3$. For a general $m$ replace $y_2, y_3$ by $y_2, \dots, y_{m+1}$. We fix $c \in U$ with $\nu(c) > 0$, and put
$$b' = b - c, \qquad \lambda_c = \nu(b') = \nu(t_1 - c), \qquad \beta_c = \mathcal{L}(b') = \beta - \mathcal{L}(c) = -\Phi(c) \in U,$$
using Proposition 9.90.13 and Lemma 9.90.1. Since $\nu(b) = \varepsilon_0 > 0$ and $\nu(c) > 0$, we have $0 < \lambda_c \le \chi_1$. We write $\lambda_c$ and not $\lambda$, because $\lambda$ is the number of Step 2. Put $\tilde\Pi(X) = \mathcal{L}(X)/X = \sum_j\ell_jX^{p^j - 1}$. This is the polynomial $\Pi$ of Lemma 9.87.12, and $\beta_c = b'\tilde\Pi(b')$.

**Definition 9.90.21 (monogenic bases and states).** Let $\pi \in K_0$ with $\chi_{n-1} \le \nu(\pi) < \nu(t_1 - b)$. A monogenic base for $n$, $c$ and $\pi$ is a regular local ring $C$ of $U$, essentially of finite type over $k$, with fraction field $U$ and residue field $k$, dominated by $\nu$, that contains $c$, the $\ell_j$, $\pi$ and the $E_i$, and that has a regular system of parameters $(\beta_c, y_2, y_3)$. The monogenic state over $C$ is the ring $R_V = C[b']$, with $T = R_V[\omega]_{(\mathfrak m, \omega)}$.

Status: a definition of this project from the h1b research notes, checked by the referee report on them, which found it correct after its repairs. We use its repair R8: the value of $b'$ is written $\lambda_c$.

This statement is not in Lean.

**Proposition 9.90.22 (the structure of monogenic states).** Let $C$ be a monogenic base.

1. $C[b'] \cong C[X]/(f)$ with $f = \mathcal{L}(X) - \beta_c = \Phi(X + c)$. It is a free $C$-module of rank $N$. It is local with the maximal ideal $(y_2, y_3, b')$, and its closed fibre over $C$ is $k[X]/(X^N)$.
2. $R_V = C[b']$ is a regular local ring of dimension $3$ with the regular system of parameters $(y_2, y_3, b')$. It is essentially of finite type over $k$, with residue field $k$ and fraction field $V$, and it is dominated by $\nu$. So $(R_V, \pi)$ is a fine pair.
3. $R_V \cap U = C$, $R_V$ is the integral closure of $C$ in $V$, $R_V/b'R_V \cong C/\beta_cC$, and $b'R_V \cap C = \beta_cC$.
4. $\nu(\beta_c) = N\lambda_c$.
5. (H1b) holds for $T$, and $T$ is isolated.
6. $S = T \cap F$ is the localization of $C[t_1, f_\omega]$ at its center $\mathfrak M$. It is regular of dimension $4$, with the regular system of parameters $(y_2, y_3, t_1 - c, f_\omega)$, and
$$S \cong \big(C[t_1, Z]/(g_0)\big)_{\mathfrak M}, \qquad g_0 = \ell_0\pi Z - \Phi(t_1),$$
with a variable $Z$ that maps to $f_\omega$.

Status: a result of this project from the h1b research notes, checked by the referee report on them, which found it correct. It rests on Lemma 9.90.1, Theorem 9.87.18 for fine pairs (the Setting), Proposition 9.87.4, Theorem 9.87.5, Proposition 9.87.16, (Uni), [Mat, Theorem 20.3] and [Stacks, Tag 00Q9].

This statement is not in Lean.

*Proof.* 1. The polynomial $\mathcal{L}$ is additive, so $\mathcal{L}(b') = \mathcal{L}(b) - \mathcal{L}(c) = \beta_c$, and $\Phi(X + c) = \mathcal{L}(X) + \mathcal{L}(c) - \beta = f(X)$. So $f$ is monic of degree $N$ with coefficients in $C$, and it is irreducible over $U$ because $\Phi$ is. Let $h \in C[X]$ with $h(b') = 0$. Divide $h$ by the monic $f$ in $C[X]$: $h = qf + r$ with $r \in C[X]$ of degree less than $N$ and $r(b') = 0$. Since $[V : U] = N$ and $V = U(b')$, we get $r = 0$. So $C[X]/(f) \cong C[b']$, and $C[b']$ is free with the basis $1, b', \dots, b'^{N-1}$. The ring $C[b']$ is integral over $C$, so its maximal ideals lie over $\mathfrak{m}_C$. For $j < e$ the element $\ell_j$ has a positive value (Lemma 9.90.1, part 3), so $\ell_j \in \mathfrak{m}_C$, since $C$ is dominated by $\nu$. Also $\beta_c \in \mathfrak{m}_C$. So $f \equiv X^N$ modulo $\mathfrak{m}_C$, and $C[b']/\mathfrak{m}_CC[b'] \cong k[X]/(X^N)$. So $C[b']$ has the one maximal ideal $(\mathfrak{m}_C, b') = (\beta_c, y_2, y_3, b')$. Since $\beta_c = b'\tilde\Pi(b')$ with $\tilde\Pi \in C[X]$, this ideal is $(y_2, y_3, b')$.

2. The ring $C[b']$ is finite over $C$, so $\dim C[b'] = \dim C = 3$. Its maximal ideal has $3$ generators, so it is regular with the regular system of parameters $(y_2, y_3, b')$. It is finite over $C$, so essentially of finite type over $k$. Its residue field is $k$ by part 1, and its fraction field contains $U$ and $b'$, so it is $V$. It lies in $\mathcal{O}_\nu$, and $y_2$, $y_3$ and $b'$ have positive values, so it is dominated by $\nu$. It contains the $E_i$, and $\pi$ is in the window. So $(R_V, \pi)$ is a fine pair.

3. The map $C \to R_V$ is free, hence faithfully flat, so $IR_V \cap C = I$ for each ideal $I$ of $C$. Let $a = x/s \in U \cap R_V$ with $x, s \in C$ and $s \ne 0$. Then $x \in sR_V \cap C = sC$, so $a \in C$. The ring $R_V$ is regular, hence normal. It is integral over $C$ with fraction field $V$, so it is the integral closure of $C$ in $V$. Next, $R_V/b'R_V \cong C[X]/(f, X) = C/f(0)C = C/\beta_cC$. So the kernel of $C \to R_V/b'R_V$ is $\beta_cC$, that is, $b'R_V \cap C = \beta_cC$.

4. The map $w \mapsto -w$ permutes $W$, and $P(-w) = -P(w)$. So $\beta_c = \mathcal{L}(b') = \prod_w(b' - P(w)) = \prod_w(b' + P(w)) = \prod_w\tau_w(b')$, since $\tau_w(b') = b + P(w) - c$. Each factor has the value $\lambda_c$ by (Uni).

5. The elements $y_2$ and $y_3$ lie in $U \cap T \subseteq F \cap T$, and $t_1 - c = b' + \pi\omega$ lies in $F \cap T$ with $\rho(t_1 - c) = b'$. So $\rho(T \cap F)$ contains the generators $y_2, y_3, b'$ of $\mathfrak{m}_{R_V}$. The ring $T \cap F$ contains $C$ and $t_1$, so it contains a finitely generated $k$-algebra with fraction field $F$. So Theorem 9.87.18 holds for this fine pair (the Setting), and its condition (c) gives (H1b) and the isolation of $T$. Theorem 9.90.7 with $\mathfrak n = \mathfrak{m}_{R_V}$ gives the same, since $R_V = C'$ by part 3.

6. By Lemma 9.90.1, part 5, $f_\omega = \Phi(t_1)/(\ell_0\pi)$. So $g_0$ lies in the kernel $\mathfrak p$ of the map $C[t_1, Z] \to F$ with $Z \mapsto f_\omega$. Over $U$, the element $\ell_0\pi$ is a unit, so $U[t_1, Z]/(g_0) \cong U[t_1]$, and $U[t_1] \to F$ is injective, since $t_1$ is transcendental over $U$. So the kernel of $U[t_1, Z] \to F$ is $g_0U[t_1, Z]$. The coefficient of $t_1^N$ in $g_0$ is $-1$, so the content of $g_0$ over the factorial ring $C$ [Mat, Theorem 20.3] is $1$. Gauss's lemma gives $\mathfrak p = g_0U[t_1, Z] \cap C[t_1, Z] = g_0C[t_1, Z]$. So $C[t_1, f_\omega] \cong C[t_1, Z]/(g_0)$. The elements $t_1 - c$ and $f_\omega$ have positive values, since $\nu(f_\omega) = \nu(\omega) > 0$. So the center of $\nu$ on $C[t_1, Z]/(g_0)$ is given by the maximal ideal $\mathfrak M = (\mathfrak{m}_C, t_1 - c, Z)$. The ring $C[t_1, Z]_{\mathfrak M}$ is regular of dimension $5$, with the regular system of parameters $(\beta_c, y_2, y_3, t_1 - c, Z)$. The polynomial $\mathcal{L}$ is additive, so
$$\Phi(t_1) = \mathcal{L}(t_1) - \beta = \mathcal{L}(t_1 - c) - \beta_c.$$
Every term of $\mathcal{L}(t_1 - c) = \sum_j\ell_j(t_1 - c)^{p^j}$ lies in $\mathfrak{M}^2$, because $\ell_0 \in \mathfrak{m}_C$. Also $\ell_0\pi Z \in \mathfrak{M}^2$. So $g_0 \equiv \beta_c$ modulo $\mathfrak{M}^2$, and $g_0 \notin \mathfrak{M}^2$. Hence $S_1 = (C[t_1, Z]/(g_0))_{\mathfrak M} = C[t_1, f_\omega]_{\mathfrak M}$ is regular of dimension $4$, with the regular system of parameters $(y_2, y_3, t_1 - c, f_\omega)$. The elements of $C[t_1, f_\omega]$ outside $\mathfrak M$ have the value $0$ and lie in $T$, so they are units of $T$. So $S_1 \subseteq T \cap F = S$, and $S$ dominates $S_1$. By part 5, $T$ is isolated. So by Proposition 9.87.4 and Theorem 9.87.5, $S$ is a regular local ring of $F$, essentially of finite type over $k$, $T$ is essentially étale over $S$, and $\mathfrak{m}_T = \mathfrak{m}_ST$. Now $f_\omega T = \omega T$ (Proposition 9.87.16) and $t_1 - c = b' + \pi\omega$, so $\mathfrak{m}_{S_1}T = (y_2, y_3, b', \omega)T = \mathfrak{m}_T$. The map $S \to T$ is flat and local, hence faithfully flat, so $\mathfrak{m}_{S_1}S = \mathfrak{m}_{S_1}T \cap S = \mathfrak{m}_T \cap S = \mathfrak{m}_S$. So $S_1 \to S$ is a local map, essentially of finite type, with $\mathfrak{m}_{S_1}S = \mathfrak{m}_S$ and both residue fields equal to $k$. So it is quasi-finite at $\mathfrak{m}_S$. Both rings have the fraction field $F$, and $S_1$ is normal. By Zariski's Main Theorem [Stacks, Tag 00Q9], as in the proof of Corollary 9.90.9, $S$ is a localization of the integral closure of $S_1$ in $F$, which is $S_1$. Since $S$ dominates $S_1$, we get $S = S_1$. $\square$

**Proposition 9.90.23 ((H1c) for the parameter $b'$).** Let $C$ be a monogenic base, $T$ the special state over $R_V = C[b']$, $S = T \cap F$ and $t' = t_1 - c$.

1. Suppose that $\beta_c$ divides $\pi$ in $C$, or equivalently that $b'$ divides $\pi$ in $R_V$. Then $t' = b'(1 + (\pi/b')\omega)$, and the bracket is a unit of $T$. So $b' \in F \cdot T^\times$, and each of $y_2$, $y_3$ and $b'$ satisfies (H1c). If $X - c \in \mathcal{P}$, this case is forced.
2. Suppose that $\beta_c$ does not divide $\ell_0\pi$ in $C$. Then $\beta_cS$ is a prime of $S$, $b'T \cap S = \beta_cS$, and $b' \notin T^\times \cdot F$. So (H1c) fails for $b'$.
3. Suppose that $\beta_c$ divides $\ell_0$ but not $\pi$ in $C$. Then $\mathcal{L}(t') = \beta_cv$ with $v \in S^\times$, so $\beta_c = v^{-1}t'\tilde\Pi(t')$. The element $t'$ does not lie in $b'T$, and $b'T \cap S$ is generated by a prime factor of $\tilde\Pi(t')$ in $S$.

The element $\beta_c$ is a prime element of $C$, so exactly one of the three cases occurs. Proposition 9.92.10 adds to case 3. It gives a criterion for $b' \in T^\times \cdot F$ there, in terms of the prime factors of $\tilde\Pi(b')$ in $R_V$.

Status: a result of this project from the h1b research notes, checked by the referee report on them, which found it correct. Whether $b' \in T^\times \cdot F$ in case 3 is open. It rests on Propositions 9.90.17 and 9.90.22, Lemma 9.87.15, Proposition 9.87.21 and [Mat, Theorem 20.3].

This statement is not in Lean.

*Proof.* The ring $C$ is regular, so $\beta_c$ is a prime element. If $\beta_c$ divides $\pi$, then it divides $\ell_0\pi$. If it divides neither $\pi$ nor $\ell_0$, then it does not divide $\ell_0\pi$. This gives the last sentence.

1. The equivalence is $b'R_V \cap C = \beta_cC$ (Proposition 9.90.22, part 3), since $\pi \in C$. Then $\pi/b' \in R_V$, and $t' = b' + \pi\omega = b'(1 + (\pi/b')\omega)$ with the bracket in $1 + \omega T \subseteq T^\times$. So $b' \in F \cdot T^\times$. Also $y_2, y_3 \in U \subseteq F$. The ring $T$ is isolated (Proposition 9.90.22, part 5), so Proposition 9.90.17, part 4, gives (H1c) for $y_2$, $y_3$ and $b'$. If $X - c \in \mathcal{P}$, then $b'$ divides $\pi$ in $R_V$ by Proposition 9.90.17, part 5.

2. We have $C[t_1, Z] = C[t', Z]$, and $g_0 = \ell_0\pi Z - \mathcal{L}(t') + \beta_c$ (proof of Proposition 9.90.22, part 6). So $S/\beta_cS$ is a localization of $(C/\beta_cC)[t', Z]/(\bar g_0)$ with $\bar g_0 = \bar\ell_0\bar\pi Z - \bar{\mathcal{L}}(t')$, where bars denote images modulo $\beta_c$. The ring $C/\beta_cC$ is a regular local ring, hence factorial, and so is $D = (C/\beta_cC)[t']$. By hypothesis $\bar\ell_0\bar\pi \ne 0$. A common divisor of $\bar\ell_0\bar\pi$ and $\bar{\mathcal{L}}(t')$ in $D$ has degree $0$ in $t'$ and divides the leading coefficient $1$ of $\bar{\mathcal{L}}(t')$, so it is a unit. So $\bar g_0$ is a primitive polynomial of degree $1$ in $Z$ over the factorial ring $D$, hence a prime element of $D[Z]$. So $S/\beta_cS$ is a domain, and $\beta_cS$ is a nonzero prime, of height one. The ring $T$ is isolated and $b'$ is a regular parameter of $T$, so $b'T \cap S$ is a prime of height one (Proposition 9.87.21). It contains $\beta_c = b'\tilde\Pi(b')$. So $b'T \cap S = \beta_cS$. Suppose that $b' \in T^\times \cdot F$. Then Proposition 9.87.21 gives $\beta_cT = b'T$, so $\tilde\Pi(b')$ is a unit of $T$. But $\tilde\Pi(b') = \ell_0 + \sum_{j \ge 1}\ell_jb'^{p^j - 1}$ lies in $\mathfrak{m}_{R_V} \subseteq \mathfrak{m}_T$, since $\ell_0 \in \mathfrak{m}_C$ and $p^j - 1 \ge 1$ for $j \ge 1$. This is a contradiction.

3. In $S$ we have $\mathcal{L}(t') = \beta_c + \Phi(t_1) = \beta_c + \ell_0\pi f_\omega = \beta_c\big(1 + (\ell_0/\beta_c)\pi f_\omega\big)$, with $\ell_0/\beta_c \in C$, and the bracket $v$ lies in $1 + \mathfrak{m}_S \subseteq S^\times$. Since $\mathcal{L}(t') = t'\tilde\Pi(t')$, we get $\beta_c = v^{-1}t'\tilde\Pi(t')$. The prime $b'T \cap S$ contains $\beta_c$. It does not contain $t'$. Indeed, $T/b'T$ is a localization of $(R_V/b'R_V)[\omega] = (C/\beta_cC)[\omega]$, a polynomial ring over a domain (Lemma 9.87.15 and Proposition 9.90.22, part 3), and the image of $t' = b' + \pi\omega$ in it is $\bar\pi\omega \ne 0$. So $b'T \cap S$ contains $\tilde\Pi(t')$. The ring $S$ is regular, hence factorial, so the height one prime $b'T \cap S$ is $qS$ for a prime element $q$ of $S$, and $q$ divides $\tilde\Pi(t')$. $\square$

The next proposition shows that case 1 is rare: it forces $b'$ to be very small.

**Proposition 9.90.24 (the size of $\lambda_c$).** In case 1 of Proposition 9.90.23,
$$N\lambda_c \le \nu(\pi) < \nu(t_1 - b_n) = n\zeta + \theta_n + \sigma_{n+1}.$$
At the smallest choice and $n = 2$ this gives $\lambda_c < 2.00783/256 < 1/127$. At the level $n$ the bound is $(n\zeta + \theta_n + \sigma_{n+1})/N_n$, and at the smallest choice it is less than $(n + 1)/256^{n-1}$. For $c = 0$ and $\pi = x_1^2$, case 1 needs $256\varepsilon_0 \le 2$. If moreover $x_1 \in C$, it needs $256\varepsilon_0 \le 1$.

Status: a result of this project from the h1b research notes, checked by the referee report on them, which found it correct. It rests on Setting 9.71.6, (T4), and Propositions 9.90.22 and 9.90.23.

This statement is not in Lean.

*Proof.* In case 1, $\beta_c$ divides $\pi$ in $C \subseteq \mathcal{O}_\nu$, so $\nu(\pi) \ge \nu(\beta_c) = N\lambda_c$ (Proposition 9.90.22, part 4). The window gives $\nu(\pi) < \nu(t_1 - b_n)$, and (T4) gives the value of $\nu(t_1 - b_n)$. At the smallest choice $\zeta = 1$, $q_1 = 16$, $q_2 = 256$ and $q_3 = 65536$. By Setting 9.71.6, (f), $\theta_2 < \kappa_2 + \zeta/q_2 = 1/255 + 1/256 < 0.007829$. By Setting 9.71.6, (d) and (e), $0 < \sigma_3 < \mu_3 = \zeta/Q_3 = 1/2^{28} < 10^{-6}$. So $\nu(t_1 - b_2) = 2 + \theta_2 + \sigma_3 < 2.00783$, and $\lambda_c < 2.00783/256$. Since $256/127 > 2.0157$, this is less than $1/127$. At the level $n$ at the smallest choice, $\theta_n + \sigma_{n+1} < 1$, so the numerator is less than $n + 1$, and $N_n = q_2 \cdots q_n \ge 256^{n-1}$. For $c = 0$ we have $\beta_0 = \beta$ and $\lambda_0 = \varepsilon_0$. Case 1 with $\pi = x_1^2$ says that $\beta$ divides $x_1^2$ in $C$, so $256\varepsilon_0 = \nu(\beta) \le 2$. If $x_1 \in C$, the prime element $\beta$ divides $x_1 \cdot x_1$, hence divides $x_1$, and $256\varepsilon_0 \le 1$. $\square$

So at the level $2$, a monogenic state at which $b'$ satisfies (H1c) by case 1 of Proposition 9.90.23 has $\lambda_c < 1/127$.

**Proposition 9.90.25 (when $\beta_c$ is a power of $b'$).** Let $C$ be a monogenic base. The element $\tilde\Pi(b')$ is a monomial of $(R_V, \{y_2, y_3, b'\})$ if and only if $\ell_0, \dots, \ell_{e-1} \in \beta_cC$. In this case $\beta_c = b'^N$ times a unit and $\tilde\Pi(b') = b'^{N-1}$ times a unit, so every monomial of $(C, \{\beta_c, y_2, y_3\})$ is a monomial of $(R_V, \{y_2, y_3, b'\})$.

Status: a result of this project from the h1b research notes, checked by the referee report on them, which found it correct. It rests on Proposition 9.90.22 and [Mat, Theorem 20.3].

This statement is not in Lean.

*Proof.* Suppose that $\ell_j = \beta_cm_j$ with $m_j \in C$ for $j < e$. Then $\beta_c = \mathcal{L}(b') = b'^N + \beta_c\sum_{j<e}m_jb'^{p^j}$, so $\beta_c(1 - \sum_{j<e}m_jb'^{p^j}) = b'^N$, and the bracket is a unit of $R_V$. Then $\tilde\Pi(b') = \beta_c/b'$ is $b'^{N-1}$ times a unit. The units of $C$ are units of $R_V$, so a monomial of $(C, \{\beta_c, y_2, y_3\})$ is a monomial of $(R_V, \{y_2, y_3, b'\})$.

Conversely, let $\tilde\Pi(b') = v\,b'^ay_2^{a_2}y_3^{a_3}$ with $v \in R_V^\times$. The ring $R_V$ is factorial and $y_2$, $y_3$, $b'$ are pairwise non-associate prime elements, so $a, a_2, a_3 \ge 0$. The ring $\bar C = C/(y_2, y_3)$ is a discrete valuation ring with the uniformizer $\bar\beta_c$, and
$$D = R_V/(y_2, y_3) \cong \bar C[X]/\big(\bar{\mathcal{L}}(X) - \bar\beta_c\big).$$
For $j < e$ the image $\bar\ell_j$ lies in the maximal ideal of $\bar C$, so the polynomial is an Eisenstein polynomial. So $D$ is a discrete valuation ring with the uniformizer $\bar b'$, and its valuation $v_D$ has $v_D(\bar\beta_c) = N$. Now $\bar\beta_c = \bar b'\,\overline{\tilde\Pi(b')} \ne 0$, so the image of $\tilde\Pi(b')$ is not zero. Hence $a_2 = a_3 = 0$, and $a = v_D(\overline{\tilde\Pi(b')}) = N - 1$. So $\beta_c = b'\tilde\Pi(b') = v\,b'^N$, and $\beta_cR_V = b'^NR_V$. Suppose that some $\ell_j$ with $j < e$ is not in $\beta_cC$, and let $j_0$ be the least such $j$. Since $\mathcal{L}(b') = \beta_c \in b'^NR_V$ and $\ell_j \in \beta_cC \subseteq b'^NR_V$ for $j < j_0$, we get
$$b'^{p^{j_0}}\Big(\ell_{j_0} + \sum_{j > j_0}\ell_jb'^{p^j - p^{j_0}}\Big) \in b'^NR_V.$$
The element $b'$ is prime in the factorial ring $R_V$, and $p^{j_0} < N$. So the bracket lies in $b'R_V$, and $\ell_{j_0} \in b'R_V \cap C = \beta_cC$ (Proposition 9.90.22, part 3). This is a contradiction. $\square$

**Proposition 9.90.26 (a limit of monogenic states).** Let $C$ be a monogenic base.

1. No $a \in C$ has $a/b' \in R_V^\times$.
2. Let $a^* \in U$ with $\nu(b' - a^*) > \nu(b')$. Such an element exists, since $V/U$ is immediate. Let $(A_0, D_0, \Sigma)$ be a problem of $F_{ex}$ with $1$, $a^*$ and $(t_1 - c)/a^*$ in $\Sigma$. Then no state $(T, D)$ of $G_n$ with the ring $T = C[b'][\omega]_{(\mathfrak m, \omega)}$ solves it.

Status: a result of this project from the h1b research notes, checked by the referee report on them, which found it correct. We use the strengthening of part 2 that the report proposes: the ring $T$ itself, with any parameter set, does not solve the problem. It rests on Proposition 9.87.20, Proposition 9.86.9, part 5, Lemma 9.87.15, Proposition 9.90.22 and the rules (C) and (U).

This statement is not in Lean.

*Proof.* 1. Suppose that $a/b' \in R_V^\times$. Then $\mathfrak{m}_{R_V} = (y_2, y_3, b') = (y_2, y_3, a)$ is generated by elements of $U$. But $R_V \cap U = C$ contains a finitely generated $k$-algebra with fraction field $U$ (Proposition 9.90.22, part 3). This contradicts Proposition 9.87.20.

2. For the existence of $a^*$, see Exercise 6. Suppose that a state $(T, D)$ solves the problem. The element $a^*$ has the value $\nu(b') = \lambda_c > 0$, and it is comparable with $1$ for divisibility in $T$. So $a^* \in T$ by rule (C). Then $a^* \in T \cap V = R_V$ (Lemma 9.87.15), so $a^* \in R_V \cap U = C$. The element $s = (t_1 - c)/a^*$ has the value $0$ and is comparable with $1$. So $s \in T$ by rule (C), and $s$ is a unit of $T$ by rule (U). Now $s = b'/a^* + (\pi/a^*)\omega$. By Lemma 9.87.15, $b'/a^*$ and $\pi/a^*$ lie in $R_V$, and $\rho(s) = b'/a^*$. The map $\rho$ is a surjective local map, so $\rho(s)$ is a unit of $R_V$. So $a^*/b' \in R_V^\times$ with $a^* \in C$, which contradicts part 1. $\square$

The problem of part 2 can be taken with every element of $\Sigma'$ in $U^\times \cdot (t_1 - c)^{\mathbb{Z}}$. For instance take $(A_0, D_0) = (R_U[t_1 - c]_{(\mathfrak{m}, t_1 - c)}, D_U)$ for a state $(R_U, D_U)$ of $U$ (Lemma 3.45.17) and $\Sigma = \{1, a^*, (t_1 - c)/a^*\}$. Then Proposition 9.90.12 shows that a state of $F_{ex}$ solves it. So part 2 does not give a problem that fails. It shows that monogenic states are too rigid to serve all problems, so a proof of M($F_{ex}$) through special states needs other rings $R_V$.

The simplest other rings are blow-ups of monogenic states. The next example treats one blow-up.

**Example 9.90.27 (one blow-up of a monogenic state).** Let $C$ be a monogenic base with $\nu(y_2) < \lambda_c$. Put $b'' = b'/y_2$, so $\nu(b'') > 0$, and put $R'' = R_V[b'']_{(y_2, y_3, b'')}$ and $T'' = R''[\omega]_{(\mathfrak{m}'', \omega)}$ with the same $\pi$, where $\mathfrak{m}''$ is the maximal ideal of $R''$. Then $R''$ is a regular local ring with the regular system of parameters $(y_2, y_3, b'')$, and $(R'', \pi)$ is a fine pair.

1. $y_2R'' \cap C = (y_2, \beta_c)C$. If $\pi \in (y_2, \beta_c)C$, then $(t_1 - c)/y_2 \in T'' \cap F$, its residue is $b''$, and (H1b) holds for $T''$.
2. If $\ell_j \in y_2^{N - p^j}C$ for all $j < e$, then (QF) holds for $(R'', \pi)$, so (H1b) holds for $T''$ and $T''$ is isolated.

Status: a result of this project from the h1b research notes, checked by the referee report on them, which found it correct. In the cases not covered by parts 1 and 2, (H1b) for $T''$ is open. It rests on Proposition 9.90.22, Theorem 9.87.18 for fine pairs (the Setting) and Corollary 9.90.9.

This statement is not in Lean.

*Proof.* Regularity. We have $\nu(b'') = \lambda_c - \nu(y_2) > 0$. The element $y_2Z - b'$ is a primitive polynomial of degree $1$ in $Z$ over the factorial ring $R_V$, since $y_2$ and $b'$ are non-associate prime elements. So it generates the kernel of $R_V[Z] \to V$, $Z \mapsto b''$, by Gauss's lemma, and $R''$ is the localization of $R_V[Z]/(y_2Z - b')$ at $\mathfrak{M}'' = (y_2, y_3, b', Z)$. The ring $R_V[Z]_{\mathfrak{M}''}$ is regular of dimension $4$ with the regular system of parameters $(y_2, y_3, b', Z)$. Since $y_2Z \in \mathfrak{M}''^2$, we have $y_2Z - b' \equiv -b'$ modulo $\mathfrak{M}''^2$. So $R''$ is regular of dimension $3$ with the regular system of parameters $(y_2, y_3, b'')$. It is essentially of finite type over $k$, with residue field $k$ and fraction field $V$, it is dominated by $\nu$, and it contains the $E_i$. So $(R'', \pi)$ is a fine pair.

1. The ring $R''/y_2R''$ is a localization of $R_V[Z]/(y_2Z - b', y_2) = (R_V/(y_2, b'))[Z] = (C/(y_2, \beta_c))[Z]$, by Proposition 9.90.22, part 3. The ring $C/(y_2, \beta_c)$ is a regular local ring of dimension $1$, hence a domain. So the kernel of $C \to R''/y_2R''$ is $(y_2, \beta_c)C$. Now let $\pi = y_2a + \beta_cm$ with $a, m \in C$. The element $\beta_c = \mathcal{L}(y_2b'') = \sum_j\ell_jy_2^{p^j}b''^{p^j}$ lies in $y_2R''$. So $\pi/y_2 = a + (\beta_c/y_2)m \in R''$, and $(t_1 - c)/y_2 = b'' + (\pi/y_2)\omega$ lies in $T''$. It lies in $F$, and its residue is $b''$. Also $y_2, y_3 \in U \cap T''$. So the residue of $T'' \cap F$ contains the generators $y_2, y_3, b''$ of $\mathfrak{m}''$. The ring $T'' \cap F$ contains $C$ and $t_1$, so Theorem 9.87.18 holds for this fine pair (the Setting), and its condition (c) gives (H1b).

2. Put $m_j = \ell_j/y_2^{N - p^j} \in C$ for $j < e$, and $m_e = 1$. Dividing $\mathcal{L}(y_2b'') = \beta_c$ by $y_2^N$ gives
$$b''^N + \sum_{j<e}m_jb''^{p^j} = \frac{\beta_c}{y_2^N}.$$
So $\beta_c/y_2^N \in R''$, and it has the value $N(\lambda_c - \nu(y_2)) > 0$. Let $C_2$ be the localization of $C[\beta_c/y_2^N]$ at its center $\mathfrak{m}'' \cap C[\beta_c/y_2^N]$. It is a local ring of $U$, $C_2 \subseteq R''$, and it contains the $E_i$. Let $j_1$ be the least $j$ such that $m_j$ is a unit of $C$. Modulo $\mathfrak{m}_{C_2}R''$, which contains $y_2$, $y_3$, $\beta_c/y_2^N$ and $\mathfrak{m}_C$, the displayed identity gives
$$0 \equiv \sum_{j \ge j_1}m_jb''^{p^j} = b''^{p^{j_1}}\Big(m_{j_1} + \sum_{j > j_1}m_jb''^{p^j - p^{j_1}}\Big),$$
and the bracket is a unit. So $b''^{p^{j_1}} \in \mathfrak{m}_{C_2}R''$. So $\mathfrak{m}_{C_2}R''$ contains $y_2$, $y_3$ and a power of $b''$, and it is $\mathfrak{m}''$-primary. So (QF) holds with $A = C_2$, and Corollary 9.90.9 gives the rest. $\square$

**Question 9.90.28 (monogenic bases).** For which $n$, $c$ and $\pi$ does a monogenic base exist?

Status: a question of this project from the h1b research notes, checked by the referee report on them. It is open.

This statement is not in Lean.

The following paragraph is a heuristic, not a proof. A monogenic base needs a regular local ring of $U$, dominated by $\nu$ and containing $c$, $\pi$, the $\ell_j$ and the $E_i$, in which the one element $\beta_c$ is a regular parameter. M($U$) makes $\beta_c$ a monomial, a unit times a product of powers of parameters. A regular parameter needs one exponent $1$ and all others $0$, and a blow-up at a point of $\{\beta_c = 0\}$ adds exceptional factors. One route is to start from a regular ring $D$ in which $\beta$ is a regular parameter, such as a localization of $k[x_1, x_2, \beta]$ when $x_1, x_2, \beta$ are algebraically independent, or a monomial chart of it. Then take the local ring at the center of $\nu$ of the normalization of $D$ in $U$. This ring keeps $\beta$ as a regular parameter if it is étale over $D$, and this holds if $U$ lies in the henselization of $K_0(\beta)$. By Krasner's lemma and density, this would need $\operatorname{dist}(t_2, K_0(\beta)) = \infty$ in the sense of Section 9.4. We do not know whether this holds.

### Part G. The structure of (H1b) and (H1c)

**Remark 9.90.29 (heuristic: the structure of (H1b) and (H1c)).** This remark is a heuristic. The facts that it marks as proved have proofs here. The rest is not a proof.

1. For (H1b). Proved: there is no obstruction of value for the canonical representatives (Proposition 9.90.5), and integrality over a ring of $U$ that contains the $E_i$ is enough (Proposition 9.90.6 and Theorem 9.90.7). So a lift of the right size always exists, and the only question is whether its coefficients lie in $R_V$. Heuristic: suppose Step 3 of the proof of Theorem 9.85.14 is run by taking a model of $U$ on which the data are monomial (M($U$), Theorem 3.48.7), and then the local ring at the center of $\nu$ of its normalization in $V$. Then the result is quasi-finite over $U$ by construction. The question is then whether this ring is regular and the data are monomial on it. That is a question of simultaneous resolution in the extension $V/U$.
2. Against (H1b). Proposition 9.87.20 forbids regular systems of parameters in $U$. So the representatives in $F$ of the parameters of $R_V$ must involve $\omega$. Proved: over a monogenic base $C$ and for the ring $R''$ of Example 9.90.27, $\mathfrak{m}_CR'' \subseteq (y_2, y_3)R''$, because $\mathfrak{m}_C = (\beta_c, y_2, y_3)$ and $\beta_c = \mathcal{L}(y_2b'') \in y_2R''$. This ideal is not $\mathfrak{m}''$-primary, because $R''/(y_2, y_3)R''$ is regular of dimension $1$. So (QF) for $R''$ needs a new element of $U$, such as $\beta_c/y_2^N$ in Example 9.90.27, part 2. Heuristic: the rings $R_V$ that M($V_n$) produces come in general from blow-ups with centers defined over $V$, not over $U$. The extension $V/U$ is immediate of degree $N$ (Proposition 9.86.9, part 5). In defect extensions, the regular models upstairs and downstairs compare badly. Volume 5, Section 3.2 records that local monomialization of finite extensions fails in characteristic $p$, that the defect is an obstruction to local uniformization by these methods [CM17], and Kuhlmann's two types of Artin-Schreier defect. These facts are a reason to expect that (QF) can fail for some $R_V$. They are not a reason to expect that it fails for every choice of $R_V$, and Step 3 leaves $R_V$ free.
3. The composite valuation. Let $v_\omega$ be the valuation of the discrete valuation ring $T_{(\omega)}$, with residue field $V$, and let $\nu_c$ be the composite of $v_\omega$ with $\nu$ on $V$. It is a valuation of rank two of $G_n$, and its valuation ring $\mathcal{O}_c$ contains $T$. Proved: $\mathcal{O}_c \cap F$ is much larger than $S = T \cap F$. Let $y \in U$ with $\nu(y) > 0$. Then $v_\omega(f_\omega/y) = 1$, so $\nu_c(f_\omega/y) > 0$, and $1 + f_\omega/y \in \mathcal{O}_c \cap F$. But $f_\omega/y \notin T$. Indeed $f_\omega = \omega u$ with $u \in T^\times$, so $f_\omega/y \in T$ would give $\omega/y \in T$, that is, $1/y \in R_V$ by Lemma 9.87.15, and $\nu(1/y) < 0$. Heuristic: so the composite valuation sees only the valuative part of (H1b), which Proposition 9.90.5 settles, and not the part that concerns the ring.
4. Decoupling $\pi$. Heuristic: one may try to take $\pi$ outside $U$, for instance in $V$. Then $H(b + \pi\omega)$ need not lie in $F$, the trace formula of Proposition 9.90.3, part 2, is lost, and $\rho$ on $T \cap F$ is no longer controlled. So this does not give a route to (H1b) by the present methods. Proved: inside $U$, $\pi$ is free in the window, and enlarging $\pi$ by a factor in $A$ keeps the $E_i$ in $A$ (Remark 9.90.10, item 2).
5. (H1c) and nodes. A parameter $d$ fails (H1c) exactly when $fT = dq_1 \cdots q_sT$ with $s \ge 1$ in Proposition 9.87.21: the divisor of $f$ in $\operatorname{Spec}T$ has several components through the closed point. Example 9.87.22 is the model case. Proved: Proposition 9.90.23, part 2, gives a second instance at $F_{ex}$. There $b'T \cap S = \beta_cS$ and $\beta_cT = b'\tilde\Pi(b')T$, and $\tilde\Pi(b')$ is not a unit. This is the norm $\mathcal{L}(b') = \prod_w\tau_w(b')$ seen in $T$: the conjugates $\tau_w(b')$ with $w \ne 0$ are not in $T$, but their product $\tilde\Pi(b')$ is, and it vanishes at the closed point. Two ways out are visible. A problem need not use $b'$ as a parameter, and an unused parameter can be removed (the remark after Proposition 9.87.21). Or the parameter lies in $\Lambda$ (Proposition 9.90.17).
6. Summary. (H1b) at a fine special state is a statement about the pair $R_V \cap U \subseteq R_V$, namely (QF). (H1c) is a statement about how the divisors of $F$ through the closed point split in $T$. Both are questions of simultaneous resolution for the defect extension $V/U$, carried to $G_n/F$ by the special state. Nothing here rules out that both hold for a suitable choice of $R_V$ in Step 3, and nothing here proves it.

Status: a remark of this project from the h1b research notes, checked by the referee report on them, which found it correct as a heuristic. The facts that it marks as proved have proofs in it. We use its repair R10. It rests on Propositions 9.90.5, 9.90.6, 9.90.17 and 9.90.23, Theorem 9.90.7, Example 9.90.27, Remark 9.90.10, Lemma 9.87.15, Proposition 9.87.16, Proposition 9.87.20 and Proposition 9.87.21.

This statement is not in Lean.

**Question 9.90.30 ((H1b) and (QF)).** Let $(T, D_V)$ be a fine special state that satisfies (H1b), so that $T$ is isolated. Does the fine pair $(R_V, \pi)$ satisfy (QF)? Equivalently, by Proposition 9.90.11, does an isolated fine special state force $R_V$ to have a system of parameters in $U$?

Status: a question of this project from the h1b research notes, checked by the referee report on them. It is open.

This statement is not in Lean.

A positive answer would make Theorem 9.90.7 and Corollary 9.90.9 an equivalence with (H1b). A negative answer needs an isolated $T$ whose residue ring $R_V$ meets $U$ only in a ring over which $R_V$ is not quasi-finite. The proof of M($F_{ex}$) for $m = 2$ in Section 9.92 does not need this question.

### A worked example (the smallest choice)

We take the smallest choice of Example 9.84.12: $p = 2$, $q_1 = 16$, $q_2 = 256$, $q_3 = 65536$, $z = x_1$, $\zeta = 1$, $\kappa_1 = 1/15$ and $\kappa_2 = 1/255$. We look at the level $n = 2$, at $\pi = x_1^2$, and at the problem with $\mathcal{P} = \{X\}$ of the worked examples of Sections 9.86 and 9.87. So $N = 256$, $\lambda = \nu(t_1) = \varepsilon_0$, and $\chi_{n-1} = \chi_1 \in (1.0669, 1.1297)$.

1. The numbers. By Proposition 9.90.2, $W_2 = \mathbb{F}_{256}w_0$, all $255$ values $\nu(P(w))$ with $w \ne 0$ equal $\chi_1$, $\nu(\Delta_2) = 255\chi_1$ and $\nu(\beta) = 256\varepsilon_0$. Only the nine numbers $E_{2^j - 1}$ can be nonzero, with values at least $(2^j - 1)(2 - \chi_1) > 0$. The equation of the divisor $\omega = 0$ is $f_\omega = \sum_{j=0}^{8}E_{2^j - 1}\omega^{2^j}$.
2. The Taylor bound. For $y \in V_2 \setminus \{0\}$ and $i \ge 0$, Proposition 9.90.5 gives $h_i(y) = E_iy + r_i$ with $\nu(r_i) \ge \nu(y) + 2 - \chi_1 > \nu(y) + 0.87$. So all scaled Taylor coefficients of the canonical representatives have values at least $\nu(y)$.
3. The problem itself. Every element of $\Sigma'$ lies in $U^\times \cdot t_1^{\mathbb{Z}}$, so a state of $F_{ex}$ solves the problem (Proposition 9.90.12), with $y = t_1$ and $\nu(y) = \varepsilon_0$.
4. Monogenic states with $c = 0$. Here $b' = b_2$, $\beta_0 = \beta$ and $\lambda_0 = \varepsilon_0$. Suppose that a monogenic base $C$ exists and that the monogenic state serves this problem through Step 3. Then $c_{X,1} = x_1^2/b_2 \in R_V$, so case 1 of Proposition 9.90.23 holds, and Proposition 9.90.24 gives $256\varepsilon_0 \le 2$, hence $\varepsilon_0 \le 1/128 < 1/127$. So for $\varepsilon_0 > 1/128$ no monogenic state with $c = 0$ serves this problem in this way. If instead $\beta$ does not divide $\Delta_2x_1^2$ in $C$, then $b_2$ fails (H1c) by Proposition 9.90.23, part 2, and the non-unit factor is $\tilde\Pi(b_2) = \Delta_2 + \sum_{j=1}^{8}\ell_jb_2^{2^j - 1}$.

All of item 4 is conditional on the existence of a monogenic base (Question 9.90.28).

### Exercises

1. Check the closed form of $\Delta_2$ in Proposition 9.90.2, part 2, and its value. *Hint:* the map $c \mapsto c^{15}$ maps $\mathbb{F}_{256}^\times$ onto $\mu_{17}$ with fibres of $15$ elements. In characteristic $2$, $\prod_{\eta \in \mu_{17}}(T - \eta S) = T^{17} - S^{17} = T^{17} + S^{17}$. Use $\theta_1 > 1/15$ to compare $\nu(\alpha_0^{255})$ with $\nu(x_1^{17})$.
2. Let $w \ne 0$. Show that $u(Y - z_w) = -(Y/z_w)\prod_{z \in \mathcal{Z}^* \setminus \{z_w\}}(1 - Y/z)$. Deduce Proposition 9.90.6 without valuations. *Hint:* in the proof of Lemma 9.90.4, the factors of $\prod_{z \in \mathcal{Z}^*}(z + z_w - Y)/z$ are, up to order, the elements $z' - Y$ with $z' \in \mathcal{Z} \setminus \{z_w\}$, divided by the elements of $\mathcal{Z}^*$. The coefficients of the right side are polynomials in the elements $1/z$, $z \in \mathcal{Z}^*$, which are integral over $C$. So each $h_i(y)$ is a sum of products of integral elements.
3. Let $c \in R_V \cap U$ and $d \in U^\times$, and put $H = c + \Phi_n/d$. Show that $H(b_n) = c$ and $H^{[1]}(b_n)\pi = \Delta_n\pi/d$. Conclude that the Taylor condition of Corollary 9.87.19 can fail for a representative of degree $N$ when $\nu(d) > \nu(\Delta_n\pi)$. Why does this not contradict Proposition 9.90.5? *Hint:* $\Phi_n^{[1]} = \Phi_n' = \Delta_n$ by Lemma 9.90.1, part 2. Proposition 9.90.5 is about $H_y$, which has degree less than $N$.
4. Let $R$ be a local ring of dimension $3$ with an infinite residue field, and let $a_1, \dots, a_r \in \mathfrak{m}_R$ generate an $\mathfrak{m}_R$-primary ideal. Show that three general linear combinations of the $a_i$ form a system of parameters. *Hint:* follow the proof of Proposition 9.90.11, part 2. At each step, list the minimal primes of the largest dimension, and avoid finitely many proper subspaces of $k^r$.
5. Prove that the ring $R''$ of Example 9.90.27 is regular with the regular system of parameters $(y_2, y_3, b'')$. *Hint:* write $R''$ as a localization of $R_V[Z]/(y_2Z - b')$, and note that $y_2Z - b' \equiv -b'$ modulo the square of the maximal ideal.
6. Let $V/U$ be an immediate extension of valued fields and $y \in V^\times$. Show that there is $a^* \in U$ with $\nu(y - a^*) > \nu(y)$. *Hint:* choose $u \in U$ with $\nu(u) = \nu(y)$. The residue of $y/u$ lies in the residue field of $U$, so there is $a \in U$ with $\nu(y/u - a) > 0$. Put $a^* = au$.

### What stays open

1. The hypotheses of Theorem 9.90.19 for every problem (Question 9.90.20). For $m = 2$ they hold (Section 9.92). For every $m \ge 2$ they hold relative to Sections 9.87 and 9.90 at a general $m$ (Corollary 9.96.22, part 4). M($F_{ex}$) itself holds for every $m \ge 2$ without them (Corollary 9.96.22, part 1).
2. Whether (H1b) forces (QF) (Question 9.90.30).
3. Whether $b' \in T^\times \cdot F$ in case 3 of Proposition 9.90.23. Proposition 9.92.10, part 2, reduces it to the prime factors of $\tilde\Pi(b')$.
4. The existence of monogenic bases (Question 9.90.28).
5. (H1b) for the blow-up $T''$ of Example 9.90.27 outside the cases of its parts 1 and 2.
6. A problem of $F_{ex}$ that no state of $F_{ex}$ solves (What stays open in Section 9.87, item 4). No such problem is known. The problems of Proposition 9.90.12 are not candidates.

### What this section does not prove

1. It does not prove M($F_{ex}$), and it does not prove that M($F_{ex}$) fails. Section 9.92 proves M($F_{ex}$) for $m = 2$ (Theorem 9.92.5).
2. It does not prove (H1b) or (QF) for every problem of $F_{ex}$. Section 9.92 proves (QF) for the chart states (Proposition 9.92.3).
3. It does not prove (H1c) for every parameter that a problem uses.
4. It does not formalize any of its statements in Lean.

### The next step

The next step is Question 9.90.20. Section 9.92 answers it for $m = 2$ (Corollary 9.92.7, part 5). What follows was the plan before that answer. Its smallest test is at the smallest choice, the level $n = 2$ and $\pi = x_1^2$, for a problem that is not of the form of Proposition 9.90.12. For instance let $\mathcal{P}$ contain $X$ and $X - c$ for some $c \in U$ with $\nu(c) = \varepsilon_0$. Decide whether Step 3 can give a ring $R_V$ with a system of parameters in $U$ (Proposition 9.90.11), and whether the parameters that the problem uses lie in $\Lambda$ or have a power in $\Lambda \cdot T^\times$. In parallel, decide Question 9.90.28 for $c = 0$ by the route of the heuristic paragraph after it: decide whether $\operatorname{dist}(t_2, K_0(\beta)) = \infty$.

### Status

- Lemmas 9.90.1, 9.90.4 and 9.90.18, Propositions 9.90.2, 9.90.3, 9.90.5, 9.90.6, 9.90.11, 9.90.12, 9.90.13, 9.90.17 and 9.90.22 to 9.90.26, Theorems 9.90.7 and 9.90.19, Corollaries 9.90.9 and 9.90.14, Definitions 9.90.8, 9.90.16 and 9.90.21, Remarks 9.90.10 and 9.90.15, Example 9.90.27, and Questions 9.90.20, 9.90.28 and 9.90.30 are results, definitions, remarks, an example and questions of this project from the h1b research notes, checked by the referee report on them, which found them correct after its repairs. Remark 9.90.29 is the only heuristic, apart from the two paragraphs marked as heuristics after Questions 9.90.20 and 9.90.28. Theorem 9.90.19 is a conditional statement.
- Repairs used: R1 in the Setting (fine pairs) and in the note after Proposition 9.90.6; R2 in the proof of Theorem 9.90.7 and in Definition 9.90.8; R3 in Theorem 9.90.19; R4 in Remark 9.90.15; R5 in the comment after Proposition 9.90.5 and in Exercise 3; R6 in Remark 9.90.10, item 1; R7 in Remark 9.90.10, item 3; R8 in Part F, with $\lambda_c$; R9 in Proposition 9.90.11, part 2; R10 in Remark 9.90.29; R11 in the sentence after Proposition 9.90.24; R12 by the numbering as Section 9.90 and by leaving out the pointers to Section 9.88.
- Left out: the answers in brief (Section 1) and the summary, tasks, open tree and plan (Section 9) of the research notes, which the referee report replaces; the sentence after their Proposition 7.4 in its first form, which the report found wrong, and which is replaced by repair R11; the last sentence of their Section 8.5, which the report found wrong; the "only if" of their paragraph on the range of $\lambda$ (repair R4); their loose reading of "system of parameters" after their Proposition 4.7 (repair R9); their pointers to Section 9.88 for the degree reduction, which is the subject of Section 9.89; and the plan in their Section 9.4.
- Relativity: all results rest on Theorem 9.87.9, so on Setting 9.71.6 and (T4), and on Proposition 9.86.9. Proposition 9.90.12 is relative to M($U$), that is, Theorem 3.48.7, and to Lemma 3.45.8. Theorem 9.90.19 is relative to Proposition 9.86.8, part 3, Proposition 9.86.6, part 2, and (T6). Corollary 9.90.9 and Proposition 9.90.22 use Zariski's Main Theorem [Stacks, Tag 00Q9].
- No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section rests on two observations and on standard commutative algebra. The first observation is that the conjugates of $b_n$ differ by the elements of a finite additive group, so the minimal polynomial $\Phi_n$ is a translate of an additive polynomial, and Lagrange interpolation at the conjugates writes the canonical lift as a trace. The second observation is that the valuation of $V_n$ over $U$ is unique, so all conjugates of an element have the same value, and a Gauss norm computation bounds the Taylor coefficients exactly. The rest is integral closure, Zariski's Main Theorem and prime avoidance.

- [AM69] M. F. Atiyah and I. G. Macdonald, Introduction to Commutative Algebra, Addison-Wesley, 1969. Used: Theorem 5.21 (the extension of valuation rings) and Corollary 5.22 (the integral closure is the intersection of the valuation rings that contain the ring), in Proposition 9.90.6.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Section 14 (systems of parameters), in Proposition 9.90.11, and Theorem 20.3 (a regular local ring is factorial), in Lemma 9.90.18 and Part F.
- [Stacks] The Stacks project. Used: Tag 00Q9 (Zariski's Main Theorem in its algebraic form), in Corollary 9.90.9 and Proposition 9.90.22, part 6.
- [Eis95] D. Eisenbud, Commutative Algebra with a View Toward Algebraic Geometry, Graduate Texts in Mathematics 150, Springer, 1995. Used: Corollary 13.13 (the finiteness of the integral closure), in Remark 9.90.10, item 3.

Cross-references: Theorem 9.87.5, Theorem 9.87.9, Lemma 9.87.12, Definition 9.87.13, Proposition 9.87.14, Lemma 9.87.15, Proposition 9.87.16, Theorem 9.87.18, Corollary 9.87.19, Proposition 9.87.20, Proposition 9.87.21, Example 9.87.22, Corollary 9.87.23, Remark 9.87.24, Proposition 9.86.6, Proposition 9.86.8, Proposition 9.86.9, Theorem 9.86.15, Lemma 9.85.12, Theorem 9.85.14, Lemma 3.45.8, Lemma 3.45.17, Theorem 3.48.7, Example 9.84.12 and Setting 9.71.6.
