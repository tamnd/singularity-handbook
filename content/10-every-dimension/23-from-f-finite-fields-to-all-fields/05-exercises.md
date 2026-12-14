---
title: Exercises
nodes: []
sources: [Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Exercises

The label after the number says what kind of exercise it is: *check* exercises verify a step of the text, *computation* exercises ask for an explicit calculation, and *extension* exercises go beyond the text. Hints and solutions are in Appendix C.

**Exercise 23.5.1 (check).** Show that $\mathbb F_p(s)$ is separably placed in $\mathbb F_p((s))$, and that $\mathbb F_p((s^p))$ is not.

*Hint.* The $p$-basis $\{s\}$ of $\mathbb F_p(s)$ is $p$-independent in $\mathbb F_p((s))$; use Theorem 3.2.7(iii). The field $\mathbb F_p((s^p))$ has the $p$-basis $\{s^p\}$, and $s^p \in \mathbb F_p((s))^p$; use Theorem 3.2.7(iv).

**Exercise 23.5.2 (computation).** Let $p = 2$, $K_0 = \mathbb F_2(t)$ and $K_1 = \mathbb F_2(t^{1/2})$. For each of the curves (a) $y^2 = x^3 + t$ and (b) $y^2 + xy = x^3 + t$ in $\mathbb A^2_{K_0}$, show that the curve is regular, and decide whether its base change to $K_1$ is regular.

*Hint.* Regularity over $K_0$: the surface defined by the same equation in $\mathbb A^3_{\mathbb F_2}$, with coordinates $t, x, y$, has a nonvanishing partial derivative $\partial/\partial t$, so it is smooth over $\mathbb F_2$, and the curve is a localization of it. Over $K_1$, with $u = t^{1/2}$, curve (a) is $(y + u)^2 = x^3$, a cusp at $(0, u)$, so it is not regular. For curve (b) the partial derivatives in $x$ and $y$ are $y + x^2$ and $x$; they vanish together only at the origin, which is not on the curve, so (b) is smooth over $K_0$ and its base change is regular.

**Exercise 23.5.3 (check).** Let $K/k$ be a separable extension. Show that $\operatorname{pdeg}k \le \operatorname{pdeg}K$, so that a separably placed subfield of an F-finite field is F-finite. Show by an example that an F-finite field can have a subfield of infinite $p$-degree.

*Hint.* A $p$-basis of $k$ is $p$-independent in $K$ (Theorem 3.2.7) and extends to a $p$-basis of $K$. For the example, the perfect closure of $\mathbb F_p(t_1, t_2, \dots)$ has $p$-degree $0$, so it is F-finite, and its subfield $\mathbb F_p(t_1, t_2, \dots)$ has infinite $p$-degree.

**Exercise 23.5.4 (computation).** Let $p = 2$ and $y = \sum_{m \ge 0}s^{2^m + m} \in \mathbb F_2[[s]]$. With the operators $C_0, C_1$ of Worked example 23.1.8, compute the first three nonzero terms of $C_0(y)$, $C_1(y)$ and $C_{(0,1)}(y) = C_0(C_1(y))$.

*Hint.* The exponents of $y$ are $1, 3, 6, 11, 20, 37, 70, \dots$, and $C_i$ keeps the exponents $n \equiv i \bmod 2$ and replaces them by $(n - i)/2$. One finds $C_0(y) = s^3 + s^{10} + s^{35} + \cdots$, $C_1(y) = 1 + s + s^5 + \cdots$ and $C_{(0,1)}(y) = 1 + s^9 + s^{130} + \cdots$.

**Exercise 23.5.5 (check).** Show that a subfield of a perfect field $K$ is separably placed in $K$ if and only if it is perfect. Conclude that for $S \subseteq K$ the hull $C_K(S)$ is the perfect closure of $\mathbb F_p(S)$ in $K$, that is, the set of $z \in K$ with $z^{p^e} \in \mathbb F_p(S)$ for some $e \ge 0$.

*Hint.* Since $K^p = K$, linear disjointness of $E$ and $K^p$ over $E^p$ means that $E^p$-independent elements of $E$ stay independent over $K$; apply this to $1$ and an element of $E \setminus E^p$.

**Exercise 23.5.6 (computation).** Compute $K_{B_0}$ for $K = \mathbb F_p((s))$ and $B_0 = \{s\}$, and for $K = \mathbb F_p(t)((s))$ with $B_0 = \{s\}$ and with $B_0 = \{s, t\}$.

*Hint.* In the first case $\{s\}$ is a $p$-basis of $K$, so $K_{B_0} = K$. In the second, the argument of Worked example 23.2.8 with $L = \mathbb F_p(t)$ gives $K^{p^e}(s) = \mathbb F_p(t^{p^e})((s))$ and $K_{\{s\}} = \mathbb F_p((s))$; for $B_0 = \{s, t\}$, show that $\{s, t\}$ is a $p$-basis of $K$, so that $K_{B_0} = K$.

**Exercise 23.5.7 (computation).** Let $L = \mathbb F_p(t_1, t_2, \dots)$, $K = L((s))$ and $y = \sum_{n \ge 1}t_n^{p^n}s^n$. Show that $y \notin K_{\{s, t_1, \dots, t_N\}}$ for every $N \ge 0$.

*Hint.* By Worked example 23.2.8 the closure is $\mathbb F_p(t_1, \dots, t_N)((s))$. Look at the coefficient of $s^{N+1}$.

**Exercise 23.5.8 (check).** Let $B_0 \subseteq B_1$ be finite $p$-independent subsets of a field $K$. Show that $K_{B_0} \subseteq K_{B_1}$. For $K = \mathbb F_p(t_1, t_2, \dots)((s))$, show that the union of the closures $K_{\{s, t_1, \dots, t_N\}}$ over $N \ge 0$ is a subfield of $K$ different from $K$.

*Hint.* $K^{p^e}(B_0) \subseteq K^{p^e}(B_1)$. The closures increase with $N$, so their union is a field; the series $\sum_{n \ge 1}t_ns^n$ is not in it.

**Exercise 23.5.9 (computation).** Let $p = 3$. Verify Theorem 23.3.3(a) for $i = 0$ up to the term $s^{13}$ by expanding both sides.

*Hint.* The exponents $(3^m - 1)/2$ are $0, 1, 4, 13$, so $a_0 = t_1^3 + t_2^9s + t_3^{27}s^4 + t_4^{81}s^{13} + \cdots$ and $a_1 = t_2^3 + t_3^9s + t_4^{27}s^4 + \cdots$. Cubing is additive in characteristic $3$.

**Exercise 23.5.10 (check).** Let $K = \mathbb F_p(s^{1/n} : n \ge 1, p \nmid n)$, inside an algebraic closure of $\mathbb F_p(s)$. Show that $K$ is countable and F-finite but not an own-hull field. So a countable F-finite field need not be an own-hull field.

*Hint.* A finite $S \subseteq K$ lies in $F = \mathbb F_p(s^{1/n})$ for some $n$ prime to $p$, and $K/F$ is separable algebraic, so $K/F$ is separable by Lemma 3.2.6 and $C_K(S) \subseteq F \ne K$. For F-finiteness apply Lemma 3.2.6 to $K/\mathbb F_p(s)$.

**Exercise 23.5.11 (extension).** Show that a finitely generated separable extension of a field of class (FU) is of class (FU).

*Hint.* Let $K'/K$ be finitely generated and separable, with a separating transcendence basis $x_1, \dots, x_d$ and $K' = K(x)(\theta)$ with $\theta$ separable algebraic over $K(x)$. Given a finite $S' \subseteq K'$, choose an F-finite separably placed $K_0 \subseteq K$ containing the finitely many elements of $K$ needed to write the elements of $S'$ and the minimal polynomial of $\theta$, and put $K_0' = K_0(x)(\theta)$. If $B$ is a $p$-basis of $K_0$, then $B \cup \{x_1, \dots, x_d\}$ is a $p$-basis of $K_0'$ (Theorem 3.2.4(a) and Lemma 3.2.6) and is $p$-independent in $K'$.

**Exercise 23.5.12 (extension).** Show that $\mathrm{Res}_1(K)$ holds for every field $K$: if $X$ is a reduced separated curve of finite type over $K$ with normalization $\nu \colon X' \to X$ and conductor $\mathfrak c \subseteq \mathcal O_X$, then $\operatorname{Bl}_{\mathfrak c}X = X'$, and $\mathfrak c$ is a strong resolution. Explain why this does not contradict Proposition 23.3.5.

*Hint.* The normalization is finite and $X'$ is regular, so $\mathfrak c\mathcal O_{X'}$ is invertible. Locally $\mathfrak c\mathcal O_{X'} = c\mathcal O_{X'}$ with $c \in \mathfrak c$; for $a = cb_0 \in \mathfrak c$ a nonzerodivisor, the chart $A[\mathfrak c/a]$ of the blowup is $B[1/b_0]$, where $B$ is the normalization of $A$. The closed subset $V(\mathfrak c)$ is the non-normal locus, which is $\operatorname{Sing}X$, and its preimage is a finite set of closed points of the regular curve $X'$. Proposition 23.3.5 is about descent to a subfield, not about resolution.

**Exercise 23.5.13 (check).** Let $A = \mathbb F_p[t]$ and let $\varphi \colon A \to K = \mathbb F_p(t^{1/p})$ be the inclusion. Show that $\varphi$ is flat but not regular, and that $K$ is not separable over $\kappa(\ker\varphi) = \mathbb F_p(t)$. So the conclusion of Proposition 23.2.10 needs the regularity of $\varphi$, not only its flatness.

*Hint.* A torsion-free module over a principal ideal domain is flat. The fibre over the prime $0$ is $K$, and $K \otimes_{\mathbb F_p(t)}\mathbb F_p(t^{1/p})$ is not reduced.
