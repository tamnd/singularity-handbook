---
title: "The known members of regime (A) have the property M"
nodes: []
sources: [Kap42]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The known members of regime (A) have the property M

Section 9.33 studies the fields built on one series $Y = \sum_nc_nu^{-\delta_n}$. For $p = 2$ it proves that every datum of Hahn type outside regime (A) lies in cell 3 and has M (Corollary 9.33.53). It also finds the first members of regime (A). They live over the bases with one recurring class, such as $\lambda^{2n}$, and over the bases with $R = \{0\}$ of finite $p$-depth, such as $2\lambda^n$ (Corollary 9.33.41, part 2, and Proposition 9.33.42). So these members are the natural candidates for a field of (O2) of Hahn type. This section shows that every member of regime (A) that we know explicitly gives a field with M.

There are two kinds of members. The members $z = \mu Z + x$ of Section 9.33 are algebraic over $L_\emptyset(Y)$, where $L_\emptyset$ is the closure of $K_0$. Their fields have $\tau(F) = 1$ and are algebraic over the closure of $K_0(t_1)$. So M holds by Theorem 9.10.9 (Theorem 9.34.4). The same fields give the first instance of the inseparable case of Proposition 9.8.22 on data of T5-R (Proposition 9.34.6). Section 9.8 left open whether this case occurs at all. The second kind is new. When $k$ has infinite transcendence degree over $\mathbb{F}_p$, regime (A) has members with $\tau(F) = 2$ (Theorem 9.34.8). For them the one-element criteria fail. We prove M by a change of the pair. The Frobenius identity $z^p = \mu^pZ^p + w^p$ gives $K_0(Y, z) = K_0(z, w^p)$, and over $K_0(w^p)$ the element $z$ has transcendental type (Theorem 9.34.9 and Corollary 9.34.11).

The section also does two things on the base side. For $p \ge 3$ it computes the distance of a product of two class series to the field $L_\Delta$ (Theorem 9.34.15). This removes one of the two obstacles to Case B of Remark 9.33.34. For $R = \{0\}$ it replaces the finite depth of Proposition 9.33.42 by a weaker condition (NR) on the additive relations of the sequence (Theorem 9.34.19). Condition (NR) holds for every geometric sequence in a real quadratic field whose ratio has a positive conjugate. This includes a base of infinite depth, $(6 - 4\sqrt2)^n$ (Example 9.34.21). Section 9.37 later shows that (NR) holds for every base with $R = \{0\}$ (Theorem 9.37.16).

The section does not decide the cell of any of these fields. It gives no field of cell 4 and no field of (O2). It does not show that every member of regime (A) has M (Question 9.34.13). Target T5 stays open.

The tools are the closure operator and the invariant $\tau$ of Section 9.8, the reduction of cell 4 in Section 9.10, the coefficient lemma (Lemma 9.8.13), the descent of Theorem 9.4.6, Theorem RF of Section 3.47, and Kaplansky's pseudo Cauchy sequences [Kap42] in the form of Section 3.58.

### Setting

We use the Setting of Section 9.33 and do not repeat it. In particular $p$ is a prime, $k$ is an algebraically closed field of characteristic $p$, $\Gamma_0 \subseteq \mathbb{R}$ is free of rank $r \ge 2$ with a basis $g_1, \dots, g_r$ of positive elements, $G = \mathbb{Q}\Gamma_0$, $H = k((u^{\Gamma_0}))$, $\mathbb{M} = k((u^G))$, $K_0 = k(u^{g_1}, \dots, u^{g_r})$ and $\varphi(X) = X^p - X$. The series is $Y = \sum_nc_nu^{-\delta_n}$, with the partial sums $Y_{\le M}$, $B = K_0(Y)$ and $L = h(B)$. We keep the normalization, the recurring classes $R$, the box representatives $g_\rho$ and the class series $W_\rho$ of Section 9.33. When $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$ we use the basis $g_1 = 1$, $g_2 = \sqrt2$, and we put $u_1 = u^1$, $u_2 = u^{\sqrt2}$ and $\lambda = \sqrt2 - 1$.

Data of Hahn type for every $p$. Definition 9.33.45 stands in Part G of Section 9.33, where $p = 2$. Its text does not use $p = 2$, and we use it for every $p$: a *datum of Hahn type* is a pair $(Y, z)$ with $z \in H$, $\nu(z) > 0$ and $z$ transcendental over $B$, and
$$t_1 = \varphi(Y), \quad E = K_0(t_1), \quad t_2 = Y + z, \quad U = K_0(t_2), \quad F = K_0(t_1, t_2), \quad \zeta = \varphi(z).$$
As in Section 9.1 we put $\lambda_1 = \operatorname{dist}(t_1, K_0)$ and $\lambda_2 = \operatorname{dist}(t_2, E)$. A *member of regime (A) for $B$* is a member in the sense of Definition 9.33.39 with $\eta = Y$.

The big field. The field $\mathbb{M}$ is complete, algebraically closed and of rank one [Kap42]. It contains $H$, so it contains the completion $\hat F$ of $F$. So $\mathbb{M}$ is a big field in the sense of Section 9.8. When $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$ it is the field $\mathbb{H}$ of Section 9.8. We take $\operatorname{cl}(S)$, $L_u$ and $\tau(F)$ as in Definition 9.8.1 with this field $\mathbb{M}$. By Lemma 9.8.2, part 2, and the text after Lemma 9.8.5, this choice changes neither the statements $y \in \operatorname{cl}(S)$ for $y \in \hat F$ nor $\tau(F)$. We also put
$$L_\emptyset = \text{the closure of } K_0 \text{ in } \mathbb{M}, \qquad \hat L = \text{the closure of } L \text{ in } \mathbb{M}.$$
The field $\hat L$ is the completion of $L$, and it is the closure of $B$ (Lemma 3.57.1). For a subfield $L'$ of $\mathbb{M}$, $L'^{ac}$ is its algebraic closure in $\mathbb{M}$, and $\operatorname{dist}(y, L')$ is the supremum of $\nu(y - L')$. An element $y$ is *dense* over $L'$ if $\operatorname{dist}(y, L') = \infty$. Approximation types are as in Definition 3.58.2.

We use these results of other sections by number.

