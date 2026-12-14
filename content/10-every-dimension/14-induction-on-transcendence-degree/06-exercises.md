---
title: Exercises
nodes: []
sources: [Abh56, Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Exercises

The exercises are of three kinds: checks of statements in the text, computations with the examples of the chapter, and extensions. A hint follows each exercise. Throughout, $f$, $\varphi$ and $h_0$ denote series as in Remark 14.1.7, Example 14.2.5 and Example 14.4.7, and "$y \mapsto g$" is the convention of Remark 14.1.7.

**Exercise 14.6.1 (computation).** Let $n \ge 2$ and $1 \le c \le n - 1$, and put $s = n - 1 - c$. Let $\lambda_1, \dots, \lambda_s \in \kappa$ be algebraically independent over $k$, and let $f_1, \dots, f_c \in t\mathbb F_p[[t]]$ be algebraically independent over $\kappa(t)$. Let $K = k(x, w_1, \dots, w_s, y_1, \dots, y_c)$ with $x \mapsto t$, $w_j \mapsto \lambda_j$ and $y_j \mapsto f_j$. Show that $K$ is a function field in $\Omega$ of transcendence degree $n$ with $\operatorname{rr}(K) = 1$, $s(K) = s$ and $\operatorname{cork}(K) = c$, and that $(k(x, w, y_1, \dots, y_{c-1}), y_c)$ is a terminal pair for $K$. Conclude that every corank between $1$ and $n - 1$ occurs in transcendence degree $n$ for a field with a terminal pair, and that no larger corank occurs.

*Hint.* For the existence of the $f_j$, the field $\mathbb F_p((t))$ has uncountable transcendence degree over the countable field $\mathbb F_p(t)$; then argue with monomials in the $f_j$ as in Remark 14.1.7. The field $K$ lies in $k(\lambda)((t))$. For the last sentence use $\operatorname{rr}(K) \ge 1$.

**Exercise 14.6.2 (check).** Let $(l, T)$ be a terminal pair for $K$, $c \in l^\times$ and $b \in l$. Show that $(l, cT + b)$ is a terminal pair for $K$. Show that $(l, 1/T)$ is a terminal pair for $K$ as well.

*Hint.* The fields $l(cT + b)$, $l(1/T)$ and $l(T)$ coincide, and conditions 1 and 3 of Definition 14.2.1 do not involve $T$.

**Exercise 14.6.3 (computation).** Let $K = k(x, y)$ with $y \mapsto f(x)$, where $f \in xk[[x]]$ is transcendental over $k(x)$ and has order $1$. Show that $(k(y), x)$ is a terminal pair for $K$ and a state, and that $\operatorname{dist}(x, k(y)) = 0$.

*Hint.* A function field of transcendence degree $1$ has corank $0$ (proof of Theorem 14.4.1). Let $g \in yk[[y]]$ be the inverse series, with $g(f(x)) = x$ in $k[[x]]$. The series $g(y)$ converges in $\Omega$ to $x$, and its truncations $g_N(y) \in k[y]$ satisfy $\lvert x - g_N(y)\rvert \le \lvert y\rvert^{N+1}$.

**Exercise 14.6.4 (check).** Let $K = k(x, y)$ be E4. Show that there is no pair $(l, U)$ that is a state with $l(U)^h = K^h$. In particular neither $(k(x), y)$ nor $(k(y), x)$ is a state.

*Hint.* By Lemma 14.3.4 such a state would be a terminal pair for $l(U)$, and hence, since $l(U)^h = K^h$, a terminal pair for $K$. Use Lemma 14.2.2.

**Exercise 14.6.5 (computation).** Let $p \ne 3$, let $\varphi = x + xf$, and let $L = k(x, y)$ with $y \mapsto x^{1/3}\varphi$. Show that $\lvert L^\times\rvert = \lvert x\rvert^{\frac13\mathbb Z}$ and $\kappa_L = k$, that $x^{1/3} \in L^h \smallsetminus L$, and that $(k(x^{1/3}), y)$ is a terminal pair for $L$ whose base is not contained in $L$.

*Hint.* Follow Example 14.2.5 with $x^{1/2}$ replaced by $x^{1/3}$: $\lvert y\rvert = \lvert x\rvert^{4/3}$, and $x^{1/3} = y/(x(1 + f))$ is a limit of elements of $L$ and a simple root of $Y^3 - x$.

**Exercise 14.6.6 (computation).** Let $K = k(x, y)$ with $y \mapsto x^{1/2}(1 + f)$. Show that $(k(x), y)$ is a terminal pair for $K$, although $\lvert K^\times\rvert = \lvert x\rvert^{\frac12\mathbb Z}$ is strictly larger than $\lvert k(x)^\times\rvert = \lvert x\rvert^{\mathbb Z}$. Find a terminal pair for $K$ whose base has the value group $\lvert x\rvert^{\frac12\mathbb Z}$ when $p \ne 2$.

*Hint.* For the second part, $x^{1/2} \in K^h$ by Remark 14.1.6; argue as in Step 3 of Example 14.2.5.

**Exercise 14.6.7 (check).** Let $(l, U)$ be a state with $\delta = 0$. Show that $U$ lies in the closure $\hat l$ of $l$ in $\Omega$, that $\lvert U\rvert < 1$, and that $l(U)/l$ is immediate. Show that the state $(k(x), U)$ with $U = x^{1/2}(1 + f)$ has $\delta > 0$ although $\operatorname{dist}(U, k(x)^{\mathrm{alg}}) = 0$.

*Hint.* A field and its closure have the same value group and residue field. For the last part use Example 14.3.6(b) and the truncations of $1 + f$.

**Exercise 14.6.8 (check).** Let $(l, U)$ be a state and $a \in \Omega$ algebraic over $l$. Show that $U$ is transcendental over $l(a)$ and that $\operatorname{rr}(l(a, U)) = \operatorname{rr}(l(a))$ and $s(l(a, U)) = s(l(a))$. Show that $(l(a), U)$ is a state if $\lvert U\rvert < 1$. For the state $(l, U)$ of Example 14.3.6(c) and $a = \lambda^{1/2}$, show that $(l(a), U)$ is not a state but $(l(a), U - a)$ is.

*Hint.* A finite extension does not change the rational rank or the residue transcendence degree (Section 4.4). In the example, $\lvert U - \lambda^{1/2}\rvert = \lvert f\rvert < 1$.

**Exercise 14.6.9 (check).** Let $(l, U)$ be a state with $\lvert U\rvert = 1$. Show that the residue $\bar U$ is algebraic over $\kappa_l$ and not in $\kappa_l$.

*Hint.* The residue field of $l(U)$ contains $\kappa_l(\bar U)$, and $s(l(U)) = s(l)$. For the second part take $c \in l$ with $\lvert c\rvert \le 1$ and $\bar c = \bar U$.

**Exercise 14.6.10 (check).** Let $l$ be a function field in $\Omega$ and $U \in \Omega$ transcendental over $l$ with $\operatorname{rr}(l(U)) = \operatorname{rr}(l)$ and $s(l(U)) = s(l)$. Show that one of $U$, $1/U$ and $U - c$ for some $c \in l$ forms a state with $l$, and that it generates the same field over $l$ as $U$.

*Hint.* Distinguish $\lvert U\rvert < 1$, $\lvert U\rvert > 1$, and $\lvert U\rvert = 1$ with or without some $c \in l$ such that $\lvert U - c\rvert < 1$.

**Exercise 14.6.11 (computation).** Over $l = k(x)$, compute the distance of the states $(l, U)$ for $U = x + x^{3/2}(1 + f)$, for $U = x^{1/2}(1 + f)$ and for $U = x^{1/2}(1 + f) + x^{-1}$ after it has been brought to a state as in Exercise 14.6.10. Over $l' = k(x^{1/2})$, show that $\operatorname{dist}(x^{1/2}(1 + f), l') = 0$.

