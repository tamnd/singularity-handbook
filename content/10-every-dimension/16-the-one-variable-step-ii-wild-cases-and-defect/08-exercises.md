---
title: Exercises
nodes: []
sources: [Kuh10b, Kuh10]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Exercises

The exercises are of four kinds: checks of statements in the text, computations with the examples of the chapter, extensions, and research problems whose answer is not known to us. A hint follows each exercise. As in the text, $\nu = -\log\lvert\cdot\rvert$ is the additive valuation, $\wp(c) = c^p - c$, and in the examples over $k(x)$ or $E_0$ the field $k$ is algebraically closed and $\nu(x) = 1$ or $\nu(u) = 1$.

**Exercise 16.8.1 (check).** Let $\kappa$ be a perfect field of characteristic $p$, $K = \kappa((x))$, and $n \ge 1$ with $p \nmid n$. Show that $\tau^p - \tau = x^{-n}$ defines an extension $K(\tau)/K$ of degree $p$ that is totally ramified, and conclude that it has no defect.

*Hint.* A root has $\nu(\tau) = -n/p \notin \mathbb Z$, so the ramification index is at least $p$; compare with the fundamental equality of Section 4.4.

**Exercise 16.8.2 (extension).** Let $F$ be a henselian field with a valuation of rank one and $F(\vartheta)/F$ an Artin-Schreier defect extension. Kuhlmann [Kuh10b, Section 2] measures the distance of $\vartheta$ to $F$ as a cut in the divisible hull of the value group and calls the extension independent when this cut is determined by a convex subgroup. Show that in rank one his definition and Definition 16.1.1 agree: the extension is independent in his sense if and only if $\sup\nu(\vartheta - F) = 0$.

*Hint.* In rank one the only proper convex subgroup is $0$, and the corresponding cut is the one just below $0$. The set $\nu(\vartheta - F)$ is bounded above by $0$ (Section 16.1), so the cut it defines is that one exactly when the set is cofinal in the negative reals.

**Exercise 16.8.3 (computation).** Let $s = \sum_{j \ge 0}u^{\beta_j}$ be the element of Example 16.1.5, with $\beta_0 = -1/p$ and $\beta_{j+1} = (1 + \beta_j)/p$. Write out $\beta_0, \dots, \beta_3$, and show that the truncation $s_{<N} = \sum_{j < N}u^{\beta_j}$ satisfies
$$\nu(s - s_{<N}) = \beta_N = \frac1{p - 1} - \frac{2p - 1}{(p - 1)p^{N+1}}.$$
Check the case $N = 1$ against the value $\nu(s - \eta) = (p - 1)/p^2$ in Example 16.1.5.

*Hint.* $\beta_1 = (p - 1)/p^2$, $\beta_2 = (p^2 + p - 1)/p^3$, $\beta_3 = (p^3 + p^2 + p - 1)/p^4$. The map $\beta \mapsto (1 + \beta)/p$ has the fixed point $1/(p - 1)$ and divides the distance to it by $p$.

**Exercise 16.8.4 (computation).** Compute $\lambda_j$ (Remark 16.2.2) for all $j \ge 0$ for the four states of the worked example in Section 16.2. Show that $\lambda_j = \infty$ for $j \ge 1$ in E2; that $\lambda_j = 1 - p^{-j-1}$, attained, in Example 16.5.5; that $\lambda_j = \nu(g)$ for every $j$ in the independent state; and that
$$\lambda_j = 1 + \frac{1 - p^{-j}}{p - 1}$$
in the state $\mathrm D^\infty$, not attained, so that $\lambda_j$ increases strictly to $p/(p - 1)$ there. Which of the four sequences is eventually constant?

*Hint.* In Example 16.5.5, $\tau^{p^j} = \tau + \sum_{i < j}x^{-p^i}$, and only the term $x^{p^j}\tau$ of $U^{p^j}$ has exponents outside $\mathbb Z$. In $\mathrm D^\infty$, induction on $j$ gives $s^{p^j} = A_j + u^{e_j}s$ with $A_j \in k(u)$ and $e_j = (p^j - 1)/(p - 1)$; then argue as in step 5 of Example 16.6.5, using $\sup\nu(s - E_0) = 0$, not attained.