- Definition 3.46.1 (Setting RF), Theorem 3.47.2, Lemma 3.57.1, Lemmas 3.58.3 and 3.58.4, and Theorem 3.58.7.
- Theorem 4.2.9 (Krasner's lemma).
- Lemma 9.1.2, Theorem 9.4.6, Theorem 9.5.16 and Lemma 9.6.1.
- Definition 9.8.1, Lemma 9.8.2, Theorem 9.8.4, Lemma 9.8.5, Proposition 9.8.6, Lemma 9.8.13, Propositions 9.8.22, 9.8.23 and 9.8.25, and Questions 9.8.24 and 9.8.26.
- Theorem 9.10.9, Corollary 9.10.10, Definition 9.10.15 and Theorem 9.10.16.
- Theorems 9.11.3 and 9.11.17, Remark 9.19.1, Corollary 9.19.6, and Proposition 9.20.23.
- Lemma 9.21.8.
- Lemmas 9.33.1, 9.33.6 and 9.33.27, (33.5) and (33.6), Example 9.33.15, Theorems 9.33.28 and 9.33.29, Proposition 9.33.30, Example 9.33.31, Remark 9.33.34, Remark 9.33.35, Definition 9.33.39, Proposition 9.33.40, Corollary 9.33.41, Proposition 9.33.42, Example 9.33.43, Definition 9.33.45, Lemmas 9.33.46 and 9.33.47, Theorem 9.33.52, Corollary 9.33.53, and Remark 9.33.55.
- Theorem 9.37.7, Remark 9.37.8, Proposition 9.37.13, Theorem 9.37.16 and Corollary 9.37.17. They come later, and we cite them only in remarks, to say what later sections settle.

### Part A. Data of Hahn type for every $p$

Part G of Section 9.33 proves its basic facts for $p = 2$. Most of them do not use $p$. We first check this, since every later part uses them. The one fact that needs a new line is $\lambda_1 = 0$.

**Lemma 9.34.1 (data of Hahn type for every $p$).** Let $p$ be any prime, and let $(Y, z)$ be a datum of Hahn type. Then Lemma 9.33.46, parts 1 to 6, and Lemma 9.33.47 hold, with $X^p - X - t_1$ in place of $X^2 + X + t_1$. In particular:

1. $\nu(Y - a) < 0$ for each $a \in K_0^{ac}$, and $\nu(Y - c) < 0$ for each $c \in E$;
2. $t_1$ is transcendental over $K_0$, and $\lambda_1 = \lambda_2 = 0$;
3. the approximation type of $t_2$ over $E$ is algebraic, $(x, t_1, t_2)$ with $x = (u^{g_1}, \dots, u^{g_r})$ are data of T5-R, and $F$ lies neither in cell 1 nor in cell 2;
4. $Y \in F^h$.

Status: a result of this project from the round 27 research notes, checked by the referee report on them. The upper bound $\lambda_1 \le 0$ is the repair of the report.

This statement is not in Lean.

*Proof.* Parts 1, 2, 4 and 6 of Lemma 9.33.46 do not use $p$. Part 1 is Lemma 9.33.6, part 1, which holds for every $p$. Part 2 uses only Lemma 3.58.4 and Lemma 9.6.1. Part 4 checks the conditions of Definition 9.1.1, and part 6 uses only the monomials of $K_0$. This gives claim 1 for $K_0^{ac}$.

Claim 2. For $a \in \mathbb{M}$ with $\nu(a) < 0$ we have $\nu(\varphi(a)) = \nu(a^p - a) = p\nu(a)$. The map $\varphi$ is additive, so $t_1 - \varphi(Y_{\le M}) = \varphi(Y - Y_{\le M})$ has the value $-p\delta_{M+1}$. These values increase to $0$, so $\lambda_1 \ge 0$. Conversely, let $c \in K_0$, and let $\theta \in K_0^{ac}$ be a root of $X^p - X - c$. Then $\varphi(Y - \theta) = t_1 - c$. If $\nu(t_1 - c) > 0$, then $\nu(Y - \theta) \ge 0$, since a negative value of $Y - \theta$ would give the value $p\nu(Y - \theta) < 0$ to $t_1 - c$. This contradicts claim 1 for $K_0^{ac}$. So $\nu(t_1 - c) \le 0$ for every $c \in K_0$, and $\lambda_1 = 0$. The element $Y$ is transcendental over $K_0$ (Lemma 9.33.46, part 1, and Lemma 3.58.4, part 3), and it is algebraic over $K_0(t_1)$. So $t_1$ is transcendental over $K_0$. This is part 3 of Lemma 9.33.46 for every $p$.

Part 5 of Lemma 9.33.46. The polynomial $X^p - X - t_1 \in E[X]$ has the derivative $-1$, so it is separable. Its roots are $Y + i$ with $i \in \mathbb{F}_p$. For $i \ne 0$ we have $\nu(t_2 - Y) = \nu(z) > 0 = \nu((Y + i) - Y)$. Krasner's lemma (Theorem 4.2.9) in the henselian field $F^h$ gives $Y \in F^h$. This is claim 4.

Lemma 9.33.47. In part 1, $Y + 1$ is a second limit of the pCs $(Y_{\le M})$, since $\nu(1) = 0 > -\delta_{M+1}$, and $\varphi(Y + 1) = \varphi(Y)$ in every characteristic. So the proof gives a valued $K_0$-automorphism $s$ of $B$ with $s(Y) = Y + 1$ that fixes $E$ pointwise. Part 2 uses only $s$ and the residue field $k$. This gives claim 1 for $E$. In part 3, for $c \in E$ we have $\nu(t_2 - c) = \nu(Y - c) < 0$, and $c = Y_{\le M}$ gives $\lambda_2 = 0$. Put $g = X^p - X - t_1$. For $c \in E$, additivity gives $g(c) = \varphi(c) - \varphi(Y) = \varphi(c - Y)$, so $\nu(g(c)) = p\nu(c - Y) = p\nu(t_2 - c)$. Along a pCs in $E$ with the limit $t_2$ and cofinal values, $\nu(g(c_n))$ increases strictly. The rest of the proof of part 3 is unchanged, and it gives claim 3. $\square$

The proof of Lemma 9.33.46, part 3, in Section 9.33 gives $\lambda_1 = 0$ in another way: the pCs $(\varphi(Y_{\le M}))$ in $K_0$ is of transcendental type, so its values are cofinal in $\nu(t_1 - K_0)$ (Lemma 3.58.4, part 1). Both arguments work for every $p$.

The next statement computes $\tau(F)$ from the pair $(Y, z)$. Recall that $\tau(F) \le 1$ means that $F \subseteq \operatorname{cl}(u)$ for one element $u$.

**Proposition 9.34.2 ($\tau$ for data of Hahn type).** Let $(Y, z)$ be a datum of Hahn type, for any $p$. Then $\tau(F) \in \{1, 2\}$, and $\tau(F) = 2$ if and only if $Y \notin \operatorname{cl}(z)$ and $z \notin \operatorname{cl}(Y)$. If $z = b + w$ with $b \in B^{ac}$, then $z \in \operatorname{cl}(Y)$ if and only if $w \in \operatorname{cl}(Y)$.

Status: a result of this project from the round 27 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* The element $Y$ is a root of $X^p - X - t_1$, so it is algebraic over $F$, and so is $z = t_2 - Y$. So $Y, z \in \operatorname{cl}(F)$. Conversely $F = K_0(\varphi(Y), Y + z) \subseteq K_0(Y, z) \subseteq \operatorname{cl}(Y, z)$. So Lemma 9.8.5 applies with $(s_1, s_2) = (Y, z)$: $F \subseteq \operatorname{cl}(u)$ for some $u$ if and only if $Y \in \operatorname{cl}(z)$ or $z \in \operatorname{cl}(Y)$. By Lemma 9.34.1 the data are data of T5-R, so Proposition 9.8.6 gives $t_2 \notin \operatorname{cl}(\emptyset)$ and $\tau(F) \ne 0$. This proves the first two claims. For the last one, $b$ is algebraic over $K_0(Y)$, so $b \in \operatorname{cl}(Y)$, and $\operatorname{cl}(Y)$ is a field (Lemma 9.8.2, part 1). $\square$

The field $L_\emptyset$ is small, but it contains all the series in the single variable $u^{g_1}$. This is what the members of Section 9.33 use.

**Lemma 9.34.3 (the field $L_\emptyset$).** Let $(Y, z)$ be a datum of Hahn type.

1. $L_\emptyset \subseteq \operatorname{cl}(\emptyset)$, and $L_\emptyset \subseteq L_u$ for every $u \in \mathbb{M}$.
2. $k((u^{g_1})) \subseteq L_\emptyset \subseteq \hat L$.
3. $t_1$, $t_2$ and $Y$ are transcendental over $L_\emptyset$, and they do not lie in $\operatorname{cl}(\emptyset)$.

Status: a result of this project from the round 27 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) $K_0 \subseteq K_0^{ac}$ and $K_0 \subseteq K_0(u)$, so the closures satisfy the same inclusions.

(2) Let $f = \sum_{n \ge n_0}a_nu^{ng_1}$ with $a_n \in k$. Its truncations lie in $k[u^{g_1}, u^{-g_1}] \subseteq K_0$, and the tails have values at least $ng_1$, which tend to $\infty$ since $g_1 > 0$. So $f \in L_\emptyset$. Also $K_0 \subseteq L$, so $L_\emptyset \subseteq \hat L$.

(3) By Lemma 9.34.1, $\lambda_1 = 0 < \infty$, and the data are data of T5-R. Proposition 9.8.6 gives $t_1, t_2 \notin \operatorname{cl}(\emptyset)$. If $Y \in \operatorname{cl}(\emptyset)$, then $t_1 = \varphi(Y) \in \operatorname{cl}(\emptyset)$, since $\operatorname{cl}(\emptyset)$ is a field. The field $\operatorname{cl}(\emptyset)$ is algebraically closed and contains $L_\emptyset$ (Lemma 9.8.2, part 1, and part 1 above). So $L_\emptyset^{ac} \subseteq \operatorname{cl}(\emptyset)$, and an element outside $\operatorname{cl}(\emptyset)$ is transcendental over $L_\emptyset$. $\square$

### Part B. Members with $\tau = 1$

The members $z = \mu Z + x$ of Section 9.33 have a special shape: $\mu Z$ is algebraic over $B$, and $x$ is a series in $u^{g_1}$ alone, so $x \in L_\emptyset$. The next theorem treats all members of this shape at once. Its conclusion M($F$) is already a case of Theorem 9.10.9. What the theorem adds is the value $\tau(F) = 1$ and an explicit exchange between $t_1$ and $t_2$.

**Theorem 9.34.4 (members algebraic over $L_\emptyset(Y)$).** Let $(Y, z)$ be a datum of Hahn type, for any $p$, and assume that $z$ is algebraic over $L_\emptyset(Y)$.

1. $F$ is algebraic over $L_{t_1}$, and $\tau(F) = 1$. Condition (C) holds, M($F$) holds, and $F$ is not in (O).
2. $F$ is algebraic over $L_{t_2}$.
3. If $F$ is separable over $L_{t_1}$, then criterion (F) holds at $t_1$. Otherwise $F$ is in the inseparable case of Proposition 9.8.22 with $u = t_1$ and $\eta = t_2$, and criterion (F) holds at $t_2$.

Status: a result of this project from the round 27 research notes, checked by the referee report on them. As the report notes, M($F$) in part 1 is a special case of Theorem 9.10.9, with $u = t_1$. Parts 2 and 3 give the explicit exchange that Proposition 9.34.6 uses.

This statement is not in Lean.

*Proof.* (1) The element $Y$ is algebraic over $K_0(t_1) \subseteq L_{t_1}$, so $L_{t_1}(Y)$ is a finite extension of $L_{t_1}$. It contains $L_\emptyset(Y)$, since $L_\emptyset \subseteq L_{t_1}$ (Lemma 9.34.3, part 1). So $z$ and $t_2 = Y + z$ are algebraic over $L_{t_1}$, and $F = K_0(t_1, t_2)$ is algebraic over $L_{t_1}$. The field $\operatorname{cl}(t_1)$ is algebraically closed and contains $L_{t_1}$ (Lemma 9.8.2, parts 1 and 4). So $F \subseteq \operatorname{cl}(t_1)$ and $\tau(F) \le 1$. Proposition 9.34.2 gives $\tau(F) = 1$. By Lemma 9.34.3, part 3, $t_1 \in \hat F \setminus \operatorname{cl}(\emptyset)$. So Theorem 9.10.9 applies with $u = t_1$: condition (C) holds at some $V' \in \hat F$, and M($F$) holds. By Theorem 9.10.16, part 3, no field of (O) is algebraic over such an $L_u$. So $F$ is not in (O). Equivalently, (C) holds by Theorem 9.11.3, part 2, against condition 2 of Definition 9.10.15.

(2) Take the minimal polynomial of $z$ over $L_\emptyset(Y)$ and clear the denominators. This gives $P \in L_\emptyset[X_1, X_2]$ with $P(Y, z) = 0$ and $P(Y, X_2) \ne 0$. Put $Q(X) = P(X, t_2 - X) \in L_\emptyset[t_2][X]$. By Lemma 9.34.3, part 3, $t_2$ is transcendental over $L_\emptyset$. So $L_\emptyset[X, t_2]$ is a polynomial ring in two variables, and $(X_1, X_2) \mapsto (X, t_2 - X)$ is an isomorphism of $L_\emptyset$-algebras $L_\emptyset[X_1, X_2] \to L_\emptyset[X, t_2]$. Since $P \ne 0$, also $Q \ne 0$. And $Q(Y) = P(Y, z) = 0$. So $Y$ is algebraic over $L_\emptyset(t_2) \subseteq L_{t_2}$, and so are $t_1 = \varphi(Y)$ and $F$.

(3) If $F$ is separable over $L_{t_1}$, then criterion (F) holds at $t_1$: $t_1 \in F$ is transcendental over $K_0$, and $\operatorname{dist}(t_1, K_0) = \lambda_1 = 0$ (Lemma 9.34.1). Otherwise we apply Proposition 9.8.22 with $u = t_1$, $B = K_0(t_1) = E$ and $\eta = t_2$. Its hypotheses hold: $t_2 \in F \subseteq F^h$, $F = E(t_2) \subseteq h(E(t_2))$, $\operatorname{dist}(t_2, E) = \lambda_2 = 0$ by Lemma 9.34.1, and $t_2$ is algebraic over $L_{t_1}$ by part 1. By that proposition $\hat F = L_{t_1}(t_2)$, so $t_2$ is inseparable over $L_{t_1}$, and we are in its inseparable case. By part 2, $t_1$ is algebraic over $L_{t_2}$. So Proposition 9.8.23 gives criterion (F) at $t_2$. $\square$

**Remark 9.34.5 (which members the theorem covers).** Theorem 9.34.4 applies to every member of regime (A) found in Section 9.33.

