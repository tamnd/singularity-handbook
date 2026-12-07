---
title: "An Artin-Schreier coordinate and the one-class bases"
nodes: []
sources: [Kap42, EP]
status: drafted
drafted_by: writer
reviewed_by: []
---
## An Artin-Schreier coordinate and the one-class bases

Question 9.8.26 asks whether some field with $\tau = 2$ lies in cell 4. It is leaf R-CP1 of Target T5. Theorem 9.121.25 splits a step in (O2) over a base $K'$ of cell at most 3 into two kinds. In kind (O-a) some coordinate $w$ of $K'$ has an algebraically maximal first level $h(K_0(w))$, and then strong necessary conditions hold. In kind (O-b) no coordinate has this property, and Section 9.121 gives nothing. Section 9.129 showed that the known bases with $\tau = 2$ are not of kind (O-b), with three exceptions: the data of Theorem 9.53.18, the base of Theorem 9.61.13, and data over one-class bases where (H2-bc) fails. This section treats these three cases.

The data of Theorems 9.53.18 and 9.61.13 have one shape. The second entry is $z = b + w'$, where $b$ is an Artin-Schreier center over $B = K_0(Y)$ and $w'$ is a transcendental tail. The natural coordinates are $Y$ and $z$. We give a third coordinate $v$, built from the center by the map $X \mapsto \mu\varphi(X/\mu)$, and show that its first level is the first level of the tail alone. So the question whether these bases are of kind (O-b) becomes a question on one series. A one-class series is never algebraically maximal, and a two-class series often is. For one-class series we then go one level deeper, by an iterated base change through $u^{G/p^j}$.

We prove these things.

