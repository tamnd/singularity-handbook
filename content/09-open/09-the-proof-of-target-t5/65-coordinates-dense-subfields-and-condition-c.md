---
title: "Coordinates, dense subfields and condition (C)"
nodes: []
sources: [Kuh10, Mat, KT18]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Coordinates, dense subfields and condition (C)

Section 9.62 found two routes to M on the part of (O1-bi) where a derivation is not continuous. The first route is a dense subfield of transcendence degree $m + 1$ that separably generates $F$ (Theorem 9.62.10). The second route is the dense purely inseparable step from $P_i$ to $F$ (Remark 9.62.2 and Proposition 9.62.11). Section 9.62 also left a third possibility open: condition (C) for coordinates other than $x$ (Lemma 9.62.3 and Theorem 9.62.12, part 2). Lemma 9.62.3 excludes (C) in other coordinates only at full $p$-degree, and it says nothing where a derivation is not continuous.

This section closes the first and the third possibility on all of (O). The main tool is an étale exchange in several variables. It is the multivariable form of Theorem 9.10.3. If $n + 1$ elements of a complete field form a $p$-basis, then the field is finite and separable over the closure of the field that they generate. With this tool, condition (C) becomes a property of $F$ alone. It does not depend on the coordinates, and it has six equivalent forms. One of these forms is the existence of a dense subfield of transcendence degree $m + 1$.

We prove five main facts.

1. Let $(\zeta, \nu)$ be an analytically bounded system with $n + 1$ elements, and let $b$ be a $p$-basis of $\Omega = \hat L$ with $n + 1$ elements. Then $\Omega$ is finite and separable over the closure of $k(b)$ (Lemma 9.65.1 and Theorem 9.65.2). This contains Theorem 9.10.3, part 3.
2. On the data of T5-R, if $F$ lies in the closure of $k(y, V)$ for any coordinates $y$ whose values form a basis of $\Gamma$, then (C) holds for the coordinates $x$ (Theorem 9.65.3). So (C) does not depend on the coordinates, and it has six equivalent forms (Corollary 9.65.4). Theorem 9.65.3 needs no hypothesis on the $p$-degree, so it strengthens Lemma 9.62.3.
3. On a field of (O), no dense subfield has transcendence degree at most $m + 1$, and (C) fails for all coordinates (Corollary 9.65.7). So the case $s \ge 1$ of Proposition 9.62.4, part 1, never occurs on (O), and the route of Theorem 9.62.10 is empty on (O). For $m = 2$ the question (D3) of Section 9.62 has the answer yes exactly when (O1-bi, disc) is empty. The test base of Proposition 9.62.13 is not dense (Proposition 9.65.9).
4. Parts 1 to 5 of Proposition 9.62.6 hold on all of (O), without the hypothesis of full $p$-degree (Proposition 9.65.11). At full $p$-degree a positive answer to Question 3.45.16 gives no route (Corollary 9.72.4). At deficient $p$-degree the only route that is left in the handbook is Question 3.45.16 on (O1-bi, disc), through M($P_i$) (Proposition 9.62.11).
5. Hypothesis 3.57.7 holds by Theorem 4.1.2, part 1. So Theorem 3.57.8, part 3, and Corollary 3.57.11, part 2, are unconditional (Section 3.57).

The negative results of facts 2 to 4 rest on Theorem 4.1.2, part 1, and on Section 9.10, through Corollary 9.10.10, part 1. Facts 1 and the first two parts of Theorem 9.65.3 do not use Theorem 4.1.2.

The section has five parts. Part A proves the étale exchange in several variables. Part B shows that (C) does not depend on the coordinates. Part C treats the fields without (C), and so the fields of (O). Part D treats the henselization class and the routes on (O). Part E records the proof of Hypothesis 3.57.7.

The section proves no case of M on (O). It does not prove (N2), and it does not decide whether (O1-bi, disc) is empty.

### Setting

In Part A we use the Setting of Section 3.52 and of Section 3.57. So $k$ is algebraically closed of characteristic $p > 0$, as in the rest of this chapter. The proofs of Part A use only that $k$ is perfect, except where they cite Lemma 3.57.4. Let $n \ge 0$, let $\zeta = (\zeta_0, \dots, \zeta_n)$ be algebraically independent over $k$, let $E = k(\zeta)$ with a valuation $\nu$ of rank one that is trivial on $k$, let $L$ be a henselization of $E$, and let $\Omega = \hat L = \hat E$. Let $(\zeta, \nu)$ be analytically bounded with a bound $C$ (Definition 3.52.3), and let $\hat\partial^{[\alpha]}$ be the continuous Hasse derivatives of Lemma 3.52.4. We write $D_j = \hat\partial^{[e_j]}$ for $0 \le j \le n$. For a subfield $A \subseteq \Omega$ we write $\bar A$ for its closure in $\Omega$.

In Parts B to D we use the data of T5-R and the notation of Sections 9.8, 9.10, 9.11 and 9.62. So $(x, t_1, t_2)$ are data of Target T5 with $\lambda_2 < \infty$, $K_0 = k(x)$, $E = K_0(t_1)$, $F = K_0(t_1, t_2)$, $\Gamma = \nu(F^\times)$, and $m \ge 2$. Closures of subfields of $\hat F$ are taken in $\hat F$, and $\operatorname{cl}(S)$ and $L_u$ are as in Definition 9.8.1. Condition (C) at $V \in \hat F$ means $F \subseteq L_V$. *Coordinates* of $F$ are elements $y = (y_1, \dots, y_m)$ of $\hat F$ whose values form a basis of $\Gamma$. We say that (C) holds for the coordinates $y$ if $F$ lies in the closure of $k(y, V)$ for some $V \in \hat F$. So (C) for the coordinates $x$ is (C). As in Section 9.62, $\mathcal H(F)$ is the set of fields $E'$ with $k \subseteq E' \subseteq F$ and $F \subseteq E'^h$, and $P_1 = K_0(t_1^p, t_2)$ and $P_2 = K_0(t_1, t_2^p)$. The ladder fields $P_{i, n}$ are those of Section 9.72.

A field $E'$ is *dense* in $F$ if $F$ lies in the closure of $E'$ (Definition 3.45.4). In rank one this means that each element of $F$ is a limit of elements of $E'$ (Lemma 3.45.5, part 4).

### Part A. The étale exchange in several variables

Theorem 9.10.3 exchanges one generator: under its hypotheses the closure of $k(x, V)$ is finite and separable over the closure of $k(x, \ell)$. We need to exchange all generators at once, because other coordinates $y$ move the $x$ part too. The idea is the same. A $p$-basis has an invertible Jacobian matrix with respect to the continuous derivations $D_j$, and a Newton iteration with this matrix moves $\zeta$ to a point $\zeta^*$ that satisfies algebraic equations over $k(b)$ with an invertible Jacobian.

**Lemma 9.65.1 (the continuous derivations and the $p$-basis).**

1. Each $D_j$ is a derivation of $\Omega$ over $k$. We have $D_j\zeta_i = 1$ if $i = j$ and $0$ otherwise, $\nu(D_jy) \ge \nu(y) - C_j$ for each $y \in \Omega$, and $D_j$ vanishes on $\Omega^p$.
2. $\Omega = \Omega^p(\zeta)$, and $\zeta$ is a $p$-basis of $\Omega$. So $[\Omega : \Omega^p] = p^{n+1}$.
3. Let $b = (b_0, \dots, b_n) \in \Omega^{n+1}$ with $\Omega = \Omega^p(b)$. Then the matrix $J = (D_jb_i)_{0 \le i, j \le n}$ is invertible.

