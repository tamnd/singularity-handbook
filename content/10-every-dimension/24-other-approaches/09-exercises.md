---
title: Exercises
nodes: []
sources: []
status: drafted
drafted_by: writer
reviewed_by: []
---
## Exercises

The exercises are of three kinds: checks of statements in the text, computations with the examples of the chapter, and extensions. A hint follows each exercise. Throughout, $k$ is a field and $p$ is its characteristic when it is positive.

**Exercise 24.9.1 (computation).** Let $S = \langle 7, 15, 19, 32\rangle$ be the semigroup of Proposition 24.1.2. List the elements of $\langle 7, 15, 19\rangle$ that are at most $32$, and show that $32$ is not among them. Deduce that none of the four generators of $S$ is a sum of two nonzero elements of $S$, so that $S$ needs all four generators.

*Hint.* The elements of $\langle 7, 15, 19\rangle$ up to $32$ are $0, 7, 14, 15, 19, 21, 22, 26, 28, 29, 30$. For $32 = 7a + 15b + 19c$ try $c = 0, 1$ and $b = 0, 1, 2$. A sum of two nonzero elements of $S$ that equals $7$, $15$ or $19$ would involve only the generators $7$, $15$, $19$, and there is none.

**Exercise 24.9.2 (check).** Let $k$ have characteristic $2$ and $f = z^2 + g(x, y, w)$, as in Proposition 24.1.2. Show that the second Hasse derivative $D_z^{(2)}f$ equals $1$. Deduce that $f$ has order at most $2$ at every point of $\mathbb A^4_k$, so that the locus of order $2$ of $f$ is its locus of maximal order.

*Hint.* $D_z^{(2)}z^2 = \binom22 = 1$ and $D_z^{(2)}g = 0$. If $f$ had order at least $3$ at a point $a$, every Hasse derivative of $f$ of order at most $2$ would vanish at $a$.

**Exercise 24.9.3 (check).** Let $k$ be perfect, $q = p$, $F \in k[x_1, \dots, x_m]$ and $\Delta = \{1, \dots, r\}$. Show that $d_\Delta(F)$ of Definition 24.2.1 equals the residual order of $z^p + F$ of Definition 1.4.4 for $E = V(x_1\cdots x_r)$.

*Hint.* The cleaning $z \mapsto z + u$ of Definition 1.4.4 removes exactly the terms of $F$ with exponent in $p\mathbb N^m$, so the cleaned $F$ is $C_p(F)$. The exponents $a_i$ of Definition 1.4.4 are the least exponents $r_i$ of $x_i$ in the terms of $C_p(F)$.

**Exercise 24.9.4 (computation).** Let $p = 2$, $e = 3$, $q = 8$ and $m_0 = 12$. Find the integer $h = p^v$ of Step 1 (ii) of the proof of Theorem 24.2.2, and check that $\binom{12}h$ is odd. Which of Steps 6 and 7 applies to a clean $F$ of order $12$?

*Hint.* $12 = 2^2 \cdot 3$, so $h = 4$, and $\binom{12}4 = 495$. Since $8 \nmid 12$, Step 6 applies, with the operator $\Theta^{(4)}$, and the proof gives $d' \le d$.

**Exercise 24.9.5 (computation).** Let $k = \mathbb F_2(a)$ with $a$ transcendental over $\mathbb F_2$, $q = 4$ and $F = ax^4 + x^3y^2$. Show that no change $z \mapsto z + h(x, y)$ with $h \in k[x, y]$ removes the term $ax^4$ from $z^4 + F$, and that $C_4(F) = x^3y^2$. For $\Delta = \{1, 2\}$ compute $d_\Delta(F)$. Then apply the point chart $\pi_{1, 0}$, write $\pi(F) = x^4F'$, and compute $C_4(F')$ and $d_{\Delta'}(F')$.

