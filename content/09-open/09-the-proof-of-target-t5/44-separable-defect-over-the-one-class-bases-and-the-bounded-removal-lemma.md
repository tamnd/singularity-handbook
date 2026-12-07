---
title: "Separable defect over the one-class bases and the bounded removal lemma"
nodes: []
sources: [EP, Kap42, Kuh10b]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Separable defect over the one-class bases and the bounded removal lemma

Over a base with one recurring class, the henselization $L = h(B)$ of $B = K_0(Y)$ is not algebraically maximal. Sections 9.33, 9.37 and 9.39 find a proper immediate extension $L(Z)/L$ (Proposition 9.33.30, Corollary 9.37.17 and Theorem 9.39.21), and this extension is purely inseparable. Section 9.41 shows that a purely inseparable extension never meets $A(B)$ outside $h(B)$ (Proposition 9.41.11). So side 1 of the property (G2) of Proposition 9.37.10 depends only on the separable immediate extensions of $h(B)$. Section 9.41 leaves open whether such extensions exist (Remark 9.41.12).

This section answers that question. The answer is yes, over every one-class base. The construction is short. Let $\eta$ be an element with $\eta^p \in L$ whose distance $D$ to $L$ is finite and not attained, for example $\eta = Z$. Choose $t \in L$ with a very negative value. The Artin-Schreier root $\theta_1$ of $X^p - X - t\eta$ has a small value, but it is still larger than the distance of $t\eta$ to $L$. So the sum $\theta = t\eta + \theta_1$ has the same distances to $L$ as $t\eta$, and $\varphi(\theta) = t^p\eta^p$ lies in $L$. Then $L(\theta)/L$ is an immediate Artin-Schreier extension (Theorem 9.44.2). For the example E2 it is $\theta^2 - \theta = u^{-1}Y$, and for E8 it is $\theta^3 - \theta = u^{-2}Y$ (Example 9.44.4). A Galois argument then shows that Question 9.34.13 has the answer no (Corollary 9.44.5).

Part B uses this defect to build members of regime (A) whose centers lie inside $F^h$ (Theorem 9.44.6). These are the first such members. Side 1 of (G2) and (G3) fail for them, but they have $\tau \le 1$, so they are not in (O2). Theorem 9.39.17 extends to these centers (Theorem 9.44.8). Part C studies side 2 of (G2) and the cell of the flat field for the known members. Parts D and E return to the base. The removal lemma of Section 9.33 needs only a weight inequality up to the $Y$-degree (Theorem 9.44.16). This inequality holds up to the weight $4$ for E4, E6 and E7 (Proposition 9.44.17), and it fails at higher weights (Proposition 9.44.18).

The section has five parts. Part A constructs the separable defect. Part B builds the members of regime (A) with centers in $F^h$. Part C treats side 2 and the cell of $F^\flat$. Part D proves the removal lemma in bounded degree. Part E shows that the full weight inequality fails for E4, E6 and E7. The section refers to earlier sections only by number.

### Setting

We use the Setting of Sections 9.33 and 9.37. The field $k$ is algebraically closed of characteristic $p$. The group $\Gamma \subseteq \mathbb{R}$ is free of finite rank $r \ge 2$, with a basis $g_1, \dots, g_r$ of positive elements. We put $K_0 = k(u^{g_1}, \dots, u^{g_r})$, $H = k((u^\Gamma))$ and $\mathbb{M} = \mathbb{M}_\Gamma = k((u^{\mathbb{Q}\Gamma}))$, with the valuation $\nu$ given by the least exponent. The field $\mathbb{M}$ is algebraically closed [Kap42] and complete. Section 9.33 writes $\Gamma_0$ for $\Gamma$. We write $\Gamma$ in Parts A to C, as in Section 9.37, and $\Gamma_0$ in Parts D and E, as in Section 9.33. We write $\varphi(X) = X^p - X$.

Distances. For a subfield $F \subseteq \mathbb{M}$ and $y \in \mathbb{M}$ we put $\operatorname{dist}(y, F) = \sup\nu(y - F)$. The distance is *attained* if $\nu(y - F)$ has a largest element. We write $\hat F$ for the closure of $F$ in $\mathbb{M}$, which is the completion of $F$, and $h(F)$ for the henselization of $F$ inside $\mathbb{M}$. We write $F^{1/p^\infty}$ for the set of the $e \in \mathbb{M}$ with $e^{p^m} \in F$ for some $m \ge 0$. These are the elements of $\mathbb{M}$ that are purely inseparable over $F$.

The one-class bases. Let $Y = \sum_nc_nu^{e_n}$ with $c_n \in k^\times$ and $e_n \in \Gamma$ increasing strictly to a real number $\lambda$, and put $B = K_0(Y)$ and $L = h(B)$. In Section 9.33, $e_n = -\delta_n$ and $\lambda = 0$. We call the following three settings the *one-class settings*.

- (S1) Section 9.33 with $R = \{\rho_0\}$ and $\rho_0 \ne 0$, after the normalization of Section 9.33. Put $g = g_{\rho_0}$ and $Z = W_{\rho_0} = \sum_nc_n^{1/p}u^{(g - \delta_n)/p} \in H$. Then $Z^p = u^gY$ (Proposition 9.33.30), and $\nu(Z) = (g - \delta_1)/p$.
- (S2) Section 9.33 with $R = \{0\}$, normalized so that every $\delta_n$ lies in $p\Gamma$. Put $g = 0$ and $Z = Y^{1/p} = \sum_nc_n^{1/p}u^{-\delta_n/p} \in H$. Then $Z^p = Y$.
- (S3) Part D of Section 9.39: all $e_n$ with $n > n_0$ lie in one class $g + p\Gamma$, and $e_n = g + pf_n$ with $f_n \in \Gamma$. Put $Z = \sum_{n > n_0}c_n^{1/p}u^{f_n} \in H$ and $\lambda' = (\lambda - g)/p$. Then $Z^p = u^{-g}(Y - Y_{\le n_0})$, where $Y_{\le n_0} = \sum_{n \le n_0}c_nu^{e_n} \in K_0$.

In each setting
$$Z^p = a_0Y + a_1, \qquad a_0 \in K_0^\times, \quad a_1 \in K_0, \tag{44.1}$$
with $(a_0, a_1) = (u^g, 0)$ in (S1), $(1, 0)$ in (S2), and $(u^{-g}, -u^{-g}Y_{\le n_0})$ in (S3). Section 9.41 writes $W$ for the element $Z$ of (S1) and (S3).

Generalized Hahn data. A generalized Hahn datum $(Y, z)$, its sharp field $F^\sharp = K_0(Y, z)$, its flat field $F^\flat = K_0(\varphi(Y), Y + z)$ and regime (A) are as in Definition 9.37.1. We write $F^h$ for the henselization of $F^\sharp$ in $\mathbb{M}$, $U = K_0(Y + z)$, $A(B) = B^{ac} \cap F^h$ and $N(B) = h(B)$. FIN at $B$ means $[A(B) : N(B)] < \infty$. The properties (G1), (G2) and (G3) are those of Proposition 9.37.10. The closures $\operatorname{cl}(S)$ and the invariant $\tau$ are as in Definition 9.8.1. The cells 1 to 4 and data of T5-R are as in Section 9.1. The class (O2) consists of the fields of cell 4 with $\tau = 2$ on which M fails (Remark 9.19.1).

We use these results of other sections by number.

- Lemma 3.57.1 (a henselization of rank one lies in the completion), Definitions 3.58.1 and 3.58.2, and Lemma 3.58.4 (pseudo Cauchy sequences and approximation types).
- Lemma 9.2.2, Theorem 9.3.3, Lemma 9.5.27 (Krasner's lemma over a henselian field) and Lemma 9.6.1.
- Definition 9.8.1, Lemma 9.8.2 and Question 9.8.26.
- Remark 9.19.1 and Corollary 9.19.6.
- Lemma 9.21.6 and Definition 9.25.3.
- Lemmas 9.33.1, 9.33.3, 9.33.5, 9.33.8, 9.33.10, 9.33.12, 9.33.14 and 9.33.16, Example 9.33.4, Proposition 9.33.11, Theorems 9.33.17 and 9.33.18, Lemmas 9.33.20 and 9.33.27, Proposition 9.33.30, Example 9.33.38, Definition 9.33.39, Proposition 9.33.40 and Corollary 9.33.41.
- Proposition 9.34.6, Example 9.34.7, Theorem 9.34.8, Corollary 9.34.11 and Question 9.34.13.
- Definition 9.37.1, Theorems 9.37.5, 9.37.7 and 9.37.12, Proposition 9.37.10, Remark 9.37.11, Proposition 9.37.13, Corollary 9.37.17 and Exercise 3 of Section 9.37.
- Remark 9.39.10, Lemma 9.39.11, Proposition 9.39.12, Example 9.39.13, Theorem 9.39.17 and Theorem 9.39.21.
- Corollary 9.41.5, Theorem 9.41.9, Example 9.41.10, Proposition 9.41.11, Remark 9.41.12, Proposition 9.41.14 and Theorem 9.41.16.

### Part A. A separable defect over every one-class base

The purely inseparable extension $L(Z)/L$ is immediate because the distance of $Z$ to $L$ is not attained (Lemma 9.33.20). We now move this distance to an Artin-Schreier root. The first lemma lets us compute distances over $B$ or over $L$, whichever is easier.

**Lemma 9.44.1 (distances over a dense subfield).** Let $F \subseteq F' \subseteq \hat F$ be subfields of $\mathbb{M}$, and let $y \in \mathbb{M}$ with $y \notin F'$. Then $\nu(y - F') = \nu(y - F)$. In particular $\operatorname{dist}(y, F') = \operatorname{dist}(y, F)$, and one distance is attained if and only if the other is.

Status: a result of this project from the research notes of round 31, in the symmetric form that the referee report on them asks for. It is standard.

This statement is not in Lean.

*Proof.* Since $F \subseteq F'$, every value $\nu(y - b)$ with $b \in F$ lies in $\nu(y - F')$. Conversely, let $c \in F'$, and put $\gamma = \nu(y - c)$. Then $\gamma < \infty$, because $y \notin F'$. Since $c \in \hat F$, there is $b \in F$ with $\nu(c - b) > \gamma$. Then $\nu(y - b) = \nu((y - c) + (c - b)) = \gamma$. So $\gamma \in \nu(y - F)$. The two sets are equal, so they have the same supremum, and one has a largest element if and only if the other has. $\square$

