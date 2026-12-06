---
title: Rigid processes of degree three and four
nodes: []
sources: [Mat, Kap42, Kuh10, Abh56s]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Rigid processes of degree three and four

Problem 11.47.11 asks if a formal toric process along a bounded arc can be infinite when $p = 2$, $m = 2$ and $F_0 = a_0 + a_1t + a_2t^2 + a_3t^3$ with $a_3 \ne 0$. This section answers the question, given the claim of Lemma 11.42.11: the answer is no (Corollary 11.50.5). Without the claim we prove that an infinite process of such an $F_0$ has the height $1$ from some pair on, so that the arc has an algebraic approximation to the order $\Lambda$ (Corollary 11.50.4). Both results hold for each $m \ge 1$ and for each $F_0$ with $\deg_t\pi(F_0) \le 3$. For $\deg_t\pi(F_0) = 4$ we show that an infinite process has the height $1$ from some pair on, or the constant height $4$ with the lines $\{(E_j, 0), (E_j - 4n_j, 4)\}$. The second case cannot occur if $w(a_3) \ne w(\pi(a_4)) + \Lambda$ (Theorem 11.50.7), for example if $a_3 = 0$ or if $\Lambda \notin w(\mathbb{Z}^m)$. The boundary case $w(a_3) = w(\pi(a_4)) + \Lambda$ stays open (Problem 11.50.8).

The main results are three theorems that use no claim. If $\deg_t\pi(F_0) \le 4$, no infinite process along a bounded arc keeps the height $3$ (Theorem 11.50.2) or the height $2$ (Theorem 11.50.3), and it keeps the height $4$ only if $w(a_3) = w(\pi(a_4)) + \Lambda$ (Theorem 11.50.7). Theorem 11.50.3 contains Theorem 11.47.8. The proofs find a cancellation of initial terms along the leading lines, and they end with the contraction of supports of Steps 6 and 7 of the proof of Theorem 11.47.8. We state this contraction as Lemma 11.50.1, with admissible coefficients, and with a second part for the components of the components of the arc, which the proof of Theorem 11.50.7 needs.

We tested the three directions of the task, and we say here what each of them gives. Direction (a), the Tschirnhaus shift $t \mapsto t + a_2/a_3$, removes the term of degree $2$ of a cubic. It is not a step of the process, but its content is in the element $y = F_0^{[2]} = a_2 + a_3t$ and in the identity $y^2 + a_1a_3 + a_2^2 = a_3F_0^{[1]}$ (Exercise 1). These two facts let us redo Steps 4 to 7 of the proof of Theorem 11.47.8 with new coefficients: the row $2$ of the process has a constant initial exponent $B^*$, and the first derivative changes along the arc only by the square $a_3\varepsilon_j^2$. Direction (b), a joint contraction for $\psi$ and its components, is Lemma 11.50.1 for linear expressions in $\psi$, its components and the components of its components. The products $\psi_\sigma\psi$ of Problem 11.47.11 need no quadratic contraction: after we recenter at $\psi_{<j}$, they become products of two small elements, and they lie above the bound. Direction (c), an infinite rigid process for a cubic, fails for a structural reason: by Theorem 11.50.3 no infinite process of a cubic along a bounded arc has the rigid shape of Problem 11.45.11, with no claim. Example 11.50.6 gives the finite rigid processes of degree $3$, of the heights $2$ and $3$, with any number of pairs.

The value of the section is limited, and we say so plainly. For $m \le 2$ local uniformization is known ([Abh56s] for $m = 1$, Volume 3, Theorem 4.1.5 for $m = 2$). So all results here are about the method of Sections 11.38, 11.40, 11.42, 11.45 and 11.47. None of them gives a new case of local uniformization, of the property M or of Target T7.

### The setting

We use the Setting and the notation of Sections 11.42, 11.45 and 11.47, and from now on $p = 2$. So $k$ is algebraically closed of characteristic $2$, $w \colon \mathbb{Z}^m \to \mathbb{R}$ is injective with $w(e_i) > 0$, $\mathcal{H}$ is the Hahn field, and $\mathcal{S} \subseteq \mathcal{H}$ is the field of admissible series (Lemma 11.42.3, part 2). The field $\mathcal{S}$ contains $k(x)$, and an admissible series has only finitely many exponents of value less than a given real number. The arc is $\psi = \sum_{i\ge0}c_ix^{M_{i+1}}$ with $c_i \in k^\times$, $n_j = M_{j+1} - M_j$, $\gamma_j = w(M_{j+1})$ and the bound $\Lambda = \lim_j\gamma_j$. We assume that $\psi$ is bounded, so $\Lambda < \infty$. We write $G(\phi)$ for $G(x, \phi)$, and we put $\varepsilon_j = \psi - \psi_{<j}$. It has the initial term $c_jx^{M_{j+1}}$ and the value $\gamma_j$. For a formal toric process $(F_j)$ of $(\psi, F_0)$ we use $\Psi_j$, $g_j$, $h_j$, $E_j$, the leading line, its kind and $\hat f = F_0(\psi)$ as in Sections 11.45 and 11.47. The height $h_j$ is the largest last coordinate of a point of the leading line (Section 11.40). We use the convention $w(0) = \infty$.

*Components.* As in Section 11.47 we write $\phi = \sum_{\sigma\in C_2}x^\sigma\phi_\sigma^2$ for $\phi \in \mathcal{H}$, with $C_2 = \{0, 1\}^m$, and $e_\rho$ for the projection to the class $\rho$, and $\pi = \sum_{\rho\ne0}e_\rho$. We use these facts. The maps $e_\rho$ and $\pi$ are $\mathcal{H}^2$-linear and do not decrease values. We have $w(\phi_\sigma) \ge (w(\phi) - w(\sigma))/2$ for each $\sigma$. The components of a Laurent polynomial are Laurent polynomials. The components of an element of $k(x)$ lie in $k(x)$: if $\phi = A/B$ with $A, B \in k[x]$, then $\phi = AB/B^2$, so $\phi_\sigma = (AB)_\sigma/B$. We write $\psi_{<j,\sigma}$ and $\varepsilon_{j,\sigma}$ for the components of $\psi_{<j}$ and $\varepsilon_j$. So $\psi_\sigma = \psi_{<j,\sigma} + \varepsilon_{j,\sigma}$ and $w(\varepsilon_{j,\sigma}) \ge (\gamma_j - w(\sigma))/2$. For $\sigma, \rho \in C_2$ the operations $\sigma \oplus \rho$ and $\sigma \setminus \rho$ of Section 11.47 satisfy
$$\sigma + (\sigma \oplus \rho) = \rho + 2(\sigma \setminus \rho), \qquad w(\sigma \setminus \rho) + \frac{w(\rho) - w(\sigma \oplus \rho)}{2} = \frac{w(\sigma)}{2}.$$
The first identity is that of Section 11.47. The second one follows from the second identity of Section 11.47, if we take values and divide by $2$.

*Polynomials of degree four.* By Exercise 11.47.5 the process and $\pi(\hat f)$ depend only on $\pi(F_0)$. So if $\deg_t\pi(F_0) \le 4$, we may assume $F_0 = \pi(F_0)$ and write
$$F_0 = a_0 + a_1t + a_2t^2 + a_3t^3 + a_4t^4, \qquad a_l \in k[x^{\pm1}].$$
Then $a_0$, $a_2$ and $a_4$ have no exponent in $2\mathbb{Z}^m$. In characteristic $2$ the Hasse derivatives are
$$F_0^{[1]} = a_1 + a_3t^2, \qquad F_0^{[2]} = a_2 + a_3t, \qquad F_0^{[3]} = a_3, \qquad F_0^{[4]} = a_4,$$
because $\binom{3}{2} = 3$, $\binom{4}{2} = 6$ and $\binom{4}{3} = 4$. We write $y = F_0^{[2]}$ and $y_{<j} = y(\psi_{<j}) = a_2 + a_3\psi_{<j}$. The element $F_0^{[1]}$ has only even powers of $t$. So Taylor's formula, which is exact in degree $4$, gives the two identities
$$F_0^{[1]}(\psi) = F_0^{[1]}(\psi_{<j}) + a_3\varepsilon_j^2, \qquad \hat f = F_0(\psi_{<j}) + y_{<j}\varepsilon_j^2 + \varepsilon_jF_0^{[1]}(\psi) + a_4\varepsilon_j^4.$$
For the second one, the terms $F_0^{[1]}(\psi_{<j})\varepsilon_j + a_3\varepsilon_j^3$ of Taylor's formula are $\varepsilon_jF_0^{[1]}(\psi)$ by the first one.

*Rows.* The row $l$ of $\Psi_j$ is $F_0^{[l]}(\psi_{<j})x^{lM_j}T^l$. For odd $l$ the map $\pi$ keeps it. For even $l$ the monomial $x^{lM_j}T^l$ has its exponent in $2\mathbb{Z}^{m+1}$, so the row $l$ of $\pi(\Psi_j)$ is $\pi(F_0^{[l]}(\psi_{<j}))x^{lM_j}T^l$. The smallest value of the row $l$ of $\pi(\Psi_j)$ for $w_{1,j}$ is the value of its coefficient plus $l\gamma_j$. By Lemma 11.45.1, part 3, the leading line is the set of the points of the smallest value $g_j$ of $\pi(\Psi_j)$. So a point of the line in the row $l$ is the initial term of this row, with the value $g_j$, and a row with no point on the line has a value larger than $g_j$.

*Polynomials of the classes.* As in Section 11.47, $F_0 = P + tQ$ with $P = a_0 + a_2t^2 + a_4t^4$ and $Q = a_1 + a_3t^2 = F_0^{[1]}$. Write $a_l = \sum_\rho x^\rho a_{l,\rho}^2$ with $a_{l,\rho} \in k[x^{\pm1}]$. Then $P_\rho = a_{0,\rho} + a_{2,\rho}t + a_{4,\rho}t^2$ and $Q_\rho = a_{1,\rho} + a_{3,\rho}t$. By Lemma 11.47.1, part 2, $e_\rho(\hat f) = x^\rho R_\rho^2$ with
$$R_\rho = P_\rho(\psi) + \sum_\sigma x^{\sigma\setminus\rho}\psi_\sigma Q_{\sigma\oplus\rho}(\psi).$$
By Lemma 11.47.1, part 3, applied to $Q$, we have $e_\tau(Q(\phi)) = x^\tau Q_\tau(\phi)^2$ for each $\phi \in \mathcal{H}$ and each $\tau$. Finally $2w(a_{l,\rho}) + w(\rho) = w(e_\rho(a_l)) \ge w(a_l)$.

