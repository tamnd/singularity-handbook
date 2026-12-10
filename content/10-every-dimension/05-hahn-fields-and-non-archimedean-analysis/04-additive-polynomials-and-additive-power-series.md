---
title: Additive polynomials and additive power series
nodes: [SG0V10050M, SG0V10050N, SG0V10050P, SG0V10050Q, SG0V10050R]
sources: [Ore33, Gos96, Laz62]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Additive polynomials and additive power series

In characteristic $p$ the maps $z \mapsto z^p$ and $z \mapsto z^p - z$ respect addition, and so does every combination of Frobenius powers. Kernels of additive polynomials are finite $\mathbb F_p$-vector spaces; they take over the role that groups of roots of unity play in characteristic $0$. The Artin-Schreier map on discs is the local model of the wild one variable extensions of Part IV, and Chapter 18 uses Artin-Schreier extensions to test approximate flows. This section proves Ore's description of additive polynomials, computes the images of discs under additive polynomials and under convergent additive power series, and works out the Artin-Schreier map.

Throughout, $K$ is a field of characteristic $p$, and from Definition 5.4.3 on we work in $\hat\Omega$.

### Additive polynomials

**Definition 5.4.1 (additive polynomial, $p$-polynomial).** A polynomial $A \in K[T]$ is *additive* if $A(X + Y) = A(X) + A(Y)$ in $K[X, Y]$. A *$p$-polynomial* is a polynomial of the form $A = \sum_{i=0}^na_iT^{p^i}$ with $a_i \in K$; it is *separable* if $a_0 \ne 0$. The $p$-polynomials form a ring $K\{\tau\}$ under addition and composition, in which $\tau = T^p$ and the constant $a$ stands for $aT$; composition gives the rule $\tau \circ a = a^p\tau$.

Node: SG0V10050M · Lean: `Singularity.IsAdditivePoly`

Lean: `Singularity.IsAdditivePoly` and `Singularity.IsPPolynomial`. The ring $K\{\tau\}$ is `Singularity.pPolynomials`, with $\tau$ as `Singularity.pPolynomials.tau` and the rule $\tau a = a^p\tau$ as `Singularity.pPolynomials.tau_mul_const`.

A $p$-polynomial is additive because $(X + Y)^{p^i} = X^{p^i} + Y^{p^i}$, and it is $\mathbb F_p$-linear: $A(cX) = cA(X)$ for $c \in \mathbb F_p$, since $c^{p^i} = c$. Composition of additive polynomials is additive, and $K\{\tau\}$ is a noncommutative ring: $\tau \circ a = (aT)^p = a^pT^p$, while $a \circ \tau = aT^p$. The derivative of $A = \sum_ia_iT^{p^i}$ is the constant $a_0$. So a separable $p$-polynomial has no multiple roots.

*Example.* The Artin-Schreier polynomial $\wp(T) = T^p - T$ is a separable $p$-polynomial, $\wp = \tau - 1$ in $K\{\tau\}$. More generally, for $c \in K^\times$ we put $\wp_c(T) = T^p - c^{p-1}T = c^p\,\wp(T/c)$.

*Non-example.* In characteristic $3$ the polynomial $T^2$ is not additive: $(X + Y)^2 - X^2 - Y^2 = 2XY \ne 0$. Over a finite field the condition must be read as an identity of polynomials, not of functions: over $\mathbb F_p$ the polynomial $T^{p+1} - T^2$ vanishes at every point of $\mathbb F_p$, so it defines an additive function $\mathbb F_p \to \mathbb F_p$, but it is not a $p$-polynomial and not additive.

**Theorem 5.4.2 (Ore).** (a) A polynomial $A \in K[T]$ is additive if and only if it is a $p$-polynomial. If $K$ is infinite, $A$ is additive as soon as $A(x + y) = A(x) + A(y)$ for all $x, y \in K$.

(b) Let $A$ be a separable $p$-polynomial of degree $p^n$. Then its set of roots in an algebraic closure $\bar K$ is an $\mathbb F_p$-vector space $W$ of dimension $n$, and $A = a_n\prod_{w \in W}(T - w)$.