- The Artin-Schreier coordinate (Theorem 9.132.1). Let $z = b + w'$ with $\mu\varphi(b/\mu) \in K'$ and $\nu(w') > \nu(\mu)$. Then $v = w' - \mu^{1-p}w'^p$ is a coordinate of $K'$, $h(K_0(v)) = h(K_0(w'))$, and $v$ has the distance and the type of $w'$.
- The data of Theorem 9.53.18 (Corollary 9.132.3) and of Theorem 9.61.13 (Corollary 9.132.5). If the tail has an algebraically maximal first level, then $v$ is a coordinate with an algebraically maximal first level. For an E1 tail this holds, and for the literal tails of E2 and E8 it fails.
- A one-class series is never algebraically maximal (Proposition 9.132.6). This is the argument of Proposition 9.33.30 for an arbitrary series, with the class $0$ allowed.
- The $p$-adic depth (Theorem 9.132.7 and Corollary 9.132.8). The base change by $u^{G/p^j}$ decides the one-class fields $E_j$ level by level. An example has $E_1$ not algebraically maximal and $E_2$ algebraically maximal (Example 9.132.9). In one case no base change through the limit decides the field (Proposition 9.132.10).
- Purely inseparable centers give only Frobenius coordinates, and these are never algebraically maximal (Proposition 9.132.11).
- The data of an explicit base with $\tau = 2$ in cell 3 where the center and the tail both have one class (Proposition 9.132.12). It is a candidate for kind (O-b). Section 9.136 shows that for generic coefficients it is of kind (O-a) (Theorem 9.136.1).
- Steps over the new bases (Propositions 9.132.15 and 9.132.16), the centers of case (i) (Proposition 9.132.17), and the family of Sections 9.106 and 9.115 (Remark 9.132.19).

Question 9.8.26, leaf R-CP1 and $\mathrm{Res}(p, 4)$ are not proved here. They stay open.

### Setting

For Parts A to D we use the Setting of Section 9.129, which is that of Section 9.53. So $p$ is a prime, $k$ is an algebraically closed field of characteristic $p$, and $\Gamma \subseteq \mathbb{R}$ is free of rank $r \ge 2$ with a basis of positive elements. We put $K_0 = k(u^\gamma : \gamma \in \Gamma)$, $H = k((u^\Gamma))$ and $\mathbb{M} = k((u^{\mathbb{Q}\Gamma}))$, with the valuation $\nu$ given by the least exponent. A *monomial* of $K_0$ is an element $cu^\gamma$ with $c \in k^\times$ and $\gamma \in \Gamma$. Henselizations $h(L)$ and algebraic closures $L^{ac}$ are taken in $\mathbb{M}$. For a subfield $L$ of $\mathbb{M}$ that lies in a henselian subfield $N$ of $\mathbb{M}$, we have $h(L) \subseteq N$. We write $\operatorname{dist}(t, L) = \sup\nu(t - L)$ and $\varphi(X) = X^p - X$. A henselian field is *algebraically maximal* if it has no proper immediate algebraic extension.

Types. Lemma 9.6.1 applies in $\mathbb{M}$. Let $t \in \mathbb{M}$ be transcendental over a subfield $L$, with $\Lambda = \operatorname{dist}(t, L)$ finite. Then $t$ has transcendental type over $L$ if and only if $\nu(t - a) < \Lambda$ for every $a \in L^{ac}$. By Theorem 9.37.2, part 3, a series $\sum_nb_nu^{e_n}$ with $b_n \in k^\times$ and $e_n \in \Gamma$ increasing strictly to a real number $D$ is transcendental over $K_0$, of transcendental type over $K_0$, and has $\operatorname{dist}(\cdot, K_0) = D$, not attained. A pair $(s_1, s_2)$ is *good* if $s_2$ is transcendental over $K_0(s_1)$ and dense or of transcendental type over $K_0(s_1)$ (Section 9.1).

The ball lemma. Lemma 9.126.1 holds for every $p$ and every $\Gamma$ of this Setting (Setting of Section 9.129). Let $\omega_0 \in \mathbb{M}$ be transcendental over $K_0$ and of transcendental type over $K_0$, with $D = \operatorname{dist}(\omega_0, K_0)$ finite, and let $\nu(\omega - \omega_0) \ge D$. Then $\omega \mapsto \omega_0$ gives a valued isomorphism $h(K_0(\omega)) \to h(K_0(\omega_0))$ over $K_0$, and one of the two fields is algebraically maximal if and only if the other one is.

Series of Section 9.33. A sequence $(\delta_n)$ in $\Gamma$ that decreases strictly to $0$ gives the series $\sum_nc_nu^{-\delta_n}$ with $c_n \in k^\times$. Its recurring classes are the classes of $\Gamma/p\Gamma$ that contain $\delta_n$ for infinitely many $n$. The hypotheses (H0), (H1'), (H2) and (SEP) are those of Section 9.33. In short: (H0) says that the class $0$ does not recur, (H1') says that no sum of $N$ recurring classes is $0$ for $1 \le N \le p - 1$, (H2) says that at least two classes recur, and (SEP) is a condition on the additive relations of the real sequence. For $p = 2$, (H1') is (H0). We use Theorem 9.33.36 ($p = 2$: (H0), (H2) and (SEP) give an algebraically maximal first level) and Corollary 9.41.5, part 3 (every $p$: (H1'), (H2) and (SEP) give the same). These two results have had no outside reading, and every statement below that uses them says so.

The one-class setting (S1) and the descent lemma. In (S1) all $\delta_n$ lie in one nonzero class of $\Gamma/p\Gamma$, with representative $g \notin p\Gamma$. Then $Z = \sum_nc_n^{1/p}u^{(g - \delta_n)/p}$ satisfies $Z^p = u^gY$, and $E = h(B)(Z) = h(K_0(Z))$ with $B = K_0(Y)$ (Section 9.129). Lemma 9.129.1 says this. Let $N$ be henselian, and let $N'/N$ be finite with $[N' : N] = e(N'/N)$. If $N'$ is algebraically maximal, so is $N$.

From Part E on, $p = 2$ and $\Gamma = \Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$, with $u_1 = u$ and $K_0 = k(u_1, u^{\sqrt2})$. This is the Setting of Section 9.121. Steps, presentations, coordinates and the kinds (O-a) and (O-b) are those of Definition 9.121.1 and Theorem 9.121.25. They are defined only in this Setting. So every statement about kind (O-a) or kind (O-b) below needs $p = 2$ and $\Gamma = \Gamma_0$, also in Parts B and C.

### Part A. The Artin-Schreier coordinate

Let $z = b + w'$, where $b$ is algebraic over $K_0(Y)$ in an Artin-Schreier way and $w'$ is a tail of large value. The map $X \mapsto \mu\varphi(X/\mu)$ is additive. It sends $b$ to an element $c$ of the base field, and $z$ to $c$ plus the image of the tail. So the difference of $c$ and the image of $z$ depends only on the tail. This difference is the new coordinate.

**Theorem 9.132.1 (the Artin-Schreier coordinate).** Let $Y, z \in \mathbb{M}$, and let $K' = K_0(Y, z)$ have transcendence degree $2$ over $K_0$. Let $z = b + w'$ with $b, w' \in \mathbb{M}$. Let $\mu \in K_0^\times$, and assume that $c = \mu\varphi(b/\mu)$ lies in $K'$, that $Y \in K_0(z, c)$, and that $\nu(w') > \nu(\mu)$. Put
$$v = c - \mu\varphi(z/\mu).$$

1. $v = w' - \mu^{1-p}w'^p = -\mu\varphi(w'/\mu)$.
2. $K' = K_0(v, z)$, and $v$ is transcendental over $K_0$.
3. $h(K_0(v)) = h(K_0(w'))$. In particular $w'$ lies in $h(K_0(v)) \subseteq K'^h$, and $h(K_0(v))$ is algebraically maximal if and only if $h(K_0(w'))$ is.
4. Let $w'$ have transcendental type over $K_0$, with $\Lambda = \operatorname{dist}(w', K_0)$ finite. Then $\operatorname{dist}(v, K_0) = \Lambda$, it is not attained, $\nu(v - a) < \Lambda$ for every $a \in K_0^{ac}$, and $v$ has transcendental type over $K_0$.
5. Assume (b1) $\Lambda_b = \operatorname{dist}(b, K_0)$ is finite, (b2) $\nu(b - a) < \Lambda_b$ for every $a \in K_0(w')^{ac}$, and (b3) $\nu(w') > \Lambda_b$. Then $z$ is transcendental over $K_0(v)$, $\operatorname{dist}(z, K_0(v)) = \Lambda_b$, and $z$ has transcendental type over $K_0(v)$. So $(v, z)$ is a good pair that generates $K'$.

Status: a result of this project from the q9826i research notes, checked by the referee report on them, with its repair R2: parts 2 and 5 are the case $d = 1$ of Theorem 9.126.7 (Remark 9.132.2), and parts 3 and 4 are new. The identities of parts 1 and 3 were checked by exact computation over $\mathbb{F}_p$ for $p = 2, 3, 5$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The map $\varphi$ is additive, so $\mu\varphi(z/\mu) = \mu\varphi(b/\mu) + \mu\varphi(w'/\mu) = c + \mu\varphi(w'/\mu)$. Hence $v = -\mu\varphi(w'/\mu) = -\mu^{1-p}w'^p + w'$.

(2) The elements $c$ and $z$ lie in $K'$, and $\mu \in K_0$, so $v \in K'$. Conversely $c = v + \mu\varphi(z/\mu)$ lies in $K_0(v, z)$, so $Y \in K_0(z, c) \subseteq K_0(v, z)$. Hence $K' = K_0(v, z)$. If $v$ were algebraic over $K_0$, then $K'$ would be algebraic over $K_0(z)$, and its transcendence degree would be at most $1$. So $v$ is transcendental over $K_0$.

(3) By part 1, $v \in K_0(w')$, so $N = h(K_0(v))$ lies in $h(K_0(w'))$. Put
$$P(X) = \mu^{1-p}X^p - X + v \in N[X].$$
By part 1, $P(w') = 0$. For $i \in \mathbb{F}_p$ we have $(w' + i\mu)^p = w'^p + i\mu^p$, so $P(w' + i\mu) = P(w') + i\mu - i\mu = 0$. So the roots of $P$ are the $p$ distinct elements $w' + i\mu$. The derivative of $P$ is $-1$, so $P$ is separable, and the conjugates of $w'$ over $N$ are among these roots. For $i \ne 0$ we have $\nu(w' - (w' + i\mu)) = \nu(\mu)$. The element $v \in N$ satisfies
$$\nu(w' - v) = \nu(\mu^{1-p}w'^p) = p\nu(w') - (p - 1)\nu(\mu) = \nu(w') + (p - 1)(\nu(w') - \nu(\mu)) > \nu(w') > \nu(\mu).$$
So $v$ is closer to $w'$ than every other conjugate of $w'$. The field $N$ is henselian, and Krasner's lemma (Theorem 4.2.9) gives $w' \in N(v) = N$. So $h(K_0(w')) \subseteq N$, and the two fields are equal. Since $v \in K'$, the field $N$ lies in $h(K') = K'^h$.

(4) Put $P_0(x) = x - \mu^{1-p}x^p = -\mu\varphi(x/\mu)$. It is additive, and $v = P_0(w')$. We use three facts.

- ($\alpha$) If $\nu(x) > \nu(\mu)$, then $\nu(\mu^{1-p}x^p) > \nu(x)$, so $\nu(P_0(x)) = \nu(x)$.
- ($\beta$) If $\nu(x) < \nu(\mu)$, then $\nu(\mu^{1-p}x^p) < \nu(x)$, so $\nu(P_0(x)) = p\nu(x) - (p - 1)\nu(\mu) < \nu(x)$.
- ($\gamma$) If $\nu(x) = \nu(\mu)$ and the residue $\xi$ of $x/\mu$ is not in $\mathbb{F}_p$, then $\varphi(x/\mu)$ has the residue $\xi^p - \xi \ne 0$, so $\nu(P_0(x)) = \nu(\mu)$.

Since $0 \in K_0$ and the distance $\Lambda$ is not attained (Lemma 9.6.1), $\nu(w') < \Lambda$. So $\Lambda > \nu(w') > \nu(\mu)$.

Lower bound. Let $s \in K_0$ with $\nu(w' - s) > \nu(\mu)$. Such $s$ exist with $\nu(w' - s)$ as close to $\Lambda$ as we like. Then $P_0(s) \in K_0$, and by ($\alpha$), $\nu(v - P_0(s)) = \nu(P_0(w' - s)) = \nu(w' - s)$. So $\operatorname{dist}(v, K_0) \ge \Lambda$.

Upper bound. Let $a \in K_0^{ac}$. The polynomial $P_0(X) - a$ has the $p$ roots $a' + i\mu$ in $K_0^{ac}$, where $a'$ is one of them. Among these roots choose $a'$ with $\nu(w' - a')$ largest, and put $x = w' - a'$. Then $P_0(x) = v - a$.

- If $\nu(x) > \nu(\mu)$, then $\nu(v - a) = \nu(x) = \nu(w' - a') < \Lambda$ by ($\alpha$) and Lemma 9.6.1, part 1, since $a' \in K_0^{ac}$.
- If $\nu(x) < \nu(\mu)$, then $\nu(v - a) < \nu(x) < \nu(\mu) < \Lambda$ by ($\beta$).
- If $\nu(x) = \nu(\mu)$, then the residue of $x/\mu$ is not in $\mathbb{F}_p$. Otherwise it is some $i$, and $x - i\mu = w' - (a' + i\mu)$ has a larger value than $x$, against the choice of $a'$. So $\nu(v - a) = \nu(\mu) < \Lambda$ by ($\gamma$).

So $\nu(v - a) < \Lambda$ for every $a \in K_0^{ac}$. In particular $\operatorname{dist}(v, K_0) = \Lambda$ is not attained, and Lemma 9.6.1, part 2, gives the transcendental type.

(5) The element $w'$ is a root of $P$, so it is algebraic over $K_0(v)$, and $v \in K_0(w')$. So $K_0(v)^{ac} = K_0(w')^{ac}$. Let $a \in K_0(v)^{ac}$. Then $a - w' \in K_0(w')^{ac}$ and $z - a = b - (a - w')$, so (b2) gives $\nu(z - a) < \Lambda_b$. In particular $z \notin K_0(v)^{ac}$. For $s \in K_0$ we have $\nu(z - s) \ge \min(\nu(b - s), \nu(w'))$. By (b1) and (b3), the supremum of these values over $s \in K_0$ is at least $\Lambda_b$. So $\operatorname{dist}(z, K_0(v)) = \Lambda_b$, every value on $K_0(v)^{ac}$ lies below it, and Lemma 9.6.1, part 2, gives the transcendental type. By part 2, $(v, z)$ generates $K'$. $\square$

For $p = 2$ and $\mu = 1$, part 3 is the Hensel argument in the proof of Example 9.121.34, part 3. In the Setting of Section 9.121, when $K'$ is a field of data of T5-R with $\tau(K') = 2$, part 2 says that $v$ is a coordinate of $K'$ (Definition 9.121.1, part 2).

**Remark 9.132.2 (the exchange theorem and Example 9.121.31).**

1. Let $K'$ be a field of data of T5-R, and let $c = g(Y)$ with $g \in K_0(X)$ of degree $1$. Then parts 2 and 5 of Theorem 9.132.1 are parts 2 and 1 of Theorem 9.126.7 with $c_0 = Y$, $y = z$, $a = b$, $Q(X) = \mu^{1-p}X^p - X = \mu\varphi(X/\mu)$ and $d = 1$. Its element $w$ is $w'$, and its element $\xi = Q(w')$ is $-v$. The conditions (b1) and (b2) together are (Ex), and (b3) gives (A*) by Remark 9.126.8, part 2. Parts 1 and 2 of Theorem 9.126.7 use only the additivity of $Q$, Lemma 9.6.1 and the transcendence degree, so they hold for every $p$. Theorem 9.132.1, part 5, is a little more general: it needs only $c \in K'$ and $Y \in K_0(z, c)$.
2. Example 9.121.31 is the case $\mu = 1$, $b = A$ and $c = \varphi(A) = Y$, as Remark 9.126.8, part 1, records. Example 9.121.31 writes $v$ for $A + \varrho$. Its coordinate $\varphi(\varrho)$ is $-v$ in the notation of Theorem 9.132.1, which is $v$ again since $p = 2$. Theorem 9.132.1 allows every monomial $\mu$ with $\nu(w') > \nu(\mu)$. This covers the data $z_m = \mu A + m\varrho$ of Theorem 9.61.13, where $\nu(\mu) > e_1 > 0$.

Status: a remark of this project from the q9826i research notes, checked by the referee report on them, in the form of its repair R2.

This statement is not in Lean.

### Part B. The data of Theorem 9.53.18

We take the data of Theorem 9.53.18. So we are in a one-class setting with $Z^p = a_0Y + a_1$ as in (44.1), where $a_0 \in K_0^\times$ and $a_1 \in K_0$, and with $D = \operatorname{dist}(Z, L)$, $L = h(B)$. The coefficients satisfy (Gen) (Definition 9.53.16): the $c_n$ and the $\alpha_n$ together are algebraically independent over $\mathbb{F}_p$. The element $t$ is a monomial of $K_0$ with (44.2) for $\eta = Z$, $\theta = tZ + \theta_1$ with $\varphi(\theta_1) = tZ$, and $w = \nu(t) + \nu(Z) < 0$. The element $\mu$ is a monomial of $K_0$ with $\nu(\mu) > -w$, and $\Lambda_\theta = \nu(\mu) + \nu(t) + D$. The tail is $w' = \sum_n\alpha_nu^{l_n}$ with $l_n \in \Gamma$ increasing strictly to $\Lambda_w < \infty$ and $l_1 > \nu(\mu)$. Finally $z = \mu\theta + w'$ and $K' = F^\sharp = K_0(Y, z)$. Here $w$ is a value and $w'$ is the tail, as in Theorem 9.53.18.

**Corollary 9.132.3 (a coordinate for the data of Theorem 9.53.18).** Put $v = w' - \mu^{1-p}w'^p$.

1. $K' = K_0(v, z)$, and $h(K_0(v)) = h(K_0(w'))$.
2. $\operatorname{dist}(v, K_0) = \Lambda_w$, it is not attained, and $v$ has transcendental type over $K_0$.
3. $(v, z)$ is a good pair that generates $K'$, with $\operatorname{dist}(z, K_0(v)) = \Lambda_\theta$.
4. Let $p = 2$ and $\Gamma = \Gamma_0$. If $h(K_0(w'))$ is algebraically maximal, then $(v, z)$ is a presentation of $K'$ with an algebraically maximal first entry. So every step over $K'$ that lies in (O2) is of kind (O-a), and the conclusions of Theorem 9.121.25 for case (O-a) hold for the presentation $(v, z)$.
5. Let $\Lambda_w \in \mathbb{Q}\Gamma$, and put $\delta'_n = \Lambda_w - l_n$. Assume that $(\delta'_n)$ satisfies (H1'), (H2) and (SEP) over $\Gamma + \mathbb{Z}\Lambda_w$, or, for $p = 2$, (H0), (H2) and (SEP). Then $h(K_0(w'))$ is algebraically maximal. This rests on Theorem 9.33.36 and Corollary 9.41.5, part 3.
6. Take E2 under (Gen), so that the $c_n$ and the $\alpha_n$ are generic, with $t = u^{-1}$ and $\mu = u$, and change the tail to $l_n = 2 - \lambda^n$ with $\lambda = \sqrt2 - 1$. Then the hypotheses of Theorem 9.53.18 hold, and $v = w' + u^{-1}w'^2$ is a coordinate of this base with $\tau = 2$ in cell 3, with an algebraically maximal first level. This is conditional on Theorem 9.33.36.
7. For the literal tail $l_n = 2 - \beta^n$ of E2, with $\beta = 3 - 2\sqrt2$, every $l_n$ lies in the class $(1, 0)$ modulo $2\Gamma$. For the literal tail $l_n = 2 - (577 - 408\sqrt2)^n$ of E8, every $l_n$ lies in the class $(1, 0)$ modulo $3\Gamma$. In both cases $h(K_0(w')) = h(K_0(v))$ is not algebraically maximal.

Status: a result of this project from the q9826i research notes, checked by the referee report on them, with its repairs R3 (part 4 in the Setting of Section 9.121 only), R4 (part 5 gives sufficient conditions only, and part 6 needs (Gen) for the $c_n$ and the $\alpha_n$ together) and its remark on the literal tail of E8. The classes were checked by exact computation. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Take $b = \mu\theta$. Then $\varphi(\theta) = \varphi(tZ) + \varphi(\theta_1) = t^pZ^p - tZ + tZ = t^pZ^p$, so
$$c = \mu\varphi(\theta) = \mu t^p(a_0Y + a_1) \in B \subseteq K'.$$
Also $Y = (c/(\mu t^p) - a_1)/a_0 \in K_0(c)$, and $\nu(w') = l_1 > \nu(\mu)$. The field $K'$ has transcendence degree $2$, since $Y$ and $z$ are algebraically independent (Theorem 9.53.18, part 1). Theorem 9.132.1, parts 1 to 3, gives the claim.

(2) Step (i) of the proof of Theorem 9.53.18 gives $\nu(w' - a) < \Lambda_w$ for every $a \in B^{ac} \supseteq K_0^{ac}$, and $\operatorname{dist}(w', K_0) = \Lambda_w$. So $w'$ has transcendental type over $K_0$ (Lemma 9.6.1, part 2). Theorem 9.37.2, part 3, gives the same without (Gen). Theorem 9.132.1, part 4, applies.

(3) We check (b1) to (b3) of Theorem 9.132.1, part 5, for $b = \mu\theta$. (b1) is Theorem 9.53.19, part 2: $\operatorname{dist}(\mu\theta, K_0) = \Lambda_\theta$. (b2) is condition (b) as the proof of Theorem 9.53.19, part 3, establishes it: $\nu(\mu\theta - a) < \Lambda_\theta$ for every $a \in K_0(w')^{ac}$. For (b3), Theorem 9.44.2, part 1, gives $\nu(t) + D \le w/p < 0$, so $\Lambda_\theta < \nu(\mu) < l_1 = \nu(w')$.

(4) By Theorem 9.53.18, part 4, $\tau(K') = 2$, and by Corollary 9.61.12, part 3, $K'$ lies in cell 3. The pair $(Y, z)$ is a generalized Hahn datum (Theorem 9.53.18, part 1), so $K'$ is a field of data of T5-R (Theorem 9.37.5, part 4). By part 1, $(v, z)$ is a presentation of $K'$, and its first level $h(K_0(v)) = h(K_0(w'))$ is algebraically maximal. So case (O-b) of Theorem 9.121.25 is excluded for every step in (O2), and case (O-a) holds with this presentation.

(5) The series $w'$ has coefficients in $k^\times$ and exponents in $\Gamma$ that increase strictly to $\Lambda_w \in \mathbb{Q}\Gamma$. Theorem 9.129.8, part 1, with $\omega_0 = w'$ and $D = \Lambda_w$, gives the claim. For $\Lambda_w \in \Gamma$ this is Theorem 9.33.36 or Corollary 9.41.5, part 3, applied to $u^{-\Lambda_w}w' = \sum_n\alpha_nu^{-\delta'_n}$, since multiplication by a monomial of $K_0$ does not change $h(K_0(\cdot))$.

(6) Theorem 9.53.18 allows any $l_n \in \Gamma$ that increase strictly to a finite limit with $l_1 > \nu(\mu)$. Here $\lambda^n \in \mathbb{Z}[\sqrt2] = \Gamma$ decreases strictly to $0$, so the $l_n$ increase strictly to $\Lambda_w = 2$, and $l_1 = 3 - \sqrt2 > 1 = \nu(\mu)$. Also $-w = 2 - \sqrt2 < 1$ (Example 9.53.9, part 3). The rest of the data are those of the E2 instance after Theorem 9.53.18. The numbers $\delta'_n = \lambda^n$ form the sequence E1 of Example 9.33.38. Since $\lambda^2 = 3 - 2\sqrt2 = 1 + 2(1 - \sqrt2) \equiv 1$ modulo $2\Gamma$, and $2\Gamma$ is an ideal of the ring $\Gamma$, the classes of $\lambda^n$ alternate between $(1, 1)$ and $(1, 0)$, and the class $0$ never occurs. So (H0) and (H2) hold, and (SEP) holds by Lemma 9.33.5. Part 5 with $\Lambda_w = 2 \in \Gamma$ gives that $h(K_0(w'))$ is algebraically maximal. For $p = 2$, $v = w' - u^{-1}w'^2 = w' + u^{-1}w'^2$. Parts 1 and 4 and Corollary 9.61.12, part 3, give the rest.

(7) Since $\beta = 1 + 2(1 - \sqrt2) \equiv 1$ modulo $2\Gamma$, every $\beta^n \equiv 1$, and $2 - \beta^n \equiv -1 \equiv 1$ modulo $2\Gamma$. For E8, $577 \equiv 1$ and $408 \equiv 0$ modulo $3$, so $577 - 408\sqrt2 \equiv 1$ modulo $3\Gamma$, and $2 - (577 - 408\sqrt2)^n \equiv 1$ modulo $3\Gamma$. In both cases $w' \in H$ is transcendental over $K_0$ (Theorem 9.37.2, part 3), and its exponents lie in one class. Proposition 9.132.6 below, with $\Delta = \Gamma$, gives that $h(K_0(w'))$ is not algebraically maximal. Part 1 gives the same for $h(K_0(v))$. $\square$

**Remark 9.132.4 (the values in part 6).** In the instance of Corollary 9.132.3, part 6, the exponents of $Z$ increase to $D = \frac12$, $\nu(Z) = f_1 = \sqrt2 - 1$ and $w = \sqrt2 - 2$. So $\Lambda_\theta = 1 - 1 + \frac12 = \frac12$, and
$$\Lambda_\theta = \tfrac12 < \nu(\mu) = 1 < l_1 = 3 - \sqrt2, \qquad \nu(v - w') = \nu(u^{-1}w'^2) = 2l_1 - 1 = 5 - 2\sqrt2 > l_1.$$
So the new coordinate $v$ is close to the tail and far from the center.

Status: a remark of this project from the q9826i research notes, checked by the referee report on them. The values were checked by exact computation.

This statement is not in Lean.

### Part C. The data of Theorem 9.61.13

We take the data of Theorem 9.61.13, part 3. So $e_1 > e_2 > \cdots$ are positive elements of $\Gamma$ with $e_k > pe_{k+1}$, $c_k \in k^\times$, $A = \sum_kc_ku^{-e_k}$ and $Y = \varphi(A)$. The element $\mu$ is a monomial of $K_0$ with $\nu(\mu) > e_1$. The tail is $\varrho = \sum_nr_nu^{l_n}$ with $r_n \in k^\times$ and $l_n \in \Gamma$ increasing strictly to $L_\varrho < \infty$, with $l_1 > \nu(\mu)$. Theorem 9.61.13 calls this series $w$ and its limit $L_w$. We write $L_\varrho$, since $L$ is the field $h(B)$ in Part B. We assume (W), and $A \notin \operatorname{cl}(\varrho)$. For a monomial $m$ of $K_0$ with $\nu(m) \ge 0$ we put $z_m = \mu A + m\varrho$ and $K'_m = K_0(Y, z_m)$. By Theorem 9.61.13, part 3 (ii), $\tau(K'_m) = 2$, so $K'_m$ has transcendence degree $2$.

**Corollary 9.132.5 (a coordinate for the data of Theorem 9.61.13).** Put $v_m = m\varrho - \mu^{1-p}m^p\varrho^p$.

1. $K'_m = K_0(v_m, z_m)$, and $h(K_0(v_m)) = h(K_0(\varrho))$.
2. $\operatorname{dist}(v_m, K_0) = \nu(m) + L_\varrho$, it is not attained, and $v_m$ has transcendental type over $K_0$.
3. Under the hypotheses of Theorem 9.61.13, part 4, $(v_m, z_m)$ is a good pair that generates $K'_m$, with $\operatorname{dist}(z_m, K_0(v_m)) = \nu(\mu)$.
4. If $h(K_0(\varrho))$ is algebraically maximal, then so is $h(K_0(v_m))$. Assume also the hypotheses of Theorem 9.61.13, part 4, or $\nu(m) + L_\varrho > \nu(\mu) + \rho_A$ in part 3 (ii) of that theorem. Then $K'_m$ is a field of data of T5-R with $\tau = 2$ in cell 3. If in addition $p = 2$ and $\Gamma = \Gamma_0$, then every step over $K'_m$ that lies in (O2) is of kind (O-a), with the presentation $(v_m, z_m)$.
5. The coordinate $z_m$ has $h(K_0(z_m))$ valued-isomorphic over $K_0$ to $h(K_0(A))$. So $h(K_0(z_m))$ is algebraically maximal if $(e_k)$ satisfies (H0), (H2) and (SEP) for $p = 2$, or (H1'), (H2) and (SEP) for any $p$.
6. Take $p = 2$, $\Gamma = \Gamma_0$, $e_k = \lambda^k$ with $\lambda = \sqrt2 - 1$, $\mu = u_1$, $l_n = 2 - \lambda^n$, and generic coefficients as in Theorem 9.61.13, part 4. Then $z_1$ and $v_1$ are both coordinates of $K'_1$ with algebraically maximal first levels. This is conditional on Theorem 9.33.36.

Status: a result of this project from the q9826i research notes, checked by the referee report on them, with its repairs R5 (part 2 applies Theorem 9.37.2, part 3, to $\varrho$ directly, and part 4 states the hypotheses for $\tau = 2$ and cell 3) and R3 (the reading of part 4 with kind (O-a) needs the Setting of Section 9.121). Part 5 and part 6 rest on Theorem 9.33.36 or Corollary 9.41.5, part 3. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Take $b = \mu A$ and $w' = m\varrho$ in Theorem 9.132.1. Then $c = \mu\varphi(A) = \mu Y \in K_0(Y)$, and $Y = c/\mu$. Also $\nu(m\varrho) = \nu(m) + l_1 > \nu(\mu)$. Theorem 9.132.1, parts 1 to 3, gives $K'_m = K_0(v_m, z_m)$ and $h(K_0(v_m)) = h(K_0(m\varrho)) = h(K_0(\varrho))$, since $m \in K_0^\times$.

(2) Theorem 9.37.2, part 3, applies to $\varrho$ directly, since its exponents lie in $\Gamma$ and increase strictly to $L_\varrho$. So $\varrho$ has transcendental type over $K_0$, with $\operatorname{dist}(\varrho, K_0) = L_\varrho$, not attained. Multiplication by $m$ maps $K_0$ and $K_0^{ac}$ onto themselves and adds $\nu(m)$ to every value. So $m\varrho$ has transcendental type, with $\operatorname{dist}(m\varrho, K_0) = \nu(m) + L_\varrho$. Theorem 9.132.1, part 4, applies.

(3) We check (b1) to (b3) for $b = \mu A$, with $\Lambda_b = \nu(\mu)$. (b1): by Theorem 9.61.13, part 1, $\nu(A - s) < 0$ for $s \in K_0$, and the partial sums $A_M = \sum_{k \le M}c_ku^{-e_k} \in K_0$ give $\nu(\mu A - \mu A_M) = \nu(\mu) - e_{M+1}$, which increases to $\nu(\mu)$. So $\operatorname{dist}(\mu A, K_0) = \nu(\mu)$. (b2): the proof of Theorem 9.61.13, part 4, gives $\nu(A - a) < 0$ for every $a \in K_0(\varrho)^{ac}$ (Remark 9.126.8, part 1). Since $K_0(m\varrho)^{ac} = K_0(\varrho)^{ac}$, we get $\nu(\mu A - a) = \nu(\mu) + \nu(A - a/\mu) < \nu(\mu)$ for $a \in K_0(m\varrho)^{ac}$. (b3): $\nu(m\varrho) > \nu(\mu)$. Theorem 9.132.1, part 5, gives the claim.

(4) The first claim is part 1. Under the stated hypotheses, Theorem 9.61.13, part 4 or part 3 (ii), gives $\tau(K'_m) = 2$ and puts $K'_m$ in cell 3. The pair $(Y, z_m)$ is a generalized Hahn datum (Theorem 9.61.13, part 3), so $K'_m$ is a field of data of T5-R (Theorem 9.37.5, part 4). For $p = 2$ and $\Gamma = \Gamma_0$, Theorem 9.121.25 applies, and $(v_m, z_m)$ is a presentation with an algebraically maximal first entry.

(5) By Theorem 9.61.13, part 1, $A$ has transcendental type over $K_0$ with distance $0$, so $\mu A$ has transcendental type with distance $\nu(\mu)$. Since $\nu(z_m - \mu A) = \nu(m\varrho) > \nu(\mu)$, the ball lemma gives a valued isomorphism $h(K_0(z_m)) \to h(K_0(\mu A)) = h(K_0(A))$ over $K_0$. The series $A = \sum_kc_ku^{-e_k}$ is a series of Section 9.33 with $\delta_k = e_k$. So Theorem 9.33.36 or Corollary 9.41.5, part 3, gives the last claim.

(6) We have $2\lambda = 2\sqrt2 - 2 < 1$, so $e_k = \lambda^k > 2\lambda^{k+1} = 2e_{k+1}$. Also $e_1 = \sqrt2 - 1 < 1 = \nu(\mu) < 3 - \sqrt2 = l_1$. Both $(e_k) = (\lambda^k)$ and $(2 - l_n) = (\lambda^n)$ are the sequence E1, which satisfies (H0), (H2) and (SEP) (Example 9.33.38). By part 5, $h(K_0(z_1))$ is algebraically maximal. By Corollary 9.132.3, part 5, applied to $\varrho$ with the limit $2 \in \Gamma$, $h(K_0(\varrho))$ is algebraically maximal, and part 1 gives the same for $h(K_0(v_1))$. Theorem 9.61.13, part 4, with $m = 1$ gives $\tau = 2$ and cell 3. $\square$

So for both families an algebraically maximal coordinate exists as soon as the tail, or the center of Theorem 9.61.13, passes a criterion of Section 9.33. The remaining question is what happens when they do not.

### Part D. One-class pieces and the p-adic depth

A series whose exponents lie, from some point on, in one class modulo $p$ times the value group is a $p$-th power up to a monomial and a finite sum. This always gives a proper immediate extension of its first level. When the exponents fall into one class modulo $p\Gamma$ but split modulo $p^2\Gamma$, one can go one level deeper. We measure how deep the single class goes.

**Proposition 9.132.6 (one class gives a defect).** Let $\Delta$ be a free subgroup of $\mathbb{Q}\Gamma$ with a basis of positive elements. Put $K_\Delta = k(u^\delta : \delta \in \Delta)$ and $H_\Delta = k((u^\Delta)) \subseteq \mathbb{M}$. Let $x \in H_\Delta$ be transcendental over $K_\Delta$, and assume that all but finitely many exponents of $x$ lie in one class $c + p\Delta$, with $c \in \Delta$. Let $x_1$ be $x$ without the finitely many other terms. Then $W = (u^{-c}x_1)^{1/p}$ lies in $H_\Delta$, and $N(W)/N$ is a proper immediate purely inseparable extension of degree $p$, where $N = h(K_\Delta(x))$. So $N$ is not algebraically maximal. No limit of the exponents is assumed, and the class $c \in p\Delta$ is allowed.

Status: a result of this project from the q9826i research notes, checked by the referee report on them, which found it correct as stated. It is the argument of Proposition 9.33.30 for an arbitrary series. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The difference $x - x_1$ is a finite sum of monomials of $K_\Delta$, so $N = h(K_\Delta(x_1))$. Write $x_1 = \sum_ea_eu^e$. Every exponent $e$ lies in $c + p\Delta$, so $(e - c)/p \in \Delta$. These numbers form a well-ordered set, and $k$ is perfect. So $W = \sum_ea_e^{1/p}u^{(e - c)/p}$ lies in $H_\Delta$, and $W^p = u^{-c}x_1 \in K_\Delta(x_1)$. The element $u^{-c}x_1$ is transcendental over $K_\Delta$, so it is not a $p$-th power in $K_\Delta(x_1)$, and $W$ is purely inseparable of degree $p$ over $K_\Delta(x_1)$. The field $N$ is separable algebraic over $K_\Delta(x_1)$. If $W$ were in $N$, it would be both separable and purely inseparable over $K_\Delta(x_1)$, so it would lie in $K_\Delta(x_1)$, which is false. So $[N(W) : N] = p$. The field $H_\Delta$ is henselian [Kap42] and contains $K_\Delta(x_1)$, so it contains $N$ and $N(W)$. Both fields contain $K_\Delta$ and lie in $H_\Delta$, so both have the value group $\Delta$ and the residue field $k$. So $N(W)/N$ is immediate. $\square$

Now take a sequence $(\delta_n)$ in $\Gamma$ that decreases strictly to $0$, coefficients $c_n \in k^\times$, $Y = \sum_nc_nu^{-\delta_n}$ and $B = K_0(Y)$. By Theorem 9.37.2, part 3, $Y$ is transcendental over $K_0$. Let $j \ge 1$, and assume that, after we drop finitely many terms, all $\delta_n$ lie in one class $G + p^j\Gamma$ with $G \notin p\Gamma$. Dropping terms changes $Y$ by an element of $K_0$ and changes no field below. For $j = 1$ this is (S1). Put
$$Z_j = \sum_nc_n^{1/p^j}u^{(G - \delta_n)/p^j}, \qquad Z_j^{p^j} = u^GY, \qquad E_j = h(K_0(Z_j)).$$
The exponents of $Z_j$ lie in $\Gamma$ and increase strictly to $G/p^j$. Another representative $G + p^j\gamma$ multiplies $Z_j$ by $u^\gamma$, so $E_j$ does not depend on the choice of $G$. For $j = 1$, $E_1 = E$. The element $Z_j$ is transcendental over $K_0$, since $Z_j^{p^j} = u^GY$ is.

**Theorem 9.132.7 (the iterated base change).** In this situation:

1. Assume that at least two classes of $\Gamma/(p^{j+1}\Gamma + \mathbb{Z}pG)$ contain $\delta_n$ for infinitely many $n$, and that $(\delta_n)$ satisfies (SEP). Then $E_j$ is algebraically maximal, for all coefficients $c_n \in k^\times$.
2. If all but finitely many $\delta_n$ lie in one class modulo $p^{j+1}\Gamma$, then $E_j$ is not algebraically maximal.

For $j = 1$, part 1 is Theorem 9.129.3.

Status: a result of this project from the q9826i research notes, checked by the referee report on them, with its repair R6 (the transcendence of $Y$ comes from Theorem 9.37.2, part 3). Part 1 rests on Theorem 9.33.36 for $p = 2$ and on Corollary 9.41.5, part 3, for every $p$, and these have had no outside reading. Part 2 does not use them. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) We follow the proof of Theorem 9.129.3 and give the changes.

Step 1. Put $\Gamma_j = \Gamma + \mathbb{Z}G/p^j$ and $K_j = K_0(u^{G/p^j}) = k(u^\gamma : \gamma \in \Gamma_j)$. The group $\Gamma_j$ is finitely generated and torsion free, so it is free, and $\mathbb{Q}\Gamma_j = \mathbb{Q}\Gamma$. After a change of signs its basis is positive. So $\Gamma_j$, $K_j$ and $\mathbb{M}$ satisfy the Setting of Sections 9.33 and 9.41. Write $\delta_n = G + p^j\gamma_n$ with $\gamma_n \in \Gamma$. Then $\delta_n/p^j = G/p^j + \gamma_n \in \Gamma_j$, and these numbers decrease strictly to $0$. Also
$$Y^{1/p^j} = u^{-G/p^j}Z_j = \sum_nc_n^{1/p^j}u^{-\delta_n/p^j}.$$

Step 2. Put $E'_j = E_j(u^{G/p^j})$. It is finite over the henselian field $E_j$, so it is henselian, and it contains $K_j(Z_j) = K_j(Y^{1/p^j})$. So $h(K_j(Y^{1/p^j})) \subseteq E'_j$. Conversely $h(K_j(Y^{1/p^j}))$ contains $K_0(Z_j)$, hence $E_j$, and $u^{G/p^j}$. So $E'_j = h(K_j(Y^{1/p^j}))$.

Step 3, (H1') over $\Gamma_j$. Let $S$ be a sum of $N$ numbers $\delta_n/p^j$, with $1 \le N \le p - 1$. Then $S = NG/p^j + \gamma$ with $\gamma \in \Gamma$. Suppose that $S \in p\Gamma_j = p\Gamma + \mathbb{Z}G/p^{j-1}$. Every element $y$ of $p\Gamma_j$ has $p^{j-1}y \in \Gamma$. So $p^{j-1}S = NG/p + p^{j-1}\gamma \in \Gamma$, and $NG \in p\Gamma$. The group $\Gamma/p\Gamma$ is a vector space over $\mathbb{F}_p$, and $N$ is invertible modulo $p$. So $G \in p\Gamma$, which is false. So no sum of $N$ recurring classes is $0$ modulo $p\Gamma_j$. For $p = 2$ this is (H0).

Step 4, (H2) over $\Gamma_j$. Multiplication by $p^j$ maps $p\Gamma_j = p\Gamma + \mathbb{Z}G/p^{j-1}$ onto $p^{j+1}\Gamma + \mathbb{Z}pG$. So $\delta_n/p^j$ and $\delta_m/p^j$ lie in one class modulo $p\Gamma_j$ if and only if $\delta_n$ and $\delta_m$ lie in one class modulo $p^{j+1}\Gamma + \mathbb{Z}pG$. So the hypothesis of part 1 is (H2) over $\Gamma_j$.

Step 5, (SEP). A relation $\sum_tc_t\delta_{x_t}/p^j = \omega$ with $\omega$ in a finite set $\mathcal E$ is the relation $\sum_tc_t\delta_{x_t} = p^j\omega$ with $p^j\omega$ in the finite set $p^j\mathcal E$. So (SEP) for $(\delta_n)$, with the constant $G_0(s, D, p^j\mathcal E)$, gives (SEP) for $(\delta_n/p^j)$, and the block sums correspond after division by $p^j$.

Step 6. By Steps 1 to 5 and the normalization of Section 9.33, which changes no field, Theorem 9.33.36 for $p = 2$, or Corollary 9.41.5, part 3, for every $p$, shows that $h(K_j(Y^{1/p^j})) = E'_j$ is algebraically maximal, for all coefficients.

Step 7, the degree. The element $u^{G/p^j}$ is a root of $X^{p^j} - u^G$, so $[E'_j : E_j] \le p^j$. The field $E_j$ lies in $H$ and contains $K_0$, so its value group is $\Gamma$. The number $G/p^j$ has order exactly $p^j$ modulo $\Gamma$. Indeed, if $p^iG/p^j \in \Gamma$ with $0 \le i < j$, then $G \in p^{j-i}\Gamma \subseteq p\Gamma$. So the value group of $E'_j$ contains $\Gamma_j$, and $e(E'_j/E_j) \ge [\Gamma_j : \Gamma] = p^j \ge [E'_j : E_j]$. The fundamental inequality [EP, Theorem 3.3.4] gives $[E'_j : E_j] = e(E'_j/E_j) = p^j$.

Step 8. Lemma 9.129.1 with $N = E_j$ and $N' = E'_j$ shows that $E_j$ is algebraically maximal.

(2) The exponents of $Z_j$ are the numbers $(G - \delta_n)/p^j$. Two of them differ by an element of $p\Gamma$ if and only if the corresponding $\delta_n$ differ by an element of $p^{j+1}\Gamma$. So all but finitely many exponents of $Z_j$ lie in one class modulo $p\Gamma$. The series $Z_j \in H$ is transcendental over $K_0$. Proposition 9.132.6 with $\Delta = \Gamma$ shows that $E_j$ is not algebraically maximal. $\square$

Take (S1) with its nonzero class. Let $a$ be the largest $j \ge 1$ such that all but finitely many $\delta_n$ lie in one class modulo $p^j\Gamma$, or $a = \infty$ if there is no largest one. We call $a$ the *$p$-adic depth* of $(\delta_n)$. For each $j \le a$ let $G_j$ be a representative of that class. Then $G_j \equiv g$ modulo $p\Gamma$, so $G_j \notin p\Gamma$, and Theorem 9.132.7 applies at the level $j$. For the class $0$ the analogous number is the depth of Proposition 9.33.42.

**Corollary 9.132.8 (the depth classification).** Take (S1), and let $a$ be the $p$-adic depth of $(\delta_n)$.

1. Let $a$ be finite. Then $E_j$ is not algebraically maximal for $1 \le j < a$. At the level $a$, if at least two classes of $\Gamma/(p^{a+1}\Gamma + \mathbb{Z}pG_a)$ recur and $(\delta_n)$ satisfies (SEP), then $E_a$ is algebraically maximal. Otherwise $E_a$ is decided neither by Theorem 9.132.7 nor by Proposition 9.132.6.
2. Let $a = \infty$. Then no $E_j$ is algebraically maximal. No (SEP) is needed.
3. The case $a = \infty$ occurs. Choose $\delta_n \in (G + p^n\Gamma) \cap (0, \min(2^{-n}, \delta_{n-1}))$ recursively, with $\delta_0 = 1$. This is possible because $p^n\Gamma$ is dense in $\mathbb{R}$. Then $Y$ is transcendental over $K_0$ (Theorem 9.37.2, part 3), and $a = \infty$.

Status: a result of this project from the q9826i research notes, checked by the referee report on them, with its repair R7 (part 2 and the example of part 3 do not need (SEP)). The AM claim of part 1 rests on Theorem 9.33.36 and Corollary 9.41.5, part 3. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Let $j < a$. Then $j + 1 \le a$, so all but finitely many $\delta_n$ lie in one class modulo $p^{j+1}\Gamma$, and Theorem 9.132.7, part 2, applies. At $j = a$, Theorem 9.132.7, part 1, applies under the stated hypothesis. If the hypothesis fails because one class of $\Gamma/(p^{a+1}\Gamma + \mathbb{Z}pG_a)$ contains almost all $\delta_n$, then neither part of Theorem 9.132.7 applies, since by the definition of $a$ at least two classes modulo $p^{a+1}\Gamma$ recur. Proposition 9.132.6 needs one class modulo $p\Gamma$ for the exponents of $Z_a$, and that is the hypothesis of Theorem 9.132.7, part 2.

(2) For every $j$, all but finitely many $\delta_n$ lie in one class modulo $p^{j+1}\Gamma$. Theorem 9.132.7, part 2, applies at every level, and it uses no (SEP).

(3) The sequence is strictly decreasing with the limit $0$. For $n \ge j$ we have $\delta_n \in G + p^n\Gamma \subseteq G + p^j\Gamma$. So for every $j$ all but finitely many $\delta_n$ lie in the class $G + p^j\Gamma$, and $a = \infty$. $\square$

In the next example we write $(a, b)$ for the class of $a + b\sqrt d$, and the class of $a + b\sqrt d$ modulo $n\Gamma + \mathbb{Z}m$ with $m \mid n$ is $(a \bmod m, b \bmod n)$.

**Example 9.132.9 (three depths).** Let $p = 2$.

1. E2: $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$ and $\delta_n = \beta^n$ with $\beta = 3 - 2\sqrt2$. All $\delta_n$ lie in the class $(1, 0)$ modulo $2\Gamma$. Modulo $4\Gamma$ the classes alternate between $(3, 2)$ and $(1, 0)$. So $a = 1$ and $G_1 = 1$. Modulo $4\Gamma + 2\mathbb{Z}$ the classes are $(1, 2)$ and $(1, 0)$, two classes. So $E = E_1$ is algebraically maximal (Theorem 9.129.3 and Corollary 9.129.5).
2. Case (c): $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$ and $\delta_n = (17 - 12\sqrt2)^n = \beta^{2n}$. All $\delta_n$ lie in the class $(1, 0)$ modulo $4\Gamma$. Modulo $8\Gamma$ the classes alternate between $(1, 4)$ and $(1, 0)$. So $a = 2$ and $G_2 = 1$. The field $E_1$ is not algebraically maximal: the exponents $(1 - \delta_n)/2$ of $Z_1$ all lie in $2\Gamma$. Modulo $8\Gamma + 2\mathbb{Z}$ there are two classes, $(1, 4)$ and $(1, 0)$. In the basis $(\frac14, \sqrt2)$ of $\Gamma_2$, the numbers $\delta_n/4$ alternate between the classes $(1, 1)$ and $(1, 0)$ modulo $2\Gamma_2$, and the class $0$ never occurs: $\delta_1/4 = 17 \cdot \frac14 - 3\sqrt2$ and $\delta_2/4 = 577 \cdot \frac14 - 102\sqrt2$. The sequence satisfies (SEP) by Lemma 9.33.5 with $\kappa = 1$, since $17 - 12\sqrt2$ is a unit of norm $1$ in $(0, 1)$ with conjugate $17 + 12\sqrt2 > 1$. So $E_2$ is algebraically maximal, conditional on Theorem 9.33.36. Here $Z_2^2 = Z_1$, and $E_2 = E_1(Z_2)$ is the immediate purely inseparable extension of $E_1$ that Proposition 9.132.6 produces.
3. Case (b): $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt3$ and $\delta_n = (7 - 4\sqrt3)^n$. This is a unit of norm $1$ in $(0, 1)$ with conjugate $7 + 4\sqrt3 > 1$, so (SEP) holds by Lemma 9.33.5. All $\delta_n$ lie in the class $(1, 0)$ modulo $2\Gamma$. Modulo $4\Gamma$ they alternate between $(3, 0)$ and $(1, 0)$, so $a = 1$ and $G_1 = 1$. Modulo $4\Gamma + 2\mathbb{Z}$ both are $(1, 0)$: one class. So $E = E_1$ is the undecided case of Corollary 9.132.8, part 1. The exponents of $Z$ are $f_1 = -3 + 2\sqrt3$, in the class $(1, 0)$ modulo $2\Gamma$, and $f_2 = -48 + 28\sqrt3$, in the class $(0, 0)$, and they alternate. So the class $0$ recurs among the $f_n$, and they form one class modulo $2\Gamma + \mathbb{Z}$.

Status: a result of this project from the q9826i research notes, checked by the referee report on them. All class data were checked by exact computation over a full period of the powers. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) $\beta = 3 - 2\sqrt2 \equiv (3, 2)$ modulo $4\Gamma$, and $\beta^2 = 17 - 12\sqrt2 \equiv (1, 0)$ modulo $4\Gamma$. Since $4\Gamma$ is an ideal of the ring $\Gamma$, $\beta^{n+2} \equiv \beta^n$, and the classes alternate. Modulo $2\Gamma$ both are $(1, 0)$. The rest is Corollary 9.129.5.

(2) $17 - 12\sqrt2 \equiv (1, 4)$ modulo $8\Gamma$, and $(1 + 4\sqrt2)^2 = 33 + 8\sqrt2 \equiv (1, 0)$ modulo $8\Gamma$. So the classes alternate between $(1, 4)$ and $(1, 0)$, and modulo $4\Gamma$ both are $(1, 0)$. Since every $\delta_n \equiv 1$ modulo $4\Gamma$, the exponents $(1 - \delta_n)/2$ lie in $2\Gamma$, and Theorem 9.132.7, part 2, with $j = 1$ applies. In the basis $(\frac14, \sqrt2)$ we have $\delta_1/4 = (17, -3) \equiv (1, 1)$ and $\delta_2/4 = (577, -102) \equiv (1, 0)$ modulo $2\Gamma_2$. The difference $\delta_{n+2} - \delta_n = \delta_n(\delta_2 - 1)$ lies in $8\Gamma$, since $\delta_2 - 1 = 576 - 408\sqrt2 \in 8\Gamma$. So $\delta_{n+2}/4 - \delta_n/4 \in 2\Gamma \subseteq 2\Gamma_2$, and the classes alternate. Theorem 9.132.7, part 1, with $j = 2$ gives the claim on $E_2$. Finally $Z_2^2 = \sum_nc_n^{1/2}u^{(1 - \delta_n)/2} = Z_1$. So $E_1 \subseteq E_2$, the field $E_1(Z_2)$ is henselian and contains $K_0(Z_2)$, and $E_2$ contains $E_1$ and $Z_2$. So $E_2 = E_1(Z_2)$. The element $W$ of Proposition 9.132.6 for $x = Z_1$ and $c = 0$ is $Z_1^{1/2} = Z_2$.

(3) $7 - 4\sqrt3 \equiv (3, 0)$ modulo $4\Gamma$, and $(7 - 4\sqrt3)^2 = 97 - 56\sqrt3 \equiv (1, 0)$ modulo $4\Gamma$. Both are $(1, 0)$ modulo $2\Gamma$ and modulo $4\Gamma + 2\mathbb{Z}$. Also $f_1 = (1 - 7 + 4\sqrt3)/2 = -3 + 2\sqrt3$ and $f_2 = (1 - 97 + 56\sqrt3)/2 = -48 + 28\sqrt3$. Their difference $45 - 26\sqrt3 \equiv (1, 0)$ is not in $2\Gamma$, but it lies in $2\Gamma + \mathbb{Z}$. $\square$

So the one-class fields can fail to be algebraically maximal at the first level and become algebraically maximal at the second. In case (b) the base change stops, in this sense.

**Proposition 9.132.10 (no base change through the limit decides case (b)).** Take (S1), and assume that (H2-bc) fails: all but finitely many $f_n$ lie in one class modulo $p\Gamma + \mathbb{Z}g$. Let $\Delta$ be a finitely generated subgroup of $\mathbb{Q}\Gamma$ that contains $\Gamma + \mathbb{Z}g/p$.

1. Over $\Delta$, the series $Y^{1/p} = u^{-g/p}Z$ has one recurring class modulo $p\Delta$. So (H2) fails for it over $\Delta$.
2. $h(K_\Delta(Z))$ is not algebraically maximal.

The proposition covers only the generator $Z$ of $E$ and base changes that contain $g/p$. It says nothing about another generator of $E$, or about a base change that makes the limit of another generator available. Algebraic maximality does not ascend (Remark 9.129.2), and Lemma 9.129.1 descends only. So neither part says anything about $E$ itself.

Status: a result of this project from the q9826i research notes, checked by the referee report on them, in the narrow form of its repair R12. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The group $\Delta$ is finitely generated and torsion free, so it is free, and its basis becomes positive after a change of signs. We have $p\Delta \supseteq p\Gamma + \mathbb{Z}g$. The exponents $f_n$ of $Z$ lie in $\Gamma \subseteq \Delta$, and all but finitely many of them lie in one class modulo $p\Gamma + \mathbb{Z}g$, hence in one class modulo $p\Delta$. The element $Z \in H \subseteq H_\Delta$ is transcendental over $K_\Delta$, since $K_\Delta$ is algebraic over $K_0$ and $Z^p = u^gY$. Proposition 9.132.6 over $\Delta$ gives part 2. For part 1, the exponents $f_n - g/p$ of $Y^{1/p}$ differ pairwise by the differences of the $f_n$, so they too lie in one class modulo $p\Delta$. $\square$

Theorem 9.129.8 needs the shift by the limit of the series, and for $Z$ that limit is $g/p$. So every base change that makes Theorem 9.129.8 applicable to $Z$ falls under Proposition 9.132.10. Whether $E$ is algebraically maximal in case (b) stays open.

The center $\mu\theta$ of Part B is separable over $B$. A purely inseparable center behaves in another way.

**Proposition 9.132.11 (Frobenius coordinates).** Let $q = p^j$ with $j \ge 1$. Let $K' = K_0(Y, z) \subseteq \mathbb{M}$ have transcendence degree $2$, and let $z = \mu Z' + w'$ with $\mu \in K_0^\times$, $Z' \in \mathbb{M}$, $Z'^q = a_0Y + a_1$ for some $a_0 \in K_0^\times$ and $a_1 \in K_0$, and $w' \in H$. Then $K' = K_0(w'^q, z)$, and $h(K_0(w'^q))$ is not algebraically maximal.

Status: a result of this project from the q9826i research notes, checked by the referee report on them, in the form with $p^j$ of its repair R8. The identity $z^q = \mu^q Z'^q + w'^q$ was checked over $\mathbb{F}_2$ and $\mathbb{F}_3$ for $q = p^2$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* We have $z^q = \mu^q(a_0Y + a_1) + w'^q$. So $w'^q \in K'$, and $Y \in K_0(w'^q, z)$. Hence $K' = K_0(w'^q, z)$. If $w'^q$ were algebraic over $K_0$, then $K'$ would be algebraic over $K_0(z)$. So $w'^q$ is transcendental over $K_0$, and $[K_0(w') : K_0(w'^q)] = q$. The element $w'$ is purely inseparable over $K_0(w'^q)$ and not in it. The field $N = h(K_0(w'^q))$ is separable algebraic over $K_0(w'^q)$, so $w' \notin N$. The field $H$ is henselian and contains $K_0(w')$, so $N(w') \subseteq H$. Both $N$ and $N(w')$ have the value group $\Gamma$ and the residue field $k$. So $N(w')/N$ is a proper immediate extension. $\square$

So a purely inseparable center gives the Frobenius coordinate $w'^q$, and it is never algebraically maximal. For such data the useful coordinate is $z$ itself. Let $Z' = Z_j$, so that $a_0 = u^G$ and $a_1 = 0$, and let $\nu(w') \ge \nu(\mu) + G/p^j$. The series $\mu Z_j$ has transcendental type over $K_0$ with distance $\nu(\mu) + G/p^j$ (Theorem 9.37.2, part 3). The ball lemma, which allows equality, gives a valued isomorphism $h(K_0(z)) \to h(K_0(\mu Z_j)) = E_j$. So $h(K_0(z))$ is algebraically maximal or not according to Corollary 9.132.8. For $j = 1$ this is Proposition 9.129.10, part 3. For the data of Theorem 9.34.8, with $\mu = 1$, $Z' = Z$ and $w' = \varrho$, Proposition 9.132.11 is the second bullet of Remark 9.121.35: the Frobenius coordinate $\varrho^2$ has a first level that is not algebraically maximal.

### Part E. A candidate base

From now on $p = 2$ and $\Gamma = \Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$. Parts B and C give algebraically maximal coordinates when the tail, or the center, passes a criterion of Section 9.33. The next proposition gives a base of Theorem 9.61.13 where neither does: the center and the tail both have one class. Here $\tau$ and the cell are known. The base is a candidate for kind (O-b), and this section does not decide whether it is of kind (O-a) or of kind (O-b).

**Proposition 9.132.12 (a base with one class in the center and in the tail).** Let $\beta = 3 - 2\sqrt2$, and let the $c_k$ and the $r_n$ together be algebraically independent over $\mathbb{F}_2$. Put
$$A = \sum_kc_ku^{-\beta^k}, \qquad Y = \varphi(A), \qquad \varrho = \sum_nr_nu^{2 - \beta^n}, \qquad z = u_1A + \varrho, \qquad K' = K_0(Y, z),$$
and $v = \varrho + u_1^{-1}\varrho^2$.

1. $K'$ is a field of data of T5-R with $\tau(K') = 2$, and it lies in cell 3.
2. All exponents of $A$ and of $u^{-2}\varrho$ lie in the class $(1, 0)$ modulo $2\Gamma$. Modulo $4\Gamma$ the classes of $\beta^n$ alternate between $(3, 2)$ and $(1, 0)$. So the sequences $(\beta^k)$ of the center and $(\beta^n)$ of the tail both have the $2$-adic depth $1$.
3. $h(K_0(A))$ and $h(K_0(\varrho)) = h(K_0(v))$ are not algebraically maximal. So neither the center nor the tail passes a criterion of Section 9.33, and Corollary 9.132.5, part 6, has no analogue here.

Status: a result of this project from the q9826i research notes, checked by the referee report on them. Only the data and the class facts are stated here. The notes also treat closed balls around the natural coordinates and read the base as an obstruction. We do not take that reading, since Theorem 9.136.1 shows that for generic coefficients the base has a coordinate with an algebraically maximal first level. The classes were checked by exact computation. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The data. Put $e_k = \beta^k$ and $l_n = 2 - \beta^n$. Since $2\beta = 6 - 4\sqrt2 < 1$, we have $e_k > 2e_{k+1}$. Also $e_1 = \beta < 1 = \nu(u_1)$, and $l_1 = 2\sqrt2 - 1 > 1$. The $l_n$ increase strictly to $L_\varrho = 2$. Since $\beta \equiv 1$ modulo $2\Gamma$, every $-\beta^k$ and every $-\beta^n = l_n - 2$ lies in the class $(1, 0)$.

(1) The hypotheses of Theorem 9.61.13, parts 3 and 4, hold with $\mu = u_1$ and $m = 1$. So $(Y, z)$ is a generalized Hahn datum with $\tau(K') = 2$, and $K' = F^\sharp$ lies in cell 3. By Theorem 9.37.5, part 4, $K'$ is a field of data of T5-R.

(2) Since $\beta \equiv 1$ modulo $2\Gamma$, every $\beta^n$ lies in the class $(1, 0)$, and so does every $-\beta^n$. The exponents of $A$ are the $-\beta^k$, and the exponents of $u^{-2}\varrho = \sum_nr_nu^{-\beta^n}$ are the $-\beta^n$. Modulo $4\Gamma$ we have $\beta \equiv (3, 2)$ and $\beta^2 = 17 - 12\sqrt2 \equiv (1, 0)$, and $4\Gamma$ is an ideal of the ring $\Gamma$, so the classes alternate (Example 9.132.9, part 1).

(3) By part 2, the series $A$ and $u^{-2}\varrho$ lie in $H$, are transcendental over $K_0$ (Theorem 9.37.2, part 3), and have all their exponents in one class modulo $2\Gamma$. Proposition 9.132.6 with $\Delta = \Gamma$ shows that $h(K_0(A))$ and $h(K_0(u^{-2}\varrho)) = h(K_0(\varrho))$ are not algebraically maximal. Theorem 9.132.1, part 3, with $b = u_1A$, $\mu = u_1$ and $w' = \varrho$, gives $h(K_0(v)) = h(K_0(\varrho))$. $\square$

**Remark 9.132.13 (the status of the candidate).** The base $K'$ of Proposition 9.132.12 is of kind (O-b) if and only if no coordinate of $K'$ has an algebraically maximal first level. The tools of this section do not decide this. Corollary 9.132.5 gives an algebraically maximal coordinate when the center exponents $(e_k)$, or the tail exponents $(2 - l_n)$, satisfy (H0), (H2) and (SEP), with the tail limit in $\Gamma$, or in $\mathbb{Q}\Gamma$ through Theorem 9.129.8. For $K'$ both sequences have one class, so Corollary 9.132.5 gives nothing. The first levels of the coordinates $Y$ (Theorem 9.61.13, part 1), $z$ (Corollary 9.132.5, part 5, and part 3 above) and $v$ (part 3 above) are not algebraically maximal. We do not call this pattern an obstruction. A coordinate that is not of the form of Theorem 9.132.1 can still have an algebraically maximal first level, and Theorem 9.136.1 finds one for generic coefficients.

Status: a remark of this project from the q9826i research notes, checked by the referee report on them. The sentence of the notes that names the one-class pattern as an obstruction, also in the narrowed wording of repair R10, is not used.

This statement is not in Lean.

For the data of Theorem 9.53.18 the coordinate $z$ is the remaining natural coordinate. Its first level is a finite extension of $L = h(B)$.

**Proposition 9.132.14 (the first level of $z$ for the data of Theorem 9.53.18).** Take the data of Part B, for any $p$.

1. $h(K_0(z))$ is valued-isomorphic over $K_0$ to $L(\theta) = h(K_0(\theta))$.
2. For E2 and E8 with $t = cu^\gamma$ as in Proposition 9.53.8, $E(\theta) = h(K_0(\theta_1))$, where $\theta = \theta_1^p$. Also $[E(\theta) : L(\theta)] = e(E(\theta)/L(\theta)) = p$. So if $E(\theta)$ is algebraically maximal, then $L(\theta)$ is algebraically maximal.

Status: a result of this project from the q9826i research notes, checked by the referee report on them, with its repair R9 (part 2 cites Proposition 9.53.8, part 2). The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The element $\mu\theta$ has transcendental type over $K_0$ with distance $\Lambda_\theta$. Indeed, the distance is Theorem 9.53.19, part 2. Condition (b), as the proof of Theorem 9.53.19, part 3, establishes it, gives $\nu(\mu\theta - a) < \Lambda_\theta$ for every $a \in K_0^{ac} \subseteq K_0(w')^{ac}$. Lemma 9.6.1, part 2, gives the type. Since $\nu(z - \mu\theta) = l_1 > \Lambda_\theta$, the ball lemma gives a valued isomorphism $h(K_0(z)) \to h(K_0(\mu\theta)) = h(K_0(\theta))$. Next, $\varphi(\theta) = t^p(a_0Y + a_1)$, so $Y \in K_0(\theta)$, and $h(K_0(\theta))$ contains $L$ and $\theta$. The field $L(\theta)$ is finite over $L$, so it is henselian, and it contains $K_0(\theta)$. So $h(K_0(\theta)) = L(\theta)$.

(2) From $\varphi(\theta_1) = tZ$ and $\theta = tZ + \theta_1$ we get $\theta_1^p = \theta$. The field $K_0(\theta_1)$ contains $\theta$ and $tZ = \theta - \theta_1$, so it contains $Z$ and $Y$. So $h(K_0(\theta_1))$ contains $L(Z, \theta) = E(\theta)$. Conversely $E(\theta)$ is henselian and contains $\theta_1 = \theta - tZ$. So the two fields are equal. Since $E = L(Z)$, we have $E(\theta) = L(\theta)(Z)$. By Proposition 9.53.8, part 2, $L(\theta)(Z)/L(\theta)$ is ramified of degree $p$, with ramification index $p$. Lemma 9.129.1 with $N = L(\theta)$ and $N' = E(\theta)$ gives the last claim. $\square$

For E2 and E8 the field $E$ is algebraically maximal (Corollary 9.129.5). Algebraic maximality does not pass to finite extensions in general, so this gives nothing for $E(\theta)$. Theorem 9.136.6 shows that $L(\theta)$ is valued-isomorphic to $E$ over $K_0$, so $L(\theta)$ is algebraically maximal for E2 and E8 (Corollary 9.136.7). In general, by Theorem 9.124.28, read through the Setting of Section 9.124 for $K'$, algebraic maximality of $L(\theta)$ is the same as separable algebraic maximality, and the same as the absence of a defect center of $h(K_0(z))$.

### Part F. Steps over a base with an algebraically maximal coordinate

We return to the bases of Parts B and C, with $p = 2$ and $\Gamma = \Gamma_0$, and assume that the tail has an algebraically maximal first level. Then the tools of Sections 9.121 and 9.126 apply to every step in (O2) over such a base.

**Proposition 9.132.15 (steps over the new bases).** Let $K'$ be a base of Corollary 9.132.3, part 4, or of Corollary 9.132.5, part 4, with $h(K_0(v))$ algebraically maximal, where $v$ stands for $v$ or $v_m$, and with the presentation $(v, z)$, where $z$ stands for $z$ or $z_m$. Let $D = \Lambda_w$ in the first case and $D = \nu(m) + L_\varrho$ in the second. Let $F = K'(y)$ be a step that lies in (O2), with $\varphi(y) = f$.

1. $y \notin K'^h$. The element $z$ has transcendental type over $K = K_0(v)$, it is not dense, and its distance is $\Lambda_\theta$ or $\nu(\mu)$. Every $g \in (f + \varphi(K'^h)) \cap K(z)$ lies outside $K$ and satisfies the five conditions of Theorem 9.121.18, part 5. The field $K$ is relatively algebraically closed in $F$, and $F$ is not rational over $K$.
2. Every coordinate $\omega$ of $F$ satisfies $\nu(\omega - v) < D$, and so does every $\omega \in F^h$ with $F^h = h(K_0(\omega, s'))$ for some $s'$. The same holds with $v$ replaced by the tail $w'$ or $m\varrho$, which lies in $K'^h$.
3. $F$ is of kind (MIN-a) of Remark 9.126.31, over $N' = h(K_0(v))$.

Status: a result of this project from the q9826i research notes, checked by the referee report on them, with its repairs R3 (the Setting of Section 9.121) and R11 (part 2 is Corollary 9.126.22 and Proposition 9.126.21, part 2). The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) This is Theorem 9.121.25, case (O-a), for the presentation $(v, z)$. The distance comes from Corollary 9.132.3, part 3, or Corollary 9.132.5, part 3.

(2) The element $v$ has transcendental type over $K_0$ with the finite distance $D$ (Corollary 9.132.3, part 2, or Corollary 9.132.5, part 2). Corollary 9.126.22 with $w = v$ gives the claim for $v$. The tail $w'$ or $m\varrho$ has transcendental type with the same distance $D$, by the proofs of these corollaries. Its first level is $h(K_0(v))$, which is algebraically maximal, and it lies in $K'^h \subseteq F^h$ by Theorem 9.132.1, part 3. Proposition 9.126.21, part 2, with $\omega_0$ the tail, shows that no $\omega \in F^h$ with $\nu(\omega - \omega_0) \ge D$ has a partner $s'$ with $F^h = h(K_0(\omega, s'))$.

(3) This restates part 1 in the terms of Remark 9.126.31. $\square$

The next statement is conditional. It names what remains of (O2) at $\tau = 2$ if the bases of kind (O-b) do not exist.

**Proposition 9.132.16 (a conditional reduction).** Assume these two statements.

- (i) No base of kind (O-b) exists: every field $K'$ of data of T5-R with $\tau(K') = 2$ in cell at most 3 over which some step lies in (O2) has a coordinate with an algebraically maximal first level.
- (ii) The one-step reduction (open item 1 of Section 9.121): every field of (O2) is a step of degree two over a field of data of T5-R with $\tau = 2$ in cell at most 3.

Let $F$ lie in (O2). Then $F$ is a step over a base $K' = K_0(w, s)$ with $h(K_0(w))$ algebraically maximal and $D = \operatorname{dist}(w, K_0)$ finite. The conclusions of Theorem 9.121.25 for case (O-a) hold for $(w, s)$, every coordinate $\omega$ of $F$ satisfies $\nu(\omega - w) < D$, and $F$ is of kind (MIN-a). So under (i) and (ii), (O2) at $\tau = 2$ is empty if and only if (MIN-a) has no member.

Status: a conditional result of this project from the q9826i research notes, checked by the referee report on them, with its repair R11 (every coordinate of such a base has a finite distance). It does not close (O2). The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* By (ii), $F = K'(y)$ is a step over a base $K'$ of cell at most 3 with $\tau(K') = 2$. By (i), $K'$ has a presentation $(w, s)$ with $h(K_0(w))$ algebraically maximal. Suppose that $\operatorname{dist}(w, K_0) = \infty$. Then $w$ lies in the closure of $K_0$, so $w \in \operatorname{cl}(s)$ (Definition 9.8.1). Lemma 9.8.5 with $(s_1, s_2) = (w, s)$ gives $\tau(K') \le 1$, which is false. So $D$ is finite. Theorem 9.121.25 gives the conclusions for case (O-a), and Corollary 9.126.22 gives the bound on the coordinates. A field of (O2) that is a step over a base of kind (O-a) is a member of (MIN-a) by definition, and conversely every member of (MIN-a) lies in (O2). $\square$

The proposition adds nothing that closes (O2). It is the dichotomy of Remark 9.126.31 with (MIN-b) removed by hypothesis.

### Part G. The centers of case (i)

Theorem 9.129.3 used a base change and a descent from an algebraically maximal field. One may ask whether the same tools give a contradiction from the centers of case (i) of Theorem 9.126.19. They do not, for this reason: every field they reach lies above $h(B)$, which is not algebraically maximal on (O2).

**Proposition 9.132.17 (purely ramified extensions of $h(B)$).** Let $(Y, z)$ be an (O2) datum, with $B = K_0(Y)$. Let $N'$ be a finite extension of $h(B)$ with $[N' : h(B)] = e(N'/h(B))$. Then $N'$ is not algebraically maximal. For instance, let $\gamma \in \mathbb{Q}\Gamma$ have order $m$ modulo $\Gamma$, and put $N' = h(B)(u^\gamma)$. Then $[N' : h(B)] = e(N'/h(B)) = m$, and $N'$ is not algebraically maximal. The same holds for $h(K_0(y'))(u^\gamma)$ for every twin $y'$ of $Y$, that is, every $y' \in \mathbb{M}$ with $\nu(Y - y') \ge \ell = \operatorname{dist}(Y, K_0)$.

Status: a result of this project from the q9826i research notes, checked by the referee report on them, with its repair R14 (the extension to twins is valued because the valuation extends uniquely). The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* If $N'$ were algebraically maximal, then Lemma 9.129.1 would make $h(B)$ algebraically maximal, against Corollary 9.121.29. For $N' = h(B)(u^\gamma)$: the element $u^\gamma$ is a root of $X^m - u^{m\gamma}$, so the degree is at most $m$. The value group of $h(B)$ is $\Gamma$, so $e \ge m$. The fundamental inequality gives equality, and $X^m - u^{m\gamma}$ is irreducible over $h(B)$.

For a twin $y'$, Proposition 9.129.18 gives a valued isomorphism $\sigma : h(K_0(y')) \to h(B)$ over $K_0$. The field $h(K_0(y'))$ also has the value group $\Gamma$, so $X^m - u^{m\gamma}$ is irreducible over it too. Since $u^{m\gamma} \in K_0$ is fixed by $\sigma$, the map $\sigma$ extends to a field isomorphism $\sigma' : h(K_0(y'))(u^\gamma) \to h(B)(u^\gamma)$ with $u^\gamma \mapsto u^\gamma$. The map $\nu \circ \sigma'$ is a valuation that extends $\nu$ on the henselian field $h(K_0(y'))$, and such an extension is unique. So $\sigma'$ is valued, and the first part applies. $\square$

**Remark 9.132.18 (no contradiction from case (i) by base change).** Base change plus descent cannot give a contradiction from the centers of case (i). The descent of Lemma 9.129.1 carries algebraic maximality downward only. Every field that it reaches from the centers that case (i) produces lies above $h(B)$ or above a twin of $Y$, and Proposition 9.132.17 shows that these fields are not algebraically maximal. Theorem 9.129.3 worked because $E = h(B)(Z)$ is a different field: a purely inseparable extension of $h(B)$, not a field of a twin of $Y$. On (O2) nothing is known that puts $Z$ near a coordinate of $F$. So no contradiction follows, and no construction either. Proposition 9.129.18 stays in its narrow form: the centers that case (i) produces are twins of $Y$, and an algebraically maximal center elsewhere is not excluded.

Status: a remark of this project from the q9826i research notes, checked by the referee report on them, which kept the narrow wording.

This statement is not in Lean.

### Part H. The family of Sections 9.106 and 9.115

We check the results above against the family of Definition 9.106.1. Its exponents $\gamma_j$ lie in $2^j\Gamma_0$, so they converge $2$-adically to $0$.

**Remark 9.132.19 (the family is consistent with these results).**

1. Let $U = K_0(t_2)$. For $j \ge 1$ the exponents $\gamma_j$ of $t_2$ lie in $2\Gamma_0$, so all but one exponent lie in the class $0$. The element $t_2$ is transcendental over $K_0$ (Lemma 9.106.2, part 4). So $h(U)$ is not algebraically maximal (Proposition 9.132.6 with $\Delta = \Gamma_0$ and $c = 0$). The witness is $W = (t_2 - a_0u^{\gamma_0})^{1/2} = y_1$, by identity (1) of Section 9.106: $y_1^2 = t_2 - S_1$. The same argument, with the identity $y_n = s_n + y_{n+1}^2$, shows that no $h(K_0(y_n))$ is algebraically maximal. This agrees with the purely inseparable tower $y_n$ of the family.
2. Theorem 9.132.1 does not apply to the family in its given form. The approximants of $t_1$ over $U$ are purely inseparable over $U$ ($T_N \in U^{1/2^N}$, Lemma 9.106.2, part 3). They are not Artin-Schreier centers with $\mu\varphi(b/\mu)$ in the field. Proposition 9.132.11 then says only that a Frobenius coordinate built from such a center is not algebraically maximal.
3. Nothing here says that every field with $\tau = 2$ lies in cell 3, or that the family has an algebraically maximal coordinate. Corollary 9.106.19, part 3, leaves each member in cell 3 or cell 4, and Theorem 9.106.22 and Theorem 9.115.5 keep (O2) open for it. The results above concern bases of cell at most 3 with an Artin-Schreier center. A member of the family that lies in (O2) is itself the field of (O2). It is a step over a base of cell at most 3 only through the one-step reduction, which is open.
4. Corollary 9.132.8, part 2, with depth $\infty$, has the same shape as the exponents of the family: a sequence that converges $2$-adically to its class. Both give first levels that are not algebraically maximal at every Frobenius level.

Status: a remark of this project from the q9826i research notes, checked by the referee report on them, which found these observations consistent with Sections 9.106, 9.115 and 9.122.

This statement is not in Lean.

### What stays open

1. Question 9.8.26 itself: does some field with $\tau = 2$ lie in cell 4? Leaf R-CP1 and $\mathrm{Res}(p, 4)$ are not proved.
2. The kind of the base $K'$ of Proposition 9.132.12. This section does not decide it. Theorem 9.136.1 shows that for generic coefficients $K'$ has a coordinate with an algebraically maximal first level, so it is of kind (O-a). For special coefficients the question is open (open item 1 of Section 9.136).
3. The existence of a base of kind (O-b) with $\tau = 2$ (open item 3 of Section 9.121). For the data of Theorems 9.53.18 and 9.61.13, the criteria of Section 9.33 and Theorem 9.129.8, applied through Corollaries 9.132.3 and 9.132.5, leave these patterns undecided: one class in both the center and the tail, a recurring class $0$ next to other classes, sequences without (SEP), tail limits outside $\mathbb{Q}\Gamma$, and the pattern of case (b). For the first pattern with generic coefficients, Theorems 9.136.1 and 9.136.3 give an algebraically maximal coordinate of another form, except in one pattern (open item 2 of Section 9.136).
4. Case (b): is $E$ algebraically maximal for $\delta_n = (7 - 4\sqrt3)^n$, and in general at the undecided level $j = a$ of Corollary 9.132.8, part 1? Proposition 9.132.10 excludes only base changes through $g/p$ for the generator $Z$. Other generators of $E$ are not covered. A direct study of the immediate purely inseparable extensions (Lemma 9.53.11) or of defect centers (Theorem 9.124.28) may be needed.
5. Is $L(\theta)$, or equivalently $h(K_0(z))$, algebraically maximal for the data of Theorem 9.53.18? By Proposition 9.132.14, part 2, it is enough that $E(\theta)$ is. This is the analogue, for a separable center, of the $z$ side of Theorem 9.34.8 (open item 4 of Section 9.121, settled by Corollary 9.129.6). Those data have a purely inseparable center, and Proposition 9.132.11 settles their Frobenius coordinate, which is not algebraically maximal. Theorem 9.136.6 reduces this item to $E$: $L(\theta)$ and $h(K_0(z))$ are valued-isomorphic to $E$ over $K_0$, so they are algebraically maximal for E2 and E8 (Corollary 9.136.7). Whether $E(\theta)$ is algebraically maximal stays open.
6. The settings (S2) and (S3), and open item 1 of Section 9.53.
7. An algebraically maximal ball center for case (i) of Theorem 9.126.19 other than $a$, $e'$ and $Y$.
8. The one-step reduction and (MIN-a): open items 1, 2, 5, 6 and 7 of Section 9.121.
9. The scope beyond $p = 2$ and $\Gamma_0$: the handbook defines coordinates and the dichotomy of Theorem 9.121.25 only there.
10. An outside reading of Theorem 9.33.36 and Corollary 9.41.5, part 3, and of Theorem 9.132.1, parts 3 and 4, Proposition 9.132.6 and Theorem 9.132.7.

### Exercises

1. Show that the roots of $P(X) = \mu^{1-p}X^p - X + v$ in Theorem 9.132.1 are the elements $w' + i\mu$ with $i \in \mathbb{F}_p$, and that they are distinct. *Hint:* $(w' + i\mu)^p = w'^p + i\mu^p$.
2. In Remark 9.132.4, compute $\nu(v - w') = 2l_1 - 1$ for $l_1 = 3 - \sqrt2$, and check that it is larger than $l_1$. *Hint:* $2l_1 - 1 - l_1 = l_1 - 1 > 0$.
3. Show that the classes of $\lambda^n$, $\lambda = \sqrt2 - 1$, modulo $2\Gamma$ alternate between $(1, 1)$ and $(1, 0)$. *Hint:* $\lambda^2 = 1 + 2(1 - \sqrt2)$, and $2\Gamma$ is an ideal of $\mathbb{Z}[\sqrt2]$.
4. Show that the powers of $17 - 12\sqrt2$ alternate between the classes $(1, 4)$ and $(1, 0)$ modulo $8\Gamma$, and that they all lie in $(1, 0)$ modulo $4\Gamma$. *Hint:* $17 - 12\sqrt2 \equiv 1 + 4\sqrt2$ modulo $8\Gamma$, and $(1 + 4\sqrt2)^2 = 33 + 8\sqrt2$.
5. For $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt3$ and $\delta_n = (7 - 4\sqrt3)^n$, compute $f_1$ and $f_2$ and their classes modulo $2\Gamma$ and modulo $2\Gamma + \mathbb{Z}$. *Hint:* $(7 - 4\sqrt3)^2 = 97 - 56\sqrt3$.
6. Let $G \in \Gamma \setminus p\Gamma$. Show that $G/p^j$ has order exactly $p^j$ in $\mathbb{Q}\Gamma/\Gamma$. *Hint:* if $p^iG/p^j \in \Gamma$ with $i < j$, multiply by $p^{j-i-1}$.
7. In Proposition 9.132.12, check that $1 > 2\beta$ and $\beta < 1 < 2\sqrt2 - 1$, and compute $\nu(v - \varrho) = 4\sqrt2 - 3$. *Hint:* $v - \varrho = u_1^{-1}\varrho^2$ and $\nu(\varrho) = l_1 = 2\sqrt2 - 1$.
8. In case (c) of Example 9.132.9, show that $Z_2^2 = Z_1$, that $E_2 = E_1(Z_2)$, and that $Z_2$ is the element $W$ of Proposition 9.132.6 for $x = Z_1$. *Hint:* in characteristic $2$ the square of a series squares each coefficient and doubles each exponent.

### What this section does not prove

1. It does not answer Question 9.8.26, and it does not prove leaf R-CP1 or $\mathrm{Res}(p, 4)$.
2. It does not find a base of kind (O-b), and it does not show that none exists. In particular it does not decide the kind of the base of Proposition 9.132.12, and it does not present that base as an obstruction. Section 9.136 decides it for generic coefficients.
3. It does not decide whether $E$ is algebraically maximal in case (b), or at the undecided level of Corollary 9.132.8, part 1.
4. It does not decide whether $L(\theta)$ is algebraically maximal for the data of Theorem 9.53.18. Section 9.136 decides it wherever $E$ is decided (Theorem 9.136.6).
5. It does not prove the one-step reduction, and Proposition 9.132.16 is only a conditional statement.
6. It does not derive a contradiction from case (i) of Theorem 9.126.19, and it does not exclude an algebraically maximal ball center other than $a$, $e'$ and $Y$.
7. It does not give an outside reading of Theorem 9.33.36 or Corollary 9.41.5, part 3.
8. It does not formalize any statement in Lean.

### The next step

The base of Proposition 9.132.12 is the first test. Its coordinates $Y$, $z$ and $v$ have first levels that are not algebraically maximal, but this does not make it a base of kind (O-b). Theorem 9.136.1 shows that for generic coefficients the base has a coordinate with an algebraically maximal first level. That coordinate is a combination, with coefficients in $K_0$, of $Y$ and the squares of $z$ and $v$. Its leading part is a series whose exponents fall into two classes modulo $2\Gamma$, the class $(1, 0)$ from the center and the class $0$ from the square of the tail, and Section 9.57 applies to it. So for generic coefficients the base is of kind (O-a), and the one-class pattern in the center and the tail is not an obstruction. Section 9.136 proves this, and Theorem 9.136.3 extends it to the data of Theorem 9.61.13. The cases left are special coefficients and the other patterns of open item 3. On the one-class side, the next case is (b), where the base change through the limit stops. There one may look for a generator of $E$ other than $Z$ whose limit lies elsewhere, or study the immediate purely inseparable extensions of $E$ directly with Lemma 9.53.11.

### Status

- Theorem 9.132.1, Remark 9.132.2, Corollary 9.132.3, Remark 9.132.4, Corollary 9.132.5, Proposition 9.132.6, Theorem 9.132.7, Corollary 9.132.8, Example 9.132.9, Propositions 9.132.10 to 9.132.12, Remark 9.132.13, Propositions 9.132.14 to 9.132.17 and Remarks 9.132.18 and 9.132.19 are results of this project. They come from the q9826i research notes and the referee report on them, which found no false statement. We use only the items that the report lists as safe, with every repair applied: R1 (the citations of Section 9.126 in place of earlier notes), R2 (Theorem 9.132.1 and Remark 9.132.2), R3 (kinds (O-a) and (O-b) only for $p = 2$ and $\Gamma_0$), R4 (Corollary 9.132.3, parts 5 and 6), R5 (Corollary 9.132.5, parts 2 and 4), R6 (Theorem 9.132.7), R7 (Corollary 9.132.8), R8 (Proposition 9.132.11 with $p^j$), R9 (Proposition 9.132.14), R10 (Remark 9.132.13, which goes further and drops the obstruction reading), R11 (Propositions 9.132.15 and 9.132.16), R12 (Proposition 9.132.10) and R14 (Proposition 9.132.17).
- Relativity: Corollary 9.132.3, parts 5 and 6, Corollary 9.132.5, parts 5 and 6, Theorem 9.132.7, part 1, Corollary 9.132.8, part 1, and the algebraic maximality of $E_2$ in Example 9.132.9 rest on Theorem 9.33.36 or Corollary 9.41.5, part 3. These results have had no outside reading.
- The exact computations were done on a server of the project in plain Python, with exact arithmetic in $\mathbb{Q} + \mathbb{Q}\sqrt d$ and polynomial identities over $\mathbb{F}_p$. The author's script has 53 checks and the referee's script has 57 checks. All pass. No proof depends on these computations.
- Question 9.8.26, leaf R-CP1 and $\mathrm{Res}(p, 4)$ are not proved. They stay open.
- Lean: not formalized. No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The coordinate of Theorem 9.132.1 is an old device in a new place. An Artin-Schreier center is moved into the base field by an additive polynomial, and what remains is the tail. Krasner's lemma then shows that the first level of the new coordinate is the first level of the tail. The depth classification of Part D is the $p$-adic analogue of the class analysis of Section 9.33: one class at one level is a $p$-th power, and two classes at the next level can be handled by a base change and the descent of Section 9.129.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: the Hahn fields $H$, $H_\Delta$ and $\mathbb{M}$ are henselian, in Propositions 9.132.6 and 9.132.11.
- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: the fundamental inequality, in Theorem 9.132.7 and Proposition 9.132.17; the unique extension of the valuation of a henselian field, in Proposition 9.132.17.

Cross-references: Section 4.2 (Theorem 4.2.9), Section 9.1, Section 9.6 (Lemma 9.6.1), Section 9.8 (Definition 9.8.1, Lemma 9.8.5, Question 9.8.26), Section 9.33 (Lemma 9.33.5, Proposition 9.33.30, Theorem 9.33.36, Example 9.33.38, Proposition 9.33.42), Section 9.34 (Theorem 9.34.8), Section 9.37 (Definition 9.37.1, Theorem 9.37.2, Theorem 9.37.5), Section 9.41 (Corollary 9.41.5), Section 9.44 (Theorem 9.44.2), Section 9.53 (Proposition 9.53.8, Example 9.53.9, Lemma 9.53.11, Definition 9.53.16, Theorems 9.53.18 and 9.53.19), Section 9.57, Section 9.61 (Corollary 9.61.12, Theorem 9.61.13), Section 9.106 (Definition 9.106.1, Lemma 9.106.2, Corollary 9.106.19, Theorem 9.106.22), Section 9.115 (Theorem 9.115.5), Section 9.121 (Definition 9.121.1, Theorem 9.121.18, Theorem 9.121.25, Corollary 9.121.29, Examples 9.121.31 and 9.121.34, Remark 9.121.35), Section 9.124 (Theorem 9.124.28), Section 9.126 (Lemma 9.126.1, Theorem 9.126.7, Remark 9.126.8, Theorem 9.126.19, Proposition 9.126.21, Corollary 9.126.22, Remark 9.126.31), Section 9.129 (Lemma 9.129.1, Remark 9.129.2, Theorem 9.129.3, Corollary 9.129.5, Theorem 9.129.8, Proposition 9.129.10, Proposition 9.129.18).
