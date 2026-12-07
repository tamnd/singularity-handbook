---
title: "Frobenius alignment and algebraically maximal coordinates"
nodes: []
sources: [Kap42, EP]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Frobenius alignment and algebraically maximal coordinates

Question 9.8.26 asks whether some field with $\tau = 2$ lies in cell 4. It is leaf R-CP1 of Target T5. Theorem 9.121.25 splits a step in (O2) over a base $K'$ of cell at most 3 into two kinds. In kind (O-a) some coordinate $w$ of $K'$ has an algebraically maximal first level $h(K_0(w))$. In kind (O-b) no coordinate has this property. Section 9.132 gave coordinates with an algebraically maximal first level for many bases, and it left one explicit candidate for kind (O-b): the base of Proposition 9.132.12, where the center and the tail both have one class. Its natural coordinates $Y$, $z$ and $v$ all have first levels that are not algebraically maximal. This section decides that candidate for generic coefficients, and it isolates the mechanism behind the answer.

The two kinds are exclusive. So one coordinate with an algebraically maximal first level is enough to put every step in (O2) over the base into kind (O-a). The coordinate need not be close to $Y$, $z$ or $v$. Section 9.132 tested only elements in the balls around these three. Elements in such a ball have the first level of its center, by the ball lemma, and the three centers fail. Here we leave the balls. We combine $Y$ with the squares of $z$ and $v$. The result is a coordinate whose leading part is a series with two classes modulo $2\Gamma$: the class of the center, and the class $0$ that the square of the tail brings. Section 9.57 shows that such a series has an algebraically maximal first level when the coefficients are generic. We call this device Frobenius alignment: a Frobenius image of the tail, moved by a monomial, accumulates at the same point as the center, but in another class.

We prove these things.

- The candidate base of Proposition 9.132.12 has a coordinate $w^*$, outside the three balls, with $h(K_0(w^*))$ algebraically maximal (Theorem 9.136.1). So for generic coefficients it is not a base of kind (O-b).
- Frobenius alignment works for the data of Theorem 9.61.13 at every $p$ (Theorem 9.136.3). If $p^jL_\varrho \in \Gamma$ for some $j \ge 0$, these bases have a presentation with an algebraically maximal first entry, provided the classes do not fall into one exceptional pattern. An example with $p = 3$ is Example 9.136.5.
- For the data of Theorem 9.53.18, the fields $L(\theta)$, $h(K_0(z))$ and $E = h(B)(Z)$ are valued-isomorphic over $K_0$ (Theorem 9.136.6). So $L(\theta)$ and $h(K_0(z))$ are algebraically maximal for E2, E8 and every (S1) base with (H2-bc) and (SEP) (Corollary 9.136.7).
- In case (b), with generic coefficients, $E$ has no proper immediate purely inseparable extension (Proposition 9.136.9 and Corollary 9.136.11). The data of Theorem 9.53.18 over case (b) have an explicit algebraically maximal first entry when the tail is aligned with $\frac12$ (Theorem 9.136.12 and Example 9.136.13).
- For the family of Sections 9.106 and 9.115, the first level of $t_1$ is the first level of $t_2$ (Proposition 9.136.14), and the Frobenius relations move each block onto the previous one with a multiplier that depends on the block (Proposition 9.136.15). We state a conjecture on the coordinates of the family (Conjecture 9.136.17), and we show exactly how it relates to Question 9.8.26 (Proposition 9.136.18 and Remark 9.136.19).

Question 9.8.26, leaf R-CP1 and $\mathrm{Res}(p, 4)$ are not proved here. They stay open.

### Setting

We use the Setting of Section 9.132, which is that of Section 9.129. So $p$ is a prime, $k$ is an algebraically closed field of characteristic $p$, and $\Gamma \subseteq \mathbb{R}$ is free of rank $r \ge 2$ with a basis of positive elements. We put $K_0 = k(u^\gamma : \gamma \in \Gamma)$, $H = k((u^\Gamma))$ and $\mathbb{M} = k((u^{\mathbb{Q}\Gamma}))$, with the valuation $\nu$ given by the least exponent. A *monomial* of $K_0$ is an element $cu^\gamma$ with $c \in k^\times$ and $\gamma \in \Gamma$. Henselizations $h(L)$ are taken in $\mathbb{M}$. We write $\operatorname{dist}(t, L) = \sup\nu(t - L)$ and $\varphi(X) = X^p - X$. A henselian field is *algebraically maximal* if it has no proper immediate algebraic extension. The *first level* of an element $w$ is the field $h(K_0(w))$.

Series and classes. Let $(\delta_n)$ be a sequence in $\Gamma$ that decreases strictly to $0$, and let $c_n \in k^\times$. The series $\sum_nc_nu^{-\delta_n}$ has the *recurring classes* $R$: the classes of $\Gamma/p\Gamma$ that contain $\delta_n$ for infinitely many $n$. The class $0$ is allowed. The coefficients satisfy (GEN) (Definition 9.57.1) if the $c_n$ are algebraically independent over $\mathbb{F}_p$. Two results decide the first level of such a series in many cases.

- Corollary 9.57.5, part 1. Under (GEN), $h(K_0(\sum_nc_nu^{-\delta_n}))$ is algebraically maximal if and only if $|R| \ge 2$. The class $0$ is allowed in $R$, and no (H0), (H1') or (SEP) is needed.
- Proposition 9.132.6. If all but finitely many exponents of a series lie in one class, with the class $0$ allowed, then its first level is not algebraically maximal. Proposition 9.33.30 is the original form of this result.

Types and the ball lemma. By Theorem 9.37.2, part 3, a series $\sum_nb_nu^{e_n}$ with $b_n \in k^\times$ and $e_n \in \Gamma$ increasing strictly to a real number $D$ is transcendental over $K_0$, of transcendental type over $K_0$, and has $\operatorname{dist}(\cdot, K_0) = D$, not attained. Lemma 9.126.1, the ball lemma, holds for every $p$ and every $\Gamma$ of this Setting (Setting of Section 9.129). Let $\omega_0 \in \mathbb{M}$ be transcendental over $K_0$ and of transcendental type over $K_0$, with $D = \operatorname{dist}(\omega_0, K_0)$ finite, and let $\nu(\omega - \omega_0) \ge D$. Then $\omega \mapsto \omega_0$ gives a valued isomorphism $h(K_0(\omega)) \to h(K_0(\omega_0))$ over $K_0$. So one of the two fields is algebraically maximal if and only if the other one is. We call the set of such $\omega$ the *ball* around $\omega_0$.

Descent. Lemma 9.129.1 says this. Let $N$ be henselian, and let $N'/N$ be finite with $[N' : N] = e(N'/N)$. If $N'$ is algebraically maximal, so is $N$.

Coordinates and kinds. Steps, presentations and coordinates are those of Definition 9.121.1. A *presentation* of a field $K'$ is a pair $(w, s)$ with $K' = K_0(w, s)$, and a *coordinate* is the first entry of some presentation (Definition 9.117.1, part 2). The kinds (O-a) and (O-b) are those of Theorem 9.121.25, and they are defined only in the Setting of Section 9.121: $p = 2$ and $\Gamma = \Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$, with $u_1 = u$. So every statement on kind (O-a) or kind (O-b) below needs $p = 2$ and $\Gamma = \Gamma_0$. For other $p$ or $\Gamma$ our results are statements about presentations $K' = K_0(w, s)$ with $h(K_0(w))$ algebraically maximal, and nothing more.

Framing. A base of kind (O-b) lies in cell at most 3, since Theorem 9.121.25 is stated for such bases. So the kind of a base bears on open item 3 of Section 9.121, the existence of a base of kind (O-b) with $\tau = 2$. It does not decide Question 9.8.26, which asks for a field of cell 4. Remark 9.121.26 says that the dichotomy is not a reduction of Question 9.8.26. The results of Parts A to D remove candidate bases of kind (O-b). They do not produce or exclude a field of cell 4.

### Part A. The candidate base has an algebraically maximal coordinate

In this part $p = 2$ and $\Gamma = \Gamma_0$. We recall the base of Proposition 9.132.12. Let $\beta = 3 - 2\sqrt2$, and let the $c_k$ and the $r_n$ together be algebraically independent over $\mathbb{F}_2$. Put
$$A = \sum_{k \ge 1}c_ku^{-\beta^k}, \qquad Y = \varphi(A) = A^2 + A, \qquad \varrho = \sum_{n \ge 1}r_nu^{2 - \beta^n}, \qquad z = u_1A + \varrho, \qquad K' = K_0(Y, z),$$
and $v = \varrho + u_1^{-1}\varrho^2$. By Proposition 9.132.12, part 1, $K'$ is a field of data of T5-R with $\tau(K') = 2$, and it lies in cell 3.

The three balls. The natural coordinates $Y$, $z$ and $v$ lie in three balls whose centers have known first levels.

- The series $Y = \sum_kc_k^2u^{-2\beta^k} + \sum_kc_ku^{-\beta^k}$ has exponents in $\Gamma_0$ that increase strictly to $0$, so it has transcendental type with $\operatorname{dist}(Y, K_0) = 0$. Its first level $h(B)$, with $B = K_0(Y)$, is not algebraically maximal (Theorem 9.61.13, part 1). The ball is $\nu(\omega - Y) \ge 0$.
- The element $u_1A$ has transcendental type with distance $1$ (Theorem 9.61.13, part 1), and $h(K_0(A))$ is not algebraically maximal (Proposition 9.132.12, part 3). The ball is $\nu(\omega - u_1A) \ge 1$. It contains $z$, since $\nu(z - u_1A) = \nu(\varrho) = 2 - \beta$.
- The tail $\varrho$ has transcendental type with distance $2$ (Theorem 9.37.2, part 3), and $h(K_0(\varrho))$ is not algebraically maximal (Proposition 9.132.12, part 3). The ball is $\nu(\omega - \varrho) \ge 2$. It contains $v$, since $\nu(v - \varrho) = 2(2 - \beta) - 1 = 3 - 2\beta = 4\sqrt2 - 3$.

By the ball lemma, no element of these three balls has an algebraically maximal first level. So a coordinate with an algebraically maximal first level must lie outside all three. Put
$$w^* = Y + u_1^{-2}z^2 + (u_1^{-2} + u_1^{-4})v^2 \in K', \qquad B_\varrho = u^{-2}\varrho = \sum_nr_nu^{-\beta^n}, \qquad x = A + B_\varrho^2 = \sum_kc_ku^{-\beta^k} + \sum_nr_n^2u^{-2\beta^n}.$$

