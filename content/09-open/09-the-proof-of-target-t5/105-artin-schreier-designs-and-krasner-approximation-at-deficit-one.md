---
title: "Artin-Schreier designs and Krasner approximation at deficit one"
nodes: []
sources: [Kuh-book, EP, BGR, Kuh10]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Artin-Schreier designs and Krasner approximation at deficit one

Corollary 9.101.27 reduces CP3' to two statements: (N1), that is, Q3 is empty, and M on R_bi. This section studies both statements through the Galois group of $L = L_{t_2}$ acting on $t_1$. Each $\sigma$ moves $t_1$ by a value $d(\sigma)$. The set of these values is the spectrum of $t_1$. The fixed fields of the groups $\{\sigma : d(\sigma) \ge D\}$ form a tower of finite separable extensions of $L$. The element $t_1$ is Krasner approximable over $L$ if and only if this tower comes close to $t_1$ at unbounded levels.

At deficit one, a projection argument shows that the tower always comes within a fixed constant of each level. So a weak $t_1$ needs a spectrum with bounded gaps. We then test three kinds of fields against this fact: fields where the displacements satisfy an additive relation, the field $F_\pi$ of Section 9.80 at $p = 2$, and towers of Artin-Schreier extensions. In each case the field is not a counterexample to CP3' at deficit one. Part G then removes the test fields. A budget argument shows that the deficit one part of (O1-W, disc) is empty for all data of T5-R. So the open part of CP3' is M on R_bi, and every field of R_bi has deficit two.

The main results are these.

- The gap theorem (Theorem 9.105.8). At $\delta = 1$, the fixed field $M_D$ contains elements within $pC/(p-1)$ of $t_1$, for a constant $C$ that depends only on $\hat F$. So a weak $t_1$ has eventually bounded spectral gaps, and $[M_D : L]$ grows at least exponentially in $D$ (Theorem 9.105.11). Each sufficient condition for Krasner approximability at $\delta = 1$ is thus equivalent to the emptiness of the class (Corollary 9.105.12).
- Additive relations (Theorem 9.105.16 and Corollary 9.105.17). If the displacements of $t_1$ satisfy one additive relation, then $t_1$ is Krasner approximable at $\delta = 1$. So such a field of (O1-W, disc) has $\delta = 2$. The field $F_\pi$ satisfies such a relation for every $p$ (Proposition 9.105.18).
- The field $F_\pi$ at $p = 2$ (Theorems 9.105.25 and 9.105.26). Let $q_n = 2$. If $(\theta_n)$ is nondecreasing, or if (H$_\theta$) holds and $V_n \ne R_{n-1}$ for all large $n$, then $t_1$ is Krasner approximable over $L$. So M($F_\pi$) holds, and $F_\pi$ is not in R_bi in either labelling (Corollary 9.105.27). This extends Proposition 9.104.12 to these choices at $p = 2$. It also answers, for these choices, the sentence "For $p = 2$ we do not know" after that proposition.
- Artin-Schreier designs (Parts E and F). Let $t_1 = \sum c_n\theta_n$ for roots $\theta_n$ of independent Artin-Schreier equations over $L$. If $\delta(F) = 1$, then $t_1$ is Krasner approximable over $L$ (Theorem 9.105.43). So no such design lies in Q3 or in the deficit one part of R_bi (Corollary 9.105.44). The proof uses a budget: the distance of $t_2^{1/p}$ to $B(x^{1/p})$. Each dependent Artin-Schreier step spends a fixed part of it (Theorem 9.105.41).
- For every field of the data of T5-R at deficit one, the depth of Artin-Schreier roots over a dense tower of finite separable extensions tends to $0$ (Theorem 9.105.45).
- The deficit one part is empty (Part G, Theorem 9.105.50 and Corollary 9.105.51). This is the main result of the section. Let $t_1 \in C_L$, and let $(x, t_2)$ be a $p$-basis of $\hat F$. Then $t_1$ is Krasner approximable over $L$. The proof needs no design. Elements of the closed perfect hull of an admissible field $B$ approximate an element of $\hat F$ better than $B$ does by at most $p$ times the budget that $B$ has not yet spent (Corollary 9.105.48). Weakness makes each level of the Galois tower of $t_1$ spend a part of the budget, and the budget is finite. So $X_1 = \emptyset$, Q3 $=$ Q3$^\infty = \emptyset$, which answers Question 9.101.23, and (N1) holds. Every field of (O1-W, disc) has $\delta = 2$.
- What remains of CP3' (Corollary 9.105.53). CP3' holds if and only if M holds on R_bi. R_bi has no known member, and $F_\pi$ with $p = 2$ is not in it under the hypotheses of Corollary 9.105.27. A negative answer to Question 9.101.10 would give CP3'.

None of the proofs uses [KT18, Lemma 2.4], (LOC) or (LOC*), or any statement that Section 9.104 refutes or leaves open at $\delta = 2$.

### Setting

We keep the setting of Section 9.101. So $k$ is algebraically closed of characteristic $p$, $K_0 = k(x)$ with $x = (x_1, \dots, x_m)$ and $m \ge 2$, $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i)$, and $\mathbb{M}$ is the big field. For data $(x, t_1, t_2)$ of T5-R we put $F = K_0(t_1, t_2)$, $U = k(x, t_2)$, $L = L_{t_2}$ the closure of $U$ in $\mathbb{M}$, and $L' = L_{t_1}$ the closure of $k(x, t_1)$. The field $S_L$ is the separable algebraic closure of $L$ in $\hat F$, and $A(U)$ is the algebraic part of Section 9.16. We use $\operatorname{cl}(\cdot)$ of Definition 9.8.1, the closed perfect hull $P(\cdot)$ of Definition 9.80.1, the conjugate distance $\kappa_B$ and the condition CKA of Definition 9.98.3, and the deficit $\delta(F)$ of Section 9.101. For a subfield $E$ of $\mathbb{M}$ and $z \in \mathbb{M}$ we put $\operatorname{dist}(z, E) = \sup\{\nu(z - b) : b \in E\}$. "Weak" means "not Krasner approximable".

We use these facts from Section 9.101. (F1): on (O), condition (C) fails, so $t_1$ is transcendental over $L$. (F4): each field of Q3 has $\delta = 1$. By Lemma 9.101.3, $(x, t_2)$ is a $p$-basis of $L$, and $[L : L^p] = p^{m+1}$. By Lemma 9.101.4 and Corollary 9.101.5, when $\partial_1$ is not continuous, $\delta(F) = 1$ if and only if $(x, t_2)$ stays $p$-independent in $\hat F$, and otherwise $\delta(F) = 2$.

We use [BGR, Section 2.3.3] for the equivalence of norms on a finite-dimensional vector space over a complete field, and [EP] for the facts that a complete field of rank one is henselian and that a finite extension of a henselian field satisfies the fundamental equality.

**Definition 9.105.1 (the deficit one part).**

1. $X_1$ is the class of the fields of (O1-W, disc) with $\delta(F) = 1$.
2. $X_1^K$ is the class of the fields of $X_1$ whose data are bi-closed and in which $t_2$ is Krasner approximable over $L_{t_1}$.
3. $Y = $ Q3 $\cup$ (R_bi $\cap X_1$).

Status: a definition of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

By (F4), Q3 $\subseteq X_1$. By Example 9.101.31, each field of (O1-W, disc) lies in Q3, in R_bi, or in the swapped (O1-K) row. So $X_1 = Y \cup X_1^K$. Recall Definition 9.101.1, part 2: "R_bi is the class of the fields $F$ of (O1-W, disc) whose data are bi-closed and for which $F$ also lies in (O1-W) for the swapped data $(x, t_2, t_1)$." On $X_1^K$, M holds by Corollary 9.100.17, part 1, for the swapped data. So the emptiness of $X_1$ asks more than CP3' needs at $\delta = 1$: it also asks that $X_1^K$ is empty.

### Part A. The Galois tower

Let $B \subseteq \mathbb{M}$ be a complete subfield, let $C_B$ be the closure of $B^{ac}$ in $\mathbb{M}$, and let $G_B = \operatorname{Aut}(B^{ac}/B)$. The field $B$ is complete of rank one, so it is henselian [EP], and $\nu$ has one extension to $B^{ac}$. So each $\sigma \in G_B$ is an isometry of $B^{ac}$, and it extends to one isometric automorphism $\hat\sigma$ of $C_B$ that fixes $B$. We identify $G_B$ with $\operatorname{Gal}(B^{sep}/B)$. Let $t \in C_B$. Put $d(\sigma) = \nu(\hat\sigma t - t)$, and for real $D$ put $H_D = \{\sigma \in G_B : d(\sigma) \ge D\}$. Let $M_D$ be the fixed field of $H_D$ in $B^{sep}$. The spectrum of $t$ over $B$ is $\operatorname{Sp}_B(t) = \{d(\sigma) : \sigma \in G_B\}$, and $\operatorname{Sp}^* = \operatorname{Sp} \setminus \{\infty\}$. We call this the Galois setting.

**Lemma 9.105.2 (the Galois criterion).** In the Galois setting:

1. $H_D$ is an open subgroup of $G_B$. So $[M_D : B] < \infty$. If $D \le D'$, then $M_D \subseteq M_{D'}$.
2. Let $a \in B^{sep}$ with $a \ne t$, and put $D = \nu(t - a)$. Then $M_D \subseteq B(a)$.
3. In part 2, $\kappa_B(a) < D$ if and only if $a \in M_D$. In this case $M_D = B(a)$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* (1) Let $\sigma, \tau \in H_D$. Since $\hat\sigma$ is an isometry, $\nu(\hat\sigma\hat\tau t - \hat\sigma t) = d(\tau) \ge D$, so $d(\sigma\tau) \ge D$. Also $d(\sigma^{-1}) = d(\sigma)$. So $H_D$ is a subgroup. The field $B^{sep}$ is dense in $C_B$, so there is $b \in B^{sep}$ with $\nu(t - b) \ge D$. If $\sigma$ fixes $b$, then $\hat\sigma t - t = \hat\sigma(t - b) + (b - t)$ has value at least $D$. So $H_D$ contains the open subgroup $\operatorname{Gal}(B^{sep}/B(b))$. An open subgroup has finite index. If $D \le D'$, then $H_{D'} \subseteq H_D$.

(2) Let $\sigma$ fix $a$. Then $\hat\sigma t - t = \hat\sigma(t - a) + (a - t)$, and both terms have value $D$. So $\sigma \in H_D$.

(3) Let $\kappa_B(a) < D$, and let $\sigma a \ne a$. Write $\hat\sigma t - t = \hat\sigma(t - a) + (\sigma a - a) + (a - t)$. The outer terms have value $D$, and the middle term has value at most $\kappa_B(a) < D$. So $d(\sigma) < D$. With part 2, $H_D = \operatorname{Gal}(B^{sep}/B(a))$, so $M_D = B(a)$. Conversely, let $a \in M_D$, and let $\sigma a \ne a$. Then $\sigma \notin H_D$, so $d(\sigma) < D$. Write $\sigma a - a = \hat\sigma(a - t) + (\hat\sigma t - t) + (t - a)$. The outer terms have value $D$. So $\nu(\sigma a - a) = d(\sigma) < D$, and $\kappa_B(a) < D$. $\square$

**Corollary 9.105.3 (the criterion in terms of the tower).** In the Galois setting, let $t$ be transcendental over $B$.

1. $t$ is Krasner approximable over $B$ if and only if for each real $c$ there are $D > c$ and $a \in M_D$ with $\nu(t - a) \ge D$.
2. For each field $M$ with $B \subseteq M \subseteq B^{sep}$, $\operatorname{dist}(t, M) \le \inf\{d(\sigma) : \sigma \in \operatorname{Gal}(B^{sep}/M)\}$.
3. Let $R_1 < R_2 < \cdots$ be real numbers with $R_N \to \infty$, such that $d(\sigma) \in \{R_1, R_2, \dots\} \cup \{\infty\}$ whenever $d(\sigma) > R_1$. For $D \in (R_N, R_{N+1}]$ the field $M_D$ does not depend on $D$. Call it $M_N$. Then $t$ is Krasner approximable over $B$ if and only if there are infinitely many $N$ with some $a \in M_N$ such that $\nu(t - a) > R_N$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* (1) Let $a$ be separable over $B$ with $D = \nu(t - a) > \max(c, \kappa_B(a))$. Then $a \in M_D$ by Lemma 9.105.2, part 3. Conversely, let $a \in M_D$ with $D' = \nu(t - a) \ge D > c$. Then $a \in M_{D'}$ by Lemma 9.105.2, part 1, and part 3 gives $\kappa_B(a) < D'$. Also $a \ne t$, since $t$ is transcendental.

(2) Let $a \in M$, and let $\sigma$ fix $M$. Then $\hat\sigma t - t = \hat\sigma(t - a) + (a - t)$, so $d(\sigma) \ge \nu(t - a)$.

(3) For $D \in (R_N, R_{N+1}]$ and $\sigma$ with $d(\sigma) > R_1$, $d(\sigma) \ge D$ holds if and only if $d(\sigma) > R_N$. So $H_D$ does not depend on $D$. If $a \in M_N$ and $\nu(t - a) > R_N$, put $D = \min(\nu(t - a), R_{N+1})$. Then $a \in M_D$ and $\nu(t - a) \ge D > R_N$, so part 1 applies at levels that tend to infinity. Conversely, part 1 gives, for unbounded $D$, some $a \in M_D$ with $\nu(t - a) \ge D$. Take $N$ with $D \in (R_N, R_{N+1}]$. $\square$

So $t$ is weak over $B$ if and only if, for all large $D$, every $a \in M_D$ has $\nu(t - a) < D$, although every $\sigma$ that fixes $M_D$ moves $t$ by at least $D$. We call this a positive Galois gap at the level $D$.

**Lemma 9.105.4 (the structure of the spectrum).** In the Galois setting:

1. If $\sigma \in G_B$, $\tau \in H_D$ and $d(\sigma) < D$, then $d(\sigma\tau) = d(\sigma)$.
2. For each real $D$, $\operatorname{Sp} \cap (-\infty, D)$ has at most $[M_D : B]$ elements.
3. If $\operatorname{Sp} \cap (-\infty, D)$ has $k$ elements, then $[M_D : B] \ge 2^k$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* (1) $\widehat{\sigma\tau} = \hat\sigma\hat\tau$, since both are continuous and agree on $B^{ac}$. So $\widehat{\sigma\tau}t - t = \hat\sigma(\hat\tau t - t) + (\hat\sigma t - t)$. The first term has value $d(\tau) \ge D$, and the second has value $d(\sigma) < D$.

(2) By part 1, $d$ is constant on each left coset $\sigma H_D$ with $d(\sigma) < D$. There are $[G_B : H_D] = [M_D : B]$ cosets.

(3) Let $u_1 < \cdots < u_k$ be the elements, and choose $\sigma_i$ with $d(\sigma_i) = u_i$. Then $H_{u_1} \supsetneq H_{u_2} \supsetneq \cdots \supsetneq H_{u_k} \supsetneq H_D$, since $\sigma_i \in H_{u_i} \setminus H_{u_{i+1}}$ and $\sigma_k \notin H_D$. Each strict step has index at least $2$. $\square$

**Lemma 9.105.5 (fixed fields lie in every closed field that contains $t$).** In the Galois setting, let $N$ be a closed subfield of $\mathbb{M}$ with $B \subseteq N \subseteq C_B$ and $t \in N$. Let $H_\infty = \{\sigma \in G_B : \hat\sigma t = t\}$. Then each element of $B^{sep}$ that $H_\infty$ fixes lies in $N$. In particular $M_D \subseteq N$ for each real $D$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* Put $K = P(N)$. It is closed and perfect (Lemma 9.80.2, part 1), and $K \subseteq C_B$, so $C_K = C_B$. Let $\tau \in G_K$. It maps the elements of $K^{ac}$ that are algebraic over $B$ onto themselves, and it fixes $B$. So $\sigma = \tau|_{B^{ac}} \in G_B$. The maps $\hat\tau$ and $\hat\sigma$ are continuous on $C_B$ and agree on the dense subfield $B^{ac}$, so they are equal. Since $\tau$ fixes $t \in K$, $\sigma \in H_\infty$. Let $a \in B^{sep}$ be fixed by $H_\infty$. Then $\tau a = a$ for each $\tau \in G_K$. So $a$ is purely inseparable over the perfect field $K$, and $a \in K$. Also $a$ is separable algebraic over $N$. Lemma 9.80.3 gives $a \in N$. Finally $H_\infty \subseteq H_D$. $\square$

**Proposition 9.105.6 (the tower lies in $S_L$).** Assume the data of T5-R with $F \subseteq \operatorname{cl}(t_2)$. Use the Galois setting with $B = L$ and $t = t_1$.

1. $C_L = \operatorname{cl}(t_2)$, so $t_1 \in C_L$.
2. $M_D \subseteq S_L$ for each $D$. So each $M_D$ is a finite immediate extension of $L$ in $\hat F$.
3. Let $t_1$ be transcendental over $L$, and let $S_L$ be dense in $\hat F$. Then $S_L = \bigcup_DM_D$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* (1) $\operatorname{cl}(t_2)$ is complete and algebraically closed (Lemma 9.8.2, part 1) and contains $L$, so it contains $C_L$. Conversely $K_0(t_2)^{ac} \subseteq L^{ac}$.

(2) Lemma 9.105.5 with $N = \hat F$ gives $M_D \subseteq \hat F$. Since $M_D$ is separable algebraic over $L$, $M_D \subseteq S_L$. The field $\hat F$ has the value group $\Gamma$ and the residue field $k$, and so has $L$. So $M_D/L$ is immediate, and it is finite by Lemma 9.105.2, part 1.

(3) Let $a \in S_L$. The field $\hat F$ is the closure of $L(t_1)$. If $\hat\sigma t_1 = t_1$, then $\hat\sigma$ fixes $L(t_1)$ and, by continuity, $\hat F$. So $\sigma a = a$. Hence $\bigcap_{D \in \mathbb{N}}H_D \subseteq G' = \operatorname{Gal}(L^{sep}/L(a))$. The sets $H_D \setminus G'$ are closed in the compact group $G_L$, they decrease, and their intersection is empty. So one of them is empty, and $a \in M_D$. $\square$

**Proposition 9.105.7 (the purely inseparable obstruction).** Assume the data of T5-R. Let $M_0 \subseteq \mathbb{M}$ be a complete subfield with $L \subseteq M_0$, $t_1 \in P(M_0)$ and $t_1 \notin M_0$. Then $S_L \subseteq M_0$, $S_L$ is not dense in $\hat F$, and $t_1$ is not Krasner approximable over $L$. The same holds for any $u, v \in F$ with $F = K_0(u, v)$ and $(x, v, u)$ data of T5-R, with $L_u$ and $v$ in place of $L$ and $t_1$. So if $v$ is Krasner approximable over $L_u$, there is no complete $M_0 \supseteq L_u$ with $v \in P(M_0) \setminus M_0$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* $P(M_0)$ is closed (Lemma 9.80.2, part 1) and contains $x$, $t_2$ and $t_1$. So $\hat F \subseteq P(M_0)$. Let $a \in S_L$. Then $a$ is separable algebraic over $M_0$ and lies in $P(M_0)$, so $a \in M_0$ by Lemma 9.80.3. If $S_L$ were dense in $\hat F$, then $t_1$ would lie in the closed field $M_0$. Krasner approximants of $t_1$ over $L$ lie in $\hat F$ (Lemma 9.11.1 with $N = \hat F$) and are separable over $L$, so they lie in $S_L \subseteq M_0$. If they existed with $\nu(t_1 - a) \to \infty$, then $t_1 \in M_0$. The second claim is the same proof for the data $(x, v, u)$. $\square$

For $M_0 = L$ this is Proposition 9.80.6, parts 1 and 2. So a purely inseparable mechanism can give the weak direction only in an order where $v$ is weak. In the order $(t_1, t_2)$ of a field of R_bi, a weak $t_1$ with $S_L$ dense needs a positive Galois gap at each large level.

### Part B. The gap theorem at deficit one

**Theorem 9.105.8 (the gap theorem).** In the Galois setting, let $N$ be a closed subfield with $B \subseteq N \subseteq C_B$ and $t \in N$. Let $y = (y_1, \dots, y_r)$ be a finite family in $B$ with:

- (G1) $B = B^p(y)$;
- (G2) $N = N^p(y)$, and $y$ is $p$-independent in $N$.

Let $\pi : N^{1/p} \to N$ be the coefficient of the monomial $1$ in the basis $\{y^{e/p} : e \in \{0, \dots, p-1\}^r\}$ of $N^{1/p}$ over $N$. Let $C \ge 0$ satisfy $\nu(\pi(z)) \ge \nu(z) - C$ for all $z \in N^{1/p}$. Then for each real $D$ and each $c < D - pC/(p-1)$ there is $a \in M_D$ with $\nu(t - a) > c$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond the equivalence of norms [BGR, Section 2.3.3].

This statement is not in Lean.

*Proof.* Step 1 (the constant). By (G2), the $y^{e/p}$ form a basis of $N^{1/p}$ over $N$. So $\pi$ is $N$-linear and $\pi(1) = 1$. All norms on the finite-dimensional $N$-space $N^{1/p}$ are equivalent [BGR, Section 2.3.3]. Compare the norm $e^{-\nu(z)}$ with the maximum norm of the coordinates. This gives $C$, and $C \ge 0$ since $\pi(1) = 1$.

Step 2 ($y$ is a $p$-basis of $M_D$). $M_D$ is finite separable over $B$, so $M_D = M_D^p(B) = M_D^p(y)$ by (G1). By Lemma 9.105.5, $M_D \subseteq N$, so the $y^e$ are linearly independent over $M_D^p \subseteq N^p$. Hence the expansion of $z \in M_D^{1/p}$ over $M_D$ is also its expansion over $N$, and $\pi(M_D^{1/p}) \subseteq M_D$.

