---
title: "The leading pair one zero and the cancellation classes for the family"
nodes: []
sources: [Kuh-book, Liu]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The leading pair one zero and the cancellation classes for the family

Question 9.8.26 asks whether some field with $\tau = 2$ lies in cell 4. It is leaf R-CP1 of Target T5. Section 9.106 gives a family of fields $F$ with $p = 2$ and $\tau = 2$ for this question, and Theorem 9.115.5 reduces the cell of a member to its closed entries: $F$ lies in cell 3 if and only if some closed entry of class I is not blocked. A first entry that fails (Definition 9.109.1) is blocked. So the task is to find out which first entries fail. Sections 9.108, 9.109 and 9.115 decide the additive entries, the Frobenius forms, the leading pairs of weight at least 3, the leading pair $(0, 1)$ with an odd rest, and the leading pair $(1, 0)$ when the excess is large.

This section continues that work for the polynomial entries $w \in K_0[t_1, t_2] \setminus U$. The main new tool is a criterion at one level around the monomial $\xi = X^{2^{M-1}}$. With it, every entry with the leading pair $(1, 0)$ fails, with no condition on the excess. A second criterion at the monomial $\hat Y = \xi^2$ decides the entries whose pairs of least value have weight at most 2, and so the mixed entries. A Newton bound at any weight then decides two of the cancellation classes. What is left is a short list of cancellation cases, and the rational entries.

We prove these things.

- The level polynomial around $\xi$ (Definition 9.122.1 to Remark 9.122.3). If the normalised level polynomial is $\xi$ plus monomials of positive cost, then $\nu(t_2 - a) < \lambda + \min(3\kappa_h, 2\kappa_\tau)$ for every $a \in K_0^{ac}(w)$. Here $\kappa_h$ is the least cost at an exponent in $\frac12 + \mathbb{Z}$, and $\kappa_\tau$ the least cost at an exponent outside $\frac12\mathbb{Z}$.
- The leading pair $(1, 0)$ (Theorem 9.122.4 to Remark 9.122.6). In every member with $3(e_2 - e_1) \ne 2(e_3 - e_1)$, each entry with the leading pair $(1, 0)$ fails, with $\operatorname{dist}(t_2, K_0(w)) \le \lambda + C_\rho < g_1$. The condition (L1c) of Theorem 9.109.15 is not needed.
- The weight-2 class and the mixed entries (Lemma 9.122.7 to Example 9.122.13). If every pair of least value has weight at most 2, the weight-2 part does not cancel, and the rest has a B-leading pair, then the entry fails. This contains Theorem 9.109.14 and the case of Theorem 9.115.8 with no cancellation.
- Entries of genus 2 and 3 (Propositions 9.122.14 and 9.122.15, Remark 9.122.16). The entries $t_1^2 + t_2^5$ and $t_1^4 + t_2^3$ are closed entries, and $F$ has genus 2 and 3 over them. Both are blocked.
- The lower bound at any weight and the cancellation classes (Lemma 9.122.17 to Remark 9.122.22). A Newton bound at any dyadic weight. Theorem 9.122.18 decides the cancellation at weight 2 when $V_{10} = V^*$, Theorem 9.122.19 decides the case with no leading pair when the top weight part does not cancel, and Theorem 9.122.20 reduces a B-tie to one inequality.
- Three named entries (Example 9.122.23). The entries $w_I$, $w_{res}$ and $t_1t_2 + b^2$ fail, with the margins of an exact check.
- The Frobenius check (Example 9.122.24). For $R_1^2 + c_1^2t_2$ the new tools give exactly the bound $B_1$ of Theorem 9.108.20.
- Powers of 2 (Proposition 9.122.25 and Remark 9.122.26). Adding $b^{2^m}$ to an entry does not change the pairs $(1, 0)$ and $(0, 1)$.

Question 9.8.26, leaf R-CP1 and $\mathrm{Res}(p, 4)$ are not proved here. They stay open.

### Setting

We keep the family of Definition 9.106.1 and the notation of Sections 9.108, 9.109 and 9.115. So $p = 2$, $u$ is the Hahn variable, $K_0 = k(u_1, u_2)$ with $u_1 = u$ and $u_2 = u^{\sqrt2}$, and $\mathbb{M} = k((u^G))$. For a subfield $L$ of $\mathbb{M}$, $L^{ac}$ is its algebraic closure in $\mathbb{M}$. We have $t_2 = \sum_ja_ju^{\gamma_j}$, $c_n = b_nu^{\mu_n}$, $t_1 = \sum_nc_ny_n$, $R_N = t_1 - T_{N-1}$, $\nu_n = \nu(R_n)$, $\delta = \lim\nu_n$, $e_n = \mu_n + \lambda/2^n$, $g_n = 2^n(\delta - \mu_n)$, $U = K_0(t_2)$, $F = K_0(t_1, t_2)$ and $R_1 = t_1 + c_0t_2$. We use the facts (F1) to (F6) of Section 9.108. By (F1), $e_n$ increases strictly and $e_n < \nu_{n+1} < \delta$. We put $\varepsilon_n = e_n - e_1$. So $0 = \varepsilon_1 < \varepsilon_2 < \varepsilon_3 < \cdots < \delta - e_1$.

A first entry is an element $w = H(R_1, t_2) \in K_0[t_1, t_2] \setminus U$, as in Lemma 9.109.4. We use the pairs $(i, j) \in S(H)$, the numbers $h_{ij}$, the values $V_{ij} = h_{ij} + ie_1 + j\lambda$, the weights $\operatorname{wt}(i, j) = i + 2j$, $V^* = \min V_{ij}$ and $\varphi_\infty = \min\{h_{i0} + i\delta\}$ of Definition 9.109.5, the leading pair of Definition 9.109.10, and the excess $\operatorname{ex}(w)$ and the constant $C_\rho = \min(2\varepsilon_3, 3\varepsilon_2)$ of Section 9.109 before Theorem 9.109.15. A first entry that fails is blocked, with the witness $t_1$ or $t_2$ (the remark after Definition 9.115.2). For a blocked $w$, every element of $K_0(w) \setminus K_0$ is blocked with the same witness (Theorem 9.115.5, part (d)).

The level and the point. We use the Gauss valuations $v_J$ with the centres $\alpha_J$ and the radii $\gamma_J/2^M$, with $\gamma_J < \lambda$ and $\gamma_J \to \lambda$, and the notation of Definition 9.109.5: $R_{1,M}(Z)$, $Y(Z)$, $w_M$, the point $P_J \in K_0^2$, $X = X_J = Z - \alpha_J$, $\hat R = \sum_{n=1}^Mc_nX^{2^{M-n}}$, $\hat Y = X^{2^M}$ and the expansion
$$\hat w_M = w_M - w_M(\alpha_J) = \sum_{(i,j) \ne (0,0)}H_{(i,j)}(P_J)\hat R^i\hat Y^j. \qquad (1)$$
"For $M$ large and then $J$ large" means: first $M$ as in Lemmas 9.109.6, 9.109.7 and 9.109.11, and then $J$ large for this $M$. We put $\xi = X^{2^{M-1}}$, and for $q \in 2^{1-M}\mathbb{Z}$ with $q > 0$ we write $\xi^q = X^{2^{M-1}q}$. So $\hat Y = \xi^2$ and $\hat R = \sum_nc_n\xi^{2^{1-n}}$.

Values of terms. A term $\tau\xi^q$ with $\tau \in K_0^{ac}$ has the value $v_J(\tau\xi^q) = \nu(\tau) + q\gamma_J/2$ and the $\lambda$-value $\nu(\tau) + q\lambda/2$. The two differ by $q(\lambda - \gamma_J)/2$, which tends to $0$. We call $q$ an integer exponent if $q \in \mathbb{Z}$, a half-odd exponent if $q \in \frac12 + \mathbb{Z}$, and a fractional exponent if $q \notin \frac12\mathbb{Z}$. After normalisation the residue of $\xi^q$ is $\bar Z^{2^{M-1}q}$, so by Lemma 9.109.9, part 1, a nonzero sum of such residues with exponents $q \notin \mathbb{Z}$ is not in $k(\bar Z^{2^{M-1}})$.

The expansion rule. By Lemma 9.109.7 and the expansion in the proof of Lemma 9.109.12, the monomials of $H_{(i,j)}(P_J)\hat R^i\hat Y^j$ are the products $\epsilon H_{(i,j)}(P_J)\prod_{l=1}^ic_{n_l}\xi^q$ over the multisets $\{n_1, \dots, n_i\}$, where $\epsilon \in \{0, 1\}$ is a multinomial coefficient modulo 2 and
$$q = \sum_{l=1}^i2^{1-n_l} + 2j.$$
For $J$ large, such a product has the $\lambda$-value $h_{ij} + \sum_le_{n_l} + j\lambda = V_{ij} + \sum_l\varepsilon_{n_l}$, since $\mu_n + 2^{1-n}\lambda/2 = e_n$.

The sample member. This is the member of Example 9.106.24, with the constants of Examples 9.109.16 and 9.115.10. There $\lambda = 1$, $\mu_1 = 5\sqrt2 - 6$, $\mu_2 = 14\sqrt2 - 18$, $\mu_3 = 32 - 21\sqrt2$ and $\mu_4 = 23\sqrt2 - 30$. So $e_1 = 5\sqrt2 - 11/2 = 1.571068$, $e_2 = 14\sqrt2 - 71/4 = 2.048990$, $e_3 = 257/8 - 21\sqrt2 = 2.426515$ and $e_4 = 23\sqrt2 - 479/16 = 2.589412$. Also $\varepsilon_2 = 9\sqrt2 - 49/4 = 0.477922$, $\varepsilon_3 = 301/8 - 26\sqrt2 = 0.855447$ and $\varepsilon_4 = 18\sqrt2 - 391/16 = 1.018344$. Then $3\varepsilon_2 - 2\varepsilon_3 = 79\sqrt2 - 112 \ne 0$, $C_\rho = 3\varepsilon_2 = 27\sqrt2 - 147/4 = 1.433766$ and $2\varepsilon_3 = 1.710895$. We put
$$L = \lambda + C_\rho = 27\sqrt2 - 143/4 = 2.433766.$$
By Example 9.115.10, $\delta \in [2.74998, 2.75010]$. So $g_1 = 2\delta - 2\mu_1 \ge 437499/25000 - 10\sqrt2$, that is $g_1 \ge 3.357824$, and $g_1 - L > 0.924$. The $a_j$ and the $b_n$ are algebraically independent over $\mathbb{F}_2$ (Example 9.115.10). Decimal numbers are rounded down.

### Part A. The level polynomial around ξ and Lemma S

**Definition 9.122.1 (the level polynomial around $\xi$).** Let $w \in K_0[t_1, t_2] \setminus U$. Take $M$ large and then $J$ large, and let $g_\xi \in K_0$ be the coefficient of $\xi$ in $\hat w_M$. If $g_\xi \ne 0$, the *level polynomial around $\xi$* is
$$s = \frac{\hat w_M}{g_\xi} = \xi + \sum_{q \in Q}\sigma_q\xi^q \in K_0(w_M),$$
with a finite set $Q$ of exponents $q \in 2^{1-M}\mathbb{Z}$, $q > 0$, $q \ne 1$, and $\sigma_q \in K_0 \setminus \{0\}$. The set $Q$ and the $\sigma_q$ depend on $J$. The *cost* of $\sigma_q\xi^q$ is $c_q(J) = \nu(\sigma_q) + (q - 1)\lambda/2$, the $\lambda$-value of $\sigma_q\xi^q$ minus that of $\xi$. Put $c_q = \liminf_Jc_q(J)$, with $c_q = \infty$ if $\sigma_q = 0$ for all large $J$. The cost of $\sigma_q\xi^q$ is *exact* if $\nu(\sigma_q)$ does not depend on $J$ for $J$ large. Put
$$\kappa_h = \min\{c_q : q \in \tfrac12 + \mathbb{Z}\}, \qquad \kappa_\tau = \min\{c_q : q \notin \tfrac12\mathbb{Z}\}, \qquad m^* = \min(3\kappa_h, 2\kappa_\tau).$$

Status: a definition of this project from the cp1n research notes, checked by the referee report on them.

This statement is not in Lean.

The exponents lie in the finite set $2^{1-M}\mathbb{Z} \cap (0, \deg w_M]$, so $\kappa_h$ and $\kappa_\tau$ are minima over finite sets. In the applications each $\sigma_q$ is a finite sum of contributions of the expansion rule, each with a value that is constant for $J$ large (Lemma 9.109.7, part 1). When one contribution has the least value, the cost of $\sigma_q\xi^q$ is exact.

**Lemma 9.122.2 (Lemma S: the criterion at one level around $\xi$).** Let $w \in K_0[t_1, t_2] \setminus U$. Assume that for every large $M$ the level polynomial $s$ around $\xi$ satisfies these conditions for $J$ large, with the same $m^*$:

- (S1) $c_q > 0$ for every $q$.
- (S2) $m^* < \infty$ and $3\kappa_h \ne 2\kappa_\tau$.
- (S3) If $3\kappa_h < 2\kappa_\tau$: exactly one half-odd exponent $q_0$ has $c_{q_0} = \kappa_h$, and the cost of $\sigma_{q_0}\xi^{q_0}$ is exact. If $2\kappa_\tau < 3\kappa_h$: for every fractional $q$ with $c_q = \kappa_\tau$, the cost of $\sigma_q\xi^q$ is exact.

Then $\nu(t_2 - a) < \lambda + m^*$ for every $a \in K_0^{ac}(w)$. So $\operatorname{dist}(t_2, K_0(w)) \le \lambda + m^*$.

