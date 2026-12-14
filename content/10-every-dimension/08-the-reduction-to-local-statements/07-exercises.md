---
title: Exercises
nodes: []
sources: [Mat, Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Exercises

The exercises are of three kinds: checks of statements in the text, computations with the running examples, and extensions. A hint follows each exercise.

**Exercise 8.7.1.** Show that an snc divisor on a regular scheme of finite type over $k$ has pure codimension one. Find a pair $(X, B)$ with a strong resolution $J$ such that $V(J) \ne B$.

*Hint.* Use Lemma 8.1.2(1): near a point the components are the regular hypersurfaces $V(z_i)$. For the second part take $X$ regular, $B$ a nonempty snc divisor and $J = \mathcal O_X$.

**Exercise 8.7.2.** Let $X = \operatorname{Spec} k[x, y]/(y^2 - x^2(x + 1))$ and $B = \{0\}$. Show that $\operatorname{Sing} X = B$ and that $J = (x, y)$ is a strong resolution of $(X, B)$, in every characteristic. Compute the scheme $V(J\mathcal O_W)$, and show that it is reduced if and only if $p \ne 2$.

*Hint.* In the chart $y = xy_1$ the strict transform is $y_1^2 = x + 1$, so the chart is $\operatorname{Spec} k[y_1]$. In the chart $x = x_1y$ the strict transform is $x_1^2(x_1y + 1) = 1$, so $x_1$ is a unit there and every point of that chart already lies in the first one. The exceptional locus is $\operatorname{Spec} k[y_1]/(y_1^2 - 1)$, and $y_1^2 - 1 = (y_1 - 1)^2$ when $p = 2$.

**Exercise 8.7.3.** Let $X_1 = \operatorname{Bl}_{(x,y)}\mathbb A^2$ and let $q$ be the point of the exceptional curve on the strict transform of the line $\{x = 0\}$. Show that $\operatorname{Bl}_q X_1 \cong \operatorname{Bl}_K \mathbb A^2$ over $\mathbb A^2$ with $K = (x^2, xy, y^3)$.

*Hint.* Exchange $x$ and $y$ in Example 8.1.12: $q$ is the origin of the chart $x = x_1y$.

**Exercise 8.7.4.** Let $X$ be a reduced Noetherian scheme and $J$ a coherent ideal with $V(J)$ nowhere dense, not necessarily radical. Show that $\operatorname{Bl}_J X$ is reduced and that the preimage of $X \smallsetminus V(J)$ is dense in it.

*Hint.* The Rees algebra $\bigoplus_m J^m$ is a subring of $\mathcal O_X[t]$, which is reduced. For density, argue as in the proof of Proposition 8.1.4(2).

**Exercise 8.7.5.** In Example 8.3.6 let $\Psi = \{y^3 - x^4\}$. Find an affine model $B' \supseteq B$ and a regular system of parameters at the centre of $v$ in which $y^3 - x^4$ is a unit times a monomial, and check that $x + y$ and $y^2 - x^3$ stay units times monomials.

*Hint.* In $R_3$ one has $y^3 - x^4 = x_3^3y_1^8(y_1 - x_3)$ with $v(y_1) > v(x_3)$. Put $y_1 = x_3y_4$; then $y^3 - x^4 = x_3^{12}y_4^8(y_4 - 1)$, $v(y_4) = 3\sqrt 2 - 4 > 0$, and $12(3 - 2\sqrt 2) + 8(3\sqrt 2 - 4) = 4 = v(y^3 - x^4)$.

**Exercise 8.7.6.** Let $k$ be perfect and $s = \sum_{j \ge 0} x^{p^j} \in k[[x]]$. Show that $s^p - s = -x$, that $Y^p - Y + x$ is irreducible over $k(x)$, and that $Y \mapsto s$ embeds $L = k(x)[Y]/(Y^p - Y + x)$ into $k((x))$. Show that the restriction of $\operatorname{ord}_x$ to $L$ is Abhyankar and thick. Compare with the non-example after Definition 8.3.2, where the gaps between the exponents grow faster.

*Hint.* A solution $b \in k(x)$ of $b^p - b = -x$ would be a polynomial of degree $1/p$. The extension $L/k(x)$ is separable, so $\{x\}$ is a $p$-basis of $L$ and every derivation of $L$ is a multiple of the unique extension of $d/dx$, which is the restriction of $d/dx$ on $k((x))$.

**Exercise 8.7.7.** Let $\theta$ be the Hasse-Schmidt map of the example after Definition 8.3.3, with $\theta(x) = x$ and $\theta(y) = y + t$, where $t$ is the variable of $K[[t]]$; so $\theta_m g$ is the $m$-th Hasse derivative of $g$ with respect to $y$, with $x$ fixed. Prove (F1), (F3) and (F4) with $\Lambda = e^{-1}$.

*Hint.* Put $\sigma_M = \sum_{m \le M} t^{q_m}$ and let $F_M$ be the field generated over $k(x)$ by the $t^{1/\ell_m}$ with $m \le M$; its value group is $\frac{1}{\ell_1 \cdots \ell_M}\mathbb Z$, and $|y - \sigma_M| = e^{-q_{M+1}}$. Every $g \in k(x)[Y]$ has degree less than $\ell_{M+1}$ for large $M$. For such $M$, expand $g$ in powers of $Y - \sigma_M$ with coefficients $c_m \in F_M$; the terms $c_m(y - \sigma_M)^m$ have pairwise distinct absolute values, so $|g(y)| = \max_m |c_m|e^{-mq_{M+1}}$, and $|\theta_n g(y)| \le e^{nq_{M+1}}|g(y)|$. This gives (F1) on $k(x)[y]$, and quotients follow. For (F3), take $g$ the minimal polynomial of $\sigma_M$ over $k(x)$, evaluated at $y$, and compare $|g'(y)|$ with $|g(y)|$.

**Exercise 8.7.8.** Show that a perfect field is F-finite with empty $p$-basis, and that Statements M, F and C over a perfect field are the special cases of the F-finite statements.

*Hint.* $[k : k^p] = 1$.

**Exercise 8.7.9.** Show that the proofs of parts 1 and 2 of Lemma 8.4.4, apart from the assertion that $w^T$ is a norm, do not use that $w$ is valuative. For E6 with the bidegree torus (Example 8.4.6), let $w$ be the seminorm $f \mapsto |f(x, 1 + x)|$ on $k[x, y]$, where $|\cdot|$ is the absolute value of $\operatorname{ord}_x$ on $k(x)$ with $|x| = e^{-1}$. Show that $w$ lies in $\mathcal L(A)$, find its centre, show that it is not valuative, and show that $w^T$ is the valuative point $f \mapsto e^{-\operatorname{ord}_x f}$.

*Hint.* $|xy|_w = |x(1 + x)| = e^{-1}$, the centre is the point $(0, 1)$, and $y - 1 - x$ lies in the kernel. For $w^T$ compute $|c\,x^ay^b|_w = e^{-a}$ for $c \in k^\times$.

**Exercise 8.7.10.** For E6 with the bidegree torus, let $w$ be the point monomial in $(x, y - 1)$ with $|x|_w = e^{-1}$ and $|y - 1|_w = e^{-1/2}$. Show that $w$ is a valuative point of $\mathcal L(A)$ centred at $(0, 1)$, that $\operatorname{Fib}(w)$ is the fibre over $(\alpha, \beta) = (1, 0)$, and that $w^T$ is the point $f \mapsto e^{-\operatorname{ord}_x f}$.

*Hint.* $|y|_w = \max(|y - 1|_w, 1) = 1$.

**Exercise 8.7.11.** Let $X$ be a normal integral separated scheme of finite type over $k$ and $B \subseteq X$ a closed nowhere dense subset that contains $\operatorname{Sing} X$. Show that $(X, \mathcal I_B)$ is a boundary pair.

*Hint.* Definition 8.2.1: $\mathcal I_B \ne 0$ because $B \ne X$, and $X \smallsetminus V(\mathcal I_B) = X \smallsetminus B$ is regular.

**Exercise 8.7.12.** Let $J$ be a strong resolution of a pair $(X, B)$. Show that $J^m$ is a strong resolution for every $m \ge 1$, and that $JL$ is a strong resolution for every invertible ideal $L$ with $V(L) \subseteq B$. 

*Hint.* The blowups of $J^m$ and of $JL$ are canonically isomorphic to $\operatorname{Bl}_J X$ over $X$ (Proposition 6.1.6), and $V(J^m) = V(J)$, $V(JL) = V(J) \cup V(L)$.

**Exercise 8.7.13.** Let $k'/k$ be a finite field extension. Show that $\mathrm{OB}_n(k)$ implies $\mathrm{OB}_n(k')$.

