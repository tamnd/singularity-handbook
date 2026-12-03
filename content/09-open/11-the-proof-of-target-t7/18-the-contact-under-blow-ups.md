---
title: The contact under blow-ups
nodes: []
sources: [Mat, Abh56, Spi90, Mac36, Vaq07]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The contact under blow-ups

Section 11.17 proves $\mathrm{MJ}$ for one $M$, one $A$ and one $f$ when a regular model above $A$ has parameters $t, y_1, \dots, y_{n-1}$ with $\min(\lceil\beta_0/2\rceil, \beta_1) < \theta$ (Theorem 11.17.5, part 4). Here $\beta_0$ and $\beta_1$ are two orders of the Jacobian of $f$ along the curve $y = 0$, and $\theta = \min_l\nu(y_l)/\nu(t)$ is the contact. Problem 11.17.7 asks for such a model for each pair of Lemma 11.17.2 and each $f$. Blow-ups can raise the contact, but they also change the orders. This section asks the key question: along blow-ups that raise $\theta$, do $\beta_0$ and $\beta_1$ grow slower than $\theta$?

The answer is no, and the reason is simple. If $f$ lies in the $N$-th power of the maximal ideal with $N \ge 2$, then $\min(\lceil\beta_0/2\rceil, \beta_1) \ge \lceil N/2\rceil$ for every regular system of parameters (Proposition 11.18.1), and this power only grows under blow-ups. So the criterion can hold for all $f$ above $A$ only if the contact is unbounded above $A$ (Corollary 11.18.2). In dimension 2 the largest contact on one ring is a quotient $b/a$ of two values that we can compute (Lemma 11.18.3). We then build a pair $(k(x, y), \nu)$ with the value group $\mathbb{Z}[1/2]$, $\nu(y) = 2$ and $\nu(x) = 5$, and we compute its quadratic sequence (Lemma 11.18.5 and Proposition 11.18.6). The main result, Theorem 11.18.7, shows that this sequence contains the local ring at the center of $\nu$ of each regular model above $k[x, y]$, and that every regular system of parameters on every regular model above $k[x, y]$ has a contact at most $5/2$. So for $f = xy^4$, and for each $f \in (x, y)^5 \setminus F^p$, Problem 11.17.7 has no solution (Corollary 11.18.8). The statement of Problem 11.17.7 is false.

The counterexample is an obstruction to the method of Theorem 11.17.5, not to $\mathrm{MJ}$. The pair has $n = 2$, and Theorem 11.11.9 gives $\mathrm{MJ}$ for it. For $f = xy^4$ the data of $\mathrm{MJ}$ even exist on $k[x, y]$ itself. The section does not prove $\mathrm{MJ}(F, \nu)$ for any new pair, and it gives no new case of local uniformization or of Target T7.

### The setting

