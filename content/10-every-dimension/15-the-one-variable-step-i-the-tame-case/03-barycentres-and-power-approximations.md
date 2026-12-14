---
title: Barycentres and power approximations
nodes: [SG0V10150A, SG0V10150B, SG0V10150C, SG0V10150D, SG0V10150E, SG0V10150F, SG0V10150G]
sources: [EP, Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Barycentres and power approximations

When the potential is positive, the base $l$ is too small, and it has to be enlarged by an algebraic element close to $U$. In characteristic $0$ the natural candidate is the average of a Galois orbit of a zero of $\psi$ near $U$. The orbit is stable under the Galois group, so its average lies in the fixed field, and the average is as close to $U$ as the orbit is. In characteristic $p$ the average fails when the size of the orbit is divisible by $p$, because one cannot divide by it. The Frobenius barycentre replaces it. It does not approximate $U$, which may have no better approximation at all, but it approximates the power $U^q$, where $q$ is the $p$-part of the size of the orbit. This single algebraic fact lies behind the two wild cases of Chapter 16. In this section it gives the definitions of power approximants and the facts about them that Sections 15.4 and 15.5 use.

Throughout the section $E \subseteq \Omega$ is a subfield and $U \in \Omega$. We do not ask that $(E, U)$ be a state: the results are applied to $E = l$, to $E = l^h$, to $E = l(a)$ and to the intermediate fields of Section 15.4.

### Witnesses and power approximants

A zero of $\psi$ near $U$ comes with its conjugates, and some of them may be far from $U$. In the square root example only $x^{1/2}$ is close to $U$, while its conjugate $-x^{1/2}$ is at the distance $\delta$. The barycentre argument needs a polynomial over the base all of whose roots are close to $U$.

**Definition 15.3.1 (open disc witness).** Let $\rho = \mathrm{dist}(U, E)$ and assume $\rho > 0$. An open disc witness of degree $m$ for $U$ over $E$ is a monic polynomial $g \in E[Y]$ of degree $m \ge 1$ all of whose roots lie in the open disc $D^-(U, \rho)$.

Node: SG0V10150A · Lean: `Singularity.Monomialization.IsOpenDiscWitness`

In the $p$-th root example below (Example 15.3.8), $g = Y^p - x$ is a witness of degree $p$: its only root $x^{1/p}$, of multiplicity $p$, lies in the disc. For a non-example, $Y^2 - x$ in the square root example (Example 15.1.6) is not a witness, because its root $-x^{1/2}$ lies on the boundary of $D^-(U, |x|^{1/2})$. If the characteristic is $2$, the same polynomial is $(Y - x^{1/2})^2$, and for $U = x^{1/2}(1 + f)$ it is a witness of degree $2$. The polynomial of the independent defect of Section 16.1 is a non-example of another kind: there the disc $B_l(U)$ is closed, one root lies in the open disc of radius $\delta$ and the other $p - 1$ lie on its boundary sphere, so the polynomial is not a witness, and by Proposition 16.1.3(c) the base has no witness of any degree.

When a witness exists, $U$ may still have no approximation from $E$ better than $\rho$, but a Frobenius power of $U$ has one. The following definitions record how good these approximations are. They are made at an arbitrary radius, because in Section 15.4 the radius is the distance $\delta$ of a smaller field $l$, while the approximations are taken from a larger field $l(a)$.

**Definition 15.3.2 (power approximant).** Let $\rho > 0$ and $j \ge 0$, and put $q = p^j$. A level $j$ approximant of $U$ over $E$ at radius $\rho$ is an element $a \in E$ with
$$|U^q - a| < \rho^q.$$
When $\rho = \mathrm{dist}(U, E)$ we omit the words "at radius $\rho$".

Node: SG0V10150B · Lean: `Singularity.Monomialization.IsPowerApproximant`

**Definition 15.3.3 (minimal power approximation).** Let $\rho > 0$. A minimal power approximation of $U$ over $E$ at radius $\rho$ is a pair $(a, j)$ in which $a$ is a level $j$ approximant of $U$ over $E$ at radius $\rho$, and no level $i$ approximant at radius $\rho$ exists in $E$ for any $i < j$. Again we omit "at radius $\rho$" when $\rho = \mathrm{dist}(U, E)$.

Node: SG0V10150C · Lean: `Singularity.Monomialization.IsMinimalPowerApproximation`

A level $0$ approximant at radius $\rho$ is an element $a \in E$ with $|U - a| < \rho$. If $\rho \le \mathrm{dist}(U, E)$, there is none, and a minimal power approximation has $j \ge 1$. Level $0$ occurs when the radius is the distance of a smaller field: for a Krasner pair $(a, 0)$ of Section 15.4, $a$ is a level $0$ approximant over $l(a)$ at radius $\delta = \mathrm{dist}(U, l)$. If $a$ is a level $j$ approximant, then $a^p$ is a level $j + 1$ approximant, since $|U^{pq} - a^p| = |U^q - a|^p < \rho^{pq}$; so the level of a minimal power approximation is the least level that occurs.

In Example 15.3.8, $(x, 1)$ is a minimal power approximation of $U = x^{1/p}(1 + f)$ over $k(x)$: $|U^p - x| < |x|$, and there is no level $0$ approximant because $\rho$ is the distance. For a non-example, $(x^p, 2)$ is a level $2$ approximant there, since $|U^{p^2} - x^p| = |U^p - x|^p$, but it is not minimal.

### The Frobenius barycentre

The barycentre of the roots $\tau_1, \ldots, \tau_m$ of a monic $g \in E[Y]$ is $e_1(\tau)/m$, where $e_1$ is the first elementary symmetric function; it lies in $E$ when $p \nmid m$. If $m = qm'$ with $p \nmid m'$, the natural replacement is $e_q(\tau)/\binom{m}{q}$, which is close to the $q$-th power of each root when the roots are close to each other. Its main use is through the identity $(U - c)^q = U^q - c^q$: in characteristic $p$, approximating $(U - c)^q$ is the same as approximating $U^q$. Theorem 5.3.6 is the Frobenius barycentre for discs in $\Omega$. The form needed here keeps track of the centre $c$ and of the radii, and its proof is short, so we give it in full.

**Proposition 15.3.4 (Frobenius barycentre, the estimate).** Let $g \in E[Y]$ be monic of degree $m = qm'$ with $q = p^j$ and $p \nmid m'$, with roots $\tau_1, \ldots, \tau_m$ in $\Omega$, listed with multiplicity. Let $\rho' \ge 0$ with $|U - \tau_i| \le \rho'$ for all $i$, and let $c \in E$ with $R = |U - c| > \rho'$. Then
$$b = \binom{m}{q}^{-1} e_q(\tau_1 - c, \ldots, \tau_m - c) + c^q$$
lies in $E$ and satisfies
$$|U^q - b| \le R^{q-1}\rho'.$$

Node: SG0V10150D · Lean: `Singularity.Monomialization.frobeniusBarycentre_estimate`

Lean: in the big field, for $\Omega$ algebraically closed, with the barycentre $b$ as `Singularity.Monomialization.frobeniusBarycentre`; the congruence for $\binom mq$ is `Singularity.Monomialization.choose_pow_mul_pow_eq` and the telescoping bound is `Singularity.Monomialization.absVal_prod_sub_pow_mul_le`.

*Proof.* In $\mathbb F_p[X]$ we have $(1 + X)^{m} = ((1 + X)^q)^{m'} = (1 + X^q)^{m'}$, and the coefficient of $X^q$ on the right is $m'$. Hence $\binom{m}{q} \equiv m' \not\equiv 0 \pmod p$, so $\binom{m}{q}$ is a nonzero element of $\mathbb F_p \subseteq k$, of absolute value $1$. The numbers $\tau_i - c$ are the roots of the monic polynomial $g(Y + c) \in E[Y]$, so $e_q(\tau_1 - c, \ldots, \tau_m - c)$ is up to sign one of its coefficients and lies in $E$. Thus $b \in E$.

Put $y = U - c$ and $t_i = \tau_i - c$. Then $|y| = R$ and $|t_i - y| = |\tau_i - U| \le \rho' < R$, so $|t_i| = R$ for all $i$. For a subset $I = \{i_1 < \cdots < i_q\}$ of $\{1, \ldots, m\}$ put $t_I = t_{i_1}\cdots t_{i_q}$. Then
$$t_I - y^q = \sum_{s=1}^{q} t_{i_1}\cdots t_{i_{s-1}}\,(t_{i_s} - y)\,y^{q-s},$$
because the sum telescopes. Each term has absolute value at most $R^{s-1}\rho'R^{q-s} = R^{q-1}\rho'$, so $|t_I - y^q| \le R^{q-1}\rho'$. Summing over the $\binom{m}{q}$ subsets,
$$e_q(t) = \binom{m}{q}y^q + \sum_I (t_I - y^q), \qquad \Big|\binom{m}{q}^{-1}e_q(t) - y^q\Big| \le R^{q-1}\rho'.$$
Finally $y^q = (U - c)^q = U^q - c^q$, since $q$ is a power of the characteristic. So $\binom{m}{q}^{-1}e_q(t) - y^q = b - U^q$, and the claim follows. $\square$

The proof uses nothing about $E$ beyond the fact that it is a field of characteristic $p$ containing the coefficients of $g$ and the point $c$. The point $c$ must be farther from $U$ than all roots, and the estimate is good when $R$ is not much larger than $\rho'$. The next theorem chooses $c$ accordingly.

**Theorem 15.3.5 (Frobenius barycentre).** Let $\rho = \mathrm{dist}(U, E) > 0$, and let $g$ be an open disc witness for $U$ over $E$ of degree $m = qm'$, where $q = p^j$ and $p \nmid m'$. Then $E$ contains a level $j$ approximant of $U$: there is $b \in E$ with $|U^q - b| < \rho^q$.

Node: SG0V10150E · Lean: `Singularity.Monomialization.exists_frobeniusBarycentre`

Lean: in the big field, from Proposition 15.3.4, `Singularity.Monomialization.frobeniusBarycentre_estimate`. Theorem 15.4.5 and Section 16.2 are proved from it.

*Proof.* The roots $\tau_i$ of $g$ lie in $D^-(U, \rho)$ and are finitely many, so $\rho' = \max_i |U - \tau_i|$ satisfies $\rho' < \rho$. If $q = 1$, take any $c \in E$; then $R = |U - c| \ge \rho > \rho'$, and Proposition 15.3.4 gives $b \in E$ with $|U - b| \le \rho' < \rho$. Let $q > 1$. If $\rho' = 0$, take any $c \in E$ and get $|U^q - b| \le 0$. If $\rho' > 0$, the number $\rho(\rho/\rho')^{1/(q-1)}$ is larger than $\rho$, and since $\rho$ is the infimum of the $|U - c|$, there is $c \in E$ with
$$\rho \le R = |U - c| < \rho\,(\rho/\rho')^{1/(q-1)}.$$
Then $R > \rho'$, and Proposition 15.3.4 gives $b \in E$ with $|U^q - b| \le R^{q-1}\rho' < \rho^{q-1}(\rho/\rho')\rho' = \rho^q$. $\square$

When $q = 1$ the theorem gives an element of $E$ closer to $U$ than the distance, which is impossible. This is the tame barycentre: in the tame situation no polynomial over the base has all its roots in the open disc.

**Corollary 15.3.6 (tame barycentre).** Let $\rho = \mathrm{dist}(U, E) > 0$.

(a) There is no open disc witness for $U$ over $E$ of degree prime to $p$.

(b) Let $z \in \Omega \setminus E$ with $z^p \in E$, and let $\tau \in \Omega$ be algebraic over $E$ with $[E(\tau) : E] < p$. Then $\mathrm{dist}(z, E) \le |z - \tau|$.

Node: SG0V10150F · Lean: `Singularity.Monomialization.not_isOpenDiscWitness`

Lean: in the big field, for $\Omega$ algebraically closed: part (a) is `Singularity.Monomialization.not_isOpenDiscWitness`, and part (b), without the hypothesis $z \notin E$, is `Singularity.Monomialization.distance_le_absVal_sub_of_pow_mem`.

*Proof.* (a) A witness of degree $m$ with $p \nmid m$ has $j = 0$, and Theorem 15.3.5 gives $b \in E$ with $|U - b| < \rho$, against the definition of $\rho$.

(b) If $\mathrm{dist}(z, E) = 0$ there is nothing to prove, so let $\rho_z = \mathrm{dist}(z, E) > 0$ and suppose $|z - \tau| < \rho_z$. By Proposition 13.3.2 (H1), $\mathrm{dist}(z, E^h) = \rho_z$. Let $g$ be the minimal polynomial of $\tau$ over $E^h$; its degree is at most $[E(\tau) : E] < p$. Its roots are the images $\sigma\tau$ of $\tau$ under $E^h$-embeddings $\sigma$ of the algebraic closure of $E^h$ in $\Omega$ into itself, and these are isometries by (H3). The element $z$ is the only $p$-th root of $z^p \in E$, so $\sigma z = z$, and $|z - \sigma\tau| = |\sigma(z - \tau)| = |z - \tau| < \rho_z$. So $g$ is an open disc witness for $z$ over $E^h$ of degree prime to $p$, which (a), applied to $E^h$, excludes. $\square$

Part (b) is the form in which the corollary is used for purely inseparable elements: an element $z$ with $z^p \in E$ cannot be approximated better than its distance to $E$ by elements of degree less than $p$. Exercise 15.7.5 shows that the bound on the degree is needed.

### Minimal power approximations

A minimal power approximation $(a, j)$ with $j \ge 1$ says more than that lower levels do not occur. It keeps algebraic elements of small degree away from $U$, it keeps $a$ away from the $p$-th powers, and it survives henselization.

**Proposition 15.3.7 (minimal power approximations).** Let $\rho = \mathrm{dist}(U, E) > 0$, and let $(a, j)$ be a minimal power approximation of $U$ over $E$ with $j \ge 1$; put $q = p^j$.

(1) Every $\tau \in \Omega$ algebraic over $E$ with $[E^h(\tau) : E^h] < q$ satisfies $|U - \tau| \ge \rho$.

(2) $|a - b^p| \ge \rho^q$ for every $b \in E$; thus $\mathrm{dist}(a, E^p) \ge \rho^q$, where $E^p = \{b^p : b \in E\}$.

(3) $\mathrm{dist}(U, E^h) = \rho$, and $(a, j)$ is a minimal power approximation of $U$ over $E^h$.

Node: SG0V10150G · Lean: `Singularity.Monomialization.IsMinimalPowerApproximation.distance_le_absVal_sub`

Lean: part (1) is `Singularity.Monomialization.IsMinimalPowerApproximation.distance_le_absVal_sub`, part (2) is `Singularity.Monomialization.IsMinimalPowerApproximation.le_absVal_sub_pow`, with `Singularity.Monomialization.IsMinimalPowerApproximation.ne_pow`: $a$ is not a $p$-th power in $E$, and part (3) is `Singularity.Monomialization.IsMinimalPowerApproximation.toHenselizationIn`.

*Proof.* (3) The equality $\mathrm{dist}(U, E^h) = \rho$ is Proposition 13.3.2 (H1). The element $a \in E \subseteq E^h$ is a level $j$ approximant over $E^h$. Suppose $c \in E^h$ is a level $i$ approximant over $E^h$ with $i < j$, so that $|U^{p^i} - c| < \rho^{p^i}$. By (H1), $E^h$ lies in the closure of $E$, so there is $c' \in E$ with $|c - c'| < \rho^{p^i}$, and then $|U^{p^i} - c'| < \rho^{p^i}$. This contradicts the minimality of $(a, j)$ over $E$.

(1) Suppose $|U - \tau| < \rho$, and let $g$ be the minimal polynomial of $\tau$ over $E^h$, of degree $n < q$. Let $\sigma$ be an $E^h$-automorphism of the algebraic closure of $E^h$ in $\Omega$; it is an isometry by (H3). Since $|U^q - \tau^q| = |U - \tau|^q < \rho^q$ and $|U^q - a| < \rho^q$, we have $|\tau^q - a| < \rho^q$. As $a \in E^h$, $\sigma a = a$, and so $|\sigma\tau^q - a| = |\sigma(\tau^q - a)| < \rho^q$. Hence $|U - \sigma\tau|^q = |U^q - \sigma\tau^q| < \rho^q$, that is, $|U - \sigma\tau| < \rho$. Every root of $g$ is of the form $\sigma\tau$, so $g$ is an open disc witness for $U$ over $E^h$, of degree $n = p^in'$ with $p \nmid n'$ and $p^i \le n < q$, so $i < j$. Theorem 15.3.5 over $E^h$ gives a level $i$ approximant in $E^h$, which contradicts (3).

(2) Suppose $b \in E$ has $|a - b^p| < \rho^q$. Then $|U^q - b^p| < \rho^q$. But $U^q - b^p = (U^{q/p} - b)^p$, so $|U^{q/p} - b| < \rho^{q/p}$, and $b$ is a level $j - 1$ approximant over $E$. This contradicts minimality. $\square$

Part (2) is the link to derivations in Section 16.4: the element $a$ is far from the $p$-th powers of $E$, and Chapter 17 turns such a distance into a bound for a derivation. It is the only place where the condition "$a$ is not close to a $p$-th power" enters, and it uses no hypothesis on $k$. Part (1) is used in the smallness lemma of Section 15.5 for a unit start.

### The p-th root example

The following example is the simplest wild state. Section 15.4 uses it again.

**Example 15.3.8 (the $p$-th root example).** Let $k$ be algebraically closed, let $\Omega$ contain the field of Puiseux series over $k$ with $|x| = e^{-1}$, put $l = k(x)$, choose $f \in xk[[x]]$ transcendental over $k(x)$, and put
$$U = x^{1/p}(1 + f), \qquad \psi = Y^p - x.$$

*The state and the distance.* Every exponent in the expansion of $U$ lies in $\tfrac1p + \mathbb Z$, and every exponent of an element of $l$ is an integer. So $|U - c| = \max(|U|, |c|) \ge |x|^{1/p}$ for $c \in l$, with equality at $c = 0$, and $\delta = |x|^{1/p}$ is attained. Its $p$-th power $|x|$ lies in $|l^\times|$, while $\delta$ itself does not. As in Example 15.1.6, $U$ is transcendental over $l$, the field $l(U)$ has value group in $|x|^{\frac1p\mathbb Z}$ and residue field $k$, and $(l, U)$ is a state with $|U| < 1$.

*The potential.* The polynomial $\psi = (Y - x^{1/p})^p$ has the single zero $x^{1/p}$, of multiplicity $p$, and $|U - x^{1/p}| = |x^{1/p}f| \le |x|^{1 + 1/p} < \delta$. So $\psi$ is an open disc witness of degree $p$, and $\mathrm{pot}(l, U, \psi) = p$. The zero has degree $p$ over $l^h$, because $Y^p - x$ is irreducible over $l^h$ (its root has value $|x|^{1/p} \notin |(l^h)^\times| = |x|^{\mathbb Z}$). So $\mathrm{rds}(l, \psi) = p \cdot p = p^2$ and $\mu(l, U, \psi) = (2p, p^2)$.

*The barycentre.* Here $m = q = p$ and $m' = 1$, so $\binom{p}{p} = 1$. Take $c = 0$. All $p$ roots equal $x^{1/p}$, so $e_p(\tau) = (x^{1/p})^p = x$ and $b = x$. Proposition 15.3.4 with $\rho' = |x|^{1 + 1/p}$ and $R = |x|^{1/p}$ predicts $|U^p - x| \le |x|^{(p-1)/p}|x|^{1 + 1/p} = |x|^2$. In fact
$$U^p - x = x(1 + f)^p - x = xf^p, \qquad |U^p - x| \le |x|^{1 + p} < \delta^p = |x|.$$
So $x$ is a level $1$ approximant, and as $\delta$ is the distance there is no level $0$ approximant: $(x, 1)$ is a minimal power approximation of $U$ over $l$.

*The consequences.* Proposition 15.3.7(2) says $|x - b^p| \ge |x|$ for $b \in l$. Directly: $b^p$ has only exponents divisible by $p$ in its expansion, and $1$ is not divisible by $p$, so no cancellation occurs with $x$. Proposition 15.3.7(1) says that no element of degree less than $p$ over $l^h$ lies in $D^-(U, \delta)$. Finally the potential $p$ is a multiple of the level $q = p$, as Corollary 16.3.3 requires in general.

Lean: the example for $x = t$ and $f$ of positive order. The elements of $l$ have integer order (`Singularity.Monomialization.exists_order_eq_intCast_of_mem_adjoinOne`), so $\delta = |U|$ (`Singularity.Monomialization.distance_rootExample`), $\delta^p = |x|$ and $\delta = |x|^{1/p}$ (`Singularity.Monomialization.distance_pow_rootExample`, `Singularity.Monomialization.distance_eq_rpow_rootExample`), and $\delta \notin |l^\times|$ while $|x| \in |l^\times|$ (`Singularity.Monomialization.distance_not_mem_valueSet_rootExample`, `Singularity.Monomialization.absVal_mem_valueSet_rootExample`). The factorization $\psi = (Y - x^{1/p})^p$ is `Singularity.Monomialization.map_rootExample`, and $\psi$ is an open disc witness with $\mathrm{pot}(l, U, \psi) = p$ (`Singularity.Monomialization.isOpenDiscWitness_rootExample`, `Singularity.Monomialization.pot_rootExample`). The pair $(x, 1)$ is a minimal power approximation (`Singularity.Monomialization.isMinimalPowerApproximation_rootExample`). Lean also shows that $(x^p, 2)$ is a level $2$ approximant that is not minimal (`Singularity.Monomialization.isPowerApproximant_two_rootExample`, `Singularity.Monomialization.not_isMinimalPowerApproximation_two_rootExample`). For $f$ transcendental over $l$, $U$ has rational exponents and $|U| < 1$ (`Singularity.Monomialization.mem_ratSeries_rootExample`, `Singularity.Monomialization.absVal_lt_one_rootExample`), $U$ is transcendental over $l$ (`Singularity.Monomialization.transcendental_rootExample`), $l(U)$ has rational rank $1$ and residue field $k$ (`Singularity.Monomialization.ratRank_rootExample`, `Singularity.Monomialization.residueTrdeg_rootExample`), and $(l, U)$ is a state (`Singularity.Monomialization.isState_rootExample`). For $\Omega$ algebraically closed, the zero $x^{1/p}$ has degree $p$ over $l^h$ (`Singularity.Monomialization.natDegree_minpoly_rootExample`), $\psi$ is irreducible over $l^h$ (`Singularity.Monomialization.irreducible_rootExample`), $\mathrm{rds}(l, \psi) = p^2$ (`Singularity.Monomialization.rootDegreeSum_rootExample`) and $\mu(l, U, \psi) = (2p, p^2)$ (`Singularity.Monomialization.measure_rootExample`). For $k$ of characteristic $p$, the consequences of Proposition 15.3.7 are `Singularity.Monomialization.absVal_le_absVal_sub_pow_rootExample`, $|x - b^p| \ge |x|$ for $b \in l$, and `Singularity.Monomialization.distance_le_absVal_sub_rootExample`, no element of degree less than $p$ over $l^h$ lies in $D^-(U, \delta)$. So the whole example is in Lean.

If $p = 2$, the polynomial $\psi = Y^2 - x$ is the polynomial of the square root example, but now its two zeros coincide, and both lie in the disc. For $p \ne 2$ the first measure entry is $2$ in Example 15.1.6 and $2p$ here, so the same disc carries one zero in the tame example and $p$ zeros in the wild one.

**Figure 15.3.1 (two barycentres).** Draw two pictures side by side. On the left, the square root example: the zeros $x^{1/2}$ and $-x^{1/2}$ at distance $|x|^{1/2}$ from each other, $U$ very close to $x^{1/2}$, and their average $0$ on the boundary circle of the disc around $U$; the average is no better than the distance, and no element of $l$ is. On the right, the $p$-th root example: $p$ coincident zeros at $x^{1/p}$, close to $U$; their average cannot be formed because $p = 0$ in $k$, and no element of $l$ is closer to $U$ than $|x|^{1/p}$. Below the right picture draw the image under $z \mapsto z^p$: the zeros go to $x$, the point $U$ goes to $U^p$, and $x \in l$ lies at distance less than $|x| = \delta^p$ from $U^p$. The Frobenius barycentre is the point $x$ in this lower picture.

| Example | witness | $m$ | $q$ | barycentre | approximation |
|---|---|---|---|---|---|
| square root, $p \ne 2$ | none ($-x^{1/2}$ on the boundary) | none | none | none | no approximant |
| square root, $p = 2$ | $Y^2 - x$ | $2$ | $2$ | $x$ | $\lvert U^2 - x\rvert < \delta^2$ |
| $p$-th root | $Y^p - x$ | $p$ | $p$ | $x$ | $\lvert U^p - x\rvert < \delta^p$ |

The results of this section give two kinds of algebraic element near $U$: an element of the base closer to $U$ than the distance of a smaller base (level $0$), or an element close to a Frobenius power of $U$ (level $j \ge 1$). Section 15.4 constructs such an element canonically and sorts the outcome into three cases.