- The members $z = \mu Z + x$ of Corollary 9.33.41, part 2. There $(\mu Z)^p = \mu^pu^{g_{\rho_0}}Y \in B$, and $x \in u^{Ng_1}k[[u^{g_1}]] \subseteq L_\emptyset$ by Lemma 9.34.3, part 2.
- The members of Proposition 9.33.42 and Example 9.33.43, with $Z = Y^{1/p}$, and the members of Theorem 9.34.19 below.
- More generally, every member $z = z' + x$ made by Step 3 of the proof of Proposition 9.33.40 with $z' \in B^{ac}$ and $x \in L_\emptyset$.

So none of these fields lies in (O). They have $\tau(F) = 1$, so they were never in (O2), which needs $\tau(F) = 2$. Their cell, 3 or 4, is not decided. Whatever it is, M holds.

Status: a result of this project from the round 27 research notes, checked by the referee report on them, in the wording of the report.

This statement is not in Lean.

Section 9.8 says after Proposition 9.8.23 that it is not known whether the inseparable case of Proposition 9.8.22 occurs in T5-R. The members of Remark 9.34.5 show that it does.

**Proposition 9.34.6 (the inseparable case of Proposition 9.8.22 occurs).** Let $p$ be any prime. Assume one of the following.

- $R = \{\rho_0\}$ with $\rho_0 \ne 0$. Put $Z = W_{\rho_0}$ and $g = g_{\rho_0}$.
- $R = \{0\}$, and $\nu(Z - c) \le 0$ for every $c \in \hat L$, where $Z = Y^{1/p}$. Put $g = 0$. This holds when the $p$-depth is finite (the proof of Proposition 9.33.42), and when (NR) holds (Theorem 9.34.19).

Let $\mu \in K_0^\times$ be a monomial and $x \in L_\emptyset$, and assume that $(Y, z)$ with $z = \mu Z + x$ is a datum of Hahn type. Then $F$ is inseparable over $L_{t_1}$ and separable over $L_{t_2}$. So $F$ realizes the inseparable case of Proposition 9.8.22 with $u = t_1$ and $\eta = t_2$. As in every instance of that case, Question 9.8.24 has the answer yes for it, and M($F$) holds (Corollary 9.10.10, parts 3 and 4). Here the exchange is explicit: $t_1 \in L_{t_2}(Z)$, and $Z$ is separable over $L_{t_2}$. Also $\tau(F) = 1$.

Status: a result of this project from the round 27 research notes, checked by the referee report on them. The argument for $1 + \mu^pu^g \ne 0$ when $g = 0$, and the reference to Corollary 9.10.10, are repairs of the report. The occurrence of the inseparable case on data of T5-R is new.

This statement is not in Lean.

*Proof.* In both cases $Z^p = u^gY$ (Proposition 9.33.30). In characteristic $p$,
$$(t_2 - x)^p = (Y + \mu Z)^p = Y^p + \mu^pu^gY = t_1 + (1 + \mu^pu^g)Y.$$
First, $1 + \mu^pu^g \ne 0$. If $g \ne 0$, then $g \notin p\Gamma_0$, since $\rho_0 \ne 0$. So $\nu(\mu^pu^g) = p\nu(\mu) + g \ne 0$, and the two terms have different values. If $g = 0$, assume $\nu(\mu) \le 0$. Then $\nu(Z + x/\mu) = \nu(z) - \nu(\mu) > 0$, and $-x/\mu \in L_\emptyset \subseteq \hat L$ (Lemma 9.34.3, part 2). This contradicts the hypothesis. So $\nu(\mu^p) > 0$, and $1 + \mu^p \ne 0$.

The inseparable side. We have $x \in L_\emptyset \subseteq L_{t_1}$. By the identity, $Y \in L_{t_1}(t_2)$, and then $Z = (t_2 - x - Y)/\mu \in L_{t_1}(t_2)$. The field $L_{t_1}(Y)$ is finite over the complete field $L_{t_1}$, so it is complete. It contains $B = E(Y)$, and it lies in the closure of $B$. So it is the closure of $B$, which is $\hat L$ (Lemma 3.57.1). In the first case $Z \notin \hat L$ by Proposition 9.33.30. In the second case $Z \notin \hat L$ by the hypothesis. Since $Z^p = u^gY \in L_{t_1}(Y)$, the extension $L_{t_1}(Y, Z)/L_{t_1}(Y)$ is purely inseparable of degree $p$. So $t_2 = Y + \mu Z + x$ is algebraic over $L_{t_1}$, and $L_{t_1}(t_2)$ contains $L_{t_1}(Y, Z)$, which is not separable over $L_{t_1}$. So $\hat F = L_{t_1}(t_2)$ is not separable over $L_{t_1}$. The hypotheses of Proposition 9.8.22 hold as in the proof of Theorem 9.34.4, part 3, so this is its inseparable case.

The separable side. From $t_2 = u^{-g}Z^p + \mu Z + x$ we see that $Z$ is a root of
$$f(X) = X^p + \mu u^gX + u^g(x - t_2) \in L_{t_2}[X].$$
Its derivative is the nonzero constant $\mu u^g$, so $f$ is separable, and $Z$ is separable over $L_{t_2}$. Then $Y = u^{-g}Z^p$ and $t_1 = \varphi(Y)$ lie in $L_{t_2}(Z)$. So $\hat F = L_{t_2}(Z)$ is separable over $L_{t_2}$.

Finally $z$ is algebraic over $L_\emptyset(Y)$, so Theorem 9.34.4 gives $\tau(F) = 1$. $\square$

**Example 9.34.7 (the inseparable case for $\lambda^{2n}$).** Let $p = 2$, $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$, $\delta_n = \lambda^{2n}$ and $c_n = 1$, so $Y = \sum_nu^{-\lambda^{2n}}$. By Example 9.33.31, part 1, $R = \{[1]\}$ and $Z = \sum_nu^{(1 - \lambda^{2n})/2}$ satisfies $Z^2 = u_1Y$. Take $\mu = 1$ and $x \in u_1k[[u_1]]$ transcendental over $K_0(Y, Z)$. By Corollary 9.33.41, part 2, with $\Lambda' = \frac12$, the element $z = Z + x$ is a member of regime (A) for $B$. By Lemma 9.34.1 its field gives data of T5-R outside cells 1 and 2. By Proposition 9.34.6, with
$$(t_2 + x)^2 = t_1 + (1 + u_1)Y,$$
the field $F$ is inseparable over $L_{t_1}$ and separable over $L_{t_2}$.

Status: a result of this project from the round 27 research notes, checked by the referee report on them.

This statement is not in Lean.

The case is closed by Proposition 9.8.23, as Corollary 9.10.10, part 4, predicts for every instance. The new point is that the case is not empty. Example 9.10.5 is a purely inseparable step $L_V/L_{V^p}$, but it is not a datum of T5-R in the inseparable case of Proposition 9.8.22.

### Part C. Members with $\tau = 2$

All members of Part B have $\tau(F) = 1$, and (O2) needs $\tau(F) = 2$. So we ask whether regime (A) has members with $\tau(F) = 2$. By Proposition 9.34.2 we need $z = b + w$ with $b \in B^{ac}$, such that $w$ and $Y$ are far from each other in the sense of the closure. The coefficient lemma gives such elements when $k$ is large.

**Theorem 9.34.8 (members of regime (A) with $\tau = 2$).** Let $p = 2$ and $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$. Let $k$ be the algebraic closure of $\mathbb{F}_2(\sigma_n, r_n : n \ge 1)$, with all $\sigma_n$ and $r_n$ algebraically independent over $\mathbb{F}_2$. Put
$$Y = \sum_{n \ge 1}\sigma_nu^{-\lambda^{2n}}, \qquad Z = \sum_{n \ge 1}\sigma_n^{1/2}u^{\varepsilon_n}, \qquad \varepsilon_n = \frac{1 - \lambda^{2n}}2,$$
$$w = \sum_{n \ge 1}r_nu^{e_n}, \qquad e_n = 1 - \lambda^n, \qquad z = Z + w.$$
Then $Z^2 = u_1Y$, $(Y, z)$ is a datum of Hahn type, $z$ is a member of regime (A) for $B = K_0(Y)$ with $\operatorname{dist}(z, B) = \frac12$, and $\tau(F) = 2$.

Status: a result of this project from the round 27 research notes, checked by the referee report on them.

This statement is not in Lean.

The exponents $\varepsilon_n$ lie in $\Gamma_0$, are positive, and increase strictly to $\frac12$, with $\frac12 - \varepsilon_n = \lambda^{2n}/2$ and $\varepsilon_1 = \sqrt2 - 1 = \nu(Z)$ (Exercise 4). The exponents $e_n$ lie in $\Gamma_0$ and increase strictly to $1$, and $e_1 = 2 - \sqrt2 > \frac12$ (Exercise 5). So the supports of $Z$ and $w$ are disjoint. Any sequence $e_n$ in $\Gamma_0$ that increases to a finite limit with $e_1 > \frac12$ would do.

*Proof.* All $\lambda^{2n}$ lie in the class $[1]$ modulo $2\Gamma_0$, so $R = \{[1]\}$ and $g_{\rho_0} = 1$ (Example 9.33.31, part 1). Proposition 9.33.30 allows arbitrary coefficients $c_n = \sigma_n \in k^\times$, and gives $Z = W_{\rho_0}$ and $Z^2 = u_1Y$. Also $\nu(z) = \varepsilon_1 = \sqrt2 - 1 > 0$. We use Lemma 9.8.13 in the field $\mathbb{M} = \mathbb{H}$.

(i) $w \notin \operatorname{cl}(Y)$. Apply Lemma 9.8.13 with $S = \{Y\}$ and $\theta = w$. Here $k_S$ is the algebraic closure of $\mathbb{F}_2(\sigma_n : n \ge 1)$ in $k$, and the coefficients $r_n$ of $w$ at the exponents $e_n$, which increase to $1$, are algebraically independent over $k_S$. The lemma also gives $\nu(w - a) < 1$ for each $a \in B^{ac}$.

(ii) $Y \notin \operatorname{cl}(w)$. Apply Lemma 9.8.13 with $S = \{w\}$ and $\theta = Y$. The exponents $-\lambda^{2n}$ increase to $0$, and the coefficients $\sigma_n$ are algebraically independent over the algebraic closure of $\mathbb{F}_2(r_n : n \ge 1)$.

(iii) $z \notin \operatorname{cl}(Y)$. Since $Z \in B^{ac}$, Proposition 9.34.2 reduces this to (i). In particular $z \notin B^{ac}$, so $z$ is transcendental over $B$, and $(Y, z)$ is a datum of Hahn type.