**Theorem 9.44.2 (an Artin-Schreier defect from a purely inseparable one).** Let $L \subseteq \mathbb{M}$ be a henselian subfield, and let $\eta \in \mathbb{M}$ with $\eta^p \in L$. Assume that $D = \operatorname{dist}(\eta, L)$ is finite and not attained. Let $t \in L^\times$ satisfy
$$(p - 1)\nu(t) \le \nu(\eta) - pD, \tag{44.2}$$
and put $w = \nu(t) + \nu(\eta)$. Let $\theta_1 \in \mathbb{M}$ be a root of $X^p - X - t\eta$, and put $\theta = t\eta + \theta_1$.

1. $w < 0$, $\nu(\theta_1) = w/p$, and $\nu(t) + D \le w/p$.
2. $\varphi(\theta) = t^p\eta^p$, which lies in $L$.
3. For every $d \in L$, $\nu(\theta - d) = \nu(t\eta - d) = \nu(t) + \nu(\eta - d/t)$. So $\nu(\theta - L) = \nu(t) + \nu(\eta - L)$, and $\operatorname{dist}(\theta, L) = \nu(t) + D$ is finite and not attained.
4. $\theta \notin L$. The polynomial $X^p - X - t^p\eta^p$ is irreducible over $L$, and $L(\theta)/L$ is an immediate Artin-Schreier extension of degree $p$. It is separable and Galois.
5. $\eta \notin L(\theta)$. The element $\theta_1 = \theta - t\eta$ lies in $L(\eta, \theta)$ and has the value $w/p$. So if $w \notin p\nu(L^\times)$, then $L(\eta, \theta)/L(\eta)$ is ramified of degree $p$.

Such a $t$ exists whenever $\nu(L^\times)$ is unbounded below, for instance when $K_0 \subseteq L$.

Status: a result of this project from the research notes of round 31, checked by the referee report on them. The ramification in part 5 needs $w \notin p\nu(L^\times)$, as the report asks.

This statement is not in Lean.

*Proof.* (1) Since $0 \in L$ and $D$ is not attained, $\nu(\eta) = \nu(\eta - 0) < D$. With (44.2),
$$(p - 1)w = (p - 1)\nu(t) + (p - 1)\nu(\eta) \le \nu(\eta) - pD + (p - 1)\nu(\eta) = p(\nu(\eta) - D) < 0.$$
So $\nu(t\eta) = w < 0$. Let $y$ be a root of $X^p - X - a$ with $\nu(a) < 0$. If $\nu(y) \ge 0$, then $\nu(a) = \nu(y^p - y) \ge 0$, which is false. So $\nu(y) < 0$, then $\nu(y^p) < \nu(y)$, and $\nu(a) = p\nu(y)$. With $a = t\eta$ this gives $\nu(\theta_1) = w/p$. Finally, $\nu(t) + D \le w/p$ is equivalent to $p\nu(t) + pD \le \nu(t) + \nu(\eta)$, which is (44.2).

(2) In characteristic $p$, $\varphi(\theta) = \varphi(t\eta) + \varphi(\theta_1) = t^p\eta^p - t\eta + t\eta = t^p\eta^p$.

(3) Let $d \in L$. Then $d/t \in L$, so $\nu(\eta - d/t) < D$, because $D$ is not attained. Hence $\nu(t\eta - d) = \nu(t) + \nu(\eta - d/t) < \nu(t) + D \le w/p = \nu(\theta_1)$ by part 1. So $\nu(\theta - d) = \nu((t\eta - d) + \theta_1) = \nu(t\eta - d)$. The map $d \mapsto d/t$ is a bijection of $L$, so $\nu(\theta - L) = \nu(t) + \nu(\eta - L)$. This set has no largest element, and its supremum is $\nu(t) + D$.

(4) By part 3, $\nu(\theta - d) < \infty$ for every $d \in L$, so $\theta \notin L$. The roots of $X^p - X - t^p\eta^p$ are the $\theta + i$ with $i \in \mathbb{F}_p \subseteq L$, so none lies in $L$. An Artin-Schreier polynomial with no root in a field is irreducible over it (Exercise 3 of Section 9.37). Its derivative is $-1$, so it is separable, and $L(\theta)/L$ is Galois of degree $p$. By part 3, $\nu(\theta - L)$ has no largest element, so $L(\theta)/L$ is immediate by Lemma 9.33.20.

(5) The element $\eta$ is purely inseparable over $L$, and $\eta \notin L$, because its distance to $L$ is finite. The extension $L(\theta)/L$ is separable. So $\eta \notin L(\theta)$. Since $D$ is not attained, $L(\eta)/L$ is immediate of degree $p$ by Lemma 9.33.20, so $\nu(L(\eta)^\times) = \nu(L^\times)$. The element $\theta_1 = \theta - t\eta$ lies in $L(\eta, \theta)$, and $\theta_1$ is a root of $X^p - X - t\eta$ over $L(\eta)$, so $[L(\eta, \theta) : L(\eta)] \le p$. If $w \notin p\nu(L^\times)$, then $w/p \notin \nu(L(\eta)^\times)$, so the value group grows, the ramification index is at least $p$, and the degree is $p$. Finally, $\nu(L^\times)$ unbounded below gives $t$ with (44.2). $\square$

The condition $w \notin p\nu(L^\times)$ can always be met when $K_0 \subseteq L$ and $\nu(L^\times) = \Gamma$. Indeed, $w \in p\Gamma$ holds exactly when $\nu(t)$ lies in the class $-\nu(\eta) + p\Gamma$. The group $\Gamma/p\Gamma$ has $p^r \ge p^2$ elements, and every class contains values of monomials of $K_0$ below any bound. So we can choose a monomial $t$ with (44.2) whose value lies in another class. In (S1) with $f_2 - f_1 \notin p\Gamma$, which holds for E2 and E8, Proposition 9.53.8 shows that $L(\eta, \theta)/L(\eta)$ is ramified of degree $p$ also when $w \in p\Gamma$, for every $t = cu^\gamma$ with $c \in k^\times$ and $\gamma \in \Gamma$.

In the language of Definition 9.25.3, $L(\theta)/L$ is a *dependent* Artin-Schreier defect extension, because its distance $\nu(t) + D$ is negative. Part 5 makes the dependence explicit: the defect of $L(\theta)/L$ comes from the purely inseparable defect extension $L(\eta)/L$, and it disappears over $L(\eta)$ when $w \notin p\Gamma$.

**Corollary 9.44.3 (every one-class base has a separable defect).** In each one-class setting, $\eta = Z$ satisfies the hypotheses of Theorem 9.44.2 over $L = h(B)$, with
$$D = g/p \text{ in (S1)}, \qquad D = 0 \text{ in (S2)}, \qquad D = \lambda' \text{ in (S3)}.$$
Let $t$ be a monomial of $K_0$ with (44.2), and let $\theta$ be as in Theorem 9.44.2. Then $L(\theta)/L$ is a proper immediate Artin-Schreier extension, with
$$\varphi(\theta) = t^pZ^p = t^p(a_0Y + a_1) \in B,$$
and $\operatorname{dist}(\theta, L) = \nu(t) + D$ is finite and not attained. In particular such an extension exists, so $h(B)$ is not separably algebraically maximal. In (S1) with $t = u^{-\gamma}$, the condition (44.2) reads
$$\gamma \ge \frac gp + \frac{\delta_1}{p(p - 1)}.$$

Status: a result of this project from the research notes of round 31, checked by the referee report on them.

This statement is not in Lean.

*Proof.* In each setting $Z^p = a_0Y + a_1$ lies in $B \subseteq L$ by (44.1). It remains to compute $D$.

(S1) The partial sums $s_n$ of $Z$ lie in $K_0$, and $\nu(Z - s_n) = (g - \delta_{n+1})/p$ increases strictly to $g/p$. Let $c \in L$ with $\nu(Z - c) \ge g/p$. The element $Z - c$ lies in $H$, so its value lies in $\Gamma$ or is infinite. Since $\rho_0 \ne 0$, $g \notin p\Gamma$, so $g/p \notin \Gamma$, and therefore $\nu(Z - c) > g/p$. Then $c$ agrees with $Z$ below $g/p$, and $g/p$ is an accumulation point of $\operatorname{supp}(c)$. This contradicts Lemma 9.21.6 in the general form of the proof of Lemma 9.33.27. This is the argument in the proof of Corollary 9.33.41, part 2, with $\mu = 1$, and that argument does not use $\nu(\mu Z) > 0$. So $D = g/p$, and it is not attained.

(S2) By Corollary 9.37.17, $\nu(Z - c) \le 0$ for every $c \in \hat L$, so $D = \operatorname{dist}(Z, L) = 0$, and it is not attained.

(S3) By Theorem 9.39.21, part 1, under the condition (C) of Section 9.39, and by Theorem 9.41.16 without it, $\operatorname{dist}(Z, B) = \lambda'$, and it is not attained. In particular $Z \notin \hat B$. By Lemma 3.57.1, $B \subseteq L \subseteq \hat B$, so $Z \notin L$, and Lemma 9.44.1 with $F = B$ and $F' = L$ gives $\operatorname{dist}(Z, L) = \lambda'$, not attained.

The monomials of $K_0$ have all values in $\Gamma$, which is unbounded below, so $t$ exists. Theorem 9.44.2, parts 2 to 4, gives the rest. For the bound in (S1), put $\nu(t) = -\gamma$, $\nu(Z) = (g - \delta_1)/p$ and $D = g/p$. Then (44.2) reads $-(p - 1)\gamma \le (g - \delta_1)/p - g$, that is $(p - 1)\gamma \ge (g(p - 1) + \delta_1)/p$. $\square$

Theorem 9.44.2 holds with any algebraically closed valued field in place of $\mathbb{M}$, since its proof computes values and uses only Lemma 9.33.20 and Exercise 3 of Section 9.37. Section 9.48 applies it at the second level: an immediate purely inseparable step of $N_2$ that is not dense comes with an immediate Artin-Schreier extension of $N_2$, so $N_2$ is then not separable-algebraically maximal (Proposition 9.48.4).

**Example 9.44.4 (E2 and E8).** We use the sequences of Example 9.33.38, with $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$, any $c_n \in k^\times$, the setting (S1), $g = 1$ and $t = u^{-1}$.