*Hint.* The coefficient of $x^4$ in $h^4$ is a fourth power in $k$, and $a$ is not one. Here $r = (3, 2)$ and $d = 0$. The chart gives $F' = a + xy^2$, $\Delta' = \{1, 2\}$, $C_4(F') = xy^2$ and $d' = 0$.

**Exercise 24.9.6 (computation).** Let $k$ have characteristic $2$ and $D = x\partial_y$ on $k[x, y]$. Blow up the origin. On the chart $y = xy_1$ show that $D$ extends to the derivation $\partial_{y_1}$ of $k[x, y_1]$. On the chart $x = x_1y$ show that $D(y) = x_1y$ and $D(x_1) = -x_1^2$, so that $D = x_1(y\partial_y - x_1\partial_{x_1})$. Check that $D^2 = 0$ on both charts.

*Hint.* Use $D(y_1) = D(y)/x$ and $D(x_1) = (D(x)y - xD(y))/y^2$. On the second chart write $D = x_1E$ with $E = y\partial_y + x_1\partial_{x_1}$ in characteristic $2$; then $D^2 = x_1^2(E + E^2)$, and $E^2 = E$ because $E$ multiplies a monomial of degree $s$ by $s$ and $s^2 \equiv s \bmod 2$.

**Exercise 24.9.7 (computation).** Let $A = k[x, y, z]/(z^2 - x^2y)$ over any field $k$. Show that $A$ is not normal, that $w = z/x$ is integral over $A$, and that the normalization of $A$ is $k[x, w]$, a polynomial ring, with $y = w^2$ and $z = xw$. In characteristic $2$ the surface is of the form $z^p = f$; describe its arcs by Proposition 24.4.2.

*Hint.* $w^2 = y$. The ring $k[x, w]$ contains $A$, has the same fraction field and is normal. In characteristic $2$ an arc $(x(t), y(t))$ lifts if and only if $\frac{d}{dt}(x(t)^2y(t)) = x(t)^2y'(t) = 0$.

**Exercise 24.9.8 (check).** Let $k$ be any field of characteristic $p$ and $g = \sum_ig_it^i \in k[[t]]$. Show that $g$ is a $p$-th power in $k[[t]]$ if and only if $g' = 0$ and $g_{pj} \in k^p$ for every $j$. Give an example over $k = \mathbb F_p(a)$ of a series with $g' = 0$ that is not a $p$-th power.

*Hint.* Use formula (1) of the proof of Proposition 24.4.2. The constant $g = a$ works.

**Exercise 24.9.9 (extension).** Let $X$ be an integral scheme of finite type over $k$ with function field $K$, let $K' \supseteq k$ be a field, and let $\gamma \colon \operatorname{Spec}K'[[t]] \to X$ be an arc whose generic point maps to the generic point of $X$. Let $c$ be the image of the closed point of $\operatorname{Spec}K'[[t]]$. Show that $f \mapsto \operatorname{ord}_tf(\gamma)$ extends to a valuation of $K$, trivial on $k$, with value group in $\mathbb Z$, that dominates $\mathcal O_{X, c}$. Show that it is a discrete valuation of rank one if and only if $c$ is not the generic point of $X$, and give an example with $X = \mathbb A^1_k$ where it is trivial.

*Hint.* Let $c$ be the image of the closed point. The map $\mathcal O_{X, c} \to K'[[t]]$ is local, and it is injective because the generic point of $\operatorname{Spec}K'[[t]]$ maps to the generic point of $X$, so the preimage of the zero ideal is the zero ideal. So it extends to $K \to K'((t))$, and the $t$-adic valuation restricts to a valuation of $K$ with value group a subgroup of $\mathbb Z$ that dominates $\mathcal O_{X, c}$. If $c$ is not the generic point, a nonzero element of $\mathfrak m_c$ maps into $tK'[[t]]$, so the value group is not zero. For the example, take $K' = k(a)$ with $a$ transcendental over $k$ and the constant arc $x \mapsto a$.

**Exercise 24.9.10 (check).** Let $L/K$ be a purely inseparable extension of degree $p$. Show that $\operatorname{Tr}_{L/K} = 0$. Deduce that for the $p$-alteration $\varphi$ of Worked example 24.5.5, the composite of pullback and trace $K \to L \to K$ is multiplication by $p$, hence zero, so that the argument of Section 24.5 that pulls a class back along an alteration and pushes it forward gives nothing unless $p$ is inverted.

*Hint.* $L = K(\alpha)$ with minimal polynomial $T^p - \alpha^p$. Its second coefficient is $0$, so $\operatorname{Tr}(\alpha^i) = 0$ for $1 \le i \le p - 1$, since $\alpha^i$ also generates $L$; and $\operatorname{Tr}(1) = p = 0$.

**Exercise 24.9.11 (computation).** In Worked example 24.6.3 take $p = 3$. Show that $i = 1$, that $s_1 = u^2v^{-1}$ and $t_1 = u^{-1}v^2$, and that $v_0(s_1) = 2 - \sqrt2$ and $v_0(t_1) = 2\sqrt2 - 1$. Express $x$, $y$ and $z$ as monomials in $s_1$ and $t_1$.

*Hint.* $3(2 - \sqrt2) \approx 1.757$. The formulas of Step 4 give $x = s_1^2t_1$, $y = s_1t_1^2$ and $z = s_1t_1$.

**Exercise 24.9.12 (computation).** Let $H = V(x_1y - zt) \subseteq \mathbb A^4_k$ as in Worked example 24.7.2, and let $\Pi = V(x_1, z)$, a plane in $H$ through the origin. Show that the blowup of $H$ along $\Pi$ is regular, and that its fibre over the origin is a projective line. Do the same for $V(x_1, t)$. Show that the two blowups are not isomorphic over $H$, and that each gives, after gluing with the join $J$ away from $P$, a regular scheme that dominates $X_1$ and $X_2$.

*Hint.* On the chart $x_1 = za$ the strict transform is $t = ay$, with coordinates $z, a, y$. On the chart $z = x_1b$ it is $y = bt$, with coordinates $x_1, b, t$. Away from the origin $\Pi$ is a Cartier divisor of a regular scheme, so its blowup is an isomorphism there. For the last part compare the strict transforms of $\Pi$ in the two blowups.

**Exercise 24.9.13 (extension).** Let $X$ be an integral scheme of finite type over $k$ with function field $K$. Show that the set of valuation rings $V \in \operatorname{ZR}(K/k)$ that have a centre on $X$ at a regular point is open in $\operatorname{ZR}(K/k)$. Use this to restate Proposition 24.7.1 as the statement that finitely many such open sets, for finitely many modifications of $X$, cover the valuations with a centre on $X$.

*Hint.* The regular locus $U$ of $X$ is open [Mat, Section 32]. Cover $U$ by affine opens $\operatorname{Spec}B$ with $B$ finitely generated over $k$; the valuations centred in $\operatorname{Spec}B$ form the basic open set $\operatorname{ZR}(K/B)$.