### The contraction of supports

**Lemma 11.50.1 (a contraction of supports).** Let $p = 2$, $m \ge 1$, let $\psi$ be a bounded arc with the bound $\Lambda$, and let $\alpha \in \mathcal{S}$.

1. Let $\mu_\sigma \in \mathcal{S}$ for $\sigma \in C_2$, with $w(\mu_\sigma) \ge (\Lambda + w(\sigma))/2$ for each $\sigma$ with $\mu_\sigma \ne 0$. Then
$$w\Big(\psi + \alpha + \sum_{\sigma\in C_2}\mu_\sigma\psi_\sigma\Big) < \Lambda.$$
In particular $w(\psi + \alpha) < \Lambda$ for each $\alpha \in \mathcal{S}$.
2. Let $\mu_\sigma$ be as in part 1, and let $\chi_{\sigma,\tau} \in \mathcal{S}$ for $\sigma, \tau \in C_2$, with $w(\chi_{\sigma,\tau}) \ge (3\Lambda + w(\sigma) + 2w(\tau))/4$ for each $(\sigma, \tau)$ with $\chi_{\sigma,\tau} \ne 0$. Let $\psi_{\sigma,\tau} = (\psi_\sigma)_\tau$ be the components of the components. Then
$$w\Big(\psi + \alpha + \sum_{\sigma\in C_2}\mu_\sigma\psi_\sigma + \sum_{\sigma,\tau\in C_2}\chi_{\sigma,\tau}\psi_{\sigma,\tau}\Big) < \Lambda.$$

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. Part 1 is Steps 6 and 7 of the proof of Theorem 11.47.8 with admissible coefficients, and part 2 adds a second level to the same argument. It uses Lemma 11.42.3. It uses no claim.