**Theorem 9.136.1 (an algebraically maximal coordinate of the candidate base).** In this situation:

1. $w^* = A + u_1^{-4}\varrho^2 + (u_1^{-4} + u_1^{-6})\varrho^4$.
2. $K' = K_0(w^*, v)$. So $w^*$ is a coordinate of $K'$.
3. $h(K_0(x))$ is algebraically maximal, and $h(K_0(w^*))$ is valued-isomorphic to it over $K_0$. So $h(K_0(w^*))$ is algebraically maximal.
4. $\nu(w^*) = -2\beta$, and $\nu(w^* - Y) = \nu(w^* - u_1A) = \nu(w^* - \varrho) = -2\beta$. So $w^*$ lies outside the three balls. Also $\nu(w^* - Y - e) < 0$ for every $e \in K_0$, so $w^*$ lies outside every ball $\nu(\omega - (Y + e)) \ge 0$ with $e \in K_0$.
5. Every step $F = K'(y)$ that lies in (O2) is of kind (O-a). So $K'$ is not a base of kind (O-b).

Status: a result of this project from the q9826j research notes, checked by the referee report on them, with its repair J1: part 5 uses that $K'$ is a field of data of T5-R, by Theorem 9.37.5, part 4, through Proposition 9.132.12, part 1. The identities of parts 1 and 2 and the values in parts 3 and 4 were checked by exact computation. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* We work in characteristic $2$, so $(a + b)^2 = a^2 + b^2$ and signs do not matter.

(1) We have $u_1^{-2}z^2 = A^2 + u_1^{-2}\varrho^2$ and $v^2 = \varrho^2 + u_1^{-2}\varrho^4$. So
$$(u_1^{-2} + u_1^{-4})v^2 = u_1^{-2}\varrho^2 + u_1^{-4}\varrho^2 + (u_1^{-4} + u_1^{-6})\varrho^4.$$
Add $Y = A^2 + A$. The terms $A^2$ cancel, and so do the terms $u_1^{-2}\varrho^2$. What remains is the claim.

(2) From the definitions we get two identities:
$$v = z + u_1^{-1}z^2 + u_1Y, \qquad z = v + u_1w^* + (u_1^{-1} + u_1^{-3})v^2.$$
For the first, $z + u_1^{-1}z^2 + u_1Y = u_1A + \varrho + u_1A^2 + u_1^{-1}\varrho^2 + u_1A^2 + u_1A = \varrho + u_1^{-1}\varrho^2 = v$. For the second, insert part 1 and $v^2 = \varrho^2 + u_1^{-2}\varrho^4$. Then $u_1w^* = u_1A + u_1^{-3}\varrho^2 + (u_1^{-3} + u_1^{-5})\varrho^4$ and $(u_1^{-1} + u_1^{-3})v^2 = (u_1^{-1} + u_1^{-3})\varrho^2 + (u_1^{-3} + u_1^{-5})\varrho^4$. The sum of $v = \varrho + u_1^{-1}\varrho^2$ and these two is $u_1A + \varrho = z$. The second identity puts $z$ in $K_0(w^*, v)$. The first gives $Y = u_1^{-1}(v + z + u_1^{-1}z^2)$, so $Y$ lies in $K_0(w^*, v)$ too. Hence $K' \subseteq K_0(w^*, v)$. Conversely $w^*$ and $v$ lie in $K'$.

(3) The exponents of $x$ are the $-\beta^k$ ($k \ge 1$) and the $-2\beta^n$ ($n \ge 1$). They lie in $\Gamma_0$. No two of them coincide: $\beta^k = 2\beta^n$ would make $2$ a unit of $\mathbb{Z}[\sqrt2]$, but $2$ has the norm $4$. After we order them, they increase strictly to $0$. Since $\beta = 1 + 2(1 - \sqrt2) \equiv 1$ modulo $2\Gamma_0$, and $2\Gamma_0$ is an ideal of the ring $\Gamma_0$, every $\beta^k$ lies in the class $(1, 0)$. Every $2\beta^n$ lies in the class $0$. So the recurring classes of $x$ are $R = \{(1, 0), 0\}$, and $|R| = 2$. The coefficients of $x$ are the $c_k$ and the $r_n^2$. They are algebraically independent over $\mathbb{F}_2$, since the $c_k$ and the $r_n$ are. So $x$ is a series of the Setting of Section 9.57 with (GEN), and Corollary 9.57.5, part 1, shows that $h(K_0(x))$ is algebraically maximal. By Theorem 9.37.2, part 3, $x$ is transcendental over $K_0$ and of transcendental type, with $\operatorname{dist}(x, K_0) = 0$. By part 1,
$$w^* - x = (u_1^{-4} + u_1^{-6})\varrho^4,$$
and its value is $-6 + 4(2 - \beta) = 2 - 4\beta = 8\sqrt2 - 10 > 0$. The ball lemma with $\omega_0 = x$ and $\omega = w^*$ gives the valued isomorphism $h(K_0(w^*)) \to h(K_0(x))$ and the claim.

(4) We look at the terms of $w^*$ in part 1. The series $A$ has the value $-\beta$. The term $u_1^{-4}\varrho^2 = B_\varrho^2$ has the value $-2\beta$, with the leading coefficient $r_1^2$. The terms with $\varrho^4$ have positive value. So $\nu(w^*) = -2\beta$. Next, $\nu(u_1A) = 1 - \beta$ and $\nu(\varrho) = 2 - \beta$ are larger than $-2\beta$. So $\nu(w^* - u_1A) = \nu(w^* - \varrho) = -2\beta$, which is below $1$ and below $2$. For $Y$ we compute
$$w^* - Y = A^2 + B_\varrho^2 + (u_1^{-4} + u_1^{-6})\varrho^4 = (A + B_\varrho)^2 + (u_1^{-4} + u_1^{-6})\varrho^4.$$
Here $(A + B_\varrho)^2 = \sum_n(c_n^2 + r_n^2)u^{-2\beta^n}$, and every coefficient $c_n^2 + r_n^2$ is nonzero, because $c_n$ and $r_n$ are algebraically independent. So $(A + B_\varrho)^2$ has the value $-2\beta$, and its exponents increase strictly to $0$. By Theorem 9.37.2, part 3, it has transcendental type with distance $0$. The other term has the positive value $2 - 4\beta$. So $\nu(w^* - Y) = -2\beta < 0$, and the ball lemma, part 1, with $\omega_0 = (A + B_\varrho)^2$ and $\omega = w^* - Y$, gives $\nu(w^* - Y - e) = \nu((A + B_\varrho)^2 - e) < 0$ for every $e \in K_0$.

(5) By Proposition 9.132.12, part 1, $K'$ has $\tau(K') = 2$ and lies in cell 3 (Theorem 9.61.13, part 4), and $K'$ is a field of data of T5-R, since $(Y, z)$ is a generalized Hahn datum and Theorem 9.37.5, part 4, applies. So Theorem 9.121.25 applies to every step $F = K'(y)$ in (O2). By parts 2 and 3, the presentation $(w^*, v)$ has an algebraically maximal first entry. This is case (O-a), and case (O-b) is excluded. $\square$

So the one-class pattern in the center and the tail is not an obstruction for generic coefficients. The first level of $w^*$ is that of the series $x$, whose second class $0$ comes from the square $B_\varrho^2$ of the tail. The next remark shows that a coordinate far from the three balls can also fail. What decides is the class set of its leading series.

**Remark 9.136.2 (a far coordinate that fails).** Put $w_0 = z/u + (1 + u^{-1})v/u \in K'$. In characteristic $2$, with $b = \varrho/u$ and $v/u = b + b^2$, we get
$$w_0 = A + b + (1 + u^{-1})(b + b^2) = A + B_\varrho + (u^{-2} + u^{-3})\varrho^2.$$
The error term has the value $-3 + 2(2 - \beta) = 1 - 2\beta > 0$. The series $A + B_\varrho = \sum_n(c_n + r_n)u^{-\beta^n}$ has nonzero coefficients, exponents increasing to $0$, and the single class $(1, 0)$. So $h(K_0(A + B_\varrho))$ is not algebraically maximal (Proposition 9.132.6), and the ball lemma gives the same for $h(K_0(w_0))$. Also $K' = K_0(w_0, v)$, by the argument of Theorem 9.136.3, part 1, below. So $w_0$ is a coordinate with the value $-\beta$, far from the three balls, whose first level is not algebraically maximal.

Status: a remark of this project from the q9826j research notes, checked by the referee report on them, which found it correct. The values were checked by exact computation.

This statement is not in Lean.

### Part B. Frobenius alignment for the data of Theorem 9.61.13

The coordinate $w^*$ is an instance of a general construction. Let $b$ be the tail divided by $\mu$. The Artin-Schreier element $R = \varphi(b)$ lies in the field, and so do its Frobenius images $R^{p^i} = b^{p^{i+1}} - b^{p^i}$. A sum of these images telescopes. So a suitable combination of the second entry with the $R^{p^i}$ replaces the tail $b$ by $\kappa b^{p^j}$, with a monomial $\kappa$ of our choice, up to an error of large value. If $\kappa$ moves the accumulation point of $b^{p^j}$ onto the accumulation point $0$ of the center $A$, then the leading series is $A + \kappa b^{p^j}$. For $j \ge 1$ the second piece has one class, and that class is $0$ once $j$ is large. So the leading series often has two classes.

We take the data of Theorem 9.61.13, part 3, for any $p$, in the notation of Part C of Section 9.132. So $e_1 > e_2 > \cdots$ are positive elements of $\Gamma$ with $e_k > pe_{k+1}$, $c_k \in k^\times$, $A = \sum_kc_ku^{-e_k}$ and $Y = \varphi(A)$. The element $\mu$ is a monomial of $K_0$ with $\nu(\mu) > e_1$. The tail is $\varrho = \sum_nr_nu^{l_n}$ with $r_n \in k^\times$ and $l_n \in \Gamma$ increasing strictly to $L_\varrho < \infty$, with $l_1 > \nu(\mu)$. For a monomial $m$ with $\nu(m) \ge 0$ we put $z_m = \mu A + m\varrho$, $K'_m = K_0(Y, z_m)$ and $v_m = m\varrho - \mu^{1-p}m^p\varrho^p$. The $e_k$ decrease strictly to $0$ inside $\Gamma$, so $\Gamma$ is not discrete. Hence its rank is at least $2$, and it has a basis of positive elements, as in the Setting.

