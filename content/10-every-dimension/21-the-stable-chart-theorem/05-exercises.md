---
title: Exercises
nodes: []
sources: [Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Exercises

The exercises are of three kinds: checks of statements in the text, computations with the examples of the chapter, and extensions. A hint follows each exercise. Unless we say otherwise, $k$ is perfect, $\hat\Omega$ is the field of Definition 5.2.2, and the notation is that of Section 21.1.

**Exercise 21.5.1 (check).** Let $K_0 = k(x)$ with $x = t$, $j = 0$, $q = m = 0$, $N = 1$ with $a$ a Gauss element of radius $1$ over $K_0$, $\gamma = 2$, $A = k[x]$ and $\Psi = \{x, 1 + x\}$. Show that this tuple is a datum of Statement C in transcendence degree $1$ and that it has a solution with $d = 0$.

*Hint.* For (H1), a $k$-embedding $Q$ of $k(x)$ has image $k(Q(x))$, on which the absolute value is trivial (Proposition 20.4.2) or not (Corollary 14.4.3). For (H2), $k(x)$ is Abhyankar. Take $C = (k[x]_{(x)}; x;\,;)$: an element $g/h$ of $R$ with $h(0) \ne 0$ has the monomial denominator $h$.

**Exercise 21.5.2 (check).** In the proof of Corollary 21.1.5, replace $\gamma = 2$ by any $\gamma > 1$, and show that the solution gives $r(\alpha) \ge c_b/\gamma$.

*Hint.* If $r(\alpha) < c_b/\gamma$, choose $s$ with $r(\alpha) < s < c_b/\gamma$. By Remark 21.1.6 (a), $\alpha$ is not norm-nonincreasing at $s$, and clause (3a) gives $c_b < \gamma s < c_b$.

**Exercise 21.5.3 (computation).** Redo Example 21.1.9 with $\Psi = \emptyset$, using the chart with monomial coordinates $z_1 = x$, $z_2 = y/x$, $z_3 = u/y$. Check that it is a toric refinement of $C_0$, that $u$ is adapted, that all clauses hold, and that $x + y$ is not an adapted monomial of this chart.

*Hint.* $x = z_1$, $y = z_1z_2$, $u = z_1z_2z_3$, with determinant $1$, and $u/(z_1z_2z_3) = 1$. The torus flows act by $g'_1(z) = (z_1(1 + a_1), z_2(1 + a_1)^{-1}, z_3)$, $g'_2(z) = (z_1, z_2(1 + a_2), z_3(1 + a_2)^{-1})$ and $\theta_1(z) = (z_1, z_2, z_3(1 + a_1))$. For the last claim, $(x + y)/(z_1z_2z_3) = (1 + z_2)/(z_2z_3)$.

**Exercise 21.5.4 (computation).** Redo Example 21.1.9 with $\operatorname{cap}(\alpha_1) = c_1 = |x| = e^{-1}$. Show that $w = u/x$ has $|w| = 1$ and a residue transcendental over $k$, that $\operatorname{rr}(K(u)) = 2$ and $\operatorname{trdeg}_k\kappa_{K(u)} = 1$, and that $C = (k[z_1, z_2, w]_{(z_1, z_2)}; z_1, z_2;\,; w)$ with $z_1 = y/x$ and $z_2 = x^2/y$ is a solution.

*Hint.* For $0 \ne P = \sum_ic_iW^i \in k[W]$, the Gauss property gives $|P(w)| = \max_{c_i \ne 0}|c_ix^{-i}|\,|x|^i = 1$. Then $x = z_1z_2$, $y = z_1^2z_2$, $u = z_1z_2w$, and $r + c + s = 2 + 0 + 1 = 3$. The rescaled translation sends $z_1 \mapsto z_1(1 + uX)^{-1}$, $z_2 \mapsto z_2(1 + uX)^2$ and $w \mapsto w(1 + uX)^{-1}$.

**Exercise 21.5.5 (computation).** In Example 21.1.9 add a second translation $\alpha_2$, along the monomial coordinate $y$ of $\sigma$, with the same cap $\lambda$. Show that the solution of the example, with $\ell(1) = \ell(2) = 1$, is a solution of the new datum: one new variable serves both translations.

*Hint.* As in Step 2, $r(\alpha_2) = 1$. The extension fixing $u$ has $\alpha'_2(z_1) = z_1(1 + X)$, $\alpha'_2(z_2) = z_2(1 + X)$ and $\alpha'_2(z_3) = z_3(1 + X)^{-2}$.

**Exercise 21.5.6 (computation).** Let $L$ be a subfield of $\hat\Omega$, let $\delta \in XL[[X]]$, and let $0 < \rho < 1$ with $|\delta_e|\rho^e \to 0$ and $\|\delta\|_\rho < 1$. Show: (a) $\Lambda = -\sum_{j \ge 0}\delta^{p^j}$ is the only root of $Z^p - Z = \delta$ in $XL[[X]]$; (b) the coefficients of $\Lambda$ satisfy $|\Lambda_e|\rho^e \to 0$ and $\|\Lambda\|_\rho \le \|\delta\|_\rho$; (c) for $b \in \hat\Omega$ with $|b| = \rho$, the element $\Lambda(b)$ is the only root of $Y^p - Y = \delta(b)$ in $\hat\Omega$ of absolute value less than $1$, and the other $p - 1$ roots have absolute value $1$. For $\delta = X$ and $L = \mathbb F_p(t)$, recover the computation with $h_0$ in Section 21.3.

*Hint.* (a) is the uniqueness step of Proposition 18.5.4. For (b), $\|\delta^{p^j}\|_\rho \le \|\delta\|_\rho^{p^j}$, and the series with $|G_e|\rho^e \to 0$ form a ring that is complete for $\|\cdot\|_\rho$. For (c), evaluation at $b$ is a ring map on that ring with $|G(b)| \le \|G\|_\rho$, and two roots of $Y^p - Y = c$ differ by an element of $\mathbb F_p$.

**Exercise 21.5.7 (check).** Let $C'$ be a toric refinement of the standard chart of E4 with coordinates $z'_1, z'_2$, and let $\mu$ be a Laurent monomial with $|\mu| < 1$ in which $z'_1$ has exponent $0$ or $-1$, for example $\mu = y/x$ as in the example after Lemma 20.2.8. Show that the $k$-embedding $g$ of $K = k(z'_1, z'_2)$ into itself with $g(z'_1) = z'_1(1 + \mu)$ and $g(z'_2) = z'_2$ is an automorphism and satisfies $|g(f) - f| \le |\mu|\,|f|$ for all $f \in K$, so that a generic flow extending it has the group law with $c = 0$ (Lemma 20.2.8 (b)). Conclude, with Remark 20.3.4, that Proposition 21.2.1 does not extend to flows that are only near the identity, with a chart chosen before the flows. Finally, show that the hypothesis on the exponent is needed: for $\mu = z'_1$ on the standard chart, $g(K) = k(z'_1 + z'^2_1, z'_2)$ has index $2$ in $K$, so $g$ is not onto.

*Hint.* For a Laurent polynomial $P = \sum_dP_dz'^d$, each term of $g(P) - P = \sum_dP_dz'^d((1 + \mu)^{d_1} - 1)$ has absolute value at most $|\mu|\,|P_dz'^d| \le |\mu|\,|P|$. For $f = P/Q$ write $g(f) - f = ((g(P) - P)Q - P(g(Q) - Q))/(Qg(Q))$ and use $|g(Q)| = |Q|$.

**Exercise 21.5.8 (computation).** Carry out Example 21.2.2 for $p = 2$ and check every clause of the solution. Show also that $K$ is purely inseparable of degree $2$ over $k(x, w)$.

*Hint.* $w = y^2/x$ and $g_1(w) = w(1 + a_1)^2$. The value group of $k(x, w)$ is $e^{\mathbb Z}$, while $|y| = e^{-1/2}$, so $y \notin k(x, w)$, and $y$ is a root of $Y^2 - xw$.

**Exercise 21.5.9 (computation).** In Example 21.2.3 let $p = 2$, $\gamma = e^{1/10}$ and $\operatorname{cap}(\alpha) \in (e^{-9/10}, 1)$. Determine the levels that a radius satisfying clause (3a) can select, and the smallest of them.

*Hint.* Here $c_{\max} = e^{-9/10}$ and $\ell_1, \ell_2, \ell_3, \ell_4 = 3, 5, 7, 11$. Level $m \ge 1$ needs $\rho_{m+1} < c_{\max}$, that is $\ell_{m+1} > 10$, and level $0$ needs $\ell_1 > 10$. The selectable levels are $3, 4, 5, \dots$, and the smallest is $3$, reached by the $c \in (e^{-10/11}, e^{-9/10})$ with $\log c$ irrational.

**Exercise 21.5.10 (check).** Let $L \subseteq \hat\Omega$ be finitely generated over $k$ and $b$ a Gauss element of radius $c$ over $L$. Show directly that $\operatorname{cork}(L(b)) = \operatorname{cork}(L)$, by computing the value group and the residue field of $L(b)$. Conclude that adjoining Gauss variables never lowers the corank of $K$, so that in the corank step the drop must come from the embedding $Q$.

*Hint.* If no power $c^e$, $e \ge 1$, lies in $|L^\times|$, the maximum in the Gauss property is attained by one term, the value group grows by $c^{\mathbb Z}$ and the residue field does not change. If $e \ge 1$ is least with $c^e = |\lambda|$, $\lambda \in L^\times$, the rational rank does not change, and the residue field is generated over $\kappa_L$ by the residue of $b^e/\lambda$, which is transcendental.

**Exercise 21.5.11 (computation).** Let $\Omega$ be an algebraically closed field of characteristic $p$ and $\lambda \in \Omega^\times$. Show that the zero set of $X^p - \lambda X$ in $\Omega$ is a subgroup of $(\Omega, +)$ of order $p$, and that the zero set of $X^p - X - 1$ is a coset of $\mathbb F_p$ and not a subgroup.

*Hint.* The map $X \mapsto X^p - \lambda X$ is additive. The polynomial $X^p - X - 1$ does not vanish at $0$, and two of its roots differ by a root of $X^p - X$.

**Exercise 21.5.12 (extension).** In the push of Section 21.3, Part 4, let $c > |x|$ with $c = |x|^{\beta}$ for a rational $\beta$, and let $u$ be a Gauss element of radius $c$ over $K$. Show that $Q(K) = k(x, y + u)$ again has corank $0$, now because its residue field is transcendental over $k$.

*Hint.* Choose $m$ with $\rho_{m+1} < c$, and write $\beta = \beta_1/\beta_2$ with $\beta_2 \ge 1$. In $L' = k(t^{1/M}, y + u)$, with $M = \ell_1\cdots\ell_m$, the element $v = (y + u - c_m)^{\beta_2}/x^{\beta_1}$ has $|v| = 1$ and the residue of $u^{\beta_2}/x^{\beta_1}$, which is transcendental over $k$ by the Gauss property of $u$. Residue transcendence degree does not change under finite extensions.

**Exercise 21.5.13 (extension).** On E4, with $|z_1| = e^{-1}$ and $|z_2| = e^{-\sqrt 2}$, let $g_1$ and $g_2$ be the $k$-automorphisms of $K = k(z_1, z_2)$ with $g_1(z_1) = z_1 + z_2$, $g_1(z_2) = z_2$, and $g_2(z_1) = z_1$, $g_2(z_2) = z_2 + z_1^2$. Show that both are isometric, that they extend to generic flows over $(K, a)$ for a Gauss tuple $a$ of radius $1$ over $K$, and that neither is stable at the standard chart. Then show that both are stable at the toric refinement with $z'_1 = z_2/z_1$ and $z'_2 = z_1^2/z_2$.

*Hint.* $g_1(z_1) = z_1(1 + z_2/z_1)$ and $1 + z_2/z_1 \notin k[z]_{(z)}$. For the extension, $P(a) \mapsto P^{g}(a)$ is isometric on $K[a]$ by the Gauss property, preserves henselizations, and extends by Theorem 5.2.5 (b). In the new coordinates $z_1 = z'_1z'_2$, $z_2 = z_1'^2z'_2$, and
$$g_1(z'_1) = \frac{z'_1}{1 + z'_1},\quad g_1(z'_2) = z'_2(1 + z'_1)^2,\quad g_2(z'_1) = z'_1(1 + z'_2),\quad g_2(z'_2) = \frac{z'_2}{1 + z'_2},$$
with the inverses given by $1 - z'_1$ and $1 - z'_2$ in place of $1 + z'_1$ and $1 + z'_2$. Apply Lemma 21.1.7 (d).

**Exercise 21.5.14 (extension).** In Example 21.2.3 let $P_1 = y^{\ell_1} - x^{\ell_1 - 1}$, and let $c > \rho_2$. Show that the series $\alpha(1/P_1) = 1/\alpha(P_1)$ does not converge at radius $c$: its coefficients do not satisfy $|\operatorname{coeff}_e\alpha(1/P_1)|\,c^e \to 0$. Conclude that above $\rho_2$ the push $Q$ of Section 21.3 is not given by evaluating the series $\alpha(f)$ at $u$.

*Hint.* Over $\hat\Omega$, $\alpha(P_1) = \prod_i(X + y - \zeta_i)$ with $\zeta_i = \omega^ix^{q_1}$ and $\omega$ a primitive $\ell_1$-th root of unity, and $\eta = \zeta_0 - y$ has $|\eta| = \rho_2 < c$. If $S = \alpha(1/P_1)$ converged at radius $c$, it would converge at radius $|\eta|$, and evaluating $S\cdot\alpha(P_1) = 1$ at $\eta$ would give $S(\eta)\cdot 0 = 1$.