(iv) $Y \notin \operatorname{cl}(z)$. Otherwise $Z$, which is algebraic over $K_0(Y)$, lies in $\operatorname{cl}(z)$, and so does $w = z - Z$ (Lemma 9.8.2, part 1). Then $Y$ and $w$ both lie in $\operatorname{cl}(z)$. By (i) and (ii) neither of them lies in the closure of the other, so this contradicts Theorem 9.8.4.

By Proposition 9.34.2, (iii) and (iv) give $\tau(F) = 2$.

(v) Regime (A). By the proof of Corollary 9.33.41, part 2, with $\mu = 1$, $\operatorname{dist}(Z, h(B)) = \Lambda' = \frac12$, and the supremum is not attained. For $c \in B$ we have $\nu(Z - c) < \frac12 < e_1 = \nu(w)$, so $\nu(z - c) = \nu(Z - c)$. So $z$ and $Z$ have the same approximation type over $B$, and $\operatorname{dist}(z, B) = \operatorname{dist}(Z, B) = \frac12$, since the partial sums of $Z$ lie in $K_0 \subseteq B$. So $z$ is not dense over $B$. If the type of $Z$ over $B$ were transcendental, Lemma 3.58.4, parts 2 and 3, would make $Z$ transcendental over $B$. So the type is not transcendental. Since $B(z) \subseteq H$ is immediate over $B$, the type of $z$ is algebraic. With (iii), $z$ is a member of regime (A) for $B$. $\square$

The same construction works for $p = 3$ and $\delta_n = \lambda^{8n}$ of Example 9.33.31, part 2, with $Z^3 = u_1Y$, $\Lambda' = \frac13$ and the same $w$, since $e_1 > \frac13$. The proof of Lemma 9.8.13 uses only that $\mathbb{H}_{k'}$ is algebraically closed, so the lemma holds for $p = 3$.

### Part D. The Frobenius exchange

For a member $z$ of regime (A) the natural pair $(Y, z)$ is useless: $z$ has algebraic type over $B$, and this is what regime (A) means. The pair $(z, Y)$ would need the type of $Y$ over $K_0(z)$, which we cannot decide. The idea of this part is to change the pair. If $z = \mu Z + w$ with $Z^p$ affine in $Y$, then $z^p = \mu^pZ^p + w^p$ is affine in $Y$ and $w^p$. So the field $K_0(Y, z)$ is also generated by $z$ and $w^p$, and over $K_0(w^p)$ the element $z$ can have transcendental type.

**Theorem 9.34.9 (the Frobenius exchange).** Let $p$ be any prime, and let $(Y, z)$ be a datum of Hahn type. Let $Z \in H$, $a_0 \in K_0^\times$ and $a_1 \in K_0$ with $Z^p = a_0Y + a_1$, and let $\mu \in K_0^\times$. Put $w = z - \mu Z$ and $\Lambda^* = \operatorname{dist}(\mu Z, K_0)$.

1. $B(z) = K_0(Y, z) = K_0(z, w^p)$, and $w$ is transcendental over $K_0$.
2. Assume (a) $\nu(w) \ge \Lambda^*$, and (b) $\nu(\mu Z - a) < \Lambda^*$ for every $a \in K_0(w)^{ac}$. Then $\Lambda^*$ is finite, $z$ is of transcendental type over $K_0(w^p)$, $\operatorname{dist}(z, K_0(w^p)) = \Lambda^*$, and M($K_0(Y, z)$) holds.
3. Assume (a) and (b), and assume $Y \notin \operatorname{cl}(t_2)$, for instance $\tau(F) = 2$. Then M($F$) holds, and $F$ is not in (O).

Status: a result of this project from the round 27 research notes, checked by the referee report on them. The finiteness of $\Lambda^*$ and the reason for "$F$ is not in (O)" in part 3 are repairs of the report.

This statement is not in Lean.

*Proof.* (1) In characteristic $p$, $z^p = \mu^pZ^p + w^p = \mu^p(a_0Y + a_1) + w^p$. So $w^p = z^p - \mu^p(a_0Y + a_1) \in K_0(Y, z)$, and $Y = (z^p - w^p - \mu^pa_1)/(\mu^pa_0) \in K_0(z, w^p)$. If $w$ were algebraic over $K_0$, then $z = \mu Z + w$ would be algebraic over $K_0(Y)$, because $Z$ is. This is against the definition of a datum.

(2) If $\Lambda^* = \infty$, then (a) gives $w = 0$, which is not transcendental. So $\Lambda^*$ is finite. The element $w$ is purely inseparable over $K_0(w^p)$, so $K_0(w^p)^{ac} = K_0(w)^{ac}$. Let $a$ be in this field. Then $a - w$ is in it too, and (b) gives
$$\nu(z - a) = \nu(\mu Z - (a - w)) < \Lambda^*.$$
On the other hand, (b) for $a \in K_0$ shows that the supremum $\Lambda^*$ is not attained, so there are $c_n \in K_0$ with $\nu(\mu Z - c_n)$ increasing to $\Lambda^*$. By (a), $\nu(z - c_n) = \nu(\mu Z - c_n)$. So $\operatorname{dist}(z, K_0(w^p)) = \Lambda^*$, and $\nu(z - a) < \Lambda^*$ for every $a \in \mathbb{M}$ algebraic over $K_0(w^p)$. Lemma 9.6.1, part 2, in the algebraically closed field $\mathbb{M}$, says that the approximation type of $z$ over $K_0(w^p)$ is transcendental. Lemma 3.58.4, part 2, gives a pCs in $K_0(w^p)$ of transcendental type with the limit $z$.

The field $K_0(w^p)$ is $K_0(y)$ with $y = w^p$ transcendental over $K_0$. It carries the valuation of $H$, which is trivial on $k$, of rank one and with the residue field $k$, and the values $g_j$ of the $u^{g_j}$ are linearly independent over $\mathbb{Q}$. So $K_0(w^p)$ is in Setting RF (Definition 3.46.1), and Theorem 3.47.2, part 3, gives M($K_0(w^p)$). The field $K_0(w^p, z) \subseteq H$ is a valued function field over $k$ of rank one. Theorem 3.58.7 gives M($K_0(w^p, z)$), and $K_0(w^p, z) = K_0(Y, z)$ by part 1.

(3) Apply Theorem 9.4.6 with the field $U = K_0(t_2)$ and $\eta = Y$. We have $k \subseteq U \subseteq F$, and $Y \in F^h$ (Lemma 9.34.1). Also $F \subseteq K_0(t_2, Y) = K_0(Y, z) \subseteq h(U(Y))$, and M($U(Y)$) = M($K_0(Y, z)$) holds by part 2. Since $Y \notin \operatorname{cl}(t_2)$, Lemma 9.8.2, part 3, gives $\operatorname{dist}(Y, U^{ac}) < \infty$. The field $F$ is a valued function field over $k$ of rank one (Lemma 9.1.2, part 3). So M($F$) holds. Moreover $(U, Y)$ is a datum of Theorem 9.4.6 for $F$, so condition 3 of Definition 9.10.15 fails, and $F$ is not in (O). For $\tau(F) = 2$ this also follows from M($F$): if $F$ lies in cell 4, Remark 9.19.1 applies, and otherwise condition 1 of Definition 9.10.15 fails. If $\tau(F) = 2$, then $Y \notin \operatorname{cl}(t_2)$: otherwise $z = t_2 - Y$ and then $F$ lie in $\operatorname{cl}(t_2)$, and $\tau(F) \le 1$. $\square$

**Remark 9.34.10 (on the exchange).**

- Condition (b) says that $K_0(w)^{ac}$ approximates $\mu Z$ no better than $K_0$ does. By Lemma 9.6.1 it is equivalent to this: $\mu Z$ has transcendental type over $K_0(w)$, and $\operatorname{dist}(\mu Z, K_0(w)) = \Lambda^*$.
- Part 3 needs only $Y \notin \operatorname{cl}(t_2)$. If $Y \in \operatorname{cl}(t_2)$, then $F \subseteq \operatorname{cl}(t_2)$ and $\tau(F) = 1$, and other tools apply: Theorem 9.34.4 when $z$ is algebraic over $L_\emptyset(Y)$, and Proposition 9.8.25, part 2.
- The same proof works when $\mu Z$ is replaced by a Möbius transform $b = (\alpha Z + \beta)/(\gamma Z + \delta)$ with $\alpha, \beta, \gamma, \delta \in K_0$ and $\alpha\delta - \beta\gamma \ne 0$. Then $b^p$ is a Möbius transform of $Y$ over $K_0$ with the determinant $a_0(\alpha\delta - \beta\gamma)^p \ne 0$ (Exercise 6). So $Y \in K_0(b^p)$, and with $w = z - b$ again $K_0(Y, z) = K_0(z, w^p)$. Conditions (a) and (b) are read with $b$ in place of $\mu Z$ and $\Lambda^* = \operatorname{dist}(b, K_0)$.

Status: a result of this project from the round 27 research notes, checked by the referee report on them.

This statement is not in Lean.

**Corollary 9.34.11 (members with $\tau = 2$ have M).**

1. Let $p$ be any prime, let $R = \{\rho_0\}$ with $\rho_0 \ne 0$, put $Z = W_{\rho_0}$, $g = g_{\rho_0}$, let $\mu \in K_0$ be a monomial, and put $\Lambda' = \nu(\mu) + g/p$. Then $\Lambda^* = \operatorname{dist}(\mu Z, K_0) = \Lambda'$. Let $(Y, z)$ be a datum of Hahn type, put $w = z - \mu Z$, and assume $\nu(w) > \Lambda'$, condition (b) of Theorem 9.34.9, and $Y \notin \operatorname{cl}(t_2)$. Then M($F$) holds, and $F$ is not in (O). Condition (b) holds, for instance, when $w \in \operatorname{cl}(\emptyset)$ and $\nu(\mu Z - a) < \Lambda'$ for every $a \in K_0^{ac}$.
2. The fields $F$ of Theorem 9.34.8 satisfy M, and they are not in (O). In particular they are not in (O2).

Status: a result of this project from the round 27 research notes, checked by the referee report on them, with the wording repairs of the report.

This statement is not in Lean.