We assume that $\mu$ and $m$ have the coefficient $1$. This is no loss. Dividing $z_m$ by the coefficient of $\mu$ does not change $K'_m$, and the coefficient of $m$ can be put into the $r_n$. The hypothesis on the coefficients in part 3 below is then a hypothesis on the new $r_n$. Put
$$P = Y, \qquad Q = z_m/\mu = A + b, \qquad b = m\varrho/\mu = \sum_nr_nu^{l_n + \nu(m) - \nu(\mu)}, \qquad R = \varphi(b), \qquad L_b = L_\varrho + \nu(m) - \nu(\mu).$$
Then $\nu(b) = l_1 + \nu(m) - \nu(\mu) > 0$ and $L_b > \nu(b)$. Also $R = \varphi(Q) - \varphi(A) = \varphi(Q) - P$, and $R = -v_m/\mu$, since $\mu\varphi(b) = \mu^{1-p}m^p\varrho^p - m\varrho = -v_m$. For $j \ge 0$, $J \ge j$ and $\kappa \in K_0$ put
$$w_{0,J}(\kappa) = Q + (1 - \kappa)\sum_{i=0}^{J}R^{p^i}, \qquad w_{j,J}(\kappa) = (Q^p - P) + \sum_{i=1}^{j-1}R^{p^i} + (1 - \kappa)\sum_{i=j}^{J}R^{p^i} \quad (j \ge 1).$$
For each $j$ with $p^jL_\varrho \in \Gamma$, put $\kappa_j = u^{-p^jL_b}$ and $x_j = A + \kappa_jb^{p^j}$. Let $R_A$ be the set of recurring classes of $(e_k)$ modulo $p\Gamma$. If $L_\varrho \in \Gamma$, let $R_\varrho = R^{(0)}$ be the set of recurring classes of $(L_\varrho - l_n)$. For $j \ge 1$ with $p^jL_\varrho \in \Gamma$, put $R^{(j)} = \{[p^jL_\varrho]\}$.

**Theorem 9.136.3 (Frobenius alignment).** In this situation, for every $p$:

1. $w_{j,J}(\kappa) = A + \kappa b^{p^j} + (1 - \kappa)b^{p^{J+1}}$, and $K'_m = K_0(w_{j,J}(\kappa), R) = K_0(w_{j,J}(\kappa), v_m)$ for every $\kappa \in K_0$.
2. Let $p^jL_\varrho \in \Gamma$. Then $\kappa_j \in K_0$, and $\nu(w_{j,J}(\kappa_j) - x_j) = -p^jL_b + p^{J+1}\nu(b)$, which is at least $0$ for $J$ large. The series $x_j$ has exponents in $\Gamma$ that increase strictly to $0$, and its recurring classes modulo $p\Gamma$ form the set $R_A \cup R^{(j)}$.
3. Assume that all the $c_k$ and the $r_n$ together are algebraically independent over $\mathbb{F}_p$, and let $p^jL_\varrho \in \Gamma$. Then, for $J$ large, $h(K_0(w_{j,J}(\kappa_j)))$ is algebraically maximal if and only if $|R_A \cup R^{(j)}| \ge 2$.
4. Under the hypothesis of part 3, let $j_0$ be the least $j \ge 0$ with $p^jL_\varrho \in \Gamma$, and assume that $j_0$ exists. Provided it is not the case that $j_0 = 0$ and $R_A = R_\varrho = \{0\}$, the field $K'_m$ has a presentation $(w, v_m)$ with $h(K_0(w))$ algebraically maximal, where $w = w_{j,J}(\kappa_j)$ with $j \in \{j_0, j_0 + 1\}$ and $J$ large. The pattern $j_0 = 0$ and $R_A = R_\varrho = \{0\}$ is open (What stays open, item 2). If $p = 2$ and $\Gamma = \Gamma_0$, then, outside this pattern, every step over $K'_m$ that lies in (O2) is of kind (O-a).

