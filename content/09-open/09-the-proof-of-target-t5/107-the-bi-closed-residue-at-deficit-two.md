---
title: "The bi-closed residue at deficit two"
nodes: []
sources: [Kuh-book, EP, BGR, Kuh10]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The bi-closed residue at deficit two

Corollary 9.105.53 reduces CP3' to one statement: M holds on R_bi. It also shows that every field of R_bi has deficit two. So the open part of CP3' lives at $\delta = 2$, where the budget of Section 9.105 is infinite and the gap theorem does not apply. This section studies R_bi at $\delta = 2$ from five sides. We describe R_bi exactly and split it into three types. We treat the case in which each generator lies in the closed perfect hull of the closure of the other. We study a dense order in which $t_1$ is weak, through a budget that is finite at each level of the Galois tower. We test two families of fields: Artin-Schreier designs and the field $F_\pi$ at $p = 2$. Finally we prove exact laws for the budget and the depths of Artin-Schreier steps at $p = 2$.

At $\delta = 2$ many conditions come free. The derivations $\partial_1$ and $\partial_2$ are not continuous, the data are bi-closed, and $t_1$ is transcendental over $L$. So R_bi is the class of the fields of (O) with $\delta = 2$ that are Krasner approximable in neither order. The question whether R_bi is empty becomes a question about approximation alone, plus the condition (O).

The main results are these.

- R_bi at deficit two (Theorem 9.107.4 and Corollary 9.107.5). A field of the data of T5-R with $\delta = 2$ lies in R_bi if and only if it lies in (O) and is Krasner approximable in neither order. CP3' holds if and only if M holds on each field of (O) with $\delta = 2$.
- The three types (Propositions 9.107.8 and 9.107.9). Each order of a field of the data of T5-R is of exactly one of three kinds: Krasner, weak with $S_L$ dense, or not dense. A field of R_bi is of type DD, DP or PP. In each order that is not dense, the purely inseparable tower of Theorem 9.103.19 exists.
- The doubly inseparable case (Proposition 9.107.11 and Part B). If $t_1 \in P(L_{t_2})$ and $t_2 \in P(L_{t_1})$, each transcendental over the other closure, then every condition of R_bi except (O) holds. Such a field needs, at every precision, pairs of approximants that are nearly inverse to each other or of high degree (Corollary 9.107.21). Approximants of low degree with coefficients in $\operatorname{cl}(\emptyset)$ cannot exist in both directions (Theorem 9.107.18), and exact additive relations cannot exist in both directions (Corollary 9.107.24).
- Dense weak orders (Part C). In a dense order at $\delta = 2$, each level of the Galois tower has a finite budget, and the budgets tend to $\infty$. Weakness forces the budget to grow at least as fast as the distance from $t_1$ to the levels (Theorem 9.107.30). The inequalities of this kind do not exclude a weak dense order (Remark 9.107.34).
- Artin-Schreier designs (Part D). A dependent Artin-Schreier root gains, as the base grows, either a fixed part of its depth or at least the increase of the budget (Theorem 9.107.37). So no design has uniform depth (Corollary 9.107.39), and a design that satisfies (W2) gives a Krasner approximable $t_1$ at every deficit (Theorem 9.107.40).
- The field $F_\pi$ (Part E). For every $p$, any $q_n$ and every admissible choice, $t_1$ is Krasner approximable over $L$ (Theorem 9.107.54 and Corollary 9.107.56). So M($F_\pi$) holds, and $F_\pi$ is never in R_bi.
- Exact laws at $p = 2$ (Part F). An immediate Artin-Schreier step of depth $d$ raises the budget by exactly $|d|/2$ (Theorem 9.107.59), and the depth of a root over a larger base is given exactly by the growth of the budget (Theorem 9.107.60). This gives exact laws for the depths of a design (Corollary 9.107.61). Every design with $\delta = 2$ has data of T5-R, for every $p$ (Proposition 9.107.66).

No proof uses [KT18, Lemma 2.4], (LOC) or (LOC*), Proposition 9.101.8, Proposition 9.101.9, part 1, at $\delta = 2$, or any statement that Section 9.104 refutes.

### Setting

We keep the setting of Section 9.105. So $k$ is algebraically closed of characteristic $p$, $K_0 = k(x)$ with $x = (x_1, \dots, x_m)$ and $m \ge 2$, $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i)$, and $\mathbb{M}$ is the big field. For data $(x, t_1, t_2)$ of T5-R we put $F = K_0(t_1, t_2)$, $U = K_0(t_2)$, $L = L_{t_2}$ the closure of $U$, and $L' = L_{t_1}$ the closure of $K_0(t_1)$. The field $S_L$ is the set of the elements of $\hat F$ that are separable algebraic over $L$, and $A(U)$ is the algebraic part of Section 9.16. We use $\operatorname{cl}(\cdot)$ of Definition 9.8.1, the closed perfect hull $P(\cdot)$ of Definition 9.80.1, the conjugate distance $\kappa_B$, the Galois setting of Part A of Section 9.105, and the deficit $\delta(F) = m + 2 - \log_p[\hat F : \hat F^p]$ of Definition 9.78.1, part 1.

We write $L'_2$ for the closure of $A(K_0(t_2))$ and $L'_1$ for the closure of $A(K_0(t_1))$. Section 9.103 writes $L'$ for the closure of $A(U)$, which is our $L'_2$. In this section $L'$ always means $L_{t_1}$, as in Section 9.105.

We put $C = \operatorname{cl}(\emptyset)$, the closure of $K_0^{ac}$ in $\mathbb{M}$. By Lemma 9.8.2, part 1, $C$ is complete and algebraically closed, so it is perfect. Real constants are written $C_0$, never $C$. The field $H = k((t^\Gamma))$ is the Hahn field of Setting 9.80.11.

We say that $t_1$ is *weak* over $L$ if it is not Krasner approximable over $L$. We say that $F$ is *Krasner in the order $(t_1, t_2)$* if $t_1$ is Krasner approximable over $L_{t_2}$, and *Krasner in the order $(t_2, t_1)$* if $t_2$ is Krasner approximable over $L_{t_1}$. We write NK2 for the class of the fields that are Krasner in neither order, and (O)$_{\delta=2}$ for the class of the fields of (O) with $\delta(F) = 2$.

We use one standard fact. Let $E/B$ be a finite extension of fields of characteristic $p$ with $[B : B^p] < \infty$. Then $[E : E^p] = [B : B^p]$. Indeed, $[E : B^p] = [E : E^p][E^p : B^p] = [E : B][B : B^p]$, and $[E^p : B^p] = [E : B]$, because $y \mapsto y^p$ is an isomorphism from $E$ onto $E^p$ that maps $B$ onto $B^p$.

We use [EP] for the facts that a complete field of rank one is henselian and that a finite extension of a henselian field satisfies the fundamental equality. We use [Kuh-book] for the fact that a finite extension of a complete field of rank one is complete. We use [BGR] for the fact that the Gauss valuation on a polynomial ring over a valued field is a valuation.

### Part A. R_bi at deficit two

At $\delta = 2$ the field $\hat F$ has the $p$-basis $x$ of size $m$. Every element of $\hat F$, in particular $t_1$ and $t_2$, is then a polynomial in $x$ over $\hat F^p$. This fact alone gives the discontinuity of both derivations and bi-closed data.

**Lemma 9.107.1 (the $p$-degree at deficit two).** Let $(x, t_1, t_2)$ be data of T5. The monomials $x^\mu$ with $\mu \in \{0, \dots, p - 1\}^m$ are linearly independent over $\hat F^p$. So $[\hat F : \hat F^p] \ge p^m$, and $\delta(F) = 2$ if and only if $\hat F = \hat F^p(x)$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* The field $F$ is immediate over $K_0$ (Lemma 9.1.2, part 2), and $\hat F$ is immediate over $F$. So $\nu(\hat F^\times) = \Gamma$ and $\nu((\hat F^p)^\times) \subseteq p\Gamma$. The values $\nu(x^\mu) = \sum_i\mu_i\nu(x_i)$ with $0 \le \mu_i < p$ lie in pairwise distinct classes of $\Gamma/p\Gamma$, because the $\nu(x_i)$ form a $\mathbb{Z}$-basis of $\Gamma$. Let $\sum_\mu c_\mu^px^\mu = 0$ with $c_\mu \in \hat F$, not all zero. The nonzero terms have values in distinct classes mod $p\Gamma$, so their values are pairwise distinct. So the sum has the value of its smallest nonzero term, and it is not zero. This is a contradiction. So $[\hat F^p(x) : \hat F^p] = p^m$. By Definition 9.78.1, part 1, $\delta(F) = 2$ means $[\hat F : \hat F^p] = p^m$, and this holds if and only if $\hat F = \hat F^p(x)$. $\square$

**Proposition 9.107.2 (discontinuity and bi-closed data come free).** Let $(x, t_1, t_2)$ be data of T5-R with $\delta(F) = 2$. Then $\partial_1$ and $\partial_2$ are not continuous, the data are bi-closed, that is, $F \subseteq \operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$, and $\tau(F) = 1$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* By Lemma 9.107.1, $t_1 \in \hat F = \hat F^p(x) \subseteq \hat F^p(x, t_2)$. By Lemma 9.11.11, part 1, $\partial_1$ is continuous if and only if $t_1 \notin \hat F^p(x, t_2)$. So $\partial_1$ is not continuous. In the same way $t_2 \in \hat F^p(x, t_1)$, so $\partial_2$ is not continuous. Corollary 9.103.20, part 1, applies to data of T5-R with $\partial_1$ not continuous and $\delta = 2$, and it gives bi-closed data. Then $F \subseteq \operatorname{cl}(t_2)$, so $\tau(F) \le 1$, and $\tau(F) \ge 1$ by Proposition 9.8.6. $\square$

So at $\delta = 2$ the label "disc" and the bi-closed condition carry no information. The proof does not use Proposition 9.101.9.

**Lemma 9.107.3 (a weak order is a real order).** Let $(x, t_1, t_2)$ be data of T5-R, and let $t_1$ be weak over $L = L_{t_2}$. Then $t_1 \notin L$, $\operatorname{dist}(t_1, U) < \infty$, and the swapped data $(x, t_2, t_1)$ are data of T5-R.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* Theorem 9.11.17 states what weakness means: there is a real $c$ such that each $a$ separable algebraic over $L$ with $\nu(t_1 - a) > c$ has an $L$-conjugate $\sigma a \ne a$. Suppose $t_1 \in L$. Then there are $a_n \in U$ with $a_n \to t_1$. Each $a_n$ lies in $L$, so it is separable over $L$ and has no $L$-conjugate other than itself. Take $n$ with $\nu(t_1 - a_n) > c$. This contradicts the choice of $c$. So $t_1 \notin L$. The field $L$ is closed, so $\operatorname{dist}(t_1, U) = \operatorname{dist}(t_1, L) < \infty$. The swapped data are data of T5, because $F$ is immediate over $K_0$ (Lemma 9.1.2, part 2). They are data of T5-R, because $\sup\nu(t_1 - K_0(t_2)) = \operatorname{dist}(t_1, U) < \infty$. $\square$

On (O), part 1 of Theorem 9.11.10 gives the last claim in another way.

**Theorem 9.107.4 (R_bi at deficit two).** Let $(x, t_1, t_2)$ be data of T5-R with $\delta(F) = 2$. Then $F$ lies in R_bi if and only if $F$ lies in (O), $t_1$ is weak over $L_{t_2}$, and $t_2$ is weak over $L_{t_1}$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* Recall Definition 9.101.1, part 2: R_bi is the class of the fields of (O1-W, disc) whose data are bi-closed and which also lie in (O1-W) for the swapped data.

"Only if". R_bi lies in (O1-W, disc), so in (O1-W), so in (O) (Theorem 9.11.17). The description of (O1-W) in Theorem 9.11.17 gives that $t_1$ is weak over $L_{t_2}$. Membership in (O1-W) for the swapped data gives that $t_2$ is weak over $L_{t_1}$.

"If". By Proposition 9.107.2, $\tau(F) = 1$, $F \subseteq \operatorname{cl}(t_2)$, the data are bi-closed, and $\partial_1$ is not continuous. With $F \in$ (O) and $t_1$ weak over $L_{t_2}$, the field $F$ lies in (O1-W) (Theorem 9.11.17), and so in (O1-W, disc). By Lemma 9.107.3, the swapped data are data of T5-R. The class (O) does not change under the swap (Theorem 9.11.17). For the swapped data, $\tau(F) = 1$, $F \subseteq \operatorname{cl}(t_1)$, and $t_2$ is weak over $L_{t_1}$. So $F$ lies in (O1-W) for the swapped data. This is Definition 9.101.1, part 2. $\square$

**Corollary 9.107.5 (the leaf at deficit two).** For all data of T5-R:

1. R_bi $=$ (O)$_{\delta=2} \cap$ NK2.
2. R_bi is empty if and only if each field of (O)$_{\delta=2}$ is Krasner in at least one order.
3. CP3' holds if and only if M holds on each field of (O)$_{\delta=2}$.

Status: a result of this project, checked line by line in a separate reading, with one citation repair, which we apply; parts 1 and 2 need no outside input beyond [EP], through Corollary 9.105.53; part 3 is relative to Lemma 9.100.5, through Corollaries 9.100.15 and 9.105.53.

This statement is not in Lean.

*Proof.* (1) Let $F \in$ R_bi. By Corollary 9.105.53, part 3, $\delta(F) = 2$. Theorem 9.107.4 gives $F \in$ (O) $\cap$ NK2. Conversely, Theorem 9.107.4 puts each field of (O)$_{\delta=2} \cap$ NK2 in R_bi.

(2) This follows from part 1.

(3) By Corollary 9.105.53, part 1, CP3' holds if and only if M holds on R_bi. Let CP3' hold, and let $F \in$ (O)$_{\delta=2}$. If $F$ is Krasner in some order, then M($F$) holds by Corollary 9.100.15. Otherwise $F \in$ R_bi by part 1, and M($F$) holds. Conversely, R_bi $\subseteq$ (O)$_{\delta=2}$ by part 1, so M on (O)$_{\delta=2}$ gives M on R_bi, and so CP3'. $\square$

Part 3 does not need (N1) as a separate input: (N1) holds by Corollary 9.105.51, part 4. Part 2 is the exact form of the question whether R_bi is empty. Every field of R_bi has $\hat F = \hat F^p(x)$. So every element of $\hat F$ is a polynomial in $x$ over $\hat F^p$, and part 2 asks whether this, with (O), forces Krasner approximation in one order.

**Lemma 9.107.6 ($t_1$ is transcendental at deficit two).** Let $(x, t_1, t_2)$ be data of T5-R with $\delta(F) = 2$. Then $t_1$ is transcendental over $L$, and $\hat F$ is the closure of $L(t_1)$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [Kuh-book].

This statement is not in Lean.

*Proof.* The field $\hat F$ is closed and contains $U$, so $L \subseteq \hat F$. Also $F \subseteq L(t_1) \subseteq \hat F$. So $\hat F$ is the closure of $L(t_1)$. Suppose that $t_1$ is algebraic over $L$. Then $L(t_1)$ is a finite extension of the complete field $L$. So it is complete [Kuh-book], hence closed, and $\hat F = L(t_1)$. By Lemma 9.101.3, $[L : L^p] = p^{m+1}$. By the standard fact of the Setting, $[\hat F : \hat F^p] = p^{m+1}$. So $\delta(F) = 1$. This is a contradiction. $\square$

So at $\delta = 2$ the fact (F1) of Section 9.101 holds with no use of (O).

**Definition 9.107.7 (the kind of an order).** Let $(x, t_1, t_2)$ be data of T5-R. The order $(t_1, t_2)$ is of kind:

- K, if $t_1$ is Krasner approximable over $L$;
- WD, if $t_1$ is weak over $L$ and $S_L$ is dense in $\hat F$;
- N, if $S_L$ is not dense in $\hat F$.

If the swapped data are also data of T5-R, the kind of the order $(t_2, t_1)$ is defined in the same way, with $L_{t_1}$ and $S_{L_{t_1}}$.

Status: a definition of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

**Proposition 9.107.8 (the trichotomy).** Let $(x, t_1, t_2)$ be data of T5-R.

1. The closures of $A(U)$ and of $S_L$ are both equal to $L'_2$. So $A(U)$ is dense in $\hat F$ if and only if $S_L$ is dense in $\hat F$.
2. If $t_1$ is Krasner approximable over $L$, then $S_L$ is dense in $\hat F$.
3. The order $(t_1, t_2)$ is of exactly one of the kinds K, WD and N.

Status: a result of this project, checked line by line in a separate reading, with one notation repair, which we apply; it needs no outside input.

This statement is not in Lean.

*Proof.* (1) By Theorem 9.16.2, part 1, $A(U)$ is separable over $N(U)$, and $N(U) \subseteq L$, as recalled in the setting of Section 9.103. Also $A(U) \subseteq F^h \subseteq \hat F$. So $A(U) \subseteq S_L$. By Theorem 9.16.2, part 2, $S_L = L \cdot A(U)$. Since $U \subseteq A(U)$, $L \subseteq L'_2$, so $S_L \subseteq L'_2$. Hence $\operatorname{cl}(A(U)) \subseteq \operatorname{cl}(S_L) \subseteq L'_2 = \operatorname{cl}(A(U))$.

(2) Let $c$ be real. There is $a$, separable algebraic over $L$, with $\nu(t_1 - a) > \max(c, \kappa_L(a))$. Lemma 9.11.1 with $N = \hat F$, which is complete and contains $L$ and $t_1$, gives $a \in \hat F$, so $a \in S_L$. So $t_1$ lies in the closure of $S_L$. This closure is a closed field that contains $L$ and $t_1$, so it contains the closure of $L(t_1)$. That closure is $\hat F$, as in the proof of Lemma 9.107.6.

(3) By part 2, K implies that $S_L$ is dense. So the three kinds exclude each other, and together they cover all cases. $\square$