Step 3 (the iterated projection). For $j \ge 0$ and $z \in N^{1/p^{j+1}}$ put $\pi^{(j)}(z) = \pi(z^{p^j})^{1/p^j}$. This is an additive map onto $N^{1/p^j}$. It is the identity on $N^{1/p^j}$, it maps $M_D^{1/p^{j+1}}$ into $M_D^{1/p^j}$, and $\nu(\pi^{(j)}(z)) \ge \nu(z) - C/p^j$. Put $\Pi_k = \pi^{(0)} \circ \cdots \circ \pi^{(k-1)}$. It is additive, it is the identity on $N$, it maps $M_D^{1/p^k}$ into $M_D$, and

$$\nu(\Pi_k(z)) \ge \nu(z) - C\sum_{j \ge 0}p^{-j} = \nu(z) - \frac{pC}{p-1}.$$

Step 4 (the Ax step). Put $K = P(M_D)$. As in Lemma 9.105.5, each $\tau \in G_K$ restricts to some $\sigma \in G_B$ that fixes $M_D$, so $\sigma \in H_D$ and $\nu(\hat\tau t - t) = d(\sigma) \ge D$. Put $c' = c + pC/(p-1) < D$. Choose $\alpha \in K^{ac}$ with $\nu(t - \alpha) > D$. For each $\tau \in G_K$, $\tau\alpha - \alpha = \hat\tau(\alpha - t) + (\hat\tau t - t) + (t - \alpha)$ has value at least $D$. So each $K$-conjugate of $\alpha$ lies within $D$ of $\alpha$. The field $K$ is perfect. Lemma 9.103.3 with $\varepsilon = D - c'$ gives $b \in K$ with $\nu(\alpha - b) > c'$, so $\nu(t - b) > c'$. The field $M_D^{1/p^\infty}$ is dense in $K$, so there are $k$ and $b' \in M_D^{1/p^k}$ with $\nu(t - b') > c'$. Put $a = \Pi_k(b') \in M_D$. Since $t \in N$, $t - a = \Pi_k(t - b')$, and $\nu(t - a) > c' - pC/(p-1) = c$. $\square$

Put $C_0 = pC/(p-1)$ and $C' = C_0 + 1$.

**Corollary 9.105.9 (the gap criterion).** In Theorem 9.105.8, let $t$ be transcendental over $B$.

1. For each $D$, $\sup_{a \in M_D}\nu(t - a) \ge D - C_0$. So each positive Galois gap is at most $C_0$.
2. Let $D$ be real with $\operatorname{Sp} \cap [D - C', D) = \emptyset$. Then there is $a \in M_D$ with $\nu(t - a) > D - C'$ and $\kappa_B(a) < \nu(t - a)$.
3. Let $s < s'$ be consecutive elements of $\operatorname{Sp}^*$ with $s' - s > C_0$. Then for each $c$ with $s \le c < s' - C_0$ there is $a \in M_{s'}$ with $\nu(t - a) > c$ and $\kappa_B(a) < \nu(t - a)$.
4. If the hypothesis of part 2 holds for unbounded $D$, or the hypothesis of part 3 holds for unbounded $s$, then $t$ is Krasner approximable over $B$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond Theorem 9.105.8.

This statement is not in Lean.

*Proof.* (1) Theorem 9.105.8.

(2) Theorem 9.105.8 with $c = D - C'$ gives $a \in M_D$ with $D' = \nu(t - a) > D - C'$, and $D' < \infty$. If $D' \ge D$, then $M_D \subseteq M_{D'}$. If $D' < D$, no $\sigma$ has $d(\sigma) \in [D', D)$, so $H_{D'} = H_D$. In both cases $a \in M_{D'}$, and Lemma 9.105.2, part 3, gives $\kappa_B(a) < D'$.

(3) Theorem 9.105.8 with $D = s'$ gives $a \in M_{s'}$ with $D' = \nu(t - a) > c \ge s$. If $D' \le s'$, then each $\sigma \in H_{D'}$ has $d(\sigma) > s$, so $d(\sigma) \ge s'$, and $H_{D'} = H_{s'}$. If $D' > s'$, then $M_{s'} \subseteq M_{D'}$. In both cases $a \in M_{D'}$, and Lemma 9.105.2, part 3, applies.

(4) Parts 2 and 3 give separable $a$ with $\nu(t - a) > \kappa_B(a)$ at unbounded values. $\square$

**Proposition 9.105.10 (the form for the data of T5-R).** Assume the data of T5-R, $F \subseteq \operatorname{cl}(t_2)$, $t_1 \in \hat F^p(x, t_2)$ (that is, $\partial_1$ is not continuous) and $\delta(F) = 1$.