In this section $k$ is an algebraically closed field of characteristic $p > 0$. We use the class $\mathcal{C}(n, k)$ of Definition 11.1.1, the statement $\mathrm{MJ}(F, \nu)$ of Definition 11.6.1, the log Jacobian ideal $J_D(f)$ of Definition 11.4.2, and the setting of Section 11.17. In particular, for a regular local ring $R$ at the center of $\nu$ of an affine model, with residue field $k$ and a regular system of parameters $t, y_1, \dots, y_{n-1}$, we write $\hat R = k[[T, Y]]$, $f = \sum_Jf_J(T)Y^J$, $\beta_0 = \operatorname{ord}_T(Tf_0')$, $\beta_1 = \min_l\operatorname{ord}_T(f_{e_l})$ and $\theta = \min_l\nu(y_l)/\nu(t)$. We use the quadratic transform of Volume 5, Definition 1.1.2, and the quadratic sequence of a regular local ring of dimension 2 along a valuation (Volume 5, Section 1.2).

For a regular local ring $R$ with the maximal ideal $\mathfrak{m}$ and $0 \ne g \in R$, the *order* $\operatorname{ord}_R(g)$ is the largest $d$ with $g \in \mathfrak{m}^d$. We use one fact on it. Let $\dim R = 2$, and let $s, s'$ be a regular system of parameters of $R$. Then $R/sR$ is a discrete valuation ring with the uniformizer $\bar s'$ [Mat, Section 14]. For $g \in R$ we write $\operatorname{ord}_{R/sR}(\bar g)$ for the order of the image $\bar g$, with $\infty$ if $\bar g = 0$. If $g \in \mathfrak{m}^d$, then $\bar g \in (\bar s')^d$. So
$$\operatorname{ord}_R(g) \le \operatorname{ord}_{R/sR}(\bar g). \qquad (\ast)$$

Let $(M, \nu) \in \mathcal{C}(n, k)$, and let $A \subseteq \mathcal{O}_\nu$ be an affine model of $M/k$ whose local ring at the center of $\nu$ is regular. A *regular chart above $A$* is a triple of an affine model $A_1$ of $M/k$ with $A \subseteq A_1 \subseteq \mathcal{O}_\nu$, whose local ring $R_1$ at the center of $\nu$ is regular, and a regular system of parameters $t, y_1, \dots, y_{n-1}$ of $R_1$. Problem 11.17.7 asks for a regular chart above $A$. The *reach* of $A$ is
$$\Theta(A) = \sup\theta \in (0, \infty],$$
where the supremum runs over all regular charts above $A$. The model $A$ itself gives regular charts, so the set is not empty.

### Jacobian orders on powers of the maximal ideal

**Proposition 11.18.1 (orders on a power of the maximal ideal).** Let $R$ and $t, y_1, \dots, y_{n-1}$ be as in the setting, with $n \ge 2$, and let $f \in \mathfrak{m}^N$ for an integer $N \ge 1$. Then $\beta_0 \ge N$ and $\beta_1 \ge N - 1$. If $N \ge 2$, then
$$\min(\lceil\beta_0/2\rceil, \beta_1) \ge \lceil N/2\rceil.$$
If $p \nmid N$, then $f = t^N$ gives equality.

This statement is not in Lean.

Status: proved in this handbook. The statement is elementary, and we do not claim that it is new.

*Proof.* In $\hat R = k[[T, Y]]$ the element $f$ lies in $(T, Y)^N$. So each monomial $T^iY^J$ of $f$ has $i + |J| \ge N$, and $\operatorname{ord}_Tf_J \ge N - |J|$. For $J = 0$ this gives $f_0 \in T^Nk[[T]]$, so $Tf_0' \in T^Nk[[T]]$ and $\beta_0 \ge N$. For $J = e_l$ it gives $f_{e_l} \in T^{N-1}k[[T]]$, so $\beta_1 \ge N - 1$. Then $\lceil\beta_0/2\rceil \ge \lceil N/2\rceil$. If $N \ge 2$, then $N - 1 \ge N/2$, and $N - 1$ is an integer, so $\beta_1 \ge N - 1 \ge \lceil N/2\rceil$. For $f = t^N$ we have $f_0 = T^N$, $Tf_0' = NT^N$ and $f_{e_l} = 0$. If $p \nmid N$, then $\beta_0 = N$ and $\beta_1 = \infty$, so the minimum is $\lceil N/2\rceil$. $\square$

**Corollary 11.18.2 (a necessary condition).** Let $(F, \nu) \in \mathcal{C}(n, k)$ with $n \ge 2$, let $M$ be a field with $k \subseteq M \subseteq F$ and $[F : M] < \infty$, and let $A \subseteq \mathcal{O}_\nu$ be an affine model of $M/k$ whose local ring at the center of $\nu$ is regular. Let $P$ be the center of $\nu$ on $A$. Assume that $\Theta(A) < \infty$, and let $N \ge 2$ be an integer with $N \ge 2\Theta(A)$.

1. Let $f \in P^N$. Then each regular chart above $A$ has $\min(\lceil\beta_0/2\rceil, \beta_1) \ge \theta$ for $f$. So Problem 11.17.7 has no solution for $M$, $A$ and $f$.
2. For each $h \in A \setminus M^p$ and each $0 \ne q \in P$, the element $f = q^{pN}h$ lies in $P^N \setminus M^p$. The set $A \setminus M^p$ is not empty, and $P \ne 0$.
3. So, if Problem 11.17.7 has a solution for $M$, $A$ and each $f \in A \setminus M^p$, then $\Theta(A) = \infty$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. The proof is elementary.

*Proof.* Part 1. Let $A_1$, $R_1$ and $t, y$ be a regular chart above $A$. The ring $R_1$ contains $A$, and $\nu$ dominates $R_1$, so $P = \mathfrak{m}_\nu \cap A \subseteq \mathfrak{m}_{R_1}$. So $f \in \mathfrak{m}_{R_1}^N$. Proposition 11.18.1 gives $\min(\lceil\beta_0/2\rceil, \beta_1) \ge \lceil N/2\rceil \ge \Theta(A) \ge \theta$. This is the negation of the condition of Problem 11.17.7.

Part 2. We have $q^{pN} \in P^N$, so $f \in P^N$. The set $M^p$ is a subfield of $M$ and $q^{pN} = (q^N)^p$ is a nonzero element of it. If $f \in M^p$, then $h = f/q^{pN} \in M^p$, which is false. Since $k$ is perfect, $M/k$ has a separating transcendence basis $x_1, \dots, x_n$ [Mat, Section 26]. The derivation $\partial/\partial x_1$ of $k(x_1, \dots, x_n)$ extends to the finite separable extension $M$. It kills $M^p$, because $\partial(g^p) = pg^{p-1}\partial g = 0$, and it does not kill $x_1$. So $M \ne M^p$. Since $M$ is the field of fractions of $A$ and $M^p$ is a field, $A \not\subseteq M^p$. If $P = 0$, then each nonzero element of $A$ has the value $0$, so $\nu$ is trivial on $M$. This is false, because $(M, \nu) \in \mathcal{C}(n, k)$ by Proposition 11.2.5, part 1, and $\nu$ has rank one.

Part 3. If $\Theta(A) < \infty$, parts 1 and 2 give an $f \in A \setminus M^p$ for which Problem 11.17.7 has no solution. $\square$

The condition $\Theta(A) = \infty$ concerns $\nu$ and $A$ only, and not $f$. So the key question has a clean form. Blow-ups never lower the power of the maximal ideal that contains $f$. A criterion that compares the Jacobian orders along the curve with the contact can hold for all $f$ only if the contact is unbounded on the regular charts above $A$. We now show that it can be bounded.

### The largest contact on a ring of dimension 2

**Lemma 11.18.3 (the largest contact on one ring).** Let $(M, \nu) \in \mathcal{C}(2, k)$, and let $R \subseteq M$ be a regular local ring of dimension 2 with the residue field $k$ and the maximal ideal $\mathfrak{m}$, dominated by $\nu$. Let $a = \min\nu(\mathfrak{m} \setminus \{0\})$, let $u \in \mathfrak{m}$ with $\nu(u) = a$, and let $u, v$ be a regular system of parameters of $R$. Let
$$b = \sup\{\nu(v - P(u)) : P \in k[X],\ P(0) = 0\} \in (0, \infty].$$

1. The minimum $a$ exists, $a > 0$, and $u \notin \mathfrak{m}^2$, so $v$ exists.
2. If $b < \infty$, then each $z \in \mathfrak{m} \setminus \mathfrak{m}^2$ has $\nu(z) \le b$. Each regular system of parameters $t, y_1$ of $R$ has the contact $\theta = \nu(y_1)/\nu(t) \le b/a$.
3. If $\nu(v) \notin \{ja : j \in \mathbb{N}\}$, then $b = \nu(v)$. Then the contact of $u, v$ is $b/a$, so $b/a$ is the largest contact of a regular system of parameters of $R$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. The proof is elementary, and we do not claim that the statement is new.

*Proof.* Part 1. Let $g_1, g_2$ generate $\mathfrak{m}$. An element $r_1g_1 + r_2g_2$ has a value at least $\min_i\nu(g_i)$, so $a = \min_i\nu(g_i)$, and $a > 0$ because $\nu$ dominates $R$. Each element of $\mathfrak{m}^2$ has a value at least $2a > a$, so $u \notin \mathfrak{m}^2$, and $u$ is a member of a regular system of parameters [Mat, Section 14].

Part 2. Since $R/\mathfrak{m} = k$ and $\mathfrak{m} = (u, v)$, each $\mathfrak{m}^i/\mathfrak{m}^{i+1}$ is spanned over $k$ by the classes of the monomials $u^\alpha v^\gamma$ with $\alpha + \gamma = i$. By induction on $N$, each element of $R$ is congruent modulo $\mathfrak{m}^N$ to $Z(u, v)$ for some $Z \in k[U, V]$. Let $z \in \mathfrak{m} \setminus \mathfrak{m}^2$, and choose $N$ with $Na > b$. Write $z \equiv Z(u, v)$ modulo $\mathfrak{m}^N$, with $Z(0, 0) = 0$, and let $\alpha U + \beta V$ be the linear part of $Z$. The image of $z$ in $\mathfrak{m}/\mathfrak{m}^2$ is $\alpha\bar u + \beta\bar v$, so $(\alpha, \beta) \ne (0, 0)$.

If $\beta = 0$, then $\alpha \ne 0$. The term $\alpha u$ has the value $a$. The other monomials of $Z(u, v)$ have degree at least 2, so their values are at least $2a$, and $z - Z(u, v)$ has a value at least $Na > a$. So $\nu(z) = a \le \nu(v) \le b$, where $\nu(v) \le b$ comes from $P = 0$.

Let $\beta \ne 0$. We build $\hat P = \sum_{i \ge 1}p_iU^i \in Uk[[U]]$ with $Z(U, \hat P(U)) = 0$. Write $Z = \alpha U + \beta V + \sum_{i + j \ge 2}z_{ij}U^iV^j$. In $Z(U, \hat P)$ the coefficient of $U^i$ is $\beta p_i$, plus $\alpha$ if $i = 1$, plus a polynomial in $p_1, \dots, p_{i-1}$. Indeed a term $U^{i'}\hat P^j$ with $i' + j \ge 2$ contributes to $U^i$ only through products $p_{l_1} \cdots p_{l_j}$ with $i' + l_1 + \dots + l_j = i$, and each $l_m \ge 1$, so each $l_m \le i - 1$. Since $\beta \ne 0$, we can solve for $p_1, p_2, \dots$ in turn. In $k[[U]][V]$ the element $V - \hat P(U)$ divides $Z(U, V) - Z(U, \hat P(U)) = Z(U, V)$, because it divides each $V^j - \hat P^j$. So $Z = (V - \hat P)\hat E$ with $\hat E \in k[[U, V]]$. Put $U = 0$. Then $Z(0, V) = V\hat E(0, V)$, so $\hat E(0, 0)$ is the coefficient of $V$ in $Z(0, V)$, which is $\beta$. Let $P \in k[X]$ be the sum of the terms of $\hat P$ of degree less than $N$, and let $E \in k[U, V]$ be the sum of the terms of $\hat E$ of total degree less than $N$. Then
$$Z - (V - P)E = (V - \hat P)(\hat E - E) + (P - \hat P)E \in (U, V)^Nk[[U, V]].$$
The left side is a polynomial, so all its monomials have degree at least $N$, and its value at $(u, v)$ lies in $\mathfrak{m}^N$. So $z = E(u, v)(v - P(u)) + h$ with $h \in \mathfrak{m}^N$. Here $E(u, v) \equiv \beta$ modulo $\mathfrak{m}$, so $E(u, v)$ is a unit, and $P(0) = 0$. If $\nu(z) > b$, then $\nu(v - P(u)) = \nu(z - h) > b$, because $\nu(h) \ge Na > b$. This contradicts the definition of $b$. So $\nu(z) \le b$.

Now let $t, y_1$ be a regular system of parameters. Then $\nu(t) \ge a$, and $y_1 \in \mathfrak{m} \setminus \mathfrak{m}^2$, so $\nu(y_1) \le b$. So $\theta \le b/a$.

Part 3. Let $0 \ne P \in k[X]$ with $P(0) = 0$, and let $j \ge 1$ be the least degree of a term of $P$. The terms of $P(u)$ have distinct values, so $\nu(P(u)) = ja \ne \nu(v)$. So $\nu(v - P(u)) = \min(\nu(v), ja) \le \nu(v)$. With $P = 0$ we get $\nu(v)$. So $b = \nu(v)$, and $b < \infty$. The contact of $u, v$ is $\nu(v)/\nu(u) = b/a$, and part 2 shows that no regular system has a larger contact. $\square$

Proposition 11.17.6 bounds the contact under translations $y_l - Q_l(t)$ with a fixed $t$. Lemma 11.18.3 bounds it over all regular systems of one ring of dimension 2, also those with a new $t$. The number $b$ is the largest value of an element $v - P(u)$, which is the first step in the construction of key polynomials [Mac36], [Vaq07]. We do not use the theory of key polynomials.

### A valuation with the value group $\mathbb{Z}[1/2]$

**Lemma 11.18.4 (one quadratic transform).** Let $F/k$ be a function field of transcendence degree 2, and let $a, z \in F$ be algebraically independent over $k$. Let $b = az$, $T = k[a, b]_{(a, b)}$ and $T_1 = k[a, z]_{(a, z)}$.

1. The elements $a, b$ are algebraically independent, $T$ and $T_1$ are regular local rings of dimension 2 with residue field $k$, $T \subseteq T_1$, and $\mathfrak{m}_{T_1} \cap T = \mathfrak{m}_T$.
2. The ring $T_1/aT_1$ is $k[z]_{(z)}$. For $g \in T_1$ we write $I_a(g) = \operatorname{ord}_{T_1/aT_1}(\bar g)$.
3. Let $0 \ne g \in T$ with $e = \operatorname{ord}_T(g)$. There is a unique $g_1 \in T_1$ with $g = a^eg_1$, and
$$\operatorname{ord}_{T_1}(g_1) \le I_a(g_1) \le e.$$

This statement is not in Lean.

Status: proved in this handbook. The statement is elementary, and we do not claim that it is new.

*Proof.* Part 1. We have $k(a, b) = k(a, z)$, which has transcendence degree 2, so $a, b$ are algebraically independent. So $k[a, b]$ and $k[a, z]$ are polynomial rings in two variables, and their localizations at the origin are regular local rings of dimension 2 with residue field $k$. We have $k[a, b] \subseteq k[a, z]$. The maximal ideal $(a, z)$ of $k[a, z]$ contracts to a proper ideal of $k[a, b]$. This ideal contains $a$ and $b = az$, so it contains the maximal ideal $(a, b)$, and it is equal to it. So the elements of $k[a, b] \setminus (a, b)$ are units of $T_1$, $T \subseteq T_1$, and the inclusion is local.

Part 2. We have $k[a, z]/(a) = k[z]$, and the localization at $(z)$ gives $T_1/aT_1 = k[z]_{(z)}$.

Part 3. Write $g = h/s$ with $h, s \in k[a, b]$ and $s(0, 0) \ne 0$. The ideal $(a, b)^d$ of $k[a, b]$ is primary to the maximal ideal $(a, b)$, so $(a, b)^dT \cap k[a, b] = (a, b)^d$. So $e$ is the least degree of a nonzero homogeneous part of $h$. Write $h = \sum_{d \ge e}H_d(a, b)$ with $H_d$ homogeneous of degree $d$ and $H_e \ne 0$. Since $b = az$,
$$h = \sum_{d \ge e}a^dH_d(1, z) = a^eh_1, \qquad h_1 = \sum_{d \ge e}a^{d-e}H_d(1, z) \in k[a, z].$$
The element $s$ has the constant term $s(0, 0) \ne 0$ as a polynomial in $a, z$, so it is a unit of $T_1$. Put $g_1 = h_1/s$. It is unique, because $T_1$ is a domain. The image of $h_1$ in $k[z]$ is $H_e(1, z)$. If $H_e = \sum_jc_ja^{e-j}b^j$, then $H_e(1, z) = \sum_jc_jz^j$. It is a nonzero polynomial of degree at most $e$, so its order at $z = 0$ is at most $e$. So $I_a(g_1) \le e$. The fact $(\ast)$ for $s = a$ gives $\operatorname{ord}_{T_1}(g_1) \le I_a(g_1)$. $\square$

Now let $F = k(x, y)$ with $x, y$ algebraically independent. Put
$$u_0 = y, \qquad u_1 = x/y^2, \qquad u_{j+2} = \frac{u_j}{u_{j+1}^2} - 1 \quad (j \ge 0),$$
and, for $j \ge 0$,
$$v_j = u_j^2u_{j+1}, \qquad w_j = u_ju_{j+1}.$$
So $v_0 = x$, and $w_0 = x/y$.

**Lemma 11.18.5 (the rings $S_j$ and $S'_j$).** The elements $u_j$ are well defined and nonzero, and the following hold for each $j \ge 0$.

1. $k(u_j, u_{j+1}) = F$, so $u_j, u_{j+1}$ are algebraically independent over $k$. We have
$$u_j = u_{j+1}^2 + v_{j+1} = u_{j+1}(u_{j+1} + w_{j+1}), \qquad v_j = u_jw_j, \qquad w_j = u_ju_{j+1},$$
and $k[u_j, u_{j+1}] = k[u_{j+1}, v_{j+1}]$.
2. Let $S_j = k[u_j, v_j]_{(u_j, v_j)}$ and $S'_j = k[u_j, w_j]_{(u_j, w_j)}$. Then $S_0 = k[x, y]_{(x, y)}$ and $S_{j+1} = k[u_j, u_{j+1}]_{(u_j, u_{j+1})}$. All the $S_j$ and $S'_j$ are regular local rings of dimension 2 with residue field $k$ and fraction field $F$, and
$$S_0 \subseteq S'_0 \subseteq S_1 \subseteq S'_1 \subseteq S_2 \subseteq \cdots,$$
where each inclusion is local.
3. Let $0 \ne g \in S_0$. There are $J \ge 0$ and $c_0, \dots, c_J \in \mathbb{N}$ with
$$g = u_0^{c_0}u_1^{c_1} \cdots u_J^{c_J}\varepsilon, \qquad \varepsilon \in S_{J+1}^\times.$$
4. Let $J \ge 0$. For each $i \le J$ there is $\eta_i \in S_{J+1}^\times$ with $u_i = u_J^{2^{J-i}}\eta_i$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* Part 1. We use induction on $j$. For $j = 0$, $k(y, x/y^2) = k(x, y) = F$. Assume that $k(u_j, u_{j+1}) = F$. Then $u_j, u_{j+1}$ are algebraically independent, because $F$ has transcendence degree 2. So $u_{j+1} \ne 0$, and $u_{j+2}$ is defined and lies in $F$. From the definition, $u_j = u_{j+1}^2(1 + u_{j+2})$. So $u_j \in k(u_{j+1}, u_{j+2})$, and $k(u_{j+1}, u_{j+2}) \supseteq k(u_j, u_{j+1}) = F$. This proves $k(u_{j+1}, u_{j+2}) = F$. Now $u_j = u_{j+1}^2 + u_{j+1}^2u_{j+2} = u_{j+1}^2 + v_{j+1}$, and $u_{j+1}(u_{j+1} + w_{j+1}) = u_{j+1}^2 + u_{j+1}^2u_{j+2} = u_j$. The formulas $v_j = u_jw_j$ and $w_j = u_ju_{j+1}$ are the definitions. Since $v_{j+1} = u_j - u_{j+1}^2$, the rings $k[u_j, u_{j+1}]$ and $k[u_{j+1}, v_{j+1}]$ are equal.

Part 2. By part 1, $k[u_{j+1}, v_{j+1}] = k[u_j, u_{j+1}]$, and the ideals $(u_{j+1}, v_{j+1})$ and $(u_j, u_{j+1})$ of this ring are equal. This gives the formula for $S_{j+1}$, and $S_0 = k[y, x]_{(y, x)}$. Apply Lemma 11.18.4, part 1, to $(a, z) = (u_j, w_j)$, with $b = u_jw_j = v_j$. The elements $u_j, w_j$ are algebraically independent, because $k(u_j, w_j)$ contains $u_{j+1} = w_j/u_j$, so it is $F$. This gives $S_j \subseteq S'_j$. Apply it again to $(a, z) = (u_j, u_{j+1})$, with $b = u_ju_{j+1} = w_j$. This gives $S'_j \subseteq S_{j+1}$. The lemma also gives the other properties.

Part 3. Put $g_0 = g$. Let $j \ge 0$ and $0 \ne g_j \in S_j$. Put $e_j = \operatorname{ord}_{S_j}(g_j)$. Lemma 11.18.4 for $(a, b, z) = (u_j, v_j, w_j)$ gives $g'_j \in S'_j$ with $g_j = u_j^{e_j}g'_j$. Put $e'_j = \operatorname{ord}_{S'_j}(g'_j)$. Lemma 11.18.4 for $(a, b, z) = (u_j, w_j, u_{j+1})$ gives $g_{j+1} \in S_{j+1}$ with $g'_j = u_j^{e'_j}g_{j+1}$. The lemma also gives
$$e'_j \le e_j, \qquad e_{j+1} \le I_{u_j}(g_{j+1}) \le e'_j, \qquad (1)$$
where $I_{u_j}(g_{j+1})$ is the order of the image of $g_{j+1}$ in $S_{j+1}/u_jS_{j+1} = k[u_{j+1}]_{(u_{j+1})}$. So $g = u_0^{e_0 + e'_0} \cdots u_j^{e_j + e'_j}g_{j+1}$ for each $j$.

We claim that $e_j + e'_j \le e'_{j-1}$ for each $j \ge 1$. In $S'_j$ we have $u_{j-1} = u_j(u_j + w_j)$ by part 1. The elements $u_j + w_j, u_j$ generate the maximal ideal of $S'_j$, so they are a regular system of parameters. Let $\pi : S'_j \to S'_j/(u_j + w_j)S'_j$. Since $k[u_j, w_j]/(u_j + w_j) = k[u_j]$, the target is $k[u_j]_{(u_j)}$. On $S_j = k[u_{j-1}, u_j]_{(u_{j-1}, u_j)}$ the map $\pi$ kills $u_{j-1}$ and sends $u_j$ to $u_j$. So it induces a map from $S_j/u_{j-1}S_j = k[u_j]_{(u_j)}$ to $k[u_j]_{(u_j)}$ that is the identity on $k[u_j]$, so it is the identity. Hence, with $(\ast)$ for $s = u_j + w_j$ in $S'_j$,
$$I_{u_{j-1}}(g_j) = \operatorname{ord}_{u_j}\pi(u_j^{e_j}g'_j) = e_j + \operatorname{ord}_{u_j}\pi(g'_j) \ge e_j + \operatorname{ord}_{S'_j}(g'_j) = e_j + e'_j.$$
By (1) for $j - 1$, $I_{u_{j-1}}(g_j) \le e'_{j-1}$. This proves the claim.

Let $j \ge 1$ with $e'_j \ge 1$. Then $e_j \ge e'_j \ge 1$ by (1), so $e'_{j-1} \ge e_j + e'_j > e'_j$. So the sequence $e'_0, e'_1, \dots$ decreases strictly as long as it is positive, and $e'_J = 0$ for some $J \le e'_0$. Then $e_{J+1} \le e'_J = 0$ by (1), so $g_{J+1}$ is a unit of $S_{J+1}$. Put $c_i = e_i + e'_i$ and $\varepsilon = g_{J+1}$.

Part 4. We use descending induction on $i$. For $i = J$ put $\eta_J = 1$. Let $i \le J - 1$. By part 1, $u_i = u_{i+1}^2(1 + u_{i+2})$. Here $i + 2 \le J + 1$, so $u_{i+2}$ lies in the maximal ideal of $S_{i+2}$, hence in the maximal ideal of $S_{J+1}$, because the inclusions of part 2 are local. So $1 + u_{i+2}$ is a unit of $S_{J+1}$, and $\eta_i = \eta_{i+1}^2(1 + u_{i+2})$ works. $\square$

**Proposition 11.18.6 (the valuation).** Let $V = \bigcup_jS_j$.

1. $V$ is a valuation ring of $F$ that contains $k$, with residue field $k$. It dominates each $S_j$ and each $S'_j$.
2. Let $\nu$ be the valuation of $V$. Its value group is isomorphic, as an ordered group, to $\mathbb{Z}[1/2] \subseteq \mathbb{R}$, by an isomorphism with $\nu(u_j) = 2^{1-j}$. So $\nu$ has rank one, and
$$\nu(y) = 2, \qquad \nu(x) = 5, \qquad \nu(v_j) = 5 \cdot 2^{-j}, \qquad \nu(w_j) = 3 \cdot 2^{-j}.$$
3. $(F, \nu) \in \mathcal{C}(2, k)$, with $\operatorname{rr}\Gamma_F = 1$ and $s = 1$. The group $\Gamma_F$ is not finitely generated. So $(F, \nu)$ is a pair of Lemma 11.17.2, with $M = F$.
4. The quadratic sequence $(R_i)$ of $S_0$ along $\nu$ is $R_{2j} = S_j$ and $R_{2j+1} = S'_j$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. We do not claim that the valuation is new.

*Proof.* Part 1. By Lemma 11.18.5, part 2, $V$ is the union of a chain of local rings with local inclusions. So it is a local ring, its maximal ideal is the union of the maximal ideals, and its residue field is the union of the residue fields, which is $k$. Let $0 \ne \varphi \in F$. Write $\varphi = g/h$ with $g, h \in k[x, y] \subseteq S_0$. Lemma 11.18.5, part 3, applies to $g$ and to $h$. We can take the same $J$ for both, because a unit of $S_{J+1}$ is a unit of each later $S_{J'+1}$, and then we put $c_i = 0$ for $J < i \le J'$. By part 4 of the lemma, $\varphi = u_J^N\eta$ with $N \in \mathbb{Z}$ and $\eta \in S_{J+1}^\times$. If $N \ge 0$, then $\varphi \in S_{J+1} \subseteq V$. If $N < 0$, then $\varphi^{-1} \in V$. So $V$ is a valuation ring. It contains $S_0 \supseteq k$. The maximal ideal of $V$ meets $S_j$ in the maximal ideal of $S_j$, because the inclusions are local. The same holds for $S'_j \subseteq S_{j+1}$.

Part 2. Let $\Gamma = F^\times/V^\times$ with its order. Each $u_j$ lies in the maximal ideal of $V$, so $\nu(u_j) > 0$. Since $u_j = u_{j+1}^2(1 + u_{j+2})$ with $1 + u_{j+2} \in V^\times$, we have $\nu(u_j) = 2\nu(u_{j+1})$. Define $\lambda : \mathbb{Z}[1/2] \to \Gamma$ by $\lambda(N2^{1-j}) = N\nu(u_j)$ for $N \in \mathbb{Z}$ and $j \ge 0$. It is well defined, because $N2^{1-j} = 2N2^{1-(j+1)}$ and $N\nu(u_j) = 2N\nu(u_{j+1})$. It is a homomorphism. By part 1 each element of $\Gamma$ is $N\nu(u_J)$ for some $N$ and $J$, so $\lambda$ is onto. The group $\Gamma$ is torsion free, and $N\nu(u_j) > 0$ if and only if $N > 0$. So $\lambda$ preserves the order, and it is injective. The values follow: $y = u_0$, $x = v_0 = u_0^2u_1$, $v_j = u_j^2u_{j+1}$ and $w_j = u_ju_{j+1}$, so $\nu(x) = 4 + 1$, $\nu(v_j) = 2^{2-j} + 2^{-j}$ and $\nu(w_j) = 2^{1-j} + 2^{-j}$.

Part 3. The field $F$ has transcendence degree 2 over $k$, $\nu$ has rank one by part 2, and $F\nu = k$ by part 1. So $(F, \nu) \in \mathcal{C}(2, k)$. The group $\mathbb{Z}[1/2]$ has the rational rank one, so $s = 2 - 1 = 1$. A finitely generated subgroup of $\mathbb{Q}$ is cyclic, and $\mathbb{Z}[1/2]$ is not cyclic, because for each $\gamma > 0$ in it, $\gamma/2$ lies in it too. So $\Gamma_F$ is not finitely generated.

Part 4. We have $R_0 = S_0$. Assume that $R_{2j} = S_j$. The regular system $u_j, v_j$ of $S_j$ has $\nu(u_j) = 2^{1-j} < 5 \cdot 2^{-j} = \nu(v_j)$. So Volume 5, Definition 1.1.2, takes $B = S_j[v_j/u_j] = S_j[w_j]$, and $R_{2j+1} = B_\mathfrak{n}$ with $\mathfrak{n} = \mathfrak{m}_\nu \cap B$. We have $k[u_j, w_j] \subseteq B \subseteq S'_j$. The ideal $\mathfrak{n} \cap k[u_j, w_j]$ is a proper ideal that contains $u_j$ and $w_j$, because both have a positive value. So it is the maximal ideal $(u_j, w_j)$, and each element of $k[u_j, w_j] \setminus (u_j, w_j)$ is a unit of $B_\mathfrak{n}$. So $S'_j \subseteq B_\mathfrak{n}$. Conversely, an element of $B \setminus \mathfrak{n}$ is an element of $S'_j$ with the value $0$. Since $\nu$ dominates $S'_j$, it is a unit of $S'_j$. So $B_\mathfrak{n} \subseteq S'_j$, and $R_{2j+1} = S'_j$. In the same way, the regular system $u_j, w_j$ of $S'_j$ has $\nu(u_j) = 2^{1-j} < 3 \cdot 2^{-j} = \nu(w_j)$, and $w_j/u_j = u_{j+1}$. The same argument with $k[u_j, u_{j+1}] \subseteq S'_j[u_{j+1}] \subseteq S_{j+1}$ gives $R_{2j+2} = S_{j+1}$. $\square$

The construction uses no hypothesis on $k$ or on the characteristic. The proof of part 3 of Lemma 11.18.5 is the usual proof that the order of the strict transform drops under quadratic transforms along a valuation. The inequality $e_j + e'_j \le e'_{j-1}$ is a proximity inequality. The points of $S_j$ and of $S'_j$ both lie on the curve $u_{j-1} = 0$, which is the exceptional curve of the blow-up of the point of $S'_{j-1}$, and its strict transform.

### The main theorem

**Theorem 11.18.7 (bounded contact).** Let $(F, \nu)$ be the pair of Proposition 11.18.6, and let $A = k[x, y]$.

1. $A \subseteq \mathcal{O}_\nu$, the center of $\nu$ on $A$ is $(x, y)$, and the local ring at the center is $S_0$.
2. Let $A_1$ be an affine model of $F/k$ with $A \subseteq A_1 \subseteq \mathcal{O}_\nu$ whose local ring $R_1$ at the center of $\nu$ is regular. Then $R_1 = S_j$ or $R_1 = S'_j$ for some $j \ge 0$.
3. Each regular system of parameters of $S_j$ has a contact at most $5/2$, and $u_j, v_j$ has the contact $5/2$. Each regular system of parameters of $S'_j$ has a contact at most $3/2$, and $u_j, w_j$ has the contact $3/2$.
4. $\Theta(A) = 5/2$, and the supremum is attained by the parameters $y, x$ of $S_0$.

This statement is not in Lean. Part 2 uses Theorem 12.5.4, which is in Lean as `Singularity.Algebra.exists_quadraticTransform_chain`.

Status: result of this project, not in a journal. No outside referee has read this proof. Part 2 rests on Theorem 12.5.4, which is classical [Abh56].

*Proof.* Part 1. We have $\nu(x) = 5$ and $\nu(y) = 2$, so $A \subseteq \mathcal{O}_\nu$, and the center is a maximal ideal that contains $x$ and $y$. So it is $(x, y)$, and the local ring is $k[x, y]_{(x, y)} = S_0$.

Part 2. The center $P$ of $\nu$ on $A$ is the trace of the center $P_1$ on $A_1$. So the elements of $A \setminus P$ are units of $R_1 = (A_1)_{P_1}$, and $S_0 \subseteq R_1$. The ring $R_1$ dominates $S_0$, because $\mathfrak{m}_{R_1} \cap S_0 = \mathfrak{m}_\nu \cap S_0 = \mathfrak{m}_{S_0}$. By Proposition 11.2.5, part 4, $R_1$ has the dimension 2. Both $S_0$ and $R_1$ are local rings of affine surfaces that are models of $F/k$, they are regular of dimension 2, and $\nu$ dominates $R_1$. By Theorem 12.5.4, $R_1$ is a member of the quadratic sequence of $S_0$ along $\nu$. By Proposition 11.18.6, part 4, this member is some $S_j$ or some $S'_j$.

Part 3. In $S_j$ the maximal ideal is $(u_j, v_j)$ and $\nu(u_j) < \nu(v_j)$. So Lemma 11.18.3 applies with $u = u_j$, $v = v_j$ and $a = \nu(u_j) = 2^{1-j}$. The quotient $\nu(v_j)/\nu(u_j) = 5/2$ is not an integer, so part 3 of the lemma gives $b = \nu(v_j)$ and the largest contact $b/a = 5/2$, attained by $u_j, v_j$. In $S'_j$ the maximal ideal is $(u_j, w_j)$ and $\nu(w_j)/\nu(u_j) = 3/2$, which is not an integer. The same argument gives the largest contact $3/2$, attained by $u_j, w_j$.

Part 4. By part 2 each regular chart above $A$ lives on some $S_j$ or $S'_j$. By part 3 its contact is at most $5/2$. The parameters $y = u_0$, $x = v_0$ of $S_0$ have the contact $5/2$. $\square$

**Corollary 11.18.8 (the answer to Problem 11.17.7).** Let $(F, \nu)$ and $A = k[x, y]$ be as in Theorem 11.18.7, and let $M = F$. Let $f \in (x, y)^5 \setminus F^p$, for example $f = xy^4$.

1. $(F, \nu)$ is a pair of Lemma 11.17.2, and $M$, $A$ and $f$ are as in Definition 11.6.1.
2. Each regular chart above $A$ has $\min(\lceil\beta_0/2\rceil, \beta_1) \ge 3 > 5/2 \ge \theta$ for $f$.
3. So Problem 11.17.7 has no solution for this pair and these $M$, $A$ and $f$. The statement of Problem 11.17.7 is false.
4. $\mathrm{MJ}(F, \nu)$ holds, by Theorem 11.11.9. For $f = xy^4$ the data exist on $A$ itself: $J_{\{x, y\}}(f) = xy^4S_0$ and $J_{\{y\}}(f) = y^4S_0$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* Part 1. Proposition 11.18.6, part 3, gives the first claim. The ring $A$ is an affine model of $F/k$ in $\mathcal{O}_\nu$ with the regular local ring $S_0$ at the center, by Theorem 11.18.7, part 1. The element $xy^4$ lies in $(x, y)^5$. The derivation $\partial_x$ of $F = k(x, y)$ kills $F^p$, and $\partial_x(xy^4) = y^4 \ne 0$. So $xy^4 \notin F^p$, for each $p$.

Part 2. Corollary 11.18.2, part 1, applies with $N = 5 \ge 2\Theta(A) = 5$, by Theorem 11.18.7, part 4. Directly: $f \in \mathfrak{m}_{R_1}^5$ for each regular chart, so Proposition 11.18.1 gives $\min(\lceil\beta_0/2\rceil, \beta_1) \ge \lceil 5/2\rceil = 3$, and Theorem 11.18.7 gives $\theta \le 5/2$.

Part 3. Problem 11.17.7 asks for a regular chart above $A$ with $\min(\lceil\beta_0/2\rceil, \beta_1) < \theta$, for each pair of Lemma 11.17.2 and each $M$, $A$ and $f$ as in Definition 11.6.1. Part 2 shows that no such chart exists here.

Part 4. The set $\{y, x\}$ is a regular system of parameters of $S_0$. By Lemma 11.4.3, part 2, $J_{\{x, y\}}(f)$ is generated by $x\partial_xf = xy^4$ and $y\partial_yf = 4xy^4$, so it is $xy^4S_0$. The ideal $J_{\{y\}}(f)$ is generated by $y\partial_yf = 4xy^4$ and $\partial_xf = y^4$, so it is $y^4S_0$. $\square$

### The answer to the key question

The key question asks if, along blow-ups that raise the contact, the orders $\beta_0$ and $\beta_1$ grow slower than the contact. Corollary 11.18.8 answers it in the negative. In the example the blow-ups do not raise the contact above $5/2$ at all, and the orders of a fixed $f$ grow without bound. For $f = xy^4$ Example 11.18.10 below gives $f \in \mathfrak{m}_{S_j}^{3 \cdot 2^j}$ for $j \ge 1$. So $\min(\lceil\beta_0/2\rceil, \beta_1) \ge 3 \cdot 2^{j-1}$ on $S_j$ and on $S'_j$, while the contact stays at most $5/2$.

The exact obstruction is Corollary 11.18.2. Problem 11.17.7 asks for a condition on the pair $(t, y)$ and on two orders along one curve. Proposition 11.18.1 shows that these orders are large for each $f$ deep in the maximal ideal, whatever the structure of $f$. So a solution for all $f$ above $A$ needs $\Theta(A) = \infty$. Theorem 11.18.7 shows that $\Theta(A)$ can be finite for a pair of Lemma 11.17.2.

The obstruction is to the criterion of Theorem 11.17.5, part 4, and not to $\mathrm{MJ}$. It is not even an obstruction to divisors with one component: for $f = xy^4$ the divisor $\{y\}$ on $S_0$ gives $J_{\{y\}}(f) = y^4S_0$, although the criterion fails on every regular chart. The criterion uses only the orders of the two generators along the curve $C$, and Theorem 11.17.5, part 2, bounds the terms of degree at least 2 in $Y'$ by $T^{2c}$. For $f = xy^4$ with $t = y$ and $y_1 = x$ these terms vanish, and $J_{\{t\}}(f) = t^4S_0$, although $m = c + 4 > 2c$ for each allowed $c \in \{0, 1, 2\}$.

The pair has $n = 2$. For $n = 2$ the proof of $\mathrm{MJ}$ in Theorem 11.11.9 follows the quadratic sequence with divisors that grow. Section 11.17 aimed at the pairs of rational rank one with $n \ge 3$, where no such proof is known. The example shows that a proof for these pairs must use more than the criterion of Theorem 11.17.5, part 4, or must restrict to pairs and models with $\Theta(A) = \infty$.

### The open questions

**Problem 11.18.9 (unbounded reach).** Let $(F, \nu)$ be a pair of Lemma 11.17.2, and let $M$ and $A$ be as in Definition 11.6.1.

1. Find a criterion on $(M, \nu)$ and $A$ for $\Theta(A) = \infty$.
2. If $\Theta(A) = \infty$, does Problem 11.17.7 have a solution for each $f \in A \setminus M^p$?
3. For $n \ge 3$, is there a pair of Lemma 11.17.2 and an $A$ with $\Theta(A) < \infty$?

Status: open in this handbook. By Corollary 11.18.2, $\Theta(A) = \infty$ is necessary for a solution of Problem 11.17.7 for all $f$ above $A$. Theorem 11.18.7 gives a pair with $n = 2$ and $\Theta(A) = 5/2$. This statement is not in Lean.

For $n = 2$, Theorem 12.5.4, Lemma 11.11.1, part 3, and Lemma 11.18.3 reduce part 1 to the quadratic sequence of the local ring of $A$: $\Theta(A)$ is the supremum over the members $R_i$ of the sequence of the largest contact on $R_i$, and Lemma 11.18.3 computes this contact when $\nu(v)$ is not a multiple of $\nu(u)$. We expect that $\Theta(A) = \infty$ for the pairs whose sequence has long runs of quadratic transforms with the same parameter $u$, but we do not prove this. For $n \ge 3$ a regular model above $A$ need not lie on one sequence of blow-ups of points, and we know no analogue of Lemma 11.18.3.

### Worked examples

**Example 11.18.10 (the orders grow and the contact stays bounded).** Let $(F, \nu)$ be the pair of Proposition 11.18.6, and let $f = xy^4 = u_0^6u_1$.

On $S_0$ with $t = y$ and $y_1 = x$, the contact is $5/2$, and $f = YT^4$. So $f_0 = 0$, $\beta_0 = \infty$, $f_{e_1} = T^4$ and $\beta_1 = 4$. The minimum is $4 > 5/2$.

On $S_1$ with $t = u_1$ and $y_1 = v_1$, the contact is $\nu(v_1)/\nu(u_1) = 5/2$. By Lemma 11.18.5, part 1, $u_0 = u_1^2 + v_1$, so
$$f = u_0^6u_1 = (T^2 + Y)^6T.$$
So $f_0 = T^{13}$, $Tf_0' = 13T^{13}$, and $f_{e_1} = 6T^{11}$. If $p \ne 13$, then $\beta_0 = 13$, and if $p \ge 5$, then $\beta_1 = 11$. In all cases $\min(\lceil\beta_0/2\rceil, \beta_1) \ge 7$.

In general let $j \ge 1$. By Lemma 11.18.5, part 4, with $J = j - 1$, $u_0 = u_{j-1}^{2^{j-1}}\eta_0$ with a unit $\eta_0$ of $S_j$, and $u_{j-1}$ lies in the maximal ideal of $S_j$. So $u_0^6 \in \mathfrak{m}_{S_j}^{6 \cdot 2^{j-1}}$, and $f \in \mathfrak{m}_{S_j}^{3 \cdot 2^j}$. The same holds in $S'_j$, because $\mathfrak{m}_{S_j} \subseteq \mathfrak{m}_{S'_j}$. By Proposition 11.18.1, $\min(\lceil\beta_0/2\rceil, \beta_1) \ge 3 \cdot 2^{j-1}$ for each regular system of $S_j$ or $S'_j$, and Theorem 11.18.7 bounds the contact by $5/2$.

This statement is not in Lean.

**Example 11.18.11 (the strict transforms of $x^2 - y^5$).** Let $g = x^2 - y^5$. We follow the proof of Lemma 11.18.5, part 3.

1. In $S_0$, $g = v_0^2 - u_0^5$, so $e_0 = 2$. With $v_0 = u_0w_0$, $g = u_0^2(w_0^2 - u_0^3)$, so $g'_0 = w_0^2 - u_0^3$ and $e'_0 = 2$.
2. With $w_0 = u_0u_1$, $g'_0 = u_0^2(u_1^2 - u_0)$, so $g_1 = u_1^2 - u_0 = -v_1$ and $e_1 = 1$. With $v_1 = u_1w_1$, $g'_1 = -w_1$ and $e'_1 = 1$.
3. With $w_1 = u_1u_2$, $g_2 = -u_2$ and $e_2 = 1$. In $S_2$, $u_2$ is a parameter, so $g'_2 = -1$ and $e'_2 = 0$.

So $g = -u_0^4u_1^2u_2$, and $\nu(g) = 4 \cdot 2 + 2 \cdot 1 + 1/2 = 21/2$. The proximity inequalities read $e_1 + e'_1 = 2 \le e'_0 = 2$ and $e_2 + e'_2 = 1 \le e'_1 = 1$. As a check, $u_2 = u_0/u_1^2 - 1 = y^5/x^2 - 1$, so $-x^2u_2 = x^2 - y^5$, and $x^2 = u_0^4u_1^2$. Also $v_1 = u_0 - u_1^2 = (y^5 - x^2)/y^4$, so $\nu(x^2 - y^5) = \nu(v_1) + 4\nu(y) = 5/2 + 8$, in agreement.

This statement is not in Lean.

The elements $y$, $x$ and $x^2 - y^5$ have the values $2$, $5$ and $21/2$, and Exercise 3 adds $x^5 - y^2(x^2 - y^5)^2$ with the value $101/4$. Readers who know key polynomials [Mac36], [Vaq07] or the curves of maximal contact of a quadratic sequence [Spi90] will recognize a pattern. We do not prove that these elements are key polynomials, and no proof in this section uses them.

### Exercises

1. Let $R$, $t, y$ be as in the setting, with $M$ the field of fractions of $R$, and let $f = t^N$ with $N \ge 1$ and $p \mid N$. Compute $\beta_0$ and $\beta_1$. Show that the equality of Proposition 11.18.1 fails for this $f$. Show that $f \in M^p$, so this $f$ is excluded in Definition 11.6.1.
2. In the pair of Proposition 11.18.6, let $f = xy$, and take the parameters $t = y$, $y_1 = x$ of $S_0$. Compute $\beta_0$, $\beta_1$ and $\theta$. Show that Theorem 11.17.5, part 4, applies with $c = 1$, that the ring $R''$ of part 1 is $S'_0$, and that $J_{\{y\}}(xy) = y^2S'_0$.
3. Show that $u_2 = (y^5 - x^2)/x^2$ and $v_2 = (x^5 - y^2(x^2 - y^5)^2)/(x^4y^2)$. Deduce that $\nu(x^5 - y^2(x^2 - y^5)^2) = 101/4$.
4. Let $c \in k^\times$. Compute the contact of the regular systems $(y, x - cy^2)$, $(y + cx, x)$ and $(x, y)$ of $S_0$. Which of them reach the bound $5/2$ of Theorem 11.18.7?
5. Let $f = xy^4$. Compute $\beta_0$, $\beta_1$ and $\theta$ for the parameters $u_0, w_0$ of $S'_0$. Check the result against Example 11.18.10.
6. Let $R$ be as in Lemma 11.18.3, and assume that $\nu(v) = ja$ for some $j \ge 1$. Show that there is $c \in k^\times$ with $\nu(v - cu^j) > \nu(v)$. Deduce that the hypothesis of Lemma 11.18.3, part 3, can be reached by a change of $v$ when $b < \infty$.

### What this section does not prove

- It does not prove $\mathrm{MJ}(F, \nu)$ for any new pair. The pair of Proposition 11.18.6 has $n = 2$, and Theorem 11.11.9 gives $\mathrm{MJ}$ for it.
- It does not prove that Problem 11.17.7 fails for a pair with $n \ge 3$. It does not decide whether $\Theta(A)$ can be finite when $n \ge 3$ (Problem 11.18.9, part 3).
- It does not prove that $\Theta(A) = \infty$ is sufficient for a solution of Problem 11.17.7 (Problem 11.18.9, part 2).
- It does not show that divisors with one component fail. For $f = xy^4$ the divisor $\{y\}$ gives data on $S_0$ (Corollary 11.18.8, part 4).
- It does not prove that the elements of Example 11.18.11 and Exercise 3 are key polynomials.
- It gives no new case of local uniformization or of Target T7. Problem 11.17.8 stays open for $n \ge 3$.
- It does not prove Theorem 12.5.4, Volume 5, Definition 1.1.2, or the facts on regular local rings and separating transcendence bases of [Mat]. It uses them.

### Status

- Proposition 11.18.1 and Lemma 11.18.4 are elementary, and they are proved here in full. We do not claim that they are new.
- Corollary 11.18.2, Lemma 11.18.3, Lemma 11.18.5, Proposition 11.18.6, Theorem 11.18.7 and Corollary 11.18.8 are results of this project, proved here in full. Result of this project, not in a journal. No outside referee has read this proof.
- Theorem 11.18.7 uses Theorem 12.5.4, which is classical [Abh56] and is in Lean as `Singularity.Algebra.exists_quadraticTransform_chain`. It does not use another theorem of local uniformization.
- Corollary 11.18.8 shows that the statement of Problem 11.17.7 is false. Problem 11.18.9 is open in this handbook. Problem 11.17.8 is open in this handbook for $n \ge 3$.
- Examples 11.18.10 and 11.18.11 are elementary computations, checked by hand. The values $21/2$ and $101/4$ were checked twice: from the factorization of Lemma 11.18.5, part 3, and from the closed formulas for $u_2$ and $v_2$. This check is part of this project. It is not an outside referee.
- A referee check of this section read each proof again. It recomputed by hand the values $\nu(u_j)$, $\nu(v_j)$ and $\nu(w_j)$, the quadratic sequence of Proposition 11.18.6, part 4, both worked examples and the solutions of the exercises. It checked that Problem 11.17.7, as stated, covers the pairs of Lemma 11.17.2 with $n = 2$, so the pair of Proposition 11.18.6 is a counterexample to it, and that Lemma 11.18.3 bounds the contact of every regular system of parameters, also those where $t$ does not have the least value. It found no error in the numbered statements. It made the argument for the local inclusion in the proof of Lemma 11.18.4, part 1, explicit, and it corrected Exercise 1. This check is part of this project. It is not an outside referee.
- Nothing in this section is in Lean. The log Jacobian ideal is in Lean as `Singularity.derivationIdeal`.

### Notes and references

- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Section 14, regular local rings, in the setting and in Lemma 11.18.3. Section 26, separating transcendence bases over a perfect field, in Corollary 11.18.2.
- [Abh56] S. S. Abhyankar, On the valuations centered in a local domain, Amer. J. Math. 78 (1956). Used: through Theorem 12.5.4 and Volume 5, Theorem 1.2.6, in Theorem 11.18.7.
- [Spi90] M. Spivakovsky, Valuations in function fields of surfaces, Amer. J. Math. 112 (1990). Background: the sequence of blow-ups of points along a valuation of a surface, and curves of maximal contact. No result of [Spi90] is used in a proof.
- [Mac36] S. MacLane, A construction for absolute values in polynomial rings, Trans. Amer. Math. Soc. 40 (1936), 363-395. Background: the origin of key polynomials. No result of [Mac36] is used in a proof.
- [Vaq07] M. Vaquié, Extension d'une valuation, Trans. Amer. Math. Soc. 359 (2007), 3439-3481. Background: key polynomials for general valuations. No result of [Vaq07] is used in a proof.
- The valuation of Proposition 11.18.6 is a standard kind of example: a valuation of a surface given by an infinite sequence of quadratic transforms. We do not cite a source for this example, and we do not claim that it is new.
