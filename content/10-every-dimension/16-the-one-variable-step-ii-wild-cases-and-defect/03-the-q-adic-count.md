---
title: The q-adic count
nodes: [SG0V101606, SG0V101607, SG0V101608]
sources: [Mac36, Vaq07, NS14, Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The $q$-adic count

In the wild cases the step replaces the state $(l, U)$ by a new state whose potential must be compared with the old one, and the comparison has to lose a factor $p$: the measure of Definition 15.1.2 has first entry $2\operatorname{pot} + [\lvert U\rvert = 1]$, and Section 17.3 needs this entry to drop. The tool is an exact count of the roots of $\psi$ in a disc around $U$ when a Frobenius power $U^q$ is well approximated by an element $a$ of the base. One expands $\psi$ in powers of $X^q - a$. The coefficients of this expansion have degree less than $q$, and by Proposition 15.3.7(1) their roots stay away from $U$; so near $U$ only the powers of $X^q - a = (X - a^{1/q})^q$ can vanish, and the number of roots is $q$ times an integer, the MacLane degree. The computation is close to MacLane's computation of degrees with respect to a key polynomial, with $X^q - a$ in the role of the key polynomial; the Notes compare the two.

Throughout, $F \subseteq \Omega$ is a subfield, $a \in F$, $q = p^j$ with $j \ge 0$, and $b_0 = a^{1/q}$ is the unique $q$-th root of $a$ in $\Omega$.

**Definition 16.3.1 ($q$-adic expansion, MacLane degree).** Let $\psi \in F[X]$, $\psi \ne 0$. The *$q$-adic expansion* of $\psi$ at $a$ is the unique expression

$$\psi = \sum_{k \ge 0}P_k\,(X^q - a)^k, \qquad P_k \in F[X], \quad \deg P_k < q,$$

with finitely many nonzero $P_k$. For $r > 0$ the *MacLane degree* $m(\psi, a, r)$ is the largest index $k$ that maximizes $\lvert P_k(b_0)\rvert\,r^{qk}$.

Node: SG0V101606 · Lean: `Singularity.Monomialization.macLaneDegree`

Lean: the q-adic expansion is `Singularity.Monomialization.qAdicCoeff`, with existence `Singularity.Monomialization.eq_sum_qAdicCoeff` and uniqueness `Singularity.Monomialization.qAdicCoeff_eq_of_eq_sum`. For $\psi = X^q - a$ the expansion is `Singularity.Monomialization.qAdicCoeff_X_pow_sub_C`, and $m(\psi, a, r) = 1$ is `Singularity.Monomialization.macLaneDegree_X_pow_sub_C`.

The expansion exists and is unique because $X^q - a$ is monic: divide $\psi$ by $X^q - a$ with remainder $P_0$, divide the quotient again, and so on. The MacLane degree is defined, since $\psi \ne 0$ forces some $P_k \ne 0$, and it does not exceed $\deg\psi/q$. In E2 of Chapter 15, $\psi = Y^p - x$, $a = x$ and $q = p$: then $\psi = (Y^p - x)^1$, so $P_1 = 1$, $P_0 = 0$, and $m(\psi, x, r) = 1$ for every $r$. The expansion in powers of $X - b_0$, which is the Taylor expansion at $b_0$, is a different object: its coefficients lie in $F(b_0)$, not in $F$, and it carries no information about the field $F$.

**Theorem 16.3.2 ($q$-adic count).** Let $\psi \in F[X]$, $\psi \ne 0$, with $q$-adic expansion $\sum_kP_k(X^q - a)^k$, and let $r > 0$. Assume that every root $\tau$ of every nonzero $P_k$ satisfies $\lvert\tau - b_0\rvert > r$. Then the number of roots of $\psi$ in the closed disc $D(b_0, r)$, counted with multiplicity, is $q\,m(\psi, a, r)$. Also, for every $k$ there is $n_k \in F$, the constant term of $P_k^q$ as a polynomial in $X^q - a$, with $P_k(b_0)^q = n_k$; in particular $\lvert P_k(b_0)\rvert = \lvert n_k\rvert^{1/q}$.

Node: SG0V101607 · Lean: `Singularity.Monomialization.card_roots_filter_absVal_sub_le`

Lean: the last claim, $P_k(b_0)^q \in F$, is `Singularity.Monomialization.exists_aeval_pow_eq`.

*Proof.* Substitute $X = b_0 + Z$. In characteristic $p$,

$$X^q - a = (b_0 + Z)^q - b_0^q = Z^q.$$

Write $P_k(b_0 + Z) = \sum_{0 \le i < q}\pi_{k,i}Z^i$, so that $\pi_{k,0} = P_k(b_0)$. Then

$$\psi(b_0 + Z) = \sum_k\sum_{0 \le i < q}\pi_{k,i}Z^{qk + i}.$$

Every integer $N \ge 0$ is $qk + i$ for exactly one pair $(k, i)$ with $0 \le i < q$, so the coefficient $h_N$ of $Z^N$ in $\psi(b_0 + Z)$ is $\pi_{k,i}$.

Let $P_k \ne 0$, of degree $d_k < q$ and with roots $\tau_1, \dots, \tau_{d_k}$. By hypothesis $\lvert\tau_l - b_0\rvert > r > 0$, so $b_0$ is not a root, $\pi_{k,0} \ne 0$, and

$$P_k(b_0 + Z) = \pi_{k,0}\prod_{l=1}^{d_k}\Big(1 - \frac{Z}{\tau_l - b_0}\Big).$$

The coefficient of $Z^i$ is $\pi_{k,0}$ times the $i$-th elementary symmetric function of the numbers $-1/(\tau_l - b_0)$, each of absolute value less than $r^{-1}$. By the ultrametric inequality,

$$\lvert\pi_{k,i}\rvert\,r^i < \lvert\pi_{k,0}\rvert \qquad (1 \le i < q),$$

where $\pi_{k,i} = 0$ for $i > d_k$.

Now apply the Newton polygon count (Section 5.3): for a nonzero polynomial $h(Z) = \sum_Nh_NZ^N$ over $\Omega$ and $r > 0$, the number of roots of $h$ in $D(0, r)$, with multiplicity, is the largest index $N$ that maximizes $\lvert h_N\rvert r^N$. For $N = qk + i$ with $i \ge 1$ the inequality above gives $\lvert h_N\rvert r^N = \lvert\pi_{k,i}\rvert r^ir^{qk} < \lvert P_k(b_0)\rvert r^{qk} = \lvert h_{qk}\rvert r^{qk}$. So no index with $i \ge 1$ maximizes $\lvert h_N\rvert r^N$, the maximum is attained only at indices $N = qk$, and there $\lvert h_{qk}\rvert r^{qk} = \lvert P_k(b_0)\rvert r^{qk}$. The largest maximizing index is therefore $q\,m(\psi, a, r)$. Since $Z \mapsto b_0 + Z$ maps $D(0, r)$ onto $D(b_0, r)$ and the roots of $\psi(b_0 + Z)$ are the roots of $\psi$ minus $b_0$, with the same multiplicities, this is the number of roots of $\psi$ in $D(b_0, r)$.

For the last claim, write $P_k = \sum_ic_iX^i$. In characteristic $p$, $P_k^q = \sum_ic_i^qX^{qi}$ lies in $F[X^q]$, which is the polynomial ring $F[X^q - a]$. So $P_k^q = Q_k(X^q - a)$ with $Q_k \in F[Y]$. Evaluating at $X = b_0$, where $X^q - a$ vanishes, gives $P_k(b_0)^q = Q_k(0) =: n_k \in F$. $\square$

For $q = 1$ the hypothesis is empty (the $P_k$ are constants), $b_0 = a$, and the theorem is the Newton polygon count for $\psi$ expanded at $a$ (Exercise 16.8.5). The point of the theorem for $q > 1$ is that the count is a multiple of $q$ and that the MacLane degree is computed from the numbers $\lvert n_k\rvert^{1/q}$ with $n_k \in F$, so it depends only on data in $F$ and on $r$.

The hypothesis on the roots of the $P_k$ is exactly what a minimal power approximation provides.

**Corollary 16.3.3 (application to a minimal power approximation).** Let $\rho = \operatorname{dist}(U, F) > 0$, let $(a, j)$ be a minimal power approximation of $U$ over $F$ with $j \ge 1$ (Definition 15.3.3), $q = p^j$, $b_0 = a^{1/q}$, and $\psi \in F[X]$, $\psi \ne 0$.

(a) For every $r$ with $\lvert U^q - a\rvert^{1/q} \le r < \rho$ we have $D(U, r) = D(b_0, r)$, and the number of roots of $\psi$ in this disc, with multiplicity, is $q\,m(\psi, a, r)$.

(b) There is $r_0 < \rho$ such that for every $r$ with $\max(r_0, \lvert U^q - a\rvert^{1/q}) \le r < \rho$ the number of roots of $\psi$ in the open disc $D^-(U, \rho)$, with multiplicity, is $q\,m(\psi, a, r)$. In particular, if $(F, U)$ is a state and $\rho$ is attained, then $\operatorname{pot}(F, U, \psi) = q\,m(\psi, a, r)$ for these $r$.

Node: SG0V101608 · Lean: `Singularity.Monomialization.IsMinimalPowerApproximation.exists_pot_eq`

Lean: part (a) is `Singularity.Monomialization.IsMinimalPowerApproximation.card_roots_filter_le_eq`, and the count in the open disc $D^-(U, \rho)$ of part (b) is `Singularity.Monomialization.IsMinimalPowerApproximation.exists_card_roots_filter_lt_eq`.

*Proof.* (a) $\lvert U - b_0\rvert = \lvert U^q - a\rvert^{1/q} \le r$, so the discs $D(U, r)$ and $D(b_0, r)$ coincide. Let $\tau$ be a root of a nonzero $P_k$. Then $[F^h(\tau) : F^h] \le \deg P_k < q$, and Proposition 15.3.7(1) gives $\lvert U - \tau\rvert \ge \rho > r \ge \lvert U - b_0\rvert$; hence $\lvert\tau - b_0\rvert = \lvert U - \tau\rvert > r$. Theorem 16.3.2 applies.

(b) The polynomial $\psi$ has finitely many roots, so there is $r_0 < \rho$ such that no root $\tau$ has $r_0 < \lvert U - \tau\rvert < \rho$. For $r$ in the given range the roots in $D(U, r)$ are exactly the roots in $D^-(U, \rho)$, and (a) counts them. If $(F, U)$ is a state and $\rho$ is attained, then $B_F(U) = D^-(U, \rho)$ by Lemma 15.1.3(d), and the count is the potential. $\square$

**Remark 16.3.4 (closed discs).** If $\rho$ is not attained, the disc of a state is the closed disc $B_F(U) = D(U, \rho)$ (Lemma 15.1.3(d)), and Theorem 16.3.2 at $r = \rho$ needs the roots of the $P_k$ to satisfy $\lvert\tau - b_0\rvert > \rho$. Proposition 15.3.7(1) gives only $\lvert U - \tau\rvert \ge \rho$, and a root of some $P_k$ may lie on the boundary sphere. Corollary 16.3.3(a) still counts the roots in every closed disc $D(U, r)$ with $r < \rho$, and these counts are multiples of $q$; but the roots of $\psi$ on the sphere $\lvert z - U\rvert = \rho$ are not counted. Whether $\operatorname{pot}(F, U, \psi)$ is still $q$ times a MacLane degree in this case is not known. This is why Corollary 16.3.3 is stated for the open disc, and why the closed disc case appears as the seventh claim after Statement X (Section 16.6). The route to Statement X followed in Section 16.6 avoids the question: it counts zeros at the radius $\lvert U^q - a\rvert^{1/q}$, which is less than $\rho$, as in the last subsection of this section.

*Worked example.* We take the polynomial of the state $\mathrm D^\infty$ of Example 16.6.5: $F = E_0$, $\nu(u) = 1$, $q = p$, $a = u^{p-1}$ and

$$\psi = Y^p - u^pY - u^{p-1} = (Y^p - u^{p-1}) - u^pY,$$

so $P_1 = 1$ and $P_0 = -u^pY$, and $P_k = 0$ for $k \ge 2$. Here $b_0 = u^{(p-1)/p}$ and $\nu(b_0) = 1 - 1/p$. The only root of a nonzero $P_k$ is $0$, at distance $\lvert b_0\rvert = e^{-(1 - 1/p)}$ from $b_0$, so Theorem 16.3.2 applies for every $r$ with $\nu(r) > 1 - 1/p$, writing $\nu(r) = -\log r$. In additive terms,

$$\nu\big(P_0(b_0)\big) = p + 1 - \frac1p, \qquad \nu\big(P_1(b_0)\,r^p\big) = p\,\nu(r).$$

Maximizing $\lvert P_k(b_0)\rvert r^{pk}$ means minimizing these numbers. So $m(\psi, a, r) = 1$ if $p\nu(r) \le p + 1 - 1/p$, that is, if $\nu(r) \le 1 + 1/p - 1/p^2$, and $m(\psi, a, r) = 0$ otherwise. The count is $p$ roots in $D(b_0, r)$ for $1 - 1/p < \nu(r) \le 1 + 1/p - 1/p^2$ and none for larger $\nu(r)$. This agrees with a direct computation. By Example 16.6.5, steps 2 and 3, the roots of $\psi$ are $\sigma$ and $\sigma + \zeta_0u^{p/(p-1)}$, $\zeta_0 \in \mathbb F_p^\times$, where $\sigma = us$, and

$$\nu(\sigma - b_0) = \nu(\sigma^p - u^{p-1})/p = \nu(u^p\sigma)/p = 1 + \frac1p - \frac1{p^2},$$

while the other roots differ from $\sigma$ by elements of value $p/(p - 1)$, which is larger. So all $p$ roots lie at distance exactly $e^{-(1 + 1/p - 1/p^2)}$ from $b_0$, as the count says. In the state $\mathrm D^\infty$ we have $\nu(U - b_0) = 1 + 1/p - 1/p^2$ (Example 16.6.5, step 4), so $D(U, r) = D(b_0, r)$ exactly in the range where the count is $p$; for $1 < \nu(r) \le 1 + 1/p - 1/p^2$, that is, for $\lvert U^p - a\rvert^{1/p} \le r < \rho = e^{-1}$, the count of Corollary 16.3.3(a) is $p$, and $\operatorname{pot}(E_0, U, \psi) = p$ (Example 16.6.5, step 3). Figure 16.3.1 shows the Newton polygon of the expansion.

**Figure 16.3.1 (the MacLane degree as a Newton polygon).** Points $(k, \nu(P_k(b_0)))$ of the $p$-adic expansion of $\psi = Y^p - u^pY - u^{p-1}$ at $a = u^{p-1}$, and the MacLane degree for a radius $r$: it is the abscissa of the last point at which a line of slope $-p\,\nu(r)$ supports the polygon from below.

| $k$ | $P_k$ | $\nu(P_k(b_0))$ | $\nu(P_k(b_0)) + pk\,\nu(r)$ |
|---|---|---|---|
| $0$ | $-u^pY$ | $p + 1 - 1/p$ | $p + 1 - 1/p$ |
| $1$ | $1$ | $0$ | $p\,\nu(r)$ |

The segment joining the two points has slope $-(p + 1 - 1/p)$. For $p\,\nu(r) \le p + 1 - 1/p$ the minimum of the last column is attained at $k = 1$ (at both points when equality holds), so $m = 1$ and the count is $p$; for larger $\nu(r)$ it is attained at $k = 0$ only, and the count is $0$.

The count does not see the shape of the packet. In the worked example the $p$ roots are a single Artin-Schreier packet; for $\psi^2$ and $p \ge 3$ the same computation gives $P_2 = 1$, $P_1 = -2u^pY$, $P_0 = u^{2p}Y^2$, MacLane degree $2$ in the same range, and count $2p$, with every root counted twice (Exercise 16.8.12 carries out the analogous computation for Example 16.5.5).

Lean: the expansion of the worked example is `Singularity.Monomialization.qAdicCoeff_defectExamplePoly`, the MacLane degree of Figure 16.3.1 is `Singularity.Monomialization.macLaneDegree_defectExamplePoly`, and the count of $p$ roots in $D(b_0, r)$ is `Singularity.Monomialization.card_roots_filter_absVal_sub_le_defectExamplePoly`. For $\psi^2$ and $p \ge 3$ the MacLane degree $2$ and the count $2p$ are `Singularity.Monomialization.macLaneDegree_sq_defectExamplePoly` and `Singularity.Monomialization.card_roots_filter_absVal_sub_le_sq_defectExamplePoly`.

### The count at the radius $\sigma^{1/q}$

Corollary 16.3.3 counts the zeros in the disc of a state, and on the boundary of a closed disc it says nothing (Remark 16.3.4). The inside step of Section 16.6 can do with a count at a smaller radius: the radius $\sigma^{1/q}$, where $\sigma = \lvert T^q - a\rvert$ measures how well $a$ approximates $T^q$. At this radius the count is always $q$ times an integer, the integer is computed from elements of $F$, and the computation survives ring maps into power series. In the route to Statement X followed in Section 16.6 this count replaces the closed disc count (the seventh claim after Statement 16.6.4).

Throughout this subsection $T \in \Omega$, $\sigma = \lvert T^q - a\rvert > 0$, and we assume

(R) every zero $\tau \in \Omega$ of every nonzero polynomial over $F$ of degree less than $q$ satisfies $\sigma < \lvert T - \tau\rvert^q$.

Let $\psi \in F[X]$ be nonzero, with $q$-adic expansion $\psi = \sum_kP_kG^k$ at $a$, where $G = X^q - a$. For $P = \sum_ic_iX^i \in F[X]$ write $P^{(q)} = \sum_ic_i^qX^i$. Define $n_{k,i} \in F$ by the Taylor expansion of $P_k^{(q)}$ at $a$,
$$P_k^{(q)}(a + Y) = \sum_{i \ge 0}n_{k,i}Y^i,$$
put $V_k = \lvert n_{k,0}\rvert\,\sigma^{qk}$, and call the largest index $k$ that maximizes $V_k$ the *packet degree* $m_\sigma(\psi)$. It depends only on $\psi$, $a$ and $\sigma$, and it is defined because only finitely many $P_k$ are nonzero and, by (b) below, $V_k > 0$ when $P_k \ne 0$.

*The packet count.* In this setting:

(a) $P_k^q = \sum_in_{k,i}G^i$ for every $k$, and hence $\psi^q = \sum_{k,i}n_{k,i}G^{i + qk}$.

(b) If $P_k \ne 0$, then $n_{k,0} \ne 0$ and $\lvert n_{k,i}\rvert\,\sigma^i < \lvert n_{k,0}\rvert$ for every $i \ge 1$.

(c) The number of zeros of $\psi$ in the closed disc $D(T, \sigma^{1/q})$, counted with multiplicity, is $q\,m_\sigma(\psi)$, and $m_\sigma(\psi) = m(\psi, a, \sigma^{1/q})$.

*Proof.* (a) In characteristic $p$, $(\sum_ic_iX^i)^q = \sum_ic_i^qX^{qi}$, so $P_k^q = P_k^{(q)}(X^q) = P_k^{(q)}(a + G) = \sum_in_{k,i}G^i$. Since Frobenius is additive, $\psi^q = \sum_kP_k^qG^{qk}$, which gives the second formula.

Let $b_0 = a^{1/q}$ as above and put $r = \lvert T - b_0\rvert$. Since $(T - b_0)^q = T^q - a$, we have $r^q = \sigma$, so $r = \sigma^{1/q} > 0$. Let $\tau$ be a zero of a nonzero polynomial over $F$ of degree less than $q$. By (R), $\lvert T - \tau\rvert > r = \lvert T - b_0\rvert$, and so $\lvert\tau - b_0\rvert = \lvert T - \tau\rvert > r$ by the ultrametric equality. This applies to the zeros of every nonzero $P_k$, since $\deg P_k < q$; so the hypothesis of Theorem 16.3.2 holds at the radius $r$.

(b) Let $P_k \ne 0$ and write $P_k(b_0 + Z) = \sum_{0 \le i < q}\pi_{k,i}Z^i$ as in the proof of Theorem 16.3.2. That proof shows $\pi_{k,0} = P_k(b_0) \ne 0$ and $\lvert\pi_{k,i}\rvert\,r^i < \lvert\pi_{k,0}\rvert$ for $i \ge 1$. Substitute $X = b_0 + Z$ in (a): $G$ becomes $(b_0 + Z)^q - b_0^q = Z^q$, and using characteristic $p$ once more,
$$\sum_in_{k,i}Z^{qi} = P_k(b_0 + Z)^q = \sum_i\pi_{k,i}^qZ^{qi}.$$
Hence $n_{k,i} = \pi_{k,i}^q$ for every $i$. So $n_{k,0} = P_k(b_0)^q \ne 0$, which is the element $n_k$ of Theorem 16.3.2, and $\lvert n_{k,i}\rvert\,\sigma^i = (\lvert\pi_{k,i}\rvert\,r^i)^q < \lvert\pi_{k,0}\rvert^q = \lvert n_{k,0}\rvert$ for $i \ge 1$.

(c) By (b), and trivially when $P_k = 0$, $V_k = \lvert P_k(b_0)\rvert^q\,r^{q \cdot qk} = (\lvert P_k(b_0)\rvert\,r^{qk})^q$ for every $k$. Since $t \mapsto t^q$ is strictly increasing on $[0, \infty)$, the indices that maximize $V_k$ are those that maximize $\lvert P_k(b_0)\rvert\,r^{qk}$, so $m_\sigma(\psi) = m(\psi, a, r)$. Since $\lvert T - b_0\rvert = r$, the discs $D(T, r)$ and $D(b_0, r)$ coincide, and Theorem 16.3.2 gives $q\,m(\psi, a, r)$ zeros of $\psi$ in this disc. $\square$

The count asks nothing about the distance of $T$ to $F$ being attained: it takes place at the radius $\sigma^{1/q}$, and (R) only compares that radius with the zeros of polynomials of degree less than $q$. In the inside case, with $T$ a normalized variable, (R) follows from Proposition 15.3.7(1); this is shown in Section 16.6, after Proposition 16.6.3.

Lean: $P^{(q)}$ is `Singularity.Monomialization.powCoeffs`, the Taylor expansion with the coefficients $n_{k,i}$ is `Singularity.Monomialization.packetPoly`, the weight $V_k$ is `Singularity.Monomialization.packetWeight` and the packet degree is `Singularity.Monomialization.packetDegree`. Part (a) is `Singularity.Monomialization.pow_eq_expand_powCoeffs`, `Singularity.Monomialization.qAdicCoeff_pow_eq_comp` and `Singularity.Monomialization.pow_eq_sum_packetPoly_comp`. The choice of $b_0$ and the consequences of (R) are `Singularity.Monomialization.exists_root_of_lt_absVal_pow`, and $n_{k,0} = P_k(b_0)^q$ is `Singularity.Monomialization.coe_coeff_zero_packetPoly`. Part (b) is `Singularity.Monomialization.packetPoly_coeff_lt`, through `Singularity.Monomialization.packetPoly_dominant`. Part (c) is `Singularity.Monomialization.card_roots_filter_pow_le`, with $m_\sigma(\psi) = m(\psi, a, \sigma^{1/q})$ as `Singularity.Monomialization.packetDegree_eq_macLaneDegree` and `Singularity.Monomialization.packetWeight_eq_macLaneWeight_pow`.

*Dominated power series.* The inequality (b) is a dominance that a ring map into power series can preserve. Let $L$ be a commutative ring with a valuation $v\colon L \to [0, \infty)$, that is, $v(xy) = v(x)v(y)$, $v(x + y) \le \max(v(x), v(y))$, $v(0) = 0$ and $v(1) = 1$, and let $r > 0$. A power series $f = \sum_if_iX^i \in L[[X]]$ is *dominated at $r$ with norm $N > 0$ and degree $d$* if $v(f_d)\,r^d = N$, $v(f_i)\,r^i \le N$ for every $i$, and $v(f_i)\,r^i < N$ for every $i > d$. For a polynomial over $\Omega$ this says $\lVert f\rVert_r = N$ and $I_r(f) = d$ (Definition 5.3.1). We say that $f$ *converges at $r$* if $v(f_i)\,r^i \to 0$. Four rules hold.

(D1) The norm and the degree are determined by $f$.

(D2) If $f$ and $g$ are dominated at $r$ with norms $N$, $M$ and degrees $d$, $e$, then $fg$ is dominated at $r$ with norm $NM$ and degree $d + e$. Hence $f^n$ has norm $N^n$ and degree $nd$.

(D3) Let $f_k$, for $k$ in a finite set $K$, be dominated at $r$ with norms $N_k$ and degrees $d_k$, and let $m \in K$ satisfy $N_k \le N_m$ for all $k$, and $d_k < d_m$ whenever $k \ne m$ and $N_k = N_m$. Then $\sum_{k \in K}f_k$ is dominated at $r$ with norm $N_m$ and degree $d_m$.

(D4) If $f$ converges at $r$ and $f^n$, for some $n \ge 1$, is dominated at $r$ with norm $N$ and degree $0$, then $f$ is dominated at $r$ with degree $0$ and a norm $M$ with $M^n = N$.

*Proof.* We use the ultrametric equality: if $v(y) < v(x)$, then $v(x + y) = v(x)$, since $v(x) \le \max(v(x + y), v(-y))$ and $v(-y) = v(y)$. (D1) If $f$ is dominated with $(N, d)$ and with $(N', d')$, then $N = v(f_d)\,r^d \le N'$ and likewise $N' \le N$. If $d < d'$, then $v(f_{d'})\,r^{d'} < N$ by the third condition for $(N, d)$, while it equals $N' = N$; so $d \ge d'$, and by symmetry $d = d'$.

(D2) The coefficient of $X^n$ in $fg$ is $\sum_{s + t = n}f_sg_t$, and $v(f_sg_t)\,r^n = (v(f_s)\,r^s)(v(g_t)\,r^t) \le NM$. If $s > d$ or $t > e$, one factor is less than its bound and the other is at most its bound, so the product is less than $NM$, because $N, M > 0$. For $n > d + e$ every pair has $s > d$ or $t > e$, and for $n = d + e$ every pair other than $(d, e)$ has, while the pair $(d, e)$ gives exactly $NM$. The ultrametric inequality and equality give the three conditions for $(NM, d + e)$. The statement for $f^n$ follows by induction, with $1$ dominated with norm $1$ and degree $0$.

(D3) Let $i \ge d_m$ and $k \ne m$. If $N_k < N_m$, then $v(f_{k,i})\,r^i \le N_k < N_m$; if $N_k = N_m$, then $i > d_k$ and $v(f_{k,i})\,r^i < N_k = N_m$. So for $i = d_m$ the term of $f_m$ has weight exactly $N_m$ and all other terms have smaller weight, for $i > d_m$ all terms have weight less than $N_m$, and for every $i$ all terms have weight at most $N_m$. The ultrametric inequality and equality give the claim.

(D4) If $v(f_i)\,r^i = 0$ for all $i$, then every term in the coefficients of $f^n$ has weight $0$, by the product formula in the proof of (D2), against $N > 0$. So some weight $v(f_i)\,r^i$ is positive. Since the weights tend to $0$, their supremum $M > 0$ is attained, and only at finitely many indices; let $d$ be the largest of them. Then $f$ is dominated with $(M, d)$, and $f^n$ with $(M^n, nd)$ by (D2). By (D1), $M^n = N$ and $nd = 0$, so $d = 0$. $\square$

*The degree statement.* Keep the setting of the packet count, with $\psi \ne 0$, and let $A \subseteq F$ be a subring that contains $a$ and the coefficients of $\psi$. Since $G$ is monic with coefficients in $A$, division with remainder by $G$ stays in $A[X]$, so the $P_k$ lie in $A[X]$, and then so do the $P_k^{(q)}$ and the $n_{k,i}$. Let $H\colon A[X] \to L[[X]]$ be a ring homomorphism and $r > 0$, and assume that $H(G)$ is dominated at $r$ with norm $\sigma$ and degree $e \ge 1$, that $H(n_{k,i})$ is dominated at $r$ with norm $\lvert n_{k,i}\rvert$ and degree $0$ for every nonzero $n_{k,i}$, and that every $H(P_k)$ converges at $r$. Then $H(\psi)$ is dominated at $r$ with degree $e\,m_\sigma(\psi)$ and a norm $N$ with $N^q = V_{m_\sigma(\psi)}$.

*Proof.* Write $m = m_\sigma(\psi)$ and let $K$ be the set of $k$ with $P_k \ne 0$. Let $k \in K$. By (a), which holds in $A[X]$, $H(P_k)^q = \sum_iH(n_{k,i})H(G)^i$, and by (D2) the summand with $n_{k,i} \ne 0$ is dominated with norm $\lvert n_{k,i}\rvert\,\sigma^i$ and degree $ei$. By (b) the summand $i = 0$ has norm $\lvert n_{k,0}\rvert$, larger than the norm of every other summand, so (D3) shows that $H(P_k)^q$ is dominated with norm $\lvert n_{k,0}\rvert$ and degree $0$. By (D4), $H(P_k)$ is dominated with degree $0$ and a norm $M_k$ with $M_k^q = \lvert n_{k,0}\rvert$, and by (D2), $H(P_kG^k) = H(P_k)H(G)^k$ is dominated with norm $M_k\sigma^k$ and degree $ek$, where $(M_k\sigma^k)^q = V_k$. For $k \notin K$, $V_k = 0$, while $V_k > 0$ for $k \in K$ by (b); so $m \in K$. Since $t \mapsto t^q$ is strictly increasing, $M_k\sigma^k \le M_m\sigma^m$ for all $k \in K$, with equality only if $V_k = V_m$, that is, only if $k \le m$; and for such $k \ne m$ we have $ek < em$, because $e \ge 1$. Now (D3) applied to $H(\psi) = \sum_{k \in K}H(P_k)H(G)^k$ gives the norm $N = M_m\sigma^m$ and the degree $em$. $\square$

In the route of Section 16.6, $H$ is to be a Taylor map along a coordinate line of a chart, and the degree statement then counts the zeros of the truncated polynomial of the fifth claim after Statement 16.6.4. That use, and the Taylor map itself, belong to the fourth and fifth claims there, which are not proved.

Lean: the predicate "dominated with norm $N$ and degree $d$" is `Singularity.Monomialization.IsGaussDominant`. (D1) is `Singularity.Monomialization.IsGaussDominant.unique`, (D2) is `Singularity.Monomialization.IsGaussDominant.mul` and `Singularity.Monomialization.IsGaussDominant.pow`, (D3) is `Singularity.Monomialization.isGaussDominant_sum`, and (D4) is `Singularity.Monomialization.IsGaussDominant.of_pow`, with the existence of the norm and the degree for a convergent series as `Singularity.Monomialization.exists_isGaussDominant`. The comparison of the weights $V_k$ with $V_m$ is `Singularity.Monomialization.packetWeight_le_packetDegree`, and the degree statement is `Singularity.Monomialization.isGaussDominant_map_packetDegree`.