1. Theorem 9.105.8 and Corollary 9.105.9 apply with $B = L$, $t = t_1$, $N = \hat F$ and $y = (x, t_2)$.
2. If $t_1$ is transcendental over $L$, then $\operatorname{Sp}^*_L(t_1)$ is infinite. So $\operatorname{Sp}^* = \{s_1 < s_2 < \cdots\}$ with $s_i \to \infty$.
3. If $t_1$ is transcendental and weak over $L$, then there is $D_0$ with $\operatorname{Sp}_L(t_1) \cap [D - C', D) \ne \emptyset$ for all $D \ge D_0$.

These hypotheses hold on each field of $X_1$, so on each field of Q3.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond Theorem 9.105.8.

This statement is not in Lean.

*Proof.* (1) $t_1 \in C_L$ by Proposition 9.105.6, part 1. (G1) holds because $(x, t_2)$ is a $p$-basis of $L$ (Lemma 9.101.3). By Theorem 9.11.3, part 1, $\hat F = \hat F^p(x, t_1, t_2) = \hat F^p(x, t_2)$. By Corollary 9.101.5, $\delta(F) = 1$ means that $(x, t_2)$ is $p$-independent in $\hat F$. So (G2) holds.

(2) Suppose $\operatorname{Sp}^*$ is finite, and let $D$ exceed all its elements. Then $H_{D''} = H_D$ for all $D'' \ge D$, so $M_{D''} = M_D$. Theorem 9.105.8 at the levels $D''$ gives elements of $M_D$ arbitrarily close to $t_1$. The field $M_D$ is finite over the complete field $L$, so it is complete. So $t_1 \in M_D$, and $t_1$ is algebraic over $L$. This is false. By Lemma 9.105.4, part 2, $\operatorname{Sp}^*$ meets each $(-\infty, D)$ in a finite set.

(3) This is the contrapositive of Corollary 9.105.9, part 4.

On (O1-W, disc), $F \subseteq \operatorname{cl}(t_2)$, $\partial_1$ is not continuous, and $t_1$ is weak over $L$. By (F1), $t_1$ is transcendental over $L$. On $X_1$, $\delta = 1$ by definition. $\square$

**Theorem 9.105.11 (what weakness forces at deficit one).** Keep the hypotheses of Proposition 9.105.10, and let $t_1$ be transcendental and weak over $L$. Write $\operatorname{Sp}^*_L(t_1) = \{s_1 < s_2 < \cdots\}$. Then there is $i_0$ such that, for all $i \ge i_0$:

1. $s_{i+1} - s_i \le C_0$;
2. $\lambda_i = \sup\{\nu(t_1 - a) : a \in M_{s_{i+1}}\}$ satisfies $s_{i+1} - C_0 \le \lambda_i \le s_i$;
3. for $D \ge s_{i_0}$, $[M_D : L] \ge 2^{(D - s_{i_0})/C_0}$;
4. $C > 0$.

This holds for each field of $X_1$, so for each field of Q3.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond Theorem 9.105.8.

This statement is not in Lean.

*Proof.* Let $c_w$ be a weak constant of $t_1$ over $L$, and choose $i_0$ with $s_{i_0} \ge c_w$.

(2) Let $i \ge i_0$, $a \in M_{s_{i+1}}$ and $D' = \nu(t_1 - a)$. Suppose $D' > s_i$. As in the proof of Corollary 9.105.9, part 3, $a \in M_{D'}$. So $\kappa_L(a) < D'$, and $\nu(t_1 - a) > \max(c_w, \kappa_L(a))$. This contradicts the choice of $c_w$. So $D' \le s_i$. The lower bound is Corollary 9.105.9, part 1, at $D = s_{i+1}$.

(1) follows from part 2.

(3) By part 1, $s_{i_0 + k} \le s_{i_0} + kC_0$. So $\operatorname{Sp}^* \cap (-\infty, D)$ has at least $(D - s_{i_0})/C_0$ elements. Lemma 9.105.4, part 3, gives the bound.

(4) The $s_i$ strictly increase, so part 1 gives $C_0 > 0$. $\square$

At every level $D$ the perfect hull of $M_D$ reaches every precision below $D$ (Step 4 of Theorem 9.105.8). On a weak field $M_D$ itself does not reach $D$. The loss lies in $(0, C_0]$. A proof of Krasner approximability must show that this loss vanishes at unbounded levels.

**Corollary 9.105.12 (the claim is the emptiness).** Let $Z \subseteq X_1$ be any class.

1. The following are equivalent. (a) For each $F \in Z$, $\operatorname{Sp}_L(t_1)$ misses windows $[D - C', D)$ for unbounded $D$. (b) For each $F \in Z$, $s_{i+1} - s_i > C_0$ for infinitely many $i$. (c) $Z$ is empty.
2. For $Z = $ Q3, (c) is (N1) (Corollary 9.101.27, part 3). For $Z = X_1$, (c) implies (N1) and the emptiness of R_bi $\cap X_1$, and it also asks that the third part $X_1^K$ of Definition 9.105.1 is empty.
3. Keep the hypotheses of Proposition 9.105.10, and let $t_1$ be transcendental over $L$. Each of the following implies that $t_1$ is Krasner approximable over $L$: (SPARSE) $\liminf_{D \to \infty}\#(\operatorname{Sp}^* \cap (-\infty, D))/D < 1/C_0$; (DEG) $\liminf_{D \to \infty}\log_2[M_D : L]/D < 1/C_0$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond Theorem 9.105.8.

This statement is not in Lean.

*Proof.* (1) If $Z$ is empty, (a) and (b) hold. Let $F \in Z$. Then $t_1$ is weak and, by (F1), transcendental over $L$. Proposition 9.105.10, part 3, shows that (a) fails for $F$. Theorem 9.105.11, part 1, shows that (b) fails for $F$.

(2) $X_1 = Y \cup X_1^K$ (Definition 9.105.1), and Q3 $\subseteq X_1$.

(3) If $t_1$ is weak, the proof of Theorem 9.105.11, part 3, gives $\#(\operatorname{Sp}^* \cap (-\infty, D)) \ge (D - s_{i_0})/C_0$. So (SPARSE) fails. By Lemma 9.105.4, part 3, $\log_2[M_D : L] \ge \#(\operatorname{Sp}^* \cap (-\infty, D))$, so (DEG) implies (SPARSE). $\square$

So no proof of (N1) can rest on a property of the fields of $X_1$ that is weaker than their nonexistence. A sufficient condition must be shown to fail on $X_1$, or it must describe a class of constructions. Parts C to F do this for three classes. Part G then shows that $X_1$ is empty.

### Part C. Additive relations

**Definition 9.105.13 (additive series and (ADD)).** An additive series is a formal sum $\Phi(z) = \sum_{j \ge -J}a_jz^{p^{-j}}$ with an integer $J \ge 0$, $a_j \in C_L$, not all $a_j = 0$, and $\nu(a_j) \to \infty$. Put $\nu_j = \nu(a_j)$, $f_j(d) = \nu_j + p^{-j}d$ for $a_j \ne 0$, and $\ell_\Phi(d) = \min_jf_j(d)$. Let $\mathcal{B}(\Phi)$ be the set of the real $d$ at which at least two indices attain this minimum. The field $F$ satisfies (ADD) if there are an additive series $\Phi$ and $D_1 \in [-\infty, \infty)$ with $\Phi(\hat\sigma t_1 - t_1) = 0$ for each $\sigma \in H_{D_1}$, where $H_{-\infty} = G_L$.

Status: a definition of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

For $z \in C_L$ the series $\Phi(z)$ converges, since the term values $\nu_j + p^{-j}\nu(z)$ tend to $\infty$. The map $\Phi$ is additive, since $z \mapsto z^{p^{-j}}$ is additive in characteristic $p$.

**Lemma 9.105.14 (the breakpoint lemma).** Let $\Phi$ be an additive series.

1. $\ell_\Phi(d)$ exists for each real $d$. Each nonzero zero $\delta$ of $\Phi$ in $C_L$ has $\nu(\delta) \in \mathcal{B}(\Phi)$.
2. $\mathcal{B}(\Phi)$ is discrete and bounded below.
3. If infinitely many $a_j$ are nonzero, then $\mathcal{B}(\Phi) = \{b_1 < b_2 < \cdots\}$ with $b_i \to \infty$, and for each $G > 0$ there are infinitely many $i$ with $b_{i+1} - b_i > G$.
4. If only finitely many $a_j$ are nonzero, then $\Phi$ has finitely many zeros in $C_L$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* Put $\nu_* = \inf_j\nu_j$. It is finite, since $\nu_j \to \infty$. Fix $A > 0$, and fix $j_*$ with $a_{j_*} \ne 0$. For $|d| \le A$, $|p^{-j}d| \le p^JA$. So only the finitely many $j$ with $\nu_j \le \nu_{j_*} + 2p^JA$ can have $f_j(d) \le f_{j_*}(d)$ for some $|d| \le A$. On $[-A, A]$ the minimum is thus the minimum of finitely many affine functions.

(1) Let $\Phi(\delta) = 0$ with $\delta \ne 0$, and put $d = \nu(\delta)$. The nonzero terms $a_j\delta^{p^{-j}}$ have the values $f_j(d)$, and these tend to $\infty$. If one term had a value below all the others, the sum would have that value. So $d \in \mathcal{B}(\Phi)$.

(2) The slopes $p^{-j}$ are distinct, so on each $[-A, A]$ only finitely many points of $\mathcal{B}(\Phi)$ occur. Let $j_0$ be the least $j$ with $a_j \ne 0$. For $j > j_0$ and $d < 0$, $f_j(d) - f_{j_0}(d) \ge \nu_* - \nu_{j_0} + |d|(p^{-j_0} - p^{-j_0-1})$. This is positive for large $|d|$. So $\mathcal{B}(\Phi)$ is bounded below.

(3) The function $\ell_\Phi$ is continuous and concave. Between consecutive points of $\mathcal{B}(\Phi)$ one index attains the minimum, and at each point of $\mathcal{B}(\Phi)$ the minimizing index increases. For each $j$ with $a_j \ne 0$ there is $j' > j$ with $a_{j'} \ne 0$, and $f_{j'}(d) < f_j(d)$ for large $d$. So the minimizing index is not bounded, and $\mathcal{B}(\Phi) = \{b_1 < b_2 < \cdots\}$ with $b_i \to \infty$ by part 2. Let $j_0 < j_1 < \cdots$ be the minimizing indices on $(-\infty, b_1), (b_1, b_2), \dots$. Then $j_i \ge j_0 + i$, and by continuity

$$\nu_{j_i} - \nu_{j_{i-1}} = b_i\big(p^{-j_{i-1}} - p^{-j_i}\big) \le b_ip^{-(j_0 + i - 1)} \quad \text{when } b_i > 0.$$

Suppose $b_{i+1} - b_i \le G$ for all $i \ge i_2$. Then $b_i$ grows at most linearly, so the sum of the right sides converges. So $\nu_{j_I}$ is bounded. But $j_I \to \infty$, so $\nu_{j_I} \to \infty$. This is a contradiction.

(4) Let $a_j = 0$ for $j > J'$, and put $w = z^{p^{-J'}}$. Then $\Phi(z) = \sum_{-J \le j \le J'}a_jw^{p^{J'-j}}$ is a nonzero polynomial in $w$. It has finitely many zeros, and $z \mapsto z^{p^{-J'}}$ is injective. $\square$

**Lemma 9.105.15 (equivariance).** Let $\Phi$ be an additive series with all $a_j \in P(L)$. Then $\hat\sigma(\Phi(z)) = \Phi(\hat\sigma z)$ for all $\sigma \in G_L$ and $z \in C_L$. So if $t_1 \in C_L$ and $\Phi(t_1) \in P(L)$, then $F$ satisfies (ADD) with this $\Phi$ and $D_1 = -\infty$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* $\hat\sigma$ fixes $L$, so it fixes $L^{1/p^\infty}$, since $p$-th roots are unique in $\mathbb{M}$. By continuity it fixes the closure $P(L)$ (Definition 9.80.1). Also $\hat\sigma(z^{p^{-j}}) = (\hat\sigma z)^{p^{-j}}$. So $\hat\sigma$ maps each partial sum of $\Phi(z)$ to the partial sum of $\Phi(\hat\sigma z)$, and continuity gives the claim. Then $\Phi(\hat\sigma t_1 - t_1) = \hat\sigma\Phi(t_1) - \Phi(t_1) = 0$. $\square$

**Theorem 9.105.16 (additive relations give Krasner approximants).** Keep the hypotheses of Proposition 9.105.10. Let $t_1$ be transcendental over $L$, and let $F$ satisfy (ADD) with $\Phi$ and $D_1$. Then:

1. $\operatorname{Sp}^*_L(t_1) \cap [D_1, \infty) \subseteq \mathcal{B}(\Phi)$, and infinitely many $a_j$ are nonzero.
2. Let $(b_i, b_{i+1})$ be a gap of $\mathcal{B}(\Phi)$ with $b_i \ge \max(D_1, s_1)$ and $b_{i+1} - b_i > C_0$. Put $s' = \min(\operatorname{Sp}^* \cap (b_i, \infty))$. Then there is $a \in M_{s'}$ with $\nu(t_1 - a) > \max(b_i, b_{i+1} - C_0 - 1)$ and $\kappa_L(a) < \nu(t_1 - a)$.
3. $t_1$ is Krasner approximable over $L$. So $F$ is not in (O1-W).

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond Theorem 9.105.8.

This statement is not in Lean.

*Proof.* (1) Let $\sigma \in H_{D_1}$ with $d(\sigma) < \infty$. Then $\hat\sigma t_1 - t_1$ is a nonzero zero of $\Phi$, so $d(\sigma) \in \mathcal{B}(\Phi)$ by Lemma 9.105.14, part 1. If only finitely many $a_j$ were nonzero, $\Phi$ would have finitely many zeros (Lemma 9.105.14, part 4). Then $\operatorname{Sp}^* \cap [D_1, \infty)$ would be finite, and $\operatorname{Sp}^*$ would be finite by Lemma 9.105.4, part 2. This contradicts Proposition 9.105.10, part 2.

(2) Put $s = \max(\operatorname{Sp}^* \cap (-\infty, b_i])$. It exists, since $s_1 \le b_i$. By part 1 no element of $\operatorname{Sp}^*$ lies in $(b_i, b_{i+1})$. So $s$ and $s'$ are consecutive, and $s' - s \ge b_{i+1} - b_i > C_0$. Apply Corollary 9.105.9, part 3, with $c = \max(s, s' - C_0 - 1)$.

(3) By part 1 and Lemma 9.105.14, part 3, the gaps of part 2 occur at unbounded heights. $\square$

**Corollary 9.105.17 (additive designs on (O1-W, disc)).** Let $(x, t_1, t_2)$ be data of T5-R, let $F$ lie in (O1-W, disc) in the order $(t_1, t_2)$, and let $F$ satisfy (ADD). Then $\delta(F) = 2$. So $F \notin$ Q3, and if $F \in$ R_bi, then $F$ lies in the $\delta = 2$ part of R_bi.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond Theorem 9.105.8.

This statement is not in Lean.

*Proof.* On (O1-W, disc), $F \subseteq \operatorname{cl}(t_2)$, $\partial_1$ is not continuous, $t_1$ is weak over $L$, and $t_1$ is transcendental over $L$ by (F1). Also $\delta(F) \in \{1, 2\}$ (Section 9.101). If $\delta(F) = 1$, Theorem 9.105.16 makes $t_1$ Krasner approximable. This is false. Q3 has $\delta = 1$ by (F4). $\square$

Two variants have the same proof. First, let $W \subseteq C_L$ be a finite additive group with $\Phi(\hat\sigma t_1 - t_1) \in W$ for all $\sigma \in H_{D_1}$. Then (ADD) holds for $P_W \circ \Phi$, where $P_W(z) = \prod_{w \in W}(z - w)$ is the additive polynomial of $W$. Second, let all $a_j \in P(L)$, put $u = \Phi(t_1)$, and let $\nu(\hat\sigma u - u) > \ell_\Phi(d(\sigma))$ for all $\sigma \in H_{D_1}$ with $d(\sigma) < \infty$. Then the least term value of $\Phi(\hat\sigma t_1 - t_1)$ is attained twice, so $d(\sigma) \in \mathcal{B}(\Phi)$, and Theorem 9.105.16 holds.

**Proposition 9.105.18 ($F_\pi$ satisfies (ADD)).** Keep Setting 9.80.11 with any $p$ and any admissible choices. Let $k_j$ be the integer with $Q_j = p^{k_j}$. Put $\Psi(z) = \sum_{j \ge 1}m_{j-1}z^{1/Q_j}$, that is, $a_{k_j} = m_{j-1}$ and $a_i = 0$ for the other $i$. Then:

1. $\Psi(t_1) = t_2 + c_*$ with $c_* = \sum_{j \ge 1}m_{j-1}d_j^{1/Q_j} \in P(L)$. So $F_\pi$ satisfies (ADD) with $\Phi = \Psi$ and $D_1 = -\infty$, and infinitely many coefficients are nonzero.
2. $F_\pi$ is never in Q3.
3. Let $(x, t_1, t_2)$ be data of T5-R, and let $F_\pi$ lie in (O1-W, disc) in the order $(t_1, t_2)$. Then $\delta(F_\pi) = 2$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* (1) $\nu(m_{j-1}) = \mu_{j-1} \to \infty$, so $\Psi$ is an additive series with $J = 0$. The terms of $c_*$ have values at least $\mu_{j-1}$, so $c_*$ converges. Each term lies in $K_0^{1/p^\infty} \subseteq L^{1/p^\infty}$, and $P(L)$ is closed (Lemma 9.80.2, part 1). So $c_* \in P(L)$. By Setting 9.80.11, $s_j = (t_1 - d_j)^{1/Q_j} = t_1^{1/Q_j} - d_j^{1/Q_j}$. So $t_2 = \sum_jm_{j-1}s_j = \Psi(t_1) - c_*$, and $\Psi(t_1) \in P(L)$ since $t_2 \in L$. By Proposition 9.80.12, part 3, $t_1 \in \operatorname{cl}(t_2) = C_L$. Lemma 9.105.15 gives (ADD).

(2) $F_\pi \subseteq \operatorname{cl}(t_1)$ by Proposition 9.80.12, part 3. Each field of Q3 has $F \not\subseteq \operatorname{cl}(t_1)$ (Definition 9.101.1, part 1).

(3) Part 1 and Corollary 9.105.17. $\square$

The proof of part 1 does not use the algebraic independence of $t_1$ and $t_2$. Part 3 needs no input from [KT18]. Part 3 is not a statement about $F_\pi$ at $\delta = 2$: Theorem 9.104.6, part 4, gives $\delta(F_\pi) = 2$ under (Q) for other reasons. Part 3 says that the (ADD) mechanism alone already rules out $\delta = 1$ on (O1-W, disc).

### Part D. The field $F_\pi$ at $p = 2$

In this part we keep Setting 9.80.11 with $p = 2$ and $q_n = 2$ for all $n$. So $Q_n = 2^n$, $V_n = 2^n\theta_n + \beta_{n+2}/2$, and the choices satisfy (Q), since $(q_n)$ is constant (the remark after Definition 9.104.5). By Proposition 9.104.1, part 4, $(x, t_1, t_2)$ are data of T5-R, and $(x, t_2)$ is a $p$-basis of $L$. By Theorem 9.104.7, part 1, $t_1$ is transcendental over $L$. By Proposition 9.80.12, part 3, $t_1 \in \operatorname{cl}(t_2) = C_L$, so the Galois setting applies with $B = L$ and $t = t_1$. Put $\Lambda_n(T) = \sum_{j \le n}m_{j-1}^{2^n}T^{2^{n-j}}$ and $g_n(T) = r_n(T) - t_2^{2^n} \in K_0(t_2)[T]$. As in the proof of Proposition 9.80.15, part 1, $\xi$ is a root of $g_n$ if and only if $\Lambda_n(\xi - t_1) = w_n$, $g_n' = \Lambda_n' = m_{n-1}^{2^n}$ is a nonzero constant, and $\nu(w_n) = W_n := 2^n\mu_n + \beta_{n+2}/2$. So $V_n = W_n - 2^n\mu_{n-1}$. We use the Newton polygon rule over the algebraically closed field $\mathbb{M}$, as in Section 9.14: the values of the roots of a polynomial are the negatives of the slopes of the lower convex hull of the points $(i, \nu(a_i))$, and an edge of horizontal length $\ell$ carries $\ell$ roots, counted with multiplicity.

**Definition 9.105.19 (conditions at $p = 2$).** Put $R_j = 2^{j+1}\theta_j$ for $j \ge 1$, and $T_j = 2^j(\rho_{n+1} - \mu_{j-1})$ for $1 \le j \le n$. Put $v_n = (V_n + R_{n-1})/2$ for $n \ge 2$. For $n \ge 3$ put $\gamma_n = v_n - R_{n-1}$ and $E_n = 2^n(\theta_n - \theta_{n-1})$. We use these conditions.

- (H$_\theta$) $\theta_{j+1} > \theta_j/2$ for all $j \ge 1$.
- (SR) $\theta_{n-1} - \theta_n > \zeta2^{-n-1}$ for all $n \ge 2$.
- (SR+) at $n$: $2^n(\theta_{n-1} - \theta_n) > \zeta - \beta_{n+2}/2$.
- (C1) at $n$: $T_{n-1} > T_j$ for $1 \le j \le n - 2$, and $T_{n-1} > R_{n-2}$.
- (P1) at $n$: $2^n\big(\mu_{j-1} - \mu_{n-1} + (2^{n-j} - 1)\theta_{n-1}\big) + 2^{n-j}\gamma_n \ge 0$ for $1 \le j \le n - 2$.
- (P2) at $n$: $2^n(\theta_n + \dots + \theta_{j-1} - \theta_{n-1}) + 2^{n-j}\beta_i \ge 0$ for all $j \ge n + 2$ and $i > j$.
- (S$_n$): $V_n < R_{n-1}$ and $V_n + R_{n-1} > 2R_{n-2}$, that is, $R_{n-2} < v_n < R_{n-1}$.
- (K$_N$): $V_{N-1} + R_{N-1} > 2R_{N-2}$.

Status: a definition of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

Note that $T_{n-1} = 2^{n-1}(\theta_{n-1} + \theta_n) + \beta_{n+2}/4 = v_n$ and $T_n = V_n$. Since $\beta_{n+2} < \zeta$, (SR) at $n$ gives $V_n < 2^n\theta_{n-1} = R_{n-1}$. (SR+) at $n$ gives (SR) at $n$, since $\zeta - \beta_{n+2}/2 > \zeta/2$. So under (SR+) and (C1) at $n$, (S$_n$) holds.

**Lemma 9.105.20 (a family).**

1. There are admissible choices with $p = 2$, $q_n = 2$, (SR) and (H$_\theta$). Take $\beta_i \in 2^{i-1}\Gamma$ with $\max(\beta_{i-1}, 1 - 1/(i+1)) < \beta_i < 1$, so $\zeta = 1$, and take $\theta_n \in \Gamma$ with $|\theta_n - 1/(n+1)| < 4^{-n-2}$.
2. For these choices, (SR+), (C1), (P1) and (P2) hold at every $n \ge 3$. So (S$_n$) holds at every $n \ge 3$.

Status: a result of this project, checked line by line in a separate reading, with one numerical repair, which we apply; it needs no outside input.

This statement is not in Lean.

*Proof.* (1) $\Gamma$ is dense, so the choices exist. Then $\theta_n \ge 0$ and $\mu_n \to \infty$, since $\sum1/(n+1) = \infty$. Condition (f) of Setting 9.80.11: $\rho_{j+1} - \rho_j = \theta_j + \beta_{j+2}/2^{j+1} - \beta_{j+1}/2^j > \theta_j - (1 + 1/(j+3))2^{-j-1}$. For $j = 1$, $\theta_1 > 1/2 - 1/64 > 5/16$. For $j = 2$, $\theta_2 > 1/3 - 1/256 > 3/20$. For $j \ge 3$, $(1 + 1/(j+3))2^{-j-1} \le 2^{-j}$ and $\theta_j > 1/(j+1) - 4^{-j-2} > 2^{-j}$. (SR): $\theta_{n-1} - \theta_n > 1/(n(n+1)) - 2 \cdot 4^{-n-1}$. For $n = 2, 3, 4$ this exceeds $0.135$, $0.075$ and $0.048$, so it exceeds $2^{-3}$, $2^{-4}$ and $2^{-5}$. For $n \ge 5$, $n(n+1) \le 2^n$ and $2 \cdot 4^{-n-1} < 2^{-n-1}$. (H$_\theta$): $\theta_{j+1} - \theta_j/2 > j/(2(j+1)(j+2)) - 2 \cdot 4^{-j-2}$. For $j = 1$ this is $1/12 - 1/32 = 5/96 > 0$. For $j \ge 2$ it is at least $j/(2(j+1)(j+2)) - 4^{-j-1} > 0$.

(2) Write $\theta_i = 1/(i+1) + \delta_i$ with $|\delta_i| < \varepsilon_i = 4^{-i-2}$. Then $\sum_{i \ge j}\varepsilon_i = 4^{-j}/12$, and $\beta_{n+2} > 5/6$.

(SR+): $2^n(\theta_{n-1} - \theta_n) > 2^n/(n(n+1)) - (5/16)2^{-n}$, and the right side of (SR+) is less than $1/2 + 1/(2(n+3))$. For $n = 3$, $2/3 - 5/128 > 0.627 > 7/12$. For $n \ge 4$, $2^n/(n(n+1))$ increases, so the left side exceeds $0.58 > 1/2 + 1/14$.

(C1), first part: put $A_j = 2^j\sum_{i=j}^n1/(i+1)$. For $j \le n - 2$, $A_{j+1} - A_j = 2^j(\sum_{l=j+2}^{n+1}1/l - 1/(j+1)) \ge 2^j(j^2 + 2j - 1)/((j+1)(j+2)(j+3)) > 0$. So $A_{n-1} > A_j$. The error terms of $T_{n-1} - T_j$ are at most $5/256 + 1/24 < 0.062$, and the $\beta$ term is $\beta_{n+2}(1/4 - 2^{j-n-1}) \ge \beta_{n+2}/8 > 0.104$.

(C1), second part: $T_{n-1} - R_{n-2} = 2^{n-1}(\theta_{n-1} + \theta_n - \theta_{n-2}) + \beta_{n+2}/4$. The main part is $2^{n-1}(n^2 - 2n - 1)/(n(n^2 - 1)) > 0$, the error is at most $(21/32)2^{-n} < 0.09$, and $\beta_{n+2}/4 > 0.2$.

(P1): let $k = n - j \in [2, n-1]$. The left side is $2^nX_k + 2^{k-2}\beta_{n+2}$ with $X_k = 2^{k-1}(\theta_{n-1} + \theta_n) - \theta_{n-1} - \sum_{i=j}^{n-1}\theta_i$. Its main part $B_k = 2^{k-1}(2n+1)/(n(n+1)) - 1/n - \sum_{l=n-k+1}^n1/l$ satisfies $B_2 = (n-3)/(n^2-1) \ge 0$ and $B_{k+1} - B_k = 2^{k-1}(2n+1)/(n(n+1)) - 1/(n-k) > 0$, since $2^k(n-k) \ge 4(n-2) \ge n+1$. The error of $2^nX_k$ is less than $0.28 \cdot 2^{k-2} < 2^{k-2}\beta_{n+2}$.

(P2): the left side exceeds $2^n(\theta_n + \theta_{n+1} - \theta_{n-1})$. Its main part is $2^n(n^2 - 2)/(n(n+1)(n+2)) \ge 4/5$, and its error is less than $0.05$.

The last claim follows from the note after Definition 9.105.19. $\square$

An exact computation over the box of these choices, for $3 \le n \le 60$, confirms part 2. The least margin is that of (SR+) at $n = 3$, and it exceeds $0.043$. The proof does not use the computation.

**Lemma 9.105.21 (the kernel of $\Lambda_n$ and the displacements).** Assume (H$_\theta$).

1. The nonzero roots of $\Lambda_n$ have the values $R_1 < R_2 < \cdots < R_{n-1}$, with $2^{n-1-j}$ roots of value $R_j$. So exactly one nonzero root $e_n$ has the value $R_{n-1}$, and $e_n \in L$. Also $\omega_n = R_{n-1}$, and $R_j \to \infty$.
2. For each $\sigma \in G_L$, $\Psi(\hat\sigma t_1 - t_1) = 0$, with $\Psi$ as in Proposition 9.105.18. Each finite $d(\sigma)$ lies in $\{R_j : j \ge 1\}$.
3. Corollary 9.105.3, part 3, applies with these $R_j$. Write $M_N$ for the field there.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* (1) The Newton polygon of $\Lambda_n(T)/T$ has the points $P_j = (2^{n-j} - 1, 2^n\mu_{j-1})$, $1 \le j \le n$. From $P_{j+1}$ to $P_j$ the abscissa grows by $2^{n-j-1}$, and the ordinate falls by $2^n\theta_j$. So this edge gives the root value $2^n\theta_j/2^{n-j-1} = R_j$. (H$_\theta$) says $R_{j+1} > R_j$, so each $P_j$ is a vertex. The largest chord slope from $P_n$ is the first edge, so $\omega_n = R_{n-1}$. Each $\sigma \in G_L$ maps $e_n$ to a root of $\Lambda_n$ of the same value, since $\Lambda_n$ has coefficients in $K_0$. So $\sigma e_n = e_n$. Since $\Lambda_n' \ne 0$, $e_n$ is separable, so $e_n \in L$. The sequence $R_j$ increases. If it were bounded by $R$, then $\theta_j \le R2^{-j-1}$, and $\mu_n$ would be bounded.

(2) The first claim is Proposition 9.105.18, part 1, with Lemma 9.105.15. For the second, use Lemma 9.105.14, part 1. Here $f_j(d) = \mu_{j-1} + d/2^j$, and consecutive lines meet at $2^{j+1}\theta_j = R_j$. These meeting points strictly increase by (H$_\theta$), so the lower envelope is $f_1$ up to $R_1$, then $f_j$ on $[R_{j-1}, R_j]$, and the minimum is attained twice only at the points $R_j$. So $\mathcal{B}(\Psi) = \{R_j\}$.

(3) Part 2 and part 1. $\square$

**Proposition 9.105.22 (the closest roots of $g_n$).** Let $n \ge 2$.

1. Under (SR), $V_n < \omega_n$. So the test of Proposition 9.80.15, part 1, fails at every $n \ge 2$. The largest value of $\nu(t_1 - \xi)$ over the roots $\xi$ of $g_n$ is $\max_jT_j$, at least two roots attain it, and for each root $\xi$ there is a root $\xi' \ne \xi$ with $\nu(\xi - \xi') \ge \nu(t_1 - \xi)$.
2. Under (H$_\theta$) and (S$_n$), exactly two roots $\xi_n$ and $\xi_n' = \xi_n + e_n$ of $g_n$ have $\nu(\xi - t_1) = v_n$. Each other root $\xi$ has $\xi - \xi_n \in \ker\Lambda_n$ of value at most $R_{n-2}$, and $\nu(\xi - t_1) \le R_{n-2}$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* (1) The term $j = n - 1$ of $\omega_n$ is $2^n\theta_{n-1}$, and $V_n < R_{n-1} = 2^n\theta_{n-1}$ by the note after Definition 9.105.19. The polynomial $P(\eta) = \Lambda_n(\eta) - w_n$ has the coefficient $-w_n$ of value $2^n\rho_{n+1}$ in degree $0$, and $m_{j-1}^{2^n}$ of value $2^n\mu_{j-1}$ in degree $2^{n-j}$. By the Newton polygon rule, the largest value of a root is $\max_i(\nu(a_0) - \nu(a_i))/i = \max_jT_j$, and the number of roots of this value is the largest degree that attains the maximum. The roots are simple. Now $T_{n-1} - T_n = 2^{n-1}(\theta_{n-1} - \theta_n - \beta_{n+2}2^{-n-1}) > 0$ by (SR). So the maximum is attained only at degrees at least $2$. For the last claim, if $\nu(t_1 - \xi)$ is less than the maximum, take $\xi'$ of maximal value. Otherwise take a second root of maximal value.

(2) The Newton polygon of $\Lambda_n(T) - w_n$ has the points $(0, W_n)$ and $(2^{n-j}, 2^n\mu_{j-1})$. The chord from $(0, W_n)$ to $(1, 2^n\mu_{n-1})$ gives the value $V_n$, and the chord to $(2, 2^n\mu_{n-2})$ gives $(W_n - 2^n\mu_{n-2})/2 = v_n$. Since $V_n < R_{n-1}$, that is $V_n < v_n$, the point of abscissa $1$ lies above the second chord. Since $v_n > R_{n-2}$, the polygon is convex at abscissa $2$, and from there it is the polygon of $\Lambda_n$. So exactly two roots $\eta$ of $\Lambda_n(\eta) = w_n$ have the value $v_n$, and the others have values $R_j$ with $j \le n - 2$. The roots form one coset $\eta_n + \ker\Lambda_n$. If $\nu(\eta_n) = v_n$, then $\nu(\eta_n + e_n) = v_n$, since $R_{n-1} > v_n$, and $\nu(\eta_n + z) = \nu(z) \le R_{n-2}$ for the other $z \in \ker\Lambda_n$. Put $\xi_n = t_1 + \eta_n$. $\square$

So under (SR) no bound by the other roots of $g_n$ shows that a root of $g_n$ is a Krasner approximant. The next theorem shows more: in the family of Lemma 9.105.20 neither root of the closest pair is a Krasner approximant.

**Theorem 9.105.23 (the closest pair is one orbit).** Assume (H$_\theta$), and let $n \ge 3$ satisfy (SR+), (C1), (P1) and (P2). Then:

1. Exactly two roots of $g_n$ have the largest value $v_n = T_{n-1}$ of $\nu(t_1 - \xi)$. They are $\xi_n$ and $\xi_n + e_n$, and $R_{n-2} < v_n < R_{n-1}$.
2. Neither of them lies in $H = k((t^\Gamma))$.
3. Neither of them is a Krasner approximant of $t_1$ over $L$. Neither lies in $\hat F_\pi$ or in $S_L$.
4. The group $\{\sigma \in G_L : d(\sigma) > R_{n-2}\}$ maps the pair to itself and is transitive on it.

By Lemma 9.105.20, these hypotheses hold at every $n \ge 3$ for the family of that lemma.

Status: a result of this project, checked line by line in a separate reading, with one numerical repair, which we apply; it needs no outside input.

This statement is not in Lean.

*Proof.* (1) By the note after Definition 9.105.19, (S$_n$) holds. Proposition 9.105.22, part 2, gives the pair. By (C1) and $T_{n-1} > T_n$, the value $v_n$ is the largest root value.

(2) Put $\eta'' = t^{R_{n-1}}$ and $D_n = t^{2^n(\mu_{n-1} + \theta_{n-1})}$. For a root $\xi$ put $S = (\xi - t_1)/\eta''$. The coefficients of $S$ and of $S^2$ in $\Lambda_n(\eta''S)$ are $m_{n-1}^{2^n}\eta''$ and $m_{n-2}^{2^n}\eta''^2$, and both equal $D_n$. Dividing by $D_n$ gives the normal form

$$S^2 + S + \sum_{j=1}^{n-2}a_jS^{2^{n-j}} = c, \qquad \nu(a_j) = 2^n\big(\mu_{j-1} - \mu_{n-1} + (2^{n-j} - 1)\theta_{n-1}\big), \qquad c = \frac{w_n}{D_n}.$$

By additivity of Frobenius, $w_n = (t_2 - a_n)^{2^n} = \sum_{j \ge n+1}m_{j-1}^{2^n}s_j^{2^n}$ and $s_j^{2^n} = \sum_{i > j}t^{2^{n-j}\beta_i}$. So $c = \sum_{j \ge n+1}\sum_{i > j}t^{2^n(\mu_{j-1} - \mu_{n-1} - \theta_{n-1}) + 2^{n-j}\beta_i}$. The terms with $j = n + 1$ have the distinct exponents $E_n + \beta_i/2$, $i \ge n + 2$. The least of them is $z_0 = E_n + \beta_{n+2}/2 = 2\gamma_n < 0$.

Suppose that $\xi \in H$ for a root of value $v_n$. Then $S \in H$, and $\nu(S) = \gamma_n$. By (P1), $u = \sum_{j \le n-2}a_jS^{2^{n-j}}$ has value at least $0$. By (P2), the terms of $c$ with $j \ge n + 2$ have exponents at least $0$. So the part of $S^2 + S = c - u$ with negative exponents is $c_- = \sum t^{E_n + \beta_i/2}$, over the $i \ge n + 2$ with $E_n + \beta_i/2 < 0$. All its coefficients are $1$, its least exponent is $z_0$, and its exponents are less than $E_n + \zeta/2$. By (SR+), $E_n + \zeta/2 < z_0/2$. So the chain $\{2^kz_0 : k \in \mathbb{Z}\}$ meets the support of $c_-$ only at $z_0$.

Write $S = \sum_ws_wt^w$. In characteristic $2$, $S^2 = \sum_ws_w^2t^{2w}$. Comparing coefficients at $z < 0$ gives $s_z = c_z + s_{z/2}^2$. Along the chain this gives $s_{z_0} = 1 + s_{z_0/2}^2$, $s_{2^kz_0} = s_{2^{k-1}z_0}^2$ for $k \ge 1$, and $s_{z_0/2^k} = s_{z_0/2^{k+1}}^2$ for $k \ge 1$. If $s_{z_0} \ne 0$, then the support of $S$ contains $2^kz_0 \to -\infty$, and it is not well ordered. If $s_{z_0} = 0$, then $s_{z_0/2^k} = 1$ for all $k \ge 1$, so $z_0/2^k \in \Gamma$ for all $k$. In the free abelian group $\Gamma$ of finite rank this forces $z_0 = 0$. Both cases are false. The same argument applies to $\xi_n + e_n$.

(3) $H$ is complete, and it contains $L$ and $t_1$. If $\nu(t_1 - \xi) > \kappa_L(\xi)$, then Lemma 9.11.1 with $N = H$ gives $\xi \in H$, against part 2. Also $S_L \subseteq \hat F_\pi \subseteq H$.

(4) By Lemma 9.105.21, part 2, $d(\sigma) > R_{n-2}$ means $d(\sigma) \ge R_{n-1} > v_n$. For such $\sigma$, $\sigma\xi_n$ is a root of $g_n$, and $\sigma\xi_n - t_1 = \hat\sigma(\xi_n - t_1) + (\hat\sigma t_1 - t_1)$ has value $v_n$. So $\sigma\xi_n \in \{\xi_n, \xi_n + e_n\}$. By part 3, $\kappa_L(\xi_n) \ge v_n = \nu(t_1 - \xi_n)$. So $\xi_n \notin M_{v_n}$ by Lemma 9.105.2, part 3, and some $\sigma \in H_{v_n}$ moves $\xi_n$. Since $H_{v_n} = \{\sigma : d(\sigma) > R_{n-2}\}$, this proves part 4. $\square$

In the proof of part 2 the margin of $E_n + \zeta/2 < z_0/2$ is half the margin of (SR+). For the family of Lemma 9.105.20 at $n = 3$ it exceeds $0.021$.

So the closest roots of $g_n$ cannot serve as approximants in the slow regime. The next lemmas use the pair only through a symmetric function.

**Lemma 9.105.24 (the symmetric function of the pair).** Assume (H$_\theta$), and put $u_n = \xi_n(\xi_n + e_n)$ and $y_n = t_1^2 + e_nt_1$ when (S$_n$) holds.

1. Let (S$_n$) hold, and let $\sigma \in G_L$. If $\sigma\xi_n \in \{\xi_n, \xi_n + e_n\}$, then $d(\sigma) \ge v_n$. Otherwise $d(\sigma) = \nu(\sigma\xi_n - \xi_n) \le R_{n-2}$. And $\sigma u_n = u_n$ if and only if $d(\sigma) > R_{n-2}$. So $L(u_n)$ is the field $M_{n-2}$ of Lemma 9.105.21, part 3.
2. If (S$_n$) holds, then $u_n \in H$, and $\nu(u_n - y_n) \ge 2v_n = V_n + R_{n-1}$.
3. If (S$_{N-1}$) and (S$_N$) hold, then $u_{N-1} \in L(u_N)$.
4. Let $E$ be a finite separable extension of $L$ in $\mathbb{M}$. Then $(x, t_2)$ is a $p$-basis of $E$. There is a unique derivation $D$ of $E$ with $Dx_i = 0$ and $Dt_2 = 1$, and $\ker D = E^2(x)$. If $\xi_n, e_n, u_n \in E$, then $D\xi_n = De_n = Du_n = 0$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* (1) Put $\eta_n = \xi_n - t_1$. Then $\hat\sigma t_1 - t_1 = (\sigma\xi_n - \xi_n) - (\hat\sigma\eta_n - \eta_n)$, and $\nu(\hat\sigma\eta_n - \eta_n) \ge v_n$. Also $\sigma\xi_n - \xi_n \in \ker\Lambda_n$, since $g_n \in L[T]$. If $\sigma\xi_n - \xi_n \in \{0, e_n\}$, its value is at least $R_{n-1} > v_n$. Otherwise its value is at most $R_{n-2} < v_n$ (Proposition 9.105.22, part 2). Since $e_n \in L$, $\sigma u_n - u_n = z(z + e_n)$ with $z = \sigma\xi_n - \xi_n$, in characteristic $2$. This is $0$ if and only if $z \in \{0, e_n\}$.

(2) $H$ is complete, so henselian, and $L \subseteq H$. Let $\sigma$ be an automorphism of $H^{sep}$ over $H$, extended isometrically to the closure. Since $t_1 \in H$, $\sigma\xi_n - \xi_n = \sigma\eta_n - \eta_n$ has value at least $v_n > R_{n-2}$. By Proposition 9.105.22, part 2, $\sigma\xi_n \in \{\xi_n, \xi_n + e_n\}$, so $\sigma u_n = u_n$ as in part 1. So $u_n$ is separable over $H$ and fixed by all such $\sigma$, and $u_n \in H$. Also $u_n - y_n = \eta_n(\eta_n + e_n)$, and both factors have value $v_n$.

(3) Let $\sigma$ fix $u_N$. By part 1, $d(\sigma) \ge v_N > R_{N-2} > R_{N-3}$, so $\sigma$ fixes $u_{N-1}$.

(4) $(x, t_2)$ is a $p$-basis of $L$ (Proposition 9.104.1, part 4). For $E/L$ finite separable, $E = E^2L = E^2(x, t_2)$ and $[E : E^2] = [L : L^2]$. So $(x, t_2)$ is a $p$-basis of $E$, and $t_2$ has degree $2$ over $E^2(x)$. So the derivation $D$ exists, is unique, and $\ker D = E^2(x)$. It extends uniquely to each finite separable extension. The coefficients of $g_n$ lie in $K_0 + K_0(t_2)^{2^n}$, and $D$ kills them. So $0 = D(g_n(\xi_n)) = m_{n-1}^{2^n}D\xi_n$. In the same way $De_n = 0$. Then $Du_n = 0$. $\square$

**Theorem 9.105.25 (an approximant from the symmetric functions).** Assume (H$_\theta$), (S$_{N-1}$), (S$_N$) and (K$_N$), with $N \ge 4$. Then there is $a \in L(u_N)$ with

$$\nu(t_1 - a) \ge \min\big(v_N,\ v_{N-1} + (R_{N-1} - R_{N-2})/2\big) > R_{N-2} \ge \kappa_L(a).$$

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* Put $E = L(u_N)$. By Lemma 9.105.24, $E \subseteq H$, $u_{N-1} \in E$, and $e_{N-1}, e_N \in L$. Also $\nu(e_{N-1} - e_N) = R_{N-2}$.

Step 1. Put $a_1 = (u_{N-1} - u_N)/(e_{N-1} - e_N) \in E$ and $f = t_1 - a_1 \in H$. Since $y_{N-1} - y_N = (e_{N-1} - e_N)t_1$, we get $f = ((y_{N-1} - u_{N-1}) - (y_N - u_N))/(e_{N-1} - e_N)$. So $\nu(f) \ge \min(2v_{N-1}, 2v_N) - R_{N-2}$ by Lemma 9.105.24, part 2.

Step 2. Put $b = u_N - a_1^2 - e_Na_1 \in E$. In characteristic $2$, $t_1^2 - a_1^2 = f^2$, so $b - f^2 = (u_N - y_N) + e_Nf$. So $\nu(b - f^2) \ge P = \min(2v_N, R_{N-1} + \nu(f))$.

Step 3. By Lemma 9.105.24, part 4, $D$ kills $u_N$, $u_{N-1}$, $e_N$ and $e_{N-1}$. So $Da_1 = Db = 0$, and $b \in E^2(x)$. Write $b = \sum_{\varepsilon \in \{0,1\}^m}x^\varepsilon b_\varepsilon^2$ with $b_\varepsilon \in E \subseteq H$.

Step 4. In $H$ the coordinates over $H^2$ in the $p$-basis $x$ are the parts of the support in the classes of $\Gamma/2\Gamma$. Indeed $b_\varepsilon^2$ has support in $2\Gamma$, so $x^\varepsilon b_\varepsilon^2$ has support in the class $\sum_i\varepsilon_i\gamma_i + 2\Gamma$, and these $2^m$ classes are distinct, since $(\gamma_i)$ is a basis of $\Gamma$. So each coordinate term has value at least the value of the sum. Also $f^2$ has support in $2\Gamma$. So the part of $b - f^2$ in the class $2\Gamma$, which is $b_0^2 - f^2 = (b_0 - f)^2$, has value at least $P$. So $\nu(f - b_0) \ge P/2$.

Step 5. Put $a = a_1 + b_0 \in E$. Then $t_1 - a = f - b_0$. With Step 1, since $R_{N-1} > R_{N-2}$,

$$P \ge \min\big(2v_N,\ 2v_{N-1} + R_{N-1} - R_{N-2}\big).$$

Now $v_N > R_{N-2}$ by (S$_N$), and $2v_{N-1} + R_{N-1} - R_{N-2} > 2R_{N-2}$ is (K$_N$). So $\nu(t_1 - a) > R_{N-2}$.

Step 6. Let $\sigma \in G_L$ with $\sigma a \ne a$. Then $\sigma u_N \ne u_N$, so $d(\sigma) \le R_{N-2}$ by Lemma 9.105.24, part 1. Now $\sigma a - a = (\hat\sigma t_1 - t_1) - (\hat\sigma(t_1 - a) - (t_1 - a))$, and the second term has value at least $\nu(t_1 - a) > R_{N-2}$. So $\nu(\sigma a - a) = d(\sigma) \le R_{N-2}$, and $\kappa_L(a) \le R_{N-2}$. $\square$

Step 4 is the point where the method avoids the obstruction of $\delta = 2$. The projection of Theorem 9.105.8 uses the $p$-basis $(x, t_2)$, and it does not exist on $\hat F_\pi$, since $t_2 \in \hat F_\pi^p(x)$. Here all the elements lie in $E^2(x)$, and $x$ is a $p$-basis of $\hat F_\pi$ (Theorem 9.104.6, part 4).

**Theorem 9.105.26 (Krasner approximability at $p = 2$).** Let $p = 2$ and $q_n = 2$.

1. If $(\theta_n)$ is nondecreasing, then $V_n > \omega_n$ for all $n \ge 2$, and $V_n \to \infty$. So $t_1$ is Krasner approximable over $L$.
2. Let $\theta_n > 0$ be strictly decreasing for $n \ge n_0$, with $\sum\theta_n = \infty$. Then for infinitely many $N$, $\theta_{N-1} > \frac{2}{3}\theta_{N-2}$ and $\theta_{N-2} > \frac{2}{3}\theta_{N-3}$.
3. Assume (H$_\theta$), and $V_n \ne R_{n-1}$ for all large $n$. Then $t_1$ is Krasner approximable over $L$.
4. In particular, (H$_\theta$) and (SR) give the conclusion of part 3. So it holds for the family of Lemma 9.105.20.

Status: a result of this project, checked line by line in a separate reading, with one citation repair, which we apply; it needs no outside input.

This statement is not in Lean.

*Proof.* (1) For $j < n$, $\theta_j + \dots + \theta_{n-1} \le (n - j)\theta_n$, and $k/(2^k - 1) \le 1$ for $k \ge 1$. So $\omega_n \le 2^n\theta_n < V_n$. Since $\mu_n \to \infty$, some $\theta_{n_1} > 0$, so $V_n \ge 2^n\theta_{n_1} \to \infty$. By Theorem 9.104.7, part 1, $t_1$ is transcendental over $L$. Proposition 9.80.15, part 2, gives the claim. Part 1 does not need (H$_\theta$).

(2) If not, then for all large $N$ one of the two ratios is at most $2/3$, and the other is less than $1$. So $\theta_{N-1} \le \frac{2}{3}\theta_{N-3}$ for all large $N$, and $\sum\theta_n < \infty$.

(3) Case 1: $V_n > R_{n-1}$ for infinitely many $n$. By Lemma 9.105.21, part 1, $\omega_n = R_{n-1}$ and $R_{n-1} \to \infty$. So $V_n > \omega_n$ on an infinite set on which $V_n$ is unbounded. With Theorem 9.104.7, part 1, Proposition 9.80.15, part 2, gives the claim.

Case 2: $V_n < R_{n-1}$ for all $n \ge n_0$. This says $\theta_{n-1} - \theta_n > \beta_{n+2}2^{-n-1} > 0$, so $\theta$ is strictly decreasing from $n_0$. By (H$_\theta$), $\theta_n > 0$. Also $\sum\theta_n = \lim\mu_n = \infty$. Part 2 gives infinitely many large $N$ with $\theta_{N-1} > \frac{2}{3}\theta_{N-2}$ and $\theta_{N-2} > \frac{2}{3}\theta_{N-3}$. At such $N$, with (H$_\theta$):

- $V_N + R_{N-1} > 2^N(\theta_N + \theta_{N-1}) > 2^N \cdot \frac{3}{2}\theta_{N-1} > 2^N\theta_{N-2} = 2R_{N-2}$, so (S$_N$) holds;
- in the same way $V_{N-1} + R_{N-2} > 2^{N-1} \cdot \frac{3}{2}\theta_{N-2} > 2R_{N-3}$, so (S$_{N-1}$) holds;
- $V_{N-1} + R_{N-1} > 2^{N-1}\theta_{N-1} + 2^N\theta_{N-1} > 2^N\theta_{N-2} = 2R_{N-2}$, so (K$_N$) holds.

Theorem 9.105.25 gives $a_N$ with $\nu(t_1 - a_N) > R_{N-2} \ge \kappa_L(a_N)$, and $R_{N-2} \to \infty$. Since $t_1$ is transcendental over $L$, this is Krasner approximability.

(4) By the note after Definition 9.105.19, (SR) gives $V_n < R_{n-1}$ for all $n \ge 2$. So Case 2 applies. $\square$

**Corollary 9.105.27 ($F_\pi$ at $p = 2$ is in the Krasner class).** Let $p = 2$ and $q_n = 2$, and let the choices satisfy the hypotheses of Theorem 9.105.26, part 1 or part 3.

1. $S_L$ and $A(U)$ are dense in $\hat F_\pi$ in the order $(t_1, t_2)$.
2. $F_\pi \in \mathcal{K}_1 = \mathcal{K}_i$ in the order $(t_1, t_2)$, and M($F_\pi$) holds.
3. (SEP-NG) holds at $F_\pi$.
4. $F_\pi$ is not in R_bi in either labelling, and $F_\pi$ is not in (O1-W) in the order $(t_1, t_2)$.
5. In the order $(t_2, t_1)$, $S_{L'} = L'$, $A$ is not dense, and $t_2$ is not Krasner approximable over $L'$.

Status: a result of this project, checked line by line in a separate reading, with citation and wording repairs, which we apply. Part 1 needs no outside input. Part 2 is relative to Lemma 9.100.5, through Corollary 9.100.17. Part 3 is relative to Proposition 9.102.24, so to Theorem 4.1.2 ([Kuh10]) and to Theorem 9.10.9. No part uses [KT18] or (LOC*).

This statement is not in Lean.

*Proof.* (1) Each Krasner approximant $a$ of $t_1$ over $L$ lies in $\hat F_\pi$ by Lemma 9.11.1 with $N = \hat F_\pi$. So $S_L$ has elements arbitrarily close to $t_1$. Its closure is a closed field that contains $L$ and $t_1$, so it is $\hat F_\pi$. By Theorem 9.16.2, part 2, $S_L = L \cdot A(U)$, so the closure of $A(U)$ contains $L$ and $S_L$, and $A(U)$ is dense too. This is also the first claim of Proposition 9.102.24.

(2) By Theorem 9.104.7, part 1, $t_1$ is transcendental over $L$, and by Theorem 9.105.26 it is Krasner approximable. Definition 9.78.1, part 7, gives $F_\pi \in \mathcal{K}_1 = \mathcal{K}_i$. The data $(x, t_1, t_2)$ are data of T5-R (Proposition 9.104.1, part 4). Corollary 9.100.17, part 1, gives M($F_\pi$).

(3) $F_\pi$ is an NG base with $\tau = 1$ (Theorem 9.104.7, part 5), and by part 2 it lies in the Krasner class with the order $(t_1, t_2)$. Proposition 9.102.24 gives (SEP-NG) at $F_\pi$. So $F_\pi$ does not refute (SEP-NG)$_{\tau=1}$ for $p \ge 3$ (Proposition 9.104.12) and for $p = 2$, $q_n = 2$ under the hypotheses of Theorem 9.105.26, part 1 or part 3.

(4) Definition 9.101.1, part 2, reads: "R_bi is the class of the fields $F$ of (O1-W, disc) whose data are bi-closed and for which $F$ also lies in (O1-W) for the swapped data $(x, t_2, t_1)$." A field of (O1) lies in (O1-W) for given data exactly when the first coordinate is not Krasner approximable over the closure of the base of the second (Theorem 9.11.17). In the labelling $(t_1, t_2)$, $F_\pi$ would have to lie in (O1-W, disc), and this fails, since $t_1$ is Krasner approximable over $L$. In the labelling $(t_2, t_1)$, $F_\pi$ would have to lie in (O1-W) for the swapped data, which are $(x, t_1, t_2)$, and this fails for the same reason.

(5) Theorem 9.104.8, part 1, and Corollary 9.80.16, part 2. The hypotheses of the corollary hold by Proposition 9.104.1, part 4, and Theorem 9.104.7, part 1. $\square$

This does not conflict with Theorem 9.104.8. That theorem is about the order $(t_2, t_1)$, with the base $k(x, t_1)$. Part 1 here is about the base $U = k(x, t_2)$. So for these choices $F_\pi$ is Krasner in exactly one order, at $\delta = 2$, and the exceptional tower of Theorem 9.103.19 occurs in the order $(t_2, t_1)$ only. Corollary 9.105.27 extends Proposition 9.104.12 to these choices at $p = 2$. It answers, for these choices, the sentence of Section 9.104: "For $p = 2$ we do not know whether $t_1$ is Krasner approximable over $L$, or whether $A(U)$ is dense in the order $(t_1, t_2)$."

We do not know whether $F_\pi$ lies in (O). If it does, then $F_\pi \in$ (O1-K) by Theorem 9.11.17, since $\tau(F_\pi) = 1$, $F_\pi \subseteq \operatorname{cl}(t_2)$ and $t_1$ is Krasner approximable over $L$. For CP3' this question does not matter, since M($F_\pi$) holds. Theorem 9.105.23 and Proposition 9.105.22 stay true: they only exclude roots of $g_n$ as approximants. The approximant $a = a_1 + b_0$ of Theorem 9.105.25 is not a root of $g_n$ in general.

**Proposition 9.105.28 (elementary changes of coordinates).** Keep Setting 9.80.11 with any $p$. Let $h \in K_0[X]$ have degree $e \ge 1$, and put $u = t_2 + h(t_1)$.

1. $F_\pi = K_0(t_1, u)$, and $u \notin U \cup K_0(t_1)$.
2. $t_1 \in \operatorname{cl}(u)$, and $F_\pi \subseteq \operatorname{cl}(u) \cap \operatorname{cl}(t_1)$.
3. $u \in P(L')$, and $u$ is not Krasner approximable over $L'$.
4. Put $g_n^h(T) = r_n(T) + h(T)^{Q_n} - u^{Q_n}$, and let $c_h$ be the least value of the nonzero Hasse derivatives $h^{[\ell]}(t_1)$ with $1 \le \ell \le e$. Let $n$ be so large that $(Q_1 - 1)\rho_{n+1} > -c_h$. Then the largest value of $\nu(t_1 - \xi)$ over the roots $\xi$ of $g_n^h$ is $\max_{1 \le j \le n}Q_j(\rho_{n+1} - \mu_{j-1})$, as for $g_n$, and the number of roots of this value is the same as for $g_n$.
5. Let $p = 2$, $q_n = 2$ and (SR). For each $n \ge 2$ with $\rho_{n+1} > -c_h$, each root $\xi$ of $g_n^h$ has another root $\xi'$ with $\nu(\xi - \xi') \ge \nu(t_1 - \xi)$.

Status: a result of this project, checked line by line in a separate reading, with two repairs, which we apply; it needs no outside input.

This statement is not in Lean.

*Proof.* (1) $u - t_2 \in K_0(t_1)$, so $K_0(t_1, u) = F_\pi$. The elements $t_1$ and $t_2$ are algebraically independent over $K_0$ (Proposition 9.104.1, part 4). If $u \in K_0(t_1)$, then $t_2 \in K_0(t_1)$. If $u \in U$, then $h(t_1) \in U$, and $t_1$ is algebraic over $U$. Both are false.

(2) Put $y_n = a_n + h(t_1)$. Then $y_n^{Q_n} = r_n(t_1) + h(t_1)^{Q_n}$, with $r_n + h^{Q_n} \in K_0[T]$ of degree $eQ_n$ and leading coefficient $b^{Q_n}$, where $b$ is the leading coefficient of $h$. Also $\nu(u - y_n) = \nu(t_2 - a_n) = \rho_{n+1}$. Lemma 9.80.8 with its pair equal to $(t_1, u)$ applies, since $(\rho_{n+1} - \nu(b))/e \to \infty$. So $t_1 \in \operatorname{cl}(u)$, and $t_2 = u - h(t_1) \in \operatorname{cl}(u)$. Proposition 9.80.12, part 3, gives $F_\pi \subseteq \operatorname{cl}(t_1)$.

(3) $h(t_1) \in L'$, and $t_2 \in P(L')$ (Proposition 9.80.12, part 1). So $u \in P(L')$. Also $u \notin L'$, since $t_2$ is transcendental over $L'$ (Proposition 9.104.1, part 4). Let $a$ be separable algebraic over $L'$ with $\nu(u - a) > \kappa_{L'}(a)$. Lemma 9.11.1 with $N = P(L')$, which is complete (Lemma 9.80.2, part 1), gives $a \in P(L')$. Lemma 9.80.3 gives $a \in L'$. Since $L'$ is closed and $u \notin L'$, these $\nu(u - a)$ are bounded by $\operatorname{dist}(u, L') < \infty$.

(4) Write $h(t_1 + \eta) = \sum_\ell h^{[\ell]}(t_1)\eta^\ell$. Then $g_n^h(t_1 + \eta) = \Lambda_n(\eta) - w_n' + \sum_{\ell=1}^eh^{[\ell]}(t_1)^{Q_n}\eta^{\ell Q_n}$, where $w_n' = (u - y_n)^{Q_n}$ has the value $Q_n\rho_{n+1}$. The new degrees $\ell Q_n$ exceed all degrees of $\Lambda_n$. A new point of degree $\ell Q_n$ gives the value at most $(\rho_{n+1} - c_h)/\ell$. If $\rho_{n+1} - c_h \ge 0$, this is at most $\rho_{n+1} - c_h < Q_1\rho_{n+1}$, by the choice of $n$. If $\rho_{n+1} - c_h < 0$, it is negative, and $Q_1\rho_{n+1} > 0$. In both cases it is less than the old value at $j = 1$. So the maximum is attained only at old points, with the same value and the same largest degree.

(5) Part 4, with $Q_1 = 2$, and Proposition 9.105.22, part 1, give at least two roots of the largest value. The argument of Proposition 9.105.22, part 1, applies. $\square$

So an elementary change $u = t_2 + h(t_1)$ keeps the pair bi-closed. In the order $(u, t_1)$ it gives a weak element by part 3. In the slow regime it gives no new root of a relation polynomial as an approximant, since a fixed $h$ adds only Newton points of degree at least $Q_n$, and the decision falls at degrees $1$ and $2$.

**Remark 9.105.29 (why Proposition 9.80.15, part 3, fails at $p = 2$).** The proof of Proposition 9.80.15, part 3, uses $(2^k - 1)/(p^k - 1) \le 1/(p - 1) \le 1/2$. At $p = 2$ this quotient is $1$, and the bound $\Psi_n \le \Psi_{n-1} + C(2/p)^n$ gives nothing. The failure is real. Under (H$_\theta$), $\omega_n = R_{n-1}$ (Lemma 9.105.21, part 1), and under (SR), $V_n < R_{n-1} = \omega_n$ for every $n \ge 2$ (Proposition 9.105.22, part 1). So for the family of Lemma 9.105.20 the test of Proposition 9.80.15, part 1, fails at every $n \ge 2$, and the closest roots of $g_n$ form one orbit with no Krasner approximant (Theorem 9.105.23). Theorem 9.105.25 replaces these roots by the symmetric function $u_N$, which generates the fixed field of a Galois layer, and recovers $t_1$ inside $L(u_N)$ above that layer.


### Part E. Artin-Schreier designs

Corollary 9.105.12 shows that a useful sufficient condition must describe a class of constructions. In this part we build $t_1$ from a tower of Artin-Schreier extensions of $L$. For this class the spectrum, the fixed fields $M_D$ and the distances from $t_1$ to them are explicit. These facts hold at every deficit. Parts F and G then use the deficit.

**Definition 9.105.30 (Artin-Schreier designs).** Let $t_2 \in \mathbb{M}$ be transcendental over $K_0$ with $t_2 \notin \operatorname{cl}(\emptyset)$, and let $U = K_0(t_2)$ be immediate over $K_0$. Let $L$ be the closure of $U$ in $\mathbb{M}$, and put $y = (x, t_2)$ and $\wp(L) = \{b^p - b : b \in L\}$. An *Artin-Schreier design* over $L$ consists of the following choices.

1. (AS1) Elements $a_n \in L$ for $n \ge 1$ whose classes in $L/\wp(L)$ are linearly independent over $\mathbb{F}_p$, and roots $\theta_n \in L^{sep}$ of $Y^p - Y - a_n$. Put $B_0 = L$, $B_N = L(\theta_1, \dots, \theta_N)$ and $B_\infty = \bigcup_NB_N$.
2. (AS2) The extension $B_N/L$ is immediate for each $N$.
3. (AS3) Elements $c_n \in L^\times$ such that $w_n = \nu(c_n)$ increases strictly, $w_n \to \infty$, and $\nu(c_n\theta_n) \to \infty$.

Put $t_1 = \sum_{n \ge 1}c_n\theta_n$ and $F = K_0(t_1, t_2)$. For $n > N \ge 0$ put $d_{n,N} = \operatorname{dist}(\theta_n, B_N)$, the *depth* of $\theta_n$ over $B_N$, and put $\varepsilon_n = d_{n,0}$. Put $w_0 = -\infty$.

Status: a definition of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

The terms of the series lie in $L^{sep}$, and their values tend to $\infty$. So $t_1 \in C_L$, and we use the Galois setting with $B = L$ and $t = t_1$. By Artin-Schreier theory, (AS1) gives $\operatorname{Gal}(B_N/L) \cong \mathbb{F}_p^N$. Each $\sigma \in G_L$ acts by $\sigma\theta_n = \theta_n + i_n(\sigma)$ with $i_n(\sigma) \in \mathbb{F}_p$, and every vector $(i_1(\sigma), \dots, i_N(\sigma))$ occurs. Each $B_N$ is finite over the complete field $L$, so it is complete and henselian [EP]. Lemma 9.101.3 holds for this $L$, since its proof uses the data of T5-R only through $t_2 \notin \operatorname{cl}(\emptyset)$. So $y$ is a $p$-basis of $L$. Since $B_N/L$ is finite and separable, $B_N = B_N^p(L) = B_N^p(L^p(y)) = B_N^p(y)$ and $[B_N : B_N^p] = [L : L^p] = p^{m+1}$. So $y$ is a $p$-basis of $B_N$. A shift of $\theta_n$ by an element of $L$ changes $a_n$ only inside its class modulo $\wp(L)$, and it changes no depth.

**Lemma 9.105.31 (basic facts of a design).** Take an Artin-Schreier design over $L$.

1. For $\sigma \in G_L$, $\hat\sigma t_1 - t_1 = \sum_ni_n(\sigma)c_n$. So $d(\sigma) = w_{n_0}$ with $n_0 = \min\{n : i_n(\sigma) \ne 0\}$, and $d(\sigma) = \infty$ if there is no such $n$. Hence $\operatorname{Sp}^*_L(t_1) = \{w_n : n \ge 1\}$.
2. For $D \in (w_N, w_{N+1}]$, $H_D = G_{B_N}$ and $M_D = B_N$. So $[M_D : L] = p^N$.
3. $t_1$ is transcendental over $L$.
4. $\hat F$ is the closure of $L(t_1)$, and it is also the closure of $B_\infty$. The field $F$ is immediate over $K_0$, $F \subseteq \operatorname{cl}(t_2)$, $\hat F = \hat F^p(y)$, and $t_1 \in \hat F^p(x, t_2)$.
5. $\delta(F) \in \{1, 2\}$. Also $\delta(F) = 1$ if and only if $y$ is $p$-independent in $\hat F$, and $\delta(F) = 2$ if and only if $t_2 \in \hat F^p(x)$.
6. If $\lambda_2 = \sup\nu(t_2 - K_0(t_1)) < \infty$, then $(x, t_1, t_2)$ are data of T5-R, and $\partial_1$ is not continuous.
7. If $\sup_n(w_{n+1} - w_n) < \infty$, then $F$ does not satisfy (ADD), and the two variants after Corollary 9.105.17 also fail.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* (1) The partial sums $\sum_{n \le N}c_n\theta_n$ tend to $t_1$, and $\hat\sigma$ is continuous. So $\hat\sigma t_1 = \sum_nc_n(\theta_n + i_n(\sigma))$. The nonzero terms $i_n(\sigma)c_n$ have the distinct values $w_n$, since $i_n(\sigma) \in \mathbb{F}_p^\times$ is a unit. So the sum has the least of these values, $w_{n_0}$. Each $n_0$ occurs, because $G_L$ maps onto $\operatorname{Gal}(B_{n_0}/L)$.

(2) By part 1, $d(\sigma) \ge D$ if and only if $i_1(\sigma) = \cdots = i_N(\sigma) = 0$, that is, $\sigma$ fixes $B_N$. Galois theory gives $M_D = B_N$.

(3) If $t_1$ were algebraic over $L$, then $\hat\sigma t_1 = \sigma t_1$ would run through the finitely many roots of its minimal polynomial. So $d$ would take finitely many values. Part 1 gives infinitely many.

(4) The field $\hat F$ is closed and contains $U$, so it contains $L$. So the closure $N_1$ of $L(t_1)$ lies in $\hat F$. Since $F \subseteq L(t_1)$, $\hat F = N_1$. The partial sums lie in $B_\infty$, so $N_1$ lies in the closure of $B_\infty$. Conversely, $N_1$ is closed, $L \subseteq N_1 \subseteq C_L$ and $t_1 \in N_1$. Lemma 9.105.5 and part 2 give $B_N \subseteq N_1$ for each $N$. The extension $U/K_0$ is immediate, completion keeps the value group and the residue field, and $B_\infty/L$ is immediate by (AS2). So the closure of $B_\infty$ is immediate over $K_0$, and so is $F$. As in the proof of Proposition 9.105.6, part 1, $C_L = \operatorname{cl}(t_2)$, so $F \subseteq \operatorname{cl}(t_2)$. Next, $B_N = B_N^p(y) \subseteq \hat F^p(y)$. The field $\hat F^p(y)$ is finite over the complete field $\hat F^p$, so it is closed. So it contains the closure of $B_\infty$, which is $\hat F$. Hence $\hat F = \hat F^p(y)$ and $t_1 \in \hat F^p(x, t_2)$.

(5) By part 3, $t_1$ and $t_2$ are algebraically independent over $K_0$, so $\operatorname{trdeg}_kF = m + 2$ and Definition 9.78.1 applies. By part 4, $\hat F = \hat F^p(y)$, so $[\hat F : \hat F^p] \le p^{m+1}$. The field $\hat F$ has the value group $\Gamma$, so $x$ is $p$-independent in $\hat F$ (Lemma 9.8.19). If $y$ is $p$-independent in $\hat F$, then $[\hat F : \hat F^p] = p^{m+1}$ and $\delta(F) = 1$. Otherwise $t_2 \in \hat F^p(x)$, so $\hat F = \hat F^p(x)$, $[\hat F : \hat F^p] = p^m$, and $\delta(F) = 2$.

(6) We check Definition 9.1.1. The element $t_1$ is transcendental over $K_0$ by part 3. The fields $K_0(t_1)$ and $F$ are immediate over $K_0$ by part 4. The element $t_2$ is transcendental over $K_0(t_1)$, since $t_1$ is transcendental over $L \ni t_2$. The valuation has rank one. The extra condition of T5-R is $\lambda_2 < \infty$. By part 4, $t_1 \in \hat F^p(x, t_2)$, so Lemma 9.11.11, part 1, says that $\partial_1$ is not continuous.

(7) Let $\Phi$ and $D_1$ give (ADD), and choose $N_0$ with $w_{N_0} \ge D_1$. For each $n \ge N_0$ there is $\sigma \in G_L$ with $i_n(\sigma) = 1$ and $i_j(\sigma) = 0$ for $j < n$. By part 1, $d(\sigma) = w_n \ge D_1$, so $\hat\sigma t_1 - t_1$ is a nonzero zero of $\Phi$ of value $w_n$. Lemma 9.105.14, part 1, gives $\{w_n : n \ge N_0\} \subseteq \mathcal{B}(\Phi)$. These zeros have distinct values, so $\Phi$ has infinitely many zeros, and by Lemma 9.105.14, part 4, infinitely many $a_j$ are nonzero. Put $G = \sup_n(w_{n+1} - w_n)$. Lemma 9.105.14, part 3, gives consecutive points $b_i < b_{i+1}$ of $\mathcal{B}(\Phi)$ with $b_i > w_{N_0}$ and $b_{i+1} - b_i > G$. Let $n$ be the largest index with $w_n \le b_i$. Then $n \ge N_0$, $w_{n+1} > b_i$ and $w_{n+1} \in \mathcal{B}(\Phi)$, so $w_{n+1} \ge b_{i+1}$. So $w_{n+1} - w_n \ge b_{i+1} - b_i > G$. This is false. The first variant is (ADD) for $P_W \circ \Phi$. In the second variant, $d(\sigma) \in \mathcal{B}(\Phi)$ for each $\sigma \in H_{D_1}$ with $d(\sigma) < \infty$. If only finitely many $a_j$ are nonzero, then $\ell_\Phi$ is the minimum of finitely many affine functions, so $\mathcal{B}(\Phi)$ is finite, and it cannot contain the infinite set $\{w_n : n \ge N_0\}$. Otherwise the argument above applies. $\square$

So a design with bounded gaps is outside the reach of Theorem 9.105.16. By Theorem 9.105.11, part 1, a design with $\delta(F) = 1$ and a weak $t_1$ has bounded gaps from some point on. So Part C says nothing about such a design, and Parts F and G need a new argument.

**Lemma 9.105.32 (distance rules).** Let $E \subseteq \mathbb{M}$ be a subfield, and let $X, Z \in \mathbb{M}$.

1. $\operatorname{dist}(X + b, E) = \operatorname{dist}(X, E)$ for $b \in E$, and $\operatorname{dist}(cX, E) = \nu(c) + \operatorname{dist}(X, E)$ for $c \in E^\times$.
2. If $\operatorname{dist}(X, E) < \operatorname{dist}(Z, E)$, then $\operatorname{dist}(X + Z, E) = \operatorname{dist}(X, E)$.
3. Let $E$ be henselian, $a \in E$, and let $\theta \notin E$ be a root of $Y^p - Y - a$. Then $\operatorname{dist}(\theta, E) \le 0$. If $E$ is also complete, then $\operatorname{dist}(\theta, E) < \infty$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* (1) The maps $b' \mapsto b' + b$ and $b' \mapsto cb'$ are bijections of $E$.

(2) Let $d_X$ and $d_Z$ be the two distances. For $b', b'' \in E$, $\nu(X + Z - b' - b'') \ge \min(\nu(X - b'), \nu(Z - b''))$. So the distance of $X + Z$ is at least $d_X$. Suppose $\nu(X + Z - b) > d_X$ for some $b \in E$. Choose $b'' \in E$ with $\nu(Z - b'') > d_X$. Then $\nu(X - (b - b'')) > d_X$, which is false.

(3) Suppose $\nu(\theta - b) > 0$ for some $b \in E$, and put $u = \theta - b$. Then $u^p - u = a' := a - b^p + b \in E$, and $\nu(a') = \nu(u) > 0$. The reduction of $Y^p - Y - a'$ is $Y^p - Y$, and $0$ is a simple root of it. Hensel's lemma gives a root $u' \in E$ with $\nu(u') > 0$. The roots of $Y^p - Y - a'$ are $u' + i$ with $i \in \mathbb{F}_p$, and only $u'$ has a positive value. So $u = u' \in E$ and $\theta \in E$. This is false. If $E$ is complete and the distance is $\infty$, then $\theta$ lies in the closure of $E$, which is $E$. $\square$

**Theorem 9.105.33 (the distance from $t_1$ to the tower).** Take an Artin-Schreier design over $L$.

1. For $n > N \ge 0$, $-\infty < \varepsilon_n \le d_{n,N} \le 0$, and $w_n + d_{n,N} \to \infty$ as $n \to \infty$. Also
$$\inf_{n > N}(w_n + d_{n,N}) \le \operatorname{dist}(t_1, B_N) \le w_{N+1}.$$
2. $t_1$ is Krasner approximable over $L$ if and only if $\operatorname{dist}(t_1, B_N) > w_N$ for infinitely many $N$.
3. If $\inf_{n > N}(w_n + d_{n,N}) > w_N$ for infinitely many $N$, then $t_1$ is Krasner approximable over $L$.
4. If $\operatorname{dist}(t_1, B_N) \le w_N$, then some $n > N$ has $w_n - w_N \le -d_{n,N} \le -\varepsilon_n$.
5. Let $E \ge 0$ satisfy $\varepsilon_n \ge -E$ for all large $n$, and let $w_{N+1} - w_N > E$ for infinitely many $N$. Then $t_1$ is Krasner approximable over $L$. In particular this holds if $\varepsilon_n = 0$ for all large $n$.
6. Assume (W2): $d_{n,N} \ge d_{N+1,N}$ for all large $N$ and all $n \ge N + 2$. Then $\operatorname{dist}(t_1, B_N) = w_{N+1} + d_{N+1,N}$ for all large $N$. So $t_1$ is weak over $L$ if and only if $w_{N+1} - w_N \le |d_{N+1,N}|$ for all large $N$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* (1) For $n > N$, $\theta_n \notin B_N$ by (AS1), and $B_N$ is complete and henselian. Lemma 9.105.32, part 3, gives $d_{n,N} \le 0$ and $d_{n,N} < \infty$. Also $\varepsilon_n \ge \nu(\theta_n) > -\infty$, and $L \subseteq B_N$ gives $\varepsilon_n \le d_{n,N}$. Next, $w_n + d_{n,N} \ge w_n + \varepsilon_n \ge \nu(c_n\theta_n) \to \infty$. Lower bound: let $\eta > 0$. For $n > N$ choose $b_n \in B_N$ with $\nu(\theta_n - b_n) \ge d_{n,N} - \eta$, and take $b_n = 0$ when $\nu(\theta_n) \ge d_{n,N} - \eta$. Then $\nu(c_n(\theta_n - b_n)) \ge w_n + d_{n,N} - \eta \to \infty$ and $\nu(c_n\theta_n) \to \infty$, so $\nu(c_nb_n) \to \infty$. The field $B_N$ is complete, so $a = \sum_{n \le N}c_n\theta_n + \sum_{n > N}c_nb_n \in B_N$, and $\nu(t_1 - a) \ge \inf_{n > N}(w_n + d_{n,N}) - \eta$. Let $\eta \to 0$. Upper bound: by Lemma 9.105.31, part 2, $\operatorname{Gal}(L^{sep}/B_N) = H_{w_{N+1}}$, and it contains some $\rho$ with $i_{N+1}(\rho) = 1$, so with $d(\rho) = w_{N+1}$. Corollary 9.105.3, part 2, gives $\operatorname{dist}(t_1, B_N) \le w_{N+1}$.

(2) By Lemma 9.105.31, parts 1 to 3, Corollary 9.105.3, part 3, applies with $R_N = w_N$ and $M_N = B_N$. It says that $t_1$ is Krasner approximable if and only if infinitely many $N$ have some $a \in B_N$ with $\nu(t_1 - a) > w_N$.

(3) Part 1 and part 2.

(4) Suppose each $n > N$ has $w_n + d_{n,N} > w_N$. Since $w_n + d_{n,N} \to \infty$, the infimum over $n > N$ is a minimum of finitely many of these terms. So it exceeds $w_N$, and part 1 gives $\operatorname{dist}(t_1, B_N) > w_N$. The second inequality is $\varepsilon_n \le d_{n,N}$.

(5) For large $N$ and $n > N$, $w_n + d_{n,N} \ge w_n - E \ge w_{N+1} - E$. If $w_{N+1} - w_N > E$, the infimum exceeds $w_N$. Apply part 3. For $E = 0$ each $N$ qualifies, since the $w_n$ increase strictly.

(6) Put $T = \sum_{n \ge N+2}c_n\theta_n$. By Lemma 9.105.32, part 1, $\operatorname{dist}(c_{N+1}\theta_{N+1}, B_N) = w_{N+1} + d_{N+1,N}$. The proof of the lower bound in part 1, applied to $T$, gives $\operatorname{dist}(T, B_N) \ge \inf_{n \ge N+2}(w_n + d_{n,N}) \ge w_{N+2} + d_{N+1,N} > w_{N+1} + d_{N+1,N}$. Lemma 9.105.32, parts 1 and 2, give $\operatorname{dist}(t_1, B_N) = w_{N+1} + d_{N+1,N}$. Part 2 gives the rest. $\square$

Theorem 9.105.33 does not use the deficit. So weakness needs dependent defect: at each large level some new root has depth at least the distance to the next spectral value. Under (W2) this is also enough. For example, let $d_{n,N} = -\Delta$ for all $n > N \ge N_0$, with a real $\Delta > 0$. Then (W2) holds, and $t_1$ is weak if and only if $w_{N+1} - w_N \le \Delta$ for all large $N$. We do not know whether a tower with these depths exists over some $L$ with $\delta(F) = 1$. Theorem 9.105.42 shows that it gives $\delta(F) = 2$.

For a complete subfield $E \subseteq \mathbb{M}$ with $E = E^p(y)$ and $y$ $p$-independent in $E$, let $\pi_E : E^{1/p} \to E$ be the coefficient of the monomial $1$ in the basis $\{y^{e/p}\}$ of $E^{1/p}$ over $E$. Let $C(E) \ge 0$ be the least constant with $\nu(\pi_E(z)) \ge \nu(z) - C(E)$ for all $z \in E^{1/p}$. It is finite by Step 1 of the proof of Theorem 9.105.8, and the set of admissible constants is closed, so the least one exists. Each $B_N$ qualifies, by the remark after Definition 9.105.30.

**Lemma 9.105.34 (the depth lemma).** Let $N \subseteq \mathbb{M}$ be closed with $N = N^p(y)$, let $y$ be $p$-independent in $N$, and let $C$ be a constant for $\pi = \pi_N$. Let $B' \subseteq N$ be a complete subfield with $B' = B'^p(y)$. Let $a \in B'$, and let $\theta \in N \setminus B'$ be a root of $Y^p - Y - a$. Then
$$-\frac{pC}{p - 1} \le \operatorname{dist}(\theta, B') \le 0.$$

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* The field $B'$ is complete, so it is henselian, and Lemma 9.105.32, part 3, gives the upper bound and $\operatorname{dist}(\theta, B') < \infty$. As in Step 2 of the proof of Theorem 9.105.8, the $y^{e/p}$ form a basis of $B'^{1/p}$ over $B'$, since $y$ is $p$-independent over $B'^p \subseteq N^p$. So $\pi(B'^{1/p}) \subseteq B'$. Let $b \in B'$, and put $u = \theta - b$. In characteristic $p$, $\theta^{1/p} = (\theta^p - a)^{1/p} = \theta - a^{1/p}$. So $u^{1/p} = \theta - a^{1/p} - b^{1/p}$. The map $\pi$ is $N$-linear and $\pi(\theta) = \theta$, so $\pi(u^{1/p}) = \theta - b''$ with $b'' = \pi(a^{1/p} + b^{1/p}) \in B'$. Hence
$$\operatorname{dist}(\theta, B') \ge \nu(\theta - b'') \ge \nu(u^{1/p}) - C = \frac{\nu(\theta - b)}{p} - C.$$
Put $e = \operatorname{dist}(\theta, B')$. The supremum over $b$ gives $e \ge e/p - C$. So $e(1 - 1/p) \ge -C$. $\square$

This is the case $t = \theta$ of the mechanism of Theorem 9.105.8, for a root whose Galois displacements are units.

**Proposition 9.105.35 (the projection constants of the tower).** Take an Artin-Schreier design over $L$.

1. For $0 \le N' < n \le N$, $C(B_N) \ge \frac{p-1}{p}|d_{n,N'}|$.
2. If $y$ is $p$-independent in $\hat F$, then $C(\hat F) = \sup_NC(B_N)$.
3. $\delta(F) = 1$ if and only if $\sup_NC(B_N) < \infty$.
4. If $\sup\{|d_{n,N}| : n > N \ge 0\} = \infty$, then $\delta(F) = 2$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond the equivalence of norms [BGR, Section 2.3.3].

This statement is not in Lean.

*Proof.* (1) Lemma 9.105.34 with $N = B_N$, $B' = B_{N'}$ and $\theta = \theta_n \in B_N \setminus B_{N'}$.

(2) and (3). Let $y$ be $p$-independent in $\hat F$. By Lemma 9.105.31, part 4, $\hat F = \hat F^p(y)$. For $z \in B_N^{1/p}$ the expansion in the $y^{e/p}$ over $B_N$ is also its expansion over $\hat F$. So $\pi_{\hat F}$ restricts to $\pi_{B_N}$, and $C(B_N) \le C(\hat F) < \infty$. Conversely, let $C_* = \sup_NC(B_N) < \infty$. The maps $\pi_{B_N}$ are compatible, for the same reason. So they define an additive map $\pi_\infty$ on $B_\infty^{1/p} = \bigcup_NB_N^{1/p}$ with $\nu(\pi_\infty(z)) \ge \nu(z) - C_*$. We claim that $y$ is $p$-independent in $\hat F$. Let $\sum_ef_ey^{e/p} = 0$ with $f_e \in \hat F$. Choose $f_{e,k} \in B_\infty$ with $f_{e,k} \to f_e$ as $k \to \infty$, and put $z_k = \sum_ef_{e,k}y^{e/p}$. Then $z_k \to 0$. Fix $e'$. Then $y^{-e'/p}z_k = \sum_ef_{e,k}y^{(e - e')/p}$, and $y^{(e - e')/p}$ is a basis monomial times an integer power of $y$. It is the monomial $1$ times a unit power only for $e = e'$. So $\pi_\infty(y^{-e'/p}z_k) = f_{e',k}$, and $\nu(f_{e',k}) \ge \nu(z_k) - \nu(y^{e'/p}) - C_* \to \infty$. So $f_{e'} = 0$, which proves the claim. Then the first case gives $C(B_N) \le C(\hat F)$, so $C_* \le C(\hat F)$. The maps $\pi_{\hat F}$ and $\pi_\infty$ agree on the dense subset $B_\infty^{1/p}$ of $\hat F^{1/p}$, and both are continuous. So the bound with $C_*$ passes to limits, and $C(\hat F) \le C_*$. This proves part 2, and it shows that $\sup_NC(B_N) < \infty$ if and only if $y$ is $p$-independent in $\hat F$. Lemma 9.105.31, part 5, gives part 3.

(4) Part 1 gives $\sup_NC(B_N) = \infty$. Part 3 and Lemma 9.105.31, part 5, give $\delta(F) = 2$. $\square$

So in a design the conditions (G2) for $(\hat F, y)$, $\delta(F) = 1$, and $\sup_NC(B_N) < \infty$ are the same. Part 4 does not apply to a tower of bounded depth. Theorem 9.105.42 goes further: it gives $\delta(F) = 2$ whenever the depths of the successive steps have an infinite sum.

**Lemma 9.105.36 (dependent defect gives inseparable defect).** Let $E \subseteq \mathbb{M}$ be complete, let $a \in E$, let $\theta \notin E$ be a root of $Y^p - Y - a$, and let $e = \operatorname{dist}(\theta, E) < 0$. Shift $\theta$ by some $b_0 \in E$ with $\nu(\theta - b_0) > pe$, and change $a$ to match. Then $\nu(a^{1/p} - b) = \nu(\theta - b)$ for every $b \in E$, and $\operatorname{dist}(a^{1/p}, E) = e$. So $E(a^{1/p})/E$ is purely inseparable of degree $p$ with the same distance. If $E(\theta)/E$ is immediate, then $E(a^{1/p})/E$ is immediate.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond the fundamental equality for henselian fields [EP].

This statement is not in Lean.

*Proof.* Such a $b_0$ exists, since $e > pe$. After the shift, $\nu(\theta) > pe$, so $\nu(\theta^{1/p}) > e$. Also $a^{1/p} = \theta - \theta^{1/p}$. For $b \in E$, $\nu(\theta - b) \le e < \nu(\theta^{1/p})$, so $\nu(a^{1/p} - b) = \nu(\theta - b)$. The suprema agree, so $\operatorname{dist}(a^{1/p}, E) = e < \infty$, and $a^{1/p} \notin E$. Let $E(\theta)/E$ be immediate. Then $\theta$ has no best approximation in $E$. Indeed, if $b$ were one, with $\gamma = \nu(\theta - b)$, choose $c \in E$ with $\nu(c) = \gamma$ and $r \in E$ with the residue of $(\theta - b)/c$. Then $\nu(\theta - b - cr) > \gamma$. Since the values agree, $a^{1/p}$ has no best approximation in $E$ either. Suppose $E(a^{1/p})/E$ is not immediate. The field $E$ is henselian and the degree $p$ is prime. So the fundamental equality [EP] gives ramification index $p$ or residue degree $p$, and the extension is defectless. Then it has a valuation basis that contains $1$, and the coefficient of $1$ in $a^{1/p}$ is a best approximation of $a^{1/p}$ in $E$. This is false. $\square$

So each dependent step of a design gives, in $B_N^{1/p}$, an immediate purely inseparable extension of the same depth. Part F measures these steps with one quantity attached to $t_2$.

### Part F. The budget of the defect direction

At $\delta = 1$ the extension $\hat F^{1/p}/\hat F$ has one direction that the value group does not see: the direction of $t_2^{1/p}$. In this part we measure how well a field knows this direction. The measure is one real number per field. It grows along a tower, and each dependent Artin-Schreier step raises it by a fixed part of its depth.

**Definition 9.105.37 (admissible fields and the budget).** Keep $K_0$, $t_2 \notin \operatorname{cl}(\emptyset)$, $U = K_0(t_2)$ immediate over $K_0$, $L$ and $y = (x, t_2)$ as in Definition 9.105.30. Put $\varpi = t_2^{1/p} \in \mathbb{M}$ and $x^{1/p} = (x_1^{1/p}, \dots, x_m^{1/p})$. A subfield $B \subseteq \mathbb{M}$ is *admissible* if it is complete, its value group is $\Gamma$, its residue field is $k$, and $y$ is a $p$-basis of $B$. For an admissible $B$ put $B^\sharp = B(x^{1/p})$ and $\chi(B) = \operatorname{dist}(\varpi, B^\sharp)$. We call $\chi(B)$ the *budget* of $B$.

Status: a definition of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

The field $L$ is admissible, by the paragraph after Definition 9.105.30. Let $B$ be admissible, and let $B'/B$ be finite, separable and immediate. Then $B'$ is complete, $B' = B'^p(B) = B'^p(y)$, and $[B' : B'^p] = [B : B^p] = p^{m+1}$. So $B'$ is admissible. In particular each $B_N$ of a design is admissible, and so is each field between $B_{N'}$ and $B_N$ that is generated by some $\theta_n$.

**Lemma 9.105.38 (the budget).** Let $B$ be admissible.

1. The $p^m$ elements $x^{e/p}$ with $e \in \{0, \dots, p-1\}^m$ form a valuation basis of $B^\sharp$ over $B$: for $c_e \in B$, $\nu(\sum_ec_ex^{e/p}) = \min_e\nu(c_ex^{e/p})$. The values $\nu(x^{e/p})$ for distinct $e$ lie in distinct cosets of $\Gamma$ in $\frac1p\Gamma$. The field $B^\sharp$ is complete, with value group $\frac1p\Gamma$ and residue field $k$.
2. $B^{1/p} = \bigoplus_{j < p}B^\sharp\varpi^j$. So $[B^{1/p} : B^\sharp] = p$, and $B^{1/p}/B^\sharp$ is immediate.
3. $\chi(B) < \infty$, and no $b \in B^\sharp$ has $\nu(\varpi - b) = \chi(B)$.
4. $\chi(B) = \frac1p\operatorname{dist}(t_2, B^p(x))$. If $B \subseteq B''$ are admissible, then $\chi(B) \le \chi(B'')$.
5. Let $D_B$ be the derivation of $B$ that vanishes on $B^p(x)$ and has $D_Bt_2 = 1$. Let $C^{\mathrm{der}}(B)$ be the least $C$ with $\nu(D_Bs) \ge \nu(s) - C$ for all $s \in B$, or $\infty$ if there is none. Then $C^{\mathrm{der}}(B) \ge p\chi(B)$. Also $C(B) \ge \chi(B) - \nu(t_2)/p$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* (1) $\nu(x^{e/p}) = \sum_ie_i\nu(x_i)/p$. The $\nu(x_i)$ form a $\mathbb{Z}$-basis of $\Gamma$, so two distinct $e$ give distinct cosets. Since $\nu(B^\times) = \Gamma$, the nonzero terms $c_ex^{e/p}$ have distinct values, and the minimum is attained once. So the family is linearly independent over $B$. It spans $B[x^{1/p}] = B^\sharp$, so it is a basis. The field $B^\sharp$ is finite over the complete field $B$, so it is complete. The value group and the residue field follow from the valuation basis.

(2) The family $y$ is a $p$-basis of $B$, so $B^{1/p} = \bigoplus_eBy^{e/p}$ over $e \in \{0, \dots, p-1\}^{m+1}$. Group the monomials by the exponent of $\varpi$. The value group of $B^{1/p}$ is $\frac1p\Gamma$, and its residue field is $k^{1/p} = k$. These are the value group and the residue field of $B^\sharp$.

(3) By part 2, $\varpi \notin B^\sharp$, and $B^\sharp$ is closed. So $\chi(B) < \infty$. Suppose $\nu(\varpi - b) = \chi(B)$ with $b \in B^\sharp$. This value lies in $\frac1p\Gamma = \nu(B^{\sharp\times})$. Take $c \in B^\sharp$ with $\nu(c) = \chi(B)$, and $r \in B^\sharp$ whose residue is the residue of $(\varpi - b)/c$. Then $\nu(\varpi - b - cr) > \chi(B)$. This is false.

(4) The map $z \mapsto z^p$ is injective on $\mathbb{M}$ with $\nu(z^p) = p\nu(z)$. It maps $B^\sharp$ onto $B^p(x)$ and $\varpi$ to $t_2$. If $B \subseteq B''$, then $B^\sharp \subseteq B''^\sharp$.

(5) $D_B$ exists, since $B = \bigoplus_{j < p}B^p(x)t_2^j$. Let $b \in B^\sharp$, and put $s = t_2 - b^p$. Then $b^p \in B^p(x)$, so $s \in B$ and $D_Bs = 1$. So $0 \ge \nu(s) - C^{\mathrm{der}}(B) = p\nu(\varpi - b) - C^{\mathrm{der}}(B)$. Take the supremum over $b$. For $C(B)$, put $u = \varpi^{p-1}(\varpi - b) = t_2 - b\varpi^{p-1} \in B^{1/p}$. Expand $b$ in the basis of part 1. Each monomial of $b\varpi^{p-1}$ has the exponent $p - 1 \ne 0$ at $\varpi$. So the coefficient of the monomial $1$ is $\pi_B(u) = t_2$, and $C(B) \ge \nu(u) - \nu(t_2) = \nu(\varpi - b) - \nu(t_2)/p$. Take the supremum over $b$. $\square$

**Proposition 9.105.39 (the deficit and the budget in a design).** Take an Artin-Schreier design over $L$, and put $\chi_\infty = \operatorname{dist}(\varpi, \hat F(x^{1/p}))$. Then $\chi_\infty = \sup_N\chi(B_N)$, and $\delta(F) = 1$ if and only if $\chi_\infty < \infty$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* The field $\hat F$ has the value group $\Gamma$ (Lemma 9.105.31, part 4). The proof of Lemma 9.105.38, part 1, uses only this, so $\hat F(x^{1/p}) = \bigoplus_e\hat Fx^{e/p}$ with a valuation basis. The field $B_\infty$ is dense in $\hat F$ (Lemma 9.105.31, part 4). Approximate each coefficient. So $\bigcup_NB_N^\sharp$ is dense in $\hat F(x^{1/p})$. The distance to a set equals the distance to its closure, so $\chi_\infty = \sup_N\chi(B_N)$. The field $\hat F(x^{1/p})$ is complete. So $\chi_\infty < \infty$ if and only if $\varpi \notin \hat F(x^{1/p})$, that is, $t_2 \notin \hat F^p(x)$. Lemma 9.105.31, part 5, says that this is $\delta(F) = 1$. $\square$

At $\delta = 2$, $[\hat F : \hat F^p] = p^m = (\frac1p\Gamma : \Gamma)$, so $\hat F^{1/p}/\hat F$ has no defect. At $\delta = 1$ it has defect $p$. So $\chi_\infty = \infty$ says that the limit field has no inseparable defect. When $\delta(F) = 1$, $\hat F$ is admissible and $\chi_\infty = \chi(\hat F)$.

**Lemma 9.105.40 (polynomials of degree less than $p$ in $\varpi$).** Let $B$ be admissible, and put $\chi = \chi(B)$. Choose $b_\rho \in B^\sharp$ for $\rho = 1, 2, \dots$ such that $\gamma_\rho = \nu(\varpi - b_\rho)$ increases strictly to $\chi$. This is possible by Lemma 9.105.38, part 3.

1. Let $q \in B^\sharp[X]$ be nonconstant with $\deg q < p$. Then $\nu(q(b_\rho))$ is finite and constant for all large $\rho$.
2. Let $f \in B^\sharp[X]$ with $1 \le r = \deg f < p$. Let $f^{[i]}$ be the Hasse derivatives, so that $f(X + Y) = \sum_if^{[i]}(X)Y^i$. Put $\beta_i = \nu(f^{[i]}(\varpi))$ for $1 \le i \le r$, and $\phi_f(\gamma) = \min_{1 \le i \le r}(\beta_i + i\gamma)$. Then

$$\operatorname{dist}(f(\varpi), B^\sharp) = \phi_f(\chi).$$

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond the fundamental equality for henselian fields [EP].

This statement is not in Lean.

*Proof.* For $\rho < \sigma$, $\nu(b_\sigma - b_\rho) = \gamma_\rho$.

(1) Write $q = c\prod_k(X - \alpha_k)$ with $\alpha_k$ algebraic over $B^\sharp$. The field $B^\sharp$ is complete of rank one, so $\nu$ extends uniquely. Fix a root $\alpha$. Case 1: some $\rho_1$ has $\nu(\alpha - b_{\rho_1}) < \gamma_{\rho_1}$. For $\rho > \rho_1$, $\alpha - b_\rho = (\alpha - b_{\rho_1}) + (b_{\rho_1} - b_\rho)$, and the second term has the value $\gamma_{\rho_1}$. So $\nu(\alpha - b_\rho) = \nu(\alpha - b_{\rho_1})$ for all $\rho > \rho_1$. Case 2: $\nu(\alpha - b_\rho) \ge \gamma_\rho$ for all $\rho$. Then $\nu(\varpi - \alpha) \ge \gamma_\rho$ for all $\rho$, so $\nu(\varpi - \alpha) \ge \chi$. The degree of $B^\sharp(\alpha)/B^\sharp$ is less than $p$. The defect is a power of $p$ that divides the degree, so the extension is defectless [EP]. So it has a valuation basis that contains $1$, and the coefficient $b^*$ of $1$ in $\alpha$ is a best approximation of $\alpha$ in $B^\sharp$. Then $\nu(\alpha - b^*) \ge \gamma_\rho$ for all $\rho$, so $\nu(\alpha - b^*) \ge \chi$ and $\nu(\varpi - b^*) \ge \chi$. This contradicts Lemma 9.105.38, part 3. So Case 1 holds for every root, and part 1 follows.

(2) The leading coefficient of $f^{[i]}$ is $\binom{r}{i}$ times that of $f$, and $p$ does not divide $\binom{r}{i}$ for $i \le r < p$. So $f^{[i]} \ne 0$, and $f^{[i]}(\varpi) \ne 0$, because $\deg f^{[i]} < p = [B^\sharp(\varpi) : B^\sharp]$. So each $\beta_i$ is finite. Lower bound: $f(b_\rho) - f(\varpi) = \sum_{i=1}^rf^{[i]}(\varpi)(b_\rho - \varpi)^i$ has value at least $\phi_f(\gamma_\rho)$. Since $f(b_\rho) \in B^\sharp$ and $\phi_f$ is continuous, $\operatorname{dist}(f(\varpi), B^\sharp) \ge \phi_f(\chi)$. Upper bound: let $n \in B^\sharp$ and $g = f - n$. Then $g^{[i]} = f^{[i]}$ for $i \ge 1$, and $g(b_\rho) = g(\varpi) + S_\rho$ with $S_\rho = \sum_{i \ge 1}f^{[i]}(\varpi)(b_\rho - \varpi)^i$. The affine maps $\gamma \mapsto \beta_i + i\gamma$ have distinct slopes, so they meet at finitely many points. So for all large $\rho$ the minimum $\phi_f(\gamma_\rho)$ is attained once, and $\nu(S_\rho) = \phi_f(\gamma_\rho)$. The map $\phi_f$ increases strictly. Suppose $\nu(g(\varpi)) > \phi_f(\gamma_\rho)$ for infinitely many $\rho$. For these $\rho$, $\nu(g(b_\rho)) = \phi_f(\gamma_\rho)$, and these values increase strictly. This contradicts part 1 for $q = g$. So $\nu(f(\varpi) - n) \le \phi_f(\gamma_\rho) < \phi_f(\chi)$ for large $\rho$. Since $n$ is arbitrary, $\operatorname{dist}(f(\varpi), B^\sharp) \le \phi_f(\chi)$. $\square$

**Theorem 9.105.41 (the accumulation lemma).** Let $B$ be admissible, let $a \in B$, and let $\theta \in \mathbb{M} \setminus B$ be a root of $Y^p - Y - a$. Let $B' = B(\theta)$ be immediate over $B$, and let $d = \operatorname{dist}(\theta, B) < 0$. Then $B'$ is admissible, and

$$\chi(B') \ge \chi(B) + \frac{|d|}{p}.$$

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [EP], through Lemmas 9.105.36 and 9.105.40.

This statement is not in Lean.

*Proof.* $B'$ is admissible by the paragraph after Definition 9.105.37. Put $\chi = \chi(B)$ and $\chi' = \chi(B')$.

Step 0 (a shift). Fix $\eta$ with $pd < \eta < d$, and choose $b_0 \in B$ with $\nu(\theta - b_0) > \eta$. Put $\theta' = \theta - b_0$ and $a' = \theta'^p - \theta' \in B$. Since $B'/B$ is immediate, $\theta$ has no best approximation in $B$ (proof of Lemma 9.105.36). So $\eta < \nu(\theta') < d$. Put $z = a'^{1/p}$. Then $z = \theta' - \theta'^{1/p}$. By Lemma 9.105.36, $\operatorname{dist}(z, B) = d$, and $B(z)/B$ is immediate.

Step 1 ($\operatorname{dist}(z, B^\sharp) = d$). Clearly $\operatorname{dist}(z, B^\sharp) \ge d$. Suppose $b = \sum_ec_ex^{e/p} \in B^\sharp$ has $\nu(z - b) > d$. Since $c_0 \in B$, $\nu(z - c_0) \le d < \nu(z - b)$. So $\sum_{e \ne 0}c_ex^{e/p} = (z - c_0) - (z - b)$ has the value $\nu(z - c_0)$. By Lemma 9.105.38, part 1, this value is not in $\Gamma$. But $z - c_0 \in B(z)$, whose value group is $\Gamma$. This is false.

Step 2 (the polynomial). By Lemma 9.105.38, part 2, $z = f(\varpi)$ with $f \in B^\sharp[X]$ of degree $r < p$. Since $\operatorname{dist}(z, B^\sharp) < \infty$ and $B^\sharp$ is closed, $z \notin B^\sharp$, so $r \ge 1$. Take $\beta_i$ and $\phi_f$ as in Lemma 9.105.40, part 2. They depend only on $f$ and $\varpi$.

Step 3 (at $B$). Lemma 9.105.40, part 2, for $B$ and Step 1 give $\phi_f(\chi) = d$. Choose $i_0 \in [1, r]$ with $\beta_{i_0} + i_0\chi = d$.

Step 4 (at $B'$). The coefficients of $f$ lie in $B^\sharp \subseteq B'^\sharp$, and $B'^{1/p} = \bigoplus_{j<p}B'^\sharp\varpi^j$ with the same $\varpi$. Lemma 9.105.40, part 2, for $B'$ gives $\operatorname{dist}(z, B'^\sharp) = \phi_f(\chi') \le \beta_{i_0} + i_0\chi'$.

Step 5 ($z$ is close to $B'$). $\theta' \in B' \subseteq B'^\sharp$ and $z - \theta' = -\theta'^{1/p}$. So $\operatorname{dist}(z, B'^\sharp) \ge \nu(\theta')/p > \eta/p$.

Steps 3 to 5 give $\eta/p < \beta_{i_0} + i_0\chi' = d + i_0(\chi' - \chi)$. Since $\eta/p - d > 0$ and $i_0 \le p - 1$, $\chi' - \chi > (\eta/p - d)/(p - 1)$. Let $\eta$ tend to $d$. Then $\chi' - \chi \ge (d/p - d)/(p - 1) = |d|/p$. $\square$

If $r = 1$, as always for $p = 2$, the same argument gives $\chi' - \chi \ge \frac{p-1}{p}|d|$. The constant does not matter below.

**Theorem 9.105.42 (the accumulated bound).** Take an Artin-Schreier design over $L$.

1. For $0 \le N' < n \le N$, $\chi(B_N) \ge \chi(B_{N'}) + |d_{n,N'}|/p$.
2. $\chi(B_N) \ge \chi(L) + \frac1p\sum_{n=1}^N|d_{n,n-1}|$.
3. $C^{\mathrm{der}}(B_N) \ge p\chi(L) + \sum_{n=1}^N|d_{n,n-1}|$, and $C(B_N) \ge \chi(L) - \nu(t_2)/p + \frac1p\sum_{n=1}^N|d_{n,n-1}|$.
4. If $\sum_n|d_{n,n-1}| = \infty$, then $\sup_NC(B_N) = \sup_NC^{\mathrm{der}}(B_N) = \infty$ and $\delta(F) = 2$. This holds if $|d_{N+1,N}| \ge \Delta$ for all large $N$ and some real $\Delta > 0$. So it holds for the depths of the example after Theorem 9.105.33.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [EP], through Theorem 9.105.41.

This statement is not in Lean.

*Proof.* (1) If $d_{n,N'} = 0$, use Lemma 9.105.38, part 4. Otherwise $d_{n,N'} < 0$ (Theorem 9.105.33, part 1). Apply Theorem 9.105.41 to $B = B_{N'}$ and $\theta = \theta_n$. Here $a_n \in L \subseteq B_{N'}$, $\theta_n \notin B_{N'}$ by (AS1), and $B_{N'}(\theta_n) \subseteq B_n$ is immediate over $B_{N'}$ by (AS2). Then Lemma 9.105.38, part 4, gives $\chi(B_N) \ge \chi(B_{N'}(\theta_n))$.

(2) Apply part 1 with $N' = n - 1$ and $N = n$, and add.

(3) Lemma 9.105.38, part 5, and part 2.

(4) Part 2 gives $\chi_\infty = \infty$, and Proposition 9.105.39 gives $\delta(F) = 2$. Part 3 gives the two suprema. $\square$

So at $\delta(F) = 1$, $\sum_n|d_{n,n-1}| \le p(\chi_\infty - \chi(L)) < \infty$. Dependent steps can occur, but their depths have a finite sum. A tower of uniform depth gives $\delta(F) = 2$. We do not know whether such a tower exists over some $L$.

**Theorem 9.105.43 (deficit one forces Krasner approximability in a design).** Take an Artin-Schreier design over $L$ with $\delta(F) = 1$.

1. $\sup_{n > N}|d_{n,N}| \le p(\chi_\infty - \chi(B_N))$, and this bound tends to $0$ as $N \to \infty$.
2. $t_1$ is Krasner approximable over $L$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [EP], through Theorem 9.105.41.

This statement is not in Lean.

*Proof.* (1) Use Theorem 9.105.42, part 1, with $N' = N$, and $\chi(B_n) \le \chi_\infty$, since $B_n^\sharp \subseteq \hat F(x^{1/p})$. The bound tends to $0$ because $\chi(B_N)$ increases to $\chi_\infty < \infty$ (Proposition 9.105.39).

(2) Suppose that $t_1$ is weak. By Theorem 9.105.33, part 2, there is $N^*$ with $\operatorname{dist}(t_1, B_N) \le w_N$ for all $N \ge N^*$. By Theorem 9.105.33, part 4, each $N \ge N^*$ has some $n(N) > N$ with $w_{n(N)} - w_N \le |d_{n(N),N}|$. By Theorem 9.105.42, part 1, with $N' = N$ and the field $B_{n(N)}$, $|d_{n(N),N}| \le p(\chi(B_{n(N)}) - \chi(B_N))$. Put $N_0 = N^*$ and $N_{k+1} = n(N_k)$. Then

$$w_{N_{k+1}} - w_{N_k} \le p\big(\chi(B_{N_{k+1}}) - \chi(B_{N_k})\big).$$

Add these for $k = 0, \dots, K - 1$. Then $w_{N_K} - w_{N_0} \le p(\chi_\infty - \chi(B_{N_0}))$. The indices $N_K$ increase strictly and $w_n \to \infty$, so the left side tends to $\infty$. This contradicts $\chi_\infty < \infty$. $\square$

This covers every depth profile at $\delta = 1$: bounded, not uniform, or dependent.

**Corollary 9.105.44 (no design in $X_1$ or in $Y$).** Let $F$ come from an Artin-Schreier design over $L$.

1. If $\delta(F) = 2$, then $F \notin X_1$.
2. If $\delta(F) = 1$, then $t_1$ is Krasner approximable over $L$, so $F$ does not lie in (O1-W). If also $\lambda_2 < \infty$, then M($F$) holds, and $F$ does not lie in (O) unless its data are bi-closed.
3. No design lies in $X_1$, and no design lies in $Y$.

Status: a result of this project, checked line by line in a separate reading. Parts 1 and 3 and the first claim of part 2 need no outside input beyond [EP]. The M part of part 2 is relative to Lemma 9.100.5, through Corollary 9.100.17.

This statement is not in Lean.

*Proof.* (1) $X_1$ asks $\delta(F) = 1$. (2) Theorem 9.105.43. On a field of (O1-W), $t_1$ is weak over $L$ (Theorem 9.11.17). If $\lambda_2 < \infty$, the data are data of T5-R (Lemma 9.105.31, part 6). Then Corollary 9.100.17, parts 1 and 4, give the rest. (3) Parts 1 and 2, and $Y \subseteq X_1$ (Definition 9.105.1 and (F4)). $\square$

**Theorem 9.105.45 (asymptotic independence at deficit one).** Let $(x, t_1, t_2)$ be data of T5-R with $y$ $p$-independent in $\hat F$, and put $\chi_\infty = \operatorname{dist}(\varpi, \hat F(x^{1/p}))$. Then $\chi_\infty < \infty$. Let $B$ be a finite separable extension of $L$ in $\hat F$, and let $\theta \in \hat F \setminus B$ with $\theta^p - \theta \in B$. Then

$$|\operatorname{dist}(\theta, B)| \le p\big(\chi_\infty - \chi(B)\big).$$

If $B_1 \subseteq B_2 \subseteq \cdots$ are such fields and their union is dense in $\hat F$, then $\chi(B_j) \to \chi_\infty$. So the depth over $B_j$ of the Artin-Schreier roots in $\hat F$ tends to $0$, uniformly in the root.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [EP], through Theorem 9.105.41.

This statement is not in Lean.

*Proof.* The field $\hat F$ is immediate over $K_0$, so $B$ and $B(\theta)$ have the value group $\Gamma$ and the residue field $k$. They are finite separable over $L$, so they are complete and have the $p$-basis $y$ (Lemma 9.101.3). So both are admissible, and $B(\theta)/B$ is immediate. Lemma 9.105.32, part 3, gives $\operatorname{dist}(\theta, B) \le 0$. If it is $0$, there is nothing to prove. Otherwise Theorem 9.105.41 gives $\chi(B(\theta)) \ge \chi(B) + |\operatorname{dist}(\theta, B)|/p$. Also $\chi(B(\theta)) \le \chi_\infty$, since $B(\theta)^\sharp \subseteq \hat F(x^{1/p})$. The field $\hat F(x^{1/p})$ is complete, and $\varpi \notin \hat F(x^{1/p})$, since $t_2 \notin \hat F^p(x)$. So $\chi_\infty < \infty$. The last claim is the density argument of Proposition 9.105.39. $\square$

By Corollary 9.101.5, the hypothesis is $\delta(F) = 1$ when $\partial_1$ is not continuous. So it holds on $X_1$. The theorem says that at $\delta = 1$ the Artin-Schreier defect in $\hat F$ becomes asymptotically independent: the depths tend to $0$. It does not say that they become $0$. Theorem 9.105.43 used one more fact, special to designs: weakness at a level gives a root over that level of depth at least the next gap (Theorem 9.105.33, part 4). Part G removes the need for this fact.

### Part G. The deficit one part is empty

In this part we prove $X_1 = \emptyset$. The proof needs no Artin-Schreier tower and no change of base. The tool is a quantitative form of the equality $\hat F \cap P(B) = B$. At $\delta = 1$, the elements of $P(B)$ can approximate an element of $\hat F$ better than $B$ does by at most $p(\chi_\infty - \chi(B))$. The same holds with an intermediate field $B'$ in place of $\hat F$, at the cost $p(\chi(B') - \chi(B))$. Weakness makes each level of the Galois tower of $t_1$ pay a positive part of the budget, and the total budget is finite.