1. E2: $p = 2$ and $\delta_n = (3 - 2\sqrt2)^n$. Here $Z^2 = uY$, $\nu(Z) = (1 - \delta_1)/2 = \sqrt2 - 1$ and $D = \frac12$. The condition (44.2) reads $-1 \le \sqrt2 - 2$, which holds. The extension is
$$\theta^2 - \theta = u^{-1}Y.$$
Here $w = \sqrt2 - 2$. Its coordinate at $\sqrt2$ is odd, so $w \notin 2\Gamma$, and $\nu(\theta_1) = -1 + \sqrt2/2 \notin \Gamma$. The distance is $\operatorname{dist}(\theta, L) = -1 + \frac12 = -\frac12$.
2. E8: $p = 3$ and $\delta_n = \beta^n$ with $\beta = 577 - 408\sqrt2$. Here $Z^3 = uY$, $\nu(Z) = (1 - \delta_1)/3 = -192 + 136\sqrt2$ and $D = \frac13$. The condition (44.2) reads $-2 \le (-2 - \delta_1)/3$, that is $\delta_1 \le 4$, which holds. The extension is
$$\theta^3 - \theta = u^{-2}Y.$$
Here $w = -193 + 136\sqrt2$. Since $193 \equiv 1$ modulo $3$, $w \notin 3\Gamma$. The distance is $\operatorname{dist}(\theta, L) = -1 + \frac13 = -\frac23$.

In both cases $w \notin p\Gamma$, so $L(Z, \theta)/L(Z)$ is ramified of degree $p$ by Theorem 9.44.2, part 5. Also $\theta \notin H$. Indeed, $tZ \in H$, while $\theta_1$ has the value $w/p \notin \Gamma$, so $\theta_1 \notin H$. The same holds for every conjugate $\theta + i$. So $L(\theta)$ has no embedding into $H$ over $L$.

Status: a result of this project from the research notes of round 31, checked by the referee report on them. The report checks the values by hand and with exact arithmetic.

This statement is not in Lean.

*Proof.* For E2, $\delta_1 = 3 - 2\sqrt2$, so $\nu(Z) = (-2 + 2\sqrt2)/2 = \sqrt2 - 1$. Then $w = -1 + \sqrt2 - 1$, and $\varphi(\theta) = u^{-2}Z^2 = u^{-1}Y$. For E8, $577 \equiv 1$ and $408 \equiv 0$ modulo $3$, so every $\delta_n$ lies in the class $(1, 0)$ and $g = 1$. Then $\nu(Z) = (1 - 577 + 408\sqrt2)/3 = -192 + 136\sqrt2$, $w = -193 + 136\sqrt2$, and $\varphi(\theta) = u^{-3}Z^3 = u^{-2}Y$. The distances are $\nu(t) + D$ by Corollary 9.44.3. If $\theta + i \in H$, then $\theta_1 = \theta + i - i - tZ \in H$, and $\nu(\theta_1) \in \Gamma$, which is false. An embedding of $L(\theta)$ into $H$ over $L$ would send $\theta$ to a root $\theta + i$ of $X^p - X - t^pZ^p$ in $H$. $\square$

The relation to Theorem 9.41.9. The element $\theta_1$ is the root of $X^p - X - su^{-\gamma}W - f$ of Theorem 9.41.9 with $s = 1$, $f = 0$ and $W = Z$. When $w \notin p\Gamma$, as for E2 and E8, $\operatorname{dist}(\theta_1, L) = w/p$, and it is attained at $0$: an element $d \in L$ with $\nu(\theta_1 - d) > w/p$ would have $\nu(d) = w/p$, which is not in $\Gamma$. Adding the purely inseparable element $tZ$ moves the root to $\theta = tZ + \theta_1$. Over $L(Z)$ this changes nothing, because $L(Z, \theta) = L(Z, \theta_1)$. Over $L$ it turns the root into an immediate extension. So the remark after Example 9.41.10, that the roots of Theorem 9.41.9 are not candidates for the question of Section 9.34, stays true for $\theta_1$. But its companion $\theta$ is a candidate, and it answers the question.

**Corollary 9.44.5 (Question 9.34.13 has the answer no).** Let $L$, $\eta$, $t$ and $\theta$ be as in Theorem 9.44.2. Then $\theta \notin L^{1/p^\infty} + \hat L$. In particular, in the setting (S1) with $\eta = Z = W_{\rho_0}$, the element $\theta$ of Corollary 9.44.3 lies in $B^{ac}$, $\operatorname{dist}(\theta, h(B))$ is finite and not attained, and $\theta$ is not of the form $\beta(Z) + c$ with $\beta$ a Möbius transformation over $K_0$ and $c \in \hat L$. So the answer to Question 9.34.13 is no: $L(Z)$ does not carry all of the immediate algebraic defect of $L$. This holds in particular for E2, that is for $\delta_n = \lambda^{2n}$ with $p = 2$.

Status: a result of this project from the research notes of round 31, checked by the referee report on them.

This statement is not in Lean.

*Proof.* Suppose that $\theta = e + c$ with $e \in L^{1/p^\infty}$ and $c \in \hat L$. Then $c = \theta - e$ is algebraic over $L$. Let $L^{ac}$ be the algebraic closure of $L$ in $\mathbb{M}$. Since $L$ is henselian, $\nu$ has a unique extension from $L$ to $L^{ac}$, so $\nu(\sigma y) = \nu(y)$ for every $\sigma \in \operatorname{Aut}(L^{ac}/L)$ and every $y \in L^{ac}$. By Theorem 9.44.2, part 4, the polynomial $X^p - X - t^p\eta^p$ is irreducible over $L$, with the roots $\theta + i$. So there is $\sigma \in \operatorname{Aut}(L^{ac}/L)$ with $\sigma(\theta) = \theta + 1$. Let $e^{p^m} \in L$. Then $\sigma(e)^{p^m} = e^{p^m}$, and the Frobenius map is injective, so $\sigma(e) = e$. Hence $\sigma(c) = c + 1$.

Since $c \in \hat L$, there is $d \in L$ with $\nu(c - d) > 0$. Then $\nu(c + 1 - d) = \nu(\sigma(c - d)) = \nu(c - d) > 0$. But $(c + 1 - d) - (c - d) = 1$, so $0 = \nu(1) \ge \min(\nu(c + 1 - d), \nu(c - d)) > 0$. This is a contradiction.

For the special case, $\theta$ is a root of $X^p - X - t^pu^gY$, which has coefficients in $B$, so $\theta \in B^{ac}$. Its distance to $h(B)$ is given by Corollary 9.44.3. If $\beta$ is a Möbius transformation over $K_0$, then $\beta(Z)^p$ lies in $K_0(Z^p) \subseteq L$, so $\beta(Z) \in L^{1/p^\infty}$. $\square$

The corrected form of Question 9.34.13 asks whether every proper immediate algebraic extension of $L$ becomes ramified or trivial over $L(Z)$. By Proposition 9.53.22 it is equivalent to the algebraic maximality of $L(Z)$. An independent Artin-Schreier defect extension of $L$ in the sense of Definition 9.25.3 would give a negative answer, and the converse is not known. This question is open (What stays open, item 1).

### Part B. Members of regime (A) with centers inside $F^h$

Remark 9.37.11 observes that all members of regime (A) known before this section have centers $\mu Z + c$ that lie outside $F^h$. The reason is that such a center is purely inseparable over $h(B)$ modulo $h(B)$. The defect of Part A is separable, and Krasner's lemma pulls it into $F^h$. This gives members of regime (A) for which side 1 of (G2) and (G3) fail.

**Theorem 9.44.6 (members of regime (A) with centers in $F^h$).** Take a one-class setting, with $\lambda \le 0$ in (S3). Let $t$ be a monomial of $K_0$ with (44.2) for $\eta = Z$, let $\theta$ be as in Theorem 9.44.2, and put $w = \nu(t) + \nu(Z)$. Let $\mu \in K_0^\times$ be a monomial with $\nu(\mu) > -w$. Let $\gamma' \in \Gamma$ be positive, and let $N$ be an integer with $N\gamma' > \nu(\mu)$. Let $x \in u^{N\gamma'}k[[u^{\gamma'}]]$ be transcendental over $B(\theta)$, and put $z = \mu\theta + x$.

1. $(Y, z)$ is a generalized Hahn datum in regime (A), and $\nu(z) = \nu(\mu) + w > 0$.
2. $\operatorname{dist}(z, B) = \nu(\mu) + \nu(t) + D$. It is not attained, and $z$ is not dense over $B$.
3. $\mu\theta$ lies in $F^h$. Hence $\theta \in A(B) \setminus h(B)$, and side 1 of (G2) fails. Since $\nu(z - \mu\theta) = \nu(x) > \operatorname{dist}(z, B)$, the property (G3) fails as well.
4. $F^\sharp \subseteq \operatorname{cl}(Y)$. So $\tau(F^\sharp) \le 1$ and $\tau(F^\flat) \le 1$, and neither field lies in (O2).

Such elements $x$ exist: $B(\theta)$ has finite transcendence degree over $k$, and the paragraph after Proposition 9.33.40 applies with $B(\theta)$ in place of $B(Z)$.

Status: a result of this project from the research notes of round 31, checked by the referee report on them, after two repairs, which we apply: the passage from $L$ to $B$ in step (c) uses the symmetric form of Lemma 9.44.1, and in the E8 instance of Example 9.44.7 the element $x$ is transcendental over $B(\theta)$.

This statement is not in Lean.

*Proof.* Put $\Lambda = \nu(\mu) + \nu(t) + D$.