*Hint.* A scheme of finite type over $k'$ is of finite type over $k$, with the same dimension and the same underlying scheme; regularity, simple normal crossings and blowups do not refer to the base field.

**Exercise 8.7.14.** Let $W$ be smooth over a perfect field $k$, let $x \in W$, and let $f_1, \dots, f_r \in \mathcal O_{W,x}$ vanish at $x$ with $df_1, \dots, df_r$ linearly independent in $\Omega_{W/k} \otimes \kappa(x)$. Show that $D = V(f_1 \cdots f_r)$ is snc at $x$, and show, without Lemma 8.1.2, that $D$ is snc on a neighbourhood of $x$.

*Hint.* Since $\kappa(x)/k$ is separable, the map $\mathfrak m_x/\mathfrak m_x^2 \to \Omega_{W/k} \otimes \kappa(x)$ is injective [Mat, Theorem 25.2], so the $f_i$ are part of a regular system of parameters. The product of pairwise non-associate primes generates a radical ideal in a factorial ring. For the neighbourhood, the $f_i$ are regular functions near $x$, and the linear independence of the $df_i$ is an open condition; apply the first part at the nearby points, whose residue fields are again separable over $k$.

**Exercise 8.7.15.** Let $k$ be F-finite. Show that $\mathrm M_1(k)$ holds.