We use the standing hypothesis

- (H) $(x, t_1, t_2)$ are data of T5-R, $t_1 \in C_L$, and $y = (x, t_2)$ is a $p$-basis of $\hat F$.

Assume (H). Then $\hat F$ is admissible: it is complete, $F/K_0$ is immediate, and $y$ is a $p$-basis. Put $\chi_\infty = \chi(\hat F) = \operatorname{dist}(\varpi, \hat F^\sharp)$. Then $\chi_\infty < \infty$ by Lemma 9.105.38, part 3. The field $\hat F$ is the closure of $L(t_1)$, and $C_L$ is closed and contains $L$ and $t_1$, so $\hat F \subseteq C_L$.

Every field of $X_1$ satisfies (H). Indeed, let the data of T5-R satisfy $F \subseteq \operatorname{cl}(t_2)$, let $\partial_1$ be not continuous, and let $\delta(F) = 1$. Then $t_1 \in F \subseteq \operatorname{cl}(t_2)$, and $\operatorname{cl}(t_2) = C_L$ by Lemma 9.8.2, part 1, and Definition 9.8.1, as in the proof of Proposition 9.105.6, part 1. By Theorem 9.11.3, part 1, and Corollary 9.101.5, $y$ is a $p$-basis of $\hat F$, as in the proof of Proposition 9.105.10, part 1. A field of (O1-W, disc) has $F \subseteq \operatorname{cl}(t_2)$ and $\partial_1$ not continuous. So each field of $X_1$ satisfies (H), and by (F4) so does each field of Q3.