*Hint.* The first two distances are $\lvert x\rvert^{3/2}$ and $\lvert x\rvert^{1/2}$, by the argument of Example 14.3.6(b). For the third, $\lvert U\rvert = \lvert x\rvert^{-1} > 1$, so pass to $1/U = x(1 + x^{3/2}(1 + f))^{-1}$, whose distance to $l$ is $\lvert 1/U - x\rvert = \lvert x\rvert^{5/2}$.

**Exercise 14.6.12 (computation).** Let $P = Y^2 - x \in k(x)[Y]$ and $r > 0$. Compute the Gauss norm $\lVert P\rVert_r$ and the number of zeros of $P$ in $D(0, r)$, and check the zero count of (H10). For $p \ne 2$ and $U = x^{1/2}(1 + f)$, compute $\lvert P(U)\rvert$ and compare it with $\lVert P\rVert_{\lvert U\rvert}$. Explain the difference in terms of the zeros of $P$ near $U$.

*Hint.* $\lVert P\rVert_r = \max(r^2, \lvert x\rvert)$, and $P(U) = x(2f + f^2)$. The formula $\lvert P(u)\rvert = \lVert P\rVert_{\lvert u\rvert}$ of (H10) needs $\lvert u - \tau\rvert = \max(\lvert u\rvert, \lvert\tau\rvert)$ for the zeros $\tau = \pm x^{1/2}$.