**Exercise 16.8.5 (check).** Prove Theorem 16.3.2 for $q = 1$ directly. Show that the $1$-adic expansion at $a$ is the Taylor expansion of $\psi$ at $a$, that the hypothesis on the roots of the $P_k$ is empty, and that the count is the Newton polygon count of Section 5.3 for $\psi(a + Z)$.

*Hint.* For $q = 1$ every $P_k$ is a constant, $b_0 = a$, and $X - a = Z$.

**Exercise 16.8.6 (computation).** Over $F = k(x)$ let $\psi = (Y^p - x)^2 + x^3Y$, $a = x$ and $q = p$. Find the $p$-adic expansion of $\psi$ at $a$, and show that Theorem 16.3.2 applies for every $r$ with $\nu(r) > 1/p$. Show that $m(\psi, x, r) = 2$ for $1/p < \nu(r) \le (3p + 1)/(2p^2)$ and $m(\psi, x, r) = 0$ for larger $\nu(r)$, and check this against the Newton polygon of $\psi(b_0 + Z)$: all $2p$ roots of $\psi$ lie at the same distance from $b_0 = x^{1/p}$. What is the MacLane degree at $\nu(r) = 1/p + 1/2$?

*Hint.* $P_2 = 1$, $P_1 = 0$ and $P_0 = x^3Y$, whose only root $0$ is at distance $\lvert x\rvert^{1/p}$ from $b_0$. Compare $\nu(P_0(b_0)) = 3 + 1/p$ with $2p\,\nu(r)$. The Newton polygon of $Z^{2p} + x^3Z + x^3b_0$ is a single segment. At $\nu(r) = 1/p + 1/2$ the degree is $0$, because $(3p + 1)/(2p^2) < 1/p + 1/2$ for every $p$.

**Exercise 16.8.7 (check).** Let $L = k(x, y)$ with the order valuation, $\nu(g) = \operatorname{ord}_{(x, y)}g$ for $g \in k[x, y]$. Show that it is the Gauss extension of the $x$-adic valuation of $k(x)$ to $k(x)(z)$, $z = y/x$, with $\gamma = 1$. Deduce from Proposition 16.4.5 that $C = 1$ is a thickness constant for the $p$-basis $x, z$, and check directly that it is also one for the $p$-basis $x, y$. Compute $\hat L$ and $[\hat L : \hat L^p]$, and compare with Proposition 16.4.3 for $r = 2$ and $s = 1$.

*Hint.* $g(x, xz) = \sum_{i, j}g_{ij}x^{i+j}z^j$. For the $p$-basis $x, y$ write $c^px^iy^j = c^px^{i+j}z^j$ and group the terms by $i + j$ modulo $p$, as in the worked example at the end of Section 16.4. The completion is $\kappa((x))$ with $\kappa = k(\bar z)$.