**Lemma 9.105.46 (one layer).** Assume (H). Let $T \in \hat F$, and let $B \subseteq B'$ be admissible subfields of $\hat F$.

1. $\operatorname{dist}(T, B^\sharp) = \operatorname{dist}(T, B)$.
2. $\operatorname{dist}(T, B) \ge \min\big(\operatorname{dist}(T, B^{1/p}), \operatorname{dist}(T, B')\big) - (p - 1)\big(\chi(B') - \chi(B)\big)$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [EP], through Lemma 9.105.40.

This statement is not in Lean.

*Proof.* (1) $B \subseteq B^\sharp$ gives $\ge$. Let $b = \sum_eb_ex^{e/p} \in B^\sharp$ with $b_e \in B$. Then $T - b = (T - b_0) - \sum_{e \ne 0}b_ex^{e/p}$ is the expansion of $T - b$ in the basis $x^{e/p}$ of $\hat F^\sharp$ over $\hat F$, with coefficients in $\hat F$. The field $\hat F$ is admissible, so by Lemma 9.105.38, part 1, this basis is a valuation basis. So $\nu(T - b) \le \nu(T - b_0) \le \operatorname{dist}(T, B)$.

(2) By Lemma 9.105.38, part 4, $\chi(B) \le \chi(B')$. Put $c = (p - 1)(\chi(B') - \chi(B)) \ge 0$. Let $\gamma < \operatorname{dist}(T, B^{1/p})$ be real, and take $g \in B^{1/p}$ with $\nu(T - g) > \gamma$. By Lemma 9.105.38, part 2, $g = f(\varpi)$ with $f \in B^\sharp[X]$ and $\deg f \le p - 1$.

