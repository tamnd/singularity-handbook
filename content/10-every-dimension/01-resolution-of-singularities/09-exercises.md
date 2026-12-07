---
title: Exercises
nodes: []
sources: [Mat, Har]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Exercises

The label after the number says what kind of exercise it is: *check* exercises verify a step of the text, *computation* exercises ask for an explicit calculation, and *extension* exercises go beyond the text. Hints and solutions are in Appendix C.

**Exercise 1.9.1 (check).** Let $k$ be a field. Show that every point of $\mathbb A^n_k$ is regular.

*Hint.* At a closed point, the maximal ideal $\mathfrak m$ of $k[x_1, \dots, x_n]$ has residue field finite over $k$ by the Nullstellensatz. Show by induction on $i$ that $\mathfrak m = (f_1, \dots, f_n)$, where $f_i$ is a polynomial in $x_1, \dots, x_i$, monic in $x_i$, whose image in $\big(k[x_1, \dots, x_{i-1}]/(\mathfrak m \cap k[x_1, \dots, x_{i-1}])\big)[x_i]$ is the minimal polynomial of the class of $x_i$. For a point that is not closed, use that a localization of a regular local ring at a prime is regular [Mat, Theorem 19.3].

**Exercise 1.9.2 (computation).** Find the normalizations of the plane curves $y^2 = x^5$ and $y^3 = x^4$ over a field $k$. In each case compute the conductor and the number $\delta = \dim_k (\tilde A / A)$.

*Hint.* For the first curve put $t = y/x^2$, so $t^2 = x$ and $A = k[t^2, t^5]$; for the second put $t = y/x$, so $t^3 = x$ and $A = k[t^3, t^4]$. The number $\delta$ is the number of gaps of the semigroups $\langle 2, 5 \rangle$ and $\langle 3, 4 \rangle$ of $\mathbb N$, and the conductor is $t^c k[t]$ for the least $c$ such that every integer $\ge c$ lies in the semigroup.

**Exercise 1.9.3 (computation).** Let $p$ be an odd prime and $k = \mathbb F_p(t)$. Show that the curve $X = V(y^2 - x^p + t) \subseteq \mathbb A^2_k$ is regular and is not smooth over $k$. Show that over $k(t^{1/p})$ it has exactly one singular point, and identify it for $p = 3$.

*Hint.* Follow Example 1.1.7. The Jacobian is $(0, 2y)$, the only non-smooth point is $P = (y, x^p - t)$, and $f \equiv -(x^p - t) \pmod{P^2}$. Over $k(s)$ with $s^p = t$, the equation becomes $y^2 = (x - s)^p$.