**Exercise 16.8.8 (extension).** In Example 16.4.4, show that the bounded derivations $L \to L$ are exactly the derivations $g(\partial_x + f'\partial_y)$ with $g \in L$ and $gf' \in L$. Conclude that $L$ has no nonzero bounded derivation when $f' \notin L$, and that $\partial_x + \partial_y$ is bounded when $f = x + h^p$ with $h \in x\mathbb F_p[[x]]$ transcendental over $k(x)$. Why does this not contradict Theorem 16.4.2?

*Hint.* A bounded derivation extends to a continuous derivation of $\hat L = k((x))$, which kills $k((x))^p$ and is therefore $g\,d/dx$ with $g = D(x)$. For the last question, form (vi) asks that every derivation be bounded.

**Exercise 16.8.9 (computation).** In Example 16.4.7 use the absolute $p$-basis $\lambda, x$ of $l$ and the derivations $d_\lambda = \lambda\,\partial/\partial\lambda$ and $d_x = x\,\partial/\partial x$ of $l$ dual to it, which are not $k_0$-linear. For $a = \lambda x$ and $a = \lambda + x$ compute $\operatorname{dist}(a, l^p)$ and $\max(\lvert d_\lambda a\rvert, \lvert d_xa\rvert)$, and show that they agree. Show that $\lvert\sum_{i, j < p}c_{ij}^p\lambda^ix^j\rvert = \max_{i, j}\lvert c_{ij}^p\lambda^ix^j\rvert$ for all $c_{ij} \in l$, and deduce from the proof of Theorem 16.4.6 that $\operatorname{dist}(a, l^p) = \max(\lvert d_\lambda a\rvert, \lvert d_xa\rvert)$ for every $a \in l$.

*Hint.* For $a = \lambda x$ both sides are $\lvert x\rvert$; for $a = \lambda + x$ both are $1$. For the equality, terms with different $j$ have values in different classes modulo $p$, and $1, \lambda, \dots, \lambda^{p-1}$ are linearly independent over $k_0^p = \mathbb F_p(\lambda^p)$.

**Exercise 16.8.10 (check).** This exercise examines the factor $2$ in the first measure entry $2\,\mathrm{pot} + [\,\lvert U\rvert = 1\,]$.

(a) Replace the first entry by $\pi + [\,\lvert U\rvert = 1\,]$, where $\pi$ is the potential. Let $(l, U)$ be a state with $\lvert U\rvert < 1$ and potential $\pi \ge 1$, and let $(l'', U'')$ be a unit start with potential $d''$ and $p\,d'' \le \pi$. Show that $d'' + 1 < \pi$ except exactly when $(\pi, d'') = (1, 0)$, or $p = 2$ and $(\pi, d'') = (2, 1)$. Show that with the factor $2$ the first entry always drops, as in Lemma 17.3.1(a).

(b) Let $(l, U)$ be in case W-out with Krasner pair $(a, j)$, $q = p^j$ and $F = l(a)$, and use the notation of Section 16.5: $c_0 \in F$, a chart $S$ of $F$ adapted to $(\psi, c_0, a)$, $u = U - c_0$, $a_0 = a - c_0^q$ and $\zeta = u^e/x^g$. Put $\alpha = a_0/x^{gq/e}$. Show that $\alpha \in F$, $\lvert\alpha\rvert = 1$ and $\lvert\zeta^{q/e} - \alpha\rvert < 1$. Conclude that the residue of $\zeta^{q/e}$ lies in $\kappa_F$, and that $\bar\zeta \in \kappa_F$ when $e = q$.

(c) In Step 4 of the proof in Section 17.3 the outside step is applied to the state $(F, U)$, whose potential $\pi_F = \mathrm{pot}(F, U, \psi)$ is at most $\pi$ and is a multiple of $q$ by Corollary 16.3.3(b). Show that the first exception in (a) forces $\pi_F = 0$, so that Theorem 15.2.3 applies to $(F, U)$ and no outside step is needed. Show that the second forces $\pi_F = q = e = 2$, so that by (b) the new state of the outline in Section 16.7 is not a unit start, provided that the residue field of the new base $l'$ contains $\kappa_F$. Conclude that the factor $2$ is a margin of safety: it makes the bookkeeping independent of this proviso, which the fourth claim after Statement 16.5.6 does not control.

*Hint.* (a) If $d'' \ge 1$, then $\pi \ge p\,d'' \ge 2d'' \ge d'' + 1$. (b) $\zeta^{q/e} = u^q/x^{gq/e}$, $\lvert x^{gq/e}\rvert = \lvert u\rvert^q = \lvert a_0\rvert$ by Lemma 16.5.1, and $u^q - a_0 = U^q - a$. (c) $e$ divides $q$ and $e \ge p$ by Lemma 16.5.2; if $\bar\zeta$ lifts to $c' \in l'$, then $\lvert\zeta - c'\rvert < 1$.

**Exercise 16.8.11 (computation).** Carry out Example 16.5.5 for $p = 2$ and $f = x + x^3 + g$, where $g \in x^4k[[x]]$ is chosen so that $f$ is transcendental over $k(x)$. Show that $m = 1$, $f_m = 1$, $x' = x/U$, $\zeta = U^2/x$ and $Z_0 = (1 + x')^{-1}$, that $\zeta_2 = (\zeta - Z_0)/x'^4$ has residue $1$, and that the chart is
$$R = k[x', \zeta_2]_{(x',\ \zeta_2 + 1)}, \qquad \psi(U) = x'^6\,\zeta(1 + x')\,\zeta_2.$$
Show that the chart depends on $f$ only through $m$ and $f_m$.