Status: elementary, from Section 3.52. We give the proof, and we do not claim that it is new. It does not use Theorem 4.1.2.

This statement is not in Lean.

*Proof.* (1) By Lemma 3.52.4, part 2, $D_j$ is $k$-linear, it satisfies the product rule, and $\nu(D_jy) \ge \nu(y) - C \cdot e_j = \nu(y) - C_j$. On $E$ it is $\partial^{[e_j]}$, which is a derivation with $\partial^{[e_j]}\zeta_i = 1$ if $i = j$ and $0$ otherwise (Setting of Section 3.52). For each $y$ we get $D_j(y^p) = py^{p-1}D_jy = 0$.

(2) The Frobenius map is a bijection from $\Omega$ onto $\Omega^p$ with $\nu(b^p - c^p) = p\nu(b - c)$. So it maps Cauchy sequences to Cauchy sequences in both directions, and $\Omega^p$ is complete. The field $\Omega^p(\zeta)$ is a finite dimensional vector space over the complete field $\Omega^p$, so it is complete, and it is closed in $\Omega$. It contains $k = k^p$ and $\zeta$, so it contains $E$, which is dense in $\Omega$. So $\Omega^p(\zeta) = \Omega$. For $p$-independence, fix $j$. The kernel of $D_j$ is a subfield of $\Omega$. It contains $\Omega^p$ and $\zeta_i$ for $i \ne j$, so it contains $\Omega^p(\zeta_i : i \ne j)$. It does not contain $\zeta_j$, because $D_j\zeta_j = 1$. So no $\zeta_j$ lies in the field that $\Omega^p$ and the other $\zeta_i$ generate, and $\zeta$ is $p$-independent.

(3) Let $c \in \Omega^{n+1}$ with $Jc = 0$, and put $D = \sum_jc_jD_j$. This is a derivation of $\Omega$. It vanishes on $\Omega^p$, and $Db_i = \sum_jc_jD_jb_i = (Jc)_i = 0$ for each $i$. The kernel of $D$ is a field, so $D$ vanishes on $\Omega^p(b) = \Omega$. But $D\zeta_j = c_j$. So $c = 0$, and $J$ is invertible. $\square$

**Theorem 9.65.2 (the étale exchange in several variables).** Let $b = (b_0, \dots, b_n) \in \Omega^{n+1}$, and let the matrix $J = (D_jb_i)$ be invertible. Let $C_b$ be the closure of $k(b)$ in $\Omega$.

1. There is $\zeta^* \in \Omega^{n+1}$ with $\nu(\zeta^*_j - \zeta_j) > C_j$ for each $j$. For each such $\zeta^*$ the elements $\zeta^*_0, \dots, \zeta^*_n$ are algebraically independent over $k$, and $k(\zeta^*)$ is dense in $\Omega$.
2. We can choose $\zeta^*$ and $A_i, B_i \in k[X_0, \dots, X_n]$ with $B_i \ne 0$ such that $A_i(\zeta^*) = b_iB_i(\zeta^*)$ for each $i$, and such that the polynomials $f_i = A_i - b_iB_i \in k(b)[X]$ have an invertible Jacobian matrix $(\partial f_i/\partial X_j(\zeta^*))$. Then $b$ is algebraically independent over $k$, and $k(\zeta^*)$ is finite and separable over $k(b)$.
3. $\Omega = C_b(\zeta^*)$, and $\Omega$ is finite and separable over $C_b$.

In particular this holds if $\Omega = \Omega^p(b)$ (Lemma 9.65.1, part 3).

Status: a result of this project from the d3 research notes, checked by the referee report on them, with its repair of the contraction estimate. It does not use Theorem 4.1.2.

This statement is not in Lean.

*Proof.* Step 0: norms. No $b_i$ is $0$, because a zero row would make $J$ singular. For $z \in \Omega^{n+1}$ put $|z| = \min_j(\nu(z_j) - C_j)$, and for $r \in \Omega^{n+1}$ put $\rho(r) = \min_i(\nu(r_i) - \nu(b_i))$, both in $\mathbb{R} \cup \{\infty\}$. By Lemma 9.65.1, part 1, $\nu(D_jb_i) \ge \nu(b_i) - C_j$, so
$$\rho(Jz) \ge |z|.$$
Let $G = J^{-1} = (g_{ji})$, and let $\kappa \ge 0$ be the maximum of $0$ and of the numbers $C_j - \nu(b_i) - \nu(g_{ji})$ with $g_{ji} \ne 0$. Then $\nu((Gr)_j) \ge \min_i(\nu(g_{ji}) + \nu(r_i)) \ge \rho(r) + C_j - \kappa$, so
$$|Gr| \ge \rho(r) - \kappa.$$

Step 1: an approximation. Fix a real number $s > \kappa$ and put $\eta = s + \kappa$. The field $E$ is dense in $\Omega$, so there are $R_i \in E$ with $\nu(R_i - b_i) \ge \nu(b_i) + \eta$, that is, $\rho(R - b) \ge \eta$. Then $\nu(R_i) = \nu(b_i)$, so $R_i \ne 0$. Write $R_i = A_i(\zeta)/B_i(\zeta)$ with $A_i, B_i \in k[X]$ and $B_i \ne 0$. Let $J_R = (D_jR_i)$.

Step 2: the Taylor remainder. Let $B_s$ be the set of $z \in \Omega^{n+1}$ with $|z| \ge s$. For $z \in B_s$ we have $\nu(z_j) > C_j$, so the substitution $\sigma_z$ of Lemma 3.52.5 is defined, and
$$\sigma_z(R_i) = R_i + \sum_jD_j(R_i)z_j + Q_i(z), \qquad Q_i(z) = \sum_{|\alpha| \ge 2}\hat\partial^{[\alpha]}(R_i)z^\alpha.$$
Let $z, z' \in B_s$.