*Proof.* Part 1 is part 2 with $\chi_{\sigma,\tau} = 0$ for all $\sigma, \tau$. We prove part 2. Let $\theta$ be the element on the left, and assume that $w(\theta) \ge \Lambda$. Let $A$ be an exponent of $\psi$. Then $A = M_{i+1}$ for some $i$, and $w(A) = \gamma_i < \Lambda$. So the coefficient of $\theta$ at $A$ is $0$, while the coefficient of $\psi$ at $A$ is $c_i \ne 0$. So $A$ is an exponent of $\alpha$, of some $\mu_\sigma\psi_\sigma$ or of some $\chi_{\sigma,\tau}\psi_{\sigma,\tau}$. The exponents of $\psi_\sigma$ are the $(A' - \sigma)/2$, where $A'$ runs over the exponents of $\psi$ in the class of $\sigma$. So the exponents of $\psi_{\sigma,\tau}$ are the $(A' - \sigma - 2\tau)/4$, where $A'$ runs over the exponents of $\psi$ with $A' - \sigma - 2\tau \in 4\mathbb{Z}^m$. In the second case $A = L + (A' - \sigma)/2$, with an exponent $L$ of $\mu_\sigma$ and an exponent $A'$ of $\psi$, and
$$w(A) = w(L) + \frac{w(A') - w(\sigma)}{2} \ge \frac{\Lambda + w(A')}{2}, \quad \text{so} \quad \Lambda - w(A') \ge 2(\Lambda - w(A)) > 0.$$
In the third case $A = L + (A' - \sigma - 2\tau)/4$, with an exponent $L$ of $\chi_{\sigma,\tau}$ and an exponent $A'$ of $\psi$, and
$$w(A) = w(L) + \frac{w(A') - w(\sigma) - 2w(\tau)}{4} \ge \frac{3\Lambda + w(A')}{4}, \quad \text{so} \quad \Lambda - w(A') \ge 4(\Lambda - w(A)) \ge 2(\Lambda - w(A)) > 0.$$
Start at an exponent $A_0$ of $\psi$. If $A_0$ is an exponent of $\alpha$, stop. If not, choose $A_1 = A'$ as above, and continue. Then $\Lambda - w(A_s) \ge 2^s(\Lambda - w(A_0))$, and $\Lambda - w(A_s) \le \Lambda - \gamma_0$, because each exponent of $\psi$ has a value at least $\gamma_0$. So the chain stops after finitely many steps, at an element of the set $T_0$ of the exponents of $\psi$ that are exponents of $\alpha$. The elements of $T_0$ have values less than $\Lambda$, and $\alpha$ is admissible, so $T_0$ is finite.

Each $L$ in a chain satisfies $w(L) < \Lambda + w(\sigma)/2$ in the second case and $w(L) < \Lambda + (w(\sigma) + 2w(\tau))/4$ in the third case, because $w(A) < \Lambda$ and $w(A') \ge \gamma_0 > 0$. The $\mu_\sigma$ and the $\chi_{\sigma,\tau}$ are admissible, so these $L$ form a finite set. Let $|A|$ be the largest absolute value of the coordinates of $A$, let $C' = 1 + \max|L|$ over these $L$, or $C' = 1$ if there is no such $L$, and let $C_0 = \max_{A\in T_0}|A|$, or $0$ if $T_0$ is empty. In the second case $|A_s| \le |L| + (|A_{s+1}| + 1)/2$, and in the third case $|A_s| \le |L| + (|A_{s+1}| + 3)/4 \le |L| + 1 + |A_{s+1}|/2$. So along each chain $|A_s| \le C' + |A_{s+1}|/2$. Let $C = \max(C_0, 2C')$. If $|A_{s+1}| \le C$, then $|A_s| \le C' + C/2 \le C$. The last element of each chain lies in $T_0$, so by induction backwards along the chain $|A_0| \le C$. So all exponents of $\psi$ lie in a finite set. But $\psi$ has infinitely many exponents, because their values $\gamma_i$ increase strictly. This is a contradiction. $\square$

The lemma says that a bounded arc is far from each linear expression in itself and its components, if the coefficients are admissible and small enough. The bound $(\Lambda + w(\sigma))/2$ is the one of Step 5 of the proof of Theorem 11.47.8. The two theorems below reduce an infinite process of constant height $3$ or $2$ to such an expression, and Theorem 11.50.7 reduces a process of constant height $4$ to an expression as in part 2.

### Constant height three

**Theorem 11.50.2 (no constant height three).** Let $p = 2$, $m \ge 1$, let $w$ be any injective homomorphism with $w(e_i) > 0$, let $F_0 \in k[x^{\pm1}, t] \setminus k[x^{\pm2}, t^2]$ with $\deg_t\pi(F_0) \le 4$, and let $\psi$ be a bounded arc. Then no infinite formal toric process of $(\psi, F_0)$ has $h_j = 3$ for all large $j$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Lemmas 11.40.3, 11.45.1, 11.45.3 and 11.50.1 and Exercise 11.47.5. It uses no claim.

*Proof.* Assume that the process is infinite and that $h_j = 3$ for each $j \ge J$. By the setting we may assume $F_0 = \pi(F_0) = \sum_{l\le4}a_lt^l$. Let $j \ge J$. The pair $j$ does not stop, and $h_{j+1} = h_j = 3$.

Step 1: the line has a point in the row $3$ with a coefficient $v \in k^\times$, and a point in the row $1$ with the coefficient $vc_j^2$. Let the terms of the smallest value of $\pi(\Psi_j)$ be $\sum_{l\in S_j}u_lx^{E_j-ln_j}T^l$. If the line is of the first kind, Lemma 11.45.3 gives $l_0 = 0$ and, up to a factor in $k^\times$ (Lemma 11.45.1, part 3), the polynomial
$$q = u(\zeta + c_j)^3 = u(\zeta^3 + c_j\zeta^2 + c_j^2\zeta + c_j^3).$$
So $u_3 = u$ and $u_1 = uc_j^2$. If the line is of the second kind, it has no point in an even row (Lemma 11.45.3), and its height is $3$. So $S_j \subseteq \{1, 3\}$ and $3 \in S_j$. With the choice $s = l_0$ in Definition 11.38.7, part 4, the Laurent polynomial of the line is $Q = u_1\zeta + u_3\zeta^3$, with $u_1 = 0$ if $1 \notin S_j$. In characteristic $2$
$$Q' = u_1 + u_3\zeta^2 = \big(u_1^{1/2} + u_3^{1/2}\zeta\big)^2.$$
So the order of $Q'$ at $c_j$ is $2$ if $u_1 = u_3c_j^2$, and $0$ if not. As in the proof of Lemma 11.45.3, Lemma 11.40.3, part 2, gives $3 = h_{j+1} \le \mu = 1 + \operatorname{ord}_{c_j}Q'$. So $u_1 = u_3c_j^2$, and the claim holds with $v = u_3$.

Step 2: the rows $3$ and $1$. The row $3$ of $\pi(\Psi_j)$ is $a_3x^{3M_j}T^3$, because $F_0^{[3]} = a_3$ and $3$ is odd. So $a_3 \ne 0$. Let $ax^K$ be the initial term of $a_3$, and $\kappa = w(K)$. The point of the line in the row $3$ is the initial term of this row, so $E_j - 3n_j = K + 3M_j$ and $v = a$. Hence $E_j = K + 3M_{j+1}$ and $g_j = \kappa + 3\gamma_j$. The point of the line in the row $1$ is $(E_j - n_j, 1) = (K + 2M_{j+1} + M_j, 1)$, and it is the initial term of the row $1$, which is $F_0^{[1]}(\psi_{<j})x^{M_j}T$. So $F_0^{[1]}(\psi_{<j})$ has the initial term $ac_j^2x^{K+2M_{j+1}}$.

Step 3: a cancellation. By the setting, $F_0^{[1]}(\psi) = F_0^{[1]}(\psi_{<j}) + a_3\varepsilon_j^2$. The initial term of $a_3\varepsilon_j^2$ is $ax^K \cdot c_j^2x^{2M_{j+1}}$, the initial term of $F_0^{[1]}(\psi_{<j})$. In characteristic $2$ the two terms cancel, so $w(F_0^{[1]}(\psi)) > \kappa + 2\gamma_j$. This holds for each $j \ge J$, so
$$w(a_1 + a_3\psi^2) \ge \kappa + 2\Lambda.$$

Step 4: a contradiction. Put $\phi = a_1/a_3 \in k(x)$. Then $w(\psi^2 + \phi) \ge 2\Lambda$. The element $\psi^2$ lies in the class $0$, so $e_0(\psi^2 + \phi) = \psi^2 + \phi_0^2 = (\psi + \phi_0)^2$. The map $e_0$ does not decrease values, so $w(\psi + \phi_0) \ge \Lambda$. By the setting $\phi_0 \in k(x) \subseteq \mathcal{S}$. This contradicts Lemma 11.50.1, part 1. $\square$

The proof uses $\deg_t\pi(F_0) \le 4$ in Step 2, where the row $3$ has the constant coefficient $a_3$, and in Step 3, where the first derivative changes along the arc by $a_3\varepsilon_j^2$ only. Exercise 2 extends the theorem to $\deg_t\pi(F_0) \le 6$.

### Constant height two

**Theorem 11.50.3 (no constant height two).** Let $p = 2$, $m \ge 1$, let $w$ be any injective homomorphism with $w(e_i) > 0$, let $F_0 \in k[x^{\pm1}, t] \setminus k[x^{\pm2}, t^2]$ with $\deg_t\pi(F_0) \le 4$, and let $\psi$ be a bounded arc. Then no infinite formal toric process of $(\psi, F_0)$ has $h_j = 2$ for all large $j$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Lemmas 11.45.1, 11.45.3, 11.47.1, 11.47.2 and 11.50.1 and Exercise 11.47.5. It uses no claim.

*Proof.* Assume that the process is infinite and that $h_j = 2$ for each $j \ge J$. By the setting we may assume $F_0 = \pi(F_0) = \sum_{l\le4}a_lt^l$. Put $\kappa = w(a_3)$, so $\kappa = \infty$ if $a_3 = 0$.

Step 1: the lines. A line of the second kind has no point in an even row (Lemma 11.45.3), so its height is odd. So for $j \ge J$ the line is of the first kind. Lemma 11.45.3 gives $l_0 = 0$ and $q = u(\zeta + c_j)^2 = u(\zeta^2 + c_j^2)$. So the line is $\{(E_j, 0), (E_j - 2n_j, 2)\}$. By Lemma 11.47.2, $\pi(F_0(\psi_{<j}))$ has the value $g_j$ and the initial exponent $E_j$, and the class $\rho^*$ of $E_j$ is not $0$ and does not depend on $j \ge J$. Let $u_{j,0}$ be the coefficient of $x^{E_j}$ in $\pi(F_0(\psi_{<j}))$.

Step 2: the rows. The row $2$ of $\pi(\Psi_j)$ is $\pi(y_{<j})x^{2M_j}T^2$. Let $b_jx^{B_j}$ be the initial term of $\pi(y_{<j})$. The point of the line in the row $2$ gives $E_j - 2n_j = B_j + 2M_j$, so $E_j = B_j + 2M_{j+1}$. The polynomial of the line is $u_{j,0} + b_j\zeta^2$, up to a factor in $k^\times$, and it vanishes at $c_j$, so $u_{j,0} = b_jc_j^2$. By Lemma 11.45.3, part 2, $E_{j+1} = E_j + 2n_{j+1} = B_j + 2M_{j+2}$, so $B_{j+1} = B_j$. Let $B^*$ be this exponent and $\beta = w(B^*)$. So $g_j = \beta + 2\gamma_j$, and $B^*$ lies in the class $\rho^*$. The rows $1$, $3$ and $4$ have no point on the line, so their values are larger than $g_j$. With $a_4 = \pi(a_4)$ this gives, for each $j \ge J$,
$$w(F_0^{[1]}(\psi_{<j})) > \beta + \gamma_j, \qquad \kappa + 3\gamma_j > \beta + 2\gamma_j, \qquad w(a_4) + 4\gamma_j > \beta + 2\gamma_j.$$
Put $\delta = \beta - \kappa$, so $\delta = -\infty$ if $a_3 = 0$. The second inequality for $j = J$ gives $\delta < \gamma_J < \Lambda$, and the third gives $w(a_4) > \beta - 2\gamma_J$.

Step 3: the value of $\pi(\hat f)$. First, by the setting, $F_0^{[1]}(\psi) = F_0^{[1]}(\psi_{<j}) + a_3\varepsilon_j^2$. The first term has a value larger than $\beta + \gamma_j$. The second term has the value $\kappa + 2\gamma_j > \beta + \gamma_j$, because $\delta < \gamma_j$. So $w(F_0^{[1]}(\psi)) > \beta + \gamma_j$ for each $j \ge J$, and
$$w(F_0^{[1]}(\psi)) \ge \beta + \Lambda.$$
Next we apply $\pi$ to the second identity of the setting. The map $\pi$ is $\mathcal{H}^2$-linear, so
$$\pi(\hat f) = \pi(F_0(\psi_{<j})) + \pi(y_{<j})\varepsilon_j^2 + \pi\big(\varepsilon_jF_0^{[1]}(\psi)\big) + a_4\varepsilon_j^4.$$
The first term has the initial term $u_{j,0}x^{E_j} = b_jc_j^2x^{B^*+2M_{j+1}}$. The second term has the initial term $b_jx^{B^*} \cdot c_j^2x^{2M_{j+1}}$, the same. In characteristic $2$ they cancel, so the sum of the first two terms has a value larger than $\beta + 2\gamma_j$. The third term has a value at least $\gamma_j + \beta + \Lambda > \beta + 2\gamma_j$. The last term has a value larger than $\beta - 2\gamma_J + 4\gamma_j \ge \beta + 2\gamma_j$. So $w(\pi(\hat f)) > \beta + 2\gamma_j$ for each $j \ge J$, and
$$w(\pi(\hat f)) \ge \beta + 2\Lambda.$$

Step 4: the class $\rho^*$. Let $R = R_{\rho^*}$ be the element of the setting, so $e_{\rho^*}(\hat f) = x^{\rho^*}R^2$. Write $B^* = \rho^* + 2B'$ and $\beta' = w(B') = (\beta - w(\rho^*))/2$. The element $e_{\rho^*}(\hat f)$ is a part of $\pi(\hat f)$, because $\rho^* \ne 0$. So Step 3 gives $2w(R) + w(\rho^*) \ge \beta + 2\Lambda$, that is,
$$w(R) \ge \beta' + \Lambda.$$

Step 5: recentering. Fix $j \ge J$, and write $\varepsilon = \varepsilon_j$ and $\varepsilon_\sigma = \varepsilon_{j,\sigma}$. We substitute $\psi = \psi_{<j} + \varepsilon$ and $\psi_\sigma = \psi_{<j,\sigma} + \varepsilon_\sigma$ in $R$. In characteristic $2$ we have $P_{\rho^*}(\psi) = P_{\rho^*}(\psi_{<j}) + a_{2,\rho^*}\varepsilon + a_{4,\rho^*}\varepsilon^2$ and $Q_\tau(\psi) = Q_\tau(\psi_{<j}) + a_{3,\tau}\varepsilon$ for each $\tau$. This gives
$$R = D_j + Y_j\varepsilon + \sum_\sigma\lambda_{j,\sigma}\varepsilon_\sigma + Z_j,$$
with the Laurent polynomials
$$D_j = P_{\rho^*}(\psi_{<j}) + \sum_\sigma x^{\sigma\setminus\rho^*}\psi_{<j,\sigma}Q_{\sigma\oplus\rho^*}(\psi_{<j}), \qquad Y_j = a_{2,\rho^*} + \sum_\sigma x^{\sigma\setminus\rho^*}a_{3,\sigma\oplus\rho^*}\psi_{<j,\sigma}, \qquad \lambda_{j,\sigma} = x^{\sigma\setminus\rho^*}Q_{\sigma\oplus\rho^*}(\psi_{<j}),$$
and the quadratic part
$$Z_j = a_{4,\rho^*}\varepsilon^2 + \sum_\sigma x^{\sigma\setminus\rho^*}a_{3,\sigma\oplus\rho^*}\varepsilon\varepsilon_\sigma.$$
We bound these terms.

(i) Lemma 11.47.1, part 2, applied to $y = a_2 + a_3t$, gives $e_{\rho^*}(y_{<j}) = x^{\rho^*}Y_j^2$. The initial term $b_jx^{B^*}$ of $\pi(y_{<j})$ lies in the class $\rho^*$, so it is the initial term of $e_{\rho^*}(y_{<j})$. So $Y_j$ has the initial term $b_j^{1/2}x^{B'}$, and $w(Y_j) = \beta'$.

(ii) Let $\tau \in C_2$. By the setting $e_\tau(F_0^{[1]}(\psi)) = x^\tau Q_\tau(\psi)^2$, so Step 3 gives $2w(Q_\tau(\psi)) + w(\tau) \ge \beta + \Lambda$. Also $2w(a_{3,\tau}) + w(\tau) \ge \kappa$. Since $Q_\tau(\psi_{<j}) = Q_\tau(\psi) + a_{3,\tau}\varepsilon$,
$$w(Q_\tau(\psi_{<j})) \ge \min\Big(\frac{\beta + \Lambda - w(\tau)}{2}, \frac{\kappa - w(\tau)}{2} + \gamma_j\Big).$$
Let $\tau = \sigma \oplus \rho^*$. The second identity of the setting gives $w(\sigma \setminus \rho^*) - w(\tau)/2 = (w(\sigma) - w(\rho^*))/2$. So
$$w(\lambda_{j,\sigma}) - \beta' \ge \min\Big(\frac{\Lambda + w(\sigma)}{2}, \frac{w(\sigma) + 2\gamma_j - \delta}{2}\Big).$$

(iii) We have $2w(a_{4,\rho^*}) + w(\rho^*) \ge w(a_4) > \beta - 2\gamma_J$, so $w(a_{4,\rho^*}\varepsilon^2) > \beta' + 2\gamma_j - \gamma_J$. With the same identity,
$$w\big(x^{\sigma\setminus\rho^*}a_{3,\sigma\oplus\rho^*}\varepsilon\varepsilon_\sigma\big) \ge w(\sigma \setminus \rho^*) + \frac{\kappa - w(\tau)}{2} + \gamma_j + \frac{\gamma_j - w(\sigma)}{2} = \beta' + \frac{3\gamma_j - \delta}{2}.$$

Now choose $j \ge J$ with
$$2\gamma_j \ge \Lambda + \delta, \qquad 3\gamma_j \ge 2\Lambda + \delta, \qquad 2\gamma_j \ge \Lambda + \gamma_J.$$
Such a $j$ exists, because $\gamma_j$ tends to $\Lambda$ and $\delta < \gamma_J < \Lambda$. Then $w(\lambda_{j,\sigma}) - \beta' \ge (\Lambda + w(\sigma))/2$ for each $\sigma$ with $\lambda_{j,\sigma} \ne 0$, and $w(Z_j) \ge \beta' + \Lambda$.

Step 6: a contradiction. Put $\mu_\sigma = \lambda_{j,\sigma}/Y_j$ and
$$\alpha = \frac{D_j + Y_j\psi_{<j} + \sum_\sigma\lambda_{j,\sigma}\psi_{<j,\sigma}}{Y_j}.$$
They lie in $k(x) \subseteq \mathcal{S}$, and $w(\mu_\sigma) \ge (\Lambda + w(\sigma))/2$ for each $\sigma$ with $\mu_\sigma \ne 0$, by Step 5. In characteristic $2$ we have $\varepsilon = \psi + \psi_{<j}$ and $\varepsilon_\sigma = \psi_\sigma + \psi_{<j,\sigma}$, so
$$\psi + \alpha + \sum_\sigma\mu_\sigma\psi_\sigma = \frac{D_j + Y_j\varepsilon + \sum_\sigma\lambda_{j,\sigma}\varepsilon_\sigma}{Y_j} = \frac{R + Z_j}{Y_j}.$$
By Steps 4 and 5, $w(R + Z_j) \ge \beta' + \Lambda$, and $w(Y_j) = \beta'$. So the left side has a value at least $\Lambda$. This contradicts Lemma 11.50.1, part 1. $\square$

The remark after Problem 11.47.11 names two places where the proof of Theorem 11.47.8 fails for $a_3 \ne 0$. The proof above treats both. First, the coefficient $\pi(y_{<j})$ of the row $2$ depends on $j$, but its initial exponent $B^*$ does not (Step 2), and only the initial term enters the cancellation of Step 3. Second, the element $R$ contains the products $\psi_\sigma\psi$. After the recentering of Step 5 they become $\varepsilon_j\varepsilon_{j,\sigma}$, of a value about $3\gamma_j/2$ above $\beta'$, and the coefficients $Y_j$ and $\lambda_{j,\sigma}$ are Laurent polynomials. The bound of $\lambda_{j,\sigma}$ comes from the value of $F_0^{[1]}(\psi)$, as in Step 5 of the proof of Theorem 11.47.8.

### Degree at most three

**Corollary 11.50.4 (pairs of degree at most four, without the claim).** Let $p = 2$, $m \ge 1$, let $F_0 \in k[x^{\pm1}, t] \setminus k[x^{\pm2}, t^2]$, let $\psi$ be a bounded arc, and let $(F_j)$ be an infinite formal toric process of $(\psi, F_0)$.

1. If $\deg_t\pi(F_0) \le 3$, then $h_j = 1$ for all large $j$. So there is $\psi' \in \mathcal{H}$, algebraic over $k(x)$, with $w(\psi' - \psi) \ge \Lambda$ and $w(\psi' - \psi_{<j}) = \gamma_j$ for each $j$.
2. If $\deg_t\pi(F_0) = 4$, then either $h_j = 1$ for all large $j$, with $\psi'$ as in part 1, or $h_j = 4$ for each $j$. In the second case each leading line is of the first kind and equal to $\{(E_j, 0), (E_j - 4n_j, 4)\}$, with $q = u_j(\zeta^4 + c_j^4)$ and $E_j = B_4 + 4M_{j+1}$, where $B_4$ is the initial exponent of the coefficient of $t^4$ in $\pi(F_0)$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Theorems 11.45.4, 11.50.2 and 11.50.3, Lemmas 11.40.3, 11.42.5, 11.45.1 and 11.45.3 and Exercise 11.47.5. It uses no claim.

*Proof.* By Exercise 11.47.5 we may assume $F_0 = \pi(F_0)$. No pair stops, so $h_j \ge 1$ for each $j$ (Lemma 11.40.3, part 1). The heights do not increase (Lemma 11.42.5, part 2), and $h_j \le \deg_tF_0 \le 4$ (Lemma 11.45.1, part 4). So there are $J$ and $h$ with $1 \le h \le 4$ and $h_j = h$ for each $j \ge J$. Theorems 11.50.2 and 11.50.3 exclude $h = 3$ and $h = 2$. If $\deg_tF_0 \le 3$, then $h = 1$, and Theorem 11.45.4 gives $\psi'$. Let $\deg_tF_0 = 4$ and $h = 4$. The heights do not increase and are at most $4$, so $h_j = 4$ for each $j$. The line has a point in the row $4$, which is even, so it is of the first kind (Lemma 11.45.3). Lemma 11.45.3 gives $l_0 = 0$ and $q = u_j(\zeta + c_j)^4 = u_j(\zeta^4 + c_j^4)$. The row $4$ of $\pi(\Psi_j)$ is $\pi(a_4)x^{4M_j}T^4$, so $E_j - 4n_j = B_4 + 4M_j$. $\square$

**Corollary 11.50.5 (pairs of degree at most three).** Assume the claim of Lemma 11.42.11. Let $p = 2$ and $m \ge 1$.

1. Let $F_0 \in k[x^{\pm1}, t] \setminus k[x^{\pm2}, t^2]$ with $\deg_t\pi(F_0) \le 3$, and let $\psi$ be a bounded arc. Then each formal toric process of $(\psi, F_0)$, with any choices $N_j$, is finite. In particular the answer to Problem 11.47.11 is no.
2. Let $(E, \nu)$ be in the Setting, let $a \in E \setminus E^2$, and let $((x, t), f)$ be a pair on a good ring of $E$ with $\deg_t\pi(f) \le 3$, where $\pi(f)$ removes the terms of $f$ whose exponents lie in $2\mathbb{N}^{m+1}$. Then no toric process that starts at $((x, t), f)$ is infinite. So a toric process from the pair that uses a toric step at each pair with $a(r_0) = 1$ that does not stop ends at a pair that stops or at a pair with $a(r_0) \ge 2$. If it ends at a pair that stops, this pair gives a generator of type M or of type T on a good ring, and the step $E(a^{1/2})/E$ is unobstructed (Theorem 11.38.8).
3. Let $F_0 \in k[x^{\pm1}, t] \setminus k[x^{\pm2}, t^2]$ with $\deg_t\pi(F_0) = 4$, and let $\psi$ be a bounded arc. Then each infinite formal toric process of $(\psi, F_0)$ has $h_j = 4$ for each $j$, with the lines of Corollary 11.50.4, part 2.

This statement is not in Lean. Types M and T and unobstructed steps are `Singularity.T7UnobstructedStep.IsTypeM`, `Singularity.T7UnobstructedStep.IsTypeT` and `Singularity.T7UnobstructedStep.IsUnobstructedStep`.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Lemma 11.42.11, which holds with no claim by Corollary 11.57.4, through Corollary 11.45.5, and Corollary 11.50.4, Proposition 11.42.2, Lemma 11.42.4, Corollary 11.42.8 and Theorem 11.38.8. It uses no claim.

*Proof.* Part 1. An infinite process has $h_j = 1$ for large $j$ by Corollary 11.50.4, part 1, and $h_j \ge 2$ for each $j$ by Corollary 11.45.5. In Problem 11.47.11 we have $\deg_t\pi(F_0) = 3$, because $a_3t^3$ has an odd exponent of $t$. Part 2 follows from part 1 as Corollary 11.47.9, part 2, follows from Corollary 11.47.9, part 1. Part 3. By Corollary 11.50.4, part 2, an infinite process has $h_j = 1$ for large $j$ or $h_j = 4$ for each $j$, and Corollary 11.45.5 excludes the first case. $\square$

Problem 11.45.11 asks for an infinite process with a constant even height $h^* \ge 2$ from some pair on. If $p = 2$ and $\deg_t\pi(F_0) \le 4$, then $h^* \le 4$, and Theorem 11.50.3 excludes $h^* = 2$ with no claim. So for $p = 2$ a process as in Problem 11.45.11 has $\deg_t\pi(F_0) \ge 4$, and $h^* = 4$ if $\deg_t\pi(F_0) = 4$. If $\deg_t\pi(F_0) = 4$, Theorem 11.50.7 below adds $w(a_3) = w(\pi(a_4)) + \Lambda$. This holds with no claim.

### The three directions

*Direction (a): the Tschirnhaus shift.* Let $F_0 = a_0 + a_1t + a_2t^2 + a_3t^3$ with $a_3 \ne 0$. Put $Y = a_3t + a_2$, $A_1 = a_1a_3 + a_2^2$ and $A_0 = a_0a_3^2 + a_1a_2a_3$. In characteristic $2$
$$a_3^2F_0 = H(Y), \qquad H(Y) = Y^3 + A_1Y + A_0, \qquad H'(Y) = Y^2 + A_1 = a_3F_0^{[1]}$$
(Exercise 1). So the shift $t \mapsto t + a_2/a_3$ removes the row $2$ of the cubic. The shift is not a step of the process: a toric step substitutes $t = x^{n_j}(c_j + t_{j+1})$, and $a_2/a_3$ is in general not a monomial and not in $k[x^{\pm1}]$. So we do not apply it, and the coefficients of the process stay the same. Its content enters in two ways. First, $Y = F_0^{[2]} = y$, and along a rigid line only the initial exponent $B^*$ of $\pi(y_{<j})$ matters, and it is constant (Step 2 of the proof of Theorem 11.50.3). Second, $H'$ is a square plus an element of $k[x^{\pm1}]$, which is the identity $F_0^{[1]}(\psi) = F_0^{[1]}(\psi_{<j}) + a_3\varepsilon_j^2$ behind Step 3 of both proofs. With these two facts, Steps 4 to 7 of the proof of Theorem 11.47.8 go through with the new coefficients $Y_j$ in place of $a_{2,\rho^*}$ and $\lambda_{j,\sigma}$ in place of $x^{\sigma\setminus\rho^*}a_{1,\sigma\oplus\rho^*}$ (Exercise 5).

*Direction (b): a joint contraction.* Lemma 11.50.1 is a contraction for the arc and its components together. It needs linear expressions with admissible coefficients. A form for quadratic expressions in $\psi$ and the $\psi_\sigma$ is not needed for degree $4$. In the proof of Theorem 11.50.3 the recentering of Step 5 makes the quadratic part small. In the proof of Theorem 11.50.7 the quadratic part $\psi^2$ is the leading part, and the projection to the class $0$ turns it into a linear expression in $\psi$, its components and the components of its components (Lemma 11.50.1, part 2).

*Direction (c): an infinite rigid process for a cubic.* By Theorem 11.50.3 no infinite process of a cubic along a bounded arc keeps the height $2$, and by Theorem 11.50.2 none keeps the height $3$. So no infinite rigid process of a cubic exists, along the Pell arc or along any other bounded arc. The structural reason is the cancellation of Step 3: along a rigid line of height $2$ the rows $0$ and $2$ cancel in $\pi(\hat f)$ to the order $2\Lambda$, and this ties $\psi$ to a linear expression in its own components with coefficients in $k(x)$. Example 11.50.6 gives the finite rigid processes that come closest.

### Examples

**Example 11.50.6 (finite rigid processes of degree three along the Pell arc).** Let $p = 2$, $m = 2$, $w(e_1) = 1$, $w(e_2) = \sqrt2$, and let $\psi$ be the arc of Example 11.44.9 with any $c_i \in k^\times$, so $\Lambda = 1/\sqrt2$. Let $J \ge 2$, and let $N_j = 0$.

1. Let $D \in \mathbb{Z}^2 \setminus 2\mathbb{Z}^2$ and $F_0 = x^D(t + \psi_{<J})^2(t + 1)$. Then $F_0 = \pi(F_0)$ and $\deg_tF_0 = 3$, with $a_3 = a_2 = x^D$ and $a_1 = a_0 = x^D\psi_{<J}^2$. For $j < J$ the leading line of the pair $j$ is $\{(D + 2M_{j+1}, 0), (D + 2M_j, 2)\}$, of the first kind, with $q = (\zeta + c_j)^2$ and $g_j = w(D) + 2\gamma_j$. The rows $1$ and $3$ have the smallest value $w(D) + 3\gamma_j$. So the pairs $0$ to $J - 1$ have the height $2$ and do not stop. The leading line of the pair $J$ is the one point $(D + 2M_J, 2)$, and the pair $J$ stops. In the notation of the proof of Theorem 11.50.3 we have $B^* = D$, $\beta = \kappa = w(D)$, $\delta = 0$ and, with $D = \rho^* + 2D'$, $Y_j = x^{D'}(1 + \psi_{<j,0})$ and $R = x^{D'}(\psi + \psi_{<J})(1 + \psi_0)$. Finally $w(\pi(\hat f)) = w(D) + 2\gamma_J < \beta + 2\Lambda$.
2. Let $D \in \mathbb{Z}^2$ and $F_0 = x^D(t + \psi_{<J})^3$. Then $\deg_t\pi(F_0) = 3$, $a_3 = x^D$ and $F_0^{[1]} = x^D(t + \psi_{<J})^2$. For $j < J$ the pair $j$ has the height $3$ and $E_j = D + 3M_{j+1}$. Its leading line is of the first kind with $q = (\zeta + c_j)^3$ if $D + M_{j+1} \notin 2\mathbb{Z}^2$. If $D + M_{j+1} \in 2\mathbb{Z}^2$, it is of the second kind, with points in the rows $1$ and $3$ only and $Q = c_j^2\zeta + \zeta^3$. The pairs $0$ to $J - 2$ do not stop, and the pair $J - 1$ stops. Here $w(F_0^{[1]}(\psi)) = w(D) + 2\gamma_J < \kappa + 2\Lambda$.

A factor $x^{2A}$ with $A \in \mathbb{Z}^2$ moves each point by $(2A, 0)$ and changes no kind, height or stop. So we may choose $D$ such that $F_0 \in k[x, t]$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Lemmas 11.45.1 and 11.47.1 and Example 11.44.9.

*Proof.* By Lemma 11.45.1, part 1, $F_j' = \pi(\Psi_j)$, because $N_j = 0$. For $j \le J$ put $\varepsilon' = \psi_{<J} + \psi_{<j} = \sum_{j\le i<J}c_ix^{M_{i+1}}$.

Part 1. All exponents of $F_0$ lie in the class of $D$, which is not $0$, so $F_0 = \pi(F_0)$. We have
$$\Psi_j = x^D\big(\varepsilon'^2 + x^{2M_j}T^2\big)\big(1 + \psi_{<j} + x^{M_j}T\big).$$
Let $j < J$. The row $0$ is $x^D\varepsilon'^2(1 + \psi_{<j})$, with the initial term $c_j^2x^{D+2M_{j+1}}$ of the value $w(D) + 2\gamma_j$. The row $2$ has the initial term $x^{D+2M_j}T^2$, of the same value. The map $\pi$ keeps both terms, because $D \notin 2\mathbb{Z}^2$. The row $1$ is $x^{D+M_j}\varepsilon'^2T$ and the row $3$ is $x^{D+3M_j}T^3$, both of the smallest value $w(D) + 3\gamma_j$. So the line is as stated, with $q = c_j^2 + \zeta^2 = (\zeta + c_j)^2$, and it is degenerate for the residue $c_j$. The points of the rows $1$ and $3$ are not on the line, so $w_{1,j}$ is not constant on $F_j'$, and the pair does not stop. For $j = J$ we have $\varepsilon' = 0$ and $\Psi_J = x^{D+2M_J}T^2(1 + \psi_{<J} + x^{M_J}T)$. The point $(D + 2M_J, 2)$ has the value $w(D) + 2\gamma_J$, and the other points have larger values. It is not in $2\mathbb{Z}^3$, so the line is nondegenerate, and the pair $J$ stops. Next $y = x^D(1 + t)$, so $\pi(y_{<j})$ has the initial term $x^D$, and $B^* = D$. The element $x^D\psi_{<j}$ has the part $x^{\rho^*}(x^{D'}\psi_{<j,0})^2$ in the class $\rho^*$, so $Y_j = x^{D'}(1 + \psi_{<j,0})$. In the same way $e_{\rho^*}(\hat f) = x^D(\psi + \psi_{<J})^2(1 + \psi_0^2)$ gives $R$. Finally $\pi(\hat f) = (\psi + \psi_{<J})^2\pi(x^D(1 + \psi))$, and $x^D$ is the initial term of $\pi(x^D(1 + \psi))$. So $w(\pi(\hat f)) = w(D) + 2\gamma_J$, which is less than $w(D) + 2\Lambda$.

Part 2. We have
$$\Psi_j = x^D\big(\varepsilon'^3 + \varepsilon'^2x^{M_j}T + \varepsilon'x^{2M_j}T^2 + x^{3M_j}T^3\big).$$
Let $j < J$. The row $l$ has the initial term $c_j^{3-l}x^{D+(3-l)M_{j+1}+lM_j}T^l$, of the value $w(D) + 3\gamma_j$. For $l = 0$ and $l = 2$ its $x$-exponent is congruent to $D + M_{j+1}$ modulo $2$. If $D + M_{j+1} \notin 2\mathbb{Z}^2$, the map $\pi$ keeps the four initial terms, and the line has the points in the rows $0$ to $3$, with $E_j = D + 3M_{j+1}$ and $q = c_j^3 + c_j^2\zeta + c_j\zeta^2 + \zeta^3 = (\zeta + c_j)^3$. If $D + M_{j+1} \in 2\mathbb{Z}^2$, the map $\pi$ removes the initial terms of the rows $0$ and $2$. The other terms of these rows have larger values, so the line has the two points in the rows $1$ and $3$, and $Q = c_j^2\zeta + \zeta^3$. Here $E_j = D + 3M_{j+1} \in 2\mathbb{Z}^2$, so the line is of the second kind, and $Q' = c_j^2 + \zeta^2$ vanishes at $c_j$. In both cases the line is degenerate for $c_j$ and has the height $3$. For $j \le J - 2$ the row $1$ also has the term $c_{j+1}^2x^{D+2M_{j+2}+M_j}T$ of a larger value, and $\pi$ keeps it, so the pair does not stop. For $j = J - 1$ we have $\varepsilon' = c_{J-1}x^{M_J}$, and all terms of $\Psi_{J-1}$ have the value $w(D) + 3\gamma_{J-1}$. So $w_{1,J-1}$ is constant on $F_{J-1}'$, and the pair stops. Finally $F_0^{[1]} = 3x^D(t + \psi_{<J})^2 = x^D(t + \psi_{<J})^2$, so $F_0^{[1]}(\psi) = x^D(\psi + \psi_{<J})^2$ has the value $w(D) + 2\gamma_J$. $\square$

For $J = 3$, $c_i = 1$ and $D = (11, 2)$, part 1 gives the polynomial $F_0 = (x_1^{11}x_2^2t^2 + x_1^9x_2^4 + x_1^{15} + x_1x_2^{10})(t + 1)$, the values $g_0 = 9 + 4\sqrt2$, $g_1 = 15$, $g_2 = 1 + 10\sqrt2$, and the one point $(1, 10, 2)$ of the value $35 - 14\sqrt2$ at the pair $3$ (Exercise 4). Here $w(\pi(\hat f)) = 35 - 14\sqrt2$ and $\beta + 2\Lambda = 11 + 3\sqrt2$. The difference is $17\sqrt2 - 24$, about $0.04$, so the process misses the bound of Step 3 only by a little.

The example is consistent with the theorems. In part 1 the process keeps the rigid shape for $J$ pairs, and the proof of Theorem 11.50.3 shows why it must stop. Here $R = x^{D'}(1 + \psi_0)(\psi + \psi_{<J})$ has the value $w(D') + \gamma_J = \beta' + \gamma_J$, which is less than $\beta' + \Lambda$. So the bound of Step 4 fails, as it must by Lemma 11.50.1, part 1. In part 2 the element $\phi_0$ of Step 4 of the proof of Theorem 11.50.2 is $\psi_{<J}$, and $w(\psi + \phi_0) = \gamma_J$ (Exercise 6). The script of the notes checks both parts for $2 \le J \le 7$ over $\mathbb{F}_2$ and $\mathbb{F}_4$, with $108$ lines in part 1 and $108$ lines in part 2, of which $32$ are of the second kind.

### Constant height four

**Theorem 11.50.7 (height four with a small cubic coefficient).** Let $p = 2$, $m \ge 1$, let $w$ be any injective homomorphism with $w(e_i) > 0$, let $F_0 = \sum_la_lt^l \in k[x^{\pm1}, t] \setminus k[x^{\pm2}, t^2]$ with $\deg_t\pi(F_0) = 4$, and let $\psi$ be a bounded arc. Assume that $w(a_3) \ne w(\pi(a_4)) + \Lambda$. Then no formal toric process of $(\psi, F_0)$ is infinite and has $h_j = 4$ for each $j$. The assumption holds if $a_3 = 0$, and it holds if $\Lambda \notin w(\mathbb{Z}^m)$, for example for the Pell arc of Example 11.44.9.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Corollary 11.50.4, Lemmas 11.45.1, 11.47.1 and 11.50.1 and Exercise 11.47.5. It uses no claim.

*Proof.* If $a_3 \ne 0$, then $w(a_3) - w(\pi(a_4)) \in w(\mathbb{Z}^m)$, so the assumption holds if $\Lambda \notin w(\mathbb{Z}^m)$. Assume that the process is infinite and that $h_j = 4$ for each $j$. By the setting we may assume $F_0 = \pi(F_0) = \sum_{l\le4}a_lt^l$. This does not change $a_3$, because $3$ is odd, and it replaces $a_4$ by $\pi(a_4)$. Let $bx^B$ be the initial term of $a_4$, put $\beta = w(B)$, and put $\kappa = w(a_3)$, so $\kappa = \infty$ if $a_3 = 0$.

Step 1: the lines and the rows. By Corollary 11.50.4, part 2, the leading line of the pair $j$ is $\{(E_j, 0), (E_j - 4n_j, 4)\}$, of the first kind, with $E_j = B + 4M_{j+1}$. So $g_j = \beta + 4\gamma_j$. The row $4$ of $\pi(\Psi_j)$ is $a_4x^{4M_j}T^4$, and its point on the line is its initial term $bx^{B+4M_j}T^4$. Let $u_{j,0}$ be the coefficient of $x^{E_j}$ in $\pi(F_0(\psi_{<j}))$. The polynomial of the line is $u_{j,0} + b\zeta^4$, up to a factor in $k^\times$, and it vanishes at $c_j$, so $u_{j,0} = bc_j^4$, and $u_{j,0}x^{E_j}$ is the initial term of $\pi(F_0(\psi_{<j}))$. The rows $1$, $2$ and $3$ have no point on the line, so their values are larger than $g_j$. This gives, for each $j$,
$$w(F_0^{[1]}(\psi_{<j})) > \beta + 3\gamma_j, \qquad w(\pi(y_{<j})) > \beta + 2\gamma_j, \qquad \kappa > \beta + \gamma_j.$$
The third inequality for all $j$ gives $\kappa \ge \beta + \Lambda$, so $\kappa > \beta + \Lambda$ by the assumption. Put $\delta = \kappa - \beta - \Lambda$, so $0 < \delta \le \infty$.

Step 2: values along the arc. First $F_0^{[1]}(\psi) = F_0^{[1]}(\psi_{<j}) + a_3\varepsilon_j^2$. The first term has a value larger than $\beta + 3\gamma_j$, and the second term has the value $\kappa + 2\gamma_j > \beta + 3\gamma_j$. So $w(F_0^{[1]}(\psi)) > \beta + 3\gamma_j$ for each $j$, and
$$w(F_0^{[1]}(\psi)) \ge \beta + 3\Lambda.$$
Next $y(\psi) = y_{<j} + a_3\varepsilon_j$, so $\pi(y(\psi)) = \pi(y_{<j}) + \pi(a_3\varepsilon_j)$. Both terms have values larger than $\beta + 2\gamma_j$, because $\kappa + \gamma_j > \beta + 2\gamma_j$. So $w(\pi(y(\psi))) \ge \beta + 2\Lambda$, and for each $j$
$$w(\pi(y_{<j})) \ge \min(\beta + 2\Lambda, \kappa + \gamma_j). \tag{1}$$
Finally we apply $\pi$ to the second identity of the setting, as in Step 3 of the proof of Theorem 11.50.3:
$$\pi(\hat f) = \pi(F_0(\psi_{<j})) + \pi(y_{<j})\varepsilon_j^2 + \pi\big(\varepsilon_jF_0^{[1]}(\psi)\big) + a_4\varepsilon_j^4.$$
The first term has the initial term $bc_j^4x^{B+4M_{j+1}}$. The last term has the initial term $bx^B \cdot c_j^4x^{4M_{j+1}}$, the same. In characteristic $2$ they cancel, so the sum of the first and the last terms has a value larger than $\beta + 4\gamma_j$. The second term has a value larger than $\beta + 4\gamma_j$, and the third term has a value at least $\gamma_j + \beta + 3\Lambda > \beta + 4\gamma_j$. So $w(\pi(\hat f)) > \beta + 4\gamma_j$ for each $j$, and
$$w(\pi(\hat f)) \ge \beta + 4\Lambda.$$

Step 3: the class of $B$. The element $a_4 = \pi(a_4)$ has no exponent in $2\mathbb{Z}^m$, so the class $\rho^*$ of $B$ is not $0$. Write $B = \rho^* + 2B'$ and $\beta' = w(B') = (\beta - w(\rho^*))/2$. The element $e_{\rho^*}(a_4) = x^{\rho^*}a_{4,\rho^*}^2$ has the initial term $bx^B$, so $a_{4,\rho^*}$ has the initial term $b^{1/2}x^{B'}$ and the value $\beta'$. Let $R = R_{\rho^*}$ be the element of the setting, so $e_{\rho^*}(\hat f) = x^{\rho^*}R^2$. It is a part of $\pi(\hat f)$, so Step 2 gives $2w(R) + w(\rho^*) \ge \beta + 4\Lambda$, that is,
$$w(R) \ge \beta' + 2\Lambda.$$

Step 4: recentering. Fix $j$, and write $\varepsilon = \varepsilon_j$ and $\varepsilon_\sigma = \varepsilon_{j,\sigma}$. The computation of Step 5 of the proof of Theorem 11.50.3 uses only the setting, so it gives $R = D_j + Y_j\varepsilon + \sum_\sigma\lambda_{j,\sigma}\varepsilon_\sigma + a_{4,\rho^*}\varepsilon^2 + Z'_j$, with $D_j$, $Y_j$ and $\lambda_{j,\sigma}$ as there and
$$Z'_j = \sum_\sigma x^{\sigma\setminus\rho^*}a_{3,\sigma\oplus\rho^*}\varepsilon\varepsilon_\sigma.$$
We bound these terms.

(i) The element $e_{\rho^*}(y_{<j}) = x^{\rho^*}Y_j^2$ is a part of $\pi(y_{<j})$, so (1) gives $2w(Y_j) + w(\rho^*) \ge \min(\beta + 2\Lambda, \kappa + \gamma_j)$. Here $\kappa + \gamma_j = \beta + \Lambda + \delta + \gamma_j$. So $w(Y_j) \ge \beta' + \Lambda$ if $\gamma_j \ge \Lambda - \delta$.

(ii) Let $\tau = \sigma \oplus \rho^*$. As in (ii) of the proof of Theorem 11.50.3, now with the bound $\beta + 3\Lambda$ of Step 2,
$$w(Q_\tau(\psi_{<j})) \ge \min\Big(\frac{\beta + 3\Lambda - w(\tau)}{2}, \frac{\kappa - w(\tau)}{2} + \gamma_j\Big).$$
With $w(\sigma \setminus \rho^*) - w(\tau)/2 = (w(\sigma) - w(\rho^*))/2$ this gives
$$w(\lambda_{j,\sigma}) - \beta' \ge \min\Big(\frac{3\Lambda + w(\sigma)}{2}, \frac{\Lambda + \delta + w(\sigma)}{2} + \gamma_j\Big).$$
So $w(\lambda_{j,\sigma}) \ge \beta' + (3\Lambda + w(\sigma))/2$ if $\gamma_j \ge \Lambda - \delta/2$.

(iii) As in (iii) of the proof of Theorem 11.50.3,
$$w\big(x^{\sigma\setminus\rho^*}a_{3,\sigma\oplus\rho^*}\varepsilon\varepsilon_\sigma\big) \ge \frac{\kappa - w(\rho^*)}{2} + \frac{3\gamma_j}{2} = \beta' + \frac{\Lambda + \delta + 3\gamma_j}{2}.$$
So $w(Z'_j) \ge \beta' + 2\Lambda$ if $\gamma_j \ge \Lambda - \delta/3$.

Now choose $j$ with $\gamma_j \ge \Lambda - \delta/3$. Such a $j$ exists, because $\gamma_j$ tends to $\Lambda$ and $\delta > 0$. Then the three bounds hold.

Step 5: a quadratic expression. Put
$$N_j = D_j + Y_j\psi_{<j} + \sum_\sigma\lambda_{j,\sigma}\psi_{<j,\sigma} + a_{4,\rho^*}\psi_{<j}^2 \in k[x^{\pm1}].$$
In characteristic $2$ we have $\varepsilon = \psi + \psi_{<j}$, $\varepsilon_\sigma = \psi_\sigma + \psi_{<j,\sigma}$ and $\varepsilon^2 = \psi^2 + \psi_{<j}^2$. So Step 4 gives
$$a_{4,\rho^*}\psi^2 + Y_j\psi + \sum_\sigma\lambda_{j,\sigma}\psi_\sigma + N_j = R + Z'_j,$$
and the right side has a value at least $\beta' + 2\Lambda$ by Steps 3 and 4. We divide by $a_{4,\rho^*}$, which has the value $\beta'$. Put $A = Y_j/a_{4,\rho^*}$, $\nu_\sigma = \lambda_{j,\sigma}/a_{4,\rho^*}$ and $\alpha = N_j/a_{4,\rho^*}$. They lie in $k(x)$, and
$$\Theta = \psi^2 + A\psi + \sum_\sigma\nu_\sigma\psi_\sigma + \alpha$$
has a value at least $2\Lambda$, with $w(A) \ge \Lambda$ and $w(\nu_\sigma) \ge (3\Lambda + w(\sigma))/2$ for each $\sigma$ with $\nu_\sigma \ne 0$.

Step 6: the class $0$. Write $A = \sum_\sigma x^\sigma A_\sigma^2$ and $\nu_\sigma = \sum_\tau x^\tau\nu_{\sigma,\tau}^2$, so that $\psi = \sum_\sigma x^\sigma\psi_\sigma^2$ and $\psi_\sigma = \sum_\tau x^\tau\psi_{\sigma,\tau}^2$. The part of $x^\sigma A_\sigma^2 \cdot x^{\sigma'}\psi_{\sigma'}^2$ in the class $0$ is not $0$ only if $\sigma' = \sigma$, and then it is $(x^\sigma A_\sigma\psi_\sigma)^2$. So $e_0(A\psi) = (\sum_\sigma x^\sigma A_\sigma\psi_\sigma)^2$, and in the same way $e_0(\nu_\sigma\psi_\sigma) = (\sum_\tau x^\tau\nu_{\sigma,\tau}\psi_{\sigma,\tau})^2$. Also $e_0(\psi^2) = \psi^2$ and $e_0(\alpha) = \alpha_0^2$. So $e_0(\Theta) = \theta^2$ with
$$\theta = \psi + \alpha_0 + \sum_\sigma x^\sigma A_\sigma\psi_\sigma + \sum_{\sigma,\tau}x^\tau\nu_{\sigma,\tau}\psi_{\sigma,\tau}.$$
The map $e_0$ does not decrease values, so $w(\theta) \ge \Lambda$. By the setting $\alpha_0$, $A_\sigma$ and $\nu_{\sigma,\tau}$ lie in $k(x) \subseteq \mathcal{S}$, and
$$w(x^\sigma A_\sigma) \ge w(\sigma) + \frac{\Lambda - w(\sigma)}{2} = \frac{\Lambda + w(\sigma)}{2}, \qquad w(x^\tau\nu_{\sigma,\tau}) \ge w(\tau) + \frac{1}{2}\Big(\frac{3\Lambda + w(\sigma)}{2} - w(\tau)\Big) = \frac{3\Lambda + w(\sigma) + 2w(\tau)}{4}.$$
This contradicts Lemma 11.50.1, part 2, with $\mu_\sigma = x^\sigma A_\sigma$ and $\chi_{\sigma,\tau} = x^\tau\nu_{\sigma,\tau}$. $\square$

Steps 2 and 3 do not use the assumption, so they hold for each infinite process of constant height $4$. The assumption enters only through $\delta > 0$ in Step 4. If $w(a_3) = w(\pi(a_4)) + \Lambda$, then $\delta = 0$. The difference $\pi(y_{<j}) + \pi(y(\psi)) = \pi(a_3\varepsilon_j)$ can then have the value $\beta + \Lambda + \gamma_j$, below $\beta + 2\Lambda$. The second entry of the minimum in (ii) is then $(\Lambda + w(\sigma))/2 + \gamma_j$, below $(3\Lambda + w(\sigma))/2$. The terms of $Z'_j$ can have the value $\beta' + (\Lambda + 3\gamma_j)/2$, below $\beta' + 2\Lambda$. So the bounds (i), (ii) and (iii) can fail for each $j$. Then the coefficients $x^\sigma A_\sigma$ in $\theta$ can have values below the bound $(\Lambda + w(\sigma))/2$ of Lemma 11.50.1, the coefficients $x^\tau\nu_{\sigma,\tau}$ can have values below the bound of its part 2, and $\Theta$ can have a value below $2\Lambda$. We do not know how to treat this case. Given the claim of Lemma 11.42.11, Corollary 11.50.5, part 3, and Theorem 11.50.7 show that each formal toric process of $(\psi, F_0)$ is finite if $\deg_t\pi(F_0) = 4$ and $w(a_3) \ne w(\pi(a_4)) + \Lambda$, in particular along the Pell arc.

### The open problem

**Problem 11.50.8 (rigid processes of degree four on the boundary).** Let $p = 2$ and $m = 2$. Are there an injective homomorphism $w \colon \mathbb{Z}^2 \to \mathbb{R}$ with $w(e_1), w(e_2) > 0$, a bounded arc $\psi$ with the bound $\Lambda$, and an element $F_0 = \sum_{l\le4}a_lt^l$ with $a_l \in k[x_1, x_2]$, $\pi(a_4) \ne 0$ and $w(a_3) = w(\pi(a_4)) + \Lambda$, such that a formal toric process of $(\psi, F_0)$ is infinite and has $h_j = 4$ for each $j$?

Status: answered in Section 11.52, with no claim: the answer is no (Theorem 11.52.2). This statement is not in Lean.

The condition $w(a_3) = w(\pi(a_4)) + \Lambda$ needs $a_3 \ne 0$ and $\Lambda \in w(\mathbb{Z}^2)$. So the Pell arc gives no example. Given the claim of Lemma 11.42.11, each infinite process with $\deg_t\pi(F_0) = 4$ along a bounded arc has the constant height $4$ (Corollary 11.50.5, part 3), and then $w(a_3) = w(\pi(a_4)) + \Lambda$ (Theorem 11.50.7). So, given the claim, a negative answer settles Problem 11.45.11 and Problem 11.42.14, part 1, for $p = 2$ and $\deg_t\pi(F_0) \le 4$, together with Corollary 11.50.5, part 1, for $\deg_t\pi(F_0) \le 3$. Without the claim, such an answer shows that for $m = 2$ each infinite process with $\deg_t\pi(F_0) \le 4$ along a bounded arc has the height $1$ from some pair on (Corollary 11.50.4 and Theorem 11.50.7).

The search of the notes found $40$ edges of the height $4$, each with the line of Corollary 11.50.4, part 2. They come from finite processes, and they do not test the boundary case.

### Exercises

1. Let $F_0 = a_0 + a_1t + a_2t^2 + a_3t^3$ with $a_l \in k[x^{\pm1}]$ and $a_3 \ne 0$, in characteristic $2$. Put $Y = a_3t + a_2$, $A_1 = a_1a_3 + a_2^2$ and $A_0 = a_0a_3^2 + a_1a_2a_3$. Show that $a_3^2F_0 = Y^3 + A_1Y + A_0$, that $Y = F_0^{[2]}$, and that $Y^2 + A_1 = a_3F_0^{[1]}$.
2. Prove Theorem 11.50.2 for $\deg_t\pi(F_0) \le 6$. Hint: show that $F_0^{[1]} = a_1 + a_3t^2 + a_5t^4$, $F_0^{[3]} = a_3$ and $F_0^{[5]} = a_5$, use the row $5$ to bound $w(a_5)$, and replace $\phi$ in Step 4 by $\psi_{<j}^2 + F_0^{[1]}(\psi_{<j})/a_3$ for a large $j$. Why does the proof fail for $\deg_t\pi(F_0) = 7$?
3. Let $c \in k^\times$, $u_1 \in k$, $u_3 \in k^\times$ and $Q = u_1\zeta + u_3\zeta^3$, in characteristic $2$. Show that the order of $Q'$ at $c$ is $0$ or $2$, and that it is $2$ if and only if $u_1 = u_3c^2$. Deduce that a leading line of the second kind of the height $3$ with $h_{j+1} = 3$ has exactly two points, in the rows $1$ and $3$.
4. In Example 11.50.6, part 1, with $J = 3$, $c_i = 1$ and $D = (11, 2)$, compute $F_1$, $F_2'$ and $F_3'$. Show that the pairs $0$, $1$ and $2$ do not stop and that the pair $3$ stops. Compute $g_0, \dots, g_3$, and show that $35 - 14\sqrt2 < 11 + 3\sqrt2$.
5. Deduce Theorem 11.47.8 from Theorem 11.50.3. Show that for $a_3 = a_4 = 0$ the element $\alpha$ of Step 6 of the proof of Theorem 11.50.3 is $a_{0,\rho^*}/a_{2,\rho^*}$ for each $j$, the element $\alpha$ of Step 5 of the proof of Theorem 11.47.8.
6. In Example 11.50.6, part 2, show that $a_1 = x^D\psi_{<J}^2$, so that the element $\phi_0$ of Step 4 of the proof of Theorem 11.50.2 is $\psi_{<J}$. Show that $w(\psi + \phi_0) = \gamma_J$. Deduce from Steps 1 to 3 of that proof that no pair $j \ge J$ of a process of this $F_0$ has $h_j = h_{j+1} = 3$ and does not stop.

### What this section does not prove

- It does not answer Problem 11.45.11 or Problem 11.42.14, part 1, in general. Given the claim of Lemma 11.42.11, it settles the case $p = 2$ with $\deg_t\pi(F_0) \le 3$ (Corollary 11.50.5). For $p = 2$ and $\deg_t\pi(F_0) = 4$ it settles the case $w(a_3) \ne w(\pi(a_4)) + \Lambda$ (Theorem 11.50.7), and it reduces the other case to Problem 11.50.8. The cases $p = 2$ with $\deg_t\pi(F_0) \ge 5$ and many cases with $p \ge 3$ stay open.
- Without the claim it does not show that a process of a cubic is finite. Corollary 11.50.4 gives only an algebraic element $\psi'$ with $w(\psi' - \psi) \ge \Lambda$. The step from there to a contradiction is the claim of Lemma 11.42.11, through Corollary 11.45.5. Section 11.57 proves Lemma 11.42.11 with no claim (Corollary 11.57.4), so this step now uses no claim.
- Corollary 11.50.5 uses Lemma 11.42.11. In this section it was a claim through Volume 5, Corollary 4.5.6, with [Kuh10, Theorem 1.1] and [Kap42], or the second proof of Volume 5, Theorem 4.5.24. Section 11.57 proves it with no claim (Corollary 11.57.4), so Corollary 11.50.5 now uses no claim. Lemma 11.50.1, Theorems 11.50.2, 11.50.3 and 11.50.7, Corollary 11.50.4 and Example 11.50.6 use no claim.
- It does not answer Problem 11.50.8, the case $w(a_3) = w(\pi(a_4)) + \Lambda$ of the constant height $4$. Section 11.52 answers it in the negative with no claim (Theorem 11.52.2). Theorems 11.50.3 and 11.50.7 are proved only for $\deg_t\pi(F_0) \le 4$, and Theorem 11.50.2 only for $\deg_t\pi(F_0) \le 6$ (Exercise 2).
- It does not show that each toric Newton process that starts at a pair with $\deg_t\pi(f) \le 3$ stops, for the reasons given after Corollary 11.47.9: Corollary 11.50.5, part 2, covers toric processes only, and such a process can end at a pair with $a(r_0) \ge 2$.
- It does not prove a form of Lemma 11.50.1 for expressions that are not linear in the arc, its components and the components of its components. The proof of Theorem 11.50.7 avoids the quadratic term by the projection to the class $0$.
- It does not treat the charts that change the field $k(x)$ (Problem 11.42.14, part 2).
- The search of the script is not complete. It uses residues in $\mathbb{F}_2$ and $\mathbb{F}_4$, one weight, small $F_0$ of degree $3$ and $4$ in $t$, a limit on the nodes, and $N_i = 0$.
- It gives no new case of local uniformization, of the property M or of Target T7. For $m \le 2$ local uniformization is known ([Abh56s] for $m = 1$, Volume 3, Theorem 4.1.5 for $m = 2$). The results are about the method of Sections 11.38, 11.40, 11.42, 11.45 and 11.47.

### Status

Lemma 11.50.1, Theorem 11.50.2, Theorem 11.50.3, Corollary 11.50.4, Example 11.50.6 and Theorem 11.50.7 are results of this project and use no claim. Corollary 11.50.5 was a claim through Lemma 11.42.11, and now uses no claim, by Corollary 11.57.4. Result of this project, not in a journal. No outside referee has read this proof. Problem 11.47.11 is answered in the negative, given the claim, and Problem 11.50.8 is answered in the negative with no claim in Section 11.52. None of these statements is in Lean. Good rings are in Lean as `Singularity.IsGoodRing`, and types M and T and unobstructed steps as `Singularity.T7UnobstructedStep.IsTypeM`, `Singularity.T7UnobstructedStep.IsTypeT` and `Singularity.T7UnobstructedStep.IsUnobstructedStep`. The chart of a full monomial (Lemma 11.35.2), which Theorem 11.38.8 uses at a pair that stops, is the related Lean statement `Singularity.T7ObstructedCharts.exists_chart_of_isFullMonomial`. The script of the notes passes $21523$ checks of $85$ kinds with sympy and exact arithmetic in $\mathbb{Z}[\sqrt2]$ and in finite fields, with no failure. A referee check, inside this project, read the proofs line by line and wrote a second script, `scratch/cubic-rigid-referee_check.py`, from the statements only. It passes $15270$ checks of $85$ kinds with no failure (see the notes). The referee check found the proofs of Lemma 11.50.1, Theorems 11.50.2 and 11.50.3, Corollaries 11.50.4 and 11.50.5 and Example 11.50.6 correct, and it made these changes. The open problem of the first version of this section asked for any infinite process of constant height $4$ with $\deg_t\pi(F_0) = 4$. It was not the smallest open question: the method of Theorem 11.50.3, with a projection to the class $0$, excludes the case $w(a_3) \ne w(\pi(a_4)) + \Lambda$. The referee check added part 2 of Lemma 11.50.1 and Theorem 11.50.7 with its proof, and it narrowed the problem to the boundary case, now Problem 11.50.8. It also defined the constant $C'$ in the proof of Lemma 11.50.1 when no coefficient exponent $L$ occurs, and it updated the remarks, the introduction and the cross references. A second referee check, inside this project, read part 2 of Lemma 11.50.1, Theorem 11.50.7, the remark after it and Problem 11.50.8 line by line, and wrote a third script, `scratch/cubic-rigid-second-referee_check.py`. It passes $262851$ checks with no failure (see the notes). It found these proofs correct. It made these changes. The remark after Theorem 11.50.7 said that only the bounds (i) and (iii) of Step 4 can fail when $\delta = 0$. The bound (ii) can fail too, and the remark now says so. The remark after Problem 11.50.8 now says $m = 2$, and the status of Problem 11.42.14 now cites Corollary 11.50.5, part 3, next to Theorem 11.50.7. No person outside the project has checked the proofs of this section.

### Notes and references

The shift $t \mapsto t + a_2/a_3$ is the classical Tschirnhaus transformation of a cubic. The decomposition $\mathcal{H} = \bigoplus_\rho x^\rho\mathcal{H}^2$ is the decomposition along the $2$-basis $x_1, \dots, x_m$ [Mat, Section 26], as in Section 11.47. The Hahn field is that of Lemma 6.10.1 (H. Hahn, see [Kap42]). Corollary 11.50.5 uses Lemma 11.42.11. Its first proof rests on Kuhlmann's generalized stability theorem [Kuh10] and on Kaplansky's theory of pseudo Cauchy sequences [Kap42], and Section 11.57 proves it with no claim. The contraction of supports is new in this project. Local uniformization for $m = 1$ is Abhyankar's theorem [Abh56s].

The script `scratch/cubic-rigid_check.py` of the project checks: the signs in $\mathbb{Z}[\sqrt2]$ against sympy; the fields $\mathbb{F}_2$, $\mathbb{F}_4$ and $\mathbb{F}_{16}$ and their square roots; the Pell arc and the facts of Exercise 11.47.6; the Hasse derivatives for the degrees $4$, $6$ and $7$ and the identities of the setting and of Exercises 1 and 2 with sympy modulo $2$; the lines of height $3$ over $\mathbb{F}_4$ and $\mathbb{F}_{16}$, with $3636$ cases of the second kind for Exercise 3; the identities on classes and the bounds of Step 5 of the proof of Theorem 11.50.3 with symbolic weights for $1 \le m \le 4$, and the existence of the index $j$ of Step 5; the recentering of Step 5, the formula $e_\rho(y_{<j}) = x^\rho Y_j^2$ and the formula for $R$ on $480$ random cases with Laurent polynomials; Example 11.50.6, parts 1 and 2, for $2 \le J \le 7$ over $\mathbb{F}_2$ and $\mathbb{F}_4$, from the recursion of Definition 11.42.1, and the numbers of Exercise 4 with sympy; Lemma 11.50.1 on $200$ random closures, all finite, with the box of the proof; and a search of the tree of Lemma 11.45.9 over $152$ polynomials $F_0$ of degree $3$ and $4$ in $t$, with $314$ edges. Each edge satisfies $h_{j+1} \le h_j$ and $h_{j+1} \le \mu$. The $50$ edges of the height $2$ satisfy the relations of Steps 1 and 2 of the proof of Theorem 11.50.3, the $49$ edges of the height $3$, $35$ of the first kind and $14$ of the second kind, satisfy those of Steps 1 to 3 of the proof of Theorem 11.50.2, and the $40$ edges of the height $4$ satisfy those of Corollary 11.50.4, part 2.

The referee script `scratch/cubic-rigid-referee_check.py` was written without the first script. It checks: the Hasse derivatives for the degrees $4$, $6$ and $7$, the two Taylor identities of the setting, the identities of Exercises 1 and 3 and the binomial coefficients of Exercise 2, with sympy modulo $2$; Lemma 11.47.1, parts 2 and 3, the formula $e_\rho(y) = x^\rho Y^2$, the recentering of Step 5 of the proof of Theorem 11.50.3, the identity of Exercise 5, the identity of Step 5 of the proof of Theorem 11.50.7, the formula for $e_0(\Theta)$ of its Step 6 and the exponents of the components of the components, on random Laurent polynomials over $\mathbb{F}_4$ for $1 \le m \le 3$; the Pell arc; Example 11.50.6, parts 1 and 2, for $2 \le J \le 7$ over $\mathbb{F}_2$ and $\mathbb{F}_4$, with several $D$, from the recursion of Definition 11.42.1 with exact values in $\mathbb{Q}(\sqrt2)$, with $540$ lines in part 1 and $648$ lines in part 2, of which $164$ are of the second kind, and the elements $Y_j$ and $R$ and the values $w(\pi(\hat f))$ and $w(F_0^{[1]}(\psi))$; all numbers of Exercise 4; the lines of Corollary 11.50.4, part 2, for $F_0 = x^D(t + \psi_{<J})^4$; Lemma 11.50.1, parts 1 and 2, on $300$ random cases along the Pell arc, with the inequalities of the chains at both levels; and the inequalities of Step 4 of the proof of Theorem 11.50.7 with symbolic weights.

The second referee script `scratch/cubic-rigid-second-referee_check.py` checks: the identities on classes for $1 \le m \le 3$; the bounds of Steps 1 to 4 and 6 of the proof of Theorem 11.50.7 with symbolic weights in sympy, and on $4000$ random choices of $\Lambda$, $\beta$, $\delta$ and values $\gamma_j$, with the index $j$ of Step 4; that the bounds (i), (ii) and (iii) fail for $\delta = 0$; the recentering of Step 4 and the identity of Step 5 with sympy modulo $2$ for $m = 1, 2$; the formula $e_0(\Theta) = \theta^2$ of Step 6 and the exponents of the components of the components on random Laurent polynomials over $\mathbb{F}_2$ for $1 \le m \le 3$; and the chain inequalities and the box bound of Lemma 11.50.1, parts 1 and 2, on $3000$ random cases.
