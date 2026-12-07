---
title: "The Test 2 route for the family at p = 2"
nodes: []
sources: [Kap42, EP, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The Test 2 route for the family at p = 2

Sections 9.108 and 9.109 attacked the family of Section 9.106 one first entry at a time. They showed that many elements $w$ of $F$ are the first entry of no generating good pair. That method can exclude cell 3 only after it has treated every $w \in F$, and the list of open first entries is long. This section tests a shorter route to cell 3, and it tests the root $z_1$ of Section 9.108 for case 8 of Theorem 9.7.2.

The route comes from Section 9.20. There the fields of Test 2 type are built from a series $\vartheta^\circ$ with a fixed tail and a small element $z$. Corollary 9.31.8 proves that every such field lies in cell 3, has M, and lies outside (O2). Its proof holds for every algebraically closed residue field of characteristic 2. Remark 9.109.19 observed that this is the right analogue of case 9 for the family, whose residue field has infinite transcendence degree over $\mathbb{F}_2$. So a presentation of a member $F$ as a field of Test 2 type would settle the member at once: cell 3, M($F$), and $F \notin$ (O2). This is the motivation for the section.

The section has two halves. The first half says exactly what such a presentation needs. A presentation exists if and only if $F$ contains an element $f$ of *$\vartheta$-type*, an element that agrees with the Test 2 series $\vartheta$ below the value $-1$, and $F = K_0(f, s)$ for some $s$ (Theorem 9.111.6). The reason is that the henselization of $K_0(f)$ is algebraically maximal, and over an algebraically maximal base every second entry is good (Lemma 9.111.4). The theorem gives a sufficient condition for cell 3. It is not an equivalence with cell 3: a good pair that generates $F$ need not have a first entry of $\vartheta$-type (Remark 9.111.21).

The second half closes this route. The coefficients of $t_1$ and $t_2$ are algebraically independent over $\mathbb{F}_2$. A specialization of these coefficients turns every element of $F$ into a rational function in $u_1, u_2$, while it keeps $\vartheta$ fixed. A rational function has finitely many exponents in each bounded interval, and $\vartheta$ has infinitely many in $(-2, -1)$. So no element of $F$, of $F^h$ or of $\hat F$ is of $\vartheta$-type (Theorem 9.111.12), and $F$ is not a field of Test 2 type, not even up to a valued isomorphism over $K_0$ (Corollary 9.111.20). The same argument covers every series with coefficients in a field over which the coefficients of the family stay independent (Theorem 9.111.15). On the side of the Hahn bases of Section 9.33, the family has one recurring class, so Theorem 9.33.36 does not apply through any generator of $E$ or of $U$ (Proposition 9.111.22).

The root $z_1$ gets a complete answer: $z_1 \in F^h$ if and only if $\mu_0 + \nu_2 \ge 2\mu_1$ (Proposition 9.111.26). Both cases occur. In the sample member $z_1 \notin F^h$ (Example 9.111.28). The section ends with the list of what a proof of $F \in$ (O2) still needs.

The section has nine parts. Part A defines the elements of $\vartheta$-type. Part B proves that an algebraically maximal base makes every second entry good. Part C gives the criterion for a presentation of Test 2 type. Part D excludes the natural candidates. Part E proves that no element of $\vartheta$-type exists. Part F draws the consequences for the Test 2 route. Part G treats the Hahn route. Part H treats the root $z_1$. Part I gives the numbers of the sample member, and Part J lists the conditions for (O2).

### Setting

We keep the family of Definition 9.106.1 and the notation of Sections 9.108 and 9.109. So $p = 2$, $u$ is the Hahn variable, $u_1 = u$, $u_2 = u^{\sqrt2}$, $K_0 = k(u_1, u_2)$, $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$, $H = k((u^{\Gamma_0}))$ and $\mathbb{M} = k((u^G))$ with $G = \mathbb{Q}\Gamma_0$. The field $H$ is henselian and complete, and $\mathbb{M}$ is algebraically closed. Also $t_2 = \sum_ja_ju^{\gamma_j}$, $S_n = \sum_{j < n}a_ju^{\gamma_j}$, $y_n = \sum_{j \ge n}a_j^{1/2^n}u^{\gamma_j/2^n}$, $s_n = a_n^{1/2^n}u^{\gamma_n/2^n}$, $c_n = b_nu^{\mu_n}$, $t_1 = \sum_nc_ny_n$, $R_N = \sum_{n \ge N}c_ny_n$, $\nu_n = \nu(R_n)$, $\delta = \lim\nu_n$, $e_n = \mu_n + \lambda/2^n$, $\Delta = \lambda - \gamma_0$, $\Sigma^* = \operatorname{dist}(t_2, E^{ac})$, $E = K_0(t_1)$, $U = K_0(t_2)$ and $F = K_0(t_1, t_2)$. Since $\gamma_j \in 2^j\Gamma_0$, each $y_n$ lies in $H$, and $y_n^{2^n} = t_2 + S_n$, $y_n = s_n + y_{n+1}^2$. In characteristic 2, $R_1 = t_1 + c_0t_2$. The set $A = \{a_j, b_n : j, n \ge 0\}$ is algebraically independent over $\mathbb{F}_2$, and $k$ is algebraically closed. The henselization $F^h$ and the closure $\hat F$ are taken in $H$. The valuation has rank one, so $\hat F$ is henselian and $F \subseteq F^h \subseteq \hat F \subseteq H$. Every field $L$ with $K_0 \subseteq L \subseteq H$ has the value group $\Gamma_0$ and the residue field $k$, so it is immediate over $K_0$. We write $\varphi(X) = X^2 + X$, which is additive. The letter $w$ denotes a candidate first entry, and "fails" is meant in the sense of Definition 9.109.1.

The Test 2 data of Section 9.20 use their own $\lambda$ and $\gamma_N$. To avoid a clash with the family, we write $\lambda_T = \sqrt2 - 1$ and $\gamma^T_N = -1 - \lambda_T^{N+1}$ for them. So
$$\vartheta = \sum_{n \ge 1}u^{-1-\lambda_T^n}, \qquad c'_N = \sum_{n \le N}u^{-1-\lambda_T^n} \in K_0, \qquad \nu(\vartheta - c'_N) = \gamma^T_N .$$
All coefficients of $\vartheta$ are $1$. The values $\gamma^T_N$ increase strictly to $-1$, and the exponents $-1 - \lambda_T^n$ lie in $(-2, -1)$. A datum of Test 2 type (Definition 9.20.1) is a pair $(\vartheta^\circ, z)$ in $H$ with $\nu(\vartheta^\circ - c'_N) = \gamma^T_N$ for all $N \ge 1$, $\nu(z) > 0$, and $z$ transcendental over $K_0(\vartheta^\circ)$. Its field is $F' = K_0(\varphi(\vartheta^\circ), \vartheta^\circ + z)$. A *presentation of Test 2 type* of $F$ is a datum of Test 2 type whose field is $F$, as a subfield of $H$.

### Part A. Elements of $\vartheta$-type

The first condition of Definition 9.20.1 is a condition on infinitely many values. The next lemma turns it into one inequality.

**Lemma 9.111.1 (the first condition of a Test 2 datum).** Let $\vartheta^\circ \in H$. Then $\nu(\vartheta^\circ - c'_N) = \gamma^T_N$ for all $N \ge 1$ if and only if $\nu(\vartheta^\circ - \vartheta) \ge -1$.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* Let $\nu(\vartheta^\circ - c'_N) = \gamma^T_N$ for all $N$. Then $\nu(\vartheta^\circ - \vartheta) \ge \min(\nu(\vartheta^\circ - c'_N), \nu(\vartheta - c'_N)) = \gamma^T_N$ for all $N$, so $\nu(\vartheta^\circ - \vartheta) \ge \sup_N\gamma^T_N = -1$. Conversely, let $\nu(\vartheta^\circ - \vartheta) \ge -1$. Since $-1 > \gamma^T_N = \nu(\vartheta - c'_N)$, the ultrametric inequality gives $\nu(\vartheta^\circ - c'_N) = \gamma^T_N$. $\square$

**Definition 9.111.2 (elements of $\vartheta$-type).** An element $f \in H$ is of *$\vartheta$-type* if $\nu(f - \vartheta) \ge -1$. Equivalently, below the value $-1$ the series $f$ has exactly the terms $u^{-1-\lambda_T^n}$, $n \ge 1$, each with the coefficient $1$. The terms at exponents $\ge -1$ are free.

Status: a definition of this project from the CP1 research notes, checked by the referee report on them.

This statement is not in Lean.

By Lemma 9.111.1, condition 1 of Definition 9.20.1 says exactly that $\vartheta^\circ$ is of $\vartheta$-type. The least exponent of such an element is $-1 - \lambda_T = -\sqrt2$, so $\nu(f) = -\sqrt2$.

**Lemma 9.111.3 (the base of an element of $\vartheta$-type).** Let $f \in H$ be of $\vartheta$-type, and put $L_f = h(K_0(f)) \subseteq H$.

1. $f$ is transcendental over $K_0$, and $f \mapsto \vartheta$ gives an isomorphism of valued fields $K_0(f) \to K_0(\vartheta)$ over $K_0$.
2. $L_f$ is algebraically maximal.
3. Every $a \in H$ that is algebraic over $K_0(f)$ lies in $L_f$.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* (1) By Lemma 9.111.1, $f$ and $\vartheta$ are limits of the pCs $(c'_N)$ in $K_0$. This pCs has transcendental type (Lemma 9.20.2, part 1). Let $P \in K_0[X]$ be nonzero. Lemma 3.58.3, part 3, gives $P(f) \ne 0$ and $\nu(P(f)) = \beta_0(P)$, where $\beta_0(P)$ depends only on $P$ and on the pCs. The same holds for $\vartheta$. So $f$ is transcendental over $K_0$, and $\nu(P(f)) = \nu(P(\vartheta))$ for all $P$. So $P(f)/Q(f) \mapsto P(\vartheta)/Q(\vartheta)$ is an isomorphism of valued fields over $K_0$.

(2) The isomorphism of part 1 extends to the henselizations, because a henselization is unique up to a unique isomorphism. So $L_f$ is isomorphic as a valued field to $h(K_0(\vartheta)) = h(K_0(w))$, where $w = u_1^2\vartheta$ is the series of Section 9.20. Corollary 9.31.7 says that this field is algebraically maximal for every algebraically closed $k$ of characteristic 2. Algebraic maximality is a property of the valued field, so $L_f$ is algebraically maximal.

(3) Let $a \in H$ be algebraic over $K_0(f)$. Then $L_f(a) \subseteq H$ is a finite extension of $L_f$. Both fields have the value group $\Gamma_0$ and the residue field $k$, so the extension is immediate. Since $L_f$ is algebraically maximal, $a \in L_f$. $\square$

### Part B. Algebraically maximal bases

Part 3 of Lemma 9.111.3 is the key property. The next lemma shows what it buys: over an algebraically maximal base inside $H$, no element of $H$ can have algebraic type. This is Kaplansky's theorem on pseudo Cauchy sequences of algebraic type.

**Lemma 9.111.4 (an algebraically maximal base makes every second entry good).** Let $w \in H$ be transcendental over $K_0$, and assume that $L = h(K_0(w))$ is algebraically maximal. Let $y \in H$ be transcendental over $K_0(w)$. Then $y$ is dense or of transcendental type over $K_0(w)$. So $y$ is good over $K_0(w)$.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which found it correct. It uses [Kap42], Theorem 3.

This statement is not in Lean.

*Proof.* By Lemma 9.24.15 it is enough to work over $L$. The element $y$ is not in $L$, because $L$ is algebraic over $K_0(w)$. Assume that $y$ is not dense over $L$. Then $\Lambda = \nu(y - L)$ is bounded above, and it has no largest element (Lemma 9.20.2, part 6). Choose $c_\rho \in L$ such that the values $\gamma_\rho = \nu(y - c_\rho)$ increase strictly and are cofinal in $\Lambda$. Then $(c_\rho)$ is a pCs with the limit $y$. It has no limit in $L$. Indeed, let $b \in L$ be a limit. Then $\nu(b - c_\rho) = \gamma_\rho$ for large $\rho$, so $\nu(y - b) \ge \gamma_\rho$ for all $\rho$. But $\nu(y - b) \in \Lambda$, and some $\gamma_\rho$ is larger than it. If $(c_\rho)$ had algebraic type, then [Kap42], Theorem 3, would give a proper immediate algebraic extension of $L$. This contradicts the algebraic maximality of $L$. So $(c_\rho)$ has transcendental type, and $y$ has transcendental type over $L$ (Lemma 3.58.4, part 1). $\square$

**Corollary 9.111.5 (three consequences).** Let $w \in F^h$ be transcendental over $K_0$, with $h(K_0(w))$ algebraically maximal.

1. Neither $t_1$ nor $t_2$ has algebraic type over $K_0(w)$. So $w$ does not fail. Equivalently: every $w$ that fails has a henselization $h(K_0(w))$ that is not algebraically maximal.
2. If $w \in F$ and $F = K_0(w, s)$ for some $s \in F$, then $(w, s)$ is a good pair that generates $F$. So $F$ lies in cell 3, and M($F$) holds.
3. If $F^h = h(K_0(w, s))$ for some $s \in F^h$, then $(w, s)$ is a henselian good pair of $F^h$ (Definition 9.24.17, part 1). So $F \notin$ (O2), and M($F$) holds.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which found it correct. It uses Corollary 3.59.11 and Corollary 9.60.7, parts 1 and 3.

This statement is not in Lean.

*Proof.* (1) The elements $t_1, t_2$ lie in $H$. If one of them is transcendental over $K_0(w)$, Lemma 9.111.4 makes it dense or of transcendental type, so not of algebraic type.

(2) Since $\operatorname{trdeg}(F/K_0) = 2$, $s$ is transcendental over $K_0(w)$, and Lemma 9.111.4 makes $s$ good over $K_0(w)$. So $(w, s)$ is a good pair that generates $F$. By Proposition 9.20.6, $F$ is not in cell 4, and by Corollary 9.106.19, part 3, it lies in cell 3. Corollary 3.59.11 with $(y_1, y_2) = (w, s)$ gives M($F$).

(3) As in part 2, $s$ is transcendental over $K_0(w)$ and good over it. The family gives data of T5-R (Corollary 9.106.13, part 1), so Definition 9.24.17, part 1, applies, and $(w, s)$ is a henselian good pair. Since $\tau(F) = 2$ (Corollary 9.106.13, part 2), Corollary 9.60.7, part 1, gives $F \notin$ (O) and M($F$), and part 3 gives $F \notin$ (O2). $\square$

### Part C. The criterion for a presentation of Test 2 type

A datum of Test 2 type uses a small element $z$. The next theorem shows that its role is minor: any second generator can be made small. So a presentation of Test 2 type needs exactly two things, an element of $\vartheta$-type in $F$ and a simple extension.

**Theorem 9.111.6 (presentations of Test 2 type).** The following statements are equivalent.

- (i) $F$ has a presentation of Test 2 type: there is a datum $(\vartheta^\circ, z)$ of Test 2 type over our $k$ with $F = K_0(\varphi(\vartheta^\circ), \vartheta^\circ + z)$.
- (ii) There are $f, \zeta \in F$ with $f$ of $\vartheta$-type, $\nu(\zeta) > 0$ and $F = K_0(f, \zeta)$.
- (iii) There are $f, s \in F$ with $f$ of $\vartheta$-type and $F = K_0(f, s)$.

If these statements hold, then $(f, s)$ is a good pair that generates $F$ for every such $s$. So $F$ lies in cell 3, M($F$) holds, and $F \notin$ (O2). Also, every datum that presents $F$ is in regime (b1).

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which checked it against the exact hypotheses of Corollary 9.31.8 and found it correct. The theorem gives a sufficient condition for cell 3, M($F$) and $F \notin$ (O2). It is not an equivalence with cell 3 (Remark 9.111.21).

This statement is not in Lean.

*Proof.* (i) implies (ii). Put $f = \vartheta^\circ + z$ and $\zeta = \varphi(z)$. By Lemma 9.111.1, $\nu(f - \vartheta) \ge \min(\nu(\vartheta^\circ - \vartheta), \nu(z)) \ge -1$. Also $\nu(\zeta) = \nu(z) > 0$. Since $\varphi$ is additive, $\zeta = \varphi(\vartheta^\circ) + \varphi(f)$. So $K_0(f, \zeta) = K_0(\varphi(\vartheta^\circ), f) = F$.

(ii) implies (i). The polynomial $X^2 + X + \zeta$ has the residue $X^2 + X$, with the simple root $0$. Hensel's lemma in $F^h \subseteq H$ gives a root $z \in F^h$ with $\nu(z) = \nu(\zeta) > 0$. Put $\vartheta^\circ = f + z \in H$. Then $\nu(\vartheta^\circ - \vartheta) \ge -1$, so condition 1 of Definition 9.20.1 holds by Lemma 9.111.1. In characteristic 2, $\varphi(\vartheta^\circ) = \varphi(f) + \zeta$ and $\vartheta^\circ + z = f$. So $K_0(\varphi(\vartheta^\circ), \vartheta^\circ + z) = K_0(f, \zeta) = F$. Finally $F \subseteq K_0(\vartheta^\circ, z)$ and $\operatorname{trdeg}(F/K_0) = 2$. So $z$ is transcendental over $K_0(\vartheta^\circ)$, and condition 2 holds.

(ii) implies (iii): take $s = \zeta$. (iii) implies (ii): the element $s$ is not $0$. Take a monomial $m = u^a \in K_0$ with $a > -\nu(s)$ and $a \in \Gamma_0$, and put $\zeta = ms$. Then $\nu(\zeta) > 0$ and $K_0(f, \zeta) = K_0(f, s) = F$.

The consequences. By Lemma 9.111.3, $f$ is transcendental over $K_0$ and $h(K_0(f))$ is algebraically maximal. Corollary 9.111.5, part 2, gives the good pair $(f, s)$, cell 3 and M($F$). The class (O) lies in cell 4 (Definition 9.10.15, part 1), so $F \notin$ (O) and $F \notin$ (O2). Corollary 9.31.8, parts 1 and 2, gives the same results through the datum. By Corollary 9.31.8, part 1, regime (A) is empty. In regime (b0), $\tau(F) = 1$ (Corollary 9.20.13). But $\tau(F) = 2$ (Corollary 9.106.13, part 2). So the datum is in regime (b1). $\square$

Lemma 9.111.1 depends only on the values $\nu(\cdot - c'_N)$ with $c'_N \in K_0$. So the theorem also holds for presentations up to a valued isomorphism over $K_0$. The same argument works inside the henselization.

**Theorem 9.111.7 (the route through $F^h$).** Let $f, s \in F^h$ with $f$ of $\vartheta$-type and $F \subseteq h(K_0(f, s))$. Then $F^h = h(K_0(f, s))$, $(f, s)$ is a henselian good pair of $F^h$, $F \notin$ (O2), and M($F$) holds. The same conclusion holds if $f \in F^h$ is any element transcendental over $K_0$ with $h(K_0(f))$ algebraically maximal. An example is an element $f$ with $\nu(f - Y) \ge 0$ for a series $Y$ of Theorem 9.33.36, provided the pCs of the truncations of $Y$ has transcendental type.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, with its repair, which we apply: in the second claim $f$ is transcendental over $K_0$.

This statement is not in Lean.

*Proof.* Since $f, s \in F^h$, $h(K_0(f, s)) \subseteq F^h$. Since $F \subseteq h(K_0(f, s))$, also $F^h \subseteq h(K_0(f, s))$. So the two fields are equal. The field $F^h$ is algebraic over $K_0(f, s)$ and has transcendence degree 2 over $K_0$, so $s$ is transcendental over $K_0(f)$. Lemma 9.111.3 and Corollary 9.111.5, part 3, give the rest. The second claim uses only Corollary 9.111.5, part 3. For the example, $f$ and $Y$ are limits of the pCs of the truncations of $Y$, whose values increase to $0$. If this pCs has transcendental type, then Lemma 3.58.3, part 3, gives an isomorphism $K_0(f) \to K_0(Y)$ of valued fields over $K_0$, as in the proof of Lemma 9.111.3, and Theorem 9.33.36 makes $h(K_0(Y))$ algebraically maximal. $\square$

A field $F''$ with $F \subseteq F'' \subseteq F^h$ is therefore useful for this route exactly when it contains such $f$ and $s$. A field outside $H$ is never useful, because $F^h \subseteq H$. The existence question is the same in $F$ and in $F^h$.

**Proposition 9.111.8 (density).** $F$ has an element of $\vartheta$-type if and only if $F^h$ has one. Also $\operatorname{dist}(\vartheta, F) \ge -1$.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* The valuation has rank one, so $F$ is dense in $F^h$. Let $f_1 \in F^h$ be of $\vartheta$-type, and take $f \in F$ with $\nu(f - f_1) > 0$. Then $\nu(f - \vartheta) \ge \min(\nu(f - f_1), \nu(f_1 - \vartheta)) \ge -1$. The converse is clear. The last claim holds because $c'_N \in K_0 \subseteq F$ and $\nu(\vartheta - c'_N) = \gamma^T_N$ increases to $-1$. $\square$

Case 9 of Theorem 9.7.2 does not apply to the family, because Question 3.59.23 fixes $k = \overline{\mathbb{F}}_2$ (Remark 9.109.19). Theorem 9.111.6 is its replacement over our $k$.

### Part D. Which elements cannot serve

Before we prove that no element of $\vartheta$-type exists, we exclude whole classes of elements by a softer argument. It uses only the algebraic maximality of the base, so it applies to every first entry of the route of Theorem 9.111.7. The tool is a $2$-basis count.

**Lemma 9.111.9 (the tower lemma).** Let $w \in H$ be transcendental over $K_0$, and let $L = h(K_0(w))$. For $M \ge 1$ put $A_M = L^{2^M}(u_1, u_2)$. Let $t \in L$ with $t \in A_M$ for every $M \ge 1$. Then $t$ is algebraic over $K_0$.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* The field $K_0(w) = k(u_1, u_2, w)$ is purely transcendental of degree 3 over the perfect field $k$. So $\{u_1, u_2, w\}$ is a $2$-basis of $K_0(w)$. The extension $L/K_0(w)$ is separable algebraic, so this set is also a $2$-basis of $L$. Then $L = L^{2^M}(u_1, u_2, w)$ and $[L : L^{2^M}] = 2^{3M}$. We have $[A_M : L^{2^M}] \le 2^{2M}$, $L = A_M(w)$ and $w^{2^M} \in L^{2^M}$, so $[L : A_M] \le 2^M$. The product of the two degrees is $2^{3M}$, so $[L : A_M] = 2^M$, and $w$ has degree $2^M$ over $A_M$. Now assume that $t$ is transcendental over $K_0$. Since $\operatorname{trdeg}(L/K_0) = 1$, $w$ is algebraic over $K_0(t)$, of some degree $d$. Since $K_0(t) \subseteq A_M$, the degree of $w$ over $A_M$ is at most $d$. So $2^M \le d$ for every $M$, which is false. $\square$

**Proposition 9.111.10 (exclusions).** Let $w \in H$ be transcendental over $K_0$, with $h(K_0(w))$ algebraically maximal. By Lemma 9.111.3, every element of $\vartheta$-type qualifies.

1. $w$ is not algebraic over $U$. So no element of $U^{ac} \cap H$ qualifies. This includes the elements of $U \setminus K_0$, the $y_M$, and all elements of $H$ that are algebraic over some $K_0(y_M)$.
2. $w \notin E$.
3. $w \notin K_0(w')$ for every $w' \in F^h$ that fails.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, with its repairs, which we apply: the hypothesis is that $w$ is transcendental over $K_0$, and part 3 passes failure to subfields through the strict inequality of distances.

This statement is not in Lean.

*Proof.* (1) Put $L = h(K_0(w))$. As in Lemma 9.111.3, part 3, $L$ is relatively algebraically closed in $H$. Assume that $w$ is algebraic over $U$. Since $w$ is transcendental over $K_0$ and $\operatorname{trdeg}(U/K_0) = 1$, $t_2$ is algebraic over $K_0(w)$. Each $y_M$ lies in $H$ and is algebraic over $K_0(w)$, because $y_M^{2^M} = t_2 + S_M$ with $S_M \in K_0$. So $y_M \in L$ for every $M$, and $t_2 = y_M^{2^M} + S_M \in A_M$. Lemma 9.111.9 says that $t_2$ is algebraic over $K_0$. This contradicts Lemma 9.106.2, part 4.

(2) Let $w \in E \setminus K_0$. Then $E$ is algebraic over $K_0(w)$, and $E \subseteq H$, so $E \subseteq L$. So $h(E) = L$, and $h(E)$ is algebraically maximal. Lemma 9.111.4 with $y = t_2$ makes $t_2$ dense or of transcendental type over $h(E)$, so over $E$ (Lemma 9.24.15). This contradicts Corollary 9.106.19, part 2.

(3) Let $w \in K_0(w')$, where $w' \in F^h$ fails through $t \in \{t_1, t_2\}$. Then $w \in F^h$, and $K_0(w')$ is algebraic over $K_0(w)$. The element $t$ is transcendental over $K_0(w')$ and of algebraic type over it, so $d = \operatorname{dist}(t, K_0(w'))$ is finite. By Lemma 9.6.1, part 2, in the algebraically closed field $\mathbb{M}$, there is $a \in K_0(w')^{ac}$ with $\nu(t - a) \ge d$. By Lemma 9.106.3, distances to $K_0(w')^{ac}$ are not attained, so $\operatorname{dist}(t, K_0(w')^{ac}) > \nu(t - a) \ge d$. Lemma 9.109.2 with $L' = K_0(w)$ and $L = K_0(w')$ shows that $t$ has algebraic type over $K_0(w)$. Also $t$ is transcendental over $K_0(w)$. So $w$ fails, against Corollary 9.111.5, part 1. $\square$

The hypothesis "transcendental over $K_0$" is needed in part 1. The series $\sum_{i \ge 0}u^{2^i}$ is a root of $X^2 + X + u$ in $h(K_0) \setminus K_0$, so it is algebraic over $U$, and $h(K_0)$ is algebraically maximal (Exercise 5). For $w \in F \setminus K_0$ the hypothesis holds automatically, because $K_0$ is relatively algebraically closed in the purely transcendental extension $F$.

**Remark 9.111.11 (the natural candidates).** The least term of $t_1$ is $b_0a_0u^{\nu_0}$, and the least term of $R_1$ is $b_1a_1^{1/2}u^{\nu_1}$. An element of $\vartheta$-type has, below $-1$, exactly the terms $u^{-1-\lambda_T^n}$ with the coefficient $1$. Since $b_0a_0 \ne 1$ and $b_1a_1^{1/2} \ne 1$, neither $t_1$ nor $R_1$ is of $\vartheta$-type, in every member. More is true: no element of $E \setminus K_0$ can be the first entry of the route of Theorem 9.111.7, by Proposition 9.111.10, part 2. The first entry $R_1$ fails (Theorem 9.108.13), so by Proposition 9.111.10, part 3, no element of $K_0(R_1) \setminus K_0$ can serve either.

Status: a remark of this project from the CP1 research notes, checked by the referee report on them, with its repair, which we apply: the argument uses the least coefficients, which works in every member, and not the sign of $\nu_0$ and $\nu_1$, which holds only in the sample member.

This statement is not in Lean.

### Part E. No element of $\vartheta$-type

Proposition 9.111.10 leaves the elements of $F$ that are transcendental over $E$ and over $U$ and that lie outside the known classes of failed first entries. We now exclude all of them at once for the Test 2 route. The idea is a specialization. The coefficients $a_j, b_n$ of the family are algebraically independent, so we may send almost all of them to $0$ by a place of $k$. Every element of $F$ then becomes a rational function in $u_1, u_2$. The series $\vartheta$ has the coefficients $1$, so the place does not move it. A rational function cannot agree with $\vartheta$ below $-1$.

Two facts on Hahn series are used. (N) Each coefficient of a product of two Hahn series is a finite sum of products of coefficients. (R) The value group is a subgroup of $\mathbb{R}$, so $F$ is dense in $\hat F$.

**Theorem 9.111.12 (no element of $\vartheta$-type).** For every $f \in \hat F$, $\nu(f - \vartheta) < -1$. So no element of $F$, of $F^h$ or of $\hat F$ is of $\vartheta$-type.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which checked each step of the specialization and found it correct. It uses Chevalley's extension theorem ([EP], Section 3.1).

This statement is not in Lean.

*Proof.* Step 0 (reduction to $F$). Let $f \in \hat F$ with $\nu(f - \vartheta) \ge -1$. By (R) there is $f' \in F$ with $\nu(f - f') \ge -1$. Then $\nu(f' - \vartheta) \ge -1$. So it is enough to treat $f \in F$.

Step 1 (the setup). Let $f \in F$ with $\nu(f - \vartheta) \ge -1$. Write $f = P(t_1, t_2)/Q(t_1, t_2)$ with $P, Q \in k[u_1^{\pm1}, u_2^{\pm1}][X, Y]$ and $q = Q(t_1, t_2) \ne 0$. Let $\beta = \nu(q)$, and let $\ell \ne 0$ be the coefficient of $q$ at $\beta$. Put $r = P(t_1, t_2) + \vartheta q$. In characteristic 2, $r = q(f - \vartheta)$, so $\nu(r) \ge \beta - 1$. Let $C \subseteq k$ be the finite set of the coefficients of $P$ and $Q$. Each coefficient of $t_2$ is some $a_j$, and each coefficient of $t_1$ is some $b_na_j^{1/2^n}$ with $j \ge n$ (Lemma 9.106.2, part 1). By (N), $\ell$ is a polynomial over $\mathbb{F}_2$ in elements of $C$ and in finitely many elements $a_j$, $b_n$ and $a_j^{1/2^n}$.

Step 2 (the field $k_1$). Extend $A$ to a transcendence basis $\mathcal B$ of $k$ over $\mathbb{F}_2$. Choose a finite set $\mathcal B_C \subseteq \mathcal B$ such that $C$ is algebraic over $\mathbb{F}_2(\mathcal B_C)$. Choose an integer $J$ larger than every index $j$ or $n$ of an element $a_j$ or $b_n$ that lies in $\mathcal B_C$ or occurs in the expression of $\ell$ in Step 1. Put $A_J = \{a_j, b_n : j, n \ge J\}$, and let $k_1$ be the algebraic closure of $\mathbb{F}_2(\mathcal B \setminus A_J)$ in $k$. Then $A_J$ is algebraically independent over $k_1$, $k$ is algebraic over $k_1(A_J)$, $C \subseteq k_1$ and $\ell \in k_1^\times$. Also $a_j^{1/2^n} \in k_1$ and $b_n \in k_1$ for $j, n < J$.

Step 3 (the place). For a nonzero $g \in k_1[A_J]$ let $\omega(g)$ be the least total degree of a monomial of $g$. The lowest homogeneous form of a product is the product of the lowest forms, and $k_1[A_J]$ is a domain. So $\omega$ extends to a valuation on $k_1(A_J)$. It is trivial on $k_1$, and $\omega(a) = 1$ for $a \in A_J$. By Chevalley's extension theorem, $\omega$ extends to a valuation of $k$. Let $\mathcal O$ be its ring, $\kappa$ its residue field, and $\pi : \mathcal O \to \kappa$ the residue map. Then $k_1 \subseteq \mathcal O$, and $\pi$ is injective on $k_1$. For $j \ge J$, $\omega(a_j^{1/2^n}) = 2^{-n} > 0$, and for $n \ge J$, $\omega(b_n) = 1$. So each $a_j$, $b_n$ and $a_j^{1/2^n}$ lies in $\mathcal O$, and $\pi(b_na_j^{1/2^n}) = 0$ if $n \ge J$ or $j \ge J$.

Step 4 (the ring map). Let $\mathcal O((u^{\Gamma_0}))$ be the set of the elements of $H$ with all coefficients in $\mathcal O$. By (N), it is a subring of $H$, and the map $\Pi : \mathcal O((u^{\Gamma_0})) \to \kappa((u^{\Gamma_0}))$ that applies $\pi$ to each coefficient is a ring homomorphism. It satisfies $\operatorname{supp}(\Pi g) \subseteq \operatorname{supp}(g)$, so $\nu(\Pi g) \ge \nu(g)$. It fixes each $u^g$, and it fixes $\vartheta$, whose coefficients are $1$. By Step 3, $t_1, t_2 \in \mathcal O((u^{\Gamma_0}))$, and
$$\Pi t_2 = \sum_{j < J}\pi(a_j)u^{\gamma_j}, \qquad \Pi t_1 = \sum_{n < J}\ \sum_{n \le j < J}\pi(b_na_j^{1/2^n})u^{\mu_n + \gamma_j/2^n}.$$
The exponents lie in $\Gamma_0$, because $\gamma_j/2^n \in 2^{j-n}\Gamma_0$. So $\Pi t_1$ and $\Pi t_2$ are Laurent polynomials in $u_1, u_2$ over $\kappa$.

Step 5 (the contradiction). Let $P^\pi$ and $Q^\pi$ be $P$ and $Q$ with $\pi$ applied to the coefficients, which lie in $k_1 \subseteq \mathcal O$. Put $P' = P^\pi(\Pi t_1, \Pi t_2)$ and $q' = Q^\pi(\Pi t_1, \Pi t_2) = \Pi q$. Both are Laurent polynomials in $u_1, u_2$ over $\kappa$. The coefficient of $q'$ at $\beta$ is $\pi(\ell) \ne 0$, and $\operatorname{supp}(q') \subseteq [\beta, \infty)$. So $\nu(q') = \beta$. Also $\Pi r = P' + \vartheta q'$, so $\nu(P' + \vartheta q') \ge \beta - 1$. Put $g = P'/q' \in \kappa(u_1, u_2) \subseteq \kappa((u^{\Gamma_0}))$. Then $\nu(g - \vartheta) \ge -1$, so $g$ and $\vartheta$ have the same coefficients at all exponents below $-1$. Write $q' = \ell'u^\beta(1 + \varepsilon)$ with $\ell' \in \kappa^\times$ and $\varepsilon$ a Laurent polynomial with a finite support $S \subseteq (0, \infty)$. Then $(1 + \varepsilon)^{-1} = \sum_{i \ge 0}\varepsilon^i$ has its support in the additive monoid $\langle S\rangle$ generated by $S$. Let $s_* = \min S$. An element of $\langle S\rangle$ that is at most $X$ is a sum of at most $X/s_*$ elements of $S$. So each bounded interval contains only finitely many elements of $\langle S\rangle$. So $\operatorname{supp}(g) \subseteq \operatorname{supp}(P') - \beta + \langle S\rangle$ meets each bounded interval in finitely many points. But $\vartheta$ has infinitely many exponents $-1 - \lambda_T^n$ in $(-2, -1)$, and $g$ has the same coefficients there. This is a contradiction. $\square$

**Corollary 9.111.13 (the distance of $\vartheta$ to $F$).** $\operatorname{dist}(\vartheta, F) = \operatorname{dist}(\vartheta, F^h) = \operatorname{dist}(\vartheta, \hat F) = -1$, and no element of $\hat F$ attains this value.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* The partial sums $c'_N$ lie in $K_0 \subseteq F$, and $\nu(\vartheta - c'_N) = \gamma^T_N$ increases to $-1$. So each distance is at least $-1$. Since $F \subseteq F^h \subseteq \hat F$, Theorem 9.111.12 gives the strict upper bound for each element. $\square$

**Remark 9.111.14 (what the proof uses).** The proof of Theorem 9.111.12 uses two properties of $\vartheta$: its coefficients lie in $\mathbb{F}_2$, and its support has infinitely many points in a bounded interval below $-1$. It uses one property of $F$: the coefficients of $t_1$ and $t_2$ are generic, in the sense of Step 1. It does not use the cell of $F$ or any result on (O).

Status: a remark of this project from the CP1 research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

The remark suggests the general form. Replace $\mathbb{F}_2$ by a field of constants over which the family stays generic, and replace $-1$ by an accumulation point of the support.

**Theorem 9.111.15 (series with constant coefficients).** Let $k_Y \subseteq k$ be a subfield such that $A$ is algebraically independent over $k_Y$. Let $Y \in H$ have all its coefficients in $k_Y$, and assume that $\operatorname{supp}(Y)$ has an accumulation point. Let $\rho_Y$ be the least one. Then $\nu(f - Y) < \rho_Y$ for every $f \in \hat F$.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* A well-ordered subset of $\mathbb{R}$ has no strictly decreasing sequence. So $\rho_Y$ is the limit of a strictly increasing sequence in $\operatorname{supp}(Y)$, and $\operatorname{supp}(Y)$ has infinitely many points in $(\rho_Y - 1, \rho_Y)$. Take a transcendence basis $\mathcal T_Y$ of $k_Y$ over $\mathbb{F}_2$. Then $\mathcal T_Y \cup A$ is algebraically independent over $\mathbb{F}_2$. Extend it to a transcendence basis $\mathcal B$ of $k$, and follow the proof of Theorem 9.111.12 with $Y$ in place of $\vartheta$ and $\rho_Y$ in place of $-1$. Since $\mathcal T_Y \subseteq \mathcal B \setminus A_J$, we get $k_Y \subseteq k_1$. So $Y \in \mathcal O((u^{\Gamma_0}))$, and $\pi$ is injective on its coefficients, so $\operatorname{supp}(\Pi Y) = \operatorname{supp}(Y)$. Step 5 gives $g \in \kappa(u_1, u_2)$ with $\nu(g - \Pi Y) \ge \rho_Y$. Then $g$ has infinitely many support points in $(\rho_Y - 1, \rho_Y)$, which Step 5 excludes. $\square$

**Corollary 9.111.16 (no accumulation with constant coefficients).** Let $f \in \hat F$ have all its coefficients in a field $k_Y$ as in Theorem 9.111.15. Then each bounded interval contains only finitely many points of $\operatorname{supp}(f)$. This holds for $k_Y = \overline{\mathbb{F}}_2$.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* If $\operatorname{supp}(f)$ had an accumulation point, Theorem 9.111.15 with $Y = f$ would give $\infty = \nu(f - f) < \rho_f$. Since $A$ is algebraically independent over $\mathbb{F}_2$ and $\overline{\mathbb{F}}_2$ is algebraic over $\mathbb{F}_2$, $A$ is algebraically independent over $\overline{\mathbb{F}}_2$. $\square$

**Corollary 9.111.17 (canonical series of elements of $F^h$).** Let $s \in F^h$ be transcendental over $K_0$, with $\lambda_s = \operatorname{dist}(s, K_0) < \infty$, and let $k_Y$ be as in Theorem 9.111.15. Then infinitely many coefficients of the canonical series $y(s)$ of Theorem 9.37.2 lie outside $k_Y$. In particular, infinitely many of them are transcendental over $\mathbb{F}_2$.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which found it correct. It uses Theorem 9.37.2, parts 1 and 2.

This statement is not in Lean.

*Proof.* By Theorem 9.37.2, part 2, applied to the inclusion of $F^h$ into $\mathbb{M}$, the series $y(s)$ is the part of $s$ below $\lambda_s$. Its exponents increase strictly to $\lambda_s$. Assume that only finitely many coefficients of $y(s)$ lie outside $k_Y$, and let $y'$ be the sum of these finitely many terms. Then $y' \in K_0$, so $s' = s - y' \in F^h \subseteq \hat F$. The series $Y' = y(s) - y'$ has all its coefficients in $k_Y$, its support is infinite, and $\rho_{Y'} = \lambda_s$. Also $s' - Y' = s - y(s)$ has its support in $[\lambda_s, \infty)$, so $\nu(s' - Y') \ge \rho_{Y'}$. This contradicts Theorem 9.111.15. $\square$

**Remark 9.111.18 (the limit of these results).** Corollary 9.111.17 covers the series $Y = \sum_nc_nu^{-\delta_n}$ of Theorem 9.33.36 with all $c_n$ in a field $k_Y$ as in Theorem 9.111.15, for example $c_n \in \overline{\mathbb{F}}_2$. For such $Y$ the accumulation point is $0$, so no $f \in F^h$ has $\nu(f - Y) \ge 0$, and the example of Theorem 9.111.7 has no instance. The case of arbitrary $c_n \in k^\times$, which may involve the $a_j$ and $b_n$, is not covered. It stays open.

Status: a remark of this project from the CP1 research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

### Part F. The Test 2 route is closed

Theorem 9.111.12 is a statement about the subfield $F$ of $H$. A presentation of Test 2 type might exist up to an isomorphism. The next two statements exclude this as well.

**Lemma 9.111.19 (the series of a Test 2 field).** Let $(\vartheta^\circ, z)$ be a datum of Test 2 type with the field $F' = K_0(\varphi(\vartheta^\circ), \vartheta^\circ + z)$. Then $\vartheta^\circ \in h(F')$, $\vartheta^\circ$ is transcendental over $K_0$, and $\operatorname{dist}(\vartheta^\circ, K_0) = -1$ is not attained.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* Lemma 9.20.2, part 5, gives $\vartheta^\circ \in h(F')$. Lemma 9.20.2, part 2, with $k_+ = k$, gives the other claims. $\square$

**Corollary 9.111.20 (no presentation of Test 2 type).** Let $(\vartheta^\circ, z)$ be a datum of Test 2 type with the field $F'$. Then there is no isomorphism of valued fields $F' \to F$ over $K_0$. In particular, $F$ has no presentation of Test 2 type. Theorem 9.111.6, and the case of Theorem 9.111.7 with $f$ of $\vartheta$-type, have no instance for $F$. The general case of Theorem 9.111.7, an $f \in F^h$ transcendental over $K_0$ with $h(K_0(f))$ algebraically maximal, stays open.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, with its repair, which we apply: the conclusion is restricted to Theorem 9.111.6 and to the $\vartheta$-type case of Theorem 9.111.7. We give the shorter proof of the referee report.

This statement is not in Lean.

*Proof.* Let $\sigma : F' \to F$ be an isomorphism of valued fields over $K_0$. It extends to an isomorphism $\sigma^h : h(F') \to F^h$ of valued fields over $K_0$. Put $s = \sigma^h(\vartheta^\circ) \in F^h$. Since $\sigma^h$ fixes $c'_N \in K_0$ and keeps values, $\nu(s - c'_N) = \nu(\vartheta^\circ - c'_N) = \gamma^T_N$ for all $N$. By Lemma 9.111.1, $s$ is of $\vartheta$-type. This contradicts Theorem 9.111.12. For a presentation take $F' = F$ and $\sigma$ the identity. The claims on Theorems 9.111.6 and 9.111.7 follow, because their hypotheses ask for an element of $\vartheta$-type in $F$ or in $F^h$. $\square$

So Corollary 9.31.8, part 2, gives nothing for $F$. It is a statement about the fields of Test 2 type, and $F$ is not one, even up to a valued isomorphism over $K_0$.

**Remark 9.111.21 (what Corollary 9.111.20 does not decide).** Theorem 9.111.6 states an equivalence between a presentation of Test 2 type and the existence of $f, s \in F$ with $f$ of $\vartheta$-type and $F = K_0(f, s)$. In that case $F$ lies in cell 3. The theorem does not say that cell 3 implies an element of $\vartheta$-type. A good pair that generates $F$ need not have a first entry of $\vartheta$-type. So Corollary 9.111.20 closes one route to cell 3. It does not put $F$ in cell 4, and it does not put $F$ in (O2).

Status: a remark of this project from the CP1 research notes, checked by the referee report on them, which confirmed this reading of Theorem 9.111.6.

This statement is not in Lean.

### Part G. The Hahn route

Section 9.37 reduces (O2) to fields of Hahn type, and Section 9.33 proves algebraic maximality for the bases of Theorem 9.33.36. So we test whether the family has such a base on either side. It does not: the base has one recurring class.

**Proposition 9.111.22 (the Hahn route for the family).**

1. The canonical series of $t_1$ is $y(t_1) = c_0t_2$. So $t_1 \mapsto c_0t_2$ gives an isomorphism $E \to U$ of valued fields over $K_0$.
2. $y_1 \notin h(U)$, and $h(U)(y_1)/h(U)$ is a proper immediate purely inseparable extension. So $h(U)$ and $h(E)$ are not algebraically maximal.
3. Let $\lambda \in \Gamma_0$. Put $Y = u^{-\lambda}t_2$, let $m$ be a monomial of $K_0$ with $\nu(mt_1) > 0$, and put $z = mt_1$. Then $(Y, z)$ is a datum of Hahn type (Definition 9.33.45), and $F \in$ (O2) if and only if $F^\flat = K_0(\varphi(Y), Y + z)$ lies in (O2). The sequence $\delta_j = \lambda - \gamma_j$ has exactly one recurring class, the class of $\lambda$ in $\Gamma_0/2\Gamma_0$. So (H2) fails, and (H0) also fails when $\lambda \in 2\Gamma_0$. More generally, no generator of $U$ or of $E$ over $K_0$ is a series of Theorem 9.33.36 with (H0), (H2) and (SEP). So Theorem 9.33.36, Corollary 9.33.41, part 1, and Corollary 9.33.54 do not apply through any generator of $E$ or of $U$.
4. Let $\lambda \notin \Gamma_0$. Then $\lambda_1 = e_0 \notin \Gamma_0$, and the base of Theorem 9.37.7, part 1, has irrational breadth in the sense of Remark 9.37.8.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, with its repairs, which we apply: part 2 uses the degree $[K_0(y_1) : U] = 2$ from the $2$-basis argument, part 3 adds the failure of (H0) for $\lambda \in 2\Gamma_0$ and the intrinsic argument for all generators, and the scope of part 3 is the generators of $E$ and of $U$. Other generators of $F^h$ stay open. It uses Theorems 9.37.2, 9.37.5 and 9.37.7, Proposition 9.33.30, Proposition 9.37.3, Corollary 9.106.7 and Corollary 9.106.13.

This statement is not in Lean.

*Proof.* (1) By Proposition 9.106.4, part 2, $t_1$ is transcendental over $K_0$ and $\lambda_1 = \operatorname{dist}(t_1, K_0) = e_0 = \mu_0 + \lambda$. The block $c_0y_0 = c_0t_2$ has the exponents $\mu_0 + \gamma_j < e_0$. For $n \ge 1$ the block $c_ny_n$ has exponents at least $\nu_n \ge \nu_1$, and $\nu_1 > e_0$ by Lemma 9.106.2, part 1 (directly: $\nu_1 - \nu_0 > \Delta$ by Definition 9.106.1, part 2). So the part of $t_1$ below $e_0$ is $c_0t_2$. Theorem 9.37.2, part 2, for the inclusion of $F^h$ into $\mathbb{M}$, gives $y(t_1) = c_0t_2$, and the map $t_1 \mapsto y(t_1)$ extends to a valued isomorphism $E = K_0(t_1) \to K_0(c_0t_2) = U$ over $K_0$.

(2) We have $y_1^2 = t_2 + s_0 \in U$ and $y_1 \in H$. Assume $y_1 \in U$. Then $t_2 = y_1^2 + s_0 \in U^2(u_1, u_2)$. But $U = k(u_1, u_2, t_2)$ is purely transcendental over the perfect field $k$, so $\{u_1, u_2, t_2\}$ is a $2$-basis of $U$, and $t_2 \notin U^2(u_1, u_2)$. So $[U(y_1) : U] = 2$, and $y_1$ is purely inseparable over $U$. The extension $h(U)/U$ is separable, so $y_1 \notin h(U)$. The field $h(U)(y_1) \subseteq H$ has the value group $\Gamma_0$ and the residue field $k$. So it is a proper immediate algebraic extension of $h(U)$, and $h(U)$ is not algebraically maximal. The isomorphism of part 1 extends to $h(E) \cong h(U)$, so $h(E)$ is not algebraically maximal either.

(3) The exponents of $Y$ are $\gamma_j - \lambda = -\delta_j$, with $\delta_j \in \Gamma_0$ decreasing strictly to $0$, and the coefficients $a_j$ are not $0$. So $Y$ is a series as in the Setting of Section 9.33. Also $z \in H$ and $\nu(z) > 0$, and $z$ is transcendental over $K_0(Y) = U$ by Lemma 9.106.2, part 3. So $(Y, z)$ is a datum of Hahn type, and $F = K_0(Y, z)$. By Proposition 9.106.4, part 1, and Corollary 9.106.7, the data $(x, t_2, t_1)$ are data of Target T5, and so are $(x, Y, z)$, which differ from them by monomial factors. Also $\operatorname{dist}(Y, K_0) = \lambda - \lambda = 0$ by Lemma 9.106.2, part 4, and $\tau(F) = 2$ by Corollary 9.106.13. Theorem 9.37.5, part 3, gives the equivalence. For $j \ge 1$, $\gamma_j \in 2\Gamma_0$, so $\delta_j \equiv \lambda$ modulo $2\Gamma_0$. So the set of recurring classes is $R = \{[\lambda]\}$, and (H2) fails. If $\lambda \in 2\Gamma_0$, then $[\lambda] = 0 \in R$, and (H0) fails. By Proposition 9.33.30, $h(U)$ is not algebraically maximal, in agreement with part 2. Now let $Y'$ be any generator of $U$ over $K_0$. If $Y'$ were a series of Theorem 9.33.36 with (H0), (H2) and (SEP), that theorem would make $h(K_0(Y')) = h(U)$ algebraically maximal, against part 2. The same holds for $E$. Theorem 9.33.36, Corollary 9.33.41, part 1, and Corollary 9.33.54 all assume these hypotheses.

(4) Since $\mu_0 \in \Gamma_0$, $e_0 = \mu_0 + \lambda \in \Gamma_0$ if and only if $\lambda \in \Gamma_0$. By Proposition 9.37.3, every generator of $E$ over $K_0$ has a distance to $K_0$ in $\lambda_1 + \Gamma_0$, so outside $\Gamma_0$. By Theorem 9.37.7, part 1, the value $\operatorname{dist}(Y, K_0) = 0$ is then impossible for $Y$ the image of a generator of $E$, and the base has irrational breadth. The same holds on the side of $U$, where $\operatorname{dist}(t_2, K_0) = \lambda$. $\square$

In the sample member $\lambda = 1$, so the class is $[1]$. After the normalization of Section 9.33 that removes the term $j = 0$, the element $Z = W_{[1]}$ of Proposition 9.33.30 satisfies $Z^2 = uY = t_2 + a_0 = y_1^2$, so $Z = y_1$. This is the defect of part 2.

The family does have a member of regime (A) over this base.

**Proposition 9.111.23 (the family in regime (A)).** Let $\lambda \in \Gamma_0$, $Y = u^{-\lambda}t_2$ and $z = mt_1$ as in Proposition 9.111.22, part 3, so that $B_Y = K_0(Y) = U$. Then $z$ is a member of regime (A) for $B_Y$ (Definition 9.33.39), with $\operatorname{dist}(z, U) = \nu(m) + e_1$.

Status: a result of this project from the referee report on the CP1 research notes, which proves it from cited statements in place of a heuristic remark of the notes. It says that regime (A) over the one-class base $U$ is not empty. It does not decide whether a member of regime (A) over such a base lies in (O2).

This statement is not in Lean.

*Proof.* $Y$ is transcendental over $K_0$, and $\nu(z) > 0$ by the choice of $m$. The element $z$ is transcendental over $U$ (Lemma 9.106.2, part 3). By Corollary 9.106.7, $t_1$ has algebraic type over $U$, with $\operatorname{dist}(t_1, U) = e_1 < \infty$. The map $X \mapsto mX$ is an invertible affine map over $U$. It sends a pCs in $U$ with the limit $t_1$ to a pCs with the limit $z$ and shifts all values by $\nu(m)$, and it keeps the type, in both directions (Lemma 9.4.7). So $z$ has algebraic type over $U$, $\operatorname{dist}(z, U) = \nu(m) + e_1 < \infty$, and $z$ is not dense over $U$. These are the conditions of Definition 9.33.39. $\square$

The open question of Remark 9.37.8 goes the other way: does a member of regime (A) over a base with one recurring class give a field in (O2)? Proposition 9.111.23 does not answer it. Exercise 6 tests the exchange of Theorem 9.37.12 on the family.

### Part H. The root $z_1$

Proposition 9.108.6 showed $z_1 \notin F$, and Proposition 9.109.18 reduced the question $z_1 \in F^h$ to an Artin-Schreier approximation of $\theta = c_0T/c_1^2$ in $F$, where $T = t_1 + c_0s_0$ and $\chi^2 + \chi = \theta$. Its first step gave the value $2\mu_0 - 4\mu_1 + 2\nu_2$, which is negative in the sample member. We now decide the question for every member. The tool is the odd part test of Section 9.23 at one exponent.

**Lemma 9.111.24 (the odd part test).** For $c \in H$ and $g \in \Gamma_0$ with $g < 0$ and $g \notin 2\Gamma_0$, put
$$S_g(c) = \sum_{i \ge 0}(\operatorname{coef}_{2^ig}c)^{1/2^i},$$
where $\operatorname{coef}_ec$ is the coefficient of $c$ at $e$. The sum is finite, $S_g$ is additive, and $S_g(\varphi(h)) = 0$ for every $h \in H$.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which found it correct. It is the easy direction of the criterion of Lemma 9.23.17, part 1, and we prove it directly in our setting.

This statement is not in Lean.

*Proof.* The exponents $2^ig$ decrease to $-\infty$, and the support of $c$ is well ordered, so only finitely many of the coefficients are nonzero. $S_g$ is additive, because Frobenius is additive. Let $h \in H$, and write $h_e$ for its coefficient at $e$, with $h_e = 0$ if $e \notin \Gamma_0$. For $e < 0$ the coefficient of $\varphi(h) = h^2 + h$ at $e$ is $h_{e/2}^2 + h_e$, because the exponents of $h$ that are $\ge 0$ give only exponents $\ge 0$ in $\varphi(h)$. Put $x_i = h_{2^ig}^{1/2^i}$ for $i \ge 0$, and $x_{-1} = 0$. Since $g/2 \notin \Gamma_0$, $h_{g/2} = 0$. So the term $i$ of $S_g(\varphi(h))$ is $(h_{2^{i-1}g}^2 + h_{2^ig})^{1/2^i} = x_{i-1} + x_i$. The sum of the terms $i \le I$ telescopes to $x_{-1} + x_I = x_I$. For large $I$, $x_I = 0$, because the support of $h$ is bounded below. So $S_g(\varphi(h)) = 0$. $\square$

**Theorem 9.111.25 (the root $z_1$ when $\nu(\theta_2) < 0$).** Put $v_1 = (c_0/c_1)y_1 \in H$ and $\theta_2 = (c_0/c_1^2)R_2 \in H$. Then $\theta = \varphi(v_1) + \theta_2$, and
$$\nu(\theta_2) = \mu_0 - 2\mu_1 + \nu_2 = (\gamma_1 - \gamma_0) - (\nu_1 - \nu_0) + (\nu_2 - \nu_1) \in (-3\Delta/2, \Delta).$$
Assume $\nu(\theta_2) < 0$, and write $\nu(\theta_2) = 2^ig'$ with $i \ge 0$ and $g' \in \Gamma_0 \setminus 2\Gamma_0$. Then:

1. $S_{g'}(\theta_2) \ne 0$.
2. $\nu(\theta - \varphi(g)) \le g'$ for every $g \in H$.
3. Neither root of $X^2 + X + \theta$ lies in $H$. So $z_1 \notin H$, $z_1 \notin F^h$ and $z_1 \notin \hat F$.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* The identity. By Proposition 9.109.18, part 1, $T = c_0y_1^2 + R_1 = c_0y_1^2 + c_1y_1 + R_2$. So
$$\theta = \frac{c_0T}{c_1^2} = \frac{c_0^2}{c_1^2}y_1^2 + \frac{c_0}{c_1}y_1 + \frac{c_0}{c_1^2}R_2 = \varphi(v_1) + \theta_2 .$$
By Lemma 9.106.2, part 1, $\nu(R_2) = \nu_2$, so $\nu(\theta_2) = \mu_0 - 2\mu_1 + \nu_2$. With $\mu_n = \nu_n - \gamma_n/2^n$ this is the second form. In it, $\gamma_1 - \gamma_0 \in (0, \Delta)$, $\nu_1 - \nu_0 \in (\Delta, 2\Delta)$ and $\nu_2 - \nu_1 \in (\Delta/2, \Delta)$ by Definition 9.106.1, which gives the interval.

(1) By Lemma 9.106.2, part 1, the coefficient of $R_2$ at the exponent $\mu_n + \gamma_j/2^n$ is $b_na_j^{1/2^n}$, for a unique pair $(n, j)$ with $j \ge n \ge 2$. So the coefficient of $\theta_2$ at $\epsilon_{n,j} = \mu_0 - 2\mu_1 + \mu_n + \gamma_j/2^n$ is $m_{n,j} = b_0b_nb_1^{-2}a_j^{1/2^n}$, and $\theta_2$ has no other terms. The exponents $2^{i'}g'$ with $i' > i$ lie below $\nu(\theta_2)$, so they carry no term. So
$$S_{g'}(\theta_2) = \sum_{i' = 0}^{i}\ \sum_{\epsilon_{n,j} = 2^{i'}g'}m_{n,j}^{1/2^{i'}}, \qquad m_{n,j}^{1/2^{i'}} = b_0^{2^{-i'}}b_n^{2^{-i'}}b_1^{-2^{1-i'}}a_j^{2^{-n-i'}} .$$
Distinct triples $(i', n, j)$ with $n \ge 2$ give distinct monomials: the exponent of $b_0$ gives $i'$, the index of the second $b$ gives $n$, and the index of $a$ gives $j$. The set of triples is not empty: it contains the triple with $i' = i$ at the least exponent $\nu(\theta_2)$. Distinct monomials with dyadic exponents in algebraically independent elements are linearly independent over $\mathbb{F}_2$. To see this, apply the injective ring map $x \mapsto x^{2^N}$ for a large $N$. It gives distinct monomials with integer exponents, which are linearly independent. So $S_{g'}(\theta_2) \ne 0$.

(2) Let $g \in H$. By Lemma 9.111.24, $S_{g'}(\theta - \varphi(g)) = S_{g'}(\varphi(v_1)) + S_{g'}(\theta_2) + S_{g'}(\varphi(g)) = S_{g'}(\theta_2) \ne 0$. So $\theta - \varphi(g)$ has a nonzero coefficient at some exponent $2^{i'}g'$ with $i' \ge 0$. Since $g' < 0$, $2^{i'}g' \le g'$. So $\nu(\theta - \varphi(g)) \le g'$.

(3) If $\chi' \in H$ with $\varphi(\chi') = \theta$, then part 2 with $g = \chi'$ gives $\infty \le g'$, which is false. The roots of $X^2 + X + \theta$ in $\mathbb{M}$ are $\chi$ and $\chi + 1$, so neither lies in $H$. By the definitions in Proposition 9.109.18, $z_1 = (c_1^2\chi + c_0t_1)/c_0^2$ is an affine function of $\chi$ over $F \subseteq H$, so $z_1 \notin H$. Since $F^h \subseteq H$ and $\hat F \subseteq H$, the other claims follow. $\square$

The case $\nu(\theta_2) \ge 0$ goes the other way.

**Proposition 9.111.26 (the root $z_1$ and the henselization).** For every member of the family,
$$z_1 \in F^h \iff \nu(\theta_2) \ge 0 \iff \mu_0 + \nu_2 \ge 2\mu_1 .$$

Status: a result of this project from the referee report on the CP1 research notes. The report proves it in place of a statement of the notes whose hypothesis never holds, and we apply this repair. When $\nu(\theta_2) \ge 0$, whether case 8 of Theorem 9.7.2 applies with $z_1$ is open.

This statement is not in Lean.

*Proof.* Put $g = c_0R_1/c_1^2 \in F$, the element of Proposition 9.109.18, part 3. Since $R_1 = c_1y_1 + R_2$, $g = v_1 + \theta_2$. Since $\varphi$ is additive,
$$\theta - \varphi(g) = \varphi(v_1) + \theta_2 - \varphi(v_1) - \theta_2^2 - \theta_2 = \theta_2^2 .$$
If $\nu(\theta_2) > 0$, then $\nu(\theta - \varphi(g)) > 0$, and Proposition 9.109.18, part 2, gives $z_1 \in F^h$. If $\nu(\theta_2) = 0$, let $\rho \in k$ be the residue of $\theta_2^2$, and choose $\kappa \in k$ with $\kappa^2 + \kappa = \rho$, which exists because $k$ is algebraically closed. Then $g + \kappa \in F$, and $\theta - \varphi(g + \kappa) = \theta_2^2 + \kappa^2 + \kappa$ has a positive value. Again $z_1 \in F^h$. The converse is Theorem 9.111.25, part 3. The last equivalence is the formula for $\nu(\theta_2)$. $\square$

The identity $\theta - \varphi(g) = \theta_2^2$ explains the value $2\mu_0 - 4\mu_1 + 2\nu_2 = 2\nu(\theta_2)$ of Proposition 9.109.18, part 3. Both cases occur.

**Example 9.111.27 (members with $z_1 \in F^h$).** Take $\gamma_0 = \nu_0 = 0$, $\lambda = 1$, the exponents $\gamma_j$ of the sample member (so $\gamma_1 = 12 - 8\sqrt2$), and $\nu_1 = 3\sqrt2 - 3 \in (1, 2)$.

1. With $\nu_2 - \nu_1 = 7\sqrt2 - 9 \in (1/2, 1)$, $\nu(\theta_2) = 6 - 4\sqrt2 > 0$.
2. With $\nu_2 - \nu_1 = 11\sqrt2 - 15 \in (1/2, 1)$, $\nu(\theta_2) = 0$.

The later values $\nu_n$ can be chosen freely under Definition 9.106.1. In these members $z_1 \in F^h$.

Status: a result of this project from the referee report on the CP1 research notes, which checked the values exactly.

This statement is not in Lean.

*Proof.* The data satisfy Definition 9.106.1: $\nu_1 - \nu_0 = 3\sqrt2 - 3 \approx 1.243$ lies in $(\Delta, 2\Delta) = (1, 2)$, and $7\sqrt2 - 9 \approx 0.899$ and $11\sqrt2 - 15 \approx 0.556$ lie in $(1/2, 1)$. By Theorem 9.111.25, $\nu(\theta_2) = \gamma_1 - \nu_1 + (\nu_2 - \nu_1)$. In case 1 this is $12 - 8\sqrt2 - 3\sqrt2 + 3 + 7\sqrt2 - 9 = 6 - 4\sqrt2 \approx 0.343$. In case 2 it is $12 - 8\sqrt2 - 3\sqrt2 + 3 + 11\sqrt2 - 15 = 0$. Proposition 9.111.26 gives $z_1 \in F^h$. $\square$

### Part I. The sample member

We now compute everything for the sample member of Example 9.106.24. All values are exact in $\mathbb{Q}(\sqrt2)$, and the decimals are evaluations of these values.

**Example 9.111.28 (the sample member).** Take the sample member: $\lambda = 1$, $\gamma_0 = 0$, $\Delta = 1$, $\nu_0 = 0$, $\gamma_1 = 12 - 8\sqrt2$, $\gamma_2 = 80 - 56\sqrt2$, $\nu_1 = \sqrt2$, $\nu_2 = 2$, $\nu_3 = 1 + \sqrt2$, $\nu_4 = 4 - \sqrt2$, $\mu_0 = 0$, $\mu_1 = 5\sqrt2 - 6$, $\mu_2 = 14\sqrt2 - 18$ and $\mu_3 = 32 - 21\sqrt2$ (Example 9.108.25, part 1).

1. $\nu(\theta_2) = 14 - 10\sqrt2 = -2\lambda_T^3 \approx -0.142136 < 0$. So $i = 1$ and $g' = 7 - 5\sqrt2 \approx -0.071068$, with $g' \notin 2\Gamma_0$.
2. The terms of $\theta_2$ with $n = 2$ have the exponents $4\sqrt2 - 6 + \gamma_j/4$, $j \ge 2$, which lie in $[14 - 10\sqrt2, 4\sqrt2 - 23/4) \approx [-0.142136, -0.093146)$. The terms with $n \ge 3$ have exponents at least $-2\mu_1 + \nu_3 = 13 - 9\sqrt2 \approx 0.272078 > 0$.
3. $S_{g'}(\theta_2) = (b_0b_2b_1^{-2}a_2^{1/4})^{1/2} \ne 0$. So $z_1 \notin F^h$, and no $g \in H$ has $\nu(\theta - \varphi(g)) > g' \approx -0.071068$.
4. $\nu(\theta) = 24 - 18\sqrt2 \approx -1.455844 = 2\nu(v_1)$, and $\nu(\theta - \varphi(c_0R_1/c_1^2)) = 2\nu(\theta_2) = 28 - 20\sqrt2 \approx -0.284271$, as in Proposition 9.109.18, part 4.
5. $2\mu_1 - 2\mu_0 + \nu(\theta_2) = 2$, which equals $M_1 = \nu(t_2 - z_1)$ of Example 9.108.25, part 5.
6. $\nu_1 = \sqrt2 > e_0 = 1$, so $y(t_1) = c_0t_2$. Also $e_1 = 5\sqrt2 - 11/2 \approx 1.571068 < \nu_2$ and $e_2 = 14\sqrt2 - 71/4 \approx 2.048990 < \nu_3$.
7. $\delta_0 = 1$, $\delta_1 = 8\sqrt2 - 11$ and $\delta_2 = 56\sqrt2 - 79$ all lie in the class $[1]$ of $\Gamma_0/2\Gamma_0$. So the one recurring class is $[1]$, as Proposition 9.111.22, part 3, says.

Status: a result of this project from the CP1 research notes, checked by the referee reports on them, which recomputed every value exactly in $\mathbb{Q}(\sqrt2)$. Part 5 is a consistency check only, and no proof uses it.

This statement is not in Lean.

*Proof.* (1) $\nu(\theta_2) = 0 - 2(5\sqrt2 - 6) + 2 = 14 - 10\sqrt2$. Also $\lambda_T^3 = (\sqrt2 - 1)^3 = 5\sqrt2 - 7$, so $-2\lambda_T^3 = 14 - 10\sqrt2$. This is $2(7 - 5\sqrt2)$, and $7 - 5\sqrt2 \notin 2\Gamma_0$ since $7$ is odd.

(2) For $n = 2$, $-2\mu_1 + \mu_2 = 12 - 10\sqrt2 + 14\sqrt2 - 18 = 4\sqrt2 - 6$. The values $\gamma_j/4$ for $j \ge 2$ start at $\gamma_2/4 = 20 - 14\sqrt2$ and stay below $\lambda/4 = 1/4$. So the exponents start at $4\sqrt2 - 6 + 20 - 14\sqrt2 = 14 - 10\sqrt2$ and stay below $4\sqrt2 - 6 + 1/4 = 4\sqrt2 - 23/4$. For $n \ge 3$ the exponents are $-2\mu_1 + \nu(c_ny_n) \ge -2\mu_1 + \nu_3 = 12 - 10\sqrt2 + 1 + \sqrt2 = 13 - 9\sqrt2$.

(3) We compute $S_{g'}(\theta_2) = \operatorname{coef}_{g'}\theta_2 + (\operatorname{coef}_{2g'}\theta_2)^{1/2}$. The exponent $g'$ is negative, so it can only come from $n = 2$. That needs $\gamma_j/4 = g' - (4\sqrt2 - 6) = 13 - 9\sqrt2 \approx 0.272$, which is more than $1/4 > \gamma_j/4$. So $\operatorname{coef}_{g'}\theta_2 = 0$. The exponent $2g' = \nu(\theta_2)$ is the least one, with $n = j = 2$ and the coefficient $m_{2,2} = b_0b_2b_1^{-2}a_2^{1/4}$. Theorem 9.111.25 gives the rest.

(4) $\nu(T) = \gamma_1$ by Proposition 9.109.18, part 4, so $\nu(\theta) = \mu_0 + \gamma_1 - 2\mu_1 = 12 - 8\sqrt2 - 10\sqrt2 + 12 = 24 - 18\sqrt2$. Also $\nu(v_1) = \mu_0 - \mu_1 + \gamma_1/2 = 6 - 5\sqrt2 + 6 - 4\sqrt2 = 12 - 9\sqrt2$. The second value is the identity in the proof of Proposition 9.111.26.

(5) $2(5\sqrt2 - 6) + 14 - 10\sqrt2 = 2$.

(6) $e_n = \mu_n + 1/2^n$ gives $e_0 = 1$, $e_1 = 5\sqrt2 - 11/2$ and $e_2 = 14\sqrt2 - 71/4$. Proposition 9.111.22, part 1, gives $y(t_1)$.

(7) $\delta_j = 1 - \gamma_j$. The element $a + b\sqrt2$ lies in the class $[1]$ when $a$ is odd and $b$ is even. $\square$

### Part J. What a proof of $F \in$ (O2) needs

We collect the necessary conditions for $F \in$ (O2) that the results of this section and of Sections 9.106 to 9.109 give.

**Proposition 9.111.29 (necessary conditions for (O2)).** Let $F$ be a member of the family with $F \in$ (O2). Then the following hold.

- (C1) $F$ lies in cell 4: no good pair generates $F$ (Proposition 9.20.6).
- (C2) For every $w \in F \setminus K_0$ with $h(K_0(w))$ algebraically maximal, $F/K_0(w)$ is not simple.
- (C3) For every $w \in F^h$ transcendental over $K_0$ with $h(K_0(w))$ algebraically maximal, $F^h \ne h(K_0(w, s))$ for all $s \in F^h$.
- (C4) For every $w \in F \setminus K_0$ and $s \in F$ with $F = K_0(w, s)$, the base $h(K_0(w))$ is not algebraically maximal, and $s$ has algebraic type over $K_0(w)$.
- (C5) $F$ has no datum of Theorem 9.4.6.
- (C6) None of the cases 4 to 8 of Theorem 9.7.2 applies to $F$. In particular, if $\nu(\theta_2) \ge 0$, then $z_1 \in F^h$, and the type conditions of case 8 must fail for $z_1$.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, with its repairs, which we apply: (C3) is stated for $w$ transcendental over $K_0$, (C5) is the absence of a datum of Theorem 9.4.6 as in Theorem 9.106.22, and (C6) uses Proposition 9.111.26 for $z_1$. The conditions are necessary. Conditions (C1) and (C5) together are also sufficient for $F \in$ (O2), by Definition 9.10.15 with Corollary 9.106.13, part 3. None of the conditions is proved in full.

This statement is not in Lean.

*Proof.* Since $\tau(F) = 2$, (O2) and (O) are the same for $F$ (Theorem 9.106.22). (C1) is Definition 9.10.15, part 1, with Proposition 9.20.6. (C2) and (C4): if $F = K_0(w, s)$ and $h(K_0(w))$ is algebraically maximal, then Corollary 9.111.5, part 2, puts $F$ in cell 3, against (C1). So every such $w$ has a base that is not algebraically maximal. Also $s$ is transcendental over $K_0(w)$, and by (C1) it is not dense and not of transcendental type, so it has algebraic type, because $\nu(s - K_0(w))$ has no largest element (Lemma 9.20.2, part 6). (C3) is Corollary 9.111.5, part 3, with Corollary 9.60.7, part 3. (C5) is Definition 9.10.15, part 3. (C6) is Theorem 9.10.16, part 2, with Proposition 9.111.26. Case 9 is excluded in any case (Remark 9.109.19). $\square$

A sufficient strategy for (C1), not a necessary condition, is this: prove that $h(K_0(w))$ is not algebraically maximal for every $w \in F \setminus K_0$ that generates $F$ with one more element, and that the second entry then has algebraic type.

**Remark 9.111.30 (the state of (C1) to (C6)).** After this section the conditions stand as follows.

- (C1) Open. New: no first entry is of $\vartheta$-type (Theorem 9.111.12), and no first entry $w \in F^h$ with finite distance to $K_0$ has a canonical series with all but finitely many coefficients in a field $k_Y$ as in Theorem 9.111.15 (Corollary 9.111.17). The open classes of first entries of Section 9.109 stay open.
- (C2) Proved for the elements of $\vartheta$-type (Theorem 9.111.12) and for elements close to a series of Theorem 9.33.36 with coefficients in a field $k_Y$ (Remark 9.111.18). Open in general.
- (C3) Proved in the same two cases. Open in general. By Proposition 9.24.23, (C3) says that $F^h$ has no generators $s_1, s_2$ whose data lie in cell 2.
- (C4) Open. Proposition 9.111.22, part 2, supports it: $h(E)$ and $h(U)$ both have a defect.
- (C5) Open. Nothing in this section bears on it.
- (C6) Case 9 is excluded. Case 8 with $z_1$ is excluded when $\nu(\theta_2) < 0$, for example in the sample member, and open when $\nu(\theta_2) \ge 0$. Cases 4 to 7 are open.

So no condition is proved in full. The section gives no field of (O2), and no counterexample to Target T5-R.

Status: a remark of this project from the CP1 research notes, checked by the referee report on them, which found the labels honest.

This statement is not in Lean.

Section 9.115 proves the conclusion of (C4) at each first entry that is blocked (Proposition 9.115.15), for example at the failing entries of Theorems 9.115.8 and 9.115.12 and at $w_0 = t_1^2 + t_2^3$ in the sample member. It does not prove (C4) in full, and the state above does not change.

### What stays open

1. Condition (C3) in general: a henselian good pair of $F^h$ whose first entry $w$ is transcendental over $K_0$ with $h(K_0(w))$ algebraically maximal, but not of $\vartheta$-type. In particular, elements of $F^h$ close to a series of Theorem 9.33.36 with arbitrary coefficients $c_n \in k^\times$ (Remark 9.111.18).
2. Condition (C2) in general, and the cell of every member: cell 3 against cell 4.
3. Case 8 of Theorem 9.7.2 with the root $z_1$ in the members with $\nu(\theta_2) \ge 0$ (Proposition 9.111.26, Example 9.111.27): whether $t_2 - z_1$ and some $r$ satisfy the type conditions.
4. Cases 4 to 7 of Theorem 9.7.2, and condition (C5).
5. The Hahn route: whether a member of regime (A) over a base with one recurring class, such as $mt_1$ over $U$ (Proposition 9.111.23), forces (O2) or excludes it. Whether an exchange of Theorem 9.37.12 exists with a decomposition other than the natural one of Exercise 6.
6. The bases of irrational breadth that the family gives when $\lambda \notin \Gamma_0$ (Proposition 9.111.22, part 4).
7. Whether a member lies in (O2), and M($F$).
8. Lean: none of the statements of this section is in Lean.

### Exercises

1. Show that every element of $\vartheta$-type has the value $-\sqrt2$, and that $\vartheta + u^{-1}$ is of $\vartheta$-type. Hint: the least exponent of $\vartheta$ is $-1 - \lambda_T$.
2. In the proof of Theorem 9.111.6, check that $\varphi(\vartheta^\circ) = \varphi(f) + \zeta$ and $\vartheta^\circ + z = f$ when $\vartheta^\circ = f + z$ and $\zeta = \varphi(z)$. Hint: $\varphi$ is additive in characteristic 2.
3. Verify the numbers of Example 9.111.28, parts 1 and 2. Hint: $(\sqrt2 - 1)^3 = 5\sqrt2 - 7$, and $\mu_2 = \nu_2 - \gamma_2/4$.
4. Let $\kappa$ be a field of characteristic 2 and $g \in \kappa(u_1, u_2)$. Show that each bounded interval contains only finitely many points of $\operatorname{supp}(g)$. Conclude that the series $u_1^{-1}w = \sum_{n \ge 1}u^{-\lambda_T^n}$ of Section 9.20 lies in no field $\kappa(u_1, u_2)$, and, by Corollary 9.111.16, not in $\hat F$. Hint: Step 5 of the proof of Theorem 9.111.12.
5. Show that $w = \sum_{i \ge 0}u^{2^i}$ is a root of $X^2 + X + u$ and lies in $h(K_0) \setminus K_0$. Explain why this shows that Proposition 9.111.10, part 1, needs $w$ transcendental over $K_0$. Hint: for $r \in k(u_1, u_2)$ with $r^2 + r = u_1$, compare the degrees in $u_1$; the valuation of $K_0$ is Abhyankar, so $h(K_0)$ is defectless.
6. Apply Theorem 9.37.12 to the family with $\lambda \in \Gamma_0$, $Y = u^{-\lambda}t_2$, $z' = mR_1$, $b = mc_1y_1$ and $w = mR_2$, with a monomial $m$ such that $\nu(mR_1) > 0$. Show that $b^2$ is an affine function of $Y$ over $K_0$, that $\Lambda^* = \nu(m) + e_1$, and that condition (a) holds because $\nu_2 > e_1$. Then show that condition (b) fails: the element $a = s_1 + (R_2/c_2)^2 \in K_0(R_2)$ has $y_1 + a = R_3^2/c_2^2$, so $\nu(b - mc_1a) = \nu(m) + \mu_1 + 2(\nu_3 - \mu_2) > \Lambda^*$. In the sample member, check that $2(\nu_3 - \mu_2) = 38 - 26\sqrt2 \approx 1.2304 > 1/2$. Hint: $y_1 = s_1 + y_2^2$, $R_2 = c_2y_2 + R_3$, and $2(\nu_3 - \mu_2) = 2(\nu_3 - \nu_2) + \gamma_2/2 > (\Delta + \gamma_2)/2 > \lambda/2$. This closes one natural route to the exchange, not all of them.
7. In the sample member, use Proposition 9.33.30 to show again that $h(U)$ is not algebraically maximal, and identify the element $Z$ there with $y_1$. Hint: the paragraph after Proposition 9.111.22.
8. Show that the interval $(-3\Delta/2, \Delta)$ of Theorem 9.111.25 is sharp in this sense: for each $\epsilon > 0$ there are data of Definition 9.106.1 with $\nu(\theta_2) < -3\Delta/2 + \epsilon$, and data with $\nu(\theta_2) > \Delta - \epsilon$. Hint: $2^j\Gamma_0 \cap I$ and $\Gamma_0 \cap I$ are not empty for each open interval $I$.

### What this section does not prove

It does not decide the cell of any member of the family. Theorem 9.111.12 closes the Test 2 route, but cell 3 may still come from a good pair whose first entry is not of $\vartheta$-type. It does not prove $F \in$ (O2), it does not prove or refute M($F$), and it gives no counterexample to Target T5-R. It does not treat the open cases of Section 9.109. When $\nu(\theta_2) \ge 0$, it does not decide case 8 with $z_1$. Nothing in this section is in Lean.

### The next step

Three steps are in order. The first is the general case of (C3): extend the specialization of Theorem 9.111.12 to series whose coefficients may involve the $a_j$ and $b_n$, for example by a place that keeps finitely many of them and kills the rest, and test it on the series of Theorem 9.33.36. The second is case 8 with $z_1$ in the members of Example 9.111.27, where $z_1 \in F^h$: compute the type of $t_2 - z_1$ over $K_0(z_1)$. The third is the Hahn route over the one-class base $U$: decide the type of $Y$ over $K_0(mt_1)$, the pair (P2) of Theorem 9.37.12, for the member of Proposition 9.111.23.

### Status

- Every statement of this section is a result of this project from the CP1 research notes, checked by the referee reports on them, with their repairs applied. Proposition 9.111.23, Proposition 9.111.26 and Example 9.111.27 come from the referee reports themselves.
- No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section adds two ideas to Sections 9.108 and 9.109. The first is Kaplansky's theorem in the form of Lemma 9.111.4: over an algebraically maximal base inside $H$, every second entry is good, so the generation of $F$ is the only obstacle to cell 3. The second is the specialization of Theorem 9.111.12: the generic coefficients of the family can be sent to $0$ by a place of the residue field, and the image of $F$ is a field of rational functions, which cannot hold a series with an accumulation point and constant coefficients.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: Theorem 3 (a pCs of algebraic type without a limit gives a proper immediate algebraic extension), in Lemma 9.111.4; approximation types, through Lemma 3.58.3, in Lemma 9.111.3 and Theorem 9.111.7.
- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: Section 3.1 (Chevalley's extension theorem), in Theorem 9.111.12.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: Hahn series and the finiteness of the coefficients of a product, in Theorem 9.111.12; Hensel's lemma, the uniqueness of the henselization and its embedding into the completion of a field of rank one, in Theorems 9.111.6 and 9.111.12 and Corollary 9.111.20; $2$-bases, in Lemma 9.111.9 and Proposition 9.111.22.

Cross-references: Section 3.58 (Lemmas 3.58.3 and 3.58.4), Section 3.59 (Corollary 3.59.11, Question 3.59.23), Section 9.4 (Theorem 9.4.6, Lemma 9.4.7), Section 9.6 (Lemma 9.6.1), Section 9.7 (Theorem 9.7.2), Section 9.10 (Definition 9.10.15, Theorem 9.10.16), Section 9.20 (Definition 9.20.1, Lemma 9.20.2, Proposition 9.20.6, Corollary 9.20.13), Section 9.23 (Lemma 9.23.17), Section 9.24 (Lemma 9.24.15, Definition 9.24.17, Proposition 9.24.23), Section 9.31 (Corollaries 9.31.7 and 9.31.8), Section 9.33 (Proposition 9.33.30, Theorem 9.33.36, Definition 9.33.39, Corollary 9.33.41, Definition 9.33.45, Corollary 9.33.54), Section 9.37 (Theorem 9.37.2, Proposition 9.37.3, Theorem 9.37.5, Theorem 9.37.7, Remark 9.37.8, Theorem 9.37.12), Section 9.60 (Corollary 9.60.7), Section 9.106 (Definition 9.106.1, Lemmas 9.106.2 and 9.106.3, Proposition 9.106.4, Corollaries 9.106.7, 9.106.13 and 9.106.19, Theorem 9.106.22, Example 9.106.24), Section 9.108 (Proposition 9.108.6, Theorem 9.108.13, Example 9.108.25), Section 9.109 (Definition 9.109.1, Lemma 9.109.2, Proposition 9.109.18, Remark 9.109.19).
