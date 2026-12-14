---
title: Exercises
nodes: []
sources: [Ful93, Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Exercises

The label after the number says what kind of exercise it is: *check* exercises verify a step of the text, *computation* exercises ask for an explicit calculation, and *extension* exercises go beyond the text. Hints and solutions are in Appendix C. Throughout, $k$ is a field, and E6 is the pair $(\mathbb A^2_k, (xy))$ with the points $w_a$, $0 \le a \le 1$, of Section 7.3.

**Exercise 7.8.1 (check).** Let $\lvert\cdot\rvert$ be a multiplicative seminorm on a $k$-algebra $A$. Show that $\lvert -f\rvert = \lvert f\rvert$, that $\lvert f + g\rvert = \max(\lvert f\rvert, \lvert g\rvert)$ whenever $\lvert f\rvert \ne \lvert g\rvert$, and that the kernel is a prime ideal $\mathfrak p$ with $\lvert f + g\rvert = \lvert f\rvert$ for $g \in \mathfrak p$.

*Hint.* $\lvert -1\rvert^2 = 1$. If $\lvert g\rvert < \lvert f\rvert$, apply the ultrametric inequality to $f = (f + g) + (-g)$.

**Exercise 7.8.2 (check).** Let $X$ be a separated scheme of finite type over $k$ and $w \in X^\beth$ with centre $x$. Show that $\lvert u\rvert_w = 1$ for every unit $u$ of $\mathcal O_{X,x}$, and deduce that $\lvert f\rvert_w$, for $f \in \mathcal O_{X,x}$, depends only on the ideal $f\mathcal O_{X,x}$.

*Hint.* By Proposition 7.1.5(1) both $\lvert u\rvert_w$ and $\lvert u^{-1}\rvert_w$ are at most $1$, and their product is $1$.

**Exercise 7.8.3 (computation).** Show that $f \mapsto e^{\deg f}$ is a multiplicative seminorm on $k[x, y]$, hence a point $w$ of $(\mathbb A^2_k)^{\mathrm{an}}$ that is not in $(\mathbb A^2_k)^\beth$. Regard $w$ as a point of $(\mathbb P^2_k)^\beth$ (Proposition 7.1.5(3)) and find its centre.

*Hint.* In the chart $u = 1/x$, $v = y/x$ one has $\lvert u\rvert_w = e^{-1}$ and $\lvert v\rvert_w = 1$, and $\lvert g\rvert_w = e^{-\operatorname{ord}_ug}$ for $g \in k[u, v]$. The centre is the generic point of the line at infinity.

**Exercise 7.8.4 (check).** Let $w \in X^\beth$ and let $I$, $J$ be coherent ideals. Show that $\lvert I\rvert_w\lvert J\rvert_w \le \lvert I \cap J\rvert_w \le \min(\lvert I\rvert_w, \lvert J\rvert_w)$. In E6, compute the three quantities at $w_{1/2}$ for $I = (x)$, $J = (y)$, and for $I = J = (x)$, and conclude that either inequality can be strict.

*Hint.* $IJ \subseteq I \cap J \subseteq I$, and Proposition 7.1.6(2).

**Exercise 7.8.5 (computation).** Let $f = x^5 + x^2y + y^3 \in k[x, y]$. Compute $\lvert f\rvert_\alpha$ for the monomial points with weights $\alpha = (1, \sqrt3)$ and $\alpha = (1, 1)$, and find the terms of least weight in each case. For which $t > 0$ is the least weight of $f$ at $\alpha = (1, t)$ attained by more than one term?

*Hint.* Compare $5$, $2 + t$ and $3t$. The value is $e^{-(2 + \sqrt3)}$, attained by $x^2y$ alone, and $e^{-3}$, attained by $x^2y$ and $y^3$. Two terms tie at the least weight exactly for $t = 1$ and $t = 3$; the third equation $5 = 3t$ gives $t = 5/3$, where $2 + t$ is smaller.

**Exercise 7.8.6 (check).** Let $A$ be a $k$-algebra with a multiplicative seminorm $\lvert\cdot\rvert$ and $r > 0$. Prove directly that $\lvert\sum_ia_iT^i\rvert_r = \max_i\lvert a_i\rvert r^i$ is a multiplicative seminorm on $A[T]$.

*Hint.* For $f = \sum a_iT^i$ and $g = \sum b_jT^j$ let $i_0$ and $j_0$ be the least indices at which $\lvert a_i\rvert r^i$ and $\lvert b_j\rvert r^j$ are maximal. In the coefficient of $T^{i_0 + j_0}$ in $fg$ the term $a_{i_0}b_{j_0}$ is strictly larger than every other term, and Exercise 7.8.1 applies.

**Exercise 7.8.7 (computation).** Show that the conclusion of Proposition 7.2.6 fails for $\alpha = (1, 1)$ on $k[x, y]_{(x, y)}$: the monomial point with weights $(1, 1)$ in $(x, y)$ and the monomial point with weights $(1, 2)$ in $(x, y - x)$ have the same values on $x$ and $y$ and are different.

*Hint.* For the second point, $\lvert y\rvert = \lvert x + (y - x)\rvert = e^{-1}$. The two points differ on $y - x$.

**Exercise 7.8.8 (check).** Show that $\mathcal L(\mathbb A^1_k, (t))$ consists of the single point $e^{-\operatorname{ord}_0}$.

*Hint.* A bounded seminorm with $\lvert t\rvert = e^{-1}$ has $\lvert c_it^i\rvert = e^{-i}$ for $c_i \ne 0$, and these values are distinct.

**Exercise 7.8.9 (computation).** Let $(X, \pi) = (\mathbb A^2_k, (x))$, an snc pair with one component. Show that its skeleton is the single point $e^{-\operatorname{ord}_x}$, so that the retraction is constant, and that for every $c \in k$ and $s \in (0, \infty]$ the monomial point in $(x, y - c)$ with weights $(1, s)$, read as in Example 7.4.6 when $s = \infty$, lies in the link and has centre $(0, c)$. So the fibre of the retraction is the whole link, which is not a point.

*Hint.* There is one stratum, $D = \{x = 0\}$, with $m = 1$, and $\Delta_D$ is a point. Compare Theorem 7.5.3(4), which needs a stratum that is a closed point.

**Exercise 7.8.10 (check).** Let $(X, \pi)$ be a pair and $n \ge 1$. Show that $w \mapsto w^{1/n}$, which sends $\lvert\cdot\rvert_w$ to $\lvert\cdot\rvert_w^{1/n}$ on the same residue field, is a homeomorphism $\mathcal L(X, \pi) \to \mathcal L(X, \pi^n)$ that commutes with the reduction maps of all models. If $(X, \pi)$ is an snc pair, show that it maps $\operatorname{Sk}(X, \pi)$ onto $\operatorname{Sk}(X, \pi^n)$, sending $\Phi_S(\alpha)$ to the point with coordinates $\alpha/n$.

*Hint.* $\lvert\pi^n\rvert_{w^{1/n}} = \lvert\pi\rvert_w$, and $w^{1/n}$ has the same centres as $w$. The multiplicities of $\pi^n$ are $nm_i$.

**Exercise 7.8.11 (computation).** In E6, find the limit of $w_a$ as $a \to 1$ and its centre. Deduce that $\operatorname{red}_X$ is not continuous on the link.

*Hint.* For $f = \sum c_{ij}x^iy^j$, $\lvert f\rvert_{w_a} = \max e^{-(ai + (1 - a)j)}$ tends to $e^{-\operatorname{ord}_xf} = \lvert f\rvert_{w_1}$. The centre of $w_a$ is the origin for $0 < a < 1$, and that of $w_1$ is the generic point of $D_1 = \{x = 0\}$.

**Exercise 7.8.12 (extension).** In E6, let $c \in k^\times$. Show that the point $u_\infty$ of Example 7.4.6 is the only point of the link with kernel $(y - c)$, and that $f \mapsto e^{-\operatorname{ord}_tf(t, t)/2}$ is the only point of the link with kernel $(y - x)$. Show that the latter is the limit, as $s \to \infty$, of the monomial points in $(x, y - x)$ with weights $(1/2, s)$, $s \ge 1/2$, which lie in the link and have kernel zero.

*Hint.* A point with kernel $(y - c)$ is a bounded seminorm on $k[x, y]/(y - c) = k[x]$ with $\lvert x\rvert = e^{-1}$; use Exercise 7.8.8. For kernel $(y - x)$ the value of $x$ is $e^{-1/2}$. For the limit, argue as in Example 7.1.7 with the expansion in $x$ and $y - x$.

**Exercise 7.8.13 (check).** In E6, show that $r(w) = w_{a(w)}$ with $a(w) = -\log\lvert x\rvert_w$ for every point $w$ of the link, and deduce directly that $r$ is continuous and that $r(w) = w$ if and only if $w$ lies in the skeleton.

*Hint.* If the centre of $w$ is not on $D_1$, then $x$ is a unit there and $\lvert x\rvert_w = 1$. For continuity use Proposition 7.3.4 and the continuity of $a \mapsto \lvert f\rvert_{w_a}$.

**Exercise 7.8.14 (computation).** Compute the skeleton of $(\mathbb A^3_k, (xyz))$ and of $(\mathbb A^2_k, (x^2y))$, with their cells and vertices.

*Hint.* The first is a triangle with vertices $e^{-\operatorname{ord}_x}$, $e^{-\operatorname{ord}_y}$, $e^{-\operatorname{ord}_z}$ and one cell for each stratum. The second is the segment $\{2\alpha_1 + \alpha_2 = 1\}$ with vertices $e^{-\operatorname{ord}_x/2}$ and $e^{-\operatorname{ord}_y}$.

**Exercise 7.8.15 (computation).** Let $W = \operatorname{Bl}_0\mathbb A^3_k$ with exceptional divisor $E$ and $\pi = (xyz)$. Compute $\operatorname{ord}_E(xyz)$ and $w_E$, and check Proposition 7.6.5: the skeleton of $W$ is the triangle of Exercise 7.8.14, subdivided into three triangles from the barycentre.

*Hint.* On the chart $y = xy_1$, $z = xz_1$ one has $xyz = x^3y_1z_1$, so $\operatorname{ord}_E(xyz) = 3$ and $w_E = \Phi_{\{0\}}(1/3, 1/3, 1/3)$.

**Exercise 7.8.16 (extension).** Let $X$ be Noetherian and $\pi$, $\pi'$ coherent ideals with $\sqrt\pi = \sqrt{\pi'}$. Show that $w \mapsto w^{t(w)}$, with $t(w) = -1/\log\lvert\pi'\rvert_w$, is a homeomorphism $\mathcal L(X, \pi) \to \mathcal L(X, \pi')$ that preserves centres, and that it agrees with the map of Exercise 7.8.10 when $\pi' = \pi^n$.