Status: a result of this project from the q9826j research notes, checked by the referee report on them, with its repairs J2 (the rank of $\Gamma$ and its positive basis), J3 (the ball lemma at every $p$, by the Setting of Section 9.129), J4 (part 4 is stated with "provided it is not the case that", and the exceptional pattern is open) and J1 (the reading with kind (O-a) uses that $K'_m$ is a field of data of T5-R). The identity of part 1 was checked by exact computation for $p = 2, 3, 5$ with $\kappa$ a free symbol. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) In characteristic $p$, $R^{p^i} = b^{p^{i+1}} - b^{p^i}$. So $\sum_{i=a}^{J}R^{p^i} = b^{p^{J+1}} - b^{p^a}$ for $a \le J$, and the empty sum is $0$. Also
$$Q^p - P = A^p + b^p - (A^p - A) = A + b^p.$$
For $j = 0$ we get $w_{0,J}(\kappa) = A + b + (1 - \kappa)(b^{p^{J+1}} - b) = A + \kappa b + (1 - \kappa)b^{p^{J+1}}$. For $j \ge 1$ we get
$$w_{j,J}(\kappa) = A + b^p + (b^{p^j} - b^p) + (1 - \kappa)(b^{p^{J+1}} - b^{p^j}) = A + \kappa b^{p^j} + (1 - \kappa)b^{p^{J+1}}.$$
For the presentation: $Q = z_m/\mu$ and $R = \varphi(Q) - Y$ lie in $K'_m$, and conversely $z_m = \mu Q$ and $Y = \varphi(Q) - R$. So $K'_m = K_0(Q, R)$. Since $Q^p - P = \varphi(Q) + Q - P = Q + R$, every $w_{j,J}(\kappa)$ is $Q$ plus a polynomial in $R$ with coefficients in $K_0$. So $K_0(w_{j,J}(\kappa), R)$ contains $Q$, and it equals $K_0(Q, R) = K'_m$. Finally $R = -v_m/\mu$.

(2) By part 1, $w_{j,J}(\kappa_j) - x_j = (1 - \kappa_j)b^{p^{J+1}}$. Since $L_b > 0$, $\nu(1 - \kappa_j) = -p^jL_b$, and the value of the difference is $-p^jL_b + p^{J+1}\nu(b)$. It is at least $0$ for $J$ large, since $\nu(b) > 0$. The monomial $\kappa_j$ lies in $K_0$, because $p^jL_b = p^jL_\varrho + p^j(\nu(m) - \nu(\mu))$ lies in $\Gamma$. The exponents of $\kappa_jb^{p^j}$ are
$$p^j(l_n + \nu(m) - \nu(\mu)) - p^jL_b = -p^j(L_\varrho - l_n),$$
which lie in $\Gamma$ and increase strictly to $0$. The gaps $p^j(L_\varrho - l_n)$ have the classes of $(L_\varrho - l_n)$ for $j = 0$. For $j \ge 1$, $p^jl_n \in p\Gamma$, so every gap lies in the class $[p^jL_\varrho]$. The exponents $-e_k$ of $A$ also lie in $\Gamma$ and increase strictly to $0$. So the merged series $x_j$ has exponents in $\Gamma$ that increase strictly to $0$, and its recurring classes form the set $R_A \cup R^{(j)}$. At a coincidence $e_k = p^j(L_\varrho - l_n)$ the coefficient of $x_j$ is $c_k + r_n^{p^j}$.

(3) The coefficients of $x_j$ are of three sorts: $c_k + r_n^{p^j}$ at a coincidence, $c_k$ at a $k$ with no coincidence, and $r_n^{p^j}$ at an $n$ with no coincidence. Each $k$ and each $n$ occurs in at most one coincidence, since the $e_k$ are distinct and the $l_n$ are distinct. We show that these coefficients are algebraically independent over $\mathbb{F}_p$. Take a finite set $T$ of them, and let $M$ be the set of the $r_n$ that occur in a coincidence in $T$. Let $V$ be the set of the $c_k$ and $r_n$ that occur in $T$. The field $\mathbb{F}_p(T, M)$ contains every $r_n^{p^j}$ with $r_n \in V$, and every $c_k \in V$, as $(c_k + r_n^{p^j}) - r_n^{p^j}$ at a coincidence. So every element of $V$ is algebraic over $\mathbb{F}_p(T, M)$, and the transcendence degree of $\mathbb{F}_p(T, M)$ is $|V| = |T| + |M|$. This is the number of its generators, so the generators are algebraically independent, and in particular $T$ is. A coefficient $c_k + r_n^{p^j}$ is not $0$. So $x_j$ is a series of the Setting of Section 9.57 over $\Gamma$ with (GEN). Corollary 9.57.5, part 1, shows that $h(K_0(x_j))$ is algebraically maximal if and only if $|R_A \cup R^{(j)}| \ge 2$. By Theorem 9.37.2, part 3, $x_j$ has transcendental type with distance $0$. For $J$ large, part 2 gives $\nu(w_{j,J}(\kappa_j) - x_j) \ge 0$, and the ball lemma transfers algebraic maximality in both directions.

(4) First let $j_0 \ge 1$. Then $p^{j_0}L_\varrho$ lies in $\Gamma$ but not in $p\Gamma$: if $p^{j_0}L_\varrho = p\gamma$ with $\gamma \in \Gamma$, then $p^{j_0 - 1}L_\varrho = \gamma \in \Gamma$, against the choice of $j_0$. So $R^{(j_0)} = \{c\}$ with a nonzero class $c$, and $R^{(j_0+1)} = \{0\}$. The set $R_A$ is not empty, and it cannot be both $\{c\}$ and $\{0\}$. So $j = j_0$ or $j = j_0 + 1$ gives $|R_A \cup R^{(j)}| \ge 2$. Next let $j_0 = 0$. For $j \ge 1$, $R^{(j)} = \{0\}$, and $|R_A \cup \{0\}| \ge 2$ unless $R_A = \{0\}$. For $j = 0$, $|R_A \cup R_\varrho| \ge 2$ unless $R_A \cup R_\varrho$ has one element. Both fail exactly when $R_A = R_\varrho = \{0\}$. In the other cases part 3 and part 1 give the presentation $(w, v_m)$. For the last claim, Theorem 9.61.13, part 4, gives $\tau(K'_m) = 2$ and puts $K'_m$ in cell 3 under the same hypothesis on the coefficients. The pair $(Y, z_m)$ is a generalized Hahn datum (Theorem 9.61.13, part 3), so $K'_m$ is a field of data of T5-R (Theorem 9.37.5, part 4). For $p = 2$ and $\Gamma = \Gamma_0$, Theorem 9.121.25 applies. $\square$

**Remark 9.136.4 (the cases of Theorem 9.136.3).**

1. Theorem 9.136.1 is the case $p = 2$, $\mu = u_1$, $m = 1$, $L_\varrho = 2$, $j = 1$ and $J = 1$. There $L_b = 1$, $\kappa_1 = u^{-2}$, and $w^* = w_{1,1}(u^{-2})$: indeed $Q^2 - P = u_1^{-2}z^2 + Y$ and $R = v/u_1$, so $(1 - \kappa_1)R^2 = (u_1^{-2} + u_1^{-4})v^2$. Here $R_A = R_\varrho = \{(1, 0)\}$. The choice $j = 0$ gives one class, and the element $w_{0,0}(u^{-1})$ is the coordinate $w_0$ of Remark 9.136.2. The choice $j = 1$ gives the classes $\{(1, 0), 0\}$.
2. In the exceptional pattern, with $L_\varrho \in \Gamma$ and $R_A = R_\varrho = \{0\}$, every aligned element $w_{j,J}(\kappa_j)$ with $J$ large has a first level that is not algebraically maximal. This follows from Proposition 9.132.6 and the ball lemma, since $x_j$ has the single class $0$. Whether some other coordinate of such a base has an algebraically maximal first level is open.
3. If no $p^jL_\varrho$ lies in $\Gamma$, for example if $L_\varrho \notin \mathbb{Q}\Gamma$, or if the order of $L_\varrho$ modulo $\Gamma$ is not a power of $p$, then no monomial $\kappa$ of $K_0$ moves any $b^{p^j}$ onto the accumulation point $0$ of $A$. Theorem 9.136.3 says nothing in this case.

Status: a remark of this project from the q9826j research notes, checked by the referee report on them, which found it correct. The identity $w^* = w_{1,1}(u^{-2})$ was checked by exact computation.

This statement is not in Lean.

**Example 9.136.5 (alignment for $p = 3$).** Let $p = 3$, $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$ and $\beta_3 = 577 - 408\sqrt2$. This is a unit of norm $577^2 - 2 \cdot 408^2 = 1$, and $0 < \beta_3 < \frac13$. Take $e_k = \beta_3^k$, $l_n = 2 - \beta_3^n$, $\mu = u$ and $m = 1$, with the $c_k$ and the $r_n$ together algebraically independent over $\mathbb{F}_3$. Then $e_k > 3e_{k+1}$, $e_1 < 1 = \nu(\mu) < l_1$, $L_\varrho = 2$ and $L_b = 1$. Since $577 \equiv 1$ and $408 \equiv 0$ modulo $3$, every $\beta_3^n$ lies in the class $(1, 0)$ modulo $3\Gamma$. So $R_A = R_\varrho = \{(1, 0)\}$ and $j_0 = 0$. The choice $j = 0$ gives one class. The choice $j = 1$ gives $R^{(1)} = \{[6]\} = \{0\}$, so the classes $\{(1, 0), 0\}$, with $\kappa_1 = u^{-3}$. The error of part 2 has the value $-3 + 3^{J+1}(1 - \beta_3)$, which is about $5.99$ for $J = 1$. So
$$w = w_{1,1}(u^{-3}) = (Q^3 - Y) + (1 - u^{-3})R^3, \qquad Q = z_1/u, \quad R = \varphi(Q) - Y,$$
has an algebraically maximal first level, and $(w, v_1)$ is a presentation of $K'_1$ with an algebraically maximal first entry. Since $p = 3$, this is a statement about presentations only. The exponents of $x_1$ do not coincide, since $\beta_3^k = 3\beta_3^n$ would make $3$ a unit, and $3$ has the norm $9$.

Status: an example of this project from the referee report on the q9826j research notes, which checked it by exact computation as an independent instance of Theorem 9.136.3.

This statement is not in Lean.

### Part C. The first levels $L(\theta)$ and $h(K_0(z))$ for the data of Theorem 9.53.18

We now take a one-class base in (S1) and the separable center of Theorem 9.44.2. Proposition 9.132.14 showed that $h(K_0(z))$ is valued-isomorphic to $L(\theta)$. We show that both are valued-isomorphic to $E$, by one more application of the ball lemma. The center $\theta$ is $tZ$ plus a small root $\theta_1$, and $\theta_1$ lies inside the ball around $tZ$.

Take (S1) for any $p$. So $Y = \sum_nc_nu^{-\delta_n}$ with all $\delta_n$ in one nonzero class $g$ modulo $p\Gamma$, $B = K_0(Y)$, $L = h(B)$, and $Z = \sum_nc_n^{1/p}u^{f_n}$ with $f_n = (g - \delta_n)/p \in \Gamma$ increasing strictly to $g/p$. We write $Z^p = a_0Y + a_1$ with $a_0 \in K_0^\times$ and $a_1 \in K_0$, as in (44.1), and $E = h(B)(Z) = L(Z)$. Let $t$ be a monomial of $K_0$ with (44.2) for $\eta = Z$, let $\theta_1$ be a root of $X^p - X - tZ$, and put $\theta = tZ + \theta_1$ and $w = \nu(t) + \nu(Z)$, as in Theorem 9.44.2. By Corollary 9.44.3, $D = \operatorname{dist}(Z, L) = g/p$, and $\varphi(\theta) = t^pZ^p = t^p(a_0Y + a_1)$.

**Theorem 9.136.6 ($L(\theta)$, $h(K_0(z))$ and $E$).** In this situation, for every $p$ and with no hypothesis on the coefficients:

1. $h(K_0(Z)) = E$ and $h(K_0(\theta)) = L(\theta)$.
2. The $K_0$-isomorphism $K_0(\theta) \to K_0(tZ)$ with $\theta \mapsto tZ$ preserves the valuation, and it extends to a valued isomorphism $L(\theta) \to E$ over $K_0$. This isomorphism does not fix $L$: it sends $Y$ to $Y - t^{1-p}Z/a_0$. So $L(\theta)$ is algebraically maximal if and only if $E$ is.
3. Let $\mu$ be a monomial of $K_0$, let $w' \in \mathbb{M}$ with $\nu(w') > \nu(\mu)$, and put $z = \mu\theta + w'$. Then $h(K_0(z))$ is valued-isomorphic to $E$ over $K_0$. This holds in particular for the data $z = \mu\theta + w'$ of Theorem 9.53.18.

Status: a result of this project from the q9826j research notes, checked by the referee report on them, with its repairs J5 (the isomorphism of part 2 is over $K_0$, not over $L$) and J6 (part 3 is proved by the ball lemma; Proposition 9.129.10, part 3, needs a datum of Hahn type and is not used). The image of $Y$ in part 2 was checked by exact computation. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Since $Y = (Z^p - a_1)/a_0$ lies in $K_0(Z)$, the field $h(K_0(Z))$ contains $L$ and $Z$, so it contains $L(Z) = E$. The field $E$ is finite over the henselian field $L$, so it is henselian, and it contains $K_0(Z)$. So $h(K_0(Z)) = E$. In the same way, $\varphi(\theta) = t^p(a_0Y + a_1)$ puts $Y$ in $K_0(\theta)$, and $h(K_0(\theta)) = L(\theta)$. This is the last step of the proof of Proposition 9.132.14, part 1.

(2) The exponents $f_n$ of $Z$ lie in $\Gamma$ and increase strictly to $g/p$. By Theorem 9.37.2, part 3, $Z$ is transcendental over $K_0$, of transcendental type, with distance $g/p$. So $tZ$ has transcendental type with distance $\nu(t) + g/p$. By Theorem 9.44.2, part 1, with $D = g/p$,
$$\nu(\theta - tZ) = \nu(\theta_1) = w/p \ge \nu(t) + D = \operatorname{dist}(tZ, K_0).$$
The ball lemma with $\omega_0 = tZ$ and $\omega = \theta$ gives a valued isomorphism $h(K_0(\theta)) \to h(K_0(tZ))$ over $K_0$ with $\theta \mapsto tZ$. Here $h(K_0(tZ)) = h(K_0(Z)) = E$ and $h(K_0(\theta)) = L(\theta)$ by part 1. For the image of $Y$: we have $Y = (\varphi(\theta)/t^p - a_1)/a_0$, and $\varphi(tZ)/t^p = Z^p - t^{1-p}Z$. So $Y$ goes to $(Z^p - t^{1-p}Z - a_1)/a_0 = Y - t^{1-p}Z/a_0$.

(3) The element $\mu tZ$ has transcendental type with distance $\Lambda_\theta = \nu(\mu) + \nu(t) + D$. We have $z - \mu tZ = \mu\theta_1 + w'$, so $\nu(z - \mu tZ) \ge \min(\nu(\mu) + w/p, \nu(w'))$. The first value is at least $\nu(\mu) + \nu(t) + D = \Lambda_\theta$, by Theorem 9.44.2, part 1. For the second, Theorem 9.44.2, part 1, gives $\nu(t) + D \le w/p < 0$, so $\Lambda_\theta < \nu(\mu) < \nu(w')$. The ball lemma with $\omega_0 = \mu tZ$ and $\omega = z$ gives a valued isomorphism $h(K_0(z)) \to h(K_0(\mu tZ)) = E$ over $K_0$. $\square$

The proof of part 3 is the argument of Proposition 9.129.10, part 3, but that proposition is stated only for data of Hahn type, with $z \in H$ (Definition 9.33.45). The data of Theorem 9.53.18 are not of Hahn type: for E2 and E8 with $t = u^{-1}$, the value $\nu(\theta_1) = w/p$ is not in $\Gamma$, so $\theta \notin H$ and $z \notin H$. Section 9.129, open item 2, records this. Part 3 is the analogue, for a separable center, of Proposition 9.126.28, which treats the field $h(K_0(z))$ of Theorem 9.34.8 with a purely inseparable center (see also Proposition 9.126.27, Lemma 9.126.29 and Remark 9.126.30).

**Corollary 9.136.7 (the algebraically maximal bases).** In the situation of Theorem 9.136.6:

1. $L(\theta)$ and $h(K_0(z))$ are algebraically maximal for E2 and E8 (Corollary 9.129.5), and more generally for every (S1) base with (H2-bc) and (SEP) (Theorem 9.129.3), for every admissible monomial $t$ and with no hypothesis on the coefficients. This rests on Theorem 9.33.36 and Corollary 9.41.5, part 3.
2. $L(\theta)$ and $h(K_0(z))$ are not algebraically maximal whenever $E$ is not, for example when $(\delta_n)$ has the $p$-adic depth $a \ge 2$ (Theorem 9.132.7, part 2, with $j = 1$).
3. Let $p = 2$ and $\Gamma = \Gamma_0$, and take the literal E2 instance of Theorem 9.53.18: E2 under (Gen), with $t = u^{-1}$, $\mu = u$ and the tail $l_n = 2 - \beta^n$, $\beta = 3 - 2\sqrt2$. Then $(z, Y)$ is a presentation of $K' = K_0(Y, z)$ with $h(K_0(z))$ algebraically maximal. So every step over $K'$ that lies in (O2) is of kind (O-a). This rests on Theorem 9.33.36.

Status: a result of this project from the q9826j research notes, checked by the referee report on them, with its repairs J6 (part 3 uses Theorem 9.136.6, part 3, and Corollary 9.129.5, not Proposition 9.129.10, part 3) and J14 (parts 1 and 3 rest on Theorem 9.33.36 and Corollary 9.41.5, part 3, which have had no outside reading). The values for E2 and E8 were checked by exact computation. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) and (2) follow from Theorem 9.136.6, parts 2 and 3, and the cited results. (3) For E2 with $t = u^{-1}$, (44.2) holds, and $\nu(\theta_1) = w/2 = (\sqrt2 - 2)/2$, about $-0.293$, which is at least $\nu(t) + \frac12 = -\frac12$. By Theorem 9.136.6, part 3, and Corollary 9.129.5, $h(K_0(z))$ is algebraically maximal. By Theorem 9.53.18, part 4, $\tau(K') = 2$, and by Corollary 9.61.12, part 3, $K'$ lies in cell 3. The pair $(Y, z)$ is a generalized Hahn datum (Theorem 9.53.18, part 1), so $K'$ is a field of data of T5-R (Theorem 9.37.5, part 4). Theorem 9.121.25 applies with the presentation $(z, Y)$. $\square$

For E8 with $t = u^{-1}$ the same computation gives $\nu(\theta_1) = w/3$, about $-0.222$, which is at least $-\frac23$. Since $p = 3$ there, part 3 has only the form of a statement about presentations: $(z, Y)$ has an algebraically maximal first entry. Corollary 9.132.3, part 7, showed that the coordinate $v$ of the literal tails of E2 and E8 fails. Corollary 9.136.7 shows that the coordinate $z$ of the same bases does not fail.

**Remark 9.136.8 (the field $E(\theta)$).** By Proposition 9.132.14, part 2, $E(\theta) = h(K_0(\theta_1))$ for E2 and E8. For the bases of Corollary 9.136.7, part 1, $E(\theta)$ is a ramified extension of degree $p$ of the algebraically maximal field $E$ (Proposition 9.53.8). Algebraic maximality does not ascend in general (Remark 9.129.2). So whether $E(\theta)$ is algebraically maximal stays open, also for E2 and E8. For other (S1) bases $E$ itself need not be algebraically maximal. The descent of Lemma 9.129.1 goes only from $E(\theta)$ to $L(\theta)$, and $L(\theta)$ is now known for these bases. So the descent gives nothing new here. Proposition 9.132.14, part 2, shows only that $E(\theta)$ algebraically maximal implies $L(\theta)$ algebraically maximal. The two questions are not known to be equivalent.

Status: a remark of this project from the q9826j research notes, checked by the referee report on them, with its repair J7 ($E$ is called algebraically maximal only for the bases of Corollary 9.136.7, part 1).

This statement is not in Lean.

### Part D. Case (b)

Case (b) is part 3 of Example 9.132.9: $p = 2$, $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt3$ with the positive basis $(1, \sqrt3)$, $\delta_n = \beta^n$ with $\beta = 7 - 4\sqrt3$, and $g = 1$. Here $\beta$ is a unit of norm $1$ in $(0, 1)$. Every $\delta_n$ lies in the class $(1, 0)$ modulo $2\Gamma$, and modulo $4\Gamma$ the classes alternate between $(3, 0)$ and $(1, 0)$. The exponents $f_n = (1 - \beta^n)/2$ of $Z$ lie in $\Gamma$, increase strictly to $\frac12$, and alternate between the classes $(1, 0)$ and $0$ modulo $2\Gamma$. For example $f_1 = -3 + 2\sqrt3$. By Proposition 9.132.10, no base change through the limit $g/p$ decides whether $E = h(K_0(Z))$ is algebraically maximal. This Setting lies outside the Setting of Section 9.121.

We first treat the inseparable half. Theorem 9.57.15 proves it in $Y$-degree at most $1$ for series of irrational breadth. We show that its proof works at every breadth under (GEN).

**Proposition 9.136.9 (the inseparable half at every breadth).** Take the Setting of Part E of Section 9.57, for any $p$: $Y = \sum_nc_nu^{e_n}$ with $c_n \in k^\times$ and $e_n \in \Gamma$ increasing strictly to a real number $\lambda$, and $L = h(K_0(Y))$. Assume (GEN) and $|R| \ge 2$, where $R$ is the set of recurring classes of the $e_n$ modulo $p\Gamma$ and the class $0$ is allowed.

1. The conclusion of Theorem 9.57.15 holds for every $\lambda$, in $\mathbb{Q}\Gamma$ or not. So for every admissible $\Delta$ and every $c \in L_\Delta \setminus L_\Delta^p$ of $Y$-degree at most $1$, the extension $L_\Delta(c^{1/p})/L_\Delta$ is ramified.
2. If $p = 2$, then $L_\Delta$ has no proper immediate purely inseparable algebraic extension.

Status: a result of this project from the q9826j research notes, checked by the referee report on them, which read the proof of Theorem 9.57.15 step by step against part 1 and found it correct. It rests on that reading. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) We go through the proof of Theorem 9.57.15. These steps make no use of $\lambda$: the $p$-basis step; the degree $0$ case (Lemma 9.33.1, part 2); the congruence of the values modulo $\Delta$ and the distinct cosets, where the shift $\lambda/p$ is common to all terms; the sum rule; the choice of $d$, which uses $|R| \ge 2$ and the cosets $g_\sigma/p + \Delta$; and the scaling by Lemma 9.21.8, part 2. The hypothesis $\lambda \notin \mathbb{Q}\Gamma$ enters at one place only: the distances $\operatorname{dist}(W_\rho, L_\Delta) = \lambda'_\rho$, not attained, at every admissible $\Delta$, which come from Proposition 9.57.14, part 2. Under (GEN), Proposition 9.57.14, part 3, gives the same distances for every $\lambda$ and every admissible $\Delta$. So the proof goes through.