If $\deg f = 0$, then $g \in B^\sharp$, and part 1 gives $\operatorname{dist}(T, B) \ge \nu(T - g) > \gamma$.

Let $r = \deg f \ge 1$, and take $\beta_j$ and $\phi_f$ as in Lemma 9.105.40, part 2. The coefficients of $f$ lie in $B^\sharp \subseteq B'^\sharp$, and $B'^{1/p} = \bigoplus_{j<p}B'^\sharp\varpi^j$ with the same $\varpi$. So Lemma 9.105.40, part 2, applies to $f$ over $B$ and over $B'$ with the same numbers $\beta_j$: $\operatorname{dist}(g, B^\sharp) = \phi_f(\chi(B))$ and $\operatorname{dist}(g, B'^\sharp) = \phi_f(\chi(B'))$.

- (i) For $b' \in B'^\sharp$, $\nu(g - b') \ge \min(\nu(g - T), \nu(T - b'))$. So $\phi_f(\chi(B')) \ge \min(\gamma, \operatorname{dist}(T, B'^\sharp)) \ge \min(\gamma, \operatorname{dist}(T, B'))$.
- (ii) Let $j^*$ attain the minimum in $\phi_f(\chi(B))$. Then $\phi_f(\chi(B')) \le \beta_{j^*} + j^*\chi(B') = \phi_f(\chi(B)) + j^*(\chi(B') - \chi(B))$. Since $j^* \le p - 1$, $\phi_f(\chi(B)) \ge \phi_f(\chi(B')) - c$.
- (iii) By part 1, $\operatorname{dist}(T, B) = \operatorname{dist}(T, B^\sharp) \ge \min(\nu(T - g), \operatorname{dist}(g, B^\sharp)) \ge \min(\gamma, \phi_f(\chi(B)))$.

By (iii), (ii) and (i), $\operatorname{dist}(T, B) \ge \min(\gamma, \min(\gamma, \operatorname{dist}(T, B')) - c) \ge \min(\gamma, \operatorname{dist}(T, B')) - c$.

In both cases $\operatorname{dist}(T, B) \ge \min(\gamma, \operatorname{dist}(T, B')) - c$. Let $\gamma$ increase to $\operatorname{dist}(T, B^{1/p})$, or to $\infty$ if this distance is $\infty$. $\square$

Part 2 uses both bounds of Lemma 9.105.40, part 2: the lower bound over $B$, and the upper bound over $B'$.

**Theorem 9.105.47 (the inseparable loss).** Assume (H). Let $T \in \hat F$, and let $B \subseteq B'$ be admissible subfields of $\hat F$. Then

$$\operatorname{dist}(T, B) \ge \min\big(\operatorname{dist}(T, P(B)), \operatorname{dist}(T, B')\big) - p\big(\chi(B') - \chi(B)\big).$$

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [EP], through Lemma 9.105.40.

This statement is not in Lean.

*Proof.* Put $\Delta = \chi(B') - \chi(B) \ge 0$, $a_r = \operatorname{dist}(T, B^{1/p^r})$ and $\beta = \operatorname{dist}(T, B')$. Fix $r \ge 0$, and let $\Phi(z) = z^{p^r}$. The map $\Phi$ is injective on $\mathbb{M}$, $\nu(\Phi(z)) = p^r\nu(z)$, and $\Phi$ maps $B^{1/p^{r+1}}$ onto $B^{1/p}$, $B^{1/p^r}$ onto $B$, and $B'^{1/p^r}$ onto $B'$. So $\operatorname{dist}(T^{p^r}, B^{1/p}) = p^ra_{r+1}$ and $\operatorname{dist}(T^{p^r}, B) = p^ra_r$. Also $\operatorname{dist}(T^{p^r}, B') = p^r\operatorname{dist}(T, B'^{1/p^r}) \ge p^r\beta$, since $B' \subseteq B'^{1/p^r}$. Apply Lemma 9.105.46, part 2, to $T^{p^r} \in \hat F$, and divide by $p^r$:

$$a_r \ge \min(a_{r+1}, \beta) - c_r, \qquad c_r = (p - 1)p^{-r}\Delta.$$

By induction on $R$, $a_0 \ge \min(a_R, \beta) - \sum_{r<R}c_r$. For the step, $\min(a_{R-1}, \beta) \ge \min(\min(a_R, \beta) - c_{R-1}, \beta) \ge \min(a_R, \beta) - c_{R-1}$. Now $\sum_{r \ge 0}c_r = p\Delta$. So $a_0 \ge \min(a_R, \beta) - p\Delta$ for every $R$. The $a_R$ increase with $R$, and their limit is the distance to $\bigcup_RB^{1/p^R}$, which is $\operatorname{dist}(T, P(B))$ (Definition 9.80.1). Let $R \to \infty$. $\square$

**Corollary 9.105.48 (the Ax loss along the budget).** Assume (H). Let $T \in \hat F$, and let $B \subseteq \hat F$ be admissible. Then

$$\operatorname{dist}(T, B) \ge \operatorname{dist}(T, P(B)) - p\big(\chi_\infty - \chi(B)\big).$$

In particular $\hat F \cap P(B) = B$.

Status: a result of this project, checked line by line in a separate reading, with one wording repair in the comparison after it, which we apply; it needs no outside input beyond [EP], through Lemma 9.105.40.

This statement is not in Lean.

*Proof.* Apply Theorem 9.105.47 with $B' = \hat F$. Then $\operatorname{dist}(T, \hat F) = \infty$ and $\chi(\hat F) = \chi_\infty$. If $T \in \hat F \cap P(B)$, then $\operatorname{dist}(T, B) = \infty$, and $T \in B$, since $B$ is closed. $\square$

The second claim is the case of Proposition 9.103.7 that we use here. The first claim is new. Theorem 9.105.8 bounds the same loss by $pC/(p-1)$, with $C$ a constant for $\pi_{\hat F}$. By Lemma 9.105.38, part 5, $C(\hat F) \ge \chi_\infty - \nu(t_2)/p$. Since $0 \in B^\sharp$, $\chi(B) \ge \nu(\varpi) = \nu(t_2)/p$. So $p(\chi_\infty - \chi(B)) \le pC(\hat F)$. For $p = 2$ the right side is $pC(\hat F)/(p - 1)$, so the new bound is at least as good. For $p \ge 3$ we do not compare the two bounds for a fixed $B$. The property that we use is another one: the loss decreases along the tower, and the losses of the steps of a tower add up to at most $p(\chi_\infty - \chi(L))$. The loss can come only from the one defect direction $\varpi$. The field $B$ knows this direction to the precision $\chi(B)$, and $\hat F$ knows it to the precision $\chi_\infty$.

**Lemma 9.105.49 (the levels of the Galois tower).** Assume (H), and use the Galois setting with $B = L$ and $t = t_1$.

1. Each $M_D$ is an admissible subfield of $\hat F$, finite and separable over $L$.
2. $\operatorname{dist}(t_1, P(M_D)) \ge D$ for each real $D$.
3. For each real $D'$, $\operatorname{Sp} \cap (-\infty, D')$ is finite. If $D \le D'$ and $\operatorname{Sp} \cap [D, D') = \emptyset$, then $M_D = M_{D'}$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* (1) $[M_D : L] < \infty$ by Lemma 9.105.2, part 1. The field $\hat F$ is closed, $L \subseteq \hat F \subseteq C_L$, and $t_1 \in \hat F$. So $M_D \subseteq \hat F$ by Lemma 9.105.5. The value group and the residue field of $M_D$ lie between those of $L$ and $\hat F$, which are $\Gamma$ and $k$. So $M_D/L$ is finite, separable and immediate, and $M_D$ is admissible by the paragraph after Definition 9.105.37.

(2) Step 4 of the proof of Theorem 9.105.8 shows, before it uses the projection, that for each $c' < D$ some $b \in P(M_D)$ has $\nu(t_1 - b) > c'$. That step uses only the Galois setting, $P(M_D) \subseteq C_L$ and Lemma 9.103.3.

(3) The first claim is Lemma 9.105.4, part 2. If no $\sigma$ has $d(\sigma) \in [D, D')$, then $H_D = H_{D'}$, so $M_D = M_{D'}$. $\square$

**Theorem 9.105.50 (Krasner approximability under (H)).** Assume (H). Then $t_1$ is Krasner approximable over $L$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [EP], through Lemma 9.105.40.

This statement is not in Lean.

*Proof.* Case 1: $t_1$ is algebraic over $L$. Let $B_0$ be the separable closure of $L$ in $L(t_1)$. It is finite and separable over $L$, and it lies in $\hat F$. So it is admissible, as in the proof of Lemma 9.105.49, part 1. Some $t_1^{p^r}$ lies in $B_0$, so $t_1 \in P(B_0)$. Corollary 9.105.48 gives $t_1 \in \hat F \cap P(B_0) = B_0$. So $t_1$ is separable over $L$, and $a = t_1$ gives $\nu(t_1 - a) = \infty > \max(D, \kappa_L(a))$ for every $D$.

Case 2: $t_1$ is transcendental over $L$. Suppose that $t_1$ is weak. By Corollary 9.105.3, part 1, there is a real $c$ with the property

- (W) for every $D > c$, every $a \in M_D$ has $\nu(t_1 - a) < D$.

Step 1 ($\operatorname{Sp} \cap (c, \infty)$ is infinite). If not, choose $D^* > c$ above all its elements. For $D \ge D^*$, Lemma 9.105.49, part 3, gives $M_D = M_{D^*}$. Call this field $M$. By Lemma 9.105.49, part 2, and Corollary 9.105.48, $\operatorname{dist}(t_1, M) \ge D - p(\chi_\infty - \chi(M))$ for every $D \ge D^*$. So $\operatorname{dist}(t_1, M) = \infty$. Since $M$ is closed, $t_1 \in M$, and $t_1$ is algebraic over $L$. This is false.

By Step 1 and Lemma 9.105.49, part 3, $\operatorname{Sp} \cap (c, \infty) = \{s_1 < s_2 < \cdots\}$ with $s_i \to \infty$. By Lemma 9.105.49, part 3, $M_D$ is the same field $P_i = M_{s_{i+1}}$ for all $D \in (s_i, s_{i+1}]$, and $P_1 \subseteq P_2 \subseteq \cdots$. Put $u_i = \operatorname{dist}(t_1, P_i)$ and $\chi' = \chi_\infty - \chi(L)$. This is a finite number, and $\chi' \ge 0$.

Step 2 ($u_i \le s_i$). Each $D \in (s_i, s_{i+1}]$ is greater than $c$. So by (W), each $a \in P_i$ has $\nu(t_1 - a) < D$. Let $D$ decrease to $s_i$.

Step 3 ($\operatorname{dist}(t_1, P(P_i)) \ge s_{i+1}$). This is Lemma 9.105.49, part 2, with $D = s_{i+1}$.

Step 4 ($u_{i+1} - u_i \le p(\chi(P_{i+1}) - \chi(P_i))$). Apply Theorem 9.105.47 with $T = t_1$, $B = P_i$ and $B' = P_{i+1}$. These are admissible by Lemma 9.105.49, part 1. With Step 3,

$$u_i \ge \min\big(s_{i+1}, u_{i+1}\big) - p\big(\chi(P_{i+1}) - \chi(P_i)\big).$$

By Step 2 for $i + 1$, $u_{i+1} \le s_{i+1}$, so the minimum is $u_{i+1}$.

Step 5 ($u_N \ge s_{N+1} - p\chi'$). Apply Corollary 9.105.48 with $B = P_N$, and use Step 3 and $\chi(P_N) \ge \chi(L)$.

Add Step 4 for $i = 1, \dots, N - 1$. Since $\chi(P_N) \le \chi_\infty$ and $\chi(P_1) \ge \chi(L)$, this gives $u_N \le u_1 + p\chi' \le s_1 + p\chi'$, by Step 2 for $i = 1$. Step 5 gives $u_N \ge s_{N+1} - p\chi'$, and $s_{N+1} \to \infty$. This is a contradiction. $\square$

On a field of $X_1$, the number $u_i$ is the number $\lambda_i$ of Theorem 9.105.11, after a shift of the index. That theorem says that weakness keeps $u_i$ between $s_{i+1} - C_0$ and $s_i$. Steps 2 and 5 alone give only $s_{i+1} - s_i \le p\chi'$. The sum of Step 4 is what gives the contradiction: the distance from $t_1$ to the level rises by at most $p$ times the budget that the level spends, and the total budget is finite. Weakness enters only through Step 2 at the next level. In Theorem 9.105.43 the design supplied an Artin-Schreier step that paid. Here the level fields pay, and no Artin-Schreier step is needed. For a design with $\delta(F) = 1$ and $\lambda_2 < \infty$, (H) holds by Lemma 9.105.31, parts 4 to 6, and the remark after Definition 9.105.30. So Theorem 9.105.50 gives a second proof of Theorem 9.105.43, part 2, for these designs.

**Corollary 9.105.51 (the deficit one part is empty).** For all data of T5-R:

1. $X_1 = \emptyset$. So no field of (O1-W, disc) has $\delta(F) = 1$, in either order of the generators.
2. Q3 $= \emptyset$, and Q3$^\infty = \emptyset$, which answers Question 9.101.23. Every field of (O1-W, disc) has $\delta(F) = 2$, bi-closed data, and $\partial_1$ and $\partial_2$ both not continuous. In Example 9.101.31 the rows "Q3" and "R_bi, swapped cont" are empty, and the row "swapped (O1-K)" has no field with $\delta(F) = 1$.
3. $Y = \emptyset$ and $X_1^K = \emptyset$.
4. (N1) holds.
5. M($F$) holds for each field $F$ that satisfies (H). M holds on each field of (O1) with $\delta(F) = 1$.

Status: a result of this project, checked line by line in a separate reading, with one citation repair for $t_1 \in C_L$ and two wording repairs, which we apply. Parts 1 to 3 need no outside input beyond [EP], through Lemma 9.105.40. Parts 4 and 5 are relative to Lemma 9.100.5: part 4 through Corollary 9.101.27, part 3, which uses CP2', and part 5 through Corollary 9.100.17.

This statement is not in Lean.

*Proof.* (1) A field of $X_1$ satisfies (H), by the paragraph before Lemma 9.105.46. It lies in (O1-W), so $t_1$ is weak over $L$. This contradicts Theorem 9.105.50. The class $X_1$ is defined for all data of T5-R, and the swapped data of a field of (O) are data of T5-R (Theorem 9.11.10). So both orders are covered.

(2) Q3 $\subseteq X_1$ by (F4), and Q3$^\infty \subseteq$ Q3 by Definition 9.101.1, part 3. Let $F$ lie in (O1-W, disc). Then $\partial_1$ is not continuous, so $\delta(F) \in \{1, 2\}$ by Lemma 9.101.4. By part 1, $\delta(F) = 2$. Corollary 9.103.20, part 1, which needs no outside input, gives bi-closed data and $\partial_2$ not continuous. On the row "R_bi, swapped cont", $\partial_2$ is continuous, so $\delta(F) = 1$ by the previous sentence, and the row lies in $X_1$. A field of the row "swapped (O1-K)" with $\delta(F) = 1$ lies in $X_1$ too.

(3) $Y \subseteq X_1$ and $X_1^K \subseteq X_1$ (Definition 9.105.1).

(4) Corollary 9.101.27, part 3, and part 2.

(5) The first claim follows from Theorem 9.105.50 and Corollary 9.100.17, part 1. For the second, let $F$ lie in (O1) with $\delta(F) = 1$. If $F$ lies in (O1-K), CP2' gives M($F$) by (F7). By part 1, $F$ does not lie in (O1-W, disc). Let $F$ lie in (O1-W, cont). By (F5), after the swap $F$ lies in (O1-K) or in (O1-W, disc) for the swapped data. The deficit does not change under the swap (Proposition 9.101.9, part 3). So part 1 for the swapped data excludes the second case. In the first case CP2' for the swapped data gives M($F$), since the swapped data are data of T5-R (Theorem 9.11.10). $\square$

Consider the condition that, for each field of $X_1$, there are finite separable extensions $L \subseteq B_1 \subseteq B_2 \subseteq \cdots \subseteq \hat F$ and roots $\theta_j \in B_{j+1} \setminus B_j$ of Artin-Schreier equations over $B_j$ whose depths over $B_j$ have an infinite sum. It is equivalent to $X_1 = \emptyset$. Indeed, on a field of $X_1$ each step raises the budget by at least $|\operatorname{dist}(\theta_j, B_j)|/p$ (Theorem 9.105.41, as in the proof of Theorem 9.105.45), and the budget stays below $\chi_\infty < \infty$. So the sum of the depths is at most $p(\chi_\infty - \chi(L))$. So the condition now holds, with no field to check.

**Corollary 9.105.52 (towers that are not abelian).** Let $L \subseteq B_1 \subseteq B_2 \subseteq \cdots \subseteq L^{sep}$ be finite separable extensions of $L$, abelian or not, Artin-Schreier or not. Let $t_1$ be a limit of elements of $\bigcup_NB_N$. Let $(x, t_1, t_2)$ be data of T5-R, and let $y$ be a $p$-basis of $\hat F$. Then $t_1$ is Krasner approximable over $L$, and M($F$) holds.

Status: a result of this project, checked line by line in a separate reading. The first claim needs no outside input beyond [EP], through Lemma 9.105.40. The M part is relative to Lemma 9.100.5, through Corollary 9.100.17.

This statement is not in Lean.

*Proof.* The element $t_1$ is a limit of elements of $L^{sep}$, so $t_1 \in C_L$. So (H) holds. Apply Theorem 9.105.50 and Corollary 9.105.51, part 5. $\square$

When does $y$ stay a $p$-basis? Let $B_{N+1} = B_N(\theta_{N+1})$ with $\theta_{N+1}^p - \theta_{N+1} \in B_N$, let each step be immediate, and let $B_N \subseteq \hat F$. The proof of Theorem 9.105.42, parts 1 and 2, uses only Theorem 9.105.41 step by step, so $\chi(B_N) \ge \chi(L) + \frac1p\sum_{n \le N}|\operatorname{dist}(\theta_n, B_{n-1})|$ for such a tower. Suppose that $\hat F$ is the closure of $\bigcup_NB_N$. Then $\hat F = \hat F^p(y)$, as in the proof of Lemma 9.105.31, part 4. So $y$ is a $p$-basis of $\hat F$ if and only if $\delta(F) = 1$, and, by the density argument of Proposition 9.105.39, if and only if $\sup_N\chi(B_N) < \infty$. If instead $\partial_1$ is not continuous, Corollary 9.101.5 gives the same equivalence with $\delta(F) = 1$. Under either hypothesis, at $\delta(F) = 1$ such a tower gives a Krasner approximable $t_1$, and a tower with $\sum_N|\operatorname{dist}(\theta_{N+1}, B_N)| = \infty$ gives $\delta(F) = 2$. Without one of these hypotheses, $\sup_N\chi(B_N) = \infty$ gives only $t_2 \in \hat F^p(x)$.

**Corollary 9.105.53 (what remains of CP3').** For all data of T5-R:

1. CP3' holds if and only if M holds on R_bi.
2. M holds on each field of (O) if and only if (O2) is empty and M holds on R_bi.
3. Every field of R_bi has $\delta(F) = 2$, bi-closed data, and $\partial_1$ and $\partial_2$ both not continuous. For the swapped data it lies in (O1-W, disc). So R_bi lies in (O1-bi, disc), and each of its fields has $\delta(F) = 2$.
4. If no field of (O1-bi, disc) has $\delta(F) = 2$, that is, if Question 9.101.10 has a negative answer, then (O1-W, disc) is empty, and CP3' holds.

Status: a result of this project, checked line by line in a separate reading, with one repair on the status of $F_\pi$, which we apply. Parts 3 and 4 need no outside input beyond [EP], through Lemma 9.105.40. Parts 1 and 2 have the status of Corollary 9.101.27: they use CP2', so they are relative to Lemma 9.100.5.

This statement is not in Lean.

*Proof.* (1) and (2): Corollary 9.101.27, parts 4 and 5, with (N1) from Corollary 9.105.51, part 4.

(3) R_bi $\subseteq$ (O1-W, disc), so Corollary 9.105.51, part 2, applies. By Definition 9.101.1, part 2, $F$ lies in (O1-W) for the swapped data, and the swapped $\partial_1$ is $\partial_2$, which is not continuous. Section 9.62 defines (O1-bi, disc) as the class of the fields of (O1-bi) on which $\partial_1$ or $\partial_2$ is not continuous. A field of R_bi lies in (O), has bi-closed data, and has $\partial_1$ not continuous.

(4) By Corollary 9.105.51, part 2, each field of (O1-W, disc) has $\delta(F) = 2$ and lies in (O1-bi, disc). So (O1-W, disc) is empty, and CP3', which is M on (O1-W, disc), holds with no field to check. $\square$

So the open part of CP3' is one statement: M on R_bi, where R_bi contains only fields with $\delta = 2$. Q3 is no longer part of it. The routes to it are Question 9.101.26 (KR-MOVE) on R_bi and the change of base of Remark 9.101.22. Both are now needed only at $\delta = 2$. For M on (O), the emptiness of (O2) also remains.

R_bi has no known member. Remark 9.104.16, part 1, named $F_\pi$ with $p = 2$ as a candidate. Let $p = 2$, $q_n = 2$, and let the choices satisfy the hypotheses of Theorem 9.105.26, part 1 or part 3. Then $F_\pi$ is not in R_bi in either labelling, and M($F_\pi$) holds relative to Lemma 9.100.5 (Corollary 9.105.27, parts 2 and 4). If $F_\pi$ lies in (O), then it lies in (O1-bi, disc) with $\delta = 2$ (Remark 9.104.13), and it gives a positive answer to Question 9.101.10. But in the labelling $(t_2, t_1)$ it lies in the row "swapped (O1-K)" of Example 9.101.31, not in R_bi. So this section supersedes Remark 9.104.16, part 1, for these choices.

**Remark 9.105.54 (why the method stops at deficit two).** At $\delta = 2$, $y$ is not $p$-independent in $\hat F$, and $x$ is a $p$-basis of $\hat F$ (Lemma 9.8.19). So $\hat F$ is not admissible, and Theorem 9.105.47 with $B' = \hat F$ says nothing. In a design, $\chi_\infty = \infty$ (Proposition 9.105.39). The equality $\hat F \cap P(B) = B$ behind Corollary 9.105.48 can fail at $\delta = 2$ for a complete subfield $B$ of $\hat F$. Take $F_\pi$ with $q_n = p$ in the order $(t_2, t_1)$. By Theorem 9.104.8 the algebraic part is not dense in $\hat F_\pi$ in this order. So by Corollary 9.103.13 for the swapped data, $t_2 \in P(E) \setminus E$, where $E \subseteq \hat F_\pi$ is the closure of the algebraic part of $k(x, t_1)$. The finite budgets $\chi(B_N)$ of a design still exist at $\delta = 2$, but they tend to $\infty$ (Theorem 9.105.42, part 4). This is our reading of why an argument of the type of Part G needs a new budget at $\delta = 2$. It is not a theorem.

Status: a remark of this project, checked line by line in a separate reading. The cited facts need no outside input. The last two sentences are an interpretation.

This statement is not in Lean.

### What stays open

1. M on R_bi. By Corollary 9.105.53, part 1, this is now the whole of CP3'. It contains Question 9.101.10, whether some field of (O1-bi, disc) has $\delta = 2$, and the question whether R_bi is empty. Question 9.101.26 (KR-MOVE) on R_bi would give it.
2. Whether (O2) is empty. With M on R_bi, this gives M on each field of (O) (Corollary 9.105.53, part 2).
3. Whether an Artin-Schreier design of uniform depth exists over some $L$. By Theorem 9.105.42 it would have $\delta = 2$. We do not know whether such a design lies in (O). Corollary 9.107.39 shows that no such design exists. So this item is closed.
4. Whether $F_\pi$ lies in (O). A positive answer would answer Question 9.101.10 with yes, through the row "swapped (O1-K)" of Example 9.101.31.
5. The field $F_\pi$ at $p = 2$ with $q_n = 2$ when (H$_\theta$) fails for infinitely many $n$, or when $V_n = R_{n-1}$ for infinitely many $n$, and $F_\pi$ at $p = 2$ for other choices of $q_n$. Theorem 9.107.54 and Corollary 9.107.56 show that $t_1$ is Krasner approximable over $L$ for every $p$ and every admissible choice. So this item is closed for Krasner approximability, M($F_\pi$) and R_bi.
6. A budget that stays finite at $\delta = 2$ (Remark 9.105.54).
7. The Lean form of this section.

### Exercises

1. Show that $\chi(B) \ge \nu(t_2)/p$ for each admissible $B$. *Hint:* $0 \in B^\sharp$, and $\nu(\varpi) = \nu(t_2)/p$.
2. In the proof of Theorem 9.105.47, check that $\sum_{r \ge 0}c_r = p\Delta$. *Hint:* $(p - 1)\sum_{r \ge 0}p^{-r} = p$.
3. Show that Lemma 9.105.46, part 2, with $B' = B$ follows from part 1 alone. *Hint:* then $c = 0$, and $\operatorname{dist}(T, B) \ge \min(\operatorname{dist}(T, B^{1/p}), \operatorname{dist}(T, B))$ is trivial.
4. In the proof of Theorem 9.105.50, show that Steps 2 and 5 alone give $s_{N+1} - s_N \le p\chi'$ for all $N$, and explain why this is not a contradiction. *Hint:* bounded gaps are compatible with $s_N \to \infty$, as in Theorem 9.105.11.
5. Let $B_0 \subseteq \hat F$ be admissible, and let $t \in \hat F$ be purely inseparable over $B_0$. Assume (H). Show that $t \in B_0$. *Hint:* $t \in P(B_0)$, and use Corollary 9.105.48.
6. Show that the row "R_bi, swapped cont" of Example 9.101.31 lies in $X_1$, without Theorem 9.105.50. *Hint:* Corollary 9.103.20, part 1, and Lemma 9.101.4.
7. Let $p = 2$, and assume (H). Show that the loss $p(\chi_\infty - \chi(L))$ of Corollary 9.105.48 for $B = L$ is at most the loss $pC(\hat F)/(p - 1)$ of Theorem 9.105.8. *Hint:* Lemma 9.105.38, part 5, and Exercise 1.
8. Let $L \subseteq B_1 \subseteq B_2 \subseteq \cdots$ be finite separable extensions in $\hat F$ under (H), with $B_{N+1} = B_N(\theta_{N+1})$ and $\theta_{N+1}^p - \theta_{N+1} \in B_N$. Show that only finitely many $N$ have $|\operatorname{dist}(\theta_{N+1}, B_N)| \ge 1$. *Hint:* Theorem 9.105.41 and $\chi(B_N) \le \chi_\infty < \infty$.

### What this section does not prove

1. It does not prove M on R_bi, so it does not prove CP3'.
2. It does not decide Question 9.101.10, whether R_bi is empty, or whether $F_\pi$ lies in (O).
3. It does not prove Krasner approximability of $t_1$ at $\delta = 2$, even for Artin-Schreier designs.
4. It does not prove (N1), Corollary 9.105.51, part 5, Corollary 9.105.52 for M, or Corollary 9.105.53, parts 1 and 2, without Lemma 9.100.5. Status note: Lemma 9.100.5 is proved in Section 9.100. "Relative to Lemma 9.100.5" names only its reading status: it rests on Theorem 4.6.15, part 1, the second route of Chapter 4, which has had no outside reading (Remark 4.6.17). Only its Lean form `LemmaQFChoices` is open.
5. It does not treat $F_\pi$ at $p = 2$ outside the hypotheses of Theorem 9.105.26.
6. It does not edit the sections whose statements this section changes, except for one sentence in Remark 9.104.16, part 1. Question 9.101.23 and the rows of Example 9.101.31 named in Corollary 9.105.51, part 2, are answered here.
7. It does not formalize any statement in Lean.

### The next step

The open part of CP3' is M on R_bi, and every field of R_bi has $\delta = 2$. The budget of Part G is infinite there (Remark 9.105.54). The most concrete next step is a budget for $\delta = 2$: a quantity attached to admissible subfields of $\hat F$ whose $p$-basis is $x$, finite at $\hat F$, that each level of the Galois tower of a weak $t_1$ must spend. A second route is Question 9.101.26 on R_bi. A third route decides Question 9.101.10. A negative answer gives CP3' at once (Corollary 9.105.53, part 4). For a positive answer, the first test is whether $F_\pi$ lies in (O).

### Status

- Every statement of Parts A to G is a result of this project, checked line by line in a separate reading. Each status line above names its outside inputs.
- The repairs found in that reading, which we apply: a numerical repair in Lemma 9.105.20 and in Theorem 9.105.23; a citation repair in Theorem 9.105.26; citation and wording repairs in Corollary 9.105.27; two repairs in Proposition 9.105.28; the hypothesis (H$_\theta$) carries its own name, so that it does not clash with (H) of Part G; the citation of Lemma 9.8.2 for $t_1 \in C_L$ in the paragraph before Lemma 9.105.46; the title of Corollary 9.105.48 and the comparison after it, which compares with Theorem 9.105.8 only at $p = 2$; the answer to Question 9.101.23 in Corollary 9.105.51, part 2; and the status of $F_\pi$ after Corollary 9.105.53, where R_bi has no known member.
- Written for this section: the comparisons with earlier sections, the paragraph on towers after Corollary 9.105.52, the last two sentences of Remark 9.105.54, which are an interpretation, and the exercises.
- Left out: several further claims on the spectrum, on designs and on changes of base, whose proofs were not complete; a statement that the class R_bi contains $F_\pi$; and every use of Proposition 9.101.8. No proof here uses [KT18, Lemma 2.4], (LOC), (LOC*), or Proposition 9.101.9, part 1, at $\delta = 2$.
- Relativity: the M parts, (N1) and Corollary 9.105.53, parts 1 and 2, are relative to Lemma 9.100.5, through Corollary 9.100.17 or Corollary 9.101.27. Status note: Lemma 9.100.5 is proved in Section 9.100. "Relative to Lemma 9.100.5" names only its reading status: it rests on Theorem 4.6.15, part 1, the second route of Chapter 4, which has had no outside reading (Remark 4.6.17). Only its Lean form `LemmaQFChoices` is open. Corollary 9.105.27, part 3, is relative to Proposition 9.102.24, so to Theorem 4.1.2 ([Kuh10]) and Theorem 9.10.9. The rest uses only [BGR], [EP] and [Kuh-book], as named in the status lines.
- Lean: not formalized. No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has one idea, used at two levels. At $\delta = 1$ there is exactly one inseparable direction, $\varpi = t_2^{1/p}$, and every admissible field $B$ knows it only to a finite precision $\chi(B)$. Parts E and F show that an Artin-Schreier step with defect raises this precision, so a design with $\delta = 1$ has steps of finite total depth, and $t_1$ is Krasner approximable. Part G turns the same idea into a quantitative form of $\hat F \cap P(B) = B$. The closed perfect hull of $B$ can beat $B$ at approximating elements of $\hat F$ only by $p$ times the budget that $B$ has not spent. Weakness forces each level of the Galois tower of $t_1$ to beat the level below it, so each level spends a part of the budget. A finite budget allows this only finitely often. So $X_1$ is empty, and the open part of CP3' moves to $\delta = 2$.

- [BGR] S. Bosch, U. Güntzer and R. Remmert, Non-Archimedean Analysis, Springer, 1984. Used: Section 2.3.3, the equivalence of norms on a finite-dimensional vector space over a complete field, in Part B.
- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: a complete field of rank one is henselian, and a finite extension of a henselian field satisfies the fundamental equality, in Part E and through Lemma 9.105.40 in Parts F and G.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: a finite extension of a complete field of rank one is complete, in the paragraph after Definition 9.105.37 and in Lemma 9.105.49.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: only through Theorem 4.1.2 and Proposition 9.102.24, in Corollary 9.105.27, part 3.
- [KT18] K. S. Kedlaya and M. Temkin, Endomorphisms of power series fields and residue fields of Fargues-Fontaine curves, Proc. Amer. Math. Soc. 146 (2018), 489-495. Not used as an input.

Cross-references: Section 4.1 (Theorem 4.1.2), Section 9.8 (Definition 9.8.1, Lemmas 9.8.2 and 9.8.19), Section 9.10 (Theorem 9.10.9), Section 9.11 (Theorems 9.11.3 and 9.11.10), Section 9.62, Section 9.69, Section 9.80 (Definition 9.80.1, Setting 9.80.11), Section 9.100 (Lemma 9.100.5, Corollary 9.100.17), Section 9.101 (Definition 9.101.1, Lemmas 9.101.3 and 9.101.4, Corollary 9.101.5, Proposition 9.101.9, part 3, Questions 9.101.10, 9.101.23 and 9.101.26, Remark 9.101.22, Corollary 9.101.27, Example 9.101.31), Section 9.102 (Proposition 9.102.24), Section 9.103 (Lemma 9.103.3, Proposition 9.103.7, Corollaries 9.103.13 and 9.103.20), Section 9.104 (Theorem 9.104.8, Proposition 9.104.12, Remarks 9.104.13 and 9.104.16).
