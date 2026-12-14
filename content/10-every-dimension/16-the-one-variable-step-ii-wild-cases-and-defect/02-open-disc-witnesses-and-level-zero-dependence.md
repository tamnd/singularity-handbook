---
title: Open disc witnesses and level-zero dependence
nodes: [SG0V101604, SG0V101605]
sources: [Kuh10b, Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Open disc witnesses and level-zero dependence

Section 16.1 distinguished dependent from independent defect by the supremum of $\nu(\vartheta - F)$. The one variable step does not see $\vartheta$; it sees the element $U$ and the base. The question that it asks is whether some Frobenius power $U^{p^j}$ is approximated by the base better than the corresponding power of the distance, that is, whether a power approximant exists (Definition 15.3.2). In Example 16.1.5 the $p$-th power of $s$ is close to $u^{-1} \in E_0$, while $s$ is at distance $1$ from $E_0^h$; in Proposition 16.1.3 no power of $U$ is better approximated than $U$. This section shows that the existence of a level $1$ approximant is the same as the existence of a polynomial of degree $p$ over the base all of whose roots lie in the open disc. We call this *dependence at level zero*: it concerns the first step of the Frobenius tower $U, U^p, U^{p^2}, \dots$, from level $0$ to level $1$. The equivalence explains why the three cases of Definition 15.4.3 are the right ones: a Krasner pair has level $j \ge 1$ exactly when the base, after the adjunction of $a$, has witnesses but none of degree prime to $p$.

Throughout the section $E \subseteq \Omega$ is a subfield, $U \in \Omega$ and $\rho = \operatorname{dist}(U, E) > 0$. Recall from Definition 15.3.1 that an open disc witness of degree $m$ is a monic $g \in E[Y]$ of degree $m$ all of whose roots lie in $D^-(U, \rho)$, and from Definition 15.3.2 that a level $j$ approximant is an element $b \in E$ with $\lvert U^q - b\rvert < \rho^q$, where $q = p^j$.

**Theorem 16.2.1 (level-zero dependence).** The following are equivalent:

(a) $E$ has a level $1$ approximant;

(b) $E$ has an open disc witness of degree $p$;

(c) $E$ has an open disc witness of some degree $m$ with $v_p(m) = 1$.

Node: SG0V101604 · Lean: `Singularity.Monomialization.levelZeroDependence_tfae`

Lean: with Theorem 15.3.5, `Singularity.Monomialization.exists_frobeniusBarycentre`; (a) implies (b) at every level is `Singularity.Monomialization.isOpenDiscWitness_X_pow_sub_C`.

*Proof.* (a) implies (b). Let $b \in E$ with $\lvert U^p - b\rvert < \rho^p$, and let $b^{1/p}$ be the $p$-th root of $b$ in $\Omega$. Then $g = Y^p - b = (Y - b^{1/p})^p$ is monic of degree $p$ over $E$, its only root is $b^{1/p}$, and $\lvert U - b^{1/p}\rvert = \lvert(U - b^{1/p})^p\rvert^{1/p} = \lvert U^p - b\rvert^{1/p} < \rho$. So $g$ is an open disc witness of degree $p$.

(b) implies (c), since $v_p(p) = 1$.

(c) implies (a). Write $m = pm'$ with $p \nmid m'$. Theorem 15.3.5 with $j = 1$ gives a level $1$ approximant. $\square$

The proof of (c) implies (a) is where the work lies: the element $b$ is the Frobenius barycentre $e_p(\tau - c)/\binom{m}{p} + c^p$ of the roots of the witness (Proposition 15.3.4). For a witness $Y^p - \gamma Y - \beta$ of Artin-Schreier type, $m = p$ and $c = 0$, the barycentre is $e_p$ of the roots, which is their product $(-1)^p(-\beta) = \beta$ (for $p = 2$ also, since $-1 = 1$); so $U^p$ is close to minus the constant term. Example 16.6.5 below is of this kind, with $b = u^{p-1}$.

**Remark 16.2.2 (the exponents $\lambda_j$).** For $j \ge 0$ put

$$\lambda_j = p^{-j}\sup_{c \in E}\nu\big(U^{p^j} - c\big) \in \mathbb R \cup \{\infty\}.$$

Then $\lambda_0 = -\log\rho$, and $\lambda_j \le \lambda_{j+1}$, because $\nu(U^{p^{j+1}} - c^p) = p\,\nu(U^{p^j} - c)$ for every $c \in E$. A level $j$ approximant exists if and only if some $c \in E$ has $\nu(U^{p^j} - c) > p^j\lambda_0$, that is, if and only if $\lambda_j > \lambda_0$. So condition (a) of Theorem 16.2.1 says $\lambda_1 > \lambda_0$, and the sequence $(\lambda_j)$ measures how much better the Frobenius powers of $U$ are approximated than $U$ itself. Volume 9 describes the same phenomenon through pseudo-Cauchy sequences: there a pseudo-Cauchy sequence of degree $p$ in a henselian field with algebraically closed residue field is called dependent if it has a limit $\eta$ with $\eta^p$ in the field (Volume 9, Definition 14.26.1, following [Kuh10b, Section 4]). If $U$ is a limit of such a sequence $(c_n)$ in $E$ and $(a)$ holds with $b$, then $\eta = b^{1/p}$ satisfies $\nu(U - \eta) > \lambda_0 \ge \nu(U - c_n)$ for all $n$, so $\nu(\eta - c_n) = \nu(U - c_n)$ and $\eta$ is again a limit, with $\eta^p = b \in E$. So level-zero dependence gives dependence in the sense of Volume 9.

Lean: the last claim, for a level $j$ approximant $b$ and $\eta^{p^j} = b$, is `Singularity.Monomialization.IsPowerApproximant.isPseudoLimit`: $\eta$ is again a limit of the sequence, and $\eta^{p^j} \in E$. It goes through `Singularity.Monomialization.IsPowerApproximant.absVal_sub_lt` and `Singularity.Monomialization.IsPowerApproximant.absVal_sub_eq`.

Since the condition in Theorem 16.2.1 is a condition on witnesses of one degree, it is natural to ask about all degrees at once. Every power approximant gives a witness and conversely, and the levels match the $p$-adic valuations of the degrees.

**Corollary 16.2.3 (levels and witnesses).** Let $j \ge 0$ and $q = p^j$.

(a) $E$ has a level $j$ approximant if and only if it has an open disc witness of degree $q$. A level $j$ approximant $b$ gives the level $j + 1$ approximant $b^p$.

(b) $E$ has an open disc witness if and only if it has a power approximant at some level. In that case the least level of a power approximant equals the least value of $v_p(m)$ over the degrees $m$ of open disc witnesses, and it is at least $1$.

(c) $E$ has no open disc witness if and only if $\lambda_j = \lambda_0$ for every $j \ge 0$.

Node: SG0V101605 · Lean: `Singularity.Monomialization.exists_isPowerApproximant_iff_isOpenDiscWitness`

Lean: with Theorem 15.3.5, `Singularity.Monomialization.exists_frobeniusBarycentre`: the levels closed upwards, `Singularity.Monomialization.IsPowerApproximant.pow`; the least levels, `Singularity.Monomialization.setOf_isPowerApproximant_eq`, `Singularity.Monomialization.exists_isOpenDiscWitness_iff` and `Singularity.Monomialization.not_isPowerApproximant_zero`; no witness, `Singularity.Monomialization.not_exists_isOpenDiscWitness_iff`.

*Proof.* (a) If $b$ is a level $j$ approximant, $Y^q - b = (Y - b^{1/q})^q$ is a witness of degree $q$, as in the proof of Theorem 16.2.1. Conversely, a witness of degree $q$ gives a level $j$ approximant by Theorem 15.3.5. If $\lvert U^q - b\rvert < \rho^q$, then $\lvert U^{pq} - b^p\rvert = \lvert U^q - b\rvert^p < \rho^{pq}$.

(b) A witness of degree $m$ gives a level $v_p(m)$ approximant by Theorem 15.3.5, and a level $j$ approximant gives a witness of degree $p^j$, with $v_p(p^j) = j$; so the two minima agree. A level $0$ approximant would be $b \in E$ with $\lvert U - b\rvert < \rho = \operatorname{dist}(U, E)$, which does not exist; so the minimum is at least $1$, which is Corollary 15.3.6.

(c) By (b), $E$ has no witness if and only if it has no power approximant at any level, and by Remark 16.2.2 this means $\lambda_j \le \lambda_0$, hence $\lambda_j = \lambda_0$, for every $j$. $\square$

In particular, a minimal power approximation $(a, j)$ of $U$ over $E$ (Definition 15.3.3) has $j$ equal to the least $p$-adic valuation of the degree of a witness. In a Krasner pair $(a, j)$ of a state $(l, U)$ the level $j$ refers to the field $l(a)$ and the radius $\delta = \operatorname{dist}(U, l)$; when $j \ge 1$ the minimality in Definition 15.4.2 gives $\operatorname{dist}(U, l(a)) = \delta$, and then Corollary 16.2.3 applies to $E = l(a)$ and says that $l(a)$ has witnesses of degree $p^j$ and none of degree with smaller $p$-adic valuation.

*Worked example.* We compute $\lambda_0$ and $\lambda_1$, and decide Theorem 16.2.1, for four states. In each case $\nu(x) = 1$ or $\nu(u) = 1$.

1. E2 of Chapter 15: $l = k(x)$ with the $x$-adic valuation, $U = x^{1/p}(1 + f)$ with $f \in xk[[x]]$ transcendental over $k(x)$. Elements of $l$ have integer values, so $\nu(U - c) = \min(1/p, \nu(c)) \le 1/p$ and $\lambda_0 = 1/p$, attained at $c = 0$. Next $U^p = x + xf^p$ lies in the completion $k((x))$ of $l$, so $\sup_c\nu(U^p - c) = \infty$ and $\lambda_1 = \infty$. The witness is $Y^p - x$ and $b = x$.

2. Example 16.5.5: $l = k(x)$, $U = x\tau + xf$ with $\tau = \sum_{n \ge 1}x^{-1/p^n}$. Here $\nu(U) = 1 - 1/p$, and as in 1, $\lambda_0 = 1 - 1/p$, attained at $0$. Since $\tau^p = x^{-1} + \tau$, $U^p = x^{p-1} + x^p\tau + x^pf^p$. For $c \in l$ the element $x^{p-1} - c + x^pf^p$ has integer support, while $x^p\tau = \sum_{n \ge 1}x^{p - 1/p^n}$ has support outside $\mathbb Z$ with least exponent $p - 1/p$; so $\nu(U^p - c) \le p - 1/p$, with equality for $c = x^{p-1}$. Hence $\lambda_1 = 1 - 1/p^2 > \lambda_0$, and $b = x^{p-1}$. A witness of degree $p$ is $\psi = Y^p - x^{p-1}Y - x^{p-1}$ itself (Example 16.5.5, step 2).

3. The independent state of Proposition 16.1.3: by part (c) of that proposition, $\nu(U^{p^j} - b) < p^j\nu(g)$ for every $b \in E$, and the elements $b = g^{p^j}(c + c_j)$ with $c \in E$ close to $\vartheta$ show that the supremum is $p^j\nu(g)$. So $\lambda_j = \lambda_0 = \nu(g)$ for every $j$: there is no witness at all, in accordance with Corollary 16.2.3(c).

4. The state $\mathrm D^\infty$ of Example 16.6.5: $l = E_0$, $U = u(s + \chi)$. There $\lambda_0 = 1$, not attained, and $\lambda_1 = 1 + 1/p$, not attained (Example 16.6.5, steps 1 and 5). So $\lambda_1 > \lambda_0$, and $b = u^{p-1}$ is a level $1$ approximant, since $\nu(U^p - u^{p-1}) = p + 1 - 1/p > p$.

The four states show the four possibilities: an approximant at level $1$ with $\rho$ attained (1 and 2), no approximant at any level (3), and an approximant at level $1$ with $\rho$ not attained (4). In 1 and 2 the value $\rho$ is not in the value group of the base, and the state will be in case W-out; in 4 every value $\lvert U - c\rvert$ lies in the value group, and the state will be in case W-in.