(2) For $p = 2$ the $p$-basis $u^{\gamma_1}, \dots, u^{\gamma_r}, Y$ gives every $c \in L_\Delta$ the form $\sum_\tau(a_\tau^2 + b_\tau^2Y)u^{g_\tau}$. So every $c$ has $Y$-degree at most $1$. Let $N$ be a proper immediate purely inseparable algebraic extension of $L_\Delta$. Take $y \in N \setminus L_\Delta$, and let $i \ge 0$ be the largest integer with $x = y^{2^i} \notin L_\Delta$. Then $x^2 \in L_\Delta$, and $c = x^2 \notin L_\Delta^2$. The field $L_\Delta(x)$ lies in $N$, so it is immediate over $L_\Delta$. This contradicts part 1. $\square$

**Remark 9.136.10 (open item 3 of Section 9.57 for $p = 2$).** Let $p = 2$ and $\lambda \notin \mathbb{Q}\Gamma$. Every element of $L_\Delta$ has $Y$-degree at most $1$, so Theorem 9.57.15 already covers every $c$, without (GEN), and the argument of Proposition 9.136.9, part 2, applies. So for $p = 2$ the inseparable half of open item 3 of Section 9.57, in $Y$-degree at least $2$, is empty. Only the Artin-Schreier half and the transcendence of the $W_\rho$ remain there.

Status: a remark of this project from the q9826j research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

**Corollary 9.136.11 (case (b) with generic coefficients).** In case (b), assume that the $c_n$ are algebraically independent over $\mathbb{F}_2$. Then $E$ has no proper immediate purely inseparable algebraic extension. So $E$ is algebraically maximal if and only if it has no proper immediate separable algebraic extension.

Status: a result of this project from the q9826j research notes, checked by the referee report on them, with its repair J8 (the separable half is the analogue of open item 3 of Section 9.57 at $\lambda = \frac12$). The classes were checked by exact computation. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The field $E = h(K_0(Z))$ is the field $L$ of the Setting of Part E of Section 9.57 for the series $Z$, with $\lambda = \frac12$, $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt3$ and the positive basis $(1, \sqrt3)$. The coefficients $\zeta_n = c_n^{1/2}$ satisfy (GEN), since the $c_n$ do. The recurring classes of the $f_n$ are $R = \{(1, 0), 0\}$. Proposition 9.136.9, part 2, at $\Delta = \Gamma$ gives the first claim. For the second, let $N/E$ be a finite immediate extension, and let $N_s$ be the separable closure of $E$ in $N$. Then $N_s/E$ is immediate and separable. If $E$ has no proper immediate separable algebraic extension, then $N_s = E$. So $N/E$ is immediate and purely inseparable, and $N = E$ by the first claim. $\square$

So in case (b) the open half for $E$ is the separable one. It is the analogue of open item 3 of Section 9.57 at $\lambda = \frac12$, where no analogue of the loop of Proposition 9.33.11 is known. Algebraic maximality is a property of the field, so another generator of $E$ changes only which tests apply, not the answer. Base change to $\Gamma + \mathbb{Z}\frac12$ gives a field with one class, which is not algebraically maximal, and algebraic maximality does not ascend (Proposition 9.132.10 and Remark 9.129.2). So that route gives nothing for $E$.

