---
title: Exercises
nodes: []
sources: [HS, Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Exercises

The label after the number says what kind of exercise it is: *check* exercises verify a step of the text, *computation* exercises ask for an explicit calculation, and *extension* exercises go beyond the text. Each exercise is followed by a hint. Unless something else is said, $(\mathbb A^2, (x))$ carries the trivial frame, and $\theta(f)(x, y) = f(x, y + \varepsilon)$ is the translation of $y$, with radius $\Lambda \le 1$ (the example after Definition 11.1.4).

**Exercise 11.6.1 (computation).** Let $\mathbb G_m$ act on $\mathbb A^3 = \operatorname{Spec} k[x, y, z]$ with weights $(1, 1, 2)$. Show that $M_X = \mathbb Z$, $j = 1$, $n = 2$ and $K^T = k(y/x, z/x^2)$. Then let $X = \operatorname{Spec} k[x, y, z, w]/(xy - zw)$ with $\mathbb G_m^3$ acting by $(a, b, c)\cdot(x, y, z, w) = (ax, a^{-1}bcy, bz, cw)$, and show that $j = 3$, $n = 0$ and $K^T = k$.

*Hint.* For the first action $K = k(y/x, z/x^2)(x)$, with $x$ of weight $1$ and transcendental over the invariant subfield; conclude with Lemma 11.1.2(4) as in Example 11.1.3. For the cone, the weights of $x$, $z$, $w$ are the three standard basis vectors, and $K = k(x, z, w)$ because $y = zw/x$.

**Exercise 11.6.2 (extension).** Let $\mathbb G_m$ act on $\mathbb A^d$ with positive weights $w_1, \dots, w_d$. Show that a principal ideal $(f)$ with $f \ne 0$ is $T$-stable if and only if $f$ is homogeneous for the grading by weight. Deduce the non-example after Definition 11.1.1, and show that $(\mathbb A^2, (x + y^2))$ is a graded pair for the weights $(2, 1)$.

*Hint.* A $T$-stable ideal is graded, so the component $f_b$ of highest weight lies in $(f)$: $f_b = gf$. Compare the components of highest weight on both sides; since all weights are positive, the elements of weight $0$ are the constants.

**Exercise 11.6.3 (check).** Show from Definition 11.1.4 that the stable ideals of E6 with the bidegree torus and the empty chain are exactly the monomial ideals of $k[x, y]$ that contain a power of $xy$.

*Hint.* With the empty chain, stable means $T$-stable with $\pi \subseteq \sqrt J$. Every graded piece $k[x, y]_{(a, b)} = k\,x^ay^b$ has dimension at most one.

**Exercise 11.6.4 (computation).** On $(\mathbb A^2, (x))$ with the translation of $y$ in the chain, with radius $\Lambda \le 1$, show that the ideal $(x, y^2)$ is stable if and only if $\Lambda \le e^{-1/2}$, in every characteristic. Compare with the condition $\Lambda \le e^{-1}$ for $(x, y)$.

*Hint.* By the computation on generators after Definition 11.4.3 it suffices to test $\theta_1(y^2) = 2y$ and $\theta_2(y^2) = 1$, and $\theta_m(x) = 0$. At a link point centred at the origin, $|(x, y^2)| = \max(e^{-1}, |y|^2)$. The condition $\Lambda^2 \le |(x, y^2)|$ forces $\Lambda \le e^{-1/2}$; conversely, if $\Lambda \le e^{-1/2}$, then $|2y|\Lambda \le \max(|y|, \Lambda)^2$. So the vanishing of the linear term when $p = 2$ changes nothing.

**Exercise 11.6.5 (computation).** Compute $\operatorname{cod}_c$ at every point of $V(xy)$ for the trivial frame of $(\mathbb A^2, (xy))$, and show that $\mu = (2, 1, 0)$. Compare with E6, where $\mu = (0, 0, 2)$.

*Hint.* Every closed set is invariant, so $o_c = 0$. At the origin $B_0$ has basis $x$, $y$ and $\operatorname{cod}_c = 0$; at $(0, c)$ and $(c, 0)$ with $c \ne 0$ only one coordinate is a boundary character, and $\operatorname{cod}_c = 1$; at the generic points of the axes $\operatorname{cod}_c = 0$.

**Exercise 11.6.6 (extension).** Let $A$ be a link frame, $J$ and $J'$ stable ideals and $q, q' \in \mathbb Q_{>0}$ with $q\log|J| = q'\log|J'|$ on $\mathcal L(A)$, and write $q/q' = a/b$ with positive integers $a$, $b$. Show that $J^a$ and $J'^b$ have the same integral closure. So a function in $\Phi_\emptyset$ determines the ideal in its representation $q\log|J|$ up to integral closure of powers.

*Hint.* $|J^a| = |J'^b|$ on the link. Work on a $T$-stable affine open set. An element $f$ lies in the integral closure of an ideal $I$ if and only if $v(f) \ge v(I)$ for the finitely many Rees valuations $v$ of $I$ [HS, Chapter 10]. These are divisorial and centred in $V(I) \subseteq V(\pi)$, so $v(\pi) > 0$ and $e^{-v/v(\pi)}$ is a point of the link.

**Exercise 11.6.7 (computation).** Let $w$ be the point of the link of $(\mathbb A^2, (x))$ given by E4, with $|x|_w = e^{-1}$ and $|y|_w = e^{-\sqrt2}$. Show that the values at $w$ of the functions in $\mathrm{PL}_\emptyset$ span $\mathbb Q + \mathbb Q\sqrt2$, so the bound $D = 2$ of Proposition 11.3.3 is attained.

*Hint.* For a stable ideal $J$, $\log|J|_w = -\min\{i + j\sqrt2\}$ over the monomials $x^iy^j$ that occur in elements of $J$. The ideals $(x, y)$ and $(x^2, y)$ give the values $-1$ and $-\sqrt2$.

**Exercise 11.6.8 (computation).** Redo Example 11.4.4 on $(\mathbb A^2, (x))$ with the translation of $y$ and $\Lambda = 1$ for two ideals.

1. For $J = (y^3 - x^2, x^3)$, show that $\rho_J(w_s) = \max(s, e^{-2/3})$ at the monomial points $w_s$ with $|y| = s$, and that at the point $w_C$ with kernel $(y^3 - x^2)$, $|x| = e^{-1}$ and $|y| = e^{-2/3}$, the Newton polygon has slopes $0$, $1$, $3$ with breaks at $\log\rho = -5/3$ and $-2/3$ if $p \ne 3$, and slopes $0$, $3$ with a break at $-1$ if $p = 3$. Deduce that $J$ is stable for the appended translation with radius $\rho$ if and only if $\rho \le e^{-5/3}$ when $p \ne 3$, and $\rho \le e^{-1}$ when $p = 3$.
2. In characteristic $p$, for $J = (y^p - x, x^2)$, show that $N_{J,z}(\rho) = \max(|J|_z, \rho^p)$ at every link point, and that $J$ is stable for the appended translation with radius $\rho$ if and only if $\rho \le e^{-2/p}$.

*Hint.* In part 1, $\theta(y^3 - x^2) = (y^3 - x^2) + 3y^2\varepsilon + 3y\varepsilon^2 + \varepsilon^3$; at $w_C$, $|J| = e^{-3}$, and the three conditions are $e^{-4/3}\rho \le e^{-3}$, $e^{-2/3}\rho^2 \le e^{-3}$ and $\rho^3 \le e^{-3}$. For the global statement argue as in Example 11.4.4, separating $|y| \le e^{-2/3}$ from $|y| > e^{-2/3}$. In part 2, $\theta(y^p - x) = y^p - x + \varepsilon^p$, and the smallest value of $|J|$ on the link is $|x^2| = e^{-2}$, attained at the point with kernel $(y^p - x)$.

**Exercise 11.6.9 (check).** Show that if the invariant $\mu$ were replaced by $(j, n, m)$, or by $(n + j, m)$, both ordered lexicographically, then no round frame $A(\theta, r)$ would be smaller than $A$, whatever its codimension, while for the order by $(n + j, m)$ every closure frame would be smaller than $A$, whatever its codimension. Explain why the order of Definition 11.2.2 is needed for the frames of $\mathcal B_{\mathrm{rd}}(A)$.

*Hint.* Proposition 11.2.3(1) and (2): a round frame has the same $n$ and one more $j$; a closure frame has smaller $n + j$. Frames that extend models across a new variable carry a new torus coordinate, so only an order that compares $m$ before $j$ can make them smaller.

**Exercise 11.6.10 (computation).** Let $A$ be the trivial frame of $(\mathbb A^3, (x))$ on $k[x, y, z]$. Show that $\mu(A) = (3, 2, 0)$. Let $A_1$ be $A$ with the translation of $y$ of radius $\Lambda \le 1$ in its chain, and $A_2$ be $A$ with the translations of $y$ and of $z$. Show that the cube frame $(A_1)_{\{v\}}$ has $\mu = (3, 1, 1)$ and the cube frame $(A_2)_{\{v, v'\}}$ has $\mu = (3, 0, 2)$. Continue with the trivial frame of the plane $(V(x), (y))$ and Example 11.2.5 to obtain a lattice path of seven frames with strictly decreasing invariants.

*Hint.* At a closed point $q = (0, b, c, d)$ of $(A_1)_{\{v\}}$ an invariant set containing $q$ contains the plane $\{x = 0, z = c\}$, by the argument of Example 11.2.5 for the Hasse derivatives in $y$ and $t_v$; this plane is invariant, so $o_c(q) = 2$ and $\operatorname{cod}_c(q) = 4 - 2 - 1 = 1$. Check the other points of $V(x)$ in the same way. In $(A_2)_{\{v, v'\}}$ the invariant set through any point of $V(x)$ is $V(x)$. The path is $(3, 2, 0)$, $(3, 1, 1)$, $(3, 0, 2)$, $(2, 1, 0)$, $(2, 0, 1)$, $(1, 0, 0)$, $(0, 0, 0)$.

**Exercise 11.6.11 (check).** Let $k$ be perfect and $K = k(y)$. Show that $\{y\}$ is a $p$-basis of $K$ over the empty $p$-basis of $k$, that the map of Lemma 11.1.11 is $f(y) \mapsto f(y + \varepsilon)$, and that its coefficients are the Hasse derivatives $\partial^{(m)}$ with $\partial^{(m)}(y^n) = \binom nm y^{n - m}$. Verify part 2 of the lemma directly, and part 3 for $R = k[y]_{(y)}$.

*Hint.* $K^p = k(y^p)$ because $k = k^p$, and $[K : K^p] = p$. For part 2 use $\binom nl\binom{n - l}m = \binom{l + m}l\binom n{l + m}$. For part 3, $f(y + \varepsilon)$ has coefficients in $R$ when $f \in R$, because the denominator $h(y + \varepsilon)$ has constant term $h$, a unit of $R$.

**Exercise 11.6.12 (computation).** Redo Example 11.3.7 with $s = (x, y^2)$ in place of $(x, y)$ and $N \ge 2$. Show that
$$
-\log|r|_{w_u} = \min\bigl((N + 2)u,\ 1 + Nu,\ N\bigr),
$$
and that $r$ has the norm of $t\,a^N$ exactly where $\psi \ge -1/N$.

*Hint.* Now $|s|_{w_u} = e^{-\min(1, 2u)}$. The first entry of the minimum is $(N + 2)u$ for $u \le 1/2$ and $1 + Nu$ for $1/2 \le u \le 1$, and $1 + Nu \le N$ if and only if $u \le (N - 1)/N$.

**Exercise 11.6.13 (computation).** Let $A$ be the trivial frame of $(\mathbb A^2, (x))$ and $A(\theta, r)$ the round frame of the translation of $y$ with $0 < r \le 1$ (the example after Proposition 11.2.3). Show that $(x, y)\mathcal O_{X'}$ is stable for $A(\theta, r)$ if and only if $r \le e^{-1}$, and that $e^{-1}$ is the minimum of the critical radius $\rho_{(x, y)}$ over $\mathcal L(A)$, as the remark after Definition 11.4.5 predicts.

*Hint.* The only new condition is $|\phi_1(y)|_z r = |t|_z r \le |(x, y)|_z$. At a link point of $A(\theta, r)$ with $|t| = 1$, $|x| = e^{-1}$ and $|y| = e^{-2}$ it forces $r \le e^{-1}$. On $\mathcal L(A)$, $N_{(x, y), z}(\rho) = \max(|(x, y)|_z, \rho)$, so $\rho_{(x, y)}(z) = |(x, y)|_z \ge e^{-1}$.

**Exercise 11.6.14 (check).** In the situation of Definition 11.4.3, let $J$ and $J'$ be stable ideals and $z$ a link point. Show that $N_{J + J', z} = \max(N_{J,z}, N_{J',z})$ and $N_{JJ', z} \le N_{J,z}N_{J',z}$, and deduce
$$
\rho_{J + J'}(z) \ge \min\bigl(\rho_J(z), \rho_{J'}(z)\bigr), \qquad \rho_{JJ'}(z) \ge \min\bigl(\rho_J(z), \rho_{J'}(z)\bigr).
$$

*Hint.* Compute on generators, using the Leibniz formula $\theta_b(gg') = \sum_{a \le b}\theta_a(g)\theta_{b - a}(g')$, and $|JJ'|_z = |J|_z|J'|_z$, which holds because the norm of an ideal is the maximum over its generators and $|\cdot|_z$ is multiplicative.

**Exercise 11.6.15 (computation).** In Example 11.4.10, replace the translation of $y$ by the translation of $x$, $\theta(f)(x, y) = f(x + \varepsilon, y)$, which satisfies (C1) and (C2) with $\Lambda = 1$. Show that it can be appended to the cusp frame with radius $\rho$ if and only if $\rho \le e^{-1}$ when $p \ne 3$, and $\rho \le e^{-1/3}$ when $p = 3$, and that $\rho_\pi(w_0) = e^{-1/3}$ in every characteristic.

*Hint.* $\theta(y^2 - x^3) = (y^2 - x^3) - 3x^2\varepsilon - 3x\varepsilon^2 - \varepsilon^3$, so $N_{\pi,z}(\rho) = \max(e^{-1}, |3x^2|_z\rho, |3x|_z\rho^2, \rho^3)$. Points centred at $(a^2, a^3)$ with $a \ne 0$ have $|x| = 1$; at $w_0$, $|x| = e^{-1/3}$.