(c) Conversely, let $W \subseteq \bar K$ be a finite additive subgroup. Then $W$ is an $\mathbb F_p$-vector space, and $P_W = \prod_{w \in W}(T - w)$ is a separable $p$-polynomial of degree $\lvert W\rvert$. If $W$ lies in the separable closure $K^{\mathrm{sep}}$ of $K$ and is stable under $\operatorname{Gal}(K^{\mathrm{sep}}/K)$, then $P_W \in K[T]$.

Node: SG0V10050N · Lean: `Singularity.isAdditivePoly_iff_isPPolynomial`, `Singularity.prod_X_sub_C_mem_lifts`

Lean: part (a), `Singularity.isAdditivePoly_iff_isPPolynomial`, with the form over an infinite field `Singularity.isAdditivePoly_iff_eval_add`, part (b), `Singularity.IsPPolynomial.exists_submodule_eq_rootSet`, from `Singularity.IsPPolynomial.eq_C_mul_prod_roots`, and part (c), `Singularity.isAdditivePoly_prod_X_sub_C`, `Singularity.separable_prod_X_sub_C`, `Singularity.isPPolynomial_prod_X_sub_C` and, for the claim $P_W \in K[T]$, `Singularity.prod_X_sub_C_mem_lifts`. The polynomial $P_W$ is `Singularity.subspacePoly`, and it is the only monic separable additive polynomial of degree $\lvert W\rvert$ whose roots are $W$, `Singularity.existsUnique_subspacePoly`.

The theorem is due to Ore [Ore33]; a modern account is in [Gos96, Chapter 1]. The condition $W \subseteq K^{\mathrm{sep}}$ in (c) cannot be dropped. Over $K = \mathbb F_p(s)$ the group $W = \mathbb F_p\,s^{1/p}$ is fixed pointwise by every automorphism of $\bar K$ over $K$, but $P_W = T^p - s^{(p-1)/p}T$, by the formula $\prod_{c \in \mathbb F_p}(T - cu) = T^p - u^{p-1}T$ proved below, and $s^{(p-1)/p} \notin K$.

*Proof.* (a) Step 1: the binomial coefficients. Let $m \ge 1$ and let $p^e$ be the largest power of $p$ dividing $m$. In $\mathbb F_p[X]$ we have $(1 + X)^m = (1 + X^{p^e})^{m/p^e}$, whose coefficient of $X^{p^e}$ is $m/p^e \not\equiv 0 \pmod p$. So if $m$ is not a power of $p$, then $0 < p^e < m$ and $\binom m{p^e} \not\equiv 0 \pmod p$.

Step 2: additivity. Write $A = \sum_mc_mT^m$. Then $$A(X + Y) - A(X) - A(Y) = -c_0 + \sum_{m \ge 2}c_m\sum_{0 < j < m}\binom mjX^jY^{m-j},$$ and the monomials $X^jY^{m-j}$ are pairwise distinct. So $A$ is additive if and only if $c_0 = 0$ and $c_m\binom mj = 0$ in $K$ for all $0 < j < m$. By Step 1 this forces $c_m = 0$ unless $m$ is a power of $p$, and for $m = p^i$ all $\binom mj$ with $0 < j < m$ vanish modulo $p$. If $K$ is infinite and $A(x + y) = A(x) + A(y)$ for all $x, y \in K$, then the polynomial $A(X + Y) - A(X) - A(Y)$ vanishes on $K \times K$, hence is zero, because a nonzero polynomial in two variables over an infinite field does not vanish on $K \times K$.

(b) By additivity and $\mathbb F_p$-linearity, $W$ is an $\mathbb F_p$-subspace of $\bar K$. Since $A' = a_0 \ne 0$, $A$ has $p^n$ distinct roots, so $\lvert W\rvert = p^n$, $\dim_{\mathbb F_p}W = n$, and $A = a_n\prod_{w\in W}(T - w)$.