The following is a heuristic, not a proof. No Frobenius alignment is visible inside $E$. The series $Z$ accumulates at $\frac12$, its Frobenius images $Z^{2^j}$ accumulate at $2^{j-1}$, which lies in $\Gamma$ for $j \ge 1$, and $Y$ accumulates at $0$. Since $2^{j-1} - \frac12 \notin \Gamma$, no monomial of $K_0$ moves a Frobenius image onto the accumulation point of $Z$.

A tail can supply the alignment that $E$ lacks. We take the data of Theorem 9.53.18 over case (b), with $t = u^{-1}$ and $\mu = u$. Then (44.2) holds, since $-1 \le f_1 - 1$. The value $w = -1 + f_1 = -4 + 2\sqrt3$, about $-0.536$, is negative. Also $\nu(\theta_1) = w/2$, about $-0.268$, is at least $-\frac12$, $\nu(\mu) = 1 > -w$, and $\Lambda_\theta = \frac12$. The tail is $w' = \sum_n\alpha_nu^{l_n}$ with $l_n \in \Gamma$ increasing strictly to $\Lambda_w$ and $l_1 > 1$, and (Gen) holds: the $c_n$ and the $\alpha_n$ together are algebraically independent over $\mathbb{F}_2$. Put $z = u\theta + w'$ and $K' = K_0(Y, z)$. By Theorem 9.53.18, part 4, $\tau(K') = 2$. Put
$$Q = z/u = \theta + b, \qquad b = w'/u, \qquad R = \varphi(b), \qquad \Gamma'' = \Gamma + \mathbb{Z}\tfrac12,$$
with the basis $(\frac12, \sqrt3)$ of $\Gamma''$. Since $\varphi(\theta) = t^2Z^2 = u^{-2} \cdot uY = u^{-1}Y$, we have $R = \varphi(Q) - u^{-1}Y$, so $R \in K'$ and $Y = u(\varphi(Q) - R)$. We use two conditions on the tail.

- (T1) $\Lambda_w \in \frac12 + \Gamma$.
- (T2) For infinitely many $n$, the $\sqrt3$-coordinate of $\Lambda_w - l_n - \frac12 \in \Gamma$ is odd. Equivalently, the gaps $\Lambda_w - l_n$ have a recurring class modulo $2\Gamma''$ other than the class $(1, 0)$ of $\frac12$.

**Theorem 9.136.12 (an aligned tail over case (b)).** Assume (Gen), (T1) and (T2). Put $\kappa = u^{1/2 - \Lambda_w}$, which lies in $K_0$, and for $J \ge 0$
$$w_J = Q + (1 - \kappa)\sum_{i=0}^{J}R^{2^i} = \theta + \kappa b + (1 - \kappa)b^{2^{J+1}}.$$
Then $K' = K_0(w_J, R)$, and $h(K_0(w_J))$ is algebraically maximal for $J$ large. So $K'$ has a presentation with an algebraically maximal first entry.

Status: a result of this project from the q9826j research notes, checked by the referee report on them, with its repair J9 in the scope remark below. The data were checked by exact computation. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The formula and the presentation. As in the proof of Theorem 9.136.3, part 1, with $p = 2$, $\sum_{i=0}^{J}R^{2^i} = b^{2^{J+1}} - b$, so $w_J = \theta + b + (1 - \kappa)(b^{2^{J+1}} - b)$, which is the formula. The element $w_J$ is $Q$ plus a polynomial in $R$ over $K_0$. Since $z = uQ$ and $Y = u(\varphi(Q) - R)$, we get $K' = K_0(Q, R) = K_0(w_J, R)$. The monomial $\kappa$ lies in $K_0$ by (T1).

The center. Put $D_0 = \nu(t) + \frac12 = -\frac12$ and $\omega_0 = tZ + \kappa b$. The exponents of $tZ$ are the $f_n - 1$, with the gaps $D_0 - (f_n - 1) = \beta^n/2$. The exponents of $\kappa b$ are the $l_n - \Lambda_w - \frac12$, which lie in $\Gamma$ by (T1), with the gaps $\Lambda_w - l_n$. So $\omega_0$ is a series with exponents in $\Gamma$ that increase strictly to $D_0$, after we merge the two parts. At a coincidence $\beta^m/2 = \Lambda_w - l_n$ the coefficient is $c_m^{1/2} + \alpha_n$, which is not $0$. By Theorem 9.37.2, part 3, $\omega_0$ is transcendental over $K_0$, of transcendental type, with $\operatorname{dist}(\omega_0, K_0) = D_0$.

