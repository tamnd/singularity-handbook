---
title: Exercises
nodes: []
sources: [Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Exercises

The exercises are of three kinds: checks of statements in the text, computations with the examples of the chapter, and extensions. A hint follows each exercise. Unless we say otherwise, $k$ is perfect, $\hat\Omega$ is the field of Definition 20.2.1, $a$ is a Gauss tuple of radius $1$ over the field in question, and E4 is the subfield $K = k(x, y)$ with $x = t$ and $y = t^{\sqrt2}$, with the charts $C = (k[x, y]_{(x, y)};\ x, y;\ ;\ )$, $C' = (k[x, y/x]_{(x, y/x)};\ y/x, x;\ ;\ )$ and $C''$, with monomial coordinates $z''_1 = y/x$ and $z''_2 = x^2/y$, of Worked example 20.3.5.

**Exercise 20.6.1 (check).** At E4, write each of the elements $x$, $y$, $xy$, $x^2/y$, $y^2/x$, $y^2/x^3$ and $x^2y$ as a Laurent monomial in the coordinates $z'_1 = y/x$ and $z'_2 = x$ of $C'$, and decide which of them are adapted monomials of $C'$. Check the answer for $x^2y$ against Lemma 20.3.3 (a).

*Hint.* Use $x = z'_2$ and $y = z'_1z'_2$, and the remark after Definition 20.1.4: a monomial $ez'^m$ is adapted exactly when $m = 0$, or all $m_i \ge 1$, or $|ez'^m| > 1$. Exactly two of the seven fail.

**Exercise 20.6.2 (computation).** Let $\omega \in \kappa$ be transcendental over $k$, and let $L = k(x, y, w)$ with $x = t$, $y = t^{\sqrt3}$ and $w = \omega$. Show that $|P(x, y, w)| = \max\{e^{-(i + j\sqrt3)} : P_{ij} \ne 0\}$ for $P = \sum_{i,j}P_{ij}(W)X^iY^j$ with $P_{ij} \in k[W]$, that the centre of the affine model $k[x, y, w]$ is $(x, y)$, and that $(R;\ x, y;\ ;\ w)$ with $R = k[x, y, w]_{(x, y)}$ is a monomial chart. Deduce $\operatorname{rr}(L) = 2$, $s(L) = 1$ and $\operatorname{cork}(L) = 0$. Show that $k[x, y, w]_{(x, y, w)}$ is not the local ring at the centre of any affine model of $L$.

*Hint.* The coefficient of $t^{i + j\sqrt3}$ in $P(x, y, w)$ is $P_{ij}(\omega)$, which is not $0$ when $P_{ij} \ne 0$, and distinct pairs $(i, j)$ give distinct exponents. For the last part, the maximal ideal of a ring $R_A$ consists of elements of absolute value less than $1$, while $w$ lies in the maximal ideal of $k[x, y, w]_{(x, y, w)}$.

**Exercise 20.6.3 (check).** In the non-example after Definition 20.1.4, with $L = k(s, t)$ and $A = k[s, t, t^2/s]$, let $C'$ be the toric refinement of $(k[s, t]_{(s, t)};\ s, t;\ ;\ )$ with coordinates $z'_1 = t/s$ and $z'_2 = s$. Show that $C'$ has monomial denominators over $A$, and that $t$ and $t^2/s$ are adapted monomials of $C'$. Compare with Exercise 13.7.5.

*Hint.* The chart is that of the examples after Definition 20.3.2 with $(x, y)$ renamed $(s, t)$. Write $t^2/s$ in the coordinates $z'$ to get $A \subseteq R'$, and use Lemma 20.3.3 (a) for the denominators.

**Exercise 20.6.4 (computation).** Let $L = k(x)$ with $x = t$, and let $\sigma = (k[x]_{(x)};\ ;\ x;\ )$, in which $x$ is a non-monomial coordinate. Show that $\sigma$ is a regular local chart of $L$, that the translation along $x$ is $\alpha(f)(X) = f(x + X)$, and that $r(\alpha) = |x|$, with $\alpha$ tight at $|x|$. Show that in the monomial chart $(k[x]_{(x)};\ x;\ ;\ )$ the translation along $x$ has radius $1$.

*Hint.* For $f = \sum_if_ix^i$, $\operatorname{coeff}_e\alpha(f) = \sum_i\binom ief_ix^{i - e}$. Use Lemma 20.1.9 (b) with $D = k[x]$ for the lower bound and Lemma 20.1.9 (a) for the upper bound. This is Example 18.5.1 in the language of charts.

**Exercise 20.6.5 (extension).** Let $F \subseteq \hat\Omega$ be a field, with the restricted absolute value, and let $\bar F$ be its closure in $\hat\Omega$. Show that $\bar F$ is henselian, and that the image of the unique $F$-embedding of the henselization of Definition 4.5.1 into $\bar F$ that respects the valuations is the field $F^h$ of Definition 20.2.5 (a). So $F^h$ is a henselization of $F$ in the sense of Section 4.5.

*Hint.* A field complete for an absolute value is henselian (the example after Definition 4.5.1). Call the image $H$; it lies in $F^h$. For the converse, let $\vartheta \in F^h$ and compare the conjugates of $\vartheta$ over $H$ with a sequence in $F$ converging to $\vartheta$, using that the automorphisms of a normal extension of the henselian field $H$ are isometric.

**Exercise 20.6.6 (computation).** Let $L = k(x)$ with $x = t$, let $r \in \mathbb R$, $\lambda \in \kappa^\times$ and $b = \lambda t^r$. Show: (a) if $\lambda$ is transcendental over $k$, then $b$ is a Gauss element of radius $e^{-r}$ over $L$; (b) if $r$ is irrational, the same holds for every $\lambda \in \kappa^\times$; (c) if $r$ is rational and $\lambda$ is algebraic over $k$, then $b$ is algebraic over $L$ and is not a Gauss element. Apply (a) to the element $\omega t^{1/2}$ after Lemma 20.2.9, and compare with the two cases of Lemma 20.2.9 (a).

*Hint.* After clearing denominators the coefficients of $P$ lie in $k[x]$. Collect the terms of $P(b)$ by their exponents $i + rd$ and use that a given exponent occurs for at most one $i$ for each $d$.

**Exercise 20.6.7 (computation).** Let $C$ be a monomial chart of a valued function field $L$, and let $C'$ be a toric refinement of $C$ with $w' = w$ and exponent matrix $M$. Show that $\operatorname{logJac}(C, C') = \pm\det M = \pm1$. Compute it for the refinement $C'_0$ of Step 4 of Worked example 20.4.6 and for $C'$ at E4. Show that the chart of the last example after Definition 20.1.6, with $|\operatorname{logJac}| = |y|$, is not a toric refinement of $(k[x, y]_{(x, y)};\ x;\ y;\ )$.

*Hint.* Order the coordinates as $z$, $y$, $w$. The entries $D'_j(z_i)/z_i$ are the $M_{ij}$, and the coordinates $y$ and $w$ are coordinates of both charts. For the last part, a toric refinement of a chart with one monomial coordinate has $M = (1)$.

**Exercise 20.6.8 (check).** At E4, let $g_1$ be the torus flow of Worked example 20.3.5 with $g_1(x) = x(1 + a_1)$ and $g_1(y) = y$. Compute the moves $Q_1$, $Q_2$ and $Q_3$ of Definition 20.2.7 (d) on $x$ and $y$, check directly that $g_1$ has the group law with constant $e_1 = (1, 0)$, and show that it does not have the group law with constant $0$. Explain why this does not contradict Lemma 20.2.8 (b).

*Hint.* $Q_2(x) = x(1 + a'_1)(1 + a''_1)$. With the constant $0$, $Q_3(x) = x(1 + a'_1 + a''_1)$, and $|a'_1a''_1| = 1$ because $(a', a'')$ is a Gauss tuple of radius $1$. Compute $|g_1(x) - x|$.

**Exercise 20.6.9 (computation).** At E4, let $g$ be the generic flow that fixes $y$ and $a$ and sends $x$ to $x + y^2$, constructed as in Remark 20.3.4 with $C' = C$ and $m = 2$. (a) Show that $2\sqrt2 - 1 \notin \mathbb N + \mathbb N\sqrt2$, and follow Step 4 of Remark 20.3.4 to see that $g(x)/x \notin H(C, a)$. (b) Compute $g^{\pm1}(z'_j)/z'_j$ for the coordinates of $C'$, and show that $g$ is stable at $C'$. (c) Write $y^2/x$ in the coordinates of $C''$, and show that $g$ is stable at $C''$.