*Proof.* (1) The partial sums of $\mu Z$ lie in $K_0$, and their errors have the values $\nu(\mu) + (g - \delta_{n+1})/p$, which increase to $\Lambda'$. So $\Lambda^* \ge \Lambda'$. Since $K_0 \subseteq h(B)$ and $\operatorname{dist}(\mu Z, h(B)) = \Lambda'$ (proof of Corollary 9.33.41, part 2), $\Lambda^* \le \Lambda'$. Here $Z^p = u^gY$ (Proposition 9.33.30), so Theorem 9.34.9 applies with $a_0 = u^g$ and $a_1 = 0$, and its part 3 gives the claim. For the last sentence, $K_0(w)^{ac} \subseteq \operatorname{cl}(\emptyset)$, since $\operatorname{cl}(\emptyset)$ is algebraically closed and contains $K_0$ and $w$. Let $a \in \operatorname{cl}(\emptyset)$ with $\nu(\mu Z - a) \ge \Lambda'$. Then $a$ is a limit of elements $a_j \in K_0^{ac}$, and some $a_j$ has $\nu(a - a_j) > \Lambda'$. Then $\nu(\mu Z - a_j) \ge \Lambda'$, against the hypothesis.

(2) Take $\mu = 1$, so $\Lambda' = \frac12$. By part 1, $\Lambda^* = \frac12$. Lemma 9.8.13 with $S = \emptyset$ and $\theta = Z$ also shows that the supremum is not attained. Condition (a): $\nu(w) = 2 - \sqrt2 > \frac12$. Condition (b): Lemma 9.8.13 with $S = \{w\}$ and $\theta = Z$. The exponents $\varepsilon_n$ increase to $\frac12$, and the coefficients $\sigma_n^{1/2}$ are algebraically independent over the algebraic closure of $\mathbb{F}_2(r_n : n \ge 1)$. By Theorem 9.34.8, $\tau(F) = 2$. Theorem 9.34.9, part 3, gives the claim. $\square$

So the members of regime (A) with $\tau(F) = 2$ of Theorem 9.34.8 are not in (O2). Section 9.33 had no member with $\tau(F) = 2$; its members have $\tau(F) = 1$ by Theorem 9.34.4.

**Remark 9.34.12 (the cell of these fields is open).** Corollary 9.34.11 does not say whether the fields of Theorem 9.34.8 lie in cell 3 or in cell 4. If one of them lies in cell 4, it is a field of cell 4 with $\tau(F) = 2$ and with M. It would answer Question 9.8.26 with yes. It would also show that cell 4 with $\tau(F) = 2$ contains a field outside (O2), so that the inclusion of (O2) in the class of the fields of cell 4 with $\tau(F) = 2$ is strict (Remark 9.19.1). Proposition 9.37.13 puts the field $K_0(Y, z)$ of such a member in cell 3, but $F$ is a subfield of it of index $p$, and the cell of $F$ stays open there too. We know no good pair for these fields. The pair $(t_1, t_2)$ is not good, since $t_2$ has algebraic type over $E$ and $\lambda_2 = 0$ (Lemma 9.34.1). For the pairs $(t_2, t_1)$ and $(\zeta, t_2)$ we cannot decide the types here. Section 9.61 decides the cell: the pair $(\zeta, t_2)$ is good, and these fields lie in cell 3 (Corollary 9.61.12, part 1).

Status: a result of this project from the round 27 research notes, checked by the referee report on them, in the wording of the report.

This statement is not in Lean.

What stays open for the members over a one-class base. Let $z$ be any member of regime (A) for $B$, and put $\Lambda = \operatorname{dist}(z, B)$. The proof of Proposition 9.33.40, (1) implies (2), gives $b \in B^{ac}$ with $\nu(z - b) \ge \Lambda$. For $p = 2$ and the Test 2 setting this is Proposition 9.20.23, part 1. Put $w = z - b$, so $\nu(w) \ge \Lambda$. Theorems 9.34.4 and 9.34.9 cover $z$ when $z$ is algebraic over $L_\emptyset(Y)$, or when $b$ can be taken as a Möbius transform of $Z$ over $K_0$ (this includes $\mu Z + c$ with $c \in K_0$), with (a), (b) and $Y \notin \operatorname{cl}(t_2)$. Two cases remain. The first is the next question. The second is the case $b = \mu Z$ where (b) fails, that is, where $K_0(w)^{ac}$ approximates $\mu Z$ better than $K_0$ does. A natural test is $w = v + x$ with $v$ algebraic over $K_0(Z)$ of large value and $x$ generic. Then the exchange must be done with another $b$.

**Question 9.34.13 (does $Z$ carry the whole defect?).** Let $R = \{\rho_0\}$ with $\rho_0 \ne 0$, and $Z = W_{\rho_0}$. Is every $b \in B^{ac}$ with $\operatorname{dist}(b, h(B))$ finite and not attained of the form $b = \beta(Z) + c$, with $\beta$ a Möbius transform over $K_0$ and $c \in \hat L$? In other words, does $L(Z)$ carry all of the immediate algebraic defect of $L$?

Status: a question of this project from the round 27 research notes, checked by the referee report on them. Corollary 9.44.5 answers it with no.

This statement is not in Lean.

Corollary 9.44.5 answers Question 9.34.13 with no, also for $\lambda^{2n}$ and $p = 2$. An Artin-Schreier root $\theta$ with $\varphi(\theta) = t^pu^gY$ has a finite distance to $h(B)$ that is not attained, and it does not lie in $L^{1/p^\infty} + \hat L$. Whether every immediate algebraic extension of $L$ becomes ramified or trivial over $L(Z)$ stays open (Section 9.44).

The class analysis of Section 9.33 does not settle the algebraic maximality of $h(K_0(Z))$. For $\lambda^{2n}$ the exponents $\varepsilon_n$ of $Z$ have the classes $(1, 1)$ and $(0, 0)$ modulo $2\Gamma_0$ in turn: $\varepsilon_1, \dots, \varepsilon_4$ are $-1 + \sqrt2$, $-8 + 6\sqrt2$, $-49 + 35\sqrt2$ and $-288 + 204\sqrt2$. So the class $0$ recurs among them, and the method of Section 9.33, which needs (H0), does not apply to $h(K_0(Z))$.

### Part E. Products of class series for $p \ge 3$

Remark 9.33.34 names two obstacles to Case B. The first is that Lemma 9.33.27 does not give the distance of a product $W_\rho W_{\rho'}$ to $L_\Delta$. This part removes that obstacle. The second obstacle stays (Remark 9.34.17). Section 9.41 avoids both obstacles and settles Case B (Theorem 9.41.4).

In this part we assume (H0), and $\Delta$ is admissible. For $\rho \in R$ let $n_0(\rho)$ be the least $n$ with $[\delta_n] = \rho$. Since $c_{n_0(\rho)} \ne 0$, the first term of $W_\rho$ gives
$$\nu(W_\rho) = \frac{g_\rho - \delta_{n_0(\rho)}}p \in \Gamma_0.$$
For $\rho, \rho' \in R$ we put
$$A(\rho, \rho') = \nu(W_{\rho'}) + \frac{g_\rho}p = \frac{g_\rho + g_{\rho'} - \delta_{n_0(\rho')}}p.$$

**Lemma 9.34.14 (a sum with one far term).** Let $F' \subseteq \mathbb{M}$ be a subfield, and let $a, b \in \mathbb{M}$. Assume that $d = \operatorname{dist}(a, F')$ is finite and not attained, and that $\operatorname{dist}(b, F') > d$. Then $\operatorname{dist}(a + b, F') = d$, and it is not attained.

Status: elementary. It comes from the round 27 research notes. The first claim is Lemma 9.21.8, part 1.

This statement is not in Lean.

