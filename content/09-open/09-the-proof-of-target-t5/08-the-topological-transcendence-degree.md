---
title: "The topological transcendence degree and the field $F_*$"
nodes: []
sources: [Kap42, Kuh10, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The topological transcendence degree and the field $F_*$

Sections 9.5 and 9.7 list the cases of cell 4 that the chapter can prove (Theorems 9.5.22 and 9.7.2). Three of them use a single element and the closure of the field it generates over $K_0$: condition (C), $F \subseteq \overline{K_0(V)}$; condition (D), the finite gap; and criterion (F) of Theorem 9.5.16, which asks that $F$ be separable algebraic over the closure of $h(k(x, u))$. This section asks how far such conditions can reach. The answer is an invariant $\tau(F) \in \{0, 1, 2\}$, the topological transcendence degree of $F$ over $K_0$. It counts how many elements one needs to recover $F$ by algebraic operations and limits. The field $F$ has the transcendence degree $2$ over $K_0$, so $\tau(F) \le 2$, but the limits can make the count smaller.

The section proves five things. First, $\tau(F) \ne 0$ in T5-R (Proposition 9.8.6). Second, if $\tau(F) = 2$, then every criterion with one element fails: (C), (D) and (F) (Proposition 9.8.8). Third, if $\tau(F) = 2$, the distance hypothesis of Theorem 9.4.6 holds with no further work, so the descents from the field of condition H2 of Proposition 9.5.8 always apply (Theorem 9.8.9 and Corollary 9.8.10). In the smallest open case, the two conditions of (Q-a) are equivalent, and (Q-a) forces $\tau(F) = 1$ (Corollary 9.8.11). Fourth, there is an explicit field $F_*$ with $m = 2$ and $p = 2$ in Setting S, with a defect extension of degree $2$ and with $\tau(F_*) = 2$, and M($F_*$) holds (Theorem 9.8.15). Section 9.18 shows that $F_*$ lies in cell 3 (Corollary 9.18.2), so it is not in cell 4 (Question 9.8.17). Fifth, we treat the case where $F$ is algebraic and inseparable over the closure of $k(x, u)$ (Propositions 9.8.20 to 9.8.23), and we state the exchange question that is left (Question 9.8.24). No statement of this section is in Lean.

### Setting

We keep the data of Target T5 (Definition 9.1.1) and the notation of Sections 9.6 and 9.7. We assume $\lambda_2 < \infty$, the hypothesis of T5-R. Then $m \ge 2$, because for $m = 1$ both distances are infinite (Theorem 9.2.4). Closures and henselizations of subfields of $F$ are taken in $\hat F$, as in Section 9.1. Let $\tilde\Omega$ be an algebraic closure of $\hat F$, with the unique extension of $\nu$.

A *big field* is a field $\mathbb{M}$ with a valuation $\nu$ of rank one such that $\mathbb{M}$ is complete and algebraically closed and contains $\hat F$ as a valued subfield. The completion $\mathbb{M}_0$ of $\tilde\Omega$ is a big field, because the completion of an algebraically closed field of rank one is algebraically closed [BGR, Proposition 3.4.1/3]. Unless we say otherwise, $\mathbb{M} = \mathbb{M}_0$. For a subfield $B$ of $\mathbb{M}$ we write $B^{ac}$ for its algebraic closure in $\mathbb{M}$. For $B \subseteq \hat F$ this is the algebraic closure of $B$ in $\tilde\Omega$, as in Sections 9.6 and 9.7.

We use these results of other sections.

- Theorem 9.4.6 (descent by perturbation of one coordinate). Let $B$ be a field with $k \subseteq B \subseteq F$, and let $\eta \in F^h$ with $F \subseteq h(B(\eta))$, M($B(\eta)$) and $\operatorname{dist}(\eta, B^{ac}) < \infty$. Then M($F$) holds. Its hypothesis on $F$ (a valued function field over $k$ of rank one) holds in the data of Target T5 (Lemma 9.1.2, part 3). This is case (B) of Theorem 9.5.22.
- Condition (C) at $V$: $V \in \hat F$, $K_0(V)/K_0$ is immediate, and $F \subseteq \overline{K_0(V)}$. Then M($F$) holds (case (C) of Theorem 9.5.22, from Theorem 3.57.5 and Corollary 3.57.6).
- Condition (D) at $u$: case (D) of Theorem 9.5.22, the finite gap.
- Criterion (F) at $u$: $u \in F^h$ is transcendental over $K_0$, $\operatorname{dist}(u, K_0) < \infty$, and $F$ is separable algebraic over the closure $\hat N$ of $N = h(k(x, u))$ in $\hat F$. Then M($F$) holds (Theorem 9.5.16, case (F) of Theorem 9.5.22). By Lemma 9.8.2, part 4, below, $\hat N$ is the field $L_u$ of Definition 9.8.1.
- The gap at $u$ (Sections 9.5 and 9.7): $u \in F$, $B = k(x, u)$, $\operatorname{dist}(u, K_0) < \infty$, and $\eta \in F^h$ with $F \subseteq h(B(\eta))$ and $\operatorname{dist}(\eta, B) < \operatorname{dist}(\eta, B^{ac}) = \infty$.

### The closure operator and the invariant

**Definition 9.8.1 (the closures and the invariant $\tau$).** Let $\mathbb{M}$ be a big field. For a set $S \subseteq \mathbb{M}$ let $\operatorname{cl}(S) = \operatorname{cl}_{\mathbb{M}}(S)$ be the closure in $\mathbb{M}$ of $K_0(S)^{ac}$. For $u \in \mathbb{M}$ let $L_u$ be the closure of $K_0(u)$ in $\mathbb{M}$. Put

- $\tau(F) = 0$ if $F \subseteq \operatorname{cl}(\emptyset)$;
- $\tau(F) = 1$ if $F \not\subseteq \operatorname{cl}(\emptyset)$ and $F \subseteq \operatorname{cl}(u)$ for some $u \in \mathbb{M}$;
- $\tau(F) = 2$ otherwise.

Status: a definition of this project. In the language of Temkin [Te], $\operatorname{cl}(S)$ is the topgebraic closure of $K_0(S)$. The definition uses $\mathbb{M} = \mathbb{M}_0$. The text after Lemma 9.8.5 shows that every big field gives the same $\tau(F)$.

This statement is not in Lean.

The motivation is this. If $F \subseteq \operatorname{cl}(u)$, then every element of $F$ is a limit of elements that are algebraic over $K_0(u)$. So one element $u$ controls $F$ up to limits and algebraic equations, and tools with one element can hope to work. Condition (C) is the strong form $F \subseteq L_u$, with no algebraic closure. Since $F$ has the transcendence degree $2$ over $K_0$, two elements always suffice: $F \subseteq \operatorname{cl}(t_1, t_2)$.

**Lemma 9.8.2 (closures).** Let $\mathbb{M}$ be a big field.

1. $\operatorname{cl}(S)$ is complete and algebraically closed. If $T \subseteq \operatorname{cl}(S)$, then $\operatorname{cl}(S \cup T) = \operatorname{cl}(S)$.
2. Let $S \subseteq \hat F$ and $y \in \hat F$. Then $\operatorname{dist}(y, K_0(S)^{ac})$, and the statement $y \in \operatorname{cl}_{\mathbb{M}}(S)$, do not depend on the big field $\mathbb{M}$.
3. For $y \in \mathbb{M}$: $\operatorname{dist}(y, K_0(S)^{ac}) = \infty$ if and only if $y \in \operatorname{cl}(S)$.
4. $L_u \subseteq \operatorname{cl}(u)$. If $u \in F^h$, then $L_u \subseteq \hat F$, and $L_u$ is the closure of $h(k(x, u))$.

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

*Proof.* (1) The closure of an algebraically closed subfield of $\mathbb{M}$ is a complete field of rank one, and it is algebraically closed [BGR, Proposition 3.4.1/3]. If $T \subseteq \operatorname{cl}(S)$, then $K_0(S \cup T) \subseteq \operatorname{cl}(S)$, so $K_0(S \cup T)^{ac} \subseteq \operatorname{cl}(S)$ because $\operatorname{cl}(S)$ is algebraically closed, and the closure of $K_0(S \cup T)^{ac}$ lies in the closed set $\operatorname{cl}(S)$. The other inclusion is clear.

(2) Let $\mathbb{M}$ be a big field, and let $A$ be the algebraic closure of $\hat F$ in $\mathbb{M}$. Then $A$ is an algebraic closure of $\hat F$, and $\nu$ on $A$ is the unique extension of $\nu$ from the complete field $\hat F$. Let $\sigma : \tilde\Omega \to A$ be an isomorphism over $\hat F$. Then $\nu \circ \sigma$ is an extension of $\nu$ from $\hat F$ to $\tilde\Omega$, so $\nu \circ \sigma = \nu$, and $\sigma$ is isometric. So $\sigma$ extends to an isometric isomorphism $\hat\sigma$ from $\mathbb{M}_0$ onto the closure of $A$ in $\mathbb{M}$, and $\hat\sigma$ is the identity on $\hat F$. For $S \subseteq \hat F$ the map $\sigma$ fixes $K_0(S)$, so it maps the algebraic closure of $K_0(S)$ in $\tilde\Omega$ onto its algebraic closure in $\mathbb{M}$, and $\hat\sigma$ maps $\operatorname{cl}_{\mathbb{M}_0}(S)$ onto $\operatorname{cl}_{\mathbb{M}}(S)$. Since $\hat\sigma$ is isometric and fixes $y$, both claims follow.

(3) The valuation has rank one, so $y$ lies in the closure of a set $D$ if and only if $\nu(y - D)$ is not bounded.

(4) $K_0(u) \subseteq K_0(u)^{ac}$ gives $L_u \subseteq \operatorname{cl}(u)$. Let $u \in F^h$. Then $K_0(u) \subseteq F^h \subseteq \hat F$, so $L_u \subseteq \hat F$. A henselization of a field of rank one lies in its completion, so $K_0(u) \subseteq h(k(x, u)) \subseteq L_u$, and the two closures agree. $\square$

The next lemma moves an element a little, over a complete algebraically closed field, and keeps track of the closures.

**Lemma 9.8.3 (isometric transport).** Let $\mathbb{M}$ be a big field, and let $M \subseteq \mathbb{M}$ be a complete algebraically closed subfield with $K_0 \subseteq M$. Let $s \in \mathbb{M} \setminus M$, put $\rho = \operatorname{dist}(s, M)$, and let $a \in \mathbb{M}$ with $\nu(s - a) > \rho$. Then:

1. $\rho < \infty$, $a \notin M$, and $\nu(a - c) = \nu(s - c)$ for each $c \in M$;
2. there is an isometric isomorphism $\hat\psi$ from the closure of $M(s)^{ac}$ onto the closure of $M(a)^{ac}$ with $\hat\psi = \mathrm{id}$ on $M$, $\hat\psi(s) = a$ and $\hat\psi(\operatorname{cl}(s)) = \operatorname{cl}(a)$;
3. for $y \in M$: $y \in \operatorname{cl}(s)$ if and only if $y \in \operatorname{cl}(a)$.

Status: known. It is the additive case of [Te, Lemma 3.1.6]. We give the proof, and we do not claim it as a result of the project.

This statement is not in Lean.

*Proof.* (1) $M$ is closed and $s \notin M$, so $\rho < \infty$, because the valuation has rank one. For $c \in M$ we have $\nu(s - c) \le \rho < \nu(s - a)$, so $\nu(a - c) = \nu(s - c) < \infty$. In particular $a \ne c$ for each $c \in M$.

(2) Step 1. By part 1, $a$ and $s$ are not in the algebraically closed field $M$, so they are transcendental over $M$. Let $f = \lambda\prod_i(X - c_i)$ be a nonzero polynomial over $M$, with $c_i \in M$. Part 1 gives $\nu(f(a)) = \nu(f(s))$. So the isomorphism $\varphi : M(s) \to M(a)$ over $M$ with $\varphi(s) = a$ preserves $\nu$.

Step 2. Extend $\varphi$ to an isomorphism $\varphi' : M(s)^{ac} \to M(a)^{ac}$. Then $\nu \circ \varphi'$ is a valuation of $M(s)^{ac}$ that extends $\nu$ on $M(s)$. Two extensions of a valuation to a normal algebraic extension are conjugate [EP, Theorem 3.2.15]. So $\nu \circ \varphi' = \nu \circ \sigma$ for an automorphism $\sigma$ of $M(s)^{ac}$ over $M(s)$. The map $\psi = \varphi' \circ \sigma^{-1}$ is isometric, it is the identity on $M$, and $\psi(s) = a$.

Step 3. The isometry $\psi$ extends to an isometry $\hat\psi$ of the closures. The image is complete, so it is closed, and it contains $M(a)^{ac}$. So $\hat\psi$ is onto the closure of $M(a)^{ac}$.

Step 4. $\psi$ maps $K_0(s)$ onto $K_0(a)$, because $K_0 \subseteq M$. So it maps the elements of $M(s)^{ac}$ that are algebraic over $K_0(s)$ onto the elements of $M(a)^{ac}$ that are algebraic over $K_0(a)$, that is $K_0(s)^{ac}$ onto $K_0(a)^{ac}$. Taking closures gives $\hat\psi(\operatorname{cl}(s)) = \operatorname{cl}(a)$.

(3) $\hat\psi$ fixes $y \in M$ and maps $\operatorname{cl}(s)$ onto $\operatorname{cl}(a)$. $\square$

**Theorem 9.8.4 (two against one).** Let $\mathbb{M}$ be a big field, and let $s_1, s_2 \in \mathbb{M}$ with $s_1 \notin \operatorname{cl}(s_2)$ and $s_2 \notin \operatorname{cl}(s_1)$. Then there is no $u \in \mathbb{M}$ with $s_1, s_2 \in \operatorname{cl}(u)$.

Status: known. It is the case of two elements against one of [Te, Theorem 3.2.1]. We give the proof, and we do not claim it as a result of the project. Temkin perturbs all elements at once. The proof here perturbs one element at a time, twice.

This statement is not in Lean.

*Proof.* Assume that $s_1, s_2 \in \operatorname{cl}(u)$.

Step 1. Put $M = \operatorname{cl}(s_2)$. It is complete and algebraically closed (Lemma 9.8.2, part 1), it contains $K_0$, and $s_1 \notin M$. Since $s_1 \in \operatorname{cl}(u)$, there is $a_1 \in K_0(u)^{ac}$ with $\nu(s_1 - a_1) > \operatorname{dist}(s_1, M)$. Lemma 9.8.3, part 1, gives $a_1 \notin \operatorname{cl}(s_2)$. Lemma 9.8.3, part 3, with $y = s_2 \in M$ gives: $s_2 \in \operatorname{cl}(s_1)$ if and only if $s_2 \in \operatorname{cl}(a_1)$. So $s_2 \notin \operatorname{cl}(a_1)$.

Step 2. Put $M' = \operatorname{cl}(a_1)$, so $s_2 \notin M'$. Since $s_2 \in \operatorname{cl}(u)$, there is $a_2 \in K_0(u)^{ac}$ with $\nu(s_2 - a_2) > \operatorname{dist}(s_2, M')$. Lemma 9.8.3, part 1, gives $a_2 \notin \operatorname{cl}(a_1)$. Lemma 9.8.3, part 3, with $y = a_1 \in M'$ gives: $a_1 \in \operatorname{cl}(s_2)$ if and only if $a_1 \in \operatorname{cl}(a_2)$. By Step 1, $a_1 \notin \operatorname{cl}(a_2)$.

Step 3. $K_0^{ac} \subseteq \operatorname{cl}(a_2)$, so $a_1 \notin K_0^{ac}$. Also $K_0(a_1)^{ac} \subseteq \operatorname{cl}(a_1)$, so $a_2 \notin K_0(a_1)^{ac}$. Hence $a_1, a_2$ are algebraically independent over $K_0$. But both are algebraic over $K_0(u)$, which has the transcendence degree at most $1$ over $K_0$. This is a contradiction. $\square$

The hypothesis needs both halves. If $s_2 \in K_0$ and $s_1$ is transcendental over $K_0$ with a finite distance to $K_0^{ac}$, then $s_1 \notin \operatorname{cl}(s_2)$, and $u = s_1$ has $s_1, s_2 \in \operatorname{cl}(u)$ (Exercise 1).

**Lemma 9.8.5 (two generators).** Let $\mathbb{M}$ be a big field, and let $s_1, s_2 \in \operatorname{cl}(F)$ with $F \subseteq \operatorname{cl}(s_1, s_2)$. Then $F \subseteq \operatorname{cl}(u)$ for some $u \in \mathbb{M}$ if and only if $s_1 \in \operatorname{cl}(s_2)$ or $s_2 \in \operatorname{cl}(s_1)$. In particular, $\tau(F) \le 1$ if and only if $F \subseteq \operatorname{cl}(t_1)$ or $F \subseteq \operatorname{cl}(t_2)$, and if $\tau(F) = 1$, then the element $u$ of Definition 9.8.1 can be taken in $\{t_1, t_2\}$.

Status: a result of this project. The proof is elementary, with the cited input of Theorem 9.8.4.

This statement is not in Lean.

*Proof.* Let $F \subseteq \operatorname{cl}(u)$. Then $F^{ac} \subseteq \operatorname{cl}(u)$, because $\operatorname{cl}(u)$ is algebraically closed, and $\operatorname{cl}(F) \subseteq \operatorname{cl}(u)$, because $\operatorname{cl}(u)$ is closed. So $s_1, s_2 \in \operatorname{cl}(u)$, and Theorem 9.8.4 gives $s_1 \in \operatorname{cl}(s_2)$ or $s_2 \in \operatorname{cl}(s_1)$. Conversely, if $s_2 \in \operatorname{cl}(s_1)$, then $\operatorname{cl}(s_1, s_2) = \operatorname{cl}(s_1)$ by Lemma 9.8.2, part 1, so $F \subseteq \operatorname{cl}(s_1)$. The same holds with $1$ and $2$ exchanged. For the second claim take $(s_1, s_2) = (t_1, t_2)$. These lie in $F \subseteq \operatorname{cl}(F)$, and $F = K_0(t_1, t_2)$. $\square$

The invariant does not depend on the big field. Indeed, $\tau(F) = 0$ means $F \subseteq \operatorname{cl}(\emptyset)$, and by Lemma 9.8.5, $\tau(F) \le 1$ means $t_1 \in \operatorname{cl}(t_2)$ or $t_2 \in \operatorname{cl}(t_1)$. All these elements lie in $\hat F$, so by Lemma 9.8.2, part 2, these statements are the same for each big field. So we may compute $\tau(F)$ in any big field, for example in a field of Hahn series. Lemma 9.8.5 also says that $\tau(F)$ is the least number of elements $s_i$ of $\operatorname{cl}(F)$ with $\operatorname{cl}(F) = \operatorname{cl}(s_1, \dots, s_n)$, that is, the topological transcendence degree of [Te] for $\operatorname{cl}(F)$ over $K_0$.

**Proposition 9.8.6 ($\tau$ is never $0$).** Let $y \in \hat F$ be transcendental over $K_0$ with $\mu = \operatorname{dist}(y, K_0) < \infty$. Then $\nu(y - a) < \mu$ for each $a \in K_0^{ac}$. So $\operatorname{dist}(y, K_0^{ac}) = \mu$, the supremum is not attained, and $y \notin \operatorname{cl}(\emptyset)$. In particular $t_2 \notin \operatorname{cl}(\emptyset)$, so $\tau(F) \in \{1, 2\}$. If $\lambda_1 < \infty$, then also $t_1 \notin \operatorname{cl}(\emptyset)$.

Status: a result of this project, with the cited input of Remark 3.58.10 (through Volume 5, Corollary 4.5.6), Lemma 3.58.4 and Lemma 9.6.1. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The field $K_0(y)$ lies in $\hat F$. The completion of a field of rank one is immediate over it, and $F$ is immediate over $K_0$ (Lemma 9.1.2, part 2), so $K_0(y)/K_0$ is immediate. It has rank one and the residue field $k$, and $m \ge 2$. So $K_0(y)$ is in Setting RF (Definition 3.46.1). By Remark 3.58.10, (i) gives (iii), $y$ is a limit of a pCs in $K_0$ of transcendental type. By Lemma 3.58.4, part 1, the approximation type of $y$ over $K_0$ is transcendental. Lemma 9.6.1, part 1, with $\Omega' = \mathbb{M}$ and $L = K_0$, gives $\nu(y - a) < \mu$ for each $a \in K_0^{ac}$. So $\operatorname{dist}(y, K_0^{ac}) = \mu < \infty$, and $y \notin \operatorname{cl}(\emptyset)$ by Lemma 9.8.2, part 3. For $y = t_2$: the supremum $\operatorname{dist}(t_2, K_0)$ is taken over a subset of $E$, so it is at most $\lambda_2 < \infty$, and $t_2$ is transcendental over $K_0$. For $y = t_1$ the distance is $\lambda_1$. $\square$

So in T5-R the value $\tau = 0$ does not occur. If $\lambda_1 = \infty$, then $t_1$ lies in the closure of $K_0$, so $t_1 \in \operatorname{cl}(\emptyset)$, and $F \subseteq \operatorname{cl}(t_2)$. In this case $\tau(F) = 1$.

**Example 9.8.7 (the three values).**

1. Let $m = 1$. Then $F$ lies in the closure of $k(x_1)$ (Theorem 9.2.4), so $\tau(F) = 0$. These are data of Target T5 with $\lambda_2 = \infty$, outside T5-R.
2. Take the field of Example 9.3.8: $E = K_0(z)$ with $z \in u_1k[[u_1]]$ transcendental over $K_0(w)$, and $t_2 = w$. Here $z$ lies in the closure of $K_0$, so $\lambda_1 = \infty$ and $F \subseteq \operatorname{cl}(w)$. The pCs $(c_N)$ of Test 1 lies in $E$, has the limit $w$, is of transcendental type over $E$ and has $\nu(w - c_N) = s_{N+1} \to 1$, so $\lambda_2 = 1$. By Proposition 9.8.6, $\tau(F) = 1$.
3. Take the field of Proposition 3.58.13: Test 2 with $z \in u_1k[[u_1]]$. Then $\zeta = z^2 + z$ lies in the closure of $K_0$, and $t_1 = t_2^2 + t_2 + \zeta \in \operatorname{cl}(t_2)$. So $F \subseteq \operatorname{cl}(t_2)$. Here $\lambda_2 = -1$ (Example 9.1.8), so $\tau(F) = 1$ by Proposition 9.8.6. The same holds for the field of Proposition 3.59.20, where $t_1$ lies in the closure of $K_0(t_2)$.
4. The field $F_*$ of Theorem 9.8.15 has $\tau(F_*) = 2$.

Status: a result of this project, with the cited input of Theorem 9.2.4, Example 9.3.8, Example 9.1.8 and Propositions 3.58.13 and 3.59.20.

This statement is not in Lean.

### What $\tau = 2$ excludes

We recall criterion (F) in the language of Definition 9.8.1. Let $u \in F^h$ be transcendental over $K_0$ with $\operatorname{dist}(u, K_0) < \infty$. If $F$ is separable algebraic over $L_u$, then M($F$) holds. This is Theorem 9.5.16: its condition (ii) holds, because $L_u$ is the closure of $h(k(x, u))$ (Lemma 9.8.2, part 4). By the remark after Theorem 9.5.22, (D) gives (F), and (F) gives (C) at an element $V' \in F^h$. We do not prove it again. The new point of this section is a bound on the reach of all three conditions.

**Proposition 9.8.8 (what $\tau = 2$ excludes).** Let $\tau(F) = 2$. Then:

1. for each $u \in \mathbb{M}$, $F$ is not algebraic over $L_u$. So criterion (F) of Theorem 9.5.16 holds at no $u$;
2. (C) holds at no $V$: there is no choice of $V$ for which case (C) of Theorem 9.5.22 applies, and Theorem 3.57.5 applies to $F$ for no choice of the first level element;
3. (D) holds at no $u$, and the gap occurs at no $u$;
4. there is no pair $(u, v)$ of elements of $F^h$ with $F \subseteq h(k(x, u, v))$ and $v$ in the closure of $k(x, u)$.

Status: a result of this project. The proof is elementary.

This statement is not in Lean.

*Proof.* (1) $L_u \subseteq \operatorname{cl}(u)$, and $\operatorname{cl}(u)$ is algebraically closed. So if $F$ were algebraic over $L_u$, then $F \subseteq \operatorname{cl}(u)$, and $\tau(F) \le 1$.

(2) $\overline{K_0(V)} \subseteq L_V \subseteq \operatorname{cl}(V)$.

(3) Let $u \in F$ and $\eta \in F^h$ with $F \subseteq h(k(x, u)(\eta))$. In (D), $\eta$ lies in the closure of $h(k(x, u, a))$ with $a$ algebraic over $k(x, u)$, so $\eta \in \operatorname{cl}(u)$. In the gap, $\operatorname{dist}(\eta, k(x, u)^{ac}) = \infty$, so again $\eta \in \operatorname{cl}(u)$ by Lemma 9.8.2, part 3. In both cases $h(k(x, u)(\eta))$ is algebraic over $K_0(u, \eta) \subseteq \operatorname{cl}(u)$, so $F \subseteq \operatorname{cl}(u)$.

(4) Then $h(k(x, u, v))$ is algebraic over $K_0(u, v) \subseteq \operatorname{cl}(u)$, so $F \subseteq \operatorname{cl}(u)$. $\square$

Part 3 does not look at the kind of $\eta$ over $L_u$: it covers $\eta$ transcendental over $L_u$ and $\eta$ algebraic over $L_u$, separable or not.

### The descent when $\tau = 2$

**Theorem 9.8.9 (the distance when $\tau = 2$).** Let $\tau(F) = 2$. Let $b \in F$ and $\eta \in F^h$ with $F \subseteq h(K_0(b, \eta))$. Then $\operatorname{dist}(\eta, K_0(b)^{ac}) < \infty$. If in addition M($K_0(b, \eta)$) holds, then M($F$) holds.

Status: a result of this project, with the cited input of Theorem 9.4.6 and Lemma 9.1.2, part 3. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Assume that the distance is infinite. Then $\eta \in \operatorname{cl}(b)$ by Lemma 9.8.2, part 3. The field $h(K_0(b, \eta))$ is algebraic over $K_0(b, \eta) \subseteq \operatorname{cl}(b)$, and $\operatorname{cl}(b)$ is algebraically closed, so $F \subseteq \operatorname{cl}(b)$, against $\tau(F) = 2$. For the second claim apply Theorem 9.4.6 with $B = K_0(b)$. Its hypotheses hold: $(F, \nu)$ is a valued function field over $k$ of rank one (Lemma 9.1.2, part 3), $k \subseteq B \subseteq F$, $\eta \in F^h$, $F \subseteq h(B(\eta))$, M($B(\eta)$), and the distance is finite. $\square$

**Corollary 9.8.10 (the descents from the field of condition H2).** Assume the hypotheses of Proposition 9.5.8: the data of Target T5, Setting S in the main case, a root $\eta \in F^h$ of $g = P(X) - t_1$, and $z = t_2 - \eta$ dense or of transcendental type over $K_0(\eta)$. For example, by Theorem 3.59.14, part 1, a root lies in $F^h$ if $g$ is separable and (K) holds.

1. If $\tau(F) = 2$, then no $r \in F \setminus E$ with $z \in h(K_0(\eta, r))$ is in the total gap: $\operatorname{dist}(\eta, K_0(r)^{ac}) < \infty$. So M($F$) holds by Proposition 9.5.8, part 3. The element $r = t_2$ always has $z \in h(K_0(\eta, r))$, so M($F$) holds whenever $\tau(F) = 2$.
2. If $\eta \notin \operatorname{cl}(t_2)$, then M($F$) holds.
3. If $\eta$ is separable algebraic over $L_{t_2}$, then M($F$) holds.
4. If $\eta \in \operatorname{cl}(t_2)$, then $F \subseteq \operatorname{cl}(t_2)$ and $\tau(F) = 1$. The case that remains is: $\eta \in \operatorname{cl}(t_2)$, and $\eta$ is transcendental over $L_{t_2}$ or inseparable algebraic over $L_{t_2}$.

Status: part 1 is a result of this project, with the cited input of Proposition 9.5.8 (through Theorem 9.4.6) and Theorem 9.8.9. Parts 2 and 3 restate Corollary 9.4.9 and Theorem 9.5.16 at $u = t_2$ in the language of Definition 9.8.1. The proof in this section has not had an outside reading. Whether M($F$) holds in the remaining case of part 4 is open. Section 9.94 shows that the remaining case of part 4 needs $z$ dense over $K_0(\eta)$ or $\lambda_1 = \infty$: with $\lambda_1 < \infty$ and $z$ of transcendental type, $\tau(F) = 2$ (Corollary 9.94.11, part 2).

This statement is not in Lean.

*Proof.* (1) Let $r \in F \setminus E$ with $z \in h(K_0(\eta, r))$. By Proposition 9.5.8, part 2, $F \subseteq h(K_0(r)(\eta))$. Theorem 9.8.9 with $b = r$ gives $\operatorname{dist}(\eta, K_0(r)^{ac}) < \infty$, and Proposition 9.5.8, part 3, gives M($F$). For $r = t_2$: $t_2 \in F \setminus E$, and $z = t_2 - \eta \in K_0(\eta, t_2)$.

(2) By Lemma 9.8.2, part 3, $\operatorname{dist}(\eta, K_0(t_2)^{ac}) < \infty$. Proposition 9.5.8, part 3, with $r = t_2$ gives M($F$). This is Corollary 9.4.9.

(3) The element $t_2 \in F$ is transcendental over $K_0$, and $\operatorname{dist}(t_2, K_0) \le \operatorname{dist}(t_2, E) = \delta < \infty$ (Lemma 3.59.2, part 2). Put $B = k(x, t_2)$. Then $t_1 = P(\eta) \in B(\eta)$, so $F \subseteq h(B(\eta))$. By Lemma 9.8.2, part 4, $L_{t_2}$ is the closure of $h(B)$. The last claim of Theorem 9.5.16 shows that its condition (ii) holds, and Theorem 9.5.16 gives M($F$).

(4) If $\eta \in \operatorname{cl}(t_2)$, then $t_1 = P(\eta) \in \operatorname{cl}(t_2)$, so $F \subseteq \operatorname{cl}(t_2)$. By Proposition 9.8.6, $\tau(F) \ne 0$, so $\tau(F) = 1$. If $\eta$ is not in the case that remains, part 2 or part 3 applies. $\square$

So in the main case of Setting S with a root in $F^h$ of the right kind, the descent from the field of condition H2 is open only for fields with $\tau(F) = 1$. Part 1 does not depend on the choice of $r$: for $\tau(F) = 2$ the total gap of Proposition 9.5.8, part 4, never occurs.

We now apply the closures to Question 3.59.23. Keep its data, as before Proposition 9.5.6: $p = 2$, $t_1 = \vartheta^2 + \vartheta$, $z \in H$ transcendental over $K_0(\vartheta)$ with $\nu(z) > 0$ and not in the closure of $K_0(\vartheta)$, and $t_2 = \vartheta + z$. The proofs below do not use the countability of $k$, so they hold for each algebraically closed field $k$ of characteristic $2$. Recall the part (Q-a) of Section 9.5: $z$ is of transcendental type over $K_0(\vartheta)$, and $\operatorname{dist}(\vartheta, K_0(t_2)^{ac}) = \operatorname{dist}(\vartheta, K_0(z)^{ac}) = \infty$. Here $\vartheta \in F^h$ by Theorem 3.59.14, part 1 (Example 3.59.21, part (b)), so $\vartheta, z \in \hat F$, and the closures below do not depend on the big field.

**Corollary 9.8.11 (the part (Q-a) of Question 3.59.23).** Keep these data, and let $z$ be of transcendental type over $K_0(\vartheta)$.

1. $\vartheta \in \operatorname{cl}(t_2)$ if and only if $\vartheta \in \operatorname{cl}(z)$. In this case $\operatorname{cl}(t_2) = \operatorname{cl}(z) \supseteq F$, and $\tau(F) = 1$.
2. $\operatorname{dist}(\vartheta, K_0(t_2)^{ac}) < \infty$ if and only if $\operatorname{dist}(\vartheta, K_0(z)^{ac}) < \infty$. So the hypotheses of Propositions 9.5.6 and 9.5.7 are equivalent, and each of the two equalities in the definition of (Q-a) implies the other.
3. (Q-a) holds if and only if $\vartheta \in \operatorname{cl}(t_2)$. In particular, if $\tau(F) = 2$, then (Q-a) fails, and M($F$) holds by Proposition 9.5.6.

Status: a result of this project, with the cited input of Lemma 9.6.1, Theorem 9.8.4 and Proposition 9.5.6. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The element $z$ is not in the closure of $K_0(\vartheta)$, so $\operatorname{dist}(z, K_0(\vartheta)) < \infty$, and its type over $K_0(\vartheta)$ is transcendental. Lemma 9.6.1, part 1, gives $\operatorname{dist}(z, K_0(\vartheta)^{ac}) < \infty$, so $z \notin \operatorname{cl}(\vartheta)$ by Lemma 9.8.2, part 3. Then also $t_2 = \vartheta + z \notin \operatorname{cl}(\vartheta)$.

(1) Let $\vartheta \in \operatorname{cl}(t_2)$. Then $z = t_2 - \vartheta \in \operatorname{cl}(t_2)$. By Theorem 9.8.4 with $u = t_2$, we have $\vartheta \in \operatorname{cl}(z)$ or $z \in \operatorname{cl}(\vartheta)$, and the second is false. So $\vartheta \in \operatorname{cl}(z)$. Conversely, let $\vartheta \in \operatorname{cl}(z)$. Then $t_2 = \vartheta + z \in \operatorname{cl}(z)$. By Theorem 9.8.4 with $u = z$, we have $\vartheta \in \operatorname{cl}(t_2)$ or $t_2 \in \operatorname{cl}(\vartheta)$, and the second is false. So $\vartheta \in \operatorname{cl}(t_2)$. In this case $t_2, z \in \operatorname{cl}(t_2) \cap \operatorname{cl}(z)$, and Lemma 9.8.2, part 1, gives $\operatorname{cl}(t_2) = \operatorname{cl}(z)$. This field contains $t_1 = \vartheta^2 + \vartheta$ and $t_2$, so it contains $F$, and $\tau(F) \le 1$. By Proposition 9.8.6, $\tau(F) \ne 0$, because $\lambda_2 = -1$ (Example 9.1.8). One can also see this directly: $\vartheta$ is algebraic over $F$, so $z = t_2 - \vartheta \in \operatorname{cl}(F)$, and $z \notin \operatorname{cl}(\emptyset) \subseteq \operatorname{cl}(\vartheta)$.

(2) This is part 1 with Lemma 9.8.2, part 3.

(3) By part 2, the two distances of (Q-a) are both infinite if and only if $\vartheta \in \operatorname{cl}(t_2)$. If $\tau(F) = 2$, part 1 gives $\vartheta \notin \operatorname{cl}(t_2)$, so $\operatorname{dist}(\vartheta, K_0(t_2)^{ac}) < \infty$, and Proposition 9.5.6 applies. $\square$

So Proposition 9.5.7 follows from Proposition 9.5.6, and (Q-a) lies in the class $\tau = 1$. Part 1 also shows that in Proposition 9.5.19, part 2, one of the two closures already gives the other. Under the hypotheses of Proposition 9.5.19, its part 1 puts $\vartheta$ in the total gap over $K_0(z)$, and Theorem 9.5.20, part 3, with $u = t_2$ is the test "$\vartheta$ separable algebraic over $L_{t_2}$".

**Remark 9.8.12 (the other routes).**

1. Relative T4: Theorem 3.57.5 with one element $V$, or Theorem 4.1.2 followed by Theorem 3.57.5 as in the proof of Theorem 9.5.16. It needs $F \subseteq \overline{K_0(V)}$, so it fails whenever $\tau(F) = 2$ (Proposition 9.8.8, part 2), for every $V \in \mathbb{M}$. When $\tau(F) = 1$ it can still fail: $F \subseteq \operatorname{cl}(u)$ is weaker than $F \subseteq \overline{K_0(V)}$, and Proposition 9.8.20 gives a second obstruction.
2. The compositum of two first level fields (Question 9.7.9). For the field $F_*$ of Theorem 9.8.15, $F_* \subseteq K_0(\vartheta', z)$, and each of $K_0(\vartheta')$ and $K_0(z)$ has M by Theorem 3.47.2. The handbook has no result that passes M from two subfields to their compositum. What works for $F_*$ is Theorem 3.58.7, because $z$ is of transcendental type over $K_0(\vartheta')$, followed by the descent of Theorem 9.4.6 (Corollary 9.4.9).
3. In general the compositum route needs one factor of transcendental type over the other. Without this it is open, and we know no counterexample.

Status: part 1 follows from Proposition 9.8.8; part 2 uses Theorems 3.47.2, 3.58.7 and 9.8.15 and Corollary 9.4.9; part 3 is open.

This statement is not in Lean.

### The field $F_*$

We use Hahn series. Let $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$ and $G = \mathbb{Q}\Gamma_0$. For an algebraically closed field $k'$ of characteristic $p$ let $H = k((u^{\Gamma_0}))$ and $\mathbb{H}_{k'} = k'((u^G))$, with $\mathbb{H} = \mathbb{H}_k$, $u_1 = u^1$ and $u_2 = u^{\sqrt2}$, as in Test 1 of Section 3.58. The field $\mathbb{H}_{k'}$ is maximally complete, its value group $G$ is divisible and its residue field $k'$ is algebraically closed, so it is algebraically closed by the theorem of Kaplansky [Kap42], [Poo93]. It is complete. So $\mathbb{H}$ is a big field for each $F \subseteq H$, with $\hat F$ the closure of $F$ in $H$. For $k' \subseteq k$ the field $\mathbb{H}_{k'}$ is closed in $\mathbb{H}$: along a Cauchy sequence the coefficients below each fixed exponent are eventually constant. For a set $S \subseteq \mathbb{H}$ let $k_S$ be the algebraic closure in $k$ of the field generated over $\mathbb{F}_p$ by the coefficients of the elements of $S$. For $\theta \in \mathbb{H}$ and $e \in G$ we write $\theta_e$ for the coefficient of $u^e$ in $\theta$.

**Lemma 9.8.13 (the coefficient lemma).** Let $K_0 = k(u_1, u_2)$, let $S \subseteq \mathbb{H}$ be finite, and let $\theta \in \mathbb{H}$. Assume that there are exponents $e_1 < e_2 < \cdots$ in $G$ with the limit $\lambda \in \mathbb{R}$ such that the coefficients $\theta_{e_n}$ are algebraically independent over $k_S$. Then $\nu(\theta - a) < \lambda$ for each $a \in K_0(S)^{ac}$. In particular $\theta \notin \operatorname{cl}_{\mathbb{H}}(S)$.

Status: a result of this project. The proof is elementary, with the cited input of the theorem of Kaplansky. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Let $a \in K_0(S)^{ac}$. The coefficients of its minimal polynomial over $K_0(S)$ are rational functions in $u_1$, $u_2$ and the elements of $S$, with finitely many coefficients in $k$. Let $A \subseteq k$ be the finite set of these coefficients, and let $k'$ be the algebraic closure of $k_S(A)$ in $k$. Then $u_1, u_2 \in \mathbb{H}_{k'}$ and $S \subseteq \mathbb{H}_{k'}$, so $a$ is algebraic over the algebraically closed field $\mathbb{H}_{k'}$, and $a \in \mathbb{H}_{k'}$. So all coefficients of $a$ lie in $k'$. The transcendence degree of $k'$ over $k_S$ is at most $|A|$. So at most $|A|$ of the algebraically independent elements $\theta_{e_n}$ lie in $k'$, and there is $n \le |A| + 1$ with $\theta_{e_n} \notin k'$. The coefficient of $\theta - a$ at $e_n$ is $\theta_{e_n} - a_{e_n} \ne 0$. So $\nu(\theta - a) \le e_n < \lambda$. Then $\operatorname{dist}(\theta, K_0(S)^{ac}) \le \lambda < \infty$, and $\theta \notin \operatorname{cl}_{\mathbb{H}}(S)$ by Lemma 9.8.2, part 3. $\square$

The proof gives more: $\nu(\theta - a) \le e_{|A| + 1}$. The lemma needs a field $k$ of infinite transcendence degree over $\mathbb{F}_p$. For $k = \overline{\mathbb{F}}_p$ it says nothing.

The data of $F_*$. Let $p = 2$, and let $k$ be the algebraic closure of $\mathbb{F}_2(\sigma_n, r_n : n \ge 1)$, where the $\sigma_n$ and $r_n$ are algebraically independent over $\mathbb{F}_2$. Keep from Test 1 and Test 2 of Section 3.58 the elements $\tau_n = u_1u^{-v_n}$ with $\nu(\tau_n) = s_n = 1 - (\sqrt2 - 1)^n$, $w = \sum_n\tau_n$, $c_N = \sum_{n \le N}\tau_n$, $\vartheta = u_1^{-2}w$ and $c'_N = u_1^{-2}c_N$, now with this larger field $k$. Put

$$y = \sum_{n \ge 1}\sigma_n\tau_n, \qquad z = \sum_{n \ge 1}r_nu_1\tau_n, \qquad \vartheta' = \vartheta + y, \qquad t_1 = \vartheta'^2 + \vartheta', \qquad t_2 = \vartheta' + z,$$

$$x = (u_1, u_2), \qquad E = K_0(t_1), \qquad F_* = E(t_2), \qquad g = X^2 + X + t_1, \qquad z_N = \sum_{n \le N}r_nu_1\tau_n \in K_0.$$

All these elements lie in $H$. The support of $\vartheta$ is $\{s_n - 2\} \subset (-2, -1)$, with all coefficients $1$. The support of $y$ is $\{s_n\} \subset (0, 1)$, with the coefficients $\sigma_n$, and $\nu(y) = s_1 > 0$. The support of $z$ is $\{1 + s_n\} \subset (1, 2)$, with the coefficients $r_n$, and $\nu(z) = 1 + s_1 > 0$. The three supports are disjoint.

We use Propositions 3.58.9 and 3.58.12 for this larger $k$. Their proofs hold for each algebraically closed field $k$ of characteristic $2$: the proof of Proposition 3.58.9, part 1, is a computation with supports, and the other parts use Volume 5, Corollary 4.5.6, and Proposition 3.23.20, which hold for each such $k$. The countability of $k$ serves in Test 2 only to choose $z$, and here $z$ is given.

**Lemma 9.8.14 (the elements of $F_*$).**

1. $\nu(z - a) < 2$ for each $a \in K_0(\vartheta')^{ac}$, and $z \notin \operatorname{cl}(\vartheta')$.
2. $\nu(\vartheta' - a) < 1$ for each $a \in K_0(z)^{ac}$, and $\vartheta' \notin \operatorname{cl}(z)$.
3. $(z_N)$ is a pCs in $K_0(\vartheta')$ of transcendental type with the limit $z$, and $z$ is transcendental over $K_0(\vartheta')$.
4. $\nu(\vartheta' - c) = \nu(\vartheta - c) < -1$ for each $c \in K_0$, and $\nu(\vartheta' - c'_N) = s_{N+1} - 2$. The pCs $(c'_N)$ in $K_0$ is of transcendental type over $K_0$, its values are cofinal in $\nu(\vartheta' - K_0)$, $\operatorname{dist}(\vartheta', K_0) = -1$, and $\vartheta'$ is transcendental over $K_0$.

Status: a result of this project, with the cited input of Propositions 3.58.9 and 3.58.12, Lemmas 3.58.3, 3.58.4 and 9.6.1, and Lemma 9.8.13. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The supports are disjoint, so the coefficients of $\vartheta'$ are $1$ and the $\sigma_n$. So $k_{\{\vartheta'\}}$ is the algebraic closure of $\mathbb{F}_2(\sigma_n : n \ge 1)$. The coefficients $r_n$ of $z$ at the exponents $1 + s_n$, which increase to $2$, are algebraically independent over it. Lemma 9.8.13 applies.

(2) Here $k_{\{z\}}$ is the algebraic closure of $\mathbb{F}_2(r_n : n \ge 1)$. The coefficients of $\vartheta'$ at the exponents $s_n$, which increase to $1$, are the $\sigma_n$, and they are algebraically independent over it. Lemma 9.8.13 applies.

(3) $z - z_N = \sum_{n > N}r_nu_1\tau_n$ has the value $1 + s_{N+1}$, and so has $z_M - z_N$ for $M > N$. These values increase strictly to $2$. So $(z_N)$ is a pCs in $K_0 \subseteq K_0(\vartheta')$ with the limit $z$. By part 1, $\nu(z - c) < 2$ for $c \in K_0(\vartheta')$, so $\operatorname{dist}(z, K_0(\vartheta')) = 2$, and the values $1 + s_{N+1}$ are cofinal in $\nu(z - K_0(\vartheta'))$. By part 1 and Lemma 9.6.1, part 2, the approximation type of $z$ over $K_0(\vartheta')$ is transcendental. By Lemma 3.58.4, parts 2 and 3, the cofinal pCs $(z_N)$ is of transcendental type over $K_0(\vartheta')$, and $z$ is transcendental over $K_0(\vartheta')$.

(4) By Proposition 3.58.9, part 1, $\nu(w - c) < 1$ for $c \in K_0$. Since $\vartheta - c = u_1^{-2}(w - u_1^2c)$, we get $\nu(\vartheta - c) < -1 < 0 < \nu(y)$, so $\nu(\vartheta' - c) = \nu(\vartheta - c)$. For $c = c'_N$ this is $s_{N+1} - 2$ (Proposition 3.58.12, part 1). The values $s_{N+1} - 2$ increase to $-1$, so they are cofinal and $\operatorname{dist}(\vartheta', K_0) = -1$. The pCs $(c'_N)$ is of transcendental type over $K_0$ by Proposition 3.58.12, part 1. This is a property of the sequence alone, and $\vartheta'$ is a limit of it. By Lemma 3.58.3, part 3, $\vartheta'$ is transcendental over $K_0$. $\square$

**Theorem 9.8.15 (the field $F_*$).**

1. $F_*$ is a field of data of Target T5 with $m = 2$, $\lambda_1 = -2$ and $\lambda_2 = -1$. It is in Setting S in the main case, with $t = t_2$, the pCs $(c'_N)$ of algebraic type over $E$, $d = 2$, the polynomial $g = X^2 + X + t_1$, $\eta = \vartheta'$ and $\delta = -1$. The extension $E^h(\vartheta')/E^h$ is a defect extension of degree $2$, and M($E$) holds. So $F_*$ is in neither cell 1 nor cell 2.
2. $\tau(F_*) = 2$.
3. For each $u \in \mathbb{M}$, $F_*$ is not algebraic over $L_u$. Criterion (F) of Theorem 9.5.16, (C) and (D) hold at no element, and the gap occurs at no element.
4. $\vartheta' \notin \operatorname{cl}(t_2)$. So $\vartheta'$ is not in the closure of $K_0(t_2)$, and $\operatorname{dist}(\vartheta', K_0(t_2)^{ac}) < \infty$.
5. There is no pair $(y_1, y_2)$ of elements of $F_*^h$ with $F_* \subseteq h(k(x, y_1, y_2))$ and $y_2$ in the closure of $k(x, y_1)$. The field $F_*$ has the good pair $(t_2, t_1)$ of transcendental type, so it lies in cell 3 (Corollary 9.18.2).
6. M($F_*$) holds, and $\nu$ has local uniformization on $F_*$.

Status: parts 1 to 4, part 6 and the first sentence of part 5 are a result of this project, with the cited input of Propositions 3.23.20, 3.58.9 and 3.58.12, Theorem 3.59.14, Corollary 9.4.9 (through Theorem 9.4.6) and Lemma 9.8.14. The proof in this section has not had an outside reading. The second sentence of part 5 is Corollary 9.18.2, which rests on Theorem 9.18.1.

This statement is not in Lean.

*Proof.* (1) The values $1$ and $\sqrt2$ are linearly independent over $\mathbb{Q}$, and each field between $K_0$ and $H$ is immediate over $K_0$, because all have the value group $\Gamma_0$ and the residue field $k$. The element $\vartheta'$ is transcendental over $K_0$ (Lemma 9.8.14, part 4), and $\vartheta'$ is algebraic over $K_0(t_1)$, so $t_1$ is transcendental over $K_0$. Also $E(\vartheta') = K_0(\vartheta')$, because $t_1 \in K_0(\vartheta')$. If $t_2$ were algebraic over $E$, then $z = t_2 - \vartheta'$ would be algebraic over $K_0(\vartheta')$, against Lemma 9.8.14, part 3. So $t_2$ is transcendental over $E$, and $F_*$ is a field of data of Target T5 with $m = 2$.

For $\lambda_1$: put $\varphi = X^2 + X$ and $d_N = \varphi(c'_N) \in K_0$. In characteristic $2$, $\varphi(a) - \varphi(b) = (a - b)^2 + (a - b)$. So $t_1 - d_N = (\vartheta' - c'_N)^2 + (\vartheta' - c'_N)$ and $d_M - d_N = (c'_M - c'_N)^2 + (c'_M - c'_N)$ for $M > N$, and both have the value $2(s_{N+1} - 2)$, because $s_{N+1} - 2 < 0$. So $(d_N)$ is a pCs in $K_0$ with the limit $t_1$. For $f \in K_0[X]$ we have $f(d_N) = (f \circ \varphi)(c'_N)$, whose value is eventually constant, so $(d_N)$ is of transcendental type. By Lemma 3.58.4, part 1, its values are cofinal in $\nu(t_1 - K_0)$, and they tend to $-2$. So $\lambda_1 = -2$. M($K_0$) holds (proof of Proposition 3.58.9, part 4), so Theorem 3.58.7 gives M($E$). Also $E$ is in Setting RF, so M($E$) also follows from Theorem 3.47.2, part 3.

For $\lambda_2$ and the defect: apply Proposition 3.23.20 with the base $K_0$, the element $\vartheta'$ and $\varphi = X^2 - X = X^2 + X$. Its hypotheses hold: $K_0$ has rank one and characteristic $2$; $\vartheta'$ lies in the immediate extension $H$ and is transcendental over $K_0$; and $(c'_N)$ is a cofinal pCs in $K_0$ of transcendental type with the supremum $-1 \le 0$ (Lemma 9.8.14, part 4). As in the proof of Proposition 3.58.12, part 3, it gives $\nu(\vartheta' - c) < -1$ for each $c \in K_0(\varphi(\vartheta')) = E$, $\vartheta' \notin E^h$, and, with Lemma 3.58.5, part 1, $\nu(\vartheta' - b) < -1$ for each $b \in E^h \subseteq H$. So $[E^h(\vartheta') : E^h] = 2$, the extension lies in $H$ and is immediate, and its defect is $2$. Since $\nu(z) > 0$, $\nu(t_2 - c) = \nu(\vartheta' - c) < -1$ for $c \in E$, and $\nu(t_2 - c'_N) = s_{N+1} - 2 \to -1$. So $\lambda_2 = \delta = -1$, and $(c'_N)$ is a pCs in $E$ with the limit $t_2$ and with no limit in $E$.

Setting S: part 1 of Definition 3.59.1 is M($E$), and part 2 holds since $t_2$ is transcendental over $E$ and $F_* \subseteq H$. For $c \in E$, $g(c) = (c + \vartheta')^2 + (c + \vartheta')$ has the value $2\nu(\vartheta' - c) = 2\nu(t_2 - c)$, because $\nu(\vartheta' - c) < 0$. So $\nu(g(c'_N)) = 2s_{N+1} - 4$ is strictly increasing, and $(c'_N)$ is of algebraic type over $E$. A linear polynomial $X - b$ with $b \in E$ has $\nu(c'_N - b) = \nu(t_2 - b)$ as soon as $s_{N+1} - 2 > \nu(t_2 - b)$, so its value is eventually constant. Hence $d = 2$, and $g$ is a monic polynomial of degree $2$ whose value is not eventually constant. The roots of $g$ are $\vartheta'$ and $\vartheta' + 1$, and we take $\eta = \vartheta'$, $z = t_2 - \vartheta'$. Since $\lambda_1 < \infty$ the field is not in cell 1, and since the type of $t_2$ over $E$ is algebraic it is not in cell 2.

(2) $\vartheta'$ is a root of $g \in F_*[X]$, so $\vartheta' \in \operatorname{cl}(F_*)$, and $z = t_2 - \vartheta' \in \operatorname{cl}(F_*)$. Also $F_* \subseteq K_0(\vartheta', z)$. Lemma 9.8.5 with $(s_1, s_2) = (\vartheta', z)$ and $\mathbb{M} = \mathbb{H}$, together with Lemma 9.8.14, parts 1 and 2, gives $\tau(F_*) = 2$. By the text after Lemma 9.8.5, the value does not depend on the big field.

(3) This is Proposition 9.8.8, parts 1 to 3.

(4) If $\vartheta' \in \operatorname{cl}(t_2)$, then $t_1 \in \operatorname{cl}(t_2)$ and $F_* \subseteq \operatorname{cl}(t_2)$, against part 2. The rest follows from Lemma 9.8.2, parts 3 and 4.

(5) The first sentence is Proposition 9.8.8, part 4. The second sentence is Corollary 9.18.2.

(6) We apply Corollary 9.4.9 with $\eta = \vartheta'$ and $B = k(x, t_2)$. Its hypotheses hold. The main case holds with $g = P(X) - t_1$ and the monic $P = X^2 + X \in k(x)[X]$ (characteristic $2$). The polynomial $g$ is separable, because $g' = 1$. Condition (K) holds, because $\nu(\vartheta' - (\vartheta' + 1)) = 0 < \nu(z)$. The element $z = t_2 - \vartheta'$ is of transcendental type over $k(x, \vartheta') = K_0(\vartheta')$ (Lemma 9.8.14, part 3). And $\operatorname{dist}(\vartheta', B^{ac}) < \infty$ by part 4. So M($F_*$) holds. Corollary 9.8.10, part 1, gives the same, with $\tau(F_*) = 2$. Lemma 3.45.6 gives local uniformization. $\square$

The chain behind part 6 is this. Theorem 3.59.14, part 1, puts $\vartheta'$ into $F_*^h$. M($K_0(\vartheta')$) holds by Theorem 3.47.2, and Theorem 3.58.7 with the pCs $(z_N)$ gives M($K_0(\vartheta', z)$). Then $K_0(\vartheta', z) = K_0(t_2)(\vartheta') \supseteq F_*$, and Theorem 9.4.6 with $B = K_0(t_2)$ and $\eta = \vartheta'$ applies, by part 4. So $F_*$ is covered by cases (B) and (E) of Theorem 9.5.22, and by none of cases (C), (D) and (F).

Remarks on $F_*$. Example 3.59.21, part (a), says that for no explicit $z$ we can prove that $\vartheta$ is not in the closure of $K_0(t_2)$. For the variant data of $F_*$, with $\vartheta' = \vartheta + y$ in place of $\vartheta$ and with a larger field $k$, part 4 gives such an element, and even $\vartheta' \notin \operatorname{cl}(t_2)$. The variant is needed for Lemma 9.8.14, part 2: with $k = \overline{\mathbb{F}}_2$, as in Question 3.59.23, Lemma 9.8.13 says nothing. The field $F_*$ is not covered by Propositions 3.58.13 and 3.59.20, because $z$ is not in the closure of $K_0(\vartheta')$. It is not known to be covered by Proposition 3.59.22, which needs $\vartheta'$ of transcendental type over $K_0(z)$; density is excluded by Lemma 9.8.14, part 2. It is not known to be covered by H1, which needs $\zeta = z^2 + z$ of transcendental type over $K_0(t_2)$; density is excluded by part 2. If one of these two type conditions holds, $F_*$ has a good pair of transcendental type and lies in cell 3. Section 9.18 proves H1 (Theorem 9.18.1 and Corollary 9.18.2), so $F_*$ lies in cell 3. The condition of Proposition 3.59.22 is still open. M($F_*$) was already known by part 6.

**Example 9.8.16 (the numbers of $F_*$).** With $s_1 = 2 - \sqrt2 \approx 0.5858$ and $s_2 = 2\sqrt2 - 2 \approx 0.8284$ we get:

1. $\nu(\vartheta') = s_1 - 2 = -\sqrt2$, $\nu(t_1) = 2\nu(\vartheta') = -2\sqrt2$, $\nu(y) = 2 - \sqrt2$, $\nu(z) = 3 - \sqrt2 \approx 1.5858$, and $\nu(t_2) = -\sqrt2$.
2. $\nu(\vartheta' - c'_1) = s_2 - 2 = 2\sqrt2 - 4 \approx -1.1716$, and $\nu(t_1 - d_1) = 4\sqrt2 - 8 \approx -2.3431$, with $c'_1 = u_1^{-2}\tau_1 = u_2^{-1}$ and $d_1 = u_2^{-2} + u_2^{-1}$.
3. $z_1 = r_1u_1^3u_2^{-1}$, $\nu(z - z_1) = 1 + s_2 = 2\sqrt2 - 1 \approx 1.8284$, and $\nu(z - z_2) = 1 + s_3 = 9 - 5\sqrt2 \approx 1.9289$.
4. Let $a \in K_0(\vartheta')^{ac}$, and let $A$ be the set of constants of the proof of Lemma 9.8.13. Then $\nu(z - a) \le 1 + s_{|A| + 1}$. For example, if $a \in K_0(\vartheta')$ is a quotient of two polynomials in $u_1, u_2, \vartheta'$ with $j$ nonzero coefficients in all, then $|A| \le j$ and $\nu(z - a) \le 1 + s_{j + 1}$. This bound does not depend on the degrees.
5. Condition (K) of Theorem 3.59.14: $\nu(\vartheta' - (\vartheta' + 1)) = 0 < 3 - \sqrt2 = \nu(z)$.

Status: a direct computation from the definitions and Lemma 9.8.13.

This statement is not in Lean.

*Proof.* $\vartheta = \sum_nu^{s_n - 2}$ has the least exponent $s_1 - 2$, and $y$ and $z$ have larger values, so $\nu(\vartheta') = \nu(t_2) = s_1 - 2$. Since $\nu(\vartheta') < 0$, $\nu(\vartheta'^2 + \vartheta') = 2\nu(\vartheta')$. Next, $\tau_1 = u_1^2u_2^{-1}$, so $c'_1 = u_2^{-1}$ and $z_1 = r_1u_1\tau_1 = r_1u_1^3u_2^{-1}$. The values in parts 2 and 3 are those of Lemma 9.8.14 and of the proof of Theorem 9.8.15, part 1, with $s_3 = 8 - 5\sqrt2$. Part 4 is the bound $\nu(\theta - a) \le e_{|A| + 1}$ after Lemma 9.8.13, with $e_n = 1 + s_n$. $\square$

**Question 9.8.17 ($F_*$ and cell 4).** Does $F_*$ have a good pair $(u, v)$ of transcendental type, that is $u, v \in F_*$ with $F_* = k(x, u, v)$, or $F_* \subseteq h(k(x, u, v))$, and $v$ of transcendental type over $k(x, u)$? Equivalently, is $F_*$ in cell 3?

Status: answered. The answer is yes: $(t_2, t_1)$ is a good pair of transcendental type (Corollary 9.18.2), with the status of that result.

This statement is not in Lean.

By Theorem 9.8.15, part 5, a good pair cannot have $v$ dense over $k(x, u)$. A negative answer would have put $F_*$ in cell 4. By Corollary 9.18.2 the answer is yes, so $F_*$ lies in cell 3. M($F_*$) holds by Theorem 9.8.15, part 6, and again by Corollary 3.59.11.

### The inseparable case

Let $u \in \hat F$ with $F$ algebraic over $L_u$. Then $F$ can be separable over $L_u$, and criterion (F) applies if $u \in F^h$ has a finite distance to $K_0$, or inseparable. Corollary 9.5.18 leaves the second case open. We find an exact test for it.

**Lemma 9.8.18 ($p$-bases under finite extensions).** Let $L$ be a field of characteristic $p$ with $[L : L^p] = p^n < \infty$, and let $\mathcal{B}$ be a $p$-basis of $L$. Let $L'/L$ be a finite extension. Then $[L' : L'^p] = p^n$, and $L'/L$ is separable if and only if $\mathcal{B}$ is $p$-independent in $L'$.

Status: known. It is standard. We give the proof, and we do not claim it as a result of the project.

This statement is not in Lean.

*Proof.* We count $[L' : L^p]$ in two ways: $[L' : L][L : L^p] = [L' : L'^p][L'^p : L^p]$, and the Frobenius map gives $[L'^p : L^p] = [L' : L]$. This gives the first claim.

A finite extension $L'/L$ is separable if and only if $L' = L(L'^p)$. If $L'/L$ is separable, write $L' = L(\alpha)$. Then $\alpha$ is separable and purely inseparable over $L(\alpha^p)$, so $\alpha \in L(\alpha^p)$. Conversely, let $L' = L(L'^p)$. Then $L'^p = L^p(L'^{p^2})$, so $L' = L(L'^{p^2})$, and in the same way $L' = L(L'^{p^r})$ for each $r$. For large $r$, $L'^{p^r}$ lies in the separable closure $L_s$ of $L$ in $L'$, so $L' = L_s$.

Now $L = L^p(\mathcal{B})$, so $L(L'^p) = L'^p(\mathcal{B})$. Its degree over $L'^p$ is $p^{n'}$, where $n'$ is the size of a maximal $p$-independent subset of $\mathcal{B}$ in $L'$. So $L(L'^p) = L'$ if and only if $n' = n$. $\square$

**Lemma 9.8.19 ($x$ is $p$-independent).** Let $L$ be a valued field extension of $K_0$ with the value group $\Gamma$, for example any field between $K_0$ and $\hat F$. Then $x_1, \dots, x_m$ are $p$-independent in $L$.

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

*Proof.* Let $\sum_\alpha c_\alpha^px^\alpha = 0$, with $\alpha$ in $\{0, \dots, p - 1\}^m$ and $c_\alpha \in L$. A nonzero term has the value $p\nu(c_\alpha) + \sum_i\alpha_i\nu(x_i)$. If two nonzero terms for $\alpha$ and $\beta$ have the same value, then $\sum_i(\beta_i - \alpha_i)\nu(x_i) \in p\Gamma$. Since $\Gamma$ is free on $\nu(x_1), \dots, \nu(x_m)$, this gives $\alpha_i \equiv \beta_i \bmod p$, so $\alpha = \beta$. So the nonzero terms have distinct values, and if one of them is nonzero, the sum is not zero. Hence all $c_\alpha$ are zero. $\square$

**Proposition 9.8.20 (a $p$-degree test).** Let $u \in \hat F$. Then $L_u = L_u^p(x, u)$ and $[L_u : L_u^p] \le p^{m+1}$. If $F$ is algebraic over $L_u$, then $L_u(F) = \hat F$ and $[\hat F : \hat F^p] \le p^{m+1}$. So if $[\hat F : \hat F^p] = p^{m+2}$, then $F$ is algebraic over no $L_u$ with $u \in \hat F$, and (C) holds at no $V$.

Status: a result of this project. The proof is elementary. The proof in this section has not had an outside reading. In Setting H of Section 3.60, the first claim is Proposition 3.60.19 with $r = 1$. The proof here does not use Hahn series.

This statement is not in Lean.

*Proof.* Let $b_1, \dots, b_r$ be the monomials $x^\alpha u^j$ with all exponents in $\{0, \dots, p - 1\}$, so $r = p^{m+1}$. The field $k$ is perfect, so $K_0(u)^p(x, u)$ contains $k$, $x$ and $u$, and $K_0(u) = \sum_iK_0(u)^pb_i$. The Frobenius map sends $L_u$ onto $L_u^p$ and multiplies values by $p$, so $L_u^p$ is complete, and it is the closure of $K_0(u)^p$. The space $\sum_iL_u^pb_i$ is a finite dimensional vector space over the complete field $L_u^p$, so it is closed in $L_u$. It contains the dense subfield $K_0(u)$, so it is $L_u$. This gives $L_u = L_u^p(x, u)$ and $[L_u : L_u^p] \le p^{m+1}$.

If $F$ is algebraic over $L_u$, then $L_u(F) = L_u(t_1, t_2)$ is finite over $L_u$, so it is complete. It lies in $\hat F$, because $u \in \hat F$, and it contains $F$, so $L_u(F) = \hat F$. Lemma 9.8.18 gives $[\hat F : \hat F^p] = [L_u : L_u^p] \le p^{m+1}$. If (C) holds at $V$, then $\overline{K_0(V)} = \hat F$, and the same count applies to $L_V = \hat F$. $\square$

Theorem 9.85.3 is the same argument for a subfield $K$ of $\hat F$ and finitely many further elements.

**Proposition 9.8.21 (the separability test).** Let $u \in \hat F$, and let $F$ be algebraic over $L_u$. Then:

1. $[L_u : L_u^p] = p^m$ if $u \in L_u^p(x)$, and $[L_u : L_u^p] = p^{m+1}$ otherwise;
2. $F$ is inseparable over $L_u$ if and only if $u \in \hat F^p(x) \setminus L_u^p(x)$.

In particular $F$ is separable over $L_u$ whenever $u \notin \hat F^p(x)$, and also whenever $u \in L_u^p(x)$.

Status: a result of this project, with the cited input of Lemmas 9.8.18 and 9.8.19. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) By Proposition 9.8.20, $L_u = L_u^p(x, u)$. By Lemma 9.8.19, $x$ is $p$-independent in $L_u$, which has the value group $\Gamma$, so $[L_u^p(x) : L_u^p] = p^m$. If $u \in L_u^p(x)$, then $L_u = L_u^p(x)$ and $x$ is a $p$-basis. Otherwise $u^p \in L_u^p$ gives $[L_u : L_u^p(x)] = p$, and $(x, u)$ is a $p$-basis.

(2) By Proposition 9.8.20, $\hat F = L_u(F)$ is finite over $L_u$, and $F$ is separable over $L_u$ if and only if $\hat F/L_u$ is separable. By Lemma 9.8.18, this holds if and only if the $p$-basis of part 1 stays $p$-independent in $\hat F$. The family $x$ always does (Lemma 9.8.19), and the family $(x, u)$ does if and only if $u \notin \hat F^p(x)$. $\square$

The next statement describes the inseparable case inside the gap of Section 9.7. Here $\eta \in \operatorname{cl}(u)$, and we assume more: $\eta$ is algebraic over $L_u$.

**Proposition 9.8.22 (the shape of the inseparable case).** Let $u \in F$, $B = k(x, u)$ and $\eta \in F^h$ with $F \subseteq h(B(\eta))$ and $\operatorname{dist}(\eta, B) < \infty$. Let $\eta$ be algebraic over $L = L_u$. Then $\hat F = L(\eta)$, and $\eta$ is inseparable over $L$ if and only if $u \in \hat F^p(x) \setminus L^p(x)$. In the inseparable case:

1. $\eta \notin \hat F^p(x)$;
2. $(x, \eta)$ is a $p$-basis of $\hat F$;
3. $\eta$ is transcendental over $K_0$, and $\operatorname{dist}(\eta, K_0) < \infty$.

Status: a result of this project, with the cited input of Lemmas 9.8.18 and 9.8.19 and Proposition 9.8.21. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The field $L(\eta)$ is finite over the complete field $L$, so it is complete and henselian. It contains $B(\eta)$, so it contains $h(B(\eta))$, hence $F$ and $\hat F$. Conversely $L(\eta) \subseteq \hat F$, because $u \in F$ and $\eta \in F^h$. So $\hat F = L(\eta)$, $F$ is algebraic over $L$, and $\eta$ is separable over $L$ if and only if $\hat F/L$ is separable. Proposition 9.8.21 gives the equivalence.

(1) In the inseparable case $L(\eta) \ne L(\eta^p)$, by the proof of Lemma 9.8.18 applied to $L' = L(\eta)$, where $L(L'^p) = L(\eta^p)$. Also $\hat F^p = L^p(\eta^p)$, $L = L^p(x, u)$ and $u \in \hat F^p(x)$, so $L(\eta^p) = \hat F^p(x, u) = \hat F^p(x)$. So $\eta \notin \hat F^p(x)$.

(2) By Lemma 9.8.18 and Proposition 9.8.21, part 1, $[\hat F : \hat F^p] = [L : L^p] = p^{m+1}$, since $u \notin L^p(x)$. By Lemma 9.8.19 and part 1, the $m + 1$ elements $(x, \eta)$ are $p$-independent in $\hat F$, so they form a $p$-basis.

(3) If $\eta$ were algebraic over $K_0$, then $h(B(\eta)) \supseteq F$ would be algebraic over $K_0(u)$, against $\operatorname{trdeg}_{K_0}F = 2$. Finally $\operatorname{dist}(\eta, K_0) \le \operatorname{dist}(\eta, B) < \infty$. $\square$

**Proposition 9.8.23 (an exchange closes the inseparable case).** In the inseparable case of Proposition 9.8.22, assume that $u$ is algebraic over $L_\eta$. Then criterion (F) holds at $\eta \in F^h$, and M($F$) holds.

Status: a result of this project, with the cited input of Theorem 9.5.16. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The field $L_\eta(u)$ is finite over $L_\eta$, so it is complete. It contains $K_0(u)$, so it contains $L_u$, and it contains $\eta$. So it contains $L_u(\eta) = \hat F$, and $F$ is algebraic over $L_\eta$. By Proposition 9.8.21 with $\eta$ in place of $u$, $F$ is separable over $L_\eta$, because $\eta \notin \hat F^p(x)$. The element $\eta \in F^h$ is transcendental over $K_0$ and has a finite distance to $K_0$. So criterion (F) holds at $\eta$, and Theorem 9.5.16 gives M($F$). $\square$

The inseparable case occurs in T5-R. Take a datum of Hahn type with one recurring class, for example $Y = \sum_nu^{-\lambda^{2n}}$ with $p = 2$, and $z = Z + x$ with $Z^2 = u_1Y$ and $x \in u_1k[[u_1]]$ transcendental over $K_0(Y, Z)$. Then $F$ is inseparable over $L_{t_1}$ and separable over $L_{t_2}$ (Proposition 9.34.6 and Example 9.34.7). Corollary 9.10.10, parts 3 and 4, closes every instance of this case. General principles do not exclude it either: a henselian field of rank one can have elements in its completion that are inseparable over it (Example 9.5.25).

**Question 9.8.24 (exchange over the completion).** Let $u, \eta \in F^h$ be transcendental over $K_0$ with finite distances to $K_0$, and let $\eta$ be algebraic over $L_u$. Is $u$ algebraic over $L_\eta$?

Status: open only in the case $\eta \in L_u(\eta)^p(x)$. Corollary 9.10.10, part 4, answers yes whenever $\eta \notin L_u(\eta)^p(x)$, and in particular in the inseparable case of Proposition 9.8.22. The open case is Question 9.10.17, part 4.

This statement is not in Lean.

A yes removes the inseparable case of Proposition 9.8.22, by Proposition 9.8.23. For the weaker relation "topologically algebraic" the exchange can fail: [Te, Remark 5.2.6] recalls an example of Matignon and Reversat [MR84] of a maximal topgebraically independent set that does not generate, and Kedlaya and Temkin [KT] study related phenomena. Question 9.8.24 is about a different relation, so these examples serve only as a warning. We make no conjecture. The questions on $\tau = 2$ in Sections 9.53, 9.61 and 9.67 are questions of exchange for the closure operator $\operatorname{cl}$, not instances of Question 9.8.24.

The field of Theorem 9.71.8 does not test this question. On it, $t_1$ is transcendental over $L_{t_2}$, and (C) fails (Theorem 9.71.9, part 4).

### Cell 4 and the invariant

**Proposition 9.8.25 (cell 4 and $\tau$).** Let $F$ lie in cell 4, and assume $\lambda_1 < \infty$. Then $\tau(F) \in \{1, 2\}$, and $t_1, t_2 \notin \operatorname{cl}(\emptyset)$.

1. If $\tau(F) = 2$, then (C), (D) and (F) fail for every choice of the auxiliary elements, and the gap never occurs. M($F$) holds as soon as there are $b \in F$ and $\eta \in F^h$ with $F \subseteq h(K_0(b, \eta))$ and M($K_0(b, \eta)$). M($F$) holds under the hypotheses of Proposition 9.5.8 (Corollary 9.8.10, part 1).
2. If $\tau(F) = 1$, then $F \subseteq \operatorname{cl}(t_i)$ for some $i \in \{1, 2\}$. If, in addition, $F$ is algebraic over $L_{t_i}$ (equivalently, $t_{3-i}$ is algebraic over $L_{t_i}$), then $F$ is separable over $L_{t_i}$ unless $t_i \in \hat F^p(x) \setminus L_{t_i}^p(x)$, and in the separable case M($F$) holds by criterion (F) at $t_i$ (Theorem 9.5.16). The separable case at $t_2$ is the special case of (F) after Theorem 9.5.22.

Status: a result of this project; it collects Propositions 9.8.6, 9.8.8 and 9.8.21, Lemma 9.8.5, Theorem 9.8.9, Corollary 9.8.10 and Theorem 9.5.16. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Proposition 9.8.6 gives $t_1, t_2 \notin \operatorname{cl}(\emptyset)$ and $\tau(F) \ne 0$. Part 1 is Proposition 9.8.8, Theorem 9.8.9 and Corollary 9.8.10, part 1. For part 2, Lemma 9.8.5 gives $i$. The field $F = K_0(t_i)(t_{3-i})$ is algebraic over $L_{t_i}$ if and only if $t_{3-i}$ is. In that case Proposition 9.8.21 gives the separability test. In the separable case, $t_i \in F$ is transcendental over $K_0$, and $\operatorname{dist}(t_i, K_0) \le \lambda_i < \infty$ (for $i = 2$ the supremum is over a subset of $E$), so Theorem 9.5.16 applies at $u = t_i$. $\square$

The condition $F \subseteq \operatorname{cl}(t_i)$ does not give that $F$ is algebraic over $L_{t_i}$: $\operatorname{cl}(t_i)$ is the closure of the algebraic closure of $K_0(t_i)$, which can be much larger than the algebraic closure of $L_{t_i}$. So for $\tau(F) = 1$ the case where $t_{3-i}$ is transcendental over $L_{t_i}$ is not treated here.

**Question 9.8.26 ($\tau = 2$ in cell 4).** Does some field with $\tau(F) = 2$ lie in cell 4?

Status: open.

This statement is not in Lean.

If every field with $\tau = 2$ has a good pair of transcendental type, then cell 4 lies in the class $\tau = 1$, and Proposition 9.8.25, part 2, describes it. If not, cell 4 contains fields on which (C), (D) and (F) fail for every element, and for those Theorem 9.8.9 with Theorem 9.4.6 is the available route. The field $F_*$ is no test for this, because it lies in cell 3 (Corollary 9.18.2). Section 9.117 shows that the elliptic degree-two step $F_{ell}$ over $F_*$, which has $\tau = 2$ and hides the good first entry of $F_*$ from its coordinates, also lies in cell 3 (Corollary 9.117.19). More generally, every degree-two step $Y^2 + Y = a + \varepsilon t_2$ with $a \in E$ and $Y \in F'^h$ over a datum of Test 2 type in regime (b1) lies in cell 3 (Theorem 9.117.26), and the same holds over data of Hahn type (Theorem 9.117.30). Section 9.121 studies the steps with the root outside the henselization of the base: over an algebraically maximal first entry a step in (O2) must meet strong necessary conditions (Theorem 9.121.18), and several such steps lie in cell at most 3, but the question stays open.

### Exercises

1. Let $s_2 \in K_0$, and let $s_1 \in F$ be transcendental over $K_0$ with $\operatorname{dist}(s_1, K_0) < \infty$. Show that $s_1 \notin \operatorname{cl}(s_2)$, that $s_2 \in \operatorname{cl}(s_1)$, and that $u = s_1$ has $s_1, s_2 \in \operatorname{cl}(u)$. So Theorem 9.8.4 needs both halves of its hypothesis. Hint: $\operatorname{cl}(s_2) = \operatorname{cl}(\emptyset)$, and Proposition 9.8.6.
2. In the field of Proposition 3.58.13, check the identity $t_1 = t_2^2 + t_2 + \zeta$ and deduce $F \subseteq \operatorname{cl}(t_2)$ directly. Show that $F$ is algebraic over $L_{t_2}$, and that criterion (F) of Theorem 9.5.16 holds at $t_2$. Hint: $\zeta$ lies in the closure of $K_0$, so $t_1 \in L_{t_2}$, and $F \subseteq L_{t_2}$.
3. In the field $F_*$, compute $\nu(t_1 - d_N)$ for $N = 1, 2, 3$, and check that these values tend to $\lambda_1 = -2$. Hint: $\nu(t_1 - d_N) = 2(s_{N+1} - 2) = -2 - 2(\sqrt2 - 1)^{N+1}$.
4. Let $a \in K_0(z)$ be a quotient of two polynomials in $u_1, u_2, z$ with $j$ nonzero coefficients in all. Show that $\nu(\vartheta' - a) \le s_{j+1}$. Hint: the proof of Lemma 9.8.13 with $\theta = \vartheta'$, $S = \{z\}$ and $e_n = s_n$.
5. Show that the hypothesis "$\eta$ is separable algebraic over $L_{t_2}$" of Corollary 9.8.10, part 3, already gives $\eta \in \operatorname{cl}(t_2)$, so that part 3 and part 4 concern the same class $\tau(F) = 1$. Hint: Lemma 9.8.2, part 4, and the fact that $\operatorname{cl}(t_2)$ is algebraically closed.
6. Let $L'/L$ be purely inseparable of degree $p$, with $[L : L^p] = p^n$. Check Lemma 9.8.18 directly in this case: find a $p$-basis of $L$ that is not $p$-independent in $L'$. Hint: write $L' = L(\beta)$ with $\beta^p = b \in L \setminus L^p$, and extend $\{b\}$ to a $p$-basis of $L$.

### What this section does not prove

- It does not prove T5-R in cell 4, and it does not decide whether any field with $\tau = 2$ lies in cell 4 (Question 9.8.26). It does not decide whether $F_*$ lies in cell 4 (Question 9.8.17); Section 9.18 shows that it lies in cell 3.
- It does not prove M($F$) in the remaining case of Corollary 9.8.10, part 4: $\eta \in \operatorname{cl}(t_2)$, and $\eta$ transcendental or inseparable algebraic over $L_{t_2}$. This case has $\tau(F) = 1$.
- For $\tau(F) = 1$ it does not treat the case where $F \subseteq \operatorname{cl}(t_i)$ and $t_{3-i}$ is transcendental over $L_{t_i}$.
- It does not decide whether the inseparable case of Proposition 9.8.22 occurs. Section 9.34 decides this by an example (Proposition 9.34.6). It does not answer the exchange question (Question 9.8.24). Corollary 9.10.10 answers it except when $\eta \in L_u(\eta)^p(x)$ (part 4 there), and that case stays open.
- It does not give a general rule that passes M from two subfields to their compositum (Remark 9.8.12 and Question 9.7.9).
- It does not prove criterion (F) again; that is Theorem 9.5.16.
- It does not prove local uniformization in characteristic $p$ in dimension 4 or more, and it does not prove $\mathrm{Res}(p, 4)$.

### Status

- Definition 9.8.1 is a definition of this project. It is the topgebraic closure and the topological transcendence degree of [Te], in the setting of Target T5.
- Lemma 9.8.2, Lemma 9.8.19 and Proposition 9.8.20 are elementary. Lemma 9.8.3, Theorem 9.8.4 and Lemma 9.8.18 are known; Lemma 9.8.3 and Theorem 9.8.4 are cases of [Te, Lemma 3.1.6 and Theorem 3.2.1].
- Lemma 9.8.5, Proposition 9.8.6, Example 9.8.7, Proposition 9.8.8, Theorem 9.8.9, Corollaries 9.8.10 and 9.8.11, Lemmas 9.8.13 and 9.8.14, Theorem 9.8.15, Example 9.8.16, Propositions 9.8.21 to 9.8.23 and Proposition 9.8.25 are results of this project. Theorem 9.8.9, Corollary 9.8.10 and Theorem 9.8.15, part 6, use Theorem 9.4.6 (through Corollary 9.4.9 and Proposition 9.5.8) as an input. Corollary 9.8.10, parts 2 and 3, restate Corollary 9.4.9 and Theorem 9.5.16.
- Corollary 9.8.10, part 4, and Questions 9.8.24 and 9.8.26 are open. Question 9.8.17 and the second sentence of Theorem 9.8.15, part 5, are answered in Section 9.18.
- A reading inside the project (research notes, round 4, with a referee report on it) checked the proofs of Lemma 9.8.3, Theorem 9.8.4, Lemma 9.8.5, Proposition 9.8.8, Theorem 9.8.9, Corollaries 9.8.10 and 9.8.11, Lemmas 9.8.13 and 9.8.14, Theorem 9.8.15 and Propositions 9.8.20 to 9.8.23, and found no false step. Its repairs are in this text. Proposition 9.8.6 comes from the fifth round of research notes. The referee report on that round found its proof correct, and asked for the form with $y \in \hat F$ that we state here. Criterion (F) is Theorem 9.5.16, and this section does not prove it again. No outside expert has read this section.
- None of these statements is in Lean.

### Notes and references

The invariant $\tau$ and the field $F_*$ come from the fourth round of research notes on Target T5, and Proposition 9.8.6 comes from the fifth round. The idea of Theorem 9.8.4 is the perturbation argument of Temkin [Te]: an element of a complete algebraically closed field can be moved by less than its distance to a closed subfield without changing what is algebraic over what. The coefficient lemma replaces the countability argument of Test 2 by an explicit choice of coefficients, at the cost of a field $k$ of infinite transcendence degree over $\mathbb{F}_2$. Criterion (F) is Theorem 9.5.16, from the third round of the research notes. The inseparable case left by Corollary 9.5.18 is reduced here to Question 9.8.24.

- [BGR] S. Bosch, U. Güntzer and R. Remmert, Non-Archimedean Analysis, Springer, 1984. Used: Proposition 3.4.1/3, the completion of an algebraically closed field is algebraically closed.
- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: Theorem 3.2.15, the conjugacy of the extensions of a valuation.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: pseudo Cauchy sequences and their types, and the algebraic closedness of the fields of Hahn series.
- [KT] K. S. Kedlaya and M. Temkin, Endomorphisms of power series fields and residue fields of Fargues-Fontaine curves, arXiv 1506.00742. Used: as a warning in the text after Question 9.8.24.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: through Theorem 4.1.2.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: fields of Hahn series are henselian.
- [MR84] M. Matignon and M. Reversat, Sous-corps fermés d'un corps valué, J. Algebra 90 (1984), 491-515. Used: through [Te, Remark 5.2.6], after Question 9.8.24.
- [Poo93] B. Poonen, Maximally complete fields, Enseign. Math. 39 (1993), 87-106. Used: the algebraic closedness of the fields of Hahn series.
- [Te] M. Temkin, Topological transcendence degree, arXiv 1610.09162. Used: Lemma 3.1.6, Theorem 3.2.1 and Remark 5.2.6; the language of topgebraic closures.