- (a) Each term of $Q_i(z)$ has value at least $\nu(R_i) - C \cdot \alpha + \sum_j\alpha_j\nu(z_j) \ge \nu(b_i) + |\alpha||z|$. So $\rho(Q(z)) \ge 2|z|$.
- (b) Write $z^\alpha - z'^\alpha$ as a telescoping sum of $|\alpha|$ products. Each product has $|\alpha| - 1$ factors $z_j$ or $z'_j$, of value at least $C_j + s$, and one factor $z_j - z'_j$, of value at least $C_j + |z - z'|$. So $\nu(z^\alpha - z'^\alpha) \ge C \cdot \alpha + (|\alpha| - 1)s + |z - z'|$, and $\rho(Q(z) - Q(z')) \ge s + |z - z'|$.
- (c) $\nu(D_j(R_i - b_i)) \ge \nu(b_i) + \eta - C_j$. So $\rho((J_R - J)z) \ge \eta + |z|$.

Step 3: the iteration. The equation $\sigma_z(R) = b$ is $R + J_Rz + Q(z) = b$, that is, $z = T(z)$ with
$$T(z) = G\bigl[(b - R) - (J_R - J)z - Q(z)\bigr].$$
For $z \in B_s$, Steps 0 to 2 give $|T(z)| \ge \min(\eta, \eta + s, 2s) - \kappa \ge s$, because $\eta - \kappa = s$ and $2s - \kappa > s$. So $T$ maps $B_s$ into $B_s$. For $z, z' \in B_s$,
$$|T(z) - T(z')| \ge \min(\eta + |z - z'|, s + |z - z'|) - \kappa \ge |z - z'| + (s - \kappa).$$
Put $d(z, z') = e^{-|z - z'|}$. This is an ultrametric on $\Omega^{n+1}$, it defines the product topology, and $B_s$ is complete for it, because $\Omega$ is complete and $B_s$ is closed. The map $T$ is a contraction with the factor $e^{-(s - \kappa)} < 1$. So the iterates $T^r(0)$ converge to a fixed point $z^* \in B_s$. Then $\sigma_{z^*}(R_i) = b_i$. Put $\zeta^* = \zeta + z^*$. By Lemma 3.52.5, part 3, $\sigma_{z^*}(g) = g(\zeta^*)$ for $g \in k[\zeta]$, so $A_i(\zeta^*) = b_iB_i(\zeta^*)$. Also $B_i(\zeta^*) = \sigma_{z^*}(B_i(\zeta)) \ne 0$.

Step 4: part 1. We have $\nu(\zeta^*_j - \zeta_j) = \nu(z^*_j) \ge C_j + s > C_j$. Lemma 3.57.4 gives the algebraic independence and the density of $k(\zeta^*)$.

Step 5: $J_R$ is invertible. Let $J_Rz = 0$ with $z \ne 0$. Then $Jz = (J - J_R)z$, and Step 2 (c) holds for all $z$, so $\rho(Jz) \ge \eta + |z|$. Step 0 gives $|z| = |GJz| \ge \eta + |z| - \kappa > |z|$, a contradiction.

Step 6: part 2. On $E$ the map $\sigma_{z^*}$ is the substitution $g \mapsto g(\zeta^*)$, and $D_j$ is $\partial/\partial\zeta_j$. The quotient rule gives
$$\frac{\partial f_i}{\partial X_j}(\zeta^*) = \frac{\partial A_i}{\partial X_j}(\zeta^*) - b_i\frac{\partial B_i}{\partial X_j}(\zeta^*) = B_i(\zeta^*)\,\sigma_{z^*}(D_jR_i).$$
So the Jacobian matrix is the product of the invertible diagonal matrix $(B_i(\zeta^*))$ and the matrix $\sigma_{z^*}(J_R)$. The map $\sigma_{z^*}$ is a field homomorphism (Lemma 3.52.5, part 2), so it maps $\det J_R \ne 0$ to a nonzero element, and the Jacobian matrix is invertible. Now $b_i = A_i(\zeta^*)/B_i(\zeta^*) \in k(\zeta^*)$, so $P = k(\zeta^*) = k(b, \zeta^*)$. The module of differentials $\Omega_{P/k(b)}$ is generated by the $d\zeta^*_j$, with the relations $\sum_j\partial f_i/\partial X_j(\zeta^*)\,d\zeta^*_j = 0$. The matrix of these relations is invertible, so $\Omega_{P/k(b)} = 0$. For a finitely generated field extension $P/K$, the dimension of $\Omega_{P/K}$ is at least $\operatorname{trdeg}(P/K)$, with equality if and only if $P/K$ is separably generated [Mat, Section 26]. So $\operatorname{trdeg}(P/k(b)) = 0$, and $P/k(b)$ is separably generated, that is, finite and separable. Since $\operatorname{trdeg}_kP = n + 1$, the family $b$ is algebraically independent.

Step 7: part 3. The field $C_b$ is closed in the complete field $\Omega$, so it is complete. The valuation is not trivial on $k(b)$, because $P$ is finite over $k(b)$ and $\nu$ is not trivial on $P$. The field $C_b(\zeta^*)$ is finite over $C_b$, so it is complete, and it is closed in $\Omega$. It contains $k(\zeta^*)$, which is dense in $\Omega$. So $C_b(\zeta^*) = \Omega$. Each $\zeta^*_j$ is separable algebraic over $k(b) \subseteq C_b$, so $\Omega/C_b$ is finite and separable. $\square$

**Example 9.65.3.** Let $n = 0$, $\zeta_0 = u$ and $\Omega = k((u))$ with the $u$-adic valuation. The distance $\Lambda_0$ of Lemma 3.52.9 is $\nu(u) = 1$, so $C_0 = 1$ is a bound (Lemma 3.52.10), and $D_0 = d/du$. Let $b = u^p + u^{p+1}$. Then $D_0b = u^p \ne 0$, so $J$ is invertible, and Theorem 9.65.2 applies. Here $u$ is a simple root of $X^p + X^{p+1} - b$, whose derivative at $u$ is $u^p \ne 0$. So $k((u))$ is separable of degree $p$ over $k((b))$, the closure of $k(b)$. In the proof we may take $R = b$, and then $z^* = 0$ and $\zeta^* = u$. Now let $b = u^p$. Then $J = 0$, and $k((u))$ is purely inseparable of degree $p$ over $k((b)) = k((u^p))$. Example 9.10.5 is the same case with $\ell = V^p$.

**Remark 9.65.4 (Theorem 9.10.3 as a special case).** Let $V \in \hat F$ be immediate over $K_0$ with $\lambda = \Lambda(V) < \infty$, and put $\zeta = (V, x_1, \dots, x_m)$. This system is analytically bounded (Lemma 3.57.3, part 3), and its completion is $L_V$. Let $\ell \in L_V$ and $b = (\ell, x_1, \dots, x_m)$. In Step 1 take $R_i = x_i$ for the last $m$ entries. The rows of $J$ for $x$ are the unit rows, so $J$ has the block form with the first row $(a, c)$ and below it $(0, I)$, where $a = D_0\ell$. It is invertible if and only if $a \ne 0$, and then $G$ has the same block form with the first row $(1/a, -c/a)$. The entries of $b - R$, of $(J_R - J)z$ and of $Q(z)$ for $x$ vanish, so $T$ keeps $z_1 = \dots = z_m = 0$. So $\zeta^* = (V^*, x)$, and part 3 says that $L_V$ is finite and separable over $L_\ell(V^*)$. This is Theorem 9.10.3, part 3, and the condition $\partial\ell \ne 0$ there is the invertibility of $J$. In Theorem 9.65.2 all $n + 1$ generators may move.

### Part B. Condition (C) in other coordinates

**Theorem 9.65.5 ((C) does not depend on the coordinates).** Assume the data of T5-R, and put $\Omega = \hat F$. Let $y = (y_1, \dots, y_m)$ be coordinates of $F$, let $V \in \Omega$, and let $F$ lie in the closure of $k(y, V)$.

1. $\Lambda_y(V) = \sup_{a \in k(y)}\nu(V - a)$ is finite.
2. $[\Omega : \Omega^p] = p^{m+1}$. For each $W \in \Omega \setminus \Omega^p(x)$, the field $\Omega$ is finite and separable over $L_W$, and $W \notin \operatorname{cl}(\emptyset)$. Such elements $W$ exist in $F$.
3. Condition (C) holds for the coordinates $x$.

Status: a result of this project from the d3 research notes, checked by the referee report on them, with its repairs. Parts 1 and 2 rest only on Lemmas 3.52.4, 3.52.5 and 3.52.10, on Section 3.57 (Lemmas 3.57.1, 3.57.3 and 3.57.4), on Section 9.8 and on [Mat, Section 26]. They do not use Theorem 4.1.2. Part 3 goes through Corollary 9.10.10, part 1, and so through Theorem 9.10.9, Proposition 9.10.8 and Lemma 9.10.7, to Theorem 4.1.2, part 1 ([Kuh10]), and Theorems 4.2.9 and 4.2.11. Section 9.10 has had no outside reading.

This statement is not in Lean.

*Proof.* Step 0. A monomial $y^\alpha$ with $\alpha \in \mathbb{Z}^m$ has the value $\sum_i\alpha_i\nu(y_i)$, and these values are distinct for distinct $\alpha$, because the values of $y$ are linearly independent over $\mathbb{Q}$. So a nonzero polynomial in $y$ has the value of its smallest monomial, and $y$ is algebraically independent over $k$. The valuation of $k(y)$ is the monomial valuation, with the value group $\Gamma$ and the residue field $k$. The field $\Omega$ has the value group $\Gamma$ and the residue field $k$ (Lemma 9.1.2). So $\Omega/k(y)$ is immediate, and we may use the Setting of Section 3.57 with the coordinates $y$ in place of $x$ and the base $k(y)$ in place of $K_0$. Then $\Lambda_y$ is its function $\Lambda$.

Step 1: part 1. Suppose that $\Lambda_y(V) = \infty$. Then $V$ lies in the closure $C_y$ of $k(y)$ (Lemma 3.57.1, part 4). So the closure of $k(y, V)$ is $C_y$ (Lemma 3.57.1, part 2), and $F \subseteq C_y$, so $\Omega = C_y$. We apply Lemma 3.52.9 to the system $y$ on $k(y)$. Let $a$ be algebraic over $k(y_j : j \ne i)$. Then $\nu(a)$ lies in the divisible hull of the group generated by the $\nu(y_j)$ with $j \ne i$, and $\nu(y_i)$ does not. So $\nu(y_i - a) = \min(\nu(y_i), \nu(a)) \le \nu(y_i)$, and the distances of Lemma 3.52.9 satisfy $\Lambda_i \le \nu(y_i) < \infty$. By Lemma 3.52.10 the system $(y, \nu)$ is analytically bounded, and its completion is $C_y = \Omega$. By Lemma 9.65.1, part 2, with $n + 1 = m$, $[\Omega : \Omega^p] = p^m$. By Lemma 9.8.19, $x$ is $p$-independent in $\Omega$, and it has $m$ elements. So $\Omega = \Omega^p(x)$. Lemma 9.65.1, part 3, and Theorem 9.65.2, part 3, with $b = x$, show that $\Omega$ is finite over the closure of $K_0$. This closure lies in $\operatorname{cl}(\emptyset)$ (Lemma 9.8.2, part 3). So $\Omega$ is algebraic over $\operatorname{cl}(\emptyset)$, which is algebraically closed (Lemma 9.8.2, part 1). So $\Omega \subseteq \operatorname{cl}(\emptyset)$. This contradicts $t_2 \notin \operatorname{cl}(\emptyset)$ (Proposition 9.8.6).

Step 2: part 2. By part 1 and Lemma 3.57.3, part 3, over the base $k(y)$, the element $V$ is transcendental over $k(y)$, and the system $((V, y), \nu)$ on $k(y, V)$ is analytically bounded. Its completion is the closure of $k(y, V)$, which contains $F$, so it is $\Omega$. Lemma 9.65.1, part 2, with $n + 1 = m + 1$, gives $[\Omega : \Omega^p] = p^{m+1}$. By Lemma 9.8.19, $[\Omega^p(x) : \Omega^p] = p^m$, so $\Omega^p(x)$ is a proper subfield of $\Omega$. It is finite over the complete field $\Omega^p$, so it is closed. The field $F$ is dense in $\Omega$, so $F \not\subseteq \Omega^p(x)$, and elements $W \in F \setminus \Omega^p(x)$ exist. Let $W \in \Omega \setminus \Omega^p(x)$. Then $(x, W)$ is $p$-independent with $m + 1$ elements, so it is a $p$-basis of $\Omega$. Lemma 9.65.1, part 3, with $b = (W, x)$, and Theorem 9.65.2, part 3, show that $\Omega$ is finite and separable over the closure of $k(x, W)$, which is $L_W$. If $W \in \operatorname{cl}(\emptyset)$, then $L_W \subseteq \operatorname{cl}(\emptyset)$ (Lemma 9.8.2, parts 1 and 4), and $\Omega$ is algebraic over $\operatorname{cl}(\emptyset)$, so $\Omega \subseteq \operatorname{cl}(\emptyset)$, against Proposition 9.8.6.

Step 3: part 3. Take $W$ as in part 2. Then $F$ is separable algebraic over $L_W$ with $W \in \hat F \setminus \operatorname{cl}(\emptyset)$. This is condition (c) of Corollary 9.10.10, part 1, and that corollary gives (C). $\square$

Theorem 9.65.3 strengthens Lemma 9.62.3. Lemma 9.62.3, part 1, shows that (C) in any coordinates bounds the $p$-degree by $p^{m+1}$, so it excludes (C) in other coordinates only at full $p$-degree. Theorem 9.65.3 has no hypothesis on the $p$-degree. It shows that (C) in any coordinates whose values form a basis of $\Gamma$ is (C) for $x$. So on a field without (C), for example a field of (O), (C) fails for all such coordinates, also where a derivation is not continuous. Part 2 also strengthens the "if" half of Theorem 9.11.3, part 3. That half says that under (C) the field $\hat F$ is finite and separable over $L_{t_i}$ when $t_i \notin \hat F^p(x)$. Part 2 gives this for each $W \in \hat F \setminus \hat F^p(x)$, under the weaker hypothesis of (C) for some coordinates, and without Theorem 4.1.2. Theorem 9.66.1, part 2, treats a different extension of Theorem 9.10.9: a field that is algebraic over $L_u$, separable or not, for the fixed coordinates $x$.

**Corollary 9.65.6 (six forms of (C)).** Assume the data of T5-R. The following are equivalent.

- (i) There is a field $E' \subseteq \hat F$, finitely generated over $k$, with $\operatorname{trdeg}_kE' \le m + 1$ and $F \subseteq \bar E'$.
- (ii) There are coordinates $y$ of $F$ and $V \in \hat F$ with $F$ in the closure of $k(y, V)$.
- (iii) Condition (C) holds.
- (iv) There is $z \in F$ such that $K_0(z)$ is dense in $F$.
- (v) $F$ has a dense subfield of transcendence degree at most $m + 1$ over $k$.
- (vi) There are $x' = (x'_1, \dots, x'_{m'}) \in \hat F^{m'}$ with values that are linearly independent over $\mathbb{Q}$ and $V \in \hat F$ with $F$ in the closure of $k(x', V)$.

If they hold, then M($F$) holds (Corollary 9.10.10, part 1).

Status: a result of this project from the d3 research notes, checked by the referee report on them, with its repairs. It rests on Theorem 9.65.3 and on Theorem 4.1.2, part 1 ([Kuh10]), which enters twice: through Corollary 9.10.10, part 1, in Theorem 9.65.3, part 3, and directly in the step from (i) to (ii). So it rests on Section 9.10 too, which has had no outside reading.

This statement is not in Lean.

*Proof.* (iv) implies (v): $K_0(z)$ has transcendence degree at most $m + 1$. (v) implies (i): a dense subfield $E'$ of $F$ is finitely generated over $k$, because it is a subfield of the finitely generated field $F$ (Definition 3.45.1, part 3), and $F \subseteq \bar E'$. (ii) implies (vi) with $x' = y$, and (vi) implies (i) with $E' = k(x', V)$, because $m' \le m$ (Lemma 9.62.3, part 1). (ii) implies (iii) by Theorem 9.65.3, part 3.

(iii) implies (iv). Let (C) hold at $V$. Then $V \notin \operatorname{cl}(\emptyset)$, because $F \not\subseteq \operatorname{cl}(\emptyset)$ (Proposition 9.8.6). So $\lambda = \Lambda(V) < \infty$ (Lemma 3.57.1, part 4, and Lemma 9.8.2, part 3), and $V$ is immediate over $K_0$, because $\hat F/K_0$ is immediate. By Lemma 3.57.3, part 3, the system $((V, x), \nu)$ is analytically bounded with the bound $C_0 = \lambda$ and $C_i = \nu(x_i) + \lambda - \nu(V)$. Its completion is $L_V = \hat F$. The field $F$ is dense in $\hat F$, so there is $z \in F$ with $\nu(z - V) > \lambda$. Lemma 3.57.4 with $\zeta' = (z, x)$ shows that $K_0(z)$ is dense in $\hat F$, so in $F$.

(i) implies (ii). Let $E'$ be as in (i). We may enlarge $E'$ by elements of $F$ and keep (i), because the closure only grows. While $\operatorname{trdeg}_kE' < m + 1$, some element of $F$ is transcendental over $E'$, because $\operatorname{trdeg}_kF = m + 2$. We adjoin such elements until $\operatorname{trdeg}_kE' = m + 1$. Its value group is $\Gamma$ and its residue field is $k$, because $\hat E' \supseteq F$ and the completion is immediate. So $E'$ is in the Setting of Section 3.50, and Proposition 3.55.7, part 2, gives coordinates $y$ and $t$ in $E'$, with values of $y$ a basis of $\Gamma$, $E'/k(y, t)$ finite and separable, and $E'/k(y)$ immediate. Let $\Lambda_y$ be as in Theorem 9.65.3.

If $\Lambda_y(t) = \infty$, then Proposition 3.55.3, part 3, shows that $k(y)$ is dense in $E'$. Then $F \subseteq \bar E' = C_y$, and (ii) holds with $V = t$.

Let $\Lambda_y(t) < \infty$. Then $m \ge 2$ (Lemma 3.57.3, part 2), and $t$ is transcendental over $k(y)$ (Lemma 3.57.3, part 3). The hypotheses of Theorem 4.1.2 hold for $E'$ with the coordinates $y$: they can be checked over $k(y)$ (the remark after Theorem 4.1.2), and Lemma 4.5.1 gives that the distance of $t$ to $k(y)^h$ is $\Lambda_y(t) < \infty$. Theorem 4.1.2, part 1, gives $V \in E'^h$ with $E'^h = k(y, V)^h$. The henselization $E'^h$ lies in $\hat F$ (Theorem 4.2.11, parts 1 and 3), and so do $V$ and $k(y, V)^h$. Each henselization of a subfield of $\hat F$ lies in the closure of the subfield (Lemma 3.57.1, part 1). So $F \subseteq \bar E' = \overline{E'^h} = \overline{k(y, V)^h} = \overline{k(y, V)}$ by Lemma 3.57.1, part 2. This is (ii).

The last claim is Corollary 9.10.10, part 1. $\square$

**Remark 9.65.7 (the element $z$ and the completion principle).** Let (C) hold at $V$, and let $\lambda = \Lambda(V)$. The ball $B = \{w \in \hat F : \nu(w - V) > \lambda\}$ is open. The field $M = \hat F^p(x)$ does not contain $B$. If it did, it would contain each difference $w - w'$ with $w, w' \in B$, so it would contain the ball $\{w : \nu(w) > \lambda\}$. For each $y \in \hat F$ there is $c \in K_0 \subseteq M$ with $\nu(cy) > \lambda$, so $cy \in M$ and $y \in M$. So $M = \hat F$. This contradicts $[\hat F : \hat F^p] = p^{m+1}$ (Theorem 9.65.3, part 2). The set $B \setminus \hat F^p(x)$ is open and not empty, and $F$ is dense, so there is $z \in F \cap B$ with $z \notin \hat F^p(x)$. For this $z$ the field $K_0(z)$ is dense in $F$ (the proof above). The family $(x, z)$ is a $p$-basis of $K_0(z)$, because $k$ is perfect, and it stays $p$-independent in $F$, because it is $p$-independent in $\hat F$. So $F/K_0(z)$ is separably generated, by the criterion of MacLane [Mat, Section 26]. The field $K_0(z)$ has M by Theorem 4.1.3. So Theorem 3.45.12 gives M($F$) through a dense base exactly when (C) holds. Without (C) the completion principle has no dense base of transcendence degree $m + 1$ (Corollary 9.65.7).

**Remark 9.65.8 ((C) does not depend on the data).** Let $(x', t'_1, t'_2)$ be other data of T5-R for the same field $F$. The values of $x'$ form a basis of $\Gamma$, so $x'$ are coordinates of $F$. By Theorem 9.65.3, (C) for $x'$ implies (C) for $x$, and by symmetry the converse holds. So (C) is a property of the field $F$. If it holds, then condition (HF) holds for both data (Theorem 9.51.2, case (iii)), and $\tau_x(F) = \tau_{x'}(F) = 1$. In particular, for the change of coordinates of Proposition 9.20.32, which keeps $E$ and $F$ and so keeps the data of T5-R, the values of $\tau$ agree in the case of (C). If (C) fails, the field is of pure Type I for both data when $\tau = 1$, and whether $\tau_{x'}(F) = \tau_x(F)$ stays open.

Status: a remark from the d3 research notes, checked by the referee report on them. It rests on Theorem 9.65.3, so on Theorem 4.1.2, part 1, and on Section 9.10.

**Remark 9.65.9 (Conjecture 9.20.29).** Corollary 9.65.4 is an exchange statement: an element set $y \cup \{V\}$ of $m + 1$ elements whose closure contains $F$ can be replaced by $x \cup \{V'\}$. Conjecture 9.20.29 asks for an exchange of the same shape, but for the topgebraic closure $\operatorname{cl}_k(T)$, the closure of $k(T)^{ac}$ in $\mathbb{M}$, and for any set $T$ of $m + 1$ elements of $\mathbb{M}$. Corollary 9.65.4 treats only plain closures of fields $k(y, V)$ inside $\hat F$, with $y$ coordinates of $F$. The algebraic closure and the elements outside $\hat F$ are the hard part of the conjecture, and Corollary 9.65.4 says nothing about them. So Conjecture 9.20.29 stays open.

Status: a remark from the d3 research notes, checked by the referee report on them.

### Part C. Fields without (C)

The class (O) of Definition 9.10.15 is a class of fields without (C) (Theorem 9.10.16). So the following corollary applies to every field of (O).

**Corollary 9.65.10 (fields without (C)).** Assume the data of T5-R, and let (C) fail. For example, let $F$ lie in (O).

1. $F$ has no dense subfield of transcendence degree at most $m + 1$ over $k$.
2. There is no field $E'' \subseteq \hat F$, finitely generated over $k$ with $\operatorname{trdeg}_kE'' \le m + 1$, with $F \subseteq \bar E''$.
3. (C) fails for all coordinates $y$ of $F$, and also for all families $x'$ as in Corollary 9.65.4, (vi).
4. Every dense subfield $E'$ of $F$ with $k \subseteq E'$ has $\operatorname{trdeg}_kE' = m + 2$. So the case $s \ge 1$ of Proposition 9.62.4, part 1, never occurs on (O), and its last claim is not needed. That claim is open at $\delta = 2$, because Section 9.104 refutes the direction of [KT18, Lemma 2.4] (b) that its proof used. Theorem 9.62.10, part 3, has no instance.
5. Let $m = 2$. Then (D3) of Section 9.62 holds if and only if (O1-bi, disc) is empty.
6. On (O1-bi, disc), the route of Theorem 9.62.10 and the route of (C) for other coordinates in Theorem 9.62.12, part 2, have no instance. Of the routes of Theorem 9.62.12, part 2, only Proposition 9.62.11 remains.

Status: a result of this project from the d3 research notes, checked by the referee report on them, with its repairs. It has the dependence of Corollary 9.65.4: it rests on Theorem 4.1.2, part 1 ([Kuh10]), and on Section 9.10. So the answer "no dense subfield" to (D3) on (O1-bi, disc) rests on them too.

This statement is not in Lean.

*Proof.* Parts 1 to 3 are the negations of (v), (i), (ii) and (vi) of Corollary 9.65.4, which are equivalent to (C). (4) A dense subfield $E'$ has $\operatorname{trdeg}_kE' \le m + 2$, and by part 1 it is not at most $m + 1$. In Proposition 9.62.4, part 1, $s \ge 1$ means $\operatorname{trdeg}_kE' \le m + 1$. Theorem 9.62.10, part 3, assumes $\operatorname{trdeg}_kE' \le m + 1$ for a dense $E'$. (5) A field of (O1-bi, disc) lies in (O), so by part 1 it has no dense subfield of transcendence degree $3 = m + 1$. So (D3) holds exactly when there is no such field. (6) Parts 1 and 3. $\square$

The remaining route through Proposition 9.62.11, iterated along the ladder of Section 9.72, is Theorem 9.78.6.

**Remark 9.65.11 (the completion principle at transcendence degree $m + 1$).** Let $E'$ be a dense subfield of $F$ with $\operatorname{trdeg}_kE' = m + 1$. Then $E'$ is a valued function field over $k$ of rank one (Definition 3.45.1, part 3). Its value group is $\Gamma$, finitely generated of rational rank $m$, and its residue field is $k$, because its completion is $\hat F$. So Theorem 4.1.3 gives M($E'$). If $F$ is separably generated over $E'$, then Theorem 3.45.12 gives M($F$). This holds for each $m \ge 2$, and it removes the restriction $\operatorname{trdeg}_kE' \le 3$ of Theorem 9.62.10, part 2. By Corollary 9.65.4 such an $E'$ exists only under (C), and then M($F$) is already known. So on (O) the remark has no instance.

Status: a remark from the d3 research notes, checked by the referee report on them. Theorem 4.1.3 rests on Theorem 4.1.2.

Section 9.58 built fields where (C) fails for an explicit reason. The next proposition reads Corollary 9.65.7 on them.

**Proposition 9.65.12 (the Krasner limit fields).** Let $F$ be a field of the data of T5-R on which (C) fails: a field of Theorem 9.58.2, part 3, a Krasner limit field of Corollary 9.58.3, a field of the extension of Corollary 9.58.3 to the data of T5-R with $t_2$ Krasner approximable and transcendental over $L_{t_1}$, or the field of Theorem 9.58.7 (part 4).

1. For each $i$, $x_i$ does not lie in the closure of $k(x_j : j \ne i)(t_1, t_2)$.
2. $F$ has no dense subfield of transcendence degree at most $m + 1$. There are no coordinates $y$ and no $V \in \hat F$ with $F$ in the closure of $k(y, V)$.
3. Let $F$ be the field of Theorem 9.58.7, built with (M1) to (M4). Then the hypothesis of Proposition 9.62.13, part 3, does not hold: $x_1$ does not lie in the closure of $E' = k(x_2, \dots, x_m, t_1, t_2)$, although the derivation $D$ of Proposition 9.62.13 is not continuous.

Status: a result of this project from the d3 research notes, checked by the referee report on them, which replaced the name of the fields in the notes by the citations of Section 9.58. It rests on Corollary 9.65.7, so on Theorem 4.1.2, part 1 ([Kuh10]), and on Section 9.10.

This statement is not in Lean.

*Proof.* (1) The field $E'_i = k(x_j : j \ne i)(t_1, t_2)$ has transcendence degree $m + 1$, and $F = E'_i(x_i)$. If $x_i$ lies in the closure of $E'_i$, then so does $F$, and $E'_i$ is dense in $F$. This contradicts Corollary 9.65.7, part 1. (2) Corollary 9.65.7, parts 1 and 3. (3) Part 1 with $i = 1$, and Proposition 9.62.13, part 2. $\square$

**Remark 9.65.13 (discontinuity and density).** If a derivation $D$ of $F$ over a subfield $E'$ is continuous and not zero, then $E'$ is not dense in $F$: the continuous extension of $D$ vanishes on the closure of $E'$, and it does not vanish on $F$. So the discontinuity of $D$ is necessary for density. Proposition 9.62.13, part 2, together with Proposition 9.65.9, part 3, shows that it is not sufficient: on the field of Theorem 9.58.7 the derivation $\partial/\partial x_1$ over $E'$ is not continuous, and still $E'$ is not dense.

### Part D. The henselization class and the routes on (O)

Proposition 9.62.6 assumes full $p$-degree, because its part 2 comes from Lemma 9.62.3, part 2. Corollary 9.65.7 gives a closure form of part 2 on all of (O). Parts 1, 3 and 4 do not use the $p$-degree. So the tools of Proposition 9.62.6 fail on all of (O), with one exception: the dense purely inseparable step.

**Proposition 9.65.14 (the henselization class on all of (O)).** Let $F$ lie in (O), with no hypothesis on the $p$-degree, and let $E' \in \mathcal H(F)$.

1. $\hat E' = \hat F$, $E'^h = F^h$, $F/E'$ is finite and separable, $\operatorname{trdeg}_kE' = m + 2 \ge 4$, the value group of $E'$ is $\Gamma$, of rational rank $m$, and $[\hat E' : \hat E'^p] = [\hat F : \hat F^p]$.
2. $E'$ lies in the closure of no field $E'' \subseteq \hat F$ that is finitely generated over $k$ with $\operatorname{trdeg}_kE'' \le m + 1$. In particular $E'$ has no dense subfield of transcendence degree at most $m + 1$, and (C) fails for $E'$ for all coordinates.
3. Parts 3 and 4 of Proposition 9.62.6 hold for $E'$.
4. Part 5 of Proposition 9.62.6 holds: in a chain of the tools T1 to T6, no $G_i$ lies in $\mathcal H(F)$. In particular no chain contains M($F$).
5. Let $[\hat F : \hat F^p] = p^{m+2}$. Then a positive answer to Question 3.45.16, added as a tool, gives no $G_i$ in $\mathcal H(F)$ (Corollary 9.72.4). The same holds for the extended list of tools of Proposition 9.73.8.
6. Let $[\hat F : \hat F^p] < p^{m+2}$. Then some $\partial_i$ is not continuous, $P_i$ is dense in $F$, and $F = P_i(t_i)$ is a dense purely inseparable step (Corollary 9.72.5, part 1). Up to the swap of $t_1$ and $t_2$ (Corollary 9.13.11, part 1), $F \subseteq \operatorname{cl}(t_2)$ and $F$ lies in (O1-K) or in (O1-W, disc) (Corollary 9.72.5, part 2). These classes overlap with (O1-bi), so we split by the data.
   - If the data are not bi-closed, then M($F$) fails (Corollary 9.46.4, part 2). Question 3.45.16 then enters only as a test for a negative answer (Corollary 9.72.14).
   - If the data are bi-closed, then $F$ lies in (O1-bi, disc). There M($P_i$) and a positive answer to Question 3.45.16 for $(P_i, t_i)$ give M($F$) (Proposition 9.62.11). So there the question is a live route.

Status: a result of this project from the d3 research notes, checked by the referee report on them, with its repairs and with the split of the corrections of the referee report on the q34516 notes: at full $p$-degree Question 3.45.16 gives no route, and at deficient $p$-degree it is a live route only on (O1-bi, disc). Parts 4 and 6 are relative to the list of tools and to the case analysis of Proposition 9.62.6. Part 2 rests on Corollary 9.65.7, so on Theorem 4.1.2, part 1 ([Kuh10]), and on Section 9.10. Part 4 uses also Theorem 3.57.8 and Corollary 3.57.11 in their unconditional form, which rests on Theorem 4.1.2, part 1.

This statement is not in Lean.

*Proof.* (1) The proof of Proposition 9.62.6, part 1, does not use the $p$-degree. The last claim holds because $\hat E' = \hat F$.

(2) Let $E' \subseteq \bar E''$ for such a field $E''$. Then $F \subseteq E'^h \subseteq \hat E' \subseteq \bar E''$ (Theorem 4.2.11, part 3). This is against Corollary 9.65.7, part 2. A dense subfield of $E'$ is finitely generated over $k$, and $E'$ lies in its closure. For coordinates $y$ of $E'$ and $V \in \hat E' = \hat F$, the field $k(y, V)$ is such an $E''$.

(3) The proofs of Proposition 9.62.6, parts 3 and 4, do not use the $p$-degree.

(4) We follow the proof of Proposition 9.62.6, part 5. Let $i$ be the least index with $G = G_i \in \mathcal H(F)$. Then parts 1 to 3 hold for $G$. The tools T2, T3 and T6 are excluded as there, because those steps use only parts 1, 3 and 4. In the steps for T4 and for the dense forms and the dense case of T5, the field $G$ lies in the closure of a subfield of $G$ of transcendence degree at most $m + 1$, which is finitely generated over $k$ because $G$ is. This is against part 2. The steps of T5 of transcendental type with a base that is not dense end at part 3, as there. It remains to redo T1 in the closure form, for any choice of coordinates $x'$ of $G$.

- Theorem 3.57.5 and Corollary 3.57.6 assume $G \subseteq \overline{k(x', t_1)}$, against part 2.
- Theorem 3.57.8, which is now unconditional (Section 3.57), concludes in part 2 that $G$ lies in the closure of $k(x')$, and in part 3 that $G$ lies in the closure of $k(x', V)$. A true conclusion of this form is against part 2.
- Corollary 3.57.11 assumes $G \subseteq \overline{F_1}$ with $F_1 \subseteq G$ and $\operatorname{trdeg}_kF_1 = m_1 + 1 \le m + 1$, against part 2.
- Theorem 9.10.9 for data with coordinates $x'$ concludes (C) for these data, that is, $G$ lies in the closure of $k(x', V')$. This is against part 2.

Theorem 4.1.3 is in none of the tools, and it would be excluded anyway, because $\operatorname{trdeg}_kG = m + 2$. So no $G_i$ lies in $\mathcal H(F)$. Since $F \in \mathcal H(F)$, no $G_i$ is $F$.

(5) This is Corollary 9.72.4, and Proposition 9.73.8 for the extended list.

(6) By Lemma 9.11.11, part 2, some $\partial_i$ is not continuous. Corollary 9.72.5, part 1, gives the dense step $(P_i, t_i, F)$. If $i = 2$, we swap $t_1$ and $t_2$; the swap keeps (O) and bi-closed data (Theorem 9.62.12, part 1). Then $\partial_1$ is not continuous, and Corollary 9.13.11, part 1, gives $F \subseteq \operatorname{cl}(t_2)$ and $F$ in (O1-K) or in (O1-W, disc). Corollary 9.72.5, part 2, lists the same classes. A field of (O1-bi) can lie in either class, so we split by the data. If the data are not bi-closed, Corollary 9.46.4, part 2, says that M($F$) fails. If they are bi-closed, $F$ lies in (O1-bi), and since $\partial_i$ is not continuous, in (O1-bi, disc). Proposition 9.62.11 gives the route. $\square$

So the two halves of (N2) differ. No finite chain of the tools of Proposition 9.62.6 gives M on (O1-bi, cont), also with a positive answer to Question 3.45.16 as an extra tool (Corollary 9.72.4). On (O1-bi, disc), M($P_i$) and a positive answer to Question 3.45.16 give M($F$) (Proposition 9.62.11), so there the question is a live route. Proposition 9.65.11 removes the other routes of Theorem 9.62.12, part 2, on (O1-bi, disc): the dense base of transcendence degree $m + 1$ and (C) in other coordinates.

**Remark 9.65.15 (the ladder fields).** Let $F$ lie in (O). The ladder fields $P_{i, n}$ carry data of T5-R for each $n \ge 1$ (Proposition 9.72.13, part 1), with no further hypothesis. Let $\partial_i$ be not continuous. Then $P_{i, n}$ is dense in $F$ and $\hat P_{i, n} = \hat F$ (Proposition 9.72.13, part 2). A dense subfield of $P_{i, n}$ is dense in $F$, so by Corollary 9.65.7, part 1, $P_{i, n}$ has no dense subfield of transcendence degree at most $m + 1$, and (C) fails for $P_{i, n}$ for all coordinates (Corollary 9.65.7 for $P_{i, n}$, or Proposition 9.72.13, part 2). Also $P_{i, n} \notin \mathcal H(F)$. Whether $P_{i, n}$ lies in (O) is open (Section 9.72, What stays open, item 2). Let FIN hold at both bases. Corollary 9.15.18, part 3, says that then both derivations are continuous, and Theorem 9.62.12, part 4, says that (O1-bi, disc) is empty. These claims hold for the fields with $\delta(F) = 1$ with no outside input (Corollary 9.103.11 with Corollary 9.101.7, part 1). They are open at $\delta(F) = 2$, because Section 9.104 refutes the direction of [KT18, Lemma 2.4] (b) that their proofs used.

Status: a remark from the d3 research notes, checked by the referee report on them, with the correction of the referee report on the q34516 notes: the ladder fields carry data of T5-R on all of (O), with no conditional. The density claims rest on Corollary 9.65.7, so on Theorem 4.1.2, part 1, and on Section 9.10. The claim on FIN holds at $\delta = 1$ with no outside input (Corollary 9.103.11 with Corollary 9.101.7, part 1). It is open at $\delta = 2$ (Section 9.104).

Proposition 9.78.11 reads this remark on the ladder steps: no base of the form of Theorem 9.78.9 exists there. Theorem 9.78.6 splits (O1-bi, disc) into the fields whose ladder leaves (O) and the fields whose ladder stays in (O).

### Part E. Hypothesis 3.57.7

Section 3.57 stated Hypothesis 3.57.7 as an open statement on the fields of transcendence degree $m + 1$ at a finite distance. It is a direct case of Theorem 4.1.2, part 1, and Section 3.57 now gives the proof after the statement. The label stays "Hypothesis 3.57.7 (H1)". Its status is "holds by Theorem 4.1.2, part 1", with the reading status of that theorem: it rests on [Kuh10] and has been read only inside the project. So Theorem 3.57.8, part 3, and Corollary 3.57.11, part 2, are unconditional, with the same dependence on Theorem 4.1.2. Chapter 4 does not cite Section 3.57, so the proof is not circular. Proposition 9.65.11, part 4, uses the unconditional form.

### What stays open

1. (N2-cont), (N2-disc), and so (N2). On (O1-bi, cont) the tools give nothing (Corollary 9.72.4 and Proposition 9.73.8). On (O1-bi, disc) only Question 3.45.16 through M($P_i$) remains.
2. Question 3.45.16 for $(P_i, t_i)$, M($P_i$), and whether the ladder fields $P_{i, n}$ lie in (O).
3. Whether (O1-bi, disc) is empty without FIN. For $m = 2$ this is (D3) (Corollary 9.65.7, part 5). Also, under FIN at both bases, it is open whether it has a field with $\delta = 2$ (Remark 9.65.12).
4. Cell 4 and a datum for the field of Theorem 9.58.7: whether it lies in (O), and Question 9.11.21.
5. Conjecture 9.20.29 (Remark 9.65.6).
6. Whether $\tau_{x'}(F) = \tau_x(F)$ for two data of the same field when (C) fails (Remark 9.65.5).
7. A proof of Theorem 9.65.3, part 3, without Theorem 4.1.2.

### Exercises

1. Let $D$ be a derivation of a field $\Omega$ of characteristic $p$. Show that its kernel is a subfield that contains $\Omega^p$. *Hint:* $D(y^{-1}) = -y^{-2}Dy$ and $D(y^p) = py^{p-1}Dy$.
2. In the Example of Part A, let $b = u^p + u^{p+1}$. Show directly that $[k((u)) : k((b))] = p$ and that $u$ is separable over $k((b))$. *Hint:* $u$ is a root of $X^p + X^{p+1} - b$, and its derivative at $u$ is $u^p \ne 0$.
3. Let $y_1, \dots, y_m$ have values that are linearly independent over $\mathbb{Q}$. Show that they are algebraically independent over $k$, and that $\nu(y_i - a) \le \nu(y_i)$ for each $a$ algebraic over $k(y_j : j \ne i)$. *Hint:* distinct monomials have distinct values, and $\nu(a)$ lies in the divisible hull of the values of the other $y_j$.
4. Let $A \subseteq B \subseteq C$ be valued fields of rank one, with $A$ dense in $B$ and $B$ dense in $C$. Show that $A$ is dense in $C$. Deduce that a dense subfield of $P_{i, n}$ is dense in $F$ when $P_{i, n}$ is dense in $F$.
5. Let $D$ be a continuous derivation of $F$ that vanishes on a subfield $E'$ and not on $F$. Show that $E'$ is not dense in $F$. *Hint:* the continuous extension of $D$ to $\hat F$ vanishes on the closure of $E'$.
6. Let $F$ lie in (O), and let $\partial_2$ be not continuous. Show that $P_2$ has no dense subfield of transcendence degree $m + 1$. *Hint:* Exercise 4 and Corollary 9.65.7, part 1.
7. Show that $d(z, z') = e^{-|z - z'|}$ in the proof of Theorem 9.65.2 is an ultrametric on $\Omega^{n+1}$, and that $B_s$ is complete for it. *Hint:* $|z - z''| \ge \min(|z - z'|, |z' - z''|)$, and a Cauchy sequence for $d$ is Cauchy in each coordinate.
8. Let $F$ lie in (O). Show directly from Corollary 9.65.4 that the case $s \ge 1$ of Proposition 9.62.4, part 1, does not occur. *Hint:* a dense $E'$ with $s \ge 1$ is form (v) of Corollary 9.65.4.

### What this section does not prove

1. It proves no case of M on (O). Target T5 stays open.
2. It does not prove (N2), (N2-cont) or (N2-disc), and it does not answer Question 3.45.16.
3. It does not decide whether (O1-bi), (O1-bi, cont) or (O1-bi, disc) is empty.
4. It does not prove Conjecture 9.20.29.
5. Its negative results (Corollaries 9.65.4 and 9.65.7, Propositions 9.65.9 and 9.65.11) rest on Theorem 4.1.2, part 1, and on Section 9.10. Section 9.10 has had no outside reading.
6. It does not prove the algebraic form of Proposition 9.62.6, part 2, at deficient $p$-degree: whether a field of $\mathcal H(F)$ can be algebraic, and not only contained, over the closure of a small field. Proposition 9.65.11 uses the closure form.
7. It does not extend Proposition 9.73.8, the extended list of tools, to deficient $p$-degree.

### The next step

On (O1-bi, disc) the only route of the handbook is Question 3.45.16 through M($P_i$). The next step is to study the ladder fields $P_{i, n}$ on (O1-bi, disc): whether they lie in (O), and whether one of them has a datum of Theorem 9.4.6. On (O1-bi, cont) a new tool is needed. A third task is a proof of Theorem 9.65.3, part 3, without Theorem 4.1.2.

### Status

- Lemma 9.65.1 is elementary, from Section 3.52. Theorem 9.65.2, Theorem 9.65.3, Corollaries 9.65.4 and 9.65.7, and Propositions 9.65.9 and 9.65.11 are results of this project from the d3 research notes, checked by the referee report on them. Remarks 9.65.5, 9.65.6, 9.65.8, 9.65.10 and 9.65.12 are remarks from the same notes and the same report.
- The section applies the repairs R1 to R7 of the report and its plan for the section: the contraction estimate in Theorem 9.65.2, the reduction of Theorem 9.10.3 to Theorem 9.65.2, the bound on the distances in Theorem 9.65.3, the separation of the parts with and without Theorem 4.1.2, the citation of Corollary 9.15.18, part 3, which is open at $\delta = 2$ (Remark 9.65.12), the citations of Section 9.58 in Proposition 9.65.9, and the proof of Hypothesis 3.57.7 in Section 3.57.
- The section applies the referee report on the q34516 notes: the split of Proposition 9.65.11 into full and deficient $p$-degree, the ladder fields on all of (O) in Remark 9.65.12, and the different status of Question 3.45.16 on (O1-bi, cont) and on (O1-bi, disc).
- Two results of the notes are in Section 9.62 and are cited: the density of $P_i$ (Remark 9.62.2) and the dense purely inseparable step (Proposition 9.62.11). The positive half of the test of the notes on the field of Section 9.58 is Proposition 9.62.13, part 2. The results of Section 9.72 are cited, not proved again.
- Parts 1 and 2 of Theorem 9.65.3 and all of Part A do not use Theorem 4.1.2. Theorem 9.65.3, part 3, and everything that rests on it, rest on Theorem 4.1.2, part 1 ([Kuh10]), and on Section 9.10.
- Remark 9.65.12 cites Corollary 9.15.18, part 3. Its claim on FIN holds at $\delta = 1$ with no outside input (Corollary 9.103.11 with Corollary 9.101.7, part 1). It is open at $\delta = 2$, because Section 9.104 refutes the direction of [KT18, Lemma 2.4] (b) that the proof of Corollary 9.15.18 used.
- No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has one idea. A $p$-basis of a complete field with as many elements as an analytically bounded system gives an étale exchange: the field is finite and separable over the closure of the $p$-basis. With this, condition (C) for any coordinates becomes (C) for the fixed coordinates, and a dense subfield of transcendence degree $m + 1$ becomes (C). So on (O), where (C) fails, the small dense subfields and the other coordinates give nothing, and only the dense purely inseparable step remains.

- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: Theorem 1.1, through Theorem 4.1.2, in Theorem 9.65.3, part 3, Corollary 9.65.4 and the results that rest on them, and in the proof of Hypothesis 3.57.7.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Section 26, on differentials and separability of field extensions, in Theorem 9.65.2 and in the remark after Corollary 9.65.4.
- [KT18] K. S. Kedlaya and M. Temkin, Endomorphisms of power series fields and residue fields of Fargues-Fontaine curves, Proc. Amer. Math. Soc. 146 (2018), 489-495, arXiv 1506.00742. Used: Lemma 2.4, through Corollary 9.15.18, in Remark 9.65.12. We have not checked the proof of Lemma 2.4. Section 9.104 shows that the forward direction of Lemma 2.4(b) fails in characteristic $p$ (the reverse direction is elementary and stays true).