*Hint.* There is $N \ge 1$ with $\pi'^N \subseteq \pi$ and $\pi^N \subseteq \pi'$, so $e^{-N} \le \lvert\pi'\rvert_w \le e^{-1/N}$ on $\mathcal L(X, \pi)$ and $t$ is continuous with values in $[1/N, N]$. The inverse is given by the same formula with $\pi$ and $\pi'$ exchanged.

**Exercise 7.8.17 (computation).** Let $X = V(z^2 - xy) \subseteq \mathbb A^3_k$ with $\pi = (z)$, the toric surface E2a with $N = \{n \in \mathbb Z^2 : n_1 + n_2 \equiv 0 \bmod 2\}$. Following Example 7.5.7, show that the link retracts onto the segment $P_\sigma$ from $(2, 0)$ to $(0, 2)$, that the ray through $(1, 1)$ gives the minimal resolution, and that its vertex $\lvert\cdot\rvert_{(1,1)}$ is $e^{-\operatorname{ord}_E}$ for the exceptional curve $E$. Find coordinates on the chart of the cone spanned by $(2, 0)$ and $(1, 1)$.

*Hint.* The dual basis is $(\tfrac12, -\tfrac12)$, $(0, 1)$, giving $s = z/y$, $t = y$, $x = s^2t$, $z = st$ and $\pi = (st)$.

**Exercise 7.8.18 (extension).** In E6, let $0 < a < 1$ be rational and $F_a = r^{-1}(w_a) = \{w_a\} \cup \bigcup_qB_q$ as in Example 7.5.6(6). Show that every neighbourhood of $w_a$ in $F_a$ contains all but finitely many of the sets $B_q$.

*Hint.* A basic neighbourhood is defined by finitely many functions $f$. For one $f$, write its part of least weight as a monomial times $h(v)$, with $v$ as in Example 7.5.6(6). If $q$ is not a zero of $h$, then $\lvert h(v)\rvert_w = 1$ and $\lvert f\rvert_w = \lvert f\rvert_{w_a}$ for every $w \in B_q$.
