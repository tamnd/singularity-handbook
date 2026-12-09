---
title: The q-adic count
nodes: [SG0V101606, SG0V101607, SG0V101608]
sources: [Mac36, Vaq07, NS14]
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

**Remark 16.3.4 (closed discs).** If $\rho$ is not attained, the disc of a state is the closed disc $B_F(U) = D(U, \rho)$ (Lemma 15.1.3(d)), and Theorem 16.3.2 at $r = \rho$ needs the roots of the $P_k$ to satisfy $\lvert\tau - b_0\rvert > \rho$. Proposition 15.3.7(1) gives only $\lvert U - \tau\rvert \ge \rho$, and a root of some $P_k$ may lie on the boundary sphere. Corollary 16.3.3(a) still counts the roots in every closed disc $D(U, r)$ with $r < \rho$, and these counts are multiples of $q$; but the roots of $\psi$ on the sphere $\lvert z - U\rvert = \rho$ are not counted. Whether $\operatorname{pot}(F, U, \psi)$ is still $q$ times a MacLane degree in this case is not known. This is why Corollary 16.3.3 is stated for the open disc, and why the closed disc case appears as the seventh claim after Statement X (Section 16.6).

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
