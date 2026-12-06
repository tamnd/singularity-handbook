---
title: "The first coordinate on tau = 1 and the field F_ex"
nodes: []
sources: [Kap42, Te, EP]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The first coordinate on $\tau = 1$ and the field $F_{ex}$

Section 9.59 builds a route to (TERM) through a first coordinate. One picks $s_1 \in N_2$, transcendental over $K_0$, such that the first level $N' = h(k(x, s_1))$ is separable-algebraically maximal. This is condition (i). Then one asks that $N_2$ is the henselization of $N'(s)$ for one more element $s$. This is condition (ii). If both hold, then $N_2$ has a henselian good pair, and (TERM) holds. Theorem 9.59.22 reduces (ii) to a condition (DEG-p) on a tower of Artin-Schreier defect steps. Its hypotheses ask three things of $s_1$: the finite distances (FD), condition (i), and the separability of $N_2/N'$. We call these three conditions together (FIRST) (Definition 9.81.1).

This section studies (FIRST) on the fields with $\tau = 1$. There the route of Section 9.59 takes a simple form. We prove four things.

- (FD) comes for free wherever (C) fails. If $F$ is algebraic over no $L_u$ with $u \notin \operatorname{cl}(\emptyset)$, then $\lambda_1 < \infty$ and every first coordinate satisfies (FD) (Theorem 9.81.3). So (FD) holds for every first coordinate on (O), with any $\tau$. Where (C) holds, (FD) can fail at $\tau = 1$ (Example 9.81.4). But there M($F$) holds anyway.
- Let $F \subseteq \operatorname{cl}(t_2)$ and $t_2 \notin \operatorname{cl}(t_1)$. Then each first coordinate $s_1$ either is algebraic over $E$, and then $\operatorname{cl}(s_1) = \operatorname{cl}(t_1)$, or it has the full closure $\operatorname{cl}(s_1) = \operatorname{cl}(t_2)$ (Theorem 9.81.5). In the second case condition (i) makes $N'$ dense in $N_2$, and then (C) holds. So where (C) fails, (FIRST) at $s_1$ means this: $s_1$ is algebraic over $E$, and the relative algebraic closure $A(E)$ of $E$ in $N_2$ is $h(k(x, s_1))$ and is algebraically maximal (Theorem 9.81.7). Then the tower of Theorem 9.59.22 has length $0$, and $(s_1, t_2)$ is a henselian good pair.
- On the bi-closed part, a first coordinate with (i) breaks the exchange property inside $F^h$ (Proposition 9.81.11). So under (EX-O) the route of Section 9.59 gives nothing on (O) with $\tau = 1$ (Corollary 9.81.12).
- The field $F_{ex}$ of Section 9.71 has no first coordinate with (i) at all (Theorem 9.81.13). The reason is that FIN fails at $E$ (Theorem 9.71.8, part 5). So Questions 9.48.12 and 9.59.28 have the answer no at $F_{ex}$, and Question 9.7.4, part 1, has the answer no in all three of its forms. Each statement that gives (FIRST) on all fields of (O) with $\tau = 1$ implies M($F_{ex}$).

Two questions stay open. On the part of (O) with $\tau = 1$ that is not bi-closed, (TERM) asks for a henselian good pair. We show that such a pair forces FIN at $E$ (Proposition 9.81.8). Question 9.81.14 asks whether such a pair exists. On the bi-closed part, Question 9.81.15 asks for a first coordinate with (FIRST). The analysis of the single steps of the tower of Theorem 9.59.22 is not in this section. It is the step condition material, to be added after Section 9.75.

### Setting

We use the Setting of Section 9.59. So the data $(x, t_1, t_2)$ are data of Target T5 (Definition 9.1.1), $K_0 = k(x)$, $E = K_0(t_1)$, $U = K_0(t_2)$, $F = E(t_2)$, $N_1 = h(E)$ and $N_2 = h(F) \subseteq \hat F$. We write $\lambda_1 = \operatorname{dist}(t_1, K_0)$ and $\lambda_2 = \operatorname{dist}(t_2, E)$. The big field is $\mathbb{M}_0$, the completion of an algebraic closure $\tilde\Omega$ of $\hat F$. Closures $\operatorname{cl}(S)$ and the fields $L_u$ are taken in $\mathbb{M}_0$ (Definition 9.8.1). By Lemma 9.8.2, part 2, the statement $y \in \operatorname{cl}(S)$ for $S \cup \{y\} \subseteq \hat F$ does not depend on the big field. So we may use the results of Section 9.71, whose big field is the field of Setting 9.71.6.

First coordinates. For $s \in N_2$ transcendental over $K_0$ we put $E_s = h(k(x, s))$. For a first coordinate $s_1$ we put $N' = E_{s_1}$. Conditions (i), (ii) and (FD) are those of Section 9.59:

