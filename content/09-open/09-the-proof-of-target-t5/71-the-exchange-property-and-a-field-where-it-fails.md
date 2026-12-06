---
title: "The exchange property on tau = 1 and a field where it fails"
nodes: []
sources: [Kap42, Te, MR84, KT18]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The exchange property on $\tau = 1$ and a field where it fails

A closure operator has the *exchange property* if $y \in \operatorname{cl}(w) \setminus \operatorname{cl}(\emptyset)$ always gives $w \in \operatorname{cl}(y)$. The algebraic closure has it. The operator $u \mapsto \operatorname{cl}(u)$ of Definition 9.8.1 takes the closure of an algebraic closure, and for it the property is not automatic. On the class (O1) the statement (N1) is exactly the exchange property at the pair $(t_1, t_2)$ (Remark 9.55.4). One route to the case $\tau = 1$ of T5-R combines the termination statement (TERM) of Definition 9.24.17 with an exchange property inside $F^h$: (TERM) gives a henselian good pair, and exchange at that pair gives a contradiction. For this route we must know which form of exchange is true, and how strong it is.

This section answers both questions. Part A lists the forms of exchange that the case $\tau = 1$ can use (Definition 9.71.1) and says what each form gives (Proposition 9.71.2). Section 9.66 proves that each henselian good pair of a field of (O) with $\tau = 1$ breaks exchange (Proposition 9.66.13), so these statements need no extra hypothesis. Part A also recalls the closure form of exchange for every pair $y \in \operatorname{cl}(w) \setminus \operatorname{cl}(\emptyset)$ (Proposition 9.71.3), and it shows that the $p$-degree cannot see exchange (Proposition 9.71.4). Part B builds an explicit field $F_{ex}$ of the data of T5-R with $\tau = 1$ in which exchange fails at $(t_1, t_2)$ itself (Theorem 9.71.8). It is the main result of the section. Its construction is a tower of additive polynomials $X^{q_n} - zX$ whose degrees $q_n$ grow, with a bounded radius of approximation. So exchange for all data of T5-R with $\tau = 1$ is false. Part C shows that condition (C) and FIN fail on $F_{ex}$ (Theorem 9.71.9), and that $t_1$ is Krasner approximable over $L_{t_2}$ (Theorem 9.71.10). So $F_{ex}$ lies in (O) only in (O1-K), and exactly when M fails for it (Corollary 9.71.11). The form of exchange that the route can use is the form (EX-O) restricted to (O), and under (TERM) this form is equivalent to the statement that (O) has no field with $\tau = 1$ (Corollary 9.71.12). Part C ends with an obstruction to cell 3 for $F_{ex}$: a good pair that generates $F_{ex}$ needs a base with no algebraic gap (Proposition 9.71.13). Part D compares the construction with the literature and with earlier sections, and it lists the routes to M for $F_{ex}$ (Remark 9.71.17).

The section does not decide whether M holds for $F_{ex}$. If M fails for $F_{ex}$, then $F_{ex}$ lies in (O1-K), and it is a counterexample to T5-R and to (N1). The section refers to earlier sections only by number.

### Setting

We keep the data of Target T5 (Definition 9.1.1) and the notation of Sections 9.1, 9.7, 9.8, 9.10, 9.11, 9.24, 9.46 and 9.55. So $K_0 = k(x)$, $\Gamma = \bigoplus_i \mathbb{Z}\nu(x_i)$, $E = K_0(t_1)$ and $U = K_0(t_2) = k(x, t_2)$. The field $\mathbb{M}$ is a big field (Section 9.8). For $S \subseteq \mathbb{M}$, $\operatorname{cl}(S)$ is the closure of $K_0(S)^{ac}$ in $\mathbb{M}$, and for $u \in \mathbb{M}$, $L_u$ is the closure of $K_0(u)$ (Definition 9.8.1). Henselizations $h(\cdot)$ are taken in $\mathbb{M}$. We put $N(U) = h(U)$, and $A(U)$ is the set of the elements of $F^h$ that are algebraic over $U$ (Section 9.7). For a complete field $L \subseteq \hat F$, $S_L$ is the set of the elements of $\hat F$ that are separable algebraic over $L$ (Section 9.16). FIN at $U$ is the statement $[A(U) : N(U)] < \infty$ (Question 9.7.4, part 1). The derivation $\partial_1$ of $F$ over $k(x, t_2)$ has $\partial_1t_1 = 1$, and $\partial_2$ is the derivation of $F$ over $k(x, t_1)$ with $\partial_2t_2 = 1$ (Section 9.11).