*Hint.* In characteristic $2$ signs disappear: $-f_m = 1$ and $1 - x' = 1 + x'$. Use step 9 of Example 16.5.5 with $p = 2$ and $m = 1$.

**Exercise 16.8.12 (computation).** In Example 16.5.5 replace $\psi$ by $\psi^2$. Find the $p$-adic expansion of $\psi^2$ at $a = x^{p-1}$: show that for $p = 2$ it has $P_2 = 1$, $P_1 = x^2$, $P_0 = x^3$, and for $p \ge 3$ it has $P_2 = 1$, $P_1 = -2x^{p-1}Y$, $P_0 = x^{2(p-1)}Y^2$. Show that the MacLane degree near $\delta$ is $2$, that $\mathrm{pot}(l, U, \psi^2) = 2p$, that the residual polynomial is $(1 - Z)^2$, and that the new potential is $0$.

*Hint.* For $p = 2$ the term $x^2Y^2$ has degree $2 = q$ and must be expanded once more: $x^2Y^2 = x^2(Y^2 - x) + x^3$. The reduced polynomial is $\psi'^2$, whose double zero $Z_0$ lies in $l'$; a zero in the base is never in the disc.

**Exercise 16.8.13 (extension).** Construct a state in case W-out whose residual polynomial has coefficients in a residue field larger than $k$. Let $K_0$ be an algebraic closure of $k(y)$ with the trivial absolute value, realize $l = k(x, y)$ inside the Puiseux series over $K_0$, so that $\lvert x\rvert = e^{-1}$ and $y$ carries the Gauss absolute value with $\gamma = 1$, let $f \in xk[[x]]$ be transcendental over $K_0(x)$, and put $U = x^{1/p}(y + f)$ and $\psi = Y^p - xy^p$. Show that $(l, U)$ is a state, that $(xy^p, 1)$ is a Krasner pair in case W-out with $c_0 = 0$, and that $\mathrm{pot} = p$. In the chart $S = (k[x, y]_{(x)}; x; \emptyset; y)$ compute $e$, $g$, $\zeta$ and the residual polynomial, and show that the exchanged field is $l' = k(U, y)$, that $\psi(U) = x(\zeta - y^p)$, and that the new potential is $0$.

*Hint.* $\zeta = U^p/x = y^p + f^p$, $\bar\zeta = \bar y^p$, and $\bar\psi'(Z) = 1 - \bar y^{-p}Z$ has coefficients in $\kappa_l = k(\bar y)$. The lift is $\psi' = Z - y^p$, whose zero lies in $l'$.

