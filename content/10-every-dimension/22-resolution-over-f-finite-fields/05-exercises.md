---
title: Exercises
nodes: []
sources: [Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Exercises

The label after the number says what kind of exercise it is: *check* exercises verify a step of the text, *computation* exercises ask for an explicit calculation, and *extension* exercises go beyond the text. Each exercise is followed by a hint. Exercises 8.7.13, 8.7.15 and 8.7.16 belong with this chapter as well: they treat finite extensions of the ground field and the statements $\mathrm M_1$ and $\mathrm F_1$.

**Exercise 22.5.1 (check).** Let $X = \operatorname{Spec}k[x, y]/(y^2)$. Show that $\operatorname{Reg}X$ is empty, and that a proper morphism $\pi \colon Y \to X$ satisfying conditions 1 to 3 of Definition 1.1.3 must have $Y = \emptyset$. Show that every morphism from a reduced scheme to $X$ factors through $X_{\mathrm{red}} = \mathbb A^1_k$. Explain why Theorem 22.1.1 and Definition 1.1.3 assume $X$ reduced.

*Hint.* The annihilator of $y$ is $(y)$, which lies in every prime, so $y$ is a nonzero nilpotent in every local ring of $X$. Condition 3 asks that the empty set be dense in $Y$.

**Exercise 22.5.2 (check).** Let $A = k[x, y]/(y^2 - x^3)$ and let $V$ be the valuation ring of $K = k(t)$, $t = y/x$, at $t = 0$, so that $v(x) = 2$ and $v(y) = 3$. Show that the local ring of $A$ at the centre of $V$ is not regular, that the integral closure of $A$ is $B = k[t]$, and that $B_{\mathfrak m_V \cap B} = V$, as in Proposition 22.3.1. Write $\psi = y^2 - x^2$ as a unit of $V$ times a power of $t$.

*Hint.* $x = t^2$ and $y = t^3$. The ideal $(x, y)$ needs two generators while $\dim A = 1$. For the last part, $y^2 - x^2 = t^4(t^2 - 1)$.

**Exercise 22.5.3 (check).** Show that Corollary 22.2.5, for valuation rings $V$ of rank one, follows from Statement $\mathrm M_n(k)$ alone, without Theorem 22.1.1, and that in this case the monomials can be taken in $\operatorname{rr}(V)$ parameters. Explain why the argument does not apply to valuations of rank two.

*Hint.* For part (1) take $\Psi = \emptyset$ in Statement M, for part (2) the given $\Psi$. Statement M is stated only for rank one.

**Exercise 22.5.4 (computation).** Let $k$ have characteristic $3$ and $X = V(z^3 - xy) \subseteq \mathbb A^3_k$, the surface E2b. Show that the blowup of the origin is regular, and that its exceptional curve consists of two lines meeting in one point. Compare with the toric description of E2 in Section 22.2, where the rays through $(1, 2)$ and $(2, 1)$ subdivide the cone. Show that for $p \ge 5$ the blowup of the origin of $V(z^p - xy)$ is not regular, and find its singular point.

*Hint.* In the chart $x = zx'$, $y = zy'$ the equation becomes $z^{p-2} = x'y'$. In the chart $y = xy'$, $z = xz'$ it becomes $y' = x^{p-2}z'^p$, a plane.

**Exercise 22.5.5 (computation).** Let $A = k[x, y]/(y^2 - x^2(x + 1))$, the node. Show that the blowup of $(x, y)$ is $\operatorname{Spec}k[t]$ with $t = y/x$, $x = t^2 - 1$, $y = t(t^2 - 1)$, and that it is the normalization of $A$. Show that the conductor of $A$ in $k[t]$ is $(x, y)$. Compare the preimage of the origin for $p \ne 2$ and for $p = 2$.

*Hint.* The chart where $y$ generates is contained in the chart where $x$ generates, since $x/y = 1/t$ there. The preimage of the origin is $V(t^2 - 1)$, two points if $p \ne 2$ and the double point $V((t + 1)^2)$ if $p = 2$.

**Exercise 22.5.6 (extension).** Let $k$ be any field and $(X, B)$ a pair over $k$ with $\dim X \le 1$. Let $\mathfrak c \subseteq \mathcal O_X$ be the conductor of $\mathcal O_X$ in the normalization $\tilde X$. Show that $\operatorname{Bl}_{\mathfrak c}X \cong \tilde X$ over $X$ and that $\mathfrak c$ is a strong resolution of $(X, B)$. Show that for every coherent ideal $I$ with $V(I) \subseteq B$ the ideal $I\mathcal O_{\tilde X}$ is invertible and locally a power of a local equation of the preimage of $B$. Conclude that the conclusions of Theorem 22.1.1 hold for $n \le 1$ with no hypothesis.

*Hint.* For a local ring $R$ of $X$, the integral closure $R'$ is semilocal and its local rings are discrete valuation rings or fields, so $R'$ is a principal ideal ring and the conductor, an ideal of $R'$, is $hR'$ with $h \in \mathfrak c$; the same holds on an affine neighbourhood. Apply Proposition 6.2.11(1) with $A = R'$ and $g = h$. The non-normal locus $V(\mathfrak c)$ lies in $\operatorname{Sing}X \subseteq B$, and in dimension at most one it is equal to $\operatorname{Sing}X$ (Proposition 1.1.5).

**Exercise 22.5.7 (computation).** Let $k = \mathbb F_2(s)$ and $X = \operatorname{Spec}k[x, y]/(y^2 + x^3 + s)$. Show with the absolute Jacobian criterion that $X$ is regular. Find the closed point $Q$ at which the relative Jacobian matrix vanishes, and its residue field. Show that after base change to $k' = k(s^{1/2})$ the curve acquires a cusp over $Q$, and resolve it.

*Hint.* The columns $\partial_x$, $\partial_y$, $\partial_s$ give $(x^2, 0, 1)$. Over $k'$, with $\sigma^2 = s$, the equation is $(y + \sigma)^2 + x^3 = 0$; compare Worked example 22.1.5(b) in characteristic $3$.

**Exercise 22.5.8 (computation).** Let $k = \mathbb F_p(s)$ and $X = \operatorname{Spec}A$, $A = k[x, y]/(x^p + y^p - s)$. Show that $X$ is regular, that $k' = k(s^{1/p})$ embeds in $A$, and that $X \cong \mathbb A^1_{k'}$ as schemes. Show that $X \times_k k'$ is not reduced, and compute its reduction.