**Exercise 1.9.4 (check).** Let $\pi \colon M' \to M$ be an embedded resolution of $X \subseteq M$ (Definition 1.2.3), with strict transform $X'$. Show that $\pi|_{X'} \colon X' \to X$ is a resolution of $X$ in the sense of Definition 1.1.3.

*Hint.* The strict transform $X'$ is the closure in $M'$ of $\pi^{-1}(X \setminus \operatorname{Sing} X)$. Properness: $X' \to M' \to M$ is proper and factors through $X$. Isomorphism over $\operatorname{Reg} X$: $\pi$ is an isomorphism over the open set $M \setminus \operatorname{Sing} X$, which meets $X$ in $\operatorname{Reg} X$, and $X'$ coincides with $\pi^{-1}(X)$ over it.

**Exercise 1.9.5 (computation).** Let $D = V(x(x - y^2)) \subseteq \mathbb A^2_k$, the tangent pair of Section 1.2. Blow up the origin and show that the reduced total transform of $D$ is not an snc divisor. Then blow up the point where it fails, and show that the reduced total transform is now an snc divisor.

*Hint.* In the chart $x = x_1 y$ the total transform is $V(y^2 x_1 (x_1 - y))$: three regular curves through one point of a surface. In the chart $x_1 = x_2 y$ of the second blowup, the strict transforms of the two branches are $V(x_2)$ and $V(x_2 - 1)$, and they no longer meet.

**Exercise 1.9.6 (check).** Let $J$ be a strong resolution of a reduced Noetherian scheme $X$, with $\pi \colon W = \operatorname{Bl}_J X \to X$. Show that at each $y \in \pi^{-1}(V(J))$, with $z_1, \dots, z_r$ as in Definition 1.2.1, there are integers $a_i \ge 1$ such that $J\mathcal O_{W,y} = (z_1^{a_1} \cdots z_r^{a_r})$. Compute the exponents for the cusp in Example 1.2.11 and for the surface of Example 1.5.3.

*Hint.* The ideal $J\mathcal O_W$ is invertible and $V(J\mathcal O_W) = \pi^{-1}(V(J))$; apply Proposition 1.2.10.

**Exercise 1.9.7 (computation).** In Example 1.4.5, compute the residual order of the strict transform at the points of the new exceptional plane in the chart $x = x_1 y$, $z = y z_1$, and check that the result is symmetric to that of the chart computed in the text.

*Hint.* The polynomial $F = x^3 y + x y^3$ and the divisor $E = V(xy)$ are symmetric under $x \leftrightarrow y$.

**Exercise 1.9.8 (computation).** Verify the identities $f(\gamma(t)) = 0$ and $\partial f/\partial u\,(\gamma(t)) = 0$, $u = x, y, w, z$, of Proposition 1.4.2. List the elements of the semigroup $\langle 7, 15, 19 \rangle \subseteq \mathbb N$ up to $32$, and show that $32$ is not among them.

*Hint.* The elements up to $32$ are $0, 7, 14, 15, 19, 21, 22, 26, 28, 29, 30$.

**Exercise 1.9.9 (check).** In Example 1.4.8, show that $\vartheta = \sum_{i \ge 1} x^{-1/p^i}$ satisfies $\vartheta^p - \vartheta = x^{-1}$, that the roots of $T^p - T - x^{-1}$ are $\vartheta + i$ for $i \in \mathbb F_p$, and that the partial sums $s_m$ satisfy $v(\vartheta - s_m) = -1/p^{m+1}$.

*Hint.* Frobenius is additive and fixes $\mathbb F_p$; and $(\vartheta + i)^p - (\vartheta + i) = \vartheta^p - \vartheta$ for $i \in \mathbb F_p$.

**Exercise 1.9.10 (computation).** Show that $K = \mathbb F_p(t_1, t_2, \dots)$ is not F-finite.

*Hint.* For each $m$, show that the $p^m$ monomials $t_1^{a_1} \cdots t_m^{a_m}$ with $0 \le a_i < p$ are linearly independent over $K^p$: reduce to the field $\mathbb F_p(t_1, \dots, t_N)$ for $N \ge m$ large, and use that $\mathbb F_p(t_1, \dots, t_N)$ has degree $p^N$ over its $p$-th powers (Section 3.2).

**Exercise 1.9.11 (extension).** (a) Show that a field is perfect if and only if it is F-finite with $[k : k^p] = 1$. (b) Show that $\{t\}$ is a $p$-basis of $\mathbb F_p((t))$, that is, the elements $1, t, \dots, t^{p-1}$ form a basis over $\mathbb F_p((t))^p$. (c) Let $k$ be F-finite. Show that $k((t))$ is F-finite with $[k((t)) : k((t))^p] = p\,[k : k^p]$.

*Hint.* For (b), $\mathbb F_p((t)) = \bigoplus_{i < p} t^i \mathbb F_p((t^p))$ (Example 1.6.3). For (c), $k((t))^p = k^p((t^p))$, and a basis of $k$ over $k^p$ together with $1, t, \dots, t^{p-1}$ gives a basis.

**Exercise 1.9.12 (computation).** Let $k$ have characteristic $2$. Show that the curve $y^2 = x^3 + x^2$ becomes the cusp $y'^2 = x^3$ after a linear change of coordinates. Show that in characteristic $3$ the same curve has two branches at the origin, and that its normalization has two points over the origin.

*Hint.* In characteristic $2$, $y^2 + x^2 = (y + x)^2$. In characteristic $3$ use Example 1.1.8, which works whenever the characteristic is not $2$.

**Exercise 1.9.13 (extension).** Show that the composite of the three point blowups of Example 1.2.11 is the blowup of $\mathbb A^2_k$ along a single ideal of $k[x, y]$ supported at the origin, and that this ideal cannot be radical.

*Hint.* Over an algebraically closed field the composite is a birational projective morphism, so [Har, Theorem II.7.17] applies. For a general field use the construction of Section 6.1; Exercise 6.7.3 asks for the ideal explicitly. For the second assertion, see the end of Example 1.2.11.

**Exercise 1.9.14 (check).** Prove the composition rule for Hasse derivatives in one variable,
$$D^{(a)} D^{(b)} = \binom{a + b}{a} D^{(a + b)},$$
and deduce that in characteristic $p$ the $p$-fold composite of $D^{(1)} = \partial/\partial x$ is zero, while $D^{(p)} \ne 0$.

*Hint.* Check the identity on monomials $x^c$, where it says $\binom{c}{b}\binom{c - b}{a} = \binom{a + b}{a}\binom{c}{a + b}$. Then $(D^{(1)})^p = p!\, D^{(p)}$.

**Exercise 1.9.15 (extension).** Let $X = V(y^2 - x^3 - t)$ over $k = \mathbb F_3(t)$, the regular curve of Example 1.1.7. Show that $X_K$ is regular for the separable extension $K = \mathbb F_3(t, u)$ of $k$, and for the separable algebraic extension $K = k(\sqrt{t})$, but not for $K = k(t^{1/3})$. Relate this to the proof of Theorem 1.6.6.

*Hint.* Repeat the computation of Example 1.1.7 over $K$: it only uses that $t$ is not a cube in $K$. In $k(\sqrt t)$, an element $g$ with $g^3 = t$ would give $k(g) \subseteq k(\sqrt t)$ of degree $3$ over $k$, which is impossible.