(c) A finite abelian group of exponent $p$ is an $\mathbb F_p$-vector space. We show by induction on $\dim W$ that $P_W$ is a separable $p$-polynomial. For $W = 0$, $P_W = T$. Otherwise write $W = W' \oplus \mathbb F_pw$ with $w \notin W'$, and suppose $P_{W'}$ is a $p$-polynomial. For $c \in \mathbb F_p$, additivity gives $P_{W'}(T - cw) = P_{W'}(T) - cu$ with $u = P_{W'}(w)$, and $u \ne 0$ because $w \notin W'$. Hence $$P_W(T) = \prod_{c \in \mathbb F_p}\prod_{w' \in W'}(T - cw - w') = \prod_{c\in\mathbb F_p}\bigl(P_{W'}(T) - cu\bigr) = \wp_u\bigl(P_{W'}(T)\bigr),$$ where we used $\prod_{c \in \mathbb F_p}(Z - cu) = u^p\prod_c(Z/u - c) = u^p\wp(Z/u) = Z^p - u^{p-1}Z$. So $P_W = \wp_u \circ P_{W'}$ is a composite of $p$-polynomials, hence a $p$-polynomial. It is separable because its roots are distinct. If $W \subseteq K^{\mathrm{sep}}$ is stable under $\operatorname{Gal}(K^{\mathrm{sep}}/K)$, the Galois group permutes the factors of $P_W$, so the coefficients of $P_W$ lie in $K^{\mathrm{sep}}$ and are Galois invariant, hence lie in $K$. $\square$

By (b) and (c), $W \mapsto P_W$ is a bijection between finite $\mathbb F_p$-subspaces of $\bar K$ and monic separable $p$-polynomials over $\bar K$; the inverse sends $A$ to its set of roots.

### Additive power series

**Definition 5.4.3 (additive power series).** An *additive power series* over $\hat\Omega$ is a formal series $S = \sum_{i \ge 0}a_iT^{p^i}$ with $a_i \in \hat\Omega$. It *converges on* $D(0, r)$, $r > 0$, if $\lvert a_i\rvert r^{p^i} \to 0$, and *on* $D^-(0, R)$ if it converges on $D(0, r)$ for every $r < R$. Its *radius function* is $\rho_S(r) = \max_i\lvert a_i\rvert r^{p^i}$, defined for those $r$ for which $S$ converges on $D(0, r)$. For a $p$-polynomial $A$, $\rho_A(r) = \max_i\lvert a_i\rvert r^{p^i}$ is defined for all $r > 0$.

Node: SG0V10050P · Lean: `Singularity.AdditiveSeries.ConvergesOn`

Lean: the definition, `Singularity.AdditiveSeries.ConvergesOn`, with $\rho_S$ as `Singularity.AdditiveSeries.radius` and $S(z)$ as `Singularity.AdditiveSeries.eval`; additivity and $\lvert S(z)\rvert \le \rho_S(\lvert z\rvert)$ are `Singularity.AdditiveSeries.ConvergesOn.eval_add` and `Singularity.AdditiveSeries.ConvergesOn.absVal_eval_le`. The convexity of $\log\rho_S$ in $\log r$ is `Singularity.AdditiveSeries.ConvergesOn.radius_rpow_mul_rpow_le`, and for $a_0 \ne 0$ the continuity and strict monotonicity of $\rho_S$ are `Singularity.AdditiveSeries.ConvergesOn.continuousOn_radius` and `Singularity.AdditiveSeries.ConvergesOn.radius_lt`.

If $S$ converges on $D(0, r)$ and $\lvert z\rvert \le r$, the terms $a_iz^{p^i}$ tend to $0$, so $S(z) = \sum_ia_iz^{p^i}$ converges in the complete field $\hat\Omega$ (Theorem 5.1.5(b)); the maximum defining $\rho_S(r)$ exists for the same reason. The partial sums are $p$-polynomials, so $S(z + w) = S(z) + S(w)$ and $S(cz) = cS(z)$ for $z, w \in D(0, r)$ and $c \in \mathbb F_p$, and $\lvert S(z)\rvert \le \rho_S(\lvert z\rvert)$. The function $\log\rho_S(r)$ is a convex, piecewise linear function of $\log r$ with slopes in $\{p^i\}$; the radii at which the slope changes are the *break radii* of $S$. If $a_0 \ne 0$, then $\rho_S$ is strictly increasing on the radii where $S$ converges, and it is continuous there: if $S$ converges on $D(0, r)$ and $0 < s_0 < r$, only finitely many $i$ have $\lvert a_i\rvert r^{p^i} \ge \lvert a_0\rvert s_0$, the other terms are smaller than $\lvert a_0\rvert s$ for all $s \in [s_0, r]$, and so on $[s_0, r]$ the function $\rho_S$ is the maximum of finitely many continuous functions.

*Example.* The series $\sum_{i \ge 0}t^iT^{p^i}$ converges on $D(0, 1)$, since $\lvert t^i\rvert 1^{p^i} = e^{-i} \to 0$, and on no larger closed disc: for $r > 1$, $e^{-i}r^{p^i} = \exp(p^i\log r - i) \to \infty$. For $r \le 1$ we have $e^{-i}r^{p^i} \le r$, with equality only for $i = 0$, so the radius function is $\rho(r) = r$ on $(0, 1]$ and there is no break radius in $(0, 1]$. By Theorem 5.4.5 below, the series maps $D(0, 1)$ bijectively onto $D(0, 1)$.

*Non-example.* The series $\sum_{i \ge 0}T^{p^i}$ converges on $D^-(0, 1)$ but not on $D(0, 1)$: its terms have $\lvert z^{p^i}\rvert = 1$ for $\lvert z\rvert = 1$. A statement about the image of $D(0, 1)$ makes no sense for it; image statements are for closed discs on which the series converges, that is, closed discs strictly inside the open disc of convergence when that disc is open.

**Theorem 5.4.4 (images of discs).** Let $A = \sum_{i=0}^na_iT^{p^i} \in \hat\Omega[T]$ be a separable $p$-polynomial and $r > 0$, and let $p^N$ be the largest $p^i$ with $\lvert a_i\rvert r^{p^i} = \rho_A(r)$.

(a) $A(D(0, r)) = D(0, \rho_A(r))$ and $A(D^-(0, r)) = D^-(0, \rho_A(r))$.

(b) The set $\ker A \cap D(0, r)$ has $p^N$ elements, and for every $c \in D(0, \rho_A(r))$ the solutions of $A(z) = c$ in $D(0, r)$ form a coset of $\ker A \cap D(0, r)$.

(c) If $\lvert a_0\rvert r > \lvert a_i\rvert r^{p^i}$ for all $i \ge 1$, then $\lvert A(z) - A(w)\rvert = \lvert a_0\rvert\lvert z - w\rvert$ for $z, w \in D(0, r)$, and $A$ maps $D(0, r)$ bijectively onto $D(0, \lvert a_0\rvert r)$.

Node: SG0V10050Q · Lean: `Singularity.IsPPolynomial.image_closedDisc`

Lean: (a) `Singularity.IsPPolynomial.image_closedDisc` and `Singularity.IsPPolynomial.image_openDisc`; (b) `Singularity.IsPPolynomial.ncard_zeros` and `Singularity.IsPPolynomial.exists_eq_image_add`; (c) `Singularity.IsPPolynomial.absVal_eval_sub_eval` and `Singularity.IsPPolynomial.bijOn_closedDisc`. That $\rho_A(r)$ is the Gauss norm $\lVert A\rVert_r$ is `Singularity.IsPPolynomial.gaussNorm_eq_radius`.

The nonzero roots of $A$ have absolute values equal to break radii of $\rho_A$: by Theorem 5.3.3(c), applied to the Newton polygon of $A$, whose vertices are among the points $(p^i, v(a_i))$, the absolute values of the roots are the radii $r$ at which two terms $\lvert a_i\rvert r^{p^i}$ of maximal size meet. The hypothesis of (c) says that $r$ is smaller than the first break radius. Lean proves the fact on the roots for any valuation, `Singularity.IsPPolynomial.exists_valuation_eq_of_eval_eq_zero`.

*Proof.* (a) The inclusions $\subseteq$ follow from $\lvert A(z)\rvert \le \max_i\lvert a_i\rvert\lvert z\rvert^{p^i} = \rho_A(\lvert z\rvert)$, since $\rho_A$ is increasing, and strictly increasing because $a_0 \ne 0$. Let $\lvert c\rvert \le \rho_A(r)$ and consider $A - c$, whose coefficient of index $0$ is $-c$ and whose coefficient of index $p^i$ is $a_i$. Then $\lVert A - c\rVert_r = \rho_A(r)$, attained at index $p^N \ge 1$ and at no larger index. So $I_r(A - c) = p^N$, and by Theorem 5.3.3(b), $A - c$ has $p^N$ roots, counted with multiplicity, in $D(0, r)$. In particular $c \in A(D(0, r))$. For open discs, $D^-(0, r)$ is the union of the $D(0, s)$ with $s < r$, and its image is the union of the $D(0, \rho_A(s))$, which is $D^-(0, \rho_A(r))$ because $\rho_A$ is continuous and strictly increasing.

(b) The polynomial $A - c$ has derivative $a_0 \ne 0$, so its $p^N$ roots in $D(0, r)$ are distinct. For $c = 0$ this says that $\ker A \cap D(0, r)$, a group because $D(0, r)$ is one, has $p^N$ elements. If $z_0 \in D(0, r)$ solves $A(z_0) = c$, the solutions in $D(0, r)$ are the $z_0 + w$ with $w \in \ker A \cap D(0, r)$.

(c) Let $u = z - w$, so $\lvert u\rvert \le r$ and $A(z) - A(w) = A(u)$. For $u \ne 0$ and $i \ge 1$, $$\frac{\lvert a_iu^{p^i}\rvert}{\lvert a_0u\rvert} = \frac{\lvert a_i\rvert}{\lvert a_0\rvert}\lvert u\rvert^{p^i-1} \le \frac{\lvert a_i\rvert r^{p^i}}{\lvert a_0\rvert r} < 1,$$ so the term $a_0u$ dominates and $\lvert A(u)\rvert = \lvert a_0\rvert\lvert u\rvert$. Hence $A$ is injective on $D(0, r)$, and by (a) its image is $D(0, \rho_A(r)) = D(0, \lvert a_0\rvert r)$. $\square$

**Theorem 5.4.5 (additive power series).** Let $S = \sum_{i \ge 0}a_iT^{p^i}$ converge on $D(0, r)$, with $a_0 \ne 0$, and let $p^N$ be the largest $p^i$ with $\lvert a_i\rvert r^{p^i} = \rho_S(r)$. Then:

(a) $S(D(0, r)) = D(0, \rho_S(r))$ and $S(D^-(0, r)) = D^-(0, \rho_S(r))$;

(b) the zeros of $S$ in $D(0, r)$ form an $\mathbb F_p$-vector space of $p^N$ elements, and for $c \in D(0, \rho_S(r))$ the solutions of $S(z) = c$ in $D(0, r)$ form a coset of it.

Node: SG0V10050R · Lean: `Singularity.AdditiveSeries.ConvergesOn.image_closedDisc`

Lean: the images, `Singularity.AdditiveSeries.ConvergesOn.image_closedDisc` and `Singularity.AdditiveSeries.ConvergesOn.image_openDisc`; the zeros, `Singularity.AdditiveSeries.ConvergesOn.exists_addSubgroup` and `Singularity.AdditiveSeries.ConvergesOn.ncard_zeros`; the cosets, `Singularity.AdditiveSeries.ConvergesOn.exists_eq_image_add`.

For the zeros of general power series over a complete algebraically closed field, the theory of Lazard [Laz62] gives the count by Newton polygons. Here only the additive case is needed, and we reduce it to Theorem 5.4.4 by truncating the series and correcting the truncation error on a small disc where the linear term dominates.

*Proof.* Step 1: a small disc on which $S$ is a dilation. Put $\rho = \rho_S(r)$, and fix $s$ with $0 < s \le r$ and $\lambda = \rho s^{p-1}/(r^p\lvert a_0\rvert) < 1$. Let $H = S - a_0T = \sum_{i \ge 1}a_iT^{p^i}$. For $\lvert u\rvert \le s$ and $i \ge 1$, $$\lvert a_iu^{p^i}\rvert = \lvert a_i\rvert r^{p^i}\Bigl(\frac{\lvert u\rvert}{r}\Bigr)^{p^i} \le \rho\Bigl(\frac{\lvert u\rvert}{r}\Bigr)^p = \frac{\rho\lvert u\rvert^{p-1}}{r^p}\lvert u\rvert \le \lambda\lvert a_0\rvert\lvert u\rvert.$$ So $\lvert H(u)\rvert \le \lambda\lvert a_0\rvert\lvert u\rvert$, and $\lvert S(u)\rvert = \lvert a_0\rvert\lvert u\rvert$ on $D(0, s)$. By additivity, $S$ is injective on $D(0, s)$. It maps $D(0, s)$ onto $D(0, \lvert a_0\rvert s)$: given $d$ with $\lvert d\rvert \le \lvert a_0\rvert s$, the map $\Psi(u) = (d - H(u))/a_0$ sends $D(0, s)$ into itself, since $\lvert d/a_0\rvert \le s$ and $\lvert H(u)/a_0\rvert \le \lambda\lvert u\rvert$, and $$\lvert\Psi(u) - \Psi(u')\rvert = \lvert H(u - u')\rvert/\lvert a_0\rvert \le \lambda\lvert u - u'\rvert.$$ The disc $D(0, s)$ is complete, so $\Psi$ has a fixed point $u$, and then $a_0u + H(u) = d$, that is, $S(u) = d$. The same estimates hold for every truncation $A_M = \sum_{i \le M}a_iT^{p^i}$, $M \ge 0$, whose coefficients are among those of $S$: $A_M$ maps $D(0, s)$ bijectively onto $D(0, \lvert a_0\rvert s)$.

Step 2: truncation. Put $\varepsilon = \lvert a_0\rvert s > 0$ and choose $M \ge N$ with $\lvert a_i\rvert r^{p^i} \le \varepsilon$ for all $i > M$. Then $G = S - A_M = \sum_{i > M}a_iT^{p^i}$ satisfies $\lvert G(z)\rvert \le \varepsilon$ for $\lvert z\rvert \le r$. The $p$-polynomial $A_M$ is separable, $\rho_{A_M}(r) = \rho$, and the largest $p^i \le p^M$ with $\lvert a_i\rvert r^{p^i} = \rho$ is $p^N$.

Step 3: (a). The inclusions $\subseteq$ hold because $\lvert S(z)\rvert \le \rho_S(\lvert z\rvert)$ and $\rho_S$ is increasing. Let $\lvert c\rvert \le \rho$. By Theorem 5.4.4(a) there is $z_0 \in D(0, r)$ with $A_M(z_0) = c$. Then $d = c - S(z_0) = -G(z_0)$ has $\lvert d\rvert \le \varepsilon = \lvert a_0\rvert s$, and Step 1 gives $u \in D(0, s)$ with $S(u) = d$. The point $z = z_0 + u$ lies in $D(0, r)$, and $S(z) = S(z_0) + S(u) = c$. The statement for open discs follows as in Theorem 5.4.4, since $\rho_S$ is continuous and strictly increasing.

Step 4: (b). Let $Z_S$ and $Z_M$ be the sets of zeros of $S$ and of $A_M$ in $D(0, r)$; they are $\mathbb F_p$-subspaces, and $\lvert Z_M\rvert = p^N$ by Theorem 5.4.4(b) and Step 2. Each coset $z + D(0, s)$ contains at most one element of $Z_S$: if $z, z' \in Z_S$ and $\lvert z - z'\rvert \le s$, then $S(z - z') = 0$, and $z = z'$ by the injectivity of Step 1. The same holds for $Z_M$. Let $w \in Z_M$. Then $\lvert S(w)\rvert = \lvert G(w)\rvert \le \lvert a_0\rvert s$, so there is $u \in D(0, s)$ with $S(u) = -S(w)$, and $w + u \in Z_S$ lies in the coset $w + D(0, s)$. Symmetrically, for $z \in Z_S$, $\lvert A_M(z)\rvert = \lvert G(z)\rvert \le \lvert a_0\rvert s$, Step 1 for $A_M$ gives $u \in D(0, s)$ with $A_M(u) = -A_M(z)$, and $z + u \in Z_M$. So the cosets of $D(0, s)$ that meet $Z_S$ are exactly those that meet $Z_M$, each meets each set in one point, and $\lvert Z_S\rvert = \lvert Z_M\rvert = p^N$. The statement about solutions of $S(z) = c$ follows from additivity as in Theorem 5.4.4(b). $\square$

### The Artin-Schreier map on discs

**Example 5.4.6 ($\wp$ on discs).** Let $\wp(T) = T^p - T$, so $a_0 = -1$, $a_1 = 1$, and $$\rho_\wp(r) = \max(r, r^p).$$ The graph of $\log\rho_\wp(r)$ against $\log r$ is a broken line through the origin, of slope $1$ for $\log r < 0$ and of slope $p$ for $\log r > 0$, with its only break at $r = 1$. This is the absolute value of the nonzero elements of $\ker\wp = \mathbb F_p$.

*Small discs.* For $r < 1$ we have $\lvert a_0\rvert r = r > r^p$, and Theorem 5.4.4(c) shows that $\wp$ maps $D(0, r)$ bijectively and isometrically onto itself: $\lvert\wp(a) - \wp(b)\rvert = \lvert a - b\rvert$ for $\lvert a\rvert, \lvert b\rvert \le r$. Taking the union over $r < 1$, every $c$ with $\lvert c\rvert < 1$ has exactly one preimage under $\wp$ in $D^-(0, 1)$, of the same absolute value. This is Hensel's lemma for Artin-Schreier equations. If $z$ is this preimage, the other preimages are the $z + j$ with $j \in \mathbb F_p^\times$, of absolute value $1$.

*Large discs.* For $r \ge 1$ we have $\rho_\wp(r) = r^p$, attained at index $p$, so by Theorem 5.4.4 the map $\wp$ sends $D(0, r)$ onto $D(0, r^p)$, and each fibre in $D(0, r)$ is a coset of $\mathbb F_p$, with $p$ elements. If $\lvert c\rvert > 1$, every solution of $\wp(z) = c$ has $\lvert z\rvert = \lvert c\rvert^{1/p}$: it lies in $D(0, \lvert c\rvert^{1/p})$ by the fibre count, and if $\lvert z\rvert < \lvert c\rvert^{1/p}$ then $\lvert\wp(z)\rvert \le \rho_\wp(\lvert z\rvert) < \lvert c\rvert$.

*E3.* For $c = x^{-1} = t^{-1}$ we have $\lvert c\rvert = e$, so the solutions $\vartheta + j$ of $\vartheta^p - \vartheta = x^{-1}$ all have absolute value $e^{1/p}$, in agreement with the Newton polygon of Example 5.3.8. They form one fibre of $\wp$ on $D(0, e^{1/p})$, a coset of $\mathbb F_p$, and the open discs $D^-(\vartheta + j, 1)$ are pairwise disjoint.

*A dilated Artin-Schreier map.* For $a \in \hat\Omega^\times$ let $A = \wp_a = T^p - a^{p-1}T = a^p\wp(T/a)$. Its kernel is $a\mathbb F_p$, and all its nonzero roots have absolute value $\lvert a\rvert$. Here $\rho_A(r) = \max(\lvert a\rvert^{p-1}r, r^p)$, and the two terms meet where $r^{p-1} = \lvert a\rvert^{p-1}$, so the break radius is $\lvert a\rvert$. For $r < \lvert a\rvert$, $A$ maps $D(0, r)$ bijectively onto $D(0, \lvert a\rvert^{p-1}r)$ and multiplies distances by $\lvert a\rvert^{p-1}$; for $r \ge \lvert a\rvert$ it maps $D(0, r)$ onto $D(0, r^p)$, $p$ to $1$. Since $\hat\Omega$ is algebraically closed, the formula $P_W = \wp_u \circ P_{W'}$ in the proof of Theorem 5.4.2 shows that every separable $p$-polynomial over $\hat\Omega$ is a nonzero constant times a composite of such dilated Artin-Schreier maps.

### What has been reached

Additive polynomials are exactly the $p$-polynomials, their kernels are the finite $\mathbb F_p$-subspaces of the algebraic closure, and a separable additive polynomial or a convergent additive power series maps each closed disc around $0$ onto the closed disc whose radius is given by the radius function, with fibres that are cosets of a kernel of known size. Below the first break radius the map is a dilation. For the Artin-Schreier map the break is at $1$: below it $\wp$ is an isometry, and above it $\wp$ is $p$ to $1$ and raises absolute values to the power $p$. Chapter 16 uses the Artin-Schreier picture for the wild cases of the step in one variable.