Status: a result of this project from the cp1n research notes, checked by the referee report on them, which found the proof correct, with its repair, which we apply: in the case $2\kappa_\tau < 3\kappa_h$ the least term at the point $J$ is the square of the fractional monomial of cost $\kappa_\tau$ with the largest exponent.

This statement is not in Lean.

*Proof.* Let $a \in K_0^{ac}(w)$. Take $M$ as in Lemmas 9.109.6 and 9.109.7 and large enough for the hypotheses, and let $a_M$ be as in Lemma 9.109.6. Write $s = \xi + E$ with $E = \sum_{q \in Q}\sigma_q\xi^q$. Put $\kappa_{\min} = \min_qc_q > 0$. There are finitely many exponents, so every strict inequality between the numbers $c_q$ below holds with a gap $\eta > 0$ that does not depend on $J$. We take $J$ so large that $c_q(J) > c_q - \eta/10$ for every $q$, and that the exact costs are equal to their limits. All values in Steps 1 to 3 are $\lambda$-values. The $\lambda$-value of a product of terms is the sum of their $\lambda$-values. When several contributions fall on one exponent, the $\lambda$-value of the sum is at least the least of them. So a lower bound for every contribution is a lower bound for the term.

Step 0 (the residue field). By (S1), $g_\xi\xi$ is the unique least monomial of $\hat w_M$ for $J$ large. After normalisation its residue is $\bar Z^{2^{M-1}}$. By Lemma 9.109.8 the residue field of $K_0^{ac}(w_M) = K_0^{ac}(s)$ is $k(\bar Z^{2^{M-1}})$.

Step 1 (the removal of integer terms). Put $\theta_1 = \xi^2 + s^2$. In characteristic 2, $\theta_1 = \sum_q\sigma_q^2\xi^{2q}$, and the term $\sigma_q^2\xi^{2q}$ has the $\lambda$-value $\lambda + 2c_q(J)$. Fix $V = \lambda + m^* + \eta'$, with $0 < \eta'$ smaller than all the gaps that we use. Given $\theta_k$, let $\tau_p\xi^p$ run over the terms of $\theta_k$ with $p \in \mathbb{Z}$ and $\lambda$-value at most $V$, and put $\theta_{k+1} = \theta_k + \sum\tau_ps^p$. Since $s^p = \xi^p + (s^p - \xi^p)$, the term $\tau_p\xi^p$ cancels, and $\tau_p(s^p - \xi^p)$ takes its place.