*Proof.* The first claim is Lemma 9.21.8, part 1. Choose $b' \in F'$ with $\nu(b - b') > d$. For $c \in F'$,
$$a + b - c = \big(a - (c - b')\big) + (b - b').$$
The first summand has a value less than $d$, since $c - b' \in F'$ and $d$ is not attained. The second has a value greater than $d$. So $\nu(a + b - c) < d$. $\square$

**Theorem 9.34.15 (products of two class series).** Assume (H0), let $p$ be any prime, and let $\Delta$ be admissible. Let $\rho, \rho' \in R$.

1. If $\rho \ne \rho'$, then $A(\rho, \rho') \ne A(\rho', \rho)$, and
$$\operatorname{dist}(W_\rho W_{\rho'}, L_\Delta) = \min\big(A(\rho, \rho'), A(\rho', \rho)\big).$$
This value lies in $g_\rho/p + \Gamma_0$ or in $g_{\rho'}/p + \Gamma_0$. It is not in $\Delta$, and it is not attained.
2. If $p \ge 3$, then $\operatorname{dist}(W_\rho^2, L_\Delta) = A(\rho, \rho) = \nu(W_\rho) + g_\rho/p$. This value is not in $\Delta$, and it is not attained.
3. In both cases the distance is the least accumulation point of $\operatorname{supp}(W_\rho W_{\rho'})$, with $\rho' = \rho$ in part 2.

Status: a result of this project from the round 27 research notes, checked by the referee report on them. The proof of part 3 is the repair of the report: the notes prove it only for the formal family of exponents.

This statement is not in Lean.

*Proof.* Let $S_N$ be the sum of the terms of $W_{\rho'}$ with $n \le N$, and $T_N = W_{\rho'} - S_N$. Then $S_N \in K_0$, and $\nu(T_N)$ increases to $g_{\rho'}/p$. Let $N \ge n_0(\rho')$.

(1) The product $S_NW_\rho$ is a finite sum of terms $tu^eW_\rho$ with $t \in k^\times$ and pairwise different $e \in \Gamma_0$. By Lemma 9.33.27 the distance of such a term to $L_\Delta$ is $e + g_\rho/p$. These distances are pairwise different. By Lemma 9.21.8, part 1, and induction on the number of terms, $\operatorname{dist}(S_NW_\rho, L_\Delta)$ is the least of them. The least $e$ is $\nu(W_{\rho'})$, so this distance is $A(\rho, \rho')$. It lies in $g_\rho/p + \Gamma_0$. Since $\rho \ne 0$ by (H0), $g_\rho \notin p\Gamma_0$, so $A(\rho, \rho') \in \frac1p\Gamma_0 \setminus \Gamma_0$, and $A(\rho, \rho') \notin \Delta$ by Lemma 9.33.1, part 1. By Lemma 9.21.8, part 3, it is not attained, since $W_\rho W_{\rho'} \in H \subseteq H_\Delta$. The other part satisfies $\operatorname{dist}(T_NW_\rho, L_\Delta) \ge \nu(T_N) + \nu(W_\rho)$, and these numbers increase to $g_{\rho'}/p + \nu(W_\rho) = A(\rho', \rho)$.

The two numbers differ. Indeed $A(\rho, \rho') - A(\rho', \rho) = (\delta_{n_0(\rho)} - \delta_{n_0(\rho')})/p$, and $n_0(\rho) \ne n_0(\rho')$ since $\rho \ne \rho'$. If $A(\rho, \rho') < A(\rho', \rho)$, take $N$ with $\nu(T_N) + \nu(W_\rho) > A(\rho, \rho')$. Then
$$W_\rho W_{\rho'} = S_NW_\rho + T_NW_\rho,$$
and Lemma 9.34.14 gives the distance $A(\rho, \rho')$, not attained. If $A(\rho', \rho) < A(\rho, \rho')$, exchange $\rho$ and $\rho'$.

(2) Put $W = W_\rho$, $g = g_\rho$, and let $S_N$, $T_N$ be as above with $\rho' = \rho$. Then
$$W^2 = S_N^2 + 2S_NT_N + T_N^2, \qquad 2S_NT_N = 2S_NW - 2S_N^2.$$
Here $S_N^2 \in K_0 \subseteq L_\Delta$. Since $p \ge 3$, $2$ is a unit, and part (1) of this proof with $\rho' = \rho$ gives $\operatorname{dist}(2S_NW, L_\Delta) = \nu(W) + g/p$, not in $\Delta$ and not attained. By Lemma 9.21.8, part 2, $S_N^2 + 2S_NT_N$ has the same distance. Also $\nu(T_N^2) = 2\nu(T_N)$ increases to $2g/p$, and $2g/p > \nu(W) + g/p$, since $\nu(W) < g/p$. Take $N$ with $2\nu(T_N) > \nu(W) + g/p$, and apply Lemma 9.34.14.

(3) Let $d$ be the distance of part 1 or part 2. The support of $W_\rho W_{\rho'}$ lies in the set of the formal exponents $(g_\rho - \delta_m)/p + (g_{\rho'} - \delta_n)/p$ with $[\delta_m] = \rho$ and $[\delta_n] = \rho'$. The accumulation points of this set are the numbers $(g_\rho - \delta_m)/p + g_{\rho'}/p$, the numbers $g_\rho/p + (g_{\rho'} - \delta_n)/p$, and $(g_\rho + g_{\rho'})/p$. The least of them is $d$. So no number less than $d$ is an accumulation point of the true support $S = \operatorname{supp}(W_\rho W_{\rho'})$. Assume that $d$ is not an accumulation point of $S$ either. If $S$ had infinitely many points at most $d$, the first $\omega$ of them would increase to an accumulation point at most $d$. So $S$ has only finitely many points at most $d$, and since $d$ is not an accumulation point, there is $b > d$ such that $S$ has only finitely many points below $b$. These points lie in $\Gamma_0$, so the sum $T$ of the terms of $W_\rho W_{\rho'}$ at these points lies in $K_0$. Then $\nu(W_\rho W_{\rho'} - T) \ge b > d$, against $\operatorname{dist}(W_\rho W_{\rho'}, L_\Delta) = d$. So $d$ is the least accumulation point of $S$. $\square$

So the distance of a product is its first accumulation point, as for one class series in Lemma 9.33.27. For $p = 2$ the proof of part 2 fails, since the cross term $2S_NT_N$ vanishes. Section 9.33 does not need part 2 for $p = 2$, because there every $c$ has a $Y$-degree at most $1$.

**Example 9.34.16 (the six products for $p = 3$).** Let $p = 3$, $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt3$ with the basis $1, \sqrt3$, $\delta_n = (7 - 4\sqrt3)^n$ and $c_n = 1$, as in Example 9.33.15. Write $(a, b)$ for $a + b\sqrt3$, and for its class modulo $3\Gamma_0$. The classes of $\delta_1, \delta_2, \delta_3$ are $(1, 2)$, $(1, 1)$ and $(1, 0)$, and they repeat with period $3$. So $R = \{(1, 0), (1, 1), (1, 2)\}$, (H0) holds, and $n_0 = 3, 2, 1$ for these three classes, with $g_\rho = 1$, $1 + \sqrt3$ and $1 + 2\sqrt3$. Then
$$3\nu(W_{(1,0)}) = (-1350, 780), \qquad 3\nu(W_{(1,1)}) = (-96, 57), \qquad 3\nu(W_{(1,2)}) = (-6, 6).$$
By Theorem 9.34.15, $3\operatorname{dist}(W_\rho W_{\rho'}, L_\Delta)$ has the following values:

| $\rho$ | $\rho'$ | $3\operatorname{dist}(W_\rho W_{\rho'}, L_\Delta)$ |
|---|---|---|
| $(1, 0)$ | $(1, 0)$ | $(-1349, 780)$ |
| $(1, 0)$ | $(1, 1)$ | $(-95, 57)$ |
| $(1, 0)$ | $(1, 2)$ | $(-5, 6)$ |
| $(1, 1)$ | $(1, 1)$ | $(-95, 58)$ |
| $(1, 1)$ | $(1, 2)$ | $(-5, 7)$ |
| $(1, 2)$ | $(1, 2)$ | $(-5, 8)$ |

None of these values lies in $\Gamma_0$, since the first coordinates are not divisible by $3$. For the pair $((1, 0), (1, 1))$ the two candidates of part 1 are close: $3A((1,0),(1,1)) = (-95, 57)$ and $3A((1,1),(1,0)) = (-1349, 781)$. Their difference is $-1254 + 724\sqrt3$, which is positive, since $724^2 \cdot 3 = 1572528 > 1572516 = 1254^2$ (Exercise 7).

Status: a result of this project from the round 27 research notes, checked by the referee report on them. The values were computed exactly by computer in the notes and recomputed exactly in the report.

This statement is not in Lean.

*Proof.* We have $\delta_1 = (7, -4)$, $\delta_2 = (97, -56)$ and $\delta_3 = (1351, -780)$. Modulo $3$ these are $(1, 2)$, $(1, 1)$ and $(1, 0)$. Multiplication by $7 - 4\sqrt3$ acts on classes modulo $3\Gamma_0$ as $(a, b) \mapsto (7a - 12b, 7b - 4a) \equiv (a, b - a)$, so the classes repeat with period $3$. The values $3\nu(W_\rho) = g_\rho - \delta_{n_0(\rho)}$ follow. The table is $3A(\rho, \rho') = 3\nu(W_{\rho'}) + g_\rho$, minimized over the two orders. $\square$

**Remark 9.34.17 (what remains of Case B).** Let $p \ge 3$ and let $c \in L_\Delta$ have $Y$-degree $2$. By (33.6), a component $x_\sigma$ of $c^{1/p}$ is a sum of terms of two kinds: terms $nu^eW_\rho$ from $Y^1$, with $\sigma = \tau - \rho$, and terms $n'u^{e'}W_{\rho_1}W_{\rho_2}$ from $Y^2$, with $\sigma = \tau' - \rho_1 - \rho_2$. Lemma 9.33.27 and Theorem 9.34.15 give the distance of each term. For the sequence of Example 9.34.16 every coset $\sigma$ is reached by terms of both kinds. For example $\sigma = (0, 1)$ is reached from $(\tau, \rho) = ((1, 0), (1, 2))$ and from $(\tau', \rho_1, \rho_2) = ((2, 0), (1, 0), (1, 2))$. The distances of terms of both kinds can lie in the same coset of $\Delta$ and be equal, since they depend on the values $\nu(a_{\tau,l})$ of the coefficients in (33.5), and these are free. When the two smallest distances in $x_\sigma$ are equal, Lemma 9.21.8, part 1, does not apply, and a cancellation that lowers the distance is not excluded. Such a cancellation could produce an immediate extension. So Case B is reduced to these ties, to $Y$-degree at least $3$, and to (T). All three are open. When no ties occur, we expect the argument of Theorem 9.33.28 to go through with Theorem 9.34.15 in place of Lemma 9.33.27. This is a heuristic, and we do not use it.

Status: a result of this project from the round 27 research notes, checked by the referee report on them. The cases it names were open here. Section 9.41 settles Case B under (H0) and (H2) without comparing these ties (Theorem 9.41.4 and Example 9.41.6).

This statement is not in Lean.

### Part F. The class $0$ and a condition on additive relations

Proposition 9.33.42 treats $R = \{0\}$ when the sequence has a finite depth in the powers of $p$. Its proof uses the depth at one place only: to show that $\delta_n/p$ is not a short sum of later terms of the sequence. We make this the hypothesis.

**Definition 9.34.18 (the condition (NR)).** Let $R = \{0\}$. The sequence $(\delta_n)$ satisfies *(NR)* if for every integer $D \ge 1$ there are infinitely many $n$ such that $\delta_n/p$ is not a sum of between $1$ and $D$ terms of the sequence $(\delta_m)$, with repetition allowed.

Status: a definition of this project from the round 27 research notes.

Lean: `Singularity.T5ConditionNR.ConditionNR` (tamnd/singularity-lean#1032), with `Singularity.T5ConditionNR.IsShortSum` for a sum of between $1$ and $D$ terms. In Lean the sequence is a map `δ : ℕ → ℝ`, and the Lean index $n$ is the index $n + 1$ of the handbook.

**Theorem 9.34.19 (the class $0$ under (NR)).** Let $R = \{0\}$, normalize so that every $\delta_n$ lies in $p\Gamma_0$, and put $Z = Y^{1/p} = \sum_nc_n^{1/p}u^{-\delta_n/p} \in H$.

1. Assume (NR). Then $\nu(Z - c) \le 0$ for every $c \in \hat L$. So $Z$ is not in the completion of $L$, and $L(Z)/L$ is a proper immediate purely inseparable extension that is not in the completion. Regime (A) for $B$ is not empty. Its members include the elements $z = \mu Z + x$, where $\mu \in K_0$ is a monomial with $\nu(\mu Z) > 0$, and $x \in u^{Ng_1}k[[u^{g_1}]]$ with $Ng_1 > \nu(\mu)$ is transcendental over $B(Z)$. For them $\operatorname{dist}(z, B) = \nu(\mu)$.
2. If the $p$-depth of Proposition 9.33.42 is finite, then (NR) holds.
3. Let $\Gamma_0$ lie in a real quadratic field $\mathbb{Q}(\sqrt d)$, and let $s$ be the nontrivial automorphism of $\mathbb{Q}(\sqrt d)$. Let $\delta_n = \kappa\beta^n$ with $\kappa, \beta \in \mathbb{Q}(\sqrt d)$, $0 < \beta < 1$ and $s(\beta) \ge 1$. Then $\delta_n/p$ is never a sum of terms of the sequence. In particular (NR) holds.

Status: a result of this project from the round 27 research notes, checked by the referee report on them. Part 1 contains Proposition 9.33.42 by part 2. In part 3 the notes also assume $s(\kappa) > 0$. The report shows that this is not needed (remark S1 of the report).

This statement is not in Lean. Only parts of it are in Lean. Part 3 is `Singularity.T5RegimeANonempty.not_isSumOfTerms_of_conj` (tamnd/singularity-lean#1046). In Lean $\kappa$ and $\beta$ lie in $\mathbb{Z}[\sqrt d]$ with $d \ge 0$, the map $\mathbb{Z}[\sqrt d] \to \mathbb{R}$ is injective, $\kappa \ne 0$, $(\delta_n)$ is an exponent sequence (`IsExponentSeq`), $p > 1$, and the Lean index $n$ is the index $n + 1$ of the handbook. The sentence that (NR) holds follows with `Singularity.T5ConditionNR.conditionNR_of_infinite` (tamnd/singularity-lean#1032), but it is not one theorem in Lean. The conclusion of part 2 is in Lean without the hypothesis on the depth, as Theorem 9.37.16: `Singularity.T5ConditionNR.conditionNR_of_recurringEqZero` (tamnd/singularity-lean#1032), for $\Gamma_0$ free of finite rank. The first two claims of part 1 are in Lean without (NR) and without the normalization, for $\Gamma_0$ with a finite basis: `Singularity.T5HenselInClosure.corollary_9_37_17'` (tamnd/singularity-lean#1051) gives $\nu(Z - c) \le 0$ for every $c \in \hat L$, and $Z \notin \hat L$. `Singularity.T5HenselInClosure.corollary_9_37_17_series'` adds $Z^p = Y$ and $[L(Z) : L] = p$, with $c_n = a_n^p$. For the members, `Singularity.T5RegimeANonempty.regimeA_members` (tamnd/singularity-lean#1046) gives $\operatorname{dist}(z, F) = \nu(\mu)$ for every field $F \supseteq K_0$ in which no $c$ has $\nu(Z - c) > 0$, for example $F = B$. The immediacy of $L(Z)/L$, the existence of $x$ and the claim that the elements $z$ are members of regime (A) are not in Lean.

*Proof.* (1) We follow the proof of Proposition 9.33.42. Suppose that some $c \in \hat L$ has $\nu(Z - c) > 0$. Since $\hat L$ is the closure of $B$ (Lemma 3.57.1) and $K_0[Y]$ is dense in $B$ (Lemma 9.33.6, part 3), there is $P = \sum_{j \le d}a_jY^j$ with $a_j \in K_0$, $d \ge 1$ and $\nu(Z - P) > 0$. Then $P$ has the coefficient $c_n^{1/p} \ne 0$ at $-\delta_n/p$ for every $n$. Let $N'$ be the infinite set of $n$ that (NR) gives for $D = d$. For $n \in N'$,
$$-\frac{\delta_n}p = h - (\delta_{m_1} + \cdots + \delta_{m_j})$$
with $h \in \operatorname{supp}(a_j)$ and indices $m_i = m_i(n)$. As in that proof, only finitely many pairs $(j, h)$ occur, and one of them serves an infinite subset $N''$ of $N'$. The pair cannot have $j = 0$, since the numbers $\delta_n$ are pairwise different. Pass to a further infinite subset on which each $m_i(n)$ is constant or tends to infinity, and let $T$ be the set of $i$ with $m_i(n) \to \infty$. The limit $n \to \infty$ gives $h = C$, where $C$ is the sum of the constant terms. So
$$\frac{\delta_n}p = \sum_{i \in T}\delta_{m_i(n)}$$
for infinitely many $n \in N'$. Here $T$ is not empty, since $\delta_n \ne 0$, and $|T| \le j \le d$. This contradicts the choice of $N'$. So $\nu(Z - c) \le 0$ for every $c \in \hat L$, and $Z \notin \hat L$. By Proposition 9.33.30, $L(Z)/L$ is immediate and purely inseparable, and it is proper since $Z \notin L$. For the members, the last paragraph of the proof of Proposition 9.33.42 applies word for word: the partial sums of $\mu Z$ have no limit in $h(B)$, so $\operatorname{dist}(\mu Z, h(B)) = \nu(\mu)$, and it is not attained. The rest is the proof of Corollary 9.33.41, part 2, with $\Lambda' = \nu(\mu)$.

(2) Let $a$ be the depth, and let $N'$ be the infinite set of $n$ with $\delta_n \notin p^{a+1}\Gamma_0$. In a relation $\delta_n/p = \sum_i\delta_{m_i}$ all terms are positive, so $\delta_{m_i} < \delta_n$, and $m_i > n$ since the sequence decreases. For large $n$ every $\delta_m$ with $m > n$ lies in $p^a\Gamma_0$. So for large $n \in N'$ the sum lies in $p^a\Gamma_0$, while $\delta_n/p$ does not. So (NR) holds for every $D$.

(3) Assume $\delta_n/p = \sum_{i=1}^j\delta_{m_i}$ with $j \ge 1$. As in (2), $m_i > n$ for every $i$. The map $s$ is $\mathbb{Q}$-linear and multiplicative. Apply it, and divide by $s(\kappa)$, which is not $0$ since $\kappa \ne 0$:
$$\frac{s(\beta)^n}p = \sum_{i=1}^js(\beta)^{m_i} \ge s(\beta)^{n+1} \ge s(\beta)^n > \frac{s(\beta)^n}p.$$
Here we use $s(\beta) \ge 1$. This is a contradiction. $\square$

**Remark 9.34.20 (positive conjugates).** In part 3 of Theorem 9.34.19 the hypothesis $s(\beta) \ge 1$ is the same as $s(\beta) > 0$. Indeed the $\mathbb{Z}$-module spanned by the numbers $\kappa\beta^n$ lies in $\Gamma_0$, so it is finitely generated, and it is stable under multiplication by $\beta$. So $\beta$ is an algebraic integer. It is not rational, since $0 < \beta < 1$. So its norm $\beta s(\beta)$ is a nonzero integer, and $|s(\beta)| \ge 1/\beta > 1$. So part 3 covers every geometric sequence in a real quadratic field whose ratio has a positive conjugate. It does not cover $\delta_n = 2\lambda^n$, since $s(\lambda) = -\sqrt2 - 1 < 0$. That sequence has depth $1$ (Example 9.33.43), so part 2 covers it. This section leaves open the case where (NR) fails: for some $D$ and all but finitely many $n$, $\delta_n/p$ is a sum of at most $D$ later terms. Theorem 9.37.16 shows that this case does not occur, so $Z$ is never in the completion of $L$ when $R = \{0\}$ (Corollary 9.37.17).

Status: a result of this project from the referee report on the round 27 research notes.

This statement is not in Lean.

**Example 9.34.21 (a base of infinite depth).** Let $p = 2$, $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$, $c_n \in k^\times$, and
$$\delta_n = (6 - 4\sqrt2)^n = 2^n(3 - 2\sqrt2)^n = (2\lambda^2)^n.$$
Then $0 < 6 - 4\sqrt2 < 1$, and $\delta_n \in 2^n\Gamma_0 \setminus 2^{n+1}\Gamma_0$ (Exercise 9). So $R = \{0\}$, and the $2$-depth is infinite: Proposition 9.33.42 does not apply. But $s(6 - 4\sqrt2) = 6 + 4\sqrt2 > 1$, so Theorem 9.34.19, part 3, gives (NR), and part 1 gives members $z = \mu Z + x$ of regime (A) for $B$, with $Z^2 = Y$. The fields of these members have M and $\tau(F) = 1$ by Theorem 9.34.4, and they realize the inseparable case of Proposition 9.8.22 by Proposition 9.34.6. Theorem 9.34.9 applies here with $a_0 = 1$ and $a_1 = 0$.

Status: a result of this project from the round 27 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* $(6 - 4\sqrt2)(6 + 4\sqrt2) = 4$, so $6 - 4\sqrt2 = 4/(6 + 4\sqrt2) < 1$. The rest is Exercise 9 and the theorems cited. $\square$

The computer check of the notes finds no relation $\delta_n/2 = \delta_{m_1} + \cdots + \delta_{m_j}$ with $1 \le j \le 4$, $n \le 12$ and $m_i \le 14$ for this sequence. Part 3 of Theorem 9.34.19 proves that there is none at all.

The bases with $0 \in R$ and $|R| \ge 2$ have no new result here. Remark 9.33.35 stands. The exchange of Theorem 9.34.9 extends formally: if $z = \mu W_0 + w$, then $z^p = \mu^pY_0 + w^p$. But $Y_0$ is not in $K_0(Y)$ in general. It would be if $Y_0$ were a Möbius transform of $Y$ over $K_0$, and (AI) excludes this. So $K_0(Y, z) \ne K_0(z, w^p)$ in general, and the exchange does not apply as stated. This paragraph is a heuristic, and we do not use it. For the sequences without (SEP) and $p = 2$, Theorem 9.33.29 still holds, since it needs only (H0) and (H2), but the Artin-Schreier half needs (SEP). Both cases stay open.

### Part G. The state of the route

**Remark 9.34.22 (what this route now covers).** Consider the fields built on one approximation type over $K_0$ of the form $Y = \sum_nc_nu^{-\delta_n}$.

1. Let $p = 2$. Every datum of Hahn type outside regime (A) for $B$ lies in cell 3 and has M (Corollary 9.33.53). Regime (A) is empty over the bases with (H0), (H2) and (SEP) (Corollary 9.33.41, part 1). Over the bases with one recurring class $\rho_0 \ne 0$, and over the bases with $R = \{0\}$ and (NR), regime (A) is not empty. Each member that is algebraic over $L_\emptyset(Y)$ has M (Theorem 9.34.4). Each member $z = b + w$ with $b = \mu Z$, or $b$ a Möbius transform of $Z$ over $K_0$, that satisfies (a) and (b) of Theorem 9.34.9 and $Y \notin \operatorname{cl}(t_2)$ has M (Theorem 9.34.9 and Remark 9.34.10). This includes every explicit member that we know, and the members with $\tau(F) = 2$ of Theorem 9.34.8.
2. Let $p$ be any prime. Lemma 9.34.1, Proposition 9.34.2, Theorem 9.34.4 and Theorem 9.34.9 hold for every $p$. That the data outside regime (A) lie in cell 3 and have M is proved only for $p = 2$. For $p \ge 3$ it would follow from Theorem 9.33.52 and Corollary 9.33.53 for every $p$, which Remark 9.33.55 expects but does not prove. We do not use it. Regime (A) for $p \ge 3$ over the bases with (H1'), (H2) and (SEP) reduces to Case B (Remark 9.34.17) and (T). Section 9.41 settles Case B without (T), so this regime (A) is empty for every $p$ (Corollary 9.41.5, part 4).
3. Open on this route: the members of regime (A) over one-class bases that the theorems above do not cover (Question 9.34.13, and the failure of (b)); the bases with $0 \in R$ and $|R| \ge 2$; the sequences without (SEP); and for $p \ge 3$ the ties of Case B, the $Y$-degree at least $3$, (T), and Part G of Section 9.33. Section 9.39 proves Part G for every $p$, and Section 9.41 settles Case B under (H0) and (H2) (Theorem 9.41.4). Section 9.57 decides the bases with $0 \in R$ and $|R| \ge 2$ and the sequences without (SEP) under the condition (GEN) on the coefficients (Corollary 9.57.5).

No field built on one approximation type over $K_0$ of this form is known to lie in (O2), and every explicit member of regime (A) that we know gives a field with M. By itself this route cannot prove that (O2) is empty, because the data of T5-R need not come from one Hahn series $Y$ with $t_1 = \varphi(Y)$. Section 9.37 shows that every field of (O2) comes from such a series up to two differences (Theorem 9.37.7 and Remark 9.37.8).

Status: a result of this project from the round 27 research notes, checked by the referee report on them, with the repairs of the report. It collects the results above and proves nothing new. Part 2 for $p \ge 3$ is a heuristic.

This statement is not in Lean.

**Remark 9.34.23 (what the route says about T5-R).** By Theorem 9.11.17, T5-R holds in cell 4 if and only if M holds on the three classes (O2), (O1-K) and (O1-W). On (O2), M fails by definition (Remark 9.19.1). So the (O2) part of this statement is the statement that (O2) is empty. The results of this section act only on the (O2) part, and on fields with $\tau(F) = 1$ that are not in (O) at all (Theorem 9.34.4). They say nothing on (O1-K) and (O1-W). No field of (O2) is known. FIN (Section 9.15), statement (b) of Corollary 9.19.6, the emptiness of (O2), and Target T5 stay open.

Status: a result of this project from the referee report on the round 27 research notes.

This statement is not in Lean.

### What stays open

1. Question 9.34.13: does $L(Z)$ carry all of the immediate algebraic defect of $L$ over a one-class base? Corollary 9.44.5 answers it with no. Also the members $z = \mu Z + w$ for which condition (b) of Theorem 9.34.9 fails.
2. The cell of the fields of this section, in particular of the fields with $\tau(F) = 2$ of Theorem 9.34.8. A field of cell 4 among them would answer Question 9.8.26 with yes (Remark 9.34.12). Section 9.61 puts the fields of Proposition 9.34.6 (Corollary 9.61.4) and of Theorem 9.34.8 (Corollary 9.61.12, part 1) in cell 3. For the other members of Theorem 9.34.9 the cell stays open.
3. Members of regime (A) with $\tau(F) = 2$ when $k$ is the algebraic closure of $\mathbb{F}_p$. Lemma 9.8.13 says nothing there, and we know no such member.
4. The bases with $0 \in R$ and $|R| \ge 2$ (Remark 9.33.35), and the sequences without (SEP). The bases with $R = \{0\}$ where (NR) fails do not exist (Theorem 9.37.16). Under the condition (GEN) on the coefficients regime (A) is empty over them (Corollary 9.57.5), and for the bases of Theorem 9.57.7 it is not empty.
5. For $p \ge 3$: the ties of Case B (Remark 9.34.17), the $Y$-degree at least $3$, the hypothesis (T), and Part G of Section 9.33 (Remark 9.33.55). Section 9.39 proves Part G, and Section 9.41 settles Case B under (H0) and (H2), in every $Y$-degree and without (T) (Theorem 9.41.4).
6. FIN, statement (b) of Corollary 9.19.6, M on (O2), (O1-K) and (O1-W) (Remark 9.34.23), and Target T5.

### Exercises

1. Let $Z^p = u^gY$, $\mu \in K_0^\times$, $x \in L_\emptyset$ and $z = \mu Z + x$. Show that $(t_2 - x)^p = t_1 + (1 + \mu^pu^g)Y$ in characteristic $p$. Deduce that $Y \in K_0(t_1, t_2, x)$ when $1 + \mu^pu^g \ne 0$. *Hint:* expand $(Y + \mu Z)^p$ and use $t_1 = Y^p - Y$.
2. Let $R = \{0\}$, $g = 0$ and $\mu = -1$. Show that $1 + \mu^p = 0$ for every $p$. Assume $\nu(Z - c) \le 0$ for every $c \in \hat L$. Show that no $x \in L_\emptyset$ makes $(Y, -Z + x)$ a datum of Hahn type. *Hint:* $\nu(z) > 0$ would give $\nu(Z - x) > 0$, and $x \in \hat L$.
3. In the proof of Proposition 9.34.6, let $f(X) = X^p + \mu u^gX + u^g(x - t_2)$. Show that $f(Z) = 0$ and that $f'(X) = \mu u^g \ne 0$, so $Z$ is separable over $L_{t_2}$. *Hint:* $Z^p = u^gY = u^g(t_2 - x - \mu Z)$.
4. Let $\varepsilon_n = (1 - \lambda^{2n})/2$. Show that $\varepsilon_1 = -1 + \sqrt2$, $\varepsilon_2 = -8 + 6\sqrt2$ and $\varepsilon_3 = -49 + 35\sqrt2$, that each $\varepsilon_n$ lies in $\mathbb{Z} + \mathbb{Z}\sqrt2$, and that $\frac12 - \varepsilon_n = \lambda^{2n}/2$. *Hint:* $\lambda^2 = 3 - 2\sqrt2$ has an odd rational part and an even coefficient of $\sqrt2$, and so do its powers.
5. Let $e_n = 1 - \lambda^n$. Show that $e_1 = 2 - \sqrt2 > \frac12$, that $e_n$ increases strictly to $1$, and that $\{e_n\}$ and $\{\varepsilon_n\}$ are disjoint. *Hint:* every $\varepsilon_n$ is less than $\frac12$.
6. Let $b = (\alpha Z + \beta)/(\gamma Z + \delta)$ with $Z^p = a_0Y + a_1$ and $\alpha\delta - \beta\gamma \ne 0$. Show that $b^p$ is a Möbius transform of $Y$ over $K_0$ with the determinant $a_0(\alpha\delta - \beta\gamma)^p$. *Hint:* $b^p = (\alpha^pZ^p + \beta^p)/(\gamma^pZ^p + \delta^p)$.
7. Check the inequality $-1254 + 724\sqrt3 > 0$ of Example 9.34.16 by exact integer arithmetic. *Hint:* compare $724^2 \cdot 3$ with $1254^2$.
8. Show that $s(\lambda) < 0$, so that Theorem 9.34.19, part 3, does not apply to $2\lambda^n$, and that $2\lambda^n$ has $2$-depth $1$. *Hint:* Example 9.33.43.
9. Show that $(6 - 4\sqrt2)^n \in 2^n\Gamma_0 \setminus 2^{n+1}\Gamma_0$ for $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$. *Hint:* $(A + B\sqrt2)(3 - 2\sqrt2)$ has the rational part $3A - 4B$, which has the parity of $A$.
10. In the proof of Theorem 9.34.4, part 2, show that $Q \ne 0$ needs $t_2$ to be transcendental over $L_\emptyset$, and not only over $K_0$. *Hint:* the coefficients of $P$ lie in $L_\emptyset$.

### What this section does not prove

1. It gives no field of cell 4 and no field of (O2), and it does not decide the cell of any field it treats. Section 9.61 puts the fields of Proposition 9.34.6 and Theorem 9.34.8 in cell 3 (Corollaries 9.61.4 and 9.61.12).
2. It does not prove that (O2) is empty, and it says nothing on (O1-K) and (O1-W).
3. It does not prove that every member of regime (A) has M. Question 9.34.13 and the members where condition (b) fails stay open.
4. It does not settle Case B for $p \ge 3$. Theorem 9.34.15 removes only the first of the two obstacles of Remark 9.33.34. Section 9.41 settles Case B (Theorem 9.41.4).
5. It does not prove Part G of Section 9.33 for $p \ge 3$.
6. It does not answer Question 9.8.24 when $\eta \in L_u(\eta)^p(x)$ (Corollary 9.10.10, part 4).
7. The computer checks of the values in Examples 9.34.16 and 9.34.21 prove nothing beyond these values.

### The next step

The first task is Question 9.34.13 for $\delta_n = \lambda^{2n}$ and $p = 2$: does $L(Z)$ carry all of the immediate algebraic defect of $L$? Corollary 9.44.5 answers it with no. A yes would cover every member of regime (A) over this base by Theorems 9.34.4 and 9.34.9, up to the failure of (b). The second task is the cell of the fields of Theorem 9.34.8, which bears on Question 9.8.26. Corollary 9.61.12, part 1, settles it: these fields lie in cell 3. The third is the ties of Case B for the sequence of Example 9.34.16, starting with $c = u^gY^2 + n^3u^{g'}Y$. Section 9.41 settles Case B without these ties (Theorem 9.41.4). The fourth is a base with $0 \in R$ and $|R| \ge 2$, starting with an example where (AI) can be proved.

### Status

- Lemma 9.34.1 to Proposition 9.34.19, Example 9.34.21 and Remark 9.34.22 are results of this project from the round 27 research notes, checked by the referee report on them. Several of them carry repairs of the report, named in their Status lines.
- Remark 9.34.20 and Remark 9.34.23 are results of this project from the referee report on the round 27 research notes. So are the bound $\lambda_1 \le 0$ in Lemma 9.34.1 and the proof of Theorem 9.34.15, part 3.
- Question 9.34.13 was open here. Corollary 9.44.5 answers it with no. Remark 9.34.17 names open cases, and Part G of Section 9.33 for $p \ge 3$ is a heuristic.
- Definition 9.34.18 is in Lean (tamnd/singularity-lean#1032). Part 3 of Theorem 9.34.19 is in Lean (tamnd/singularity-lean#1046). The conclusion of its part 2 and the first two claims of its part 1 are in Lean without the hypothesis on the depth and without (NR) (tamnd/singularity-lean#1032 and #1051). The Lean lines give the details. None of the other statements of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The pseudo Cauchy sequences, their types and the immediate extensions they give are Kaplansky's [Kap42], in the form of Section 3.58. The closure operator, the invariant $\tau$ and the coefficient lemma are from Section 9.8, and the reduction of cell 4 to the class (O) is from Section 9.10. The Frobenius exchange $K_0(Y, z) = K_0(z, w^p)$ and the condition (NR) are new in this project. The Hahn series fields $k((u^{\Gamma_0}))$ are standard.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: pseudo Cauchy sequences of transcendental and algebraic type and the immediate extensions they define (through Lemma 3.58.4 and Theorem 3.58.7), and the completeness and algebraic closedness of $\mathbb{M}$.
