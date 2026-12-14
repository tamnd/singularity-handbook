---
title: Examples
nodes: [SG0V10180N]
sources: [Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Examples

This section collects computations that later chapters quote. The first shows that a translation along a coordinate is not a flow, because its radius is attained. The second shows that the leading index of a flow can be any power of $p$. The third and fourth follow a Hasse-Schmidt map through an Artin-Schreier extension: the extension exists and is unique, but its radius can drop. The section ends with what the chapter says about the running examples.

**Example 18.5.1 (a tight translation).** Let $k$ be perfect, $K = k(x)$ with $v = \operatorname{ord}_x$ and $|x| = e^{-1}$, and let $\tau$ be the translation $\tau(g)(t) = g(x + t)$ of Example 18.1.1. On $x^{-1}$,
$$\tau(x^{-1}) = \frac1{x + t} = \sum_{m \ge 0}(-1)^mx^{-1-m}t^m, \qquad \tau_m(x^{-1}) = (-1)^mx^{-1-m},$$
so the condition $|\tau_m(x^{-1})|\Lambda^m \le |x^{-1}|$ of Definition 18.3.2 holds for all $m$ if and only if $\Lambda \le |x|$. So $r(\tau) \le |x|$. Conversely, $r(\tau) \ge |x|$. For a polynomial $f = \sum_ja_jx^j$ we have $\tau_m(f) = \sum_j\binom jma_jx^{j-m}$, and since $|\cdot|$ is the monomial absolute value on $k[x]$, $|\tau_m(f)|\,|x|^m \le \max_j|a_jx^j| = |f|$; that is, $\lVert\tau(f)\rVert_{|x|} = |f|$, the term $m = 0$ giving equality. For $g = f/f'$ with polynomials $f, f'$, the identity $\tau(g)\tau(f') = \tau(f)$ and the multiplicativity of the Gauss norm (property (ii) after Definition 18.3.1) give $\lVert\tau(g)\rVert_{|x|} = |f|/|f'| = |g|$. Hence $r(\tau) = |x|$. The radius is attained: $|\tau_1(x)|\,|x| = |x|$. So (F1) fails at $\Lambda = |x|$, and by Lemma 18.3.5 $\tau$ is not an approximate flow of any radius.

Lean: `Singularity.TightTranslation.radius_translation` and `Singularity.TightTranslation.not_isApproximateFlow`, for every field $k$.

The same computation applies to the translation along a coordinate $x_i$ of a monomial chart, for the monomial valuation in $x_1, \dots, x_n$: its radius is $|x_i|$ and it is attained on $x_i$. Such translations are exactly additive and are used as they are in Chapter 20; they are not flows in the sense of Definition 18.3.4. In transcendence degree $1$ every nontrivial valuation trivial on $k$ is Abhyankar, so Statement F, which concerns valuations that are thick and not Abhyankar, says nothing about $k(x)$. Such a valuation is thick when $k$ is F-finite (Proposition 18.4.5), and whether a function field of transcendence degree $1$ carries an approximate additive flow at all is not known: it is a case of [Question 19.3.6]{.unproved latex-cmd="hbwarn"}, which asks whether flows are absent at every thick point of corank $0$.

**Example 18.5.2 (Frobenius twist).** Let $\theta$ be the approximate additive flow of Example 18.3.9, of radius $e^{-1}$, and $\theta^{[p]}(g)(t) = \theta(g)(t^p)$. By Lemma 18.3.8(a), $\theta^{[p]}$ is an approximate additive flow of radius $e^{-1/p}$. Its coefficients are $\theta^{[p]}_{pm} = \theta_m$ and $\theta^{[p]}_j = 0$ for $p \nmid j$, so $\theta^{[p]}_1 = 0$ and $\theta^{[p]}_p = \theta_1 = \partial_y$. The leading index of Proposition 18.4.1 is $p$, and the leading coefficient is the same derivation $\partial_y$; the bound of Corollary 18.4.2 reads $|\partial_yg| < (e^{-1/p})^{-p}|g| = e|g|$, the bound of Example 18.4.8. Twisting $n$ times gives an approximate additive flow of radius $e^{-1/p^n}$ with leading index $p^n$. So the leading index of an iterative flow can be any power of $p$, and the derivation that a flow defines is its leading coefficient, not its first coefficient.

Lean: for every approximate flow with leading index $m_0$, the twist has leading index $pm_0$ and the same leading coefficient, `Singularity.IsApproximateFlow.leadingIndex_frobeniusTwist` and `Singularity.IsApproximateFlow.leadingDerivation_frobeniusTwist`, it is iterative when the flow is, `Singularity.IsApproximateFlow.isIterative_frobeniusTwist`, and the $e$-fold twist has leading index $p^em_0$, `Singularity.IsApproximateFlow.leadingIndex_iterateTwist`. For the translation of Example 18.3.9 these are `Singularity.CorankOne.leadingIndex_twist` and `Singularity.CorankOne.leadingIndex_iterateTwist`.

**Example 18.5.3 (lifting through an Artin-Schreier extension; the radius drops).** Let $K$ and $\theta$ be as in Example 18.3.9: $K = k(x, y)$ with $y = \sum_mx^{q_m}$ and $\theta(g)(t) = g(x, y + t)$, of radius $e^{-1}$. Put
$$h = \frac y{x^{p+1}}, \qquad v(h) = q_1 - p - 1 = -p - \frac1{\ell_1}.$$
Let $L = K(z)$ with $z^p - z = h$.

*The extension has degree $p$.* The exponents $1$ and $q_m = 1 - 1/\ell_m$ lie in the ring $\mathbb Z_{(p)}$ of rationals with denominator prime to $p$, so $K$ lies in the Hahn field $k((x^{\mathbb Z_{(p)}}))$, and the value group of $K$ is contained in $\mathbb Z_{(p)}$. If $c \in K$ satisfied $c^p - c = h$, then $v(c) < 0$, since otherwise $v(h) \ge 0$; so $v(c^p) < v(c)$ and $pv(c) = v(h)$. But $v(h)/p = -(p\ell_1 + 1)/(p\ell_1)$, and $p$ does not divide $p\ell_1 + 1$, so $v(h)/p \notin \mathbb Z_{(p)}$. Hence $Z^p - Z - h$ has no root in $K$, and by Theorem 3.6.2(a) it is irreducible: $[L : K] = p$.

*The size of $z$.* Extend $v$ to $L$ in any way. As above $v(z) < 0$ and $pv(z) = v(h)$, so $|z| = |h|^{1/p} = e^{1 + 1/(p\ell_1)} > 1$.

*The extension of $\theta$.* Here $\delta = \theta(h) - h = t/x^{p+1}$, since $\theta$ fixes $x$ and moves $y$ to $y + t$. By Proposition 18.5.4 below, $\theta$ extends uniquely to a Hasse-Schmidt map $\Theta$ of $L$, with
$$\Theta(z) = z + \Lambda, \qquad \Lambda = -\sum_{j \ge 0}\delta^{p^j} = -\sum_{j \ge 0}x^{-(p+1)p^j}t^{p^j}.$$
So $\Theta_{p^j}(z) = -x^{-(p+1)p^j}$, and $\Theta_m(z) = 0$ when $m \ge 1$ is not a power of $p$.

*The radius drops.* On $g = z$ the condition $|\Theta_{p^j}(z)|\,r^{p^j} \le |z|$ reads $e^{(p+1)p^j}r^{p^j} \le |z|$, that is,
$$r \le e^{-(p+1)}|z|^{1/p^j}.$$
Since $|z| > 1$, the right side decreases to $e^{-(p+1)}$ as $j \to \infty$, and it never equals $e^{-(p+1)}$. So $r(\Theta) \le e^{-(p+1)} < e^{-1} = r(\theta)$. The extension of an approximate additive flow along an Artin-Schreier extension is a Hasse-Schmidt map, but its radius can be much smaller, and the elements that force the drop are the new elements of large absolute value. Section 19.3 computes the exact radius (the example there on the radius in Example 18.5.3): $r(\Theta) = e^{-(p+1)}$, it is not attained, and $\Theta$ fails (F4), so it is an approximate flow but not an approximate additive flow.

The choice of $h$ matters. With $h = y/x^2$ one has $v(h)/p = -(\ell_1 + 1)/(p\ell_1)$, which lies in $\mathbb Z_{(p)}$ when $p$ divides $\ell_1 + 1$, and the argument above does not decide whether $Z^p - Z - h$ is irreducible. Any $h$ with $v(h) < 0$ and $v(h)/p \notin \mathbb Z_{(p)}$ works in the same way.

Lean: the example is proved for $h$ = `Singularity.CorankOne.asElement`, when no $\ell_m$ is zero in $k$. The degree is `Singularity.CorankOne.irreducible_asElement`, the size of $z$ is `Singularity.CorankOne.valuation_root_asElement`, the coefficients $\Theta_m(z)$ are `Singularity.HasseSchmidtMap.coeff_artinSchreierExtend_root` and `Singularity.HasseSchmidtMap.coeff_artinSchreierExtend_root_of_ne`, and the drop of the radius is `Singularity.CorankOne.radius_artinSchreierExtend_asElement`.

**Proposition 18.5.4 (Hasse-Schmidt maps through Artin-Schreier extensions).** Let $\theta$ be a Hasse-Schmidt map of a field $K$ of characteristic $p$, let $h \in K$ be such that $Z^p - Z - h$ is irreducible over $K$, and let $L = K(z)$ with $z^p - z = h$. Put $\delta = \theta(h) - h \in tK[[t]]$. Then the series
$$\Lambda = -\sum_{j \ge 0}\delta^{p^j}$$
converges $t$-adically and satisfies $\Lambda^p - \Lambda = \delta$, and $\theta$ has exactly one extension to a Hasse-Schmidt map $\Theta$ of $L$, given by $\Theta(z) = z + \Lambda$. For $\lambda \in L$ we have $\Theta(z) = z + \lambda t$ if and only if $\theta(h) = h - \lambda t + \lambda^pt^p$.

Node: SG0V10180N · Lean: `Singularity.HasseSchmidtMap.hasseSchmidt_extend_artinSchreier`

Lean: the existence and uniqueness, for $L = K[Z]/(Z^p - Z - h)$ without irreducibility. The equation $\Lambda^p - \Lambda = \delta$ is `Singularity.artinSchreierCorrection_pow_sub`, the formula $\Theta(z) = z + \Lambda$ is `Singularity.HasseSchmidtMap.artinSchreierExtend_root`, and the last claim is `Singularity.HasseSchmidtMap.artinSchreierExtend_root_eq_iff`.

*Proof.* Convergence and the equation. Since $\delta \in tK[[t]]$, the term $\delta^{p^j}$ lies in $t^{p^j}K[[t]]$, so the series converges $t$-adically, and $\Lambda \in tK[[t]]$. Raising to the $p$-th power is additive in characteristic $p$ and continuous for the $t$-adic topology, so $\Lambda^p = -\sum_{j \ge 1}\delta^{p^j}$ and $\Lambda^p - \Lambda = \delta$.

Existence. Let $\phi : K[Z] \to L[[t]]$ be the ring map that is $\theta$ on $K$, followed by the inclusion $K[[t]] \subseteq L[[t]]$, and sends $Z$ to $z + \Lambda$. Then
$$\phi(Z^p - Z - h) = (z + \Lambda)^p - (z + \Lambda) - \theta(h) = (z^p - z - h) + (\Lambda^p - \Lambda - \delta) = 0.$$
So $\phi$ factors through $K[Z]/(Z^p - Z - h) \cong L$ and gives a ring map $\Theta : L \to L[[t]]$. Its constant term is the identity, because it is the identity on $K$ and on $z$, and $\Lambda$ has no constant term. So $\Theta$ is a Hasse-Schmidt map of $L$ extending $\theta$.

Uniqueness. Let $\Theta'$ be another extension. Its constant term is the identity, so $\Theta'(z) = z + \Lambda'$ with $\Lambda' \in tL[[t]]$, and applying $\Theta'$ to $z^p - z = h$ gives $\Lambda'^p - \Lambda' = \theta(h) - h = \delta$. Then $\mu = \Lambda' - \Lambda$ satisfies $\mu^p = \mu$ and $\mu \in tL[[t]]$. If $\mu \ne 0$, let $t^d$, $d \ge 1$, be its lowest term; then $\mu^p$ has lowest term in degree $pd > d$, a contradiction. So $\mu = 0$, and $\Theta'$ agrees with $\Theta$ on $K$ and on $z$, hence on $L = K[z]$.

The last assertion. If $\Theta(z) = z + \lambda t$, then $\Lambda = \lambda t$, and $\delta = \Lambda^p - \Lambda = \lambda^pt^p - \lambda t$, that is, $\theta(h) = h - \lambda t + \lambda^pt^p$. Conversely, if $\theta(h) = h - \lambda t + \lambda^pt^p$, then $\Lambda' = \lambda t$ lies in $tL[[t]]$ and satisfies $\Lambda'^p - \Lambda' = \delta$, so $\Lambda' = \Lambda$ by the uniqueness step, and $\Theta(z) = z + \lambda t$. $\square$

In Example 18.5.3 the condition of the last assertion fails: $\theta(h) - h = t/x^{p+1}$ has no term in $t^p$, so $\Theta(z)$ is not linear in $t$, and the higher terms $\Theta_{p^j}(z)$ are what make the radius drop. Hasse-Schmidt maps extend uniquely along every finite separable extension (Exercise 18.7.11), by a Hensel argument in $L[[t]]$ of which the proof above is the case of an Artin-Schreier equation, where the solution can be written down. Along a purely inseparable extension no such statement holds: a Hasse-Schmidt map of $K$ need not extend to $K(h^{1/p})$, since $\theta(h)$ need not have a $p$-th root in $K(h^{1/p})[[t]]$.

### The running examples

E1, the cusp, and the base field $k(x)$ of E3 live in transcendence degree $1$. Every nontrivial valuation of such a function field, trivial on $k$, is Abhyankar and thick (Proposition 18.4.5), so Statement F says nothing about them, and the method does not use flows there. The companion E3' is a discrete valuation of $k(x, y)$ of the same kind as Example 18.4.6: it is not thick, since $\partial_y$ is unbounded (Example 2.6.3), and Chapter 17 handles it through an unbounded derivation. The monomial points of E2 and E4 are Abhyankar and thick (Example 18.4.7); their translations are exact and tight, as in Example 18.5.1. The links of the threefolds E5 and of E6 contain points of positive corank, and the corank one point of Example 18.3.9, normalized by $|xy| = e^{-1}$, is a point of the link of E6 off its skeleton (Exercise 18.7.12). It is thick (Example 18.4.8), and the translation along $y$ is a flow there.

The reader now has the objects of Statement F: Hasse-Schmidt maps, their radius, the axioms of an approximate additive flow, the bounded derivations a flow produces, and thickness, the hypothesis under which Statement F asks for a flow. At one point of corank one the flow is given by a formula. Chapter 19 states Statement F, proves the cases that are known, and explains where the general case is hard.
