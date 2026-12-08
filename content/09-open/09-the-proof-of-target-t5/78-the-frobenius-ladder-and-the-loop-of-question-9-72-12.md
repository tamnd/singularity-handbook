---
title: "The Frobenius ladder of (O1-bi, disc) and the loop of Question 9.72.12"
nodes: []
sources: [Kuh10, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The Frobenius ladder of (O1-bi, disc) and the loop of Question 9.72.12

The statement (N2-disc) of Section 9.62 asks for M on (O1-bi, disc), the fields of (O) with bi-closed data on which a derivation $\partial_i$ is not continuous. Section 9.65 closed most routes to it. A field of (O) has no dense subfield of transcendence degree at most $m + 1$ (Corollary 9.65.7, part 1), so of the routes of Theorem 9.62.12, part 2, only Proposition 9.62.11 remains (Corollary 9.65.7, part 6). That route is a dense purely inseparable step $(P_i, t_i, F)$ with $P_i = K_0(t_1^p, t_2)$ or $P_i = K_0(t_1, t_2^p)$. Section 9.72 iterated it to the ladder fields $P_{i, n}$, and it gave a criterion (T) for one dense step (Theorem 9.72.10).

This section follows the ladder down from $F$ and asks what it gives. It also answers two parts of Question 9.72.12, the question on the improvement loop for (T).

One point governs the whole section. Theorem 9.72.10 concludes M of the top of a dense step from (T), and it has no hypothesis M of the base. So (T) at the top step $(P_i, t_i, F)$ already gives M($F$), with no ladder at all. The ladder can help only with a weaker, conditional form of (T): if the base has M, then (T) holds. We call this form (T|M). With it, M moves down the ladder from a rung that leaves (O) to $F$.

We prove five main facts.

1. Along the ladder the completion, the $p$-degree deficit $\delta \in \{1, 2\}$, the closures and bi-closedness do not change, and Frobenius keeps the deficit too (Proposition 9.78.2). On a rung, the derivation in the ladder direction is never continuous, and the other one is not continuous exactly when $\delta = 2$ (Proposition 9.78.3). Krasner approximability in the ladder direction moves up the ladder (Proposition 9.78.4). The rungs meet in a field that is not dense, and a datum of Theorem 9.4.6 for a rung never serves $F$ (Proposition 9.78.5).
2. (N2-disc) follows from (T) at the top step, condition (T-0). In each discontinuous direction a field of (O1-bi, disc) has either a rung outside (O) (EXIT) or all rungs in (O1-bi, disc) (STAY). (N2-disc) follows from (EXIT-all) together with (T|M) on the ladder or a positive answer to Question 3.45.16 (Theorem 9.78.6). On the fields whose ladder enters the Krasner class, M on (O1-K) ∩ (O1-bi) can replace (EXIT-all) (Corollary 9.78.7).
3. Part 1 of Question 9.72.12 is ambiguous. In Example 3.45.14 a run of the loop that always picks a certain state never stops (Proposition 9.78.8). So the answer is no if the question asks that every run stops. If it asks that some run stops, the question is (T) itself.
4. (T) holds for a dense step whose base is a rational function field over a dense subfield with M (Theorem 9.78.9). In particular (T) holds in Example 3.45.14, which answers part 3 of Question 9.72.12 with yes (Corollary 9.78.10).
5. The mechanism of fact 4 needs a dense subfield of transcendence degree $m + 1$. When (C) fails there is no such subfield, so the mechanism never occurs on the ladder of a field of (O) (Proposition 9.78.11).

Part C lists the routes that fail, each with its exact failing step, and the open questions.

The reductions may be vacuous. For $m = 2$ the class (O1-bi, disc) is empty exactly when (D3) holds (Corollary 9.65.7, part 5), and then (N2-disc) holds trivially. No field of (O1-bi, disc) is known.

The section does not prove (N2-disc), and it proves no case of M on (O).

### Setting

We use the setting and the notation of Sections 9.62 and 9.72. So $(x, t_1, t_2)$ are data of T5-R, $K_0 = k(x)$ with $x = (x_1, \dots, x_m)$ and $m \ge 2$, and $F = K_0(t_1, t_2)$. The field $k$ is algebraically closed, so it is perfect. We fix a big field $\mathbb{M}$ (Section 9.8). For $u \in \mathbb{M}$, $L_u$ is the closure of $K_0(u)$, and for a set $S \subseteq \mathbb{M}$, $\operatorname{cl}(S)$ is the closure of $K_0(S)^{ac}$. By Lemma 9.8.2, part 1, $\operatorname{cl}(S)$ is complete, so it is closed in $\mathbb{M}$. The derivations $\partial_1$ and $\partial_2$ are those of Section 9.11: $\partial_1$ is the derivation of $F$ over $k(x, t_2)$ with $\partial_1t_1 = 1$, and $\partial_2$ is the derivation of $F$ over $k(x, t_1)$ with $\partial_2t_2 = 1$. By Lemma 9.11.11, part 1, $\partial_1$ is not continuous if and only if $t_1 \in \hat F^p(x, t_2)$, and $\partial_2$ is not continuous if and only if $t_2 \in \hat F^p(x, t_1)$.

Completions and $p$-th powers. For a complete field $L \subseteq \mathbb{M}$ of rank one the field $L^p$ is complete (Section 9.62, Exercise 2). A finite dimensional vector space over $L^p$ inside $L$ is closed in $L$ (proof of Lemma 9.62.1, part 1). We use this for $L = \hat F$ and the field $\hat F^p(x)$, which is finite over $\hat F^p$. Since $k$ is perfect, $k = k^p \subseteq \hat F^p$. The elements $x_1, \dots, x_m$ are $p$-independent in $\hat F$ (Lemma 9.8.19), so $[\hat F^p(x) : \hat F^p] = p^m$ and $[\hat F : \hat F^p] \ge p^m$.

Dense steps and the criterion (T). A *dense step* $(E, z, G)$ is as in Section 9.72: $G$ is a valued function field of rank one over $k$, $E \subseteq G$ is dense in $G$, $G = E(z)$, $z^p \in E$ and $z \notin E$. Taylor centers $(\mu, c)$, the element $a_t$, the set $\Sigma_E$ and properties (i) and (ii) are those of Lemma 9.72.9 and Theorem 9.72.10. States, monomials and the rules (U), (C) and (D) are those of Definition 3.45.2, and M is Definition 3.45.3. In Part B the field $k$ is any field of characteristic $p$, unless a statement says otherwise.

Krasner approximants. For a subfield $L \subseteq \mathbb{M}$ and an element $a \in \mathbb{M}$ that is separable algebraic over $L$, $\kappa_L(a)$ is the largest value $\nu(a - \sigma a)$ over the $L$-conjugates $\sigma a \ne a$ of $a$, and $\kappa_L(a) = -\infty$ if $a \in L$ (Section 9.11). An element $t \in \mathbb{M}$ is *Krasner approximable over $L$* if there are $a_n \in \mathbb{M}$, separable algebraic over $L$, with $\nu(t - a_n) \to \infty$ and $\nu(t - a_n) > \kappa_L(a_n)$ for each $n$ (Section 9.11, before Proposition 9.11.14).

The classes. We use (O) (Definition 9.10.15), bi-closed data and (O1-bi) (Section 9.46), (O1-bi, cont), (O1-bi, disc), (N2-disc) and (D3) (Section 9.62), and (O1-K) (Section 9.11, described by Theorem 9.58.6). *The swap* is the exchange of $t_1$ and $t_2$. It keeps (O) (Theorem 9.11.17), bi-closed data and the $p$-degree of $\hat F$. For bi-closed data, $\tau(F) = 1$ (Proposition 9.62.8, part 1), and $t_i$ is transcendental over $L_{t_{3-i}}$ for $i = 1, 2$ (Proposition 9.62.8, part 2).

### Part A. The Frobenius ladder

On a field of (O) with $\partial_i$ not continuous, Section 9.72 built a tower of dense steps that ends at $F$. We first fix names for the tower and for the conditions that can move M along it. Then we show what stays the same along the tower, and we prove the reduction.

**Definition 9.78.1 (the deficit, the ladder and the conditions on it).**

1. Let $G \subseteq \mathbb{M}$ be a valued function field of rank one over $k$ with $\operatorname{trdeg}_kG = m + 2$, and let $\hat G$ be its closure. The *deficit* of $G$ is
$$\delta(G) = m + 2 - \log_p[\hat G : \hat G^p].$$
By Lemma 9.62.1, part 1, $[\hat G : \hat G^p] \le p^{m+2}$, so $\delta(G) \ge 0$. For a field of the data of T5-R, $\delta(F) = 0$ means full $p$-degree.
2. For $i \in \{1, 2\}$ and $n \ge 0$, the *ladder fields* are $P_{1, n} = K_0(t_1^{p^n}, t_2)$ and $P_{2, n} = K_0(t_1, t_2^{p^n})$, as in Section 9.72. So $P_{i, 0} = F$ and $P_{i, 1} = P_i$. For $n \ge 1$ we call $P_{i, n}$ a *rung*, and we give it the data $(x, t_1^{p^n}, t_2)$ for $i = 1$ and $(x, t_1, t_2^{p^n})$ for $i = 2$. For $j \ge 0$ the *ladder step* is the triple $S_{i, j} = (P_{i, j+1}, t_i^{p^j}, P_{i, j})$.
3. Let $S = (E, z, G)$ be a dense step. *(T) at $S$* is the condition (T) of Theorem 9.72.10 for $S$. *(T|M) at $S$* is the statement: if M($E$) holds, then (T) holds at $S$. *(Y) at $S$* is the statement: if M($E$) holds, then M($G$) holds. This is Question 3.45.16 for the one step $S$. *YES* is a positive answer to Question 3.45.16, that is, (Y) at every dense step.
4. *(T-0)* is the statement: for each field $F$ of (O1-bi, disc) there is an $i$ with $\partial_i$ not continuous such that (T) holds at $S_{i, 0} = (P_i, t_i, F)$.
5. *(T|M-lad)* is the statement: for each field $F$ of (O1-bi, disc), each $i$ with $\partial_i$ not continuous and each $j \ge 0$, (T|M) holds at $S_{i, j}$.
6. Let $F$ lie in (O), and let $\partial_i$ be not continuous. *EXIT($F$, $i$)* holds if some rung $P_{i, n}$ with $n \ge 1$ does not lie in (O) for its data. *STAY($F$, $i$)* holds if every rung $P_{i, n}$ with $n \ge 1$ lies in (O) for its data. *(EXIT-all)* is the statement: for each field $F$ of (O1-bi, disc), EXIT($F$, $i$) holds for some $i$ with $\partial_i$ not continuous.
7. $\mathcal K_1$ is the set of the fields of the data of T5-R such that $t_1$ is Krasner approximable over $L_{t_2}$ and transcendental over $L_{t_2}$. $\mathcal K_2$ is the same set with $t_1$ and $t_2$ exchanged. So $\mathcal K_1$ is the Krasner class of Definition 9.69.1, part 1, which Section 9.69 writes as $\mathcal K_i$ with no index for the order. Here the index $i \in \{1, 2\}$ is the direction of the ladder. *(N2-K)* is the statement of Definition 9.69.1, part 5: M holds for each field of (O1-K) ∩ (O1-bi).

Status: a definition of this project from the n2disc research notes, with the conditional forms (T|M), (T-0) and (T|M-lad) that the referee report on them asks for. The notation (Y) at $S$ is ours. Not in Lean.

The conditions of part 3 are ordered. (T) at $S$ implies (T|M) at $S$. By Theorem 9.72.10, (T|M) at $S$ implies (Y) at $S$: if M($E$) holds, then (T) holds, and then M($G$) holds. YES implies (Y) at $S$. Given M($E$), Theorem 9.72.10 also says that each Taylor center has a state with property (i), so (T) at $S$ means that for each $Z$ some Taylor center has a state with property (i) at which (ii) holds.

The set $\mathcal K_1 \cap$ (O) is (O1-K). Indeed Theorem 9.58.6 says that a field of the data of T5-R lies in (O1-K) if and only if it satisfies its condition (i), which defines $\mathcal K_1$, lies in cell 4 and has no datum of Theorem 9.4.6. Under (i) alone, (C) fails, by the same theorem. So for a field of $\mathcal K_1$, membership in (O) (Definition 9.10.15) is membership in (O1-K). This is also the argument of Theorem 9.69.8, part 4. After the swap, $\mathcal K_2 \cap$ (O) is (O1-K) too. M is a property of the valued field $F$ and does not depend on the order of the generators, and bi-closed data stay bi-closed under the swap. So (N2-K) gives M on $\mathcal K_i \cap$ (O1-bi) for $i = 1$ and $i = 2$.

The first proposition shows what the ladder and the Frobenius map keep.

**Proposition 9.78.2 (invariants).** Let $F$ be a field of the data of T5-R on which $\partial_1$ or $\partial_2$ is not continuous.

1. $\delta(F) \in \{1, 2\}$. Also, $\delta(F) = 2$ if and only if $t_1, t_2 \in \hat F^p(x)$, if and only if the field $P_{12} = K_0(t_1^p, t_2^p)$ is dense in $F$.
2. Let $F$ lie in (O), let $\partial_i$ be not continuous, and let $n \ge 1$. Then the rung $P_{i, n}$ has $\hat P_{i, n} = \hat F$ and $\delta(P_{i, n}) = \delta(F)$, $\operatorname{cl}(t_i^{p^n}) = \operatorname{cl}(t_i)$, and $\tau(P_{i, n}) = 1$ for its data. Its data are bi-closed if and only if the data of $F$ are bi-closed.
3. The map $\varphi(y) = y^p$ is an isomorphism of fields from $F$ onto $F^p$, with $\nu(\varphi(y)) = p\nu(y)$. The closure of $F^p$ is $\hat F^p$, and $\delta(F^p) = \delta(F)$. Also M($F$) holds if and only if M($F^p$) holds (Proposition 9.72.7, part 1).

Status: a result of this project from the n2disc research notes, checked by the referee report on them. The proof of "$\delta = 2$ implies $P_{12}$ dense" is the shorter proof of the report. Not in Lean.

*Proof.* (1) By Lemma 9.11.11, part 2, $[\hat F : \hat F^p] < p^{m+2}$, so $[\hat F : \hat F^p] \le p^{m+1}$ and $\delta(F) \ge 1$. By the Setting, $[\hat F : \hat F^p] \ge p^m$, so $\delta(F) \le 2$. By Theorem 9.12.2, part 4, $\delta(F) = 2$ if and only if $t_1, t_2 \in \hat F^p(x)$.

The field $F^p = k(x^p, t_1^p, t_2^p)$ is dense in $\hat F^p$: for $b \in \hat F$ and a real number $\Lambda$, take $y \in F$ with $\nu(b - y) > \Lambda/p$; then $\nu(b^p - y^p) = p\nu(b - y) > \Lambda$. Also $\hat F^p$ is complete, so it is the closure of $F^p$. Now let $\delta(F) = 2$. The closure of $P_{12}$ is a field. It contains $F^p \subseteq P_{12}$, hence $\hat F^p$, and it contains $x$. So it contains $\hat F^p(x)$, which contains $t_1$ and $t_2$. So it contains $F$, and $P_{12}$ is dense in $F$. Conversely, let $P_{12}$ be dense in $F$. The field $P_{12}$ lies in $\hat F^p(x)$, and this field is closed by the Setting. So $F$ lies in $\hat F^p(x)$, and $t_1, t_2 \in \hat F^p(x)$.

(2) By Proposition 9.72.13, part 1, $(x, t_1^{p^n}, t_2)$ or $(x, t_1, t_2^{p^n})$ are data of T5-R for $P_{i, n}$. By Proposition 9.72.13, part 2(a), $\hat P_{i, n} = \hat F$. Both fields have transcendence degree $m + 2$ over $k$, so $\delta(P_{i, n}) = \delta(F)$. Since $K_0(t^{p^n})^{ac} = K_0(t)^{ac}$, we have $\operatorname{cl}(t_i^{p^n}) = \operatorname{cl}(t_i)$. Put $j = 3 - i$. The data of $P_{i, n}$ are bi-closed if and only if $P_{i, n} \subseteq \operatorname{cl}(t_i) \cap \operatorname{cl}(t_j)$. If $F$ lies in this set, so does its subfield $P_{i, n}$. Conversely, the set $\operatorname{cl}(t_i) \cap \operatorname{cl}(t_j)$ is closed, so if it contains $P_{i, n}$, it contains its closure, and so $F$. This is Exercise 7 of Section 9.72. Finally $[\hat P_{i, n} : \hat P_{i, n}^p] = [\hat F : \hat F^p] \le p^{m+1}$, so $\tau(P_{i, n}) = 1$ by Theorem 9.12.2, part 3, applied to $P_{i, n}$.

(3) In characteristic $p$ the map $\varphi$ is a homomorphism of rings. It is injective, and its image is $F^p$. The valuation of $F^p$ is the restriction of $\nu$, and $\nu(y^p) = p\nu(y)$. The closure of $F^p$ is $\hat F^p$, as in the proof of part 1. The map $b \mapsto b^p$ is an isomorphism of fields from $\hat F$ onto $\hat F^p$, and it maps $\hat F^p$ onto $\hat F^{p^2}$. So $[\hat F^p : \hat F^{p^2}] = [\hat F : \hat F^p]$. The field $F^p$ has transcendence degree $m + 2$ over $k$, so $\delta(F^p) = \delta(F)$. $\square$

So the deficit is an invariant of the whole ladder and of the Frobenius orbit. Part C uses this to close an induction on the deficit.

On a rung the two derivations behave in a fixed way. We write the case $i = 2$; the case $i = 1$ is the same after the swap.

**Proposition 9.78.3 (the derivations of a rung).**

1. Let $F$ lie in (O), let $\partial_2$ be not continuous, and let $n \ge 1$. Give $P_{2, n}$ its data $(x, t_1, t_2^{p^n})$, and let $\partial'_1$ and $\partial'_2$ be its derivations, with $\partial'_1t_1 = 1$ over $k(x, t_2^{p^n})$ and $\partial'_2t_2^{p^n} = 1$ over $k(x, t_1)$. Then $\partial'_2$ is not continuous.
2. In part 1, $\partial'_1$ is not continuous if and only if $t_1 \in \hat F^p(x)$, if and only if $\delta(F) = 2$.
3. Let $F$ be a field of the data of T5-R with $\delta(F) = 1$. Then $\partial_1$ and $\partial_2$ are both not continuous if and only if $t_1 \notin \hat F^p(x)$ and $t_2 \notin \hat F^p(x)$.

The same holds with $t_1$ and $t_2$ exchanged.

Status: parts 1 and 2 are a result of this project from the n2disc research notes, checked by the referee report on them. Part 3 is from the report. Not in Lean.

*Proof.* (1) By Proposition 9.72.13, part 1, the data of $P_{2, n}$ are data of T5-R, and $\hat P_{2, n} = \hat F$ by part 2(a) of that proposition. Since $n \ge 1$, $t_2^{p^n} \in \hat F^p \subseteq \hat F^p(x, t_1)$. Lemma 9.11.11, part 1, applied to $P_{2, n}$, says that $\partial'_2$ is not continuous.

(2) By Lemma 9.11.11, part 1, applied to $P_{2, n}$, $\partial'_1$ is continuous if and only if $t_1 \notin \hat F^p(x, t_2^{p^n})$. Since $t_2^{p^n} \in \hat F^p$, this field is $\hat F^p(x)$. Let $t_1 \in \hat F^p(x)$. Since $\partial_2$ is not continuous, $t_2 \in \hat F^p(x, t_1) = \hat F^p(x)$, and $\delta(F) = 2$ by Theorem 9.12.2, part 4. Conversely, $\delta(F) = 2$ gives $t_1 \in \hat F^p(x)$ by the same theorem.

(3) The field $\hat F^p(x, t_1, t_2)$ is closed by the Setting, and it contains $F$, so it is $\hat F$. With $\delta(F) = 1$ we have $[\hat F : \hat F^p] = p^{m+1}$, so $[\hat F : \hat F^p(x)] = p$. Let $t_1, t_2 \notin \hat F^p(x)$. Then $\hat F^p(x, t_1)$ has degree at least $p$ over $\hat F^p(x)$, so it is $\hat F$, and $t_2 \in \hat F^p(x, t_1)$. In the same way $t_1 \in \hat F^p(x, t_2)$. By Lemma 9.11.11, part 1, neither derivation is continuous. Conversely, let both derivations be not continuous, and suppose that $t_1 \in \hat F^p(x)$. Then $t_2 \in \hat F^p(x, t_1) = \hat F^p(x)$, and $\delta(F) = 2$ by Theorem 9.12.2, part 4. This is a contradiction. So $t_1 \notin \hat F^p(x)$, and in the same way $t_2 \notin \hat F^p(x)$. $\square$

So on a field of (O) with $\delta = 1$, each rung has exactly one discontinuous derivation, the one in the ladder direction. With $\delta = 2$, every rung of both ladders has both derivations discontinuous. The claim for rungs needs $n \ge 1$. On $F$ itself part 3 shows that both derivations can be discontinuous with $\delta = 1$. So the discontinuity of both derivations of $F$ does not imply $\delta(F) = 2$. Theorem 9.12.2, part 5, excludes this only when $F \not\subseteq \operatorname{cl}(t_1)$, and it does not apply to bi-closed data.

Krasner approximability in the ladder direction moves up the ladder, because $p$-th powers keep the inequality of Krasner's lemma.

**Proposition 9.78.4 (the Krasner tail).** Let $L \subseteq \mathbb{M}$ be a subfield, and let $t \in \mathbb{M}$.

1. Let $a \in \mathbb{M}$ be separable algebraic over $L$. Then $a^p$ is separable algebraic over $L$, $L(a^p) = L(a)$, and $\kappa_L(a^p) = p\,\kappa_L(a)$.
2. If $t$ is Krasner approximable over $L$, then $t^p$ is Krasner approximable over $L$.
3. Let $F$ be a field of the data of T5-R, let $i \in \{1, 2\}$, and put $L = L_{t_{3-i}}$. The set $N_i(F)$ of the $n \ge 0$ such that $t_i^{p^n}$ is Krasner approximable over $L$ is empty or of the form $\{n : n \ge n_0\}$. If $F$ lies in (O1-bi) and $n \in N_i(F)$, then $P_{i, n}$ lies in $\mathcal K_i$ for its data.

Status: a result of this project from the n2disc research notes, checked by the referee report on them. Parts 1 and 2 are in the proof of Theorem 9.69.8, part 1, and for $i = 1$ and $n_0 = 0$ part 3 is that statement. We repeat the short proof, because part 3 also covers $n_0 \ge 1$ and the case $i = 2$. Not in Lean.

*Proof.* (1) The element $a$ is separable over $L(a^p)$, because it is separable over $L$. It is purely inseparable over $L(a^p)$, because its $p$-th power lies there. So $a \in L(a^p)$, and $L(a^p) = L(a)$ is separable over $L$. Each $L$-embedding $\sigma$ of $L(a)$ into $\mathbb{M}$ maps $a^p$ to $(\sigma a)^p$. The map $b \mapsto b^p$ is injective, so $\sigma(a^p) \ne a^p$ if and only if $\sigma a \ne a$, and $\nu((\sigma a)^p - a^p) = \nu((\sigma a - a)^p) = p\,\nu(\sigma a - a)$. The maximum over the conjugates gives $\kappa_L(a^p) = p\,\kappa_L(a)$. If $a \in L$, both sides are $-\infty$.

(2) Let $a_n$ be as in the definition, for $t$. By part 1, $a_n^p$ is separable algebraic over $L$. Also $\nu(t^p - a_n^p) = p\,\nu(t - a_n) \to \infty$, and $p\,\nu(t - a_n) > p\,\kappa_L(a_n) = \kappa_L(a_n^p)$.

(3) By part 2, $n \in N_i(F)$ implies $n + 1 \in N_i(F)$. So $N_i(F)$ is empty or contains every integer above its least element $n_0$. Let $F$ lie in (O1-bi). By Proposition 9.62.8, part 2, $t_i$ is transcendental over $L$, so $t_i^{p^n}$ is transcendental over $L$. The rung $P_{i, n}$ has the generator $t_i^{p^n}$ in place of $t_i$ and the same $t_{3-i}$, so the base field $L$ is the same. So $P_{i, n}$ lies in $\mathcal K_i$ for its data when $n \in N_i(F)$. For $n = 0$ this says that $F$ lies in $\mathcal K_i$. $\square$

The converse fails as an argument. Remark 9.78.12, item 6, gives the exact failing step.

Next we look at the ladder from below. The rungs decrease, and one may hope for a limit field, or for data that move from a rung to $F$. Neither exists.

**Proposition 9.78.5 (the ladder from below).** Let $F$ lie in (O1-bi), let $i \in \{1, 2\}$, and put $B = K_0(t_{3-i})$.

1. $\bigcap_{n \ge 0}P_{i, n} = B$, and $B$ is not dense in $F$.
2. Let $\partial_i$ be not continuous, let $n \ge 1$, and put $P = P_{i, n}$. Let $(B', \eta)$ be a datum of Theorem 9.4.6 for $P$: $k \subseteq B' \subseteq P$, $\eta \in P^h$, $P \subseteq h(B'(\eta))$, M($B'(\eta)$) and $\operatorname{dist}(\eta, B'^{ac}) < \infty$. Then $F \not\subseteq h(B'(\eta))$. So $(B', \eta)$ is not a datum of Theorem 9.4.6 for $F$.

Status: a result of this project from the n2disc research notes, checked by the referee report on them. Part 2 has no density hypothesis, as the report allows. Not in Lean.

*Proof.* (1) Put $T = t_i$. It is transcendental over $B$, and $P_{i, n} = B(T^{p^n})$. Let $f \in \bigcap_nB(T^{p^n})$, and let $f \ne 0$. Write $f = P/Q$ with $P, Q \in B[T]$ coprime and $Q$ monic. This reduced form is unique. Fix $n$. Since $f \in B(T^{p^n})$, we can write $f = P_n(T^{p^n})/Q_n(T^{p^n})$ with $P_n, Q_n \in B[Y]$ coprime and $Q_n$ monic. The ring $B[Y]$ is a principal ideal domain, so there is an identity $AP_n + CQ_n = 1$ in $B[Y]$. Put $Y = T^{p^n}$. This gives an identity of the same form in $B[T]$, so $P_n(T^{p^n})$ and $Q_n(T^{p^n})$ are coprime, and $Q_n(T^{p^n})$ is monic. By uniqueness, $P = P_n(T^{p^n})$ and $Q = Q_n(T^{p^n})$. So the degrees of $P$ and $Q$ are divisible by $p^n$. This holds for each $n$, so $P$ and $Q$ are constants, and $f \in B$. The inclusion $B \subseteq P_{i, n}$ is clear.

The closure of $B$ is $L_{t_{3-i}}$. By Proposition 9.62.8, part 2, $t_i$ is transcendental over $L_{t_{3-i}}$, so $t_i$ is not in the closure of $B$, and $B$ is not dense in $F$. A second proof: $B$ has transcendence degree $m + 1$ over $k$, and (C) fails for $F$, so Corollary 9.65.7, part 1, excludes the density.

(2) We have $B' \subseteq P$ and $\eta \in P^h$, so $B'(\eta) \subseteq P^h$. The henselization $h(B'(\eta))$ is the smallest henselian field in $\mathbb{M}$ that contains $B'(\eta)$, so $h(B'(\eta)) \subseteq P^h$. By Proposition 9.72.13, part 2(b), $F \not\subseteq P^h$; Remark 9.65.12 records this too. So $F \not\subseteq h(B'(\eta))$. $\square$

Part 1 rules out a limit along the ladder: the rungs do not decrease to a dense field of transcendence degree $m + 1$. Part 2 says that M on a rung reaches $F$ only through the dense steps of the ladder, never through the route of Theorem 9.4.6.

Now the reduction. Part 0 below is the point of this section: (T) at one step gives M of its top, whatever the base.

**Theorem 9.78.6 (EXIT and STAY).** Let $F$ lie in (O1-bi, disc).

0. Let $\partial_i$ be not continuous. If (T) holds at $S_{i, 0} = (P_i, t_i, F)$, then M($F$) holds. So (T-0) implies (N2-disc).
1. Let $\partial_i$ be not continuous. Then exactly one of EXIT($F$, $i$) and STAY($F$, $i$) holds.
   - (a) Let EXIT($F$, $i$) hold, and let $n \ge 1$ be the least index with $P_{i, n}$ not in (O). Then M($P_{i, n}$) holds. If (T|M) or (Y) holds at each step $S_{i, j}$ with $j < n$, then M($F$) holds. In particular YES gives M($F$).
   - (b) Let STAY($F$, $i$) hold. Then each rung $P_{i, n}$ with $n \ge 1$ lies in (O1-bi, disc) for its data, with $\hat P_{i, n} = \hat F$, $\delta(P_{i, n}) = \delta(F)$ and the same closures $\operatorname{cl}(t_1)$ and $\operatorname{cl}(t_2)$. If $n \ge 1$, M($P_{i, n}$) holds and (T|M) or (Y) holds at each step $S_{i, j}$ with $j < n$, then M($F$) holds.
2. (N2-disc) follows from (EXIT-all) together with (T|M-lad). It also follows from (EXIT-all) together with YES.
3. Assume (T|M-lad) or YES. Then (N2-disc) holds if and only if M holds on each field $F$ of (O1-bi, disc) for which STAY($F$, $i$) holds for every $i$ with $\partial_i$ not continuous.

Status: a result of this project from the n2disc research notes, checked by the referee report on them, in the form of its repair: part 0 is added, and parts 1 to 3 use (T|M) in place of (T). Not in Lean.

*Proof.* (0) By Proposition 9.72.13, part 2(c), with $n = 1$, $S_{i, 0}$ is a dense step. Theorem 9.72.10 gives M($F$) from (T) at $S_{i, 0}$. It has no hypothesis on the base $P_i$.

(1) By definition STAY($F$, $i$) is the negation of EXIT($F$, $i$). (a) By Proposition 9.72.13, part 1, M($P_{i, n}$) holds. We show M($P_{i, j}$) for $j = n - 1, \dots, 0$ by descending induction. By Proposition 9.72.13, part 2(c), $S_{i, j}$ is a dense step with base $P_{i, j+1}$ and top $P_{i, j}$, and M($P_{i, j+1}$) holds by induction. If (T|M) holds at $S_{i, j}$, then M($P_{i, j+1}$) and (T|M) give (T) at $S_{i, j}$, and Theorem 9.72.10 gives M($P_{i, j}$). If (Y) holds at $S_{i, j}$, then M($P_{i, j+1}$) gives M($P_{i, j}$) directly. YES gives (Y) at every step. At $j = 0$ we get M($F$). (b) Each rung lies in (O), and the data of $F$ are bi-closed, so it lies in (O1-bi, disc) by Proposition 9.72.13, part 2(d). The equalities are Proposition 9.78.2, part 2. The induction is the same as in (a), starting from M($P_{i, n}$).

(2) Let $F$ lie in (O1-bi, disc). By (EXIT-all), EXIT($F$, $i$) holds for some $i$ with $\partial_i$ not continuous. (T|M-lad) gives (T|M) at each step $S_{i, j}$, and YES gives (Y) there. Part 1(a) gives M($F$).

(3) Let $F$ lie in (O1-bi, disc). If EXIT($F$, $i$) holds for some $i$ with $\partial_i$ not continuous, part 1(a) gives M($F$) under either hypothesis. The other fields of (O1-bi, disc) are those with STAY($F$, $i$) for every such $i$. $\square$

The theorem has to use (T|M) and not (T). Theorem 9.72.10 needs no M at the base, so (T) at every step $S_{i, j}$ implies (T-0), and with (T) in place of (T|M) the ladder plays no role. With (T|M) the induction of part 1 does use M($P_{i, j+1}$). We know no implication in either direction between (T-0) and the pair (EXIT-all), (T|M-lad). By the remark after Definition 9.78.1, each (T|M) in the theorem can be replaced by (Y), which is weaker.

In the STAY case the problem repeats itself. Each rung is again a field of (O1-bi, disc), with the same $\hat F$ and $\delta$, and by Proposition 9.78.3 a rung of a field with $\delta = 1$ again has a discontinuous derivation only in the ladder direction. So "M($P_{i, n}$) and (T|M) at $n$ steps give M($F$)" is a statement of the same kind as M($F$). By Proposition 9.78.5 nothing is gained in the limit.

The Krasner class gives a second entry into the ladder. Here M on (O1-K) ∩ (O1-bi) replaces the exit from (O).

**Corollary 9.78.7 (the Krasner entry).** Let $F$ lie in (O1-bi, disc), let $\partial_i$ be not continuous, and let $t_i^{p^{n_0}}$ be Krasner approximable over $L_{t_{3-i}}$ for some $n_0 \ge 0$. Assume (N2-K), and assume that (T|M) or (Y) holds at each step $S_{i, j}$ with $j < n_0$. Then M($F$) holds. For $n_0 = 0$, (N2-K) alone gives M($F$). In every case (T) at $S_{i, 0}$ alone gives M($F$) without (N2-K) (Theorem 9.78.6, part 0).

Status: a result of this project from the n2disc research notes, checked by the referee report on them, in the form of its repair: (T|M) in place of (T). Not in Lean.

*Proof.* Put $P = P_{i, n_0}$, with $P = F$ for $n_0 = 0$. By Proposition 9.78.4, part 3, $P$ lies in $\mathcal K_i$ for its data. If $n_0 \ge 1$ and $P$ does not lie in (O), then M($P$) holds by Proposition 9.72.13, part 1. Otherwise $P$ lies in $\mathcal K_i \cap$ (O). Its data are bi-closed, by Proposition 9.78.2, part 2, for $n_0 \ge 1$. By the remark after Definition 9.78.1, $P$ lies in (O1-K) ∩ (O1-bi), after the swap if $i = 2$, and (N2-K) gives M($P$). The steps $S_{i, j}$ with $j < n_0$ then give M($F$), by the induction of Theorem 9.78.6, part 1(a). $\square$

By Proposition 9.69.2, part 3, (O1-K) ∩ (O1-bi) lies in (O1-bi, disc), so (N2-disc) implies (N2-K), and the corollary is a converse on part of (O1-bi, disc). Corollary 9.69.9, part 3, reduces (N2-K) itself along the ladder under a positive answer to Question 3.45.16.

So (N2-disc) splits into three parts, each in one discontinuous direction $i$:

- the fields with EXIT($F$, $i$), which reduce to (T|M-lad) or YES;
- the fields with STAY($F$, $i$) whose ladder enters $\mathcal K_i$, which reduce to (N2-K) together with (T|M-lad) or YES;
- the fields with STAY($F$, $i$) whose ladder never enters $\mathcal K_i$. We call this the W-ladder part. It has no reduction beyond (T-0), which is the criterion of Theorem 9.72.10 at the field itself.

(T-0) covers all three parts.

### Part B. The loop of Question 9.72.12

Question 9.72.12, part 1, describes a loop. Start with a Taylor center, take a state with property (i) by M($E$), and test (ii). If $\gamma \equiv 0 \pmod p$, improve the center by Proposition 9.72.11, part 3, and repeat. The question asks whether "this loop stops, for each $Z$, at a state where (ii) holds". The loop makes free choices: the first center and the state at each round. So the question has two readings. In the *universal reading* every run stops. In the *existential reading* some run stops. We show that the universal reading has answer no, already in Example 3.45.14. In this part $k$ is any field of characteristic $p$, unless a statement says otherwise.

**Proposition 9.78.8 (a run that never stops).** Let $k$ be perfect, and let $(E, z, G) = (k(u, w^p), w, k(u, w))$ be the dense step of Example 3.45.14. Let $Z$ be as in Theorem 9.72.10, and let $(\mu, c)$ be a Taylor center for $Z$. Then $E$ has a state $(R, \{u\})$ with property (i) of Theorem 9.72.10, and (ii) fails at it. So the loop of Question 9.72.12, part 1, has a run that never stops, and part 1 of that question has answer no in its universal reading.

Status: a result of this project from the n2disc research notes, checked by the referee report on them, with its repair: the answer no is for the universal reading. Not in Lean.

*Proof.* The step is dense by Example 3.45.14, parts 1 and 2. We have $E \subseteq k((u))$, the value group of $E$ and of $G$ is $\mathbb{Z}$, and $\nu(u) = 1$. Put $\Sigma = \Sigma_E \cup \{a_t\}$. Then $1 \in \Sigma_E$, because $1 \in Z$. Put
$$\Sigma' = \Sigma \cup \{u\} \cup \{\sigma/u^{\nu(\sigma)} : \sigma \in \Sigma\}.$$
Each $\nu(\sigma)$ is an integer, so $\Sigma'$ is a finite subset of $E^\times$.

M($E$) holds (Example 3.45.14, part 5). Apply it to any state of $E$ and to $\Sigma'$. This gives a state $(R, D)$ of $E$ in which $\Sigma'$ consists of monomials and is totally ordered by divisibility.

The element $u$ is a unit times one parameter. The elements $u$ and $1$ of $\Sigma'$ are comparable and $\nu(u) > 0$, so $u \in R$ by rule (C). Extend $D$ to a regular system of parameters $s_1, \dots, s_d$ of $R$. Since $u$ is a monomial, $u = vs^\beta$ with $v \in R^\times$ and $\beta$ supported on $D$. As in Step 0 of the proof of Theorem 9.72.10, $R$ is a UFD and the $s_j$ are pairwise non-associate primes [Mat, Theorems 14.2 and 20.3]. Since $u \in R$, this gives $\beta \ge 0$. Each $s_j$ lies in the maximal ideal of $R$, and $\nu$ dominates $R$, so $\nu(s_j)$ is a positive integer. Then $1 = \nu(u) = \sum_j\beta_j\nu(s_j)$. So exactly one $\beta_j$ is $1$, with $\nu(s_j) = 1$, and the others are $0$. Hence $u = vs_j$. Replacing $s_j$ by the associate element $u$ gives another regular system of parameters, so $(R, \{u\})$ is a state of $E$ (Definition 3.45.2, part 2).

Property (i) at $(R, \{u\})$. Let $\sigma \in \Sigma$, and put $q = \sigma/u^{\nu(\sigma)} \in \Sigma'$. Then $q$ is comparable with $1$ and $\nu(q) = 0$. By rule (C), $q \in R$, and by rule (U), $q$ is a unit. So $\sigma = qu^{\nu(\sigma)}$ is a monomial of $(R, \{u\})$. For $\sigma, \sigma' \in \Sigma$ we have $\sigma'/\sigma = (q'/q)\,u^{\nu(\sigma') - \nu(\sigma)}$, so $\sigma \mid \sigma'$ in $R$ when $\nu(\sigma) \le \nu(\sigma')$. So $\Sigma$ is totally ordered by divisibility in $R$.

(ii) fails. Here $D_E = \{u\}$ and $r = 1$, and $a_t = v'u^\gamma$ with $v' \in R^\times$ and $\gamma = \nu(a_t)$. By Lemma 9.72.9, $\nu(a_t) = p\nu(t)$ with $t \in G$, and $\nu(t) \in \mathbb{Z}$. So $\gamma \equiv 0 \pmod p$, while (ii) asks for $\gamma \equiv 1 \pmod p$. This is the computation of Proposition 9.72.11, part 5. The new point is that a state of this kind with property (i) exists for every Taylor center.

The run continues. The residue field of $R$ lies between $k$ and the residue field $k$ of $E$, so it is $k$, which is perfect. Proposition 9.72.11, part 3, gives $c_1 \in E$ with $\nu(z - c_1) > \nu(z - c)$. In the proof of Lemma 3.45.9, which is the proof of Lemma 9.72.9, the element $\mu$ is chosen first, and then every $c$ with $\nu(z - c) > \Lambda$ is a Taylor center for $\mu$ and $Z$, where $\Lambda$ depends on $\mu$, $Z$ and $z$. Take the first center with $\nu(z - c) > \Lambda$ in this way. Then every improved center is again a Taylor center for the same $\mu$. At every round pick the state $(R, \{u\})$ above. The loop is defined at every round, and (ii) never holds. $\square$

Other choices stop the loop at once. Let the first center lie in $k(u)$, with $\nu(w - c)$ above the thresholds of Step 5 of the proof of Theorem 9.78.9 below, and choose the state of Corollary 9.78.10. Then (ii) holds at the first round. So the universal reading of Question 9.72.12, part 1, has answer no, and its existential reading is (T) itself: for each $Z$, some Taylor center and some state have properties (i) and (ii). Theorem 9.72.10 never needs a fixed run to stop.

The next theorem gives a source of (T). The base of the step must be a rational function field over a dense subfield with M.

**Theorem 9.78.9 ((T) over a dense transcendental base).** Let $(E, z, G)$ be a dense step over a field $k$ of characteristic $p$. Put $a = z^p$. Let $E_1$ be a field with $k \subseteq E_1 \subseteq E$ such that:

- $a$ is transcendental over $E_1$, and $E = E_1(a)$;
- $z$ lies in the closure of $E_1$: for each real number $\Lambda$ there is $c \in E_1$ with $\nu(z - c) > \Lambda$;
- M($E_1$) holds.

Then (T) holds at $(E, z, G)$. More precisely, for each $Z$ as in Theorem 9.72.10 there are a Taylor center $(\mu, c)$ with $\mu, c \in E_1$, an element $\pi \in E_1^\times$ and a state $(R_1, D_1)$ of $E_1$ with the following property. Put
$$s = \frac{a - c^p}{(\mu\pi)^p} = \frac{a_t}{\pi^p}.$$
Then $R_E = R_1[s]_{(\mathfrak{m}_1, s)}$, with $D_E = D_1 \cup \{s\}$, is a state of $E$ with properties (i) and (ii), and $a_t = \pi^ps$ has an exponent $\gamma \equiv e_s \pmod p$, where $e_s$ is the unit vector of $s$.

Status: a result of this project from the n2disc research notes, checked by the referee report on them, with its repair: no hypothesis on $k$. Not in Lean.

*Proof.* Fix $Z$. Recall that $g^{[j]}$ is the $j$-th Hasse derivative of $g$. We write $\ell(H) = \min(0, \nu(H(a, z)))$ for a polynomial $H$ in two variables, with $\nu(0) = \infty$.

Step 1: a form of $\Sigma_E$ in two variables. The field $E = E_1(a)$ is a rational function field over $E_1$. Choose $B \in E_1[X] \setminus \{0\}$ and $A_{g, l} \in E_1[X]$ with $g(Y) = \sum_l(A_{g, l}(a)/B(a))Y^l$ for each $g \in Z$, with one $B$ for all $g$. For $0 \le j < p$ put
$$H_{g, j}(X, Y) = \sum_l\binom{l}{j}A_{g, l}(X)\,Y^{l-j} \in E_1[X, Y].$$
Then $g^{[j]}(y) = H_{g, j}(a, y)/B(a)$ for each $y \in G$. If $g^{[j]} \ne 0$, then $g^{[j]}(z) \ne 0$, because $\deg g^{[j]} < p = [G : E]$ (Lemma 9.72.1, part 1). So $V_{g, j} = \nu(H_{g, j}(a, z))$ is a real number.

Step 2: continuity. Let $H \in E_1[X, Y]$. By the Taylor formula,
$$H(c^p, c) - H(a, z) = \sum_{(k', l) \ne (0, 0)}H^{[k', l]}(a, z)\,(c^p - a)^{k'}(c - z)^l,$$
and $\nu(c^p - a) = p\,\nu(c - z)$. The sum is finite. So for each real $\beta$ there is a threshold $\theta(H, \beta)$ such that $\nu(z - c) > \theta(H, \beta)$ implies $\nu(H(c^p, c) - H(a, z)) > \beta$. For such $c$: if $H(a, z) \ne 0$ and $\beta \ge \nu(H(a, z))$, then $\nu(H(c^p, c)) = \nu(H(a, z))$; and if $\beta \ge 0$, then $\nu(H(c^p, c)) \ge \ell(H)$.

Step 3: the choice of $\mu$. The closure of $E_1$ is a field that contains $E_1$ and $z$, so it contains $E_1(z) = G$. So $E_1$ is dense in $G$, and $\nu$ is not trivial on $E_1$ (Lemma 3.45.5, part 1). By the proof of Lemma 9.72.9, a Taylor center needs only a lower bound on $\nu(\mu)$, and then every $c \in E$ with $\nu(z - c) > \Lambda(\mu)$ is a Taylor center, for a threshold $\Lambda(\mu)$. So we can take $\mu \in E_1$. That proof also gives $\nu(h(c)) = \nu(h(z))$ for each nonzero Hasse derivative $h$ of an element of $Z$.

Step 4: the choice of $\pi$. Choose $\pi \in E_1^\times$ such that $p\,\nu(\pi)$ is at least each of the following finitely many numbers:

- (P1) $V_{g, j} - \ell(H_{g, j}^{[k', 0]})$, for $g \in Z$, $j < p$ with $g^{[j]} \ne 0$, and $k' \ge 1$ with $H_{g, j}^{[k', 0]} \ne 0$;
- (P1') $\nu(B(a)) - \ell(B^{[k']})$, for $k' \ge 1$ with $B^{[k']} \ne 0$;
- (P2) $j\,\nu(\mu) + \nu(g^{[j]}(z))$, for $g \in Z$ and $j < p$ with $g^{[j]} \ne 0$.

The numbers (P2) are the values of the elements of $\Sigma_E$ (Step 3). With $g = 1$ and $j = 0$, (P2) gives $\nu(\pi) \ge 0$.

Step 5: the choice of $c$. Choose $c \in E_1$ with $\nu(z - c)$ larger than $\Lambda(\mu)$, than $\nu(\mu) + \nu(\pi)$, and than the thresholds of Step 2 for the finitely many polynomials $H_{g, j}$, $H_{g, j}^{[k', 0]}$, $B$ and $B^{[k']}$, with $\beta = \max(0, \nu(H(a, z)))$ when $H(a, z) \ne 0$ and $\beta = 0$ otherwise. Then $(\mu, c)$ is a Taylor center for $Z$, $\nu(H_{g, j}(c^p, c)) = V_{g, j}$, $\nu(B(c^p)) = \nu(B(a))$, and the lower bounds $\ell$ of Step 2 hold for the derivatives. Put $\rho = (\mu\pi)^p$ and $s = (a - c^p)/\rho$. Then
$$\nu(s) = p\,(\nu(z - c) - \nu(\mu) - \nu(\pi)) > 0.$$
The element $s$ is transcendental over $E_1$, because $a$ is, and $E = E_1(s)$. Also $a_t = (z^p - c^p)/\mu^p = \pi^ps$.

Step 6: the expansions. Let $g^{[j]} \ne 0$, and put $N(s) = \mu^jH_{g, j}(c^p + \rho s, c) \in E_1[s]$. Its coefficients are $n_0 = \mu^jH_{g, j}(c^p, c) \ne 0$ and $n_{k'} = \mu^j\rho^{k'}H_{g, j}^{[k', 0]}(c^p, c)$ for $k' \ge 1$. Since $\nu(\mu) > 0$, $\nu(\rho) \ge p\,\nu(\pi) \ge 0$. For $k' \ge 1$ with $n_{k'} \ne 0$, (P1) gives
$$\nu(n_{k'}) - \nu(n_0) \ge k'p\,\nu(\pi) + \ell(H_{g, j}^{[k', 0]}) - V_{g, j} \ge 0.$$
In the same way $B(c^p + \rho s) = \sum_{k'}b_{k'}s^{k'}$ with $b_0 = B(c^p) \ne 0$ and $\nu(b_{k'}) \ge \nu(b_0)$, by (P1').

Step 7: the state of $E_1$. Let $\Sigma_1 \subseteq E_1^\times$ be the finite set of all nonzero $n_{k'}$ and $b_{k'}$, the quotients $\tilde\sigma = n_0/b_0$, and $\pi$ and $\pi^p$. Apply M($E_1$) to any state of $E_1$ and to $\Sigma_1$. This gives a state $(R_1, D_1)$ in which $\Sigma_1$ consists of monomials and is totally ordered by divisibility. By rule (C), $n_{k'}/n_0 \in R_1$ and $b_{k'}/b_0 \in R_1$ for $k' \ge 1$, because these elements are comparable and their values are at least $0$.

Step 8: the state of $E$. By Lemma 3.45.17, with the one element $s$ of positive value that is transcendental over $E_1$, the ring $R_E = R_1[s]_{(\mathfrak{m}_1, s)}$ is a regular local ring, essentially of finite type over $k$, with fraction field $E_1(s) = E$ and dominated by $\nu$. A regular system of parameters of $R_1$ together with $s$ is one of $R_E$, so $D_E = D_1 \cup \{s\}$ is part of a regular system of parameters, and $(R_E, D_E)$ is a state of $E$. Also $R_1^\times \subseteq R_E^\times$, and comparable elements of $R_1$ stay comparable in $R_E$.

Step 9: properties (i) and (ii). Let $\sigma = g^{[j]}(c)\mu^j \in \Sigma_E$. Since $a = c^p + \rho s$, Step 1 gives
$$\sigma = \frac{N(s)}{B(c^p + \rho s)} = \frac{n_0}{b_0}\Big(1 + \sum_{k' \ge 1}\frac{n_{k'}}{n_0}s^{k'}\Big)\Big(1 + \sum_{k' \ge 1}\frac{b_{k'}}{b_0}s^{k'}\Big)^{-1}.$$
Both brackets lie in $1 + (\mathfrak{m}_1, s)R_E$, so they are units of $R_E$. The element $\tilde\sigma = n_0/b_0$ is a monomial of $(R_1, D_1)$, hence of $(R_E, D_E)$. So $\sigma$ is a monomial. Two elements $\sigma, \sigma'$ of $\Sigma_E$ are comparable in $R_E$, because $\tilde\sigma$ and $\tilde\sigma'$ are comparable in $R_1$. The element $\pi \in \Sigma_1$ is a monomial $v_\pi s^\beta$ of $(R_1, D_1)$, so $a_t = \pi^ps = v_\pi^ps^{p\beta}s$ is a monomial of $(R_E, D_E)$ with the exponent $(p\beta, 1) \equiv e_s \pmod p$. This is (ii). Finally we compare $\Sigma_E$ with $a_t$. By Step 3 and (P2), $\nu(\tilde\sigma) = \nu(\sigma) \le p\,\nu(\pi) = \nu(\pi^p)$. Both $\tilde\sigma$ and $\pi^p$ lie in $\Sigma_1$, so they are comparable in $R_1$, and rule (C) gives $\tilde\sigma \mid \pi^p$ in $R_1$. So $\sigma \mid \pi^p \mid \pi^ps = a_t$ in $R_E$, because $s \in R_E$. So $\Sigma_E \cup \{a_t\}$ is totally ordered by divisibility, and (i) holds. $\square$

The theorem gives no new case of M. Under its hypotheses, $G = E_1(z)$ is a purely transcendental extension of its dense subfield $E_1$, so M($G$) follows from M($E_1$) by Proposition 3.45.10. What the theorem shows is that the criterion (T) is not empty: it holds whenever M of the top comes from a dense base of smaller transcendence degree in this way.

**Corollary 9.78.10 ((T) in Example 3.45.14).** Let $k$ be any field of characteristic $p$, and let $(E, z, G) = (k(u, w^p), w, k(u, w))$ be the dense step of Example 3.45.14. Then (T) holds. For each $Z$ it holds at a state $(k[u, s]_{(u, s)}, \{u, s\})$ with $s = a_t/u^{pK}$ for some integer $K \ge 0$, and $a_t$ has the exponent $(pK, 1) \equiv e_s \pmod p$. These states are not among those of Proposition 9.72.11, part 5, because $D_E \not\subseteq \{u\}$. So part 3 of Question 9.72.12 has answer yes.

Status: a result of this project from the n2disc research notes, checked by the referee report on them, with its repair: no hypothesis on $k$. Not in Lean.

*Proof.* Apply Theorem 9.78.9 with $E_1 = k(u)$. The element $w^p$ is transcendental over $k(u)$, and $E = k(u)(w^p)$ (Example 3.45.14, part 2). The element $w$ lies in $k((u))$, the closure of $k(u)$ (Example 3.45.13, part 2). M($k(u)$) holds, and each state of $k(u)$ has the ring $k[u]_{(u)}$ (Example 3.45.13, part 3). Each element of $k(u)^\times$ is a unit of $k[u]_{(u)}$ times a power of $u$, and divisibility follows the value. So in Step 7 we may take $(R_1, D_1) = (k[u]_{(u)}, \{u\})$, and in Step 4 we may take $\pi = u^K$ with $K \ge 0$. Then $R_E = k[u, s]_{(u, s)}$ and $s = a_t/u^{pK}$. $\square$

**Example 9.78.11.** We follow Corollary 9.78.10 for $Z = \{1\}$. Then $\Sigma_E = \{1\}$. Let $N \ge 1$, let $c_N = \sum_{n \le N}u^{n!} \in k[u]$, and take $\mu = u$ and $c = c_N$. Then $\nu(w - c_N) = (N + 1)! > \nu(\mu)$, so $(u, c_N)$ is a Taylor center for $Z$, with $t = (w - c_N)/u$ and $\nu(a_t) = p((N + 1)! - 1)$. Put $K = (N + 1)! - 2$ and $s = a_t/u^{pK}$, so that $\nu(s) = p$. Since $w^p = c_N^p + u^{p(K+1)}s$, we have $E = k(u, s)$, and $s$ is transcendental over $k(u)$. The state $(k[u, s]_{(u, s)}, \{u, s\})$ has property (i), because $1 \mid u^{pK}s = a_t$, and property (ii), because $a_t$ has the exponent $(pK, 1)$. Step 1 of the proof of Theorem 9.72.10 now gives $t' = t/u^K = (w - c_N)/u^{(N+1)! - 1}$ with $t'^p = s$ and $\nu(t') = 1$, and the state $(k[u, t']_{(u, t')}, \{u, t'\})$ of $G$. This is a state of the kind that Proposition 3.45.10 builds from the base $k(u)$. A state $(R, \{u\})$ as in Proposition 9.78.8 has no second parameter, and it cannot see $s$.

The mechanism of Theorem 9.78.9 never occurs on the ladder of a field of (O), and the reason is condition (C).

**Proposition 9.78.12 (no such base when (C) fails).** Let $F$ be a field of the data of T5-R on which (C) fails, for example a field of (O). Let $\partial_i$ be not continuous, and let $j \ge 0$. Then the step $S_{i, j}$ has no field $E_1 \subseteq P_{i, j+1}$ with the hypotheses of Theorem 9.78.9. Already for $j = 0$ the step $(P_i, t_i, F)$ has no such field.

Status: a result of this project from the n2disc research notes, checked by the referee report on them, with its repair: the proof uses Corollary 9.65.7, part 1, and is Remark 9.65.12 read on the ladder steps. It has the dependence of Corollary 9.65.7: it rests on Theorem 4.1.2, part 1 ([Kuh10]), and on Section 9.10. Not in Lean.

*Proof.* The proof of Proposition 9.72.13, part 2(a), uses only Lemma 9.11.11, part 1, and the perfect field $k$. So for each field of the data of T5-R with $\partial_i$ not continuous, each $P_{i, n}$ is dense in $F$, and each $S_{i, j}$ is a dense step, as in part 2(c) of that proposition. Suppose that $E_1$ exists. Its closure is a field that contains $E_1$ and $z = t_i^{p^j}$, so it contains $E_1(z)$. This field contains $E_1(z^p) = P_{i, j+1}$ and $z$, so it is $P_{i, j}$. So $E_1$ is dense in $P_{i, j}$, and $P_{i, j}$ is dense in $F$. Hence $E_1$ is a dense subfield of $F$. Its transcendence degree over $k$ is $\operatorname{trdeg}_kP_{i, j+1} - 1 = m + 1$, because $P_{i, j+1} = E_1(z^p)$ with $z^p$ transcendental over $E_1$. This contradicts Corollary 9.65.7, part 1. $\square$

The proof uses only that (C) fails. It uses neither cell 4, nor the absence of a datum of Theorem 9.4.6, nor M($E_1$). The natural candidate shows the failing step concretely. For $E_1 = K_0(t_{3-i})$ and $F$ in (O1-bi), the element $t_i^{p^j}$ does not lie in the closure $L_{t_{3-i}}$ of $E_1$, because $t_i$ is transcendental over $L_{t_{3-i}}$ (Proposition 9.62.8, part 2).

So Corollary 9.78.10 answers part 3 of Question 9.72.12, but the answer does not feed Target T5.

### Part C. Failing steps and the open part

We record the routes to (N2-disc) that we tried and that fail, each with the step that fails. These are failing steps, not theorems.

**Remark 9.78.13 (routes that fail).**

1. Termination of the loop by an invariant made of the deficit and the defect. The deficit $\delta(G)$ and the defect $p$ of $G/E$ (Proposition 9.72.6, part 1) depend only on the step $(E, G)$. The loop changes only the center and the state, so these numbers are constant along it. Under the universal reading, no invariant at all can force every run to stop: Example 3.45.14 has a run that never stops (Proposition 9.78.8), and (T) holds there (Corollary 9.78.10). The failing step: a strict decrease of "deficit plus defect" at an improvement step. The change is always zero.
2. (T) through a dense base of smaller transcendence degree. Theorem 9.78.9 holds in general, but on the ladder of a field without (C) its base would be a dense subfield of transcendence degree $m + 1$, and Proposition 9.78.11 excludes it. The failing step: "$z$ lies in the closure of $E_1$" for a field $E_1 \subseteq P_{i, j+1}$ of transcendence degree $m + 1$.
3. Induction on the deficit through Frobenius. M($F$) holds if and only if M($F^p$) holds (Proposition 9.72.7, part 1), but $\delta(F^p) = \delta(F)$ (Proposition 9.78.2, part 3). A dense subfield $E'$ of a field of (O) has $\hat E' = \hat F$ and $\operatorname{trdeg}_kE' = m + 2$ (Corollary 9.65.7, part 4), so $\delta(E') = \delta(F)$. The fields between $F^{p^n}$ and $F$ that the ladder meets are the rungs, $F^{p^n} \subseteq P_{i, n} \subseteq F$. The step from $F^{p^n}$ to $P_{i, n}$ is not dense: the closure of $F^{p^n}$ is $\hat F^{p^n}$, and $x_1 \notin \hat F^p$ because $x$ is $p$-independent in $\hat F$ (Lemma 9.8.19). By Proposition 9.72.7, parts 2 and 3, Question 3.45.16 for a dense step is a descent of M along a purely inseparable extension that is not dense when the completion is $\hat F$. The handbook has no tool for such a descent (Section 9.73, the paragraph after Proposition 9.73.9). The failing step: a passage from $F$ to a field of smaller deficit. No such field is dense in $F$ or isomorphic to $F$ by Frobenius.
4. A limit along the ladder. The rungs meet in $K_0(t_{3-i})$, which is not dense in $F$ (Proposition 9.78.5, part 1). The failing step: a dense field of transcendence degree $m + 1$ at the bottom of the ladder.
5. Data that move up the ladder. A datum $(B', \eta)$ of a rung has $h(B'(\eta)) \subseteq P_{i, n}^h$, and $F \not\subseteq P_{i, n}^h$ (Proposition 9.78.5, part 2). The failing step: $F \subseteq h(B'(\eta))$.
6. The Krasner entry from a rung down to $F$. Let $L = L_{t_{3-i}}$, and let $b$ be separable algebraic over $L$ with $\nu(t_i^p - b) > \kappa_L(b)$. If $b = a^p$ with $a$ separable over $L$, then $\kappa_L(a) = \kappa_L(b)/p$ and $\nu(t_i - a) = \nu(t_i^p - b)/p > \kappa_L(a)$, so $a$ is a Krasner approximant of $t_i$ (Proposition 9.78.4, part 1). But a $p$-th root of $b$ is separable over $L$ only when $b \in (L^{sep})^p$, where $L^{sep}$ is the separable closure of $L$ in $\mathbb{M}$. The field $L$ is not perfect: it contains $x$, and $x$ is $p$-independent in its completion. So in general $b^{1/p}$ is purely inseparable over $L(b)$. The failing step: "every Krasner approximant of $t_i^p$ lies in $(L^{sep})^p$". So the fields whose ladder enters $\mathcal K_i$ only at some $n_0 \ge 1$ may form a third piece, possibly distinct from (O1-K) ∩ (O1-bi). We have no example, and no proof that it is distinct.
7. Leaving (O) on a rung. A rung leaves (O) if it leaves cell 4, or gains condition (C), or gains a datum of Theorem 9.4.6. It never gains (C) (Proposition 9.72.13, part 2(a)). A datum of a rung never serves $F$ (item 5). So an exit from (O) acts on $F$ only through the dense steps, which is Theorem 9.78.6. Whether some rung leaves (O) is open.

Status: a remark of this project from the n2disc research notes, checked by the referee report on them, with its repairs: item 1 has the words "under the universal reading", items 2 and 3 cite Section 9.65, and item 6 is a failing step with a possibly distinct third piece. Not in Lean.

The open part of this section is a question in three parts.

**Question 9.78.14 (the ladder questions).**

1. (EXIT-all): does every field $F$ of (O1-bi, disc) have, for some $i$ with $\partial_i$ not continuous, a rung $P_{i, n}$ with $n \ge 1$ outside (O)?
2. (T|M-lad): let $F$ lie in (O1-bi, disc), let $\partial_i$ be not continuous, and let $j \ge 0$. If M($P_{i, j+1}$) holds, does (T) hold at the step $S_{i, j}$?
3. Let $F$ lie in (O1-bi). Does $P_{i, 1} \in \mathcal K_i$ imply $F \in \mathcal K_i$? It does if the Krasner approximants of $t_i^p$ over $L_{t_{3-i}}$ can be taken in $(L_{t_{3-i}}^{sep})^p$ (Remark 9.78.12, item 6).

Status: open. It is the open part of the n2disc research notes, in the form of the referee report on them.

### What stays open

1. The three parts of Question 9.78.13.
2. (T-0): whether (T) holds at the top step $(P_i, t_i, F)$ for each field of (O1-bi, disc) and some $i$ with $\partial_i$ not continuous. By Theorem 9.78.6, part 0, a yes proves (N2-disc). It covers the W-ladder part, for which nothing else is known.
3. Question 9.72.12, part 2: whether (T) is necessary for M of the top. Example 3.45.14 is no counterexample, because (T) holds there (Corollary 9.78.10).
4. Whether a rung $P_{i, n}$ of a field of (O1-bi, disc) lies outside (O) (Section 9.72, What stays open, item 2).
5. The deficit of the field of Theorem 9.58.7. If this field lies in (O), it lies in (O1-bi, disc) (Proposition 9.62.13, part 4), with $\delta \in \{1, 2\}$ (Proposition 9.78.2, part 1). Whether $\delta = 2$, that is whether $t_1, t_2 \in \hat F^p(x)$ (Theorem 9.12.2, part 4), is open for this field. Its ladder for $\partial_1$ stays in $\mathcal K_1$, by Theorem 9.58.7, parts 3 and 4, and Proposition 9.78.4, part 3, with $n_0 = 0$. By Proposition 9.65.9, parts 2 and 3, it has no dense subfield of transcendence degree at most $m + 1$, so the test base of Proposition 9.62.13 is not dense.
6. Whether (O1-bi, disc) has any field at all. For $m = 2$ this is the negation of (D3) (Corollary 9.65.7, part 5).

### Exercises

1. Let $L \subseteq \mathbb{M}$ be a subfield, and let $a$ be separable algebraic over $L$. Show that $\kappa_L(a^p) = p\,\kappa_L(a)$. *Hint:* $L(a^p) = L(a)$, because $a$ is separable and purely inseparable over $L(a^p)$. The $L$-conjugates of $a^p$ are the $p$-th powers of the $L$-conjugates of $a$, and $\nu(b^p - c^p) = p\,\nu(b - c)$.
2. Let $B$ be a field, and let $T$ be transcendental over $B$. Show that $\bigcap_{n \ge 0}B(T^{p^n}) = B$. *Hint:* write an element as $P/Q$ in lowest terms with $Q$ monic. A Bezout identity in $B[Y]$ stays one after $Y \mapsto T^{p^n}$, so the lowest terms of an element of $B(T^{p^n})$ are polynomials in $T^{p^n}$. Compare the degrees.
3. Let $F$ be a field of the data of T5-R with $\delta(F) = 1$. Show that $\partial_1$ and $\partial_2$ are both not continuous if and only if $t_1, t_2 \notin \hat F^p(x)$. Show also that if $t_1 \in \hat F^p(x)$, then $\partial_1$ is not continuous and $\partial_2$ is continuous. *Hint:* $\hat F = \hat F^p(x, t_1, t_2)$ and $[\hat F : \hat F^p(x)] = p$. Use Lemma 9.11.11, part 1.
4. Let $k$ be perfect, and consider the run of Proposition 9.78.8 in Example 3.45.14. Let $c, \mu \in k(u)$. At the state $(R, \{u\})$, Proposition 9.72.11, part 3, asks for a unit with residue $\bar v^{1/p}$. Call it $w'$, to keep it apart from the element $w$ of the example. Show that $w'$ can be taken in $k$, and that then the improved center $c_1 = c + \mu w'u^\delta$ lies in $k(u)$. *Hint:* the residue field of $R$ is $k$, and $\bar v$ has a $p$-th root in $k$.
5. Let $S = (E, z, G)$ be a dense step. Show that (T) at $S$ implies (T|M) at $S$, and that (T|M) at $S$ implies (Y) at $S$. Show that (T) at $S$ gives M($G$) even when M($E$) fails. *Hint:* Theorem 9.72.10.
6. In the Example after Corollary 9.78.10, take $p = 2$ and $N = 1$. Compute $c_1$, $t$, $a_t$, $K$, $s$ and $t'$, and check that $\nu(t') = 1$. *Hint:* $c_1 = u$ and $w - u = u^2 + u^6 + \cdots$.

### What this section does not prove

1. It does not prove (N2-disc), (N2) or Target T5.
2. It does not decide (T-0), (EXIT-all) or (T|M-lad), and it does not answer Question 3.45.16.
3. It does not decide whether some rung of a field of (O1-bi, disc) leaves (O), and it constructs no field of (O).
4. It does not answer part 2 of Question 9.72.12.
5. It proves no case of M on (O). Theorem 9.78.9 gives no new case of M anywhere: under its hypotheses M of the top follows from Proposition 3.45.10.
6. No statement of this section is in Lean.

### The next step

The next step is (T|M) at the steps $(P_i, t_i, F)$ themselves. Its only known source, a dense base of smaller transcendence degree, is absent on (O) (Proposition 9.78.11). So a test needs dense steps of rank one with rational rank at least $2$ whose base has no dense subfield of smaller transcendence degree, and where M of the top is known by another route. A second step is the field of Theorem 9.58.7: decide whether it lies in (O), compute its deficit, and decide whether its rungs leave (O).

### Status

- Definition 9.78.1, Propositions 9.78.2, 9.78.3, 9.78.4, 9.78.5, 9.78.8 and 9.78.11, Theorems 9.78.6 and 9.78.9, Corollaries 9.78.7 and 9.78.10 and Remark 9.78.12 are results of this project from the n2disc research notes, checked by the referee report on them. Proposition 9.78.3, part 3, is from the report. Question 9.78.13 is the open part of the same notes.
- The section applies every repair of the report. The reduction is stated with (T|M), with part 0 of Theorem 9.78.6 added, and the same holds for Corollary 9.78.7. Question 9.72.12, part 1, is answered for its universal reading only, and the comment after Proposition 9.78.8 is the existential form of the report. Proposition 9.78.11 cites Corollary 9.65.7 and Remark 9.65.12. The citations of Section 9.65 replace those of the notes. The claim on the rungs is for $n \ge 1$, with the criterion for $\delta = 1$ on $F$ itself. The deficit of the field of Theorem 9.58.7 is left open, and the test base of Proposition 9.62.13 is replaced by Proposition 9.65.9. The Krasner entry from a rung down to $F$ is a failing step. The optional simplifications are applied: the direct proof in Proposition 9.78.2, part 1, no density hypothesis in Proposition 9.78.5, part 2, and no hypothesis on $k$ in Theorem 9.78.9 and Corollary 9.78.10. The frame of Corollary 9.65.7, part 5, is in the introduction.
- Left out: the claim of the notes that (EXIT-all) with (T) on the ladder is the weakest input, which the report corrected; the claim that the field of Theorem 9.58.7 has $\delta = 2$, which is not proved; the test base of Proposition 9.62.13 for that field, which Proposition 9.65.9 makes obsolete; the claim that the Krasner tails starting at $n_0 \ge 1$ form a separate third piece; the heuristic remarks of the notes on why STAY may be the generic case and on the sources of (ii); and a numerical check by computer, on which no proof rests.
- Proposition 9.78.11 and the non-density in Proposition 9.78.5, part 1 (second proof), rest on Corollary 9.65.7, so on Theorem 4.1.2, part 1 ([Kuh10]), and on Section 9.10.
- No result of this section uses (TERM).
- No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has one idea. On (O1-bi, disc) the Frobenius ladder is a tower of dense steps with the same completion and the same deficit at every rung. So M can move down the ladder only through a criterion for one dense step, and Theorem 9.72.10 is such a criterion with no condition on the base. The ladder adds something only to the conditional form (T|M). The one known source of (T), a dense base of smaller transcendence degree, is exactly what condition (C) provides, and it is absent on (O).

- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: Theorem 1.1, through Theorem 4.1.2 and Corollary 9.65.7, in Propositions 9.78.5 and 9.78.11.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Theorem 14.2 (regular systems of parameters) and Theorem 20.3 (a regular local ring is a UFD), through Step 0 of the proof of Theorem 9.72.10, in Proposition 9.78.8.