The center is algebraically maximal. Put $K''_0 = K_0(u^{1/2}) = k(u^\gamma : \gamma \in \Gamma'')$ and $y' = u^{-D_0}\omega_0$. The exponents of $y'$ are minus the gaps. They lie in $\Gamma''$ and increase strictly to $0$. Write $\beta^n = a_n + b_n\sqrt3$. Since $\beta \equiv (3, 0)$ modulo $4\Gamma$, $a_n$ is odd and $b_n \equiv 0$ modulo $4$. In the basis $(\frac12, \sqrt3)$ the gap $\beta^n/2$ has the coordinates $(a_n, b_n/2)$, so it lies in the class $(1, 0)$ of $\Gamma''/2\Gamma''$. The tail gaps lie in $\frac12 + \Gamma$, so their first coordinate is odd, and they lie in $(1, 0)$ or $(1, 1)$. By (T2) the class $(1, 1)$ recurs. So $y'$ has exactly two recurring classes. Its coefficients satisfy (GEN), by the argument of the proof of Theorem 9.136.3, part 3, with the $c_n^{1/2}$ and the $\alpha_n$. The group $\Gamma''$ is free of rank $2$ with the positive basis $(\frac12, \sqrt3)$. So Corollary 9.57.5, part 1, over $\Gamma''$ shows that $h(K''_0(y'))$ is algebraically maximal. Now we descend as in the proof of Theorem 9.129.8, part 1. The field $N = h(K_0(\omega_0))$ lies in $H$, so it is immediate over $K_0$ with the value group $\Gamma$. The element $\frac12$ has order $2$ modulo $\Gamma$. So $[N(u^{1/2}) : N] \le 2$, while the value group of $N(u^{1/2})$ contains $\Gamma''$, of index $2$ over $\Gamma$. By the fundamental inequality [EP], the degree and the ramification index are both $2$. As in Step 2 of the proof of Theorem 9.129.3, $N(u^{1/2}) = h(K''_0(y'))$. Lemma 9.129.1 shows that $N$ is algebraically maximal.

The ball. We have $w_J - \omega_0 = \theta_1 + (1 - \kappa)b^{2^{J+1}}$. By Theorem 9.44.2, part 1, $\nu(\theta_1) = w/2 \ge \nu(t) + \frac12 = D_0$. Since $\Lambda_w > l_1 > 1 > \frac12$, we have $\nu(1 - \kappa) = \frac12 - \Lambda_w$, so
$$\nu((1 - \kappa)b^{2^{J+1}}) = \tfrac12 - \Lambda_w + 2^{J+1}(l_1 - 1),$$
which is at least $D_0$ for $J$ large, since $l_1 > 1$. The ball lemma with $\omega = w_J$ shows that $h(K_0(w_J))$ is valued-isomorphic to $N$, so it is algebraically maximal. $\square$

**Example 9.136.13 (an aligned tail).** Take $\Lambda_w = \frac32$ and $l_n = \frac32 - \varepsilon_n$ with $\varepsilon_n = \beta^n(1 + 2\sqrt3)/2$. With $\beta^n = a_n + b_n\sqrt3$ as above, $\beta^n(1 + 2\sqrt3) = (a_n + 6b_n) + (2a_n + b_n)\sqrt3$, where $a_n + 6b_n$ is odd and $2a_n + b_n$ is even. So $\varepsilon_n \in \frac12 + \Gamma$ and $l_n \in \Gamma$. The $\varepsilon_n$ decrease strictly to $0$, so the $l_n$ increase strictly to $\frac32$. Also $\beta(1 + 2\sqrt3) = -17 + 10\sqrt3$, so $\varepsilon_1$ is about $0.160$ and $l_1$ is about $1.340$, which is above $1$. (T1) holds. In the basis $(\frac12, \sqrt3)$ the gap $\varepsilon_n$ has the coordinates $(a_n + 6b_n, a_n + b_n/2)$, and $a_n + b_n/2$ is odd. So every $\varepsilon_n$ lies in the class $(1, 1)$, and (T2) holds. No $\varepsilon_n$ equals some $\beta^m/2$, since $1 + 2\sqrt3$ has the norm $-11$ and is not a unit. Here $\kappa = u^{-1}$, and for $J = 0$ the error has the value $-1 + 2(l_1 - 1)$, about $-0.32$, which is at least $-\frac12$. So
$$w_0 = z/u + (1 + u^{-1})R$$
is an explicit coordinate of $K'$ with an algebraically maximal first level.

Status: an example of this project from the q9826j research notes, checked by the referee report on them. The data were checked by exact computation in both.

This statement is not in Lean.

Scope. The group $\mathbb{Z} + \mathbb{Z}\sqrt3$ lies outside the Setting of Section 9.121. So Theorem 9.136.12 is a statement about presentations, and it does not speak of kind (O-a). It says nothing about $E$ itself. The center $tZ$ alone has the one class $(1, 0)$ over $\Gamma''$, and the second class comes from the tail. If $\Lambda_w \in \Gamma$, for instance for $l_n = 2 - \delta_n$, then no $\kappa \in K_0$ moves $b$ or any $b^{2^j}$ onto $D_0 = -\frac12$, which is not in $\Gamma$. For the coordinate $z$ of such a base, the question is the same as whether $E$ is algebraically maximal, by Theorem 9.136.6, part 3. If (T1) holds and (T2) fails, the merged series has one class over $\Gamma''$, and nothing follows.

### Part E. The family of Sections 9.106 and 9.115

In this part $p = 2$ and $\Gamma = \Gamma_0$. We use the family of Definition 9.106.1: $t_2 = y_0$, $y_n = \sum_{j \ge n}a_j^{1/2^n}u^{\gamma_j/2^n}$, $s_n = a_n^{1/2^n}u^{\gamma_n/2^n}$, $\mu_n = \nu_n - \gamma_n/2^n$, $c_n = b_nu^{\mu_n}$, $t_1 = \sum_nc_ny_n$, $R_N = \sum_{n \ge N}c_ny_n$, $U = K_0(t_2)$ and $F = K_0(t_1, t_2)$. The relation $y_{n-1} = s_{n-1} + y_n^2$ holds for $n \ge 1$. Section 9.106 writes $E$ for $K_0(t_1)$. In this section $E$ is the field $h(B)(Z)$ of Parts C and D, so we write $h(K_0(t_1))$ and do not use the letter $E$ for it. By Corollary 9.106.13, every member $F$ of the family is a field of data of T5-R with $\tau(F) = 2$.

**Proposition 9.136.14 (the first level of $t_1$).** For every member of the family, $h(K_0(t_1))$ is valued-isomorphic over $K_0$ to $h(U)$. So it is not algebraically maximal.

Status: a result of this project from the q9826j research notes, checked by the referee report on them, with its repair J10: the second claim is Remark 9.132.19, part 1, and only the isomorphism is new. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The element $c_0t_2 = b_0\sum_ja_ju^{\mu_0 + \gamma_j}$ has exponents in $\Gamma_0$ that increase strictly to $\mu_0 + \lambda = \nu_0 + \Delta = e_0$. By Theorem 9.37.2, part 3, it has transcendental type with distance $e_0$. We have $t_1 - c_0t_2 = R_1$, and $\nu(R_1) = \nu_1$ by Lemma 9.106.2, part 1. By Definition 9.106.1, part 2, $\nu_1 - \nu_0 > \Delta$, so $\nu_1 > e_0$. The ball lemma with $\omega_0 = c_0t_2$ and $\omega = t_1$ gives a valued isomorphism $h(K_0(t_1)) \to h(K_0(c_0t_2)) = h(U)$ over $K_0$. By Remark 9.132.19, part 1, $h(U)$ is not algebraically maximal, with the witness $y_1$. $\square$

This is consistent with Corollary 9.106.20, which shows that no good pair of a member starts with $K_0(t_1)$ or with $U$. So the coordinates $t_1$ and $t_2$ of $F$ both have first levels that are not algebraically maximal.

**Proposition 9.136.15 (the squares of the blocks).** For every $n \ge 1$,
$$u^{\mu_{n-1} - 2\mu_n}(c_ny_n)^2 = \frac{b_n^2}{b_{n-1}}\left(c_{n-1}y_{n-1} - c_{n-1}s_{n-1}\right).$$
So the square of block $n$ of $t_1$ is, up to an element of $K_0$, the multiple $(b_n^2/b_{n-1})u^{2\mu_n - \mu_{n-1}}$ of block $n - 1$.

Status: a result of this project from the q9826j research notes, checked by the referee report on them. The identity was checked by exact computation over $\mathbb{F}_2$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* We have $(c_ny_n)^2 = b_n^2u^{2\mu_n}y_n^2$ and $y_n^2 = y_{n-1} - s_{n-1}$. So the left side is $b_n^2u^{\mu_{n-1}}(y_{n-1} - s_{n-1})$, and $u^{\mu_{n-1}} = c_{n-1}/b_{n-1}$. $\square$

**Remark 9.136.16 (a common mechanism, as a heuristic).** In every case of Parts A to D where we find an algebraically maximal first entry, the entry is a combination, with coefficients in $K_0$, of elements of the field whose leading series contains two series that accumulate at the same point with different classes. The second series has one of two sources. It is a Frobenius image $\kappa b^{p^j}$ of a tail $b$ whose coefficients are independent of those of the center, aligned by a monomial $\kappa$ (Theorems 9.136.1, 9.136.3 and 9.136.12). Or it is a tail that already accumulates at the point of the center with another class (Corollaries 9.132.3 and 9.132.5). This much is a summary of what is proved. The rest of this remark is a heuristic, not a proof. One may expect that the one-class obstruction of Proposition 9.132.6 is broken exactly when such a second series exists, and that this needs two things: (i) a second series with independent coefficients that enters additively, and (ii) alignment of the accumulation points modulo $\Gamma$. Only the "if" direction is proved, and only in the listed cases. In case (b), (ii) fails inside $E$, and Theorem 9.136.12 supplies both from an aligned tail. The family seems to fail (i). The $b_n$ are independent, but they enter as block multipliers, not as a separate additive series. The only Frobenius relations in $F$ are the purely inseparable relations $y_{n-1} = s_{n-1} + y_n^2$, and by Proposition 9.136.15 they move block $n$ onto block $n - 1$ with a multiplier that depends on $n$. So no single $\kappa \in K_0$ aligns a Frobenius image of $t_1$ with $t_1$ in all blocks, and the blocks accumulate at the distinct points $e_n$. This does not show that no coordinate of $F$ has an algebraically maximal first level.

Status: a remark of this project from the q9826j research notes, checked by the referee report on them, with its repair J11: the "exactly when" sentence and the paragraph on the family are labelled as heuristic.

This statement is not in Lean.

**Conjecture 9.136.17 (the coordinates of the family).** For every member $F$ of the family, every coordinate $w$ of $F$ (Definition 9.117.1, part 2) has $h(K_0(w))$ not algebraically maximal.

Status: a conjecture of this project from the q9826j research notes. The referee report on them calls it honestly labelled and plausible, but supported only by Propositions 9.136.14 and 9.136.15 and the heuristic of Remark 9.136.16.

This statement is not in Lean.

The next proposition shows what an algebraically maximal coordinate of a member would mean. Here a member $F$ is the candidate field of (O2) itself, not a base of a step, so the dichotomy of Theorem 9.121.25 does not apply to it directly. Proposition 9.126.21 applies instead.

**Proposition 9.136.18 (an algebraically maximal coordinate of a member).** Let $F$ be a member of the family, and let $w$ be a coordinate of $F$ with $h(K_0(w))$ algebraically maximal. Then $\operatorname{dist}(w, K_0)$ is finite, $w$ has transcendental type over $K_0$, $F$ does not lie in (O2), and $F$ does not lie in cell 4. So $F$ lies in cell 3, and M($F$) holds.

Status: a result of this project from the q9826j research notes, checked by the referee report on them, with its repair J12: the step that makes the distance finite. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Let $F = K_0(w, s)$. Since $F$ has transcendence degree $2$ over $K_0$, $w$ is transcendental over $K_0$. Suppose that $\operatorname{dist}(w, K_0) = \infty$. Then $w$ lies in the closure of $K_0$, so $w \in \operatorname{cl}(s)$ (Definition 9.8.1). Lemma 9.8.5 with $(s_1, s_2) = (w, s)$ gives $\tau(F) \le 1$. This is false by Corollary 9.106.13. So $D = \operatorname{dist}(w, K_0)$ is finite. By Theorem 9.37.2, part 1, $w$ has transcendental type over $K_0$. Now apply Proposition 9.126.21 with $\omega_0 = \omega = w \in F \subseteq F^h$. If $F$ lay in (O2), part 2 there would say that $w$ is not a coordinate of $F$, which is false. So $F$ is not in (O2). Part 3 there says that $F$ is not in cell 4. By Corollary 9.106.19, part 3, $F$ lies in cell 3 or in cell 4, so it lies in cell 3. By Theorem 9.106.22, M($F$) holds, since $F$ is not in (O2). $\square$

**Remark 9.136.19 (what the conjecture decides).** Proposition 9.136.18 gives the exact relation between Conjecture 9.136.17 and Question 9.8.26. Let $F$ be a member of the family. If $F$ lies in cell 4, or if $F$ lies in (O2), then Conjecture 9.136.17 holds at $F$. So the conjecture at a member is a necessary condition for that member to answer Question 9.8.26 positively, and also for that member to lie in (O2), which is the subject of Question 9.11.18. Conversely, if the conjecture fails at every member, then no member lies in cell 4 or in (O2), and the family gives no answer to these questions. The conjecture does not decide leaf R-CP1 by itself. A proof of the conjecture would not put any member in cell 4: Corollary 9.106.19, part 3, would still leave each member in cell 3 or cell 4, and some other argument would have to exclude cell 3. A disproof at one member would place that member in cell 3, and it would say nothing about the other members or about fields outside the family. So the conjecture is a test that the family must pass before it can give a field of cell 4. It is not a proof of R-CP1, and it is not a reduction of R-CP1.

Status: a remark of this project from the q9826j research notes, checked by the referee report on them, with its repair J12. The notes read the conjecture as consistent with the hope that a member lies in cell 4. We state only the necessary condition that Proposition 9.136.18 proves.

This statement is not in Lean.

### What stays open

1. Special coefficients for Theorems 9.136.1 and 9.136.3: the base of Proposition 9.132.12, and the bases of Theorem 9.61.13, when the $c_k$ and the $r_n$ are not jointly generic, in particular $c_k \in \overline{\mathbb{F}}_2$ with generic $r_n$. There Corollary 9.57.5 does not apply to the leading series, and $\tau = 2$ and the cell need Theorem 9.61.13, part 3 (ii), instead of part 4.
2. The exceptional pattern of Theorem 9.136.3: $L_\varrho \in \Gamma$ and $R_A = R_\varrho = \{0\}$. Every aligned element has a first level that is not algebraically maximal (Remark 9.136.4, part 2). Whether some other coordinate has an algebraically maximal first level is open. In the Setting of Section 9.121 this is the sharpest remaining candidate for kind (O-b) among the data of Theorem 9.61.13.
3. Tails of Theorem 9.61.13 with no $p^jL_\varrho \in \Gamma$: $L_\varrho \notin \mathbb{Q}\Gamma$, or the order of $L_\varrho$ modulo $\Gamma$ not a power of $p$.
4. Case (b): is $E$ algebraically maximal? Under (GEN) this is the separable half (Corollary 9.136.11), the analogue of open item 3 of Section 9.57 at $\lambda = \frac12$. Without (GEN) the inseparable half is open too.
5. For $p > 2$, the inseparable half in $Y$-degree at least $2$ under (GEN), at $\lambda \in \mathbb{Q}\Gamma$. Proposition 9.136.9 covers only $Y$-degree at most $1$.
6. Case (b) bases of Theorem 9.53.18 whose tail fails (T1) or (T2), including the tails with $\Lambda_w \in \Gamma$: does some presentation have an algebraically maximal first entry? For the coordinate $z$ this is item 4, by Theorem 9.136.6, part 3.
7. Is $E(\theta)$ algebraically maximal for the data of Theorem 9.53.18, also for E2 and E8 (Remark 9.136.8)?
8. $L(\theta)$ and $h(K_0(z))$ for the (S1) bases where $E$ is not known to be algebraically maximal. By Theorem 9.136.6 this is the same question as whether $E$ is algebraically maximal.
9. Conjecture 9.136.17, and whether some member of the family lies in cell 4.
10. The existence of a base of kind (O-b) with $\tau = 2$ (open item 3 of Section 9.121). Theorems 9.136.1 and 9.136.3 remove the base of Proposition 9.132.12 and most generic data of Theorem 9.61.13, and Corollary 9.136.7 removes the literal E2 data of Theorem 9.53.18. The patterns of items 1 to 6 stay open. So do a recurring class $0$ next to other classes in bases outside Theorem 9.61.13, sequences without (SEP) and without (GEN), and every $p$ or $\Gamma$ outside the Setting of Section 9.121, where the handbook has no dichotomy.
11. An outside reading of Theorems 9.136.1, 9.136.3, 9.136.6 and 9.136.12 and of Proposition 9.136.9, which rests on a step-by-step reading of the proof of Theorem 9.57.15. Also an outside reading of Theorem 9.33.36 and Corollary 9.41.5, part 3, on which Corollary 9.136.7 rests.
12. Question 9.8.26 itself, leaf R-CP1 and $\mathrm{Res}(p, 4)$. Nothing in this section decides them.

### Exercises

1. Check the identity of Theorem 9.136.1, part 1, by expanding $Y + u_1^{-2}z^2 + (u_1^{-2} + u_1^{-4})v^2$. *Hint:* in characteristic $2$, $(a + b)^2 = a^2 + b^2$, and $v^2 = \varrho^2 + u_1^{-2}\varrho^4$.
2. Show that $\beta^k \ne 2\beta^n$ for all $k, n \ge 1$, with $\beta = 3 - 2\sqrt2$. *Hint:* the norm of $2$ is $4$, and the norm of a unit is $\pm1$.
3. In the data of Theorem 9.136.1, show that $w_{1,1}(u^{-2}) = w^*$. *Hint:* $Q^2 - P = u_1^{-2}z^2 + Y$ and $R = v/u_1$.
4. In Example 9.136.5, show that every $\beta_3^n$ lies in the class $(1, 0)$ modulo $3\Gamma$, and compute the error value $-3 + 9(1 - \beta_3)$ for $J = 1$. *Hint:* $577 \equiv 1$ and $408 \equiv 0$ modulo $3$, and $3\Gamma$ is an ideal of $\mathbb{Z}[\sqrt2]$.
5. Show that the isomorphism of Theorem 9.136.6, part 2, sends $Y$ to $Y - t^{1-p}Z/a_0$. *Hint:* $\varphi(tZ) = t^pZ^p - tZ$.
6. Show that if $j_0 \ge 1$ is the least $j$ with $p^jL_\varrho \in \Gamma$, then $p^{j_0}L_\varrho \notin p\Gamma$. *Hint:* $\Gamma$ has no torsion.
7. In Example 9.136.13, check that $\beta(1 + 2\sqrt3) = -17 + 10\sqrt3$, that $l_1 > 1$, and that the error for $J = 0$ is at least $-\frac12$. *Hint:* $10\sqrt3$ is about $17.3205$.
8. Prove the identity of Proposition 9.136.15. *Hint:* $y_{n-1} = s_{n-1} + y_n^2$ and $c_n = b_nu^{\mu_n}$.

### What this section does not prove

1. It does not answer Question 9.8.26, and it does not prove leaf R-CP1 or $\mathrm{Res}(p, 4)$.
2. It does not find a base of kind (O-b), and it does not show that none exists. It does not decide the base of Proposition 9.132.12 for special coefficients, or the exceptional pattern of Theorem 9.136.3.
3. It does not decide whether $E$ is algebraically maximal in case (b).
4. It does not decide whether $E(\theta)$ is algebraically maximal, and it decides $L(\theta)$ only where $E$ is decided.
5. It does not prove Conjecture 9.136.17, and it does not show that a member of the family lies in cell 4 or in cell 3. The conjecture is a necessary condition for a member to lie in cell 4, not a proof that one does.
6. It does not give an outside reading of Theorem 9.33.36 or Corollary 9.41.5, part 3.
7. It does not formalize any statement in Lean.

### The next step

Frobenius alignment removes the generic bases of Theorem 9.61.13 as candidates for kind (O-b), with one exceptional pattern. The next tests are the special coefficients and that pattern. For special coefficients the leading series $x_j$ has dependent coefficients, and Corollary 9.57.5 no longer applies. The criteria of Section 9.33 with (H0), (H2) and (SEP) are the natural replacement, applied to the merged sequence of $x_j$. In the exceptional pattern every class is $0$, and one needs a coordinate whose leading series has a nonzero class, perhaps from a product of the tail with the center. In case (b) the open half is the separable one (Corollary 9.136.11). A study of the Artin-Schreier extensions of $E$ at $\lambda = \frac12$, along the lines of the loop of Proposition 9.33.11, is the direct route. For the family, Proposition 9.136.18 shows that a member of cell 4 must pass Conjecture 9.136.17. A test of the conjecture on the coordinates that combine $t_1$, $t_2$ and the Frobenius images $y_n^2$ with coefficients in $K_0$ would show whether the block multipliers of Proposition 9.136.15 really block every alignment.

### Status

- Theorem 9.136.1, Remark 9.136.2, Theorem 9.136.3, Remark 9.136.4, Theorem 9.136.6, Corollary 9.136.7, Remark 9.136.8, Proposition 9.136.9, Remark 9.136.10, Corollary 9.136.11, Theorem 9.136.12, Example 9.136.13, Propositions 9.136.14 and 9.136.15, Remark 9.136.16, Conjecture 9.136.17, Proposition 9.136.18 and Remark 9.136.19 are results of this project. They come from the q9826j research notes and the referee report on them, which found no false statement. Example 9.136.5 comes from the referee report. We use only the items that the report lists as safe, with every repair applied: J1 (Theorems 9.136.1 and 9.136.3 cite that the bases are fields of data of T5-R), J2 and J3 (Theorem 9.136.3, part 3), J4 (the wording of Theorem 9.136.3, part 4), J5 (Theorem 9.136.6, part 2, is over $K_0$ and not over $L$), J6 (Proposition 9.129.10, part 3, is not used for the data of Theorem 9.53.18), J7 (Remark 9.136.8), J8 (Corollary 9.136.11), J9 (the scope of Theorem 9.136.12), J10 (Proposition 9.136.14), J11 (Remark 9.136.16), J12 (Proposition 9.136.18), J13 (the labels of Section 9.126) and J14 (open items 5 and 11, and the updates of Section 9.132).
- Relativity: Corollary 9.136.7, parts 1 and 3, rests on Theorem 9.33.36 and Corollary 9.41.5, part 3, through Theorem 9.129.3 and Corollary 9.129.5. These results have had no outside reading. Proposition 9.136.9 rests on a step-by-step reading of the proof of Theorem 9.57.15.
- The exact computations were done on a server of the project in plain Python, with exact arithmetic in $\mathbb{Q} + \mathbb{Q}\sqrt d$ and polynomial identities over $\mathbb{F}_p$. The author's script has 63 checks and the referee's script has 113 checks. All pass. No proof depends on these computations.
- Question 9.8.26, leaf R-CP1 and $\mathrm{Res}(p, 4)$ are not proved. They stay open.
- Lean: not formalized. No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

Frobenius alignment is a telescoping device. In characteristic $p$ the Artin-Schreier element $R = \varphi(b)$ and its Frobenius images give $b^{p^{J+1}} - b^{p^j}$ as a sum, so a field that contains $R$ contains every difference of two Frobenius images of $b$. A monomial factor then moves one image to a point of our choice, and the ball lemma removes the far image $b^{p^{J+1}}$. The class analysis of Section 9.57 decides the leading series that remains. The descent in Theorem 9.136.12 is the descent of Section 9.129. The base change by $u^{1/2}$ has degree $2$ and ramification index $2$, and that is all that Lemma 9.129.1 needs.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: the Hahn fields $H$ and $\mathbb{M}$ are henselian, so the first levels of series in $H$ lie in $H$, in Theorem 9.136.12.
- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: the fundamental inequality, in Theorem 9.136.12; the uniqueness of the extension of the valuation of a henselian field, through the ball lemma.

Cross-references: Section 9.8 (Definition 9.8.1, Lemma 9.8.5, Question 9.8.26), Section 9.11 (Question 9.11.18), Section 9.33 (Lemma 9.33.1, Proposition 9.33.11, Proposition 9.33.30, Theorem 9.33.36, Definition 9.33.45), Section 9.37 (Theorem 9.37.2, Theorem 9.37.5), Section 9.41 (Corollary 9.41.5), Section 9.44 (Theorem 9.44.2, Corollary 9.44.3), Section 9.53 (Proposition 9.53.8, Theorem 9.53.18), Section 9.57 (Definition 9.57.1, Corollary 9.57.5, Proposition 9.57.14, Theorem 9.57.15), Section 9.61 (Corollary 9.61.12, Theorem 9.61.13), Section 9.106 (Definition 9.106.1, Lemma 9.106.2, Corollary 9.106.13, Corollary 9.106.19, Corollary 9.106.20, Theorem 9.106.22), Section 9.115, Section 9.117 (Definition 9.117.1), Section 9.121 (Definition 9.121.1, Theorem 9.121.25, Remark 9.121.26), Section 9.126 (Lemma 9.126.1, Proposition 9.126.21, Propositions 9.126.27 and 9.126.28, Lemma 9.126.29, Remark 9.126.30), Section 9.129 (Lemma 9.129.1, Remark 9.129.2, Theorem 9.129.3, Corollary 9.129.5, Theorem 9.129.8, Proposition 9.129.10), Section 9.132 (Corollaries 9.132.3 and 9.132.5, Proposition 9.132.6, Theorem 9.132.7, Example 9.132.9, Propositions 9.132.10, 9.132.12 and 9.132.14, Remark 9.132.19).
