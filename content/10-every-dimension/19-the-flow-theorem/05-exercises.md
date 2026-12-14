---
title: Exercises
nodes: []
sources: [Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Exercises

The label after the number says what kind of exercise it is: *check* exercises verify a step of the text, *computation* exercises ask for an explicit calculation, and *extension* exercises go beyond the text. Hints and solutions are in Appendix C. Throughout, $k$ is a field of characteristic $p$, and the corank one point is the field $K = k(x, y)$, $y = \sum_mx^{q_m}$, of Example 19.1.4(c) and Example 19.2.7, with $q_m = 1 - 1/\ell_m$ and $\ell_1 < \ell_2 < \cdots$ the primes different from $p$.

**Exercise 19.5.1 (check).** Let $K = k(x, y)$, $k$ perfect, be the arc valuation of Example 19.1.4(b), embedded in $\hat\Omega$ by $x = t$ and $y = \sum_{j \ge 1}x^{j!}$, and let $M = k(x)$. Show that $\operatorname{dist}(y, C) = 0$, so that hypothesis (a) of Theorem 19.2.6 fails for the coordinate $y$, and that the Hasse-Schmidt map with $\theta(x) = x$ and $\theta(y) = y + t$ has radius $0$.

*Hint.* The partial sums $s_N = \sum_{j \le N}x^{j!}$ lie in $k[x]$, and $|y - s_N| = e^{-(N+1)!}$. For the radius, $\theta_1(y - s_N) = 1$, so a radius $\Lambda$ forces $\Lambda \le |y - s_N|$ for every $N$.

**Exercise 19.5.2 (check).** Show that
$$\delta(v) - \operatorname{cork}(v) = \bigl(\operatorname{rr}(v) - e'(v)\bigr) + \bigl(s(v) + \operatorname{pdeg}k - s'(v)\bigr),$$
and deduce from Proposition 19.2.4(a) that $\delta(v) \ge \operatorname{cork}(v)$, with equality if and only if $e'(v) = \operatorname{rr}(v)$ and $s'(v) = s(v) + \operatorname{pdeg}k$.

*Hint.* Substitute $\operatorname{cork}(v) = n - \operatorname{rr}(v) - s(v)$ and Definition 19.2.3. Both brackets are nonnegative by Proposition 19.2.4(a).

**Exercise 19.5.3 (computation).** Compute $e'$ and the rational rank for the subgroups $\mathbb Q$, $\mathbb Z[1/p]$, $\mathbb Z_{(p)}$, $\mathbb Z + \mathbb Z\sqrt2$ and $\mathbb Z[1/p] + \mathbb Z\sqrt2$ of $\mathbb R$, where $\mathbb Z_{(p)}$ is the ring of rationals with denominator prime to $p$, and check the inequality $e' \le \operatorname{rr}$ of Proposition 19.2.4(a) in each case.

*Hint.* The answers for $e'$ are $0$, $0$, $1$, $2$ and $1$. Multiplication by $p$ is bijective on $\mathbb Z[1/p]$ and on $\mathbb Q$, and $\mathbb Z_{(p)}/p\mathbb Z_{(p)} \cong \mathbb Z/p$. For the last group, $p(\mathbb Z[1/p] + \mathbb Z\sqrt2) = \mathbb Z[1/p] + p\mathbb Z\sqrt2$.

**Exercise 19.5.4 (computation).** Let $k = \mathbb F_p(s)$ and let $K$ be the corank one point over $k$. Show that the residue field of $K$ is $k$, that $\{x, s\}$ is an initial-form $p$-basis, that $\{s, x, y\}$ is a $p$-basis of $K$ containing it, and that $N = 3$, $e' + s' = 2$ and $\delta = 1 = \operatorname{cork}$.

*Hint.* $K$ lies in the Hahn field $k((x^{\mathbb Q}))$, whose residue field is $k$. The class of $v(x) = 1$ generates $\Gamma_v/p\Gamma_v \cong \mathbb F_p$ (Example 19.2.8), and $\{s\}$ is a $p$-basis of $k$. For the $p$-basis of $K$ use Theorem 3.2.4(a).

**Exercise 19.5.5 (computation).** Let $k$ be perfect, let $K$ be the corank one point with its valuation $v$, and let $K' = K(z)$ with $z$ transcendental over $K$.

(a) For the Gauss extension $v'(\sum_ia_iz^i) = \min_iv(a_i)$, show that $\Gamma_{v'} = \Gamma_v$ and $\kappa_{v'} = k(\bar z)$ with $\bar z$ transcendental over $k$, and compute $\operatorname{rr}$, $s$, $\operatorname{cork}$, $e'$, $s'$ and $\delta$ for $v'$.

(b) Do the same for $v'(\sum_ia_iz^i) = \min_i(v(a_i) + i\sqrt2)$.

(c) Show that both extensions are thick, so that Statement F applies to them. They realize the rows $(3, 1, 1)$ and $(3, 2, 0)$ of Table 19.2.1, with $\delta = 1$.

*Hint.* In (a) the terms $a_iz^i$ of largest absolute value have residues $\bar a_i\bar z^i$ that are linearly independent over $k$; in (b) the values $v(a_i) + i\sqrt2$ are pairwise distinct because $\sqrt2 \notin \mathbb Q\Gamma_v$. In (a), $e' = 1$ and $s' = 1$; in (b), $e' = 2$ and $s' = 0$. For thickness use Example 17.2.6 and Exercise 18.7.15, with $r = 1$ in (a) and $r = e^{-\sqrt2}$ in (b).

**Exercise 19.5.6 (extension).** Let $k$ be F-finite, let $(K, v)$ be a function field over $k$ with a thick rank one valuation, trivial on $k$, of positive corank, and let $\theta$ be an approximate additive flow of radius $\Lambda$ on $K$ that fixes $k$. Let $K' = K(z)$ carry a Gauss extension $|\sum_ia_iz^i| = \max_i|a_i|r^i$, where either $r \in |K^\times|$, or $r$ is not in the divisible hull of $|K^\times|$.

(a) Show that $|\cdot|$ on $K'$ is thick and that its corank equals that of $v$.

(b) Show that $\theta'(\sum_ia_iz^i) = \sum_i\theta(a_i)z^i$ extends to a Hasse-Schmidt map of $K'$ that is an approximate additive flow of radius $\Lambda$.

Applied once or twice to the corank one point, this gives flows at points of every row of corank $1$ in Table 19.2.1.

*Hint.* (a) Exercise 18.7.15; in the first case the residue field gains a transcendental element, in the second the rational rank goes up by one. (b) On $K[z]$ every condition reduces to the coefficients, and (F3) is inherited from $K$. For a quotient $F/G$ write $\theta'(G) = G(1 + u)$; by (F1) and (F4) on $K[z]$ and Proposition 18.3.6(b), $\lVert u\rVert_\Lambda < 1$, and $(1 + u)^{-1} = \sum_j(-u)^j$ is $1 + u'$ with $\lVert u'\rVert_\Lambda \le \lVert u\rVert_\Lambda$. For (F2) use Proposition 18.3.6(c) and
$$\varphi\Bigl(\frac FG\Bigr) - \psi\Bigl(\frac FG\Bigr) = \frac{(\varphi F - \psi F)\,\psi G - \psi F\,(\varphi G - \psi G)}{\varphi G\,\psi G}$$
with $\varphi = \theta'^{(s)}\theta'^{(t)}$ and $\psi = \theta'^{(s+t)}$. For (F5) use the $p$-basis $B \cup \{z\}$ of $K'$, on which $\theta'(z) = z$.

**Exercise 19.5.7 (check).** In Proposition 19.3.1 suppose that $|\lambda|\,r(\theta) \ge |z|$. Show that $r(\Theta) = |z|/|\lambda|$, that the supremum $\sigma(\Theta)$ of Lemma 18.3.3 is attained at $g = z$, $m = 1$, and that $\Theta$ is not an approximate flow of any radius.

*Hint.* Part (a) of the proposition gives the radius, and $\Theta_1(z) = \lambda$. Then use Lemma 18.3.5.

**Exercise 19.5.8 (computation).** Let $k$ be perfect, $K = k(x)$ with $v = \operatorname{ord}_x$ and $|x| = e^{-1}$, and let $\theta$ be a Hasse-Schmidt map of $K$ with $\theta(x) = x + u$, where $u = \sum_{m = 1}^du_mt^m \in tK[t]$ is not $0$. Show that
$$r(\theta) = \min_{u_m \ne 0}\Bigl(\frac{|x|}{|u_m|}\Bigr)^{1/m},$$
and that the radius is attained at $g = x$. Conclude that $\theta$ is not an approximate flow of any radius.

*Hint.* The value $g = x$ gives the upper bound and shows that it is attained. For the lower bound let $\Lambda$ be the minimum; $\theta$ fixes $k$ (Lemma 18.2.3), $\lVert x + u\rVert_\Lambda = |x|$, and on $k[x]$, $|g| = \max_i|c_i||x|^i$ for $g = \sum_ic_ix^i$, since $|x| < 1$. For quotients, $\theta(b) = b(1 + w)$ with $\lVert w\rVert_\Lambda \le 1$, and then $\lVert(1 + w)^{-1}\rVert_\Lambda \le 1$, because $w \in tK[[t]]$ and the coefficient of $t^m$ in $(1 + w)^{-1}$ involves only $w, \dots, w^m$.

**Exercise 19.5.9 (computation).** At the corank one point, with the flow $\theta$ of Example 19.2.7, let $g = y^2 - x$. Compute $\theta_m(g)$ for all $m$, and show that $v(g) = q_1 + q_2$ if $p \ne 2$, which is $7/6$ for $p \ge 5$ and $13/10$ for $p = 3$, while $v(g) = 1$ if $p = 2$. Verify (F1) for $g$ at $e^{-1}$, and compute the upper bound $\min_m(|g|/|\theta_mg|)^{1/m}$ on $r(\theta)$ that $g$ gives.

*Hint.* $\theta(g) = g + 2yt + t^2$. For $p \ne 2$ we have $\ell_1 = 2$, $2q_1 = 1$, and the leading term of $y^2 - x$ is $2x^{q_1 + q_2}$. For $p = 2$, $y^2 = \sum_mx^{2q_m}$ with $2q_1 = 4/3$. The bounds are $e^{-2/3}$, $e^{-4/5}$ and $e^{-1/2}$ for $p \ge 5$, $p = 3$ and $p = 2$; the radius $e^{-1}$ is approached by the elements built in Step 5 of the proof of Theorem 19.2.6.

**Exercise 19.5.10 (extension).** Let $(E, v)$ be a henselian valued field of characteristic $p$ whose value group is divisible and whose residue field is algebraically closed. Show that every finite extension of $E$ is immediate of degree a power of $p$, that every finite Galois extension $N/E$ has a $p$-group as Galois group, and that $N$ is reached from $E$ by a tower of Artin-Schreier extensions, each of them immediate.

*Hint.* Theorem 4.4.4, and the argument for $e = 1$ in Section 19.3. For the Galois group use Theorem 4.5.3(a) and (b): $G = G^T = G^V$. A $p$-group has a chain of subgroups, each normal in the next with quotient of order $p$; use Theorem 3.6.2(b). Every intermediate field of an immediate extension is immediate over $E$, and the larger field is immediate over it.

**Exercise 19.5.11 (computation).** Let $k$ be perfect, $n = 2$, and let $v$ be a rank one valuation of $K/k$ with $\operatorname{rr}(v) = 1$ and $\kappa_v = k$.

(a) If $\Gamma_v = \mathbb Z[1/\ell]$ with $\ell \ne p$ prime, show that $\delta(v) = \operatorname{cork}(v) = 1$.

(b) If $\Gamma_v = \mathbb Z[1/p]$, show that $\delta(v) = 2 > 1 = \operatorname{cork}(v)$.

(c) Show that (b) occurs: in $k((x^{\mathbb Z[1/p]})) \subseteq \hat\Omega$ let $y = \sum_{m \ge 1}x^{m - p^{-m^2}}$ and $K = k(x, y)$. Show that $y$ is transcendental over $k(x)$, that $\Gamma_v = \mathbb Z[1/p]$ and that $\kappa_v = k$.

*Hint.* (a), (b) Exercise 19.5.3 and Definition 19.2.3. (c) Put $c_N = \sum_{m \le N}x^{m - p^{-m^2}}$. Then $c_N^{p^{N^2}} \in k[x]$, so $(y - c_N)^{p^{N^2}} = y^{p^{N^2}} - c_N^{p^{N^2}} \in K$, of value $p^{N^2}(N + 1) - p^{-2N-1}$. Together with $v(x) = 1$ this gives $\Gamma_v \supseteq \mathbb Z[1/p]$; the other inclusion and $\kappa_v = k$ hold because $K$ lies in the Hahn field. If $y$ were algebraic over $k(x)$, then $\Gamma_v/\mathbb Z$ would be finite by the fundamental inequality (Theorem 4.4.3).

**Exercise 19.5.12 (computation).** Let $k = \mathbb F_p(s)$ and let $v$ be the monomial valuation of $K = k(x, y)$ with $v(x) = 1$ and $v(y) = \sqrt2$, as in Example 19.1.4(a). Show that $\{x, y, s\}$ is an initial-form $p$-basis, that $\delta(v) = 0$, and that $\{x, y, s\}$ is an orthogonal $p$-basis of $K$. Compute the radius of the translation $\theta_{s, 1}$ along $s$ and show that it is attained.

*Hint.* $\Gamma_v/p\Gamma_v \cong (\mathbb Z/p)^2$ and $\kappa_v = k$, so $N = 3 = e' + s'$. Proposition 19.3.2(e), then the example after Proposition 19.3.3: the radius is $|s| = 1$, attained at $g = s$, $m = 1$. Compare Example 18.2.7, where the same happens on $k(x)$ with $v = \operatorname{ord}_x$.

**Exercise 19.5.13 (computation).** Let $k$ be perfect and $K$ the corank one point, with $p$-basis $\{x, y\}$. Let $g = y^{\ell_1} - x^{\ell_1 - 1}$. Show that $v(g) = \ell_1 - 1 + q_2 - q_1$, that $g$ has exactly two nonzero components, $y^{\ell_1}$ and $-x^{\ell_1 - 1}$, both of value $\ell_1 - 1$, and conclude that if $\{x, y\}$ is $c$-near-orthogonal, then $c \ge e^{q_2 - q_1}$.

*Hint.* $\ell_1q_1 = \ell_1 - 1$ and $y^{\ell_1} = x^{\ell_1 - 1}(1 + x^{q_2 - q_1} + \cdots)^{\ell_1} = x^{\ell_1 - 1}(1 + \ell_1x^{q_2 - q_1} + \cdots)$, with $p \nmid \ell_1$. Write $\ell_1 = ap + b$ with $0 < b < p$; then $y^{\ell_1} = y^b(y^a)^p$ and $x^{\ell_1 - 1} = x^{b-1}(x^a)^p$ have different exponents $(0, b)$ and $(b - 1, 0)$. Compare Exercise 18.7.12.

**Exercise 19.5.14 (extension).** Let $C \subseteq \hat\Omega$ be a closed algebraically closed subfield, let $T \in \hat\Omega$ with $\rho = \operatorname{dist}(T, C) > 0$ not attained, and let $F$ be the closure of $C(T)$. Show that the translation $\Theta_T$ of $F$ over $C$ with $\Theta_T(T) = T + t$ is iterative and satisfies (F1), (F3) and (F4) at $\rho$. This is the map used in Section 19.3.

*Hint.* Steps 1 and 2 of the proof of Theorem 19.2.6, and the argument of Step 4 for $g \in F$. For (F3), given $\Lambda_1 > \rho$, take $c \in C$ with $|T - c| < \Lambda_1$ and $g = T - c$, for which $\Theta_{T, 1}(g) = 1$; unlike in Step 5, $g$ may be taken in $C(T)$.