(a) The element $x$ lies in $\hat K_0$. Its partial sums lie in $k[u^{\gamma'}] \subseteq K_0$, and the values of the remainders tend to infinity.

(b) Values. By Theorem 9.44.2, part 1, $\nu(tZ) = w < w/p = \nu(\theta_1)$, so $\nu(\theta) = w$ and $\nu(\mu\theta) = \nu(\mu) + w > 0$. Also $\nu(t) + D \le w/p < 0$, so $\Lambda < \nu(\mu) < N\gamma' \le \nu(x)$.

(c) Distance. By Theorem 9.44.2, part 3, $\operatorname{dist}(\mu\theta, L) = \Lambda$, and it is not attained. In particular $\mu\theta \notin L$. By Lemma 3.57.1, $B \subseteq L \subseteq \hat B$. Lemma 9.44.1 with $F = B$ and $F' = L$ gives $\operatorname{dist}(\mu\theta, B) = \Lambda$, not attained. For $c \in B$ we have $\nu(\mu\theta - c) < \Lambda < \nu(x)$, so $\nu(z - c) = \nu(\mu\theta - c)$. This gives part 2, and $\nu(z) = \nu(\mu\theta) > 0$.

(d) The datum. The element $Y$ is transcendental over $K_0$. The element $z - x = \mu\theta$ lies in $B(\theta)$, and $x$ is transcendental over $B(\theta)$, so $z$ is transcendental over $B(\theta)$ and over $B$. So $Y$ and $z$ are algebraically independent over $K_0$. For immediacy, put $E' = L(\theta)$. It is immediate over $L$ by Theorem 9.44.2, part 4. The field $L$ is immediate over $K_0$, since $B \subseteq H$ has the value group $\Gamma$ and the residue field $k$, and a henselization is immediate. By (a), $E'(x) \subseteq \hat E'$, and a completion is immediate. So $F^\sharp = K_0(Y, z) \subseteq E'(x)$ is immediate over $K_0$. The exponents of $Y$ increase strictly to $\lambda \le 0$. So $(Y, z)$ is a generalized Hahn datum (Definition 9.37.1).

(e) The type. By (c), $\operatorname{dist}(z, B) = \Lambda < \infty$. The element $\mu\theta$ is algebraic over $B$, and $\nu(z - \mu\theta) = \nu(x) > \Lambda$ by (b). If the type of $z$ over $B$ were transcendental, Lemma 9.6.1, part 1, with $\Omega' = \mathbb{M}$, would give $\nu(z - \mu\theta) < \Lambda$. So the type of $z$ is not transcendental. The field $B(z) \subseteq F^\sharp$ is immediate over $B$, so $\nu(z - B)$ has no largest element (Lemma 9.2.2, part 1), and the type of $z$ over $B$ is algebraic. By (c) it is not dense. So $z$ is a member of regime (A) for $B$ in the sense of Definition 9.33.39, read in $\mathbb{M}$ as Definition 9.37.1 allows. The element $z$ need not lie in $H$, and it does not for E2 and E8, by Example 9.44.4.

(f) Krasner. The element $\mu\theta$ is a root of
$$P(X) = X^p - \mu^{p-1}X - \mu^pt^pZ^p = \mu^p\varphi(X/\mu),$$
which has coefficients in $B \subseteq F^h$ by (44.1). Its roots are the $\mu(\theta + i)$ with $i \in \mathbb{F}_p$. They are pairwise distinct, so $P$ is separable, and the root differences $\mu i$ with $i \ne 0$ have the value $\nu(\mu)$. Now $z \in F^h$, the field $F^h$ is henselian, and $\nu(z - \mu\theta) = \nu(x) > \nu(\mu)$. Lemma 9.5.27, with $\Omega = \mathbb{M}$, the henselian field $F^h$, $g = P$, the root $\mu\theta$ and $y = z$, gives $\mu\theta \in F^h$. So $\theta \in F^h \cap B^{ac} = A(B)$, and $\theta \notin L = h(B)$ by Theorem 9.44.2, part 4. For (G3), the element $b = \mu\theta$ lies in $B^{ac}$ and in $F^h$, and $\nu(z - b) = \nu(x) > \Lambda = \operatorname{dist}(z, B)$.

(g) The invariant $\tau$. By (a), $x \in \hat K_0 \subseteq \operatorname{cl}(\emptyset) \subseteq \operatorname{cl}(Y)$, and $\theta \in B^{ac} \subseteq \operatorname{cl}(Y)$. The closure $\operatorname{cl}(Y)$ contains $K_0(Y)^{ac}$ (Definition 9.8.1), and it is a field (Lemma 9.8.2, part 1). So $z$ and $F^\sharp$ lie in $\operatorname{cl}(Y)$, and $\tau(F^\sharp) \le 1$ (Definition 9.8.1). Theorem 9.37.5, part 2, gives $\tau(F^\flat) = \tau(F^\sharp)$. Fields of (O2) have $\tau = 2$ (Remark 9.19.1). $\square$

**Example 9.44.7 (instances over E2 and E8).** Use Example 9.44.4, with $t = u^{-1}$ and $\mu = u$.

1. E2. Here $w = \sqrt2 - 2$, and $\nu(\mu) = 1 > 2 - \sqrt2 = -w$. Take $x \in u^2k[[u]]$ transcendental over $B(\theta)$. Then $z = u\theta + x$ has $\nu(z) = 1 + \sqrt2 - 2 = \sqrt2 - 1$ and $\operatorname{dist}(z, B) = 1 - 1 + \frac12 = \frac12$, and $\theta \in F^h$.
2. E8. Here $w = -193 + 136\sqrt2$, and $\nu(\mu) = 1 > 193 - 136\sqrt2 = -w$, since $-w$ is about $0.667$. Take $x \in u^2k[[u]]$ transcendental over $B(\theta)$. Then $\operatorname{dist}(z, B) = 1 - 1 + \frac13 = \frac13$, and $\theta \in F^h$.

Status: a result of this project from the research notes of round 31, checked by the referee report on them, after a repair, which we apply: in the E8 instance, $x$ is transcendental over $B(\theta)$.

This statement is not in Lean.

These members do not contradict Proposition 9.37.10 or Remark 9.37.11. Both assume $\tau(F^\sharp) = 2$, and here $\tau \le 1$. The members show that without this hypothesis side 1 of (G2) and (G3) can fail in regime (A). The next theorem treats centers of this kind with $\tau = 2$, if such data exist.

**Theorem 9.44.8 (the exchange with a generator in $F^h$).** Theorem 9.39.17 holds with (H$_\gamma$) replaced by

- (H$'_\gamma$) $\gamma = b^q$ lies in $F^h$, and $Y \in h(K_0(\gamma))$.

Under (H$'_\gamma$), $\gamma$ is transcendental over $K_0$.

Status: a result of this project from the research notes of round 31, checked by the referee report on them, after a repair, which we apply: part 4 excludes $\Lambda^* = \infty$ through the algebraic independence of $Y$ and $z$.

This statement is not in Lean.

*Proof.* If $\gamma$ were algebraic over $K_0$, then $h(K_0(\gamma))$ would be algebraic over $K_0$, and it could not contain $Y$, which is transcendental over $K_0$ (Definition 9.37.1, part 3). So $\gamma$ is transcendental over $K_0$.

We go through the proof of Theorem 9.39.17. In part 1 the hypothesis $\gamma \in h(B)$ is used once, to get $w^q = z^q - \gamma \in F^h$ from $h(B) \subseteq F^h$. Under (H$'_\gamma$) this holds directly. The rest of part 1 uses only $Y \in h(K_0(\gamma))$ and $z, w^q \in F^h$: the algebraic independence of $z$ and $w^q$, the inclusion $F' \subseteq F^h$, and $F^\sharp \subseteq h(F')$, through $\gamma = z^q - w^q \in F'$. Part 2 uses that $\operatorname{cl}(z)$ or $\operatorname{cl}(w^q)$ would contain $h(K_0(\gamma))$, and part 3 uses parts 1 and 2. None of them uses $\gamma \in h(B)$.

Part 4 excludes $\Lambda^* = \infty$ by the argument that $z^q = \gamma$ is algebraic over $B$. Under (H$'_\gamma$) this need not hold, and we replace it as follows. If $\Lambda^* = \infty$, then (a) gives $w = 0$, so $z = b$ and $\gamma = z^q$. Then $Y \in h(K_0(z^q))$, which is algebraic over $K_0(z)$. This contradicts the algebraic independence of $Y$ and $z$ (Definition 9.37.1, part 3). So $\Lambda^* < \infty$. The rest of part 4 does not use the form of $\gamma$. $\square$

This removes the restriction stated after Theorem 9.39.17, that the theorem does not cover centers that are separable over $B$ and not in $h(B)$, for the roots of Theorem 9.44.2.

**Corollary 9.44.9 (Artin-Schreier centers with $\tau = 2$).** Take a one-class setting, and let $t$ and $\theta$ be as in Theorem 9.44.6. Let $(Y, z)$ be a generalized Hahn datum with $\tau(F^\sharp) = 2$ and $z = \mu\theta + w'$, where $\mu \in K_0^\times$ and $\nu(w') > \nu(\mu)$. Then (H$'_\gamma$) holds with $q = 1$, $b = \mu\theta$ and $\gamma = \mu\theta$. So:

1. $F^h = h(K_0(z, w'))$, and M($F^\sharp$) holds if and only if M($K_0(z, w')$) holds.
2. M($F^\sharp$) holds if $z$ has transcendental type over $K_0(w')$, or if $w'$ has transcendental type over $K_0(z)$, or if (a) $\nu(w') \ge \Lambda^*$ and (b) $\nu(\mu\theta - a) < \Lambda^*$ for every $a \in K_0(w')^{ac}$, where $\Lambda^* = \operatorname{dist}(\mu\theta, K_0)$.
3. $\theta \in A(B) \setminus h(B)$, so the datum does not have (G2). If also $\nu(w') > \operatorname{dist}(\mu\theta, B)$, it does not have (G3).
4. If such a datum lay in (O2), it would not have (G2). So by Proposition 9.37.10, part 4, such data are never counterexamples to statement (b) of Corollary 9.19.6.

Under the hypothesis (Gen) of Section 9.53 such data exist, and they have M (Theorems 9.53.18 and 9.53.19). Whether they exist when the $c_n$ lie in the algebraic closure of $\mathbb{F}_p$, for example for the literal E2 and E8, is open.

Status: a result of this project from the research notes of round 31, checked by the referee report on them.

This statement is not in Lean.

*Proof.* The element $\mu\theta$ is a root of the polynomial $P$ of step (f) of the proof of Theorem 9.44.6, whose root differences have the value $\nu(\mu)$. Since $z \in F^h$ and $\nu(z - \mu\theta) = \nu(w') > \nu(\mu)$, Lemma 9.5.27 gives $\mu\theta \in F^h$. By Theorem 9.44.2, part 2, and (44.1), $\theta^p - \theta = t^p(a_0Y + a_1)$, so
$$Y = \frac{\theta^p - \theta}{t^pa_0} - \frac{a_1}{a_0} \in K_0(\theta) = K_0(\gamma) \subseteq h(K_0(\gamma)).$$
So (H$'_\gamma$) holds, and Theorem 9.44.8 gives parts 1 and 2 through parts 1 to 4 of Theorem 9.39.17, with $w = w'$ and $q = 1$. For part 3, $\theta \in F^h \cap B^{ac}$, and $\theta \notin h(B)$ by Theorem 9.44.2, part 4. If $\nu(w') > \operatorname{dist}(\mu\theta, B)$, then $\nu(z - c) = \nu(\mu\theta - c)$ for every $c \in B$, because the distance of $\mu\theta$ to $B$ is not attained (step (c) of the proof of Theorem 9.44.6). So $\operatorname{dist}(z, B) = \operatorname{dist}(\mu\theta, B) < \nu(z - \mu\theta)$, and $b = \mu\theta$ violates (G3). Part 4 follows from part 3 and Proposition 9.37.10, part 4. $\square$

When $w'$ is not in $\hat K_0$, the immediacy argument of step (d) of the proof of Theorem 9.44.6 fails. So the existence of data as in Corollary 9.44.9 needs a new idea, for example the coefficient lemma 9.8.13 combined with the extension $L(\theta)$. Section 9.53 carries out this idea with the coefficient lemma 9.9.1, under the hypothesis (Gen). When $\tau = 2$, condition (b) of part 2 alone gives M, without (a) (Proposition 9.67.4, part 4).

**Remark 9.44.10 (FIN over the one-class bases).** For the data of Theorem 9.44.6, $\theta \in A(B) \setminus h(B)$, so $A(B)$ contains $h(B)(\theta)$, and $[A(B) : h(B)] \ge p$. So over the one-class bases, $A(B) = h(B)$ cannot follow from a separable algebraic maximality of $h(B)$, and any argument for FIN at $B$ over these bases must bound the degree $[A(B) : h(B)]$. It cannot prove equality. This section does not decide FIN for the fields of (O2). Section 9.53 bounds the degree conditionally: if $L(Z)$ is separably defectless, then $[A(B) : h(B)] \le p$ (Proposition 9.53.6 and Corollary 9.53.7), and for the data of Theorem 9.44.6, $A(B) = h(B)(\theta)$ (Corollary 9.53.3).

Status: a result of this project from the research notes of round 31, checked by the referee report on them.

This statement is not in Lean.

### Part C. Side 2 and the cell of the flat field

Part B concerns side 1 of (G2). This part looks at side 2, $A(K_0(z)) = h(K_0(z))$, for the centers $\mu Z$, and at the cell of the flat field $F^\flat$ for all known members of regime (A). By Remark 9.39.10, $F^\flat$ can lie in cell 4 only if $z$ has algebraic type over $U = K_0(Y + z)$.

**Proposition 9.44.11 (side 2 for the centers $\mu Z$).** Let $Z \in H$ with $Z^p = a_0Y + a_1$, where $a_0 \in K_0^\times$ and $a_1 \in K_0$, as in Example 9.39.13. By (44.1) this covers the one-class settings. Let $(Y, z)$ be a generalized Hahn datum with $\tau(F^\sharp) = 2$ and $z = \mu Z + w$ with $\mu \in K_0^\times$. Put
$$c = \frac{z^p}{\mu^pa_0} - \frac{a_1}{a_0} \in K_0(z).$$
Then $Y - c = -w^p/(\mu^pa_0)$. The element $Y$ has an approximation type over $K_0(z)$, and it is the image of the type of $w^p$ over $K_0(z)$ under the affine map $y \mapsto c - y/(\mu^pa_0)$ over $K_0(z)$.

1. Assume that $w^p$ has transcendental type over $K_0(z)$. Then $Y$ has transcendental type over $K_0(z)$, $A(K_0(z)) = h(K_0(z))$, the swapped data $(x, z, Y)$ lie in cell 2, and M($F^\sharp$) holds. In particular $F^\sharp$ is not in (O2).
2. So if $F^\sharp$ lies in (O2), then $w^p$ has algebraic type over $K_0(z)$. For every $c' \in K_0(z)$, the elements $Y - c'$ and $Y$ have the same kind of type over $K_0(z)$. So Proposition 9.39.12, part 6, read for the swapped data with $c' \in K_0(z)$, never gives side 2 of (G2) for a datum of this form in (O2).

Status: a result of this project from the research notes of round 31, checked by the referee report on them, after a repair, which we apply: the cell claim cites the proof of Theorem 9.37.7, part 3, and the existence of the type of $Y$ over $K_0(z)$ is proved.

This statement is not in Lean.

*Proof.* In characteristic $p$, $z^p = \mu^pZ^p + w^p = \mu^p(a_0Y + a_1) + w^p$. Solving for $Y$ gives $Y - c = -w^p/(\mu^pa_0)$.

The type of $Y$. By Lemma 9.39.11, part 1, $\operatorname{dist}(Y, K_0(z)) \le \operatorname{dist}(Y, K_0(z)^{ac}) < \infty$, since $\tau(F^\sharp) = 2$. The field $F^\sharp = K_0(z)(Y)$ is immediate over $K_0(z)$, and $Y \notin K_0(z)$, so $\nu(Y - K_0(z))$ has no largest element (Lemma 9.2.2, part 1). So $Y$ has an approximation type over $K_0(z)$, which is transcendental or algebraic (Definition 3.58.2). An affine map $y \mapsto \alpha y + \beta$ with $\alpha \in K^\times$ and $\beta \in K$ maps $K$ onto itself and adds $\nu(\alpha)$ to all values $\nu(y - a)$. So it maps a pseudo Cauchy sequence in $K$ with the limit $y$ to one with the limit $\alpha y + \beta$, and it keeps the kind of the type, since $f(X) \mapsto f(\alpha X + \beta)$ is a bijection of $K[X]$. This gives the statement on types.

(1) Let $w^p$ have transcendental type over $K_0(z)$. Then so has $Y$. By Lemma 9.39.11, part 2, the data $(x, z, Y)$ are data of T5-R. The proof of Proposition 9.39.12, part 6, uses only that the data are data of T5-R in the given order. Applied to $(x, z, Y)$ with $c = 0$, it gives $A(K_0(z)) = h(K_0(z))$. For the cell, argue as in the proof of Theorem 9.37.7, part 3, for the data $(x, z, Y)$: the second generator $Y$ has transcendental type over the first field $K_0(z)$, so $F^\sharp = K_0(z, Y)$ lies in cell 2, and Theorem 9.3.3 gives M($F^\sharp$). Fields of (O2) do not have M (Remark 9.19.1).

(2) The first claim is part 1. For the second, $y \mapsto y - c'$ is an affine map over $K_0(z)$. $\square$

The members of regime (A) with $\tau = 2$ of Theorem 9.34.8 and Proposition 9.37.13 have centers $\mu Z$. For them, side 2 of (G2) is a statement on the type of $w^p$ over $K_0(z)$, and this type is not known. The question does not matter for (O2) there, because these members have M (Corollary 9.34.11 and Theorem 9.37.12).

**Proposition 9.44.12 (the cell of the flat field for the known members).** Let $(Y, z)$ be a generalized Hahn datum with $z = b + x$, where $b \in B^{ac}$, $x \in \hat K_0$, and $Y + b$ is transcendental over $K_0$. Put $U = K_0(Y + z)$. Then $z$ is algebraic over $\hat U$, and exactly one of the following holds.

1. $z \in \hat U$. Then $z$ is dense over $U$, and $F^\flat$ lies in cell 3 with M($F^\flat$) (Remark 9.39.10).
2. $z \notin \hat U$. Then $z$ has algebraic type over $U$.

So the case of transcendental type in Remark 9.39.10 never occurs for such data. The hypotheses hold for the members of Corollary 9.33.41, Proposition 9.33.42 and Proposition 9.34.6, with $b = \mu Z$; for the members of Theorem 9.39.21, part 4, and of Theorem 9.41.16, with $b = \mu Z$ and $x = x'$; and for the members of Theorem 9.44.6, with $b = \mu\theta$.

Status: a result of this project from the research notes of round 31, checked by the referee report on them.

This statement is not in Lean.

*Proof.* The element $Y + b = (Y + z) - x$ lies in $\hat U$. The field $K_0(Y, b)$ has transcendence degree $1$ over $K_0$, and it contains $Y + b$, which is transcendental over $K_0$. So $K_0(Y, b)$ is algebraic over $K_0(Y + b) \subseteq \hat U$. Hence $b$ is algebraic over $\hat U$, and so is $z = b + x$.

In rank one, $z$ is dense over $U$ if and only if $z \in \hat U$. This is case 1, and Remark 9.39.10 applies.

Case 2. Let $z \notin \hat U$. Then $d = \operatorname{dist}(z, U)$ is finite. The field $U(z) \subseteq F^\sharp$ is immediate over $U$, so $\nu(z - U)$ has no largest element (Lemma 9.2.2, part 1). Choose $c_n \in U$ with $\nu(z - c_n)$ increasing strictly to $d$. Then $(c_n)$ is a pseudo Cauchy sequence in $U$ with the limit $z$. Let $f$ be the minimal polynomial of $z$ over $\hat U$, of degree $m$, with the roots $z = z_1, z_2, \dots, z_m$ in $\mathbb{M}$. For each $i$, either $\nu(c_n - z_i)$ is eventually constant, or $z_i$ is also a limit and $\nu(c_n - z_i) = \nu(c_n - c_{n+1})$ for large $n$, which is increasing and less than $d$. So $\nu(f(c_n)) = \sum_i\nu(c_n - z_i)$ is bounded above, by $l$ say, and it is eventually strictly increasing, because the term with $i = 1$ is strictly increasing and the others are eventually constant or increasing. Choose $N$ with $N + m\min(0, \nu(z)) > l$, and choose $g \in U[X]$ of degree $m$ whose coefficients differ from those of $f$ by elements of value greater than $N$. This is possible because $U$ is dense in $\hat U$. For large $n$, $\nu(c_n) = \nu(z)$, so $\nu(f(c_n) - g(c_n)) > l \ge \nu(f(c_n))$, and $\nu(g(c_n)) = \nu(f(c_n))$. So $\nu(g(c_n))$ is eventually strictly increasing, and $(c_n)$ is of algebraic type (Definition 3.58.1, part 3). The values $\nu(z - c_n)$ are cofinal in $\nu(z - U)$. If the type of $z$ over $U$ were transcendental, Lemma 3.58.4, part 2, would make $(c_n)$ of transcendental type. So $z$ has algebraic type over $U$.

The listed members. By (44.1), $Y + \mu Z = (Z^p - a_1)/a_0 + \mu Z$ is a nonconstant polynomial over $K_0$ in $Z$. By Corollary 9.44.9, $Y + \mu\theta = (\theta^p - \theta)/(t^pa_0) - a_1/a_0 + \mu\theta$ is a nonconstant polynomial over $K_0$ in $\theta$. The elements $Z$ and $\theta$ are transcendental over $K_0$, because $Y$ lies in $K_0(Z)$ and in $K_0(\theta)$. In all listed cases $x \in \hat K_0$: the elements of $u^{N\gamma}k[[u^\gamma]]$ lie in $\hat K_0$ by step (a) of the proof of Theorem 9.44.6, and $L_\emptyset = \hat K_0$ in Proposition 9.34.6. $\square$

**Corollary 9.44.13 (the Krasner threshold for Proposition 9.34.6).** Let $z = \mu Z + x$ be a member as in Proposition 9.34.6, with $Z^p = u^gY$. Put
$$r_0 = \frac{\nu(\mu) + g}{p - 1}.$$
Then $F^\flat$ is in case 1 of Proposition 9.44.12, and so in cell 3, if and only if $Z \in \hat U$, if and only if $\operatorname{dist}(Z, U) > r_0$. Otherwise $z$ has algebraic type over $U$, and the cell of $F^\flat$ is open.

Status: a result of this project from the research notes of round 31, checked by the referee report on them.

This statement is not in Lean.

*Proof.* Since $x \in \hat K_0$ and $\mu \in K_0^\times$, $z \in \hat U$ if and only if $Z \in \hat U$. As in the proof of Proposition 9.34.6, $Z$ is a root of
$$f(X) = X^p + \mu u^gX + u^g(x - t_2), \qquad t_2 = Y + z,$$
which has coefficients in $\hat U$. In characteristic $p$, $f(Z + r) = f(Z) + r^p + \mu u^gr$. So the roots of $f$ are the $Z + r$ with $r = 0$ or $r^{p-1} = -\mu u^g$, and the nonzero $r$ have the value $r_0$. The derivative of $f$ is the nonzero constant $\mu u^g$, so $f$ is separable. The field $\hat U$ is complete of rank one, so it is henselian. If some $c \in U$ has $\nu(Z - c) > r_0$, then Lemma 9.5.27, with the henselian field $\hat U$ and $y = c$, gives $Z \in \hat U$. Conversely, $Z \in \hat U$ gives $\operatorname{dist}(Z, U) = \infty > r_0$. $\square$

For E2 with $\mu = 1$ (Example 9.34.7), $r_0 = 1$, while the partial sums of $Z$ give only $\operatorname{dist}(Z, U) \ge \operatorname{dist}(Z, K_0) = \frac12$. Whether $\operatorname{dist}(Z, U) > 1$ is not known. So the cell of $F^\flat$ for Example 9.34.7 stays open, and Question 9.8.26 is untouched. Theorem 9.51.9 shows that $\operatorname{dist}(Z, U) = \frac12$, so this member lies in case 2. Corollary 9.61.8, part 3, shows that every member of Proposition 9.34.6 lies in case 2, and Corollary 9.61.4 shows that $F^\flat$ lies in cell 3 for all of them, through the good pair $(\zeta, t_2)$.

### Part D. The removal lemma in bounded degree

We return to the base and use the notation of Section 9.33, with $\Gamma_0$ for the value group. The removal lemma (Theorem 9.33.18) assumes (H1'), (H2) and (SEP). The sequences E4, E6 and E7 of Example 9.33.38 satisfy (H0), (H2) and (SEP), but they fail (H1'). We show that (H1') enters the proof only through (H0) and a weight inequality, and that the weight inequality is needed only up to the $Y$-degree of the polynomial.

**Definition 9.44.14 (the weight inequalities).** A *relation* is an identity
$$p^a\delta_n = \sum_{t=1}^Tp^{b_t}\delta_{m_t}$$
with integers $a, b_t \ge 0$, $n, m_t \ge 1$ and $T \ge 1$, in which each level $b$ occurs for at most $p - 1$ indices $t$. Its *weight* is $W = \sum_tp^{b_t}$. It is *trivial* if $T = 1$, $b_1 = a$ and $m_1 = n$. For $d \in \{1, 2, \dots\} \cup \{\infty\}$, the sequence $(\delta_n)$ satisfies (WI$_d$) if every relation of weight $W \le d$ has $W \ge p^a$, with equality only for the trivial relation. We write (WI) for (WI$_\infty$) and (W) for (WI$_{p-1}$).

Status: a definition of this project from the research notes of round 31, checked by the referee report on them.

This statement is not in Lean.

Under (H1'), (WI) holds by Lemma 9.33.3. When $W \le p - 1$, every $b_t$ is $0$. So (W) says that no relation $p^a\delta_n = \sum_{t \le T}\delta_{m_t}$ with $a \ge 1$ and $T \le p - 1$ exists. The case $a = 0$ needs nothing: then $W = T \ge 1 = p^a$, with equality only if $T = 1$, and then $\delta_{m_1} = \delta_n$ gives $m_1 = n$, since the sequence is strictly decreasing. A relation stays a relation after the normalization of Section 9.33, so (WI$_d$) is not affected by it.

**Lemma 9.44.15 (where (H1') enters the removal lemma).** In the proof of Theorem 9.33.18, the hypothesis (H1') is used only in two ways.

1. Through (H0), which is (H1') with $N = 1$: in Proposition 9.33.11, in Lemma 9.33.10, in Lemma 9.33.14, part 3, and in Step 3 of the proof of Theorem 9.33.17, each time through Lemma 9.33.1, part 4.
2. Through the weight inequality of Lemma 9.33.3 and its case of equality, in the block step of the proof of Lemma 9.33.12. The claim $\min_tb_t \ge a$ of Lemma 9.33.3 is never used.

Each block relation of that step is a relation in the sense of Definition 9.44.14 of weight at most $i'$, where $(i', h)$ is the pair of the candidate. Every pair of every expansion that the proof forms for a polynomial $c \in K_\Delta[Y]$ of $Y$-degree $d$ has $i' \le d$.

Status: a result of this project from the research notes of round 31, checked by the referee report on them. The referee report checks it against Part B of Section 9.33.

This statement is not in Lean.

*Proof.* This is a reading of the proofs of Proposition 9.33.11, Lemmas 9.33.10, 9.33.12, 9.33.14 and 9.33.16, and Theorems 9.33.17 and 9.33.18. Lemma 9.33.3 is cited once in Part B of Section 9.33, in the block step of the proof of Lemma 9.33.12. That step uses only this: the block of $n_{l,s}$ has a weight at least $p^{a_l + j}$, with equality if and only if it is the single coordinate at the level $a_l + j$ with $m = n_{l,s}$. Every other class hypothesis in these proofs is (H0), used through Lemma 9.33.1, part 4. Lemma 9.33.16 uses no class hypothesis. The choice of the class of $g'$ in Lemma 9.33.12 uses (H2) and Lemma 9.33.1, part 1, which holds for every admissible $\Delta$.

The weight bound. The coordinates of a block form a subset of the coordinates $(b, t)$ with $t \le i'_b$ of one tuple of $\Psi_M^{i'}$, and the total weight of these coordinates is $\sum_bp^bi'_b = i'$. Each level carries at most $i'_b \le p - 1$ coordinates, so a block relation is a relation in the sense of Definition 9.44.14. For a polynomial of $Y$-degree $d$, the first expansion has pairs with $i' \le d$. Each step of the loop of Proposition 9.33.11 replaces a pair $(k, h)$ by $(k/p, h/p)$, so it does not increase $i'$. The deeper expansion $c''$ of Theorem 9.33.17 has indices $j \le d$. $\square$

**Theorem 9.44.16 (the removal lemma in bounded degree).** Assume (H0), (H2), (SEP) and (WI$_d$) for some $d \ge 1$.

1. Let $\Delta$ be admissible, and let $c \in K_\Delta[Y]$ have $Y$-degree at most $d$. If $c \in \varphi(H_\Delta)$, then $c \in \varphi(B_\Delta) + \mathcal O_{B_\Delta}$.
2. If $d = \infty$, then Theorem 9.33.18 holds with (H1') replaced by (H0) and (WI). In this case $L$ is algebraically maximal.

Status: a result of this project from the research notes of round 31, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) Run the proof of Theorem 9.33.18 for the polynomial $c$. Degree $0$ and case (a) use only (H0), through Lemma 9.23.16, Lemma 9.33.8, part 4, and Lemma 9.33.10. In case (b), Lemma 9.33.12 needs, by Lemma 9.44.15, the weight inequality only for block relations of weight at most $i' \le d$, which is (WI$_d$). In case (c), Theorem 9.33.17, part 2, passes to its part 1. There the deeper expansion of $c'(Y)$ again has $Y$-degree at most $d$, and Step 4 applies Lemma 9.33.12 to it, again under (WI$_d$). So $c \notin \varphi(H_\Delta)$ in cases (b) and (c), and in case (a) with $\alpha \ne 0$. The remaining case (a) with $\alpha = 0$ gives $c \in \varphi(B_\Delta) + \mathcal O_{B_\Delta}$.

(2) With $d = \infty$ part 1 holds for every polynomial, and the last paragraph of the proof of Theorem 9.33.18 extends it to every $c \in B_\Delta$. Under (H0) and (H2), no $L_\Delta$ has a proper immediate purely inseparable extension (Corollary 9.41.5, part 1). So Proposition 9.41.14, parts 2 and 3, applies and gives the algebraic maximality of $L$. $\square$

For an arbitrary $c \in B_\Delta$, the proof of Theorem 9.33.18 replaces $c$ by a polynomial $P$ with $\nu(c - P) > 0$, and the degree of $P$ is not controlled. So for finite $d$, part 1 is a statement about polynomials only.

Now let $p = 3$ and $\delta_n = \beta^n$ with $\Gamma_0 = \mathbb{Z}[\sqrt d]$, where

- E4: $\beta = 2 - \sqrt3$, of norm $1$;
- E6: $\beta = \sqrt2 - 1$, of norm $-1$;
- E7: $\beta = 3 - 2\sqrt2$, of norm $1$.

Dividing a relation by $\beta^n$ gives an identity $3^a = \sum_t3^{b_t}\beta^{k_t}$ with $k_t = m_t - n \in \mathbb{Z}$. Conversely, every such identity gives a relation for every $n$ with $n + k_t \ge 1$ for all $t$. The hypotheses (H0), (H2) and (SEP) hold for these sequences (Example 9.33.38 and Lemma 9.33.5). Let $s$ denote the conjugation $\sqrt d \mapsto -\sqrt d$ of $\mathbb{Z}[\sqrt d]$, and $N(y) = ys(y)$ the norm.

**Proposition 9.44.17 ((W) and (WI$_4$) for E4, E6 and E7).** The sequences E4, E6 and E7 satisfy (W) and (WI$_4$). Hence by Theorem 9.44.16 the removal lemma holds for every $c \in K_\Delta[Y]$ of $Y$-degree at most $4$, at every admissible $\Delta$.

Status: a result of this project from the research notes of round 31, checked by the referee report on them. The report checks the traces and the patterns by hand and with exact arithmetic.

This statement is not in Lean.

*Proof.* Step 1: there is no identity $3^j = \beta^A$ with $j \ge 1$. The right side is a unit of $\mathbb{Z}[\sqrt d]$, while $N(3^j) = 9^j \ne \pm1$.

Step 2: there is no identity $3^j = \beta^A + \beta^B$ with $j \ge 1$. Put $x = \beta^A$ and $y = \beta^B$. Both are positive.

Norm $1$ (E4 and E7). Here $s(\beta) = 1/\beta$. Applying $s$ to $x + y = 3^j$ gives $1/x + 1/y = 3^j = x + y$, so $xy = 1$ and $B = -A$. Then $3^j = T_{|A|}$, where $T_k = \beta^k + \beta^{-k}$ is the trace of $\beta^k$. The traces satisfy $T_0 = 2$ and $T_{k+1} = T_1T_k - T_{k-1}$.

- E4: $T_1 = 4$, so $T_{k+1} \equiv T_k - T_{k-1}$ modulo $3$. The pairs $(T_k, T_{k+1})$ modulo $3$ alternate between $(2, 1)$ and $(1, 2)$, so no $T_k$ is divisible by $3$.
- E7: $T_1 = 6$, so every $T_k$ is even by induction, while $3^j$ is odd.

Norm $-1$ (E6). Here $s(\beta) = -1/\beta$, so $s(\beta^A) = (-1)^A\beta^{-A}$.

- If $A$ and $B$ have the same parity, then $s$ gives $(-1)^A(1/x + 1/y) = x + y$, so $(-1)^A = xy > 0$. So $A$ is even, $xy = 1$, and $3^j = \gamma^{A/2} + \gamma^{-A/2}$ with $\gamma = \beta^2 = 3 - 2\sqrt2$. This is a trace of E7, which is even.
- If $A$ is even and $B$ is odd, then $s$ gives $1/x - 1/y = 3^j$. Multiplying with $x + y = 3^j$ gives $y/x - x/y = 3^{2j}$. Put $D = B - A$, which is odd, and write $\beta^D = e + f\sqrt2$. Since $N(\beta^D) = -1$, $\beta^{-D} = -s(\beta^D) = -e + f\sqrt2$. So $y/x - x/y = \beta^D - \beta^{-D} = 2e$ is even, while $3^{2j}$ is odd. The case of $A$ odd and $B$ even is the same with $x$ and $y$ exchanged.

Steps 1 and 2 give (W): with $T \le 2 = p - 1$ terms, all on the level $0$, a relation with $a \ge 1$ would give $3^a = \beta^{k_1}$ or $3^a = \beta^{k_1} + \beta^{k_2}$.

Step 3: (WI$_4$). With at most two coordinates on each level, the patterns of levels of weight at most $4$ are $\{0\}$ with $W = 1$, $\{0, 0\}$ with $W = 2$, $\{1\}$ with $W = 3$, and $\{0, 1\}$ with $W = 4$.

- If $a = 0$, then $W \ge 1 = 3^a$, with equality only for the pattern $\{0\}$ and $\beta^k = 1$, so $k = 0$, which is the trivial relation.
- If $a = 1$, the patterns $\{0\}$ and $\{0, 0\}$ are excluded by (W). The pattern $\{1\}$ gives $3 = 3\beta^k$, so $k = 0$, which is the trivial relation. The pattern $\{0, 1\}$ has $W = 4 > 3$, so it does not violate the inequality.
- If $a \ge 2$, then $3^a \ge 9 > W$, so we must show that no relation exists. The patterns $\{0\}$ and $\{0, 0\}$ are excluded by (W). The pattern $\{1\}$ gives $3^{a-1} = \beta^k$ with $a - 1 \ge 1$, which Step 1 excludes. The pattern $\{0, 1\}$ gives $3^a = \beta^A + 3\beta^B$, so $\beta^A = 3(3^{a-1} - \beta^B)$. Here $3^{a-1} - \beta^B \in \mathbb{Z}[\sqrt d]$, since $\beta$ is a unit. So the norm of the unit $\beta^A$ would be divisible by $9$, which is impossible. $\square$

### Part E. The full weight inequality fails for E4, E6 and E7

Part D proves the removal lemma for E4, E6 and E7 in $Y$-degree at most $4$. It is natural to ask whether (WI) holds, which would give the full removal lemma by Theorem 9.44.16. It does not.

**Proposition 9.44.18 ((WI) fails for E4, E6 and E7).**

1. E7: $\beta + \beta^{-1} = 6$, so $9 = \beta^{-1} + \beta + 3$. This is the relation $9\delta_n = \delta_{n-1} + \delta_{n+1} + 3\delta_n$, with the levels $(0, 0, 1)$ and the weight $5 < 9$. So (WI$_5$) fails.
2. E6: $\beta^2 + \beta^{-2} = 6$, so $9\delta_n = \delta_{n-2} + \delta_{n+2} + 3\delta_n$, with the weight $5 < 9$. So (WI$_5$) fails.
3. E4: $\beta^{-2} = 7 + 4\sqrt3$, and $27 = \beta^{-2} + \beta + 3 + 3\beta + 9$. This is the relation $27\delta_n = \delta_{n-2} + \delta_{n+1} + 3\delta_n + 3\delta_{n+1} + 9\delta_n$, with the levels $(0, 0, 1, 1, 2)$, at most two on each level, and the weight $17 < 27$. So (WI$_{17}$) fails.

So the weight inequality used in the proof of Lemma 9.33.12 fails, and Theorem 9.44.16 gives nothing in $Y$-degree at least $5$ for E6 and E7, or in $Y$-degree at least $17$ for E4, and possibly in lower degrees for E4. Whether the conclusion of Lemma 9.33.12 fails for some $c$ is open.

Status: a result of this project from the research notes of round 31, checked by the referee report on them, after a repair, which we apply: the failure of (WI) stops the proof of Theorem 9.44.16, and it is not shown that the conclusion of Lemma 9.33.12 fails.

This statement is not in Lean.

*Proof.* For E7, $(3 - 2\sqrt2) + (3 + 2\sqrt2) = 6$. For E6, $\beta^2 = 3 - 2\sqrt2$, so the same identity holds with $\beta^{\pm2}$. For E4, $(7 + 4\sqrt3) + (2 - \sqrt3) + 3 + (6 - 3\sqrt3) + 9 = 27$, since the coefficients of $\sqrt3$ add up to $4 - 1 - 3 = 0$. The weights are $1 + 1 + 3 = 5$ and $1 + 1 + 3 + 3 + 9 = 17$. Multiplying by $\beta^n$ gives the relations. $\square$

For E4, (WI$_d$) with $5 \le d \le 16$ is neither proved nor disproved here. The next lemma shows that for norm $1$ the violations are rigid and can be listed for each $a$.

**Lemma 9.44.19 (relations for norm $1$).** Let $\beta \in \mathbb{Z}[\sqrt d]$ be a unit of norm $1$ with $0 < \beta < 1$, and let $p = 3$. Let
$$3^a = \sum_tw_t\beta^{k_t}, \qquad w_t = 3^{b_t}, \quad k_t \in \mathbb{Z},$$
with at most two indices $t$ on each level $b_t$. Then $\sum_tw_t \le 3^a$, with equality if and only if all $k_t = 0$. In that case the identity is trivial: $T = 1$, $b_1 = a$ and $k_1 = 0$. Hence:

1. For E4 and E7, (WI) is equivalent to the absence of nontrivial relations, and every nontrivial relation has $W < 3^a$ and $\min_tb_t < a$.
2. In every such identity, $w_t\beta^{k_t} \le 3^a$ and $w_t\beta^{-k_t} \le 3^a$, so $|k_t| \le \log(3^a/w_t)/\log(1/\beta)$. A nontrivial identity has all levels at most $a - 1$. So for each $a$ the identities form a finite set, which can be computed.

Status: a result of this project from the research notes of round 31, checked by the referee report on them.

This statement is not in Lean.

*Proof.* Since $N(\beta) = 1$, $s(\beta) = 1/\beta > 0$. Applying $s$ gives the conjugate identity $3^a = \sum_tw_t\beta^{-k_t}$. By the Cauchy-Schwarz inequality for the vectors $(\sqrt{w_t\beta^{k_t}})_t$ and $(\sqrt{w_t\beta^{-k_t}})_t$,
$$\Big(\sum_tw_t\Big)^2 \le \Big(\sum_tw_t\beta^{k_t}\Big)\Big(\sum_tw_t\beta^{-k_t}\Big) = 3^{2a},$$
with equality if and only if $\beta^{2k_t}$ does not depend on $t$, that is all $k_t$ are equal to some $k$. Then the two identities give $3^a = \beta^k\sum_tw_t = \beta^{-k}\sum_tw_t$, so $\beta^{2k} = 1$ and $k = 0$. If all $k_t = 0$, then $3^a = \sum_t3^{b_t}$ with at most two terms on each level. This is a base $3$ expansion, and base $3$ digits are unique, so $T = 1$ and $b_1 = a$.

(1) By the above, a relation with $W \ge 3^a$ has $W = 3^a$ and is trivial. So (WI) holds if and only if there is no nontrivial relation, and every nontrivial relation has $W < 3^a$. If $\min_tb_t \ge a$, then $W \ge 3^a$, so the relation is trivial.

(2) All terms of both identities are positive, so each term is at most $3^a$. This gives $\beta^{-|k_t|} \le 3^a/w_t$ and the bound on $|k_t|$. A term with $b_t \ge a$ has $w_t \ge 3^a$, so it forces $k_t = 0$, $w_t = 3^a$ and no other term, which is the trivial identity. So a nontrivial identity has its levels in $\{0, \dots, a - 1\}$, with at most two terms on each level and bounded exponents. $\square$

**Remark 9.44.20 (the Artin-Schreier half for E4, E6 and E7).** We collect what is known.

1. The inseparable half holds: no $L_\Delta$ has a proper immediate purely inseparable extension (Corollary 9.41.5, part 1).
2. The removal lemma holds for polynomials of $Y$-degree at most $4$ (Proposition 9.44.17).
3. By Proposition 9.41.14, the condition $\varphi(H_\Delta) \cap L_\Delta = \varphi(L_\Delta)$ at every admissible $\Delta$ implies the algebraic maximality of $L$, and the algebraic maximality of $L$ implies this condition at every admissible $\Delta$ (Corollary 9.70.5). Whether the condition holds is open. Under the condition (GEN) on the coefficients it holds (Theorem 9.57.2 and Corollary 9.57.5).
4. (WI) fails (Proposition 9.44.18), so the proof of Lemma 9.33.12 through Lemma 9.33.3 does not extend to all degrees. Whether a refined count of the coefficient $S_{g'}(c)$ still gives the removal lemma is open. Under (GEN) it does (Theorem 9.57.2). The candidates that a refined count must handle occur already at $j = 0$, for example for E7 with $P = (9, h_0)$ and the relation $9\delta_n = \delta_{n-1} + \delta_{n+1} + 3\delta_n$ of weight $5$ (Remark 9.57.13). Corollary 9.57.12 settles $i \in \{1, 2, 4, 5, 8\}$ for every choice of coefficients.
5. The relation of Example 9.33.4 for E6 has $a = 1$ and the weight $17 \ge 3$. It violates the claim $\min_tb_t \ge a$ of Lemma 9.33.3, but not the weight inequality. By Lemma 9.44.15 that claim is not needed.

Status: a result of this project from the research notes of round 31, checked by the referee report on them, after a repair, which we apply: item 3 states the implications of Proposition 9.41.14 in the direction proved there.

This statement is not in Lean.

### What stays open

1. The independent defect: over a one-class base, does every proper immediate algebraic extension of $L$ become ramified, or trivial, over $L(Z)$? By Proposition 9.53.22 this is the algebraic maximality of $L(Z)$. An independent Artin-Schreier defect extension of $L$ in the sense of Definition 9.25.3 would give a negative answer, and the converse is not known. This is the corrected form of Question 9.34.13. Section 9.129 answers it with yes for E2 and E8, and for every base of (S1) that satisfies (SEP) and the condition (H2-bc) of that section (Theorem 9.129.3).
2. Whether $L$ is relatively separably algebraically closed in $H$, for example for E2. The roots of Corollary 9.44.3 for E2 and E8 lie outside $H$ (Example 9.44.4), so they do not decide it.
3. Whether $L(Z)$ is algebraically maximal, for example for E2. A positive answer together with item 1 would describe all immediate algebraic extensions of $L$.
4. Whether generalized Hahn data with $\tau(F^\sharp) = 2$ and a center $\mu\theta$ as in Corollary 9.44.9 exist. Under the hypothesis (Gen) of Section 9.53 they exist (Theorem 9.53.18). Whether they exist when the $c_n$ lie in the algebraic closure of $\mathbb{F}_p$, for example for the literal E2 and E8, is open. The coefficient method of Section 9.64 says nothing in this case (Proposition 9.64.9). Question 9.64.18 asks whether some datum over the base of the literal E8, or of another one-class series with all coefficients $1$, lies in (O2). Over $\overline{\mathbb{F}}_p$, with any coefficients, Theorem 9.67.10 gives uncountably many data with a center $\mu\theta \in F^h$, parts 1 to 3 of Theorem 9.53.18 and M whenever $\tau = 2$. What remains is $\tau = 2$ for one of them. Since $Y \notin \operatorname{cl}(\emptyset)$ (Remark 9.67.13), this is a question of exchange for the closure operator $\operatorname{cl}$.
5. The cell of $F^\flat$ for Example 9.34.7, which by Corollary 9.44.13 asks whether $\operatorname{dist}(Z, U) > 1$, and more generally the cell of $F^\flat$ in case 2 of Proposition 9.44.12. Theorem 9.51.9 answers the threshold question: $\operatorname{dist}(Z, U) = \frac12$, so Example 9.34.7 lies in case 2. Section 9.61 settles the cell for all the members that Proposition 9.44.12 lists: $F^\flat$ lies in cell 3 (Corollary 9.61.4). It stays open in case 2 for data with $Y$ not in the closure of $K_0(b)$ (Remark 9.61.5).
6. The full Artin-Schreier half for E4, E6 and E7: the condition of Proposition 9.41.14, and the removal lemma in $Y$-degree at least $5$.
7. Whether some member of regime (A) lies in (O2). Remark 9.64.16 lists the necessary conditions on such a member, and Questions 9.64.17 and 9.64.18 state the remaining problem.
8. Property M for the fields of the members of Theorem 9.44.6. These fields have $\tau \le 1$, so the question does not affect (O2). Example 9.46.8 answers this: the sharp fields of these members satisfy (C) and M, so they are not in (O). Corollary 9.51.12 gives M for the flat fields too.
9. FIN at both bases for the fields of (O2), statement (b) of Corollary 9.19.6, and Target T5.

### Exercises

1. Let $L$ be a henselian field and $\eta$ purely inseparable of degree $p$ over $L$. Show that $\eta$ has a single conjugate over $L$, and that every $L$-automorphism of $L^{ac}$ fixes it. *Hint:* $X^p - \eta^p = (X - \eta)^p$.
2. In Example 9.44.4, check that $w/2 = -1 + \sqrt2/2$ is not in $\mathbb{Z} + \mathbb{Z}\sqrt2$, and that $193 - 136\sqrt2$ lies between $0.66$ and $0.67$. *Hint:* $136\sqrt2 = \sqrt{36992}$, and $192.3^2 < 36992 < 192.4^2$.
3. Show that a root $y \in \mathbb{M}$ of $X^p - X - a$ with $\nu(a) \ge 0$ has $\nu(y) \ge 0$, and that the roots with $\nu(a) > 0$ have values $\nu(a)$ and $0$. Explain why Theorem 9.44.2 needs $w < 0$. *Hint:* compare $\nu(y^p)$ and $\nu(y)$.
4. In (S1), show that (44.2) for $t = u^{-\gamma}$ fails for $\gamma = g/p$. *Hint:* the right side of the bound in Corollary 9.44.3 is larger than $g/p$.
5. In the proof of Proposition 9.44.12, let $f$ have the roots $z_1, \dots, z_m$, and let $(c_n)$ have the limit $z_1$ and the distances $\gamma_n$ increasing to $d$. Show that $\nu(c_n - z_i) = \min(\gamma_n, \nu(z_1 - z_i))$ for large $n$. *Hint:* $c_n - z_i = (c_n - z_1) + (z_1 - z_i)$.
6. For E4, compute $T_0, \dots, T_5$ and check the pattern modulo $3$ in Step 2 of the proof of Proposition 9.44.17. *Hint:* $T_2 = 14$, $T_3 = 52$.
7. For E7, use Lemma 9.44.19 to show that every identity $9 = \sum_tw_t\beta^{k_t}$ has $|k_t| \le 2$ and levels at most $1$. Find the nontrivial ones. *Hint:* $\log 9/\log(3 + 2\sqrt2)$ is about $1.25$, and $\log 3/\log(3 + 2\sqrt2)$ is about $0.62$.
8. Check the relation of Example 9.33.4 with $\lambda = \sqrt2 - 1$, and compute its weight. *Hint:* both sides equal $3\sqrt2 - 3$, and the weight is $1 + 1 + 3 + 3 + 9$.

### What this section does not prove

1. It does not prove that (O2) is empty, and it does not find a field of (O2). Target T5 stays open.
2. It does not decide whether every immediate algebraic extension of $L$ over a one-class base is dependent on $L(Z)$, or whether $L$ is relatively separably algebraically closed in $H$.
3. It does not find members of regime (A) with $\tau = 2$ whose centers lie in $F^h$ (Section 9.53 finds them under the hypothesis (Gen)), and it does not decide side 2 of (G2) for the known members with $\tau = 2$.
4. It does not decide the cell of $F^\flat$ for any member of regime (A) in case 2 of Proposition 9.44.12, in particular for Example 9.34.7. Theorem 9.51.9 places Example 9.34.7 in case 2, but it does not decide the cell either. Section 9.61 decides it for the listed members: cell 3 (Corollary 9.61.4).
5. It does not prove the Artin-Schreier half for E4, E6 and E7, and it does not show that the removal lemma fails for them in any degree.
6. It does not prove FIN on (O2).

### The next step

Over the one-class bases, the separable defect now exists, so side 1 of (G2) can fail, and it does fail for the members of Theorem 9.44.6. These members have $\tau \le 1$. Three steps are in order. First, decide whether data with $\tau = 2$ and a center $\mu\theta$ exist (Corollary 9.44.9). Section 9.53 builds them under the hypothesis (Gen), and the question stays open when the $c_n$ lie in the algebraic closure of $\mathbb{F}_p$. Such data are not counterexamples to statement (b) of Corollary 9.19.6, so a negative answer would remove them from the search. Second, decide whether $L$ has an independent Artin-Schreier defect extension over E2. Third, for E4, E6 and E7, count the extra candidates of Lemma 9.33.12 that the relations of Proposition 9.44.18 create, and decide whether $S_{g'}(c)$ can vanish. These candidates occur already at $j = 0$ (Remark 9.57.13), and Section 9.57 settles the case of generic coefficients and the indices $i \in \{1, 2, 4, 5, 8\}$.

### Status

- Lemmas 9.44.1, 9.44.15 and 9.44.19, Theorems 9.44.2, 9.44.6, 9.44.8 and 9.44.16, Corollaries 9.44.3, 9.44.5, 9.44.9 and 9.44.13, Examples 9.44.4 and 9.44.7, Propositions 9.44.11, 9.44.12, 9.44.17 and 9.44.18, Definition 9.44.14 and Remarks 9.44.10 and 9.44.20 are results of this project from the research notes of round 31. The referee report on those notes checked them and found no wrong result.
- The section applies every repair of the report: the symmetric form of Lemma 9.44.1 and its use in Theorem 9.44.6; the hypothesis $w \notin p\Gamma$ for the ramification in Theorem 9.44.2 and for the attained distance of $\theta_1$; the replacement of the argument for $\Lambda^* < \infty$ in Theorem 9.44.8; the citation of Theorem 9.37.7 and the type of $Y$ in Proposition 9.44.11; the direction of Proposition 9.41.14 in Remark 9.44.20; the wording after Proposition 9.44.18; and the transcendence of $x$ in Example 9.44.7.
- The notes include a script that recomputes the values of the examples E2 and E8, the traces and the relations for E4, E6 and E7. The report reran these checks with an independent script and exact arithmetic. No proof rests on them.
- The heuristic remarks of the notes are left out: a reduction for item 2 of What stays open, M for the fields of Theorem 9.44.6, the value $\operatorname{dist}(Z, U) = \frac12$ for Example 9.34.7, the threshold of Corollary 9.44.13 for the members of Theorem 9.44.6, and a refined count for E4, E6 and E7. The open questions of the notes appear in What stays open.
- None of the statements of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has one idea for the base and one for the data. For the base, a purely inseparable defect $L(\eta)/L$ with a distance that is not attained produces an Artin-Schreier defect: the root of $X^p - X - t\eta$ is too far down to change the distances of $t\eta$, but it makes the sum separable. This is the dependent defect of Kuhlmann's classification [Kuh10b], made explicit. For the data, Krasner's lemma pulls a separable center that is close to $z$ into $F^h$, which purely inseparable centers can never do. The bounded removal lemma is a reading of the proof of Section 9.33 with the degree kept track of, and the identities for E4, E6 and E7 are the traces of the units.

- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: the uniqueness of the extension of a henselian valuation to the algebraic closure, in Corollary 9.44.5, and the immediacy of henselizations and completions, in Theorem 9.44.6.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: the algebraic closedness of $\mathbb{M}$, and the characterization of pseudo Cauchy sequences of algebraic type, in Proposition 9.44.12.
- [Kuh10b] F.-V. Kuhlmann, A classification of Artin-Schreier defect extensions and characterizations of defectless fields, Illinois J. Math. 54 (2010), 397-448, arXiv 1003.5639. Used as background only: the notion of a dependent defect, through Definition 9.25.3.