*Hint.* Put $\sigma = x + y \in A$; then $\sigma^p = s$ and $A = k'[x]$. Over $k'$ the equation is $(x + y - s^{1/p})^p = 0$.

**Exercise 22.5.9 (computation).** Let $A = k[x, y]$, let $v$ be the order of vanishing at the origin, $v(f) = \max\{m : f \in (x, y)^m\}$, and $\Psi = \{x, y\}$. Show that $\operatorname{rr}(v) = 1$, so that the local ring $R = k[x, y]_{(x, y)}$ does not satisfy the conclusion of $\mathrm M_2(k)$ in the form of Section 8.3, although $x$ and $y$ are monomials in its regular system of parameters. Carry out Step 6 of the proof of Proposition 22.3.2, and show that the resulting ring $R'$ has dimension $1$.

*Hint.* Here $v(x) = v(y) = 1$, so $a = b = 1$ at once. With $w = y/x$, the residue of $w$ is transcendental over $k$, the centre of $v$ on $k[x, w]$ is the prime $(x)$, and $R' = k[x, w]_{(x)}$.

**Exercise 22.5.10 (computation).** Let $p \ge 5$, let $v$ be the valuation of Example 18.3.9 on $K = k(x, y)$, and let $\Psi = \{x, y\}$, $A = k[x, y]$. Run Steps 5 and 6 of the proof of Proposition 22.3.2. Show that one step of each kind is needed, that the result is $B' = k[y, u]$ with $u = x/y^2$, that the centre of $v$ on $B'$ is the maximal ideal $(y, u - 1)$, and that $v(u - 1) = \frac16$. Deduce that for $\Psi = \{x, y, x - y^2\}$ the algorithm continues.

*Hint.* Write $y = x^{1/2}(1 + \delta)$ with $\delta = x^{1/6} + \dots$. Then $u = (1 + \delta)^{-2}$, which has residue $1$, and $u - 1 = -2\delta + \dots$. Also $x - y^2 = y^2(u - 1)$.

**Exercise 22.5.11 (computation).** Keep the notation of Worked example 22.3.6, and let $K'' = K(z)$ with $z^2 = y$, the function field of $X = V(z^2 - y) \cong \mathbb A^2_k$. Show that $v$ has exactly one extension $v''$ to $K''$, with $v''(z) = \frac14$, that $\operatorname{cork}(v'') = 1$, and that $v''$ is thick. Show that the centre of $v''$ on $X$ is a regular point. What does this say about the points at which the method of the book needs a flow?

*Hint.* $\frac14 \notin G$, and Steps 3 and 4 of Worked example 22.3.6 apply with $xy$ replaced by $y$. The method asks for property (R) at every valuative point of the link of every frame, and the centre being regular does not remove the point from the link of a pair. Compare the pairs $(X, V(x))$ and $(X, V(xz))$: compute the codimension of Definition 11.1.10 at the centre in each case, and decide from clause (R3) of Definition 8.4.1 in which case a flow is asked for.

**Exercise 22.5.12 (check).** In Worked example 22.3.6, show that the chart of $X_1$ with coordinates $y$, $z'' = z/y$ is $\operatorname{Spec}k[y, z'']$ with $x = yz''^2$, so that $K' = k(y, z'')$. Show that $v'(y) = \frac12$, $v'(z'') = \frac14$, and that $\Gamma_{v'} = G + \frac14\mathbb Z$. Check the computation of the codimension in Step 6 with Definition 11.1.10.

*Hint.* $\frac34 = \frac12 + \frac14$ and $\frac12 \in G$. At the centre the boundary is $V(y)$, and with the trivial torus and the empty chain $Y_z$ is the closure of the point.

**Exercise 22.5.13 (extension).** Let $R$ be the local ring at the centre of a rank one valuation $v$ with $\operatorname{rr}(v) = 1$ on an affine model, regular with regular system of parameters $z_1, \dots, z_d$, and let every $\psi \in \Psi$ be a unit times a Laurent monomial in $z_1, \dots, z_d$. Extend Steps 5 and 6 of the proof of Proposition 22.3.2 to any $d$: produce an affine model $B'$ and a regular system of parameters of its local ring at the centre in which every $\psi$ is a unit times a power of one parameter. Explain why the argument fails if $\operatorname{rr}(v) = 2$ and $d = 3$, and how this bears on Remark 22.3.3.

*Hint.* Write $v(z_i) = n_i\gamma$ with positive integers $n_i$. If two of the $n_i$ that occur in $\Psi$ are equal, their quotient is a unit at the new centre; otherwise divide the parameter with the largest $n_i$ by the one with the smallest. Use Steps 1 and 2 of the proof of Proposition 6.3.7 with $s = 2$, and show that $\sum n_i$ over the parameters that occur decreases. For $\operatorname{rr}(v) = 2$ the values span a group of rank two and there is no such integer to decrease.