In an order of kind N, weakness comes free from the purely inseparable obstruction (Proposition 9.105.7 with $M_0 = L'_2$, by Corollary 9.103.13). In an order of kind WD, weakness must come from a Galois gap at every large level (the remark after Proposition 9.105.7). Part C studies this kind.

**Proposition 9.107.9 (the three types of R_bi).** Let $F \in$ R_bi. Then:

1. $\delta(F) = 2$. Both orders are data of T5-R, both derivations are not continuous, and the data are bi-closed.
2. Neither order is of kind K.
3. Exactly one of the following holds. DD: both orders are of kind WD. DP: one order is of kind WD and the other is of kind N. PP: both orders are of kind N.
4. In an order of kind N, say $(t_1, t_2)$, the field $A(U)$ is not dense in $\hat F$, $t_1 \in P(L'_2) \setminus L'_2$, and the conclusions (1) to (4) of Theorem 9.103.19 hold. In type PP, $\hat F \subseteq P(L'_1) \cap P(L'_2)$, and $\hat F$ is the closure of a purely inseparable tower over $L'_2$ and of one over $L'_1$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [EP], through Corollary 9.105.53.

This statement is not in Lean.

*Proof.* (1) By Corollary 9.105.53, part 3, $\delta(F) = 2$. Proposition 9.107.2 gives the claims on the derivations and on bi-closed data. By Theorem 9.107.4, $t_1$ is weak over $L$, so Lemma 9.107.3 makes the swapped data data of T5-R.

(2) This is Theorem 9.107.4.

(3) By part 2 and Proposition 9.107.8, part 3, each order is of kind WD or N.

(4) By Proposition 9.107.8, part 1, $A(U)$ is not dense. The data are data of T5-R with $F \subseteq \operatorname{cl}(t_2)$, so Corollary 9.103.13 gives $t_1 \in P(L'_2) \setminus L'_2$. The hypotheses of Theorem 9.103.19 hold by part 1. For the order $(t_2, t_1)$ the same argument works for the swapped data, since $F \subseteq \operatorname{cl}(t_1)$. In type PP, Theorem 9.103.19, part 4, holds in both orders. $\square$

**Remark 9.107.10 (where the types matter).** By Corollary 9.103.20, part 3, (SEP-NG) can fail at an NG base with $\tau = 1$ and $\delta = 2$ only if the conclusions of Theorem 9.103.19 hold in both orders. For a field of R_bi, this is the type PP. The field $F_\pi$ satisfies the conclusions of Theorem 9.103.19 in the order $(t_2, t_1)$ under (Q) (Theorem 9.104.8). It is Krasner in the order $(t_1, t_2)$ for every $p$ and every admissible choice (Corollary 9.107.56 below), so it is not in R_bi.

### Part B. The doubly inseparable case

We now study the extreme form of type PP. Each generator lies in the closed perfect hull of the closure of the other, and each is transcendental over that closure. We call such data *doubly inseparable*. So $(x, t_1, t_2)$ is doubly inseparable if $t_1 \in P(L_{t_2})$, $t_1$ is transcendental over $L_{t_2}$, $t_2 \in P(L_{t_1})$, and $t_2$ is transcendental over $L_{t_1}$. The word "weak" keeps its meaning of the Setting. We show that doubly inseparable data of T5-R satisfy every condition of R_bi except (O). Then we show what such data need from approximants, and which approximants cannot exist.

**Proposition 9.107.11 (the doubly inseparable case).** Let $(x, t_1, t_2)$ be doubly inseparable data of T5-R. Then:

1. $\delta(F) = 2$, and $\partial_1$ and $\partial_2$ are not continuous.
2. $P(L_{t_1}) = P(L_{t_2}) \supseteq \hat F$, and the data are bi-closed.
3. $F$ is Krasner in neither order, and the swapped data are data of T5-R.
4. $S_{L_{t_2}} = L_{t_2}$ and $S_{L_{t_1}} = L_{t_1}$. So $L'_2 = L_{t_2}$ and $L'_1 = L_{t_1}$, and the conclusions of Theorem 9.103.19 hold in both orders, with the towers $F_j = \hat F \cap L_{t_2}^{1/p^j}$ and $F'_j = \hat F \cap L_{t_1}^{1/p^j}$. We call this the PP pattern.
5. $F \in$ R_bi if and only if $F \in$ (O).

Status: a result of this project, checked line by line in a separate reading, with two wording repairs, which we apply; it needs no outside input.

This statement is not in Lean.

*Proof.* We prove the parts in the order (3), (1), (2), (4), (5).

(3) Proposition 9.80.6, part 2, applies in the order $(t_1, t_2)$, and it gives that $t_1$ is weak over $L_{t_2}$. Its proof uses only Lemma 9.11.1 and part 1 of the same proposition. By Lemma 9.107.3, the swapped data are data of T5-R. Now Proposition 9.80.6, part 2, applies to the swapped data, and it gives that $t_2$ is weak over $L_{t_1}$.

(1) The first sentence of Corollary 9.103.17, part 1, applied to $(x, t_1, t_2)$, gives $t_2 \in \hat F^p(x)$. Applied to the swapped data, which are data of T5-R by part 3, it gives $t_1 \in \hat F^p(x)$. The field $\hat F^p$ is complete, because $y \mapsto y^p$ is a bijection from $\hat F$ onto $\hat F^p$ that multiplies values by $p$. So its finite extension $\hat F^p(x)$ is complete [Kuh-book], and it is closed in $\hat F$. It contains $K_0$, $t_1$ and $t_2$, so it contains $F$ and $\hat F$. Lemma 9.107.1 gives $\delta(F) = 2$, and Proposition 9.107.2 gives the claim on $\partial_1$ and $\partial_2$.

(2) The field $P(L_{t_2})$ is closed and perfect (Lemma 9.80.2, part 1). It contains $K_0$ and $t_1$, so it contains $L_{t_1}$, then $L_{t_1}^{1/p^\infty}$, and then its closure $P(L_{t_1})$. By symmetry the two fields are equal. They contain $\hat F$ by Proposition 9.80.6, part 1. By Lemma 9.80.2, part 2, $P(L_{t_i}) \subseteq \operatorname{cl}(t_i)$. So $F \subseteq \operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$.

(4) Proposition 9.80.6, part 1, gives $S_L = L$. By Theorem 9.16.2, $A(U)$ is separable over $N(U) \subseteq L$, and $A(U) \subseteq \hat F$. So $A(U) \subseteq S_L = L$, and since $U \subseteq A(U)$, $L'_2 = L$. By Lemma 9.107.6, $t_1 \notin L$, so $A(U)$ is not dense in $\hat F$. Theorem 9.103.19 applies by part 1. The same argument works for the swapped data.

(5) This follows from parts 1 and 3 and Theorem 9.107.4. $\square$

So doubly inseparable data give a field with every condition of R_bi except (O). We do not know such data. The rest of this part shows what they need.

**Lemma 9.107.12 (approximants with coefficients in $K_0$).** Let $(x, t_1, t_2)$ be data of T5. The closure of $K_0[t_2]$ is $L_{t_2}$. For $y \in \mathbb{M}$, these statements are equivalent:

1. $y \in P(L_{t_2})$.
2. For each real $E$ there are $n \ge 0$ and $a \in K_0^{1/p^n}[T]$ with $\nu(y - a(t_2^{1/p^n})) \ge E$.
3. For each real $E$ there are $n \ge 0$ and $A \in K_0[T]$ with $\nu(y^{p^n} - A(t_2)) \ge p^nE$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* The field $F$ is immediate over $K_0$ (Lemma 9.1.2, part 2). Let $B \in K_0[t_2]$ be nonzero. The value groups and the residue fields of $F$ and $K_0$ are the same. So there are $c_0 \in K_0$ with $\nu(c_0) = \nu(B)$, and $c_1 \in K_0$ whose residue is the residue of $B/c_0$. Put $c = c_0c_1$. Then $\nu(1 - B/c) > 0$, and
$$\frac1B = \frac1c\sum_{k \ge 0}\Big(1 - \frac Bc\Big)^k.$$
The partial sums lie in $K_0[t_2]$. So $K_0(t_2)$ lies in the closure of $K_0[t_2]$, and the two closures are equal.

The map $u \mapsto u^{1/p^n}$ is a field isomorphism of $\mathbb{M}$ with $\nu(u^{1/p^n}) = \nu(u)/p^n$, so it is a homeomorphism. So $L_{t_2}^{1/p^n}$ is the closure of $K_0^{1/p^n}[t_2^{1/p^n}]$, and $L_{t_2}^{1/p^\infty}$ is the union of these fields. If (1) holds, take $u \in L_{t_2}^{1/p^n}$ with $\nu(y - u) \ge E$, and then $a \in K_0^{1/p^n}[T]$ with $\nu(u - a(t_2^{1/p^n})) \ge E$. This gives (2). Conversely, $a(t_2^{1/p^n}) \in L_{t_2}^{1/p^n}$, so (2) gives (1). Statements (2) and (3) are equivalent with $A = a^{[p^n]}$, because $a(t_2^{1/p^n})^{p^n} = A(t_2)$ and $\nu(u^{p^n}) = p^n\nu(u)$. $\square$

So an approximant of $y$ from $L_{t_2}^{1/p^n}$ of any form can be replaced by a polynomial in $t_2^{1/p^n}$ with coefficients in $K_0^{1/p^n} \subseteq C$. The cost is that its degree is not controlled. So approximants of low degree with coefficients outside $C$ are a special case of approximants with coefficients in $C$ and of any degree. Statement (3) says that the plane curves $X^{p^n} = A_n(Y)$ over $K_0$ pass closer and closer to the point $(y, t_2)$, at the scaled rate.

**Lemma 9.107.13 (algebraic elements of the closed perfect hull).** Let $L_0 \subseteq \mathbb{M}$ be complete, and let $y \in P(L_0)$. Then $y$ is algebraic over $L_0$ if and only if $y \in L_0^{1/p^\infty}$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* Let $y$ be algebraic over $L_0$. Then some $y^{p^k}$ is separable algebraic over $L_0$. The field $P(L_0)$ is perfect (Lemma 9.80.2, part 1), so $y^{p^k} \in P(L_0)$. Lemma 9.80.3, used as in the proof of Lemma 9.105.5, gives $y^{p^k} \in L_0$. So $y \in L_0^{1/p^\infty}$. The converse is clear. $\square$

**Proposition 9.107.14 (the Galois form).** Use the Galois setting of Section 9.105 with a complete field $L_0$ in place of $B$. Let $t \in C_{L_0}$. Then $t \in P(L_0)$ if and only if $\hat\sigma t = t$ for every $\sigma \in G_{L_0}$.

Status: a result of this project, checked line by line in a separate reading, with one wording repair, which we apply; it needs no outside input.

This statement is not in Lean.

*Proof.* Let $t \in P(L_0)$. Each element of $L_0^{1/p^\infty}$ has only one conjugate over $L_0$, so each $\sigma$ fixes it. The map $\hat\sigma$ is continuous, so it fixes the closure $P(L_0)$, and in particular $t$.

Conversely, let each $\hat\sigma$ fix $t$. Let $N$ be the closure of $L_0(t)$, and let $a \in N$ be separable algebraic over $L_0$. Each $\hat\sigma$ fixes $L_0(t)$, so by continuity it fixes $N$ and $a$. Since $\hat\sigma$ restricts to $\sigma$ on $L_0^{sep}$, $\sigma a = a$ for all $\sigma \in G_{L_0}$, and $a \in L_0$. So $L_0^s \cap N = L_0$, and Theorem 9.103.4 gives $t \in P(L_0)$. $\square$

So, for bi-closed data, doubly inseparable means this: $G_{L_{t_2}}$ fixes $t_1$, $G_{L_{t_1}}$ fixes $t_2$, and both generators are transcendental over the other closure. In the language of Corollary 9.105.3, the spectrum of $t_1$ over $L_{t_2}$ is $\{\infty\}$. Krasner approximation in an order excludes $t_1 \in P(L)$ in that order. Indeed, let $a$ be separable over $L$ with $a \notin L$ and $\nu(t_1 - a) > \kappa_L(a)$, and take $\sigma$ with $\nu(\sigma a - a) = \kappa_L(a)$. Then
$$\hat\sigma t_1 - t_1 = (\sigma a - a) + \big(\hat\sigma(t_1 - a) - (t_1 - a)\big),$$
and the second term has value at least $\nu(t_1 - a) > \kappa_L(a)$. So $\hat\sigma t_1 - t_1$ has value $\kappa_L(a) < \infty$, and $t_1 \notin P(L)$. This is Proposition 9.80.6, part 2, seen from the Galois side.

For $g = \sum_ig_iT^i \in \mathbb{M}[T]$ we write $v_G(g) = \min_i\nu(g_i)$ for the Gauss valuation [BGR]. For $g \in C[T]$ and $r \ge 0$ we put $g^{[p^r]} = \sum_ig_i^{p^r}T^i$ and $g^{(r)} = \sum_ig_i^{1/p^r}T^i$. Both lie in $C[T]$, because $C$ is perfect.

**Lemma 9.107.15 (root bound).** Let $G \in C[T]$ have degree $d \ge 1$, and let $y \in \mathbb{M}$ with $\nu(y) \ge 0$ and $\nu(G(y)) > v_G(G)$. Then $G$ has a root $\rho \in C$ with $\nu(y - \rho) \ge (\nu(G(y)) - v_G(G))/d$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [BGR].

This statement is not in Lean.

*Proof.* Write $G = g_d\prod_{i=1}^d(T - \rho_i)$. The $\rho_i$ lie in $C$, because $C$ is algebraically closed (Lemma 9.8.2, part 1). The Gauss valuation is a valuation on $\mathbb{M}[T]$ [BGR], and $v_G(T - \rho) = \min(0, \nu(\rho))$. Let $J = \{i : \nu(\rho_i) < 0\}$, and let $I$ be its complement. Then $v_G(G) = \nu(g_d) + \sum_{i \in J}\nu(\rho_i)$. For $i \in J$, $\nu(y - \rho_i) = \nu(\rho_i)$, because $\nu(y) \ge 0$. So
$$\nu(G(y)) = v_G(G) + \sum_{i \in I}\nu(y - \rho_i).$$
The left side is larger than $v_G(G)$, so $I$ is not empty, and some $i \in I$ has $\nu(y - \rho_i) \ge (\nu(G(y)) - v_G(G))/|I| \ge (\nu(G(y)) - v_G(G))/d$. $\square$

**Lemma 9.107.16 (Liouville bound).** Let $y \in \mathbb{M}$ with $\nu(y) \ge 0$, and put $\Delta = \operatorname{dist}(y, C)$. Then $\Delta \ge 0$, and $\nu(G(y)) \le v_G(G) + \deg(G)\Delta$ for each nonzero $G \in C[T]$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [BGR].

This statement is not in Lean.

*Proof.* $\Delta \ge \nu(y - 0) \ge 0$. If $\deg G = 0$, equality holds. Otherwise the proof of Lemma 9.107.15 gives $\nu(G(y)) = v_G(G) + \sum_{i \in I}\nu(y - \rho_i)$ with $\rho_i \in C$. Each term is at most $\Delta$, and $|I| \le \deg G$. $\square$

**Definition 9.107.17 (low-degree root approximation).** For $y, z \in \mathbb{M}$, the condition (L$(y, z)$) says: for each real $E$ there are $n \ge 0$ and $a \in C[T]$ with $\deg a < p^n$ and $\nu(y - a(z^{1/p^n})) \ge E$. We write (L1) for (L$(t_1, t_2)$) and (L2) for (L$(t_2, t_1)$).

Status: a definition of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

Here $a(z^{1/p^n}) \in C(z^{1/p^n}) \subseteq P(L_z)$, so (L$(y, z)$) implies $y \in P(L_z)$. The approximants are polynomials in $z^{1/p^n}$ of degree less than $p^n$. As functions of $z$, they have "degree less than one".

**Theorem 9.107.18 (no low-degree approximation in both directions).** Let $y_1, y_2 \in \mathbb{M}$ satisfy (L$(y_1, y_2)$) and (L$(y_2, y_1)$). Then $y_1, y_2 \in C$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [BGR].

This statement is not in Lean.

*Proof.* If $y_i = 0$, there is nothing to prove for $y_i$. Let $\ell_1, \ell_2 \in K_0^\times$. Replace $a(T)$ by $\ell_1a(\ell_2^{-1/p^n}T)$. This has the same degree, and its coefficients lie in $C$, because $C$ is perfect. So (L$(y_1, y_2)$) holds for $(\ell_1y_1, \ell_2y_2)$, with the precision moved by the constant $\nu(\ell_1)$. In the same way (L$(y_2, y_1)$) holds for $(\ell_2y_2, \ell_1y_1)$. Since $\Gamma \ne 0$, we can choose the $\ell_i$ with $\nu(\ell_iy_i) \ge 0$. So we may assume $\nu(y_1), \nu(y_2) \ge 0$. We show $y_1 \in C$. The proof for $y_2$ is the same.

Fix $E > 0$. By (L$(y_1, y_2)$), choose $n$ and $a = \sum_{i < p^n}\alpha_iT^i \in C[T]$ with $\nu(y_1 - a(y_2^{1/p^n})) \ge E$. Put $c_a = \max(0, -v_G(a))$. By (L$(y_2, y_1)$), choose $m$ and $b \in C[T]$ with $\deg b < p^m$ and $\nu(e) \ge p^n(E + c_a)$, where $e = y_2 - b(y_1^{1/p^m})$. Put $N = n + m$, $h = e^{1/p^n}$ and $w = b^{(n)}(y_1^{1/p^N})$. The map $u \mapsto u^{1/p^n}$ is a ring automorphism of $\mathbb{M}$, so $y_2^{1/p^n} = w + h$. Here $\nu(h) \ge E + c_a \ge 0$ and $\nu(w) \ge \min(\nu(y_2)/p^n, \nu(h)) \ge 0$.

Taylor's formula with Hasse derivatives gives $a(w + h) - a(w) = \sum_{k \ge 1}a^{[k]}(w)h^k$, where $a^{[k]} = \sum_i\binom ik\alpha_iT^{i-k}$. Since $\nu(w) \ge 0$, $\nu(a^{[k]}(w)) \ge v_G(a) \ge -c_a$. Since $\nu(h) \ge 0$, $\nu(h^k) \ge \nu(h)$. So $\nu(a(y_2^{1/p^n}) - a(w)) \ge \nu(h) - c_a \ge E$, and $\nu(y_1 - a(w)) \ge E$.

Put $c = a \circ b^{(n)} \in C[T]$. Then $a(w) = c(y_1^{1/p^N})$. Either $c$ is constant or $\deg c \le (p^n - 1)(p^m - 1) < p^N$. Put $G = T^{p^N} - c^{[p^N]} \in C[T]$. Frobenius is a ring endomorphism, so $G(y_1) = (y_1 - c(y_1^{1/p^N}))^{p^N}$ and $\nu(G(y_1)) \ge p^NE$. The polynomial $G$ is monic of degree $p^N$, so $v_G(G) \le 0 < p^NE$. Lemma 9.107.15 gives $\rho \in C$ with $\nu(y_1 - \rho) \ge p^NE/p^N = E$. The real $E$ is arbitrary and $C$ is closed, so $y_1 \in C$. $\square$

The scope of Theorem 9.107.18 is narrow, and we state it exactly. The coefficients lie in $C$. The degree in $z^{1/p^n}$ is less than $p^n$, which keeps $G$ monic with the leading term $T^{p^N}$. Both conditions hold at once. Coefficients in $L_z$ or in $K_0(z)$, and degree $p^n$ or more, are not covered by the theorem itself. Lemma 9.107.12 reduces the first to the second, and Theorem 9.107.19 treats the second.

**Theorem 9.107.19 (degree and precision).** Let $y_1, y_2 \in \mathbb{M}$ with $\nu(y_1), \nu(y_2) \ge 0$, and put $\Delta_1 = \operatorname{dist}(y_1, C)$. Let $E \ge 0$, $n, m \ge 0$ and $a, b \in C[T]$, and put $c_a = \max(0, -v_G(a))$. Assume that $\nu(y_1 - a(y_2^{1/p^n})) \ge E$ and $\nu(y_2 - b(y_1^{1/p^m})) \ge p^n(E + c_a)$. Put $N = n + m$ and $c = a \circ b^{(n)} \in C[T]$. Then $\nu(y_1 - c(y_1^{1/p^N})) \ge E$. If $c \ne T^{p^N}$, then
$$E \le v_G(T^{p^N} - c) + \max\big(1, \deg c/p^N\big)\Delta_1.$$

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [BGR].

This statement is not in Lean.

*Proof.* The first claim is the part of the proof of Theorem 9.107.18 before the degree bound, which does not use the degree. Put $G = T^{p^N} - c^{[p^N]}$. Then $G \ne 0$, because $c \ne T^{p^N}$ and $u \mapsto u^{p^N}$ is injective. As before, $\nu(G(y_1)) \ge p^NE$, and $\deg G \le \max(p^N, \deg c)$. Let $\gamma$ be the coefficient of $c$ at $T^{p^N}$. The coefficient of $G$ at $T^{p^N}$ is $1 - \gamma^{p^N} = (1 - \gamma)^{p^N}$, and the other coefficients are the $-c_i^{p^N}$. So $v_G(G) = p^Nv_G(T^{p^N} - c)$. Lemma 9.107.16 gives $p^NE \le p^Nv_G(T^{p^N} - c) + \max(p^N, \deg c)\Delta_1$. Divide by $p^N$. $\square$

Theorem 9.107.18 is the case $\deg c < p^N$ of Theorem 9.107.19. Then $v_G(T^{p^N} - c) \le \nu(1) = 0$, so $E \le \Delta_1$ for every $E$, and $y_1 \in C$.

**Corollary 9.107.20 (consequences of Theorem 9.107.18).**

1. For data of T5, (L1) and (L2) do not both hold.
2. Let $(x, t_1, t_2)$ be data of T5. There are no relations $t_2 = c_1 + \sum_j\mu_jt_1^{1/p^{a_j}}$ and $t_1 = c_2 + \sum_j\mu'_jt_2^{1/p^{b_j}}$ with all $a_j, b_j \ge 1$, all coefficients $c_i, \mu_j, \mu'_j$ in $C$, and summable families of terms. In particular, two towers $t_2 = \sum_jm_{j-1}(t_1 - d_j)^{1/Q_j}$ and $t_1 = \sum_jm'_{j-1}(t_2 - e_j)^{1/R_j}$ of the shape of $F_\pi$ cannot both hold, if all $m_{j-1}, m'_{j-1}, d_j, e_j$ lie in $C$, the $Q_j$ and $R_j$ are powers of $p$ with $Q_j, R_j \ge p$, and the paired terms $m_{j-1}(t_1 - d_j)^{1/Q_j}$ and $m'_{j-1}(t_2 - e_j)^{1/R_j}$ tend to $0$.
3. In $F_\pi$ (Setting 9.80.11), (L2) holds. If the data of $F_\pi$ are data of T5, for example under (Q) of Section 9.104 (Proposition 9.104.1 and Theorem 9.104.7, part 1), then (L1) fails.

Status: a result of this project, checked line by line in a separate reading, with two repairs of scope and hypothesis, which we apply; it needs no outside input beyond [BGR].

This statement is not in Lean.

*Proof.* (1) By Proposition 9.8.6, $t_2 \notin \operatorname{cl}(\emptyset) = C$. Apply Theorem 9.107.18.

(2) Only finitely many distinct exponents $a_j \le n$ occur. Terms with the same exponent combine, because the family is summable and $C$ is closed. Each term $\mu_jt_1^{1/p^{a_j}} = \mu_j(t_1^{1/p^n})^{p^{n-a_j}}$ with $a_j \le n$ has degree at most $p^{n-1}$ in $t_1^{1/p^n}$. So the partial sum $c_1 + \sum_{a_j \le n}\mu_jt_1^{1/p^{a_j}}$ is $a(t_1^{1/p^n})$ with $a \in C[T]$ and $\deg a < p^n$. The family is summable, so for each $E$ only finitely many terms have value below $E$. Take $n$ at least the largest $a_j$ among them. Then the rest has value at least $E$, and (L2) holds. In the same way (L1) holds. This contradicts part 1. For the towers, $(t_1 - d_j)^{1/Q_j} = t_1^{1/Q_j} - d_j^{1/Q_j}$, because $Q_j$ is a power of $p$. We group the paired terms: the sum of the paired terms with $Q_j \le p^n$ is a polynomial in $t_1^{1/p^n}$ over $C$ of degree less than $p^n$, and the rest has large value. So (L2) holds, in the same way (L1) holds, and part 1 applies.

(3) Here $a_n = \sum_{j \le n}m_{j-1}(t_1^{1/Q_j} - d_j^{1/Q_j})$ with $m_{j-1}, d_j \in K_0$. So $a_n$ is a polynomial in $t_1^{1/Q_n}$ over $K_0^{1/Q_n} \subseteq C$, of degree $Q_n/Q_1 < Q_n$. Also $\nu(t_2 - a_n) \to \infty$ (Setting 9.80.11). So (L2) holds. If the data are data of T5, part 1 shows that (L1) fails. $\square$

Part 2 holds for every choice of $p$-power exponents and coefficients in $C$. It does not cover terms with integer exponents or with exponents $u/p^a$ where $p \nmid u$, coefficients in $L_{t_1}$ or in $K_0(t_1)$, or approximants of degree $p^n$ or more in $t_1^{1/p^n}$. Part 3 is weaker than the fact $t_1 \notin P(L_{t_2})$ in $F_\pi$, where this fact is known. It follows from Krasner approximation in the order $(t_1, t_2)$ together with $t_1 \notin L$ (Proposition 9.107.14 and the paragraph after it). So it is known whenever (Q) holds: Krasner approximation comes from Proposition 9.104.12 for $p \ge 3$ and from Theorem 9.107.54 for $p = 2$, and $t_1 \notin L$ comes from Theorem 9.104.7, part 1. Part 3 agrees with Proposition 9.105.18, which gives $F_\pi$ an additive relation $\Psi(t_1) = t_2 + c_*$ of root type in one direction only.

By Theorem 9.107.18, doubly inseparable data with approximants whose coefficients lie in $C$ need, for arbitrarily large precision and in at least one of the two orders, approximants of degree at least $p^n$ in $z^{1/p^n}$. The next corollary makes this exact.

**Corollary 9.107.21 (what doubly inseparable data need).** Let $(x, t_1, t_2)$ be doubly inseparable data of T5. Choose $\ell_1, \ell_2 \in K_0^\times$ with $\nu(\ell_it_i) \ge 0$, and put $y_1 = \ell_2t_2$, $y_2 = \ell_1t_1$ and $\Delta = \operatorname{dist}(y_1, C)$.

1. $\Delta < \infty$.
2. For each $E \ge 0$ there are $n, m \ge 0$, $a \in K_0^{1/p^n}[T]$ and $b \in K_0^{1/p^m}[T]$ that satisfy the two hypotheses of Theorem 9.107.19. For all such data, either $c = a \circ b^{(n)} = T^{p^N}$, or $E \le v_G(T^{p^N} - c) + \max(1, \deg c/p^N)\Delta$.
3. So along a sequence $E \to \infty$, $\deg c/p^N$ is unbounded, or $v_G(T^{p^N} - c)$ is unbounded, with the value $\infty$ allowed.
4. Let $K \ge 1$ be real, let $\deg a \le Kp^n$ and $\deg b \le Kp^m$, and let $\gamma \ne 1$ be the coefficient of $c$ at $T^{p^N}$. Then $E \le \nu(1 - \gamma) + K^2\Delta$. If $E > \nu(1 - \gamma)$, then there is $\rho \in C$ with $\nu(y_1 - \rho) \ge (E - \nu(1 - \gamma))/K^2$, and this form is equivalent to the first.

Status: a result of this project, checked line by line in a separate reading, with one wording repair, which we apply; it needs no outside input beyond [BGR].

This statement is not in Lean.

*Proof.* (1) $t_2 \notin C$ by Proposition 9.8.6, $C$ is closed, and $\nu(\ell_2)$ is finite.

(2) Lemma 9.107.12 for $t_1 \in P(L_{t_2})$ and for $t_2 \in P(L_{t_1})$, which uses the data of T5 and the swapped data, gives approximants at every precision with coefficients in $K_0^{1/p^n}$. Scaling by the $\ell_i$, as in the proof of Theorem 9.107.18, keeps the coefficients in $K_0^{1/p^n}$ and moves the precision by a constant. Choose $a$ first, and then $b$ at the precision $p^n(E + c_a)$. Theorem 9.107.19 applies.

(3) This follows from part 2, since $\Delta < \infty$.

(4) $\deg c \le \deg a\cdot\deg b \le K^2p^N$, so $\max(1, \deg c/p^N) \le K^2$, and $v_G(T^{p^N} - c) \le \nu(1 - \gamma)$. Part 2 gives the first inequality. For the second form, put $G = T^{p^N} - c^{[p^N]}$. Then $\nu(G(y_1)) \ge p^NE > p^N\nu(1 - \gamma) \ge v_G(G)$ and $\deg G \le K^2p^N$. Lemma 9.107.15 gives $\rho \in C$ with $\nu(y_1 - \rho) \ge (p^NE - p^N\nu(1 - \gamma))/(K^2p^N)$. Conversely, such a $\rho$ gives $\Delta \ge (E - \nu(1 - \gamma))/K^2$, which is the first inequality. $\square$

So doubly inseparable data need near-inverse pairs. The composed approximant $c$ must tend to $T^{p^N}$ in the Gauss norm, or its degree must outgrow $p^N$. The case $c = T^{p^N}$ is described exactly.

**Proposition 9.107.22 (exact inverse pairs).** Let $a, b \in C[T]$ be nonconstant with $a \circ b = T^q$ for some $q \ge 1$. Then $a = \alpha(T - \beta)^d$ and $b = \lambda T^e + \beta$, with $\alpha\lambda^d = 1$ and $de = q$. If $q = p^N$, then $d$ and $e$ are powers of $p$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* Write $a = \alpha\prod_i(T - \beta_i)^{d_i}$ with distinct $\beta_i \in C$. Then $T^q = \alpha\prod_i(b - \beta_i)^{d_i}$. The factors $b - \beta_i$ are pairwise coprime, because two of them differ by a nonzero constant. By unique factorization, each $b - \beta_i$ is a constant times a power of $T$. A power $T^k$ with $k \ge 1$ divides at most one of them. No $b - \beta_i$ is constant, because $b$ is not constant. So there is only one $\beta_i = \beta$, and $b - \beta = \lambda T^e$. Then $T^q = \alpha\lambda^dT^{de}$. If $q = p^N$, then $d$ and $e$ divide $p^N$. $\square$

So the case $c = T^{p^N}$ of Corollary 9.107.21 is an affine Frobenius pair: $a(y_2^{1/p^n}) = \alpha(y_2^{1/p^n} - \beta)^{p^r}$ and $b(y_1^{1/p^m}) = \lambda y_1^{p^s/p^m} + \beta$. Then $y_2$ is approximated by $\lambda y_1^{p^{s-m}} + \beta$ with $\lambda, \beta \in K_0^{1/p^\infty}$. When $s \ge m$, this is a relation of power type.

**Lemma 9.107.23 (additive series over $C$).** Let $\Phi(z) = \sum_{j \ge -J}a_jz^{p^{-j}}$ with $J \ge 0$ an integer, all $a_j \in C$, $\nu(a_j) \to \infty$, and some $a_j \ne 0$. Let $y \in \mathbb{M}$ with $\Phi(y) \in C$. Then $y \in C$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [BGR].

This statement is not in Lean.

*Proof.* The series converges at every $y$, since $\nu(a_j) + \nu(y)p^{-j} \to \infty$. Replacing $y$ by $\ell y$ with $\ell \in K_0^\times$ replaces $a_j$ by $a_j\ell^{p^{-j}} \in C$, and $\nu(a_j\ell^{p^{-j}}) \to \infty$ still. So we may assume $\nu(y) \ge 0$. Fix $j_0$ with $a_{j_0} \ne 0$. For $K \ge j_0$ put $P_K(T) = \sum_{-J \le j \le K}a_jT^{p^{K-j}} \in C[T]$ and $w = y^{1/p^K}$. Then $P_K(w) = \sum_{j \le K}a_jy^{p^{-j}}$, and
$$\nu(\Phi(y) - P_K(w)) \ge \tau_K := \min_{j > K}\nu(a_j),$$
with $\tau_K \to \infty$. Put $G = P_K - \Phi(y) \in C[T]$. Its coefficient at $T^{p^{K-j_0}}$ is $a_{j_0}$, and $p^{K-j_0} \ge 1$, so $v_G(G) \le \nu(a_{j_0})$. Its degree is at most $p^{K+J}$. For large $K$, $\nu(G(w)) \ge \tau_K > \nu(a_{j_0}) \ge v_G(G)$. Lemma 9.107.15 gives $\rho \in C$ with $\nu(w - \rho) \ge (\tau_K - \nu(a_{j_0}))/p^{K+J}$. So $\nu(y - \rho^{p^K}) = p^K\nu(w - \rho) \ge (\tau_K - \nu(a_{j_0}))/p^J$, and this tends to $\infty$. The field $C$ is closed and $\rho^{p^K} \in C$, so $y \in C$. $\square$

**Corollary 9.107.24 (exact additive relations).** Let $(x, t_1, t_2)$ be data of T5. There are no relations
$$t_2 = c_1 + \Phi(t_1), \qquad t_1 = c_2 + \Phi'(t_2),$$
with $c_1, c_2 \in C$, $\Phi = \sum_{j \ge 1}a_jz^{p^{-j}}$ and $\Phi' = \sum_{k \ge 0}a'_kz^{p^{-k}}$, where all coefficients lie in $C$ and $\nu(a_j), \nu(a'_k) \to \infty$. The same holds with the roles of $\Phi$ and $\Phi'$ exchanged.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [BGR].

This statement is not in Lean.

*Proof.* Put $z = t_2$. The maps $u \mapsto u^{p^{-j}}$ are additive and continuous, so $\Phi(\Phi'(z)) = \sum_j\sum_ka_j(a'_k)^{p^{-j}}z^{p^{-j-k}}$, summed first over $k$ and then over $j$. The terms of the double family have the values $\nu(a_j) + \nu(a'_k)p^{-j} + \nu(z)p^{-j-k}$. Since $\nu(a_j) \to \infty$, $\inf_k\nu(a'_k) > -\infty$ and $\nu(a'_k) \to \infty$, these values tend to $\infty$ along the cofinite filter on the pairs $(j, k)$. In a complete non-archimedean field such a family is summable in any order. Group the terms by $s = j + k \ge 1$. This gives $\Phi \circ \Phi' = \Theta$ with $\Theta = \sum_{s \ge 1}b_sz^{p^{-s}}$, $b_s = \sum_{j+k=s}a_j(a'_k)^{p^{-j}} \in C$ and $\nu(b_s) \to \infty$. Substitution gives $t_2 = c_1 + \Phi(c_2) + \Theta(t_2)$, so $(\Theta - \mathrm{id})(t_2) \in C$. The series $\Theta - \mathrm{id}$ has the coefficient $-1$ at $z^1$, so it is not zero. Lemma 9.107.23 gives $t_2 \in C$, and this contradicts Proposition 9.8.6.

With the roles exchanged, $t_2 = c_1 + \Phi'(t_1)$ and $t_1 = c_2 + \Phi(t_2)$. Then $t_2 = c_1 + \Phi'(c_2) + (\Phi' \circ \Phi)(t_2)$. The same argument shows that $\Phi' \circ \Phi$ is an additive series over $C$ with only the exponents $p^{-s}$, $s \ge 1$, and with coefficients whose values tend to $\infty$. Lemma 9.107.23 again gives $t_2 \in C$. $\square$

Corollary 9.107.24 covers the towers of $F_\pi$ with no condition on paired terms. In Setting 9.80.11, $\Psi(z) = \sum_jm_{j-1}z^{1/Q_j}$ has $\nu(m_{j-1}) = \mu_{j-1} \to \infty$, and $t_2 = \Psi(t_1) - c_*$ with $c_* = \sum_jm_{j-1}d_j^{1/Q_j}$ (Proposition 9.105.18). The terms of $c_*$ lie in $K_0^{1/p^\infty} \subseteq C$ and tend to $0$, so $c_* \in C$. So no relation $t_1 = c_2 + \Phi'(t_2)$ of the form above holds in $F_\pi$. The new case is a linear term on one side ($k = 0$), which has degree $p^n$ in $t^{1/p^n}$ and lies outside Theorem 9.107.18. Corollary 9.107.24 does not cover integer exponents other than $1$ on the side of $\Phi'$, or coefficients outside $C$.

**Proposition 9.107.25 (a design criterion).** Let $(x, t_1, t_2)$ be data of T5-R. Assume that $t_1$ is a limit of elements of $K_0^{1/p^\infty}[t_2^{1/p^\infty}]$, that $t_2$ is a limit of elements of $K_0^{1/p^\infty}[t_1^{1/p^\infty}]$, that $t_1 \notin L_{t_2}^{1/p^\infty}$, and that $t_2 \notin L_{t_1}^{1/p^\infty}$. Then the data are doubly inseparable, and $F \in$ R_bi if and only if $F \in$ (O). Also $K_0^{1/p^n} \cap H = K_0$ for each $n \ge 0$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* Each element of $K_0^{1/p^\infty}[t_2^{1/p^\infty}]$ lies in $K_0^{1/p^n}[t_2^{1/p^n}]$ for some $n$. By Lemma 9.107.12, $t_1 \in P(L_{t_2})$. In the same way $t_2 \in P(L_{t_1})$, by Lemma 9.107.12 for the swapped data, which are data of T5 (Lemma 9.1.2, part 2). By Lemma 9.107.13, $t_1$ is transcendental over $L_{t_2}$, and $t_2$ is transcendental over $L_{t_1}$. Proposition 9.107.11 gives the rest.

For the last claim, $x$ is $p$-independent in $H$ (Lemma 9.8.19). So the monomials $x^\varepsilon$ with $0 \le \varepsilon_i < p$ are linearly independent over $H^p$. They span $K_0$ over $K_0^p$, because $k$ is perfect. Let $u \in K_0 \cap H^p$, and write $u = \sum_\varepsilon c_\varepsilon^px^\varepsilon$ with $c_\varepsilon \in K_0$. Comparing with $u = u\cdot x^0$ gives $u = c_0^p \in K_0^p$. So $K_0 \cap H^p = K_0^p$. Now let $u \in H$ with $u^{p^n} \in K_0$. Then $u^{p^{n-1}} \in H$ and $(u^{p^{n-1}})^p \in K_0 \cap H^p = K_0^p$, so $u^{p^{n-1}} \in K_0$. Induction on $n$ gives $u \in K_0$. $\square$

So a design inside $H$ meets this obstruction. If $t_2^{1/p^n} \notin H$ for all $n \ge 1$, then the approximants of Proposition 9.107.25 cannot have all their coefficients in $H$. In that case the limits lie in $H$ only through cancellation, as $t_2 = \sum_jm_{j-1}(t_1 - d_j)^{1/Q_j}$ does in $F_\pi$. Corollary 9.107.21 says that the cancellation must be arranged in both orders, with near-inverse composed approximants. We know no such design. The designs of this shape that we know are the fields $F_\pi$. Proposition 9.104.12 and Part E show that they are Krasner in the order $(t_1, t_2)$ for every $p$ and every admissible choice (Corollary 9.107.56). Without the hypothesis on $t_2^{1/p^n}$, the claim about the coefficients is only a heuristic.

**Remark 9.107.26 (local exponents and formal inverses).** This is a heuristic remark, and no proof in this section uses it. Write a polynomial in $z^{1/p^n}$ as a function $\Phi$ near $z = t_1$. The term $(t_1 + h)^{u/p^n}$ gives $h^e$ with the smallest exponent $e = p^{v_p(u)}/p^n$, by Lucas's theorem. So a relation $t_2 = \Phi(t_1)$ of root type has a local exponent $p^{-a}$ with $a \ge 1$. An inverse relation $t_1 = \Psi(t_2)$ would need the local exponent $p^a \ge p$. Then every term of $\Psi$ has an integral exponent divisible by $p$, so $\Psi$ is of power type, not of root type. Formal inverses point the same way. Let $\Phi(z) = \lambda z + \sum_{j \ge 1}a_jz^{p^{-j}}$ with $\lambda \ne 0$. The formal inverse $\Psi = \sum_{s \ge 0}b_sz^{p^{-s}}$ has $b_0 = \lambda^{-1}$ and $b_s = -\lambda^{-1}\sum_{j=1}^sa_jb_{s-j}^{p^{-j}}$. The chain through $j = 1$ alone gives a term of value $x_s$ with $x_s = \nu(a_1) - \nu(\lambda) + x_{s-1}/p$, and
$$x_s \to \frac{p(\nu(a_1) - \nu(\lambda))}{p - 1},$$
a bounded value. Unless other terms cancel it, $\nu(b_s)$ stays bounded, and $\Psi(y)$ does not converge. This matches $F_\pi$, where $t_1$ is recovered from $t_2$ through the separable polynomials $g_n$ of Section 9.80, which is the Krasner side. These arguments are not proofs. The relations $\Phi$ and $\Psi$ hold only at the points $t_1$ and $t_2$, not on a neighbourhood. For an infinite sum such as $t_2$ in $F_\pi$ the local exponent is not defined. Cancellations in the formal inverse are not excluded. If the heuristic were a theorem, it would exclude doubly inseparable data. The missing step is this: near-inverse pairs of high degree force a separable approximant in one order.

### Part C. Dense weak orders

In this part we study an order of kind WD. We say that the *dense setting* holds if $(x, t_1, t_2)$ are data of T5-R, $\delta(F) = 2$, and $S_L$ is dense in $\hat F$. In the dense setting the data are bi-closed (Proposition 9.107.2), so $F \subseteq \operatorname{cl}(t_2)$, and Proposition 9.105.6, part 1, gives $t_1 \in C_L$. So the Galois setting of Section 9.105 applies with $B = L$ and $t = t_1$, and we use its objects $d(\sigma)$, $H_D$, $M_D$ and $\operatorname{Sp}^*$. Admissible fields, the field $B^\sharp = B(x^{1/p})$ and the budget $\chi(B) = \operatorname{dist}(\varpi, B^\sharp)$ with $\varpi = t_2^{1/p}$ are as in Definition 9.105.37. A *weak constant* of $t_1$ is a real number $c_w$ such that no $a$, separable algebraic over $L$, has $\nu(t_1 - a) > \max(c_w, \kappa_L(a))$. By the definition of Krasner approximability, $t_1$ is weak if and only if it has a weak constant.

**Proposition 9.107.27 (the Galois tower in a dense order).** Assume the dense setting.

1. Each $M_D$ is a finite, separable and immediate extension of $L$ inside $S_L$, and it is admissible. Also $S_L = \bigcup_DM_D$.
2. $\operatorname{Sp}^*$ is infinite, and $\operatorname{Sp}^* \cap (-\infty, D)$ is finite for each real $D$.
3. Fix a real number $c$, and write $\operatorname{Sp}^* \cap (c, \infty) = \{s_1 < s_2 < \cdots\}$. Then $s_i \to \infty$. For $D \in (s_i, s_{i+1}]$ the field $M_D$ does not depend on $D$. Call it $P_i$. Then $P_1 \subseteq P_2 \subseteq \cdots$, $\bigcup_iP_i = S_L$, and $u_i = \operatorname{dist}(t_1, P_i)$ increases to $\infty$.
4. $\operatorname{dist}(t_1, P(P_i)) \ge s_{i+1}$ for each $i$.
5. If $t_1$ is weak and $c$ is at least a weak constant of $t_1$, then $u_i \le s_i$ for all $i$. Conversely, if $u_i \le s_i$ for all large $i$, then $t_1$ is weak. So in the dense setting the order $(t_1, t_2)$ is of kind WD if and only if $u_i \le s_i$ for all large $i$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [Kuh-book].

This statement is not in Lean.

*Proof.* (1) Proposition 9.105.6, part 2, gives $M_D \subseteq S_L$, finite and immediate over $L$. By definition $M_D \subseteq L^{sep}$, so $M_D/L$ is separable. A finite, separable and immediate extension of the admissible field $L$ is admissible, by the paragraph after Definition 9.105.37. By Lemma 9.107.6, $t_1$ is transcendental over $L$, so Proposition 9.105.6, part 3, gives $S_L = \bigcup_DM_D$.

(2) The second claim is Lemma 9.105.4, part 2. Suppose that $\operatorname{Sp}^*$ is finite, and let $D$ exceed all its elements. For $D'' \ge D$ no $\sigma$ has $d(\sigma) \in [D, D'')$, so $H_{D''} = H_D$ and $M_{D''} = M_D$. The fields $M_{D'}$ increase with $D'$ (Lemma 9.105.2, part 1). So $S_L = M_D$ by part 1. The field $M_D$ is finite over the complete field $L$, so it is complete [Kuh-book], and so it is closed in $\mathbb{M}$. Since $S_L$ is dense in $\hat F$, $\hat F = M_D$, and $t_1$ is algebraic over $L$. This contradicts Lemma 9.107.6.

(3) By part 2, the set $\operatorname{Sp}^* \cap (c, \infty)$ is infinite and meets each bounded interval in a finite set. So $s_i \to \infty$. Let $D \in (s_i, s_{i+1}]$. Each $\sigma \in H_D$ has $d(\sigma) \ge D > c$, so $d(\sigma) \in \{s_1, s_2, \dots\} \cup \{\infty\}$, and $d(\sigma) \ge D$ holds if and only if $d(\sigma) \ge s_{i+1}$. So $H_D = H_{s_{i+1}}$, and $P_i = M_{s_{i+1}}$. The fields $P_i$ increase, and they are cofinal among the $M_D$, so $\bigcup_iP_i = S_L$ by part 1. The numbers $u_i$ increase. Since $t_1$ lies in the closure of $S_L = \bigcup_iP_i$, $\sup_iu_i = \infty$.

(4) This is Lemma 9.105.49, part 2, with $D = s_{i+1}$. That lemma assumes (H), but the proof of part 2 does not use it. We give the argument. Put $K = P(P_i)$. The field $C_L$ is closed, perfect and contains $P_i$, so $K \subseteq C_L$, and the closure of $K^{ac}$ is $C_L$. Let $\tau \in G_K$. Its restriction $\sigma$ to $L^{ac}$ lies in $G_L$ and fixes $P_i$, so $\sigma \in \operatorname{Gal}(L^{sep}/P_i) = H_{s_{i+1}}$, and $\nu(\hat\tau t_1 - t_1) = d(\sigma) \ge s_{i+1}$. Let $c' < s_{i+1}$. Choose $\alpha \in K^{ac}$ with $\nu(t_1 - \alpha) > s_{i+1}$. For each $\tau \in G_K$,
$$\tau\alpha - \alpha = \hat\tau(\alpha - t_1) + (\hat\tau t_1 - t_1) + (t_1 - \alpha)$$
has value at least $s_{i+1}$. So each $K$-conjugate of $\alpha$ lies within $s_{i+1}$ of $\alpha$. The field $K$ is perfect, and Lemma 9.103.3 with $\varepsilon = s_{i+1} - c'$ gives $b \in K$ with $\nu(\alpha - b) > c'$. So $\nu(t_1 - b) > c'$. Since $c' < s_{i+1}$ is arbitrary, $\operatorname{dist}(t_1, K) \ge s_{i+1}$.

(5) Let $c_w \le c$ be a weak constant. Suppose that some $a \in P_i$ has $D' = \nu(t_1 - a) > s_i$. Then $D' > c$, and $D' < \infty$, since $t_1$ is transcendental over $L$. If $D' \le s_{i+1}$, then $M_{D'} = P_i$ by part 3, so $a \in M_{D'}$. If $D' > s_{i+1}$, then $a \in P_i = M_{s_{i+1}} \subseteq M_{D'}$. In both cases Lemma 9.105.2, part 3, gives $\kappa_L(a) < D'$. So $\nu(t_1 - a) > \max(c_w, \kappa_L(a))$, and $a$ is separable algebraic over $L$. This is false. So every $a \in P_i$ has $\nu(t_1 - a) \le s_i$, and $u_i \le s_i$.

Conversely, apply Corollary 9.105.3, part 3, with $R_N = s_N$. Its hypothesis holds: if $d(\sigma) > s_1$, then $d(\sigma) > c$, so $d(\sigma) \in \{s_1, s_2, \dots\} \cup \{\infty\}$. Its field $M_N$ is $P_N$. If $u_N \le s_N$ for all $N \ge N_0$, then for $N \ge N_0$ no $a \in P_N$ has $\nu(t_1 - a) > s_N$. So $t_1$ is not Krasner approximable over $L$. Since $S_L$ is dense, the order is of kind WD. $\square$

So in an order of kind WD at $\delta = 2$, for every $c$ at least a weak constant and every $i$,
$$u_i \le s_i < s_{i+1} \le \operatorname{dist}(t_1, P(P_i)), \qquad u_i \to \infty. \tag{C1}$$
At $\delta = 1$ the gap $\operatorname{dist}(t_1, P(P_i)) - u_i$ is at most a constant $C_0$, under the hypotheses of Proposition 9.105.10 (Theorem 9.105.8). At $\delta = 2$ no such bound is known, and Proposition 9.107.33 shows that Theorem 9.105.8 cannot give one.

**Theorem 9.107.28 (the inseparable loss at every deficit).** Let $(x, t_1, t_2)$ be data of T5-R, with any $\delta(F)$. Let $T \in \hat F$, and let $B \subseteq B'$ be admissible subfields of $\hat F$. Then
$$\operatorname{dist}(T, B) \ge \min\big(\operatorname{dist}(T, P(B)),\ \operatorname{dist}(T, B')\big) - p\big(\chi(B') - \chi(B)\big).$$

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [EP], through Lemma 9.105.40.

This statement is not in Lean.

*Proof.* This is Theorem 9.105.47 without the hypothesis (H). We check that the proofs of Lemma 9.105.46 and Theorem 9.105.47 use (H) at one point only, and that this point holds for all data of T5-R.

- Lemma 9.105.46, part 1, uses that the elements $x^{e/p}$ with $e \in \{0, \dots, p-1\}^m$ form a valuation basis of $\hat F(x^{1/p})$ over $\hat F$. The proof of Lemma 9.105.38, part 1, gives this from $\nu(\hat F^\times) = \Gamma$ alone: the values $\nu(x^{e/p})$ lie in distinct cosets of $\Gamma$ in $\frac1p\Gamma$, so for $c_e \in \hat F$ the nonzero terms $c_ex^{e/p}$ have distinct values, and $\nu(\sum_ec_ex^{e/p}) = \min_e\nu(c_ex^{e/p})$. For all data of T5-R, $F/K_0$ and $\hat F/F$ are immediate, so $\nu(\hat F^\times) = \Gamma$.
- Lemma 9.105.46, part 2, uses Lemma 9.105.38, parts 2 and 4, and Lemma 9.105.40, part 2, for $B$ and for $B'$. These need only that $B$ and $B'$ are admissible. It also uses part 1 for $T$, which is the point above.
- Theorem 9.105.47 applies Lemma 9.105.46, part 2, to $T^{p^r} \in \hat F$, and it uses only the Frobenius map. It does not use (H) again.

The half $t_1 \in C_L$ of (H) is not used at all. So the proofs go through word for word. $\square$

At $\delta = 2$ we cannot take $B' = \hat F$, because $\hat F$ is not admissible (Remark 9.105.54). In the dense setting the levels $P_j$ are admissible subfields of $\hat F$ (Proposition 9.107.27, part 1), so $B' = P_j$ is allowed.

**Proposition 9.107.29 (the budget at deficit two).** Let $(x, t_1, t_2)$ be data of T5-R with $\delta(F) = 2$.

1. There are unique $c_\mu \in \hat F$, for $\mu \in \{0, \dots, p-1\}^m$, with $\varpi = \sum_\mu c_\mu x^{\mu/p}$.
2. For each admissible $B \subseteq \hat F$,
$$\chi(B) = \min_\mu\big(\operatorname{dist}(c_\mu, B) + \nu(x^{\mu/p})\big) < \infty.$$
3. In the dense setting, $\chi(P_i)$ increases to $\infty$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* (1) By Lemma 9.107.1, $\hat F = \hat F^p(x)$, and the monomials $x^\mu$ form a basis of $\hat F$ over $\hat F^p$. So $t_2 = \sum_\mu c_\mu^px^\mu$ with unique $c_\mu \in \hat F$. Take $p$-th roots in $\mathbb{M}$.

(2) Let $b = \sum_\mu b_\mu x^{\mu/p} \in B^\sharp$ with $b_\mu \in B$. Then $\varpi - b = \sum_\mu(c_\mu - b_\mu)x^{\mu/p}$ has its coefficients in $\hat F$. By the valuation basis in the proof of Theorem 9.107.28, $\nu(\varpi - b) = \min_\mu(\nu(c_\mu - b_\mu) + \nu(x^{\mu/p}))$. The $b_\mu$ can be chosen independently, so the supremum over $b$ is the stated minimum. It is finite by Lemma 9.105.38, part 3.

(3) The numbers $\chi(P_i)$ increase by Lemma 9.105.38, part 4. Each $c_\mu$ lies in $\hat F$, and $\hat F$ is the closure of $S_L = \bigcup_iP_i$ (Proposition 9.107.27, part 3). So $\operatorname{dist}(c_\mu, P_i) \to \infty$ for each $\mu$, and part 2 gives $\chi(P_i) \to \infty$. $\square$

So in a dense order at $\delta = 2$ each level has a finite budget, and the budgets tend to $\infty$.

**Theorem 9.107.30 (weakness and density force budget growth).** Assume the dense setting, let $t_1$ be weak, and let $c$, $s_i$, $P_i$ and $u_i$ be as in Proposition 9.107.27, part 5. Let $i < j$.

1. If $u_j \le s_{i+1}$, then $u_j - u_i \le p(\chi(P_j) - \chi(P_i))$. In particular $u_{i+1} - u_i \le p(\chi(P_{i+1}) - \chi(P_i))$, and $u_N - u_1 \le p(\chi(P_N) - \chi(P_1))$ for all $N$.
2. If $u_j \ge s_{i+1}$, then $s_{i+1} - s_i \le s_{i+1} - u_i \le p(\chi(P_j) - \chi(P_i))$. Such $j$ exist, since $u_j \to \infty$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [EP], through Theorem 9.107.28.

This statement is not in Lean.

*Proof.* Theorem 9.107.28 with $T = t_1$, $B = P_i$ and $B' = P_j$, which are admissible by Proposition 9.107.27, part 1, together with Proposition 9.107.27, part 4, gives
$$u_i \ge \min(s_{i+1}, u_j) - p\big(\chi(P_j) - \chi(P_i)\big).$$
(1) Here the minimum is $u_j$. For $j = i + 1$, $u_{i+1} \le s_{i+1}$ by Proposition 9.107.27, part 5, so the hypothesis holds. Add these inequalities for $i = 1, \dots, N - 1$.

(2) Here the minimum is $s_{i+1}$, and $u_i \le s_i$ by Proposition 9.107.27, part 5. $\square$

This is Steps 2 to 4 of the proof of Theorem 9.105.50, at $\delta = 2$. At $\delta = 1$ the budget is bounded, and part 1 contradicts $u_N \to \infty$. At $\delta = 2$ the budget is unbounded (Proposition 9.107.29, part 3), and part 1 only says that the budget must grow at least at the rate $u_N/p$.

**Corollary 9.107.31 (a budget criterion).** Assume the dense setting, and fix a real $c$, with $s_i$, $P_i$ and $u_i$ as in Proposition 9.107.27, part 3. Suppose that for infinitely many $i$ there is $j > i$ with $u_j \ge s_{i+1}$ and $p(\chi(P_j) - \chi(P_i)) < s_{i+1} - s_i$. Then $t_1$ is Krasner approximable over $L$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [EP], through Theorem 9.107.28.

This statement is not in Lean.

*Proof.* Suppose that $t_1$ is weak, with a weak constant $c_w$. The levels for the constant $\max(c, c_w)$ are the levels $P_i$ with $s_i > c_w$, after a shift of the index. So Theorem 9.107.30, part 2, applies for all large $i$, and it contradicts the hypothesis. $\square$

**Corollary 9.107.32 (additive relations).** Assume the dense setting, and let $F$ satisfy (ADD) of Definition 9.105.13 with $\Phi$ and $D_1$. Fix $c$ at least a weak constant of $t_1$ if $t_1$ is weak. Then infinitely many coefficients of $\Phi$ are nonzero, and $\operatorname{Sp}^* \cap [D_1, \infty)$ lies in the breakpoint set $\mathcal{B}(\Phi)$. If $t_1$ is weak, then for each $G_0 > 0$ there are infinitely many $i$ with $s_{i+1} - s_i > G_0$. For each such $i$ and each $j$ with $u_j \ge s_{i+1}$, $\chi(P_j) - \chi(P_i) > G_0/p$. In particular the budget jump from $P_i$ to the first $P_j$ with $u_j \ge s_{i+1}$ exceeds $G_0/p$.

Status: a result of this project, checked line by line in a separate reading, with one wording repair, which we apply; it needs no outside input beyond [EP], through Theorem 9.107.28.

This statement is not in Lean.

*Proof.* We follow the proof of Theorem 9.105.16, part 1, with Proposition 9.107.27, part 2, in place of Proposition 9.105.10, part 2. Let $\sigma \in H_{D_1}$ with $d(\sigma) < \infty$. Then $\hat\sigma t_1 - t_1$ is a nonzero zero of $\Phi$, so $d(\sigma) \in \mathcal{B}(\Phi)$ (Lemma 9.105.14, part 1). If only finitely many coefficients were nonzero, $\Phi$ would have finitely many zeros (Lemma 9.105.14, part 4), so $\operatorname{Sp}^*$ would be finite, against Proposition 9.107.27, part 2. By Lemma 9.105.14, part 3, $\mathcal{B}(\Phi)$ has gaps $(b_k, b_{k+1})$ with $b_{k+1} - b_k > G_0$ above every height. Take such a gap with $b_k \ge \max(D_1, s_1)$, and let $s_i$ be the largest element of $\operatorname{Sp}^* \cap (c, b_k]$. Then $s_{i+1} \ge b_{k+1}$, so $s_{i+1} - s_i > G_0$. Theorem 9.107.30, part 2, gives the budget jump. $\square$

This applies to $F_\pi$ in the order $(t_1, t_2)$, for every $p$ and every admissible choice, whenever $F_\pi$ is in the dense setting, since $F_\pi$ satisfies (ADD) (Proposition 9.105.18, part 1). Part E shows that $t_1$ is Krasner approximable in $F_\pi$, so for $F_\pi$ the corollary says only that infinitely many coefficients of $\Psi$ are nonzero.

**Proposition 9.107.33 (no gap theorem at deficit two).** Let $(x, t_1, t_2)$ be data of T5-R with $\delta(F) = 2$.

1. Let $N \subseteq \mathbb{M}$ be a field with $\hat F \subseteq N$, and let $y'$ be a finite family in $\hat F$ that is $p$-independent in $N$. Then $y'$ has at most $m$ elements. So if $B \subseteq \hat F$ is a subfield with $B = B^p(y')$, then $[B : B^p] \le p^m$.
2. Let $B \subseteq \hat F$ be complete with $[B : B^p] = p^{m+1}$, for example $B = L_{t_2}$, $B = L_{t_1}$ when the swapped data are data of T5-R, or an admissible field such as a level $P_i$ in the dense setting. Then conditions (G1) and (G2) of Theorem 9.105.8 never hold together for $B$ and a closed field $N \supseteq \hat F$.
3. In the Galois setting with $B = L$ and $t = t_1$, every closed field $N$ with $L \subseteq N$ and $t_1 \in N$ contains $\hat F$. So Theorem 9.105.8 never applies in either order at $\delta = 2$.

Status: a result of this project, checked line by line in a separate reading, with one wording repair, which we apply; it needs no outside input.

This statement is not in Lean.

*Proof.* (1) By Lemma 9.107.1, $\hat F = \hat F^p(x) \subseteq N^p(x)$. So $N^p(y') \subseteq N^p(x)$, and $[N^p(y') : N^p] \le p^m$. If $y'$ is $p$-independent in $N$, then $[N^p(y') : N^p] = p^{|y'|}$, so $|y'| \le m$. If $B = B^p(y')$, then $[B : B^p] \le p^{|y'|} \le p^m$.

(2) Condition (G1) asks for a finite family $y'$ in $B$ with $B = B^p(y')$, and (G2) asks that $y'$ is $p$-independent in $N$. By part 1 these give $[B : B^p] \le p^m$, against the hypothesis. For $B = L_{t_2}$ the hypothesis holds by Lemma 9.101.3, and for $B = L_{t_1}$ by Lemma 9.101.3 for the swapped data. Each admissible field $B$ has the $p$-basis $(x, t_2)$, so $[B : B^p] = p^{m+1}$. This covers each level $P_i$, by Proposition 9.107.27, part 1.

(3) $N$ is closed and contains $L(t_1)$, so it contains its closure, which is $\hat F$ by Lemma 9.107.6. $\square$

The hypothesis $N \supseteq \hat F$ in part 2 cannot be dropped. Take $B = L$, $t = a \in S_L \setminus L$ and $N = L(a)$. Then $N$ is closed, $(x, t_2)$ is a $p$-basis of $N$, and the gap theorem applies. Part 2 does not exclude bases $B$ with $[B : B^p] = p^m$. So the mechanism of deficit one, a bounded projection along a $p$-basis of size $m + 1$, is not available at $\delta = 2$, with the base $L$ or with any base $L_u$ of a change of coordinates. This makes Remark 9.105.54 precise for the gap theorem.

**Remark 9.107.34 (the inequalities alone are consistent).** The following is proved as a statement about real numbers. The relations (C1), Theorem 9.107.30 and Proposition 9.107.29, part 3, have a common solution. Take $s_i = i$, $u_i = i - \frac12$, $\chi(P_i) = i$, and $\operatorname{dist}(t_1, P(P_i)) = s_{i+1}$. Then $u_i \le s_i < s_{i+1}$, $u_i \to \infty$ and $\chi(P_i) \to \infty$. For $j = i + 1$, Theorem 9.107.28 asks $u_i \ge \min(s_{i+1}, u_{i+1}) - p$, that is, $i - \frac12 \ge i + \frac12 - p$, which holds since $p \ge 2$. For $j \ge i + 2$ it asks $i - \frac12 \ge (i + 1) - p(j - i)$, which holds since $p(j - i) \ge 4$. So no argument that uses only these inequalities can exclude an order of kind WD at $\delta = 2$. With $w_n = n$, Theorem 9.105.33, part 6, would give these numbers $u_N$ for a design of uniform depth $\frac32$. Corollary 9.107.39 below shows that no design has uniform depth, so the numbers do not come from such a design.

**Corollary 9.107.35 (the dense types).** The following are equivalent.

1. No field of R_bi is of type DD or DP.
2. (WD-2) No field of (O) with $\delta = 2$ that is Krasner in neither order has an order of kind WD.

Equivalently: for every $F \in$ (O) with $\delta(F) = 2$, if $S_{L_{t_2}}$ is dense in $\hat F$ and $t_1$ is weak over $L_{t_2}$, then $t_2$ is Krasner approximable over $L_{t_1}$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [EP], through Corollary 9.105.53.

This statement is not in Lean.

*Proof.* By Theorem 9.107.4, R_bi is the class of the fields of (O) with $\delta = 2$ that are Krasner in neither order. By Proposition 9.107.9, part 3, a field of R_bi is of type DD or DP if and only if it has an order of kind WD. This gives the equivalence of parts 1 and 2. For the last form, let $F \in$ (O) with $\delta(F) = 2$, and let the order $(t_1, t_2)$ be of kind WD. The swapped data are data of T5-R by Lemma 9.107.3, so $F$ is Krasner in neither order exactly when $t_2$ is weak over $L_{t_1}$. Apply this to both labellings. $\square$

The stronger statement (WD-2'), that at $\delta = 2$ a dense order is never weak, is open. Here is what density gives at $\delta = 2$, in the dense setting.

1. The closures of $S_L$ and of $A(U)$ are both $\hat F$ (Proposition 9.107.8, part 1), and $\hat F \subseteq C_L$.
2. $S_L = \bigcup_iP_i$ with admissible levels $P_i$. Each $P_i$ has the $p$-basis $(x, t_2)$ of size $m + 1$, while $\hat F$ has the $p$-basis $x$ of size $m$ (Lemma 9.107.1). So $t_2$ becomes $p$-dependent on $x$ only in the limit. The budget measures this: $\chi(P_i) < \infty$ for each $i$, and $\chi(P_i) \to \infty$ (Proposition 9.107.29).
3. The spectrum is infinite (Proposition 9.107.27, part 2). Weakness means $u_i \le s_i$ at large levels, while the perfect hull reaches $s_{i+1}$ (Proposition 9.107.27, parts 4 and 5).
4. At $\delta = 2$, bi-closed data, $\tau = 1$, and the discontinuity of $\partial_1$ and $\partial_2$ come free (Proposition 9.107.2). So the bi-closed condition adds nothing to density and $\delta = 2$.

Two further points are not theorems. As a heuristic, the method of Section 9.105 seems to give nothing beyond the budget growth of Theorem 9.107.30 at $\delta = 2$: Proposition 9.107.33 removes the gap theorem, and Remark 9.107.34 shows that the inequalities are consistent. It is open how the two towers interact. In type DD there are two towers: the levels $P_i$ for $t_1$ over $L_{t_2}$, with the budget of $t_2^{1/p}$, and levels for $t_2$ over $L_{t_1}$, with the budget of $t_1^{1/p}$. Both budgets tend to $\infty$. We know no relation between the two towers that gives a contradiction or a Krasner pair for Question 9.101.26. In type DP the second order gives $\hat F \subseteq P(L'_1)$ and the tower of Theorem 9.103.19 over $L'_1$, and we know no interaction of this tower with the levels $P_i$.

### Part D. Artin-Schreier designs at deficit two

In this part we use the designs of Definition 9.105.30, with the notation of that definition and of Lemma 9.105.31. A weak design would give an order of kind WD at $\delta = 2$ (Proposition 9.107.43). We prove a lower bound on the depth gain of a root when the base grows. It is the opposite of the accumulation lemma, Theorem 9.105.41, and it excludes the designs of uniform depth that Section 9.105 left open.

**Lemma 9.107.36 (the distance to $B^\sharp$).** Let $B$ be admissible, and let $z \in \mathbb{M} \setminus B$ with $B(z)/B$ immediate. Then $\operatorname{dist}(z, B^\sharp) = \operatorname{dist}(z, B) < \infty$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* This is Step 1 of the proof of Theorem 9.105.41, which uses only these hypotheses. The field $B$ is complete and $z \notin B$, so $e = \operatorname{dist}(z, B) < \infty$. Clearly $\operatorname{dist}(z, B^\sharp) \ge e$. Suppose that $b = \sum_\mu c_\mu x^{\mu/p} \in B^\sharp$, with $c_\mu \in B$, has $\nu(z - b) > e$. Then $\nu(z - c_0) \le e < \nu(z - b)$. So $\sum_{\mu \ne 0}c_\mu x^{\mu/p} = (z - c_0) - (z - b)$ has the finite value $\nu(z - c_0)$. By Lemma 9.105.38, part 1, this value is not in $\Gamma$. But $z - c_0 \in B(z)$, and the value group of $B(z)$ is $\Gamma$. This is false. $\square$

**Theorem 9.107.37 (the depth dichotomy).** Let $B \subseteq B'$ be admissible fields, with any $p$. Let $a \in B$, and let $\theta \in \mathbb{M} \setminus B'$ be a root of $Y^p - Y - a$ with $B'(\theta)/B'$ immediate. Put $d = \operatorname{dist}(\theta, B)$ and $d' = \operatorname{dist}(\theta, B')$, and assume $d' < 0$. Then
$$d' - d \ge \min\big((p - 1)|d'|,\ \chi(B') - \chi(B)\big).$$
More precisely: if $d \le pd'$, then $d' - d \ge (p - 1)|d'|$. If $d > pd'$, then there is $f \in B^\sharp[X]$ with $1 \le \deg f < p$ such that $d = \phi_f(\chi(B))$ and $d' = \phi_f(\chi(B'))$, with $\phi_f$ as in Lemma 9.105.40, part 2, and $d' - d \ge \chi(B') - \chi(B)$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [EP], through Lemmas 9.105.36 and 9.105.40.

This statement is not in Lean.

*Proof.* Since $B \subseteq B'$, $d \le d' < 0$. Also $B(\theta) \subseteq B'(\theta)$, so $B(\theta)$ has the value group $\Gamma$ and the residue field $k$, and $B(\theta)/B$ is immediate. And $\theta \notin B$.

Case $d \le pd'$. Then $d' - d \ge d' - pd' = (p - 1)|d'|$.

Case $d > pd'$. Choose $b_0 \in B$ with $\nu(\theta - b_0) > pd'$. Since $pd' \ge pd$, also $\nu(\theta - b_0) > pd$. Put $\theta' = \theta - b_0$, $a' = \theta'^p - \theta' = a - b_0^p + b_0 \in B$ and $z = a'^{1/p}$. Lemma 9.105.36 with $E = B'$ gives $\operatorname{dist}(z, B') = d'$, and $B'(z)/B'$ is immediate. Lemma 9.105.36 with $E = B$ and the same shift gives $\operatorname{dist}(z, B) = d$, and $B(z)/B$ is immediate. By Lemma 9.107.36 for $B$ and for $B'$, $\operatorname{dist}(z, B^\sharp) = d$ and $\operatorname{dist}(z, B'^\sharp) = d'$. Now $z \in B^{1/p} = \bigoplus_{j < p}B^\sharp\varpi^j$ (Lemma 9.105.38, part 2), so $z = f(\varpi)$ with $f \in B^\sharp[X]$ and $\deg f < p$. The field $B^\sharp$ is complete and $\operatorname{dist}(z, B^\sharp) < \infty$, so $z \notin B^\sharp$ and $\deg f \ge 1$. Lemma 9.105.40, part 2, for $B$ gives $d = \phi_f(\chi(B))$. The same $f$ lies in $B'^\sharp[X]$, the numbers $\beta_i = \nu(f^{[i]}(\varpi))$ depend only on $f$ and $\varpi$, and $B'$ is admissible. So Lemma 9.105.40, part 2, for $B'$ gives $d' = \phi_f(\chi(B'))$. Finally $\phi_f(\gamma) = \min_{1 \le i \le r}(\beta_i + i\gamma)$, and all slopes $i$ are at least $1$. If $\gamma' \ge \gamma$ and the minimum at $\gamma'$ is attained at $i$, then $\phi_f(\gamma') = \beta_i + i\gamma' \ge \beta_i + i\gamma + (\gamma' - \gamma) \ge \phi_f(\gamma) + (\gamma' - \gamma)$. Since $\chi(B') \ge \chi(B)$ (Lemma 9.105.38, part 4), $d' - d \ge \chi(B') - \chi(B)$. $\square$

In words: when the base grows, a dependent root either gains a fixed part of its depth, or it behaves like the purely inseparable element $z$, and then it gains at least the increase of the budget.

**Corollary 9.107.38 (the dichotomy in a design).** Take an Artin-Schreier design over $L$, and let $n > N > N' \ge 0$.

1. $d_{n,N} - d_{n,N'} \ge \min\big((p - 1)|d_{n,N}|,\ \chi(B_N) - \chi(B_{N'})\big)$, and $\chi(B_N) - \chi(B_{N'}) \ge \max_{N' < n' \le N}|d_{n',N'}|/p$.
2. $|d_{n,N'}| \ge |d_{n,N}| + \sum_{j = N'+1}^N\min\big((p - 1)|d_{n,N}|,\ \chi(B_j) - \chi(B_{j-1})\big)$.
3. If $\varepsilon_n > p\,d_{n,N}$, then $(p - 1)|d_{n,N}| > \chi(B_N) - \chi(L)$.

Status: a result of this project, checked line by line in a separate reading, with one wording repair in the comment after it, which we apply; it needs no outside input beyond [EP], through Lemmas 9.105.36 and 9.105.40.

This statement is not in Lean.

*Proof.* (1) If $d_{n,N} = 0$, the right side of the first claim is $0$, and the left side is at least $0$. Otherwise apply Theorem 9.107.37 with $B = B_{N'}$, $B' = B_N$, $\theta = \theta_n$ and $a = a_n \in L \subseteq B_{N'}$. Here $\theta_n \notin B_N$ by (AS1), $B_N$ and $B_{N'}$ are admissible by the paragraph after Definition 9.105.37, and $B_N(\theta_n) \subseteq B_n$ is immediate over $B_N$ by (AS2). The second claim is Theorem 9.105.42, part 1.

(2) Apply part 1 to each pair $(j - 1, j)$ with $N' < j \le N$. Use $|d_{n,j}| \ge |d_{n,N}|$ for $j \le N$, since a smaller base gives a smaller distance. Add.

(3) Since $\varepsilon_n \le d_{n,N}$ and $\varepsilon_n > pd_{n,N}$, $d_{n,N} < 0$. Theorem 9.107.37 with $B = L$ and $B' = B_N$ is in its second case. So $\chi(B_N) - \chi(L) \le d_{n,N} - \varepsilon_n < d_{n,N} - pd_{n,N} = (p - 1)|d_{n,N}|$. $\square$

Part 3 says this. If $(p - 1)|d_{n,N}| \le \chi(B_N) - \chi(L)$, then $\varepsilon_n \le p\,d_{n,N}$. At $\delta = 2$, $\chi(B_N) \to \infty$ (Proposition 9.105.39 with Lemma 9.105.38, part 4). So for large $N$ this applies to every later root whose depth over $B_N$ is below $(\chi(B_N) - \chi(L))/(p - 1)$ in absolute value.

**Corollary 9.107.39 (no design of uniform depth).** There is no Artin-Schreier design over any $L$, with any $p$ and any deficit, with a real $\Delta > 0$ and an $N_0$ such that $d_{n,N} = -\Delta$ for all $n > N \ge N_0$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [EP], through Lemmas 9.105.36 and 9.105.40.

This statement is not in Lean.

*Proof.* Suppose that there is one. Take $N' = N_0$, $N = N_0 + 1$ and $n = N_0 + 2$. Then $d_{n,N} - d_{n,N'} = 0$ and $d_{n,N} = -\Delta \ne 0$. Corollary 9.107.38, part 1, with $n' = N_0 + 1$ in the second claim, gives $d_{n,N} - d_{n,N'} \ge \min((p - 1)\Delta, \Delta/p) > 0$. This is false. $\square$

This answers in the negative the question after Theorem 9.105.33, the question after Theorem 9.105.42, and item 3 of "What stays open" in Section 9.105.

**Theorem 9.107.40 ((W2) gives Krasner approximability).** Take an Artin-Schreier design over $L$, with any $p$ and any $\delta(F)$. Assume that $d_{N+2,N} \ge d_{N+1,N}$ for all $N \ge N_0$. This is (W2) of Theorem 9.105.33, part 6, for $n = N + 2$ only. Put $D_N = |d_{N+1,N}|$. Then $D_{N+1} \le (1 - \frac1p)D_N$ for $N \ge N_0$, so $\sum_ND_N < \infty$. If (W2) holds in full, then $t_1$ is Krasner approximable over $L$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [EP], through Lemmas 9.105.36 and 9.105.40.

This statement is not in Lean.

*Proof.* Fix $N \ge N_0$. If $D_{N+1} = 0$ there is nothing to prove. Otherwise Corollary 9.107.38, part 1, with $n = N + 2$, with $N + 1$ in the role of $N$ and $N$ in the role of $N'$, gives
$$d_{N+2,N} \le d_{N+2,N+1} - \min\big((p - 1)D_{N+1},\ D_N/p\big) = -D_{N+1} - \min\big((p - 1)D_{N+1},\ D_N/p\big).$$
With $d_{N+2,N} \ge d_{N+1,N} = -D_N$ this gives $D_N \ge D_{N+1} + \min((p - 1)D_{N+1}, D_N/p)$. If the minimum is $(p - 1)D_{N+1}$, then $D_{N+1} \le D_N/p$. Otherwise $D_{N+1} \le (1 - \frac1p)D_N$. Since $\frac1p \le 1 - \frac1p$, in both cases $D_{N+1} \le (1 - \frac1p)D_N$. So $\sum_ND_N < \infty$. Now let (W2) hold in full, and suppose that $t_1$ is weak. Theorem 9.105.33, part 6, gives $w_{N+1} - w_N \le D_N$ for all large $N$. So $\sum_N(w_{N+1} - w_N) < \infty$, and $(w_N)$ is bounded. This contradicts (AS3). $\square$

At $\delta = 1$ this was known, by Theorem 9.105.43. At $\delta = 2$ it is new. So at every deficit a weak design violates (W2) for infinitely many $N$: for these $N$ some later root $\theta_n$, with $n \ge N + 2$, is deeper over $B_N$ than $\theta_{N+1}$.

**Lemma 9.107.41 (the distance to a level).** Take an Artin-Schreier design over $L$. If $\inf_{n \ge N+2}(w_n + d_{n,N}) > w_{N+1} + d_{N+1,N}$, then $\operatorname{dist}(t_1, B_N) = w_{N+1} + d_{N+1,N}$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* The proof of Theorem 9.105.33, part 6, uses (W2) only to get $\operatorname{dist}(T, B_N) > w_{N+1} + d_{N+1,N}$ for $T = \sum_{n \ge N+2}c_n\theta_n$. It gets this from $\operatorname{dist}(T, B_N) \ge \inf_{n \ge N+2}(w_n + d_{n,N})$, the lower bound of Theorem 9.105.33, part 1, applied to $T$. The hypothesis here gives the same strict inequality. Lemma 9.105.32, parts 1 and 2, give the claim. $\square$

**Remark 9.107.42 (designs of growing depth).** By Corollary 9.107.39 and Theorem 9.107.40, a weak design must have depths that are not uniform, and for infinitely many $N$ some root $\theta_n$ with $n \ge N + 2$ must be deeper over $B_N$ than $\theta_{N+1}$. So the depth of $\theta_n$ over $B_N$ must grow with $n - N$ at many levels. We call such a design a design of growing depth. It is open whether a weak design of growing depth exists over some $L$. Any such design must satisfy the budget laws of Part F. At $p = 2$ these laws are exact, and a design whose budget and depths grow linearly must have its rate of growth equal to half its first depth (Proposition 9.107.64). Proposition 9.107.65 gives real numbers that satisfy all the known laws on the chain $(B_N)$ and make $t_1$ weak.

Status: a remark of this project, checked line by line in a separate reading. The cited facts need no outside input beyond [EP]. The existence question is open.

**Proposition 9.107.43 (a weak design).** Let $F$ come from an Artin-Schreier design over $L$, and let $t_1$ be weak over $L$. Then $S_L$ is dense in $\hat F$, and $\delta(F) = 2$. If $\lambda_2 = \sup\nu(t_2 - K_0(t_1)) < \infty$, then $(x, t_1, t_2)$ are data of T5-R, $\partial_1$ is not continuous, and the order $(t_1, t_2)$ is of kind WD. Proposition 9.107.66 shows that $\lambda_2 < \infty$ holds for every design with $\delta = 2$, so it holds for every weak design. If also $F$ lies in (O) and $t_2$ is weak over $L'$, then $F$ lies in R_bi, and it is of type DD or DP.

Status: a result of this project, checked line by line in a separate reading, with one repair, which we apply; it needs no outside input beyond [EP], through Theorem 9.105.43.

This statement is not in Lean.

*Proof.* In the proof of Lemma 9.105.31, part 4, $B_N \subseteq \hat F$ for each $N$, and $\hat F$ is the closure of $B_\infty$. Each $B_N$ is separable algebraic over $L$, so $B_\infty \subseteq S_L$, and $S_L$ is dense in $\hat F$. By Theorem 9.105.43, $\delta(F) = 1$ would make $t_1$ Krasner approximable. So $\delta(F) = 2$ by Lemma 9.105.31, part 5. If $\lambda_2 < \infty$, then Lemma 9.105.31, part 6, gives data of T5-R with $\partial_1$ not continuous, and the order is of kind WD by Definition 9.107.7. If $F$ lies in (O) and $t_2$ is weak over $L'$, then Theorem 9.107.4 puts $F$ in R_bi, and Proposition 9.107.9, part 3, gives type DD or DP, since the order $(t_1, t_2)$ is of kind WD. $\square$

Such a field refutes CP3' only if, in addition, M fails on it.

**Proposition 9.107.44 (no dependent defect over $\hat F$).** Let $(x, t_1, t_2)$ be data of T5-R with $\delta(F) = 2$. Let $a \in \hat F$, and let $\theta \notin \hat F$ be a root of $Y^p - Y - a$ with $\hat F(\theta)/\hat F$ immediate. Then $\operatorname{dist}(\theta, \hat F) = 0$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [EP], through Lemma 9.105.36.

This statement is not in Lean.

*Proof.* The field $\hat F$ is complete and henselian, so Lemma 9.105.32, part 3, gives $e = \operatorname{dist}(\theta, \hat F) \le 0$. Suppose $e < 0$. Lemma 9.105.36 with $E = \hat F$ gives $a' \in \hat F$ with $a'^{1/p} \notin \hat F$ and $\hat F(a'^{1/p})/\hat F$ immediate. By Lemma 9.107.1, $\hat F = \hat F^p(x)$, so $\hat F^{1/p} = \hat F(x^{1/p})$, and $a'^{1/p} = \sum_\mu c_\mu x^{\mu/p}$ with $c_\mu \in \hat F$. The field $\hat F$ has the value group $\Gamma$, so the $x^{\mu/p}$ form a valuation basis over $\hat F$ with values in distinct cosets of $\Gamma$ (proof of Theorem 9.107.28). Since $a'^{1/p} \notin \hat F$, some $c_\mu$ with $\mu \ne 0$ is nonzero, and $a'^{1/p} - c_0 \in \hat F(a'^{1/p})$ has a value outside $\Gamma$. This contradicts immediacy. $\square$

So at $\delta = 2$ the dependent defect of a tower does not survive in the limit field. As a heuristic remark, this is the limit form of Corollary 9.107.38, part 3.

**Lemma 9.107.45 (a converse of Lemma 9.105.36).** Let $E \subseteq \mathbb{M}$ be complete, and let $z \notin E$ with $z^p \in E$, $E(z)/E$ immediate and $d = \operatorname{dist}(z, E) < 0$. Then there is a root $\theta'$ of a polynomial $Y^p - Y - a''$ with $a'' \in E$, such that $\operatorname{dist}(\theta', E) = d$ and $E(\theta')/E$ is immediate of degree $p$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond the fundamental equality for henselian fields [EP].

This statement is not in Lean.

*Proof.* Since $d > pd$, we can choose $b_0 \in E$ with $\nu(z - b_0) > pd$. Put $z' = z - b_0$, so $z'^p \in E$. Let $\varepsilon$ be a root of $Y^p - Y - z'$. If $\nu(z') < 0$, then $\nu(\varepsilon) = \nu(z')/p > d$. If $\nu(z') \ge 0$, then $\nu(\varepsilon) \ge 0 > d$. Put $\theta' = z' + \varepsilon$. Then $\theta'^p - \theta' = z'^p + (\varepsilon^p - \varepsilon) - z' = z'^p$. Put $a'' = z'^p \in E$. For $b \in E$, $\nu(z' - b) \le d < \nu(\varepsilon)$, so $\nu(\theta' - b) = \nu(z' - b)$. So $\operatorname{dist}(\theta', E) = d < \infty$, $\theta' \notin E$, and $Y^p - Y - a''$ is irreducible over $E$. As in the proof of Lemma 9.105.36, $z$ has no best approximation in $E$. So neither has $z'$, and neither has $\theta'$, since the values agree. If $E(\theta')/E$ were not immediate, the fundamental equality over the henselian field $E$ would give a defectless extension. It would have a valuation basis that contains $1$, and the coefficient of $1$ in $\theta'$ would be a best approximation. This is false. $\square$

So over a complete field, immediate Artin-Schreier steps of negative depth and immediate purely inseparable steps of the same depth come in pairs.


### Part E. The field $F_\pi$ at $p = 2$

Theorem 9.105.26 proves that $t_1$ is Krasner approximable over $L$ for $p = 2$ and $q_n = 2$, under (H$_\theta$) and $V_n \ne R_{n-1}$ for large $n$. In this part we remove these hypotheses, and we allow any $q_n$. The method is the one of Part D of Section 9.105: a pair of close roots of $g_n$, a symmetric function of the pair, and the approximant of Theorem 9.105.25. The new part is a recursion for the normalized chord values. It shows that, when the test of Proposition 9.80.15, part 1, fails at all late levels, three regular steps in a row occur infinitely often, and each such run gives an approximant.

In this part we keep Setting 9.80.11 with $p = 2$ and any admissible choices. So each $q_n$ is a power of $2$ with $q_n \ge 2$, in any mixture, and we do not assume (Q). The letters $\theta_n$, $w_n$, $c_n$, $d_j$ and $u_n$ have their meanings from Setting 9.80.11 and from this part, not their meanings in Parts C and D. We put

$$V_n = Q_n\Big(\theta_n + \frac{\beta_{n+2}}{Q_{n+1}}\Big), \qquad W_n = \nu(w_n) = V_n + Q_n\mu_{n-1}.$$

Here Proposition 9.80.12, part 2, gives $\nu(w_n) = Q_n\rho_{n+1}$, and $Q_n\rho_{n+1} = Q_n\mu_n + Q_n\beta_{n+2}/Q_{n+1}$. For $1 \le j < n$ and $k \ge 1$ we put

$$c_{j,n} = \frac{Q_n(\mu_{n-1} - \mu_{j-1})}{Q_n/Q_j - 1}, \qquad R_k = c_{k,k+1} = \frac{Q_{k+1}\theta_k}{q_{k+1} - 1}.$$

So $\omega_n = \max_{j < n}c_{j,n}$ for $n \ge 2$, as in Setting 9.80.11, and $\omega_1 = -\infty$. If $q_{k+1} = 2$, then $R_k = Q_{k+1}\theta_k$. For $n \ge 2$ we put $\bar\omega_n = \omega_n/Q_n$ and $v_n = (V_n + R_{n-1})/2$. As in Part D of Section 9.105, $\Lambda_n(T) = \sum_{j=1}^nm_{j-1}^{Q_n}T^{Q_n/Q_j}$ and $g_n(T) = r_n(T) - t_2^{Q_n} \in U[T]$. As in the proof of Proposition 9.80.15, part 1, $\xi$ is a root of $g_n$ if and only if $\Lambda_n(\xi - t_1) = w_n$, and $g_n' = \Lambda_n' = m_{n-1}^{Q_n}$ is a nonzero constant. We use the Newton polygon rule over $\mathbb{M}$, as in Section 9.14.

The elements $t_1$ and $t_2$ lie in $H$ (Setting 9.80.11). The field $H$ is complete, so $L \subseteq H$. By Proposition 9.104.1, part 4, $(x, t_1, t_2)$ are data of T5-R, and $(x, t_2)$ is a $p$-basis of $L$. By Proposition 9.80.12, part 3, $F_\pi \subseteq \operatorname{cl}(t_2)$, so Proposition 9.105.6, part 1, gives $t_1 \in \operatorname{cl}(t_2) = C_L$. So the Galois setting applies with $B = L$ and $t = t_1$, and $d(\sigma) = \nu(\hat\sigma t_1 - t_1)$. None of this uses (Q) or the transcendence of $t_1$ over $L$.

We use these conditions.

- (A$_n$): $R_{n-1} > \omega_{n-1}$. So (A$_2$) always holds.
- (S$'_n$): $\omega_{n-1} < v_n \le R_{n-1}$.
- (K$'_N$): $V_{N-1} + R_{N-1} > 2\omega_{N-1}$.
- (NR$_n$): $V_n \le \omega_n$. This says that the test of Proposition 9.80.15, part 1, fails at $n$.

A *window* at $N \ge 3$ means that (A$_{N-1}$), (A$_N$), (S$'_{N-1}$), (S$'_N$) and (K$'_N$) hold. A window at $N$ is *good* if also $q_{N-1} = q_N = 2$. A step $k \ge 2$ is *regular* if $\theta_k \ge \frac34\bar\omega_k$. It is *slow* if it is regular and $q_{k+1} = 2$.

**Lemma 9.107.46 (the chord recursion).** Let $k \ge 1$ and $q = q_{k+1}$. For $j < k$ put $r = Q_k/Q_j$, so $r \ge 2$.

1. $c_{j,k+1} = \dfrac{(q - 1)R_k + q(r - 1)c_{j,k}}{qr - 1}$. This is an average of $R_k$ and $c_{j,k}$ with positive weights.
2. $\omega_{k+1} \ge R_k$. For $k \ge 2$, $\omega_{k+1} \le \max(R_k, \omega_k)$.
3. If $k \ge 2$ and $R_k > \omega_k$, then $c_{j,k+1} < R_k$ for all $j < k$, and $\omega_{k+1} = R_k$.
4. For $n \ge 2$, $\omega_n \ge c_{1,n} \ge Q_1\mu_{n-1}$, and the second inequality is strict if $\mu_{n-1} > 0$. So $\omega_n \to \infty$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* (1) We have $Q_{k+1}/Q_j = qr$. Put $S = \mu_{k-1} - \mu_{j-1}$, so $Q_kS = (r - 1)c_{j,k}$. Then $Q_{k+1}(\mu_k - \mu_{j-1}) = qQ_kS + Q_{k+1}\theta_k = q(r - 1)c_{j,k} + (q - 1)R_k$. Divide by $qr - 1 = (q - 1) + q(r - 1)$.

(2) The first claim holds because $c_{k,k+1} = R_k$. The second follows from part 1, since $c_{j,k} \le \omega_k$.

(3) Each average in part 1 has a positive weight on $c_{j,k} \le \omega_k < R_k$.

(4) $c_{1,n} = Q_n\mu_{n-1}/(Q_n/Q_1 - 1)$, and $Q_n/(Q_n/Q_1 - 1) > Q_1$. Also $\mu_n \to \infty$ by Setting 9.80.11, (f). $\square$

**Lemma 9.107.47 (normalized steps).** Let $k \ge 2$, $\Theta = \theta_k$ and $q = q_{k+1}$.

1. $\bar\omega_{k+1} \ge \Theta/(q - 1)$. For $j < k$ and $r = Q_k/Q_j$, $c_{j,k+1}/Q_{k+1} = \big(\Theta + (r - 1)c_{j,k}/Q_k\big)/(qr - 1)$.
2. If $q = 2$, then $\Theta \le \bar\omega_{k+1} \le \max(\Theta, \bar\omega_k/2)$. If also $\Theta > \bar\omega_k/2$, then $\bar\omega_{k+1} = \Theta$.
3. If $q \ge 4$, then $\bar\omega_{k+1} \le \max(\Theta/3, \bar\omega_k/4)$.
4. (NR$_k$) implies $\Theta < \bar\omega_k$.
5. Assume (NR$_k$) and $\bar\omega_k > 0$. If the step $k$ is not slow, then $\bar\omega_{k+1} < \frac34\bar\omega_k$. In all cases $\bar\omega_{k+1} < \bar\omega_k$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* (1) Divide Lemma 9.107.46, part 1, by $Q_{k+1} = qQ_k$, and use $R_k/Q_{k+1} = \Theta/(q - 1)$. The bound follows from Lemma 9.107.46, part 2.

(2) The lower bound is part 1. Put $M = \max(\Theta, \bar\omega_k/2)$. For $j < k$, $c_{j,k}/Q_k \le \bar\omega_k \le 2M$, so the numerator in part 1 is at most $M + 2(r - 1)M = (2r - 1)M$, and the denominator is $2r - 1$. Also $c_{k,k+1}/Q_{k+1} = \Theta \le M$. So $\bar\omega_{k+1} \le M$. If $\Theta > \bar\omega_k/2$, then $R_k = 2Q_k\Theta > \omega_k$, and Lemma 9.107.46, part 3, gives $\omega_{k+1} = R_k$, so $\bar\omega_{k+1} = \Theta$.

(3) Put $M = \max(\Theta/3, \bar\omega_k/4)$. Then $c_{k,k+1}/Q_{k+1} = \Theta/(q - 1) \le \Theta/3 \le M$. For $j < k$ the numerator in part 1 is at most $3M + 4(r - 1)M = (4r - 1)M \le (qr - 1)M$.

(4) $Q_k\Theta < V_k \le \omega_k$, since $\beta_{k+2} > 0$.

(5) If $q \ge 4$, parts 3 and 4 give $\bar\omega_{k+1} \le \max(\Theta/3, \bar\omega_k/4) < \bar\omega_k/3$. If $q = 2$ and the step is not regular, then $\Theta < \frac34\bar\omega_k$, and part 2 gives $\bar\omega_{k+1} \le \max(\Theta, \bar\omega_k/2) < \frac34\bar\omega_k$. If the step is slow, then $\Theta \ge \frac34\bar\omega_k > \bar\omega_k/2$, and parts 2 and 4 give $\bar\omega_{k+1} = \Theta < \bar\omega_k$. $\square$

**Lemma 9.107.48 (the kernel of $\Lambda_n$).** Let $n \ge 2$ with $q_n = 2$, and assume (A$_n$). Then $\Lambda_n$ has exactly one nonzero root $e_n$ of value $R_{n-1}$, and $R_{n-1} = \omega_n$. Every other nonzero root has value at most $\omega_{n-1}$. Also $e_n \in L$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* The roots of $\Lambda_n$ are simple, since $\Lambda_n'$ is a nonzero constant. For $n = 2$, $\Lambda_2 = T^2 + m_1^{Q_2}T$, since $m_0 = 1$ and $Q_2/Q_1 = 2$. Its only nonzero root is $e_2 = m_1^{Q_2}$, of value $Q_2\theta_1 = R_1 = c_{1,2} = \omega_2$.

Let $n \ge 3$. The Newton polygon of $\Lambda_n(T)/T$ has the points $P_j = (Q_n/Q_j - 1, Q_n\mu_{j-1})$ for $1 \le j \le n$. The chord from $P_n = (0, Q_n\mu_{n-1})$ to $P_j$ has the root value $c_{j,n}$. So the largest root value is $\omega_n$. By Lemma 9.107.46, part 3, with $k = n - 1$, (A$_n$) gives $\omega_n = R_{n-1} = c_{n-1,n}$, attained only at $j = n - 1$. Since $q_n = 2$, $P_{n-1}$ has the abscissa $1$. So exactly one root has the value $R_{n-1}$. The other roots have values at most the largest chord value from $P_{n-1}$. Since $Q_n = 2Q_{n-1}$, this is

$$\max_{j \le n-2}\frac{Q_n(\mu_{n-2} - \mu_{j-1})}{Q_n/Q_j - 2} = \max_{j \le n-2}\frac{Q_{n-1}(\mu_{n-2} - \mu_{j-1})}{Q_{n-1}/Q_j - 1} = \omega_{n-1}.$$

Finally $\Lambda_n \in K_0[T]$ is separable. Each $\sigma \in G_L$ maps $e_n$ to a nonzero root of $\Lambda_n$ of the same value, so $\sigma e_n = e_n$. Since $e_n$ is separable over $L$, $e_n \in L$. $\square$

**Lemma 9.107.49 (the closest pair).** Let $n \ge 2$ with $q_n = 2$, and assume (A$_n$) and (S$'_n$). Then exactly two roots $\xi$ of $g_n$ have $\nu(\xi - t_1) = v_n$. They have the form $\xi_n$ and $\xi_n + e_n$. Every other root $\xi$ has $\xi - \xi_n \in \ker\Lambda_n \setminus \{0, e_n\}$, $\nu(\xi - \xi_n) \le \omega_{n-1}$ and $\nu(\xi - t_1) \le \omega_{n-1}$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* The roots of $P(\eta) = \Lambda_n(\eta) - w_n$ are the elements $\xi - t_1$ for the roots $\xi$ of $g_n$. They are simple, since $P'$ is a nonzero constant. The Newton polygon of $P$ has the points $(0, W_n)$ and $(Q_n/Q_j, Q_n\mu_{j-1})$ for $1 \le j \le n$. The abscissa $1$ belongs to $j = n$, and the abscissa $2$ belongs to $j = n - 1$, since $q_n = 2$. The chord from $(0, W_n)$ to the point of abscissa $1$ has the value $W_n - Q_n\mu_{n-1} = V_n$. The chord to the point of abscissa $2$ has the value $(W_n - Q_n\mu_{n-2})/2 = (V_n + Q_n\theta_{n-1})/2 = v_n$. As in the proof of Lemma 9.107.48, the chord from the point of abscissa $2$ to the point of abscissa $Q_n/Q_j$, $j \le n - 2$, has the value $c_{j,n-1} \le \omega_{n-1}$. So the chord from $(0, W_n)$ to this point has a value that is an average of $v_n$ and $c_{j,n-1}$ with positive weights, and this is less than $v_n$ by (S$'_n$). Also $V_n \le v_n$, because $v_n \le R_{n-1}$ means $V_n \le R_{n-1}$. So the largest root value of $P$ is $v_n$, the largest abscissa that attains it is $2$, and the next edge starts at the point of abscissa $2$ with a value at most $\omega_{n-1} < v_n$. So exactly two roots of $P$ have the value $v_n$, and the others have values at most $\omega_{n-1}$.

The roots of $P$ form one coset $\eta_n + \ker\Lambda_n$, with $\nu(\eta_n) = v_n$. By Lemma 9.107.48, $\nu(e_n) = R_{n-1} \ge v_n$, so $\nu(\eta_n + e_n) \ge v_n$. It is a root of $P$, so its value is exactly $v_n$. For $z \in \ker\Lambda_n \setminus \{0, e_n\}$, $\nu(z) \le \omega_{n-1} < v_n$, so $\nu(\eta_n + z) = \nu(z) \le \omega_{n-1}$. Put $\xi_n = t_1 + \eta_n$. $\square$

**Lemma 9.107.50 (the symmetric function).** Let $n \ge 2$ with $q_n = 2$, and assume (A$_n$) and (S$'_n$). Put $u_n = \xi_n(\xi_n + e_n)$ and $y_n = t_1^2 + e_nt_1$.

1. Let $\sigma \in G_L$ and $z = \sigma\xi_n - \xi_n$. If $z \in \{0, e_n\}$, then $d(\sigma) \ge v_n$. Otherwise $d(\sigma) = \nu(z) \le \omega_{n-1}$. So $\sigma u_n = u_n$ if and only if $d(\sigma) > \omega_{n-1}$.
2. $u_n \in H$, and $\nu(u_n - y_n) \ge 2v_n$.
3. Let $N \ge 3$ with $q_{N-1} = q_N = 2$, and assume (A$_{N-1}$), (A$_N$), (S$'_{N-1}$) and (S$'_N$). Then $u_{N-1} \in L(u_N)$, $\omega_{N-1} = R_{N-2}$, and $\nu(e_{N-1} - e_N) = R_{N-2}$.
4. Let $E$ be a finite separable extension of $L$ in $\mathbb{M}$. Then $(x, t_2)$ is a $p$-basis of $E$. There is a unique derivation $D$ of $E$ with $Dx_i = 0$ and $Dt_2 = 1$, and $\ker D = E^2(x)$. If $\xi_n, e_n, u_n \in E$, then $D\xi_n = De_n = Du_n = 0$.

Status: a result of this project, checked line by line in a separate reading, with one repair, the case $N = 3$ of part 3, which we apply; it needs no outside input.

This statement is not in Lean.

*Proof.* (1) Since $g_n \in L[T]$, $\sigma\xi_n$ is a root of $g_n$, so $z \in \ker\Lambda_n$. Put $\eta_n = \xi_n - t_1$. Then $\hat\sigma t_1 - t_1 = z - (\hat\sigma\eta_n - \eta_n)$, and $\nu(\hat\sigma\eta_n - \eta_n) \ge v_n$, since $\hat\sigma$ is an isometry. If $z \in \{0, e_n\}$, then $\nu(z) \ge R_{n-1} \ge v_n$, so $d(\sigma) \ge v_n > \omega_{n-1}$. Otherwise $\nu(z) \le \omega_{n-1} < v_n$ by Lemma 9.107.49, so $d(\sigma) = \nu(z)$. Since $e_n \in L$ and the characteristic is $2$, $\sigma u_n - u_n = z(z + e_n)$. This is $0$ if and only if $z \in \{0, e_n\}$.

(2) $H$ is complete, so henselian, and it contains $L$ and $t_1$. Let $\sigma$ be an automorphism of $H^{sep}$ over $H$, extended isometrically to the closure. Then $\sigma\xi_n - \xi_n = \sigma\eta_n - \eta_n$ has a value at least $v_n > \omega_{n-1}$, and it lies in $\ker\Lambda_n$. By Lemma 9.107.48 it is $0$ or $e_n$, so $\sigma u_n = u_n$ as in part 1. The element $u_n$ is separable over $H$, so $u_n \in H$. Also $u_n - y_n = \eta_n(\eta_n + e_n)$, and both factors have the value $v_n$ by Lemma 9.107.49.

(3) For $N \ge 4$, (A$_{N-1}$) and Lemma 9.107.46, part 3, with $k = N - 2$ give $\omega_{N-1} = R_{N-2}$. For $N = 3$, $\omega_2 = c_{1,2} = R_1$ directly. So $\omega_{N-1} = R_{N-2} > \omega_{N-2}$. Let $\sigma \in G_L$ fix $u_N$. By part 1, $d(\sigma) > \omega_{N-1} > \omega_{N-2}$, so $\sigma$ fixes $u_{N-1}$ by part 1 at $N - 1$. Since $u_{N-1}$ is separable over $L$, Galois theory gives $u_{N-1} \in L(u_N)$. By Lemma 9.107.48, $\nu(e_N) = R_{N-1}$ and $\nu(e_{N-1}) = R_{N-2}$, and (A$_N$) gives $R_{N-1} > \omega_{N-1} = R_{N-2}$.

(4) The argument is the proof of Lemma 9.105.24, part 4, which does not use (H$_\theta$). Since $E/L$ is finite and separable, $E = E^2L = E^2(x, t_2)$, and $[E : E^2] = [L : L^2] = 2^{m+1}$ by the standard fact of the setting. So $(x, t_2)$ is a $p$-basis of $E$, and $t_2$ has degree $2$ over $E^2(x)$. So $D$ exists, it is unique, and $\ker D = E^2(x)$. By Proposition 9.80.12, part 2, $r_n \in K_0[T]$, so the coefficients of $g_n$ lie in $K_0 + K_0t_2^{Q_n}$. The derivation $D$ vanishes on $K_0 \subseteq E^2(x)$, since $k$ is perfect, and $t_2^{Q_n}$ is a square, since $Q_n$ is even. So $D$ kills the coefficients of $g_n$ and of $\Lambda_n$. From $g_n(\xi_n) = 0$ we get $g_n'D\xi_n = 0$, and $g_n' = m_{n-1}^{Q_n} \ne 0$, so $D\xi_n = 0$. In the same way $De_n = 0$, since $\Lambda_n' = m_{n-1}^{Q_n}$. So $Du_n = 0$. $\square$

**Theorem 9.107.51 (the window theorem).** Let $N \ge 3$, and assume a good window at $N$. Then there is $a \in L(u_N)$, separable algebraic over $L$, with

$$\nu(t_1 - a) \ge \min\big(v_N,\ v_{N-1} + (R_{N-1} - R_{N-2})/2\big) > \omega_{N-1} \ge \kappa_L(a).$$

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* Put $E = L(u_N)$. By Lemma 9.107.50, $E \subseteq H$, $u_{N-1} \in E$, $e_{N-1}, e_N \in L$, $\nu(e_{N-1} - e_N) = R_{N-2} = \omega_{N-1}$, and $\nu(u_n - y_n) \ge 2v_n$ for $n = N - 1, N$. Also $R_{N-1} > R_{N-2}$ by (A$_N$). We follow Steps 1 to 6 of the proof of Theorem 9.105.25, with $R_{N-2}$ replaced by $\omega_{N-1}$ where (S$_N$) and (K$_N$) were used.

Step 1. Put $a_1 = (u_{N-1} - u_N)/(e_{N-1} - e_N) \in E$ and $f = t_1 - a_1 \in H$. Since $y_{N-1} - y_N = (e_{N-1} - e_N)t_1$, $f = ((y_{N-1} - u_{N-1}) - (y_N - u_N))/(e_{N-1} - e_N)$. So $\nu(f) \ge \min(2v_{N-1}, 2v_N) - R_{N-2}$.

Step 2. Put $b = u_N - a_1^2 - e_Na_1 \in E$. In characteristic $2$, $b - f^2 = (u_N - y_N) + e_Nf$. So $\nu(b - f^2) \ge P = \min(2v_N, R_{N-1} + \nu(f))$.

Step 3. By Lemma 9.107.50, part 4, $D$ kills $u_N$, $u_{N-1}$, $e_N$ and $e_{N-1}$. So $Db = 0$, and $b \in E^2(x)$. Write $b = \sum_{\varepsilon \in \{0,1\}^m}x^\varepsilon b_\varepsilon^2$ with $b_\varepsilon \in E \subseteq H$.

Step 4. As in Step 4 of the proof of Theorem 9.105.25, split each series of $H$ by the classes of $\Gamma/2\Gamma$. The part of $b - f^2$ in the class $2\Gamma$ is $(b_0 - f)^2$, and its value is at least $P$. So $\nu(f - b_0) \ge P/2$.

Step 5. Put $a = a_1 + b_0 \in E$. Then $t_1 - a = f - b_0$, and with Step 1, $P \ge \min(2v_N, 2v_{N-1} + R_{N-1} - R_{N-2})$. This gives the first inequality. Now $v_N > \omega_{N-1}$ by (S$'_N$), and $2v_{N-1} + R_{N-1} - R_{N-2} = V_{N-1} + R_{N-1} > 2\omega_{N-1}$ by (K$'_N$). So $\nu(t_1 - a) > \omega_{N-1}$.

Step 6. Let $\sigma \in G_L$ with $\sigma a \ne a$. Then $\sigma u_N \ne u_N$, so $d(\sigma) \le \omega_{N-1}$ by Lemma 9.107.50, part 1. Now $\sigma a - a = (\hat\sigma t_1 - t_1) - (\hat\sigma(t_1 - a) - (t_1 - a))$, and the second term has a value at least $\nu(t_1 - a) > \omega_{N-1}$. So $\nu(\sigma a - a) = d(\sigma) \le \omega_{N-1}$, and $\kappa_L(a) \le \omega_{N-1}$.

The element $u_N$ is a symmetric function of roots of the separable polynomial $g_N \in L[T]$, so it is separable algebraic over $L$, and so is $a \in L(u_N)$. $\square$

The boundary case $V_n = R_{n-1}$, which Theorem 9.105.26, part 3, excludes, is included here, since (S$'_n$) allows $v_n = R_{n-1}$. The hypothesis (H$_\theta$) is not used.

**Lemma 9.107.52 (three regular steps give a window).** Let $N \ge 4$ with $q_{N-1} = q_N = 2$. Assume (NR$_{N-1}$), (NR$_N$) and $\bar\omega_{N-2} > 0$, and let the steps $N - 2$, $N - 1$ and $N$ be regular. Then there is a good window at $N$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* The step $N - 2$ is regular, so $\theta_{N-2} \ge \frac34\bar\omega_{N-2} > \bar\omega_{N-2}/2$, and $\theta_{N-2} > 0$. Lemma 9.107.47, part 2, gives $\bar\omega_{N-1} = \theta_{N-2}$. The step $N - 1$ is regular, so $\theta_{N-1} \ge \frac34\theta_{N-2} > \bar\omega_{N-1}/2$, and Lemma 9.107.47, part 2, gives $\bar\omega_N = \theta_{N-1}$. The step $N$ is regular, so $\theta_N \ge \frac34\theta_{N-1}$. Since $q_{N-1} = q_N = 2$, we have $R_{N-2} = Q_{N-1}\theta_{N-2} = \omega_{N-1}$ and $R_{N-1} = Q_N\theta_{N-1} = 2Q_{N-1}\theta_{N-1} = \omega_N$. Recall that $V_n > Q_n\theta_n$.

- (A$_{N-1}$): $R_{N-2} = 2Q_{N-2}\theta_{N-2} > Q_{N-2}\bar\omega_{N-2} = \omega_{N-2}$.
- (A$_N$): $R_{N-1} = Q_N\theta_{N-1} \ge \frac34Q_N\theta_{N-2} > Q_N\theta_{N-2}/2 = R_{N-2} = \omega_{N-1}$.
- (S$'_{N-1}$): the upper half $v_{N-1} \le R_{N-2}$ means $V_{N-1} \le R_{N-2} = \omega_{N-1}$, which is (NR$_{N-1}$). For the lower half, $V_{N-1} + R_{N-2} > Q_{N-1}(\theta_{N-1} + \theta_{N-2}) \ge Q_{N-1}(\frac9{16} + \frac34)\bar\omega_{N-2} = \frac{21}{16}Q_{N-1}\bar\omega_{N-2} > 2\omega_{N-2}$, since $2\omega_{N-2} = Q_{N-1}\bar\omega_{N-2}$.
- (S$'_N$): the upper half $V_N \le R_{N-1} = \omega_N$ is (NR$_N$). For the lower half, $V_N + R_{N-1} > Q_N(\theta_N + \theta_{N-1}) \ge \frac74Q_N\theta_{N-1} \ge \frac{21}{16}Q_N\theta_{N-2} > Q_N\theta_{N-2} = 2R_{N-2} = 2\omega_{N-1}$.
- (K$'_N$): $V_{N-1} + R_{N-1} > 3Q_{N-1}\theta_{N-1} \ge \frac94Q_{N-1}\theta_{N-2} > 2Q_{N-1}\theta_{N-2} = 2\omega_{N-1}$. $\square$

No condition on $q_{N+1}$ is needed.

**Lemma 9.107.53 (contraction).** Let $n_0 \ge 2$, and assume (NR$_n$) for all $n \ge n_0$. Let $k \ge n_0$ with $\mu_{k-1} > 0$. If there is no good window at $k + 2$, then $\bar\omega_{k+3} < \frac34\bar\omega_k$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* By Lemma 9.107.46, part 4, $\bar\omega_j > 0$ for all $j \ge k$. By Lemma 9.107.47, part 5, $\bar\omega_k > \bar\omega_{k+1} > \bar\omega_{k+2} > \bar\omega_{k+3}$. If some step $j \in \{k, k + 1, k + 2\}$ is not slow, Lemma 9.107.47, part 5, gives $\bar\omega_{k+3} \le \bar\omega_{j+1} < \frac34\bar\omega_j \le \frac34\bar\omega_k$. If all three steps are slow, then $q_{k+1} = q_{k+2} = 2$, the steps $k$, $k + 1$ and $k + 2$ are regular, (NR$_{k+1}$) and (NR$_{k+2}$) hold, $\bar\omega_k > 0$, and $k + 2 \ge 4$. Lemma 9.107.52 with $N = k + 2$ gives a good window at $k + 2$, against the hypothesis. $\square$

**Theorem 9.107.54 ($F_\pi$ at $p = 2$ for every choice).** Let $p = 2$, with any powers $q_n \ge 2$ of $2$ and any admissible choices of Setting 9.80.11. Then $t_1$ is Krasner approximable over $L$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [EP], through the Galois setting of Section 9.105, and the inputs of Proposition 9.104.1.

This statement is not in Lean.

*Proof.* Krasner approximability is meant as in Sections 9.11 and 9.58: there are $a_n$, separable algebraic over $L$, with $\nu(t_1 - a_n) > \kappa_L(a_n)$ for each $n$ and $\nu(t_1 - a_n) \to \infty$. This does not ask that $t_1$ is transcendental over $L$, or that $a_n \notin L$.

Case 1: $V_n > \omega_n$ for infinitely many $n$. For each such $n$, Proposition 9.80.15, part 1, which holds for every $p$, gives $\xi_n$, separable algebraic over $U \subseteq L$, with $\nu(t_1 - \xi_n) = V_n$ and $\kappa_U(\xi_n) \le \omega_n$. The $L$-conjugates of $\xi_n$ are among its $U$-conjugates, so $\kappa_L(\xi_n) \le \kappa_U(\xi_n) \le \omega_n < V_n$. If $\xi_n \in L$, then $\kappa_L(\xi_n) = -\infty$. On this set of $n$, $V_n > \omega_n \ge Q_1\mu_{n-1} \to \infty$ by Lemma 9.107.46, part 4. So the $\xi_n$ are approximants as required.

Case 2: there is $n_0 \ge 2$ with (NR$_n$) for all $n \ge n_0$. Suppose that good windows occur at only finitely many $N$. Since $\mu_n \to \infty$, we can choose $k_0 \ge n_0$ with $\mu_{k_0-1} > 0$ and no good window at any $N \ge k_0 + 2$. Lemma 9.107.53 gives $\bar\omega_{k+3} < \frac34\bar\omega_k$ for all $k \ge k_0$. So there is a real $C_0$ with $\bar\omega_k \le C_0(\frac34)^{k/3}$ for all $k \ge k_0$, and $\sum_k\bar\omega_k < \infty$. By Lemma 9.107.47, part 4, $\theta_k < \bar\omega_k$ for $k \ge n_0$. So $\sum_k\theta_k < \infty$, and $(\mu_n)$ is bounded. This contradicts Setting 9.80.11, (f). So good windows occur at infinitely many $N$. At each, Theorem 9.107.51 gives $a_N$, separable algebraic over $L$, with $\nu(t_1 - a_N) > \omega_{N-1} \ge \kappa_L(a_N)$, and $\omega_{N-1} \to \infty$ by Lemma 9.107.46, part 4. $\square$

**Corollary 9.107.55 ($F_\pi$ at $p = 2$ is never in R_bi).** Let $p = 2$, with any $q_n$ and any admissible choices.

1. $S_L$ is dense in $\hat F_\pi$.
2. M($F_\pi$) holds.
3. $F_\pi$ is not in R_bi in either labelling.
4. The order $(t_1, t_2)$ is of kind K.
5. If the choices satisfy (Q), then the conclusions of Corollary 9.105.27, parts 1 to 5, hold. This applies to every choice with $q_n = 2$ for all $n$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [EP] and the inputs of Proposition 9.104.1. Part 2 is relative to Lemma 9.100.5, through Corollary 9.100.17. In part 5, the conclusion of Corollary 9.105.27, part 3, is relative to Proposition 9.102.24, so to Theorem 4.1.2 ([Kuh10]) and to Theorem 9.10.9.

This statement is not in Lean.

*Proof.* (1) The approximants $a$ of the proof of Theorem 9.107.54 satisfy $\nu(t_1 - a) > \kappa_L(a)$. So Lemma 9.11.1 with $N = \hat F_\pi$ puts them in $\hat F_\pi$, and so in $S_L$. So $t_1$ lies in the closure of the field $S_L$, which contains $L$. This closure is a closed field that contains $F_\pi$, so it is $\hat F_\pi$.

(2) The data $(x, t_1, t_2)$ are data of T5-R (Proposition 9.104.1, part 4), and $t_1$ is Krasner approximable over $L_{t_2}$ (Theorem 9.107.54). Corollary 9.100.17, part 1, gives M($F_\pi$). It does not use the transcendence of $t_1$ over $L$.

(3) As in the proof of Corollary 9.105.27, part 4: by Definition 9.101.1, part 2, and Theorem 9.11.17, each labelling would need $t_1$ to be weak over $L$, against Theorem 9.107.54.

(4) Definition 9.107.7, with Proposition 9.104.1, part 4, and Theorem 9.107.54.

(5) The proof of Corollary 9.105.27 uses Theorem 9.105.26 only through the conclusion that $t_1$ is Krasner approximable over $L$, which Theorem 9.107.54 gives. Its other inputs that depend on the choices are Theorem 9.104.7, parts 1 and 5, and Theorem 9.104.8, part 1, with Corollary 9.80.16, part 2. These hold under (Q). If $q_n = 2$ for all $n$, then (Q) holds, by the paragraph after Definition 9.104.5. $\square$

**Corollary 9.107.56 ($F_\pi$ for every $p$).** For every $p$ and every admissible choice of Setting 9.80.11, $t_1$ is Krasner approximable over $L$, $S_L$ is dense in $\hat F_\pi$, M($F_\pi$) holds, $F_\pi$ is not in R_bi in either labelling, and the order $(t_1, t_2)$ is of kind K.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [EP] and the inputs of Proposition 9.104.1. The claim M($F_\pi$) is relative to Lemma 9.100.5, through Corollary 9.100.17.

This statement is not in Lean.

*Proof.* For $p = 2$ this is Theorem 9.107.54 and Corollary 9.107.55. Let $p \ge 3$. Proposition 9.80.15, part 3, gives the hypothesis of Proposition 9.80.15, part 2: $V_n > \omega_n$ for infinitely many $n$, and $V_n$ is unbounded on this set. Case 1 of the proof of Theorem 9.107.54 then gives Krasner approximability, without the transcendence of $t_1$ over $L$. The proofs of Corollary 9.107.55, parts 1 to 4, apply word for word. $\square$

**Remark 9.107.57 (what Part E adds).**

1. Theorem 9.107.54 contains Theorem 9.105.26, parts 1, 3 and 4. It needs neither (H$_\theta$) nor $V_n \ne R_{n-1}$.
2. The threshold $\frac34$ in the definition of a regular step is chosen so that two things hold at once. A step that is not slow contracts $\bar\omega$ by the factor $\frac34$ (Lemma 9.107.47, part 5). And three regular steps with $q = 2$ force a window (Lemma 9.107.52).
3. For choices that fail (Q), which can happen when the $q_n$ are mixed, Theorems 9.104.6 and 9.104.7 are not available. So $\delta(F_\pi)$ and the transcendence of $t_1$ over $L$ are not decided here. They are not needed for Theorem 9.107.54 or for M($F_\pi$). If $\delta(F_\pi) = 2$, then $t_1$ is transcendental over $L$ by Lemma 9.107.6.

Status: a remark of this project, checked line by line in a separate reading; it needs no outside input.

### Part F. Exact laws at $p = 2$

In this part $p = 2$. The letters $\theta_n$, $w_n$, $c_n$ and $d_{n,N}$ take their meanings from Definition 9.105.30 and Part D again. For an admissible $B$, Lemma 9.105.38, part 2, gives $B^{1/2} = B^\sharp \oplus B^\sharp\varpi$. So every element of $B^{1/2}$ is a polynomial of degree at most $1$ in $\varpi$ over $B^\sharp$. With this, the inequalities of Theorem 9.105.41 and Theorem 9.107.37 become equalities. A root of $Y^2 - Y - a$ is called an Artin-Schreier root below.

**Lemma 9.107.58 (the distance of a linear element).** Let $p = 2$, let $B \subseteq B'$ be admissible, and let $w = \alpha + \beta\varpi$ with $\alpha, \beta \in B^\sharp$ and $\beta \ne 0$. Then $\operatorname{dist}(w, B^\sharp) = \nu(\beta) + \chi(B)$ and $\operatorname{dist}(w, B'^\sharp) = \nu(\beta) + \chi(B')$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* Lemma 9.105.32, part 1, with $E = B^\sharp$, $X = \varpi$, the shift $\alpha$ and the factor $\beta$ gives the first claim. The same lemma with $E = B'^\sharp$ gives the second, since $\alpha, \beta \in B^\sharp \subseteq B'^\sharp$. $\square$

**Theorem 9.107.59 (the exact budget law).** Let $p = 2$, let $B$ be admissible, let $a \in B$, and let $\theta \in \mathbb{M} \setminus B$ be a root of $Y^2 - Y - a$ with $B(\theta)/B$ immediate. Put $d = \operatorname{dist}(\theta, B)$. Then $d \le 0$, $B(\theta)$ is admissible, and

$$\chi(B(\theta)) = \chi(B) + \frac{|d|}{2}.$$

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [EP], through Lemmas 9.105.36 and 9.105.40.

This statement is not in Lean.

*Proof.* The field $B$ is complete, so henselian, and Lemma 9.105.32, part 3, gives $d \le 0$. The field $B' = B(\theta)$ is admissible by the paragraph after Definition 9.105.37.

Lower bound. If $d < 0$, this is Theorem 9.105.41 with $p = 2$. If $d = 0$, it is Lemma 9.105.38, part 4.

Upper bound. The extension $B^\sharp/B$ is purely inseparable, and $B'/B$ is separable of degree $2$. So $\theta \notin B^\sharp$, and $B'^\sharp = B^\sharp(\theta) = B^\sharp \oplus B^\sharp\theta$. Let $y = u + v\theta$ with $u, v \in B^\sharp$. We show that $\nu(\varpi - y) \le \chi(B) + |d|/2$. If $v = 0$, then $\nu(\varpi - y) \le \chi(B)$. Let $v \ne 0$, and put $w = (\varpi - u)/v$. Then $\varpi - y = v(w - \theta)$, so $\nu(\varpi - y) = \nu(v) + \nu(\theta - w)$. By Lemma 9.107.58, $\operatorname{dist}(w, B^\sharp) = \chi(B) - \nu(v)$. Put $b = w^2$. Then $b \in B$, since $w \in B^{1/2}$. In characteristic $2$, $(\theta - w)^2 = \theta^2 + b = \theta + (a + b)$ with $a + b \in B$, so $2\nu(\theta - w) \le d$. By Lemma 9.107.36, $\operatorname{dist}(\theta, B^\sharp) = d$.

Case (i): $\nu(\theta - w) \le d$. For $c \in B^\sharp$, $\nu(w - c) \ge \min(\nu(w - \theta), \nu(\theta - c))$. So $\operatorname{dist}(w, B^\sharp) \ge \min(\nu(\theta - w), d) = \nu(\theta - w)$. Hence $\nu(v) + \nu(\theta - w) \le \chi(B) \le \chi(B) + |d|/2$.

Case (ii): $\nu(\theta - w) > d$. For $c \in B^\sharp$, $\nu(\theta - c) \le d < \nu(\theta - w)$, so $\nu(w - c) = \nu(\theta - c)$. So $\operatorname{dist}(w, B^\sharp) = d$, and $\nu(v) = \chi(B) - d$. Hence $\nu(v) + \nu(\theta - w) \le \chi(B) - d + d/2 = \chi(B) + |d|/2$.

So $\chi(B') \le \chi(B) + |d|/2$. $\square$

**Theorem 9.107.60 (the exact dichotomy).** Let $p = 2$, and let $B \subseteq B'$ be admissible. Let $a \in B$, and let $\theta \in \mathbb{M} \setminus B'$ be a root of $Y^2 - Y - a$ with $B'(\theta)/B'$ immediate. Put $d = \operatorname{dist}(\theta, B)$, $d' = \operatorname{dist}(\theta, B')$ and $\Delta = \chi(B') - \chi(B)$, and assume $d < 0$.

1. If $\Delta < |d|/2$, then $d' = d + \Delta$.
2. If $\Delta \ge |d|/2$, then $d/2 \le d' \le 0$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [EP], through Lemma 9.105.36.

This statement is not in Lean.

*Proof.* As in the proof of Theorem 9.107.37, $B(\theta)/B$ is immediate and $\theta \notin B$. Choose $b_0 \in B$ with $\nu(\theta - b_0) > 2d$, put $\theta' = \theta - b_0$, $a' = \theta'^2 - \theta' \in B$ and $z = a'^{1/2}$. Then $z = \theta' + \theta'^{1/2}$, and $h = \nu(\theta'^{1/2}) = \nu(\theta')/2$ satisfies $d < h \le d/2$.

Claim: $\operatorname{dist}(z, B'^\sharp) = d + \Delta$. Lemma 9.105.36 with $E = B$ gives $\operatorname{dist}(z, B) = d$, and $B(z)/B$ is immediate. Lemma 9.107.36 gives $\operatorname{dist}(z, B^\sharp) = d$. By Lemma 9.105.38, part 2, $z = \alpha + \beta\varpi$ with $\alpha, \beta \in B^\sharp$, and $\beta \ne 0$, since $z \notin B^\sharp$. Lemma 9.107.58 gives $d = \nu(\beta) + \chi(B)$ and $\operatorname{dist}(z, B'^\sharp) = \nu(\beta) + \chi(B') = d + \Delta$.

By Lemma 9.107.36 for $B'$ and Lemma 9.105.32, part 1, $\operatorname{dist}(\theta', B'^\sharp) = d'$. Also $\theta' = z + \theta'^{1/2}$, and $\operatorname{dist}(\theta'^{1/2}, B'^\sharp) \ge h$.

(1) Choose $b_0$ with $\nu(\theta - b_0) > 2(d + \Delta)$. This is possible, since $2(d + \Delta) < d$ and $d$ is the distance. Then $h > d + \Delta$, and Lemma 9.105.32, part 2, gives $d' = \operatorname{dist}(\theta', B'^\sharp) = d + \Delta$.

(2) Let $T < d/2$, and choose $b_0$ with $h > T$. Then $d' \ge \min(d + \Delta, h) > T$, since $d + \Delta \ge d/2$. So $d' \ge d/2$. Lemma 9.105.32, part 3, gives $d' \le 0$. $\square$

This sharpens Theorem 9.107.37 at $p = 2$. When the budget grows by less than half the depth, a root loses exactly the growth of the budget. When the budget grows by more, the root loses at least half its depth.

In the rest of this part we take an Artin-Schreier design over $L$ with $p = 2$. We put $\chi_N = \chi(B_N)$ and, as in Theorem 9.107.40, $D_N = |d_{N+1,N}|$. For a finite set $S$ of indices we put $B_S = L(\theta_n : n \in S)$. Each $B_S$ lies in some $B_N$, so it is finite and separable over $L$ and immediate over $L$ by (AS2). So it is admissible, by the paragraph after Definition 9.105.37. For $j \notin S$, $\theta_j \notin B_S$, by (AS1) and Artin-Schreier theory, and $B_S(\theta_j)/B_S$ is immediate.

**Corollary 9.107.61 (the laws of a design at $p = 2$).** Take an Artin-Schreier design over $L$ with $p = 2$.

1. $\chi_{N+1} - \chi_N = D_N/2$ for all $N \ge 0$.
2. $\delta(F) = 2$ if and only if $\sum_ND_N = \infty$. If $\delta(F) = 1$, then $\sum_ND_N = 2(\chi_\infty - \chi(L))$.
3. Let $n > N + 1$. If $|d_{n,N}| > D_N$, then $|d_{n,N+1}| = |d_{n,N}| - D_N/2$. Otherwise $|d_{n,N+1}| \le |d_{n,N}|/2$.
4. $d_{N+2,N} \ge d_{N+1,N}$ if and only if $D_{N+1} \le D_N/2$.
5. For $n > N$,
$$|d_{n,N}| \le \max_{N \le M < n}\Big(D_M + \frac12\sum_{N \le j < M}D_j\Big) \le \sum_{N \le j < n}D_j.$$

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [EP], through Lemmas 9.105.36 and 9.105.40.

This statement is not in Lean.

*Proof.* (1) Theorem 9.107.59 with $B = B_N$ and $\theta = \theta_{N+1}$.

(2) By part 1, $\chi_N = \chi(L) + \frac12\sum_{j < N}D_j$. Apply Proposition 9.105.39.

(3) If $d_{n,N} = 0$, then $d_{n,N+1} = 0$, since $d_{n,N} \le d_{n,N+1} \le 0$. Otherwise apply Theorem 9.107.60 with $B = B_N$, $B' = B_{N+1}$ and $\theta = \theta_n$. By part 1, $\Delta = D_N/2$, and $\Delta < |d_{n,N}|/2$ means $|d_{n,N}| > D_N$.

(4) Put $A = |d_{N+2,N}|$, so the left side says $A \le D_N$. By part 3 with $n = N + 2$: if $A > D_N$, then $D_{N+1} = A - D_N/2 > D_N/2$. If $A \le D_N$, then $D_{N+1} \le A/2 \le D_N/2$.

(5) Fix $n$, and use induction on $n - N$. For $N = n - 1$ both sides of the first inequality are $D_{n-1}$. Let $N + 1 < n$, and assume the bound for $N + 1$. If $|d_{n,N}| \le D_N$, the term $M = N$ bounds it. Otherwise part 3 gives $|d_{n,N}| = |d_{n,N+1}| + D_N/2$, and the bound for $N + 1$ gives
$$|d_{n,N}| \le \max_{N+1 \le M < n}\Big(D_M + \frac12\sum_{N+1 \le j < M}D_j\Big) + \frac{D_N}2 = \max_{N+1 \le M < n}\Big(D_M + \frac12\sum_{N \le j < M}D_j\Big).$$
The second inequality holds term by term. $\square$

Part 4 makes Theorem 9.107.40 an equivalence at $p = 2$: the condition $d_{N+2,N} \ge d_{N+1,N}$ for all $N \ge N_0$ holds if and only if $D_{N+1} \le D_N/2$ for all $N \ge N_0$.

**Corollary 9.107.62 (the exchange law).** Let $p = 2$, let $E$ be admissible, and let $\theta_i$ and $\theta_j$ be Artin-Schreier roots over $E$ with $E(\theta_i, \theta_j)/E$ immediate of degree $4$. Then

$$|\operatorname{dist}(\theta_i, E)| + |\operatorname{dist}(\theta_j, E(\theta_i))| = |\operatorname{dist}(\theta_j, E)| + |\operatorname{dist}(\theta_i, E(\theta_j))|.$$

In a design, put $f(S) = 2(\chi(B_S) - \chi(L))$ for finite sets $S$ of indices. Then $f(S \cup \{j\}) - f(S) = |\operatorname{dist}(\theta_j, B_S)|$ for $j \notin S$, and $f$ is nondecreasing and submodular.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [EP], through Lemmas 9.105.36 and 9.105.40.

This statement is not in Lean.

*Proof.* The fields $E(\theta_i)$ and $E(\theta_j)$ are admissible, and $\theta_j \notin E(\theta_i)$ and $\theta_i \notin E(\theta_j)$ by the degree. Theorem 9.107.59 twice shows that both sides equal $2(\chi(E(\theta_i, \theta_j)) - \chi(E))$. The formula for the increments of $f$ is Theorem 9.107.59 with $B = B_S$. The increment of $j$ does not increase when $S$ grows, since a larger base gives a larger distance, which is at most $0$. This is submodularity. $\square$

**Corollary 9.107.63 (the pairwise law).** Keep the hypotheses of Corollary 9.107.62, and put $A = |\operatorname{dist}(\theta_i, E)|$ and $C = |\operatorname{dist}(\theta_j, E)|$.

1. If $A < C$, then $|\operatorname{dist}(\theta_j, E(\theta_i))| = C - A/2$ and $|\operatorname{dist}(\theta_i, E(\theta_j))| = A/2$.
2. If $A = C$, then $|\operatorname{dist}(\theta_j, E(\theta_i))| = |\operatorname{dist}(\theta_i, E(\theta_j))| \le A/2$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [EP], through Lemmas 9.105.36 and 9.105.40.

This statement is not in Lean.

*Proof.* By Theorem 9.107.59, $\chi(E(\theta_i)) - \chi(E) = A/2$. (1) Here $C > 0$ and $A/2 < C/2$, so Theorem 9.107.60, part 1, with $B = E$, $B' = E(\theta_i)$ and $\theta = \theta_j$ gives the first depth. Corollary 9.107.62 gives $A + (C - A/2) = C + |\operatorname{dist}(\theta_i, E(\theta_j))|$. (2) If $A = C = 0$, both depths are $0$. Otherwise Theorem 9.107.60, part 2, gives the bound for the first depth, and Corollary 9.107.62 shows that the two depths are equal. $\square$

In words: when two roots of different depths meet, the shallow root lowers the depth of the deep root by half its own depth, and the deep root halves the depth of the shallow root.

**Proposition 9.107.64 (linear growth has a fixed rate).** Take an Artin-Schreier design over $L$ with $p = 2$, and let $\Delta > 0$ and $c$ be real numbers.

1. If $D_N = \Delta$ and $\chi_{N+1} - \chi_N = c$ for all $N \ge N_0$, then $c = \Delta/2$.
2. If $c > 0$ and $d_{n,N} = -(\Delta + c(n - 1 - N))$ for all $n > N \ge N_0$, then $c = \Delta/2$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [EP], through Lemmas 9.105.36 and 9.105.40.

This statement is not in Lean.

*Proof.* (1) Corollary 9.107.61, part 1. (2) Here $D_N = \Delta$ and $|d_{N+2,N}| = \Delta + c > D_N$. Corollary 9.107.61, part 3, with $n = N + 2$ gives $\Delta = |d_{N+2,N+1}| = \Delta + c - \Delta/2$. $\square$

So a design whose depths grow linearly with $n - N$ must grow at the rate of half its first depth. With $c = 0$ the depths would be uniform, which Corollary 9.107.39 excludes.

**Proposition 9.107.65 (numbers that pass every law).** Put $w_n = n$, $\chi_N = \chi(L) + \frac34N$, $d_{n,N} = -\frac34(n + 1 - N)$ for $n > N \ge 0$, so $D_N = \frac32$ and $\varepsilon_n = -\frac34(n + 1)$. These real numbers satisfy every law of this section and of Section 9.105 that applies at $\delta = 2$ to the chain $(B_N)$ and to the pairs $(\theta_{N+1}, \theta_j)$ over $B_N$. If a design over some $L$ had these numbers, then $t_1$ would be weak over $L$.

Status: a statement about real numbers, checked line by line in a separate reading, with one wording repair, which we apply; it needs no outside input.

This statement is not in Lean.

*Proof.* We check each law.

- Corollary 9.107.61, part 1: $\chi_{N+1} - \chi_N = \frac34 = D_N/2$. Part 2: $\sum_ND_N = \infty$, as $\delta = 2$ requires.
- Corollary 9.107.61, part 3: for $n \ge N + 2$, $|d_{n,N}| = \frac34(n + 1 - N) > \frac32 = D_N$, and $|d_{n,N+1}| = \frac34(n - N) = |d_{n,N}| - \frac34$.
- Corollary 9.107.61, part 4: $d_{N+2,N} = -\frac94 < -\frac32 = d_{N+1,N}$, and $D_{N+1} = \frac32 > \frac34 = D_N/2$. Both sides of the equivalence are false.
- Corollary 9.107.61, part 5: the bound is $\max_{N \le M < n}(\frac32 + \frac34(M - N)) = \frac34(n + 1 - N)$, with equality.
- Corollary 9.107.63 for $E = B_N$, $\theta_i = \theta_{N+1}$ and $j \ge N + 2$: $A = \frac32 < C = \frac34(j + 1 - N)$, and $C - A/2 = \frac34(j - N) = |d_{j,N+1}|$.
- Theorem 9.105.33, part 1: $\varepsilon_n \le d_{n,N} \le 0$, and $w_n + d_{n,N} = \frac n4 + \frac34(N - 1) \to \infty$. For $N = 0$ this is $w_n + \varepsilon_n = (n - 3)/4$.
- Theorem 9.105.42, part 1, and Corollary 9.107.38, part 1: for $N' < n' \le N$, $|d_{n',N'}|/2 \le \frac38(N + 1 - N') \le \frac34(N - N') = \chi_N - \chi_{N'}$. Also $d_{n,N} - d_{n,N'} = \frac34(N - N') = \chi_N - \chi_{N'}$, which is at least the minimum in Corollary 9.107.38, part 1.
- Corollary 9.107.38, part 3: $\varepsilon_n > 2d_{n,N}$ means $n + 1 > 2N$, and then $|d_{n,N}| = \frac34(n + 1 - N) > \frac34N = \chi_N - \chi(L)$.
- Weakness: $\inf_{n \ge N+2}(w_n + d_{n,N}) = N - \frac14 > N - \frac12 = w_{N+1} + d_{N+1,N}$. For a design with these numbers, Lemma 9.107.41 gives $\operatorname{dist}(t_1, B_N) = N - \frac12 < w_N$ for all $N$, so $t_1$ is weak by Theorem 9.105.33, part 2. $\square$

The numbers of Remark 9.107.34 appear here as $\operatorname{dist}(t_1, B_N) = N - \frac12$.

This is a heuristic remark, and no proof in this section uses it. The function $f$ of Corollary 9.107.62 also fits these numbers on larger sets. Add roots over $L$ in the order of increasing depth $x_1 < x_2 < \cdots$, with $x_m = \frac34(m + 1)$. If Corollary 9.107.63, part 1, applies at each step, as for the chain, then $f_m = f_{m-1}/2 + x_m$, and this gives $f_m = \frac32m = 2(\chi_m - \chi(L))$. We have no proof that the depths over all the fields $B_S$ fit together.

It is open whether some design over some $L$ has these numbers, or any numbers that make $t_1$ weak. The exact laws reduce this to a question about the depths over the fields $B_S$, together with the realization of prescribed depths by Artin-Schreier roots over $L$. We know no construction and no obstruction.

**Proposition 9.107.66 (deficit two gives $\lambda_2 < \infty$).** Take an Artin-Schreier design over $L$, with any $p$, and assume $\delta(F) = 2$. Then $\lambda_2 = \sup\nu(t_2 - K_0(t_1)) < \infty$. So $(x, t_1, t_2)$ are data of T5-R, and $\partial_1$ is not continuous.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* Suppose $\lambda_2 = \infty$. Then $t_2$ lies in the closure $L_{t_1}$ of $K_0(t_1)$. So $F \subseteq L_{t_1} \subseteq \hat F$, and $\hat F = L_{t_1}$. The element $t_1$ is transcendental over $K_0$ (Lemma 9.105.31, part 3), and $K_0(t_1)$ is immediate over $K_0$ (Lemma 9.105.31, part 4). Also $t_1 \notin \operatorname{cl}(\emptyset)$. Otherwise $K_0(t_1) \subseteq \operatorname{cl}(\emptyset)$, which is complete (Lemma 9.8.2, part 1), so $t_2 \in L_{t_1} \subseteq \operatorname{cl}(\emptyset)$, against Definition 9.105.30. So $t_1$ satisfies the hypotheses that Definition 9.105.30 puts on $t_2$. By the paragraph after Definition 9.105.30, Lemma 9.101.3 holds for such an element. So $(x, t_1)$ is a $p$-basis of $L_{t_1} = \hat F$, and $[\hat F : \hat F^p] = p^{m+1}$. But $\delta(F) = 2$ means $t_2 \in \hat F^p(x)$ (Lemma 9.105.31, part 5), and $\hat F = \hat F^p(x, t_2)$ (Lemma 9.105.31, part 4). So $\hat F = \hat F^p(x)$ and $[\hat F : \hat F^p] \le p^m$. This is false. So $\lambda_2 < \infty$, and Lemma 9.105.31, part 6, gives the rest. $\square$

**Corollary 9.107.67 (the data of a weak design).** Let $F$ come from an Artin-Schreier design over $L$, and let $t_1$ be weak over $L$.

1. $\delta(F) = 2$, $t_1$ is transcendental over $L$, $(x, t_1, t_2)$ are data of T5-R, $S_L$ is dense in $\hat F$, and the order $(t_1, t_2)$ is of kind WD.
2. If $p = 2$, then $\sum_ND_N = \infty$, and $D_{N+1} > D_N/2$ for infinitely many $N$. So $d_{N+2,N} < d_{N+1,N}$ for infinitely many $N$. For every large $N$ there are $N \le M < n$ with $w_n - w_N \le D_M + \frac12\sum_{N \le j < M}D_j$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [EP], through Lemmas 9.105.36 and 9.105.40.

This statement is not in Lean.

*Proof.* (1) Theorem 9.105.43 gives $\delta(F) = 2$, and Lemma 9.105.31, part 3, gives the transcendence. Proposition 9.107.66 gives the data of T5-R. Proposition 9.107.43 gives the density and the kind.

(2) Corollary 9.107.61, part 2, gives $\sum_ND_N = \infty$. If $D_{N+1} \le D_N/2$ for all large $N$, the sum would be finite. Corollary 9.107.61, part 4, gives the next claim. For the last claim, Theorem 9.105.33, parts 2 and 4, give, for every large $N$, some $n > N$ with $w_n - w_N \le |d_{n,N}|$. Apply Corollary 9.107.61, part 5. $\square$

For a weak design we do not know whether $F$ lies in (O), whether $t_2$ is Krasner approximable over $L'$, or whether M($F$) holds. If $t_2$ is Krasner approximable over $L'$, then $F$ is not in R_bi, by Theorem 9.11.17 for the swapped data. So a weak design gives a counterexample to CP3' only if $F$ lies in (O), $t_2$ is weak over $L'$, and M($F$) fails. We claim no counterexample.

### What stays open

1. M on R_bi, and whether R_bi is empty. By Corollary 9.105.53, part 1, M on R_bi is the whole of CP3'. Every field of R_bi has $\delta = 2$, and by Theorem 9.107.4 it is a field of (O) that is Krasner in neither order.
2. The doubly inseparable case of Part B. We do not know whether doubly inseparable data exist, or whether such a field can lie in (O).
3. The statements (WD-2) and (WD-2') of Corollary 9.107.35 and the paragraph after it.
4. Whether a weak design of growing depth exists over some $L$. At $p = 2$ it must obey the laws of Part F, and if its depths grow linearly, they grow at the rate of half the first depth (Proposition 9.107.64). Section 9.110 reduces this question at $p = 2$ to the existence of one design whose depths over $L$ increase strictly to $\infty$, and, for one base $L \subseteq H$, to the seed problem (Question 9.110.28).
5. Designs at $p \ge 3$. There the budget law is an inequality (Theorem 9.105.41), and the exact laws of Part F are not known.
6. Orders of kind WD that do not come from designs.
7. Question 9.101.26 (KR-MOVE) on R_bi.
8. Whether (O2) is empty.
9. Whether $F_\pi$ lies in (O). This no longer matters for CP3', since M($F_\pi$) holds for every $p$ and every admissible choice (Corollary 9.107.56).
10. A quantity attached to admissible fields that stays finite at $\hat F$ when $\delta = 2$ (Remark 9.105.54).
11. The Lean form of this section.

### Exercises

1. Check Lemma 9.107.48 at $n = 2$ directly. *Hint:* $\Lambda_2(T) = T^2 + m_1^{Q_2}T$, since $m_0 = 1$ and $Q_2/Q_1 = 2$.
2. Show that Lemmas 9.107.52 and 9.107.53 and Theorem 9.107.54 hold with any real $\lambda$ such that $\frac23 \le \lambda < 1$ in place of $\frac34$. *Hint:* the checks in the proof of Lemma 9.107.52 need $\lambda > \frac12$, $\lambda + \lambda^2 \ge 1$ and $3\lambda \ge 2$, and Lemma 9.107.47, part 5, needs $\lambda > \frac12$ and $\lambda < 1$.
3. In Corollary 9.107.63, part 1, show that $\chi(E(\theta_i, \theta_j)) - \chi(E) = C/2 + A/4$. *Hint:* Theorem 9.107.59 twice, first for $\theta_j$ over $E$, then for $\theta_i$ over $E(\theta_j)$.
4. Take a design with $p = 2$ and $D_{N+1} \le D_N/2$ for all large $N$. Show that $\delta(F) = 1$. *Hint:* Corollary 9.107.61, part 2.
5. Let $p = 2$, let $B$ be admissible, and let $\theta$ be an Artin-Schreier root over $B$ with $\theta \notin B$. Show that $B(\theta)^\sharp = B^\sharp \oplus B^\sharp\theta$. *Hint:* $B^\sharp/B$ is purely inseparable, and $B(\theta)/B$ is separable of degree $2$.
6. For the numbers of Proposition 9.107.65, show that Corollary 9.107.63 predicts $|\operatorname{dist}(\theta_{N+1}, B_N(\theta_j))| = \frac34$ for every $j \ge N + 2$. *Hint:* $A = \frac32 < C$.

### What this section does not prove

1. It does not prove M on R_bi, so it does not prove CP3'.
2. It does not decide whether R_bi is empty, whether (O2) is empty, or whether $F_\pi$ lies in (O).
3. It does not prove (WD-2) or (WD-2').
4. It does not construct or exclude a weak design. Proposition 9.107.65 is a statement about real numbers.
5. It does not prove exact laws at $p \ge 3$.
6. It does not decide $\delta(F_\pi)$, or the transcendence of $t_1$ over $L$, for choices that fail (Q).
7. It does not prove the M parts without Lemma 9.100.5. Status note: Lemma 9.100.5 is proved in Section 9.100. "Relative to Lemma 9.100.5" names only its reading status: it rests on Theorem 4.6.15, part 1, the second route of Chapter 4, which has had no outside reading (Remark 4.6.17). Only its Lean form `LemmaQFChoices` is open.
8. It does not edit the sections whose statements it changes, except for two sentences in "What stays open" of Section 9.105.
9. It does not formalize any statement in Lean.

### The next step

The open part of CP3' is M on R_bi. The field $F_\pi$ is now out of R_bi for every $p$ and every choice, and designs at $p = 2$ obey exact laws. The most concrete next step is to decide whether a weak design exists at $p = 2$. By Part F this is a question about the depths of the roots over the fields $B_S$, together with the realization of these depths by Artin-Schreier roots over $L$. A second route is a quantity that stays finite at $\hat F$ when $\delta = 2$, as in Remark 9.105.54. A third route is Question 9.101.26 on R_bi.

### Status

- Every statement of Parts A to F is a result of this project, checked line by line in a separate reading. Each status line above names its outside inputs.
- The repairs found in that reading, which we apply: a citation repair in Corollary 9.107.5; a notation repair in Proposition 9.107.8; two wording repairs in Proposition 9.107.11; a wording repair in Proposition 9.107.14; two repairs of scope and hypothesis in Corollary 9.107.20; wording repairs in Corollaries 9.107.21 and 9.107.32 and in Proposition 9.107.33; a wording repair in the comment after Corollary 9.107.38; a repair in Proposition 9.107.43; the case $N = 3$ of Lemma 9.107.50, part 3; and the wording of Proposition 9.107.65.
- Written for this section: the exercises, the comparisons with earlier sections, and the remarks marked as heuristic, which no proof uses.
- Relativity: the M parts are relative to Lemma 9.100.5, through Corollary 9.100.17. Status note: Lemma 9.100.5 is proved in Section 9.100. "Relative to Lemma 9.100.5" names only its reading status: it rests on Theorem 4.6.15, part 1, the second route of Chapter 4, which has had no outside reading (Remark 4.6.17). Only its Lean form `LemmaQFChoices` is open. Corollary 9.107.55, part 5, uses Corollary 9.105.27, part 3, which is relative to Proposition 9.102.24, so to Theorem 4.1.2 ([Kuh10]) and Theorem 9.10.9. The rest uses only [BGR], [EP] and [Kuh-book], as named in the status lines.
- No proof uses [KT18, Lemma 2.4], (LOC), (LOC*), Proposition 9.101.8, Proposition 9.101.9, part 1, at $\delta = 2$, Remark 9.86.16, or any statement that Section 9.104 refutes.
- Lean: not formalized. No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

At $\delta = 2$ the open part of CP3' is a question about approximation in two directions at once. Parts A and B describe R_bi and the case in which each generator is purely inseparable over the other closure. Parts C and D use the budget of Section 9.105, which is finite at each level of a Galois tower but infinite in the limit. The budget no longer bounds the total depth, but it still controls how the depth of a root changes when the base grows. Part E removes the field $F_\pi$ from R_bi for every choice. The new step is a recursion for the chord values of the Newton polygons, which forces windows when the simple test fails. Part F uses the fact that at $p = 2$ every element of $B^{1/2}$ is linear in $\varpi$ over $B^\sharp$. Then the budget law and the dichotomy become equalities, and the depths of a design obey exact laws.

- [BGR] S. Bosch, U. Güntzer and R. Remmert, Non-Archimedean Analysis, Springer, 1984. Used: the Gauss valuation on a polynomial ring over a valued field is a valuation, in Part B.
- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: a complete field of rank one is henselian, and a finite extension of a henselian field satisfies the fundamental equality, in Parts A, C, D, E and F, mostly through Lemmas 9.105.36 and 9.105.40.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: a finite extension of a complete field of rank one is complete, in Parts A, B and C.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: only through Theorem 4.1.2 and Proposition 9.102.24, in Corollary 9.107.55, part 5.
- [KT18] K. S. Kedlaya and M. Temkin, Endomorphisms of power series fields and residue fields of Fargues-Fontaine curves, Proc. Amer. Math. Soc. 146 (2018), 489-495. Not used as an input.

Cross-references: Section 4.1 (Theorem 4.1.2), Section 9.8 (Definition 9.8.1, Lemma 9.8.2), Section 9.10 (Theorem 9.10.9), Section 9.11 (Lemma 9.11.1, Theorem 9.11.17), Section 9.14, Section 9.58, Section 9.78 (Definition 9.78.1), Section 9.80 (Definition 9.80.1, Setting 9.80.11, Propositions 9.80.12 and 9.80.15), Section 9.100 (Lemma 9.100.5, Corollary 9.100.17), Section 9.101 (Definition 9.101.1, Lemma 9.101.3, Question 9.101.26), Section 9.102 (Proposition 9.102.24), Section 9.103 (Theorems 9.103.4 and 9.103.19, Corollary 9.103.20), Section 9.104 (Proposition 9.104.1, Definition 9.104.5, Theorems 9.104.7 and 9.104.8, Proposition 9.104.12), Section 9.105 (Proposition 9.105.6, Corollary 9.105.27, Definitions 9.105.30 and 9.105.37, Lemmas 9.105.31, 9.105.32, 9.105.36, 9.105.38 and 9.105.40, Theorems 9.105.25, 9.105.26, 9.105.33, 9.105.41, 9.105.42 and 9.105.43, Proposition 9.105.39, Corollary 9.105.53, Remark 9.105.54).