**Exercise 14.6.13 (check).** Let $K$ be a function field in $\Omega$ of transcendence degree $1$. Show that $\lvert K^\times\rvert$ is infinite cyclic and that $\kappa_K$ is a finite extension of $k$.

*Hint.* Take $z \in K$ with $\lvert z\rvert < 1$. Then $\lvert P(z)\rvert = \lvert z\rvert^{\operatorname{ord}_zP}$ for $P \in k[z]$, so $\lvert k(z)^\times\rvert = \lvert z\rvert^{\mathbb Z}$ and $\kappa_{k(z)} = k$. Apply the fundamental inequality for the finite extension $K/k(z)$ (Section 4.4), and note that a subgroup of $\mathbb R_{>0}$ containing $\lvert z\rvert^{\mathbb Z}$ with finite index is cyclic.

**Exercise 14.6.14 (computation).** In Example 14.2.5, give a second proof that $x^{1/2} \in L^h$, using Krasner's lemma (H4) over $L^h$ and the elements $y/(xh_M) \in L$.

*Hint.* The other root of $Y^2 - x$ is $-x^{1/2}$, at distance $\lvert 2x^{1/2}\rvert = \lvert x\rvert^{1/2}$, while $\lvert x^{1/2} - y/(xh_M)\rvert \le \lvert x\rvert^{M + 1/2}$.

**Exercise 14.6.15 (extension).** Let $\kappa'$ be an algebraically closed field containing $k$ of finite transcendence degree $m$ over $k$, and $\Omega' = \kappa'((t^{\mathbb R}))$. Find a field $K$ finitely generated over $k$, of transcendence degree $m + 2$, with a real absolute value trivial on $k$, that has no isometric $k$-embedding into $\Omega'$. For $m = 0$ this shows that $\kappa$ must have positive transcendence degree, and for general $m$ that Proposition 14.1.1(b) needs $\kappa$ of infinite transcendence degree.

*Hint.* The residue field of every subfield of $\Omega'$ embeds in $\kappa'$. Take $K = k(x, w_1, \dots, w_{m+1})$ with the Gauss valuation for which $\lvert x\rvert < 1$ and the residues of the $w_j$ are algebraically independent over $k$.

**Exercise 14.6.16 (extension).** Let $K$ be a function field in $\Omega$ of transcendence degree $n$. Call a finite set $\mathcal S$ of function fields in $\Omega$ *closed for $K$* if $K \in \mathcal S$ and every $L \in \mathcal S$ of positive corank comes with a terminal pair $(l_L, T_L)$ and a subset $\mathcal S_L \subseteq \mathcal S$ of fields of transcendence degree $\operatorname{trdeg}_kl_L$ such that $L$ has LM whenever all fields of $\mathcal S_L$ have LM. Show that if $\mathcal S$ is closed for $K$, then $K$ has LM provided every field of corank $0$ in $\mathcal S$ has LM. Explain why the proof of Chapters 15 to 17 does not produce such a set in advance.

*Hint.* Induct on the transcendence degree of the fields in $\mathcal S$, as in Theorem 14.4.1. For the second part, the fields that the one variable step meets depend on the finite set $\Psi$ and on the cases met along the way (Remark 14.3.3).

**Exercise 14.6.17 (computation).** In Example 14.4.7, let $\psi' = y - x - x^3$. Note that $\psi' = x^3(\zeta - 1)$, and show that $\psi'$ is not a unit of $B_{\mathfrak p}$ times a power of $x$. Let $e \ge 1$ be the order of $h_0$ and $c \in \mathbb F_p^\times$ its leading coefficient, and put $\zeta_1 = (\zeta - 1)/x^{e+1}$. Show that $B' = k[x, \zeta_1]$ contains $B$, that the centre of the valuation on $B'$ is $\mathfrak p' = (x, \zeta_1 - c)$, and that both $\psi'$ and $y^2 - x^2$ are units of $B'_{\mathfrak p'}$ times powers of $x$.

*Hint.* $\psi' = h = x^3(\zeta - 1)$ and $\zeta - 1 = xh_0$, so $\psi' = x^{e+4}\zeta_1$ with $\lvert\zeta_1\rvert = 1$ and residue $c$. For the first part, $\zeta - 1$ and $x$ are part of a regular system of parameters of $B_{\mathfrak p}$, so $x^3(\zeta - 1)$ is not $x^m$ times a unit.