- If $p$ is odd, $s^p - \xi^p$ is a sum of products of $p$ factors from $\{\xi\} \cup \{\sigma_q\xi^q\}$, with at least one factor from $E$. Such a product, times $\tau_p$, has the $\lambda$-value of $\tau_p\xi^p$ plus the costs of its factors from $E$.
- If $p = 2^bp'$ with $b \ge 1$ and $p'$ odd, then $s^p = (\xi^{2^b} + \sum_q\sigma_q^{2^b}\xi^{2^bq})^{p'}$, and a factor $\sigma_q^{2^b}\xi^{2^bq}$ costs $2^bc_q(J)$ relative to $\xi^{2^b}$.

So each new term has a $\lambda$-value larger than the term it replaces by more than $\kappa_{\min}/2$. Every term of $\theta_1$ has a $\lambda$-value larger than $\lambda + \kappa_{\min}$. So the terms created in round $k$ have $\lambda$-values larger than $\lambda + (k + 1)\kappa_{\min}/2$. After a number of rounds that does not depend on $J$, no integer term of $\lambda$-value at most $V$ is left. Call the result $\theta$. By construction $\theta = \xi^2 + P(s)$ with $P \in K_0^{ac}[S]$.

Step 2 (bounds by the class of the exponent). Put $\beta = m^* - \min(\kappa_h, \kappa_\tau)$. Every term has a $\lambda$-value larger than $\lambda$. We claim that every term with an odd integer exponent has a $\lambda$-value at least $\lambda + \beta$, and that equality in the limit holds only for $\sigma_{q_0}^2\xi^{2q_0}$ when $3\kappa_h < 2\kappa_\tau$. The odd integer terms come from three sources.

- In $\theta_1$: the terms $\sigma_q^2\xi^{2q}$ with $q$ half-odd, of $\lambda$-value $\lambda + 2c_q(J)$, at least $\lambda + 2\kappa_h$ in the limit. If $\kappa_h \le \kappa_\tau$, then $\beta = \min(2\kappa_h, 2\kappa_\tau - \kappa_h) \le 2\kappa_h$, with $\beta = 2\kappa_h$ exactly when $3\kappa_h < 2\kappa_\tau$. If $\kappa_\tau < \kappa_h$, then $\beta = \kappa_\tau < 2\kappa_h$. By (S3), when $3\kappa_h < 2\kappa_\tau$ the only such term with the limit $\lambda + 2\kappa_h$ is $\sigma_{q_0}^2\xi^{2q_0}$.
- From the removal of an odd integer term with an odd $p$: the new terms are larger than the removed term, so the claim follows by induction on the rounds.
- From the removal of a term with an even $p = 2^bp'$: an odd exponent needs a factor with $2^bq \notin 2\mathbb{Z}$, so with $q \notin \mathbb{Z}$, of cost $2^bc_q \ge 2\min(\kappa_h, \kappa_\tau)$. So the $\lambda$-value is larger than $\lambda + 2\min(\kappa_h, \kappa_\tau) \ge \lambda + \beta$.

Now the terms with a non-integer exponent.

- In $\theta_1$: the terms $\sigma_q^2\xi^{2q}$ with $q$ fractional, of $\lambda$-value at least $\lambda + 2\kappa_\tau \ge \lambda + m^*$ in the limit.
- From the removal of a term with an even $p = 2^bp'$: a non-integer exponent needs a factor with $2^bq \notin \mathbb{Z}$, so $q$ is fractional, and the $\lambda$-value is larger than $\lambda + 2^b\kappa_\tau \ge \lambda + 2\kappa_\tau \ge \lambda + m^*$.
- From the removal of an odd integer term of $\lambda$-value $v_0$ with an odd $p$: some factor has $q \notin \mathbb{Z}$, of cost at least $\min(\kappa_h, \kappa_\tau)$. With one factor from $E$ the $\lambda$-value is at least $v_0 + \min(\kappa_h, \kappa_\tau) \ge \lambda + \beta + \min(\kappa_h, \kappa_\tau) = \lambda + m^*$. With two or more factors from $E$ it is larger, by at least $\kappa_{\min}$.

Step 3 (the least term). First let $3\kappa_h < 2\kappa_\tau$. Then $m^* = 3\kappa_h$, $\beta = 2\kappa_h$ and $\kappa_\tau > 3\kappa_h/2 > \kappa_h$. By Step 2, a non-integer term reaches the limit $\lambda + 3\kappa_h$ only through the removal, with an odd $p$, of a term of limit $\lambda + 2\kappa_h$, with one factor from $E$ of cost exactly $\kappa_h$. The removed term is $\sigma_{q_0}^2\xi^{2q_0}$. It is removed in round 1 with the coefficient $\sigma_{q_0}^2$, because $\theta_1$ has one term at each exponent. Here $p = 2q_0$ is odd. A fractional factor costs $\kappa_\tau > \kappa_h$, and the only half-odd factor of cost $\kappa_h$ is $\sigma_{q_0}\xi^{q_0}$, by (S3). The coefficient of $\xi^{p-1}\cdot\sigma_{q_0}\xi^{q_0}$ in $s^p - \xi^p$ is $p \equiv 1$. So the only contribution of limit $\lambda + 3\kappa_h$ is
$$T_1 = \sigma_{q_0}^3\xi^{3q_0 - 1},$$
with the half-odd exponent $3q_0 - 1$ and an exact $\lambda$-value.

Next let $2\kappa_\tau < 3\kappa_h$. If $\kappa_\tau < \kappa_h$, then $\beta = \kappa_\tau$, and every odd integer term has a $\lambda$-value larger than $\lambda + \kappa_\tau$ by a fixed gap ($\theta_1$ gives at least $\lambda + 2\kappa_h$). So a removal with an odd $p$ gives non-integer terms larger than $\lambda + 2\kappa_\tau$. If $\kappa_h \le \kappa_\tau$, every odd integer term is at least $\lambda + 2\kappa_h$, and $2\kappa_h > 2\kappa_\tau - \kappa_h = \beta$. So a removal with an odd $p$ gives non-integer terms of $\lambda$-value at least $\lambda + 3\kappa_h > \lambda + m^*$. In both cases the only contributions of limit $\lambda + m^* = \lambda + 2\kappa_\tau$ are the squares $\sigma_q^2\xi^{2q}$ in $\theta_1$ of the fractional monomials of cost $\kappa_\tau$. Their exponents $2q$ are distinct and not integers, and their $\lambda$-values are exactly $\lambda + 2\kappa_\tau$. Their values at the point $J$ are $\lambda + 2\kappa_\tau - q(\lambda - \gamma_J)$. So the one with the largest $q$ has the least value. Call it $T_2$.

In both cases let $T = \rho\xi^{p}$ be $T_1$ or $T_2$. Every other term of $\theta$ has a $\lambda$-value larger than $\lambda + m^*$ by a fixed gap, or it is an integer term of $\lambda$-value larger than $V$, or (in the second case) it is another square of the same $\lambda$-value with a smaller exponent. The exponents are bounded independently of $J$. So for $J$ large $T$ is the unique least term of $\theta$, with
$$v_J(\theta) = v_J(T) = \lambda + m^* - \frac p2(\lambda - \gamma_J) < \lambda + m^*,$$
and the residue of $\theta/\rho\pi_J^{2^{M-1}p}$ is $\bar Z^{2^{M-1}p}$ with $p \notin \mathbb{Z}$.

Step 4 (the obstruction). By Lemma 9.109.6, $\nu(t_2 - a) = v_J(Y - a_M)$. Now $Y - a_M = \hat Y + Y(\alpha_J) - a_M = \theta + \psi$ with $\psi = P(s) + Y(\alpha_J) - a_M \in K_0^{ac}(w_M)$. By Step 3 and Lemma 9.109.9, part 1, the residue of $\theta/\rho\pi_J^{2^{M-1}p}$ is not in $k(\bar Z^{2^{M-1}})$. By Lemma 9.109.9, part 2, with $N = 2^{M-1}$ from Step 0, $v_J(\theta + \psi) \le v_J(\theta) < \lambda + m^*$. $\square$

**Remark 9.122.3 (relation to Section 9.108).** Lemma 9.122.2 is a version of the process before Lemma 9.108.14 for an entry that is not additive. There the terms are removed with the additive polynomial $A$. Here they are removed with powers of $s$. So the part of $w$ that is not additive never has to be bounded on its own, and that bound is what the condition (L1c) of Theorem 9.109.15 was for. The number of removal rounds does not matter: the exact check of Example 9.122.23 counts three rounds where the hand count for $w_I$ counts two passes after $\theta_1$, and the surviving term is the same.

### Part B. The leading pair (1, 0)

**Theorem 9.122.4 (the leading pair $(1, 0)$).** Let $F$ be a member of the family with $3\varepsilon_2 \ne 2\varepsilon_3$. Let $w \in K_0[t_1, t_2] \setminus U$ have the leading pair $(1, 0)$. Then $\nu(t_2 - a) < \lambda + C_\rho$ for every $a \in K_0^{ac}(w)$, and
$$\operatorname{dist}(t_2, K_0(w)) \le \lambda + C_\rho = \nu(\rho_2) + \frac\lambda4 \le 2e_3 - 2\mu_1 < g_1 \le \operatorname{dist}(t_2, K_0(w)^{ac}),$$
with $\rho_2 = (c_2^3 + c_1c_3^2)/c_1^3$ as in Theorem 9.108.13. So $t_2$ has algebraic type over $K_0(w)$, and $w$ fails. The entry $w$ is blocked with the witness $t_2$, and so is every element of $K_0(w) \setminus K_0$. No condition on $\operatorname{ex}(w)$ is needed. In the sample member the bound is $L = 2.433766$, against $g_1 \ge 3.357824$.

Status: a result of this project from the cp1n research notes, checked by the referee report on them, which found the proof correct, with its repairs A1 and A2, which we apply: the hypothesis $3\varepsilon_2 \ne 2\varepsilon_3$ is also needed for the containment of Remark 9.122.6, and the lower bound for $g_1$ in the sample member is $3.357824$, from the bracket for $\delta$ of Example 9.115.10.

This statement is not in Lean.

*Proof.* The pair $(1, 0)$ has the least weight 1. Since it is the leading pair, it is the only pair with $V_{ij} = V^*$, so $V_{ij} > V_{10}$ for every other pair. Put $\eta_0 = \min\{V_{ij} - V_{10} : (i, j) \ne (1, 0)\} > 0$. Take $M \ge 3$ large and then $J$ large. By the expansion rule, a contribution to (1) from $(i, j)$ and $\{n_l\}$ has the $\lambda$-value $V_{ij} + \sum_l\varepsilon_{n_l}$ and the exponent $\sum_l2^{1-n_l} + 2j$.

The coefficient $g_\xi$. A contribution at the exponent 1 comes from $(1, 0)$ only with $n = 1$, with the $\lambda$-value $V_{10}$, or from another pair, with a $\lambda$-value at least $V_{10} + \eta_0$. So $g_\xi \ne 0$, its $\lambda$-value is exactly $V_{10}$ for $J$ large, and the cost of a contribution to $s$ is $(V_{ij} - V_{10}) + \sum_l\varepsilon_{n_l}$.

Half-odd exponents. The sum $\sum_l2^{1-n_l}$ is in $\frac12 + \mathbb{Z}$ only if some $n_l = 2$ or at least two $n_l \ge 3$. So the cost is at least $(V_{ij} - V_{10}) + \min(\varepsilon_2, 2\varepsilon_3) = (V_{ij} - V_{10}) + \varepsilon_2$. Equality holds only for $(1, 0)$ with $n = 2$, at the exponent $\frac12$, with the coefficient $c_2H_{(1,0)}(P_J)/g_\xi$. Every other contribution with a half-odd exponent costs at least $\min(\varepsilon_2 + \eta_0, 2\varepsilon_3) > \varepsilon_2$. So $\kappa_h = \varepsilon_2$, the exponent $q_0 = \frac12$ is the only half-odd exponent of cost $\kappa_h$, and its cost is exact.

Fractional exponents. These need some $n_l \ge 3$. So the cost is at least $(V_{ij} - V_{10}) + \varepsilon_3$, with equality only for $(1, 0)$ with $n = 3$, at the exponent $\frac14$. So $\kappa_\tau = \varepsilon_3$, at $\xi^{1/4}$ only, with an exact cost. Every other fractional monomial costs at least $\min(\varepsilon_4, \varepsilon_3 + \eta_0) > \varepsilon_3$.

Integer exponents $q \ne 1$. The pair $(1, 0)$ gives only the exponents $2^{1-n}$, so these come from other pairs, with cost at least $\eta_0 > 0$.

So (S1) to (S3) hold for every large $M$, with $m^* = \min(3\varepsilon_2, 2\varepsilon_3) = C_\rho$, and (S2) holds because $3\varepsilon_2 \ne 2\varepsilon_3$. Lemma 9.122.2 gives $\nu(t_2 - a) < \lambda + C_\rho$. The least term of Step 3 is $(c_2/c_1)^3\xi^{1/2}$ up to a factor of value $0$ if $3\varepsilon_2 < 2\varepsilon_3$, as in the sample member, and $(c_3/c_1)^2\xi^{1/2}$ up to such a factor if $2\varepsilon_3 < 3\varepsilon_2$.

The chain. Since $3\varepsilon_2 \ne 2\varepsilon_3$, the two summands $c_2^3/c_1^3$ and $c_3^2/c_1^2$ of $\rho_2$ have different values, and a short computation with $\mu_n = e_n - \lambda/2^n$ gives $\nu(\rho_2) + \lambda/4 = \lambda + \min(3\varepsilon_2, 2\varepsilon_3) = \lambda + C_\rho$. Next $\lambda + C_\rho \le \lambda + 2\varepsilon_3 = 2e_3 - 2\mu_1$, and $2e_3 - 2\mu_1 < 2\delta - 2\mu_1 = g_1$ by (F1).

The lower bound. Lemma 9.109.12 with $d = 1$ gives $\operatorname{dist}(t_2, K_0(w)^{ac}) \ge \lambda + 2(\varphi_\infty - V_{10})$. For each $(i, 0) \in S(H)$, $h_{i0} + i\delta - V_{10} = (V_{i0} - V_{10}) + i(\delta - e_1) \ge \delta - e_1$. So $\operatorname{dist}(t_2, K_0(w)^{ac}) \ge \lambda + 2\delta - 2e_1 = g_1$.

By Lemma 9.109.4, $t_2$ is transcendental over $K_0(w)$. The test (T) of the proof of Proposition 9.108.5 gives the algebraic type, and Corollary 9.108.3 gives that $w$ is the first entry of no generating good pair and of no henselian good pair. The entry $w$ is blocked with the witness $t_2$, and Theorem 9.115.5, part (d), gives the last claim. In the sample member $3\varepsilon_2 < 2\varepsilon_3$, and the numbers are those of the Setting. $\square$

**Corollary 9.122.5 (closed entries with the leading pair $(1, 0)$).** Let $F$ and $w$ be as in Theorem 9.122.4, and let $w \in \mathcal{G}$. Then $w$ is a blocked closed entry. By Proposition 9.115.15, $h(K_0(w))$ is not algebraically maximal, and every $s \in F$ with $F = K_0(w, s)$ has algebraic type over $K_0(w)$. If $w$ is of class I, it gives no point of Theorem 9.115.5, part (a).

Status: a result of this project from the cp1n research notes, checked by the referee report on them, with its repair, which we apply: the corollary is restricted to $w \in \mathcal{G}$.

This statement is not in Lean.

*Proof.* Theorem 9.122.4 shows that $w$ is blocked, and $w \in \mathcal{G}$ by hypothesis. Proposition 9.115.15 gives the rest. $\square$

The case $w \notin \mathcal{G}$. Let $g$ be the closed entry of $w$, with $C_w = K_0(g)$ (Lemma 9.115.4). Then $K_0(w) \subseteq K_0(g) \subseteq F$, and $K_0(g)$ is algebraic over $K_0(w)$. So $K_0(g)^{ac} = K_0(w)^{ac}$, and the lower bound $g_1 \le \operatorname{dist}(t_2, K_0(g)^{ac})$ holds for $g$. The upper bound of Theorem 9.122.4 holds for the elements $a \in K_0^{ac}(w)$, and $g$ need not lie in $K_0^{ac}(w)$. For example, $w = g^2$ gives $g \notin K_0^{ac}(w)$. This only shows how the inclusion can fail, since a square has no pair $(1, 0)$. So we do not claim that $g$ is blocked, unless a theorem of this section or of Sections 9.108, 9.109 and 9.115 applies to $g$ itself. The referee report on the cp1n notes places this gap in the lower bound. In fact the lower bound transfers and the upper bound does not. The repair is the same in both readings: restrict to $w \in \mathcal{G}$, or apply the theorems to $g$ directly.

**Remark 9.122.6 (containment, and the case $3\varepsilon_2 = 2\varepsilon_3$).** In a member with $3\varepsilon_2 \ne 2\varepsilon_3$, Theorem 9.122.4 contains Theorem 9.109.15: it gives the same bound with no condition (L1c). In such a member it also gives the bound $\nu(\rho_2) + \lambda/4$ of Theorem 9.108.15 ($n^* = 1$) for the additive entries with the leading pair $(1, 0)$. Both statements need the hypothesis $3\varepsilon_2 \ne 2\varepsilon_3$ of the theorem. When $3\varepsilon_2 = 2\varepsilon_3$, the terms $T_1$ and $T_2$ of Lemma 9.122.2 lie at the same exponent $\xi^{1/2}$. The leading part of their coefficient $\sigma_{q_0}^3 + \sigma_f^2$, with $\sigma_f$ the coefficient at $\xi^{1/4}$, is a multiple of $\rho_2$, and it can cancel. If $\nu(\rho_2)$ is known exactly, the case may close in the same way. This is not proved here. The sample member has $3\varepsilon_2 \ne 2\varepsilon_3$.

### Part C. The weight-2 class and mixed entries

Write $\hat w_M = G(\hat Y) + B$, where $G(D) = \sum_{j \ge 1}g_jD^j \in K_0[D]$ collects the monomials $X^r$ of $\hat w_M$ with $2^M \mid r$, and $B$ collects the others.

**Lemma 9.122.7 (Lemma 8A: the criterion at one level around $\hat Y$).** Let $w \in K_0[t_1, t_2] \setminus U$. Assume that for every large $M$, and then for all large $J$:

- (i) $g_1 \ne 0$, and $\nu(g_j) + j\gamma_J > \nu(g_1) + \gamma_J$ for every $j \ge 2$;
- (ii) $v_J(B) > \nu(g_1) + \gamma_J$.

Then for every $a \in K_0^{ac}(w)$ and every large $J$, $\nu(t_2 - a) \le v_J(B) - \nu(g_1)$. So $\operatorname{dist}(t_2, K_0(w)) \le \liminf_J(v_J(B) - \nu(g_1))$.

Status: a result of this project from the cp1m research notes, checked by the referee report on them, which found the proof correct, with its repair R7, which we apply: the hypotheses are for every large $M$, and then for all large $J$.

This statement is not in Lean.

*Proof.* Let $a \in K_0^{ac}(w)$, and take $M$ as in Lemma 9.109.6 and large for the hypotheses. By (i) and (ii), $g_1\hat Y$ is the unique least monomial of $\hat w_M$. After normalisation its residue is $\bar Z^{2^M}$, so by Lemma 9.109.8 the residue field of $K_0^{ac}(w_M)$ is $k(\bar Z^{2^M})$. The initial form of $B$ is a nonzero sum of monomials $X^r$ with $2^M \nmid r$. After normalisation its residue is a nonzero polynomial in $\bar Z$ with no exponent divisible by $2^M$. By Lemma 9.109.9, part 1, it is not in $k(\bar Z^{2^M})$.

By Lemma 9.109.6, $\nu(t_2 - a) = v_J(Y - a_M) = v_J(\hat Y - b)$ with $b = a_M - Y(\alpha_J) \in K_0^{ac}(w_M)$. Put $\beta_J = v_J(B) - \nu(g_1)$. By (ii), $\beta_J > \gamma_J$. Suppose that $v_J(\hat Y - b) > \beta_J$. Then $v_J(b) = v_J(\hat Y) = \gamma_J$. For $j \ge 2$ the quotient $(\hat Y^j - b^j)/(\hat Y - b)$ has a value at least $(j - 1)\gamma_J$. With (i) this gives $v_J(G(\hat Y) - G(b)) = \nu(g_1) + v_J(\hat Y - b) > v_J(B)$. Put $\psi = \hat w_M + G(b) \in K_0^{ac}(w_M)$. In characteristic 2, $B + \psi = G(\hat Y) + G(b)$. So $v_J(B + \psi) > v_J(B)$. This contradicts Lemma 9.109.9, part 2, with $\theta = B$. So $\nu(t_2 - a) = v_J(\hat Y - b) \le \beta_J$. $\square$

The split $\hat w_M = G + B$ also exists on one level for a rational $\hat w_M$, since $K_0(X) = \bigoplus_{0 \le r < 2^M}X^rK_0(\hat Y)$. The divided difference step for a rational $G$ is not proved. So Lemma 9.122.7 is a statement on polynomial entries only.

Let $S'' = \{(i, j) \in S(H) : i \ge 1\}$. The pairs $(0, j)$ give only monomials $\hat Y^j$, which lie in $G$. For $(i, j) \in S''$ write $i = 2^bi'$ with $i'$ odd, and put
$$W_{ij} = V_{ij} + 2^b(e_{b+1} - e_1), \qquad \operatorname{bwt}(i, j) = i + 2j + 1 - 2^b.$$
The number $\operatorname{bwt}(i, j)$ is odd. We call it the *B-weight* of the pair.

**Lemma 9.122.8 (Lemma B: the value of $B$).** Let $(i, j) \in S''$. For $M$ large and then $J$ large, the part in $B$ of $H_{(i,j)}(P_J)\hat R^i\hat Y^j$ has exactly one monomial of least value. Its exponent is $2^{M-1}\operatorname{bwt}(i, j)$, and its value is
$$W_{ij}(J) = W_{ij} - \frac{\operatorname{bwt}(i, j)}2(\lambda - \gamma_J).$$

Status: a result of this project from the cp1m research notes, checked by the referee report on them, which found the proof correct and checked it pair by pair at $M = 5$.

This statement is not in Lean.

*Proof.* Put $\ell_n(\gamma) = \mu_n + \gamma/2^n = e_n - (\lambda - \gamma)/2^n$. For $\gamma < \lambda$, $\ell_n(\gamma)$ increases strictly with $n$, by the inequalities (1) before Definition 9.108.10. The Frobenius map is additive, so $\hat R^{2^b} = L_b(\hat Y) + \hat R_{b+1}$ with
$$L_b = \sum_{n=1}^bc_n^{2^b}\hat Y^{2^{b-n}}, \qquad \hat R_{b+1} = \sum_{n=b+1}^Mc_n^{2^b}X^{2^{M-n+b}}.$$
All exponents of $L_b(\hat Y)$ are divisible by $2^M$, and no exponent of $\hat R_{b+1}$ is. Then $\hat R^i = \sum_k\binom{i'}{k}L_b^{i'-k}\hat R_{b+1}^k$.

If $b = 0$, then $L_0 = 0$ and $\hat R^i = \hat R^{i'}$. Its least monomial is $(c_1X^{2^{M-1}})^{i'}$, at the exponent $2^{M-1}i'$ with $i'$ odd, so it lies in $B$. Here $W_{ij} = V_{ij}$ and $\operatorname{bwt}(i, j) = i + 2j$.

Let $b \ge 1$. The term $k = 0$ lies in $G$. The term $k = 1$ has the coefficient $i' \equiv 1$, and all its exponents are $\equiv 2^{M-n+b} \not\equiv 0$ modulo $2^M$, so it lies in $B$. Under a Gauss valuation the initial form of a product is the product of the initial forms. The initial form of $L_b$ is $c_1^{2^b}\hat Y^{2^{b-1}}$, and that of $\hat R_{b+1}$ is $c_{b+1}^{2^b}X^{2^{M-1}}$, since $\ell_n(\gamma_J)$ increases with $n$. So the term $k = 1$ has the unique least monomial $(c_1^{2^b}\hat Y^{2^{b-1}})^{i'-1}c_{b+1}^{2^b}X^{2^{M-1}}$. The terms with $k \ge 2$ have values at least $(i' - k)2^b\ell_1 + k2^b\ell_{b+1} > (i' - 1)2^b\ell_1 + 2^b\ell_{b+1}$.