*Hint.* For (b), $y^2/x = z'^2_1z'_2$ lies in $\mathfrak m_{R'}$, and Lemma 20.3.3 (c) applies as in Step 3 of Worked example 20.3.5. For (c), use $x = z''_1z''_2$ and $y = z''^2_1z''_2$.

**Exercise 20.6.10 (computation).** At E4, find a toric refinement of $C$ in which $x$, $y$ and $x^2/y$ are all adapted monomials, and show that neither $C'$ nor $C''$ is one.

*Hint.* Try $z'_1 = y/x$ and $z'_2 = x^3/y^2$, and check that $|x^3/y^2| < 1$. Express $x$, $y$ and $x^2/y$ in these coordinates and compute the determinant of the exponent matrix. In $C''$, $x^2/y = z''_2$.

**Exercise 20.6.11 (computation).** In Steps 5 and 6 of Worked example 20.4.6, verify the identities $z(xyu)^{\ell - 1} = x^\ell y^{\ell - 2}u^{\ell - 1}$, $v(xyu)^{\ell - 1} = y^{2\ell - 2}u^\ell$ and $w(xyu)^{\ell - 1} = \frac1\ell x^{\ell - 1}u^{\ell - 2}(y^\ell - x^{\ell - 1})$. Then let $p \ne 2$, so that $\ell = 2$, write $z$, $\varepsilon$, $v$ and $w$ as rational functions of $x$, $y$ and $u$, and show that $\operatorname{coeff}_e\beta_u(w) = (-1)^{e+1}v^{e - 1}/(2\varepsilon^e)$ for $e \ge 2$.

*Hint.* For $\ell = 2$, $z = x/y$, $\varepsilon = y^2/x$, $v = uy/x$ and $w = (y^2 - x)/(2uy)$, and $\beta_u(w) = \varepsilon(1 + qX)/(2v) - 1/(2v(1 + qX))$ with $q = v/\varepsilon$.

**Exercise 20.6.12 (computation).** In Worked example 20.4.6 let $p \ge 7$, so that $\ell_1, \ell_2, \ell_3 = 2, 3, 5$ and $q_1, q_2, q_3 = 1/2, 2/3, 4/5$, and suppose that $\operatorname{cap}(\alpha)$ and $\gamma$ allow a radius $c$ at level $2$, that is, with $2/3 < \vartheta < 4/5$. Put
$$\varepsilon = \frac{y^2}{x}, \qquad \eta = \frac{\varepsilon - 1}{2}, \qquad \varepsilon_2 = \frac{\eta^3y}{x}, \qquad v_2 = \frac{u}{\eta^4}, \qquad w_2 = \frac{\varepsilon_2 - 1}{3v_2}.$$
Show that $|\eta| = e^{-1/6}$, $|\varepsilon_2 - 1| = e^{-2/15}$, $|v_2| = e^{-(\vartheta - 2/3)}$ and $|w_2| = e^{\vartheta - 4/5}$, and that $C_2 = (k[\eta, v_2, w_2]_{(\eta, v_2, w_2)};\ \eta, v_2;\ w_2;\ )$ is a monomial chart of $K(u)$ with monomial denominators over $A[u]$, at which $\beta_u$ is integral and visible and $\theta_1$ is stable. Find a toric refinement of $C_2$ in which $x$ and $u$ are adapted monomials.

*Hint.* Write $y = x^{1/2}(1 + \delta)$, so that $\eta = \delta(1 + \delta/2)$ and $\varepsilon_2 = (\delta/t^{1/6})^3(1 + \delta/2)^3(1 + \delta)$. The inverse formulas are $x = \varepsilon\eta^6/\varepsilon_2^2$, $y = \varepsilon\eta^3/\varepsilon_2$ and $u = v_2\eta^4$, with $\varepsilon = 1 + 2\eta$ and $\varepsilon_2 = 1 + 3v_2w_2$. For the translation, $\beta_u(y) = y(1 + qX)$ with $q = u/y$, and $\beta_u(\eta) = \eta\rho$ for a polynomial $\rho$ of degree $2$ in $X$ with constant term $1$. For the refinement, imitate Step 7 with $\varphi = \vartheta - 2/3$ and $6\varphi$ in place of $\ell\varphi$.

**Exercise 20.6.13 (check).** Let $D = k[x]_{(x)}$ with $x = t$. Show that $\vartheta = -\sum_{i \ge 0}x^{p^i}$ is a Hensel root over $D$ of $G = Z^p - Z - x$, that the roots of $G$ are the elements $\vartheta + c$ with $c \in \mathbb F_p$ and are all Hensel roots over $D$, and that $\vartheta \notin k(x)$. Conclude that $\operatorname{Hens}(D)$ contains an element of degree $p$ over $k(x)$, and compare with the non-example for $p = 2$ in Section 4.5.

*Hint.* $G' = -1$, and $\vartheta_0 = c$ works for the root $\vartheta + c$. The power series of an element of $k(x) \cap k[[x]]$ has coefficients that satisfy a linear recurrence from some index on; the gaps between the exponents $p^i$ grow.

**Exercise 20.6.14 (extension).** Let $C = (R; z_1, z_2; y; w)$ be a monomial chart of a valued function field $L$ with two monomial coordinates, let $\gamma_i = -\log|z_i|$, and let $\mu_1, \dots, \mu_n$ be Laurent monomials in $z_1, z_2$ with $|\mu_j| < 1$. Using the continued fraction of $\gamma_1/\gamma_2$, construct a toric refinement $C'$ of $C$ with $w' = w$ in which $z_1$, $z_2$ and every $\mu_j$ is a monomial with all exponents at least $1$, hence an adapted monomial. Show that the refinement of Step 4 of Worked example 20.4.6 and the refinement of Exercise 20.6.10 are of the same kind.

*Hint.* The ratio $\gamma_1/\gamma_2$ is irrational by (C2). If $a_\ell/b_\ell$ are its convergents, the vectors $(a_\ell, b_\ell)$ and $(a_{\ell+1}, b_{\ell+1})$ have determinant $\pm1$, and $\gamma$ lies strictly between them. Take them as the columns of the exponent matrix for $\ell$ large.

**Exercise 20.6.15 (extension).** At E4, for $b \ge 1$ let $g_b$ be the generic flow that fixes $y$ and $a$ and sends $x$ to $x + y^b$, and for $b \ge 2$ let $h_b$ be the generic flow that fixes $x$ and $a$ and sends $y$ to $y + x^b$, both constructed as in Remark 20.3.4. Show that none of them is stable at $C$, that every $g_b$ and no $h_b$ is stable at $C'$, and that all of them are stable at $C''$. Then replace $y = t^{\sqrt2}$ by $y = t^\gamma$ with $\gamma > 0$ irrational, let $b_0$ and $a_0$ be the smallest positive integers with $b_0\gamma > 1$ and $a_0 > \gamma$, and show that one toric refinement of the standard chart makes all the flows $x \mapsto x + y^b$ with $b \ge b_0$ and $y \mapsto y + x^a$ with $a \ge a_0$ stable.

*Hint.* At $C''$, $y^b/x = z''^{2b - 1}_1z''^{b - 1}_2$ and $x^b/y = z''^{b - 2}_1z''^{b - 1}_2$. At $C'$ the flow $h_b$ fixes $z'_2$ and sends $z'_1$ to $z'_1 + z'^{b - 1}_2$. For the last part, apply Exercise 20.6.14 to $\mu_1 = y^{b_0}/x$ and $\mu_2 = x^{a_0}/y$.