- (i) $N'$ is separable-algebraically maximal;
- (ii) $N_2 = h(N'(s))$ for some $s \in N_2$;
- (FD) $\lambda_1 < \infty$, $\operatorname{dist}(s_1, K_0) < \infty$, and $\operatorname{dist}(t, k(x, s_1)) < \infty$ for each $t \in \{t_1, t_2\}$ that is transcendental over $k(x, s_1)$.

G-TERM$'$ holds at $F$ if some $s_1$ satisfies (i) and (ii). Corollary 9.59.5 is relative to Corollary 9.24.8, as its Status says. Every result below that uses Corollary 9.59.5 has the same relativity, and we do not repeat it.

Relative degrees. For a subfield $U' \subseteq N_2$ that is finitely generated over $K_0$ of transcendence degree one, $A(U')$ is the set of the elements of $N_2$ that are algebraic over $U'$, and $N(U') = h(U')$ (Section 9.7). FIN holds at $U'$ if $[A(U') : N(U')] < \infty$ (Question 9.7.4). So $N(E) = N_1$.

Condition (C). Condition (C) holds at $V$ if $V \in \hat F$, $K_0(V)/K_0$ is immediate, and $F \subseteq L_V$ (Section 9.46). By Corollary 9.10.10, part 1, (C) holds at some $V$ if and only if $F$ is algebraic over $L_u$ for some $u \in \hat F \setminus \operatorname{cl}(\emptyset)$, and then M($F$) holds. By Remark 9.65.5, (C) depends only on the field $F$.

Exchange and bi-closed data. The data are bi-closed if $F \subseteq \operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$ (Section 9.46). Exchange holds at a pair $(y, w)$ if $y \in \operatorname{cl}(w) \setminus \operatorname{cl}(\emptyset)$ implies $w \in \operatorname{cl}(y)$, as in (EX-O) of Definition 9.71.1. (O1) is the set of the fields of (O) with $\tau(F) = 1$ and $F \subseteq \operatorname{cl}(t_2)$ (Section 9.13), and (O1-bi) is the set of the fields of (O) with bi-closed data (Section 9.46).

Good elements. An element $y$ transcendental over a field $B$ is good over $B$ if it is dense or of transcendental type over $B$ (Section 9.4). A t-element over $B$ is an element $W$ with $\operatorname{dist}(W, B) < \infty$ and the transcendental approximation type over $B$. A t-coordinate of a henselian field $L'$ over a henselian field $B' \subseteq L'$, with $L'/B'$ immediate, is a t-element $W \in L'$ over $B'$ with $L' = h(B'(W))$ (Definition 9.26.2). The henselization $h(B)$ of a subfield $B \subseteq N_2$ lies in every henselian field $H$ with $B \subseteq H \subseteq N_2$ [EP]. We use this minimality without comment.

Setting NB. The data are data of T5-R, (C) fails, $F \subseteq \operatorname{cl}(t_2)$, and $t_2 \notin \operatorname{cl}(t_1)$.

Setting NB contains every field of (O) with $\tau = 1$ whose data are not bi-closed, after a swap. Indeed, let $F$ lie in (O) with $\tau(F) = 1$. After the swap of Theorem 9.11.10, part 5, we have $F \subseteq \operatorname{cl}(t_2)$. The swapped data are data of T5-R in cell 4, and (O) does not depend on the order (Theorem 9.11.10, parts 1 and 3). (C) fails on (O) (Definition 9.10.15), for any data (Remark 9.65.5). Now let $F \subseteq \operatorname{cl}(t_2)$. If $t_2 \in \operatorname{cl}(t_1)$, then $\operatorname{cl}(t_1) = \operatorname{cl}(t_1, t_2) \supseteq F$ by Lemma 9.8.2, part 1. Conversely $F \subseteq \operatorname{cl}(t_1)$ gives $t_2 \in \operatorname{cl}(t_1)$. So the data are bi-closed if and only if $t_2 \in \operatorname{cl}(t_1)$. The field $F_{ex}$ of Section 9.71 lies in Setting NB with no swap (Theorem 9.81.13).

### Part A. The conditions and the closure lemma

Theorem 9.59.22 needs three hypotheses on $s_1$. We give them one name. We also name the statements on $F$ and on $A(E)$ that organize the section.

**Definition 9.81.1 (conditions on a first coordinate).** Let the data be data of T5-R. Let $s_1 \in N_2$ be transcendental over $K_0$, and put $N' = E_{s_1}$.

1. $s_1$ satisfies (FIRST) if it satisfies (FD) and (i), and $N_2/N'$ is separable. These are the hypotheses of Theorem 9.59.22.
2. Let $s_1$ satisfy (FIRST). A tower of Theorem 9.59.22, part 1, for $s_1$ satisfies (TOWER) if each of its steps satisfies the step condition (C-step). The condition (C-step) is a condition on one defect step. It refines (DEG-p) step by step. We do not need its form in this section. We only use that a tower of length $0$ has no step, so it satisfies (TOWER).
3. (TERM-1) holds at $F$ if some $s_1$ satisfies (FIRST) and has a tower that satisfies (TOWER).
4. (S1)$_F$ holds if $\lambda_1 < \infty$ and some $s_1 \in N_2$, transcendental over $K_0$, satisfies (FIRST).
5. (AM$_E$) holds at $F$ if $A(E) = E_{s_1}$ for some $s_1 \in A(E)$ transcendental over $K_0$, and $A(E)$ is algebraically maximal.
6. (NL) holds at $F$ if $F$ is algebraic over no $L_u$ with $u \in \hat F \setminus \operatorname{cl}(\emptyset)$.

Status: a definition of this project from the cstep research notes and the s1 research notes, checked by the referee reports on them, with the repair R15 of the report on the cstep notes: the step condition is called (C-step), and the name (C) keeps its meaning of Sections 9.8 and 9.10.

Lean: part 1 is `Singularity.T5FirstCoordinate.IsFirst`, with the separability of $N_2/N'$ in the form $s_1 \notin N_2^p(x)$ of Mac Lane's criterion, and with (FD) as `Singularity.T5FirstCoordinate.HasFiniteDistances`. Part 5 is `Singularity.T5FirstCoordinate.IsAMAt`, at a given $s_1$. Of part 6, Lean has only the weaker condition (NL') `Singularity.T5FirstCoordinate.IsNotAlgebraicOverClosure`: there is no $u \in N_2 \setminus \operatorname{cl}(\emptyset)$ with an element $\eta \in N_2$, dense over $K_0(u)$, such that $F$ is algebraic over $K_0(u, \eta)$. (NL) implies (NL'). All are in tamnd/singularity-lean#1160. Parts 2 to 4 are not in Lean.

By Corollary 9.10.10, part 1, (NL) holds if and only if (C) fails. If $s_1$ satisfies (FIRST) and (ii), then $N'$ is algebraically maximal (Corollary 9.59.5, part 2), and Proposition 9.59.6, part 3, gives a henselian good pair $(s_1, s)$. So (FIRST) is the entry to the route of Section 9.59, and (S1)$_F$ says that the entry is open at $F$.

The next lemma collects the facts on closures that we use. Part 2 says that a first coordinate has a finite distance exactly when it is not in the closure of $K_0^{ac}$. Part 3 compares the closure of $K_0(s_1)^{ac}$ with distances over $k(x, s_1)$.

**Lemma 9.81.2 (closures and finite distances).** Let the data be data of Target T5.

1. If $F$ lies in cell 4, then $\lambda_1 < \infty$. The same holds for the swapped data of Theorem 9.11.10.
2. Let $y \in N_2$ be transcendental over $K_0$. Then $\operatorname{dist}(y, K_0) < \infty$ if and only if $y \notin \operatorname{cl}(\emptyset)$.
3. Let $s_1 \in N_2$ be transcendental over $K_0$, put $N' = E_{s_1}$, and let $t \in N_2$ be transcendental over $k(x, s_1)$.
   - (a) $\operatorname{dist}(t, N') = \operatorname{dist}(t, k(x, s_1))$.
   - (b) If $t \notin \operatorname{cl}(s_1)$, then $\operatorname{dist}(t, k(x, s_1)) < \infty$.
   - (c) If $N'$ is algebraically maximal and $\operatorname{dist}(t, k(x, s_1)) < \infty$, then $t \notin \operatorname{cl}(s_1)$.
   - (d) $t \in \operatorname{cl}(s_1)$ if and only if $F \subseteq \operatorname{cl}(s_1)$.

Status: a result of this project from the cstep research notes, checked by the referee report on them, with the repairs R4 and R14 of the report. Part 2 rests on Proposition 9.8.6.

Lean: part 2 is `Singularity.T5FirstCoordinate.hasFiniteDistance_iff_not_memClosure`. Part 3(a) is `Singularity.T5FirstCoordinate.not_hasFiniteDistance_firstLevel_iff`, in the form that $t$ is dense over $N'$ if and only if it is dense over $k(x, s_1)$. Part 3(b) is `Singularity.T5FirstCoordinate.hasFiniteDistance_of_not_memClosure`, in a general form for each base field. Part 3(c) is `Singularity.T5FirstCoordinate.not_memClosure_of_isAlgMaximal`, and part 3(d) is `Singularity.T5FirstCoordinate.memClosure_iff_isInClosure` (tamnd/singularity-lean#1160). Part 1 is not in Lean.

*Proof.* (1) By Theorem 9.11.10, part 1, the swapped data have $\lambda'_2 = \sup\nu(t_1 - K_0(t_2)) < \infty$. Since $K_0 \subseteq K_0(t_2)$, we get $\lambda_1 = \sup\nu(t_1 - K_0) \le \lambda'_2 < \infty$. The swapped data lie in cell 4 (Theorem 9.11.10, part 3), so the same argument applies to them.

(2) If $\operatorname{dist}(y, K_0) = \infty$, then $y$ lies in the closure of $K_0$, which lies in $\operatorname{cl}(\emptyset)$. Conversely, let $\operatorname{dist}(y, K_0) < \infty$. Since $y \in N_2 \subseteq \hat F$, Proposition 9.8.6 gives $y \notin \operatorname{cl}(\emptyset)$.

(3a) This is Lemma 9.24.15 with $B = k(x, s_1)$, since $h(B) = N'$.

(3b) If $\operatorname{dist}(t, k(x, s_1)) = \infty$, then $t$ lies in the closure of $K_0(s_1)$, that is in $L_{s_1}$. And $L_{s_1} \subseteq \operatorname{cl}(s_1)$ (Lemma 9.8.2, part 4).

(3c) The field $N'$ is algebraic over $k(x, s_1)$, and $t$ is transcendental over $k(x, s_1)$. So $t$ is transcendental over $N'$. The field $N'(t)$ lies in $N_2$, so it has the value group $\Gamma$ and the residue field $k$ (Lemma 9.1.2), and $N'(t)/N'$ is immediate. By part (3a), $\operatorname{dist}(t, N') < \infty$. So Lemma 9.59.3 makes $t$ a t-element over $N'$. Now Lemma 9.6.1, part 1, in the big field gives $\nu(t - a) < \operatorname{dist}(t, N')$ for each $a$ algebraic over $N'$. Each element of $K_0(s_1)^{ac}$ is algebraic over $N'$. So $\operatorname{dist}(t, K_0(s_1)^{ac}) \le \operatorname{dist}(t, N') < \infty$, and $t \notin \operatorname{cl}(s_1)$ by Lemma 9.8.2, part 3.

(3d) The field $N_2$ has transcendence degree $2$ over $K_0$, and so has $K_0(s_1, t) \subseteq N_2$. So $F$ is algebraic over $K_0(s_1, t)$. Let $t \in \operatorname{cl}(s_1)$. The field $\operatorname{cl}(s_1)$ is algebraically closed (Lemma 9.8.2, part 1), and it contains $K_0(s_1)$ and $t$. So it contains $K_0(s_1, t)^{ac} \supseteq F$. Conversely, let $F \subseteq \operatorname{cl}(s_1)$. Then $N_2 \subseteq \operatorname{cl}(s_1)$, since $N_2$ is algebraic over $F$ and $\operatorname{cl}(s_1)$ is algebraically closed (or by Lemma 9.60.1). So $t \in \operatorname{cl}(s_1)$. $\square$

### Part B. (FD) wherever (C) fails

Theorem 9.59.4, part 2, proves (FD) for every first coordinate when $\tau = 2$, through Lemma 9.24.16. Section 9.59 also needs (FD) when $\tau = 1$. The next theorem shows that the real reason for (FD) is the failure of (C), and not $\tau = 2$. Where (C) holds, (FD) can fail (Example 9.81.4). But there M($F$) holds by Corollary 9.10.10, part 1, so nothing is lost for Target T5-R.

**Theorem 9.81.3 ((FD) where (C) fails).** Let the data be data of T5-R, and assume (NL). Then:

1. $\lambda_1 < \infty$;
2. $\operatorname{dist}(s_1, K_0) < \infty$ for every $s_1 \in N_2$ transcendental over $K_0$;
3. $\operatorname{dist}(t, k(x, s_1)) < \infty$ for every such $s_1$ and every $t \in \{t_1, t_2\}$ that is transcendental over $k(x, s_1)$.

So every $s_1 \in N_2$ transcendental over $K_0$ satisfies (FD). By Corollary 9.10.10, part 1, (NL) holds if and only if (C) fails. On (O), (NL) is part of Theorem 9.10.16, part 3. When $\tau(F) = 2$, (NL) is Proposition 9.8.8, part 1.

Status: a result of this project from the s1 research notes, checked by the referee report on them, with the repair R1 of the report. It is relative to Proposition 9.8.6, and the form with (C) is also relative to Corollary 9.10.10, part 1. As the repair R10 of the referee report on the cstep research notes asks, it replaces Corollary 4.6 of those notes.

Lean: with (NL) replaced by the weaker condition (NL') `Singularity.T5FirstCoordinate.IsNotAlgebraicOverClosure`, part 1 is `Singularity.T5FirstCoordinate.hasFiniteDistance_one`, part 2 is `Singularity.T5FirstCoordinate.hasFiniteDistance_first`, part 3 is `Singularity.T5FirstCoordinate.hasFiniteDistance_second`, and the conclusion (FD) is `Singularity.T5FirstCoordinate.hasFiniteDistances` (tamnd/singularity-lean#1160). Part 1 is also `Singularity.T5FirstCoordinate.hasFiniteDistance_one_of_not_isComplete`, from the failure of (C) in its Lean form (`Singularity.T4ClosureForm.IsCompleteOverFirstLevelIn`, at each $t \in \Omega$). These theorems use no named hypothesis. Corollary 9.10.10, part 1, which makes (NL) the failure of (C), is not in Lean.

*Proof.* We have $\operatorname{dist}(t_2, K_0) \le \operatorname{dist}(t_2, E) = \lambda_2 < \infty$, and $t_2$ is transcendental over $K_0$. So $t_2 \notin \operatorname{cl}(\emptyset)$ by Proposition 9.8.6.

(1) Let $\lambda_1 = \infty$. Then $t_1$ lies in the closure of $K_0$, which lies in $L_{t_2}$. So $F = K_0(t_1, t_2) \subseteq L_{t_2}$. Since $t_2 \in \hat F \setminus \operatorname{cl}(\emptyset)$, this contradicts (NL).

(2) Let $\operatorname{dist}(s_1, K_0) = \infty$. By Theorem 9.59.4, part 1, some $t \in \{t_1, t_2\}$ is transcendental over $k(x, s_1)$, and $N_2$ is algebraic over $k(x, s_1, t)$. The element $s_1$ lies in the closure of $K_0$, so $K_0(s_1, t) \subseteq L_t$. Hence $F$ is algebraic over $L_t$. Also $\operatorname{dist}(t, K_0) < \infty$: for $t = t_1$ by part 1, and for $t = t_2$ as shown above. So $t \notin \operatorname{cl}(\emptyset)$ by Proposition 9.8.6. This contradicts (NL).

(3) Let $t$ be transcendental over $k(x, s_1)$ with $\operatorname{dist}(t, k(x, s_1)) = \infty$. Then $t \in L_{s_1}$. By Theorem 9.59.4, part 1, $F$ is algebraic over $K_0(s_1, t) \subseteq L_{s_1}$. By part 2 and Proposition 9.8.6, $s_1 \notin \operatorname{cl}(\emptyset)$, and $s_1 \in N_2 \subseteq \hat F$. This contradicts (NL). $\square$

We note four consequences.

- Every field of (O) fails (C) (Definition 9.10.15). So on (O), with any $\tau$, every first coordinate satisfies (FD).
- Let $\tau(F) = 2$. Then $\lambda_2 < \infty$: otherwise $t_2$ lies in the closure $L_{t_1}$ of $E$, and $F \subseteq \operatorname{cl}(t_1)$. So data with $\tau = 2$ are data of T5-R, and Proposition 9.8.8, part 1, gives (NL). So Theorem 9.81.3 gives Theorem 9.59.4, part 2, again. The argument is the argument of Lemma 9.24.16 with $L_u$ in place of $\operatorname{cl}(u)$, and it does not use that lemma.
- If $\lambda_1 < \infty$, then $s_1 = t_1$ satisfies (FD) at every datum of T5-R. Indeed $\operatorname{dist}(t_1, K_0) = \lambda_1$, and $t_2$ is the only element of $\{t_1, t_2\}$ that is transcendental over $k(x, t_1)$, with $\operatorname{dist}(t_2, E) = \lambda_2 < \infty$.
- So (FD) fails at some first coordinate only if (C) holds. Then M($F$) holds (Corollary 9.10.10, part 1, and Theorem 9.10.9), and the failure does not matter for Target T5-R.

A witness of G-TERM$'$ on (O) satisfies (FIRST). Indeed, let $F$ lie in (O), and let $s_1$ satisfy (i) and (ii). Then $s_1$ satisfies (FD) by Theorem 9.81.3. The proof of Proposition 9.59.13, part 1, shows that $N_2/N'$ is separable, and with Corollary 9.59.5, part 1, it gives the equivalent form by Mac Lane's criterion. So $s_1$ satisfies (FIRST).

The next example shows that the hypothesis (NL) cannot be dropped, even with $\lambda_1 < \infty$.

**Example 9.81.4 ((FD) can fail at $\tau = 1$ where (C) holds).** Let $m \ge 2$. Let $H = k((u^\Gamma))$ be the Hahn field of Section 9.37, with $K_0$ embedded by the monomial embedding. Since $\Gamma$ has rational rank $m \ge 2$, it is dense in $\mathbb{R}$. So Theorem 9.37.2, part 3, gives $Y \in H$ transcendental over $K_0$ with $\operatorname{dist}(Y, K_0) < \infty$. Let $\hat K_0$ be the closure of $K_0$ in $H$. It contains the Laurent series field $k((x_1))$, so it has infinite transcendence degree over $K_0$. Take $c \in \hat K_0$ transcendental over $K_0(Y)$. Put
$$t_2 = Y, \qquad t_1 = Y^p + c, \qquad F = K_0(t_1, t_2) = K_0(Y, c).$$
Then:

1. $(x, t_1, t_2)$ are data of T5-R, with $\lambda_1 = p \cdot \operatorname{dist}(Y, K_0) < \infty$;
2. (C) holds at $V = t_2$, and $\tau(F) = 1$;
3. $s_1 = t_2$ and $s_1 = c$ fail (FD), and $s_1 = t_1$ satisfies (FD).

Status: an example of this project from the s1 research notes, checked by the referee report on them, with the repair R3 of the report. The report asks for $m \ge 1$. We ask for $m \ge 2$, because part 3 of Theorem 9.37.2 needs exponents in $\Gamma$ that increase strictly to a real number. Corollary 9.59.5, part 1, is applied to the example's own data with $s_1 = t_2$.

This statement is not in Lean.

*Proof.* (1) Each subfield of $H$ that contains $K_0$ has the value group $\Gamma$ and the residue field $k$, so it is immediate over $K_0$. The field $F = K_0(Y, c)$ has transcendence degree $2$ over $K_0$. If $t_1$ were algebraic over $K_0$, then $F = K_0(Y, t_1)$ would have transcendence degree $1$. So $t_1$ is transcendental over $K_0$, $t_2$ is transcendental over $E = K_0(t_1)$, and $F = E(t_2)$. So $(x, t_1, t_2)$ are data of Target T5. The element $c$ is a limit of $K_0$, so $\operatorname{dist}(Y^p + c, K_0) = \operatorname{dist}(Y^p, K_0)$. The field $K_0(Y)$ has the value group $\Gamma$, so Lemma 9.24.14 gives $\lambda_1 = p \cdot \operatorname{dist}(Y, K_0) < \infty$.

Now we show $\lambda_2 < \infty$. The element $c$ lies in the closure of $K_0$, so $L_{t_1} = L_{Y^p + c}$ is the closure of $K_0(Y^p)$. The field $L_Y^p$ is complete, and $L_Y^p(x)$ is a finite extension of it, so $L_Y^p(x)$ is complete. It contains $K_0(Y^p)$. So $L_{t_1} \subseteq L_Y^p(x)$. By Corollary 9.59.5, part 1, applied to the data $(x, t_1, t_2)$ with $s_1 = t_2 = Y$, the family $(x, Y)$ is a $p$-basis of the completion of $E_Y$, which is $L_Y$ (Lemma 9.8.2, part 4). So $Y \notin L_Y^p(x)$, and hence $Y \notin L_{t_1}$. Since $L_{t_1}$ is the closure of $E$, we get $\lambda_2 = \operatorname{dist}(t_2, E) < \infty$.

(2) The element $Y$ lies in $\hat F$, and $K_0(Y)/K_0$ is immediate. Also $Y \in L_Y$, $c \in \hat K_0 \subseteq L_Y$, and so $t_1 = Y^p + c \in L_Y$. So $F \subseteq L_Y$, which is (C) at $V = t_2$. Then $F \subseteq \operatorname{cl}(t_2)$, and $t_2 \notin \operatorname{cl}(\emptyset)$ by Proposition 9.8.6. So $\tau(F) = 1$.

(3) The element $t_1$ is transcendental over $k(x, Y)$, because $c$ is. It lies in $L_Y$, so $\operatorname{dist}(t_1, k(x, Y)) = \infty$, and $s_1 = t_2$ fails (FD). The element $c \in F$ is transcendental over $K_0$ with $\operatorname{dist}(c, K_0) = \infty$, so $s_1 = c$ fails (FD). The first coordinate $s_1 = t_1$ satisfies (FD) by the third consequence after Theorem 9.81.3. $\square$

The conclusion of Theorem 9.59.4, part 2, fails at $\tau = 1$ also with $\lambda_1 = \infty$: take the field of Example 9.8.7, part 2, with $s_1 = t_1$. Example 9.81.4 is a witness with $\lambda_1 < \infty$.

### Part C. The dichotomy and (FD) as a closure condition

From now on the closure of a first coordinate is the main tool. When $F \subseteq \operatorname{cl}(t_2)$ and $t_2 \notin \operatorname{cl}(t_1)$, the theorem "two against one" (Theorem 9.8.4) leaves only two closures for a first coordinate.

**Theorem 9.81.5 (the dichotomy).** Let the data be data of T5-R with $\lambda_1 < \infty$, $F \subseteq \operatorname{cl}(t_2)$ and $t_2 \notin \operatorname{cl}(t_1)$. Let $s_1 \in N_2$ be transcendental over $K_0$. Then $s_1 \notin \operatorname{cl}(\emptyset)$ and $\operatorname{dist}(s_1, K_0) < \infty$, and exactly one of the following holds.

- (a) $s_1 \in A(E)$. Then $\operatorname{cl}(s_1) = \operatorname{cl}(t_1)$, and $F \not\subseteq \operatorname{cl}(s_1)$.
- (b) $s_1$ is transcendental over $E$. Then $\operatorname{cl}(s_1) = \operatorname{cl}(t_2)$, and $F \subseteq \operatorname{cl}(s_1)$.

Status: a result of this project from the cstep research notes, checked by the referee report on them. The closure part of case (b) agrees with Theorem 9.79.1, part 2, and the proof here is independent of it.

Lean: `Singularity.T5FirstCoordinate.dichotomy`, with Theorem 9.8.4 as the hypothesis `Singularity.T5HenselDescent.TwoAgainstOne` (tamnd/singularity-lean#1160). It proves that $t_1 \in \operatorname{cl}(s_1)$, $s_1 \notin \operatorname{cl}(\emptyset)$ and $\operatorname{dist}(s_1, K_0) < \infty$, and that (a) $s_1$ is algebraic over $E$ and $F \not\subseteq \operatorname{cl}(s_1)$, or (b) $s_1$ is transcendental over $E$ and $F \subseteq \operatorname{cl}(s_1)$. The equalities $\operatorname{cl}(s_1) = \operatorname{cl}(t_1)$ and $\operatorname{cl}(s_1) = \operatorname{cl}(t_2)$ are not in Lean.

*Proof.* (a) The element $s_1$ is transcendental over $K_0$ and algebraic over $E = K_0(t_1)$. So $t_1$ is algebraic over $K_0(s_1)$, and $K_0(s_1)^{ac} = K_0(t_1)^{ac}$. Hence $\operatorname{cl}(s_1) = \operatorname{cl}(t_1)$. Since $t_2 \notin \operatorname{cl}(t_1)$, we get $F \not\subseteq \operatorname{cl}(s_1)$.

(b) The field $F$ is algebraic over $K_0(t_1, s_1)$, by transcendence degree. So $t_2 \in K_0(t_1, s_1)^{ac}$. By Lemma 9.60.1, $N_2 \subseteq \operatorname{cl}(t_2)$, so $s_1, t_1 \in \operatorname{cl}(t_2)$. If $s_1 \in \operatorname{cl}(t_1)$, then $K_0(t_1, s_1)^{ac} \subseteq \operatorname{cl}(t_1)$ by Lemma 9.8.2, part 1, so $t_2 \in \operatorname{cl}(t_1)$, which is excluded. So $s_1 \notin \operatorname{cl}(t_1)$. Theorem 9.8.4, applied to the pair $(t_1, s_1)$ with $u = t_2$, says that $t_1 \notin \operatorname{cl}(s_1)$ and $s_1 \notin \operatorname{cl}(t_1)$ cannot both hold. So $t_1 \in \operatorname{cl}(s_1)$. Then $t_2 \in K_0(t_1, s_1)^{ac} \subseteq \operatorname{cl}(s_1)$, so $F \subseteq \operatorname{cl}(s_1)$. From $t_2 \in \operatorname{cl}(s_1)$, Lemma 9.8.2, part 1, gives $\operatorname{cl}(s_1) = \operatorname{cl}(s_1, t_2) \supseteq \operatorname{cl}(t_2)$. From $s_1 \in \operatorname{cl}(t_2)$, it gives $\operatorname{cl}(s_1) \subseteq \operatorname{cl}(t_2)$. So $\operatorname{cl}(s_1) = \operatorname{cl}(t_2)$.

The two cases exclude each other, since $F \not\subseteq \operatorname{cl}(s_1)$ in case (a) and $F \subseteq \operatorname{cl}(s_1)$ in case (b). They cover all $s_1$, since $s_1$ is algebraic or transcendental over $E$. In both cases $t_1 \in \operatorname{cl}(s_1)$. If $s_1 \in \operatorname{cl}(\emptyset)$, then $\operatorname{cl}(s_1) = \operatorname{cl}(\emptyset)$ by Lemma 9.8.2, part 1, so $t_1 \in \operatorname{cl}(\emptyset)$. This contradicts Lemma 9.81.2, part 2, because $\operatorname{dist}(t_1, K_0) = \lambda_1 < \infty$. So $s_1 \notin \operatorname{cl}(\emptyset)$, and $\operatorname{dist}(s_1, K_0) < \infty$ by Lemma 9.81.2, part 2. $\square$

The proof uses no exchange. It uses only Theorem 9.8.4, which holds in every big field.

Next we read (FD) as a statement about closures. Part 3 shows that (FD) asks nothing more for both $t_1$ and $t_2$ than for one of them. Part 5 shows that the second case of the dichotomy, with (i), gives (C).

**Theorem 9.81.6 ((FD) as a closure condition).** Let the data be data of T5-R, let $s_1 \in N_2$ be transcendental over $K_0$, and put $N' = E_{s_1}$.

1. If $\lambda_1 < \infty$, $\operatorname{dist}(s_1, K_0) < \infty$ and $F \not\subseteq \operatorname{cl}(s_1)$, then $s_1$ satisfies (FD). This needs no (i).
2. Assume (i) and $\operatorname{dist}(s_1, K_0) < \infty$. Then $F \subseteq \operatorname{cl}(s_1)$ if and only if $N'$ is dense in $N_2$. The following are equivalent:
   - (FD);
   - $\lambda_1 < \infty$ and $F \not\subseteq \operatorname{cl}(s_1)$;
   - $\lambda_1 < \infty$ and $N'$ is not dense in $N_2$.
3. Assume (i) and $\operatorname{dist}(s_1, K_0) < \infty$. Then the following are equivalent:
   - every $t \in \{t_1, t_2\}$ that is transcendental over $k(x, s_1)$ has $\operatorname{dist}(t, k(x, s_1)) < \infty$;
   - when $N_2/N'$ is separable: every $t \in \{t_1, t_2\}$ such that $(x, s_1, t)$ is a $p$-basis of $N_2$ has $\operatorname{dist}(t, k(x, s_1)) < \infty$;
   - some $t \in \{t_1, t_2\}$ that is transcendental over $k(x, s_1)$ has $\operatorname{dist}(t, k(x, s_1)) < \infty$.
4. Let $\lambda_1 < \infty$, and let $s_1$ satisfy (i) with $\operatorname{dist}(s_1, K_0) < \infty$. If $\tau(F) = 2$, or if $[\hat F : \hat F^p] = p^{m + 2}$, then $s_1$ satisfies (FD).
5. Let the data be as in Theorem 9.81.5, and let $s_1$ be in case (b) and satisfy (i). Then $N'$ is dense in $N_2$, (FD) fails, $N_2/N'$ is separable, $[\hat F : \hat F^p] = p^{m + 1}$, and (C) holds at $V = s_1$. So this case does not occur when (C) fails, and in particular it does not occur on (O).

Status: a result of this project from the cstep research notes, checked by the referee report on them, with the repairs R4 (part 3, second item) and R17 (part 5) of the report.

Lean: part 1 is `Singularity.T5FirstCoordinate.hasFiniteDistances_of_not_isInClosure` (tamnd/singularity-lean#1160). Of part 5, `Singularity.T5FirstCoordinate.isCompleteOverFirstLevelIn_of_isInClosure` proves that $N'$ is dense in $N_2$, in the form that each element of $N_2$ is dense over $k(x, s_1)$, and that (C) holds at $V = s_1$, so (FD) fails (tamnd/singularity-lean#1160). It takes case (b) in the form $F \subseteq \operatorname{cl}(s_1)$. It uses Lemma 9.59.2, part 2, and Corollary 9.59.5, part 1, as the hypotheses `Singularity.T5FirstLevel.DenseImmediateRoot` and `Singularity.T5FirstLevel.CompletionRootClosed`. The claims of part 5 on separability and on $[\hat F : \hat F^p]$, and parts 2 to 4, are not in Lean.

*Proof.* (1) Let $t \in \{t_1, t_2\}$ be transcendental over $k(x, s_1)$. If $t \in \operatorname{cl}(s_1)$, then $F \subseteq \operatorname{cl}(s_1)$ by Lemma 9.81.2, part 3(d), which is excluded. So $t \notin \operatorname{cl}(s_1)$, and Lemma 9.81.2, part 3(b), gives $\operatorname{dist}(t, k(x, s_1)) < \infty$. With $\lambda_1 < \infty$ and $\operatorname{dist}(s_1, K_0) < \infty$ this is (FD).

(2) By Corollary 9.59.5, part 2, $N'$ is algebraically maximal. Let $F \subseteq \operatorname{cl}(s_1)$, and let $j \in \{1, 2\}$. If $t_j$ is algebraic over $k(x, s_1)$, then $t_j \in N'$, because $N'$ is relatively algebraically closed in $N_2$ (Corollary 9.59.5, part 3). If $t_j$ is transcendental over $k(x, s_1)$, then $t_j \in \operatorname{cl}(s_1)$, so Lemma 9.81.2, parts 3(c) and 3(a), give $\operatorname{dist}(t_j, N') = \infty$. In both cases $t_j$ lies in the completion $\hat N'$ of $N'$. So $F \subseteq \hat N'$. The field $\hat N'$ is closed in $\mathbb{M}_0$, so $\hat F \subseteq \hat N'$, and $N_2 \subseteq \hat F \subseteq \hat N'$. So $N'$ is dense in $N_2$. Conversely, let $N'$ be dense in $N_2$. Then $F \subseteq \hat N' = L_{s_1} \subseteq \operatorname{cl}(s_1)$ (Lemma 9.8.2, part 4).

Now the equivalences. Let (FD) hold. Then $\lambda_1 < \infty$. By Theorem 9.59.4, part 1, some $t_j$ is transcendental over $k(x, s_1)$. Its distance to $k(x, s_1)$ is finite, so $t_j \notin \operatorname{cl}(s_1)$ by Lemma 9.81.2, part 3(c). So $F \not\subseteq \operatorname{cl}(s_1)$. The converse is part 1. The third item is the second one by the first claim of part 2.

(3) By Lemma 9.81.2, parts 3(b), 3(c) and 3(d), an element $t \in \{t_1, t_2\}$ that is transcendental over $k(x, s_1)$ has a finite distance to $k(x, s_1)$ if and only if $F \not\subseteq \operatorname{cl}(s_1)$. This condition does not depend on $t$. By Theorem 9.59.4, part 1, at least one such $t$ exists. So the first and the third item are both equivalent to $F \not\subseteq \operatorname{cl}(s_1)$.

For the second item, let $N_2/N'$ be separable. We show that some $t \in \{t_1, t_2\}$ makes $(x, s_1, t)$ a $p$-basis of $N_2$, and that each such $t$ is transcendental over $k(x, s_1)$. The family $(x, s_1)$ is a $p$-basis of $N'$ (Corollary 9.59.5, part 1). By Mac Lane's criterion, as in the proof of Proposition 9.59.13, part 1, it stays $p$-independent in $N_2$. The family $(x, t_1, t_2)$ is a $p$-basis of $N_2$ (Lemma 9.6.6, part 3), so $[N_2 : N_2^p] = p^{m + 2}$. The $p$-independent sets of $N_2$ satisfy the exchange property of a matroid, so we can complete $(x, s_1)$ to a $p$-basis by elements of $(x, t_1, t_2)$. One element is missing, and it is not one of the $x_i$. So it is $t_1$ or $t_2$. Now let $(x, s_1, t)$ be a $p$-basis of $N_2$. If $t$ were algebraic over $k(x, s_1)$, then $t \in N'$ by Corollary 9.59.5, part 3. So $t \in N'^p(x, s_1) \subseteq N_2^p(x, s_1)$, against $p$-independence. So $t$ is transcendental over $k(x, s_1)$, and the second item is equivalent to $F \not\subseteq \operatorname{cl}(s_1)$ as well.

(4) If $\tau(F) = 2$, this is Theorem 9.59.4, part 2, or Theorem 9.81.3 with Proposition 9.8.8, part 1. Let $[\hat F : \hat F^p] = p^{m + 2}$. By Proposition 9.24.13, part 1, this is the grading at the second level. Suppose $F \subseteq \operatorname{cl}(s_1)$. By part 2, $N'$ is dense in $N_2$, so $\hat N' = \hat F$. But $(x, s_1)$ is a $p$-basis of $\hat N'$ (Corollary 9.59.5, part 1), so $[\hat F : \hat F^p] = p^{m + 1}$, a contradiction. So $F \not\subseteq \operatorname{cl}(s_1)$, and part 2 gives (FD).

(5) By Theorem 9.81.5, $\operatorname{dist}(s_1, K_0) < \infty$, and in case (b) $F \subseteq \operatorname{cl}(s_1)$. By part 2, $N'$ is dense in $N_2$ and (FD) fails. So $N_2 \subseteq \hat F = \hat N'$. The $p$-basis $(x, s_1)$ of $\hat N'$ (Corollary 9.59.5, part 1) is $p$-independent in $\hat N'$, so it is $p$-independent in the subfield $N_2$. By Mac Lane's criterion, $N_2/N'$ is separable. Also $[\hat F : \hat F^p] = [\hat N' : \hat N'^p] = p^{m + 1}$. Finally, $s_1 \in \hat F$, $K_0(s_1)/K_0$ is immediate, and $F \subseteq \hat N' = L_{s_1}$. This is (C) at $V = s_1$. $\square$

### Part D. The part that is not bi-closed

In Setting NB the dichotomy and Theorem 9.81.6, part 5, leave one kind of first coordinate with (i). The route of Section 9.59 then collapses to one condition on the field $A(E)$.

**Theorem 9.81.7 (the first coordinate in Setting NB).** Let the data be in Setting NB. Let $s_1 \in N_2$ be transcendental over $K_0$, and put $N' = E_{s_1}$. The following are equivalent:

- (a) $s_1$ satisfies (FIRST);
- (b) $s_1$ satisfies (i);
- (c) $A(E) = E_{s_1}$, and $A(E)$ is algebraically maximal.

If they hold, then:

1. $N_2 = h(N'(t_2))$, so (ii) holds with $s = t_2$;
2. $N_2/N'$ is separable;
3. the element $t$ of Proposition 9.59.14, part 1, is $t_2$, and $N'' = h(k(x, s_1, t_2)) = N_2$;
4. every tower of Theorem 9.59.22, part 1, for $s_1$ has length $0$, so $s_1$ has a tower that satisfies (TOWER), and (TERM-1) holds at $F$;
5. $t_2$ is a t-element over $N'$, $(s_1, t_2)$ is a henselian good pair for $N_2$, and (TERM) holds at $F$;
6. $A(E) = N_1(s_1)$, and FIN holds at $E$.

In particular, in Setting NB, (S1)$_F$, (TERM-1) at $F$ and (AM$_E$) are equivalent, and every $s_1$ with (i) lies in $A(E)$.

Status: a result of this project from the s1 research notes, checked by the referee report on them, with the repair R9 of the report, merged with Corollary 4.5 of the cstep research notes, checked by the referee report on them, with the repairs R5 and R17 of that report.

Lean: Setting NB is `Singularity.T5FirstCoordinate.IsSettingNB`, with the failure of (C) in its Lean form (`Singularity.T4ClosureForm.IsCompleteOverFirstLevelIn`, at each $t \in \Omega$). The equivalence of (a) and (b) is `Singularity.T5FirstCoordinate.isFirst_iff_isSepAlgMaximal`. The equivalence of (b) and (c) is `Singularity.T5FirstCoordinate.isSepAlgMaximal_iff_isAMAt`, with `Singularity.T5FirstCoordinate.isAMAt_of_isSepAlgMaximal` for (b) $\Rightarrow$ (c). Part 1, in the form (ii) with $s = t_2$, is `Singularity.T5FirstCoordinate.hasSecondGenerator_of_isAMAt`. Part 5, the henselian good pair $(s_1, t_2)$, is `Singularity.T5FirstCoordinate.isHenselianGoodPair_of_isAMAt`. Of part 6, the claim that FIN holds at $E$ is `Singularity.T5FirstCoordinate.finAtE_of_isAMAt`. The last claim is in Lean for (S1)$_F$ and (AM$_E$), in the form that some first coordinate satisfies (FIRST) if and only if (AM$_E$) holds at some first coordinate (`Singularity.T5FirstCoordinate.exists_isFirst_iff_exists_isAMAt`). All are in tamnd/singularity-lean#1160. The equivalences and the last claim use three hypotheses: `Singularity.T5HenselDescent.TwoAgainstOne` (Theorem 9.8.4), `Singularity.T5FirstLevel.DenseImmediateRoot` (Lemma 9.59.2, part 2) and `Singularity.T5FirstLevel.CompletionRootClosed` (Corollary 9.59.5, part 1). The equivalence of (a) and (b), and the last claim, also use `Singularity.T5FirstCoordinate.SeparableOverFirstLevelOfGenerator` (Proposition 9.59.13, part 1, with Mac Lane's criterion). Parts 1, 5 and 6 use no named hypothesis. Parts 2 to 4, the equality $A(E) = N_1(s_1)$ of part 6, and the claims on (TERM-1) and (TERM) are not in Lean.

*Proof.* By Theorem 9.81.3, $\lambda_1 < \infty$, and every first coordinate satisfies (FD) and has a finite distance to $K_0$. So Theorem 9.81.5 applies to $s_1$.

(a) $\Rightarrow$ (b). This holds by definition.

(b) $\Rightarrow$ (c). By Corollary 9.59.5, part 2, $N'$ is algebraically maximal. By Theorem 9.81.6, part 2, (FD) gives $F \not\subseteq \operatorname{cl}(s_1)$. So $s_1$ is not in case (b) of Theorem 9.81.5, and $s_1 \in A(E)$. Since $s_1$ is transcendental over $K_0$, $t_1$ is algebraic over $K_0(s_1)$. So $E$ and $k(x, s_1)$ are algebraic over each other, and $A(E) = A(k(x, s_1))$ by Lemma 9.7.3, part 1. This field contains $N'$, and it is algebraic over $N'$. It lies in $N_2$, so it is immediate over $N'$ (Lemma 9.1.2). Since $N'$ is algebraically maximal, $A(E) = N'$.

(c) $\Rightarrow$ (a), with parts 1 to 3. An algebraically maximal field is separable-algebraically maximal, so (i) holds. (FD) holds, as said above. We show part 1. The element $t_1$ lies in $E \subseteq A(E) = N'$. So $N'(t_2) \supseteq K_0(t_1, t_2) = F$, and $h(N'(t_2)) \supseteq N_2$. The converse inclusion holds because $N_2$ is henselian and contains $N'(t_2)$. So $N_2 = h(N'(t_2))$. We show part 2. The element $t_2$ is transcendental over $E$, and $N'$ is algebraic over $E$, so $t_2$ is transcendental over $N'$. So $N'(t_2)/N'$ is purely transcendental, hence separable. The henselization $N_2/N'(t_2)$ is separable algebraic [EP]. So $N_2/N'$ is separable, and $s_1$ satisfies (FIRST). We show part 3. Now Proposition 9.59.14 applies. The family $(x, s_1)$ is a $p$-basis of $N'$ (Corollary 9.59.5, part 1). So $t_1 \in N' = N'^p(x, s_1) \subseteq N_2^p(x, s_1)$, and $(x, s_1, t_1)$ is not $p$-independent in $N_2$. Proposition 9.59.14, part 1, gives some $t \in \{t_1, t_2\}$ with $(x, s_1, t)$ a $p$-basis of $N_2$. So $t = t_2$, and $N'' = h(N'(t_2)) = N_2$ by part 1.

(4) A tower of Theorem 9.59.22, part 1, runs from $L_0 = N''(y)$ to $L_n = N_2(y)$. By part 3, $L_0 = L_n$. Each step of the tower is a defect extension of degree $p$. So $n = 0$. A tower with no step satisfies (TOWER), so (TERM-1) holds at $F$.

(5) By Theorem 9.81.3, part 3, and Lemma 9.81.2, part 3(a), $\operatorname{dist}(t_2, N') = \operatorname{dist}(t_2, k(x, s_1)) < \infty$. The element $t_2$ is transcendental over $N'$, and $N'(t_2)/N'$ is immediate. Since $N'$ is algebraically maximal, Lemma 9.59.3 makes $t_2$ a t-element over $N'$. So $t_2$ is good over $N' = h(k(x, s_1))$. Also $t_2$ is transcendental over $k(x, s_1)$, and $N_2 = h(N'(t_2)) = h(k(x, s_1, t_2))$. So $(s_1, t_2)$ is a henselian good pair for $N_2$ (Definition 9.24.17, part 1). Then the conclusion of (TERM) holds, so (TERM) holds at $F$.

(6) The field $N_1(s_1)$ is finite over the henselian field $N_1$, since $s_1$ is algebraic over $E$. So it is henselian. It contains $k(x, s_1)$, so it contains $N'$. Conversely, $N_1 \subseteq A(E) = N'$ and $s_1 \in N'$, so $N_1(s_1) \subseteq N'$. Hence $A(E) = N' = N_1(s_1)$, and $[A(E) : N_1] = [N_1(s_1) : N_1] < \infty$.

The last paragraph. If (S1)$_F$ holds at $s_1$, then part 4 gives (TERM-1). If (TERM-1) holds, some $s_1$ satisfies (FIRST), and $\lambda_1 < \infty$, so (S1)$_F$ holds. The equivalence of (a) and (c) shows that (S1)$_F$ is (AM$_E$). Finally, the step (b) $\Rightarrow$ (c) shows that each $s_1$ with (i) lies in $A(E)$. $\square$

So in Setting NB the tower of Theorem 9.59.22 never climbs, and (C-step) is never evaluated. Every first coordinate with (i) is of the first kind of Theorem 9.81.5. The second kind, with (i), fails (FD), and by Theorem 9.81.6, part 5, it does not occur where (C) fails, in particular on (O). The first kind needs FIN at $E$.

The next proposition shows that FIN at $E$ is needed even for (TERM) itself, which asks only for some henselian good pair. It extends Theorem 9.79.2 from $F_{ex}$ to all of Setting NB.

**Proposition 9.81.8 (a henselian good pair in Setting NB).** Let the data be in Setting NB. Let $(t'_1, t'_2)$ be a henselian good pair for $N_2$, and put $B = k(x, t'_1)$.

1. $t'_1$ is transcendental over $K_0$. The element $t'_2$ is of transcendental type over $B$ and not dense over $B$. So $t'_2 \notin \operatorname{cl}(t'_1)$.
2. $t'_1 \in A(E)$, and $\operatorname{cl}(t'_1) = \operatorname{cl}(t_1)$.
3. $A(E) = h(B) = E_{t'_1}$, and $t'_2$ is a t-coordinate of $N_2$ over $A(E)$.
4. $A(E) \subseteq N_1(t'_1)$, so FIN holds at $E$.

Conversely, let $t'_1 \in N_2$ be transcendental over $K_0$ with $A(E) = E_{t'_1}$, and let $t'_2$ be a t-coordinate of $N_2$ over $A(E)$. Then $(t'_1, t'_2)$ is a henselian good pair for $N_2$. So $N_2$ has a henselian good pair if and only if $A(E) = E_{t'_1}$ for some $t'_1 \in N_2$ transcendental over $K_0$ and $N_2$ has a t-coordinate over $A(E)$.

Status: a result of this project from the s1 research notes, checked by the referee report on them, with the repairs R6 and R8 of the report. It is Remark 4.9 of the cstep research notes with the repair R7 of the referee report on those notes. It is relative to Theorem 9.4.10, part A4. Lemma 9.7.3, part 4, is an equivalent citation for part 3.

This statement is not in Lean.

*Proof.* (1) The field $N_2 = h(k(x, t'_1, t'_2))$ has transcendence degree $m + 2$ over $k$. So $t'_1$ is transcendental over $K_0$. The element $t'_2$ is good over $h(B)$, so it is good over $B$ (Lemma 9.24.15). Suppose that $t'_2$ is dense over $B$. Then $t'_2 \in L_{t'_1}$, and $N_2$ is algebraic over $K_0(t'_1, t'_2) \subseteq L_{t'_1}$. By Theorem 9.81.3, part 2, and Lemma 9.81.2, part 2, $t'_1 \notin \operatorname{cl}(\emptyset)$. So $F$ is algebraic over $L_{t'_1}$ with $t'_1 \in \hat F \setminus \operatorname{cl}(\emptyset)$, and (C) holds by Corollary 9.10.10, part 1. This is excluded in Setting NB. So $t'_2$ is of transcendental type over $B$ with $\operatorname{dist}(t'_2, B) < \infty$. By Lemma 9.6.1, part 1, $\nu(t'_2 - a) < \operatorname{dist}(t'_2, B)$ for each $a$ algebraic over $B$. So $\operatorname{dist}(t'_2, K_0(t'_1)^{ac}) < \infty$, and $t'_2 \notin \operatorname{cl}(t'_1)$ by Lemma 9.8.2, part 3.

(2) By Theorem 9.81.3, part 1, $\lambda_1 < \infty$, so Theorem 9.81.5 applies to $t'_1$. In case (b), $F \subseteq \operatorname{cl}(t'_1)$. Then $N_2 \subseteq \operatorname{cl}(t'_1)$ by Lemma 9.60.1, so $t'_2 \in \operatorname{cl}(t'_1)$, against part 1. So case (a) holds: $t'_1 \in A(E)$ and $\operatorname{cl}(t'_1) = \operatorname{cl}(t_1)$.

(3) By part 2, $B$ and $E$ are algebraic over each other, so $A(E) = A(B)$ (Lemma 9.7.3, part 1). Apply Theorem 9.4.10 with $H = N_2$, the subfield $B$ and $\eta = t'_2$. The field $N_2$ is henselian of rank one, $t'_2$ is transcendental over $B$ and of transcendental type over $B$, and it is not dense over $B$. Here $h_H(B) = h(B)$ and $h_H(B(t'_2)) = N_2$. Part A4 says that $h(B)$ is relatively algebraically closed in $N_2$. So $A(B) = h(B)$. By Lemma 9.24.15, $t'_2$ has a finite distance and the transcendental type over $h(B)$. So $t'_2$ is a t-element over $A(E) = h(B)$. Since $h(B)(t'_2) \supseteq B(t'_2)$, we get $N_2 = h(A(E)(t'_2))$, and $N_2/A(E)$ is immediate. So $t'_2$ is a t-coordinate of $N_2$ over $A(E)$. The state $(B, k(x, t'_2))$ of Section 9.7 is good on side 1, so Lemma 9.7.3, part 4, gives $A(B) = h(B)$ as well.

(4) The element $t'_1$ is algebraic over $E$, so $N_1(t'_1)$ is finite over $N_1$ and henselian. It contains $B$, so it contains $h(B) = A(E)$. So $[A(E) : N_1] \le [N_1(t'_1) : N_1] < \infty$.

For the converse, put $B = k(x, t'_1)$, so $A(E) = h(B)$. By Lemma 9.6.1, part 1, a t-element over a field is transcendental over it: otherwise we could take $a = t'_2$ there. So $t'_2$ is transcendental over $h(B)$, and hence over $B$. It is of transcendental type over $h(B)$, so it is good over $h(B)$. Finally $N_2 = h(h(B)(t'_2)) = h(k(x, t'_1, t'_2))$. So $(t'_1, t'_2)$ is a henselian good pair for $N_2$. $\square$

With Theorem 9.71.8, part 5, Proposition 9.81.8 shows again that $F_{ex}^h$ has no henselian good pair. Corollary 9.79.3 proves this without Theorem 9.4.10, through Proposition 9.71.13 and Theorem 9.8.4. By Proposition 9.20.6, a field lies in cell 4 if and only if no good pair generates it.

**Corollary 9.81.9 ((TERM) and (S1) in Setting NB).** Let the data be in Setting NB.

1. $\lambda_1 < \infty$. If $t_2$ has the transcendental type over $N_1$, then $(t_1, t_2)$ is a henselian good pair. So (TERM) holds at $F$ if and only if $N_2$ has a henselian good pair.
2. (S1)$_F$ holds if and only if (TERM) holds at $F$ and $A(E)$ is algebraically maximal.

Status: a result of this project from the s1 research notes, checked by the referee report on them, with the repair R10 of the report. The direction from (TERM) to (S1)$_F$ in part 2 is relative to Theorem 9.4.10, through Proposition 9.81.8.

This statement is not in Lean.

*Proof.* (1) By Theorem 9.81.3, part 1, $\lambda_1 < \infty$. The element $t_2$ is transcendental over $N_1$, and $\operatorname{dist}(t_2, N_1) = \lambda_2 < \infty$ (Lemma 9.24.15). So the approximation type of $t_2$ over $N_1$ is algebraic or transcendental. If it is algebraic, then (TERM) at $F$ says that $N_2$ has a henselian good pair. If it is transcendental, then $t_2$ is good over $N_1 = h(k(x, t_1))$, and $N_2 = h(k(x, t_1, t_2))$, so $(t_1, t_2)$ is a henselian good pair. In this case (TERM) holds, because its hypothesis fails, and $N_2$ has a henselian good pair. So in both cases (TERM) holds if and only if $N_2$ has a henselian good pair.

(2) Let (S1)$_F$ hold at $s_1$. Theorem 9.81.7, part 5, gives (TERM), and the equivalence (a) $\Leftrightarrow$ (c) there shows that $A(E) = E_{s_1}$ is algebraically maximal. Conversely, let (TERM) hold, and let $A(E)$ be algebraically maximal. By part 1, $N_2$ has a henselian good pair $(t'_1, t'_2)$. By Proposition 9.81.8, $A(E) = E_{t'_1}$, with $t'_1$ transcendental over $K_0$. So condition (c) of Theorem 9.81.7 holds for $s_1 = t'_1$, and $t'_1$ satisfies (FIRST). With $\lambda_1 < \infty$ this is (S1)$_F$. $\square$

So on the part of (O) with $\tau = 1$ that is not bi-closed, (S1) is exactly (TERM) together with the algebraic maximality of $A(E)$, the relative algebraic closure of $N_1$ in $N_2$. The next corollary replaces (TERM) by FIN at $E$, relative to Theorem 4.1.2.

**Corollary 9.81.10 ((S1) as FIN with maximality).** Let the data be in Setting NB. Then (S1)$_F$ holds if and only if FIN holds at $E$ and $A(E)$ is algebraically maximal.

Status: a result of this project from the s1 research notes, checked by the referee report on them. The direction from FIN to (S1)$_F$ is relative to Theorem 4.1.2, through Proposition 9.24.26, part 2.

This statement is not in Lean.

*Proof.* Let (S1)$_F$ hold at $s_1$. By Theorem 9.81.7, $A(E) = E_{s_1}$ is algebraically maximal, and FIN holds at $E$ (part 6). Conversely, let FIN hold at $E$, and let $A(E)$ be algebraically maximal. Then $A(E)$ is a finite extension of $N_1$, and it is immediate over $N_1$, since it lies in $N_2$. By Theorem 9.81.3, part 1, $\operatorname{dist}(t_1, K_0) = \lambda_1 < \infty$, and $K_0(t_1)/K_0$ is immediate. Condition (C1) of Proposition 9.24.26 holds, because $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i)$ (Definition 9.1.1). Apply Proposition 9.24.26, part 2, with $s_0 = t_1$, $N' = N_1$ and $L' = A(E)$. It gives $V \in A(E)$, transcendental over $K_0$, with $A(E) = h(k(x, V)) = E_V$ and $\operatorname{dist}(V, K_0) < \infty$. So condition (c) of Theorem 9.81.7 holds for $s_1 = V$, and $V$ satisfies (FIRST). With $\lambda_1 < \infty$ this is (S1)$_F$. $\square$

FIN at $E$ is a statement about the first level only: $A(E)$ is the relative algebraic closure of $N_1$ in $N_2$. It is not the FIN at $k(x, t_2)$ of Theorem 9.46.5, part 4. The conditions of (O) other than the absence of a datum of Theorem 9.4.6 do not give FIN at $E$: the field $F_{ex}$ is in cell 4, fails (C), has $\tau = 1$, is not bi-closed, and fails FIN at $E$ (Theorem 9.81.13). At $F_{ex}$ the remaining condition of (O) is the failure of M (Corollary 9.71.11, parts 2 and 3). So a proof of FIN at $E$ on the part of (O) with $\tau = 1$ that is not bi-closed would prove M($F_{ex}$) on the way.

### Part E. The bi-closed part and exchange

On the bi-closed part, the dichotomy does not apply, since $t_2 \in \operatorname{cl}(t_1)$. Here a first coordinate with (i) has a closure strictly between $\operatorname{cl}(\emptyset)$ and $\operatorname{cl}(t_1) = \operatorname{cl}(t_2)$, and this breaks exchange.

**Proposition 9.81.11 ((i) on the bi-closed part breaks exchange).** Let the data be data of T5-R with bi-closed data, and let (C) fail. Let $s_1 \in N_2$ be transcendental over $K_0$ and satisfy (i). Then:

1. $s_1 \in \operatorname{cl}(t_1) \cap \operatorname{cl}(t_2) \setminus \operatorname{cl}(\emptyset)$;
2. $s_1 \notin A(E) \cup A(k(x, t_2))$;
3. $t_1, t_2 \notin \operatorname{cl}(s_1)$.

So exchange fails inside $F^h$ at $(s_1, t_2)$ and at $(s_1, t_1)$.

Status: a result of this project from the cstep research notes, checked by the referee report on them. It is Proposition E of the s1 research notes, checked by the referee report on them, where Theorem 9.81.3 removes the hypothesis (FD).

This statement is not in Lean.

*Proof.* By Theorem 9.81.3, $s_1$ satisfies (FD), and $\operatorname{dist}(s_1, K_0) < \infty$. By Theorem 9.81.6, part 2, $F \not\subseteq \operatorname{cl}(s_1)$.

(1) Since $F \subseteq \operatorname{cl}(t_j)$ for $j = 1, 2$, Lemma 9.60.1 gives $s_1 \in N_2 \subseteq \operatorname{cl}(t_j)$. By Lemma 9.81.2, part 2, $s_1 \notin \operatorname{cl}(\emptyset)$.

(2) Suppose that $s_1$ is algebraic over $K_0(t_j)$. Then $K_0(s_1)^{ac} = K_0(t_j)^{ac}$, as in case (a) of Theorem 9.81.5, so $\operatorname{cl}(s_1) = \operatorname{cl}(t_j) \supseteq F$. This is excluded.

(3) Suppose that $t_j \in \operatorname{cl}(s_1)$. Then $\operatorname{cl}(s_1) = \operatorname{cl}(s_1, t_j) \supseteq \operatorname{cl}(t_j) \supseteq F$ by Lemma 9.8.2, part 1. This is excluded.

So $s_1 \in \operatorname{cl}(t_2) \setminus \operatorname{cl}(\emptyset)$ and $t_2 \notin \operatorname{cl}(s_1)$, and the same holds with $t_1$. Both pairs lie in $F^h = N_2$. $\square$

**Corollary 9.81.12 ((FIRST) and exchange on (O) with $\tau = 1$).**

1. Let $F$ lie in (O1), and let $s_1$ satisfy (FIRST). Then exchange fails inside $F^h$ at $(s_1, t_2)$. This holds whether the data are bi-closed or not. If they are not bi-closed, exchange also fails at $(t_1, t_2)$, and this needs no (FIRST) (Proposition 9.71.2, part 6).
2. Assume (EX-O). Then no field of (O) with $\tau = 1$ has a first coordinate with (i). So (S1)$_F$ holds at every field of (O) with $\tau = 1$ if and only if (TERM) holds at every such field, and if and only if (O) has no field with $\tau = 1$.

Status: a result of this project from the cstep research notes, checked by the referee report on them, with the repair R6 of the report. Part 2 uses Theorem 9.81.3 in place of (FD), as in the s1 research notes, checked by the referee report on them. The equivalence with (TERM) in part 2 also follows from Corollary 9.66.14, part 2, and Proposition 9.71.2, part 4.

This statement is not in Lean.

*Proof.* (1) If the data are bi-closed, this is Proposition 9.81.11. If not, then $F$ lies in Setting NB, since (C) fails on (O). By Theorem 9.81.7, $s_1 \in A(E)$, so Theorem 9.81.5, case (a), gives $\operatorname{cl}(s_1) = \operatorname{cl}(t_1)$ and $s_1 \notin \operatorname{cl}(\emptyset)$. Also $s_1 \in N_2 \subseteq \operatorname{cl}(t_2)$ by Lemma 9.60.1. And $t_2 \notin \operatorname{cl}(t_1) = \operatorname{cl}(s_1)$. So exchange fails at $(s_1, t_2)$. For the pair $(t_1, t_2)$: $t_1 \in F \subseteq \operatorname{cl}(t_2)$, $t_1 \notin \operatorname{cl}(\emptyset)$ by Theorem 9.81.3, part 1, and Lemma 9.81.2, part 2, and $t_2 \notin \operatorname{cl}(t_1)$.

(2) By Corollary 9.66.14, part 1, (EX-O) implies (N1). So the data of each field of (O) with $\tau = 1$ are bi-closed. If such a field had a first coordinate with (i), Proposition 9.81.11 would give a pair of $F^h$ where exchange fails, against (EX-O). So no such field has a first coordinate with (i), and (S1)$_F$ fails at each of them. Hence (S1) at every field of (O) with $\tau = 1$ holds if and only if there is no such field. By Proposition 9.71.2, part 4, under (EX-O), (TERM) at every such field holds if and only if there is no such field. $\square$

### Part F. The field $F_{ex}$

We now apply the results to the field $F_{ex}$ of Section 9.71. One might expect the tower of Theorem 9.59.22 to break at some step of $F_{ex}$. It breaks one level earlier: no first coordinate of $F_{ex}$ has (i).

**Theorem 9.81.13 (the field $F_{ex}$ has no first coordinate with (i)).** Let $F = F_{ex}$, with the data $(x, t_1, t_2)$ of Setting 9.71.6. These data lie in Setting NB, with no swap.

1. Every $s_1 \in N_2$ transcendental over $K_0$ satisfies (FD). No such $s_1$ satisfies (i).
2. No $s_1$ satisfies (FIRST). So $F_{ex}$ has no tower of Theorem 9.59.22, and (S1) and (TERM-1) fail at $F_{ex}$.
3. No $s_1$ satisfies (i) and (ii). So G-TERM$'$ fails at $F_{ex}$, and Question 9.48.12 has the answer no at $F_{ex}$.
4. Question 9.59.28 has the answer no at $F_{ex}$.
5. Question 9.7.4, part 1, has the answer no in each of its three forms: at $U = E$, at $U = k(x, t_2)$, and at $U = k(x, u)$ for $u = t_1$.
6. Each of the following statements implies M($F_{ex}$):
   - (S1) at each field of (O) with $\tau = 1$;
   - (TERM-1) at each field of (O) with $\tau = 1$;
   - FIN at $E$ at each field of (O1) whose data are not bi-closed;
   - a positive answer to Question 9.81.14.

Status: a result of this project from the cstep research notes, checked by the referee report on them, with the repairs R12, R16 and R18 of the report, merged with Theorem B of the s1 research notes, checked by the referee report on them, with the repairs R5 and R7 of that report. Parts 1 to 3 rest only on Theorems 9.71.8 and 9.71.9 and on the results above. Parts 4 to 6 also use Corollary 9.79.3. Part 3 removes the relativity to Lemma 2.6.11 of Proposition 9.79.13, part 6.

Lean: for a field with (F1) to (F4) (`Singularity.T5ExchangeFailure.IsExchangeFailureField`), the second claim of part 1, that no $s_1$ satisfies (i), is `Singularity.T5FirstCoordinate.not_isSepAlgMaximal_of_isExchangeFailureField`. The first claim of part 2, that no $s_1$ satisfies (FIRST), is `Singularity.T5FirstCoordinate.not_isFirst_of_isExchangeFailureField`. The first claim of part 3, that no $s_1$ satisfies (i) and (ii), is `Singularity.T5FirstCoordinate.not_isSepAlgMaximal_and_hasSecondGenerator` (tamnd/singularity-lean#1160). They use the hypotheses `Singularity.T5HenselDescent.TwoAgainstOne`, `Singularity.T5FirstLevel.DenseImmediateRoot` and `Singularity.T5FirstLevel.CompletionRootClosed`. The construction of $F_{ex}$ is not in Lean. The claim (FD) of part 1, the other claims of parts 2 and 3, and parts 4 to 6 are not in Lean.

*Proof.* The data are data of T5-R with $\lambda_1 = \zeta < \infty$ (Theorem 9.71.8, part 4). Condition (C) fails (Theorem 9.71.9, part 4). Also $F \subseteq \operatorname{cl}(t_2)$ (Theorem 9.71.8, part 6), and $t_2 \notin \operatorname{cl}(t_1)$ (Theorem 9.71.8, part 3). The closures of Section 9.71 are taken in the big field of Setting 9.71.6, and by Lemma 9.8.2, part 2, they agree with ours. So the data lie in Setting NB.

(1) Theorem 9.81.3 gives (FD). If some $s_1$ satisfied (i), then Theorem 9.81.7, part 6, would give FIN at $E$. This contradicts $[A(E) : N_1] = \infty$ (Theorem 9.71.8, part 5).

(2) (FIRST) contains (i). A tower of Theorem 9.59.22 is defined only for a first coordinate with (FIRST), and (S1) and (TERM-1) both ask for one.

(3) By part 1, (i) fails for every $s_1$. By Proposition 9.59.6, part 4, Question 9.48.12 has a positive answer at $F$ if and only if some $s_1$ satisfies (i) and (ii).

(4) The field $F_{ex}$ lies in cell 4 (Corollary 9.79.3), and by part 1 no $s_1$ satisfies (i).

(5) The field lies in cell 4 (Corollary 9.79.3). At $U = E$, $[A(E) : N(E)] = \infty$ (Theorem 9.71.8, part 5). At $U = k(x, t_2)$, $[A(U) : N(U)] = \infty$ (Theorem 9.71.9, part 3). The element $u = t_1 \in F$ has $\operatorname{dist}(t_1, K_0) = \lambda_1 < \infty$ and $k(x, t_1) = E$, so the third form fails at $u = t_1$.

(6) The field $F_{ex}$ has $\tau = 1$ and $F \subseteq \operatorname{cl}(t_2)$, and its data are not bi-closed. By part 2, (S1) and (TERM-1) fail at $F_{ex}$. FIN fails at $E$ (Theorem 9.71.8, part 5). And $F_{ex}^h$ has no henselian good pair (Corollary 9.79.3). So each of the four statements gives $F_{ex} \notin$ (O). By Corollary 9.71.11, part 3, $F_{ex}$ lies in (O) if and only if M($F_{ex}$) fails. So M($F_{ex}$) holds. $\square$

So the exact failing step at $F_{ex}$ is (i), and not a step of a tower. The first coordinates in $A(E)$ fail (i) because FIN fails at $E$. No other first coordinate has (i), because (C) fails. Every first coordinate of $F_{ex}$ satisfies (FD). The tower $K^{(n)}$ of Section 9.71, which witnesses the failure of FIN, lies inside $A(E)$. It is not a tower of Theorem 9.59.22.

Theorem 9.81.13 refutes two tempting statements: "(S1) holds at each field of T5-R in cell 4 with $\tau = 1$", and the same statement for (TERM-1). The field $F_{ex}$ is a counterexample, and it is of pure Type I in the sense of the text after Proposition 9.10.11. Indeed $F_{ex} \subseteq \operatorname{cl}(t_2)$ with $\tau = 1$ (Theorem 9.71.8, part 6), and (C) fails (Theorem 9.71.9, part 4), so $F_{ex}$ is algebraic over no $L_u$ with $u \in \hat F \setminus \operatorname{cl}(\emptyset)$ (Corollary 9.10.10, part 1). So (S1) also fails on the fields of pure Type I with $\tau = 1$ in cell 4. The correct domain is (O) with $\tau = 1$, and even there (S1) implies M($F_{ex}$).

The question (NAM) of Question 9.7.4, part 2, has the answer no. The fields $h(K_0(w))$ of Corollary 9.31.7 (for $p = 2$), $h(K_0(Y))$ of Corollary 9.41.5, part 3, and $L = h(K_0(Y))$ of Corollary 9.57.5, part 1, with $|R| \ge 2$, are algebraically maximal. In each case the generator is transcendental over $K_0$, the extension of $K_0$ that it generates is immediate, and its distance to $K_0$ is finite (Theorem 9.37.2, part 3). So such a field has no proper immediate algebraic extension at all. This does not touch (S1). (S1) asks for the algebraic maximality of the particular field $A(E)$, and $F_{ex}$ shows that $A(E)$ can be of infinite degree over $N_1$.

### Part G. The two questions

The results above leave one question on each part of (O1).

**Question 9.81.14 ((TERM-nbc)).** Let $F$ lie in (O1), with data that are not bi-closed. Does $N_2$ have a henselian good pair? By Proposition 9.81.8, this asks: is $A(E) = E_{t'_1}$ for some $t'_1 \in N_2$ transcendental over $K_0$, such that $N_2$ has a t-coordinate over $A(E)$?

Status: open. A question of this project from the cstep research notes and the s1 research notes, checked by the referee reports on them, with the repairs R7 and R11 of the report on the cstep notes and the repair R14 of the report on the s1 notes.

This statement is not in Lean.

By Corollary 9.81.9, part 1, a positive answer is (TERM) at each field of this part. The condition (AM$_E$) is sufficient (Theorem 9.81.7), and FIN at $E$ is necessary (Proposition 9.81.8). On this part (FIRST) is the same as (AM$_E$). So (AM$_E$) is the leaf of the route of Theorem 9.59.22, and (TERM-nbc) is the weaker leaf of (TERM) itself. A finer question remains: does (TERM) at such a field force $A(E)$ to be separable-algebraically maximal? The statement (N1) of Section 9.46 says that this part of (O) is empty, and then the question is void. A positive answer implies M($F_{ex}$) (Theorem 9.81.13, part 6). So the question lies below M($F_{ex}$) in the tree of Target T5. Corollary 9.82.7 gives the exact form of Question 9.81.14: FIN-nbc together with (Q-rac)$_{(\mathrm O)}$. Question 9.82.13 is the finer question in the form of algebraic maximality.

**Question 9.81.15 ((FIRST-$\exists$) on (O1-bi)).** Let $F$ lie in (O1-bi). Is there $s_1 \in N_2$, transcendental over $K_0$, with (i) and with $N_2/E_{s_1}$ separable?

Status: open. A question of this project from the s1 research notes, checked by the referee report on them, with the repair R14 of the report, and from the cstep research notes, checked by the referee report on them, with the repair R8 of that report. On (O1-bi) it replaces Question 9.59.28.

This statement is not in Lean.

By Theorem 9.81.3 every first coordinate on (O1-bi) satisfies (FD). So a positive answer gives a first coordinate with (FIRST). Each witness breaks exchange inside $F^h$ at $(s_1, t_2)$ and at $(s_1, t_1)$ (Proposition 9.81.11). So under (EX-O) there is no witness (Corollary 9.81.12). We do not know whether (i) implies the separability of $N_2/E_{s_1}$ on (O1-bi). In Setting NB it does (Theorem 9.81.7). A witness gives towers of Theorem 9.59.22. On (O1-bi) no failure of (DEG-p) on these towers is forced. Proposition 9.59.9 excludes a henselian good pair with its first coordinate in $F$, but it does not exclude (ii) for a first coordinate outside $F$. So Question 9.59.26 stays a leaf on (O1-bi), and on the fields of cell 4 with $\tau = 2$. On the fields of cell 4 in Setting NB, a positive answer to Question 9.59.28 is the statement (AM$_E$) (Theorem 9.81.7), and at $F_{ex}$ the answer is no (Theorem 9.81.13).

### What stays open

1. M($F_{ex}$). Theorem 9.81.13, part 6, adds four statements that imply it.
2. (TERM-nbc), Question 9.81.14, with the finer question whether (TERM) forces $A(E)$ to be separable-algebraically maximal.
3. (FIRST-$\exists$) on (O1-bi), Question 9.81.15, and Question 9.59.26 on (O1-bi).
4. (TERM)$_{\tau=2}$ of Definition 9.79.8. It asks for a henselian good pair at each field of T5-R in cell 4 with $\tau = 2$, not only on (O2).
5. The step condition material, to be added after Section 9.75: the form of (C-step) and its behaviour along the towers of Theorem 9.59.22 on (O1-bi) and on cell 4 with $\tau = 2$.

### Exercises

1. Let $\lambda_1 < \infty$ and $s_1 = t_1^p$. Show that $E_{s_1}$ fails (i) and that $N_2/E_{s_1}$ is not separable. *Hint:* $E_{s_1}$ is separable algebraic over $k(x, t_1^p)$, and $t_1$ is purely inseparable over $k(x, t_1^p)$ and not in it. So $t_1 \notin E_{s_1}$. Then use Lemma 9.24.14 and Corollary 9.59.5, part 2.
2. Let $F$ lie in cell 4. Show that $s_1 = t_1$ and $s_1 = t_2$ fail (i), and that $N_2/N_1$ is separable. *Hint:* Proposition 9.59.8, and $N_2 = h(N_1(t_2))$ with $t_2$ transcendental over $N_1$.
3. In Setting NB, let $s_1 \in A(E)$ be transcendental over $K_0$. Show directly that $A(E) = A(k(x, s_1))$ and $\operatorname{cl}(s_1) = \operatorname{cl}(t_1)$. *Hint:* Lemma 9.7.3, part 1, and $K_0(s_1)^{ac} = K_0(t_1)^{ac}$.
4. Let $s_1$ satisfy (i) with $\operatorname{dist}(s_1, K_0) < \infty$, and let $E_{s_1}$ be dense in $N_2$. Show that (C) holds at $V = s_1$. *Hint:* the completion of $E_{s_1}$ is $L_{s_1}$ (Lemma 9.8.2, part 4).
5. Let the data be data of T5-R, and let $\lambda'_1$ be the first distance of the swapped data of Theorem 9.11.10. Show directly that $\lambda'_1 \le \lambda_2$. *Hint:* $\lambda'_1 = \operatorname{dist}(t_2, K_0)$, and $K_0 \subseteq E$.
6. In Example 9.81.4, show that $\tau(F) = 1$ also follows from Lemma 9.8.5, and that the data satisfy (C1) of Proposition 9.24.26. *Hint:* $F \subseteq \operatorname{cl}(t_2)$, and Definition 9.1.1, part 2.
7. Let the data be in Setting NB, and let $(t'_1, t'_2)$ be a henselian good pair. Show that $\operatorname{cl}(t'_1) \subsetneq \operatorname{cl}(t_2)$. *Hint:* Proposition 9.81.8, part 2, and $t_2 \notin \operatorname{cl}(t_1)$.

### What this section does not prove

1. It does not decide M($F_{ex}$). So it does not decide whether $F_{ex}$ lies in (O), and it does not refute T5-R.
2. It does not prove (TERM-nbc), (AM$_E$) or FIN at $E$ on any field of (O).
3. It does not decide Question 9.81.15 or Question 9.59.26 on (O1-bi), and it does not study the single steps of the towers of Theorem 9.59.22.
4. It does not refute (TERM)$_{\tau=2}$ or (TERM) on (O) with $\tau = 1$.
5. It formalizes only some of its statements in Lean, and some only in part. The Lean forms take Theorem 9.8.4, Lemma 9.59.2, part 2, Corollary 9.59.5, part 1, and Proposition 9.59.13, part 1, as named hypotheses, and they use (NL') in place of (NL).

### The next step

On the part of (O1) that is not bi-closed, one question is left: is $A(E)$ of the form $E_{t'_1}$, with a t-coordinate of $N_2$ over it (Question 9.81.14)? The field $F_{ex}$ shows that cell 4, the failure of (C), $\tau = 1$ and the absence of bi-closure do not give FIN at $E$. The only condition of (O) that is left is the absence of a datum of Theorem 9.4.6, and at $F_{ex}$ this is the failure of M (Corollary 9.71.11, parts 2 and 3). So a proof of FIN at $E$ on that part must use this condition, and it must prove M($F_{ex}$) on the way. The direct route to M($F_{ex}$) is the Jacobian criterion of The next step of Section 9.79. On the bi-closed part, the next step is the step condition material, to be added after Section 9.75.

### Status

- Definition 9.81.1, Lemma 9.81.2, Theorems 9.81.5 and 9.81.6, Proposition 9.81.11 and Corollary 9.81.12 are results of this project from the cstep research notes, checked by the referee report on them. We apply its repairs R4 (Lemma 9.81.2, part 3, and Theorem 9.81.6, part 3), R6 (Corollary 9.81.12), R14 (Lemma 9.81.2, part 2), R15 (the names) and R17 (Theorem 9.81.6, part 5, and the text after Theorem 9.81.7).
- Theorem 9.81.3, Example 9.81.4, Theorem 9.81.7, Proposition 9.81.8 and Corollaries 9.81.9 and 9.81.10 are results of this project from the s1 research notes, checked by the referee report on them, merged with Corollary 4.5 and Remark 4.9 of the cstep research notes. We apply the repairs R1 to R12 and R14 of the report on the s1 notes, and the repairs R5, R7 and R10 of the report on the cstep notes. The repair R2 is applied in the text after Theorem 9.81.13, and R11 in the text on (NAM) there.
- Theorem 9.81.13 merges Theorem 7.1 of the cstep research notes with Theorem B of the s1 research notes. We apply the repairs R12, R16 and R18 of the report on the cstep notes and R5 and R7 of the report on the s1 notes. Questions 9.81.14 and 9.81.15 apply the repairs R7, R8 and R11 of the report on the cstep notes and R14 of the report on the s1 notes.
- Not applied: the repairs R1, R2, R3 and R9 of the report on the cstep notes. They concern the step invariant, tame base change and the change of $t$, which belong to the step condition material, to be added after Section 9.75. The repair R13 of that report asks for an edit of Section 9.6 that the plan of this section does not include. The repair R13 of the report on the s1 notes concerns statuses that Section 9.70 has already changed.
- Left out: Sections 1, 2, 3 and 5 of the cstep research notes (the step invariant, tame base change, the change of $t$ and the failure modes of (C-step)), which form the step condition material, and the computer check of coset identities in those notes, on which no proof rests.
- Relativity: Theorem 9.81.3 is relative to Proposition 9.8.6. Every use of Corollary 9.59.5 is relative to Corollary 9.24.8. Proposition 9.81.8 and one direction of Corollary 9.81.9, part 2, are relative to Theorem 9.4.10. One direction of Corollary 9.81.10 is relative to Theorem 4.1.2.
- In Lean (tamnd/singularity-lean#1160): Definition 9.81.1, parts 1 and 5, and a weaker form of part 6; Lemma 9.81.2, parts 2 and 3; Theorem 9.81.3, with (NL') in place of (NL); Theorem 9.81.5, without the equalities of closures; Theorem 9.81.6, part 1, and a part of part 5; Theorem 9.81.7, the equivalences, parts 1 and 5, a part of part 6, and the last claim for (S1)$_F$ and (AM$_E$); and Theorem 9.81.13, parts 1 to 3, in part. The Lean line of each statement gives the details and the named hypotheses. The other statements of this section are not in Lean.
- No outside expert has read this section.

### Notes and references

The section rests on two observations. First, a first coordinate with an infinite distance puts $F$ inside some $L_u$, which is (C). So where (C) fails, (FD) is free. Second, in a field with $F \subseteq \operatorname{cl}(t_2)$ and $t_2 \notin \operatorname{cl}(t_1)$, the theorem "two against one" leaves only two closures for a first coordinate. The large closure makes the first level dense, which is (C) again. The small closure puts the first coordinate inside $A(E)$, where algebraic maximality and FIN at $E$ decide everything. At $F_{ex}$ FIN fails at $E$, so the route of Section 9.59 stops before its first step.

- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: henselizations are separable algebraic and immediate, they are minimal among the henselian fields that contain the base, and a finite extension of a henselian field is henselian, in Theorem 9.81.7, Proposition 9.81.8 and Corollary 9.81.10.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: an immediate transcendental element over an algebraically maximal field is good, through Lemma 9.59.3, in Lemma 9.81.2 and Theorem 9.81.7, and Hahn series of transcendental type, through Theorem 9.37.2, in Example 9.81.4.
- [Te] M. Temkin, Topological transcendence degree, arXiv 1610.09162. Used: the language of topological closures, through Lemma 9.8.2 and Theorem 9.8.4, in Theorem 9.81.5 and throughout.