The classes (O), (O1), (O1-K), (O1-W), (O1-W, disc), (O1-W, cont) and (O1-bi) are those of Definition 9.10.15, Theorem 9.11.17 and Sections 9.13, 9.46 and 9.55. So (O1) is the set of the fields of (O) with $\tau(F) = 1$ and $F \subseteq \operatorname{cl}(t_2)$. The data are *bi-closed* if $F \subseteq \operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$. (N1) says that the data of each field of (O) with $\tau(F) = 1$ are bi-closed, and (N1') says that no field of (O1-W, cont) has $F \not\subseteq \operatorname{cl}(t_1)$ (Section 9.46). Henselian good pairs and (TERM) are those of Definition 9.24.17.

For $y, w \in \mathbb{M}$, *exchange at $(y, w)$* is the statement: if $y \in \operatorname{cl}(w) \setminus \operatorname{cl}(\emptyset)$, then $w \in \operatorname{cl}(y)$. Exchange *fails* at $(y, w)$ if $y \in \operatorname{cl}(w) \setminus \operatorname{cl}(\emptyset)$ and $w \notin \operatorname{cl}(y)$.

Section 9.66 has the facts on henselian good pairs that Part A uses. For data of T5-R, a henselian good pair of $F^h$ is a henselian good pair for $N_2$ (the Setting of Section 9.66). Let $F$ lie in (O) with $\tau(F) = 1$. Then $(F, x) \in (\mathrm O)_G$ (Proposition 9.66.7, part 1), and each henselian good pair $(t'_1, t'_2)$ for $N_2$ has $t'_1 \in \operatorname{cl}(t'_2) \setminus \operatorname{cl}(\emptyset)$ and $t'_2 \notin \operatorname{cl}(t'_1)$ (Corollary 9.66.11, part 2, whose proof uses Corollary 9.66.9). So exchange fails at each henselian good pair of a field of (O) with $\tau = 1$. If also $F \subseteq \operatorname{cl}(t_2)$, it also fails at $(t'_1, t_2)$ (Proposition 9.66.13, parts 1 and 2).

### Part A. Forms of exchange and what they give

We first fix the forms of exchange that the case $\tau = 1$ can use. They differ only in the set of pairs $(y, w)$ at which they ask for exchange.

**Definition 9.71.1 (forms of exchange).**

- (EX-all): exchange at every pair $(y, w)$ of elements of $\mathbb{M}$.
- (EX-un), the *unrestricted form*: for all data of T5-R with $\tau(F) = 1$, and for all $y, w \in F^h$, exchange at $(y, w)$.
- (EX-O): for each datum of T5-R whose field $F$ lies in (O) and has $\tau(F) = 1$, and for all $y, w \in F^h$ with $y \in \operatorname{cl}(w) \setminus \operatorname{cl}(\emptyset)$, we have $w \in \operatorname{cl}(y)$. So (EX-O) is (EX-un) restricted to the fields of (O).
- (EX-N1): exchange at $(t_1, t_2)$ for each field of (O1).
- (EX-hgp): for each field $F$ of (O) with $\tau(F) = 1$ and each henselian good pair $(t'_1, t'_2)$ for $N_2 = F^h$, exchange at $(t'_1, t'_2)$.
- (EX-cont): exchange at $(t_1, t_2)$ for each field of (O1) on which $\partial_1$ is continuous.

The forms are ordered:
$$\text{(EX-all)} \Rightarrow \text{(EX-un)} \Rightarrow \text{(EX-O)} \Rightarrow \text{(EX-N1)} \text{ and (EX-hgp)}, \qquad \text{(EX-N1)} \Rightarrow \text{(EX-cont)}.$$

The first sentence of (EX-O) is the definition of (EX-O) in Part F of Section 9.66, word for word. So the two sections use the same (EX-O).

Status: a definition of this project from the ex research notes, checked by the referee report on them.

This statement is not in Lean.

Each arrow restricts the set of pairs. For (EX-O) $\Rightarrow$ (EX-N1), let $F$ lie in (O1). Then $F$ lies in (O) and $\tau(F) = 1$ (Theorem 9.11.17), and $t_1, t_2 \in F \subseteq F^h$. Also $t_1 \in F \subseteq \operatorname{cl}(t_2)$, and $t_1 \notin \operatorname{cl}(\emptyset)$ because $\lambda_1 < \infty$ on (O) (Theorem 9.10.16, part 3, and Proposition 9.8.6). For (EX-O) $\Rightarrow$ (EX-hgp), a henselian good pair lies in $N_2 = F^h$.

**Proposition 9.71.2 (what each form gives).**

1. (EX-N1) is equivalent to (N1), and (EX-cont) is equivalent to (N1').
2. (EX-O) implies (N1). (EX-O), together with (TERM) at each field of (O) with $\tau = 1$, implies that (O) has no field with $\tau = 1$. If also (TERM) holds on all data of T5-R with $\tau = 2$, then (O) is empty, and T5-R holds. This is Corollary 9.66.14.
3. (EX-hgp) holds if and only if no field of (O) with $\tau = 1$ has a henselian good pair for $N_2$.
4. Assume (TERM) at each field of (O) with $\tau = 1$. Then the following are equivalent: (EX-O); (EX-hgp); (O) has no field with $\tau = 1$.
5. (EX-un) and (EX-all) are false.
6. Let $F$ lie in (O1), with data that are not bi-closed. Then exchange fails at $(t_1, t_2)$. So (EX-O) implies that each field of (O1) lies in (O1-bi). On a field of (O1-bi), exchange holds at $(t_1, t_2)$, and (EX-O) asks for exchange at the other pairs of $F^h$.

Status: a result of this project from the ex research notes, checked by the referee report on them. Part 2 is Corollary 9.66.14. Parts 3 and 4 rest on Corollary 9.66.11, part 2, and the equivalence of (EX-O) with the emptiness of (O) on $\tau = 1$ in part 4 is the remark after Corollary 9.66.14. We use the repair R4 of the report: part 5 rests only on Theorem 9.71.8, and the remark on Temkin's examples moves to Remark 9.71.14.

This statement is not in Lean.

*Proof.* (1) Let $F$ lie in (O) with $\tau(F) = 1$. By Lemma 9.8.5, $F \subseteq \operatorname{cl}(t_1)$ or $F \subseteq \operatorname{cl}(t_2)$. The class (O) does not change under the swap of $t_1$ and $t_2$ (Theorem 9.11.17), and the swap does not change bi-closedness. So (N1) holds if and only if the data of each field of (O1) are bi-closed. For a field of (O1), the data are bi-closed if and only if $t_2 \in \operatorname{cl}(t_1)$ (Proposition 9.55.3, part 3). On (O1) we have $t_1 \in \operatorname{cl}(t_2) \setminus \operatorname{cl}(\emptyset)$, as in the text after Definition 9.71.1. So exchange at $(t_1, t_2)$ on a field of (O1) says exactly $t_2 \in \operatorname{cl}(t_1)$, and (EX-N1) is (N1). This is Remark 9.55.4. On (O1-K) the derivation $\partial_1$ is not continuous (Theorem 9.11.17). So the fields of (O1) with $\partial_1$ continuous are the fields of (O1-W, cont). On such a field, $t_2 \in \operatorname{cl}(t_1)$ holds if and only if $F \subseteq \operatorname{cl}(t_1)$, by Lemma 9.8.2, part 1. So (EX-cont) is (N1').

(2) (EX-O) implies (EX-N1), which is (N1) by part 1. This is also Corollary 9.66.14, part 1. The rest is Corollary 9.66.14, part 2. Its proof takes a field $F$ of (O) with $\tau(F) = 1$, uses (TERM) to get a henselian good pair for $N_2$, and applies (EX-O) to it. Exchange fails at that pair by Proposition 9.66.13, part 1, so (O) has no field with $\tau = 1$.

(3) Let $F$ lie in (O) with $\tau(F) = 1$, and let $(t'_1, t'_2)$ be a henselian good pair for $N_2$. By the Setting (Proposition 9.66.7, part 1, and Corollary 9.66.11, part 2), $t'_1 \in \operatorname{cl}(t'_2) \setminus \operatorname{cl}(\emptyset)$ and $t'_2 \notin \operatorname{cl}(t'_1)$. So exchange fails at $(t'_1, t'_2)$, and (EX-hgp) holds exactly when there is no such pair.

(4) (EX-O) implies (EX-hgp) by Definition 9.71.1. Assume (EX-hgp), and let $F$ lie in (O) with $\tau(F) = 1$. Then $F$ lies in cell 4 (Definition 9.10.15) and $\lambda_1 < \infty$ (Theorem 9.10.16, part 3). So the hypothesis of (TERM) holds for $F$ (Proposition 9.24.18, parts 1 and 3), and $N_2$ has a henselian good pair. This contradicts part 3. So (O) has no field with $\tau = 1$. If (O) has no field with $\tau = 1$, then (EX-O) holds, because it asks for nothing. This is the remark after Corollary 9.66.14.

(5) The field of Theorem 9.71.8 gives data of T5-R with $\tau = 1$ and two elements $t_1, t_2 \in F \subseteq F^h$ at which exchange fails (Theorem 9.71.8, part 7). So (EX-un) is false, and (EX-all) is false.

(6) Let $F$ lie in (O1), with data that are not bi-closed. Then $F \subseteq \operatorname{cl}(t_2)$ and $F \not\subseteq \operatorname{cl}(t_1)$. So $t_2 \notin \operatorname{cl}(t_1)$, by Lemma 9.8.2, part 1. Also $t_1 \in \operatorname{cl}(t_2) \setminus \operatorname{cl}(\emptyset)$. So exchange fails at $(t_1, t_2)$, and (EX-O) cannot hold. On a field of (O1-bi) we have $t_2 \in \operatorname{cl}(t_1)$, so exchange holds at $(t_1, t_2)$. $\square$

So the only form of exchange that the route through (TERM) can use is (EX-O), and Theorem 9.71.8 shows that it cannot be widened to all data of T5-R with $\tau = 1$. Corollary 9.71.12 states the consequences.

The next proposition is the closure form of Proposition 9.55.3, parts 1 to 4, for any pair. Section 9.66 states and proves it as Proposition 9.66.13, part 4. We restate it here in the numbered form that Proposition 9.71.4 and Theorem 9.71.8 use.

**Proposition 9.71.3 (the closure form for any pair).** Let $y, w \in \mathbb{M}$ with $y \in \operatorname{cl}(w) \setminus \operatorname{cl}(\emptyset)$. Put $\lambda_y = \operatorname{dist}(y, \operatorname{cl}(\emptyset))$. Then $\lambda_y < \infty$, $w$ is transcendental over $K_0$, and some $a \in K_0(w)^{ac}$ has $\nu(y - a) > \lambda_y$. For each such $a$:

1. $\operatorname{cl}(a) = \operatorname{cl}(w)$, and $\operatorname{cl}(y) \subseteq \operatorname{cl}(w)$.
2. There is an isometric field isomorphism $\hat\psi : \operatorname{cl}(y) \to \operatorname{cl}(w)$ with $\hat\psi = \mathrm{id}$ on $\operatorname{cl}(\emptyset)$ and $\hat\psi(y) = a$.
3. $w \in \operatorname{cl}(y)$ if and only if $\operatorname{cl}(y) = \operatorname{cl}(w)$.
4. If $w \notin \operatorname{cl}(y)$, then $\varphi = \hat\psi^{-1}$ is an isometric field embedding of $\operatorname{cl}(w)$ into itself over $\operatorname{cl}(\emptyset)$, and it is not surjective. The element $\varphi(w)$ is algebraic over $K_0(y)$ and transcendental over $K_0$.

Status: a result of this project from the ex research notes, checked by the referee report on them. It is Proposition 9.66.13, part 4. We use the repair R4 of the report: the distance is called $\lambda_y$.

This statement is not in Lean.

*Proof.* This is Proposition 9.66.13, part 4, with its parts numbered. The proof there shows that $w \notin \operatorname{cl}(\emptyset)$, so that $w$ is transcendental over $K_0$, and that $K_0(a)^{ac} = K_0(w)^{ac}$. It gets $\lambda_y < \infty$, the element $a$ and the map $\hat\psi$ from Lemma 9.8.3, parts 1 and 2. It uses the pair $(y, w)$ only through $y \in \operatorname{cl}(w) \setminus \operatorname{cl}(\emptyset)$. $\square$

So the isometry type of $\operatorname{cl}(y)$ over $\operatorname{cl}(\emptyset)$ is the same as that of $\operatorname{cl}(w)$ in both cases, whether exchange holds at $(y, w)$ or not.

The next tool one might try is the $p$-degree. It does not see exchange either.

**Proposition 9.71.4 (the $p$-degree is symmetric).** Let $y, w \in \mathbb{M}$ with $y \in \operatorname{cl}(w) \setminus \operatorname{cl}(\emptyset)$. Then $[L_y : L_y^p] = [L_w : L_w^p]$, and this number is at most $p^{m+1}$.

Status: a result of this project from the ex research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* Step 1: $L_y \cong L_a$. Take $a$ and $\hat\psi$ as in Proposition 9.71.3. The map $\hat\psi$ fixes $K_0$ and maps $y$ to $a$. So it maps $K_0(y)$ onto $K_0(a)$. It is isometric, so it maps the closure $L_y$ of $K_0(y)$ onto the closure $L_a$ of $K_0(a)$. A field isomorphism keeps the $p$-degree, so $[L_y : L_y^p] = [L_a : L_a^p]$.

Step 2: $L_a$ and $L_w$ have a common finite extension. The elements $a$ and $w$ are transcendental over $K_0$, and each is algebraic over $K_0$ of the other, because $K_0(a)^{ac} = K_0(w)^{ac}$ (proof of Proposition 9.66.13, part 4). Let $C$ be the closure of $K_0(a, w)$ in $\mathbb{M}$. The field $L_a(w)$ is a finite extension of the complete field $L_a$ of rank one, so it is complete. It contains $K_0(a, w)$, so $C \subseteq L_a(w)$. Also $C$ is a field that contains $L_a$ and $w$, so $L_a(w) \subseteq C$. So $C = L_a(w)$ is finite over $L_a$. In the same way $C = L_w(a)$ is finite over $L_w$.

Step 3: finite extensions keep the $p$-degree. For $u \in \mathbb{M}$ transcendental over $K_0$, the field $K_0(u) = k(x, u)$ is purely transcendental of transcendence degree $m + 1$ over the perfect field $k$, so its $p$-degree is $p^{m+1}$. It is dense in $L_u$, so $[L_u : L_u^p] \le p^{m+1}$ by Lemma 9.62.1, part 1. Now let $L'/L$ be a finite extension of fields of characteristic $p$ with $[L : L^p] < \infty$. Then
$$[L' : L^p] = [L' : L'^p]\,[L'^p : L^p] = [L' : L]\,[L : L^p].$$
The Frobenius map $c \mapsto c^p$ is an isomorphism of $L'$ onto $L'^p$ that maps $L$ onto $L^p$, so $[L'^p : L^p] = [L' : L]$. Hence $[L' : L'^p] = [L : L^p]$. With Step 2 this gives $[L_a : L_a^p] = [C : C^p] = [L_w : L_w^p]$, and Step 1 finishes the proof. $\square$

So a criterion for exchange in terms of the $p$-degrees of $L_y$ and $L_w$ cannot exist. Lemma 9.62.1 bounds $[\hat F : \hat F^p]$, and it is the right tool for $\tau$ and for $p$-bases of $\hat F$, but not for exchange.

The derivations see a little more. If exchange fails at $(t_1, t_2)$, they constrain the second coordinate.

**Remark 9.71.5 (derivations at an exchange failure).** Assume the data of T5-R, and let exchange fail at $(t_1, t_2)$, so that $F \subseteq \operatorname{cl}(t_2)$ and $F \not\subseteq \operatorname{cl}(t_1)$.

1. $S_{L_{t_1}}$ is not dense in $\hat F$.
2. $\delta_2 = \operatorname{dist}(t_2, K_0(t_1)^{ac})$ is finite, $\partial_2$ is bounded with the constant $\delta_2$, so it is continuous, and $t_2 \notin \hat F^p(x, t_1)$.

So an exchange failure at $(t_1, t_2)$ has $\partial_2$ continuous, and $\partial_1$ may be continuous or not. The derivation criterion constrains only the second coordinate. On (O1-W, cont) the set $S_{L_{t_2}}$ is not dense, and the derivations give nothing about exchange there.

Status: part 1 is a result of this project from the ex research notes, checked by the referee report on them. Part 2 is a result of this project from the referee report on the ex research notes (repair R3). The notes had it only as a heuristic, relative to [KT18, Lemma 2.4]. Part 2 needs no outside input. So Section 9.104, which refutes the forward direction of [KT18, Lemma 2.4] (b) in characteristic $p$, does not affect it.

This statement is not in Lean.

*Proof.* (1) $L_{t_1} \subseteq \operatorname{cl}(t_1)$ (Lemma 9.8.2, part 4). The field $\operatorname{cl}(t_1)$ is algebraically closed, so it contains $S_{L_{t_1}}$. It is closed, so it contains the closure of $S_{L_{t_1}}$. It does not contain $t_2 \in \hat F$. So $S_{L_{t_1}}$ is not dense in $\hat F$.

(2) This is Theorem 9.12.2, part 1, for $F \not\subseteq \operatorname{cl}(t_1)$, with Lemma 9.11.2, part 1. $\square$

### Part B. A field of the data of T5-R where exchange fails

We now build the field $F_{ex}$. The idea is as follows. Start with an element $t_1$ of a Hahn field at a finite distance $\zeta$ from $K_0$, as in Theorem 9.5.48. Build a tower $t_1 = s_0, s_1, s_2, \dots$ with $s_n^{q_n} - zs_n + c_n = s_{n-1}$, where the degrees $q_n$ grow very fast. Each step is a separable immediate extension of degree $q_n$ over the henselization. Then take $t_2$ as a pseudo-limit of the approximants $a_n = s_1 + m_1s_2 + \dots + m_{n-1}s_n$, with small monomials $m_j$ chosen so that the radii $\nu(t_2 - a_n)$ stay bounded. Three things happen.

- Each step of the tower passes a Krasner test with $t_2$. So all $s_n$ lie in $F^h$, and FIN fails at $E$.
- No element of $E^{ac}$ is as near to $t_2$ as the limit radius. The reason is that such an element would carry the whole tower, of unbounded degree, in a finite extension of $h(E)$. So $t_2 \notin \operatorname{cl}(t_1)$.
- Going down the tower, from $t_2$ back to $t_1$, each map $X \mapsto X^{q_n} - zX$ multiplies a small error by $z$. So there are $b_n$ algebraic over $U$ with $\nu(t_1 - b_n) > n\zeta$, and $t_1 \in \operatorname{cl}(t_2)$.

So exchange fails at $(t_1, t_2)$. Lemma 9.71.7, after the setting, explains why the degrees must grow: with a fixed degree, a bounded radius and the convergence $b_n \to t_1$ exclude each other.

**Setting 9.71.6 (the construction).** Let $m \ge 2$, let $k$ be algebraically closed of characteristic $p$, and let $\gamma_1, \dots, \gamma_m$ be real numbers that are linearly independent over $\mathbb{Q}$. Put $\Gamma = \bigoplus_i\mathbb{Z}\gamma_i$, $H = k((t^\Gamma))$ and $\mathbb{M} = k((t^{\mathbb{Q}\Gamma}))$, with the valuation $\nu$ given by the least exponent. Put $x_i = t^{\gamma_i}$ and $K_0 = k(x) \subseteq H \subseteq \mathbb{M}$. As in the text before Proposition 9.17.20, each monomial $t^\gamma$ with $\gamma \in \Gamma$ lies in $K_0$, and $H$ is henselian with the value group $\Gamma$ and the residue field $k$. The field $\mathbb{M}$ is complete and maximally complete, its value group is divisible and its residue field is algebraically closed, so it is algebraically closed [Kap42]. These are the facts of the Setting of Section 9.9, with $\Gamma$ in place of $\Gamma_0$. The group $\Gamma$ is dense in $\mathbb{R}$, because $m \ge 2$, and so is $N\Gamma$ for each $N \ge 1$. We take henselizations and algebraic closures in $\mathbb{M}$. We make the following choices.

- (a) $z \in \{x_1, x_1^{-1}\}$ with $\zeta = \nu(z) > 0$.
- (b) $q_1 \ge 16$ is a power of $p$, and $q_n = q_1^{2^{n-1}}$ for $n \ge 1$. Put $Q_0 = 1$ and $Q_n = q_1 \cdots q_n$. Then $q_n = q_{n-1}^2 > Q_{n-1}$ for $n \ge 2$, by induction on $n$.
- (c) $A_n(X) = X^{q_n} - zX$. Its nonzero roots are the roots of $X^{q_n - 1} = z$. So $A_n$ is an isoclinic additive polynomial over $K_0$ with the slope $\kappa_n = \zeta/(q_n - 1)$ (Definition 9.5.30). Let $W_n^A$ be its group of roots.
- (d) $\varepsilon_0 \in \Gamma$ with $0 < \varepsilon_0 < \zeta$, and for $j \ge 1$, $\varepsilon_j$ in the nonempty set $(\max(\varepsilon_{j-1}, \zeta - 1/j), \zeta) \cap Q_j\Gamma$. So $\varepsilon_0 < \varepsilon_1 < \cdots$, $\varepsilon_j \in Q_j\Gamma$, $0 < \varepsilon_j < \zeta$ and $\varepsilon_j \to \zeta$.
- (e) For $n \ge 0$ put $g_n = \sum_{j \ge n}t^{\varepsilon_j/Q_n}$, $\mu_n = \zeta/Q_n$ and $\sigma_n = \varepsilon_n/Q_n$. For $n \ge 1$ put $c_n = t^{\varepsilon_{n-1}/Q_{n-1}}$. Let $s_0 = g_0$, and for $n \ge 1$ let $s_n \in \mathbb{M}$ be a root of $A_n(X) = s_{n-1} - c_n$. Put $K^{(n)} = h(K_0(s_n))$.
- (f) For $n \ge 1$ choose $\theta_n \in \Gamma$ with $\kappa_n < \theta_n < \kappa_n + \zeta/q_n$. Put $m_0 = 1$ and $m_n = t^{\theta_1 + \dots + \theta_n}$ for $n \ge 1$.
- (g) $a_0 = 0$ and $a_n = \sum_{j=1}^n m_{j-1}s_j$ for $n \ge 1$. Put $\rho_n = \nu(a_{n+1} - a_n)$ for $n \ge 0$.
- (h) $t_2 \in \mathbb{M}$ is a pseudo-limit of $(a_n)$ (Theorem 9.71.8, part 2). Put $t_1 = g_0$, $E = K_0(t_1)$, $U = K_0(t_2)$, and $F_{ex} = F = K_0(t_1, t_2)$, with the restriction of $\nu$.

Status: a construction of this project from the ex research notes, checked by the referee report on them. We use the repair R4 of the report: the choice of $\varepsilon_0$ in (d), and the names $\theta_n$ and $\lambda_y$.

Lean: the setting is in Lean for one case: $m = 2$, $\gamma = (1, \sqrt2)$ and $z = x_1$, so $\zeta = 1$ (tamnd/singularity-lean#1167). The choices (b) to (g) are `Singularity.T5ExchangeFailureHahn.FexData`, with $q_1 = p^r \ge 16$, and `Singularity.T5ExchangeFailureHahn.FexSetting` adds (h) in the form $\nu(t_2 - a_n) = \nu(a_{n+1} - a_n)$ for each $n$. The Lean form uses the Hahn field `HahnSeries ℝ k` with $\nu$ = `orderTop` in place of $\mathbb{M}$, and it takes for $\Omega$ the algebraic closure of $F$ in this field. `Singularity.T5ExchangeFailureHahn.FexData.nonempty` (with $q_1 = p^4$) and `Singularity.T5ExchangeFailureHahn.FexData.nonempty_fexSetting` prove that the choices exist, if `HahnSeries ℝ k` is algebraically closed. `Singularity.T5HahnAlgClosed.hahnAlgClosed` proves that `HahnSeries ℝ k` is algebraically closed for each algebraically closed field $k$, in each characteristic (tamnd/singularity-lean#1198), so this condition holds. The pseudo-limit is `Singularity.T5ExchangeFailureHahn.pseudoLimit`, with `Singularity.T5ExchangeFailureHahn.orderTop_pseudoLimit_sub`. Setting 9.71.6 for other $m$, $\gamma$ and $z$ is not in Lean.

Each $g_n$ lies in $H$: for $j \ge n$ we have $\varepsilon_j/Q_n \in (Q_j/Q_n)\Gamma \subseteq \Gamma$. Also $c_n \in K_0$, because $\varepsilon_{n-1}/Q_{n-1} \in \Gamma$, and $m_n \in K_0$, because each $\theta_j \in \Gamma$. The set $\Gamma \cap (\kappa_n, \kappa_n + \zeta/q_n)$ is not empty because $\Gamma$ is dense. We will see that $F \subseteq \mathbb{M}$ is a field of the data of T5-R (Theorem 9.71.8, part 4). Then $\mathbb{M}$ contains the closure $\hat F$ of $F$, so it is a big field for $F$ (Section 9.8). By Lemma 9.8.2, part 2, and the text after Lemma 9.8.5, the closures $\operatorname{cl}$ of elements of $\hat F$, and $\tau(F)$, are the same in $\mathbb{M}$ as in any other big field. So we may compute $\operatorname{cl}$ in $\mathbb{M}$.

For example, let $p = 2$, $q_1 = 16$, $\gamma = (1, \sqrt2)$ and $z = x_1$, so $\zeta = 1$. Then $q_2 = 256$, $\kappa_1 = 1/15$ and $\kappa_2 = 1/255$, and $\theta_1$ is an element of $\mathbb{Z} + \mathbb{Z}\sqrt2$ between $1/15$ and $1/15 + 1/16$. The first step of the tower is $s_1^{16} - x_1s_1 = t_1 - c_1$, and Theorem 9.71.8, part 8, says that $a^* = t_2^{16} - x_1t_2 + c_1$ satisfies $\nu(t_1 - a^*) = 1 + \theta_1 + \sigma_2$.

**Lemma 9.71.7 (the arithmetic of the scheme).** Let $q_n$ be powers of $p$, let $z_n \in K_0$ with $\nu(z_n) > 0$, and put $A_n = X^{q_n} - z_nX$ and $\kappa_n = \nu(z_n)/(q_n - 1)$. Let $\sigma_n > 0$, let $m_n \in K_0$ with $m_0 = 1$, and put $\theta_n = \nu(m_n) - \nu(m_{n-1})$ and $\rho_n = \nu(m_n) + \sigma_{n+1}$ for $n \ge 1$.

1. Assume $\rho_n > \nu(m_{n-1}) + \kappa_n$ for each $n \ge 1$ (the Krasner margin of Step 4 below), and $\sum_n\sigma_n < \infty$. If $\sup_n\rho_n < \infty$, then $\sum_n\kappa_n < \infty$.
2. Let $n \ge 1$ and $v_n \in \mathbb{M}$, and assume the slope condition
$$\nu(v_n) + \sum_{i' = i+1}^{n}\nu(z_{i'}) > \kappa_i \qquad \text{for } 1 \le i \le n.$$
Then $\nu\big(A_1(A_2(\cdots A_n(v_n)\cdots))\big) = \nu(v_n) + \sum_{i=1}^n\nu(z_i)$. If the values $\nu(v_n)$ are bounded, this tends to $\infty$ if and only if $\sum_i\nu(z_i) = \infty$.
3. If $q_n \le q$ for all $n$, then $\sum_n\kappa_n < \infty$ forces $\sum_n\nu(z_n) < \infty$. So a bounded radius as in part 1 and a reverse approximation as in part 2 together need $\sup_nq_n = \infty$.

Status: a result of this project from the ex research notes, checked by the referee report on them. We use the repair R4 of the report: the reverse approximation is the one of Step 8 of the proof of Theorem 9.71.8, and part 2 states the slope condition. No proof of this section uses the lemma.

This statement is not in Lean.

*Proof.* (1) The margin says $\theta_n + \sigma_{n+1} > \kappa_n$. Since $\nu(m_n) = \sum_{j \le n}\theta_j$,
$$\rho_n = \sum_{j \le n}\theta_j + \sigma_{n+1} > \sum_{j \le n}(\kappa_j - \sigma_{j+1}) + \sigma_{n+1} \ge \sum_{j \le n}\kappa_j - \sum_j\sigma_j.$$
So a bound on $\rho_n$ bounds the partial sums of the positive numbers $\kappa_j$.

(2) Let $v \in \mathbb{M}$ with $\nu(v) > \kappa_i$. Then $(q_i - 1)\nu(v) > \nu(z_i)$, so $\nu(v^{q_i}) > \nu(z_iv)$, and $\nu(A_i(v)) = \nu(z_i) + \nu(v)$. Apply $A_n, A_{n-1}, \dots, A_1$ in turn. Before $A_i$ is applied, the value is $\nu(v_n) + \sum_{i' = i+1}^n\nu(z_{i'})$, which exceeds $\kappa_i$ by the slope condition. So each map adds $\nu(z_i)$.

(3) $\kappa_n \ge \nu(z_n)/(q - 1)$. $\square$

With $q_n = p$ and $z_n = z$ fixed, as in Theorems 9.5.48 and 9.58.7, we get $\sum\kappa_n = \infty$, so the radius tends to $\infty$ (Exercise 3). If the degree is fixed and $\nu(z_n)$ shrinks, the reverse approximation is lost. Growing degrees with a fixed $z$ give both properties. In Setting 9.71.6 we have $\nu(z_i) = \zeta > \kappa_i$ for every $i$, so the slope condition holds as soon as $\nu(v_n) > \kappa_n$.

**Theorem 9.71.8 (exchange fails in data of T5-R).** In Setting 9.71.6 the following hold.

1. (Tower.) For $n \ge 0$ and $d \in K_0$ we have $\nu(s_n - d) = \nu(g_n - d) < \mu_n$, and $s_n$ has the transcendental approximation type over $K_0$. Also $\nu(s_n) = \sigma_n$. For $n \ge 1$, $K^{(n)} = K^{(n-1)}(s_n)$ is separable and immediate of degree $q_n$ over $K^{(n-1)}$, the conjugates of $s_n$ over $K^{(n-1)}$ are the elements $s_n + w$ with $w \in W_n^A$, and $[K^{(n)} : K^{(0)}] = Q_n$.
2. (Radii.) $\rho_0 = \sigma_1$, and $\rho_n = \theta_1 + \dots + \theta_n + \sigma_{n+1}$ for $n \ge 1$. The sequence $(\rho_n)$ is strictly increasing, with the finite limit $\rho = \sum_{j \ge 1}\theta_j < \zeta/4$. For $n \ge 1$, $\rho_n > \nu(m_{n-1}) + \kappa_n$. The sequence $(a_n)$ has a pseudo-limit $t_2 \in \mathbb{M}$, and each pseudo-limit has $\nu(t_2 - a_n) = \rho_n$ for each $n \ge 0$.
3. (No algebraic point near $t_2$.) $\nu(t_2 - \alpha) < \rho$ for each $\alpha \in \operatorname{cl}(t_1)$. So $\operatorname{dist}(t_2, \operatorname{cl}(t_1)) = \rho$, the distance is not attained, and $t_2 \notin \operatorname{cl}(t_1)$.
4. (Data.) $x, t_1, t_2$ are data of Target T5 (Definition 9.1.1), with $\lambda_1 = \zeta$ and $\lambda_2 \le \rho_1 < \infty$. So they are data of T5-R.
5. (The tower lies in $F^h$.) $K^{(n)} \subseteq F^h$ for each $n$. So $[A(E) : N(E)] = \infty$, and FIN fails at $E = k(x, t_1)$.
6. ($t_1 \in \operatorname{cl}(t_2)$.) There are $b_n \in A(U)$ with $\nu(t_1 - b_n) = n\zeta + \theta_n + \sigma_{n+1}$ for $n \ge 1$. So $t_1 \in \operatorname{cl}(t_2) \setminus \operatorname{cl}(\emptyset)$, $F \subseteq \operatorname{cl}(t_2)$, and $\tau(F) = 1$.
7. (Exchange fails.) Exchange fails at $(t_1, t_2)$, and $t_1, t_2 \in F$. So (EX-un) is false. The data are not bi-closed. $A(U)$ is dense in $\hat F$, and $\partial_1$ is not continuous.
8. (Explicit transport.) Put $a^* = t_2^{q_1} - zt_2 + c_1 \in U$. Then $\nu(t_1 - a^*) = \zeta + \rho_1$, and $\zeta = \operatorname{dist}(t_1, \operatorname{cl}(\emptyset))$. So there is an isometric isomorphism $\operatorname{cl}(t_1) \to \operatorname{cl}(t_2)$ over $\operatorname{cl}(\emptyset)$ that maps $t_1$ to $a^*$. Its inverse is an isometric self-embedding of $\operatorname{cl}(t_2)$ over $\operatorname{cl}(\emptyset)$ that is not surjective, and it maps $a^*$ to $t_1$.

Status: a result of this project from the ex research notes, checked by the referee report on them. The report recomputed each step. We use the repair R4 of the report: the choice of $\varepsilon_0$ and the names of the symbols. The bound $\rho < \zeta/4$ in part 2 is the bound of the notes, $\rho \le 5\zeta/4$, sharpened by $\sigma_{n+1} \to 0$. The cited input is Lemmas 9.5.27, 9.5.44, 9.5.45 and 9.5.47, Lemma 9.8.2, Proposition 9.8.6, Proposition 9.55.7, part 1, and Proposition 9.71.3.

Lean: the theorem is in Lean in part, for the Lean form of Setting 9.71.6 (`Singularity.T5ExchangeFailureHahn.FexSetting`, see its Lean line). Of part 1, `Singularity.T5ExchangeFailureHahn.FexData.orderTop_s` proves $\nu(s_n) = \sigma_n$, by way of $\nu(s_n - g_n) \ge 1/Q_n$ (`Singularity.T5ExchangeFailureHahn.FexData.le_orderTop_s_sub_gs`) (tamnd/singularity-lean#1167). The degrees $[K^{(n)} : K^{(0)}] = Q_n$ are the named statement `Singularity.T5ExchangeFailureHahn.TowerDegree`, with $K^{(0)} = h(E)$ (tamnd/singularity-lean#1177). `Singularity.T5ExchangeFailureHahn.towerDegree_holds` proves it with no hypothesis (tamnd/singularity-lean#1191). Its proof is `Singularity.T5ExchangeFailureHahn.towerDegree_of_firstLevelAlgebraicDistance` (tamnd/singularity-lean#1188), with the named statement `Singularity.T5ExchangeFailureHahn.FirstLevelAlgebraicDistance`: each $\beta$ in `HahnSeries ℝ k` that is algebraic over $K_0$ has $\nu(t_1 - \beta) < 1$. This is the case of Lemma 9.5.47, part 2, and Lemma 9.6.1, part 1, that the proof uses. `Singularity.T5ExchangeFailureHahn.firstLevelAlgebraicDistance_holds` proves it with no hypothesis (tamnd/singularity-lean#1191). The Lean proof does not use the approximation type of $t_1$. It uses (M1) of Section 3.55, the best approximations of Kaplansky (Theorem 3 of [Kap42]), and the fact that each element of $h(K_0)$ has only finitely many support points below each real bound, as in Lemma 9.23.16, part 2. Of part 2, `Singularity.T5ExchangeFailureHahn.FexData.orderTop_an_succ_sub` proves the formula for $\rho_n$, and `Singularity.T5ExchangeFailureHahn.FexData.strictMono_rho` proves that $(\rho_n)$ is strictly increasing (tamnd/singularity-lean#1167). In place of $\rho < \zeta/4$, Lean proves only $\rho_n < 3$ (`Singularity.T5ExchangeFailureHahn.FexSetting.rho_lt_three`, tamnd/singularity-lean#1177). Step 4 of the proof is `Singularity.T5ExchangeFailureHahn.FexSetting.s_mem_henselization`: if $E \subseteq N \subseteq \Omega$ and $\alpha \in N$ has $\nu(\alpha - a_n) \ge \rho_n$ for each $n$, then $s_n \in h(N)$ for each $n$ (tamnd/singularity-lean#1177). Part 3 is in Lean in a weaker form: `Singularity.T5ExchangeFailureHahn.FexSetting.noAlgebraicPointNear_of` takes the degrees $[K^{(n)} : K^{(0)}] = Q_n$ as a hypothesis, and it proves $\nu(t_2 - \alpha) < 3$ for each $\alpha \in \Omega$ algebraic over $E$, so $t_2 \notin \operatorname{cl}(t_1)$, and `Singularity.T5ExchangeFailureHahn.noAlgebraicPointNear_of_towerDegree` proves from `TowerDegree` the named statement `Singularity.T5ExchangeFailureHahn.NoAlgebraicPointNear` (tamnd/singularity-lean#1177). `Singularity.T5ExchangeFailureHahn.noAlgebraicPointNear_holds` proves this statement with no hypothesis (tamnd/singularity-lean#1191). Of part 4, Lean has `Singularity.T5ExchangeFailureHahn.FexSetting.isValueIndependent` (the values of $x_1, x_2$), `Singularity.T5ExchangeFailureHahn.FexSetting.hasFiniteDistance_u₁` ($\nu(t_1 - d) < \zeta$ for each $d \in K_0$, so $\lambda_1 < \infty$), and `Singularity.T5ExchangeFailureHahn.FexSetting.transcendental_u₂` and `Singularity.T5ExchangeFailureHahn.FexSetting.hasFiniteDistance_u₂` ($t_2$ is transcendental over $E$ and $\lambda_2 < \infty$, from $t_2 \notin \operatorname{cl}(t_1)$) (tamnd/singularity-lean#1167). The immediacy of $K_0(t_1)/K_0$ is `Singularity.T5ExchangeFailureHahn.FexSetting.isImmediateOver_first`. That $t_1$ is transcendental over $K_0$ and that $K_0(t_1)/K_0$ is immediate is the named statement `Singularity.T5ExchangeFailureHahn.FirstLevelImmediate`, and `Singularity.T5ExchangeFailureHahn.firstLevelImmediate_holds` proves it with no hypothesis (tamnd/singularity-lean#1191). The immediacy of $F/E$ is the named statement `Singularity.T5ExchangeFailureHahn.SecondLevelImmediate` (tamnd/singularity-lean#1177). `Singularity.T5ExchangeFailureHahn.secondLevelImmediate_holds` proves it with no hypothesis, through `Singularity.T5ExchangeFailureHahn.FexSetting.isImmediateOver_second` (tamnd/singularity-lean#1193). In this proof, Step 2 is `Singularity.T5ExchangeFailureHahn.FexSetting.exists_gam_aeval_s` and Step 5 is `Singularity.T5ExchangeFailureHahn.FexSetting.exists_lt_rho`. Part 5, in the form `Singularity.T5ExchangeFailure.IsAlgebraicPartInfinite`, is `Singularity.T5ExchangeFailureHahn.FexSetting.towerInHenselization_of`, from the same degrees and Step 4 with $\alpha = t_2$, and `Singularity.T5ExchangeFailureHahn.towerInHenselization_of_towerDegree` proves from `TowerDegree` the named statement `Singularity.T5ExchangeFailureHahn.TowerInHenselization` (tamnd/singularity-lean#1177). `Singularity.T5ExchangeFailureHahn.towerInHenselization_holds` proves this statement with no hypothesis (tamnd/singularity-lean#1191). Of part 6, the elements $b_n$ algebraic over $U$ with $\nu(t_1 - b_n) = n\zeta + \theta_n + \sigma_{n+1}$ are `Singularity.T5ExchangeFailureHahn.FexSetting.reverseApproximation_of`, and `Singularity.T5ExchangeFailureHahn.reverseApproximation_holds` proves the named statement `Singularity.T5ExchangeFailureHahn.ReverseApproximation` with no hypothesis (tamnd/singularity-lean#1174). The Lean proof uses only that each $A_i$ is additive, and it does not prove $b_n \in F^h$. From these $b_n$, `Singularity.T5ExchangeFailureHahn.FexSetting.isInClosure` proves $F \subseteq \operatorname{cl}(t_2)$ (tamnd/singularity-lean#1167). `Singularity.T5ExchangeFailureHahn.FexSetting.isExchangeFailureField` collects these parts as `Singularity.T5ExchangeFailure.IsExchangeFailureField`. `Singularity.T5ExchangeFailureHahn.exchangeFailureFieldExists_of_towerDegree` proves the named statement `Singularity.T5ExchangeFailure.ExchangeFailureFieldExists`, with $k$ an algebraic closure of $\mathbb{F}_p$, from four hypotheses: `Singularity.T5CoefficientCriterion.HahnAlgClosed` ([Kap42]), `TowerDegree`, `SecondLevelImmediate` and `Singularity.T5ExchangeFailureHahn.ClosureFormFails` (Theorem 9.71.9, part 4) (tamnd/singularity-lean#1177). Of these four, only `ClosureFormFails` is still open: `HahnAlgClosed` is `Singularity.T5HahnAlgClosed.hahnAlgClosed` (tamnd/singularity-lean#1198), and `TowerDegree` and `SecondLevelImmediate` are proved above. So `Singularity.T5HahnAlgClosed.exchangeFailureFieldExists_of_closureFormFails` proves `ExchangeFailureFieldExists` from `ClosureFormFails` alone (tamnd/singularity-lean#1198). The shortest route at present is `Singularity.T5ExchangeFailureHahn.exchangeFailureFieldExists_of_leaves` (tamnd/singularity-lean#1203). It proves `ExchangeFailureFieldExists` for each prime $p$ from four named statements, which are not proved: `Singularity.T5ExchangeFailureHahn.CriterionPartThree` (Theorem 9.11.3, part 3, the parts that the proof uses), `Singularity.T5ExchangeFailureHahn.AlgebraicPartSeparable` (Theorem 9.16.2, part 1), `Singularity.T5ExchangeFailureHahn.AlgebraicPartLinearDisjoint` (Theorem 9.16.2, part 3, the first claim) and `Singularity.T5ExchangeFailureHahn.SecondLevelTowerDegree` (Theorem 9.71.9, part 2, for the elements $r_n$ of Step 8). Each of these four is stated for the Lean form of Setting 9.71.6. The Lean line of Theorem 9.71.9 gives the steps. The other claims of parts 1, 2, 4 and 6, the limit $\rho$ and the distance of part 3, and parts 7 and 8 are not in Lean.

*Proof.* We go in eleven steps. Steps 0 and 1 build the tower over $K_0$. Steps 2 and 3 control the radii and give $t_2$. Step 4 is the key Krasner lemma, and Step 5 uses it to keep $t_2$ out of $\operatorname{cl}(t_1)$. Steps 6 and 7 check the data and put the tower into $F^h$. Step 8 goes back down the tower from $t_2$ to $t_1$. Steps 9 and 10 draw the conclusions.

Step 0: the elements $g_n$. For $j \ge n$ the exponents $\varepsilon_j/Q_n$ lie in $\Gamma$, and they increase strictly to $\mu_n$. So Lemma 9.5.47 applies to $g_n$ with $\delta = \mu_n$: we have $\nu(g_n - d) < \mu_n$ for each $d \in K_0$, the element $g_n$ is transcendental over $K_0$, $K_0(g_n)/K_0$ is immediate, and the approximation type of $g_n$ over $K_0$ is transcendental. Also $\nu(g_n) = \varepsilon_n/Q_n = \sigma_n < \mu_n$. In characteristic $p$ and for a power $q$ of $p$ we have $(\sum_ea_et^e)^q = \sum_ea_e^qt^{qe}$ in $\mathbb{M}$, as in the proof of Theorem 9.5.48. So
$$g_n^{q_n} = \sum_{j \ge n}t^{\varepsilon_j/Q_{n-1}} = g_{n-1} - t^{\varepsilon_{n-1}/Q_{n-1}} = g_{n-1} - c_n,$$
and hence
$$A_n(g_n) = g_{n-1} - c_n - zg_n.$$
Here $\nu(zg_n) = \zeta + \sigma_n > \zeta \ge \zeta/Q_{n-1} = \mu_{n-1}$.

Step 1: part 1. We show $\nu(s_n - g_n) \ge \mu_n$ by induction on $n$. For $n = 0$ we have $s_0 = g_0$. Let $n \ge 1$, and put $\Delta_n = s_n - g_n$. The polynomial $A_n$ is additive, so
$$A_n(\Delta_n) = A_n(s_n) - A_n(g_n) = (s_{n-1} - c_n) - (g_{n-1} - c_n - zg_n) = (s_{n-1} - g_{n-1}) + zg_n.$$
By induction and Step 0, $\nu(A_n(\Delta_n)) \ge \mu_{n-1} = q_n\mu_n$. Suppose $\nu(\Delta_n) < \mu_n$. We have $\mu_n = \zeta/Q_n \le \zeta/q_n < \kappa_n$, so $(q_n - 1)\nu(\Delta_n) < (q_n - 1)\kappa_n = \zeta$. So $\nu(\Delta_n^{q_n}) < \nu(z\Delta_n)$, and $\nu(A_n(\Delta_n)) = q_n\nu(\Delta_n) < q_n\mu_n$. This is a contradiction. So $\nu(s_n - g_n) \ge \mu_n$.

Now let $d \in K_0$. Then $\nu(g_n - d) < \mu_n \le \nu(s_n - g_n)$, so $\nu(s_n - d) = \nu(g_n - d) < \mu_n$. Lemma 9.5.44, with $s = g_n$ and $s' = s_n$, shows that $s_n$ has the transcendental approximation type over $K_0$. Also $\nu(s_n) = \nu(g_n) = \sigma_n$, because $\nu(s_n - g_n) \ge \mu_n > \sigma_n$.

Let $n \ge 1$. We apply Lemma 9.5.45 with $\Omega' = \mathbb{M}$, $K = K_0$, $A = A_n$, $c = c_n$ and $s = s_n$. Its hypotheses hold: $A_n$ is isoclinic with the slope $\kappa_n$, and $\nu(s_n - d) < \mu_n < \kappa_n$ for each $d \in K_0$. Here $u = A_n(s_n) + c_n = s_{n-1}$. So $K^{(n)} = h(K_0(s_n)) = h(K_0(s_{n-1}))(s_n) = K^{(n-1)}(s_n)$, this extension is separable and immediate of degree $q_n$, and the conjugates of $s_n$ over $K^{(n-1)}$ are the elements $s_n + w$ with $w \in W_n^A$. Multiplying the degrees gives $[K^{(n)} : K^{(0)}] = Q_n$.

Two more facts follow. First, $K_0 \subseteq K^{(0)}$ and $s_j \in K^{(j)} \subseteq K^{(n)}$ for $j \le n$, so $a_n \in K^{(n)}$. Second, each $K^{(n)}$ is immediate over $K_0$: $E/K_0$ is immediate (Step 0), $h(E)/E$ is immediate, and so is each step of the tower. So the union $K^\infty = \bigcup_nK^{(n)}$ has the value group $\Gamma$ and the residue field $k$, and it is algebraic over $E$. Here $K^{(0)} = h(E)$, because $s_0 = t_1$.

Step 2: the radii. We have $a_1 - a_0 = s_1$ and $a_{n+1} - a_n = m_ns_{n+1}$. So $\rho_0 = \sigma_1$ and $\rho_n = \nu(m_n) + \sigma_{n+1} = \theta_1 + \dots + \theta_n + \sigma_{n+1}$. For $n \ge 1$,
$$\rho_n - \rho_{n-1} = \theta_n + \sigma_{n+1} - \sigma_n > \kappa_n - \sigma_n > \kappa_n - \mu_n > 0,$$
because $\sigma_{n+1} > 0$, $\sigma_n < \mu_n$ and $\mu_n = \zeta/Q_n < \zeta/(q_n - 1) = \kappa_n$. So $(\rho_n)$ is strictly increasing. Next, $\theta_j < \kappa_j + \zeta/q_j < 2\zeta/(q_j - 1)$. Since $q_1 \ge 16$, $q_2 \ge 256$ and $q_j \ge 65536$ for $j \ge 3$, with $q_{j+1} = q_j^2$,
$$\sum_{j \ge 1}\theta_j < 2\zeta\Big(\frac1{15} + \frac1{255} + \frac1{65535} + \cdots\Big) < 0.15\,\zeta < \frac\zeta4.$$
In particular $\nu(m_n) < \zeta/4$ for each $n$. Also $0 < \sigma_{n+1} < \mu_{n+1} = \zeta/Q_{n+1} \to 0$. So $\rho_n \to \rho = \sum_j\theta_j < \zeta/4$. Finally, for $n \ge 1$,
$$\rho_n = \nu(m_{n-1}) + \theta_n + \sigma_{n+1} > \nu(m_{n-1}) + \kappa_n,$$
because $\theta_n > \kappa_n$. We call this the *Krasner margin* at $n$.

Step 3: the element $t_2$. Since $\nu(a_{n+1} - a_n) = \rho_n$ increases strictly, $(a_n)$ is a pseudo Cauchy sequence. The field $\mathbb{M}$ is maximally complete, so $(a_n)$ has a pseudo-limit $t_2 \in \mathbb{M}$ [Kap42]. For a pseudo-limit, $\nu(t_2 - a_n) = \nu(a_{n+1} - a_n) = \rho_n$ for each $n$ (Definition 3.58.1, part 2). This proves part 2.

Step 4: a Krasner lemma for the tower. Let $\alpha \in \mathbb{M}$ with $\nu(\alpha - a_n) \ge \rho_n$ for each $n \ge 1$, and put $N_\alpha = h(K_0(t_1, \alpha))$. We claim that $K^{(n)} \subseteq N_\alpha$ for each $n$. We use induction on $n$. First, $K^{(0)} = h(E) \subseteq N_\alpha$. Let $n \ge 1$ and $K^{(n-1)} \subseteq N_\alpha$. We have $a_n = a_{n-1} + m_{n-1}s_n$ with $a_{n-1} \in K^{(n-1)}$ and $0 \ne m_{n-1} \in K_0$. So $K^{(n-1)}(a_n) = K^{(n-1)}(s_n) = K^{(n)}$, the minimal polynomial $g$ of $a_n$ over $K^{(n-1)}$ is separable, and by Step 1 its roots are the elements $a_{n-1} + m_{n-1}(s_n + w) = a_n + m_{n-1}w$ with $w \in W_n^A$. Each root other than $a_n$ has the distance $\nu(m_{n-1}w) = \nu(m_{n-1}) + \kappa_n$ from $a_n$. By the Krasner margin of Step 2, $\nu(\alpha - a_n) \ge \rho_n > \nu(m_{n-1}) + \kappa_n$. Lemma 9.5.27, with $\Omega = \mathbb{M}$, $H = N_\alpha$, $B = K^{(n-1)}$, the polynomial $g$, $\eta = a_n$ and $y = \alpha$, gives $a_n \in N_\alpha$. So $s_n = (a_n - a_{n-1})/m_{n-1} \in N_\alpha$, and $K^{(n)} \subseteq N_\alpha$.

Step 5: part 3. Let $\alpha \in \operatorname{cl}(t_1)$, and suppose $\nu(t_2 - \alpha) \ge \rho$. The field $E^{ac}$ is dense in $\operatorname{cl}(t_1)$ (Definition 9.8.1), so there is $\alpha' \in E^{ac}$ with $\nu(\alpha' - \alpha) > \rho$. Then $\nu(\alpha' - t_2) \ge \rho > \rho_n = \nu(t_2 - a_n)$, so $\nu(\alpha' - a_n) = \rho_n$ for each $n$. By Step 4, $K^{(n)} \subseteq h(E(\alpha'))$ for each $n$. The field $h(E)(\alpha')$ is finite over the henselian field $h(E)$, so it is henselian, and it contains $E(\alpha')$. So $h(E(\alpha')) \subseteq h(E)(\alpha')$. Hence
$$Q_n = [K^{(n)} : h(E)] \le [h(E)(\alpha') : h(E)] \le [E(\alpha') : E]$$
for each $n$. This contradicts $Q_n \to \infty$. So $\nu(t_2 - \alpha) < \rho$ for each $\alpha \in \operatorname{cl}(t_1)$. Each $a_n$ lies in $K^{(n)} \subseteq E^{ac} \subseteq \operatorname{cl}(t_1)$, and $\nu(t_2 - a_n) = \rho_n \to \rho$. So $\operatorname{dist}(t_2, \operatorname{cl}(t_1)) = \rho$, and the distance is not attained. In particular $t_2 \notin \operatorname{cl}(t_1)$.

Step 6: part 4. By Step 0 with $n = 0$, $t_1 = g_0$ is transcendental over $K_0$, $E/K_0$ is immediate, and $\lambda_1 = \operatorname{dist}(t_1, K_0) = \mu_0 = \zeta$ (Lemma 9.5.47, part 1).

The element $t_2$ over $K^\infty$. Let $P \in K^\infty[X]$ be nonzero, and write $P = c\prod_i(X - \alpha_i)$ with $\alpha_i \in E^{ac} \subseteq \operatorname{cl}(t_1)$. By Step 5, $\beta_i = \nu(t_2 - \alpha_i) < \rho$. So $P(t_2) \ne 0$, and $t_2$ is transcendental over $K^\infty$, in particular over $E$. Take $n$ with $\rho_n > \max_i\beta_i$. Then $\nu(a_n - \alpha_i) = \beta_i$, and
$$\frac{t_2 - \alpha_i}{a_n - \alpha_i} = 1 + \frac{t_2 - a_n}{a_n - \alpha_i}, \qquad \nu\Big(\frac{t_2 - a_n}{a_n - \alpha_i}\Big) = \rho_n - \beta_i > 0.$$
So $P(t_2) = P(a_n)(1 + \epsilon)$ with $\nu(\epsilon) > 0$, and $P(a_n) \in K^\infty$.

The extension $K^\infty(t_2)/K^\infty$ is immediate. Each nonzero element of $K^\infty(t_2)$ is a quotient $P(t_2)/R(t_2)$. For $n$ large it equals $(P(a_n)/R(a_n))(1 + \epsilon')$ with $\nu(\epsilon') > 0$ and $P(a_n)/R(a_n) \in K^\infty$. So its value lies in $\Gamma$. If its value is $0$, its residue is the residue of an element of $K^\infty$, which lies in $k$.

So $F = E(t_2) \subseteq K^\infty(t_2)$ has the value group $\Gamma$ and the residue field $k$, and $F/K_0$ and $F/E$ are immediate. The valuation of $F$ is the restriction of $\nu$. It has rank one, and it is trivial on $k$. The values $\gamma_i$ of the $x_i$ are linearly independent over $\mathbb{Q}$. So all items of Definition 9.1.1 hold.

Now we show $\lambda_2 \le \rho_1$. Let $e \in E$ with $\nu(t_2 - e) \ge \rho_1$. Since $\nu(t_2 - a_1) = \rho_1$, we get $\nu(e - a_1) \ge \rho_1 > \kappa_1$, by the Krasner margin at $n = 1$. The element $a_1 = s_1$ has the conjugates $s_1 + w$, $w \in W_1^A$, over $K^{(0)}$, at the distance $\kappa_1$ from $s_1$. Lemma 9.5.27, with $H = B = K^{(0)}$ and $y = e \in E \subseteq K^{(0)}$, gives $s_1 \in K^{(0)}$. This contradicts $[K^{(1)} : K^{(0)}] = q_1 > 1$. So $\nu(t_2 - e) < \rho_1$ for each $e \in E$, and $\lambda_2 \le \rho_1 < \infty$.

Step 7: part 5. Step 4 with $\alpha = t_2$ applies by part 2, and $N_{t_2} = h(K_0(t_1, t_2)) = F^h$. So $K^{(n)} \subseteq F^h$ for each $n$. Each element of $K^{(n)}$ is algebraic over $E$, so $K^{(n)} \subseteq A(E)$. Also $N(E) = h(E) = K^{(0)}$. So $[A(E) : N(E)] \ge [K^{(n)} : K^{(0)}] = Q_n$ for each $n$, and FIN fails at $E$.

Step 8: part 6. This step goes back down the tower. Fix $n \ge 1$.

Polynomials. For $0 \le j \le n$ put $A^{(j,n)}(Y) = A_{j+1}(A_{j+2}(\cdots A_n(Y)\cdots))$, with $A^{(n,n)}(Y) = Y$. Define $S_{n,j} \in K_0[X]$ by downward recursion:
$$S_{n,n} = X, \qquad S_{n,j-1} = A_j(S_{n,j}) + c_j \quad (1 \le j \le n).$$
Since $s_{j-1} = A_j(s_j) + c_j$, downward induction gives $S_{n,j}(s_n) = s_j$. Since each $A_j$ is additive, downward induction also gives
$$S_{n,j}(X + Y) = S_{n,j}(X) + A^{(j,n)}(Y).$$
Indeed, $S_{n,j-1}(X + Y) = A_j(S_{n,j}(X) + A^{(j,n)}(Y)) + c_j = S_{n,j-1}(X) + A^{(j-1,n)}(Y)$. Put
$$R_n = \sum_{j=1}^nm_{j-1}S_{n,j}, \qquad D_n = \sum_{j=1}^nm_{j-1}A^{(j,n)}.$$
Then $R_n(s_n) = \sum_jm_{j-1}s_j = a_n$ and $R_n(s_n + Y) = a_n + D_n(Y)$. In particular $R_n(X) = R_n(0) + D_n(X)$, with $R_n(0) \in K_0$.

The expansion of $A^{(j,n)}$. For $S \subseteq \{j+1, \dots, n\}$ put $d(S) = \prod_{i \in S}q_i$ and
$$\ell_j(S) = \sum_{i \in \{j+1, \dots, n\} \setminus S}\ \prod_{i' \in S,\ i' < i}q_{i'}.$$
We claim
$$A^{(j,n)}(Y) = \sum_{S \subseteq \{j+1, \dots, n\}}\pm z^{\ell_j(S)}\,Y^{d(S)},$$
with some signs $\pm$. For $j = n$ both sides are $Y$. Let the claim hold for $j$, with $1 \le j \le n$. Then $A^{(j-1,n)}(Y) = (A^{(j,n)}(Y))^{q_j} - zA^{(j,n)}(Y)$. In characteristic $p$, $(\sum_Sb_SY^{d(S)})^{q_j} = \sum_Sb_S^{q_j}Y^{q_jd(S)}$. So the first term gives, for each $S \subseteq \{j+1, \dots, n\}$, the set $S \cup \{j\}$ with the degree $d(S \cup \{j\}) = q_jd(S)$ and the exponent $q_j\ell_j(S)$. The second term gives the set $S$ with the exponent $\ell_j(S) + 1$. The closed formula gives the same two values: if $j \in S'$ and $S' = S \cup \{j\}$, each $i \notin S'$ with $i > j$ has $j$ in its product, so $\ell_{j-1}(S') = q_j\ell_j(S)$; if $j \notin S$, the index $i = j$ adds the empty product $1$, so $\ell_{j-1}(S) = \ell_j(S) + 1$. This proves the claim. Each index of $\{j+1, \dots, n\} \setminus S$ contributes at least $1$ to $\ell_j(S)$, so
$$\ell_j(S) \ge |\{j+1, \dots, n\} \setminus S|,$$
and $\ell_j(S) = 0$ only for $S = \{j+1, \dots, n\}$. The degrees $d(S)$ are pairwise distinct. Indeed, let $S \ne S'$, let $i$ be the largest element of the symmetric difference, and let $i \in S$. The sets agree above $i$; let $T$ be their common part above $i$. Then
$$d(S') \le \Big(\prod_{i' < i}q_{i'}\Big)\prod_{i'' \in T}q_{i''} = Q_{i-1}\prod_{i'' \in T}q_{i''} < q_i\prod_{i'' \in T}q_{i''} \le d(S),$$
because $q_i > Q_{i-1}$.

The coefficients of $D_n$. Write $D_n(Y) = \sum_db_dY^d$. Each $A^{(j,n)}$ is additive, so $D_n$ is additive, and each degree $d$ is a power of $p$. A set $S$ contributes to $A^{(j,n)}$ only if $S \subseteq \{j+1, \dots, n\}$. So the largest degree is $d(\{2, \dots, n\}) = Q_n/q_1$, and it occurs only for $j = 1$, with the coefficient $m_0 = 1$, because $A^{(1,n)}$ is a composition of monic polynomials. So $D_n$ is monic of degree $Q_n/q_1$. The linear coefficient comes from $S = \emptyset$, with $\ell_j(\emptyset) = n - j$:
$$e_n := b_1 = \sum_{j=1}^nm_{j-1}(-z)^{n-j}.$$
The term $j = n$ has the value $\nu(m_{n-1}) < \zeta/4$, and each term $j < n$ has a value at least $\zeta$, because $\nu(m_{j-1}) \ge 0$. So $\nu(e_n) = \nu(m_{n-1})$. In particular $e_n \ne 0$. The derivative of $D_n$ is $e_n$, so $D_n$ is separable, and its roots form a group $W_n$ with $Q_n/q_1$ elements. For $d = d(S) > 1$, the coefficient $b_d$ is a sum of terms $\pm m_{j-1}z^{\ell_j(S)}$, so $\nu(b_d) \ge 0$.

The roots of $D_n$. Let $\omega_n$ be the largest of the numbers $(\nu(e_n) - \nu(b_d))/(d - 1)$ over the degrees $d > 1$ with $b_d \ne 0$, and put $\omega_n = -\infty$ if there is no such $d$ (this is the case $n = 1$). We claim $\omega_n < \kappa_n$. Let $d = d(S) > 1$ with $b_d \ne 0$. If $n \in S$, then $d \ge q_n$, and the quotient is at most $\nu(m_{n-1})/(q_n - 1) < (\zeta/4)/(q_n - 1) < \kappa_n$. If $n \notin S$, then $S \ne \emptyset$, so each $j$ that contributes to $b_d$ has $j < n$, and $n \in \{j+1, \dots, n\} \setminus S$. So $\ell_j(S) \ge 1$, $\nu(b_d) \ge \zeta > \nu(e_n)$, and the quotient is negative.

Each $w \in W_n \setminus \{0\}$ has $\nu(w) \le \omega_n$. Otherwise, for each $d > 1$ with $b_d \ne 0$,
$$\nu(b_dw^d) - \nu(e_nw) = \nu(b_d) - \nu(e_n) + (d - 1)\nu(w) > 0,$$
so $\nu(D_n(w)) = \nu(e_nw) < \infty$, and $D_n(w) \ne 0$.

A root of $D_n(Y) = t_2 - a_n$. Put $c'_n = t_2 - a_n$, so $\nu(c'_n) = \rho_n$. The field $\mathbb{M}$ is algebraically closed, and $D_n$ is additive. So the roots of $D_n(Y) - c'_n$ form one coset of $W_n$. Choose a root $v_n$ in it with the largest value. We have
$$D_n(Y) - c'_n = \prod_{w \in W_n}(Y - v_n - w), \qquad D_n(Y) = Y\prod_{w \in W_n \setminus \{0\}}(Y - w).$$
At $Y = 0$ the first identity gives $\nu(c'_n) = \sum_{w \in W_n}\nu(v_n + w) = \sum_{w \in W_n}\nu(v_n - w)$, since $W_n = -W_n$. The second gives $e_n = \prod_{w \ne 0}(-w)$, so $\nu(e_n) = \sum_{w \ne 0}\nu(w)$. Let $w \ne 0$. Then $\nu(v_n - w) \ge \min(\nu(v_n), \nu(w))$, and $\nu(v_n - w) \le \nu(v_n)$ by the choice of $v_n$, because $v_n - w$ is in the same coset. So $\nu(v_n - w) = \min(\nu(v_n), \nu(w))$: this is clear if $\nu(v_n) \ne \nu(w)$, and if they are equal, both bounds give $\nu(v_n)$. Hence
$$\rho_n = \nu(v_n) + \sum_{w \ne 0}\min(\nu(v_n), \nu(w)) \le \nu(v_n) + \nu(e_n),$$
that is, $\nu(v_n) \ge \rho_n - \nu(m_{n-1}) = \theta_n + \sigma_{n+1} > \kappa_n > \omega_n$. So $\min(\nu(v_n), \nu(w)) = \nu(w)$ for each $w \ne 0$, the inequality is an equality, and
$$\nu(v_n) = \theta_n + \sigma_{n+1}.$$

The elements $r_n$. Put $r_n = s_n + v_n$. Then $R_n(r_n) = a_n + D_n(v_n) = a_n + c'_n = t_2$. So $r_n$ is a root of $R_n(X) - t_2 \in U[X]$, which is monic of degree $Q_n/q_1$. Its derivative is $e_n \ne 0$, so it is separable, and its roots are the elements $r_n + w$ with $w \in W_n$, at the distance $\nu(w) \le \omega_n$ from $r_n$ for $w \ne 0$. By Step 7, $s_n \in F^h$, and $\nu(s_n - r_n) = \nu(v_n) > \omega_n$. Lemma 9.5.27, with $H = F^h$, $B = U$, the polynomial $R_n(X) - t_2$, $\eta = r_n$ and $y = s_n$, gives $r_n \in F^h$. So $r_n \in A(U)$. The set $A(U)$ is a field that contains $K_0$, and $S_{n,0} \in K_0[X]$. So $b_n := S_{n,0}(r_n) \in A(U)$.

The approximation of $t_1$. By the additivity formula,
$$t_1 - b_n = S_{n,0}(s_n) - S_{n,0}(s_n + v_n) = -A^{(0,n)}(v_n).$$
If $\nu(v) > \kappa_i$, then $\nu(v^{q_i}) > \nu(zv)$, and $\nu(A_i(v)) = \zeta + \nu(v)$. Now $\nu(v_n) > \kappa_n$, and after one map the value exceeds $\zeta > \kappa_i$ for every $i$. So we apply $A_n, A_{n-1}, \dots, A_1$ in turn, each map adds $\zeta$, and
$$\nu(t_1 - b_n) = n\zeta + \theta_n + \sigma_{n+1}.$$
This tends to $\infty$, and $b_n \in A(U) \subseteq U^{ac}$. So $\operatorname{dist}(t_1, K_0(t_2)^{ac}) = \infty$, and $t_1 \in \operatorname{cl}(t_2)$ by Lemma 9.8.2, part 3. Also $t_1 \notin \operatorname{cl}(\emptyset)$ by Proposition 9.8.6, since $\lambda_1 = \zeta < \infty$. The field $\operatorname{cl}(t_2)$ contains $K_0$, $t_1$ and $t_2$, so $F \subseteq \operatorname{cl}(t_2)$. Since $\tau(F) \ne 0$ (Proposition 9.8.6), $\tau(F) = 1$ (Definition 9.8.1).

Step 9: part 7. By parts 3 and 6, $t_1 \in \operatorname{cl}(t_2) \setminus \operatorname{cl}(\emptyset)$ and $t_2 \notin \operatorname{cl}(t_1)$. So exchange fails at $(t_1, t_2)$. Both elements lie in $F \subseteq F^h$, and by parts 4 and 6 the data are data of T5-R with $\tau(F) = 1$. So (EX-un) fails. The data are not bi-closed, because $t_2 \notin \operatorname{cl}(t_1)$ gives $F \not\subseteq \operatorname{cl}(t_1)$. The closure of $A(U)$ in $\hat F$ is a field. It contains $K_0$ and $t_2$, and it contains $t_1 = \lim b_n$. So it contains $F$, and it is $\hat F$. Proposition 9.55.7, part 1, which needs no outside input, gives that $\partial_1$ is not continuous.

Step 10: part 8. Take $n = 1$ in Step 8. Then $D_1(Y) = Y$, $R_1(X) = X$, $v_1 = t_2 - s_1$ with $\nu(v_1) = \rho_1 > \kappa_1$, $r_1 = t_2$, and $b_1 = S_{1,0}(t_2) = A_1(t_2) + c_1 = a^*$. Step 8 gives $\nu(t_1 - a^*) = \zeta + \rho_1$. By Proposition 9.8.6, $\operatorname{dist}(t_1, K_0^{ac}) = \lambda_1 = \zeta$. The field $K_0^{ac}$ is dense in $\operatorname{cl}(\emptyset)$, so $\operatorname{dist}(t_1, \operatorname{cl}(\emptyset)) = \zeta$, and $\nu(t_1 - a^*) > \zeta$. Proposition 9.71.3, parts 2 and 4, with $(y, w, a) = (t_1, t_2, a^*)$, gives the isometric isomorphism $\hat\psi : \operatorname{cl}(t_1) \to \operatorname{cl}(t_2)$ over $\operatorname{cl}(\emptyset)$ with $\hat\psi(t_1) = a^*$, and its inverse is a self-embedding of $\operatorname{cl}(t_2)$ that is not surjective, because $t_2 \notin \operatorname{cl}(t_1)$. $\square$

Compare this with the Krasner limit fields of Proposition 9.5.11 and Theorem 9.58.7. There the radius $\nu(t_2 - a_n)$ tends to $\infty$, so $t_2 \in \operatorname{cl}(t_1)$. Here the radius stays bounded, $t_2$ is a pseudo-limit and not a limit of the algebraic approximants, and Step 5 keeps it out of $\operatorname{cl}(t_1)$. The growing degrees make the reverse approximants $b_n$ converge to $t_1$ (Lemma 9.71.7).

### Part C. Condition (C), FIN and the class (O) on the field

The field $F_{ex}$ is a test field for (O). To place it, we need condition (C) of Theorem 9.5.22, the finiteness FIN at $U$, the side of (O1) given by Krasner approximability, and the cell. This part decides the first three, and it reduces the rest to M for $F_{ex}$. The first tool is a small extension of Lemma 9.5.45.

*A remark on Lemma 9.5.45.* The proof of Lemma 9.5.45 uses that $A$ is isoclinic only once: in part 1, to get $\nu(s + w - d) = \nu(s - d)$ for $d \in K$ and a root $w \ne 0$ of $A$, from $\nu(s - d) < \kappa = \nu(w)$. The set $W$ of the roots of $A$ is a group with $q$ elements because $A$ is additive and separable (proof of Lemma 9.5.31, part 1), and the separability of the minimal polynomial uses only $a_0 \ne 0$. So the proof of Lemma 9.5.45, parts 1 to 3, holds for each monic additive polynomial $A = X^q + a_{e-1}X^{p^{e-1}} + \dots + a_0X$ over $K$ with $q = p^e \ge p$ and $a_0 \ne 0$, if $\nu(s - d) < \nu(w)$ for each $d \in K$ and each root $w \ne 0$ of $A$. We use it in this form.

**Theorem 9.71.9 ((C) and FIN fail on the field).** In Setting 9.71.6, let $W_n$ be the group of the roots of $D_n$ (Step 8 of the proof of Theorem 9.71.8).

1. For $n \ge 2$, each $w \in W_n \setminus \{0\}$ has $\nu(w) > \mu_n$.
2. For $n \ge 2$, $h(K_0(r_n)) = N(U)(r_n)$, and this extension of $N(U) = h(U)$ is separable and immediate of degree $Q_n/q_1$.
3. $[A(U) : N(U)] = \infty$. So FIN fails at $U = k(x, t_2)$. With Theorem 9.71.8, part 5, FIN fails at both $k(x, t_1)$ and $k(x, t_2)$.
4. $t_1$ is transcendental over $L_{t_2}$, and (C) fails for $F$. Also $t_2$ is transcendental over $L_{t_1}$.
5. $\delta_2 = \operatorname{dist}(t_2, K_0(t_1)^{ac}) = \rho$. The derivation $\partial_2$ is bounded with the constant $\rho$, so it is continuous, and $t_2 \notin \hat F^p(x, t_1)$.
6. $[\hat F : \hat F^p] = p^{m+1}$, and $(x, t_2)$ is a $p$-basis of $\hat F$.
7. $t_1 \in \hat F^p(x)$.
8. If $\varepsilon_0 \in \Gamma \setminus p\Gamma$, then $t_1 \notin \hat F^p$. Such a choice is allowed in Setting 9.71.6, (d).

Status: a result of this project from the referee report on the ex research notes (repairs R1 and R3). The notes had parts 1 to 3 only as a heuristic. Its cited input is Steps 1 and 8 of the proof of Theorem 9.71.8, Lemma 9.5.44, the proof of Lemma 9.5.45, Lemma 9.11.11, and Theorems 9.12.2, 9.12.7, 9.16.2 and 9.58.2.

Lean: the claim of part 4 that (C) fails is the named statement `Singularity.T5ExchangeFailureHahn.ClosureFormFails`, for the Lean form of Setting 9.71.6, with (C) in its Lean form at each $t \in \Omega$ (`Singularity.T4ClosureForm.IsCompleteOverFirstLevelIn`) (tamnd/singularity-lean#1167). It is not proved, but Lean reduces it to four named statements. In Lean, $\hat F$ is the closure of $F$ in `HahnSeries ℝ k` (`Singularity.T5ExchangeFailureHahn.FexSetting.Fhat`), $\hat F^p(A)$ is `Singularity.T5ExchangeFailureHahn.FexSetting.powAdjoin`, and $L_u$ is `Singularity.T5ExchangeFailureHahn.Lu`. `Singularity.T5ExchangeFailureHahn.closureFormFails_of` proves `ClosureFormFails` from three named statements (tamnd/singularity-lean#1192): part 7 (`Singularity.T5ExchangeFailureHahn.FirstGeneratorInPowerField`), the first claim of part 4 (`Singularity.T5ExchangeFailureHahn.FirstGeneratorTranscendental`) and Theorem 9.11.3, part 3, in the parts that the proof uses (`Singularity.T5ExchangeFailureHahn.CriterionPartThree`). Its proof goes through Theorem 9.58.2, part 1, with $i = 1$ (`Singularity.T5ExchangeFailureHahn.FexSetting.criterion_first`, see the Lean line of Theorem 9.58.2). Part 7 is proved with no hypothesis: `Singularity.T5ExchangeFailureHahn.firstGeneratorInPowerField_holds` (tamnd/singularity-lean#1197). `Singularity.T5ExchangeFailureHahn.firstGeneratorTranscendental_of` proves the first claim of part 4 from three named statements (tamnd/singularity-lean#1197): (F1) of Section 6.1 for subfields of `HahnSeries ℝ k` (`Singularity.T5ExchangeFailureHahn.FiniteOverClosedIsClosed`), the consequence of Theorem 9.16.2, part 3, that $L_{t_2} \cdot A(U)$ is infinite over $L_{t_2}$ if $[A(U) : N(U)] = \infty$ (`Singularity.T5ExchangeFailureHahn.SeparablePartDegree`), and part 3 (`Singularity.T5ExchangeFailureHahn.AlgebraicPartInfiniteSecond`, in the form `Singularity.T5ExchangeFailure.IsAlgebraicPartInfinite`). `Singularity.T5ExchangeFailureHahn.closureFormFails_of_parts` combines these steps (tamnd/singularity-lean#1197). Then tamnd/singularity-lean#1203 proves or reduces these three statements. `Singularity.T5ExchangeFailureHahn.finiteOverClosedIsClosed_holds` proves (F1) with no hypothesis. `Singularity.T5ExchangeFailureHahn.separablePartDegree_of` proves `SeparablePartDegree` from Theorem 9.16.2, part 1 (`Singularity.T5ExchangeFailureHahn.AlgebraicPartSeparable`), and the first claim of Theorem 9.16.2, part 3 (`Singularity.T5ExchangeFailureHahn.AlgebraicPartLinearDisjoint`). `Singularity.T5ExchangeFailureHahn.algebraicPartInfiniteSecond_of` proves part 3 from the named statement `Singularity.T5ExchangeFailureHahn.SecondLevelTowerDegree`. This statement is the part of part 2 that the proof uses: for each $n \ge 2$ there is $r \in F^h$, algebraic over $U$, with $[N(U)(r) : N(U)] = Q_n/q_1$. So `ClosureFormFails` rests on four named statements, which are not proved: `CriterionPartThree`, `AlgebraicPartSeparable`, `AlgebraicPartLinearDisjoint` and `SecondLevelTowerDegree`. The existence of $F_{ex}$ rests on the same four (`Singularity.T5ExchangeFailureHahn.exchangeFailureFieldExists_of_leaves`, see the Lean line of Theorem 9.71.8). Parts 1, 5, 6 and 8, part 2 in the form stated, the claim of part 3 on FIN at $k(x, t_1)$, and the claim of part 4 that $t_2$ is transcendental over $L_{t_1}$ are not in Lean.

*Proof.* (1) Put $d_{top} = d(\{2, \dots, n\}) = Q_n/q_1$. Then $d_{top}\mu_n = \zeta/q_1$. Let $d < d_{top}$ with $b_d \ne 0$. Then $b_d$ is a sum of terms $\pm m_{j-1}z^{\ell_j(S)}$, with $S \subseteq \{j+1, \dots, n\}$ and $d(S) = d$. If $\ell_j(S) \ge 1$, the term has a value at least $\zeta$. If $\ell_j(S) = 0$, then $S = \{j+1, \dots, n\}$, so $d = Q_n/Q_j$, and $d < d_{top}$ forces $Q_j > q_1$, that is, $j \ge 2$. The term then has the value $\nu(m_{j-1}) \ge \theta_1 > \kappa_1 = \zeta/(q_1 - 1)$. So $\nu(b_d) > \zeta/q_1$ in both cases. Now let $w \ne 0$ be a root of $D_n$ with $\nu(w) \le \mu_n$. Then $(d_{top} - d)\nu(w) \le d_{top}\mu_n = \zeta/q_1$; if $\nu(w) \le 0$, the left side is not positive. So for each $d < d_{top}$ with $b_d \ne 0$,
$$\nu(b_dw^d) > \zeta/q_1 + d\nu(w) \ge d_{top}\nu(w) = \nu(w^{d_{top}}).$$
The top term has the strictly smallest value, so $D_n(w) \ne 0$. This is a contradiction.

(2) Let $d \in K_0$. By Step 8, $\nu(r_n - s_n) = \nu(v_n) = \theta_n + \sigma_{n+1} > \kappa_n > \mu_n$, and by Step 1, $\nu(s_n - d) < \mu_n$. So $\nu(r_n - d) = \nu(s_n - d) < \mu_n < \nu(w)$ for each $w \in W_n \setminus \{0\}$, by part 1. Lemma 9.5.44, with $s = s_n$ and $s' = r_n$, shows that $r_n$ has the transcendental approximation type over $K_0$. The polynomial $D_n$ has its coefficients in $K_0$, it is additive and monic of degree $Q_n/q_1 \ge q_2 \ge p$, and its linear coefficient is $e_n \ne 0$. Also $R_n(X) = D_n(X) + R_n(0)$ with $R_n(0) \in K_0$, and $R_n(r_n) = t_2$. So the remark before the theorem applies, with $\Omega' = \mathbb{M}$, $K = K_0$, $A = D_n$, $c = R_n(0)$, $s = r_n$ and $u = t_2$. It gives $h(K_0(r_n)) = h(U)(r_n)$, separable and immediate of degree $Q_n/q_1$ over $h(U) = N(U)$.

(3) By Step 8, $r_n \in A(U)$. Also $N(U) \subseteq A(U)$. So $N(U)(r_n) \subseteq A(U)$, and $[A(U) : N(U)] \ge Q_n/q_1$ for each $n \ge 2$.

(4) Put $L = L_{t_2}$. It is complete, and $L \subseteq \hat F$ (Lemma 9.8.2, part 4). Suppose $t_1$ is algebraic over $L$. Then $L(t_1)$ is finite over the complete field $L$ of rank one, so it is complete. It contains $F$, so $\hat F \subseteq L(t_1)$, and $\hat F$ is finite over $L$. Then $S_L \subseteq \hat F$ is finite over $L$. But $[S_L : L] = [A(U) : N(U)] = \infty$ by Theorem 9.16.2, part 3, and part 3. So $t_1$ is transcendental over $L$. By Theorem 9.71.8, part 7, $\partial_1$ is not continuous, so $t_1 \in \hat F^p(x, t_2)$ (Lemma 9.11.11, part 1). So Theorem 9.58.2, part 3, with $i = 1$, applies: (C) fails, and since $t_1 \notin \operatorname{cl}(\emptyset)$, $t_2$ is transcendental over $L_{t_1}$.

(5) The elements $a_n$ lie in $K^{(n)} \subseteq K_0(t_1)^{ac}$, with $\nu(t_2 - a_n) = \rho_n \to \rho$. By Theorem 9.71.8, part 3, $\nu(t_2 - \alpha) < \rho$ for each $\alpha \in K_0(t_1)^{ac} \subseteq \operatorname{cl}(t_1)$. So $\delta_2 = \rho$. Since $F \not\subseteq \operatorname{cl}(t_1)$, Theorem 9.12.2, part 1, gives the rest, with Lemma 9.11.2, part 1, for continuity.

(6) $\partial_1$ is not continuous and $F \not\subseteq \operatorname{cl}(t_1)$. So Theorem 9.12.2, part 5, applies.

(7) From $s_{j-1} = s_j^{q_j} - zs_j + c_j$ we get by induction on $n$
$$t_1 = s_0 = \sum_{j=1}^n(-z)^{j-1}(s_j^{q_j} + c_j) + (-z)^ns_n.$$
Each $s_j$ lies in $F^h \subseteq \hat F$ (Theorem 9.71.8, part 5), and $q_j$ is a power of $p$, so $s_j^{q_j} \in \hat F^p$. Each $c_j$ lies in $K_0 = k(x)$, and $k$ is perfect, so $c_j \in \hat F^p(x)$. Also $z = x_1^{\pm1}$. So $t_1 - (-z)^ns_n \in \hat F^p(x)$, and $\nu((-z)^ns_n) = n\zeta + \sigma_n \to \infty$. The field $\hat F^p$ is complete, and $\hat F^p(x)$ is finite over it, so $\hat F^p(x)$ is complete and closed in $\hat F$. Hence $t_1 \in \hat F^p(x)$.

(8) Let $\varepsilon_0 \in \Gamma \setminus p\Gamma$. The set $\Gamma \setminus p\Gamma$ contains $\gamma_1 + p\Gamma$, which is dense, so such a choice with $0 < \varepsilon_0 < \zeta$ exists. Then $\nu(t_1) = \nu(g_0) = \varepsilon_0 \notin p\Gamma$. If $t_1 \in \hat F^p$, then Theorem 9.12.7, part 1, with $c = 0 \in K_0^p$, gives $\nu(t_1) \in p\Gamma$. So $t_1 \notin \hat F^p$. $\square$

The approximants $b_n$ of Step 8 do more than put $t_1$ into $\operatorname{cl}(t_2)$. They are Krasner approximants of $t_1$ over $N(U)$. The tool is a count of the roots of the additive polynomial $A_1 \circ \dots \circ A_n$.

**Theorem 9.71.10 ($t_1$ is Krasner approximable over $L_{t_2}$).** In Setting 9.71.6, let $n \ge 1$, put $P = A^{(0,n)} = A_1 \circ \dots \circ A_n$, and let $b_n = S_{n,0}(r_n) \in A(U)$ and $W_n$ be as in Step 8 of the proof of Theorem 9.71.8.

1. $b_n$ is separable algebraic over $N(U)$. Its $N(U)$-conjugates are the elements $b_n + P(w)$ with $w \in W_n$, and distinct $w$ give distinct conjugates.
2. $\kappa_{N(U)}(b_n) < \nu(t_1 - b_n) = n\zeta + \theta_n + \sigma_{n+1}$.
3. $N(U)(b_n) = N(U)(r_n)$, and this field has the degree $Q_n/q_1$ over $N(U)$.

So $t_1$ is Krasner approximable over $N(U)$ by elements of $A(U)$, and over $L_{t_2}$ (Theorem 9.58.4, part 3). With Theorem 9.71.9, part 4, condition (i) of Theorem 9.58.6 holds for $F_{ex}$.

Status: a result of this project from the fex research notes, checked by the referee report on them. We use the repair R1 of the report. Without Theorem 9.71.9, part 2, the conjugates lie among the elements $b_n + P(w)$, and that part makes the list exact. The Krasner constant always carries the subscript $N(U)$, so that it does not clash with the slope $\kappa_n$. The report also checked the cases $n = 2$ and $n = 3$ by hand (Exercise 2).

This statement is not in Lean.

*Proof.* We write $\kappa_n = \zeta/(q_n - 1)$ for the slope of $A_n$, as in Setting 9.71.6, and $v_n$, $e_n$ and $\omega_n$ for the elements and numbers of Step 8 of the proof of Theorem 9.71.8. We use two facts from that step.

- (F1) If $v \in \mathbb{M}$ has $\nu(v) > \omega_n$, then $\nu(D_n(v)) = \nu(m_{n-1}) + \nu(v)$. Indeed, $D_n(Y) = e_nY\prod_{w \in W_n \setminus \{0\}}(1 - Y/w)$, each factor $1 - v/w$ has the value $0$ because $\nu(w) \le \omega_n < \nu(v)$, and $\nu(e_n) = \nu(m_{n-1})$.
- (F2) $\nu(t_1 - b_n) = n\zeta + \nu(v_n)$ and $\nu(v_n) = \theta_n + \sigma_{n+1}$ (Theorem 9.71.8, part 6).

For $n = 1$ we have $D_1 = Y$, $W_1 = \{0\}$ and $b_1 = a^* \in U$ (Step 10). So $b_1$ has no conjugate other than itself, and parts 1 to 3 are clear. Let $n \ge 2$.

Step 1: the kernel of $P$. The polynomial $P$ is additive and monic of degree $Q_n$. Its linear coefficient is the product of the linear coefficients of the $A_i$, that is $(-z)^n \ne 0$. So $P$ is separable, and its roots form a group $Z_n$ with $Q_n$ elements. From $P(Y) = Y\prod_{a \in Z_n \setminus \{0\}}(Y - a)$ we get $(-z)^n = \prod_{a \ne 0}(-a)$, so
$$\sum_{a \in Z_n \setminus \{0\}}\nu(a) = n\zeta. \tag{1}$$

Step 2: the level of a root of $P$. Let $a \in Z_n \setminus \{0\}$. Put $\alpha_j = A^{(j,n)}(a)$ for $0 \le j \le n$. So $\alpha_n = a$, $\alpha_{j-1} = A_j(\alpha_j)$, and $\alpha_0 = P(a) = 0$. Let $i$ be the least $j$ with $\alpha_j \ne 0$. Then $1 \le i \le n$. Also $\alpha_j \ne 0$ for each $j \ge i$, because $A_j(0) = 0$. Since $A_i(\alpha_i) = \alpha_{i-1} = 0$, the element $\alpha_i$ is a nonzero root of $A_i$, so $\nu(\alpha_i) = \kappa_i$. We claim that $\nu(\alpha_j) = \beta_j := \kappa_i/(q_{i+1}\cdots q_j)$ for $i \le j \le n$. We use induction on $j$. Let $j > i$ with $\nu(\alpha_{j-1}) = \beta_{j-1} \le \kappa_i < \zeta$, and put $v = \nu(\alpha_j)$. If $(q_j - 1)v \ge \zeta$, then $v > 0$, both terms of $\alpha_j^{q_j} - z\alpha_j$ have a value at least $\zeta + v > \zeta$, and $\nu(\alpha_{j-1}) > \zeta$. This is false. So $(q_j - 1)v < \zeta$. Then $\nu(\alpha_j^{q_j}) = q_jv < \zeta + v = \nu(z\alpha_j)$, so $\beta_{j-1} = q_jv$, and $v = \beta_j$. In particular $\nu(\alpha_j) \le \kappa_i$ for $j \ge i$.

Step 3: $D_n$ on the roots of $P$. Let $a$ and $i$ be as in Step 2. Then
$$D_n(a) = \sum_{j=1}^nm_{j-1}A^{(j,n)}(a) = \sum_{j=i}^nm_{j-1}\alpha_j.$$
The term $j = i$ has the value $\nu(m_{i-1}) + \kappa_i$. For $j > i$ the term has the value $\nu(m_{j-1}) + \beta_j > \nu(m_i) = \nu(m_{i-1}) + \theta_i > \nu(m_{i-1}) + \kappa_i$, because $\theta_i > \kappa_i$. So the term $j = i$ is the only term of least value, and
$$\nu(D_n(a)) = \nu(m_{i-1}) + \kappa_i < \infty. \tag{2}$$
In particular $D_n(a) \ne 0$, so $W_n \cap Z_n = \{0\}$. Also $\nu(D_n(a)) < \rho_n$. Indeed, $\rho_n = \nu(m_{n-1}) + \theta_n + \sigma_{n+1}$ (Step 2 of the proof of Theorem 9.71.8). If $i \le n - 1$, then $\nu(m_{i-1}) + \kappa_i < \nu(m_i) \le \nu(m_{n-1}) < \rho_n$. If $i = n$, then $\nu(m_{n-1}) + \kappa_n < \nu(m_{n-1}) + \theta_n + \sigma_{n+1} = \rho_n$.

Step 4: the separation. Let $w \in W_n \setminus \{0\}$ and $a \in Z_n$. We claim $\nu(w - a) < \nu(v_n)$. Recall $\rho_n = \nu(m_{n-1}) + \theta_n + \sigma_{n+1}$ and $\nu(v_n) = \theta_n + \sigma_{n+1}$. If $a = 0$, then $\nu(w) \le \omega_n < \kappa_n < \theta_n + \sigma_{n+1} = \nu(v_n)$. Let $a \ne 0$, and put $v = w - a$. Then $D_n(v) = D_n(w) - D_n(a) = -D_n(a)$, and this is not $0$ by (2). Suppose $\nu(v) \ge \nu(v_n)$. Since $\nu(v_n) > \omega_n$, fact (F1) gives $\nu(D_n(v)) = \nu(m_{n-1}) + \nu(v) \ge \nu(m_{n-1}) + \theta_n + \sigma_{n+1} = \rho_n$. This contradicts $\nu(D_n(a)) < \rho_n$ (Step 3).

Step 5: the spread of the conjugates. Let $w \in W_n \setminus \{0\}$. Choose $a_0 \in Z_n$ such that $d := \nu(w - a_0)$ is the largest of the values $\nu(w - a)$, $a \in Z_n$. By Step 4, $d < \nu(v_n)$. For $a \in Z_n$ we have $w - a = (w - a_0) + (a_0 - a)$, so $\nu(w - a) \ge \min(d, \nu(a_0 - a))$. If $\nu(a_0 - a) \ne d$, equality holds. If $\nu(a_0 - a) = d$, then $\nu(w - a) \ge d$, and it equals $d$ by the choice of $a_0$. So $\nu(w - a) = \min(d, \nu(a_0 - a))$ in both cases. As $a$ runs through $Z_n$, so does $a' = a_0 - a$. The polynomial $P$ is monic with the roots $Z_n$, so with (1) and (F2)
$$\nu(P(w)) = \sum_{a \in Z_n}\nu(w - a) = d + \sum_{a' \in Z_n \setminus \{0\}}\min(d, \nu(a')) \le d + n\zeta < \nu(v_n) + n\zeta = \nu(t_1 - b_n).$$
Also $P(w) \ne 0$, because $w \notin Z_n$ (Step 3).

Step 6: the conclusion. By Step 8 of the proof of Theorem 9.71.8, $r_n$ is a root of $R_n(X) - t_2 = D_n(X) + R_n(0) - t_2 \in U[X]$. This polynomial is monic and separable, with the roots $r_n + w$, $w \in W_n$. So $r_n$ is separable over $N(U)$, and each $N(U)$-conjugate of $r_n$ has the form $r_n + w$ with $w \in W_n$. By Theorem 9.71.9, part 2, $[N(U)(r_n) : N(U)] = Q_n/q_1$, and this is the number of elements of $W_n$. So each $r_n + w$ is a conjugate of $r_n$. An embedding of $N(U)(r_n)$ over $N(U)$ fixes the coefficients of $S_{n,0} \in K_0[X]$. By the additivity formula $S_{n,0}(X + Y) = S_{n,0}(X) + A^{(0,n)}(Y)$ of Step 8, it maps $b_n = S_{n,0}(r_n)$ to $S_{n,0}(r_n + w) = b_n + P(w)$. Distinct $w$ give distinct $P(w)$, because $W_n \cap Z_n = \{0\}$. The element $b_n$ lies in $N(U)(r_n)$, so it is separable over $N(U)$. This proves part 1. By Step 5, each conjugate $b_n + P(w) \ne b_n$ has $\nu(P(w)) < \nu(t_1 - b_n)$. This proves part 2, with the value of $\nu(t_1 - b_n)$ from (F2). By part 1, $b_n$ has $Q_n/q_1$ distinct conjugates, so $[N(U)(b_n) : N(U)] = Q_n/q_1$. Since $N(U)(b_n) \subseteq N(U)(r_n)$ and the degrees agree, the two fields are equal. This proves part 3.

Finally $b_n \in A(U)$ (Step 8), $\nu(t_1 - b_n) > \kappa_{N(U)}(b_n)$ by part 2, and $\nu(t_1 - b_n) \to \infty$ by (F2). This is condition (c) of Theorem 9.58.4, part 3, and that theorem gives that $t_1$ is Krasner approximable over $N(U)$ and over $L_{t_2}$. With Theorem 9.71.9, part 4, $t_1$ is also transcendental over $L_{t_2}$, which is condition (i) of Theorem 9.58.6. $\square$

Parts 1, without the word "exactly", and 2 use only $R_n - t_2 \in U[X]$ and the inequalities $\theta_i > \kappa_i$, $\kappa_i < \zeta$ and $\omega_n < \kappa_n$ of the construction. For $n = 2$, $D_2(Y) = Y^{q_2} - (z - m_1)Y$, and each $w \ne 0$ in $W_2$ gives $\nu(P(w)) = \zeta + q_2\theta_1/(q_2 - 1) < 2\zeta$ (Exercise 2). The degree of $F(r_n)$ over $F_{ex}$, and the extensions of $\nu$ to it, are computed in Proposition 9.86.9. The values $\nu(P(w))$, $w \in W_n \setminus \{0\}$, are computed for every $n$ in Theorem 9.87.9.

We can now place $F_{ex}$.

**Corollary 9.71.11 (where the field lands).** Let $F = F_{ex}$ be the field of Setting 9.71.6.

1. $F$ is not in cell 1 and not in cell 2. The approximation type of $t_2$ over $E$ is algebraic, and $F$ lies in exactly one of the cells 3 and 4. It lies in cell 4 (Corollary 9.79.3). Condition (C) fails for $F$.
2. The following are equivalent: (a) $F$ has a datum of Theorem 9.4.6; (b) $(E, t_2)$ is a datum of Theorem 9.4.6; (c) M($F$) holds.
3. The following are equivalent: (a) $F$ lies in (O); (b) $F$ lies in (O1-K); (c) M($F$) fails. If they hold, then $F$ lies in cell 4, and its data are not bi-closed. The field $F$ never lies in (O1-W).
4. Each of the following statements implies M($F$): T5-R; (EX-O); (N1); the statement that the data of each field of (O1-K) are bi-closed.

Status: a result of this project from the ex and fex research notes, checked by the referee reports on them. We use the repair R2 of the report on the fex notes. Part 2 is a special case of the paragraph after Corollary 9.46.4, with Corollary 9.46.4, part 3. So the condition "cell 3 or a datum" of an earlier form of this corollary adds nothing to M($F$). T5-R at $F$ is M($F$) by Definition 9.1.4, and it was the only open condition on $F$. For $m = 2$, M($F$) holds by Theorem 9.92.5, and for every $m \ge 2$ by Corollary 9.96.22. So in part 2 all three conditions hold, in part 3 none holds, and part 4 lists statements whose conclusion at $F$ is now known (Corollary 9.92.7).

This statement is not in Lean.

*Proof.* (1) Cell 1 needs $\lambda_1 = \infty$, and $\lambda_1 = \zeta$. The extension $F/E$ is immediate and $t_2 \notin E$, so $\nu(t_2 - E)$ has no largest element (Lemma 9.2.2, part 1). Suppose that the type of $t_2$ over $E$ is transcendental. By Lemma 3.58.4, part 2, there is a pseudo Cauchy sequence $(e_i)$ in $E$ of transcendental type with the limit $t_2$. By Step 6 of the proof of Theorem 9.71.8, $\nu(t_2 - e_i) < \rho_1 = \nu(t_2 - s_1)$. So $\nu(s_1 - e_i) = \nu(t_2 - e_i)$ for each $i$, and $s_1$ is also a limit of $(e_i)$ (Definition 3.58.1, part 2). By Lemma 3.58.3, part 3, each limit of a pseudo Cauchy sequence in $E$ of transcendental type is transcendental over $E$. But $s_1$ is a root of $A_1(X) - (t_1 - c_1) \in E[X]$. This is a contradiction. So the type is algebraic (Definition 3.58.2), and $F$ is not in cell 2. By Proposition 9.20.5, part 4, $F$ lies in exactly one of the cells 3 and 4. Condition (C) fails by Theorem 9.71.9, part 4.

(2) (a) implies (c) by Theorem 9.4.6, and (b) implies (a). Let (c) hold. This is the paragraph after Corollary 9.46.4, and we check its steps. We have $k \subseteq E \subseteq F$, $t_2 \in F \subseteq F^h$, $F = E(t_2) \subseteq h(E(t_2))$, and M($E(t_2)$) is M($F$). Also $F \not\subseteq \operatorname{cl}(t_1) = \operatorname{cl}(E)$ (Theorem 9.71.8, part 3). So Lemma 9.11.8, with $B = E$ and $\eta = t_2$, gives $\operatorname{dist}(t_2, E^{ac}) < \infty$. So $(E, t_2)$ is a datum of Theorem 9.4.6.

(3) By Theorem 9.71.8, parts 3 and 6, $F \subseteq \operatorname{cl}(t_2)$ and $F \not\subseteq \operatorname{cl}(t_1)$. Let (a) hold. Then $F$ lies in cell 4 (Definition 9.10.15), and Corollary 9.46.4, part 3, gives (c). Let (c) hold. A good pair $(u, v)$ that generates $F$ would give M($F$) by Proposition 9.7.1, because $F = k(x, u, v)$. So no good pair generates $F$, and $F$ lies in cell 4 (Proposition 9.20.6). Then Corollary 9.46.4, part 1, gives (a). For (a) and (b): condition (i) of Theorem 9.58.6 holds (Theorem 9.71.10). So by Theorem 9.58.6, $F$ lies in (O1-K) if and only if it lies in cell 4 and has no datum of Theorem 9.4.6. Since (C) fails, this is (a), by Definition 9.10.15. The data are not bi-closed by Theorem 9.71.8, part 7. A field of (O1-W) has, in the normalisation $F \subseteq \operatorname{cl}(t_2)$ of Theorem 9.11.17, an element $t_1$ that is not Krasner approximable over $L_{t_2}$. Since $F \not\subseteq \operatorname{cl}(t_1)$, the normalisation does not swap $t_1$ and $t_2$, and Theorem 9.71.10 excludes (O1-W).

(4) The data have $\lambda_2 < \infty$ (Theorem 9.71.8, part 4), so T5-R asks for M($F$) (Definition 9.1.4). (EX-O) implies (N1) (Corollary 9.66.14, part 1). (N1) says that the data of each field of (O) with $\tau = 1$ are bi-closed (Section 9.46), and each field of (O1-K) lies in (O) and has $\tau = 1$. So (N1) implies the last statement. Let the last statement hold, and suppose that M($F$) fails. Then $F$ lies in (O1-K) by part 3, and its data are bi-closed. This contradicts part 3. $\square$

The equivalence of a datum with M in part 2 uses that $F$ is not bi-closed. The field of Theorem 9.58.7 is bi-closed. Its part 6 has the same shape as part 3 here, but for it a datum and M are not known to be equivalent.

Remark. Question 9.8.24 asks whether $\eta$ algebraic over $L_u$ gives $u$ algebraic over $L_\eta$. On $F_{ex}$ the pair $(u, \eta) = (t_2, t_1)$ does not test it, because $t_1$ is transcendental over $L_{t_2}$ (Theorem 9.71.9, part 4). An earlier form of Corollary 9.71.11 had a branch through this question. The branch does not occur.

Section 9.81 adds four statements to the list of part 4. Each of them implies M($F$): (S1) at each field of (O) with $\tau = 1$; (TERM-1) at each such field; FIN at $E$ at each field of (O1) whose data are not bi-closed; and a positive answer to Question 9.81.14. The reason is that each of them fails at $F$, so $F \notin$ (O), and part 3 applies (Theorem 9.81.13, part 6).

The next corollary states what the exchange property can do for the case $\tau = 1$.

**Corollary 9.71.12 (the form of exchange that the case $\tau = 1$ can use).**

1. The unrestricted form (EX-un) is false, and so is (EX-all).
2. The reduction of Proposition 9.71.2, part 2, uses exchange only at pairs of $F^h$ for fields $F$ of (O) with $\tau(F) = 1$. So (EX-O) is the form it needs, and (EX-O) is open.
3. Assume (TERM) on the fields of (O) with $\tau = 1$. Then (EX-O) holds if and only if (O) has no field with $\tau = 1$. So the pair of statements (TERM) and (EX-O) does not reduce the case $\tau = 1$ to two weaker statements: given (TERM), the statement (EX-O) is the target on $\tau = 1$.

Status: a result of this project from the ex research notes, checked by the referee report on them. Part 3 is the remark after Corollary 9.66.14.

This statement is not in Lean.

*Proof.* Part 1 is Proposition 9.71.2, part 5. Part 2 is the proof of Proposition 9.71.2, part 2, that is, of Corollary 9.66.14: it applies exchange at $(t_1, t_2)$ of a field of (O) with $\tau = 1$ and at a henselian good pair of such a field, and both pairs lie in $F^h$. Part 3 is Proposition 9.71.2, part 4. $\square$

So a proof of (EX-O), or of (N1), must prove M for $F_{ex}$ (Corollary 9.71.11, part 4). The field $F_{ex}$ has $\tau = 1$, it fails (C), it fails FIN at both bases, $A(U)$ is dense, $t_1$ is Krasner approximable over $L_{t_2}$, $\partial_1$ is not continuous and $\partial_2$ is continuous, its $p$-degree is $p^{m+1}$, and $\operatorname{cl}(t_1) \cong \operatorname{cl}(t_2)$ over $\operatorname{cl}(\emptyset)$ (Theorems 9.71.8 to 9.71.10). Exchange fails on it. So an argument that uses only these properties cannot prove (EX-O). It must use cell 4 or the absence of a datum of Theorem 9.4.6, which on $F_{ex}$ are the failure of M (Corollary 9.71.11), or the continuity of $\partial_1$, which leads to (EX-cont), that is, (N1').

The last statement of this part is an obstruction to cell 3 for $F_{ex}$. By Proposition 9.20.6, $F_{ex}$ lies in cell 3 if and only if some good pair generates it. Both natural bases $E$ and $U$ have an infinite algebraic gap in $F^h$ (Theorem 9.71.8, part 5, and Theorem 9.71.9, part 3). The next proposition shows that no base of a good pair can have such a gap.

**Proposition 9.71.13 (the gap obstruction).** Let $F = F_{ex}$ be the field of Setting 9.71.6. Let $B$ be a field with $K_0 \subseteq B \subseteq F$ and $\operatorname{trdeg}_kB = m + 1$. Let $v \in F^h$ be transcendental over $B$, with $F \subseteq h(B(v))$, and let $v$ be dense or of transcendental type over $B$. Then:

1. $v$ is not dense over $B$, $\operatorname{dist}(v, B^{ac}) < \infty$, and $v \notin \operatorname{cl}(B)$.
2. $h(B)$ is relatively algebraically closed in $F^h$.
3. $B$ is algebraic neither over $E$ nor over $U$.
4. $t_2 \notin \operatorname{cl}(B)$, $B \subseteq \operatorname{cl}(v)$, and $\operatorname{cl}(v) = \operatorname{cl}(t_2)$.

In particular, each good pair $(u, v)$ that generates $F$ satisfies parts 1 to 4 with $B = K_0(u)$, and no field algebraic over $E$ or over $U$ is the base of such a pair.

Status: a result of this project from the fex research notes, checked by the referee report on them, with a strengthening from the referee report. The notes state it for $B = K_0(u)$; the report extends it to every $B$ with $K_0 \subseteq B \subseteq F$ of transcendence degree $m + 1$ (repair R3(b)). We use the repair R3(a): the second proof of part 3 for $U$ does not use the degree count of Theorem 9.71.9, part 2, but it still uses Theorem 9.71.9, part 4, through part 1.

This statement is not in Lean.

*Proof.* Choose $u \in B$ transcendental over $K_0$. The field $B$ is finitely generated over $k$, as a subfield of $F$, and it is algebraic over $K_0(u)$. So $B$ is finite over $K_0(u)$, $B^{ac} = K_0(u)^{ac}$, and $\operatorname{cl}(B) = \operatorname{cl}(u)$. Let $\hat B$ be the closure of $B$ in $\hat F$. Then $\hat B = L_u(B)$. Indeed, $L_u \subseteq \hat F$ (Lemma 9.8.2, part 4), and $L_u(B)$ is finite over the complete field $L_u$, so it is complete. It contains $B$, and it lies in $\hat B$.

The field $h(B(v))$ is a henselian subfield of $F^h$, and it contains $F$, because $F \subseteq h(B(v))$. So $h(B(v)) = F^h$.

(1) Suppose $v$ is dense over $B$. Then $v$ is of transcendental type over $B$ (Proposition 9.2.3). Theorem 9.4.10, part B, with $H = F^h$, the base $B$ and $\eta = v$, gives $F^h = h(B(v)) \subseteq \hat B$. So $F$ is algebraic over $L_u$. If $u \in \operatorname{cl}(\emptyset)$, then $L_u \subseteq \operatorname{cl}(\emptyset)$, and $F \subseteq \operatorname{cl}(\emptyset)$ because $\operatorname{cl}(\emptyset)$ is algebraically closed. This contradicts $t_1 \notin \operatorname{cl}(\emptyset)$ (Theorem 9.71.8, part 6). So $u \in \hat F \setminus \operatorname{cl}(\emptyset)$, and Corollary 9.10.10, part 1, (d) implies (a), gives (C). This contradicts Theorem 9.71.9, part 4. So $v$ is of transcendental type over $B$ and not dense, and $\lambda = \operatorname{dist}(v, B) < \infty$. Lemma 9.6.1, part 1, in $\Omega' = \mathbb{M}$, gives $\nu(v - a) < \lambda$ for each $a \in \mathbb{M}$ algebraic over $B$. So $\operatorname{dist}(v, B^{ac}) \le \lambda < \infty$, and $v \notin \operatorname{cl}(B)$ by Lemma 9.8.2, part 3.

(2) Apply Theorem 9.4.10 with $H = F^h$, the base $B$ and $\eta = v$. Its hypotheses hold by part 1, and $v$ is not dense over $B$. The field $L$ of that theorem is $h(B(v)) = F^h$. So part A4 of that theorem says that $h(B)$ is relatively algebraically closed in $F^h$.

(3) Suppose $B$ is algebraic over $E$. Both fields have the transcendence degree $m + 1$ over $k$, so $E$ is algebraic over $B$. Each $s_n$ lies in $F^h$ (Theorem 9.71.8, part 5), and it is algebraic over $E$, so over $B$. By part 2, $s_n \in h(B)$, so $K^{(n)} = h(K_0(s_n)) \subseteq h(B)$. The field $h(E)(B)$ is finite over the henselian field $h(E)$, so it is henselian, and it contains $B$. So $h(B) \subseteq h(E)(B)$, and
$$Q_n = [K^{(n)} : h(E)] \le [h(E)(B) : h(E)] < \infty$$
for each $n$. This contradicts $Q_n \to \infty$. Now suppose $B$ is algebraic over $U$. Then $U$ is algebraic over $B$, as above. Each $r_n$ lies in $A(U) \subseteq F^h$, and it is algebraic over $U$, so over $B$. By part 2, $r_n \in h(B) \subseteq N(U)(B)$, as above. So $Q_n/q_1 = [N(U)(r_n) : N(U)] \le [N(U)(B) : N(U)]$ for each $n \ge 2$ (Theorem 9.71.9, part 2), and this is again a contradiction. A second argument for $U$ does not use the degree count of Theorem 9.71.9, part 2. If $B$ is algebraic over $U$, then $B^{ac} = U^{ac}$, so $\operatorname{cl}(B) = \operatorname{cl}(t_2)$, and it contains $F^h \subseteq \hat F$ (Theorem 9.71.8, part 6), so $v \in \operatorname{cl}(B)$. This contradicts part 1.

(4) If $t_2 \in \operatorname{cl}(B)$, then $\operatorname{cl}(t_2) \subseteq \operatorname{cl}(B)$ by Lemma 9.8.2, part 1. Also $F \subseteq \operatorname{cl}(t_2)$ (Theorem 9.71.8, part 6), and $\operatorname{cl}(t_2)$ is complete, so $v \in F^h \subseteq \hat F \subseteq \operatorname{cl}(B)$. This contradicts part 1. So $t_2 \notin \operatorname{cl}(B)$. Next, $u, v \in F^h \subseteq \hat F \subseteq \operatorname{cl}(t_2)$, and $v \notin \operatorname{cl}(u) = \operatorname{cl}(B)$ by part 1. If also $u \notin \operatorname{cl}(v)$, then Theorem 9.8.4, with $s_1 = u$ and $s_2 = v$, forbids an element $t_2$ with $u, v \in \operatorname{cl}(t_2)$. So $u \in \operatorname{cl}(v)$. The field $B$ is algebraic over $K_0(u) \subseteq \operatorname{cl}(v)$, and $\operatorname{cl}(v)$ is algebraically closed, so $B \subseteq \operatorname{cl}(v)$. Then $F$, which is algebraic over $B(v)$, lies in $\operatorname{cl}(v)$, and $t_2 \in \operatorname{cl}(v)$. So $\operatorname{cl}(t_2) \subseteq \operatorname{cl}(v) \subseteq \operatorname{cl}(t_2)$, by Lemma 9.8.2, part 1, twice.

For the last claim, a good pair $(u, v)$ that generates $F$ has $u, v \in F$, $v$ transcendental over $K_0(u)$ and dense or of transcendental type over it, and $F = K_0(u, v)$. Since $\operatorname{trdeg}_kF = m + 2$, the field $B = K_0(u)$ has the transcendence degree $m + 1$. So parts 1 to 4 apply, and part 3 excludes the bases algebraic over $E$ or over $U$. $\square$

So if $F_{ex}$ lies in cell 3, the base $B = K_0(u)$ of a generating good pair has no algebraic gap in $F^h$, unlike $E$ and $U$. It is algebraic over neither $E$ nor $U$, and $t_2 \notin \operatorname{cl}(u) \subseteq \operatorname{cl}(t_2)$. In particular no good pair that generates $F_{ex}$ has the first entry $t_1$, $t_2$ or $a^* \in U$. Section 9.79 shows that no element $u \in F$ with the properties of Proposition 9.71.13 exists, so the conditions above are never met: $F_{ex}$ lies in cell 4 (Corollary 9.79.3 and Remark 9.79.4).

### Part D. Comparison with the literature and with earlier sections

**Remark 9.71.14 (relation to Temkin's examples).** Temkin [Te] studies the topological transcendence degree over a complete base field $k$.

1. In [Te, Section 2.1.5], an extension of *type 4* has an algebraic residue extension and a torsion extension of value groups. It need not be immediate: it may add $p$-power torsion to the value group. Definition 9.1.1 asks for $F/K_0$ immediate. So [Te, Theorem 5.2.2], as it is stated, does not give data of Target T5, and Part B builds the field by hand.
2. [Te, Theorem 5.1.12] builds a tower $t_{n+1}^{p^{d_n}} - \pi t_{n+1} = t_n$ with $d_n \to \infty$ over an analytic field. The tower of Setting 9.71.6 has the same shape: $A_n = X^{q_n} - zX$ with $q_n \to \infty$ and $z$ fixed. In both, the growing degree is essential (Lemma 9.71.7).
3. The argument of [Te, Corollary 5.1.9] says that nested discs that come from a Krasner split tower, with radii that do not tend to $0$, contain no algebraic point. This is the mechanism of Step 5 of the proof of Theorem 9.71.8.
4. [Te, Theorem 5.2.2] gives, over a complete base, an element $x \in \operatorname{cl}_k(y)$ with $y \notin \operatorname{cl}_k(x)$. So exchange fails for the closure of an algebraic closure over a complete base. This does not transfer as it stands to the operator $\operatorname{cl}$ over $K_0 = k(x)$ in $\mathbb{M}$, and Proposition 9.71.2, part 5, does not use it. Example 9.12.8, which writes Temkin's tower over $K_0 = k(u_1, u_2)$, has $\partial_1$ not bounded (Example 9.12.8, part 5), and on $F_{ex}$ the derivation $\partial_1$ is not continuous (Theorem 9.71.8, part 7).
5. [Te, Remark 5.2.6] recalls the theorem of Matignon and Reversat [MR84] and says that non-surjective isometric self-embeddings of such closures are common. We have not checked that this transfers to $\operatorname{cl}(t_2)$ over $\operatorname{cl}(\emptyset)$ with our base $K_0$. Theorem 9.71.8, part 8, gives one such embedding explicitly, inside the data of T5-R.

We did not find in the literature an exchange failure inside the data of Target T5: base $K_0 = k(x)$, $F$ finitely generated and immediate over $K_0$, and finite distances. The mechanism of Theorem 9.71.8 is Temkin's, combined with the Krasner limit construction of Proposition 9.5.11 and Theorem 9.58.7, but with a bounded radius. We do not claim more novelty than this.

Status: a remark of this project from the ex research notes, checked by the referee report on them. Its statements on [Te], [MR84] and [KT18] are a reading of [Te] in the notes; the referee report did not check them against the sources, and no result of this section depends on them.

This statement is not in Lean.

**Remark 9.71.15 (relation to Theorems 9.12.7 and 9.58.7).**

1. Theorem 9.12.7, part 2, concerns towers $s_n^{q_{n-1}} - \pi s_n = s_{n-1}$ with $\nu(s_0) = 0$ and no constants. The towers of $F_{ex}$ have constants $c_n \ne 0$, and $\nu(s_0) = \varepsilon_0 > 0$, with $\nu(s_n) = \sigma_n > 0$. So Theorem 9.12.7, part 2, does not apply, and there is no conflict. This is the case of towers of other polynomials of Remark 9.12.9, part 3.
2. Example 9.12.8 has Temkin's pattern and $t_2 \notin \operatorname{cl}(t_1)$, but it is not immediate over $K_0$, so it is not a datum of Target T5.
3. Theorem 9.58.7 and Example 9.34.7 are bi-closed. In Theorem 9.58.7 the degree $p$ of each step is fixed, and by Lemma 9.71.7 the radius must tend to $\infty$. We know no earlier explicit datum of T5-R in this handbook with $F \subseteq \operatorname{cl}(t_2)$ and $F \not\subseteq \operatorname{cl}(t_1)$.
4. Like the field of Theorem 9.58.7, $F_{ex}$ has (C) failing, FIN failing at both bases, and condition (i) of Theorem 9.58.6 (Theorem 9.71.10). For the field of Theorem 9.58.7, membership in (O) is cell 4 and the absence of a datum (Theorem 9.58.7, part 6), and it would test (N2). For $F_{ex}$, membership in (O) is the failure of M (Corollary 9.71.11), and it would refute (N1) and T5-R.

Status: a remark of this project from the ex research notes, checked by the referee report on them. Item 4 uses the fex research notes and the referee report on them.

This statement is not in Lean.

**Remark 9.71.16 (Question 9.12.10, part 1, with $F \not\subseteq \operatorname{cl}(t_1)$).** Choose $\varepsilon_0 \in \Gamma \setminus p\Gamma$ in Setting 9.71.6. Then $F_{ex}$ is a field of the data of T5-R with $\lambda_1 = \zeta < \infty$ in which (C) fails, and
$$t_1 \in \hat F^p(x) \setminus \hat F^p \subseteq \hat F^p(x, t_2) \setminus \hat F^p$$
(Theorem 9.71.9, parts 4, 7 and 8). This is a second answer yes to Question 9.12.10, part 1, after Corollary 9.58.8, and the first with $F \not\subseteq \operatorname{cl}(t_1)$. If M fails for $F_{ex}$, then $F_{ex}$ lies in (O1-K) (Corollary 9.71.11), and it answers Question 9.12.10, parts 2 and 3(a), with yes.

Status: a remark of this project from the referee report on the ex research notes (repair R3).

This statement is not in Lean.

**Remark 9.71.17 (the routes to M for the field of Theorem 9.71.8).** Let $F = F_{ex}$. We sort the tools of the handbook that give M into three kinds.

1. Closed. A dense subfield $E'$ of $F$ with $K_0 \subseteq E'$ and $\operatorname{trdeg}_kE' \le m + 1$, as in Theorem 9.62.10, does not exist. Indeed, as in the proof of Proposition 9.71.13, part 1, $F$ would lie in $\operatorname{cl}(\emptyset)$ or be algebraic over $L_u$ for some $u \in E' \setminus \operatorname{cl}(\emptyset)$. The first case contradicts Theorem 9.71.8, part 6, and the second gives (C) (Corollary 9.10.10, part 1), against Theorem 9.71.9, part 4. Corollary 9.10.10, part 2, gives nothing on $F$, for every $u$ as in Theorem 9.5.16 and every $\eta$. There $\hat N = L_u$ (Lemma 9.8.2, part 4), and $\eta$ algebraic over $L_u$ makes $F$ algebraic over $L_u$, with the same contradiction.
2. Reduced. A step of transcendental type (Theorem 3.58.7) over a base $B$ needs $\eta$ transcendental over $B$, so $\operatorname{trdeg}_kB \le m + 1$. A datum of Theorem 9.4.6 needs the same, and on $F$ a datum is M($F$) itself (Corollary 9.71.11, part 2). If $K_0 \subseteq B \subseteq F$ and $F \subseteq h(B(\eta))$, then $\operatorname{trdeg}_kB = m + 1$. So a good pair $(u, \eta)$ with $u \in F$, $\eta \in F^h$ and $F \subseteq h(K_0(u, \eta))$, and a step of transcendental type over such a base $B$, satisfy the hypotheses of Proposition 9.71.13. The base then has no algebraic gap in $F^h$, and $\operatorname{cl}(\eta) = \operatorname{cl}(t_2)$.
3. Open.
   - The Frobenius ladder. Since $\partial_1$ is not continuous (Theorem 9.71.8, part 7), the $\partial_1$ case of Proposition 9.62.11 applies: $P_1 = K_0(t_1^p, t_2)$ is dense in $F$, and M($F$) follows from M($P_1$) and a positive answer to Question 3.45.16 for $(P_1, t_1)$. The $\partial_2$ case does not apply, because $\partial_2$ is continuous (Theorem 9.71.9, part 5).
   - The tower $F(r_n)$. Since $t_2 = R_n(r_n)$, the field $F(r_n) = K_0(t_1, r_n)$ lies in $F^h$ and is finite over $F$. M($F(r_n)$) for one $n$ is equivalent to M($F$), by Lemma 3.45.8 and Theorem 9.4.6 with the datum $(E, r_n)$ (Corollary 9.79.15). So this bullet is a form of M($F$), not a route to it.
   - The oblique step. Put $E' = k(x_2, \dots, x_m, t_1, t_2)$. Then $\operatorname{trdeg}_kE' = m + 1$, $K_0 \not\subseteq E'$, and $F = E'(x_1)$. If $\nu(x_1) \in \nu(E'^\times)$, then the value group of $E'$ is $\Gamma$, and Theorem 4.1.3 gives M($E'$). If, in addition, $x_1$ is a limit of a pseudo Cauchy sequence in $E'$ of transcendental type, then Theorem 3.58.7 gives M($F$). Proposition 9.71.13 does not apply to this base. Proposition 9.79.17 shows that M($E'$) holds without this condition. If a certain derivative $\mathfrak d$ is not zero, then $x_1$ lies in the closure of $E'^{ac}$, so $x_1$ is not good over $E'$, and no datum of Theorem 9.4.6 exists over $E'$ (Theorem 9.79.20). This holds in the example $\varepsilon_0 = \sqrt 2 - 1$ (Example 9.79.22). Section 9.83 shows that $\mathfrak d \ne 0$ for every choice (Theorem 9.83.10), and it extends the argument to every base with a nonzero Jacobian invariant (Theorem 9.83.5).

Status: a remark of this project from the fex research notes, checked by the referee report on them, with a strengthening from the referee report. We use the repair R4 of the report. It adds the oblique step, which the notes do not treat, and it closes Corollary 9.10.10, part 2, for every $u$ and every $\eta$. A dense subfield $E'$ with $K_0 \not\subseteq E'$ and $\operatorname{trdeg}_kE' \le m + 1$ does not exist either, by Corollary 9.65.7, part 1, since (C) fails. The tower bullet of item 3 is corrected in Corollary 9.79.15, and the oblique bullet is extended by Section 9.79.

This statement is not in Lean.

**Remark 9.71.18 (a family of test fields).** Theorems 9.71.8 to 9.71.10, Corollary 9.71.11 and Proposition 9.71.13 hold for every choice that Setting 9.71.6 allows and for every pseudo-limit $t_2$ of $(a_n)$. The pseudo-limits form the ball $\nu(t'_2 - t_2) \ge \rho$, because the radii $\rho_n$ increase strictly to $\rho$. Each field of this family tests the statement that the data of each field of (O1-K) are bi-closed. This statement follows from (N1), by the definition of (N1) in Section 9.46 and by Theorem 9.58.6, since each field of (O1-K) has $\tau = 1$. And (N1) follows from (EX-O) (Corollary 9.66.14, part 1). So an argument for any of these statements must prove M($F_{ex}$) (Corollary 9.71.11, part 4). It cannot use Krasner approximability, $\tau = 1$, the failure of (C) or of FIN, the density of $A(U)$, the $p$-degree or the discontinuity of $\partial_1$, because $F_{ex}$ has all of these properties.

Status: a remark of this project from the fex research notes, checked by the referee report on them. We use the repair R6 of the report. We do not claim that distinct choices give distinct fields. The conditional variant with varying $z_n$ and the heuristic on (O1-W, disc) of the notes are left out.

This statement is not in Lean.

### What stays open

1. M for $F_{ex}$, that is, whether $F_{ex}$ lies in (O), equivalently in (O1-K) (Corollary 9.71.11). The field lies in cell 4 (Corollary 9.79.3). The routes of Remark 9.71.17 that are left are:
   - the transverse bases that are not closed in the sense of Section 9.83: the classes (α) and (β), the inseparable class, and sub-case (b) of the monomial bases. The oblique step at $x_1$ is closed for every choice (Theorem 9.83.10);
   - the Frobenius ladder and Question 3.45.16.

   Section 9.84 shows that $F_{ex}$ has a full good ring of corank 2, that M($F_{ex}$) for padded choices reduces to a smaller $m$, and that a flag gives M($F_{ex}$). Section 9.85 shows that $F_{ex}$ has no flag at $m = 2$ (Theorem 9.85.4), proves the non-uniform form M$^h$($F_{ex}$) (Corollary 9.85.15), and shows that the uniform ascent along the tower over $U$ fails (Theorem 9.85.21); what is left of that route is Question 9.85.25 at $F_{ex}$. Section 9.92 proves M($F_{ex}$) for $m = 2$ (Theorem 9.92.5).
2. (EX-O). Under (TERM) on the fields of (O) with $\tau = 1$, it is equivalent to the statement that (O) has no field with $\tau = 1$ (Corollary 9.71.12). (TERM) on all data of T5-R is false (Corollary 9.79.5).
3. (EX-cont), that is, (N1') (Proposition 9.71.2, part 1).
4. Whether exchange can fail at a henselian good pair of a field of (O1-bi) with $\partial_1$ continuous.
5. Whether every exchange failure in the data of T5-R needs a tower of growing degree. Lemma 9.71.7 shows this only for the scheme of Part B.

### Exercises

1. Prove the closed formula for $\ell_j(S)$ in Step 8 directly from the two recursion rules $\ell_{j-1}(S \cup \{j\}) = q_j\ell_j(S)$ and $\ell_{j-1}(S) = \ell_j(S) + 1$, with $\ell_n(\emptyset) = 0$. Then prove $\ell_j(S) \ge |\{j+1, \dots, n\} \setminus S|$ from the rules alone. *Hint:* the first rule does not change the set $\{j, \dots, n\} \setminus S$, and the second adds one element to it.
2. Do the cases $n = 2$ and $n = 3$ of Theorem 9.71.10 by hand. For $n = 2$, show that $D_2(Y) = Y^{q_2} - (z - m_1)Y$, that each root $w \ne 0$ has $\nu(w) = \theta_1/(q_2 - 1) > \mu_2$, and that $\nu(P(w)) = \zeta + q_2\theta_1/(q_2 - 1) < 2\zeta$. For $n = 3$, show that $D_3(Y) = Y^{q_2q_3} - z^{q_2}Y^{q_2} - (z - m_1)Y^{q_3} + (z^2 - zm_1 + m_2)Y$, that its nonzero roots have the value $\theta_2/(q_3 - 1)$ ($q_3 - 1$ roots) or $\theta_1/(q_3(q_2 - 1))$ ($q_3(q_2 - 1)$ roots), and that $\kappa_{N(U)}(b_3) = 2\zeta + q_3\theta_2/(q_3 - 1) < 3\zeta$. *Hint:* for $\nu(w) > \mu_2$ use $\theta_1 > \zeta/(q_1 - 1)$ and $q_1q_2 > (q_1 - 1)(q_2 - 1)$. For $n = 3$, use the Newton polygon of $D_3$, and compute $P(w) = A_1(A_2(A_3(w)))$ one map at a time, with $(q_1 - 1)\theta_1 > \zeta$ and $(q_2 - 1)\theta_2 > \zeta$.
3. Let $q_n = p$ and $z_n = z$ for all $n$, as in Theorem 9.58.7. Use Lemma 9.71.7, part 1, to show that the radii $\rho_n$ of a tower that passes every Krasner margin are not bounded. Explain why this forces $t_2 \in \operatorname{cl}(t_1)$ for a limit $t_2$ of the $a_n$. *Hint:* $\kappa_n = \zeta/(p - 1)$ for every $n$; for the second claim, use Lemma 9.8.2, part 3.
4. Check the numbers of Step 2: for $q_1 \ge 16$ and $q_{n+1} = q_n^2$, show that $\sum_{j \ge 1}2/(q_j - 1) < 0.15$. *Hint:* $2/15 + 2/255 < 0.1412$, and for $j \ge 3$ use $1/(q_j - 1) \le 2/q_j$ and $q_j \ge 16^{2^{j-1}}$.
5. Let $L'/L$ be a finite extension of fields of characteristic $p$ with $[L : L^p] < \infty$. Show $[L' : L'^p] = [L : L^p]$. Give an example with $L = k(x)$ and $L' = k(x^{1/p})$. *Hint:* compute $[L' : L^p]$ in two ways, as in the proof of Proposition 9.71.4.
6. Prove the formula $t_1 = \sum_{j=1}^n(-z)^{j-1}(s_j^{q_j} + c_j) + (-z)^ns_n$ of Theorem 9.71.9, part 7. *Hint:* induction on $n$, with $s_n = s_{n+1}^{q_{n+1}} + c_{n+1} - zs_{n+1}$.
7. Show that $\operatorname{dist}(y, \operatorname{cl}(\emptyset)) = \operatorname{dist}(y, K_0)$ for each $y \in \hat F$ transcendental over $K_0$ with $\operatorname{dist}(y, K_0) < \infty$. *Hint:* Proposition 9.8.6 and the density of $K_0^{ac}$ in $\operatorname{cl}(\emptyset)$.

### What this section does not prove

1. It does not decide whether M holds for $F_{ex}$. So it does not decide whether $F_{ex}$ has a datum of Theorem 9.4.6, which is the same as M (Corollary 9.71.11, part 2). It does not decide whether $F_{ex}$ lies in cell 3 or in cell 4. Section 9.79 shows that it lies in cell 4.
2. So it does not decide whether $F_{ex}$ lies in (O). It gives no field of (O), and it does not refute T5-R.
3. It does not prove (EX-O), (N1) or (N1').
4. It formalizes only some of its statements in Lean, and some only in part (see their Lean lines). The Lean forms are for one case of Setting 9.71.6 in a Hahn field. They prove the degrees of the tower, the immediacy of $F/E$, part 3 of Theorem 9.71.8 in a weaker form, and part 7 of Theorem 9.71.9. They do not prove the failure of (C). The Lean proof that $F_{ex}$ exists takes four named statements as hypotheses: `Singularity.T5ExchangeFailureHahn.CriterionPartThree` (Theorem 9.11.3, part 3), `Singularity.T5ExchangeFailureHahn.AlgebraicPartSeparable` (Theorem 9.16.2, part 1), `Singularity.T5ExchangeFailureHahn.AlgebraicPartLinearDisjoint` (Theorem 9.16.2, part 3, the first claim) and `Singularity.T5ExchangeFailureHahn.SecondLevelTowerDegree` (Theorem 9.71.9, part 2).

### The next step

The proved part is this. Exchange for all data of T5-R with $\tau = 1$ is false: the field $F_{ex}$ of Theorem 9.71.8 has $t_1 \in \operatorname{cl}(t_2) \setminus \operatorname{cl}(\emptyset)$ and $t_2 \notin \operatorname{cl}(t_1)$. On $F_{ex}$, (C) fails, FIN fails at both bases (Theorem 9.71.9), and $t_1$ is Krasner approximable over $L_{t_2}$ (Theorem 9.71.10). So $F_{ex}$ lies in (O) exactly when M fails for it, and then it lies in (O1-K) (Corollary 9.71.11). The form of exchange that the case $\tau = 1$ can use is (EX-O), and under (TERM) on the fields of (O) with $\tau = 1$ it is the target on $\tau = 1$ itself (Corollary 9.71.12).

So the next step is to decide M for $F_{ex}$. Each of (N1), (EX-O) and T5-R implies it. Section 9.79 takes this step. It places $F_{ex}$ in cell 4, shows that (TERM) and (SLE$_w$) fail, and closes the oblique step of Remark 9.71.17 when a derivative $\mathfrak d$ is not zero. M($F_{ex}$) stays open there. Section 9.83 shows that $\mathfrak d \ne 0$ for every choice, and that every datum of Theorem 9.4.6 for $F_{ex}$ needs a base that is not closed (Theorem 9.83.19). It does not decide M($F_{ex}$). A proof of M for $F_{ex}$ would show how a proof of (N1) must go past every property that $F_{ex}$ shares with (O1-K). A proof that M fails would give a counterexample to T5-R. Section 9.92 proves M($F_{ex}$) for $m = 2$ (Theorem 9.92.5), with states of $V_n$ built from a chart over $K_0$. So $F_{ex}$ is not a counterexample to T5-R, and it does not lie in (O1-K) (Corollary 9.92.7).

### Status

- Definition 9.71.1, Propositions 9.71.2 to 9.71.4, Remark 9.71.5, part 1, Setting 9.71.6, Lemma 9.71.7, Theorem 9.71.8, Corollary 9.71.12, and Remarks 9.71.14 and 9.71.15 come from the ex research notes. A referee report checked the notes. It found every result correct, with no gap. It found one clause of Proposition 9.71.2, part 5, not proved as written, one cross-reference and one hidden slope condition in Lemma 9.71.7, and an undefined choice of $\varepsilon_0$. Theorem 9.71.9, Remark 9.71.5, part 2, and Remark 9.71.16 come from the referee report.
- Theorem 9.71.10, Corollary 9.71.11 in its present form, Proposition 9.71.13, Remarks 9.71.17 and 9.71.18, and Exercise 2 come from the fex research notes. A referee report checked these notes. It found every result correct. It found one result that is a special case of a paragraph of Section 9.46, one tautological sentence, one wrong sentence on the route of larger transcendence degree, and one omitted route, the oblique step.
- The section uses the repairs of the report on the ex notes that concern this section. R1: (C) fails and FIN fails at $k(x, t_2)$, with the exact degree $Q_n/q_1$ (Theorem 9.71.9, parts 1 to 4). R2: Corollary 9.71.11 in a simplified form, with the branch through Question 9.8.24 turned into a remark. R3: $\partial_2$ is continuous on every exchange failure at $(t_1, t_2)$ (Remark 9.71.5, part 2), and the $p$-degree, $t_1 \in \hat F^p(x)$ and $t_1 \notin \hat F^p$ on $F_{ex}$ (Theorem 9.71.9, parts 5 to 8, Remark 9.71.16). R4: the Temkin clause of Proposition 9.71.2, part 5, moves to Remark 9.71.14; the choice of $\varepsilon_0$; the names $\lambda_y$, $\theta_n$, $\ell_j(S)$ and $v_n$; the slope condition and the cross-reference in Lemma 9.71.7.
- The section uses the repairs R1 to R4 and R6 of the report on the fex notes. R1: the wording of Theorem 9.71.10. R2: Corollary 9.71.11, parts 2 and 3, as a special case of the paragraph after Corollary 9.46.4. R3: Proposition 9.71.13 for every base $B$ with $K_0 \subseteq B \subseteq F$ of transcendence degree $m + 1$, and the second argument of its part 3. R4: Remark 9.71.17. R6: the citations of Corollary 9.71.11, part 4, and Remark 9.71.18.
- Section 9.66 proves the parts of Proposition 9.71.2 that concern (EX-O). Proposition 9.71.3 is Proposition 9.66.13, part 4, and Definition 9.71.1 takes (EX-O) word for word from Section 9.66.
- Status notes added to earlier sections: Question 9.8.24; Question 9.11.19 and Question 9.11.21; Remark 9.12.9, part 3, and Question 9.12.10; Question 9.13.13; The next step of Section 9.24; What stays open, item 2, and The next step of Section 9.46; Remark 9.55.4; the text after Theorem 9.58.6, Remark 9.58.12, item 2, and the paragraph after Corollary 9.58.8; Remark 9.60.14 and The next step of Section 9.60; the text after Proposition 9.62.11; the remark after Corollary 9.66.14 and What stays open of Section 9.66.
- Left out: the repair R5 of the report on the ex notes, which concerns another section, and its repair R6, which concerns notes outside the handbook. From the fex notes: the conditional variant with varying $z_n$ and its repair R5, the heuristic on (O1-W, disc), and the exclusion of dense subfields $E'$ with $K_0 \not\subseteq E'$, which rests on other research notes of this project that are not in the handbook. The literature items of the ex notes on [Te], [MR84] and [KT18] appear only in Remark 9.71.14, with their labels. Also left out: the ledgers and the lists of errors of the notes, which this section turns into Corollaries 9.71.11 and 9.71.12 and the status notes above. The status notes planned for Section 9.69 are left out, because that section is not in the handbook.
- In Lean (tamnd/singularity-lean#1167, #1174, #1177, #1188, #1191, #1192, #1193, #1197, #1198 and #1203): Setting 9.71.6, for one case in a Hahn field; Theorem 9.71.8, part 5, parts 1, 2, 4 and 6 in part, and part 3 in a weaker form; and Theorem 9.71.9, part 7. Theorem 9.71.9, part 4, is a named statement in Lean. It is not proved, and it rests on four named statements, which are not proved. The existence of $F_{ex}$ rests on the same four statements. The Lean line of each statement gives the details and the named hypotheses. The other statements of this section are not in Lean.
- No outside expert has read this section.

### Notes and references

The section has one idea. Temkin's towers of additive polynomials of growing degree give an exchange failure for the closure of an algebraic closure over a complete base. Inside the data of Target T5, the same tower, with constants that keep each step immediate and with a bounded radius, gives an element $t_2$ that carries the whole tower in $F^h$ but stays away from $\operatorname{cl}(t_1)$, while going down the tower brings $t_1$ into $\operatorname{cl}(t_2)$. The bounded radius is what keeps $t_2$ out of $\operatorname{cl}(t_1)$, and the growing degree is what lets the reverse approximation converge. The same approximants are Krasner approximants, so the field lies on the Krasner side of (O1).

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: the field $\mathbb{M}$ of Setting 9.71.6 is maximally complete and algebraically closed, so the pseudo Cauchy sequence $(a_n)$ has a pseudo-limit (Theorem 9.71.8, Step 3); pseudo Cauchy sequences of transcendental type, through Lemmas 3.58.3 and 3.58.4, in Corollary 9.71.11.
- [Te] M. Temkin, Topological transcendence degree, arXiv 1610.09162. Used: as context in Remark 9.71.14 ([Te, Section 2.1.5, Theorems 5.1.12 and 5.2.2, Corollary 5.1.9 and Remark 5.2.6]), and through Lemma 9.8.3, which is the additive case of [Te, Lemma 3.1.6], in Proposition 9.66.13, part 4, which is Proposition 9.71.3.
- [MR84] M. Matignon and M. Reversat, Sous-corps fermés d'un corps valué, J. Algebra 90 (1984), 491-515. Used: only as context, through [Te], in Remark 9.71.14, part 5.
- [KT18] K. S. Kedlaya and M. Temkin, Endomorphisms of power series fields and residue fields of Fargues-Fontaine curves, Proc. Amer. Math. Soc. 146 (2018), 489-495, arXiv 1506.00742. Used: only as context. Remark 9.71.5, part 2, removes the dependence of the notes on [KT18, Lemma 2.4], so the results of this section stand. Section 9.104 shows that the forward direction of Lemma 2.4(b) fails in characteristic $p$ (the reverse direction is elementary and stays true). So Proposition 9.55.7, part 2, is false at $\delta = 2$ and holds at $\delta = 1$ (Corollary 9.103.11). Theorem 9.46.5, part 4, holds on Q3 and at $\delta = 1$, and it is open on the bi-closed part with $\delta = 2$. No proof of this section uses these two statements.
