---
title: "Motivation: flows in characteristic 0 and why they fail in characteristic p"
nodes: []
sources: [HSDer, Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Motivation: flows in characteristic 0 and why they fail in characteristic p

Let $K$ be a field of characteristic $0$, complete for an absolute value $|\cdot|$, and let $D$ be a derivation of $K$ with $|Dg| \le C|g|$ for all $g$. Then the series
$$\exp(tD)(g) = \sum_{m \ge 0}\frac{D^m g}{m!}\,t^m$$
has coefficients bounded by $C^m|g|/|m!|$. If the residue field has characteristic $0$, then $|m!| = 1$ and the series converges when $t$ is replaced by any $\lambda \in K$ with $|\lambda| < C^{-1}$; if the residue field has characteristic $p$, the factor $|1/m!|$ grows at most like $|p|^{-m/(p-1)}$ and the series converges on a smaller disc. The Leibniz rule $D^m(gh)/m! = \sum_{i + j = m}(D^ig/i!)(D^jh/j!)$ says that $\exp(tD)$ is a ring homomorphism in $g$, and the binomial theorem gives the group law $\exp(sD)\exp(tD) = \exp((s + t)D)$. So a bounded derivation integrates to an action of a small disc of the additive group by automorphisms that move every element by less than its own size.

Resolution in characteristic $0$ uses this group in disguise. For a polynomial $f = y^d + a_{d-1}y^{d-1} + \dots + a_0$ with coefficients in a ring containing $\mathbb Q$, the Tschirnhausen substitution $y \mapsto y - a_{d-1}/d$ removes the term of degree $d - 1$. By Taylor's formula $f(y + \lambda) = \exp(\lambda\partial_y)f$, so the substitution is the time $-a_{d-1}/d$ flow of the vector field $\partial_y$, and the hypersurface $y = 0$ in the new coordinate is a hypersurface of maximal contact. In characteristic $p$ three things fail at once. The coefficient $1/m!$ is not defined for $m \ge p$. The operator $D^p$ is again a derivation, since $\binom{p}{i} = 0$ in $K$ for $0 < i < p$, so the truncated series $\sum_{m < p}D^mt^m/m!$ is not multiplicative. And the Tschirnhausen substitution divides by $d$, which may be divisible by $p$. The two examples below show these failures on explicit computations. They also show what survives: the substitution $g \mapsto g(\,\cdot + t)$ is a ring homomorphism in every characteristic.

**Example 18.1.1 (the truncated exponential is not a ring map).** Let $k$ be a field of characteristic $p$, $K = k(x)$ and $D = d/dx$, the $k$-linear derivation with $D(x) = 1$. The iterate $D^p$ is a derivation, because $D^p(gh) = \sum_{i=0}^p\binom pi D^igD^{p-i}h = gD^ph + hD^pg$. It vanishes on $k$ and on $x$, and a derivation that vanishes on generators of a field vanishes on the field (by the quotient rule). So $D^p = 0$ on $K$. On a monomial this is visible: $D^p(x^j) = j(j - 1)\cdots(j - p + 1)x^{j-p}$, and a product of $p$ consecutive integers is divisible by $p$.

The truncated exponential $E(g) = \sum_{m < p}D^m(g)t^m/m!$ is not multiplicative. On $x^{p-1}$ it gives $E(x^{p-1}) = \sum_{m < p}\binom{p-1}{m}x^{p-1-m}t^m = (x + t)^{p-1}$, and $E(x) = x + t$, so
$$E(x^{p-1})E(x) = (x + t)^p = x^p + t^p, \qquad E(x^p) = x^p,$$
since $D(x^p) = px^{p-1} = 0$. The two sides differ by $t^p$.

Now consider the substitution $\tau(g)(t) = g(x + t)$. For $g = a/b$ with $a, b \in k[x]$, $b \ne 0$, the series $b(x + t)$ has constant term $b \ne 0$, so it is a unit of $K[[t]]$, and $\tau(g) = a(x + t)/b(x + t)$ defines a ring homomorphism $\tau : K \to K[[t]]$ with constant term the identity. It sends $x^p$ to $(x + t)^p = x^p + t^p$. Write $\tau(g) = \sum_m D^{(m)}(g)t^m$. Then $D^{(1)} = D$, and $D^{(p)}(x^p) = 1$. No operator $P(D) = \sum_ic_iD^i$ with $c_i \in K$ agrees with $D^{(p)}$: since $D^p = 0$ we may take $i < p$; then $P(D)(1) = c_0$ and $P(D)(x^p) = c_0x^p$, while $D^{(p)}(1) = 0$ and $D^{(p)}(x^p) = 1$. So the coefficient of $t^p$ in $\tau$ records information that no polynomial in $D$ records.

For $p = 3$ the expansions $\tau(x^j) = \sum_m\binom jm x^{j-m}t^m$, with coefficients reduced modulo $3$, are
$$\begin{aligned} \tau(1) &= 1, & \tau(x) &= x + t,\\ \tau(x^2) &= x^2 + 2xt + t^2, & \tau(x^3) &= x^3 + t^3,\\ \tau(x^4) &= x^4 + x^3t + xt^3 + t^4, & \tau(x^5) &= x^5 + 2x^4t + x^3t^2 + x^2t^3 + 2xt^4 + t^5,\\ \tau(x^6) &= x^6 + 2x^3t^3 + t^6. \end{aligned}$$
For instance $\tau(x^5) = (x^3 + t^3)(x + t)^2$ and $\tau(x^6) = (x^3 + t^3)^2$. The coefficients that vanish are explained by Lucas' theorem: if $j = \sum_ej_ep^e$ and $m = \sum_em_ep^e$ are the expansions in base $p$, then
$$\binom jm \equiv \prod_e\binom{j_e}{m_e} \pmod p.$$
This follows by comparing coefficients of $t^m$ in $(1 + t)^j = \prod_e(1 + t^{p^e})^{j_e}$, an identity in $\mathbb F_p[t]$ because $(1 + t)^{p^e} = 1 + t^{p^e}$. Since $\tau$ is a ring map, $\tau(\tau(g)(s))$ computed coefficientwise equals $g(x + s + t)$, and comparing coefficients of $s^mt^l$ gives $D^{(l)}D^{(m)} = \binom{m + l}{m}D^{(m+l)}$ (Exercise 18.7.1). If no digit of $a$ and $b$ in base $p$ is nonzero for both, Lucas' theorem gives $\binom{a + b}{a} \equiv 1$, so $D^{(a)}D^{(b)} = D^{(a+b)}$; and for $j + 1 < p$ it gives $\binom{(j+1)p^e}{p^e} \equiv j + 1$, so $(D^{(p^e)})^{m_e} = m_e!\,D^{(m_ep^e)}$ for $m_e < p$, with $m_e! \ne 0$ in $k$. If $m = \sum_em_ep^e$ in base $p$, it follows that
$$D^{(m)} = \prod_e\frac{(D^{(p^e)})^{m_e}}{m_e!},$$
and the operators $D^{(p^e)}$, $e \ge 0$, generate all the $D^{(m)}$. In characteristic $0$ the single operator $D$ generates them, as $D^{(m)} = D^m/m!$; in characteristic $p$ one needs a new generator at every power of $p$.

Lean: $D^p = 0$ on $k(x)$ is `Singularity.RatFuncTranslation.iterate_derivY_eq_zero`, the truncated exponential is not multiplicative by `Singularity.RatFuncTranslation.truncExp_mul_ne`, and no operator $\sum_ic_iD^i$ agrees with $D^{(p)}$ by `Singularity.RatFuncTranslation.not_forall_sum_iterate_derivY_eq`. For an iterative Hasse-Schmidt map, $\theta_1^n = n!\,\theta_n$ is `Singularity.HasseSchmidtMap.IsIterative.iterate_coeff_one`. The table for $p = 3$ and Lucas' theorem are not in Lean.

**Figure 18.1.1 (Pascal's triangle modulo 3).** Rows $0$ to $27$ of Pascal's triangle, each entry $\binom jm$ drawn as a dot when it is nonzero modulo $3$ and left blank otherwise; the rows $j = 1, 3, 9, 27$ are marked. Row $j$ lists the coefficients of $D^{(m)}$ on $x^j$, $0 \le m \le j$. A marked row $j = 3^e$ has dots only at its two ends, because $\tau(x^{3^e}) = x^{3^e} + t^{3^e}$. By Lucas' theorem the picture is self-similar: rows $0$ to $8$ form a triangle $T$, and rows $9a$ to $9a + 8$ for $a = 0, 1, 2$ consist of copies of $T$ placed at the positions of the dots of row $a$, each multiplied by the corresponding entry of row $a$. The blank triangles between the copies are the coefficients killed by the characteristic.

**Example 18.1.2 (no Tschirnhausen translation in characteristic 2).** Let $k$ have characteristic $2$ and $f = y^2 + xy + x^3 \in k[x, y]$. For every $a \in k[[x]]$,
$$f(x, y + a) = (y + a)^2 + x(y + a) + x^3 = y^2 + xy + (a^2 + xa + x^3),$$
because the cross term $2ay$ vanishes. So no substitution $y \mapsto y + a(x)$ removes the term $xy$; the same holds for $y \mapsto uy + a$ with $u$ a unit, where the coefficient of $y$ becomes $ux \ne 0$. In characteristic different from $2$ the substitution $y \mapsto y - x/2$ gives $f(x, y - x/2) = y^2 - x^2/4 + x^3$, and then $y = 0$ is a curve of maximal contact. In characteristic $2$ the coefficient $1/d = 1/2$ is exactly what is missing: the linear term $xy$ equals $y\,\partial_yf$ and is invariant under all translations in $y$.

Lean: `Singularity.Tschirnhausen.coeff_one_cubic_comp_ne_zero`, with `Singularity.Tschirnhausen.cubic_comp_X_add_C`, `Singularity.Tschirnhausen.cubic_comp_X_sub_half` and `Singularity.Tschirnhausen.X_mul_derivative_cubic`.

The same phenomenon in higher dimension is much worse. For Narasimhan's threefold E5a, $z^2 + xy^3 + yw^3 + x^7w = 0$ in characteristic $2$, there is no term in $z$ of degree $1$ to remove, and still the locus of order $2$ lies in no regular hypersurface germ (Proposition 1.4.2): no change of coordinates of any kind produces a hypersurface of maximal contact. Chapter 24 returns to this example.

The two examples show what to keep and what to give up. The ring homomorphism $g \mapsto g(\,\cdot + t)$ exists in every characteristic, and its coefficients, the Hasse derivatives, carry the information that the powers of a derivation lose. What must be weakened is the exact group law, since at the points where the method needs a symmetry no exactly additive one is available, and, in Chapter 19, the convergence. The rest of the chapter makes this precise.