**Exercise 16.8.14 (check).** In Example 16.6.5 verify the two Newton polygons of Figure 16.6.1 and the value $\nu(u - \tau'_0) = 3 + \nu(\chi)$ of step 10. For $p = 2$ write $\psi' = U^2 + UY^2 + Y$, show that its zeros are
$$\tau'_0 = \sum_{n \ge 0}U^{3 \cdot 2^n - 1}, \qquad \tau'_\infty = U^{-1} + \tau'_0,$$
and check step 10 directly from $\psi'(u) = U(u - \tau'_0)(u - \tau'_\infty)$.

*Hint.* For $p = 2$ the small zero is the fixed point of $Y \mapsto U^2 + UY^2$; iterate from $Y = U^2$. The two zeros add up to $U^{-1}$.

**Exercise 16.8.15 (research).** In Example 16.6.5, decide whether $\mathrm{pot}(l', u, \psi')$ is $0$ or $1$.

(a) For $p = 2$ show that $\tau'_0$ lies in the henselization of $k(U) \subseteq l'$, and conclude that the new potential is $0$.

(b) For $p \ge 3$ decide whether the small zero $\tau'_0$ lies in $l'^h$, or compute $\sup\nu(u - k(w, U))$.

*Hint.* (a) $\psi'(U^2) = U^5$ and $\partial\psi'/\partial Y = 1$ in characteristic $2$, so Hensel's lemma applies; by Lemma 15.1.3(c) a zero in $l'^h$ never lies in $B_{l'}(u)$. (b) For $p \ge 3$ the zeros of value $1$ are not in the completion of $k(U)$, whose value group is $(1 - 1/p)\mathbb Z$; the question is whether $w$ helps.

**Exercise 16.8.16 (extension).** (a) Let $L = k(x)$ with the $x$-adic valuation, which is thick with constant $1$. Show that the arc extension of Example 16.4.4, $y \mapsto f$, is an extension of $L$ to $L(y)$ that is not thick, so that Proposition 16.4.5 fails for extensions that are not Gauss extensions. (b) Let $L(z)$ carry the Gauss absolute value with parameter $\gamma$. Show that if no power $\gamma^n$, $n \ge 1$, lies in $\lvert L^\times\rvert$, then $\operatorname{rr}(L(z)) = \operatorname{rr}(L) + 1$ and the residue field does not change, and that if $\gamma^n = \lvert g\rvert$ with $g \in L$ and $n \ge 1$ least, then the residue of $z^n/g$ is transcendental over $\kappa_L$ and the rational rank does not change. Conclude that a Gauss extension does not change the corank.

*Hint.* (a) Theorem 16.4.2(ii). (b) In the second case the residues of the elements $\sum_ig_iz^{ni}/g^i$ with $\lvert g_i\rvert \le 1$ are the polynomials in the residue of $z^n/g$.

**Exercise 16.8.17 (check).** Show that the Frobenius barycentre of Proposition 15.3.4 for the polynomial $\psi = Y^p - u^pY - u^{p-1}$ of Example 16.6.5 at a point $c$ is $(-1)^p\psi(c) + c^p = u^{p-1} + u^pc$, for every $p$ including $p = 2$.

*Hint.* For $m = p$ the barycentre is $e_p(\tau - c) + c^p$, and $e_p(\tau - c) = \prod_i(\tau_i - c) = (-1)^p\psi(c)$. For $p = 2$ use $2 = 0$.

**Exercise 16.8.18 (research).** Let $k_0$ be an F-finite field that is not perfect, and $l$ a valued function field over $k_0$. (a) Define thickness with an absolute $p$-basis of $l$ over $\mathbb F_p$, and prove the analogue of Theorem 16.4.6 for the logarithmic derivations dual to it. (b) Show that a divisorial valuation of $l$ is thick in this sense. (c) Is there a constant $C$ with $\operatorname{dist}(a, l^p) \le C\max_i\lvert d_i(a)\rvert$ for these derivations and all $a \in l$, without thickness? This is the absolute form of Question 16.4.9.

*Hint.* (a) The proof of Theorem 16.4.6 uses only the $p$-expansion. Exercise 16.8.9 is the case $l = k_0(x)$. (b) Follow the proof of Proposition 16.4.3, with $\operatorname{pdeg}\kappa = s + \operatorname{pdeg}k_0$ when $\kappa$ is finitely generated over $k_0$. Section 17.6 explains where the absolute derivations are needed.

**Exercise 16.8.19 (check).** Let $K$ be henselian of characteristic $p$ and $L = K(\theta)$ with $\wp(\theta) = a \in K$ a nontrivial Artin-Schreier extension. Show that if $L/K$ has defect, then $\nu(a - \wp(c)) < 0$ and $\nu(a - \wp(c)) \in p\Gamma$ for every $c \in K$, where $\Gamma$ is the value group of $K$.

*Hint.* Put $a' = a - \wp(c)$. If $\nu(a') > 0$, Hensel's lemma splits the extension; if $\nu(a') = 0$, either the residue extension has degree $p$ or $a'$ can be improved by a further $c$; if $\nu(a') < 0$ and $\nu(a') \notin p\Gamma$, the ramification index is $p$.

**Exercise 16.8.20 (computation).** Over $K = \mathbb F_p((t))$ let $a = t^{-p^2} + t^{-1}$. Reduce $a$ modulo $\wp(K)$ by subtracting $\wp(t^{-p})$ and then $\wp(t^{-1})$, and show that the remainder is $2t^{-1}$. Conclude that the extension defined by $\theta^p - \theta = a$ is trivial for $p = 2$ and totally ramified with ramification index $p$ for $p$ odd. Compare with Exercise 16.8.1.

*Hint.* $\wp(t^{-p}) = t^{-p^2} - t^{-p}$ and $\wp(t^{-1}) = t^{-p} - t^{-1}$.

**Exercise 16.8.21 (extension).** Let $K = k(x)$ with a nontrivial valuation that is trivial on the perfect field $k$. Show that the henselization $K^h$ is defectless, and conclude that $K^h$ has no Artin-Schreier defect extension. Compare with the argument before Example 16.1.2.

*Hint.* The valuation ring is the local ring of a closed point of the projective line, a localization of a finitely generated $k$-algebra and hence excellent; its completion is separable over it. Alternatively use the generalized stability theorem [Kuh10, Theorem 1.1].

**Exercise 16.8.22 (check).** Let $L$ be a valued field of characteristic $p$, $D$ a derivation of $L(\theta)$ that maps $L$ into $L$, and $\theta^p - \theta = a \in L$ with $\theta \notin L$. Show that $D\theta = -Da$. If $\lvert a\rvert > 1$, show that
$$\frac{\lvert D\theta\rvert}{\lvert\theta\rvert} = \frac{\lvert Da\rvert}{\lvert a\rvert}\,\lvert\theta\rvert^{p-1},$$
and explain why a bound $\lvert Dz\rvert \le B\lvert z\rvert$ on $L$ does not give a bound with the same constant on $L(\theta)$ by this formula alone.

*Hint.* Differentiate the equation: $p\theta^{p-1}D\theta = 0$. The factor $\lvert\theta\rvert^{p-1} = \lvert a\rvert^{(p-1)/p}$ is unbounded as $\lvert a\rvert$ grows.

**Exercise 16.8.23 (check).** In Example 16.4.4 write $f = \sum_{0 \le i < p}x^ig_i^p$ with $g_i \in k((x))$. Show that $y - \sum_ix^ig_i^p = 0$ is a nontrivial linear relation in $\hat L$ among the monomials $x^iy^j$, $0 \le i, j < p$, with coefficients in $\hat L^p$. Show that the monomials $x^i$, $0 \le i < p$, are linearly independent over $\hat L^p$, and use the relation to find, as in the proof of (v) implies (iii) in Theorem 16.4.2, an element of $L$ on which $\partial_y$ is large compared with its absolute value.

*Hint.* $g_i = \sum_mf_{pm+i}^{1/p}x^m$. Truncate the $g_i$ to polynomials, as in the elements $a_N$ of Example 16.4.4.

**Exercise 16.8.24 (extension).** Let $L$ be a valued function field over $k$ whose valuation is thick, and let $M/L$ be a finite separable extension to which the valuation of $L$ extends uniquely. Show that $M$, with this extension, is thick.

*Hint.* By uniqueness $\hat M = M \otimes_L\hat L$. Separability is preserved by base change, so $\hat M = M \otimes_L\hat L$ is separable over $M$ because $\hat L$ is separable over $L$; use Theorem 16.4.2(iv).