*Hint.* A nontrivial valuation of a function field of transcendence degree one, trivial on $k$, is discrete with residue field finite over $k$, by Abhyankar's inequality. Let $B$ be the integral closure of $A$ in $K$, which is finite over $A$ because F-finite rings are excellent (Section 3.4). Its local ring at the centre is a normal local domain of dimension one, hence a discrete valuation ring, and it is dominated by $V$, so it equals $V$.

**Exercise 8.7.16.** Show that every nontrivial rank one valuation of a function field of transcendence degree one over $k$, trivial on $k$, is Abhyankar. Conclude that $\mathrm F_1(k)$ holds for every $k$, and show that $k(x, y)$ carries a nontrivial rank one valuation, trivial on $k$, that is not Abhyankar.

*Hint.* The rational rank is at least one. For the last part, $k(x, y) \cong k(x, s)$ with $s$ as in the non-example after Definition 8.3.2 (whose transcendence argument does not use that $k$ is perfect), and the restriction of $\operatorname{ord}_x$ to $k(x, s)$ has rational rank $1$ and residue field $k$.

**Exercise 8.7.17.** In the chart $(k[x,y]_{(x,y)}; x, y; ;)$ of E4, determine which Laurent monomials $x^ay^b$ are adapted. Show that in the chart $(R_3; x_3, y_1; ;)$ of Example 8.3.6 both elements of $\Psi$ are adapted monomials.

*Hint.* The answer is: $a = b = 0$, or $a, b \ge 1$, or $a + b\sqrt 2 < 0$. A monomial of absolute value $1$ has $a = b = 0$ by (C2), and the second condition of adaptedness applies only when $|x^ay^b| < 1$. The exponents of $x + y$ and $y^2 - x^3$ in $(x_3, y_1)$ are $(1, 2)$ and $(2, 6)$.

**Exercise 8.7.18.** Show that $t^{\sqrt 2} \in \hat\Omega$ is a Gauss tuple of radius $e^{-\sqrt 2}$ over $k(t)$, and that $t^{1/2}$ is not a Gauss tuple of any radius over $k(t)$.

*Hint.* For $d \ne d'$ the values $v(P_d) + d\sqrt 2$ and $v(P_{d'}) + d'\sqrt 2$ differ, since $v(P_d) \in \mathbb Z$ and $\sqrt 2$ is irrational. For $t^{1/2}$ consider $P = Y^2 - t$, which vanishes at $t^{1/2}$.