Multiply by $H_{(i,j)}(P_J)\hat Y^j$, and use $\nu(H_{(i,j)}(P_J)) = h_{ij}$ for $J$ large (Lemma 9.109.7, part 1). The exponent is $2^{M-1}((i' - 1)2^b + 1 + 2j) = 2^{M-1}\operatorname{bwt}(i, j)$. The value is $h_{ij} + (i - 2^b)\ell_1(\gamma_J) + 2^b\ell_{b+1}(\gamma_J) + j\gamma_J$, and this is $W_{ij} - \frac12\operatorname{bwt}(i, j)(\lambda - \gamma_J)$. $\square$

**Definition 9.122.9 (the B-leading pair and B-ties).** The *B-leading pair* $b^*$ of $w$ is the pair of $S''$ with the least $W_{ij}$ and, among those, the largest $\operatorname{bwt}(i, j)$, if there is exactly one such pair. Then we put $W^* = W_{b^*}$ and $\beta^* = \operatorname{bwt}(b^*)$. Two pairs of $S''$ with the same $W$ and the same B-weight, both least in this order, form a *B-tie*. Their least monomials have the same exponent and the same value at every $J$, so they can cancel.

Status: a definition of this project from the cp1m research notes, checked by the referee report on them.

This statement is not in Lean.

**Corollary 9.122.10 (the value of $B$).** If $w$ has a B-leading pair, then for $M$ large and then $J$ large,
$$v_J(B) = W^* - \frac{\beta^*}2(\lambda - \gamma_J).$$

Status: a result of this project from the cp1m research notes, checked by the referee report on them, which found the proof correct.

This statement is not in Lean.

*Proof.* A pair with $W_{ij} > W^*$, or with $W_{ij} = W^*$ and a smaller B-weight, has all its B-monomials of value larger than $W^*(J)$ for $J$ large, by Lemma 9.122.8. Within $b^*$ the least B-monomial is unique, by Lemma 9.122.8. So the monomial of value $W^*(J)$ does not cancel. $\square$

Put $\Gamma_2 = c_1^2H_{(2,0)} + H_{(0,1)} \in K_0[X_1, X_2]$ and $h_\Gamma = \nu(\Gamma_2(R_1, t_2))$, with $h_\Gamma = \infty$ if $\Gamma_2 = 0$. Since $c_1^2H_{(2,0)}(R_1, t_2)$ has the value $V_{20} - \lambda$ and $H_{(0,1)}(R_1, t_2)$ has the value $V_{01} - \lambda$, always $h_\Gamma + \lambda \ge \min(V_{20}, V_{01}) \ge V^*$.

**Theorem 9.122.11 (Theorem 8: the weight-2 class).** Let $w = H(R_1, t_2) \in K_0[t_1, t_2] \setminus U$, and assume:

- (a) every pair of $S(H)$ with $V_{ij} = V^*$ has weight at most 2;
- (b) $h_\Gamma + \lambda = V^*$, that is, the weight-2 part $\Gamma_2$ does not cancel;
- (c) $w$ has a B-leading pair $b^*$.

Then $\nu(t_2 - a) < W^* - V^* + \lambda$ for every $a \in K_0^{ac}(w)$, and
$$\operatorname{dist}(t_2, K_0(w)) \le W^* - V^* + \lambda < \lambda + \varphi_\infty - V^* \le \operatorname{dist}(t_2, K_0(w)^{ac}).$$
So $t_2$ has algebraic type over $K_0(w)$, and $w$ fails. The entry $w$ is blocked, and every element of $K_0(w) \setminus K_0$ is blocked. The conclusion of (C4) holds at $w$ by Proposition 9.115.15. This is not (C4) of Proposition 9.111.29 in full.

Status: a result of this project from the cp1m research notes, checked by the referee report on them, which found the proof correct, with its repair R1, which we apply: the citations are to Theorem 9.115.5, part (d), and Proposition 9.115.15, and the word for an entry that fails is "blocked".

This statement is not in Lean.

*Proof.* Take $M$ large and then $J$ large.

Step 1 (the coefficient $g_1$). The coefficient $g_1$ of $\hat Y = X^{2^M}$ gets $H_{(0,1)}(P_J)$ from $(0, 1)$ and $c_1^2H_{(2,0)}(P_J)$ from $(2, 0)$, the term $n = 1$ of $\hat R^2$. It gets nothing from $(1, 0)$, since all exponents of $\hat R$ are less than $2^M$, and nothing from the pairs with $i, j \ge 1$, since their exponents are larger than $2^M$. From $(i, 0)$ with $i \ge 3$ it gets products $\prod_lc_{n_l}X^{2^{M-n_l}}$ with $\sum_l2^{-n_l} = 1$. Not all $n_l$ are 1, so such a product has the $\lambda$-value $V_{i0} + \sum_l\varepsilon_{n_l} \ge V^* + \varepsilon_2$. As in Lemma 9.109.7, part 1, $\nu(\Gamma_2(P_J)) = h_\Gamma$ for $J$ large. So by (b), $\nu(g_1) = h_\Gamma = V^* - \lambda$ for $J$ large.

Step 2 (hypothesis (i) of Lemma 9.122.7). A monomial $\hat Y^j$ with $j \ge 2$ comes from a pair $(i, j')$ with a $\lambda$-value at least $V_{ij'}$. If $V_{ij'} > V^*$, then for $J$ large its value is larger than $V^* - (\lambda - \gamma_J) = \nu(g_1) + \gamma_J$, since $j$ is bounded. If $V_{ij'} = V^*$, then by (a) the pair is $(0, 1)$, $(2, 0)$ or $(1, 0)$, and these give no monomial $\hat Y^j$ with $j \ge 2$. The part in $G$ of $\hat R^2$ is $c_1^2\hat Y$.

Step 3 (hypothesis (ii)). By Corollary 9.122.10, $v_J(B) = W^* - (\beta^*/2)(\lambda - \gamma_J)$. Every $W_{ij} \ge V_{ij} \ge V^*$. If $W^* > V^*$, (ii) holds for $J$ large. If $W^* = V^*$, then $b = 0$ for $b^*$ and $V_{b^*} = V^*$, so by (a) $b^* = (1, 0)$ and $\beta^* = 1$. Then $v_J(B) = V^* - (\lambda - \gamma_J)/2 > V^* - (\lambda - \gamma_J) = \nu(g_1) + \gamma_J$.

Step 4 (the upper bound). Lemma 9.122.7 gives
$$\nu(t_2 - a) \le v_J(B) - \nu(g_1) = W^* - V^* + \lambda - \frac{\beta^*}2(\lambda - \gamma_J) < W^* - V^* + \lambda.$$

Step 5 (the lower bound). We follow the proof of Lemma 9.109.12, with $d = 2$ and $\Gamma_2$ in place of the leading coefficient. Let $f_N$ and the coefficient $A_m$ of $\omega^m$, $m = 2^N$, be as there. A contribution to $A_m$ comes from $(i, j)$ and $\{n_l\}$ with $\sum_l2^{-n_l} + j = 1$. The contributions with all $n_l = 1$ come from the pairs of weight 2, and they add up to $\Gamma_2(\mathrm{pt}_N)$. By (F2), as in Lemma 9.109.7, part 1, its value is $h_\Gamma = V^* - \lambda$ for $N$ large. Every other contribution has the value $V_{ij} + \sum_l\varepsilon_{n_l} - \lambda \ge V^* + \varepsilon_2 - \lambda$. So $\nu(A_m) = V^* - \lambda$ for $N$ large. The Newton polygon over the algebraically closed field $\mathbb{M}$ [Kuh-book] gives a root $\omega_0$ of $f_N$ with
$$\nu(\omega_0^{2^N}) \ge 2^N\frac{\varphi_N - V^* + \lambda}{2^N} = \varphi_N - V^* + \lambda.$$
As in Lemma 9.109.12, $t_2 + \omega_0^{2^N}$ is algebraic over $K_0(w)$. Let $N \to \infty$. Then $\operatorname{dist}(t_2, K_0(w)^{ac}) \ge \lambda + \varphi_\infty - V^*$.

Step 6 (the comparison). Some $H_{(i,0)}$ is not zero, because $H$ depends on $X_1$ (Lemma 9.109.4, part 3). So $\varphi_\infty = h_{i_0,0} + i_0\delta$ for some $(i_0, 0) \in S''$. Write $i_0 = 2^bi'$. Then $W^* \le W_{i_0,0} = h_{i_0,0} + (i_0 - 2^b)e_1 + 2^be_{b+1} < h_{i_0,0} + i_0\delta = \varphi_\infty$, since all $e_n < \delta$.

By Lemma 9.109.4, $t_2$ is transcendental over $K_0(w)$. The test (T) gives the algebraic type. Theorem 9.115.5, part (d), and Proposition 9.115.15 give the rest. $\square$

**Corollary 9.122.12 (containment).**

1. Theorem 9.122.11 contains Theorem 9.109.14. Let $(0, 1)$ be the leading pair, and let the rest $S'$ have a leading pair $b$ of odd weight. Then (a) and (b) hold, $b \in S''$ with $b = (i, j)$, $i$ odd, so $W_b = V_b \le W$ for all of $S''$, and $b^* = b$. The bound $W^* - V^* + \lambda = V_b - V_{01} + \lambda$ is that of Theorem 9.109.14.
2. Theorem 9.122.11 contains Theorem 9.115.8 when no $q_{2^m}$ cancels. Let $w = t_1^{2^s} + Q(t_2)$. Then $S'' = \{(2^s, 0)\}$, $b^* = (2^s, 0)$, $W^* = 2^se_{s+1}$ and $\beta^* = 1$. For $s = 0$: $\Gamma_2 = q_1$, and (a) and (b) together are equivalent to (H1), (H2) and (H3). For $s = 1$: $\Gamma_2 = Q^{[1]} + c_1^2 = q_1$. For $s \ge 2$: $H_{(2,0)} = 0$ and $\Gamma_2 = Q^{[1]}$. Let $s \ge 1$, and assume that no $q_{2^m}$ cancels, that is, $Q^{[2^m]}(t_2)$ and $c_{s-m}^{2^s}$ do not cancel each other. Then (H2) gives $V_1 < V_{2^s} \le 2^s\lambda < 2^se_1$. For $s \ge 2$ the summand $c_s^{2^s}$ of $q_1$ has the value $2^s\mu_s$, and $2^s\mu_s + \lambda = 2^se_s > V_1$, so $V_1 = V_{01}$ and $(0, 1)$ is the only pair at $V^*$. In all cases (a), (b) and (c) hold, (H3) holds without being assumed, and the bound $W^* - V^* + \lambda = \lambda + 2^se_{s+1} - V_1$ is that of Theorem 9.115.8. If some $q_{2^m}$ cancels, Theorem 9.115.8 is still needed for the containment. Theorem 9.122.11 may still apply to such an entry directly, as for Example 9.115.10, part 5, where $q_2 = \kappa X$ (Example 9.122.13, part 3).
3. Mixed entries $w = H(t_1^{2^s}, t_2)$. In terms of $R_1$, every $i$ with $(i, j) \in S''$ is divisible by $2^s$, by Lucas's theorem, since $t_1^{2^s} = R_1^{2^s} + c_0^{2^s}t_2^{2^s}$. So $b \ge s$ and $W_{ij} \ge V_{ij} + 2^s(e_{s+1} - e_1)$. Theorem 9.122.11 applies when (a), (b) and (c) hold.

Status: a result of this project from the cp1m research notes, checked by the referee report on them, which found it correct, with its repair R3, which we apply: in part 2 the number $2^se_s$ is a value, (H1) belongs to (b) for $s = 0$, and for $s \ge 1$ with no cancellation (H3) holds without being assumed.

This statement is not in Lean.

*Proof.* (1) By Definition 9.109.10, $(0, 1)$ is the only pair at $V^*$, so (a) holds, and $V_{20} > V^*$ gives $h_\Gamma + \lambda = V_{01} = V^*$, which is (b). The pair $b$ has odd weight $i + 2j$, so $i$ is odd and $W_b = V_b$, with B-weight $i + 2j$. Every pair of $S''$ lies in $S'$, so $W \ge V \ge V_b$, and a pair with $W = V_b$ has $V = V_b$ and $b = 0$, so it is $b$, by the uniqueness of the leading pair of $S'$.

(2) Here $H = X_1^{2^s} + c_0^{2^s}X_2^{2^s} + Q(X_2)$, $H_{(2^s,0)} = 1$ and $H_{(0,j)}$ is $Q^{[j]}$ plus the Hasse derivative of $c_0^{2^s}X^{2^s}$. So $V_{2^s,0} = 2^se_1$, $W_{2^s,0} = 2^se_1 + 2^s(e_{s+1} - e_1) = 2^se_{s+1}$ and $\operatorname{bwt} = 2^s + 1 - 2^s = 1$. For $s = 0$ the pairs are $(1, 0)$, at $V_{10} = e_1$, and $(0, j)$ with $H_{(0,j)} = q_j$, at $V_{0j} = V_j$. Condition (b) says $q_1 \ne 0$ and $V_1 = V^*$, so (H1), and $V_1 \le e_1$, which is (H3). Then (a) says $V_j > V_1$ for $j \ge 2$, which is (H2). The converse is the same reading. For $s \ge 1$, $q_{2^s} = Q^{[2^s]} + c_0^{2^s}$ with no cancellation has a value at most $\nu(c_0^{2^s}) = 0$, so $V_{2^s} \le 2^s\lambda < 2^se_1 \le 2^se_{s+1}$. For $0 < m < s$, the Hasse derivative of order $2^m$ of $X^{2^s}$ is $0$, so $H_{(0,2^m)} = Q^{[2^m]}$, and with no cancellation $V_{0,2^m} \ge V_{2^m} > V_1$. The other $H_{(0,j)}$ with $j \ge 2$ are $q_j$, and $V_{0j} = V_j > V_1$ by (H2). The statements on $\Gamma_2$ follow from $\binom{2^s}2 \equiv 0$ for $s \ge 2$. For $s = 1$, $V_1 < 2e_1 = \nu(c_1^2) + \lambda$ gives $V_{01} = V_1$. In all cases $V^* = V_1 = V_{01}$, $(0, 1)$ is the only pair at $V^*$, and (a), (b) and (c) hold.

(3) The Hasse derivative of order $i$ of $X_1^{2^sk}$ is $\binom{2^sk}iX_1^{2^sk - i}$, and by Lucas's theorem the coefficient is even unless $2^s \mid i$. $\square$

**Example 9.122.13 (entries of the sample member).** All numbers are exact. The upper bound is $W^* - V^* + \lambda$ and the lower bound is $\lambda + \varphi_\infty - V^*$, from Theorem 9.122.11.

1. $w = t_1 + t_2^3$. Here $V^* = 1$ at $(0, 1)$, $b^* = (1, 0)$ and $W^* = e_1$. The bounds are $e_1 = 1.571068$ against $\delta$, as in Example 9.109.16.
2. $w = t_1 + \kappa't_2 + \kappa t_2^3$ of Example 9.115.10, part 4. Here $V^* = -1$ at $(0, 1)$ and $b^* = (1, 0)$. The bounds are $5\sqrt2 - 7/2 = 3.571068$ against $\delta + 2$.
3. $w = R_1^2 + \kappa t_2^3$ with $\nu(\kappa) = 3$, of Example 9.115.10, part 5. Here $H = X_1^2 + \kappa X_2^3$, $H_{(2,0)} = 1$ with $V_{20} = 2e_1$, and $H_{(0,1)} = \kappa X_2^2$ with $V_{01} = 4$. So $(2, 0)$ is the leading pair, $\Gamma_2 = c_1^2 + \kappa X_2^2$ has the value $2\mu_1$ at $(R_1, t_2)$, and (b) holds. Also $b^* = (2, 0)$ with $W^* = 2e_2$. The bounds are $2e_2 - 2e_1 + 1 = 18\sqrt2 - 47/2 = 1.955844$ against $g_1$. Theorem 9.115.8 needs the exact $q_2 = \kappa X$ here, and Theorem 9.122.11 applies directly.
4. $w = R_1^2 + u^{10\sqrt2 - 12}t_2$, the entry of Exercise 6 of Section 9.109. Here $V_{20} = V_{01} = 2e_1$, a tie at weight 2. Then $\Gamma_2 = c_1^2 + u^{10\sqrt2 - 12} = c_1^2(1 + b_1^{-2})$, since $c_1^2 = b_1^2u^{2\mu_1}$ and $2\mu_1 = 10\sqrt2 - 12$. Its value is $2\mu_1$, because $b_1$ is transcendental over $\mathbb{F}_2$, so (b) holds. Also $b^* = (2, 0)$. The bounds are $1.955844$ against $g_1$, the same as in part 3. Theorem 9.108.20 also decides this entry.
5. $w_0 = t_1^2 + t_2^3$ and $w = t_1^2 + t_2^5$. Here $V^* = 1$ at $(0, 1)$, $b^* = (2, 0)$ and $W^* = 2e_2$. The bounds are $2e_2 = 28\sqrt2 - 71/2 = 4.097980$ against $2\delta$.
6. $w = t_1^4 + t_2^3$. Here $V^* = 1$, $b^* = (4, 0)$ with $b = 2$, and $W^* = 4e_3$. The bounds are $4e_3 = 257/2 - 84\sqrt2 = 9.706061$ against $4\delta$.
7. $w = t_1^2t_2 + t_2^3$. Here $H = X_1^2X_2 + (1 + c_0^2)X_2^3$, with $H_{(2,0)} = X_2$, $H_{(2,1)} = 1$, $H_{(0,1)} = X_1^2 + (1 + c_0^2)X_2^2$, $H_{(0,2)} = (1 + c_0^2)X_2$ and $H_{(0,3)} = 1 + c_0^2$. The values are $2e_1$, $2e_1 + 1$, $1$, $2$ and $3$, since $c_0 = b_0$ is transcendental. The rest $S' = \{(2, 0), (2, 1), (0, 3)\}$ has the leading pair $(0, 3)$, of the even weight 6, so Theorem 9.109.14 does not apply. Here $W_{20} = 2e_2$ with B-weight 1, and $W_{21} = 2e_2 + 1$ with B-weight 3, so $b^* = (2, 0)$. The bounds are $2e_2 = 4.097980$ against $2\delta$. The element $z = t_1t_2 + t_2^2$ satisfies $z^2 = t_2w$. So $t_2 = z^2/w$ and $t_1 = (z + t_2^2)/t_2$ lie in $K_0(w, z)$, and $F = K_0(w)(z)$ is purely transcendental over $K_0(w)$. So $w \in \mathcal{G}$, and $w$ is of class I.
8. $w = (t_1t_2)^2 + t_2^3$. Here $H = X_1^2X_2^2 + c_0^2X_2^4 + X_2^3$, with $H_{(2,0)} = X_2^2$, $H_{(2,2)} = 1$, $H_{(0,1)} = X_2^2$, $H_{(0,2)} = X_1^2 + X_2$, $H_{(0,3)} = 1$ and $H_{(0,4)} = c_0^2$. The values are $2e_1$, $2e_1 + 2$, $1$, $2$, $3$ and $4$. The pair $(2, 2)$ has the B-weight 5 and $W_{22} = 2e_2 + 2$. The bounds are those of part 7. With $x = t_1t_2$, $F = K_0(x, t_2)$ and $w = x^2 + t_2^3$, so the proof of Proposition 9.115.7 applies to $(x, t_2)$: $w \in \mathcal{G}$, and $F$ has genus 1 over $K_0(w)$.
9. $w = t_2 + t_1^3 + t_1^6 + t_1^{12}$, the shape of the coordinates $u_m$ of Section 9.117 as a literal polynomial. Here $H_{(1,0)} = (X_1 + c_0X_2)^2$ with $V_{10} = e_1$, $H_{(0,1)} = 1 + c_0(X_1 + c_0X_2)^2$ with $V_{01} = 1$, $H_{(2,0)} = t_1 + t_1^4$ at $(R_1, t_2)$, $H_{(0,2)} = c_0^2(t_1 + t_1^4)$ at $(R_1, t_2)$, $H_{(0,3)} = c_0^3$ and $H_{(1,1)} = 0$. The leading pair is $(0, 1)$, and the rest $S'$ has the leading pair $(1, 0)$, of odd weight. So Theorem 9.109.14 applies, and Theorem 9.122.11 gives the same bounds, $e_1$ against $\delta$. The entry is blocked. This says nothing about the coordinates $u_m$ of Section 9.117 themselves, whose coefficients differ.

In each part (a), (b) and (c) of Theorem 9.122.11 hold, so the entry fails and is blocked.

Status: a computation of this project from the cp1m research notes, checked by the referee report on them, with its repairs R2 and R8, which we apply: part 4 is Exercise 6 of Section 9.109, and the entry of part 9, as a literal polynomial in the sample member, is proved blocked by Theorem 9.109.14 and by Theorem 9.122.11.

This statement is not in Lean.

### Part D. Entries of genus 2 and 3

Put $L = K_0(w)$. The entries $t_1^2 + t_2^5$ and $t_1^4 + t_2^3$ are parts 7 and 8 of Example 9.115.10, and item 6 of the list "What stays open" of Section 9.115 asks for the genus of $F$ over them.

**Proposition 9.122.14 (the entry $t_1^2 + t_2^5$).** Let $w = t_1^2 + t_2^5$ and $L = K_0(w)$. Then $w \in \mathcal{G}$, and $F$ has genus 2 over $L$. So $F$ is not rational over $L$, and $w$ is not of class I.

Status: a result of this project from the cp1m research notes, checked by the referee report on them, which found the proof correct. It uses [Liu], Section 7.3, for the arithmetic genus and the uniqueness of the normal projective model, and the cohomology of $\mathcal{O}(n)$ on the projective line [Liu].

This statement is not in Lean.

*Proof.* Parts 1 and 2 of Proposition 9.115.7 and their proofs apply with $Y^5$ in place of $Y^3$. The polynomial $P = X^2 + Y^5 + w$ is irreducible over $L^{ac}$, because a factorization would be $(X + a)^2$ with $a \in L^{ac}[Y]$ and $a^2 = Y^5 + w$, which is impossible since $Y^5 + w$ has odd degree. So $F$ is the function field of the curve $P = 0$ over $L$, and $L$ is relatively algebraically closed in $F$. So $w \in \mathcal{G}$.

A projective model. Glue the chart $A = L[X, Y]/(X^2 + Y^5 + w)$ and the chart $A' = L[X', V]/(X'^2 + V + wV^6)$ over $Y \ne 0$ and $V \ne 0$ by $V = 1/Y$ and $X' = X/Y^3$. The relations agree, since $X'^2 = X^2/Y^6 = V + wV^6$. The result $C$ is a finite cover of degree 2 of the projective line with the coordinate $Y$. Over the chart $Y$ the direct image of $\mathcal{O}_C$ is free with the basis $1, X$, and over the chart $V$ it is free with the basis $1, X'$, with $X = Y^3X'$. So $\pi_*\mathcal{O}_C = \mathcal{O} \oplus \mathcal{O}(-3)$, and $h^0(C, \mathcal{O}_C) = 1$ and $h^1(C, \mathcal{O}_C) = 0 + 2 = 2$. So $p_a(C) = 2$.

Regularity. In the chart $A$ the partial derivatives are $0$ and $Y^4$. So $A$ is smooth over $L$ away from $Y = 0$. Since $w$ is not a square in $L$, $X^2 + w$ is irreducible over $L$, and the only closed point with $Y = 0$ is $\mathfrak m = (Y, X^2 + w)$. In $A$, $X^2 + w = Y^5$, so $\mathfrak m = (Y)$ is principal, and the local ring at $\mathfrak m$ is a discrete valuation ring. In the chart $A'$ the derivative with respect to $V$ is $1 + 6wV^5 = 1$, so $A'$ is smooth over $L$. So $C$ is regular and projective, with the function field $F$, and $F$ has genus $p_a(C) = 2$ over $L$.

A rational function field over $L$ has genus 0, and the regular projective model of $F$ over $L$ is unique [Liu]. So $F \ne L(v')$ for every $v' \in F$, and $w$ is not of class I. $\square$

**Proposition 9.122.15 (the entry $t_1^4 + t_2^3$).** Let $w = t_1^4 + t_2^3$ and $L = K_0(w)$. Then $w \in \mathcal{G}$, and $F$ has genus 3 over $L$. So $F$ is not rational over $L$, and $w$ is not of class I.

Status: a result of this project from the cp1m research notes, checked by the referee report on them, which found the proof correct. It uses [Liu], Section 7.3, for the arithmetic genus of a plane curve and the uniqueness of the normal projective model.

This statement is not in Lean.

*Proof.* The polynomial $Y^3 + X^4 + w$ is a monic cubic in $Y$ over $L^{ac}[X]$. If it were reducible, it would have a root $a \in L^{ac}[X]$ with $a^3 = X^4 + w = (X + w^{1/4})^4$. This is impossible, since $3 \nmid 4$. So the curve is geometrically integral, and as in Proposition 9.115.7, part 2, $L$ is relatively algebraically closed in $F$. So $w \in \mathcal{G}$.

The projective plane quartic $C$: $X^4 + Y^3Z + wZ^4 = 0$ has $p_a(C) = 3$ [Liu]. In the affine chart $Z = 1$ the partial derivatives are $4X^3 = 0$ and $3Y^2 = Y^2$. So only $Y = 0$ needs a check. The polynomial $X^4 + w$ is irreducible over $L$, since $w$ is not a square in $L$. So there is one closed point $\mathfrak m = (Y, X^4 + w)$ with $Y = 0$. There $X^4 + w = Y^3$, so $\mathfrak m = (Y)$, and the local ring is regular. At infinity, $Z = 0$ gives $X^4 = 0$, the point $(0 : 1 : 0)$. In the chart $Y = 1$ the equation is $x^4 + z + wz^4 = 0$, and the derivative with respect to $z$ is $1$. So this point is smooth. So $C$ is regular, and $F$ has genus 3 over $L$. As in Proposition 9.122.14, $F$ is not rational over $L$, and $w$ is not of class I. $\square$

**Remark 9.122.16 (two more real tests).** The entries $t_1^2 + t_2^5$ and $t_1^4 + t_2^3$ are two more real tests, of genus 2 and 3. Other closed entries of positive genus are $w_0$, $(t_1t_2)^2 + t_2^3$ (Example 9.122.13, part 8), $w_{res}$ (Example 9.122.23) and $t_1^2 + u^{-1}t_2^3$ of Example 9.115.10, part 6, all of genus 1. Both new entries are blocked, by Theorem 9.115.8 (Example 9.115.10, parts 7 and 8) and by Theorem 9.122.11 (Example 9.122.13, parts 5 and 6). So they give no HGP. This settles item 6 of the list "What stays open" of Section 9.115. The regular models are not smooth at $Y = 0$. Over $L^{ac}$ both curves become rational, with a cusp: for example $(X + w^{1/2})^2 = Y^5$ is parametrised by $Y = T^2$ and $X + w^{1/2} = T^5$.

### Part E. The lower bound at any weight and the cancellation classes

Let $f_N$, $\mathrm{pt}_N$ and $\varphi_N$ be as in the proof of Lemma 9.109.12. For an integer $q \ge 1$ put
$$\Gamma_q = \sum_{i + 2j = q}c_1^iH_{(i,j)} \in K_0[X_1, X_2],$$
and, if $\Gamma_q(R_1, t_2) \ne 0$, $\Lambda_q = \nu(\Gamma_q(R_1, t_2)) + q\lambda/2$. So $\Gamma_1 = c_1H_{(1,0)}$, and $\Gamma_2$ is the polynomial of Part C.

**Lemma 9.122.17 (Lemma L: the lower bound at any weight).** Let $w \in K_0[t_1, t_2] \setminus U$, let $q > 0$ be a dyadic rational, and let $A_N$ be the coefficient of $\omega^m$ in $f_N$, with $m = 2^{N-1}q$. Assume that $\nu(A_N) \le \Lambda - q\lambda/2$ for all large $N$. Then
$$\operatorname{dist}(t_2, K_0(w)^{ac}) \ge \lambda + \frac2q(\varphi_\infty - \Lambda).$$
The pure form: if $q$ is an integer, $\Gamma_q(R_1, t_2) \ne 0$ and
$$\Lambda_q < \min\{V_{ij} + \varepsilon_2 : (i, j) \in S(H),\ i + 2j > q\},$$
then the assumption holds with $\Lambda = \Lambda_q$.

Status: a result of this project from the cp1n research notes, checked by the referee report on them, which found the proof correct.

This statement is not in Lean.

*Proof.* By the proof of Lemma 9.109.12, $f_N(0) \ne 0$ and $\nu(f_N(0)) \ge \varphi_N$. By the Newton polygon over $\mathbb{M}$ [Kuh-book], $f_N$ has a root $\omega_0$ with $\nu(\omega_0) \ge (\nu(f_N(0)) - \nu(A_N))/m \ge (\varphi_N - \Lambda + q\lambda/2)/(2^{N-1}q)$. As in Lemma 9.109.12, $t_2 + \omega_0^{2^N}$ is algebraic over $K_0(w)$, and
$$\nu(\omega_0^{2^N}) \ge \frac2q\Big(\varphi_N - \Lambda + \frac{q\lambda}2\Big) = \lambda + \frac2q(\varphi_N - \Lambda).$$
Let $N \to \infty$.

The pure form. A contribution to $A_N$ comes from a pair $(i, j)$ and a multiset $\{n_l\}$ with $\sum_l2^{-n_l} + j = q/2$. So $i + 2j \ge q$, with equality only if all $n_l = 1$. The contributions with all $n_l = 1$ add up to $\Gamma_q(\mathrm{pt}_N)$, whose value is $\nu(\Gamma_q(R_1, t_2)) = \Lambda_q - q\lambda/2$ for $N$ large, by (F2), as in Lemma 9.109.7, part 1. Another contribution comes from a pair with $i + 2j > q$ and has the value $h_{ij} + \sum_l\mu_{n_l} = V_{ij} + \sum_l\varepsilon_{n_l} - q\lambda/2 \ge V_{ij} + \varepsilon_2 - q\lambda/2$, uniformly in $N$. By the hypothesis, $\nu(A_N) = \Lambda_q - q\lambda/2$. $\square$

For a leading pair of weight $d$, the pure form at $q = d$ is Lemma 9.109.12.

The cancellation classes. Let $P^*$ be the set of pairs with $V_{ij} = V^*$. We name the cases that Theorem 9.122.11 does not cover.

- Case (3): every pair of $P^*$ has weight at most 2, the pairs $(2, 0)$ and $(0, 1)$ both lie in $P^*$, and $\Gamma_2$ cancels: $h_\Gamma + \lambda > V^*$.
- Case (4): $w$ has no leading pair, and the largest weight $d$ of a pair of $P^*$ is at least 3. Then two pairs $(i, j)$ and $(i - 2, j + 1)$ of $P^*$ have the weight $d$.

If only one of $(2, 0)$ and $(0, 1)$ lies in $P^*$, then $\Gamma_2$ does not cancel, since its two summands have the values $V_{20} - \lambda$ and $V_{01} - \lambda$.

**Theorem 9.122.18 (Theorem C: case (3) with $V_{10} = V^*$).** Let $F$ be a member with $3\varepsilon_2 \ne 2\varepsilon_3$. Let $w$ be in case (3), with $V_{10} = V^*$. Then
$$\operatorname{dist}(t_2, K_0(w)) \le \lambda + C_\rho < g_1 \le \operatorname{dist}(t_2, K_0(w)^{ac}),$$
and $w$ fails. It is blocked, and so is every element of $K_0(w) \setminus K_0$.

Status: a result of this project from the cp1n research notes, checked by the referee report on them, which found the proof correct.

This statement is not in Lean.

*Proof.* By (a), $P^* = \{(1, 0), (2, 0), (0, 1)\}$. Put $\eta_0 = \min\{V_{ij} - V^* : (i, j) \notin P^*\} > 0$. Take $M$ large and then $J$ large. In characteristic 2, $\hat R^2 = \sum_nc_n^2\xi^{2^{2-n}}$. So the pair $(2, 0)$ gives only the monomials $c_n^2H_{(2,0)}(P_J)\xi^{2^{2-n}}$, of the $\lambda$-value $V^* + 2\varepsilon_n$. The monomials at $\xi^2$ of $(2, 0)$ and $(0, 1)$ add up to $\Gamma_2(P_J)\xi^2$, of the $\lambda$-value $h_\Gamma + \lambda > V^*$ for $J$ large. If $\Gamma_2(R_1, t_2) = 0$, then $\Gamma_2 = 0$, since $R_1$ and $t_2$ are algebraically independent over $K_0$, and the term is absent. The coefficient $g_\xi$ has the exact $\lambda$-value $V^*$, from $(1, 0)$ with $n = 1$. The pair $(2, 0)$ adds $c_2^2H_{(2,0)}(P_J)\xi$, of cost $2\varepsilon_2$, and other pairs add more. Every other monomial has positive cost. So (S1) holds.

Half-odd exponents: $(1, 0)$ gives $\xi^{1/2}$ at the cost $\varepsilon_2$, exact. The pair $(2, 0)$ gives $c_3^2\xi^{1/2}$ at the cost $2\varepsilon_3 > \varepsilon_2$, and other pairs cost at least $\varepsilon_2 + \eta_0$, as in Theorem 9.122.4. Fractional exponents: $(1, 0)$ gives $\xi^{1/4}$ at the cost $\varepsilon_3$, exact, and $(2, 0)$ gives $c_4^2\xi^{1/4}$ at the cost $2\varepsilon_4 > \varepsilon_3$. All other fractional monomials cost more than $\varepsilon_3$ by a fixed gap. So $\kappa_h = \varepsilon_2$ at the one exponent $\frac12$, and $\kappa_\tau = \varepsilon_3$. Lemma 9.122.2 gives $\nu(t_2 - a) < \lambda + C_\rho$ for every $a \in K_0^{ac}(w)$.

The lower bound. Use Lemma 9.122.17 with $q = 1$. Here $\Gamma_1 = c_1H_{(1,0)}$ and $\Lambda_1 = \mu_1 + h_{10} + \lambda/2 = V_{10} = V^*$, and $V^* < V_{ij} + \varepsilon_2$ for every pair. So $\operatorname{dist}(t_2, K_0(w)^{ac}) \ge \lambda + 2(\varphi_\infty - V^*)$. Since $V_{i0} \ge V^*$, $h_{i0} + i\delta - V^* \ge i(\delta - e_1) \ge \delta - e_1$, so the bound is at least $g_1$. The rest is as in Theorem 9.122.4. $\square$

**Theorem 9.122.19 (Theorem D: case (4) with no cancellation).** Let $w$ be in case (4), with the top weight $d \ge 3$, and assume $\nu(\Gamma_d(R_1, t_2)) = V^* - d\lambda/2$. Then $\nu(t_2 - a) < \lambda$ for every $a \in K_0^{ac}(w)$, and
$$\operatorname{dist}(t_2, K_0(w)) \le \lambda < \lambda + \frac2d(\varphi_\infty - V^*) \le \operatorname{dist}(t_2, K_0(w)^{ac}).$$
So $w$ fails. It is blocked, and so is every element of $K_0(w) \setminus K_0$.

Status: a result of this project from the cp1n research notes, checked by the referee report on them, which found the proof correct.

This statement is not in Lean.

*Proof.* The upper bound. Take $M$ large and then $J$ large. The monomials of (1) at the exponent $d$ with all $n_l = 1$ come from the pairs of weight $d$, and they add up to $\Gamma_d(P_J)\xi^d$. Its $\lambda$-value is $V^*$ for $J$ large, and its value is $V^* - d(\lambda - \gamma_J)/2$. The other monomials at the exponent $d$ come from pairs of weight larger than $d$, which have $V_{ij} > V^*$, and their $\lambda$-values are at least $V_{ij} + \varepsilon_2 > V^*$. Every other monomial of (1) has a $\lambda$-value larger than $V^*$, or the $\lambda$-value $V^*$ and an exponent $\operatorname{wt}(i, j) < d$, so a value $V^* - \operatorname{wt}(i, j)(\lambda - \gamma_J)/2 > V^* - d(\lambda - \gamma_J)/2$. So $\Gamma_d(P_J)\xi^d$ is the unique least term. By Lemma 9.109.8, the residue field of $K_0^{ac}(w_M)$ is $k(\bar Z^{2^{M-1}d})$. Since $d \ge 3$, $2^{M-1}d$ does not divide $2^M$. So the residue $\bar Z^{2^M}$ of $\hat Y$ is not in this field, by Lemma 9.109.9, part 1. Lemma 9.109.9, part 2, and Lemma 9.109.6 give $\nu(t_2 - a) \le v_J(\hat Y) = \gamma_J < \lambda$, as in Theorem 9.109.13.

The lower bound. Use Lemma 9.122.17 with $q = d$ and $\Lambda_d = V^*$. The pairs of weight larger than $d$ have $V_{ij} > V^*$. Also $V^* < \varphi_\infty$ (the remark after Definition 9.109.5). The rest is as in Theorem 9.122.4. $\square$

**Theorem 9.122.20 (Theorem 8': B-ties).** Let $w$ satisfy (a) and (b) of Theorem 9.122.11, but not (c). Assume that $\lim_Jv_J(B) = W_B$ exists for $M$ large. Then $\operatorname{dist}(t_2, K_0(w)) \le W_B - V^* + \lambda$ and $\operatorname{dist}(t_2, K_0(w)^{ac}) \ge \lambda + \varphi_\infty - V^*$. If $W_B < \varphi_\infty$, then $w$ fails, and it is blocked.

Status: a result of this project from the cp1n research notes, checked by the referee report on them, which found it correct as a reduction. It does not claim that $W_B < \varphi_\infty$ holds for every B-tie.

This statement is not in Lean.

*Proof.* Steps 1, 2 and 5 of the proof of Theorem 9.122.11 do not use (c). For (ii) of Lemma 9.122.7: a B-monomial of a pair at $V^*$ comes from $(1, 0)$, with a value at least $V^* - (\lambda - \gamma_J)/2$, or from $(2, 0)$, with a $\lambda$-value at least $V^* + 2\varepsilon_2$. The pair $(0, 1)$ gives no B-monomial. The other pairs have $V_{ij} > V^*$. So (ii) holds for $J$ large. Lemma 9.122.7 gives $\nu(t_2 - a) \le v_J(B) - \nu(g_1)$ for all large $J$, and the limit is $W_B - V^* + \lambda$. Step 5 gives the lower bound. If $W_B < \varphi_\infty$, the test (T) applies. $\square$

Step 6 of Theorem 9.122.11 uses the least B-monomial of the pair $(i_0, 0)$ that gives $\varphi_\infty$. Under a B-tie this monomial can cancel. So whether $W_B < \varphi_\infty$ for every B-tie stays open.

**Remark 9.122.21 (criteria for case (3) with $V_{10} > V^*$).** Let $w$ be in case (3) with $V_{10} > V^*$. Assume that the term of (1) with the least $\lambda$-value $\tilde V$, and among those the largest exponent $q^*$, is unique for $J$ large, with an exact value. These criteria hold.

- If $q^* = 2$: Lemma 9.122.7 applies with $g_1 = \Gamma_2(P_J)$ plus higher terms, when (i) and (ii) hold, and gives $\operatorname{dist}(t_2, K_0(w)) \le \liminf_J(v_J(B) - \nu(g_1))$, as in Theorem 9.122.11 with $h_\Gamma + \lambda$ in place of $V^*$.
- If $q^* = 1$: Lemma 9.122.2 applies with costs measured from $\tilde V$, and gives $\operatorname{dist}(t_2, K_0(w)) \le \lambda + \min(3\kappa_h, 2\kappa_\tau)$ when (S2) and (S3) hold.
- If $2/q^* \notin \mathbb{Z}$, for example $q^* = 3$ or $q^* = 3/2$: the residue field $k(\bar Z^{2^{M-1}q^*})$ does not contain $\bar Z^{2^M}$, and $\nu(t_2 - a) < \lambda$ as in Theorem 9.122.19.

In each case Lemma 9.122.17 with $q = q^*$ gives the lower bound $\lambda + (2/q^*)(\varphi_\infty - \tilde V)$ when the least contribution to $A_N$ is unique, and $w$ fails when the two bounds separate. If $q^* = 2^{-b}$ with $b \ge 1$, none of the three ways applies: the residue field $k(\bar Z^{2^{M-1-b}})$ contains both $\bar Z^{2^M}$ and $\bar Z^{2^{M-1}}$. This case is open.

Status: criteria of this project from the cp1n research notes, checked by the referee report on them, which found them correct as criteria and the case $q^* = 2^{-b}$ correctly left open.

This statement is not in Lean.

**Remark 9.122.22 (the case split for polynomial entries).** Let $w \in K_0[t_1, t_2] \setminus U$, and let $d$ be the largest weight of a pair of $P^*$. The elements of $U$ and $E$ are treated by Proposition 9.108.5.

1. One pair of $P^*$ has the weight $d \ge 3$: the leading pair has weight $d$, and $w$ fails (Theorem 9.109.13).
2. Two pairs of $P^*$ have the weight $d \ge 3$ (case (4)): $w$ fails if $\Gamma_d$ does not cancel (Theorem 9.122.19). If $\Gamma_d$ cancels, the case is open.
3. $P^* = \{(1, 0)\}$: the leading pair is $(1, 0)$, and $w$ fails in every member with $3\varepsilon_2 \ne 2\varepsilon_3$ (Theorem 9.122.4).
4. $P^*$ contains $(2, 0)$ or $(0, 1)$, and (b) holds: then (a) holds, and $w$ fails if (c) holds (Theorem 9.122.11). If (c) fails, there is a B-tie, since $S'' \ne \emptyset$, and $w$ fails if $W_B < \varphi_\infty$ (Theorem 9.122.20). Otherwise the case is open.
5. (b) fails: then $(2, 0)$ and $(0, 1)$ both lie in $P^*$, case (3). If $V_{10} = V^*$, $w$ fails in every member with $3\varepsilon_2 \ne 2\varepsilon_3$ (Theorem 9.122.18). If $V_{10} > V^*$, the criteria of Remark 9.122.21 apply. The case $q^* = 2^{-b}$, and the cases where the criteria do not apply, are open.

For the leading pairs $(0, 1)$ and $(2, 0)$, hypothesis (b) holds without being assumed, since then $V_{20} > V^*$, respectively $V_{01} > V^*$. Hypothesis (c) must still be checked. For the tie of $(2, 0)$ and $(0, 1)$ at weight 2, both (b) and (c) must be checked. Class-I members of case (3) exist, for example $R_1^2 + c_1^2t_2$ (Example 9.122.24). But they are Frobenius forms, and Theorem 9.108.20 blocks them. We found no class-I member of the open cases whose blocking is open.

The restriction for closed entries. A polynomial entry $w \in \mathcal{G}$ that fails is a blocked closed entry. So a class-I $g \in \mathcal{G}$ that is not blocked, if one exists, is a polynomial entry in one of the open cases, or it is not a polynomial in $t_1$ and $t_2$. In the second case it is a rational entry, and it can be the closed entry of a polynomial entry $w \notin \mathcal{G}$ that fails, as after Corollary 9.122.5. Theorem 9.115.12 covers the rational entries $t_1 + \varphi(t_2)$ under (H1'), (H2') and (P). We do not claim that the open cases are empty, and we do not claim that they are not empty.

Status: a summary of this project from the cp1m and cp1n research notes, checked by the referee reports on them, with the repairs R4 and R5 of the cp1m report and the restriction of the cp1n report, which we apply: (b) holds without being assumed for the leading pairs $(0, 1)$ and $(2, 0)$ and (c) does not; the class-I members of case (3) are named; and the claim on closed entries is restricted to $w \in \mathcal{G}$.

This statement is not in Lean.

### Part F. Three named entries

Put $\kappa = u^{-1-\sqrt2} = u_1^{-1}u_2^{-1}$ and $\kappa' = u^{10-8\sqrt2}$. With $b = u_1^5u_2^{-4}R_1$, $b^2 = \kappa'R_1^2$.

**Example 9.122.23 (the entries $w_I$, $w_{res}$ and $t_1t_2 + b^2$).** Work in the sample member.

1. $w_I = R_1 + \kappa R_1^3 + ut_2$. Here $H_{(1,0)} = 1 + \kappa X_1^2$ with $h_{10} = 0$, since $\nu(\kappa R_1^2) = \sqrt2 - 1 > 0$. Also $H_{(2,0)} = \kappa X_1$, $H_{(3,0)} = \kappa$ and $H_{(0,1)} = u$. So $V_{10} = e_1$, $V_{20} = 2e_1 - 1 = 10\sqrt2 - 12$, $V_{30} = 3e_1 - 1 - \sqrt2 = 14\sqrt2 - 35/2$ and $V_{01} = 2$. The costs $V_{ij} - V_{10}$ are $15/2 - 5\sqrt2 = 0.428932$ for $(0, 1)$, $5\sqrt2 - 13/2 = 0.571068$ for $(2, 0)$ and $9\sqrt2 - 12 = 0.727922$ for $(3, 0)$. So $(1, 0)$ is the leading pair, and $\operatorname{ex}(w_I) = 0.571068 < C_\rho/2 = 0.716883$, so (L1c) fails. Since $t_2 = (w_I - R_1 - \kappa R_1^3)/u$, $F = K_0(w_I)(R_1)$ is purely transcendental over $K_0(w_I)$. So $w_I \in \mathcal{G}$, and $w_I$ is of class I.
2. $w_{res} = R_1 + \kappa R_1^3 + ut_2^3$. The pairs $(1, 0)$, $(2, 0)$ and $(3, 0)$ are as for $w_I$. Here $H_{(0,1)} = uX_2^2$ with $V_{01} = 2$, and the pairs $(0, 2)$ and $(0, 3)$ have the values $3$ and $4$, with the costs $1.428932$ and $2.428932$. So $\operatorname{ex}(w_{res}) = 0.571068$. The projective cubic $\kappa X^3 + uY^3 + XZ^2 + wZ^3 = 0$ over $L = K_0(w_{res})$ has the partial derivatives $\kappa X^2 + Z^2$, $uY^2$ and $wZ^2$. They vanish together only at $X = Y = Z = 0$. So the cubic is smooth, $F$ has genus 1 over $L$, $w_{res} \in \mathcal{G}$, and $w_{res}$ is not of class I.
3. $w = t_1t_2 + b^2 = t_1t_2 + \kappa'R_1^2$. Here $H = X_1X_2 + c_0X_2^2 + \kappa'X_1^2$, with $H_{(1,0)} = X_2$, $H_{(2,0)} = \kappa'$, $H_{(0,1)} = X_1$, $H_{(0,2)} = c_0$ and $H_{(1,1)} = 1$. So $V_{10} = e_1$ and $V_{20} = 2\sqrt2 - 1$. The costs are $9/2 - 3\sqrt2 = 0.257359$ for $(2, 0)$, $0.428932$ for $(0, 2)$, $13/2 - 4\sqrt2 = 0.843146$ for $(0, 1)$ and $1$ for $(1, 1)$. So $\operatorname{ex}(w) = 0.257359$. The projective conic $\kappa'R^2 + RT + c_0T^2 + wZ^2 = 0$ has the partial derivatives $T$, $R$ and $0$. A singular point needs $R = T = 0$, and then $wZ^2 = 0$. So the conic is smooth, and $w \in \mathcal{G}$.

Each entry has the leading pair $(1, 0)$. By Theorem 9.122.4, each fails, with $\operatorname{dist}(t_2, K_0(w)) \le L = 2.433766 < 3.357824 \le g_1 \le \operatorname{dist}(t_2, K_0(w)^{ac})$. All three are in $\mathcal{G}$, so by Corollary 9.122.5 each is a blocked closed entry. None of them is good.

The second step for $w_I$, by hand. Write
$$s = \xi + \sigma_h\xi^{1/2} + \sigma_f\xi^{1/4} + \sigma\xi^2 + \sigma_3\xi^3 + E',$$
where $\sigma_h$ has the cost $\varepsilon_2$, $\sigma_f$ the cost $\varepsilon_3$, $\sigma_3$ the cost $0.727922$, and $\sigma = \beta + \beta'$ is the coefficient of $\xi^2$, with $\beta$ from $ut_2$ of cost $0.428932$ and $\beta'$ from $(2, 0)$ of cost $0.571068$. Every monomial of $E'$ has a cost at least $\varepsilon_4$.

- $\theta_1 = \xi^2 + s^2 = \sigma_h^2\xi + \sigma^2\xi^4 + \sigma_3^2\xi^6 + \sigma_f^2\xi^{1/2} + \cdots$. The terms of $\lambda$-value at most $L$ are $\sigma_h^2\xi$, at $1 + 2\varepsilon_2 = 18\sqrt2 - 47/2 = 1.955844$, and $\sigma^2\xi^4$, at $16 - 10\sqrt2 = 1.857864$. The next ones are $\sigma_3^2\xi^6$, at $18\sqrt2 - 23 = 2.455844$, and $\sigma_f^2\xi^{1/2}$, at $1 + 2\varepsilon_3 = 2.710895$.
- $\theta_2 = \theta_1 + \sigma_h^2s + \sigma^2s^4$. The term $\sigma_h^2(s - \xi)$ adds $\sigma_h^3\xi^{1/2}$, at exactly $L$, $\sigma_h^2\sigma\xi^2$, at $2.384776$, $\sigma_h^2\sigma_f\xi^{1/4}$, at $2.811291$, $\sigma_h^2\sigma_3\xi^3$, at $2.683766$, and higher terms. The term $\sigma^2(s^4 - \xi^4)$ has $\lambda$-values at least $3.573592$.
- $\theta_3 = \theta_2 + \sigma_h^2\sigma s^2$. The added terms $\sigma_h^2\sigma(s^2 - \xi^2)$ have $\lambda$-values at least $3.242641$.

So $\theta_3 = \xi^2 + s^2 + \sigma_h^2s + \sigma^2s^4 + \sigma_h^2\sigma s^2$, and its only term of $\lambda$-value at most $L$ is $\sigma_h^3\xi^{1/2}$, at exactly $L$, with the half-odd exponent $\frac12$. The next $\lambda$-value is $2.455844$, and the margin is $51/4 - 9\sqrt2 = 0.022078$. For $w_{res}$ the new monomials at $\xi^4$ and $\xi^6$ cost at least $1.428932$ and change nothing below $L$: the same term is least, with the same next value and margin. For $t_1t_2 + b^2$ the coefficient at $\xi^2$ costs $0.257359$ and there is a monomial at $\xi^4$ of cost $0.428932$. The same term is least, the next value is $28 - 18\sqrt2 = 2.544156$, and the margin is $255/4 - 45\sqrt2 = 0.110390$.

The exact check. A check in plain Python over $\mathbb{Q}(\sqrt2)$ on a server of the project builds $s$ for each entry from symbolic generators $c_0, \dots, c_6$, $u$ and $\kappa$ with their exact values, runs the removal process of Lemma 9.122.2 with the cutoff $L$, and keeps the coefficients modulo 2. For all three entries the only term of $\lambda$-value at most $L$ is $c_2^3c_1^{-3}\xi^{1/2}$, at $27\sqrt2 - 143/4$, with the margins above. The check counts three removal rounds, where the hand count for $w_I$ counts two passes after $\theta_1$. The difference is only in how the last trivial pass is counted. Since the $a_j$ and $b_n$ are algebraically independent, no cancellation is hidden.

Status: a computation and a result of this project from the cp1m and cp1n research notes, checked by the referee reports on them, which found the failure of the three entries and the hand second step for $w_I$ correct, and the difference in the count of rounds harmless.

This statement is not in Lean.

### Part G. The Frobenius check

**Example 9.122.24 (the entry $R_1^2 + c_1^2t_2$).** Let $w = R_1^2 + c_1^2t_2 = t_1^2 + c_0^2t_2^2 + c_1^2t_2$, in any member with the main case $n^* = 1$ of Section 9.108 where the costs below have no tie. Then $H = X_1^2 + c_1^2X_2$, with $H_{(2,0)} = 1$ and $H_{(0,1)} = c_1^2$ as the only Hasse derivatives. So $V_{20} = V_{01} = 2e_1$, $\Gamma_2 = c_1^2 + c_1^2 = 0$, and $(1, 0) \notin S(H)$. The entry is in case (3) with $V_{10} > V^*$. Since $t_2 = (w + R_1^2)/c_1^2$, $F = K_0(w)(R_1)$, so $w \in \mathcal{G}$ and $w$ is of class I.

The upper bound. Here $\hat w_M = \hat R^2 + c_1^2\hat Y = \sum_{n=2}^Mc_n^2\xi^{2^{2-n}}$, so $q^* = 1$, and
$$s = \xi + \sum_{n \ge 3}(c_n/c_2)^2\xi^{2^{2-n}}.$$
The cost of $(c_n/c_2)^2\xi^{2^{2-n}}$ is $2(e_n - e_2)$. So $\kappa_h = 2(e_3 - e_2)$, at $\xi^{1/2}$ only, and $\kappa_\tau = 2(e_4 - e_2)$, at $\xi^{1/4}$ only, both exact. In the sample member $\kappa_h = 399/4 - 70\sqrt2 = 0.755050$ and $\kappa_\tau = 18\sqrt2 - 195/8 = 1.080844$, so $3\kappa_h = 2.265151 > 2\kappa_\tau = 2.161688$. Lemma 9.122.2, in the case $2\kappa_\tau < 3\kappa_h$, gives the least term $(c_4/c_2)^4\xi^{1/2}$ and
$$\operatorname{dist}(t_2, K_0(w)) \le L_2 = \lambda + 4(e_4 - e_2) = 36\sqrt2 - 191/4 = 3.161688.$$
This is exactly the number $B_1$ of the table after Theorem 9.108.20. In general, put $\kappa_h = 2^s(e_{s+2} - e_{s+1})$ and $\kappa_\tau = 2^s(e_{s+3} - e_{s+1})$. Then
$$B_s = 2^s\min\big(3\mu_{s+2} - 3\mu_{s+1}, 2\mu_{s+3} - 2\mu_{s+1}\big) + \frac\lambda4 = \lambda + \min(3\kappa_h, 2\kappa_\tau),$$
since $\mu_n = e_n - \lambda/2^n$. So Lemma 9.122.2 gives the bound of Theorem 9.108.20 in both of its cases.

The lower bound. Use Lemma 9.122.17 with $q = 1$. The only contribution to $A_N$ is $c_2^2$, from $(2, 0)$ with $n_1 = n_2 = 2$. So $\Lambda = 2\mu_2 + \lambda/2 = 2e_2$, and $\varphi_\infty = h_{20} + 2\delta = 2\delta$. This gives
$$\operatorname{dist}(t_2, K_0(w)^{ac}) \ge \lambda + 4(\delta - e_2) = 4(\delta - \mu_2) = g_2,$$
and $g_2 \ge 3.80396 > L_2$ in the sample member. So $w$ fails, by the tools of this section alone, and Theorem 9.108.20 gives the same.

The exact check. In the sample member the only term of $\lambda$-value at most $L_2$ is $c_4^4c_2^{-4}\xi^{1/2}$, at $L_2$. The next value is $1201/4 - 210\sqrt2 = 3.265151$, which is $\lambda + 3\kappa_h$, the candidate of the other case. The margin is $0.103463$.

Status: a computation and a result of this project from the cp1n research notes, checked by the referee report on them, which found the bound $B_1 = 36\sqrt2 - 191/4$, the identity $B_s = \lambda + \min(3\kappa_h, 2\kappa_\tau)$ and the lower bound $g_2 \ge 3.80$ correct.

This statement is not in Lean.

### Part H. Powers of 2

The coordinates $u_m$ of Section 9.117 add large powers of 2 to a coordinate. Here we ask whether $w' = w + \sum_lb_l^{2^{m_l}}$, with $b_l \in K_0[t_1, t_2]$ and $m_l \ge 1$, can escape failure when $w$ fails.

**Proposition 9.122.25 (powers of 2).** Let $b = H_b(R_1, t_2)$ and $m \ge 1$. Then $(H_b^{2^m})_{(i,j)} = ((H_b)_{(i',j')})^{2^m}$ if $(i, j) = (2^mi', 2^mj')$, and $(H_b^{2^m})_{(i,j)} = 0$ otherwise. So the pairs that $b^{2^m}$ adds have the weight $2^m(i' + 2j')$ and the value $2^mV_b(i', j')$. For $w' = w + b^{2^m}$, $H'_{(1,0)} = H_{(1,0)}$ and $H'_{(0,1)} = H_{(0,1)}$. The new terms are added to $H$, so they can cancel terms $H_{(i,j)}$ at pairs $(2^mi', 2^mj')$.

Consequence. If $(1, 0) \notin S(H)$ or $V_{10} > V_{01}$, then every pair of least value of $w'$ has weight at least 2. Then $w'$ fails by Theorem 9.109.13 or by a theorem of this section listed in Remark 9.122.22, unless $w'$ lies in one of the open cases there. This covers $t_1 + t_2^3$, $w_0$, $t_1^2 + t_2^5$, $t_1^4 + t_2^3$ and the mixed entries of Example 9.122.13.

Status: a result of this project from the cp1m research notes, checked by the referee report on them, which found the formula correct and checked it on 30 random $H_b$, with its repair R4, which we apply: the consequence proves that $w'$ is covered by a theorem unless $w'$ lies in an open case, and not that the open cases hold no element that escapes failure.

This statement is not in Lean.

*Proof.* In characteristic 2, $H_b(X + E)^{2^m} = H_b^{(2^m)}(X^{2^m} + E^{2^m})$, where $H_b^{(2^m)}$ has the coefficients of $H_b$ raised to the power $2^m$. Expand in $E^{2^m}$. The pairs $(1, 0)$ and $(0, 1)$ are not of the form $(2^mi', 2^mj')$ with $m \ge 1$. For the consequence: the only pair of weight 1 is $(1, 0)$. If $(1, 0) \notin S(H')$, or if $V'_{10} = V_{10} > V_{01} = V'_{01} \ge V'^*$, no pair of weight 1 lies at $V'^*$, and Remark 9.122.22 applies to $w'$. $\square$

**Remark 9.122.26 (powers of 2 and the leading pair $(1, 0)$).** Adding a power of 2 keeps $V_{10}$ but can lower the other values, so it can lower $\operatorname{ex}(w)$. For example, $t_1t_2$ has $\operatorname{ex} = 1$ and fails by Theorem 9.109.15 (Example 9.109.16). With $b = u_1^5u_2^{-4}R_1$, the entry $t_1t_2 + b^2$ has $\operatorname{ex} = 0.257359$, below $C_\rho/2$. By Theorem 9.122.4 it still fails (Example 9.122.23). In general, in every member with $3\varepsilon_2 \ne 2\varepsilon_3$, no addition $w' = w + \sum_lb_l^{2^{m_l}}$ with polynomial $b_l$ rescues an entry $w$ with the leading pair $(1, 0)$, as long as $w'$ keeps the leading pair $(1, 0)$: then Theorem 9.122.4 applies to $w'$. An addition that changes the leading pair is outside Theorem 9.122.4, and Remark 9.122.22 applies to it instead. Additions with rational $b_l$, or with $b_l \in F^h$, are not treated.

Status: a result of this project from the cp1n research notes, checked by the referee report on them, with its repair, which we apply: the statement holds only as long as $w'$ keeps the leading pair $(1, 0)$.

This statement is not in Lean.

### Exercises

1. In Theorem 9.122.4, show that a sum $\sum_l2^{1-n_l}$ with all $n_l \ge 1$ lies in $\frac12 + \mathbb{Z}$ only if some $n_l = 2$ or at least two $n_l \ge 3$. *Hint:* Look at the sum modulo $\mathbb{Z}$ and the terms $2^{1-n}$ with $n \ge 3$.
2. Check that $\nu(\rho_2) + \lambda/4 = \lambda + \min(3\varepsilon_2, 2\varepsilon_3)$ when $3\varepsilon_2 \ne 2\varepsilon_3$. *Hint:* $\varepsilon_n = \mu_n - \mu_1 + \lambda/2^n - \lambda/2$.
3. In Lemma 9.122.8 with $i = 6$ and $j = 0$, find $b$, $i'$, the least B-monomial, its exponent and $\operatorname{bwt}(6, 0)$. *Hint:* $6 = 2 \cdot 3$.
4. Check that $z = t_1t_2 + t_2^2$ satisfies $z^2 = t_2(t_1^2t_2 + t_2^3)$ in characteristic 2. *Hint:* Expand $z^2$.
5. In Proposition 9.122.14, check that $X = Y^3X'$ and $X^2 = Y^5 + w$ give $X'^2 = V + wV^6$. Show that the direct image of $\mathcal{O}_C$ has no global section of the form $fX$ with $f \ne 0$. *Hint:* $f(Y)X = f(Y)Y^3X'$.
6. In Example 9.122.24, check that $B_1 = 36\sqrt2 - 191/4$ from $\mu_2 = 14\sqrt2 - 18$, $\mu_3 = 32 - 21\sqrt2$ and $\mu_4 = 23\sqrt2 - 30$. *Hint:* The minimum is $2\mu_4 - 2\mu_2$.
7. In Example 9.122.23, part 3, check that $b^2 = u^{10 - 8\sqrt2}R_1^2$ for $b = u_1^5u_2^{-4}R_1$, and that $V_{20} = 2\sqrt2 - 1$. *Hint:* $u_2 = u^{\sqrt2}$.
8. Show that in characteristic 2 the Hasse derivative of order $2^m$ of $X^{2^s}$ is $0$ for $0 < m < s$. *Hint:* Lucas's theorem.

### What this section does not prove

1. It does not answer Question 9.8.26, and it does not prove leaf R-CP1 or $\mathrm{Res}(p, 4)$.
2. It does not decide the entries with the leading pair $(1, 0)$ in a member with $3\varepsilon_2 = 2\varepsilon_3$.
3. It does not decide case (3) with $V_{10} > V^*$ at $q^* = 2^{-b}$, case (4) when $\Gamma_d$ cancels, or a B-tie with $W_B \ge \varphi_\infty$ or with $W_B$ not computed.
4. It does not show that the closed entry of a failing polynomial entry $w \notin \mathcal{G}$ is blocked.
5. It does not treat the rational entries, except through Theorem 9.115.12.
6. It does not decide whether the sample member lies in cell 3 or in cell 4.
7. It does not formalize any statement in Lean.

### The next step

The open polynomial cases are narrow. The case $q^* = 2^{-b}$ needs a version of Lemma 9.122.2 at a finer level, which removes $\xi^2$ with powers of $s$ and of its $2^b$-th roots. The B-ties need the least B-monomial that survives the cancellation. After these, the rational entries remain, and they need the items R-a to R-d of the list below.

### Status

- Definitions 9.122.1 and 9.122.9, Lemmas 9.122.2, 9.122.7, 9.122.8 and 9.122.17, Theorems 9.122.4, 9.122.11, 9.122.18, 9.122.19 and 9.122.20, Corollaries 9.122.5, 9.122.10 and 9.122.12, Propositions 9.122.14, 9.122.15 and 9.122.25, Examples 9.122.13, 9.122.23 and 9.122.24, and Remarks 9.122.21, 9.122.22 and 9.122.26 are results of this project. They come from the cp1m and cp1n research notes and the referee reports on them. We use only the items that the reports list as safe, with every repair applied. From the cp1m report: R1 to R8. From the cp1n report: the wording fix in the second case of Lemma S, the repairs A1 and A2 of Theorem A, the restriction of Corollary 9.122.5 to $w \in \mathcal{G}$, the qualifier on powers of 2 in Remark 9.122.26, and the restriction of the claim on closed entries in Remark 9.122.22. The heuristics of the notes are not used.
- The exact computations were done on a server of the project in plain Python over $\mathbb{Q}(\sqrt2)$, with coefficients modulo 2 on symbolic monomials, and checked again by the referees with independent scripts.
- Question 9.8.26, leaf R-CP1 and $\mathrm{Res}(p, 4)$ are not proved. They stay open.
- Lean: not formalized. No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

Section 9.109 left the leading pair $(1, 0)$ open when the excess is small, because its proof bounded the part of the entry that is not additive on its own. Lemma 9.122.2 avoids this. It removes the integer terms with powers of the level polynomial itself, and the first term that cannot be removed has a half-odd or a fractional exponent. Lemma 9.122.7 does the same at $\hat Y$ for the weight-2 class. The constants that decide the upper bounds come from the tail of $\hat R$, that is from $\varepsilon_2$, $\varepsilon_3$ and $\varepsilon_4$, and the lower bounds grow with $\delta - e_n$.

- [Liu] Q. Liu, Algebraic Geometry and Arithmetic Curves (2002). Used: Section 7.3, the arithmetic genus of a plane curve and the uniqueness of the normal projective model, in Propositions 9.122.14 and 9.122.15; the cohomology of $\mathcal{O}(n)$ on the projective line, in Proposition 9.122.14.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: the Newton polygon over an algebraically closed valued field, in Lemma 9.122.17 and Theorems 9.122.4 (through Lemma 9.109.12) and 9.122.11; Gauss valuations, in Lemmas 9.122.2, 9.122.7 and 9.122.8.

Cross-references: Section 9.8 (Question 9.8.26), Section 9.106 (Definition 9.106.1, Example 9.106.24), Section 9.108 (facts (F1) to (F6), Corollary 9.108.3, Proposition 9.108.5 and the test (T), Theorems 9.108.13, 9.108.15 and 9.108.20, Lemma 9.108.14), Section 9.109 (Definitions 9.109.1, 9.109.5 and 9.109.10, Lemmas 9.109.4, 9.109.6 to 9.109.9 and 9.109.12, Theorems 9.109.13 to 9.109.15, Example 9.109.16, Exercise 6), Section 9.111 (Proposition 9.111.29), Section 9.115 (Definition 9.115.2, Lemma 9.115.4, Theorem 9.115.5, Proposition 9.115.7, Theorem 9.115.8, Example 9.115.10, Theorem 9.115.12, Proposition 9.115.15), Section 9.117 (the coordinates $u_m$).

### What stays open

1. The entries with the leading pair $(1, 0)$ in a member with $3\varepsilon_2 = 2\varepsilon_3$. Then $T_1$ and $T_2$ lie at the same exponent, and their coefficient can cancel (Remark 9.122.6).
2. Case (3) with $V_{10} > V^*$ when the least term lies at $q^* = 2^{-b}$ with $b \ge 1$, or when the criteria of Remark 9.122.21 do not apply.
3. Case (4) when $\Gamma_d$ cancels.
4. Whether $W_B < \varphi_\infty$ for every B-tie (Theorem 9.122.20).
5. The rational entries. They need (R-a) a theory of Hasse pairs for a rational $H$ with a bound on the denominators at $P_J$; (R-b) Lemma 9.109.6 for a rational $w$; (R-c) the divided difference step of Lemma 9.122.7 for a rational $G$; (R-d) a Newton polygon for $D \cdot f_N$ with the denominator $D$. Theorem 9.115.12 covers $t_1 + \varphi(t_2)$ under (H1'), (H2') and (P).
6. The closed entries outside $\mathcal{G}$: the closed entry $g$ of a blocked polynomial entry $w \notin \mathcal{G}$, when no theorem applies to $g$ directly (after Corollary 9.122.5).
7. Cell 3 against cell 4 for the sample member. Cell 3 needs a class-I $g \in \mathcal{G}$ that is not blocked, and no such $g$ and no good pair is known. Cell 4 needs every class-I $g \in \mathcal{G}$ blocked, and the open cases and the rational entries are not decided.

Leaf R-CP1, Question 9.8.26 and $\mathrm{Res}(p, 4)$ are not proved. No statement of this section is in Lean.
